"""Fosse aux numéros : bureau de placement du quai (VIL-INT-FOSSE). 26 x 15,7 x 17 m.
Trois arcs de fonte ouverts sur le canal, perron de quatre marches, quatre gradins, parterre debout au niveau de la rue, tableau de 240 volets au fond,
arbre à cames, chaire pendue à un pont roulant, rouage de rappel des quatre volets de tête sur le toit, tour des poids à gauche, treuil sur la loge, pavillon de crieur sur le pilier.
Vapeur : Capillaire en façade de la loge -> treuil -> colonne creuse contre la tour. Effort : treuil -> câble sans fin -> poids -> chaîne -> arbre -> volets."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('fosse_aux_numeros', 'batiment', tol=1.25)
G = np.random.default_rng(417)
PF = 0.0                                                # dessus du parterre : au niveau de la rue (le jeu pose une dalle sous tout le quartier)
DZ = 72.0                                               # palier du perron, au-dessus de la rue ; tableau, arbre et chaire montent d'autant
MZ = Matrix.Translation((0, 0, DZ))
XG, XD = -1110.0, 1110.0                                # nus intérieurs de la halle
YT = 1330.0                                             # nu du mur du tableau
AV = pan((0, 0, 0))
def B(L, x0, x1, y0, y1, z0, z1, mat, sans='', col=False): L.boite(x0, x1, y0, y1, z0, z1, mat, sans, col=col)

# =============================================== 1. SOLS : plateforme, quatre gradins, parterre usé en bandes
L = Lot('Sol')
for i in range(4):                                        # perron : quatre marches de 18 depuis le quai
    B(L, XG, XD, -30+30*i, 200 if i == 3 else 30*i, -30, 18*(i+1)-1.5, 'pierre' if i < 3 else 'beton', '-z')
for i, (a_, b_) in enumerate(((200, 290), (290, 380), (380, 470))): B(L, XG, XD, a_, b_, -30, DZ-18*(i+1)-1.5, 'beton', '-z')
L.col(XG, XD, 60, 200, -30, DZ)
for i, y in enumerate((-30, 0, 30, 60)):                  # nez du perron, usé au droit des arcs
    z = 18*(i+1)
    for x0, x1 in ((XG, -700), (-700, -420), (-420, -332), (-108, 160), (160, 420), (420, 900), (900, XD)):
        B(L, x0+.5, x1-.5, y-2, y+6, z-4, z+1.2, 'acier_poli' if x0 in (-700, 160) else 'laiton_mat' if i == 3 else 'fonte', '-z')
for i, y in enumerate((200, 290, 380, 470)):              # nez de marche : cornière de fonte, polie au centre des arcs
    z = DZ-18*i
    for x0, x1 in ((XG, -700), (-700, -420), (-420, 160), (160, 420), (420, 900), (900, XD)):
        poli = x0 in (-700, 160); B(L, x0+.5, x1-.5, y-7, y+1.5, z-4, z+1.2, 'acier_poli' if poli else 'fonte', '-z')
    for x in np.arange(XG+60, XD, 210): B(L, x-1.5, x+1.5, y-1, y+2, z-18, z-4, 'fer_noir', '+y')
def dalles(x0, x1, y0, y1, z, pas, mats, poids, e=1.5):
    X = np.linspace(x0, x1, max(1, round((x1-x0)/pas))+1); Y = np.linspace(y0, y1, max(1, round((y1-y0)/pas))+1)
    for i in range(len(X)-1):
        for j in range(len(Y)-1): B(L, X[i]+.5, X[i+1]-.5, Y[j]+.5, Y[j+1]-.5, z-e, z+float(G.uniform(-.25, .25)), str(G.choice(mats, p=poids)), '-z')
dalles(XG, XD, 66, 200, DZ+.9, 185, ['pave', 'pierre', 'plaque_sol'], [.62, .28, .10])
for i, (a, b_) in enumerate(((200, 283), (290, 373), (380, 463))): dalles(XG, XD, a, b_, DZ-18*(i+1), 230, ['pierre', 'pave'], [.7, .3])
for i in range(3): dalles(XG, XD, -23+30*i, 30*i, 18*(i+1)+.6, 280, ['pierre', 'pave'], [.8, .2])
B(L, XG, XD, 470, YT, -30, PF-1.5, 'beton', '-z'); L.col(XG, XD, 470, YT+30, -30, PF)
# parterre : bandes usées là où la file s'arrête, fond presque neuf
for y0, y1, m in ((470, 540, 'pave'), (540, 610, 'plaque_sol'), (610, 670, 'pave'), (670, 740, 'plaque_sol'), (740, 800, 'pave'), (800, 860, 'plaque_sol'), (860, 1000, 'pave'), (1000, 1100, 'beton'), (1100, YT, 'carreau_ciment')):
    dalles(XG, XD, y0, y1, PF, 240 if m != 'plaque_sol' else 300, [m, 'pave'] if m != 'carreau_ciment' else [m, m], [.9, .1])
# rangs peints au pochoir sur les bandes (chaque place a son talon)
for r, y in enumerate((575, 705, 830)):
    for i in range(8):
        x = -640+i*185+float(G.uniform(-6, 6))
        for s in (-1, 1): B(L, x+s*12-6, x+s*12+6, y-18, y+14, PF, PF+.35, 'peinture_creme' if r else 'peinture_rouge', '-z')
# caniveau et grille d'eau au pied du dernier gradin
B(L, XG, XD, 473, 491, PF, PF+.6, 'trou', '-z')
for x in np.arange(XG+8, XD, 44): B(L, x-2, x+2, 472, 492, PF, PF+1.6, 'fonte', '-z')
L.fin()
L = Lot('Seuil')
for x in np.arange(-1304, 1290, 118): B(L, x+.6, min(x+117.4, 1304), -56, 3, -6, .9+float(G.uniform(0, .5)), 'pierre', '-z')
L.fin()
rampe = Matrix.Translation((0, 335, DZ/2))@Matrix.Rotation(-math.atan2(72, 270), 4, 'X')   # rampe à la place des gradins
boite_col((0, 0, -9), (XD-XG, math.hypot(270, 72), 18), rampe)
boite_col((0, 0, -9), (XD-XG, math.hypot(120, 72), 18), Matrix.Translation((0, 0, DZ/2))@Matrix.Rotation(math.atan2(72, 120), 4, 'X'))

# =============================================== 2. ARCS DE FONTE, colonnes, frise
L = Lot('Arcs')
def arc(x0, x1, zn, fl, y=6.0):
    cx, a = (x0+x1)/2, (x1-x0)/2; n = 12; T = np.linspace(math.pi, 0, n+1)
    P = lambda t, e=0.: V3((cx+(a-e*1.0)*math.cos(t), y, zn+(fl-e)*math.sin(t)))
    for e, w, h_, m in ((0, 30, 9, 'fonte'), (34, 24, 7, 'fonte')):
        for t, u in zip(T, T[1:]): L.barreau(P(t, e), P(u, e), w, h_, m, UY)
    for t in np.linspace(math.pi*.93, math.pi*.07, 6): L.barreau(P(t, 3), P(t, 31), 5, 7, 'fonte', UY)
    for i, t in enumerate(T[1:-1:2][:5]):
        q = P(t, 17); L.rev([(8, -4), (11, -3), (11, 3), (8, 4), (8, -4)], q, UY, 'fonte', 8, False)
    # écoinçons : anneaux ajourés entre l'extrados et la frise
    for s in (-1, 1):
        for f_, rr in ((.86, 46), (.62, 25)):
            x = cx+s*a*f_; z_ = zn+fl*math.sqrt(1-f_**2)+rr+4
            if z_+rr > 718: rr = max(14, (718-(zn+fl*math.sqrt(1-f_**2)))/2); z_ = 718-rr
            L.rev([(rr-6, -4), (rr, -3), (rr, 3), (rr-6, 4), (rr-6, -4)], (x, y, z_), UY, 'fonte', 8, False)
            for k in range(3): t = k*math.pi/3; L.barreau((x-math.cos(t)*(rr-4), y, z_-math.sin(t)*(rr-4)), (x+math.cos(t)*(rr-4), y, z_+math.sin(t)*(rr-4)), 3, 3, 'fonte', UY, False)
    B(L, cx-14, cx+14, y-18, y+14, zn+fl-42, zn+fl+12, 'fonte')            # clef numérotée
    L.cyl((cx, y-19, zn+fl-16), (cx, y-18, zn+fl-16), 10, 'email_blanc', 14)
    return cx
ARCS = ((-1080, -340, 440, 262), (-100, 478, 440, 224), (522, 1082, 440, 200))
CX = [arc(*a) for a in ARCS]
for i, cx in enumerate(CX[:0]): texte(str(i+1), base3((cx, -14, ARCS[i][2]+ARCS[i][3]-16), UX, -UY), 13, 'encre')
# montants fins : reprise des reins d'arcs jusqu'à la frise
for x in (-1095, -340, -99, 500, 1096):
    B(L, x-10, x+10, -4, 18, 440, 722, 'fonte')
    for z in (470, 560, 650): B(L, x-15, x+15, -7, 20, z-4, z+4, 'fonte')
L.fin()
for x, r in ((-1094, 19), (-346, 15), (-94, 15), (500, 20), (1094, 19)): colonne((x, 6, 0), 446, r, 'fonte', 0, cannelee=False, n=8)
# pied des colonnes : manchons de réparation et chasse-roues
L = Lot('Manchons')
for x, z, r in ((500, 92, 26), (-1094, 150, 23)):
    L.cyl((x, 6, z-26), (x, 6, z+26), r, 'tole_rouillee', 14)
    for q in (-20, 20): L.rev([(r, -3), (r+2.4, -3), (r+2.4, 3), (r, 3)], (x, 6, z+q), UZ, 'fer_noir', 14, False)
    for q in (-20, 0, 20): L.boulon((x, 6-r, z+q), -UY, 2.4, 'laiton')
L.fin()
for x in (-1150, 1150): chasse_roue((x, -26, 0))
poutre_treillis((-1112, 8, 716), (-330, 8, 716), 52, 24, 'fer_noir', 0, 100)
poutre_treillis((-112, 8, 716), (1112, 8, 716), 52, 24, 'fer_noir', 0, 100)
L = Lot('Frise')
for x0, x1 in ((-1115, -332), (-108, 1115)):
    B(L, x0, x1, -8, 24, 768, 776, 'fonte'); B(L, x0, x1, -13, 24, 776, 782, 'zinc')
    for x in np.arange(x0+40, x1, 86): B(L, x-5, x+5, -12, -2, 754, 768, 'fonte')
L.fin()
# tableau de tête : quatre volets géants lisibles depuis l'autre rive (le métier du lieu en ombre chinoise)
SG = dict(a=(0, 1, 1, 1), b=(1, 1, 1, .5), c=(1, .5, 1, 0), d=(0, 0, 1, 0), e=(0, .5, 0, 0), f=(0, 1, 0, .5), g=(0, .5, 1, .5))
def grand_chiffre(L, c, x, z, y, mat):
    w, h, e = 62.0, 124.0, 17.0
    for k in dict({'0': 'abcdef', '1': 'bc', '4': 'fgbc', '7': 'abc'})[c]:
        ax, az, bx, bz = SG[k]; X0, X1 = x-w/2+min(ax, bx)*w, x-w/2+max(ax, bx)*w; Z0, Z1 = z-h/2+min(az, bz)*h, z-h/2+max(az, bz)*h
        if az == bz: B(L, X0+2, X1-2, y, y+1.5, Z0-e/2, Z0+e/2, mat, '+y')
        else: B(L, X0-e/2, X0+e/2, y, y+1.5, Z0+3, Z1-3, mat, '+y')
SZ = 112.0                                                                # le tableau se détache sur le ciel, à claire-voie dessous
L = Lot('Cadre_signal')
for x in (228, 372+8, 530, 680, 832+56): B(L, x-9, x+9, -16, 4, 800, (1052 if x in (228, 888) else 1022)+SZ, 'fonte')
for z0, z1 in ((806, 824), (806+SZ, 824+SZ), (1010+SZ, 1028+SZ)): B(L, 219, 897, -18, 6, z0, z1, 'fer_noir')
for x0, x1 in ((228, 379), (379, 530), (530, 680), (680, 888)):            # croix sous les volets
    L.barreau((x0, -6, 820), (x1, -6, 810+SZ), 6, 4, 'fer_noir', UY); L.barreau((x1, -6, 820), (x0, -6, 810+SZ), 6, 4, 'fer_noir', UY)
for x in (228, 888):                                                       # jambes de force vers le toit
    L.barreau((x, 0, 1000+SZ), (x, 170, 778), 9, 9, 'fer_noir'); B(L, x-12, x+12, 150, 190, 770, 782, 'fonte')
    B(L, x-13, x+13, -20, 8, 1046+SZ, 1060+SZ, 'bronze')
for x in np.arange(240, 890, 108): L.boulon((x, -18, 815+SZ), -UY, 3, 'laiton'); L.boulon((x, -18, 1019+SZ), -UY, 3, 'laiton')
L.cyl((212, -6, 1053+SZ), (912, -6, 1053+SZ), 5, 'acier_poli', 8)
L.fin()
XS = (305, 455, 605, 755)
for k, (x, c) in enumerate(zip(XS, '041')):
    L = Lot('Volet_signal'); B(L, x-66, x+66, -12, -8, 830+SZ, 1004+SZ, 'email_blanc'); grand_chiffre(L, c, x, 917+SZ, -13.5, 'encre'); L.cyl((x-70, -10, 1004+SZ), (x+70, -10, 1004+SZ), 3, 'acier', 6); L.fin()
L = Lot('Boitiers_signal')
ZG = 1262.0
for x in XS:
    for sx in (-1, 1): B(L, x+sx*70-4, x+sx*70+4, -38, -6, 824+SZ, 1010+SZ, 'fer_noir')
    L.add('cuivre', [(x-75, -52, 1006+SZ), (x+75, -52, 1006+SZ), (x+75, -10, 1036+SZ), (x-75, -10, 1036+SZ)], [(0, 1, 2, 3), (3, 2, 1, 0)])
    B(L, x-74, x+74, -40, -6, 818+SZ, 830+SZ, 'fonte')
    L.barreau((x, -20, 1036+SZ), (x+30, -20, ZG), 7, 6, 'acier_poli', UY)          # biellette : rouage -> axe du volet
for x in (228, 888): B(L, x-10, x+10, -14, 6, 1028+SZ, ZG+40, 'fonte')
B(L, 219, 897, -4, 8, ZG-8, ZG+8, 'fer_noir')
for x, zb in ((196, 846), (926, 868)):                                             # contrepoids pendus aux bouts
    L.cyl((x, -24, zb+78), (x, -24, 1053+SZ), 3.2, 'acier', 6)
    for k in range(4): L.rev([(1, 0), (24, 1), (24, 16), (1, 17)], (x, -24, zb+k*19), UZ, 'fonte', 10, False)
L.fin()
def rouage(nom, x, z, n, ton, mat):
    R = 5.0*n/2; w = Lot(nom); P = []
    for k in range(n):
        t = 2*math.pi*k/n
        for dt, r in ((-.3, R-6), (-.13, R+4), (.13, R+4), (.3, R-6)): P.append((r*math.cos(t+dt*2*math.pi/n), r*math.sin(t+dt*2*math.pi/n)))
    c = V3((x, -20, z)); ex = lambda a, b, y: (x+a, y, z+b)
    for k in range(len(P)):                                                        # jante dentée
        (a0, b0), (a1, b1) = P[k], P[(k+1) % len(P)]; i0, i1 = (R-13)/math.hypot(a0, b0), (R-13)/math.hypot(a1, b1)
        w.add(mat, [ex(a0, b0, -26), ex(a1, b1, -26), ex(a1*i1, b1*i1, -26), ex(a0*i0, b0*i0, -26)], [(0, 1, 2, 3)])
        w.add(mat, [ex(a0, b0, -26), ex(a1, b1, -26), ex(a1, b1, -14), ex(a0, b0, -14)], [(0, 3, 2, 1)])
    for k in range(4): t = 2*math.pi*k/4+.4; w.barreau(c, c+V3(((R-10)*math.cos(t), 0, (R-10)*math.sin(t))), 9, 6, 'fonte', UY)
    w.rev([(13, -10), (13, 10), (5, 14)], c, UY, 'fonte', 10, False)
    anime(w.fin(), Matrix(), tuple(c), UY, 'tourne', ton, nom=nom.lower())
    L = Lot(nom+'_axe'); L.cyl((x, -32, z), (x, 0, z), 4.5, 'acier_poli', 6); L.fin()
for k, x in enumerate(XS): rouage('Roue_compte_%d' % k, x, ZG, 28, .1, 'laiton')
L = Lot('Potences_renvoi'); [B(L, x+70, x+80, -4, 8, ZG, ZG+82, 'fer_noir') for x in XS[:-1]]; L.fin()
for k, x in enumerate(XS[:-1]): rouage('Renvoi_compte_%d' % k, x+75, ZG+80.5, 16, -.175, 'laiton_mat')
piv_s = pivot('volet_signal', (XS[3], -10, 1004+SZ), axe=(0, 0, 1), x=(1, 0, 0))
Q = Lot('Volet_signal_mobile'); B(Q, XS[3]-66, XS[3]+66, -12, -8, 830+SZ, 1001+SZ, 'email_blanc'); grand_chiffre(Q, '7', XS[3], 917+SZ, -13.5, 'encre_rouge')
with pris(piv_s): Q.fin(); barre('Axe_signal', (XS[3]-70, -10, 1004+SZ), (XS[3]+70, -10, 1004+SZ), 3, 'acier', n=6)
for x, rr, nom, ton in ((936, 44, 'Roue_signal', .15), (188, 30, 'Pignon_signal', -.22)):
    w = Lot(nom); w.rev([(rr-8, -5), (rr, -5), (rr, 5), (rr-8, 5), (rr-8, -5)], (x, -6, (1053+SZ)), UX, 'laiton', 20, False)
    for k in range(18): t = k*math.pi/9; w.barreau((x, -6+(rr-1)*math.cos(t), (1053+SZ)+(rr-1)*math.sin(t)), (x, -6+(rr+7)*math.cos(t), (1053+SZ)+(rr+7)*math.sin(t)), 9, 6, 'laiton', UX)
    for t in (0, 1.57): w.barreau((x, -6-(rr-6)*math.cos(t), (1053+SZ)-(rr-6)*math.sin(t)), (x, -6+(rr-6)*math.cos(t), (1053+SZ)+(rr-6)*math.sin(t)), 6, 5, 'fonte', UX)
    anime(w.fin(), Matrix(), (x, -6, (1053+SZ)), UX, 'tourne', ton, nom=nom.lower())
L = Lot('Arbres_signal'); L.cyl((180, -6, (1053+SZ)), (214, -6, (1053+SZ)), 5, 'acier', 8); L.cyl((910, -6, (1053+SZ)), (944, -6, (1053+SZ)), 5, 'acier', 8); L.fin()

# enseigne émaillée vissée sur la poutre de la travée large
plaque_id((515, -18, 743), (0, -1, 0), [('PLACEMENT DU QUAI · 4 H 30', 40)], 640, 50, 'email_blanc')
L = Lot('Pattes_enseigne'); [B(L, x-5, x+5, -18.5, -2, 735, 751, 'fer_noir') for x in (230, 515, 800)]; L.fin()

# =============================================== 3. PILIER PLEIN, pavillon de crieur
mur(pan((-220, -12, 0)), 220, 1198, [], 'brique', 30, z=-30, chants='gd')
mur(pan((-220, 208, 0), (0, 1, 0)), 220, 1198, [], 'brique', 30, z=-30, chants='gd', col=False, detail=0, pas=240.)
for s in (-1, 1): mur(pan((-220+s*110, 98, 0), (s, 0, 0)), 220, 1198, [], 'brique', 30, z=-30, chants='', col=False, detail=0, pas=240.)
L = Lot('Pilier_orne')
for z, e, h_ in ((0, 8, 86), (420, 7, 16), (720, 10, 22), (1060, 16, 24), (1084, 26, 14)):
    B(L, -330-e, -110+e, -12-e, 208+e, z, z+h_, 'pierre')
for x in (-318, -122):                                                      # chaînes d'angle
    for k, z in enumerate(np.arange(110, 700, 46)): B(L, x-14-(k % 2)*5, x+14+(k % 2)*5, -16, -10, z, z+28, 'pierre', '+y')
for z in (300, 640, 940):                                                   # tirants à croix
    for x in (-276, -164):
        L.cyl((x, -13, z), (x, -18, z), 7, 'fer_noir', 8)
        for a_ in (.79, -.79): L.barreau((x-22*math.cos(a_), -17, z-22*math.sin(a_)), (x+22*math.cos(a_), -17, z+22*math.sin(a_)), 5, 3, 'fer_noir', UY)
L.cyl((-220, -12, 900), (-220, -26, 900), 66, 'fonte', 24); L.rev([(58, -2), (68, 2), (66, 8), (57, 6)], (-220, -26, 900), -UY, 'laiton', 24, False)
L.fin()
cadran(base3((-220, -28, 900), UX, -UY), 55, 12, 6, 4.5, 12, animer=(.02, .5))
plaque_id((-220, -16, 232), (0, -1, 0), [('AIGUILLE BASSE :', 19), ('RENTREZ.', 19), ('NE DISCUTEZ PAS.', 17)], 206, 84, 'email_blanc')
affiche(pan((-220, -12, 0)), 6, 118, 'tarif_journee', 92, graine=2)
affiche(pan((-220, -12, 0)), -12, 330, 'rec_on_demande', 104, graine=5)
rapiecage(pan((-220, -12, 0)), 36, 520, 74, 98, 'brique', 3)
applique(pan((-220, -12, 0)), 0, 408, 'abat', 70, 8)
# pavillon du crieur, 2,2 m, coiffe le pilier
L = Lot('Pavillon')
c = V3((-220, 98, 1098))
B(L, -346, -94, -28, 224, 1098, 1110, 'fer_noir')
for k in range(8):
    t = math.pi/8+k*math.pi/4; p = c+V3((118*math.cos(t), 118*math.sin(t), 12)); L.cyl(p, p+UZ*221, 6, 'fonte', 8); L.rev([(10, -1), (10, 6), (6, 12)], p, UZ, 'fonte', 8, False)
    q = c+V3((118*math.cos(t+math.pi/4), 118*math.sin(t+math.pi/4), 12)); m = (p+q)/2
    for z, w in ((0, 3.4), (92, 4.6), (200, 6)): L.barreau(p+UZ*z, q+UZ*z, w, w, 'laiton_mat' if z == 92 else 'fonte', UZ)
    if k not in (5, 4): L.add('tole' if k % 3 else 'peinture_verte', [p+UZ*3, q+UZ*3, q+UZ*88, p+UZ*88], [(0, 1, 2, 3), (3, 2, 1, 0)])
    L.barreau(p+UZ*170, m+UZ*206, 3, 3, 'fonte', UZ); L.barreau(q+UZ*170, m+UZ*206, 3, 3, 'fonte', UZ)
L.rev([(150, 0), (150, 7), (112, 32), (60, 98), (26, 130), (12, 144), (9, 152)], c+UZ*205, UZ, 'zinc', 8, False)
L.rev([(146, 1), (1, 1)], c+UZ*205, UZ, 'fer_noir', 8, False)
L.cyl(c+UZ*353, c+UZ*419, 3, 'fer_noir', 6); L.rev([(1, -9), (9, -3), (9, 3), (1, 9)], c+UZ*391, UZ, 'laiton', 8, False)
B(L, -220, -168, 96, 100, 1495, 1507, 'laiton')                                             # girouette en aiguille
L.cyl(c+UZ*415, c+UZ*429, 4, 'laiton', 6)
# trompe de crieur (vers le canal) et cloche de fermeture
for a_, b_, ra, rb in (((-245, 92, 1246), (-252, 40, 1250), 6, 9), ((-252, 40, 1250), (-262, -4, 1262), 9, 16), ((-262, -4, 1262), (-270, -36, 1276), 16, 34), ((-270, -36, 1276), (-274, -52, 1282), 34, 52)):
    d = V3(b_)-V3(a_); L.rev([(ra, 0), (rb, d.length)], a_, d, 'laiton', 14, False)
L.rev([(53, -1), (1, -20)], (-274, -52, 1282), V3((-4, -16, 6)), 'trou', 14, False)
L.cyl((-245, 92, 1246), (-245, 98, 1246), 14, 'cuivre', 10); L.cyl((-245, 98, 1110), (-245, 98, 1240), 4, 'cuivre', 8); B(L, -330, -110, 94, 102, 1300, 1308, 'fer_noir')
L.rev([(2, 0), (13, -4), (17, -16), (20, -34), (27, -46), (25, -48)], (-180, 30, 1286), UZ, 'bronze', 14, False); L.cyl((-180, 30, 1286), (-180, 30, 1304), 3, 'fer_noir', 6); L.barreau((-180, 30, 1304), (-220, 98, 1304), 5, 5, 'fer_noir')
L.fin()
vapeur((-274, -56, 1284), (-.15, -.9, .35), .35, .2, 1.4, 'vapeur', .25)
lampe((-220, 70, 1270), 60, portee=9, groupe='signal')
L = Lot('Lanterne_crieur'); L.rev([(10, 0), (13, -14), (8, -26)], (-220, 98, 1312), UZ, 'verre_ambre', 8, False); L.rev([(4, -8), (2, -18)], (-220, 98, 1312), UZ, 'lampe', 6, False); L.cyl((-220, 98, 1308), (-220, 98, 1330), 2, 'fer_noir', 6); L.fin()

# =============================================== 4. NEF GAUCHE (berceau) et NEF DROITE (verrière à lanterneau)
halle(pan((-720, 0, 0)), 0, 780, 1330, 820, fleche=230, genre='arc', z=-30, murs='g', debord=30, allumee=.45, graine=3, lanterneau=True, detail=0)
mur(pan((XD+16, 665, 0), (1, 0, 0)), 1330, 870, [baie(u, 640, 110, 160, 'arc') for u in (-470, -170, 140, 450)], 'brique', 32, z=-30, chants='gd', detail=0, pas=230.)
for u in (-470, -170, 140, 450): fenetre(pan((XD+16, 665, 0), (1, 0, 0)), baie(u, 640, 110, 160, 'arc'), (2, 2), graine=int(u)+600, allumee=.4)
verriere_halle(-100, XD+14, 130, 1010, 778, fleche=178, pas=170, lanterneau=True, allumee=.4, graine=9, detail=0)
L = Lot('Toit_plats')
for y0, y1 in ((-4, 130), (1010, YT+36)):
    B(L, -110, XD+32, y0, y1, 752, 778, 'bitume'); B(L, -110, XD+32, y0, y1, 746, 752, 'fer_noir', '+z')
    for x in np.arange(-60, XD, 190): B(L, x-6, x+6, y0, y1, 722, 746, 'fer_noir', '+z')
for y in (130, 570, 1010):                                                   # entraits de la verrière
    B(L, -110, XD, y-7, y+7, 758, 778, 'fer_noir')
    for x in np.arange(130, XD-100, 300): L.cyl((x, y, 778), (x, y, 860), 1.8, 'fer_noir', 6)
B(L, -110, XD+34, -16, -2, 778, 800, 'brique'); B(L, -110, XD+36, -20, 2, 800, 806, 'pierre')
L.fin()

# =============================================== 5. MUR DU TABLEAU et 240 volets
mur(pan((0, YT, 0)), 2220, 940, [], 'brique', 34, z=-30, interieur='brique', chants='gd')
L = Lot('Couronne_mur'); B(L, XG-4, XD+4, YT-6, YT+40, 838, 848, 'pierre'); L.fin()
L = Lot('Cadre_tableau')
for i in range(13): z = 170+DZ+i*40; B(L, -1006, 1006, YT-9, YT, z-1.6, z+1.6, 'fer_noir', '+y')
for i in range(21): x = -1000+i*100; B(L, x-4.6, x+4.6, YT-12, YT, 162+DZ, 658+DZ, 'fer_noir', '+y')
B(L, -1022, 1022, YT-22, YT, 652+DZ, 668+DZ, 'fonte', '+y'); B(L, -1022, 1022, YT-22, YT, 156+DZ, 170+DZ, 'fonte', '+y')
B(L, -1022, -1006, YT-22, YT, 156+DZ, 668+DZ, 'fonte'); B(L, 1006, 1022, YT-22, YT, 156+DZ, 668+DZ, 'fonte')
SEG = dict(a=(0, 1, 1, 1), b=(1, 1, 1, .5), c=(1, .5, 1, 0), d=(0, 0, 1, 0), e=(0, .5, 0, 0), f=(0, 1, 0, .5), g=(0, .5, 1, .5))
DIG = ['abcdef', 'bc', 'abged', 'abgcd', 'fgbc', 'afgcd', 'afgedc', 'abc', 'abcdefg', 'abcdfg']
def numero(Lq, txt, x, z, y, mat, T=None):
    """chiffres de 300 au pochoir (segments à ponts)"""
    w, h, p, e = 12.0, 26.0, 18.0, 3.6
    x0 = x-(len(txt)*p-6)/2
    for k, c in enumerate(txt):
        for s in DIG[int(c)]:
            ax, az, bx, bz = SEG[s]; X0, X1 = x0+k*p+min(ax, bx)*w, x0+k*p+max(ax, bx)*w; Z0, Z1 = z-h/2+min(az, bz)*h, z-h/2+max(az, bz)*h
            if az == bz: q = [(X0+.7, y, Z0-e/2), (X1-.7, y, Z0-e/2), (X1-.7, y, Z0+e/2), (X0+.7, y, Z0+e/2)]
            else: q = [(X0-e/2, y, Z0+1.2), (X0+e/2, y, Z0+1.2), (X0+e/2, y, Z1-1.2), (X0-e/2, y, Z1-1.2)]
            Lq.add(mat, q, [(0, 1, 2, 3)], T=T)
NUMS = G.choice(np.arange(101, 4999), 240, replace=False)
TOMBENT = {(3, 8): 0, (6, 5): 1, (9, 10): 2, (12, 3): 3, (15, 7): 4, (17, 9): 5}      # colonne, rang (du bas)
VOLETS = []
for i in range(20):
    for j in range(12):
        x = -950+i*100; z = 190+DZ+j*40; n = 417 if (i, j) == (8, 4) else int(NUMS[i*12+j]); txt = f'{n:04d}'
        B(L, x-45, x+45, YT-1.2, YT, z-18, z+18, 'trou', '+y-x+x-z+z')
        if (i, j) in TOMBENT: VOLETS.append((x, z, txt, TOMBENT[(i, j)])); continue
        if (i, j) == (2, 1): continue                                       # volet arraché : plaque pendue plus bas
        poli = i*12+j < 40; r = G.random(); mt = 'email_blanc' if poli else ('email_blanc' if r > .2 else 'fer_blanc' if r > .08 else 'tole_rouillee')
        T = Matrix.Translation((x, YT-7, z))@Matrix.Rotation(math.radians(float(G.normal(0, .7)) if (i, j) != (14, 2) else 9), 4, 'Y')
        L.boite(-44.5, 44.5, -1, 1, -17.5, 17.5, mt, '+y-x+x-z', T=T)
        numero(L, txt, 0, 0, -1.05, 'encre' if mt != 'tole_rouillee' else 'peinture_creme', T)
        if poli and j % 2 == 0 and i % 2 == 0:
            for s in (-1, 1): L.boite(s*34-2.5, s*34+2.5, -2.2, 0, 14, 20, 'laiton' if poli else 'bronze', '+y', T=T)
# volet 112 écaillé, plaque de secours pendue au volet arraché
x112, z112 = -950+9*100, 190+DZ+3*40
for dx, dz, r_ in ((28, -9, 7), (33, -4, 4), (23, -13, 3.5)): L.cyl((x112+dx, YT-8.4, z112+dz), (x112+dx, YT-8.9, z112+dz), r_, 'fer_noir', 9)
x_, z_ = -950+2*100, 190+DZ+40
for s in (-1, 1): L.cyl((x_+s*14, YT-7, z_+20), (x_+s*24, YT-11, z_-4), .6, 'acier', 4)
L.boite(-28, 28, -1, .6, -12, 12, 'tole', T=Matrix.Translation((x_+2, YT-11, z_-12))@Matrix.Rotation(.12, 4, 'Y')); numero(L, '1906', x_+2, z_-12, YT-12.4, 'peinture_creme')
L.fin()
for x, z, txt, k in VOLETS:
    piv = pivot(f'volet_{k}', (x, YT-10, z+17), axe=(0, 0, 1), x=(1, 0, 0))
    Q = Lot('Volet_mobile'); Q.boite(x-44.5, x+44.5, YT-11, YT-9, z-18, z+17, 'email_blanc'); numero(Q, txt, x, z, YT-11.25, 'encre_rouge')
    with pris(piv): Q.fin(); barre('Axe_volet', (x-46, YT-10, z+17), (x+46, YT-10, z+17), 1.2, 'acier', n=6)
    tourner(piv, x=-92); piv['repos'] = [list(r) for r in piv.matrix_local]; VOLETS[[v[3] for v in VOLETS].index(k)] = (x, z, txt, k, piv)
# abat-jour du tableau : quatre cols de cygne et leur conduite
L = Lot('Rampe_tableau', MZ)
L.cyl((-1020, YT-2, 700), (1020, YT-2, 700), 2.4, 'cuivre', 8)
for x in (-750, -250, 250, 750):
    L.tube([(x, YT-2, 700), (x, YT-36, 712), (x, YT-72, 706), (x, YT-86, 692)], 2.2, 'fer_noir', 6); L.rev([(4, 0), (8, -6), (24, -18), (26, -20), (23, -19), (7, -11)], (x, YT-86, 694), UZ, 'email_blanc', 14, False); L.rev([(11, -6), (5, -13), (1, -21)], (x, YT-86, 694), UZ, 'lampe', 8, False)
    lampe((x, YT-92, 668+DZ), 110, (1., .66, .3), 7.5, (0, .7, -1), 130, groupe='atelier')
L.fin()

# =============================================== 6. ARBRE À CAMES, cames, tringles, train et échappement
YA, ZA = YT-30, 118.0+DZ
m = 2.0; train_rep, vit = train('Minuterie', base3((-1052, YA, ZA-(12+24)*m/2-(12+24)*m/2), (0, 1, 0), (-1, 0, 0)), [(m, 12, 24, -math.pi/2), (m, 12, 24, -math.pi/2)], .6, mats=('acier', 'laiton_mat', 'bronze', 'laiton'), ep=3.0)
arbre = barre('Arbre_cames', (-1060, YA, ZA), (1030, YA, ZA), 7.0, 'acier_poli', n=10)
pa = rotor(arbre, -vit)
cams = []
for i in range(20):
    x = -950+i*100
    for k, (dx, ph) in enumerate(((-30, 0), (26, 3.1))):
        a0 = ph+i*.63; C = [((21+15*max(0, math.cos(t-a0))**4)*math.cos(t), (21+15*max(0, math.cos(t-a0))**4)*math.sin(t)) for t in np.linspace(0, 2*math.pi, 8, endpoint=False)]
        cams.append(plaque('Came', [C], 9.0, base3((x+dx, YA, ZA), (0, 1, 0), (1, 0, 0)), 'laiton' if (i+k) % 3 else 'bronze', 0))
attacher(cams, pa)
L = Lot('Paliers_arbre')
for x in np.arange(-1000, 1001, 200):
    B(L, x-6, x+6, YA-8, YA+8, ZA-13, ZA+4, 'fonte'); B(L, x-4, x+4, YA-5, YT, ZA-18, ZA-11, 'fonte'); B(L, x-11, x+11, YT-4, YT, ZA-30, ZA+6, 'fonte'); L.cyl((x, YA, ZA+4), (x, YA, ZA+12), 2.2, 'laiton', 7)
for i in range(20):                                                          # tringles à crochet jusqu'au cadre
    x = -950+i*100
    for dx in (-30, 26): L.cyl((x+dx, YA+4, ZA+34), (x+dx, YT-10, 160+DZ), 2.4, 'acier', 4)
    B(L, x-36, x+34, YT-14, YT-8, 150+DZ, 157+DZ, 'laiton_mat')
    if i % 4 == 0: B(L, x-20, x-4, YT-.8, YT, 60+DZ, 66+DZ, 'peinture_creme', '+y')   # craie de la veille
# échappement : roue à rochet, ancre à palettes, balancier
z0 = ZA-(12+24)*m/2-(12+24)*m/2
for x in (-1046, -1062): B(L, x-2, x+2, YA-10, YT, z0-6, z0+6, 'fonte')
B(L, -1070, -1038, YT-6, YT, z0-18, ZA+30, 'fonte')
L.cyl((-1064, YA, z0), (-1040, YA, z0), 2.6, 'acier', 8)
B(L, -1059, -1055, YA-26, YT, z0-10, ZA+8, 'fonte')
L.cyl((-1064, YA, z0+36), (-1042, YA, z0+36), 3, 'acier', 6); L.cyl((-1058, YA, z0+56), (-1032, YA, z0+56), 3.4, 'acier', 6); L.cyl((-1064, YA, ZA), (-1052, YA, ZA), 4, 'acier', 6)
L.fin()
R_ = [((34 if k % 2 == 0 else 26)*math.cos(k*math.pi/15+(.12 if k % 2 else 0)), (34 if k % 2 == 0 else 26)*math.sin(k*math.pi/15+(.12 if k % 2 else 0))) for k in range(30)]
pe = rotor(plaque('Rochet', [R_], 2.0, base3((-1040, YA, z0), (0, 1, 0), (1, 0, 0)), 'laiton', 0), .6)
Q = Lot('Ancre_echappement'); Q.barreau((-1036, YA-32, z0+30), (-1036, YA, z0+56), 6, 6, 'acier', UX); Q.barreau((-1036, YA+32, z0+30), (-1036, YA, z0+56), 6, 6, 'acier', UX); Q.barreau((-1036, YA, z0+56), (-1036, YA, z0-82), 4, 4, 'acier', UX); Q.cyl((-1040, YA, z0-82), (-1031, YA, z0-82), 22, 'laiton', 14)
anime(Q.fin(), Matrix(), (-1036, YA, z0+56), UX, 'bat', .6, .18, nom='ancre_palettes')
# chaîne sans fin vers la tour des poids, par une lumière dans le mur
L = Lot('Lumiere_chaine'); B(L, -1092, -1058, YT-3, YT, ZA-20, ZA+20, 'trou', '+y'); B(L, -1096, -1054, YT-6, YT, ZA+20, ZA+26, 'fonte'); L.fin()
for y in (YA, 1452): pignon_chaine((-1075, y, ZA), (1, 0, 0), 10, 3.6, 2.2, 'acier', vit*-1)
r_ = 10*3.6/(2*math.pi); chaine([(-1075, YA+r_*math.cos(t), ZA+r_*math.sin(t)) for t in np.linspace(math.pi/2, 3*math.pi/2, 7)]+[(-1075, 1452+r_*math.cos(t), ZA+r_*math.sin(t)) for t in np.linspace(-math.pi/2, math.pi/2, 7)], 30.0, 6.0)

# =============================================== 7. TOUR DES POIDS
TX, TY, HT = -1180.0, 1450.0, 1600.0
L = Lot('Tour')
a = 106.0
B(L, TX-118, TX+118, TY-116, TY+106, -30, 24, 'pierre'); L.col(TX-112, TX+112, TY-110, TY+106, -30, 620)
for sx in (-1, 1):
    for sy in (-1, 1):
        B(L, TX+sx*a-11, TX+sx*a+11, TY+sy*a-11, TY+sy*a+11, 24, HT, 'fer_noir'); B(L, TX+sx*a-15, TX+sx*a+15, TY+sy*a-15, TY+sy*a+15, 24, 32, 'fonte')
Zs = [24, 270, 510, 740, 960, 1170, 1370, 1570]
for k, (z, z2) in enumerate(zip(Zs, Zs[1:])):
    for f in range(4):
        R3 = Matrix.Translation((TX, TY, 0))@Matrix.Rotation(f*math.pi/2, 4, 'Z')
        p = lambda u, w: R3@V3((u, -a, w))
        L.barreau(p(-a, z2), p(a, z2), 10, 18, 'fer_noir', UZ)
        L.barreau(p(-a, z), p(a, z2), 4, 12, 'fer_noir', UZ); L.barreau(p(a, z), p(-a, z2), 4, 12, 'fer_noir', UZ)
        g = p(0, (z+z2)/2); L.cyl(g+(R3.to_3x3()@V3((0, -5, 0))), g+(R3.to_3x3()@V3((0, 5, 0))), 11, 'fer_noir', 8)
        if k == 0: L.boulon(p(a*.95, z2), R3.to_3x3()@V3((0, -1, 0)), 3.4, 'laiton_mat')
for s in (-1, 1):                                                            # guides brillants et câble sans fin
    B(L, TX+s*50-2.5, TX+s*50+2.5, TY-3, TY+3, 24, 1590, 'acier_poli')
    L.cyl((TX+s*26, TY+14, 70), (TX+s*26, TY+14, 1560), 1.4, 'acier', 6)
for z in (50, 1578):
    B(L, TX-a, TX+a, TY+14-22, TY+14-14, z-5, z+5, 'fer_noir'); B(L, TX-a, TX+a, TY+14+14, TY+14+22, z-5, z+5, 'fer_noir')
for k in range(5): L.rev([(1.4, -9), (2.6, -6), (2.6, 6), (1.4, 9)], (TX-26, TY+14, 612+k*3.5*5), UZ, 'laiton_mat', 6, False)    # épissure
# couronnement : chevalement de fosse, la grande molette qui renvoie le câble de la roue de rappel
for y in (-104, 94): B(L, TX-118, TX+118, TY+y-12, TY+y+12, HT-4, HT+12, 'fer_noir')
ZM, RM = HT+68, 110.0
for s_ in (-1, 1):
    B(L, TX+s_*112-6, TX+s_*112+6, TY-104, TY+94, HT+4, HT+16, 'fer_noir')
for y in (-34, 34):
    for s_ in (-1, 1): L.barreau((TX+s_*104, TY+y, HT+8), (TX+s_*8, TY+y, ZM), 12, 8, 'fonte', UY)
    B(L, TX-14, TX+14, TY+y-7, TY+y+7, ZM-11, ZM+11, 'bronze')
L.cyl((TX, TY-46, ZM), (TX, TY+46, ZM), 6, 'acier_poli', 10)
L.fin()
def molette(nom, c, R, ep, ton, n=6):
    w = Lot(nom); w.rev([(R-15, -ep), (R, -ep), (R-6, 0), (R, ep), (R-15, ep), (R-15, -ep)], c, UY, 'fonte', 28, False)
    w.rev([(R-19, -ep*.6), (R-15, -ep*.6), (R-15, ep*.6), (R-19, ep*.6), (R-19, -ep*.6)], c, UY, 'laiton_mat', 28, False)
    for k in range(n):
        t = k*2*math.pi/n; w.barreau(c, c+V3(((R-14)*math.cos(t), 0, (R-14)*math.sin(t))), 9, 6, 'peinture_rouge', UY)
    w.rev([(20, -ep-4), (20, ep+4), (7, ep+9)], c, UY, 'fonte', 12, False)
    anime(w.fin(), Matrix(), tuple(c), UY, 'tourne', ton, nom=nom.lower())
molette('Molette_tour', V3((TX, TY, ZM)), RM, 8, .12)
# roue de rappel : devant la loge, à la vue du quai ; le câble file par-dessus le toit jusqu'à la molette
RC, RR = V3((-1192, -34, 592)), 138.0
molette('Roue_rappel', RC, RR, 9, .12*RM/RR)
L = Lot('Chevalet_rappel')
for s_ in (-1, 1):
    for y in (-16, 30):
        L.barreau((RC.x+s_*86, y, 416), (RC.x+s_*9, y if y > 0 else -18, RC.z), 12, 9, 'fonte', UY)
    L.barreau((RC.x+s_*48, -17, 505), (RC.x-s_*48, -17, 505), 6, 5, 'fer_noir', UY)
    B(L, RC.x+s_*86-14, RC.x+s_*86+14, -28, 42, 412, 424, 'fer_noir')
    B(L, RC.x+s_*86-5, RC.x+s_*86+5, -20, 34, 400, 414, 'fer_noir')
B(L, RC.x-16, RC.x+16, -24, 38, RC.z-12, RC.z+12, 'bronze'); L.cyl((RC.x, -50, RC.z), (RC.x, 40, RC.z), 7, 'acier_poli', 10)
L.cyl((RC.x, -10, RC.z+RR-6), (TX, TY, ZM+RM-6), 6.5, 'acier', 6)          # brin haut : loge -> tête de tour
L.cyl((RC.x, -34, RC.z-RR+6), (-1203, 270, 530), 6.5, 'acier', 6)          # brin bas : roue -> tambour du treuil
L.fin()
for z, s in ((1578, 1), (50, -1)):
    w = Lot('Poulie_cable'); w.rev([(20, -4), (27, -3), (24, 0), (27, 3), (20, 4), (20, -4)], (TX, TY+14, z), UY, 'fonte', 18, False); _=[w.barreau((TX-21*math.cos(t), TY+14, z-21*math.sin(t)), (TX+21*math.cos(t), TY+14, z+21*math.sin(t)), 4, 3, 'laiton_mat', UY) for t in (0, 1.05, 2.1)]; w.cyl((TX, TY-9, z), (TX, TY+37, z), 4, 'acier', 10)
    anime(w.fin(), Matrix(), (TX, TY+14, z), UY, 'tourne', .25, nom='poulie')
poids = pivot('contrepoids', (TX, TY, 1280))
with pris(poids):
    Q = Lot('Poids')
    for k in range(12): B(Q, TX-92, TX+92, TY-86, TY+9, 1100+k*21, 1100+k*21+18.5, 'peinture_rouge' if k in (0, 1, 10, 11) else 'fonte')
    for s in (-1, 1): Q.cyl((TX+s*60, TY-40, 1086), (TX+s*60, TY-40, 1378), 5, 'acier', 6); B(Q, TX+s*50-9, TX+s*50+9, TY-9, TY+9, 1096, 1360, 'fonte')
    B(Q, TX-78, TX+78, TY-72, TY+4, 1352, 1376, 'fer_noir'); B(Q, TX-32, TX-20, TY+4, TY+20, 1340, 1382, 'laiton'); Q.fin()
    texte('600 KG', base3((TX, TY-85.85, 1229), UX, -UY), 42, 'email_blanc')

# =============================================== 8. PONT ROULANT ET CHAIRE
L = Lot('Rails_pont')
for x in (-700, 700):
    B(L, x-9, x+9, 140, YT, 628, 634, 'fer_noir'); B(L, x-2.5, x+2.5, 140, YT, 605, 628, 'fer_noir'); B(L, x-9, x+9, 140, YT, 599, 605, 'fer_noir'); B(L, x-3, x+3, 140, YT, 634, 640, 'acier_poli')
    for y in (190, 560, 940): L.cyl((x, y, 634), (x, y, 720 if x < -330 else 746), 2.6, 'fer_noir', 8); B(L, x-10, x+10, y-10, y+10, 634, 640, 'fonte'); B(L, x-12, x+12, y-12, y+12, 712 if x < -330 else 740, 724 if x < -330 else 750, 'fonte')
    B(L, x-4, x+4, YT-20, YT, 560, 605, 'fonte'); B(L, x-14, x+14, 132, 140, 605, 660, 'fonte')                 # butoirs
B(L, -1110, -690, 182, 198, 718, 732, 'fer_noir'); B(L, 690, XD, 182, 198, 740, 754, 'fer_noir'); B(L, -1110, -690, 932, 948, 718, 732, 'fer_noir'); B(L, -1110, -690, 552, 568, 718, 732, 'fer_noir'); B(L, 690, XD, 932, 948, 740, 754, 'fer_noir'); B(L, 690, XD, 552, 568, 740, 754, 'fer_noir')
L.fin()
Y0, CX0 = 600.0, -600.0
pont = pivot('pont', (0, Y0, 660))
with pris(pont):
    for s in (-1, 1):
        poutre_treillis((-712, Y0+s*34, 646), (712, Y0+s*34, 646), 40, 10, 'fer_noir', 0, 120)
        for x in (-700, 700):
            w = tour('Galet', [(2, -4), (13, -4), (13, -2), (10, -1.5), (10, 4), (2, 4)], repere((x, Y0+s*34, 650), (1 if x > 0 else -1, 0, 0)), 'fonte', 14)
    Q = Lot('Sommiers')
    for x in (-700, 700): B(Q, x-13, x+13, Y0-52, Y0+52, 652, 668, 'peinture_rouge'); [B(Q, x-4, x+4, Y0+s*34-6, Y0+s*34+6, 640, 654, 'fonte') for s in (-1, 1)]
    B(Q, -712, 712, Y0-30, Y0-27, 646, 650, 'acier_poli')
    Q.fin()
chariot = pivot('chariot', (CX0, Y0, 640), pont)
with pris(chariot):
    Q = Lot('Chaire')
    B(Q, CX0-30, CX0+30, Y0-40, Y0+40, 632, 646, 'peinture_rouge')
    for s in (-1, 1): [Q.cyl((CX0+t*22, Y0+s*34-4, 692), (CX0+t*22, Y0+s*34+4, 692), 9, 'fonte', 12) for t in (-1, 1)]; B(Q, CX0-28, CX0+28, Y0+s*34-7, Y0+s*34-5, 640, 700, 'fer_noir')
    for sx in (-1, 1):
        for sy in (-1, 1): Q.cyl((CX0+sx*22, Y0+sy*26, 634), (CX0+sx*42, Y0+sy*42, 252+DZ), 4.5, 'fer_noir', 6)
    for z in (450, 582): [Q.cyl(p, q, 1.6, 'fer_noir', 5) for p, q in (((CX0-36, Y0-37, z), (CX0+36, Y0-37, z)), ((CX0-36, Y0+37, z), (CX0+36, Y0+37, z)))]
    B(Q, CX0-45, CX0+45, Y0-45, Y0+45, 140+DZ, 148+DZ, 'plaque_sol'); B(Q, CX0-45, CX0+45, Y0+39, Y0+45.5, 139+DZ, 148.6+DZ, 'acier_poli')
    for x0_, x1_, y0_, y1_ in ((-45, 45, -46, -43), (-46, -43, -45, 45), (43, 46, -45, 45)): B(Q, CX0+x0_, CX0+x1_, Y0+y0_, Y0+y1_, 150+DZ, 214+DZ, 'peinture_rouge')
    for sx in (-1, 1):
        for sy in (-1, 1): Q.cyl((CX0+sx*43, Y0+sy*43, 140+DZ), (CX0+sx*43, Y0+sy*43, 252+DZ), 2.4, 'fer_noir', 6)
    for p, q in (((-43, -43), (43, -43)), ((-43, -43), (-43, 43)), ((43, -43), (43, 43))): Q.cyl((CX0+p[0], Y0+p[1], 252+DZ), (CX0+q[0], Y0+q[1], 252+DZ), 2.6, 'laiton', 8)
    Q.cyl((CX0-43, Y0+43, 240+DZ), (CX0+43, Y0+43, 240+DZ), 2.2, 'peinture_noire', 8)         # la poignée noircie
    B(Q, CX0-34, CX0+34, Y0-12, Y0+2, 130+DZ, 140+DZ, 'fer_noir'); Q.cyl((CX0+30, Y0-30, 148+DZ), (CX0+30, Y0-30, 196+DZ), 4, 'fonte', 8); B(Q, CX0+14, CX0+44, Y0-42, Y0-24, 196+DZ, 204+DZ, 'laiton_mat')   # pupitre
    # auvent de tôle, cul de nacelle et loupe à manomètres tendue vers les poitrines
    Q.rev([(68, 0), (68, 7), (46, 28), (8, 38), (.5, 39)], (CX0, Y0, 318+DZ), UZ, 'cuivre', 10, False); Q.rev([(68, 0), (.5, 0)], (CX0, Y0, 318+DZ), UZ, 'fer_noir', 10, False)
    for sx in (-1, 1): Q.cyl((CX0+sx*43, Y0+43, 250+DZ), (CX0+sx*43, Y0+43, 319+DZ), 3, 'fer_noir', 6)
    Q.rev([(46, 140+DZ), (30, 132+DZ), (8, 127+DZ), (.5, 126+DZ)], (CX0, Y0, 0), UZ, 'tole', 10, False)
    Q.tube([(CX0+40, Y0-44, 214+DZ), (CX0+66, Y0-70, 236+DZ), (CX0+52, Y0-96, 196+DZ)], 4, 'laiton', 6)
    Q.rev([(20, -5), (27, -3), (27, 3), (20, 5), (20, -5)], (CX0+52, Y0-96, 170+DZ), V3((0, -.8, -.6)), 'laiton', 14, False); Q.rev([(20, 0), (.5, 2)], (CX0+52, Y0-96, 170+DZ), V3((0, -.8, -.6)), 'verre_ambre', 14, False)
    # siège et graisseur
    B(Q, CX0-30, CX0, Y0-40, Y0-14, 186+DZ, 192+DZ, 'fonte'); Q.cyl((CX0-15, Y0-27, 148+DZ), (CX0-15, Y0-27, 186+DZ), 3, 'fer_noir', 6)
    Q.rev([(6, 0), (6, 16), (2, 20), (1, 34)], (CX0+32, Y0+20, 148+DZ), UZ, 'cuivre', 8)
    Q.tube([(CX0+43, Y0-40, 252+DZ), (CX0+56, Y0-30, 290+DZ), (CX0+30, Y0-20, 318+DZ), (CX0, Y0-4, 300+DZ)], 1.6, 'fer_noir', 5); Q.rev([(3, 6), (6, 0), (14, -9), (12, -10), (4, -4)], (CX0, Y0-4, 298+DZ), UZ, 'email_blanc', 10, False); Q.rev([(6, 0), (3, -4), (1, -12)], (CX0, Y0-4, 298+DZ), UZ, 'lampe', 6, False)
    Q.fin()
    Q = Lot('Habillage_chaire')
    for s in (-1, 1): [B(Q, CX0+t*42-2, CX0+t*42+2, Y0-47.5, Y0-45.5, 150+DZ, 214+DZ, 'fer_noir') for t in (-1, 0, 1)]; B(Q, CX0-45, CX0+45, Y0+s*44.5-1.5, Y0+s*44.5+1.5, 210+DZ, 216+DZ, 'laiton_mat')
    [Q.boulon((CX0+x_, Y0-47, z_), -UY, 2.2, 'laiton') for x_ in (-42, 0, 42) for z_ in (156+DZ, 206+DZ)]; Q.fin()
    Q = Lot('Jauge_chaire'); Q.rev([(2, 0), (8, 3), (8, 6), (2, 7)], (CX0+29, Y0-33, 200+DZ), UZ, 'laiton', 10); Q.fin()
    lampe((CX0, Y0+6, 280+DZ), 45, (1., .66, .3), 5.5, groupe='atelier', parent=chariot)
    ancre('poste', (CX0, Y0, 148+DZ), (0, 1, 0), parent=chariot, metier='contremaitre')

# =============================================== 9. CYCLE : la chaire lit les rangs, le poids descend, six volets tombent
def lin(t, pts):
    return float(np.interp(t, [p[0] for p in pts], [p[1] for p in pts]))
def pose(t):
    placer(chariot, dx=lin(t, ((0, 0), (.02, 0), (.10, 240), (.13, 240), (.21, 480), (.24, 480), (.32, 720), (.35, 720), (.43, 960), (.46, 960), (.52, 1200), (.56, 1200), (.62, 960), (.64, 960), (.72, 660), (.74, 660), (.82, 360), (.84, 360), (.93, 0), (1, 0))))
    placer(pont, dy=lin(t, ((0, 0), (.52, 0), (.56, 190), (.93, 190), (.99, 0), (1, 0))))
    tourner(piv_s, x=lin(t, ((0, 0), (.6, 0), (.606, -30), (.66, 0), (.9, 0), (.906, -30), (.96, 0), (1, 0))))
    placer(poids, dz=lin(t, ((0, 0), (.86, -1040), (.88, -1040), (1, 0))))
    for x, z, txt, k, piv in VOLETS:
        a = .08+k*.13; tourner(piv, x=lin(t, ((0, 0), (a, 0), (a+.006, 98), (a+.009, 88), (a+.012, 92), (.93, 92), (.97, 0), (1, 0))))
cycle('repos', 72.0, pose)

# =============================================== 10. LOGE DU TREUIL (gauche) et GUICHET (droite)
def annexe(x0, x1, y0, y1, h, baies_av, cote):
    cx, l = (x0+x1)/2, x1-x0; xo = x0 if cote < 0 else x1
    q = pan((cx, y0, 0)); mur(q, l, h+100, baies_av, 'brique', 36, z=-30, chants='gd', detail=0); soubassement(q, l, 80, 7, 'pierre', baies_av)
    qo = pan((xo, (y0+y1)/2, 0), (cote, 0, 0))
    Bo = [baie(u, 110 if h < 450 else 130, 96, 170, 'arc') for u in (-460, -150, 190, 480)]
    mur(qo, y1-y0, h+100, Bo, 'brique', 36, z=-30, chants='gd', detail=0, pas=230.); soubassement(qo, y1-y0, 90, 9, 'pierre', Bo, detail=0)
    for k, b_ in enumerate(Bo): fenetre(qo, b_, (3, 2), graine=int(cx)+k*7, allumee=.35, detail=0) if k != 2 else fenetre_muree(qo, b_, graine=k)
    for u in (-620, -305, 20, 335, 630): pilastre(qo, u, 0, h-4, 38, 14, 'brique', 'pierre', table=False, base=False)
    bandeau(qo, y1-y0, h-30, 'pierre', 'larmier', (), 'gd'); bandeau(q, l, h-30, 'pierre', 'dents', (), 'gd')
    mur(pan((cx, y1, 0), (0, 1, 0)), l, h+100, [], 'brique', 26, z=-30, chants='gd', col=False, detail=0, pas=240.)
    if cote < 0: descente(qo, -560, 0, h, graine=4)
    else: descente(qo, 560, 0, h, graine=8)
    return q, qo
# loge gauche
bp = baie_porte(36, 'P3'); bf = baie(-52, 280, 66, 90, 'droit')
q, qo = annexe(-1300, XG-4, 2, 1322, 420, [bp], -1)
porte(q, bp, 'fermee', 'peinture_verte', matricule='7', graine=3, detail=0)
affiche(qo, -310, 150, 'prop_crieur', 36, graine=1); affiche(qo, 40, 190, 'graf_ferreol', 80, graine=3)
terrasse(-1300, XG-4, 2, 1322, 412, 26, sauf='ar')
echelle(qo, 585, 0, 440, crinoline=False)
banc_veine(qo, 20, 170, graine=2); applique(qo, -305, 270, 'gaz', 60, 7)
tuyau('Conduite_ouest', coudes([(-1298, 1200, 348), (-1314, 1200, 348), (-1314, 560, 348), (-1314, 560, 300), (-1314, 330, 300), (-1314, 330, 4), (-1298, 330, 4)], 14), 7, 'laine_laitier', lisse=False, n=6)
[collier((-1314, y_, 348), (0, 1, 0), 8.5, 'fer_noir') for y_ in (1120, 860, 620)]
L = Lot('Ferrures_ouest'); [B(L, -1316, -1298, y_-3, y_+3, 345, 351, 'fer_noir') for y_ in (1120, 860, 620)]; B(L, -1316, -1298, 327, 333, 150, 156, 'fer_noir'); L.fin()
rapiecage(qo, -370, 150, 70, 100, 'tole_rouillee', 5); rapiecage(qo, 250, 270, 84, 60, 'brique', 8)
# guichet droit, plus haut, avec oriel sur la façade et appentis
bp2 = baie_porte(-30, 'P2'); g1 = baie(-36, 320, 104, 150, 'arc')
q2, qo2 = annexe(XD+18, 1300, 2, 1322, 540, [bp2, g1], 1)
porte(q2, bp2, 'fermee', 'peinture_bleue', matricule='12', graine=9, detail=0)
fenetre(q2, g1, (4, 5), graine=33, allumee=1.0)
marquise(q2, -30, 300, 150, 60, graine=2)
pan_zinc(pan((1214, 2, 0)), 200, 180, 30, 540, faite=True, graine=4); pan_zinc(pan((1214, 1322, 0), (0, 1, 0)), 200, 180, 30, 540, graine=5)
L = Lot('Toit_guichet'); B(L, XD+18, 1300, 180, 1142, 640, 646, 'zinc'); B(L, XD+18, 1300, 2, 1322, 532, 544, 'bitume')
for y in (180, 1142): L.add('brique', [(XD+18, y, 540), (1300, y, 540), (1300, y, 642), (XD+18, y, 642)], [(0, 1, 2, 3), (3, 2, 1, 0)])
for s_, x in ((-1, XD+18), (1, 1300)): L.add('brique', [(x, 180, 540), (x, 1142, 540), (x, 1142, 642), (x, 180, 642)], [(0, 1, 2, 3) if s_ > 0 else (3, 2, 1, 0)])
L.fin()
bouquet_cheminees((1205, 900, 642), (380, 520, 300), r=17, graine=6, fumee=1, detail=0)
ventilateur((1205, 420, 642), 34, 76, (0, -1, 0), 1.1)
boite_livrets(q2, 58, 122, graine=4)
affiche(q2, 63, 176, 'coup_poste_plein', 40, graine=4)

# =============================================== 11. TREUIL À VAPEUR sur la loge, son Capillaire et sa colonne creuse
ZT = 438.0
L = Lot('Treuil_bati')
for y in (160, 420): B(L, -1290, -1118, y-9, y+9, 412, ZT, 'fer_noir')
for x in (-1270, -1136): B(L, x-7, x+7, 130, 440, ZT, ZT+12, 'fer_noir'); B(L, x-9, x+9, 250, 290, ZT+12, 500, 'fonte'); L.cyl((x-12, 270, 500), (x+12, 270, 500), 13, 'bronze', 12); L.cyl((x, 270, 512), (x, 270, 522), 2.4, 'laiton', 7)
B(L, -1262, -1194, 372, 452, ZT+12, ZT+22, 'fonte')                                   # siège du cylindre
for x in (-1244, -1212): B(L, x-5, x+5, 340, 350, ZT+12, 512, 'fonte')
L.col(-1290, -1118, 130, 455, 412, 560); L.fin()
drum = tour('Tambour_treuil', [(6, -66), (40, -66), (40, -58), (26, -56), (26, 40), (40, 42), (40, 50), (6, 50)], repere((-1203, 270, 500), (1, 0, 0)), 'fonte', 20)
pd = rotor(drum, .25)
cab = [tour('Cable_tambour', [(26, -50+i*11), (30.5, -45+i*11), (26, -40+i*11)], repere((-1203, 270, 500), (1, 0, 0)), 'acier', 16) for i in range(8)]; attacher(cab, pd)
barre('Arbre_treuil', (-1284, 270, 500), (-1122, 270, 500), 6, 'acier_poli')
# réducteur : pignon du volant moteur et grande roue du tambour, côté rue
m = 2.0
MX = base3((-1284, 270, 500), (0, 1, 0), (1, 0, 0))
g1_ = roue('Grande_roue_treuil', m, 24, 8, MX, 'laiton', .25, bras=6)
MX2, ph = engrener(MX, m, 24, 12, 18.0)
g2_ = roue('Pignon_treuil', m, 12, 8, MX2, 'acier', -.25*24/12, bras=0)
p2 = MX2.translation
barre('Arbre_volant', (-1290, p2.y, p2.z), (-1150, p2.y, p2.z), 4.4, 'acier', n=8)
V = Lot('Volant_treuil'); V.rev([(54, -5), (62, -4), (62, 4), (54, 5), (54, -5)], (-1166, p2.y, p2.z), UX, 'fonte', 22, False); [V.barreau((-1166, p2.y-56*math.cos(t), p2.z-56*math.sin(t)), (-1166, p2.y+56*math.cos(t), p2.z+56*math.sin(t)), 7, 4, 'peinture_rouge', UX) for t in (0, 1.05, 2.1)]; V.rev([(10, -7), (10, 7)], (-1166, p2.y, p2.z), UX, 'fonte', 10); V.cyl((-1152, p2.y+24, p2.z), (-1162, p2.y+24, p2.z), 4.2, 'bronze', 8)
anime(V.fin(), Matrix(), (-1166, p2.y, p2.z), UX, 'tourne', -.25*24/12, nom='volant_treuil')
L = Lot('Cylindre_treuil')
c0, c1 = V3((-1228, 398, 500)), V3((-1228, 446, 500))
L.cyl(c0, c1, 26, 'cuivre', 14); [L.rev([(30, -3), (30, 3)], p, UY, 'fonte', 14) for p in (c0, c1)]; B(L, -1248, -1208, 396, 448, ZT+20, 486, 'fonte'); L.cyl(c0, c0-V3((0, 40, 0)), 4, 'acier_poli', 8)
L.tube(coudes([(-1228, 420, 522), (-1228, 420, 556), (-1150, 420, 556), (-1150, 448, 556)], 8), 7, 'laine_laitier', 8)
L.fin()
bielle((-1228, 358, 500), (-1154, p2.y+24, p2.z), UX, 6, 8, 6, 'acier')
# le Capillaire : il monte sur la façade de la loge (vanne, manomètre, purge), passe l'acrotère, nourrit le cylindre
tuyau('Capillaire', coudes([(-1282, -8, 2), (-1282, -8, 452), (-1282, 500, 452), (-1228, 500, 452), (-1228, 448, 500)], 14), 8, 'laine_laitier', lisse=False, n=7)
for z in (60, 190, 330, 405): collier((-1282, -8, z), (0, 0, 1), 9.5, 'fer_noir')
L = Lot('Ferrures_capillaire')
for z in (60, 190, 330, 405): B(L, -1286, -1278, -8, 4, z-3, z+3, 'fer_noir')
L.fin()
volant((-1282, -22, 118), (0, -1, 0), 12, 'peinture_rouge', tige=12)
L = Lot('Corps_robinet'); L.rev([(9, -16), (12, -10), (12, 10), (9, 16)], (-1282, -8, 118), UZ, 'laiton', 10); L.fin()
L = Lot('Mano_capillaire'); L.cyl((-1282, -8, 165), (-1252, -8, 165), 2, 'cuivre', 6); L.fin()
cadran(base3((-1250, -9, 165), UX, -UY), 11, 10, 8, 4, 8, animer=(.04, 1.4))
plaque_id((-1246, -2, 137), (0, -1, 0), [('CAPILLAIRE 4 BAR', 4.4)], 46, 11)
purge(pan((-1262, 2, 0)), 0, 58, 30, graine=2, debit=.3)
vapeur((-1284, -20, 135), (-.2, -1, .1), .25, .05, .9, 'vapeur', .2)
# colonne creuse : l'échappement longe la tour
tuyau('Echap_treuil', coudes([(-1228, 398, 528), (-1228, 398, 586), (-1284, 398, 586), (-1284, 1318, 586), (-1284, 1318, 640)], 14), 7, 'tole', lisse=False, n=7)
L = Lot('Colonne_creuse')
for z0, z1, r, m_ in ((640, 672, 13, 'fonte'), (672, 1020, 17, 'tole'), (1020, 1052, 22, 'tole_rouillee'), (1052, 1360, 17, 'tole'), (1360, 1640, 15, 'tole_rouillee')):
    L.cyl((-1284, 1318, z0), (-1284, 1318, z1), r, m_, 12); L.rev([(r, -4), (r+4, -4), (r+4, 4), (r, 4)], (-1284, 1318, z1-4), UZ, 'fonte', 12, False)
L.rev([(30, 1662), (28, 1666), (4, 1688), (1, 1690)], (-1284, 1318, 0), UZ, 'zinc', 12); [L.barreau((-1284+s*12, 1318, 1636), (-1284+s*24, 1318, 1665), 3, 2, 'fer_noir') for s in (-1, 1)]
for z in (700, 960, 1220, 1480): B(L, -1286, -1280, 1318, 1350, z-4, z+4, 'fer_noir')
L.fin()
vapeur((-1284, 1318, 1692), (0, 0, 1), 1.4, .35, 2.0, 'vapeur', .12)

# =============================================== 12. TROIS BRASEROS et leurs hottes
def brasero_hotte(x, y, haut, mitre, k):
    L = Lot('Brasero', MZ); base = .9
    for t in (0, 2.09, 4.19):
        L.barreau((x+56*math.cos(t), y+56*math.sin(t), base), (x+36*math.cos(t), y+36*math.sin(t), 58), 9, 9, 'fonte')
    L.rev([(36, 52), (50, 62), (57, 104), (62, 110), (54, 110), (45, 70), (.5, 70)], (x, y, 0), UZ, 'tole_rouillee', 10, False)
    L.rev([(55.5, 82), (58.5, 83), (59.5, 91), (56.5, 92)], (x, y, 0), UZ, 'fer_noir', 10, False)
    for t in np.linspace(0, 2*math.pi, 9, endpoint=False):
        c_, s_ = math.cos(t), math.sin(t); L.barreau((x+53*c_, y+53*s_, 68), (x+56.5*c_, y+56.5*s_, 100), 7, 3, ('braise', .9), (-s_, c_, 0))
    L.rev([(52, 98), (32, 116), (1, 126)], (x, y, 0), UZ, ('braise', 1.), 10, False)
    for i in range(5):
        r_ = float(G.uniform(9, 14)); t = i*1.26; L.rev([(r_, -r_*.4), (r_*.7, r_*.5), (.5, r_*.7)], (x+30*math.cos(t), y+30*math.sin(t), 112+float(G.uniform(-2, 5))), UZ, 'charbon' if i % 3 else ('braise', .7), 6, False)
    # hotte, couronne laiton, tuyau qui perce le toit
    L.rev([(86, 204), (84, 222), (34, 284), (20, 320), (13, 328)], (x, y, 0), UZ, 'cuivre', 10, False); L.rev([(82, 206), (78, 220), (30, 281), (10, 320)], (x, y, 0), UZ, 'trou', 8, False); L.rev([(84, 221), (87, 224), (84, 229), (80, 227)], (x, y, 0), UZ, 'fer_noir', 8, False); L.rev([(85, 201), (92, 204), (92, 214), (85, 217)], (x, y, 0), UZ, 'laiton', 12, False)
    L.cyl((x, y, 322), (x, y, haut), 12.5, 'tole', 10)
    for z in np.arange(380, haut-60, 130): L.rev([(12, -3), (15.5, -3), (15.5, 3), (12, 3)], (x, y, z), UZ, 'fonte', 10, False)
    for s in (-1, 1): L.cyl((x+s*44, y, 244), (x+s*96, y, 330), 1.2, 'fer_noir', 5)
    B(L, x-98, x+98, y-3, y+3, 328, 336, 'fer_noir')
    if mitre == 'girouette': L.rev([(13, haut-4), (22, haut+2), (19, haut+26), (7, haut+40), (1, haut+42)], (x, y, 0), UZ, 'zinc', 10, False); B(L, x, x+40, y-1, y+1, haut+40, haut+60, 'tole_rouillee'); L.cyl((x, y, haut+40), (x, y, haut+66), 1.5, 'fer_noir', 5)
    else: L.rev([(18, haut+12), (14, haut+16), (2, haut+30)], (x, y, 0), UZ, 'fonte', 10); [L.barreau((x+12*math.cos(t), y+12*math.sin(t), haut-4), (x+16*math.cos(t), y+16*math.sin(t), haut+14), 2, 2, 'fer_noir') for t in (0, 2.1, 4.2)]
    L.col(x-52, x+52, y-52, y+52, 0, 108); L.fin()
    lampe((x, y-4, 140+DZ), 240, (1., .42, .12), 8.5, ombre=(k == 1), groupe='forge')
    vapeur((x, y, haut+40+DZ), (0, 0, 1), .8, .25, 1.0, 'fumee', 0); vapeur((x, y, 122+DZ), (0, 0, 1), .4, .2, .5, 'braises', .4)
brasero_hotte(-870, 165, 1210, 'girouette', 0); brasero_hotte(190, 168, 1090, 'mitre', 1); brasero_hotte(880, 165, 1180, 'girouette', 2)

# =============================================== 13. FAÇADE ARRIÈRE (rue des Cornues) : galerie des volets en appentis, encorbellement
YA2 = 1540.0
ar = pan((115, YA2, 0), (0, 1, 0))                      # X local vers -X du monde
bs = [baie_porte(-960, 'P3')]+[baie(u, 130, w, h_, g) for u, w, h_, g in ((-700, 100, 180, 'arc'), (-520, 100, 180, 'arc'), (-240, 190, 250, 'cintre'), (60, 100, 180, 'arc'), (610, 190, 250, 'cintre'), (900, 80, 150, 'arc'), (1070, 80, 150, 'arc'))]
mur(ar, 2370, 520, bs, 'brique', 30, z=-30, chants='gd') if False else mur(ar, 2370, 420, bs, 'brique', 36, z=0, chants='gd', detail=0, pas=230.)
porte(ar, bs[0], 'fermee', 'peinture_noire', matricule='3', graine=6, detail=1)
for k, b_ in enumerate(bs[1:]): fenetre(ar, b_, (2 if b_['l'] < 150 else 3, 2), graine=90+k, allumee=.5, detail=0)
soubassement(ar, 2370, 80, 8, 'pierre', bs, detail=0); bandeau(ar, 2370, 372, 'pierre', 'larmier', (), 'gd')
for u in (-1150, -840, -400, -90, 200, 420, 790, 1160): pilastre(ar, u, 0, 404, 40, 16, 'brique', 'pierre', table=False, chapiteau=False)
for u in (-1185, 1185): mur(pan((115-u, 1452, 0), (-1 if u > 0 else 1, 0, 0)), 176, 420, [], 'brique', 26, col=False)
pan_zinc(pan((115, YA2+16, 0), (0, 1, 0)), 2390, 178, 24, 420, faite=False, graine=12, col=False)
echappement(ar, -310, 0, 1010, r=15, sail=24, soupape=True, rythme=.1, detail=0)
descente(ar, 980, 0, 420, graine=3); gouttiere(ar, 2370, 410, 20, 'zinc', graine=2)
tuyau('Vapeur_cour', coudes([(115-100, YA2-2, 318), (115-100, YA2+12, 318), (115-520, YA2+12, 318), (115-520, YA2+12, 372), (115-620, YA2+12, 372), (115-620, YA2+12, 318), (115-940, YA2+12, 318), (115-940, YA2-2, 318)], 12), 8, 'laine_laitier', lisse=False, n=7); [collier((115-u, YA2+12, 318), (1, 0, 0), 9.5, 'fer_noir') for u in (180, 420, 760)]
L = Lot('Ferrure_cour'); [B(L, 115-u-3, 115-u+3, YA2-2, YA2+14, 314, 322, 'fer_noir') for u in (180, 420, 760)]; L.fin()
volant((115-300, YA2+24, 318), (0, 1, 0), 11, 'peinture_rouge', tige=10)
affiche(ar, -1120, 170, 'rec_on_demande', 80, graine=7); compteur(ar, -860, 150, .55, graine=5, detail=0)
applique(ar, -1040, 300, 'gaz', 70, 8)
encorbellement(pan((0, YT+34, 0), (0, 1, 0)), -250, 515, l=460, h=230, sail=150, baies='FOF', graine=4, allumee=.6, detail=0)
boite_col((115, 1445, 210), (2370, 190, 420))

# =============================================== 14. TOIT : citerne, horloge de fermeture, sheds du guichet, ventilation
L = Lot('Ballon_detente'); L.rev([(40, 0), (66, 14), (66, 150), (40, 172), (.5, 182)], (960, 1170, 776), UZ, 'tole', 10, False); [L.rev([(64, -4), (70, -4), (70, 4), (64, 4)], (960, 1170, 776+z), UZ, 'fer_noir', 10, False) for z in (34, 132)]; L.fin()
L = Lot('Alim_citerne'); L.tube(coudes([(960, 1170, 778), (960, 1170, 740), (1060, 1170, 740), (1060, 1340, 740)], 14), 5, 'cuivre', 8); L.fin()
cheminee((430, 1170, 778), 300, 19, 'tole', 1); vapeur((430, 1170, 1090), (0, 0, 1), .9, .3, 1.2, 'fumee')

# grande cheminée de brique des braseros et cuve à condensats sur le guichet : la droite répond à la tour
L = Lot('Grande_cheminee')
CHX, CHY = 1190.0, 1205.0
B(L, CHX-64, CHX+64, CHY-64, CHY+64, 540, 700, 'brique'); B(L, CHX-72, CHX+72, CHY-72, CHY+72, 700, 722, 'pierre')
L.rev([(56, 722), (42, 1470), (50, 1486), (50, 1500), (62, 1516), (62, 1546), (46, 1556), (34, 1556), (34, 1500)], (CHX, CHY, 0), UZ, 'brique', 12, False)
L.rev([(36, 1500), (.5, 1500)], (CHX, CHY, 0), UZ, 'trou', 12, False)
for z in (860, 1040, 1220, 1400): rz = 56-14*(z-722)/748; L.rev([(rz-1, -7), (rz+4, -7), (rz+4, 7), (rz-1, 7)], (CHX, CHY, z), UZ, 'fer_noir', 12, False)
L.fin()
vapeur((CHX, CHY, 1565), (0, 0, 1), 1.8, .5, 1.3, 'fumee')
citerne((1214, 640, 646), 74, 130, 150, 'cuivre', graine=11)
L = Lot('Condensat'); L.tube(coudes([(1214, 640, 800), (1214, 700, 800), (1214, 700, 648)], 14), 6, 'cuivre', 8); L.tube(coudes([(1214, 640, 940), (1214, 640, 990), (1214, 1150, 990), (1214, 1150, 960)], 16), 6, 'tole', 8); L.fin()
# flanc est : arbre de transmission sur consoles, poulies inégales et courroie vers la pompe à condensats
XT = 1326.0
L = Lot('Consoles_arbre_est')
for y in (110, 420, 760, 1090, 1240):
    B(L, 1297, XT+6, y-6, y+6, 396, 410, 'fonte'); L.barreau((1299, y, 340), (XT, y, 398), 7, 7, 'fonte'); B(L, XT-9, XT+9, y-9, y+9, 410, 428, 'bronze')
B(L, 1297, XT+12, 540, 640, 0, 46, 'pierre'); B(L, 1300, XT+8, 560, 620, 46, 92, 'fonte'); L.col(1297, XT+14, 540, 640, 0, 130)
L.fin()
barre('Arbre_est', (XT, 90, 419), (XT, 1260, 419), 5, 'acier_poli', n=8)
for y, z, rr, nom in ((260, 419, 52, 'Poulie_a'), (590, 419, 36, 'Poulie_b'), (930, 419, 46, 'Poulie_c'), (590, 112, 24, 'Poulie_pompe')):
    w = Lot(nom); w.rev([(rr-7, -9), (rr, -9), (rr+2, 0), (rr, 9), (rr-7, 9), (rr-7, -9)], (XT, y, z), UX, 'fonte', 18, False)
    for t in (0, 1.05, 2.1): w.barreau((XT, y-(rr-6)*math.cos(t), z-(rr-6)*math.sin(t)), (XT, y+(rr-6)*math.cos(t), z+(rr-6)*math.sin(t)), 6, 5, 'peinture_rouge', UX)
    w.rev([(9, -13), (9, 13)], (XT, y, z), UX, 'laiton', 10)
    anime(w.fin(), Matrix(), (XT, y, z), UX, 'tourne', .5*36/rr, nom=nom.lower())
L = Lot('Courroie_est')
for s_ in (-1, 1): L.barreau((XT, 590+s_*36, 419), (XT, 590+s_*24, 112), 14, 3, 'mailles', UX)
L.fin()

# =============================================== 15. CE QU'ON TOUCHE : ossature basse, compteurs, lanternes, réparations
for x, y in ((-1060, 2), (1060, 2)): pass
for x in (-960, -420):
    L = Lot('Chaine_de_file', MZ)
    for y in (60, 190):
        L.rev([(9, 0), (9, 3), (3.4, 6), (3, 96), (5, 100), (.5, 106)], (x, y, .9), UZ, 'fonte', 8, False)
    for y0_, y1_ in ((60, 190),):
        P = [V3((x, y0_+(y1_-y0_)*t, 93-22*math.sin(math.pi*t))) for t in np.linspace(0, 1, 7)]; L.tube(P, 1.3, 'acier_poli', 5)
    L.col(x-6, x+6, 56, 194, 0, 100); L.fin()
for x in (330, 770):
    L = Lot('Garde_file'); L.fin()
    garde_corps([(x, 222, DZ-18), (x, 462, 0)], 96, 130, 'fonte', 'tube', 'laiton', col=True)
L = Lot('Borne_rang', MZ)                                                     # borne à manomètre au bord du premier gradin
B(L, -398, -362, 158, 186, -1, 6, 'fonte'); L.cyl((-380, 172, 6), (-380, 172, 110), 7, 'fonte', 10); B(L, -396, -364, 160, 184, 110, 146, 'tole'); L.cyl((-380, 167, 96), (-380, 150, 96), 2.6, 'laiton', 8); L.tube([(-380, 150, 96), (-374, 144, 84), (-362, 150, 40), (-372, 166, 22)], 2, 'mailles', 5); L.col(-398, -362, 158, 186, 0, 146); L.fin()
cadran(base3((-380, 160.6, 128+DZ), UX, -UY), 13, 10, 8, 6.4, 10, animer=(.02, .9))
L = Lot('Banc_bidons')                                                        # bidons d'huile et pelle au pied de l'annexe
for x, y, r, h in ((1148, -30, 17, 58), (1186, -22, 14, 44), (1262, -34, 19, 66)):
    L.rev([(r, 0), (r+1.5, 3), (r, 8), (r, h-8), (r+1.5, h-4), (r-2, h), (6, h+2), (5, h+8), (.5, h+9)], (x, y, 0), UZ, 'tole_rouillee' if x < 1200 else 'peinture_verte', 12, False); L.col(x-r, x+r, y-r, y+r, 0, h)
L.cyl((1222, -8, 2), (1236, 0, 138), 2.2, 'fer_noir', 6); B(L, 1208, 1236, -16, -8, 0, 30, 'acier'); L.fin()
compteur(pan((-1205, 2, 0)), -46, 148, .42, graine=11, detail=0)
rapiecage(pan((1114, 2, 0)), 0, 140, 40, 90, 'tole_rouillee', 2); rapiecage(pan((-330+44, -12, 0)), 0, 40, 50, 36, 'brique', 6)
# suie et cendre : au droit des braseros, au pied des murs
depot(XG+40, XG+120, 70, 190, DZ+.9, 7, 'cendre', 3, n=(8, 4)); depot(-800, -360, YT-70, YT-4, PF, 6, 'cendre', 5, n=(8, 4)); depot(600, 1060, YT-80, YT-4, PF, 7, 'cendre', 8, n=(8, 4))
depot(-1300, -1118, 700, 1300, 412, 6, 'cendre', 9, n=(4, 10))
for x in (-840, 215, 900):                                                    # traces de cendre portées par les pas
    depot(x-60, x+60, 140, 196, DZ+.9, 2.0, 'cendre', int(x) % 50, n=(5, 3))

# =============================================== 15 bis. DEDANS : murs doublés, sous-faces des toits, bancs, lampes
L = Lot('Doublage')
XI = XG+36                                               # à gauche, contre-mur : il cache le revers des baies de la halle
boite_col((XG+18, YT/2, 200), (36, YT, 400))
for x, s_, top in ((XI+.6, 1, 724), (XD-.6, -1, 780)):
    Y = np.linspace(0, YT, 8); Z = [-10, DZ+76, DZ+90, 372, 520, top]
    for a_, b_ in zip(Y, Y[1:]):
        for k, (c, d) in enumerate(zip(Z, Z[1:])):
            q = [(x, a_, c), (x, b_, c), (x, b_, d), (x, a_, d)]; L.add('brique_vernissee' if k == 0 else 'email_bleu' if k == 1 else 'brique', q, [(0, 1, 2, 3) if s_ > 0 else (3, 2, 1, 0)])
    for y in (30, 440, 880, 1300): B(L, *sorted((x, x+s_*14)), y-22, y+22, PF-4, top-4, 'brique')
    for y in (440, 880): B(L, *sorted((x, x+s_*18)), y-26, y+26, 560, 580, 'pierre')
A = 390.0; R0 = (A*A+230**2)/460; am = math.asin(A/R0); T = np.linspace(-am, am, 9)
C = [(-720+(R0-5)*math.sin(t), 720+230-R0+(R0-5)*math.cos(t)) for t in T]
for (x0, z0), (x1, z1) in zip(C, C[1:]):
    L.add('tole', [(x0, -26, z0), (x0, YT+30, z0), (x1, YT+30, z1), (x1, -26, z1)], [(0, 1, 2, 3)])
    for y in (330, 660, 990): L.barreau((x0, y, z0-4), (x1, y, z1-4), 9, 8, 'fer_noir', UY)
P = [(x, YT, z) for x, z in C]; L.add('brique', P, [tuple(range(len(P)))]); L.add('brique', P, [tuple(range(len(P)-1, -1, -1))])
B(L, -1110, -330, YT-6, YT+4, 716, 726, 'fer_noir')
w = 440.0; R1_ = (w*w+178**2)/356; am = math.asin(w/R1_); T = np.linspace(-am, am, 9)
C = [(570+(R1_-10)*math.sin(t), 778+178-R1_+(R1_-10)*math.cos(t)) for t in T]
for (y0, z0), (y1, z1) in zip(C, C[1:]): L.add('vitre_sale', [(-100, y0, z0), (-100, y1, z1), (XD+14, y1, z1), (XD+14, y0, z0)], [(0, 1, 2, 3)])
for x, flip in ((-100, False), (XD, True)):
    P = [(x, y, z) for y, z in C]; L.add('brique', P, [tuple(range(len(P)))]); L.add('brique', P, [tuple(range(len(P)-1, -1, -1))])
L.fin()
for x, d in ((XI, (1, 0, 0)), (XD, (-1, 0, 0))):
    q = dec(pan((x+d[0]*1.0, 0, 0), d), z=PF)
    banc_veine(q, 880*d[0], 190, graine=int(3+d[0]))
    applique(q, 620*d[0], 330, 'gaz', 60, 7, groupe='atelier')
# murs de la halle : colonne de vapeur, manomètres témoins à hauteur d'oeil, casiers à livrets
for x, d in ((XI, 1), (XD, -1)):
    xf = x+d*26
    L = Lot('Colonne_temoin')
    L.tube(coudes([(xf, 480, 0), (xf, 480, 232), (xf, 660, 232), (xf, 660, 330), (xf, 760, 330), (xf, 760, 232), (xf, 1180, 232), (xf, 1180, 620)], 18), 9, 'laine_laitier', 7)
    for y in (560, 900, 1060): B(L, *sorted((x, xf)), y-4, y+4, 228, 236, 'fer_noir')
    for y in (560, 900, 1060): L.cyl((xf, y, 232), (xf, y, 180), 2.4, 'cuivre', 6)
    for i in range(5):
        for k in range(3):
            y, z = 940+i*44, 40+k*42; B(L, *sorted((x+d*2, x+d*30)), y-20, y+20, z-18, z+18, 'tole' if (i+k) % 4 else 'peinture_verte')
            B(L, *sorted((x+d*30, x+d*32.5)), y-9, y+9, z+4, z+10, 'laiton', '-x' if d > 0 else '+x')
    B(L, *sorted((x, x+d*30)), 918, 1138, 0, 22, 'fonte'); L.col(*sorted((x, x+d*34)), 918, 1138, 0, 146)
    L.fin()
    q_ = pan((x+d*1.4, 0, 0), (d, 0, 0))
    affiche(q_, 300*d, 168, 'tarif_journee' if d > 0 else 'coup_poste_plein', 110, graine=11+d)
    affiche(q_, 372*d, 122, 'rec_on_demande', 64, graine=13+d)
    for y in (560,): cadran(base3((x+d*27, y, 166), (0, d, 0), (-d, 0, 0)), 15, 10, 8, 3+y % 5, 8, animer=(.03, .8))

# =============================================== 16. ANCRES
rang = 0
for r, y in enumerate((575, 705, 830, 955)):
    for i in range(6):
        x = -640+i*(185 if r < 3 else 190)+(r % 2)*80
        ancre('file', (x+float(G.uniform(-9, 9)), y+float(G.uniform(-9, 9)), PF), (0, 1, 0), rang=rang); rang += 1
ancre('interaction', (-380, 140, DZ), (0, 1, 0), action='rang', texte='Prendre un rang')
ancre('interaction', (260, 705, PF), (0, 1, 0), action='ceder', texte='Céder son rang')
for (x0, x1, zn, fl), cx in zip(ARCS, CX): ancre('porte', (cx, -20, 18), (0, -1, 0), classe='P5', largeur=int(x1-x0-40), vers='interieur')
exporter(dict(titre='La fosse aux numéros', resume='Annexe d\'embauche du quai : trois arcs de fonte, quatre gradins, 240 volets, chaire sur pont roulant et tour des poids', fiche='docs/ville/interieurs/fosse-aux-numeros.md'), au_sol=True, heros=False, tolerer=('Cadre_tableau_peinture_creme', 'Graduation', 'Volet_mobile_encre_rouge', 'Fenetre_lueur', 'Fenetre_trou'), taille=(2600, 1570, 1700))
