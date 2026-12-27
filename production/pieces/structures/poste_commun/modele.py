# Poste de recharge ordinaire. Fond au plan y = 0, rue vers -Y, emprise 180 x 80 x 270.
# Parti : trois corps de hauteurs différentes. A gauche une borne étroite coiffée d'un visage de cadrans et de volets en encorbellement,
# sous la potence de la lampe d'appel ; au centre une roue à godets de 12 caisses sous un cintre riveté ; à droite un mât où un train
# de laiton monte la lance par une crémaillère. Trois séries de fonte : borne verte, mât crème rapiécé, roue noire.
# Vapeur : Veine (sol, droite) -> vanne -> pointeau -> flexible -> épaule -> bielles -> lance -> purge au sol.
# Courant : porcelaines du toit -> coupe-circuits -> moteurs de roue et de mât.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
import random; rnd = random.Random(207)
demarrer('poste_commun', 'structure', tol=.2)
import meca as M_
_vis = M_.vis
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False): return _vis(p, n, r, mat, tete, rondelle)   # sans rondelle : budget
M_.vis = vis
_boite = boite
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''): return _boite(nom, centre, dims, mat, 0. if sorted(dims)[1] < 3.6 else biseau, Mx, sans)   # pas de chanfrein sur les petites pièces
FN, FO, LA, LM, VE, CR = 'fer_noir', 'fonte', 'laiton', 'laiton_mat', 'peinture_verte', 'peinture_creme'

def face(y, x=0., z=0.): return base3((x, y, z), UX, -UY)          # x local = X, y local = Z, normale vers la rue
def bx(nom, x, y, z, mat, b=.4): return boite(nom, ((x[0]+x[1])/2, (y[0]+y[1])/2, (z[0]+z[1])/2), (x[1]-x[0], y[1]-y[0], z[1]-z[0]), mat, b)
def rl(a, b, pas=8., r=.55, mat='bronze', n=-UY): return rivets_ligne(a, b, n, pas*2.2, r, mat)
def pl(nom, pts, ep, y, mat, trous=(), b=.3): return plaque(nom, [pts]+list(trous), ep, face(y), mat, b)   # tôle dans le plan de façade
def arc(cx, cz, r, a0, a1, n): return [(cx+r*math.cos(a), cz+r*math.sin(a)) for a in np.linspace(math.radians(a0), math.radians(a1), n)]

# ================================================================ 1. BORNE DE GAUCHE (fonte verte, la plus vieille série)
for x in (-88, -58):
    bx('Tirant_pied', (x-1.8, x+1.8), (-30, -26), (0, 20), FO); vis((x, -30.2, 14), -UY, 1.2)
bx('Socle_brique', (-89, -56), (-31, -1), (0, 13), 'brique', .6); bx('Socle_brique2', (-86, -60), (-33, -2), (0, 6), 'brique', .5)
bx('Seuil_g', (-58, -34), (-33, -29), (0, 4.4), FO, .5); bx('Seuil_d', (30, 57), (-30, -25), (0, 4.4), FO, .5)
bx('Appui_fonte', (-90, -55), (-33, 0), (12.6, 17), FO, .8)
bx('Borne', (-86, -59), (-27, -1), (16, 170), VE, 1.2)
for x in (-86, -59):
    bx('Corniere', (x-2.2, x+2.2), (-29, -24), (16, 168), FO, .5); rl((x, -29.1, 22), (x, -29.1, 164), 11, .7)
for z in (48, 96, 160): bx('Bandeau', (-89, -56), (-30, -.5), (z-2, z+2), FO, .6); rl((-83, -30.1, z), (-62, -30.1, z), 7, .5)
# porte d'entretien, flanc vu par la file
F = base3((-86.3, -14, 66), -UY, -UX)
plaque('Porte_flanc', [rectangle(20, 56, 2, 0, 0)], 1.4, F, VE, .3); rivets([F@V3((x, y, .7)) for x in (-6, 10) for y in (-25, 25)], [-UX]*4, .8, 'acier')
for z in (48, 82): bx('Penture', (-88.3, -86.4), (-25.5, -17), (z-1.3, z+1.3), FN, .3); barre('Gond', (-87.8, -26, z-3), (-87.8, -26, z+3), .9, 'acier')
# rapiéçage : tôle d'une autre série, de travers, sous la porte
F = base3((-72, -28.2, 33), V3((1, 0, -.04)), -UY)
plaque('Rapiece', [arrondir([(-11, -11), (12, -10), (11, 11), (-9, 10)], 1.5, 1, True)], 1., F, 'tole_rouillee', .2)
rivets([F@V3((x, y, .6)) for x, y in ((-9, -9), (0, -8.6), (9.6, -8.2), (9.4, 0), (8.8, 8.6), (-7.4, 7.8), (-8.4, -1))], [-UY]*7, .7, 'acier')
# guichet : caisse à livrets (tirette et tronc), plaque du givre, compteur scellé
F = face(-28.6, -72.5, 120)
pl('Guichet_cadre', arrondir(rectangle(25, 27, 0, -72.5, 121), 2, 1, True), 1.8, -28.2, LA, [rectangle(19, 9, 0, -72.5, 128)])
bx('Guichet_fond', (-83, -62), (-28.6, -26), (123, 133), 'trou', .1)
for x in (-79, -72.5, -66): barre('Barreau_guichet', (x, -29, 123.4), (x, -29, 132.6), .55, FN, n=6)
rivets([(x, -29.3, z) for x in (-83, -62) for z in (110, 133)], [-UY]*4, .7)
bx('Tirette', (-80, -65), (-38, -27), (112.4, 114.4), LM, .3); bx('Nez_tirette', (-81, -64), (-39.4, -37.6), (111.6, 116), LA, .4)
bx('Livret', (-77, -68), (-37, -31), (114.2, 116), 'cuivre', .15)
P = [(-75.6+i*1.5, -35.6+j*1.3, 116.03) for i in range(5) for j in range(3) if (i+j) % 4]
maillage('Trous', [(x+a, y+b, z) for x, y, z in P for a, b in ((-.3, -.3), (.3, -.3), (.3, .3), (-.3, .3))], np.arange(len(P)*4).reshape(-1, 4), 'trou')
bx('Fente_jetons', (-77, -68), (-29.2, -27.8), (118, 120), 'trou', .05); bx('Ourlet_fente', (-78, -67), (-29, -27), (120, 121.4), LA, .25)
bx('Soutien_tirette', (-74, -71), (-33, -27), (108, 112.6), FO, .4)
ancre('poignee', (-72.5, -39, 114), -UY)
M = pan((0, -27, 0))
affiche(M, -72.5, 56, 'cons_dalle_givre', 23, 'fonte', 3, y=-2.4)
compteur(M, -72.5, 82, .65, 'vapeur', graine=4)
plaque_id((-72.5, -29.3, 103), -UY, [('4-0207', 3.6), ('SERIE VIII', 1.7)], 18, 7.6)
# coupe-circuits sur le flanc, câbles 110 V par porcelaines
for i, z in enumerate((112, 124, 136)):
    bx('Coupe_circuit', (-89.6, -86), (-21, -9), (z-3.2, z+3.2), 'porcelaine', .8); barre('Lame', (-90, -20, z), (-90, -10, z), .7, 'cuivre', n=6)
tuyau('Cable', [(-89, -15, 139), (-89.4, -15, 150), (-89, -13, 160), (-86, -12, 166), (-84, -10, 171)], .8, 'bitume', n=5)
tuyau('Cable', [(-89, -15, 109), (-89.4, -14, 92), (-88, -8, 60), (-87.6, -6, 20), (-87.6, -5, 12)], .8, 'bitume', n=5)

# ================================================================ 2. LE VISAGE : cadrans et volets en encorbellement (aucun trait d'homme)
bx('Sablier', (-88, -55), (-35, -1), (168, 172), FO, .8)
for x in (-84, -62):
    pl_ = [(0, 0), (0, -16), (-3, -15), (-12, -3), (-12, 0)]
    plaque('Console', [[(-y, z) for y, z in ((0, 0), (0, 0))] and [(27, -170), (38, -170), (36, -166), (29, -153), (27, -153)]], 2.6, base3((x, 0, 0), -UY, UX), FO, .3)
    vis((x+1.4, -33, 166.5), UX, .8)
bx('Coffre_visage', (-89, -53), (-36, -2), (171, 228), VE, 1.6)
for x in (-89, -53): bx('Arete_visage', (x-1.4, x+1.4), (-38, -34), (171, 228), LM, .5)
for z in (172.5, 226.5): bx('Lisse_visage', (-90, -52), (-38, -34), (z-1.5, z+1.5), LM, .5); rl((-87, -38.1, z), (-55, -38.1, z), 6.4, .5, 'bronze')
# manomètre lisible à 10 m, décentré
pl('Platine_mano', arc(-72.5, 208, 14.6, 0, 360, 24)[:-1], 2., -37.4, LM)
cadran(face(-38.2, -72.5, 208), 13.4, 20, 16.5, 11.5, 30, animer=(.012, 3.1))
couronne_vis(face(-38.2, -72.5, 208), 14.2, 6, .6, 0, tete='fendue')
# deux petits cadrans d'âges différents
cadran(face(-36.6, -60, 218), 4.6, 10, 8, 6, 10, animer=(.04, 1.7)); cadran(face(-36.6, -59, 206), 3.4, 30, 26, 24, 8)
# banc de volets : sept lames de largeurs inégales, sur deux colonnes, dont une de remplacement
bx('Noir_volets', (-86, -56), (-36.6, -35.6), (175, 190), 'trou', .05)
VOL = []
for i in range(5):
    z = 176.8+i*3.2; p = pivot(f'volet_{i}', (-75, -37.4, z), None, UX); VOL.append(p)
    with pris(p): boite('Volet', (-75, -37.6, z), (20 if i % 2 else 21, 1.1, 2.7), LA if i != 3 else 'tole_rouillee', .25)
    barre('Axe_volet', (-86, -37.4, z), (-64, -37.4, z), .35, 'acier', n=6)
for i in range(3):
    x = -61.8+i*2.8; p = pivot(f'voletv_{i}', (x, -37.4, 182.5), None, UZ); VOL.append(p)
    with pris(p): boite('Volet_v', (x, -37.6, 182.5), (2.3, 1.1, 14.4), LM, .25)
    barre('Axe_voletv', (x, -37.4, 174), (x, -37.4, 191), .35, 'acier', n=6)
pl('Cadre_volets', rectangle(33, 19, 2, -71, 182.5), 1.6, -37.4, FO, [rectangle(30.4, 15.8, 0, -71, 182.5)])
for x, z in ((-86, 191), (-56, 191), (-86, 174), (-56, 174), (-63.6, 191)): vis((x, -38.3, z), -UY, .6, tete='fendue')
plaque_id((-64, -37.4, 196.4), -UY, [('DIX-HUIT DOS', 2.1)], 20, 5.4)
tour('Lentille_regard', arrondir([(0, -1), (3, -1), (3.4, .4), (2.6, 1.4), (0, 2.2)], .2), repere((-60.5, -36.4, 197.4+6), -UY), LA)
o = tour('Feu_regard', [(1.5, 2), (0, 2.6)], repere((-60.5, -36.4, 203.4), -UY), 'lampe'); o['intensite'] = .8
ancre('regard', (-72, -40, 205), -UY)
# toit de zinc, deux égouts inégaux, cheminée d'hydrogène grillagée
pl('Toit_visage', [(-90, 227.4), (-52, 227.4), (-56, 233), (-70, 239.6), (-90, 231)], 37, -19.5, 'zinc', (), .6)
rl((-86, -37.9, 229.6), (-56, -37.9, 229.6), 7.5, .5, 'acier')
F = repere((-80, -16, 232), UZ)
tour('Cheminee_gaz', arrondir([(5.4, 0), (5.4, 1.4), (3.8, 2.2), (3.8, 14), (4.8, 15), (4.8, 16.4), (3.4, 16.4), (3.4, 10)], .25), F, 'tole')
for a in np.arange(5)*1.2566: barre('Montant_chapeau', F@V3((3.9*math.cos(a), 3.9*math.sin(a), 15.6)), F@V3((3.9*math.cos(a), 3.9*math.sin(a), 21)), .3, FN, n=5)
tour('Chapeau', arrondir([(0, 20), (6.4, 20), (6.6, 20.8), (1.4, 24.4), (0, 24.6)], .25), F, LM)
vapeur((-80, -16, 252), (0, -.1, 1), .2, .12, .5, rythme=.2)
# potence et lampe d'appel : le sommet du poste
P_ = coudes([(-62, -12, 232), (-62, -12, 263), (-58, -20, 267.4), (-28, -34, 267.4)], 7)
tuyau('Potence_appel', P_, 1.7, FO, lisse=False)
tour('Pied_potence', arrondir([(1.7, 0), (4.6, 0), (4.6, 1.8), (2.6, 3.4), (1.8, 6)], .3), repere((-62, -12, 232.4), UZ), LM)
tuyau('Volute', [(-62-9*math.sin(t)*(1-t/10), -12-9*math.sin(t)*(1-t/10), 255-9*math.cos(t)*(1-t/10)) for t in np.linspace(0, 6.2, 14)], .7, FN, n=5)
lanterne((-28, -34, 267.4), chaine=4, puissance=110, portee=11., couleur=(1., .28, .12), groupe='signal')
tour('Cloche_appel', arrondir([(0, 5), (1.8, 4.8), (2.8, 3.4), (3.2, 1.2), (3.8, .2), (3.2, 0), (2.4, 1.2), (0, 4)], .15), repere((-46, -25.6, 258), UZ), 'bronze')
barre('Pied_cloche', (-46, -25.6, 262.8), (-46, -25.6, 267), .5, 'acier', n=5)
# miroir sur col de cygne : le postier s'y regarde par-dessus le client
Pm = lissage([(-54, -30, 222), (-48, -42, 232), (-38, -58, 230), (-30, -66, 218), (-30, -66, 206)], 18)
tuyau('Col_cygne', Pm, 1.2, LA, lisse=False, n=7)
tour('Bride_cygne', [(1.2, -.4), (3.4, -.4), (3.4, 1.2), (1.8, 2.2)], repere((-54.2, -30, 222), UX), LM)
F = base3((-30, -66, 196), V3((1, -.25, 0)), V3((.2, .95, .2)))
pl_ = arrondir(rectangle(20, 17), 4, 2, True)
plaque('Dos_miroir', [pl_], 1.6, F, LA, .4); plaque('Glace', [arrondir(rectangle(17, 14), 3, 2, True)], .4, F@Matrix.Translation((0, 0, 1)), 'acier_poli', .05)
tour('Bosse_miroir', arrondir([(4, -1.4), (3.4, -.2), (0, .2)], .2), F@Matrix.Rotation(math.pi, 4, 'Y'), LM)
tour('Rotule_miroir', [(1.8*math.sin(t), -1.8*math.cos(t)) for t in np.linspace(.05, math.pi-.05, 7)], repere((-30, -66, 205.6), UZ), 'acier_poli')

# ================================================================ 3. ROUE A GODETS : 12 caisses
CX, CZ, RW = -3., 91., 43.
# bâti arrière : fosse, chevalet en A, arbre
bx('Semelle_roue', (-56, 52), (-12, 0), (0, 5), FO, .6)
for s in (-1, 1):
    plaque('Chevalet', [arrondir([(s*46, 4), (s*36, 4), (s*4, 86), (s*4, 100), (s*11, 100)], 1.2, 1, True)], 3., face(-3, CX, 0), FO, .5)
    bx('Patin_chevalet', (CX+s*41-8, CX+s*41+8), (-10, 0), (4.5, 7.5), FO, .4); vis((CX+s*45, -6, 7.6), UZ, 1.3)
bx('Entrait_chevalet', (CX-31, CX+31), (-4.4, -1.6), (30, 34), FO, .4); rl((CX-26, -4.5, 32), (CX+26, -4.5, 32), 9, .55)
# fond : tôle calorifugée derrière la roue, deux teintes de réparation
pl('Fond_roue', [(-57, 5), (51, 5), (51, 118)]+arc(CX, 100, 54, 20, 160, 10)+[(-57, 118)], .8, -.6, 'tole', (), .1)
pl('Fond_refait', arrondir([(8, 18), (42, 16), (43, 52), (9, 51)], 2, 1, True), .8, -1.3, 'peinture_noire', (), .1)
for x, z in ((11, 21), (25, 19.4), (40, 19), (40, 49), (25, 48.6), (11, 48)): vis((x, -1.7, z), -UY, .7, tete='fendue')
ROUE = pivot('roue_caisses', (CX, -8, CZ), None, -UY); CRADLE = []
with pris(ROUE):
    roue('Couronne_roue', 2., 28, 2.4, face(-6, CX, CZ), 'bronze', bras=6, trou=2.6, moyeu=7., jante=21.)
    for k in range(12):
        a = k*math.pi/6+math.pi/12; u = V3((math.cos(a), 0, math.sin(a)))
        barre('Rayon', V3((CX, -6.5, CZ))+u*24, V3((CX, -6.5, CZ))+u*RW, 1.15, FO, n=6)
        barre('Rayon_av', V3((CX, -35.5, CZ))+u*4, V3((CX, -35.5, CZ))+u*RW, .7, 'acier', n=5) if k % 2 == 0 else None
    tour('Cerceau_av', [(RW-1.4, -.9), (RW+1.4, -.9), (RW+1.4, .9), (RW-1.4, .9), (RW-1.4, -.9)], face(-35.5, CX, CZ), LM, 36)
    tour('Cerceau_ar', [(RW-1.2, -.8), (RW+1.2, -.8), (RW+1.2, .8), (RW-1.2, .8), (RW-1.2, -.8)], face(-6.5, CX, CZ), FO, 36)
    barre('Arbre_roue', (CX, -1, CZ), (CX, -37.6, CZ), 2.2, 'acier_poli', n=10)
    tour('Moyeu_av', arrondir([(0, -2), (6, -2), (6, .4), (4, 2), (2.4, 3.4), (0, 3.8)], .3), face(-36, CX, CZ), LA); couronne_vis(face(-36, CX, CZ), 4.8, 6, .6, .5)
nums = ['0412', '1177', '2093', '3350', '0871', '4402', '1649', '5218', '2760', '0934', '6105', '3021']
for k in range(12):
    a = k*math.pi/6+math.pi/12; q = V3((CX+RW*math.cos(a), -8, CZ+RW*math.sin(a))); p = pivot(f'berceau_{k}', q, ROUE); CRADLE.append(p)
    with pris(p):
        x, z = q.x, q.z
        barre('Tourillon', (x, -5.6, z), (x, -36.6, z), .9, 'acier', n=6); tour('Ecrou_tourillon', [(1.9, 0), (1.7, 1.4), (0, 1.8)], face(-36.4, x, z), LA, 6)
        for y in (-33.6,):
            for s in (-1, 1): barre('Etrier', (x, y, z), (x+s*7.6, y, z-4.6), .55, FN, n=5)
        boite('Plateau', (x, -22, z-15.7), (19, 25, 1.4), FN, .3)
        for s in (-1, 1): boite('Joue', (x+s*8.6, -33.8, z-10), (1.4, 1.4, 11.6), FN, .3)
        m = FN if k in (4, 9) else ('tole' if k != 7 else VE)
        boite('Caisse', (x, -22, z-9.6), (17, 24, 11.4), m, .7)
        for s in (-1, 1): boite('Contact', (x+s*4.6, -34.4, z-6.8), (1.6, 1.6, 3), 'bronze', .2)
        boite('Porcelaine', (x, -34.1, z-6.8), (13, .9, 4), 'porcelaine', .2)
        boite('Email_serie', (x, -34.1, z-12.2), (11, .8, 3.4), 'email_blanc', .1); texte(nums[k], face(-34.53, x, z-12.2), 2.6, ep=0)
        tuyau('Poignee', [(x-4, -33.4, z-3.6), (x-4, -35.6, z-2.8), (x+4, -35.6, z-2.8), (x+4, -33.4, z-3.6)], .5, LA, lisse=False, n=5)
# pignon de la roue : moteur en bas à gauche
ang = math.radians(228); FP, php = engrener(face(-6, CX, CZ), 2., 28, 14, ang, 0.); cp = FP.translation.copy()
PR = pivot('pignon_roue', cp, None, -UY)
with pris(PR): roue('Pignon_roue', 2., 14, 3., FP@Matrix.Rotation(php, 4, 'Z'), 'acier', trou=1.2); barre('Arbre_pignon', cp+UY*4, cp-UY*3, 1.1, 'acier_poli', n=8)
tour('Moteur_roue', arrondir([(0, 0), (6.6, 0), (7.2, .6), (7.2, 2), (6, 2.6), (6, 4)], .3), face(-2, cp.x, cp.z), FO, 16)
bx('Selle_moteur', (cp.x-7, cp.x+7), (-7, 0), (cp.z-11, cp.z-6.4), FO, .5); bx('Jambe_moteur', (cp.x-2.5, cp.x+2.5), (-4, 0), (4, cp.z-10), FO, .4)
# cintre riveté au-dessus de la roue, auvent de zinc à gouttière, lampe de râtelier
R1 = 56.
P_ = [(x, z) for x, z in arc(CX, 100, R1+4, 24, 156, 20)]+[(x, z) for x, z in arc(CX, 100, R1-3, 156, 24, 20)]
for y in (-4, -37): pl('Cintre', P_, 2.2, y, FO, (), .4); rivets([(x, y-1.2, z) for x, z in arc(CX, 100, R1+.5, 29, 151, 15)], [-UY]*15, .7, 'bronze')
P_ = arc(CX, 100, R1+6, 30, 150, 15)
for i, ((x0, z0), (x1, z1)) in enumerate(zip(P_[:-1], P_[1:])):
    u = V3((x1-x0, 0, z1-z0)); Mx = base3(((x0+x1)/2, -20.5, (z0+z1)/2), u, u.cross(UY) if u.cross(UY).z > 0 else -u.cross(UY))
    boite('Feuille_zinc', (0, 0, 0), (u.length+1.4, 41, 1.), 'zinc' if i not in (4, 9) else ('tole_rouillee' if i == 9 else 'tole'), .2, Mx)
    if i % 2 == 0: boite('Joint_debout', (-u.length/2, 0, .9), (1., 41, 1.6), 'zinc', .2, Mx)
tuyau('Gouttiere', [(x, -41.6, z-1.6) for x, z in arc(CX, 100, R1+5.4, 30, 150, 13)], 1.3, 'cuivre', n=6)
for s in (-1, 1):
    x = CX+s*(R1+5.4)*math.cos(math.radians(30)); barre('Montant_cintre', (CX+s*(R1)*math.cos(math.radians(24)), -4, 100+R1*math.sin(math.radians(24))), (CX+s*(R1)*math.cos(math.radians(24)), -37, 100+R1*math.sin(math.radians(24))), 1.6, FO, n=8)
tuyau('Descente', [(CX+(R1+5.4)*math.cos(math.radians(30)), -41.6, 100+(R1+5.4)*math.sin(math.radians(30))-1.6), (CX+54.6, -41.6, 125), (CX+55.6, -42, 120), (CX+56, -43, 116)], 1.1, 'cuivre', n=6); vapeur((CX+56, -43, 115), (0, 0, -1), .2, .03, .3, 'goutte', .5)
F = repere((CX, -37, 153.4), -UZ)
tour('Douille', arrondir([(0, -2.6), (1.8, -2.6), (1.8, 2), (2.6, 2.4), (2.6, 3.6), (0, 3.6)], .2), F, LA)
tour('Abat_jour', arrondir([(2.6, 2.6), (4, 3), (8.6, 7.4), (9.2, 8.6), (8.4, 8.8), (7.6, 7.8), (3.4, 4)], .2), F, 'email_bleu')
o = tour('Ampoule', [(1.6, 3.6), (2.6, 6), (2, 7.8), (0, 8.6)], F, 'lampe'); o['intensite'] = 1.
lampe((CX, -37, 141), 55, portee=4.5, d=(0, -.25, -1), angle=150, groupe='atelier')

# ================================================================ 4. MAT DE LA LANCE (fonte crème, rapiécé)
bx('Socle_mat', (55, 90), (-30, -1), (0, 7), FO, .8); bx('Socle_mat2', (58, 88), (-28, -2), (6, 12), 'brique', .5)
for x in (60, 85):
    bx('Montant_mat', (x-2.6, x+2.6), (-24, -17), (11, 196), CR, .8); rl((x, -24.2, 18), (x, -24.2, 190), 12, .7, 'acier')
bx('Dos_mat', (59, 86), (-4, -2), (11, 188), 'tole', .2)
for z in (14, 52, 102, 150, 193): bx('Traverse_mat', (58, 87.4), (-23, -2), (z-2, z+2), FO, .5)
for a, b in (((87, -4, 20), (87, -20, 100)), ((87, -20, 20), (87, -4, 100))): barre('Croix', a, b, .9, FN, n=6)
pl('Plaque_reparee', arrondir([(58.6, 54), (86, 56), (85.4, 86), (59.4, 88)], 2, 1, True), 1.2, -24.6, 'peinture_rouge')
for x, z in ((61, 57), (72, 57.6), (83.4, 58), (83, 83), (72, 84), (61.6, 85.4)): vis((x, -25.2, z), -UY, .8)
affiche(pan((0, -25.2, 0)), 72, 62, 'coup_poste_plein', 24, 'fonte', 6)
# chapiteau, poulie et contrepoids de la lance
bx('Chapiteau', (56, 89), (-27, -1), (195, 200), LM, .9)
pl('Fronton_mat', [(57, 199.6), (88, 199.6), (82, 207), (72.5, 213), (63, 207)], 3., -23, CR, [cercle(72.5, 204, 3., 10)])
rivets([(x, -24.7, 202) for x in (60.5, 66, 79, 84.5)], [-UY]*4, .8)
PC = pivot('poulie_contrepoids', (72.5, -13, 204), None, -UY)
with pris(PC): tour('Poulie', [(6.4, -1.4), (7.4, -1.8), (6, 0), (7.4, 1.8), (6.4, 1.4), (2, 1.4), (2, -1.4)], face(-13, 72.5, 204), 'bronze', 20); [barre('Bras_poulie', (72.5, -13, 204), (72.5+6*math.cos(a), -13, 204+6*math.sin(a)), .8, 'bronze', n=5) for a in (0, 2.09, 4.19)]
barre('Axe_poulie', (72.5, -22, 204), (72.5, -9, 204), 1.1, 'acier', n=8); bx('Palier_poulie', (69, 76), (-10, -2), (199, 207), FO, .6)
barre('Cable', (66, -13, 204), (66, -13, 176), .45, 'acier', n=5)
CP = pivot('contrepoids', (66, -13, 168))
with pris(CP): tour('Contrepoids', arrondir([(0, -10), (4.4, -10), (4.6, -9), (4.6, 8), (3, 10), (1, 10), (0, 11)], .4), repere((66, -13, 166), UZ), FO, 14); [tour('Cerclage', [(4.7, z-.8), (5, z-.8), (5, z+.8), (4.7, z+.8)], repere((66, -13, 166), UZ), LM, 14) for z in (-6, 4)]
tuyau('Cable_cp', [(79, -13, 204), (80, -15, 190), (80, -24, 176), (81.6, -31, 160)], .45, 'acier', n=5)

# ----- le grand train : moteur -> 44 -> arbre -> 36 -> arbre -> 14 -> crémaillère du chariot
m = .8; XR = 81.; zp = 150.
ay, by, cy = -28., -32.5, -37.
C2 = face(cy, XR-m*7, zp)                                             # pignon de crémaillère (14), mené par la roue de 36 sur le même arbre
C2w = face(by, XR-m*7, zp)
Fb1, pb1 = engrener(C2w, m, 36, 14, math.radians(214), 0.); cb = Fb1.translation
Fb1a = face(ay, cb.x, cb.z)
Fa, pa = engrener(Fb1a, m, 44, 14, math.radians(74), 0.); ca = Fa.translation
G = []
def arbre(nom, p, y0, y1, r=1.4):
    barre(nom, (p.x, y0, p.z), (p.x, y1, p.z), r, 'acier_poli', n=8); tour('Chapeau', arrondir([(0, 0), (r*1.9, 0), (r*1.7, 1.2), (0, 1.7)], .2), face(y1+.2, p.x, p.z), LA, 10)
def piv(nom, p):
    e = pivot(nom, p, None, -UY); G.append(e); return e
with pris(piv('train_sortie', C2w.translation)):
    roue('Grande_roue_36', m, 36, 2.4, C2w, LA, bras=5, trou=1.6, moyeu=4.), None
    roue('Pignon_cremaillere', m, 14, 3., C2, 'acier', trou=1.2); ENGRENAGES.pop(); arbre('Arbre_sortie', C2w.translation, -22, -39.4)      # ce pignon engrène la crémaillère, que le registre ne lit pas
with pris(piv('train_renvoi', cb)):
    roue('Pignon_renvoi', m, 14, 2.8, Fb1@Matrix.Rotation(pb1, 4, 'Z'), 'acier', trou=1.2); roue('Grande_roue_44', m, 44, 2.4, Fb1a, LA, bras=6, trou=1.8, moyeu=4.6); arbre('Arbre_renvoi', cb, -22, -35.4)
with pris(piv('train_moteur', ca)):
    roue('Pignon_moteur', m, 14, 3., Fa@Matrix.Rotation(pa, 4, 'Z'), 'acier', trou=1.2); arbre('Arbre_moteur', ca, -20, -30.6)
# platines porte-arbres et moteur
bx('Platine_train', (57.6, 87.4), (-25.6, -23.4), (110, 164), FO, .6)
for p in (C2w.translation, cb, ca): tour('Palier', arrondir([(4, 0), (4, 2.4), (2.8, 3.2), (0, 3.2)], .3), face(-24.4, p.x, p.z), 'bronze', 12); couronne_vis(face(-24.4, p.x, p.z), 3.2, 4, .5, 2.6)
tour('Moteur_mat', arrondir([(0, 0), (8, 0), (8.6, .8), (8.6, 12), (7.6, 13), (0, 13)], .4), face(-6, ca.x, ca.z), FN, 16)
for y in (-9, -13, -17): tour('Bobine', [(8.6, -.8), (9.2, 0), (8.6, .8)], face(y, ca.x, ca.z), 'cuivre', 16)
vis((57.8, -25.8, 114), -UY, 1.); vis((86.8, -25.8, 160), -UY, 1.)
# lampe de cage du train : on lit les dents de nuit
F = repere((57.6, -34, 173), V3((.25, -.3, -1)))
tour('Douille_train', [(0, -.4), (1.6, -.4), (1.6, 2.4), (2.4, 3), (0, 3)], F, LA, 8)
o = tour('Ampoule_train', [(1.5, 2.8), (2.6, 5), (2, 7), (0, 7.8)], F, 'lampe', 8); o['intensite'] = .8
lampe((59, -37, 162), 22, (1., .66, .32), 3.)
barre('Potence_lampe', (60, -22, 176), (57.6, -34, 173), .7, FN, n=6)

# ----- chariot porte-lance : coulisseaux, crémaillère, épaule
S0 = V3((72., -46., 118.))
CH = pivot('chariot', S0)
z0 = zp-(math.pi*m*(4+.5)+1.55*m)-math.pi*m*(-14)            # origine : une dent de crémaillère dans le creux du pignon au repos
z0 = zp-(math.pi*m*(10-14+.5)+1.55*m)
with pris(CH):
    cremaillere('Cremaillere', m, 28, 3.2, 3., base3((XR, cy, z0), UZ, -UY), 'acier')
    bx('Dos_cremaillere', (XR+2.6, XR+5.4), (cy-1.8, cy+2), (z0-35, z0+35), FO, .4); rl((XR+4, cy-2, z0-30), (XR+4, cy-2, z0+30), 10, .6, 'acier')
    bx('Platine_chariot', (58, 88), (-44, -40), (S0.z-14, S0.z-4), CR, .7)
    for x in (60, 85):
        for z in (S0.z-11, S0.z+12): tour('Galet', arrondir([(0, -2.2), (3.2, -2.2), (3.2, 2.2), (0, 2.2)], .3), repere((x, -26.4, z), UX), 'bronze', 12)
        bx('Flasque_galet', (x-1.2, x+1.2), (-41, -25), (S0.z-13, S0.z-8), FO, .3)
    bx('Bras_coulisseau', (XR+1, XR+6), (-41, -37), (S0.z-14, S0.z+14), FO, .4)
    bx('Chape_epaule', (S0.x-6, S0.x+6), (-45, -40), (S0.z-5, S0.z+5), FO, .7)
    bx('Patte_cremaillere', (XR+1, XR+5.4), (cy-1.5, cy+1.5), (S0.z-8, S0.z-3), FO, .3)
    for x in (61, 84): vis((x, -44.2, S0.z-9), -UY, 1.)

# ----- bras-lance à genouillère 44 + 44, dans le plan de façade (y = -49)
L1 = L2 = 44.; YA = -49.
S = V3((S0.x, YA, S0.z))
def pose2(S_, W, pli=(-.3, 0, 1)):          # genou plié vers 'pli'
    return cinematique2(S_, W, L1, L2, pli)
W = V3((76, YA, 176.))
K = pose2(S, W)
def segment(a, b, r0, r1, mat, n_mat=LA):
    u = (b-a).normalized(); w = u.cross(UY).normalized()
    for s in (-1, 1): barre('Flanc_bielle', a+w*s*r0*.62+UY*-1.6, b+w*s*r1*.62+UY*-1.6, 1.25, mat, n=8)
    for t in (.28, .55, .8): boite('Entretoise', (0, 0, 0), (r0*2.1, 2.2, 2.4), FO, .4, base3(a.lerp(b, t)+UY*-1.6, w, u))
def joint(p, r, ep=6.):
    tour('Noix', arrondir([(0, -ep/2), (r*.8, -ep/2), (r, -ep*.3), (r, ep*.3), (r*.8, ep/2), (0, ep/2)], .3), face(p.y, p.x, p.z), LM, 14)
    tour('Ecrou', [(r*.45, 0), (r*.4, 1.4), (0, 1.8)], face(p.y-ep/2+.1, p.x, p.z), 'acier', 6); couronne_vis(face(p.y-ep/2, p.x, p.z), r*.7, 3, .5, 0)
EP = pivot('epaule', S, CH, -UY)
with pris(EP):
    barre('Axe_epaule', (S.x, -41, S.z), (S.x, YA-2.6, S.z), 2.4, 'acier', n=10); joint(S, 6.2); segment(S, K, 5.4, 4.6, LM)
    tuyau('Vapeur_bras', [S+V3((0, -4.8, 3)), S.lerp(K, .15)+V3((0, -4.8, 0)), S.lerp(K, .85)+V3((0, -4.8, 0)), K+V3((0, -4.8, -2))], 1.25, 'cuivre', lisse=False, n=7)
CO = pivot('coude_lance', K, EP, -UY)
with pris(CO):
    joint(K, 5.4, 7.); segment(K, W, 4.6, 3.8, LM)
    tuyau('Vapeur_bras2', [K+V3((0, -4.8, 2)), K.lerp(W, .15)+V3((0, -4.8, 0)), K.lerp(W, .85)+V3((0, -4.8, 0)), W+V3((0, -4.8, -1.6))], 1.2, 'cuivre', lisse=False, n=7)
    tour('Presse_etoupe', arrondir([(0, -2.4), (3, -2.4), (3, 2.4), (0, 2.4)], .3), face(K.y-4.6, K.x, K.z), 'bronze', 12)
    barre('Levier_rouge', K+V3((0, -3.6, -3)), K+V3((-7, -5.6, -8)), .7, 'acier', n=6); tour('Pommeau', arrondir([(0, 0), (1.7, .2), (2, 2), (1.1, 3.4), (0, 3.6)], .3), repere(K+V3((-6.6, -5.4, -7.6)), V3((-.8, -.1, -.6))), 'peinture_rouge', 10)
PG = pivot('poignet', W, CO, -UY)
with pris(PG):
    joint(W, 4.2, 5.6)
    F = repere(W, -UY)
    tour('Corps_lance', arrondir([(0, 1.6), (2.6, 1.6), (3, 2.2), (3, 6), (4.2, 6.6), (4.2, 8.4), (2.4, 9), (2.4, 11), (0, 11)], .25), F, LA, 14)
    for i in range(3):
        a = i*2.094+.6; tuyau('Ressort', [F@V3((2.6*math.cos(a)+.8*math.cos(t), 2.6*math.sin(a)+.8*math.sin(t), 8+t*.15)) for t in np.linspace(0, 19, 13)], .22, 'acier', n=3)
    tour('Cone_lance', arrondir([(1.6, 11), (1.6, 15), (2.6, 15.6), (1.8, 19.4), (.9, 20), (.5, 18.6), (0, 18.6)], .15), F, LA, 14)
    tour('Joint_cuivre', [(1.75, 18.4), (2.3, 18.8), (1.85, 19.4)], F, 'cuivre', 14)
    cadran(face(YA-4.6, W.x, W.z-8.6), 3.8, 20, 16.5, 4, 10, animer=(.02, 5)); barre('Prise_cadran', (W.x, YA-2, W.z-2), (W.x, YA-4.9, W.z-4.8), 1., LA, n=8)
    tour('Gobelet', arrondir([(0, 0), (2.6, 0), (3, 6), (2.6, 6), (2.3, 1), (0, 1)], .2), repere((W.x-7, YA-4, W.z-13), UZ), 'cuivre', 12)
    conduite([(W.x-2, YA-3.6, W.z-1), (W.x-7, YA-4, W.z-2), (W.x-7, YA-4, W.z-7)], .7, 'cuivre', coude=2.)
    barre('Patte_gobelet', (W.x-7, YA-4, W.z-12), (W.x-1, YA-2, W.z-3), .5, 'acier', n=5)
BG = pivot('bague_lance', W, PG, -UY)
with pris(BG):
    tour('Bague', arrondir([(1.5, 14), (4.6, 14), (5, 14.6), (5, 16), (4.2, 16.4), (4.2, 18), (3.6, 18.4), (1.5, 17.6)], .2), repere(W, -UY), 'acier', 16)
    for a in (0, math.pi): boite('Poignee_bague', repere(W, -UY)@V3((5.6*math.cos(a), 5.6*math.sin(a), 15.6)), (2.6, 1.8, 1.8), LA, .3)
    ancre('prise', W+V3((0, -20, 0)), -UY, UZ, sorte_prise='lance')
# flexible d'épaule : part du tambour du mât et suit le chariot
tour('Tambour_flexible', arrondir([(0, -4), (7, -4), (7, -2.6), (4.6, -2), (4.6, 2), (7, 2.6), (7, 4), (0, 4)], .3), face(-28, 72, 94), 'bronze', 16)
for i in range(3): tour('Spire', [(6.2, -1), (6.9, 0), (6.2, 1), (5.4, 0), (6.2, -1)], face(-30+i*1.8, 72, 94), 'bitume', 14)
tuyau('Flexible_epaule', [(65.6, -31, 93), (63, -38, 92), (63.6, -46, 100), (68, -50.6, 108), (72, -54, 116), (S.x, YA-4.8, S.z+3)], 1.5, 'mailles', n=7)
for p in ((65.6, -31, 93), (S.x, YA-4.6, S.z+3)): tour('Raccord_flex', [(2.3, -1.6), (2.3, 1.6), (0, 1.6)], face(p[1], p[0], p[2]), LA, 8)

# ----- vapeur au pied : Veine du trottoir, vanne, pointeau, clapet
P_ = [(88, -30, 2), (88, -30, 34), (82, -30, 40), (66, -30, 40), (66, -30, 76), (72, -28, 88)]
conduite(P_, 2.6, 'laine_laitier', coude=6)
for p, d in (((88, -30, 7), UZ), ((66, -30, 60), UZ)): bride(p, d, 2.6, FO, 6)
robinet((77, -30, 40), UX, -UY, 2.4); volant((77, -40, 40), -UY, 6.4, 'peinture_rouge', 5)
barre('Tige_volant', (77, -32, 40), (77, -41, 40), .9, 'acier', n=8)
boite('Pointeau', (66, -30, 74), (8.4, 8, 10), 'bronze', 1.); volant((66, -37, 74), -UY, 3.8, LA, 4); barre('Tige_pointeau', (66, -33, 74), (66, -37.6, 74), .6, 'acier', n=6)
conduite([(88, -30, 16), (82, -34, 16), (82, -36, 8), (82, -40, 6)], 1., 'cuivre', coude=2.4)
tour('Pot_purge', arrondir([(0, 0), (4.6, 0), (5, 1), (4, 6), (4.4, 6.4), (3.6, 7), (0, 7)], .3), repere((82, -40, 0), UZ), FO, 12)
vapeur((82, -44, 5), (0, -1, .3), .5, .1, 1.1, rythme=.16); vapeur((66, -37, 78), (0, -.6, 1), .15, .05, .5, rythme=.3)
vapeur(tuple(W+V3((0, -20, 0))), (0, -1, 0), .12, .03, .5, rythme=.1)

# ================================================================ 5. BRAS CHANGEUR (deux bielles depuis la borne) et fourche
A0 = V3((-58, -41, 112.)); l1, l2 = 30., 30.
H = V3((-48, -41, 80.)); E = cinematique2(A0, H, l1, l2, (-1, 0, .3))
bx('Ferrure_changeur', (-62, -54), (-37, -27), (104, 121), FO, .8); barre('Axe_changeur', (A0.x, -30, A0.z), (A0.x, -43.6, A0.z), 2.2, 'acier', n=10)
for x, z in ((-60.4, 107), (-60.4, 118)): vis((x, -37.2, z), -UY, .9)
BA = pivot('changeur_bras', A0, None, -UY)
with pris(BA):
    joint(A0, 4.6, 5.); u = (E-A0).normalized()
    for dy in (-1.4, 1.4): boite('Bielle_ch', (0, 0, 0), ((E-A0).length, 1.2, 4.2), LM, .5, base3((A0+E)/2+UY*dy, u, UY.cross(u)))
    for t in (.33, .66): barre('Entretoise_ch', A0.lerp(E, t)+UY*-2.4, A0.lerp(E, t)+UY*2.4, .8, 'acier', n=6)
BB = pivot('changeur_coude', E, BA, -UY)
with pris(BB):
    joint(E, 3.8, 6.); u = (H-E).normalized()
    barre('Tube_ch', E+u*2, H-u*2, 1.7, LA, n=10); barre('Tringle_ch', E+UX*-2.4+UY*-1, H+UX*-2.4+UY*-1, .5, 'acier', n=5)
    for t in (.3, .7): tour('Bague_ch', [(1.5, -.8), (2.4, -.6), (2.4, .6), (1.5, .8)], repere(E.lerp(H, t), u), 'bronze', 12)
HC = pivot('changeur_main', H, BB, -UY)
with pris(HC):
    joint(H, 2.8, 4.4); bx('Traverse_fourche', (H.x-8.6, H.x+8.6), (-43, -39.6), (H.z-6, H.z-2.8), FN, .4)
    for s in (-1, 1):
        bx('Dent_fourche', (H.x+s*7-1, H.x+s*7+1), (-43, -35), (H.z-7.4, H.z-5.6), 'acier_poli', .3)
        bx('Crochet_fourche', (H.x+s*7-1, H.x+s*7+1), (-36.4, -35), (H.z-6, H.z-3.6), 'acier_poli', .2)
    bx('Col_fourche', (H.x-1.6, H.x+1.6), (-43, -39.6), (H.z-3, H.z-1), FN, .3)
    ancre('main', (H.x, -44, H.z-6), -UY, UZ, cote='gauche')

# ================================================================ 6. DALLE, SABOTS, ANNEAU DE CENDRE
DA = pivot('dalle', (-3, -38, 3.4), None, UX); YD = (-77, -39)
for x in (-36.4, 30.4): bx('Cadre_sol', (x-1.6, x+1.6), (-79, -30), (0, 4.4), FO, .4)
bx('Cadre_sol', (-38, 32), (-79.4, -76.8), (0, 4.4), FO, .4); bx('Axe_dalle', (-38, 32), (-39.6, -35), (0, 4.8), FO, .5)
bx('Gorge', (-35, 29), (-77, -39.6), (0, .8), 'trou', .05)
for x in (-33, -12, 9, 27): vis((x, -37, 4.8), UZ, 1.)
with pris(DA):
    bx('Dalle', (-35, 29), (-76.6, -39.2), (2.4, 4.), 'plaque_sol', .4)
    for s in (-1, 1):
        x = -3+s*14
        for o in (-5.6, 5.6): bx('Rainure_V', (x+o-1.4, x+o+1.4), (-72, -46), (3.8, 5.6), 'bronze', .5)
        bx('Fond_sabot', (x-4.2, x+4.2), (-72, -46), (3.9, 4.25), 'acier_poli', .1); bx('Butee_talon', (x-7, x+7), (-46.4, -43.6), (3.8, 8.4), 'bronze', .7)
    for y in (-75, -41.6): rl((-31, y, 4.1), (25, y, 4.1), 9, .7, 'acier', UZ)
for x in (-40.6, 33.8): tour('Charniere', [(2.4, -2), (2.4, 2), (0, 2)], repere((x, -37.4, 3.4), UX), LA, 8)
# tringle de la dalle vers la came du changeur
barre('Levier_dalle', (-36, -37, 3), (-54, -34, 3), .9, FN, n=6); barre('Tringle_dalle', (-55, -34, 3), (-57.4, -31, 100), .8, 'acier_poli', n=6)
for z in (30, 70): bx('Guide_tringle', (-59, -54.6), (-33, -28), (z-1.4, z+1.4), 'bronze', .4)
depot(-56, -36, -78, -44, .4, 2.6, 'cendre', 3); depot(30, 52, -74, -34, .4, 3.4, 'cendre', 9); depot(-34, 28, -80, -73, .4, 1.6, 'cendre', 5)
graisseur((-60, -27, 100), -UY, 1.)
# pied de fosse : trappe du tampon et conduite calorifugée qui traverse vers la borne, sa vanne et sa bride
pl('Trappe_tampon', arrondir([(-48, 11), (-6, 11), (-6, 27), (-48, 27)], 2.5, 1, True), 1.4, -2.2, 'plaque_sol', (), .2)
for x, z in ((-45, 14), (-27, 14), (-9, 14), (-9, 24), (-27, 24), (-45, 24)): vis((x, -3, z), -UY, .9)
barre('Poignee_trappe', (-33, -4.4, 19), (-21, -4.4, 19), .7, LA, n=6)
for x in (-33, -21): barre('Pied_poignee', (x, -2.4, 19), (x, -4.4, 19), .6, LA, n=6)
conduite([(66, -30, 46), (58, -30, 46), (58, -12, 34), (-52, -12, 34), (-60, -20, 34)], 2.2, 'laine_laitier', coude=5)
bride((6, -12, 34), UX, 2.2, FO, 6)
for x in (-44, 22): bx('Collier_conduite', (x-1.4, x+1.4), (-13, -2), (32, 36.5), FN, .2)
# pied de roue : bac à sels sous les caisses, égouttoir
bx('Bac_sels', (-30, 24), (-35, -6), (4.6, 9), 'zinc', .4); bx('Fond_bac', (-28, 22), (-33, -8), (8.2, 9.3), 'cendre', .2)
rl((-27, -35.2, 7), (21, -35.2, 7), 12, .6, 'acier')

# ================================================================ 7. ANCRES, COLLISIONS, CYCLES
ancre('interaction', (0, -56, 4.4), -UY, action='recharge'); ancre('prise_vapeur', (19, -49, 130), -UY); ancre('prise_courant', (-3, -36, 62), -UY)
for i in range(4): ancre('file', (-122-78*i, -58-6*(i % 2), 0), (1, .1, 0), rang=i)
ancre('interaction', (-72, -56, 0), UY, action='parler'); ancre('assise', (72, -34, 14), -UY); ancre('accroche', (-88, -20, 176), -UX, objet='lanterne')
boite_col((-71.5, -18, 85), (36, 36, 170)); boite_col((-71, -19, 200), (37, 38, 60)); boite_col((CX, -19, 68), (104, 38, 136)); boite_col((72.5, -23, 98), (35, 46, 196)); boite_col((-3, -58, 2), (70, 42, 4))

def suite(s, K_):
    for (a, va), (b, vb) in zip(K_, K_[1:]):
        if s <= b: t = max(0., min(1., (s-a)/(b-a))); return va+(vb-va)*t*t*(3-2*t)
    return K_[-1][1]
ang_w = lambda a, b: math.degrees(math.atan2((b-a).z, (b-a).x))
def bras(dz, Wt, lacet=0.):
    """dz : montée du chariot ; Wt : poignet voulu (monde). Genou à l'extérieur."""
    placer(CH, dz=dz); Sn = S+UZ*dz; Kn = pose2(Sn, Wt)
    a1 = ang_w(Sn, Kn)-ang_w(S, K); a2 = ang_w(Kn, Wt)-ang_w(K, W)-a1
    tourner(EP, z=a1); tourner(CO, z=a2); tourner(PG, z=-(a1+a2)+lacet)
    # train : la roue de sortie roule sur la crémaillère
    th = math.degrees(dz/(m*7)); tourner(G[0], z=th); tourner(G[1], z=-th*36/14); tourner(G[2], z=th*36/14*44/14)
    tourner(PC, z=math.degrees(dz/6.8)); placer(CP, dz=-dz)
def changeur(Ht):
    En = cinematique2(A0, Ht, l1, l2, (-1, 0, .3)); a1 = ang_w(A0, En)-ang_w(A0, E); a2 = ang_w(En, Ht)-ang_w(E, H)-a1
    tourner(BA, z=a1); tourner(BB, z=a2); tourner(HC, z=-(a1+a2))
def roue_(deg):
    tourner(ROUE, z=deg); tourner(PR, z=-deg*28/14)
    for p in CRADLE: tourner(p, y=deg)
def volets(f):
    for i, p in enumerate(VOL):
        if i < 5: tourner(p, x=f(i))
        else: tourner(p, z=f(i))
def repos(t):
    bras(.8*math.sin(2*math.pi*t), W+V3((.6*math.sin(2*math.pi*t), 0, .5*math.sin(4*math.pi*t))), 0.)
    changeur(H+V3((.8*math.sin(2*math.pi*t+1), 0, 1.2*math.sin(2*math.pi*t)))); roue_(2.5*math.sin(2*math.pi*t)); volets(lambda i: 16+10*math.sin(2*math.pi*t*2+i*.8)); tourner(DA)
def travail(t):
    s = t*12
    roue_(suite(s, [(0, 0), (1.6, 0), (2.8, 30), (8.8, 30), (10.4, 0), (12, 0)]))
    k = suite(s, [(0, 0), (2.9, 0), (3.6, 1), (4.8, 1), (5.6, 0), (6.4, 0), (7.1, 1), (8, 1), (8.8, 0), (12, 0)])
    changeur(H.lerp(V3((-13, -41, 92)), k)+V3((0, 0, 6*math.sin(math.pi*k))))
    e = suite(s, [(0, 0), (1., 0), (3.2, 1), (9.8, 1), (11.6, 0), (12, 0)])
    dz = 16*e; Wt = W.lerp(V3((-3+20, YA, 130.)), e)
    bras(dz, Wt+V3((0, 0, 6*math.sin(math.pi*e))), 0.)
    tourner(BG, z=60*suite(s, [(0, 0), (3.4, 0), (3.8, 1), (9.2, 1), (9.6, 0), (12, 0)]))
    volets(lambda i: suite(s, [(0, 16), (1, 68), (3.6, 30+20*(i % 2)), (9, 30), (10, 68), (12, 16)])+6*math.sin(s*9+i)*(1 if 4 < s < 9 else 0))
    tourner(DA, x=-.5*suite(s, [(0, 0), (.4, 1), (11.4, 1), (11.9, 0), (12, 0)]))
def parle(t):
    bras(0., W, 0.); changeur(H+V3((0, 0, 3*math.sin(2*math.pi*t)))); roue_(0.)
    volets(lambda i: 34+34*math.sin(2*math.pi*(3*t-.11*i))*math.sin(math.pi*t)); tourner(DA)
cycle('repos', 6, repos); cycle('travail', 12, travail); cycle('parle', 4, parle)
exporter(dict(titre='Poste de recharge', resume='Un postier de quartier : roue de douze caisses, lance montée au train de laiton, visage de cadrans et de volets.', espece='postier', metier='recharge', fiche='docs/energie/poste-de-recharge/le-postier-vivant.md', budget=60000), genre='structure', taille=(180, 80, 270), tolerer=('Graduation', 'Texte', 'Trous'))   # marques imprimées à fleur de leur support
