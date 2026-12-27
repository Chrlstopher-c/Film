"""Dépôt de charbon des Trois-Marteaux : presque une machine. 19,4 x 19,4 x 14,4 m, rue des Rivets (avant, -Y), rue du Gel (-X), mitoyen à l'est (+X).
La houille : fosse de reprise -> godets inclinés -> tête d'élévateur -> deux trémies sur pieds -> goulottes (wagonnet, et rue du Gel).
La force : vapeur du réseau -> machine à volant -> arbre -> chaîne -> tête d'élévateur. L'échappement monte à l'angle ouest.
La pesée : pont-bascule à l'entrée -> fléau dans la guérite du peseur -> tambours de la tour du compte."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('depot_charbon', 'batiment')
rng = np.random.default_rng(407); U = lambda a, b: float(rng.uniform(a, b))
_riv = Lot.rivets                                       # budget : un rivet sur deux dans les longues files
def _rivets_espaces(self, pts, *a, **k):
    P = list(pts); return _riv(self, P[::2] if len(P) >= 6 else P, *a, **k)
Lot.rivets = _rivets_espaces
W = pan((0, 0, 0))                                   # repère monde = repère de la façade sur rue

# =============== 0. SOL
S = Lot('Sol'); S.boite(-970, 970, 0, 1940, -8, .2, 'pave', '-z', col=True)
S.boite(-190, 320, -60, 0, -8, .4, 'pierre', '-z')                                 # seuil charretier
for x in (-70, 70): S.boite(x-9, x+9, -55, 620, .2, 1.4, 'fonte', '-z')            # bandes de roulement
for i in range(70):                                                                # flaques de fines noires, traces
    x, y = U(-880, 900), U(60, 1880); r = U(14, 60); n = 7
    S.add('charbon', [(x+r*U(.5, 1.2)*math.cos(t), y+r*U(.3, .9)*math.sin(t), .5+i*.006) for t in np.arange(n)*2*math.pi/n], [tuple(range(n))])
S.fin()

# =============== 1. TOUR DU COMPTE (angle est)
tourelle((795, 165, 0), r=140, h=780, genre='carree', toit='plat', niveaux=3, style='presses', allumee=.5, graine=4)
T = pan((795, 25, 0))
horloge_tambours(T, 0, 590, valeur=4172, rangs=4, r=27, l=26, tours=.02)
plaque_id((795, 20.5, 290), (0, -1, 0), [('DÉPÔT 4-07', 8), ('PROPRIÉTÉ DE LA FONDERIE', 3.6)], 84, 22)
compteur(T, -98, 150, .7, graine=5); compteur(T, 98, 138, .3, genre='courant', graine=6)
affiche(T, 98, 205, 'cons_seau_porte', 44); boite_livrets(T, -100, 205)
descente(T, 156, 0, 770, r=6, y=-6)

# =============== 2. GUÉRITE DU PESEUR (pignon sur rue, intérieur visitable)
gx0, gx1, gy0, gy1, gh = 330, 655, 40, 420, 330; gcx, gcy = (gx0+gx1)/2, (gy0+gy1)/2
Av = pan((gcx, gy0, 0)); Ga = pan((gx0, gcy, 0), (-1, 0, 0)); Dr = pan((gx1, gcy, 0), (1, 0, 0)); Ar = pan((gcx, gy1, 0), (0, 1, 0))
bv = baie(-20, 92, 190, 150, 'arc', fleche=26); bg = baie(92, 96, 140, 150, 'droit'); bp = baie_porte(-82, 'P3'); ba = baie(20, 120, 90, 100, 'cintre')
kw = dict(ep=24, interieur='brique_vernissee')
mur(Av, gx1-gx0, gh, [bv], **kw); mur(Ga, gy1-gy0, gh, [bg, bp], chants='h', **kw); mur(Dr, gy1-gy0, gh, [], **kw); mur(Ar, gx1-gx0, gh, [ba], **kw)
fenetre(Av, bv, (4, 3), fond=False, graine=3, usure=.2); fenetre(Ga, bg, (3, 3), fond=False, graine=8); fenetre(Ar, ba, (2, 3), fond=False, graine=9)
porte(Ga, bp, etat='ouverte', mat='peinture_verte', matricule='4072', graine=2, vers='interieur', fond=False)
soubassement(Av, gx1-gx0, 70, 8, 'pierre', [bv], onglets='g'); soubassement(Ga, gy1-gy0, 70, 8, 'pierre', [bg, bp], onglets='d')
bandeau(Av, gx1-gx0, 292, 'refractaire', 'dents', [bv], 'g'); bandeau(Ga, gy1-gy0, 292, 'refractaire', 'dents', [bg, bp], 'd')
chaine_angle(Av, gx1-gx0, 70, 290, 'g')
oc = fronton(Av, 0, gx1-gx0, gh, 140, 'triangle', 'brique', 'pierre', oculus=58, ep=24)
if oc: oeil_de_boeuf(Av, oc, graine=2, allumee=1.)
fronton(Ar, 0, gx1-gx0, gh, 140, 'triangle', 'brique', 'pierre', ep=24)
pente = math.degrees(math.atan2(140, (gx1-gx0)/2))
pan_zinc(pan((gx0-14, gcy, gh-10), (-1, 0, 0)), gy1-gy0+30, (gx1-gx0)/2+14, pente, graine=3, faite=True, col=False)
pan_zinc(pan((gx1+14, gcy, gh-10), (1, 0, 0)), gy1-gy0+30, (gx1-gx0)/2+14, pente, graine=5, faite=False, col=False)
G = Lot('Guerite'); G.boite(gx0+20, gx1-20, gy0+20, gy1-20, gh-6, gh, 'tole', '')     # plafond
G.boite(gx0+22, gx1-22, gy0+22, gy1-22, 0, 1.6, 'plaque_sol', '-z', col=True)
G.boite(gcx-36, gcx+36, 54, 60, gh+53.5, gh+56.5, 'fer_noir'); G.boite(gcx-1.5, gcx+1.5, 54, 60, gh+20, gh+90, 'fer_noir')   # croisillon de l'oeil
G.boite(gcx-3, gcx+3, gy0-12, gy1+12, gh+128, gh+140, 'fer_noir')                     # faîtière
G.fin()
souche((590, 370, gh+40), 56, 46, 170, conduits=1, mitres='girouette', graine=2, fumee=1)
# mobilier du peseur : pupitre sous la fenêtre, romaine, tabouret, poêle, casiers à plaques
M = Lot('Pupitre')
M.boite(400, 545, 68, 122, 96, 101, 'laiton_mat'); [M.boite(x-3, x+3, 70, 120, 0, 97, 'fer_noir', '-z') for x in (406, 539)]
M.boite(410, 535, 114, 120, 40, 46, 'fer_noir'); [M.boite(418+i*24, 438+i*24, 80, 110, 101, 103+1.2*(i % 3), 'fer_blanc') for i in range(4)]
M.rev([(5, 101), (4, 104), (2, 112), (3.6, 114), (.1, 116)], (525, 85, 0), UZ, 'laiton', 9)
M.col(400, 545, 68, 122, 0, 101)
M.rev([(17, 0), (16, 3), (4, 6), (3.5, 44), (16, 46), (17, 50), (.1, 52)], (470, 170, 0), UZ, 'fonte', 14)     # tabouret
M.rev([(28, 0), (25, 8), (30, 14), (30, 70), (22, 80), (8, 86), (8, 290)], (585, 350, 0), UZ, 'fonte', 16)      # poêle et tuyau
M.rev([(30.5, 30), (31.5, 33), (30.5, 36)], (585, 350, 0), UZ, 'laiton_mat', 16)
M.add(('lueur', .5), [(574, 320, 26), (596, 320, 26), (596, 320, 48), (574, 320, 48)], [(0, 1, 2, 3)])
for i in range(5): M.boite(571+i*6, 573+i*6, 318, 321, 24, 50, 'fer_noir')
M.col(555, 615, 320, 380, 0, 90)
for k in range(5):                                                                     # casiers à plaques de pesée (fer-blanc)
    z = 60+k*38; M.boite(600, 631, 170, 300, z, z+3, 'tole')
    for j in range(11): M.boite(606+U(-2, 2), 628, 176+j*11, 178.5+j*11, z+3, z+U(20, 32), 'fer_blanc' if j % 4 else 'tole_rouillee')
for y in (170, 300): M.boite(599, 602, y-2, y+2, 0, 245, 'fer_noir', '-z')
M.col(598, 632, 168, 302, 0, 245)
M.fin()
ancre('poste', (470, 185, 0), (0, -1, 0), metier='peseur'); ancre('assise', (470, 170, 52), (0, -1, 0))
ancre('interaction', (470, 105, 105), (0, 1, 0), action='registre_de_pesee')
suspension((470, 200, gh-6), 90, 90, 7.5, 'logis')
# la romaine : le fléau traverse le mur, de la cuve de la bascule à la main du peseur
F = Lot('Romaine')
F.cyl((300, 120, 0), (300, 120, 150), 7, 'fonte', 10); F.rev([(15, 0), (13, 6), (7, 9)], (300, 120, 0), UZ, 'fonte', 12); F.boite(293, 307, 108, 132, 146, 158, 'bronze')
F.cyl((300, 120, 0), (300, 134, 2), 4, 'fer_noir', 6); F.col(290, 310, 110, 130, 0, 165); F.fin()
F = Lot('Fleau_romaine')
F.boite(120, 334, 116, 120, 160, 166, 'laiton'); F.boite(290, 310, 112, 124, 155, 170, 'acier')
for i in range(30): F.boite(132+i*5, 133.2+i*5, 114.8, 116, 160, 163 if i % 5 else 166, 'encre')
F.boite(190, 206, 111, 125, 150, 176, 'bronze'); F.rev([(3, 0), (3, 8)], (198, 118, 176), UZ, 'laiton', 8)
F.cyl((126, 118, 160), (126, 118, 130), 1.2, 'acier', 6); [F.rev([(12-j, 0), (13-j, 5), (9-j, 7)], (126, 118, 108+j*8), UZ, 'fonte', 10) for j in range(3)]
O = F.fin(); anime(O, Matrix(), (300, 118, 163), (0, 1, 0), 'bat', .27, .05, nom='fleau')
cadran(base3((300, 106, 196), UX, (0, -1, 0)), 20, 20, 16, 7, 20, (.25, .9)); F = Lot('Col_cadran'); F.cyl((300, 112, 158), (300, 110, 196), 3, 'laiton_mat', 8); F.fin()
affiche(pan((300, 110, 0)), 0, 92, 'cons_braise_seuil', 34, y=-9)
ancre('interaction', (250, 90, 140), (0, 1, 0), action='peser')
# façade de la guérite à hauteur d'oeil
affiche(Av, 120, 150, 'tarif_seau', 50); purge(Av, -138, 250, 40, graine=4)
applique(Av, 110, 268, 'col', 60, 7); compteur(Ga, -163, 160, .35, genre='courant', detail=0, graine=3)
B = Lot('Banc_attente'); B.boite(370, 500, -6, 26, 40, 46, 'tole'); [B.boite(x-3, x+3, -2, 40, 0, 41, 'fonte', '-z') for x in (380, 490)]; B.col(370, 500, -6, 40, 0, 46); B.fin()
ancre('assise', (410, 4, 46), (0, -1, 0)); ancre('assise', (465, 4, 46), (0, -1, 0))
chasse_roue((332, -16, 0)); chasse_roue((-196, -16, 0))

# =============== 3. PONT-BASCULE et PORTAIL
B = Lot('Bascule')
B.boite(-124, 264, 66, 474, -2, 1.6, 'trou', '-z')
for i in range(4): B.boite(-118, 258, 72+i*99, 72+i*99+96, -2, 2.6+.3*(i % 2), 'plaque_sol', '-z', col=True)
for x0, x1 in ((-132, -120), (260, 272)): B.boite(x0, x1, 60, 480, -2, 3.4, 'fonte', '-z')
for y in (60, 468): B.boite(-132, 272, y, y+12, -2, 3.6, 'fonte', '-z')
B.rivets([(x, y, 3.4) for x in (-126, 266) for y in np.linspace(80, 450, 9)], UZ, 3, 'acier')
for x in (-100, 240): 
    for y in (84, 452): B.rev([(7, 2), (6, 4.5), (2, 5.2)], (x, y, 0), UZ, 'acier', 8)
B.fin()
ancre('chemin', (70, -30, 0), id='entree', liens='cour'); ancre('chemin', (70, 560, 0), id='cour', liens='entree,fosse,tremies,guerite')
ancre('chemin', (280, 310, 0), id='guerite', liens='cour'); ancre('chemin', (60, 1000, 0), id='fosse', liens='cour'); ancre('chemin', (-200, 1300, 0), id='tremies', liens='cour,fosse')
def pilier(x, h):
    P = Lot('Pilier'); c = 17
    for sx in (-1, 1):
        for sy in (-1, 1): P.boite(x+sx*c-4, x+sx*c+4, 40+sy*c-4, 40+sy*c+4, 0, h, 'fer_noir', '-z')
    for i in range(int(h//62)):
        z = 30+i*62
        for y in (40-c-3.5, 40+c+3.5):
            a, b = (x-c, x+c) if i % 2 else (x+c, x-c); P.barreau((a, y, z), (b, y, z+58), 4.5, 1.2, 'fer_noir', UY)
            P.boite(x-c-4, x+c+4, y-1, y+1, z-4, z+3, 'fer_noir'); P.rivets([(x-c, y-1.5, z), (x+c, y-1.5, z)], (0, -1 if y < 40 else 1, 0), 2, 'bronze', True)
    P.boite(x-27, x+27, 13, 67, -1, 14, 'fonte', '-z'); P.boite(x-24, x+24, 16, 64, h-4, h+8, 'fonte')
    for a in (-1, 1):
        for b in (-1, 1): P.boulon((x+a*19, 40+b*19, 14), UZ, 3)
    P.col(x-22, x+22, 18, 62, 0, h); P.fin()
pilier(-175, 455); pilier(308, 455)
poutre_treillis((-200, 40, 455), (335, 40, 455), 62, 24)
enseigne(pan((0, 29, 0)), 66, 385, 'ens_billes', 190, 0)
H = Lot('Pendards')
for x in (-20, 66, 152): H.cyl((x+60 if x < 0 else x, 30, 380), (x+60 if x < 0 else x, 30, 462), 1.6, 'fer_noir', 6)
for x in (-30, 162): H.boite(x-3, x+3, 20, 40, 438, 462, 'fer_noir')
H.fin()
lanterne((-126, 30, 458), 92, 100, 9); lanterne((258, 30, 458), 80, 80, 8)
# vantaux de grille ouverts, à contrepoids
def vantail(xg, signe, ang):
    V = Lot('Vantail_grille'); a = math.radians(ang); u = V3((signe*math.cos(a), math.sin(a), 0)); p0 = V3((xg, 62, 0)); L_ = 200
    q = lambda s, z: p0+u*s+UZ*z
    for z in (18, 120, 236): V.barreau(q(0, z), q(L_, z), 6, 6, 'fer_noir', UZ)
    for i in range(12):
        s = 8+i*(L_-12)/11; zt = 258+22*math.sin(math.pi*i/11)
        V.cyl(q(s, 14), q(s, zt), 1.7, 'fer_noir', 6); V.rev([(3.4, 0), (1.6, 6), (.1, 14)], q(s, zt-1), UZ, 'bronze', 6)
    V.barreau(q(4, 20), q(L_-4, 232), 5, 2, 'fer_noir', UZ); V.rev([(9, -6), (9, 6)], q(L_-10, 10), V3((-u.y, u.x, 0)), 'fonte', 10)
    for z in (30, 220): V.cyl(q(0, z-9), q(0, z+9), 7, 'bronze', 8); V.boite(xg-9, xg+9, 52, 64, z-5, z+5, 'fer_noir')
    V.col(min(p0.x, q(L_, 0).x)-3, min(p0.x, q(L_, 0).x)+3, 62, q(L_, 0).y, 0, 240); V.fin()
vantail(-156, 1, 92); vantail(290, -1, 93)
C = Lot('Contrepoids')                                                             # câble, poulie, gueuses
C.rev([(14, -3), (11, -1.5), (11, 1.5), (14, 3)], (-206, 40, 430), (0, 1, 0), 'bronze', 14); C.boite(-214, -192, 36, 44, 426, 434, 'fer_noir')
C.cyl((-220, 40, 430), (-220, 40, 190), .9, 'acier', 5); C.tube([(-220, 40, 430), (-214, 40, 442), (-200, 40, 444), (-192, 40, 430), (-160, 68, 236)], .9, 'acier', 5)
for i in range(6): C.rev([(15, 0), (17, 2), (17, 13), (14, 15)], (-220, 40, 100+i*15.4), UZ, 'fonte', 10)
C.cyl((-220, 40, 90), (-220, 40, 196), 2, 'acier', 6); [C.cyl((-220+s*21, 40, 0), (-220+s*21, 40, 215), 2.2, 'fer_noir', 6) for s in (-1, 1)]; C.boite(-244, -196, 36, 44, 208, 216, 'fer_noir'); C.col(-244, -196, 20, 60, 0, 210); C.fin()

# =============== 4. MAISON DE LA MACHINE (ouest) : volant visible, toit à pignon
def poteaux(L, pts, h, r=11):
    for x, y in pts: colonne((x, y, 0), h, r, 'fonte', 2, 38, n=8)
mx0, mx1, my0, my1, mh = -932, -270, 56, 530, 405
poteaux(None, [(mx0, my0), (mx1, my0), (mx0, my1), (mx1, my1)], mh, 12)
mcx = (mx0+mx1)/2
for y in (my0, my1): ferme((mx0-14, y, mh), (mx1+14, y, mh), 140, 'fer_noir', 4)
E = Lot('Sablieres')
for x in (mx0, mx1): E.boite(x-7, x+7, my0-30, my1+30, mh-6, mh+8, 'fer_noir')
for y in (my0, 330, my1): E.boite(mx0-30, mx1+30, y-6, y+6, mh-8, mh+8, 'fer_noir')
E.fin()
demi = (mx1-mx0)/2+14; pm = math.degrees(math.atan2(140, demi))
pan_zinc(pan((mx0-44, (my0+my1)/2, mh-6), (-1, 0, 0)), my1-my0+50, demi+30, pm, graine=11, usure=.3, col=False)
pan_zinc(pan((mx1+44, (my0+my1)/2, mh-6), (1, 0, 0)), my1-my0+50, demi+30, pm, graine=12, usure=.14, faite=False, col=False)
gouttiere(pan((mx0-44, (my0+my1)/2, 0), (-1, 0, 0)), my1-my0+50, mh-12, 8, 'zinc', graine=1, glacons=False)
gouttiere(pan((mx1+44, (my0+my1)/2, 0), (1, 0, 0)), my1-my0+50, mh-12, 8, 'cuivre', graine=2, glacons=False)
descente(pan((mx1+10, my0, 0)), 14, 0, mh-16, r=5, y=-10)
ventilateur((-600, 420, mh+128), 26, 66, (0, -1, 0), 1.3)
machine_a_volant(W, -700, 0, r=135, y=240, tours=.45, cote=1, axe_z=175)
E = Lot('Fosse_volant'); E.boite(-860, -285, 180, 300, 0, 3, 'plaque_sol', '-z'); E.col(-860, -285, 190, 290, 0, 160); E.fin()
garde_corps([(-930, 62, 0), (-285, 62, 0)], 108, 110, 'fer_noir', 'barreaux')
garde_corps([(-268, 75, 0), (-268, 330, 0)], 108, 130, 'fer_noir', 'tube')
suspension((-560, 330, mh+4), 80, 130, 8, 'atelier', 'peinture_verte', False)
affiche(pan((-285, 60, 0)), 0, 120, 'ref_bielle', 50, y=-8)
plaque_id((-640, 61.6, 96), (0, -1, 0), [('MACHINE Nº 4-07 B', 5), ('GRAISSER À LA RELÈVE', 3.4)], 60, 16)
E = Lot('Etabli_graisseur'); E.boite(-430, -310, 470, 522, 82, 88, 'tole'); [E.boite(x-3, x+3, 474, 518, 0, 83, 'fer_noir', '-z') for x in (-424, -316)]; E.col(-430, -310, 470, 522, 0, 88)
for i, x in enumerate((-418, -396, -372)): E.rev([(8, 88), (9, 92), (9, 112-i*5), (3, 118-i*5), (1.2, 134-i*5)], (x, 496, 0), UZ, ('cuivre', 'laiton_mat', 'tole_rouillee')[i], 10)
E.rev([(20, 0), (22, 2), (22, 52), (19, 54), (18, 8)], (-340, 440, 0), UZ, 'tole', 12); E.fin()
ancre('interaction', (-370, 455, 100), (0, 1, 0), action='graisser')
# vapeur : réseau -> portail -> admission ; échappement -> colonne de l'angle
porte_conduites(pan((815, 24, 0)), 300, z=330, gaz=True, graine=3, pas=130)
conduite([(668, 12, 330), (560, 8, 330), (500, 8, 468), (335, 8, 530), (-200, 8, 530), (-262, 40, 470), (-300, 120, 390), (-418, 214, 340), (-452, 214, 300)], 7, 'cuivre', coude=18)
bride((0, 8, 530), (1, 0, 0), 7); bride((-190, 8, 530), (1, 0, 0), 7); robinet((-310, 129, 385), (1, -.6, .4), (0, -1, 0), 7)
E = Lot('Colliers'); [E.boite(x-3, x+3, 4, 40, 512, 524, 'fer_noir') for x in (-150, 80, 260)]; E.fin()
echappement(pan((-920, 505, 0), (-1, 0, 0)), 0, 0, 800, r=19, sail=27, rythme=.45)
conduite([(-440, 300, 235), (-440, 360, 330), (-700, 450, 360), (-930, 500, 340)], 8, 'fer_noir', coude=20)

# =============== 5. ÉLÉVATEUR À GODETS (la diagonale)
Fp, Hp = V3((170, 1000, 62)), V3((-600, 1000, 1190)); u = (Hp-Fp).normalized(); n = V3((u.z, 0, -u.x)); Lg = (Hp-Fp).length; Rp = 36
pt = lambda s, k=0., y=1000.: V3((Fp.x+u.x*s+n.x*k, y, Fp.z+u.z*s+n.z*k))
C = Lot('Charpente_elevateur')
for y in (949, 1051):
    for k in (13, -13): C.barreau(pt(40, k, y), pt(Lg-40, k, y), 9, 5, 'fer_noir', UY)
    for i in range(15):
        s = 45+i*(Lg-90)/15; s2 = s+(Lg-90)/15
        C.barreau(pt(s, -13, y), pt(s2, 13, y) if i % 2 == 0 else pt(s2, -13, y), 6, 2, 'peinture_rouge' if i in (6, 7) else 'fer_noir', UY)
        if i % 2: C.barreau(pt(s, 13, y), pt(s2, -13, y), 6, 2, 'fer_noir', UY)
        C.barreau(pt(s, -13, y), pt(s, 13, y), 6, 2, 'fer_noir', UY)
        C.rivets([pt(s, k, y+(-2.4 if y < 1000 else 2.4)) for k in (-12, 12)], (0, -1 if y < 1000 else 1, 0), 2.2, 'bronze', True)
for i in range(6):                                                                  # traverses et galets porteurs
    s = 130+i*(Lg-260)/5
    for k in (Rp-9, -Rp+9): C.cyl(pt(s, k, 950), pt(s, k, 1050), 5.5, 'acier', 8)
    C.barreau(pt(s, -13, 949), pt(s, -13, 1051), 8, 4, 'fer_noir', u)
    for y in (949, 1051): C.barreau(pt(s, -Rp+9, y), pt(s, Rp-9, y), 7, 3, 'fonte', UY)
for k in (Rp, -Rp):
    for y in (974, 1026): C.tube([pt(0, k, y), pt(Lg, k, y)], 2.6, 'acier', 5)                 # chaînes
C.fin()
pas_g = 80.
def godets(nom, k, sens):
    L = Lot(nom); hb = 25.*sens
    for i in range(int((Lg-60)//pas_g)):
        s = 45+i*pas_g
        P = lambda a, b, y: pt(s+a, k+b*sens, y)
        V = [P(0, 2, 967), P(0, 2, 1033), P(0, 27, 1033), P(0, 27, 967), P(38, 2, 967), P(38, 2, 1033), P(27, 29, 1033), P(27, 29, 967), P(3, 4, 970), P(3, 4, 1030), P(3, 24, 1030), P(3, 24, 970)]
        V = [tuple(v) for v in V]
        F = [(0, 3, 2, 1), (0, 1, 5, 4), (0, 4, 7, 3), (1, 2, 6, 5), (3, 7, 10, 11)[::1], (3, 2, 10, 11), (8, 9, 10, 11)]
        L.add('tole_rouillee' if i % 5 == 2 else 'tole', V, [(0, 3, 2, 1), (0, 1, 5, 4), (0, 4, 7, 3), (1, 2, 6, 5), (8, 9, 10, 11), (3, 2, 10, 11), (2, 6, 9, 10), (7, 3, 11, 8), (4, 8, 9, 5)])
        L.barreau(P(27, 29.5, 966), P(27, 29.5, 1034), 3.4, 2.2, 'acier', u)                       # lèvre rechargée
        L.barreau(P(19, 0, 958), P(19, 0, 1042), 7, 5, 'fonte', u)                                 # attache aux chaînes
        L.rivets([P(0, 27.4, y) for y in (976, 1000, 1024)], -u, 2.2, 'bronze', True)
        if sens > 0:
            top = [(U(16, 25), U(33, 47), y) for y in (978, 1000, 1022)]
            Q = [P(6, 8, 970), P(6, 8, 1030)]+[P(a, b, y) for a, b, y in top]+[P(34, 4, 972), P(34, 4, 1028)]
            L.add('charbon', [tuple(q) for q in Q], [(0, 2, 3), (0, 3, 1), (1, 3, 4), (0, 5, 2), (2, 5, 3), (3, 5, 6), (3, 6, 4), (4, 6, 1)])
    O = L.fin(); e = pivot(nom.lower(), Fp); attacher(O, e); return e
gm = godets('Godets_montants', Rp+3, 1); gd = godets('Godets_vides', -Rp-3, -1)
def pose(t):
    t = t % 1.
    for e, s in ((gm, 1), (gd, -1)): placer(e, u.x*pas_g*t*s, 0, u.z*pas_g*t*s)
def tourteau(nom, p, r, ep, dents, tours, mat='fonte'):
    """roue à chaîne : couronne dentée, bras, moyeu ; axe selon -Y"""
    Mx = repere(p, (0, -1, 0)); L = Lot(nom, Mx); Q = []
    for i in range(dents):
        a = 2*math.pi*i/dents; d = math.pi/dents
        Q += [(r-4, a-d*.8), (r+4, a-d*.3), (r+4, a+d*.3), (r-4, a+d*.8)]
    m = len(Q); V = [(q*math.cos(a), q*math.sin(a), z) for z in (-ep/2, ep/2) for q, a in Q]+[((r-12)*math.cos(a), (r-12)*math.sin(a), z) for z in (-ep/2, ep/2) for q, a in Q]
    F = []
    for i in range(m):
        j = (i+1) % m; F += [(i, j, m+j, m+i), (m+i, m+j, 3*m+j, 3*m+i), (j, i, 2*m+i, 2*m+j), (2*m+j, 2*m+i, 3*m+i, 3*m+j)]
    L.add(mat, V, F)
    for i in range(5): a = 2*math.pi*i/5; L.barreau((0, 0, 0), ((r-10)*math.cos(a), (r-10)*math.sin(a), 0), max(5, r*.14), ep*.7, mat, UZ)
    L.rev([(r*.24, -ep*.9), (r*.24, ep*.9)], (0, 0, 0), UZ, 'fonte', 12); L.rev([(r*.11, -ep*1.3), (r*.11, ep*1.3)], (0, 0, 0), UZ, 'acier_poli', 8)
    L.boite(-r*.05, r*.05, r*.1, r*.22, -ep*1.0, ep*1.0, 'laiton')
    O = L.fin(); anime(O, Matrix(), p, (0, -1, 0), 'tourne', tours, nom=nom.lower())
t_m = .45; t_t = t_m*24/52
for y in (974, 1026):
    tourteau('Tourteau_tete', (Hp.x, y, Hp.z), Rp, 8, 12, t_t)
    tourteau('Tourteau_pied', (Fp.x, y, Fp.z), Rp, 8, 12, t_t)
tourteau('Roue_commande', (Hp.x, 1085, Hp.z), 52, 7, 26, t_t, 'laiton_mat')
tourteau('Pignon_moteur', (-700, 1085, 175), 24, 7, 12, t_m, 'acier')
C = Lot('Arbres')
C.cyl((Hp.x, 935, Hp.z), (Hp.x, 1096, Hp.z), 6, 'acier_poli', 10); C.cyl((Fp.x, 935, Fp.z), (Fp.x, 1065, Fp.z), 6, 'acier_poli', 10)
C.cyl((-700, 262, 175), (-700, 1096, 175), 6.5, 'acier_poli', 10)
for y in (430, 640, 850, 1050):                                                     # chaises à paliers
    C.rev([(12, -9), (13, -7), (13, 7), (12, 9)], (-700, y, 175), UY, 'bronze', 10); C.boite(-716, -684, y-9, y+9, 154, 166, 'fonte')
    C.boite(-710, -690, y-6, y+6, 0, 156, 'fonte', '-z'); C.boite(-724, -676, y-14, y+14, 0, 7, 'fonte', '-z'); C.boulon((-718, y, 7), UZ, 2.6); C.boulon((-682, y, 7), UZ, 2.6)
    C.rev([(2, 0), (2, 6), (5, 8), (4, 16), (.1, 18)], (-700, y, 186), UZ, 'laiton', 8)
for y in (560, 760, 960): C.rev([(10, -7), (10, 7)], (-700, y, 175), UY, 'fonte', 10)
C.col(-712, -688, 420, 1096, 0, 190); C.fin()
# chaîne de commande (brins tendus d'une roue à l'autre)
c0, c1 = V3((-700, 1085, 175)), V3((Hp.x, 1085, Hp.z)); d_ = (c1-c0).normalized(); nn = V3((d_.z, 0, -d_.x))
ch = [c0+nn*24]+[c1+nn*52]+[c1+(nn*math.cos(a)+d_*math.sin(a))*52 for a in np.linspace(.5, math.pi-.5, 5)]+[c1-nn*52, c0-nn*24]+[c0+(-nn*math.cos(a)-d_*math.sin(a))*24 for a in np.linspace(.6, math.pi-.6, 4)]
chaine([tuple(v) for v in ch], pas=24, w=6.5, ferme=True, mat='acier')
garde_corps([(-664, 540, 0), (-664, 1060, 0)], 105, 170, 'fer_noir', 'tube')
boite_col((76, 1000, 225), (72, 110, 150)); boite_col((10, 1000, 330), (70, 110, 110))   # brins bas : on ne passe pas la tête dans les godets
# chevalets
def chevalet(s, lg):
    p = pt(s, -Rp-20); C = Lot('Chevalet')
    for y, yp in ((950, 950-lg), (1050, 1050+lg)):
        C.barreau((p.x, yp, 0), (p.x, y, p.z), 12, 12, 'fer_noir', UX); C.boite(p.x-20, p.x+20, yp-18, yp+18, 0, 9, 'fonte', '-z'); C.boulon((p.x-12, yp, 9), UZ, 3); C.boulon((p.x+12, yp, 9), UZ, 3)
        C.col(p.x-9, p.x+9, yp-9, yp+9, 0, 200)
    C.barreau((p.x, 940, p.z), (p.x, 1060, p.z), 12, 12, 'fer_noir', UZ)
    q = lambda z, side: V3((p.x, (950-lg*(1-z/p.z)) if side < 0 else (1050+lg*(1-z/p.z)), z))
    if p.z > 500:
        C.barreau(q(250, -1), q(250, 1), 7, 7, 'fer_noir', UZ); C.barreau(q(250, -1), q(p.z-20, 1), 3, 3, 'fer_noir', UX); C.barreau(q(250, 1), q(p.z-20, -1), 3, 3, 'fer_noir', UX)
    for y in (962, 1038): C.boite(p.x-5, p.x+5, y-6, y+6, p.z-4, p.z+30, 'fer_noir')
    C.fin()
chevalet(330, 65); chevalet(800, 80)
# pied : fosse de reprise, joues de tôle, grille
C = Lot('Fosse_reprise')
for y0, y1 in ((936, 944), (1056, 1064)):
    C.boite(118, 236, y0, y1, 0, 112, 'tole', '-z'); C.rivets([(x, y0 if y0 < 1000 else y1, z) for x in (126, 176, 228) for z in (16, 60, 102)], (0, -1 if y0 < 1000 else 1, 0), 3, 'fonte', True)
C.boite(232, 240, 936, 1064, 0, 66, 'tole', '-z'); C.boite(118, 240, 928, 936, 0, 8, 'fonte', '-z')
for i in range(8): C.boite(246+i*11, 250+i*11, 930, 1070, 1, 4.5, 'fonte', '-z')
C.boite(242, 336, 930, 1070, 0, 1.2, 'trou', '-z'); C.col(112, 240, 936, 1064, 0, 112); C.fin()
vapeur((200, 1000, 90), (.2, 0, 1), .35, .25, .35, 'suie')

# =============== 6. LES DEUX TRÉMIES SUR PIEDS et la tête d'élévateur
def jambe(x, y, z0, z1, c=13, pied=True, col=True):
    L = Lot('Jambe'); L.boite(x-c, x+c, y-3, y+3, z0, z1, 'fer_noir', '-z')
    for s in (-1, 1): L.boite(x+s*c-3, x+s*c+3, y-c, y+c, z0, z1, 'fer_noir', '-z')
    L.rivets([(x+s*(c+3.5), y+t*7, z) for s in (-1, 1) for t in (-1, 1) for z in np.arange(z0+35, min(z1, 320), 104)], (1, 0, 0), 2.2, 'bronze', True)
    if pied:
        L.boite(x-24, x+24, y-24, y+24, z0-1, z0+10, 'fonte', '-z'); L.boite(x-34, x+34, y-34, y+34, -1, 3, 'pierre', '-z')
        for a in (-1, 1):
            for b in (-1, 1): L.boulon((x+a*17, y+b*17, z0+10), UZ, 3.2)
    if col: L.col(x-c-3, x+c+3, y-c, y+c, z0, z1)
    L.fin()
for x in (-870, -430):
    for y in (1105, 1505, 1900): jambe(x, y, 0, 720)
    for y0, y1 in ((1105, 1505), (1505, 1900)):
        C = Lot('Croix'); C.cyl((x, y0, 275), (x, y1, 690), 3.2, 'fer_noir', 6); C.cyl((x, y1, 275), (x, y0, 690), 3.2, 'fer_noir', 6); C.cyl((x, y0, 270), (x, y1, 270), 5, 'fer_noir', 6)
        C.rev([(8, -9), (8, 9)], (x, (y0+y1)/2, 482), UY, 'fonte', 8); C.fin()
    poutre_treillis((x, 1085, 700), (x, 1920, 700), 46, 22)
for y in (1105, 1505, 1900): poutre_i((-885, y, 746), (-415, y, 746), 24, 14, 'fer_noir', 40)
def tremie_carree(cx, cy, h, z2, z1, z0, m):
    L = Lot('Tremie_carree'); Ct = [(-h, -h), (h, -h), (h, h), (-h, h)]
    A = [(cx+a, cy+b, z2) for a, b in Ct]; B_ = [(cx+a, cy+b, z1) for a, b in Ct]; D = [(cx+a*m/h, cy+b*m/h, z0) for a, b in Ct]; Ai = [(cx+a*.95, cy+b*.95, z2) for a, b in Ct]; Bi = [(cx+a*.95, cy+b*.95, z1) for a, b in Ct]
    for i in range(4):
        j = (i+1) % 4; L.add('tole' if i != 1 else 'tole_rouillee', [A[i], A[j], B_[j], B_[i]], [(0, 3, 2, 1)]); L.add('tole', [B_[i], B_[j], D[j], D[i]], [(0, 3, 2, 1)]); L.add('tole', [Ai[i], Ai[j], Bi[j], Bi[i]], [(0, 1, 2, 3)])
        for z, w in ((z2, 9), (z1, 7), (z1+(z2-z1)*.5, 4)):
            a, b = V3(A[i])*1, V3(A[j]); a.z = b.z = z; L.barreau(a, b, w, w, 'fer_noir', UZ)
        nrm = (0, -1, 0) if i == 0 else (1, 0, 0) if i == 1 else (0, 1, 0) if i == 2 else (-1, 0, 0); N = V3(nrm)
        for t in (.0, .34, .67, 1.):
            a = V3(A[i]).lerp(V3(A[j]), t); b = V3(B_[i]).lerp(V3(B_[j]), t); c = V3(D[i]).lerp(V3(D[j]), t)
            if 0 < t < 1: L.barreau(a+N*2, b+N*2, 6, 4, 'fer_noir', N); L.barreau(b+N*2, c+N*2, 6, 4, 'fer_noir', N)
            L.rivets([a.lerp(b, q)+N*4.5 for q in np.linspace(.06, .94, 6)], nrm, 2.6, 'bronze', True)
        L.rivets([V3(B_[i]).lerp(V3(B_[j]), q)+N*4+UZ*9 for q in np.linspace(.04, .96, 12)], nrm, 2.4, 'bronze', True)
    for i in range(4): L.barreau(B_[i], D[i], 7, 7, 'fer_noir', UZ); L.barreau(A[i], B_[i], 8, 8, 'fer_noir', UY)
    L.boite(cx-m-6, cx+m+6, cy-m-6, cy+m+6, z0-24, z0+2, 'fonte')
    L.fin()
tremie_carree(-650, 1305, 190, 975, 760, 420, 34)
def tremie_ronde(cx, cy, r, z2, z1, z0, m):
    L = Lot('Tremie_ronde'); O = (cx, cy, 0); n = 20
    L.rev([(m, z0), (r, z1), (r, z2)], O, UZ, 'tole', n, False); L.rev([(r-7, z2-120), (r-7, z2+1.5)], O, UZ, 'trou', n, False); L.rev([(r-8, z2), (r, z2)], O, UZ, 'fer_noir', n, False)
    for z in (z1, z1+(z2-z1)/2, z2-4): L.rev([(r-.5, z-5), (r+5, z-4), (r+5, z+4), (r-.5, z+5)], O, UZ, 'fer_noir', n, False)
    L.rev([(m+(r-m)*.5-.5, (z0+z1)/2-4), (m+(r-m)*.5+5, (z0+z1)/2), (m+(r-m)*.5+2, (z0+z1)/2+6)], O, UZ, 'fer_noir', n, False)
    for z in (z1+9, z2-14): L.rivets([(cx+(r+1)*math.cos(t), cy+(r+1)*math.sin(t), z) for t in np.arange(36)*2*math.pi/36 if True][::1], (0, -1, 0), 2.2, 'bronze', True)
    for t in np.arange(5)*2*math.pi/5+.4:
        d = V3((math.cos(t), math.sin(t), 0)); L.barreau(V3((cx, cy, z1))+d*(r+2), V3((cx, cy, z2))+d*(r+2), 7, 3, 'fer_noir', d)
    L.boite(cx-m-6, cx+m+6, cy-m-6, cy+m+6, z0-24, z0+2, 'fonte')
    L.fin()
tremie_ronde(-650, 1708, 182, 900, 660, 400, 32)
rapiecage(pan((-650, 1115, 0)), -60, 800, 100, 80, graine=3); rapiecage(pan((-460, 1305, 0), (1, 0, 0)), 40, 830, 70, 90, 'tole', graine=5)
# selles des trémies sur les longerons
L = Lot('Selles')
for x in (-650,):
    for y in (1105, 1505):
        for xx in (-840, -460): L.barreau((xx, y, 750), (xx, y+(16 if y < 1300 else -16), 775), 16, 16, 'fonte', UX)
for xx in (-835, -465): L.boite(xx-10, xx+10, 1690, 1730, 744, 790, 'fonte')
for xx, s in ((-870, 1), (-430, -1)):
    L.barreau((xx, 1708, 735), (xx+s*40, 1708, 760), 12, 12, 'fer_noir', UY)
L.fin()
# goulottes basses : registre à volant, couloir de tôle
def couloir(a, b, w, hh, nom='Couloir'):
    a, b = V3(a), V3(b); d = b-a; T = base3(a, d, UZ); L = Lot(nom); Lg_ = d.length
    L.boite(0, Lg_, -w/2, w/2, -3, 0, 'tole', T=T); [L.boite(0, Lg_, s*w/2-1.5, s*w/2+1.5, 0, hh, 'tole', T=T) for s in (-1, 1)]
    for k in np.linspace(0, Lg_, max(3, int(Lg_//55))):
        L.boite(k-2, k+2, -w/2-3.5, w/2+3.5, -6, -2, 'fer_noir', T=T); [L.boite(k-2, k+2, s*(w/2+1.5)-2, s*(w/2+1.5)+2, -4, hh+3, 'fer_noir', T=T) for s in (-1, 1)]
    L.boite(4, Lg_-2, -w/2+4, w/2-4, 0, 2.6, 'charbon', T=T)
    L.fin()
couloir((-650, 1305, 396), (-330, 1270, 185), 52, 24); couloir((-650, 1708, 376), (-958, 1708, 228), 48, 22)
for cx, cy, z, s in ((-650, 1305, 408, 1), (-650, 1708, 388, -1)):
    volant((cx+s*30, cy-78, z), (0, -1, 0), 30, 'peinture_rouge', 5)
    L = Lot('Registre'); L.cyl((cx+s*30, cy-85, z), (cx+s*30, cy-30, z), 3.5, 'acier', 8); L.boite(cx-30, cx+44*s if s > 0 else cx+30, cy-44, cy-30, z-12, z+12, 'fonte') if s > 0 else L.boite(cx-44, cx+30, cy-44, cy-30, z-12, z+12, 'fonte')
    L.boite(cx-34, cx+34, cy-34, cy+34, z-6, z-1, 'acier'); L.fin()
ancre('interaction', (-620, 1190, 140), (0, 1, 0), action='ouvrir_la_tremie')
L = Lot('Chaine_registre'); L.cyl((-591, 1227, 408), (-585, 1222, 142), 1.4, 'acier', 5); L.tube([(-585+9*math.cos(a), 1222, 134+9*math.sin(a)) for a in np.arange(9)*2*math.pi/9], 1.6, 'laiton', 5, True); L.fin()
vapeur((-335, 1270, 200), (.7, -.1, -.3), .45, .2, .5, 'suie', .35); vapeur((-960, 1708, 232), (-.6, 0, -.6), .4, .2, .5, 'suie', .2)
# ----- tête d'élévateur, perchée
for x in (-795, -470):
    for y in (1105, 1430): jambe(x, y, 746, 1062, 9, False, False)
    jambe(x, 945, 746, 1062, 9, False, False)
    poutre_i((x, 930, 746), (x, 1112, 746), 20, 12)
for x in (-870, -430): pass
L = Lot('Porte_tete')                                                                   # consoles vers l'avant
for x in (-795, -470):
    L.barreau((x, 1100, 600), (x, 945, 744), 10, 10, 'fer_noir', UX); L.barreau((x, 1105, 620), (x, 1105, 760), 8, 8, 'fer_noir', UX)
L.fin()
poutre_treillis((-810, 945, 1010), (-455, 945, 1010), 40, 16); poutre_treillis((-810, 1430, 1010), (-455, 1430, 1010), 40, 16)
plancher(-810, -455, 1105, 1445, 1056, 'plaque_sol', 3, col=False)
def paroi(Mx, l, z0, h, baies, graine): mur_tole(Mx, l, h, baies, z0, 90, 'tole', 12, None, .35, graine, col=False)
b1 = [baie(-70, 1105, 70, 90, 'cintre'), baie(80, 1105, 60, 80, 'arc')]; A_ = pan((-640, 930, 0)); paroi(A_, 320, 1090, 190, b1, 3); [fenetre(A_, b, (2, 3), graine=4, allumee=.7, retrait=7) for b in b1]
b2 = [baie(-90, 1110, 56, 56, 'rond'), baie(90, 1100, 90, 100, 'droit')]; A_ = pan((-800, 1185, 0), (-1, 0, 0)); paroi(A_, 510, 1056, 224, b2, 6); [fenetre(A_, b, (2, 2), graine=9, allumee=.5, retrait=7) for b in b2]
A_ = pan((-640, 1445, 0), (0, 1, 0)); b3 = [baie(0, 1110, 80, 90, 'arc')]; paroi(A_, 320, 1056, 224, b3, 8); fenetre(A_, b3[0], (3, 3), graine=2, retrait=7)
A_ = pan((-480, 1265, 0), (1, 0, 0)); b4 = [baie(0, 1105, 120, 110, 'droit')]; paroi(A_, 360, 1056, 224, b4, 11); fenetre(A_, b4[0], (4, 3), graine=12, allumee=.8, retrait=7)
L = Lot('Cadre_tete')
for x in (-800, -480):
    for y in (932, 1443): L.boite(x-6, x+6, y-6, y+6, 1040, 1282, 'fer_noir')
for x in (-480,): L.boite(x-5, x+5, 932, 1085, 1270, 1282, 'fer_noir'); L.boite(x-6, x+6, 1079, 1091, 1040, 1282, 'fer_noir')
for y in (930, 1445): L.boite(-806, -474, y-6, y+6, 1276, 1288, 'fer_noir')
L.boite(-800, -760, 930, 946, 1040, 1095, 'tole')
# pignon du toit et faîtière
for y in (932, 1443):
    L.add('tole', [(-800, y, 1282), (-480, y, 1282), (-640, y, 1372)], [(0, 1, 2)] if y < 1000 else [(2, 1, 0)])
    for x in (-720, -640, -560): L.boite(x-3, x+3, y-3, y+3, 1282, 1282+90*(1-abs(x+640)/160), 'fer_noir')
L.boite(-645, -635, 905, 1470, 1368, 1380, 'zinc'); L.fin()
pp = math.degrees(math.atan2(90, 160))
pan_zinc(pan((-826, 1188, 1270), (-1, 0, 0)), 560, 186, pp, graine=21, usure=.2, faite=False, col=False)
pan_zinc(pan((-454, 1188, 1270), (1, 0, 0)), 560, 186, pp, graine=22, usure=.1, faite=False, col=False)
ventilateur((-640, 1300, 1362), 22, 56, (-1, 0, 0), 1.6)
L = Lot('Paratonnerre'); L.cyl((-640, 960, 1370), (-640, 960, 1438), 3.2, 'fer_noir', 6); L.rev([(8, 0), (8, 4), (2, 7)], (-640, 960, 1394), UZ, 'cuivre', 8); L.boite(-642, -592, 958.8, 961.2, 1418, 1434, 'peinture_rouge'); L.fin()
lampe((-640, 1150, 1210), 120, (1., .6, .25), 9, groupe='atelier')
couloir((-640, 1020, 1108), (-640, 1215, 975), 50, 26, 'Chute_tremie1')
couloir((-640, 1435, 1062), (-650, 1640, 912), 46, 30, 'Chute_tremie2')
L = Lot('Tirant_chute'); L.cyl((-640, 1440, 1180), (-647, 1570, 966), 2, 'fer_noir', 6); L.fin()
# treuil de secours sur potence, au-dessus de la rue du Gel
palan(pan((-800, 1360, 0), (-1, 0, 0)), 0, 1250, 120, 320)
echelle(pan((-650, 1900, 0), (0, 1, 0)), 232, 0, 720, 42, 6)

# =============== 7. LE TAS SOUS AUVENT (est, arrière)
def hauteur(x, y, x0, x1, y0, y1, H, sommets):
    h = 0.
    for sx, sy, sh, pe in sommets: h = max(h, sh-math.hypot(x-sx, y-sy)*pe)
    return max(0., min(H, h))
def tas(nom, x0, x1, y0, y1, H, sommets, nx=26, ny=26, blocs=300):
    xs = np.linspace(x0, x1, nx); ys = np.linspace(y0, y1, ny); Z = np.zeros((ny, nx))
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            h = hauteur(x, y, x0, x1, y0, y1, H, sommets); Z[j, i] = h+(U(-17, 17) if h > 6 else 0)
    V = [(x+U(-7, 7)*(0 < i < nx-1), y+U(-7, 7)*(0 < j < ny-1), max(.6, Z[j, i])) for j, y in enumerate(ys) for i, x in enumerate(xs)]
    F = []
    for j in range(ny-1):
        for i in range(nx-1):
            a = j*nx+i; q = (a, a+1, a+nx+1, a+nx)
            if max(Z[j, i], Z[j, i+1], Z[j+1, i], Z[j+1, i+1]) < 2: continue
            F += [(q[0], q[1], q[2]), (q[0], q[2], q[3])] if rng.random() < .5 else [(q[0], q[1], q[3]), (q[1], q[2], q[3])]
    L = Lot(nom); L.add('charbon', V, F)
    for k in range(blocs):
        for essai in range(8):
            x, y = U(x0+10, x1-10), U(y0+10, y1-10); h = hauteur(x, y, x0, x1, y0, y1, H, sommets)
            if h > 2 or rng.random() < .12: break
        r = U(17, 27) if k % 13 == 0 else U(4, 10) if h > 40 else U(5, 14); p = np.array((x, y, max(r*.45, h+r*.1)))
        O = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float)*r*rng.uniform(.55, 1.25, (6, 1))+rng.uniform(-r*.3, r*.3, (6, 3))+p
        L.add('charbon', O, [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)])
    for o in L.fin(): pass
    for sx, sy, sh, pe in sommets:
        for k, f in enumerate((.75, .45)):
            r = min(sh, H)*(1-f*.7)/pe*.62
            boite_col((sx, sy, min(sh, H)*f*.5), (min(2*r, x1-x0), min(2*r, y1-y0), min(sh, H)*f))
tas('Tas_gros', 268, 936, 742, 1295, 370, [(700, 1040, 420, .9), (520, 920, 250, .78), (880, 1180, 340, .9), (360, 1060, 140, .7)], 26, 22, 200)
tas('Tas_pois', 268, 936, 1325, 1892, 300, [(660, 1640, 330, .95), (820, 1430, 230, .9), (430, 1760, 170, .8)], 22, 20, 120)
tas('Tas_epars', 150, 420, 620, 920, 46, [(300, 800, 52, .42), (220, 900, 44, .5)], 12, 12, 60)
# cloisons de la case : plaques entre vieux rails
def cloison_fer(a, b, h, graine):
    a, b = V3(a), V3(b); d = (b-a).normalized(); nrm = V3((-d.y, d.x, 0)); L = Lot('Cloison_tas'); l = (b-a).length; k = max(2, int(round(l/130)))
    g = np.random.default_rng(graine)
    for i in range(k+1):
        p = a+d*l*i/k; L.barreau(p, p+UZ*(h+g.uniform(6, 30)), 11, 8, 'fer_noir', d); L.rev([(9, -1), (7, 4)], p, UZ, 'fonte', 8)
    for i in range(k):
        p = a+d*l*i/k; q = a+d*l*(i+1)/k
        for j in range(3):
            hh = h/3; m = 'tole_rouillee' if g.random() < .4 else 'tole'; L.barreau(p+UZ*(j*hh+hh*.5), q+UZ*(j*hh+hh*.5+g.uniform(-3, 3)), 4, hh-3, m, UZ)
        L.rivets([p+d*7+UZ*z+nrm*s*2.5 for z in np.arange(20, h, h/3) for s in (-1, 1)], nrm, 2.4, 'bronze', True)
    L.col(min(a.x, b.x)-5, max(a.x, b.x)+5, min(a.y, b.y)-5, max(a.y, b.y)+5, 0, h); L.fin()
cloison_fer((946, 725, 0), (946, 1900, 0), 250, 1); cloison_fer((262, 1310, 0), (940, 1310, 0), 190, 2); cloison_fer((262, 1903, 0), (946, 1903, 0), 250, 3)
cloison_fer((600, 733, 0), (946, 733, 0), 120, 4)
# auvent : colonnes, fermes, pans de tôle dépareillés
ax0, ax1, ah, af = 262, 915, 560, 210
for y in (720, 1310, 1900):
    colonne((ax0, y, 0), ah, 12, 'fonte', 4, 44, n=8); colonne((ax1-4, y, 0), ah, 12, 'fonte', 2, 44, n=8)
    ferme((ax0-10, y, ah), (ax1+6, y, ah), af, 'fer_noir', 5)
L = Lot('Pannes')
acx = (ax0+ax1)/2; demi = (ax1-ax0)/2
for x in (ax0-5, ax0+demi*.5, acx, ax1-demi*.5, ax1):
    z = ah+af*(1-abs(x-acx)/(demi+8))+4; L.boite(x-5, x+5, 690, 1925, z-4, z+5, 'fer_noir')
for x in (ax0, ax1-4): L.boite(x-6, x+6, 720, 1900, ah-30, ah-12, 'fer_noir')
L.fin()
pa = math.degrees(math.atan2(af, demi)); course = demi+40
for y, ly, gr, us in ((900, 410, 31, .5), (1520, 330, 33, .25), (1820, 230, 34, .1)):
    pan_zinc(pan((ax0-40, y, ah-10), (-1, 0, 0)), ly, course, pa, graine=gr, usure=us, mat='tole_rouillee' if gr == 33 else 'zinc', faite=False, col=False)
for y, ly, gr, us in ((960, 540, 41, .15), (1590, 660, 42, .35)):
    pan_zinc(pan((937, y, ah-10), (1, 0, 0)), ly, demi+22, math.degrees(math.atan2(af, demi)), graine=gr, usure=us, faite=False, col=False)
L = Lot('Faitage')
L.boite(acx-9, acx+9, 690, 1925, ah+af+6, ah+af+14, 'zinc')
for y in np.arange(760, 1880, 95): L.boite(acx-40, acx-36, y-2, y+2, ah+af-18, ah+af+54, 'fer_noir'); L.boite(acx+36, acx+40, y-2, y+2, ah+af-18, ah+af+54, 'fer_noir')
for s in (-1, 1): L.add('zinc', [(acx, 735, ah+af+90), (acx, 1885, ah+af+90), (acx+s*66, 1885, ah+af+52), (acx+s*66, 735, ah+af+52)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)])
for y in (736, 1884): L.add('tole', [(acx, y, ah+af+90), (acx+66, y, ah+af+52), (acx-66, y, ah+af+52)], [(0, 1, 2), (2, 1, 0)])
L.fin()
gouttiere(pan((ax0-40, 1310, 0), (-1, 0, 0)), 1200, ah-14, 8, 'zinc', graine=5, glacons=False)
descente(pan((ax0, 706, 0)), -28, 0, ah-20, r=6, y=-4)
lanterne((560, 718, 562), 150, 110, 10)
affiche(pan((940, 729, 0)), -110, 62, 'graf_tient', 46, cadre=None, y=-1)
# tambour à calibres : grésil, pois, gros ; manivelle et couple de roues 48/16 module 4
a_, b_ = V3((330, 650, 104)), V3((505, 650, 88)); d_ = (b_-a_).normalized()
L = Lot('Tambour', repere(a_, d_))
for z0, z1, pz, ray in ((0, 58, 9, 1.1), (58, 116, 15, 1.4), (116, 176, 26, 2.0)):
    for t in np.arange(int(2*math.pi*34/pz))*(pz/34): L.tube([(34*math.cos(t), 34*math.sin(t), z0), (34*math.cos(t), 34*math.sin(t), z1)], ray, 'tole', 4)
    for z in np.arange(z0, z1+1, pz*1.6): L.rev([(33, z-1), (35.4, z), (33, z+1)], (0, 0, 0), UZ, 'tole', 18, False)
    L.rev([(33, z1-3), (37, z1-2), (37, z1+2), (33, z1+3)], (0, 0, 0), UZ, 'fer_noir', 18, False)
L.rev([(3.4, -20), (3.4, 190)], (0, 0, 0), UZ, 'acier_poli', 8)
for z in (2, 174): [L.barreau((0, 0, z), (34*math.cos(t), 34*math.sin(t), z), 4, 3, 'fer_noir', UZ) for t in np.arange(4)*math.pi/2]
O = L.fin(); anime(O, Matrix(), a_, d_, 'tourne', .2, nom='tambour')
Mr = repere(a_-d_*12, d_); roue('Roue_tambour', .4, 48, 3, Mr, 'laiton', tours=.2, bras=5, trou=3.4)
M2, ph = engrener(Mr, .4, 48, 16, math.pi*.75); roue('Pignon_manivelle', .4, 16, 3, M2, 'acier', tours=-.6, trou=1.6, bras=0)
p2 = M2.translation
L = Lot('Manivelle'); q = p2-d_*9; L.cyl(p2+d_*8, q, 1.6, 'acier_poli', 8); L.barreau(q, q+V3((0, 0, 18)), 3.6, 2, 'fonte', d_); L.cyl(q+V3((0, 0, 18)), q+V3((-13, 0, 18)), 2.4, 'laiton', 8); O = L.fin(); anime(O, Matrix(), p2, d_, 'tourne', -.6, nom='manivelle')
L = Lot('Bati_tambour')
for x, z in ((318, 102), (519, 84)):
    for s in (-1, 1): L.barreau((x, 650+s*44, 0), (x, 650+s*5, z), 7, 7, 'fer_noir', UX)
    L.rev([(7, -5), (7, 5)], (x, 650, z+ (1.2 if x < 400 else 0)), d_, 'bronze', 10)
L.cyl((318, 612, 30), (519, 612, 30), 3, 'fer_noir', 6); L.cyl((318, 688, 30), (519, 688, 30), 3, 'fer_noir', 6)
L.cyl((p2.x, p2.y, p2.z), (318, 650, 102), 3, 'fer_noir', 6)
for i in range(3):                                                                  # trois caisses sous les trois mailles
    x = 342+i*56; L.boite(x-24, x+24, 628, 672, 0, 3, 'tole', '-z')
    for dx, dy, ex, ey in ((-24, 0, 3, 44), (21, 0, 3, 44)): L.boite(x+dx, x+dx+ex, 628, 672, 2, 30, 'tole_rouillee' if i == 1 else 'tole')
    for yy in (628, 669): L.boite(x-24, x+24, yy, yy+3, 2, 30, 'tole_rouillee' if i == 1 else 'tole')
    L.boite(x-20, x+20, 632, 668, 3, 14+i*4, 'charbon')
L.col(310, 530, 606, 694, 0, 130); L.fin()
ancre('interaction', (p2.x-14, p2.y-26, 100), (0, 1, 0), action='tourner_le_crible'); ancre('poste', (p2.x-10, p2.y-75, 0), (.2, 1, 0), metier='cribleur')
# seaux et fléau du seau, à l'angle de l'auvent
def seau(x, y, plein=True, h=30, r=13):
    L = Lot('Seau'); L.rev([(r*.78, 0), (r*.82, 1.5), (r, h), (r*1.07, h+1), (r*.95, h+2), (r*.9, h-4), (r*.72, 3)], (x, y, 0), UZ, 'tole' if x % 3 else 'tole_rouillee', 12, False)
    L.rev([(r*.83, 1), (.1, 1.2)], (x, y, 0), UZ, 'fer_noir', 12, False)
    for z in (h*.25, h*.75): L.rev([(r*(.82+.18*z/h)+1, z-1.4), (r*(.82+.18*z/h)+1, z+1.4)], (x, y, 0), UZ, 'fer_noir', 12, False)
    if plein: L.rev([(r*.9, h-4), (r*.55, h+5), (.1, h+9)], (x, y, 0), UZ, 'charbon', 9, False)
    L.tube([(x-r, y, h), (x-r*.7, y-4, h+9), (x, y-6, h+13), (x+r*.7, y-4, h+9), (x+r, y, h)], .8, 'acier', 5); L.fin()
for x, y, p in ((225, 560, True), (258, 572, True), (240, 600, False), (292, 548, True), (215, 705, False)): seau(x, y, p)
L = Lot('Fleau_seau'); L.barreau((262, 710, 236), (150, 710, 236), 6, 6, 'fer_noir', UZ); L.barreau((258, 710, 180), (185, 710, 233), 4, 4, 'fer_noir', UY); L.cyl((158, 710, 236), (158, 710, 212), 1.2, 'acier', 6); L.fin()
L = Lot('Balance_seau'); L.boite(114, 202, 707, 713, 207, 213, 'acier')
for x in (118, 198):
    for s in (-1, 1): L.cyl((x, 710, 210), (x+s*15, 710, 140), .8, 'acier', 5)
    L.rev([(21, 0), (22, 3), (19, 3.4), (.1, 1.6)], (x, 710, 137), UZ, 'tole' if x < 150 else 'fer_noir', 14)
L.rev([(7, 0), (8, 10), (3, 13), (2, 17)], (198, 710, 139), UZ, 'fonte', 10); L.boite(156.8, 159.2, 705.6, 707, 213, 244, 'laiton')
O = L.fin(); anime(O, Matrix(), (158, 710, 210), (0, 1, 0), 'bat', .35, .06, nom='balance_seau')
ancre('file', (110, 690, 0), (1, 0, 0), rang=0); ancre('file', (20, 690, 0), (1, 0, 0), rang=1); ancre('file', (-70, 690, 0), (1, 0, 0), rang=2)

# =============== 8. ENCEINTE, rue du Gel et arrière ; wagonnet
def muret(Mx, l, h, graine, rails=True):
    mur(Mx, l, h, [], 'brique', 26, interieur='brique', arcs=None, chants='gdh', pas=130)
    soubassement(Mx, l, 56, 6, 'pierre')
    L = Lot('Chaperon', Mx); L.bande([(-2, h), (6, h), (6, h+6), (0, h+12)], -l/2-3, l/2+3, 'pierre'); L.boite(-l/2-3, l/2+3, 0, 29, h, h+10, 'pierre')
    k = max(2, int(l//150)+1)
    for x in np.linspace(-l/2+14, l/2-14, k):
        L.boite(x-14, x+14, -7, 1, 56, h-6, 'brique'); L.boite(x-16, x+16, -9, 2, h-6, h+18, 'pierre')
        if rails: L.boite(x-2, x+2, 6, 14, h+10, h+74, 'fer_noir'); L.rev([(4, 0), (.2, 14)], (x, 10, h+72), UZ, 'bronze', 6)
    if rails:
        for z in (h+28, h+62): L.boite(-l/2+10, l/2-10, 9, 12, z, z+3, 'fer_noir')
        for x in np.arange(-l/2+26, l/2-20, 17): L.cyl((x, 10.5, h+8), (x, 10.5, h+66+6*math.sin(x*.07)), 1.2, 'fer_noir', 5)
    L.fin()
Og = lambda y: pan((-962, y, 0), (-1, 0, 0))
muret(Og(640), 180, 190, 1); muret(Og(980), 250, 190, 2); muret(Og(1505), 800, 150, 3)
rapiecage(Og(980), 30, 90, 70, 55, 'refractaire', 4); rapiecage(Og(1505), -210, 70, 90, 60, 'tole_rouillee', 6)
porte_conduites(Og(1505), 800, z=104, gaz=False, graine=7, pas=190)
affiche(Og(980), -30, 118, 'coup_lampes', 50); boite_livrets(Og(640), -20, 118); affiche(Og(1505), 260, 120, 'ref_tare', 56, y=-1)
applique(Og(1105), 0, 265, 'hublot', 60, 7) if False else None
L = Lot('Poteaux_porte'); [L.boite(-970, -944, y-9, y+9, 0, 262, 'fonte', '-z', col=True) for y in (738, 846)]; L.boite(-964, -950, 738, 846, 252, 266, 'fer_noir'); L.fin()
applique(Og(792), 0, 250, 'gaz', 70, 8, 16)
Ar_ = lambda x: pan((x, 1914, 0), (0, 1, 0))
muret(Ar_(-650), 620, 190, 8); muret(Ar_(-40), 560, 230, 9, False); muret(Ar_(600), 700, 260, 10, False)
rapiecage(Ar_(-40), -90, 100, 90, 70, 'refractaire', 9)
# mur mitoyen haut derrière la guérite
muret(pan((940, 540, 0), (-1, 0, 0)), 340, 300, 11, False)
rayonnage(pan((938, 510, 0), (-1, 0, 0)), 0, 180, 190, 4, 40, True, 3)
applique(pan((941, 640, 0), (-1, 0, 0)), 0, 255, 'abat', 80, 8, 30)
# wagonnet sous la goulotte, sur sa voie de 60
L = Lot('Voie')
for y in (1240, 1300): L.boite(-560, 90, y-2.5, y+2.5, .2, 7, 'acier', '-z')
for x in np.arange(-550, 90, 46): L.boite(x-5, x+5, 1225, 1315, .1, 2.6, 'fer_noir', '-z')
L.boite(-572, -560, 1230, 1310, 0, 26, 'fonte', '-z'); L.fin()
def wagonnet(cx, plein):
    L = Lot('Wagonnet'); cy = 1270
    B_ = [(cx-44, cy-32, 46), (cx+44, cy-32, 46), (cx+44, cy+32, 46), (cx-44, cy+32, 46)]; A = [(cx-64, cy-46, 120), (cx+64, cy-46, 120), (cx+64, cy+46, 120), (cx-64, cy+46, 120)]
    Ai = [(x*.97+cx*.03, y*.95+cy*.05, 119) for x, y, z in A]
    L.add('tole', A+B_, [(4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3), (7, 6, 5, 4)])
    L.add('tole', Ai+B_, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    for i in range(4): L.barreau(A[i], A[(i+1) % 4], 6, 5, 'fer_noir', UZ); L.barreau(A[i], B_[i], 6, 3, 'fer_noir', UY)
    for i in range(4): a, b = V3(A[i]), V3(A[(i+1) % 4]); L.rivets([a.lerp(b, t)+UZ*2.6 for t in np.linspace(.1, .9, 6)], UZ, 2.2, 'bronze', True)
    L.boite(cx-58, cx+58, cy-28, cy+28, 34, 46, 'fonte')
    for x in (cx-36, cx+36):
        L.cyl((x, 1232, 23), (x, 1308, 23), 3.4, 'acier', 8); L.boite(x-6, x+6, cy-24, cy+24, 23, 36, 'fonte')
        for y in (1240, 1300): L.rev([(19, -3), (17, 3), (8, 4)], (x, y, 23), (0, -1 if y < 1270 else 1, 0), 'fonte', 14); L.rev([(21, -5), (20, -3)], (x, y, 23), (0, -1 if y < 1270 else 1, 0), 'acier', 14)
    L.cyl((cx+64, cy-30, 116), (cx+86, cy-30, 128), 2, 'acier', 6); L.cyl((cx+64, cy+30, 116), (cx+86, cy+30, 128), 2, 'acier', 6); L.cyl((cx+86, cy-30, 128), (cx+86, cy+30, 128), 2.6, 'laiton', 8)
    L.col(cx-64, cx+64, cy-46, cy+46, 0, 122); L.fin()
    if plein: tas('Charge', cx-56, cx+56, cy-40, cy+40, 1, [(cx, cy, 1, 0)], 3, 3, 0) if False else None
    L = Lot('Charge'); 
    for k in range(70 if plein else 14):
        r = U(6, 12); p = np.array((cx+U(-44, 44), cy+U(-28, 28), (114 if plein else 52)+U(-6, 10)*(plein)))
        O = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float)*r*rng.uniform(.6, 1.2, (6, 1))+p
        L.add('charbon', O, [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)])
    if plein: L.boite(cx-63, cx+63, cy-45, cy+45, 104, 114, 'charbon')
    L.fin()
wagonnet(-285, True); wagonnet(-90, False)
# sous les trémies : fines tombées, brasero du soutier (bloc gelé), masse et barres à dévoûter
tas('Fines_tremie1', -640, -520, 1155, 1232, 16, [(-585, 1195, 20, .36)], 7, 6, 34)
tas('Fines_tremie2', -840, -690, 1640, 1780, 24, [(-765, 1700, 30, .4)], 8, 7, 40)
L = Lot('Brasero_soutier'); bx, by = -530, 1610
for a in np.arange(3)*2*math.pi/3: L.cyl((bx+26*math.cos(a), by+26*math.sin(a), 0), (bx+17*math.cos(a), by+17*math.sin(a), 46), 2.4, 'fer_noir', 6)
L.rev([(17, 42), (24, 72), (25, 74), (22, 73), (16, 46)], (bx, by, 0), UZ, 'tole_rouillee', 12, False); L.rev([(16, 46), (.1, 47)], (bx, by, 0), UZ, 'fer_noir', 12, False)
L.rev([(21, 66), (12, 74), (.1, 76)], (bx, by, 0), UZ, ('braise', .7), 9, False)
for i in range(7): a = i*.9; L.boite(bx+10*math.cos(a)-4, bx+10*math.cos(a)+4, by+10*math.sin(a)-4, by+10*math.sin(a)+4, 70, 77, 'charbon')
L.col(bx-26, bx+26, by-26, by+26, 0, 76); L.fin()
lampe((bx, by, 96), 60, (1., .42, .12), 5, groupe='forge'); vapeur((bx, by, 82), (0, 0, 1), .25, .12, .6, 'braises', .4)
ancre('interaction', (bx-40, by, 70), (1, 0, 0), action='se_chauffer'); ancre('poste', (-600, 1230, 0), (0, 1, 0), metier='soutier')
L = Lot('Ratelier_barres')
for x in (-858, -790): L.cyl((x, 1516, 0), (x, 1516, 122), 3, 'fer_noir', 6)
L.cyl((-866, 1516, 112), (-440-340, 1516, 112), 2.4, 'fer_noir', 6); L.cyl((-858, 1503, 112), (-858, 1516, 112), 2, 'fer_noir', 6)
for i, x in enumerate((-846, -828, -808)): L.cyl((x, 1490, .5), (x+3, 1514, 190-i*14), 1.6, 'acier', 6); L.rev([(3.4, 0), (3.4, 9)], (x+3, 1514, 188-i*14), UZ, 'laiton', 7)
L.cyl((-800, 1482, 6), (-794, 1515, 118), 2, 'acier', 6); L.boite(-810, -788, 1472, 1490, 0, 14, 'fonte')
L.col(-866, -780, 1490, 1525, 0, 125); L.fin()
# pelles, barres à dévoûter
def pelle(p, q):
    p, q = V3(p), V3(q); L = Lot('Pelle'); L.cyl(p, q, 2, 'acier', 8); d = (p-q).normalized(); L.barreau(p-d*2, p+d*30, 26, 2, 'fer_noir', (0, -1, .2)); L.cyl(q+V3((-9, 0, 0)), q+V3((9, 0, 0)), 2.2, 'laiton', 8); L.fin()
pelle((258, 1150, 24), (262, 1133, 150)); pelle((380, 728, 24), (392, 722, 150))
lanterne((-420, 1105, 420), 280, 100, 10) if False else None
applique(pan((-416, 1505, 0), (1, 0, 0)), 0, 268, 'abat', 90, 9, 30)
applique(pan((-417, 1093, 0), (0, -1, 0)), 0, 262, 'abat', 60, 7, 26)


# =============== 9. GRUE À BENNE sur la tour du compte : la roue de câble dit « charbon » de la rue
TB, TT = V3((795, 165, 0)), V3((250, 640, 0)); ud = (TT-TB).normalized(); ax_ = V3((-ud.y, ud.x, 0))
def PG(s, z, k=0.): return TB+ud*s+ax_*k+UZ*z
lg_ = (TT-TB).length
L = Lot('Plateforme_grue'); L.boite(655, 935, 25, 305, 782, 802, 'plaque_sol'); L.boite(660, 930, 30, 300, 770, 784, 'fonte')
for k in (-30, 30):
    L.barreau(PG(-30, 800, k), PG(0, 1140, k*.25), 11, 11, 'peinture_rouge', ax_); L.barreau(PG(55, 800, k), PG(0, 1140, k*.25), 8, 8, 'fer_noir', ax_)
L.cyl(PG(0, 1140, -22), PG(0, 1140, 22), 6, 'acier_poli', 8); L.fin()
L = Lot('Fleche_grue')
for k in (-22, 22):
    a, b, c, d = PG(20, 815, k), PG(lg_+15, 965, k*.4), PG(20, 885, k), PG(lg_+15, 990, k*.4)
    L.barreau(a, b, 10, 10, 'peinture_rouge', ax_); L.barreau(c, d, 8, 8, 'peinture_rouge', ax_)
    for i in range(8):
        t, t2, tm = i/8, (i+1)/8, (i+.5)/8
        L.barreau(a.lerp(b, t), c.lerp(d, tm), 4, 3, 'fer_noir', ax_); L.barreau(c.lerp(d, tm), a.lerp(b, t2), 4, 3, 'fer_noir', ax_)
for i in range(1, 5):
    t = i/4.1; L.barreau(PG(20, 815, -22).lerp(PG(lg_+15, 965, -9), t), PG(20, 815, 22).lerp(PG(lg_+15, 965, 9), t), 5, 5, 'fer_noir', UZ)
L.cyl(PG(0, 1140), PG(lg_-20, 978), 2.2, 'acier', 5); L.cyl(PG(0, 1140), PG(-165, 870), 2.2, 'acier', 5)         # haubans
L.barreau(PG(20, 830), PG(-175, 860), 12, 12, 'fer_noir', ax_)
for i in range(3): L.boite(-27, 27, -30, 30, i*19, i*19+17, 'fonte', T=base3(PG(-165, 800), ud, UZ))
L.cyl(PG(-165, 855), PG(-165, 875), 3, 'fer_noir', 6)
L.fin()
def roue_cable(nom, c, r, mat):
    L = Lot(nom)
    L.rev([(r-12, -8), (r+3, -8), (r-5, -3), (r-5, 3), (r+3, 8), (r-12, 8), (r-12, -8)], c, ax_, mat, 28, False)
    for i in range(8):
        a = i*math.pi/4; L.barreau(c, c+(ud*math.cos(a)+UZ*math.sin(a))*(r-10), 8, 5, mat, ax_)
    L.rev([(14, -14), (14, 14)], c, ax_, 'bronze', 12); L.rev([(5, -28), (5, 28)], c, ax_, 'acier_poli', 8); return L.fin()
W1, W2 = PG(0, 1140), PG(lg_+15, 965)
roue_cable('Roue_tete_grue', W1, 100, 'fonte'); roue_cable('Roue_bec_grue', W2, 52, 'laiton_mat')
# treuil : tambour sur le toit, vérin à vapeur alimenté par la conduite de la façade
D = PG(60, 842)
L = Lot('Treuil_grue'); L.rev([(34, -30), (34, -26), (22, -24), (22, 24), (34, 26), (34, 30)], D, ax_, 'fer_noir', 16)
L.rev([(25, -20), (25, 20)], D, ax_, 'acier', 16, False)
for k in (-40, 40): L.barreau(PG(60, 800, k), PG(60, 842, k), 22, 8, 'fonte', ax_)
L.cyl(PG(60, 842, -44), PG(60, 842, 44), 5, 'acier_poli', 8); L.fin()
L = Lot('Verin_treuil'); L.cyl((892, 120, 800), (892, 120, 880), 24, 'laiton_mat', 14); L.cyl((892, 120, 876), (892, 120, 886), 29, 'fonte', 14)
L.cyl((892, 120, 880), (892, 120, 925), 4, 'acier_poli', 8); L.barreau((892, 120, 922), tuple(PG(60, 842, -40)), 6, 4, 'acier', UZ); L.fin()
conduite([(915, 24, 330), (915, -12, 350), (918, -12, 770), (918, 30, 830), (892, 100, 840)], 6, 'cuivre', coude=14)
vapeur((892, 120, 930), (0, 0, 1), .3, .3, .6, 'vapeur')
L = Lot('Cable_grue'); L.cyl(PG(60, 876), PG(0, 1240), 1.8, 'acier', 5); L.cyl(PG(0, 1240), PG(lg_+15, 1017), 1.8, 'acier', 5); L.fin()
# benne preneuse : deux coquilles entrouvertes, pleines, qui se balancent au bout du câble
H0 = PG(lg_+67, 0); zc = 648.
L = Lot('Benne'); L.cyl((H0.x, H0.y, 965), (H0.x, H0.y, zc+28), 3.2, 'acier', 6)
L.rev([(9, zc+18), (16, zc+24), (16, zc+38), (6, zc+46)], (H0.x, H0.y, 0), UZ, 'fonte', 10)
for sg in (-1, 1):
    prof = [(8, -18), (62, -22), (76, -55), (70, -92), (42, -122), (5, -140)]
    V = [tuple(H0+ud*(sg*a)+ax_*k+UZ*(zc+b)) for k in (-48, 48) for a, b in prof]; n = len(prof)
    L.add('tole_rouillee', V, [(i, i+1, n+i+1, n+i) for i in range(n-1)]+[(n+i, n+i+1, i+1, i) for i in range(n-1)])
    for k in (-48, 48):
        Q = [H0+ud*(sg*a)+ax_*k+UZ*(zc+b) for a, b in prof]
        L.add('tole', [tuple(q) for q in Q], [tuple(range(n)), tuple(range(n-1, -1, -1))])
        for a_, b_ in zip(Q, Q[1:]): L.barreau(a_, b_, 7, 7, 'fer_noir', ax_)
        L.barreau(H0+ax_*(k*.3)+UZ*(zc+30), Q[1], 7, 5, 'fer_noir', ax_); L.barreau(H0+ax_*(k*.3)+UZ*(zc+22), H0+ax_*k+UZ*(zc-18)+ud*(sg*10), 5, 4, 'fer_noir', ax_)
    for j in range(5):
        c_ = H0+ud*(sg*U(14, 48))+ax_*U(-32, 32)+UZ*(zc-U(20, 40)); rr = U(14, 24)
        O = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float)*rr+np.array(c_)
        L.add('charbon', O, [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)])
L.cyl(H0+ax_*-50+UZ*(zc-18), H0+ax_*50+UZ*(zc-18), 4.5, 'acier', 8)
O = L.fin(); anime(O, Matrix(), (H0.x, H0.y, 965), tuple(ax_), 'bat', .11, .028, nom='benne')

# =============== 10. SOL DE COUR : ornières noires, houille répandue, brouettes
def orniere(pts, w, z=.9):
    for a, b in zip(pts, pts[1:]):
        a, b = V3((*a, z)), V3((*b, z)); d = (b-a); n = max(2, int(d.length//60)); nn = V3((-d.y, d.x, 0)).normalized()
        P_ = [a.lerp(b, i/n)+nn*U(-6, 6) for i in range(n+1)]
        for i in range(n):
            w0, w1 = w*U(.6, 1.2), w*U(.6, 1.2)
            S2.add('charbon', [tuple(P_[i]-nn*w0), tuple(P_[i+1]-nn*w1), tuple(P_[i+1]+nn*w1), tuple(P_[i]+nn*w0)], [(0, 1, 2, 3)])
S2 = Lot('Ornieres')
for dx in (-34, 34):
    orniere([(70+dx, 480), (60+dx, 820), (20+dx, 1140), (-100+dx, 1270)], 9, .9+dx*.002)
    orniere([(70+dx, 500), (160+dx, 700), (150+dx, 1000+dx)], 8, 1.1+dx*.002)
orniere([(-300, 1270), (-560, 1190)], 30, 1.3); orniere([(-280, 1340), (-330, 1750)], 22, 1.5); orniere([(320, 690), (500, 700)], 40, 1.7)
S2.fin()
tas('Repandu_grille', -925, -760, 640, 1000, 34, [(-900, 800, 40, .5), (-880, 930, 28, .4)], 7, 12, 30)
tas('Repandu_fond', -330, 60, 1800, 1885, 40, [(-200, 1880, 48, .55), (-20, 1890, 36, .5)], 12, 6, 26)
tas('Repandu_guerite', 560, 920, 440, 560, 26, [(760, 450, 34, .5)], 10, 6, 18)
def brouette(x, y, cap, plein=True):
    T = Matrix.Translation((x, y, 0))@R1(math.radians(cap), 4, 'Z'); P = lambda a, b, z: tuple(T@V3((a, b, z)))
    L = Lot('Brouette')
    V = [P(a, b, z) for z, lx, ly in ((36, 34, 22), (72, 50, 34)) for a, b in ((-lx, -ly), (lx, -ly), (lx, ly), (-lx, ly))]
    L.add('tole_rouillee', V, [(0, 3, 2, 1), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); L.add('tole', V, [(4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)])
    for i in range(4): L.barreau(V[4+i], V[4+(i+1) % 4], 4, 4, 'fer_noir', UZ)
    if plein: L.add('charbon', [V[4], V[5], V[6], V[7], P(-12, -6, 90), P(14, 8, 96)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)])
    for b in (-20, 20):
        L.barreau(P(72, b*.6, 20), P(-82, b*1.4, 62), 5, 5, 'fer_noir', UZ); L.barreau(P(-30, b, 0), P(-30, b, 46), 5, 5, 'fer_noir', UX)
        L.cyl(P(-72, b*1.35, 59), P(-92, b*1.45, 65), 3.4, 'laiton', 6)
    L.rev([(20, -5), (20, 5), (6, 6)], P(72, 0, 20), T.to_3x3()@UY, 'fonte', 14); L.cyl(P(72, -16, 20), P(72, 16, 20), 3, 'acier', 6); L.fin()
    boite_col((x, y, 40), (100, 70, 80), Matrix.Rotation(0, 4, 'Z')) if False else None
    q = [V3(P(a, 0, 0)) for a in (-60, 70)]; Lc = Lot('Col_brouette'); Lc.col(min(q[0].x, q[1].x)-22, max(q[0].x, q[1].x)+22, min(q[0].y, q[1].y)-22, max(q[0].y, q[1].y)+22, 0, 80); Lc.fin()
brouette(-190, 850, 70); brouette(150, 1500, 100); brouette(-330, 1800, -15, False)
# face arrière : contreforts de rail et conduite de purge à hauteur d'oeil
L = Lot('Contreforts_arriere')
for x in np.arange(-900, 940, 230):
    L.barreau((x, 1958, 0), (x, 1913, 170), 14, 12, 'fer_noir', UX); L.boite(x-13, x+13, 1944, 1972, -1, 9, 'fonte', '-z'); L.boulon((x, 1963, 9), UZ, 3.4)
L.fin()
conduite([(-920, 1925, 92), (900, 1925, 92)], 5, 'cuivre', coude=10)
for x in (-560, 120, 620): robinet((x, 1925, 92), (1, 0, 0), (0, 1, 0), 5)

cycle('repos', pas_g/(2*math.pi*Rp*t_t), pose)
exporter(dict(titre='Dépôt de charbon', resume='Trémies sur pieds, élévateur à godets, pont-bascule, tas sous auvent et guérite du peseur', metier='peseur', fiche='docs/energie/charbon-eau-cendres/arrivee-du-charbon.md'), taille=(1940, 1940, 1440),
         tolerer=('Fenetre_lueur', 'Fenetre_trou', 'Fenetre_toile', 'Porte_conduites_toile', 'Porte_conduites_laine_laitier', 'Graduation', 'Grille_laiton_mat', 'Grille_bronze', 'Compteur_email_blanc', 'Compteur_laiton'))   # lueurs, manchons et cadrans : tenus par leur châssis
