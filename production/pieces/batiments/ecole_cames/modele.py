"""L'école de cames, rue des Rivets (façade au sud, -Y ; la chaussée de la Gueuse à droite, +X). 19,2 x 19,4 x 18 m.
L'ombre chinoise est une graveuse à l'échelle du bâtiment : une came maîtresse de laiton sur le pignon de la halle,
un long bras à galet qui la palpe depuis la tour et reporte sa course, au quart, sur une came d'élève.
Corps : A l'aile des maîtres (retrait, étage en encorbellement, sheds), H la halle des gestes à pignon (bancs, graveuse,
mur des maîtresses, visitable), T la tour de sonnerie (machine à volant au pied, cadran, cylindre à picots, marteau, cloche),
E les salles sur la chaussée, B la chaufferie à haute cheminée, R la halle en berceau des rabots, la cour derrière.
Vapeur : chaufferie -> faisceau sur la chaussée -> machine à volant -> colonne d'échappement.
Effort : volant -> arbre vertical -> arbre couché -> pignon de 16 -> roue de 96 -> came maîtresse -> bras. Eau : gouttières -> descentes."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi
demarrer('ecole_cames', 'batiment')
_mur = mur
def mur(*a, **k): return _mur(*a, **{'pas': 320., 'detail': 0, **k})
I = Matrix()
rng = np.random.default_rng(417)

def vitrer(M, b, k, petits=(3, 4), allumee=.6, usure=.12, **kw):
    fenetre(M, b, petits, graine=k, allumee=allumee, usure=usure, detail=0, **kw)

def goutte_contour(R0, h, n=40, a0=math.pi/2, plan='xz'):
    """profil de came : r = R0 + h (1+cos)/2 ; le galet qui le suit décrit un sinus"""
    return [((R0+h*(1+math.cos(a-a0))/2)*math.cos(a), (R0+h*(1+math.cos(a-a0))/2)*math.sin(a)) for a in np.arange(n)*math.tau/n]

def came_plate(L, c, R0, h, ep, mat, a0=math.pi/2, n=36, jante=None, T=None, prof=None):
    """came découpée dans le plan XZ, centre c, épaisseur ep selon Y ; jante : liseré rapporté"""
    P = [(prof(a)*math.cos(a), prof(a)*math.sin(a)) for a in np.arange(n)*math.tau/n] if prof else goutte_contour(R0, h, n, a0); x, y, z = c
    V = [(x+u, y-ep/2, z+w) for u, w in P]+[(x+u, y+ep/2, z+w) for u, w in P]
    L.add(mat, V, [(i, (i+1) % n, n+(i+1) % n, n+i)[::-1] for i in range(n)]+[tuple(range(n)), tuple(range(2*n-1, n-1, -1))], T=T)
    if jante:
        for i in range(n):
            (u, w), (u2, w2) = P[i], P[(i+1) % n]
            L.barreau((x+u*.985, y-ep/2-1, z+w*.985), (x+u2*.985, y-ep/2-1, z+w2*.985), 5, 3, jante, UY)

def came_geste(L, c, R, k, ep, mat, n=18):
    """came d'un geste : nez, coeur, escargot, deux bosses, trois bosses ou excentrique, toutes différentes"""
    f = (lambda t: .5+.5*max(0., math.cos(t))**3, lambda t: .48+.52*abs(math.sin(t/2)), lambda t: .42+.58*((t % math.tau)/math.tau),
         lambda t: .52+.48*math.cos(t)**2, lambda t: .74+.26*math.cos(3*t), lambda t: .66+.34*math.cos(t))[k % 6]
    a0 = k*1.9
    came_plate(L, c, 0, 0, ep, mat, n=n, prof=lambda a: R*f(a-a0))
    x, y, z = c
    L.cyl((x, y-ep/2-2.4, z), (x, y-ep/2, z), R*.22, 'fer_noir', 7)

# =========================================================== sol : trottoir, caniveau, sol de la halle
S = Lot('Trottoir'); S.boite(-960, 960, -55, 1940, -8, .2, 'pave', '-z', col=True)
for x in np.arange(-940, 940, 120): S.boite(x, x+112, -55, -30, .1, 1.2, 'pierre', '-z')
S.fin()
sol_carreau(-376, 396, 36, 1064, .6, 'carreau_ciment', 'pierre', graine=4, usure=.12)

# =========================================================== H. LA HALLE DES GESTES
HX, HE, HF = 10., 860., 300.
MH = pan((HX, 0, 0))
bG = baie(-300, 104, 176, 566, 'cintre', verre='verre'); bD = baie(296, 104, 188, 566, 'cintre', verre='verre')
bP = baie_porte(0, 'P4', 'droit'); bC = baie(0, 410, 196, 320, 'cintre', verre='verre')
mur(MH, 880, HE, [bG, bD, bP, bC], 'brique', 36, 'brique_vernissee', detail=1, relief=5, pas=240.)
for k, b in enumerate((bG, bD)): fenetre(MH, b, (4, 9), graine=11+k, allumee=0, usure=.07, fond=False, forts=3, ouvrant=False, rideau=False, detail=0)
fenetre(MH, bC, (4, 6), graine=13, allumee=0, usure=.05, fond=False, forts=3, rideau=False, detail=0)
porte(MH, bP, 'battante', 'peinture_bleue', graine=7, detail=2, allumee=.8, fond=False)
soubassement(MH, 880, 92, 10, 'pierre', [bP], detail=2)
bandeau(MH, 880, 376, 'pierre', 'larmier', [bG, bD, bP, bC])
bandeau(MH, 880, 742, 'pierre', 'larmier', [])
bandeau(MH, 880, 826, 'brique', 'dents', [])
for x, l in ((-418, 40), (-168, 46), (164, 46), (418, 40)):
    pilastre(MH, x, 92, 736, l, 16, 'brique', 'pierre', table=False)
# frise du nom : tôle émaillée, lettres de laiton
F = Lot('Frise', MH); F.boite(-330, 330, -9, 1, 764, 818, 'email_bleu', '+y'); F.boite(-336, 336, -11, 1, 760, 764, 'laiton_mat', '+y'); F.boite(-336, 336, -11, 1, 818, 822, 'laiton_mat', '+y')
F.rivets([(x, -8.4, z) for x in (-316, 316) for z in (776, 806)], -UY, 3.4, 'laiton', True); F.fin()
texte('ÉCOLE DE CAMES', MH@base3((0, -10.2, 790), UX, -UY), 46, 'laiton', .9)
halle(pan((HX, 0, 0)), 0, 880, 1100, HE, HF, 'pignon', murs='', vitre=True, debord=46, lanterneau=True, allumee=.6, graine=5)
# murs de côté et fond
for M in (pan((-412, 550, 0), (-1, 0, 0)), pan((432, 550, 0), (1, 0, 0))):
    mur(M, 1100, HE, [], 'brique', 36, 'brique_vernissee', pas=380., chants='h')
MB = pan((HX, 1100, 0), (0, 1, 0))
bb = [baie(x, 560, 110, 200, 'cintre') for x in (-260, 0, 260)]
mur(MB, 880, HE, bb, 'brique', 36, 'brique_vernissee', pas=380.)
for k, b in enumerate(bb): vitrer(MB, b, 21+k, (3, 5), (.7, .2, .8)[k], fond=True)

# -------------------------------------------------- seuil, marche usée, abords de la porte
L = Lot('Seuil', MH)
L.boite(-118, 118, -34, 6, -2, 4, 'pierre', '-z'); L.boite(-46, 34, -30, -4, 3.6, 4.8, 'acier_poli', '-z')
for u in np.arange(-70, 71, 14): L.boite(u-2, u+2, -52, -36, -1, 2.6, 'fer_noir', '-z')
L.boite(-78, 78, -54, -34, -2, .8, 'trou', '-z')
# décrottoir à chenilles et butoirs de fonte
for s in (-1, 1): L.cyl((s*128, -22, 0), (s*128, -22, 26), 6, 'fonte', 8, r2=4); L.rev([(5, 0), (7, 4), (4, 9)], (s*128, -22, 26), UZ, 'laiton_mat', 8)
L.fin()
portique = Lot('Marquise_porte', MH)
for s in (-1, 1):
    portique.barreau((s*112, -2, 318), (s*112, -86, 352), 7, 9, 'fonte', UZ); portique.barreau((s*112, -2, 290), (s*112, -66, 342), 5, 5, 'fer_noir', UX)
portique.add('zinc', [(-128, 2, 392), (128, 2, 392), (128, -92, 356), (-128, -92, 356)], [(3, 2, 1, 0), (0, 1, 2, 3)])
for u in np.arange(-128, 129, 32): portique.barreau((u, 0, 394), (u, -92, 358), 2.2, 2.6, 'fer_noir')
portique.barreau((-132, -93, 355), (132, -93, 355), 5, 7, 'cuivre')
for u in np.arange(-120, 121, 20): portique.boite(u-8, u+8, -94, -92, 338, 353, 'tole_rouillee' if int(u) % 60 == 0 else 'peinture_bleue')
portique.fin()
applique(MH, -128, 252, 'gaz', 90, groupe='rue', sail=30, graine=2)
applique(MH, 128, 252, 'gaz', 70, groupe='rue', sail=30, graine=3)
# minuterie de chauffe : cylindre à picots sous verre, à droite de la porte
L = Lot('Coffre_minuterie', MH); u = 166
L.boite(u-24, u+24, -20, -16, 104, 210, 'fonte'); L.boite(u-24, u-18, -34, -16, 104, 210, 'fonte'); L.boite(u+18, u+24, -34, -16, 104, 210, 'fonte')
L.boite(u-27, u+27, -36, -16, 210, 218, 'laiton_mat'); L.boite(u-27, u+27, -36, -16, 96, 104, 'fonte')
L.add('verre', [(u-18, -33, 104), (u+18, -33, 104), (u+18, -33, 210), (u-18, -33, 210)], [(0, 1, 2, 3)])
for z in (116, 196): L.boulon((u-21, -34, z), -UY, 2); L.boulon((u+21, -34, z), -UY, 2)
L.boite(u-12, u+12, -18, -12, 120, 196, 'trou'); L.fin()
L = Lot('Picots_minuterie', MH)
L.cyl((u, -26, 126), (u, -26, 188), 8, 'laiton', 12)
for i in range(34):
    a = i*2.4; z = 130+(i*37 % 54); L.cyl((u+math.cos(a)*8, -26+math.sin(a)*5.5, z), (u+math.cos(a)*11.5, -26+math.sin(a)*6.4, z), .7, 'acier_poli', 4)
L.cyl((u, -26, 100), (u, -26, 214), 1.6, 'acier', 6); o = L.fin(); anime(o, MH, (u, -26, 157), (0, 0, 1), 'tourne', .08, nom='picots_porte')
ancre('interaction', (HX+u, -50, 150), (0, -1, 0), action='lire la minuterie')
# à gauche de la porte : le cahier d'exemple, 24 cames enfilées sur une broche, sous grille
L = Lot('Vitrine_cahier', MH); u = -166
L.boite(u-26, u+26, -10, 1, 100, 216, 'peinture_noire', '+y'); L.boite(u-30, u+30, -18, 1, 94, 100, 'laiton_mat'); L.boite(u-30, u+30, -18, 1, 216, 222, 'laiton_mat')
L.cyl((u, -20, 98), (u, -20, 218), 2, 'acier_poli', 6)
for i in range(12): came_plate(L, (u, -16-(i % 2)*3, 108+i*9), 3.2, 3.6, 2.6, 'laiton' if i != 7 else 'cuivre', a0=i*2.1, n=12, T=None)
for i in range(12):
    z = 108+i*9
    L.cyl((u, -20, z-1.6), (u, -20, z+1.6), 14 if i % 3 else 11, 'laiton' if i != 7 else 'cuivre', 14)
    a = -1.57+i*.9; L.barreau((u+math.cos(a)*8, -22, z), (u+math.cos(a)*19, -26, z), 5, 3, 'laiton' if i != 7 else 'cuivre', UZ)
for q in np.arange(-24, 25, 12): L.cyl((u+q, -34, 100), (u+q, -34, 216), 1.1, 'fer_noir', 5)
for z in (100, 158, 216): L.cyl((u-28, -34, z), (u+28, -34, z), 1.6, 'fer_noir', 5)
for s in (-1, 1): L.boite(u+s*28-2, u+s*28+2, -34, 1, 155, 161, 'fer_noir')
L.fin()
plaque_id((HX+u, -34.9, 101), (0, -1, 0), [('CAHIER D\'EXEMPLE', 3.6), ('35 TH LA CAME', 4.4)], 52, 16)
ancre('interaction', (HX+u, -50, 150), (0, -1, 0), action='compter les cames')
panneau('rec_on_demande', (HX-418, -19, 220), (0, -1, 0), 36)
R_ = Lot('Tole_annonce', MH); R_.boite(-438, -398, -19, -15, 207, 233, 'fer_blanc'); R_.fin()
affiche(MH, 164, 236, 'ref_cames', 44, graine=4, y=-17)
boite_livrets(MH, 418, 128, graine=3)
compteur(MH, -410, 130, .7, graine=9)
L = Lot('Soupiraux', MH)
for u in (-300, 296):
    L.boite(u-44, u+44, -12, -9, 18, 62, 'trou', '+y')
    for q in np.arange(-40, 41, 13): L.cyl((u+q, -13, 18), (u+q, -13, 62), 1.6, 'fer_noir', 5)
    L.boite(u-50, u+50, -15, -9, 62, 70, 'fonte'); L.boite(u-50, u+50, -15, -9, 12, 18, 'fonte')
L.fin()
rapiecage(MH, -250, 30, 56, 40, 'tole_rouillee', 2); rapiecage(MH, 400, 560, 40, 90, 'zinc', 6); rapiecage(MH, -168, 640, 40, 60, 'refractaire', 8)

# =========================================================== LA CAME MAÎTRESSE, son train et son bras
CX, CZ, V = HX, 1250., .05
RM, RB, TH0 = 172., 52., math.radians(60)      # disque à trois bosses : le galet qui le suit décrit trois sinus par tour
def rc(a): return RM+RB*math.cos(3*(a-TH0))
# berceau de fonte, posé sur la tête du mur
L = Lot('Berceau_came')
for s in (-1, 1):
    L.barreau((CX+s*150, -14, HE-30), (CX+s*22, -14, CZ-6), 22, 26, 'fonte', UY)
    L.barreau((CX+s*150, -14, HE-30), (CX+s*150, 20, HE-30), 16, 20, 'fonte')
    L.boite(CX+s*150-22, CX+s*150+22, -30, 6, HE-48, HE-12, 'fonte'); L.rivets([(CX+s*150+q, -31, HE-30+w) for q in (-13, 13) for w in (-9, 9)], -UY, 4, 'bronze', True)
L.barreau((CX-94, -14, 1032), (CX+94, -14, 1032), 14, 14, 'fer_noir', UY)
L.rev([(30, -13), (34, -6), (34, 6), (30, 13)], (CX, -14, CZ), UY, 'bronze', 16)
for a in (0.8, 2.34, 3.9, 5.5): L.boulon((CX+25*math.cos(a), -27, CZ+25*math.sin(a)), -UY, 3.4)
L.fin()
L = Lot('Came_maitresse')
came_plate(L, (CX, -70, CZ), 0, 0, 22, 'laiton', n=54, prof=rc)
came_plate(L, (CX, -81.6, CZ), 0, 0, 2.4, 'laiton_mat', n=36, prof=lambda a: rc(a)*.7)
P = [(rc(t)*math.cos(t), rc(t)*math.sin(t)) for t in np.arange(54)*math.tau/54]
for i in range(54):                                                                         # bandage d'acier : le chemin du galet, et la rainure de rappel
    (u, w), (u2, w2) = P[i], P[(i+1) % 54]
    L.barreau((CX+u*.955, -84, CZ+w*.955), (CX+u2*.955, -84, CZ+w2*.955), 17, 6, 'fer_noir', UY)
    L.barreau((CX+u*.62, -84, CZ+w*.62), (CX+u2*.62, -84, CZ+w2*.62), 13, 5, 'encre', UY)
    if i % 6 == 0: L.boulon((CX+u*.955, -88, CZ+w*.955), -UY, 5.4, 'acier_poli')
for i in range(3):                                                                          # un bras de bronze par creux, une nervure rouge par bosse
    a = TH0+i*math.tau/3; a2 = a+math.pi/3; q = rc(a2)*.9
    L.barreau((CX, -85, CZ), (CX+math.cos(a2)*q, -85, CZ+math.sin(a2)*q), 22, 6, 'bronze', UY); L.boulon((CX+math.cos(a2)*q*.88, -89, CZ+math.sin(a2)*q*.88), -UY, 6, 'acier')
    L.barreau((CX, -84, CZ), (CX+math.cos(a)*rc(a)*.9, -84, CZ+math.sin(a)*rc(a)*.9), 30, 4, 'peinture_rouge', UY)
    L.boulon((CX+math.cos(a)*rc(a)*.76, -87, CZ+math.sin(a)*rc(a)*.76), -UY, 9, 'bronze')
L.rev([(52, -12), (58, -4), (58, 4)], (CX, -82, CZ), UY, 'fer_noir', 18)
L.rev([(34, -18), (30, -8), (30, 2)], (CX, -82, CZ), UY, 'bronze', 18)
for i in range(6): a = i*math.tau/6; L.boulon((CX+21*math.cos(a), -100, CZ+21*math.sin(a)), -UY, 4.4, 'acier')
L.cyl((CX, -108, CZ), (CX, 20, CZ), 10, 'acier_poli', 10)
L.boite(CX-3, CX+3, -109, -106, CZ-9, CZ+9, 'fer_noir')
o = L.fin(); anime(o, I, (CX, -70, CZ), (0, 1, 0), 'tourne', V, nom='came_maitresse')
# train : roue de 96 sur l'arbre de la came, pignon de 16 à droite (module 20 mm)
G = base3((CX, -46, CZ), UX, -UY)
roue('Roue_came_96', 2., 96, 7, G, 'bronze', -V, trou=22, bras=6, moyeu=26, jante=14)
ang = math.radians(-14)
Mp, ph = engrener(G, 2., 96, 16, ang, 0.)
roue('Pignon_16', 2., 16, 9, Mp@Matrix.Rotation(ph, 4, 'Z'), 'acier', V*96/16, trou=9)
PX, PZ = Mp.translation.x, Mp.translation.z
L = Lot('Palier_pignon')
L.cyl((PX, -54, PZ), (PX, -8, PZ), 6, 'acier_poli', 8)
L.boite(PX-20, PX+20, -38, 8, PZ-20, PZ+20, 'fonte'); L.rev([(15, 0), (15, 4), (9, 8)], (PX, -38, PZ), -UY, 'bronze', 12)
L.barreau((PX, -6, PZ-18), (PX-16, -2, HE+120), 9, 11, 'fonte', UY)
# arbre couché jusqu'à la tour : renvoi d'angle, chaises posées sur le toit
XV = 486.
for x in (270, 390):
    zt = HE+HF*(1-abs(x-HX)/440)
    L.barreau((x, -14, zt-16), (x, -14, PZ-10), 9, 11, 'fer_noir', UY); L.barreau((x+40, -6, zt-30), (x, -14, PZ-30), 5, 6, 'fer_noir', UY)
    L.boite(x-11, x+11, -26, -2, PZ-13, PZ+13, 'bronze')
L.boite(XV-26, XV+26, -40, 16, PZ-24, PZ+24, 'fonte')
for q in (-15, 15):
    for w in (-13, 13): L.boulon((XV+q, -40, PZ+w), -UY, 3.4)
L.boite(XV-12, XV+44, -10, 24, PZ-46, PZ-22, 'fer_noir')
L.fin()
L = Lot('Arbre_couche'); L.cyl((PX+18, -14, PZ), (XV-22, -14, PZ), 5.6, 'acier_poli', 10)
for x in (PX+28, 205, 320, 446): L.cyl((x-6, -14, PZ), (x+6, -14, PZ), 10, 'laiton', 10); L.boite(x-2, x+2, -26, -22, PZ-4, PZ+4, 'fer_noir')
anime(L.fin(), I, ((PX+XV)/2, -14, PZ), (1, 0, 0), 'tourne', V*6, nom='arbre_couche')
# le bras : poutre ajourée pivotée sur la tour, galet sur la came, contrepoids, traçoir
PIV, ZB, YB = 560., CZ+178, -104.
AMP = math.atan2(RB, PIV-CX)
L = Lot('Bras_maitre')
def haut_bras(x): return float(np.interp(x, [-170, CX, 250, PIV, 620], [13, 30, 46, 40, 18]))
xs = [-170, -100, CX, 100, 190, 280, 370, 460, PIV, 620]
for a, b in zip(xs, xs[1:]):
    L.barreau((a, YB, ZB+haut_bras(a)), (b, YB, ZB+haut_bras(b)), 16, 9, 'fer_noir', UZ)
    L.barreau((a, YB, ZB-12), (b, YB, ZB-12), 16, 9, 'fer_noir', UZ)
for i, (a, b) in enumerate(zip(xs, xs[1:])):
    L.barreau((a, YB, ZB-12 if i % 2 else ZB+haut_bras(a)), (b, YB, ZB+haut_bras(b) if i % 2 else ZB-12), 7, 7, 'peinture_rouge', UY)
    L.barreau((a, YB, ZB-12), (a, YB, ZB+haut_bras(a)), 7, 7, 'fer_noir', UY)
    L.rivets([(a, YB-9, ZB-12), (a, YB-9, ZB+haut_bras(a))], -UY, 4, 'bronze', True)
L.cyl((CX, YB-14, ZB), (CX, -56, ZB), 8, 'acier_poli', 10)                                  # axe du galet
L.rev([(20, -15), (28, -12), (28, 12), (20, 15)], (CX, -70, ZB), UY, 'acier', 18); L.rev([(11, -19), (11, 19)], (CX, -70, ZB), UY, 'bronze', 10)
L.boite(CX-14, CX+14, YB-10, YB+10, ZB-18, ZB+haut_bras(CX)+6, 'fonte')
L.rev([(24, -16), (30, -8), (30, 8), (24, 16)], (-150, YB, ZB+2), UX, 'fonte', 14); L.rev([(31, -3), (31, 3)], (-150, YB, ZB+2), UX, 'laiton_mat', 14); L.boite(-154, -146, YB-4, YB+4, ZB+30, ZB+44, 'laiton')
L.cyl((-170, YB, ZB), (-200, YB, ZB), 5, 'acier', 8); L.rev([(9, -4), (9, 4)], (-200, YB, ZB), UX, 'laiton', 10)
# traçoir : au quart de la longueur depuis le pivot, il suit la came d'élève
XT = PIV-(PIV-CX)/4
L.boite(XT-9, XT+9, YB-9, YB+9, ZB-22, ZB+haut_bras(XT)+4, 'bronze')
L.cyl((XT, YB, ZB-20), (XT, YB, ZB-48), 4, 'acier', 8); L.cyl((XT, YB, ZB-48), (XT, YB, ZB-62), 3, 'acier_poli', 8, r2=.4)
L.rev([(9, -5), (9, 5)], (XT, YB, ZB-52), UY, 'laiton', 12)
o = L.fin(); anime(o, I, (PIV, YB, ZB), (0, 1, 0), 'bat', AMP, 3*V, .5, nom='bras_maitre')
# came d'élève, au quart, sous le traçoir
L = Lot('Came_eleve'); came_plate(L, (XT, YB, ZB-62-26-14), 26, 28, 12, 'cuivre', n=28)
L.rev([(9, -10), (9, 10)], (XT, YB, ZB-102), UY, 'bronze', 12); L.cyl((XT, YB-14, ZB-102), (XT, YB+40, ZB-102), 4, 'acier_poli', 8)
anime(L.fin(), I, (XT, YB, ZB-102), (0, 1, 0), 'tourne', V, nom='came_eleve')
L = Lot('Support_eleve')
L.barreau((XT, YB+34, ZB-102), (540, YB+34, ZB-134), 8, 10, 'fer_noir', UY); L.barreau((540, YB+34, ZB-134), (540, 4, ZB-134), 8, 10, 'fer_noir'); L.boite(XT-8, XT+8, YB+30, YB+42, ZB-112, ZB-92, 'bronze')
# chape du pivot, scellée à la tour
for y in (YB-14, YB+14):
    L.boite(PIV-18, PIV+18, y-4, y+4, ZB-22, ZB+22, 'fonte')
L.cyl((PIV, YB-23, ZB), (PIV, 6, ZB), 9, 'acier_poli', 10); L.rev([(14, 0), (14, 6), (7, 10)], (PIV, YB-18, ZB), -UY, 'laiton', 12)
L.boite(PIV-18, PIV+18, YB+14, 2, ZB-22, ZB-10, 'fonte'); L.barreau((PIV, YB+14, ZB-18), (PIV, 0, ZB-100), 10, 12, 'fonte', UX)
L.barreau((PIV, -4, ZB+4), (534, 34, ZB+4), 14, 16, 'fonte')
L.boite(PIV-24, PIV+24, -6, 2, ZB-124, ZB+30, 'fonte'); L.rivets([(PIV+q, -7, ZB+w) for q in (-16, 16) for w in (-110, -60, 18)], -UY, 4.4, 'bronze', True)
L.fin()

# =========================================================== T. LA TOUR DE SONNERIE
TX0, TX1, TD, TH = 500., 930., 440., 1440.
TCX = (TX0+TX1)/2
MT = pan((TCX, 0, 0))
bM = baie(0, 66, 336, 292, 'arc', 40, verre='verre')
bt1 = baie(-110, 470, 70, 170, 'cintre'); bt2 = baie(80, 500, 120, 190, 'cintre'); bt3 = baie(-20, 800, 190, 150, 'arc', 22); bt4 = baie(-150, 1180, 52, 100, 'cintre'); bt5 = baie(150, 1200, 52, 90, 'arc', 12)
mur(MT, 430, TH, [bM, bt1, bt2, bt3, bt4, bt5], 'brique', 36, detail=1, relief=5, pas=240.)
for k, b in enumerate((bt1, bt2, bt3, bt4, bt5)): vitrer(MT, b, 31+k, (3 if b['l'] > 100 else 2, 3), (.8, .15, .9, .1, .6)[k])
soubassement(MT, 430, 62, 10, 'pierre', [bM], detail=2, onglets='d')
chaine_angle(MT, 430, 62, TH-30, 'd', 'pierre')
pilastre(MT, -196, 62, 1180, 40, 14, 'brique', 'pierre', table=False)
for z, g in ((386, 'larmier'), (736, 'dents'), (990, 'larmier'), (1300, 'dents')): bandeau(MT, 430, z, 'pierre' if g == 'larmier' else 'brique', g, [], onglets='d')
corniche(MT, 430, TH-42, 30, 52, 'brique', 'd', 80)
ME = pan((TX1, TD/2, 0), (1, 0, 0))
e1 = baie(-30, 110, 130, 210, 'arc', 20); e2 = baie(40, 560, 90, 200, 'cintre'); e3 = baie(-40, 820, 80, 130, 'arc'); e4 = baie(30, 1140, 70, 120, 'cintre')
mur(ME, TD, TH, [e1, e2, e3, e4], 'brique', 36, pas=300.)
for k, b in enumerate((e1, e2, e3, e4)): vitrer(ME, b, 41+k, (3, 4), (.7, .8, .15, .3)[k])
soubassement(ME, TD, 62, 10, 'pierre', [], onglets='g')
for z, g in ((386, 'larmier'), (736, 'dents'), (990, 'larmier'), (1300, 'dents')): bandeau(ME, TD, z, 'pierre' if g == 'larmier' else 'brique', g, [e2] if z == 736 else [], onglets='g')
corniche(ME, TD, TH-42, 30, 52, 'brique', 'g', 80)
MW = pan((TX0, TD/2, 0), (-1, 0, 0)); w1 = baie(-20, 1080, 70, 120, 'cintre')
mur(MW, TD, TH, [w1], 'brique', 36, pas=350.); vitrer(MW, w1, 47, (2, 3), .4); corniche(MW, TD, TH-42, 24, 52, 'brique', '', 100)
MA = pan((TCX, TD, 0), (0, 1, 0)); a1 = baie(30, 860, 90, 150, 'arc'); a2 = baie(-60, 1100, 70, 120, 'cintre')
mur(MA, 430, TH, [a1, a2], 'brique', 36, pas=300.); vitrer(MA, a1, 48, (2, 3), .5); vitrer(MA, a2, 49, (2, 3), .2); corniche(MA, 430, TH-42, 24, 52, 'brique', '', 100)
# --------------------------- la loge et la machine à volant
loge(MT, 0, 0, 368, 372, 250, 36, 'brique_vernissee', 160)
machine_a_volant(MT, -82, 0, 82, 118, tours=.45, cote=1, axe_z=170, vapeur_=True, detail=1)
vitrer(MT, bM, 50, (5, 4), 0, .06, fond=False, forts=2, rideau=False)
L = Lot('Garde_volant', MT)
for u in np.arange(-168, 169, 24): L.cyl((u, -20, 0), (u, -20, 66), 1.6, 'fer_noir', 5)
L.cyl((-180, -20, 68), (180, -20, 68), 3.2, 'laiton', 8)
for u in (-178, 0, 178): L.boite(u-4, u+4, -22, 0, 56, 70, 'fonte')
L.col(-180, 180, -24, 0, 0, 68); L.fin()
ancre('interaction', (TCX, -52, 120), (0, -1, 0), action='regarder la machine')
# --------------------------- arbre vertical, du volant à l'arbre couché
L = Lot('Chaises_arbre')
L.boite(XV-24, XV+40, -38, 20, 228, 282, 'fonte'); L.rivets([(XV+q, -39, z) for q in (-15, 15) for z in (240, 270)], -UY, 4, 'bronze', True)
for z in (392, 600, 800, 1010):
    L.boite(XV-13, XV+13, -26, -2, z-9, z+9, 'bronze'); L.boite(XV, XV+40, -6, 6, z-6, z+6, 'fer_noir'); L.boite(XV+32, XV+44, -10, 4, z-16, z+16, 'fonte')
    graisseur((XV, -25.6, z), (0, -1, 0), 2.2)
L.fin()
L = Lot('Arbre_vertical'); L.cyl((XV, -14, 280), (XV, -14, PZ-22), 6, 'acier_poli', 10)
for z in (330, 500, 700, 905, 1110): L.cyl((XV, -14, z-9), (XV, -14, z+9), 10.5, 'laiton', 10); L.boite(XV-2, XV+2, -27, -22, z-6, z+6, 'fer_noir')
anime(L.fin(), I, (XV, -14, 700), (0, 0, 1), 'tourne', V*6, nom='arbre_vertical')
# --------------------------- cadran : les heures de leçon
CAD = 1110.
L = Lot('Cadran_tour', MT); o = (30, -10, CAD)
L.rev([(104, -12), (110, -4), (110, 8), (100, 14), (94, 8)], o, -UY, 'fonte', 36, False); L.rev([(95, 6), (96, 12), (90, 15)], o, -UY, 'laiton', 36, False)
L.rev([(95.5, 4), (.2, 5)], o, -UY, 'email_blanc', 36, False); L.cyl((30, 2, CAD), (30, -15.6, CAD), 30, 'fonte', 12)
for i in range(24):
    a = i*math.tau/24; r0 = 68 if i % 4 == 0 else 78
    L.barreau((30+math.cos(a)*r0, -15.2, CAD+math.sin(a)*r0), (30+math.cos(a)*86, -15.2, CAD+math.sin(a)*86), 6 if i % 4 == 0 else 2.6, 1.6, 'encre', UY)
for a, b in (((30, CAD+40), (58, CAD+2)), ((58, CAD+2), (50, CAD-30)), ((50, CAD-30), (66, CAD-60))): L.barreau((a[0], -15.6, a[1]), (b[0], -15.6, b[1]), 1.2, .8, 'encre', UY)
for a in (.75, 2.35, 3.9, 5.5): L.boulon((30+105*math.cos(a), -18, CAD+105*math.sin(a)), -UY, 5, 'bronze')
L.fin()
for nom, lg, w, v, y in (('grande', 76, 6, 1/600, -21), ('petite', 52, 10, 1/7200, -18.5)):
    L = Lot('Aiguille_'+nom, MT); a = 2.1 if nom == 'grande' else .5
    L.barreau((30-math.cos(a)*18, y, CAD-math.sin(a)*18), (30+math.cos(a)*lg, y, CAD+math.sin(a)*lg), w, 1.6, 'fer_noir', UY); L.rev([(9, -3), (6, 3)], (30, y, CAD), -UY, 'laiton', 12)
    L.cyl((30, y, CAD), (30, -14, CAD), 2.4, 'acier', 6); anime(L.fin(), MT, (30, y, CAD), (0, 1, 0), 'tourne', v, nom='aiguille_'+nom)
# --------------------------- beffroi ouvert : cylindre à picots, marteau, cloche
ZB0, ZB1 = TH+10, TH+172.
terrasse(TX0, TX1, 0, TD, TH-6, 34, 'zinc', 'brique', 'zinc', 22, col=False)
L = Lot('Beffroi')
for x in (TX0+34, TX1-34):
    for y in (34, TD-34):
        L.boite(x-20, x+20, y-20, y+20, TH-8, TH+24, 'pierre'); L.cyl((x, y, TH+20), (x, y, ZB1), 12, 'fonte', 10, r2=9); L.rev([(10, -24), (19, -6), (19, 0)], (x, y, ZB1), UZ, 'fonte', 10)
for y in (34, TD-34):
    L.barreau((TX0+14, y, ZB1+8), (TX1-14, y, ZB1+8), 20, 18, 'fonte')
    for x, s in ((TX0+34, 1), (TX1-34, -1)): L.barreau((x, y, ZB1-90), (x+s*96, y, ZB1), 9, 9, 'fer_noir', UY)
for x in (TX0+34, TX1-34): L.barreau((x, 14, ZB1+8), (x, TD-14, ZB1+8), 20, 18, 'fonte')
L.barreau((TX0+34, 150, ZB1+4), (TX1-34, 150, ZB1+4), 16, 20, 'fer_noir')
L.fin()
# toit : pyramide de zinc à égout retroussé, lanterneau et épi
L = Lot('Toit_beffroi'); cx, cy = TCX, TD/2
def anneau(r, z): return [(cx-r, cy-r, z), (cx+r, cy-r, z), (cx+r, cy+r, z), (cx-r, cy+r, z)]
prof = [(232, ZB1+16), (176, ZB1+44), (70, ZB1+132), (44, ZB1+138)]
for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
    A, B_ = anneau(r0, z0), anneau(r1, z1); L.add('zinc', A+B_, [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)])
    for i in range(4): L.barreau(A[i], B_[i], 8, 6, 'cuivre')
    for i in range(4):
        for t in (.25, .5, .75): L.barreau(tuple(V3(A[i]).lerp(V3(A[(i+1) % 4]), t)), tuple(V3(B_[i]).lerp(V3(B_[(i+1) % 4]), t)), 3, 4, 'zinc')
L.add('fer_noir', anneau(232, ZB1+16), [(0, 1, 2, 3)])
L.boite(cx-38, cx+38, cy-38, cy+38, ZB1+136, ZB1+142, 'cuivre')
L.cyl((cx, cy, ZB1+138), (cx, cy, ZB1+172), 26, 'trou', 8); [L.boite(cx+math.cos(a)*30-3, cx+math.cos(a)*30+3, cy+math.sin(a)*30-3, cy+math.sin(a)*30+3, ZB1+140, ZB1+170, 'cuivre') for a in np.arange(8)*math.tau/8]
L.rev([(48, 0), (20, 22), (5, 30), (3, 46), (7, 52), (2, 58), (.3, 72)], (cx, cy, ZB1+168), UZ, 'cuivre', 10)
L.fin()
# cloche, sous la poutre
CLX, CLY = TCX+66, 150.
L = Lot('Cloche'); L.cyl((CLX, CLY, ZB1+4), (CLX, CLY, ZB1-14), 7, 'fer_noir', 8)
L.rev([(64, -112), (62, -104), (48, -88), (40, -50), (36, -28), (26, -16), (8, -12)], (CLX, CLY, ZB1), UZ, 'bronze', 22)
for z, r in ((-100, 58), (-40, 39.5)): L.rev([(r-1, -3), (r+2.4, -3), (r+2.4, 3), (r-1, 3)], (CLX, CLY, ZB1+z), UZ, 'laiton', 22, False)
L.fin()
# cylindre à picots (axe X) : la leçon dure un tour
CY_, CZ_ = 150., TH+74.
L = Lot('Paliers_picots')
for x in (TX0+56, TCX-28):
    L.boite(x-7, x+7, CY_-20, CY_+20, TH-8, CZ_+10, 'fonte'); L.rev([(16, -10), (16, 10)], (x, CY_, CZ_), UX, 'bronze', 12)
L.fin()
L = Lot('Cylindre_picots')
L.rev([(42, 0), (46, 4), (46, 96), (42, 100)], (TX0+70, CY_, CZ_), UX, 'laiton', 24)
for i in range(30):
    a = i*2.39; x = TX0+78+(i*29 % 84); L.cyl((x, CY_+math.cos(a)*44, CZ_+math.sin(a)*44), (x, CY_+math.cos(a)*58, CZ_+math.sin(a)*58), 2.8, 'acier', 6)
L.cyl((TX0+44, CY_, CZ_), (TCX-16, CY_, CZ_), 7, 'acier_poli', 10)
anime(L.fin(), I, (TX0+120, CY_, CZ_), (1, 0, 0), 'tourne', .08, nom='cylindre_sonnerie')
# marteau : pivot sur son chevalet, frappe la cloche
L = Lot('Chevalet_marteau'); hx, hz = TCX-10, TH+70
L.boite(hx-10, hx+10, CLY+8, CLY+22, TH-8, hz+8, 'fonte'); L.cyl((hx, CLY-8, hz), (hx, CLY+22, hz), 6, 'acier_poli', 8); L.boite(hx-24, hx+24, CLY+2, CLY+34, TH-10, TH-2, 'fonte'); L.fin()
L = Lot('Marteau'); L.barreau((hx, CLY, hz), (CLX-60, CLY, ZB1-96), 9, 9, 'fer_noir', UY); L.rev([(10, -17), (15, -10), (15, 10), (10, 17)], (CLX-70, CLY, ZB1-92), UX, 'acier', 12); L.barreau((CLX-70, CLY, ZB1-92), (CLX-62, CLY, ZB1-96), 10, 10, 'acier')
L.barreau((hx, CLY, hz), (hx-44, CLY, hz-10), 8, 8, 'fer_noir', UY); L.rev([(7, -5), (7, 5)], (hx-44, CLY, hz-10), UY, 'bronze', 10)
anime(L.fin(), I, (hx, CLY, hz), (0, 1, 0), 'bat', .12, .64, nom='marteau')
vapeur((TX1-60, 60, TH+40), (.2, -.4, 1), .2, .2, .7, 'vapeur', .12)
lampe((TCX, 90, ZB1-40), 110, (1., .68, .34), 7, groupe='signal')
L = Lot('Fanal'); L.cyl((TCX-90, 40, ZB1+2), (TCX-90, 40, ZB1-18), 1, 'fer_noir', 5); L.rev([(7, -46), (11, -40), (11, -26), (4, -18)], (TCX-90, 40, ZB1), UZ, 'verre_ambre', 10); L.rev([(12, -20), (3, -12)], (TCX-90, 40, ZB1), UZ, 'laiton_mat', 10); L.rev([(12, -48), (8, -44)], (TCX-90, 40, ZB1), UZ, 'laiton_mat', 10); L.rev([(3, -44), (4, -30), (1, -24)], (TCX-90, 40, ZB1), UZ, 'lampe', 6)
L.barreau((TCX-90, 34, ZB1+8), (TCX-90, 46, ZB1+2), 3, 3, 'fer_noir'); L.fin()
# branchement : du faisceau de la chaussée au cylindre de la machine, en façade, avec sa vanne et son manomètre
L = Lot('Prise_vapeur')
ch = [V3((948, 132, 408)), V3((948, -36, 408)), V3((846, -36, 408)), V3((846, -36, 374)), V3((846, 56, 374)), V3((846, 56, 215)), V3((800, 80, 205))]
L.tube(coudes(ch, 20), 11, 'laine_laitier', 9)
for p_, d_ in (((948, 60, 408), UY), ((948, -8, 408), UY), ((915, -36, 408), UX), ((868, -36, 408), UX), ((846, 56, 300), UZ), ((846, 56, 240), UZ)):
    L.rev([(13.5, -4), (13.5, 4)], p_, d_, 'cuivre', 10)
for x in (905, 866): L.boite(x-4, x+4, -30, 2, 390, 398, 'fer_noir'); L.barreau((x, 0, 360), (x, -34, 396), 4, 5, 'fer_noir', UX)
L.fin()
volant((893, -46, 408), (0, -1, 0), 22, tige=12)
L = Lot('Mano_prise'); c_ = (846, -44, 438)
L.cyl((846, -36, 414), (846, -40, 428), 3, 'cuivre', 8)
L.rev([(15, -6), (17, -2), (17, 5), (14, 7)], c_, -UY, 'laiton', 16); L.rev([(14.2, 6.6), (.2, 7.0)], c_, -UY, 'email_blanc', 16, False)
for a_ in (-2.3, -1.2, 0., 1.2, 2.3): L.barreau((846+math.sin(a_)*8, -51.2, 438+math.cos(a_)*8), (846+math.sin(a_)*12, -51.2, 438+math.cos(a_)*13), 1.4, 1.4, 'encre', UY)
L.barreau((846, -51.6, 438), (854, -51.6, 446), 1.8, 1.4, 'peinture_rouge', UY); L.fin()
vapeur((893, -60, 398), (0, -.6, -.4), .12, .08, .25, 'vapeur', .2)
# colonne d'échappement sur la chaussée, descente d'eau, purge
echappement(ME, 150, 0, 1520, 15, 26, rythme=.09, graine=3)
descente(MT, 204, 0, TH-60, 6, graine=5)
rapiecage(MT, 130, 420, 70, 40, 'tole_rouillee', 11); rapiecage(MT, -110, 1010, 60, 80, 'zinc', 12)
affiche(MT, -150, 420, 'numero_2', 30, cadre=None, y=-1)
echelle(ME, -170, 560, TH-60, 40, 16)

# le joint entre la halle et la tour : un retrait fermé, où descend le contrepoids de la porte
L = Lot('Retrait_contrepoids')
L.boite(446, 504, 58, 74, 0, 868, 'brique', '-z', col=True); L.boite(446, 504, 52, 60, 0, 92, 'pierre', '-z'); L.boite(446, 504, 50, 76, 866, 880, 'pierre')
for z in (300, 560, 820): L.boite(446, 504, 36, 60, z, z+10, 'fer_noir')
for x in (462, 488): L.cyl((x, 46, 0), (x, 46, 822), 2.4, 'acier', 6)
L.rev([(16, -5), (16, 5)], (475, 46, 832), UY, 'fonte', 12); L.cyl((475, 40, 832), (475, 62, 832), 3.4, 'acier_poli', 8)
L.cyl((475, 46, 300), (475, 46, 818), 1.2, 'fer_noir', 5)
L.boite(456, 494, 36, 56, 196, 302, 'fonte'); [L.boite(454, 496, 34, 58, z, z+4, 'laiton_mat') for z in (214, 248, 282)]
L.fin()

# =========================================================== A. L'AILE DES MAÎTRES (retrait, encorbellement, sheds)
AX0, AX1, AY, AH = -956., -412., 140., 700.
MAa = pan(((AX0+AX1)/2, AY, 0))
q1 = baie(-148, 90, 130, 230, 'arc', 18); qP = baie_porte(30, 'P3', 'arc', fleche=16); q2 = baie(186, 90, 110, 230, 'arc', 16)
q3 = baie(-200, 440, 70, 190, 'cintre'); q4 = baie(222, 460, 66, 160, 'cintre')
mur(MAa, 544, AH, [q1, qP, q2, q3, q4], 'brique', 36, detail=1, relief=4.5, pas=220.)
for k, b in enumerate((q1, q2, q3, q4)): vitrer(MAa, b, 61+k, (3 if b['l'] > 90 else 2, 4), (.85, .3, .2, .7)[k], .16)
porte(MAa, qP, 'fermee', 'peinture_verte', graine=3, detail=2, allumee=.5)
soubassement(MAa, 544, 70, 9, 'pierre', [qP])
bandeau(MAa, 544, 380, 'pierre', 'larmier', [qP]); corniche(MAa, 544, AH-42, 34, 56, 'brique', '', 90)
encorbellement(MAa, 6, 408, 320, 268, 112, 'FOF', 'presses', 'tole', True, graine=8, allumee=.7)
sheds(AX0, AX1, AY, 900, AH+6, 3, 196, 'brique', .55, graine=6)
MAg = pan((AX0, (AY+900)/2, 0), (-1, 0, 0)); mur(MAg, 900-AY, AH, [], 'brique', 30, pas=380.)
MAr = pan(((AX0+AX1)/2, 900, 0), (0, 1, 0)); mur(MAr, 544, AH, [], 'brique', 30, pas=380.)
descente(MAa, -244, 0, AH-50, 6, graine=9)
L = Lot('Perron_sortie', MAa); L.boite(-30, 90, -26, 4, -2, 6, 'pierre', '-z'); L.fin()
applique(MAa, 118, 262, 'abat', 60, sail=26, graine=4)
affiche(MAa, -52, 190, 'tarif_bareme_pieces', 46, graine=2, y=0)
affiche(MAa, 108, 140, 'rue_tampon', 62, graine=5, y=0)
compteur(MAa, -238, 140, .3, genre='courant', graine=4)
bouche_purge(MAa, 252, 28, 'mur', .9, .07)
rapiecage(MAa, -96, 330, 50, 40, 'tole_rouillee', 14); rapiecage(MAa, 232, 350, 60, 46, 'zinc', 15)
# avant-cour : la leçon de file, grille basse, banc à Veine, barres de rang
banc_veine(MAa, -150, 170)
garde_corps([(AX0+8, 8, 0), (-790, 8, 0)], 104, 90, genre='barreaux'); garde_corps([(-600, 8, 0), (-505, 8, 0)], 104, 90, genre='barreaux')
L = Lot('Barres_de_file')
for x in (-745, -645):
    L.cyl((x, 30, 0), (x, 30, 96), 3.4, 'fonte', 8); L.rev([(7, 0), (5, 5)], (x, 30, 0), UZ, 'fonte', 8); L.rev([(3, -3), (6, 0), (3, 4)], (x, 30, 98), UZ, 'laiton', 8); L.col(x-4, x+4, 26, 34, 0, 100)
L.fin()
for i, x in enumerate((-730, -650, -560)): ancre('file', (x, 84, 0), (0, 1, 0), rang=i)
ancre('poste', (-530, 90, 0), (-1, 0, 0), metier='maître de file')

# =========================================================== E. LES SALLES SUR LA CHAUSSÉE
EH = 660.
MEe = pan((930, 800, 0), (1, 0, 0))                 # X local = +Y monde
s1 = [baie(x, 92, 130, 230, 'arc', 18) for x in (-250, -70)]; sP = baie_porte(110, 'P3', 'arc', fleche=16); s2 = baie(260, 92, 100, 230, 'arc', 16)
s3 = [baie(x, 490, 100, 140, 'cintre') for x in (-260, -90, 90, 260)]
mur(MEe, 720, EH, s1+[sP, s2]+s3, 'brique', 36, detail=1, pas=240.)
for k, b in enumerate(s1+[s2]+s3): vitrer(MEe, b, 71+k, (3, 4) if k < 3 else (3, 3), (.8, .2, .6, .7, .1, .9, .3)[k], .16)
porte(MEe, sP, 'fermee', 'peinture_bleue', graine=11, detail=1)
soubassement(MEe, 720, 62, 9, 'pierre', [sP], onglets='d')
bandeau(MEe, 720, 370, 'pierre', 'larmier', [], onglets='d'); corniche(MEe, 720, EH-42, 34, 56, 'brique', 'd', 90)
for x in (-346, -160, 22, 190, 346): pilastre(MEe, x, 62, EH-44, 34, 14, 'brique', 'pierre', table=False)
faisceau(pan((930, 640, 0), (1, 0, 0)), 1040, 408, (8.0, 5.0), lyres=(), volants=(300,), y0=10, graine=4, detail=0)
applique(MEe, 22, 262, 'gaz', 70, sail=30, graine=7)
affiche(MEe, 190, 150, 'aff_cle', 34, graine=8, y=0)
compteur(MEe, -160, 140, .55, graine=12); purge(MEe, -350, 340, 45, graine=3)
banc_veine(MEe, -250, 130)
chasse_roue((932, -28, 0))
terrasse(450, 930, 440, 1160, EH-4, 46, 'bitume', 'brique', 'zinc', 24, sauf='av')
sheds(470, 900, 700, 1130, EH-2, 2, 150, 'tole', .4, graine=9)
ventilateur((560, 560, EH-8), 34, 96, tours=1.1); ventilateur((720, 600, EH-8), 24, 60, d=(1, 0, 0), tours=1.6)
reservoir((790, 540, EH-4), 190, 60, 110, 90, graine=6)
mur(pan((676, 1150, 0), (0, 1, 0)), 508, EH, [], 'brique', 30, pas=380.)
# =========================================================== B. LA CHAUFFERIE et sa cheminée
BH = 520.
MBd = pan((930, 1530, 0), (1, 0, 0)); h1 = baie(-200, 90, 150, 260, 'arc', 20); h2 = baie(160, 90, 150, 260, 'arc', 20)
mur(MBd, 740, BH, [h1, h2], 'brique', 36, pas=300.); vitrer(MBd, h1, 81, (4, 5), 1., .2); vitrer(MBd, h2, 82, (4, 5), .7, .2); corniche(MBd, 740, BH-42, 30, 50, 'brique', 'd', 100); soubassement(MBd, 740, 60, 8, 'pierre')
L = Lot('Soute_charbon', MBd)
L.boite(-78, 38, -6, 2, 150, 296, 'fonte'); L.boite(-64, 24, -7.5, -5, 162, 284, 'trou')
L.add('tole_rouillee', [(-60, -4, 214), (20, -4, 214), (34, -38, 92), (-74, -38, 92)], [(0, 1, 2, 3), (3, 2, 1, 0)])
for a, b_ in (((-60, -4, 214), (-74, -38, 92)), ((20, -4, 214), (34, -38, 92))): L.barreau(a, b_, 7, 16, 'fer_noir', UY)
L.boite(-82, 42, -44, 0, 76, 94, 'fer_noir'); L.boite(-70, 30, -40, -4, 93, 99, 'trou')
for x in (-76, 36): L.boite(x-5, x+5, -40, -28, 0, 78, 'fonte', '-z')
L.rev([(20, -5), (20, 5)], (-20, -14, 336), UX, 'fonte', 12); L.boite(-28, -12, -12, 2, 326, 346, 'fer_noir')
L.cyl((-20, -32, 336), (-20, -30, 206), 1.8, 'fer_noir', 5); L.cyl((-20, -8, 334), (64, -12, 160), 1.8, 'fer_noir', 5); L.cyl((64, -12, 118), (64, -12, 162), 11, 'fonte', 10)
for k_ in range(7): L.boite(-62+k_*13, -52+k_*10, -38+(k_*7) % 20, -26+(k_*7) % 20, 96, 106+(k_*5) % 9, 'bitume')
L.col(-82, 42, -44, 0, 0, 100); L.fin()
L = Lot('Porte_cendres', MBd)
L.boite(264, 344, -7, 2, 24, 112, 'fonte'); L.boite(274, 334, -10, -6, 34, 102, 'fer_noir')
for z_ in (46, 90): L.boite(270, 300, -13, -9, z_-4, z_+4, 'acier')
L.cyl((318, -18, 58), (318, -18, 82), 2.4, 'laiton', 6); L.boite(315, 321, -18, -9, 56, 62, 'laiton'); L.boite(315, 321, -18, -9, 78, 84, 'laiton')
L.rivets([(x_, -8, z_) for x_ in (269, 339) for z_ in (30, 68, 106)], -UY, 3, 'bronze', True); L.fin()
compteur(MBd, -332, 140, .6, graine=21)
purge(MBd, 318, 330, 45, graine=22)
plaque_id((935, 1530-20, 312), (1, 0, 0), [('SOUTE 2', 7), ('CHARBON PESÉ', 5)], 70, 22)

MBa = pan((590, 1900, 0), (0, 1, 0)); h3 = baie(-160, 80, 130, 240, 'arc', 18); h4 = baie(180, 200, 100, 180, 'cintre')
mur(MBa, 680, BH, [h3, h4], 'brique', 36, pas=300.); vitrer(MBa, h3, 83, (3, 4), .8, .2); vitrer(MBa, h4, 84, (3, 3), .2, .2); corniche(MBa, 680, BH-42, 30, 50, 'brique', 'g', 100)
MBg = pan((250, 1528, 0), (-1, 0, 0)); h5 = baie_porte(60, 'P4', 'arc', fleche=20)
mur(MBg, 736, BH, [h5], 'brique', 36, pas=300.); porte(MBg, h5, 'fermee', 'peinture_rouge', graine=13, detail=0); corniche(MBg, 736, BH-42, 26, 50, 'brique', '', 120)
terrasse(250, 930, 1160, 1900, BH-6, 40, 'bitume', 'brique', 'zinc', 24, sauf='av g d ar')
haute_cheminee((740, 1690, 0), 1730, 82, 56, 250, n=18, graine=4)
citerne((420, 1400, BH-10), 90, 150, 90, graine=5)
bouquet_cheminees((480, 1760, BH-4), (300, 230, 380), 18, graine=7, fumee=1)
L = Lot('Soupapes_toit'); L.tube(coudes([V3((700, 1250, BH-10)), V3((700, 1250, BH+60)), V3((915, 1250, BH+60)), V3((946, 1170, 420)), V3((946, 1150, 420))], 24), 10, 'laine_laitier', 9); L.cyl((700, 1250, BH-8), (700, 1250, BH+8), 16, 'fonte', 10); L.fin()
# =========================================================== R. LA HALLE AUX RABOTS, la cour
halle(pan((-632, 910, 0)), 0, 608, 990, 540, 190, 'arc', murs='gda', vitre=True, debord=8, style='cendre', lanterneau=True, allumee=.4, graine=15)
mur(pan((-632, 912, 0)), 608, 540, [], 'brique', 30, pas=380.)
L = Lot('Tas_rubans')                                            # rubans de laiton sous le rabot, pesés au creuset
for i in range(3):
    x = -250+i*90; L.boite(x-34, x+34, 1780, 1860, 0, 48, 'tole_rouillee'); L.boite(x-36, x+36, 1778, 1862, 46, 52, 'fer_noir'); L.col(x-36, x+36, 1778, 1862, 0, 52)
    for k in range(13):
        a = rng.uniform(0, 6.3); c = V3((x+rng.uniform(-26, 26), 1820+rng.uniform(-30, 30), 50+rng.uniform(0, 14)))
        L.tube([c, c+V3((math.cos(a)*9, math.sin(a)*9, 4)), c+V3((math.cos(a+1.6)*11, math.sin(a+1.6)*11, -2))], 1.1, 'laiton' if k % 3 else 'cuivre', 4)
L.fin()
mur(pan((-40, 1938-24, 0), (0, 1, 0)), 580, 240, [baie_porte(-60, 'P4', 'droit')], 'brique', 24, pas=300., linteau='fer')
porte(pan((-40, 1914, 0), (0, 1, 0)), baie_porte(-60, 'P4', 'droit'), 'fermee', 'peinture_noire', graine=17, detail=0)
L = Lot('Ratelier_tubes')
for y in (1180, 1330):
    for x in (-270, 230): L.cyl((x, y, 0), (x, y, 300), 6, 'fonte', 8)
    L.barreau((-276, y, 300), (236, y, 300), 12, 14, 'fer_noir')
for i, (y, r, m) in enumerate(((1195, 12, 'laine_laitier'), (1240, 7, 'cuivre'), (1280, 9, 'tole_rouillee'))): L.cyl((-330, y, 309+r), (258, y, 309+r), r, m, 10)
L.fin()

# =========================================================== INTÉRIEUR DE LA HALLE
# plafond : fermes de fonte, suspensions
for y in (300, 620, 930):
    ferme((-396, y, 760), (416, y, 760), 190, 'fer_noir', 6)
    for x, s in ((-376, 1), (396, -1)):
        L = Lot('Corbeau'); L.boite(x-3, x+s*30, y-10, y+10, 742, 762, 'fonte'); L.barreau((x, y, 690), (x+s*28, y, 744), 8, 10, 'fonte', UY); L.fin()
for x, y in ((-200, 300), (180, 300), (-60, 620), (-200, 930), (220, 930)):
    suspension((x, y, 768), 360, 190 if y < 700 else 140, 9, 'atelier', 'peinture_verte' if x < 0 else 'email_blanc')

# -------------------------------------------------- bancs : une came vierge, un stylet, une assise
def banc(x, y, k):
    L = Lot('Pupitre')
    for s in (-1, 1):
        L.boite(x+s*44-4, x+s*44+4, y-22, y+22, 0, 6, 'fonte', '-z'); L.boite(x+s*44-3, x+s*44+3, y-4, y+4, 4, 85, 'fonte')
        L.barreau((x+s*44, y-2, 22), (x+s*44, y-66, 36), 4, 5, 'fonte', UZ)
    L.add('tole', [(x-52, y-24, 74), (x+52, y-24, 74), (x+52, y+20, 92), (x-52, y+20, 92)], [(0, 1, 2, 3), (3, 2, 1, 0)])
    L.barreau((x-52, y-25, 74), (x+52, y-25, 74), 4, 4, 'laiton')
    L.boite(x-52, x+52, y+18, y+30, 90, 93, 'laiton_mat')
    L.cyl((x+22, y+10, 84), (x+22, y+10, 104), 2, 'acier', 6); came_plate(L, (x+22, y+10, 110), 7, 5 if k % 3 else 1.2, 3, 'laiton' if k % 2 else 'cuivre', a0=k*1.7, n=14)
    L.tube([(x+40, y+16, 92), (x+40, y+14, 122), (x+28, y+9, 119)], 1, 'fer_noir', 4)
    L.boite(x-34, x-8, y-10, y+6, 80, 85, 'email_blanc')
    # siège à ressort
    L.cyl((x, y-70, 0), (x, y-70, 38), 4, 'fer_noir', 8); L.rev([(16, 0), (6, 6)], (x, y-70, 0), UZ, 'fonte', 10)
    for z in (38, 41.5, 45): L.rev([(8, -.8), (9.6, 0), (8, .8)], (x, y-70, z), UZ, 'acier', 10, False)
    L.rev([(17, 46), (19, 49), (17, 52)], (x, y-70, 0), UZ, 'laiton_mat' if k % 4 == 0 else 'tole', 14)
    L.col(x-52, x+52, y-24, y+30, 0, 92); L.col(x-18, x+18, y-88, y-52, 0, 52); L.fin()
    ancre('assise', (x, y-70, 52), (0, 1, 0))
k = 0
for x, yy in ((-308, (300, 490, 680)), (-176, (300, 490, 680)), (170, (390, 550, 710))):
    for y in yy:
        banc(x, y, k); k += 1
# -------------------------------------------------- la graveuse, derrière la grande baie de droite
def graveuse(px, y):
    L = Lot('Graveuse_bati')
    L.boite(px-52, px+44, y-42, y+46, 0, 9, 'fonte', '-z'); [L.boulon((px+a, y+b, 9), UZ, 3.4) for a in (-44, 36) for b in (-34, 38)]
    L.rev([(36, 8), (30, 16), (15, 44), (12, 100), (14, 130), (20, 146), (16, 152)], (px, y, 0), UZ, 'fonte', 18)
    for z in (48, 126): L.rev([(14.6, -2.4), (16.6, 0), (14.6, 2.4)], (px, y, z), UZ, 'laiton_mat', 18, False)
    for s in (-1, 1): L.boite(px-9, px+9, y+s*14-2, y+s*14+2, 148, 182, 'fonte')
    L.cyl((px, y-18, 168), (px, y+18, 168), 3.4, 'acier_poli', 8)
    # la table basse : maîtresse à 120, ébauches à 30 du pivot
    L.boite(px-156, px-6, y-26, y+42, 96, 104, 'peinture_verte'); L.boite(px-156, px-6, y-28, y-25, 98, 102, 'laiton')
    for x in (px-150, px-14): L.boite(x-4, x+4, y+30, y+40, 0, 98, 'fonte', '-z'); L.boite(x-10, x+10, y+22, y+48, 0, 5, 'fonte', '-z')
    for x in (px-120, px-30): L.boite(x-6, x+6, y+16, y+28, 104, 142, 'fonte'); L.rev([(8, -7), (8, 7)], (x, y+22, 134), UY, 'bronze', 10)
    # moteur de 0,4 kW et ses fils
    L.cyl((px-74, y+18, 70), (px-74, y+44, 70), 17, 'cuivre', 14); L.boite(px-86, px-62, y+20, y+42, 84, 98, 'fonte'); L.tube([(px-74, y+44, 70), (px-74, y+56, 60), (px-30, y+56, 4), (px+40, y+60, 4)], 1.6, 'bitume', 5)
    L.col(px-158, px+44, y-44, y+48, 0, 134); L.fin()
    ch = Lot('Graveuse_chaine'); ch.fin()
    chaine([V3((px-120, y+31, 134+6.2)), V3((px-30, y+31, 134+6.2)), V3((px-23.8, y+31, 134)), V3((px-30, y+31, 134-6.2)), V3((px-120, y+31, 134-6.2)), V3((px-126.2, y+31, 134))], 5.4, 1.8)
    M_ = Lot('Maitresse_atelier'); came_plate(M_, (px-120, y-4, 134), 8, 6, 4, 'bronze', a0=math.pi/2, n=24)
    M_.cyl((px-120, y-8, 134), (px-120, y+34, 134), 2.4, 'acier_poli', 8); M_.rev([(6, -2), (6, 2)], (px-120, y+31, 134), UY, 'acier', 12); M_.rev([(4.5, -5), (3, 0)], (px-120, y-6, 134), UY, 'laiton', 10)
    anime(M_.fin(), I, (px-120, y-4, 134), (0, 1, 0), 'tourne', .055, nom='maitresse_atelier')
    E_ = Lot('Ebauches'); E_.cyl((px-30, y-30, 134), (px-30, y+34, 134), 2.2, 'acier_poli', 8); E_.rev([(6, -2), (6, 2)], (px-30, y+31, 134), UY, 'acier', 12)
    for i in range(8): E_.cyl((px-30, y-27+i*5.4-1.3, 134), (px-30, y-27+i*5.4+1.3, 134), 6.6 if i < 7 else 7.4, 'laiton', 12)
    anime(E_.fin(), I, (px-30, y-8, 134), (0, 1, 0), 'tourne', .055, nom='ebauches')
    B_ = Lot('Graveuse_barre'); yb = y-4
    for a, b in ((-124, -76), (-76, -30), (-30, 0), (0, 36)):
        ha = float(np.interp(a, [-124, 0, 36], [9, 26, 16])); hb = float(np.interp(b, [-124, 0, 36], [9, 26, 16]))
        B_.barreau((px+a, yb, 162+ha), (px+b, yb, 162+hb), 6, 5, 'laiton', UZ); B_.barreau((px+a, yb, 162), (px+b, yb, 162), 6, 5, 'laiton', UZ)
        B_.barreau((px+a, yb, 162), (px+b, yb, 162+hb), 2.6, 2.6, 'peinture_rouge', UY); B_.barreau((px+b, yb, 162), (px+b, yb, 162+hb), 3, 3, 'acier', UY)
    B_.cyl((px-120, yb, 163), (px-120, yb, 147), 2.2, 'acier', 8); B_.rev([(3, -2.4), (4.4, 0), (3, 2.4)], (px-120, yb, 146.4), UY, 'acier_poli', 12)
    B_.boite(px-34, px-26, y-30, y+14, 154, 160, 'acier')
    for i in range(8): B_.rev([(.8, -2.4), (3, -1), (3, 1), (.8, 2.4)], (px-30, y-27+i*5.4, 143), UY, 'acier_poli', 10); B_.boite(px-31, px-29, y-28+i*5.4, y-26+i*5.4, 143, 156, 'fer_noir')
    B_.rev([(8, -7), (9.5, -4), (9.5, 4), (8, 7)], (px+30, yb, 166), UX, 'laiton', 14)
    anime(B_.fin(), I, (px, yb, 168), (0, 1, 0), 'bat', .016, .165, nom='barre_graveuse')
    R_ = Lot('Ratelier_maitresses')
    for x in (px-158, px+40): R_.boite(x-3, x+3, y+56, y+62, 0, 262, 'fonte', '-z'); R_.boite(x-9, x+9, y+46, y+72, 0, 5, 'fonte', '-z')
    for j, z in enumerate((186, 222, 258)):
        R_.cyl((px-158, y+59, z), (px+40, y+59, z), 2, 'fer_noir', 6)
        for i in range(6):
            u = px-138+i*31; came_geste(R_, (u, y+55, z-15), 13+(i*2+j) % 3*2.5, i+j*2, 3, ('bronze', 'acier', 'laiton', 'fer_noir', 'cuivre')[(i*2+j) % 5], 14); R_.cyl((u, y+55, z-4), (u, y+59, z+1), 1, 'laiton', 5)
    R_.col(px-162, px+44, y+50, y+66, 0, 262); R_.fin()
    lampe((px-60, y-60, 250), 70, (1., .74, .42), 4, d=(0, .35, -1), angle=110, groupe='atelier')
    A_ = Lot('Abat_graveuse'); A_.tube([(px-158, y+59, 258), (px-158, y+59, 272), (px-60, y-60, 272), (px-60, y-60, 262)], 1.6, 'fer_noir', 5); A_.rev([(6, 10), (24, -4), (25, -8)], (px-60, y-60, 256), UZ, 'peinture_verte', 14, False); A_.rev([(3, -8), (5, -2), (2, 3)], (px-60, y-60, 256), UZ, 'lampe', 8); A_.rev([(2, 2), (6, 8)], (px-60, y-60, 256), UZ, 'laiton', 8); A_.cyl((px-68, y-60, 263.4), (px-52, y-60, 263.4), 1.4, 'laiton', 6); A_.fin()
    # l'oeil à loupe sur son col : 2,8 m
    O_ = Lot('Oeil_loupe')
    pts = [V3((px+18, y+34, 100)), V3((px+22, y+38, 230)), V3((px-6, y+22, 278)), V3((px-34, y-18, 232))]
    O_.boite(px+4, px+28, y+28, y+44, 0, 102, 'fonte', '-z'); O_.tube([pts[0], pts[1], pts[2], pts[3]], 3.4, 'laiton', 8, bouts=True)
    for p in pts[1:3]: O_.rev([(6, -5), (6, 5)], p, UX, 'bronze', 10)
    d = (V3((px-30, y-12, 140))-pts[3]).normalized(); c = pts[3]
    O_.rev([(5, -8), (13, 0), (14, 14)], c, d, 'peinture_verte', 14, False); O_.rev([(2.6, 1), (4, 6), (1.5, 9)], c, d, 'lampe', 6)
    O_.rev([(9.5, 30), (10.8, 32), (9.5, 34)], c, d, 'laiton', 18, False); O_.rev([(9.6, 32), (.1, 32)], c, d, 'verre', 18, False)
    q = d.orthogonal().normalized()*10; O_.cyl(tuple(c+d*10+q), tuple(c+d*33+q), 1, 'laiton', 6)
    O_.fin()
    lampe(tuple(c+d*16), 60, (1., .8, .5), 4, d=tuple(d), angle=70, groupe='atelier')
graveuse(318, 170)
ancre('poste', (250, 92, 0), (0, 1, 0), metier='graveuse de cames')
ancre('interaction', (175, 90, 110), (0, -1, 0), action='regarder la graveuse')
plaque_id((290, 142.3, 96), (0, -1, 0), [('GRAVEUSE 3', 5), ('NE PAS TOUCHER : 560 TH', 3.6)], 60, 16)
# -------------------------------------------------- au fond : le mur des maîtresses, un crochet par geste
L = Lot('Mur_maitresses'); y = 1064.
L.boite(-330, 350, y-5, y+1, 120, 520, 'tole', '+y')
for j in range(6):
    z = 150+j*66
    L.boite(-334, 354, y-8, y-4, z+34, z+39, 'fer_noir')
    for i in range(11):
        x = -300+i*62
        L.cyl((x, y-4, z+30), (x, y-14, z+28), 1.2, 'laiton', 5)
        if (i*5+j*3) % 17 == 4: L.boite(x-9, x+9, y-8, y-4, z-6, z+10, 'email_blanc'); continue          # sortie du mur : plaque blanche
        came_geste(L, (x, y-10, z+2), 23+(i*7+j*3) % 4*2.5, i*5+j*7+(i*j) % 5, 4, ('bronze', 'acier', 'laiton', 'fer_noir', 'cuivre', 'bronze', 'laiton_mat')[(i*3+j*2) % 7], 16)
for x in (-332, 352): L.boite(x-6, x+6, y-10, y+1, 0, 530, 'fonte', '-z')
L.col(-336, 356, y-18, y+2, 0, 530); L.fin()
ancre('interaction', (-60, 1010, 130), (0, -1, 0), action='chercher un geste sur le mur')
# estrade du maître, roues de démonstration, manomètre ouvert, plaque de leçon
L = Lot('Estrade'); L.boite(-200, 200, 830, 1000, 0, 18, 'plaque_sol', '-z'); L.boite(-202, 202, 827, 832, 12, 19, 'laiton_mat'); L.col(-200, 200, 830, 1000, 0, 18)
L.pente((0, 796, 0), (0, 832, 18), 400)
for x in (-150, -20): L.boite(x-5, x+5, 950, 962, 18, 206, 'fonte'); L.boite(x-20, x+20, 938, 974, 18, 24, 'fonte')
L.barreau((-156, 956, 206), (-14, 956, 206), 9, 9, 'fer_noir'); L.boite(-160, -10, 954, 962, 150, 172, 'fonte')
L.fin()
D0 = base3((-116, 944, 161), UX, -UY)
roue('Demo_30', .8, 30, 5, D0, 'laiton', .06, trou=4, bras=5, moyeu=6, jante=4)
D1, ph = engrener(D0, .8, 30, 20, math.radians(8), 0.)
roue('Demo_20', .8, 20, 5, D1@Matrix.Rotation(ph, 4, 'Z'), 'cuivre', -.09, trou=3, bras=4, moyeu=4, jante=3)
L = Lot('Axes_demo')
for M_ in (D0, D1): p = M_.translation; L.cyl((p.x, 940, p.z), (p.x, 956, p.z), 2, 'acier_poli', 8)
L.fin()
L = Lot('Ardoise_maitre'); L.boite(40, 190, 984, 990, 80, 220, 'peinture_noire'); L.boite(36, 194, 982, 990, 218, 226, 'laiton_mat'); L.boite(36, 194, 982, 990, 74, 80, 'laiton_mat')
for x in (48, 180): L.boite(x-4, x+4, 988, 998, 18, 80, 'fer_noir')
came_plate(L, (90, 983, 165), 18, 16, 1.4, 'email_blanc', n=20); came_plate(L, (90, 982, 165), 13, 12, 1.6, 'peinture_noire', n=20)
for i in range(5): L.boite(126, 126+rng.uniform(26, 56), 982.6, 984, 196-i*24, 199-i*24, 'email_blanc')
L.col(36, 194, 982, 998, 18, 226); L.fin()
cadran(base3((40, 953, 130), UX, -UY), 13, 20, 16, 7, animer=(.6, .2))
L = Lot('Pied_mano'); L.cyl((40, 956, 18), (40, 956, 124), 3, 'cuivre', 8); L.rev([(12, 0), (4, 5)], (40, 956, 18), UZ, 'fonte', 10); L.boite(36, 44, 950, 958, 114, 132, 'fer_noir'); L.fin()
ancre('poste', (-60, 900, 18), (0, -1, 0), metier='maître')
# le long des murs : broches d'étude (cylindres de leçon), poêle à retour de vapeur
rayonnage(pan((-353, 800, 0), (1, 0, 0)), 0, 230, 220, 5, 40, graine=21)
M_ = pan((396, 600, 0), (-1, 0, 0))
L = Lot('Broches_etude', M_)
for j in range(4):
    z = 96+j*46
    L.boite(-150, 150, -16, 1, z-4, z, 'fer_noir')
    for i in range(12):
        u = -138+i*25
        if (i+j*5) % 9 == 3: L.cyl((u, -9, z), (u, -9, z+20), 1.2, 'acier', 5); continue
        L.cyl((u, -9, z), (u, -9, z+3), 7, 'fer_noir', 8); L.cyl((u, -9, z+3), (u, -9, z+27), 5.4, 'laiton' if (i+j) % 3 else 'cuivre', 10); L.cyl((u, -9, z+27), (u, -9, z+32), 2.6, 'acier_poli', 6); L.boite(u-4, u+4, -15.6, -14, z+8, z+14, 'email_blanc')
for u in (-152, 152): L.boite(u-3, u+3, -18, 1, 0, 290, 'fonte', '-z')
L.col(-156, 156, -20, 0, 0, 292); L.fin()
affiche(M_, -250, 140, 'ens_controle_plombs', 70, graine=13, y=0)
affiche(M_, 250, 150, 'ref_greffe', 60, graine=14, y=0)
L = Lot('Poele_vapeur')
for i in range(9): y = 430+i*16; L.cyl((-362, y, 12), (-362, y, 84), 6.4, 'fonte', 8); L.cyl((-362, y-8, 22), (-362, y+8, 22), 3, 'fonte', 6); L.cyl((-362, y-8, 74), (-362, y+8, 74), 3, 'fonte', 6)
L.tube([(-362, 430, 22), (-362, 408, 22), (-362, 408, 2)], 2.6, 'cuivre', 6); L.tube([(-362, 558, 74), (-362, 582, 74), (-374, 582, 74)], 2.6, 'cuivre', 6); L.col(-374, -352, 420, 566, 0, 86); L.fin()
volant((-362, 582, 74), (1, 0, 0), 9, tige=14)
vapeur((-356, 408, 6), (.4, -.2, .2), .1, .08, .25, 'vapeur', .25)
ancre('porte', (-250, 1064, 0), (0, -1, 0), classe='P3', largeur=100, vers='interieur') if False else None
for i, (x, y) in enumerate(((0, 90), (0, 420), (0, 760), (240, 560))):
    ancre('chemin', (x, y, 0), (0, 1, 0), id='ec%d' % i, liens=('ec1', 'ec0,ec2,ec3', 'ec1', 'ec1')[i])

# =========================================================== usure : suie et cendre sur les horizontales
for x0, x1, y0, y1, z in ((-912, -860, -46, -14, .2), (380, 470, -40, -12, .2), (-396, -340, 960, 1040, .6), (260, 420, 1360, 1460, BH-5), (560, 700, 460, 640, EH-3)):
    depot(x0, x1, y0, y1, z, 5, 'cendre', int(abs(x0)))

if os.environ.get('BORNES'):
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT'):
            P = [o.matrix_world@V3(c) for c in o.bound_box]; y0 = min(p.y for p in P); y1 = max(p.y for p in P); z1 = max(p.z for p in P); x0 = min(p.x for p in P); x1 = max(p.x for p in P)
            if y0 < -100 or y1 > 1945 or x0 < -965 or x1 > 965: print('BORNE', o.name, round(x0), round(x1), round(y0), round(y1), round(z1), o.type)
exporter(dict(titre='École de cames', resume='Halle à pignon couronnée d\'une came maîtresse, tour de sonnerie, salle visitable avec graveuse et mur des maîtresses', fiche='docs/travail/apprentissage.md'), taille=(1920, 1940, 1800))
