"""Borne de garde VIL-TRANS-RUE-04 : fonte pleine à chapeau de bronze, coulée dans un dé de brique.
Aucune énergie ni mouvement : sa masse arrête la roue avant le mur. Le choc part en chaleur et en copeaux dans la fonte.
Entretien : la voirie cercle la fente d'une frette, rescelle la brique, remplace les vis du chapeau, refrappe le numéro.
Repère : l'avant (-Y) est la rue ; les fiacres arrivent par +X ; le mur est derrière."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter; from mathutils.bvhtree import BVHTree; import bmesh
demarrer('borne_garde', 'objet')
rg = np.random.default_rng(34)

PENCHE = V3((-.011, .022, 0))                                   # un moyeu l'a repoussée vers le mur et jamais on ne l'a redressée
def P(th, r, z):
    a = math.radians(th); return V3((r*math.cos(a), r*math.sin(a), z))+PENCHE*max(0., z-1.5)
def ecart(a, b): return (a-b+180) % 360-180

def peau(nom, anneaux, mats, lisse=38., sommet=None):
    """anneaux : liste de listes de points (un tour chacun) ; mats(k, i) -> matière de la maille"""
    n = len(anneaux[0]); V = [p for a in anneaux for p in a]; F = []; noms = []
    for k in range(len(anneaux)-1):
        for i in range(n):
            j = (i+1) % n; F.append((k*n+i, k*n+j, (k+1)*n+j, (k+1)*n+i)); noms.append(mats(k, i))
    if sommet is not None:
        V.append(sommet[0]); b = (len(anneaux)-1)*n
        for i in range(n): F.append((b+i, b+(i+1) % n, len(V)-1)); noms.append(sommet[1](i))
    ordre = list(dict.fromkeys(noms)); o = maillage(nom, V, F, ordre[0], lisse=lisse)
    for m in ordre[1:]: o.data.materials.append(M[m])
    for f, m in zip(o.data.polygons, noms): f.material_index = ordre.index(m)
    return o

# ---------------------------------------------------------------- fût : bourrelet, taille creusée, gorge ; les entailles
TH = [0, 18, 36, 54, 72, 90, 108, 126, 144, 162, 180, 198, 211, 224, 237, 252, 270, 283, 296, 308, 318, 327, 336, 347]
def rayon(z):
    return float(np.interp(z, [0, 4.4, 6.2, 9, 24, 36, 43.6, 44.6, 46.9], [11.4, 11.4, 10.55, 10.1, 9.05, 8.7, 8.95, 10.05, 9.6]))
# entailles : (angle du fond, ouverture côté choc, côté fuite, cote, pente par 90°, demi-hauteur, profondeur, matière)
MOYEU = [(324, 27, 56, 36.4, 4.5, 2.7, 3.1, 'acier'),          # la fraîche : le métal est à vif
         (312, 34, 36, 29.6, 2.0, 1.7, 1.3, 'tole_rouillee'),
         (224, 40, 30, 33.0, -3.4, 2.3, 2.0, 'tole_rouillee')]
def fenetre(e, th):
    d = ecart(th, e[0]); w = e[1] if d > 0 else e[2]; s = abs(d)/w
    return 0. if s >= 1 else (1-s*s)**.6
def cote(e, th): return e[3]+e[4]*ecart(th, e[0])/90
def cotes_entaille(e, th): zc, h = cote(e, th), e[5]; return [zc-h, zc-.45*h, zc+.45*h, zc+h]
def niveaux(th):
    if 265 < th or th < 90: return cotes_entaille(MOYEU[1], th)+cotes_entaille(MOYEU[0], th)    # flanc droit
    return [22.0, 27.0]+cotes_entaille(MOYEU[2], th)+[38.0, 41.0]
HAUT = [43.6, 44.6, 46.9]
COL = []
for th in TH:
    eau = 2.3+1.0*math.sin(math.radians(th*3+20))+.6*math.sin(math.radians(th*7))   # la ligne que laisse l'eau de fonte
    zs = [0, eau, 4.4, 6.2]+niveaux(th)+HAUT; col = []
    for k, z in enumerate(zs):
        creux, mat = 0., None
        for e in MOYEU:
            f = fenetre(e, th); dz = abs(z-cote(e, th))
            if f and dz < e[5]:
                c = e[6]*f*min(1., (e[5]-dz)/(e[5]*.55))
                if c > creux: creux, mat = c, e[7]
        col.append((z, rayon(z)-creux, creux, mat))
    COL.append(col)
ANN = [[P(TH[i], COL[i][k][1], COL[i][k][0]) for i in range(len(TH))] for k in range(len(COL[0]))]
def mat_fut(k, i):
    j = (i+1) % len(TH)
    q = [COL[i][k], COL[j][k], COL[i][k+1], COL[j][k+1]]
    plat = [c for c in q if c[2] > .45]
    if len(plat) >= 3 and max(c[2] for c in q)-min(c[2] for c in q) < 2.2: return plat[0][3]     # le fond de la morsure
    if k == 0: return 'tole_rouillee'
    return 'fonte'
peau('Fut', ANN, mat_fut, lisse=34.)

FUT = bpy.context.scene.objects['Fut'].data
ARBRE = BVHTree.FromPolygons([v.co for v in FUT.vertices], [list(f.vertices) for f in FUT.polygons])
def surf(th, z, sort=0.):
    """point posé sur la peau du fût (lancer de rayon vers l'axe) à l'angle th et à la cote z"""
    n = V3((math.cos(math.radians(th)), math.sin(math.radians(th)), 0)); axe = PENCHE*max(0., z-1.5)+UZ*z
    return ARBRE.ray_cast(axe+n*30, -n)[0]+n*sort

# ---------------------------------------------------------------- chapeau de bronze : jupe, rainure, calotte où l'on s'assied
TC = list(range(0, 360, 18))
PROF = [(8.0, 46.4), (11.5, 46.7), (12.05, 48.1), (11.45, 49.5), (10.35, 49.8), (10.3, 52.4), (8.55, 57.6), (5.4, 59.45)]
def galbe(z): return float(np.interp(z, [52.4, 55.0, 56.4, 57.6], [10.3, 9.8, 9.25, 8.55]))
def coup(th, z):                                               # la jupe matée d'un côté par une ridelle
    return -.95*math.exp(-(ecart(th, 327)/17)**2-((z-48.4)/1.6)**2)
CH = [[P(th, r+coup(th, z), z) for th in TC] for r, z in PROF]
# limite du poli : seul le siège brille ; la langue descend côté rue, là où l'on se laisse glisser
def siege(th): return 55.6+1.3*math.sin(math.radians(th))+.55*math.sin(math.radians(th*3+70))-1.5*math.exp(-(ecart(th, 262)/30)**2)
CH.insert(6, [P(th, galbe(siege(th)), siege(th)) for th in TC])
CH[7][13] = P(TC[13], 7.7, 56.9)                               # un enfoncement, pris un soir de Purge
def mat_chap(k, i):
    if k == 3: return 'fer_noir'                               # la rainure garde la suie
    return 'laiton' if k >= 6 else 'bronze'
peau('Chapeau', CH, mat_chap, lisse=46., sommet=(P(0, 0, 59.95), lambda i: 'laiton'))

# une soufflure de coulée, bouchée à la fonderie par une pastille de cuivre matée
def sur_chapeau(th, z, sort):
    c = bpy.context.scene.objects['Chapeau']; n = V3((math.cos(math.radians(th)), math.sin(math.radians(th)), 0)); axe = PENCHE*(z-1.5)+UZ*z
    q = BVHTree.FromPolygons([v.co for v in c.data.vertices], [list(f.vertices) for f in c.data.polygons]).ray_cast(axe+n*30, -n)[0]; return q+n*sort
PB = [sur_chapeau(th, z, .13) for th, z in ((279, 50.5), (287, 50.1), (293, 51.1), (289, 52.4), (281, 52.2))]
PB += [sur_chapeau(286, 51.3, .28), sur_chapeau(286, 51.3, -.5)]
maillage('Bouchon', PB, [(i, (i+1) % 5, 5) for i in range(5)]+[((i+1) % 5, i, 6) for i in range(5)], 'cuivre', lisse=20.)

# ---------------------------------------------------------------- vis fendues de la jupe (K-M05) : une manque, une dépareillée
def nj(th): return V3((math.cos(math.radians(th)), math.sin(math.radians(th)), 0))
def pan_jupe(th, z, sort):
    t = (th % 360)/18; i = int(t); u = t-i
    r = float(np.interp(z, [46.7, 48.1, 49.5], [11.5, 12.05, 11.45]))
    return P(TC[i], r+coup(TC[i], z), z).lerp(P(TC[(i+1) % len(TC)], r+coup(TC[(i+1) % len(TC)], z), z), u)+nj(th)*sort
def tete(p, n, r, mat, a=0., fendue=True, k=6):
    Mx = repere(p, n, a)
    V = [Mx@V3((q*math.cos(2*math.pi*i/k), q*math.sin(2*math.pi*i/k), h)) for q, h in ((r*1.1, -r*.5), (r*.85, r*.55)) for i in range(k)]
    maillage('Vis', V, [(i, (i+1) % k, (i+1) % k+k, i+k) for i in range(k)]+[tuple(range(k, 2*k))], mat, lisse=25.)
    if fendue: maillage('Fente', [Mx@V3((x*r*.82, y*r*.17, r*(.55+.05*y))) for x, y in ((-1,-1), (1,-1), (1,1), (-1,1))], [(0,1,2,3)], 'trou')
for th, r, mat, a, fd in ((252, .85, 'acier', .5, True), (351, .85, 'acier', 1.9, True), (135, .85, 'acier', 1.1, True), (45, .7, 'laiton_mat', .3, False)):
    tete(pan_jupe(th, 48.0, -.02), nj(th), r, mat, a, fd, 6 if fd else 4)
Mt = repere(pan_jupe(297, 48.0, 0), nj(297))
maillage('Trou_vis', [Mt@V3((.6*math.cos(i*math.pi/3), .6*math.sin(i*math.pi/3), .07)) for i in range(6)]+[Mt@V3((0, 0, .06)), Mt@V3((0, 0, -.3))], [(i, (i+1) % 6, 6) for i in range(6)]+[((i+1) % 6, i, 7) for i in range(6)], 'trou')   # la quatrième vis n'a pas été remplacée

def fondre(o):
    """une rayure fait corps avec le fût qui la porte"""
    fut = bpy.context.scene.objects['Fut']; m = o.data.materials[0]
    if m not in list(fut.data.materials): fut.data.materials.append(m)
    bm = bmesh.new(); bm.from_mesh(fut.data); n = len(bm.faces); bm.from_mesh(o.data); bm.faces.ensure_lookup_table()
    for f in list(bm.faces)[n:]: f.material_index = list(fut.data.materials).index(m)
    bm.to_mesh(fut.data); bm.free(); bpy.data.objects.remove(o)
def rayure(pts, w, mat):
    """trait laissé par un moyeu : (angle, cote), effilé aux deux bouts, suit le creux des morsures"""
    pts = [p for a, b in zip(pts, pts[1:]) for p in (a, ((a[0]+b[0])/2, (a[1]+b[1])/2))]+[pts[-1]]
    V = []
    for k, (th, z) in enumerate(pts):
        e = w*(.15 if k in (0, len(pts)-1) else 1)
        V += [surf(th, z-e/2, .13), surf(th, z+e/2, .13)]
    F = [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(len(pts)-1)]
    fondre(maillage('Rayure', V, F if pts[-1][0] > pts[0][0] else [f[::-1] for f in F], mat))
rayure([(350, 40.6), (338, 41.2), (326, 40.9), (311, 40.2)], .6, 'acier_poli')
rayure([(347, 33.0), (333, 32.6), (316, 32.0)], .45, 'acier_poli')
rayure([(304, 34.3), (290, 33.3), (276, 32.3), (262, 31.6)], .9, 'peinture_verte')          # la peinture d'une caisse, au bout de la course
rayure([(207, 36.8), (222, 36.9), (237, 36.1)], .3, 'acier')

# ---------------------------------------------------------------- frette : la fente partie de l'entaille fraîche est bridée
ZF, HF = 13.2, 2.6
def bague(th, dr, z): z += .25*math.sin(math.radians(th-200)); return surf(th, z, dr)
FR = [[bague(th, dr, ZF+dz) for th in TC] for dr, dz in ((.05, -HF/2), (.45, HF/2-.45), (-.15, HF/2))]
peau('Frette', FR, lambda k, i: 'tole_rouillee', lisse=25.)
# deux oreilles et un boulon de serrage, sur le flanc droit
TS = 345.
ns = nj(TS); ts = V3((-ns.y, ns.x, 0)); c0 = bague(TS, .9, ZF)
for s in (-1, 1): boite('Oreille', (0,0,0), (2.3, .7, HF-.2), 'tole_rouillee', 0, Mx=base3(c0+ts*s*.75, ns, UZ))
barre('Tige_serrage', c0+ns*.35-ts*1.7, c0+ns*.35+ts*1.9, .42, 'acier', 0, 6)
tete(c0+ns*.35+ts*1.35, ts, .75, 'acier', .4, False, 4); tete(c0+ns*.35-ts*1.35, -ts, .75, 'acier', 1.0, False, 4)

FENTE = [(306, 34.0, .10), (299, 30.0, .24), (304, 25.0, .2), (297, 20.5, .24), (301, 17.5, .18), (298, 14.6, .2), (302, 11.6, .2), (299, 9.0, .14), (303, 6.6, .03)]
VF = []
for th, z, w in FENTE:
    dth = math.degrees(w/9.3); VF += [surf(th-dth, z, .09), surf(th+dth, z, .09)]
maillage('Fente_fonte', VF, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(FENTE)-1)], 'trou')

# ---------------------------------------------------------------- cartouche du numéro : ancien barré au burin, nouveau frappé
ZC = 23.4; yc = min(surf(th, z).y for th in (252, 270, 288) for z in (19.5, 27.5))-.1
def carte(x, z, y): return V3((x, y, z))+PENCHE*(z-1.5)
def bloc(nom, contour, y0, y1, mat, ret=.4):
    """pavé venu de fonte : contour (x,z), fond en y0 noyé dans le fût, face en y1 à dépouille"""
    n = len(contour); c = np.mean(contour, 0)
    V = [carte(x, z, y0) for x, z in contour]+[carte(c[0]+(x-c[0])*(1-ret/5), c[1]+(z-c[1])*(1-ret/4), y1) for x, z in contour]
    return maillage(nom, V, [(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)]+[tuple(range(n, 2*n))], mat, lisse=25.)
yf = yc-.45
CART = bloc('Cartouche', [(-4.6, ZC-3.6), (4.6, ZC-3.6), (5.0, ZC-2.6), (5.0, ZC+2.8), (3.8, ZC+4.1), (-3.8, ZC+4.1), (-5.0, ZC+2.8), (-5.0, ZC-2.6)], yc+2.2, yf, 'fonte')
bloc('Champ', [(-3.8, ZC-2.9), (3.9, ZC-2.95), (3.85, ZC+1.05), (-3.75, ZC+1.1)], yf+.2, yf-.08, 'acier', .15)     # méplat limé, poli à la manche
def trait(x0, z0, x1, z1, w, y, mat):
    d = V3((x1-x0, 0, z1-z0)).normalized(); v = V3((-d.z, 0, d.x))*w/2
    a, b = carte(x0, z0, y), carte(x1, z1, y); lit = V3((0, .05, 0)); maillage('Trait', [a-v+lit, b-v+lit, b+v-lit*.4, a+v-lit*.4], [(0,1,2,3)], mat)   # creusé de biais par l'outil
# chiffres frappés à coups de matoir : des lignes brisées, pas deux pareilles
CHIF = {'3': [(.05,.9), (.45,1), (.95,.8), (.45,.53), (1,.27), (.6,0), (0,.08)],
        '4': [(.74,0), (.7,1), (0,.3), (1,.33)],
        '2': [(0,.77), (.4,1), (.95,.8), (.05,0), (1,.04)],
        '7': [(0,.97), (1,1), (.3,0)]}
def chiffre(c, x, z, l, h, w, y, mat, da=0.):
    ca, sa = math.cos(da), math.sin(da); pts = []
    for u, v in CHIF[c]: u, v = (u-.5)*l, (v-.5)*h; pts.append((x+u*ca-v*sa, z+u*sa+v*ca))
    for k, ((x0, z0), (x1, z1)) in enumerate(zip(pts, pts[1:])):
        d = np.array((x1-x0, z1-z0)); d /= np.linalg.norm(d)
        trait(x0-d[0]*w*.3, z0-d[1]*w*.3, x1+d[0]*w*.3, z1+d[1]*w*.3, w, y-.003*k, mat)
ych = yf-.085                                                   # à fleur du méplat
chiffre('3', -1.55, ZC-.95, 1.95, 3.3, .55, ych, 'encre', .03)
chiffre('4', 1.55, ZC-1.05, 2.1, 3.3, .55, ych, 'encre', -.06)
chiffre('2', -.95, ZC+2.45, 1.05, 1.7, .34, yf-.006, 'acier_poli', -.02)
chiffre('7', .75, ZC+2.4, 1.05, 1.7, .34, yf-.006, 'acier_poli', .04)
trait(-2.2, ZC+1.95, 2.1, ZC+3.0, .34, yf-.012, 'acier')                 # barré d'un coup de burin
for sx in (-1, 1): tete(carte(sx*4.4, ZC+.1, yf), -UY, .34, 'acier', .6*sx, True, 6)

# poinçon de fonderie sur le bourrelet
for i, (x0, z0, x1, z1) in enumerate(((-.7,-1.0, -.7,1.0), (-.7,1.0, .8,1.0), (-.7,.1, .45,.1))):
    a, b = V3((x0, -11.43-.003*i, 2.3+z0)), V3((x1, -11.43-.003*i, 2.3+z1)); d = (b-a).normalized(); v = V3((-d.z, 0, d.x))*.17
    lit = V3((0, .07, 0)); maillage('Poincon', [a-v-d*.15+lit, b-v+d*.15+lit, b+v+d*.15-lit, a+v-d*.15-lit], [(0,1,2,3)], 'acier')

# ---------------------------------------------------------------- affleurement du dé de brique, rejointoyé à la cendre côté rue
def coin(nom, a0, a1, r0, r1, h, mat, bas=0.):
    V = [V3((r*math.cos(math.radians(a)), r*math.sin(math.radians(a)), z)) for z, rr in ((bas, (r0, r1)), (h, (r0, r1-.5))) for a, r in ((a0, rr[0]), (a1, rr[0]), (a1, rr[1]), (a0, rr[1]))]
    maillage(nom, V, [(1,2,6,5), (2,3,7,6), (3,0,4,7), (4,5,6,7)], mat, lisse=15.)
a = 4.
for larg, h, mat in ((39, 2.2, 'brique'), (41, 1.7, 'brique'), (33, 2.5, 'brique'), (40, 2.0, 'brique'), (37, 2.3, 'brique'), (34, 1.8, 'brique'), (58, 1.0, 'cendre'), (30, 1.35, 'cendre'), (35, 2.1, 'brique')):
    coin('De', a, a+larg-3.2, 10.9, 12.45+float(rg.uniform(-.25, .1)), h, mat); a += larg

# ---------------------------------------------------------------- jeu
ancre('assise', (0, -2.0, 59.8), (0, -1, 0))
ancre('interaction', (0, yf, ZC), (0, -1, 0), action='lire_numero')
boite_col((0, 0, 30), (21, 21, 60))
exporter(dict(titre='Borne de garde', resume='Fonte pleine à chapeau de bronze : les moyeux l\'entaillent, les assis la polissent, les fiacres comptent leur rue sur elle.', fiche='docs/ville/transports/rues-et-regles-de-circulation.md'), taille=(25, 25, 60))
