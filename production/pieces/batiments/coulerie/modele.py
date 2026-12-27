"""Coulerie de quartier des Trois-Marteaux (VIL-INT-COUL en petit) : 24 x 19,4 x 21,6 m.
Trois corps composés : la nef de coulée à pignon à gradins et grande arche (ouest), la tour des caractères et de la soufflerie (est),
la rotonde octogonale du four avec sa haute cheminée (arrière), l'aile de refonte à sheds et la cour à coke.
La vapeur : conduite du trottoir (angle de la tour) -> cylindre de la machine à volant (baie vitrée) -> colonne d'échappement.
Le vent : soufflerie de la tour -> porte-vent sous le plafond -> foyers du four. La fumée : carneaux -> colonne -> cheminée.
L'effort : potence et pont roulant ; l'arbre de transmission du mur ouest mène le pont.
La refonte : cubilot sur consoles au pignon (vent pris à la soufflerie de la tour, métal renvoyé dans la nef) ; poche à bascule à volant et engrenages."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('coulerie', 'batiment')
V = lambda *a: V3(a)
def bride(p, d, r, mat='fonte'):
    L = Lot('Bride_l'); A = repere(p, d); L.rev([(r-.8, -2.6), (r+4.5, -2.6), (r+4.5, -.4), (r+1, 0), (r+4.5, .4), (r+4.5, 2.6), (r-.8, 2.6)], p, d, mat, 10, False)
    for t in np.arange(6)*math.pi/3: L.boulon(A@V3(((r+2.8)*math.cos(t), (r+2.8)*math.sin(t), 2.6)), V3(d).normalized(), 1.1, 'acier')
    L.fin()
def P2(Mx, *p): return Mx@V3(p)

CX, CY, RR = -400., 1450., 470.          # rotonde : centre, rayon inscrit

# ================= sols =================
S = Lot('Sols')
for x0, x1, y0, y1, m in ((-1200, 400, 0, 1000, 'plaque_sol'), (-870, 70, 1000, 1925, 'pave'), (400, 1200, 0, 1925, 'pierre'), (-1200, -870, 1000, 1925, 'pave'), (70, 400, 1000, 1925, 'pave')):
    S.boite(x0, x1, y0, y1, -6, .4, m, '-z', col=True)
# seuil de l'arche : dalle de fonte striée et cornière polie par les roues
S.boite(-920, -20, -22, 30, -6, 1.6, 'fonte', '-z', col=True); S.boite(-920, -20, -25, -20, -2, 2.4, 'acier_poli', '-z')
for x in np.arange(-890, -40, 26): S.boite(x, x+9, -16, 24, 1.4, 2.4, 'fer_noir', '-z')
# rails de chariot qui sortent sur la rue et s'enfoncent vers le four
for x in (-512, -448): S.boite(x-2.5, x+2.5, -22, 1210, .2, 3.2, 'acier_poli', '-z')
for y in range(60, 1200, 96): S.boite(-528, -432, y-6, y+6, -1, 1.2, 'fer_noir', '-z')
_R = (RR-30)/math.cos(math.pi/8)
S.prisme([(CX+_R*math.cos(math.pi/8+k*math.pi/4), CY+_R*math.sin(math.pi/8+k*math.pi/4)) for k in range(8)], .9, 'brique_vernissee')
S.fin()

# ================= corps 1 : la nef de coulée =================
F = pan((-400, 0, 0))                     # x local = x monde + 400
arche = baie(-70, 0, 880, 740, 'cintre', passe=True)
porte_ = baie_porte(530, 'P3', 'arc', 0, 70)
guichet = baie(693, 112, 92, 108, 'arc', fleche=18)
mur(F, 1600, 840, [arche, porte_, guichet], suie=.35, interieur='brique_vernissee', chants='gh')
porte(F, porte_, etat='ouverte', mat='peinture_verte', matricule='VI 4017', graine=2)
corniche(F, 1600, 780, sail=26, h=60, genre='brique', onglets='g', pas=96)
soubassement(F, 1600, 95, 7, 'pierre', [arche, porte_], onglets='g', col=False)
for x in (-800+24, -545, 390, 776):
    pilastre(F, x, 0, 780, l=52 if x != 390 else 40, sail=16 if x != 390 else 11)
fronton(F, 0, 1600, 840, 310, 'pas', 'brique', 'pierre', oculus=0)

# fer autour de la grande arche : arc de fonte boulonné, rail et vantaux rabattus
A = Lot('Arche_fer', F)
r = 440; zc = 300
for k in range(2):
    pts = [(-70+(r-8-k*4)*math.cos(t), -6+k*9, zc+(r-8-k*4)*math.sin(t)) for t in np.linspace(0, math.pi, 36)]
    A.tube([(-70+r-8-k*4, -6+k*9, 6)]+pts+[(-70-r+8+k*4, -6+k*9, 6)], 7 if not k else 4, 'fonte' if not k else 'fer_noir', 8, bouts=True)
for t in np.linspace(0, math.pi, 17): A.boulon((-70+(r-8)*math.cos(t), -13, zc+(r-8)*math.sin(t)), -UY, 2.6, 'laiton' if abs(t-math.pi/2) < .06 else 'acier')
for x in (-70-432, -70+432):
    for z in range(30, 300, 46): A.boulon((x, -13, z), -UY, 2.6, 'acier')
# entrait de fer au droit de la naissance, avec plaques d'ancrage
A.barreau((-510, 12, zc+52), (370, 12, zc+52), 8, 10, 'fer_noir'); 
for x in (-510, 370): A.bosse(x-18, x+18, zc+30, zc+76, 4, 'fonte', 1.6, -4)
A.barreau((-70, 12, zc+52), (-70, 12, 740), 6, 6, 'fer_noir')
A.fin()

# vantaux de fer coulissants, ouverts contre la face intérieure
D = Lot('Vantaux_arche')
for x0, x1 in ((-1150, -925), (-10, 30)):
    D.boite(x0, x1, 46, 58, 8, 560, 'tole', col=True)
    for z in (30, 210, 390, 540): D.boite(x0, x1, 42, 46, z-6, z+6, 'fer_noir'); D.couture((x0+8, 42.6, z), (x1-8, 42.6, z), 26, 1.8, 'bronze')
D.boite(-1160, 40, 52, 62, 566, 578, 'fer_noir')
for x in (-1100, -960, -40, 10): D.cyl((x, 44, 578), (x, 60, 578), 9, 'acier', 10); D.boite(x-3, x+3, 48, 56, 556, 580, 'fonte')
for x in (-1140, -950, -30, 20): D.boite(x-4, x+4, 34, 54, 556, 580, 'fonte')
D.boite(-1060, -1020, 34, 47, 100, 118, 'laiton_mat'); D.fin()

# guérite du compte derrière le guichet, à droite de la porte
G = Lot('Guerite_compte')
G.boite(240, 392, 40, 205, 0, 4, 'fonte', col=False)
for x in (240, 392): [G.boite(x-2.5, x+2.5, y-2.5, y+2.5, 0, 235, 'fer_noir') for y in (40, 203)]
G.boite(236, 244, 42, 201, 4, 100, 'tole', col=True); G.boite(244, 390, 199, 205, 4, 100, 'tole', col=True)
G.boite(236, 396, 40, 209, 232, 240, 'zinc'); G.boite(240, 392, 43, 201, 225, 231, 'tole')
for y in range(60, 200, 26): G.boite(236, 241, y, y+17, 118, 180, 'vitre_sale')
for z in (100, 116, 182, 225): G.boite(235, 243, 40, 205, z-3, z+3, 'fer_noir')
# casiers de caractères d'acier, le zéro creusé
for i in range(6):
    for j in range(5):
        x = 360-j*17; z = 128+i*15; G.boite(x-7, x+7, 186, 199, z, z+12, 'fer_noir', '-y'); 
        if (i, j) != (3, 2): G.boite(x-4, x+4, 186, 191, z+2, z+10, 'acier_poli')
G.boite(252, 388, 46, 72, 96, 108, 'zinc'); G.boite(290, 350, -20, 46, 106, 110, 'laiton_mat'); G.boite(292, 348, -24, -20, 102, 118, 'laiton')
for k in range(4): G.boite(300+k*11, 306+k*11, -8, 6, 109, 118, 'acier_poli')
G.boite(294, 346, 60, 86, 108, 114, 'fer_blanc'); G.cyl((266, 80, 100), (266, 80, 130), 3, 'acier'); G.rev([(9, 0), (9, 6), (3, 10), (3, 24)], (266, 80, 130), UZ, 'laiton', 10)
G.fin(); lampe((300, 120, 210), 45, portee=5, groupe='atelier')
# casque de la grille du guichet
Gr = Lot('Grille_guichet', F)
for x in np.arange(651, 740, 13): Gr.cyl((x, -2, 116), (x, -2, 214), 1.4, 'laiton_mat', 6)
Gr.boite(640, 746, -10, 6, 104, 112, 'laiton'); Gr.boite(646, 740, -22, -8, 101, 105, 'zinc'); Gr.fin()
ancre('interaction', (293, -24, 108), (0, -1, 0), action='consulter le registre de coulée')
ancre('poste', (316, 130, 0), (0, -1, 0), metier='compteur de coulée')

# mur ouest de la nef
FW = pan((-1200, 500, 0), (-1, 0, 0))     # x local = 500 - y monde
w1 = baie(280, 150, 170, 330, 'cintre'); w2 = baie(-300, 150, 170, 330, 'cintre'); w3 = baie(-20, 560, 130, 130, 'rond')
mur(FW, 1000, 800, [w1, w2, w3], suie=.25, interieur='brique_vernissee', chants='')
soubassement(FW, 1000, 95, 7, 'pierre', col=False, onglets='d'); bandeau(FW, 1000, 520, 'pierre', 'dents', [w3])
corniche(FW, 1000, 740, sail=24, h=60, genre='brique', onglets='d', pas=96)
fenetre(FW, w1, (3, 5), allumee=.9, usure=.2, graine=3, fond=False, ouvrant=1); fenetre(FW, w2, (3, 5), allumee=.9, usure=.3, graine=8, fond=False)
oeil_de_boeuf(FW, w3, graine=2, allumee=1.)
for x in (470, 115, -150, -470): pilastre(FW, x, 0, 740, l=46, sail=14)
train_mural(FW, -10, 270, dents=(16, 40, 20, 34), angles=(25., -40., 20.), tours=.35, m=2.)
descente(FW, 475, 0, 790, r=6, graine=4); compteur(FW, 155, 130, .7, graine=1)

# mur du fond de la nef : large passage vers la rotonde
FB = pan((-400, 1000, 0))
pa = baie(0, 0, 380, 540, 'cintre', passe=True)
mur(FB, 1600, 800, [pa], suie=.5, interieur='brique', chants='gdh')
# cloison est (tour) : avant et arrière
FT = pan((400, 380, 0), (-1, 0, 0)); ft = [baie(-170, 1110, 100, 200, 'cintre'), baie(150, 1150, 90, 150, 'cintre')]
mur(FT, 760, 1420, ft, suie=.2, chants='')
for i, b in enumerate(ft): fenetre(FT, b, (2, 3), allumee=.6, usure=.3, graine=45+i)
rapiecage(FT, 200, 900, 120, 80, graine=6)
mur(pan((400, 880, 0), (-1, 0, 0)), 240, 800, [], suie=.2, chants='')

# toit de la nef : deux pans de zinc, lanterneau d'aération, fermes apparentes
pan_zinc(pan((-1200, 500, 0), (-1, 0, 0)), 1000, 800, pente=18, z=800, debord=18, graine=2)
pan_zinc(pan((400, 500, 0), (1, 0, 0)), 1000, 800, pente=18, z=800, debord=0, graine=9)
for y in (250, 560, 870):
    ferme((-1164, y, 800), (396, y, 800), fleche=225, n=5)
    for s, x in ((1, -1164), (-1, 396)):
        K = Lot('Console_ferme'); K.barreau((x, y, 640), (x+s*110, y, 800), 8, 8, 'fonte'); K.boite(x-4 if s > 0 else x, x if s > 0 else x+4, y-10, y+10, 620, 800, 'fonte'); K.fin()
La = Lot('Lanterneau')
zr = 1040
for x in (-480, -320):
    for y in np.arange(180, 821, 160): La.boite(x-5, x+5, y-5, y+5, zr-60, zr+110, 'fer_noir')
    for z in np.arange(zr+10, zr+96, 22): La.boite(x-10, x+10, 175, 825, z, z+5, 'zinc', T=None)
for y in (178, 822):
    La.boite(-485, -315, y-3, y+3, zr-10, zr+110, 'tole')
for s in (-1, 1):
    La.add('zinc', [(-400+s*125, 160, zr+108), (-400+s*125, 840, zr+108), (-400, 840, zr+168), (-400, 160, zr+168)], [(0, 1, 2, 3)] if s > 0 else [(3, 2, 1, 0)])
La.cyl((-400, 155, zr+170), (-400, 845, zr+170), 6, 'laiton_mat', 8); La.fin()
vapeur((-400, 500, zr+130), (0, 0, 1), 1.2, .5, .7, 'vapeur')

# ================= corps 2 : la tour =================
T = pan((800, 0, 0))                      # x local = x monde - 800
vit = baie(-170, 70, 410, 355, 'arc', fleche=55, verre='verre')
h_porte = baie(0, 520, 180, 275, 'arc', fleche=30)
f_g = baie(-275, 540, 110, 205, 'cintre'); f_d = baie(255, 540, 110, 205, 'cintre')
tri = []
rz = baie(300, 190, 70, 120, 'cintre')
mur(T, 800, 1420, [vit, h_porte, f_g, f_d, rz]+tri, suie=.2, chants='gd')
fenetre(T, vit, (5, 3), allumee=0., usure=.1, graine=1, fond=False, forts=1, ouvrant=None)
loge(T, -170, 30, 430, 410, prof=240, y=34, puissance=190)
machine_a_volant(T, -96, 30, r=88, y=150, tours=.5, cote=-1, vapeur_=True)
for i, b in enumerate([f_g, f_d]+tri): fenetre(T, b, (2, 4), allumee=(.9 if i in (1, 3) else .35), usure=.25, graine=11+i)
fenetre(T, rz, (2, 2), allumee=0., usure=.6, graine=33)
# porte de chargement du premier étage : vantaux de tôle entrebâillés et seuil avec palan
porte_h = Lot('Porte_palan', T)
for s in (-1, 1):
    xa = 0 if s < 0 else 4; porte_h.boite(min(s*90, s*3), max(s*90, s*3), 4, 8, 522, 762, 'tole')
    for z in (550, 640, 730): porte_h.boite(min(s*92, s*4), max(s*92, s*4), 0, 4, z-4, z+4, 'fer_noir'); porte_h.couture((s*84, 4.3, z), (s*12, 4.3, z), 24, 1.6, 'bronze')
porte_h.boite(-100, 100, -44, 6, 508, 522, 'fonte'); porte_h.boite(-100, 100, -46, -42, 520, 524, 'acier_poli')
for x in (-78, 78): porte_h.barreau((x, -40, 508), (x, 2, 468), 6, 6, 'fer_noir')
porte_h.fin()
palan(T, 0, 835, sail=80, charge=240)
# la pièce qui monte : un demi-moule en fonte accroché au crochet
C = Lot('Moule_au_crochet', T)
C.boite(-42, 42, -70, -52, 500, 600, 'fonte'); C.boite(-34, 34, -72, -70, 508, 592, 'fer_noir')
for q in (-28, 28): C.barreau((0, -62, 640), (q, -62, 600), 3, 3, 'acier')
C.cyl((0, -62, 628), (0, -62, 650), 3, 'acier'); C.fin()

bow_fonte(T, 0, 880, l=400, h=290, sail=78, graine=6, allumee=.7, mat='fonte', dome=False)
bandeau(T, 800, 470, 'pierre', 'dents'); bandeau(T, 800, 860, 'pierre', 'larmier'); bandeau(T, 800, 1180, 'pierre', 'dents')
corniche(T, 800, 1360, sail=30, h=70, genre='brique', onglets='gd', pas=80)
soubassement(T, 800, 95, 7, 'pierre', [vit], onglets='d', col=False)
for x in (-376, 376): pilastre(T, x, 0, 1360, l=48, sail=14)
horloge_tambours(T, -130, 1275, valeur=130, rangs=3, r=33, l=30, tours=.012, couleur='email_blanc', puissance=60)

# côtés et dos de la tour
TE = pan((1200, 380, 0), (1, 0, 0))       # x local = y - 380
te = [baie(-190, 150, 90, 190, 'arc'), baie(150, 190, 100, 160, 'cintre'), baie(-160, 540, 110, 220, 'cintre'), baie(170, 600, 90, 90, 'rond'),
      baie(-40, 905, 120, 210, 'cintre'), baie(220, 905, 70, 170, 'cintre'), baie(-220, 1220, 90, 90, 'rond'), baie(120, 1215, 120, 110, 'arc')]
mur(TE, 760, 1420, te, suie=.3, chants='')
for i, b in enumerate(te):
    if b['genre'] == 'rond': oeil_de_boeuf(TE, b, graine=i, allumee=.5)
    elif i == 1: fenetre_muree(TE, b, graine=4)
    else: fenetre(TE, b, (2, 3), allumee=.35, usure=.4, graine=20+i)
bandeau(TE, 760, 470, 'pierre', 'dents'); bandeau(TE, 760, 860, 'pierre', 'larmier'); bandeau(TE, 760, 1180, 'pierre', 'dents'); corniche(TE, 760, 1360, sail=20, h=70, onglets='g', pas=80)
soubassement(TE, 760, 95, 5, 'pierre', col=False)
descente(TE, 355, 0, 1400, r=6, graine=7); gaine(TE, -320, 0, 1380, l=30, e=16, graine=2); rapiecage(TE, 60, 770, 90, 60, graine=5); rapiecage(TE, -110, 340, 70, 50, 'tole', graine=8)
TB = pan((800, 760, 0), (0, 1, 0))
mur(TB, 800, 1420, [baie(-200, 910, 120, 220, 'cintre'), baie(180, 1000, 90, 160, 'cintre')], suie=.4, chants='')
for i, b in enumerate([baie(-200, 910, 120, 220, 'cintre'), baie(180, 1000, 90, 160, 'cintre')]): fenetre(TB, b, (2, 3), allumee=.5, graine=40+i)
corniche(TB, 800, 1360, sail=20, h=70, pas=80)

# toit de la tour : terrasse, citerne, ventilateur, souche, cage d'escalier
terrasse(400, 1200, 0, 760, 1420, acrotere=50)
citerne((690, 430, 1420), 140, 170, 110, graine=4)
ventilateur((1085, 140, 1420), 40, 110, (0, -1, 0))
souche((1050, 610, 1420), 150, 70, 200, 3, graine=3, fumee=1)
Cg = Lot('Campanile')
for x in (430, 590):
    for y in (60, 190): Cg.barreau((x, y, 1420), (x+(510-x)*.3, y+(125-y)*.3, 1770), 9, 9, 'fer_noir')
for z in (1540, 1660):
    k = (z-1420)/350*.3; Cg.trajet([(430+80*k, 60+65*k, z), (590-80*k, 60+65*k, z), (590-80*k, 190-65*k, z), (430+80*k, 190-65*k, z), (430+80*k, 60+65*k, z)], [(-3, -3), (3, -3), (3, 3), (-3, 3)], 'fonte', False, False)
Cg.boite(448, 572, 84, 166, 1762, 1774, 'fonte')
Cg.rev([(96, 1772), (60, 1808), (14, 1880), (5, 1884)], (510, 125, 0), UZ, 'zinc', 4)
Cg.cyl((510, 125, 1880), (510, 125, 1940), 2.4, 'laiton'); Cg.rev([(2, -8), (9, 0), (2, 8)], (510, 125, 1920), UZ, 'laiton', 8)
Cg.rev([(8, 110), (22, 102), (30, 66), (34, 30), (50, 4), (46, 0), (34, 18)], (510, 125, 1620), UZ, 'bronze', 18); Cg.cyl((510, 125, 1722), (510, 125, 1764), 4, 'acier'); Cg.cyl((510, 125, 1718), (510, 125, 1628), 2.4, 'acier'); Cg.rev([(8, -7), (8, 7)], (510, 125, 1628), UZ, 'fer_noir', 8)
# marteau à came qui frappe toutes les douze minutes
Cg.barreau((566, 125, 1622), (566, 125, 1668), 7, 7, 'fer_noir'); Cg.boite(544, 566, 113, 137, 1660, 1676, 'fer_noir'); Cg.rev([(16, -5), (16, 5)], (566, 125, 1600), UY, 'laiton_mat', 12); Cg.boite(563, 569, 121, 129, 1590, 1622, 'acier')
Cg.boite(446, 574, 119, 131, 1594, 1606, 'fer_noir'); Cg.col(430, 590, 60, 190, 1420, 1770); Cg.fin()
# trop-plein de la citerne vers la descente
conduite([(830, 430, 1505), (1180, 430, 1505), (1180, 700, 1505), (1180, 735, 1430)], 6, 'cuivre', coude=14, ecrous=False)

# ================= vapeur : de la conduite au volant puis à l'échappement =================
conduite([(415, -16, -4), (415, -16, 455), (600, -16, 455), (600, 32, 455)], 9, 'cuivre', coude=20, ecrous=False)
for z in (90, 260, 400): bride((415, -16, z), (0, 0, 1), 9)
volant((415, -28, 150), (0, -1, 0), 16, 'peinture_rouge', tige=12)
robinet((415, -16, 310), (0, 0, 1), (1, 0, 0), 9)
cadran(base3((448, -20, 310), UX, -UY), 14, 16, 12, 9.4, animer=(.05, 2.6))
conduite([(424, -16, 310), (448, -16, 310)], 2, 'cuivre')
echappement(T, 355, 610, 1600, r=14, sail=14, soupape=True)
conduite([(755, 40, 190), (755, -10, 190), (755, -10, 640), (1100, -10, 640), (1150, -14, 640)], 8, 'fer_noir', coude=20, ecrous=False)

# ================= corps 3 : la rotonde du four =================
def angle_face(k): return math.radians(45*k)
HR = 940.; a_ = 2*RR*math.tan(math.pi/8)
for k in (0, 1, 2, 3, 4, 5, 7):
    t = angle_face(k); n = (math.cos(t), math.sin(t), 0); M = pan((CX+RR*n[0], CY+RR*n[1], 0), n)
    bs = [] if k in (5, 7) else [baie(0, 520, 130, 270, 'cintre')]
    if k == 0: bs = [baie(0, 600, 110, 210, 'cintre')]
    mur(M, a_+6, HR, bs, suie=.55 if k in (2, 3) else .3, interieur='brique', chants='')
    for b in bs: fenetre(M, b, (3, 4), allumee=1., usure=.2, graine=50+k, fond=False)
    bandeau(M, a_+8, 450, 'pierre', 'dents'); corniche(M, a_+12, HR-64, sail=24, h=64, pas=62)
    pilastre(M, -a_/2+22, 0, HR-64, l=34, sail=10, base=True, chapiteau=True, table=False)
    Q = Lot('Cercle_fer', M); Q.boite(-a_/2-2, a_/2+2, -5, 1, 820, 832, 'fer_noir', '+y'); Q.couture((-a_/2+16, -5, 826), (a_/2-16, -5, 826), 36, 2.2, 'bronze'); Q.fin()
# toit : cône à huit pans à joints debout, lanternon de tirage
Rv = RR/math.cos(math.pi/8)
M8 = Matrix.Translation((CX, CY, 0))@Matrix.Rotation(math.pi/8, 4, 'Z')
tour('Toit_rotonde', [(Rv+34, HR-2), (Rv+34, HR+6), (230, HR+250), (215, HR+262)], M8, 'zinc', 8)
R = Lot('Aretiers')
for k in range(8):
    t = math.pi/8+k*math.pi/4; u = V(math.cos(t), math.sin(t), 0); p0 = V(CX, CY, 0)+u*(Rv+36)+UZ*(HR+8); p1 = V(CX, CY, 0)+u*225+UZ*(HR+260)
    R.tube([p0, p1], 7, 'cuivre' if k % 3 else 'laiton_mat', 6, bouts=True)
    for j in (-1, 1):
        tt = t+j*math.pi/8*.5; v = V(math.cos(tt), math.sin(tt), 0); R.tube([V(CX, CY, 0)+v*(Rv*math.cos(math.pi/8)*1.02/math.cos(math.pi/16))+UZ*(HR+9), V(CX, CY, 0)+v*225+UZ*(HR+260)], 2.6, 'zinc', 4)
R.rev([(222, HR+246), (222, HR+266), (196, HR+270)], (CX, CY, 0), UZ, 'fonte', 16, False)
for k in range(16):
    t = k*math.pi/8; R.boite(-5, 5, -214, -204, HR+256, HR+370, 'fer_noir', T=Matrix.Translation((CX, CY, 0))@Matrix.Rotation(t, 4, 'Z'))
for z in (HR+292, HR+322): R.rev([(206, z), (222, z+7), (204, z+12)], (CX, CY, 0), UZ, 'zinc', 16, False)
R.rev([(235, HR+362), (235, HR+372), (110, HR+426), (102, HR+430)], (CX, CY, 0), UZ, 'zinc', 16, False); R.fin()
haute_cheminee((CX, CY, HR+350), h=880, r0=82, r1=60, socle=150, n=12, graine=5, echelle_=True)
vapeur((CX+160, CY, HR+320), (1, 0, .4), .7, .4, .6, 'vapeur', rythme=.09)
# échelle extérieure de la rotonde et passerelle de ramonage
echelle(pan((CX+RR, CY+80, 0), (1, 0, 0)), 0, 250, 930, larg=42)

# ================= intérieur de la rotonde : colonne, four à creusets, potence =================
Co = Lot('Colonne_cheminee')
Co.rev([(72, 0), (72, 24), (58, 30), (58, 62), (45, 70), (45, 300), (58, 306), (58, 326), (45, 332), (45, 640), (56, 646), (56, 664), (45, 670), (45, HR+260)], (CX, CY, 0), UZ, 'fonte', 20)
Co.rev([(46, 330), (46, 470)], (CX, CY, 0), UZ, 'peinture_bleue', 20, False)
for z in (306, 664): [Co.boulon((CX+58*math.cos(t), CY+58*math.sin(t), z+10), (math.cos(t), math.sin(t), 0), 3, 'acier') for t in np.arange(12)*math.pi/6]
Co.col(CX-46, CX+46, CY-46, CY+46, 0, HR+200); Co.fin()
# massif des creusets : quatre puits autour de la colonne
Fo = Lot('Four_creusets')
Fo.rev([(176, 0), (176, 12), (170, 16), (170, 62), (176, 66), (176, 74), (0, 74)], (CX, CY, 0), UZ, 'refractaire', 24)
for z in (22, 56): Fo.rev([(171, z), (174, z+4), (171, z+8)], (CX, CY, 0), UZ, 'fer_noir', 24, False)
for k, ouvert in enumerate((True, False, True, False)):
    t = math.pi/4+k*math.pi/2; c = V(CX+112*math.cos(t), CY+112*math.sin(t), 74); u = V(math.cos(t), math.sin(t), 0); s = V(-u.y, u.x, 0)
    Fo.rev([(40, 0), (40, 6), (32, 8), (32, 0)], c, UZ, 'fonte', 16, False)
    Fo.rev([(31, 1), (.1, 1)], c, UZ, 'braise' if ouvert else 'trou', 14, False)
    if ouvert:
        # couvercle levé sur son levier à contrepoids
        piv_ = c+u*46+UZ*12; Fo.rev([(34, -5), (34, 3), (10, 9), (10, 14)], piv_+u*26+UZ*34, (u*.85+UZ*.52), 'refractaire', 14); Fo.barreau(piv_-u*48+UZ*6, piv_+u*28+UZ*36, 8, 5, 'fer_noir'); Fo.boite(-11, 11, -11, 11, -11, 11, 'fonte', T=Matrix.Translation(piv_-u*48+UZ*4)); Fo.cyl(piv_-s*13+UZ*25, piv_+s*13+UZ*25, 4, 'acier'); Fo.barreau(V(piv_.x, piv_.y, 72), piv_+UZ*25, 9, 9, 'fonte')
    else:
        Fo.rev([(36, 4), (36, 14), (22, 20), (9, 22), (9, 30), (3, 30)], c, UZ, 'refractaire', 14); Fo.barreau(c+u*24+UZ*20, c+u*72+UZ*20, 6, 4, 'fer_noir')
    for q in range(5): e = c+u*(36+q*3)+s*(math.sin(q*2.3)*18); Fo.rev([(3.4-q*.4, 0), (1.4, 2.6)], e, UZ, 'laiton', 6)
    if ouvert: vapeur(c+UZ*14, (0, 0, 1), .6, .2, .9, 'braises'); vapeur(c+UZ*30, (0, 0, 1), .5, .3, .5, 'chaleur')
for k in range(8):
    t = k*math.pi/4; Fo.boite(-20, 20, -182, -176, 24, 52, 'fonte', T=Matrix.Translation((CX, CY, 0))@Matrix.Rotation(t, 4, 'Z')); 
    for q in (-10, 0, 10): Fo.boite(q-2.6, q+2.6, -184, -182, 28, 48, 'braise' if k % 3 else 'trou', T=Matrix.Translation((CX, CY, 0))@Matrix.Rotation(t, 4, 'Z'))
Fo.fin()
boite_col((CX, CY, 37), (260, 330, 74)); boite_col((CX, CY, 37), (330, 260, 74))
lampe((CX-60, CY-140, 150), 700, (1., .48, .14), 9, groupe='forge', ombre=True); lampe((CX+90, CY+80, 210), 260, (1., .55, .2), 7, groupe='forge')
ancre('poste', (CX-230, CY-70, 0), (1, .3, 0), metier='mouleur au creuset'); ancre('interaction', (CX, CY-176, 76), (0, -1, 0), action='lever le couvercle du creuset')

# potence tournante sur collier à 3,2 m : bras en treillis, chariot, poche à couvercle, levier de versée
def bras_potence():
    L = Lot('Potence'); o = V(CX, CY, 0)
    L.rev([(44, 312), (66, 318), (66, 358), (62, 364), (44, 364)], o, UZ, 'bronze', 24, False)
    for t in np.arange(10)*math.pi/5: L.boulon((CX+66*math.cos(t), CY+66*math.sin(t), 338), (math.cos(t), math.sin(t), 0), 3, 'laiton')
    a = math.radians(248); u = V(math.cos(a), math.sin(a), 0); s = V(-u.y, u.x, 0); Ln = 300.
    for q in (-9, 9):
        L.barreau(o+u*62+s*q+UZ*358, o+u*Ln+s*q+UZ*358, 7, 8, 'fer_noir'); L.barreau(o+u*62+s*q+UZ*462, o+u*Ln+s*q+UZ*358, 6, 6, 'fer_noir')
        pts = [o+u*(62+(Ln-62)*i/7)+s*q+UZ*(358 if i % 2 == 0 else 358+104*(1-(i)/7)) for i in range(8)]
        for p0, p1 in zip(pts, pts[1:]): L.barreau(p0, p1, 3.4, 3.4, 'fonte')
    L.barreau(o+u*62+UZ*330, o+u*170+UZ*354, 10, 10, 'fonte')
    pc = o+u*265+UZ*352
    L.boite(-12, 12, -14, 14, -8, 8, 'peinture_rouge', T=base3(pc, u, UZ))
    for q in (-1, 1): L.rev([(7, -2), (8, 0), (7, 2)], pc+s*q*15+UZ*4, s*q, 'acier_poli', 10)
    for q in (-14, 14): L.tube([pc+s*q*.4-UZ*8, pc+s*q*.4-UZ*62], 1.1, 'acier', 4)
    # étrier, creuset graphite, couvercle de terre cerclé de fil, levier
    b = pc-UZ*132
    for q in (-1, 1): L.barreau(b+s*q*21+UZ*5, pc+s*q*7-UZ*60, 3.6, 2.4, 'acier'); L.cyl(b+s*q*17+UZ*5, b+s*q*26+UZ*5, 4, 'acier_poli', 8)
    L.barreau(pc-s*9-UZ*60, pc+s*9-UZ*60, 5, 5, 'acier')
    L.rev([(9, -22), (15, -20), (17, 14), (19, 18), (16, 18)], b, UZ, 'charbon', 18, False)
    L.rev([(17, 19), (19, 22), (14, 27), (5, 28), (4, 33)], b, UZ, 'refractaire', 14)
    L.rev([(19.4, 20), (19.4, 22)], b, UZ, 'acier', 14, False)
    L.cyl(b-s*2+UZ*5, b-s*92+UZ*-18, 2.4, 'fer_noir', 6); L.cyl(b-s*84+UZ*-16, b-s*100+UZ*-20, 3.6, 'laiton', 8)
    L.rev([(4, 0), (6, 6), (4, 8)], b+u*18+UZ*14, u+UZ*.4, 'braise', 8)
    return L.fin(), o, b+u*22+UZ*14
obj, o_, bec = bras_potence(); anime(obj, Matrix(), o_, (0, 0, 1), 'bat', .025, .55, nom='potence')
vapeur(bec, (0, 0, -1), .2, .05, .6, 'goutte'); lampe(bec+UZ*10, 120, (1., .7, .28), 5, groupe='forge')

# ================= les moules en forme de corps =================
CORPS = [(-30, 0), (-8, 0), (-8, 56), (-3, 68), (3, 68), (8, 56), (8, 0), (30, 0), (28, 62), (26, 96), (33, 124), (38, 128), (45, 70), (57, 70), (54, 130), (40, 142), (16, 146), (10, 150), (18, 158), (18, 180), (8, 189), (-8, 189), (-18, 180), (-18, 158), (-10, 150), (-16, 146), (-40, 142), (-54, 130), (-57, 70), (-45, 70), (-38, 128), (-33, 124), (-26, 96), (-28, 62)]
def coquille(nom, cen, u, etat):
    """demi-moule : plaque de fonte percée à la forme d'un corps, fond en retrait, nervure de bronze sur le plan de joint"""
    u = V(u[0], u[1], 0).normalized(); n = V(u.y, -u.x, 0); M = base3(cen, u, n); W = 140.; H = 212.
    ext = [(-W/2+10, 0), (W/2-10, 0), (W/2, 10), (W/2, H-24), (W/2-24, H), (-W/2+24, H), (-W/2, H-24), (-W/2, 10)]
    trou = [(x, y+10) for x, y in CORPS]
    plaque(nom+'_joint', [ext, trou[::-1]], 9, M@Matrix.Translation((0, 0, 3.5)), 'fonte', biseau=.6)
    L = Lot(nom+'_dos', M)
    fond_ = 'braise' if etat == 'chaud' else 'refractaire' if etat == 'vide' else 'laiton'
    L.boite(-W/2+10, W/2-10, 7, 195, -12, -7, fond_)
    for x in (-W/2+4, W/2-12): L.boite(x, x+8, 4, H-28, -18, -1, 'fonte')
    for y in (4, 100, H-12): L.boite(-W/2+4, W/2-4, y, y+9, -20, -8, 'fonte')
    L.tube([(x, y, 9) for x, y in trou], 1.7, 'laiton_mat' if etat != 'chaud' else 'laiton', 5, True)
    for x, y in ((-60, 16), (60, 16), (-60, 100), (60, 100), (-60, 180), (60, 180), (0, 204)): L.boulon((x, y, 9), UZ, 3.6, 'acier')
    for x, y in ((-62, 56), (62, 140)): L.cyl((x, y, 6), (x, y, 16), 4, 'acier_poli', 10)
    L.rev([(13, 0), (19, 14), (16, 16), (10, 6)], (0, H-2, -2), (0, 1, 0), 'refractaire', 12, False)
    L.fin()
def moule(nom, h, angle, etats, z=26, lacet=0.):
    """moule ouvert en deux : charnière verticale en h, deux coquilles en éventail vers l'avant"""
    R_ = Matrix.Rotation(math.radians(lacet), 3, 'Z'); h = V(*h, 0); a = math.radians(angle)
    u1 = R_@V(math.cos(a), math.sin(a), 0); u2 = R_@V(math.cos(a), -math.sin(a), 0)
    c1 = h-u1*78+UZ*z; c2 = h+u2*78+UZ*z
    coquille(nom+'_g', c1, u1, etats[0]); coquille(nom+'_d', c2, u2, etats[1])
    L = Lot(nom+'_chevalet')
    L.cyl(h+UZ*6, h+UZ*(z+205), 6, 'acier_poli', 10)
    for k in (z+28, z+110, z+182): L.rev([(10, -9), (10, 9)], h+UZ*k, UZ, 'bronze', 12)
    L.cyl(h+UZ*(z+205), h+UZ*(z+216), 9, 'laiton', 10)
    for c, u in ((c1, u1), (c2, u2)):
        n = V(u.y, -u.x, 0); base_ = V(c.x, c.y, 0)-n*26
        L.boite(-62, 62, -14, 14, 0, 10, 'fonte', T=base3(base_, u, UZ)); L.boite(-64, 64, -5, 5, z-8, z+1, 'acier', T=base3(V(c.x, c.y, 0)-n*6, u, UZ))
        for q in (-50, 50): L.barreau(base_+u*q+UZ*6, V(c.x, c.y, z-4)+u*q-n*8, 9, 9, 'fer_noir'); L.barreau(base_+u*q*1.05+UZ*8, V(c.x, c.y, z+120)+u*q-n*20, 5, 5, 'fer_noir')
        L.rev([(12, -2), (14, 0), (12, 2), (2, 2), (2, 9)], V(c.x, c.y, 16)-n*30, -n, 'peinture_rouge', 12)
    L.fin()
    for c, u in ((c1, u1), (c2, u2)):
        M = base3(V(c.x, c.y, 0), u, UZ); boite_col((0, 0, 120), (150, 34, 240), M)
    lampe(h-V(0, 70, 0)+UZ*150, 70, (1., .55, .22), 4, groupe='forge') if 'chaud' in etats else None
# enseigne du métier : un moule ouvert, le vide d'un corps, scellé dans le pignon
for nm, cx_, sg in (('Ens_g', -555, 1), ('Ens_d', -385, -1)):
    a = math.radians(11)*sg; coquille(nm, (cx_, -20, 862), (math.cos(a), math.sin(a), 0), 'chaud')
Es = Lot('Ferrure_enseigne'); Es.cyl((-470, -28, 850), (-470, -28, 1090), 6, 'acier_poli', 8); Es.cyl((-470, -28, 1090), (-470, -28, 1102), 9, 'laiton', 8)
for z in (868, 970, 1050): Es.boite(-476, -464, -32, 4, z-6, z+6, 'fonte')
Es.boite(-650, -290, -40, 4, 850, 862, 'fer_noir'); [Es.barreau((x, 0, 790), (x, -36, 852), 7, 7, 'fer_noir') for x in (-640, -300)]
Es.fin()
moule('Moule_rue', (-745, 420), 34, ('chaud', 'vide'), z=28)
moule('Moule_est', (-85, 540), 36, ('vide', 'vide'), z=28)
moule('Moule_rotonde', (CX-270, CY+190), 30, ('neuf', 'neuf'), z=20, lacet=36)
ancre('poste', (-745, 290, 0), (0, 1, 0), metier='mouleur'); ancre('poste', (-85, 400, 0), (0, 1, 0), metier='démouleur'); ancre('interaction', (-745, 340, 110), (0, -1, 0), action='examiner le moule de corps')
# vapeur du moule qui fume au décochage
vapeur((-800, 415, 190), (0, 0, 1), .8, .35, .7, 'vapeur')

# rayonnage de moules fermés et casiers contre le mur ouest (normale vers +x)
FI = pan((-1162, 0, 0), (1, 0, 0))        # x local = y monde
rayonnage(FI, 190, 210, 300, 5, 55, graine=3)
boite_col((-1135, 190, 140), (58, 210, 280))
Ca = Lot('Casiers_pieces')
for i in range(5):
    for j in range(7):
        y = 380+j*62; z = 20+i*52
        Ca.boite(-1166, -1112, y, y+58, z, z+3, 'fer_noir'); Ca.boite(-1166, -1112, y, y+2.4, z, z+52, 'fer_noir')
        if (i+j) % 3 == 0:                       # tête de rechange
            Ca.rev([(13, 0), (16, 6), (16, 30), (11, 38), (2, 40)], (-1135, y+30, z+2), UZ, 'laiton_mat' if j % 2 else 'fonte', 10); Ca.rev([(4.6, 0), (4.6, 3)], (-1119, y+30, z+25), UX, 'verre_ambre', 8)
        elif (i+2*j) % 5 == 1:                   # avant-bras couchés
            for q in (16, 36): Ca.cyl((-1158, y+q, z+9), (-1116, y+q, z+11), 6.5, 'peinture_verte' if (i+j) % 2 else 'tole', 10); Ca.cyl((-1116, y+q, z+11), (-1110, y+q, z+12), 4, 'acier_poli', 8)
        elif (i*j) % 4 == 1:
            Ca.boite(-1155, -1114, y+10, y+48, z+2, z+28, 'tole_rouillee'); Ca.boite(-1115, -1112, y+18, y+40, z+10, z+20, 'email_blanc')
        else:
            for q in (14, 30, 44): Ca.cyl((-1134, y+q, z+2), (-1134, y+q, z+24-q % 7), 5.4, 'bronze', 8)
    Ca.boite(-1112, -1108, 380, 814, z-1, z+3, 'laiton_mat')
Ca.boite(-1166, -1108, 812, 816, 0, 282, 'fer_noir'); Ca.col(-1163, -1106, 380, 816, 0, 285); Ca.fin()

# râtelier à pinces, écumoire, ringards sur le mur du fond
Ou = Lot('Outils')
for z in (110, 200): Ou.boite(-1130, -900, 994, 1002, z-4, z+4, 'fer_noir', col=False)
for i, x in enumerate(range(-1115, -910, 34)):
    h_ = 210+(i % 3)*22
    Ou.cyl((x, 990, 20), (x+(i % 2)*6, 992, h_), 2, 'fer_noir', 6); Ou.rev([(3.4, -12), (3.4, 6)], (x+(i % 2)*6, 992, h_), UZ, 'laiton_mat', 8)
    if i % 3 == 0: Ou.cyl((x-9, 990, 20), (x, 990, 56), 1.8, 'acier', 6); Ou.cyl((x+9, 990, 20), (x, 990, 56), 1.8, 'acier', 6)
    if i % 3 == 1: Ou.rev([(11, 0), (12, 5), (9, 6)], (x, 990, 18), UZ, 'acier', 10, False)
Ou.fin()
# fosse sèche : sable étuvé dans une cornière devant le moule
def fosse(cx, cy, w, d, g):
    L = Lot('Fosse_seche'); L.boite(cx-w/2, cx+w/2, cy-d/2, cy+d/2, 0, 4, 'cendre', '-z')
    for q in (-1, 1): L.boite(cx-w/2-5, cx+w/2+5, cy+q*d/2-4, cy+q*d/2+4, 0, 11, 'fonte', '-z'); L.boite(cx+q*w/2-4, cx+q*w/2+4, cy-d/2, cy+d/2, 0, 11, 'fonte', '-z')
    r_ = np.random.default_rng(g)
    for i in range(14): x, y = cx+r_.uniform(-.42, .42)*w, cy+r_.uniform(-.42, .42)*d; L.rev([(r_.uniform(5, 13), 3), (2, r_.uniform(5.5, 8))], (x, y, 0), UZ, 'laiton' if i % 4 == 0 else 'cendre', 7)
    L.fin()
fosse(-830, 310, 260, 120, 2); fosse(-80, 420, 250, 100, 5)
# râteau et balance à pièces
B = Lot('Balance')
B.boite(130, 210, 660, 740, 0, 60, 'fonte', col=True); B.boite(122, 218, 652, 748, 60, 68, 'plaque_sol'); B.cyl((170, 745, 60), (170, 745, 168), 5, 'fonte', 10)
B.cyl((126, 745, 168), (214, 745, 168), 2.6, 'laiton', 8); B.rev([(8, -6), (8, 6)], (196, 745, 168), UX, 'fonte', 10); B.rev([(13, -2), (13, 2)], (170, 741, 144), (0, -1, 0), 'email_blanc', 12); B.fin()
ancre('interaction', (170, 650, 66), (0, -1, 0), action='peser une pièce')

# lingotière, jets sciés, sacs et caisson
J = Lot('Lingotieres')
for k in range(4):
    x = -640+k*4; y = 790+k*34; J.boite(-660+k*3, -560, y, y+26, 0, 14, 'fer_noir', '-z'); J.boite(-652+k*3, -568, y+5, y+21, 12, 16, 'laiton' if k % 2 else 'braise')
for i in range(20): r_ = np.random.default_rng(i+3); p = V(-640+r_.uniform(-50, 40), 930+r_.uniform(-25, 25), 5+r_.uniform(0, 26)); J.cyl(p, p+V(r_.uniform(-25, 25), r_.uniform(-14, 14), r_.uniform(-4, 4)), r_.uniform(2.5, 4.5), 'laiton_mat', 7)
J.col(-690, -560, 895, 975, 0, 32); J.col(-660, -560, 790, 920, 0, 16); J.fin()

# ================= pont roulant : rails sur corbeaux, poutres, palan, grappe de corps =================
Ra = Lot('Rails_pont')
for x in (-1128, 362):
    Ra.boite(x-8, x+8, 70, 965, 540, 562, 'fer_noir'); Ra.boite(x-3, x+3, 70, 965, 561, 571, 'acier_poli')
    for y in (90, 340, 640, 940):
        wx = -1164 if x < 0 else 400; Ra.boite(min(wx-2 if x < 0 else wx+2, x+10*(1 if x < 0 else -1)), max(wx-2 if x < 0 else wx+2, x+10*(1 if x < 0 else -1)), y-8, y+8, 520, 541, 'fonte'); Ra.barreau((wx, y, 450), (x, y, 522), 10, 10, 'fonte'); Ra.boite(wx-5, wx+5, y-13, y+13, 432, 540, 'fonte')
Ra.fin()
def pont():
    L = Lot('Pont_roulant'); y0 = 430
    for y in (y0-26, y0+26):
        L.boite(-1140, 374, y-5, y+5, 571, 578, 'fer_noir'); L.boite(-1140, 374, y-5, y+5, 618, 625, 'fer_noir'); L.boite(-1140, 374, y-2, y+2, 578, 618, 'peinture_verte')
        L.couture((-1100, y-2.6, 598), (340, y-2.6, 598), 60, 2, 'bronze')
        for x in np.arange(-1100, 360, 146): L.boite(x-3, x+3, y-6, y+6, 578, 618, 'fer_noir')
    for x in (-1128, 362):
        L.boite(x-22, x+22, y0-52, y0+52, 569, 590, 'fonte')
        for y in (y0-38, y0+38): L.rev([(14, -11), (14, 11)], (x, y, 586), UX, 'acier', 14)
    cx = -240
    L.boite(cx-34, cx+34, y0-36, y0+36, 625, 642, 'peinture_rouge')
    for q in (-20, 20): L.rev([(12, -34), (12, 34)], (cx+q, y0, 640), UY, 'acier', 12)
    L.rev([(16, -13), (16, 13)], (cx, y0, 600), UY, 'fonte', 14); L.boite(cx-10, cx+10, y0-14, y0+14, 615, 627, 'fonte')
    for q in (-8, 8): L.tube([(cx+q, y0, 600), (cx+q, y0, 410)], 1.3, 'acier', 4)
    L.boite(cx-22, cx+22, y0-6, y0+6, 394, 412, 'fonte'); L.tube([(cx, y0, 394), (cx, y0, 378), (cx+9, y0, 368), (cx+2, y0, 358), (cx-8, y0, 366)], 2.4, 'acier', 6, bouts=True)
    # grappe de coulée : quatre bustes et membres sur leurs jets
    L.cyl((cx, y0, 372), (cx, y0, 300), 8, 'laiton', 12); L.cyl((cx-64, y0, 344), (cx+64, y0, 344), 4.6, 'laiton_mat', 8)
    for i, q in enumerate((-64, -22, 22, 64)):
        m = 'laiton' if i % 2 else 'laiton_mat'; x = cx+q
        L.cyl((x, y0, 344), (x, y0, 320), 3.4, m, 8); L.rev([(8, -6), (10, 0), (10, 10), (4, 14)], (x, y0, 310), UZ, m, 10)
        L.cyl((x, y0, 306), (x, y0, 252), 13, m, 12); L.cyl((x, y0, 252), (x, y0, 240), 7, m, 8)
        for s in (-1, 1): L.cyl((x+s*15, y0, 302), (x+s*21, y0+s*4, 252), 4.2, m, 8); L.cyl((x+s*6, y0, 240), (x+s*8, y0, 214), 5, m, 8)
    return L.fin()
anime(pont(), Matrix(), (-240, 430, 600), (0, 1, 0), 'glisse', 1/46., 190, nom='pont')
lampe((-240, 430, 300), 90, (1., .62, .24), 5, groupe='forge')
# arbre de transmission du pont, le long du mur ouest, mû par le train de la façade
def arbre_pont():
    L = Lot('Arbre_pont'); L.cyl((-1146, 70, 505), (-1146, 965, 505), 5, 'acier', 10)
    for y in (250, 700): L.rev([(22, -6), (22, 6)], (-1146, y, 505), UY, 'fonte', 16)
    for y in (500, 880): L.rev([(30, -5), (30, 5)], (-1146, y, 505), UY, 'laiton_mat', 16)
    return L.fin()
anime(arbre_pont(), Matrix(), (-1146, 0, 505), (0, 1, 0), 'tourne', .6, nom='arbre')
Pa = Lot('Paliers_pont')
for y in (110, 390, 620, 930): Pa.boite(-1163, -1139, y-8, y+8, 488, 500, 'fonte'); Pa.boite(-1154, -1138, y-9, y+9, 497, 516, 'bronze'); Pa.cyl((-1146, y, 514), (-1146, y, 524), 2.4, 'laiton', 6)
Pa.fin()
# chaîne de commande pendue du pont, à tirer : poignée de laiton
ch = Lot('Commande_pont'); ch.tube([(-1146, 300, 505), (-1100, 300, 505), (-1100, 300, 140)], 1.2, 'acier', 4); ch.rev([(5, -8), (5, 8)], (-1100, 300, 134), UZ, 'laiton', 8); ch.fin()
ancre('interaction', (-1085, 300, 132), (1, 0, 0), action='tirer la chaîne du pont roulant')

# ================= porte-vent et carneaux =================
conduite([(402, 160, 440), (360, 160, 440), (360, 1070, 440), (-90, 1070, 440), (-90, 1320, 440), (-250, 1360, 440), (-250, 1360, 80), (-290, 1400, 60)], 16, 'tole', coude=38, ecrous=False)
for p, d in (((360, 400, 440), UY), ((360, 800, 440), UY), ((200, 1070, 440), UX), ((-90, 1200, 440), UY), ((-250, 1360, 300), UZ)): bride(p, d, 16)
volant((-250, 1335, 190), (0, -1, 0), 17, 'peinture_rouge', tige=14)
# soufflerie dans la tour : coquille en escargot sur l'arbre du volant
Bl = Lot('Soufflerie'); Bl.rev([(70, -22), (76, -14), (76, 14), (70, 22)], (448, 205, 110), UX, 'peinture_noire', 20); Bl.rev([(22, 22), (18, 30)], (448, 205, 110), UX, 'laiton', 12); Bl.tube(coudes([(448, 205, 180), (448, 205, 440), (402, 160, 440)], 24), 16, 'tole', 9); Bl.boite(430, 470, 180, 230, 30, 60, 'fonte'); Bl.fin()

# ================= aile de refonte à sheds et porte des corps =================
AE = pan((1200, 1350, 0), (1, 0, 0))      # x local = y - 1350
ae = [baie(x, 190, 140, 220, 'arc') for x in (-420, -100, 250)]+[baie(490, 250, 80, 80, 'rond')]
mur(AE, 1180, 520, ae, suie=.4, chants='d')
for i, b in enumerate(ae):
    if b['genre'] == 'rond': oeil_de_boeuf(AE, b, allumee=.2, graine=i)
    else: fenetre(AE, b, (3, 3), allumee=.2 if i else .0, usure=.45, graine=60+i)
soubassement(AE, 1180, 80, 5, 'pierre', onglets='d', col=False); corniche(AE, 1180, 470, sail=20, h=50, pas=92)
for x in (-560, -260, 75, 390): pilastre(AE, x, 0, 470, l=40, sail=12)
descente(AE, -250, 0, 520, r=5.5, graine=2); rapiecage(AE, 90, 330, 110, 70, graine=1)
AN = pan((800, 1940, 0), (0, 1, 0))
pc_ = baie_porte(0, 'P4', 'arc'); an_ = [pc_, baie(-270, 170, 110, 170, 'arc'), baie(280, 170, 110, 170, 'arc')]
mur(AN, 800, 520, an_, suie=.3, chants='gd'); porte(AN, pc_, etat='fermee', mat='peinture_bleue', graine=4)
for b in an_[1:]: fenetre(AN, b, (2, 3), allumee=.1, usure=.5, graine=71)
corniche(AN, 800, 470, sail=20, h=50, onglets='gd', pas=92)
lampe((800, 1915, 330), 90, (.45, .62, 1.), 9, groupe='signal')
AW = pan((400, 1350, 0), (-1, 0, 0))
mur(AW, 1180, 520, [baie(-300, 0, 150, 300, 'arc', passe=True), baie(150, 210, 110, 160, 'cintre')], suie=.4, chants='')
corniche(AW, 1180, 470, sail=18, h=50, pas=92)
sheds(400, 1200, 760, 1940, 520, n=3, h=210, allumee=.55, graine=4)
Pf = Lot('Plafond_aile'); Pf.boite(404, 1196, 762, 1936, 505, 522, 'brique'); [Pf.boite(404, 1196, y-6, y+6, 494, 506, 'fer_noir') for y in (960, 1350, 1740)]; Pf.fin()
FS = pan((800, 776, 0), (0, -1, 0))
# refonte : convoyeur à rebut de la cour vers le four, godets
def rebut():
    L = Lot('Convoyeur'); a = V(330, 1780, 30); b = V(20, 1560, 470)
    for q in (-20, 20): L.barreau(a+V(0, q, 0), b+V(0, q, 0), 6, 10, 'fer_noir')
    for i in range(9):
        p = a.lerp(b, (i+.5)/9); L.boite(-14, 14, -17, 17, -3, 3, 'tole', T=Matrix.Translation(p+UZ*6))
        L.rev([(5, -16), (7, 0), (4, 14)], p+UZ*14, V(.2, 1, .1), 'laiton' if i % 3 else 'tole_rouillee', 8)
    for t in (.04, .96): p = a.lerp(b, t); L.rev([(16, -24), (16, 24)], p, UY, 'bronze', 14)
    for t in (.28, .62): p = a.lerp(b, t); L.barreau(V(p.x, p.y, 0), p-UZ*6, 10, 10, 'fonte')
    L.col(250, 340, 1755, 1805, 0, 120); L.fin()
rebut()
Cl = Lot('Trappe_rotonde'); Cl.boite(5, 45, 1520, 1600, 440, 500, 'fonte'); Cl.fin()

# ================= cour à coke (retrait ouest) =================
CW = pan((-1200, 1470, 0), (-1, 0, 0))    # x local = 1470 - y
mur(CW, 940, 310, [], suie=.2, chants='gdh'); bandeau(CW, 940, 290, 'pierre', 'larmier'); soubassement(CW, 940, 60, 5, 'pierre', col=False)
for x in (-440, -120, 440): pilastre(CW, x, 0, 290, l=40, sail=9)
CN = pan((-1035, 1940, 0), (0, 1, 0))
mur(CN, 330, 310, [], suie=.3, chants='gd'); bandeau(CN, 330, 290, 'pierre', 'larmier')
K = Lot('Coke')
for i, (y0, y1) in enumerate(((1360, 1560), (1580, 1780))):
    K.boite(-1164, -1050, y0-8, y0, 0, 90, 'tole', col=True); K.boite(-1164, -1050, y1, y1+8, 0, 90, 'tole', col=True)
    r_ = np.random.default_rng(i)
    for k in range(48): u = r_.random(); x = -1164+10+90*u; y = r_.uniform(y0+12, y1-12); z = r_.uniform(0, 75*(1-u*.6)); s = r_.uniform(9, 17); K.boite(x-s, x+s, y-s, y+s, max(z-s, 0), z+s*.7, 'charbon', T=Matrix.Translation((x, y, z))@Matrix.Rotation(r_.uniform(0, 1.6), 4, 'Z')@Matrix.Translation((-x, -y, -z)))
    K.col(-1164, -1050, y0, y1, 0, 70)
K.fin()
condenseur(pan((-1035, 1036, 0), (0, 1, 0)), 0, 0, 560, n=3, r=12, sail=24, graine=3)
conduite([(-1035, 1060, 534), (-1035, 1060, 620), (-920, 1060, 620), (-890, 1060, 620)], 7, 'cuivre', coude=16, ecrous=False)

# ================= ce qu'on touche à hauteur d'yeux, dehors =================
# le prix d'un corps : la plaque du jeu à droite de l'arche
affiche(F, 452, 128, 'tarif_dette_coulee', 92, y=0, cadre='fonte')
enseigne(F, 530, 372, 'ens_fonderie_porte', 190, feux=2)
affiche(F, -662, 150, 'cons_deux_coups', 62, y=0)
affiche(T, 260, 150, 'aff_seuil', 46, y=0)
boite_livrets(F, 610, 122)
applique(F, -640, 300, 'gaz', 100, 9); applique(F, 420, 292, 'col', 80, 7); applique(T, 80, 455, 'abat', 60, 6, sail=20)
banc_veine(F, 672, 120, veine=False) if False else None
plaque_id((1112, 0, 320), (0, -1, 0), [('COULERIE 4-17', 6.5), ('PROPRIÉTÉ DE LA FONDERIE', 3.6)], 70, 22)
# ferrure de la lanterne du seuil (posée par le jeu à x=-1060, z=220)
Fe = Lot('Ferrure_lanterne'); Fe.boite(-1076, -1044, -5, 4, 190, 270, 'fonte'); [Fe.boulon((-1060+dx, -5, z), -UY, 2.6, 'acier') for dx in (-9, 9) for z in (198, 262)]; Fe.fin()
# pilier ouest : compteur, bouche de purge, plaque de charge
compteur(F, -722, 135, .55, graine=5); bouche_purge(F, -728, 22, 'mur', .7)
# mur de la cour sur la chaussée : trappe à coke, porte de service, grille de tirage, rapiéçages
tr = Lot('Trappe_coke', CW); tr.boite(-330, -200, -10, 2, 80, 190, 'tole'); tr.boite(-340, -190, -12, 2, 190, 200, 'fer_noir'); tr.boite(-340, -190, -12, 2, 70, 80, 'fer_noir')
for x in (-314, -216): tr.boite(x-4, x+4, -13, -8, 84, 186, 'fer_noir'); tr.cyl((x, -14, 188), (x, -14, 196), 4, 'acier')
tr.boite(-278, -252, -16, -9, 124, 138, 'laiton'); tr.boite(-326, -204, -22, -8, 60, 72, 'fonte'); tr.couture((-322, -10.15, 100), (-208, -10.15, 100), 22, 1.8, 'bronze'); tr.fin()
pt = Lot('Porte_service', CW); pt.boite(250, 344, -6, 4, 2, 214, 'peinture_verte'); pt.boite(242, 352, -10, 4, 214, 228, 'fonte'); [pt.boite(248, 346, -9, -6, z-4, z+4, 'fer_noir') for z in (30, 112, 190)]; pt.boite(320, 328, -12, -6, 102, 122, 'laiton'); pt.boite(280, 312, -8, -6, 150, 176, 'trou'); [pt.cyl((x, -9, 150), (x, -9, 176), 1.2, 'fer_noir', 5) for x in (288, 296, 304)]; pt.fin()
gr = Lot('Grille_tirage', CW); gr.boite(-70, 20, -5, 3, 40, 108, 'trou'); gr.boite(-76, 26, -8, 3, 34, 40, 'fonte'); gr.boite(-76, 26, -8, 3, 108, 116, 'fonte'); [gr.boite(x, x+5, -9, -2, 40, 108, 'fonte') for x in range(-70, 20, 13)]; gr.fin()
descente(CW, -60, 0, 300, r=5.5, graine=11); rapiecage(CW, -390, 210, 80, 60, 'tole', graine=12); rapiecage(CW, 390, 150, 90, 70, graine=13)
applique(CW, 210, 250, 'abat', 60, 6)

# chasse-roues de l'arche, bouche de purge, cloche des douze minutes
chasse_roue((-938, -28, 0)); chasse_roue((0, -28, 0))
bouche_purge(T, -376, 22, 'mur', .9)
def cloche():
    L = Lot('Cloche', F); x = -740; z = 560
    L.boite(x-7, x+7, -46, 1, z+52, z+62, 'fer_noir'); L.barreau((x, 0, z+8), (x, -38, z+52), 6, 6, 'fer_noir')
    L.rev([(3, 48), (10, 44), (15, 28), (18, 8), (24, 0), (22, -2), (15, 6)], (x, -38, z), UZ, 'bronze', 18, False)
    L.cyl((x, -38, z+42), (x, -38, z+2), 1.4, 'acier', 6); L.rev([(4, -4), (4, 4)], (x, -38, z+2), UZ, 'fer_noir', 8)
    L.tube([(x, -38, z+2), (x+9, -20, z-200), (x+9, -6, z-383)], .9, 'mailles', 4); L.rev([(4, -10), (4, 8)], (x+9, -6, z-390), UZ, 'laiton', 8); L.fin()
cloche()
ancre('interaction', (-1131, -10, 172), (0, -1, 0), action='sonner les douze minutes')
ancre('interaction', (-52, -40, 150), (0, -1, 0), action='lire le prix d\'un corps')
ancre('porte', (-470, 0, 0), (0, -1, 0), classe='P5', largeur=880, vers='interieur')
ancre('assise', (-1125, -30, 48), (0, -1, 0))
Bc = Lot('Banc'); Bc.boite(-1170, -1080, -36, -4, 40, 48, 'fonte', col=True); [Bc.boite(x-4, x+4, -32, -8, 0, 40, 'fer_noir') for x in (-1160, -1090)]; Bc.boite(-1166, -1084, -40, -36, 46, 50, 'acier_poli'); Bc.fin()

# ================= le cubilot : fourneau de refonte adossé au pignon, sur consoles et colonne =================
def cubilot():
    X, Y, R_ = 235., -20., 72.
    o = V(X, Y, 0)
    L = Lot('Cubilot')
    L.rev([(14, 440), (30, 462), (R_, 540), (R_, 1330), (R_+8, 1342), (R_+8, 1356), (44, 1420), (40, 1430), (40, 1660), (48, 1668), (48, 1682), (34, 1682)], o, UZ, 'tole_rouillee', 16, False)
    for z in (544, 700, 880, 1040, 1180, 1322):
        L.rev([(R_-1, z-7), (R_+5, z-5), (R_+5, z+5), (R_-1, z+7)], o, UZ, 'fer_noir', 14, False)
        for t in np.linspace(math.pi*1.05, math.pi*1.95, 4): L.boulon((X+(R_+5)*math.cos(t), Y+(R_+5)*math.sin(t), z), (math.cos(t), math.sin(t), 0), 3, 'bronze')
    # boîte à vent et tuyères rougeoyantes
    L.rev([(R_, 560), (R_+9, 572), (R_+9, 632), (R_, 644)], o, UZ, 'fonte', 16, False)
    for t in (math.pi*1.2, math.pi*1.4, math.pi*1.6, math.pi*1.8):
        d = V(math.cos(t), math.sin(t), 0); c = o+d*(R_+6)+UZ*602
        L.rev([(15, -2), (17, 4), (12, 6)], c, d, 'bronze', 8, False); L.rev([(12, 2), (.1, 3)], c, d, 'braise', 8, False)
    # regard de coulée et goulotte qui renvoie le métal dans le mur
    L.boite(X-20, X+20, Y-R_-4, Y-R_+8, 726, 800, 'fonte'); L.boite(X-12, X+12, Y-R_-6, Y-R_-2, 738, 786, 'lueur')
    for q in (-13, 13): L.barreau((X+q, Y-R_-2, 728), (X+q*.6, Y-R_-9, 716), 4, 6, 'fer_noir')
    L.boite(X-12, X+12, Y-R_-9, Y-R_, 714, 718, 'refractaire'); L.boite(X-6, X+6, Y-R_-8, Y-R_, 717, 721, 'lueur')
    # porte de chargement sur plate-forme latérale
    L.boite(X-R_-3, X-R_+10, Y-30, Y+30, 1070, 1160, 'fonte'); L.boite(X-R_-5, X-R_-2, Y-20, Y+20, 1084, 1140, 'braise')
    L.boite(X-R_-72, X-R_+4, Y-66, 6, 1046, 1056, 'plaque_sol')
    for y in (Y-60, -8):
        L.barreau((X-R_-66, y, 1048), (X-R_+2, y, 960), 6, 6, 'fer_noir')
    for x in (X-R_-70, X-R_-36, X-R_-2): L.cyl((x, Y-63, 1056), (x, Y-63, 1150), 2.4, 'fer_noir', 6)
    for y in (Y-30, 2): L.cyl((X-R_-70, y, 1056), (X-R_-70, y, 1150), 2.4, 'fer_noir', 6)
    L.tube([(X-R_-1, Y-63, 1150), (X-R_-70, Y-63, 1150), (X-R_-70, 2, 1150)], 3.4, 'laiton_mat', 6)
    # consoles de fonte sous le fût, colonne jusqu'au trottoir
    for q in (-44, 44):
        L.barreau((X+q, 8, 440), (X+q*1.1, Y-30, 556), 12, 12, 'fonte'); L.boite(X+q-9, X+q+9, -2, 12, 430, 560, 'fonte')
    L.boite(X-58, X+58, -30, 8, 532, 546, 'fer_noir')
    L.rev([(19, 0), (19, 16), (12, 26), (10, 220), (13, 232), (9, 244), (8, 420), (16, 446), (16, 452)], (X-22, -70, 0), UZ, 'fonte', 12)
    L.col(X-34, X-10, -82, -58, 0, 450)
    L.boite(X-44, X, -94, -20, -6, .4, 'pierre', '-z')
    # chapeau pare-étincelles sur trois pattes
    for t in np.arange(3)*2.0944: L.barreau((X+32*math.cos(t), Y+32*math.sin(t), 1676), (X+38*math.cos(t), Y+38*math.sin(t), 1722), 4, 4, 'fer_noir')
    L.rev([(68, 1718), (60, 1726), (8, 1776), (4, 1778)], o, UZ, 'zinc', 12)
    L.fin()
    vapeur((X, Y, 1690), (.2, 0, 1), .8, .3, 1.2, 'etincelles'); vapeur((X, Y, 1780), (0, 0, 1), 1.0, .5, .8, 'fumee')
    lampe((X, Y-R_-40, 740), 90, (1., .55, .18), 6, groupe='forge')
cubilot()
# porte-vent : de la tour (soufflerie) à la boîte à vent
conduite([(430, 8, 660), (430, -44, 660), (368, -44, 660), (368, -44, 602), (298, -44, 602)], 11, 'fer_noir', coude=24, ecrous=False)

# ================= la poche à bascule : on verse, à l'est de la nef =================
def poche():
    X, Y, Z = 55., 850., 185.
    L = Lot('Poche_bascule')
    for y in (Y-78, Y+78):
        for q in (-62, 62):
            L.barreau((X+q, y, 0), (X+q*.12, y, Z-8), 12, 9, 'fonte'); L.boite(X+q-14, X+q+14, y-10, y+10, 0, 8, 'fer_noir', '-z')
        L.barreau((X-38, y, 72), (X+38, y, 72), 7, 7, 'fer_noir')
        L.boite(X-15, X+15, y-9, y+9, Z-14, Z+12, 'bronze')
    L.cyl((X, Y-108, Z), (X, Y+108, Z), 6.5, 'acier_poli', 10)
    # cuve basculée vers l'ouest, cerclée, garnie de terre
    A = Matrix.Translation((X, Y, Z))@Matrix.Rotation(math.radians(-38), 4, 'Y'); P_ = lambda *v: A@V3(v); uz = (A.to_3x3()@V3((0, 0, 1))).normalized()
    L.rev([(2, -60), (44, -58), (58, 44), (62, 46), (62, 56), (50, 56), (46, 44)], P_(0, 0, 0), uz, 'tole', 16, False)
    for z in (-42, -6, 30): L.rev([(46+(z+58)*.14, z-5), (51+(z+58)*.14, z), (46+(z+58)*.14, z+5)], P_(0, 0, 0), uz, 'fer_noir', 16, False)
    L.rev([(49, 50), (.1, 48)], P_(0, 0, 0), uz, 'braise', 16, False)
    for y in (-60, 60): L.boite(X-10, X+10, Y+y-8, Y+y+8, Z-10, Z+10, 'fonte')
    # jet d'or et châssis de moulage au sol
    lip = P_(-60, 0, 56)
    L.tube([lip+V3((6, 0, 2)), lip+V3((-14, 0, -8)), lip+V3((-23, 0, -40)), V3((lip.x-26, Y, 30))], 4.5, 'braise', 8, bouts=True)
    bx = lip.x-26
    L.boite(bx-55, bx+55, Y-38, Y+38, 0, 32, 'fonte', '-z'); L.boite(bx-58, bx+58, Y-41, Y+41, 13, 20, 'fer_noir')
    L.boite(bx-44, bx+44, Y-27, Y+27, 31, 34, 'refractaire'); L.rev([(22, 33), (.1, 36)], (bx, Y, 0), UZ, 'braise', 14, False)
    L.col(X-76, X+76, Y-90, Y+90, 0, 150); L.col(bx-58, X-70, Y-42, Y+42, 0, 34)
    L.fin()
    # commande de bascule : roue de 40 dents sur le tourillon, pignon de 14 et volant
    G = repere((X, Y-96, Z), (0, -1, 0)); B_, ph = engrener(G, 2., 36, 12, -.9)
    roue('Poche_roue', 2., 36, 7, G, 'laiton', bras=5, trou=7)
    pp = B_@V3((0, 0, 0)); roue('Poche_pignon', 2., 12, 8, B_@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=4)
    K = Lot('Poche_commande'); K.cyl((pp.x, Y-118, pp.z), (pp.x, Y-70, pp.z), 4.2, 'acier_poli', 8); K.barreau((X+8, Y-80, Z-20), (pp.x, Y-80, pp.z), 7, 7, 'fonte'); K.fin()
    volant((pp.x, Y-122, pp.z), (0, -1, 0), 20, 'peinture_rouge', tige=8)
    vapeur(lip, (-.4, 0, -1), .5, .15, 1.0, 'etincelles'); vapeur((bx, Y, 42), (0, 0, 1), .5, .25, .6, 'chaleur')
    lampe((bx, Y-30, 90), 260, (1., .6, .16), 7, groupe='forge')
    ancre('interaction', (pp.x, Y-132, pp.z), (0, -1, 0), action='basculer la poche de coulée')
poche()

# ================= le mur du fond : ossature de fonte et corps sortis, pendus à leur rail =================
Oss = Lot('Ossature_fond')
for x in (-1010, -628, -172, 372):
    Oss.boite(x-18, x+18, 978, 1001, 0, 24, 'pierre', '-z')
    Oss.boite(x-9, x+9, 984, 1001, 22, 640, 'fonte'); Oss.boite(x-16, x+16, 980, 1001, 620, 650, 'fonte')
    for z in (60, 400, 560): Oss.boulon((x, 984, z), -UY, 3.4, 'acier')
    Oss.barreau((x, 990, 560), (x, 955, 646), 7, 7, 'fer_noir'); Oss.col(x-16, x+16, 978, 1000, 0, 300)
for x0, x1 in ((-1164, -628), (-172, 396)):
    Oss.boite(x0, x1, 988, 1001, 590, 608, 'fer_noir'); Oss.couture((x0+20, 988, 599), (x1-20, 988, 599), 56, 2.4, 'bronze')
for x0, x1 in ((-1010, -628), (-172, 372)):
    Oss.barreau((x0, 996, 400), (x1, 996, 590), 3.6, 3, 'fer_noir'); Oss.barreau((x0, 994, 590), (x1, 994, 400), 3.6, 3, 'fer_noir')
Oss.boite(-168, 396, 962, 970, 338, 352, 'fer_noir')
Oss.col(-150, 315, 952, 1000, 80, 290)
for x in (-150, 100, 355): Oss.boite(x-4, x+4, 966, 1001, 352, 362, 'fonte')
Oss.fin()
for i, x in enumerate((-105, 20, 145, 270)):
    zb = 86+(i % 2)*14
    plaque('Corps_pendu_%d' % i, [[(a*.95, b) for a, b in CORPS]], 18, base3((x, 966, zb), UX, -UY)@Matrix.Identity(4) if False else Matrix.Translation((x, 966, zb))@Matrix.Rotation(math.pi/2, 4, 'X'), 'laiton_mat' if i != 2 else 'fonte', biseau=0.)
    H_ = Lot('Crochet_corps_%d' % i); H_.cyl((x, 966, zb+187), (x, 966, 342), 2.2, 'acier', 6); H_.rev([(7, -5), (7, 5)], (x, 966, 345), UY, 'acier_poli', 10)
    H_.boite(x-9, x+9, 954, 958, zb+112, zb+124, 'email_blanc'); H_.fin()

# ================= lampes, ancres de circulation =================
for x, y in ((-930, 250), (-280, 250), (-700, 870), (120, 560)):
    suspension((x, y, 800), chute=360, puissance=150, portee=9, groupe='atelier')
for p in ((CX-250, CY-200, 640), (CX+260, CY+180, 640)):
    suspension(p, chute=130, puissance=140, portee=9, groupe='atelier')
    K_ = Lot('Bras_lampe'); K_.cyl((p[0], p[1], 640), (CX, CY, 700), 2, 'fer_noir', 6); K_.fin()
for i, (p, li) in enumerate((((-470, -40, 0), 'b'), ((-470, 200, 0), 'a,c,d'), ((-920, 180, 0), 'b,e'), ((-440, 700, 0), 'b,f'), ((-960, 700, 0), 'c,d'), ((-400, 1100, 0), 'd,g'), ((-640, 1330, 0), 'f,h'), ((-160, 1650, 0), 'f,g'))):
    ancre('chemin', p, id='abcdefgh'[i], liens=li)
for i in range(3): ancre('file', (293, -90-i*75, 0), (0, 1, 0), rang=i)

exporter(dict(titre='Coulerie des Trois-Marteaux', resume='Petite coulerie de quartier : nef à grande arche ouverte sur le four à creusets et la potence, moules en forme de corps, rotonde à haute cheminée, tour de la soufflerie et du compte', fiche='docs/ville/interieurs/salle-de-coulee.md'), taille=(2400, 1940, 2160), tolerer=('Fenetre_trou', 'Fenetre_lueur', 'Fenetre_toile', 'Fenetre_laine_laitier'))

