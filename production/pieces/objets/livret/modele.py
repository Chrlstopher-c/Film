# Livret de dette (ENE-POSTE-CAI-03, SOC-ECO-LIV) : 22 feuilles de cuivre 80 x 120, couverture avant de laiton,
# couverture arrière perdue et refaite en fer-blanc, deux anneaux d'acier (le second refait), moraillon et cadenas.
# Compteur d'ouvertures en tête : la languette du moraillon tire une tringle, le cliquet avance le pignon de 12,
# qui mène la roue de 18 calée sur les tambours. Un coin de couverture, cassé au pouce, laisse lire les poinçons.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('livret', 'objet')

F = base3((0, 0, 0), UX, -UY)          # repère de face : x local = X, y local = Z, z local = vers l'avant
# frappe au poinçon droit : chaque lettre est faite de traits (grille 2 x 4), deux triangles par trait
APLATS = {}
TRAITS = {'0': '00-04 04-24 24-20 20-00', '2': '04-24 24-22 22-02 02-00 00-20', '4': '14-01 01-21 14-10', '6': '24-04 04-00 00-20 20-22 22-02',
    '7': '04-24 24-10', '8': '00-04 04-24 24-20 20-00 02-22', 'A': '00-04 04-24 24-20 02-22', 'D': '00-04 04-14 14-23 23-21 21-10 10-00',
    'E': '00-04 04-24 02-12 00-20', 'F': '00-04 04-24 02-12', 'I': '10-14', 'L': '04-00 00-20', 'N': '00-04 04-20 20-24',
    'O': '00-04 04-24 24-20 20-00', 'P': '00-04 04-24 24-22 22-02', 'R': '00-04 04-24 24-22 22-02 02-20', 'T': '04-24 14-10',
    'V': '04-10 10-24', '-': '02-22'}
def grave(t, M, h, m='encre'):
    e = h*.13; lw = [(.5 if c == ' ' else .2 if c == 'I' else 1.0) for c in t]; cap = h*.72; lg = cap*.5
    pas = [w*lg+h*.16 for w in lw]; x = -(sum(pas)-h*.16)/2
    V, Fa = APLATS.setdefault(m, ([], []))
    def quad(Q):
        k = len(V); V.extend(tuple(M @ V3((u, v, .002))) for u, v in Q); Fa.append((k, k+1, k+2, k+3))
    for c, w, p in zip(t, lw, pas):
        acc = c == 'É'; c = 'E' if acc else c
        x0 = x if c != 'I' else x-lg*.4
        if acc: quad([(x0+lg*.35, cap*.56), (x0+lg*.35+e, cap*.56), (x0+lg*.8+e, cap*.82), (x0+lg*.8, cap*.82)])
        for seg_ in TRAITS.get(c, '').split():
            a, b = [V3((x0+int(seg_[i])/2*lg, (int(seg_[i+1])/4-.5)*cap, 0)) for i in (0, 3)]
            d = (b-a).normalized(); n = V3((-d.y, d.x, 0))*e/2; a, b = a-d*e/2, b+d*e/2
            quad([tuple((a-n)[:2]), tuple((b-n)[:2]), tuple((b+n)[:2]), tuple((a+n)[:2])])
        x += p
    R_ = M.to_3x3(); p0 = V3(V[-4]); n = R_ @ V3((0, 0, .03)); u = R_ @ V3((.02, 0, 0))     # languette de contact
    k = len(V); V.extend(tuple(q) for q in (p0+n, p0+n+u, p0-n+u, p0-n)); Fa.append((k, k+1, k+2, k+3))
def av(x, z, y): return base3((x, y, z), UX, -UY)
def ar(x, z, y): return base3((x, y, z), -UX, UY)
def clou(x, z, y, r, m='acier', s=-1):
    tour('Clou', [(r, -.02), (r*.75, r*.6), (0, r*.6)] if r > .12 else [(r, -.02), (0, r*.8)], repere((x, y, z), (0, s, 0)), m, 6)
def plat(nom, pts, y, ep, mat, b=.02): return plaque(nom, [pts], ep, av(0, 0, y), mat, b)
def rect(x0, x1, z0, z1): return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
def aplat(nom, pts, y, mat):           # pastille sans épaisseur, face à l'avant
    V, Fa = APLATS.setdefault(mat, ([], [])); k = len(V)
    V.extend((x, y, z) for x, z in pts); Fa.append(tuple(range(k, k+len(pts))))
    if len(Fa) > 1: return
    k = len(V); x, z = pts[0]                      # languette : le bord du trou a de l'épaisseur
    V.extend([(x, y, z), (x+.02, y, z), (x+.02, y+.02, z), (x, y+.02, z)]); Fa.append((k, k+1, k+2, k+3))

# ---------------- le bloc de feuilles (6 mm), tranche irrégulière : coins cornés
rng = np.random.default_rng(417)
N = 6
for i in range(N):
    y = -.262+i*.1048
    dx, dz = rng.uniform(-.06, .09), rng.uniform(-.07, .07)
    c = rng.uniform(.08, .5)
    pts = [(-4.45, -6.05+dz), (3.75+dx-c, -6.05+dz), (3.75+dx, -6.05+dz+c*.8), (3.75+dx, 5.95+dz), (-4.45, 5.95+dz)]
    plat('Feuille', pts, y, .09, ('cuivre', 'cuivre', 'laiton_mat')[i % 3] if i < 4 else 'bronze', .012)
FY = -.307                             # face de la feuille courante

# ---------------- couverture avant : laiton, coin bas droit cassé (le pouce qui feuillette)
avant = [(-4.5, -6.5), (-.9, -6.5), (-.45, -5.9), (-.62, -5.55), (.35, -5.0), (1.25, -4.85), (1.6, -4.0), (2.5, -3.45),
         (2.75, -2.85), (3.5, -2.9), (4.25, -2.35), (4.25, 6.05), (3.85, 6.45), (-4.1, 6.45), (-4.5, 6.05)]
plat('Couverture_avant', avant, -.35, .12, 'laiton_mat', .035)
# pli embouti qui raidit la tôle
tuyau('Nervure', [(-2.55, -.405, -5.9), (-2.55, -.405, 5.9)], .085, 'laiton_mat', lisse=False, n=6)

# ---------------- couverture arrière : fer-blanc refait, plus étroit, percé à la main
plat('Couverture_arriere', [(-4.46, -6.38), (3.72, -6.56), (4.2, -6.1), (4.08, 6.3), (-4.42, 6.5)], .35, .12, 'fer_blanc', .03)
for z in (-6.0, 6.05):
    for x in (-2.6, 3.3):
        clou(x, z, .41, .15, s=1)
for z in (-2.1, 2.3):
    tuyau('Nervure_ar', [(-2.6, .41, z), (3.4, .41, z-.05)], .09, 'fer_blanc', lisse=False, n=6)
# comptes au clou : des cinquaines, la cinquième barre en travers (jour de vanne close)
for k, (n, z) in enumerate(((5, .9), (5, .9), (5, .9), (5, -.6), (3, -.6))):
    x0 = 2.6-1.55*(k if k < 3 else k-3)
    for j in range(min(n, 4)):
        x = x0-j*.22
        aplat('Entaille', [(x+.03, z-.45), (x-.02, z-.45), (x+.01, z+.45), (x+.06, z+.45)], .412, 'trou')
    if n == 5: aplat('Barre5', [(x0+.2, z-.22), (x0+.19, z-.28), (x0-.84, z+.2), (x0-.83, z+.26)], .414, 'trou')
grave('24', ar(.6, -4.2, .418), 1.1)   # numéro de métier

# ---------------- la feuille courante : poinçons rond (1 th), carré (2 th), fente (3 th)
def rond(x, z, r=.1, y=FY-.004, m='trou'): aplat('Rond', [(x+r*math.cos(a), z+r*math.sin(a)) for a in np.arange(6)*math.pi/3], y, m)
for r_, z in enumerate(np.arange(-2.55, -5.75, -.31)):
    for c_, x in enumerate(np.arange(-.3, 3.65, .31)):
        if z > -3.0 and x < 2.6: continue
        if x < -.5+(-4.9-z)*.6 and z < -5: pass
        if z < -5.0 and x > 1.3: break           # la ligne s'arrête au milieu : le solde en est là
        t = rng.uniform()
        if t < .62: rond(x, z)
        elif t < .80: aplat('Carre', rect(x-.1, x+.1, z-.1, z+.1), FY-.004, 'trou')
        elif t < .88: aplat('Fente', rect(x-.05, x+.05, z-.2, z+.2), FY-.004, 'trou')
        elif t < .91: rond(x, z, .15, FY-.006, 'laiton')      # trou rebouché à la brasure

# ---------------- œillets et anneaux
CX, RX, RY, PENTE = -4.45, 1.02, .98, .62
for k, (z, mat, rf) in enumerate(((3.6, 'acier', .21), (-3.6, 'fer_noir', .17))):
    a = np.linspace(0, 2*math.pi, 15)
    tuyau('Anneau', [(CX+RX*math.cos(t), RY*math.sin(t), z+PENTE*math.sin(t)) for t in a], rf, mat, lisse=False, n=6, bouts=False)
    for s in (-1,):
        xc = CX+RX*math.sqrt(1-(.41/RY)**2)
        tour('Oeillet', [(.34, -.05), (.34, .03), (.26, .06), (.2, .02)], repere((xc, s*.4, z+s*PENTE*.42), (0, s, 0)), 'laiton' if s < 0 else 'acier', 8)
    if k == 0:                         # manchon de jonction de l'anneau d'origine
        barre('Manchon', (CX-RX, -.24, z-.14), (CX-RX, .24, z+.14), .25, 'acier_poli', n=8)
    else:                              # anneau refait : fil de fer, bouts tortillés
        tuyau('Ligature', [(CX-RX+.17*math.cos(t*2.3), -.33+t*.055, z-.2+t*.034+.19*math.sin(t*2.3)) for t in np.linspace(0, 12, 16)], .055, 'cuivre', lisse=False, n=4)

# ---------------- onglets sur la tranche : années des feuilles et frappes de métier
for i, (z, y, mat, t) in enumerate(((3.9, -.2, 'fer_blanc', '86'), (2.2, -.07, 'laiton', '87'), (.9, .06, 'fer_blanc', '88'), (-1.9, .19, 'bronze', 'F'))):
    x1 = 5.5-(.14 if i == 1 else 0)
    plat('Onglet', [(3.6, z-.62), (x1-.3, z-.62), (x1, z-.34), (x1, z+.34), (x1-.3, z+.62), (3.6, z+.62)], y, .07, mat, .015)
    grave(t, av(4.86, z, y-.038), .66)

# ---------------- plaque de propriété et somme de naissance
def cartouche(x, z, w, h, mat, lignes):
    plaque('Cartouche', [rectangle(w, h, .18)], .1, av(x, z, -.445), mat, .025)
    for t, dz, s, m in lignes: grave(t, av(x, z+dz, -.498), s, m)
    for sx in (-1, 1):
        for sz in (-1, 1): clou(x+sx*(w/2-.17), z+sz*(h/2-.17), -.49, .095)
cartouche(.55, 3.55, 5.5, 2.3, 'fer_blanc', (('PROPRIÉTÉ', .6, .56, 'encre'), ('DE LA FONDERIE', .02, .5, 'encre'), ('VII-2208', -.65, .5, 'encre')))
grave('4 200', av(-.35, .9, -.416), 1.25)     # frappé à la presse, noirci sous les doigts
tuyau('Souligne', [(-2.0, -.41, .1), (1.3, -.41, .1)], .035, 'trou', lisse=False, n=4)

# ---------------- réparations : fente recousue de trois agrafes, pièce rivetée
tuyau('Fissure', [(-4.48, -.412, -1.25), (-3.7, -.412, -1.05), (-3.25, -.412, -1.4), (-2.2, -.412, -1.2), (-1.55, -.412, -1.55)], .032, 'trou', lisse=False, n=3)
for x, z in ((-4.05, -1.14), (-3.0, -1.35), (-2.0, -1.28)):
    tuyau('Agrafe', [(x-.06, -.38, z-.42), (x-.04, -.5, z-.34), (x+.04, -.5, z+.34), (x+.06, -.38, z+.42)], .07, 'acier', lisse=False, n=5)
plaque('Piece', [[(-1.25, -.85), (1.1, -.7), (1.25, .65), (-.95, .95)]], .07, av(-1.0, -3.35, -.43)@Matrix.Rotation(.13, 4, 'Z'), 'tole', .02)
for dx, dz in ((-.85, -.6), (.8, -.5), (.9, .42), (-.65, .65)):
    clou(-1.0+dx, -3.35+dz, -.462, .14, 'cuivre' if dx > .85 else 'acier')
# laiton blanchi là où le pouce ouvre
aplat('Pouce', [(3.55+.55*math.cos(a)-.2*math.sin(a), -1.75+.55*math.sin(a)+.3*math.cos(a)) for a in np.arange(10)*math.pi/5], -.413, 'laiton')

# ---------------- moraillon et cadenas (bord droit)
ZH = -.55
for y in (-.46, .46):                  # la languette part du dos et coiffe la tranche
    x0 = 2.9 if y < 0 else 2.2
    plat('Moraillon', rect(x0, 4.45, ZH-.42, ZH+.42) if y > 0 else [(x0, ZH-.25), (x0+.3, ZH-.42), (4.45, ZH-.42), (4.45, ZH+.42), (x0+.3, ZH+.42), (x0, ZH+.25)], y, .1, 'acier', .025)
boite('Dos_moraillon', (4.45, 0, ZH), (.14, 1.02, .84), 'acier', .04)
tour('Charniere', arrondir([(0, -.5), (.13, -.5), (.13, .5), (0, .5)], .03), repere((2.35, .5, ZH), UZ), 'acier', 8)
for x in (2.55, 3.15): clou(x, ZH, .51, .15, 'cuivre', 1)
XS = 3.35                              # tenon de la couverture, passé dans la fente du moraillon
tuyau('Tenon', [(XS, -.4, ZH-.27), (XS, -.88, ZH-.2), (XS, -.88, ZH+.2), (XS, -.4, ZH+.27)], .1, 'acier_poli', lisse=False, n=6)
# anse dans le tenon, corps du cadenas dessous
tuyau('Anse', [(XS-.5, -.92, -1.45), (XS-.5, -.9, -.85), (XS-.34, -.84, -.55), (XS, -.8, -.43), (XS+.34, -.84, -.55), (XS+.5, -.9, -.85), (XS+.5, -.92, -1.45)], .16, 'acier_poli', n=4)
corps = [(-.95, .55), (.95, .55), (.95, -.35), (.62, -.82), (0, -1.02), (-.62, -.82), (-.95, -.35)]
plaque('Cadenas', [arrondir(corps, .14, ferme=True)], .7, av(XS, -1.9, -.98), 'fer_noir', .1)
plaque('Joue', [[(x*.78, z*.76-.04) for x, z in corps]], .08, av(XS, -1.9, -1.36), 'bronze', .02)
for x, z in ((-.55, .2), (.55, .2), (0, -.68)): clou(XS+x, -1.9+z, -1.398, .1)
rond(XS, -1.95, .17, -1.404); aplat('Panneton', rect(XS-.07, XS+.07, -2.38, -1.95), -1.404, 'trou')
tuyau('Cache', [(XS, -1.42, -1.62), (XS+.33, -1.43, -1.95)], .06, 'laiton', lisse=False, n=5)

# ---------------- compteur d'ouvertures : trois tambours, roue de 18 et pignon de 12 (module 0,5 mm)
ZC, YC = 6.95, -.78
for x, c in ((-2.02, '0'), (-1.0, '4'), (.02, '7')):
    tour('Tambour', [(0, -.47), (.62, -.47), (.62, .47), (0, .47)], repere((x, YC, ZC), UX), 'peinture_noire', 12)
    grave(c, av(x, ZC, YC-.603), .86, 'email_blanc')
barre('Arbre', (-2.75, YC, ZC), (1.95, YC, ZC), .12, 'acier', n=8)
for x in (-2.66, .68):                 # flasques
    plaque('Flasque', [[(-.62, -.72), (.45, -.8), (.75, 0), (.45, .8), (-.62, .72)]], .2, base3((x, YC, ZC), UY, UX), 'laiton', .04)
    vis((x+(.1 if x > 0 else -.1), YC, ZC), UX if x > 0 else -UX, .14, rondelle=False)
plat('Lunette_h', rect(-2.76, .78, ZC+.55, ZC+1.02), -1.36, .12, 'laiton', .035)
plat('Lunette_b', rect(-2.76, .78, ZC-1.0, ZC-.52), -1.36, .12, 'laiton', .035)
for x in (-2.63, -1.51, -.49, .65): boite('Montant', (x, -1.36, ZC), (.16, .12, 1.12), 'laiton', .025)
for x, z in ((-2.55, ZC+.8), (.57, ZC-.77)): vis((x, -1.42, z), -UY, .1, tete='fendue', rondelle=False)
boite('Semelle', (-.98, -.5, 5.95), (3.55, .3, .75), 'laiton', .06)      # vissée sur la couverture
for x in (-2.3, .35): vis((x, -.65, 5.75), -UY, .16, rondelle=False)
# train : roue sur l'arbre des tambours, pignon à cliquet dessous
A = repere((1.3, YC, ZC), UX)
down = A.to_3x3().inverted() @ V3((0, 0, -1)); ang = math.degrees(math.atan2(down.y, down.x))
B, ph = engrener(A, .05, 18, 12, ang, 0.0)
roue('Roue18', .05, 18, .26, A, 'laiton')
roue('Pignon12', .05, 12, .26, B, 'acier')
pB = B.translation
barre('Axe_pignon', (.66, pB.y, pB.z), (1.75, pB.y, pB.z), .09, 'acier_poli', n=6)
tour('Rochet', [(0, -.07), (.3, -.07), (.3, .07), (0, .07)], repere((1.62, pB.y, pB.z), UX), 'fer_noir', 16, mod=lambda a, k: 1-.28*((a*10/(2*math.pi)) % 1))
boite('Bride_axe', (.8, -.55, pB.z), (.22, .46, .42), 'laiton', .05)
# cliquet et tringle jusqu'au tenon du moraillon
tuyau('Cliquet', [(1.62, pB.y-.28, pB.z+.12), (1.62, -1.12, pB.z-.1), (1.62, -.9, pB.z-.5)], .08, 'acier', lisse=False, n=5)
tuyau('Tringle', [(1.62, -.9, pB.z-.45), (2.3, -.55, 5.45), (3.85, -.52, 4.9), (3.85, -.52, .7), (XS, -.55, ZH+.3)], .085, 'acier_poli', lisse=False, n=6)
for x, z in ((3.85, 4.1), (3.85, 2.1)):
    boite('Guide', (x, -.48, z), (.34, .2, .26), 'laiton', .04)
tuyau('Rappel', [(3.85+.16*math.cos(t), -.52+.16*math.sin(t), 3.3-t*.05) for t in np.linspace(0, 20, 22)], .032, 'acier', lisse=False, n=3)

# ---------------- chaînette au flanc du porteur : oreille rivée, trois maillons, mousqueton
boite('Oreille', (-3.6, -.02, -6.62), (.7, .7, .5), 'acier', .08)
clou(-3.6, -6.55, -.37, .15, 'cuivre')
def maillon(z, plan, mat='acier', rf=.09, h=.42, l=.24):
    u = UX if plan else UY
    tuyau('Maillon', [V3((-3.6, 0, z))+u*(l*math.cos(t))+UZ*(h*math.sin(t)) for t in np.linspace(0, 2*math.pi, 8)], rf, mat, lisse=False, n=5, bouts=False)
maillon(-6.97, True); maillon(-7.32, False, 'fer_noir'); maillon(-7.62, True, rf=.11, h=.32)

for m, (V, Fa) in APLATS.items(): maillage('Percements', V, Fa, m)
for m, (V, Fa) in APLATS.items(): maillage('Percements', V, Fa, m)
exporter(dict(titre='Livret de dette', resume='feuilles de cuivre percées entre laiton et fer-blanc, sous cadenas et compteur', fiche='docs/energie/poste-de-recharge/caisse-et-livret.md'), au_sol=False, taille=(11, 2.5, 16))
