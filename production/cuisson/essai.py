#!/usr/bin/env python3
"""Essais de la cuisson : scenes analytiques, fuites, debit et coupe en PNG.

    python essai.py [chemin_du_binaire]
Les fichiers de travail vont dans $CUISSON_TRAVAIL (dossier temporaire sinon) ;
la coupe est ecrite a cote de ce script : essai_coupe.png.
"""
import json, os, struct, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = os.environ.get("CUISSON_TRAVAIL") or tempfile.mkdtemp(prefix="cuisson-essai-")
BIN = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TRAVAIL, "cuisson")
if len(sys.argv) <= 1:
    subprocess.run([os.path.join(ICI, "construire.sh"), BIN], check=True, stdout=subprocess.DEVNULL)

DEUX, TRANSLUCIDE = 1, 2
ECHECS = []


# ---------- fabrication des scenes ----------
def quad(a, b, c, d, albedo=0.0, emission=0.0, drapeaux=0):
    """Face avant : a, b, c, d dans le sens direct."""
    return [(a, b, c, albedo, emission, drapeaux), (a, c, d, albedo, emission, drapeaux)]


def boite(mn, mx, dedans=False, **kw):
    x0, y0, z0 = mn
    x1, y1, z1 = mx
    faces = [
        ((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1)),
        ((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)),
        ((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)),
        ((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)),
        ((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)),
        ((x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0)),
    ]
    tris = []
    for f in faces:
        tris += quad(*(f[::-1] if dedans else f), **kw)
    return tris


def sol(y=0.0, r=200.0, **kw):
    return quad((-r, y, r), (r, y, r), (r, y, -r), (-r, y, -r), **kw)


def lampe(p, i, direction=(0, 0, 0), ci=0.0, ce=0.0, rayon=0.05, portee=1000.0):
    return (*p, *direction, ci, ce, i, rayon, portee)


class Volume:
    def __init__(self, dossier):
        j = json.load(open(os.path.join(dossier, "volumes.json")))
        self.origine = np.array(j["origine"])
        self.dims = np.array(j["dims"])
        self.c = j["cellule"]
        nx, ny, nz = j["dims"]
        self.max = {"ciel": j["max_ciel"], "lampes": j["max_lampes"]}
        self.brut = {k: np.fromfile(os.path.join(dossier, k + ".bin"), np.uint8).reshape(nz, ny, nx, 4)
                     for k in ("ciel", "lampes")}

    def A(self, k):
        """tableau [z, y, x]"""
        return (self.brut[k][..., 0] / 255.0) ** 2 * self.max[k]

    def d(self, k):
        return self.brut[k][..., 1:] / 127.5 - 1.0

    def centres(self):
        nx, ny, nz = self.dims
        z, y, x = np.meshgrid(np.arange(nz), np.arange(ny), np.arange(nx), indexing="ij")
        return self.origine + (np.stack([x, y, z], -1) + 0.5) * self.c

    def lire(self, k, pos, n, precis=False, decalage=0.5):
        """Meme calcul que lecture.glsl."""
        pos, n = np.array(pos, float), np.array(n, float)
        g = np.clip((pos + n * decalage * self.c - self.origine) / self.c - 0.5, 0, self.dims - 1)
        b = np.minimum(np.floor(g), np.maximum(self.dims - 2, 0)).astype(int)
        f = g - b
        t = np.zeros(4)
        A, D, total = 0.0, np.zeros(3), 0.0
        for m in range(8):
            o = np.array([m & 1, (m >> 1) & 1, (m >> 2) & 1])
            c = np.minimum(b + o, self.dims - 1)
            w = np.prod(np.where(o == 1, f, 1 - f))
            v = self.brut[k][c[2], c[1], c[0]] / 255.0
            if precis:
                if np.dot(self.origine + (c + 0.5) * self.c - pos, n) <= 0:
                    continue
                a = v[0] ** 2 * self.max[k]
                A += w * a
                D += w * a * (v[1:] * 2 - 1)
                total += w
            else:
                t += w * v
        if precis:
            if total <= 1e-6:
                return 0.0
            A, D = A / total, D / total
        else:
            A = t[0] ** 2 * self.max[k]
            D = A * (t[1:] * 2 - 1)
        return geomerics(A, D, n)


def geomerics(A, D, n):
    if A <= 0:
        return 0.0
    ld = np.linalg.norm(D)
    m = min(ld / A, 1.0)
    q = np.clip(0.5 * (1 + np.dot(D, n) / ld), 0, 1) if ld > 1e-12 else 0.5
    a, p = (1 - m) / (1 + m), 1 + 2 * m
    return A * (a + (1 - a) * (p + 1) * q ** p)


def cuire(nom, tris, lampes, origine, dims, cellule, rayons=128, rebonds=2, bavard=False):
    d = os.path.join(TRAVAIL, nom)
    os.makedirs(os.path.join(d, "sortie"), exist_ok=True)
    with open(os.path.join(d, "scene.bin"), "wb") as f:
        f.write(b"CUIS" + struct.pack("<I", len(tris)))
        for a, b, c, al, em, dr in tris:
            f.write(struct.pack("<11fI", *a, *b, *c, al, em, dr))
    with open(os.path.join(d, "lampes.bin"), "wb") as f:
        f.write(b"LAMP" + struct.pack("<I", len(lampes)))
        for l in lampes:
            f.write(struct.pack("<11f", *l))
    cmd = [BIN, os.path.join(d, "scene.bin"), os.path.join(d, "lampes.bin"), os.path.join(d, "sortie"),
           *map(str, origine), *map(str, dims), str(cellule), str(rayons), str(rebonds)]
    r = subprocess.run(cmd, check=True, capture_output=True, text=True)
    if bavard:
        print(r.stdout.rstrip())
    return Volume(os.path.join(d, "sortie"))


def verifie(nom, ok, detail):
    print(f"[{'ok ' if ok else 'ECHEC'}] {nom} : {detail}")
    if not ok:
        ECHECS.append(nom)


# ---------- 1. lampe seule dans le vide ----------
def essai_vide():
    I = 100.0
    v = cuire("vide", [], [lampe((0, 0, 0), I)], (1, -2, -2), (24, 16, 16), 0.25)
    p = v.centres()
    r = np.linalg.norm(p, axis=-1)
    attendu = I / (4 * np.pi * r ** 2) * (1 - (r / 1000) ** 4) ** 2
    A = v.A("lampes")
    seuil = attendu < v.max["lampes"]          # au-dela du 99,9e centile la valeur est ecretee
    err = np.abs(A[seuil] / attendu[seuil] - 1)
    verifie("vide, A contre I/(4 pi d2)", err.max() < 0.03,
            f"d de {r.min():.2f} a {r.max():.2f} m, erreur moyenne {err.mean()*100:.2f} %, max {err.max()*100:.2f} %")
    d = v.d("lampes")
    vers = -p / r[..., None]
    cos = (d * vers).sum(-1) / np.linalg.norm(d, axis=-1)
    verifie("vide, direction", cos.min() > 0.999 and abs(np.linalg.norm(d, axis=-1).mean() - 1) < 0.01,
            f"cos min {cos.min():.5f}, |d| moyen {np.linalg.norm(d, axis=-1).mean():.4f}")
    i = (8, 8, 12)
    E = geomerics(A[i], A[i] * d[i], vers[i])
    verifie("vide, E/pi face a la lampe", abs(E / (I / (np.pi * r[i] ** 2)) - 1) < 0.03,
            f"{E:.4f} contre {I/(np.pi*r[i]**2):.4f} a {r[i]:.2f} m")
    verifie("vide, ciel (tout s'echappe, sans sol)", v.A("ciel").mean() > 0.3,
            f"A moyen {v.A('ciel').mean():.4f} (attendu 0,3625)")

    ci, ce = np.cos(np.radians(20)), np.cos(np.radians(30))
    v = cuire("cone", [], [lampe((0, 0, 0), I, (0, -1, 0), ci, ce, portee=4)], (-2, -5, -2), (16, 20, 16), 0.25, rayons=16)
    p = v.centres()
    r = np.linalg.norm(p, axis=-1)
    cosa = -p[..., 1] / r
    A = v.A("lampes")
    dehors = (cosa < ce) | (r >= 4)
    dans = (cosa > ci) & (r > 1) & (r < 3)
    att = I / (4 * np.pi * r[dans] ** 2) * (1 - (r[dans] / 4) ** 4) ** 2
    err = np.abs(A[dans] / att - 1)
    verifie("cone et portee", A[dehors].max() == 0 and err.max() < 0.04,
            f"hors cone/portee max {A[dehors].max():.2g}, dedans erreur max {err.max()*100:.2f} %")


# ---------- 2. sol sous ciel ouvert, surface emissive, translucide ----------
def essai_ciel():
    v = cuire("ciel", sol(albedo=0.0), [], (-2, -1, -2), (8, 8, 8), 0.5, rayons=256, rebonds=0)
    A, d = v.A("ciel")[:, 2:], v.d("ciel")[:, 2:]
    verifie("sol nu, A", np.abs(A / 0.3625 - 1).max() < 0.012, f"{A.min():.4f}..{A.max():.4f} (attendu 0,3625)")
    m = np.linalg.norm(d, axis=-1)
    verifie("sol nu, d", abs(m.mean() - 0.5632) < 0.015 and d[..., 1].min() > 0.53,
            f"|d| moyen {m.mean():.4f} (attendu 0,5632), d_y min {d[...,1].min():.3f}")
    sous = v.A("ciel")[:, :2]
    verifie("sol nu, cellules sous le sol remplies depuis le dessus", np.abs(sous / 0.3625 - 1).max() < 0.03,
            f"{sous.min():.4f}..{sous.max():.4f}")
    E = v.lire("ciel", (0.1, 0, 0.1), (0, 1, 0))
    verifie("sol nu, E/pi lu au sol", 0.80 < E < 0.95, f"{E:.3f} (exact 0,817 ; reconstruction L1 theorique 0,918)")

    v = cuire("rebond", sol(albedo=0.3), [], (-2, 0, -2), (8, 8, 8), 0.5, rayons=512, rebonds=2)
    A = v.A("ciel").mean()
    exact = 0.3625 + 0.5 * 0.3 * 0.81667
    verifie("sol albedo 0,3 : rebond", abs(A / exact - 1) < 0.04, f"A {A:.4f} contre {exact:.4f} exact")

    L, a, h = 7.0, 1.0, 2.0
    q = quad((-a, h, -a), (a, h, -a), (a, h, a), (-a, h, a), emission=L)   # face tournee vers le bas
    v = cuire("emissif", q, [], (-0.125, -0.125, -0.125), (1, 1, 1), 0.25, rayons=16384, rebonds=0)
    att = L * 4 * np.arcsin(a * a / (a * a + h * h)) / (4 * np.pi)
    A = v.A("lampes")[0, 0, 0]
    verifie("surface emissive (angle solide)", abs(A / att - 1) < 0.02, f"A {A:.4f} contre {att:.4f}")

    toit = lambda y: sol(y, drapeaux=DEUX | TRANSLUCIDE)
    l = [lampe((0, 8, 0), 500)]
    ref = cuire("trans0", sol(), l, (-1, 0, -1), (4, 4, 4), 0.5, rayons=1024, rebonds=0)
    un = cuire("trans1", sol() + toit(5), l, (-1, 0, -1), (4, 4, 4), 0.5, rayons=1024, rebonds=0)
    deux = cuire("trans2", sol() + toit(5) + toit(6), l, (-1, 0, -1), (4, 4, 4), 0.5, rayons=1024, rebonds=0)
    r = [x.A("ciel").mean() / ref.A("ciel").mean() for x in (un, deux)]
    rl = [x.A("lampes").mean() / ref.A("lampes").mean() for x in (un, deux)]
    verifie("toiles translucides", abs(r[0] - .5) < .03 and abs(r[1] - .25) < .03 and abs(rl[0] - .5) < .02 and abs(rl[1] - .25) < .02,
            f"ciel {r[0]:.3f} / {r[1]:.3f}, lampes {rl[0]:.3f} / {rl[1]:.3f} (attendu 0,5 / 0,25)")


# ---------- 3. boites fermees ----------
def essai_boites():
    lampes = [lampe((3.5, 2, 0), 800), lampe((0, 6, 0), 800), lampe((-2.6, 0.4, -2.6), 300)]
    cas = [("parois minces, grille alignee", boite((-2, 0, -2), (2, 4, 2), albedo=0.8, drapeaux=DEUX), 0.0, 2.0),
           ("parois minces, grille decalee", boite((-2, 0, -2), (2, 4, 2), albedo=0.8, drapeaux=DEUX), 0.17, 2.0)]
    for e in (0.2, 0.6):
        murs = boite((-2, 0, -2), (2, 4, 2), albedo=0.8) + boite((-2 + e, e, -2 + e), (2 - e, 4 - e, 2 - e), dedans=True, albedo=0.8)
        cas.append((f"murs pleins de {e} m", murs, 0.17, 2.0 - e))
    for nom, murs, dec, demi in cas:
        v = cuire("boite", sol(albedo=0.5) + murs, lampes, (-4 + dec, -0.5 + dec, -4 + dec), (16, 12, 16), 0.5, rayons=256)
        p = v.centres()
        e = 2.0 - demi
        dedans = (np.abs(p[..., 0]) < demi) & (np.abs(p[..., 2]) < demi) & (p[..., 1] > e) & (p[..., 1] < 4 - e)
        c, l = v.brut["ciel"][dedans][:, 0].max(), v.brut["lampes"][dedans][:, 0].max()
        verifie(f"boite noire, {nom}", c == 0 and l == 0,
                f"{dedans.sum()} cellules, octet max ciel {c}, lampes {l} (dehors {v.brut['lampes'][...,0].max()})")
    murs = boite((-2, 0, -2), (2, 4, 2), albedo=0.8, drapeaux=DEUX)
    v = cuire("boite_in", sol(albedo=0.5) + murs, [lampe((0.3, 2, 0.1), 800)], (-4 + .17, -0.5 + .17, -4 + .17), (16, 12, 16), 0.5, rayons=256)
    p = v.centres()
    dehors = (np.abs(p[..., 0]) > 2) | (np.abs(p[..., 2]) > 2) | (p[..., 1] > 4)
    m = v.brut["lampes"][dehors][:, 0].max()
    verifie("lampe enfermee, dehors noir", m == 0, f"octet max dehors {m}, dedans {v.brut['lampes'][~dehors][:,0].max()}")


# ---------- 4. piece avec une fenetre ----------
def piece(albedo, ouverture=((1.0, 2.0), (1.5, 2.5))):
    """interieur [0,4]x[0,3]x[0,4], fenetre dans le mur x=4"""
    k = dict(albedo=albedo, drapeaux=DEUX)
    (y0, y1), (z0, z1) = ouverture
    mur = lambda ya, yb, za, zb: quad((4, ya, za), (4, ya, zb), (4, yb, zb), (4, yb, za), **k)
    b = boite((0, 0, 0), (4, 3, 4), **k)
    del b[0:2]                                  # retire le mur x=4
    return b + mur(0, y0, 0, 4) + mur(y1, 3, 0, 4) + mur(y0, y1, 0, z0) + mur(y0, y1, z1, 4)


def reference_fenetre(P, n=200):
    u = (np.arange(n) + .5) / n
    y, z = np.meshgrid(1 + u, 1.5 + u)
    A = np.empty(len(P))
    for i, p in enumerate(P):
        v = np.stack([np.full_like(y, 4 - p[0]), y - p[1], z - p[2]], -1)
        r = np.linalg.norm(v, axis=-1)
        w = v / r[..., None]
        lum = np.where(w[..., 1] > 0, 0.45 + 0.55 * w[..., 1], 0)
        A[i] = (lum * w[..., 0] / r ** 2).sum() / n ** 2 / (4 * np.pi)
    return A


def essai_fenetre():
    v = cuire("fenetre", sol(-0.01) + piece(0.0), [], (0, 0, 0), (8, 6, 8), 0.5, rayons=16384, rebonds=0)
    p = v.centres().reshape(-1, 3)
    A = v.A("ciel").reshape(-1)
    ref = reference_fenetre(p)
    utile = (p[:, 0] < 3.3) & (ref > 0.02 * ref[p[:, 0] < 3.3].max())
    # tolerance : pas de codage sur 8 bits en racine + bruit des rayons
    pas = 2 * np.sqrt(np.maximum(ref, 1e-12) / v.max["ciel"]) / 255 * v.max["ciel"]
    err = np.abs(A - ref)[utile] / ref[utile]
    biais = A[utile].sum() / ref[utile].sum() - 1
    verifie("piece a fenetre, A contre quadrature", abs(biais) < 0.02 and np.median(err) < 0.05,
            f"{utile.sum()} cellules, biais {biais*100:+.2f} %, erreur mediane {np.median(err)*100:.2f} %, "
            f"95e centile {np.percentile(err, 95)*100:.1f} % (pas de codage median {np.median(pas[utile]/ref[utile])*100:.1f} %)")
    d = v.d("ciel").reshape(-1, 3)
    vers = np.array([4, 1.5, 2]) - p
    vers /= np.linalg.norm(vers, axis=1)[:, None]
    cos = (d * vers).sum(1) / np.linalg.norm(d, axis=1)
    verifie("piece a fenetre, d pointe vers la fenetre", np.percentile(cos[utile], 5) > 0.95,
            f"cos 5e centile {np.percentile(cos[utile], 5):.4f}, |d| median {np.median(np.linalg.norm(d[utile], axis=1)):.3f}")
    fond = lambda vol: vol.A("ciel")[:, :, 0].mean()
    v2 = cuire("fenetre_r", sol(-0.01, albedo=0.3) + piece(0.6), [], (0, 0, 0), (8, 6, 8), 0.5, rayons=2048, rebonds=2)
    verifie("piece a fenetre, les rebonds eclairent le fond", fond(v2) > 1.5 * fond(v),
            f"mur du fond : direct {fond(v):.5f}, avec 2 rebonds {fond(v2):.5f}")


# ---------- 5. fuite a travers une paroi, telle que la voit le lecteur ----------
def essai_fuite():
    c = 0.5
    print("     paroi x=0..e, lampe cote x<0 ; lecture sur la face sombre / face eclairee (pire cas sur 8 calages)")
    for e in (0.0, 0.25, 0.5):
        pires = {("rapide", .5): 0, ("precis", .5): 0, ("rapide", 1.0): 0}
        brut = 0
        for k in range(8):
            dx = k / 8 * c
            if e == 0:
                paroi = quad((0, -8, -8), (0, -8, 8), (0, 8, 8), (0, 8, -8), drapeaux=DEUX)
            else:
                paroi = boite((0, -8, -8), (e, 8, 8))
            v = cuire("fuite", paroi, [lampe((-2, 0, 0), 200)], (-3 + dx, -1, -1), (12, 4, 4), c, rayons=256)
            clair = v.lire("lampes", (0, 0, 0), (-1, 0, 0))
            for mode, dec in pires:
                s = v.lire("lampes", (e, 0, 0), (1, 0, 0), precis=(mode == "precis"), decalage=dec)
                pires[(mode, dec)] = max(pires[(mode, dec)], s / clair)
        t = "  ".join(f"{m} h={d}c : {x*100:5.1f} %" for (m, d), x in pires.items())
        print(f"     e = {e:4.2f} m ({e/c:.1f} cellule) : {t}")
        verifie(f"fuite, lecture precise, e={e}", pires[("precis", .5)] < 0.01, f"{pires[('precis', .5)]*100:.2f} %")
        if e >= c:
            verifie("fuite, lecture rapide, mur d'une cellule", pires[("rapide", .5)] < 0.01, f"{pires[('rapide', .5)]*100:.2f} %")


# ---------- 6. debit ----------
def essai_debit():
    g = np.random.default_rng(1)
    tris = sol(albedo=0.3)
    for _ in range(10000):
        p = g.uniform((-40, 0, -40), (40, 0, 40))
        t = g.uniform((0.2, 0.3, 0.2), (1.5, 6, 1.5))
        tris += boite(tuple(p), tuple(p + t), albedo=0.4)
    lampes = [lampe(tuple(g.uniform((-30, 2, -30), (30, 6, 30))), 100, rayon=0.1, portee=10) for _ in range(150)]
    print(f"     ville d'essai : {len(tris)} triangles, {len(lampes)} lampes, charge de la machine {os.getloadavg()[0]:.1f}")
    cuire("debit", tris, lampes, (-32, 0, -32), (128, 16, 128), 0.5, rayons=96, rebonds=2, bavard=True)


# ---------- coupe lisible ----------
def essai_coupe():
    c = 0.125
    k = dict(albedo=0.6)
    scene = sol(-0.01, albedo=0.3) + piece(0.6, ((0.9, 2.1), (1.0, 3.0)))
    scene += boite((2.0, 0, 0.0), (2.25, 2.4, 2.6), **k)          # cloison
    scene += boite((2.9, 0, 3.0), (3.4, 1.0, 3.5), **k)           # caisson
    lampes = [lampe((0.7, 2.2, 0.8), 40, rayon=0.06, portee=8)]
    v = cuire("coupe", scene, lampes, (-0.5, -0.25, -0.5), (44, 28, 40), c, rayons=1024, rebonds=2, bavard=True)
    police = ImageFont.load_default(size=15)
    titre = ImageFont.load_default(size=19)
    E = 12                                                        # pixels par cellule
    nx, ny, nz = v.dims

    def panneau(k, axe, indice, nom):
        A = v.A(k)
        d = v.d(k)
        if axe == "y":                                            # vue de dessus : x, z
            a, dd, u, w = A[:, indice, :], d[:, indice][..., [0, 2]], 0, 2
        else:                                                     # vue de cote : x, y (y vers le haut)
            a, dd, u, w = A[indice, ::-1, :], d[indice, ::-1][..., [0, 1]] * [1, -1], 0, 1
        haut = np.percentile(a, 99)
        img = Image.fromarray((np.clip(a / haut, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8), "L")
        img = img.resize((a.shape[1] * E, a.shape[0] * E), Image.NEAREST).convert("RGB")
        g = ImageDraw.Draw(img)
        for j in range(1, a.shape[0], 3):
            for i in range(1, a.shape[1], 3):
                if a[j, i] <= haut * 0.002:
                    continue
                x, y = (i + .5) * E, (j + .5) * E
                ex, ey = x + dd[j, i, 0] * E * 1.3, y + dd[j, i, 1] * E * 1.3
                g.line([x, y, ex, ey], fill=(255, 150, 40), width=2)
                g.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(255, 150, 40))
        niveau = v.origine[1 if axe == "y" else 2] + (indice + .5) * c

        def pix(P, Q):
            def f(p):
                px = (p[u] - v.origine[u]) / c * E
                py = (p[w] - v.origine[w]) / c * E
                return (px, a.shape[0] * E - py if axe == "z" else py)
            return [f(P), f(Q)]

        coupe = 1 if axe == "y" else 2
        for t in scene:                                           # trace des parois dans le plan de coupe
            s = np.array(t[:3], float)
            pts = []
            for i0, i1 in ((0, 1), (1, 2), (2, 0)):
                d0, d1 = s[i0, coupe] - niveau, s[i1, coupe] - niveau
                if d0 * d1 < 0:
                    pts.append(s[i0] + (s[i1] - s[i0]) * d0 / (d0 - d1))
            if len(pts) == 2:
                g.line(pix(*pts), fill=(60, 170, 255), width=2)
        out = Image.new("RGB", (img.width, img.height + 46), (24, 24, 28))
        out.paste(img, (0, 46))
        g = ImageDraw.Draw(out)
        g.text((6, 3), nom, fill=(255, 255, 255), font=titre)
        unite = "" if k == "ciel" else " cd/m2"
        g.text((6, 27), f"gris : A (blanc >= {haut:.3g}{unite}, gamma 2,2) ; trait : d", fill=(180, 180, 180), font=police)
        return out

    j = int((1.5 - v.origine[1]) / c)
    i = int((2.0 - v.origine[2]) / c)
    vues = [panneau("ciel", "y", j, "Ciel, vue de dessus (y = 1,5 m)"),
            panneau("lampes", "y", j, "Lampes, vue de dessus (y = 1,5 m)"),
            panneau("ciel", "z", i, "Ciel, coupe verticale (z = 2 m)"),
            panneau("lampes", "z", i, "Lampes, coupe verticale (z = 2 m)")]
    W = vues[0].width * 2 + 12
    H = vues[0].height + vues[2].height + 12
    toile = Image.new("RGB", (W, H), (90, 90, 96))
    for n, im in enumerate(vues):
        toile.paste(im, ((n % 2) * (vues[0].width + 12), (n // 2) * (vues[0].height + 12)))
    toile.save(os.path.join(ICI, "essai_coupe.png"))
    print("     coupe ecrite :", os.path.join(ICI, "essai_coupe.png"))


if __name__ == "__main__":
    for essai in (essai_vide, essai_ciel, essai_boites, essai_fenetre, essai_fuite, essai_coupe, essai_debit):
        essai()
    print("Echecs :", ", ".join(ECHECS) if ECHECS else "aucun")
    sys.exit(1 if ECHECS else 0)
