"""Établi d'ajusteur : plateau de tôle forte sur quatre pieds de fer, étau à gauche, tour d'horloger à pédale à droite.
Énergie : le pied de l'ajusteur sur la pédale. Transformation : pédale, bielle, maneton, volant de fonte, courroie de mailles,
broche, puis engrenages (12 et 24 dents, module 4 mm) vers la vis mère qui mène le chariot. Mouvement : la pièce tourne,
le burin avance seul. Chaleur perdue : copeaux et huile au sol, coussinets à regraisser. Entretien : burette, godets
graisseurs, courroie ragrafée, plateau rapiécé sous l'étau."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('etabli', 'objet', tol=.16)
import random
rnd = random.Random(2261)
I = Matrix.Identity(4)

def B(nom, c, d, mat, b=0., Mx=None, sans=''):
    """pavé à chants vifs, sauf chanfrein franc (0,9 et plus) sur les pièces de fonte qu'on voit de près"""
    return boite(nom, c, d, mat, b if b >= .9 else 0., Mx, sans)
def lathe(nom, prof, Mx, mat, n=6):
    """tour économe : [(rayon, z)...] ; un rayon nul fait un point, les bouts pleins sont fermés par un seul polygone"""
    V = []; R_ = []
    if n > 8 and nom not in ('Jante', 'Abat_jour', 'Dedans'): n = 8
    for r, z in prof:
        k = 1 if r <= 0 else n; R_.append(list(range(len(V), len(V)+k)))
        V += [Mx@V3((r*math.cos(j*math.tau/n), r*math.sin(j*math.tau/n), z)) for j in range(k)]
    F = []
    for A_, B_ in zip(R_, R_[1:]):
        for j in range(n):
            a, b = A_[j % len(A_)], A_[(j+1) % len(A_)]; c, d = B_[(j+1) % len(B_)], B_[j % len(B_)]
            f = [a, b, c, d]; f = [v for i, v in enumerate(f) if v != f[i-1]]
            if len(f) > 2: F.append(f)
    if len(R_[0]) > 1: F.append(R_[0][::-1])
    if len(R_[-1]) > 1: F.append(R_[-1])
    return maillage(nom, V, F, mat, lisse=40.)
def cyl(nom, a, b, r, mat, n=5):
    a, b = V3(a), V3(b); n = 4 if r < 1.2 else min(n, 7)
    return lathe(nom, [(r, 0), (r, (b-a).length)], repere(a, b-a), mat, n)
def fil(nom, pts, r, mat, n=3): return tuyau(nom, [V3(p) for p in pts], r, mat, lisse=False, n=n)
def prisme(nom, pts, ep, Mx, mat):
    """découpe plate d'épaisseur ep, chants vifs"""
    k = len(pts); V = [Mx@V3((x, y, z)) for z in (-ep/2, ep/2) for x, y in pts]
    return maillage(nom, V, [list(range(k))[::-1], list(range(k, 2*k))]+[[i, (i+1) % k, k+(i+1) % k, k+i] for i in range(k)], mat, lisse=30.)
def tete(p, n=(0, 0, 1), r=.6, mat='acier'):
    """tête de vis carrée ; les petites sont des pointes de diamant à 4 triangles"""
    F = repere(p, n, (p[0]*7+p[1]*3) % 1.6)
    if r < 1.2:
        V = [F@V3((x*r*1.2, y*r*1.2, -r*.2)) for x, y in ((1, 0), (0, 1), (-1, 0), (0, -1))]+[F@V3((0, 0, r*.9))]
        return maillage('Tete', V, [[k, (k+1) % 4, 4] for k in range(4)], mat, lisse=20.)
    V = [F@V3((x*r*k, y*r*k, z*r)) for k, z in ((1.2, -.25), (1., .8)) for x, y in ((1, 0), (0, 1), (-1, 0), (0, -1))]
    maillage('Tete', V, [[k, (k+1) % 4, 4+(k+1) % 4, 4+k] for k in range(4)]+[[4, 5, 6, 7]], mat, lisse=30.)
def plat(nom, pts, z, mat):
    """tache, éclat ou copeau : un polygone posé à plat"""
    maillage(nom, [(x, y, z+(.06 if k else -.14)) for k, (x, y) in enumerate(pts)], [list(range(len(pts)))], mat, lisse=5.)

TOP = 92.
def denture(nom, F, z, ep, mat, phase, m=.4):
    """roue droite pleine (trois points par dent), moyeu et vis de calage, inscrite au registre du contrôle"""
    A = F@Matrix.Rotation(phase, 4, 'Z'); rp = m*z/2
    pts = [(r*math.cos((k+da)*math.tau/z), r*math.sin((k+da)*math.tau/z)) for k in range(z) for da, r in ((-.3, rp-1.16*m), (0, rp+m), (.3, rp-1.16*m))]
    o = prisme(nom, pts, ep, A, mat); lathe(nom+'_moyeu', [(rp*.42, -ep*.8), (rp*.42, ep*.8)], A, 'fer_noir', 8)
    lathe(nom+'_axe', [(.5, ep*.6), (.5, ep*1.3)], A, 'acier_poli', 5)
    ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0, M=A.copy()))
# ------------------------------------------------------------- plateau : tôle forte percée pour la courroie, ceinture de cornière
XB, YB = 40.5, -8.
fente = lambda y: [(XB-2.6, y-2.2), (XB+2.6, y-2.2), (XB+2.6, y+2.2), (XB-2.6, y+2.2)]
plaque('Plateau', [[(-99, -31), (99, -31), (99, 39), (-99, 39)], fente(YB-10.6), fente(YB+10.6)], 4.4, Matrix.Translation((0, 0, TOP-2.2)), 'tole', .35)
for y in (-31.4, 39.4):
    B('Rive', (0, y, TOP-3.4), (200, 1.4, 6.4), 'fer_noir', .3)
for x in (-99.4, 99.4): B('Rive_bout', (x, 4, TOP-3.4), (1.4, 72, 6.4), 'fer_noir', .3)
for x in np.arange(-93, 96, 62):
    if -22 < x < 8: continue
    tete((x, -32.1, TOP-3.4), (0, -1, 0), .75)
# bord du devant poli par le ventre et les avant-bras, plus large au poste de l'étau et du tour
plat('Poli_etau', [(-84, -31), (-52, -31), (-55, -26), (-66, -23), (-80, -27)], TOP+.04, 'acier_poli')
plat('Poli_tour', [(36, -31), (74, -31), (70, -26), (56, -23), (42, -27)], TOP+.04, 'acier_poli')
B('Poli_rive', (-67, -32.15, TOP-.9), (26, .3, 1.2), 'acier_poli')
B('Poli_rive2', (58, -32.15, TOP-.9), (22, .3, 1.0), 'acier_poli')
# plaque rapportée sous les coups de marteau, de travers, vissée
M_ = base3((-27, 17, TOP+.2), (1, .09, 0), UZ)
B('Rapiece', (0, 0, 0), (27, 19, .6), 'tole_rouillee', .15, M_)
for x in (-11.5, 11.5):
    for y in ((-7.5,) if x < 0 else (7.5,)): tete(M_@V3((x, y, .3)), UZ, .65, 'bronze' if x < 0 else 'acier')
# dosseret et râtelier : limes et tournevis passés dans leurs fentes
B('Dosseret', (-58, 37.5, TOP+2), (78, 2.4, 4.4), 'fer_noir', .25)
B('Ratelier', (-58, 35.4, TOP+9), (74, 3.6, .8), 'fer_noir', .2)
for x in (-94, -22):
    B('Montant_rat', (x, 37.4, TOP+6), (2, 2, 7), 'fer_noir', .2)
    B('Patte_rat', (x, 35.8, TOP+9), (2, 2.4, 1.2), 'fer_noir')
for k, x in enumerate(np.arange(-88, -28, 7.4)):
    kind = (0, 1, 0, 2, 1, 0, 0, 2, 1)[k % 9]
    if k in (1, 3, 5, 7): continue  # la place vide : la lime est sur la pièce
    mm = ('laiton_mat', 'fer_noir', 'cuivre')[kind]; h = rnd.uniform(5.5, 8)
    cyl('Manche_o', (x, 35.2, TOP+8), (x, 35.2, TOP+8+h), 1.15 if kind else 1.35, mm)
    cyl('Lame_o', (x, 35.2, TOP+1), (x, 35.2, TOP+8), .55 if kind != 1 else .35, 'acier', 4)
# plaque de location, sur la rive du devant
B('Plaque', (-7, -32.35, TOP-3.3), (34, .5, 6.2), 'laiton_mat', .12)
texte("AJUSTAGE 2 261", base3((-7, -32.72, TOP-1.8), UX, -UY), 2.3, 'encre', 0)
texte("VIS PERDUE : 1 th", base3((-7, -32.72, TOP-4.6), UX, -UY), 1.9, 'encre', 0)
for x in (-22.6, 8.6): tete((x, -32.6, TOP-3.3), (0, -1, 0), .4, 'fer_noir')

# ------------------------------------------------------------- piétement : cornières, patins boulonnés, entretoises, goussets
for x in (-93, 93):
    for y in (-31, 34):
        B('Pied', (x, y, 44), (5.6, 5.6, 87.6), 'fer_noir')
        B('Patin', (x, y, .9), (11, 11, 1.8), 'fonte', .4)
        tete((x+3.8, y-3.8, 1.8), UZ, .9)
    cyl('Entretoise_cote', (x, -31, 17), (x, 34, 17), 1.7, 'fer_noir', 6)
    B('Traverse_haute', (x, 1.5, 85.5), (4, 65, 4), 'fer_noir', .3)
cyl('Entretoise_arriere', (-93, 34, 17), (93, 34, 17), 1.9, 'fer_noir', 6)
for a, b in (((-90, 35.6, 20), (-20, 35.6, 84)), ((-20, 35.6, 84), (50, 35.6, 20))):
    cyl('Contrevent', a, b, 1.1, 'fer_noir', 5)
B('Gousset_haut', (-20, 35.6, 84), (14, 1, 8), 'fer_noir', .2); tete((-20, 35, 82), (0, -1, 0), .9, 'bronze')
# pied avant droit fendu : éclisse rapportée
B('Eclisse', (93, -34.4, 33), (7.2, 1.4, 19), 'tole_rouillee', .2)
for z in (26.5, 36.5, 40): tete((93, -35.1, z), (0, -1, 0), .8, 'acier' if z != 36.5 else 'bronze')

# ------------------------------------------------------------- bloc à tiroirs, sous l'étau
X0, X1 = -90., -44.
for x in (X0+.6, X1-.6): B('Joue', (x, 5, 66), (1.2, 54, 43.6), 'peinture_verte', .3)
B('Fond_bloc', (-67, 31.6, 66), (46, 1, 43.6), 'peinture_verte')
B('Sole_bloc', (-67, 4.6, 44.6), (46, 55, 1.4), 'peinture_verte', .3)
for z in (60.4, 74.4):
    for x in (-88.2, -45.8): B('Coulisse', (x, 4, z), (1.6, 55, 1.2), 'fer_noir')
def tiroir(z, sorti, num):
    y = -22.6-sorti; h = 12.6
    B('Facade_tir', (-67, y, z+h/2), (44.4, 1.6, h), 'peinture_verte', .45)
    if sorti > 1:
        for x in (-88., -46.): B('Cote_tir', (x, y+17, z+h*.42), (.8, 34, h*.7), 'tole')
        B('Fond_tir', (-67, y+17, z+7), (42.4, 34, .8), 'tole')
        B('Dos_tir', (-67, y+33.6, z+h*.42), (42, .8, h*.7), 'tole')
    # poignée coquille et porte-étiquette
    B('Poignee', (-67, y-1.6, z+6), (13, 1.8, 1.8), 'laiton')
    B('Etiquette', (-53, y-.95, z+7.4), (7, .35, 3.6), 'laiton_mat', .08)
    if num == 'x': texte(num, base3((-53, y-1.14, z+7.4), UX, -UY), 2.4, 'encre', 0)
    for x in (-86.8,): tete((x, y-.8, z+10.4), (0, -1, 0), .55)
    return y
y1 = tiroir(73.8, 19, ''); y2 = tiroir(59.8, 9, ''); y3 = tiroir(45.1, 0, '')
B('Serrure', (-78, y3-1.0, 51.8), (4, .6, 5), 'fer_noir', .25); B('Entree_cle', (-78, y3-1.36, 51.4), (.7, .15, 2), 'trou')
# tiroir du haut : casiers de vis, roues de rechange, tarauds
for x in (-74, -60): B('Casier', (x, y1+9, 82.8), (.6, 16, 4), 'fer_blanc')
B('Casier_t', (-67, y1+17, 82.8), (42, .6, 4), 'fer_blanc')
for k, (x, r) in enumerate(((-83, 3.6), (-78.5, 2.6))):  # roues de rechange
    plat('Rechange', [(x+r*(1 if j % 2 else .72)*math.cos(j*math.tau/12), y1+4.5+k+r*(1 if j % 2 else .72)*math.sin(j*math.tau/12)) for j in range(12)], 81.3, 'laiton' if k else 'acier_poli')
for k, (x, mm) in enumerate(((-71, 'bronze'), (-67, 'acier_poli'), (-63.5, 'bronze'))):
    cyl('Vis_rech', (x, y1+2, 81.9), (x+1.5-k, y1+9, 81.9), 1., mm)
for k, x in enumerate((-55, -50)):
    cyl('Taraud', (x, y1+2.5, 81.9), (x+1, y1+11, 81.9), .9, 'acier_poli')
for k, x in enumerate((-82, -76, -69)):
    cyl('Lime_tir', (x, y2+2.5, 67.9), (x+5, y2+7, 67.9), .7, 'acier', 4); cyl('Manche_lim', (x+5, y2+7, 67.9), (x+9, y2+10.6, 67.9), 1.2, 'laiton_mat', 5)

# ------------------------------------------------------------- étagère basse : ce qui attend
B('Etagere', (-42, 19, 19.2), (100, 30, 1.2), 'tole', .25)
for x in (-88, -40, 6):
    B('Tasseau', (x, 19.5, 18), (2.5, 31, 2), 'fer_noir')
# Entretoises vers les pieds
B('Longrine', (-41.5, 5, 17), (103, 2.6, 2.6), 'fer_noir'); B('Longrine_r', (10, 19.5, 17), (2.6, 31, 2.6), 'fer_noir')
# caisse de pièces refusées
for c, d in (((-72, 8, 27), (30, 1, 15)), ((-72, 30, 27), (30, 1, 15)), ((-86.5, 19, 27), (1, 23, 15)), ((-57.5, 19, 27), (1, 23, 15))):
    B('Caisse', c, d, 'tole_rouillee', .2)
for x, y in ((-85, 7.55), (-59, 7.55)):
    for z in (31.5,): tete((x, y, z), (0, -1, 0), .9)
texte('REBUT', base3((-72, 7.4, 28), UX, -UY), 4.6, 'email_blanc', 0)
for k in range(3):
    a = V3((rnd.uniform(-82, -62), rnd.uniform(13, 25), rnd.uniform(29, 33))); d = V3((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(.1, 1.2))).normalized()*rnd.uniform(7, 11)
    cyl('Rebut', (a.x, a.y, 19.4), a+d, rnd.uniform(.9, 1.8), ('acier', 'laiton_mat', 'tole_rouillee', 'cuivre')[k % 4], 5)
# avant-bras démonté : deux tubes, coude, paume et trois doigts
for dy in (-2.2,): cyl('Radius', (-42, 15.6, 23.2), (-12, 13.6, 23.2), 2.2, 'acier', 6)
for x, y in ((-43, 16),): lathe('Coude_r', [(0, -3.6), (3.4, -3.4), (3.4, 3.4), (0, 3.6)], Matrix.Translation((x, y, 23.2)), 'bronze', 8)
B('Paume', (-10, 13.4, 22.4), (8, 8, 3.6), 'laiton_mat', .9)
for k, dy in enumerate((-2.6, 0, 2.6)):
    fil('Doigt', [(-6.5, 13.4+dy, 22.4), (-1.5, 13.4+dy*1.5, 22.6), (2.5, 13.4+dy*(1.9 if k else 1.1), 21)], .95, 'acier' if k else 'laiton', 5)
# ------------------------------------------------------------- étau : mors fixe, mors mobile sur coulisseau, vis et broche
EX, EY = -68., -20.
lathe('Embase_etau', [(0, 0), (9, 0), (9, 2), (7, 3.2), (0, 3.2)], Matrix.Translation((EX, EY, TOP)), 'fonte', 8)
for a in (.5, 2.2, 3.9, 5.5): tete((EX+7.6*math.cos(a), EY+7.6*math.sin(a), TOP+2.6), UZ, .9)
B('Col_etau', (EX, EY+1, TOP+6.5), (8, 8, 8), 'fonte')
B('Coulisseau', (EX, EY-6, TOP+6), (5, 22, 4.4), 'acier', .35)
def mors(y, s):
    maillage('Mors', [(EX+x, y+dy, z) for dy, pts in ((-2.4, ((-4, TOP+5), (4, TOP+5), (9, TOP+14), (9, TOP+18.4), (-9, TOP+18.4), (-9, TOP+14))),
                                                    (2.4, ((-4, TOP+5), (4, TOP+5), (9, TOP+14), (9, TOP+18.4), (-9, TOP+18.4), (-9, TOP+14)))) for x, z in pts],
             [[0, 1, 2, 3, 4, 5], [11, 10, 9, 8, 7, 6]]+[[i, i+6, (i+1) % 6+6, (i+1) % 6] for i in range(6)], 'fonte', lisse=20.)
    B('Mordache', (EX, y+s*2.8, TOP+17), (17.6, 1, 3.6), 'acier_poli', .15)
    for x in (-5, 5): tete((EX+x, y-s*2.45, TOP+17), (0, -s, 0), .6)
mors(EY+2.5, -1); mors(EY-5.9, 1)
cyl('Vis_etau', (EX, EY-9, TOP+9.5), (EX, EY-17.2, TOP+9.5), 1.7, 'acier', 8)
for k in range(2): cyl('Filet', (EX, EY-9.8-k*1.9, TOP+9.5), (EX, EY-10.5-k*1.9, TOP+9.5), 2.1, 'acier', 8)
cyl('Tete_vis', (EX, EY-15.6, TOP+9.5), (EX, EY-18.8, TOP+9.5), 2.8, 'fonte', 8)
BR = base3((EX-2.5, EY-17.3, TOP+9.5), (1, 0, -.55), (0, -1, 0))
cyl('Broche_etau', BR@V3((-7, 0, 0)), BR@V3((11, 0, 0)), .85, 'acier_poli', 6)
for x in (-7, 11): lathe('Boule', [(0, -1.5), (1.35, -.8), (1.35, .8), (0, 1.5)], BR@repere((x, 0, 0), (1, 0, 0)), 'acier_poli', 5)
# pièce en cours : une roue de laiton dont la moitié des dents reste à limer
def brut():
    pts = []
    for k in range(14):
        for da, r in ((-.3, 4.3), (-.1, 5.3), (.1, 5.3), (.3, 4.3)):
            a = (k+da)*math.tau/14
            if k < 8: pts.append((r*math.cos(a), r*math.sin(a)))
            elif da in (-.3, .1): pts.append((5.3*math.cos(a), 5.3*math.sin(a)))
    return pts
prisme('Brut', brut(), 2.2, base3((EX+.8, EY-1.9, TOP+19.8), UX, -UY), 'laiton')
lathe('Trou_brut', [(1.4, .9), (1.4, 1.13), (0, 1.18)], base3((EX+.8, EY-1.9, TOP+19.8), UX, -UY), 'trou', 6)
# lime posée en travers de la denture, poignée vers la main
a, b = V3((EX-9, EY-1.6, TOP+25.6)), V3((EX+9, EY-4, TOP+24.9)); d = (b-a).normalized()
B('Lime', (10, 0, 0), (19, 1.9, .65), 'acier', .2, base3(a, d, UZ))
cyl('Soie', a+d*1, a-d*1.4, .45, 'acier', 5)
lathe('Manche_lime', [(.5, 0), (1.3, .6), (1.6, 4.5), (1.1, 8), (0, 8.4)], repere(a-d*1, -d), 'fer_noir', 6)
for k in range(7):  # limaille de laiton sous les mors
    x, y, r = EX+rnd.gauss(2, 6), EY+rnd.gauss(-3, 6), rnd.uniform(.3, .9); y = max(-30, y); t = rnd.random()*6
    plat('Limaille', [(x+r*math.cos(t+j*2.1), y+r*math.sin(t+j*2.1)) for j in range(3)], TOP+(3.28 if (x-EX)**2+(y-EY)**2 < 36 else .08), 'laiton')

# ------------------------------------------------------------- tour d'horloger : banc, poupées, chariot, vis mère
H, HY = 106., YB
SY, SZ = -13., 100.8
B('Banc', (62.5, -8, TOP+3.6), (59, 6, 3), 'acier_poli')
for x in (36, 89):
    B('Pied_banc', (x, -8, TOP+1.4), (5, 14, 2.8), 'fonte')
    for y in (-13.4, -2.6): tete((x, y, TOP+2.8), UZ, .8)
def poupee(x, haut=True):
    B('Poupee', (x, -8, (TOP+5+H)/2), (3.6, 6.4, H-TOP-5), 'peinture_noire')
    cyl('Palier', (x-2, -8, H), (x+2, -8, H), 3.3, 'peinture_noire', 12)
    cyl('Coussinet', (x-2.4, -8, H), (x+2.4, -8, H), 1.9, 'bronze', 10)
    lathe('Godet', [(.4, 0), (.4, 1), (1.1, 1.3), (1.1, 2.8), (.7, 3.2), (0, 3.3)], Matrix.Translation((x, -8, H+3)), 'laiton', 5)
poupee(34.4); poupee(47)
B('Semelle_pp', (40.7, -8, TOP+5.8), (17, 7.4, 1.6), 'peinture_noire', .35)
for x in (33.8, 89):
    B('Palier_vis', (x, -11.4, SZ), (2.6, 7.6, 3.6), 'fonte')
    if x > 80: B('Jambe_vis', (x, -9.4, 98), (2.6, 3, 4), 'fonte', .3)

om = pivot('broche', (31, HY, H), None, (1, 0, 0))
with pris(om):
    cyl('Arbre_broche', (29, HY, H), (52, HY, H), 1.25, 'acier_poli', 8)
    lathe('Poulie', [(1.2, -4), (6.3, -4), (6.3, -3.1), (5.5, -2.7), (5.5, 2.7), (6.3, 3.1), (6.3, 4), (1.2, 4)], repere((XB, HY, H), (1, 0, 0)), 'laiton_mat', 8)
    lathe('Pince', [(3, 0), (3, 2), (2.2, 2.4), (2.2, 5), (.8, 6.4)], repere((49.6, HY, H), (1, 0, 0)), 'acier', 8)
    # pièce tournée : un arbre de montre d'Ouvré, épaulements finis, bout encore brut
    lathe('Arbre_piece', [(.6, 0), (1.5, .2), (1.5, 4), (.9, 4.3), (.9, 8), (2.1, 8.3), (2.1, 12), (1.2, 12.3), (.5, 17.8), (0, 18)], repere((55.2, HY, H), (1, 0, 0)), 'laiton', 5)
    tete((XB, HY, H+5.4), UZ, .6)
# engrenages de tête de cheval : broche 12 dents, vis mère 24 dents
M16, TH = .4, math.pi-math.atan2(5.2, 5.)
AX = (-1, 0, 0); c1 = V3((31, HY, H))
F1 = base3(c1, UY, AX); F2, ph2 = engrener(F1, M16, 12, 24, TH)
c2 = F2.translation.copy()
with pris(om): denture('pignon12', F1, 12, 1.6, 'acier', 0.)
vm = pivot('vis_mere', c2, None, (1, 0, 0))
with pris(vm): denture('roue24', F2, 24, 1.4, 'laiton', ph2)
SY, SZ = c2.y, c2.z
with pris(vm):
    cyl('Vis_mere', (29.8, SY, SZ), (91.6, SY, SZ), .95, 'acier', 8)
    T_ = np.linspace(0, 1, 5*4+1)
    fil('Filet_vm', [(37+49*t, SY+1.05*math.cos(t*5*math.tau), SZ+1.05*math.sin(t*5*math.tau)) for t in T_], .4, 'acier_poli', 3)
    lathe('Ecrou_bout', [(1.8, 0), (1.8, 1.4), (1, 1.8), (0, 1.8)], repere((90.3, SY, SZ), (1, 0, 0)), 'laiton', 5)
# chariot : selle sur le banc, noix sur la vis, porte-burin, manivelle transversale
B('Selle', (64, -9.6, TOP+6.4), (9, 11, 2.6), 'fonte')
B('Noix', (64, SY, SZ), (6, 4, 4.4), 'bronze')
B('Coulisse_t', (64, -15, TOP+10.3), (6, 12, 2), 'acier', .3)
B('Tourelle_o', (64, -13.6, TOP+12.6), (4.4, 4.4, 3), 'fonte')
tete((64, -13.6, TOP+14.1), UZ, 1.2)
B('Burin', (64, -10.6, H-.2), (1.1, 4.6, 1.1), 'acier_poli', .1)
cyl('Tige_t', (64, -20, TOP+10.3), (64, -24, TOP+10.3), .7, 'acier', 6)
lathe('Volant_t', [(2.4, 0), (3, .7), (2.4, 1.4), (2.4, 0)], repere((64, -23.4, TOP+10.3), (0, -1, 0)), 'laiton', 8)
B('Rayon_t', (64, -24.1, TOP+10.3), (5, .6, .8), 'laiton')
cyl('Poignee_t', (65.9, -24, TOP+11.9), (65.9, -27.4, TOP+11.9), .75, 'acier_poli', 6)
B('Branche_t', (65, -24.1, TOP+11.2), (2.4, .6, 2.2), 'laiton')
# poupée mobile : fourreau, pointe et volant arrière
B('Contre_poupee', (78, -8, TOP+9), (7, 6.4, 8), 'peinture_noire')
cyl('Nez_cp', (71.5, -8, H), (81, -8, H), 2.6, 'peinture_noire', 12)
cyl('Fourreau', (73.6, -8, H), (71, -8, H), 1.3, 'acier_poli', 8)
lathe('Pointe', [(1.3, 0), (0, 2.6)], repere((73.4, -8, H), (-1, 0, 0)), 'acier_poli', 6)
cyl('Vis_cp', (81, -8, H), (86, -8, H), .8, 'acier', 6)
VT = repere((86, -8, H), (1, 0, 0))
lathe('Volant_cp', [(2.6, -.2), (4.6, -.7), (4.6, .7), (2.6, .2), (1, 1.4), (0, 1.4)], VT, 'laiton', 10)
cyl('Poignee_cp', (86, -8, H+3.4), (89, -8, H+3.4), .6, 'acier_poli', 4)
cyl('Levier_bloc', (78, -11.2, TOP+7), (81.5, -16, TOP+9), .6, 'acier_poli', 5); tete((78, -11.3, TOP+7), (0, -1, 0), 1.1, 'bronze')
# tache d'huile et copeaux sous la broche
plat('Huile', [(44, -17), (52, -20), (58, -16), (55, -12), (47, -12.5)], TOP+.06, 'bitume')
for k in range(2):
    x, y = 57+rnd.gauss(0, 7), -23+rnd.gauss(0, 4); t = rnd.random()*6
    fil('Copeau', [(x+(.5+j*.12)*math.cos(t+j*1.7), y+(.5+j*.12)*math.sin(t+j*1.7), TOP+.05+j*.22) for j in range(4)], .2, 'laiton' if k % 3 else 'acier_poli', 3)

# ------------------------------------------------------------- commande à pédale : volant, courroie, maneton, bielle
FZ, FR, CR = 42., 22., 4.
vo = pivot('volant', (XB, YB, FZ), None, (1, 0, 0))
with pris(vo):
    lathe('Jante', [(17.5, -3.6), (22.6, -3.6), (FR, -2.2), (FR, 2.2), (22.6, 3.6), (17.5, 3.6), (17.5, -3.6)], repere((XB, YB, FZ), (1, 0, 0)), 'fonte', 11)
    for k in range(5):
        a = k*math.tau/5+.3; u = V3((0, math.cos(a), math.sin(a))); o = V3((XB, YB, FZ))
        B('Rayon_v', (10.6, 0, 0), (15, 2.6, 1.9), 'fonte', .5, base3(o, u, UX))
    cyl('Moyeu_v', (XB-4, YB, FZ), (XB+4, YB, FZ), 4.4, 'fonte', 10)
    cyl('Arbre_v', (26, YB, FZ), (58.4, YB, FZ), 1.4, 'acier', 8)
    B('Flasque', (58.6, YB, FZ-1.6), (2.2, 5, 10), 'fer_noir', 1.4)
    cyl('Maneton', (57.6, YB, FZ-CR), (63, YB, FZ-CR), 1.1, 'acier_poli', 8)
    # masselotte d'équilibrage vissée, seule pièce peinte
    B('Masselotte', (XB+3.9, YB, FZ+19), (1, 8, 4.4), 'peinture_rouge', .25)
    tete((XB+4.4, YB-2.6, FZ+19), (1, 0, 0), .8); tete((XB+4.4, YB+2.6, FZ+19), (1, 0, 0), .8)
# chaises pendantes du volant
for x in (29, 53.5):
    B('Chaise', (x, YB, 66), (2.6, 4.6, 44), 'fer_noir', .5)
    B('Semelle_ch', (x, YB, 86.8), (7, 14, 1.8), 'fer_noir', .3)
    cyl('Palier_v', (x-2.2, YB, FZ), (x+2.2, YB, FZ), 3.4, 'bronze', 10)
    lathe('Godet_v', [(.4, 0), (1, .3), (1, 1.8), (0, 2.2)], repere((x, YB-2.2, FZ+1.2), (0, -.8, .6)), 'laiton', 5)
    for y in (-13, -3): tete((x, y, 85.9), -UZ, .9)
cyl('Tirant_ch', (29, YB, 60), (53.5, YB, 60), .9, 'fer_noir', 5) if False else None
# courroie de mailles : deux brins tangents et les deux arcs
beta = math.asin((FR-5.5)/(H-FZ))
def arc(cz, r, a0, a1, n): return [(XB, YB+r*math.cos(a), cz+r*math.sin(a)) for a in np.linspace(a0, a1, n)]
chemin = arc(H, 5.95, beta, math.pi-beta, 5)+arc(FZ, FR+.45, math.pi-beta, 2*math.pi+beta, 12)
balayage('Courroie', [V3(p) for p in chemin], [(-.35, -2.2), (.35, -2.2), (.35, 2.2), (-.35, 2.2)], 'mailles', haut=UX, ferme=True)
# agrafe de réparation sur le brin avant
p0, p1 = V3((XB, YB-(FR+.45)*math.cos(beta), FZ+(FR+.45)*math.sin(beta))), V3((XB, YB-5.95*math.cos(beta), H+5.95*math.sin(beta)))
pa = p0.lerp(p1, .2); dp = (p1-p0).normalized(); FA = base3(pa, UX, dp)
B('Agrafe', (0, 0, 0), (4.8, 1.3, 3.4), 'laiton_mat', .15, base3(pa, UX, dp))
for x in (-1.4, 1.4):
    for z in (-.9, .9): tete(FA@V3((x, -.66 if (FA.to_3x3()@UY).y > 0 else .66, z)), (0, -1, .2), .35, 'fer_noir')
# pédale : axe à l'arrière, deux longerons, semelle striée, bout poli par le pied
P = V3((58, 22, 12)); Q = V3((60.6, YB, 12)); P0 = V3((60.6, YB, FZ-CR)); LB = (P0-Q).length
cyl('Axe_pedale', (31, 22, 12), (71, 22, 12), 1.3, 'acier', 8)
for x in (32, 70):
    B('Chevalet', (x, 22, 6.6), (3, 5, 13), 'fonte'); B('Sabot', (x, 22, .8), (7, 10, 1.6), 'fonte', .35)
    for y in (18.6, 25.4): tete((x, y, 1.6), UZ, .8)
pe = pivot('pedale', (50, 22, 12), None, (1, 0, 0))
with pris(pe):
    for x in (39, 60.6):
        B('Longeron_p', (x, -3, 12), (2.4, 52, 2), 'fer_noir', .4)
        cyl('Douille', (x-2, 22, 12), (x+2, 22, 12), 2.2, 'fer_noir', 8)
    B('Semelle_p', (50, -24, 13.3), (28, 20, 1), 'plaque_sol', .3)
    for y in (-30, -25, -20): B('Strie', (50, y, 14), (25, .9, .5), 'tole')
    B('Usure_p', (47, -30, 14.05), (13, 7, .55), 'acier_poli', .2)
    B('Nez_p', (50, -34.4, 13), (28, 1.6, 2.6), 'acier_poli', .6)
    cyl('Traverse_p', (39, -10, 12), (60.6, -10, 12), 1, 'fer_noir', 6)
    cyl('Chape_p', (59, YB, 12), (62.6, YB, 12), 1.5, 'bronze', 8)
bi = pivot('bielle', P0)
with pris(bi):
    cyl('Bielle', P0, Q, 1.05, 'acier', 6)
    for c in (P0, Q):
        cyl('Tete_b', c+V3((-1.2, 0, 0)), c+V3((1.2, 0, 0)), 2.5, 'fer_noir', 10)
        cyl('Bague_b', c+V3((-1.45, 0, 0)), c+V3((1.45, 0, 0)), 1.55, 'bronze', 8)
        tete(c+V3((1.45, 0, 0)), (1, 0, 0), .7)
# copeaux et goutte d'huile tombés au sol
for k in range(3):
    x, y = 62+rnd.gauss(0, 9), -26+rnd.gauss(0, 6); r = rnd.uniform(.5, 1.6); t = rnd.random()*6
    if 34 < x < 66: x += 24 if x > 50 else -22
    plat('Copeaux_sol', [(x+r*math.cos(t+j*2.3), y+r*math.sin(t+j*2.3)) for j in range(3)], .05, 'laiton' if k % 2 else 'acier')

# ------------------------------------------------------------- lampe à bras : deux parallélogrammes, ressorts, abat-jour
S, E, T = V3((-12, 30, TOP+10)), V3((-27, 33, TOP+52)), V3((-49, 3, TOP+48))
B('Etau_lampe', (-12, 36.5, TOP+1.5), (7, 7.5, 3), 'fonte', .6); B('Machoire_l', (-12, 40, TOP-4), (6, 1.2, 9), 'fonte', .3)
cyl('Fut_lampe', (-12, 34, TOP), (-12, 30, TOP+10), 1.6, 'fonte', 8)
for a, b in ((S, E), (E, T)):
    u = (b-a).normalized(); v = u.orthogonal().normalized(); v = (UZ-u*u.z).normalized()
    for dv in (-1.7, 1.7): cyl('Bras_l', a+v*dv, b+v*dv, .75, 'laiton_mat', 6)
    if a is not S: continue
    ra, rb = a.lerp(b, .08)+v*3.4, a.lerp(b, .55)+v*1.7; RF = repere(ra, rb-ra); Lr = (rb-ra).length
    fil('Ressort', [RF@V3((1.1*math.cos(k*math.tau/4), 1.1*math.sin(k*math.tau/4), Lr*k/14)) for k in range(15)], .3, 'acier')
    cyl('Attache_r', a.lerp(b, .08), a.lerp(b, .08)+v*3.8, .5, 'fer_noir', 4)
for c in (S, E, T):
    n = V3((.8, -.6, 0)); cyl('Rotule', c-n*2.6, c+n*2.6, 2.5, 'fer_noir', 6)
    tete(c+n*2.6, n, .9, 'acier'); tete(c-n*2.6, -n, 1.3, 'laiton_mat')
D = V3((-.3, -.45, -.84)).normalized(); TA = T+D*3
lathe('Abat_jour', [(2.4, -1), (3, 0), (4.6, 3.5), (9.6, 9.5), (10.2, 10), (9.2, 10), (4, 4), (0, 3)], repere(TA, D), 'peinture_verte', 9)
lathe('Dedans', [(9.1, 9.9), (4, 4.3), (0, 3.4)], repere(TA, D), 'email_blanc', 7)
cyl('Culot_a', TA+D*3, TA+D*5, 1.1, 'laiton')
lathe('Ampoule', [(1, 0), (2.3, 2), (1.8, 4), (0, 4.8)], repere(TA+D*4.6, D), 'lampe', 8)
lampe(TA+D*8, 70., portee=6., d=D, angle=130., groupe='atelier')
fil('Cable', [T+V3((0, 1, 3)), T.lerp(E, .5)+V3((0, 2, -5)), E+V3((2, 2.5, -1)), V3((-4, 38.6, TOP+2)), V3((-4, 40, TOP-8))], .45, 'toile', 4)

# ------------------------------------------------------------- sur le plateau : main en réparation, outils, burette, bocal
plat('Chiffon', [(-37, -25), (-20, -29), (-3, -25), (-1, -9), (-14, -5), (-33, -8), (-40, -18)], TOP+.12, 'toile')
ZM = TOP+1.8
B('Paume_m', (-27, -17, ZM), (11, 10, 3.6), 'laiton_mat', 1.1)
for k, (dy, lon) in enumerate(((-3.6, 1.), (0, 1.1), (3.6, .95))):
    p = V3((-21, -17+dy, ZM))
    for j, L_ in enumerate((5.6, 4.4, 3.2)):
        if k and j > 0: break
        q = p+V3((L_*lon, dy*.14*j, -j*.25))
        cyl('Phalange', p+V3((.5, 0, 0)), q-V3((.5, 0, 0)), 1.25-j*.18, 'acier', 6)
        cyl('Axe_ph', p+V3((0, -1.6, 0)), p+V3((0, 1.6, 0)), .85, 'bronze', 6)
        p = q
# la phalange ôtée, à côté, son axe tiré
cyl('Phalange_otee', (-10, -10.5, TOP+.9), (-4.6, -12.5, TOP+.9), 1.1, 'tole_rouillee', 6)
cyl('Axe_tire', (-9, -14.5, TOP+.45), (-5.6, -15.2, TOP+.45), .5, 'bronze', 5)
tete((-3.6, -16, TOP+.1), UZ, .8, 'bronze'); tete((-6.4, -18.4, TOP+.1), UZ, .65, 'bronze')
for s in (1,):  # câble de tendon
    fil('Tendon', [(-32, -17+s*2, ZM), (-37, -17+s*3.5, TOP+1), (-39.5, -15+s*7, TOP+.5)], .45, 'cuivre', 4)
# pied à coulisse
MC = base3((-2, -27, TOP+.3), (1, .25, 0), UZ)
B('Regle', (0, 0, 0), (22, 2, .7), 'acier_poli', .1, MC)
for x in (-10, -5.4):
    B('Bec', (x, 3, 0), (1.3, 5, .7), 'acier_poli', .1, MC)
B('Curseur', (-4.6, 0, .25), (4, 2.8, 1), 'laiton', .2, MC)
# marteau à boule
cyl('Manche_m', (2, -14, TOP+1.), (19, -26, TOP+1.), 1.05, 'acier', 6); cyl('Poignee_m', (13, -21.8, TOP+1.), (20, -26.8, TOP+1.), 1.35, 'toile', 8)
lathe('Tete_marteau', [(0, -4.4), (1.5, -3.8), (1.9, -2.8), (1.1, -1.6), (1.8, -1), (1.8, 2.4), (2.1, 2.8), (2.1, 4), (0, 4.2)], repere((1.4, -13.6, TOP+1.7), (.58, .82, 0)), 'fer_noir', 6)
# burette
lathe('Burette', [(0, 0), (4.4, 0), (4.6, .8), (3.6, 6), (1.2, 8.6), (1.2, 10), (0, 10.2)], Matrix.Translation((17, 4, TOP)), 'cuivre', 8)
fil('Bec_bur', [(17, 4, TOP+9), (20, 1, TOP+13), (24.5, -2.5, TOP+14)], .45, 'laiton', 5)
fil('Anse_bur', [(14, 6, TOP+2), (11.5, 8, TOP+5), (15.6, 5.2, TOP+9)], .5, 'laiton', 4)
# bon de travail enfilé sur sa pique de fer
cyl('Pique', (90, 22, TOP), (90, 22, TOP+13), .35, 'acier', 4); lathe('Socle_pique', [(0, 0), (3.4, 0), (3, 1), (0, 1.4)], Matrix.Translation((90, 22, TOP)), 'fonte', 8)
for k, (z, a) in enumerate(((2, .2), (4.4, .5))):
    B('Bon', (0, 0, 0), (7.5, 10, .2), 'fer_blanc', 0, Matrix.Translation((90, 22, TOP+z))@Matrix.Rotation(a, 4, 'Z'))
for o in bpy.data.objects:
    if o.type == 'FONT': o.data.resolution_u = 1 if o.data.body == 'REBUT' else 2

# ------------------------------------------------------------- mouvement et jeu
def pose(t):
    a = math.tau*t
    tourner(vo, z=360*t)
    tourner(om, z=360*4*t); tourner(vm, z=-360*2*t)
    pin = V3((P0.x, YB+CR*math.sin(a), FZ-CR*math.cos(a)))
    q = lambda f: V3((Q.x, P.y+(Q.y-P.y)*math.cos(f)-(Q.z-P.z)*math.sin(f), P.z+(Q.y-P.y)*math.sin(f)+(Q.z-P.z)*math.cos(f)))
    lo, hi = -.35, .35
    for _ in range(40):
        m = (lo+hi)/2
        if ((pin-q(lo)).length-LB)*((pin-q(m)).length-LB) <= 0: hi = m
        else: lo = m
    f = (lo+hi)/2
    tourner(pe, z=math.degrees(f)); orienter(bi, P0, Q, pin, q(f))
cycle('travail', 1.25, pose)
cycle('repos', 4., lambda t: (tourner(vo, z=2.5*onde(t))))
for p, act in (((-68, -46, 110), 'limer'), ((58, -46, 106), 'tourner')):
    ancre('interaction', p, (0, -1, 0), action=act)
ancre('poste', (-66, -58, 0), (0, 1, 0), metier='ajusteur')
ancre('poste', (58, -58, 0), (0, 1, 0), metier='tourneur')
boite_col((0, 1, 46), (200, 76, 92))
exporter(dict(titre="Établi d'ajusteur", resume="Étau, tour d'horloger à pédale et tiroirs ouverts : on y refait les mains à crédit.", metier='ajusteur'), taille=(200, 80, 0), tolerer=('Texte', 'Copeaux_sol'))
