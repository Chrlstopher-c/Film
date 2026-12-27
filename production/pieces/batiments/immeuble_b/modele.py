"""Immeuble de logis des Trois-Marteaux (VIL-QTM, immeuble_b), 17,2 x 19,8 x 21,6 m.
Parti : ossature de fonte apparente, parois de tôle rivetée peintes par bandes, bow-windows métalliques, deux gaines monumentales.
Masses : la tour de chauffe (ouest de la façade, bâche et cheminées en tête), la faille d'entrée où montent les gaines et passent les passerelles,
la halle des logis sous berceau (droite), le lavoir bas en arrière, la cour à charbon et sa noria.
Énergie : vapeur de la Veine -> machine à volant derrière la grande baie (elle pompe l'eau tiède vers la bâche et brasse l'air) -> compteurs d'étage.
Rejets : colonne d'échappement sur le flanc, cheminées, gaines d'air vicié. Eau : toits -> chéneaux -> descentes. Charbon : cour -> noria -> bâche.
Le troisième étage a brûlé : il a été refait en tôle neuve, les suies remontent au-dessus, le prix est affiché sur la porte."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi as ar
demarrer('immeuble_b', 'batiment')
R1 = Matrix.Rotation; PI = math.pi
_n = [0]
def bilan():
    import collections, re
    dg = bpy.context.evaluated_depsgraph_get(); d = collections.Counter()
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT') and o.get('col') != 2: d[re.split(r'[._]', o.name)[0]] += sum(len(p.vertices)-2 for p in o.evaluated_get(dg).to_mesh().polygons)
    print(d.most_common(30))
def compte(nom):
    if not os.environ.get('COMPTE'): return
    dg = bpy.context.evaluated_depsgraph_get(); t = sum(sum(len(p.vertices)-2 for p in o.evaluated_get(dg).to_mesh().polygons) for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE', 'FONT') and o.get('col') != 2)
    print(f'{nom:20s} {t-_n[0]:6d} total {t}'); _n[0] = t
rng = np.random.default_rng(57)

# ---------------- cotes maîtresses
XG, XT, XD, XE = -820., -240., 200., 836.          # flanc rue, rive de la tour, rive de la halle, mitoyen
ZN = [0., 420., 780., 1140., 1500., 1860.]        # niveaux ; le 3e (1140-1500) est l'étage refait
YT, YR, YB, YF = 900., 260., 1400., 1930.
ZH = 1140.                                    # la halle et la faille s'arrêtent là ; seule la tour monte
TEINTES = ['peinture_noire', 'peinture_verte', 'peinture_creme', 'zinc', 'peinture_rouge']
BANDES = ['peinture_verte', 'peinture_creme', 'peinture_rouge', 'fer_blanc', 'peinture_noire']

AV = pan((0, 0, 0))
def pG(y0, y1, x=XG): return pan((x, (y0+y1)/2, 0), (-1, 0, 0))     # local x = -(y - milieu)
def pD(y0, y1, x): return pan((x, (y0+y1)/2, 0), (1, 0, 0))         # local x = y - milieu
def pB(x0, x1, y): return pan(((x0+x1)/2, y, 0), (0, 1, 0))         # local x = -(x - milieu)

def paroi(Mx, l, z0, z1, baies, mat, bande=None, col=True, pas=105., joints=True, arcs=None):
    """tôle peinte sur ossature : parement percé, couvre-joints rivetés, bande d'allège d'une autre teinte, quelques plaques refaites"""
    if mat == 'brique': joints, bande, arcs = False, None, 'refractaire'
    mur(Mx, l, z1-z0, baies, mat, 24, None, z=z0, arcs=arcs, appui='fer_noir', linteau='fer', chants='', col=col)
    L = Lot('Joints', Mx); n = max(1, round(l/pas)); X = np.linspace(-l/2, l/2, n+1)
    if joints:
        for x in X[1:-1]:
            for a, b in ar._vert(baies, x, 7, z0, z1):
                L.boite(x-3.5, x+3.5, -1.4, 1, a, b, 'fer_noir', '+y'); L.couture((x, -1.5, a+8), (x, -1.5, b-8), 74, 1.15, 'acier', fin=True)
    for a, b in zip(X, X[1:]):
        if bande and not any(q['x']-q['l']/2 < b-6 and q['x']+q['l']/2 > a+6 and q['z'] < z0+78 and q['z']+q['h'] > z0+20 for q in baies):
            L.bosse(a+7, b-7, z0+22, z0+74, 1.6, bande, .9)
            L.couture((a+12, -1.8, z0+28), (b-12, -1.8, z0+28), 46, .9, 'fer_noir', fin=True)
        if rng.random() < .06:
            w, h = rng.uniform(36, 62), rng.uniform(30, 55); x = (a+b)/2; zz = z0+rng.uniform(90, max(91, z1-z0-h-20))
            if not any(abs(q['x']-x) < (q['l']+w)/2+4 and q['z']-4 < zz+h and q['z']+q['h']+4 > zz for q in baies):
                rapiecage(Mx, x, zz, w, h, str(rng.choice(['tole_rouillee', 'tole', 'zinc', 'peinture_bleue'])), int(rng.integers(0, 99)))
    L.fin()

def pilier(Mx, xs, z0, z1, mat='fer_noir', larg=18., nom='Pilier'):
    """poteaux de fonte à section en I posés devant la tôle, semelle boulonnée, rivets sur l'aile"""
    L = Lot(nom, Mx); a = larg/2
    for x in xs:
        L.boite(x-2.5, x+2.5, -13, 1, z0, z1, mat, '+y-z+z'); L.boite(x-a, x+a, -16, -12.5, z0, z1, mat, '-z')
        for s in (-1, 1): L.couture((x+s*(a-3.4), -16.2, z0+9), (x+s*(a-3.4), -16.2, z1-9), 74, 1.25, mat, fin=True)
        for q in np.arange(z0+360, z1-30, 360):
            L.boite(x-a-4, x+a+4, -18, -12, q-13, q+13, mat, '+y'); L.rivets([(x+u, -18.2, q+v) for u in (-a, a) for v in (-8, 8)], (0, -1, 0), 1.5, 'acier', True)
        if z0 < 5:
            L.boite(x-a-7, x+a+7, -23, 1, 0, 5, 'fonte', '-z'); L.rivets([(x+u, -18, 5.4) for u in (-a-2, a+2)], UZ, 2.4, 'fer_noir')
    L.fin()

def poutre(Mx, x0, x1, z, mat='fer_noir', h=22., nom='Poutre'):
    """poutre de rive en I : deux ailes, une âme, deux lignes de rivets"""
    L = Lot(nom, Mx)
    for a, b in ((z-h/2, z-h/2+3.4), (z+h/2-3.4, z+h/2)): L.boite(x0, x1, -15, 1, a, b, mat, '+y')
    L.boite(x0, x1, -5, 1, z-h/2+3, z+h/2-3, mat, '+y-z+z')
    L.couture((x0+10, -15.2, z-h/2+1.7), (x1-10, -15.2, z-h/2+1.7), 72, 1.1, mat, fin=True)
    for x in np.arange(x0+50, x1-10, 170): L.boite(x-2.2, x+2.2, -11, -3, z-h/2+3, z+h/2-3, mat, '-z+z'); L.rivets([(x, -15.2, z+h/2-1.7)], (0, -1, 0), 1.6, 'acier', True)
    L.fin()

def croix(Mx, x0, x1, z0, z1, y=-10.):
    """tirants à croix : deux fers ronds, goussets d'angle et ridoir de laiton au centre"""
    L = Lot('Croix', Mx)
    for a, b, d in (((x0, z0), (x1, z1), 0), ((x0, z1), (x1, z0), -3)):
        L.cyl((a[0], y+d, a[1]), (b[0], y+d, b[1]), 2.2, 'fer_noir', 6)
    for x in (x0, x1):
        for z in (z0, z1): s = 1 if x == x0 else -1; t = 1 if z == z0 else -1; L.add('fer_noir', [(x-s*3, y+2, z-t*3), (x+s*26, y+2, z-t*3), (x-s*3, y+2, z+t*26)], [(0, 1, 2) if s*t > 0 else (2, 1, 0)]); L.rivets([(x+s*4, y+1, z+t*4)], (0, -1, 0), 1.8, 'acier')
    cx, cz = (x0+x1)/2, (z0+z1)/2; L.cyl((cx-7, y-4, cz), (cx+7, y-4, cz), 3.6, 'laiton', 8); L.cyl((cx, y-4, cz-10), (cx, y-4, cz+10), 1., 'acier', 5); L.fin()

def suie(Mx, x, z, w=120., h=150., graine=0, y=-2.4):
    """langues de suie au-dessus d'une baie brûlée"""
    g = np.random.default_rng(graine+901); L = Lot('Suie', Mx); n = 7
    pts = [(x-w/2, z)]
    for i in range(n):
        u = x-w/2+w*(i+.5)/n; hh = h*(.35+.65*g.random())*(1-.55*abs(i-n/2+.5)/(n/2)); pts += [(u-w/n*.35, z+hh*.62), (u+g.uniform(-4, 4), z+hh), (u+w/n*.4, z+hh*.45)]
    pts.append((x+w/2, z))
    for k in range(len(pts)-1): L.add(('charbon'), [(pts[k][0], y-.2*(k % 2), pts[k][1]), (pts[k+1][0], y-.2*(k % 2), pts[k+1][1]), (x, y, z-6)], [(0, 1, 2)])
    L.fin()

def vitre(Mx, b, graine, refait=False, allumee=.4, petits=None, det=None, **k):
    """fenêtre : l'étage refait a toutes les mêmes croisées d'acier neuf"""
    det = det if det is not None else (1 if b['z'] < 780 else 0)
    if refait: fenetre(Mx, dict(b, prof=23), (2, 3), 'acier', 12, .55, 0., graine, det, rideau=True)
    elif b['genre'] == 'rond': oeil_de_boeuf(Mx, dict(b, prof=23), graine, allumee)
    else: fenetre(Mx, dict(b, prof=23), petits or (3, 4), 'fer_noir', 12, allumee, .2, graine, det, **k)

def niveau(Mx, l, k, spec, col=True, bande=True):
    """un étage de paroi : spec = liste de (x, largeur, haut, genre) ; k : niveau"""
    z0, z1 = ZN[k], ZN[k+1]; refait = k == 3
    B = []
    for x, w, h, g in spec:
        if refait: B.append(baie(x, z0+100, 104, 200, 'droit'))
        else: B.append(baie(x, z0+(92 if g != 'rond' else 130), w, h if g != 'rond' else w, g))
    paroi(Mx, l, z0, z1, B, TEINTES[k], BANDES[k] if bande else None, col)
    for i, b in enumerate(B): vitre(Mx, b, int(rng.integers(0, 999)), refait)
    return B

# ================================================================ 1. TOUR DE CHAUFFE (x -820..-240, y 0..900, cinq niveaux)
TF = pan(((XG+XT)/2, 0, 0)); LT = XT-XG; tx = lambda x: x-(XG+XT)/2
# rez : grande baie sur la machine, deux trumeaux où l'on touche
bm = baie(tx(-548), 40, 470, 340, 'arc', 66, verre='verre')
bfe = baie(tx(-275), 150, 44, 190, 'cintre')
paroi(TF, LT, 0, 420, [bm, bfe], 'brique', None, pas=200, joints=False)
fenetre(TF, dict(bm, prof=23), (7, 4), 'fer_noir', 10, 0, 0, 11, 1, fond=False, forts=2)
fenetre(TF, dict(bfe, prof=23), (1, 4), graine=4, allumee=.3)
soubassement(TF, LT, 40, 6, 'fonte', [], onglets='g')
loge(TF, tx(-545), 0, 520, 385, prof=300, y=24, mat='brique_vernissee', puissance=150)
M = machine_a_volant(TF, tx(-645), 0, r=108, y=160, tours=.42, cote=1, detail=1)
compte('machine')
# étages de la tour : une travée de fenêtres, une de bow-window de fonte
niveau(TF, LT, 1, [(tx(-690), 126, 210, 'arc')])
niveau(TF, LT, 2, [(tx(-690), 126, 212, 'cintre')])
niveau(TF, LT, 3, [(tx(-690), 104, 200, 'droit'), (tx(-520), 104, 200, 'droit'), (tx(-345), 104, 200, 'droit')])
B4 = niveau(TF, LT, 4, [(tx(-690), 110, 210, 'cintre'), (tx(-520), 70, 70, 'rond'), (tx(-345), 120, 200, 'arc')])
bow_fonte(AV, -395, 478, 214, 302, 80, 2, graine=1, allumee=.7)
for x, gr in ((-690, 0), (-520, 1), (-345, 2)): suie(TF, tx(x), 1500+10, 130, 150+40*(gr % 2), gr)
pilier(TF, [tx(XG+12), tx(-528), tx(XT-14)], 420, 1900, nom='Pilier_tour')
pilier(TF, [tx(XG+12), tx(-266)], 0, 420)
pilier(TF, [tx(-802)], 0, 420, larg=14, nom='Pilier_bas')
for z in ZN[1:]: poutre(TF, -LT/2, LT/2, z, 'tole_rouillee' if z == 1140 else 'fer_noir', 24)
croix(TF, tx(-808), tx(-540), 1155, 1486, -20); croix(TF, tx(-514), tx(-254), 438, 764, -10) if False else None
compte('tour avant')

# flanc ouest, sur la rue du Puisard
TG = pG(0, YT); gy = lambda y: -(y-450)
b0 = [baie(gy(170), 120, 104, 190, 'arc'), baie(gy(730), 120, 130, 210, 'arc')]
bp = baie_porte(gy(430), 'P3', z=0.)
paroi(TG, YT, 0, 420, b0+[bp], 'brique', 'peinture_verte', pas=170)
for b in b0: vitre(TG, b, int(rng.integers(0, 999)), allumee=.5)
porte(TG, bp, 'fermee', 'peinture_verte', matricule='4-117', graine=3, allumee=.5, detail=0)
soubassement(TG, YT, 40, 6, 'fonte', [bp], onglets='d')
niveau(TG, YT, 1, [(gy(150), 118, 200, 'arc'), (gy(400), 80, 200, 'cintre')])
niveau(TG, YT, 2, [(gy(150), 118, 206, 'arc'), (gy(400), 126, 200, 'droit')])
niveau(TG, YT, 3, [(gy(150), 1, 1, 'droit'), (gy(330), 1, 1, 'droit'), (gy(510), 1, 1, 'droit'), (gy(690), 1, 1, 'droit')])
niveau(TG, YT, 4, [(gy(170), 100, 200, 'arc'), (gy(420), 84, 84, 'rond'), (gy(680), 140, 210, 'cintre')])
bow_fonte(TG, gy(650), 478, 210, 302, 66, 2, graine=4, allumee=.6)
for y, gr in ((150, 3), (330, 4), (690, 5)): suie(TG, gy(y), 1508, 118, 120+30*(gr % 3), gr)
pilier(TG, [gy(12), gy(530), gy(YT-12)], 0, 1900, nom='Pilier_flanc')
for z in ZN[1:]: poutre(TG, -450, 450, z, 'tole_rouillee' if z == 1140 else 'fer_noir', 24)
croix(TG, gy(518), gy(24), 1155, 1486, -20); croix(TG, gy(516), gy(30), 795, 1125, -20) if False else None
compte('tour flanc')

# mur arrière et mur sur la faille, au-dessus des toits
TB = pB(XG, XT, YT)
for k in (2, 3, 4): niveau(TB, XT-XG, k, [(-150, 110, 190, 'arc'), (140, 110, 190, 'droit')], col=False, bande=False)
poutre(TB, -290, 290, 1500); pilier(TB, [-280, 280], 780, 1900)
TR = pD(0, YT, XT)
mur(pD(0, YR, XT), YR, ZH, [], 'peinture_noire', 24, None, chants='', arcs=None)
niveau(pD(0, YT, XT), YT, 4, [(-330, 90, 190, 'arc'), (60, 110, 200, 'arc'), (320, 76, 76, 'rond')], col=False)
niveau(pD(0, YT, XT), YT, 3, [(-330, 1, 1, 'droit'), (-60, 1, 1, 'droit'), (250, 1, 1, 'droit')], col=False)
for z in (1140, 1500, 1860): poutre(pD(0, YT, XT), -450, 450, z, 'tole_rouillee' if z == 1140 else 'fer_noir', 24)
pilier(pD(0, YT, XT), [-438], 0, 1900)
pilier(pD(0, YT, XT), [-190], 0, 1500, larg=14, nom='Pilier_faille')
compte('tour dos')

# ================================================================ 2. FAILLE : entrée, deux gaines monumentales, passerelles
RC = pan(((XT+XD)/2, YR, 0)); rx = lambda x: x-(XT+XD)/2; LR = XD-XT
pe = baie_porte(rx(-30), 'P3', z=0.)
paroi(RC, LR, 0, 420, [pe], 'brique', None, pas=90)
porte(RC, pe, 'ouverte', 'peinture_rouge', matricule='', graine=8, fond=False, detail=0)
for k in (1, 2):
    b = [baie(rx(-22), ZN[k]+90, 46, 200, 'cintre')]; paroi(RC, LR, ZN[k], ZN[k+1], b, TEINTES[k], None); vitre(RC, b[0], k*7, False, petits=(1, 4))
poutre(RC, -LR/2, LR/2, 420); poutre(RC, -LR/2, LR/2, 1140, 'tole_rouillee', 30)
G1 = gaine_saillie(RC, rx(-148), 438, 2060, l=112, sail=104, mat='tole', graine=2, detail=0)
G2 = gaine_saillie(RC, rx(92), 438, 1420, l=150, sail=104, mat='zinc', graine=5, souffle=True, detail=0)
# passerelles d'un corps à l'autre et garde-corps de toit
passerelle((XT-4, 76, 780), (XD+4, 76, 780), larg=78, suspentes=0, gc='barreaux', treillis=False)
passerelle((XT-4, 76, 1140), (XD+4, 76, 1140), larg=78, suspentes=0, gc='tube', treillis=False)
for z in (780, 1140):
    K = Lot('Consoles_passerelle', AV)
    for x, s in ((XT, 1), (XD, -1)): K.barreau((x, 100, z-8), (x+s*60, 100, z-8), 7, 9, 'fer_noir'); K.barreau((x+s*2, 100, z-62), (x+s*54, 100, z-12), 6, 6, 'fer_noir', UY); K.barreau((x, 50, z-8), (x+s*60, 50, z-8), 7, 9, 'fer_noir'); K.barreau((x+s*2, 50, z-62), (x+s*54, 50, z-12), 6, 6, 'fer_noir', UY)
    K.fin()
# tirants des gaines au-dessus du toit
K = Lot('Haubans', AV)
for a, b in (((-192, 165, 2000), (XT-6, 300, 1910)), ((-100, 165, 2000), (XT-6, 500, 1900)), ((140, 165, 1360), (XD+30, 320, 1185))): K.cyl(a, b, 1.6, 'acier', 5); K.boite(a[0]-7, a[0]+7, a[1]-4, a[1]+4, a[2]-5, a[2]+5, 'fer_noir'); K.boite(b[0]-6, b[0]+6, b[1]-6, b[1]+6, b[2]-6, b[2]+6, 'fer_noir')
K.fin()
# cordes à linge de mailles tendues dans la faille
K = Lot('Linge', AV); K.cyl((XT, 60, 1010), (XD, 30, 1000), .8, 'acier', 4)
for x, w, h in ((-200, 58, 70), (-120, 40, 88), (-30, 66, 54), (90, 46, 76), (140, 30, 46)): y = 60-30*(x-XT)/LR; K.add('mailles', [(x, y, 1008), (x+w, y-4, 1006), (x+w-3, y-6, 1006-h), (x+4, y+3, 1008-h*.9)], [(0, 1, 2, 3), (3, 2, 1, 0)]); [K.boite(x+q-2, x+q+2, y-3, y+3, 1004, 1014, 'laiton') for q in (4, w-6)]
K.fin()
# portique d'entrée dans la faille
portique_entree(RC, rx(-30), l=200, h=322, sail=130, arc=40, graine=2, detail=0)
compte('faille')

# ================================================================ 3. HALLE DES LOGIS (x 200..858, y 0..1400, sous berceau)
DF = pan(((XD+XE)/2, 0, 0)); LD = XE-XD; dx = lambda x: x-(XD+XE)/2
# rez : deux baies cintrées sur la chambrée, soupirail entre elles
w1 = baie(dx(362), 62, 210, 310, 'arc', 40, verre='verre'); w2 = baie(dx(702), 62, 210, 310, 'arc', 40, verre='verre'); paroi(DF, LD, 0, 420, [w1, w2], 'brique', None, pas=180, joints=False)
for i, b in enumerate((w1, w2)): fenetre(DF, dict(b, prof=23), (4, 5), 'fer_noir', 10, 0, .05, 30+i, 1, fond=False, forts=2)
bouche_purge(DF, dx(540), 30, debit=.6, rythme=.09)
soubassement(DF, LD, 26, 7, 'fonte', [], onglets='')
pD1 = niveau(DF, LD, 1, [(dx(330), 150, 212, 'arc'), (dx(500), 70, 200, 'cintre')])
niveau(DF, LD, 2, [(dx(300), 82, 200, 'cintre'), (dx(440), 82, 200, 'cintre'), (dx(660), 190, 220, 'arc')])
bow_fonte(AV, 708, 478, 222, 312, 82, 1, graine=2, allumee=.8)
pilier(DF, [dx(XD+13), dx(544), dx(XE-13)], 420, 1140, nom='Pilier_halle')
pilier(DF, [dx(XD+13), dx(534), dx(XE-13)], 0, 420, nom='Pilier_halle_bas')
for z in (420, 780, 1140): poutre(DF, -LD/2, LD/2, z, 'tole_rouillee' if z == 1140 else 'fer_noir', 24)
croix(DF, dx(214), dx(532), 794, 1126, -10) if False else None
compte('halle avant')
# retour sur la faille, au rez et aux étages
DR = pG(0, YR, XD)
paroi(DR, YR, 0, 420, [], 'brique', None, pas=90)
for k in (1, 2):
    b = [baie(0, ZN[k]+92, 90, 196, 'arc')]; paroi(DR, YR, ZN[k], ZN[k+1], b, TEINTES[k], None); vitre(DR, b[0], 40+k, k == 3)
pilier(DR, [YR/2-12], 0, ZH)
# mitoyen : sobre sous 14,4 m, percé au-dessus
DE = pD(0, YB, XE)
paroi(DE, YB, 0, 1140, [], 'peinture_noire', None, pas=240, joints=False)
poutre(DE, -YB/2, YB/2, 1140, 'tole_rouillee'); poutre(DE, -YB/2, YB/2, 420); poutre(DE, -YB/2, YB/2, 780)
pilier(DE, [-YB/2+12, -240, 160, YB/2-12], 0, 1140, nom='Pilier_mitoyen')
for a, b in ((-688, -252), (172, 688)): croix(DE, a, b, 432, 768, -10); croix(DE, a, b, 792, 1128, -10)
gaine(DE, -470, 0, 1180, 34, 20, 'zinc', graine=4); affiche(DE, 0, 560, 'aff_devise', 190, graine=3) if False else None
# pignon arrière de la halle, sur la cour
DB = pB(XD, XE, YB)
for k in range(3):
    b = [baie(-160, ZN[k]+92, 120, 200, 'arc'), baie(190, ZN[k]+92, 96, 190, 'cintre')] if k else [baie(-170, 100, 120, 190, 'arc')]
    paroi(DB, LD, ZN[k], ZN[k+1], b, TEINTES[k] if k else 'brique', BANDES[k] if k else None); [vitre(DB, q, 70+i+k*4, k == 3) for i, q in enumerate(b)]
for z in (420, 780, 1140): poutre(DB, -LD/2, LD/2, z, 'tole_rouillee' if z == 1140 else 'fer_noir', 24)
pilier(DB, [-LD/2+12, 40, LD/2-12], 0, 1180)
compte('halle cotes')
# berceau : pignon vitré sur la rue, toit de zinc neuf sur l'étage refait
halle(AV, (XD+XE)/2, LD, YB, 10, fleche=206, genre='arc', z=ZH, murs='', vitre=True, debord=36, lanterneau=True, allumee=.5, graine=3)
for y, gr in ((420, 0), (1000, 1)): ventilateur((530+(-1)**gr*120, y, ZH+160), r=30, h=70, d=(1 if gr else -1, 0, .15), tours=1.1+gr*.4)
compte('berceau')

# ================================================================ 4. LAVOIR BAS (x -820..200, y 900..1980, deux niveaux) et cour à charbon
LG = pG(YT, YF); lg = lambda y: -(y-(YT+YF)/2)
p3 = baie_porte(lg(1150), 'P3', z=0.)
b0 = [baie(lg(y), 110, 130, 210, 'arc') for y in (1420, 1720)]
paroi(LG, YF-YT, 0, 420, b0+[p3], 'brique', 'peinture_creme', pas=160)
porte(LG, p3, 'fermee', 'peinture_bleue', matricule='4-118', graine=5, allumee=.5, detail=0)
for i, b in enumerate(b0): vitre(LG, b, 80+i, petits=(4, 5), allumee=.6)
niveau(LG, YF-YT, 1, [(lg(y), 110, 190, 'arc') for y in (1080, 1350, 1610, 1850)])
soubassement(LG, YF-YT, 40, 6, 'fonte', [p3], onglets='g')
poutre(LG, -540, 540, 420); poutre(LG, -540, 540, 780, 'fer_noir', 28); pilier(LG, [-528, -270, 60, 528], 0, 795)
coursive(LG, 660, 420, sail=56, x=lg(1620), pas=330, gc='tube')
echelle(LG, lg(1910), 0, 420, larg=40, recul=60)
LB = pB(XG, XD, YF); lb = lambda x: -(x-(XG+XD)/2)
pa = baie_porte(lb(-640), 'P3', z=0.)
b0 = [baie(lb(x), 110, 140, 200, 'arc') for x in (-330, -90)]
paroi(LB, XD-XG, 0, 420, b0+[pa], 'brique', 'peinture_verte', pas=160)
porte(LB, pa, 'fermee', 'peinture_verte', matricule='4-119', graine=9, allumee=.4, detail=0)
for i, b in enumerate(b0): vitre(LB, b, 90+i, petits=(4, 4), allumee=.6)
niveau(LB, XD-XG, 1, [(lb(x), 110, 190, 'droit') for x in (-690, -430, -180, 50)])
poutre(LB, -510, 510, 420); poutre(LB, -510, 510, 780, 'fer_noir', 28); pilier(LB, [-498, -170, 170, 498], 0, 795)
coursive(LB, 640, 420, sail=56, x=lb(-240), pas=320, gc='tube')
K = Lot('Cornieres_coursive', LB); K.boite(lb(-240)-320, lb(-240)+320, -57, -52, 403, 420, 'fer_noir'); K.fin()
K = Lot('Cornieres_coursive_g', LG); K.boite(lg(1620)-330, lg(1620)+330, -57, -52, 403, 420, 'fer_noir'); K.fin()
LE = pD(YB, YF, XD)
paroi(LE, YF-YB, 0, 420, [baie(0, 100, 130, 220, 'arc')], 'brique', None, pas=140)
fenetre(LE, dict(baie(0, 100, 130, 220, 'arc'), prof=23), (4, 5), graine=13, allumee=.6)
niveau(LE, YF-YB, 1, [(-150, 100, 190, 'arc'), (140, 100, 190, 'arc')])
pilier(LE, [-278, 278], 0, 795)
mur(pD(YT, YB, XD), YB-YT, 780, [], 'peinture_noire', 24, None, chants='', col=False)
compte('lavoir')
terrasse(XG, XD, YT, YF, 780, acrotere=46, mat='bitume', mur_mat='tole', couvre='zinc', sauf='av')
souche((-560, 1780, 780), l=150, prof=62, h=230, conduits=3, graine=4, fumee=2)

verriere_halle(-760, -250, 1060, 1520, 778, fleche=96, pas=170, lanterneau=True, allumee=.6, graine=2, detail=0)
compte('toit lavoir')
# cour à charbon : clôture de tôle, noria contre le pignon, tas et seaux
for Mx, l, gate in ((pD(YB, YF, XE), YF-YB, False), (pB(XD, XE, YF), LD, True)):
    B = [baie(0, 0, 190, 220, 'droit', passe=True, nu=True)] if gate else []
    paroi(Mx, l, 0, 260, B, 'tole_rouillee', None, pas=95)
    K = Lot('Chaperon', Mx); K.boite(-l/2, l/2, -5, 28, 258, 266, 'fer_noir'); [K.rev([(2.6, 0), (2.6, 22), (.2, 36)], (x, 10, 265), UZ, 'fer_noir', 6) for x in np.arange(-l/2+20, l/2-8, 38)]; K.fin()
NB = pB(XD, XE, YB)
noria(NB, -10, 0, 1060, sail=62, pas=100, coups=.12, l=66, detail=0)
K = Lot('Tas_charbon', AV); K.boite(XD, XE, YB, YF, -10, .3, 'pave', '-z', col=True)
for i in range(52):
    x, y = rng.normal(590, 70), rng.normal(1650, 80); s = rng.uniform(8, 20); z = max(2, 60-((x-590)**2+(y-1650)**2)**.5*.55)
    K.rev([(s, 0), (s*.8, s*.6), (s*.2, s*1.1)], (x, y, z-s*.4), V3((rng.uniform(-.4, .4), rng.uniform(-.4, .4), 1)), 'charbon', 5)
for x, y in ((420, 1530), (460, 1500), (770, 1900)): K.rev([(12, 0), (16, 34), (16.6, 36)], (x, y, 0), UZ, 'tole', 10); K.tube([(x-16, y, 36), (x-8, y, 52), (x+8, y, 52), (x+16, y, 36)], 1., 'fer_noir', 4)
K.col(500, 680, 1560, 1740, 0, 60); K.fin()
compte('cour')

# ================================================================ 5. TOITS DE LA TOUR ET DE LA FAILLE
terrasse(XG, XT, 0, YT, 1860, acrotere=42, mat='bitume', mur_mat='tole', couvre='zinc')
reservoir((-520, 620, 1860), l=400, r=96, h=178, mat='cuivre', graine=2, detail=0)
bouquet_cheminees((-740, 220, 1860), (290, 220, 330), 19, graine=3, fumee=2)
# cabane de la bâche, en retrait, sous appentis de zinc
CAB = pan((-430, 130, 0))
bc = [baie(-40, 1890, 80, 100, 'droit')]
paroi(CAB, 230, 1860, 2030, bc, 'tole', None, pas=60); vitre(CAB, bc[0], 50, petits=(2, 2), allumee=.8)
for M_, l in ((pan((-545, 220, 0), (-1, 0, 0)), 180), (pan((-315, 220, 0), (1, 0, 0)), 180)): paroi(M_, l, 1860, 2030, [], 'tole', None, pas=60, col=False)
pan_zinc(pan((-430, 118, 0)), 262, 200, pente=24, z=2026, graine=1)
ventilateur((-312, 420, 1860), r=24, h=96, d=(1, -.3, 0), tours=1.4)
# toit de la faille : terrasse et citerne
terrasse(XT, XD, YR, YT, ZH, acrotere=40, mat='bitume', mur_mat='tole', couvre='zinc', sauf='g d')
garde_corps([(XT, YR+6, 1540), (XD, YR+6, 1540)], 80, 120, 'fer_noir', 'barreaux', col=False) if False else None
citerne((-20, 620, ZH), r=86, h=140, pieds=80, mat='zinc', graine=8)
TBR = pB(XT, XD, YT)
paroi(TBR, LR, 780, ZH, [baie(0, 880, 120, 190, 'arc')], 'peinture_creme', None, pas=150, col=False)
vitre(TBR, baie(0, 880, 120, 190, 'arc'), 14, petits=(3, 4))
poutre(TBR, -LR/2, LR/2, 1140, 'tole_rouillee')
faisceau(TBR, LR-30, 830, rayons=(9., 6.), lyres=(0.,), y0=14, detail=0)
compte('toits')

# ================================================================ 6. ORGANES DE FAÇADE : vapeur, eau, comptes
GA = pG(0, YT)
echappement(GA, gy(285), 0, 2090, r=17, sail=34, rythme=.09, graine=2, detail=0)
descente(GA, gy(36), 0, 1862, r=6, mat='zinc', graine=3)
descente(AV, XE-28, 0, 1145, r=6.5, mat='zinc', y=-24, graine=5)

gouttiere(AV, XT-XG, 1858, sail=8, mat='cuivre', graine=1) if False else None
# faisceau de rue : la vapeur arrive à la machine, l'échappement repart à la colonne du flanc
K = Lot('Vapeur_machine', AV)
K.tube([V3(q) for q in ((-268, -30, 330), (-268, -30, 398), (-300, -30, 398), (-780, -30, 398), (-800, -30, 398), (-836, -12, 398), (-850, 40, 398), (-850, 150, 398), (-850, 165, 330), (-850, 165, 60))], 7.5, 'cuivre', 8, bouts=True)
for x in (-740, -590, -450, -320): K.boite(x-3, x+3, -38, 0, 388, 408, 'fer_noir', '+y'); K.rev([(9.2, -2.4), (9.2, 2.4)], (x, -30, 398), UX, 'laiton_mat', 10)
K.fin()
robinet((-690, -30, 398), (1, 0, 0), (0, -1, 0), 7.5)
volant((-268, -44, 330), (0, -1, 0), 13, tige=8)
purge(AV, -268, 330, h=60, graine=4, debit=.45)
train_mural(GA, gy(590), 170, dents=(14, 28, 14, 22), angles=(18., -38., 24.), tours=.32, detail=0)
for y, v in ((280, .6), (335, .3)): compteur(GA, gy(y)-46, 140 if y == 280 else 152, v, graine=y)
compteur(AV, -268, 130, .55, graine=2); compteur(RC, rx(132), 140, .7, genre='courant', graine=5)
boite_livrets(RC, rx(96), 120, graine=3); boite_livrets(RC, rx(148), 120, graine=4)
affiche(AV, -802, 190, 'aff_trois_coups', 36, y=-24) if False else None
affiche(TG, gy(255), 196, 'rec_alcove_libre', 46, graine=2)
affiche(DF, dx(534), 168, 'tarif_alcove', 56, graine=1)
affiche(DF, dx(232), 150, 'cons_je_monte', 34, graine=3) if False else None
affiche(RC, rx(-178), 214, 'cons_purge_voisin', 40, graine=2)
affiche(RC, rx(115), 190, 'numero_3', 24, graine=2) if False else None
affiche(LG, lg(1270), 190, 'cons_conduite_nuit', 44, graine=5)
applique(TF, tx(-268), 270, 'gaz', 70, 8)
applique(TG, gy(520), 290, 'gaz', 70, 8)
applique(DF, dx(534), 300, 'abat', 90, 9)
applique(LG, lg(1250), 300, 'abat', 60, 7)
banc_veine(TG, gy(795), 150, graine=4)
banc_veine(DF, dx(534), 118, graine=2) if False else None
chasse_roue((XD+4, -30, 0))
K = Lot('Dosseret', AV); K.boite(-204, -152, 257.6, 261.5, 153, 191, 'fer_noir', ''); K.fin()
plaque_id((-178, 257.7, 172), (0, -1, 0), [('ÉTAGE 3 REFAIT', 4.2), ('4 212 TH DUS', 5.6), ('PAR LES LOGÉS', 4.0)], 46, 32)
# la tour monte son charbon par la façade : bras de levage à 18 m et benne pendue au-dessus de la rue
q = palan(TF, tx(-712), 1836, sail=176, charge=520)
K = Lot('Benne', AV)
for s_ in (-1, 1): K.tube([V3((q.x, q.y, q.z+6)), V3((q.x+s_*56, q.y, q.z-52))], 1.5, 'acier', 5)
K.rev([(38, -172), (60, -58), (65, -52), (65, -46)], (q.x, q.y, q.z), UZ, 'tole_rouillee', 14); K.rev([(46, -138), (48, -128)], (q.x, q.y, q.z), UZ, 'fer_noir', 14)
K.rev([(55, -56), (32, -30), (.3, -20)], (q.x, q.y, q.z), UZ, 'charbon', 9); K.cyl((q.x-60, q.y, q.z-52), (q.x+60, q.y, q.z-52), 2.2, 'fer_noir', 6); K.fin()
# rapiéçages et brûlures au niveau de l'oeil
rapiecage(TF, tx(-264), 186, 30, 36, 'zinc', 2)
rapiecage(RC, rx(60), 40, 48, 56, 'tole_rouillee', 5)
rapiecage(TG, gy(300), 24, 90, 60, 'tole', 7)
suie(TF, tx(-268), 362, 46, 40, 55, -2.8)
compte('organes')

# ================================================================ 7. L'INTÉRIEUR : vestibule et chambrée
sol_carreau(-216, XD, YR+24, 776, 0, mat='plaque_sol', bord='fer_noir', graine=2, usure=.3)
sol_carreau(XD, XE-26, 24, 776, 0, mat='pave', bord='fer_noir', graine=3, usure=.3)
K = Lot('Seuil', AV); K.boite(-92, 32, 130, YR+26, -6, .6, 'pierre', '-z', col=True); K.fin()
cloison(pan(((XT+XE)/2, 776, 0)), XE-XT, 400, mat='brique', frise='fer_noir', plinthe='tole_rouillee')
cloison(pan((XT+14, 530, 0), (1, 0, 0)), 500, 400, mat='brique', frise='fer_noir', plinthe='tole_rouillee')
cloison(pan((XE-28, 400, 0), (-1, 0, 0)), 750, 400, mat='brique', frise='fer_noir', plinthe='tole_rouillee')
K = Lot('Plafond', AV)
for x, y in ((-30, 520), (380, 250), (660, 560)): K.boite(x-14, x+14, y-14, y+14, 391, 401, 'fer_noir', '+z')
K.boite(500, 516, 582, 598, 376, 401, 'fer_noir')
K.boite(XT+14, XD, YR+24, 776, 400, 416, 'tole', '+z'); K.boite(XD, XE-26, 24, 776, 400, 416, 'tole', '+z')
for y in (170, 380, 590): K.boite(XD if y < YR else XT+14, XE-26, y-7, y+7, 384, 401, 'fer_noir', '+z'); K.couture((XD+20, y-7.2, 392), (XE-40, y-7.2, 392), 60, 1.2, 'fer_noir', fin=True)
K.fin()
# six alcôves dans le mur chaud du fond (VIE-LOGIS) : banc d'appui, rideau de cartes, couverture de laitier
K = Lot('Alcoves', AV); AX = [262+i*108 for i in range(5)]
for x in AX+[AX[-1]+108]:
    K.boite(x-62, x-42, 700, 764, 0, 270, 'brique', '-z', col=True)
K.boite(AX[0]-62, AX[-1]+66, 694, 764, 214, 236, 'fer_noir'); K.couture((AX[0]-54, 694.1, 225), (AX[-1]+58, 694.1, 225), 30, 1.3, 'acier', fin=True)
K.boite(AX[0]-62, AX[-1]+66, 700, 764, 262, 272, 'tole')
for i, x in enumerate(AX):
    K.boite(x-42, x+46, 750, 764, 0, 214, 'refractaire', '+y'); K.boite(x-40, x+44, 724, 752, 42, 50, 'acier_poli'); K.boite(x-34, x+38, 736, 752, 112, 118, 'laiton_mat')
    K.cyl((x-42, 744, 80), (x+46, 744, 80), 6.5, 'laine_laitier', 8)
    if i in (0, 3): K.bosse(x-30, x+34, 52, 98, 9, 'laine_laitier', 4, 748)
    for u in (x-12, x+16): K.rev([(5, 0), (5, 3)], (u, 748, 150), -UY, 'laiton', 8)
    # rideau : chaînes de cartes perforées, ouvert d'un côté
    n = 7 if i != 2 else 3
    for j in range(n):
        u = x-40+j*(10.5 if i != 2 else 7)
        K.cyl((u+4.5, 697, 214), (u+4.5, 697, 60+12*(j % 3)), .35, 'fer_noir', 3, False)
        for zz in np.arange(66+12*(j % 3), 210, 16.5): K.add('fer_blanc' if (j+int(zz)) % 5 else 'laiton_mat', [(u, 696-(j % 2)*2, zz), (u+9, 696.5-(j % 2)*2, zz), (u+9, 696.5-(j % 2)*2, zz+13), (u, 696-(j % 2)*2, zz+13)], [(0, 1, 2, 3)])
    K.boite(x-45, x+49, 694, 699, 208, 213, 'laiton')
    ancre('assise', (x+2, 738, 50), (0, -1, 0))
K.fin()
K = Lot('Veilleuse', AV); K.cyl((AX[1], 738, 215), (AX[1], 738, 204), 2.4, 'laiton', 8); K.rev([(2.2, 0), (4.6, 5), (3.2, 10), (.3, 12)], (AX[1], 738, 205), -UZ, 'lampe', 8); K.fin()
lampe((AX[1], 730, 192), 45, portee=4, groupe='logis')
# casiers à seaux au-dessus des alcôves : charbon lavé à 1,5 th
K = Lot('Casiers', AV)
for i in range(8): x = 250+i*66; K.boite(x, x+52, 716, 764, 272, 330, 'peinture_verte' if i % 3 else 'tole', '+y-z'); K.boite(x+22, x+30, 714, 716, 298, 302, 'laiton', '+y'); K.boite(x+8, x+44, 715, 716.5, 310, 320, 'email_blanc', '+y')
K.fin()
affiche(pan((0, 776, 0)), 800, 130, 'tarif_seau', 46, graine=2)
affiche(pan((0, 776, 0)), 120, 160, 'tarif_couverture', 46, graine=4)
affiche(pan((0, 776, 0)), -60, 170, 'cons_seau_porte', 40, graine=4)
# banc dos à dos de la chambrée, conduite tiède au milieu (VIE-LOGIS-02)
K = Lot('Banc_dos', AV)
for s in (-1, 1):
    y = 440+s*34; K.boite(330, 690, y-18, y+18, 44, 50, 'acier_poli'); K.boite(330, 690, 440+s*12-2.5, 440+s*12+2.5, 50, 112, 'tole')
    K.couture((340, 440+s*14.6, 104), (680, 440+s*14.6, 104), 26, 1.2, 'laiton_mat', (0, s, 0))
    for x in (340, 510, 680): K.boite(x-4, x+4, y-15, y+15, 0, 44, 'fonte', '-z')
K.cyl((318, 440, 84), (702, 440, 84), 9, 'cuivre', 10); [K.rev([(11, -2), (11, 2)], (x, 440, 84), UX, 'laiton_mat', 10) for x in (330, 420, 600, 690)]
K.cyl((702, 440, 84), (702, 440, 400), 6, 'cuivre', 8); K.col(326, 694, 388, 492, 0, 112); K.fin()
for x in (400, 510, 620): ancre('assise', (x, 406, 50), (0, -1, 0)); ancre('assise', (x, 474, 50), (0, 1, 0))
# la Porte : elle pèse chaque entrée (plateau, fléau, cadran et pavillon)
K = Lot('Porte_concierge', AV)
K.boite(-100, 30, 300, 392, .2, 4, 'plaque_sol', '-z'); K.couture((-92, 306, 4.4), (22, 306, 4.4), 22, 1.4, 'laiton', UZ, True)
K.boite(58, 84, 300, 328, 0, 190, 'fonte', '-z', col=True); K.boite(50, 92, 294, 334, 188, 200, 'laiton_mat')
K.rev([(20, 0), (22, 4), (20, 8)], (71, 299, 160), -UY, 'laiton', 16); K.rev([(21, 6.5), (.2, 8.6)], (71, 299, 160), -UY, 'email_blanc', 16, False); K.barreau((71, 290, 160), (80, 290, 172), 1.8, 1, 'encre', UY)
K.tube([V3((71, 300, 200)), V3((71, 300, 222)), V3((66, 290, 236)), V3((60, 276, 240))], 4, 'laiton', 8); K.rev([(4, 0), (14, 16), (16, 18)], (60, 276, 240), V3((-.35, -.9, 0)), 'laiton', 12, False)
K.barreau((58, 314, 80), (10, 314, 20), 4, 4, 'acier', UY)
K.fin()
ancre('interaction', (71, 290, 140), (0, -1, 0), action='parler_porte')
# seau commun et braisier de secours près de l'entrée
K = Lot('Seau_commun', AV)
K.rev([(16, 0), (21, 44), (22, 46)], (170, 320, 0), UZ, 'tole_rouillee', 12); K.tube([(149, 320, 46), (158, 320, 68), (182, 320, 68), (191, 320, 46)], 1.3, 'acier_poli', 5)
for i in range(8): K.rev([(6, 0), (3, 7)], (170+rng.uniform(-11, 11), 320+rng.uniform(-11, 11), 41), V3((rng.uniform(-.5, .5), rng.uniform(-.5, .5), 1)), 'charbon', 5)
K.col(150, 190, 300, 340, 0, 46); K.fin()
# escalier de fonte vers les paliers
escalier(pan((-160, 330, 0)), larg=104, n=22, marche=(18.2, 19.6), gc='d', genre='barreaux')
# portillon au pied de l'escalier : les paliers sont fermés à qui n'a pas payé
K = Lot('Portillon', AV)
for x in (-214, -110): K.boite(x-4, x+4, 318, 328, 0, 132, 'fonte', '-z'); K.rev([(5.5, 0), (3, 8), (.3, 13)], (x, 323, 132), UZ, 'laiton', 8)
for z in (22, 108): K.boite(-212, -112, 321, 325, z-3, z+3, 'fer_noir')
for x in np.arange(-200, -116, 14): K.cyl((x, 323, 22), (x, 323, 108), 1.4, 'fer_noir', 5)
K.boite(-124, -116, 316, 322, 88, 102, 'laiton', '+y'); K.col(-212, -112, 319, 327, 0, 132); K.fin()
ancre('interaction', (-163, 300, 100), (0, -1, 0), action='monter_aux_paliers')
# tableau de charge sur le mur est : rayonnage de couvertures et bidons
rayonnage(pan((XE-28, 400, 0), (-1, 0, 0)), -200, 180, 200, 4, 40, graine=7)
suspension((-30, 520, 396), 90, 90, 6, groupe='logis')
suspension((380, 250, 396), 100, 110, 7, groupe='logis')
suspension((660, 560, 396), 100, 100, 7, groupe='logis')
lanterne((508, 590, 388), 40, 60, 6, groupe='logis')
# la trémie de l'escalier : le trou noir par où l'on monte, cadre de fer
K = Lot('Tremie', AV); K.boite(-212, -108, 560, 772, 398.6, 400.4, 'trou', '+z')
for x in (-216, -104): K.boite(x-5, x+5, 552, 772, 386, 401, 'fer_noir', '+z')
K.boite(-221, -99, 550, 560, 386, 401, 'fer_noir', '+z'); K.fin()
# suie au-dessus des alcôves, conduite d'eau chaude au plafond, linge de mailles qui sèche sur la chambrée
for i, x in enumerate((300, 520, 700)): suie(pan((0, 776, 0)), x, 332, 150, 60, 50+i, .2)
K = Lot('Sechoir', AV)
for y in (330, 560):
    K.cyl((XD+10, y, 318), (XE-30, y, 318), 1., 'acier', 4)
    for x in (XD+10, XE-30): K.cyl((x, y, 318), (x, y, 400), 1.6, 'fer_noir', 4)
    for j, x in enumerate((262, 340, 455, 540, 668, 744)):
        w, h = 44+9*(j % 3), 46+17*((j+y//100) % 3); K.add('mailles' if j % 3 else 'laine_laitier', [(x, y, 319), (x+w, y+3, 318), (x+w-3, y+6, 318-h), (x+4, y-4, 320-h*.92)], [(0, 1, 2, 3), (3, 2, 1, 0)]); [K.boite(x+q-2, x+q+2, y-3, y+3, 314, 323, 'laiton') for q in (4, w-6)]
K.tube([V3((702, 440, 372)), V3((XD+40, 440, 372)), V3((XD+40, 770, 372))], 5, 'cuivre', 7)
K.fin()
# table des burettes devant la vitrine : on y compte l'huile avant de la boire
K = Lot('Table_burettes', AV); K.boite(300, 470, 120, 184, 74, 80, 'tole', '')
for x in (310, 460):
    for y in (128, 176): K.boite(x-3, x+3, y-3, y+3, 0, 74, 'fer_noir', '-z')
for i, x in enumerate((322, 352, 396, 428, 450)): y = 140+(i*23) % 30; K.rev([(7, 0), (7.5, 16), (3, 21), (2.4, 26)], (x, y, 80), UZ, ('cuivre', 'tole_rouillee', 'laiton_mat')[i % 3], 8); K.tube([(x, y, 104), (x+8, y, 112), (x+15, y, 108)], .9, 'laiton', 4)
K.col(300, 470, 120, 184, 0, 80); K.fin()
# le linge de mailles du toit-terrasse : on le voit contre le ciel depuis la rue
K = Lot('Linge_toit', AV)
for x, s_ in ((XT, 1), (XD, -1)): K.cyl((x, 275, ZH), (x, 275, ZH+262), 4, 'fer_noir', 6); K.boite(x-9, x+9, 266, 284, ZH-4, ZH+6, 'fonte')
for z_ in (ZH+250, ZH+150):
    K.cyl((XT, 275, z_), (XD, 275, z_), 1.2, 'acier', 4)
    for j, x in enumerate((-214, -135, -48, 44, 122)):
        w, h = 52+11*((j+int(z_)) % 3), 58+16*((j*2+int(z_)//10) % 3); K.add('mailles' if j % 2 else 'toile' if j == 2 else 'laine_laitier', [(x, 275, z_), (x+w, 272, z_-1), (x+w-4, 268, z_-h), (x+5, 280, z_+2-h*.9)], [(0, 1, 2, 3), (3, 2, 1, 0)]); [K.boite(x+u-2.5, x+u+2.5, 271, 279, z_-4, z_+6, 'laiton') for u in (5, w-7)]
K.fin()
# circulation
ancre('chemin', (-30, 60, 0), id='rue', liens='porche')
ancre('chemin', (-30, 250, 0), id='porche', liens='rue,vest')
ancre('chemin', (-30, 430, 0), id='vest', liens='porche,esc,salle')
ancre('chemin', (-160, 300, 0), id='esc', liens='vest')
ancre('chemin', (250, 560, 0), id='salle', liens='vest,alc,vitre')
ancre('chemin', (480, 620, 0), id='alc', liens='salle')
ancre('chemin', (480, 250, 0), id='vitre', liens='salle')
ancre('poste', (770, 300, 0), (-1, 0, 0), metier='logeuse')
ancre('interaction', (370, 670, 120), (0, -1, 0), action='louer_alcove')
compte('interieur')
if os.environ.get('BORNES'):
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        if o.type == 'MESH':
            V = [o.matrix_world@Vector(c) for c in o.bound_box]; a, b = max(v.x for v in V), min(v.z for v in V)
            if a > 861 and b < 1480: print('DEPASSE', o.name, round(a), round(b)); bilan() if os.environ.get('COMPTE') else None

# ================================================================ conduites de flanc et d'arrière : la vapeur à hauteur de main, les robinets
def conduite_rue(Mx, x0, x1, z, rayon=6., vannes=(), graine=0):
    K = Lot('Conduite_rue', Mx)
    K.tube([V3(q) for q in ((x0, -2, z-40), (x0, -26, z-40), (x0, -26, z), (x1, -26, z), (x1, -26, z-60), (x1, -2, z-60))], rayon, 'cuivre', 8, bouts=True)
    for x in np.arange(x0+60, x1-30, 130): K.boite(x-3, x+3, -33, 1, z-rayon-5, z-rayon+1, 'fer_noir', '+y'); K.rev([(rayon+1.8, -2.4), (rayon+1.8, 2.4)], (x, -26, z), UX, 'laiton_mat', 8)
    for x in np.arange(x0+125, x1-60, 260): K.rev([(rayon+3.5, -2), (rayon+3.5, 2)], (x, -26, z), UX, 'fonte', 8)
    K.fin()
    for x in vannes: robinet(Mx@V3((x, -26, z)), Mx.to_3x3()@UX, Mx.to_3x3()@V3((0, -1, 0)), rayon)
conduite_rue(LG, -500, 340, 318, 6, vannes=(-230,), graine=1)
conduite_rue(LB, -450, 450, 322, 6.5, vannes=(60,), graine=2)
compteur(LB, -250, 140, .4, graine=11); compteur(LB, -180, 152, .75, genre='courant', graine=12)
compteur(LG, lg(1560), 140, .5, graine=13)
affiche(LB, 120, 170, 'cons_purge_voisin', 46, graine=9)
affiche(LB, -380, 160, 'rec_labas', 44, graine=10)
affiche(LG, lg(1600), 180, 'tarif_burette', 40, graine=11)
# borne-fontaine à eau de tête sur la façade arrière : bassin de fonte, bec de laiton
K = Lot('Bassin', LB)
K.boite(232, 300, -44, 1, 68, 86, 'fonte'); K.boite(238, 294, -38, -6, 83, 86.4, 'trou', '-z'); K.boite(246, 286, -30, -1, 0, 68, 'fonte', '-z')
K.tube([V3(q) for q in ((266, -2, 150), (266, -20, 150), (266, -22, 132))], 3, 'laiton', 8, bouts=True); K.boite(256, 276, -5, 1, 120, 172, 'fonte', '+y'); K.cyl((266, -5, 160), (266, -16, 160), 2, 'laiton', 6); K.cyl((259, -16, 160), (273, -16, 160), 2, 'laiton', 6)
K.col(232, 300, -44, 0, 0, 86); K.fin()
vapeur(LB@V3((266, -22, 128)), (0, 0, -1), .2, .03, .6, 'goutte', .4)
ancre('interaction', LB@V3((266, -30, 120)), (0, 1, 0), action='eau_de_tete')

# ================================================================ sorties de la vapeur au pied
bouche_purge(TG, gy(560), 34, debit=.8, rythme=.1)
vapeur((-850, 165, 60), (-.4, -1, 0), .5, .12, .8, 'vapeur', .7)
exporter(dict(titre='Immeuble de logis des Trois-Marteaux', resume="Logis à ossature de fonte : la machine de chauffe au rez, la chambrée aux alcôves, un étage refait après l'incendie et facturé aux locataires", fiche='docs/vie-quotidienne/logis-et-voisinage.md', metier='logeur de chaleur'), taille=(1810, 2100, 2310), tolerer=('Fusibles',))
