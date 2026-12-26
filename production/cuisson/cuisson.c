/* Cuisson des volumes de lumiere (contrats, section 4). C11 + OpenMP, sans dependance.
 *
 *   cuisson <scene.bin> <lampes.bin> <dossier_sortie> x y z nx ny nz cellule [rayons] [rebonds]
 *
 * Conventions que le lecteur doit connaitre :
 *  - x y z = coin MINIMAL de la grille ; centre de la cellule (i,j,k) = coin + (i+.5, j+.5, k+.5)*cellule.
 *  - face avant d'un triangle : sommets dans le sens direct (convention three.js).
 *  - A : moyenne spherique de la luminance ; une lampe d'intensite I a la distance r donne A = I/(4 pi r^2).
 *  - emission d'un triangle : luminance (cd/m2) de sa face avant, comptee dans lampes.bin.
 *  - lecture : p + n * 0,5 * cellule, voir lecture.glsl.
 *  - un verre ou un globe opaque autour d'une lampe l'eteint : le retirer de scene.bin, le marquer
 *    translucide, ou donner a la lampe un rayon plus grand que lui.
 *  - portee.bin (en plus du contrat) : jusqu'ou chaque cellule reste du bon cote d'une paroi,
 *    sur les six axes ; sert a lireVolumeMur contre les fuites au pied des murs minces.
 */
#define _POSIX_C_SOURCE 200809L
#include <float.h>
#include <immintrin.h>
#include <math.h>
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>

#define PI_F 3.14159265358979f
#define DEUX_FACES 1u
#define TRANSLUCIDE 2u
#define CASES 16            /* cases du tri binne */
#define OMBRES 8            /* rayons d'ombre par lampe et par cellule */
#define CACHE_MAX (768u << 20)

typedef struct { float x, y, z; } V3;
static inline V3 v3(float x, float y, float z) { return (V3){x, y, z}; }
static inline V3 add(V3 a, V3 b) { return v3(a.x + b.x, a.y + b.y, a.z + b.z); }
static inline V3 sub(V3 a, V3 b) { return v3(a.x - b.x, a.y - b.y, a.z - b.z); }
static inline V3 mul(V3 a, float s) { return v3(a.x * s, a.y * s, a.z * s); }
static inline float dot(V3 a, V3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static inline V3 cross(V3 a, V3 b) { return v3(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x); }
static inline float norme(V3 a) { return sqrtf(dot(a, a)); }
static inline V3 unite(V3 a) { float l = norme(a); return l > 0 ? mul(a, 1.f / l) : a; }
static inline float mini(float a, float b) { return a < b ? a : b; }
static inline float maxi(float a, float b) { return a > b ? a : b; }
static inline float borne(float x, float a, float b) { return mini(maxi(x, a), b); }

static void *alloue(size_t n) {
    void *p = calloc(n ? n : 1, 1);
    if (!p) { fprintf(stderr, "cuisson : memoire insuffisante (%zu octets)\n", n); exit(1); }
    return p;
}

/* ---------- hasard reproductible ---------- */
static inline uint32_t hache(uint32_t x) {
    x ^= x >> 16; x *= 0x7feb352du; x ^= x >> 15; x *= 0x846ca68bu; x ^= x >> 16; return x;
}
static inline float alea(uint32_t *g) { *g = *g * 747796405u + 2891336453u; return (float)(hache(*g) >> 8) * (1.f / 16777216.f); }

/* ---------- triangles et BVH ---------- */
typedef struct { V3 v0, e1, e2, n; float albedo, emission; uint32_t drapeaux; } Tri;
/* 32 octets : n == 0 -> noeud interne, fils en g et g+1 ; sinon feuille [g, g+n[ */
typedef struct { float mn[3]; uint32_t g; float mx[3]; uint32_t n; } Noeud;

static Tri *tris;
static uint32_t ntris;
static Noeud *noeuds;
static uint32_t nnoeuds;

typedef struct { float mn[3], mx[3], c[3]; uint32_t id; } Prim;

static void boite_vide(float *mn, float *mx) { for (int a = 0; a < 3; a++) { mn[a] = FLT_MAX; mx[a] = -FLT_MAX; } }
static void boite_etend(float *mn, float *mx, const float *bmn, const float *bmx) {
    for (int a = 0; a < 3; a++) { mn[a] = mini(mn[a], bmn[a]); mx[a] = maxi(mx[a], bmx[a]); }
}
static float aire(const float *mn, const float *mx) {
    float x = mx[0] - mn[0], y = mx[1] - mn[1], z = mx[2] - mn[2];
    return x < 0 ? 0 : x * y + y * z + z * x;
}
static int tri_axe;
static int cmp_prim(const void *a, const void *b) {
    float x = ((const Prim *)a)->c[tri_axe], y = ((const Prim *)b)->c[tri_axe];
    return x < y ? -1 : x > y;
}

static void construire(Prim *p, uint32_t ni, uint32_t debut, uint32_t n, int prof) {
    Noeud *nd = &noeuds[ni];
    float cmn[3], cmx[3];
    boite_vide(nd->mn, nd->mx); boite_vide(cmn, cmx);
    for (uint32_t i = debut; i < debut + n; i++) {
        boite_etend(nd->mn, nd->mx, p[i].mn, p[i].mx);
        boite_etend(cmn, cmx, p[i].c, p[i].c);
    }
    nd->g = debut; nd->n = n;
    if (n <= 2) return;

    int axe = -1, coupe = 0;
    float meilleur = FLT_MAX;
    for (int a = 0; a < 3 && prof < 40; a++) {
        float etendue = cmx[a] - cmn[a];
        if (!(etendue > 1e-9f)) continue;
        struct { float mn[3], mx[3]; uint32_t n; } c[CASES];
        for (int k = 0; k < CASES; k++) { boite_vide(c[k].mn, c[k].mx); c[k].n = 0; }
        for (uint32_t i = debut; i < debut + n; i++) {
            int k = (int)((p[i].c[a] - cmn[a]) / etendue * CASES);
            if (k >= CASES) k = CASES - 1;
            boite_etend(c[k].mn, c[k].mx, p[i].mn, p[i].mx); c[k].n++;
        }
        float ad[CASES]; uint32_t nbd[CASES];
        float mn[3], mx[3]; uint32_t cpt = 0;
        boite_vide(mn, mx);
        for (int k = CASES - 1; k > 0; k--) { boite_etend(mn, mx, c[k].mn, c[k].mx); cpt += c[k].n; ad[k] = aire(mn, mx); nbd[k] = cpt; }
        boite_vide(mn, mx); cpt = 0;
        for (int k = 1; k < CASES; k++) {
            boite_etend(mn, mx, c[k - 1].mn, c[k - 1].mx); cpt += c[k - 1].n;
            if (!cpt || !nbd[k]) continue;
            float cout = aire(mn, mx) * cpt + ad[k] * nbd[k];
            if (cout < meilleur) { meilleur = cout; axe = a; coupe = k; }
        }
    }

    uint32_t m;
    if (axe >= 0) {
        float a_noeud = aire(nd->mn, nd->mx);
        if (n <= 8 && 1.f + meilleur / maxi(a_noeud, 1e-20f) >= (float)n) return;   /* feuille moins chere */
        float etendue = cmx[axe] - cmn[axe];
        uint32_t i = debut, j = debut + n;
        while (i < j) {
            int k = (int)((p[i].c[axe] - cmn[axe]) / etendue * CASES);
            if (k >= CASES) k = CASES - 1;
            if (k < coupe) i++;
            else { Prim t = p[i]; p[i] = p[--j]; p[j] = t; }
        }
        m = i - debut;
    } else {                                   /* centres confondus ou arbre trop profond : mediane */
        if (n <= 4) return;
        tri_axe = 0;
        for (int a = 1; a < 3; a++) if (cmx[a] - cmn[a] > cmx[tri_axe] - cmn[tri_axe]) tri_axe = a;
        qsort(p + debut, n, sizeof *p, cmp_prim);
        m = n / 2;
    }
    uint32_t fils = nnoeuds; nnoeuds += 2;
    nd->g = fils; nd->n = 0;
    construire(p, fils, debut, m, prof + 1);
    construire(p, fils + 1, debut + m, n - m, prof + 1);
}

static void construire_bvh(Tri *brut, uint32_t n) {
    Prim *p = alloue(sizeof *p * n);
    for (uint32_t i = 0; i < n; i++) {
        V3 a = brut[i].v0, b = add(a, brut[i].e1), c = add(a, brut[i].e2);
        const float s[3][3] = {{a.x, a.y, a.z}, {b.x, b.y, b.z}, {c.x, c.y, c.z}};
        /* la boite doit couvrir la marge barycentrique de touche(), qui grandit avec le triangle */
        float marge = 1e-4f + 5e-5f * maxi(norme(brut[i].e1), norme(brut[i].e2));
        for (int k = 0; k < 3; k++) {
            p[i].mn[k] = mini(s[0][k], mini(s[1][k], s[2][k])) - marge;
            p[i].mx[k] = maxi(s[0][k], maxi(s[1][k], s[2][k])) + marge;
            p[i].c[k] = 0.5f * (p[i].mn[k] + p[i].mx[k]);
        }
        p[i].id = i;
    }
    /* aligne, racine seule : chaque paire de soeurs tient dans une ligne de cache */
    size_t taille = (sizeof *noeuds * (2u * (size_t)n + 2) + 63) & ~(size_t)63;
    noeuds = aligned_alloc(64, taille);
    if (!noeuds) { fprintf(stderr, "cuisson : memoire insuffisante (%zu octets)\n", taille); exit(1); }
    memset(noeuds, 0, taille);
    nnoeuds = 2;
    if (n) construire(p, 0, 0, n, 0);
    tris = alloue(sizeof *tris * n);
    for (uint32_t i = 0; i < n; i++) tris[i] = brut[p[i].id];
    ntris = n;
    free(p);
}

typedef struct { V3 o, d; __m128 o4, inv4; } Rayon;
static inline float inverse_sur(float x) { return 1.f / (fabsf(x) < 1e-12f ? copysignf(1e-12f, x) : x); }
static inline Rayon rayon(V3 o, V3 d) {
    return (Rayon){o, d, _mm_setr_ps(o.x, o.y, o.z, 0), _mm_setr_ps(inverse_sur(d.x), inverse_sur(d.y), inverse_sur(d.z), 1)};
}

/* Test des trois tranches d'un coup. La 4e voie porte l'intervalle [0, tmax]. */
static inline int boite(const Noeud *n, const Rayon *r, float tmax, float *entree) {
    __m128 bas = _mm_blend_ps(_mm_loadu_ps(n->mn), _mm_setzero_ps(), 8);
    __m128 haut = _mm_blend_ps(_mm_loadu_ps(n->mx), _mm_set1_ps(tmax), 8);
    __m128 a = _mm_mul_ps(_mm_sub_ps(bas, r->o4), r->inv4), b = _mm_mul_ps(_mm_sub_ps(haut, r->o4), r->inv4);
    __m128 p = _mm_min_ps(a, b), q = _mm_max_ps(a, b);
    p = _mm_max_ps(p, _mm_movehl_ps(p, p)); p = _mm_max_ss(p, _mm_shuffle_ps(p, p, 1));
    q = _mm_min_ps(q, _mm_movehl_ps(q, q)); q = _mm_min_ss(q, _mm_shuffle_ps(q, q, 1));
    *entree = _mm_cvtss_f32(p);
    return _mm_comile_ss(p, q);
}

/* Le meme test sur deux boites soeurs a la fois : bit 0 = n[0] touchee, bit 1 = n[1]. */
static inline int boites(const Noeud *n, const Rayon *r, float tmax, float *ta, float *tb) {
    __m256 o = _mm256_set_m128(r->o4, r->o4), inv = _mm256_set_m128(r->inv4, r->inv4);
    __m256 bas = _mm256_blend_ps(_mm256_loadu2_m128(n[1].mn, n[0].mn), _mm256_setzero_ps(), 0x88);
    __m256 haut = _mm256_blend_ps(_mm256_loadu2_m128(n[1].mx, n[0].mx), _mm256_set1_ps(tmax), 0x88);
    __m256 a = _mm256_mul_ps(_mm256_sub_ps(bas, o), inv), b = _mm256_mul_ps(_mm256_sub_ps(haut, o), inv);
    __m256 p = _mm256_min_ps(a, b), q = _mm256_max_ps(a, b);
    p = _mm256_max_ps(p, _mm256_permute_ps(p, 0x4e)); p = _mm256_max_ps(p, _mm256_permute_ps(p, 0xb1));
    q = _mm256_min_ps(q, _mm256_permute_ps(q, 0x4e)); q = _mm256_min_ps(q, _mm256_permute_ps(q, 0xb1));
    *ta = _mm256_cvtss_f32(p);
    *tb = _mm_cvtss_f32(_mm256_extractf128_ps(p, 1));
    int m = _mm256_movemask_ps(_mm256_cmp_ps(p, q, _CMP_LE_OQ));
    return (m & 1) | ((m >> 3) & 2);
}

static inline int touche(const Tri *t, const Rayon *r, float tmax, float *th) {
    V3 p = cross(r->d, t->e2);
    float det = dot(t->e1, p);
    if (fabsf(det) < 1e-12f) return 0;
    float inv = 1.f / det;
    V3 s = sub(r->o, t->v0);
    float u = dot(s, p) * inv;
    if (u < -2e-5f || u > 1.f + 2e-5f) return 0;     /* marge : pas de fuite par les aretes */
    V3 q = cross(s, t->e1);
    float v = dot(r->d, q) * inv;
    if (v < -2e-5f || u + v > 1.f + 4e-5f) return 0;
    float x = dot(t->e2, q) * inv;
    if (x <= 1e-5f || x >= tmax) return 0;
    *th = x;
    return 1;
}

/* Plus proche impact ; opaques != 0 : les parois translucides sont ignorees. */
static int tracer(const Rayon *r, float tmax, int opaques, float *t_sortie) {
    uint32_t pile[96]; float pile_t[96]; int haut = 0;
    int touche_tri = -1;
    float e;
    if (!ntris || !boite(&noeuds[0], r, tmax, &e)) return -1;
    uint32_t ni = 0;
    for (;;) {
        const Noeud *n = &noeuds[ni];
        if (n->n) {
            for (uint32_t i = n->g; i < n->g + n->n; i++) {
                float t;
                if (!touche(&tris[i], r, tmax, &t)) continue;
                if (opaques && (tris[i].drapeaux & TRANSLUCIDE)) continue;
                tmax = t; touche_tri = (int)i;
            }
        } else {
            float ta, tb;
            int m = boites(&noeuds[n->g], r, tmax, &ta, &tb), a = m & 1, b = m >> 1;
            if (a && b) {
                uint32_t pres = n->g, loin = n->g + 1;
                if (tb < ta) { pres++; loin--; float x = ta; ta = tb; tb = x; }
                pile[haut] = loin; pile_t[haut++] = tb;
                ni = pres; continue;
            }
            if (a) { ni = n->g; continue; }
            if (b) { ni = n->g + 1; continue; }
        }
        do { if (!haut) { if (t_sortie) *t_sortie = tmax; return touche_tri; } haut--; } while (pile_t[haut] > tmax);
        ni = pile[haut];
    }
}

/* Rayon de sonde : u dans ]0,1] fixe le nombre de parois translucides franchies, floor(-log2 u),
 * de sorte que k toiles laissent passer exactement la fraction 1/2^k des rayons. */
static int sonder(V3 o, V3 d, float u, float *t_sortie) {
    float parcouru = 0, seuil = 0.5f;
    for (;;) {
        Rayon r = rayon(o, d);
        float t = FLT_MAX;
        int k = tracer(&r, FLT_MAX, 0, &t);
        if (k < 0) return -1;
        if (!(tris[k].drapeaux & TRANSLUCIDE) || u >= seuil || seuil < 1e-6f) { *t_sortie = parcouru + t; return k; }
        seuil *= 0.5f;
        parcouru += t + 1e-4f;
        o = add(o, mul(d, t + 1e-4f));
    }
}

/* Transmission entre deux points : 0 si un opaque coupe, moitie par paroi translucide.
 * memo (facultatif, propre a une cellule pour rester reproductible) : dernier triangle occultant. */
static float transmission(V3 a, V3 b, uint32_t *memo) {
    V3 d = sub(b, a);
    float l = norme(d);
    if (!ntris || l < 1e-6f) return 1.f;
    Rayon r = rayon(a, mul(d, 1.f / l));
    float tmax = l - 1e-4f, tr = 1.f, e;
    uint32_t pile[96]; int haut = 0;
    float t0;                         /* des rayons d'ombre voisins butent souvent sur le meme triangle */
    if (memo && *memo < ntris && touche(&tris[*memo], &r, tmax, &t0)) return 0.f;
    if (!boite(&noeuds[0], &r, tmax, &e)) return 1.f;
    pile[haut++] = 0;
    while (haut) {
        const Noeud *n = &noeuds[pile[--haut]];
        if (n->n) {
            for (uint32_t i = n->g; i < n->g + n->n; i++) {
                float t;
                if (!touche(&tris[i], &r, tmax, &t)) continue;
                if (!(tris[i].drapeaux & TRANSLUCIDE)) { if (memo) *memo = i; return 0.f; }
                tr *= 0.5f;
            }
        } else {
            float ta, tb;
            int m = boites(&noeuds[n->g], &r, tmax, &ta, &tb);
            if (m & 1) pile[haut++] = n->g;
            if (m & 2) pile[haut++] = n->g + 1;
        }
    }
    return tr;
}

/* ---------- lampes ---------- */
typedef struct { V3 p, dir; float cos_int, cos_ext, intensite, rayon, portee; int cone; } Lampe;
static Lampe *lampes;
static uint32_t nlampes;

/* ---------- grille ---------- */
typedef struct { float a; V3 d; } Lum;          /* A = moyenne, d = vecteur moyen NON normalise (A*d) */
typedef struct { Lum ciel, lampes; } Sonde;

static V3 origine;
static int nx, ny, nz, nrayons = 128, nrebonds = 2;
static float cellule;
static size_t ncell;
static V3 *pos;                  /* point de calcul de chaque cellule (centre, ou sorti de la matiere) */
static uint8_t *valide;
static uint32_t *liens;          /* bit (dx+1)+3(dy+1)+9(dz+1) > 13 : voisine visible */

static void ajoute(Lum *l, float v, V3 dir) { l->a += v; l->d = add(l->d, mul(dir, v)); }

/* Reconstruction de Geomerics : E/pi d'une face de normale n. Identique a lecture.glsl. */
static float eclairement(Lum l, V3 n) {
    if (l.a <= 0) return 0;
    float ld = norme(l.d), m = mini(ld / l.a, 1.f);
    float q = ld > 0 ? 0.5f * (1.f + dot(l.d, n) / ld) : 0.5f;
    q = borne(q, 0.f, 1.f);
    float a = (1.f - m) / (1.f + m), p = 1.f + 2.f * m;
    return l.a * (a + (1.f - a) * (p + 1.f) * powf(q, p));
}

/* Spirale de Fibonacci d'axe vertical, tournee et decalee par cellule. Une bande de hauteur par rayon :
 * avec un nombre pair de rayons, exactement la moitie voit le haut (pas de grain sous ciel ouvert). */
static void directions(size_t c, V3 *dirs) {
    uint32_t g = hache((uint32_t)c * 2654435761u + 17u);
    float tour = alea(&g) * 2 * PI_F, decale = alea(&g);
    for (int i = 0; i < nrayons; i++) {
        float y = 1 - 2 * (i + decale) / nrayons, h = sqrtf(maxi(0, 1 - y * y));
        float phi = tour + i * 2.39996322973f;
        dirs[i] = v3(h * cosf(phi), y, h * sinf(phi));
    }
}

typedef struct { float t; int tri; } Impact;

typedef struct { int dans_matiere; float proche; V3 sortie; } Sondage;

static Sondage lancer(V3 o, size_t c, const V3 *dirs, Impact *imp) {
    float phase = (float)(hache((uint32_t)c ^ 0xa511e9b3u) >> 8) * (1.f / 16777216.f);
    Sondage s = {0, FLT_MAX, {0, 0, 0}};
    int touches = 0, dos = 0;
    float proche_dos = FLT_MAX, proche_face = FLT_MAX;
    V3 sortie_dos = {0, 0, 0}, sortie_face = {0, 0, 0};
    for (int i = 0; i < nrayons; i++) {
        float u = phase + i * 0.7548776662f, t = FLT_MAX;
        int k = sonder(o, dirs[i], u - floorf(u), &t);
        imp[i] = (Impact){t, k};
        if (k < 0) continue;
        touches++;
        V3 n = tris[k].n;
        int arriere = !(tris[k].drapeaux & DEUX_FACES) && dot(dirs[i], n) > 0;
        dos += arriere;
        if (arriere && t < proche_dos) { proche_dos = t; sortie_dos = add(o, add(mul(dirs[i], t), mul(n, 0.1f * cellule))); }
        if (!arriere && t < proche_face) {
            proche_face = t;
            sortie_face = add(o, add(mul(dirs[i], t), mul(n, dot(dirs[i], n) > 0 ? -0.05f * cellule : 0.05f * cellule)));
        }
    }
    int matiere = dos > 0.45f * nrayons && 2 * dos > touches;
    int colle = mini(proche_dos, proche_face) < 1e-3f * cellule;
    s.dans_matiere = matiere || colle;
    if (matiere) { s.proche = proche_dos; s.sortie = sortie_dos; }
    else if (colle) {
        s.proche = mini(proche_dos, proche_face);
        s.sortie = proche_dos < proche_face ? sortie_dos : sortie_face;
    }
    return s;
}

static inline float ciel_de(V3 d) { return d.y > 0 ? 0.45f + 0.55f * d.y : 0.f; }

/* 8 departs tires dans la cellule, ramenes du cote du point de calcul si une paroi les en separe */
static void departs(V3 p, uint32_t *g, V3 *s, uint64_t *rayons) {
    for (int k = 0; k < OMBRES; k++) {
        V3 q = v3(p.x + (((k & 1) ? 0.f : -0.5f) + 0.5f * alea(g)) * cellule,
                  p.y + (((k & 2) ? 0.f : -0.5f) + 0.5f * alea(g)) * cellule,
                  p.z + (((k & 4) ? 0.f : -0.5f) + 0.5f * alea(g)) * cellule);
        V3 d = sub(q, p);
        float l = norme(d), t = l;
        if (l > 1e-6f) {
            Rayon r = rayon(p, mul(d, 1.f / l));
            (*rayons)++;
            /* un peu au dela du point tire : pose sur la paroi, il la traverserait */
            if (tracer(&r, l + 1e-3f * cellule, 1, &t) >= 0) q = add(p, mul(d, 0.8f * mini(t, l) / l));
        }
        s[k] = q;
    }
}

static void eclairer_lampes(size_t c, Lum *l, uint64_t *rayons) {
    V3 p = pos[c], dep[OMBRES];
    uint32_t g = hache((uint32_t)c * 0x9e3779b9u + 5u);
    int prets = 0;
    uint32_t occulteur = UINT32_MAX;
    for (uint32_t j = 0; j < nlampes; j++) {
        const Lampe *L = &lampes[j];
        V3 v = sub(L->p, p);
        float d2 = dot(v, v), d = sqrtf(d2);
        if (d >= L->portee) continue;
        float x = d / L->portee, f = 1.f - x * x * x * x;
        float att = f * f;
        V3 dir = d > 1e-6f ? mul(v, 1.f / d) : v3(0, 1, 0);
        if (L->cone) {
            float ca = -dot(dir, L->dir);
            float u = L->cos_int > L->cos_ext ? borne((ca - L->cos_ext) / (L->cos_int - L->cos_ext), 0, 1)
                                              : (ca >= L->cos_ext ? 1.f : 0.f);
            att *= u * u * (3 - 2 * u);
        }
        float dmin = maxi(L->rayon, 0.5f * cellule);
        float val = L->intensite * att / maxi(d2, dmin * dmin) / (4 * PI_F);
        if (val <= 1e-7f) continue;
        if (!prets) { departs(p, &g, dep, rayons); prets = 1; }
        float vis = 0;
        for (int k = 0; k < OMBRES; k++) {
            /* point de la sphere, du cote de la cellule */
            float z = 2 * alea(&g) - 1, phi = 2 * PI_F * alea(&g), h = sqrtf(maxi(0, 1 - z * z));
            V3 w = v3(h * cosf(phi), z, h * sinf(phi));
            if (dot(w, sub(dep[k], L->p)) < 0) w = mul(w, -1);
            vis += transmission(dep[k], add(L->p, mul(w, L->rayon)), &occulteur);
        }
        *rayons += OMBRES;
        ajoute(l, val * vis / OMBRES, dir);
    }
}

static inline size_t indice(int i, int j, int k) { return (size_t)i + (size_t)nx * ((size_t)j + (size_t)ny * (size_t)k); }

/* Visibilite entre cellules voisines : evite que la lumiere des rebonds traverse les parois. */
static uint64_t calculer_liens(void) {
    uint64_t rayons = 0;
    #pragma omp parallel for schedule(dynamic, 32) reduction(+ : rayons)
    for (size_t c = 0; c < ncell; c++) {
        if (!valide[c]) continue;
        int i = (int)(c % (size_t)nx), j = (int)(c / (size_t)nx % (size_t)ny), k = (int)(c / (size_t)nx / (size_t)ny);
        for (int code = 14; code < 27; code++) {
            int x = i + code % 3 - 1, y = j + code / 3 % 3 - 1, z = k + code / 9 - 1;
            if (x < 0 || y < 0 || z < 0 || x >= nx || y >= ny || z >= nz) continue;
            size_t v = indice(x, y, z);
            if (!valide[v]) continue;
            rayons++;
            if (transmission(pos[c], pos[v], NULL) > 0) liens[c] |= 1u << code;
        }
    }
    return rayons;
}

/* Irradiance du volume precedent au point d'impact h (normale n) : E/pi du ciel et des lampes. */
static void lire_volume(const Sonde *vol, V3 h, V3 n, V3 vers, float *e_ciel, float *e_lampes, uint64_t *rayons) {
    V3 q = add(h, mul(n, 0.5f * cellule));
    float g[3] = {(q.x - origine.x) / cellule - 0.5f, (q.y - origine.y) / cellule - 0.5f, (q.z - origine.z) / cellule - 0.5f};
    const int dim[3] = {nx, ny, nz};
    int b0[3]; float f[3]; int hors = 0;
    for (int a = 0; a < 3; a++) {
        if (g[a] < -1.5f || g[a] > dim[a] + 0.5f) hors = 1;
        float x = borne(g[a], 0, (float)(dim[a] - 1));
        b0[a] = (int)x; if (b0[a] > dim[a] - 2) b0[a] = dim[a] - 2 < 0 ? 0 : dim[a] - 2;
        f[a] = x - b0[a];
    }
    size_t coin[8]; float poids[8]; int xyz[8][3];
    for (int m = 0; m < 8; m++) {
        float w = 1;
        for (int a = 0; a < 3; a++) {
            int haut = (m >> a) & 1;
            xyz[m][a] = b0[a] + (haut && dim[a] > 1);
            w *= haut ? f[a] : 1 - f[a];
        }
        coin[m] = indice(xyz[m][0], xyz[m][1], xyz[m][2]);
        /* une cellule derriere le plan de la face ne l'eclaire pas */
        if (!valide[coin[m]] || dot(sub(pos[coin[m]], h), n) <= 0) w = 0;
        poids[m] = w;
    }
    /* ancre : la cellule de plus fort poids reellement visible depuis l'impact */
    int ancre = -1, essayes = 0;
    float eps = maxi(2e-3f, 0.004f * cellule);
    V3 depart = add(h, mul(sub(n, vers), eps));   /* recule vers l'origine du rayon : pas d'ambiguite sur les aretes */
    while (ancre < 0) {
        int best = -1; float bw = 1e-6f;
        for (int m = 0; m < 8; m++) if (!(essayes >> m & 1) && poids[m] > bw) { bw = poids[m]; best = m; }
        if (best < 0) break;
        essayes |= 1 << best;
        if (hors) ancre = best;
        else { (*rayons)++; if (transmission(depart, pos[coin[best]], NULL) > 0) ancre = best; }
    }
    *e_ciel = *e_lampes = 0;
    if (ancre < 0) return;
    Sonde s = {{0, {0, 0, 0}}, {0, {0, 0, 0}}};
    float total = 0;
    for (int m = 0; m < 8; m++) {
        float w = poids[m];
        if (w <= 0) continue;
        if (coin[m] != coin[ancre]) {
            int code = (xyz[m][0] - xyz[ancre][0] + 1) + 3 * (xyz[m][1] - xyz[ancre][1] + 1) + 9 * (xyz[m][2] - xyz[ancre][2] + 1);
            int lie = code > 13 ? (liens[coin[ancre]] >> code & 1) : (liens[coin[m]] >> (26 - code) & 1);
            if (!lie) continue;
        }
        const Sonde *v = &vol[coin[m]];
        s.ciel.a += w * v->ciel.a; s.ciel.d = add(s.ciel.d, mul(v->ciel.d, w));
        s.lampes.a += w * v->lampes.a; s.lampes.d = add(s.lampes.d, mul(v->lampes.d, w));
        total += w;
    }
    float inv = 1.f / total;
    s.ciel.a *= inv; s.ciel.d = mul(s.ciel.d, inv); s.lampes.a *= inv; s.lampes.d = mul(s.lampes.d, inv);
    *e_ciel = eclairement(s.ciel, n);
    *e_lampes = eclairement(s.lampes, n);
}

/* Cellules restees dans la matiere : moyenne des voisines deja remplies, de proche en proche. */
static void dilater(Sonde *vol) {
    uint8_t *etat = alloue(ncell);           /* 1 rempli, 2 en file */
    size_t *file = alloue(sizeof *file * ncell), *suite = alloue(sizeof *suite * ncell), n = 0;
    for (size_t c = 0; c < ncell; c++) etat[c] = valide[c];
    #define VOISINES(c, corps) do { \
        int i_ = (int)((c) % (size_t)nx), j_ = (int)((c) / (size_t)nx % (size_t)ny), k_ = (int)((c) / (size_t)nx / (size_t)ny); \
        for (int code = 0; code < 27; code++) { \
            int dx = code % 3 - 1, dy = code / 3 % 3 - 1, dz = code / 9 - 1; \
            if (code == 13 || i_ + dx < 0 || j_ + dy < 0 || k_ + dz < 0 || i_ + dx >= nx || j_ + dy >= ny || k_ + dz >= nz) continue; \
            size_t v = indice(i_ + dx, j_ + dy, k_ + dz); int d2 = dx * dx + dy * dy + dz * dz; (void)d2; corps } } while (0)
    for (size_t c = 0; c < ncell; c++) {
        if (etat[c]) continue;
        VOISINES(c, if (etat[v] == 1 && etat[c] == 0) { etat[c] = 2; file[n++] = c; });
    }
    while (n) {
        for (size_t f = 0; f < n; f++) {
            size_t c = file[f];
            int plus_pres = 4;
            VOISINES(c, if (etat[v] == 1 && d2 < plus_pres) plus_pres = d2;);
            Sonde s = {{0, {0, 0, 0}}, {0, {0, 0, 0}}};
            float total = 0;
            VOISINES(c, if (etat[v] == 1 && d2 == plus_pres) {
                s.ciel.a += vol[v].ciel.a; s.ciel.d = add(s.ciel.d, vol[v].ciel.d);
                s.lampes.a += vol[v].lampes.a; s.lampes.d = add(s.lampes.d, vol[v].lampes.d); total += 1; });
            float inv = 1.f / total;
            s.ciel.a *= inv; s.ciel.d = mul(s.ciel.d, inv); s.lampes.a *= inv; s.lampes.d = mul(s.lampes.d, inv);
            vol[c] = s;
        }
        for (size_t f = 0; f < n; f++) etat[file[f]] = 1;
        size_t ns = 0;
        for (size_t f = 0; f < n; f++) VOISINES(file[f], if (!etat[v]) { etat[v] = 2; suite[ns++] = v; });
        size_t *t = file; file = suite; suite = t; n = ns;
    }
    #undef VOISINES
    free(etat); free(file); free(suite);
}

static void echec(const char *quoi, const char *chemin);

/* ---------- portee des cellules le long des axes ---------- */
#define PORTEE_ZERO 96      /* octet d'une borne posee sur le centre de la cellule */
#define PORTEE_PAS 64       /* pas par cellule ; 255 = aucune paroi a portee */
#define PORTEE_MAX 1.5f     /* au dela (en cellules) le lecteur n'interroge jamais la cellule */

static inline V3 centre_de(size_t c) {
    int i = (int)(c % (size_t)nx), j = (int)(c / (size_t)nx % (size_t)ny), k = (int)(c / (size_t)nx / (size_t)ny);
    return add(origine, v3((i + 0.5f) * cellule, (j + 0.5f) * cellule, (k + 0.5f) * cellule));
}

/* Texture 3D nx x ny x 2nz : tranches [0,nz[ = -x,+x,-y,+y ; tranches [nz,2nz[ = -z,+z.
 * Octet = borne signee depuis le CENTRE de la cellule ; cellule invalide : tout a 0 (jamais lue). */
static uint64_t ecrire_portee(const char *dossier) {
    uint8_t *o = alloue(ncell * 8);
    uint64_t rayons = 0;
    #pragma omp parallel for schedule(dynamic, 64) reduction(+ : rayons)
    for (size_t c = 0; c < ncell; c++) {
        o[4 * (ncell + c) + 3] = 255;
        if (!valide[c]) continue;
        V3 ec = sub(pos[c], centre_de(c));
        const float e[3] = {ec.x / cellule, ec.y / cellule, ec.z / cellule};
        for (int cote = 0; cote < 6; cote++) {
            int a = cote / 2;
            float s = cote & 1 ? 1.f : -1.f, depart = s * e[a], reste = PORTEE_MAX - depart, t = 0;
            uint8_t v = 255;
            if (reste > 0) {
                Rayon r = rayon(pos[c], v3(a == 0 ? s : 0, a == 1 ? s : 0, a == 2 ? s : 0));
                rayons++;
                if (tracer(&r, reste * cellule, 1, &t) >= 0)      /* arrondi vers le bas : prudent */
                    v = (uint8_t)borne(floorf((depart + t / cellule) * PORTEE_PAS) + PORTEE_ZERO, 0, 254);
            }
            o[cote < 4 ? 4 * c + cote : 4 * (ncell + c) + cote - 4] = v;
        }
    }
    char chemin[4096];
    snprintf(chemin, sizeof chemin, "%s/portee.bin", dossier);
    FILE *f = fopen(chemin, "wb");
    if (!f || fwrite(o, 8, ncell, f) != ncell || fclose(f)) echec("ecriture impossible", chemin);
    free(o);
    return rayons;
}

/* ---------- entrees et sorties ---------- */
static void echec(const char *quoi, const char *chemin) {
    fprintf(stderr, "cuisson : %s : %s\n", quoi, chemin);
    exit(1);
}

static float *lire_fichier(const char *chemin, const char *magie, size_t par, uint32_t *n) {
    FILE *f = fopen(chemin, "rb");
    if (!f) echec("lecture impossible", chemin);
    char m[4];
    if (fread(m, 1, 4, f) != 4 || memcmp(m, magie, 4) || fread(n, 4, 1, f) != 1) echec("en-tete incorrect", chemin);
    struct stat st;
    if (fstat(fileno(f), &st) || (uint64_t)st.st_size != 8 + (uint64_t)*n * par * 4) echec("taille incoherente avec l'en-tete", chemin);
    float *d = alloue((size_t)*n * par * 4);
    if (fread(d, par * 4, *n, f) != *n) echec("fichier tronque", chemin);
    fclose(f);
    return d;
}

static void charger(const char *scene, const char *fl) {
    uint32_t n;
    float *d = lire_fichier(scene, "CUIS", 12, &n);
    Tri *brut = alloue(sizeof *brut * n);
    uint32_t garde = 0;
    for (uint32_t i = 0; i < n; i++) {
        const float *x = d + 12 * (size_t)i;
        int fini = 1;
        for (int k = 0; k < 11; k++) fini &= isfinite(x[k]) != 0;
        if (!fini) echec("valeur non finie", scene);
        Tri t;
        t.v0 = v3(x[0], x[1], x[2]);
        t.e1 = sub(v3(x[3], x[4], x[5]), t.v0);
        t.e2 = sub(v3(x[6], x[7], x[8]), t.v0);
        V3 nn = cross(t.e1, t.e2);
        if (norme(nn) < 1e-10f) continue;            /* triangle degenere */
        t.n = unite(nn);
        t.albedo = borne(x[9], 0, 1); t.emission = maxi(x[10], 0);
        memcpy(&t.drapeaux, &x[11], 4);
        brut[garde++] = t;
    }
    construire_bvh(brut, garde);
    free(brut); free(d);

    d = lire_fichier(fl, "LAMP", 11, &nlampes);
    lampes = alloue(sizeof *lampes * nlampes);
    for (uint32_t i = 0; i < nlampes; i++) {
        const float *x = d + 11 * (size_t)i;
        for (int k = 0; k < 11; k++) if (!isfinite(x[k])) echec("valeur non finie", fl);
        Lampe *L = &lampes[i];
        L->p = v3(x[0], x[1], x[2]);
        V3 dir = v3(x[3], x[4], x[5]);
        L->cone = norme(dir) > 1e-6f; L->dir = unite(dir);
        L->cos_int = x[6]; L->cos_ext = x[7];
        L->intensite = maxi(x[8], 0); L->rayon = maxi(x[9], 0); L->portee = maxi(x[10], 0);
    }
    free(d);
}

static int cmp_f(const void *a, const void *b) { float x = *(const float *)a, y = *(const float *)b; return x < y ? -1 : x > y; }

/* A_max = 99,9e centile des cellules eclairees */
static float centile(const Sonde *vol, int lamp) {
    float *t = alloue(sizeof *t * ncell);
    size_t n = 0;
    for (size_t c = 0; c < ncell; c++) {
        float a = lamp ? vol[c].lampes.a : vol[c].ciel.a;
        if (valide[c] && a > 0) t[n++] = a;
    }
    float m = 1.f;
    if (n) { qsort(t, n, sizeof *t, cmp_f); m = t[(size_t)ceil(0.999 * (double)n) - 1]; }
    free(t);
    return m;
}

static void ecrire(const char *dossier, const char *nom, const Sonde *vol, int lamp, float amax) {
    char chemin[4096];
    snprintf(chemin, sizeof chemin, "%s/%s", dossier, nom);
    uint8_t *o = alloue(ncell * 4);
    for (size_t c = 0; c < ncell; c++) {
        Lum l = lamp ? vol[c].lampes : vol[c].ciel;
        V3 d = l.a > 0 ? mul(l.d, 1.f / l.a) : v3(0, 0, 0);
        float m = norme(d);
        if (m > 1) d = mul(d, 1.f / m);
        o[4 * c] = (uint8_t)lrintf(sqrtf(borne(l.a / amax, 0, 1)) * 255);
        o[4 * c + 1] = (uint8_t)lrintf(borne(d.x * 127.5f + 127.5f, 0, 255));
        o[4 * c + 2] = (uint8_t)lrintf(borne(d.y * 127.5f + 127.5f, 0, 255));
        o[4 * c + 3] = (uint8_t)lrintf(borne(d.z * 127.5f + 127.5f, 0, 255));
    }
    FILE *f = fopen(chemin, "wb");
    if (!f || fwrite(o, 4, ncell, f) != ncell || fclose(f)) echec("ecriture impossible", chemin);
    free(o);
}

int main(int argc, char **argv) {
    if (argc < 11 || argc > 13) {
        fprintf(stderr, "usage : cuisson <scene.bin> <lampes.bin> <dossier_sortie> x y z nx ny nz cellule [rayons] [rebonds]\n");
        return 2;
    }
    double t0 = omp_get_wtime();
    const char *sortie = argv[3];
    origine = v3(strtof(argv[4], 0), strtof(argv[5], 0), strtof(argv[6], 0));
    nx = atoi(argv[7]); ny = atoi(argv[8]); nz = atoi(argv[9]);
    cellule = strtof(argv[10], 0);
    if (argc > 11) nrayons = atoi(argv[11]);
    if (argc > 12) nrebonds = atoi(argv[12]);
    if (nx < 1 || ny < 1 || nz < 1 || !(cellule > 0) || !isfinite(cellule) ||
        !isfinite(origine.x) || !isfinite(origine.y) || !isfinite(origine.z) || nrayons < 8 || nrayons > 65536 || nrebonds < 0 ||
        (double)nx * ny * nz > 64e6) {
        fprintf(stderr, "cuisson : grille ou reglages invalides\n");
        return 2;
    }
    ncell = (size_t)nx * ny * nz;
    mkdir(sortie, 0777);
    {   /* lampes.bin de sortie ne doit pas ecraser la liste des lampes d'entree */
        char chemin[4096]; struct stat a, b;
        snprintf(chemin, sizeof chemin, "%s/lampes.bin", sortie);
        if (!stat(chemin, &a) && !stat(argv[2], &b) && a.st_dev == b.st_dev && a.st_ino == b.st_ino)
            echec("le dossier de sortie ecraserait la liste des lampes", chemin);
    }
    charger(argv[1], argv[2]);
    double t_bvh = omp_get_wtime();

    pos = alloue(sizeof *pos * ncell);
    valide = alloue(ncell);
    liens = alloue(sizeof *liens * ncell);
    Sonde *direct = alloue(sizeof *direct * ncell);
    int garder = nrebonds > 0 && (double)ncell * nrayons * sizeof(Impact) <= CACHE_MAX;
    Impact *cache = garder ? alloue(sizeof *cache * ncell * nrayons) : NULL;

    /* passe directe : ciel, surfaces emissives, lampes */
    uint64_t r_sondes = 0, r_ombres = 0;
    size_t sorties = 0, perdues = 0;
    #pragma omp parallel reduction(+ : r_sondes, r_ombres, sorties, perdues)
    {
        V3 *dirs = alloue(sizeof *dirs * nrayons);
        Impact *tmp = alloue(sizeof *tmp * nrayons);
        #pragma omp for schedule(dynamic, 16)
        for (size_t c = 0; c < ncell; c++) {
            /* leger decalage : un centre pose exactement sur un sol verrait a travers lui */
            V3 p = add(centre_de(c), mul(v3(0.0043f, 0.0071f, 0.0057f), cellule));
            directions(c, dirs);
            Impact *imp = cache ? cache + c * nrayons : tmp;
            Sondage s = lancer(p, c, dirs, imp);
            r_sondes += nrayons;
            if (s.dans_matiere && s.proche <= cellule) {      /* paroi proche : on calcule juste dehors */
                p = s.sortie;
                s = lancer(p, c, dirs, imp);
                r_sondes += nrayons;
                if (!s.dans_matiere) sorties++;
            }
            pos[c] = p;
            if (s.dans_matiere) { perdues++; continue; }
            valide[c] = 1;
            Sonde e = {{0, {0, 0, 0}}, {0, {0, 0, 0}}};
            float w = 1.f / nrayons;
            for (int r = 0; r < nrayons; r++) {
                int t = imp[r].tri;
                if (t < 0) { float v = ciel_de(dirs[r]); if (v > 0) ajoute(&e.ciel, v * w, dirs[r]); }
                else if (tris[t].emission > 0 && ((tris[t].drapeaux & DEUX_FACES) || dot(dirs[r], tris[t].n) < 0))
                    ajoute(&e.lampes, tris[t].emission * w, dirs[r]);
            }
            eclairer_lampes(c, &e.lampes, &r_ombres);
            direct[c] = e;
        }
        free(dirs); free(tmp);
    }
    double t_direct = omp_get_wtime();

    Sonde *vol = direct;
    uint64_t r_liens = 0, r_rebonds = 0;
    if (nrebonds > 0) {
        r_liens = calculer_liens();
        Sonde *a = alloue(sizeof *a * ncell), *b = alloue(sizeof *b * ncell);
        for (int it = 0; it < nrebonds; it++) {
            const Sonde *avant = it ? a : direct;
            #pragma omp parallel reduction(+ : r_rebonds)
            {
                V3 *dirs = alloue(sizeof *dirs * nrayons);
                Impact *tmp = alloue(sizeof *tmp * nrayons);
                #pragma omp for schedule(dynamic, 16)
                for (size_t c = 0; c < ncell; c++) {
                    if (!valide[c]) continue;
                    directions(c, dirs);
                    Impact *imp = cache ? cache + c * nrayons : tmp;
                    if (!cache) { lancer(pos[c], c, dirs, imp); r_rebonds += nrayons; }
                    Sonde e = direct[c];
                    float w = 1.f / nrayons;
                    for (int r = 0; r < nrayons; r++) {
                        int t = imp[r].tri;
                        if (t < 0 || tris[t].albedo <= 0) continue;
                        V3 n = tris[t].n;
                        if (dot(dirs[r], n) > 0) {
                            if (!(tris[t].drapeaux & DEUX_FACES)) continue;
                            n = mul(n, -1);
                        }
                        float ec, el;
                        lire_volume(avant, add(pos[c], mul(dirs[r], imp[r].t)), n, dirs[r], &ec, &el, &r_rebonds);
                        if (ec > 0) ajoute(&e.ciel, tris[t].albedo * ec * w, dirs[r]);
                        if (el > 0) ajoute(&e.lampes, tris[t].albedo * el * w, dirs[r]);
                    }
                    b[c] = e;
                }
                free(dirs); free(tmp);
            }
            Sonde *x = a; a = b; b = x;
        }
        vol = a;
        free(b);
    }
    double t_rebonds = omp_get_wtime();

    uint64_t r_portee = ecrire_portee(sortie);
    double t_portee = omp_get_wtime() - t_rebonds;
    dilater(vol);
    float max_ciel = centile(vol, 0), max_lampes = centile(vol, 1);
    ecrire(sortie, "ciel.bin", vol, 0, max_ciel);
    ecrire(sortie, "lampes.bin", vol, 1, max_lampes);
    char chemin[4096];
    snprintf(chemin, sizeof chemin, "%s/volumes.json", sortie);
    FILE *f = fopen(chemin, "w");
    if (!f) echec("ecriture impossible", chemin);
    fprintf(f, "{\"origine\":[%.9g,%.9g,%.9g],\"dims\":[%d,%d,%d],\"cellule\":%.9g,\"max_ciel\":%.9g,\"max_lampes\":%.9g}\n",
            origine.x, origine.y, origine.z, nx, ny, nz, cellule, max_ciel, max_lampes);
    if (fclose(f)) echec("ecriture impossible", chemin);

    double t1 = omp_get_wtime(), tracage = t_rebonds - t_bvh + t_portee;
    uint64_t total = r_sondes + r_ombres + r_liens + r_rebonds + r_portee;
    printf("triangles %u  lampes %u  cellules %zu (sorties de la matiere %zu, dilatees %zu)  fils %d\n",
           ntris, nlampes, ncell, sorties, perdues, omp_get_max_threads());
    printf("rayons : sondes %llu, ombres %llu, liens %llu, rebonds %llu, portee %llu%s\n", (unsigned long long)r_sondes,
           (unsigned long long)r_ombres, (unsigned long long)r_liens, (unsigned long long)r_rebonds,
           (unsigned long long)r_portee,
           cache ? " (impacts gardes en memoire)" : "");
    printf("temps : bvh %.2f s, direct %.2f s, rebonds %.2f s, total %.2f s\n",
           t_bvh - t0, t_direct - t_bvh, t_rebonds - t_direct, t1 - t0);
    printf("debit : %.2f Mrayons/s\n", tracage > 0 ? total / tracage / 1e6 : 0.0);
    return 0;
}
