"""Atelier du greffeur (SOI-MEC ; BES-CHI), rue des Chandeliers de Fer, façade vers la rue (-Y). 14,4 x 19,8 x 14,4 m.
Cinq corps : T la tour des pièces gagées (machine à volant au pied, tête en tôle en saillie, potence de levage qui hisse une jambe),
H l'atelier à pignon (vitrine aux mains en éventail, compteur à tambours, intérieur visitable 8 x 7 x 3,2 m),
W le cabinet des comptes en retrait (oriel de fonte, bâche des condensats), C la cour et la chaufferie à haute cheminée, R la réserve à sheds sur la rue des Cornues.
Vapeur : chaufferie -> faisceau sur le dos de l'atelier -> machine à volant (T) et autoclave (H) -> colonne d'échappement sur la venelle.
Effort : volant -> courroie -> arbre du treuil -> potence de la tour. Eau : gouttières -> descentes."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi
demarrer('greffeur', 'batiment')
_mur = mur
def mur(*a, **k): return _mur(*a, **{'pas': 300., 'detail': 0, **k})
I = Matrix()

XT0, XT1 = -720., -400.          # tour
XH0, XH1 = -400., 480.           # atelier
XW0, XW1 = 480., 720.            # cabinet des comptes
HH, FL = 600., 230.              # égout et flèche de l'atelier
XI0, XI1, YI0, YI1, HI = -364., 444., 36., 736., 320.

def eclairer(M, b, k, petits=(3, 3), allumee=.6, usure=.14):
    fenetre(M, b, petits, graine=k, allumee=allumee, usure=usure, detail=0)

# =========================================================== les gestes : mains, bras, jambe
def doigts(L, T, s=1.0, pli=.25, mat='laiton'):
    """main mécanique dressée : poignet en (0,0,0), doigts vers +Z, paume vers -Y. T : matrice"""
    def P(x, y, z): return tuple(T@V3((x*s, y*s, z*s)))
    L.rev([(3.6*s, -1*s), (4.2*s, 1*s), (3.2*s, 3*s)], P(0, 0, 0), T.to_3x3()@UZ, 'laiton_mat', 8)
    L.cyl(P(0, 0, 2), P(0, 0, 6), 2.4*s, 'acier', 6)
    V = [(x, y, z) for x, y, z in ((-4, -1.6, 6), (4, -1.6, 6), (5.4, -1.6, 14), (-5.4, -1.6, 14), (-4, 1.6, 6), (4, 1.6, 6), (5.4, 1.6, 14), (-5.4, 1.6, 14))]
    L.add(mat, [P(*v) for v in V], [(0,1,2,3), (5,4,7,6), (1,5,6,2), (4,0,3,7), (3,2,6,7), (0,4,5,1)])
    for i, (dx, lg) in enumerate(((-4.1, 9.4), (-1.4, 11.4), (1.4, 10.8), (4.1, 8.4))):
        x, y, z, a = dx, 0., 14., 0.
        for j in range(3):
            h = lg*(.45, .32, .26)[j]; a += pli*(.5+.5*j)*(1+.2*((i+j) % 2))
            ny, nz = y-math.sin(a)*h, z+math.cos(a)*h
            L.cyl(P(x, y, z), P(x*(1.05 if j == 0 else 1), ny, nz), (1.15-.18*j)*s, mat if j < 2 else 'acier', 5, False)
            L.cyl(P(x-1.3, y, z), P(x+1.3, y, z), .75*s, 'bronze', 5)
            y, z = ny, nz
        L.cyl(P(x, y, z), P(x, y-.3, z+1.2), .75*s, 'acier_poli', 5)
    a = P(-4.6, 0, 8); b = P(-8.6, -1.4, 13); c = P(-9.4, -3.4-pli*3, 17.6)
    L.cyl(a, b, 1.5*s, mat, 6, False); L.cyl(b, c, 1.1*s, mat, 5); L.cyl(P(-8.6, -2.8, 13), P(-8.6, 0, 13), .9*s, 'bronze', 5)

def membre(L, pts, r=(9., 7., 5.), mat='laiton_mat', pied=False):
    """bras ou jambe en un seul tenant : segments, rotules, vérin, emboîture à vis"""
    a, b, c = [V3(p) for p in pts]
    L.cyl(a, b, r[0], mat, 8, r2=r[1]); L.cyl(b, c, r[1], 'fer_noir', 8, r2=r[2])
    for p, rr in ((a, r[0]*1.2), (b, r[1]*1.25), (c, r[2]*1.2)): L.rev([(rr*.6, -rr*.7), (rr, -rr*.3), (rr, rr*.3), (rr*.6, rr*.7)], p, V3((1, 0, 0)), 'bronze', 10)
    q = UY*-r[0]*1.1
    L.cyl(a.lerp(b, .15)+q, a.lerp(b, .8)+q, 2.4, 'acier', 6); L.cyl(a.lerp(b, .55)+q, b.lerp(c, .3)+q, 1.3, 'acier_poli', 5)
    L.rev([(r[0]*1.35, -2), (r[0]*1.35, 3), (r[0], 5)], a, a-b, 'cuivre', 10)
    for t in np.arange(0, math.tau, math.tau/6): L.boulon(a+(a-b).normalized()*4+V3((math.cos(t), math.sin(t), 0))*r[0]*1.1, (a-b).normalized(), 1.4)

def etiquette(L, p, w=8., h=5.):
    x, y, z = p; L.boite(x-w/2, x+w/2, y-.4, y+.4, z-h, z, 'email_blanc'); L.cyl((x, y, z), (x, y, z+3), .25, 'fer_noir', 4, False)
    L.boite(x-w/2+1.5, x+w/2-1.5, y-.7, y-.3, z-h+1.4, z-h+2.2, 'encre', '+y')

# =========================================================== sol
S = Lot('Trottoir'); S.boite(XT0, XW1, -60, 1976, -8, .2, 'pave', '-z', col=True); S.fin()
sol_carreau(XI0, XI1, YI0, YI1, .5, 'carreau_ciment', 'pierre', graine=8, usure=.08)

# =========================================================== H. L'ATELIER : façade à vitrine
MH = pan(((XH0+XH1)/2, 0, 0)); cx = (XH0+XH1)/2
VX, VL = -120., 372.                                                     # vitrine
DX = 300.                                                                # porte
bV = baie(VX-cx, 66, VL, 232, 'arc', 34, verre='verre')
bP = baie_porte(DX-cx, 'P3', 'arc', fleche=16)
bF1 = baie(-285-cx, 390, 92, 150, 'arc', 16); bF2 = baie(305-cx, 390, 108, 156, 'cintre'); bF3 = baie(-170-cx, 402, 56, 100, 'droit')
mur(MH, XH1-XH0, HH, [bV, bP, bF1, bF2, bF3], 'brique', 36, 'brique_vernissee', detail=1, relief=4.5, pas=220.)
for k, b in enumerate((bF1, bF2, bF3)): eclairer(MH, b, 31+k, (3, 4) if k < 2 else (2, 3), (.9, .1, .9)[k], .16)
porte(MH, bP, 'battante', 'peinture_verte', graine=5, detail=2, allumee=.9)
soubassement(MH, XH1-XH0, 58, 8, 'pierre', [bV, bP])
bandeau(MH, XH1-XH0, 350, 'pierre', 'larmier', [])
bandeau(MH, XH1-XH0, 560, 'brique', 'dents', [bF2])
for x in (-380, 196, 408, 462): pilastre(MH, x-cx, 58, 344 if x in (196, 408) else HH-20, 30, 13, 'brique', 'pierre', table=False)
pilastre(MH, 196-cx, 368, HH-24, 24, 9, 'brique', 'pierre', base=False, table=False)
rapiecage(MH, 420-cx, 240, 54, 70, 'tole_rouillee', 3); rapiecage(MH, -250-cx, 560, 90, 30, 'zinc', 5); rapiecage(MH, 150-cx, 410, 46, 66, 'refractaire', 9)
# pignon et toit
halle(MH, 0, XH1-XH0, 772, HH, FL, 'pignon', murs='', vitre=True, debord=46, lanterneau=True, allumee=.6, graine=12)
# compteur à tambours : ce que l'on garde
horloge_tambours(MH, 40-cx, 468, valeur=2604, rangs=4, r=26, l=24, tours=.02, couleur='email_blanc', puissance=45)
L = Lot('Consoles_compteur', MH)
for x in (-28, 108): L.bande([(-2, 372), (24, 388), (24, 398), (-2, 398)], x-cx-5, x-cx+5, 'fonte')
L.boite(-40-cx, 120-cx, -26, 2, 394, 401, 'fonte'); L.fin()

# ---- la vitrine : bow en saillie, mains en éventail
def vitrine():
    zb, zh = 66., 262.; sail = 46.
    pts = [(VX-VL/2-6, 2), (VX-VL/2+40, -sail*.72), (VX-70, -sail), (VX+70, -sail), (VX+VL/2-40, -sail*.72), (VX+VL/2+6, 2)]
    L = Lot('Bow_vitrine')
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L.barreau((x0, y0, zb), (x1, y1, zb), 7, 9, 'fonte'); L.barreau((x0, y0, zb-15), (x1, y1, zb-15), 5, 5, 'fer_noir')
        L.add('tole', [(x0, y0+1, zb-16), (x1, y1+1, zb-16), (x1, y1+1, zb), (x0, y0+1, zb)], [(0, 1, 2, 3)])
        L.rivets([(x0+(x1-x0)*t, y0+(y1-y0)*t-.6, zb-8) for t in np.linspace(.12, .88, 4)], -UY, 1.6, 'laiton', True)
        L.barreau((x0, y0-2, zb+2), (x1, y1-2, zb+2), 3, 3, 'laiton_mat')
        L.barreau((x0, y0, zh), (x1, y1, zh), 8, 9, 'fonte')
        L.add('zinc', [(x0, y0, zh+4), (x1, y1, zh+4), (x1*.86+VX*.14, 2, zh+34), (x0*.86+VX*.14, 2, zh+34)], [(0, 1, 2, 3)])
        L.barreau((x0, y0, zh+4), (x0*.86+VX*.14, 1, zh+35), 2.2, 2.2, 'zinc')
        for t in np.linspace(.08, .92, 6): L.boite(x0+(x1-x0)*t-3, x0+(x1-x0)*t+3, y0+(y1-y0)*t-2, y0+(y1-y0)*t, zh-13, zh-3, 'tole_rouillee')
    for x, y in pts[1:-1]:
        L.cyl((x, y, zb-18), (x, y, zh+4), 2.2, 'fer_noir', 6); L.rev([(3.6, -3), (4.6, 0), (3, 4)], (x, y, zh+6), UZ, 'laiton', 8)
    for x, y in (pts[1], pts[4]):                                          # consoles sous le bow
        L.barreau((x, 0, 26), (x, y+6, zb-14), 5, 6, 'fonte', UX); L.barreau((x, 0, zb-18), (x, y, zb-18), 5, 5, 'fonte')
    L.col(VX-VL/2, VX+VL/2, -sail, 0, 0, zb); L.fin()
    V = Lot('Vitres_bow')
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        V.add('verre', [(x0, y0+1.5, zb+3), (x1, y1+1.5, zb+3), (x1, y1+1.5, zh-4), (x0, y0+1.5, zh-4)], [(0, 1, 2, 3)])
    V.fin()
    # fond de velours de laiton à laine, présentoir
    F_ = Lot('Eventail')                                                 # fond : lames d'émail en éventail, rivetées de laiton
    for i in range(9):
        a0, a1 = math.radians(-72+16*i), math.radians(-72+16*(i+1)-1.2); R = 150
        P_ = [(VX+22*math.sin(a0), zb+28+22*math.cos(a0)), (VX+R*1.2*math.sin(a0), zb+28+R*math.cos(a0)), (VX+R*1.2*math.sin(a1), zb+28+R*math.cos(a1)), (VX+22*math.sin(a1), zb+28+22*math.cos(a1))]
        F_.add('peinture_verte' if i % 2 else 'peinture_noire', [(x, 4, z) for x, z in P_], [(0, 3, 2, 1)])
        F_.barreau((P_[1][0], 3, P_[1][1]), (P_[2][0], 3, P_[2][1]), 3, 3, 'laiton'); F_.rivets([((P_[1][0]+P_[2][0])/2, 1.4, (P_[1][1]+P_[2][1])/2-7)], -UY, 2, 'laiton', True)
    F_.barreau((VX-176, 4, zb+2), (VX+176, 4, zb+2), 5, 5, 'fer_noir'); F_.boite(VX-3, VX+3, 2, 6, zb-2, zb+62, 'fer_noir')
    F_.fin()
    B = Lot('Presentoir')
    B.boite(VX-VL/2+8, VX+VL/2-8, -30, 30, zb-2, zb+6, 'peinture_noire')
    B.boite(VX-30, VX+30, -22, -6, zb+6, zb+22, 'fonte'); B.rev([(34, 0), (36, 3), (30, 8)], (VX, -12, zb+30), -UY, 'laiton', 16)
    B.cyl((VX, -16, zb+22), (VX, 6, zb+22), 3, 'acier', 8)
    n = 7
    for i in range(n):
        a = math.radians(-64+128*i/(n-1)); R = 104 if i % 2 == 0 else 78
        base = V3((VX, -10, zb+32)); tip = base+V3((math.sin(a)*R*1.55, -2-(i % 2)*10, math.cos(a)*R))
        B.cyl(base, tip, 1.5, 'laiton', 6); B.rev([(2.6, -2), (3, 0), (2.6, 2)], base.lerp(tip, .55), tip-base, 'cuivre', 8)
        T = Matrix.Translation(tip)@Matrix.Rotation(a*.62, 4, 'Y')
        if i != 3: doigts(B, T, 2.0, .14+.1*((i*5) % 3), ('laiton', 'laiton_mat', 'acier', 'cuivre', 'laiton')[i % 5])
        etiquette(B, (tip.x+3, tip.y-8, tip.z+3), 13, 9)
    B.fin()
    # la main du milieu : elle s'ouvre et se ferme (came sous le présentoir)
    M4 = Lot('Main_qui_compte'); T = Matrix.Translation((VX, -22, zb+32+104)); doigts(M4, T, 2.3, .45, 'laiton'); o = M4.fin()
    anime(o, I, (VX, -22, zb+32+104), (1, 0, 0), 'bat', .16, .28, 0, nom='main_vitrine')
    lampe((VX-110, -26, zh-20), 40, portee=4, d=(.3, .2, -1), angle=120, groupe='rue')
    R_ = Lot('Rampe_vitrine')
    R_.cyl((VX-130, -26, zh-12), (VX+130, -26, zh-12), 2.2, 'laiton', 8)
    for x in (VX-110, VX+110): R_.rev([(3, 0), (9, -5), (10, -10)], (x, -26, zh-14), UZ, 'peinture_verte', 10, False); R_.cyl((x, -26, zh-12), (x, -26, zh-22), 1.5, 'porcelaine', 6); R_.rev([(2.4, -10), (3.2, -6), (1.5, -3)], (x, -26, zh-14), UZ, 'lampe', 6)
    [R_.cyl((VX+s*130, -26, zh-13), (VX+s*130, -39, zh+2), 1.4, 'fer_noir', 5) for s in (-1, 1)]
    R_.fin()
    lampe((VX+110, -26, zh-20), 40, portee=4, d=(-.3, .2, -1), angle=120, groupe='rue')
vitrine()
affiche(MH, 412-cx, 134, 'aff_tampon', 52, graine=3, bord=2.5, y=-13)
affiche(MH, 196-cx, 148, 'tarif_tampon', 42, cadre=None, graine=4, y=-12.4)
compteur(MH, 436-cx, 66, .55, graine=7)
applique(MH, 196-cx, 252, 'gaz', 70, groupe='rue', sail=30)
L = Lot('Seuil', MH)
L.boite(DX-cx-78, DX-cx+78, -30, 4, -2, 5, 'pierre', '-z'); L.boite(DX-cx-40, DX-cx+40, -28, -6, 5, 6.6, 'mailles', '-z')
for u in np.arange(-36, 37, 9): L.boite(DX-cx+u-1.6, DX-cx+u+1.6, -28, -6, 6.4, 7.6, 'fer_noir', '-z')
L.cyl((DX-cx+74, -18, 0), (DX-cx+74, -18, 16), 4, 'fonte', 8); L.boite(DX-cx+58, DX-cx+90, -20, -16, 16, 19, 'acier_poli'); L.fin()
ancre('interaction', (DX-10, -40, 120), (0, -1, 0), action='entrer')
ancre('interaction', (VX, -90, 130), (0, -1, 0), action='regarder la vitrine')
marquise(MH, DX-cx, 306, 176, 84, False, graine=4)

# ---- enseigne à pince : une tenaille énorme sous potence, qui s'ouvre
def pince_enseigne():
    x = 140.; L = Lot('Potence_pince')
    L.boite(x-10, x+10, -5, 2, 376, 470, 'fonte'); [L.boulon((x+a, -5, z), -UY, 2.6) for a in (-6, 6) for z in (386, 458)]
    L.barreau((x, -2, 448), (x, -112, 448), 7, 9, 'fer_noir'); L.barreau((x, -2, 386), (x, -96, 444), 5, 6, 'fer_noir', UX)
    L.tube([(x, -112, 448), (x, -118, 440), (x, -112, 432), (x, -104, 438)], 2, 'fer_noir', 6)
    L.cyl((x, -74, 444), (x, -74, 414), 2.4, 'acier', 6); L.rev([(8, -5), (8, 5)], (x, -74, 414), UY, 'bronze', 12); L.fin()
    for s, k in ((-1, 0), (1, .5)):
        J = Lot('Machoire_%d' % (s+1))
        piv = V3((x, -74, 414))
        a = [(0, 0), (s*14, -22), (s*34, -46), (s*36, -72), (s*24, -92), (s*7, -104)]
        J.tube([(x+u, -74+s*3, 414+v) for u, v in a], 5.4, 'laiton', 8, bouts=True)
        J.tube([(x, -74+s*3, 414), (x-s*12, -74+s*3, 438), (x-s*20, -74+s*3, 448)], 3.6, 'fer_noir', 6, bouts=True)
        J.rev([(5, -7), (7, -2), (7, 2), (5, 7)], (x-s*22, -74+s*3, 449), UY, 'bronze', 8)
        for u, v in a[2:5]: J.rivets([(x+u, -74+s*3-5.6, 414+v)], -UY, 2, 'acier')
        J.cyl((x+s*7, -74+s*3, 310), (x-s*1, -74+s*3, 306), 2.6, 'acier_poli', 6)
        o = J.fin(); anime(o, I, (x, -74, 414), (0, 1, 0), 'bat', .09, .12, k, nom='machoire_%d' % (s+1))
    H = Lot('Main_tenue'); doigts(H, Matrix.Translation((x, -74, 318))@Matrix.Rotation(math.pi, 4, 'X'), 1.9, .2, 'laiton_mat')
    H.cyl((x, -74, 318), (x, -74, 332), 2, 'acier', 6); H.rev([(4, -3), (6, 0), (4, 3)], (x, -74, 334), UZ, 'cuivre', 8); H.cyl((x, -74, 332), (x, -74, 414), .9, 'acier', 4, False); H.fin()
    vapeur((x, -104, 455), (0, -.3, 1), .12, .1, .3, 'vapeur', .15)
pince_enseigne()

# ---- arrivée d'eau et de gaz à hauteur d'oeil : descente, dauphin, purge
descente(MH, -386-cx, 0, HH-10, 5.5, graine=3)
faisceau(MH, 540, 312, (8.0, 5.0), lyres=(), volants=(), x=-118-cx, y0=14, graine=11, detail=0)
L = Lot('Descente_vapeur', MH)
u = -232-cx
L.tube(coudes([V3((u, -24, 320)), V3((u, -24, 40)), V3((u, 2, 34))], 14), 8, 'laine_laitier', 9)
for z in (62, 118, 196, 262): L.rev([(7.6, -3), (9.6, -3), (9.6, 3), (7.6, 3)], (u, -24, z), UZ, 'laiton_mat', 10, False); L.boite(u-4, u+4, -18, 2, z+4, z+9, 'fer_noir')
L.tube([(u, -24, 150), (u+42, -24, 150), (u+42, -24, 132)], 3.4, 'cuivre', 7); L.rev([(10, 0), (13, 6), (11, 30), (4, 34)], (u+42, -24, 98), UZ, 'cuivre', 12)
L.col(u-12, u+56, -36, 0, 0, 200); L.fin()
volant(tuple(MH@V3((u, -38, 214))), (0, -1, 0), 14, tige=8)
cadran(MH@base3((u-40, -18, 172), UX, -UY), 13, 10, 7, 6, animer=(.3, 1.7))
L = Lot('Support_cadran', MH); L.boite(u-44, u-36, -17, 2, 168, 176, 'fer_noir'); L.barreau((u-40, -14, 172), (u, -24, 172), 3, 3, 'cuivre'); L.fin()
vapeur(tuple(MH@V3((u+42, -30, 96))), (0, -.6, -.3), .14, .1, .35, 'vapeur', .25)
bouche_purge(MH, 230-cx, 30, 'mur', 1.0, .11)

# =========================================================== H. murs de côté, fond, ciel de l'atelier
for M, lg in ((pan((XH0, (YI0+YI1)/2, 0), (-1, 0, 0)), YI1-YI0), (pan((XH1, (YI0+YI1)/2, 0), (1, 0, 0)), YI1-YI0)):
    mur(M, lg, HH, [], 'brique', 36, 'brique_vernissee', pas=350., chants='h')
MB = pan((cx, 772, 0), (0, 1, 0))
bB = baie(-190, 420, 90, 130, 'arc', 14); bB2 = baie(210, 380, 70, 160, 'cintre')
mur(MB, XH1-XH0, HH, [bB, bB2], 'brique', 36, 'brique_vernissee', pas=350.); eclairer(MB, bB, 40, (3, 4), .7); eclairer(MB, bB2, 41, (2, 4), .3)
corniche(MB, XH1-XH0, HH-30, 22, 46, 'brique', '', 140)
voutains(XI0, XI1, YI0, YI1, HI, 135, 14, 'brique_vernissee', 'fer_noir', 20)
# poteau de fonte sous la maîtresse poutre
colonne((110, 520, 0), HI, 8, 'fonte', 0)

# =========================================================== intérieur : établi et lampe à bras multiples
TX, TY = -110., 330.
E = Lot('Marbre')
E.boite(TX-108, TX+108, TY-48, TY+48, 72, 82, 'email_blanc'); E.boite(TX-112, TX+112, TY-52, TY+52, 66, 72, 'fonte')
for s in (-1, 1):
    for t in (-1, 1): E.cyl((TX+s*92, TY+t*36, 0), (TX+s*92, TY+t*36, 66), 6, 'fonte', 8, r2=4.5); E.rev([(10, 0), (9, 4), (6, 6)], (TX+s*92, TY+t*36, 0), UZ, 'fonte', 8)
    E.barreau((TX+s*92, TY-36, 22), (TX+s*92, TY+36, 22), 5, 5, 'fer_noir')
E.barreau((TX-92, TY, 22), (TX+92, TY, 22), 5, 5, 'fer_noir')
for x in (TX-104, TX+104): E.boite(x-2, x+2, TY-44, TY+44, 82, 83.5, 'laiton')                       # rainure à huile
E.tube([(TX+106, TY, 74), (TX+120, TY, 60), (TX+120, TY, 24)], 2, 'cuivre', 6); E.rev([(9, 0), (12, 18), (10.5, 20)], (TX+120, TY, 0), UZ, 'cuivre', 10, False); E.rev([(11.8, 14), (.1, 14)], (TX+120, TY, 0), UZ, 'peinture_noire', 10, False)
# instruments alignés sur la tôle latérale
E.boite(TX-106, TX+106, TY+50, TY+66, 76, 79, 'laiton_mat')
for i, x in enumerate(np.arange(TX-90, TX+95, 18)):
    E.cyl((x, TY+54, 80), (x+(i % 3)-1, TY+64, 80), 1.1 if i % 2 else 1.6, ('acier_poli', 'laiton', 'fer_noir')[i % 3], 6)
    E.boite(x-2.6, x+2.6, TY+52, TY+55, 79, 82, 'acier')
E.col(TX-112, TX+112, TY-52, TY+66, 0, 82); E.fin()
# sur le marbre : un avant-bras ouvert, une roue, des vis comptées
C = Lot('Piece_en_cours'); membre(C, [(TX-60, TY-6, 92), (TX-10, TY+6, 90), (TX+34, TY, 89)], (8, 6.4, 4.6)); doigts(C, Matrix.Translation((TX+34, TY, 89))@Matrix.Rotation(math.pi/2, 4, 'Y'), 1.0, .3)
C.boite(TX+52, TX+94, TY-30, TY-4, 82, 84, 'laiton_mat')
for i in range(5):
    for j in range(3): C.boulon((TX+56+i*8, TY-26+j*9, 84), UZ, 1.4, 'acier')
C.fin()
# peson à cadran au bout du marbre
P = Lot('Peson'); P.cyl((TX-134, TY, 0), (TX-134, TY, 126), 3, 'fer_noir', 8); P.rev([(16, 0), (15, 5), (4, 8)], (TX-134, TY, 0), UZ, 'fonte', 10); P.tube([(TX-134, TY, 112), (TX-108, TY, 112), (TX-96, TY, 94)], 1.4, 'acier', 5); P.cyl((TX-134, TY, 124), (TX-134, TY-7, 132), 2.6, 'fer_noir', 6); P.col(TX-142, TX-126, TY-8, TY+8, 0, 120); P.fin()
cadran(base3((TX-134, TY-6, 132), UX, -UY), 14, 40, 30, 18, animer=(.2, .9))
# lampe à six bras : rosace au plafond, bras à deux segments, réflecteurs
A = Lot('Lampe_bras')
hz = 298.; A.cyl((TX, TY, HI+18), (TX, TY, hz), 3.4, 'laiton', 8); A.rev([(14, -8), (18, -2), (18, 4), (9, 10)], (TX, TY, hz-4), UZ, 'laiton_mat', 14)
A.rev([(4, -32), (13, -26), (13, -18), (5, -8)], (TX, TY, hz-4), UZ, 'fonte', 12)
for i, (az, r1, z1, r2, z2) in enumerate(((0.3, 66, 254, 112, 190), (1.5, 56, 262, 84, 204), (2.55, 70, 250, 120, 176), (3.5, 58, 258, 100, 214), (4.45, 62, 240, 90, 168), (5.55, 52, 266, 70, 196))):
    d = V3((math.cos(az), math.sin(az), 0))
    a = V3((TX, TY, hz-8))+d*14; b = V3((TX, TY, z1))+d*r1; c = V3((TX, TY, z2))+d*r2
    for o in (-2.6, 2.6):
        q = d.cross(UZ)*o; A.cyl(a+q, b+q, 1.5, 'laiton', 5, False); A.cyl(b+q, c+q, 1.3, 'laiton_mat', 5, False)
    for p in (a, b, c): A.cyl(p-d.cross(UZ)*5.4, p+d.cross(UZ)*5.4, 2.4, 'bronze', 8)
    A.tube([a+UZ*5, a.lerp(b, .5)+UZ*9, b+UZ*6, b.lerp(c, .5)+UZ*4, c+UZ*4], .9, 'bitume', 4)
    g = (V3((TX, TY, 84))-c).normalized(); A.rev([(3, -2), (5, 4), (12, 11), (15, 18)], c, g, 'peinture_verte' if i % 2 else 'email_blanc', 12, False); A.rev([(2.4, 8), (4, 13), (1.5, 16)], c, g, 'lampe', 6); A.rev([(15.3, 17), (15.3, 19.5)], c, g, 'laiton', 12, False)
    if i == 2: A.rev([(9, 0), (9, 1.6)], c+g*30, g, 'verre', 12); A.rev([(9, -1), (10.6, 0), (9, 2.6)], c+g*30, g, 'laiton', 12, False); A.cyl(c, c+g*30+d.cross(UZ)*9, 1.0, 'laiton', 5)   # loupe
A.fin()
lampe((TX, TY-10, 186), 260, (1., .78, .48), 7, d=(0, 0, -1), angle=150, groupe='atelier', ombre=True)
lampe((TX+70, TY+40, 180), 90, portee=5, groupe='atelier')
barre('Bras_peson', (TX-134, TY, 116), (TX-134, TY-13, 116), 2.4, 'fer_noir'); barre('Col_peson', (TX-134, TY-13, 115), (TX-134, TY-13, 124), 2.4, 'fer_noir')
ancre('poste', (TX, TY+108, 0), (0, -1, 0), metier='greffeur')
ancre('interaction', (TX, TY-70, 82), (0, -1, 0), action='examiner le marbre')

# =========================================================== intérieur : potence de levage
def potence_interieure():
    px, py = -330., 420.
    L = Lot('Potence_marbre'); L.rev([(19, 0), (17, 6), (9, 9)], (px, py, 0), UZ, 'fonte', 12); L.cyl((px, py, 0), (px, py, 296), 7.4, 'fer_noir', 10); L.rev([(10, 0), (12, 6), (10, 12)], (px, py, 296), UZ, 'bronze', 10)
    u = V3((TX+10-px, TY-py, 0)).normalized(); q = V3((px, py, 252)); e = q+u*(V3((TX+10-px, TY-py, 0)).length-4)
    L.barreau(q, e, 9, 11, 'peinture_rouge'); L.barreau(q-UZ*70, q+u*130-UZ*4, 5, 6, 'fer_noir', u.cross(UZ)); L.boite(e.x-7, e.x+7, e.y-7, e.y+7, 232, 246, 'fonte'); L.cyl((e.x-8, e.y, 244), (e.x+8, e.y, 244), 5, 'acier', 8)
    L.cyl((e.x, e.y, 232), (e.x, e.y, 186), .9, 'acier', 4, False); L.rev([(5, -6), (7.5, -2), (7.5, 5), (4, 9)], (e.x, e.y, 182), UZ, 'laiton', 10); L.cyl((e.x, e.y, 176), (e.x, e.y, 168), 1.2, 'acier', 5, False)
    L.tube([(e.x, e.y, 170), (e.x+4, e.y, 162), (e.x+1, e.y, 156), (e.x-5, e.y, 160)], 1.6, 'fer_noir', 6)
    L.boite(px-12, px-4, py-18, py-8, 96, 124, 'fonte'); L.cyl((px-8, py-20, 110), (px+10, py-20, 110), 2, 'acier', 6); L.col(px-18, px+18, py-18, py+18, 0, 300); L.fin()
    V = Lot('Palan_charge'); membre(V, [(e.x, e.y, 158), (e.x+4, e.y-6, 132), (e.x-2, e.y+2, 112)], (6.6, 5.4, 3.8)); o = V.fin()
    anime(o, I, (e.x, e.y, 180), (0, 1, 0), 'bat', .04, .09, 0, nom='bras_pendu')
    volant((px+14, py-20, 110), (0, -1, 0), 11, tige=4)
potence_interieure()

# =========================================================== intérieur : le mur des pièces triées (casiers numérotés)
def casiers():
    y1 = YI1; y0 = y1-38; x0, x1 = -340., 180.
    L = Lot('Casiers'); L.boite(x0-6, x1+6, y1-4, y1, 0, 268, 'tole'); L.boite(x0-6, x1+6, y0, y1, 0, 10, 'fer_noir', '-z'); L.boite(x0-8, x1+8, y0-4, y1, 262, 270, 'fer_noir')
    nx, nz = 9, 6; w = (x1-x0)/nx; h = 250/nz; r = np.random.default_rng(12)
    for i in range(nx+1): L.boite(x0+i*w-1.2, x0+i*w+1.2, y0, y1, 10, 262, 'fer_noir', '+y')
    for j in range(nz+1): L.boite(x0, x1, y0, y1, 10+j*h-1, 10+j*h+1, 'fer_noir', '+y')
    for i in range(nx):
        for j in range(nz):
            a, b = x0+i*w+2.4, x0+(i+1)*w-2.4; c, d = 10+j*h+2, 10+(j+1)*h-3; k = r.random()
            if k < .74:
                L.boite(a, b, y0+1, y0+5, c, d, 'laiton_mat' if k < .12 else 'peinture_verte' if k < .4 else 'tole', '+y')
                L.boite((a+b)/2-7, (a+b)/2+7, y0-.2, y0+1.2, (c+d)/2+2, (c+d)/2+8, 'email_blanc', '+y'); L.boite((a+b)/2-5, (a+b)/2+5, y0-.5, y0, (c+d)/2+4.2, (c+d)/2+5.6, 'encre', '+y')
                L.cyl(((a+b)/2-6, y0-3, (c+d)/2-7), ((a+b)/2+6, y0-3, (c+d)/2-7), 1.1, 'laiton', 6); [L.cyl(((a+b)/2+s*6, y0+1, (c+d)/2-7), ((a+b)/2+s*6, y0-3, (c+d)/2-7), .8, 'laiton', 5) for s in (-1, 1)]
            elif k < .84:
                for q in range(3): L.cyl((a+8+q*14, y0+16, c), (a+8+q*14, y0+16, c+18+q*3), 5, ('laiton', 'cuivre', 'acier')[q], 8)
            elif k < .92: doigts(L, Matrix.Translation(((a+b)/2, y0+14, c+2)), .85, .5, ('laiton', 'cuivre')[i % 2])
            else:
                L.rev([(13, c), (13, c+14), (6, c+22)], ((a+b)/2, y0+18, 0), UZ, 'verre_ambre', 10); L.rev([(7, c+21), (7, c+24)], ((a+b)/2, y0+18, 0), UZ, 'laiton', 10)
    L.col(x0-8, x1+8, y0-4, y1, 0, 268); L.fin()
    # échelle de service sur rail
    E = Lot('Echelle_casiers'); E.cyl((x0, y0-10, 244), (x1, y0-10, 244), 2.2, 'laiton', 8); [E.cyl((x, y0-10, 244), (x, y0, 244), 1.6, 'fer_noir', 5) for x in np.linspace(x0+10, x1-10, 5)]
    xa = -270.
    for s in (-1, 1):
        E.cyl((xa+s*19, y0-44, 2), (xa+s*19, y0-12, 250), 2.4, 'acier', 6); E.rev([(6, -3), (6, 3)], (xa+s*19, y0-12, 248), UX, 'bronze', 8); E.rev([(5, -3), (5, 3)], (xa+s*19, y0-43, 5), UX, 'bronze', 8)
    for z in np.arange(28, 230, 28): E.cyl((xa-19, y0-44+32*(z-2)/248, z), (xa+19, y0-44+32*(z-2)/248, z), 1.5, 'fer_noir', 5)
    E.col(xa-24, xa+24, y0-48, y0-6, 0, 240); E.fin()
    ancre('interaction', (-60, y0-46, 110), (0, -1, 0), action='ouvrir un casier')
casiers()
rayonnage(pan((XI0+23, 610, 0), (1, 0, 0)), 0, 150, 220, 5, 42, graine=4)
for k, y in enumerate((560, 620, 675)):
    R_ = Lot('Membres_rangee_%d' % k); membre(R_, [(XI0+52, y, 205), (XI0+54, y+4, 160), (XI0+50, y, 122)], (6, 5, 3.8)); R_.cyl((XI0+46, y, 214), (XI0+52, y, 205), 1, 'fer_noir', 5); R_.cyl((XI0+2, y, 214), (XI0+48, y, 214), 1.6, 'acier', 6); R_.fin()
# balancier des jambes en attente, au plafond
L = Lot('Tringle_jambes'); L.cyl((200, 580, 290), (200, 720, 290), 3, 'fer_noir', 8); [L.cyl((200, y, 290), (200, y, HI+14), 1.6, 'fer_noir', 5) for y in (590, 710)]
for i, y in enumerate((600, 640, 690)):
    membre(L, [(200, y, 268), (205+i*2, y+3, 214), (198, y, 170-i*8)], (7, 6, 4), ('laiton_mat', 'tole', 'cuivre')[i]); L.cyl((200, y, 290), (200, y, 268), .8, 'acier', 4, False)
    etiquette(L, (200, y-9, 250))
L.fin()

# =========================================================== intérieur : le comptoir des comptes
comptoir(pan((300, 380, 0)), 0, 210, 105, 58, 'zinc', 'fonte', graine=3)
K = Lot('Comptes')
# balance à deux plateaux : on pèse avant de garder
bx = 244.; K.rev([(13, 105), (12, 109), (3, 111)], (bx, 380, 0), UZ, 'fonte', 10); K.cyl((bx, 380, 109), (bx, 380, 148), 1.6, 'laiton', 8); K.barreau((bx-30, 380, 148), (bx+30, 380, 148), 2, 3, 'laiton')
for s, dz in ((-1, 0), (1, -6)):
    for q in (-1, 1): K.cyl((bx+s*29, 380, 148+dz*s*.5), (bx+s*29+q*9, 380, 126+dz), .35, 'acier', 4, False)
    K.rev([(11, 0), (10, 2), (.3, 1)], (bx+s*29, 380, 124+dz), UZ, 'laiton', 12)
K.boite(bx+20, bx+38, 372, 388, 119, 127, 'bronze')
# boulier à billes : ce que l'on doit
for z in (110, 117, 124, 131):
    K.cyl((318, 376, z), (378, 376, z), .45, 'acier', 4, False)
    for i in range(9): x = 322+i*4.4+(14 if i > 4+(z % 3) else 0); K.rev([(.6, -1.8), (2.6, 0), (.6, 1.8)], (x, 376, z), UX, 'laiton' if i % 3 else 'cuivre', 7)
K.boite(314, 382, 372, 381, 105, 108, 'fer_noir'); [K.boite(x, x+3, 374, 379, 105, 136, 'fer_noir') for x in (314, 379)]
# registre à plaques gravées
K.boite(272, 306, 358, 388, 105, 112, 'tole_rouillee'); K.boite(274, 304, 360, 386, 112, 113.4, 'laiton_mat')
for y in range(364, 384, 4): K.boite(278, 300, y, y+1, 113.4, 113.8, 'encre')
K.fin()
ancre('file', (280, 250, 0), (0, 1, 0), rang=0); ancre('file', (340, 180, 0), (0, 1, 0), rang=1)
ancre('interaction', (300, 320, 112), (0, -1, 0), action='consulter le registre')
panneau('tarif_tampon', (300, 350.5, 62), (0, -1, 0), 42)
# derrière le comptoir : cases à livrets et pièces gagées sous scellés
L = Lot('Cases_livrets')
L.boite(XI1-26, XI1+1, 440, 690, 0, 14, 'fer_noir', '-z'); L.boite(XI1-22, XI1+1, 440, 690, 14, 214, 'fonte')
for j in range(8):
    for i in range(10):
        y = 446+i*24; z = 22+j*24
        L.boite(XI1-24, XI1-20, y, y+20, z, z+20, 'tole' if (i*7+j*3) % 11 else 'laiton_mat', '+x'); L.boite(XI1-25, XI1-23.6, y+4, y+16, z+12, z+14, 'encre', '+x')
        if (i+j*3) % 4 == 0: L.boite(XI1-28, XI1-23, y+7, y+13, z+2, z+9, 'cuivre')
L.col(XI1-28, XI1, 440, 690, 0, 216); L.fin()
M_ = pan((XI1, 180, 0), (-1, 0, 0))
affiche(M_, 0, 130, 'tarif_bareme_pieces', 62, graine=6, y=-1)
suspension((300, 440, HI-2), 80, 100, 6, 'atelier')
suspension((-280, 170, HI-2), 90, 55, 4.5, 'atelier', 'email_blanc')
# banc d'attente à gauche, poêle à retour de vapeur
L = Lot('Banc'); L.boite(XI0+4, XI0+46, 90, 260, 44, 50, 'tole'); [L.boite(XI0+8, XI0+40, y-3, y+3, 0, 44, 'fonte', '-z') for y in (100, 175, 250)]; L.boite(XI0-1, XI0+8, 90, 260, 64, 82, 'tole_rouillee')
L.cyl((XI0+22, 80, 20), (XI0+22, 270, 20), 7, 'toile', 10); [L.rev([(6.8, -3), (8.4, -3), (8.4, 3), (6.8, 3)], (XI0+22, y, 20), UY, 'laiton_mat', 10, False) for y in (110, 200, 260)]
L.col(XI0, XI0+48, 90, 260, 0, 52); L.fin()
for y in (130, 215): ancre('assise', (XI0+30, y, 50), (1, 0, 0))
# autoclave au fond à droite : la vapeur vient de la chaufferie
ax, ay = 380., 700.
L = Lot('Autoclave'); L.rev([(30, 0), (30, 8), (27, 10)], (ax, ay-4, 0), UZ, 'fonte', 14); L.rev([(25, 10), (30, 22), (30, 138), (24, 148), (8, 154)], (ax, ay-4, 0), UZ, 'cuivre', 18)
for z in (30, 76, 124): L.rev([(30, -3.4), (32.4, -3.4), (32.4, 3.4), (30, 3.4)], (ax, ay-4, z), UZ, 'laiton_mat', 18, False)
L.rev([(19, 0), (21, 4), (16, 9)], (ax, ay-33, 78), -UY, 'fonte', 14); L.cyl((ax-20, ay-43, 78), (ax+20, ay-43, 78), 1.8, 'acier', 6)
L.tube([(ax, ay-4, 150), (ax, ay-4, 188), (ax, YI1+4, 188)], 4.4, 'cuivre', 8); L.tube([(ax+28, ay-4, 40), (ax+42, ay-4, 40), (ax+42, ay-4, 2)], 3, 'cuivre', 6)
L.col(ax-32, ax+32, ay-40, YI1, 0, 156); L.fin()
cadran(base3((ax-18, ay-32, 130), UX, -UY), 9, 10, 7, 5, animer=(.2, 1.4))
volant((ax+2, ay-6, 196), (0, -1, 0), 9, tige=5)
vapeur((ax+44, ay-4, 8), (0, -.6, .3), .15, .12, .3, 'vapeur', .2)
lampe((ax-40, ay-60, 150), 45, (1., .5, .2), 3.5, groupe='atelier')
ancre('poste', (300, 470, 0), (0, -1, 0), metier='comptable')

# =========================================================== T. LA TOUR DES PIÈCES GAGÉES
TCX = (XT0+XT1)/2; HT = 1080.
MT = pan((TCX, 0, 0))
bM = baie(-30, 58, 204, 284, 'cintre', verre='verre')
bT1 = baie(-64, 430, 72, 130, 'arc', 14); bT2 = baie(66, 470, 56, 56, 'rond'); bT3 = baie(-10, 650, 84, 168, 'cintre'); bT4 = baie(-72, 900, 52, 100, 'droit'); bT5 = baie(70, 880, 66, 110, 'arc', 14)
mur(MT, XT1-XT0, HT, [bM, bT1, bT2, bT3, bT4, bT5], 'brique', 36, detail=1, relief=4.5, pas=240.)
for k, b in enumerate((bT1, bT3, bT4, bT5)): eclairer(MT, b, 52+k, (2, 3), (.8, .2, .9, .1)[k], .18)
oeil_de_boeuf(MT, bT2, 3, .8)
soubassement(MT, XT1-XT0, 56, 10, 'pierre', [bM], onglets='g')
chaine_angle(MT, XT1-XT0, 56, HT-20, 'g', 'pierre')
pilastre(MT, 134, 56, 840, 34, 14, 'brique', 'pierre', table=False); pilastre(MT, -146, 372, HT-30, 26, 8, 'brique', 'pierre', base='cul', table=False)
bandeau(MT, XT1-XT0, 366, 'pierre', 'larmier', onglets='g'); bandeau(MT, XT1-XT0, 610, 'brique', 'dents', onglets='g'); bandeau(MT, XT1-XT0, 852, 'pierre', 'plat', [bT3], onglets='g')
corniche(MT, XT1-XT0, HT-42, 30, 52, 'brique', 'g', 80)
rapiecage(MT, 58, 760, 60, 72, 'tole_rouillee', 21); rapiecage(MT, -74, 790, 48, 36, 'zinc', 22)
# côtés et dos de la tour
MTg = pan((XT0, 200, 0), (-1, 0, 0))
g1 = baie(-60, 120, 80, 170, 'arc', 14); g2 = baie(80, 440, 70, 140, 'cintre'); g3 = baie(-80, 640, 60, 100, 'droit'); g4 = baie(40, 880, 80, 110, 'arc', 14)
mur(MTg, 400, HT, [g1, g2, g3, g4], 'brique', 36, pas=300.); [eclairer(MTg, b, 60+k, (2, 3), (.5, .7, .2, .6)[k]) for k, b in enumerate((g1, g2, g3, g4))]
soubassement(MTg, 400, 56, 8, 'pierre', [], onglets='d'); chaine_angle(MTg, 400, 56, HT-20, 'd', 'pierre')
bandeau(MTg, 400, 366, 'pierre', 'larmier', onglets='d'); bandeau(MTg, 400, 610, 'brique', 'dents', onglets='d'); corniche(MTg, 400, HT-42, 30, 52, 'brique', 'd', 80)
affiche(MTg, -116, 250, 'rue_tampon', 90, graine=2, y=0)
affiche(MTg, 70, 170, 'ref_greffe', 56, graine=5, y=0)
MTd = pan((XT1, 200, 0), (1, 0, 0))
d1 = baie(40, 700, 66, 130, 'arc', 14); mur(MTd, 400, HT, [d1], 'brique', 36, pas=350.); eclairer(MTd, d1, 71, (2, 3), .4)
corniche(MTd, 400, HT-42, 22, 52, 'brique', '', 110)
MTa = pan((TCX, 400, 0), (0, 1, 0))
a1 = baie(30, 480, 70, 130, 'arc', 14); a2 = baie(-40, 820, 60, 110, 'droit'); mur(MTa, XT1-XT0, HT, [a1, a2], 'brique', 36, pas=300.); eclairer(MTa, a1, 72, (2, 3), .6); eclairer(MTa, a2, 73, (2, 2), .3)
corniche(MTa, 320, HT-42, 24, 52, 'brique', '', 100)
# --- loge et machine à volant
loge(MT, 0, 0, 246, 356, 240, 36, 'brique_vernissee', 150)
mv = machine_a_volant(MT, -18, -1, 57, 128, tours=.5, cote=1, axe_z=172, vapeur_=True, detail=1)
# le grand volant : calé sur le même arbre, au ras de la baie, jante claire et bras rouges
GV = V3((-18, 50, 171)); RV = 100
W = Lot('Grand_volant', MT)
def jante(r0, r1, ep, mat, n=32):
    W.rev([(r0, -ep), (r1, -ep), (r1, ep), (r0, ep)], tuple(GV), UY, mat, n, False)
jante(RV-14, RV, 9, 'fonte'); jante(RV-6, RV-1, 10.6, 'laiton'); jante(RV-17, RV-13, 10, 'laiton_mat')
for i in range(6):
    a = i*math.tau/6+.26; d = V3((math.cos(a), 0, math.sin(a)))
    W.barreau(tuple(GV+d*14), tuple(GV+d*(RV-12)), 11, 9, 'peinture_rouge', UY)
    W.boulon(tuple(GV+d*(RV-9)-UY*11), -UY, 3.2, 'laiton')
W.rev([(8, -17), (19, -13), (19, 13), (8, 17)], tuple(GV), UY, 'bronze', 14); W.cyl(tuple(GV-UY*22), tuple(GV+UY*80), 6.4, 'acier_poli', 10)
W.boite(-30, -6, 34, 40, 142, 156, 'acier', T=Matrix.Translation((0, 0, 0)))
anime(W.fin(), MT, tuple(GV), (0, 1, 0), 'tourne', .5, nom='grand_volant')
P_ = Lot('Palier_grand_volant', MT)
P_.boite(-30, -6, 68, 92, -1, 160, 'fonte', '-z'); P_.rev([(11, -13), (13, 0), (11, 13)], (-18, 80, 171), UY, 'bronze', 12); P_.fin()
# imposte : rayons de fer dans le cintre
I_ = Lot('Imposte_volant', MT)
for a in np.linspace(.42, math.pi-.42, 4): I_.barreau((-30, 16, 240), (-30+104*math.cos(a), 16, 240+104*math.sin(a)), 3.4, 3.4, 'fer_noir', UY)
I_.cyl((-134, 16, 240), (74, 16, 240), 3.4, 'fer_noir', 6); I_.rev([(9, -3), (12, 0), (9, 3)], (-30, 16, 240), UY, 'laiton', 12); I_.fin()
lampe(tuple(MT@V3((40, 24, 318))), 70, (1., .62, .3), 4, groupe='rue')
L = Lot('Garde_volant', MT)
for u in np.arange(-126, 68, 19): L.cyl((u, -12, 56), (u, -12, 122), 1.3, 'fer_noir', 5)
L.cyl((-136, -13, 124), (76, -13, 124), 3, 'laiton', 8); [L.boite(u-3, u+3, -14, 3, 116, 130, 'fonte') for u in (-134, 74)]; L.col(-136, 76, -16, 0, 0, 124); L.fin()
ancre('interaction', (TCX-30, -44, 120), (0, -1, 0), action='regarder la machine')
# courroie vers l'arbre du treuil : du volant à la boîte haute, derrière la tête
L = Lot('Arbre_treuil', MT)
L.cyl((70, -16, 372), (70, -16, HT-40), 4.4, 'acier_poli', 8)
for z in (392, 560, 735, 900, 1020): L.rev([(8, -7), (10.5, -4), (10.5, 4), (8, 7)], (70, -16, z), UZ, 'bronze', 10, False); L.boite(65, 75, -12, 2, z-4, z+4, 'fer_noir'); L.boite(58, 82, -2, 2, z-12, z+12, 'fonte')
L.boite(46, 94, -30, 2, 344, 388, 'fonte'); L.rivets([(u, -30, z) for u in (54, 86) for z in (354, 378)], -UY, 2.4, 'laiton')
L.fin()
Mn = Lot('Manchons', MT)
for z in (430, 500, 650, 800, 960): Mn.rev([(4, -12), (8.6, -10), (8.6, 10), (4, 12)], (70, -16, z), UZ, 'laiton', 8, False); Mn.boite(78, 82, -18, -14, z-7, z+7, 'fer_noir'); Mn.boite(58, 62, -18, -14, z-7, z+7, 'fer_noir')
anime(Mn.fin(), MT, (70, -16, 700), (0, 0, 1), 'tourne', .5, nom='arbre_treuil')
L = Lot('Arrivee_vapeur_T', MTg)
L.tube([(-175, -24, 0), (-175, -24, 300), (-175, -24, 320), (-160, 6, 322)], 9, 'toile', 10)
for z in (30, 90, 210, 278): L.rev([(8.6, -3), (10.6, -3), (10.6, 3), (8.6, 3)], (-175, -24, z), UZ, 'fer_noir', 10, False)
for z in (60, 240): L.boite(-180, -170, -18, 2, z-3, z+3, 'fer_noir')
L.col(-188, -162, -36, -12, 0, 200); L.fin()
volant(tuple(MTg@V3((-175, -37, 132))), (-1, 0, 0), 13, tige=7)
cadran(MTg@base3((-175, -31, 168), UX, -UY), 10, 10, 7, 5.6, animer=(.3, 1.9))
echappement(MTg, 150, 0, HT+240, 12, 10, soupape=True, rythme=.1, mat='tole_rouillee', graine=4)
vapeur(tuple(MTg@V3((-175, -34, 100))), (-1, 0, -.4), .25, .12, .5, 'vapeur', .3)
descente(MTg, -20, 0, HT-30, 5, graine=8)

# --- la tête de la tour : tôle rivetée en saillie, porte de levage, hublots
HZ0, HZ1 = HT+8, 1262.
hx0, hx1, hy0, hy1 = XT0-26, XT1+8, -34., 414.
L = Lot('Assise_tete')
L.boite(hx0, hx1, hy0, hy1, HT, HZ0+8, 'fer_noir')
for x in (hx0+30, -640, -480, hx1-30): L.barreau((x, -2, HT-96), (x, hy0+4, HT-4), 7, 9, 'fonte', UX); L.boite(x-6, x+6, -6, 2, HT-108, HT-84, 'fonte')
for y in (40, 200, 360): L.barreau((XT0-2, y, HT-96), (hx0+4, y, HT-4), 7, 9, 'fonte', UY)
L.fin()
MHf = pan(((hx0+hx1)/2, hy0, HZ0+8)); W_ = hx1-hx0; H_ = HZ1-HZ0-8
bH1 = baie(-96, 36, 66, 66, 'rond'); bH2 = baie(18, 4, 106, 144, 'droit', nu=True); bH3 = baie(128, 52, 54, 74, 'arc', 12)
mur_tole(MHf, W_, H_, [bH1, bH2, bH3], ep=40., pas=90., mat='tole', graine=3, detail=1); oeil_de_boeuf(MHf, bH1, 4, .9); fenetre(MHf, bH3, (2, 3), graine=6, allumee=.8, detail=0)
MHg = pan((hx0, (hy0+hy1)/2, HZ0+8), (-1, 0, 0)); bH4 = baie(-90, 44, 62, 62, 'rond'); bH5 = baie(90, 44, 62, 62, 'rond')
mur_tole(MHg, hy1-hy0, H_, [bH4, bH5], ep=40., pas=100., mat='tole', graine=5); oeil_de_boeuf(MHg, bH4, 5, .9); oeil_de_boeuf(MHg, bH5, 6, .2)
mur_tole(pan((hx1, (hy0+hy1)/2, HZ0+8), (1, 0, 0)), hy1-hy0, H_, [], pas=110., mat='tole', graine=7, detail=0)
mur_tole(pan(((hx0+hx1)/2, hy1, HZ0+8), (0, 1, 0)), W_, H_, [], pas=110., mat='tole_rouillee', graine=8, detail=0)
# porte de levage ouverte, plancher de recette et garde-fou
bx_ = (hx0+hx1)/2+18
L = Lot('Porte_levage')
L.boite(bx_-52, bx_+52, hy0+26, hy0+34, HZ0+10, HZ0+150, 'trou'); L.boite(bx_-20, bx_+20, hy0+26, hy0+31, HZ0+20, HZ0+120, ('lueur', .1))
for s in (-1, 1):
    x = bx_+s*53; L.boite(x-3+s*24, x+3+s*24, hy0-12, hy0-6, HZ0+14, HZ0+150, 'tole_rouillee'); L.barreau((x+s*24, hy0-9, HZ0+30), (x, hy0, HZ0+30), 3, 4, 'fer_noir'); L.barreau((x+s*24, hy0-9, HZ0+130), (x, hy0, HZ0+130), 3, 4, 'fer_noir')
L.boite(bx_-62, bx_+62, hy0-40, hy0+2, HZ0+2, HZ0+10, 'plaque_sol'); [L.barreau((bx_+s*56, hy0, HZ0-40), (bx_+s*56, hy0-36, HZ0+4), 4, 5, 'fer_noir', UX) for s in (-1, 1)]
L.cyl((bx_-60, hy0-38, HZ0+60), (bx_+60, hy0-38, HZ0+60), 2.2, 'laiton', 8); [L.cyl((x, hy0-38, HZ0+8), (x, hy0-38, HZ0+60), 1.6, 'fer_noir', 5) for x in (bx_-58, bx_+58)]
L.fin()
# --- toit de la tour, potence de levage et la jambe qu'on hisse
terrasse(hx0+4, hx1-4, hy0+4, hy1-4, HZ1, 40, 'bitume', 'tole', 'zinc', 16, col=False)
depot(hx0+30, hx1-30, 40, 380, HZ1+3, 8, 'neige', 5)
PX, PY = -576., 200.
Z1 = HZ1
JL, JZ = 640., Z1+170
PM = Matrix.Translation((PX, PY, 0))@Matrix.Rotation(math.radians(82), 4, 'Z')       # la flèche traverse le ciel au-dessus du pignon
L = Lot('Potence_tour', PM)
L.boite(-46, 46, -46, 46, Z1-2, Z1+16, 'fonte')
for s_ in (-1, 1): L.barreau((s_*34, 0, Z1+14), (s_*9, 0, Z1+228), 13, 11, 'fer_noir', UY); L.barreau((s_*26, 96, Z1+6), (s_*8, 4, Z1+128), 7, 7, 'fer_noir', UX)
for z in (Z1+46, Z1+86, Z1+122, Z1+176): L.barreau((-22, 0, z), (22, 0, z), 6, 6, 'fer_noir')
L.barreau((0, 96, Z1+108), (0, -JL, JZ), 22, 24, 'peinture_rouge')
L.barreau((0, -20, Z1+26), (0, -JL*.6, Z1+118), 11, 13, 'fer_noir', UX)
L.cyl((0, 0, Z1+214), (0, 6, Z1+256), 5, 'fer_noir', 6); L.cyl((0, 6, Z1+252), (0, -JL+10, JZ+12), 3.4, 'fer_noir', 5, False); L.cyl((0, 6, Z1+252), (0, -JL*.55, Z1+164), 2.6, 'fer_noir', 5, False); L.cyl((0, 6, Z1+252), (0, 150, Z1+100), 3.4, 'fer_noir', 5, False)
L.boite(-24, 24, 60, 130, Z1+16, Z1+72, 'fonte'); L.cyl((-32, 95, Z1+72), (32, 95, Z1+72), 20, 'bronze', 12)
L.cyl((0, 95, Z1+72), (0, 8, Z1+246), 2.2, 'acier', 4, False)
L.barreau((0, 96, Z1+108), (0, 170, Z1+96), 16, 18, 'peinture_rouge'); L.boite(-40, 40, 132, 196, Z1+40, Z1+108, 'fonte'); [L.boite(-43, 43, y-3, y+3, Z1+37, Z1+111, 'fer_noir') for y in (146, 180)]
L.rev([(15, -9), (19, 0), (15, 9)], (0, -JL+4, JZ), UX, 'acier', 14)
L.rivets([(0, y, JZ+13) for y in np.linspace(-JL+40, 40, 9)], UZ, 3, 'laiton', True)
L.fin()
# charge : la jambe pendue à son palonnier
TP = PM@V3((0, -JL+4, JZ)); tx, ty = TP.x, TP.y
Jb = Lot('Jambe_hissee')
zt_ = JZ-24
Jb.cyl((tx, ty, JZ-10), (tx, ty, zt_-52), 5.4, 'fer_noir', 6, False); Jb.rev([(8, -13), (13, -11), (13, 11), (8, 13)], (tx, ty, JZ-28), UY, 'laiton', 10)
Jb.rev([(13, -14), (18, 0), (13, 14)], (tx, ty, zt_-62), UY, 'fonte', 10)
for s_ in (-1, 1): Jb.cyl((tx, ty, zt_-74), (tx+s_*46, ty, zt_-116), 2.4, 'acier', 5, False)
Jb.barreau((tx-56, ty, zt_-116), (tx+56, ty, zt_-116), 12, 12, 'laiton')
K_ = 1.07
def Pj(dx, dy, dz): return (tx+dx*K_, ty+dy*K_, zt_-148+(dz+148)*K_)
membre(Jb, [Pj(4, 0, -148), Pj(-42, -18, -294), Pj(10, 6, -430)], (44, 34, 20), 'laiton')
for s_ in (-1, 1): Jb.cyl((tx+s_*44, ty, zt_-118), (tx+s_*28+4, ty, zt_-166), 2.4, 'fer_noir', 5, False)
for c_, d_, m_ in (((-46, -38, -464), (28, 22, -436), 'fonte'), ((-42, -86, -470), (24, -32, -448), 'laiton')):
    p0, p1 = Pj(*c_), Pj(*d_); Jb.boite(p0[0], p1[0], p0[1], p1[1], p0[2], p1[2], m_)
for q in (-30, -10, 10):
    p0, p1 = Pj(q-5, -112, -468), Pj(q+5, -82, -454); Jb.boite(p0[0], p1[0], p0[1], p1[1], p0[2], p1[2], 'acier')
etiquette(Jb, (tx+66, ty-10, zt_-200), 46, 32)
o = Jb.fin(); anime(o, I, (tx, ty, JZ), (1, 0, 0), 'bat', .025, .11, 0, nom='jambe_pendue')
# à mi-flèche, un bras et sa main ouverte : la tour ne hisse que des membres
TB = PM@V3((0, -JL*.6, 0)); bx2, by2 = TB.x, TB.y; zb2 = Z1+150
Br = Lot('Bras_hisse')
Br.cyl((bx2, by2, zb2+4), (bx2, by2, zb2-96), 5, 'fer_noir', 6, False); Br.boite(bx2-10, bx2+10, by2-22, by2+22, zb2-20, zb2+4, 'fonte'); Br.rev([(8, -13), (13, -11), (13, 11), (8, 13)], (bx2, by2, zb2-20), UY, 'laiton', 10); Br.rev([(11, -12), (15, 0), (11, 12)], (bx2, by2, zb2-104), UY, 'fonte', 10)
membre(Br, [(bx2, by2, zb2-132), (bx2+44, by2-10, zb2-234), (bx2+8, by2, zb2-326)], (24, 19, 12), 'laiton_mat')
Br.cyl((bx2, by2, zb2-116), (bx2, by2, zb2-132), 4, 'fer_noir', 6)
doigts(Br, Matrix.Translation((bx2+8, by2, zb2-326))@Matrix.Rotation(math.pi, 4, 'X'), 3.6, .12, 'laiton')
o = Br.fin(); anime(o, I, (bx2, by2, zb2), (1, 0, 0), 'bat', .03, .13, .4, nom='bras_hisse')
# lanterne de la tête, girouette
L = Lot('Lanternon')
LX, LY = -680., 340.
L.rev([(30, 0), (26, 10), (26, 60)], (LX, LY, Z1), UZ, 'fonte', 10, False); L.rev([(24, 60), (24, 112)], (LX, LY, Z1), UZ, 'verre_ambre', 8, False); L.rev([(13, 72), (13, 100)], (LX, LY, Z1), UZ, ('lueur', .5), 8)
for t in range(8): a = t*math.tau/8; L.cyl((LX+25*math.cos(a), LY+25*math.sin(a), Z1+56), (LX+25*math.cos(a), LY+25*math.sin(a), Z1+114), 1.8, 'fer_noir', 5)
L.rev([(34, 112), (30, 120), (4, 148), (3, 170), (.3, 180)], (LX, LY, Z1), UZ, 'cuivre', 14); L.barreau((LX-26, LY, Z1+164), (LX+22, LY, Z1+164), 1.6, 3, 'fer_noir'); L.add('cuivre', [(LX-26, LY, Z1+158), (LX-44, LY, Z1+174), (LX-26, LY, Z1+176)], [(0, 1, 2), (2, 1, 0)]); L.fin()
boite_col((LX, LY, Z1+30), (60, 60, 60)); barre('Tige_lanterne', (LX, LY, Z1-4), (LX, LY, Z1+90), 4, 'fer_noir')
lampe((LX, LY-30, Z1+90), 90, portee=9, groupe='signal')
souche((-460, 360, Z1-6), 70, 54, 130, 2, 'brique', 'poterie', graine=9, fumee=1)
L = Lot('Collision_tour'); L.col(XT0, XT1, 0, 36, 0, 40); L.fin()

# =========================================================== W. LE CABINET DES COMPTES, en retrait
WC = (XW0+XW1)/2; YW = 92.; HW = 988.
MW = pan((WC, YW, 0))
bD = baie_porte(-42, 'P2', 'arc', fleche=12); bW0 = baie(62, 118, 52, 112, 'droit'); bW1 = baie(-8, 420, 130, 190, 'arc', 16, verre='verre'); bW2 = baie(-50, 720, 58, 128, 'cintre'); bW3 = baie(56, 736, 58, 96, 'arc', 12); bW4 = baie(0, 880, 54, 54, 'rond')
mur(MW, XW1-XW0, HW, [bD, bW0, bW1, bW2, bW3, bW4], 'brique', 36, detail=1, pas=240.)
porte(MW, bD, 'fermee', 'peinture_rouge', graine=9, detail=2)
for b, k, al in ((bW0, 80, .9), (bW1, 81, 1.), (bW2, 82, .8), (bW3, 83, .15)): eclairer(MW, b, k, (2, 3), al)
oeil_de_boeuf(MW, bW4, 8, .9)
L = Lot('Grille_guichet', MW)
for u in np.arange(40, 90, 8): L.cyl((u, -5, 110), (u, -5, 236), 1.1, 'fer_noir', 5)
L.cyl((34, -6, 174), (92, -6, 174), 1.4, 'fer_noir', 5); L.boite(36, 90, -14, 6, 106, 112, 'laiton'); L.fin()
soubassement(MW, 240, 56, 7, 'pierre', [bD]); 
bandeau(MW, 240, 296, 'pierre', 'larmier'); bandeau(MW, 240, 668, 'brique', 'dents'); corniche(MW, 240, HW-36, 34, 58, 'brique', '', 76)
bow_fonte(MW, -8, 396, 180, 260, 70, graine=3, allumee=.9)
applique(MW, -100, 252, 'abat', 60, groupe='rue', sail=26)
boite_livrets(MW, 6, 146, graine=4)
ancre('interaction', (WC+6, YW-44, 146), (0, -1, 0), action='déposer un livret')
# côtés, dos
MWd = pan((XW1, (YW+560)/2, 0), (1, 0, 0)); mur(MWd, 560-YW, HW, [], 'brique', 30, pas=400., col=False)
MWg = pan((XW0, (YW+560)/2, 0), (-1, 0, 0))
j1 = baie(40, 740, 62, 110, 'arc', 14); j2 = baie(-100, 760, 52, 90, 'droit'); mur(MWg, 560-YW, HW, [j1, j2], 'brique', 40, pas=300., col=False); eclairer(MWg, j1, 85, (2, 3), .7); eclairer(MWg, j2, 86, (2, 2), .2)
corniche(MWg, 560-YW, HW-36, 24, 58, 'brique', 'g', 110)
MWa = pan((WC, 560, 0), (0, 1, 0)); j3 = baie(0, 720, 70, 130, 'arc', 14); mur(MWa, 240, HW, [j3], 'brique', 36, pas=300.); eclairer(MWa, j3, 87, (2, 3), .5)
terrasse(XW0+4, XW1-4, YW+8, 556, HW-18, 44, 'bitume', 'brique', 'zinc', 20, col=False)
boite_col((XW1-15, YW+234, 160), (30, 468, 320)); boite_col((XW0+15, YW+234, 160), (30, 468, 320))
citerne((600, 320, HW-18), 70, 130, 92, graine=5)
L = Lot('Trop_plein'); L.tube([(600, 252, HW+100), (600, 100, HW+80), (600, 76, HW-60), (600, 74, HW-86)], 5, 'cuivre', 8); L.fin()
vapeur((600, 74, HW-92), (0, -.2, -1), .3, .1, .4, 'goutte', .6)
ventilateur((520, 140, HW-18), 24, 66, (0, -1, 0))
descente(MW, 108, 0, HW-24, 5.5, graine=10)
affiche(MW, -96, 132, 'aff_cle', 30, graine=2, y=-1)
chasse_roue((XW1-22, 40, 0)); chasse_roue((XH1+20, 44, 0))

# =========================================================== C. LA COUR ET LA CHAUFFERIE
YC0, YC1 = 772., 1240.
CH0 = 160.
MC1 = pan(((CH0+XW1)/2, YC0+40, 0)); w_ = XW1-CH0
mur(MC1, w_, 420, [baie(-150, 110, 90, 150, 'arc', 14, verre='vitre_sale')], 'brique', 36, pas=260.); eclairer(MC1, baie(-150, 110, 90, 150, 'arc', 14), 90, (3, 4), .9)
MC2 = pan((CH0, (YC0+40+YC1)/2, 0), (-1, 0, 0)); bC = baie_porte(-20, 'P3', 'arc', fleche=16); bC2 = baie(130, 150, 80, 130, 'arc', 14)
mur(MC2, YC1-YC0-40, 420, [bC, bC2], 'brique', 36, pas=260., detail=1); porte(MC2, bC, 'fermee', 'peinture_noire', graine=12, detail=1); eclairer(MC2, bC2, 91, (3, 3), .9)
mur(pan((XW1, (YC0+YC1)/2+20, 0), (1, 0, 0)), YC1-YC0-40, 420, [], 'brique', 30, pas=400., col=False)
terrasse(CH0+4, XW1-4, YC0+44, YC1-4, 400, 36, 'bitume', 'brique', 'zinc', 20, col=False, sauf='ar')
haute_cheminee((520, 1010, 0), 1420, 66, 44, 200, n=16, graine=3)
vapeur((520, 1010, 1426), (0, 0, 1), 1.2, .4, 1.2, 'fumee', 0)
reservoir((300, 1060, 399), 200, 62, 80, math.pi/2, graine=6)
# faisceau de vapeur : de la chaufferie au dos de l'atelier puis à la tour
L = Lot('Faisceau_cour')
def tuy(pts, r, mat):
    L.tube(coudes([V3(p) for p in pts], r*2.4), r, mat, 8)
tuy([(260, 870, 418), (260, 798, 430), (260, 790, 380), (-360, 790, 380), (-420, 790, 380), (-420, 412, 380), (-520, 408, 380), (-520, 395, 380)], 11, 'toile')
tuy([(230, 870, 418), (230, 798, 406), (230, 788, 336), (-340, 788, 336), (-380, 788, 336), (-380, 730, 336)], 5, 'cuivre')
tuy([(380, 860, 420), (380, 790, 444), (380, 776, 200), (380, 750, 188)], 4.4, 'cuivre')
for x in (-300, -150, 0, 150):
    L.boite(x-3, x+3, 770, 806, 364, 369, 'fer_noir'); L.boite(x-3, x+3, 770, 806, 326, 331, 'fer_noir'); L.rev([(13.4, -4), (13.4, 4)], (x, 790, 380), UX, 'laiton_mat', 12, False)
L.fin()
vapeur((-420, 600, 392), (0, 0, 1), .25, .15, .5, 'vapeur', .25)
# mur de cour sur la venelle : grille et portail
MV = pan((XT0, (400+YC1)/2, 0), (-1, 0, 0))
mur(MV, YC1-400, 250, [baie(60, 0, 210, 250, 'droit', passe=True, nu=True)], 'brique', 36, pas=260., chants='hgd')
bandeau(MV, YC1-400, 236, 'pierre', 'larmier', [baie(60, 0, 210, 260, 'droit')])
L = Lot('Portail', MV)
for u in np.arange(-45, 166, 17):
    if u < 25 or u > 135: L.cyl((u, 14, 3), (u, 14, 262+16*math.sin((u+45)/210*math.pi)), 1.6, 'fer_noir', 5); L.rev([(2.6, 0), (.2, 9)], (u, 14, 262+16*math.sin((u+45)/210*math.pi)), UZ, 'fer_noir', 5)
for z in (26, 200): L.boite(-47, 25, 12, 16, z, z+5, 'fer_noir'); L.boite(135, 167, 12, 16, z, z+5, 'fer_noir')
L.boite(-52, -44, 6, 24, 0, 292, 'fonte'); L.boite(164, 172, 6, 24, 0, 292, 'fonte')
L.cyl((-48, 14, 282), (168, 14, 282), 3.4, 'fer_noir', 8); L.col(-50, 26, 6, 24, 0, 262); L.col(134, 170, 6, 24, 0, 262); L.fin()
lanterne(tuple(MV@V3((60, 14, 281))), 20, 70, 8, groupe='rue')
L = Lot('Cour_pave'); L.boite(XT0+36, CH0, 404, YC1-4, .2, 1.2, 'pave', '-z'); L.fin()
# dans la cour : potence, râtelier de membres, bâche, caisses
L = Lot('Ratelier_cour')
for x in (-260, -60): L.boite(x-4, x+4, 1140, 1190, 0, 8, 'fonte'); L.cyl((x, 1165, 0), (x, 1165, 230), 4, 'fer_noir', 8)
L.cyl((-270, 1165, 226), (-50, 1165, 226), 3, 'acier', 8)
for i, x in enumerate((-235, -190, -140, -95)):
    L.cyl((x, 1165, 226), (x, 1165, 200), .8, 'acier', 4, False); membre(L, [(x, 1165, 198), (x+6, 1160, 140), (x-3, 1168, 90-i*7)], (10, 8, 5), ('laiton_mat', 'tole_rouillee', 'laiton', 'cuivre')[i])
    etiquette(L, (x, 1151, 180))
L.col(-274, -46, 1135, 1195, 0, 230); L.fin()
L = Lot('Bache'); L.rev([(68, 0), (72, 4), (68, 110), (72, 112), (66, 118)], (-600, 960, 0), UZ, 'tole', 16, False); L.rev([(68.6, 106), (.1, 106)], (-600, 960, 0), UZ, 'bitume', 16, False)
for z in (26, 80): L.rev([(70, -4), (73, -4), (73, 4), (70, 4)], (-600, 960, z), UZ, 'fer_noir', 16, False)
L.tube([(-600, 892, 40), (-600, 870, 40), (-600, 868, 4)], 4, 'cuivre', 6); L.col(-670, -530, 890, 1030, 0, 114); L.fin()
for k, (x, y, z, s) in enumerate(((-420, 1180, 0, 90), (-330, 1186, 0, 70), (-412, 1184, 60.6, 60), (40, 830, 0, 80))):
    L = Lot('Caisse_%d' % k); L.boite(x-s/2, x+s/2, y-s*.38, y+s*.38, z, z+s*.68, 'tole_rouillee' if k % 2 else 'tole', col=True)
    for q in (-s/2+3, s/2-3): L.boite(x+q-3, x+q+3, y-s*.38-1.4, y+s*.38+1.4, z-.4, z+s*.68+1.4, 'fer_noir')
    L.rivets([(x+q, y-s*.38-1.6, z+t) for q in (-s/2+3, s/2-3) for t in np.linspace(10, s*.6, 3)], -UY, 1.8, 'laiton', True); L.fin()

# =========================================================== R. LA RÉSERVE, sur la rue des Cornues
XR = 200.; HR = 460.; YR0, YR1 = 1240., 1890.
rc = (XT0+XR)/2
MR = pan((rc, YR1, 0), (0, 1, 0)); wr = XR-XT0
bR1 = baie_porte(-150, 'P4', 'arc', fleche=24); bR2 = baie(120, 130, 130, 190, 'arc', 16); bR3 = baie(330, 130, 100, 190, 'arc', 16); bR4 = baie(-370, 170, 90, 150, 'arc', 14)
mur(MR, wr, HR, [bR1, bR2, bR3, bR4], 'brique', 36, pas=260., detail=1)
porte(MR, bR1, 'fermee', 'peinture_noire', graine=15, detail=2)
for k, b in enumerate((bR2, bR3, bR4)): eclairer(MR, b, 100+k, (3, 4), (.8, .2, .6)[k])
soubassement(MR, wr, 70, 8, 'pierre', [bR1], onglets='gd'); corniche(MR, wr, HR-40, 30, 54, 'brique', 'gd', 120)
for x in (-440, -270, -30, 230, 420): pilastre(MR, x, 70, HR-40, 34, 12, 'brique', 'pierre', table=False)
marquise(MR, -150, 385, 230, 80, False, graine=9)
palan(MR, 20, 420, 90, 150)
affiche(MR, 30, 150, 'aff_tampon', 50, graine=8, y=0)
applique(MR, 215, 280, 'gaz', 80, groupe='rue')
compteur(MR, -285, 140, .4, genre='courant', graine=2)
descente(MR, -440+34, 0, HR-10, 6, graine=12)
MRg = pan((XT0, (YR0+YR1)/2, 0), (-1, 0, 0)); lr = YR1-YR0
r1 = baie(-190, 150, 80, 160, 'arc', 14); r2 = baie(60, 150, 80, 160, 'arc', 14); r3 = baie(250, 220, 60, 60, 'rond')
mur(MRg, lr, HR, [r1, r2, r3], 'brique', 36, pas=260.); eclairer(MRg, r1, 110, (3, 4), .7); eclairer(MRg, r2, 111, (3, 4), .2); oeil_de_boeuf(MRg, r3, 9, .8)
soubassement(MRg, lr, 70, 7, 'pierre', [], onglets='d'); corniche(MRg, lr, HR-40, 24, 54, 'brique', 'd', 140)
for x in (-300, -60, 150, 300): pilastre(MRg, x, 70, HR-40, 34, 11, 'brique', 'pierre', table=False)
rapiecage(MRg, -100, 330, 80, 50, 'tole_rouillee', 41); descente(MRg, 160+40, 0, HR-10, 5, graine=14)
MRa = pan((rc, YR0, 0))
c1 = baie(-300, 120, 90, 170, 'arc', 14); c2 = baie_porte(80, 'P3', 'arc', fleche=16); c3 = baie(280, 130, 110, 150, 'arc', 14)
mur(MRa, wr, HR, [c1, c2, c3], 'brique', 36, pas=300.); porte(MRa, c2, 'fermee', 'peinture_verte', graine=20, detail=1); eclairer(MRa, c1, 120, (3, 4), .6); eclairer(MRa, c3, 121, (3, 4), .8)
sheds(XT0+4, XR, YR0+4, YR1-4, HR-6, 3, 170, 'brique', .7, graine=4)
L = Lot('Collision_reserve'); L.col(XT0, XR, YR0, YR1, HR-8, HR+80); L.fin()
# bloc haut à droite : séchoir des huiles, sa terrasse et son lanterneau
HB = 700.; bc = (XR+XW1)/2; wb = XW1-XR
MK = pan((bc, YR1, 0), (0, 1, 0))
k1 = baie(-110, 120, 90, 170, 'arc', 14); k2 = baie(100, 120, 90, 170, 'arc', 14); k3 = baie(-30, 440, 130, 160, 'cintre'); k4 = baie(150, 500, 60, 60, 'rond')
mur(MK, wb, HB, [k1, k2, k3, k4], 'brique', 36, pas=260., detail=1); [eclairer(MK, b, 130+i, (3, 4), (.3, .8, .9)[i]) for i, b in enumerate((k1, k2, k3))]; oeil_de_boeuf(MK, k4, 12, .7)
soubassement(MK, wb, 70, 8, 'pierre', [], onglets='g'); corniche(MK, wb, HB-40, 30, 58, 'brique', 'g', 100); bandeau(MK, wb, 392, 'brique', 'dents'); chaine_angle(MK, wb, 70, HB-60, 'g', 'pierre')
MKg = pan((XR, (YR0+YR1)/2, 0), (-1, 0, 0)); k5 = baie(-60, 560, 70, 100, 'arc', 12); mur(MKg, lr, HB, [k5], 'brique', 34, pas=350.); eclairer(MKg, k5, 135, (2, 3), .6); corniche(MKg, lr, HB-40, 22, 58, 'brique', '', 140)
mur(pan((XW1, (YR0+YR1)/2, 0), (1, 0, 0)), lr, HB, [], 'brique', 30, pas=420., col=False)
MKa = pan((bc, YR0, 0)); k6 = baie(20, 520, 80, 110, 'arc', 14); mur(MKa, wb, HB, [k6], 'brique', 34, pas=300.); eclairer(MKa, k6, 136, (3, 3), .5); corniche(MKa, wb, HB-40, 24, 58, 'brique', 'g', 110)
terrasse(XR+4, XW1-4, YR0+4, YR1-4, HB-20, 48, 'bitume', 'brique', 'zinc', 22, col=False)
ventilateur((340, 1420, HB-20), 40, 110, (0, 1, 0)); citerne((560, 1760, HB-20), 85, 120, 70, graine=9)
souche((600, 1360, HB-20), 100, 56, 170, 3, 'brique', 'mixte', graine=22, fumee=1)
depot(XR+40, XW1-40, YR0+40, YR1-40, HB-17, 8, 'neige', 8)
L = Lot('Gaine_sechoir'); L.tube([(340, 1420, HB+60), (340, 1330, HB+60), (340, 1240, HB+40), (340, 1180, HB-60), (340, 1180, 460)], 24, 'tole', 10); L.col(XR, XW1, YR0, YR1, 0, 40); L.fin()

# =========================================================== venelle et rue des Cornues : ce qu'on frôle, ce qu'on entretient
# venelle : conduites de la réserve jusqu'au portail, à 3 m ; rapiéçages, casiers vides, lanterne
faisceau(MRg, lr-60, 318, (8.0, 5.0, 3.5), lyres=(), volants=(170.0,), y0=10, graine=7)
affiche(MRg, 150, 130, 'ref_greffe', 50, graine=11, y=0)
compteur(MRg, -110, 130, .7, genre='vapeur', graine=6)
applique(MRg, 296, 250, 'gaz', 45, groupe='rue')
auvent(MTg, -60, 330, 110, 34, graine=6)
rapiecage(MTg, 100, 290, 70, 50, 'tole_rouillee', 31); rapiecage(MTg, -130, 560, 60, 80, 'refractaire', 33)
rapiecage(MV, -200, 140, 90, 60, 'tole', 35); rapiecage(MV, 270, 90, 60, 80, 'tole_rouillee', 37)
affiche(MV, -130, 130, 'aff_cle', 36, graine=14, y=0)
L = Lot('Ratelier_venelle', MV)                                          # carcasses de capots rendus, à la dépose
for z in (150, 215): L.boite(-285, -170, -30, 2, z-2.5, z+2.5, 'fer_noir')
for u in (-283, -172): L.barreau((u, -28, 215), (u, 0, 250), 4, 4, 'fer_noir', UX)
for i, u in enumerate((-262, -228, -194)):
    L.rev([(13, 0), (15, 10), (13, 34), (6, 42)], (u, -16, 151.6), UZ, ('tole', 'cuivre', 'laiton_mat')[i], 10); L.rev([(15.6, 9), (15.6, 14)], (u, -16, 153), UZ, 'fer_noir', 10, False)
    doigts(L, Matrix.Translation((u, -16, 217)), 1.1, .5+.1*i, 'tole')
L.fin()
# rue des Cornues : condensation sur le séchoir, chariot à membres, banc
condenseur(MK, 215, 100, 390, n=2, r=9.0, pas=30.0, sail=22.0, graine=4)
faisceau(MR, 330, 322, (7.0, 4.5), lyres=(), volants=(-60.0,), x=250, y0=12, graine=9)
affiche(MK, -205, 150, 'tarif_bareme_dispensaire', 48, graine=16, y=0)
rapiecage(MK, 30, 300, 90, 56, 'tole_rouillee', 43); rapiecage(MR, -270, 320, 70, 60, 'zinc', 45)
L = Lot('Chariot_membres', MR)
L.boite(230, 370, -74, -14, 30, 36, 'tole'); [L.boite(u, u+6, -74, -14, 36, 62, 'fer_noir') for u in (230, 364)]
for u in (245, 355):
    for v in (-70, -18): L.rev([(16, -4), (16, 4)], (u, v, 16), UY, 'fonte', 12); L.cyl((u, v-6, 16), (u, v+6, 16), 3, 'acier', 6); L.cyl((u, v, 16), (u, v, 32), 2.4, 'fer_noir', 5)
for k, z in enumerate((46, 57)): membre(L, [(240+k*6, -58+k*22, z), (300, -44+k*10, z+2), (352-k*8, -56+k*20, z)], (10, 8, 6), ('laiton_mat', 'tole_rouillee')[k])
L.col(228, 372, -76, -12, 0, 74); L.fin()

# =========================================================== ancres de circulation, suie
ancre('chemin', (DX, -60, 0), id='e', liens='f')
ancre('chemin', (DX, 100, 0), id='f', liens='e,g')
ancre('chemin', (150, 180, 0), id='g', liens='f,h')
ancre('chemin', (0, 200, 0), id='h', liens='g,i')
ancre('chemin', (40, 520, 0), id='i', liens='h,j')
ancre('chemin', (-170, 560, 0), id='j', liens='i')

exporter(dict(titre='Atelier du greffeur', resume="Une tour où l'on hisse des membres gagés, un atelier à la vitrine de mains, un cabinet de comptes", fiche='docs/soins/mecaniciens-et-dispensaires.md', metier='greffeur'), taille=(1440, 0, 1440), tolerer=('Graduation',))
