"""Gare du rail aérien (VIL-TRANS-RAIL-04, dos de gare), posée sur le plancher des Presses : 26 x 14 x 18 m.
Repère : origine au milieu de la façade sud, z = 0 au plancher des Presses, +Y vers le nord. Le rail (pièce rail_aerien, travées de 12 m)
passe à y = 860 ; ses piles tombent à x = -600 et +600 et traversent les quais par des trémies. Plan de roulement à z = 900, plancher des
voitures à z = 700 : les quais sont à 700. La rame occupe y 722 à 998, z 585 à 940 : rien n'y entre.
Quatre corps : la tour d'horloge (sud-est, 18 m) avec la cabine d'aiguillage, la halle vitrée en berceau sur les deux quais,
la cage de fret à l'ouest (machine à vapeur, tambour, monte-charge des pièces brutes), la salle d'attente chauffée sous le quai.
Effort : voyageurs -> tôle de quai -> solives -> sommiers treillis -> colonnes de fonte -> plancher des Presses.
Vapeur : Capillaire sous le quai -> machine de fret -> échappement au-dessus du toit ; piquage -> radiateurs de la salle -> purge au pied.
Fumée : poêle de la salle -> conduit à l'est -> mitre au-dessus de la halle. Eau : chéneaux -> descentes -> caniveau.
Signal : leviers de la cabine -> tringles -> mâts à bras aux deux bouts du quai. Horloge : poids dans la tour -> train -> cadrans.
Entretien : l'aiguilleur (tringles, horloge), le guichetier (poêle, purge), la brigade de voie."""
import sys, os, bpy; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('gare_aerienne', 'structure'); pi = math.pi
G = 'fer_noir'; V_ = 'peinture_verte'; R_ = 'tole_rouillee'; LM = 'laiton_mat'; CR = 'peinture_creme'
ZQ = 700.                 # quais
YR = 860.                 # axe du rail
T = lambda x, y, z: Matrix.Translation((x, y, z))
_gc = garde_corps
def garde_corps(pts, **k): k['pas'] = max(k.get('pas', 190), 200); return _gc(pts, **k)
def fenetre_(M_, b, **k): return fenetre(M_, b, rideau=False, **k)
def bx(L, x0, x1, y0, y1, z0, z1, m, col=False, sans=''): L.boite(x0, x1, y0, y1, z0, z1, m, sans, col=col)

# =================================================================== 1. QUAIS
def dalle(x0, x1, y0, y1, g, pas=(130, 150)):
    plancher(x0, x1, y0, y1, ZQ, solives=False, pas=pas, graine=g)
# quai sud (montée) : y 420 à 716, découpé autour des piles (trémies) et de la trémie du monte-charge
dalle(-1300, -1235, 420, 655, 1); dalle(-1065, -635, 420, 655, 3); dalle(-1235, -1065, 420, 545, 2); dalle(-1235, -1065, 655, 662, 4)
dalle(-635, -555, 420, 655, 5); dalle(-555, 565, 420, 655, 6); dalle(565, 645, 420, 655, 7); dalle(645, 1300, 420, 655, 8)
for a, b, g in ((-1300, -635, 9), (-555, 565, 10), (645, 1300, 11)): dalle(a, b, 655, 716, g, (130, 61))
# quai nord (descente)
dalle(-560, 540, 1004, 1150, 12, (138, 146)); dalle(-640, -560, 1070, 1150, 13, (80, 80))
# rives : profilé en U, rivets, bande claire au bord de la voie
L = Lot('Rives')
for a, b in ((-1300, -635), (-555, 565), (645, 1300)):
    bx(L, a, b, 716, 720, ZQ-34, ZQ, G); bx(L, a, b, 700, 716, ZQ-.4, ZQ+.5, CR)
    L.couture((a+10, 720, ZQ-8), (b-10, 720, ZQ-8), 42, 1.6, 'acier', (0, 1, 0), True)
    bx(L, a, b, 712, 716, ZQ+.3, ZQ+1.2, 'acier_poli')
bx(L, -560, 540, 1000, 1004, ZQ-34, ZQ, G); bx(L, -560, 540, 1004, 1020, ZQ-.4, ZQ+.5, CR); bx(L, -560, 540, 1004, 1008, ZQ+.3, ZQ+1.2, 'acier_poli')
for x in (-1300, 1296): bx(L, x, x+4, 420, 716, ZQ-30, ZQ, G)
L.fin()
# solives et sommiers sous les quais
for y in (432, 540, 648):
    for a, b in ((-1300, -1235), (-1065, -635), (-555, 565), (645, 1300)) if y == 540 else ((-1300, -635), (-555, 565), (645, 1300)) if y > 505 else ((-1300, 1300),):
        poutre_i((a, y, ZQ-24), (b, y, ZQ-24), 22, 11, rivets_pas=0)
for x in np.arange(-1270, 1290, 160):
    if not (-1240 < x < -1060) and not (-640 < x < -550) and not (560 < x < 650): poutre_i((x, 424, ZQ-42), (x, 712, ZQ-42), 20, 10)
for x in (-505, -150, 207, 483): poutre_i((x, 1008, ZQ-42), (x, 1146, ZQ-42), 20, 10)
poutre_i((-560, 1020, ZQ-24), (540, 1020, ZQ-24), 22, 11); poutre_i((-560, 1140, ZQ-24), (540, 1140, ZQ-24), 22, 11)
# sommiers treillis porteurs et colonnes (le quai tient jusqu'au plancher des Presses)
poutre_treillis((-1280, 450, ZQ-82), (1290, 450, ZQ-82), 40, 16, G, pas=170)
poutre_treillis((-555, 1135, ZQ-82), (540, 1135, ZQ-82), 40, 16, G, pas=170)
for x in (-1280, -1010, -505, 457, 745, 1285): colonne((x, 450, 0), ZQ-82, 10, bras=2, l_bras=70, cannelee=False, n=8)
for x in (-505, -150, 207, 483): colonne((x, 1135, 0), ZQ-82, 9, bras=0, cannelee=False, n=6)
for x in (-950, -310, 330, 810, 1130): colonne((x, 640, 0), ZQ-40, 8, bras=0, cannelee=False, n=6)
L = Lot('Croix_quai')
for a, b in ((-1280, -1010), (745, 1010), (1010, 1285)):
    for p, q in (((a, 30), (b, 590)), ((b, 30), (a, 590))): L.barreau((p[0], 462, p[1]), (q[0], 462, q[1]), 5, 2.4, G, haut=UY)
L.boulon((-1145, 461.5, 310), (0, -1, 0), 6, R_); L.boulon((877, 461.5, 310), (0, -1, 0), 6, R_); L.fin()

# =================================================================== 2. ESCALIER DOUBLE
# grande volée ouest : deux rampes et un repos
def volee(x, y, z, sens, larg, n, h, g, gc='gd'):
    """sens : +1 monte vers l'est, -1 vers l'ouest"""
    M = T(x, y, z)@Matrix.Rotation(-sens*pi/2, 4, 'Z'); escalier(M, larg, n, (h, g), mat='plaque_sol', gc=gc, genre='tube')
H1 = 350./18
volee(-120, 262, 0, -1, 196, 18, H1, 26)
plancher(-708, -588, 164, 360, 350, pas=(120, 100), solives=False, graine=21)
volee(-708, 262, 350, -1, 196, 18, H1, 26)
plancher(-1300, -1176, 164, 420, ZQ, pas=(124, 128), solives=False, graine=22)
garde_corps([(-592, 162, 350), (-706, 162, 350)]); garde_corps([(-592, 362, 350), (-706, 362, 350)])
garde_corps([(-1178, 164, ZQ), (-1296, 164, ZQ), (-1296, 505, ZQ)], pas=170)
L = Lot('Porte_repos')
for x in (-716, -580):
    for y in (172, 352): bx(L, x-7, x+7, y-7, y+7, 0, 348, G, col=True); bx(L, x-13, x+13, y-13, y+13, 0, 6, 'fonte'); L.rivets([(x, y-7.4, z) for z in (40, 120, 260, 320)], (0, -1, 0), 2, 'acier')
    L.barreau((x, 172, 20), (x, 352, 320), 5, 2.4, G, haut=UX); L.barreau((x, 352, 20), (x, 172, 320), 5, 2.4, G, haut=UX)
for x, y in ((-1290, 176), (-1186, 176)): bx(L, x-8, x+8, y-8, y+8, 0, ZQ-4, G, col=True); bx(L, x-14, x+14, y-14, y+14, 0, 7, 'fonte')
L.barreau((-1290, 176, 30), (-1186, 176, 340), 6, 2.4, G, haut=UY); L.barreau((-1186, 176, 30), (-1290, 176, 340), 6, 2.4, G, haut=UY)
L.barreau((-1290, 176, 340), (-1186, 176, 660), 6, 2.4, G, haut=UY); L.barreau((-1186, 176, 340), (-1290, 176, 660), 6, 2.4, G, haut=UY)
bx(L, -1300, -1176, 170, 182, 336, 344, G); bx(L, -1300, -1176, 170, 182, 672, ZQ-2, G)
L.fin()
# escalier est en épingle : monte vers l'est, repos, revient vers l'ouest
volee(200, 118, 0, 1, 132, 18, H1, 26)
plancher(668, 818, 52, 368, 350, pas=(150, 108), solives=False, graine=23)
volee(668, 302, 350, -1, 132, 18, H1, 26)
plancher(60, 200, 236, 420, ZQ, pas=(140, 92), solives=False, graine=24)
garde_corps([(670, 52, 350), (815, 52, 350), (815, 366, 350), (670, 366, 350)])
garde_corps([(198, 236, ZQ), (62, 236, ZQ), (62, 418, ZQ)])
L = Lot('Porte_est')
for x, y, h in ((678, 60, 346), (808, 60, 346), (808, 360, 346), (678, 360, 346), (192, 416, ZQ-4), (192, 242, ZQ-4), (432, 242, 500)):
    bx(L, x-6, x+6, y-6, y+6, 0, h, G, col=True); bx(L, x-11, x+11, y-11, y+11, 0, 6, 'fonte')
for y in (60, 360): L.barreau((678, y, 20), (808, y, 330), 5, 2.4, G, haut=UY); L.barreau((808, y, 20), (678, y, 330), 5, 2.4, G, haut=UY)
L.barreau((808, 60, 30), (808, 360, 320), 5, 2.4, G, haut=UX)
L.barreau((192, 416, ZQ-190), (192, 250, ZQ-20), 7, 4, G, haut=UX); L.barreau((192, 242, ZQ-190), (76, 242, ZQ-20), 7, 4, G, haut=UY)
bx(L, 62, 200, 236, 248, ZQ-16, ZQ-2, G); bx(L, 186, 198, 236, 424, ZQ-16, ZQ-2, G); bx(L, 64, 76, 236, 424, ZQ-16, ZQ-2, G)
L.fin()
# escalier de service du quai nord, à l'arrière : monte vers l'ouest
volee(560, 1262, 0, -1, 150, 18, H1, 26)
plancher(-28, 92, 1187, 1337, 350, pas=(120, 150), solives=False, graine=25)
volee(-28, 1262, 350, -1, 150, 18, H1, 26)
plancher(-620, -496, 1150, 1337, ZQ, pas=(124, 94), solives=False, graine=26)
garde_corps([(90, 1335, 350), (-26, 1335, 350)]); garde_corps([(90, 1189, 350), (-26, 1189, 350)])
garde_corps([(-498, 1337, ZQ), (-618, 1337, ZQ), (-618, 1074, ZQ), (-572, 1074, ZQ)]); garde_corps([(-558, 1066, ZQ), (-558, 1008, ZQ)])
L = Lot('Porte_nord')
for x, y, h in ((-20, 1196, 346), (84, 1196, 346), (-20, 1328, 346), (84, 1328, 346), (-608, 1326, ZQ-4), (-508, 1326, ZQ-4), (-608, 1160, ZQ-4)):
    bx(L, x-7, x+7, y-7, y+7, 0, h, G, col=True); bx(L, x-12, x+12, y-12, y+12, 0, 6, 'fonte')
L.barreau((-608, 1326, 30), (-508, 1326, 650), 6, 2.4, G, haut=UY); L.barreau((-508, 1326, 30), (-608, 1326, 650), 6, 2.4, G, haut=UY)
L.fin()
# garde-corps des rives de quai (hors paliers et mâts)
garde_corps([(-1176, 424, ZQ), (58, 424, ZQ)], pas=240); garde_corps([(204, 424, ZQ), (998, 424, ZQ)], pas=260); garde_corps([(1122, 424, ZQ), (1296, 424, ZQ)], pas=174)
garde_corps([(1296, 424, ZQ), (1296, 712, ZQ)]); garde_corps([(-494, 1146, ZQ), (538, 1146, ZQ)], pas=260); garde_corps([(538, 1146, ZQ), (538, 1006, ZQ)])
garde_corps([(-1239, 541, ZQ), (-1061, 541, ZQ), (-1061, 662, ZQ)]); garde_corps([(-1239, 541, ZQ), (-1239, 662, ZQ), (-1061, 662, ZQ)])
# collerettes autour des piles du rail
for px in (-600, 600):
    garde_corps([(px-38, 712, ZQ), (px-38, 652, ZQ), (px+48, 652, ZQ), (px+48, 712, ZQ)], pas=80)

# =================================================================== 3. LA HALLE
HX0, HX1, HZ = -900., 760., 1150.
_av = set(bpy.data.objects)
faite = verriere_halle(HX0, HX1, 430, 1170, HZ, fleche=300, pas=236, lanterneau=True, allumee=.35, graine=4, detail=1)
# dessous : verre sale uniforme (le damier de lueurs se lisait comme un carrelage peint)
_nv = [o for o in bpy.data.objects if o not in _av and o.type == 'MESH']
_vs = next(o for o in _nv if o.name.endswith('vitre_sale')).data.materials[0]
for o in _nv:
    if o.name.split('.')[0].endswith(('trou', 'lueur')): o.data.materials.clear(); o.data.materials.append(_vs); o.pop('intensite', None)
CX = (-880, -623, -347, -70, 207, 483, 740)
for x in CX:
    colonne((x, 455, ZQ), HZ-ZQ-52, 11, bras=2, l_bras=70, n=8, cannelee=False)
    colonne((x, 1150, 0), HZ-52, 12, bras=2, l_bras=70, n=6, cannelee=False)
for y in (455, 1150): poutre_treillis((HX0, y, HZ-54), (HX1, y, HZ-54), 40, 20, V_, pas=160)
L = Lot('Sabots_halle')
for x in CX:
    for y, s in ((455, -1), (1150, 1)):
        bx(L, x-12, x+12, y-14, y+14, HZ-16, HZ-8, G)
        L.barreau((x, y, HZ-150), (x, y-s*120, HZ-20), 7, 4, G, haut=UX) if x not in (-623, 483) else None
L.fin()
# fermes en arc ajourées sous le verre, tirants, poinçon à boule, pannes
L = Lot('Fermes_halle'); _w, _f, _yc = 370., 300., 800.; _Ra = (_w*_w+_f*_f)/(2*_f); _am = math.asin(_w/_Ra)
def _C(x, t, e): return (x, _yc+(_Ra+e)*math.sin(t), HZ+_f-_Ra+(_Ra+e)*math.cos(t))
_A = np.linspace(-_am, _am, 13)
for x in (HX0+6, *CX[1:-1], HX1-6):
    L.tube([_C(x, t, -13) for t in _A], 6, V_, 4, False, True)
    L.tube([_C(x, t*.95, -62-10*math.cos(t*1.2)) for t in _A], 5, CR, 3, False, True)
    for i in range(2, 11): L.barreau(_C(x, _A[i]*.95, -62-10*math.cos(_A[i]*1.2)), _C(x, (_A[i]+_A[i+(-1 if i % 2 else 1)])/2, -14), 3.4, 3, G, haut=UX, bouts=False)
    z_ = HZ+105
    L.cyl((x, _yc-300, z_-52), (x, _yc, z_), 2.2, G, 5); L.cyl((x, _yc+300, z_-52), (x, _yc, z_), 2.2, G, 5)
    L.cyl((x, _yc, z_), (x, _yc, HZ+_f-70), 3, G, 5); L.rev([(1, -16), (9, -8), (9, 0), (3, 6)], (x, _yc, z_), UZ, LM, 8)
for t in (-_am*.66, -_am*.33, _am*.33, _am*.66):
    p_, q_ = _C(HX0, t, -16), _C(HX1, t, -16); L.barreau(p_, q_, 7, 5, G, haut=UY)
L.fin()
# descentes d'eau des chéneaux
L = Lot('Descentes')
for x, y in ((-880, 1170), (740, 1170), (740, 436), (-880, 436)):
    z0 = 0 if y > 800 else ZQ
    L.tube(coudes([(x+16, y+(-12 if y < 800 else 10), HZ-6), (x+16, y+(-4 if y < 800 else 4), HZ-70), (x+16, y, z0+28), (x+16, y+(-20 if y < 800 else 20), z0+8)], 9), 5.5, 'zinc', 8)
    for z in np.arange(z0+90, HZ-80, 190): L.rev([(7.4, -3), (7.4, 3)], (x+16, y, z), UZ, G, 8, False); bx(L, x+4, x+18, y-3, y+3, z-2, z+2, G)
L.fin()

# =================================================================== 4. LA TOUR D'HORLOGE
TX, TY0, TW = 1030., 40., 140.        # axe x, façade, demi-côté
F = faces(2*TW, 2*TW, x=TX, y=TY0); AV, DR, AR, GA = (F[k][0] for k in ('avant', 'droite', 'arriere', 'gauche'))
HS = 1360.
pend = baie(0, 110, 120, 440, 'cintre', verre='verre')
def fentes(zz): return [baie(-46, zz, 38, 120, 'cintre'), baie(46, zz, 38, 120, 'cintre')]
cab_av = baie(0, 780, 190, 190, 'arc', 30, verre='verre')
s1 = baie(0, 1080, 70, 170, 'cintre')
mur(AV, 280, HS, [pend, cab_av, s1], mat='brique', ep=34, interieur='brique', suie=None, chants='gd')
cab_d = baie(0, 780, 160, 190, 'arc', 26, verre='verre'); bas_d = baie(0, 140, 80, 190, 'cintre'); hd = baie(0, 1080, 70, 170, 'cintre')
mur(DR, 280, HS, [bas_d, cab_d, hd], mat='brique', ep=34, interieur='brique', chants='')
porte_c = baie_porte(-30, 'P3', z=ZQ); f1 = baie(78, 800, 56, 150, 'cintre', verre='verre'); hr = baie(0, 1080, 70, 170, 'cintre')
mur(AR, 280, HS, [porte_c, f1, hr], mat='brique', ep=34, interieur='brique', chants='gd')
pied = baie_porte(44, 'P2'); cab_g = baie(0, 780, 150, 190, 'arc', 26, verre='verre'); hg = baie(0, 1080, 70, 170, 'cintre'); mid = baie(0, 430, 100, 150, 'rond')
mur(GA, 280, HS, [pied, cab_g, hg, mid], mat='brique', ep=34, interieur='brique', chants='')
fenetre_(AV, pend, petits=(2, 4), usure=0, fond=False, allumee=0, graine=1)
for M_, b, g in ((AV, cab_av, 2), (DR, cab_d, 3), (GA, cab_g, 4), (AR, f1, 5)): fenetre_(M_, b, petits=(3, 3), fond=False, graine=g, usure=.1)
for M_, b, g in ((AV, s1, 6), (DR, hd, 7), (AR, hr, 8), (GA, hg, 9), (DR, bas_d, 10)): fenetre_(M_, b, petits=(2, 4), graine=g, allumee=.5)
oeil_de_boeuf(GA, mid, 3, .7)
porte(AR, porte_c, 'ouverte', V_, vers='interieur', fond=False, graine=3)
porte(GA, pied, 'fermee', 'peinture_bleue', graine=4, matricule='G1', fond=True)
for M_ in (AV, DR, AR, GA):
    og = 'gd'
    soubassement(M_, 280, 82, 7, 'pierre', baies=[pied, pend] if M_ is GA or M_ is AV else [], onglets=og, detail=1)
    bandeau(M_, 280, 640, 'pierre', 'larmier', baies=[b for b in (pend,) if M_ is AV], onglets=og)
    bandeau(M_, 280, 1030, 'pierre', 'dents', onglets=og)
    corniche(M_, 280, HS-52, sail=38, h=76, genre='brique', onglets=og, pas=70)
for M_ in (AV, AR):
    for c in 'gd': chaine_angle(M_, 280, 82, HS-54, c, 'pierre', 26, 3)
# planchers : cabine d'aiguillage et palier haut
plancher(TX-118, TX+118, TY0+22, TY0+258, ZQ, pas=(118, 118), solives=True, graine=31)
plancher(TX-118, TX+118, TY0+22, TY0+258, 1010, pas=(118, 118), solives=True, col=False, graine=32)
# passerelle cabine -> quai
plancher(TX-28, TX+88, TY0+258, 424, ZQ, pas=(114, 80), solives=True, graine=33)
garde_corps([(TX-28, TY0+284, ZQ), (TX-28, 420, ZQ)], genre='croix'); garde_corps([(TX+88, TY0+284, ZQ), (TX+88, 420, ZQ)], genre='croix')

# -- la cabine : six leviers d'aiguille et de signal, tringles par le plancher
L = Lot('Leviers'); yl = TY0+70
bx(L, TX-108, TX+108, yl-20, yl+20, ZQ, ZQ+8, 'fonte', col=False); bx(L, TX-108, TX+108, yl-14, yl+14, ZQ+8, ZQ+26, G, col=True)
for i in range(6):
    x = TX-90+36*i; a = .28 if i in (1, 4) else -.22; p = V3((x, yl, ZQ+20)); q = p+V3((0, 100*math.sin(a), 100*math.cos(a)))
    L.barreau(p, q, 7, 3.4, 'peinture_rouge' if i < 2 else ('peinture_noire' if i < 4 else 'peinture_bleue'), haut=UX)
    L.cyl(q-V3((0, 0, 4)), q+V3((0, 20*math.sin(a), 20*math.cos(a))), 2.6, LM, 8); L.rev([(9, -4), (9, 4)], p, UX, 'bronze', 10)
    bx(L, x-8, x+8, yl-24, yl-18, ZQ+28, ZQ+38, LM)
L.fin()
ancre('interaction', (TX-54, yl+52, ZQ+104), (0, -1, 0), action='manoeuvrer_aiguille'); ancre('poste', (TX, yl+80, ZQ), (0, -1, 0), metier='aiguilleur')
suspension((TX, TY0+150, 1008), 70, 100, 7, 'logis')
# registre des rames et gong
L = Lot('Pupitre_cabine'); bx(L, TX+66, TX+116, TY0+150, TY0+230, ZQ+92, ZQ+98, 'zinc'); bx(L, TX+112, TX+120, TY0+150, TY0+230, ZQ+40, ZQ+92, G)
L.barreau((TX+70, TY0+190, ZQ+92), (TX+116, TY0+190, ZQ+40), 6, 4, G); bx(L, TX+72, TX+104, TY0+160, TY0+200, ZQ+98, ZQ+101, 'fer_blanc')
L.rev([(3, 0), (12, -3), (15, -8), (15.5, -10)], (TX-90, TY0+262, 952), -UY, 'bronze', 12, False); bx(L, TX-93, TX-87, TY0+256, TY0+262, 950, 968, G)
L.fin()

# -- le mouvement d'horloge : balancier et poids visibles derrière la grande baie
L = Lot('Cage_horloge'); bx(L, TX-118, TX+118, TY0+92, TY0+100, 0, 640, 'peinture_creme', col=False)
for x in (-52, 52): bx(L, TX+x-3, TX+x+3, TY0+40, TY0+92, 100, 586, G)
bx(L, TX-118, TX+118, TY0+22, TY0+98, 580, 596, 'fonte'); bx(L, TX-118, TX+118, TY0+22, TY0+98, 92, 106, 'fonte')
bx(L, TX-60, TX+60, TY0+68, TY0+92, 520, 530, G)
L.fin()
L = Lot('Balancier'); px_, py_, pz_ = TX, TY0+52, 560
L.cyl((px_, py_, pz_), (px_, py_, 245), 2.2, 'acier_poli', 8); L.rev([(36, -5), (38, 0), (36, 5)], (px_, py_, 222), UY, LM, 20); L.rev([(14, -7), (14, 7)], (px_, py_, 222), UY, 'bronze', 14)
L.cyl((px_-10, py_, pz_-6), (px_+10, py_, pz_-6), 3, G, 8); anime(L.fin(), Matrix(), (px_, py_, pz_), (0, 1, 0), 'bat', .11, .5, nom='pendule')
L = Lot('Axe_pendule'); L.cyl((px_, py_-12, pz_), (px_, TY0+92, pz_), 4, G, 8); L.fin()
L = Lot('Poids'); bx(L, TX-48, TX-24, TY0+40, TY0+66, 150, 270, 'fonte'); [bx(L, TX-50, TX-22, TY0+38, TY0+68, z, z+4, LM) for z in (160, 205, 250)]; L.cyl((TX-36, TY0+53, 270), (TX-36, TY0+53, 440), 1, 'acier', 6)
anime(L.fin(), Matrix(), (TX-36, TY0+53, 210), (0, 0, 1), 'glisse', .02, 30, nom='poids')
L = Lot('Cable_poids'); L.cyl((TX-36, TY0+53, 400), (TX-36, TY0+53, 586), 1, 'acier', 6); L.fin()
train_mural(dec(AV, y=40), 14, 470, dents=(20, 40, 16), angles=(8., -70.), tours=.08, m=.8, marge=8, detail=0, grille=False)
lampe((TX, TY0+44, 500), 140, (1, .66, .3), 5, d=(0, .7, -1), angle=170, groupe='atelier')

# -- étage des cadrans : encorbellement, quatre cadrans, flèche de zinc
ZK0, ZK1, KW = HS+24, 1610., 162.
cy = TY0+TW
L = Lot('Fut_cadrans')
for s in (-1, 1):
    for t in (-1, 1): bx(L, TX+s*KW-14, TX+s*KW+14, cy+t*KW-14, cy+t*KW+14, ZK0, ZK1, 'fonte'); L.rivets([(TX+s*KW, cy+t*KW-14.5 if t < 0 else cy+t*KW+14.5, z) for z in np.arange(ZK0+20, ZK1, 40)], (0, t, 0), 2.6, LM)
bx(L, TX-KW+10, TX+KW-10, cy-KW+10, cy+KW-10, ZK0, ZK1, 'peinture_verte')
for z, e, m in ((ZK0-14, 22, 'pierre'), (ZK1, 26, 'zinc'), (ZK1+14, 36, 'zinc')): bx(L, TX-KW-e, TX+KW+e, cy-KW-e, cy+KW+e, z, z+14, m)
L.fin()
for M_ in (AV, DR, AR, GA):
    L = Lot('Consoles_tour', M_)
    for x in (-108, -36, 36, 108): L.prisme([(0, 0), (40, 56), (40, 70), (0, 70)], 12, 'fonte', Matrix.Translation((x-6, 0, HS-46))@Matrix(((0,0,1,0), (-1,0,0,0), (0,1,0,0), (0,0,0,1))), True)
    L.fin()
for i, (M_, _) in enumerate(F.values()):
    D = dec(M_, y=-(KW-10-TW)+1, z=(ZK0+ZK1)/2); R = 100.
    L = Lot('Cadran_gare', D)
    L.rev([(R, 0), (R, 4)], (0, 0, 0), -UY, 'email_blanc', 24)
    L.tube([(R*1.02*math.cos(a), -6, R*1.02*math.sin(a)) for a in np.arange(24)*pi/12], 5, LM, 5, True)
    L.tube([(R*1.14*math.cos(a), -1, R*1.14*math.sin(a)) for a in np.arange(24)*pi/12], 3.4, G, 4, True)
    for k in range(12):
        a = k*pi/6; u, v = math.sin(a), math.cos(a); L.barreau((u*R*.74, -5, v*R*.74), (u*R*.92, -5, v*R*.92), 9 if k % 3 == 0 else 4.5, 2, 'encre', haut=UY)
    L.rev([(9, 0), (9, 7), (7, 9), (2, 12)], (0, -3, 0), -UY, LM, 10); L.fin()
    for nom_, lg, w, y, a0, v in (('h', 52, 11, -8, -pi/3+.1, 1/43200.), ('m', 82, 7, -11, pi*.42, 1/3600.)):
        L = Lot('Aiguille_'+nom_, D); u, q = math.sin(a0), math.cos(a0); L.barreau((-u*18, y, -q*18), (u*lg, y, q*lg), w, 2, 'peinture_noire', haut=UY); L.rev([(w*.9, -1), (w*.9, 1)], (u*lg*.72, y, q*lg*.72), UY, 'peinture_noire', 8)
        anime(L.fin(), D, (0, y, 0), (0, 1, 0), 'tourne', v, nom='aig_'+nom_+str(i))
    lampe(D@V3((0, -55, R+18)), 45, (1, .7, .36), 5, d=D.to_3x3()@V3((0, .5, -1)), angle=150, groupe='signal') if i in (0, 3) else None
    L = Lot('Abat_cadran', D); L.cyl((0, -4, R+32), (0, -40, R+34), 2.4, G, 6); L.rev([(4, 9), (10, 2), (18, -6)], (0, -44, R+30), V3((0, .3, 1)), V_, 12, False); L.rev([(3.5, -3), (3, 3), (6, 10)], (0, -43, R+27), UZ, ('lampe', 1.), 8); L.fin()
# flèche à quatre pans, lucarnes d'aération, épi et girouette
def pan4(z0, r0, z1, r1, mat, L):
    P = [(TX+s*r, cy+t*r, z) for r, z in ((r0, z0), (r1, z1)) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; L.add(mat, P, [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)]+[(7, 6, 5, 4)])
L = Lot('Fleche'); pan4(ZK1+28, KW+34, ZK1+60, KW-20, 'zinc', L); pan4(ZK1+60, KW-20, 1740, 34, 'zinc', L)
for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1)): L.tube([(TX+s*(KW+34), cy+t*(KW+34), ZK1+28), (TX+s*(KW-20), cy+t*(KW-20), ZK1+60), (TX+s*34, cy+t*34, 1740)], 5, 'cuivre', 6)
for t in (.22, .46, .7):
    z = ZK1+60+(1740-ZK1-60)*t; r = KW-20-(KW-54)*t
    for s, u in ((-1, 0), (1, 0), (0, -1), (0, 1)): bx(L, TX+s*r-(2 if s else r*.86), TX+s*r+(2 if s else r*.86), cy+u*r-(2 if u else r*.86), cy+u*r+(2 if u else r*.86), z-1.4, z+1.4, 'cuivre')
L.rev([(38, 1740), (30, 1752), (10, 1756), (7, 1772), (14, 1778), (6, 1786), (2.4, 1788), (1.6, 1800)], (TX, cy, 0), UZ, LM, 12)
L.fin()
L = Lot('Girouette'); L.barreau((TX-40, cy, 1768), (TX+36, cy, 1768), 3, 3, G); L.add('cuivre', [(TX+18, cy, 1760), (TX+52, cy, 1752), (TX+44, cy, 1768), (TX+52, cy, 1786), (TX+18, cy, 1778)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)]); L.rev([(1, 0), (5, 8), (.2, 18)], (TX-40, cy, 1768), -UX, LM, 8); L.fin()
boite_col((TX, cy, (ZK0+1760)/2), (2*KW, 2*KW, 1760-ZK0))

# =================================================================== 5. SALLE D'ATTENTE CHAUFFÉE (sous le quai)
SX0, SX1, SY0, SY1, SH = -490., 450., 462., 830., 330.
Fs = pan(((SX0+SX1)/2, SY0, 0)); l = SX1-SX0; cx = (SX0+SX1)/2
pt = baie_porte(60-cx, 'P3', imposte=55)
fs = [baie(x-cx, 95, w, h, 'arc', 24, verre='verre') for x, w, h in ((-372, 150, 185), (-175, 190, 185), (275, 150, 185))]
mur(Fs, l, SH, [pt]+fs, mat='brique_vernissee', ep=36, interieur='brique_vernissee', chants='gd', arcs='brique')
porte(Fs, pt, 'ouverte', V_, vers='interieur', fond=False, graine=8)
for i, b in enumerate(fs): fenetre_(Fs, b, petits=(3 if i != 1 else 4, 3), fond=False, graine=20+i, usure=.14, allumee=0)
soubassement(Fs, l, 80, 6, 'pierre', baies=[pt]+fs)
bandeau(Fs, l, 312, 'pierre', 'dents')
Bk = pan(((SX0+SX1)/2, SY1, 0), (0, 1, 0)); bk = [baie(x, 110, 110, 160, 'arc', 20) for x in (-280, 40, 300)]
mur(Bk, l, SH, bk, mat='brique', ep=36, interieur='brique_vernissee', chants='gd')
for i, b in enumerate(bk): fenetre_(Bk, b, petits=(3, 3), graine=30+i, allumee=.4)
for x, d, side in ((SX0, (-1, 0, 0), 'o'), (SX1, (1, 0, 0), 'e')):
    M_ = pan((x, (SY0+SY1)/2, 0), d); pl = SY1-SY0; b = baie(0, 110, 120, 160, 'arc', 20, verre='verre')
    mur(M_, pl-72, SH, [b], mat='brique', ep=36, interieur='brique_vernissee', chants=''); fenetre_(M_, b, petits=(3, 3), fond=False, graine=40 if side == 'o' else 41)
    soubassement(M_, pl, 80, 6, 'pierre')
voutains(SX0+4, SX1-4, SY0+4, SY1-4, SH-2, pas=130, fleche=12)
L = Lot('Toit_salle'); bx(L, SX0-6, SX1+6, SY0-6, SY1+6, SH+34, SH+40, 'zinc'); bx(L, SX0, SX1, SY0, SY1, SH+20, SH+35, 'bitume'); L.fin()
sol_carreau(SX0+22, SX1-22, SY0+22, SY1-22, .6, col=False, graine=5)
ancre('porte', (60, SY0-10, 0), (0, -1, 0), classe='P3', largeur=100, vers='interieur')
ancre('chemin', (60, 380, 0), id='g_seuil', liens='g_salle'); ancre('chemin', (60, 600, 0), id='g_salle', liens='g_seuil,g_guichet'); ancre('chemin', (250, 640, 0), id='g_guichet', liens='g_salle')
# fronton cintré au-dessus de la porte : la salle cesse d'être une caisse
def _extr(L, P, y0, y1, m):
    n = len(P); V = [(x, y0, z) for x, z in P]+[(x, y1, z) for x, z in P]
    L.add(m, V, [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)])
_arc = [(60+150*math.cos(a), 430+125*math.sin(a)) for a in np.linspace(0, pi, 13)]
L = Lot('Fronton')
_extr(L, [(-90, 342), (210, 342)]+_arc, SY0-4, SY0+24, 'brique')
L.tube([(x, SY0+8, z+4) for x, z in _arc], 9, 'pierre', 6, False, True)
for x in (-96, 196): bx(L, x, x+20, SY0-10, SY0+28, 342, 446, 'pierre'); L.rev([(9, 0), (13, 12), (5, 24), (.4, 46)], (x+10, SY0+9, 446), UZ, LM, 8)
bx(L, -100, 220, SY0-10, SY0+28, 338, 350, 'pierre')
L.rev([(9, 0), (6, 12), (13, 22), (3, 36), (1, 66)], (60, SY0+8, 556), UZ, LM, 8)
L.rev([(52, 0), (52, 8)], (60, SY0-4, 446), -UY, 'fonte', 20)
L.fin()
L = Lot('Cadran_salle'); L.rev([(40, 0), (40, 5)], (60, SY0-11, 446), -UY, 'email_blanc', 20)
L.tube([(60+43*math.cos(a), SY0-14, 446+43*math.sin(a)) for a in np.arange(20)*pi/10], 4, LM, 4, True)
for a in np.linspace(-.25*pi, 1.25*pi, 9): L.barreau((60+27*math.cos(a), SY0-16, 446+27*math.sin(a)), (60+36*math.cos(a), SY0-16, 446+36*math.sin(a)), 3.4, 2, 'peinture_rouge' if a < .25*pi else 'encre', haut=UY)
L.barreau((60, SY0-16.6, 446), (60-22, SY0-16.6, 446+22), 5, 2, 'peinture_noire', haut=UY); L.rev([(5, 0), (3, 4)], (60, SY0-17, 446), -UY, LM, 8); L.fin()
# cheminée de la salle : chapeau de ventilation sur le toit
L = Lot('Aerateurs_salle')
for x, h in ((-330, 96), (330, 70)):
    L.cyl((x, 640, SH+36), (x, 640, SH+36+h), 15, 'tole', 10); L.rev([(19, 0), (34, 14), (30, 26), (2, 40)], (x, 640, SH+26+h), UZ, 'cuivre', 12); L.rev([(18, -3), (18, 3)], (x, 640, SH+48), UZ, G, 10)
L.fin()
# marquise de fonte et de verre : 90 cm de saillie sur la porte et les baies
L = Lot('Marquise'); ya, yb_ = SY0+4, SY0-92; za, zb_ = 318., 284.
P_ = [(-170, ya, za), (290, ya, za), (290, yb_, zb_), (-170, yb_, zb_)]
L.add('vitre_sale', P_, [(0, 1, 2, 3), (3, 2, 1, 0)])
for x in np.linspace(-170, 290, 7): L.barreau((x, ya, za+2), (x, yb_, zb_+2), 6, 5, V_, haut=UX)
for x in (-170, -16, 136, 290): L.barreau((x, ya, 236), (x, yb_+18, zb_), 5, 4, G, haut=UX); L.tube([(x, ya-4, 296), (x, ya-24, 292), (x, ya-30, 272), (x, ya-18, 262)], 2, LM, 5)
L.barreau((-172, yb_, zb_), (292, yb_, zb_), 8, 7, V_, haut=UZ); L.barreau((-170, ya-2, za), (290, ya-2, za), 6, 6, G, haut=UZ)
for x in np.arange(-166, 290, 30): L.add('zinc', [(x, yb_-3, zb_-3), (x+24, yb_-3, zb_-3), (x+12, yb_-3, zb_-22)], [(0, 2, 1), (0, 1, 2)])
L.fin()
panneau('tarif_jetons', (148, SY0-2, 165), (0, -1, 0), 42)
# mobilier : bancs à Veine contre le mur nord et le pignon ouest
banc_veine(pan((0, SY1-24, 0)), -330, 180, graine=1); banc_veine(pan((0, SY1-24, 0)), -80, 190, graine=2)
# guichet : cage de fonte et grille, l'ouvré se tient derrière
L = Lot('Guichet'); gx, gy = 250., 700.
bx(L, gx-130, gx+150, gy, gy+10, 0, 105, 'peinture_verte', col=True); bx(L, gx-138, gx+158, gy-18, gy+16, 105, 111, 'zinc'); L.cyl((gx-138, gy-18, 108), (gx+158, gy-18, 108), 3, LM, 8)
for k in range(5): a = gx-126+56*k; L.bosse(a, a+40, 18, 86, 3, 'peinture_creme', 2, gy+.6)
bx(L, gx-132, gx-122, gy, gy+10, 111, 290, G, col=True); bx(L, gx+142, gx+152, gy, gy+10, 111, 290, G, col=True)
for x in np.arange(gx-112, gx+142, 18):
    z0 = 150 if gx-34 < x < gx+34 else 111
    L.cyl((x, gy+5, z0), (x, gy+5, 232), 1.3, 'bronze' , 6)
bx(L, gx-132, gx+152, gy+1, gy+9, 232, 242, G); bx(L, gx-36, gx+36, gy, gy+8, 144, 152, LM); bx(L, gx-132, gx+152, gy-2, gy+12, 290, 300, 'fonte')
bx(L, gx-30, gx+30, gy-22, gy+2, 110.5, 113, 'acier_poli')
bx(L, gx-130, gx-126, gy+10, SY1-22, 0, 240, 'peinture_verte', col=True)
bx(L, gx-60, gx+80, SY1-52, SY1-24, 0, 200, 'tole', col=True)
for z in (50, 100, 150):
    for x in np.arange(gx-52, gx+70, 24): bx(L, x, x+18, SY1-55, SY1-52, z, z+38, 'fer_blanc'); L.boulon((x+9, SY1-55, z+32), (0, -1, 0), 1.6, LM)
L.fin()
boite_col((gx+10, gy+5, 180), (284, 12, 140))
L = Lot('Composteur'); bx(L, gx+60, gx+92, gy-14, gy+14, 111, 132, 'fonte'); L.cyl((gx+76, gy, 132), (gx+76, gy, 150), 3, 'acier', 8); L.rev([(8, 0), (9, 5), (.3, 10)], (gx+76, gy, 150), UZ, LM, 10); L.cyl((gx+92, gy, 122), (gx+112, gy, 140), 2.4, 'acier', 6); L.fin()
ancre('interaction', (gx, gy-42, 112), (0, 1, 0), action='acheter_course'); ancre('poste', (gx, gy+52, 0), (0, -1, 0), metier='guichetier')
for k, (x, y) in enumerate(((gx, 640), (gx-85, 625), (gx-175, 620))): ancre('file', (x, y, 0), (0, 1, 0), rang=k)
affiche(pan((0, gy-2, 0)), gx, 248, 'aff_nuit', 80, graine=3)
# poêle, conduit et radiateur
L = Lot('Poele'); px, py = 405., 560.
L.rev([(26, 0), (30, 8), (30, 14), (24, 20), (30, 50), (30, 78), (20, 98), (11, 110)], (px, py, 0), UZ, 'fonte', 14); L.rev([(31.4, 0), (31.4, 6)], (px, py, 52), UZ, LM, 14, False)
bx(L, px-12, px+12, py-33, py-27, 24, 46, G); bx(L, px-8, px+8, py-34, py-33, 29, 40, ('lueur', 1.))
L.tube(coudes([(px, py, 108), (px, py, 290), (SX1+40, py, 290), (SX1+40, py, ZQ+30), (SX1+40, py+50, ZQ+200), (SX1+40, py+60, 1180)], 18), 9, 'tole', 8)
L.col(px-30, px+30, py-30, py+30, 0, 110); L.fin()
lampe((px-10, py-46, 34), 40, (1, .45, .15), 4, groupe='logis')
# conduit de fumée : continue au-dessus de la halle, haubané à la colonne
L = Lot('Conduit'); xc_, yc_ = SX1+40, py+60
L.cyl((xc_, yc_, 1180), (xc_, yc_, 1520), 11, 'tole', 10)
for z in (700, 900, 1120, 1300, 1420, 1505): L.rev([(13.4, -3), (13.4, 3)], (xc_, yc_, z), UZ, G, 10)
L.rev([(8, 0), (20, 10), (20, 14), (6, 30), (.4, 32)], (xc_, yc_, 1517), UZ, 'tole_rouillee', 10)
for s in (-1, 1): L.cyl((xc_, yc_, 1500), (xc_+s*110, yc_, 1390), .8, 'acier', 4)
for z in (900, 1096): bx(L, xc_-3, 483+4, yc_-3, yc_+3, z-2, z+2, G)
L.fin()
L = Lot('Colliers_conduit'); L.barreau((483, 455, 900), (xc_, yc_, 900), 3, 3, G); L.barreau((483, 455, 1096), (xc_, yc_, 1096), 3, 3, G); L.fin()
vapeur((xc_, yc_, 1556), (0, 0, 1), .9, .35, 1.0, 'fumee')
for x in (-200, 180): suspension((x, 610, SH-2), 74, 90, 7, 'logis')
# radiateur sous fenêtres
L = Lot('Radiateur')
for x in np.arange(-440, -310, 14): L.cyl((x, SY0+32, 14), (x, SY0+32, 76), 5.2, 'fonte', 8)
L.cyl((-446, SY0+32, 20), (-306, SY0+32, 20), 4, 'fonte', 8); L.cyl((-446, SY0+32, 70), (-306, SY0+32, 70), 4, 'fonte', 8)
for x in (-440, -316): bx(L, x-3, x+3, SY0+28, SY0+36, 0, 18, 'fonte')
L.tube(coudes([(-446, SY0+32, 70), (-466, SY0+32, 70), (-466, SY0+32, SH-6)], 8), 3.4, 'laine_laitier', 7); L.col(-450, -302, SY0+24, SY0+40, 0, 78); L.fin()
L = Lot('Robinet_radiateur'); L.cyl((-466, SY0+32, 120), (-466, SY0+20, 120), 2, 'laiton', 6); L.rev([(6.5, -1), (6.5, 1)], (-466, SY0+19, 120), UY, 'laiton', 8); L.fin()

# =================================================================== 6. LA CAGE DE FRET (ouest) : machine, tambour, monte-charge
MP = pan((0, 0, 0))
machine_a_volant(MP, -905, 0, r=112, y=575, tours=.4, cote=1, detail=1)
boite_col((-905, 580, 118), (240, 90, 236))
boite_col((-700, 580, 70), (190, 90, 140))
# socle de la machine
L = Lot('Socle_machine'); bx(L, -1045, -560, 535, 625, 0, 10, 'pierre'); [L.boulon((x, 540, 10), UZ, 3, 'acier') for x in (-1030, -940, -860, -780, -690, -580)]; L.fin()
# poulie motrice sur l'arbre et tambour de levage
zv = 112*1.06
o = tour('Poulie_menante', [(5, -8), (28, -8), (26, -4), (26, 4), (28, 8), (5, 8)], repere((-905, 520, zv), (0, -1, 0)), 'fonte', 20); rotor(o, .4)
o = tour('Tambour', [(6, -22), (58, -22), (58, -15), (50, -13), (50, 13), (58, 15), (58, 22), (6, 22)], repere((-1060, 520, 455), (0, -1, 0)), 'fonte', 24); p_ = rotor(o, .2)
L = Lot('Rayons_tambour'); [L.boite(-4, 4, -23.4, -22, -52, 52, 'peinture_rouge', T=T(-1060, 520, 455)@Matrix.Rotation(a, 4, 'Y')) for a in (0, pi/3, 2*pi/3)]; attacher(L.fin(), p_)
L = Lot('Courroie')
a0, a1 = V3((-905, 520, zv)), V3((-1060, 520, 455)); d = (a1-a0).normalized(); n_ = V3((-d.z, 0, d.x))
for s in (-1, 1):
    k = (56-27)/(a1-a0).length; q = n_*s*math.sqrt(1-k*k)-d*k; L.barreau(a0+q*27, a1+q*56, 1.6, 12, 'mailles', haut=UY)
L.fin()
L = Lot('Chaise_tambour')
for x in (-1100, -1020):
    bx(L, x-6, x+6, 540, 556, 0, 462, G, col=True); bx(L, x-14, x+14, 532, 564, 0, 8, 'fonte'); bx(L, x-10, x+10, 532, 556, 440, 472, 'bronze')
L.cyl((-1112, 520, 455), (-1012, 520, 455), 6, 'acier_poli', 10); bx(L, -1110, -1096, 514, 548, 446, 464, G); bx(L, -1024, -1010, 514, 548, 446, 464, G)
L.barreau((-1100, 548, 20), (-1020, 548, 420), 5, 3, G, haut=UY); L.fin()
monte_charge(pan((0, 662, 0)), -1150, 4, ZQ, l=140, prof=108, periode=52, charge='caisses', detail=1)
L = Lot('Cable_tambour'); L.tube([(-1060, 520, 505), (-1062, 560, 640), (-1110, 610, ZQ+200), (-1150, 610, ZQ+262)], 1.2, 'acier', 5); L.fin()
L = Lot('Pylone_fret')
for x in (-1246, -1054):
    bx(L, x-6, x+6, 662, 678, 0, 1000, G, col=True); bx(L, x-12, x+12, 658, 682, 0, 9, 'fonte')
for i, z in enumerate(np.linspace(40, 940, 5)):
    bx(L, -1246, -1054, 664, 676, z, z+10, G)
    if i < 4: L.barreau((-1246, 674, z+10), (-1054, 674, z+235), 5, 2.4, G, haut=UY); L.barreau((-1054, 674, z+10), (-1246, 674, z+235), 5, 2.4, G, haut=UY)
L.fin()
ancre('interaction', (-1150, 480, 110), (0, 1, 0), action='appeler_monte_charge')
# la grande roue de la relève, en laiton, sur le même arbre : on la voit de la rue
_y = 462.; _M = repere((-905, _y, zv), (0, -1, 0))
roue('Roue_levage', 2.0, 56, 12, _M, LM, tours=.4, trou=7, bras=5)
M2, ph = engrener(_M, 2.0, 56, 14, math.radians(38), 0.)
roue('Pignon_levage', 2.0, 14, 12, M2@Matrix.Rotation(ph, 4, 'Z'), 'bronze', tours=-.4*56/14, trou=7)
_p2 = M2.translation
# jante de levage à gorge, rayons rouges : le grand cercle qu'on lit depuis la rue, sur le même arbre
_c = V3((-905, _y+16, zv)); L = Lot('Jante_levage')
L.tube([_c+V3((106*math.cos(a), 0, 106*math.sin(a))) for a in np.arange(24)*pi/12], 6.5, LM, 5, True)
for a in np.arange(6)*pi/3+.3: L.barreau(_c, _c+V3((103*math.cos(a), 0, 103*math.sin(a))), 11, 6, 'peinture_rouge', haut=UY)
L.rev([(14, -7), (14, 7)], _c, UY, 'fonte', 10); anime(L.fin(), Matrix(), tuple(_c), (0, -1, 0), 'tourne', .4, nom='jante_levage')
L = Lot('Chaise_roue')
L.cyl((-905, _y-22, zv), (-905, 524, zv), 7.6, 'acier_poli', 10); L.cyl((_p2.x, _y-20, _p2.z), (_p2.x, _y+44, _p2.z), 4.4, 'acier_poli', 8)
for c_, r_ in ((V3((-905, _y, zv)), 17), (V3((_p2.x, _y, _p2.z)), 12)):
    L.rev([(r_, 0), (r_, 9), (r_*.5, 13)], c_+V3((0, -8, 0)), -UY, 'fonte', 12); L.rev([(r_*.8, 0), (r_*.8, 12)], c_+V3((0, 24, 0)), UY, 'bronze', 10)
for x, z_ in ((-905, zv), (_p2.x, _p2.z)): bx(L, x-10, x+10, _y+24, _y+40, 0, z_-4, 'fonte', col=True); bx(L, x-20, x+20, _y+18, _y+46, 0, 8, 'pierre')
bx(L, -905-6, _p2.x+6, _y+28, _y+36, 40, 50, G)
L.fin()
boite_col((-902, 468, 108), (226, 40, 216))
ancre('interaction', (-830, 390, 110), (0, 1, 0), action='graisser_roue')
suspension((-860, 450, 610), 300, 90, 6, 'atelier'); L = Lot('Tige_susp'); L.cyl((-860, 450, 600), (-860, 450, 640), 1.6, G, 5); L.fin()
# échappement de la machine : colonne qui monte à l'ouest de la halle
L = Lot('Echappement_fret')
L.tube(coudes([(-665, 575, 190), (-665, 575, 250), (-960, 640, 270), (-975, 690, 300), (-975, 690, 1338)], 18), 9, 'laine_laitier', 8)
for z in (380, 520, ZQ+20, 880, 1060, 1200, 1320): L.rev([(11, -3), (11, 3)], (-975, 690, z), UZ, G, 10)
L.rev([(9, 0), (22, 18), (24, 56), (18, 66), (10, 72), (10, 96), (16, 100), (.4, 112)], (-975, 690, 1330), UZ, 'tole', 12)
bx(L, -1054, -975, 670, 694, 996, 1004, G); bx(L, -1054, -975, 670, 694, 836, 844, G)
L.fin()
vapeur((-975, 690, 1440), (0, 0, 1), 1.4, .4, 1.6, rythme=.8)
# Capillaire d'arrivée : sous le quai, depuis le rail
L = Lot('Capillaire_gare')
L.tube(coudes([(-576, 1008, 190), (-576, 960, 190), (-600, 884, 190), (-600, 800, 190), (-560, 640, 190), (-640, 575, 130), (-690, 575, 115)], 14), 7, 'laine_laitier', 8)
L.tube(coudes([(-600, 800, 190), (-600, 800, 560), (-560, 660, 572), (SX0-12, SY0+32, 572), (SX0-12, SY0+32, 300), (-466, SY0+32, 300)], 14), 4.4, 'laine_laitier', 7)
bx(L, -606, -594, 866, 900, 180, 200, G); bx(L, -584, -568, 1000, 1016, 180, 200, G)
L.fin()
robinet((-600, 800, 260), UZ, (-1, 0, 0), 7)
cadran(repere((-600, 792, 330), (0, -1, 0)), 9, 10, 8, 4.4, divisions=10, animer=(.05, .9))
L = Lot('Piquage'); L.cyl((-600, 800, 330), (-600, 785, 330), 2.4, LM, 6); L.rev([(8, -1.5), (8, 1.5)], (-600, 787, 330), UY, LM, 12); L.fin()
L = Lot('Purge_salle'); L.tube(coudes([(SX0-12, SY0+32, 300), (SX0-12, SY0+32, 60)], 6), 2.4, 'cuivre', 6); L.rev([(8, 0), (10, 6), (10, 34), (4, 40)], (SX0-12, SY0+32, 24), UZ, 'fonte', 10); L.cyl((SX0-12, SY0+32, 36), (SX0-30, SY0+14, 24), 2.2, 'cuivre', 6); bx(L, SX0-22, SX0-2, SY0+20, SY0+44, 0, 26, 'pierre'); L.fin()
vapeur((SX0-31, SY0+13, 23), (-1, -.5, -.3), .4, .1, 1.0, rythme=.12)

# -- la loge de levage : quatrième corps, sur quatre poteaux, pignon à l'ouest, potence à palan
L = Lot('Loge_levage')
X0, X1, Y0, Y1, Z0, Z1, ZF = -1258., -1056., 505., 678., 1050., 1215., 1345.
for x in (-1246, -1054):
    bx(L, x-6, x+6, 506, 518, ZQ, Z0, G, col=True); bx(L, x-6, x+6, 662, 678, 1000, Z0, G)
    L.barreau((x, 512, Z0-10), (x, 670, ZQ+240), 5, 2.4, G, haut=UX)
bx(L, X0-6, X1+6, Y0-6, Y1+4, Z0-10, Z0+4, G)
bx(L, X0, X1, Y0, Y1, Z0, Z1, 'tole', sans='-z')
for x in np.arange(X0, X1+1, (X1-X0)/4): bx(L, x-4, x+4, Y0-3, Y0+2, Z0, Z1, G); L.rivets([(x, Y0-3.4, z) for z in (Z0+20, Z0+80, Z0+140)], (0, -1, 0), 2, 'acier')
bx(L, X0-3, X1+3, Y0-3, Y0+2, Z0+56, Z0+64, G)
for x in (-1200, -1110): bx(L, x-24, x+24, Y0-2.4, Y0, Z0+78, Z0+140, ('lueur', .5)); bx(L, x-1.6, x+1.6, Y0-4, Y0-2, Z0+76, Z0+142, G); bx(L, x-27, x+27, Y0-4, Y0-2, Z0+108, Z0+111, G)
bx(L, X0+40, X0+100, Y0-3.6, Y0, Z0+8, Z0+52, R_)
ym = (Y0+Y1)/2
L.add('zinc', [(X0-14, Y0-22, Z1-4), (X1+14, Y0-22, Z1-4), (X1+14, ym, ZF), (X0-14, ym, ZF)], [(0, 1, 2, 3)])
L.add('zinc', [(X0-14, Y1+14, Z1-4), (X1+14, Y1+14, Z1-4), (X1+14, ym, ZF), (X0-14, ym, ZF)], [(3, 2, 1, 0)])
for x, q in ((X0, (0, 1, 2)), (X1, (2, 1, 0))): L.add('peinture_verte', [(x, Y0, Z1), (x, Y1, Z1), (x, ym, ZF+1)], [q[::-1]])
L.cyl((X0-14, ym, ZF), (X1+14, ym, ZF), 4, 'cuivre', 8)
for x in (X0-14, X1+14): L.tube([(x, Y0-22, Z1-4), (x, ym, ZF+1), (x, Y1+14, Z1-4)], 3, 'cuivre', 5)
L.rev([(7, 0), (3, 8), (9, 16), (1, 36), (.4, 60)], (X0+20, ym, ZF), UZ, LM, 8)
# potence : la charge descend à l'ouest, hors du quai
L.barreau((X0+20, ym, Z1+44), (X0-44, ym, Z1+44), 10, 16, G, haut=UZ); L.barreau((X0, ym, Z0+40), (X0-38, ym, Z1+38), 7, 5, G, haut=UY)
L.rev([(14, -4), (14, 4)], (X0-38, ym, Z1+34), UY, 'fonte', 12); L.cyl((X0-40, ym, Z1+30), (X0-40, ym, 880), 1.1, 'acier', 5)
L.rev([(5, 0), (9, 6), (7, 16), (2, 22)], (X0-40, ym, 862), UZ, 'fonte', 8); bx(L, X0-44, X0-36, ym-26, ym+26, 846, 852, G)
for y in (ym-24, ym+24): L.cyl((X0-40, ym, 866), (X0-40, y, 850), .7, 'acier', 4)
bx(L, X0-44, X0-32, ym-24, ym+24, 812, 848, 'fer_blanc')
L.fin()
_c = V3(((X0+X1)/2, ym, ZF+92))
L = Lot('Molette'); L.tube([_c+V3((74*math.cos(a), 0, 74*math.sin(a))) for a in np.arange(20)*pi/10], 7, G, 6, True); L.tube([_c+V3((64*math.cos(a), -2, 64*math.sin(a))) for a in np.arange(20)*pi/10], 2.6, LM, 4, True)
for a in np.arange(6)*pi/3: L.barreau(_c, _c+V3((71*math.cos(a), 0, 71*math.sin(a))), 9, 5, 'peinture_rouge', haut=UY)
L.rev([(13, -9), (13, 9)], _c, UY, 'fonte', 10); anime(L.fin(), Matrix(), tuple(_c), (0, 1, 0), 'tourne', .12, nom='molette')
L = Lot('Chevalet_molette'); L.cyl(_c-UY*24, _c+UY*24, 5, 'acier_poli', 8)
for y in (ym-22, ym+22):
    for s in (-1, 1): L.barreau((_c.x+s*66, y, ZF-12), (_c.x, y, _c.z), 9, 7, G, haut=UY)
    L.barreau((_c.x-40, y, ZF+32), (_c.x+40, y, ZF+32), 6, 5, G, haut=UY)
    bx(L, _c.x-78, _c.x+78, y-6, y+6, ZF-20, ZF-6, G)
for x in (_c.x-74, _c.x+74): bx(L, x-5, x+5, ym-26, ym+26, ZF-22, ZF-12, G); bx(L, x-4, x+4, ym-4, ym+4, Z1-10, ZF-18, G)
L.cyl((_c.x-73, ym, _c.z), (X0-40, ym, Z1+52), 1.1, 'acier', 4)
L.fin()
boite_col(((X0+X1)/2, ym, (Z0+Z1)/2), (X1-X0, Y1-Y0, Z1-Z0))

# -- pignon de la halle sur la rue : lunette vitrée et roue de la relève
L = Lot('Pignon_sud'); px, py, pz, R = -70., 436., HZ+2, 205.
A = np.linspace(0, pi, 17); P = lambda a, q, yy: (px-q*math.cos(a), yy, pz+q*math.sin(a)*1.12)
L.add('vitre_sale', [P(a, R-12, py+3) for a in A], [tuple(range(len(A)))]); L.add(('lueur', .14), [P(a, R-14, py+10) for a in A], [tuple(range(len(A)))])
for q, t, m in ((R, 9, V_), (R-18, 3.4, G), (R*.36, 4, LM)): L.tube([P(a, q, py) for a in A], t, m, 6, False, True)
L.tube([P(a, R+12, py-4) for a in A], 4, 'cuivre', 6, False, True)
for a in A[2:-2:2]: L.barreau(P(a, R*.36, py), P(a, R-6, py), 5, 4, G, haut=UY)
bx(L, px-R-18, px+R+18, py-10, py+8, pz-10, pz+6, G)
L.rivets([P(a, R, py-9.4) for a in A[1:-1]], (0, -1, 0), 2.6, LM)
for s in (-1, 1): bx(L, px+s*R-12, px+s*R+12, py-12, py+12, pz-4, pz+54, 'fonte'); L.rev([(10, 0), (13, 10), (5, 20), (.4, 40)], (px+s*R, py, pz+54), UZ, LM, 8)
L.rev([(12, 0), (6, 10), (12, 22), (3, 34), (1.2, 64)], (px, py, pz+R*1.12+4), UZ, LM, 8)
L.fin()
o = roue('Roue_releve', 2.0, 20, 6, repere((px-28, py-10, pz+42), (0, -1, 0)), LM, tours=.05, trou=8, bras=5)
M2, ph = engrener(repere((px-28, py-10, pz+42), (0, -1, 0)), 2.0, 20, 12, 0.)
roue('Pignon_releve', 2.0, 12, 6, M2@Matrix.Rotation(ph, 4, 'Z'), 'bronze', tours=-.05*20/12, trou=5)
L = Lot('Axes_releve')
for x in (px-28, px+4): L.rev([(12, 0), (12, 5), (5, 8)], (x, py-12, pz+42), -UY, 'fonte', 10)
for x in (px-28, px+4): L.cyl((x, py+1, pz+42), (x, py-16, pz+42), 4, 'acier_poli', 8); L.barreau((x, py, pz), (x, py, pz+42), 7, 4, G, haut=UY)
L.fin()
for x in (-760, 560):
    ventilateur((x, 800, faite-6), 30, 60, (0, -1, 0), 1.0)

# =================================================================== 7. SIGNAUX À BRAS ET TRINGLERIE
def semaphore(x, sens, nom_, phase):
    y = 668. if x > 0 else 708.; L = Lot('Mat_'+nom_)
    bx(L, x-7, x+7, y-7, y+7, ZQ, ZQ+10, 'fonte', col=False); L.cyl((x, y, ZQ), (x, y, 1290), 5.5, G, 10); L.col(x-6, x+6, y-6, y+6, ZQ, 1000)
    for z in (ZQ+90, 960, 1130): L.rev([(7.4, -3), (7.4, 3)], (x, y, z), UZ, LM, 10)
    L.rev([(8, 0), (9, 5), (4, 10), (1, 26)], (x, y, 1290), UZ, LM, 10)
    bx(L, x-13, x+13, y-9, y+9, 1196, 1232, 'fonte'); L.rev([(10, 0), (10, 5), (7.4, 6)], (x-sens*4, y-9, 1214), -UY, 'fonte', 14, False); L.rev([(10.4, .5), (7.6, 3), (5, 7), (.3, 8)], (x-sens*4, y-9, 1214), -UY, 'signal_rouge', 12, False)
    for z in np.arange(ZQ+180, 1180, 40): L.cyl((x-12, y+6, z), (x+12, y+6, z), 1.1, 'acier', 5)
    for s in (-1, 1): L.cyl((x+s*12, y+6, ZQ+140), (x+s*12, y+6, 1180), 1.2, G, 5); bx(L, x+min(0, s*13), x+max(0, s*13), y+3, y+8, 1170, 1176, G)
    bx(L, x-13, x+13, y, y+8, ZQ+140, ZQ+146, G); L.fin()
    lampe((x-sens*4, y-22, 1214), 30, (1, .12, .05), 6, groupe='signal')
    B = Lot('Bras_'+nom_)
    P = lambda u, w: (x+sens*u, y-13, 1262+w)
    for u0, u1, h0, h1, m, e in ((0, 128, 13, 17, 'peinture_rouge', 0), (86, 104, 15.6, 16.4, 'email_blanc', .4), (-44, 0, 6, 6, G, .1)):
        pts = [P(u0, -h0), P(u1, -h1), P(u1, h1), P(u0, h0)]; B.add(m, [(a, b-e, c) for a, b, c in pts]+[(a, b+2+e, c) for a, b, c in pts], [(0,1,2,3), (7,6,5,4), (0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0)] if sens > 0 else [(3,2,1,0), (4,5,6,7), (1,5,4,0), (2,6,5,1), (3,7,6,2), (0,4,7,3)])
    B.cyl((x, y-17, 1262), (x, y-4, 1262), 3.4, LM, 8); B.boite(x-sens*44-7, x-sens*44+7, y-15, y-9, 1246, 1278, 'fonte')
    anime(B.fin(), Matrix(), (x, y-13, 1262), (0, 1, 0), 'bat', .4, .04, phase, nom='bras_'+nom_)
    L = Lot('Tringle_'+nom_); L.cyl((x-sens*26, y-9, 1256), (x-sens*7, y-7, ZQ+30), .9, 'acier', 5); L.cyl((x-sens*7, y-7, ZQ+30), (x-sens*7, y-7, ZQ-70), .9, 'acier', 5); L.fin()
semaphore(-1010, -1, 'ouest', 0.); semaphore(1262, -1, 'est', .5)
L = Lot('Tringlerie')
for k, x1 in enumerate((-1010, 1256)):
    y = 440+k*14; L.tube(coudes([(TX-40+k*30, TY0+70, ZQ+10), (TX-40+k*30, TY0+70, ZQ-60), (TX-40+k*30, y, ZQ-60), (x1, y, ZQ-60), (x1, 661 if x1 > 0 else 701, ZQ-60), (x1, 661 if x1 > 0 else 701, ZQ-50)], 8), 1.3, 'acier', 5)
    for x in np.arange(min(TX, x1)+90, max(TX, x1)-30, 240): bx(L, x-3, x+3, y-4, y+4, ZQ-62, ZQ-40, 'bronze')
L.fin()

# =================================================================== 8. LE QUAI : bancs, horloge suspendue, lampes, plaques
for x, g in ((-250, 2), (370, 3)): banc_veine(pan((0, 430, ZQ), (0, 1, 0)), -x, 170, graine=g)
# pas de banc au quai de descente : 146 cm, on le dégage
# horloge de quai à double face, pendue au sommier
L = Lot('Horloge_quai'); hx, hy, hz = 80., 455., 992.
L.cyl((hx, hy, HZ-40), (hx, hy, hz+44), 3, G, 8); L.rev([(46, -13), (48, -9), (48, 9), (46, 13)], (hx, hy, hz), UX, V_, 24)
for s in (-1, 1):
    L.rev([(39, 0), (39, 2)], (hx+s*13, hy, hz), UX*s, 'email_blanc', 24)
    L.tube([(hx+s*16, hy+41*math.cos(a), hz+41*math.sin(a)) for a in np.arange(24)*pi/12], 2.6, LM, 6, True)
    for k in range(12): a = k*pi/6; L.barreau((hx+s*15.2, hy+28*math.cos(a), hz+28*math.sin(a)), (hx+s*15.2, hy+35*math.cos(a), hz+35*math.sin(a)), 2.4, 1, 'encre', haut=UX)
    L.barreau((hx+s*17, hy, hz), (hx+s*17, hy+17, hz+12), 3.4, 1.2, 'peinture_noire', haut=UX); L.barreau((hx+s*17.6, hy, hz), (hx+s*17.6, hy-6, hz+31), 2.4, 1.2, 'peinture_noire', haut=UX); L.rev([(3, 0), (1.5, 3)], (hx+s*17.6, hy, hz), UX*s, LM, 8)
L.fin()
# lampes de la halle
for x in (-623, -208, 345): lanterne((x, 610, HZ+40), 80, 100, 9, groupe='rue'); L = Lot('Potence_lampe'); L.cyl((x, 610, HZ+40), (x, 610, faite-40), .8, G, 5); L.fin()
lampe((-70, 1090, HZ-60), 70, (1, .66, .3), 8, groupe='rue'); L = Lot('Bras_lampe_nord'); L.cyl((-70, 1150, HZ-60), (-70, 1090, HZ-60), 1.8, G, 6); L.rev([(3, 6), (14, -5)], (-70, 1090, HZ-62), UZ, V_, 8, False); L.rev([(4, -4), (2.5, 14)], (-70, 1090, HZ-68), UZ, ('lampe', 1.), 6); L.fin()
# lampes du rez-de-chaussée
applique(AV, -100, 300, 'gaz', 90, 9, 36, 2); applique(GA, -92, 265, 'col', 70, 8, 34, 3)
applique(Fs, -60-cx, 268, 'abat', 90, 9, 34, 4)
reverbere((-1270, 120, 0), 330, (1, 0, 0), 'lanterne', 90, 10)
# plaques et avis
L = Lot('Panneau_nom')
bx(L, -370, 130, 414, 422, ZQ-118, ZQ-50, 'peinture_bleue'); bx(L, -376, 136, 412, 420, ZQ-54, ZQ-44, LM); bx(L, -376, 136, 412, 420, ZQ-124, ZQ-114, LM)
for x in (-350, 110): bx(L, x-3, x+3, 419, 448, ZQ-56, ZQ-50, G); bx(L, x-3, x+3, 419, 448, ZQ-118, ZQ-112, G); bx(L, x-4, x+4, 444, 452, ZQ-120, ZQ-44, G)
L.rivets([(x, 413.6, z) for x in np.arange(-362, 130, 61) for z in (ZQ-60, ZQ-108)], (0, -1, 0), 2, LM)
L.fin()
texte('TROIS-MARTEAUX', repere((-120, 414.1, ZQ-84), (0, -1, 0)), 42, 'email_blanc', .5)
texte('PAYEZ EN BAS', repere((-120, 414.1, ZQ-107), (0, -1, 0)), 14, 'email_blanc', .5)
plaque_id((-716, 165.3, 180), (0, -1, 0), [('GARE 17', 7), ('FONDERIE', 3)], 40, 22)
affiche(Fs, -268-cx, 135, 'aff_veille', 60, graine=5); affiche(Fs, 160-cx, 128, 'coup_lampes', 62, graine=6)
affiche(Fs, 388-cx, 150, 'cons_je_monte', 58, graine=7)
affiche(GA, -80, 130, 'aff_quarante', 70, graine=2); affiche(AV, -108, 140, 'aff_livret_perdu', 40, graine=4)
affiche(DR, -90, 150, 'cons_cable_110', 36, graine=8); compteur(DR, 92, 140, .55, graine=9); 
boite_livrets(AV, 100, 215, 4); fusibles(GA, -104, 190, (2, 2), 3)
# câbles et descente sur la tour
L = Lot('Cable_tour'); L.tube(coudes([(TX+120, TY0-4, 164), (TX+128, TY0-4, 230), (TX+128, TY0-4, 660), (TX+136, TY0-10, 700), (TX+136, TY0-10, 1000)], 8), 1.6, G, 5)
for z in (300, 480, 800, 940): bx(L, TX+122, TX+142, TY0-12, TY0+2, z-2, z+2, LM)
L.fin()
descente(DR, 118, 30, HS-55, 5.5, graine=3)
# réparations et dépôts
rapiecage(AV, -82, 600, 60, 40, 'brique', 3); rapiecage(AR, -100, 250, 56, 90, R_, 5); rapiecage(DR, 70, 500, 64, 44, R_, 7); rapiecage(Fs, -470-cx, 250, 44, 52, R_, 9)
depot(-1040, -900, 540, 560, 10, 3, 'cendre', 2); depot(-1284, -1240, 140, 190, 2, 5, 'cendre', 3); depot(670, 800, 60, 120, 350.2, 2, 'cendre', 5); depot(-700, -600, 180, 260, 350.2, 2, 'cendre', 6)
# seuil du monte-charge et caniveau d'eau de pluie le long de la façade
L = Lot('Seuil_fret'); bx(L, -1228, -1072, 510, 660, 0, 8, 'plaque_sol'); L.fin()
L = Lot('Caniveau')
def cani(x0, x1, y0, y1):
    bx(L, x0, x1, y0, y1, 0, 2, G)
    if x1-x0 > y1-y0:
        for x in np.arange(x0+10, x1-3, 88): bx(L, x, x+4, y0+2, y1-2, 1.6, 3, 'fonte')
    else:
        for y in np.arange(y0+10, y1-3, 88): bx(L, x0+2, x1-2, y, y+4, 1.6, 3, 'fonte')
cani(-1290, 900, 130, 152); cani(-1290, -1268, 152, 700); cani(186, 208, 30, 130); cani(-130, -110, 130, 146); cani(360, 386, 62, 130); cani(600, 620, 110, 130); cani(-716, -700, 152, 178); cani(668, 690, 52, 130); cani(332, 418, 70, 92); cani(198, 334, 74, 84)
for x, y in ((-880, 1190), (740, 1190)): bx(L, x-6, x+36, y-20, y+6, 0, 2, G)
L.fin()
# au pied : bornes, caisses de pièces brutes, coffre à sable
for p in ((-118, 140, 0), (196, 36, 0), (890-12, 46, 0),): chasse_roue(p)
L = Lot('Caisses')
for x, y, w, h, m in ((-1270, 590, 58, 52, G), (-1270, 520, 50, 44, R_), (-1268, 586, 44, 40, 'tole'), (610, 130, 70, 48, R_), (614, 134, 48, 40, G)):
    z = 52 if (x, y) == (-1268, 586) else (48 if (x, y) == (614, 134) else 0)
    bx(L, x-w/2, x+w/2, y-w/2, y+w/2, z, z+h, m, col=True)
    for zz in (z+6, z+h-8): bx(L, x-w/2-1.4, x+w/2+1.4, y-w/2-1.4, y+w/2+1.4, zz, zz+3, 'fonte')
    L.rivets([(x+u, y-w/2-1.6, z+h-6.5) for u in (-w*.3, 0, w*.3)], (0, -1, 0), 1.5, 'acier')
L.fin()
L = Lot('Coffre_sable'); bx(L, 330, 420, 60, 110, 4, 52, 'peinture_verte', col=True); bx(L, 326, 424, 56, 114, 52, 58, 'tole')
for x in (336, 414): bx(L, x-5, x+5, 62, 108, 0, 5, G)
bx(L, 368, 382, 55, 61, 40, 50, LM); L.fin()
ancre('assise', (375, 58, 58), (0, -1, 0))
# le quai : levier de la butée à cliquet, bascule des voyageurs, tableau des départs, avis, rustines
L = Lot('Butee'); bx(L, 500, 560, 672, 708, ZQ, ZQ+9, 'fonte', col=True)
p0, p1 = V3((530, 690, ZQ+8)), V3((512, 682, ZQ+108)); L.barreau(p0, p1, 6, 3.4, 'peinture_rouge', haut=UY); L.cyl(p1-V3((2, 1, 10)), p1+V3((-4, -2, 18)), 2.6, LM, 8)
L.tube([(530+30*math.cos(a), 690, ZQ+9+30*math.sin(a)) for a in np.linspace(.3, pi-.3, 7)], 1.8, 'acier', 5)
L.tube([(531, 690, ZQ+30), (545, 712, ZQ+4), (545, 712, ZQ-30)], 1.4, 'acier', 5); L.fin()
ancre('interaction', (500, 640, ZQ+100), (0, 1, 0), action='lacher_butee')
L = Lot('Bascule'); bx(L, -470, -390, 610, 690, ZQ, ZQ+7, 'acier_poli', col=True); bx(L, -436, -424, 596, 610, ZQ, ZQ+130, 'fonte'); L.rev([(20, -5), (22, 0), (20, 5)], (-430, 603, ZQ+146), UY, 'fonte', 16); L.rev([(17, 5), (17, 6)], (-430, 603, ZQ+146), UY, 'email_blanc', 16)
L.barreau((-430, 609.2, ZQ+146), (-421, 609.2, ZQ+156), 2, 1, 'peinture_noire', haut=UY); L.tube([(-430+19*math.cos(a), 609, ZQ+146+19*math.sin(a)) for a in np.arange(16)*pi/8], 1.8, LM, 4, True); L.fin()
ancre('interaction', (-430, 650, ZQ+8), (0, -1, 0), action='se_peser')
L = Lot('Tableau_departs'); tx_, ty_ = -130., 447.
for x in (tx_-52, tx_+52): bx(L, x-3, x+3, ty_-3, ty_+3, ZQ, ZQ+205, G); bx(L, x-8, x+8, ty_-8, ty_+8, ZQ, ZQ+5, 'fonte')
bx(L, tx_-55, tx_+55, ty_-2, ty_+3, ZQ+128, ZQ+200, 'peinture_noire'); bx(L, tx_-58, tx_+58, ty_-4, ty_+5, ZQ+198, ZQ+206, LM)
L.fin()
plaque_id((tx_, ty_+2.9, ZQ+165), (0, 1, 0), [('COURSE 0,3 TH', 11), ('DUE MÊME RATÉE', 7)], 100, 58)
for x in (207,):
    L = Lot('Support_avis'); bx(L, x-24, x+24, 463, 468, ZQ+128, ZQ+172, 'tole'); bx(L, x-5, x+5, 456, 464, ZQ+140, ZQ+160, G); L.fin()
    plaque_id((x, 467.9, ZQ+150), (0, 1, 0), [('RECULEZ OU PAYEZ', 4)], 44, 36)
L = Lot('Rustines_quai')
for x, y, w, h, m in ((-860, 560, 90, 70, R_), (-40, 640, 70, 44, 'zinc'), (420, 540, 110, 60, R_), (860, 600, 64, 80, 'zinc'), (-300, 1070, 80, 50, R_)):
    bx(L, x-w/2, x+w/2, y-h/2, y+h/2, ZQ-.5, ZQ+1, m); L.rivets([(x+u*(w/2-6), y+v*(h/2-6), ZQ+1) for u in (-1, 0, 1) for v in (-1, 1)], (0, 0, 1), 2, 'acier')
L.fin()
L = Lot('Sabliere'); bx(L, 660, 730, 440, 490, ZQ, ZQ+62, 'peinture_verte', col=True); L.add('tole', [(656, 436, ZQ+70), (734, 436, ZQ+70), (734, 494, ZQ+60), (656, 494, ZQ+60)], [(0, 1, 2, 3)]); bx(L, 656, 734, 436, 494, ZQ+58, ZQ+62, G)
L.rev([(9, 0), (13, 22), (14, 24)], (752, 462, ZQ), UZ, 'fer_blanc', 10); bx(L, 729, 744, 459, 465, ZQ+8, ZQ+12, G); L.fin()
depot(-900, -780, 480, 530, ZQ+.3, 2, 'cendre', 11); depot(960, 1100, 600, 660, ZQ+.3, 2, 'cendre', 12)
# portillons à péage au pied des deux volées : on paie en bas
def portillon(x, y, s, nom_):
    """borne à fente sur le côté du passage, bras à trois branches court (le passage garde 80 cm), s : sens du bras selon Y"""
    L = Lot('Portillon_'+nom_)
    bx(L, x-17, x+17, y-13, y+13, 0, 8, 'fonte'); bx(L, x-14, x+14, y-10, y+10, 8, 112, V_, col=True)
    bx(L, x-17, x+17, y-13, y+13, 112, 124, LM); bx(L, x-7, x+7, y-3, y+3, 124, 126, G)
    L.rev([(9, 0), (9, 5)], (x+14, y, 92), UX, 'email_blanc', 14); L.barreau((x+19.1, y, 92), (x+19.1, y+5, 98), 1.6, 1, 'encre', haut=UX)
    L.cyl((x, y, 100), (x, y+s*18, 100), 5, G, 8)
    for d_ in ((0, s*30, 0), (-19, s*14, -20), (19, s*14, -20)): L.cyl((x, y+s*18, 100), (x+d_[0], y+s*18+d_[1]*.6, 100+d_[2]), 2.6, 'acier_poli', 6)
    bx(L, x+14, x+18, y-8, y+8, 30, 56, R_); L.rivets([(x+u, y-10.6, z) for u in (-9, 9) for z in (20, 104)], (0, -1, 0), 2.2, 'acier'); L.fin()
    panneau('tarif_jetons', (x, y-10.4, 70), (0, -1, 0), 26)
portillon(-96, 154, 1, 'ouest'); portillon(176, 46, 1, 'est')
ancre('interaction', (-96, 110, 110), (0, 1, 0), action='payer_portillon'); ancre('interaction', (176, 4, 110), (0, 1, 0), action='payer_portillon')
# colonne des sifflets et banc de pesée des colis, face à la rue
L = Lot('Colonne_horaires'); L.rev([(22, 0), (22, 10), (13, 18), (11, 232), (18, 240), (16, 250), (3, 270), (.4, 292)], (-232, 402, 0), UZ, V_, 12)
bx(L, -269, -195, 386, 392, 112, 198, 'fonte'); L.col(-254, -210, 380, 424, 0, 200); L.rev([(14, -3), (14, 3)], (-232, 402, 214), UZ, LM, 12); L.fin()
panneau('sifflets', (-232, 385.4, 155), (0, -1, 0), 62)
# quai sud : chariot de pièces brutes, borne à huile
L = Lot('Chariot_quai', T(-800, 618, ZQ))
bx(L, -62, 62, -30, 30, 26, 36, G, col=True)
for x in (-44, 44):
    for y in (-33, 33): L.rev([(17, -3), (17, 3)], (x, y, 17), UY, 'fonte', 12); L.cyl((x, y-3, 17), (x, y+3, 17), 4, LM, 6)
for x0_, x1_, h_, m_ in ((-58, -12, 46, R_), (-8, 34, 34, 'fer_blanc'), (-40, 8, 0, 'tole')):
    z_ = 82 if h_ == 0 else 36; h_ = h_ or 30; bx(L, x0_, x1_, -24, 24, z_, z_+h_, m_, col=True); bx(L, x0_-1.5, x1_+1.5, -25.5, 25.5, z_+h_-10, z_+h_-6, G)
L.tube([(60, -22, 34), (96, -22, 96), (96, 22, 96), (60, 22, 34)], 2.6, G, 6); L.fin()
L = Lot('Fontaine_quai', T(890, 448, ZQ))
L.rev([(20, 0), (20, 6), (11, 14), (10, 84), (17, 92), (17, 130), (12, 140), (3, 152), (.4, 164)], (0, 0, 0), UZ, 'cuivre', 14)
L.cyl((0, 15, 108), (0, 30, 108), 2.4, LM, 6); L.cyl((0, 29, 108), (0, 29, 100), 2.4, LM, 6); bx(L, -14, 14, 8, 38, 74, 78, 'fonte')
L.rev([(8, -1.5), (8, 1.5)], (0, 19, 126), UY, LM, 10); L.col(-20, 20, -20, 20, 0, 140); L.fin()
ancre('interaction', (890, 505, ZQ+100), (0, -1, 0), action='boire_huile')
# quai nord : lisses d'appui au lieu de bancs (le passage reste libre)
L = Lot('Appuis_nord')
for x0_ in (-430, -130, 230):
    bx(L, x0_, x0_+130, 1130, 1140, ZQ+78, ZQ+88, 'laine_laitier'); bx(L, x0_-3, x0_+133, 1132, 1138, ZQ+88, ZQ+92, LM)
    for x in (x0_+8, x0_+122): L.barreau((x, 1135, ZQ+80), (x, 1145, ZQ+44), 5, 3, G, haut=UX); L.barreau((x, 1135, ZQ+80), (x, 1146, ZQ+109), 5, 3, G, haut=UX)
    ancre('assise', (x0_+65, 1128, ZQ+78), (0, -1, 0))
L.fin()
# nœuds de circulation
ch = lambda p, i, l: ancre('chemin', p, id=i, liens=l, charge=600)
ch((520, 260, 0), 'g_s', 'g_e0,g_t'); ch((520, 700, 0), 'g_t', 'g_s,g_u'); ch((520, 1100, 0), 'g_u', 'g_t,g_n0')
ch((-60, 262, 0), 'g_o0', 'g_o1,g_seuil'); ch((-648, 262, 350), 'g_o1', 'g_o0,g_o2'); ch((-1238, 262, ZQ), 'g_o2', 'g_o1,g_q0'); ch((-1238, 460, ZQ), 'g_q0', 'g_o2,g_q1')
ch((-300, 560, ZQ), 'g_q1', 'g_q0,g_q2'); ch((130, 530, ZQ), 'g_q2', 'g_q1,g_q3,g_e2'); ch((TX+30, 530, ZQ), 'g_q3', 'g_q2,g_porte'); ch((TX+30, 350, ZQ), 'g_porte', 'g_q3,g_cab'); ch((TX+30, 180, ZQ), 'g_cab', 'g_porte')
ch((140, 118, 0), 'g_e0', 'g_e1,g_seuil,g_s'); ch((743, 200, 350), 'g_e1', 'g_e0,g_e2'); ch((130, 302, ZQ), 'g_e2', 'g_e1,g_q2')
ch((620, 1262, 0), 'g_n0', 'g_n1,g_u'); ch((32, 1262, 350), 'g_n1', 'g_n0,g_n2'); ch((-558, 1220, ZQ), 'g_n2', 'g_n1,g_n3'); ch((0, 1070, ZQ), 'g_n3', 'g_n2')
exporter(dict(titre='Gare aérienne des Trois-Marteaux', resume='Station du rail suspendu : deux quais sous une halle en berceau, tour d\'horloge et cabine d\'aiguillage, salle d\'attente chauffée, monte-charge à vapeur', fiche='docs/ville/transports/lignes-de-rail-aerien.md'), taille=(2600, 1400, 1800))
