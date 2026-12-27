"""Dynamo de district des Trois-Marteaux (VIL-QTM), 19,2 x 19,8 x 18 m. Fiches ENE-ELEC-DYN et ENE-ELEC-CAB.
Masses : halle des machines à berceau et deux hautes verrières cintrées (ouest), tour des départs coiffée de son herse d'isolateurs
et de son grand voltmètre, atelier du tableautier sur la mitoyenneté des Bains (est, en retrait), corps arrière bas des condenseurs.
Énergie : Veine à 10 bar par la venelle -> vanne -> collecteur sous la toiture -> deux moteurs compound à manivelles croisées
(haute pression devant, basse pression derrière) -> arbre de 2,5 tr/s -> volant de 4,7 m, induit, collecteur à balais -> barres de cuivre
-> tableau de marbre -> départs de la tour -> fourreaux à bitume sous le pavé. Régulateur à boules mené par 90 / 30 dents, module 4.
Rejets : échappement par les colonnes de la venelle et les condenseurs de la cour ; pertes du collecteur en chaleur. Entretien : passerelle,
pont roulant, graisseurs, balayeur de collecteur (râtelier à l'entrée), cercle démagnétiseur près de la sortie."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi as ar
demarrer('dynamo', 'batiment')
PI = math.pi; R1 = Matrix.Rotation; T1 = lambda x=0., y=0., z=0.: Matrix.Translation((x, y, z))
_n = [0]
def compte(nom):
    if not os.environ.get('COMPTE'): return
    dg = bpy.context.evaluated_depsgraph_get(); t = sum(sum(len(p.vertices)-2 for p in o.evaluated_get(dg).to_mesh().polygons) for o in bpy.context.scene.objects if o.type in ('MESH', 'CURVE', 'FONT') and o.get('col') != 2)
    print(f'{nom:24s} {t-_n[0]:6d}  total {t}'); _n[0] = t
rng = np.random.default_rng(44)
BR = ('brique', .45); INT = 'brique_vernissee'
HE, FL = 1000., 300.                                       # égout et flèche du berceau
GX, DX = -960., 340.; XC = (GX+DX)/2; LH = DX-GX           # halle
Y0, Y1 = 60., 1400.
RY = 1910.                                                  # nu arrière : les organes de la cour débordent jusqu'à 1980
ZP = 200.                                                  # niveau de la passerelle

# ================================================================ 1. MASSES : murs
FH = pan((XC, Y0, 0)); xl = lambda x: x-XC
dp = baie_porte(xl(-848), 'P3', imposte=170., genre='cintre')
w1 = baie(xl(-470), 90, 450, 790, 'cintre', verre='verre'); w2 = baie(xl(70), 90, 430, 760, 'cintre', verre='verre')
mur(FH, LH, HE, [dp, w1, w2], BR, 36, None, chants='gd', arcs='refractaire')
for b, c in ((w1, 1), (w2, 2)):
    verriere(FH, b, carreau=(150, 196), fond=False, usure=0., graine=c*7, w=6)
porte(FH, dp, etat='ouverte', mat='peinture_verte', matricule='DYN-4', graine=5, vers='interieur', allumee=1.)
soubassement(FH, LH, 88, 9, 'pierre', [dp, w1, w2], onglets='g'); bandeau(FH, LH, 905, 'pierre', 'dents', [w1, w2, dp])
K = Lot('Main_courante_vitrine')
for x0_, x1_ in ((-668., -244.), (-136., 274.)):
    K.tube([(x0_, Y0-22, 110), (x1_, Y0-22, 110)], 3.2, 'laiton', 8, bouts=True)
    for u in np.linspace(x0_+12, x1_-12, 5): K.barreau((u, Y0-6, 94), (u, Y0-22, 110), 3.4, 3, 'fer_noir', UX); K.boite(u-6, u+6, Y0-10, Y0-7, 84, 98, 'bronze'); K.rev([(4.6, -3), (4.6, 3)], (u, Y0-22, 110), UX, 'bronze', 8)
K.fin()
# contreforts de brique à glacis : le plan de façade avance de 60 cm
K = Lot('Contreforts', pan((0, 0, 0)))
for x, l, h in ((-938, 44, 955), (-744, 70, 955), (-190, 96, 955), (312, 60, 955)):
    a = l/2; K.boite(x-a-6, x+a+6, -2, Y0+4, -1, 96, 'pierre', '-z'); K.boite(x-a, x+a, 6, Y0+4, 94, 520, BR); K.boite(x-a+4, x+a-4, 22, Y0+4, 540, h-60, BR)
    for z, y in ((520, 6), (h-60, 22)): K.prisme([(0, 0), (Y0+4-y, 0), (Y0+4-y, 34)], l+4, 'zinc', base3((x, y-2, z), UY, -UX) if False else Matrix.Translation((x, y-3, z))@Matrix(((0, 0, -1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))), True)
    K.boite(x-a-3, x+a+3, 2, Y0+4, 506, 522, 'pierre'); K.col(x-a, x+a, 6, Y0, 0, 520)
    K.couture((x-a+10, 6.4, 130), (x-a+10, 6.4, 480), 70, 2.2, 'fer_noir'); K.couture((x+a-10, 6.4, 130), (x+a-10, 6.4, 480), 70, 2.2, 'fer_noir')
K.fin()
# pignon : murs latéraux, fond
WO = pan((GX, (Y0+Y1)/2, 0), (-1, 0, 0)); LY = Y1-Y0; yo = lambda y: (Y0+Y1)/2-y
wb = [baie(yo(y), 560, 130, 250, 'arc', verre='verre') for y in (270, 620, 1130)]
mur(WO, LY, HE, wb, BR, 36, INT, chants='d'); [fenetre(WO, b, (3, 6), graine=3+i, allumee=1., fond=False) for i, b in enumerate(wb)]
soubassement(WO, LY, 88, 8, 'pierre', [], onglets='d'); bandeau(WO, LY, 905, 'pierre', 'dents'); [pilastre(WO, yo(y), 90, 900, 48, 14, BR, 'pierre') for y in (90, 440, 810, 1370)]
ME = pan((DX, (Y0+Y1)/2, 0), (1, 0, 0)); mur(ME, LY, HE, [], BR, 36, INT, chants='', col=True)
mur(pan((XC, Y1-35, 0)), LH-72, 520, [], INT, 36, None, chants='h', col=True, arcs=None); mur(pan((XC, Y1-35, 0)), LH-72, HE-516, [], BR, 36, None, z=520, chants='h', col=False)
compte('murs halle')
halle(pan((0, Y0, 0)), XC, LH, Y1-Y0, HE, FL, 'arc', murs='', style='fonderie', lanterneau=True, allumee=.6, graine=9)
compte('toit')
# charpente intérieure : fermes, pont roulant
for y in (330, 700, 1070): ferme((GX+36, y, HE-20), (DX-36, y, HE-20), fleche=230, n=3)
K = Lot('Pont_roulant')
for x in (GX+54, DX-54): K.boite(x-14, x+14, 100, Y1-40, 776, 794, 'fer_noir'); [K.prisme([(0, -90), (8, -90), (26, -8), (26, 0), (0, 0)], 8, 'fonte', Matrix.Translation((x, y, 776))@R1(PI/2, 4, 'X')@R1(0, 4, 'Z'), True) for y in (130, 500, 870, 1340)]
for x in (GX+54, DX-54): [K.boite(x+(-20 if x < 0 else 2), x+(-2 if x < 0 else 20), y-6, y+6, 690, 780, 'fonte') for y in (130, 500, 870, 1340)]
K.boite(GX+40, DX-40, 596, 616, 794, 826, 'peinture_rouge'); K.boite(GX+40, DX-40, 644, 664, 794, 826, 'peinture_rouge'); K.couture((GX+80, 596, 810), (DX-80, 596, 810), 40, 1.8, 'fer_noir')
for x in (GX+54, DX-54): K.boite(x-30, x+30, 588, 672, 796, 806, 'fer_noir'); [K.rev([(13, -4), (13, 4)], (x, y, 808), UX, 'fonte', 10) for y in (600, 660)]
K.boite(-330, -280, 600, 660, 760, 794, 'fonte'); K.cyl((-305, 630, 760), (-305, 630, 480), 1.6, 'acier', 5); K.cyl((-318, 630, 760), (-318, 630, 330), 1.2, 'acier', 5); K.rev([(9, -18), (13, 0), (9, 18)], (-305, 630, 462), UZ, 'fonte', 10); K.tube([(-305, 630, 444), (-305, 630, 420), (-296, 630, 408), (-288, 630, 416), (-290, 630, 426)], 3, 'fer_noir', 6, bouts=True); K.fin()
compte('charpente')
K = Lot('Habillage_interieur'); xo, xe, yf = GX+36, DX-36, Y1-35
def dado_x(x, d, y0, y1, z):                       # lambris peint et cimaise de laiton sur un mur latéral
    K.boite(min(x, x+d*4), max(x, x+d*4), y0, y1, z, z+128, 'peinture_verte'); K.boite(min(x, x+d*8), max(x, x+d*8), y0, y1, z+128, z+136, 'laiton_mat')
    for u in np.arange(y0+40, y1-20, 95): K.boite(min(x, x+d*6), max(x, x+d*6), u-3, u+3, z, z+128, 'fer_noir')
dado_x(xo, 1, Y0+40, 522, 0); dado_x(xo, 1, 522, Y1-40, ZP); dado_x(xe, -1, Y0+40, 1070, 0); dado_x(xe, -1, 1074, Y1-40, ZP)
K.boite(xo, xe, yf-4, yf, ZP, ZP+128, 'peinture_verte'); K.boite(xo, xe, yf-8, yf, ZP+128, ZP+136, 'laiton_mat')
for x, d in ((xo, 1), (xe, -1)):
    for y in (130, 450, 830, 1330): K.boite(min(x, x+d*16), max(x, x+d*16), y-22, y+22, 0, HE-20, 'brique'); K.boite(min(x, x+d*20), max(x, x+d*20), y-28, y+28, 760, 776, 'pierre')
    for z, r_, m_ in ((430, 9, 'peinture_rouge'), (462, 5, 'cuivre'), (486, 3.4, 'fer_noir')):
        K.tube([(x+d*26, 100, z), (x+d*26, Y1-60, z)], r_, m_, 8, bouts=True)
    for y in (240, 640, 1050): K.boite(min(x, x+d*30), max(x, x+d*30), y-3, y+3, 414, 420, 'fer_noir'); K.boite(x+d*24-3, x+d*24+3, y-2, y+2, 418, 488, 'fer_noir'); [K.rev([(11, -3), (11, 3)], (x+d*26, y+40, 430), UY, 'laiton', 8)]
for u in (-640, -20): K.boite(u-18, u+18, yf-14, yf, ZP, HE-20, 'brique')
# pendule de service et râtelier à clés sur le fond
K.rev([(38, 0), (38, 9), (31, 12), (31, 6)], (-600, yf, ZP+262), -UY, 'laiton', 14, False); K.rev([(32, 5), (.1, 6)], (-600, yf, ZP+262), -UY, 'email_blanc', 14)
K.barreau((-600, yf-5.9, ZP+262), (-600, yf-5.9, ZP+288), 3, 1, 'encre', UY); K.barreau((-600, yf-6.2, ZP+262), (-583, yf-6.2, ZP+254), 3.6, 1, 'encre', UY)
K.boite(-540, -420, yf-8, yf, ZP+150, ZP+226, 'tole')
for i, u in enumerate(range(-528, -424, 17)):
    l_ = 34+i*5; K.barreau((u, yf-11, ZP+216), (u, yf-11, ZP+216-l_), 4, 3, 'acier_poli', UY); K.rev([(6, -2), (6, 2)], (u, yf-11, ZP+214-l_), UY, 'acier_poli', 8); K.boulon((u, yf-11, ZP+218), -UY, 2, 'laiton')
K.fin()

# ================================================================ 2. SOL ET FOSSES
AXZ = 196.; RV = 236.
MOTEURS = [dict(n=1, x=-472., y=292., s=1), dict(n=2, x=44., y=764., s=-1)]
def sol(x0, x1, y0, y1, trous):
    S = Lot('Sol')
    xs = sorted({x0, x1, *[t[i] for t in trous for i in (0, 1)]}); ys = sorted({y0, y1, *[t[i] for t in trous for i in (2, 3)]})
    for a, b in zip(xs, xs[1:]):
        for c, d in zip(ys, ys[1:]):
            if any(t[0] <= (a+b)/2 <= t[1] and t[2] <= (c+d)/2 <= t[3] for t in trous): continue
            nx, ny = max(1, int((b-a)//150)), max(1, int((d-c)//150))
            for i in range(nx):
                for j in range(ny):
                    u0, u1 = a+(b-a)*i/nx, a+(b-a)*(i+1)/nx; v0, v1 = c+(d-c)*j/ny, c+(d-c)*(j+1)/ny
                    S.boite(u0-.3, u1+.3, v0-.3, v1+.3, -12, 0, 'carreau_ciment', '-z', col=False)
            S.col(a, b, c, d, -12, 0)
    S.fin()
TR = [(m['x']-RV-14, m['x']+RV+14, m['y']-22, m['y']+22) for m in MOTEURS]
sol(GX+36, DX-36, Y0+36, Y1-36, TR)
K = Lot('Fosses')
for t in TR:
    K.boite(t[0], t[1], t[2], t[3], -58, -54, 'fonte', '-z'); K.boite(t[0]-3, t[0], t[2], t[3], -58, 1, 'fonte'); K.boite(t[1], t[1]+3, t[2], t[3], -58, 1, 'fonte')
    for y in (t[2], t[3]): K.boite(t[0], t[1], y-2, y+2, -56, 1.5, 'brique', '-z'); K.boite(t[0]-4, t[1]+4, y-4, y+4, .4, 3, 'acier_poli', '-z')
    for x in (t[0]+80, t[1]-80): K.rev([(13, 0), (13, 2.5)], (x, t[2]+22, -55), UZ, 'trou', 10)
K.fin()
# trottoir sous ce qui déborde sur la rue, regards des câbles et grilles de condensation
K = Lot('Trottoir'); K.boite(GX, 960, -62, Y0+2, -10, .2, 'pave', '-z', col=True)
for x0 in (-520, -60): [K.boite(x0+i*14, x0+i*14+6, -52, -8, -1, 1.4, 'fer_noir', '-z') for i in range(14)]; K.boite(x0-6, x0+200, -58, -52, -1, 1.8, 'fonte', '-z'); K.boite(x0-6, x0+200, -8, -2, -1, 1.8, 'fonte', '-z'); K.boite(x0-6, x0+200, -52, -8, -2, .4, 'trou', '-z')
K.fin()
[vapeur((x, -30, 6), (0, -.2, 1), .5, .18, .35, 'vapeur', .25) for x in (-440, 30)]
compte('sol')

# ================================================================ 3. LES DEUX MOTEURS
def moteur(m):
    n, x, y, s = m['n'], m['x'], m['y'], m['s']; w = 2.5; F = -UY; o = V3((x, y, AXZ)); rm = 25.
    # --- tout ce qui tourne sur l'arbre : volant, manivelles, induit, collecteur
    V = Lot(f'Volant_{n}')
    V.rev([(RV-30, -13), (RV-6, -13), (RV, -9), (RV, 9), (RV-6, 13), (RV-30, 13), (RV-30, -13)], o, F, 'fonte', 48, False)
    for q in (-13.6, 13.6): V.rev([(RV-24, q-1), (RV-18, q), (RV-24, q+1)], o, F, 'laiton_mat', 48, False)
    V.rivets([o+F*13.8+V3((math.cos(t), 0, math.sin(t)))*(RV-11) for t in np.arange(20)*2*PI/20], F, 2.6, 'laiton')
    A = base3(o, UX, F)
    for i in range(6):
        t = 2*PI*i/6+.2; u = V3((math.cos(t), 0, math.sin(t))); v = V3((-u.z, 0, u.x))
        c_, s_ = math.cos(t), math.sin(t); bras = lambda h0, h1: [(c_*30+s_*h0, s_*30-c_*h0), (c_*(RV-27)+s_*h1, s_*(RV-27)-c_*h1), (c_*(RV-27)-s_*h1, s_*(RV-27)+c_*h1), (c_*30-s_*h0, s_*30+c_*h0)]
        V.prisme(bras(24, 13), 18, 'peinture_rouge', A@T1(0, 0, -9), True); V.prisme(bras(6, 4), 26, 'fer_noir', A@T1(0, 0, -13), True)
        V.boite(RV-44, RV-28, -20, 20, -11, 11, 'fonte', T=Matrix.Translation(o)@R1(-t, 4, 'Y')); V.boulon(o+u*(RV-36)+F*11, F, 4, 'laiton'); V.boulon(o+u*56+F*13, F, 5, 'laiton')
    arc_ = lambda r: [(math.cos(a_)*r, math.sin(a_)*r) for a_ in np.linspace(3.9, 5.5, 9)]
    V.prisme(arc_(RV-28)+arc_(RV-78)[::-1], 30, 'fonte', A@T1(0, 0, -15), True); V.rivets([o+F*15.4+V3((math.cos(a_), 0, math.sin(a_)))*(RV-52) for a_ in np.linspace(4.05, 5.35, 6)], F, 4.4, 'laiton')
    V.rev([(36, -20), (44, -14), (44, 14), (36, 20)], o, F, 'fonte', 20); V.rev([(19, -23), (19, 23)], o, F, 'laiton', 14)
    V.cyl(o-F*205, o+F*96, 8, 'acier_poli', 12)
    for dy, ang in ((-72, 0.), (184, 90.)):                              # manivelles calées à 90°
        c = o+UY*dy; a = math.radians(ang); man = V3((-math.sin(a), 0, math.cos(a)))*rm
        V.rev([(40, -5), (43, -2), (43, 2), (40, 5)], c, F, 'acier', 24); V.rev([(14, -8), (14, 8)], c, F, 'laiton_mat', 12); V.rev([(6, -15), (6, 15)], c+man, F, 'acier_poli', 10); V.rev([(9, 8), (9, 12)], c+man+F*4, F, 'laiton', 10)
        V.prisme([(-22, -30), (0, -38), (22, -30), (14, -14), (-14, -14)], 8, 'fonte', A@T1(0, 0, -dy)@R1(a, 4, 'Z'), True) if False else None
        V.boite(-21, 21, -4, 4, -40, -24, 'fonte', T=Matrix.Translation(c)@R1(-a, 4, 'Y'))
    # induit à tambour (Ø 180) : tôles, barres de cuivre, frettes
    c = o+UY*68; V.rev([(7, -30), (84, -22), (84, 22), (20, 30)], c, F, 'tole', 28, False)
    for t in np.arange(36)*2*PI/36:
        u = V3((math.cos(t), 0, math.sin(t))); V.barreau(c+u*88-UY*26, c+u*88+UY*26, 5.4, 4.4, 'cuivre', u)
    for q in (-14, 0, 14): V.rev([(91, q-2), (91.5, q), (91, q+2)], c, F, 'acier', 36, False)
    # collecteur : lames de cuivre et cloisons de mica
    k = o+UY*132; V.rev([(22, -18), (52, -16), (52, 16), (22, 18)], k, F, 'peinture_noire', 24)
    for t in np.arange(40)*2*PI/40:
        u = V3((math.cos(t), 0, math.sin(t))); V.barreau(k+u*56-UY*15, k+u*56+UY*15, 6.6, 7, 'cuivre', u)
        V.barreau(k+u*57-UY*17, c+u*78+UY*24, 1.6, 1.6, 'cuivre', u) if int(round(t*40/(2*PI))) % 2 == 0 else None
    anime(V.fin(), Matrix(), o, F, 'tourne', w, nom=f'volant_{n}')
    # --- carcasse des inducteurs (Ø 260) : 12 pôles bobinés d'amiante, socle ouvert en haut pour l'entrefer
    S = Lot(f'Carcasse_{n}'); c = o+UY*68
    S.rev([(112, -27), (128, -27), (134, -20), (134, 20), (128, 27), (112, 27), (112, -27)], c, F, 'peinture_verte', 36, False)
    for q in (-27, 27): S.rev([(123, q-1.5), (130, q), (123, q+1.5)], c, F, 'laiton_mat', 36, False)
    for i in range(12):
        t = 2*PI*(i+.5)/12; u = V3((math.cos(t), 0, math.sin(t))); S.barreau(c+u*96, c+u*113, 27, 38, 'cuivre', UY); S.barreau(c+u*93, c+u*96.5, 34, 44, 'acier', UY)
        S.boulon(c+u*131-UY*27.5, F, 3.4, 'acier')
    for q in (-90, 90): S.boite(x+q-22, x+q+22, c.y-32, c.y+32, -1, AXZ-102, 'fonte', '-z')
    # couronne porte-balais (laiton), 6 rangées, sur crémaillère
    k = o+UY*132; S.rev([(84, -4), (90, -4), (90, 4), (84, 4), (84, -4)], k+UY*24, F, 'laiton', 32, False)
    for i in range(6):
        t = 2*PI*i/6+.3; u = V3((math.cos(t), 0, math.sin(t))); S.barreau(k+u*87+UY*24, k+u*87-UY*4, 6, 6, 'laiton', u); S.barreau(k+u*88, k+u*66, 8, 24, 'laiton', UY); S.barreau(k+u*66, k+u*59.5, 6, 22, 'peinture_noire', UY)
        S.barreau(k+u*88+UY*4, k+u*99+UY*4, 3, 3, 'acier_poli', UY)
        a_ = k+u*60.6+UY*rng.uniform(-9, 9); S.barreau(a_, a_+V3((-u.z, 0, u.x))*rng.uniform(5, 11), 1.1, 1.1, 'arc', u)
    for t in np.arange(3)*2*PI/3+PI/2: u = V3((math.cos(t), 0, math.sin(t))); S.barreau(c+u*130+UY*24, k+u*90+UY*24, 6, 6, 'fonte', u)
    # paliers, bâtis et massif de brique
    for dy, pied in ((-30, AXZ), (158, AXZ)):
        ar_ = o+UY*dy; S.rev([(13, -14), (13, 14)], ar_, F, 'bronze', 14); S.boite(x-24, x+24, ar_.y-13, ar_.y+13, AXZ-20, AXZ+20, 'fonte'); S.boite(x-24, x+24, ar_.y-13, ar_.y+13, AXZ+19, AXZ+28, 'fer_noir')
        for e in (-1, 1): S.barreau((x+e*16, ar_.y, AXZ-16), (x+e*70, ar_.y, 8), 24, 20, 'fonte', UY); S.boite(x+e*70-22, x+e*70+22, ar_.y-14, ar_.y+14, -1, 10, 'fonte', '-z')
        S.rev([(3, 0), (3, 9), (7, 11), (7, 20), (1, 23)], (x, ar_.y, AXZ+27), UZ, 'laiton', 8); [S.boulon((x+e*16, ar_.y, AXZ+29), UZ, 3, 'acier') for e in (-1, 1)]
    S.col(x-134, x+134, c.y-34, c.y+34, 0, AXZ+130); S.col(x-60, x+60, y-20, y+200, 0, AXZ); S.col(x-RV, x+RV, y-18, y+18, -50, AXZ+RV)
    S.fin()
    # --- deux cylindres en ligne : haute pression devant (Ø 32), basse pression derrière (Ø 72)
    for dy, rc, lc, ph, nom in ((-72, 30., 112., .5, 'HP'), (184, 47., 118., .75, 'BP')):
        yc = y+dy; X = lambda u: x+s*u; u0 = 214.
        B = Lot(f'Cadre_{n}{nom}')                                        # cadre à coulisse, tige, crosse
        for u in (-8.5, 8.5): B.boite(x+u-3, x+u+3, yc-13, yc-7, AXZ-38, AXZ+38, 'acier_poli')
        for q in (-1, 1): B.boite(x-13, x+13, yc-14, yc-6, AXZ+q*38-4, AXZ+q*38+4, 'acier')
        B.cyl((X(9), yc-10, AXZ), (X(u0+24), yc-10, AXZ), 3.6, 'acier_poli', 10); B.cyl((X(-9), yc-10, AXZ), (X(-62), yc-10, AXZ), 3.2, 'acier_poli', 8)
        B.boite(min(X(116), X(146)), max(X(116), X(146)), yc-18, yc-2, AXZ-10, AXZ+10, 'bronze'); B.rev([(6, -11), (6, 11)], (X(131), yc-10, AXZ), F, 'laiton', 10)
        anime(B.fin(), Matrix(), (x, yc-10, AXZ), (1, 0, 0), 'glisse', w, rm, ph, nom=f'bielle_{n}{nom}')
        S = Lot(f'Cylindre_{n}{nom}'); a = V3((X(u0), yc-10, AXZ)); d = UX*s; mx = X(u0+lc/2)
        S.rev([(rc*1.14, 0), (rc*1.14, 7), (rc, 8), (rc, lc-8), (rc*1.14, lc-7), (rc*1.14, lc), (rc*.55, lc+9), (7, lc+10), (7, lc+18)], a, d, 'peinture_noire', 22)
        for q in (.22, .5, .78): S.rev([(rc+.8, q*lc-2.4), (rc+2.4, q*lc), (rc+.8, q*lc+2.4)], a, d, 'laiton', 22, False)
        S.rev([(8, -16), (8, 1)], a, d, 'laiton', 10); S.rev([(5.5, -26), (5.5, -16)], a, d, 'peinture_noire', 8)
        [S.boulon(a-d*.5+(UY*math.cos(t)+UZ*math.sin(t))*rc*1.02, -d, 2.2, 'laiton') for t in np.arange(10)*2*PI/10]
        for u in (u0+18, u0+lc-18): S.boite(X(u)-9, X(u)+9, yc-10-rc*.8, yc-10+rc*.8, -1, AXZ-rc*.72, 'fonte', '-z')
        S.boite(mx-lc*.3, mx+lc*.3, yc-26, yc+6, AXZ+rc-4, AXZ+rc+17, 'peinture_noire'); S.boite(mx-lc*.32, mx+lc*.32, yc-28, yc+8, AXZ+rc+16, AXZ+rc+20, 'laiton_mat')
        [S.boulon((mx+q, yc-18, AXZ+rc+20), UZ, 2.2, 'acier') for q in (-lc*.26, lc*.26)]
        S.cyl((mx-s*(lc*.3+22), yc-10, AXZ+rc+8), (mx, yc-10, AXZ+rc+8), 1.8, 'acier_poli', 6)
        for q in (-1, 1): S.boite(min(X(100), X(u0)), max(X(100), X(u0)), yc-16, yc-4, AXZ+q*16-2.4, AXZ+q*16+2.4, 'acier_poli')
        S.boite(X(105)-6, X(105)+6, yc-18, yc-2, -1, AXZ-18, 'fonte', '-z'); S.boite(X(105)-6, X(105)+6, yc-16, yc-4, AXZ+17, AXZ+24, 'fonte')
        S.boite(X(-52)-8, X(-52)+8, yc-16, yc-4, AXZ-8, AXZ+8, 'fonte'); S.boite(X(-52)-5, X(-52)+5, yc-14, yc-6, -1, AXZ-7, 'fonte', '-z')
        S.boite(min(X(-70), X(u0+lc)), max(X(-70), X(u0+lc)), yc-28, yc+8, -1, 14, 'brique', '-z'); S.boite(min(X(-70), X(u0+lc)), max(X(-70), X(u0+lc)), yc-30, yc+10, 13, 19, 'pierre')
        S.cyl((mx, yc-28, AXZ-rc*.5), (mx, yc-28, AXZ-rc-8), 1.6, 'cuivre', 5); S.rev([(3, 0), (4.5, 6), (3, 9)], (mx, yc-28, AXZ-rc-16), UZ, 'laiton', 7)
        S.col(min(X(-70), X(u0+lc)), max(X(-70), X(u0+lc)), yc-28, yc+8, 0, AXZ+rc)
        S.fin()
        ar_ = V3((mx, yc-10, AXZ+rc+19)); m[nom] = ar_
        if nom == 'HP':
            C = Lot(f'Manos_{n}'); from machines import _manometre as mano
            mano(C, (mx, yc-36, AXZ+rc+34), F, 11); C.cyl((mx, yc-34, AXZ+rc+24), (mx, yc-20, AXZ+rc+12), 1.4, 'cuivre', 5); C.fin()
        vapeur((X(u0-14), yc-16, AXZ-6), (-s*.3, -.4, .8), .45, .07, .7, 'vapeur', w*2)
    # --- régulateur à boules mené par roue 90 / pignon 30, module 4 (a = 240 mm)
    gy = y-42
    roue(f'Roue_reg_{n}', .4, 90, 2.6, base3((x, gy, AXZ), UX, F), 'laiton', w, trou=1.6, bras=5, k=2)
    roue(f'Pignon_reg_{n}', .4, 30, 3.0, base3((x+s*24, gy, AXZ), UX, F)@R1(PI/30, 4, 'Z'), 'acier', -3*w, trou=1.1, k=2)
    S = Lot(f'Regul_{n}'); g = V3((x+s*58, gy-1, AXZ)); S.cyl((x+s*24, gy, AXZ), g, 2.2, 'acier_poli', 8); S.rev([(2, -5), (8, 4)], g-UX*s*5, UX*s, 'bronze', 10); S.rev([(2, -5), (8, 4)], g+UZ*5, -UZ, 'bronze', 10)
    S.rev([(13, -1), (13, 4), (8, 8), (7, 96), (10, 100)], (g.x, g.y, 0), UZ, 'fonte', 12); S.rev([(9, 100), (6, 104), (5, AXZ-12), (8, AXZ-8), (8, AXZ+4)], (g.x, g.y, 0), UZ, 'fonte', 10); S.rev([(5, 0), (5, 128)], (g.x, g.y, AXZ+4), UZ, 'laiton', 8)
    S.barreau((g.x, g.y, AXZ+22), (x+s*120, gy-22, AXZ+22), 3, 3, 'acier_poli', UZ); S.fin()
    B = Lot(f'Boules_{n}'); h = V3((g.x, g.y, AXZ+128))
    for e in (-1, 1):
        b = h+V3((e*34, 0, -52)); B.barreau(h, b, 3.4, 2.4, 'acier_poli', UY); B.rev([(.1, -13), (8, -10), (12.5, 0), (8, 10), (.1, 13)], b, UZ, 'laiton', 14); B.barreau(h+V3((e*17, 0, -26)), h+V3((0, 0, -58)), 2.4, 2, 'acier', UY)
    B.rev([(9, -64), (9, -52)], h, UZ, 'laiton_mat', 10); B.rev([(4, -2), (7, 3), (3, 8), (1, 16)], h, UZ, 'laiton', 8)
    anime(B.fin(), Matrix(), h, UZ, 'tourne', 3*w, nom=f'regulateur_{n}')
    # étincelles aux balais, arc bleu léger
    etin = V3((x-s*40, y+132, AXZ+46)); vapeur(etin, (-s*.4, -.3, .5), .2, .03, .9, 'etincelles', 3.)
    lampe((x, y+112, AXZ+70), 22., couleur=(.35, .55, 1.), portee=3.5, groupe='atelier')
    ancre('poste', (x+s*150, y+60, 0), (0, -1, 0), metier='mecanicien')
for m in MOTEURS: moteur(m); compte('moteur')

# ================================================================ 4. VAPEUR : Veine -> collecteur -> cylindres -> échappement
H = Lot('Veine'); ZV = 640.
H.tube(coudes([(GX-26, 1210, -2), (GX-26, 1210, ZV), (-200, 1210, ZV), (-200, 220, ZV)], 45), 14, 'peinture_rouge', 12, bouts=True)
from machines import _bride, _vanne, _volant, _manometre
_bride(H, (GX-26, 1210, 60), UZ, 14); _bride(H, (GX-26, 1210, 470), UZ, 14); _vanne(H, (GX-26, 1210, 150), UZ, (0, -1, 0), 14, 46)
for p in ((-700, 1210, ZV), (-400, 1210, ZV), (-200, 990, ZV), (-200, 560, ZV), (-200, 330, ZV)): _bride(H, p, UX if p[1] == 1210 else UY, 14)
_vanne(H, (-200, 1110, ZV), UY, (-1, 0, 0), 12, 34); _manometre(H, (-222, 940, ZV-30), (-1, 0, 0), 12); H.cyl((-215, 940, ZV-22), (-205, 940, ZV-8), 1.6, 'cuivre', 5)
for m in MOTEURS:
    hp, bp = m['HP'], m['BP']; s = m['s']
    H.tube(coudes([(-200, hp.y, ZV), (hp.x, hp.y, ZV), (hp.x, hp.y, hp.z-2)], 30), 9, 'peinture_rouge', 10, bouts=True); _bride(H, (hp.x, hp.y, hp.z+6), UZ, 9); _vanne(H, (hp.x, hp.y, hp.z+110), UZ, (0, -1, 0), 9)
    # réservoir intermédiaire : la sortie HP passe au-dessus de l'induit vers la BP
    q = m['x']+s*312; H.tube(coudes([(hp.x+s*40, hp.y, hp.z-14), (hp.x+s*40, hp.y, hp.z+52), (q, hp.y, hp.z+52), (q, bp.y, hp.z+52), (bp.x+s*40, bp.y, hp.z+52), (bp.x+s*40, bp.y, bp.z-2)], 18), 11, 'cuivre', 10, bouts=True)
    H.rev([(12, -50), (26, -40), (26, 40), (12, 50)], (q, (hp.y+bp.y)/2, hp.z+52), UY, 'fer_noir', 14)
    # échappement : sortie BP par en haut vers la colonne de la venelle
    ze = 850. if m['n'] == 1 else 905.
    ye = 470. if m['n'] == 1 else 985.
    H.tube(coudes([(bp.x-s*30, bp.y, bp.z-3), (bp.x-s*30, bp.y, ze), (bp.x-s*30, ye, ze), (GX+2, ye, ze)], 40), 17, 'tole', 12, bouts=True)
    for p, d in (((bp.x-s*30, bp.y, 560), UZ), ((-600, ye, ze), UX), ((GX+34, ye, ze), UX)): _bride(H, p, d, 17)
    H.cyl((-600, ye, ze+16), (-600, ye, HE+20), 1.8, 'fer_noir', 5)
H.fin()
for i, y in enumerate((470, 985)):
    echappement(WO, yo(y), 0, 1350+i*150, 21, 30, soupape=i == 1, rythme=.09, graine=3+i, mat='tole', detail=0)
compte('vapeur')

# ================================================================ 5. PASSERELLE, ESCALIER, GARDE-CORPS
XW0, XW1 = GX+36, -776.; XE = DX-36
escalier(pan((-852, 214, 0)), 128, 11, (ZP/11, 28.), gc='gd')
YH = 214+11*28                                              # 522
caillebotis(XW0, XW1, YH, 1070, ZP, pas=12, col=True)
plancher(XW0, XE, 1070, Y1-36, ZP, pas=(130, 130), trou=None, solives=True, col=True, graine=3)
K = Lot('Poutres_passerelle')
for x in (XW1-6, XW0+6): K.boite(x-5, x+5, YH-4, 1074, ZP-22, ZP-4, 'fer_noir')
K.boite(XW0, XE, 1070, 1080, ZP-24, ZP-4, 'fer_noir'); K.couture((XW1, 1069, ZP-14), (XE, 1069, ZP-14), 40, 1.8, 'bronze')
for y in np.arange(YH+40, 1060, 90): K.boite(XW0, XW1, y-3, y+3, ZP-14, ZP-5, 'fer_noir')
K.fin()
for p in ((XW1-6, 560), (XW1-6, 880), (-520, 1075), (-160, 1075), (180, 1075)): colonne((p[0], p[1], 0), ZP-22, 8, 'fonte', 2, 30, n=8)
garde_corps([(XW1, YH, ZP), (XW1, 1070, ZP), (XE, 1070, ZP)], 108, 118, 'fer_noir', 'tube')
# barrière du rez : la fosse ne se traverse pas
garde_corps([(XW1+2, Y0+38, 0), (XW1+2, 500, 0)], 108, 130, 'fer_noir', 'croix')
garde_corps([(XW1+2, 530, 0), (XW1+2, 1060, 0)], 108, 130, 'fer_noir', 'tube', col=True)
plaque_id((XW1-2.1, 700, ZP+106), (-1, 0, 0), [('UNE MAIN DANS LE DOS', 4.2)], 74, 9)
compte('passerelle')

# ================================================================ 6. TABLEAU DE MARBRE ET BARRES
YT = 1282.; TX = -300.
T = Lot('Tableau_charpente')
for i in range(7): u = TX-240+i*80; T.boite(u-3, u+3, YT+2, YT+9, ZP-2, ZP+286, 'fer_noir')
for z in (ZP+34, ZP+150, ZP+280): T.boite(TX-244, TX+244, YT+4, YT+10, z-3, z+3, 'fer_noir')
for u in (TX-238, TX+238): T.cyl((u, YT+8, ZP+240), (u, Y1-34, ZP+240), 3, 'fer_noir', 6)
T.boite(TX-250, TX+250, YT-8, YT+4, ZP+282, ZP+292, 'laiton_mat'); T.boite(TX-248, TX+248, YT-6, YT+4, ZP+28, ZP+36, 'laiton_mat'); T.fin()
M6 = Lot('Marbre'); g = np.random.default_rng(6)
for i in range(6):
    u = TX-240+i*80; M6.boite(u+1, u+79, YT-2, YT+1, ZP+36, ZP+282, 'encre'); M6.boite(u-1.6, u+1.6, YT-5, YT-1, ZP+34, ZP+282, 'laiton_mat'); M6.boite(u+1, u+79, YT-4, YT-1, ZP+170, ZP+174, 'laiton_mat')
    for _ in range(4):                                                          # veines
        a = V3((u+g.uniform(6, 70), YT-2.3, ZP+g.uniform(50, 250)))
        for _k in range(3): b = a+V3((g.uniform(-14, 14), 0, g.uniform(8, 24))); b.x = min(max(b.x, u+3), u+77); b.z = min(b.z, ZP+278); M6.barreau(a, b, .5, .3, 'fer_blanc', UY, False); a = b
    for q in ((7, 44), (73, 44), (7, 274), (73, 274)): M6.boulon((u+q[0], YT-2.4, ZP+q[1]), -UY, 2.2, 'laiton')
M6.boite(TX+238.4, TX+241.6, YT-5, YT-1, ZP+34, ZP+282, 'laiton_mat'); M6.fin()
cadran(base3((TX, YT-1, ZP+242), UX, -UY), 24, 150, 115, 115, 12, animer=(.02, 1.1))
def petit_cadran(x, y, z, i):
    D = Lot('Petit_cadran'); D.rev([(17.5, 0), (17.5, 7), (14.5, 8), (14.5, 4)], (x, y, z), -UY, 'laiton', 12, False); D.rev([(15, 3), (.1, 4.2)], (x, y, z), -UY, 'email_blanc', 12)
    for k in range(7): a_ = math.radians(210-40*k); D.barreau((x+math.cos(a_)*9.5, y-3.4, z+math.sin(a_)*9.5), (x+math.cos(a_)*13, y-3.4, z+math.sin(a_)*13), 1, .5, 'encre_rouge' if k > 4 else 'encre', UY, False)
    a_ = math.radians(150-21*i); D.rev([(2, 4), (1.4, 7)], (x, y, z), -UY, 'laiton', 8); D.fin()
    o = maillage('Aiguille_petite', [(-3, -.8, 0), (12, 0, 0), (-3, .8, 0)], [(0, 1, 2)], 'encre'); o.matrix_world = base3((x, y-5, z), UX, -UY)@R1(a_, 4, 'Z'); oscillant(o, .05, .7+.13*i)
for i, u in enumerate((-190, -125, -62, 62, 125, 190)): petit_cadran(TX+u, YT-2, ZP+225, i)
K = Lot('Couteaux'); g = np.random.default_rng(12)
for i in range(8):
    u = TX-210+i*60; z = ZP+112; ouvert = i == 5
    for q in (0, 46): K.boite(u-9, u+9, YT-6, YT-2, z+q-7, z+q+7, 'porcelaine'); [K.boite(u+e*4.6-1.2, u+e*4.6+1.2, YT-16, YT-5, z+q-4, z+q+4, 'cuivre') for e in (-1, 1)]
    a = V3((u, YT-12, z)); d = V3((0, -.72, .69)) if ouvert else V3((0, 0, 1)); b = a+d*46
    K.barreau(a, b, 6, 2.6, 'cuivre', UX); K.barreau(b, b+d*3+V3((0, -13, 0)), 2.2, 2.2, 'acier', UX); K.rev([(3.4, -2), (5, 3), (5.4, 11), (2, 15)], b+d*3+V3((0, -13, 0)), -UY, 'porcelaine', 9)
    K.boite(u-10, u+10, YT-15, YT-2, z+62, z+72, 'peinture_noire'); K.boite(u-8, u+8, YT-13, YT-2, z+72, z+96+g.uniform(-6, 8), 'fer_blanc' if False else 'tole')
    K.barreau((u+g.uniform(-3, 3), YT-2.5, z+98), (u+g.uniform(-9, 9), YT-2.5, z+124), 7, .3, 'encre', UY)
    K.boite(u-15, u+15, YT-3.4, YT-1.8, z-26, z-18, 'laiton_mat'); [K.boite(u-9+6*j, u-6+6*j, YT-3.9, YT-3.3, z-24.5, z-19.5, 'encre') for j in range(i % 4+1)]
# rhéostat : 40 plots en arc, frotteur, volant par roue 96 / pignon 16, module 2
ro = V3((TX+130, YT-2, ZP+62))
for k in range(20): t = PI*k/19; K.rev([(1.6, 0), (1.2, 2.2)], ro+V3((math.cos(t)*30, 0, math.sin(t)*22)), -UY, 'fer_noir' if 6 < k < 14 else 'cuivre', 6)
K.barreau(ro+UY*1.5, ro+V3((14, -4, 18)), 3, 2, 'laiton', UY); K.fin()
roue('Roue_rheostat', .2, 96, 1.4, base3((TX-60, YT-8, ZP+68), UX, -UY), 'laiton', 0, trou=1, bras=5, k=2)
roue('Pignon_rheostat', .2, 16, 1.8, base3((TX-60+11.2, YT-8, ZP+68), UX, -UY)@R1(PI/16, 4, 'Z'), 'acier', 0, trou=.5, k=2)
K = Lot('Volant_rheostat'); K.cyl((TX-48.8, YT-2, ZP+68), (TX-48.8, YT-22, ZP+68), 1.4, 'acier', 6); _volant(K, (TX-48.8, YT-14, ZP+68), (0, -1, 0), 11, 'laiton', 10); K.cyl((TX-60, YT-2, ZP+68), (TX-60, YT-12, ZP+68), 1.6, 'acier', 6); K.fin()
lampe_ampoule((TX-112, YT-12, ZP+260), (0, -1, 0), 2.4, puissance=18., portee=3.) if False else None
K = Lot('Temoin'); K.rev([(7, 0), (7, 4), (4, 5)], (TX-130, YT-2, ZP+262), -UY, 'laiton', 10); ar._ampoule(K, (TX-130, YT-9, ZP+262), -UY, 3.6); K.fin()
# barres de cuivre nu : des collecteurs au dos du tableau, puis vers la tour
K = Lot('Barres')
for m in MOTEURS:
    x, y = m['x'], m['y']
    for e, z in ((-1, 560.), (1, 590.)):
        a = V3((x+e*78, y+148, AXZ+52)); K.tube(coudes([tuple(a), (x+e*104, y+168, AXZ+52), (x+e*104, y+168, z), (x+e*104, Y1-56, z), (TX+e*40+(x+140)*.3, Y1-56, z), (TX+e*40+(x+140)*.3, Y1-56, ZP+200)], 9), 3.4, 'cuivre', 6, bouts=True)
        K.barreau((x+e*84, y+142, AXZ+40), tuple(a), 5, 5, 'laiton', UY)
        for yy, zz in ((y+168, z), (Y1-52, z)):
            K.rev([(3, -8), (7, -6), (4, -2), (7, 2), (4, 6), (6, 10)], (x+e*104, yy, zz-12), UZ, 'porcelaine', 8)
            K.cyl((x+e*104, yy, zz-20), (x+e*104, Y1-34 if yy > 1300 else yy, zz-20) if yy > 1300 else (GX+36 if x < -200 else DX-36, yy, zz-20), 2.2, 'fer_noir', 5)
for z in (ZP+190, ZP+214): K.tube([(TX-200, YT+26, z), (TX+290, YT+26, z), (DX-44, YT+26, z)], 4, 'cuivre', 6, bouts=True)
for u in np.arange(TX-190, TX+240, 80): K.boite(u-3, u+3, YT+20, YT+32, ZP+182, ZP+222, 'porcelaine'); K.cyl((u, YT+4, ZP+200), (u, YT+22, ZP+200), 2.4, 'fer_noir', 5)
K.fin()
boite_col((TX, YT+6, ZP+140), (500, 24, 290))
ancre('interaction', (TX, YT-55, ZP+120), (0, 1, 0), action='tableau'); ancre('poste', (TX-40, YT-85, ZP), (0, 1, 0), metier='tableautier')
K = Lot('Grille_isolee'); [K.boite(TX-110+i*12, TX-110+i*12+7, YT-110, YT-40, ZP-1, ZP+3.5, 'fer_noir', '-z') for i in range(19)]; [K.rev([(7, 0), (4, 3), (7, 6)], (TX+u, YT+v, ZP-4), UZ, 'porcelaine', 8) for u in (-104, 110) for v in (-102, -48)]; K.fin()
compte('tableau')

# ================================================================ 7. INTÉRIEUR : entrée, démagnétiseur, lampes, ancres
for x, y, z in ((-640, 160, 700), (-160, 170, 690), (-640, 900, 700), (-180, 920, 720), (-520, 1190, 640)):
    suspension((x, y, z), chute=60, puissance=150, portee=9, groupe='atelier'); K = Lot('Tirant_lampe'); K.cyl((x, y, z-2), (x, y, HE+70), 1, 'fer_noir', 5); K.boite(x-3, x+3, y-200 if y > 500 else y-6, y+6, HE+66, HE+72, 'fer_noir') if False else None; K.fin()
K = Lot('Chemins_lampes'); [K.boite(GX+36, DX-36, y-3, y+3, HE+66, HE+74, 'fer_noir') for y in (160, 170, 900, 920, 1190)]; K.fin()
applique(pan((-848, Y0+38, 0), (0, 1, 0)), 0, 288, 'hublot', 60, 6, groupe='atelier') if False else None
# cercle démagnétiseur près de la porte : bobine Ø 60 sur chariot à rails
K = Lot('Demagnetiseur'); y = 1180.; x = 220.
for e in (-1, 1): K.boite(x-90, x+70, y+e*22-2, y+e*22+2, ZP-1, ZP+4, 'laiton_mat', '-z')
K.boite(x-24, x+24, y-30, y+30, ZP+3, ZP+14, 'fonte'); [K.rev([(7, -2), (7, 2)], (x+u, y+v, ZP+9), UY, 'fer_noir', 8) for u in (-18, 18) for v in (-24, 24)]
K.cyl((x, y, ZP+13), (x, y, ZP+108), 4, 'fonte', 8); o = V3((x, y, ZP+142)); K.rev([(30, -5), (37, -5), (37, 5), (30, 5), (30, -5)], o, UX, 'laiton', 24, False); K.rev([(31, -3.4), (36, -3.4), (36, 3.4), (31, 3.4)], o, UX, 'cuivre', 24, False)
K.boite(x+56, x+90, y-16, y+16, ZP-1, ZP+48, 'fonte', '-z'); K.rev([(12, -14), (12, 14)], (x+73, y, ZP+62), UY, 'laiton_mat', 14); [K.boite(x+73-1.5, x+73+1.5, y-14.5, y+14.5, ZP+62+e*12-1, ZP+62+e*12+1, 'fer_noir') for e in (-1, 1)]; K.col(x-30, x+40, y-30, y+30, ZP, ZP+180); K.fin()
ancre('interaction', (x-60, y, ZP+110), (1, 0, 0), action='demagnetiser'); ancre('assise', (x-55, y, ZP+45), (1, 0, 0))
rayonnage(pan((40, Y1-37, ZP)), 140, 110, 150, 4, 36, graine=3)
# râtelier des bras déposés du balayeur, tabouret à pieds d'isolateur
K = Lot('Ratelier'); x = -700.
K.boite(x-55, x+55, Y1-41, Y1-35, ZP+100, ZP+108, 'fer_noir'); 
for i, u in enumerate((-35, 0, 35)):
    K.cyl((x+u, Y1-36, ZP+104), (x+u, Y1-52, ZP+104), 3, 'laiton', 8)
    if i != 1: K.cyl((x+u, Y1-50, ZP+108), (x+u+3, Y1-50, ZP+62), 5.5, 'tole', 8); K.cyl((x+u+3, Y1-50, ZP+62), (x+u-2, Y1-50, ZP+26), 4, 'porcelaine', 8); K.rev([(5, -5), (5, 5)], (x+u+3, Y1-50, ZP+63), UY, 'laiton_mat', 8); [K.barreau((x+u-2, Y1-50, ZP+27), (x+u-2+q, Y1-50, ZP+15), 2, 2, 'acier', UY) for q in (-5, 0, 5)]
K.rev([(20, 0), (22, 3), (20, 6)], (x+90, Y1-70, ZP+47), UZ, 'fonte', 14)
for e, f in ((-1, -1), (-1, 1), (1, -1), (1, 1)): K.cyl((x+90+e*13, Y1-70+f*13, ZP+2), (x+90+e*9, Y1-70+f*9, ZP+48), 2, 'fer_noir', 6); K.rev([(3, 0), (5, 3), (3, 6), (5, 9), (3, 12)], (x+90+e*13, Y1-70+f*13, ZP-1), UZ, 'porcelaine', 8)
K.col(x+68, x+112, Y1-92, Y1-48, ZP, ZP+52); K.fin(); ancre('assise', (x+90, Y1-70, ZP+52), (0, -1, 0))
for n_, (px, py, liens) in enumerate((( -848, 150, 'b'), (-852, YH+40, 'a,c'), (-852, 900, 'b,d'), (-852, 1180, 'c,e'), (-460, 1140, 'd,f'), (-300, 1160, 'e,g'), (132, 1140, 'f'))):
    ancre('chemin', (px, py, 0 if n_ == 0 else ZP), id='abcdefg'[n_], liens=liens)
ancre('regard', (-848, 100, 160), (0, 1, 0))
compte('interieur')

# ================================================================ 8. TOUR DES DÉPARTS
TG, TD, TP = 340., 660., 420.; XT = (TG+TD)/2; HT = 1390.
FT = pan((XT, 0, 0))
tb = [baie(0, 430, 92, 250, 'cintre'), baie(0, 760, 92, 200, 'cintre'), baie(0, 0, 150, 270, 'arc', nu=True)]
mur(FT, TD-TG, HT, tb, ('brique', .6), 36, None, chants='gd'); [fenetre(FT, b, (2, 6), graine=11+i, allumee=1.) for i, b in enumerate(tb[:2])]
soubassement(FT, TD-TG, 88, 9, 'pierre', [tb[2]], onglets='gd')
mur(pan((TG, TP/2, 0), (-1, 0, 0)), TP, HT-900, [baie(-20, 1090, 80, 190, 'arc')], ('brique', .6), 36, None, z=900, chants='', col=False)
fenetre(pan((TG, TP/2, 0), (-1, 0, 0)), baie(-20, 1090, 80, 190, 'arc'), (2, 4), graine=2, allumee=1.)
mur(pan((TD, TP/2, 0), (1, 0, 0)), TP, HT-760, [], ('brique', .6), 36, None, z=760, chants='', col=False)
mur(pan((XT, TP, 0), (0, 1, 0)), TD-TG, HT-600, [], ('brique', .6), 36, None, z=600, chants='gd', col=False)
boite_col((XT, TP/2+40, 400), (320, TP-80, 800))
for q, l_ in ((FT, TD-TG), (pan((TG, TP/2, 0), (-1, 0, 0)), TP), (pan((TD, TP/2, 0), (1, 0, 0)), TP), (pan((XT, TP, 0), (0, 1, 0)), TD-TG)):
    bandeau(q, l_, 1020, 'pierre', 'larmier', onglets='gd'); (corniche(q, l_, HT-70, 34, 70, 'brique', onglets='gd', pas=80, detail=0) if q is FT else bandeau(q, l_, HT-30, 'pierre', 'plat', onglets='gd'))
terrasse(TG+2, TD-2, 2, TP-2, HT-4, 30)
for c in (-1, 1): chaine_angle(FT, TD-TG, 90, 1010, 'g' if c < 0 else 'd', 'pierre', 34)
# grand voltmètre de rue : trait rouge à 115
K = Lot('Chassis_voltmetre', FT); zc = 1190.
K.rev([(112, 0), (132, 0), (134, -10), (126, -16), (112, -12), (112, 0)], (0, -2, zc), UY, 'fonte', 36, False) if False else K.rev([(110, -2), (132, -2), (134, 8), (126, 16), (110, 12), (110, -2)], (0, 0, zc), -UY, 'fonte', 36, False)
K.rivets([(122*math.cos(t), -16, zc+122*math.sin(t)) for t in np.arange(16)*PI/8], -UY, 4.4, 'laiton')
for e in (-1, 1): K.bande([(-2, zc-180), (10, zc-176), (22, zc-128), (22, zc-112), (-2, zc-112)], e*70-8, e*70+8, 'fonte')
K.boite(-140, 140, -34, 4, zc+134, zc+146, 'zinc'); K.boite(-132, 132, -28, 4, zc+128, zc+135, 'fer_noir'); K.fin()
cadran(base3((XT, -9, zc), UX, -UY), 108, 150, 115, 115, 15, animer=(.015, .9))
for e in (-1, 1): applique(FT, e*122, 1045, 'col', 50, 5, 22, graine=3) if False else None
applique(FT, 0, 1345, 'col', 90, 6, 44, graine=3)
# porte des départs : grille sur les barres, huit câbles sous plomb qui plongent au pavé
K = Lot('Niche_departs', FT); K.boite(-75, 75, 30, 36, 0, 270, 'trou'); 
for i in range(8):
    u = -63+i*18; K.cyl((u, 24, 24), (u, 24, 215+8*(i % 3)), 3.4, 'cuivre', 7); K.rev([(4, 0), (7, 4), (4, 8), (7, 12), (4, 16)], (u, 24, 200), UZ, 'porcelaine', 8)
    K.tube(coudes([(u, 24, 66), (u, 4, 56), (u, -22-(i % 2)*6, 36), (u, -22-(i % 2)*6, -4)], 9), 2.6, 'fer_blanc', 6, bouts=True); K.boite(u-4.5, u+4.5, -32-(i % 2)*6, -14-(i % 2)*6, -1, 5, 'fonte', '-z')
    K.boite(u-4, u+4, 20, 30, 60, 74, 'fonte')
K.boite(-80, 80, 14, 28, 210, 218, 'fer_noir'); K.boite(-80, 80, 14, 28, 16, 26, 'fer_noir')
for u in np.arange(-72, 73, 24): K.cyl((u, -5, 90), (u, -5, 268), 1.5, 'fer_noir', 5)
for z in (92, 180, 262): K.boite(-78, 78, -7, -3, z-2.4, z+2.4, 'fer_noir')
K.col(-75, 75, -8, 36, 0, 270); K.fin()
affiche(FT, -122, 190, 'cons_cable_110', 36, y=-2); compteur(FT, 118, 150, .7, 'courant', graine=4)
plaque_id((XT, -.02, 318), (0, -1, 0), [('DYNAMO DE DISTRICT', 11), ('110 VOLTS  ·  HUIT DÉPARTS', 6.5)], 190, 38)
# herse d'isolateurs : quatre montants, trois traverses, fils
K = Lot('Herse')
for x in (XT-105, XT+105):
    for y in (110, 300): K.barreau((x, y, HT-30), (x, y, 1730), 10, 10, 'fer_noir', UY); K.boite(x-16, x+16, y-16, y+16, HT-4, HT+6, 'fonte')
    for z0_, z1_ in ((HT, 1520), (1520, 1640), (1640, 1730)): K.barreau((x, 110, z0_), (x, 300, z1_), 4, 3, 'fer_noir', UX); K.barreau((x, 300, z0_), (x, 110, z1_), 4, 3, 'fer_noir', UX)
for z, l_ in ((1520, 150), (1625, 185), (1726, 140)):
    for y in (110, 300):
        K.boite(XT-l_, XT+l_, y-4, y+4, z-5, z+5, 'fer_noir')
        for u in np.linspace(-l_+12, l_-12, 6 if l_ > 150 else 4):
            if abs(abs(u)-105) < 14: continue
            K.rev([(2.4, 4), (8, 9), (3.5, 15), (7, 20), (1.5, 30)], (XT+u, y, z), UZ, 'porcelaine', 7)
    for u in np.linspace(-l_+12, l_-12, 6 if l_ > 150 else 4):
        if abs(abs(u)-105) < 14: continue
        K.tube([(XT+u, 110, z+26), (XT+u, 205, z+17), (XT+u, 300, z+26)], 1.1, 'cuivre', 4)
K.cyl((XT, 205, 1730), (XT, 205, 1800), 2.4, 'fer_noir', 6); K.boite(XT-105, XT+105, 200, 210, 1726, 1734, 'fer_noir'); K.rev([(.1, -8), (5, 0), (.1, 8)], (XT, 205, 1792), UZ, 'laiton', 8)
# départs vers les traverses : descentes du toit
for u in (-140, -70, 70, 140): K.tube([(XT+u, 300, 1651), (XT+u*.8, 380, 1540), (XT+u*.55, 396, HT+20), (XT+u*.55, 396, HT-10)], 1.6, 'cuivre', 4); K.rev([(5, 0), (8, 6), (4, 12)], (XT+u*.55, 396, HT-2), UZ, 'porcelaine', 8)
K.fin()
garde_corps([(TG+22, 22, HT-4), (TD-22, 22, HT-4)], 90, 100, 'fonte', 'croix', col=False)
echelle(pan((XT, TP, 0), (0, 1, 0)), 80, 750, HT+20, 42, 18, crinoline=True) if False else echelle(pan((TD, 210, 0), (1, 0, 0)), 120, 790, HT+10, 40, 16, crinoline=False)
compte('tour')

# ================================================================ 9. ATELIER EST (mitoyen des Bains)
AG, AD, AY, AH = 660., 960., 150., 790.; XA = (AG+AD)/2
FA = pan((XA, AY, 0))
ab = [baie_porte(-64, 'P2'), baie(68, 110, 120, 190, 'arc'), baie(-20, 440, 210, 230, 'arc')]
mur(FA, AD-AG, AH, ab, BR, 36, None, chants='g'); porte(FA, ab[0], etat='fermee', mat='peinture_bleue', graine=9); [fenetre(FA, b, (4, 4) if i else (3, 5), graine=20+i, allumee=.8) for i, b in enumerate(ab[1:])]
soubassement(FA, AD-AG, 80, 7, 'pierre', ab, onglets='g'); corniche(FA, AD-AG, AH-60, 26, 60, 'brique', pas=70, detail=0)
auvent(FA, -58, 280, 150, 84, graine=4)
mur(pan((AD, (AY+RY)/2, 0), (1, 0, 0)), RY-AY, AH, [], BR, 36, None, chants='h', col=False)
mur(pan((AG, (AY+420)/2, 0), (-1, 0, 0)), 420-AY, AH, [], BR, 36, None, chants='', col=False) if False else None
AB = pan((XA, RY, 0), (0, 1, 0)); bb = [baie(20, 150, 120, 180, 'arc'), baie(20, 470, 120, 180, 'arc')]
mur(AB, AD-AG, AH, bb, BR, 36, None, chants='g'); [fenetre(AB, b, (3, 4), graine=30+i, allumee=.5) for i, b in enumerate(bb)]
terrasse(AG, AD, AY, RY, AH-4, 40, sauf='g')
boite_col((XA, (AY+RY)/2+10, 400), (300, RY-AY-40, 800))
K = Lot('Lanterneau_atelier')                                  # deux lanterneaux bas sur l'atelier du tableautier
for y0_ in (650, 1040):
    K.boite(AG+60, AD-60, y0_, y0_+300, AH-6, AH+26, 'brique'); K.boite(AG+52, AD-52, y0_-8, y0_+308, AH+24, AH+30, 'zinc')
    for u in np.linspace(AG+62, AD-62, 5): K.barreau((u, y0_, AH+28), (u, y0_+150, AH+108), 6, 6, 'fer_noir', UY); K.barreau((u, y0_+300, AH+28), (u, y0_+150, AH+108), 6, 6, 'fer_noir', UY)
    for a, b in ((y0_, y0_+150), (y0_+300, y0_+150)): K.add('vitre_sale', [(AG+62, a, AH+31), (AD-62, a, AH+31), (AD-62, b, AH+108), (AG+62, b, AH+108)], [(0, 1, 2, 3)] if a < b else [(3, 2, 1, 0)])
    K.boite(AG+58, AD-58, y0_+144, y0_+156, AH+104, AH+114, 'zinc')
    for u in (AG+62, AD-62): K.add('zinc', [(u, y0_, AH+29), (u, y0_+300, AH+29), (u, y0_+150, AH+108)], [(0, 1, 2)] if u > XA else [(2, 1, 0)])
K.fin()
citerne((XA, 1620, AH-4), 100, 140, 70, graine=5)
ventilateur((XA+40, 330, AH-4), 34, 110, (0, -1, 0))
train_mural(FA, 74, 374, (18, 40, 20), (8., -4.), .35, grille=True) if False else train_mural(FA, 86, 374, (16, 30, 14), (30., -20.), .35)
descente(FA, 135, 2, AH-60, 5.5, 'zinc', graine=2)
compte('atelier est')

# ================================================================ 10. CORPS ARRIÈRE
RH = 560.
AR = pan(((GX+DX)/2, RY, 0), (0, 1, 0)); xr = lambda x: (GX+DX)/2-x
rb = [baie(xr(140), 0, 118, 250, 'droit', passe=False), baie(xr(-60), 250, 110, 170, 'arc'), baie(xr(-760), 210, 150, 210, 'arc')]
mur(AR, LH, RH, rb, BR, 36, None, chants='gd'); [fenetre(AR, b, (4, 4), graine=40+i, allumee=.6) for i, b in enumerate(rb[1:])]
porte_b = baie_porte(xr(140), 'P2'); porte(AR, porte_b, etat='fermee', mat='peinture_rouge', graine=2) if False else None
K = Lot('Trappe_arriere', AR); u = xr(140); K.boite(u-59, u+59, 10, 16, 0, 250, 'tole_rouillee'); [K.boite(u-59, u+59, 7, 11, z, z+7, 'fer_noir') for z in (20, 110, 215)]; K.rivets([(u+q, 6.6, z+3.5) for q in (-48, -16, 16, 48) for z in (20, 110, 215)], (0, -1, 0), 2.6, 'fonte'); K.rev([(9, 0), (9, 3)], (u+36, 4, 120), UY, 'laiton', 10); K.fin()
condenseur(AR, xr(-430), 20, 520, 3, 13, 50, 28, graine=2, detail=0)
soubassement(AR, LH, 80, 7, 'pierre', [rb[0]], onglets='gd'); corniche(AR, LH, RH-56, 24, 56, 'brique', pas=90, detail=0, onglets='g')
purge(AR, xr(10), 320, graine=3); compteur(AR, xr(240), 170, .3, 'vapeur', graine=5); rapiecage(AR, xr(-650), 420, 90, 60, graine=7); affiche(AR, xr(40), 190, 'cons_braise_seuil', 42)
descente(AR, xr(300), 2, RH-56, 5.5, 'cuivre', graine=4); bouche_purge(AR, xr(-600), 24, debit=1.)
WR = pan((GX, (Y1+RY)/2, 0), (-1, 0, 0))
vb = [baie(-90, 220, 110, 170, 'arc')]
mur(WR, RY-Y1, RH, vb, BR, 36, None, chants='d'); fenetre(WR, vb[0], (3, 4), graine=50, allumee=.6); soubassement(WR, RY-Y1, 80, 7, 'pierre', [], onglets='gd'); corniche(WR, RY-Y1, RH-56, 24, 56, 'brique', pas=90, detail=0, onglets='d')
gaine(WR, 140, 2, RH-50, 34, 20, graine=2); applique(WR, -200, 262, 'abat', 60, 7)
terrasse(GX+2, DX, Y1, RY-2, RH-4, 36, sauf='av')
boite_col((XC, (Y1+RY)/2, RH/2), (LH-20, RY-Y1-20, RH))
# accumulateurs : corps intermédiaire sous pan de zinc
mur(pan((TG+160, RY, 0), (0, 1, 0)), 320, 700, [baie(0, 420, 130, 190, 'arc')], BR, 36, None, chants='gd', col=True)
fenetre(pan((TG+160, RY, 0), (0, 1, 0)), baie(0, 420, 130, 190, 'arc'), (3, 4), graine=60, allumee=.5)
mur(pan((TG, (Y1+RY)/2, 0), (-1, 0, 0)), RY-Y1, 700-RH, [], BR, 30, None, z=RH, chants='', col=False)
terrasse(TG, TD, TP, RY-2, 696, 30, sauf='av d')
sheds(TG+16, TD-16, 520, 1020, 694, n=1, h=130, mur_mat='tole', allumee=.4, graine=8)
reservoir((-330, 1650, RH-4), 340, 78, 90, 0, graine=6, detail=0)
ventilateur((-720, 1560, RH-4), 44, 120, (-1, 0, 0), .9); ventilateur((150, 1800, RH-4), 30, 80, (0, 1, 0), 1.6)
K = Lot('Conduite_toit'); K.tube(coudes([(-330, 1690, RH+180), (-330, 1690, RH+330), (-330, 1430, RH+330), (-330, 1398, RH+330)], 30), 9, 'cuivre', 10, bouts=True); _bride(K, (-330, 1560, RH+330), UY, 9); _vanne(K, (-330, 1490, RH+330), UY, UZ, 8); K.fin()
echappement(AR, xr(250), RH-20, 1240, 18, 30, soupape=True, rythme=.05, graine=8) if False else echappement(pan((0, Y1+40, 0), (0, 1, 0)), -250, RH-6, 1500, 22, 6, soupape=True, rythme=.05, graine=8, detail=0)
applique(AR, xr(100), 290, 'gaz', 70, 8)
compte('arriere')

# ================================================================ 11. CE QU'ON TOUCHE, SUR LA RUE ET LA VENELLE
FR = pan((0, Y0, 0))
boite_livrets(FR, -752, 128) if False else None
affiche(pan((0, 6, 0)), -752, 150, 'cons_je_monte', 44) if False else None
affiche(pan((0, 6, 0)), -190, 158, 'ens_controle_plombs', 78)
compteur(pan((0, 6, 0)), -752, 150, .55, 'courant', graine=8)
applique(pan((0, 6, 0)), -752, 310, 'abat', 90, 9); applique(pan((0, 22, 0)), -190, 640, 'col', 70, 8, 30)
train_mural(pan((0, 6, 0)), -190, 345, (18, 34, 20), (72., 108.), .5, marge=5)
# borne de district : prête le courant à un câble traîné
K = Lot('Borne'); x, y = 270., -32.
K.rev([(22, -1), (24, 8), (16, 14), (13, 90), (18, 96), (19, 110), (8, 118), (.1, 120)], (x, y, 0), UZ, 'peinture_noire', 14); K.boite(x-13, x+13, y-20, y-11, 56, 94, 'laiton_mat'); K.boulon((x+8, y-19.6, 74), -UY, 2.4, 'fer_noir')
for e in (-1, 1): K.rev([(3.4, 0), (3.4, 11), (2, 13)], (x+e*4.5, y-12, 46), -UY, 'cuivre', 8)
K.cyl((x+14, y, 102), (x+30, y, 102), 2.6, 'acier', 8); K.cyl((x+30, y, 102), (x+40, y-8, 130), 2, 'acier', 6); K.rev([(3.6, -6), (3.6, 6)], (x+40, y-8, 130), V3((.3, -.25, .9)).normalized(), 'porcelaine', 8); K.col(x-22, x+22, y-22, y+22, 0, 120); K.fin()
ancre('interaction', (x, y-30, 80), (0, 1, 0), action='borne')
[chasse_roue((u, -30, 0)) for u in (-940, 320, 940)]
# venelle : descentes, compteur de Veine, fusibles, câble sous plomb
descente(WO, yo(110), 2, HE-40, 5.5, 'zinc', graine=1); compteur(WO, yo(1140), 160, .8, 'vapeur', graine=3); fusibles(WO, yo(830), 130, graine=2)
affiche(WO, yo(1290), 190, 'prop_veine', 40); applique(WO, yo(720), 290, 'abat', 60, 7); purge(WO, yo(360), 310, graine=6); rapiecage(WO, yo(700), 360, 74, 54, graine=3); banc_veine(WO, yo(640), 150)
K = Lot('Cable_plomb', WO); K.tube(coudes([(yo(830), -5, 195), (yo(830), -5, 470), (yo(120), -5, 470), (yo(120), -5, 540), (yo(62), -5, 540)], 18), 2.2, 'fer_blanc', 6, bouts=True)
for u in np.arange(yo(800), yo(140), 62): K.boite(u-2, u+2, -8, 1, 466, 474, 'fer_noir')
K.fin()
K = Lot('Tuyauterie_venelle')
for z, r_, m_, q in ((330, 13, 'laine_laitier', 30), (366, 7, 'cuivre', 24), (232, 4, 'peinture_rouge', 16)):
    K.tube(coudes([(GX+2, 150, z), (GX-q, 150, z), (GX-q, 1340, z), (GX+2, 1340, z)], 16), r_, m_, 8, bouts=True)
    for y in np.arange(230, 1320, 150): K.rev([(r_+1.4, -3), (r_+1.4, 3)], (GX-q, y, z), UY, 'fer_blanc' if z == 330 else 'laiton', 8)
for y in np.arange(200, 1340, 200): K.boite(GX-44, GX+1, y-4, y+4, 309, 317, 'fer_noir'); K.barreau((GX, y, 268), (GX-36, y, 312), 6, 6, 'fer_noir', UY)
for y0_ in (200., 870.):                            # serpentins de condensation
    for k in range(11): K.boite(GX-24, GX-4, y0_+k*13, y0_+k*13+5, 24, 150, 'fonte')
    for z in (32, 142): K.tube([(GX-14, y0_-10, z), (GX-14, y0_+146, z)], 6, 'cuivre', 8, bouts=True)
    K.tube(coudes([(GX-14, y0_+146, 142), (GX-14, y0_+160, 142), (GX-16, y0_+160, 232)], 8), 4, 'cuivre', 6, bouts=True); K.col(GX-26, GX, y0_-10, y0_+160, 0, 155)
K.fin()
# cendre et suie : au pied des murs, sous les colonnes, sur les corniches
depot(GX, 330, -2, 44, .2, 2.6, 'cendre', 3) if False else None
for x0_, x1_ in ((-700, -560), (-140, -100), (660, 700), (840, 955)): depot(x0_, x1_, 6, 46, .4, 3, 'cendre', int(x0_) % 97)
depot(GX+4, DX-4, 2, 40, 996, 5, 'neige', 5) if False else None
depot(AG+40, AD-90, AY+90, 470, AH-4, 3, 'neige', 2); depot(GX+80, -600, 1520, 1760, RH-4, 3, 'neige', 4); depot(TG+60, TD-60, 1150, 1700, 696, 3, 'neige', 6)
K = Lot('Huile_et_suie'); g = np.random.default_rng(21)
for m in MOTEURS:
    for dy, u in ((-82, 215), (-82, 60), (174, 215), (174, 70), (-30, 60)):
        cx, cy = m['x']+m['s']*(u+g.uniform(-20, 20)), m['y']+dy+g.uniform(-14, 14); K.rev([(g.uniform(9, 22), .25), (.1, .5)], (cx, cy, 0), UZ, 'bitume', 6, False)
        K.rev([(g.uniform(3, 7), .2), (.1, .4)], (cx+g.uniform(-34, 34), cy+g.uniform(-24, 24), 0), UZ, 'bitume', 5, False)
for y, ze in ((470, 850.), (985, 905.)):
    for u, l_ in ((-12, 150.), (5, 240.), (17, 100.)): K.boite(GX-.3, GX+.3, y+u-3, y+u+3, ze-40-l_, ze-40, 'bitume')
K.fin()
compte('details')
exporter(dict(titre='Dynamo de district', resume='Deux moteurs compound à volant de 4,7 m, induits à balais, tableau de marbre et huit départs ; on la visite par la passerelle', fiche='docs/energie/reseau-electrique/dynamos-de-district.md'), taille=(1920, 1980, 1800), tolerer=('Graduation', 'Aiguille', 'Compteur_email_blanc', 'Aiguille_petite', 'Compteur_laiton', 'Compteur_encre'))
