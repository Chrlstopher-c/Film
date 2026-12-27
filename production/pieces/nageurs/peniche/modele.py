"""Grande-Berthe, péniche vivante de série III (BES-NAG-PEN). 32 x 5 m, origine à la flottaison (tirant 1,35 m), avant vers -Y.
Énergie : soute à charbon -> foyer, chaudière à 10 bar (dôme, soupape, manomètre, cheminée) -> moteur à deux cylindres à 240 tr/min
-> pignon 15 / roue 63 (module 8, entraxe 312 mm) -> barbotin à 57 tr/min qui avale la chaîne du fond. Rejet : condenseur de coque en cuivre.
Entretien : graisseurs du barbotin, goupilles de la trappe, pompe de cale, lèvres de bronze des écubiers."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca
demarrer('peniche', 'colosse', tol=.34)
V = V3
rg = np.random.default_rng(17)

# ---------------- visserie allégée
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.4], np.c_[.55*r*np.cos(a), .55*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 8*i; Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    if Vv: return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=75.)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; rivets([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.35, mat, .8, 'Vis_couronne')
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): rivets([V3(p)], [V3(n)], r*1.35, mat, .9, 'Vis')
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.8), (r,r*1.0), (0,r*2.6)], repere(p, n), 'laiton', 6)
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.35): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; return o
base.texte = meca.texte = texte
meca.couronne_vis, meca.graisseur, meca.vis, meca.rivets = couronne_vis, graisseur, vis, rivets
def ligne(a, b, n, pas=18., r=2.0, mat='bronze'):
    a, b = V(a), V(b); k = max(2, int(round((b-a).length/pas))+1); rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [V(n)]*k, r, mat)
def disque(nom, c, axe, r, ep, mat, n=None, bv=1.):
    return tour(nom, [(0,-ep/2), (r-bv,-ep/2), (r,-ep/2+bv), (r,ep/2-bv), (r-bv,ep/2), (0,ep/2)], repere(V(c), axe), mat, n)
def anneau(nom, c, axe, r0, r1, ep, mat, n=None, bv=.8):
    return tour(nom, [(r0,-ep/2), (r1-bv,-ep/2), (r1,-ep/2+bv), (r1,ep/2-bv), (r1-bv,ep/2), (r0,ep/2), (r0,-ep/2)], repere(V(c), axe), mat, n)
def tige(a, b, r, mat='fer_noir', nom='Tige', n=6):
    a, b = V(a), V(b); l = (b-a).length; return tour(nom, [(0,0), (r,0), (r,l), (0,l)], repere(a, b-a), mat, n)
def tube(pts, r, mat='cuivre', n=6, coude=None, nom='Tube'):
    P = coudes(pts, coude) if coude else [V(p) for p in pts]; return tuyau(nom, P, r, mat, lisse=False, n=n)
def pave(c, d, mat, b=1.5, Mx=None, nom='Pave'): return boite(nom, c, d, mat, b, Mx)

ROOT = pivot('coque', (0, 0, 0))

# ================= coque : stations (y, demi-largeur, fond, livet)
ST = np.array([(-1600,72,-48,222), (-1588,132,-66,224), (-1555,182,-90,222), (-1490,221,-112,214), (-1380,243,-128,204), (-1250,250,-135,196),
               (-1182,250,-135,192), (-1178,250,-135,95), (-600,250,-135,95), (-222,250,-135,95), (-200,250,-135,95), (150,250,-135,95), (172,250,-135,95),
               (800,250,-135,95), (1300,250,-135,95), (1440,233,-112,102), (1540,196,-76,110), (1600,156,-40,114)], float)
def W(y): return float(np.interp(y, ST[:,0], ST[:,1]))
def ZD(y): return float(np.interp(y, ST[:,0], ST[:,3]))
BAIE = (-200., 150.)
def profil(w, zb, zd, e=0.):
    w -= e; zb += e
    pts = [(-w, zd), (-w, 10.), (-w, zb+32), (-w+10, zb+10), (-w+32, zb), (0, zb)]
    return pts+[(-x, z) for x, z in pts[-2::-1]]
def coque(e, mat, nom, inverse=False):
    Vv = []; n = 11
    for y, w, zb, zd in ST:
        yy = y+(e*1.5 if y == -1600 else -e if y == 1600 else 0)
        Vv += [(x, yy, z) for x, z in profil(w, zb, zd, e)]
    F = []
    for i in range(len(ST)-1):
        for j in range(n-1):
            ym = (ST[i,0]+ST[i+1,0])/2
            if BAIE[0] < ym < BAIE[1] and j in (0, 9): continue
            f = [i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1]; F.append(f[::-1] if not inverse else f)
    for i, sens in ((0, 1), (len(ST)-1, -1)):
        f = [i*n+j for j in range(n)]; f = f if sens > 0 else f[::-1]; F.append(f[::-1] if inverse else f)
    o = maillage(nom, Vv, F, mat, lisse=35.)
    return o
def _verif(o, centre=V((0, 0, 0)), dehors=True):
    m = o.data; m.update()
    s = sum((p.normal.dot(p.center-V((0, p.center.y, 20)))) * p.area for p in m.polygons if abs(p.normal.y) < .5)
    if (s < 0) == dehors: m.flip_normals()
_verif(coque(0., 'fer_noir', 'Coque'))
_verif(coque(6., 'tole_rouillee', 'Coque_int'), dehors=False)
YF = lambda x: float(np.interp(abs(x), [0,72,132,182,221], [-1600,-1600,-1588,-1555,-1490]))

# virures : préceinte de tôle, plat-bord de bronze, carène rouge à la flottaison, rivets
ys_av = [-1600,-1588,-1555,-1490,-1380,-1250,-1182]; ys_ar = [1300,1440,1540,1600]
for s in (1,-1):
    def cote(ys, z, dx=1.5): return [V((s*(W(y)+dx), y, z(y) if callable(z) else z)) for y in ys]
    for ys in ([*ys_av, -1178], [-1178,-600,-200,150,800,*ys_ar]):
        balayage('Plat_bord', cote(ys, lambda y: ZD(y)+2, 1.), [(-7,-3.5), (7,-3.5), (7,1.5), (4,4.5), (-4,4.5), (-7,1.5)], 'bronze' if ys[0] < -1500 else 'fer_noir')
    ysL = [-1600,-1588,-1555,-1490,-1380,-1250,-600,150,800,*ys_ar]
    for ys in ([y for y in ysL if y < BAIE[0]]+[BAIE[0]-7], [BAIE[1]+7]+[y for y in ysL if y > BAIE[1]]):   # coupée au droit de la baie : la chaîne sort par là
        balayage('Preceinte', cote(ys, 56., 2.), [(-3,-11), (3,-11), (3,11), (-3,11)], 'tole')
    balayage('Flottaison', cote(ysL, -12., .6), [(-1.6,-17), (1.6,-17), (1.6,17), (-1.6,17)], 'peinture_rouge')
    balayage('Lisse_eau', cote(ysL, 8., 2.), [(-3,-2.6), (3,-2.6), (3,2.6), (-3,2.6)], 'acier')
    balayage('Bouchain', cote([-1340,-1250,-600,150,800,1300], -104., 2.), [(-3,-5), (3,-5), (3,5), (-3,5)], 'tole_rouillee')
    for z, pas in ((48., 21.), (64., 21.), (-34., 36.), (-98., 48.)):
        for y0, y1 in ((-1250,-600), (-600,150), (150,800), (800,1300)):
            if z > 10 and y0 == -600: y1 = BAIE[0]-8
            ligne((s*(W(0)+(5.2 if z > 40 else .8)), y0+6, z), (s*(W(0)+(5.2 if z > 40 else .8)), y1-6, z), (s,0,0), pas, 2.4)
            if z > 10 and y0 == -600: ligne((s*255.2, BAIE[1]+8, z), (s*255.2, 800, z), (s,0,0), pas, 2.4)
        for ys in ((ys_av[:-1], ys_ar) if z > -20 else (ys_av[1:-1], ys_ar[:2])):
            P = cote(ys, z, 5.0 if z > 40 else .2)
            for a, b in zip(P, P[1:]): d = (b-a).normalized(); nn = d.cross(UZ); nn = nn if nn.x*s > 0 else -nn; ligne(a, b, nn, pas, 2.4)
    # couvre-joints verticaux et leurs doubles rangs
    for y in (-1180,-905,-640,-420,-226,176,420,660,905,1140,1300):
        pave((s*251.5, y, (ZD(y+4)-135+40)/2), (3.4, 17, ZD(y+4)+95), 'fer_noir', 1.)
        for dy in (-4.6, 4.6): ligne((s*253.4, y+dy, -88), (s*253.4, y+dy, 36), (s,0,0), 15., 2.0)
    for y in (-1460, -1320):
        ligne((s*(W(y)+1), y, -60), (s*(W(y)+1), y, ZD(y)-14), (s,0,0), 16., 2.2)
# tableau arrière et plaques de fond de proue
for z in (-4, 20, 72, 100):
    ligne((-138, 1600.6, z), (138, 1600.6, z), (0,1,0), 19., 2.4)
balayage('Tableau_lisse', [V((x, 1601, 56)) for x in (-156, 156)], [(-3,-9), (3,-9), (3,9), (-3,9)], 'tole')

# ---------------- les dix-sept rapiéçages de Grande-Berthe
def rapiece(s, y, z, l, h, mat, a, num):
    n = V((s,0,0)); ux = V((0,s,0)); d = ux*math.cos(a)+UZ*math.sin(a); e = -ux*math.sin(a)+UZ*math.cos(a); c = V((s*(W(y)+1.4+(num % 3)*.35), y, z))
    Mx = base3(c, d, n); coins = [(-l/2,-h/2), (l/2,-h/2), (l/2,h*.32), (l*.36,h/2), (-l/2,h/2)]
    plaque('Rapiece', [coins], 3.0, Mx, mat, .5)
    P = []
    for i in range(5):
        p0, p1 = V((*coins[i],0)), V((*coins[(i+1) % 5],0)); k = max(1, int((p1-p0).length/12))
        P += [Mx@(p0.lerp(p1, j/k)*.87+V((0,0,1.5))) for j in range(k)]
    rivets(P, [n]*len(P), 1.9, 'acier' if num % 4 else 'bronze')
    texte(str(num), Mx@Matrix.Translation((l*.18, -h*.12, 1.55)), 8, 'email_blanc')
mats_r = ['tole', 'tole_rouillee', 'tole_rouillee', 'tole', 'zinc', 'peinture_rouge', 'peinture_verte']
for i, (s, y, z, l, h) in enumerate([(-1,-1080,34,90,58), (-1,-760,62,70,44), (-1,-520,-22,120,46), (-1,-330,40,64,60), (-1,300,30,104,62), (-1,570,-30,82,40), (-1,1030,48,96,55), (-1,1230,-18,70,50), (-1,-1335,90,62,70),
        (1,-990,-20,100,48), (1,-700,30,66,66), (1,-290,-44,110,38), (1,240,56,60,48), (1,520,18,120,64), (1,790,-36,78,44), (1,1170,36,88,52), (1,-1310,40,76,54)]):
    rapiece(s, y, z, l, h, mats_r[(i*3+i//4) % len(mats_r)], (rg.random()-.5)*.2, i+1)

# nom, matricule, tarif de la chaîne
def inscrire(s, y, z, t, h, mat='email_blanc'):
    texte(t, base3((s*(W(y)+5.05), y, z), (0,s,0), (s,0,0)), h, mat)
for s in (1,-1):
    pave((s*253, -930, 24), (4, 330, 56), 'peinture_noire', 1.5); inscrire(s, -930, 24, 'GRANDE-BERTHE', 36, 'peinture_creme')
    ligne((s*255.4, -1088, 47), (s*255.4, -772, 47), (s,0,0), 30, 2.0); ligne((s*255.4, -1088, 1), (s*255.4, -772, 1), (s,0,0), 30, 2.0)
    pave((s*253, 795, 28), (4, 300, 42), 'peinture_creme', 1.5); inscrire(s, 795, 28, 'PAYE LA CHAÎNE : 2 TH.', 24, 'encre')
    pave((s*253, -500, 28), (4, 140, 34), 'laiton_mat', 1.); inscrire(s, -500, 35, 'PEN III-0017', 14, 'encre'); inscrire(s, -500, 19, 'PROPRIÉTÉ DE LA FONDERIE', 7.6, 'encre')
# échelle de tirant d'eau à l'étrave et à la poupe
for s in (1,-1):
    for y in (-1280, 1270):
        for k, z in enumerate(range(-90, 91, 30)):
            pave((s*(W(y)+.9), y, z), (2, 16 if k % 2 else 26, 4), 'peinture_creme', .5)

# ---------------- condenseur de coque (cuivre) et défenses de mailles
for s in (1,-1):
    for k, z in enumerate((-48, -64, -80)):
        y0, y1 = 190+k*16, 1110-k*16
        tube([(s*247, y0, z), (s*258, y0+14, z), (s*258, y1-14, z), (s*247, y1, z)], 4.6, 'cuivre', 8)
    for y in np.arange(250, 1100, 120):
        pave((s*255, y, -64), (9, 8, 46), 'fer_noir', 1.)
    for y in (240, 1060):
        tube([(s*249, y, -48), (s*262, y, -48), (s*262, y, 70), (s*247, y, 70)], 5.4, 'cuivre', 8, 10)
        bride((s*262, y, 20), UZ, 5.4, 'bronze', 6)
def defense(s, y):
    x = s*(W(y)+20)
    chaine_simple([(s*(W(y)+1), y, ZD(y)+4), (x, y, ZD(y)-6), (x, y, 58)], 'fer_noir', 1.3, 9.)
    prof = [(0,-34), (12,-33), (19,-27), (17,-21), (20,-14), (17.5,-6), (20,2), (17.5,10), (20,18), (15,27), (7,33), (0,34)]
    tour('Defense', prof, repere((x, y, 26), UZ), 'mailles', 10)
    for z in (-21, -6, 10): tour('Cercle_defense', [(18.4,-2), (20.6,-1), (20.6,1), (18.4,2)], repere((x, y, 26+z), UZ), 'fer_noir', 10)
def maillon(path_n=4, sec=5, r=1.3, a=3.1, b=3.4):
    # anneau de chaîne : stade dans le plan XY, long de X
    pts = [(a+b*math.cos(t), b*math.sin(t), 0) for t in np.linspace(-math.pi/2, math.pi/2, path_n)]+[(-a+b*math.cos(t), b*math.sin(t), 0) for t in np.linspace(math.pi/2, 3*math.pi/2, path_n)]
    n = len(pts); Vv = []
    for i, p in enumerate(pts):
        p = np.array(p); t = np.array(pts[(i+1) % n])-np.array(pts[i-1]); t /= np.linalg.norm(t); nn = np.array((t[1], -t[0], 0))
        Vv += [p+r*(math.cos(q)*nn+math.sin(q)*np.array((0,0,1))) for q in np.linspace(0, 2*math.pi, sec, endpoint=False)]
    F = [[i*sec+j, i*sec+(j+1) % sec, ((i+1) % n)*sec+(j+1) % sec, ((i+1) % n)*sec+j] for i in range(n) for j in range(sec)]
    return np.array(Vv), np.array(F)
MV, MF = maillon()
def le_long(path, pas, s0=0.):
    P = [V(p) for p in path]; d = np.r_[0, np.cumsum([(b-a).length for a, b in zip(P, P[1:])])]; out = []
    for s in np.arange(s0, d[-1]+1e-6, pas):
        i = min(max(int(np.searchsorted(d, s, side='right'))-1, 0), len(P)-2); t = (P[i+1]-P[i]).normalized(); out.append((P[i]+t*(s-d[i]), t))
    return out
def chaine_maillons(path, mat='acier', ech=1., pas=10.4, s0=0., nom='Chaine', gr=None):
    Vv = []; FF = []
    for i, (p, t) in enumerate(le_long(path, pas*ech, s0)):
        side = t.cross(UZ) if abs(t.z) < .9 else V((1,0,0)); side.normalize(); up = side.cross(t)
        ax2 = side if i % 2 else up
        X = np.array(t); Y = np.array(ax2); Z = np.cross(X, Y); Q = np.stack([X, Y, Z], 1)
        FF.append(MF+len(Vv)*len(MV)); Vv.append(MV*ech@Q.T+np.array(p))
    if Vv:
        o = maillage(nom, np.concatenate(Vv), np.concatenate(FF), mat, lisse=70.); o['huile'] = .35; return o
def chaine_simple(path, mat, ech, pas): chaine_maillons(path, mat, ech*.75, pas/(ech*.75), 0, 'Chainette')
for s in (1,-1):
    for y in ((-1040,-660,-330,330,640,980) if s < 0 else (-1100,-720,-380,420,900,1210)):
        defense(s, y)

# ================= pont
def pont(y0, y1, x0, x1, z, mat='plaque_sol', ep=4.): pave(((x0+x1)/2, (y0+y1)/2, z-ep/2), (x1-x0, y1-y0, ep), mat, .8, nom='Pont')
for s in (1,-1):
    pont(-1180, 762, *sorted((s*184, s*247)), 95)
    for y in np.arange(-1150, 760, 115): ligne((s*190, y, 95), (s*243, y, 95), (0,0,1), 17, 1.6, 'fer_noir')
pont(760, 1300, -247, 247, 95)
def pont_forme(ys, mat, dz=0.):
    g = [(-W(y)+4, y, ZD(y)-dz) for y in ys]; d = [(W(y)-4, y, ZD(y)-dz) for y in ys]; n = len(ys)
    maillage('Pont_forme', g+d, [[i, n+i, n+i+1, i+1] for i in range(n-1)], mat)
pont_forme([-1596,-1588,-1555,-1490,-1380,-1250,-1182], 'plaque_sol', 3)
pont_forme([1300,1440,1540,1597], 'plaque_sol', 3)
for y in (-1480,-1350,-1230, 1380, 1500): ligne((-W(y)+20, y, ZD(y)-3), (W(y)-20, y, ZD(y)-3), (0,0,1), 22, 1.8, 'fer_noir')
# cloisons
def cloison(y, z0, z1, x=248, mat='tole'):
    pave((0, y, (z0+z1)/2), (2*x, 6, z1-z0), mat, 1.)
    for n in (-1, 1):
        for xx in np.arange(-200, 201, 80): pave((xx, y+n*4, (z0+z1)/2), (7, 3, z1-z0-6), 'fer_noir', .8)
        ligne((-x+10, y+n*3, z1-10), (x-10, y+n*3, z1-10), (0,n,0), 24, 2.0)
cloison(-1180, 90, 188); cloison(-218, -108, 96, 244); cloison(168, -108, 96, 244); cloison(-1148, -105, 96, 244)
# fronteau du gaillard : porte du puits à chaîne, hublots
for s in (1,-1):
    anneau('Hublot_gaillard', (s*130, -1175, 142), UY, 17, 25, 8, 'laiton', 16); disque('Vitre_gaillard', (s*130, -1176, 142), UY, 18, 3, 'vitre_sale', 16)
    couronne_vis(repere((s*130, -1171, 142), UY), 21, 8, 1.4, 0, 'bronze')
pave((0, -1176, 137), (86, 6, 80), 'peinture_rouge', 4); ligne((-36, -1173.2, 172), (36, -1173.2, 172), (0,1,0), 14, 1.8); tige((28, -1172, 130), (28, -1172, 148), 2.2, 'laiton')
# hiloires de cale avant : tôles penchées, goussets, taquets à coin
for s in (1,-1):
    pave((s*186, -681, 113), (8, 934, 40), 'fer_noir', 1.5); pave((s*186, -681, 134), (15, 938, 7), 'bronze', 2)
    for y in np.arange(-1110, -230, 96):
        plaque('Gousset', [[(0,0), (22,0), (0,30)]], 4, base3((s*190, y, 95), (s,0,0), (0,-s,0)), 'fer_noir', .6)
        if y < -300: pave((s*191, y+44, 128), (8, 16, 6), 'acier', 1.5)
    ligne((s*190.2, -1130, 108), (s*190.2, -235, 108), (s,0,0), 30, 2.2)
for y in (-1146, -221):
    pave((0, y, 113), (372, 8, 40), 'fer_noir', 1.5); pave((0, y, 134), (378, 14, 7), 'bronze', 2)

# ---------------- le tas de charbon
def hcharbon(x, y):
    u = x/178.; v = (y+683)/462.
    bords = max(0, 1-u*u)**.5*max(0, 1-abs(v)**6)**.5
    cr = 172*math.exp(-((y+860)/155.)**2-((x+30)/140.)**2)+252*math.exp(-((y+545)/140.)**2-((x-30)/118.)**2)+104*math.exp(-((y+310)/80.)**2-((x+50)/100.)**2)
    return 100+bords*(8+cr)+9*float(fbm(np.array([[x*.035, y*.035, 0.]]), 4, 5)[0])
xs = np.linspace(-184, 184, 26); ys = np.linspace(-1144, -224, 58)
G = np.array([(x, y, hcharbon(x, y)) for x in xs for y in ys]); G[:,2] += rg.uniform(-4, 4, len(G))
maillage('Tas', G, [[i*58+j, (i+1)*58+j, (i+1)*58+j+1, i*58+j+1] for i in range(25) for j in range(57)], 'charbon', lisse=25.)
def blocs(P, r0, r1, nom='Blocs'):
    base_ = np.array([(1,0,0), (-1,0,0), (0,1,0), (0,-1,0), (0,0,1), (0,0,-1)], float)
    F0 = np.array([(0,2,4), (2,1,4), (1,3,4), (3,0,4), (2,0,5), (1,2,5), (3,1,5), (0,3,5)])
    Vv = []; FF = []
    for i, p in enumerate(P):
        R_ = np.array(Matrix.Rotation(rg.uniform(0, 6.3), 3, V(rg.uniform(-1, 1, 3)).normalized())); s = rg.uniform(r0, r1)
        Vv.append((base_*rg.uniform(.6, 1.35, (6,1)))*s@R_.T+np.array(p)); FF += (F0+6*i).tolist()
    return maillage(nom, np.concatenate(Vv), FF, 'charbon', lisse=20.)
P = []
for _ in range(1150):
    x = rg.uniform(-174, 174); y = rg.uniform(-1134, -234); P.append((x, y, hcharbon(x, y)+rg.uniform(-1, 4)))
blocs(P, 7, 15)
# pelle plantée et seau : le métier des débardeurs
tige((70, -470, hcharbon(70, -470)-10), (112, -448, hcharbon(70,-470)+95), 3.0, 'fer_noir', n=8)
plaque('Pelle', [[(-19,-22), (19,-22), (15,20), (0,26), (-15,20)]], 3, base3((68, -471, hcharbon(70,-470)+4), (1,-.4,0), (-.3,-.9,.45)), 'acier', .8)
anneau('Poignee', (114, -447, hcharbon(70,-470)+103), (1,-.5,0), 8, 12, 4, 'acier_poli', 14)
tour('Seau', [(0,0), (17,0), (22,34), (23.5,35), (20.5,36), (16,4), (0,4)], repere((-213, -290, 95), UZ), 'tole', 14); blocs([(-213+rg.uniform(-11,11), -290+rg.uniform(-11,11), 122+rg.uniform(-3,8)) for _ in range(16)], 5, 8)
# panneaux de cale retirés, empilés sur le gaillard d'avant de la cale
for k in range(2):
    Mx = Matrix.Translation((-4+k*7, -1154+k*3, 141+k*9))@Matrix.Rotation((k-.5)*.03, 4, 'Z')
    pave((0, 0, 0), (360, 44, 7), ('tole', 'tole_rouillee')[k], 1.5, Mx)
    for x in (-150,-75,0,75,150): pave((x, 0, 4.6), (9, 46, 2.6), 'fer_noir', .8, Mx)

# ================= baie du barbotin : la mécanique à ciel ouvert
ZB = 38.; RB = 19.85
pont(-215, 165, -244, 244, -72, 'plaque_sol', 5)
for s in (1,-1):
    # cadre riveté de l'ouverture latérale, montants et garde
    for y in (BAIE[0]-7, BAIE[1]+7):
        pave((s*251, y, 50), (8, 18, 96), 'bronze', 3); ligne((s*255.4, y, 10), (s*255.4, y, 92), (s,0,0), 13, 2.4, 'acier')
    pave((s*251, -25, 7), (10, 372, 12), 'bronze', 3); ligne((s*256.2, -200, 7), (s*256.2, 150, 7), (s,0,0), 18, 2.4, 'acier')
    pave((s*247, -25, 91), (8, 350, 8), 'fer_noir', 1.5)
    for y in (() if s > 0 else (-150, 105)):
        tige((s*249, y, 12), (s*249, y, 90), 3.0, 'acier', n=8)
# longrines et bâti
for x in (-15, 15, 29, 54):
    pave((x, 0, -53), (7, 130, 40), 'fonte', 2)
for x in (-15, 15, 54):
    plaque('Flasque_bati', [[(-58,-36), (58,-36), (26,2), (8,9), (-8,9), (-26,2)], cercle(-30,-22,7), cercle(28,-22,7)], 5, base3((x, 0, ZB-2) , (0,1,0), (1,0,0)) if x != -15 else base3((x, 0, ZB-2), (0,1,0), (1,0,0)), 'peinture_verte', 1)
pave((196, -25, -2), (7, 372, 138), 'tole', 1.5)
for y in (-190, -110, -30, 50, 130):
    pave((191, y, -2), (5, 9, 136), 'fer_noir', 1); ligne((188.4, y, -60), (188.4, y, 56), (-1,0,0), 19, 2.2)
pave((193, -25, 68), (16, 376, 6), 'bronze', 1.5)
for z, m in ((44, 'cuivre'), (28, 'cuivre'), (-6, 'fer_noir')):
    tube([(188, -196, z), (188, 146, z)], 4.5 if m == 'cuivre' else 6, m, 8)
    for y in (-150, -70, 10, 90): anneau('Collier_t', (188, y, z), UY, 4, 8, 5, 'laiton', 10)
# barbotin : deux joues à six empreintes, moyeu, couronne de maintien en bronze
def etoile(r, creux, n=6, k=36):
    return [((r-creux*max(0, math.cos(n*a))**3)*math.cos(a), (r-creux*max(0, math.cos(n*a))**3)*math.sin(a)) for a in np.linspace(0, 2*math.pi, k, endpoint=False)]
moy = tour('Barbotin', [(0,-10), (15,-10), (16,-9), (16,9), (15,10), (0,10)], repere((0,0,ZB), UX), 'acier', 18)
r_b = rotor(moy, -.952)
with pris(r_b):
    for x in (-7.5, 7.5):
        plaque('Joue_barbotin', [etoile(27, 7.5)]+[cercle(19*math.cos(a), 19*math.sin(a), 3.2) for a in np.arange(6)*math.pi/3+.52], 4.5, base3((x, 0, ZB), (0,1,0), (1,0,0)), 'acier', .8)
    couronne_vis(repere((10.2, 0, ZB), UX), 11, 6, 1.6, 0, 'bronze'); couronne_vis(repere((-10.2, 0, ZB), -UX), 11, 6, 1.6, 0, 'bronze')
tige((-42, 0, ZB), (78, 0, ZB), 5.2, 'acier_poli', 'Arbre_barbotin', 12)
for x in (-18, 18, 57):
    anneau('Palier', (x, 0, ZB), UX, 5, 13, 9, 'bronze', 16); graisseur((x, 0, ZB+12.5), UZ, 2.0); couronne_vis(repere((x+4.8, 0, ZB), UX), 9, 4, 1.3, 0, 'acier', a0=.78)
for x in (-13, 13):
    pts = [(x, 33*math.cos(a), ZB+33*math.sin(a)) for a in np.linspace(.5, math.pi-.5, 12)]
    balayage('Couronne_maintien', pts, [(-3,-3), (3,-3), (3,3), (-3,3)], 'bronze', haut=UX)
for a in (.55, 1.57, 2.59):
    tige((-18, 34*math.cos(a), ZB+34*math.sin(a)), (18, 34*math.cos(a), ZB+34*math.sin(a)), 2.4, 'acier'); 
    for x in (-18, 18): vis((x, 34*math.cos(a), ZB+34*math.sin(a)), (np.sign(x),0,0), 2.4, 'laiton')
# montants de la couronne de maintien, pris dans le bâti
for x in (-19, 19):
    for y in (-29, 29):
        pave((x, y, -7), (6, 9, 130), 'fonte', 1.5); vis((x*1.17, y, ZB+17), (np.sign(x),0,0), 2.6, 'laiton')
# rouleaux de renvoi
for y in (-41, 41):
    r_ = disque('Rouleau', (0, y, 27), UX, 9, 18, 'acier_poli', 16); rr = rotor(r_, -.952*RB/9*np.sign(1))
    with pris(rr):
        for x in (-10.5, 10.5): anneau('Joue_rouleau', (x, y, 27), UX, 3, 12, 3, 'bronze', 16)
        couronne_vis(repere((12.2, y, 27), UX), 6, 4, 1.3, 0, 'acier')
    tige((-16, y, 27), (16, y, 27), 3.0, 'acier'); 
    for x in (-15, 15): pave((x, y, -8), (5, 14, 72), 'fonte', 1.5)
# train 15/63 module 8, entraxe 312 mm
a_ = math.radians(32)
A = base3((36, 0, ZB), (0,1,0), (1,0,0))       # axe local Z = +X
roue('Roue_63', .8, 63, 5.5, A, 'laiton', tours=-.952, trou=5.2, bras=6)
B, ph = engrener(A, .8, 63, 15, a_, 0.)
roue('Pignon_15', .8, 15, 7., B@Matrix.Rotation(ph, 4, 'Z'), 'acier', tours=4.0, trou=2.2)
PB = B.translation.copy()
couronne_vis(repere((38.8, 0, ZB), UX), 9, 6, 1.4, 0, 'acier')
tige((28, PB.y, PB.z), (128, PB.y, PB.z), 3.4, 'acier_poli', 'Arbre_moteur', 10)
for x in (54, 100): anneau('Palier_m', (x, PB.y, PB.z), UX, 3.2, 8, 8, 'bronze', 14); graisseur((x, PB.y, PB.z+7.6), UZ, 1.6); pave((x, PB.y, (PB.z-72)/2-4), (8, 14, PB.z+72-6), 'fonte', 2)
# volant à rais
vol = anneau('Volant_moteur', (116, PB.y, PB.z), UX, 44, 53, 11, 'fonte', 32, 2)
rv = rotor(vol, 4.0)
with pris(rv):
    for k in range(6):
        a = k*math.pi/3; tige((116, PB.y, PB.z), (116, PB.y+46*math.cos(a), PB.z+46*math.sin(a)), 3.0, 'peinture_rouge', n=8)
    disque('Moyeu_volant_m', (116, PB.y, PB.z), UX, 11, 15, 'laiton', 16); couronne_vis(repere((123.4, PB.y, PB.z), UX), 8, 4, 1.4)
    anneau('Filet_volant', (121.8, PB.y, PB.z), UX, 46, 50, 1.6, 'laiton', 32, .3)
# manivelle et deux cylindres à vapeur horizontaux
man = disque('Plateau_manivelle', (76, PB.y, PB.z), UX, 13, 6, 'acier', 18); rm = rotor(man, 4.0)
with pris(rm): tige((66, PB.y, PB.z+8), (86, PB.y, PB.z+8), 2.6, 'acier_poli'); pave((76, PB.y, PB.z-10), (7, 16, 10), 'fonte', 2)
for k, x in enumerate((66, 86)):
    zc = PB.z
    tour('Cylindre', [(0,0), (10,0), (13,1), (13,5), (10.5,7), (10.5,38), (13,40), (13,44), (8,46), (0,47)], repere((x, PB.y+68, zc), UY), 'laiton' if k else 'fonte', 18)
    couronne_vis(repere((x, PB.y+68, zc), -UY), 11.4, 6, 1.2, -5.2); couronne_vis(repere((x, PB.y+112, zc), UY), 11.4, 6, 1.2, .2)
    tg = tige((x, PB.y+14, zc), (x, PB.y+74, zc), 2.6, 'acier_poli', 'Tige_piston', 10)
    piston(tg, 16, 4.0, phase=k*.5) if False else None
    t2 = tour('Crosse', [(0,-4), (5,-4), (6,-2.5), (6,2.5), (5,4), (0,4)], repere((x, PB.y+34, zc), UY), 'bronze', 12); piston(t2, 16, 4.0, phase=k*.5)
    piston(tg, 16, 4.0, phase=k*.5)
    pave((x, PB.y+90, -28), (15, 34, 2*(zc-10)-20), 'fonte', 3)
    tige((x, PB.y+8, zc-9), (x, PB.y+74, zc-9), 1.6, 'acier', 'Glissiere')
    tube([(x, PB.y+86, zc+10), (x, PB.y+86, zc+32), (96, 120, zc+32), (96, 168, zc+32)], 4.2, 'cuivre', 8, 7)
    bride((x, PB.y+86, zc+16), UZ, 4.2, 'bronze', 6)
robinet((96, 135, PB.z+32), UY, UZ, 4.2)
tube([(66, PB.y+102, PB.z-11), (66, PB.y+102, -50), (150, PB.y+102, -50), (240, 180, -50)], 5.0, 'cuivre', 8, 9)
# train des pompes, au jour dans la baie tribord : module 20 mm (K-M01). Le pignon du moteur (14 dents) mène la roue de renvoi (36),
# qui mène la roue de la pompe de cale (30) et son compte-tours ; de l'autre côté, la roue du jet des grattoirs (30).
XG = 232.
C = base3((XG, PB.y, PB.z), (0,1,0), (1,0,0))
tige((124, PB.y, PB.z), (242, PB.y, PB.z), 3.4, 'acier_poli')
roue('Pignon_moteur_pompes', 2., 14, 7, C, 'acier', tours=4.0, trou=3.0)
D, p2 = engrener(C, 2., 14, 36, math.radians(184), 0.)
roue('Roue_renvoi', 2., 36, 6, D@Matrix.Rotation(p2, 4, 'Z'), 'laiton', tours=-4.0*14/36, trou=4.0, bras=6)
E, p3 = engrener(D, 2., 36, 30, math.radians(180), p2)
roue('Roue_pompe', 2., 30, 6, E@Matrix.Rotation(p3, 4, 'Z'), 'laiton_mat', tours=4.0*14/30, trou=4.0, bras=5)
F_, p4 = engrener(E, 2., 30, 14, math.radians(180), p3)
roue('Pignon_compteur', 2., 14, 6, F_@Matrix.Rotation(p4, 4, 'Z'), 'laiton', tours=-4.0, trou=3.0)
G_, p5 = engrener(C, 2., 14, 30, 0., 0.)
roue('Roue_jet', 2., 30, 6, G_@Matrix.Rotation(p5, 4, 'Z'), 'laiton', tours=-4.0*14/30, trou=4.0, bras=5)
AXES = [V((XG, M.translation.y, M.translation.z)) for M in (G_, C, D, E, F_)]
balayage('Chapeau_train', [V((243.5, q.y, q.z)) for q in AXES], [(-4,-2), (4,-2), (4,2), (-4,2)], 'peinture_verte', haut=UX)
for k, q in enumerate(AXES):
    if k != 1: tige((193, q.y, q.z), (244, q.y, q.z), 3.6, 'acier_poli', 'Arbre_pompes', 10)
    anneau('Palier_train', (243.5, q.y, q.z), UX, 3, 9, 6, 'bronze', 14); couronne_vis(repere((246.5, q.y, q.z), UX), 6.4, 4, 1.3, 0, 'acier', a0=.78)
    anneau('Palier_paroi', (199, q.y, q.z), UX, 3, 10, 7, 'bronze', 14); graisseur((243.5, q.y, q.z+8.6), UZ, 1.6)
lampe_ampoule((236, 128, 74), (0, -1, -.2), 3.6, puissance=75, portee=5)
tige((236, 143, 76), (236, 128, 74), 2.2, 'fer_noir'); pave((236, 146, 76), (10, 8, 10), 'fonte', 1); tige((236, 146, 76), (250, 154, 76), 2.6, 'fonte')
PD = V((XG, E.translation.y, E.translation.z))
tige((150, PD.y, PD.z), (196, PD.y, PD.z), 3.0, 'acier_poli'); pave((142+12, PD.y, (PD.z-72)/2), (6, 12, PD.z+72), 'fonte', 1.5)
tour('Corps_pompe', [(0,0), (11,0), (13,3), (9,5), (9,42), (12,44), (12,49), (0,52)], repere((170, PD.y, -72), UZ), 'bronze', 16)
tg = tige((170, PD.y, -25), (170, PD.y, 12), 2.2, 'acier_poli', n=10); piston(tg, 12, 4.0*14/30)
pave((162, PD.y, 12), (20, 5, 5), 'fer_noir', 1); 
tube([(170, PD.y-4, -40), (170, PD.y-90, -40), (236, PD.y-90, -40), (236, PD.y-90, 74), (270, PD.y-90, 74), (270, PD.y-90, 62)], 5.0, 'cuivre', 8, 9)
vapeur((270, PD.y-90, 60), (.3, 0, -1), 1.2, .08, 1.2, 'goutte')
# chaîne : brins droits et arc sur le barbotin
with pris(ROOT):
    CH_AV = pivot('chaine_av', (0, -120, 14), ROOT); CH_AR = pivot('chaine_ar', (0, 110, 14), ROOT); CH_ARC = pivot('chaine_arc', (0, 0, ZB), ROOT)
with pris(CH_AV): chaine_maillons([(0,-232,14), (0,-44,16), (0,-33,19), (0,-23,31)], 'acier_poli', s0=0)
with pris(CH_AR): chaine_maillons([(0,23,31), (0,33,19), (0,44,16), (0,165,14)], 'acier_poli', s0=2)
with pris(CH_ARC): chaine_maillons([(0, -(RB+2.5)*math.cos(a), ZB+(RB+2.5)*math.sin(a)) for a in np.linspace(-.1, math.pi+.1, 24)], 'acier_poli', pas=11.2, s0=1)
for y in (-214, 164):
    anneau('Manchon', (0, y, 14), UY, 9, 19, 10, 'bronze', 20); couronne_vis(repere((0, y+(5 if y < 0 else -5), 14), (0, 1 if y < 0 else -1, 0)), 14, 6, 1.6)
# lampe de baie, manomètre, graisseur central, plaque de montage
lampe_ampoule((-90, -205, 70), (0, .7, -.5), 3.8, puissance=110, portee=8)
tige((-90, -217, 74), (-90, -203, 70), 2.4, 'fer_noir')
cadran(repere((150, 164.8, 66), (0,-1,0)), 14, 16, 11, 9.5, animer=(.04, 3))
tube([(150, 166, 52), (150, 166, 42), (96, 165, PB.z+30)], 1.6, 'cuivre')
plaque_id((-130, 164.5, 55), (0,-1,0), [('BARBOTIN 57 T/MIN', 6.2), ('12 MAILLONS LE TOUR', 5.6)], 76, 22, 'laiton')
tour('Bac_graisse', [(0,0), (16,0), (16,34), (18,36), (14,37), (0,36)], repere((-90, 110, -72), UZ), 'laiton_mat', 14)
tube([(-90, 110, -40), (-90, 110, -66), (-30, 70, -66), (-24, 29, -66), (-22, 29, ZB+10)], 2.4, 'cuivre', coude=8)

# ---------------- trappe de rupture (flanc gauche) et son levier de 1,4 m
TRAPPE = pivot('trappe', (-256, -25, 16), ROOT)
with pris(TRAPPE):
    pave((-258, -25, 54), (5, 128, 72), 'acier', 2)
    for y in (-72, -25, 22): pave((-261.5, y, 54), (3, 10, 72), 'fer_noir', 1)
    for y in (-83, 33):
        for z in (26, 82): vis((-260.6, y, z), (-1,0,0), 3.0, 'laiton')
    texte('NE LÂCHE QU’À L’ARRÊT', base3((-265.0, -25, 66), (0,-1,0), (-1,0,0)), 9, 'encre_rouge')
    pave((-263.8, -25, 66), (1.8, 118, 16), 'peinture_creme', .4)
tige((-258, -100, 14), (-258, 50, 14), 4.0, 'acier_poli', 'Axe_trappe', 10)
for y in (-96, 46): anneau('Gond', (-256, y, 15), UY, 4, 8, 14, 'bronze', 12); pave((-252, y, 12), (10, 14, 10), 'bronze', 2)
LEV = pivot('levier', (-232, 122, 100), ROOT)
with pris(LEV):
    tige((-232, 122, 100), (-232, 96, 236), 4.2, 'acier', n=10); tour('Pommeau', [(0,0), (5,0), (8,7), (7,13), (0,15)], repere((-232, 96.5, 233), (0,-.19,1)), 'laiton', 12)
    disque('Secteur_levier', (-232, 122, 100), UX, 13, 8, 'fonte', 16)
    pave((-232, 108, 165), (4, 7, 44), 'peinture_rouge', 1.5)
tige((-240, 122, 100), (-222, 122, 100), 4.5, 'acier_poli', n=10)
for x in (-239, -225): pave((x, 122, 97), (4, 26, 14), 'bronze', 1.5)
tube([(-238, 110, 140), (-250, 60, 100), (-262, 20, 86)], 2.0, 'acier')
for y in (-92, 42):
    anneau('Goupille', (-262, y, 92), UX, 4, 9, 4, 'laiton', 12); tige((-262, y, 92), (-246, y, 92), 3.0, 'acier_poli')
    chaine_simple([(-264, y, 86), (-266, y+14, 60), (-256, y+24, 88)], 'fer_noir', .7, 5.)

# ================= visage de proue
AV = V((0,-1,0))
# écubier : lèvres de bronze, gorge noire, rouleaux
ZE = 40.
def ovale(a, b, y, z=ZE, n=28): return [V((a*math.cos(t), y+.0009*(a*math.cos(t))**2, z+b*math.sin(t))) for t in np.linspace(0, 2*math.pi, n+1)]
tuyau('Levre', ovale(56, 33, -1608), 12., 'bronze', lisse=False, n=12, bouts=False)
tuyau('Levre_int', ovale(42, 22, -1606), 5., 'acier_poli', lisse=False, n=8, bouts=False)
for a in np.arange(10)*math.pi/5+.31:
    c_ = lambda t: V((56*math.cos(t), -1608+.0009*(56*math.cos(t))**2, ZE+33*math.sin(t)))
    tuyau('Collier_levre', [c_(a-.075), c_(a+.075)], 14.2, 'fer_noir', lisse=False, n=10)
    m_ = c_(a); vis((m_.x, m_.y-14, m_.z), (0,-1,0), 3.2, 'laiton')
plaque('Gorge', [[(p.x, p.z-ZE) for p in ovale(44, 24, 0)][:-1]], 2, base3((0, -1601.5, ZE), UX, -UY), 'trou', .2)
plaque('Platine_ecubier', [[(p.x, p.z-ZE) for p in ovale(78, 50, 0)][:-1], [(p.x, p.z-ZE) for p in ovale(46, 26, 0)][:-1]], 5, base3((0, -1601, ZE), UX, -UY), 'fer_noir', 1.2)
rivets([V((68*math.cos(a), -1603.8, ZE+42*math.sin(a))) for a in np.linspace(0, 2*math.pi, 22, endpoint=False)], [AV]*22, 3.4, 'bronze')
rl = disque('Rouleau_ecubier', (0, -1606, ZE-18), UX, 7.5, 76, 'acier_poli', 16); rotor(rl, 2.4)
rivets([V((56*math.cos(a), -1620+.0009*(56*math.cos(a))**2, ZE+33*math.sin(a))) for a in np.linspace(0, 2*math.pi, 16, endpoint=False)+.2], [AV]*16, 3.6, 'acier')
# étrave : barre d'acier à la verticale du nez, rivetée
for z0, z1 in ((84, 232), (-70, -14)):
    pave((0, -1603, (z0+z1)/2), (22, 10, z1-z0), 'acier', 3); ligne((0, -1608.4, z0+10), (0, -1608.4, z1-10), AV, 17, 3.2)
# rangs de rivets de face
for z, pas in ((102, 17), (198, 17), (-28, 22), (-54, 22)):
    for x0, x1 in (((14, 72),) if z > -40 else ())+(((72, 132),) if z > -50 else ())+((132, 182), (182, 221)):
        for s in (1,-1):
            if (z == 198 and x0 < 130 and s < 0): continue
            ligne((s*x0, YF(x0)+.6, z), (s*x1, YF(x1)+.6, z), (s*(YF(x1)-YF(x0))/(x1-x0), -1, 0), pas, 2.8)
for s in (1,-1):
    balayage('Joue_bronze', [V((s*x, YF(x)-3, z)) for x, z in ((14,84), (70,82), (132,72), (182,58), (221,56))], [(-4,-7), (4,-7), (4,7), (-4,7)], 'bronze')
# yeux-hublots : le grand à bâbord, le petit à tribord, chacun sous son volet
def oeil(x, z, r, lum, nom):
    y = YF(x); n = V((0,-1,0)) if abs(x) < 80 else V((.18*np.sign(x), -1, 0)).normalized()
    c = V((x, y+4, z)); F = repere(c, n)
    tour('Embase_oeil', [(r*1.34,0), (r*1.34,7), (r*1.2,11), (r*1.02,11)], F, 'fer_noir', 28)
    couronne_vis(F, r*1.21, 12, r*.055, 10.5, 'bronze')
    tour('Tube_oeil', [(r*1.02,8), (r*1.02,26), (r*1.13,28), (r*1.13,34), (r*.88,35), (r*.84,22)], F, 'laiton', 28)
    tour('Fond_oeil', [(r*1.03,13), (0,13)], F, 'trou', 20)
    tour('Reflecteur', [(r*.84,24), (r*.62,17), (0,14.5)], F, 'laiton_mat', 24)
    tour('Iris', [(r*.13,15), (r*.13,21), (r*.36,21.5), (r*.3,24), (0,24.5)], F, 'lampe', 16)
    tour('Cercle_iris', [(r*.38,20), (r*.48,20), (r*.48,23), (r*.38,23)], F, 'acier', 20)
    for a in (.5, 2.6, 4.2): tige(F@V((r*.82*math.cos(a), r*.82*math.sin(a), 24)), F@V((r*.42*math.cos(a), r*.42*math.sin(a), 22)), r*.035, 'acier')
    tour('Lentille', [(r*.87,27), (r*.6,31.5), (r*.3,34), (0,35)], F, 'verre', 24)
    lampe(F@V((0,0,44)), lum, (1.,.64,.26), 6.0, d=tuple(n), angle=110)
    ancre('regard', F@V((0,0,36)), tuple(n))
    # volet : calotte de tôle sur charnière au-dessus de l'œil
    H = c+n*30+V((0,0,r*1.34)); VL = pivot(nom, H, ROOT)
    with pris(VL):
        def capot(u, v):
            a = np.radians(8)+v*np.radians(164)
            return [c+V((np.cos(a[i])*r*1.24, 0, np.sin(a[i])*r*1.24))+n*(27+u[i]*14) for i in range(len(u))]
        nu_, nv_ = 3, 14
        pts = []
        for i in range(nu_):
            for j in range(nv_):
                a = math.radians(-8+196*j/(nv_-1)); rr = r*(1.38-.05*i)
                pts.append(c+F.to_3x3()@V((rr*math.cos(a), rr*math.sin(a), 25+i*(13-5*math.sin(a)*0))))
        faces = [[i*nv_+j, (i+1)*nv_+j, (i+1)*nv_+j+1, i*nv_+j+1] for i in range(nu_-1) for j in range(nv_-1)]
        maillage('Volet', pts, faces, 'tole_rouillee' if nom == 'volet_petit' else 'peinture_rouge', lisse=60.)
        maillage('Volet_dessous', [c+(p-c)*.985 for p in pts], [f[::-1] for f in faces], 'fer_noir', lisse=60.)
        for i in (0, 2): tuyau('Bord_volet', pts[i*nv_:(i+1)*nv_], r*.05, 'bronze', lisse=False, n=6)
        rivets([pts[nv_+j] for j in range(1, nv_-1, 2)], [(pts[nv_+j]-(c+n*33)).normalized() for j in range(1, nv_-1, 2)], r*.055, 'bronze')
        tige(H+V((-r*.5,0,0)), H+V((r*.5,0,0)), 3.2, 'acier', n=8)
    with pris(VL):   # paupière : secteur de tôle qui masque le haut de la lentille
        zp = .16 if nom == 'volet_grand' else .30; pente = .10 if nom == 'volet_grand' else -.06
        a0 = math.asin(zp); arc = [(r*1.02*math.cos(a), r*1.02*math.sin(a)) for a in np.linspace(a0, math.pi-a0, 12)]
        arc[0] = (arc[0][0], arc[0][1]-pente*r); arc[-1] = (arc[-1][0], arc[-1][1]+pente*r)
        def pf(u, v, w): return c+V((u, 0, v))+n*w
        plaque('Paupiere', [arc], 6, base3(c+n*37, UZ.cross(n), n), 'peinture_rouge' if nom == 'volet_grand' else 'tole_rouillee', .6)
        tuyau('Bord_paupiere', [c+V((u, 0, v))+n*39 for u, v in (arc[0], arc[-1])], 2.0, 'bronze', lisse=False, n=6)
    for s in (1,-1): pave((x+s*r*.55, y-13, z+r*1.42), (7, 34, 8), 'fer_noir', 2)
    return VL
VOLG = oeil(-112, 140, 40, 60, 'volet_grand')
VOLD = oeil(106, 154, 25, 30, 'volet_petit')
# second regard du petit œil : loupe de service sur bras, rapportée
anneau('Loupe', (168, -1594, 118), AV, 13, 18, 6, 'laiton', 18); disque('Loupe_verre', (168, -1594, 118), AV, 13.5, 2, 'verre', 16)
tube([(168, -1592, 101), (168, -1578, 90), (150, -1565, 90)], 3.0, 'acier')
# rouille de larmes sous le grand œil, plaque greffée sous le petit
for dx, h in ((-10, 40), (8, 26)): pave((-112+dx, YF(112)-1.2, 90-h/2+4), (5, 1.6, h*.8), 'tole_rouillee', .3)
pave((112, YF(112)-3, 80), (60, 5, 28), 'zinc', 1.5); rivets([V((x, YF(112)-5.6, z)) for x in (88, 106, 122, 136) for z in (72, 88)], [AV]*8, 2.6, 'bronze')
# purges de dalot (moustache de cuivre) : deux dalots qui crachent au ras de l'eau
for s in (1,-1):
    anneau('Dalot', (s*150, YF(150)-2, 14), AV, 7, 13, 12, 'bronze', 14); disque('Dalot_f', (s*150, YF(150)+1, 14), AV, 8, 3, 'trou', 12)
vapeur((150, YF(150)-9, 10), (.15, -1, -.5), .8, .07, 1.0, 'goutte')

# grattoirs à deux mâchoires sous l'écubier, et jet d'eau
GR = []
for s in (1,-1):
    piv = pivot('grattoir_g' if s < 0 else 'grattoir_d', (s*64, -1632, 12), ROOT, UY); GR.append(piv)
    with pris(piv):
        pts = [(s*64,-1632,12), (s*56,-1634,-16), (s*34,-1636,-34), (s*7,-1636,-36)]
        balayage('Grattoir', lissage(pts, 9), [(-10,-7), (10,-7), (10,7), (-10,7)], 'fer_noir', haut=UY)
        for k in (0,1,2): pave((s*(12+k*13), -1637, -25+k*4.2), (8, 12, 17), 'acier_poli', 2)
        disque('Axe_grattoir', (s*64, -1632, 12), AV, 9, 14, 'bronze', 14); couronne_vis(repere((s*64, -1639.2, 12), AV), 5.5, 4, 1.5)
    pave((s*66, -1616, 14), (16, 32, 16), 'fonte', 3)
    verin((s*120, YF(120)-10, 42), (s*60, -1634, -16), 9, 4.0, .4, pivots=(ROOT, piv))
    pave((s*120, YF(120)-5, 44), (14, 12, 14), 'fonte', 2)
tube([(96, YF(96), -8), (80, -1630, -6), (30, -1668, -26), (12, -1676, -38)], 4.0, 'cuivre', 8)
tour('Buse', [(3.8,0), (6,2), (3,14), (2,14)], repere((12, -1676, -38), (-.5, -.4, -.6)), 'laiton', 10)
vapeur((8, -1682, -46), (-.5, -.3, -.6), 1.6, .12, 2.0, 'goutte')
# la chaîne tendue qui sort de l'eau
CB0, CB1 = V((0,-1836,-150)), V((0,-1602,ZE-7)); UB = (CB1-CB0).normalized()
CH_PROUE = pivot('chaine_proue', (0, -1700, -30), ROOT)
with pris(CH_PROUE): chaine_maillons([CB0-UB*20.8, CB1], 'acier_poli', ech=1.55, pas=10.4)
vapeur((0,-1745,-72), (0,.2,-1), 1.5, .1, .8, 'goutte')

# fourche de dépose sur vérin (bâbord de l'étrave)
FOUR = pivot('fourche', (-176, -1572, 120), ROOT)
with pris(FOUR):
    for dx in (-7, 7): longeron((-176+dx, -1572, 120), (-150+dx, -1668, 64), UX, 11, 8, 5, 0, 'peinture_rouge', 3)
    tige((-188, -1668, 64), (-104, -1668, 64), 6, 'acier', n=10)
    for x in (-134, -106):
        tuyau('Dent', [V((x,-1668,64)), V((x,-1704,62)), V((x,-1716,76)), V((x,-1712,94))], 5.5, 'acier', lisse=False, rayons=[1.1,1,.9,.6], n=8)
    tourillon((-176, -1572, 120), UX, 11, 26, 'bronze', gr=True)
for x in (-194, -158): pave((x, -1556, 118), (8, 36, 30), 'fonte', 3)
tige((-196, -1572, 120), (-156, -1572, 120), 4.6, 'acier_poli', n=10)
pave((-166, -1556, 40), (22, 16, 20), 'fonte', 3)
verin((-166, -1564, 40), (-162, -1622, 92), 12, 5.5, .4, pivots=(ROOT, FOUR))
flexible([(-168, -1560, 52), (-200, -1556, 80), (-196, -1540, 190), (-180, -1530, 212)], 3.2)
# ancre de secours de 300 kg, à tribord, sur son bossoir
tube([(178, -1420, 208), (232, -1430, 262), (282, -1436, 248), (286, -1436, 222)], 8, 'fer_noir', 10, 24)
disque('Poulie_bossoir', (286, -1436, 214), UY, 13, 9, 'bronze', 16)
chaine_maillons([(286,-1436,210), (286,-1436,160)], 'fer_noir', ech=1.1)
anneau('Organeau', (286, -1436, 150), UY, 9, 15, 6, 'fer_noir', 14)
pave((286, -1436, 92), (13, 15, 104), 'fonte', 3); tige((286, -1472, 128), (286, -1400, 128), 6, 'fonte', n=10)
for s in (1,-1):
    tuyau('Bras_ancre', [V((286,-1436,46)), V((286,-1436+s*34,52)), V((286,-1436+s*52,80))], 9, 'fonte', lisse=False, rayons=[1.1,.85,.6], n=10)
    plaque('Patte', [[(-13,-4), (13,-4), (0,24)]], 6, base3((286, -1436+s*52, 80), (0,1,-.45*s), (1,0,0)), 'fonte', 1.5)
    disque('Jas_bout', (286, -1436+s*38, 128), UY, 9, 6, 'fonte', 10)
texte('300 KG', base3((292.55, -1436, 100), (0,0,1), (1,0,0)), 9, 'email_blanc')

# guindeau sur le gaillard : deux étages d'engrenages laiton, poupées, chaîne d'ancre
for x in (-62, 66):
    plaque('Flasque_guindeau', [[(-48,0), (48,0), (30,62), (-20,66)], cercle(-18,22,9), cercle(16,22,7)], 6, base3((x, -1345, ZD(-1345)-6), (0,1,0), (1,0,0)), 'peinture_verte', 1.2)
    for y in (-1382, -1310): vis((x, y, ZD(y)+4), UZ, 3.4, 'laiton')
Z0 = ZD(-1345)+36
A = base3((-40, -1362, Z0), (0,1,0), (-1,0,0))
av_ = set(bpy.data.objects)
ax, wv = train('Guindeau', A, [(.8, 14, 48, math.radians(12))], .0, ep=6.)
for o in set(bpy.data.objects)-av_:
    if o.name.startswith('Arbre'): bpy.data.objects.remove(o)
for o in ax[-1:]:
    y_, z_ = o.translation.y, o.translation.z
    tige((-66, y_, z_), (96, y_, z_), 5.2, 'acier_poli', n=10)
    tour('Tambour', [(8,-30), (20,-30), (21,-27), (12,-22), (10.5,0), (12,22), (21,27), (20,30), (8,30)], repere((10, y_, z_), UX), 'fonte', 20)
    tour('Cable', [(11.5,-19), (14.5,-18)]+[(14.5 if i % 2 else 12.5, -18+i*2.2) for i in range(1, 17)]+[(11.5,19)], repere((10, y_, z_), UX), 'acier', 18)
    anneau('Poupee', (86, y_, z_), UX, 5, 17, 22, 'bronze', 20, 4)
    tube([(10, y_-13, z_+2), (20, y_-90, z_+4), (150, -1420, ZD(-1420)+52), (210, -1430, 252), (282, -1436, 230)], 1.8, 'acier', 6)
tige((-70, ax[0].translation.y, Z0), (-33, ax[0].translation.y, Z0), 4, 'acier_poli', n=10)
tige((-70, ax[0].translation.y, Z0), (-70, ax[0].translation.y-4, Z0+30), 3.2, 'acier'); tige((-84, ax[0].translation.y-4, Z0+30), (-68, ax[0].translation.y-4, Z0+30), 3.4, 'laiton', n=8)

# bittes, filières et plaque du gaillard
def bitte(x, y, z):
    pave((x, y, z+2), (26, 44, 5), 'fonte', 1.2)
    for dy in (-13, 13): tour('Bitte', [(0,0), (8.5,0), (7,22), (11,26), (11,30), (7,33), (0,34)], repere((x, y+dy, z), UZ), 'fonte', 14)
    for dx in (-9, 9):
        for dy in (-18, 18): vis((x+dx, y+dy, z+5), UZ, 2.2, 'acier')
for s in (1,-1):
    for y in (-1456, -1215): bitte(s*(W(y)-30), y, ZD(y)-4)
    for y in (-760, 560): bitte(s*224, y, 95)
    bitte(s*200, 1470, 104)
tuyau('Cordage_acier', [V((s_, y_, z_)) for s_, y_, z_ in ((213,-1456,233), (228,-1340,212), (222,-1228,220))], 2.4, 'acier', n=6)
def garde(pts, h=78., main='laiton_mat'):
    P = [V(p) for p in pts]
    for p in P: tige(p+V((0,0,-4)), p+V((0,0,h)), 2.6, 'fer_noir', n=6); disque('Pomme', p+V((0,0,h+2)), UZ, 4.6, 6, 'laiton', 8, 2); disque('Pied', p+V((0,0,1)), UZ, 6, 3, 'fonte', 8, .8)
    for hh, r, m in ((h, 2.4, main), (h*.55, 1.5, 'fer_noir')): tuyau('Lisse', [p+V((0,0,hh)) for p in P], r, m, lisse=False, n=6)
garde([(x, YF(x)+14, ZD(-1570)-4) for x in (-178, -125, -68)])
garde([(x, YF(x)+14, ZD(-1570)-4) for x in (68, 125, 178)])
for s in (1,-1): garde([(s*(W(y)-12), y, ZD(y)-4) for y in (-1490,-1390,-1300,-1200)])

# potence : sélénium et lanterne qui balaie
P0 = V((24, -1552, 214))
pave((24, -1552, 220), (40, 40, 9), 'fonte', 2); couronne_vis(repere((24, -1552, 225), UZ), 17, 6, 2.6)
tube([(24,-1552,218), (24,-1556,322), (24,-1588,382), (24,-1650,398), (24,-1700,392)], 8.5, 'fer_noir', 10)
for p in ((24,-1556,300), (24,-1590,383)): disque('Bague_potence', p, UZ if p[2] < 340 else (0,-.8,.6), 12, 8, 'laiton', 12)
tube([(24,-1544,232), (24,-1530,250), (24,-1556,316)], 4.0, 'fer_noir', 8)
LANT = pivot('lanterne', (24, -1700, 386), ROOT)
with pris(LANT):
    disque('Tourillon_lant', (24,-1700,386), UZ, 11, 14, 'bronze', 14)
    chaine_maillons([(24,-1700,380), (24,-1700,352)], 'fer_noir', ech=.8)
    c = V((24,-1700,318))
    tour('Toit_lant', [(0,36), (5,34), (10,30), (31,20), (32,17), (24,17)], repere(c, UZ), 'laiton_mat', 8)
    tour('Socle_lant', [(0,-32), (14,-30), (27,-22), (28,-17), (22,-16)], repere(c, UZ), 'laiton', 8)
    for k in range(6):
        a = k*math.pi/3+.52; tige(c+V((23*math.cos(a), 23*math.sin(a), -17)), c+V((23*math.cos(a), 23*math.sin(a), 18)), 2.0, 'laiton', n=6)
    tour('Verre_lant', [(21,-16), (22.5,0), (21,17)], repere(c, UZ), 'verre', 12)
    tour('Flamme', [(0,-11), (6,-7), (7,0), (4,8), (0,12)], repere(c, UZ), 'lampe', 10)
    tige(c+V((0,0,-30)), c+V((0,0,-9)), 2.5, 'laiton')
    disque('Plateau_lant', c+V((0,0,-17)), UZ, 23, 3, 'laiton', 8)
    tour('Reflet', [(21.6,-17), (20,0), (21.4,17)], repere(c, UZ, 0), 'verre_ambre', 12)
    lampe(c, 170, (1.,.66,.3), 14.0)
    for s in (1,-1): tige(c+V((s*31,0,19)), c+V((s*3,0,44)), 1.4, 'fer_noir')
# cellule de sélénium : coupelle sur col de cygne
tube([(24,-1590,386), (-8,-1612,392), (-26,-1640,372)], 3.4, 'laiton', 8)
tour('Coupelle', [(0,-6), (12,-4), (20,6), (21,8), (18,8), (0,4)], repere((-26,-1640,372), (0,-1,-.2)), 'laiton', 20)
disque('Selenium', (-26,-1647,370.6), (0,-1,-.2), 10, 3, 'verre_ambre', 16)
flexible([(-24,-1634,370), (8,-1600,370), (20,-1560,340), (20,-1546,250), (10,-1540,216)], 3.0)

# ================= pont arrière des cales : panneaux, logis, linge
for k, (y0, y1) in enumerate(((190, 470), (478, 752))):
    yc = (y0+y1)/2
    pave((0, yc, 118), (372, y1-y0, 44), 'fer_noir', 2)
    pave((0, yc, 143), (384, y1-y0-6, 8), ('tole', 'tole_rouillee')[k], 2)
    for x in (-145, -48, 48, 145): pave((x, yc, 148.6), (10, y1-y0-10, 4), 'fer_noir', 1)
    pave((0, yc, 150), (384, 9, 3), 'fer_noir', .8)
    for s in (1,-1):
        for y in np.arange(y0+40, y1, 66): pave((s*190, y, 137), (10, 18, 9), 'acier', 2)
        ligne((s*186.2, y0+10, 112), (s*186.2, y1-10, 112), (s,0,0), 30, 2.2)
    for x in (-192, 192):
        ligne((x*.98, y0+8, 147), (x*.98, y1-8, 147), (0,0,1), 24, 2.0, 'bronze')
def logis(cx, cy, lx, ly, h, mat, toit, porte_mat, k):
    z = 147
    pave((cx, cy, z+h/2), (lx, ly, h), mat, 3)
    for x in np.arange(-lx/2+14, lx/2-6, 22):
        for s in (1,-1): pave((cx+x, cy+s*(ly/2+1), z+h/2), (3, 2.4, h-10), mat, .6)
    for s in (1,-1):
        for t in (1,-1):
            pave((cx+s*lx/2, cy+t*ly/2, z+h/2), (6, 6, h+3), 'fer_noir', 1.5)
            ligne((cx+s*(lx/2+3.4), cy+t*ly/2, z+8), (cx+s*(lx/2+3.4), cy+t*ly/2, z+h-8), (s,0,0), 14, 1.6)
    if toit == 'arc':
        n = 14; pts = []
        for y in (cy-ly/2-10, cy+ly/2+10):
            for i in range(n): a = math.pi*i/(n-1); pts.append((cx+(lx/2+9)*math.cos(a), y, z+h-2+lx*.28*math.sin(a)))
        maillage('Toit_arc', pts, [[i, i+1, n+i+1, n+i] for i in range(n-1)], 'zinc', lisse=70.)
        for y, d in ((cy-ly/2, -1), (cy+ly/2, 1)):
            plaque('Pignon', [[((lx/2)*math.cos(math.pi*i/(n-1)), lx*.27*math.sin(math.pi*i/(n-1))) for i in range(n)]], 3, base3((cx, y, z+h-1), (1,0,0), (0,-1,0)), mat, .6)
        for y in (cy-ly/2-9, cy, cy+ly/2+9):
            tuyau('Cercle_toit', [V((cx+(lx/2+10)*math.cos(a), y, z+h-1.4+(lx*.28+1)*math.sin(a))) for a in np.linspace(0, math.pi, 12)], 2.2, 'fer_noir', lisse=False, n=5)
    else:
        Mx = Matrix.Translation((cx, cy, z+h+9))@Matrix.Rotation(math.radians(9), 4, 'Y')
        pave((0, 0, 0), (lx+22, ly+22, 6), 'tole_rouillee', 1.5, Mx)
        for y in np.arange(-ly/2, ly/2+1, 19): pave((0, y, 4), (lx+22, 5, 3), 'tole_rouillee', 1, Mx)
        for s in (1,-1): plaque('Joue_toit', [[(-lx/2,-2), (lx/2,-2), (lx/2, 2 if s > 0 else 2), (-lx/2, 24)]], 3, base3((cx, cy+s*ly/2, z+h), (1,0,0), (0,-1,0)), mat, .6)
    # porte côté bâbord, hublot allumé, poêle
    xx = cx-lx/2
    pave((xx-2, cy-ly*.18, z+44), (5, 46, 86), porte_mat, 3)
    for zz in (z+20, z+68): pave((xx-5, cy-ly*.18+6, zz), (2, 36, 6), 'fer_noir', .8)
    disque('Poignee_logis', (xx-7, cy-ly*.18-14, z+46), UX, 4, 6, 'laiton', 8)
    ancre('porte', (xx-6, cy-ly*.18, z), (-1,0,0), classe='P1', largeur=46, vers='interieur')
    for (px, py, pz, n) in ((xx-2, cy+ly*.27, z+h*.6, (-1,0,0)), (cx+lx*.12, cy-ly/2-2, z+h*.58, (0,-1,0))):
        anneau('Hublot_logis', (px, py, pz), n, 13, 20, 7, 'laiton', 16)
        disque('Lueur_logis', V((px,py,pz))+V(n)*.5, n, 13.5, 3, 'lueur', 14)
        tige(V((px,py,pz))+V(n)*4+V((0,0,-13)), V((px,py,pz))+V(n)*4+V((0,0,13)), 1.3, 'fer_noir')
        couronne_vis(repere(V((px,py,pz))+V(n)*3.6, n), 16.5, 6, 1.3, 0, 'bronze')
    lampe((xx-30, cy+ly*.27, z+h*.6), 25, (1.,.6,.24), 4.0, groupe='logis')
    top = z+h+(lx*.28 if toit == 'arc' else 8)
    px, py = cx+lx*.22, cy+ly*.22
    tube([(px,py,top-18), (px,py,top+38), (px+10,py,top+50)], 7, 'fer_noir', 10, 8)
    disque('Chapeau_poele', (px+10.6, py, top+51), (.3,0,1), 12, 4, 'tole', 12)
    disque('Collier_poele', (px, py, top+2), UZ, 11, 6, 'laiton_mat', 12)
    vapeur((px+12, py, top+54), (.3,0,1), .35, .12, .6, 'fumee')
    plaque_id((xx-4.8, cy-ly*.18, z+74), (-1,0,0), [(f'ALC {k}', 9)], 34, 14, 'email_blanc')
logis(-86, 296, 128, 156, 112, 'peinture_bleue', 'arc', 'tole', 1)
logis(-68, 468, 150, 122, 96, 'tole', 'pente', 'peinture_rouge', 2)
logis(-92, 652, 112, 150, 124, 'peinture_creme', 'arc', 'peinture_verte', 3)
# échelle de coupée et mobilier des logis
for x in (-226, -198): tige((x, 180, 95), (x+8, 196, 160), 2.6, 'acier')
for k in range(4): tige((-224+2*k, 184+k*4, 108+k*14), (-196+2*k, 184+k*4, 108+k*14), 2.0, 'acier')
tour('Tabouret', [(0,30), (19,30), (20,35), (0,36)], repere((55, 320, 147), UZ), 'bronze', 14)
for a in (0, 2.1, 4.2): tige((55+13*math.cos(a), 320+13*math.sin(a), 147), (55+9*math.cos(a), 320+9*math.sin(a), 178), 2.4, 'fer_noir')
ancre('assise', (55, 320, 183), (-1,0,0))
tour('Brasero_pot', [(0,8), (16,8), (23,38), (25,40), (20,40), (14,14), (0,14)], repere((70, 410, 147), UZ), 'fonte', 14)
for a in (0, 2.1, 4.2): tige((70+17*math.cos(a), 410+17*math.sin(a), 147), (70+12*math.cos(a), 410+12*math.sin(a), 160), 2.6, 'fonte')
blocs([(70+rg.uniform(-11,11), 410+rg.uniform(-11,11), 182+rg.uniform(-3,3)) for _ in range(12)], 5, 7)
for _ in range(6): pave((70+rg.uniform(-10,10), 410+rg.uniform(-10,10), 186), (5,5,4), 'braise', 1)
lampe((70, 410, 200), 40, (1.,.45,.15), 4.0, groupe='logis'); vapeur((70,410,190), genre='braises', debit=.3, taille=.05, vitesse=.4)
for k, (x, y) in enumerate(((140, 640), (150, 690), (100, 700))):
    disque('Fut', (x, y, 177), UZ, 23, 60, ('bronze', 'tole_rouillee', 'peinture_verte')[k], 14, 3)
    for z in (158, 196): anneau('Cercle_fut', (x, y, z), UZ, 22, 25, 4, 'fer_noir', 14)
    disque('Bonde', (x+8, y, 208), UZ, 5, 5, 'laiton', 8)

# mât à linge et cordée de mailles
tige((148, 182, 95), (148, 182, 372), 5.5, 'fer_noir', 'Mat', 10); disque('Pomme_mat', (148,182,376), UZ, 9, 10, 'laiton', 12, 3)
disque('Emplanture', (148,182,100), UZ, 15, 12, 'fonte', 12, 2)
for a in (math.pi*.5, math.pi*1.1, 0): tige((148, 182, 300), (148+55*math.cos(a), 182-70*abs(math.sin(a))-20, 97), 1.1, 'acier')
def fil(y): t = (y-182)/(1086-182); return V((148-46*t, y, 366-84*t-38*4*t*(1-t)))
tuyau('Fil_linge', [fil(y) for y in np.linspace(182, 1086, 26)], 1.4, 'acier', lisse=False, n=5)
def habit(k, y, contour, mat):
    p = fil(y); piv = pivot(f'linge_{k}', p, ROOT)
    with pris(piv):
        d = (fil(y+10)-fil(y-10)).normalized()
        Mx = base3(p, d, (1,0,0))
        # contour : (long du fil, vers le bas)
        nx = 1
        pts = [p+d*u*1.3-UZ*v*1.25+V((4*math.sin(u*.16+v*.07)*min(1, v/20), 0, 0)) for u, v in contour]
        cen = sum(pts, V())/len(pts)
        n = len(pts)
        maillage('Habit', [q+V((1.2,0,0)) for q in pts]+[q-V((1.2,0,0)) for q in pts], [list(range(n)), list(range(2*n-1, n-1, -1))]+[[i, n+i, n+(i+1) % n, (i+1) % n] for i in range(n)], mat)
        for a, b in zip(pts, pts[1:]+pts[:1]): tuyau('Ourlet', [a, b], 1.6, 'fer_noir' if mat == 'mailles' else 'mailles', lisse=False, n=4, bouts=False)
        for u in (min(c[0] for c in contour)+5, max(c[0] for c in contour)-5):
            q = fil(y+u*1.3); pave((q.x, q.y, q.z), (8, 5, 16), 'laiton', 1.5)
    return piv
def filet(k, y, l, h):
    p = fil(y); piv = pivot(f'linge_{k}', p, ROOT)
    with pris(piv):
        d = (fil(y+10)-fil(y-10)).normalized()
        def P(u, v): return p+d*u-UZ*(v+4*(v/h)*abs(math.sin(u*.09)))+V((5*math.sin(u*.15+v*.04)*min(1, v/25), 0, 0))
        pas = 11.
        for c_ in np.arange(-l/2-h+pas*.5, l/2, pas):       # deux nappes de fils croisés
            v0, v1 = max(0, -l/2-c_), min(h, l/2-c_)
            if v1-v0 < 6: continue
            for sg in (1, -1): tuyau('Maille', [P(sg*(c_+v), v) for v in np.linspace(v0, v1, 5)], 1.1, 'acier', lisse=False, n=4, bouts=False)
        for u0 in (-l/2, l/2): tuyau('Lisiere', [P(u0, v) for v in np.linspace(0, h, 6)], 2.0, 'fer_noir', lisse=False, n=5)
        for v0 in (0, h): tuyau('Lisiere', [P(u, v0) for u in np.linspace(-l/2, l/2, 9)], 2.2, 'fer_noir', lisse=False, n=5)
        for u0 in (-l/2+6, l/2-6):
            q = fil(y+u0); pave((q.x, q.y, q.z-1), (8, 5, 18), 'laiton', 1.5)
    return piv
def manchon(k, y, r, h, mat):
    p = fil(y); piv = pivot(f'linge_{k}', p, ROOT)
    with pris(piv):
        prof = [(r*.8, 0)]+[((r if i % 2 else r*.72)*(1-.18*i/9), -h*i/9) for i in range(1, 10)]
        tour('Manchon_soufflet', prof+[(q*.86, z) for q, z in prof[::-1]], repere(p-UZ*16, UZ), mat, 12)
        anneau('Bride_manchon', p-UZ*16, UZ, r*.68, r*.94, 6, 'laiton', 14); anneau('Bride_manchon', p-UZ*(16+h), UZ, r*.5, r*.74, 6, 'bronze', 14)
        tige(p+V((0,0,1)), p+V((0,r*.82,-15)), 1.3, 'acier'); tige(p+V((0,0,1)), p+V((0,-r*.82,-15)), 1.3, 'acier')
        pave((p.x, p.y, p.z), (8, 5, 16), 'laiton', 1.5)
    return piv
def drap(k, y, mat):
    p = fil(y); piv = pivot(f'linge_{k}', p, ROOT)
    with pris(piv):
        d = (fil(y+10)-fil(y-10)).normalized(); nu_, nv_ = 11, 6
        pts = [p+d*u-UZ*v*(1+.12*math.sin(u*.07))+V((7*math.sin(u*.14+v*.03)*min(1, v/20), 0, 0)) for u in np.linspace(-44, 44, nu_) for v in np.linspace(0, 80, nv_)]
        F = [[i*nv_+j, (i+1)*nv_+j, (i+1)*nv_+j+1, i*nv_+j+1] for i in range(nu_-1) for j in range(nv_-1)]
        n_ = len(pts)
        maillage('Toile', [q+V((.8,0,0)) for q in pts]+[q-V((.8,0,0)) for q in pts], F+[[n_+i for i in f[::-1]] for f in F], mat, lisse=70.)
        for j in (0, nv_-1): tuyau('Ourlet', [pts[i*nv_+j] for i in range(nu_)], 1.5, 'mailles', lisse=False, n=4)
        for i in (0, nu_-1): tuyau('Ourlet', [pts[i*nv_+j] for j in range(nv_)], 1.5, 'mailles', lisse=False, n=4)
        for u in (-38, 38):
            q = fil(y+u); pave((q.x, q.y, q.z-1), (8, 5, 18), 'laiton', 1.5)
    return piv
LINGE = [filet(0, 262, 76, 104), manchon(1, 376, 19, 92, 'laine_laitier'), manchon(2, 424, 15, 76, 'toile'), drap(3, 522, 'toile'),
         filet(4, 656, 90, 90), manchon(5, 782, 25, 112, 'toile'), drap(6, 906, 'peinture_bleue'), filet(7, 1018, 66, 80)]

# ================= chaufferie : dôme, soupape, cheminée rabattable, soute
tour('Trou_homme', [(0,0), (70,0), (72,5), (66,9), (0,9)], repere((76, 872, 93), UZ), 'fonte', 24)
tour('Dome', [(52,0), (52,44), (48,56), (38,68), (20,76), (0,78)], repere((76, 872, 100), UZ), 'cuivre', 24)
for z in (108, 142): tour('Frette_dome', [(52,-4), (55,-3), (55,3), (52,4)], repere((76,872,z), UZ), 'laiton', 24)
couronne_vis(repere((76,872,100), UZ), 62, 14, 2.8, 2, 'acier')
# soupape à levier et contrepoids
tour('Soupape', [(10,0), (10,10), (6,14), (6,28), (9,30), (9,34), (0,35)], repere((76,872,176), UZ), 'laiton', 14)
tige((60,872,215), (130,872,214), 2.6, 'acier'); tige((76,872,208), (76,872,216), 3, 'acier_poli'); disque('Contrepoids', (126,872,204), UZ, 9, 16, 'fonte', 12, 3)
tige((60,872,215), (60,872,176), 2.4, 'fer_noir'); tige((60,872,178), (74,872,178), 2.4, 'fer_noir')
vapeur((76,872,214), (0,0,1), .9, .16, 1.8, 'vapeur', rythme=.25)
disque('Dos_cadran', (76, 817.5, 150), UY, 20, 5, 'laiton_mat', 12)
cadran(repere((76, 816, 150), (0,-1,.15)), 18, 16, 11, 10, animer=(.03, 2.5)); tube([(76,828,150), (76,814,150)], 5, 'laiton', 8)
tube([(76,916,148), (96,960,152), (96,1070,140), (84,1096,140)], 8, 'cuivre', 10); bride((96,1000,148), UY, 8, 'bronze', 6)
tube([(44,850,150), (10,830,140), (10,775,120), (30,766,60), (96,170,PB.z+32)], 6, 'cuivre', 10)
robinet((10,806,129), (0,-.85,-.5), UZ, 6, 'laiton')
tube([(120,890,130), (180,900,126), (252,900,104), (266,900,70)], 4, 'cuivre', 8)
# cheminée rabattable pour passer sous les ponts (tout pont laisse 4,2 m)
disque('Embase_chem', (-78, 900, 103), UZ, 52, 18, 'fonte', 24, 3); couronne_vis(repere((-78,900,112), UZ), 44, 10, 3)
cheminee((-78, 900, 110), 268, 31, 'tole', brides=4)
anneau('Bande_chem', (-78, 900, 312), UZ, 30.5, 33, 24, 'peinture_rouge', 24)
for s in (1,-1): tourillon((-78+s*40, 900, 142), UX, 9, 16, 'bronze', gr=False)
tige((-126, 900, 142), (-30, 900, 142), 4.5, 'acier', n=10)
for s in (1,-1): pave((-78+s*47, 900, 122), (8, 20, 46), 'fonte', 2)
pave((-78, 950, 132), (40, 32, 26), 'fonte', 5); tige((-78, 925, 140), (-78, 942, 134), 5, 'fonte')
for s in (1,-1): tuyau('Hauban', [V((-78+s*30,900,330)), V((-78+s*150,1030,98))], 1.4, 'acier', n=5); pave((-78+s*150,1030,98), (10,10,8), 'bronze', 2)
vapeur((-78, 900, 382), (0,.25,1), 1.0, .45, 1.6, 'fumee')
vapeur((-78, 900, 380), (0,.25,1), .25, .1, 1.2, 'suie')
# soute à charbon : trappe ouverte, pelletée
pave((-170, 800, 112), (110, 80, 34), 'fer_noir', 3); pave((-170, 800, 130), (96, 66, 3), 'trou', .4)
pave((-170, 854, 152), (112, 6, 56), 'tole_rouillee', 1.5, None)
for x in (-200, -140): anneau('Charniere', (x, 846, 128), UX, 3, 7, 16, 'bronze', 10)
P = [(-170+rg.uniform(-44,44), 800+rg.uniform(-28,28), 132+rg.uniform(0,12)-abs(rg.normal(0,4))) for _ in range(70)]; blocs(P, 6, 10)
texte('SOUTE 900 KG', base3((-170, 759.95, 112), (1,0,0), (0,-1,0)), 12, 'email_blanc')
ancre('interaction', (-170, 750, 110), (0,-1,0), action='charger_soute')
# foyer : porte rougeoyante dans la cloison avant de la timonerie
disque('Porte_foyer', (76, 932, 112), UY, 20, 8, 'fonte', 16)
pave((76, 926, 112), (26, 5, 26), 'braise', 1)
for x in (66, 76, 86): tige((x, 922, 98), (x, 922, 126), 2.0, 'fer_noir')
anneau('Cadre_foyer', (76, 924, 112), UY, 19, 25, 6, 'fer_noir', 16)
lampe((76, 905, 112), 45, (1.,.4,.12), 4.0, groupe='forge')

# ================= timonerie : tôle émaillée 2,4 x 2,6 x 1,9 m, régulateur derrière le hublot
TX, TY0, TY1, TZ = 18., 1056., 1316., 285.
def mur(c, d, mat='peinture_verte'): pave(c, d, mat, 2.5)
# face avant ajourée d'un grand hublot
plaque('Face_tim', [[(-120,0), (120,0), (120,190), (-120,190)], cercle(34, 116, 50)], 6, base3((TX, TY0, 95), (1,0,0), (0,-1,0)), 'peinture_verte', 1.5)
mur((TX, TY1, 190), (240, 6, 190))
for s in (1,-1):
    plaque('Flanc_tim', [[(-130,0), (130,0), (130,190), (-130,190)], rectangle(62, 66, 8, -56, 122), rectangle(62, 66, 8, 34, 122)], 6, base3((TX+s*117, 1186, 95), (0,1,0), (1,0,0)), 'peinture_verte', 1.5)
    for y in (1130, 1220):
        x = TX+s*120
        plaque('Cadre_fen', [rectangle(74, 78, 11), rectangle(58, 62, 6)], 4, base3((x, y, 217), (0,s,0), (s,0,0)), 'laiton', .8)
        pave((TX+s*115, y, 217), (2, 62, 66), 'vitre_sale', .4); pave((x, y, 217), (2.4, 3, 62), 'laiton_mat', .6); pave((x, y, 222), (2.4, 58, 3), 'laiton_mat', .6)
        rivets([V((x+s*2.2, y+dy, 217+dz)) for dy in (-33, 0, 33) for dz in (-35, 35)], [V((s,0,0))]*6, 2.0, 'bronze')
    pave((TX+s*121, 1186, 148), (3, 262, 22), 'peinture_creme', .8)
    for y in (1066, 1176, 1306): pave((TX+s*121, y, 190), (4, 9, 190), 'fer_noir', 1)
    for z in (104, 164, 276): ligne((TX+s*121.6, 1066, z), (TX+s*121.6, 1306, z), (s,0,0), 20, 2.0)
    for y in (1052.6, 1319.4):
        n = -1 if y < 1100 else 1
        pave((TX+s*117, y-n*3, 190), (10, 10, 192), 'fer_noir', 2)
for z in (104, 276):
    for y, n in ((TY0-3.4, -1), (TY1+3.4, 1)): ligne((TX-108, y, z), (TX+108, y, z), (0,n,0), 18, 2.0)
pave((TX, TY0-3, 148), (238, 3, 22), 'peinture_creme', .8)
pave((TX, 1186, 98), (238, 260, 4), 'plaque_sol', .6)
# porte arrière
pave((TX-40, TY1+5, 178), (70, 5, 160), 'peinture_rouge', 4)
anneau('Hublot_porte', (TX-40, TY1+8, 222), UY, 14, 20, 5, 'laiton', 16); disque('Vitre_porte', (TX-40, TY1+8, 222), UY, 14.5, 2, 'lueur', 14)
disque('Bouton', (TX-16, TY1+10, 170), UY, 4.5, 6, 'laiton', 10)
ancre('porte', (TX-40, TY1+10, 97), (0,1,0), classe='P2', largeur=70, vers='interieur')
# toit bombé à débord
n = 16; pts = []
for y in (TY0-24, TY1+14):
    for i in range(n): u = -1+2*i/(n-1); pts.append((TX+u*138, y, TZ+22*(1-u*u)))
maillage('Toit_tim', pts, [[i, n+i, n+i+1, i+1] for i in range(n-1)], 'tole', lisse=70.)
maillage('Toit_tim_dessous', [(x, y, z-4) for x, y, z in pts], [[i, i+1, n+i+1, n+i] for i in range(n-1)], 'fer_noir', lisse=70.)
for y in (TY0-24, 1100, 1180, 1260, TY1+14):
    tuyau('Membrure_toit', [V((TX+u*139, y, TZ+22*(1-u*u)-1)) for u in np.linspace(-1, 1, 13)], 3.0, 'bronze' if y in (TY0-24, TY1+14) else 'fer_noir', lisse=False, n=6)
for s in (1,-1): tige((TX+s*138, TY0-24, TZ-1), (TX+s*138, TY1+14, TZ-1), 3.0, 'bronze')
# grand hublot, régulateur à boules derrière
F = repere((TX+34, TY0-3, 211), (0,-1,0))
tour('Cadre_hublot', [(49,-2), (64,-1), (64,8), (59,12), (51,12), (49,6)], F, 'laiton', 36)
couronne_vis(F, 57, 14, 2.6, 12, 'bronze')
tour('Vitre_hublot', [(50,6), (25,9), (0,10)], F, 'verre', 28)
RX, RY = TX+34, TY0+30
tour('Socle_reg', [(0,0), (26,0), (24,8), (10,14), (8,40), (0,40)], repere((RX,RY,100), UZ), 'fonte', 16)
tige((RX,RY,100), (RX,RY,252), 3.6, 'acier_poli', n=10)
axe_r = tour('Douille_reg', [(0,0), (9,0), (9,12), (5,16), (0,16)], repere((RX,RY,226), UZ), 'laiton', 14); rr = rotor(axe_r, 1.6)
with pris(rr):
    for s in (1,-1):
        tige((RX,RY,238), (RX+s*30,RY,206), 2.4, 'laiton'); disque('Boule', (RX+s*31,RY,204), UZ, 11, 18, 'laiton', 14, 6); tige((RX+s*20,RY,216), (RX,RY,196), 2.0, 'acier')
    anneau('Manchon_reg', (RX,RY,196), UZ, 4, 10, 12, 'bronze', 14)
A = base3((RX, RY-2, 152), (1,0,0), (0,-1,0))
av_ = set(bpy.data.objects)
axr, _ = train('Regulateur', A, [(.4, 16, 44, math.radians(195))], .2, ep=3.5)
for o in set(bpy.data.objects)-av_:
    if o.name.startswith('Arbre'): bpy.data.objects.remove(o)
for Q in axr: q = Q.translation; tige((q.x, q.y-4, q.z), (q.x, RY+10, q.z), 1.8, 'acier_poli', n=8)
pave((RX-16, RY+10, 152), (76, 5, 50), 'fonte', 1.5); tige((RX-16, RY+10, 100), (RX-16, RY+10, 130), 5, 'fonte')
lampe((TX-30, 1150, 250), 55, (1.,.68,.32), 6.0, groupe='logis'); disque('Ampoule_tim', (TX-30,1150,262), UZ, 8, 14, 'lampe', 10, 4); tige((TX-30,1150,268), (TX-30,1150,302), 1.6, 'fer_noir')
# barre et cames de l'esprit, visibles par les fenêtres
for k, y in enumerate((1180, 1210, 1240)):
    disque('Came', (TX+60, y, 186), UY, 24-3*k, 7, ('laiton', 'laiton_mat', 'bronze')[k], 16); 
tige((TX+60, 1165, 186), (TX+60, 1255, 186), 3.4, 'acier_poli', n=8); pave((TX+60, 1210, 130), (30, 90, 70), 'peinture_noire', 4)
# face avant : plaque, compteur, main courante
plaque_id((TX-66, TY0-3.05, 226), (0,-1,0), [('PEN III-0017', 9), ('17 PIÈCES', 7), ('AUCUNE NEUVE', 7)], 66, 44, 'laiton')
cadran(repere((TX-72, TY0-2.9, 172), (0,-1,0)), 14, 100, 80, 34, animer=(.02, 1))
tube([(TX-108,TY0-4,118), (TX-108,TY0-12,122), (TX-108,TY0-12,262), (TX-108,TY0-4,266)], 2.6, 'laiton', 8, 6)
# sifflet à deux tons sur le toit
tube([(84,1096,140), (84,1096,294), (TX+40,1110,318), (TX+40,1110,320)], 5.0, 'cuivre', 8, 9)
tige((TX+16,1110,320), (TX+66,1110,320), 5.4, 'laiton', n=10)
for x, h, r in ((TX+20, 62, 9), (TX+62, 44, 12)):
    tour('Sifflet', [(3,0), (6,4), (r*.6,8), (r,10), (r,h), (r*1.15,h+2), (r*.6,h+8), (0,h+10)], repere((x,1110,320), UZ), 'laiton', 14)
    anneau('Fente_sifflet', (x,1110,338), UZ, r*.9, r*1.02, 3, 'trou', 12, .3)
vapeur((TX+20, 1102, 340), (-.2,-.8,.5), 1.3, .14, 3.0, 'vapeur', rythme=.3)
vapeur((TX+62, 1102, 340), (.2,-.8,.5), 1.0, .2, 2.4, 'vapeur', rythme=.18)
# tuyau de poêle et feu de route
tube([(TX-84,1270,300), (TX-84,1270,362)], 10, 'fer_noir', 10); disque('Capuchon', (TX-84,1270,364), UZ, 17, 5, 'tole', 12)
vapeur((TX-84,1270,372), genre='fumee', debit=.25, taille=.1, vitesse=.5)
ancre('poste', (-160, 1186, 97), (1,0,0), metier='marinier')

# ================= poupe : écubier, chaîne qui retombe, gouvernail à vérin, purge
XS = -84.
tuyau('Levre_ar', [V((XS+40*math.cos(t), 1606, 44+26*math.sin(t))) for t in np.linspace(0, 2*math.pi, 29)], 9., 'bronze', lisse=False, n=10, bouts=False)
disque('Gorge_ar', (XS, 1601, 44), UY, 33, 3, 'trou', 20)
anneau('Platine_ar', (XS, 1601, 44), UY, 34, 52, 4, 'fer_noir', 24); couronne_vis(repere((XS,1604,44), UY), 45, 12, 3.2, 0, 'bronze')
rl = disque('Rouleau_ar', (XS, 1608, 28), UX, 7, 58, 'acier_poli', 14); rotor(rl, 2.7)
queue = [V((XS, 1602+t*280, 36-200*(1-(1-t)**2.1))) for t in np.linspace(0, 1, 14)]
CH_POUPE = pivot('chaine_poupe', (XS, 1700, -40), ROOT)
with pris(CH_POUPE): chaine_maillons(queue, 'acier_poli', ech=1.55)
GOUV = pivot('gouvernail', (70, 1622, 0), ROOT)
with pris(GOUV):
    plaque('Safran', [[(0,-118), (170,-112), (196,-60), (190,4), (120,14), (0,8)]], 9, base3((70, 1626, 0), (0,1,0), (1,0,0)), 'fer_noir', 2)
    for z in (-96, -50, -8): pave((70, 1700, z), (15, 140, 11), 'tole_rouillee', 2); ligne((77.6, 1640, z), (77.6, 1764, z), (1,0,0), 20, 2.6)
    tige((70, 1622, -124), (70, 1622, 178), 9, 'acier', 'Meche', 12)
    disque('Secteur_barre', (70,1622,170), UZ, 17, 14, 'bronze', 16)
    longeron((70,1622,178), (126,1568,178), UZ, 14, 9, 7, 0, 'peinture_rouge', 1)
    disque('Axe_barre', (126,1568,178), UZ, 5, 24, 'acier_poli', 10)
for z in (18, 96):
    anneau('Aiguillot', (70,1622,z), UZ, 9, 16, 15, 'bronze', 14); pave((70,1606,z), (30, 22, 11), 'fonte', 2)
verin((200, 1440, 172), (126, 1568, 172), 17, 7, .42, prises=False, pivots=(ROOT, GOUV))
pave((200, 1440, 135), (30, 30, 64), 'fonte', 4); disque('Pivot_verin', (200,1440,170), UZ, 8, 22, 'acier_poli', 10)
# servomoteur à tiroir et accumulateur à 80 bar
tour('Accu', [(0,0), (24,2), (30,12), (30,78), (24,88), (0,90)], repere((170, 1360, 100), UZ), 'fonte', 18)
for z in (124, 166): anneau('Frette_accu', (170,1360,z), UZ, 29, 33, 8, 'laiton_mat', 18)
cadran(repere((170, 1330.6, 150), (0,-1,0)), 10, 120, 100, 80)
tube([(170,1360,184), (170,1360,204), (196,1420,204), (200,1440,170)], 3.4, 'cuivre', 8, 8)
tube([(146,1360,104), (140,1330,104), (110,1320,120), (90,1318,120)], 3.4, 'cuivre', 8, 8)
# purge de poupe (quand on l'insulte)
tube([(150,1300,120), (196,1500,122), (168,1580,112), (168,1618,104)], 6, 'cuivre', 10)
robinet((188,1466,121.5), (.21,1,0), UZ, 6, 'laiton')
tour('Tuyere_purge', [(6,0), (8,3), (11,20), (8,20)], repere((168,1616,104), (0,1,.15)), 'laiton', 14)
vapeur((168,1640,108), (0,1,.2), 1.2, .18, 2.4, 'vapeur', rythme=.12)
ligne_p = [(s*(W(y)-12), y, ZD(y)-3) for s, y in ((-1,1310), (-1,1440), (-1,1580))]
garde(ligne_p, 92)
garde([(x, 1584, 110) for x in (-130, -30, 40)], 92)
garde([(x, y, ZD(y)-3) for x, y in ((140, 1584), (212, 1500), (232, 1400), (236, 1320))], 92)
# nom et port au tableau, lanterne de poupe
pave((-20, 1603.6, 92), (170, 4, 24), 'laiton_mat', 1.2); texte('GRANDE-BERTHE', base3((-20, 1606, 92), (-1,0,0), (0,1,0)), 17, 'encre')
lampe_ampoule((-200, 1500, 176), (0,0,1), 4.0, puissance=50, portee=7)
tige((-200,1500,98), (-200,1500,178), 3.4, 'fer_noir'); disque('Chapeau_feu', (-200,1500,208), UZ, 18, 5, 'laiton_mat', 12)
tige((-214,1500,206), (-214,1500,170), 1.2, 'fer_noir'); tige((-214,1500,171), (-200,1500,176), 1.6, 'fer_noir')

# ---------------- ancres de jeu
ancre('interaction', (-266, -25, 60), (-1,0,0), action='rendre_la_chaine')
ancre('interaction', (-200, 1186, 100), (1,0,0), action='payer_le_passage')
ancre('prise_vapeur', (262, 900, 90), (1,0,0))
for i, (p, l) in enumerate((((-215,-1100,95), 'b'), ((-215,-250,95), 'a,c'), ((-215,180,95), 'b,d'), ((-215,760,95), 'c,e'), ((-200,1050,95), 'd,f'), ((-180,1400,100), 'e'))):
    ancre('chemin', p, id='abcdef'[i], liens=l)
for y in (-900, 500):
    ancre('accroche', (-252, y, 100), (-1,0,0), sorte='amarre')

# ================= tout suit la coque
for o in bpy.data.objects:
    if o.type in ('MESH', 'CURVE', 'FONT') and not o.get('huile'):
        n = o.name.split('.')[0]
        o['suie'] = .75 if n in ('Tas', 'Blocs', 'Cheminee', 'Coque', 'Toit_tim') else .45 if n.startswith(('Pont', 'Toit', 'Capot')) else .3
        if n in ('Barbotin', 'Joue_barbotin', 'Arbre_barbotin', 'Roue_63', 'Pignon_15', 'Cylindre', 'Palier'): o['huile'] = .6
attacher([o for o in bpy.data.objects if o.parent is None and o is not ROOT], ROOT)

# ================= cycles
def glisser(t, duree, vitesse, pas): return ((t*round(duree*vitesse/pas)) % 1.)*pas
def base_houle(t, a=1.):
    placer(ROOT, dz=3.2*a*onde(t), rx=.22*a*onde(t,1,.27), ry=.45*a*onde(t,2,.1)+.12*a*onde(t,3,.6))
def chaines(t, duree):
    d = glisser(t, duree, 118.9, 20.8)
    placer(CH_AV, dy=d); placer(CH_AR, dy=d); tourner(CH_ARC, x=-d/20.8*60)
    k = glisser(t, duree, 118.9, 32.24); p = UB*k; placer(CH_PROUE, p.x, p.y, p.z)
    placer(CH_POUPE, dy=k*.83, dz=-k*.55)
def linge(t, a, k=1):
    for i, p in enumerate(LINGE): tourner(p, y=a*onde(t, k, i*.137)+a*.4*onde(t, 2*k+1, i*.31), x=a*.25*onde(t, k+1, i*.21))
def volets(g, d): tourner(VOLG, x=g); tourner(VOLD, x=d)
pic = lambda t, c, l: max(0., 1-((t-c)/l)**2)**2
def repos(t):
    base_houle(t); linge(t, 6)
    souffle = .5-.5*math.cos(2*math.pi*t)
    volets(5+6*souffle-46*pic(t,.62,.06), 2+4*souffle-40*pic(t,.66,.05))
    tourner(LANT, z=24*onde(t), x=2.5*onde(t,2)); tourner(GOUV, z=4*onde(t,1,.3))
    for i, p in enumerate(GR): tourner(p, z=(1 if i == 0 else -1)*3*souffle)
def marche(t):
    d = 2.1; base_houle(t, .6); chaines(t, d); linge(t, 8, 1)
    volets(12+2*onde(t,2), 8+2*onde(t,2,.3)); tourner(LANT, x=5*onde(t,2), z=6*onde(t))
    tourner(GOUV, z=7*onde(t))
    for i, p in enumerate(GR): tourner(p, z=(1 if i == 0 else -1)*(-2+2.5*onde(t,6,i*.5)))
def parle(t):
    base_houle(t, .5); linge(t, 9, 2)
    s = pic(t,.2,.16)+pic(t,.55,.09)+pic(t,.74,.09)
    volets(-30*s+5, -36*(pic(t,.3,.1)+pic(t,.62,.14))+3)
    for i, p in enumerate(GR): tourner(p, z=(1 if i == 0 else -1)*13*s)
    placer(ROOT, dz=3.2*.5*onde(t)-3*s, rx=-.5*s+.11*onde(t,1,.27), ry=.22*onde(t,2,.1))
    tourner(LANT, x=12*s, z=10*onde(t,2))
def travail(t):                       # rendre la chaîne : levier, trappe, fourche
    base_houle(t, .5); linge(t, 5)
    o = lisse_(min(1, max(0, (t-.08)/.2)))-lisse_(min(1, max(0, (t-.72)/.2)))
    l = lisse_(min(1, max(0, t/.12)))-lisse_(min(1, max(0, (t-.7)/.14)))
    tourner(LEV, x=38*l); tourner(TRAPPE, y=-96*o)
    f = lisse_(min(1, max(0, (t-.25)/.22)))-lisse_(min(1, max(0, (t-.6)/.22)))
    tourner(FOUR, x=-30*f); tourner(GOUV, z=16*o); volets(8*o, 6*o); tourner(LANT, z=-38*o)
def peur(t):
    base_houle(t, 1.6); linge(t, 13, 3); volets(-42+3*onde(t,7), -40+3*onde(t,9))
    tourner(LANT, z=75*onde(t,2), x=8*onde(t,4)); tourner(GOUV, z=18*onde(t,2))
    for i, p in enumerate(GR): tourner(p, z=(1 if i == 0 else -1)*10*abs(onde(t,3)))
cycle('repos', 6., repos)
cycle('marche', 2.1, marche, avance=2.5)
cycle('parle', 3.2, parle)
cycle('travail', 6., travail)
cycle('peur', 2.4, peur)

exporter(dict(titre='Péniche vivante', nom_propre='Grande-Berthe', resume='Coque rivetée qui se hale en avalant la chaîne du canal', fiche='docs/bestiaire/nageurs/peniche-vivante.md', metier='porteuse de charbon'),
         taille=(0, 0, 0), au_sol=False, tolerer=('Graduation', 'Ampoule', 'Filament'))
