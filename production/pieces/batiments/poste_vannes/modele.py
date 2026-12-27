"""Poste de vannes du quartier des Trois-Marteaux (ENE-VAP-VAN, ENE-VAP-ART, BES-ORD-VANN). 14,4 x 19,8 x 14,4 m, rue des Chandeliers, façade vers la rue (-Y).
+X = côté venelle (ouest), -X = mur mitoyen d'immeuble_b (est).
Cinq corps : H halle des vannes en berceau (grande arche, grille, visitable), T tour de la soupape et des manomètres (venelle), A aile du Vannier en retrait,
C chambre de purge en appentis, R salle des détendeurs sous deux sheds, et la cour d'arrivée de l'Artère (rue des Cornues).
La vapeur : Artère Ø 600 montée des galeries dans la cour -> pénètre la halle -> grande vanne (volant de 2,4 m, pignon 12 / roue 72, module 20 mm)
-> collecteur -> cinq Veines plongeant aux galeries, une vers les détendeurs, et la soupape de tête morte sur la tour (échappement).
L'eau : pots de purge au pied de l'Artère et du collecteur, condenseur en cour, descentes et chéneaux."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('poste_vannes', 'batiment')
rg = np.random.default_rng(41)
XH0, XH1, YH, HH = -340., 380., 1400., 880.; XC = (XH0+XH1)/2                       # halle des vannes
AV = lambda o: pan(o, (0, -1, 0)); AR = lambda o: pan(o, (0, 1, 0)); DR = lambda o: pan(o, (1, 0, 0)); GA = lambda o: pan(o, (-1, 0, 0))

def bride(p, d, r, mat='fonte', n=8):
    # paire de couronnes à boulons carrés : allégée (la bibliothèque coûte 2 000 triangles la bride)
    L = Lot('Bride_nue'); p, d = V3(p), V3(d).normalized(); e = max(2.5, r*.14); A = repere(p, d)
    for q in (-1, 1):
        L.rev([(r*.9, 0), (r*1.42, 0), (r*1.42, e), (r*.9, e+.4)], p+d*(0 if q > 0 else -e), d, mat, 9, False)
    k = 4
    for i in range(k):
        a = 2*math.pi*(i+.5)/k; q = p+A.to_3x3()@V3((math.cos(a)*r*1.24, math.sin(a)*r*1.24, 0))
        L.rev([(max(1.4, r*.08), e), (max(1.4, r*.08), e+r*.1+1)], q, d, 'fer_noir', 3)
    L.fin()
def cadr(Mx, r, maxi, rouge, valeur, divisions=20, animer=None):
    # manomètre allégé : boîtier de laiton, émail, graduations (zone rouge), aiguille, verre bombé
    n = 8 if r < 20 else (11 if r < 50 else 24); L = Lot('Cadran', Mx); O = (0, 0, 0)
    L.rev([(r*1.04, -r*.1), (r*1.04, r*.34), (r*1.13, r*.46), (r*1.0, r*.62), (r*.93, r*.5)], O, UZ, 'laiton', n, False); L.rev([(r*1.12, r*.42), (.1, r*.42)], O, UZ, 'email_blanc', n, False)
    L.rev([(r*1.07, -r*.07), (.1, -r*.07)], O, UZ, 'fer_noir', n, False)
    up = Mx.to_3x3().inverted()@UZ; au = math.atan2(up.y, up.x) if abs(up.x)+abs(up.y) > .1 else math.pi/2; an = lambda v: au+math.radians(135-270*v/maxi); k = 8 if r < 20 else (12 if r < 50 else 32)
    for i in range(k+1):
        v = maxi*i/k; t = an(v); gr = i % 4 == 0; T = Matrix.Rotation(t, 4, 'Z'); w = r*(.022 if gr else .012)
        L.boite(r*(.64 if gr else .74), r*.87, -w, w, r*.41, r*.45, 'encre_rouge' if v > rouge+1e-6 else 'encre', '-z-x', T=T)
    L.rev([(r*.1, r*.42), (r*.07, r*.56), (.1, r*.57)], O, UZ, 'laiton', 8, False); L.fin()
    A = Mx@Matrix.Rotation(an(valeur), 4, 'Z')@Matrix.Translation((0, 0, r*.5)); o = maillage('Aiguille', [(-.25*r, -.045*r, 0), (.76*r, 0, 0), (-.25*r, .045*r, 0)], [(0, 1, 2)], 'encre'); o.matrix_world = A
    if animer: oscillant(o, animer[0], animer[1])
    tour('Verre', [(r*.98, r*.53), (r*.55, r*.66), (0, r*.69)], Mx, 'verre', 8 if r < 25 else (10 if r < 50 else 20))
def roue_volant(L, c, n, r, mat, bras=4, sec=None):
    c = V3(c); A = repere(c, n).to_3x3(); k = 11
    L.tube([c+A@V3((r*math.cos(t), r*math.sin(t), 0)) for t in np.arange(k)*2*math.pi/k], sec or max(1.4, r*.09), mat, 4, True)
    for i in range(bras): t = 2*math.pi*i/bras; L.cyl(c, c+A@V3((r*math.cos(t), r*math.sin(t), 0)), max(1, r*.06), mat, 5, False)
    L.rev([(r*.2, -r*.12), (r*.2, r*.14), (r*.08, r*.2)], c, A@V3((0, 0, 1)), 'laiton', 8)
def robinet(p, d, n, r, mat='laiton'):
    L = Lot('Robinet'); p, d, n = V3(p), V3(d).normalized(), V3(n).normalized()
    L.rev([(r*1.45, -r*2), (r*1.45, -r*1.6), (r*1.1, -r*1.4), (r*1.6, -r*.5), (r*1.6, r*.5), (r*1.1, r*1.4), (r*1.45, r*1.6), (r*1.45, r*2)], p, d, mat, 8)
    L.rev([(r*1.0, r*.8), (r*1.0, r*2.1), (r*1.35, r*2.15), (r*1.35, r*2.45), (r*.5, r*2.6), (r*.35, r*4.2)], p, n, mat, 8)
    for i in range(4):
        t = 2*math.pi*i/4; q = p+repere(p, n).to_3x3()@V3((r*1.15*math.cos(t), r*1.15*math.sin(t), r*2.45)); L.rev([(r*.16, 0), (r*.16, r*.14)], q, n, mat, 4)
    roue_volant(L, p+n*r*4.2, n, r*1.9, 'peinture_rouge'); L.fin()

def tube(pts, r, mat='tole', coude=80.):
    P = coudes([V3(p) for p in pts], coude) if len(pts) > 2 else [V3(p) for p in pts]
    return tuyau('Conduite', P, r, mat, lisse=False, n=9 if r > 25 else 5, bouts=False)
def bagues(a, b, r, n, mat='fer_noir', nom='Bagues'):
    L = Lot(nom); a, b = V3(a), V3(b); d = (b-a).normalized()
    for t in np.linspace(0, 1, n+2)[1:-1]:
        q = a.lerp(b, float(t)); L.rev([(r-1, -4), (r+2.4, -3), (r+2.4, 3), (r-1, 4)], q, d, mat, 11, False)
    L.fin()

# ================================================================ SOL, SEUIL
S = Lot('Sol_poste')
S.boite(-720, 720, -20, 1980, -8, .0, 'pave', '-z', col=True)
S.boite(XH0+36, XH1-36, 36, YH-36, -3, 1., 'plaque_sol')
for x in np.arange(XH0+120, XH1-60, 120): S.boite(x-1, x+1, 40, YH-40, 1., 2.2, 'fer_noir')
for y in np.arange(240, YH-60, 240): S.boite(XH0+40, XH1-40, y-1, y+1, 1., 2.2, 'fer_noir')
S.rivets([(x, y, 2.4) for x in np.arange(XH0+120, XH1-60, 120) for y in np.arange(70, YH-60, 170)], UZ, 2.2, 'fonte', True)
# seuil de fonte à l'arche, gorge d'eau et caniveau
S.boite(-240, 280, -34, 40, -2, 4.5, 'fonte', '-z'); [S.boite(x-1.4, x+1.4, -30, 34, 4.4, 5.4, 'acier_poli') for x in np.arange(-225, 270, 22)]
S.boite(-260, 300, -78, -56, .2, 1.2, 'trou'); [S.boite(x-2, x+2, -79, -55, .4, 2., 'fonte') for x in np.arange(-250, 300, 17)]
S.fin()

# ================================================================ H : LA HALLE DES VANNES
h = halle(AV((XC, 0, 0)), 0, XH1-XH0, YH, HH, fleche=250, genre='arc', murs='', vitre=True, debord=30, allumee=.6, graine=5, style='presses')
ARCHE_L, ARCHE_H = 470., 640.
Fh = AV((XC, 0, 0)); b_arche = baie(0, 0, ARCHE_L, ARCHE_H, 'cintre', passe=True, ceinture=38, nu=False)
b_oeil = [baie(x, 690, 96, 96, 'rond') for x in (-292, 292)]
mur(Fh, XH1-XH0, HH, [b_arche]+b_oeil, 'brique', 36, interieur='brique_vernissee', arcs='pierre', appui=None, relief=6, chants='gdh')
for i, b in enumerate(b_oeil): oeil_de_boeuf(Fh, b, graine=3+i, allumee=1.)
soubassement(Fh, XH1-XH0, 95, 10, 'pierre', [b_arche], detail=2, onglets='')
# archivolte : claveaux de fonte vissés
F_ = Lot('Archivolte', Fh); rc = ARCHE_L/2; zc = ARCHE_H-rc
for i in range(17):
    a = math.pi*(i+.5)/17; T = base3((0, -1, zc), UX, UZ)
    u, w = math.cos(a), math.sin(a); q = V3((u*(rc+22), -9, zc+w*(rc+22)))
    F_.boite(-19, 19, -10, 2, -24, 24, 'fonte' if i != 8 else 'laiton_mat', T=base3(q, V3((-w, 0, u)), V3((u, 0, w))))
    F_.boulon(q+V3((0, -10, 0)), (0, -1, 0), 4.5, 'laiton_mat' if i % 4 == 0 else 'fer_noir')
F_.suit([(rc+46, 0), (rc+46, zc)], [(-1, -8), (12, -8), (12, 8), (-1, 8)], 'fonte'); F_.suit([(-rc-46, zc), (-rc-46, 0)], [(-1, -8), (12, -8), (12, 8), (-1, 8)], 'fonte')
F_.fin()
for x in (-328, 328): pilastre(Fh, x, 0, HH-12, 54, 22, 'brique', 'pierre')
corniche(Fh, XH1-XH0, HH-60, 40, 62, 'fonte', '')
bandeau(Fh, XH1-XH0, 662, 'pierre', 'dents', b_oeil)
# nom du poste en Grille à huit sur frise
grille_huit('VANNES 4', dec(Fh, 0, -4, 0), pas=5.2, r=1.0, mat='laiton') if False else None
texte('POSTE DE VANNES  4', base3((XC, -6.5, 790), UX, (0, -1, 0)), 25, 'laiton', 1.5)
Pf = Lot('Frise_nom', Fh); Pf.boite(-190, 190, -6, 0, 768, 814, 'peinture_noire'); Pf.boite(-196, 196, -8, -4, 812, 819, 'laiton_mat'); Pf.boite(-196, 196, -8, -4, 763, 770, 'laiton_mat'); Pf.rivets([(x, -6, z) for x in (-180, -90, 0, 90, 180) for z in (774, 808)], -UY, 3.5, 'bronze'); Pf.fin()
# cinq manomètres de tailles différentes sous la frise, piqués sur une rampe de cuivre
tube([(XC-250, -26, 660), (XC+250, -26, 660)], 4.5, 'cuivre')
for i, (x, r, v) in enumerate(((-185, 18, 9.5), (-118, 26, 12.), (-20, 34, 14.5), (90, 20, 10.), (165, 28, 4.))):
    tube([(XC+x, -26, 660), (XC+x, -26, 660+r*1.3)], 3, 'cuivre')
    cadr(base3((XC+x, -26-r*.1, 660+r*1.9), UX, (0, -1, 0)), r, 16, 15, v, animer=(.02+.004*i, 1.3+.4*i) if i < 3 else None)
    tube([(XC+x, -10, 660+r*1.9), (XC+x, 8, 660+r*1.9)], 4, 'fer_noir')
for x in (-250, 250): tube([(XC+x, -26, 660), (XC+x, 8, 660)], 5.5, 'fer_noir')
# marquise de fonte au-dessus de l'arche (dépasse de 60)
Mq = Lot('Marquise_arche', Fh)
for x in (-258, -130, 0, 130, 258):
    Mq.barreau((x, 2, 610 if abs(x) > 200 else 652), (x, -62, 652), 5, 5, 'fonte', UX); Mq.barreau((x, -62, 652), (x, 2, 652), 5, 5, 'fonte', UX)
Mq.boite(-268, 268, -70, 2, 653, 658, 'zinc'); Mq.boite(-268, 268, -72, -66, 646, 657, 'laiton_mat')
[Mq.boite(x-6, x+6, -73, -68, 633-(i % 2)*8, 647, 'fer_blanc') for i, x in enumerate(np.arange(-258, 262, 22))]
Mq.fin()

# -------- grille de l'arche, portillon ouvert --------
def grille(x0, x1, y, haut=None):
    L = Lot('Grille_arche'); n = max(1, int((x1-x0)/23))
    for i in range(n+1):
        x = x0+(x1-x0)*i/n; u = x-XC; zz = (ARCHE_H-ARCHE_L/2)+math.sqrt(max((ARCHE_L/2)**2-u*u, 0))-3 if haut is None else haut
        L.cyl((x, y, 2), (x, y, zz), 1.9, 'fer_noir', 6)
        if haut is None and zz > 300: L.rev([(2.6, 0), (4.2, 5), (.2, 16)], (x, y, zz-20), UZ, 'laiton_mat', 6)
        L.rev([(3, 0), (3.4, 6), (1.8, 8)], (x, y, 96 if i % 2 else 112), UZ, 'fonte', 6, False)
    for z, w in ((14, 8), (105, 9), (250, 7)): L.boite(x0-3, x1+3, y-3.5, y+3.5, z-w/2, z+w/2, 'fer_noir'); L.rivets([(x0+(x1-x0)*i/n, y-3.6, z) for i in range(0, n+1, 2)], -UY, 2.4, 'fonte')
    L.fin(); boite_col(((x0+x1)/2, y, 150), (x1-x0, 8, 300))
P0, P1 = -156., -26.                                                                  # passage du portillon (130 cm)
grille(XC-ARCHE_L/2+6, P0-4, 14); grille(P1+4, XC+ARCHE_L/2-6, 14)
# montants du portillon et imposte en demi-roue
G = Lot('Portique_grille')
for x in (P0, P1):
    G.boite(x-5, x+5, 8, 22, 0, 262, 'fonte'); G.rev([(7, 0), (10, 6), (4, 14), (7, 22), (.2, 30)], (x, 15, 262), UZ, 'laiton', 10)
G.boite(P0-5, P1+5, 10, 20, 248, 260, 'fonte'); G.couture((P0, 9, 254), (P1, 9, 254), 18, 2.6, 'laiton_mat')
# transom entre portillon et arche
for x in np.linspace(P0+14, P1-14, 6):
    u = x-XC; zz = (ARCHE_H-ARCHE_L/2)+math.sqrt(max((ARCHE_L/2)**2-u*u, 0))-3; G.cyl((x, 14, 258), (x, 14, zz), 1.9, 'fer_noir', 6)
G.boite(P0, P1, 11, 17, 400, 408, 'fer_noir')
G.fin()
# vantail du portillon, ouvert vers l'intérieur à 100°
Mv = Matrix.Translation((P0+2, 20, 0))@Matrix.Rotation(math.radians(98), 4, 'Z')
V = Lot('Vantail_portillon', Mv)
for x in np.linspace(0, 120, 8): V.cyl((x, 0, 4), (x, 0, 240 if x in (0, 120) else 232), 1.9 if 0 < x < 120 else 3.5, 'fer_noir', 6); V.rev([(3, 0), (4.5, 6), (.2, 14)], (x, 0, 232), UZ, 'laiton_mat', 6)
for z in (16, 105, 180, 225): V.boite(-2, 122, -3, 3, z-3.5, z+3.5, 'fer_noir')
V.barreau((2, 0, 20), (118, 0, 178), 5, 4, 'fer_noir', UY)
V.boite(92, 112, -8, 8, 96, 118, 'laiton_mat'); V.rev([(5, 0), (5, 4)], (102, -8, 107), -UY, 'fer_noir', 8); V.boite(100, 104, -14, -8, 104, 108, 'bronze')
V.fin()
for z in (40, 200): tourillon((P0+1, 20, z), UZ, 5, 16, 'fonte', 8, gr=False)
collision(boite('col_vantail', (60, 0, 120), (120, 8, 240), 'trou', .001, Mv), True)
ancre('porte', ((P0+P1)/2, 14, 0), (0, -1, 0), classe='P4', largeur=130, vers='interieur')

# -------- murs latéraux et de fond de la halle, à double face --------
Mg = GA((XH0, YH/2, 0)); b_g = [baie(x, 640, 110, 210, 'arc') for x in (-460, -40, 420)]
mur(Mg, YH, HH, b_g, 'brique', 36, interieur='brique_vernissee', chants='gdh')
[fenetre(Mg, b, (2, 2), graine=20+i, allumee=.8, usure=.2) for i, b in enumerate(b_g)]
Md = DR((XH1, YH/2, 0)); b_d = [baie(x, 520, 120, 250, 'cintre') for x in (-200, 130, 470)]
mur(Md, YH, HH, b_d, 'brique', 36, interieur='brique_vernissee', chants='gdh')
[fenetre(Md, b, (2, 2), graine=40+i, allumee=.7, usure=.2) for i, b in enumerate(b_d)]
for x in (-360, -40, 320, 640): pilastre(Md, x, 0, HH-20, 44, 14)
soubassement(Md, YH, 80, 8, 'pierre', [], onglets='')
corniche(Md, YH, HH-40, 30, 44, 'brique', '')
gouttiere(Md, YH, HH-8, 30, 'zinc', graine=3); descente(Md, -670, 60, HH-20, graine=2)
rapiecage(Md, 260, 300, 90, 70, graine=4); rapiecage(Md, 390, 190, 60, 90, 'brique', graine=8)
Mf = AR((XC, YH, 0)); mur(Mf, XH1-XH0, HH, [], 'brique', 36, interieur='brique_vernissee', chants='gdh')
# mur de fond de la halle, vu de la rue des Cornues
for x in (-262, 262): pilastre(Mf, x, 520, HH-20, 44, 14, base='cul')
gaine(Mf, -150, 520, 870, 36, 22, 'tole', graine=5); echelle(Mf, 70, 560, 870, 38, 16, True)
rapiecage(Mf, -60, 700, 70, 60, graine=9); rapiecage(Mf, 190, 610, 60, 80, 'brique', graine=2)
# plafond à voûtains (z 850)
voutains(XH0+36, XH1-36, 36, YH-36, 862, 156, 18, 'brique')
for y in (420, 900): poutre_treillis((XH0+36, y, 790), (XH1-36, y, 790), 34, 16, 'fer_noir', detail=0)
for x, y in ((XH0+52, 420), (XH1-52, 420), (XH0+52, 900), (XH1-52, 900)):
    colonne((x, y, 0), 790, 12, 'fonte', 0, col=True, n=8, cannelee=False)

# ================================================================ LA GRANDE VANNE
XV, YV, ZP, ZW = 20., 600., 165., 249.                                          # pignon z12 / roue z72, m 20 mm : entraxe 84
F = (0., -1., 0.)
# massif de maçonnerie sous la vanne et colonnes d'arcade
M_ = Lot('Massif'); M_.boite(XV-75, XV+75, 640, 760, 0, 46, 'pierre', '-z', col=True); M_.boite(XV-82, XV+82, 632, 768, 46, 54, 'fonte'); [M_.boulon((XV+s*70, y, 54), (0, 0, 1), 4, 'fer_noir') for s in (-1, 1) for y in (642, 758)]; M_.fin()
# arcade : deux joues de fonte ajourées, paliers
for s in (-1, 1):
    plaque('Arcade_joue', [[(-20, 0), (22, 0), (16, 150), (24, 262), (6, 292), (-12, 280), (-16, 150)], rectangle(12, 46, 5, 1, 70), rectangle(12, 46, 5, 1, 200)], 11, base3((XV+s*96, 588, 46), (0, s, 0), (s, 0, 0)), 'fonte', 1.2)
    boite_col((XV+s*96, 592, 170), (14, 50, 280))
for z in (ZP, ZW):
    Lb = Lot('Palier_vanne')
    Lb.boite(XV-100, XV+100, 582, 596, z-9, z+9, 'fonte'); Lb.boite(XV-100, XV+100, 646, 660, z-7, z+7, 'fonte')
    Lb.rev([(16, 0), (19, 4), (19, 22), (16, 26)], (XV, 576, z), UY, 'bronze', 14); Lb.couture((XV-90, 581, z), (XV+90, 581, z), 30, 3.2, 'laiton_mat')
    graisseur((XV+10, 590, z+16), (0, 0, 1), 3.5)
    Lb.fin()
# corps de la vanne : boule d'acier moulé sur l'Artère, chapeau vers la rue
Cv = Lot('Corps_vanne'); Cv.rev([(34, -74), (46, -70), (46, -58), (58, -48), (66, -22), (68, 0), (66, 22), (58, 48), (46, 58), (46, 70), (34, 74)], (XV, 700, ZW), UZ, 'peinture_noire', 22, False)
Cv.rev([(52, 0), (56, 10), (44, 16), (40, 38), (30, 40)], (XV, 640, ZW), -UY, 'fonte', 20); Cv.rev([(16, 0), (16, 28), (22, 30), (22, 40), (10, 42)], (XV, 602, ZW), -UY, 'bronze', 14)
for a in np.arange(10)*math.pi/5: Cv.boulon((XV+40*math.cos(a), 640.5, ZW+40*math.sin(a)), (0, 1, 0), 4.5, 'fer_noir')
Cv.fin()
boite_col((XV, 705, ZW), (140, 120, 150))
# brides nues de part et d'autre
bride((XV, 700, ZW+88), (0, 0, 1), 34, 'acier', 10); bride((XV, 700, ZW-88), (0, 0, 1), 34, 'acier', 10)
# tige filetée : avance vers la rue à l'ouverture, filet enduit de graisse de schiste, repères peints
P_tige = pivot('tige_vanne', (XV, 592, ZW), axe=F, x=(1, 0, 0))
with pris(P_tige):
    barre('Tige', (XV, 646, ZW), (XV, 508, ZW), 7.5, 'acier_poli', n=10)
    T_ = Lot('Filet'); [T_.rev([(8, -1.6), (10.5, 0), (8, 1.6)], (XV, y, ZW), UY, 'peinture_noire', 12, False) for y in np.arange(510, 575, 9.)]; T_.rev([(10.6, 0), (10.6, 4)], (XV, 512, ZW), -UY, 'peinture_rouge', 12); T_.rev([(10.6, 0), (10.6, 4)], (XV, 540, ZW), -UY, 'peinture_creme', 12); T_.fin()
# roue 72 (bronze phosphoreux) et pignon 12 (acier) ; engrènement vérifié
Mp = base3((XV, 568, ZP), UX, F)
Bw, phw = engrener(Mp, 2.0, 12, 72, math.pi/2, 0.)
P_volant = pivot('grande_vanne', (XV, 568, ZP), axe=F, x=(1, 0, 0))
P_roue = pivot('roue_72', (XV, 568, ZW), axe=F, x=(1, 0, 0))
o1 = roue('Pignon_12', 2.0, 12, 16, Mp, 'acier', trou=3.5); attacher(o1, P_volant)
o2 = roue('Roue_72', 2.0, 72, 13, Bw@Matrix.Rotation(phw, 4, 'Z'), 'bronze', trou=11, bras=6); attacher(o2, P_roue)
with pris(P_roue):
    tour('Ecrou', arrondir([(8, -14), (22, -12), (22, 12), (30, 14), (26, 20), (12, 22)], 1.), Bw, 'laiton')
    R_ = Lot('Secteurs_roue'); [R_.boulon(Bw@V3((20*math.cos(a), 20*math.sin(a), 13)), Bw.to_3x3()@UZ, 3.6, 'acier') for a in np.arange(6)*math.pi/3]; R_.fin()
with pris(P_volant):
    barre('Axe_volant', (XV, 592, ZP), (XV, 508, ZP), 9, 'acier_poli', n=12)
    volant((XV, 530, ZP), F, 120., 'peinture_rouge', bras=6)
    for a0 in (-.35, math.pi-.35):                                             # deux secteurs nus et clairs : là où les mors reviennent
        tuyau('Jante_polie', [V3((XV+120*math.cos(a), 530, ZP+120*math.sin(a))) for a in np.linspace(a0, a0+.85, 9)], 10.9, 'acier_poli', lisse=False, n=8, bouts=False)
    tuyau('Jante_coulee', [V3((XV+120*math.cos(a), 530, ZP+120*math.sin(a))) for a in np.linspace(1.62, 1.8, 4)], 10.7, 'laiton_mat', lisse=False, n=8, bouts=False)
    for i in range(6):
        a = math.pi*i/3+.52; q = V3((XV+120*math.cos(a), 522, ZP+120*math.sin(a))); tour('Cabillot', [(5.5, 0), (5.5, 6), (3.6, 9), (5, 26), (3, 30), (0, 31)], repere(q, F), 'laiton_mat', 10)
    Hb = Lot('Moyeu_grand'); Hb.rev([(36, 0), (32, 8), (20, 13), (14, 20), (16, 24)], (XV, 526, ZP), -UY, 'fonte', 22); [Hb.boulon((XV+27*math.cos(a), 518, ZP+27*math.sin(a)), (0, -1, 0), 3.8, 'laiton_mat') for a in np.arange(6)*math.pi/3+.3]; Hb.rev([(7, 0), (9, 6), (.2, 8)], (XV, 507, ZP), -UY, 'laiton', 10); Hb.fin()
boite_col((XV, 538, ZP), (245, 34, 245))
# cliquet, lame et serrure à trois gâches
Cq = Lot('Cliquet'); Cq.boite(XV-66, XV-52, 558, 578, ZP+4, ZP+22, 'fonte'); Cq.barreau((XV-58, 564, ZP+14), (XV-20, 564, ZP+19), 6, 4, 'acier_poli', UY); Cq.tube([(XV-58, 558, ZP+22), (XV-40, 558, ZP+30), (XV-30, 558, ZP+21)], 1.2, 'acier', 5); Cq.fin()
Sr = Lot('Serrure_gaches'); Sr.boite(XV+100, XV+122, 560, 590, 90, 106, 'acier'); [Sr.rev([(3.4, 0), (3.4, 2)], (XV+105+i*7, 559, 98), -UY, 'laiton' if i == 1 else 'peinture_noire', 8) for i in range(3)]; Sr.fin()
chaine([(XV+108, 560, 100), (XV+100, 540, 74), (XV+84, 532, 62), (XV+70, 530, 66)], pas=4.6, w=2.8, ferme=False, mat='fer_noir')
# compteur de tours : la position du coin, aiguille menée
cadr(base3((XV+102, 583, 318), UX, F), 22, 52, 40, 14, divisions=52)
ancre('interaction', (XV, 505, ZP), (0, -1, 0), action='vanne', cycle='ferme')
ancre('poste', (XV-88, 470, 0), (.35, 1, 0), metier='vannier')

def pose_ferme(t):
    a = t*t*(3-2*t); a = a+.012*math.sin(t*math.pi*12)*(1-t)                              # 6 tours, à coups de cliquet
    tourner(P_volant, z=-2160*a); tourner(P_roue, z=360*a); placer(P_tige, dy=1.2*a)
def pose_ouvre(t): pose_ferme(1-t)
cycle('repos', .1, lambda t: None)
cycle('ferme', 8., pose_ferme, boucle=False)
cycle('ouvre', 8., pose_ouvre, boucle=False)

# ================================================================ ARTERE, COLLECTEUR, VEINES
# arrivée : cour -> au-dessus de la chambre de purge -> traverse le mur -> plonge dans la grande vanne
ART = [(560, 1700, 30), (560, 1700, 650), (560, 700, 650), (XV, 700, 650), (XV, 700, ZW+70)]
tube(ART, 41, 'tole', 95)
for a, b, n in (((560, 1700, 90), (560, 1700, 540), 4), ((560, 1590, 650), (560, 820, 650), 4), ((440, 700, 650), (110, 700, 650), 2), ((XV, 700, 550), (XV, 700, 420), 1)): bagues(a, b, 41, n)
for p, d in (((560, 1700, 290), (0, 0, 1)), ((560, 1230, 650), (0, 1, 0)), ((560, 800, 650), (0, 1, 0)), ((230, 700, 650), (1, 0, 0))): bride(p, d, 36, 'acier', 12)
panneau('prop_artere', (602, 1700, 190), (1, 0, 0), 50)
tube([(XV, 700, ZW-70), (XV, 700, 70), (XV, 960, 70), (XV, 960, 400)], 36, 'tole', 55); bride((XV, 700, 92), (0, 0, 1), 34, 'acier', 10); bagues((XV, 830, 70), (XV, 960, 70), 36, 1)
# pied de colonne : patin de bronze sur socle, plus gros pot de purge du réseau
So = Lot('Socle_colonne'); So.boite(500, 620, 1640, 1760, 0, 24, 'pierre', '-z', col=True); So.boite(512, 608, 1652, 1748, 24, 34, 'bronze'); [So.boulon((560+i*40, 1700+j*40, 34), (0, 0, 1), 5) for i in (-1, 1) for j in (-1, 1)]; So.fin()
Pt = Lot('Pot_purge'); Pt.rev([(3, 0), (22, 4), (30, 16), (30, 62), (22, 72), (6, 76)], (643, 1700, 10), UZ, 'fonte', 16); Pt.rev([(31.5, 0), (31.5, 5)], (643, 1700, 38), UZ, 'laiton_mat', 16); Pt.boite(640, 646, 1697, 1703, 0, 14, 'fonte'); Pt.fin()
tube([(600, 1700, 60), (643, 1700, 60), (643, 1700, 74)], 6, 'fer_noir', 8); tube([(643, 1688, 30), (643, 1610, 30), (643, 1610, 6)], 4.5, 'cuivre', 8); robinet((643, 1640, 30), (0, 1, 0), (0, 0, 1), 4.5, 'laiton')
vapeur((643, 1610, 8), (0, -.3, -1), .6, .18, 1.4, 'vapeur', .12); vapeur((643, 1610, 14), (0, 0, -1), .6, .05, .6, 'goutte', .9)
cadr(base3((602, 1650, 205), (0, 1, 0), (1, 0, 0)), 16, 17, 16, 13.5); tube([(590, 1650, 205), (568, 1668, 205)], 3, 'cuivre', 5)
# suspentes et selles : tous les 3 m, taillées pour la conduite pleine d'eau
Su = Lot('Suspentes')
for y in (880, 1150, 1400):
    Su.boite(545, 575, y-9, y+9, 430 if y < 1400 else 470, 650-41+4, 'fonte'); Su.rev([(43, -9), (46, -8), (46, 8), (43, 9)], (560, y, 650), UY, 'fer_noir', 16, False)
    if y < 1400: Su.boite(385, 575, y-6, y+6, 418, 432, 'fer_noir'); Su.barreau((390, y, 360), (540, y, 426), 9, 7, 'fer_noir', UY)
for y in (1500, 1620):
    Su.cyl((XH1+22, y, 2), (XH1+22, y, 610), 6, 'fonte', 8); Su.boite(XH1+16, 590, y-5, y+5, 604, 612, 'fer_noir'); Su.barreau((XH1+26, y, 470), (545, y, 606), 6, 6, 'fer_noir', UY); Su.cyl((560, y, 612), (560, y, 650-41), 3, 'fer_noir', 6)
Su.fin()
boite_col((560, 1700, 320), (96, 96, 650))
# by-pass d'égalisation autour de la vanne (Ø 80, volant Ø 300)
tube([(XV+36, 700, ZW+110), (XV+105, 700, ZW+110), (XV+105, 700, ZW-110), (XV+36, 700, ZW-110)], 7, 'cuivre', 18)
robinet((XV+105, 700, ZW-20), (0, 0, 1), (0, -1, 0), 8, 'laiton'); vapeur((XV+105, 700, ZW+110), (.4, -.4, .8), .25, .06, .5, 'vapeur', .6)
# tas de frappe riveté sur la conduite, marteau pendu
Ts = Lot('Tas_frappe'); Ts.boite(XV-58, XV-36, 678, 722, 118, 130, 'acier'); Ts.boite(XV-54, XV-40, 682, 718, 130, 137, 'acier_poli'); [Ts.rivets([(XV-57, y, 124)], (-1, 0, 0), 4, 'laiton_mat') for y in (685, 715)]
Ts.boite(XV-48, XV-34, 690, 710, 110, 120, 'fonte'); Ts.cyl((XV-70, 676, 176), (XV-30, 676, 176), 3, 'fer_noir', 6); Ts.cyl((XV-66, 670, 176), (XV-66, 670, 118), 2.2, 'acier', 6); Ts.boite(XV-73, XV-59, 660, 680, 100, 118, 'acier'); Ts.fin()

# collecteur horizontal (tonneau riveté) et ses départs
YC, ZC = 960., 420.
tour('Collecteur', arrondir([(0, -255), (30, -250), (50, -232), (50, 232), (30, 250), (0, 255)], 4), repere((XV, YC, ZC), (1, 0, 0)), 'tole', 18)
Lc = Lot('Cerclage_collecteur')
for x in (-215, -130, -45, 45, 130, 215):
    Lc.rev([(49, -4), (53, -3), (53, 3), (49, 4)], (XV+x, YC, ZC), UX, 'fer_noir', 18, False)
    Lc.rivets([(XV+x, YC-53*math.cos(a), ZC+53*math.sin(a)) for a in np.linspace(-1.2, 1.3, 6)], -UY, 3, 'laiton_mat')
Lc.fin()
for x in (-200, 200):
    Su2 = Lot('Berceau_coll'); Su2.boite(XV+x-9, XV+x+9, YC-6, YC+6, 0, ZC-48, 'fonte', '-z'); Su2.boite(XV+x-26, XV+x+26, YC-30, YC+30, ZC-60, ZC-46, 'fer_noir'); Su2.boite(XV+x-30, XV+x+30, YC-30, YC+30, 0, 12, 'fonte', '-z'); Su2.fin(); boite_col((XV+x, YC, ZC/2), (30, 40, ZC))
# soupape du collecteur, manomètre central
cadr(base3((XV, YC-60, ZC+4), UX, F), 26, 16, 15, 10.4, animer=(.05, 2.2)); tube([(XV, YC-48, ZC+4), (XV, YC-58, ZC+4)], 4, 'cuivre', 4)
# cinq Veines : descente du collecteur vers les galeries, vanne à hauteur de mandrin, contrôle
VEINES = [(-195, 'prop_vanne', 'VEINE 4-17'), (-108, 'prop_veine', ''), (112, 'prop_vanne', ''), (196, 'prop_veine', ''), (270, 'prop_vanne', '')]
for i, (dx, pid, _) in enumerate(VEINES):
    x = XV+dx; y = YC-(62 if i % 2 else 80)
    if i == 4: x = XV+262
    tube([(x, YC, ZC-40), (x, y, ZC-110), (x, y, 0)], 14, 'tole', 30)
    bride((x, y, 66), (0, 0, 1), 15, 'acier', 6); bride((x, y, ZC-120), (0, 0, 1), 15, 'acier', 6)
    robinet((x, y, 135), (0, 0, 1), (0, -1, 0), 12, 'laiton' if i in (1, 3) else 'peinture_noire')
    bagues((x, y, 180), (x, y, 270), 14, 1)
    cadr(base3((x, y-26, 214+i % 3*16), UX, F), 12+2.5*(i % 3), 16, 15, (9, 10.5, 4, 8, 11)[i]); tube([(x, y-13, 214+i % 3*16), (x, y-26, 214+i % 3*16)], 3, 'cuivre', 4)
    R_ = Lot('Plomb'); R_.tube([(x+22, y-52, 135), (x+28, y-46, 108), (x+16, y-30, 96)], .5, 'acier', 4); R_.rev([(3.2, 0), (3.2, 3)], (x+28, y-46, 108), -UY, 'laiton_mat', 8); R_.fin()
    if pid == 'prop_vanne': panneau(pid, (x, y-16, 98), F, 16)
    else: panneau(pid, (x, y-16, 98), F, 28)
    boite_col((x, y, 150), (34, 70, 300))
# un Capillaire condamné : bride pleine, affiche
panneau('cons_volant_vannier', (XV-110, 582, 318), F, 40)
Rv = Lot('Support_consigne'); Rv.boite(XV-132, XV-88, 583, 590, 305, 332, 'fer_noir'); Rv.boite(XV-112, XV-108, 586, 592, 240, 330, 'fer_noir'); Rv.fin()

# départs vers le haut : deux Veines des Presses et la décharge de la soupape
tube([(XV-170, YC, ZC+40), (XV-170, YC, 900)], 16, 'tole'); tube([(XV-40, YC, ZC+40), (XV-40, YC+120, ZC+160), (XV-40, YC+120, 900)], 12, 'tole', 30)
bride((XV-170, YC, 560), (0, 0, 1), 16); bride((XV-40, YC+120, 700), (0, 0, 1), 12)
# soupape : collecteur -> mur venelle -> monte le long de la tour -> soupape à levier au sommet
tube([(XV+245, YC, ZC+40), (XV+245, YC, 760), (418, YC, 760), (418, 345, 760), (640, 345, 760), (640, 345, 1100), (540, 190, 1150), (540, 190, 1196)], 17, 'tole', 34)
bagues((418, 920, 760), (418, 390, 760), 17, 3); bride((418, 700, 760), (0, 1, 0), 17); bride((640, 345, 940), (0, 0, 1), 17)
Cr = Lot('Consoles_tube'); [(Cr.boite(380, 420, y-4, y+4, 752, 770, 'fer_noir'), Cr.barreau((382, y, 730), (416, y, 750), 5, 5, 'fer_noir', UY)) for y in (440, 620, 830)]; Cr.fin()

# pompe à condensats : petite machine à volant au fond, toujours en marche
machine_a_volant(AV((0, 1220, 0)), -188, 2, r=72, y=0, tours=.55, cote=1, detail=0)
boite_col((-130, 1220, 50), (340, 60, 100))
# régulateur à boules sur le détendeur (mur de fond à droite)
Dt = Lot('Detendeur'); Dt.rev([(10, 0), (38, 8), (38, 70), (10, 78)], (250, 1280, 70), UZ, 'peinture_verte', 18); Dt.boite(225, 275, 1255, 1305, 0, 70, 'fonte', '-z', col=True); Dt.rev([(6, 0), (6, 30), (14, 34), (14, 40)], (250, 1280, 148), UZ, 'laiton', 12); Dt.fin()
tube([(XV+230, YC+44, ZC-20), (XV+230, 1280, 330), (250, 1280, 188)], 13, 'tole', 30); tube([(250, 1280, 100), (170, 1280, 100), (170, YH-20, 100)], 13, 'tole', 24)
Pr = pivot('levier_detendeur', (232, 1244, 195), axe=(0, -1, 0), x=(1, 0, 0))
o = barre('Levier', (232, 1244, 195), (148, 1244, 182), 3.6, 'acier'); w = barre('Poids', (156, 1244, 188), (156, 1244, 168), 12, 'fonte', n=10); r_ = rotor(o, 0) if False else None
for q in (o, w): attacher(q, Pr)
Lp = Lot('Chape'); Lp.boite(228, 252, 1240, 1262, 188, 202, 'fonte'); Lp.boite(236, 256, 1246, 1280, 180, 196, 'fonte'); Lp.fin()
# (levier animé par le cycle repos : lentement le jour, par saccades aux relèves)
CYCLES.pop('repos', None)
def pose_repos(t): tourner(Pr, z=4*math.sin(2*math.pi*t)+1.5*math.sin(6*math.pi*t))
cycle('repos', 6., pose_repos)

# ================================================================ INTERIEUR : vie du poste
# tableau des manomètres sur le mur de gauche (marbre, cadrans de toutes tailles)
Tb = Lot('Tableau_marbre'); Tb.boite(XH0+36, XH0+50, 200, 500, 80, 310, 'pierre'); Tb.boite(XH0+36, XH0+54, 192, 508, 306, 320, 'laiton_mat'); Tb.boite(XH0+36, XH0+54, 192, 508, 70, 82, 'laiton_mat')
[Tb.rivets([(XH0+50, y, z)], (1, 0, 0), 4, 'bronze') for y in (208, 492) for z in (92, 298)]; Tb.fin()
for (y, z, r, v) in ((255, 260, 30, 12), (330, 255, 19, 6), (385, 270, 25, 9.8), (452, 250, 34, 14), (250, 185, 16, 3), (300, 170, 22, 11), (370, 190, 14, 8), (425, 165, 22, 5)):
    cadr(base3((XH0+49, y, z), (0, -1, 0), (1, 0, 0)), r, 16, 15, v, animer=(.02, 1.1+y % 7*.3) if r > 23 else None)
    tube([(XH0+50, y, z-r), (XH0+53, y, 110), (XH0+40, y, 110)], 1.4, 'cuivre', 6)
# pupitre du plan de coupure affiché la veille
Pu = Lot('Pupitre', Matrix.Translation((0, -490, 0))); Pu.boite(XH0+60, XH0+116, 560, 680, 0, 8, 'fonte', '-z'); Pu.boite(XH0+82, XH0+94, 612, 628, 8, 108, 'fonte'); Pu.boite(-30, 30, -50, 50, -3, 3, 'peinture_noire', T=Matrix.Translation((XH0+88, 620, 106))@Matrix.Rotation(math.radians(-24), 4, 'Y')); Pu.fin(); boite_col((XH0+88, 130, 55), (60, 100, 110))
panneau('aff_veille', (XH0+38, 650, 190), (1, 0, 0), 60)
panneau('coup_quartier', (XH0+38, 810, 200), (1, 0, 0), 70)
panneau('cons_cri_vanne', (XH1-38, 530, 215), (-1, 0, 0), 80)
panneau('aff_trois_coups', (XH1-38, 720, 170), (-1, 0, 0), 40)
# râtelier des 64 clés (dos du Vannier, ici la réserve)
Rt = Lot('Ratelier_cles'); Rt.boite(XH1-42, XH1-36, 780, 1010, 80, 250, 'fonte')
for j, z in enumerate((225, 165, 105)):
    Rt.boite(XH1-52, XH1-42, 788, 1002, z-3, z+3, 'laiton_mat')
    for i, y in enumerate(np.linspace(800, 992, 9)):
        ln = 28+((i*7+j*5) % 9)*4; Rt.cyl((XH1-50, y, z), (XH1-50, y, z-ln*.9), 1.7, 'acier', 6); Rt.cyl((XH1-50, y-6, z+3), (XH1-50, y+6, z+3), 2.2, 'fer_noir', 6) if (i+j*3) % 11 else Rt.cyl((XH1-50, y, z), (XH1-50, y, z-4), 3.5, 'peinture_noire', 6); Rt.boite(XH1-53, XH1-48, y-2.5, y+2.5, z-ln*.9-6, z-ln*.9, 'fer_noir')
Rt.fin()
# recharge du Vannier : suçon de Veine lové, étrier, banc
tube([(XH1-40, 1150, 150), (XH1-60, 1150, 150), (XH1-80, 1200, 80), (XH1-70, 1240, 40), (XH1-60, 1190, 26)], 3.2, 'cuivre', 14)
flexible([(XH1-60, 1190, 26), (XH1-90, 1150, 20), (XH1-105, 1200, 30), (XH1-75, 1220, 26)], 3.4, 'toile')
Bn = Lot('Banc_vannier'); Bn.boite(XH1-92, XH1-44, 1080, 1300, 44, 52, 'fer_noir'); [Bn.boite(XH1-86+i*30, XH1-80+i*30, y, y+6, 0, 44, 'fonte', '-z') for i in (0, 1) for y in (1086, 1288)]; Bn.fin()
ancre('assise', (XH1-68, 1140, 52), (-1, 0, 0)); ancre('assise', (XH1-68, 1240, 52), (-1, 0, 0))
# brasero : on réchauffe le coin coincé
Br = Lot('Brasero'); Br.rev([(18, 0), (24, 3), (26, 40), (30, 44)], (XH0+70, 1130, 30), UZ, 'fer_noir', 12, False); [Br.cyl((XH0+70+22*math.cos(a), 1130+22*math.sin(a), 0), (XH0+70+19*math.cos(a), 1130+19*math.sin(a), 34), 2.4, 'fer_noir', 5) for a in (0, 2.1, 4.2)]; Br.rev([(28.5, 0), (.2, 8)], (XH0+70, 1130, 64), UZ, ('braise', 2.4), 10, False); Br.fin()
boite_col((XH0+70, 1130, 40), (60, 60, 80)); vapeur((XH0+70, 1130, 80), (0, 0, 1), .5, .12, .6, 'braises', 1.6); lampe((XH0+70, 1130, 90), 55, (1., .45, .14), 5., groupe='atelier')
# caisses, bidons, chaîne de rechange, seau
Cs = Lot('Vrac')
for (x, y, sx, sy, hz) in ((XH0+76, 1300, 34, 28, 52), (XH0+150, 1325, 30, 26, 40), (XH0+74, 1300, 24, 22, 30)):
    z0 = 52 if hz == 30 else 0; Cs.boite(x-sx, x+sx, y-sy, y+sy, z0, z0+hz, 'tole_rouillee', '-z' if not z0 else ''); [Cs.boite(x-sx-1, x+sx+1, y-sy-1, y+sy+1, z0+k*hz, z0+k*hz+3, 'fer_noir') for k in (.15, .8)]
for (x, y) in ((XH0+205, 1335), (XH0+255, 1320), (XH1-190, 1320)):
    Cs.rev([(21, 0), (23, 4), (23, 66), (21, 70), (8, 74)], (x, y, 0), UZ, 'peinture_verte' if y > 1290 else 'tole', 14); [Cs.rev([(24, 0), (24, 4)], (x, y, z), UZ, 'fer_noir', 14, False) for z in (18, 48)]
Cs.fin(); boite_col((XH0+150, 1320, 40), (240, 70, 90))
rayonnage(pan((-160, YH-36, 0), (0, -1, 0)), 0, 160, 230, 4, 40, True, 7)
suspension((XV, 420, 862), 556, 170, 10, 'atelier', 'peinture_noire')
suspension((XH0+200, 1050, 862), 536, 130, 9, 'atelier', 'peinture_verte')
suspension((XH1-180, 1120, 862), 536, 130, 9, 'atelier', 'peinture_verte')
lampe((XV-20, 470, 360), 90, (1., .68, .34), 7., (0.1, .3, -1), 70, ombre=True, groupe='atelier')
tube([(XV-20, 470, 866), (XV-20, 470, 368)], 1.4, 'fer_noir', 6); tour('Reflecteur', [(14, -10), (6, 4), (.3, 6)], repere((XV-20, 470, 372), (0, 0, 1)), 'peinture_noire', 14); tour('Ampoule_c', [(4, -16), (5, -10), (2, -6), (.4, 7)], repere((XV-20, 470, 372), (0, 0, 1)), 'lampe', 8)
# boucle de ronde vérifiée pour un corps de 70 x 190 : couloir de gauche, derrière le collecteur, entre les Veines et la vanne
for p, id_, liens in (((-95, 260, 0), 'a', 'b'), ((-160, 420, 0), 'b', 'a,c'), ((-235, 700, 0), 'c', 'b,d'), ((-235, 1030, 0), 'd', 'c,e'), ((25, 1030, 0), 'e', 'd,h'), ((25, 805, 0), 'h', 'e,f'), ((228, 800, 0), 'f', 'h,g'), ((190, 430, 0), 'g', 'f')):
    ancre('chemin', p, id=id_, liens=liens)

# ================================================================ T : LA TOUR
tr = tourelle((540, 160, 0), 160, 1090, 'carree', 'plat', niveaux=4, style='presses', allumee=.4, graine=9, detail=0)
Tf = AV((540, 0, 0))
# train mural perpétuel sous grille et cadran monumental sur la rue
train_mural(Tf, -6, 432, dents=(18, 54, 18), angles=(24, -24), tours=.34, m=2., grille=True, marge=12)
cadr(base3((540, -16, 690), UX, F), 88, 16, 15, 13.2, divisions=80, animer=(.008, .7))
Rc = Lot('Couronne_cadran'); Rc.rev([(98, -8), (112, -4), (112, 6), (98, 12)], (540, -10, 690), -UY, 'fonte', 36, False); [Rc.boulon((540+105*math.cos(a), -17, 690+105*math.sin(a)), F, 5, 'laiton_mat') for a in np.arange(12)*math.pi/6]; Rc.fin()
tube([(540, -14, 600), (540, -14, 540), (480, -14, 540), (480, -14, 432)], 4, 'cuivre', 14)
horloge_tambours(Tf, 0, 925, valeur=412, rangs=3, r=24, l=24, tours=.02, sail=18, puissance=55)
panneau('prop_artere', (540, -8, 196), F, 50)
Pk = Lot('Plaque_artere'); Pk.boite(505, 575, -7, 0, 176, 216, 'fer_noir'); Pk.rivets([(540+i*30, -7, z) for i in (-1, 1) for z in (182, 210)], F, 3, 'laiton_mat'); Pk.fin()
# au sommet : soupape à levier et contrepoids (tête morte), mâts d'échappement
zT = 1090
Sp = Lot('Soupape_tete'); Sp.rev([(24, 0), (28, 6), (20, 14), (20, 40), (30, 46), (30, 56), (14, 60)], (540, 190, zT+100), UZ, 'fonte', 18); Sp.rev([(12, 0), (12, 40), (16, 42), (16, 50)], (540, 190, zT+156), UZ, 'bronze', 14); Sp.boite(526, 554, 178, 202, zT+90, zT+102, 'fer_noir')
Sp.boite(510, 570, 184, 196, zT+212, zT+222, 'fer_noir'); Sp.cyl((540, 190, zT+204), (540, 190, zT+214), 4, 'acier_poli', 8)
Sp.fin()
for x in (514, 566): barre('Potence', (x, 190, zT+2), (x, 190, zT+216), 5, 'fer_noir', n=8)
Pl = pivot('levier_soupape', (512, 190, zT+217), axe=(0, -1, 0), x=(1, 0, 0))
with pris(Pl):
    barre('Levier_soupape', (500, 190, zT+217), (660, 190, zT+217), 5.5, 'acier', n=8)
    Pw = Lot('Contrepoids'); Pw.rev([(8, 0), (24, 6), (26, 40), (18, 50), (6, 52)], (642, 190, zT+165), UZ, 'fonte', 16); Pw.rev([(27, 0), (27, 5)], (642, 190, zT+190), UZ, 'laiton_mat', 16); Pw.cyl((642, 190, zT+214), (642, 190, zT+217), 4, 'acier', 8); Pw.boite(636, 648, 184, 196, zT+212, zT+224, 'fer_noir'); Pw.fin()
# le pot d'échappement : crosse de fonte vers le ciel
tube([(540, 190, zT+156), (540, 190, zT+170), (470, 250, zT+210), (470, 250, zT+300)], 17, 'tole', 30)
# volant de décharge, monté sur une chaise devant le pot : se lit à 60 m et dit le métier
Vd = Lot('Volant_decharge'); vc = (500, 70, zT+232)
for t in np.arange(28)*2*math.pi/28: pass
Vd.tube([(vc[0]+108*math.cos(t), vc[1], vc[2]+108*math.sin(t)) for t in np.arange(32)*2*math.pi/32], 8.5, 'peinture_rouge', 6, True)
for t in np.arange(6)*math.pi/3+.35: Vd.cyl(vc, (vc[0]+106*math.cos(t), vc[1], vc[2]+106*math.sin(t)), 4.6, 'peinture_rouge', 6, False)
Vd.rev([(22, -10), (24, 0), (16, 12), (.2, 16)], vc, (0, -1, 0), 'laiton', 12); Vd.cyl(vc, (vc[0], 190, vc[2]), 7, 'acier_poli', 8)
for x in (470, 530): Vd.barreau((x, 130, zT+2), (vc[0], 130, vc[2]), 9, 9, 'fer_noir', UY)
Vd.boite(480, 520, 120, 140, vc[2]-14, vc[2]+14, 'fonte'); Vd.cyl((vc[0], 190, vc[2]), (540, 190, zT+190), 8, 'fonte', 8); Vd.fin()
tour('Pavillon', [(17, 0), (18, 10), (24, 30), (26, 36), (22, 36), (15, 16)], repere((470, 250, zT+295), UZ), 'cuivre', 20)
vapeur((470, 250, zT+345), (0, 0, 1), 1.6, .5, 2.4, 'vapeur', .18); vapeur((540, 190, zT+205), (.2, -.2, 1), .4, .15, 1.2, 'vapeur', .5)
def pose_repos2(t):
    pose_repos(t); tourner(Pl, z=2.2*max(0, math.sin(2*math.pi*t*3))**3)
cycle('repos', 6., pose_repos2)
# mât à girouette-clé
barre('Mat', (660, 280, zT), (660, 280, zT+290), 4.5, 'fer_noir'); G_ = Lot('Girouette'); G_.boite(610, 680, 278, 282, zT+262, zT+267, 'laiton_mat'); G_.rev([(8, -2), (8, 2)], (605, 280, zT+264), UY, 'laiton_mat', 10, False); [G_.boite(x, x+6, 278, 282, zT+252, zT+263, 'laiton_mat') for x in (660, 673)]; G_.fin()
ancre('accroche', (700, 100, 420), (1, 0, 0), sorte='lanterne')
# pied de tour, à hauteur d'yeux : relevé de la tournée, départ du câble, bouche de purge qui fume au ras du trottoir
compteur(Tf, -92, 150, .35, graine=21)
bouche_purge(Tf, 96, 24, 'mur', 1.0, .07)
Fu = Lot('Coffret_tour', Tf); Fu.bosse(60, 124, 130, 205, 9, 'fonte', 3); Fu.boite(66, 118, -12, -9, 196, 202, 'laiton_mat'); Fu.rev([(4, 0), (4, 3)], (110, -9, 168), -UY, 'laiton', 8); Fu.tube([(92, -6, 205), (92, -6, 330), (130, -6, 345), (158, -6, 345)], 2.6, 'fer_noir', 6); [Fu.boite(86, 98, -10, -2, z, z+5, 'fer_noir') for z in (232, 285)]; Fu.fin()
rapiecage(Tf, -70, 232, 56, 42, graine=31); rapiecage(Tf, 60, 56, 40, 28, 'brique', graine=14)
# coulures de tartre sous les brides et l'eau du chéneau
Co = Lot('Coulures'); [Co.boite(x-w, x+w, -.6, .2, z0, z1, 'cendre', '+y') for x, w, z0, z1 in ((-118, 5, 40, 128), (-112, 2.5, 20, 66), (118, 3, 0, 40))]
Co.Mx = Tf; Co.fin()

# ================================================================ A : L'AILE DU VANNIER (retrait 1,5 m)
XA0, XA1, YA, HA = -720., XH0, 150., 660.
Fa = AV(((XA0+XA1)/2, YA, 0)); la = XA1-XA0
p_ = baie_porte(-78, 'P3', imposte=44); f0 = baie(96, 90, 120, 170, 'arc'); f1 = baie(-100, 430, 90, 130, 'arc'); f2 = baie(60, 420, 150, 150, 'cintre')
mur(Fa, la, HA, [p_, f0, f1, f2], 'brique', 34, chants='gdh', relief=4)
porte(Fa, p_, 'fermee', 'peinture_verte', matricule='0174', graine=2, allumee=.9)
for i, b in enumerate((f0, f1, f2)): fenetre(Fa, b, (2, 3), graine=60+i, allumee=(.9, .5, 1)[i], usure=.25)
volets(Fa, f1, .72, graine=5, cote='g')
soubassement(Fa, la, 80, 8, 'pierre', [p_, f0], onglets='g')
bandeau(Fa, la, 340, 'pierre', 'larmier', [], 'g'); corniche(Fa, la, HA-40, 30, 54, 'brique', '')
mur(GA((XA0, (YA+1400)/2, 0)), 1400-YA, HA, [], 'brique', 34, chants='gdh', relief=0, arcs=None)        # mitoyen
terrasse(XA0+2, XA1+2, YA, 1400, HA+14, 56, sauf='d')
descente(Fa, -168, 10, HA-10, graine=4, y=-12)
applique(Fa, -155, 258, 'gaz', 70, 8, groupe='rue'); enseigne(Fa, 90, 292, 'ens_poste_0112', 92, 1) if False else None
boite_livrets(Fa, -158, 118, 4)
affiche(Fa, 100, 278, 'coup_veine', 58); affiche(Fa, 172, 156, 'cons_capot', 40)
compteur(Fa, -167, 178, .4, graine=8, detail=1) if False else None
banc_veine(Fa, 70, 150, True, 3)
# marches de porte et grattoir
Mr = Lot('Seuil_porte'); Mr.boite(-640, -548, YA-40, YA, 0, 9, 'pierre', '-z', col=True); Mr.fin()
# réservoir de condensat et ventilateur sur la terrasse
ventilateur((-440, 700, HA+10), 30, 80); souche((-520, 450, HA+10), 100, 50, 190, 3, graine=8, fumee=2)
reservoir((-520, 1320, HA+10), 250, 56, 90, 0, graine=2, detail=0)
# lucarne-hublot d'atelier : échelle de toit
echelle(Md, 0, 0, 1, 40) if False else None

# ================================================================ C : CHAMBRE DE PURGE (appentis venelle)
def appentis():
    mur(DR((640, 1150, 0)), 500, 400, [baie(-90, 150, 100, 130, 'arc'), baie(100, 40, 80, 200, 'droit', nu=False)], 'brique', 30, chants='gdh')
    mur(AV((510, 900, 0)), 260, 400, [baie(0, 160, 90, 120, 'arc')], 'brique', 30, chants='gd')
    mur(AR((510, 1400, 0)), 260, 400, [], 'brique', 30, chants='gd')
    T = DR((640, 1150, 0)); [fenetre(T, baie(-90, 150, 100, 130, 'arc'), (3, 3), graine=70, allumee=1., fond=False)]
    porte(T, baie(100, 40, 80, 200, 'droit', classe='P2', imposte=0), 'fermee', 'peinture_noire', graine=4, detail=1) if False else None
    Tr = Lot('Trappe_purge'); Tr.boite(1040, 1060, 0, 0, 0, 0, 'fer_noir') if False else None
    L = Lot('Toit_appentis')
    for i, y in enumerate(np.arange(890, 1410, 58)):
        L.boite(0, 280, -29, 29, 0, 5, 'tole_rouillee' if i in (2, 6) else 'zinc', T=base3((655, y, 396), (-1, 0, .22), (0, 0, 1)))
        L.boite(0, 280, -1.5, 1.5, 5, 9, 'zinc', T=base3((655, y+29, 396), (-1, 0, .22), (0, 0, 1)))
    L.boite(648, 660, 884, 1416, 388, 400, 'zinc'); L.col(380, 660, 900, 1400, 396, 420); L.fin()
    P = Lot('Porte_fer', T); P.bosse(50, 150, 40, 236, 6, 'tole', 1.5); P.boite(48, 152, -9, -1, 236, 246, 'fer_noir'); [P.boite(56, 144, -9, -5, z, z+5, 'fer_noir') for z in (70, 135, 200)]; P.rivets([(x, -9.5, z+2.5) for x in (60, 80, 120, 140) for z in (70, 135, 200)], -UY, 2.6, 'fonte'); P.boite(130, 138, -14, -6, 128, 150, 'laiton_mat'); P.fin()
appentis()
descente(DR((640, 1150, 0)), 232, 20, 390, graine=9, y=-10)
panneau('cons_purge_voisin', (643, 1010, 195), (1, 0, 0), 54)
bouche_purge(DR((640, 1150, 0)), -200, 22, 'mur', 1.4, .1)
faisceau(DR((640, 1150, 0)), 440, 330, (9., 6., 4.5), lyres=(), volants=(), x=-20, bouts=True, graine=3, detail=0)

# ================================================================ R : SALLE DES DETENDEURS, deux sheds
XR0, XR1, HR, YR = -720., 180., 500., 1890.
Rb = AR(((XR0+XR1)/2, YR, 0)); lr = XR1-XR0
pr_ = baie_porte(-200, 'P4', imposte=50); wr = [baie(x, 90, 110, 190, 'arc') for x in (60, 250, -390)]; wh = [baie(x, 355, 90, 90, 'rond') for x in (-200, 150)]
mur(Rb, lr, HR, [pr_]+wr+wh, 'brique', 34, chants='gdh')
porte(Rb, pr_, 'fermee', 'peinture_noire', matricule='0412', graine=6)
[fenetre(Rb, b, (2, 3), graine=80+i, allumee=.5, usure=.3) for i, b in enumerate(wr)]
[oeil_de_boeuf(Rb, b, graine=i, allumee=.7) for i, b in enumerate(wh)]
soubassement(Rb, lr, 80, 8, 'pierre', [pr_]+wr, onglets='g'); corniche(Rb, lr, HR-44, 26, 46, 'brique', '')
for x in (-420, -60, 330): pilastre(Rb, x, 0, HR-44, 44, 16)
condenseur(Rb, -325, 30, 450, n=3, r=11, pas=34, sail=40, graine=2, detail=0)
descente(Rb, 432, 10, HR-30, graine=11); affiche(Rb, 130, 170, 'coup_purges', 70)
compteur(Rb, -60, 160, .7, graine=3)
mur(GA((XR0, (1400+YR)/2, 0)), YR-1400, HR, [], 'brique', 34, chants='gdh', relief=0, arcs=None)
Re = DR((XR1, (1400+YR)/2, 0)); we = [baie(-130, 100, 100, 190, 'arc'), baie(120, 100, 100, 190, 'arc')]
mur(Re, YR-1400, HR, we, 'brique', 34, chants='gdh'); [fenetre(Re, b, (2, 3), graine=90+i, allumee=.8) for i, b in enumerate(we)]; pilastre(Re, 0, 0, HR-20, 44, 14)
sheds(XR0, XR1, 1400, YR, HR, n=2, h=190, allumee=.6, graine=4)
boite_col((-270, (1400+YR)/2, HR/2), (900, YR-1400, HR))
# Veine de départ sortant des détendeurs, le long du shed, vers le mitoyen
tube([(176, 1760, 300), (230, 1760, 300), (230, 1870, 300), (230, 1870, 10)], 12, 'tole', 30); bride((230, 1870, 90), (0, 0, 1), 12)
robinet((230, 1870, 160), (0, 0, 1), (1, 0, 0), 11, 'laiton')
# lanterneau-détente sur le shed : un silencieux qui souffle
tour('Silencieux', arrondir([(8, 0), (34, 10), (34, 60), (16, 72), (12, 110), (20, 116)], 2), repere((-200, 1580, 640), UZ), 'tole', 12); tube([(-200, 1580, 500), (-200, 1580, 645)], 13, 'tole'); vapeur((-200, 1580, 762), (0, 0, 1), 1., .3, 1.6, 'vapeur', .25)
# ================================================================ cour d'arrivée
garde_corps([(178, 1975, 0), (712, 1975, 0)], 230, 130, 'fer_noir', 'barreaux', main='fonte', col=True)
garde_corps([(716, 1972, 0), (716, 1405, 0)], 230, 130, 'fer_noir', 'barreaux', main='fonte', col=True)
panneau('prop_artere', (400, 1968, 150), (0, 1, 0), 50)
Pq = Lot('Plaque_cour'); Pq.boite(365, 435, 1972, 1978, 130, 172, 'fer_noir'); Pq.fin()
reverbere((690, 1900, 0), 340, (-1, 0, 0), 'filament', 100, 10)

# ================================================================ TOIT DE LA HALLE, rue : lumières, fusibles, plaques
# deux cheminées de la pompe et un faisceau de Veines au-dessus du berceau
bouquet_cheminees((-250, 1180, 985), (300, 240, 370), 18, graine=4, fumee=2)
tube([(XV-170, YC, 855), (XV-170, YC, 1090), (XV-170, 300, 1090), (XV-170, 300, 1180)], 15, 'tole', 40); tube([(XV-40, YC+120, 855), (XV-40, YC+120, 1110)], 12, 'tole')
bride((XV-170, 600, 1090), (0, 1, 0), 15)
tour('Chapeau_evacuation', [(15, 0), (30, 4), (.2, 22)], repere((XV-170, 300, 1180), UZ), 'zinc', 14)
tour('Chapeau_evacuation2', [(12, 0), (26, 4), (.2, 20)], repere((XV-40, YC+120, 1110), UZ), 'zinc', 14)
ventilateur((200, 450, 1040), 34, 90, d=(0, -1, 0))
# rue : deux appliques d'arche, cadre horaire des Purges, plaques
for s in (-1, 1): applique(Fh, s*292, 345, 'gaz', 75, 8, graine=s+2)
affiche(Fh, -292, 150, 'coup_purges', 70, graine=3); affiche(Fh, 292, 215, 'aff_trois_coups', 40, graine=5)
compteur(Fh, 300, 130, .55, graine=12)
boite_livrets(Fh, -290, 110, 6) if False else None
# poignée de sonnerie, boîte de la canne d'écoute
Bx = Lot('Boite_canne', Fh); Bx.bosse(-308, -268, 265, 310, 9, 'fonte', 3); Bx.cyl((-288, -10, 268), (-288, -10, 195), 1.6, 'acier', 6); Bx.rev([(3, 0), (10, 14)], (-288, -10, 195), -UZ, 'laiton', 12, False); Bx.fin()
purge(Fh, -320, 120, 40, graine=2, debit=.5) if False else None
chasse_roue((-708, 6, 0)); chasse_roue((712, -8, 0))
depot(XH0, XH1, -28, -2, 0, 3, 'cendre', 3)

# ================================================================ T0 : LA GRANDE POMPE A BALANCIER sur l'aile (le mouvement qu'on voit de la rue)
# condensats des pots de purge -> bâche -> chaudières : balancier à vapeur, toujours en marche, deux coups en dix secondes
balancier((-520, 236, HA+13), L_=148., h=300., angle=14., coups=.2, detail=0)
tube([(XH0+4, 172, 752), (-684, 172, 752), (-684, 232, 738)], 9, 'tole', 24); bride((-430, 172, 752), (1, 0, 0), 9); bride((-620, 172, 752), (1, 0, 0), 9)
robinet((-520, 172, 752), (1, 0, 0), (0, -1, 0), 8, 'peinture_noire')
Sb = Lot('Selles_balancier'); [Sb.boite(x-5, x+5, 164, 180, HA+12, 744, 'fer_noir') for x in (-662, -560, -470, -380)]; Sb.fin()
lampe((-520, 195, HA+90), 70, (1., .6, .28), 5., (0, .3, 1), 120, groupe='atelier')

# ================================================================ N : LA NICHE DE LA BACHE (venelle, entre la tour et l'appentis)
citerne((545, 785, 0), 86, 150, 118, 'tole', graine=11)
Ni = Lot('Niche_dalle'); Ni.boite(384, 712, 322, 890, .0, 2.5, 'plaque_sol', '-z'); [Ni.boite(384, 712, y-1, y+1, 2.5, 3.6, 'fer_noir') for y in (470, 620)]; Ni.fin()
# coursive de service contre le mur de la halle, échelle
Ck = Lot('Coursive_niche'); Ck.boite(380, 488, 330, 668, 338, 345, 'plaque_sol')
Ck.boite(482, 490, 330, 668, 326, 345, 'fer_noir'); Ck.rivets([(490.5, y, 335) for y in np.arange(345, 660, 45)], UX, 2.6, 'laiton_mat')
for y in (340, 500, 658):
    Ck.boite(380, 486, y-4, y+4, 328, 339, 'fonte'); Ck.barreau((382, y, 262), (470, y, 330), 7, 7, 'fonte', UY); Ck.boite(380, 386, y-7, y+7, 248, 340, 'fonte')
Ck.col(380, 488, 330, 668, 330, 345); Ck.fin()
garde_corps([(484, 334, 345), (484, 566, 345)], 100, 116, 'fer_noir', 'tube', main='laiton_mat', col=True)
echelle(pan((470, 612, 0), (1, 0, 0)), 0, 0, 345, larg=44., recul=28., crinoline=False)
# rampe de purge à hauteur de mandrin : trois robinets, trois manomètres
tube([(400, 336, 108), (400, 640, 108), (400, 700, 108), (400, 785, 140), (465, 785, 140)], 11, 'tole', 26)
for i, y in enumerate((385, 480, 575)):
    robinet((400, y, 108), (0, 1, 0), (1, 0, 0), 9, 'laiton' if i == 1 else 'peinture_noire')
    tube([(400, y+42, 108), (400, y+42, 176), (408, y+42, 176)], 3, 'cuivre', 5)
    cadr(base3((409, y+42, 176), (0, 1, 0), (1, 0, 0)), 14+3*(i % 2), 16, 15, (11., 7.5, 14.)[i])
    tube([(400, y, 99), (400, y, 4)], 5, 'cuivre')
tube([(545, 785, 118), (545, 785, 40), (660, 785, 40), (660, 892, 40)], 9, 'fonte', 20); robinet((610, 785, 40), (1, 0, 0), (0, 0, 1), 8, 'laiton')
boite_col((408, 500, 80), (50, 340, 160))
vapeur((405, 612, 20), (.6, 0, .4), .5, .1, .7, 'vapeur', .4); vapeur((402, 530, 6), (0, 0, -1), .5, .05, .5, 'goutte', .8)
# clôture de la niche sur la venelle, passage de 140 au milieu
garde_corps([(712, 328, 0), (712, 500, 0)], 112, 120, 'fer_noir', 'croix', main='laiton_mat', col=True)
garde_corps([(712, 640, 0), (712, 892, 0)], 112, 126, 'fer_noir', 'croix', main='laiton_mat', col=True)
applique(Md, -250, 268, 'gaz', 70, 7, graine=13)
affiche(Md, -60, 190, 'cons_capot', 40, graine=4)
# pied de l'appentis : pilastres et soubassement
Ta = DR((640, 1150, 0))
for x in (-236, 12): pilastre(Ta, x, 0, 372, 30, 13)
soubassement(Ta, 500, 34, 7, 'pierre', [baie(100, 40, 80, 200, 'droit', nu=False)], detail=1, onglets='')

# ================================================================ INTERIEUR : l'ossature et les Veines aux murs
def parois(Mx, x0, x1, pil, rampes, fen, graine):
    # cotes locales du mur : x le long, y = 36 nu intérieur (+y vers la salle)
    L = Lot('Lambris', Mx)
    L.boite(x0, x1, 36, 40, 0, 108, 'peinture_verte', '-z'); L.boite(x0, x1, 36, 44, 106, 114, 'laiton_mat'); L.boite(x0, x1, 36, 43, 500, 516, 'fer_noir')
    L.rivets([(x, 44, 110) for x in np.arange(x0+20, x1, 140)], UY, 2.4, 'bronze'); L.rivets([(x, 43.5, 508) for x in np.arange(x0+20, x1, 110)], UY, 3, 'fonte')
    for x in pil:
        L.boite(x-13, x+13, 36, 52, 0, 790, 'fonte', '-z'); L.boite(x-20, x+20, 36, 58, 0, 34, 'fer_noir', '-z'); L.boite(x-22, x+22, 36, 60, 762, 790, 'fer_noir')
        L.barreau((x, 52, 700), (x, 108, 788), 8, 8, 'fonte', UX); L.rivets([(x, 52.5, z) for z in np.arange(70, 740, 74)], UY, 3, 'laiton_mat')
    for x, z0, z1, l in fen:
        for u in (-l/2-4, 0, l/2+4): L.boite(x+u-3, x+u+3, 34, 40, z0-6, z1-(l/2 if u else 4), 'fer_noir')
        for z in (z0-6, z0+(z1-z0)*.36, z0+(z1-z0)*.68): L.boite(x-l/2-6, x+l/2+6, 34, 40, z-3, z+3, 'fer_noir')
        L.tube([V3((x+(l/2+4)*math.cos(t), 37, z1-l/2+(l/2+4)*math.sin(t))) for t in np.linspace(0, math.pi, 9)], 4.5, 'fer_noir', 5, bouts=False)
        L.boite(x-l/2-14, x+l/2+14, 36, 50, z0-16, z0-6, 'pierre')
    L.fin()
    for k, (z, rr, mat) in enumerate(rampes):
        pts = [Mx@V3((x0, 66, z)), Mx@V3((x1, 66, z))]; tube(pts, rr, mat)
        for x in pil[k % 2::2]: bride(Mx@V3((x+44, 66, z)), Mx.to_3x3()@UX, rr)
parois(Mg, -662, 520, (-540, -200, 160), ((420, 15, 'tole'), (470, 8, 'cuivre')), [(x, 640, 850, 110) for x in (-460, -40, 420)], 1)
parois(Md, -662, 662, (-300, -60, 310, 560), ((338, 13, 'tole'), (466, 17, 'tole')), [(x, 520, 770, 120) for x in (-200, 130, 470)], 2)
for y in (380, 1000): lampe((XV, y, 740), 60, (1., .66, .34), 7., (0, 0, 1), 150, groupe='atelier')

exporter(dict(titre='Poste de vannes des Trois-Marteaux', resume="L'Artère de 600 mm entre, se divise en Veines ; la grande vanne à volant de 2,4 m et son train 12/72 se visite derrière la grille", fiche='docs/energie/reseau-vapeur/vannes.md'), taille=(1440, 1980, 1440), tolerer=('Graduation', 'Aiguille', 'Aiguille_petite', 'Compteur_laiton', 'Compteur_encre', 'Compteur_email_blanc'))
