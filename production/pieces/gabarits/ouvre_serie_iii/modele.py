"""Ouvré commun de série III, le plus endetté de la foule : vieux, maigre, encore debout.
Silhouette : une échine penchée, une tête en boîte poussée en avant, un tuyau de poêle planté dans le dos qui la dépasse de vingt centimètres.
Masses : cage de fer noir riveté sans capotage, cuve dorsale, bassin étroit, pattes en tringles, grands pieds plats.
Asymétrie : avant-bras gauche (x positif) court et rouge, repris d'une autre série ; jambe gauche éclissée, d'où la boite ; tuyau à droite.
Énergie : cuve à vapeur au dos, multiplicateur à huile dans la cage, batterie aux reins ; le tuyau crache la détente.
Geste : il tire un levier de tout son poids."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import anim
demarrer('ouvre_serie_iii', 'creature', tol=.04 if os.environ.get('ATELIER_MODE', 'jeu') == 'jeu' else None)
rad = math.radians; FER, LAI, LAM = 'fer_noir', 'laiton', 'laiton_mat'; X1 = V3((1,0,0))
T4 = lambda *p: Matrix.Translation(p if len(p) == 3 else p[0])

# ================ outils de la pièce : facettes comptées, la foule en porte des dizaines
def solide(nom, V, F, mat, lisse=40.):
    V = np.array([tuple(v) for v in V]); s = sum(float(np.dot(V[f[0]], np.cross(V[f[i]], V[f[i+1]]))) for f in F for i in range(1, len(f)-1))
    return maillage(nom, V, [f[::-1] for f in F] if s < 0 else F, mat, lisse=lisse)
def bloc(nom, Mx, w, h, d, mat, b=.18):
    return boite(nom, (0,0,0), (w,h,d), mat, b, Mx)
def anneau(c, X, Y, w, h, e=2.6, n=12):
    c, X, Y = V3(c), V3(X), V3(Y); g = lambda q: math.copysign(abs(q)**(2/e), q); return [c+X*(w/2*g(math.cos(a)))+Y*(h/2*g(math.sin(a))) for a in np.linspace(0, 2*np.pi, n, endpoint=False)+np.pi/n]
def loft(nom, S, mat, lisse=45.):
    n = len(S[0]); F = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(len(S)-1) for j in range(n)]+[list(range(n))[::-1], [(len(S)-1)*n+j for j in range(n)]]; return solide(nom, [p for s in S for p in s], F, mat, lisse)
def riv(P, N, r=.3, mat='bronze'):
    V = []; F = []
    for p, d in zip(P, N):
        Q = repere(p, d); b = len(V); m = 4 if r < .34 else 5; w = 6.2832/m
        V += [Q@V3((k*r*math.cos(i*w), k*r*math.sin(i*w), z*r)) for k, z in ((.72, .55), (1.1, -.3)) for i in range(m)]; F += [tuple(b+i for i in range(m))]+[(b+i, b+m+i, b+m+(i+1) % m, b+(i+1) % m) for i in range(m)]
    return maillage('Rivets', V, F, mat, lisse=70.) if V else None
def riv_ligne(a, b, n, pas=2.2, r=.3, mat='bronze'): a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return riv([a.lerp(b, t) for t in np.linspace(0, 1, k)], [n]*k, r, mat)
def boulon(p, n, r=.34, mat='acier'):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); tour('Rondelle', [(r*1.6,-r*.3), (r*1.45,r*.25), (0,r*.25)], F, 'bronze', 6); tour('Vis', [(r*1.2,-r*.1), (r*1.05,r*1.0), (0,r*1.1)], F, mat, 4)
def bar(nom, a, b, r, mat, n=8): a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (r*.8,0), (r,r*.25), (r,L-r*.25), (r*.8,L), (0,L)], repere(a, b-a), mat, n)
def bande(nom, pts, w, ep, mat, haut=UX):
    """fer plat cintré le long de pts : largeur w selon haut, épaisseur ep"""
    return balayage(nom, pts, [(-ep/2,-w/2), (ep/2,-w/2), (ep/2,w/2), (-ep/2,w/2)], mat, haut)
def art(p, axe, r, L, mat=FER, n=12, gr=True, nv=3):
    p = V3(p); ax = V3(axe).normalized(); h = L/2; tour('Moyeu', [(0,-h), (r*.8,-h), (r,-h+r*.16), (r,h-r*.16), (r*.8,h), (0,h)], repere(p, ax), mat, n)
    for s in (1,-1):
        F = repere(p+ax*s*h, ax*s); tour('Chapeau', [(r*.62,-.1), (r*.56,r*.14), (r*.2,r*.14), (r*.18,r*.34), (0,r*.34)], F, LAI, 8)
        for i in range(nv): q = F@V3((r*.4*math.cos(i*6.283/nv+.4), r*.4*math.sin(i*6.283/nv+.4), r*.14)); tour('Vis', [(r*.11,-.05), (r*.1,r*.11), (0,r*.12)], repere(q, ax*s), 'acier', 4)
    if gr: d = UZ if abs(ax.z) < .8 else -UY; tour('Graisseur', [(.24,-.3), (.24,.4), (.48,.45), (.48,1.0), (0,1.2)], repere(p+d*r*.86, d), LAI, 6)
def cyl(p, q, D, tige, sortie, pv, mat=FER, n=10, huile=None):
    """vérin double effet à tringle, corps sur pv[0], tige sur pv[1] ; rend les deux raccords d'huile"""
    p, q = V3(p), V3(q); d = (q-p).normalized(); L = (q-p).length; r = D/2; b0 = r*.8; b1 = b0+(L-b0-r)*(1-sortie); F = repere(p, d); ax = UX if abs(d.x) < .8 else UY; ax = (ax-d*ax.dot(d)).normalized(); av = set(bpy.data.objects)
    tour('Fut', [(0,b0-r*.2), (r*.9,b0-r*.2), (r*1.2,b0), (r*1.2,b0+r*.55), (r,b0+r*.65), (r,b1-r*.8), (r*1.22,b1-r*.7), (r*1.22,b1-r*.05), (r*.75,b1), (0,b1)], F, mat, n); tour('Presse_etoupe', [(r*.8,b1-.1), (r*.8,b1+r*.4), (tige*.6,b1+r*.6), (tige*.4,b1+r*.6)], F, LAI, 8); ch = lambda c: tour('Chape', [(0,-r*.75), (r*.75,-r*.75), (r*.75,r*.75), (0,r*.75)], repere(c, ax), 'acier', 8); ch(p)
    s = V3(huile or -UY); s = (s-d*s.dot(d)).normalized(); out = []
    for t in (b0+r*.3, b1-r*.4): e = p+d*t+s*r; tour('Raccord', [(.55,-.2), (.8,.45), (.8,1.2), (0,1.3)], repere(e, s), LAI, 6); out.append(e+s*1.1)
    corps = set(bpy.data.objects)-av; av = set(bpy.data.objects); bar('Tige', p+d*(b0+(b1-b0)*.4), q-d*r*.3, tige/2, 'acier_poli', 8); ch(q); viser(corps, pv[0], p, pv[1], q); viser(set(bpy.data.objects)-av, pv[1], q, pv[0], p); return out
def flex(pts, r, mat='bitume', n=6, bouts=True):
    P = lissage(pts, max(6, int(sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:]))/(r*3.6)))*2+1); tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.16 if i % 2 else .92 for i in range(len(P))], n=n)
    if bouts:
        for a, b in ((P[0], P[2]), (P[-1], P[-3])): tour('Collier', [(r*1.6,-.2), (r*1.6,r*2), (r*.9,r*2.4)], repere(a, b-a), LAI, 8)
def cond(pts, r, mat='cuivre', coude=2.5, n=8):
    P = coudes(pts, coude); tuyau('Conduite', P, r, mat, lisse=False, n=n)
    for a, b in ((P[0], P[1]), (P[-1], P[-2])): tour('Ecrou', [(r*1.8,-.1), (r*1.8,r*1.8), (r*1.2,r*2.3), (r*.9,r*2.3)], repere(a, V3(b)-V3(a)), LAI, 6)
def dent(nom, m, z, ep, Mx, mat, tours=0., **k):
    o = roue(nom, m, z, ep, Mx, mat, tours, k=2, **k); q = ENGRENAGES[-1]['o']; q.data.bevel_depth = 0; q.data.extrude = ep/2; return o
def mot(t, Mx, h, mat='encre'):
    o = texte(t, Mx, h, mat, 0.); o.data.resolution_u = 1; return o
def boudin(p, q, R0, r, n, mat='acier'): F = repere(p, V3(q)-V3(p)); L = (V3(q)-V3(p)).length; return tuyau('Ressort', [F@V3((R0*math.cos(t), R0*math.sin(t), L*t/(2*np.pi*n))) for t in np.linspace(0, 2*np.pi*n, int(n*9))], r, mat, lisse=False, n=4)

# ================ axes du corps (x positif = gauche de la créature)
H = {s: V3((s*11.5, 3, 91)) for s in (1,-1)}; K = {s: V3((s*13, -5, 51)) for s in H}; A = {s: V3((s*14, 4, 10)) for s in H}
S = {s: V3((s*25, -8.5, 141.5)) for s in H}; E = {s: V3((s*29, -5, 107.5)) for s in H}; W = {1: V3((29.5, -13, 79)), -1: V3((-30, -13.5, 72.5))}
C = base3((0, 3, 119), UX, (0,-.41,.912))                       # repère de la cage : z le long de l'échine penchée
CL = lambda x, y, z: C@V3((x,y,z))
BAS = pivot('bassin', (0,3,94)); TAI = pivot('taille', (0,5,103), BAS); CAGE = pivot('cage', (0,4,118), TAI)
COU = pivot('cou', (0,-12,148.5), CAGE); TETE = pivot('tete', (0,-17,156), COU)
EPA = {s: pivot(f'epaule_{s}', (s*12,-7.5,142), CAGE) for s in H}; BRAS = {s: pivot(f'bras_{s}', S[s], EPA[s]) for s in H}; AVB = {s: pivot(f'avant_bras_{s}', E[s], BRAS[s]) for s in H}; MAIN = {s: pivot(f'main_{s}', W[s], AVB[s]) for s in H}
CUI = {s: pivot(f'cuisse_{s}', H[s], BAS) for s in H}; TIB = {s: pivot(f'tibia_{s}', K[s], CUI[s]) for s in H}; PIED = {s: pivot(f'pied_{s}', A[s], TIB[s]) for s in H}
PIG = {}; DOI = {s: [] for s in H}

# ================ cage thoracique : cercles de fer plat rivetés, à jour
def ell(z, rx, ry, a0, a1, n): return [CL(rx*math.sin(a), -ry*math.cos(a), z) for a in np.radians(np.linspace(a0, a1, n))]
CERCLES = ((1.5, 11.5, 8.8, 40, 320), (10.5, 14, 10, 55, 305), (19.5, 15.5, 10.6, 62, 298), (28.5, 15, 9.6, -180, 180))
with pris(CAGE):
    zc = C.to_3x3()@UZ
    for i, (z, rx, ry, a0, a1) in enumerate(CERCLES):
        bande('Cercle', ell(z, rx, ry, a0, a1, 25 if a1-a0 > 300 else 19), 2.6, 1., FER, zc)
        for a in np.linspace(a0+8, a1-8, max(4, int((a1-a0)/27))):
            r_ = rad(a); n_ = C.to_3x3()@V3((math.sin(r_)/rx, -math.cos(r_)/ry, 0)).normalized(); riv([CL(rx*math.sin(r_), -ry*math.cos(r_), z)+n_*.45], [n_], .42, 'bronze' if (i+int(a)) % 5 else 'acier')
    # montants : deux flancs et trois barres de dos
    for s in (1,-1):
        for a, w in ((s*82, 3.2), (s*133, 2.2)):
            r_ = rad(a); P = [CL(rx*math.sin(r_)*1.04, -ry*math.cos(r_)*1.04, z) for z, rx, ry, *_ in CERCLES]; bande('Montant', P, w, .8, FER, C.to_3x3()@V3((math.cos(r_), math.sin(r_), 0)))
            for p, (z, rx, ry, *_) in zip(P, CERCLES): n_ = C.to_3x3()@V3((math.sin(r_), -math.cos(r_), 0)); boulon(p+n_*.4, n_, .42)
    bande('Echine_haute', [CL(0, 8.6, -1), CL(0, 9.8, 10), CL(0, 10.4, 20), CL(0, 9.3, 29)], 3.4, 1.6, 'fonte')
    # plancher et collet d'épaules
    plaque('Sole', [[(12*math.sin(a), -9*math.cos(a)) for a in np.linspace(0, 2*np.pi, 18, endpoint=False)], cercle(0, 0, 4.5, 8)], 1., C@T4(0,0,.5), 'fonte', .2)
    plaque('Toit_cage', [[(14.6*math.sin(a), -9.2*math.cos(a)) for a in np.linspace(0, 2*np.pi, 20, endpoint=False)], cercle(0, -2.5, 4.4, 10)], 1., C@T4(0,0,29.4), FER, .25)
    riv([CL(12.6*math.sin(a), -7.6*math.cos(a), 30.) for a in np.linspace(0, 2*np.pi, 16, endpoint=False)+.2], [zc]*16, .4, 'acier')
    # ---- plastron : une tôle étroite et cintrée, percée d'une fenêtre sur le train de remontage
    def plastron(x, z): return CL(x, -10.9*math.sqrt(max(1-(x/17.5)**2, .05))-.2, z)
    def lame(nom, x0, x1, z0, z1, mat, ep=.6, nx=7):
        xs = np.linspace(x0, x1, nx); V = []
        for e in (0, ep):
            for z in (z0, z1): V += [plastron(x, z)+C.to_3x3()@V3((0, e, 0)) for x in xs]
        n = nx; q = lambda a, b, i: a*n+b*0+i; F = [[i, i+1, n+i+1, n+i] for i in range(n-1)]+[[2*n+i, 3*n+i, 3*n+i+1, 2*n+i+1] for i in range(n-1)]+[[i, 2*n+i, 2*n+i+1, i+1] for i in range(n-1)]+[[n+i, n+i+1, 3*n+i+1, 3*n+i] for i in range(n-1)]+[[0, n, 3*n, 2*n], [n-1, 3*n-1, 4*n-1, 2*n-1]]
        return solide(nom, V, F, mat, 40.)
    nf = lambda x: (C.to_3x3()@V3((x/17.5**2, -1/10.9, 0))).normalized()
    lame('Plastron_droit', -12.5, .2, 15.5, 29.6, FER); lame('Plastron_haut', -.2, 12.5, 26.4, 29.6, FER); lame('Plastron_bas', -.2, 12.5, 15.5, 17.8, FER); lame('Plastron_bord', 10.6, 12.5, 17.6, 26.6, FER, nx=3)
    for x0, z0, x1, z1 in ((-11.6,16.6,-11.6,28.6), (-10,28.7,11,28.7), (-10,16.4,11,16.4), (11.6,19,11.6,26)):
        k = max(2, int(math.hypot(x1-x0, z1-z0)/3.1)+1); riv([plastron(x0+(x1-x0)*t, z0+(z1-z0)*t)-C.to_3x3()@V3((0,.05,0)) for t in np.linspace(0,1,k)], [nf(x0+(x1-x0)*t) for t in np.linspace(0,1,k)], .4, 'bronze')
    # manomètre de poitrine (K-C07) : boîtier de porcelaine fêlé
    n = nf(-6); p = plastron(-6, 22.3)+n*.9; F = base3(p, V3((0,0,1)).cross(n), n)
    tour('Boitier_porcelaine', [(5.7,-1.2), (5.9,.4), (5.6,1.5), (4.9,1.8), (4.5,1.2), (4.5,.6), (0,.6)], F, 'porcelaine', 24); cadran(F@T4(0,0,.9), 4.3, 20, 16, 3.5, 20, (.06, 1.3))
    for pts in (((-4.4,1.6), (-2.2,.9), (-1.0,-.6), (.6,-1.3), (1.2,-3.0), (2.6,-4.6)), ((-1.0,-.6), (-1.9,-2.3), (-1.7,-3.6))): tuyau('Felure', [F@V3((x, y, 2.05 if math.hypot(x,y) < 4.5 else 1.95)) for x, y in pts], .09, 'encre', lisse=False, n=3)
    plaque('Eclat', [[(3.0,4.2), (4.2,3.2), (4.9,3.7), (3.9,4.9)]], .5, F@T4(0,0,1.6), 'trou', .02)
    for a in (2.4, 5.55): boulon(F@V3((6.2*math.cos(a), 6.2*math.sin(a), 0)), n, .36)
    cond([plastron(-6, 16.4)+C.to_3x3()@V3((0,1.6,0)), CL(-6,-7,12), CL(-8,-4,6), CL(-7,3,2)], .45, coude=2.5)
    # ---- plaque de dette : émail blanc tourné vers le jour, bandeau rouge, pendue de travers sous le plastron, une vis sur quatre manque
    n = V3((0,-1,.16)).normalized(); Fd = base3((.6,-15.4,118.6), V3((0,0,1)).cross(n), n)@Matrix.Rotation(rad(-4.5), 4, 'Z')
    plaque('Dette_fond', [rectangle(22.6, 15.4, 1.)], .6, Fd@T4(0,0,-.3), 'fer_noir', .14); plaque('Dette_email', [rectangle(21.2, 14., .6)], .3, Fd@T4(0,0,.1), 'email_blanc', .06)
    plaque('Dette_bandeau', [rectangle(21.2, 4.8, .5, 0, 4.6)], .2, Fd@T4(0,0,.26), 'peinture_rouge', .05)
    mot('DETTE', Fd@T4(0,4.6,.42), 3.8, 'email_blanc'); mot('11 340 TH', Fd@T4(0,-1.15,.36), 4.5); mot('III-2958', Fd@T4(0,-5.2,.36), 2.1)
    for x, y in ((-10.2,6.2), (10.2,6.2), (10.2,-6.2)): boulon(Fd@V3((x,y,.35)), n, .46)
    tour('Trou_vis', [(.5,.3), (0,.3)], Fd@T4(-10.2,-6.2,0), 'trou', 8)
    plaque('Email_eclate', [[(-10.6,-4.4), (-9.4,-4.8), (-8.4,-7.0), (-10.6,-7.0)]], .12, Fd@T4(0,0,.3), 'tole_rouillee', 0)
    for x in (-7.8, 7.8): bande('Patte_dette', [Fd@V3((x,6.8,-.4)), Fd@V3((x,8.6,-.8)), plastron(x*.9, 17)+C.to_3x3()@V3((0,.3,0))], 1.6, .5, FER, UX); boulon(Fd@V3((x,7.3,-.1)), n, .34)
    # ---- multiplicateur et remontage : module 4, lisibles par la fenêtre
    bloc('Platine_train', C@T4(5.4,-6.4,22), 12.5, .8, 10.5, 'fonte')
    R = lambda x, y, z: base3(CL(x,y,z), C.to_3x3()@X1, C.to_3x3()@V3((0,-1,0)))
    G1 = R(5.6,-8.2,21.6); dent('Remontage_22', .4, 22, .9, G1, LAI, -.22*12/22, trou=.8, bras=5)
    G0, ph = engrener(G1, .4, 22, 12, rad(152)); dent('Remontage_12', .4, 12, 1.2, G0@Matrix.Rotation(ph, 4, 'Z'), 'acier', .22, trou=.5)
    G2 = R(5.6,-9.3,21.6); dent('Remontage_12b', .4, 12, .9, G2, 'acier', -.22*12/22, trou=.5); G3, ph = engrener(G2, .4, 12, 14, rad(-38)); dent('Remontage_14', .4, 14, .8, G3@Matrix.Rotation(ph, 4, 'Z'), 'bronze', .22*12/22*12/14, trou=.6)
    for g in (G1, G0, G3): a = g.translation; dv = C.to_3x3()@V3((0,1,0)); bar('Arbre', a+dv*2.6, a-dv*(2.2 if g is G0 else 1.9), .55, 'acier_poli', 8); tour('Palier', [(1.3,0), (1.3,.6), (.8,1.0), (.5,1.0)], repere(a+dv*(1.9 if g is not G3 else 2.6), -dv), 'bronze', 8)
    Fm = C@T4(-9,-2.5,7)@Matrix.Rotation(rad(90), 4, 'Y'); tour('Multiplicateur', [(0,0), (2.8,0), (3.3,.5), (3.3,2), (2.7,2.2), (2.7,10.5), (3.3,10.7), (3.3,12.2), (1.6,12.5), (1.6,13.8), (.7,14), (0,14)], Fm, LAM, 16)
    piston(bar('Tige_pompe', CL(4.6,-2.5,7), CL(10.2,-2.5,7), .65, 'acier_poli'), 2.4, 1.3); bloc('Crosse', C@T4(10.4,-2.5,7), 1.4, 2.6, 2.6, 'acier'); bloc('Guide', C@T4(10.6,-2.5,4), 3, 3, 4.4, FER)
    for k in range(3): bar('Frette', CL(-6+k*3.2,-2.5,7), CL(-5.2+k*3.2,-2.5,7), 3.05, 'bronze', 12)
    bloc('Selle_multi', C@T4(-3,-2.5,3), 9, 4, 3.4, FER)
    cond([CL(-9.4,-2.5,7), CL(-11,1,7), CL(-8,7,9), CL(-5,11,8)], 1.05, coude=2.2)          # vapeur venue de la cuve
    cond([CL(-4,-2.5,9.8), CL(-4,-2.5,15), CL(-9,1,19), CL(-12,0,27), CL(-13,-1,28.5)], .65, coude=2.)
    cond([CL(1,-2.5,9.8), CL(1,-2.5,14), CL(9,0,17), CL(12,0,27), CL(13,-1,28.5)], .65, coude=2.)
    for x in (-2.5, 2.5): flex([CL(x,-2.5,4.6), CL(x*1.3,-4.5,-1), CL(x*1.8,-6,-9), CL(x*2.6,-2,-18)], .75, 'cuivre' if x > 0 else 'bitume')

# ================ dos : cuve à vapeur, tuyau de poêle, soupape, prise d'injection
with pris(CAGE):
    F = C@T4(0,15.6,0); tour('Cuve', [(0,-1), (4,-.6), (6.8,1), (7.4,3), (7.4,24), (6.8,26), (4,27.6), (0,28)], F, FER, 18)
    for z in (5, 14, 22):
        tour('Frette_cuve', [(7.4,-.9), (7.85,-.7), (7.85,.7), (7.4,.9)], F@T4(0,0,z), LAM if z == 14 else 'fonte', 18)
        riv([F@V3((7.45*math.sin(a), 7.45*math.cos(a), z+1.8)) for a in np.linspace(-2.2, 2.2, 11)], [F.to_3x3()@V3((math.sin(a), math.cos(a), 0)) for a in np.linspace(-2.2, 2.2, 11)], .36, 'bronze')
        for s in (1,-1): bar('Bride_cuve', F@V3((s*5.4,-4.6,z)), CL(s*3, 9.4, z), .7, FER, 6)
    plaque('Rustine_cuve', [[(-3.6,-3.4), (3.2,-3.9), (3.6,3.1), (-2.9,3.7)]], .45, F@T4(1.2,7.5,9.6)@Matrix.Rotation(rad(90), 4, 'X'), 'tole_rouillee', .08); riv([F@V3((1.2+x,7.8,9.6+z)) for x, z in ((-2.8,-2.6), (2.5,-2.9), (2.7,2.3), (-2.2,2.8))], [F.to_3x3()@UY]*4, .4, 'acier')
    # plaque de fabricant
    n = F.to_3x3()@V3((0,1,0)); P = F@V3((0,7.48,18)); Fp = base3(P, UZ.cross(n), n); plaque('Fabricant', [rectangle(7.5,3.2,.3)], .5, Fp, LAM, .08); mot('COULÉE 52', Fp@T4(0,.55,.28), 1.15); mot('CUVE 2 TH', Fp@T4(0,-.8,.28), .95); [boulon(Fp@V3((x,0,.2)), n, .2) for x in (-3.1,3.1)]
    # prise d'injection et robinet, côté droit
    pv = F@V3((-7.2,1.5,9)); d = F.to_3x3()@V3((-1,.35,0)).normalized(); tour('Prise_injection', [(1.6,-1), (1.6,1.2), (2.4,1.4), (2.4,2.4), (1.5,2.6), (1.5,4), (2.1,4.2), (2.1,5.2), (1.0,5.2), (1.0,3.8), (0,3.8)], repere(pv, d), LAI, 12); PRISE = pv+d*5.2
    volant(F@V3((5.5,9.4,4.5)), F.to_3x3()@V3((0,1,0)), 2.6, 'peinture_rouge', 4); bar('Tige_volant', F@V3((5.5,3.5,4.5)), F@V3((5.5,9.4,4.5)), .5, 'acier_poli', 6)
    # soupape à levier et contrepoids (R-M10)
    bar('Col_soupape', F@V3((4,1,26)), F@V3((4,1,30.6)), 1.3, 'bronze', 10); bar('Levier_soupape', F@V3((3,1,30.8)), F@V3((12.5,1,31.4)), .4, 'acier', 6); tour('Poids', [(0,-1.3), (1.5,-1.3), (1.9,0), (1.5,1.3), (0,1.3)], repere(F@V3((11.5,1,31.1)), F.to_3x3()@X1), 'fonte', 10); SOUP = F@V3((4,1,32))
    # le tuyau de poêle : trois viroles de tôle emboîtées, coude, chapeau
    T0 = F@V3((-3.6,.6,26)); T1 = V3((-10.5, 21.5, 154)); T2 = V3((-11.8, 25, 167)); T3 = V3((-12.6, 26, 189))
    tour('Collet_poele', [(5.4,-1), (5.4,.8), (4.4,1.4), (4,1.4)], repere(T0, T1-T0), 'fonte', 14)
    tuyau('Poele_coude', coudes([T0, T1, T2], 8), 3.9, 'tole', lisse=False, n=14)
    d = (T3-T2).normalized(); Fc = repere(T2, d); L = (T3-T2).length
    tour('Virole', [(3.9,-1.5), (4.0,L*.46), (4.45,L*.47), (4.45,L*.5), (4.2,L*.52)], Fc, 'tole', 14); tour('Virole_haute', [(4.2,L*.5), (4.2,L), (3.5,L), (3.5,L-6), (0,L-6)], Fc, 'tole_rouillee', 14); tour('Trou_poele', [(3.5,L-5.8), (0,L-5.8)], Fc, 'trou', 14)
    for q in (.02, .74, .94): tour('Cercle_poele', [(3.85,-.6), (4.75,-.45), (4.75,.45), (3.85,.6)], Fc@T4(0,0,L*q), FER, 14)
    riv([Fc@V3((4.05*math.cos(.4), 4.05*math.sin(.4), L*q)) for q in np.linspace(.08,.44,5)], [Fc.to_3x3()@V3((math.cos(.4), math.sin(.4), 0))]*5, .38, 'acier')
    for a in (0, 2.1, 4.2): bar('Jambe_chapeau', Fc@V3((3.9*math.cos(a), 3.9*math.sin(a), L-2)), Fc@V3((4.6*math.cos(a), 4.6*math.sin(a), L+4)), .35, FER, 5)
    tour('Chapeau_poele', [(0,L+6.8), (6.6,L+3.6), (6.4,L+3.2), (0,L+5.6)], Fc, FER, 16); tour('Bouton', [(0,L+6.6), (.9,L+6.9), (.9,L+7.7), (0,L+8)], Fc, LAI, 8)
    BOUCHE = Fc@V3((0,0,L+2))
    # hauban du tuyau, repris sur l'épaule
    for q, cible in ((.32, CL(-12.5,5,29.6)), (.32, CL(6,9,28))): p = Fc@V3((0,0,L*q)); bar('Hauban', p, cible, .28, 'acier', 5); tour('Oeillet', [(.7,-.5), (.7,.5), (0,.6)], repere(cible, p-cible), LAI, 6)
    tour('Collier_hauban', [(3.85,-.8), (4.6,-.6), (4.6,.6), (3.85,.8)], Fc@T4(0,0,L*.32), LAM, 14)

# ================ épaules, cou
with pris(CAGE):
    bande('Joug', [CL(-13,1,28), CL(-6,1,31.4), CL(6,1,31.4), CL(13,1,28)], 4, 1.8, 'fonte', UY)
    for s in (1,-1):
        bar('Potence', CL(s*10,-1,29), V3((s*19.5,-8,142.5)), 1.9, FER); art((s*12,-7.5,142), UY, 2.6, 4.5, LAM, 10, False, 2)
    tour('Embase_cou', [(5.6,-.8), (5.6,.8), (4.6,1.6), (4.0,1.6), (4.0,-.8)], C@T4(0,-2.5,30.4), LAI, 18)
    couronne_pts = [C@V3((5*math.cos(a), -2.5+5*math.sin(a), 31.4)) for a in np.linspace(0, 2*np.pi, 8, endpoint=False)]; riv(couronne_pts, [C.to_3x3()@UZ]*8, .34, 'acier')
for s in H:
    with pris(EPA[s]): bloc('Console_epaule', T4(s*19.5,-8.1,142.2), 5.5, 5.4, 5, 'fonte', .5); [boulon((s*(18.4+2.2*i),-10.9,142.2), -UY, .34) for i in (0,1)]
with pris(COU):
    for s in (1,-1): bar('Tringle_cou', (s*3,-10.5,147.5), (s*3.4,-17.6,157.5), .75, 'acier_poli', 6)
    loft('Soufflet_cou', [anneau(V3((0,-12,147.8)).lerp(V3((0,-17,156.5)), i/8), UX, V3((0,.85,.52)), *((8.6,7.6) if i % 2 else (6.2,5.6)), 2., 14) for i in range(9)], 'bitume', 60.)
    for s in (1,-1): flex([(s*7,-3,146), (s*9.6,-9,151), (s*8.4,-13.5,158), (s*6.6,-15.5,162)], .6, 'cuivre' if s < 0 else 'bitume')
    bar('Axe_nuque', (-5,-17,156), (5,-17,156), 1.1, 'acier', 8)

# ================ tête : une boîte à une lentille sous un volet
TF = base3((0,-21,166.5), UX, (0,-.10,.995)); TL = lambda x, y, z: TF@V3((x,y,z)); TR = TF.to_3x3(); av_, up_ = TR@V3((0,-1,0)), TR@UZ
with pris(TETE):
    boite('Boite', (0,.4,0), (19.6,17, 16.4), FER, .7, TF)
    boite('Couvercle', (0,.4,8.5), (21,18.4,1.4), 'fonte', .4, TF); boite('Socle_tete', (0,.4,-8.5), (20.4,17.8,1.4), 'fonte', .4, TF)
    for sx in (-1,1):
        for sy in (-8, 8.8):
            boite('Corniere', (sx*9.7,sy,0), (1.2,1.2,16.6), 'fonte', .25, TF); n_ = TR@V3((0,-1 if sy < 0 else 1,0)); riv([TL(sx*9.6,sy+(-.62 if sy < 0 else .62),z) for z in (-6,-2,2,6)], [n_]*4, .42, 'bronze')
        riv([TL(sx*10.45,y,8.5) for y in (-6,-1.5,3,7.5)], [TR@V3((sx,0,0))]*4, .4, 'acier')
    riv([TL(x,-8.85,8.5) for x in (-8,-4,0,4,8)], [av_]*5, .38, 'acier')
    # façade rapportée, un peu de travers
    plaque('Facade', [rectangle(16.6, 13.6, 1.2)], .7, base3(TL(0,-8.3,.4), TR@X1, av_), 'tole', .15); riv([TL(x,-8.65,z) for x in (-7.2,7.2) for z in (-5.2,.6,6)], [av_]*6, .42, 'fer_noir')
    # la lentille : canon de laiton, bague vissée, verre ambre et point de lueur
    OP = TL(1.8,-8.6,1.0); Fo = repere(OP, av_)
    tour('Bride_oeil', [(5.9,-.6), (5.9,.9), (5.2,1.3), (4.6,1.3)], Fo, LAM, 24); couronne_vis_p = [Fo@V3((5.35*math.cos(a), 5.35*math.sin(a), 1.2)) for a in np.linspace(.3, 6.58, 8, endpoint=False)]; riv(couronne_vis_p, [av_]*8, .34, 'acier')
    tour('Canon', [(4.6,0), (4.6,4.2), (5.0,4.4), (5.0,6.4), (4.5,6.8), (3.6,6.8), (3.5,5.6), (3.5,4.4)], Fo, LAI, 24); tour('Fond_canon', [(3.6,4.6), (0,4.6)], Fo, 'trou', 18)
    tour('Molette', [(4.95,1.8), (4.95,3.2), (4.6,3.2)], Fo, 'fer_noir', 24, mod=None)
    for a in np.linspace(0, 6.283, 18, endpoint=False): bar('Cran', Fo@V3((5*math.cos(a), 5*math.sin(a), 1.8)), Fo@V3((5*math.cos(a), 5*math.sin(a), 3.2)), .26, LAM, 4)
    tour('Lentille', [(3.55,5.7), (2.6,6.35), (1.2,6.7), (0,6.8)], Fo, 'verre_ambre', 20); tour('Iris', [(3.55,4.9), (1.4,5.3), (1.2,5.3)], Fo, 'acier', 16); tour('Filament', [(1.6,5.15), (.7,5.6), (0,5.7)], Fo, 'lueur', 10)
    tour('Reflet', [(.5,0), (.3,.12), (0,.15)], Fo@T4(-1.5,1.6,6.55), 'email_blanc', 8)
    # charnière du volet
    bar('Axe_volet', TL(-4.4,-9.4,7.2), TL(8,-9.4,7.2), .55, 'acier_poli', 8)
    for x in (-4.4, 8): bloc('Palier_volet', TF@T4(x,-9.2,7.2), 1.2, 1.8, 1.8, 'fonte', .2)
    # orbite jamais percée : bouchon de tôle à gauche de la façade
    plaque('Bouchon', [cercle(0,0,2.1,10)], .5, base3(TL(-5.6,-8.8,2.6), TR@X1, av_), 'tole_rouillee', .1); [boulon(TL(-5.6+x,-9,2.6+z), av_, .28) for x, z in ((-1.2,-1.0), (1.2,1.0))]
    # bouche : fentes et anches derrière le clapet
    plaque('Ouverture_bouche', [rectangle(11.4,3.6,.8)], .3, base3(TL(1,-8.75,-5.6), TR@X1, av_), 'trou', 0)
    for x in np.linspace(-3.6, 5.6, 8): bloc('Anche', TF@T4(x,-9,-5.6), .55, .45, 3.2, LAI, .1)
    # joue gauche : pièce rapportée d'une tôle de réclame
    Fj = base3(TL(9.95,-1,-.6), TR@V3((0,1,0)), TR@X1); plaque('Piece_joue', [[(-5.6,-6), (5.8,-5.4), (6.2,3), (1.5,5.8), (-5,4.6)]], .45, Fj, 'tole_rouillee', .1); riv([Fj@V3((x,y,.25)) for x, y in ((-4.8,-5), (0,-4.7), (4.8,-4.4), (5.2,2.4), (1.2,4.7), (-4.2,3.7), (-5,-.6))], [TR@X1]*7, .42, 'acier')
    mot('III', base3(TL(10.25,-.6,0), TR@V3((0,1,0)), TR@X1), 3.6, 'peinture_creme')
    # tempe droite : peigne d'écoute dans son boîtier
    boite('Peigne_boite', (-10.4,1,.5), (1.6,8.6,8), LAM, .3, TF)
    for i, z in enumerate(np.linspace(-2.6, 3.6, 7)): boite('Lamelle', (-11.5,1,z), (1.2,7.4-.6*i,.42), 'acier_poli', .1, TF)
    for y in (-2.6, 4.6):
        for z in (-2.8, 3.8): riv([TL(-11.25,y,z)], [TR@V3((-1,0,0))], .36, 'acier')
    # cinq évents de chemise d'eau sur le couvercle (K-T02)
    for i, (x, y, h) in enumerate(((-6,3,3.6), (-3,5,4.4), (0.4,5.6,3.2), (3.8,5,4.8), (6.8,3,2.6))):
        tour('Event', [(1.1,-.4), (1.1,.5), (.55,1), (.55,h), (1.0,h+.9), (.6,h+.9), (0,h+.3)], repere(TL(x,y,9.2), up_+TR@V3((x*.04, .06, 0))), 'cuivre' if i % 2 else LAI, 10)
    tuyau('Collecteur', [TL(-6,3,9.7), TL(-3,5,9.7), TL(.4,5.6,9.7), TL(3.8,5,9.7), TL(6.8,3,9.7)], .5, 'cuivre', lisse=False, n=6)
    # nuque : trappe de cames et clef
    plaque('Trappe', [rectangle(12,10,1), cercle(0,0,1.2,8)], .6, base3(TL(0,9.1,0), TR@V3((-1,0,0)), TR@UY), LAM, .15); riv([TL(x,9.45,z) for x in (-5,5) for z in (-4,4)], [TR@UY]*4, .45, 'acier'); bar('Carre_remontage', TL(0,8.5,0), TL(0,10.4,0), .8, 'acier', 4)
    VAP_T = TL(3.8,5,15)
VOL = pivot('volet', TL(1.8,-9.4,7.2), TETE, x=TR@X1)
with pris(VOL):
    # visière de tôle : un demi-capot qui coiffe la lentille
    a_ = np.linspace(-1.25, 1.25, 9); V = []
    for e in (0, .45):
        for dy, z_, rr in ((0, 7.2, 1), (-4.6, 6.6, 1), (-7.6, 4.6, 1)): V += [TL(1.8+6.3*math.sin(t), -9.4+dy-.0, z_-(1-math.cos(t))*(2.6 if dy == 0 else 4.2)+e) for t in a_]
    n_ = 9; F_ = [[i*n_+j, i*n_+j+1, (i+1)*n_+j+1, (i+1)*n_+j] for i in (0,1) for j in range(n_-1)]; F_ += [[27+v for v in f[::-1]] for f in F_]; bd = list(range(9))+[17, 26]+list(range(25,17,-1))+[18, 9]; F_ += [[a, 27+a, 27+b, b] for a, b in zip(bd, bd[1:]+bd[:1])]
    solide('Volet', V, F_, FER, 35.)
    tuyau('Jonc_volet', [TL(1.8+6.3*math.sin(t), -17, 4.8-(1-math.cos(t))*4.2) for t in a_], .4, 'bronze', lisse=False, n=5)
    for t in (-.8,0,.8): riv([TL(1.8+6.3*math.sin(t), -12.6, 7.15-(1-math.cos(t))*3.6)], [up_], .42, 'acier')
    bar('Manchon', TL(-2.6,-9.4,7.2), TL(6.2,-9.4,7.2), .85, FER, 8)
MACH = pivot('machoire', TL(1,-9.6,-7.9), TETE, x=TR@X1)
with pris(MACH):
    plaque('Clapet', [rectangle(12.8,4.6,1.4)]+[rectangle(.9,2.6,.4,x,.3) for x in (-4,-2,0,2,4)], .6, base3(TL(1,-10.3,-6.0), TR@X1, av_), LAM, .15)
    bar('Charniere_clapet', TL(-6,-9.8,-8.2), TL(8,-9.8,-8.2), .55, 'acier', 8); [boulon(TL(x,-10.6,-7.4), av_, .3) for x in (-4.6,6.6)]

# ================ taille : échine à nu, deux vérins de dos, bassin en joug
with pris(TAI):
    for i, (y, z) in enumerate(((5.6,103), (5.2,108.6), (4.4,114))):
        bloc('Vertebre', T4(0,y,z), 6, 5.6, 3.9, 'fonte', .6); bar('Axe_vertebre', (-5.2,y,z+2.7), (5.2,y,z+2.7), .85, 'acier_poli', 8)
        for s in (1,-1): bloc('Oreille_vertebre', T4(s*4.6,y,z+.6), 1., 4, 5.4, LAM, .25); boulon((s*5.15,y,z), (s,0,0), .4)
        bar('Goupille', (0,y+2.4,z), (0,y+5.2,z-.6), .7, FER, 6)
    bloc('Vertebre_haute', T4(0,3.8,117.6), 7, 6.4, 3.4, 'fonte', .6); bar('Axe_taille', (-5,5,103), (5,5,103), 1.3, 'acier', 8)
for s in H:
    cyl((s*8.6,7.5,97.5), (s*9,8.4,120.5), 4, 1.9, .34, (BAS, CAGE), huile=(s,.3,0))
    with pris(CAGE): bloc('Ferrure_dos', T4(s*7.6,7.4,121), 4.6, 4.4, 3, FER, .4)
    with pris(BAS): bloc('Ferrure_reins', T4(s*8,6.6,96.6), 4.4, 4.6, 3.4, FER, .4)
with pris(BAS):
    bande('Ceinture', [(14.5*math.sin(a), 2-9*math.cos(a), 96) for a in np.linspace(-math.pi, math.pi, 29)], 4.2, 1.1, FER, UZ)
    riv([(15.1*math.sin(a), 2-9.6*math.cos(a), 96) for a in np.linspace(-2.9, 2.9, 19)], [V3((math.sin(a), -math.cos(a)*1.6, 0)).normalized() for a in np.linspace(-2.9, 2.9, 19)], .48, 'bronze')
    bloc('Platine_bassin', T4(0,3,94), 24, 10, 3.4, 'fonte', .8); bloc('Bloc_bassin', T4(0,3,99), 8, 8.4, 9, FER, 1.)
    art((0,3,89), UX, 2.6, 8, 'bronze', 12, False, 3); bloc('Chape_bas', T4(0,3,91.6), 6, 5, 3.4, FER, .5)
    for s in H: plaque('Flasque_hanche', [[(-4.6,4), (-5.2,-2.6), (-2.4,-5.4), (2.4,-5.4), (5.2,-2.6), (4.6,4)]], 1.2, base3((s*6.6,3,91), UY, UX), FER, .25); boulon((s*6,0,94), (s,0,0), .4)
    # multiplicateur de bassin : volant et train à la vue, sur la ceinture
    Gv = repere((-4.6,-9.4,93), -UY); dent('Volant_30', .2, 30, .8, Gv, LAI, -.5*12/30, trou=.7, bras=5); Gp, ph = engrener(Gv, .2, 30, 12, rad(6)); dent('Volant_12', .2, 12, 1.1, Gp@Matrix.Rotation(ph, 4, 'Z'), 'acier', .5, trou=.35)
    fly = tour('Volant_inertie', [(2.4,-.7), (3.2,-.7), (3.2,.7), (2.4,.7), (2.4,-.7)], Gp@T4(0,0,1.4), 'fonte', 18); piv = rotor(fly, .5)
    with pris(piv):
        for a in (0, 1.57): bar('Rayon_volant', (Gp@T4(0,0,1.4))@V3((2.6*math.cos(a), 2.6*math.sin(a), 0)), (Gp@T4(0,0,1.4))@V3((-2.6*math.cos(a), -2.6*math.sin(a), 0)), .35, 'fonte', 5)
    for g, l_ in ((Gv, 1.2), (Gp, 2.6)): c = g.translation; bar('Arbre', (c.x,-6,c.z), (c.x,-9.4-l_,c.z), .45, 'acier_poli', 8); tour('Palier', [(1.3,0), (1.3,.8), (.8,1.6), (.5,1.6)], repere((c.x,-6.8,c.z), -UY), 'bronze', 8)
    bloc('Platine_volant', T4(-1.6,-6.8,93), 12, 1, 4, 'fonte', .25)
    # batterie 24 V sur les reins, côté gauche
    BA = V3((4.5,15.5,100)); bloc('Batterie', T4(BA), 13, 8.4, 14, FER, .6); bloc('Couvercle_bat', T4(BA+UZ*7.6), 14, 9.2, 1.6, 'fonte', .4)
    for z in (-3.6, 2.6): bloc('Feuillard', T4(BA+UZ*z), 13.7, 9, 1.3, LAM, .2)
    for x in (-3.6, 0, 3.6): bloc('Ouie_bat', T4(BA+V3((x,4.3,-.5))), 1.3, .5, 4.4, 'trou', .1)
    riv([BA+V3((x,4.6,z)) for x in (-5.6,5.6) for z in (-3.6,2.6)], [UY]*4, .45, 'acier')
    for s, m in ((-1,'peinture_rouge'), (1,'cuivre')): tour('Borne', [(1.1,-.2), (1.1,1), (.6,1.3), (.6,2.4), (0,2.4)], repere(BA+V3((s*3.6,0,8.2)), UZ), m, 8)
    bar('Support_bat', (3,8,97), (4,12,96), 1.4, FER, 6); bar('Support_bat', (8,8,97), (7,12,96), 1.4, FER, 6)
    flex([BA+V3((-3.6,0,10)), (1,14,113), (3.6,11,116), (2.4,8,119)], .5); flex([BA+V3((3.6,0,10)), (10,13,112), (11,10,103), (9,5,96)], .5, 'cuivre')
    # burette à la ceinture, sur sa chaînette
    tuyau('Chainette', [(-13.6,-2,95), (-17,-4,94), (-17.6,-4.4,90.4)], .22, 'acier', lisse=False, n=4)
    F = repere((-17.6,-4.4,82.5), UZ); tour('Burette', [(0,0), (2.7,0), (2.9,.6), (2.7,4.4), (1,6.8), (.5,7.4), (.35,8.6), (0,8.6)], F, 'cuivre', 12); tuyau('Bec', [F@V3((0,0,7.6)), F@V3((-1.6,-.6,10.4)), F@V3((-4.4,-1.4,11.4))], .28, 'cuivre', n=5); tuyau('Anse', [F@V3((2.4,0,5)), F@V3((3.8,0,3.4)), F@V3((2.7,0,1.2))], .3, LAI, n=5)
    # tablier : une plaque de tôle pendue de travers devant la hanche droite
    for x in (-12.4,-7.6): tuyau('Anneau_tablier', [(x+1*math.cos(a), -7.4+.0, 94+1.5*math.sin(a)) for a in np.linspace(0, 6.6, 9)], .28, 'acier', lisse=False, n=4)
    Ft = base3((-10.4,-8.2,85), V3((1,.25,.05)), V3((-.3,-1,.12))); plaque('Tablier', [[(-5,8), (5,8.4), (5.6,-6.6), (1.6,-9), (-4.4,-7.4)]], .5, Ft, 'tole_rouillee', .1); riv([Ft@V3((x,y,.3)) for x, y in ((-3.8,6.8), (3.8,7), (4.4,-5.6), (-3.4,-6), (0,-7.4))], [Ft.to_3x3()@UZ]*5, .5, 'acier')

# ---------------- remontoir de taille : le grand train de laiton à la vue, au flanc droit
with pris(TAI):
    G0 = base3((-12.6,-7.4,108), UX, -UY)
    dent('Taille_40', .4, 40, 1.3, G0, LAI, -.6*12/40, trou=1.3, bras=5)
    Gp, ph = engrener(G0, .4, 40, 12, rad(-18)); dent('Taille_12', .4, 12, 1.8, Gp@Matrix.Rotation(ph, 4, 'Z'), 'acier', .6, trou=.7)
    Gi, ph = engrener(G0, .4, 40, 16, rad(236)); dent('Taille_16', .4, 16, 1.2, Gi@Matrix.Rotation(ph, 4, 'Z'), 'bronze', .6*12/16, trou=.8)
    tour('Jante_taille', [(5.6,.6), (6.5,.75), (6.5,1.05), (5.6,1.2), (5.6,.6)], G0, LAM, 28)
    for g, r_, t_ in ((G0, 2.1, 1.4), (Gp, 1.4, .8), (Gi, 1.4, .9)):
        c = g.translation; bar('Arbre_taille', (c.x,-3.6,c.z), (c.x,-9.3,c.z), t_, 'acier_poli', 8); boulon(V3((c.x,-9.2,c.z)), -UY, r_*.45)
        tour('Palier_taille', [(r_,0), (r_,1.4), (r_*.7,2.2), (r_*.45,2.2)], repere((c.x,-3.8,c.z), -UY), 'bronze', 10)
        bande('Bras_platine', [(c.x,-4.0,c.z), (c.x*.55,-2.4,(c.z+108)/2), (-1.5,3.6,108.5)], 2.6, 1., FER, UZ)
    bande('Entretoise_platine', [(G0.translation.x,-4.2,108), (Gp.translation.x,-4.2,Gp.translation.z), ], 2.2, .8, FER, UY)
    bande('Entretoise_platine', [(G0.translation.x,-4.2,108), (Gi.translation.x,-4.2,Gi.translation.z), ], 2.2, .8, FER, UY)
    c = Gp.translation; tour('Moteur_taille', [(0,0), (2.6,0), (3,.5), (3,4.6), (2.4,5.2), (0,5.6)], repere((c.x,-4.2,c.z), UY), LAM, 12)
    flex([(c.x,1.2,c.z), (c.x+1,6,c.z-3), (-4,11,100), (-3.6,9,95.6)], .7, 'cuivre')

# ================ jambes : tringles, vérins, roue de genou ; la gauche est éclissée
for s in H:
    h, k, a = H[s], K[s], A[s]; o = s*1.
    with pris(BAS): art(h, UX, 4.2, 9, FER, 12, False)
    with pris(CUI[s]):
        longeron(h, k, UX, 3.8, 3.4, 1.1, o*3.6, FER, 3); bar('Tube_cuisse', h+V3((-o*2,.6,-2)), k+V3((-o*2,.6,2)), 1.5, 'acier', 10)
        for q in (.2, .78): bar('Entretoise', h.lerp(k, q)+V3((-o*3,.3,0)), h.lerp(k, q)+V3((o*3.8,.3,0)), 1, 'fonte', 6); boulon(h.lerp(k, q)+V3((o*3.85,.3,0)), (o,0,0), .45)
        for q in np.linspace(.1,.9,7): riv([h.lerp(k, q)+V3((o*4.12,2.6,0))], [V3((o,0,0))], .35, 'bronze')
        cond([h+V3((-o*1.4,-3.6,-4)), h.lerp(k, .5)+V3((-o*1.4,-4.6,0)), k+V3((-o*1.4,-4.2,5))], .55, coude=4)
        art(k, UX, 3.7, 9.4, FER, 12)
        PIG[('g',s)] = pivot(f'pignon_genou_{s}', k+V3((o*5.6,0,5.6)), CUI[s]); Fg = base3(k+V3((o*5.6,0,0)), UY, UX); G, ph = engrener(Fg, .4, 16, 12, 0.); bar('Arbre_genou', k+V3((o*3.6,0,5.6)), k+V3((o*7,0,5.6)), .55, 'acier_poli', 8)
        with pris(PIG[('g',s)]): dent('Pignon_genou', .4, 12, 1.2, G@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=.6); tour('Ecrou_pignon', [(1,0), (1,.6), (0,.8)], repere(G.translation+V3((o*.6,0,0)), (o,0,0)), LAI, 6)
    with pris(TIB[s]):
        dent('Roue_genou', .4, 16, 1.0, Fg, LAI, trou=.8, bras=4); bar('Moyeu_roue', k+V3((o*4,0,0)), k+V3((o*6.4,0,0)), 1.2, 'acier', 8)
        for dx in (-1,1): bar('Tige_jambe', k+V3((dx*2.5,.4,-2)), a+V3((dx*2.2,0,2)), 1.15, FER, 8)
        for q in (.2, .5, .86): p = k.lerp(a, q); bloc('Traverse', T4(p+V3((0,.3,0))), 7.4, 3, 1.8, 'fonte', .35); [boulon(p+V3((dx*2.4,-1.3,0)), -UY, .36) for dx in (-1,1)]
        tuyau('Tringle_cheville', [k+V3((0,-3.6,-3)), k.lerp(a, .5)+V3((0,-2.2,0)), a+V3((0,-3.4,3))], .5, 'acier_poli', lisse=False, n=6)
        bloc('Chape_tringle', T4(k+V3((0,-2,-3))), 6, 3.8, 1.6, FER, .3); bloc('Chape_tringle', T4(a+V3((0,-1.9,3))), 6, 3.8, 1.6, FER, .3)
        flex([k+V3((-o*1.4,-4.4,4)), k+V3((-o*3.8,-5,-4)), k.lerp(a, .4)+V3((-o*3.6,-1,0)), a+V3((-o*1.6,-2.6,5))], .6)
        bloc('Manivelle_genou', T4(k+V3((0,3.8,-4))), 3, 5, 2.4, 'acier', .3); bloc('Chape_genou', T4(k+V3((0,2,-3.6))), 6, 3, 2.2, FER, .3)
        # genouillère : une écaille de fer, la seule tôle de la jambe
        loft('Genouillere', [[V3((k.x+rx*math.sin(t), k.y-ry*math.cos(t), k.z+z)) for t in np.linspace(-1.15,1.15,7)]+[V3((k.x+(rx-.6)*math.sin(t), k.y-(ry-.6)*math.cos(t), k.z+z)) for t in np.linspace(1.15,-1.15,7)] for z, rx, ry in ((5.4,3.4,4.2), (1.5,4.9,5.4), (-3,4.6,5), (-6,3.2,4.0))], 'tole_rouillee' if s > 0 else FER, 35.)
        for dx in (-1,1): boulon(k+V3((dx*3.2,-3.85,-1)), (dx*.6,-.8,0), .42)
    cyl(h+V3((0,7.6,-9)), k+V3((0,5.6,-4.6)), 4.2, 1.9, .34, (CUI[s], TIB[s]), huile=(0,1,0)); cyl((s*11,10,95), h.lerp(k, .55)+V3((0,4.6,0)), 3.6, 1.7, .28, (BAS, CUI[s]), huile=(s,.4,0))
    with pris(CUI[s]): bloc('Ferrure', T4(h+V3((0,4.6,-9))), 5.6, 6.6, 2.4, FER, .4); bloc('Patte_verin', T4(h.lerp(k, .55)+V3((0,3,0))), 4.4, 4, 2.4, FER, .4)
    with pris(BAS): bloc('Ferrure_bassin', T4(s*11,8.4,95.4), 3.8, 5, 3, FER, .4)
    with pris(PIED[s]):
        art(a, UX, 2.9, 8.6, LAM, 12, False, 3)
        for dx in (-1,1): plaque('Joue_cheville', [[(-3.4,1.6), (-5.2,-8), (5.4,-8), (3,1.6)]], .9, base3(a+V3((dx*3.4,0,0)), UY, UX), FER, .2); boulon(a+V3((dx*3.9,0,-6)), (dx,0,0), .45)
        x0 = s*14
        if s < 0:                  # pied d'origine : semelle plate et deux orteils de fer
            plaque('Semelle', [[(x0-5,11), (x0+5,11), (x0+5.6,-6), (x0+3.4,-9), (x0-3.4,-9), (x0-5.6,-6)]], 1.8, T4(0,0,.9), FER, .35)
            for dx in (-2.9, 2.9): loft('Orteil', [anneau((x0+dx*(1+.06*(-y-8.4)),y,z), UX, UZ, w, hh, 3, 8) for y, z, w, hh in ((-8.4,1.5,4.6,3), (-12,1.3,4.4,2.6), (-15.6,.8,3.2,1.6), (-17,.5,1.6,1.0))], FER); bar('Axe_orteil', (x0+dx-2.3,-9,1.8), (x0+dx+2.3,-9,1.8), .65, 'acier', 8)
        else:                      # greffe : un sabot plus lourd, d'une autre coulée, avec sa cale
            loft('Sabot', [anneau((x0,y,1.4+hh/2), UX, UZ, w, hh, e, 14) for y, w, hh, e in ((10.6,7,3,2.6), (9.6,10,4.4,3), (-3,11.4,5.2,3.2), (-11,11.6,4,3), (-15,9,2.4,2.6))], 'fonte'); plaque('Cale', [[(x0-5.4,10.4), (x0+5.4,10.4), (x0+5.6,-13), (x0-5.6,-13)]], 1.6, T4(0,0,.8), 'tole_rouillee', .25)
            bande('Frette_sabot', [(x0-5.9,-7,1.5), (x0-5.9,-7,4.6), (x0-2.6,-7,6.4), (x0+2.6,-7,6.4), (x0+5.9,-7,4.6), (x0+5.9,-7,1.5)], 2, .7, LAM, UY)
        boite('Cou_de_pied', (x0,.6,4), (6,9,4.4), FER, .6)
        riv([V3((x0+dx,y,z)) for dx, y, z in ((-3.6,8,1.9), (3.6,8,1.9), (-3.6,-5,1.9), (3.6,-5,1.9))] if s < 0 else [V3((x0+dx,y,6.0)) for dx, y in ((-2.2,3), (2.2,3), (-2.2,-10), (2.2,-10))], [UZ]*4, .6, 'acier')
        boudin(a+V3((0,6,-8.4)), a+V3((0,5.6,3.6)), 1.5, .34, 5)
    with pris(TIB[s]): bloc('Butee', T4(a+V3((0,4,4))), 4, 6.4, 1.6, FER, .3)
# éclisse de la jambe gauche : deux fers plats d'une autre série, trois colliers, des boulons dépareillés
with pris(TIB[1]):
    k, a = K[1], A[1]
    for dy, x in ((-3.2, 4.6), (2.6, 4.6)): bande('Eclisse', [k.lerp(a, .1)+V3((x,dy,0)), k.lerp(a, .5)+V3((x+.5,dy,0)), k.lerp(a, .93)+V3((x,dy,0))], 2.1, .8, 'acier', UY)
    for q in (.16, .48, .84):
        p = k.lerp(a, q); bande('Collier_eclisse', [p+V3((x,y,0)) for x, y in ((5.2,-4), (-4.2,-3.4), (-4.2,3.2), (5.2,3.6), (5.2,-4))], 1.6, .6, 'tole_rouillee', UZ)
        for dy in (-3.2, 2.6): boulon(p+V3((5.6,dy,0)), (1,0,0), .55 if q != .48 else .4)

# ================ bras : le droit d'origine, le gauche repris d'une série rouge, plus court
for s in H:
    p0, e, w = S[s], E[s], W[s]; o = s*1.
    with pris(BRAS[s]):
        tour('Rotule', [(0,-4.2), (3.2,-4), (4.6,-2.4), (4.6,2.4), (3.2,4), (0,4.2)], repere(p0, UX), 'bronze', 14); riv([p0+V3((o*4.1,2*math.cos(t),2*math.sin(t))) for t in np.arange(5)*1.2566], [V3((o,0,0))]*5, .45, 'acier')
        longeron(p0, e, UX, 3.6, 3.1, 1.0, o*3.2, FER, 3); bar('Tube_bras', p0+V3((-o*1.6,1,-3)), e+V3((-o*1.6,.8,2)), 1.35, 'acier', 10)
        for q in (.3, .72): bar('Entretoise', p0.lerp(e, q)+V3((-o*2.6,.5,0)), p0.lerp(e, q)+V3((o*3.4,.5,0)), .9, 'fonte', 6); boulon(p0.lerp(e, q)+V3((o*3.45,.5,0)), (o,0,0), .42)
        riv([p0.lerp(e, q)+V3((o*3.68,2.4,0)) for q in np.linspace(.14,.86,6)], [V3((o,0,0))]*6, .32, 'bronze')
        art(e, UX, 3.3, 8.6, FER, 12)
        flex([p0+V3((-o*2,4.4,-2)), p0+V3((-o*3.6,6,-14)), e+V3((-o*3.4,4.6,8)), e+V3((-o*3.8,.8,-2))], .7, 'bitume')
        PIG[('c',s)] = pivot(f'pignon_coude_{s}', e+V3((o*5,0,5.6)), BRAS[s]); Fe = base3(e+V3((o*5,0,0)), UY, UX); G, ph = engrener(Fe, .4, 16, 12, 0.); bar('Arbre_coude', e+V3((o*3,0,5.6)), e+V3((o*6.4,0,5.6)), .5, 'acier_poli', 8)
        with pris(PIG[('c',s)]): dent('Pignon_coude', .4, 12, 1.1, G@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=.55)
    cyl(p0+V3((0,-3.8,-5)), e.lerp(w, .2)+V3((0,-4,0)), 3.6, 1.6, .34, (BRAS[s], AVB[s]), huile=(o,-.4,0))
    with pris(BRAS[s]): bloc('Ferrure_biceps', T4(p0+V3((0,-2,-5))), 5, 4.4, 2.2, FER, .35)
    av = lambda t, d=(0,0,0): e.lerp(w, t)+V3(d); axe = (w-e).normalized()
    with pris(AVB[s]):
        dent('Roue_coude', .4, 16, .9, Fe, LAI, trou=.8, bras=4); bar('Moyeu_roue', e+V3((o*3.6,0,0)), e+V3((o*5.8,0,0)), 1.1, 'acier', 8)
        bloc('Manivelle_coude', base3(av(.2,(0,-2.4,0)), UX, -axe), 3, 4.2, 2.6, 'acier', .3)
        if s < 0:
            for dx in (-1,1): bar('Tige_avb', av(.02,(dx*2.2,.6,0)), av(.97,(dx*1.7,.3,0)), .95, FER, 8)
            for q in (.3, .62, .9): bloc('Traverse_avb', base3(av(q), UX, -axe), 6.4, 3, 1.6, 'fonte', .3); [boulon(av(q,(dx*3.2,0,0)), (dx,0,0), .36) for dx in (-1,1)]
            for dy, m in ((-2.3, LAM), (2.6, 'cuivre')): tour('Moteur_poignet', [(0,0), (1.3,0), (1.6,.4), (1.6,6), (1.3,6.4), (.6,6.5), (0,7)], repere(av(.3,(0,dy,0)), axe), m, 10)
            for dx in (-1,1): tuyau('Cable_main', [av(.55,(dx*.8,-2.2,0)), av(.85,(dx*1.2,-2.6,0)), w+V3((dx*1.4,-1.6,-2))], .22, 'acier_poli', lisse=False, n=4)
        else:
            tour('Bride_greffe', [(4.4,0), (4.8,.4), (4.8,1.8), (4.4,2.2), (2,2.2)], repere(av(.17), axe), LAM, 16); riv([repere(av(.17), axe)@V3((4.3*math.cos(t), 4.3*math.sin(t), 2.3)) for t in np.arange(8)*.785], [axe]*8, .42, 'acier')
            Fm = repere(av(.24), axe); L = (w-e).length*.74; tour('Manchon_rouge', [(2,0), (4.4,0), (5.2,1.2), (5.0,L*.55), (4.2,L-1), (3.8,L), (2,L)], Fm, 'peinture_rouge', 16)
            for q in (.14, .6, .9): r_ = float(np.interp(q*L, [0,1.2,L*.55,L-1,L], [4.4,5.2,5.0,4.2,3.8])); tour('Cerclage', [(r_-.1,-.7), (r_+.45,-.55), (r_+.45,.55), (r_-.1,.7)], Fm@T4(0,0,q*L), FER, 16); riv([Fm@V3(((r_+.45)*math.cos(t), (r_+.45)*math.sin(t), q*L)) for t in np.arange(7)*.9+2.4], [Fm.to_3x3()@V3((math.cos(t), math.sin(t), 0)) for t in np.arange(7)*.9+2.4], .34, 'bronze')
            n_ = V3((.25,-1,0)); n_ = (n_-axe*n_.dot(axe)).normalized(); Fn = base3(av(.55)+n_*5.15, (-axe).cross(n_), n_); plaque('Matricule_greffe', [rectangle(5.6,3,.4)], .4, Fn, LAM, .08); mot('V-0377', Fn@T4(0,.35,.22), 1.25); mot('REPRIS', Fn@T4(0,-.85,.22), .9)
            for t, q, r_ in ((-.9,.3,1.3), (-2.2,.72,.9), (.2,.82,.7)): c_ = Fm.to_3x3()@V3((math.cos(t), math.sin(t), 0)); plaque('Ecaille_greffe', [[(r_*1.6*math.cos(j*1.05)*(1+.4*math.sin(j*3.1)), r_*math.sin(j*1.05)) for j in range(6)]], .14, repere(Fm@V3((0,0,q*L))+c_*(5.02 if q < .7 else 4.72), c_), 'tole_rouillee', 0)
        tour('Bague_poignet', [(2,-1.6), (3,-1.3), (3,.6), (2.3,1), (0,1)], repere(w-axe*.8, axe), LAI, 14); art(w, UX, 1.7, 6.2, FER, 8, False, 2)
    # mains : paume étroite, trois doigts à réas et un pouce ; la greffe a la sienne, courte et épaisse
    gros = 1.3 if s > 0 else 1.
    with pris(MAIN[s]):
        loft('Paume', [anneau(w+V3((0,0,-z)), UX, UY, a_*(gros if s < 0 else 1.15), b_*(1 if s < 0 else 1.12), 3.2, 10) for z, a_, b_ in ((.8,2.6,3.6), (3,3,7), (6.6,2.8,8.2), (8,2.1,7.8))], FER)
        plaque('Dos_main', [rectangle(5.4,5,1)], .5, base3(w+V3((o*(1.55 if s < 0 else 1.75),0,-4.4)), UY, UX*o), LAM if s < 0 else 'peinture_rouge', .12); [boulon(w+V3((o*(1.8 if s < 0 else 2.0),dy,-4.4+dz)), (o,0,0), .28) for dy, dz in ((-1.8,1.6), (1.8,-1.6))]
        bar('Arbre_jointures', w+V3((0,-4.6,-8.4)), w+V3((0,4.6,-8.4)), .55, 'acier', 7)
    for j in range(3):
        y = -3.0+3.0*j; c0 = w+V3((0,y,-8.6)); l1, l2 = ((5.2,5.6,4.8)[j], (5,5.4,4.4)[j]) if s < 0 else (4.2, 3.6); c1 = c0+V3((0,0,-l1)); D0 = pivot(f'doigt_{s}_{j}', c0, MAIN[s]); D1 = pivot(f'phalange_{s}_{j}', c1, D0); DOI[s].append((D0, D1))
        with pris(D0): tour('Rea', [(1.25,-.85), (1.25,-.4), (.95,0), (1.25,.4), (1.25,.85)], repere(c0, UX), LAI, 9); loft('Phalange', [anneau(c0+V3((0,0,-z)), UX, UY, a_*gros, a_*gros, 3, 8) for z, a_ in ((.8,1.7), (l1*.55,1.55), (l1-.3,1.35))], 'acier' if s < 0 else FER)
        with pris(D1): tour('Galet', [(0,-1.05), (.9,-1.05), (.9,1.05), (0,1.05)], repere(c1, UX), 'bronze', 8); loft('Phalange_bout', [anneau(c1+V3((-o*b,0,-z)), UX, UY, a_*gros, a_*gros, 2.8, 8) for z, a_, b in ((.6,1.55,0), (l2*.6,1.45,.3), (l2*.9,1.1,1.0), (l2,.55,1.4))], 'acier_poli' if s < 0 else 'fonte')
    c0 = w+V3((-o*1.4,-3.8,-3.4)); dp = V3((-o*.55,-.5,-.67)).normalized(); c1 = c0+dp*4.4; PC = pivot(f'pouce_{s}', c0, MAIN[s]); ap = dp.cross(UX).normalized(); bp = dp.cross(ap)
    with pris(PC):
        tour('Rea_pouce', [(0,-1.1), (1.4,-1.1), (1.4,1.1), (0,1.1)], repere(c0, bp), LAI, 9); loft('Pouce', [anneau(c0+dp*z, ap, bp, a_*gros, a_*gros, 3, 8) for z, a_ in ((.6,2.0), (2.6,1.8), (4.2,1.5))], 'acier' if s < 0 else FER); tour('Galet', [(0,-1), (.95,-1), (.95,1), (0,1)], repere(c1, bp), 'bronze', 8)
        dp2 = (dp+V3((o*.2,-.1,-.7))).normalized(); loft('Pouce_bout', [anneau(c1+dp2*z, ap, bp, a_*gros, a_*gros, 2.8, 8) for z, a_ in ((.4,1.6), (2.6,1.4), (3.6,.6))], 'acier_poli' if s < 0 else 'fonte')
    DOI[s].append((PC, None))
# capot d'épaule : il ne reste que celui de droite
with pris(BRAS[-1]):
    p0 = S[-1]
    for i, (dz, r0, mat) in enumerate(((0, 7.0, FER), (-3.8, 6.6, 'tole_rouillee'))):
        M = [[V3((p0.x-rr*math.sin(f)*.92+1.2, p0.y+rr*math.cos(t)*math.cos(f)*0+rr*1.0*math.sin(t)*1., p0.z+dz+rr*math.cos(t)*math.cos(f*.6)*.95)) for t in np.linspace(-1.15,1.15,9)] for f, rr in ((-.1, r0*.8), (.45, r0), (1.0, r0+.3), (1.45, r0+.1))]
        nl = [p for row in M for p in row]; V = nl+[p+V3((.35,0,-.45)) for p in nl]; F_ = [[r*9+j, r*9+j+1, (r+1)*9+j+1, (r+1)*9+j] for r in range(3) for j in range(8)]; F_ += [[36+v for v in f[::-1]] for f in F_]; bd = list(range(9))+[17,26,35]+list(range(34,26,-1))+[18,9]; F_ += [[a_, 36+a_, 36+b_, b_] for a_, b_ in zip(bd, bd[1:]+bd[:1])]
        solide('Capot_epaule', V, F_, mat, 40.); tuyau('Jonc_epaule', M[-1], .42, LAM if i == 0 else FER, lisse=False, n=5); riv([M[2][j]+V3((-.12,0,.1)) for j in (1,3,5,7)], [(M[2][j]-p0).normalized() for j in (1,3,5,7)], .5, 'bronze')
    bar('Patte_capot', p0, p0+V3((0,0,6.8)), 1.2, FER, 8)

# ================ ce qui raconte : mention de propriété, matricule, plombs, livret, réparations de fortune
def plaquette(p, n, lignes, w, h, mat=LAM, haut=UZ, r=.3):
    F = base3(p, V3(haut).cross(V3(n)), n); plaque('Plaquette', [rectangle(w, h, .3)], .4, F, mat, .08)
    for y, t, hh in lignes: mot(t, F@T4(0, y, .23), hh)
    for sx in (-1, 1): boulon(F@V3((sx*(w/2-.55), 0, .2)), n, r)
    return F
def plomb(p, n): tour('Plomb', [(0,-.2), (.85,-.2), (.85,.25), (.55,.45), (0,.4)], repere(p, n), 'fonte', 10); tour('Coeur_plomb', [(.35,.4), (.3,.55), (0,.55)], repere(p, n), LAI, 8)
with pris(CAGE):
    n = nf(6); plaquette(plastron(6.1, 28)+n*.12, n, [(.55,'PROPRIÉTÉ DE',1.05), (-.68,'LA FONDERIE',1.05)], 11.4, 3.0)
    p = Fd@V3((10.2,-6.2,.9)); plomb(Fd@V3((9.6,-9.4,.1)), n); tuyau('Fil_plomb', [p, Fd@V3((11,-7.8,.7)), Fd@V3((9.6,-9.4,.35))], .1, 'acier', lisse=False, n=4)
with pris(TETE):
    plaquette(TL(2.4,-9.25,8.5), av_, [(0,'III-2958',1.05)], 8.4, 1.5, r=.25)
    tuyau('Fil_oeil', [TL(-6.6,-8.8,6), TL(-4.6,-10.5,2), OP+TR@V3((-5.6,-.2,-1.4))], .24, 'cuivre', n=5)
with pris(BAS):
    tuyau('Chainette_livret', [(13.6,-1,95), (16.8,-3,95.6), (18.2,-4.4,93), (18.2,-4.6,89.6)], .22, 'acier', lisse=False, n=4)
    boite('Livret', (18.2,-4.6,85), (1.6,6.6,9.4), 'fer_blanc', .3); boite('Dos_livret', (18.2,-8,85), (2,1,9.6), 'peinture_rouge', .2); Fl = base3((19.05,-4.4,86), UY, UX); mot('LIVRET', Fl@T4(0,1.2,0), 1.35); mot('III-2958', Fl@T4(0,-1.4,0), 1.0)
    for dy, dz in ((-2.4,3.6), (2.4,3.6), (-2.4,-3.6), (2.4,-3.6)): riv([V3((19.0,-4.6+dy,85+dz))], [UX], .34, 'bronze')
with pris(BRAS[1]):                                   # fêlure du tube reprise au fil de fer
    d0 = E[1]-S[1]; a0 = S[1]+V3((-1.6,1,-3)); b0 = E[1]+V3((-1.6,.8,2)); boudin(a0.lerp(b0,.42), a0.lerp(b0,.62), 1.55, .26, 9, 'acier')
with pris(PIED[-1]):
    riv([V3((-14+x,y,1.85)) for x, y in ((-4.2,10), (0,10.2), (4.2,10), (-4.6,3), (4.6,3), (-4.8,-4.6), (4.8,-4.6))], [UZ]*7, .5, 'bronze')
with pris(PIED[1]):
    riv([V3((14+x,y,1.65)) for x, y in ((-4.4,9), (4.4,9), (-4.8,3), (4.8,3), (-4.8,-4), (4.8,-4), (-4.6,-11.6), (4.6,-11.6), (0,-12.4))], [UZ]*9, .55, 'bronze')
for s in H:
    with pris(CUI[s]):
        for q in (.3, .72): p = (H[s]+V3((-s*1.4,-3.6,-4))).lerp(K[s]+V3((-s*1.4,-4.2,5)), q); bar('Patte_conduite', p+V3((0,-.6,0)), p+V3((-s*.4,4,0)), .5, LAM, 8)
    if s < 0:
        with pris(AVB[s]):
            for q, ec in ((.08, 2.15), (.78, 1.8)):
                for dx in (-1,1): boulon(E[s].lerp(W[s], q)+V3((dx*ec,-.42,0)), -UY, .42)

# ================ ancres, lampes, émetteurs
ancre('regard', TL(1.8,-16,1), av_, parent=TETE)
for s, cote in ((1,'gauche'), (-1,'droite')): ancre('main', W[s]+V3((-s*1.5,-2,-10)), (-s,0,0), parent=MAIN[s], cote=cote)
ancre('prise_vapeur', PRISE, (-1,.35,0), parent=CAGE); ancre('prise_courant', (4.5,20,100), (0,1,0), parent=BAS); ancre('interaction', CL(.6,-14,7.6), (0,-1,0), parent=CAGE, action='lire la plaque de dette')
lampe(TL(1.8,-17,1), 6, (1.,.55,.18), 1.6, d=tuple(av_), angle=80, parent=TETE, groupe='signal')
vapeur(BOUCHE, (0,0,1), .35, .09, .6, 'fumee', .7, parent=CAGE); vapeur(SOUP, (.3,0,1), .25, .05, .9, 'vapeur', .12, parent=CAGE); vapeur(VAP_T, up_, .18, .03, .4, 'vapeur', .5, parent=TETE); vapeur(CL(-7,-2.5,3.6), (0,0,-1), .15, .02, .3, 'goutte', .3, parent=CAGE)

# ================ cycles
def ang(p): return (Matrix([list(r) for r in p['repos']]).inverted()@p.matrix_local).to_euler().x
def rouages():
    bpy.context.view_layer.update()
    for s in H:
        for cle, enfant in (('g', TIB[s]), ('c', AVB[s])):
            p = PIG[(cle,s)]; p.matrix_local = Matrix([list(r) for r in p['repos']])@Matrix.Rotation(-ang(enfant)*16/12, 4, 'X')
def jambes(bassin=(0,0,0)):
    placer(BAS, *bassin); bpy.context.view_layer.update()
    for s in H: patte(CUI[s], TIB[s], PIED[s], H[s], K[s], A[s], 0., 0., 0., appui=1., bassin=bassin)
def doigts(s, c, pouce=None):
    for D0, D1 in DOI[s]:
        if D1 is None: tourner(D0, y=s*(c*.4 if pouce is None else pouce))
        else: tourner(D0, y=s*c*.8); tourner(D1, y=s*c)
def bras(s, a=0., coude=0., ec=0., poignet=0.):
    """a : bras en avant (deg), coude : flexion, ec : écartement"""
    tourner(BRAS[s], x=-a, y=-s*ec); tourner(AVB[s], x=-coude); tourner(MAIN[s], x=-poignet)
def bras_vers(s, but, pole=None):
    """cinématique inverse : le poignet va au point monde but"""
    bpy.context.view_layer.update(); M = EPA[s].matrix_world@anim._repos_monde(EPA[s]).inverted(); S1 = M@S[s]; l1, l2 = (E[s]-S[s]).length, (W[s]-E[s]).length
    E1 = cinematique2(S1, but, l1, l2, pole or (s*.5,1,0)); d = V3(but)-S1; W1 = E1+(V3(but)-E1).normalized()*l2; orienter(BRAS[s], S[s], E[s], S1, E1); orienter(AVB[s], E[s], W[s], E1, W1)

def repos(t):
    r = onde(t); jambes((.7*onde(t,1,.1), 0, -.5-.5*r))
    tourner(TAI, x=1.2*r, z=1.5*onde(t,1,.3)); tourner(CAGE, x=1.4*onde(t,2), y=.8*onde(t,1,.6))
    g = max(0, onde(t,1,.2))**3
    tourner(COU, x=2*onde(t,1,.15), z=20*lisse01(.15,.3,t)-20*lisse01(.55,.68,t)); tourner(TETE, x=-2*g, y=3*onde(t,1,.4))
    tourner(VOL, x=-16*lisse01(.2,.26,t)+16*lisse01(.6,.66,t)+22*math.exp(-((t-.82)/.025)**2)); tourner(MACH, x=3*max(0,onde(t,3)))
    for s in H: bras(s, 2+2*onde(t,1,.1*s), 6+2*onde(t,2,.2), 0); doigts(s, 14+10*max(0,onde(t,2,.3*s)))
    rouages()
cycle('repos', 4.5, repos)
# marche : la jambe gauche (éclissée) porte moins longtemps, le bassin tombe dessus
AV = 64.; AP = {-1: .66, 1: .55}; PH = {-1: 0., 1: .54}
def jambe(s, t, foulee, leve, ap, d):
    """comme patte, mais la cheville monte assez pour que ni l'orteil ni le talon ne passent sous le sol"""
    u = t % 1.
    if u < ap: y = foulee*(u/ap-.5); z = 0.; r = 0.
    else: q = (u-ap)/(1-ap); y = foulee*(.5-q*q*(3-2*q)); z = leve*math.sin(math.pi*q)**.9; r = -15*math.sin(2*math.pi*q)
    c, sn = math.cos(rad(r)), math.sin(rad(r)); z = max(z, -10.-min(py*sn-10.*c for py in (-21.,7.)))
    A1 = A[s]+V3((0,y,z)); H1 = H[s]+d; K1 = cinematique2(H1, A1, (K[s]-H[s]).length, (A[s]-K[s]).length, (0,-1,0)); orienter(CUI[s], H[s], K[s], H1, K1); orienter(TIB[s], K[s], A[s], K1, A1)
    W0 = anim._repos_monde(PIED[s]); PIED[s].matrix_world = T4(A1-A[s])@T4(A[s])@Matrix.Rotation(rad(r), 4, 'X')@T4(-A[s])@W0; bpy.context.view_layer.update()
def marche(t):
    uL = (t+PH[1]) % 1.; chute = math.sin(math.pi*uL/AP[1])**2 if uL < AP[1] else 0.; uR = (t+PH[-1]) % 1.; mont = math.sin(math.pi*uR/AP[-1])**2 if uR < AP[-1] else 0.
    b = (1.8*chute-1.4*mont, 0, -1.4-3.0*chute+.9*mont); placer(BAS, *b); bpy.context.view_layer.update()
    for s in H: jambe(s, t+PH[s], AV*AP[s], 6.5 if s < 0 else 3.6, AP[s], V3(b))
    tourner(TAI, x=3+3*chute, y=4.5*chute-2*mont, z=4*onde(t)); tourner(CAGE, x=1.5*onde(t,2,.2), y=2.5*chute, z=-7*onde(t))
    tourner(COU, x=-3*chute+2*onde(t,2), z=3*onde(t)); tourner(TETE, y=-6*chute+2*mont, x=2*onde(t,2,.3)); tourner(VOL, x=10*math.exp(-((uL-.12)/.08)**2)); tourner(MACH, x=4*chute)
    bras(-1, 4+17*onde(t,1,.25), 14+9*onde(t,1,.15), 3); bras(1, 4-12*onde(t,1,.25), 20-7*onde(t,1,.15), 5+4*chute); doigts(-1, 22); doigts(1, 30)
    rouages()
cycle('marche', 1.3, marche, avance=AV*.01)
def travail(t):
    """il saisit le levier devant lui, tire de tout son poids, le relâche"""
    prise = lisse01(0,.22,t)-lisse01(.82,1,t); tire = lisse01(.32,.6,t)-lisse01(.72,.9,t); depass = math.sin(math.pi*min(max((t-.55)/.18,0),1))*.25
    k = tire+depass*tire; jambes((0, -3*prise+9*k, -2*prise-6*k))
    tourner(TAI, x=9*prise-17*k); tourner(CAGE, x=6*prise-9*k); tourner(COU, x=-7*prise+15*k); tourner(TETE, x=-3*prise+6*k)
    tourner(VOL, x=-12*prise+30*k); tourner(MACH, x=11*k)
    for s in H:
        bpy.context.view_layer.update(); repos_w = V3(W[s]); levier = V3((s*8.5, -64+36*k, 119-17*k)); but = repos_w.lerp(levier, prise)+V3((s*5,-4,0))*math.sin(math.pi*prise); bras_vers(s, but, (s*1.,.35,-.25)); tourner(MAIN[s], x=30*prise-12*k); doigts(s, 12+52*lisse01(.18,.3,t)-52*lisse01(.8,.9,t), 30*prise)
    rouages()
cycle('travail', 3.0, travail)
def parle(t):
    jambes((0,0,-.6)); tourner(TAI, x=1.5*onde(t)); tourner(CAGE, x=2*onde(t,2), z=3*onde(t,1,.2))
    tourner(COU, x=-4+4*onde(t,2,.1), z=9*onde(t,1)); tourner(TETE, y=7*onde(t,1,.25), x=3*onde(t,3))
    tourner(VOL, x=-18+8*onde(t,2)); tourner(MACH, x=18*max(0,onde(t,6))+6*max(0,onde(t,3,.2)))
    bras(-1, 22+10*onde(t,2), 58+14*onde(t,2,.2), 14, 10*onde(t,4)); bras(1, 4, 14+4*onde(t,2), 4); doigts(-1, 10+16*max(0,onde(t,2,.4))); doigts(1, 24)
    rouages()
cycle('parle', 2.6, parle)
def peur(t):
    f = .5-.5*math.cos(2*math.pi*t); q = math.sin(2*math.pi*t*9)*f
    jambes((.5*q, 4*f, -5*f)); tourner(TAI, x=-7*f); tourner(CAGE, x=-5*f, z=1.5*q)
    tourner(COU, x=12*f, z=-22*f+3*q); tourner(TETE, x=8*f, y=-9*f); tourner(VOL, x=34*lisse01(.1,.2,t)-34*lisse01(.82,.95,t)); tourner(MACH, x=14*f+4*q)
    for s in H: bras(s, 2+(34 if s < 0 else 22)*f, 6+(92 if s < 0 else 78)*f+3*q, 8*f, -20*f); doigts(s, 14-14*f)
    rouages()
cycle('peur', 2.4, peur)
def froid(t):
    q = math.sin(2*math.pi*t*14)*max(0,onde(t,2))**2; jambes((.25*q, 2, -9-.6*onde(t)))
    tourner(TAI, x=15+1.5*onde(t)); tourner(CAGE, x=12+.6*q); tourner(COU, x=17+2*onde(t,1,.2), z=2*q); tourner(TETE, x=10, y=8+1.5*q)
    tourner(VOL, x=30+3*q); tourner(MACH, x=6+3*q)
    bpy.context.view_layer.update(); M = CAGE.matrix_world@anim._repos_monde(CAGE).inverted()
    for s in H:                                   # les mains se croisent sur la cage, coudes serrés, l'une devant l'autre
        bras_vers(s, M@V3((-s*(7 if s < 0 else 5)+.5*q, -23 if s < 0 else -28, (135 if s < 0 else 127)+.4*q)), (s*1.,-.35,-.8)); tourner(MAIN[s], x=12+4*q, z=s*16); doigts(s, 46+4*q, 22)
    rouages()
cycle('froid', 6., froid)
def recharge(t):
    f = lisse01(0,.12,t)-lisse01(.9,1,t); c = math.exp(-((t-.18)/.04)**2); jambes((0, 2*f, -2.5*f-2*c))
    tourner(TAI, x=10*f-6*lisse01(.4,.85,t)*f); tourner(CAGE, x=5*f+3*c-3*lisse01(.5,.85,t)*f)
    tourner(COU, x=14*f-18*lisse01(.6,.82,t)*f, z=2*onde(t,3)*f); tourner(TETE, x=6*f); tourner(VOL, x=30*f-24*lisse01(.7,.8,t)*f+c*8); tourner(MACH, x=12*lisse01(.2,.3,t)*f-12*lisse01(.6,.7,t)*f+3*max(0,onde(t,12))*f)
    for s in H: bras(s, 2-6*f, 6+4*f, 4*f); doigts(s, 14+14*f)
    rouages()
cycle('recharge', 6.5, recharge)

exporter(dict(titre='Ouvré de série III', espece='Gabarit commun', metier='Manoeuvre à la journée', matricule='III-2958', resume='Le plus vieux et le plus endetté de la foule : fer noir à nu, une lentille sous un volet, un tuyau de poêle dans le dos, 11 340 thermes à rembourser.', fiche='docs/bestiaire/gabarits/README.md', masse_kg=138, voix='nasale, neuf anches sur seize', gestes=dict(travail='tire un levier à deux mains, pris 60 cm devant lui à 1,19 m de haut, ramené à 25 cm à 1,02 m')), taille=(0, 0, 195), tolerer=('Texte', 'Felure', 'Eclat', 'Ecaille_greffe', 'Email_eclate', 'Graduation'))
