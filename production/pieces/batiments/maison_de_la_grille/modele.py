"""Maison de la grille (VIL-INT-GRIL) : permanence du délégué de la grille dix-sept (local), rue du Gel. Façade -Y vers la rue, face +X au nord.
Silhouette en quatre corps : la tour du vote (grille-porche, loge aux quatre colonnes, terrasse et trémie sur quatre poteaux), le logis à clocheton en retrait côté -X,
l'aile arrière à sheds, et l'élévateur à godets sur la face +X qui monte les billes à la trémie.
Cinq réponses : énergie 110 V (câble sur porcelaine, fusibles, moteur) ; vis 1:50 et denture 35/140 au module 8 ; chaîne, godets, billes, targette ; chaleur du moteur et fracas, poêle à houille des six sièges ; un commis graphite la glissière avant chaque scrutin."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('maison_de_la_grille', 'batiment')
from mathutils import Vector
rng = np.random.default_rng(17); pi = math.pi
RZ = lambda a: Matrix.Rotation(math.radians(a), 4, 'Z'); TR = lambda x, y, z: Matrix.Translation((x, y, z))

# ---------------------------------------------------------------- cotes
XA0, XA1, YA1, HA = -240, 450, 560, 880            # tour du vote
XB0, XB1, YB0, YB1, HB = -510, -240, 110, 560, 1350 # logis à clocheton, en retrait
XC0, XC1, YC1, HC = -510, 360, 1425, 520           # aile arrière
ZL = 340                                            # plancher de la loge et du balcon
TX, TY, ZT0, ZT1 = 0, 115, 1170, 1385              # trémie : axe, pointe, bord

def FACE(o, d): return pan(o, d)
# ---------------------------------------------------------------- murs de la tour du vote (avant)
CA = (XA0+XA1)/2; A = pan((CA, 0, 0)); lx = lambda x: x-CA
porte_b = baie_porte(lx(0), 'P3')
fen_d = baie(lx(315), 96, 120, 165, 'arc', 22)
fen_g = baie(lx(-190), 118, 52, 118, 'droit')
loge_b = baie(lx(0), ZL, 400, 450, 'arc', 75, passe=True, ceinture=34)
h1 = baie(lx(318), 420, 92, 190, 'cintre'); h2 = baie(lx(322), 668, 70, 110, 'arc', 14)
mur(A, XA1-XA0, HA, [porte_b, fen_d, fen_g, loge_b, h1, h2], 'brique', interieur='brique_vernissee', arcs='refractaire', chants='gdh', suie=.55)
porte(A, porte_b, 'ouverte', mat='peinture_bleue', graine=4, detail=1, fond=False)
for b, s in ((fen_d, 1), (fen_g, 2), (h1, 3), (h2, 5)): fenetre(A, b, petits=(3, 4) if b['l'] > 80 else (2, 3), graine=s, allumee=.8 if s in (1, 3) else .15, usure=.18, detail=1)
soubassement(A, XA1-XA0, 72, 7, baies=[porte_b], detail=1, onglets='d')
grille_barreaux((lx(315), -10, 178), 130, 176, 7, 1.6, Mx=A)
# pilastres qui descendent l'effort de la trémie
for x in (-222, 236, 430): pilastre(A, lx(x), 0 if x != -222 else 0, HA-60, 34, 13, 'brique', 'pierre', table=False)
bandeau(A, XA1-XA0, ZL-26, 'fer_noir', 'plat', baies=[loge_b])
corniche(A, XA1-XA0, HA-62, sail=34, h=62, genre='brique', onglets='d', pas=90)

# face +X de la tour (derrière l'élévateur), face arrière au-dessus de l'aile, retour côté logis
D = pan((XA1, YA1/2, 0), (1, 0, 0)); ly = lambda y: y-YA1/2
d1 = baie(ly(390), 170, 90, 150, 'arc', 16); d2 = baie(ly(400), 500, 130, 200, 'cintre'); d3 = baie(ly(70), 560, 56, 100, 'droit')
mur(D, YA1, HA, [d1, d2, d3], 'brique', chants='gdh', suie=.5)
for b, s in ((d1, 7), (d2, 8), (d3, 9)): fenetre(D, b, petits=(2, 4), graine=s, allumee=.5 if s == 8 else .1, usure=.3, detail=0)
soubassement(D, YA1, 72, 7, detail=1, onglets='g'); corniche(D, YA1, HA-62, sail=34, h=62, onglets='g', pas=90)
for y in (260, 530): pilastre(D, ly(y), 0, HA-62, 34, 12, table=False)
AR = pan(((XA0+XA1)/2, YA1, 0), (0, 1, 0)); ar1 = baie(-180, 640, 84, 150, 'arc', 14); ar2 = baie(60, 700, 120, 120, 'droit'); mur(AR, XA1-XA0, HA-HC+10, [ar1, ar2], 'brique', z=HC-10, chants='gd', col=False, suie=.6)
for b, s_ in ((ar1, 31), (ar2, 33)): fenetre(AR, b, petits=(3, 3), graine=s_, allumee=.5 if s_ == 31 else .1, usure=.3, detail=0)
descente(AR, -300, HC+4, HA-20, r=5, dauphin=False, graine=9); rapiecage(AR, 250, 600, 110, 90, 'tole', 11)
RG = pan((XA0, YB0/2, 0), (-1, 0, 0)); mur(RG, YB0, HA, [], 'brique', chants='gd', suie=.6)

# ---------------------------------------------------------------- logis à clocheton
CB = (XB0+XB1)/2; B = pan((CB, YB0, 0)); bx = lambda x: x-CB
b0 = baie(bx(-405), 100, 92, 160, 'cintre'); b1 = baie(bx(-375), 420, 150, 210, 'droit', nu=True); b2 = baie(bx(-430), 735, 62, 140, 'cintre'); b3 = baie(bx(-322), 760, 74, 92, 'arc', 14)
b4 = baie(bx(-375), 1000, 130, 170, 'arc', 30); b5 = baie(bx(-375), 1222, 66, 66, 'rond')
mur(B, XB1-XB0, HB, [b0, b2, b3, b4, b5], 'brique', interieur=None, chants='gdh', suie=.45)
for b, s, al in ((b0, 11, .1), (b2, 12, .9), (b3, 13, .1), (b4, 14, .9)): fenetre(B, b, petits=(3, 4), graine=s, allumee=al, usure=.2, detail=1)
oeil_de_boeuf(B, b5, graine=3, allumee=.9)
bow_window(B, bx(-375), 400, 175, 255, 72, graine=6, allumee=.7, detail=1)
soubassement(B, XB1-XB0, 72, 7, detail=1, onglets='g'); bandeau(B, XB1-XB0, 700, 'pierre', 'dents'); bandeau(B, XB1-XB0, 930, 'pierre', 'larmier', onglets='g')
corniche(B, XB1-XB0, HB-60, sail=26, h=60, genre='brique', onglets='gd', pas=70)
volets(B, b2, .6, 'fonte', 4)
G = pan((XB0, (YB0+YB1)/2, 0), (-1, 0, 0)); gy = lambda y: (YB0+YB1)/2-y
g1 = baie(gy(330), 1000, 80, 150, 'cintre'); g2 = baie(gy(260), 1180, 60, 90, 'droit')
mur(G, YB1-YB0, HB, [g1, g2], 'brique', chants='gdh', suie=.6)
for b, s in ((g1, 15), (g2, 16)): fenetre(G, b, petits=(2, 3), graine=s, allumee=.6 if s == 15 else 0, detail=0)
corniche(G, YB1-YB0, HB-60, sail=26, h=60, onglets='gd', pas=90, detail=0)
BD = pan((XB1, (YB0+YB1)/2, 0), (1, 0, 0)); e1 = baie(ly(0)*0, 1010, 70, 130, 'arc', 12); mur(BD, YB1-YB0, HB-HA+6, [e1], 'brique', z=HA-6, chants='gd', col=False); fenetre(BD, e1, petits=(2, 3), graine=17, allumee=.5, detail=0); corniche(BD, YB1-YB0, HB-60, sail=26, h=60, onglets='gd', pas=90, detail=0)
BA = pan((CB, YB1, 0), (0, 1, 0)); e2 = baie(0, 900, 100, 150, 'arc', 20); mur(BA, XB1-XB0, HB-HC+6, [e2], 'brique', z=HC-6, chants='gd', col=False); fenetre(BA, e2, graine=18, detail=0); corniche(BA, XB1-XB0, HB-60, sail=26, h=60, onglets='gd', pas=90, detail=0)

# ---------------------------------------------------------------- aile arrière à sheds
CG = pan((XC0, (YB1+YC1)/2, 0), (-1, 0, 0)); CD = pan((XC1, (YB1+YC1)/2, 0), (1, 0, 0)); CN = pan(((XC0+XC1)/2, YC1, 0), (0, 1, 0)); lc = YC1-YB1; wc = XC1-XC0
for M, l, s, liste in ((CG, lc, 21, [(-220, 190), (120, 190)]), (CD, lc, 23, [(-190, 170), (60, 190), (290, 170)]), (CN, wc, 25, [(-270, 190), (-20, 150), (250, 190)])):
    bs = [baie(x, z, 96, 190 if i % 2 == 0 else 150, 'cintre' if i % 2 == 0 else 'arc', None if i % 2 == 0 else 18) for i, (x, z) in enumerate(liste)]
    mur(M, l, HC, bs, 'brique', chants='gdh', suie=.55)
    for i, b in enumerate(bs): fenetre(M, b, petits=(3, 4), graine=s+i, allumee=.45, usure=.25, detail=0)
    soubassement(M, l, 60, 6, detail=0, onglets='gd'); corniche(M, l, HC-46, sail=22, h=46, genre='brique', pas=100, detail=0)
    for x in np.linspace(-l/2+30, l/2-30, 4): pilastre(M, x, 0, HC-46, 30, 9, table=False, chapiteau=False)
rapiecage(CD, -40, 300, 100, 70, 'tole_rouillee', 3)
faisceau(CD, lc-90, 345, rayons=(9., 5.), lyres=(-90.,), volants=(150.,), graine=4, detail=0, y0=18.)
Q = Lot('Soute_houille', CD)
Q.boite(30, 190, -62, 2, 0, 8, 'fonte', '-z', col=True); Q.boite(34, 186, -56, -52, 8, 78, 'tole_rouillee'); [Q.boite(x, x+4, -56, 2, 8, 80, 'tole') for x in (34, 182)]
Q.add('tole', [(32, -60, 80), (188, -60, 80), (188, 0, 116), (32, 0, 116)], [(0, 1, 2, 3)])
for k in range(30): u, v = rng.uniform(50, 170), rng.uniform(-92, -64); Q.rev([(rng.uniform(5, 10), 0), (rng.uniform(3, 6), rng.uniform(5, 11))], (u, v, -.5 if v < -62 else 8), UZ, 'charbon', 5)
Q.rivets([(x, -56, z) for x in np.linspace(46, 174, 6) for z in (16, 70)], (0, -1, 0), 1.8, 'bronze'); Q.col(34, 186, -58, 0, 0, 100); Q.fin()
rapiecage(CG, 280, 120, 80, 110, 'tole', 5)
terrasse(XC0, XC1, YB1, 800, HC, 34, sauf='av')
sheds(XC0, XC1, 800, YC1, HC, n=3, h=165, allumee=.6, graine=2)
echelle(CD, -350, 60, HC+10)
descente(CN, -wc/2+28, 0, HC-20, graine=2)

# ---------------------------------------------------------------- pignon à gradins de la tour : le compteur des voix dormantes, lu depuis la rue
fronton(A, lx(0), 310, 878, h=236, genre='pas', mat='brique', orne='pierre', ep=30)
horloge_tambours(A, lx(0), 975, valeur=44258, rangs=5, r=30, l=24, tours=.02, sail=30, puissance=45)
Q = Lot('Pignon_voix')
Q.boite(-92, 92, -10, 1, 1070, 1096, 'porcelaine', '+y'); Q.rivets([(x, -10, z) for x in (-86, 86) for z in (1075, 1091)], (0, -1, 0), 1.6, 'laiton')
for x, z in ((-140, 937), (-105, 996), (-70, 1055), (70, 1055), (105, 996), (140, 937)):
    Q.boite(x-7, x+7, 6, 22, z-2, z+8, 'pierre'); Q.rev([(6, z+8), (3, z+14), (2.4, z+34), (6, z+39), (6.6, z+43), (3, z+48), (.3, z+56)], (x, 14, 0), UZ, 'fonte', 8)
Q.rev([(9, 1114), (5, 1120), (4, 1136), (10, 1142), (11, 1150), (6, 1157), (.3, 1162)], (0, 14, 0), UZ, 'bronze', 12); Q.fin()
texte('VOIX DORMANTES', A@base3((lx(0), -10.0, 1083), UX, -UY), 15)

# ---------------------------------------------------------------- aile +X : monte-caisses en encorbellement, palan et caisse de billes
Q = Lot('Monte_caisses', CD); mx = -66
Q.boite(mx-68, mx+68, -82, 2, 318, 330, 'fonte', col=False); Q.boite(mx-62, mx+62, -76, 2, 330, 640, 'tole', '+y')
for x in (mx-62, mx-20, mx+20, mx+62): Q.boite(x-3, x+3, -79, -75, 330, 640, 'fer_noir', '+y')
for z in (333, 420, 590, 636): Q.boite(mx-65, mx+65, -80, -75, z-3, z+3, 'fer_noir', '+y'); Q.rivets([(x, -80, z) for x in np.linspace(mx-56, mx+56, 8)], (0, -1, 0), 1.7, 'bronze')
Q.boite(mx-40, mx+40, -80.5, -76, 440, 570, 'fer_noir', '+y'); Q.boite(mx-34, mx+34, -81.5, -80, 446, 564, 'verre_ambre', '+y'); [Q.boite(x-1.4, x+1.4, -83, -81, 446, 564, 'fer_noir') for x in (mx-12, mx+12)]; Q.boite(mx-34, mx+34, -83, -81, 503, 507, 'fer_noir')
toit = [(mx-76, -94, 640), (mx+76, -94, 640), (mx+76, 2, 700), (mx-76, 2, 700)]
Q.add('zinc', toit, [(0, 1, 2, 3)]); Q.add('tole_rouillee', [(u, v, w-3) for u, v, w in toit], [(3, 2, 1, 0)])
for i in range(4): Q.barreau(toit[i], toit[(i+1) % 4], 5, 5, 'fer_noir')
for x in (mx-62, mx+62): Q.add('tole', [(x, -76, 640), (x, 2, 640), (x, 2, 688)], [(0, 1, 2), (2, 1, 0)])
Q.boite(mx-5, mx+5, -124, -74, 618, 632, 'fer_noir'); Q.barreau((mx, -76, 585), (mx, -120, 620), 5, 5, 'fer_noir', UX)
Q.rev([(17, -3.5), (20, -5), (20, 5), (17, 3.5)], (mx, -118, 600), UX, 'fonte', 14); Q.boite(mx-8, mx-6, -121, -115, 600, 622, 'fer_noir'); Q.boite(mx+6, mx+8, -121, -115, 600, 622, 'fer_noir'); Q.cyl((mx-8, -118, 600), (mx+8, -118, 600), 2.4, 'acier', 6)
Q.cyl((mx, -137, 600), (mx, -137, 312), 1.1, 'acier', 5)
for u in (-24, 24):
    for v in (-20, 20): Q.cyl((mx, -137, 312), (mx+u, -137+v, 272), .8, 'acier', 4, False)
Q.boite(mx-28, mx+28, -161, -113, 222, 272, 'fer_blanc'); [Q.boite(mx-29, mx+29, -162, -112, z-2.5, z+2.5, 'fer_noir') for z in (226, 268)]; Q.rivets([(x, -162, z) for x in np.linspace(mx-22, mx+22, 5) for z in (226, 268)], (0, -1, 0), 1.6, 'bronze'); Q.fin()
for x in (mx-48, mx+48): console(CD, x, 318, 76, 'fonte')
applique(CD, mx+72, 250, 'gaz', puissance=60)
plaque_id((XC1+76.3, (YB1+YC1)/2+mx, 392), (1, 0, 0), [('BILLES DE RECHANGE', 5.5), ('PESÉES, DUES', 5.5)], 96, 26)

# ---------------------------------------------------------------- faces -X et arrière : ce qu'on lit, touche et entretient à hauteur d'oeil
porte_conduites(G, 430, z=300, lyres=(-90.,), vannes=(30., 150.), purges=(110.,), graine=12, detail=0)
compteur(G, gy(210), 148, .7, genre='vapeur', graine=8); compteur(G, gy(262), 150, .35, genre='courant', graine=9)
fusibles(G, gy(420), 130, (2, 2), graine=6); gaine(G, gy(510), 0, 296, graine=4)
affiche(G, gy(345), 110, 'cons_deux_coups', 58, graine=11)
porte_conduites(CG, 840, z=290, lyres=(-180., 240.), vannes=(-330., 40.), purges=(-20., 370.), graine=14, detail=0)
for x, g in ((-385, 15), (-40, 16), (350, 17)): compteur(CG, x, 145, .3+.02*g, genre='vapeur' if g % 2 else 'courant', graine=g)
affiche(CG, -90, 105, 'aff_jour', 60, graine=12)
porte_conduites(CN, 820, z=290, vannes=(-140.,), purges=(120.,), graine=15, detail=0)
for x, g in ((-145, 18), (120, 19)): fusibles(CN, x, 120, (2, 2), graine=g)

# tiges de scellement : compteurs et coffrets tenus dans la brique
Q = Lot('Scellements')
for M, x, z in ((G, gy(210), 152), (G, gy(262), 154), (G, gy(420), 191), (CG, -385, 149), (CG, -40, 149), (CG, 350, 149), (CN, -145, 180), (CN, 120, 180)): Q.cyl(M@Vector((x, 4, z)), M@Vector((x, -10.6, z)), .9, 'laiton', 6)
Q.fin()

# ---------------------------------------------------------------- terrasse de la tour, et ce qui y vit
terrasse(XA0, XA1, 0, YA1, HA, 34, sauf='g', col=True)
reservoir((300, 470, HA), 200, 58, 55, 0, graine=5)
souche((45, 505, HA-4), 90, 58, 200, 2, mitres='poterie', graine=8, fumee=0)
L = Lot('Cheminee'); xq, yq = -175, 500
L.rev([(30, HA), (30, HA+14), (19, HA+18), (19, 1500), (23, 1502), (23, 1512), (19, 1514), (18, 1650), (26, 1655), (26, 1662)], (xq, yq, 0), UZ, 'tole', 14, False)
for z in (1010, 1180, 1350, 1520): L.rev([(19, z-5), (23, z-4), (23, z+4), (19, z+5)], (xq, yq, 0), UZ, 'fer_noir', 14, False)
[L.cyl((xq+17*math.cos(a), yq+17*math.sin(a), 1650), (xq+24*math.cos(a), yq+24*math.sin(a), 1682), 1.2, 'fer_noir', 5) for a in (0, 2.1, 4.2)]
L.rev([(4, 1660), (33, 1684), (32, 1688), (.3, 1712)], (xq, yq, 0), UZ, 'zinc', 14)
for a in (0, 2.1, 4.2): L.cyl((xq+22*math.cos(a), yq+22*math.sin(a), 1520), (xq+120*math.cos(a), yq+52*math.sin(a), HA+2), .7, 'acier', 4, False)
L.fin(); vapeur((xq, yq, 1672), (0, 0, 1), .8, .3, .8, 'fumee')
descente(pan((0, 0, 0)), 205, ZL, HA-62, r=4.5, dauphin=False, graine=1)

# ---------------------------------------------------------------- toit du logis : pyramide de zinc, clocheton, girouette de laiton
cx, cy = (XB0+XB1)/2, (YB0+YB1)/2
def pyramide(nom, z0, z1, a0, b0, a1, b1, mat, x=cx, y=cy, joints=0):
    P0 = [(x-a0, y-b0), (x+a0, y-b0), (x+a0, y+b0), (x-a0, y+b0)]; P1 = [(x-a1, y-b1), (x+a1, y-b1), (x+a1, y+b1), (x-a1, y+b1)]
    Q = Lot(nom); V = [(u, v, z0) for u, v in P0]+[(u, v, z1) for u, v in P1]
    Q.add(mat, V, [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)]+[(4, 5, 6, 7)])
    for i in range(4):
        Q.barreau(V[i], V[4+i], 7, 5, 'fer_noir' if joints else 'zinc', UY if i % 2 else UX)
        if joints:
            a, b, c, d = (V3(V[i]), V3(V[(i+1) % 4]), V3(V[4+(i+1) % 4]), V3(V[4+i])); n = (b-a).cross(d-a).normalized()
            for k in range(1, joints): t = k/joints; Q.barreau(a.lerp(b, t)+n*1.2, d.lerp(c, t)+n*1.2, 3.2, 2.6, mat, n, False)
    Q.fin()
pyramide('Toit_logis', HB-2, 1610, 150, 242, 56, 56, 'zinc', joints=6)
Q = Lot('Clocheton'); Q.boite(cx-66, cx+66, cy-66, cy+66, 1604, 1620, 'fonte')
for sx in (-1, 1):
    for sy in (-1, 1): Q.cyl((cx+sx*48, cy+sy*48, 1620), (cx+sx*48, cy+sy*48, 1759), 5.5, 'fonte', 8); Q.barreau((cx+sx*48, cy+sy*48, 1735), (cx+sx*20, cy+sy*48, 1752), 5, 4, 'fer_noir', UY)
for z in (1640, 1752): Q.trajet([(cx-48, cy-48, z), (cx+48, cy-48, z), (cx+48, cy+48, z), (cx-48, cy+48, z)], [(-3, -3), (5, -3), (5, 5), (-3, 5)], 'fer_noir' if z < 1700 else 'laiton_mat', True)
Q.rev([(33, 1668), (31, 1672), (23, 1684), (19, 1712), (11, 1722), (3, 1724)], (cx, cy, 0), UZ, 'bronze', 14); Q.cyl((cx, cy, 1724), (cx, cy, 1760), 2, 'fer_noir', 5); Q.cyl((cx-52, cy, 1744), (cx+52, cy, 1744), 3, 'fer_noir', 6); Q.cyl((cx, cy, 1676), (cx, cy, 1655), 2.4, 'acier', 5); Q.fin()
Q = Lot('Base_fleche'); Q.boite(cx-58, cx+58, cy-58, cy+58, 1751, 1759, 'fer_noir'); Q.fin()
pyramide('Fleche', 1759, 1874, 58, 58, 5, 5, 'cuivre', joints=0)
# girouette : hampe, points cardinaux, flèche dont la queue est une dent de roue
W = Lot('Girouette'); W.cyl((cx, cy, 1860), (cx, cy, 1990), 2.4, 'laiton', 7); W.rev([(2, 1868), (9, 1878), (2, 1888)], (cx, cy, 0), UZ, 'laiton', 10); W.rev([(2.4, 1985), (6, 1991), (.2, 2000)], (cx, cy, 0), UZ, 'laiton', 8)
for a in range(4): u = V3((math.cos(a*pi/2), math.sin(a*pi/2), 0)); W.cyl(V3((cx, cy, 1908)), V3((cx, cy, 1908))+u*34, 1.1, 'laiton', 5); W.boite(cx+u.x*38-4, cx+u.x*38+4, cy+u.y*38-4, cy+u.y*38+4, 1904, 1912, 'laiton_mat')
W.barreau((cx-62, cy, 1955), (cx+58, cy, 1955), 4, 4, 'laiton'); W.prisme([(0, -13), (30, 0), (0, 13)], 2.4, 'laiton', base3((cx+48, cy+1.2, 1955), UX, -UY), True)
W.prisme([(0, -6), (-12, -22), (-44, -22), (-48, -10), (-34, -9), (-34, 9), (-48, 10), (-44, 22), (-12, 22), (0, 6)], 2.4, 'laiton', base3((cx-48, cy+1.2, 1955), UX, -UY), True); W.fin()

# ---------------------------------------------------------------- la grille du premier foyer : porche en saillie de 70 cm
def grille():
    Q = Lot('Grille_foyer'); y = -70; W_, H_ = 300, 244
    def trou(x):    # bord du trou brûlé : la porte du porche
        return 228-((x/66.0)**4)*26 if abs(x) < 64 else 0
    for i, x in enumerate(np.linspace(-138, 138, 17)):
        dev = rng.uniform(-3.4, 3.4); zb = trou(x); Z = np.linspace(zb if zb else 6, H_-10, 7)
        P = [V3((x+dev*math.sin(pi*(z-zb)/(H_-zb))+rng.uniform(-.7, .7), y+rng.uniform(-1, 1), z)) for z in Z]
        if zb: P[0] += V3((math.copysign(9, x or 1), -5-rng.uniform(0, 5), -rng.uniform(4, 13)))
        for a, b in zip(P, P[1:]): Q.barreau(a, b+(b-a).normalized()*1.4, 7.6, 8, 'tole_rouillee' if i % 5 else 'fonte', UY)
    for z, h in ((8, 14), (86, 9), (168, 9)):
        for s in (-1, 1): Q.boite(min(s*66, s*146), max(s*66, s*146), y-6, y+2, z-h/2, z+h/2, 'fonte')
    Q.boite(-146, 146, y-7, y+5, H_-14, H_, 'fonte'); Q.boite(-150, -136, y-8, y+6, -1, H_, 'fonte'); Q.boite(136, 150, y-8, y+6, -1, H_, 'fonte')
    for x in np.linspace(-132, 132, 12): Q.boulon((x, y-7, H_-7), -UY, 2.6, 'fer_noir')
    for s in (-1, 1):                                             # montants du trou, soudés après coup
        Q.barreau((s*67, y-3, 0), (s*66, y-3, 212), 9, 11, 'fer_noir', UY); Q.barreau((s*66, y-3, 210), (s*42, y-3, 232), 8, 10, 'fer_noir', UY)
        for z in (8, 86, 168): Q.rivets([(s*67, y-9.5, z-4), (s*67, y-9.5, z+4)], (0, -1, 0), 2.6, 'bronze')
    Q.barreau((-43, y-3, 232), (43, y-3, 232), 8, 10, 'fer_noir', UY)
    # éclisse rivée sur le barreau fendu
    xf = float(np.linspace(-138, 138, 17)[2]); Q.boite(xf-6.5, xf+6.5, y-8, y-3, 108, 146, 'acier'); Q.rivets([(xf+a, y-8, z) for a in (-3.5, 3.5) for z in (114, 127, 140)], (0, -1, 0), 1.9, 'bronze')
    # traces de doigts polies à hauteur d'épaule
    for x, z in ((66.5, 138), (66.5, 150), (-67, 146), (-85, 143)): Q.boite(x-4.6, x+4.6, y-(9.2 if abs(x) < 70 else 4.8), y-(8.2 if abs(x) < 70 else 3.6), z-3, z+3, 'acier_poli')
    # consoles boulonnées à tête carrée, retours scellés à la façade
    for s in (-1, 1):
        x = s*143
        for z in (222, 24): Q.boite(x-5, x+5, y, 1, z-5, z+5, 'fer_noir'); Q.boite(x-13, x+13, -4, 1, z-18, z+18, 'fonte'); [Q.boulon((x+a, -4, z+b), -UY, 2.4) for a in (-8, 8) for b in (-11, 11)]
        Q.barreau((x, -2, 165), (x, y+6, 222), 6, 6, 'fer_noir', UX)
        Q.boulon((x, y-8, 222), -UY, 3.2); Q.boulon((x, y-8, 24), -UY, 3.2)
    Q.col(-150, -62, y-9, y+6, 0, H_); Q.col(62, 150, y-9, y+6, 0, H_); Q.col(-62, 62, y-9, y+6, 232, H_); Q.fin()
grille()
# seuil de fonte et maillet de vote pendu à sa chaîne
Q = Lot('Seuil'); Q.boite(-66, 66, -76, 2, -2, 2.2, 'plaque_sol', col=True)
for x in np.linspace(-56, 56, 6): Q.boite(x-2, x+2, -70, -6, 2, 3, 'fonte', '-z')
Q.cyl((104, -80, 166), (104, -80, 112), .5, 'acier', 4); Q.cyl((104, -80, 112), (104, -80, 86), 2.2, 'laiton_mat', 7); Q.boite(95, 113, -85, -76, 74, 88, 'fer_noir'); Q.boulon((104, -79, 168), -UY, 2.2, 'laiton'); Q.fin()
ancre('interaction', (104, -86, 100), (0, 1, 0), action='frapper')

# ---------------------------------------------------------------- balcon
Q = Lot('Balcon'); Q.boite(-232, 232, -74, 2, ZL-12, ZL-.5, 'fonte', col=True); Q.boite(-232, 232, -76, -72, ZL-20, ZL+1, 'fer_noir')
for x in np.linspace(-222, 222, 19): Q.rivets([(x, -76, ZL-9)], (0, -1, 0), 1.7, 'bronze')
Q.fin()
for x in (-205, -100, 100, 205): console(A, lx(x), ZL-12, 70, 'fonte')
garde_corps([(-228, 0, ZL), (-228, -68, ZL), (228, -68, ZL), (228, 0, ZL)], h=104, pas=76, genre='barreaux', main='laiton_mat')

# ---------------------------------------------------------------- la loge : quatre colonnes à voix sous la goulotte
Q = Lot('Loge_vote'); Q.boite(-200, 200, 0, 176, ZL-12, ZL, 'plaque_sol', col=True)
Q.boite(-204, 204, 170, 182, ZL-2, 800, 'email_bleu', '-z', col=True)
Q.boite(-210, -200, 34, 172, ZL, 800, 'email_bleu', col=True)
Q.boite(200, 210, 34, 40, ZL, 800, 'email_bleu'); Q.boite(200, 210, 40, 172, ZL+225, 800, 'email_bleu'); Q.col(200, 210, 34, 40, ZL, 800)
Q.boite(-204, 204, 34, 172, 796, 806, 'fonte')
for x in np.linspace(-200, 200, 6): Q.boite(x-2, x+2, 168, 171, ZL, 790, 'laiton_mat', '+y')
for z in (ZL+60, 645): Q.boite(-200, 200, 167.5, 171, z, z+5, 'laiton_mat', '+y')
XS = (-129, -43, 43, 129); NIV = (148, 141, 52, 17)
for i, (x, n) in enumerate(zip(XS, NIV)):
    Q.boite(x-27, x+27, 165, 171, ZL+55, ZL+262, 'email_blanc', '+y')                     # fond clair : la colonne se lit d'en bas
    Q.rev([(17, ZL), (17, ZL+8), (12, ZL+12), (10, ZL+40), (13, ZL+46), (13, ZL+52), (6, ZL+55)], (x, 115, 0), UZ, 'fonte', 14)
    Q.boite(x-6, x+6, 101, 105, ZL+20, ZL+36, 'laiton'); Q.rivets([(x, 100.5, ZL+28)], (0, -1, 0), 2, 'fer_noir')
    for k in range(int(n/8.2)+1):                                                         # les billes, rang par rang
        zz = ZL+55+k*8.2
        if zz+7 > ZL+55+n+4: break
        Q.rev([(2.5, zz), (4.3, zz+2), (4.3, zz+5.4), (2.5, zz+7.6)], (x, 115, 0), UZ, 'acier_poli', 7, False)
    Q.rev([(6, ZL+55), (6, ZL+255)], (x, 115, 0), UZ, 'verre', 10, False)
    for zz in (ZL+56, ZL+105, ZL+155, ZL+205, ZL+253): Q.rev([(6, zz-2), (7.6, zz-1.5), (7.6, zz+1.5), (6, zz+2)], (x, 115, 0), UZ, 'laiton' if zz > ZL+250 or zz < ZL+60 else 'fer_noir', 10, False)
    Q.rev([(8, ZL+255), (9, ZL+260), (5, ZL+266), (3, ZL+274)], (x, 115, 0), UZ, 'laiton_mat', 10)
    Q.boite(x+10, x+14, 113, 116, ZL+52, ZL+258, 'laiton'); [Q.boite(x+8, x+15, 112.4, 113.4, ZL+55+j*20, ZL+56.4+j*20, 'encre') for j in range(10)]
    Q.boite(x+7, x+17, 108, 113, ZL+53+n-2.4, ZL+53+n+2.4, 'peinture_rouge')              # aiguillette
    Q.col(x-12, x+12, 103, 127, ZL, ZL+260)
    Q.tube(coudes([(x, 115, ZL+272), (x, 115, ZL+300), (x*.16, TY, ZL+340), (x*.16, TY, ZL+356)], 12), 4.2, 'fer_blanc', 8)
Q.rev([(10, 690), (30, 696), (30, 716), (14, 728), (9, 732)], (0, TY, 0), UZ, 'laiton_mat', 14)
Q.rivets([(30*math.cos(a), TY+30*math.sin(a), 706) for a in np.arange(12)*pi/6], (0, -1, 0), 1.6, 'fer_noir')
# tringle des clés, maillet de plomb
Q.cyl((-190, 160, ZL+125), (-160, 160, ZL+125), 1.4, 'laiton', 6); [Q.cyl((x, 158, ZL+125), (x, 158, ZL+108), .9, 'laiton', 5) for x in (-184, -175, -166)]
Q.fin()
for i, x in enumerate(XS): plaque_id((x, 102.4, ZL+44), (0, -1, 0), [(('PEAGE OUI', 'PEAGE NON', 'AJOURNER', 'BLANC')[i], 3.2)], 24, 7)
for x in (-150, 0, 150):
    lampe_ampoule((x, 72, 770), (0, 0, -1), 4.6, puissance=75, portee=7)
    barre('Tige_lampe', (x, 72, 801), (x, 72, 764), 2.6, 'fer_noir')
# goulotte : droite, de la targette aux colonnes, à travers le toit
Q = Lot('Goulotte'); Q.cyl((0, TY, 725), (0, TY, ZT0-30), 6, 'fer_blanc', 12, False)
for z in (740, 832, 884, 960, 1060): Q.rev([(6, z-3), (9, z-2), (9, z+2), (6, z+3)], (0, TY, 0), UZ, 'fer_noir', 12, False); Q.rivets([(0, TY-9, z)], (0, -1, 0), 1.5, 'laiton')
Q.rev([(15, HA-2), (15, HA+6), (9, HA+16), (7, HA+30)], (0, TY, 0), UZ, 'zinc', 12, False); Q.fin()
# ancres de la loge et du balcon
ancre('interaction', (-43, 60, ZL), (0, 1, 0), action='colonne')
ancre('interaction', (129, 60, ZL), (0, 1, 0), action='colonne')

# ---------------------------------------------------------------- trémie sur quatre poteaux, targette plombée
def tremie():
    Q = Lot('Tremie'); top = [(TX-150, TY-150), (TX+150, TY-150), (TX+150, TY+150), (TX-150, TY+150)]; bas = [(TX-13, TY-13), (TX+13, TY-13), (TX+13, TY+13), (TX-13, TY+13)]
    P = [V3((x, y, ZT1)) for x, y in top]; p = [V3((x, y, ZT0)) for x, y in bas]; mats = ('fer_blanc', 'fer_blanc', 'tole', 'fer_blanc')
    for i in range(4):
        a, b, c, d = P[i], P[(i+1) % 4], p[(i+1) % 4], p[i]; Q.add(mats[i], [a, b, c, d], [(3, 2, 1, 0)]); Q.add('tole_rouillee', [v+V3((0, 0, .8)) for v in (a, b, c, d)], [(0, 1, 2, 3)])
        n = (b-a).cross(d-a).normalized(); n = -n if n.z > 0 else n
        for t in (0, .25, .5, .75):
            u, w = a.lerp(b, t), d.lerp(c, t); Q.barreau(u+n*1.6, w+n*1.6, 7 if t == 0 else 4, 3.4, 'fer_noir', n)
            if t: Q.rivets([u.lerp(w, k)+n*3.3+(b-a).normalized()*4 for k in (.08, .28, .48, .68, .88)], n, 1.7, 'bronze')
        for k, e in ((0.0, 9), (.45, 6)):
            u, w = a.lerp(d, k), b.lerp(c, k); Q.barreau(u+n*3, w+n*3, e, 6, 'fer_noir', n)
            Q.rivets([u.lerp(w, t)+n*6 for t in np.linspace(.04, .96, 9)], n, 2, 'bronze')
    # rapiéçages et plomb de la compagnie
    fa = (p[1]-P[1]).lerp(p[0]-P[0], .5)
    Q.boite(-72, -18, -4, -1.6, -28, 28, 'tole', T=base3(P[0].lerp(P[1], .7).lerp(p[0].lerp(p[1], .7), .34)+V3((0, -2, 0)), UX, P[0].lerp(P[1], .5)-p[0].lerp(p[1], .5)))
    Q.trajet([(x, y, ZT1) for x, y in top], [(-4, -6), (11, -6), (11, 16), (-4, 16)], 'peinture_rouge', True)
    for i in range(4): Q.rivets([P[i].lerp(P[(i+1) % 4], k)+V3((P[i].x+P[(i+1) % 4].x-2*TX, P[i].y+P[(i+1) % 4].y-2*TY, 0)).normalized()*11.4+V3((0, 0, 5)) for k in np.linspace(.06, .94, 9)], V3((P[i].x+P[(i+1) % 4].x-2*TX, P[i].y+P[(i+1) % 4].y-2*TY, 0)).normalized(), 2.4, 'laiton')
    Q.boite(-22, 22, TY-22, TY+22, ZT0-30, ZT0+4, 'fonte'); Q.boite(-58, 50, TY-27, TY-22, ZT0-22, ZT0-8, 'acier_poli'); Q.boite(-58, -48, TY-28, TY-20, ZT0-24, ZT0-6, 'laiton')   # la targette et sa glissière graphitée
    for z in (ZT0-24, ZT0-6): Q.boite(-24, 40, TY-29, TY-20, z-2, z+2, 'fer_noir')
    Q.cyl((50, TY-25, ZT0-15), (92, TY-25, ZT0-15), 2, 'acier', 6); Q.cyl((92, TY-25, ZT0-15), (92, TY-25, ZT0-58), .7, 'acier', 5); Q.rev([(5, ZT0-78), (12, ZT0-74), (12, ZT0-62), (4, ZT0-58)], (92, TY-25, 0), UZ, 'fonte', 10)
    Q.cyl((-58, TY-25, ZT0-15), (-70, TY-27, ZT0-90), .6, 'acier', 4); Q.rev([(3, ZT0-99), (7, ZT0-95), (7, ZT0-91), (2, ZT0-88)], (-70, TY-27, 0), UZ, 'zinc', 9)
    # poteaux, croix, chapeaux
    pieds = [(-168, 14), (168, 14), (168, 262), (-168, 262)]; tete = [(-150, TY-150), (150, TY-150), (150, TY+150), (-150, TY+150)]
    B3 = [V3((x, y, HA+2)) for x, y in pieds]; T3 = [V3((x, y, ZT1-2)) for x, y in tete]
    for a, b in zip(B3, T3):
        Q.barreau(a, b, 13, 13, 'fer_noir'); Q.boite(a.x-16, a.x+16, a.y-16, a.y+16, HA-2, HA+8, 'fonte'); [Q.boulon((a.x+s*10, a.y+t*10, HA+8), UZ, 2.4) for s in (-1, 1) for t in (-1, 1)]
    for i in range(4):
        a0, a1, b0_, b1_ = B3[i], B3[(i+1) % 4], T3[i], T3[(i+1) % 4]
        if i == 0: continue                                                        # la face sur rue reste libre : le compteur des voix
        u0, u1 = a0.lerp(b0_, .06), a1.lerp(b1_, .06); v0, v1 = a0.lerp(b0_, .48), a1.lerp(b1_, .48)
        Q.cyl(u0, v1, 1.6, 'acier', 5); Q.cyl(u1, v0, 1.6, 'acier', 5); Q.barreau(v0, v1, 7, 7, 'fer_noir')
        Q.rev([(2.6, -7), (3.6, 0), (2.6, 7)], u0.lerp(v1, .5), (v1-u0).normalized(), 'bronze', 8)
    Q.col(-15, 15, TY-15, TY+15, ZT0-30, ZT0); Q.fin()
    for x, y in pieds: boite_col((x, y, (HA+ZT0)/2), (18, 18, ZT0-HA))
tremie()
plaque_id((0, TY-21.95, ZT0+2), (0, -1, 0), [('PLOMB 17', 3.4)], 26, 8)

# ---------------------------------------------------------------- élévateur à soixante godets, face +X
XE, YE, Z0, Z1 = 510, 190, 75, 1400; RC = 28; V_CHAINE = 20.0
def elevateur():
    Q = Lot('Gaine_elevateur')
    for x in (465, 555):
        for y in (140, 240): Q.boite(x-4, x+4, y-4, y+4, 0, 1440, 'fer_noir', '-z')
    for z in np.arange(150, 1340, 108):
        for y in (140, 240): Q.boite(461, 559, y-2.5, y+2.5, z-3, z+3, 'fer_noir')
        for x in (465, 555): Q.boite(x-2.5, x+2.5, 140, 240, z-3, z+3, 'fer_noir')
        Q.boite(450, 465, 137, 143, z-4, z+4, 'fonte'); Q.boite(450, 465, 237, 243, z-4, z+4, 'fonte'); Q.rivets([(x, 137.5, z) for x in (465, 555)], (0, -1, 0), 2.6, 'bronze')
    for k, z in enumerate(np.arange(150, 1231, 108)):
        a, b = (465, 555) if k % 2 else (555, 465); Q.barreau((a, 138, z+3), (b, 138, z+105), 3.6, 2, 'tole_rouillee', UY)
    Q.boite(556, 559, 142, 238, 330, 560, 'tole'); Q.boite(556, 559, 142, 238, 790, 900, 'tole_rouillee'); Q.boite(462, 558, 241, 244, 130, 1355, 'tole')
    # puisard et tête, coiffés
    for y0_, y1_ in ((136, 160), (216, 244)): Q.boite(458, 562, y0_, y1_, 0, 40, 'tole_rouillee', '-z')
    Q.boite(458, 562, 160, 216, 0, 22, 'tole_rouillee', '-z')
    Q.boite(458, 562, 134, 246, 1361, 1368, 'fonte'); Q.boite(458, 562, 134, 246, 1443, 1455, 'zinc')
    for x in (459, 557): Q.boite(x, x+4, 138, 242, 1368, 1443, 'tole')
    Q.boite(461, 559, 236, 242, 1368, 1443, 'tole'); Q.boite(461, 559, 138, 144, 1429, 1443, 'tole')
    Q.cyl((XE, 128, Z1), (XE, 244, Z1), 5, 'acier_poli', 10); Q.cyl((XE, 105, Z0), (XE, 244, Z0), 6, 'acier_poli', 10)
    for z in (Z0, Z1): Q.rev([(12, -5), (12, 5)], (XE, 138, z), UY, 'bronze', 12); Q.rev([(12, -5), (12, 5)], (XE, 240, z), UY, 'bronze', 12)
    Q.boite(XE-16, XE+16, 134, 144, Z0-75, Z0-10, 'fonte')
    Q.col(452, 562, 134, 246, 0, 400); Q.fin()
    for z, t in ((Z0, -V_CHAINE/(2*pi*RC)), (Z1, -V_CHAINE/(2*pi*RC))): pignon_chaine((XE, 188, z), (0, -1, 0), 35, pas=5.0, ep=3.0, mat='acier', tours=t)
    W = Lot('Volant_tete'); W.tube([(XE+48*math.cos(a), 112, Z1+48*math.sin(a)) for a in np.arange(24)*pi/12], 4.5, 'peinture_rouge', 7, True)
    for a in np.arange(6)*pi/3: W.barreau((XE, 112, Z1), (XE+46*math.cos(a), 112, Z1+46*math.sin(a)), 6, 4, 'peinture_rouge', UY)
    W.rev([(11, -7), (12, -5), (12, 5), (7, 8)], (XE, 112, Z1), UY, 'bronze', 12); W.boite(XE+24, XE+40, 108, 116, Z1-9, Z1+9, 'fer_noir'); anime(W.fin(), Matrix(), (XE, 112, Z1), (0, 1, 0), 'tourne', -V_CHAINE/(2*pi*RC), nom='volant_tete')
    barre('Arbre_tete', (XE, 104, Z1), (XE, 130, Z1), 5, 'acier_poli')
    # brins : deux rails de maillons, qui montent côté tour et redescendent dehors
    PAS = 43.0; brins = []
    for s, x in ((1, XE-RC), (-1, XE+RC)):
        p = pivot('brin_monte' if s > 0 else 'brin_descend', (x, 188, 0)); R_ = Lot('Godets'); n = 30
        for i in range(n):
            z = 92+i*PAS if s > 0 else 92+(i+1)*PAS-6
            o = -s                                                                        # le godet regarde vers l'extérieur de la boucle
            mat = 'fer_blanc' if (s > 0 and i in (5,)) or (s < 0 and i in (17,)) else 'tole'
            def X(u): return x+o*u
            zg = z+(rng.uniform(-1.5, 1.5) if mat == 'tole' else 0)
            V = [(X(u), 188+v, zg+w) for u, v, w in ((2, -13, 0), (14, -13, 4), (22, -13, 19), (2, -13, 16), (2, 13, 0), (14, 13, 4), (22, 13, 19), (2, 13, 16))]
            F = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (0, 3, 7, 4)]
            R_.add(mat, V, F if o > 0 else [f[::-1] for f in F])
            if mat == 'fer_blanc': R_.boite(min(X(3), X(23)), max(X(3), X(23)), 174, 202, zg+1, zg+19, 'fer_blanc')
            
            R_.boite(x-2.2, x+2.2, 184, 192, zg+1, zg+9, 'acier')
        for k in range(31): zz = 80+k*PAS*.998; R_.boite(x-1.3, x+1.3, 186, 190, zz, min(zz+PAS, Z1+4), 'acier')
        R_.fin(p); brins.append((s, p))
    def pose(t):
        for s, p in brins: placer(p, dz=s*PAS*(t % 1.0))
    cycle('repos', PAS/V_CHAINE, pose)
elevateur()
# transmission au pied : moteur 110 V, vis 1:50, pignon de 35 dents (d 280) et roue de 140 (d 1 120), module 8
tr = V_CHAINE/(2*pi*RC); MG = repere((XE, 116, Z0), -UY)
roue('Roue_140', .8, 140, 3.0, MG, 'laiton_mat', tours=-tr, trou=6.2, bras=6)
Mp, ph = engrener(MG, .8, 140, 35, math.radians(105)); roue('Pignon_35', .8, 35, 3.6, Mp, 'acier', tours=tr*4)
pp = Mp.translation
Q = Lot('Moteur'); px, pz = pp.x, pp.z
Q.cyl((px, 108, pz), (px, 132, pz), 3.4, 'acier_poli', 10); Q.boite(px-19, px+19, 128, 140, pz-19, pz+19, 'fonte')
Q.boite(450, px-18, 130, 138, pz-6, pz+6, 'fonte'); Q.boite(450, 455, 98, 138, pz-26, pz+26, 'fonte')
# le moteur est posé sur sa chaise au-dessus, la vis descend vers le pignon
Q.cyl((px, 134, pz+19), (px, 134, pz+44), 4, 'acier_poli', 10); Q.rev([(9, pz+40), (9, pz+48)], (px, 134, 0), UZ, 'laiton', 10)
Q.rev([(16, pz+48), (19, pz+52), (19, pz+96), (16, pz+100), (7, pz+104)], (px, 118, 0), UZ, 'peinture_verte', 16)
for k in range(5): Q.rev([(19, pz+56+k*9), (21.5, pz+57+k*9), (21.5, pz+60+k*9), (19, pz+61+k*9)], (px, 118, 0), UZ, 'fonte', 16, False)
Q.boite(px-12, px+12, 118, 140, pz+40, pz+50, 'fonte'); Q.boite(450, px, 126, 138, pz+40, pz+48, 'fonte'); Q.boite(px-7, px+7, 98, 103, pz+68, pz+82, 'laiton_mat')
Q.tube(coudes([(px, 118, pz+102), (px, 118, pz+132), (452, 112, pz+132)], 9), 2.2, 'bitume', 7)
Q.fin()
fusibles(pan((XA1, 112, 0), (1, 0, 0)), 0, 190, (2, 2), graine=3)
plaque_id((px, 99.1, pz+60), (0, -1, 0), [('110 V', 3.6), ('370 W', 2.6)], 22, 13)
# carter ajouré de la grande roue : deux arceaux, on voit la denture
Q = Lot('Garde_roue')
Q.tube([(XE+63*math.cos(a), 104, Z0+63*math.sin(a)) for a in np.linspace(-.12, pi*.62, 16)], 1.8, 'peinture_rouge', 6, bouts=True)
for a in (-.12, .9, pi*.62): Q.cyl((XE+63*math.cos(a), 104, Z0+63*math.sin(a)), (XE+63*math.cos(a), 140, Z0+63*math.sin(a)), 1.6, 'fer_noir', 6)
Q.fin()
boite_col((XE, 122, 70), (110, 46, 140))
ancre('interaction', (XE+10, 74, 0), (0, 1, 0), action='manivelle')
# manivelle de secours sur son crochet et boîte aux billes tombées
Q = Lot('Boite_billes'); Q.boite(572-16, 572+2, 126, 152, 44, 66, 'fer_blanc'); Q.boite(557, 572, 130, 148, 46, 50, 'fer_noir')
Q.rivets([(562+a, 126, 55) for a in (-3, 6)], (0, -1, 0), 1.3, 'fer_noir')
for k in range(9): u, v = rng.uniform(557, 570), rng.uniform(129, 149); Q.rev([(.7, 66), (1.3, 67), (.7, 68.4)], (u, v, 0), UZ, 'acier_poli', 6)
for k in range(7): u, v = rng.uniform(470, 575), rng.uniform(84, 124); Q.rev([(.7, -.2), (1.3, .9), (.7, 2.2)], (u, v, 0), UZ, 'acier_poli', 6)
Q.cyl((452, 320, 120), (466, 320, 120), 1.6, 'fer_noir', 6); Q.tube([(462, 320, 120), (462, 320, 92), (476, 320, 92), (476, 320, 62), (490, 320, 62)], 2, 'acier', 7, bouts=True); Q.cyl((488, 320, 62), (502, 320, 62), 3, 'laiton_mat', 8); Q.fin()
plaque_id((563, 126.0, 61), (0, -1, 0), [('BILLES TOMBÉES', 1.9), ('AU COMMIS', 1.9)], 17, 8)
# la tête verse dans une goulotte inclinée jusqu'à la trémie
Q = Lot('Deversoir'); a, b = V3((462, 185, 1393)), V3((138, TY+20, 1388))
d = b-a; T = base3(a, d, UZ)
Q.boite(0, d.length, -15, 15, -2, 0, 'fer_blanc', T=T)
for s in (-1, 1): Q.boite(0, d.length, s*15-1.4, s*15+1.4, -2, 14, 'fer_blanc', T=T)
for k in np.linspace(.1, .92, 4): q = a+d*k; Q.boite(d.length*k-2, d.length*k+2, -17, 17, -5, -2, 'fer_noir', T=T); Q.boite(d.length*k-1.5, d.length*k+1.5, -17, 17, 13, 16, 'fer_noir', T=T)
Q.barreau((455, 160, 1270), (300, 130, 1384), 7, 7, 'fer_noir'); Q.barreau((455, 160, 1270), (455, 180, 1388), 8, 8, 'fer_noir'); Q.barreau((300, 150, HA), (300, 150, 1386), 10, 10, 'fer_noir'); Q.boite(286, 314, 136, 164, HA-2, HA+8, 'fonte'); Q.fin()
lampe_ampoule((463, 116, 250), (0, 0, -1), 3.6, puissance=55, portee=6)
barre('Bras_lampe', (450, 116, 251), (465, 116, 251), 1.6, 'fer_noir'); barre('Douille_elev', (463, 116, 252), (463, 116, 245.5), 1.9, 'fer_noir')

# ---------------------------------------------------------------- émail bleu et plaques ivoire vissées à neuf vis
def email(Mx, x0, x1, z0, z1, pas=58, hp=62):
    Q = Lot('Email', Mx); nx = max(1, round((x1-x0)/pas)); nz = max(1, round((z1-z0)/hp)); dx, dz = (x1-x0)/nx, (z1-z0)/nz
    for i in range(nx):
        for j in range(nz):
            a, c = x0+i*dx+.7, z0+j*dz+.7; e = rng.uniform(1.6, 2.6)
            if rng.random() < .07: Q.boite(a+2, a+dx-4, -.6, 1, c+2, c+dz-4, 'tole_rouillee', '+y'); continue      # émail parti
            Q.bosse(a, a+dx-1.4, c, c+dz-1.4, e, ('email_bleu', float(rng.uniform(.35, .95)) if c < 180 else .3), 1.0)
            if rng.random() < .3: Q.boite(a+2, a+2+rng.uniform(5, 16), -e-.25, -e+.4, c+1, c+1+rng.uniform(3, 9), 'fer_noir', '+y')   # éclats
            Q.rivets([(a+4, -e, c+4), (a+dx-5.4, -e, c+dz-5.4)], (0, -1, 0), 1.3, 'fer_noir')
    Q.fin()
def ivoire(Mx, x, z, l, h, ang=0.0, lignes=None, ht=3.4):
    T = Mx@TR(x, -2.2, z)@Matrix.Rotation(math.radians(ang), 4, 'Y'); Q = Lot('Ivoire', T)
    Q.bosse(-l/2, l/2, -h/2, h/2, 1.6, 'porcelaine', .7)
    for i in (-1, 0, 1):
        for k in (-1, 0, 1): Q.boulon((i*(l/2-4), -1.6, k*(h/2-4)), (0, -1, 0), 1.15, 'laiton')
    Q.fin()
    if lignes:
        for i, t in enumerate(lignes): texte(t, T@base3((0, -1.6, (len(lignes)-1)/2*ht*1.6-i*ht*1.6), UX, -UY), ht)
email(A, lx(-164), lx(-74), 76, 300); email(A, lx(74), lx(196), 76, 300); email(A, lx(380), lx(412), 76, 300, 32)
email(A, lx(250), lx(380), 270, 306, 64, 34); email(A, lx(-164), lx(-75), 300, 314, 45, 14)
ivoire(A, lx(-118), 205, 70, 46, 3, ['SIÈGE CHAUFFÉ', 'PAR LA', 'COMPAGNIE'], 6)
ivoire(A, lx(-108), 130, 52, 38, -5, ['VOIX', '44 258'], 7.5)
ivoire(A, lx(128), 228, 48, 36, 6, ['GRILLE 17'], 7)
ivoire(A, lx(190), 158, 40, 52, -2, ['CLÉ', 'PRISE,', 'VOIX', 'DUE'], 6)
ivoire(A, lx(315), 300, 62, 34, 2, ['POÊLE : FONDERIE'], 5)
# la plaque de la porte
ivoire(A, lx(0), 262, 120, 36, 0, ['DENT ABSENTE : PAS DE SIGNATURE,', 'PAS DE CHAUFFE.'], 5)
grille_huit('17', dec(A, lx(-66), 0, 168), vertical=True, pas=3.2, r=.6, y=.1)
# boîte à livrets, sonnette, anneau d'attache
boite_livrets(A, lx(94), 112, graine=2)
Q = Lot('Sonnette'); Q.rev([(9, 0), (8.5, 2), (4, 3)], (-66, 0, 128), -UY, 'laiton_mat', 12); Q.rev([(2.2, 2), (2.6, 7), (1.6, 9)], (-66, 0, 128), -UY, 'laiton', 8); Q.tube([(-66, -2, 137), (-66, -2, 236), (-58, 8, 238)], .7, 'cuivre', 5); Q.fin(); ancre('interaction', (-66, -10, 128), (0, 1, 0), action='sonner')

# ---------------------------------------------------------------- énergie : câble 110 V sur porcelaine ; chaleur : la Veine chauffe le mur, purge
Q = Lot('Cable_110'); pts = [(-510, 96, 318), (-300, 96, 322), (-246, 96, 320), (-246, -12, 318), (-200, -12, 316), (-192, -10, 306), (-189, -9, 290), (-189, -9, 270)]
Q.tube(coudes(pts, 8), 1.8, 'bitume', 6)
for p in ((-470, 96, 318), (-390, 96, 320), (-310, 96, 322), (-246, 40, 320), (-210, -12, 315)): Q.rev([(2.5, -5), (4.4, -3), (2.6, 0), (4.4, 3), (2.5, 5)], p, UX, 'porcelaine', 8); Q.boite(p[0]-1, p[0]+1, p[1], p[1]+15 if p[1] > 0 else 2, p[2]-6, p[2]-3.6, 'fer_noir')
Q.cyl((452, 82, 190), (452, 112, 312), 1.6, 'bitume', 6, False)
Q.fin()
compteur(A, lx(-189), 268, .62, genre='courant', graine=3)
Q = Lot('Veine'); Q.tube(coudes([(-512, 84, 76), (-440, 84, 76), (-440, 84, 290), (-290, 84, 290), (-290, 120, 290)], 16), 6.5, 'cuivre', 10, bouts=True)
for p, ax in (((-490, 84, 76), UX), ((-440, 84, 130), UZ), ((-440, 84, 230), UZ), ((-400, 84, 290), UX), ((-330, 84, 290), UX)):
    Q.rev([(6.7, -3), (8.6, -2), (8.6, 2), (6.7, 3)], p, ax, 'fer_noir', 12, False); Q.boite(p[0]-2, p[0]+2, p[1]+8, 112, p[2]-2, p[2]+2, 'fer_noir')
Q.fin()
robinet((-440, 84, 180), (0, 0, 1), (0, -1, 0), 8); compteur(B, bx(-330), 140, .4, genre='vapeur', graine=5)
Q = Lot('Pot_purge'); Q.cyl((-440, 84, 76), (-440, 66, 48), 3, 'cuivre', 8); Q.rev([(9, 22), (11, 26), (11, 48), (7, 53), (2, 55)], (-440, 66, 0), UZ, 'fonte', 12); Q.cyl((-440, 66, 22), (-440, 56, 10), 2, 'laiton', 7); Q.boite(-452, -428, 56, 82, -2, 3, 'fonte'); Q.cyl((-440, 66, 3), (-440, 66, 22), 2.4, 'fonte', 6); Q.fin()
vapeur((-440, 54, 10), (0, -1, -.3), .5, .09, .8, 'vapeur', .12); vapeur((-440, 56, 8), (0, 0, -1), .3, .05, .4, 'goutte', .6)
echappement(G, gy(490), 40, HB+10, r=11, sail=20, soupape=False, rythme=.09, graine=4, detail=0)
banc_veine(B, bx(-355), 130, veine=False, graine=4)
for o in [o for o in bpy.data.objects if o.get('ancre') == 'assise']: bpy.data.objects.remove(o)   # le banc de rue ne compte pas : les six assises sont dans la salle
applique(B, bx(-300), 250, 'gaz', puissance=70)
lampe_ampoule((0, -40, ZL-20), (0, 0, -1), 3.8, puissance=55, portee=6)
barre('Douille_porche', (0, -40, ZL-10), (0, -40, ZL-24.5), 2.2, 'fer_noir')
affiche(B, bx(-470), 140, 'cons_deux_coups', 46, graine=2)
# chaîne d'angle de fonte et chasse-roues
chasse_roue((-492, 94, 0)); chasse_roue((412, -22, 0))
descente(B, bx(-258), 0, HB-70, r=6, graine=7)

# ---------------------------------------------------------------- dépôts, suie, gestes
depot(-200, 200, 30, 330, HA+2, 3, 'cendre', 4)
depot(XC0+30, XC1-30, YB1+10, 780, HC+2, 5, 'cendre', 6)

# ================================================================ intérieur : 6 x 7 m
IX = 300; Y0, Y1, HP = 36, 736, 298
sol_carreau(-240, IX, Y0, Y1, 1.0, graine=4, usure=.12); sol_carreau(-IX, -240, 144, Y1, 1.0, graine=5, usure=0)   # rien ne dépasse devant le logis, en retrait
cl_g = pan((-IX, (146+Y1)/2, 0), (1, 0, 0)); cl_d = pan((IX, (Y0+Y1)/2, 0), (-1, 0, 0)); cl_f = pan((0, Y1, 0), (0, -1, 0))
for M, l in ((cl_g, Y1-146), (cl_d, Y1-Y0), (cl_f, 2*IX)): cloison(M, l, HP+30, mat='brique_vernissee', detail=0)
Q = Lot('Retour'); Q.boite(-IX, -236, 140, 150, 0, HP+30, 'brique_vernissee', col=True); Q.fin()
# plafond à voûtains, trémie de l'escalier
voutains(-240, 182, 40, Y1, HP, pas=106, fleche=14); voutains(-IX, -240, 146, Y1, HP, pas=60, fleche=8); voutains(182, IX, 560, Y1, HP, pas=104, fleche=12)
Q = Lot('Chevetre'); Q.boite(178, 186, 40, 560, HP-4, ZL-12, 'fer_noir'); Q.boite(182, IX, 556, 564, HP-4, ZL-12, 'fer_noir'); Q.boite(-240, 196, 40, 46, HP, HP+30, 'brique'); Q.fin()
# palier à la loge et escalier de fonte contre le mur +X
Q = Lot('Palier'); Q.boite(200, IX, 36, 160, ZL-12, ZL, 'plaque_sol', col=True); Q.boite(196, 204, 40, 160, ZL-34, ZL-12, 'fer_noir'); Q.boite(IX-6, IX, 36, 160, ZL, ZL+225, 'brique_vernissee'); Q.boite(200, IX, 36, 42, ZL, ZL+240, 'brique_vernissee', col=True); Q.boite(200, IX, 36, 162, ZL+240, ZL+246, 'tole'); Q.fin()
ME = TR(244, 601, 0)@RZ(180)
escalier(ME, larg=108, n=18, marche=(ZL/18, 24.5), gc='d', col=True)
ancre('chemin', (244, 665, 0), id='bas', liens='milieu,haut'); ancre('chemin', (244, 110, ZL), id='haut', liens='bas,loge'); ancre('chemin', (120, 70, ZL), id='loge', liens='haut'); ancre('chemin', (0, 80, 0), id='porte', liens='milieu'); ancre('chemin', (0, 560, 0), id='milieu', liens='porte,bas')
# poêle des six sièges et son tuyau
Q = Lot('Poele'); px_, py_ = 30, 682
for a in (.8, 2.35, 3.9, 5.5): Q.cyl((px_+30*math.cos(a), py_+30*math.sin(a), 0), (px_+22*math.cos(a), py_+22*math.sin(a), 20), 3, 'fonte', 6)
Q.rev([(27, 16), (34, 20), (34, 28), (28, 32), (31, 60), (31, 88), (25, 104), (27, 108), (27, 113), (12, 120), (9, 130)], (px_, py_, 0), UZ, 'fonte', 18)
Q.boite(px_-14, px_+14, py_-33.5, py_-29, 40, 68, 'fer_noir'); Q.boite(px_-10, px_+10, py_-34.5, py_-33, 46, 58, ('braise') , '+y') ; Q.cyl((px_-14, py_-33.6, 67), (px_+10, py_-33.6, 67), 1.2, 'laiton', 6)
for z in (30, 90): Q.rev([(31.4, z-2), (32.6, z), (31.4, z+2)], (px_, py_, 0), UZ, 'laiton_mat', 18, False)
Q.tube(coudes([(px_, py_, 128), (px_, py_, 232), (px_+40, py_+30, 250), (px_+40, py_+30, HP+20)], 18), 8.5, 'tole', 12)
for z in (160, 220): Q.rev([(9, z-2), (10.4, z), (9, z+2)], (px_, py_, 0), UZ, 'fer_noir', 12, False)
Q.boite(px_-48, px_+48, py_-52, py_+40, .6, 2.4, 'tole_rouillee')
Q.rev([(9, 120), (12, 123), (12, 134), (8, 138)], (px_-14, py_-8, 0), UZ, 'cuivre', 12)          # bouilloire
# seau à houille
Q.rev([(12, 2), (16, 34), (17.5, 34), (17.5, 36)], (px_+68, py_, 0), UZ, 'tole', 12, False); Q.rev([(15.6, 24), (.3, 34)], (px_+68, py_, 0), UZ, 'charbon', 9)
Q.col(px_-36, px_+36, py_-36, py_+36, 0, 125); Q.fin()
lampe((px_, py_-44, 55), 40, (1., .42, .14), 4.5, groupe='logis'); vapeur((px_, py_-12, 142), (0, 0, 1), .2, .05, .3, 'vapeur', .3)
# six sièges de fonte
def siege(p, dirn):
    M = TR(*p)@RZ(math.degrees(math.atan2(dirn[0], -dirn[1]))); Q = Lot('Siege', M)     # regarde dirn
    for x in (-20, 20):
        for y in (-18, 18): Q.boite(x-2.2, x+2.2, y-2.2, y+2.2, 0, 44, 'fonte')
        Q.boite(x-2.2, x+2.2, 17, 22, 44, 100, 'fonte'); Q.boite(x-2, x+2, -20, 18, 62, 65, 'laiton_mat'); Q.boite(x-1.6, x+1.6, -18, -14, 46, 62, 'fonte')
    Q.boite(-23, 23, -22, 21, 43, 47, 'tole'); Q.boite(-14, 14, -16, 8, 47, 47.6, 'acier_poli')
    for z in (68, 82, 96): Q.boite(-20, 20, 18, 21, z, z+7, 'fonte')
    Q.rivets([(x, -22, 45) for x in (-18, -6, 6, 18)], (0, -1, 0), 1.3, 'bronze'); Q.col(-23, 23, -22, 22, 0, 46); Q.fin()
    ancre('assise', M@V3((0, -4, 47)), M.to_3x3()@V3((0, -1, 0)))
for y in (278, 405, 532): siege((-266, y, 1), (1, 0, 0))
for x in (-215, -130, 140): siege((x, 700, 1), (0, -1, 0))
# la presse d'essai du sceau (pièce à part) se tient à (0, 320) : un tapis de mailles usé et son garde
Q = Lot('Tapis'); Q.boite(-95, 95, 250, 400, .8, 1.8, 'mailles'); Q.trajet([(-95, 250, 1), (95, 250, 1), (95, 400, 1), (-95, 400, 1)], [(-2, 0), (2, 0), (2, 2.2), (-2, 2.2)], 'laiton_mat', True); Q.fin()
ancre('interaction', (0, 255, 0), (0, 1, 0), action='dent')
# retombées des poutres, Veine derrière les sièges, patères, la sangle de la dent, le régulateur
Q = Lot('Murs_salle')
for x in (-176, -52, 72): Q.prisme([(0, 0), (26, 0), (26, -5), (4, -34), (0, -34)], 10, 'fonte', base3((x-5, Y1+1, HP+14), -UY, UX), True); Q.boulon((x, Y1-1.5, HP-12), -UY, 2.2)
Q.cyl((-IX+9, 160, 22), (-IX+9, 620, 22), 7, 'laine_laitier', 10); Q.cyl((-IX+9, 620, 19), (-IX+9, 620, 240), 4, 'cuivre', 8); Q.cyl((-IX+9, 160, 22), (-IX-2, 160, 22), 5, 'cuivre', 8)
for y in range(190, 620, 72): Q.rev([(6.4, -2.5), (8.6, -1.5), (8.6, 1.5), (6.4, 2.5)], (-IX+9, y, 22), UY, 'fer_noir', 10, False); Q.boite(-IX-1, -IX+4, y-2, y+2, 20, 24, 'fer_noir')
Q.boite(-IX-1, -IX+2.4, 215, 565, 156, 166, 'fonte')
for k, y in enumerate(range(230, 560, 46)):
    Q.cyl((-IX+1, y, 160), (-IX+13, y, 163), 1.5, 'laiton', 6); Q.rev([(2.6, -1), (2.6, 1)], (-IX+13, y, 163), UX, 'laiton', 8)
    if k in (1, 4): Q.tube([(-IX+11, y-6, 134), (-IX+11, y, 163), (-IX+11, y+6, 134)], .8, 'mailles', 5); Q.boite(-IX+3, -IX+15, y-13, y+13, 104, 136, 'mailles'); Q.boite(-IX+14, -IX+16.4, y-13.6, y+13.6, 118, 136, 'toile'); Q.boulon((-IX+16.6, y, 122), UX, 1.8, 'laiton')
Q.boite(48, 100, Y1-5, Y1+1, 128, 186, 'laiton_mat'); Q.boite(53, 95, Y1-6, Y1-4, 133, 181, 'email_bleu'); Q.cyl((74, Y1-4, 172), (74, Y1-15, 174), 1.3, 'laiton', 6); Q.tube([(65, Y1-7, 138), (74, Y1-13, 174), (83, Y1-7, 138)], 1.2, 'mailles', 5)
Q.boite(-83, -39, Y1-9, Y1+1, 136, 262, 'fonte'); Q.rev([(25, 0), (25, 6), (22, 8)], (-61, Y1-8, 234), -UY, 'laiton_mat', 20); Q.rev([(21, 7), (21, 8.6)], (-61, Y1-8, 234), -UY, 'email_blanc', 20)
for k in range(12): a = k*pi/6; Q.boite(-61+17*math.cos(a)-1, -61+17*math.cos(a)+1, Y1-17.2, Y1-16.4, 234+17*math.sin(a)-1, 234+17*math.sin(a)+1, 'encre')
Q.barreau((-61, Y1-17, 234), (-70, Y1-17, 226), 2.2, 1.2, 'encre', UY); Q.barreau((-61, Y1-17.4, 234), (-61, Y1-17.4, 252), 1.4, 1.2, 'encre', UY); Q.cyl((-61, Y1-14, 205), (-61, Y1-8, 205), 2.4, 'laiton', 8); Q.fin()
plaque_id((74, Y1-4.95, 122), (0, -1, 0), [('DENT 17', 4.2)], 32, 12)
Q = Lot('Pendule'); Q.cyl((-61, Y1-13, 206), (-61, Y1-13, 148), .8, 'acier', 5); Q.rev([(9, -2), (10, 0), (9, 2)], (-61, Y1-13, 150), UY, 'laiton', 14); anime(Q.fin(), Matrix(), (-61, Y1-13, 205), (0, 1, 0), 'bat', .5, .13, nom='pendule')
# pupitre du greffier : balance à peser les colonnes, registre de plaques, boîtes
Q = Lot('Balance'); 
for x in (-272, -150):
    for y in (170, 232): Q.boite(x-3, x+3, y-3, y+3, 1, 86, 'fonte')
Q.boite(-282, -140, 162, 240, 84, 90, 'zinc'); Q.boite(-282, -140, 160, 163, 86, 90.6, 'laiton_mat'); Q.boite(-276, -146, 172, 230, 30, 33, 'tole')
Q.rev([(14, 90), (6, 94), (4, 148), (5.6, 150)], (-210, 202, 0), UZ, 'laiton_mat', 10); Q.barreau((-254, 202, 148), (-166, 202, 154), 4, 3, 'laiton', UY)
for x, z in ((-254, 112), (-166, 120)):
    for a in (0, 2.1, 4.2): Q.cyl((x, 202, z+34), (x+15*math.cos(a), 202+15*math.sin(a), z), .45, 'acier', 4, False)
    Q.rev([(2, z-5), (17, z), (18, z+2)], (x, 202, 0), UZ, 'laiton_mat', 14, False)
Q.rev([(9, 112), (9, 126), (5, 129)], (-166, 202, 0), UZ, 'fer_noir', 10)
for k in range(4): Q.rev([(4.6-k*.6, 90), (4.6-k*.6, 98-k), (1.8, 100-k)], (-270+k*13, 176, 0), UZ, 'laiton', 8)
for k in range(3): Q.boite(-188+k*.8, -150+k, 172, 214-k*2, 90+k*2.2, 92+k*2.2, 'laiton_mat' if k % 2 else 'cuivre')
Q.boite(-270, -215, 180, 226, 33, 62, 'peinture_verte'); Q.boite(-205, -160, 180, 225, 33, 52, 'fer_blanc')
Q.col(-282, -140, 160, 240, 0, 92); Q.fin()
ancre('poste', (-210, 275, 0), (0, -1, 0), metier='greffier'); ancre('interaction', (-210, 148, 90), (0, 1, 0), action='peser')
# râtelier des cannes à pince, horloge, patères, affiches
rayonnage(pan((-IX+1, 640, 0), (1, 0, 0)), 0, 100, 190, 4, 36, graine=7)
affiche(pan((-IX+1, 385, 0), (1, 0, 0)), 0, 150, 'aff_jour', 72, graine=3)
affiche(pan((-148, Y1-1, 0), (0, -1, 0)), 0, 160, 'aff_cle', 56, graine=4)
affiche(pan((150, Y1-1, 0), (0, -1, 0)), 0, 155, 'cons_controle', 76, graine=5)
suspension((-52, 250, HP+2), 66, 100, 7, groupe='logis'); suspension((72, 520, HP+2), 78, 90, 7, groupe='logis')

if os.environ.get('COUPE'):
    bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.type in ('MESH', 'CURVE', 'FONT'):
            zs = [(o.matrix_world@Vector(c)) for c in o.bound_box]
            if min(v.z for v in zs) > 215 or (max(v.z for v in zs) > 340 and not o.name.startswith('Frise')): bpy.data.objects.remove(o)
exporter(dict(titre='Maison de la grille', resume='La permanence du délégué de la grille dix-sept : grille du premier foyer en porche, quatre colonnes à voix, trémie de la compagnie et élévateur à godets',
              fiche='docs/ville/interieurs/maison-de-la-grille.md'), taille=(1060, 1500, 2000))
