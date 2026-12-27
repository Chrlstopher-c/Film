"""Ouvré commun de série VII. Silhouette en bouteille : petite tête à casquette, pèlerine de tôle tombante, longs bras lourds, taille ouverte, tablier fendu.
Dos chargé à droite d'un accumulateur rond, à gauche d'une batterie carrée. La clé à volant dépasse de l'épaule droite, le pavillon d'oreille déborde à gauche. Un œil payé, l'autre orbite condamnée d'une tôle. Côté droit de la créature = x négatif."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import anim
demarrer('ouvre_serie_vii', 'creature', tol=.04 if os.environ.get('ATELIER_MODE', 'jeu') == 'jeu' else None)
rad = math.radians; I4 = Matrix.Identity(4); T4 = lambda *p: Matrix.Translation(p if len(p) == 3 else p[0]); VERT, LAI, LAM = 'peinture_verte', 'laiton', 'laiton_mat'
JEU = R['mode'] == 'jeu'

# ================ outils légers de la pièce : mêmes organes que l'atelier, facettes comptées pour la foule
def solide(nom, V, F, mat, lisse=45.):
    """volume fermé, faces retournées vers l'extérieur si besoin"""
    V = np.array([tuple(v) for v in V]); s = sum(float(np.dot(V[f[0]], np.cross(V[f[i]], V[f[i+1]]))) for f in F for i in range(1, len(f)-1))
    return maillage(nom, V, [f[::-1] for f in F] if s < 0 else F, mat, lisse=lisse)
def anneau(c, X, Y, w, h, e=2.6, n=12):
    """section superelliptique de centre c, largeurs w sur X et h sur Y"""
    c, X, Y = V3(c), V3(X), V3(Y); g = lambda q: math.copysign(abs(q)**(2/e), q); return [c+X*(w/2*g(math.cos(a)))+Y*(h/2*g(math.sin(a))) for a in np.linspace(0, 2*np.pi, n, endpoint=False)+np.pi/n]
def loft(nom, S, mat, lisse=45.):
    n = len(S[0]); F = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(len(S)-1) for j in range(n)]+[list(range(n))[::-1], [(len(S)-1)*n+j for j in range(n)]]; return solide(nom, [p for s in S for p in s], F, mat, lisse)
def arc(nom, c, rx, ry, a0, a1, n, sec, mat, Mx=I4, lisse=45.):
    """section fermée [(écart au rayon, hauteur)] balayée autour d'une ellipse ; angle 0 = avant (-Y), sens vers +X. Tour complet si a1-a0 = 360"""
    plein = abs(a1-a0-360) < 1e-6; A = np.radians(np.linspace(a0, a1, n+1))[:n+(not plein)]; k = len(sec); V = [Mx@V3((c[0]+(rx+d)*math.sin(a), c[1]-(ry+d)*math.cos(a), c[2]+z)) for a in A for d, z in sec]; m = len(A)
    F = [[i*k+j, i*k+(j+1) % k, ((i+1) % m)*k+(j+1) % k, ((i+1) % m)*k+j] for i in range(m if plein else m-1) for j in range(k)]+([] if plein else [list(range(k))[::-1], [(m-1)*k+j for j in range(k)]]); return solide(nom, V, F, mat, lisse)
def coque(nom, a, b, av, prof, a0, a1, n, ep, mat, plat=1.):
    """tôle roulée autour de l'axe a-b. prof : [(part de longueur, rayon)], angles comptés depuis la direction av, plat : aplatissement latéral"""
    a, b = V3(a), V3(b); L = (b-a).length; F0 = base3(a, av, b-a); A = np.radians(np.linspace(a0, a1, n)); k = len(prof); V = []
    for e in (0, -ep): V += [F0@V3(((r+e)*math.cos(t), (r*plat+e)*math.sin(t), L*q)) for q, r in prof for t in A]
    N = k*n; F = [[i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j] for i in range(k-1) for j in range(n-1)]; F += [[N+v for v in f[::-1]] for f in F]; bd = [j for j in range(n)]+[i*n+n-1 for i in range(1, k)]+[(k-1)*n+j for j in range(n-2, -1, -1)]+[i*n for i in range(k-2, 0, -1)]; F += [[p, N+p, N+q, q] for p, q in zip(bd, bd[1:]+bd[:1])]; return solide(nom, V, F, mat, 40.)
def sur_coque(a, b, av, prof, plat, L):
    """points et normales de la coque : L = [(part de longueur, angle)]"""
    a, b = V3(a), V3(b); F = base3(a, av, b-a); r = lambda q: np.interp(q, *zip(*prof)); P = [F@V3((r(q)*math.cos(rad(t)), r(q)*plat*math.sin(rad(t)), (b-a).length*q)) for q, t in L]; return P, [F.to_3x3()@V3((math.cos(rad(t)), math.sin(rad(t))/plat, 0)) for q, t in L]
def chiffre(t, x, z, h, mat, dehors=.44):
    """pochoir peint, épouse le galbe de la poitrine"""
    o = texte(t, T4(0,0,0), h, mat, 0.); o.data.resolution_u = 1; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); V = [sur(x+v.co.x, z+v.co.y, dehors=dehors)[0] for v in me.vertices]; F = [list(p.vertices) for p in me.polygons]; bpy.data.objects.remove(o); return maillage('Chiffre', V, F, mat)
def riv(P, N, r=.3, mat='bronze'):
    """têtes de rivet : cinq pans, quatre pour les moyennes, une pointe pour les petites"""
    if not JEU: return rivets(P, N, r, mat)
    V = []; F = []; petit = r < .245
    for p, d in zip(P, N):
        Q = repere(p, d); b = len(V)
        if petit: V += [Q@V3((0, 0, r*.7))]+[Q@V3((1.1*r*math.cos(i*1.2566), 1.1*r*math.sin(i*1.2566), -.15*r)) for i in range(5)]; F += [(b, b+1+i, b+1+(i+1) % 5) for i in range(5)]; continue
        m = 4 if r < .35 else 5; w = 6.2832/m; V += [Q@V3((k*r*math.cos(i*w), k*r*math.sin(i*w), z*r)) for k, z in ((.8, .45), (1.08, -.3)) for i in range(m)]; F += [tuple(b+i for i in range(m))]+[(b+i, b+m+i, b+m+(i+1) % m, b+(i+1) % m) for i in range(m)]
    return maillage('Rivets', V, F, mat, lisse=80.) if V else None
def riv_ligne(a, b, n, pas=1.8, r=.3, mat='bronze'): a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return riv([a.lerp(b, t) for t in np.linspace(0, 1, k)], [n]*k, r, mat)
def boulon(p, n, r=.32, mat='acier'):
    """tête carrée sur rondelle à six pans"""
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    if r > .3 or not JEU: tour('Rondelle', [(r*1.6,-r*.2), (r*1.5,r*.25), (0,r*.25)], F, 'fer_noir', 6); tour('Vis', [(r*1.2,-r*.1), (r*1.1,r*1.1), (0,r*1.2)], F, mat, 4)
def fente(p, n, r=.2, mat=LAI): F = repere(p, n, p[0]*3.+p[2]); tour('Vis', [(r*1.1,-r*.4), (r*1.,r*.5), (0,r*.8)], F, mat, 6); maillage('Fente', [(-r*.9,-r*.14,r*.72), (r*.9,-r*.14,r*.72), (r*.9,r*.14,r*.72), (-r*.9,r*.14,r*.72)], [(0,1,2,3)], 'trou').matrix_world = F
def bar(nom, a, b, r, mat, n=7): a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, n) if JEU else barre(nom, a, b, r, mat)
def bloc(nom, Mx, w, h, d, mat): V = [Mx@V3((x*w/2, y*h/2, z*d/2)) for x, y, z in ((-1,-1,-1), (1,-1,-1), (1,1,-1), (-1,1,-1), (-1,-1,1), (1,-1,1), (1,1,1), (-1,1,1))]; return solide(nom, V, [(3,2,1,0), (4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], mat, 20.)
def boudin(p, q, R0, r, n, mat='acier'): F = repere(p, V3(q)-V3(p)); L = (V3(q)-V3(p)).length; k = int(n*(7 if JEU else 24)); return tuyau('Ressort', [F@V3((R0*math.cos(t), R0*math.sin(t), L*t/(2*np.pi*n))) for t in np.linspace(0, 2*np.pi*n, k)], r, mat, lisse=False, n=4 if JEU else None)
def art(p, axe, r, L, mat=LAM, n=12, gr=True, nv=3):
    """articulation : moyeu épaulé, chapeaux d'acier, vis de chapeau, graisseur"""
    p = V3(p); ax = V3(axe).normalized(); h = L/2; tour('Moyeu', [(0,-h), (r*.8,-h), (r,-h+r*.14), (r,-h*.42), (r*.86,-h*.34), (r*.86,h*.34), (r,h*.42), (r,h-r*.14), (r*.8,h), (0,h)], repere(p, ax), mat, n)
    for s in (1,-1):
        F = repere(p+ax*s*h, ax*s); tour('Chapeau', [(r*.62,-.1), (r*.58,r*.12), (r*.22,r*.12), (r*.2,r*.3), (0,r*.3)], F, 'acier', 6)
        for i in range(nv): q = F@V3((r*.41*math.cos(i*6.283/nv+.4), r*.41*math.sin(i*6.283/nv+.4), r*.12)); tour('Vis', [(r*.11,-.05), (r*.1,r*.09), (0,r*.1)], repere(q, ax*s), 'fer_noir', 4)
    if gr: d = UZ if abs(ax.z) < .8 else -UY; tour('Graisseur', [(.22,-.3), (.22,.35), (.42,.4), (.42,.95), (0,1.1)], repere(p+d*r*.84, d), LAI, 6)
def cyl(p, q, D, tige, sortie, pv, mat='fer_noir', n=8, huile=None):
    """vérin double effet, corps sur pv[0], tige sur pv[1]"""
    p, q = V3(p), V3(q); d = (q-p).normalized(); L = (q-p).length; r = D/2; b0 = r*.8; b1 = b0+(L-b0-r)*(1-sortie); F = repere(p, d); ax = UX if abs(d.x) < .8 else UY; ax = (ax-d*ax.dot(d)).normalized(); av = set(bpy.data.objects)
    tour('Fut', [(0,b0-r*.2), (r*.9,b0-r*.2), (r*1.18,b0), (r*1.18,b0+r*.5), (r,b0+r*.6), (r,b1-r*.75), (r*1.2,b1-r*.65), (r*1.2,b1-r*.05), (r*.75,b1), (0,b1)], F, mat, n); tour('Presse_etoupe', [(r*.8,b1-.1), (r*.8,b1+r*.35), (tige*.6,b1+r*.5), (tige*.4,b1+r*.5)], F, LAI, 6); ch = lambda c: tour('Chape', [(0,-r*.6), (r*.75,-r*.6), (r*.75,r*.6), (0,r*.6)], repere(c, ax), 'acier', 6); ch(p); s = (V3(huile or -UY)); s = (s-d*s.dot(d)).normalized(); out = []
    for t in (b0+r*.3, b1-r*.35): e = p+d*t+s*r; tour('Raccord', [(.5,-.2), (.75,.4), (.75,1.1), (0,1.2)], repere(e, s), LAI, 5); out.append(e+s*1.)
    corps = set(bpy.data.objects)-av; av = set(bpy.data.objects); bar('Tige', p+d*(b0+(b1-b0)*.4), q-d*r*.3, tige/2, 'acier_poli', 6); ch(q); viser(corps, pv[0], p, pv[1], q); viser(set(bpy.data.objects)-av, pv[1], q, pv[0], p); return out
def joue(p, q, axe, r0, r1, ep, dec, mat, trous=2):
    """longeron ajouré à arêtes cassées"""
    p, q = V3(p), V3(q); L = (q-p).length; n = 7; th = np.linspace(-np.pi/2, np.pi/2, n); C = [(L+r1*math.cos(a), r1*math.sin(a)) for a in th]+[(-r0*math.cos(a), -r0*math.sin(a)) for a in th]; H = [C]; a, b = r0*1.25, L-r1*1.25; s = (b-a)/max(trous, 1)
    for i in range(trous): x0 = a+s*(i+.12); x1 = a+s*(i+.88); w = lambda x: (r0+(r1-r0)*x/L)*.55; H.append([(x0,-w(x0)), (x1,-w(x1)*.5), (x1,w(x1)), (x0,w(x0)*.5)] if i % 2 else [(x0,-w(x0)*.5), (x1,-w(x1)), (x1,w(x1)*.5), (x0,w(x0))])
    return plaque('Longeron', H, ep, base3(p+V3(axe)*dec, q-p, axe), mat, min(.1, ep*.25))
def dent(nom, m, z, ep, Mx, mat, tours=0., vif=True, **k):
    """roue dentée inscrite au registre, flancs à deux points ; vif : sans chanfrein"""
    o = roue(nom, m, z, ep, Mx, mat, tours, k=2, **k); q = ENGRENAGES[-1]['o']
    if vif and JEU: q.data.bevel_depth = 0; q.data.extrude = ep/2
    return o
def mot(t, Mx, h, mat='encre'):
    """lettres peintes ou frappées, sans épaisseur"""
    o = texte(t, Mx, h, mat, 0.); o.data.resolution_u = 1; return o
def plaquette(p, n, lignes, w, h, mat=LAM, haut=UZ, r=.13):
    F = base3(p, V3(haut).cross(V3(n)), n); plaque('Plaquette', [rectangle(w, h)], .16, F, mat, .04)
    for y, t, s in lignes: mot(t, F@T4(0, y, .1), s)
    for sx in (-1, 1): tour('Vis', [(r,-.05), (r*.8,.09), (0,.1)], F@T4(sx*(w/2-.35), 0, .08), 'acier', 5)
    return F
def flex(pts, r, mat='bitume', n=6, bouts=True):
    P = lissage(pts, max(6, int(sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:]))/(r*(4.6 if JEU else 2.6))))*2+1); tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.14 if i % 2 else .94 for i in range(len(P))], n=n)
    if bouts:
        for a, b in ((P[0], P[2]), (P[-1], P[-3])): tour('Collier', [(r*1.6,-.15), (r*1.6,r*1.9), (r*.9,r*2.3)], repere(a, b-a), LAI, 6)
def cond(pts, r, mat='cuivre', coude=2., n=7):
    P = coudes(pts, coude); tuyau('Conduite', P, r, mat, lisse=False, n=n)
    for a, b in ((P[0], P[1]), (P[-1], P[-2])): tour('Ecrou', [(r*1.8,-.1), (r*1.8,r*1.7), (r*1.2,r*2.2), (r*.9,r*2.2)], repere(a, V3(b)-V3(a)), LAI, 6)

def ecailles(o, L, metal=LAM):
    """peinture sautée au choc : liseré sombre de la couche d'avant, métal au milieu. L = [(origine du rayon, direction, rayon)], projeté sur la tôle o"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); Mi = o.matrix_world.inverted(); c = [([], []), ([], [])]
    for i, (p, d, r) in enumerate(L):
        p, d = V3(p), V3(d).normalized(); Q = repere(p, d, i*1.7); g = np.random.default_rng(i*7+len(L)); k = r*g.uniform(.5, 1.3, 9); al = g.uniform(1.2, 2.2)
        for (V, F), e, h in zip(c, (1., .87), (.05, .1)):
            H_ = [o.ray_cast(Mi@(Q@V3((k[j]*e*al*math.cos(j*.698), k[j]*e*math.sin(j*.698), 0))), Mi.to_3x3()@d, distance=60., depsgraph=dg) for j in range(9)]
            if all(q[0] for q in H_) and max((q[1]-H_[0][1]).length for q in H_) < r*5: F.append(list(range(len(V), len(V)+9))[::-1]); V += [o.matrix_world@(q[1]+q[2]*h) for q in H_]
    for (V, F), m in zip(c, ('bronze', metal)):
        if V: maillage('Ecaille', np.array([tuple(v) for v in V]), F, m, lisse=80.)

# ================ axes du corps
H = {s: V3((s*11, 1, 93)) for s in (1,-1)}; K = {s: V3((s*11.6, -3, 51)) for s in H}; A = {s: V3((s*12, 3, 9.5)) for s in H}; O = {s: V3((s*12.3, -12, 2.6)) for s in H}
S = {s: V3((s*25, 0, 137)) for s in H}; E = {s: V3((s*27, 1.2, 107.5)) for s in H}; W = {s: V3((s*27.4, -3, 82)) for s in H}; ZV = [104.4, 109.2, 114., 118.8]; YV = 3.
BAS = pivot('bassin', (0,1,97)); TOUR = pivot('tourelle', (0,1,101.5), BAS); V_ = []; q = TOUR
for i, z in enumerate(ZV): q = pivot(f'vertebre_{i+1}', (0,YV,z), q); V_.append(q)
CAGE = V_[3]; COU = pivot('cou', (0,-3,150), CAGE); TETE = pivot('tete', (0,-9,157), COU); MACH = pivot('machoire', (0,-9.5,161.5), TETE); OEIL_P = V3((-3.3,-19.2,165.4)); OEIL = pivot('oeil', OEIL_P, TETE); PAUP = pivot('paupiere', OEIL_P+V3((0,-2,0)), OEIL); OREI = pivot('oreille', (8.8,-9,167), TETE)
CLAV = {s: pivot(f'clavicule_{s}', (s*7,2,146), CAGE) for s in H}; BRAS = {s: pivot(f'bras_{s}', S[s], CLAV[s]) for s in H}; AVB = {s: pivot(f'avant_bras_{s}', E[s], BRAS[s]) for s in H}; MAIN = {s: pivot(f'main_{s}', W[s], AVB[s]) for s in H}
CUI = {s: pivot(f'cuisse_{s}', H[s], BAS) for s in H}; TIB = {s: pivot(f'tibia_{s}', K[s], CUI[s]) for s in H}; PIED = {s: pivot(f'pied_{s}', A[s], TIB[s]) for s in H}; ORT = {s: pivot(f'orteil_{s}', O[s], PIED[s]) for s in H}
TAB = {s: [] for s in H}
for s in H:
    q = BAS
    for i, (y, z) in enumerate(((-12.2,99.5), (-13.6,82.5), (-14.,67.))): q = pivot(f'tablier_{s}_{i}', (s*9,y,z), q); TAB[s].append(q)
# clé rangée dans le dos : axe de la fourche, direction du pommeau, normale de la fourche
KC = V3((-36,24,170)); KD = V3((13,0,-56)).normalized(); KN = -UY; CLE = pivot('cle', KC, CAGE); LIV = pivot('livret', (18.6,-7,97), BAS)
PIG_T = pivot('pignon_tourelle', V3((0,1,103.5))+V3((math.sin(rad(52)),-math.cos(rad(52)),0))*14.4, BAS); PIG_C = {}; PIG_G = {}; DOI = {s: [] for s in H}; PCE = {}; EPL = {}; IRIS = []

# ================ tronc
ST = np.array([(118,14.5,9.5,1.5), (122,17.5,11.8,1), (130,20.6,13.2,.5), (138,20.4,13.4,0), (144,17,12.4,-.4), (149,12.4,10.4,-1.4), (153.5,7.6,7.6,-2.6)]); EXT = 2.7
def st(z): return [np.interp(z, ST[:,0], ST[:,k]) for k in (1,2,3)]
def ftronc(u, v):
    z = 118+35.5*v; ax, ay, yc = st(z); a = 2*np.pi*u; g = lambda q: np.sign(q)*np.abs(q)**(2/EXT); return np.stack([ax*g(np.sin(a)), yc-ay*g(np.cos(a)), z], 1)
def sur(x, z, tab=st, e=EXT, dehors=.0):
    """point et normale de l'avant d'une coque à la verticale de x, à la hauteur z"""
    f = lambda X, Z: -(tab(Z)[1]*(1-min(abs(X/tab(Z)[0]), .999)**e)**(1/e))+tab(Z)[2]; y = f(x, z); n = V3((f(x+.2, z)-f(x-.2, z), -.4, f(x, z+.2)-f(x, z-.2))); n = V3((n.x/.4, -1, n.z/.4)).normalized(); return V3((x, y, z))+n*dehors, n
def tol(nom, Q, f, mat, r=.22, ep=.3, base=.1, riv_=None, graine=3, bosse=.1, rm='bronze', allege=.42):
    P, N, T = Q; o = tole(nom, P, N, T, f, mat, base, ep, r, None, graine, bosse)
    if JEU and allege < 1: q = o.modifiers.new('Allege', 'DECIMATE'); q.ratio = allege
    if riv_:
        pp, pn = points_iso(P, N, T, f, riv_[0], riv_[1])
        if len(pp): riv(pp+pn*(base+ep), pn, riv_[2], rm)
    return o
with pris(CAGE):
    boite('Caisson', (0,1,134), (30,16,27), 'fer_noir', .6, sans='-z'); boite('Fond_dos', (0,9.6,131), (38,1.6,40), 'fonte', .4)
    Q = surface(ftronc, 128, 62, 1); P, N, T = Q; x, y, z = P.T; cadre = lambda x0, x1, z0, z1, r=2.: r-np.sqrt(np.maximum(np.maximum(x0+r-x, x-x1+r), 0)**2+np.maximum(np.maximum(z0+r-z, z-z1+r), 0)**2)+np.minimum(np.maximum(np.maximum(x0+r-x, x-x1+r), np.maximum(z0+r-z, z-z1+r)), 0)*-1
    dos = 7.5-y; fen = np.where(y < 0, cadre(2.6, 16.4, 121.6, 139.), -9.)
    PO_D = tol('Porte_droite', Q, np.minimum.reduce([-.7-x, z-119, 146.2-z, dos]), VERT, riv_=(1.,3.,.46), graine=4, bosse=.06, allege=.37); CA_G = tol('Cadre_gauche', Q, np.minimum.reduce([x+.4, z-119, 146.2-z, dos, -fen]), VERT, riv_=(1.,3.,.46), graine=8, allege=.37)
    tol('Col', Q, np.minimum.reduce([z-145.6, 153.2-2.9*lisse01(1., -6., y)-z, 12-y]), LAM, base=.35, riv_=(.8,2.7,.28), graine=6, rm='acier', allege=.28)
    arc('Ourlet_bas', (0,1.4,118.4), 14.9, 9.9, -130, 130, 22, [(-1,-.5), (.7,-.5), (.7,.9), (-1,.9)], LAI)
    # couture verticale des portes : charnière à gauche, trois fermoirs
    for z0 in (123, 132, 141): p, n = sur(-.5, z0, dehors=.5); boite('Fermoir', (0,0,0), (3.6,1.5,.5), LAI, .12, base3(p, UX, n)); boulon(p+UX*1.1+n*.2, n, .24); boulon(p-UX*1.1+n*.2, n, .24)
    # éclats de peinture : sous les fermoirs que l'on force, au bord que la ceinture racle, aux coins de la fenêtre
    ecailles(PO_D, [((x_,-40,z_), UY, r_) for x_, z_, r_ in ((-3.4,120.6,.8), (-6.6,120.3,.5), (-3.2,125.6,.55), (-3.6,130.2,.7), (-2.6,134.6,.45), (-3.6,143.6,.6), (-14.6,123.4,.75), (-16.4,127.2,.5), (-13.4,142.6,.5), (-6.2,131.7,.4))])
    ecailles(CA_G, [((x_,-40,z_), UY, r_) for x_, z_, r_ in ((1.9,127.4,.45), (1.7,137.2,.5), (5.6,120.3,.55), (12.6,120.4,.7), (17.6,132.4,.55), (3.2,140.6,.5))])
    # fenêtre du multiplicateur : fond noir, corps de pompe, train de remontage
    boite('Fond_fenetre', (9.5,-7.4,130), (15.5,.5,18.5), 'fer_noir', .1)
    F = repere((2.8,-9.2,124.), UX); tour('Multiplicateur', [(0,0), (2.2,0), (2.6,.4), (2.6,1.4), (2.1,1.6), (2.1,7.4), (2.6,7.6), (2.6,8.8), (1.4,9), (1.4,9.8), (.6,10), (0,10)], F, LAM, 16); piston(barre('Tige_pompe', (11.5,-9.2,124.), (15.6,-9.2,124.), .5, 'acier_poli', n=8), 1.6, 1.8)
    for k in range(5): a = k*1.2566; boulon((11.75,-9.2+2.0*math.cos(a), 124.+2.0*math.sin(a)), UX, .17)
    # remontage du barillet : module 4, assez gros pour se lire depuis le trottoir d'en face
    w = .5; G1 = repere((7.8,-9.9,133.5), -UY); dent('Remontage_22', .4, 22, .9, G1, LAI, -w*12/22, trou=.8, bras=5); G0, ph = engrener(G1, .4, 22, 12, rad(-34)); dent('Remontage_12', .4, 12, 1.3, G0@Matrix.Rotation(ph, 4, 'Z'), 'acier', w, trou=.5)
    G2 = G1@T4(0,0,1.15); dent('Remontage_12b', .4, 12, 1., G2, 'acier', -w*12/22, trou=.5); G3, ph = engrener(G2, .4, 12, 14, rad(-118)); dent('Remontage_14', .4, 14, .7, G3@Matrix.Rotation(ph, 4, 'Z'), 'cuivre', w*12/22*12/14, trou=.6)
    for g, l_ in ((G0,11.2), (G1,12.2), (G3,12.1)): c = g.translation; bar('Arbre', (c.x,-7.3,c.z), (c.x,-l_,c.z), .5, 'acier_poli', n=8); tour('Palier', [(1.5,0), (1.5,.7), (1.,1.2), (.5,1.2)], repere((c.x,-7.2,c.z), -UY), 'bronze', 8)
    cond([(4.4,-8.5,126.), (4.4,-8.5,137.8), (12.,-8.5,137.8), (15,-7.6,137.8)], .5, coude=1.4)
    # manomètre de poitrine (K-C07) et son tube
    p, n = sur(-10.2, 136.6, dehors=.2); cadran(repere(p, n), 3.7, 20, 16, 11.5, 20, (.05, 1.7)); tour('Bride_mano', [(4.9,-.8), (4.9,.35), (3.6,.6)], repere(p, n), LAM, 18)
    chiffre('14', -10.4, 125.6, 7.4, 'peinture_creme'); p, n = sur(-5.2, 145.1, dehors=.5)
    pl, nl = sur(9.6, 143.6, dehors=.4); plaquette(pl, nl, [(.42,'SÉRIE VII',.95), (-.55,'PROPRIÉTÉ DE LA FONDERIE',.5)], 9.4, 2.4)
    # cou : ossature sous soufflet de toile bitumée
    arc('Collerette', (0,-2.8,152.9), 7.4, 7.2, 0, 360, 18, [(-.9,-.6), (.5,-.6), (.5,.5), (-.9,.5)], LAI, T4(0,-2.8,152.)@Matrix.Rotation(rad(17), 4, 'X')@T4(0,2.8,-152.9))
with pris(COU):
    loft('Soufflet_cou', [anneau(V3((0,-2.9,150.6)).lerp(V3((0,-8.6,159)), i/8), UX, V3((0,.95,.3)), *((12.4,11.6) if i % 2 else (10,9.4)), 2., 14) for i in range(9)], 'bitume', 60.)
    for s in H: flex([(s*6.4,1.5,151.5), (s*8.4,1.2,155.5), (s*7.,-1.2,160.5)], .55, 'cuivre' if s > 0 else 'bitume')

# ================ dos : accumulateur rond à droite, batterie carrée à gauche, pot et trois cheminées
with pris(CAGE):
    AC = (-10.9,19.6); F = repere((*AC,107), UZ); tour('Accumulateur', [(0,0), (5.5,0), (9.6,1.6), (10.8,4.5), (10.8,40), (9.6,43), (5.5,44.8), (0,45.2)], F, 'tole', 24)
    for z in (113,129,146): arc('Sangle', (*AC,z), 10.8, 10.8, 0, 360, 17, [(-.2,-1), (.35,-1), (.35,1), (-.2,1)], LAM); boite('Tendeur', (AC[0]-7.4,AC[1]+8.4,z), (2.4,1.4,2.8), LAI, .2, T4(0,0,0)); boulon((AC[0]-7.4,AC[1]+9.1,z), UY, .34)
    riv_ligne((AC[0]+3,AC[1]+10.42,115.5), (AC[0]+3,AC[1]+10.42,143.5), (.27,.96,0), 1.8, .28, 'acier')
    tour('Autoclave', [(4.4,-.2), (4.4,1), (3.6,1.3), (1.6,1.3), (1.6,2.6), (1.2,3), (0,3)], repere((*AC,151.8), UZ), LAM, 14)
    for k in range(6): boulon((AC[0]+3.6*math.cos(k*1.047), AC[1]+3.6*math.sin(k*1.047), 152.8), UZ, .3)
    # prise d'injection, sous la main du bras du poste
    PV = V3((AC[0]-4,AC[1]+10.2,120.5)); dv = V3((-.36,.93,0)).normalized(); tour('Prise_vapeur', [(2.6,-.6), (2.6,.6), (1.7,.8), (1.7,2.2), (2.2,2.4), (2.2,3.6), (1.3,3.7), (1.2,2.6), (0,2.6)], repere(PV, dv), LAI, 12)
    for k in range(4): q = repere(PV, dv); boulon(q@V3((2.15*math.cos(k*1.57), 2.15*math.sin(k*1.57), .6)), dv, .2)
    # deux pinces à ressort tiennent la clé contre les sangles de l'accumulateur ; elle se déclipse vers la droite
    for z in (129, 146):
        q = KC+KD*((KC.z-z)/-KD.z); n_ = V3((q.x-AC[0], q.y-AC[1], 0)).normalized(); a_ = V3((*AC,z))+n_*10.9; bar('Bras_pince', a_, q-n_*1.4, .75, 'acier', 6); tour('Pied_pince', [(1.9,-.2), (1.9,.5), (1.1,1.), (.7,1.)], repere(a_, n_), LAM, 8); arc('Pince_cle', (0,0,0), .97, .97, 80, 280, 8, [(0,-.9), (.45,-.9), (.45,.9), (0,.9)], 'acier_poli', base3(q, UZ.cross(n_), UZ))
    BA = V3((10.4,20,130)); boite('Batterie', BA, (17.6,19.6,42), VERT, .5); boite('Couvercle_batterie', BA+UZ*20.6, (18.6,20.6,3), 'fer_noir', .4)
    for z in (-14, 10): boite('Feuillard', BA+UZ*z, (18.3,20.3,1.8), LAM, .15); boite('Boucle', BA+V3((5,10.5,z)), (3,1.4,3), LAI, .25)
    for z in (-6.5,-2.5,1.5): boite('Ouie', BA+V3((9.,1,z)), (1,12,1.2), 'trou', .1)
    for sx in (-1, 1): bloc('Corniere', T4(BA+V3((sx*8.5,9.5,-.4))), 1.5, 1.5, 41, 'fer_noir')
    tuyau('Poignee', coudes([BA+V3((-5,9.4,16.5)), BA+V3((-5,13,16.5)), BA+V3((5,13,16.5)), BA+V3((5,9.4,16.5))], 1.), .55, 'acier', lisse=False, n=7)
    bloc('Fenetre_elements', T4(BA+V3((0,9.8,-2.2))), 15.4, .5, 20.4, 'trou')          # fenêtre de charge : cinq éléments de fer nickelé sous leur barrette
    for k in range(5): tour('Element', [(0,0), (1.35,0), (1.35,17.2), (.7,18.2), (.7,19.2), (0,19.2)], repere(BA+V3((-6+3*k,9.9,-12)), UZ), 'acier' if k != 1 else 'laiton_mat', 9)
    bloc('Barrette', T4(BA+V3((0,11.2,2.6))), 15.8, .4, 1.1, 'cuivre'); bloc('Barrette', T4(BA+V3((0,11.2,-9.4))), 15.8, .4, 1.1, 'fer_noir')
    plaquette(BA+V3((-2.4,11.35,-3.4)), UY, [(.7,'24 V',1.7), (-1.2,'2 TH L\'ÉCHANGE',.66)], 7.4, 4.2, 'email_blanc')
    for s, m in ((-1,'encre_rouge'), (1,'cuivre')): tour('Borne', [(1.1,-.2), (1.1,1), (.6,1.2), (.6,2.2), (0,2.2)], repere(BA+V3((s*5,-5,22)), UZ), m if s > 0 else 'peinture_rouge', 8)
    flex([BA+V3((-5,-5,23.6)), (4,8,156), (5.5,2,154.4)], .5); flex([BA+V3((5,-5,23.6)), (16,9,155), (12,5,148)], .5)
    PO = V3((.4,29.4,110)); tour('Pot_detente', [(0,0), (3.6,.5), (4.2,2), (4.2,19), (3.4,21.5), (2.,22.5), (2.,24)], repere(PO, UZ), 'fonte', 16); boite('Bride_pot', (.4,24.5,122), (5,8,2.6), 'fer_noir', .3)
    for z in (113,128): arc('Bague_pot', (PO.x,PO.y,z), 4.2, 4.2, 0, 360, 14, [(-.1,-.6), (.5,-.6), (.5,.6), (-.1,.6)], LAM)
    d = V3((.0,.05,1)).normalized(); F = repere(PO+UZ*23, d); tour('Cheminee_fer', [(1.7,0), (1.35,.8), (1.35,17), (1.9,17.2), (1.9,18.4), (1.35,18.6), (1.35,36), (2.3,38.5), (2.3,39.6), (1.8,39.6), (1.1,36), (0,36)], F, 'fer_noir', 12)
    CH = F@V3((0,1.9,39.8)); CLAP = pivot('chapeau', CH, CAGE)
    with pris(CLAP): plaque('Chapeau_clapet', [cercle(0, -1.9, 2.5, 12)], .3, F@T4(0,1.9,40.1), 'tole', .06); bar('Charniere', F@V3((-1.4,1.95,39.9)), F@V3((1.4,1.95,39.9)), .4, LAI, n=6)
    F2 = repere((-7.6,24.6,150.5), V3((-.02,.06,1))); tour('Cheminee_cuivre', [(1.5,0), (1.5,2), (.8,2.4), (.8,14), (1.5,14.4), (1.5,18.4), (.9,18.8), (.9,19.2), (1.4,20.8), (.7,20.8), (0,18)], F2, 'cuivre', 10); F3 = repere((7.4,27.4,152), UZ)
    tuyau('Cheminee_laiton', coudes([(7.4,27.4,150.6), (7.4,27.4,163), (11.8,31.2,163.4)], 3.4), .95, LAI, lisse=False, n=9); tour('Socle_laiton', [(2,-.6), (2,.5), (1.2,1.2), (.9,1.2)], F3, LAM, 10)
    cond([(-10.9,10.,112.4), (-10.9,6.,112.4), (-2,6.,112.4), (-2,6.,119.)], .8, coude=1.8); tour('Vanne_isolement', [(.8,-1.6), (1.4,-1.5), (1.4,-.8), (1.,-.7), (1.,.7), (1.4,.8), (1.4,1.5), (.8,1.6)], repere((-6.6,6.,112.4), UX), LAM, 8); bar('Tige_vanne', (-6.6,6,112.4), (-6.6,6,108.6), .4, 'acier_poli', 5); arc('Volant_vanne', (-6.6,6,108.8), 1.6, 1.6, 0, 360, 10, [(-.25,-.25), (.25,-.25), (.25,.25), (-.25,.25)], 'peinture_rouge'); bloc('Rayon_vanne', T4(-6.6,6,108.8), 3.2, .5, .35, 'peinture_rouge')

# ================ colonne ouverte : cinq demi-vertèbres, roues de couplage module 4 (K-M01), vérins de dos
xr = 3.4; Mv = [base3((xr,YV,z), UZ, UX) for z in ZV]; Mg = [base3((-xr,YV,z), UZ, UX) for z in ZV]; R4 = lambda n, F, ph, p, mat: attacher(dent(n, .4, 12, 1.7, F@Matrix.Rotation(ph, 4, 'Z'), mat, trou=.9), p)
_, ph = engrener(Mv[0], .4, 12, 12, 0.); ph2 = engrener(Mv[1], .4, 12, 12, 0., ph)[1]; ph3 = engrener(Mv[2], .4, 12, 12, 0., ph2)[1]
R4('Couplage_A1', Mv[0], 0, TOUR, LAI); R4('Couplage_B2', Mv[1], ph, V_[1], 'bronze'); R4('Couplage_A3', Mv[2], ph2, V_[1], LAI); R4('Couplage_B4', Mv[3], ph3, V_[3], 'bronze'); R4('Couplage_A2', Mg[1], 0, V_[0], LAI); R4('Couplage_B3', Mg[2], ph, V_[2], 'bronze')
for i, p in enumerate([TOUR]+V_[:3]):
    with pris(p): boite('Vertebre', (0,YV+.6,ZV[i]-.2 if i else 104), (4.4,6.4,3.6 if i else 4.6), 'fonte', .5); bar('Axe_vertebre', (-5.4,YV,ZV[i]), (5.4,YV,ZV[i]), .95, 'acier_poli', n=8)
with pris(CAGE): boite('Vertebre_haute', (0,YV+.6,119.4), (4.4,6.4,5), 'fonte', .5); bar('Axe_vertebre', (-5.4,YV,ZV[3]), (5.4,YV,ZV[3]), .95, 'acier_poli', n=8); boite('Plancher', (0,1,119.6), (27,15,1.4), 'fer_noir', .3)
with pris(TOUR):
    arc('Tourelle', (0,1,101.6), 12.4, 11., 0, 360, 24, [(-9,-1.2), (.3,-1.2), (.6,-.6), (.6,.6), (.2,1.2), (-9,1.2)], LAM); 
    for a in np.arange(12)*30: x = 11.4*math.sin(rad(a)); y = 1-10*math.cos(rad(a)); boulon((x,y,102.8), UZ, .32)
# torsion du buste : couronne de 60 dents au module 4 vissée sur la tourelle, pignon de 12 planté sur la ceinture
Ft = T4(0,1,103.5); Gt, ph = engrener(Ft, .4, 60, 12, rad(-38))
with pris(TOUR): dent('Couronne_tourelle', .4, 60, .9, Ft, LAI, trou=10.7)
with pris(PIG_T): dent('Pignon_tourelle', .4, 12, 1.5, Gt@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=.6); tour('Ecrou_pignon', [(1.3,.6), (1.3,1.5), (.6,1.6), (.55,2.2), (0,2.3)], Gt, LAI, 6)
with pris(BAS): c = Gt.translation; bar('Arbre_tourelle', (c.x,c.y,99.5), (c.x,c.y,104.6), .65, 'acier_poli', 8); tour('Palier', [(2.4,-.4), (2.4,.8), (1.4,1.6), (.6,1.6)], repere((c.x,c.y,100.4), UZ), 'bronze', 10); bloc('Siege_pignon', T4(c.x*.93,c.y*.86,99.7), 6, 5, 1.8, 'fonte')
for s in H:
    pq = cyl((s*8.6,6.5,103), (s*8.6,6.8,120), 3.6, 1.6, .3, (TOUR, CAGE), huile=(s,-.3,0))
    with pris(V_[1]): flex([(s*5.5,-4.6,119.4), (s*(8.2 if s > 0 else 7),-7.6,113), (s*8.6,-6.4,106.5), (s*6.8,-3.6,101.6)], .72); flex([(s*2.4,-4.6,119.4), (s*2,-6.6,112), (s*3.4,-5.4,102)], .5, 'cuivre' if s < 0 else 'bitume')

# ================ bassin, ceinture, tablier de tôle fendu
with pris(BAS):
    boite('Platine_bassin', (0,1,98.4), (31,18,4.2), 'fonte', .8); boite('Bloc_bassin', (0,1.5,91), (11,15,13), LAM, 1.2); arc('Ceinture', (0,0,98.6), 16.4, 11.6, 0, 360, 28, [(-.6,-1.9), (.25,-1.9), (.45,-1.3), (.45,1.3), (.25,1.9), (-.6,1.9)], 'fer_noir')
    for s in H: plaque('Flasque_hanche', [[(-4.6,3.6), (-5.4,-2.4), (-2.2,-5.2), (2.2,-5.2), (5.4,-2.4), (4.6,3.6)]], 1., base3((s*17.1,1,94), UY, UX), LAM, .15); boulon((s*17.6,-2,96.2), (s,0,0), .36); boulon((s*17.6,4,96.2), (s,0,0), .36)
    boite('Boucle_ceinture', (0,-12.1,98.6), (6,1.,5), LAI, .3); mot('VII', base3((0,-12.62,98.6), UX, -UY), 2.4); art((0,-7.4,92.4), UX, 2.4, 7, 'bronze', 12, False, 3)
    # la burette
    F = repere((15.4,9,90.6), UZ); tour('Burette', [(0,0), (2.9,0), (2.9,3.6), (1.,6.4), (.5,6.8), (.22,11), (0,11)], F, 'cuivre', 12); boite('Porte_burette', (15.4,9,94.6), (3,2,6.6), LAM, .2)
def lame_tablier(s, i, y0, z0, y1, z1, w0, w1, mat):
    """une lame roulée : bord extérieur rabattu vers la cuisse, charnière en haut"""
    n = 6; S_ = []
    for t in np.linspace(0, 1, 4):
        y = y0+(y1-y0)*t; z = z0+(z1-z0)*t; w = w0+(w1-w0)*t; L = [V3((s*(.35+w*u), y+3.6*u**2.6+(.25*math.sin(5*u+i*2+s)), z)) for u in np.linspace(0, 1, n)]; S_.append(L+[p+V3((0,.42,0)) for p in L[::-1]])
    return loft('Lame_tablier', S_, mat, 40.)
for s in H:
    for i, (y0, z0, y1, z1, w0, w1) in enumerate(((-12.3,100.3,-13.8,81.6,14.6,16.2), (-13.4,83.4,-14.4,66.,16.,17.2), (-14.,67.8,-15.6,50.5 if s > 0 else 52.5,17.,18.4))):
        with pris(TAB[s][i]):
            m = 'fer_blanc' if (s, i) == (1, 2) else 'tole'; lame_tablier(s, i, y0, z0, y1, z1, w0, w1, m)
            for u in (.12, .5, .88): x = s*(.35+w0*u); y = y0+3.6*u**2.6+.1; bar('Charnon', (x-1.2,y-.25,z0-.6), (x+1.2,y-.25,z0-.6), .55, LAI if i else 'fer_noir', n=5)
            pr = [V3((s*(.35+w1*u), y1+3.6*u**2.6-.02+(z0-z1)*0, z1+.95)) for u in np.linspace(.05, .97, 9)]; riv(pr, [(s*u*.6,-1,0) for u in np.linspace(.05, .97, 9)], .3, 'acier')
with pris(TAB[-1][0]): p = V3((-8.,-13.5,90.6)); boite('Cale_plaque', p+UY*.3, (5,.8,2.4), 'acier', .1); plaquette(p, (-.12,-1,-.06), [(.55,'D-14',1.6), (-1.,'VANNES',.8)], 6.6, 4., LAM)
with pris(TAB[1][1]): F = base3((9.6,-13.9,74.4), UX, (.18,-1,-.06)); plaque('Rustine', [[(-3.6,-3), (2.6,-3.4), (3.8,1.6), (1,3.2), (-3.2,2.4)]], .3, F, 'cuivre', .06); riv([F@V3((x,y,.15)) for x, y in ((-3,-2.4), (0,-2.6), (2.1,-2.8), (3,1.4), (.8,2.6), (-2.6,1.9))], [(.18,-1,-.06)]*6, .3, 'acier')
with pris(LIV):
    tuyau('Chainette', [(12.4,-7,98.4), (17.6,-7,99), (18.8,-7,98.2), (18.8,-7,95.6)], .18, 'acier', lisse=False, n=4); boite('Livret', (18.8,-7,90.6), (1.5,7,10), 'fer_blanc', .25); boite('Dos_livret', (18.8,-10.3,90.6), (1.9,1.,10.2), 'peinture_rouge', .2); F = base3((19.57,-6.8,91.6), UY, UX); mot('LIVRET', F@T4(0,1.6,0), 1.5); mot('4 200 TH', F@T4(0,-1.2,0), 1.1)

# ================ jambes
for s in H:
    h, k, a, o = H[s], K[s], A[s], O[s]
    with pris(BAS): art(h, UX, 4.6, 12.6, LAM, 12, False)
    with pris(CUI[s]):
        for dx in (-1, 1): joue(h, k, UX, 4.3, 3.7, .9, dx*4.2, 'acier' if dx*s < 0 else LAM, 2 if dx*s > 0 else 1)
        coque('Cuissard', h.lerp(k, .2), h.lerp(k, .84), (s*.8,-.6,0), [(0,6.6), (.12,7), (.7,6.2), (1,5.6)], -62, 72, 8, .3, VERT); riv(*sur_coque(h.lerp(k, .2), h.lerp(k, .84), (s*.8,-.6,0), [(0,6.6), (.12,7), (.7,6.2), (1,5.6)], 1., [(q, t) for q in (.06,.92) for t in (-40,0,40)]), .32)
        art(k, UX, 4., 10.4, LAI, 13)
        PIG_G[s] = pivot(f'pignon_genou_{s}', k+V3((s*6.1,0,3.6)), CUI[s]); Fg = base3(k+V3((s*6.1,0,0)), UZ, UX); G, ph = engrener(Fg, .2, 24, 12, 0.); bar('Arbre_remontage', k+V3((s*5,0,3.6)), k+V3((s*7,0,3.6)), .4, 'acier_poli', n=7)
        with pris(PIG_G[s]): dent('Pignon_genou', .2, 12, 1.2, G@Matrix.Rotation(ph, 4, 'Z'), 'acier', vif=True, trou=.3)
    with pris(TIB[s]):
        dent('Roue_genou', .2, 24, .9, Fg, LAI, trou=.8); bar('Moyeu_roue', k+UX*s*5, k+UX*s*6.9, 1.2, 'acier', n=8)
        for dx in (-1, 1): bar('Tube_jambe', k+V3((dx*2.4,.6,-1)), a+V3((dx*2.4,.4,2)), 1.35, 'acier', n=10)
        for q in (.12, .55, .93): boite('Entretoise', k.lerp(a, q)+V3((0,.5,0)), (8.6,3.4,2.2), 'fonte', .3)
        PJ = [(0,4.8), (.05,5.7), (.3,6.6), (.8,4.5), (1,5.2)]; ja, jb = k.lerp(a, .13), k.lerp(a, .9); jp = lambda q_: ja-UZ*(jb-ja).length*q_          # deux demi-coques, le tube d'huile de cheville court dans la fente
        for c_ in (1, -1): JA = coque('Jambiere', ja, jb, (0,-1,0), PJ, *((21,112) if c_ > 0 else (-112,-21)), 7, .35, VERT, .95); ecailles(JA, [((s*12-c_*x_,-40,z_), UY, r_) for x_, z_, r_ in (((3.,16.4,.6), (3.6,40.8,.7)) if c_ > 0 else ((3.4,18.6,.5), (3.2,30.4,.5), (3.8,42.,.55)))])
        for q in (.09, .86): r0_, r1_ = (np.interp(x_, *zip(*PJ))+.42 for x_ in (q-.04, q+.04)); coque('Bride_jambiere', jp(q-.04), jp(q+.04), (0,-1,0), [(0,r0_), (1,r1_)], -42, 42, 6, .8, LAM, .95); riv(*sur_coque(jp(q-.04), jp(q+.04), (0,-1,0), [(0,r0_), (1,r1_)], .95, [(.5,-32), (.5,32)]), .32, 'acier')
        bar('Tube_cheville', jp(-.03)+V3((0,-2.9,0)), jp(1.)+V3((0,-2.9,0)), .85, 'cuivre', 7); [bloc('Attache_tube', T4(jp(q_)+V3((0,y_,0))), 2.6, l_, 1.3, LAI) for q_, y_, l_ in ((.5,-1.2,4.6), (.97,.6,8.))]
        coque('Genouillere', k+UZ*5.4, k-UZ*6.2, (0,-1,0), [(0,4.3), (.18,6), (.5,6.7), (.82,6.2), (1,5.2)], -58, 58, 8, .4, LAM, .95)
        for dx in (-1, 1): boulon(k+V3((dx*4.6,-4.4,-1.)), (dx*.7,-.8,0), .34)
        riv(*sur_coque(k.lerp(a, .13), k.lerp(a, .9), (0,-1,0), [(0,4.8), (.05,5.7), (.3,6.6), (.8,4.5), (1,5.2)], .95, [(q, t) for q in (.12,.34,.56,.78) for t in (-70,70)]), .32)
    cyl(h+V3((0,8.6,-13)), k+V3((0,5.4,-5)), 4., 1.7, .34, (CUI[s], TIB[s]), huile=(0,1,0)); cyl((s*11,10.4,97), h.lerp(k, .5)+V3((0,3.6,0)), 3.6, 1.6, .25, (BAS, CUI[s]), huile=(s*.4,1,0))
    with pris(CUI[s]): boite('Ferrure', h+V3((0,5.6,-13)), (6.6,7,2.6), 'fonte', .4)
    with pris(BAS): boite('Ferrure_bassin', (s*11,9,98.6), (4,5,3.4), 'fonte', .4)
    with pris(TIB[s]): boite('Manivelle_genou', k+V3((0,3.6,-4.4)), (3,5,2.4), 'acier', .3)
    with pris(PIED[s]):
        art(a, UX, 3.1, 9.4, LAM, 12, False); X, Z = UX, UZ
        loft('Sabot', [anneau((s*12+s*.0,y,1.1+hh/2), X, Z, w, hh, e, 12) for y, w, hh, e in ((13.2,6.4,3.4,2.6), (12.4,8.4,5.2,2.8), (6,9.6,6.6,3), (-3,10.2,6.,3), (-9,11,4.6,3.2), (-12.2,11.2,3.6,3.4))], 'fer_noir'); boite('Semelle', (s*12,.6,.7), (10.4,25,1.4), 'fonte', .3); [bloc('Lame_ressort', base3((s*12,-1.6-1.3*i_,7.2-.75*i_), UX, (0,-.42,.9)), 5.6, 13.-3.4*i_, .6, 'acier' if i_ else 'acier_poli') for i_ in range(3)]; boite('Etrier_lames', (s*12,-1.4,6.6), (7.6,2.4,3.4), LAM, .3, None)
        for y in (-5.5, 0): boulon((s*(12+4.9),y,3.6), (s,0,.1), .36)
        tuyau('Tirant', [a+V3((0,5.6,-2)), a+V3((0,6.4,3)), a+V3((0,5.,9))], .55, 'acier_poli', lisse=False, n=6); boite('Talon', (s*12,8.6,6.2), (4,3.6,4), 'fonte', .5)
    with pris(TIB[s]): boudin(a+V3((0,5.,8)), a+V3((0,3.6,17)), 1.3, .3, 5); boite('Butee_ressort', a+V3((0,1.4,17.6)), (5.2,7,1.6), 'fonte', .3)
    with pris(ORT[s]):
        for c_ in (1, -1):                                # deux onglons d'acier : ils s'écartent sur le pavé, chacun sa semelle
            loft('Onglon', [anneau((s*12+c_*dx,y,.6+hh/2), X, Z, w, hh, e, 8) for y, dx, w, hh, e in ((-10.8,2.75,4.7,4.,3.4), (-14,3.1,5.,4.6,3.), (-18,3.6,4.4,3.6,2.8), (-20.4,3.9,2.8,1.6,2.6))], 'acier' if c_*s > 0 else 'fonte'); bloc('Semelle_onglon', T4(s*12+c_*3.1,-14.9,.6), 4.6, 7.4, 1.2, 'fonte'); bar('Axe_pointe', o+UX*-5.9, o+UX*5.9, .7, 'acier', n=8)

# ================ pèlerine et bras
for s in H:
    p0 = S[s]; e, w = E[s], W[s]
    crete = lissage([(8.4,0,153.2), (14.5,0,150.6), (21,0,146.4), (26.6,0,140), (30.4,0,132), (31.8,0,122.5)], 61); Rc = lambda t: np.interp(t, [0,.25,.5,.75,1], [8.8,10.6,11,9.4,8.2])
    def pele(nom, t0, t1, a0, n, k, creux, mat, bord):
        """lame de pèlerine : arceaux perpendiculaires à la crête, du cou vers le bras. creux : retrait sous la lame du dessus"""
        V = []; ang = np.radians(np.linspace(-a0, a0, n)); T_ = np.linspace(t0, t1, k); G_ = []
        for ec in (0, -.35):
            for i, t in enumerate(T_):
                j = min(int(t*60), 59); p = crete[j].lerp(crete[j+1], t*60-j); d = (crete[min(j+2,60)]-crete[max(j-1,0)]).normalized(); nn = V3((-d.z,0,d.x)); r = Rc(t); f = .25*math.sin(math.pi*(t-t0)/(t1-t0))-creux+(.3 if i == k-1 else 0)
                for q in ang: V.append(V3((p.x-nn.x*r, .4, p.z-nn.z*r))+(nn*math.cos(q)-UY*math.sin(q)*1.03)*(r+ec+f))
                if ec == 0 and i == k-2: G_ = V[-n:]; Gn = [(nn*math.cos(q)-UY*math.sin(q)) for q in ang]
        V = [V3((s*v.x, v.y, v.z)) for v in V]; N_ = n*k; F_ = [[i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j] for i in range(k-1) for j in range(n-1)]; F_ += [[N_+v for v in f[::-1]] for f in F_]; bd = list(range(n))+[i*n+n-1 for i in range(1, k)]+[(k-1)*n+j for j in range(n-2, -1, -1)]+[i*n for i in range(k-2, 0, -1)]; F_ += [[a, N_+a, N_+b, b] for a, b in zip(bd, bd[1:]+bd[:1])]
        solide(nom, V, F_, mat, 40.); tuyau('Jonc', [V[(k-1)*n+j] for j in range(n)], .3, bord, lisse=False, n=4); riv([V3((s*v.x, v.y, v.z)) for v in G_[1:-1]], [(s*v.x, v.y, v.z) for v in Gn[1:-1]], .27)
    with pris(CLAV[s]):
        boite('Console', (s*14,1.,141.6), (18,6,5), 'fonte', .5); pele('Pelerine_haute', 0, .44, 97, 13, 6, 0, VERT, LAI); boudin((s*15,7.4,134), (s*15,6.4,140.5), 1.7, .42, 4); boite('Etrier_epaule', (s*20.6,.5,139), (3,8.4,8), 'fonte', .5)
    EPL[s] = pivot(f'lame_epaule_{s}', p0, CLAV[s])
    with pris(EPL[s]): pele('Pelerine_moyenne', .41, .69, 92, 12, 4, .55, LAM if s > 0 else VERT, 'acier'); boite('Bras_lame', p0+V3((-s*1.4,.4,5.)), (3,3,2.6), 'acier', .2)
    with pris(BRAS[s]):
        pele('Pelerine_basse', .66, 1., 68, 11, 5, 1.05, VERT, LAI)
        tour('Rotule_epaule', [(0,-4.6), (3.4,-4.4), (4.9,-2.6), (4.9,2.6), (3.4,4.4), (0,4.6)], repere(p0, UX), 'bronze', 16); boite('Attache_pelerine', p0+V3((s*4.4,.4,-3.4)), (3,3,3), 'fonte', .4)
        for dx in (-1, 1): joue(p0, e, UX, 4.2, 3.6, .8, dx*4., LAM if dx*s > 0 else 'acier', 2 if dx*s > 0 else 1)
        art(e, UX, 3.7, 9.8, LAI, 13); coque('Brassard', p0.lerp(e, .38), p0.lerp(e, .86), (s*.75,.66,0), [(0,5.6), (.1,6.), (.8,5.4), (1,5.)], -70, 60, 8, .3, VERT)
        PIG_C[s] = pivot(f'pignon_coude_{s}', e+V3((s*5.8,0,4.2)), BRAS[s]); Fe = base3(e+V3((s*5.8,0,0)), UZ, UX); G, ph = engrener(Fe, .2, 30, 12, 0.); bar('Arbre_totalisateur', e+V3((s*4,0,4.2)), e+V3((s*6.7,0,4.2)), .4, 'acier_poli', n=7)
        with pris(PIG_C[s]): dent('Pignon_coude', .2, 12, 1.2, G@Matrix.Rotation(ph, 4, 'Z'), 'acier', vif=True, trou=.3)
        flex([p0+V3((-s*2,4.6,-3)), p0+V3((-s*4.6,5.6,-12)), e+V3((-s*4.9,3.8,7)), e+V3((-s*5.2,.5,-1))], .62)
    def av(t, dx=0., dy=0.): return e.lerp(w, t)+V3((dx, dy, 0))
    with pris(AVB[s]):
        dent('Roue_coude', .2, 30, .8, Fe, LAI, trou=.9); bar('Moyeu_roue', e+UX*s*4.4, e+UX*s*6.5, 1.3, 'acier', n=8)
        for dx in (-1, 1): joue(e, w, UX, 3.4, 2.5, .7, dx*3., 'acier', 1)
        boite('Manivelle_coude', e+V3((0,-3.4,-3.4)), (3,5.4,2.4), 'acier', .3)
        PM = [(0,5.6), (.05,6.3), (.4,6.5), (.86,4.9), (1,5.2)]; MC = []; CT_ = (0, .41, .623, 1) if s > 0 else (0, 1)          # à gauche, la bande de travée (SOC-CULT-HABIT-03) est peinte dans la tôle
        for i, (q0, q1) in enumerate(zip(CT_, CT_[1:])): MC.append(coque('Manchette', av(.2+.73*q0), av(.2+.73*q1), (s*.86,.5,0), [((q-q0)/(q1-q0), rr) for q, rr in sorted({q: np.interp(q, *zip(*PM)) for q in [q0, q1]+[q for q, _ in PM if q0 < q < q1]}.items())], -104, 104, 12, .35, 'peinture_rouge' if i == 1 else VERT, .95))
        ecailles(MC[-1], [(av(q_)+V3((s*30,y_,0)), (-s,0,0), r_) for q_, y_, r_ in ((.92,-2.4,.55), (.74,1.6,.5), (.27,.8,.7), (.8,3.2,.4))[:4 if s < 0 else 2]])
        # moteurs et réducteur du poignet, visibles sur la face interne
        for dy, m in ((-2.2,LAM), (2.,'cuivre')): tour('Moteur_poignet', [(0,0), (1.5,0), (1.8,.4), (1.8,5.4), (1.5,5.8), (.7,5.9), (0,6.4)], repere(av(.34, -s*1.6, dy), (w-e)), m, 10)
        Gp = base3(av(.68, -s*3.9, -1.7), UY, UX*-s); wv = .8; dent('Reducteur_12', .1, 12, .9, Gp, 'acier', wv, vif=True, trou=.2); G, ph = engrener(Gp, .1, 12, 20, rad(40)); dent('Reducteur_20', .1, 20, .5, G@Matrix.Rotation(ph, 4, 'Z'), LAI, -wv*12/20, trou=.4)
        a_, b_ = Gp.translation, G.translation; bloc('Platine_reducteur', base3((a_+b_)/2+V3((s*.85,0,0)), b_-a_, UX), (b_-a_).length+1.6, 1.5, .55, 'fonte')
        for g in (Gp, G): bar('Arbre', g@V3((0,0,-1.3)), g@V3((0,0,.8)), .25, 'acier_poli', n=6)
        for dx in (-1, 1): tour('Chapeau_poignet', [(1.7,-.2), (1.6,.3), (.75,.35), (.65,.8), (0,.85)], repere(w+UX*dx*3.35, UX*dx), LAI if dx*s > 0 else 'fer_noir', 9)
        tour('Bague_poignet', [(2.6,-1.4), (3.1,-1.1), (3.1,.5), (2.5,.9), (0,.9)], repere(w-(w-e).normalized()*.6, w-e), LAI, 14)
        if s > 0: n = V3((s,-.22,0)).normalized(); mot('3', base3(av(.578)+n*6.17, UZ.cross(n), n), 2.5, 'peinture_creme')
        else: coque('Rustine_manchette', av(.44), av(.64), (s*.86,.5,0), [(0,6.88), (.35,6.82), (1,6.16)], -85.1, -28.4, 4, .5, 'fer_blanc', .95); riv(*sur_coque(av(.44), av(.64), (s*.86,.5,0), [(0,6.88), (.35,6.82), (1,6.16)], .95, [(q, t) for q in (.14,.86) for t in (-80,-57,-33)]), .3, 'acier')
        riv(*sur_coque(av(.2), av(.93), (s*.86,.5,0), [(0,5.6), (.05,6.3), (.4,6.5), (.86,4.9), (1,5.2)], .95, [(q, t) for q in (.1,.86) for t in (-90,-54,-18,18,54,90)]), .3)
    cyl(p0+V3((0,-3.4,-6.5)), e+V3((0,-4.6,-3.6)), 3.8, 1.6, .3, (BRAS[s], AVB[s]), huile=(s*.4,-1,0))
    with pris(BRAS[s]): boite('Ferrure_biceps', p0+V3((0,-2,-6.5)), (6.8,4.4,2.4), 'fonte', .4)
    # main : étrier, capot dorsal, quatre doigts à réas, pouce opposé
    m = w+V3((0,-.5,0)); pm = V3((-s,0,0))
    with pris(MAIN[s]):
        tour('Flasque_main', [(0,-.8), (2.2,-.8), (2.4,.6), (0,.8)], repere(w-UZ*.6, -UZ), 'acier', 12); loft('Paume', [anneau(m+V3((0,0,-z)), UX, UY, a_, b_, 3.4, 10) for z, a_, b_ in ((1.2,2.8,4.6), (3,3.2,7.8), (7.4,3,9), (8.6,2.4,8.8))], 'fonte')
        coque('Capot_dorsal', m+V3((s*-1.6,0,-1.8)), m+V3((s*-1.6,0,-8.3)), (s,0,0), [(0,3.6), (.25,3.9), (1,3.7)], -78, 78, 7, .28, VERT if s < 0 else LAM, 1.25); boulon(m+V3((s*2.3,0,-4.4)), (s,0,0), .3)
        for j in range(4): y = -3.45+2.3*j; bar('Cable', m+V3((s*1.9,y*.45,-1.2)), m+V3((s*1.5,y,-8.6)), .13, 'acier_poli', n=4)
        bar('Arbre_jointures', m+V3((0,-4.9,-9.1)), m+V3((0,4.9,-9.1)), .62, 'acier', n=7)
    for j in range(4):
        y = -3.45+2.3*j; c0 = m+V3((0,y,-9.1)); l1 = (3.7,4.1,4.,3.4)[j]; l2 = (3.7,4.2,4.,3.3)[j]; c1 = c0-UZ*l1; D0 = pivot(f'doigt_{s}_{j}', c0, MAIN[s]); D1 = pivot(f'phalange_{s}_{j}', c1, D0); DOI[s].append((D0, D1))
        with pris(D0): tour('Rea', [(1.35,-.75), (1.35,-.3), (1.1,0), (1.35,.3), (1.35,.75)], repere(c0, UY), LAI, 8); loft('Phalange', [anneau(c0-UZ*z, UX, UY, a_, b_, 3.2, 8) for z, a_, b_ in ((.9,1.7,1.7), (l1*.55,1.5,1.8), (l1-.3,1.3,1.5))], 'acier')
        with pris(D1): tour('Galet', [(0,-.92), (.95,-.92), (.95,.92), (0,.92)], repere(c1, UY), 'bronze', 8); loft('Phalange_bout', [anneau(c1-UZ*z+V3((-s*b,0,0)), UX, UY, a_, b_, 2.8, 8) for z, a_, b_, b in ((.7,1.5,1.7,0), (l2*.6,1.5,1.75,.05), (l2*.9,1.2,1.5,.2), (l2,.6,.9,.3))], LAM)
    c0 = m+V3((-s*.8,-4.4,-3.2)); dp = V3((-s*.45,-.62,-.72)).normalized(); c1 = c0+dp*3.9; PC = pivot(f'pouce_{s}', c0, MAIN[s]); PD = pivot(f'pouce_bout_{s}', c1, PC); PCE[s] = (PC, PD); ap = dp.cross(UX).normalized(); bp = dp.cross(ap)
    with pris(PC): tour('Rea', [(0,-1), (1.4,-1), (1.4,1), (0,1)], repere(c0, bp), LAI, 9); loft('Pouce', [anneau(c0+dp*z, ap, bp, a_, b_, 3, 8) for z, a_, b_ in ((.6,2.1,2.1), (2,2.,2.), (3.7,1.5,1.7))], 'acier')
    with pris(PD): tour('Galet', [(0,-.95), (1.,-.95), (1.,.95), (0,.95)], repere(c1, bp), 'bronze', 8); loft('Pouce_bout', [anneau(c1+dp*z, ap, bp, a_, b_, 2.8, 8) for z, a_, b_ in ((.7,1.6,1.8), (2.,1.6,1.9), (2.9,1.2,1.5), (3.4,.6,.8))], LAM)

# ================ tête
SH = np.array([(158,7.4,8.4,-10.6), (161,8.3,9.4,-10.8), (166,8.9,9.8,-10.8), (172,8.8,9.7,-10.6), (177,8.2,9.2,-10.4)]); sth = lambda z: [np.interp(z, SH[:,0], SH[:,k]) for k in (1,2,3)]
def ftete(u, v): z = 160+16*v; ax, ay, yc = sth(z); a = 2*np.pi*u; g = lambda q: np.sign(q)*np.abs(q)**(2/2.5); return np.stack([ax*g(np.sin(a)), yc-ay*g(np.cos(a)), z], 1)
HUB = V3((-8.9,-9.6,166.4))
with pris(TETE):
    Q = surface(ftete, 118, 58); P, N, T = Q; x, y, z = P.T; oe = np.where(y < -12, np.hypot(x-OEIL_P.x, z-OEIL_P.z)-4.2, 9); hu = np.where(x < -4, np.hypot(y-HUB.y, z-HUB.z)-4.7, 9); haut = 175.8-z; bas = z-160.8
    # quatre plaques : front et orbites, tempe droite, joue et tempe gauches, nuque
    f1 = np.minimum.reduce([bas, haut, oe, -13.6-y, 7.4-x, x+8.2]); tol('Masque', Q, np.minimum.reduce([bas, haut, oe, -14.6-y]), LAI, base=.12, riv_=(.6,2.7,.2), graine=2, bosse=.06, rm='acier', allege=.38)
    tol('Tempe_droite', Q, np.minimum.reduce([bas, haut, hu, y+15.2, -1-x, -2.6-y]), LAM, base=-.05, graine=5, bosse=.06, allege=.33); tol('Tempe_gauche', Q, np.minimum.reduce([bas, haut, y+15.2, x-1, -2.6-y]), LAI, base=-.05, riv_=(.6,2.7,.2), graine=7, bosse=.1, rm='acier', allege=.33); tol('Nuque', Q, np.minimum.reduce([bas, haut, y+3.2]), LAM, base=.1, riv_=(.7,2.7,.22), graine=9, rm='acier', allege=.3)
    boite('Bloc_regulateur', (.8,-10.4,168), (13,14.6,14), 'fer_noir', .8); loft('Plancher_tete', [anneau((0,-9.6,z0), UX, UY, a_, b_, 2.4, 16) for z0, a_, b_ in ((157.6,11,12), (159.6,14.4,16.4), (161.4,15.4,17.4))], 'fer_noir')
    # bouche : sommier à seize anches derrière le clapet
    arc('Sommier', (0,-10.7,160.3), 7.7, 8.7, -78, 78, 16, [(-1.6,-1.3), (0,-1.3), (0,1), (-1.6,1)], 'fer_noir')
    for a in np.linspace(-66, 66, 16): r = rad(a); bloc('Anche', base3((7.75*math.sin(r), -10.7-8.75*math.cos(r), 160.1), (math.cos(r), math.sin(r), 0), UZ), .55, .4, 1.7, LAI)
    arc('Levre', (0,-10.8,161.1), 8.5, 9.6, -84, 84, 20, [(-.8,-.45), (.35,-.45), (.6,0), (.35,.45), (-.8,.45)], LAM)
    # œil payé : bride et dix vis
    F = repere(OEIL_P+UY*.8, -UY); tour('Bride_oeil', [(5.0,-1.), (5.0,.5), (4.6,.8), (4.1,.8), (4.1,-1)], F, LAM, 22)
    for k in range(10): q = F@V3((4.62*math.cos(k*.6283+.2), 4.62*math.sin(k*.6283+.2), .72)); tour('Vis', [(.26,-.1), (.24,.16), (0,.2)], repere(q, -UY), 'acier', 5)
    # orbite bouchée : la compagnie vend le second œil à part
    p, n = sur(5., 166.2, sth, 2.5, .25); F = base3(p, UZ.cross(n), n); Fp = F@Matrix.Rotation(rad(-7), 4, 'Z'); plaque('Tole_orbite', [[(-3.1,-2.5), (3.,-2.7), (3.1,1.7), (2.2,2.6), (-3.,2.5)]], .4, Fp, 'fer_blanc', .08); riv([Fp@V3((x_,y_,.2)) for x_, y_ in ((-2.5,-1.95), (2.45,-2.1), (2.5,1.4), (-2.45,1.95))], [n]*4, .34, 'fer_noir'); mot('ŒIL', Fp@T4(0,.55,.22), 1.75); mot('EN SUS', Fp@T4(0,-1.15,.22), 1.05)
    for i, z0 in enumerate((162.9,163.8)): p, n = sur(4.6, z0, sth, 2.5, .3); boite('Persienne', (0,0,0), (4.2,.45,.5), LAM, .1, base3(p, UZ.cross(n), n))
    # hublot temporal : balancier et rouage (K-C05)
    F = repere(HUB+UX*.6, -UX); tour('Anneau_hublot', [(5.4,-.9), (5.4,.5), (5,.8), (4.5,.8), (4.3,.4), (4.3,-1.2)], F, LAI, 24); tour('Fond_hublot', [(4.4,0), (0,0)], F@T4(0,0,-1.1), 'fonte', 16); tour('Verre_hublot', [(4.4,0), (2.4,.22), (0,.3)], F@T4(0,0,.35), 'verre', 16)
    for k in range(8): q = F@V3((4.95*math.cos(k*.785), 4.95*math.sin(k*.785), .68)); tour('Vis', [(.26,-.1), (.24,.14), (0,.18)], repere(q, -UX), 'acier', 5)
    B = F@T4(.5,.7,-.35); bar('Axe_balancier', B@V3((0,0,-1)), B@V3((0,0,.5)), .22, 'acier_poli', 6); bal = tour('Balancier', [(2.5,-.14), (2.8,-.14), (2.8,.14), (2.5,.14), (2.5,-.14)], B, LAI, 18); ax = oscillant(bal, 1.9, 2.5)
    with pris(ax): [bar('Rayon', B@V3((2.6*math.cos(a), 2.6*math.sin(a), 0)), B@V3((-2.6*math.cos(a), -2.6*math.sin(a), 0)), .14, LAI, n=4) for a in (.3,)]; riv([B@V3((2.95*math.cos(a), 2.95*math.sin(a), 0)) for a in np.arange(8)*.785], [B.to_3x3()@V3((math.cos(a), math.sin(a), 0)) for a in np.arange(8)*.785], .16, 'acier')
    tuyau('Spiral', [B@V3((r*math.cos(a), r*math.sin(a), .1)) for a, r in zip(np.linspace(0, 15, 34), np.linspace(.3, 1.7, 34))], .05, 'acier', lisse=False, n=3); C1 = F@T4(-2.,-1.6,-.75); dent('Rouage_20', .1, 20, .25, C1, LAM, .1, trou=.6); C2, ph = engrener(C1, .1, 20, 14, rad(75)); dent('Rouage_14', .1, 14, .3, C2@Matrix.Rotation(ph, 4, 'Z'), 'acier', -.1*20/14, vif=True, trou=.15); bar('Coq', B@V3((0,-3.6,.32)), B@V3((0,.6,.32)), .3, LAM, n=5)
    for g in (C1, C2): bar('Pivot', g@V3((0,0,-.5)), g@V3((0,0,.25)), .16, 'acier_poli', n=5)
    # tourillons de mâchoire
    for s in H: art(MACH.matrix_world.translation+V3((s*8.4,0,0)), UX, 1.5, 1.6, 'bronze', 10, False, 0)
with pris(OEIL):
    F = repere(OEIL_P, -UY); tour('Barillet', [(4.05,-2.4), (4.05,.4), (3.7,.6), (3.7,2.2), (4.15,2.4), (4.15,3.7), (3.85,4), (3.05,4), (3.05,3.2), (3.9,3.), (3.9,1.4)], F, LAI, 24); tour('Chambre', [(3.9,0), (0,0)], F@T4(0,0,1.3), 'trou', 14); tour('Lampe_annulaire', [(1.4,1.25), (1.9,2.), (2.9,2.), (3.3,1.25)], F, 'lueur', 18); tour('Doublet', [(1.45,1.2), (1.45,2.1), (1.,2.45), (0,2.6)], F, 'verre_ambre', 12); tour('Pupille', [(.95,2.4), (0,2.75)], F, 'trou', 10)
    tour('Couronne_iris', [(3.4,2.62), (3.4,2.74), (4.,2.74)], F, 'acier', 14)
    for i in range(9): a = i*2*math.pi/9; bar('Goujon', F@V3((3.52*math.cos(a), 3.52*math.sin(a), 2.6)), F@V3((3.52*math.cos(a), 3.52*math.sin(a), 3.12)), .16, 'acier_poli', 4)
    for k in range(24): a = k*math.pi/12; q = F@V3((4.15*math.cos(a), 4.15*math.sin(a), 3.05)); bloc('Moletage', base3(q, F.to_3x3()@V3((math.cos(a), math.sin(a), 0)), -UY), .3, .3, 1.1, LAI) if k % 2 else None
    for i in range(9):
        a = i*2*math.pi/9; L_ = pivot(f'lame_iris_{i}', F@V3((3.45*math.cos(a), 3.45*math.sin(a), 2.72)), OEIL, -UY, UX); IRIS.append(L_); C = [(3.7*math.cos(a+t), 3.7*math.sin(a+t)) for t in np.linspace(-.12, 1.15, 5)]+[(r*math.cos(a+t), r*math.sin(a+t)) for t, r in ((1.2,2.6), (.95,2.0), (.6,1.85), (.25,2.1), (-.08,2.9))]
        with pris(L_): o = plaque('Lame_iris', [C], .03, F@T4(0,0,2.7+.034*i), 'acier' if i == 4 else LAM, .005); o.data.bevel_depth = 0; o.data.extrude = .015
with pris(PAUP):
    c = OEIL_P+V3((0,-2,0)); V = []; na, ne = 11, 5; r0 = 4.95
    for r in (r0, r0-.28): V += [c+V3((r*math.sin(a)*math.cos(e_*.0+0), -r*math.cos(a)*math.cos(e_), r*math.cos(a)*math.sin(e_))) for e_ in np.radians(np.linspace(32, 112, ne)) for a in np.radians(np.linspace(-76, 76, na))]
    n = na; N_ = ne*na; F_ = [[i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j] for i in range(ne-1) for j in range(n-1)]; F_ += [[N_+v for v in f[::-1]] for f in F_]; bd = list(range(n))+[i*n+n-1 for i in range(1, ne)]+[(ne-1)*n+j for j in range(n-2, -1, -1)]+[i*n for i in range(ne-2, 0, -1)]; F_ += [[a, N_+a, N_+b, b] for a, b in zip(bd, bd[1:]+bd[:1])]; solide('Paupiere', V, F_, VERT, 60.)
    for s in H: bar('Axe_paupiere', c+UX*s*3.6, c+UX*s*5.3, .5, 'acier', n=7)
with pris(MACH):
    arc('Machoire', (0,-10.8,156.4), 8.3, 9.4, -96, 96, 24, [(-2.4,-2.6), (-.9,-2.8), (.25,-1.7), (.75,.4), (.55,3.), (-.2,3.4), (-.5,3.), (-.6,-1.2), (-2.2,-1.8)], LAI); arc('Mentonniere', (0,-10.6,155), 8.6, 9.7, -34, 34, 8, [(-.3,-1.5), (.4,-1.1), (.75,.6), (.3,1.2), (-.3,1.2)], 'acier'); arc('Cordon', (0,-10.8,159.7), 8.0, 9.1, -92, 92, 18, [(-.35,-.3), (.35,-.3), (.35,.3), (-.35,.3)], 'bitume')
    for s in H: joue((s*8.9,-9.5,161.5), (s*8.7,-10.6,156.4), UX, 1.5, 1.9, .5, 0, LAM, 0); boulon((s*3.2,-20.6,155.2), (s*.35,-1,-.1), .26); boulon((s*9.2,-10.4,156.6), (s,0,0), .3)
    for a in np.radians((-52,-44,44,52)): r = 8.98; bloc('Fente_bouche', base3((r*math.sin(a), -10.8-(r+1.1)*math.cos(a), 157.6), (math.cos(a), math.sin(a), 0), UZ), .45, .3, 2.6, 'trou')
with pris(OREI):
    tour('Embase_cor', [(3.4,-.5), (3.4,.6), (2.2,1), (1.4,1.1)], repere((8.5,-9,167), UX), LAM, 14); [boulon((9.1,-9+2.8*math.cos(a), 167+2.8*math.sin(a)), UX, .22) for a in (.8,2.35,3.93,5.5)]
    pts = [(9,-9,167), (11.6,-8.6,166.6), (13.6,-7.,164.2), (13.2,-4.2,162.6), (12.8,-1.6,165.2), (14.4,-1.8,169.6), (17.,-4.4,172.)]; tuyau('Cor', lissage(pts, 15 if JEU else 80), 1., 'cuivre', lisse=False, rayons=np.interp(np.linspace(0, 1, 15 if JEU else 80), np.linspace(0, 1, 7), [.85,.9,1.,1.1,1.25,1.45,1.8]), n=9 if JEU else 40); d = V3((.44,-.84,.2)).normalized(); F = repere(V3((16.9,-3.9,172.)), d)
    tour('Pavillon', [(1.8,0), (2.1,3.), (3.1,6.), (5.2,8.7), (8.5,10.4), (9.,10.3), (8.8,9.9), (5.3,8.2), (3.,5.6), (1.6,2.6), (0,2.4)], F, LAI, 34, lambda a, k: np.where((k > 3) & (k < 8), -.55*np.exp(-((a-3.9)/.35)**2), 0)); [tour('Collier_cor', [(1.75,-.3), (2.1,-.3), (2.1,.3), (1.75,.3)], F@T4(0,0,z), LAM, 10) for z in (.6,)]; boite('Patte_cor', (11.4,-4.6,163.2), (5.6,1.2,1.6), LAM, .2)
# casquette de tôle : bandeau, calotte affaissée, visière, plaque de matricule, cinq tulipes
Mc = T4(0,-10.4,174.4)@Matrix.Rotation(rad(5), 4, 'X')@Matrix.Rotation(rad(-3.5), 4, 'Y')
with pris(TETE):
    c3 = Mc.to_3x3(); X, Y = c3@UX, c3@UY; S_ = [anneau(Mc@V3((dx,dy,z0)), X, Y, a_, b_, 2.15, 32) for dx, dy, z0, a_, b_ in ((0,0,-.7,19.1,20.9), (0,0,1.6,19.2,21), (.3,-.5,2.,20.8,22.6), (.5,-.9,3.4,23,24.8), (.5,-.7,4.8,22.6,24.4), (.3,.2,6.,19,20.6), (0,.6,6.6,10,11))]
    for r in S_[2:5]:                                 # un choc a enfoncé le bord arrière gauche
        for i, p in enumerate(r): g = math.exp(-((p-V3((8.4,-1.5,p.z))).length/3.6)**2); r[i] = p-V3((.5,.8,.55))*1.7*g
    CS = loft('Casquette', S_, VERT, 55.); ecailles(CS, [(Mc@V3((40*math.sin(a), -40*math.cos(a), z_)), c3@V3((-math.sin(a), math.cos(a), 0)), r_) for a, z_, r_ in ((-.5,4.1,.6), (-.36,3.5,.4), (.62,4.2,.7), (1.15,3.9,.5), (-1.3,4.1,.65), (2.2,4.,.8), (3.3,3.8,.6))]+[(Mc@V3((x_,y_,30)), c3@V3((0,0,-1)), r_) for x_, y_, r_ in ((-6.2,-4.,.6), (3.4,-7.4,.5), (8.,3.,.7))]); loft('Galon', [anneau(Mc@V3((0,0,z0)), X, Y, w_, w_+1.8, 2.15, 26) for z0, w_ in ((-1.7,19.2), (-1.6,19.6), (-.75,19.7), (-.6,19.4))], LAM)
    n = 17; V = []; A_ = np.radians(np.linspace(-66, 66, n))
    for e0 in (0, -.3):
        for t in (0, .35, .7, 1.): V += [Mc@V3(((9.3+5.9*t*math.cos(a)**.5)*math.sin(a), -(10.2+6.6*t*max(math.cos(a), .05)**.5)*math.cos(a), -1.1-2.1*t**1.6-1.1*(1-math.cos(a))*t+e0)) for a in A_]
    N_ = 4*n; F_ = [[i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j] for i in range(3) for j in range(n-1)]; F_ += [[N_+v for v in f[::-1]] for f in F_]; bd = list(range(n))+[i*n+n-1 for i in range(1, 4)]+[3*n+j for j in range(n-2, -1, -1)]+[i*n for i in range(2, 0, -1)]; F_ += [[a, N_+a, N_+b, b] for a, b in zip(bd, bd[1:]+bd[:1])]; solide('Visiere', V, F_, 'fer_noir', 50.); tuyau('Jonc_visiere', [V[3*n+j] for j in range(n)], .28, LAM, lisse=False, n=5)
    p = Mc@V3((0,-11.1,.7)); n_ = c3@V3((0,-1,.12)); F = base3(p, c3@UX, n_); plaque('Plaque_matricule', [rectangle(10.4,3.6)], .3, F, LAI, .08); mot('VII-6283', F@T4(0,.35,.17), 1.75); mot('PROPRIÉTÉ DE LA FONDERIE', F@T4(0,-1.15,.17), .5); riv([F@V3((sx*4.75,sy*1.35,.15)) for sx in (-1,1) for sy in (-1,1)], [n_]*4, .16, 'acier')
    TUL = []
    for k, a in enumerate(np.radians((-100,-50,0,50,100))): hh = (3.2,4.,4.8,4.,3.2)[k]; q = Mc@V3((6.2*math.sin(a), 1.2+6.*math.cos(a), 4.6)); tour('Tulipe', [(1.3,0), (1.3,1.2), (.72,1.6), (.72,hh-1.2), (1.15,hh), (.85,hh), (.5,hh-1.4), (0,hh-1.4)], repere(q, UZ), LAI if k != 3 else 'fer_noir', 6); TUL.append(q+UZ*hh)
    [fente(Mc@V3((9.75*math.sin(a), -10.65*math.cos(a), .4)), c3@V3((math.sin(a), -math.cos(a), 0)), .26, 'acier') for a in np.radians((-62,62,-120,120))]

# ================ clé de service : fourche à volant, manche moleté, œil d'accrochage
LC = 56.
with pris(CLE):
    c = KC; Fk = base3(c, (-KD).cross(KN), KN); g = [(4.9*math.cos(a), 4.9*math.sin(a)) for a in np.radians(np.linspace(158, -78, 11))]+[(1.5,-7.4), (-1.5,-7.4), (-2.1,-4.6)]+[(2.5*math.cos(a), 2.5*math.sin(a)) for a in np.radians(np.linspace(-95, 146, 9))]; plaque('Fourche_cle', [g[::-1]], 2., Fk, 'acier', .15); boite('Ergot', (-3.6,3.1,0), (2.4,1.5,2.4), 'acier', .2, Fk)
    bar('Manche_cle', c+KD*5, c+KD*LC, 1.0, 'acier', n=10); tour('Bague_cle', [(.9,0), (1.45,.2), (1.45,2.2), (.9,2.4)], repere(c+KD*8.4, KD), LAI, 10); tour('Bande_cle', [(.9,0), (1.12,.05), (1.12,9), (.9,9.05)], repere(c+KD*24, KD), 'peinture_rouge', 10)
    for z in np.arange(39, 54, 2.8): tour('Molette', [(.9,-.5), (1.25,-.2), (1.25,.2), (.9,.5)], repere(c+KD*z, KD), 'acier_poli', 8)
    tour('Pommeau', [(1.,-1), (1.5,-.6), (1.5,.8), (.7,1.4), (0,1.4)], repere(c+KD*LC, KD), LAI, 10)

# ================ lumière, vapeur, ancres
lampe(OEIL_P+V3((0,-4.6,0)), 9., (1.,.56,.2), 2.6, d=(0,-1,-.12), angle=80, parent=OEIL, groupe='rue')
for k in (0, 2, 4): vapeur(TUL[k], (0,.1,1), .22, .05, .5, rythme=.4+.17*k, parent=TETE)
vapeur(F_top := CH+V3((0,-1.6,1)), (0,.1,1), .8, .09, 1.6, 'vapeur', 1.7, CAGE); vapeur((-6.9,25.9,172), (0,.1,1), .15, .04, 1., rythme=.3, parent=CAGE); vapeur((11.8,31.4,163.2), (.7,.6,-.2), .12, .04, .4, rythme=.5, parent=CAGE); vapeur((-11,8.6,84), (0,0,-1), .1, .012, .2, 'goutte', .25, BAS)
ancre('regard', OEIL_P+V3((0,-4,0)), (0,-1,0), parent=OEIL); ancre('prise_vapeur', PV+dv*3.6, dv, parent=CAGE); ancre('prise_courant', BA+UZ*22, UZ, parent=CAGE); ancre('assise', (0,8,86), (0,-1,0), parent=BAS); ancre('interaction', (0,-14,140), (0,-1,0), parent=CAGE, action='parler'); ancre('accroche', (18.6,-7,97), (1,0,0), parent=BAS, usage='livret')
MA = {s: W[s]+V3((-s*2.9,-.5,-9.2)) for s in H}
for s in H: ancre('main', MA[s], (-s,0,0), parent=MAIN[s], cote='gauche' if s > 0 else 'droite')

# ================ animation : cinématique directe calculée ici, sans mise à jour de scène
RL = {p: Matrix([list(r) for r in p['repos']]) for p in bpy.data.objects if 'repos' in p and 'libre' not in p}
def rm(p): return I4 if p is None else rm(p.parent)@RL[p]
RM = {p: rm(p) for p in RL}
def mw(p): return I4 if p is None else mw(p.parent)@p.matrix_basis
def fixer(p, Wm): p.matrix_basis = mw(p.parent).inverted()@Wm
def cadre_(p, P0, d0, x0, P1, d1, x1): fixer(p, base3(P1, d1, x1)@base3(P0, d0, x0).inverted()@RM[p])
def ici(p, q): return mw(p)@RM[p].inverted()@V3(q)
def rot(p, x=0., y=0., z=0., d=(0,0,0)): p.matrix_basis = T4(*d)@RL[p]@Matrix.Rotation(rad(z), 4, 'Z')@Matrix.Rotation(rad(y), 4, 'Y')@Matrix.Rotation(rad(x), 4, 'X')
def angle_x(p):
    v = (RL[p].inverted()@p.matrix_basis).to_3x3()@UZ; return math.degrees(math.atan2(-v.y, v.z))
def corps(b=(0,0,0), br=(0,0,0), dos=0., pen=0., tor=0., cou=0., t=(0,0,0), m=0., oeil=(0,0,0), iris=.5, pau=.25, ore=0., ep=(0,0), chap=0.):
    """b, br : bassin ; dos : flexion des quatre axes couplés ; pen, tor : penché et torsion ; t : tête (piquer, pencher, tourner) ; iris 0 fermé à 1 ouvert ; pau 0 levée à 1 close ; ep : levée des épaules"""
    rot(BAS, *br, d=b); rot(TOUR, z=tor); [rot(v, x=dos/4, y=pen/4) for v in V_]; rot(COU, x=cou); rot(TETE, *t); rot(MACH, x=m); rot(OEIL, x=oeil[0], z=oeil[1], d=(0,-oeil[2],0)); rot(PAUP, x=-8+62*pau); rot(OREI, z=ore, y=-ore*.4); rot(CLAP, x=-chap)
    for L_ in IRIS: rot(L_, z=-34*(iris-.45))
    for s in H: rot(CLAV[s], y=-s*ep[0 if s > 0 else 1])
    pignon_tourelle()
def pignon_tourelle(): v = (RL[TOUR].inverted()@TOUR.matrix_basis).to_3x3()@UX; rot(PIG_T, z=-math.degrees(math.atan2(v.y, v.x))*60/12)
def doigts(s, f, p=None, ecart=0.):
    f = f if hasattr(f, '__len__') else [f]*4; p = np.mean(f) if p is None else p
    for (a, b), c in zip(DOI[s], f): rot(a, y=s*(6+78*c)); rot(b, y=s*(10+84*c))
    rot(PCE[s][0], y=s*(20*p-8), z=s*(-26*p+10*ecart)); rot(PCE[s][1], y=s*(8+38*p))
def bras_fk(s, lev=0., abd=0., tw=0., cd=0., pg=(0,0,0)):
    """lev : vers l'avant, abd : vers l'extérieur, cd : flexion du coude, en degrés"""
    rot(BRAS[s], x=-lev, y=-s*abd, z=s*tw); rot(AVB[s], x=-cd); rot(MAIN[s], pg[0], s*pg[1], s*pg[2]); pignons(s)
def pignons(s):
    rot(PIG_C[s], x=-angle_x(AVB[s])*30/12); v = (RL[BRAS[s]].inverted()@BRAS[s].matrix_basis).to_3x3()@(E[s]-S[s]); rot(EPL[s], x=-.5*math.degrees(math.atan2(-v.y, max(-v.z, .01) if v.z < 8 else -v.z)))
def bras_ik(s, G1, b, f=None, pli=None, souple=1.):
    """amène le creux de la main en G1, prise le long de b ; doigts dans le prolongement de l'avant-bras ou selon f"""
    G1 = V3(G1); b = V3(b).normalized(); P1 = ici(CLAV[s], S[s]); pli = V3(pli or (s*.55,.5,-.7)); l1, l2 = (E[s]-S[s]).length, (W[s]-E[s]).length; W1 = G1-(G1-P1).normalized()*8
    for _ in range(5):
        E1 = cinematique2(P1, W1, l1, l2, pli); ff = V3(f) if f is not None else W1-E1; ff = (ff-b*ff.dot(b)).normalized(); Mm = base3(G1, ff, b)@base3(MA[s], -UZ, UY).inverted(); W1 = Mm@W[s]
    E1 = cinematique2(P1, W1, l1, l2, pli); d1 = E1-P1; d2 = W1-E1; x1 = -d1.cross(d2); cadre_(BRAS[s], S[s], E[s]-S[s], UX, P1, d1, x1); cadre_(AVB[s], E[s], W[s]-E[s], UX, E1, d2, x1); fixer(MAIN[s], T4(*(E1+d2.normalized()*l2-W1))@Mm@RM[MAIN[s]]); pignons(s)
def jambe(s, dy=0., dz=0., phi=0., ort=0., dx=0.):
    """pied décalé de (dx, dy, dz) puis roulé de phi autour de la pointe (phi > 0) ou du talon (phi < 0)"""
    c = O[s]*1. if phi > 0 else V3((A[s].x, 13.1, 0)); c = V3((c.x, c.y, 0 if phi <= 0 else c.z)); Rp = T4(dx, dy, dz)@T4(*c)@Matrix.Rotation(rad(phi), 4, 'X')@T4(*-c); A1 = Rp@A[s]; H1 = ici(BAS, H[s]); K1 = cinematique2(H1, A1, (K[s]-H[s]).length, (A[s]-K[s]).length, (s*.06+dx*.01,-1,0)); L = (A1-H1).length
    cadre_(CUI[s], H[s], K[s]-H[s], UX, H1, K1-H1, UX); cadre_(TIB[s], K[s], A[s]-K[s], UX, K1, A1-K1, UX); fixer(PIED[s], Rp@RM[PIED[s]]); rot(ORT[s], x=-ort); rot(PIG_G[s], x=-angle_x(TIB[s])*24/12)
    av_ = math.degrees(math.atan2(-(K1.y-H1.y), H1.z-K1.z))-5.4; return av_
def tablier(s, av_, lag=0.): a = max(av_+1, 0)*1.02+lag; rot(TAB[s][0], x=-a-1.5*lisse01(4, 12, a)); rot(TAB[s][1], x=a*.16-lag*.4); rot(TAB[s][2], x=a*.14-lag*.8)
def ranger_cle(x=0., y=0.): rot(CLE, x*.12, y*.12)                                  # jeu dans les pinces
def debout(lag=(0,0), ecart=0.):
    for s in H: tablier(s, jambe(s, dx=s*ecart), lag[0 if s > 0 else 1])
    ranger_cle(); rot(LIV)
imp = lambda t, c, w: math.exp(-(((t-c+.5) % 1-.5)/w)**2)                       # impulsion douce, périodique
def paliers(t, P):
    """suite de poses (instant, valeur) reliées en douceur ; la première et la dernière se rejoignent"""
    for (a, u), (b, v) in zip(P, P[1:]):
        if a <= t <= b: k = lisse_((t-a)/max(b-a, 1e-6)); return u+(v-u)*k if not hasattr(u, '__len__') else tuple(p+(q-p)*k for p, q in zip(u, v))
    return P[-1][1]

def repos(t):
    ap = paliers(t, [(0,0), (.12,0), (.3,1), (.62,1), (.8,0), (1,0)]); re = paliers(t, [(0,-6), (.08,-6), (.14,20), (.36,22), (.42,-16), (.66,-14), (.72,-6), (1,-6)]); sou = .5+.5*onde(t, 2, -.25); pu = imp(t, .88, .03)
    corps(b=(1.3-2.6*ap,0,-1.4-.35*sou-.3*pu), br=(0,1.6-3.2*ap,0), dos=7+1.6*sou-3*pu, pen=-1.4+2.8*ap, tor=re*.1, cou=5, t=(4-3*imp(t, .5, .08)-2*sou,2.5*onde(t, 1, .1),re*.9), m=.8*imp(t, .9, .03), oeil=(0,re*.25,.25*imp(t, .25, .05)), iris=.5+.28*imp(t, .22, .07)-.2*imp(t, .55, .1), pau=.3+.7*imp(t, .4, .012)+.7*imp(t, .9, .012), ore=7*imp(t, .47, .04)-5*imp(t, .1, .03), ep=(-1.5*sou+2.5*pu,-1.2-1.4*sou+2.5*pu), chap=62*pu)
    debout(); bras_fk(1, 5+1.5*onde(t, 1, .3), 5, 0, 12+3*sou, (0,4,0)); bras_fk(-1, 1-1.5*onde(t, 1, .2), 7, 0, 20+2*sou, (4,2,0)); doigts(1, [.28+.2*imp(t, .5+.035*j, .02)+.2*imp(t, .62+.035*j, .02) for j in range(4)], .2); doigts(-1, .36+.08*onde(t, 1, .4)); ranger_cle(0); rot(LIV, x=2*onde(t, 1, .6))
cycle('repos', 5.5, repos)

FOUL, APP = 54., .62
def pied_marche(u):
    """(dy, dz, phi, orteil) : attaque du talon, à plat, poussée sur la pointe, passage"""
    u %= 1.; d0 = (-FOUL*.5, 0., -13., 0.); d1 = (FOUL*.5, 0., 27., 27.)
    if u < APP: q = u/APP; return (FOUL*(q-.5), 0., -13*(1-lisse01(0, .16, q))+27*lisse01(.62, 1, q)**1.3, 27*lisse01(.62, 1, q)**1.3)
    q = (u-APP)/(1-APP); h_ = math.sin(math.pi*q); return (FOUL*.5+(-FOUL)*(lisse_(q)*.7+q*.3), 6.2*h_**1.2, 27+(-40)*lisse01(.1, .95, q)+16*h_*(1-q), 27*(1-lisse01(0, .5, q)))
def marche(t):
    ba = -2.2-1.3*onde(t, 2, .22); ch = {1: imp(t, .02, .05), -1: imp(t, .52, .05)}
    corps(b=(1.7*onde(t, 1, -.04),0,ba-.5*(ch[1]+ch[-1])), br=(2,-1.6*onde(t, 1, -.02),5*onde(t, 1, .25)), dos=10+1.8*onde(t, 2, .05), pen=1.4*onde(t, 1, 0), tor=-9*onde(t, 1, .25), cou=4, t=(-3-1.6*onde(t, 2, .12),1.2*onde(t),5*onde(t, 1, .24)), m=.5*(ch[1]+ch[-1]), iris=.45+.08*onde(t, 2), pau=.24+.75*imp(t, .7, .03), ore=2.4*onde(t, 2, .3), ep=(-2+3*ch[1],-2+3*ch[-1]), chap=30*(imp(t, .1, .05)+imp(t, .6, .05)))
    for s in H: u = t if s > 0 else t+.5; q = pied_marche(u); tablier(s, jambe(s, q[0], q[1], q[2], q[3]), 2.2*onde(u, 1, .05)+2*imp(u, .04, .05)); w_ = onde(u, 1, .26); bras_fk(s, 3-19*w_*(1 if s > 0 else .8), 6, 0, 22-13*onde(u, 1, .2)+(4 if s < 0 else 0), (3*onde(u, 1, .05),4,0)); doigts(s, .34+.06*onde(u))
    ranger_cle(1.6*onde(t, 2, .12)); rot(LIV, x=9*onde(t, 1, .1), y=2*onde(t, 2))
cycle('marche', 1.2, marche, avance=FOUL/APP*.01)

PLI = ((-1,.15,.15), (1,.2,-.1))                             # coudes levés : la pèlerine passe devant la poitrine sans la toucher
VAN = V3((36,-65,107))                                # axe du volant serré, repris dans la fiche pour poser la vanne en face
def travail(t):
    """la clé mord le volant d'une vanne murale, le corps tombe dessus, trois à-coups serrent, puis il dégage et reprend"""
    an = paliers(t, [(0,46), (.06,46), (.24,14), (.3,8), (.34,9), (.4,0), (.44,1.5), (.5,-9), (.56,-9), (.6,-7), (.86,46), (1,46)]); re = paliers(t, [(0,0), (.55,0), (.63,1), (.82,1), (.93,0), (1,0)]); ef = paliers(t, [(0,0), (.05,.1), (.24,.6), (.3,.75), (.36,.7), (.4,.9), (.44,.82), (.5,1), (.56,1), (.7,.1), (1,0)]); tr = .35*onde(t, 26)*imp(t, .47, .07)
    corps(b=(2-6*ef,-5-3*ef,-4.5-8*ef), br=(4,-2*ef,-6+4*ef), dos=16+12*ef+tr, pen=-3+7*ef, tor=12-20*ef, cou=2, t=(-2-10*ef+tr,5-9*ef,8+10*ef), m=-.0+2.5*imp(t, .6, .03), oeil=(2,6,.5*ef), iris=.55-.35*ef+.4*imp(t, .62, .05), pau=.25+.4*ef+.5*imp(t, .75, .012), ore=-5*ef, ep=(4-8*ef,3-8*ef), chap=70*(imp(t, .3, .02)+imp(t, .41, .02)+imp(t, .52, .03)))
    tablier(1, jambe(1, -17, dx=2), 2*ef); tablier(-1, jambe(-1, 14, dx=-3), 1.5*ef); rot(LIV, x=4*onde(t, 1, .2), y=6*ef)
    d = V3((-math.cos(rad(an)), .05, math.sin(rad(an)))).normalized(); c0 = VAN+V3((0,3.+4*re,0)); Mk = base3(c0, d, UY)@base3(KC, KD, KN).inverted(); fixer(CLE, Mk@RM[CLE]); g1, g2 = c0+d*49, c0+d*33
    bras_ik(-1, g1, d, pli=PLI[0]); bras_ik(1, g2, -d, pli=PLI[1]); doigts(-1, .8-.12*re, .8); doigts(1, .8-.25*re, .75)
cycle('travail', 3.4, travail)

AR = {}
def bases(f): f(0.); return {p: p.matrix_basis.copy() for p in RL}
def meler(p, a, b, w): p.matrix_basis = T4(*a.to_translation().lerp(b.to_translation(), w))@a.to_quaternion().slerp(b.to_quaternion(), w).to_matrix().to_4x4()
def prend_cle(t):
    """relie repos (0) à travail (0) : la main droite passe derrière, déclipse la clé, la fait basculer devant ; un pas en fente ; la main gauche la rejoint. Lu à l'envers, il la range"""
    if not AR: AR['r'] = bases(repos); AR['t'] = bases(travail)
    Ra, Ta = AR['r'], AR['t']; k = lisse01(.42, .96, t); ph = lisse01(.02, .2, t)-lisse01(.36, .6, t); br = [CLAV[-1], BRAS[-1], AVB[-1], MAIN[-1]]; bg = [CLAV[1], BRAS[1], AVB[1], MAIN[1]]
    for p in RL: meler(p, Ra[p], Ta[p], k)
    for p, x, z in ((TOUR,0,-13), (V_[1],-2,0), (V_[2],-2,0), (COU,3,0), (TETE,4,-24)): p.matrix_basis = p.matrix_basis@Matrix.Rotation(rad(z*ph), 4, 'Z')@Matrix.Rotation(rad(x*ph), 4, 'X')
    pignon_tourelle()
    for s, dy, dx, a, b in ((1,-17,2,.5,.68), (-1,14,-3,.7,.88)): q = lisse01(a, b, t); tablier(s, jambe(s, dy*q, 4.5*math.sin(math.pi*q), 0, 0, dx*q))
    rot(CLE); M0 = mw(CLE)@RM[CLE].inverted()@base3(KC, KD, KN); C = mw(CAGE)@RM[CAGE].inverted(); Mt = base3(VAN+V3((0,3,0)), V3((-math.cos(rad(46)), .05, math.sin(rad(46)))), UY)
    R_ = [M0, C@T4(-13,3,-3)@base3(KC, KD, KN)]+[base3(V3(g)-V3(d).normalized()*49, d, n) for g, d, n in (((-50,2,106), (-.12,.8,-.6), (0,-.6,-.8)), ((-34,-42,122), (-.72,.6,.15), (.1,.5,-.8)))]+[Mt]
    u = 4*lisse01(.27, .97, t)**.9; i = min(int(u), 3); g = [m@V3((49,0,0)) for m in R_]; g = [g[0]*2-g[1]]+g+[g[-1]*2-g[-2]]; v = u-i; a, b, c, d = g[i:i+4]; gm = (b*2+(c-a)*v+(a*2-b*5+c*4-d)*v*v+(b*3-a-c*3+d)*v**3)*.5
    Rq = R_[i].to_quaternion().slerp(R_[i+1].to_quaternion(), v).to_matrix().to_4x4(); Mk = T4(*gm)@Rq@T4(-49,0,0)
    if u > 0: fixer(CLE, Mk@base3(KC, KD, KN).inverted()@RM[CLE])
    dk = Mk.to_3x3()@UX; w = lisse01(.03, .24, t); sv = [p.matrix_basis.copy() for p in br]; q = lisse01(.6, .9, t); fin = V3(PLI[0]); bras_ik(-1, gm-dk*0, dk, pli=V3((-1,.5,-.1)).lerp(fin, q)); [meler(p, a, p.matrix_basis.copy(), w) for p, a in zip(br[1:], sv[1:])]; pignons(-1)
    w = lisse01(.55, .94, t); sv = [Ra[p] for p in bg]; bras_ik(1, gm-dk*16, -dk, pli=PLI[1]); [meler(p, a, p.matrix_basis.copy(), w) for p, a in zip(bg[1:], sv[1:])]; pignons(1)
    pr = lisse01(.21, .28, t); doigts(-1, .36-.3*lisse01(.05, .16, t)*(1-pr)+.44*pr, .36-.4*lisse01(.05, .16, t)*(1-pr)+.44*pr); pr = lisse01(.86, .96, t); doigts(1, .28-.22*lisse01(.6, .8, t)*(1-pr)+.52*pr)
cycle('prend_cle', 2.6, prend_cle, boucle=False)

def parle(t):
    ph = paliers(t, [(0,0), (.04,1), (.4,1), (.46,0), (.54,0), (.58,1), (.88,1), (.94,0), (1,0)]); sy = ph*max(0, .55*abs(onde(t, 7))+.45*abs(onde(t, 11, .13))-.12); ge = paliers(t, [(0,0), (.06,.0), (.16,1), (.24,.8), (.3,1.05), (.38,.85), (.48,.2), (.58,.3), (.66,1.1), (.74,.9), (.9,0), (1,0)]); hoc = imp(t, .2, .03)+imp(t, .34, .03)+1.4*imp(t, .68, .035)
    corps(b=(-1+.8*onde(t),0,-1.6-.5*hoc), br=(0,-1,0), dos=6+3*ge+1.5*hoc, pen=.8*onde(t, 1, .2), tor=-4*ge, cou=1, t=(-3+5*hoc-4*imp(t, .5, .06),3*onde(t, 1, .4),-7*ge+4*onde(t, 1, .1)), m=15*sy, oeil=(0,-3*ge,.35*hoc), iris=.52+.22*sy+.2*hoc, pau=.2+.8*imp(t, .49, .012)+.8*imp(t, .8, .012), ore=4*onde(t, 1, .7), ep=(3*ge+2*hoc,-1+1.5*hoc), chap=25*sy)
    debout(); bras_fk(1, 6+30*ge, 8+7*ge, -4*ge, 14+62*ge+7*hoc, (0,-6-10*ge,-46*ge)); doigts(1, [.34-.26*ge+.05*j for j in range(4)], .1, 1); bras_fk(-1, 1+3*hoc, 7, 0, 22+6*hoc, (4,2,0)); doigts(-1, .36+.2*ph); ranger_cle(0); rot(LIV, x=1.5*onde(t, 1, .3))
cycle('parle', 4.4, parle)

def froid(t):
    tr = (.5*onde(t, 41)+.4*onde(t, 57, .2))*(.35+.65*imp(t, .3, .12)+.5*imp(t, .78, .06)); so = .5+.5*onde(t, 1, -.25)
    corps(b=(0,3,-9.5-.7*so), br=(3,0,0), dos=27+2*so, pen=1.5*onde(t, 1, .15), tor=tr*.8, cou=9, t=(17-3*so+tr,4,3*onde(t, 1, .3)), m=1.2*max(tr, 0), oeil=(6,0,-.3), iris=.12+.1*imp(t, .55, .05), pau=.78-.2*imp(t, .55, .06), ore=-9+tr*2, ep=(7+tr*1.4,7-tr*1.4), chap=10*imp(t, .6, .05))
    debout(ecart=-1.5); q = V3((0,tr*.12,tr*.2)); bas_ = ici(CAGE, (0,0,120))-ici(CAGE, (0,0,121)); lat = ici(CAGE, (1,0,120))-ici(CAGE, (0,0,120))
    for s, x, y, z in ((-1,3,-20.5,128), (1,-3,-19,111.5)): bras_ik(s, ici(CAGE, (x,y,z))+q, bas_, f=lat*-s+V3((0,-.12,0)), pli=(s,.35,-.9)); doigts(s, .34)
cycle('froid', 6., froid)

def recharge(t):
    """dos au poste : la vapeur entre, l'aiguille monte, le corps se redresse cran par cran, puis relâche"""
    ch = paliers(t, [(0,0), (.1,0), (.2,.25), (.3,.22), (.42,.6), (.5,.56), (.64,1), (.8,1), (1,0)]); tr = onde(t, 48)*(.5*imp(t, .16, .05)+.4*imp(t, .37, .05)+.35*imp(t, .58, .05)); pu = imp(t, .7, .025)
    corps(b=(0,1.5-1.5*ch,-6+4.6*ch-.8*pu), br=(2-2*ch,0,0), dos=21-19*ch+tr, pen=.6*onde(t), tor=tr*.4, cou=6-4*ch, t=(14-17*ch+tr,3-3*ch,7*imp(t, .75, .06)), m=3*pu+1.2*max(tr, 0), oeil=(4-4*ch,0,.5*ch), iris=.2+.62*ch-.15*pu, pau=.72-.6*ch+.6*imp(t, .75, .012), ore=-6+8*ch, ep=(-3+7*ch-3*pu,-3+7*ch-3*pu), chap=72*pu+18*ch)
    debout(ecart=1.); a = 1-ch
    for s in H: bras_fk(s, 3+9*a+tr, 9+5*ch, 0, 26+20*a-8*pu, (0,5,0)); doigts(s, .3+.4*imp(t, .16, .06)+.35*imp(t, .37, .06)+.3*imp(t, .58, .06)-.12*pu)
cycle('recharge', 6., recharge)

if os.environ.get('COMPTE'): import controle; exec(compile(open(controle.__file__).read().replace('r[:7]', 'r[:99]'), 'controle', 'exec'), controle.__dict__)
exporter(dict(titre='Ouvré de série VII', espece='Gabarit commun', metier='Vannier de service, district 14', matricule='VII-6283', resume='L\'ouvrier de rue le plus courant : un œil payé, une orbite bouchée, une clé à volant dans le dos et 145 kg de laiton à rembourser.', fiche='docs/bestiaire/gabarits/README.md', masse_kg=145, travail=dict(axe_volant_cm=list(VAN), normale=(0,1,0)), gestes=dict(prend_cle='de repos (0) à travail (0) ; lu à l\'envers, range la clé'), voix='nasale, seize anches'), taille=(0, 0, 184), tolerer=('Texte', 'Chiffre', 'Ecaille', 'Graduation'))   # peinture et frappe : sans épaisseur, elles ne « touchent » pas au sens du calcul
if os.environ.get('COMPTE'):                          # décompte des facettes par organe, pour tenir le budget
    dg = bpy.context.evaluated_depsgraph_get(); D = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT'): me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.calc_loop_triangles(); k = o.name.split('.')[0]; a = D.setdefault(k, [0, 0]); a[0] += len(me.loop_triangles); a[1] += 1
    print(' | '.join(f'{k} {v[0]}/{v[1]}' for k, v in sorted(D.items(), key=lambda q: -q[1][0])[:130]))
