"""Borne de remontage VIL-ARCHI-MOB-03. Un voisin tourne la manivelle derrière, la clé carrée de 9 remonte devant un barillet qui ne marche plus.
Énergie : le bras du voisin, 15 N au bout de 200 mm. Transformation : roue de 48 sur pignon de 12, module 2, entraxe 60 (K-M01, K-M02) : 10 tours font 40.
Mouvement : la clé tourne à droite quand on tourne à gauche ; rochet de 12 et cliquet contre le retour, étoile de 10 crans qui compte.
Chaleur perdue : le frottement des paliers de bronze (rendement 0,96), graisseurs. Entretien : capot à deux vis carrées, godet d'huile, carreau recollé.
Repère : -Y est la face de la clé et du capot vitré ; +Y la face du voisin (manivelle, compteur, consigne)."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('borne_remontage', 'objet')

def tete(p, n, r, mat='acier', a=0., fente=False, k=4):            # tête de vis basse : quelques facettes, fente à part
    Mx = repere(p, n, a)
    V = [Mx@V3((q*math.cos(2*math.pi*i/k), q*math.sin(2*math.pi*i/k), h)) for q, h in ((r*1.15, -r*.35), (r*.9, r*.65)) for i in range(k)]
    maillage('Vis', V, [(i, (i+1) % k, (i+1) % k+k, i+k) for i in range(k)]+[tuple(range(k, 2*k))], mat, lisse=25.)
    if fente: maillage('Fente_vis', [Mx@V3((x*r*.8, y*r*.16, r*(.4 if i == 0 else .665))) for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)))], [(0, 1, 2, 3)], 'trou')
def roue_(nom, m, z, ep, Mx, mat, trou, bras=0):                   # développante à quatre points par dent, inscrite au contrôle des engrenages
    rp = m*z/2; rr = rp-1.16*m; ra = rp+m; p = []
    for i in range(z):
        c = 2*math.pi*i/z; g = math.pi/z
        p += [(rr, c-g*.62), (rp, c-g*.49), (ra, c-g*.22), (ra, c+g*.22), (rp, c+g*.49), (rr, c+g*.62)] if z < 24 else [(rr, c-g*.66), (ra, c-g*.24), (ra, c+g*.24), (rr, c+g*.66)]
    L = [[(r*math.cos(a), r*math.sin(a)) for r, a in p], trou_(0, 0, trou, 8)]
    ro, ri = rr-1.8*m, max(trou*2.2, rp*.24)
    for i in range(bras):
        a0 = 2*math.pi*i/bras; a1 = a0+2*math.pi/bras; w = .07*rp+.25*m
        L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 5)]+[(ri*math.cos(a), ri*math.sin(a)) for a in (a1-w/ri, a0+w/ri)])
    o = plaque(nom, L, ep, Mx, mat, 0); ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0, M=Mx.copy())); return o
def barre_(nom, a, b, r, mat, n=6): return barre(nom, a, b, r, mat, 0, n=n)
def use(o, suie=None, huile=None):
    if suie is not None: o['suie'] = suie
    if huile is not None: o['huile'] = huile
    return o
def face(x, z, y): return base3(V3((x, y, z)), UX, -UY)      # tôle vue de la rue : X droite, Y haut, Z vers -Y
def dos(x, z, y): return base3(V3((x, y, z)), -UX, UY)       # tôle vue du dos
def rond(x, y, r, n): return [(x+r*math.cos(2*math.pi*i/n), y+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def trou_(x, y, r, n): return rond(x, y, r, n)[::-1]

# ====================== 1. DALLE scellée et platine du fût
use(plaque('Dalle', [[(-21, -20), (20, -21), (22, -6), (21, 21), (-3, 22), (-21, 20)]], 3.0, repere((0, 0, 1.5), UZ), 'pierre', .5), .4)
use(tour('Embase', [(0, 2.8), (15.7, 2.8), (16.0, 3.2), (16.0, 4.7), (15.6, 5.1), (13.4, 5.6), (13.0, 8.6), (11.6, 10.0)], repere((0, 0, 0), UZ), 'fonte', n=12), .45)
for k, a in enumerate((45, 135, 225, 315)):
    tete((14.6*math.cos(math.radians(a)), 14.6*math.sin(math.radians(a)), 5.1), UZ, .95, 'laiton_mat' if k == 2 else 'acier', .5*k, k == 2)
# le voisin se tient derrière : deux traces de roulettes polies dans la pierre
for x, l in ((-8.5, 6.0), (7.0, 4.6)):
    plaque('Trace', [[(x-1.1, 15.6), (x+1.1, 15.4), (x+.9, 15.6+l), (x-.9, 15.4+l)]], .12, repere((0, 0, 3.02), UZ), 'beton', 0)

# ====================== 2. FÛT de fonte, galbé, gorge et collet
use(tour('Fut', [(11.4, 9.6), (10.6, 14), (9.9, 52), (11.0, 53.6), (11.3, 54.2), (11.3, 56.2), (11.0, 56.6), (9.4, 57.4), (9.4, 62.0)], repere((0, 0, 0), UZ), 'fonte', n=18), .4)
# fente de la fonte, bridée par une agrafe boulonnée (réparation)
def peau(th, z, s=.0):
    r = float(np.interp(z, [9.6, 14, 52], [11.4, 10.6, 9.9]))*math.cos(math.radians(10))+.18+s; a = math.radians(th); return V3((r*math.cos(a), r*math.sin(a), z))
F = [(322, 13), (326, 18.5), (320, 22), (325, 27), (321, 31)]
tuyau('Fente', [peau(t, z, -.02) for t, z in F], .16, 'trou', lisse=False, n=3, bouts=False)
for z in (18.0, 26.0):
    tuyau('Agrafe', [peau(t, z+(t-322)*.03, s) for t, s in ((302, -.3), (306, .35), (322, .5), (338, .35), (342, -.3))], .65, 'tole_rouillee', lisse=False, n=4)
    for t in (307, 337): tete(peau(t, z+(t-322)*.03, .7), V3((math.cos(math.radians(t)), math.sin(math.radians(t)), 0)), .6, 'acier', t*.1)

# ====================== 3. TÊTE : tambour peint, chambre des roues, capot vitré
ZT = 75.0; RT = 15.5; YF, YB = -10.0, 9.0
T = repere((0, 0, ZT), UY)
use(tour('Virole', [(RT-.2, YF-.2), (RT+.5, YF+.3), (RT+.5, YF+1.6), (RT, YF+2.0), (RT, YB-2.0), (RT+.5, YB-1.6), (RT+.5, YB-.3), (RT-.2, YB+.2)], T, 'peinture_rouge', n=18), .35)
use(plaque('Fond_tete', [rond(0, 0, RT, 18)], 1.0, dos(0, ZT, YB-.4), 'peinture_rouge', 0), .3)
use(plaque('Platine', [rond(0, 0, RT-.1, 20)], .8, face(0, ZT, -3.6), 'peinture_creme', 0), .4, .3)
HX, HZ, HR = .9, 70.0, 9.6                                   # le hublot
use(plaque('Facade', [rond(0, 0, RT, 18), trou_(HX, HZ-ZT, HR, 18)], 1.0, face(0, ZT, YF+.2), 'peinture_rouge', 0), .3)
tour('Lunette', [(HR-.5, 0), (HR+1.7, 0), (HR+1.5, 1.0), (HR+.6, 1.5), (HR-.5, .5)], face(HX, HZ, YF-.2), 'laiton', n=22)
# capot à deux vis carrées (une dépareillée) et charnière
tete((HX-HR-1.1, YF-1.2, HZ+.6), -UY, 1.05, 'acier', .2); tete((HX+HR+1.1, YF-1.2, HZ-.3), -UY, .85, 'laiton_mat', .5, True, 8)
barre_('Charniere', (HX-4, YF-.9, HZ+HR+1.1), (HX+4, YF-.9, HZ+HR+1.1), .6, 'acier')
# le verre : un coin cassé recollé d'une pièce de fer-blanc rivetée
plaque('Vitre', [rond(0, 0, HR-.3, 16), trou_(-HX, 65.0-HZ, 1.7, 8)], .18, face(HX, HZ, YF-.05), 'verre', 0)
a0, a1 = math.radians(18), math.radians(62)
pc = [((HR-.2)*math.cos(a), (HR-.2)*math.sin(a)) for a in np.linspace(a0, a1, 5)]+[(4.6, 5.6), (6.3, 3.6)]
use(plaque('Piece_fer_blanc', [pc], .16, face(HX, HZ, YF-.22), 'fer_blanc', .03), .3)
for x, y in ((7.3, 3.4), (5.6, 5.5), (4.6, 7.2)):
    tete((HX+x, YF-.3, HZ+y), -UY, .3, 'cuivre')
tuyau('Felure', [V3((HX+x, YF-.17, HZ+y)) for x, y in ((6.3, 3.6), (3.6, 2.3), (3.0, -.3), (.9, -2.0))], .07, 'fer_blanc', lisse=False, n=3, bouts=False)

# une rustine de tôle sur la façade, là où la peinture a sauté sous les coups de caisses : trois rivets, le quatrième est tombé
use(plaque('Rustine', [[(-12.6, -4.0), (-9.3, -5.6), (-8.4, 1.2), (-12.2, 3.0)]], .35, face(0, ZT, YF-.35), 'tole_rouillee', 0), .4)
for x, z in ((-11.8, -3.3), (-9.3, .5), (-11.6, 2.0)): tete((x, YF-.6, ZT+z), -UY, .4, 'acier', x, k=3)

# ====================== 4. LES ROUES : 48 sur 12, module 2, entraxe 60 mm
AZ = 65.0; YR = -6.2; ang = math.radians(70)
A = face(0, AZ, YR); W = V3((6*math.cos(ang), 0, 6*math.sin(ang)))+V3((0, 0, AZ))
pc_ = pivot('cle', (0, YR, AZ), None, (0, -1, 0)); pm = pivot('manivelle', (W.x, YR, W.z), None, (0, -1, 0))
# la roue d'abord, le pignon calé sur elle
B = face(W.x, W.z, YR); Bp, phase = engrener(B, .2, 48, 12, ang+math.pi)
with pris(pm):
    roue_('Roue_48', .2, 48, 1.1, B, 'bronze', .6, 5)
    tour('Moyeu_roue', [(.6, -.9), (1.35, -.9), (1.35, 1.1), (.6, 1.5)], B, 'acier', n=8)
    boite('Clavette', (0, 0, 0), (.45, 1.0, .5), 'acier_poli', .05, Mx=B@Matrix.Translation((0, 1.25, 1.2)))
    barre_('Arbre_manivelle', (W.x, -8.4, W.z), (W.x, 17.4, W.z), .62, 'acier_poli', 8)
with pris(pc_):
    roue_('Pignon_12', .2, 12, 1.7, Bp@Matrix.Rotation(phase, 4, 'Z'), 'acier_poli', .3)
    barre_('Arbre_cle', (0, -19.0, AZ), (0, -3.0, AZ), .75, 'acier', 8)
    tour('Collet', [(.7, 0), (1.05, 0), (1.05, 1.0), (.7, 1.4)], face(0, AZ, -14.6), 'acier', n=8)
    # la clé : douille carrée de 9 mm, gueule évasée à force de présenter de travers
    K = face(0, AZ, -20.4)
    carre = lambda a: [(-a, -a), (a, -a), (a, a), (-a, a)]
    plaque('Douille', [carre(.85), carre(.46)[::-1]], 3.2, K, 'acier', .18)
    plaque('Gueule', [[(-1.05, -1.1), (1.1, -1.0), (1.0, 1.15), (-1.15, 1.0)], [(-.55, -.53), (-.6, .65), (.63, .57), (.52, -.6)]], .5, face(0, AZ, -22.15), 'acier_poli', .2)
    plaque('Fond_douille', [carre(.6)], .1, face(0, AZ, -19.6), 'trou', 0)
# paliers : pont de fer devant le verre, bagues de bronze, trois colonnettes
tour('Palier_cle', [(.74, 0), (1.02, 0), (1.02, 1.2), (.74, 1.5)], face(0, AZ, -10.0), 'bronze', n=8)
boite('Pont', (HX, -10.9, AZ-3.6), (2*HR-1.2, .8, 1.3), 'fer_noir', 0)
boite('Jambe_palier', (0, -10.7, AZ-2.1), (.8, .7, 2.6), 'fer_noir', 0)
for x in (-7.7, 9.3): tete((x, -11.25, AZ-3.6), -UY, .55, 'acier', x)
tour('Graisseur', [(0, 0), (.3, 0), (.3, 1.3), (.6, 1.5), (.5, 2.1), (0, 2.3)], repere((.4, -10.8, AZ+.8), (.3, -.4, 1)), 'laiton', n=6)

# ====================== 5. APPUI : fourche qui retient la caisse contre le couple, polie aux deux bouts
for s in (-1, 1):
    tuyau('Fourche', [V3((s*5.5, -9.4, 59.6)), V3((s*5.5, -16.4, 59.6)), V3((s*5.45, -17.4, 60.4)), V3((s*5.0, -17.6, 63.6))], .7, 'fer_noir', lisse=False, n=5)
    tour('Patin', [(.6, 0), (1.05, .15), (1.0, 1.25), (0, 1.6)], repere((s*5.0, -17.6, 63.2), (-s*.12, 0, 1)), 'acier_poli', n=6)
    tour('Bride', [(1.5, 0), (1.45, .5), (.65, .6)], face(s*5.5, 59.6, -9.6), 'fonte', n=6)

# ====================== 6. DOS : rochet, cliquet, compteur, manivelle
ZW = W.z; XW = W.x
tour('Palier_mani', [(.64, 0), (2.6, 0), (2.5, .9), (1.6, 1.3), (.64, 1.3)], dos(XW, ZW, YB), 'bronze', n=10)
for a in (.6, 2.7, 4.8): tete((XW+2.0*math.cos(a), YB+1.05, ZW+2.0*math.sin(a)), UY, .33, 'acier', a)
# la peinture usée jusqu'au fer autour du moyeu, là où les mains se posent en lâchant
use(plaque('Usure', [rond(0, 0, 4.4, 10), trou_(0, 0, 2.5, 8)], .08, dos(XW, ZW, YB+.14), 'fonte', 0), .1)
def rochet(n, r0, r1): return [( r*math.cos(a), r*math.sin(a)) for i in range(n) for a, r in ((2*math.pi*i/n, r1), (2*math.pi*(i+.92)/n, r0))]
with pris(pm):
    plaque('Rochet_12', [rochet(12, 2.9, 3.9), trou_(0, 0, .6, 8)], .9, dos(XW, ZW, YB+2.1), 'acier', 0)
    tour('Came_compte', [(.6, 0), (1.5, 0), (1.5, .7), (.6, .7)], dos(XW, ZW, YB+2.6), 'acier', n=8)
# cliquet : bec sous les dents, ressort
px, pz = XW+5.6, ZW-1.8                                        # sous la manivelle, où l'œil le voit travailler
barre_('Axe_cliquet', (px, YB-.2, pz), (px, YB+2.9, pz), .55, 'acier_poli', 6)
pq = pivot('cliquet', (px, YB+2.1, pz), None, (0, 1, 0))
with pris(pq):
    plaque('Cliquet', [[(XW+3.9-px, ZW-1.55-pz), (-.3, -1.0), (.8, -.85), (.9, .7), (XW+4.5-px, ZW-.8-pz), (XW+3.45-px, ZW-.55-pz)]], .8, base3(V3((px, YB+2.1, pz)), UX, UY), 'acier', .12)
    tete((px, YB+2.45, pz), UY, .55, 'laiton_mat', .7, True, 8)
rs_ = [V3((px+.6, YB+2.1, pz-.7)).lerp(V3((px+1.6, YB+1.0, pz-4.2)), i/18)+V3((math.cos(i*1.5)*.5, math.sin(i*1.5)*.5, 0)) for i in range(19)]
tuyau('Ressort', rs_, .13, 'acier', lisse=False, n=3, bouts=False)
barre_('Piton_ressort', (px+1.6, YB-.2, pz-4.2), (px+1.6, YB+1.4, pz-4.2), .3, 'acier', 4)
# étoile de dix crans : le doigt du rochet l'avance d'une dent par tour
CX, CZ = XW-6.3, ZW+4.6
barre_('Axe_compte', (CX, YB-.2, CZ), (CX, YB+3.0, CZ), .45, 'acier_poli', 6)
pe = pivot('compteur', (CX, YB+2.6, CZ), None, (0, 1, 0))
with pris(pe):
    et = [(r*math.cos(a), r*math.sin(a)) for i in range(10) for a, r in ((2*math.pi*i/10, 4.0), (2*math.pi*(i+.3)/10, 4.0), (2*math.pi*(i+.65)/10, 2.9))]
    plaque('Etoile_10', [et, trou_(0, 0, .4, 8)], .55, base3(V3((CX, YB+2.6, CZ)), UX, UY), 'laiton_mat', 0)
    for i in range(10):
        a = 2*math.pi*(i+.15)/10; tete((CX+3.2*math.cos(a), YB+2.85, CZ+3.2*math.sin(a)), UY, .26, 'acier', k=3)
    tete((CX, YB+2.85, CZ), UY, .6, 'acier', .4)
with pris(pm):
    barre_('Doigt', (XW, YB+2.9, ZW), (XW-3.3*math.cos(math.radians(36)), YB+2.9, ZW+3.3*math.sin(math.radians(36))), .3, 'acier', 4)
# repère fixe du compte et butée
plaque('Repere', [[(-.5, 0), (.5, 0), (0, -1.6)]], .4, base3(V3((CX, YB+2.6, CZ+5.3)), UX, UY), 'email_blanc', .05)
boite('Patte_repere', (CX, YB+1.3, CZ+5.6), (.9, 2.9, .6), 'fer_noir', .1)
# manivelle : bras de 200 mm, contrepoids, poignée folle lustrée
AM = math.radians(34); HXm, HZm = XW+20*math.cos(AM), ZW+20*math.sin(AM); YM = 16.6
with pris(pm):
    Mm = base3(V3((XW, YM, ZW)), V3((math.cos(AM), 0, math.sin(AM))), UY)
    plaque('Bras_manivelle', [capsule(20, 2.3, 1.6), trou_(6.6, 0, .75, 8), trou_(10.4, 0, .65, 8), trou_(13.8, 0, .55, 8)], 1.3, Mm, 'fer_noir', 0)
    tour('Ecrou', [(1.5, 0), (1.4, .9), (0, 1.0)], repere((XW, YM+.6, ZW), UY), 'acier', n=6)
    barre_('Tenon', (HXm, YM, HZm), (HXm, YM+10.6, HZm), .55, 'acier', 6)
    tour('Poignee', [(.5, 0), (1.55, .15), (1.3, 1.4), (1.05, 4.4), (1.25, 6.6), (1.7, 8.2), (1.45, 8.8), (.5, 9.0)], repere((HXm, YM+1.0, HZm), UY), 'acier_poli', n=8)
    tour('Arret', [(0, 0), (.95, 0), (.8, .7), (0, .8)], repere((HXm, YM+10.0, HZm), UY), 'laiton_mat', n=8)

# ====================== 7. CHAPEAU, godet d'huile et lampe
use(tour('Chapeau', [(2.4, 0), (2.2, .8), (0, 1.0)], repere((0, -.5, ZT+RT+1.1), UZ), 'bronze', n=8), .2)
auvent_ = [(math.cos(a)*(RT+1.3), math.sin(a)*(RT+1.3)) for a in np.linspace(math.radians(38), math.radians(142), 9)]+[(math.cos(a)*(RT+.3), math.sin(a)*(RT+.3)) for a in np.linspace(math.radians(142), math.radians(38), 9)]
use(plaque('Larmier', [auvent_], 23.0, face(0, ZT, -1.0), 'laiton_mat', 0), .35)
for x in (-7.5, 7.5):
    for y in (-11.0, 8.5): tete((x, y, ZT+math.sqrt((RT+1.3)**2-x*x)-.1), V3((x, 0, RT)).normalized(), .55, 'acier', y, True)
barre_('Godet_col', (-6.0, 4, ZT+15.0), (-6.4, 4, ZT+18.4), .45, 'laiton', 5)
tour('Godet', [(0, 0), (1.5, .1), (1.7, 2.2), (1.9, 2.4), (1.0, 3.2), (0, 3.3)], repere((-6.4, 4, ZT+18.0), UZ), 'laiton', n=8)
# col de cygne et abat-jour au-dessus du hublot : on lit les roues dans la brume
col = [V3((3.5, 1.0, ZT+16.0)),  V3((3.4, -1.0, ZT+29)), V3((2.2, -9, ZT+31.5)), V3((HX, -15.0, ZT+25.8))]
tuyau('Col_cygne', col, .85, 'fer_noir', n=4, bouts=False)
tour('Rosace', [(2.0, 0), (1.8, .7), (.8, 1.0)], repere((3.5, 1.0, ZT+16.4), UZ), 'fonte', n=6)
ab = repere((HX, -15.0, ZT+26.4), (0, .34, -1))
tour('Abat_jour', [(.6, -.4), (1.6, 0), (2.4, 1.4), (6.0, 3.4), (6.2, 4.0), (5.6, 3.9), (2.0, 2.0), (.6, 1.2)], ab, 'peinture_verte', n=10)
tour('Email', [(.6, 1.25), (2.0, 2.05), (5.55, 3.93)], ab, 'email_blanc', n=10)
bx = ab@V3((0, 0, 1.0)); bd = ab.to_3x3()@V3((0, 0, 1))
tour('Culot', [(.8, -.6), (.95, .6), (.6, 1.0)], repere(bx, bd), 'laiton', n=6)
tour('Ampoule', [(.6, .8), (1.5, 1.8), (1.4, 2.8), (0, 3.4)], repere(bx, bd), 'lampe', n=8)
lampe(tuple(bx+bd*2.2), 40.0, portee=5.0)
# câble 110 V sorti de la dalle, remontant dans la tête par le dos
cab = [V3((-9, 17, 2.8)), V3((-10.5, 14, 12)), V3((-9.6, 8, 30)), V3((-9.0, 7.4, 50)), V3((-10, 7.8, 62))]
tuyau('Cable', cab, .7, 'fer_noir', n=3, bouts=False)
for a, b in (cab[1:3],): barre_('Collier', a.lerp(b, .46), a.lerp(b, .54), .95, 'laiton_mat', 5)
for z, x, y in ((30, -9.6, 8), (50, -9.0, 7.4)):
    barre_('Patte_cable', (x, y, z), (x*.72, y*.6, z), .4, 'fer_noir', 4)

# ====================== 8. CE QU'ON LIT, ET LES GESTES
# devant : la cote du barillet ; derrière : la consigne
def plaque_vissee(y, z, w, h, sens, mat):
    Mx = face(0, z, y) if sens < 0 else dos(0, z, y)
    boite('Support_plaque', (0, y-sens*1.2, z), (w*.55, 2.4, h*.7), 'fonte', 0)
    use(plaque('Plaque_fond', [rectangle(w+1.2, h+1.2)], .6, Mx, mat, 0), .25)
    for i in (-1, 1):
        for j in (-1, 1): tete((i*(w/2), y+sens*.3, z+j*(h/2)), (0, sens, 0), .4, 'acier', i+j)
plaque_vissee(-11.6, 43.0, 17.5, 9.0, -1, 'fonte'); panneau('cote_barillet', (0, -11.95, 43.0), (0, -1, 0), 17.5)
plaque_vissee(11.8, 40.0, 24.0, 16.0, 1, 'fonte'); panneau('cons_barillet_rue', (0, 12.15, 40.0), (0, 1, 0), 24.0)
# encoches d'un voisin : une barre par remontage, groupées par cinq, la dernière dizaine inachevée
def sur_fut(x, z):                                            # sur la facette du fût à dix-huit pans
    r = float(np.interp(z, [14, 52], [10.6, 9.9])); y = -r
    for i in range(9, 18):
        a, b = math.radians(20*i), math.radians(20*i+20); x0, x1 = r*math.cos(a), r*math.cos(b)
        if x0 <= x <= x1: y = r*math.sin(a)+(r*math.sin(b)-r*math.sin(a))*(x-x0)/(x1-x0); break
    return V3((x, y, z))
def trait(a, b, w=.3):
    a, b = V3((a[0], a[1], a[2])), V3((b[0], b[1], b[2])); d = (b-a).normalized(); v = V3((-d.z, 0, d.x))*w/2
    maillage('Encoche', [a-v+V3((0, .22, 0)), b-v+V3((0, -.04, 0)), b+v+V3((0, -.04, 0)), a+v+V3((0, -.04, 0))], [(0, 1, 2, 3)], 'acier_poli')
for g, n in enumerate((5, 5, 3)):
    for i in range(min(n, 4)):
        x = -5.4+g*4.1+i*.75; trait(sur_fut(x, 30.6+(i % 2)*.2), sur_fut(x+.15, 33.4))
    if n == 5:
        x = -5.4+g*4.1; trait(sur_fut(x-.4, 31.0)+V3((0, -.05, 0)), sur_fut(x+1.1, 32.0)+V3((0, -.05, 0))); trait(sur_fut(x+1.1, 32.0)+V3((0, -.05, 0)), sur_fut(x+2.7, 33.0)+V3((0, -.05, 0)))
# coulure d'huile sous le palier de la clé
use(plaque('Coulure', [[(-.5, 0), (-.25, -3.2), (.05, -3.8), (.3, -3.0), (.5, 0)]], .1, face(.3, 61.4, -10.45), 'encre', 0), 0, 1.0)
plaque_id((0, -13.17, 7.3), (0, -1, .13), [('B.R. 26', 1.3)], 7, 2.4)

# ====================== 9. JEU
ancre('interaction', (HXm, YM+6, HZm), (0, 1, 0), action='remonter')
ancre('poignee', (HXm, YM+5.5, HZm), (0, 1, 0), parent=pm)
ancre('poste', (8, 52, 0), (0, -1, 0), metier='remonteur')
ancre('file', (0, -55, 0), (0, 1, 0), rang=0)
boite_col((0, 0, 46), (28, 22, 92))

def travail(t):
    tourner(pm, z=-360*t); tourner(pc_, z=1440*t)                         # 1 tour de manivelle, 4 tours de clé
    u = (t*12) % 1.0; tourner(pq, z=-9*(u/.8 if u < .8 else (1-u)/.2))     # le bec monte sur la dent puis retombe
    k = min(max((t-.02)/.14, 0), 1); tourner(pe, z=0 if t > .999 else 36*k*k*(3-2*k))
def repos(t):
    j = 1.6*onde(t)*onde(t, 3)                                            # le jeu du rochet, pris par le vent
    tourner(pm, z=j); tourner(pc_, z=-4*j)
cycle('repos', 4.0, repos); cycle('travail', 3.0, travail)
exporter(dict(titre='Borne de remontage', resume='Un voisin donne dix tours, la clé en donne quarante : trente heures de plus pour qui ne marche pas.', fiche='docs/ville/architecture/mobilier-urbain.md'))
