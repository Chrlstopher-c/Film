"""La Loge des Bras (VIL-INT-LOGE) : atelier de brides de la Fonderie, 16,6 x 19 x 23,4 m, rue des Rivets.
Corps : tour de détente (ouest), nef à trois sheds inégaux, annexe basse en retrait (est), aile arrière en appentis.
Vapeur : piquage sur la Veine (pied de la tour) -> détendeur -> cylindre -> volant -> échappement en colonne sur la tour -> toit ; purge au caniveau.
Effort : volant 3,2 m, 60 tr/min -> pignon 14 / roue 70, module 20 (entraxe 840) -> excentrique -> coulisseau de cisaille, 12 coups/min.
Pluie : sheds -> noues -> gouttières -> descentes à dauphin. Fumée : cheminée de 5 m sur la tour.
Volumes : tête de tour en encorbellement (19,5 m), nef à sheds, annexe de 9 m en retrait de 1,3 m sous une citerne sur pylône ; flancs à x ±795, fond à 1866 (corniches comprises dans l'emprise).
Emplacements tenus : Bras de forge à (±330, 560, 0), Ernestine à (0, 560, 390) sous son sommier, pince du syndicat sous le bout de la poutre : origine de pince_ouverte à (190, -140, 448)."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
from archi import _alea_
from machines import _jante, _rayons, _palier, _roue_dentee
demarrer('loge_des_bras', 'batiment')
import meca; _vis = meca.vis
meca.vis = lambda p, n, r=.3, mat='acier', tete='carree', rondelle=True: _vis(p, n, r, mat, tete, False)      # sans rondelle : invisible à 1 m, quatre mille triangles
_conduite = conduite
def conduite(*a, **k): k.setdefault('ecrous', False); return _conduite(*a, **k)      # joints par brides posées à la main, là où on les touche
F = pan((0, 0, 0)); BR = ('brique', .72); BR2 = ('brique', .5); FY = -UY
def pd(x, y, d, z=0.): return pan((x, y, z), d)
DR = lambda y, z=0., x=795.: pan((x, y, z), (1, 0, 0))     # façade est : x local = +Y
GA = lambda y, z=0., x=-795.: pan((x, y, z), (-1, 0, 0))   # façade ouest : x local = -Y
ARR = lambda z=0., y=1866., x=0.: pan((x, y, z), (0, 1, 0))
def bx(L, x0, x1, y0, y1, z0, z1, m, col=False, sans=''): L.boite(x0, x1, y0, y1, z0, z1, m, sans, col=col)
def fen(Mx, x, z, l, h, genre='arc', allumee=.25, g=0, petits=(2, 3), usure=.14, mur_=None):
    b = baie(x, z, l, h, genre); (mur_ if mur_ is not None else []).append(b); return b

# =============================================================== 1. LA NEF (x -470..470, y 0..1200, égout 1380)
EG = 1380.
# façade : linteau de poutre rivetée au-dessus de la baie ouverte de 9 x 5,4 m, puis mur percé
bf = [baie(-312, 706, 110, 180, 'arc'), baie(-148, 728, 74, 132, 'cintre'), baie(2, 690, 58, 58, 'rond'), baie(352, 710, 96, 170, 'arc'),
      baie(-210, 1012, 270, 300, 'cintre'), baie(150, 1060, 130, 215, 'arc'), baie(372, 1090, 70, 110, 'droit')]
mur(F, 940, EG-600, bf, BR, z=600, chants='', col=False, suie=None)
verriere(F, bf[4], carreau=(36, 48), allumee=.9, graine=4, usure=.1)
for i, b in enumerate(bf):
    if i == 4: continue
    if b['genre'] == 'rond': oeil_de_boeuf(F, b, graine=7, allumee=.9)
    else: fenetre(F, b, (2 + (i == 0), 3), allumee=(.9, .1, 0, .2, 0, .75, .1)[i], graine=20+i, usure=.2, detail=0)
volets(F, bf[3], .8, graine=5, cote='g'); fenetre_muree(F, baie(-20, 1250, 60, 90, 'arc'), graine=2) if False else None
bandeau(F, 940, 934, 'pierre', 'dents'); bandeau(F, 940, EG-44, 'pierre', 'larmier')
for x in (-458, 462): pilastre(F, x, 600, EG-10, l=44, sail=16, mat='brique')
pilastre(F, 265, 940, EG-10, l=34, sail=10, base='cul')
# linteau : caisson de tôle rivetée peint au minium, goussets et boulons
L = Lot('Linteau'); bx(L, -470, 470, -12, 36, 540, 600, 'peinture_rouge'); bx(L, -470, 470, -19, 40, 594, 603, 'fer_noir'); bx(L, -470, 470, -19, 40, 537, 546, 'fer_noir')
for x in np.arange(-420, 450, 104): bx(L, x-4, x+4, -17, -11, 545, 595, 'peinture_rouge')
L.couture((-462, -12.5, 551), (462, -12.5, 551), 17, 1.7, 'fer_noir'); L.couture((-462, -12.5, 589), (462, -12.5, 589), 17, 1.7, 'fer_noir'); L.fin()
# jambages de brique entre la baie et les corps voisins
L = Lot('Jambage')
for x0, x1 in ((-500, -450), (450, 500)): bx(L, x0, x1, -4, 44, 0, 540, BR, True); bx(L, x0-3, x1+3, -10, 46, 0, 62, 'pierre'); bx(L, x0-2, x1+2, -9, 45, 500, 540, 'pierre')
for z in (70, 150, 230, 310): bx(L, -452, -447, -6, 8, z, z+26, 'fonte'); bx(L, 447, 452, -6, 8, z+20, z+46, 'fonte')   # fers d'angle contre les chocs
L.fin()
for x, z in ((-432, 540), (-14, 540), (436, 540)): colonne((x, 16, 0), 540, 11, 'fonte', 2, 62, n=8)

# pignon en dents de scie : trois sheds inégaux, verrières à l'ouest, rampants de zinc à l'est
TOOTH = ((-470, -215, 270.), (-215, 245, 465.), (245, 470, 215.))
def zT(x0, x1, h, x): return EG+h*(x1-x)/(x1-x0)
for k, (x0, x1, h) in enumerate(TOOTH):
    for y0, y1, nom in ((0, 36, 'Pignon'), (1164, 1200, 'Pignon_ar')):
        L = Lot(nom); V = [(x0, y0, EG-4), (x1, y0, EG-4), (x0, y0, EG+h), (x0, y1, EG-4), (x1, y1, EG-4), (x0, y1, EG+h)]; L.add(BR, V, [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (2, 1, 4, 5)]); L.fin()
    # chaperon de zinc posé sur le rampant du pignon
    balayage('Chaperon', [V3((x0, 13, EG+h+2)), V3((x1+4, 13, EG+2))], [(-24, -3), (24, -3), (24, 6), (-24, 6)], 'zinc', haut=UZ)
    n = V3((h, 0, x1-x0)).normalized()
    # ferme de fer rivetée plaquée sur le pignon : entrait, arbalétrier, poinçons et contre-fiches
    L = Lot('Ferme_pignon'); w = x1-x0; zr = lambda u: EG+h*(1-u)-22; P3_ = lambda u, z: (x0+w*u, -3, z)
    L.barreau(P3_(.02, EG+8), P3_(.96, EG+8), 7, 14, 'peinture_rouge', UY); L.barreau(P3_(.02, zr(.02)), P3_(.9, zr(.9)), 7, 12, 'peinture_rouge', UY)
    nk = 3 if h > 300 else 2
    for q in range(nk):
        u, v = .02+q*.78/nk, .02+(q+1)*.78/nk
        L.barreau(P3_(v, EG+8), P3_(v, zr(v)), 6, 9, 'peinture_rouge', UY); L.barreau(P3_(u, zr(u)), P3_(v, EG+8), 5, 7, 'peinture_rouge', UY)
        for z in (EG+8, zr(v)): L.boulon((x0+w*v, -7, z), FY, 3.2, 'acier')
    L.fin()
    # couverture : feuilles à recouvrement entre joints debout, changées une à une
    L = Lot('Rampant'); g_ = np.random.default_rng(11+k); teintes = (('zinc', 'zinc', 'zinc', 'tole', 'tole_rouillee'), ('peinture_verte', 'peinture_verte', 'peinture_verte', 'zinc', 'tole_rouillee'), ('tole_rouillee', 'tole_rouillee', 'tole', 'zinc', 'peinture_verte'))[k]
    du = V3((x1-x0, 0, -h)); lr = du.length; du.normalize(); ys = np.linspace(30, 1170, 9)
    for ya, yb_ in zip(ys, ys[1:]):
        t = [0., g_.uniform(.26, .4), g_.uniform(.6, .74), 1.]
        for ta, tb in zip(t, t[1:]):
            qa, qb = V3((x0, ya, EG+h+1))+du*lr*ta+n*4.5*(ta > 0), V3((x0, ya, EG+h+1))+du*min(lr, lr*tb+9)+n*.5; dy = UY*(yb_-ya)
            L.add(str(g_.choice(teintes)), [qa, qb, qb+dy, qa+dy], [(0, 1, 2, 3)]); L.add('fer_noir', [qa, qa+dy, qa+dy-n*4, qa-n*4], [(0, 1, 2, 3)])
    for y in ys[1:-1]: L.barreau((x0, y, EG+h+5), (x1, y, EG+6), 8, 10, 'zinc', n)
    L.barreau((x0, 0, EG+h+5), (x0, 1200, EG+h+5), 16, 8, 'fer_noir', UZ); L.fin()
    # verrière verticale regardant l'ouest
    T = pan((x0, 600, EG), (-1, 0, 0)); Lm = Lot('Montant_shed', T)
    for u in np.linspace(-566, 566, 9): bx(Lm, u-5, u+5, -6, 8, 4, h-6, 'fer_noir')
    bx(Lm, -568, 568, -10, 12, -2, 14, 'fonte'); bx(Lm, -568, 568, -6, 8, h-16, h-2, 'fer_noir'); Lm.fin()
    L = Lot('Vitrage', T)
    rg = np.random.default_rng(40+k)
    for i in range(8):
        a, b = -566+i*141.5+4, -566+(i+1)*141.5-4
        for j in range(2):
            z0 = 14+j*(h-32)/2; z1 = 14+(j+1)*(h-32)/2-3
            m = 'vitre_sale' if rg.random() > .28 else (('lueur', .55) if rg.random() < .7 else 'tole_rouillee')
            bx(L, a, b, 1, 3, z0, z1, m)
    L.fin()
    Ls = Lot('Noue'); bx(Ls, x0-7, x0+9, -2, 1200, EG-8, EG+4, 'cuivre'); Ls.fin()
# rivets et oculus du pignon central
for x, z, r in ((-120, 1545, 40), (-330, 1470, 24)):
    L = Lot('Oculus'); L.rev([(r, -2), (r, 8), (r+9, 10), (r+11, 4), (r+11, -2)], (x, 0, z), FY, 'fonte', 18, False); L.rev([(r+.5, -1), (r*.1, -1)], (x, 0, z), FY, ('lueur', .7) if r > 30 else 'vitre_sale', 18, False)
    _rayons(L, V3((x, -4, z)), FY, 0, r, 6, 3, 3, 'fer_noir', .3); L.fin()
# =============================================================== 2. LA POUTRE-CAISSON (x = 190, 15 m, saillie 2,2 m, z 600..662)
XP = 190.
L = Lot('Poutre_caisson')
for s in (-1, 1): bx(L, XP+s*13-.8, XP+s*13+.8, -220, 1280, 602, 660, 'peinture_rouge')
bx(L, XP-20, XP+20, -220, 1280, 600, 602.6, 'peinture_rouge'); bx(L, XP-20, XP+20, -220, 1280, 659.4, 662.4, 'fer_noir')
bx(L, XP-15, XP+15, -222, -217, 601, 661, 'fer_noir')
for y in np.arange(-200, 900, 85): bx(L, XP-19, XP+19, y-1.2, y+1.2, 603, 659, 'peinture_rouge')
for s in (-1, 1):
    for z in (605.5, 655.5): L.couture((XP+s*14, -212, z), (XP+s*14, 900, z), 19, 1.6, 'fer_noir', (s, 0, 0), True)
    L.couture((XP+s*10, -212, 598.6), (XP+s*10, 880, 598.6), 16, 1.4, 'fer_noir', (0, 0, -1), True)
# points de frappe : acier mis à nu, minium écaillé autour
rg = np.random.default_rng(5)
for y, z, r in ((-188, 630, 13), (-70, 618, 9), (330, 606, 11), (505, 612, 14), (610, 640, 8)):
    for s in (-1, 1):
        L.rev([(r*1.55, -.2), (r*1.2, .25)], (XP+s*13.9, y, z), (s, 0, 0), 'tole_rouillee', 9); L.rev([(r, -.2), (r*.85, .7), (r*.2, .8)], (XP+s*13.9, y, z), (s, 0, 0), 'acier_poli', 11)
for y in (350, 520): L.rev([(12, -.2), (10, -.9)], (XP, y, 600), UZ, 'acier_poli', 11)
L.fin()
L = Lot('Sabot_poutre'); bx(L, XP-24, XP+24, -232, -210, 594, 668, 'fonte'); bx(L, XP-27, XP+27, -235, -228, 588, 674, 'fer_noir'); L.rev([(17, -2), (16, 3), (8, 4), (6, 7), (.5, 8)], (XP, -235, 631), FY, 'laiton_mat', 14)
for a in (-18, 18):
    for z in (600, 662): L.boulon((XP+a, -235, z), FY, 3.6, 'acier')
L.fin()
# étrier de fonte sous le bout : la platine de pince_ouverte s'y boulonne, sa poutrelle affleure le sabot, mors à 4,5 m
YE, ZE = -140., 448.
L = Lot('Etrier_pince')
bx(L, XP-19, XP+19, YE, YE+9, ZE+86, 601, 'fonte'); bx(L, XP-28, XP+28, YE-4, YE+44, 591, 601, 'fer_noir')
for s in (-1, 1):
    bx(L, XP+s*17-2, XP+s*17+2, YE+8, YE+16, ZE+86, 600, 'fer_noir'); L.barreau((XP+s*17, YE+10, ZE+96), (XP+s*17, YE+70, 599), 5, 7, 'fer_noir', UX)
    for y in (YE+4, YE+34): L.boulon((XP+s*24, y, 591), -UZ, 3.4, 'acier')
L.fin()
# manchon de brique où la poutre traverse la façade
L = Lot('Manchon'); bx(L, XP-42, XP-21, -26, 4, 603, 690, BR2); bx(L, XP+21, XP+42, -26, 4, 603, 690, BR2); bx(L, XP-42, XP+42, -28, 4, 664, 692, BR2); bx(L, XP-48, XP+48, -34, 4, 690, 701, 'pierre')
for x in (-34, 34): L.boulon((XP+x, -28, 678), FY, 3.2); L.boulon((XP+x, -26, 622), FY, 3.2)
L.fin()
# jambe de force et tirant qui tiennent la saillie, ancrés sur la façade
for s in (-1, 1): barre('Tirant_poutre', (XP+s*9, -205, 662), (XP+s*9, -2, 884), 3.4, 'fer_noir', n=8)
L = Lot('Ancrage'); bx(L, XP-13, XP+13, -5, 3, 866, 900, 'fer_noir'); bx(L, XP-13, XP+13, -212, -198, 660, 668, 'fer_noir'); [L.boulon((XP+a*9, -5, 883+b*12), FY, 2) for a in (-1, 1) for b in (-1, 1)]; L.fin()
colonne((XP, 300, 0), 600, 13, 'fonte', 4, 55, n=8); colonne((XP, 880, 0), 600, 13, 'fonte', 0, 40, n=8)
L = Lot('Sellette'); [bx(L, XP-23, XP+23, y-18, y+18, 594, 601, 'fonte') for y in (300, 880)]; L.fin()

# =============================================================== 3. TOUR DE DÉTENTE (x -830..-470, y 0..560, h 1840)
TX, TL, TH = -632.5, 325., 1960.
FT = pan((TX, 0, 0))
bt = [baie(-60, 230, 84, 120, 'arc'), baie(36, 1000, 96, 150, 'cintre'), baie(-78, 1270, 64, 118, 'arc'), baie(52, 1420, 120, 170, 'arc'), baie(-20, 1650, 56, 56, 'rond'), baie(68, 812, 58, 80, 'droit')]
mur(FT, TL, TH, bt, BR2, ep=36, chants='gd', col=False)
fenetre(FT, bt[0], (3, 3), allumee=.1, graine=1, usure=.3, detail=1); L = Lot('Grille_fenetre', FT); [bx(L, x-1.4, x+1.4, -7, -4, 228, 352, 'fer_noir') for x in range(-96, -20, 17)]; [bx(L, -104, -16, -7.5, 1, z, z+4, 'fer_noir') for z in (248, 326)]; L.fin()
for i, b in enumerate(bt[1:4]): fenetre(FT, b, (2, 3), allumee=(.8, 0, .15)[i], graine=31+i, usure=.25, detail=0)
oeil_de_boeuf(FT, bt[4], graine=3, allumee=0); fenetre(FT, bt[5], (2, 2), allumee=.9, graine=9, detail=0)
for x in (-143, 143): pilastre(FT, x, 0 if x < 0 else 900, 1780, l=40, sail=20, mat='brique', base=True if x < 0 else 'cul')
soubassement(FT, TL, 86, 7, 'pierre', onglets='g')
bandeau(FT, TL, 600, 'pierre', 'larmier'); bandeau(FT, TL, 1200, 'pierre', 'dents')
corniche(FT, TL, 1770, sail=34, h=72, genre='brique', onglets='gd', pas=70)
# flancs et arrière de la tour
G1 = pan((-795, 280, 0), (-1, 0, 0)); bg = [baie(60, 380, 80, 130, 'arc'), baie(-90, 760, 64, 110, 'arc'), baie(40, 1150, 80, 130, 'arc'), baie(-60, 1520, 90, 140, 'cintre')]
mur(G1, 560, TH, bg, BR, ep=36, chants='', col=True)
for i, b in enumerate(bg): fenetre(G1, b, (2, 3), allumee=.2, graine=50+i, detail=0, usure=.2)
for u in (-240, 0, 240): pilastre(G1, u, 0, 1780, l=40, sail=12)
corniche(G1, 560, 1770, sail=30, h=72, genre='brique', onglets='gd', pas=90, detail=0)
E1 = pan((-470, 280, 0), (1, 0, 0)); be = [baie(-90, 1650, 56, 90, 'arc'), baie(80, 1500, 60, 60, 'rond')]
mur(E1, 560, TH-EG+40, [baie(-80, 1650, 56, 90, 'arc'), baie(90, 1560, 66, 66, 'rond')], BR, z=EG-40, col=False, chants='')
fenetre(E1, baie(-80, 1650, 56, 90, 'arc'), (2, 2), allumee=0, graine=2, detail=0); oeil_de_boeuf(E1, baie(90, 1560, 66, 66, 'rond'), graine=8, allumee=.8)
corniche(E1, 560, 1770, sail=30, h=72, genre='brique', onglets='gd', pas=90, detail=0)
T1 = pan((TX, 560, 0), (0, 1, 0)); mur(T1, TL, TH-1150, [baie(0, 1560, 90, 130, 'arc')], BR, z=1150, col=False, chants=''); fenetre(T1, baie(0, 1560, 90, 130, 'arc'), (2, 3), allumee=0, detail=0)
corniche(T1, TL, 1770, sail=30, h=72, genre='brique', onglets='gd', pas=90, detail=0)
terrasse(-795, -470, 0, 560, TH-10, acrotere=40, mur_mat='brique', col=False)
L = Lot('Col_tour'); L.col(-795, -500, 0, 40, 0, TH); L.col(-795, -500, 40, 560, 0, TH); L.fin()
descente(G1, 150, 0, 1765, r=7, graine=21); gaine(G1, -170, 0, 700, 30, 16, graine=6); rapiecage(G1, -40, 540, 110, 80, 'tole_rouillee', graine=15)
# arrière bas de la tour (y 560..1200)
G2 = pan((-795, 880, 0), (-1, 0, 0)); b2 = [baie(-150, 120, 100, 210, 'arc'), baie(120, 420, 90, 140, 'arc'), baie(-80, 720, 70, 110, 'arc')]
mur(G2, 640, 1150, b2, BR, chants='', col=True, arcs=None, detail=0)
for i, b in enumerate(b2): fenetre(G2, b, (2, 3), allumee=.15, graine=60+i, detail=0)
for u in (-270, 270): pilastre(G2, u, 0, 1120, l=44, sail=12, orne='brique', table=False)
terrasse(-795, -470, 560, 1200, 1140, acrotere=50, col=False, sauf='av')
mur(pan((-470, 880, 0), (1, 0, 0)), 640, 320, [], BR, z=1120, col=False, chants='')

# =============================================================== 4. ANNEXE EST (x 470..830, y 0..700) : bas de 900, étage en retrait de 2,2 m
AX, AL, AY = 632.5, 325., 130.
FA = pan((AX, AY, 0))
mur(pan((500, 83, 0), (1, 0, 0)), 94, 900, [], BR, col=True, chants='')      # retour de la nef vers la courette
pb = baie_porte(52, 'P3', 'cintre'); ab = [pb, baie(-105, 160, 76, 100, 'arc'), baie(-80, 420, 100, 150, 'arc'), baie(86, 470, 64, 92, 'cintre'), baie(10, 700, 58, 58, 'rond'), baie(-112, 24, 80, 52, 'arc')]
mur(FA, AL, 900, ab, BR, chants='d', col=False)
porte(FA, pb, etat='fermee', mat='peinture_verte', matricule='LDB 4', graine=3, detail=1)
fenetre(FA, ab[1], (2, 3), allumee=.85, graine=11, detail=1); fenetre(FA, ab[2], (3, 4), allumee=.2, graine=12, detail=0); fenetre(FA, ab[3], (2, 3), allumee=.7, graine=13, detail=0); oeil_de_boeuf(FA, ab[4], graine=5, allumee=0); soupirail(FA, ab[5], lueur=.6, graine=2, vapeur_=False)
soubassement(FA, AL, 82, 7, 'pierre', baies=[pb, ab[5]], onglets='d')
for x in (-146, 146): pilastre(FA, x, 0, 860, l=34, sail=14)
bandeau(FA, AL, 362, 'pierre', 'larmier'); corniche(FA, AL, 838, sail=26, h=62, genre='brique', onglets='d', pas=60)
terrasse(470, 795, AY, 700, 890, acrotere=46, col=False, sauf='g')
L = Lot('Col_annexe'); L.col(500, 795, AY, 700, 0, 890); L.fin()
# pas d'étage : l'annexe s'arrête à 9 m, sous une citerne portée par son pylône ; la nef et la tour la dominent
garde_corps([(486, AY+14, 892), (781, AY+14, 892), (781, 690, 892)], 100, pas=190, genre='croix', col=False)
for y0, y1, h, z in ((AY, 700, 900, 0),):
    E = pan((795, (y0+y1)/2, z), (1, 0, 0)); w = y1-y0; bb = [baie(-w*.22, 130, 80, 130, 'arc'), baie(w*.24, 130 if h < 600 else 110, 70, 120, 'arc')]+([baie(-w*.1, 470, 90, 150, 'cintre'), baie(w*.28, 500, 60, 90, 'arc')] if h > 600 else [])
    mur(E, w, h, bb, BR, chants='', col=False)
    for i, b in enumerate(bb): fenetre(E, b, (2, 3), allumee=.2, graine=70+i+z, detail=0)
    pilastre(E, 0, 0, h-40, l=40, sail=12)
    corniche(E, w, h-62, sail=22, h=60, genre='brique', onglets='', pas=100, detail=0)

# flanc est de la nef : au-dessus de l'annexe, puis sur la cour (y 700..1200)
NE = pan((470, 600, 0), (1, 0, 0)); bn = [baie(-420, 1170, 60, 90, 'arc'), baie(-230, 1150, 90, 130, 'arc'), baie(-30, 1190, 56, 56, 'rond')]
mur(NE, 1200, 500, bn, BR, z=880, col=False, chants='')
for i, b in enumerate(bn[:2]): fenetre(NE, b, (2, 3), allumee=.3, graine=140+i, detail=0)
oeil_de_boeuf(NE, bn[2], graine=2, allumee=0)
CE = pan((470, 950, 0), (1, 0, 0)); bc = [baie_porte(-150, 'P3', 'cintre'), baie(80, 130, 110, 190, 'arc'), baie(-90, 420, 90, 140, 'arc'), baie(150, 520, 80, 120, 'arc'), baie(-140, 690, 70, 110, 'cintre')]
mur(CE, 500, 890, bc, BR2, col=True, chants='')
porte(CE, bc[0], etat='fermee', mat='tole_rouillee', graine=12, detail=0)
for i, b in enumerate(bc[1:]): fenetre(CE, b, (2, 3), allumee=(.9, 0, .5, 0)[i], graine=150+i, detail=0)
for u in (-240, 240): pilastre(CE, u, 0, 850, l=36, sail=12)
monte_charge(CE, 120, 0, 700, l=120, prof=90, periode=52, charge='caisses', niveaux=(380,), detail=0)
L = Lot('Cour_charbon'); g_ = np.random.default_rng(21)
for i in range(40):
    x = 500+abs(g_.normal(0, 90)); y = 1150-abs(g_.normal(0, 90)); h_ = max(4, 90-math.hypot(x-500, y-1150)*.4); a = g_.uniform(8, 20); L.boite(x-a, x+a, y-a, y+a, 0, h_*g_.uniform(.6, 1), 'charbon', '-z', T=None)
L.col(470, 640, 1040, 1200, 0, 70); L.fin()
garde_corps([(791, 694, 0), (791, 1206, 0)], 130, genre='barreaux', col=True)
# oriel de fonte sur la façade de la nef et caisson de ventilation
bow_fonte(F, 372, 1076, l=150, h=205, sail=74, graine=6, allumee=.9, dome=True, detail=0)
gaine_saillie(F, -416, 616, 1360, l=68, sail=56, souffle=False, graine=4, detail=0)

# =============================================================== 5. AILE ARRIÈRE (y 1200..1900, h 980) en appentis
BW = pan((0, 1866, 0), (0, 1, 0)); bw = [baie(x, z, l, h, g) for x, z, l, h, g in ((-640, 150, 110, 190, 'arc'), (-420, 320, 90, 130, 'arc'), (-170, 0, 200, 320, 'cintre'), (90, 200, 100, 170, 'arc'), (330, 200, 100, 170, 'arc'), (600, 90, 130, 240, 'arc'), (-640, 560, 90, 150, 'arc'), (-300, 600, 200, 220, 'cintre'), (60, 620, 90, 130, 'arc'), (380, 560, 110, 180, 'arc'), (640, 620, 80, 120, 'arc'))]
mur(BW, 1590, 980, bw, BR, chants='gd', col=True, arcs=None, detail=0)
for i, b in enumerate(bw):
    if i == 2:
        L = Lot('Porte_fond', BW); bx(L, b['x']-96, b['x']+96, 14, 22, 0, 316, 'tole_rouillee'); [bx(L, b['x']+u-3, b['x']+u+3, 10, 15, 0, 300, 'fer_noir') for u in (-88, -44, 0, 44, 88)]; [bx(L, b['x']-94, b['x']+94, 9, 15, z, z+8, 'fer_noir') for z in (30, 150, 270)]; L.fin()
    else: fenetre(BW, b, (1, 2), allumee=.2, graine=80+i, detail=0)
for x in (-768, -420, -40, 370, 768): pilastre(BW, x, 0, 940, l=44, sail=16, orne='brique', table=False)
corniche(BW, 1590, 920, sail=34, h=66, genre='brique', onglets='gd', pas=140, detail=0)
for s, y in ((-1, 1530), (1, 1530)):
    E = pan((s*795, y, 0), (s, 0, 0)); bb = [baie(-200, 200, 90, 160, 'arc'), baie(120, 200, 90, 160, 'arc'), baie(-40, 560, 100, 170, 'arc'), baie(230, 620, 70, 100, 'arc')]
    mur(E, 640, 980, bb, BR, chants='', col=True, arcs=None, detail=0)
    for i, b in enumerate(bb): fenetre(E, b, (2, 2), allumee=.15, graine=90+i+s, detail=0)
    for u in (-298, 298): pilastre(E, u, 0, 940, l=44, sail=14, orne='brique', table=False)
    corniche(E, 640, 920, sail=26, h=66, genre='brique', pas=160, detail=0)
pan_zinc(pan((0, 1866, 980), (0, 1, 0)), 1590, 700, pente=18, graine=4, usure=.14, debord=20, col=False)
for s in (-1, 1): L = Lot('Joue_appentis'); V = [(s*795, 1200, 980), (s*795, 1866, 980), (s*795, 1200, 1208), (s*769, 1200, 980), (s*769, 1866, 980), (s*769, 1200, 1208)]; L.add(BR, V, [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (2, 1, 4, 5)]); L.fin()
mur(pan((0, 1200, 0), (0, 1, 0)), 940, 440, [], BR, z=940, col=False, chants='')

# =============================================================== 6. INTÉRIEUR (x -500..500, y 36..900, plafond 690)
L = Lot('Sol_atelier'); bx(L, -500, 500, 0, 900, -6, .4, 'plaque_sol', True)
for x in range(-375, 500, 125): bx(L, x-.8, x+.8, 46, 898, .2, .7, 'tole_rouillee')
for y in (250, 470, 690): bx(L, -498, 498, y-.8, y+.8, .2, .7, 'tole_rouillee')
# caniveau devant le seuil, grille de fonte
bx(L, -448, 448, 4, 28, .2, 1, 'trou'); [bx(L, x, x+3, 4, 28, .6, 2.2, 'fonte') for x in np.arange(-446, 446, 14)]; bx(L, -450, 450, 0, 5, .2, 2.4, 'fonte'); bx(L, -450, 450, 27, 32, .2, 2.4, 'fonte')
# copeaux bleus et calamine au pied de la cisaille
rg = np.random.default_rng(3)
for i in range(90):
    x, y = rg.normal(-160, 34), rg.normal(330, 40); a = rg.uniform(0, 3.14)
    if 296 < y: L.barreau((x, y, .8), (x+math.cos(a)*rg.uniform(3, 11), y+math.sin(a)*rg.uniform(3, 11), 1.2), 1.8, .8, 'email_bleu' if i % 3 == 0 else 'acier')
L.fin()
for Mx, l in ((pan((-500, 468, 0), (1, 0, 0)), 864), (pan((500, 468, 0), (-1, 0, 0)), 864)):
    cloison(Mx, l, h=300, ep=12) if False else None
    L = Lot('Mur_int', Mx); bx(L, -432, 432, -2, 12, 0, 120, 'brique_vernissee'); bx(L, -432, 432, -3, 12, 120, 132, 'email_bleu'); bx(L, -432, 432, -1, 14, 132, 696, BR2)
    for u in (-420, -20, 400): bx(L, u-14, u+14, -9, 2, 0, 696, 'brique')
    L.col(-432, 432, -2, 30, 0, 696); L.fin()
FD = pan((0, 900, 0)); bd = [baie(-330, 250, 150, 210, 'cintre'), baie(30, 300, 110, 160, 'arc'), baie(345, 250, 150, 210, 'cintre')]
mur(FD, 1000, 696, bd, BR2, ep=36, chants='', col=True)
for i, b in enumerate(bd): fenetre(FD, b, (3, 4), allumee=(1., .3, .9)[i], graine=100+i, detail=0)
bandeau(FD, 1000, 130, 'pierre', 'plat')
voutains(-500, 500, 36, 900, 690, pas=166, fleche=16, poutre='fer_noir', h=20)
# colonnes tous les 4 m et sommiers
for x in (-470, 470):
    for y in (460, 850): colonne((x, y, 0), 680, 11, 'fonte', 2, 55, n=8)
poutre_i((-500, 850, 672), (500, 850, 672), 22, 14, 'fer_noir', 20); poutre_i((-500, 460, 672), (500, 460, 672), 22, 14, 'fer_noir', 20)
# sommier d'Ernestine : contre-platine à z 398 sur deux fers, pendue à quatre tirants
L = Lot('Sommier_Ernestine')
bx(L, -52, 52, 508, 612, 397, 408, 'fonte')
for y in (528, 592): bx(L, -110, 110, y-7, y+7, 408, 411, 'fer_noir'); bx(L, -110, 110, y-2, y+2, 411, 434, 'fer_noir'); bx(L, -110, 110, y-7, y+7, 434, 437, 'fer_noir')
for x in (-96, 96):
    for y in (528, 592): L.cyl((x, y, 405), (x, y, 690), 2.6, 'acier', 8); L.boulon((x, y, 406), -UZ, 5); bx(L, x-10, x+10, y-10, y+10, 684, 692, 'fer_noir')
for y in (528, 592): L.barreau((-96, y, 437), (96, y, 672), 5, 2, 'fer_noir', UY)
for x in (-44, 44):
    for y in (516, 604): L.boulon((x, y, 397), -UZ, 3.6)
L.fin()
# Veine d'Ernestine et flexible de liaison, le long du sommier
conduite([(-500, 640, 470), (-130, 640, 470), (-55, 612, 440), (-36, 590, 410)], 4, 'cuivre', coude=18); [bride((x, 640, 470), UX, 4, n=4) for x in (-420, -260)]
# tringles des boîtes d'esprit : descendent du plafond au-dessus des postes, renvois d'équerre
L = Lot('Tringles')
for x, y in ((-330, 700), (330, 700), (0, 650)):
    for dx in (-12, 12):
        L.cyl((x+dx, y, 692), (x+dx, y, 560 if x else 520), 1.2, 'acier_poli', 6); L.rev([(3.4, -3), (3.4, 3)], (x+dx, y, 680), UZ, 'laiton', 8)
    bx(L, x-17, x+17, y-3, y+3, 556 if x else 516, 566 if x else 526, 'laiton')
L.fin()

# =============================================================== 7. LA CISAILLE À VAPEUR
AXX, AXZ = -240., 190.
C = Lot('Volant_cisaille'); o = V3((AXX, 72, AXZ))
_jante(C, o, FY, 160, 24, 21, 'fonte', 40); _rayons(C, o, FY, 24, 141, 6, 13, 8, 'peinture_rouge'); C.rev([(30, -17), (30, 17)], o, FY, 'fonte', 16); C.rev([(160.6, -3), (160.6, 3)], o, FY, 'acier_poli', 40, False)
for q in (-12.6, 12.6): C.rev([(150, -.8), (152, .8)], o+FY*q, FY, 'laiton_mat', 40, False)
C.boite(AXX-9, AXX+9, 54, 62, AXZ-9, AXZ+24, 'acier'); C.cyl((AXX, 58, AXZ+15), (AXX, 122, AXZ+15), 4.4, 'acier_poli', 10); C.cyl((AXX, 70, AXZ), (AXX, 212, AXZ), 6.5, 'acier_poli', 10)
for t in np.arange(6)*math.pi/3: C.boulon(o+FY*17+V3((22*math.cos(t), 0, 22*math.sin(t))), FY, 2.2, 'acier')
pv = anime(C.fin(), F, (AXX, 72, AXZ), (0, -1, 0), 'tourne', 1.0, nom='volant')
# bielle à cadre et piston : la tige ne fait que glisser
C = Lot('Cadre_bielle'); yb = 112
for u in (-8.5, 8.5): bx(C, AXX+u-2.5, AXX+u+2.5, yb-6, yb+6, AXZ-24, AXZ+24, 'acier_poli')
for q in (-22, 22): bx(C, AXX-11, AXX+11, yb-7, yb+7, AXZ+q-3, AXZ+q+3, 'acier')
C.cyl((AXX-9, yb, AXZ), (AXX-108, yb, AXZ), 3.8, 'acier_poli', 10); C.cyl((AXX+9, yb, AXZ), (AXX+48, yb, AXZ), 3.4, 'acier_poli', 8); bx(C, AXX-68, AXX-48, yb-8, yb+8, AXZ-7, AXZ+7, 'bronze')
anime(C.fin(), F, (AXX, yb, AXZ), (1, 0, 0), 'glisse', 1.0, 15, .5, nom='bielle')
# cylindre Ø 180, course 300, tiroir de bronze
C = Lot('Cylindre')
a = V3((AXX-108, yb, AXZ)); d = -UX
C.rev([(9, 0), (16, 2), (16, 7), (12.5, 8), (12.5, 66), (16, 67), (16, 73), (7, 77)], a, d, 'fonte', 20)
for k in (18, 37, 56): C.rev([(13.4, k-1.6), (13.4, k+1.6)], a, d, 'laiton', 20, False)
for t in np.arange(8)*math.pi/4: C.boulon(a+d*7+V3((0, math.cos(t), math.sin(t)))*14.6, d, 1.5, 'acier')
C.rev([(6, -8), (6, 1)], a, d, 'laiton', 10); bx(C, -424, -372, yb-9, yb+9, AXZ+11, AXZ+30, 'bronze'); C.cyl((-418, yb, AXZ+30), (-418, yb, AXZ+52), 3.4, 'cuivre', 8)
bx(C, -421, -355, yb-19, yb+19, 2, 40, 'brique', True); bx(C, -424, -352, yb-21, yb+21, 40, 46, 'fonte'); [bx(C, x-6, x+6, yb-12, yb+12, 45, AXZ-13, 'fonte') for x in (-408, -372)]
for q in (-11, 11): bx(C, AXX-92, AXX-30, yb-5, yb+5, AXZ+q-1.6, AXZ+q+1.6, 'acier_poli') if False else None
bx(C, AXX-78, AXX-38, yb-6, yb+6, AXZ-15, AXZ-9, 'fonte'); bx(C, AXX-64, AXX-52, yb-6, yb+6, 14, AXZ-14, 'fonte'); bx(C, AXX-76, AXX-40, yb-12, yb+12, 2, 16, 'fonte')
C.fin()
# bâti : massif, paliers de l'arbre du volant
C = Lot('Massif')
bx(C, AXX-92, AXX+66, 128, 214, 0, 40, 'pierre', True); bx(C, AXX-96, AXX+70, 126, 216, 38, 45, 'fonte')
for y in (134, 204):
    for s in (-1, 1): C.barreau((AXX+s*52, y, 44), (AXX+s*11, y, AXZ-13), 13, 11, 'fonte', UY)
    bx(C, AXX-22, AXX+22, y-6, y+6, AXZ-22, AXZ-9, 'fonte'); _palier(C, (AXX, y, AXZ), -UY, 7.5, 0)
for x in (AXX-84, AXX+58):
    for y in (134, 208): C.boulon((x, y, 45), UZ, 4.2, 'acier')
C.fin()
# pignon 14 et roue 70, module 20 : entraxe 840
m = 2.; ang = math.radians(30); A2 = (AXX+84*math.cos(ang), 166, AXZ+84*math.sin(ang)); ph2 = ang+math.pi+math.pi/70+(ang-0.)*14/70
_roue_dentee('pignon14', F, (AXX, 166, AXZ), (0, -1, 0), m, 14, 11., 'acier', 1.0, phase=0., x=UX)
_roue_dentee('roue70', F, A2, (0, -1, 0), m, 70, 9., 'laiton_mat', -.2, phase=ph2, x=UX, bras=6)
XR, ZR = A2[0], A2[2]
C = Lot('Arbre_excentrique'); C.cyl((XR, 150, ZR), (XR, 262, ZR), 5.5, 'acier_poli', 10)
C.rev([(14, -9), (14, 9)], (XR+3, 226, ZR), -UY, 'bronze', 20); C.boulon((XR+9, 216, ZR+5), -UY, 2); C.boulon((XR-4, 216, ZR-6), -UY, 2)
anime(C.fin(), F, (XR, 226, ZR), (0, -1, 0), 'tourne', -.2, nom='excentrique')
C = Lot('Coulisseau'); y = 226
for q in (-17, 17): bx(C, XR-22, XR+22, y-8, y+8, ZR+q-3.5, ZR+q+3.5, 'acier')
for u in (-20.5, 20.5): bx(C, XR+u-3, XR+u+3, y-8, y+8, ZR-20, ZR+20, 'acier')
bx(C, XR-13, XR+13, y-7, y+7, 110, ZR-19, 'fer_noir'); bx(C, XR-32, XR+32, y-8, y+16, 106, 120, 'fonte'); bx(C, XR-30, XR+30, y+9, y+14, 97, 112, 'acier_poli')
for u in (-24, -8, 8, 24): C.boulon((XR+u, y+16, 114), UY, 2.2, 'acier')
anime(C.fin(), F, (XR, y, ZR), (0, 0, 1), 'glisse', .2, 3, .5, nom='coulisseau')
# bâti en col de cygne : table, lame fixe, guides, paliers de l'arbre excentrique
C = Lot('Bati_cisaille')
bx(C, XR-62, XR+62, 206, 292, 0, 58, 'fonte', True); bx(C, XR-70, XR+70, 200, 298, 0, 10, 'fonte'); bx(C, XR-44, XR+44, 216, 248, 58, 89, 'fonte', True); bx(C, XR-32, XR+32, 235, 244, 87, 94, 'acier_poli')
bx(C, XR-68, XR+68, 246, 298, 86, 92, 'acier', True)      # table d'appui des brides
for s in (-1, 1):
    u = XR+s*47; bx(C, u-9, u+9, 250, 288, 55, ZR+26, 'fonte', True); bx(C, u-12, u+12, 196, 252, 150, 186, 'fonte'); bx(C, min(XR+s*14, u), max(XR+s*14, u), 214, 240, 158, 178, 'bronze')
    for z in (70, 130, 204, 240): C.boulon((u, 248, z), -UY, 2.8, 'acier')
bx(C, XR-56, XR+56, 250, 286, ZR+20, ZR+38, 'fonte'); _palier(C, (XR, 256, ZR), -UY, 7, 0); bx(C, XR-12, XR+12, 250, 262, ZR-12, ZR+24, 'fonte')
# goupille d'embrayage et son levier à boule de laiton
C.cyl((XR+58, 270, 120), (XR+92, 290, 164), 2.2, 'acier', 8); C.rev([(1, -6), (5.5, -3), (6, 2), (1, 6)], (XR+94, 291, 167), UZ, 'laiton', 10); C.rev([(4, -3), (4, 3)], (XR+58, 270, 120), UY, 'bronze', 8)
C.fin()
# brides coupées (une pile à droite de la table), graisseurs
C = Lot('Brides_coupees')
def anneau(c, r, ep, mat='acier'): C.rev([(r*.45, 0), (r, 0), (r, ep), (r*.45, ep), (r*.45, 0)], c, UZ, mat, 14, False)
for i in range(7): anneau((-52+(i % 2)*3, 280-(i % 3)*4, i*5.0), 17, 5, 'acier' if i % 3 else 'tole_rouillee')
anneau((-78, 318, .5), 17, 5, 'email_bleu'); anneau((XR+30, 270, 92), 16, 5)
bx(C, -26, 2, 262, 298, 0, 2, 'fonte'); C.fin()
boite_col((AXX, 82, 180), (322, 66, 360)); boite_col((-345, 112, 105), (180, 54, 210)); boite_col((AXX-5, 171, 110), (175, 96, 220))
# courroie de frein : bande de cotte de mailles sur la jante, levier à contrepoids
L = Lot('Frein'); P = [V3((AXX+162*math.cos(t), 72, AXZ+162*math.sin(t))) for t in np.linspace(math.radians(100), math.radians(172), 14)]; L.tube(P, 3.2, 'mailles', 6, bouts=True); L.barreau(P[-1], (-430, 72, 118), 4, 3, 'fer_noir', UY); L.cyl((-430, 46, 118), (-430, 92, 118), 2.6, 'acier', 8); L.barreau((-430, 50, 118), (-394, 40, 112), 5, 3, 'fer_noir', UY); L.rev([(8, -9), (10, 0), (8, 9)], (-394, 40, 108), UZ, 'fonte', 10); bx(L, -440, -420, 84, 104, 0, 126, 'fonte'); L.fin()
# vapeur : Veine -> vanne -> détendeur -> manomètre -> tiroir ; échappement vers la tour
conduite([(-482, 190, 0), (-482, 190, 262), (-418, 190, 262), (-418, yb, 262), (-418, yb, AXZ+50)], 4, 'cuivre', coude=12)
robinet((-482, 190, 112), UZ, (1, -.3, 0), 4.5); robinet((-450, 190, 262), UX, -UZ, 4.5, 'bronze')
L = Lot('Detendeur'); L.rev([(4.5, -14), (8, -12), (8, -8), (13, -4), (13, 5), (8, 9), (8, 15), (4.5, 16)], (-482, 190, 190), UZ, 'laiton', 16); L.rev([(8, 0), (8, 14), (4, 17), (2, 24)], (-471, 190, 190), UX, 'laiton', 10); L.fin()
for z in (40, 236): bride((-482, 190, z), UZ, 4, n=4)
barre('Raccord_det', (-482, 190, 196), (-464, 158, 196), 2.4, 'cuivre', n=8)
cadran(repere((-466, 158, 196), (1, 0, 0)), 9, 12, 10, 7.4, animer=(.05, 1.7)); conduite([(-482, 190, 214), (-476, 172, 206), (-470, 162, 196)], .9, 'cuivre')
plaque_id((-499, 250, 176), UX, [('DÉTENDEUR', 4), ('10 bar > 6 bar', 3), ('FERMER AVANT LA COUPE', 2.6)], 52, 22)
conduite([(-412, 122, AXZ+22), (-446, 150, AXZ+60), (-488, 150, 300), (-520, 120, 330)], 5.6, 'fer_noir', coude=14)
conduite([(-418, yb, AXZ-14), (-440, 60, 60), (-430, 24, 14), (-430, 20, 3)], 1.5, 'cuivre', coude=6)
vapeur((-430, 18, 6), (.4, -.2, .9), .6, .08, .7, rythme=.9); vapeur((-418, 108, AXZ+56), (0, -.3, 1), .35, .06, .8, rythme=2)
L = Lot('Calcaire'); [L.rev([(r, 0), (r*.3, .5)], (-430+dx, 22+dy, 2.2), UZ, 'email_blanc', 9) for r, dx, dy in ((9, 0, 0), (5, 11, 5), (4, -9, -3))]; L.fin()

# =============================================================== 8. MOBILIER, CLÉS, COURSIVE INTÉRIEURE
RD = pan((500, 468, 0), (-1, 0, 0))     # mur est vu de l'atelier : x local = -(y - 468)
banc_veine(dec(RD, y=-6), 250, 170)
rayonnage(dec(RD, y=-6), -250, 190, 230, 5, 44, graine=4)
boite_col((470, 218, 45), (60, 180, 90)); boite_col((472, 718, 115), (56, 196, 230))
# râtelier de clés carrées de 9
L = Lot('Ratelier_cles', RD); bx(L, -84, 56, -6, -1, 92, 168, 'peinture_noire'); bx(L, -88, 60, -9, -1, 166, 172, 'laiton'); bx(L, -88, 60, -9, -1, 88, 94, 'laiton')
for i, u in enumerate(range(-70, 50, 17)):
    L.cyl((u, -6, 156), (u, -14, 156), 1.4, 'laiton', 6)
    if i == 4: continue
    L.cyl((u, -12, 154), (u, -12, 124), 1.3, 'acier', 6); L.boite(u-3.4, u+3.4, -15, -9, 115, 125, 'acier_poli'); L.boite(u-7, u+7, -13.4, -10.6, 152, 156, 'bronze')
L.fin()
plaque_id(RD@V3((-14, -8, 78)), (-1, 0, 0), [('CLÉ CARRÉE 9', 5), ('40 TOURS, 30 HEURES', 3.6)], 76, 17)
ancre('interaction', RD@V3((-14, -60, 120)), (1, 0, 0), action='cles')
# tableau de fusibles, compteur intérieur
# établi à lames de rechange contre le mur ouest
W1 = pan((-500, 468, 0), (1, 0, 0))
L = Lot('Etabli_lames', W1); bx(L, 100, 300, -62, -4, 80, 86, 'acier', True); [bx(L, u-4, u+4, v-4, v+4, 0, 80, 'fer_noir') for u in (106, 294) for v in (-58, -10)]; bx(L, 104, 296, -56, -12, 24, 28, 'tole')
for i, u in enumerate((120, 186, 250)): bx(L, u-28, u+28, -48+i*4, -36+i*4, 86, 89+i, 'acier_poli'); [L.boulon((u+a, -42+i*4, 89+i), UZ, 2, 'fer_noir') for a in (-18, 18)]
L.rev([(10, 0), (11, 18), (8, 22), (3, 24), (2, 36)], (270, -20, 86), UZ, 'laiton', 12); L.rev([(16, 28), (18, 46), (12, 48)], (130, -34, 0), UZ, 'fer_noir', 12)
L.fin()
# mur du fond : plats d'acier de 100 x 16 en attente, chevalet, conduite de vapeur à lyre, panneau de consignes
L = Lot('Plats_attente'); g_ = np.random.default_rng(8)
for i in range(9):
    x = -215+i*13+g_.uniform(-3, 3); L.barreau((x, 866-g_.uniform(0, 14), 0), (x+g_.uniform(-6, 6), 896, g_.uniform(230, 300)), 10, 1.6, 'acier' if i % 3 else 'tole_rouillee', UY)
bx(L, -232, -90, 884, 898, 148, 160, 'fer_noir'); L.col(-232, -90, 840, 898, 0, 200)
for x in (150, 330): [L.barreau((x+a*34, 860, 0), (x, 860, 72), 6, 5, 'fer_noir', UY) for a in (-1, 1)]
bx(L, 130, 350, 853, 867, 70, 78, 'fer_noir', True)
for i in range(4): bx(L, 138+i*9, 346-i*7, 840+i*2, 880+i*2, 78+i*3.6, 81+i*3.6, 'acier' if i % 2 else 'acier_poli')
L.fin()
conduite([(-498, 892, 556), (-120, 892, 556), (-120, 892, 610), (-40, 892, 610), (-40, 892, 556), (498, 892, 556)], 7, 'cuivre', coude=14)
[collier((x, 892, 556), UX, 8.6, 'laiton') for x in (-430, -200, 60, 250, 430)]
L = Lot('Ferrures_conduite'); [bx(L, x-3, x+3, 888, 902, 544, 550, 'fer_noir') for x in (-430, -200, 60, 250, 430)]; L.fin()
affiche(FD, 190, 150, 'cons_capot', 74, graine=4, y=0); affiche(FD, 440, 140, 'aff_cle', 44, graine=6, y=0)
# lampes d'atelier
for x, y, z, p in ((60, 250, 690, 420), (-250, 420, 690, 380), (330, 700, 690, 260)): suspension((x, y, z), chute=z-440, puissance=p, portee=10)
lampe((-190, 110, 340), 150, (1.0, .42, .16), 5, groupe='atelier')
# ancres de l'atelier
ancre('poste', (-330, 560, 0), (0, -1, 0), metier='bras_de_forge'); ancre('poste', (330, 560, 0), (0, -1, 0), metier='bras_de_forge'); ancre('poste', (0, 560, 397), (0, -1, 0), metier='bras_de_forge')
ancre('interaction', (XP, 270, 120), (0, -1, 0), action='frapper_poutre')
L = Lot('Frappe_colonne'); L.rev([(11, -16), (15, -13), (15, 13), (11, 16)], (XP, 300, 122), UZ, 'acier_poli', 14, False); L.rev([(11, -22), (17, -19), (11, -16)], (XP, 300, 122), UZ, 'laiton_mat', 14, False); L.cyl((XP+7, 296, 146), (XP+24, 284, 146), 1.6, 'fer_noir', 6); L.cyl((XP+24, 284, 148), (XP+24, 284, 108), 2.2, 'acier', 8); L.rev([(3, -5), (5, 0), (3, 5)], (XP+24, 284, 105), UZ, 'fonte', 8); L.fin()
ancre('porte', (220, 0, 0), (0, -1, 0), classe='P4', largeur=390, vers='interieur')
for i, (x, y, l) in enumerate(((220, -60, 'b'), (260, 150, 'a,c'), (250, 430, 'b,d'), (100, 760, 'c'))): ancre('chemin', (x, y, 0), id='abcd'[i], liens=l)

# chariot à brides sur galets, bac de trempe et palan chargé, à droite du passage
L = Lot('Chariot_brides')
bx(L, 318, 424, 40, 180, 34, 44, 'fer_noir')
for x in (322, 420):
    for y in (58, 162): L.rev([(4, -5), (17, -5), (19, -2), (19, 5), (4, 5)], (x, y, 18.4), UX, 'fonte', 14)
for y in (58, 162): L.cyl((316, y, 19), (426, y, 19), 3, 'acier', 8)
[bx(L, x-4, x+4, y-6, y+6, 17, 35, 'fonte') for x in (332, 410) for y in (58, 162)]
for y in (44, 176): L.barreau((320, y, 42), (320, y, 104), 5, 5, 'fer_noir', UX); L.barreau((422, y, 42), (422, y, 104), 5, 5, 'fer_noir', UX); L.cyl((320, y, 102), (422, y, 102), 2.6, 'laiton_mat', 8)
for x, y, n in ((346, 76, 6), (394, 84, 4), (350, 132, 3), (392, 140, 8)):
    for i in range(n): L.rev([(9, 0), (22, 0), (22, 6), (9, 6), (9, 0)], (x+(i % 3)*1.6, y-(i % 2)*2, 44+i*6.2), UZ, 'tole_rouillee' if (i+n) % 4 == 0 else 'acier', 7, False)
L.fin()
L = Lot('Bac_trempe'); x, y = 340, 268
for a, b, c, d in ((-40, -34, -34, 34), (34, 40, -34, 34), (-34, 34, -34, -28), (-34, 34, 28, 34)): bx(L, x+a, x+b, y+c, y+d, 0, 74, 'fonte')
bx(L, x-34, x+34, y-28, y+28, 0, 60, 'vitre_sale'); [bx(L, x-42, x+42, y-36, y-33, z, z+6, 'fer_noir') for z in (16, 56)]
for i in range(4): L.boulon((x-30+i*20, y-36, 59), FY, 2.4, 'acier')
L.cyl((x-20, y-6, 56), (x-30, y-30, 118), 1.8, 'fer_noir', 6); L.cyl((x+10, y+4, 56), (x+28, y-26, 112), 1.8, 'fer_noir', 6)
L.fin()
vapeur((x, y, 80), (0, 0, 1), .5, .18, .5, 'vapeur', .3)
L = Lot('Palan_brides')
bx(L, 250, 455, 104, 116, 676, 692, 'fer_noir'); bx(L, 350, 380, 98, 122, 650, 678, 'fonte')
L.tube([(365, 110, 652), (365, 110, 330)], 1.6, 'acier', 6); L.rev([(12, -5), (8, 0), (12, 5)], (365, 110, 470), UY, 'fonte', 12)
L.rev([(3, 0), (6, -8), (3, -16)], (365, 110, 330), UZ, 'laiton', 8)
for a in (-1, 1): L.cyl((365, 110, 316), (365+a*20, 110, 270), 1.3, 'acier', 6)
for i in range(6): L.rev([(12, 0), (30, 0), (30, 7.6), (12, 7.6), (12, 0)], (365, 110, 228+i*7.4), UZ, 'tole_rouillee' if i % 3 == 1 else 'acier', 11, False)
L.cyl((365, 110, 228), (365, 110, 272), 3, 'fer_noir', 8)
L.rev([(1, -4), (26, -4), (26, 1), (1, 1)], (365, 110, 228), UZ, 'fer_noir', 12, False)
L.fin()
boite_col((372, 110, 55), (116, 156, 110)); boite_col((340, 268, 40), (84, 72, 80))

# gabarits de brides accrochés par diamètre : au fond et au mur des clés
def gabarits(L, o, u, d, places):
    for du, z, r in places:
        c = V3(o)+V3(u)*du+UZ*z
        L.rev([(r*.62, 0), (r, 0), (r, 4), (r*.62, 4), (r*.62, 0)], c, d, 'tole_rouillee' if int(r) % 3 == 0 else 'acier', 6, False)
        L.cyl(c+UZ*(r*.8+5), c+UZ*(r*.8+5)+V3(d)*(-3)+UZ*0, 1.6, 'fer_noir', 5); L.cyl(c+UZ*(r*.6)+V3(d)*2, c+UZ*(r*.8+5)+V3(d)*2, 1.2, 'fer_noir', 5)
L = Lot('Gabarits')
for z0, n in ((400, 3), (322, 3)):
    bx(L, 100, 256, 894, 901, z0+38, z0+44, 'fer_noir')
    gabarits(L, (0, 894, 0), UX, -UY, [(122+i*55, z0, 17+((i*2+z0) % 4)*2.6) for i in range(n)])
bx(L, 494, 501, 292, 640, 296, 303, 'fer_noir')
gabarits(L, (494, 0, 0), UY, -UX, [(318+i*59, 262, 16+(i*5 % 4)*3.4) for i in range(6)])
L.fin()

# =============================================================== 9. FAÇADE : coursive, pince, tuyaux, plaques, lumière
coursive(F, 700, 960, sail=90, x=-40, pas=170, gc='tube', bouts='gd')
L = Lot('Lien_coursive'); [bx(L, x-4, x+4, -93, 2, 949, 955, 'fer_noir') for x in (-386, -40, 306)]; L.fin()
# la bride ratée, coupée de travers, au droit d'Ernestine
L = Lot('Bride_ratee'); L.rev([(8, 0), (19, 0), (19, 6), (8, 6), (8, 0)], (8, -48, 961), (.1, 0, 1), 'tole_rouillee', 14, False); L.barreau((-8, -62, 968), (26, -36, 968), 3, 1, 'acier_poli', UZ); L.fin()
L = Lot('Tasseau_bride'); bx(L, -17, 33, -1, 3, 1036, 1060, 'fer_noir'); L.fin()
plaque_id((8, -1.05, 1048), -UY, [('BRIDE 0732', 4), ('NE PAS JETER', 4.4)], 46, 16)
echelle(pan((330, -2, 960)), 0, 0, 420, crinoline=False) if False else None
# faisceau de la Veine et gaine de condensat le long de la façade haute
porte_conduites(F, 930, z=904, lyres=(-190,), vannes=(300,), purges=(410,), gaz=False, graine=3)
# accroche de la pince du syndicat : platine saine à (-560, 0, 640), renfort scellé derrière elle
ancre('accroche', (XP, YE-.5, ZE), (0, -1, 0), sorte='pince')
# colonne d'échappement et descente sur la tour, cheminée de la tour
echappement(FT, -132, 300, TH+40, r=15, sail=30, graine=2)
conduite([(-520, 120, 330), (-600, 60, 330), (-720, -6, 330), (-782, -30, 330)], 5.6, 'fer_noir', coude=20)
descente(FT, 148, 0, 1765, r=7, graine=5); descente(FA, 136, 0, 835, r=6, graine=2); descente(F, 440, 620, 1372, r=6, graine=9, dauphin=False, cuvette=True)
conduite([(470, -12, 622), (490, -12, 600), (497, -10, 560), (497, -10, 30), (497, -28, 8)], 5, 'zinc', coude=10)
# piquage sur la Veine au pied de la tour
L = Lot('Veine_rue', FT)
L.cyl((20, -16, 0), (20, -16, 186), 6, 'cuivre', 12); L.cyl((20, -16, 186), (20, 2, 204), 6, 'cuivre', 12)
for z in (24, 160): L.rev([(10, -3), (10, 3)], (20, -16, z), UZ, 'fonte', 12); [L.boulon((20+a*7.6, -16-7.6*abs(a), z+3), UZ, 1.6) for a in (-1, 0, 1)]
for z in (8, 126): bx(L, 10, 30, -18, 1, z+40, z+46, 'fer_noir')
L.fin(); robinet((TX+20, -16, 98), UZ, -UY, 6.5); barre('Raccord_cadran', (TX+20, -16, 136), (TX+44, -16, 136), 2.2, 'cuivre', n=8)
cadran(repere((TX+44, -18, 136), -UY), 9, 16, 12, 10, animer=(.04, 2.1)); conduite([(TX+20, -16, 130), (TX+32, -16, 136), (TX+42, -10, 136)], 1.2, 'cuivre')
affiche(FT, 98, 150, 'prop_veine', 46, graine=1); affiche(FT, 96, 200, 'aff_cle', 46, graine=3)
compteur(FT, -30, 140, .63, graine=4); bouche_purge(FT, 62, 20, debit=.9, rythme=.11)
rapiecage(FT, -110, 430, 90, 66, 'tole_rouillee', graine=4); rapiecage(FT, -18, 690, 66, 92, 'brique', graine=8); rapiecage(FA, 110, 290, 56, 44, 'fer_blanc', graine=2); rapiecage(F, -372, 1150, 70, 92, 'brique', graine=5)
applique(FT, 112, 290, 'col', 90, 8)
# annexe : livrets, boîte à fusibles, affiche, applique, enseigne, banc de rue
boite_livrets(FA, -30, 120, graine=2); affiche(FA, 134, 168, 'aff_nuit', 34, graine=5, y=-12)
applique(FA, -30, 288, 'gaz', 80, 8)
affiche(FA, -92, 290, 'rec_grosse_cle', 78, graine=2)
plaque_id((AX+44, AY-6, 262), -UY, [('ATELIER DE BRIDES', 6.4), ('LA FONDERIE', 5), ('4-B', 6)], 96, 30)
gaine(FA, 122, 372, 830, 24, 13, graine=3)
chasse_roue((-478, -22, 0)); chasse_roue((478, -22, 0)); chasse_roue((773, 106, 0))
# conduites de rue le long des jambages
for x, m, r, yc in ((-462, 'fer_noir', 4.4, -14), (466, 'cuivre', 3, -7)):
    conduite([(x, yc, 0), (x, yc, 516), (x-6, yc-6, 560), (x-6, -4, 596)], r, m, coude=12); [collier((x, yc, z), UZ, r+1.2, 'laiton') for z in (64, 196, 344, 470)]
# fers à lanternes et câbles sur la façade
L = Lot('Lanterne_pot'); L.barreau((-476, -2, 420), (-476, -46, 440), 3, 3, 'fer_noir'); L.fin(); lanterne((-476, -46, 438), chaine=16, puissance=70, portee=8)
L = Lot('Lanterne_pot_est'); L.barreau((476, -2, 420), (476, -46, 440), 3, 3, 'fer_noir'); L.fin(); lanterne((476, -46, 438), chaine=16, puissance=60, portee=7)

# =============================================================== 10. TOITS : boîtes d'esprit, treuil, cheminée, citerne, ventilateur
xT0, xT1, hT = TOOTH[1][0], TOOTH[1][1], TOOTH[1][2]
HB = 120.
for i, (x, y) in enumerate(((-188, 12), (-72, 12), (50, 12), (168, 12))):
    z = zT(xT0, xT1, hT, x); zb = z+HB+(i % 2)*46
    L = Lot('Boite_socle'); [L.cyl((x+a, y+b, zT(xT0, xT1, hT, x+a)-6), (x+a, y+b, zb), 2.4, 'fer_noir', 6) for a in (-17, 17) for b in (-11, 11)]; bx(L, x-26, x+26, y-19, y+19, zb, zb+4, 'fer_noir')
    for a in (-1, 1): L.barreau((x-17*a, y-11, z+8), (x+17*a, y-11, zb-4), 2.6, 2, 'fer_noir', UY)
    bx(L, x-19, x+19, y-13, y-9, z+HB*.5, z+HB*.5+4, 'fer_noir')
    pass
    bx(L, x-22, x+22, y-15, y+15, zb+4, zb+32, 'laiton'); bx(L, x-25, x+25, y-18, y+18, zb+32, zb+36, 'laiton_mat'); L.add('laiton_mat', [(x-25, y-18, zb+36), (x+25, y-18, zb+36), (x+25, y+18, zb+36), (x-25, y+18, zb+36), (x-12, y, zb+48), (x+12, y, zb+48)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)])
    L.rev([(9, -.5), (10, 2), (8, 3)], (x-7, y-15, zb+19), FY, 'bronze', 14); L.rev([(8, 0), (.5, .2)], (x-7, y-14.8, zb+19), FY, ('lueur', .7), 14)
    for a in (-19, 19):
        for b in (8, 27): L.boulon((x+a, y-15, zb+b), FY, 1.4, 'acier')
    L.cyl((x+10, y, zb+44), (x+10, y, zb+66), 3.4, 'cuivre', 8); L.rev([(7, 0), (.5, 5)], (x+10, y, zb+66), UZ, 'cuivre', 8)
    bx(L, x+6, x+19, y-17, y-15, zb+9, zb+29, 'email_blanc')
    for a in (-1, 1):
        for k in range(5): bx(L, x+a*(27+k*5.5)-1, x+a*(27+k*5.5)+1, y-17, y+17, zb+2, zb+42, 'cuivre')
        L.cyl((x+a*22, y, zb+20), (x+a*49, y, zb+20), 2.2, 'cuivre', 6)
    L.fin()
    Lp = Lot('Balancier_boite'); Lp.barreau((x+12.5, y-18, zb+27), (x+12.5, y-18, zb+12), 1.2, 1, 'fer_noir', UY); Lp.rev([(3.4, -1), (3.4, 1)], (x+12.5, y-18, zb+12), FY, 'acier_poli', 10); anime(Lp.fin(), F, (x+12.5, y-18, zb+27), (0, -1, 0), 'bat', 2.5, .28, i*.23, nom='balancier_%d' % i)
    vapeur((x+10, y, zb+74), (.1, 0, 1), .3, .1, .5, 'vapeur', .6+.13*i)
# tringles : une paire par boîte, descendues devant le pignon, renvoyées à la traverse puis menées dans la nef
L = Lot('Tringles_facade')
for i, x in enumerate((-188, -72, 50, 168)):
    for k, dx in enumerate((-6, 6)):
        xf = 38+(i*2+k)*6.4; zr = 1318+(i*2+k)*3.4; zh = zT(xT0, xT1, hT, x)+HB+(i % 2)*46
        P = [V3((x+dx, -9, zh)), V3((x+dx, -16, zr)), V3((xf, -16, zr)), V3((xf, -16, 800))]
        for a, b in zip(P, P[1:]): L.cyl(a, b, 2.3, 'laiton', 5, False)
        for q in P[1:3]: L.rev([(4, -2), (4, 2)], q, FY, 'laiton', 8)
for x in (-188, -72, 50, 168): bx(L, x-13, x+13, -20, 14, zT(xT0, xT1, hT, x)+40, zT(xT0, xT1, hT, x)+46, 'fer_noir')
for z in (830, 900, 990, 1100, 1220, 1300): bx(L, 30, 90, -20, 1, z, z+6, 'fer_noir')
bx(L, 30, 90, -13, -1, 808, 1330, 'peinture_noire'); bx(L, 32, 92, -28, 4, 770, 808, 'fonte'); bx(L, 28, 96, -34, 4, 808, 815, 'laiton_mat')
for x in (38, 86): L.boulon((x, -28, 789), FY, 3, 'acier')
L.fin()
# tête de la tour : caisson de fer riveté en encorbellement, ouïes, consoles
L = Lot('Tete_tour')
x0, x1, y0, y1, z0, z1 = -806, -448, -76, 420, 1806, 1952
bx(L, x0, x1, y0, y1, z0, z1, 'tole')
for z in (z0, z1-10): bx(L, x0-2, x1+6, y0-6, y1+4, z, z+12, 'fer_noir')
for x in np.linspace(x0+5, x1-5, 5): bx(L, x-5, x+5, y0-4, y0+2, z0, z1, 'fer_noir'); L.couture((x, y0-3.6, z0+18), (x, y0-3.6, z1-18), 40, 1.8, 'acier', FY, True)
for x in np.linspace(x0+52, x1-52, 4):
    for k in range(6): bx(L, x-30, x+30, y0-5, y0+1, z0+30+k*16, z0+38+k*16, 'trou' if k % 2 else 'cuivre')
for x in (-794, -705, -590, -482):
    L.barreau((x, -2, z0-104), (x, y0+8, z0-4), 14, 10, 'fonte', UX); L.barreau((x, -2, z0-6), (x, y0+4, z0-6), 12, 10, 'fonte', UZ); bx(L, x-9, x+9, -8, 2, z0-118, z0-92, 'fonte')
L.fin()
# colonne de détente : la bouteille riveté adossée à la tour, ses deux manomètres et sa soupape
DX_, DY_ = -722., -66.
L = Lot('Bouteille_detente'); o = V3((DX_, DY_, 640))
L.rev([(4, -52), (28, -42), (48, -20), (56, 0), (56, 500), (48, 520), (28, 542), (10, 550)], o, UZ, 'tole_rouillee', 20)
for z in (2, 128, 252, 376, 494): L.rev([(56, z-7), (60, z-5), (60, z+5), (56, z+7)], o, UZ, 'fer_noir', 20, False)
for z in (64, 440):
    for t in np.linspace(math.radians(200), math.radians(340), 8): L.boulon(o+V3((56*math.cos(t), 56*math.sin(t), z)), V3((math.cos(t), math.sin(t), 0)), 2.4, 'acier')
for z in (40, 440):
    for s in (-1, 1): L.barreau((DX_+s*42, -2, 640+z-80), (DX_+s*42, DY_+14, 640+z-8), 9, 9, 'fer_noir', UX); bx(L, DX_+s*42-7, DX_+s*42+7, DY_, 1, 640+z-8, 640+z+8, 'fer_noir')
L.cyl(o+UZ*546, o+UZ*584, 8, 'laiton', 10); L.rev([(8, 0), (17, 8), (17, 26), (7, 34), (3, 46)], o+UZ*580, UZ, 'laiton', 14); L.barreau(o+UZ*622, o+V3((48, -6, 612)), 3, 2, 'fer_noir', UZ); L.rev([(3, -7), (9, 0), (3, 7)], o+V3((50, -6, 610)), UZ, 'fonte', 10)
L.fin()
for z, r_, v in ((960, 24, 1.7), (805, 15, 2.3)): cadran(repere((DX_, DY_-54.5, z), -UY), r_, 16, 12, 10, animer=(.04, v))
vapeur((DX_, DY_, 1275), (.1, -.3, 1), .8, .18, 1.0, 'vapeur', .25)
conduite([(TX+20, -16, 200), (TX+20, -16, 380), (DX_, DY_, 450), (DX_, DY_, 596)], 9, 'cuivre', coude=22)
conduite([(DX_+50, DY_, 900), (-640, DY_, 900), (-640, -20, 904), (-466, -20, 904)], 9, 'cuivre', coude=18)
for q in ((DX_, DY_, 560), (-600, -20, 904)): bride(q, UZ if q[2] < 700 else UX, 9, n=6)

# cheminée de 5 m sur la tour, haubanée
haute_cheminee((-734, 390, TH-8), h=398, r0=52, r1=38, socle=110, n=14, echelle_=True, graine=3, detail=0)
for tx, ty in ((-792, 560), (-486, 540)): barre('Hauban', (tx, ty, TH+28), (-734, 390, TH+330), .9, 'fer_noir', n=5)
vapeur((-734, 390, TH+400), (.15, 0, 1), 1.4, .5, 1.1, 'fumee')
# treuil au sommet de la tour : potence, tambour denté, câble et charge pendue devant la façade
L = Lot('Potence_treuil')
XT = -560.
for x in (XT-22, XT+22): bx(L, x-4, x+4, -150, 190, TH+78, TH+90, 'fer_noir'); L.barreau((x, 180, TH-6), (x, 20, TH+78), 7, 6, 'fer_noir', UY); bx(L, x-5, x+5, 8, 24, TH-6, TH+80, 'fer_noir'); bx(L, x-5, x+5, 170, 188, TH-6, TH+80, 'fer_noir')
for y in (-144, 90, 182): bx(L, XT-26, XT+26, y-4, y+4, TH+78, TH+86, 'fer_noir')
L.rev([(16, -5), (16, -3), (10, 0), (16, 3), (16, 5)], (XT, -140, TH+104), UX, 'fonte', 16); L.cyl((XT-24, -140, TH+104), (XT+24, -140, TH+104), 3, 'acier_poli', 8)
for x in (XT-22, XT+22): bx(L, x-4, x+4, -150, -130, TH+88, TH+108, 'fonte'); bx(L, x-4, x+4, 110, 150, TH+88, TH+138, 'fonte')
L.tube([(XT, 112, TH+150), (XT, -140, TH+120), (XT, -154, TH+104), (XT, -156, TH-162)], 1.3, 'acier', 6)
L.barreau((XT-22, 6, TH+10), (XT-22, -136, TH+80), 6, 5, 'fer_noir', UY); L.barreau((XT+22, 6, TH+10), (XT+22, -136, TH+80), 6, 5, 'fer_noir', UY)
L.fin()
L = Lot('Tambour_treuil'); L.rev([(17, -16), (17, 16)], (XT, 130, TH+132), UX, 'fonte', 18); [L.rev([(27, -2.4), (27, 2.4)], (XT+s*16, 130, TH+132), UX, 'fer_noir', 18) for s in (-1, 1)]; L.cyl((XT-48, 130, TH+132), (XT+30, 130, TH+132), 4, 'acier_poli', 8)
anime(L.fin(), F, (XT, 130, TH+132), (1, 0, 0), 'tourne', .12, nom='tambour')
_roue_dentee('pignon_treuil', F, (XT-44, 130, TH+132), (-1, 0, 0), 2., 16, 8., 'acier', -.36, phase=0., x=UY)
a_ = math.radians(125); P3 = V3((XT-44, 130, TH+132))+(UY*math.cos(a_)+V3((-1, 0, 0)).cross(UY)*math.sin(a_))*64
_roue_dentee('pignon_moteur', F, P3, (-1, 0, 0), 2., 48, 6., 'laiton_mat', .12, phase=a_+math.pi+math.pi/48+a_*16/48, x=UY)
L = Lot('Palier_treuil'); L.cyl((XT-52, P3.y, P3.z), (XT-20, P3.y, P3.z), 4, 'acier_poli', 8); bx(L, XT-30, XT-20, P3.y-10, P3.y+10, TH-6, P3.z+10, 'fonte'); L.fin()
L = Lot('Charge'); L.rev([(2, 0), (7, 5), (7, 14), (2, 18)], (XT, -156, TH-168), UZ, 'fer_noir', 10); L.tube([(XT+9*math.sin(t), -156, TH-176-9*math.cos(t)) for t in np.linspace(-1.6, 2.6, 9)], 2, 'acier', 6, bouts=True)
for i in range(4): L.rev([(14, 0), (32, 0), (32, 8), (14, 8), (14, 0)], (XT, -156, TH-226+i*7.9), UZ, 'tole_rouillee' if i % 2 else 'acier', 16, False)
for t in (0, 2.1, 4.2): L.cyl((XT+28*math.cos(t), -156+28*math.sin(t), TH-199), (XT, -156, TH-188), .9, 'acier', 5)
L.cyl((XT, -156, TH-192), (XT, -156, TH-160), 2.6, 'acier', 6); L.fin()
# citerne de l'annexe sur pylône croisillonné, ventilateur à sa gauche, descente d'eau jusqu'à la terrasse
CX, CY = 655, 262
citerne((CX, CY, 890), 112, 180, 300, graine=4)
L = Lot('Pylone_citerne')
Q = [(-76, -76), (76, -76), (76, 76), (-76, 76)]
for i in range(4):
    (a, b), (c, d) = Q[i], Q[(i+1) % 4]
    for z0, z1 in ((892, 1038), (1038, 1186)):
        L.barreau((CX+a, CY+b, z0), (CX+c, CY+d, z1), 4, 3, 'fer_noir', UZ); L.barreau((CX+c, CY+d, z0), (CX+a, CY+b, z1), 4, 3, 'fer_noir', UZ)
    for z in (1038, 1188): L.barreau((CX+a, CY+b, z), (CX+c, CY+d, z), 7, 6, 'fer_noir', UZ)
L.fin()
conduite([(CX-40, CY, 1180), (CX-40, CY, 930), (484, CY, 930), (484, AY+14, 930), (484, AY+14, 892)], 6, 'zinc', coude=18)
ventilateur((540, 470, 890), 44, 110, (0, -1, 0), 1.6)
bouquet_cheminees((600, 1150, 1150), (300, 390, 250), 17, graine=4, fumee=1)
L = Lot('Socle_bouquet'); bx(L, 470, 720, 1090, 1210, 940, 1152, BR); bx(L, 462, 728, 1082, 1218, 1148, 1162, 'pierre'); L.fin()
souche((-650, 900, 1135), 130, 64, 150, 3, graine=2, fumee=1)
reservoir((-260, 1500, 1075), 280, 70, 190, lacet=0, graine=6, detail=0)
depot(-470, -230, 0, 24, EG+2, 4, 'neige', 3) if False else None
exporter(dict(titre='La Loge des Bras', resume='Atelier de brides de la Fonderie, où le syndicat des Bras se réunit sous sa poutre', fiche='docs/ville/interieurs/loge-des-bras.md'), taille=(1660, 0, 2340), tolerer=('Graduation',))   # graduations : peintes sur l'émail du cadran
