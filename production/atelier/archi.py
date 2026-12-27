"""Atelier, architecture (kit VIL-ARCHI). Trame de 30 cm, travée 240, niveau 360.
Repère de façade `Mx` : X local le long du mur, Z local vers le haut, -Y local vers l'extérieur ; le parement est le plan y = 0, l'épaisseur part vers +Y, x = 0 au milieu.
Les fonctions en `p`, `a`, `b`, `pts` ou `x0, x1, y0, y1` prennent des points du monde. `detail` : 0 loin, 1 courant, 2 à portée de main. `graine` : deux exemplaires diffèrent."""
from base import *
import anim, meca
from anim import ancre, panneau, lampe, vapeur, pivot, attacher, rotor, collision
_PAN = {}                                   # tailles des panneaux du jeu, en cm
CLASSES = dict(P1=(30, 30), P2=(80, 140), P3=(100, 220), P4=(160, 320), P5=(320, 420))   # passages libres (VIL-ARCHI-FAC)

# ---------------- repères
def pan(origine, direction=(0,-1,0)):
    """repère de façade posé en origine (milieu du mur, au sol), direction = vers l'extérieur"""
    y = -V3(direction).normalized(); x = y.cross(UZ).normalized(); return Matrix.Translation(V3(origine))@Matrix((x, y, UZ)).transposed().to_4x4()
def faces(l, p, x=0., y=0., z=0.):
    """les quatre façades d'un bâtiment de largeur l et profondeur p, avant en y : dict avant, droite, arriere, gauche -> (repère, longueur)"""
    return dict(avant=(pan((x,y,z), (0,-1,0)), l), droite=(pan((x+l/2,y+p/2,z), (1,0,0)), p), arriere=(pan((x,y+p,z), (0,1,0)), l), gauche=(pan((x-l/2,y+p/2,z), (-1,0,0)), p))
def dec(Mx, x=0., y=0., z=0.):
    """même repère, origine décalée de x, y, z en cotes locales"""
    return Mx@Matrix.Translation((x, y, z))
_FA = Matrix(((1,0,0,0), (0,0,-1,0), (0,1,0,0), (0,0,0,1)))   # plan XY d'un contour -> plan de façade (x, z), épaisseur vers l'extérieur
def _ancre(genre, p, n=(0,-1,0), haut=UZ, parent=None, **info):
    e = ancre(genre, p, n, haut, parent); e['info'] = json.dumps(info, ensure_ascii=False); return e       # ancre() refuse l'information « sorte », nom de son premier paramètre
_ga = lambda x, z, y=0.: Matrix.Translation((x, y, z))@_FA
_alea_ = lambda g, *k: np.random.default_rng(abs(int(g*7919+sum(int(round(v))*c for v, c in zip(k, (131, 17, 5))))))
def _tourne(x, y, a, ax='Z', z=0.): return Matrix.Translation((x, y, z))@Matrix.Rotation(math.radians(a), 4, ax)@Matrix.Translation((-x, -y, -z))

class Lot:
    """fabrique légère : accumule des solides simples en repère local, puis fin() rend une pièce par matière. mat peut être ('lueur', intensité) ou ('brique', suie)"""
    def __init__(s, nom, Mx=None): s.nom = nom; s.Mx = Mx.copy() if Mx is not None else Matrix(); s.d = {}; s.c = []
    def add(s, mat, V, F, uv=None, T=None):
        """sommets et faces bruts, T : repère local facultatif"""
        V = np.asarray(V, float).reshape(-1, 3); k = s.d.setdefault(mat, [[], [], 0, []])
        if T is not None: A = np.array(T); V = V@A[:3,:3].T+A[:3,3]
        k[0].append(V); k[1] += [[i+k[2] for i in f] for f in F]; k[2] += len(V); k[3].append(np.full((len(V), 2), np.nan) if uv is None else np.asarray(uv, float))
    def boite(s, x0, x1, y0, y1, z0, z1, mat, sans='', T=None, col=False):
        """pavé, faces à omettre dans sans ('-y+z')"""
        V = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; F = {'-x': (0,1,3,2), '+x': (4,6,7,5), '-y': (0,4,5,1), '+y': (2,3,7,6), '-z': (0,2,6,4), '+z': (1,5,7,3)}; s.add(mat, V, [f for n, f in F.items() if n not in sans], T=T)
        if col: s.col(x0, x1, y0, y1, z0, z1, T)
    def bosse(s, x0, x1, z0, z1, ep, mat, b=1., y=0., T=None):
        """panneau en relief sur la façade : saillie ep, bord en biseau b (18 triangles, 10 si b >= ep)"""
        n = [(0, 0)]+([(ep-b, 0)] if b < ep else [])+[(ep, b)]; V = [(x, y-e, z) for e, r in n for x, z in ((x0+r, z0+r), (x1-r, z0+r), (x1-r, z1-r), (x0+r, z1-r))]; k = len(n); s.add(mat, V, [(i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j) for i in range(k-1) for j in range(4)]+[tuple(range(k*4-4, k*4))], T=T)
    def prisme(s, contour, ep, mat, T=None, dos=False):
        """contour (sens direct) du plan XY de T, épaissi de 0 à ep vers +Z"""
        n = len(contour); V = [(x, y, 0) for x, y in contour]+[(x, y, ep) for x, y in contour]; s.add(mat, V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n, 2*n))]+([tuple(range(n-1, -1, -1))] if dos else []), T=T)
    def suit(s, pts, sec, mat, ferme=False, bouts=True, radial=False, y=0., T=None):
        """moulure dans le plan de façade : pts [(x, z)], section [(saillie, à gauche du tracé)] de bas en haut. radial : lits de brique en éventail"""
        P = [np.array(p, float) for p in pts]; k = len(P); m = len(sec); V = []; U = []; d = 0; per = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(sec, float), axis=0).T))]*.01
        for i in range(k):
            a = P[i]-P[i-1] if i or ferme else None; b = P[(i+1) % k]-P[i] if i < k-1 or ferme else None; a = b if a is None else a; b = a if b is None else b; na = np.array((-a[1], a[0]))/np.hypot(*a); nb = np.array((-b[1], b[0]))/np.hypot(*b); n = na+nb; n = n/max(n@na, .3)
            if i: d += np.hypot(*(P[i]-P[i-1]))*.01
            for (o, h), v in zip(sec, per): q = P[i]+n*h; V.append((q[0], y-o, q[1])); U.append((v, d) if radial else (d, v))
        F = [(i*m+j, ((i+1) % k)*m+j, ((i+1) % k)*m+j+1, i*m+j+1) for i in range(k if ferme else k-1) for j in range(m-1)]
        if ferme: F = [f for f in F if f[1] >= m or f[0] < m]
        if bouts and not ferme: F += [tuple(range(m-1, -1, -1)), tuple((k-1)*m+j for j in range(m))]
        s.add(mat, V, F, U, T)
    def bande(s, sec, x0, x1, mat, og=0., od=0., bouts=True, y=0., T=None):
        """moulure horizontale de x0 à x1, section [(saillie, z)] de bas en haut. og, od : 1 = onglet pour tourner l'angle du bâtiment, -1 = angle rentrant"""
        m = len(sec); per = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(sec, float), axis=0).T))]*.01; V = [(x0-og*o, y-o, z) for o, z in sec]+[(x1+od*o, y-o, z) for o, z in sec]; U = [(v[0]*.01, p+sec[0][1]*.01) for v, p in zip(V, [*per, *per])]
        s.add(mat, V, [(j, m+j, m+j+1, j+1) for j in range(m-1)]+([tuple(range(m-1, -1, -1))] if bouts and not og else [])+([tuple(range(m, 2*m))] if bouts and not od else []), U, T)
    def trajet(s, pts, sec, mat, ferme=False, bouts=True):
        """moulure le long d'un tracé horizontal ou en pente, section [(à droite du tracé, z)] de bas en haut"""
        P = [V3(p) for p in pts]; k = len(P); m = len(sec); V = []; U = []; d = 0; per = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(sec, float), axis=0).T))]*.01; h = lambda v: V3((v.y, -v.x, 0)).normalized()
        for i in range(k):
            a = P[i]-P[i-1] if i or ferme else None; b = P[(i+1) % k]-P[i] if i < k-1 or ferme else None; a = a or b; b = b or a; na, nb = h(a), h(b); n = na+nb; n = n/max(n.dot(na), .3)
            if i: d += (P[i]-P[i-1]).length*.01
            for (o, z), v in zip(sec, per): V.append(P[i]+n*o+UZ*z); U.append((d, v))
        F = [(i*m+j, ((i+1) % k)*m+j, ((i+1) % k)*m+j+1, i*m+j+1) for i in range(k if ferme else k-1) for j in range(m-1)]+([tuple(range(m-1, -1, -1)), tuple((k-1)*m+j for j in range(m))] if bouts and not ferme else [])
        s.add(mat, [tuple(v) for v in V], F, U)
    def cyl(s, a, b, r, mat, n=8, bouts=True, r2=None):
        """cylindre ou tronc de cône de a à b"""
        a, b = V3(a), V3(b); s.rev([(r, 0), (r if r2 is None else r2, (b-a).length)], a, b-a, mat, n, bouts)
    def rev(s, prof, o, d, mat, n=10, bouts=True, T=None):
        """révolution légère autour de d. prof [(rayon, z)] de bas en haut"""
        A = repere(o, d); t = np.arange(n)*2*np.pi/n; k = len(prof); V = np.array([A@V3((r*math.cos(x), r*math.sin(x), z)) for r, z in prof for x in t]); F = [(i*n+j, i*n+(j+1) % n, i*n+n+(j+1) % n, i*n+n+j) for i in range(k-1) for j in range(n)]; s.add(mat, V, F+([tuple(range(n-1, -1, -1)), tuple(range(k*n-n, k*n))] if bouts else []), T=T)
    def tube(s, pts, r, mat, n=6, ferme=False, bouts=False):
        """tube léger qui suit exactement pts (voir coudes)"""
        P = [V3(p) for p in pts]; k = len(P); tg = [(P[(i+1) % k if ferme else min(i+1, k-1)]-P[i-1 if ferme else max(i-1, 0)]).normalized() for i in range(k)]; N = tg[0].orthogonal().normalized(); V = []; t = np.arange(n)*2*np.pi/n
        for i in range(k):
            if i: N = tg[i-1].rotation_difference(tg[i])@N
            N = (N-tg[i]*N.dot(tg[i])).normalized(); B = tg[i].cross(N); V += [tuple(P[i]+(N*math.cos(x)+B*math.sin(x))*r) for x in t]
        s.add(mat, V, [(i*n+j, i*n+(j+1) % n, ((i+1) % k)*n+(j+1) % n, ((i+1) % k)*n+j) for i in range(k if ferme else k-1) for j in range(n)]+([tuple(range(n-1, -1, -1)), tuple(range(k*n-n, k*n))] if bouts and not ferme else []))
    def barreau(s, a, b, w, e, mat, haut=UZ, bouts=True):
        """fer plat ou cornière de a à b : largeur w, épaisseur e mesurée selon haut"""
        a, b = V3(a), V3(b); d = b-a; h = V3(haut) if abs(d.normalized().dot(V3(haut))) < .98 else UY; s.boite(0, d.length, -w/2, w/2, -e/2, e/2, mat, '' if bouts else '-x+x', T=base3(a, d, h))
    def rivets(s, P, n, r, mat='bronze', fin=False):
        """têtes de rivets (10 triangles, 4 si fin) en P, normale n"""
        A = np.array(V3(n).to_track_quat('Z', 'Y').to_matrix()); c = [(1,1), (-1,1), (-1,-1), (1,-1)]; B = [(x*r*.8, y*r*.8, -r*.2) for x, y in c]+([(0, 0, r*.75)] if fin else [(x*r*.42, y*r*.42, r*.6) for x, y in c]); f = [(i, (i+1) % 4, 4) for i in range(4)] if fin else [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)]+[(4,5,6,7)]; B = np.array(B)@A.T; k = len(B); P = list(P)
        if P: s.add(mat, np.concatenate([B+np.array(p) for p in P]), [tuple(i*k+q for q in g) for i in range(len(P)) for g in f])
    def couture(s, a, b, pas, r, mat='bronze', n=(0,-1,0), fin=False):
        """ligne de rivets de a à b"""
        a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); s.rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], n, r, mat, fin)
    def boulon(s, p, n, r=1.4, mat='fer_noir'):
        """tête carrée sur rondelle (16 triangles)"""
        s.rev([(r*1.5, -.3), (r*1.4, r*.35)], p, n, mat, 6); s.rev([(r, r*.3), (r*.92, r*1.2)], p, n, mat, 4)
    def col(s, x0, x1, y0, y1, z0, z1, T=None):
        """volume de collision simple (12 triangles)"""
        s.c.append(([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], T))
    def pente(s, a, b, l, ep=12.):
        """rampe de collision de a à b (axe du dessus), largeur l"""
        a, b = V3(a), V3(b); d = b-a; s.col(0, d.length, -l/2, l/2, -ep, 0, base3(a, d, UZ))
    def fin(s, pivot=None):
        """pose les pièces. Rend la liste des objets, attachés à pivot s'il est donné"""
        out = []
        for m, (V, F, n, U) in s.d.items():
            nom, val = m if isinstance(m, tuple) else (m, None); o = maillage(s.nom+'_'+nom, np.concatenate(V), F, nom, np.concatenate(U), 62.); o.matrix_world = s.Mx; out.append(o)
            if val is not None: o['intensite' if nom in ('lueur','lampe','braise','arc','signal_rouge') else 'suie'] = float(val)
        if s.c:
            V = []; F = []
            for v, T in s.c: F += [[len(V)+i for i in f] for f in ((0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3))]; V += [tuple(T@V3(q)) for q in v] if T is not None else v
            o = maillage('COL', V, F, 'trou'); o.matrix_world = s.Mx; collision(o, True)
        s.d = {}; s.c = []
        if pivot is not None: attacher(out, pivot)
        return out

# ---------------- 1. murs et reliefs
def baie(x, z, l, h, genre='cintre', fleche=None, passe=False, **k):
    """ouverture d'un mur : x centre, z bas, l largeur, h hauteur totale. genre : cintre (plein cintre), arc (surbaissé, fleche), droit, rond. passe=True : un corps y passe (porte). k : nu=True sans arc ni appui"""
    return dict(x=x, z=z, l=l, h=h, genre=genre, f=dict(cintre=l/2, arc=fleche or l*.14, droit=0, rond=l/2)[genre], passe=passe, **k)
def baie_porte(x, classe='P3', genre='droit', z=0., imposte=0., **k):
    """baie aux cotes d'une porte de classe P1 à P5, cadre compris. imposte : hauteur vitrée au-dessus. À donner à mur() puis à porte()"""
    l, h = CLASSES[classe]; c = 9 if classe != 'P1' else 3; return baie(x, z, l+2*c, h+c+imposte, genre, passe=classe != 'P1', classe=classe, imposte=imposte, **k)
def _arc(b, e=0., n=10):
    """points (x, z) de l'arc de droite à gauche, dilaté de e"""
    if not b['f']: return [(b['x']+b['l']/2+e, b['z']+b['h']+e), (b['x']-b['l']/2-e, b['z']+b['h']+e)]
    Ra = (b['l']**2/4+b['f']**2)/(2*b['f']); zc = b['z']+b['h']-Ra; a = math.asin(min(1, (b['l']/2+e)/(Ra+e))); return [(b['x']+(Ra+e)*math.sin(t), zc+(Ra+e)*math.cos(t)) for t in np.linspace(a, -a, n+1)]
def contour(b, e=0., n=10):
    """contour d'une baie vu de dehors, sens direct depuis le bas gauche, dilaté de e"""
    if b['genre'] == 'rond': r = b['l']/2+e; return [(b['x']+r*math.cos(t), b['z']+b['h']/2+r*math.sin(t)) for t in np.linspace(-np.pi, np.pi, 2*n, endpoint=False)]
    return [(b['x']-b['l']/2-e, b['z']-e), (b['x']+b['l']/2+e, b['z']-e)]+_arc(b, e, n)
def _haut(b, x, e=0.):
    if not b['f']: return b['z']+b['h']+e
    Ra = (b['l']**2/4+b['f']**2)/(2*b['f']); return b['z']+b['h']-Ra+math.sqrt(max((Ra+e)**2-(x-b['x'])**2, 0))
def _pleins(l, baies, z0, z1, m=0.):
    I = [(-l/2, l/2)]
    for b in baies or ():
        if b['z'] < z1-.1 and b['z']+b['h'] > z0+.1: u, v = b['x']-b['l']/2-m, b['x']+b['l']/2+m; I = [q for a, c in I for q in ((a, min(c, u)), (max(a, v), c)) if q[1]-q[0] > 2]
    return I
def _lignes(durs, doux, pas):
    L = sorted(durs); L = [v for i, v in enumerate(L) if not i or v-L[i-1] > .01]
    for d in sorted(doux):
        if L[0] < d < L[-1] and min(abs(d-v) for v in L) > 9: L.append(d)
    L.sort(); return [a+(b-a)*i/n for a, b in zip(L, L[1:]) for n in [max(1, math.ceil((b-a)/pas-.01))] for i in range(n)]+[L[-1]]
def mur(Mx, l, h, baies=(), mat='brique', ep=36., interieur=None, z=0., arcs='refractaire', appui='pierre', linteau='pierre', relief=3.5, detail=1, chants='h', col=True, suie=None, pas=160.):
    """mur percé de l x h posé à la cote z : parement, tableaux, arcs et linteaux en relief, appuis. interieur : matière de la face intérieure (None = pas de face). arcs, appui : matières (None = sans). linteau : pierre, fer ou brique. chants : faces de bout visibles (g, d, h). Rend le repère du haut du mur"""
    L = Lot('Mur', Mx); m = (mat, suie) if suie is not None else mat; x0, x1, z0, z1 = -l/2, l/2, z, z+h; mg = 9.; X = [x0, x1]; Z = [z0, z1]; dx = []; dz = []; n = (6, 10, 14)[detail]
    for b in baies:
        u, v, a, c = b['x']-b['l']/2, b['x']+b['l']/2, b['z'], b['z']+b['h']; b['_t'] = min(c+mg, z1) if b['f'] else c; b['_b'] = a-mg if b['genre'] == 'rond' else a; X += [u, v]; Z += [q for q in (b['_b'], b['_t']) if z0 < q < z1]
        if b['f']: Z.append(c-b['f'])
        dx += [u-24, v+24]; dz += [a-24, c+30]
    X = _lignes(X, dx, pas); Z = _lignes(Z, dz, pas); V = []; F = []; ix = {}
    def pt(x, q):
        k = (round(x, 2), round(q, 2))
        if k not in ix: ix[k] = len(V); V.append((x, 0, q))
        return ix[k]
    for a, b_ in zip(X, X[1:]):
        for c, d in zip(Z, Z[1:]):
            xm, zm = (a+b_)/2, (c+d)/2
            if not any(abs(xm-b['x']) < b['l']/2 and b['_b'] < zm < b['_t'] for b in baies): F.append((pt(a, c), pt(b_, c), pt(b_, d), pt(a, d)))
    for b in baies:
        if not b['f']: continue
        u, v = b['x']-b['l']/2, b['x']+b['l']/2; C = _arc(b, 0, n); zs = C[0][1]; F.append([pt(*p) for p in C[::-1]]+[pt(v, q) for q in Z if zs+.01 < q < b['_t']]+[pt(q, b['_t']) for q in X[::-1] if u-.01 < q < v+.01]+[pt(u, q) for q in Z[::-1] if zs+.01 < q < b['_t']])
        if b['genre'] == 'rond': D = [(x, 2*zs-q) for x, q in C]; F.append([pt(*p) for p in D]+[pt(u, q) for q in Z[::-1] if b['_b'] < q < zs-.01]+[pt(q, b['_b']) for q in X if u-.01 < q < v+.01]+[pt(v, q) for q in Z if b['_b'] < q < zs-.01])
    L.add(m, V, F)
    if interieur: L.add(interieur, [(a, ep, c) for a, _, c in V], [f[::-1] for f in F])
    for b in baies:
        C = contour(b, 0, n); k = len(C); pr = ep if interieur else b.get('prof', min(ep, 34)); L.add(b.get('tableau', m), [(x, y, q) for y in (0, pr) for x, q in C], [(i, (i+1) % k, k+(i+1) % k, k+i) for i in range(k)])
        if b.get('nu'): continue
        u, v = b['x']-b['l']/2, b['x']+b['l']/2; w = b.get('ceinture', 24 if b['l'] > 90 else 18)
        if arcs and b['f']:
            A = contour(b, 0, n)[::-1] if b['genre'] == 'rond' else _arc(b, 0, n)[::-1]; L.suit(A, [(-1, .2), (relief, .2), (relief, w), (0, w)], arcs, ferme=b['genre'] == 'rond', radial=True)
            if appui and detail:
                t = b['z']+b['h']; L.prisme([(b['x']-6.5, t-1), (b['x']+6.5, t-1), (b['x']+9.5, t+w+5), (b['x']-9.5, t+w+5)], relief+3, appui, _ga(0, 0, 0))
                if b['genre'] == 'cintre':
                    for s in (-1, 1): q = b['x']+s*(b['l']/2+w/2); L.boite(q-w/2-2, q+w/2+2, -relief-2, 1, t-b['f']-11, t-b['f']+1, appui, '+y')
        elif not b['f'] and linteau:
            t = b['z']+b['h']; e = 18
            if linteau == 'fer':
                for q, s in ((t, 5), (t+21, 5)): L.boite(u-e, v+e, -s-1, 1, q, q+2.4, 'fer_noir', '+y')
                L.boite(u-e, v+e, -1.5, 1, t+2, t+21, 'fer_noir', '+y')
                if detail: L.rivets([(q, -1.5, t+11.5) for q in np.linspace(u-e+8, v+e-8, max(2, round((b['l']+20)/45)))], (0,-1,0), 3.2, 'fonte')
            elif linteau == 'brique': L.suit([(u-e, t), (v+e, t)], [(-1, 0), (relief, 0), (relief, 24), (0, 24)], arcs or mat, radial=True)
            else: L.bande([(0, t), (relief, t), (relief, t+20), (relief+3, t+22), (relief+3, t+26), (0, t+28)], u-e, v+e, linteau)
        if appui and not b['passe'] and b['genre'] != 'rond': L.bande([(-1, b['z']-13), (5, b['z']-13), (6, b['z']-7), (10, b['z']-6), (10, b['z']-1), (-22, b['z']+2)], u-9, v+9, appui)
    if 'h' in chants: L.add(mat, [(x0,0,z1), (x1,0,z1), (x1,ep,z1), (x0,ep,z1)], [(0,1,2,3)])
    if 'g' in chants: L.add(mat, [(x0,0,z0), (x0,0,z1), (x0,ep,z1), (x0,ep,z0)], [(0,1,2,3)])
    if 'd' in chants: L.add(mat, [(x1,0,z0), (x1,ep,z0), (x1,ep,z1), (x1,0,z1)], [(0,1,2,3)])
    if col:
        P = [b for b in baies if b['passe']]; Q = _lignes([x0, x1]+[b['x']+s*b['l']/2 for b in P for s in (-1, 1)], [], 1e9)
        for a, c in zip(Q, Q[1:]):
            q = z0
            for b in sorted((b for b in P if abs((a+c)/2-b['x']) < b['l']/2), key=lambda b: b['z']):
                if b['z']-q > 3: L.col(a, c, 0, ep, q, b['z'])
                q = b['z']+b['h']
            if z1-q > 3: L.col(a, c, 0, ep, q, z1)
    L.fin(); return dec(Mx, z=z1)
def soubassement(Mx, l, h=90., sail=6., mat='pierre', baies=(), z=0., detail=1, onglets='', col=False):
    """socle mouluré, interrompu par les baies. detail=2 : blocs à bossage. onglets : 'g', 'd' ou 'gd' pour tourner les angles. Rend le haut"""
    L = Lot('Soubassement', Mx); S = [(sail+4, z), (sail+4, z+16), (sail, z+20), (sail, z+h-9), (sail+3, z+h-7), (sail+3, z+h-2), (-1, z+h+3)]
    for a, b in _pleins(l, baies, z, z+h, 1):
        L.bande(S, a, b, mat, 'g' in onglets and a <= -l/2+.1, 'd' in onglets and b >= l/2-.1)
        if detail == 2:
            for k, (c, d) in enumerate(((z+21.5, z+21+(h-31)/2), (z+22+(h-31)/2, z+h-10.5))):
                n = max(1, round((b-a)/75)); q = [a]+[a+(b-a)*(i+(.5 if k and n > 1 else 0))/n for i in range(1, n)]+[b]
                for u, v in zip(q, q[1:]): L.bosse(u+.8, v-.8, c, d, 3.2, mat, 1.8, -sail+.5)
        if col: L.col(a, b, -sail-4, 1, z, z+h)
    for b in baies:                                                        # trappes et soupiraux : le socle repasse au-dessus
        t = b['z']+b['h']+1
        if z <= b['z'] < z+h and t < z+h-14: L.bande([(-1, t), (sail, t)]+S[3:], b['x']-b['l']/2-1, b['x']+b['l']/2+1, mat)
    L.fin(); return dec(Mx, z=z+h)
def bandeau(Mx, l, z, mat='pierre', genre='larmier', baies=(), onglets='', x=0.):
    """bandeau horizontal en relief à la cote z. genre : plat, larmier, dents (dentelure de brique). Interrompu par les baies"""
    L = Lot('Bandeau', dec(Mx, x)); S = dict(plat=[(-1, z), (4.5, z), (4.5, z+14), (-1, z+16)], larmier=[(-1, z), (4, z+2), (4, z+9), (9, z+11), (9, z+17), (-1, z+22)], dents=[(-1, z+9), (8, z+9), (8, z+17), (11, z+18), (11, z+22), (-1, z+26)])[genre]
    for a, b in _pleins(l, baies, z, z+20, 6):
        L.bande(S, a, b, mat, 'g' in onglets and a <= -l/2+.1, 'd' in onglets and b >= l/2-.1)
        if genre == 'dents': n = max(1, int((b-a)/24)); p = (b-a)/n; [L.boite(a+p*(i+.25), a+p*(i+.75), -7, 1, z-4, z+10, mat, '+y+z') for i in range(n)]
    L.fin()
def chaine_angle(Mx, l, z0, z1, cote='d', mat='pierre', h=30., sail=3.5):
    """chaîne d'angle harpée au bout g ou d d'un mur de longueur l, retournée sur la façade voisine"""
    s = 1 if cote == 'd' else -1; L = Lot('Chaine', dec(Mx, s*l/2)); n = max(1, round((z1-z0)/h)); h = (z1-z0)/n
    for i in range(n): a, b = (58, 34) if i % 2 else (34, 58); x = sorted((s*sail, -s*a)); L.boite(x[0], x[1], -sail, b, z0+i*h+.8, z0+(i+1)*h-.8, mat, '+x' if s < 0 else '-x')
    L.fin()
def pilastre(Mx, x, z0, z1, l=48., sail=12., mat='brique', orne='pierre', base=True, chapiteau=True, table=True):
    """pilastre en relief avec base (True, False, ou 'cul' : porté par un cul-de-lampe), table creuse simulée et chapiteau à astragale"""
    L = Lot('Pilastre', dec(Mx, x)); L.boite(-l/2, l/2, -sail, 1, z0, z1, mat, '+y-z+z'); c = lambda S, w: L.trajet([(-w/2, 1, 0), (-w/2, 0, 0), (w/2, 0, 0), (w/2, 1, 0)], S, orne)
    def anneau(S):                                                         # moulure en U autour du pilastre
        P = [(-l/2, 2), (-l/2, -sail), (l/2, -sail), (l/2, 2)]; L.trajet([(a, b, 0) for a, b in P], S, orne, bouts=False)
    if base == 'cul': L.bande([(0, z0-46), (3, z0-44), (5, z0-30), (sail*.8, z0-10), (sail+3, z0-6), (sail+3, z0+3), (-1, z0+4)], -l/2-2, l/2+2, orne)
    elif base: anneau([(5, z0), (5, z0+24), (2, z0+28), (2, z0+33), (-1, z0+36)])
    if chapiteau: anneau([(-1, z1-46), (2.5, z1-45), (2.5, z1-41), (-.2, z1-39), (-.2, z1-24), (3, z1-20), (3, z1-14), (7, z1-9), (7, z1-1), (-3, z1)])
    if table and z1-z0 > 160: a, b = z0+(48 if base else 14), z1-(60 if chapiteau else 14); w = l/2-9; L.suit([(-w, a), (w, a), (w, b), (-w, b)], [(0, -3), (2.2, -3), (2.2, 0), (-.5, 1.6)], mat, ferme=True, y=-sail+.1)
    L.fin()
def corniche(Mx, l, z, sail=42., h=70., genre='brique', onglets='', pas=120., mat='brique', dessus='zinc', detail=1, x=0.):
    """corniche moulurée : denticules, corbeaux au pas donné, tablette. genre : brique, pierre, fonte. onglets : 'g', 'd' aux angles sortants. Rend la cote du dessus"""
    L = Lot('Corniche', dec(Mx, x)); s = sail/42; v = h/70; og, od = 'g' in onglets, 'd' in onglets; m2 = 'pierre' if genre == 'brique' else mat if genre != 'fonte' else 'fonte'; m1 = 'fonte' if genre == 'fonte' else mat; q = lambda S: [(a*s, z+b*v) for a, b in S]
    L.bande(q([(-1, 0), (5, 1), (5, 8), (8, 10), (8, 33), (12, 34), (12, 41)]), -l/2, l/2, m1, og, od); L.bande(q([(11.5, 40), (28, 44), (31, 49), (31, 55), (37, 58), (39, 63), (42, 64), (42, 70)]), -l/2, l/2, m2, og, od); L.bande(q([(40, 69), (43, 69), (43, 71), (-4, 76)]), -l/2, l/2, dessus, og, od)
    if detail: n = max(1, round(l/(24 if detail == 2 else 30))); p = l/n; [L.boite(-l/2+p*(i+.24), -l/2+p*(i+.76), -14*s, -7*s, z+14*v, z+31*v, m1, '+y') for i in range(n)]
    n = max(1, round(l/pas))
    for i in range(n+1):
        c = -l/2+l*i/n; c = min(max(c, -l/2+9), l/2-9); L.bande(q([(7, 4), (13, 8), (15, 20), (27, 36), (30, 46)]), c-7, c+7, m2)
    L.fin(); return z+76*v
def fronton(Mx, x, l, z, h=110., genre='triangle', mat='brique', orne='pierre', oculus=0., ep=30.):
    """fronton posé en z : triangle, cintre ou pas (pignon à gradins). oculus : diamètre d'un œil-de-bœuf. Rend la baie de l'oculus ou None"""
    L = Lot('Fronton', dec(Mx, x)); 
    if genre == 'pas': n = 4; P = [(-l/2, z), (l/2, z)]+[q for i in range(n) for q in ((l/2-i*l/(2*n+1), z+(i+1)*h/n), (l/2-(i+1)*l/(2*n+1), z+(i+1)*h/n))]; P += [(-a, b) for a, b in P[:1:-1]]
    elif genre == 'cintre': Ra = (l*l/4+h*h)/(2*h); a = math.asin(min(1, l/2/Ra)); P = [(-l/2, z), (l/2, z)]+[(Ra*math.sin(t), z+h-Ra+Ra*math.cos(t)) for t in np.linspace(a, -a, 15)][1:-1]
    else: P = [(-l/2, z), (l/2, z), (0, z+h)]
    b = None; L.prisme(P, ep, mat, _ga(0, 0, ep), dos=True); L.suit((P[1:]+P[:1])[::-1], [(1, -9), (6, -9), (7, -4), (13, -2), (14, 5), (-ep, 6)] if genre != 'pas' else [(1, -5), (7, -5), (7, 3), (-ep, 4)], orne)
    if oculus:
        zc = z+h*(.36 if genre == 'triangle' else .5); b = baie(0, zc-oculus/2, oculus, oculus, 'rond'); C = contour(b, 0, 9); L.suit(C[::-1], [(0, 0), (11, 0), (11, 9), (0, 11)], orne, ferme=True); L.add('vitre_sale', [(a, -3, c) for a, c in contour(b, 1, 9)], [tuple(range(18))]); L.add('trou', [(a, -.4, c) for a, c in contour(b, 1, 9)], [tuple(range(18))])
        for t in (0, 1.571): L.barreau((-oculus/2*math.cos(t), -4.4, zc-oculus/2*math.sin(t)), (oculus/2*math.cos(t), -4.4, zc+oculus/2*math.sin(t)), 2.4, 2.4, 'fer_noir', UY)
    L.fin(); return b
def mur_tole(Mx, l, h, baies=(), z=0., pas=120., mat='tole', ep=30., interieur=None, usure=.3, graine=0, detail=1, **k):
    """mur calorifugé à parement de tôle rivetée : couvre-joints vissés au pas donné, panneaux refaits d'une autre teinte. Rend le haut"""
    r = _alea_(graine, l, z); k = {**dict(arcs='fer_noir', appui='fer_noir', linteau='fer'), **k}; mur(Mx, l, h, baies, mat, ep, interieur, z=z, detail=detail, **k); L = Lot('Couvre_joint', Mx); nx = max(1, round(l/pas)); nz = max(1, round(h/pas)); px, pz = l/nx, h/nz
    for i in range(nx+1):
        x = min(max(-l/2+i*px, -l/2+4), l/2-4)
        for a, b in _vert(baies, x, 5, z, z+h): L.bosse(x-4, x+4, a, b, 1.4, 'fer_noir' if mat != 'fer_noir' else 'tole', .6); L.couture((x, -1.4, a+6), (x, -1.4, b-6), (15, 24, 40)[2-detail] if detail < 2 else 15, 1.1, 'acier', fin=detail < 2)
    for j in range(nz+1):
        q = min(max(z+j*pz, z+3), z+h-3)
        for a, b in _pleins(l, baies, q-3, q+3, 8): L.bosse(a, b, q-3, q+3, 1.1, 'fer_noir' if mat != 'fer_noir' else 'tole', .5)
    for i in range(nx):
        for j in range(nz):
            a, c = -l/2+i*px+4, z+j*pz+3
            if r.random() < usure and not any(b['x']-b['l']/2 < a+px-4 and b['x']+b['l']/2 > a and b['z'] < c+pz and b['z']+b['h'] > c for b in baies): L.bosse(a, a+px-8, c, c+pz-6, .8, str(r.choice(['tole_rouillee', 'zinc', 'peinture_verte', 'tole_rouillee', 'fer_blanc'])), .5)
    L.fin(); return dec(Mx, z=z+h)
def _vert(baies, x, m, z0, z1):
    I = [(z0, z1)]
    for b in baies:
        if abs(x-b['x']) < b['l']/2+m: u, v = b['z']-6, b['z']+b['h']+6; I = [q for a, c in I for q in ((a, min(c, u)), (max(a, v), c)) if q[1]-q[0] > 8]
    return I
def rapiecage(Mx, x, z, l=60., h=45., mat='tole_rouillee', graine=0):
    """plaque rapportée, de travers, boulonnée sur un mur (ou brique refaite si mat est une brique)"""
    r = _alea_(graine, x, z); L = Lot('Rapiecage', Mx); T = Matrix.Translation((x, 0, z))@Matrix.Rotation(math.radians(0 if 'bri' in mat or mat == 'refractaire' else r.uniform(-4, 4)), 4, 'Y')
    if 'bri' in mat or mat == 'refractaire':
        for i in range(max(1, int(h/15))): a = r.uniform(-9, 9); L.boite(-l/2+a, l/2+r.uniform(-9, 9), -.7, 1, i*15, i*15+15, mat, '+y', T)
    else: L.bosse(-l/2, l/2, 0, h, 1.2, mat, .5, .3, T); c = T.to_3x3(); L.rivets([T@V3((a, -.9, b)) for a in np.linspace(-l/2+4, l/2-4, max(2, round(l/18))) for b in (4, h-4)]+[T@V3((a, -.9, h/2)) for a in (-l/2+4, l/2-4)], (0,-1,0), 1.5, 'acier')
    L.fin()

# ---------------- 2. fenêtres
def fenetre(Mx, b, petits=(3, 4), mat='fer_noir', retrait=17., allumee=.25, usure=.12, graine=0, detail=1, fond=True, forts=0, ouvrant=None, w=4.5, rideau=True):
    """croisée de fer dans la baie b : petits fers (colonnes, rangs), carreaux de vitre_sale posés un à un (baie(..., verre='verre') pour voir la machine derrière), tôles de remplacement selon usure, vasistas ouvrant. allumee : probabilité d'une lueur derrière. fond=False si une pièce existe derrière. Rend True si allumée"""
    vt = b.get('verre', 'vitre_sale'); r = _alea_(graine, *(Mx@V3((b['x'], 0, b['z'])))); L = Lot('Fenetre', Mx); n = (5, 8, 12)[detail]; x0, x1, z0, z1 = b['x']-b['l']/2, b['x']+b['l']/2, b['z']+(1 if b['genre'] != 'rond' else 0), b['z']+b['h']; y = retrait; lum = r.random() < allumee; nc, nr = petits
    b2 = dict(b, z=z0, h=z1-z0); C = contour(b2, 0, n); L.suit(C, [(-y, -1), (-y, w), (-y-5, w)], mat, ferme=True)
    if b['genre'] == 'rond':
        zc = (z0+z1)/2; q = b['l']/2; [L.barreau((b['x']-q*math.cos(t), y+2, zc-q*math.sin(t)), (b['x']+q*math.cos(t), y+2, zc+q*math.sin(t)), 2.6, 2.4, mat, UY) for t in np.arange(max(2, nc-1))*np.pi/max(2, nc-1)]; L.add(vt, [(a, y+3, c) for a, c in C], [tuple(range(len(C)))])
    else:
        ec = b['f'] > 25; zs = z1-b['f'] if ec else z1; X = np.linspace(x0+w, x1-w, nc+1); Z = np.linspace(z0+w, zs-(0 if ec else w), nr+1); ouv = ouvrant if ouvrant is not None else (detail and r.random() < .18); io, jo = nc//2, nr-1
        if ec and zs-z0 < 15: nr = 0; jo = -1
        for i in range(1, nc if nr else 0): g = forts and i % forts == 0 or nc % 2 == 0 and i == nc//2; e = 2.3 if g else 1.2; L.boite(X[i]-e, X[i]+e, y-(1.2 if g else -.6), y+4, z0+w-1, (zs if ec else _haut(b2, X[i], -w))+1, mat, '+y-z+z')
        for j in range(1, nr+ec): g = (j == nr) or forts and j % forts == 0; e = 2.6 if g else 1.1; L.boite(x0+w-1, x1-w+1, y-(1.4 if g else -.8), y+4, Z[j]-e, Z[j]+e, mat, '+y-x+x')
        for i in range(nc):
            for j in range(nr):
                a, c, d, e = X[i], X[i+1], Z[j], Z[j+1]; P = [(a, d), (c, d)]+([(c, e), (a, e)] if j < nr-1 or ec or not b['f'] else [(q, _haut(b2, q, -w+1)) for q in np.linspace(c, a, 3+(nc < 3))]); u = r.random(); t = r.uniform(-.35, .35, 2)
                if ouv and (i, j) == (io, jo): T = Matrix.Translation((0, y+3, d))@Matrix.Rotation(math.radians(24), 4, 'X')@Matrix.Translation((0, -y-3, -d)); L.suit([(a+1, d+1), (c-1, d+1), (c-1, e-1), (a+1, e-1)], [(-y-3, 0), (-y-1, 0), (-y-1, 3), (-y-3, 3)], mat, ferme=True, T=T); L.add(vt, [(a+2, y+2, d+2), (c-2, y+2, d+2), (c-2, y+2, e-2), (a+2, y+2, e-2)], [(0,1,2,3)], T=T); L.cyl(((a+c)/2, y+3, d+2), ((a+c)/2, y-.42*(e-d)*.8, d+(e-d)*.72), .5, 'laiton', 5); continue
                if u < usure*.55: L.bosse(a-.7, c+.7, d-.7, min(e, P[2][1])+.7, 1., str(r.choice(['tole_rouillee', 'fer_blanc', 'zinc'])), .4, y+2.6); detail and L.rivets([(q, y+1.6, s) for q in (a+3, c-3) for s in (d+3, e-3)], (0,-1,0), .8, 'acier', True); continue
                if u < usure*.75: k = r.uniform(.3, .7, 3); L.add(vt, [(a, y+3, d), (c, y+3, d), (c, y+3, d+(e-d)*k[0]), (a+(c-a)*k[2], y+3, d+(e-d)*.2), (a, y+3, d+(e-d)*k[1])], [(0,1,3), (1,2,3), (0,3,4)]); continue
                L.add(vt, [(q, y+3+t[0]*(q-(a+c)/2)/(c-a)+t[1]*(s-(d+e)/2)/(e-d), s) for q, s in P], [tuple(range(len(P)))])
        if ec:
            A = _arc(b2, -w+1, n); L.add(vt, [(a, y+3, c) for a, c in A], [tuple(range(len(A)))]); q = b['l']/2-w+1; zc = zs
            for t in ([math.pi/2] if b['l'] < 80 else np.linspace(0, math.pi, 5)[1:-1]): x_ = b['x']+q*math.cos(t); L.barreau((b['x']+q*.38*math.cos(t), y+2, zc+q*.38*math.sin(t)), (x_, y+2, _haut(b2, x_, -w+2)), 2.4, 3, mat, UY)
            if b['l'] >= 80 and b['genre'] == 'cintre': L.suit([(b['x']+q*.38*math.cos(t), zc+q*.38*math.sin(t)) for t in np.linspace(math.pi, 0, 7)], [(-y-3, -1.2), (-y-.8, -1.2), (-y-.8, 1.2), (-y-3, 1.2)], mat)
    if fond:
        K = contour(b2, 1, n); v = r.random(); yf = min(y+15, max(b.get('prof', 34)-1, y+6)); L.add(('lueur', r.uniform(.05, .16)) if lum else 'trou', [(a, yf, c) for a, c in K], [tuple(range(len(K)))])
        if v < .55 and rideau: q = x0+b['l']*r.uniform(.3, .6); zz = b['z']+b['h']-b['f']; L.add('toile' if lum else 'laine_laitier', [(x0-1, yf-4, z0), (q, yf-5, z0), (q-b['l']*.06, yf-5, zz), (x0-1, yf-4, zz)], [(0,1,2,3)])
        elif v < .85 and rideau: zz = z0+b['h']*r.uniform(.15, .4); L.boite(x0-1, x1+1, yf-5, yf-3, z0, zz, 'fer_noir' if lum else 'tole_rouillee', '+y-z-x+x')
    L.fin(); return bool(lum)
def verriere(Mx, b, carreau=(42, 52), **k):
    """grande verrière d'atelier : petits fers au pas du carreau, montants forts tous les trois rangs, vasistas"""
    k = {**dict(forts=3, usure=.16, w=6, detail=1), **k}; return fenetre(Mx, b, (max(2, round(b['l']/carreau[0])), max(2, round((b['h']-(b['f'] if b['f'] > 25 else 0))/carreau[1]))), **k)
def oeil_de_boeuf(Mx, b, graine=0, allumee=.3, mat='fonte', **k):
    """œil-de-bœuf dans une baie de genre rond : anneau mouluré boulonné et rayons de fer. Rend True si allumé"""
    L = Lot('Oculus', Mx); L.suit(contour(b, 0, 8)[::-1], [(-4, -3), (5, -3), (6.5, 2), (4.5, 6), (0, 7)], mat, ferme=True); q = b['l']/2+3; L.rivets([(b['x']+q*math.cos(t), -6, b['z']+b['h']/2+q*math.sin(t)) for t in np.arange(8)*np.pi/4], (0,-1,0), 1.7, 'acier'); L.fin(); return fenetre(Mx, b, (3, 1), graine=graine, allumee=allumee, **k)
def volets(Mx, b, ouverture=1., mat='fonte', graine=0, travers=True, cote='gd'):
    """volets de fonte à deux vantaux. ouverture : 0 fermé, 1 rabattu sur le mur. Un vantail peut pendre de travers ou manquer"""
    r = _alea_(graine, *(Mx@V3((b['x'], 1, b['z'])))); w = b['l']/2+(1 if ouverture > .1 else -1); h = b['h']-(b['f'] if b['f'] > 25 else b['f']); g = 6 if ouverture > .5 else 0
    for s, n in ((-1, 'g'), (1, 'd')):
        if n not in cote: continue
        L = Lot('Volet', Mx); u = r.random(); a = 176*ouverture*(1 if u > .25 or not travers else r.uniform(.55, .85)); pend = travers and u > .86; xh = b['x']+s*b['l']/2; T = Matrix.Translation((xh+s*g*.5, -4.5, b['z']))@(Matrix.Rotation(math.radians(s*5), 4, 'Y') if pend else Matrix())@Matrix.Rotation(math.radians(s*a), 4, 'Z')
        x = lambda q: -s*q; B = lambda u0, u1, y0, y1, z0, z1, m, sans='': L.boite(min(x(u0), x(u1)), max(x(u0), x(u1)), y0, y1, z0, z1, m, sans, T)
        B(0, w, -1.2, 1.2, 1, h-1, mat)
        for q0, q1 in ((6, h*.47), (h*.53, h-6)):
            for d in (-1, 1): B(5, w-5, d*1.1-.7, d*1.1+.7, q0, q1, mat, '+y' if d < 0 else '-y')
            for i in range(3): k = q0+(q1-q0)*(i+1)/4; B(9, w-9, -2.5, 2.5, k-1.1, k+1.1, 'fer_noir')
        for q in (h*.2, h*.8): B(-2, w*.72, -2.6, 2.6, q-2, q+2, 'fer_noir'); L.cyl((xh+s*g*.5, -4.5, b['z']+q-5), (xh+s*g*.5, -4.5, b['z']+q+5), 1.7, 'fer_noir', 6); L.boite(min(xh+s, xh+s*7), max(xh+s, xh+s*7), -6, 1, b['z']+q-3, b['z']+q+3, 'fer_noir', '+y')
        L.fin()
def fenetre_muree(Mx, b, mat='refractaire', retrait=9., graine=0):
    """baie murée : brique d'une autre teinte en retrait, reste d'un petit jour ou plaque de saisie"""
    r = _alea_(graine, *(Mx@V3((b['x'], 2, b['z'])))); L = Lot('Muree', Mx); K = contour(b, 1, 8); L.add(mat, [(a, retrait+r.uniform(-.8, .8), c) for a, c in K], [tuple(range(len(K)))]); u = r.random()
    if u < .5: x = b['x']+r.uniform(-.2, .2)*b['l']; z = b['z']+b['h']*.55; L.suit([(x-11, z), (x+11, z), (x+11, z+22), (x-11, z+22)], [(-retrait-1, -2), (-retrait+1.5, -2), (-retrait+1.5, 2), (-retrait-1, 2)], 'fer_noir', ferme=True); L.add('trou', [(x-11, retrait-.95, z), (x+11, retrait-.95, z), (x+11, retrait-.95, z+22), (x-11, retrait-.95, z+22)], [(0,1,2,3)]); [L.boite(x+q-.8, x+q+.8, retrait-1.6, retrait+1, z-1, z+23, 'fer_noir', '+y') for q in (-4, 4)]
    else: z = b['z']+b['h']*.3; L.bosse(b['x']-b['l']*.36, b['x']+b['l']*.36, z, z+b['h']*.3, 1.4, 'tole_rouillee', .5, retrait+.9); L.rivets([(b['x']+q*b['l']*.32, retrait-.5, z+s) for q in (-1, 0, 1) for s in (4, b['h']*.3-4)], (0,-1,0), 1.4, 'acier')
    L.fin()
def bow_window(Mx, x, z, l=210., h=300., sail=75., niveaux=1, graine=0, allumee=.4, mat='fonte', detail=1):
    """oriel de fonte en encorbellement sur consoles, trois pans vitrés, allège rivetée, toit de zinc. Le mur derrière reste plein"""
    c = sail*.62; P = [(-l/2, 0), (-l/2+c, -sail), (l/2-c, -sail), (l/2, 0)]; M0 = dec(Mx, x, 0, z); L = Lot('Oriel', M0); H = h*niveaux
    L.trajet([(a, b, 0) for a, b in P], [(-16, -34), (-12, -30), (-4, -14), (5, -10), (5, 0), (-3, 3)], mat, bouts=False); L.add(mat, [(a*.86, b*.86+1, -33) for a, b in P], [(3,2,1,0)])
    for s in (-1, 1): L.bande([(0, -110), (10, -106), (14, -84), (sail*.7, -40), (sail*.8, -30), (0, -28)], s*(l/2-c)-6, s*(l/2-c)+6, 'fer_noir', y=1)
    for k in range(niveaux):
        L.trajet([(a, b, k*h) for a, b in P], [(-2, h-26), (3, h-24), (3, h-14), (8, h-10), (8, h-2), (-2, h+2)], mat, bouts=False)
        for i, (a, b) in enumerate(zip(P, P[1:])):
            d = V3((b[0]-a[0], b[1]-a[1], 0)); e = d.length; q = M0@pan(((a[0]+b[0])/2, (a[1]+b[1])/2, k*h), (d.y, -d.x, 0)); fenetre(q, baie(0, 88, e-10, h-116, 'droit'), (3 if i == 1 else 2, 4), 'fer_noir', 2, allumee if k or i else allumee, .1, graine*10+k*3+i, 0, w=3.5, rideau=False); G = Lot('Allege', q); G.boite(-e/2, e/2, 0, 3, 0, 89, mat, '+y-z'); G.bosse(-e/2+9, e/2-9, 14, 76, 2.4, 'peinture_verte' if graine % 2 else mat, 1.6); G.couture((-e/2+5, 0, 6), (e/2-5, 0, 6), 18, 1.1, 'fer_noir', fin=True); G.couture((-e/2+5, 0, 83), (e/2-5, 0, 83), 18, 1.1, 'fer_noir', fin=True); G.boite(-e/2, e/2, 1, 5, h-29, h, mat, '+y'); G.fin()
        for a, b in P[1:3]: L.rev([(5, k*h), (5, k*h+84), (3.6, k*h+90), (3.6, k*h+h-32), (6, k*h+h-26)], (a, b, 0), UZ, mat, 8, False)
        for a in (-1, 1): L.boite(a*l/2-4, a*l/2+4, -5, 1, k*h, k*h+h, mat, '+y')
    A = [(a, b, H+1) for a, b in P]; t = [(a*.45, 1, H+46) for a in (-l/2, l/2)]; e = [(a+(-8 if a < 0 else 8)*(b == 0), b-9*(b < 0), H) for a, b in P]; L.add('zinc', e+t, [(0,1,4), (1,2,5,4), (2,3,5)])
    for u, v in ((e[1], t[0]), (e[2], t[1])): L.barreau(u, v, 3, 3, 'zinc')
    L.fin()

# ---------------- 3. portes
_G8 = {**{k: v for k, v in zip('ESAITNRULO', ('1','2','3','4','12','13','14','23','24','34'))}, **{c: f'{i//4+1}{i%4+5}' for i, c in enumerate('DCMPVFBGQHJXYZKW')}, **{str(d): '1234'+''.join(str(5+i) for i in range(4) if d >> (3-i) & 1) for d in range(10)}, '-': '134', '.': '123'}
def grille_huit(txt, Mx, vertical=False, pas=1.8, r=.3, mat='bronze', plaque='laiton_mat', y=0.):
    """texte riveté en Grille à huit (LAN-ECR), centré. Porte : pas 1,8 r 0,3 ; façade : pas 6 r 1 avec plaque=None. vertical : une case par ligne"""
    L = Lot('Grille', Mx); n = len(txt); av = pas*2; ah = pas*4.4; P = []
    for i, c in enumerate(txt.upper()):
        for q in _G8.get(c, ''): q = int(q)-1; P.append(((0 if vertical else (i-(n-1)/2)*av)+(q//4-.5)*pas*.72, y, (((n-1)/2-i)*ah if vertical else 0)+(1.5-q % 4)*pas))
    if plaque: w, h = (av*1.5, n*ah+pas) if vertical else (n*av+pas, ah+pas*.6); L.bosse(-w/2, w/2, -h/2, h/2, .5, plaque, .2, y+.1); P = [(a, y-.38, c) for a, _, c in P]
    L.rivets(P, (0,-1,0), r, mat, True); L.fin()
def _vantail(L, x0, x1, z0, z1, y, mat, detail, s, T=None, hublot=True, plaques=True):
    """vantail de tôle emboutie dans la fenêtre x0..x1. s : côté des gonds (-1 gauche)"""
    w = x1-x0; h = z1-z0; L.boite(x0, x1, y, y+5, z0, z1, mat, '', T); xc = (x0+x1)/2; lo = x1-9 if s < 0 else x0+9; m = 8 if w > 60 else 5
    zp = [(z0+m+8, z0+h*.36), (z0+h*.40, z0+h*(.60 if hublot else .94))] if h > 100 else [(z0+m, z1-m)]
    for a, c in zp: L.bosse(x0+m+3, x1-m-3, a, c, 2.2, mat, 1.8, y+.1, T); L.bosse(x0+m+9, x1-m-9, a+7, c-7, 1.5, mat, 1.2, y-2, T) if detail else None
    for q in (z0+4, z1-4): L.boite(x0, x1, y-1.2, y+.1, q-4, q+4, 'fer_noir', '+y', T)
    if detail:
        p = (0, 26, 15)[detail]; Q = [(a, y-.1, q) for a in (x0+3, x1-3) for q in np.linspace(z0+12, z1-12, max(2, round((h-24)/p)))]+[(a, y-1.2, q) for q in (z0+4, z1-4) for a in np.linspace(x0+4, x1-4, max(2, round(w/p)))]; L.rivets([T@V3(q) for q in Q] if T is not None else Q, (T.to_3x3()@V3((0,-1,0))) if T is not None else (0,-1,0), .9, 'bronze', detail < 2)
    TT = T if T is not None else Matrix(); D = TT.to_3x3()@V3((0,-1,0)); g = lambda a, b, c: TT@V3((a, b, c))
    if hublot and h > 100:
        zh = z0+h*.79; ra = min(w*.2, 17); L.rev([(ra+4, -.5), (ra+4, 2), (ra, 2.6), (ra-1, .3)], g(xc, y, zh), D, 'laiton_mat', 12 if detail else 8, False); L.rev([(ra-.5, .4), (.1, .9)], g(xc, y, zh), D, 'verre_ambre', 12 if detail else 8, False); [L.barreau(g(xc+q, y-2.4, zh-ra-2), g(xc+q, y-2.4, zh+ra+2), 1.4, 1.4, 'fer_noir', D) for q in (-ra*.4, ra*.4)]
        if detail == 2: L.rivets([g(xc+(ra+2)*math.cos(t), y-2.2, zh+(ra+2)*math.sin(t)) for t in np.arange(8)*np.pi/4], D, .9, 'acier')
    if plaques and h > 100:
        for q in (.27, .47, .66): L.bosse(lo-5, lo+5, z0+h*q-9, z0+h*q+9, 3., 'laiton', .5, y+.1, T)
    for q in ((.12, .5, .88) if h > 100 else (.5,)):
        a, c = (x0-1, x0+w*.62) if s < 0 else (x1-w*.62, x1+1); L.boite(a, c, y-2.6, y+.1, z0+h*q-2.4, z0+h*q+2.4, 'fer_noir', '+y', T); L.cyl(g(x0 if s < 0 else x1, y-2, z0+h*q-6), g(x0 if s < 0 else x1, y-2, z0+h*q+6), 2, 'fer_noir', 7)
    return lo
def porte(Mx, b, etat='fermee', mat='peinture_verte', retrait=16., matricule='', graine=0, detail=2, gonds=None, vers='interieur', allumee=.6, ouverture=.0, fond=True, cadre='fer_noir', cycle='ouvre'):
    """porte complète dans une baie de baie_porte(). etat : fermee, ouverte (angle fixe), battante (pivot et cycle ouvre). P1 clapet, P2 et P3 vantail, P4 deux vantaux inégaux et portillon, P5 rideau de lames (ouverture 0 à 1). matricule en Grille à huit sur le jambage droit. Pose l'ancre porte. Rend le pivot ou None"""
    cl = b.get('classe', 'P3'); lp, hp = CLASSES[cl]; r = _alea_(graine, *(Mx@V3((b['x'], 3, b['z'])))); z = b['z']; y = retrait; c = (b['l']-lp)/2; x = b['x']; L = Lot('Dormant', Mx); g = gonds or (-1 if r.random() < .6 else 1); piv = None
    if cl == 'P5': return _rideau(Mx, b, retrait, ouverture, graine, detail, mat, vers)
    mc = 'laiton_mat' if cl == 'P1' else cadre
    for s in (-1, 1): L.boite(x+s*lp/2 if s > 0 else x-lp/2-c-1, x+lp/2+c+1 if s > 0 else x-lp/2, y-5, y+8, z, z+hp+c, mc, '-z')
    L.boite(x-lp/2-1, x+lp/2+1, y-5.5, y+8, z+hp, z+hp+c+(0 if b['imposte'] else 1), mc); L.boite(x-lp/2-c, x+lp/2+c, -3 if cl != 'P1' else -1, y+8, z-1, z+(2 if cl != 'P1' else .6), 'fonte', '-z-x+x', col=False)
    if b['imposte']: fenetre(Mx, dict(b, z=z+hp+c, h=b['h']-hp-c), (4 if lp > 90 else 3, 1), cadre, y, allumee, .05, graine, min(detail, 1), fond)
    def feuille(s, x0, x1, z0, z1, ang, anime, **k):
        nonlocal piv
        xh = x0 if s < 0 else x1; G = Lot('Vantail', Mx); T = None
        if ang: T = Matrix.Translation((xh, y-2, 0))@Matrix.Rotation(math.radians(-s*ang*(1 if vers == 'interieur' else -1)), 4, 'Z')@Matrix.Translation((-xh, 2-y, 0))
        lo = _vantail(G, x0+.4, x1-.4, z0+2.4, z1-.4, y, mat, detail, s, T, **k); TT = T or Matrix(); D = TT.to_3x3()@V3((0,-1,0)); q = lambda a, bb, cc: TT@V3((a, bb, cc)); h = z1-z0
        if h > 100:
            zz = z0+min(105, h*.5); G.rev([(4.5, -.2), (4.5, 1), (2, 1.6), (2, 6)], q(lo, y-2.6, zz), D, 'laiton', 8); G.barreau(q(lo-s*0, y-7.5, zz), q(lo+s*13, y-7.5, zz), 2.6, 1.8, 'laiton', D)
            if detail: xm = (x0+x1)/2; zk = z0+h*.62; G.rev([(4, -.2), (3.6, 1.6), (1.8, 2.4), (1.6, 3.6)], q(xm, y-.1, zk), D, 'fonte', 8); G.tube([q(xm+6*math.sin(t), y-3.2, zk-6.2+6.2*math.cos(t)) for t in np.arange(10)*2*np.pi/10], .95, 'fonte', 5, True); G.rev([(1.7, -.2), (1.4, 1.2)], q(xm, y-1.9, zk-12.6), D, 'laiton', 6)
        O = G.fin()
        if anime:
            p = pivot('porte', Mx@V3((xh, y-2, z0)), None, UZ); attacher(O, p); av = anim.CYCLES.get(cycle); piv = p; k_ = -s*(1 if vers == 'interieur' else -1); f = lambda t: anim.tourner(p, z=k_*100*(lisse01(0, .55, t)*1.06-.06*lisse01(.55, .8, t))); anim.cycle(cycle, 1.6, (lambda t, a=av: (a['pose'](t), f(t))) if av else f, boucle=False)
    ou = etat == 'ouverte'; an = etat == 'battante'; a0 = r.uniform(62, 98)
    if cl == 'P1':
        G = Lot('Clapet', Mx); G.boite(x-14.6, x+14.6, y, y+1.4, z+1, z+29.4, 'tole'); G.bosse(x-10, x+10, z+5, z+25, 1.2, 'tole', .8, y); G.cyl((x-15, y-.5, z+29), (x+15, y-.5, z+29), 1, 'laiton', 6); O = G.fin(); L.rivets([(x+a*16.5, y-5, z+q) for a in (-1, 1) for q in (5, 27)], (0,-1,0), .8, 'laiton'); L.boite(x-1.5, x+1.5, y-3, y+.5, z+25, z+31, 'laiton')
        if an: piv = pivot('clapet', Mx@V3((x, y-.5, z+29)), None, Mx.to_3x3()@UX); attacher(O, piv); av = anim.CYCLES.get(cycle); f = lambda t: anim.tourner(piv, z=70*math.sin(math.pi*min(t*1.4, 1))); anim.cycle(cycle, 1.2, (lambda t, a=av: (a['pose'](t), f(t))) if av else f, boucle=False)
    elif cl == 'P4':
        xm = x+g*-1*(lp/2-40)*1.; xa, xb = (x-lp/2, x+lp/2-40) if g < 0 else (x-lp/2+40, x+lp/2)
        G = Lot('Vantail_fixe', Mx); fx = (xb, x+lp/2) if g < 0 else (x-lp/2, xa); _vantail(G, fx[0]+.4, fx[1]-.4, z+2.4, z+hp-.4, y, mat, detail, -g, None, False, False); q = (xa+xb)/2; G.boite(xa+.4, xa+10, y, y+5, z+2, z+hp-.4, mat); G.boite(xb-10, xb-.4, y, y+5, z+2, z+hp-.4, mat); G.boite(xa+9, xb-9, y, y+5, z+220, z+hp-.4, mat); G.bosse(xa+16, xb-16, z+236, z+hp-14, 2.2, mat, 1.6, y); G.boite(x-lp/2, x+lp/2, y-4, y, z+226, z+232, 'fer_noir', '+y'); G.fin(); feuille(g, q-50, q+50, z, z+220, a0 if ou else 0, an)
    else: feuille(g, x-lp/2, x+lp/2, z, z+hp, a0 if ou else 0, an)
    if fond and (ou or an): L.add('trou', [(x-lp/2-1, 33, z), (x+lp/2+1, 33, z), (x+lp/2+1, 33, z+hp+1), (x-lp/2-1, 33, z+hp+1)], [(0,1,2,3)])
    if etat == 'fermee' and cl != 'P1': L.col(x-lp/2, x+lp/2, y, y+5, z, z+hp)
    if cl != 'P1': L.boite(x+lp/2+c*.3, x+lp/2+c*.7, y-6.5, y-4, z+20, z+hp*.42, 'acier', '+y')   # fente du contrepoids
    L.fin()
    if matricule: grille_huit(matricule, dec(Mx, x+lp/2+c/2, y-5, z+min(158, hp*.8)), True)
    ancre('porte', Mx@V3((x, 0, z)), Mx.to_3x3()@V3((0,-1,0)), classe=cl, largeur=lp, hauteur=hp, vers=vers, etat=etat)
    if cl != 'P1': ancre('poignee', Mx@V3((x-g*(lp/2-9), y-7, z+105)), Mx.to_3x3()@V3((0,-1,0)), parent=piv)
    return piv
def _rideau(Mx, b, y, ouv, graine, detail, mat, vers):
    lp, hp = CLASSES['P5']; r = _alea_(graine, b['x'], 4); x, z = b['x'], b['z']; L = Lot('Rideau', Mx); zb = z+hp*ouv; n = max(1, int((z+hp-zb)/15)); w = lp/2+3
    for i in range(n): q = z+hp-i*15; m = 'peinture_rouge' if 40 < q-z < 90 and r.random() < .8 else 'tole_rouillee' if r.random() < .12 else 'tole'; d = r.uniform(-2, 1) if 60 < q-z < 130 and r.random() < .4 else 0; L.bande([(-y-1, q-15), (-y+1.6, q-13.5), (-y+1.6, q-6), (-y-1, q-1), (-y-1, q)], x-w, x+w, m, bouts=False, y=d)
    L.boite(x-w, x+w, y-2.5, y+2, zb-3, zb+5, 'fer_noir')
    for s in (-1, 1): q = x+s*(lp/2+4.5); L.boite(q-5.5, q+5.5, y-6, y+6, z, z+hp+9, 'fer_noir', '-z'); L.couture((q, y-6, z+15), (q, y-6, z+hp-5), 42, 1.4, 'fer_noir'); L.boite(q-7, q+7, y-9, y+4, z, z+38, 'fonte', '-z')
    L.boite(x-lp/2-9, x+lp/2+9, 1, y+8, z+hp-2, z+hp+10, 'fer_noir', '+y'); L.cyl((x-lp/2-9, y+14, z+hp-6), (x+lp/2+9, y+14, z+hp-6), 15, 'tole', 10)
    if ouv > .05: L.add('trou', [(x-w, 33.5, z), (x+w, 33.5, z), (x+w, 33.5, z+hp), (x-w, 33.5, z+hp)], [(0,1,2,3)])
    if ouv < .5: L.col(x-lp/2, x+lp/2, y-2, y+4, zb, z+hp)
    q = x+lp/2+30; L.boite(q-11, q+11, -13, 1, z+96, z+128, 'fonte', '+y'); L.cyl((q, -13, z+112), (q, -19, z+112), 2.4, 'acier', 8); L.tube([(q+15*math.cos(t), -19, z+112+15*math.sin(t)) for t in np.arange(12)*np.pi/6], 1.2, 'fonte', 5, True); [L.barreau((q-15*math.cos(t), -19, z+112-15*math.sin(t)), (q+15*math.cos(t), -19, z+112+15*math.sin(t)), 1.6, 1.4, 'fonte', UY) for t in (.3, 1.87)]; L.cyl((q+15*math.cos(.8), -18, z+112+15*math.sin(.8)), (q+15*math.cos(.8), -27, z+112+15*math.sin(.8)), 1.3, 'acier_poli', 6); L.cyl((q, -6, z+126), (q, -6, z+hp-4), 1.8, 'acier', 6); L.fin()
    D = Mx.to_3x3()@V3((0,-1,0)); ancre('porte', Mx@V3((x, 0, z)), D, classe='P5', largeur=lp, hauteur=hp, vers=vers, etat='ouverte' if ouv > .5 else 'fermee'); ancre('interaction', Mx@V3((q, -19, z+112)), D, action='treuil_rideau'); return None

# ---------------- 4. conduites de façade
def _tuyau(L, pts, r, mat, coude=0., n=8): L.tube(coudes(pts, coude) if coude else pts, r, mat, n, bouts=True)
def _isolateur(L, x, y, z, s=1.): L.rev([(1.1*s, -5*s), (1.1*s, 0), (3*s, .4*s), (3.2*s, 2*s), (1.8*s, 3*s), (2.6*s, 4*s), (2.4*s, 5.6*s), (1.1*s, 7*s)], (x, y, z), UZ, 'porcelaine', 8)
def porte_conduites(Mx, l, z=320., lyres=(), vannes=(), purges=(), gaz=True, graine=0, detail=1, x=0., pas=120.):
    """corniche porte-conduites aux cotes d'accroche : Capillaire Ø 40 à (y -12, z), câble 110 V sur porcelaine à (y -8, z+25), tube à gaz. lyres, vannes, purges : abscisses. Rend les ancres accroche des deux bouts"""
    r = _alea_(graine, l, z, x); M0 = dec(Mx, x); L = Lot('Porte_conduites', M0); x0, x1 = -l/2, l/2; D = M0.to_3x3(); L.bande([(-1, z-9), (24, z-9), (25, z-8), (25, z-3), (23.6, z-3), (23.6, z-7.6), (-1, z-7.6)], x0, x1, 'fer_noir'); n = max(1, round(l/pas)); C = [min(max(x0+l*i/n, x0+5), x1-5) for i in range(n+1)]
    for i, c in enumerate(C):
        L.bande([(-1, z-34), (3, z-34), (22, z-13), (22, z-8), (-1, z-8)], c-1.2, c+1.2, 'fer_noir'); L.boite(c-4, c+4, -1.4, 1, z-38, z+32, 'fer_noir', '+y'); L.boulon((c, -1.4, z-24), (0,-1,0), 1.5) if detail else None
        L.boite(c-1.6, c+1.6, -14.8, -9.2, z-8, z+2.9, 'fer_noir', '-z'); L.boite(c-1.4, c+1.4, -10, 0, z+15.5, z+17.5, 'fer_noir', '+y'); _isolateur(L, c, -8, z+21)
        if gaz: L.boite(c-1.4, c+1.4, -22.5, -18, z-8, z-1.6, 'fer_noir', '-z')
    P = [(x0, -12, z)]
    for q in sorted(lyres): P += [(q-20, -12, z), (q-20, -12, z+52), (q+20, -12, z+52), (q+20, -12, z)]
    _tuyau(L, P+[(x1, -12, z)], 2., 'cuivre', 9, 8 if detail else 6)
    for q in lyres: [L.rev([(3.6, -1.6), (3.6, 1.6)], (q+s*20, -12, z+14), UZ, 'laiton_mat', 8) for s in (-1, 1)]
    q = x0+r.uniform(10, 60)
    while q < x1-60:                                                       # laine cousue sous toile, par tronçons, jamais complète
        w = r.uniform(50, 190); w = min(w, x1-10-q)
        if r.random() < .6 and not any(q-32 < v < q+w+32 for v in (*lyres, *vannes, *purges)): m = str(r.choice(['laine_laitier', 'toile', 'zinc'])); L.rev([(2.4, 0), (4.3, .8), (4.5, w/2), (4.3, w-.8), (2.4, w)], (q, -12, z), UX, m, 8, False); [L.rev([(4.8, -1), (4.8, 1)], (q+k, -12, z), UX, 'fer_noir', 8, False) for k in np.arange(12, w, 40)]
        q += w+r.uniform(20, 120)
    S = []                                                                 # câble qui pend entre isolateurs
    for a, b in zip(C, C[1:]): S += [(a+(b-a)*t, -8, z+25-r.uniform(3, 7)*4*t*(1-t)) for t in (0, .25, .5, .75)]
    L.tube([(x0, -8, z+25)]*(C[0] > x0+.1)+S+[(C[-1], -8, z+25), (x1, -8, z+25)], .9, 'bitume', 5)
    if gaz: L.cyl((x0, -20, z), (x1, -20, z), 1.7, 'tole_rouillee' if r.random() < .5 else 'peinture_rouge', 6)
    for v in vannes: L.rev([(3.4, -5), (3.4, -4), (2.6, -3.6), (3.8, -1.4), (3.8, 1.4), (2.6, 3.6), (3.4, 4), (3.4, 5)], (v, -12, z), UX, 'laiton', 8); L.cyl((v, -12, z), (v, -28, z), 1.1, 'laiton', 6); L.tube([(v+7*math.cos(t), -28, z+7*math.sin(t)) for t in np.arange(10)*np.pi/5], .9, 'peinture_rouge', 5, True); [L.barreau((v-7*math.cos(t), -28, z-7*math.sin(t)), (v+7*math.cos(t), -28, z+7*math.sin(t)), 1.2, 1., 'peinture_rouge', UY) for t in (0, 1.571)]
    for v in purges: L.fin(); purge(M0, v, z, r.uniform(28, 60), graine)
    L.fin(); return [_ancre('accroche', M0@V3((s*l/2, y, z+q)), D@V3((s, 0, 0)), sorte=k) for s in (-1, 1) for k, y, q in (('vapeur', -12, 0), ('courant', -8, 25))]
def purge(Mx, x, z, h=45., graine=0, debit=.5):
    """pied de purge sous la conduite de vapeur (y -12) : pot, robinet, bec tourné vers la rue, bouffées de vapeur et goutte"""
    L = Lot('Purge', Mx); y = -12; L.rev([(2.6, -2.6), (2.6, 2.6)], (x, y, z), UX, 'laiton_mat', 8); _tuyau(L, [(x, y, z), (x, y, z-h)], 1.3, 'cuivre', 0, 6); L.rev([(1.6, -9), (3.4, -7), (3.6, 4), (1.6, 6)], (x, y, z-h*.55), UZ, 'fonte', 8); L.boite(x-1, x+1, y-7, y-1, z-h*.86, z-h*.8, 'laiton'); _tuyau(L, [(x, y, z-h+2), (x, y, z-h-5), (x, y-9, z-h-9)], 1.2, 'cuivre', 4, 6); L.boite(x-1, x+1, y, 1, z-h*.72, z-h*.66, 'fer_noir', '+y'); L.fin()
    R3 = Mx.to_3x3(); return vapeur(Mx@V3((x, y-9.5, z-h-9.3)), R3@V3((0, -.8, -.35)), debit, .07, 1.6, 'vapeur', .12+.05*(graine % 3))
def descente(Mx, x, z0, z1, r=5.5, mat='zinc', y=None, cuvette=True, dauphin=True, graine=0):
    """descente d'eau à emboîtures et colliers, cuvette en haut, dauphin de fonte en bas ; un tronçon refait d'une autre matière"""
    L = Lot('Descente', Mx); y = y if y is not None else -r-3.5; g = _alea_(graine, x, z0); zb = z0+(95 if dauphin else 0); n = max(1, round((z1-zb)/200)); h = (z1-zb)/n; ref = g.integers(0, n)
    for i in range(n): a = zb+i*h; L.rev([(r, a), (r, a+h-1)], (x, y, 0), UZ, ('tole_rouillee' if g.random() < .5 else 'fer_blanc') if i == ref and n > 1 else mat, 8, False); L.rev([(r+1.4, a+h-8), (r+1.4, a+h)], (x, y, 0), UZ, mat, 8); L.boite(x-r-2, x+r+2, y+r*.2, 1, a+h*.6, a+h*.6+3, 'fer_noir', '+y'); L.rev([(r+.9, a+h*.6), (r+.9, a+h*.6+3)], (x, y, 0), UZ, 'fer_noir', 8, True)
    if dauphin: L.rev([(r+1, z0+14), (r+1, zb-6), (r+2.6, zb-5), (r+2.6, zb)], (x, y, 0), UZ, 'fonte', 8); _tuyau(L, [(x, y, z0+18), (x, y, z0+9), (x, y-14, z0+5)], r+.8, 'fonte', 8); L.boite(x-r-3, x+r+3, y, 1, z0+50, z0+54, 'fonte', '+y')
    if cuvette: L.trajet([(x-9, 1, z1), (x-9, y-r-4, z1), (x+9, y-r-4, z1), (x+9, 1, z1)], [(-3.6, -16), (0, 0), (1.5, 1), (1.5, 5), (-.5, 5), (-.5, 0)], mat, bouts=False); L.boite(x-9, x+9, y-r-4, 1, z1-1, z1, 'trou', '-x+x-y+y-z')
    L.fin(); return Mx@V3((x, y-14, z0+4))
def gaine(Mx, x, z0, z1, l=26., e=16., mat='tole', graine=0):
    """gaine verticale de tôle rivetée (descente de poste, tube à cartouches, gaz) avec brides et trappes de visite"""
    L = Lot('Gaine', Mx); r = _alea_(graine, x, z0); L.boite(x-l/2, x+l/2, -e, 1, z0, z1, mat, '+y'); n = max(1, round((z1-z0)/180))
    for i in range(n+1): q = min(max(z0+(z1-z0)*i/n, z0+2), z1-2); L.boite(x-l/2-2.5, x+l/2+2.5, -e-2.5, 1, q-2, q+2, 'fer_noir', '+y'); L.rivets([(x+a*(l/2-3), -e-2.5, q) for a in (-1, 0, 1)], (0,-1,0), 1.1, 'acier', True)
    q = z0+min(140, (z1-z0)*.5); L.bosse(x-l/2+4, x+l/2-4, q, q+34, 1.6, 'tole_rouillee' if r.random() < .5 else 'peinture_verte', .5, -e); L.rivets([(x+a*(l/2-6), -e-1.6, q+b) for a in (-1, 1) for b in (3, 31)], (0,-1,0), 1.2, 'laiton'); L.fin()
def compteur(Mx, x, z, valeur=.4, genre='vapeur', detail=1, graine=0):
    """compteur scellé sur sa planche de fonte : cadran, plomb, tuyaux d'arrivée et de départ. genre : vapeur ou courant. Pose une ancre interaction"""
    L = Lot('Compteur', Mx); L.bosse(x-17, x+17, z-22, z+24, 3, 'fonte', 1.2, .5); L.rev([(12, 0), (12, 7), (13, 7.6), (13, 9.6), (11, 10)], (x, -2, z+4), (0,-1,0), 'laiton' if genre == 'vapeur' else 'peinture_noire', 12, False); L.rev([(12.4, 8), (.1, 8)], (x, -2, z+4), (0,-1,0), 'email_blanc', 12, False); a = math.radians(225-270*valeur); c, s = math.cos(a), math.sin(a); L.rev([(1.3, 7), (1.2, 8.7)], (x, -2, z+4), (0,-1,0), 'laiton', 6); L.add('encre', [(x-2*c-.6*s, -10.2, z+4-2*s+.6*c), (x-2*c+.6*s, -10.2, z+4-2*s-.6*c), (x+9*c, -10.2, z+4+9*s)], [(0,1,2)])
    for k in range(11): t = math.radians(225-27*k); u, v = math.cos(t), math.sin(t); w = .5 if k % 5 == 0 else .25; L.add('encre_rouge' if k > 8 else 'encre', [(x+8*u-w*v, -10.12, z+4+8*v+w*u), (x+8*u+w*v, -10.12, z+4+8*v-w*u), (x+11.4*u+w*v, -9.96, z+4+11.4*v-w*u), (x+11.4*u-w*v, -9.96, z+4+11.4*v+w*u)], [(0,1,2,3)])
    m = 'cuivre' if genre == 'vapeur' else 'bitume'; q = 1.6 if genre == 'vapeur' else .9; _tuyau(L, [(x-9, -6, z-10), (x-9, -6, z-48), (x-9, 1, z-52)], q, m, 5, 6); _tuyau(L, [(x+9, -6, z+10), (x+9, -6, z+50), (x+9, 1, z+54)], q, m, 5, 6); L.boite(x-3, x+3, -5, -2, z-19, z-13, 'zinc', '+y'); [L.boulon((x+a*14, -2.5, z+1+b*20), (0,-1,0), 1.1) for a in (-1, 1) for b in (-1, 1)]; L.fin(); return ancre('interaction', Mx@V3((x, -12, z+4)), Mx.to_3x3()@V3((0,-1,0)), action='lire_compteur')
def bouche_purge(Mx, x, z=22., genre='mur', debit=1.2, rythme=.08):
    """bouche de purge de façade : bride de fonte à lames, coulure de calcaire, jet de vapeur par bouffées au ras du trottoir"""
    L = Lot('Bouche_purge', Mx); L.rev([(15, -1), (15, 3), (12, 4), (10, 4), (9.5, 0)], (x, 0, z), (0,-1,0), 'fonte', 12, False); L.rev([(10, .5), (.1, .5)], (x, 0, z), (0,-1,0), 'trou', 12, False); [L.boite(x-math.sqrt(100-q*q), x+math.sqrt(100-q*q), -4.5, -1, z+q-.9, z+q+.9, 'fonte') for q in (-6, -2, 2, 6)]; L.rivets([(x+13.2*math.cos(t), -3.6, z+13.2*math.sin(t)) for t in np.arange(6)*np.pi/3], (0,-1,0), 1.3, 'acier'); L.bosse(x-7, x+5, max(z-60, 0) if z < 60 else z-60, z-13, .5, 'laine_laitier', .4, .2) if z > 40 else None; L.fin(); return vapeur(Mx@V3((x, -5, z)), Mx.to_3x3()@V3((0, -1, .12)), debit, .16, 2.2, 'vapeur', rythme)

# ---------------- 5. ossature, planchers, charpentes
def poteau(p, h=360., c=24., mat='fer_noir', detail=1, trappe=True, col=True, tete=True):
    """poteau-descente : caisson riveté creux de côté c posé en p, socle boulonné, trappe de condensat, platine en tête. Rend le point du dessus"""
    L = Lot('Poteau', Matrix.Translation(V3(p))); a = c/2; L.boite(-a, a, -a, a, 0, h, mat, '-z+z'); 
    for u, v in ((-1,-1), (1,-1), (1,1), (-1,1)): L.boite(min(u*a*1.06, u*a*.62), max(u*a*1.06, u*a*.62), min(v*a*1.06, v*a*.62), max(v*a*1.06, v*a*.62), 3, h, mat, '-z+z')
    if detail:
        k = 30 if detail == 1 else 12
        for d, t in (((0,-1,0), UX), ((1,0,0), UY), ((0,1,0), UX), ((-1,0,0), UY)):
            for s in (-1, 1): L.couture(V3(d)*a*1.06+t*s*a*.84+UZ*40, V3(d)*a*1.06+t*s*a*.84+UZ*(h-16), k, 1.2, 'fer_noir', d, fin=True)
    w = c*.95; L.boite(-w, w, -w, w, 0, 3, 'fonte', '-z'); L.trajet([(-a, -a, 0), (a, -a, 0), (a, a, 0), (-a, a, 0)], [(8, 3), (6, 7), (2.5, 24), (2.5, 28), (0, 30)], 'fonte', True); [L.boulon((u*w*.82, v*w*.82, 3), UZ, 2) for u in (-1, 1) for v in (-1, 1)]
    if tete: L.boite(-w, w, -w, w, h-3, h, mat); [L.boulon((u*w*.82, v*w*.82, h-3), -UZ, 1.8) for u in (-1, 1) for v in (-1, 1)] if detail else None
    if trappe: L.bosse(-a*.55, a*.55, 44, 66, 2, 'laiton_mat', .5, -a*.99); L.rivets([(u*a*.42, -a*.99-2, z) for u in (-1, 1) for z in (47, 63)], (0,-1,0), 1.1, 'acier'); L.cyl((0, -a+2, 41), (0, -a-7, 38), 1.4, 'laiton', 6)
    if col: L.col(-a, a, -a, a, 0, h)
    L.fin(); return V3(p)+UZ*h
def colonne(p, h=360., r=11., mat='fonte', bras=4, l_bras=45., cannelee=True, col=True, n=14):
    """colonne de fonte à base, fût galbé et chapiteau, bras : consoles ajourées en tête (0, 2 selon X, 4). Rend le point du dessus"""
    L = Lot('Colonne', Matrix.Translation(V3(p))); L.boite(-r*1.7, r*1.7, -r*1.7, r*1.7, 0, 6, mat, '-z'); L.rev([(r*1.6, 6), (r*1.65, 11), (r*1.35, 14), (r*1.4, 18), (r*1.12, 21), (r*1.12, 95), (r*1.3, 97), (r*1.3, 101), (r, 104), (r*.84, h-52), (r*1.05, h-50), (r*1.05, h-46), (r*.84, h-44), (r*.88, h-26), (r*1.5, h-10), (r*1.5, h-6)], (0,0,0), UZ, mat, n, False)
    if cannelee: [L.boite(r*.86, r*1.16, -.9, .9, 24, 92, mat, '-x', Matrix.Rotation(t, 4, 'Z')) for t in np.arange(8)*np.pi/4]
    L.boite(-r*1.75, r*1.75, -r*1.75, r*1.75, h-6, h, mat)
    for i in range(bras):
        T = Matrix.Rotation(i*(math.pi if bras == 2 else math.pi/2), 4, 'Z')@_FA; A = [(r*.8, h-l_bras-8), (r*1.1, h-l_bras-8)]+[(r*1.1+(l_bras)*(1-math.cos(t)), h-l_bras-8+l_bras*math.sin(t)) for t in np.linspace(.3, 1.571, 5)]+[(r*1.1+l_bras, h-2), (r*.8, h-2)]; L.prisme([(a, b) for a, b in A], 3.6, mat, T@Matrix.Translation((0, 0, -1.8)), True); L.rev([(5.5, -2.6), (5.5, 2.6)], (T@V3((r+9, h-14, 0))), T.to_3x3()@UZ, mat, 8)
    if col: L.col(-r, r, -r, r, 0, h)
    L.fin(); return V3(p)+UZ*h
_I = lambda h, l, e=2.: [(-l/2, 0), (l/2, 0), (l/2, e), (e*.45, e), (e*.45, h-e), (l/2, h-e), (l/2, h), (-l/2, h), (-l/2, h-e), (-e*.45, h-e), (-e*.45, e), (-l/2, e), (-l/2, 0)]
def poutre_i(a, b, h=24., l=12., mat='fer_noir', rivets_pas=0.):
    """poutre en I de a à b (points du dessous)"""
    L = Lot('Poutre_I'); L.trajet([a, b], _I(h, l), mat); a, b = V3(a), V3(b)
    if rivets_pas: s = (b-a).normalized().cross(UZ); [L.couture(a+s*q*l*.36, b+s*q*l*.36, rivets_pas, 1.2, mat, (0,0,-1), True) for q in (-1, 1)]
    L.fin()
def poutre_treillis(a, b, h=36., l=20., mat='fer_noir', detail=1, pas=None):
    """poutre treillis rivetée de a à b (axe du dessous) : membrures en cornières, diagonales à 45°, goussets"""
    a, b = V3(a), V3(b); d = b-a; T = base3(a, d, UZ); L = Lot('Treillis', T); W = d.length; n = max(2, round(W/(pas or h))); n += n % 2; p = W/n
    for z, s in ((0, 1), (h, -1)): L.boite(0, W, -l/2, l/2, z-.7, z+.7, mat); [L.boite(0, W, y-.6, y+.6, z if s > 0 else z-6, z+6 if s > 0 else z, mat, '-x+x') for y in (-l/2+2, l/2-2)]
    for i in range(n):
        z0, z1 = (3, h-3) if i % 2 == 0 else (h-3, 3)
        for y in (-l/2+3.4, l/2-3.4): L.barreau((i*p+2, y, z0), ((i+1)*p-2, y, z1), 1.2, 5, mat, UZ, False)
    if detail:
        for i in range(n+1):
            z = 0 if i % 2 == 0 else h; s = 1 if z == 0 else -1
            for y, q in ((-l/2+1.2, -1), (l/2-1.2, 1)): x = min(max(i*p, 9), W-9); L.boite(x-9, x+9, y-.5, y+.5, min(z, z+s*13), max(z, z+s*13), mat); L.rivets([(x+u, y+q*.5, z+s*v) for u, v in ((-6, 4), (6, 4), (0, 9))], (0, q, 0), 1.2, 'fer_noir', True)
    for x in (4, W-4): L.boite(x-1.5, x+1.5, -l/2+2, l/2-2, 0, h, mat)
    L.fin()
def voutains(x0, x1, y0, y1, z, pas=120., fleche=14., mat='brique', poutre='fer_noir', h=22.):
    """plafond à voûtains de brique entre poutres en I parallèles à Y, sous-face des clés à la cote z"""
    L = Lot('Voutains'); n = max(1, round((x1-x0)/pas)); p = (x1-x0)/n; Ra = (p*p/4+fleche**2)/(2*fleche); a = math.asin(p/2/Ra); k = 6
    for i in range(n):
        xc = x0+(i+.5)*p; t = np.linspace(-a, a, k+1); X = [(xc+Ra*math.sin(q), z-Ra+Ra*math.cos(q)) for q in t]; V = []; U = []; ny = max(1, round((y1-y0)/200)); Y = np.linspace(y0, y1, ny+1)
        for y in Y: V += [(u, y, v) for u, v in X]; U += [(y*.01, Ra*q*.01) for q in t]
        L.add(mat, V, [(j*(k+1)+m, (j+1)*(k+1)+m, (j+1)*(k+1)+m+1, j*(k+1)+m+1) for j in range(ny) for m in range(k)], U)
    for i in range(n+1): x = min(max(x0+i*p, x0+5), x1-5); L.trajet([(x, y0, z-fleche-3), (x, y1, z-fleche-3)], _I(h, 11), poutre)
    L.fin()
def plancher(x0, x1, y0, y1, z, mat='plaque_sol', ep=2., trou=None, pas=(120, 240), solives=True, col=True, Mx=None, graine=0):
    """plancher de tôle larmée par plaques jointives vissées, dessus à la cote z, solives dessous. trou=(x0, x1, y0, y1) : trémie. Mx : repère local facultatif"""
    L = Lot('Plancher', Mx); r = _alea_(graine, x0, y0, z); R_ = [(x0, x1, y0, y1)] if not trou else [q for q in ((x0, x1, y0, trou[2]), (x0, x1, trou[3], y1), (x0, trou[0], trou[2], trou[3]), (trou[1], x1, trou[2], trou[3])) if q[1]-q[0] > 1 and q[3]-q[2] > 1]
    for a, b, c, d in R_:
        X = np.linspace(a, b, max(1, round((b-a)/pas[0]))+1); Y = np.linspace(c, d, max(1, round((d-c)/pas[1]))+1); L.boite(a, b, c, d, z-ep, z-.5, 'fer_noir' if mat in ('plaque_sol','tole') else mat, col=False)
        if col: L.col(a, b, c, d, z-12, z)
        for i in range(len(X)-1):
            for j in range(len(Y)-1): h = r.uniform(-.15, .2); m = mat if r.random() > .05 or mat != 'plaque_sol' else 'tole_rouillee'; L.boite(X[i]+.4, X[i+1]-.4, Y[j]+.4, Y[j+1]-.4, z-.7, z+h, m, '-z')
        if solives:
            for x in X[::1]: x = min(max(x, a+3), b-3); L.boite(x-3, x+3, c, d, z-ep-12, z-ep, 'fer_noir', '+z')
    L.fin()
def caillebotis(x0, x1, y0, y1, z, pas=5., mat='fer_noir', col=True, Mx=None):
    """caillebotis de fer plat à claire-voie, dessus à la cote z. Compter 150 triangles au m² (pas 5)"""
    L = Lot('Caillebotis', Mx); L.boite(x0, x1, y0, y0+1, z-4, z, mat); L.boite(x0, x1, y1-1, y1, z-4, z, mat); n = max(2, round((x1-x0)/pas)); [L.boite(q-.3, q+.3, y0, y1, z-3.4, z-.1, mat, '-z-y+y') for q in np.linspace(x0+.4, x1-.4, n+1)]; [L.boite(x0, x1, q-.5, q+.5, z-2.4, z-.8, mat, '-x+x') for q in np.arange(y0+30, y1-10, 30)]
    if col: L.col(x0, x1, y0, y1, z-10, z)
    L.fin()
def console(Mx, x, z, sail=120., mat='fer_noir', essai=True):
    """console à tirant : bras de fer au niveau z (dessus), tirant à 45° et contrefiche, plaques d'ancrage traversantes"""
    L = Lot('Console', Mx); y = -sail; L.boite(x-4, x+4, y, 1, z-12, z-11, mat, '+y'); L.boite(x-4, x+4, y, 1, z-1, z, mat, '+y'); L.boite(x-.8, x+.8, y, 1, z-11, z-1, mat, '+y'); h = min(sail*.8, 95); L.barreau((x, 0, z-h), (x, y*.72, z-11), 4, 4, mat); L.bosse(x-12.5, x+12.5, z-h-14, z-h+11, 2, 'fonte', .8, .3); L.bosse(x-12.5, x+12.5, z-19, z+8, 2, 'fonte', .8, .3); [L.boulon((x+a*8, -1.7, z+q), (0,-1,0), 1.9, 'porcelaine' if essai and a < 0 and q > 0 else 'fer_noir') for a in (-1, 1) for q in (4, -h-9)]; L.bande([(6, z-h+4), (16, z-34), (30, z-20), (30, z-14), (1, z-14), (1, z-h+4)], x-.6, x+.6, mat); L.fin()
def ferme(a, b, fleche=140., mat='fer_noir', n=4):
    """ferme de toit de a à b (appuis) : arbalétriers, entrait, poinçon, contrefiches et goussets. Rend le faîte"""
    a, b = V3(a), V3(b); L = Lot('Ferme'); m = a.lerp(b, .5); f = m+UZ*fleche; s = (b-a).normalized().cross(UZ)
    for c in (a, b): L.barreau(c, f, 9, 9, mat); [L.barreau(c.lerp(f, k/n), c.lerp(m, k/n), 4, 4, mat) for k in range(1, n)]; [L.barreau(c.lerp(f, k/n), c.lerp(m, (k+1)/n), 4, 4, mat) for k in range(1, n-1)]
    L.barreau(a, b, 5, 5, mat); L.barreau(m, f, 5, 5, mat)
    for c in (a, b, f, m): T = base3(c, b-a, UZ); L.boite(-13, 13, -5.2, 5.2, -11, 11, mat, T=T); L.rivets([T@V3((u, -5.2, v)) for u in (-8, 8) for v in (-6, 6)], -(T.to_3x3()@UY), 1.4, mat, True)
    L.fin(); return f

# ---------------- 6. circulation
def garde_corps(pts, h=110., pas=120., mat='fer_noir', genre='tube', main='laiton_mat', col=True, ferme=False, L=None):
    """garde-corps le long d'un tracé (points au sol, en pente admis). genre : tube (trois lisses), barreaux (verticaux tous les 15), croix (panneaux en X). main : matière de la main courante"""
    L0 = L; L = L or Lot('Garde_corps'); P = [V3(p) for p in pts]+([V3(pts[0])] if ferme else [])
    for i, (a, b) in enumerate(zip(P, P[1:])):
        d = b-a; w = math.hypot(d.x, d.y); n = max(1, round(w/pas)); Q = [a.lerp(b, k/n) for k in range(n+1)]
        for q in (Q if i == len(P)-2 and not ferme else Q[:-1]): L.cyl(q-UZ*1.5, q+UZ*(h-3), 1.7, mat, 6, False); L.rev([(4.5, -.5), (4.5, 1.2), (2.4, 3)], q, UZ, mat, 6, False); L.rev([(1.7, h-6), (3, h-3.6), (3, h-.6), (1.7, h+1.4)], q, UZ, mat, 6)
        u = UZ*(h-2); L.cyl(a+u, b+u, 2.1, main, 6); 
        if genre == 'tube': [L.cyl(a+UZ*z, b+UZ*z, 1.2, mat, 5, False) for z in (h*.36, h*.67)]
        else: [L.cyl(a+UZ*z, b+UZ*z, 1.2, mat, 5, False) for z in (12, h-16)]
        if genre == 'barreaux': m = max(1, round(w/15)); [L.barreau(a.lerp(b, (k+.5)/m)+UZ*12, a.lerp(b, (k+.5)/m)+UZ*(h-16), 1.3, 1.3, mat, bouts=False) for k in range(m)]
        if genre == 'croix': [L.barreau(q+UZ*z0, v+UZ*z1, .9, 2.4, mat, bouts=False) for q, v in zip(Q, Q[1:]) for z0, z1 in ((12, h-16), (h-16, 12))]
        T = base3(a, d, UZ); L.barreau(a+UZ*5, b+UZ*5, .5, 10, mat)
        if col: L.col(0, d.length, -3, 3, 0, h, T)
    if L0 is None: L.fin()
def passerelle(a, b, larg=150., suspentes=230., gc='tube', plaque=True, treillis=False):
    """passerelle de a à b (axe du dessus du tablier) : longerons en U, tôle larmée, garde-corps, suspentes de la hauteur donnée, à portique que l'appelant doit tenir (0 = sans, tablier posé sur appuis). Pose les ancres chemin et la plaque de charge"""
    a, b = V3(a), V3(b); d = b-a; W = d.length; T = base3(a, d, UZ); L = Lot('Passerelle', T); 
    for s in (-1, 1): y = s*larg/2; L.trajet([(0, y, 0), (W, y, 0)] if s < 0 else [(W, y, 0), (0, y, 0)], [(-6, -15), (0, -15), (0, 0), (-6, 0), (-6, -1.4), (-1.2, -1.4), (-1.2, -13.6), (-6, -13.6), (-6, -15)], 'fer_noir'); L.couture((8, y+s*.1, -3.5), (W-8, y+s*.1, -3.5), 30, 1.2, 'fer_noir', (0, s, 0), True)
    n = max(1, round(W/120)); [L.boite(x-3, x+3, -larg/2+1, larg/2-1, -12, -1.4, 'fer_noir', '-y+y') for x in np.linspace(3, W-3, n+1)]; L.fin(); plancher(0, W, -larg/2+1.4, larg/2-1.4, 0, solives=False, pas=(120, 200), Mx=T, col=False, graine=W); L.col(0, W, -larg/2, larg/2, -14, 0)
    for s in (-1, 1):
        c = T.to_3x3()@V3((0, s*(larg/2-4), 0)); garde_corps([a+c, b+c], genre=gc)
        if treillis: poutre_treillis(a+c*1.1-UZ*52, b+c*1.1-UZ*52, 36, 10)
        if suspentes:
            for x in (22, W-22): L.cyl((x, s*(larg/2+4), -12), (x, s*(larg/2+4), suspentes), .9, 'acier', 6); L.boite(x-3, x+3, s*(larg/2+2)-4, s*(larg/2+2)+4, -17, -9, 'bronze'); L.rev([(2, 58), (2, 70)], (x, s*(larg/2+4), 0), UZ, 'laiton', 6)
    if suspentes: [L.boite(x-5, x+5, -larg/2-14, larg/2+14, suspentes-3, suspentes+7, 'fer_noir') for x in (22, W-22)]
    L.fin(); R3 = T.to_3x3()
    if plaque: panneau('cons_plancher', T@V3((40, -larg/2-5.2, 80)), R3@V3((0,-1,0)), 30, UZ); L = Lot('Plaque_charge', T); L.bosse(24, 56, 71, 89, 1.2, 'laiton_mat', .4, -larg/2-3.4); L.boite(24, 56, -larg/2-3.6, -larg/2+5, 72, 75, 'fer_noir'); L.fin()
    i = f'p{int(a.x)}_{int(a.y)}_{int(a.z)}'; ancre('chemin', a, (0,0,1), UY, id=i+'a', liens=i+'b', charge=600); ancre('chemin', b, (0,0,1), UY, id=i+'b', liens=i+'a', charge=600); return T
def coursive(Mx, l, z, sail=120., x=0., pas=240., gc='tube', bouts='gd', claire=False):
    """coursive en encorbellement sur consoles à tirant, dessus à la cote z, garde-corps en rive et aux bouts g, d. claire : caillebotis au lieu de tôle"""
    M0 = dec(Mx, x); n = max(1, round(l/pas)); [console(M0, min(max(-l/2+l*i/n, -l/2+14), l/2-14), z-3, sail-4) for i in range(n+1)]; (caillebotis if claire else plancher)(-l/2, l/2, -sail, 0, z, Mx=M0, **({} if claire else dict(solives=False, pas=(120, 150)))); L = Lot('Rive', M0); L.bande([(sail, z-16), (sail+1.2, z-16), (sail+1.2, z+1), (sail, z+1)], -l/2, l/2, 'fer_noir'); L.fin()
    P = [(-l/2+3, -4, z)]*('g' in bouts)+[(-l/2+3, -sail+4, z), (l/2-3, -sail+4, z)]+[(l/2-3, -4, z)]*('d' in bouts); garde_corps([M0@V3(p) for p in P], genre=gc); i = f'c{int(M0.translation.x)}_{int(M0.translation.y)}_{int(z)}'
    for s, k, j in ((-1, 'a', 'b'), (1, 'b', 'a')): ancre('chemin', M0@V3((s*(l/2-60), -sail/2, z)), (0,0,1), UY, id=i+k, liens=i+j, charge=600)
def escalier(Mx, larg=120., n=10, marche=(18., 30.), mat='plaque_sol', limon='fer_noir', gc='gd', pleine=False, genre='tube', col=True):
    """volée droite : Mx au pied (milieu du premier nez), elle monte vers +Y local. marche=(hauteur, giron). gc : côtés munis d'un garde-corps. Rampe de collision incluse. Rend le repère du haut"""
    h, g = marche; H = n*h; W = n*g; L = Lot('Escalier', Mx); a = math.atan2(H, W)
    for i in range(n): y, z = i*g, (i+1)*h; L.boite(-larg/2, larg/2, y-2, y+g+.5, z-3, z, mat); L.boite(-larg/2, larg/2, y-2.6, y-1.6, z-4, z+.3, 'acier', '+y'); L.boite(-larg/2, larg/2, y+g-1, y+g, z-1, z+h-3, limon) if pleine else None
    for s in (-1, 1): x = s*(larg/2+1.5); L.prisme([(-6, -0), (18, 0), (W+6, H-26), (W+6, H+2), (W-10, H+2), (-6, 14)], 3, limon, Matrix.Translation((x-1.5, 0, 0))@Matrix(((0,0,1,0), (1,0,0,0), (0,1,0,0), (0,0,0,1))), True); L.rivets([(x+s*1.5, i*g+g*.5, i*h+h*.5+q) for i in range(n) for q in (4,)], (s, 0, 0), 1.3, limon, True)
    if col: L.pente((0, -g*.4, 0), (0, W-g*.4+1, H), larg)
    L.fin()
    for c, s in (('g', -1), ('d', 1)):
        if c in gc: garde_corps([Mx@V3((s*(larg/2+1.5), 6, h)), Mx@V3((s*(larg/2+1.5), W-2, H))], genre=genre, pas=150)
    return dec(Mx, y=W, z=H)
def escalier_u(Mx, niveaux=2, hn=360., larg=120., jour=20., palier=130., marche_g=28., gc='tube', portiques=True):
    """escalier en U : deux volées par niveau de hn. Mx au pied de la première volée (à gauche), il monte vers +Y puis revient. Encombrement (2 larg + jour + 6) x (volée + 2 paliers). Rend la liste des repères des paliers d'étage"""
    n = round(hn/36); h = hn/(2*n); W = n*marche_g; dx = larg+jour; out = []; xc = dx/2
    for k in range(niveaux):
        z = k*hn; escalier(dec(Mx, 0, 0, z), larg, n, (h, marche_g), gc='gd', genre=gc); plancher(-larg/2-3, dx+larg/2+3, W, W+palier, z+hn/2, Mx=Mx, pas=(130, 130)); escalier(dec(Mx, dx, W, z+hn/2)@Matrix.Rotation(math.pi, 4, 'Z'), larg, n, (h, marche_g), gc='gd', genre=gc); plancher(-larg/2-3, dx+larg/2+3, -palier, 0, z+hn, Mx=Mx, pas=(130, 130)); q = lambda P: [Mx@V3(p) for p in P]
        e = larg/2; garde_corps(q([(-e, W+4, z+hn/2), (-e, W+palier-4, z+hn/2), (dx+e, W+palier-4, z+hn/2), (dx+e, W+4, z+hn/2)]), genre=gc); garde_corps(q([(-e, -4, z+hn), (-e, -palier+4, z+hn)]), genre=gc); garde_corps(q([(dx+e, -4, z+hn), (dx+e, -palier+4, z+hn)]), genre=gc)
        if k == niveaux-1: garde_corps(q([(-e, -3, z+hn), (dx-e-4, -3, z+hn)]), genre=gc)
        out.append(dec(Mx, xc, -palier, z+hn))
    if portiques: [poteau(Mx@V3((x, y, 0)), niveaux*hn+(0 if y < 0 else -hn/2), 16, detail=0, trappe=False) for x in (-larg/2-12, dx+larg/2+12) for y in (-palier+8, W+palier-8)]
    return out
def echelle(Mx, x, z0, z1, larg=42., recul=18., crinoline=True, mat='fer_noir'):
    """échelle de fer scellée au mur, crinoline à partir de 2,2 m. Pose les ancres interaction du bas et du haut"""
    L = Lot('Echelle', dec(Mx, x)); y = -recul; [L.boite(s*larg/2-.8, s*larg/2+.8, y-2.5, y+2.5, z0, z1+(100 if crinoline else 0), mat, '-z') for s in (-1, 1)]; [L.cyl((-larg/2, y, z), (larg/2, y, z), 1.1, 'acier', 6, False) for z in np.arange(z0+28, z1+1, 30)]
    for z in np.linspace(z0+40, z1-20, max(2, round((z1-z0)/200))): [L.boite(s*larg/2-1, s*larg/2+1, y, 1, z-2, z+2, mat, '+y') for s in (-1, 1)]
    if crinoline and z1-z0 > 300:
        Z = np.linspace(z0+225, z1+95, max(2, round((z1-z0-130)/95)+1)); A = np.linspace(-.35, math.pi+.35, 8); C = [(-larg/2, y)]+[(-36*math.cos(t), y-38-32*math.sin(t)) for t in A]+[(larg/2, y)]
        for z in Z: L.trajet([(a, b, z) for a, b in C], [(-.4, -2.5), (.4, -2.5), (.4, 2.5), (-.4, 2.5), (-.4, -2.5)], mat)
        for i in (2, 4, 5, 7): L.boite(C[i][0]-1.6, C[i][0]+1.6, C[i][1]-.5, C[i][1]+.5, Z[0], Z[-1], mat, '-z')
    L.fin(); D = Mx.to_3x3()@V3((0,-1,0)); [ancre('interaction', Mx@V3((x, y-20, z)), D, action='echelle', sens=k) for z, k in ((z0, 'monter'), (z1, 'descendre'))]
def ascenseur(p, h, l=180., prof=180., cabine=0., niveaux=360., mat='fer_noir', detail=1):
    """ascenseur à gaine ajourée posé en p (centre) : pylône treillis, cabine à grille au niveau donné, contrepoids, câbles, poulie. Ouvert vers -Y"""
    L = Lot('Ascenseur', Matrix.Translation(V3(p))); a, b = l/2, prof/2; C = [(-a, -b), (a, -b), (a, b), (-a, b)]; n = max(1, round(h/niveaux)); H = np.linspace(0, h, n+1)
    for x, y in C: L.boite(x-6, x+6, y-6, y+6, 0, h, mat, '-z')
    for k, z in enumerate(H):
        for i in range(4): (x0, y0), (x1, y1) = C[i], C[(i+1) % 4]; L.barreau((x0, y0, max(z-5, 6)), (x1, y1, max(z-5, 6)), 6, 10, mat) if k or i else None
        if k < n:
            for i in (1, 2, 3): (x0, y0), (x1, y1) = C[i], C[(i+1) % 4]; m = (z+H[k+1])/2; [L.barreau((x0, y0, u), (x1, y1, v), 1.2, 5, mat, bouts=False) for u, v in ((z, m), (m, z), (m, H[k+1]), (H[k+1], m))]; L.barreau((x0, y0, m), (x1, y1, m), 4, 5, mat, bouts=False)
    c0 = cabine+2; u, v = a-14, b-14; L.boite(-u, u, -v, v, c0-8, c0, 'plaque_sol'); L.boite(-u, u, -v, v, c0+232, c0+240, 'tole'); [L.boite(x*u-2.5, x*u+2.5, y*v-2.5, y*v+2.5, c0, c0+233, 'laiton_mat', '-z+z') for x in (-1, 1) for y in (-1, 1)]; [L.boite(s*u-1, s*u+1, -v, v, c0, c0+95, 'peinture_verte') for s in (-1, 1)]; L.boite(-u, u, v-1, v+1, c0, c0+95, 'peinture_verte'); [L.boite(s*u-.6, s*u+.6, q-.6, q+.6, c0+95, c0+232, mat, '-z+z') for s in (-1, 1) for q in np.linspace(-v+12, v-12, 8)]; [L.barreau((-u+q*2*u/6, -v, c0), (-u+(q+1)*2*u/6, -v, c0+200), .8, 2.4, mat, bouts=False) for q in range(3)]; [L.barreau((-u+(q+1)*2*u/6, -v, c0), (-u+q*2*u/6, -v, c0+200), .8, 2.4, mat, bouts=False) for q in range(3)]
    for s in (-1, 1): L.cyl((s*5, 0, c0+238), (s*5, 0, h+22), .9, 'acier', 5, False); L.boite(s*(u+6)-2.2, s*(u+6)+2.2, -3, 3, 0, h, 'acier', '-z'); L.boite(s*u-2 if s > 0 else -u-7, u+7 if s > 0 else -u+2, -6, 6, c0+100, c0+120, 'fonte')
    zc = min(max(h-cabine-150, 80), h-260); L.boite(-34, 34, b-13, b-6.5, zc, zc+150, 'fonte'); [L.cyl((s*5, b-10, zc+148), (s*5, b-10, h+22), .9, 'acier', 5, False) for s in (-1, 1)]
    L.boite(-a-10, a+10, -b-10, b+10, h, h+8, mat); r = (b-10)/2; o = tour('Poulie', [(3, -9), (r, -9), (r, -6), (r-3, -5), (r-3, 5), (r, 6), (r, 9), (3, 9)], Matrix.Translation(V3(p)+V3((0, r, h+30)))@Matrix.Rotation(math.pi/2, 4, 'Y'), 'fonte', 20); rotor(o, .02); L.cyl((-34, r, h+30), (34, r, h+30), 4, 'acier', 8); [L.boite(s*26-5, s*26+5, r-12, r+12, h+7, h+36, 'fonte', '-z') for s in (-1, 1)]
    for s in (-1, 1): L.col(s*a-6, s*a+6, -b, b, 0, h)
    L.col(-a, a, b-6, b+6, 0, h); L.col(-u, u, -v, v, c0-8, c0); L.fin(); q = V3(p); ancre('interaction', q+V3((a+14, -b-6, 120)), (0,-1,0), action='appeler_ascenseur'); _ancre('assise', q+V3((0, 0, c0)), (0,-1,0), sorte='cabine'); return q+UZ*h

# ---------------- 7. toits
def pan_zinc(Mx, l, course, pente=40., z=0., g=0., d=0., mat='zinc', pas=60., graine=0, usure=.08, debord=12., faite=True, col=True):
    """pan de zinc à joints debout : Mx et z à l'égout, monte vers +Y local sur la course horizontale donnée. g, d : retrait de chaque rive en haut (croupe). Rend (repère incliné, longueur de rampant)"""
    r = _alea_(graine, l, course, z); a = math.radians(pente); T = Matrix.Translation((0, 0, z))@Matrix.Rotation(a, 4, 'X'); S = course/math.cos(a); L = Lot('Zinc', Mx@T); n = max(1, round(l/pas)); X = np.linspace(-l/2, l/2, n+1); top = lambda x: S if (g <= 0 or x >= -l/2+g) and (d <= 0 or x <= l/2-d) else S*((x+l/2)/g if x < -l/2+g else (l/2-x)/d); k = max(1, round(S/240))
    ho = [(-debord+(S+debord)*j/k) for j in range(k+1)]
    for x0, x1 in zip(X, X[1:]):
        t0, t1 = top(x0), top(x1)
        for u, v in zip(ho, ho[1:]):
            P = [(x0, min(u, t0)), (x1, min(u, t1)), (x1, min(v, t1)), (x0, min(v, t0))]
            if P[2][1]-P[1][1] < .5 and P[3][1]-P[0][1] < .5: continue
            m = mat if r.random() > usure else str(r.choice(['tole_rouillee', 'fer_blanc', 'cuivre'])); e = r.uniform(-.1, .3); L.add(m, [(P[0][0], P[0][1], .9), (P[1][0], P[1][1], .9), (P[2][0], P[2][1], e), (P[3][0], P[3][1], e)], [(0,1,2,3)])
    for x in X: t = top(min(max(x, -l/2+.01), l/2-.01)); t > 12 and L.boite(min(max(x, -l/2+1), l/2-1)-1, min(max(x, -l/2+1), l/2-1)+1, -debord, t, 0, 4.4, mat, '-z+y')
    L.boite(-l/2, l/2, -debord-1, -debord+2, -4, 1.4, mat, '+y'); L.boite(-l/2, l/2, -debord, 14, -3.4, -2, 'fer_noir', '+z')
    if g > 0: L.barreau((-l/2, 0, 1), (-l/2+g, S, 1), 7, 7, mat)
    if d > 0: L.barreau((l/2, 0, 1), (l/2-d, S, 1), 7, 7, mat)
    if faite: L.cyl((-l/2+g-3, S, 1), (l/2-d+3, S, 1), 6, mat, 8)
    if col: L.col(-l/2+g/2, l/2-d/2, 0, S, -10, 1)
    L.fin(); return Mx@T, S
def garde_neige(T, l, S, rangs=2, graine=0):
    """rangs de garde-neige pincés sur un pan de zinc (T et S rendus par pan_zinc), un support tordu ou manquant"""
    r = _alea_(graine, l, S); L = Lot('Garde_neige', T)
    for k in range(rangs):
        y = 45+100*k
        if y > S-20: break
        for q in np.arange(-l/2+30, l/2-20, 120): L.bande([(-y-4, 0), (-y+3, 0), (-y+1.4, 13), (-y-.4, 13)], q-1.4, q+1.4, 'bronze') if r.random() > .1 else None
        for z in (4.5, 10.5): L.barreau((-l/2+6, y, z), (l/2-6, y-(r.uniform(0, 5) if r.random() < .3 else 0), z-r.uniform(0, 1.5)), 2.6, 1., 'fer_noir', bouts=False)
    L.fin()
def gouttiere(Mx, l, z, sail=12., mat='cuivre', onglets='', graine=0, glacons=True):
    """gouttière demi-ronde de 20 en rive d'égout, crochets tous les 50, glaçons"""
    L = Lot('Gouttiere', Mx); A = np.linspace(math.pi, 2*math.pi, 7); og, od = 'g' in onglets, 'd' in onglets; r = _alea_(graine, l, z); c = sail+10; S = [(c+9*math.cos(t), z+9*math.sin(t)) for t in A]
    L.bande(S, -l/2, l/2, mat, og, od, False); L.bande([(c+8.4*math.cos(t), z+8.4*math.sin(t)+.3) for t in A[::-1]], -l/2, l/2, mat, og, od, False); L.boite(-l/2, l/2, -c-10.4, -c-8, z-.8, z+1.4, mat)
    for q in np.arange(-l/2+20, l/2, 60): L.boite(q-1.2, q+1.2, -c-10.6, 2, z+.6, z+1.8, 'fer_noir', '+y'); L.bande([(c+9.6*math.cos(t), z+9.6*math.sin(t)) for t in A[1::2]], q-1.2, q+1.2, 'fer_noir', bouts=False)
    if glacons: [L.cyl((q, -c, z-8.4), (q+r.uniform(-1, 1), -c, z-8.4-r.uniform(8, 34)), r.uniform(1, 2.2), 'verre', 5, False, .2) for q in r.uniform(-l/2+8, l/2-8, max(1, int(l/170)))]
    L.fin()
def terrasse(x0, x1, y0, y1, z, acrotere=60., mat='bitume', mur_mat='brique', couvre='zinc', ep=26., trou=None, col=True, sauf=''):
    """toit-terrasse : étanchéité de bitume par lés, acrotère couvert, crapaudines. sauf : côtés sans acrotère parmi 'av', 'ar', 'g', 'd' séparés par des espaces"""
    L = Lot('Terrasse'); n = max(1, round((x1-x0)/100)); X = np.linspace(x0, x1, n+1); [L.boite(a, b+(4 if i < n-1 else 0), y0, y1, z-1, z+(.8 if i % 2 else .2), mat, '-z') for i, (a, b) in enumerate(zip(X, X[1:]))]; col and L.col(x0, x1, y0, y1, z-20, z)
    for c, (o, dr, l) in dict(av=(((x0+x1)/2, y0), (0,-1,0), x1-x0), d=((x1, (y0+y1)/2), (1,0,0), y1-y0), ar=(((x0+x1)/2, y1), (0,1,0), x1-x0), g=((x0, (y0+y1)/2), (-1,0,0), y1-y0)).items():
        if c in sauf.split() or not acrotere: continue
        M0 = pan((*o, z), dr); G = Lot('Acrotere', M0); G.boite(-l/2, l/2, 0, ep, -2, acrotere, mur_mat, '-z+z'); G.bande([(-1, acrotere-3), (5, acrotere-3), (5, acrotere+1), (-ep/2, acrotere+7), (-ep-5, acrotere+1), (-ep-5, acrotere-3), (-ep+1, acrotere-3)], -l/2, l/2, couvre, 1, 1, False); G.col(-l/2, l/2, 0, ep, 0, acrotere); G.fin()
    for u, v in ((x0+ep+22, y0+ep+22), (x1-ep-22, y1-ep-22)): L.rev([(13, -1.5), (13, 2), (9, 4), (5, 13), (.5, 15)], (u, v, z), UZ, 'fonte', 8, False)
    L.fin()
def sheds(x0, x1, y0, y1, z, n=3, h=190., mur_mat='brique', allumee=.6, graine=0):
    """toiture d'usine en dents de scie : n sheds, verrière vers -Y, pan de zinc derrière, joues pleines"""
    p = (y1-y0)/n; l = x1-x0; xc = (x0+x1)/2; L = Lot('Shed'); inc = p*.18
    for i in range(n):
        y = y0+i*p; a = math.atan2(inc, h-22); T = pan((xc, y, z+22), (0,-1,0))@Matrix.Rotation(-a, 4, 'X'); H = math.hypot(inc, h-22); L.boite(x0, x1, y-6, y+8, z-1, z+23, mur_mat, '-z'); L.boite(x0-2, x1+2, y-9, y+10, z+22, z+26, 'zinc'); k = max(1, round(l/480)); w = l/k
        for j in range(k): verriere(T, baie(-l/2+(j+.5)*w, 3, w-8, H-8, 'droit'), retrait=1, graine=graine*31+i*7+j, allumee=allumee, detail=0, forts=2)
        F = Lot('Montant', T); [F.boite(max(-l/2, -l/2+j*w-5), min(l/2, -l/2+j*w+5), -4, 8, 0, H, 'fer_noir', '-z') for j in range(k+1)]; F.boite(-l/2, l/2, -5, 8, H-7, H+3, 'fer_noir'); F.fin()
        c = p-inc; pan_zinc(pan((xc, y+p, z), (0,1,0)), l, c, math.degrees(math.atan2(h, c)), 0, graine=graine+i, debord=0, faite=True)
        for s, x in ((-1, x0), (1, x1)): P = [(x, y, z), (x, y+p, z), (x, y+inc, z+h)]; L.add(mur_mat, P, [(0,2,1) if s < 0 else (0,1,2)])
    L.fin()
def souche(p, l=120., prof=60., h=190., conduits=3, mat='brique', mitres='mixte', graine=0, fumee=1, detail=1):
    """souche de cheminées en brique : corps à table, couronnement en encorbellement, cerclage de fer, mitres (poterie, girouette, mixte), anneau de ramoneur. fumee : nombre de conduits qui fument"""
    r = _alea_(graine, *p); L = Lot('Souche', Matrix.Translation(V3(p))); a, b = l/2, prof/2; P = [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0)]; T = lambda S, m: L.trajet(P, S, m, True); T([(0, -40), (0, h-34)], mat); T([(0, -6), (7, -4), (3, 10), (0, 12)], 'zinc'); T([(0, h-38), (3.5, h-37), (3.5, h-29), (7, h-27), (7, h-19), (10.5, h-17), (10.5, h-5)], mat); T([(9.4, h-5.6), (13, h-5.6), (13, h+1), (-b+2, h+5)], 'pierre'); L.boite(-a+b-3, a-b+3, -3, 3, h+3, h+5, 'pierre') if l > prof else None
    for z in (h*.35, h*.62): T([(-.2, z), (1.1, z), (1.1, z+5), (-.2, z+5)], 'fer_noir'); L.rivets([(s*(a-8), -b-1.1, z+2.5) for s in (-1, 1)], (0,-1,0), 1.8, 'fer_noir')
    for i in range(conduits):
        x = (i-(conduits-1)/2)*(l-26)/max(conduits, 1); k = mitres if mitres != 'mixte' else str(r.choice(['poterie', 'girouette', 'poterie', 'chapeau'])); hh = r.uniform(42, 74); R0 = min(15, (l-20)/conduits/2-1)
        if k == 'poterie': L.rev([(R0, h+2), (R0*1.05, h+8), (R0*.86, h+12), (R0*.72, h+hh-12), (R0*.95, h+hh-9), (R0*.95, h+hh-3), (R0*.78, h+hh), (R0*.6, h+hh-1), (R0*.6, h+hh-6)], (x, 0, 0), UZ, 'refractaire', 9, False); L.rev([(R0*.62, h+hh-4), (.1, h+hh-4)], (x, 0, 0), UZ, 'trou', 9, False); top = (x, 0, h+hh)
        elif k == 'chapeau': L.rev([(R0*.8, h+2), (R0*.8, h+hh-14)], (x, 0, 0), UZ, 'tole_rouillee', 9, False); L.rev([(R0*1.35, h+hh-10), (R0*1.3, h+hh-8), (1, h+hh+3)], (x, 0, 0), UZ, 'tole', 9); [L.boite(x+R0*.8*math.cos(t)-.7, x+R0*.8*math.cos(t)+.7, R0*.8*math.sin(t)-.7, R0*.8*math.sin(t)+.7, h+hh-18, h+hh-8, 'fer_noir') for t in (0, 2.1, 4.2)]; L.rev([(R0*.84, h+hh-15), (.1, h+hh-15)], (x, 0, 0), UZ, 'trou', 9, False); top = (x, 0, h+hh-6)
        else:
            t = r.uniform(0, 6.28); d = V3((math.cos(t), math.sin(t), 0)); q = V3((x, 0, h+hh)); L.rev([(R0*.8, h+2), (R0*.8, h+hh-8), (R0*.95, h+hh-7), (R0*.95, h+hh-4)], (x, 0, 0), UZ, 'tole', 9); M_ = Lot('Mitre', Matrix.Translation(V3(p))); M_.tube([q-UZ*6, q+UZ*6, q+UZ*15+d*6, q+UZ*19+d*20, q+UZ*20+d*30], R0*.9, 'tole', 8); M_.cyl(q+UZ*20+d*29, q+UZ*20+d*29.6, R0*.94, 'trou', 8); M_.boite(-36, -6, -.6, .6, 10, 34, 'tole_rouillee', T=Matrix.Translation(q)@Matrix.Rotation(t, 4, 'Z')); O = M_.fin(); pv = pivot('mitre', V3(p)+q, None, UZ); attacher(O, pv); pv['libre'] = [3, .05+.04*r.random(), .5, float(r.random())]; top = tuple(q+UZ*20+d*32)
        if i < fumee: vapeur(V3(p)+V3(top), (0,0,1), 1.2, .28, 1.3, 'fumee')
    if detail: L.tube([(-a+6+7*math.cos(t), -b-4, h*.8+7*math.sin(t)) for t in np.arange(8)*np.pi/4], .9, 'fer_noir', 5, True); L.cyl((-a+6, -b+2, h*.8+7), (-a+6, -b-5, h*.8+7), 1.2, 'fer_noir', 5)
    L.col(-a, a, -b, b, -30, h); L.fin()
def lucarne(Mx, x, z, l=110., h=130., prof=150., pente=40., allumee=.5, graine=0, mat='zinc'):
    """lucarne à fronton sur un pan de toit : Mx façade, z au pied de la fenêtre, joues de zinc, petit toit à deux pans, qui rentre de prof vers +Y"""
    M0 = dec(Mx, x, 0, z); b = baie(0, 14, l-34, h-26, 'arc'); mur(M0, l, h, [b], mat, 14, arcs=None, appui='fer_noir', chants='', col=False, pas=400); fenetre(M0, b, (2, 3), 'fer_noir', 8, allumee, .1, graine, 0); L = Lot('Lucarne', M0); hf = l*.42
    for s in (-1, 1): L.add(mat, [(s*l/2, 0, 0), (s*l/2, prof, 0), (s*l/2, prof, h), (s*l/2, 0, h)], [(0,1,2,3) if s > 0 else (3,2,1,0)]); e = s*(l/2+9); L.add(mat, [(e, -10, h-5), (0, -10, h+hf), (0, prof, h+hf), (e, prof, h-5)], [(0,3,2,1) if s > 0 else (0,1,2,3)]); [L.barreau((e, y, h-4), (0, y, h+hf+1), 2, 4, mat) for y in (-9, prof*.45)]
    L.add(mat, [(-l/2, 0, h), (l/2, 0, h), (0, 0, h+hf)], [(0,1,2)]); L.cyl((0, -12, h+hf), (0, prof, h+hf), 4, mat, 7); L.bande([(0, h-4), (6, h-3), (9, h+3), (0, h+5)], -l/2-6, l/2+6, mat); L.rev([(9, 0), (9, 2), (7, 3)], (0, 0, h+hf*.4), (0,-1,0), 'laiton_mat', 9); L.rev([(1.4, -2), (1.4, 14), (3, 18), (.2, 28)], (0, -10, h+hf), UZ, mat, 6); L.fin()
def citerne(p, r=95., h=170., pieds=110., mat='tole', graine=0, toit=True):
    """citerne rivetée sur pieds : viroles cerclées, toit conique, niveau à verre, trop-plein, vanne de fond"""
    g = _alea_(graine, *p); L = Lot('Citerne', Matrix.Translation(V3(p))); z = pieds; n = 16
    for i in range(3): L.rev([(r+(.8 if i % 2 else 0), z+h*i/3), (r+(.8 if i % 2 else 0), z+h*(i+1)/3)], (0,0,0), UZ, 'tole_rouillee' if i == g.integers(0, 6) else mat, n, False)
    for q in (0, 1, 2, 3): L.rev([(r, z+h*q/3-3), (r+2.6, z+h*q/3-3), (r+2.6, z+h*q/3+3), (r, z+h*q/3+3)], (0,0,0), UZ, 'fer_noir', n, False)
    for t in np.arange(n)*2*np.pi/n+.1: d = (math.cos(t), math.sin(t), 0); L.couture((r*.99*d[0], r*.99*d[1], z+6), (r*.99*d[0], r*.99*d[1], z+h-6), 24, 1.4, 'fer_noir', d, True) if t < .2 or abs(t-3.24) < .2 else None
    L.rev([(r-1, z-1), (r*.4, z-14)], (0,0,0), UZ, mat, n); [L.boite(s*r*.68-6, s*r*.68+6, q*r*.68-6, q*r*.68+6, 0, z+4, 'fer_noir', '-z') for s in (-1, 1) for q in (-1, 1)]; [L.boite(s*r*.68-11, s*r*.68+11, q*r*.68-11, q*r*.68+11, -1, 3, 'fonte') for s in (-1, 1) for q in (-1, 1)]
    k = r*.68
    for u, v in (((-k,-k), (k,-k)), ((k,-k), (k,k)), ((k,k), (-k,k)), ((-k,k), (-k,-k))): L.barreau((*u, 6), (*v, z-14), 1, 5, 'fer_noir', bouts=False); L.barreau((*v, 6), (*u, z-14), 1, 5, 'fer_noir', bouts=False); L.barreau((*u, z-8), (*v, z-8), 7, 12, 'fer_noir', bouts=False)
    if toit: L.rev([(r-1, z+h-3), (r+7, z+h-2), (r+7, z+h+2), (10, z+h+r*.38), (10, z+h+r*.38+9), (.2, z+h+r*.38+16)], (0,0,0), UZ, 'zinc', n, False)
    L.cyl((-22, -r-5, z+12), (-22, -r-5, z+h-14), 1.6, 'verre', 6); [L.boite(-24.5, -19.5, -r-7.5, -r*.95, q-3, q+3, 'laiton') for q in (z+12, z+h-14)]; _tuyau(L, [(0, 0, z-12), (0, 0, z-40), (0, -k-8, z-40), (0, -k-8, 0)], 4, 'cuivre', 10); L.rev([(6, -6), (6, 6)], (0, -k*.5, z-40), UY, 'laiton', 8); L.tube([(9*math.cos(t), -k*.5+9*math.sin(t), z-22) for t in np.arange(10)*np.pi/5], 1, 'peinture_rouge', 5, True); L.cyl((0, -k*.5, z-40), (0, -k*.5, z-21), 1.2, 'laiton', 5); L.boite(-9, 9, -k*.5-1, -k*.5+1, z-22.8, z-21.4, 'peinture_rouge'); L.col(-r, r, -r, r, 0, z+h); L.fin()
def ventilateur(p, r=38., h=90., d=(0,-1,0), tours=1.2, mat='tole'):
    """tourelle de ventilation : fût, coude, pavillon grillagé orienté vers d et hélice de laiton qui tourne"""
    p, d = V3(p), V3(d).normalized(); L = Lot('Ventilateur'); L.rev([(r*1.25, -1), (r*1.25, 4), (r, 6), (r, h*.55), (r*1.08, h*.55+1), (r*1.08, h*.55+5)], p, UZ, mat, 12, False); c = p+UZ*h; L.tube([p+UZ*h*.5, p+UZ*h*.8, c+UZ*r*.35+d*r*.25, c+UZ*r*.5+d*r*.9], r*.97, mat, 12); o = c+UZ*r*.52+d*r*.9; L.rev([(r*.97, -2), (r*1.1, 2), (r*1.22, 16), (r*1.22, 19), (r*1.04, 17), (r*.94, 0)], o, d, mat, 14, False); L.rev([(r*.95, -1), (.1, -1)], o, d, 'trou', 12, False); B = Lot('Helice', repere(o+d*7, d))
    for i in range(6): B.add('laiton_mat', [(3, -4, -2), (r*.88, -9, -4), (r*.88, 9, 4), (3, 4, 2)], [(0,1,2,3)], T=Matrix.Rotation(i*math.pi/3, 4, 'Z'))
    B.rev([(5, -5), (6, 2), (2, 7)], (0,0,0), UZ, 'fonte', 8); O = B.fin(); q = rotor(O[0], tours); attacher(O[1:], q); u = d.cross(UZ); L.barreau(o+d*2-u*r, o+d*2+u*r, 3, 4, 'fer_noir'); [L.tube([o+d*18+(u*math.cos(t)+UZ*math.sin(t))*r*k for t in np.arange(12)*np.pi/6], .6, 'fer_noir', 4, True) for k in (.4, .75)]; [L.barreau(o+d*18-(u*math.cos(t)+UZ*math.sin(t))*r*1.1, o+d*18+(u*math.cos(t)+UZ*math.sin(t))*r*1.1, .9, .9, 'fer_noir', d) for t in np.arange(3)*np.pi/3]; L.fin()
def depot(x0, x1, y0, y1, z, e=6., genre='cendre', graine=0, Mx=None, n=None):
    """dépôt irrégulier sur une horizontale ou un pan (Mx) : cendre ou neige (neige sale). Épaisseur e au milieu, bords mourants"""
    nx, ny = n or (min(14, max(3, round((x1-x0)/45))), min(8, max(2, round((y1-y0)/40)))); u, v = np.meshgrid(np.linspace(0, 1, nx+1), np.linspace(0, 1, ny+1), indexing='ij'); P = np.stack([x0+(x1-x0)*u, y0+(y1-y0)*v, 0*u], 2).reshape(-1, 3); f = bruit(P*.021+graine*7.7, 5).ravel(); w = np.minimum(np.minimum(u, 1-u)*nx, np.minimum(v, 1-v)*ny).ravel(); w = np.clip(w, 0, 1); P[:,2] = z-.6+w*e*(.62+.75*f); P[:,0] += (1-w)*f*4; L = Lot('Depot', Mx); L.add('cendre' if genre == 'cendre' else ('porcelaine', .5), P, [(i*(ny+1)+j, (i+1)*(ny+1)+j, (i+1)*(ny+1)+j+1, i*(ny+1)+j+1) for i in range(nx) for j in range(ny)]); L.fin()

# ---------------- 8. habillage de rue
def dim_panneau(id):
    """largeur et hauteur en cm d'un panneau de jeu/donnees/panneaux.json"""
    if not _PAN: _PAN.update({q['id']: (q['largeur']*100, q['hauteur']*100) for q in json.load(open(RACINE+'/jeu/donnees/panneaux.json'))['panneaux']})
    return _PAN[id]
def affiche(Mx, x, z, id, largeur=None, cadre='fonte', graine=0, y=0., bord=3.):
    """affiche ou plaque émaillée du jeu : tôle, cadre et vis, texte posé par panneau(). z = bas de la plaque. cadre=None : plaque nue vissée. Rend (largeur, hauteur)"""
    w, h = dim_panneau(id); k = (largeur or w)/w; w, h = w*k, h*k; T = Matrix.Translation((x, y, z+h/2))@Matrix.Rotation(math.radians(_alea_(graine, x, z).uniform(-1, 1)), 4, 'Y'); L = Lot('Affiche', Mx@T); e = 1.6; L.boite(-w/2-.6, w/2+.6, -e, 1, -h/2-.6, h/2+.6, 'tole', '+y')
    if cadre: L.suit([(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)], [(0, -bord), (e+1.2, -bord), (e+1.8, -.6), (e, 0)], cadre, ferme=True)
    L.rivets([(s*(w/2+(bord*.5 if cadre else -1.8)), -e-(1.4 if cadre else .1), q*(h/2+(bord*.5 if cadre else -1.8))) for s in (-1, 1) for q in (-1, 1)], (0,-1,0), .9, 'laiton'); L.fin(); Q = Mx@T; panneau(id, Q@V3((0, -e-.15, 0)), Q.to_3x3()@V3((0,-1,0)), w, Q.to_3x3()@UZ); return w, h
def enseigne(Mx, x, z, id, largeur=None, feux=0, mat='fer_noir', graine=0):
    """enseigne à plat sur consoles, inclinée vers la rue, corniche de tôle, feux : nombre de réflecteurs en col de cygne (lampes réelles)"""
    w, h = dim_panneau(id); k = (largeur or w)/w; w, h = w*k, h*k; T = Matrix.Translation((x, -9, z))@Matrix.Rotation(math.radians(4), 4, 'X'); L = Lot('Enseigne', Mx@T); L.boite(-w/2-2, w/2+2, 0, 2.5, -2, h+2, mat); L.suit([(-w/2, 0), (w/2, 0), (w/2, h), (-w/2, h)], [(-.4, -4), (3, -4), (3.6, -1), (-.2, 0)], 'laiton_mat', ferme=True); L.bande([(-3, h+1.4), (6, h+3.5), (7, h+7), (-3, h+9)], -w/2-6, w/2+6, 'zinc'); n = max(2, round(w/90)+1)
    for i in range(n): q = -w/2+8+(w-16)*i/(n-1); [L.boite(q-1.5, q+1.5, 1, 30, r, r+3, 'fer_noir') for r in (4, h-8)]
    L.fin(); Q = Mx@T; panneau(id, Q@V3((0, -.25, h/2)), Q.to_3x3()@V3((0,-1,0)), w, Q.to_3x3()@UZ); [applique(Mx, x+(i-(feux-1)/2)*w/feux, z+h+14, 'col', graine=graine+i, sail=46) for i in range(feux)]; return w, h
def enseigne_potence(Mx, x, z, id, largeur=None, sail=None, graine=0, piece=None):
    """enseigne en drapeau sur potence à volutes, texte sur les deux faces, balancement au vent. z = dessus de la potence. piece='roue', 'burette' ou 'cle' : pièce morte pendue dessous"""
    w, h = dim_panneau(id); k = (largeur or w)/w; w, h = w*k, h*k; sail = sail or w+26; L = Lot('Potence', dec(Mx, x)); L.boite(-1.6, 1.6, -sail, 1, z-3.4, z, 'fer_noir', '+y'); L.bosse(-7, 7, z-46, z+12, 1.6, 'fonte', .6, .3); [L.boulon((0, -1.3, q), (0,-1,0), 1.7) for q in (z-40, z+6)]; L.rev([(2.6, 0), (3.4, 3), (.3, 9)], (0, -sail, z-1.7), (0,-1,0), 'laiton', 8)
    t = np.linspace(0, 2.6*np.pi, 15); L.tube([(0, -3-(26-13*u/8.2)*0-(13+(12-1.25*u)*math.cos(u+1.57)), z-20-(12-1.25*u)*math.sin(u+1.57)*1.1) for u in t], 1., 'fer_noir', 5); L.barreau((0, 0, z-42), (0, -sail*.55, z-3), 2.6, 2.6, 'fer_noir'); L.cyl((0, 0, z+34), (0, -sail*.8, z), .7, 'acier', 5); L.bosse(-4, 4, z+28, z+40, 1.4, 'fonte', .5, .3); L.fin()
    y = -sail+w/2+6; o = Mx@V3((x, y, z-3)); G = Lot('Drapeau', Mx@Matrix.Translation((x, y, z-3))); [G.tube([(0, s*w*.36, 1.5), (.9, s*w*.36, -2.5), (0, s*w*.36, -6.5), (-.9, s*w*.36, -10), (0, s*w*.36, -14)], .55, 'acier', 5) for s in (-1, 1)]; G.boite(-1.1, 1.1, -w/2-1, w/2+1, -h-14, -13, 'tole'); [G.boite(-2, 2, -w/2-3, w/2+3, q-1.6, q+1.6, 'fer_noir') for q in (-13, -h-14)]; [G.boite(-2, 2, s*(w/2+1.5)-1.6, s*(w/2+1.5)+1.6, -h-14, -13, 'fer_noir') for s in (-1, 1)]
    if piece == 'roue': c = (0, 0, -h-36); G.rev([(19, -1.6), (19, 1.6)], c, UX, 'laiton_mat', 14); G.rev([(12, -2.4), (12, 2.4)], c, UX, 'trou', 12); [G.boite(-1.8, 1.8, -21, 21, -2.4, 2.4, 'laiton_mat', T=Matrix.Translation(c)@Matrix.Rotation(a, 4, 'X')) for a in np.arange(6)*np.pi/6]; G.cyl((0, 0, -h-15), (0, 0, -h-18), .8, 'acier', 5)
    elif piece == 'burette': c = -h-44; G.rev([(13, c), (13, c+3), (3, c+20), (2, c+26)], (0,0,0), UZ, 'cuivre', 10); G.tube([(0, 0, c+25), (0, -5, c+30), (0, -22, c+27)], 1, 'laiton', 6); G.cyl((0, 0, c+24), (0, 0, -h-13), .7, 'acier', 5)
    elif piece == 'cle': c = -h-20; G.cyl((0, 0, c+8), (0, 0, c-34), 2.2, 'laiton_mat', 8); [G.rev([(8, -1.2), (8, 1.2)], (0, s*8, c-2), UX, 'laiton_mat', 10) for s in (-1, 1)]; G.boite(-1.4, 1.4, 1, 11, c-34, c-24, 'laiton_mat')
    O = G.fin(); pv = pivot('enseigne', o, None, Mx.to_3x3()@UY); attacher(O, pv); pv['libre'] = [3, .28+.03*(graine % 4), .055, .13*(graine % 7)]
    for s in (-1, 1): n = Mx.to_3x3()@V3((s, 0, 0)); panneau(id, o+n*1.25-UZ*(h/2+13.5), n, w, parent=pv)
    return Mx@V3((x, y, z-h-20))
def _ampoule(L, p, d, r=3.5, q=1.35): L.rev([(r*q, -r*.9), (r*.62, -r*.5), (r*.6, r*.5)], p, d, 'laiton', 7); L.rev([(r*.5, r*.35), (r*.95, r*1.3), (r*.95, r*2), (r*.3, r*2.75)], p, d, 'verre_ambre', 8); L.rev([(r*.12, r*.3), (r*.3, r*1.4), (r*.12, r*2.2)], p, d, 'lampe', 5)
def applique(Mx, x, z, genre='abat', puissance=80., portee=9., sail=34., graine=0, groupe='rue', allumee=True):
    """applique murale à filament, lampe réelle comprise. genre : abat (réflecteur émaillé), col (col de cygne pour enseigne), hublot (grillagé, au ras du mur), gaz (lanterne à cage)"""
    L = Lot('Applique', dec(Mx, x)); R3 = Mx.to_3x3(); w = lambda a, b, c: Mx@V3((x+a, b, c)); L.rev([(6, -1), (6, 1.4), (4, 2.4)], (0, 0, z), (0,-1,0), 'fonte', 9)
    if genre == 'hublot':
        L.rev([(11, 0), (11, 5), (9.6, 6.4)], (0, 0, z), (0,-1,0), 'fonte', 10, False); L.rev([(9.6, 5.4), (8, 8.6), (.3, 11)], (0, 0, z), (0,-1,0), 'verre_ambre', 10, False); L.rev([(4, 5), (2, 8)], (0, 0, z), (0,-1,0), 'lampe' if allumee else 'trou', 6); [L.tube([(10*math.cos(t)*k, -y, z+10*math.sin(t)*k) for k, y in ((1, 5.6), (.85, 9.4), (0, 12), (-.85, 9.4), (-1, 5.6))], .6, 'fer_noir', 4) for t in (0, 1.05, 2.1)]; p, d, a = w(0, -16, z), (0, -.9, -.45), 170
    elif genre == 'gaz':
        L.boite(-1.2, 1.2, -sail, 0, z-1.2, z+1.2, 'fer_noir'); L.barreau((0, 0, z-22), (0, -sail*.8, z), 2, 2, 'fer_noir'); L.cyl((0, 0, z-3.4), (0, -sail, z-3.4), .8, 'cuivre', 5); L.fin(); p = lanterne(w(0, -sail, z+1), 0, puissance=puissance, portee=portee, couleur=(1., .74, .40), pose=True, groupe=groupe); return p
    else:
        A = [(0, 0, z), (0, -8, z+2), (0, -sail*.5, z+15), (0, -sail*.85, z+14), (0, -sail, z+5), (0, -sail-(3 if genre == 'col' else 0), z)]; L.tube(lissage(A, 9), 1.2, 'fer_noir', 6); o = V3(A[-1]); d = V3((0, .55 if genre == 'col' else 0, -1)).normalized(); L.rev([(.8, -1.4), (2.6, -1), (3.4, 2), (6, 4), (15, 11), (15.6, 12.4), (14.6, 11.4), (5, 5)], o, d, 'email_blanc' if genre == 'abat' else 'peinture_verte', 12, False)
        if allumee: _ampoule(L, o+d*4.5, d, 3.2)
        L.cyl((3, 0, z-12), (3, -1, z+30), .7, 'bitume', 5); p, d, a = Mx@(V3((x, 0, 0))+o+d*13), d, 150
    L.fin(); allumee and lampe(p, puissance, portee=portee, d=tuple(R3@V3(d)), angle=a, groupe=groupe); return p
def lanterne(p, chaine=60., puissance=90., portee=10., couleur=(1., .66, .30), pose=False, groupe='rue', mat='laiton_mat'):
    """lanterne vitrée 28 x 28 x 42 suspendue en p par une chaîne (pose=True : posée sur p), lampe réelle. Rend le point lumineux"""
    p = V3(p); z = 0 if pose else -chaine-54; L = Lot('Lanterne', Matrix.Translation(p)); a, b = 10, 14; L.boite(-a-1, a+1, -a-1, a+1, z, z+3, mat); L.trajet([(-b, -b, z+36), (b, -b, z+36), (b, b, z+36), (-b, b, z+36)], [(-1, -1.5), (2, -1), (2, 2), (-6, 10), (-7, 10)], mat, True); L.rev([(5, z+45), (5, z+50), (7, z+51), (3, z+55)], (0,0,0), UZ, mat, 8)
    for s, t in ((-1,-1), (1,-1), (1,1), (-1,1)): L.barreau((s*a, t*a, z+2), (s*b, t*b, z+37), 1.6, 1.6, mat, bouts=False)
    c = [(-a, -a), (a, -a), (a, a), (-a, a)]; k = b/a; L.add('verre_ambre', [(u*.98, v*.98, z+3) for u, v in c]+[(u*k*.98, v*k*.98, z+36) for u, v in c], [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)]); L.rev([(1.4, z+2), (1.4, z+12), (2.4, z+13)], (0,0,0), UZ, 'laiton', 6); L.rev([(1.6, z+13), (3.4, z+18), (.4, z+27)], (0,0,0), UZ, 'lampe', 6)
    if not pose: L.tube([(.8*(i % 2*2-1), 0, z+54+i*(chaine)/max(4, int(chaine/7))) for i in range(max(4, int(chaine/7))+1)], .5, 'acier', 4); L.rev([(1.5, -1), (1.5, 2)], (0,0,-1), UZ, 'fer_noir', 6)
    L.fin(); q = p+UZ*(z+20); lampe(q, puissance, couleur, portee, groupe=groupe); return q
def reverbere(p, h=420., d=(0,-1,0), genre='filament', puissance=120., portee=12.):
    """réverbère de fonte : filament (potence et abat-jour), lanterne (en tête) ou arc (mât à treuil, 8 m conseillés). d : direction de la potence"""
    p, d = V3(p), V3(d).normalized(); T = pan(p, d); L = Lot('Reverbere', T); e = 1.35 if genre == 'arc' else 1.; L.boite(-16*e, 16*e, -16*e, 16*e, 0, 8, 'fonte', '-z'); L.rev([(14*e, 8), (14*e, 14), (10*e, 20), (9*e, 62), (11*e, 66), (11*e, 71), (7*e, 78), (6*e, 104), (7.4*e, 106), (7.4*e, 110), (5.4*e, 114), (3.6*e, h-30), (5*e, h-27), (5*e, h-22), (3.4*e, h-20), (3.4*e, h)], (0,0,0), UZ, 'fonte', 12, False); [L.boite(9*e, 12*e, -1, 1, 20, 60, 'fonte', '-x', Matrix.Rotation(t, 4, 'Z')) for t in np.arange(6)*np.pi/3+.3]; L.bosse(-5, 5, 26, 50, 1.6, 'fer_noir', .5, -9.4*e); L.boulon((0, -9.4*e-1.6, 38), (0,-1,0), 1.2, 'laiton'); L.col(-10*e, 10*e, -10*e, 10*e, 0, h)
    if genre == 'lanterne': L.boite(-24, 24, -1.3, 1.3, h-44, h-41, 'fer_noir'); L.boite(-9, 9, -9, 9, h-1, h+1, 'fonte'); L.fin(); return lanterne(T@V3((0, 0, h+.5)), pose=True, puissance=puissance, portee=portee)
    s = 62 if genre == 'filament' else 44; A = lissage([(0, 0, h-4), (0, -6, h+20), (0, -s*.6, h+30), (0, -s, h+14), (0, -s, h+2)], 9); L.tube(A, 2., 'fonte', 7, bouts=True); L.tube([(0, -5-9*math.sin(t)*(1-t/9), h-6-9*math.cos(t)*(1-t/9)) for t in np.linspace(0, 6.5, 10)], 1., 'fer_noir', 5); o = V3((0, -s, h+1))
    if genre == 'filament': L.rev([(1.4, -1.6), (3, -1), (4, 3), (6, 6), (17, 13), (17.6, 15), (16, 13.6), (5, 7)], o, -UZ, 'email_blanc', 14, False); _ampoule(L, o-UZ*6, -UZ, 3.8); q = T@(o-UZ*17); L.fin(); lampe(q, puissance, portee=portee, d=(0,0,-1), angle=165, ombre=False); return q
    L.rev([(4, 0), (9, -3), (9, -26), (13, -29), (13, -32), (5, -34)][::-1], o, UZ, 'laiton_mat', 10); L.rev([(4, -72), (13, -66), (17.5, -52), (15, -38), (8, -33)], o, UZ, 'verre', 12, False); L.cyl(o-UZ*34, o-UZ*50, .8, 'charbon', 6); L.cyl(o-UZ*52, o-UZ*66, .6, 'charbon', 6); L.rev([(1, -53), (2, -51), (1, -49)], o, UZ, 'arc', 6); L.rev([(5, -74), (6, -71)], o, UZ, 'laiton', 8); L.boite(-7, 7, -17, -6, 128, 150, 'fonte'); L.cyl((7, -12, 139), (13, -12, 139), 1.4, 'acier', 6); L.barreau((13, -12, 139), (13, -12, 121), 1.6, 1.6, 'acier'); L.cyl((13, -12, 122), (20, -12, 122), 1.2, 'laiton', 6); L.cyl((0, -13, 150), (0, -8, h-10), .5, 'acier', 4); L.fin(); q = T@(o-UZ*51); lampe(q, puissance*4, (.62, .78, 1.), portee*1.8, ombre=True); return q
def marquise(Mx, x, z, l=300., sail=130., allumee=False, graine=0, mat='fonte'):
    """marquise vitrée : consoles ajourées de fonte, chevrons, carreaux sales, lambrequin de tôle découpée, chéneau. z = rive haute"""
    L = Lot('Marquise', dec(Mx, x)); q = sail*.16; n = max(2, round(l/60)); P = lambda u, y, e=0: (u, -y, z-q*y/sail+e)
    for i in range(n+1): u = -l/2+l*i/n; L.barreau(P(u, -1), P(u, sail), 3, 5, mat); 
    for k in (.36, .7): L.barreau(P(-l/2, sail*k, -1), P(l/2, sail*k, -1), 2.4, 2.4, mat, bouts=False)
    r = _alea_(graine, x, z)
    for i in range(n):
        a, b = -l/2+l*i/n, -l/2+l*(i+1)/n
        for u, v in ((0, .36), (.36, .7), (.7, 1)): m = 'vitre_sale' if r.random() > .13 else 'tole_rouillee'; e = r.uniform(1, 2.4); L.add(m, [P(a, sail*v, e), P(b, sail*v, e), P(b, sail*u, e+.4), P(a, sail*u, e+.4)], [(0,1,2,3)])
    L.bande([(sail-2, z-q-10), (sail+1, z-q-10), (sail+1, z-q+3), (sail+4, z-q+5), (sail+4, z-q+8), (sail-2, z-q+8)], -l/2-3, l/2+3, mat); m = max(4, round(l/20)); V = []; F = []
    for i in range(m): a, b = -l/2+l*i/m, -l/2+l*(i+1)/m; c = len(V); V += [(a, -sail-.4, z-q-9), (b, -sail-.4, z-q-9), (b, -sail-.4, z-q-15), ((a+b)/2, -sail-.4, z-q-23), (a, -sail-.4, z-q-15)]; F.append((c, c+4, c+3, c+2, c+1))
    L.add('peinture_verte', V, F); L.bande([(-1, z-2), (4, z-2), (4, z+7), (-1, z+10)], -l/2-3, l/2+3, 'zinc')
    for s in ((-1, 1) if l < 420 else (-1, 0, 1)):
        u = s*(l/2-12); L.boite(u-1.6, u+1.6, -sail*.9, 1, z-q-8, z-q-5, mat); C = [(-sail*.86*(1-math.cos(t)), z-q-6-sail*.62*(1-math.sin(t))) for t in np.linspace(0, 1.571, 7)]; L.tube([(u, a, b) for a, b in C], 1.9, mat, 6); L.bosse(u-6, u+6, z-q-sail*.62-16, z-q-sail*.62+8, 2, mat, .7, .3); w = sail*.17; L.tube([(u, -w*1.35+w*math.cos(t), z-q-9-w+w*math.sin(t)) for t in np.arange(10)*np.pi/5], 1.2, mat, 5, True); L.cyl((u, 0, z+46), (u, -sail*.82, z-q*.8), 1, 'acier', 5); L.bosse(u-5, u+5, z+40, z+52, 1.8, mat, .6, .3)
    L.fin()
    if allumee: applique(Mx, x, z-q-30, 'hublot', graine=graine)
def auvent(Mx, x, z, l=200., sail=90., graine=0, mat='tole_rouillee', pente=.32):
    """auvent de tôle ondulée sur équerres, feuilles dépareillées. z = rive haute"""
    r = _alea_(graine, x, z); L = Lot('Auvent', dec(Mx, x)); n = max(1, round(l/80)); q = sail*pente
    for i in range(n):
        a, b = -l/2+l*i/n-(3 if i else 0), -l/2+l*(i+1)/n+3; k = max(8, round((b-a)/7)*2); e = r.uniform(0, 1.2)+i % 2*.8; m = mat if r.random() < .6 else str(r.choice(['zinc', 'fer_blanc', 'tole'])); s1 = sail+r.uniform(-6, 5); X = np.linspace(a, b, k+1); V = [(u, y, z+e+(1.5 if j % 2 else 0)-q*(-y)/sail) for y in (0, -s1) for j, u in enumerate(X)]; L.add(m, V, [(k+1+j, k+2+j, j+1, j) for j in range(k)])
    for u in np.linspace(-l/2+8, l/2-8, max(2, round(l/140)+1)): L.barreau((u, 1, z-2), (u, -sail*.94, z-q*.94-2), 4, 4, 'fer_noir'); L.barreau((u, 1, z-sail*.7), (u, -sail*.8, z-q*.8-3), 3, 3, 'fer_noir'); L.boite(u-4, u+4, -1.4, 1, z-sail*.7-8, z+4, 'fer_noir', '+y')
    for y in (sail*.25, sail*.88): L.barreau((-l/2, -y, z-q*y/sail-.4), (l/2, -y, z-q*y/sail-.4), 4, 3, 'fer_noir')
    L.fin()
def fusibles(Mx, x, z, n=(3, 2), graine=0):
    """tableau de fusibles 110 V : ardoise émaillée, coupe-circuits de porcelaine, barres de cuivre, câbles, capot relevé. z = bas"""
    r = _alea_(graine, x, z); w, h = n[0]*13+10, n[1]*20+14; L = Lot('Fusibles', dec(Mx, x)); L.boite(-w/2-2, w/2+2, -4, 1, z-2, z+h+2, 'fonte', '+y'); L.boite(-w/2, w/2, -5.4, -3.6, z, z+h, 'email_noir' if 'email_noir' in NOMS_MATIERES else 'peinture_noire', '+y')
    for j in range(n[1]):
        q = z+14+j*20; L.boite(-w/2+3, w/2-3, -6.6, -5.3, q+7, q+8.6, 'cuivre', '+y')
        for i in range(n[0]): u = (i-(n[0]-1)/2)*13; g = r.random() < .15; L.boite(u-3.6, u+3.6, -8.4, -5, q-7, q+5, 'porcelaine', '+y'); L.cyl((u, -9.6, q-5), (u, -9.6, q+3), 1.5, 'cuivre' if g else 'verre', 6); [L.boite(u-1.8, u+1.8, -10.6, -8, q+k-.9, q+k+.9, 'laiton') for k in (-5, 3)]
    L.boite(-w/2-2, w/2+2, -30, -2, z+h+2, z+h+3.4, 'tole', T=_tourne(0, -2, -18, 'X', z+h+2)); [L.tube([(u, -6, z+2), (u, -6, z-12), (u*.6, -3, z-26), (u*.5, -2, z-60)], .9, 'bitume', 5) for u in np.linspace(-w/2+6, w/2-6, n[0])]; L.boite(-w*.35, w*.35, -4, 1, z-61, z-56, 'fer_noir', '+y'); L.fin(); return ancre('interaction', Mx@V3((x, -10, z+h/2)), Mx.to_3x3()@V3((0,-1,0)), action='fusibles')
def palan(Mx, x, z, sail=170., charge=140., crochet=True):
    """rail de levage en I sortant du mur à la cote z, chariot à galets, palan à chaîne et crochet descendu de charge. Rend le point du crochet"""
    L = Lot('Palan', dec(Mx, x)); L.trajet([(0, 1, z), (0, -sail, z)], _I(20, 11), 'fer_noir'); L.barreau((0, 0, z+95), (0, -sail*.86, z+20), 2.4, 2.4, 'acier'); L.bosse(-12, 12, z+82, z+106, 2, 'fonte', .8, .3); L.bosse(-14, 14, z-8, z+28, 2, 'fonte', .8, .3); L.boite(-7, 7, -sail-1.5, -sail+1, z-2, z+22, 'peinture_rouge'); y = -sail*.78
    for s in (-1, 1): L.boite(s*7.5-1, s*7.5+1, y-13, y+13, z-9, z+9, 'fonte'); [L.rev([(3.6, 0), (4.6, 1), (4.6, 2.4)], (s*6.4, y+q, z+5), (-s, 0, 0), 'acier', 8) for q in (-7, 7)]
    L.boite(-8.5, 8.5, y-3, y+3, z-13, z-9, 'fonte'); L.rev([(9, -5), (12, -4), (12, 4), (9, 5)], (0, y, z-24), UX, 'peinture_rouge', 12); L.cyl((0, y, z-10), (0, y, z-14), 3, 'acier', 6)
    def ch(u, a, b, r=.55): n = max(2, int((a-b)/6)); [L.boite(u-(1.6 if i % 2 else .5), u+(1.6 if i % 2 else .5), y-(.5 if i % 2 else 1.6), y+(.5 if i % 2 else 1.6), a-(i+1)*(a-b)/n-1, a-i*(a-b)/n+.6, 'acier', '-z+z') for i in range(n)]
    ch(3, z-32, z-charge); ch(-9, z-26, z-charge*1.25); ch(-11, z-26, z-charge*1.25)
    if crochet: q = z-charge; L.rev([(2, 0), (3.6, -4), (3.6, -9), (1.6, -12)][::-1], (3, y, q+1), UZ, 'fonte', 8); L.tube([(3, y, q-10), (3, y, q-15)]+[(3, y+6*math.cos(t), q-21+6*math.sin(t)) for t in np.linspace(1.4, -2.6, 8)], 1.5, 'acier', 6, bouts=True)
    L.fin(); return Mx@V3((x+3, y, z-charge-20))
def boite_livrets(Mx, x, z=125., graine=0):
    """boîte à livrets : fente de laiton à clapet, vantail à serrure carrée, numéro en Grille à huit"""
    L = Lot('Boite_livrets', dec(Mx, x)); L.boite(-17, 17, -13, 1, z-22, z+18, 'peinture_rouge', '+y'); L.bande([(-1, z+18), (15, z+18), (15, z+20), (-1, z+26)], -19, 19, 'fonte'); L.bosse(-12, 12, z+4, z+13, 1.6, 'laiton', .5, -12.9); L.boite(-9, 9, -14.7, -14.3, z+7.6, z+9.6, 'trou'); L.bosse(-13, 13, z-19, z, 1.4, 'peinture_rouge', .8, -12.9); L.rev([(2, 0), (1.6, 1.4)], (8, -14.2, z-9), (0,-1,0), 'laiton', 8); L.fin(); grille_huit(f'{4000+graine*37 % 6000}', dec(Mx, x-4, -14.4, z-9), pas=1.4, r=.26); ancre('interaction', Mx@V3((x, -14, z+8)), Mx.to_3x3()@V3((0,-1,0)), action='deposer_livret')
def soupirail(Mx, b, retrait=8., lueur=.5, graine=0, vapeur_=False):
    """grille de soupirail dans une baie basse : cadre et barreaux de fonte, cave noire ou rougeoyante, souffle de vapeur"""
    r = _alea_(graine, b['x'], b['z']); L = Lot('Soupirail', Mx); C = contour(b, 0, 6); L.suit(C, [(-retrait, -1), (-retrait, 4), (-retrait-4, 4)], 'fonte', ferme=True); K = contour(b, 1, 6); L.add(('braise', .05+.12*r.random()) if r.random() < lueur else 'trou', [(a, retrait+18, c) for a, c in K], [tuple(range(len(K)))]); n = max(3, round(b['l']/11)); [L.boite(q-1.1, q+1.1, retrait-1, retrait+2, b['z']+2, _haut(b, q, -2), 'fonte', '-z+z+y') for q in np.linspace(b['x']-b['l']/2, b['x']+b['l']/2, n+2)[1:-1]]; L.boite(b['x']-b['l']/2, b['x']+b['l']/2, retrait-1.6, retrait+2.4, b['z']+b['h']*.5-1.4, b['z']+b['h']*.5+1.4, 'fonte', '-x+x+y'); L.fin()
    if vapeur_: vapeur(Mx@V3((b['x'], retrait-4, b['z']+b['h']*.6)), Mx.to_3x3()@V3((0, -1, .5)), .7, .22, .5, 'vapeur', 0)
def banc_veine(Mx, x, l=180., veine=True, graine=0):
    """banc à Veine 180 x 45, assise à 50, dossier à 70 au-dessus de la conduite calorifugée ; deux creux polis. Pose les ancres assise"""
    L = Lot('Banc', dec(Mx, x)); 
    if veine: L.cyl((-l/2-30, -14, 27), (l/2+30, -14, 27), 13, 'laine_laitier', 12); [L.rev([(13.6, -2), (13.6, 2)], (q, -14, 27), UX, 'fer_noir', 12) for q in np.arange(-l/2-24, l/2+30, 38)]; [L.rev([(17, -3), (17, 3)], (s*(l/2+28), -14, 27), UX, 'fonte', 12) for s in (-1, 1)]
    for s in (-1, 0, 1): u = s*(l/2-12); L.prisme([(-3, 0), (3, 0), (4, 8), (3, 46), (44, 46), (45, 50), (0, 50), (-4, 118), (-9, 118), (-5, 46)][::1], 4, 'fonte', Matrix.Translation((u+2, -4, 0))@Matrix(((0,0,-1,0), (-1,0,0,0), (0,1,0,0), (0,0,0,1))), True); L.boite(u-2, u+2, -46, -41, 0, 49, 'fonte', '-z'); L.boite(u-5, u+5, -50, -37, 0, 2, 'fonte', '-z')
    for i in range(6): y = -10-i*6.6; L.boite(-l/2, l/2, y-2.6, y+2.6, 49.5, 51.6, 'fonte')
    for i in range(5): q = 60+i*12; y = -3.4+(q-50)*.06; L.boite(-l/2, l/2, y-1, y+1, q-4, q+4, 'fonte')
    for u in (-l*.24, l*.22): L.boite(u-19, u+19, -46, -8, 51.5, 51.95, 'acier_poli', '-z')
    L.col(-l/2, l/2, -48, 0, 0, 51); L.fin(); D = Mx.to_3x3()@V3((0,-1,0)); [ancre('assise', Mx@V3((x+u, -28, 51.6)), D, dossier=True, chaleur=35) for u in (-l*.24, l*.22)]
def chasse_roue(p):
    """borne chasse-roue de fonte, base Ø 40, hauteur 50"""
    L = Lot('Chasse_roue', Matrix.Translation(V3(p))); L.rev([(20, 0), (20, 4), (11, 26), (8, 40), (9, 44), (6, 50), (.5, 52)], (0,0,0), UZ, 'fonte', 12, False); L.rev([(13.1, 20), (12.7, 23.5), (10.8, 26.6)], (0,0,0), UZ, 'acier', 12, False); L.col(-16, 16, -16, 16, 0, 50); L.fin()

# ---------------- 9. intérieur
def cloison(Mx, l, h=320., baies=(), ep=14., mat='brique_vernissee', frise='email_bleu', plinthe='carreau_ciment', detail=0):
    """cloison de brique vernissée à deux faces, plinthe et frise émaillée des deux côtés. Rend le haut"""
    mur(Mx, l, h, baies, mat, ep, mat, arcs=None, appui=None, linteau='fer', detail=detail, chants='hgd'); L = Lot('Frise', Mx)
    for T, B in ((None, baies), (Matrix.Translation((0, ep, 0))@Matrix.Rotation(math.pi, 4, 'Z'), [dict(b, x=-b['x']) for b in baies])):
        for S, m, z in (([(1.6, 0), (1.6, 13), (0, 15)], plinthe, 5), ([(0, 128), (.8, 128), (.8, 138), (0, 138)], frise, 130)):
            for a, b in _pleins(l, B, z, z+6, 1): L.bande(S, a, b, m, T=T)
    L.fin(); return dec(Mx, z=h)
def sol_carreau(x0, x1, y0, y1, z=0., mat='carreau_ciment', bord='pierre', graine=0, usure=.05, col=True):
    """sol de carreau ciment à bordure, grandes dalles subdivisées, plaques de tôle de réparation"""
    L = Lot('Sol'); r = _alea_(graine, x0, y0, z); b = 18 if bord else 0; nx, ny = max(1, round((x1-x0)/200)), max(1, round((y1-y0)/200)); X, Y = np.linspace(x0+b, x1-b, nx+1), np.linspace(y0+b, y1-b, ny+1); V = [(x, y, z) for x in X for y in Y]; L.add(mat, V, [(i*(ny+1)+j, (i+1)*(ny+1)+j, (i+1)*(ny+1)+j+1, i*(ny+1)+j+1) for i in range(nx) for j in range(ny)])
    if bord: [L.boite(*q, z-3, z+.3, bord, '-z') for q in ((x0, x1, y0, y0+b), (x0, x1, y1-b, y1), (x0, x0+b, y0+b, y1-b), (x1-b, x1, y0+b, y1-b))]
    for i in range(nx):
        for j in range(ny):
            if r.random() < usure*2: u, v = r.uniform(X[i]+20, X[i+1]-60), r.uniform(Y[j]+20, Y[j+1]-50); w, h = r.uniform(25, 60), r.uniform(25, 50); L.boite(u, u+w, v, v+h, z-.5, z+.5, 'plaque_sol', '-z'); L.rivets([(u+a, v+c, z+.5) for a in (3, w-3) for c in (3, h-3)], UZ, 1.1, 'acier', True)
    if col: L.col(x0, x1, y0, y1, z-15, z)
    L.fin()
def suspension(p, chute=120., puissance=110., portee=8., groupe='atelier', mat='peinture_verte', grille=False):
    """suspension d'atelier : rosace en p (plafond), câble, abat-jour émaillé Ø 40, ampoule, lampe réelle. Rend le point lumineux"""
    L = Lot('Suspension', Matrix.Translation(V3(p))); L.rev([(4, -6), (7, -2), (7, 1)], (0,0,0), UZ, 'porcelaine', 8); L.cyl((0, 0, -5), (0, 0, -chute+16), .6, 'bitume', 5, False); z = -chute; L.rev([(20, z), (20.6, z+1.4), (7, z+11), (5, z+18), (2, z+20), (.4, z+21)], (0,0,0), UZ, mat, 14, False); L.rev([(5, z+10), (20.6, z+.6)], (0,0,0), UZ, 'email_blanc', 14, False); _ampoule(L, (0, 0, z+9), -UZ, 3.6, 2.)
    if grille: L.tube([(20*math.cos(t), 20*math.sin(t), z-2) for t in np.arange(12)*np.pi/6], .5, 'fer_noir', 4, True)
    L.fin(); q = V3(p)+UZ*(z-1); lampe(q, puissance, portee=portee, d=(0,0,-1), angle=160, groupe=groupe); return q
def rayonnage(Mx, x, l=180., h=220., n=5, prof=45., charge=True, graine=0):
    """rayonnage de cornières et tôle adossé au mur, chargé de caisses, bidons et bocaux. Rend la liste des niveaux"""
    r = _alea_(graine, x, l); L = Lot('Rayonnage', dec(Mx, x)); Z = [12+(h-16)*i/(n-1) for i in range(n)]
    for u in np.linspace(-l/2, l/2, max(2, round(l/110)+1)): [L.boite(u-1.8, u+1.8, y-1.8, y+1.8, 0, h, 'fer_noir', '-z') for y in (-2, -prof)]
    L.barreau((-l/2, -1, 10), (l/2, -1, h-6), .6, 3, 'fer_noir')
    for z in Z: L.boite(-l/2, l/2, -prof-1, 1, z-1.5, z, 'tole'); L.boite(-l/2, l/2, -prof-2, -prof-.8, z-4.5, z+1, 'fer_noir')
    for z in (Z[:-1] if charge else ()):
        q = -l/2+6
        while q < l/2-20:
            w = r.uniform(12, 34); hh = r.uniform(.35, .82)*(h-16)/(n-1); k = r.random(); w = min(w, l/2-5-q); y = -prof/2+r.uniform(-4, 4)
            if k < .45: L.boite(q, q+w, y-w*.4, y+w*.4, z, z+hh, str(r.choice(['tole_rouillee', 'peinture_verte', 'tole', 'peinture_rouge', 'fer_blanc'])), '-z'); L.boite(q-.5, q+w+.5, y-w*.4-.5, y+w*.4+.5, z+hh*.8, z+hh*.8+2, 'fer_noir', '-z')
            elif k < .8: ra = min(w/2, 11); L.rev([(ra, z), (ra, z+hh*.75), (ra*.4, z+hh*.88), (ra*.4, z+hh)], (q+ra, y, 0), UZ, str(r.choice(['fer_blanc', 'cuivre', 'laiton_mat', 'tole', 'verre_ambre'])), 9)
            q += w+r.uniform(2, 12)
    L.col(-l/2, l/2, -prof, 0, 0, h); L.fin(); return Z
def comptoir(Mx, x, l=240., h=105., prof=60., dessus='zinc', mat='fonte', graine=0):
    """comptoir : façade de fonte à panneaux, dessus de zinc bordé de laiton, barre repose-pied. Le client se tient côté -Y. Pose l'ancre poste derrière"""
    L = Lot('Comptoir', dec(Mx, x)); L.boite(-l/2, l/2, -prof/2, prof/2, 10, h-5, mat, '-z+z'); L.boite(-l/2+4, l/2-4, -prof/2+6, prof/2-4, 0, 11, 'fer_noir', '-z+z'); n = max(1, round(l/80)); w = l/n
    for i in range(n): a = -l/2+i*w; L.bosse(a+7, a+w-7, 20, h-17, 3, 'peinture_verte', 2, -prof/2+.2); L.bosse(a+17, a+w-17, 30, h-27, 2.4, 'peinture_verte', 2, -prof/2-2.6)
    for i in range(n+1): u = min(max(-l/2+i*w, -l/2+5), l/2-5); L.bande([(0, 10), (4, 10), (4, h-20), (9, h-8), (9, h-5), (0, h-5)], u-4, u+4, mat, y=-prof/2)
    L.boite(-l/2-6, l/2+6, -prof/2-12, prof/2+4, h-5, h-1, 'fer_noir'); L.boite(-l/2-5, l/2+5, -prof/2-11, prof/2+3, h-1.2, h, dessus, '-z'); L.trajet([(-l/2-6, -prof/2-12, h-5), (l/2+6, -prof/2-12, h-5)], [(0, 0), (1.4, .4), (1.4, 4.6), (0, 5.4)], 'laiton'); L.cyl((-l/2+4, -prof/2-13, 18), (l/2-4, -prof/2-13, 18), 2.2, 'laiton', 8); [L.barreau((q, -prof/2+1, 13), (q, -prof/2-13, 18), 2.4, 2.4, 'laiton_mat') for q in np.linspace(-l/2+16, l/2-16, n+1)]
    L.col(-l/2-6, l/2+6, -prof/2-12, prof/2+4, 0, h); L.fin(); ancre('poste', Mx@V3((x, prof/2+45, 0)), Mx.to_3x3()@V3((0,-1,0)), metier='comptoir'); ancre('interaction', Mx@V3((x, -prof/2-10, h)), Mx.to_3x3()@V3((0,-1,0)), action='comptoir')

# ---------------- 10. façade entière
STYLES = dict(
    cendre=dict(mur='brique', arcs='brique', orne='pierre', socle='pierre', socle_h=60, fen=(100, 170, 'arc', (3, 4)), z=100, pil=None, l_pil=40, bande='plat', corn=('brique', 28, 52), usure=.28, tole=.35, volets=.4),
    presses=dict(mur='brique', arcs='refractaire', orne='pierre', socle='pierre', socle_h=90, fen=(124, 214, 'arc', (4, 5)), z=88, pil=1, l_pil=44, bande='dents', corn=('brique', 42, 72), usure=.12, tole=.08, volets=.12),
    fonderie=dict(mur='brique', arcs='pierre', orne='pierre', socle='pierre', socle_h=120, fen=(116, 238, 'cintre', (4, 5)), z=74, pil=1, l_pil=56, bande='larmier', corn=('pierre', 54, 90), usure=.04, tole=.0, volets=.0))
def facade(Mx, l, niveaux=3, style='presses', motif=None, travee=240., graine=0, allumee=.3, interieur=None, onglets='', portes=None, conduites=True, corniche_=True, socle=True, detail=1, ep=36., pilastres=None, h_niveau=360., rdc=None, descentes='d', angles='', z=0., reglages=None):
    """façade entière composée sur la trame. niveaux : nombre d'étages (rdc compris), h_niveau et rdc : leurs hauteurs. style : cendre, presses, fonderie. motif : une chaîne par niveau (la dernière se répète), une lettre par travée :
    F fenêtre, D deux fenêtres étroites, G grand cintre, V verrière, O œil-de-bœuf, M murée, B oriel, P Q R portes P3 P4 P5 (R prend deux travées : 'R.'), T trappe P1, S soupirail, . plein.
    portes : liste d'options de porte() dans l'ordre. pilastres : tous les n travées (0 = sans). angles : 'g', 'd' reçoivent une chaîne d'angle ; onglets : bouts où corniche et bandeaux tournent. descentes : bouts munis d'une descente. reglages : remplace des valeurs de STYLES.
    Rend dict(haut=cote du dessus de corniche, mur=cote du haut du mur, baies=[(niveau, lettre, baie)], portes=[pivots], z=[cotes des niveaux], x=[axes des travées])"""
    S = {**STYLES[style], **(reglages or {})}; r = np.random.default_rng(graine*101+7); n = max(1, round(l/travee)); w = l/n; H = [rdc or h_niveau]+[h_niveau]*(niveaux-1); Z = [z+sum(H[:i]) for i in range(niveaux)]; X = [-l/2+(i+.5)*w for i in range(n)]; motif = motif or ['P'+'F'*(n-1), 'F'*n]; motif = [motif] if isinstance(motif, str) else motif; B = []; portes = list(portes or []); fw, fh, fg, fp = S['fen']; pil = S['pil'] if pilastres is None else pilastres; lib = w-(S['l_pil'] if pil else 0)-24; fw = min(fw, lib)
    for k in range(niveaux):
        ligne = motif[min(k, len(motif)-1)]; hn = H[k]; mx = hn-34-(38 if k == 0 and conduites else 0)
        for i in range(n):
            c = ligne[i % len(ligne)]; x = X[i]; q = Z[k]; zz = max(S['z'], S['socle_h']+14 if k == 0 and socle else 0)
            f = lambda bw, bh, g, b0=zz: baie(x, q+b0, bw, min(bh, mx-b0-(24 if g != 'droit' else 28)), g)
            if c == 'F': B.append((k, c, f(fw, fh, fg)))
            elif c == 'D': d = min(76, lib/2-14); [B.append((k, c, dict(f(d, fh, fg), x=x+s*(d/2+12)))) for s in (-1, 1)]
            elif c == 'G': g = min(lib, 170); B.append((k, c, f(g, 268, 'cintre' if style != 'cendre' else 'arc', 46 if k else zz)))
            elif c == 'V': B.append((k, c, f(lib, 262, 'droit' if style == 'cendre' else 'arc', 52 if k else zz)))
            elif c == 'O': B.append((k, c, baie(x, q+hn*.42, 84, 84, 'rond')))
            elif c == 'M': B.append((k, c, f(fw, fh, fg)))
            elif c == 'S': B.append((k, c, baie(x, q+16, 90, 40, 'arc', 10, nu=True)))
            elif c == 'T': B.append((k, c, baie_porte(x, 'P1', z=q+3, nu=True)))
            elif c in 'PQR': cl = dict(P='P3', Q='P4', R='P5')[c]; im = 0 if c == 'R' else min(62 if style != 'fonderie' else 70, max(0, mx-CLASSES[cl][1]-9-30)); im = im if im > 26 else 0; g = 'arc' if im and style != 'cendre' else 'droit'; B.append((k, c, baie_porte(x+(w/2 if c == 'R' else 0), cl, g, q, im, fleche=20)))
            elif c == 'B': B.append((k, c, None)); bow_window(Mx, x, q+20, min(lib+20, 200), hn-34, graine=graine*13+i+k, allumee=allumee)
    bs = [b for *_, b in B if b]; ht = sum(H); top = z+ht; mur(Mx, l, ht, bs, S['mur'], ep, interieur, z=z, arcs=S['arcs'], appui=S['orne'], linteau=S['orne'] if style != 'cendre' else 'fer', detail=detail)
    if socle: soubassement(Mx, l, S['socle_h'], 5 if style == 'cendre' else 8, S['socle'], bs, z, 2 if detail else 0, onglets)
    for k in range(1, niveaux): bandeau(Mx, l, Z[k]-(8 if S['bande'] == 'plat' else 12), S['orne'] if S['bande'] != 'dents' else S['mur'], S['bande'], [b for b in bs if b['z']+b['h'] > Z[k]-14 and b['z'] < Z[k]+14], onglets)
    if pil:
        for i in range(0, n+1, pil):
            x = -l/2+i*w; lp = S['l_pil']; x = min(max(x, -l/2+lp/2+(2 if 'g' not in onglets else 0)), l/2-lp/2)
            if any(b and abs(b['x']-x) < b['l']/2+lp/2 for b in bs if b['z'] < z+H[0]*.9 and b['l'] > lib+1): pilastre(Mx, x, z+H[0]+92 if niveaux > 1 else z, top, lp, 11, S['mur'], S['orne'], 'cul')
            else: pilastre(Mx, x, z, top, lp, 11 if style != 'fonderie' else 16, S['mur'], S['orne'])
    for c in angles: chaine_angle(Mx, l, z+(S['socle_h']+4 if socle else 0), top-4, c, S['orne'])
    piv = []; lum = 0
    for j, (k, c, b) in enumerate(B):
        g = graine*53+j; dt = detail if k < 2 else min(detail, 1) if k < 3 else 0
        if c in 'FDG': lum += fenetre(Mx, b, (2, fp[1]) if c == 'D' else fp if c == 'F' else (6, 5), allumee=allumee, usure=S['usure'], graine=g, detail=dt, fond=interieur is None, retrait=18 if style != 'fonderie' else 22)
        elif c == 'V': lum += verriere(Mx, b, allumee=min(1, allumee*1.5), usure=S['usure'], graine=g, detail=dt, fond=interieur is None)
        elif c == 'O': oeil_de_boeuf(Mx, b, g, allumee, detail=dt, fond=interieur is None)
        elif c == 'M': fenetre_muree(Mx, b, 'refractaire' if S['mur'] == 'brique' else 'brique', graine=g)
        elif c == 'S': soupirail(Mx, b, graine=g, vapeur_=r.random() < .4)
        elif c in 'PQRT': piv.append(porte(Mx, b, **{**dict(graine=g, mat=str(r.choice(['peinture_verte', 'peinture_noire', 'peinture_rouge', 'tole'])), matricule=f'{4000+int(r.integers(0, 1999))}' if c != 'T' else '', fond=interieur is None, detail=2 if k == 0 else 1), **(portes.pop(0) if portes else {})}))
        if c == 'F' and r.random() < S['volets']: volets(Mx, b, 0 if r.random() < .25 else 1, graine=g, mat='fonte' if r.random() < .5 else 'peinture_verte')
    for k in range(niveaux):                                               # réparations : tôles et briques refaites entre les baies
        for i in range(n):
            if r.random() < S['tole']+S['usure']*.5:
                s = r.uniform(26, 60); x = X[i]+r.choice((-1, 1))*(w/2-s/2-(S['l_pil']/2 if pil else 6)-4); zr = Z[k]+r.uniform(120, 230); u = min(s, w/2-fw/2-(S['l_pil']/2 if pil else 0)-20)
                if u > 14 and not any(abs(b['x']-x) < b['l']/2+u/2+3 and b['z']-14 < zr+50 and b['z']+b['h']+26 > zr for b in bs): rapiecage(Mx, x, zr, u, r.uniform(26, 50), str(r.choice(['tole_rouillee', 'zinc', 'refractaire', 'tole'])), graine+i+k)
    if conduites: hc = z+H[0]-40; libre = [x for x in np.arange(-l/2+50, l/2-40, 60)]; q = r.permutation(libre) if libre else []; porte_conduites(dec(Mx, y=-(11 if pil else 0)) if pil else Mx, l, hc, lyres=q[:1] if l > 900 else (), vannes=q[1:2], purges=[v for v in q[2:3+int(l > 1000)] if not any(b['passe'] and abs(b['x']-v) < b['l']/2+20 for b in bs)], graine=graine, detail=detail)
    haut = corniche(Mx, l, top-(S['corn'][2]*.55 if corniche_ else 0), S['corn'][1], S['corn'][2], S['corn'][0], onglets, w/2 if w/2 < 150 else w/3, S['mur'], detail=detail) if corniche_ else top
    for c in descentes: descente(Mx, (l/2-S['l_pil']/2-(18 if pil else -4)-10)*(1 if c == 'd' else -1), z, top-(S['corn'][2]*.55 if corniche_ else 0)-6, graine=graine, y=-(10 if not pil else 10)-S['corn'][1]*0)
    return dict(haut=haut, mur=top, baies=B, portes=piv, z=Z, x=X)
