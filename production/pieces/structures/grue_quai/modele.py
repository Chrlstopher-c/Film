"""Grue de quai à vapeur, consciente, sur portique roulant (VIL-TRANS-CANAL).
Repère : origine au sol sous le milieu du portique ; -Y vers le canal. Les roues portent sur les deux rails du quai (quai_mur) en y = +170 et y = -230,
table de roulement à z = 11,6. Le portique laisse passer les porteurs et le réverbère du quai (mât de 520 en (0 ou -200, -120)).
Cinq réponses : houille (soute arrière) -> chaudière de tourelle -> cylindres oscillants, pignon de 14, roue de 50, tambour -> câble, flèche, benne ;
rejet : cheminée et soupape ; entretien : graisseurs, échelle du pied arrière droit, plaques datées."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
demarrer('grue_quai', 'structure')
rg = np.random.default_rng(58)
AY = -30.                                   # axe d'orientation de la tourelle
RAILS = (170., -230.); RTOP = 11.6
PX = 292.                                   # plan des pieds
FY, FZ = -150., 790.                        # pied de flèche
E0 = 40.; LJ = 960.                         # élévation au repos, longueur
H0 = 330.; BB = 220.                        # bas de benne au repos ; du bas de benne au moufle
def dir_(e): return V3((0, -math.cos(math.radians(e)), math.sin(math.radians(e))))
def nor_(e): return V3((0, math.sin(math.radians(e)), math.cos(math.radians(e))))
FOOT = V3((0, FY, FZ)); TIP = FOOT+dir_(E0)*LJ; ZT = TIP.z; L0 = ZT-(H0+BB)

def morceau(L, x, y, z, r, mat='charbon'):
    V = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, .85), (0, 0, -.6)], float)*r*rg.uniform(.6, 1.3, (6, 1)); a = rg.uniform(0, 6.3); c, s = math.cos(a), math.sin(a)
    L.add(mat, V@np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])+(x, y, z), [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)])

def laced(L, a, b, w, pas, mat='fer_noir', haut=(0, 1, 0)):
    """poutre à treillis en quatre cornières entre a et b, section carrée de côté w"""
    a, b = V3(a), V3(b); d = (b-a).normalized(); u = V3(haut); u = (u-d*u.dot(d)).normalized(); v = d.cross(u); h = w/2
    C = [u*h+v*h, -u*h+v*h, -u*h-v*h, u*h-v*h]
    for c in C: L.barreau(a+c, b+c, 6, 6, mat, haut=u)
    n = max(2, int((b-a).length/pas))
    for i in range(n):
        p, q = a+(b-a)*(i/n), a+(b-a)*((i+1)/n)
        for k in range(4):
            c0, c1 = C[k], C[(k+1) % 4]
            if i % 2: c0, c1 = c1, c0
            L.barreau(p+c0, q+c1, 4, 1.4, mat, haut=(C[k]+C[(k+1) % 4]).normalized())
    for p in (a, b):
        for k in range(4): L.barreau(p+C[k], p+C[(k+1) % 4], 7, 2, mat, haut=(C[k]+C[(k+1) % 4]).normalized())

# ======================= 1. BOGIES : quatre chariots à deux roues sur les rails du quai =======================
for ix, sx in enumerate((-1, 1)):
    for iy, yr in enumerate(RAILS):
        B = Lot('Bogie'); x0 = sx*PX
        for dx in (-48, 48):
            c = (x0+dx, yr, RTOP+30)
            tour('Roue_rail', [(0, -9), (28, -9), (30, -7), (30, 6), (37, 7), (37, 10), (10, 11), (7, 14), (0, 14)], repere(c, (0, -1 if yr < 0 else 1, 0)), 'fonte', 12)
            B.cyl((x0+dx, yr-26, RTOP+30), (x0+dx, yr+26, RTOP+30), 5, 'acier_poli', 8)
            for s in (-1, 1): B.boite(x0+dx-13, x0+dx+13, yr+s*15-3 , yr+s*15+9 if s > 0 else yr+s*15+3, RTOP+18, RTOP+42, 'fonte'); B.cyl((x0+dx, yr+s*22, RTOP+30), (x0+dx, yr+s*28, RTOP+30), 7, 'laiton', 8)
        for s in (-1, 1):
            B.boite(x0-86, x0+86, yr+s*20-3, yr+s*20+3, RTOP+40, RTOP+76, 'peinture_noire')
            B.rivets([(x0+u, yr+s*23.5, RTOP+z) for u in range(-78, 80, 26) for z in (46, 70)], (0, s, 0), 1.9, 'acier')
        B.boite(x0-70, x0+70, yr-24, yr+24, RTOP+72, RTOP+88, 'peinture_noire'); B.boite(x0-30, x0+30, yr-30, yr+30, RTOP+86, RTOP+98, 'fonte'); B.rivets([(x0+i*22, yr+j*24, RTOP+98) for i in (-1, 1) for j in (-1, 1)], UZ, 3, 'acier')
        for s in (-1, 1):   # butoirs à ressort et chasse-pierres
            B.cyl((x0+s*84, yr, RTOP+56), (x0+s*104, yr, RTOP+56), 5, 'acier', 8); B.cyl((x0+s*102, yr, RTOP+56), (x0+s*110, yr, RTOP+56), 11, 'fonte', 10)
            B.boite(x0+s*88-3, x0+s*88+3, yr-22, yr+22, 9, RTOP+53, 'fer_noir')
        # pince de rail desserrée : sa mâchoire pend près du champignon
        B.boite(x0-8, x0+8, yr+22, yr+27, 6, RTOP+44, 'acier'); B.boite(x0-8, x0+8, yr+12, yr+27, 6, 10, 'acier'); B.cyl((x0, yr+20, RTOP+44), (x0, yr+32, RTOP+44), 3, 'laiton', 8)
        B.col(x0-108, x0+108, yr-32, yr+32, 0, RTOP+98); B.fin()
# translation : train droit sur le flanc extérieur de deux bogies, pignon menant sur l'arbre qui monte le long du pied
for sx in (-1, 1):
    Mg = base3((sx*PX-48, -230-33, RTOP+30), (1, 0, 0), (0, -1, 0))
    roue('Roue_translation', 2., 22, 5., Mg, 'bronze', trou=6, bras=5)
    Mp, ph = engrener(Mg, 2., 22, 14, math.radians(20))
    roue('Pignon_translation', 2., 14, 7., Mp@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=3)
    c = Mp.translation; T = Lot('Arbre_translation'); T.cyl(Mg@V3((0, 0, -14)), Mg@V3((0, 0, 6)), 5, 'acier_poli', 8); T.cyl((c.x, -232, c.z), (c.x, -270, c.z), 4, 'acier_poli', 8)
    T.boite(c.x-11, c.x+11, -261, -250, c.z-12, c.z+12, 'fonte')
    T.cyl((c.x, -256, c.z), (c.x, -256, 620), 3.4, 'acier', 8)
    for z in (150, 340, 520): T.boite(c.x-7, c.x+7, -262, -238, z-5, z+5, 'fonte'); T.cyl((c.x, -256, z-8), (c.x, -256, z+8), 6, 'bronze', 8); T.boite(min(c.x, sx*PX)-4, max(c.x, sx*PX)+4, -246, -238, z-4, z+4, 'fer_noir')
    T.boite(c.x-10, c.x+10, -268, -244, 604, 624, 'fonte'); T.fin()

# ======================= 2. PORTIQUE : quatre pieds treillis, arcs, tirants, tablier à 610 =======================
P = Lot('Portique')
for sx in (-1, 1):
    for yr in RAILS:
        x = sx*PX
        P.boite(x-26, x+26, yr-26, yr+26, RTOP+96, RTOP+106, 'fer_noir')
        laced(P, (x, yr, RTOP+104), (x, yr, 612), 30, 53)
        P.col(x-19, x+19, yr-19, yr+19, 90, 620)
        P.boite(x-24, x+24, yr-24, yr+24, 596, 614, 'fer_noir')
        for z in (RTOP+125, 330, 580):
            for s in (-1, 1): P.boite(x-19, x+19, yr+s*19-1, yr+s*19+1, z-17, z+17, 'tole'); P.rivets([(x+u, yr+s*20, z+w) for u, w in ((-12, 10), (12, -10))], (0, s, 0), 1.7, 'bronze')
    # flanc : arc bas de caisson et tirants croisés au-dessus de 380
    x = sx*PX; ys = np.linspace(-230, 170, 11); zarc = [430+150*math.sin(math.pi*i/10) for i in range(11)]
    for i in range(10): P.barreau((x, ys[i], zarc[i]), (x, ys[i+1], zarc[i+1]), 14, 9, 'fer_noir', haut=(1, 0, 0))
    P.barreau((x, -230, 398), (x, -30, 604), 3.5, 3.5, 'acier'); P.barreau((x, 170, 398), (x, -30, 604), 3.5, 3.5, 'acier')
    P.cyl((x-6, -30, 586), (x+6, -30, 586), 9, 'laiton_mat', 8); P.boite(x-5, x+5, -40, -20, 574, 608, 'fer_noir')
# entretoises hautes et goussets le long des rails (au-dessus du réverbère)
for yr in RAILS:
    for sx in (-1, 1):
        P.barreau((sx*PX, yr, 455), (sx*170, yr, 608), 9, 7, 'fer_noir', haut=(0, 1, 0))
        P.boite(sx*170-22, sx*170+22, yr-5, yr+5, 594, 612, 'fer_noir'); P.rivets([(sx*170+u, yr-6, 603) for u in (-14, 0, 14)], (0, -1, 0), 1.8, 'bronze')
# poutres de rive (caissons rivetés), traverses, plancher
for yr in RAILS:
    P.boite(-338, 338, yr-13, yr+13, 610, 652, 'peinture_verte')
    for s in (-1, 1):
        P.boite(-338, 338, yr+s*15-2, yr+s*15+2, 610, 616, 'fer_noir'); P.boite(-338, 338, yr+s*15-2, yr+s*15+2, 646, 652, 'fer_noir')
        P.couture((-326, yr+s*13.6, 622), (326, yr+s*13.6, 622), 48, 1.8, 'bronze', (0, s, 0))
    for x in range(-260, 300, 104):
        P.boite(x-3, x+3, yr-15, yr+15, 615, 648, 'fer_noir')
for x in (-320, -292, -150, 0, 150, 292, 320): P.boite(x-7, x+7, -230, 170, 620, 648, 'fer_noir')
for i, x in enumerate(range(-336, 336, 112)):
    for j, (y0, y1) in enumerate(((-268, -122), (-122, 40), (40, 208))):
        m = 'tole_rouillee' if (i, j) in ((1, 2), (4, 0)) else 'plaque_sol'
        P.boite(x+.8, x+111.2, y0+.8, y1-.8, 651, 655+((i+j) % 2)*.5, m)
        P.rivets([(x+9, y0+9, 655), (x+102, y0+9, 655), (x+9, y1-9, 655), (x+102, y1-9, 655)], UZ, 2.2, 'acier', True)
P.col(-338, 338, -268, 208, 612, 655)
P.fin()
garde_corps([(-334, -263, 655), (334, -263, 655), (334, 204, 655), (316, 204, 655)], h=100, pas=150, genre='tube', col=True)
garde_corps([(238, 204, 655), (-334, 204, 655), (-334, -263, 655)], h=100, pas=115, col=True)
# évacuation : descente d'eau sur le pied arrière gauche
E = Lot('Descente'); E.tube(coudes([(-320, 196, 652), (-320, 196, 570), (-308, 183, 540), (-308, 183, 30), (-308, 215, 16)], 9), 5, 'zinc', 8); E.rev([(5, 0), (11, 16), (12, 18)], (-320, 196, 632), UZ, 'zinc', 10)
for z in (120, 300, 480): E.boite(-309, -296, 178, 188, z-3, z+3, 'fer_noir')
E.fin(); vapeur((-308, 218, 14), (0, .3, -1), .25, .05, .2, genre='goutte', rythme=1.2)

# échelle du pied arrière droit
echelle(pan((PX-2, 213, 0), (0, 1, 0)), 0, 4, 655, larg=46, recul=19)
Sc = Lot('Scellements'); [Sc.boite(PX-27+46*i, PX-21+46*i, 182, 234, z-3, z+3, 'fer_noir') for i in (0, 1) for z in (130, 330, 540)]; [Sc.boite(PX-28, PX+24, 180, 188, z-3, z+3, 'fer_noir') for z in (130, 330, 540)]; Sc.fin()
boite_col((PX-2, 196, 140), (52, 8, 280))

# ======================= 3. COURONNE D'ORIENTATION (fixe) =======================
C = Lot('Socle_couronne'); C.rev([(178, 0), (178, 10), (150, 12), (90, 12)], (0, AY, 653), UZ, 'fonte', 32)
for x in (-150, 150): C.boite(x-14, x+14, -230, 170, 642, 656, 'fer_noir')
C.rivets([(170*math.cos(a), AY+170*math.sin(a), 663) for a in np.linspace(0, 2*math.pi, 24, endpoint=False)], UZ, 3.5, 'acier'); C.fin()
ZR = 672.; MR = Matrix.Translation((0, AY, ZR))
roue('Couronne_orientation', 2., 112, 14., MR, 'laiton_mat', trou=96)

# ======================= 4. TOURELLE : tout ce qui suit tourne =======================
orient = pivot('orient', (0, AY, 690))
Mp, ph = engrener(MR, 2., 112, 16, math.radians(48))
pin_o = pivot('pignon_orient', Mp.translation, orient)
o = roue('Pignon_orientation', 2., 16, 18., Mp@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=4); attacher(o, pin_o)
with pris(pin_o): barre('Arbre_orient', (Mp.translation.x, Mp.translation.y, 660), (Mp.translation.x, Mp.translation.y, 726), 4.5, 'acier_poli')

drum_c = V3((64, 0, 786)); Md = repere(drum_c, (1, 0, 0)); Mi = Md.to_3x3().inverted()
a_ = Mi@V3((0, .97, .24)); ang = math.atan2(a_.y, a_.x)
Mpi, phi = engrener(Md, 2., 50, 14, ang); pc = Mpi.translation.copy()
with pris(orient):
    T = Lot('Tourelle')
    T.rev([(128, 0), (150, 2), (150, 8), (132, 10), (60, 12)], (0, AY, 678), UZ, 'fonte', 28)       # galet de roulement
    cont = [(-205, -228), (130, -228), (214, -130), (214, 196), (150, 236), (-160, 236), (-214, 170), (-214, -150)]
    T.prisme([(x, y) for x, y in cont], 26, 'peinture_noire', T=Matrix.Translation((0, 0, 703)))
    for a, b in zip(cont, cont[1:]+cont[:1]):
        d = np.subtract(b, a); n = (d[1], -d[0], 0); n = V3(n).normalized()
        T.couture((a[0]+n.x*1, a[1]+n.y*1, 703), (b[0]+n.x*1, b[1]+n.y*1, 703), 34, 1.8, 'bronze', tuple(n))
    # longerons du pied de flèche et flasques
    for s in (-1, 1):
        T.boite(s*58-7, s*58+7, -214, 40, 714, 738, 'fer_noir')
        T.prisme([(-196, 716), (-104, 716), (-128, 800), (-164, 812), (-184, 792)], 12, 'peinture_verte', T=base3((s*58, 0, 0), (0, 1, 0), (0, 0, 1)) if False else Matrix(((0, 0, 1, s*58), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))))
        T.cyl((s*46, FY, FZ), (s*72, FY, FZ), 14, 'bronze', 12); T.cyl((s*72, FY, FZ), (s*78, FY, FZ), 7, 'laiton', 8)
    T.cyl((-78, FY, FZ), (78, FY, FZ), 7, 'acier_poli', 10)
    # flasques du treuil, paliers
    for x in (-58, 54):
        T.prisme([(-52, 714), (96, 714), (84, 760), (14, 806), (-14, 806), (-40, 760)], 8, 'peinture_verte', T=Matrix(((0, 0, 1, x), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))))
        T.cyl((x-8, 0, 786), (x+8, 0, 786), 14, 'bronze', 10); T.cyl((x-7, pc.y, pc.z), (x+7, pc.y, pc.z), 9, 'bronze', 8)
    # deux cylindres oscillants : sommiers
    T.boite(70, 98, 116, 140, 714, 786, 'fonte'); T.boite(70, 98, pc.y-12, pc.y+12, 850, 872, 'fonte')
    for y in (pc.y-24, pc.y+24): T.barreau((86, y, 714), (86, pc.y+(y-pc.y)*.4, 858), 7, 7, 'fer_noir')
    T.fin()

# ---- treuil : tambour, roue de 50, pignon de 14, cylindres oscillants ----
tamb = pivot('tambour', drum_c, orient, (1, 0, 0))
o = roue('Roue_treuil', 2., 50, 9., Md, 'laiton', trou=8, bras=6); attacher(o, tamb)
with pris(tamb):
    D = Lot('Tambour'); D.cyl((-50, 0, 786), (46, 0, 786), 34, 'fer_noir', 18)
    for x in (-48, 44): D.cyl((x-3, 0, 786), (x+3, 0, 786), 45, 'fonte', 20)
    D.tube([(-42+i*.32, 35.5*math.cos(i*math.pi/6), 786+35.5*math.sin(i*math.pi/6)) for i in range(0, 260, 2)], 2.2, 'acier', 3)
    D.cyl((-72, 0, 786), (74, 0, 786), 7, 'acier_poli', 10); D.cyl((68, 0, 786), (76, 0, 786), 13, 'laiton', 8)
    for k in range(3): a = k*2.09+.4; D.boulon((69.5, 20*math.cos(a), 786+20*math.sin(a)), (1, 0, 0), 2.6, 'acier')
    D.fin()
pign = pivot('pignon_treuil', pc, orient, (1, 0, 0))
o = roue('Pignon_treuil', 2., 14, 11., Mpi@Matrix.Rotation(phi, 4, 'Z'), 'acier', trou=3); attacher(o, pign)
PIN = [V3((80, pc.y+13, pc.z)), V3((88, pc.y, pc.z+13))]
with pris(pign):
    Q = Lot('Manivelle'); Q.cyl((-66, pc.y, pc.z), (90, pc.y, pc.z), 5, 'acier_poli', 8); Q.cyl((70, pc.y, pc.z), (76, pc.y, pc.z), 19, 'fonte', 14)
    Q.barreau((77, pc.y, pc.z), PIN[0]-V3((3, 0, 0)), 8, 4, 'acier', haut=(1, 0, 0)); Q.barreau((86, pc.y, pc.z), PIN[1]-V3((2, 0, 0)), 8, 4, 'acier', haut=(1, 0, 0))
    for p, x0 in zip(PIN, (72, 78)): Q.cyl((x0, p.y, p.z), (p.x+8, p.y, p.z), 3.6, 'laiton', 8)
    Q.fin()
for p, f, x in ((PIN[0], V3((84, 132, 786)), 84), (PIN[1], V3((94, pc.y, 862)), 94)):
    with pris(orient): barre('Tourillon_cyl', (x-16, f.y, f.z), (x+10, f.y, f.z), 4, 'acier_poli')
    verin(f, V3((x, p.y, p.z)), 15, 5, .42, 'peinture_noire', prises=False, pivots=(orient, pign))
vapeur((96, 138, 790), (1, .4, .2), .5, .08, 1.2, rythme=1.6, parent=orient)

# ---- contrepoids, chaudière, cheminée, soute, toit ----
with pris(orient):
    K = Lot('Contrepoids')
    for i, (x0, x1, m) in enumerate(((-156, -54, 'fonte'), (-52, 50, 'fonte'), (52, 146, 'tole_rouillee'))):
        K.boite(x0, x1, 222, 262-i*3, 664, 752+i*5, m); K.rivets([(x0+14, 262-i*3, 678), (x1-14, 262-i*3, 678), (x0+14, 262-i*3, 738), (x1-14, 262-i*3, 738)], (0, 1, 0), 4, 'acier')
        K.boite((x0+x1)/2-5, (x0+x1)/2+5, 226, 256-i*3, 750+i*5, 764+i*5, 'fer_noir')
    K.col(-156, 146, 220, 262, 664, 760); K.fin()
    BX, BY = 126., 124.
    H = Lot('Chaudiere'); H.rev([(66, 0), (70, 6), (70, 20), (62, 22), (62, 176), (66, 178), (66, 186), (58, 200), (38, 214), (16, 220)], (BX, BY, 716), UZ, 'tole', 24)
    for z in (744, 802, 866): H.rev([(63.6, -3), (65, -2), (65, 2), (63.6, 3)], (BX, BY, z), UZ, 'fer_noir', 24, bouts=False)
    for z in (750, 808, 872): H.rivets([(BX+63.6*math.cos(a), BY+63.6*math.sin(a), z) for a in np.linspace(0, 2*math.pi, 26, endpoint=False)], (0, 0, 1), 1.9, 'bronze')
    # porte de foyer vers la droite
    H.boite(BX+56, BX+68, BY-24, BY+24, 736, 786, 'fonte'); H.boite(BX+66, BX+70, BY-16, BY+16, 744, 776, ('braise', 1.4))
    for y in range(-12, 14, 8): H.boite(BX+69, BX+72, BY+y-1.6, BY+y+1.6, 742, 778, 'fer_noir')
    H.cyl((BX+72, BY-22, 760), (BX+72, BY-8, 760), 2.4, 'laiton', 6)
    # dôme à soupape et balancier
    H.rev([(18, 0), (18, 14), (12, 20), (6, 22)], (BX-22, BY-20, 926), UZ, 'laiton', 14); H.cyl((BX-22, BY-20, 946), (BX-22, BY-20, 966), 3, 'acier', 6)
    H.barreau((BX-44, BY-20, 962), (BX+14, BY-20, 962), 3, 3, 'fer_noir'); H.cyl((BX+10, BY-20, 948), (BX+10, BY-20, 962), 7, 'fonte', 10)
    H.col(BX-70, BX+72, BY-70, BY+70, 716, 920); H.fin()
    vapeur((BX-22, BY-20, 968), (-.2, 0, 1), .7, .12, 1.6, rythme=.35)
    cadran(repere((BX+53, BY-25, 838), (.9, -.43, 0)), 13, 12, 9, 6.5, divisions=15)
    # niveau d'eau
    N = Lot('Niveau'); N.cyl((BX+52, BY+22, 800), (BX+68, BY+24, 800), 3, 'laiton', 6); N.cyl((BX+52, BY+22, 856), (BX+68, BY+24, 856), 3, 'laiton', 6); N.cyl((BX+68, BY+24, 796), (BX+68, BY+24, 860), 2.4, 'verre_ambre', 6); N.fin()
    # cheminée : viroles, collets, chapeau, haubans
    CX, CY = BX+2, BY+12
    cheminee((CX, CY, 918), 450, 25, 'tole', brides=0)
    F = Lot('Frettes')
    for z, m in ((960, 'fonte'), (1070, 'laiton_mat'), (1180, 'tole_rouillee'), (1300, 'fer_noir')): F.rev([(24, -6), (28.5, -5), (28.5, 5), (24, 6)], (CX, CY, z), UZ, m, 16, bouts=False)
    F.rev([(30, 0), (33, 26), (27, 34), (31, 36)], (CX, CY, 1346), UZ, 'fonte', 16, bouts=False)
    for x, y in ((206, 210), (40, 228), (206, 40)): F.tube([(CX+(x-CX)*.12, CY+(y-CY)*.12, 1180), (x, y, 716)], .9, 'acier', 4); F.cyl((x, y, 714), (x, y, 736), 2.4, 'laiton', 6)
    F.fin()
    vapeur((CX, CY, 1372), (0, .2, 1), 1.0, .4, 1.3, genre='fumee')
    # soute à houille à l'arrière gauche, tôle penchée
    S = Lot('Soute')
    S.boite(-196, -192, 80, 214, 716, 810, 'tole_rouillee'); S.boite(-86, -82, 80, 214, 716, 800, 'tole'); S.boite(-196, -82, 210, 214, 716, 816, 'tole'); S.boite(-196, -82, 80, 84, 716, 752, 'tole')
    for x in (-194, -84): S.boite(x-4, x+4, 76, 86, 716, 816, 'fer_noir'); S.boite(x-4, x+4, 208, 218, 716, 820, 'fer_noir')
    S.rivets([(x, 214.5, z) for x in range(-180, -86, 22) for z in (728, 800)], (0, 1, 0), 2, 'bronze')
    for i in range(55):
        x, y = rg.uniform(-190, -90), rg.uniform(88, 205); morceau(S, x, y, 718+40*max(0, 1-math.hypot((x+140)/56, (y-165)/70))+rg.uniform(0, 26), rg.uniform(7, 13))
    S.boite(-190, -88, 88, 206, 716, 734, 'charbon')
    # pelle abandonnée contre la soute
    S.cyl((-72, 96, 720), (-84, 136, 812), 2.4, 'acier', 6); S.boite(-80, -58, 80, 104, 716, 720, 'fer_noir'); S.cyl((-92, 138, 810), (-76, 134, 814), 2.6, 'laiton', 6)
    S.col(-198, -80, 76, 218, 716, 800); S.fin()
    # bâche à eau de cuivre, sous la soute
    W = Lot('Bache'); W.cyl((-200, 30, 744), (-96, 30, 744), 34, 'cuivre', 16)
    for x in (-188, -148, -108): W.cyl((x-3, 30, 744), (x+3, 30, 744), 36, 'fer_noir', 16); W.boite(x-6, x+6, 4, 56, 714, 722, 'fer_noir')
    W.rev([(9, 0), (9, 8), (12, 9), (12, 13)], (-170, 30, 775), UZ, 'laiton', 8)
    W.tube(coudes([(-98, 30, 726), (-40, 30, 726), (-40, 148, 726), (40, 148, 726), (58, 126, 730)], 8), 4, 'cuivre', 8)
    W.col(-204, -92, -6, 66, 716, 780); W.fin()
    # conduite de vapeur vers les cylindres, calorifugée, robinet
    V_ = coudes([(BX-20, BY-50, 898), (BX-20, BY-62, 898), (86, 46, 898), (86, 46, 866), (94, pc.y-4, 866)], 7)
    G = Lot('Vapeur_cyl'); G.tube(V_, 6, 'laine_laitier', 8); G.tube([(94, 46, 898), (104, 118, 836), (90, 138, 800)], 4.4, 'cuivre', 8)
    for p in ((86, 46, 882), (BX-20, BY-60, 898)): G.rev([(8, -4), (9, 0), (8, 4)], p, UZ, 'laiton', 8)
    G.fin(); volant((74, 43.6, 884), (-1, -.2, 0), 11, tige=13)
    # petit toit de zinc sur le treuil, quatre potelets, une feuille refaite
    R_ = Lot('Toit')
    for x in (-72, 72):
        for y in (-26, 92): R_.barreau((x, y, 714), (x, y, 928+(y > 0)*-14), 5, 5, 'fer_noir')
    xs = np.linspace(-92, 92, 9); 
    for i in range(8):
        x0, x1 = xs[i], xs[i+1]; z0, z1 = 928+24*math.cos(x0/92*1.45), 928+24*math.cos(x1/92*1.45); m = 'tole_rouillee' if i == 5 else 'zinc'
        R_.add(m, [(x0, -48, z0), (x1, -48, z1), (x1, 112, z1-14), (x0, 112, z0-14), (x0, -48, z0-2.5), (x1, -48, z1-2.5), (x1, 112, z1-16.5), (x0, 112, z0-16.5)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (2, 6, 7, 3), (1, 5, 6, 2), (0, 3, 7, 4)])
        R_.barreau((x0, -48, z0+1), (x0, 112, z0-13), 3, 3, 'zinc')
    for y in (-30, 94): R_.barreau((-74, y, 926-14*(y > 0)), (74, y, 926-14*(y > 0)), 4, 6, 'fer_noir')
    R_.tube([(-92, 112, 915), (92, 112, 915)], 4.5, 'zinc', 6, False, True); R_.tube([(-90, 112, 915), (-92, 110, 860), (-92, 98, 718)], 3, 'zinc', 6)
    R_.fin()
    # mât de signal : bras de sémaphore et girouette
    M = Lot('Mat_signal'); MX_, MY_ = -100., 120.
    M.cyl((MX_, MY_, 714), (MX_, MY_, 1246), 5.5, 'fer_noir', 8)
    for x, y in ((-190, 196), (-70, 214), (-180, 70)): M.tube([(MX_, MY_, 1100), (x, y, 790 if y > 80 else 716)], .8, 'acier', 4)
    M.cyl((-190, 196, 716), (-190, 196, 816), 2, 'acier', 6); M.cyl((-70, 214, 716), (-70, 214, 794), 2, 'acier', 6)
    for z in range(760, 1240, 40): M.cyl((MX_-13, MY_, z), (MX_+13, MY_, z), 1.5, 'acier', 6, False)
    M.boite(MX_-96, MX_-4, MY_-3, MY_, 1186, 1210, 'peinture_rouge'); M.boite(MX_-92, MX_-70, MY_-3.6, MY_+.4, 1188, 1208, 'email_blanc'); M.cyl((MX_-6, MY_-8, 1198), (MX_-6, MY_+5, 1198), 5, 'laiton', 8)
    M.cyl((MX_, MY_, 1246), (MX_, MY_, 1262), 2, 'laiton', 6); M.barreau((MX_-30, MY_, 1256), (MX_+24, MY_, 1256), 2.4, 2.4, 'laiton'); M.boite(MX_+12, MX_+32, MY_-.8, MY_+.8, 1246, 1266, 'laiton'); M.fin()
    lampe_ampoule((MX_, MY_-8, 1176), (0, -1, -.3), 4, cage=False, puissance=40., couleur=(1., .25, .1), portee=8.)
    M2 = Lot('Potence_feu'); M2.cyl((MX_, MY_, 1180), (MX_, MY_-9, 1175), 2, 'laiton', 6); M2.fin()

# ======================= 5. FLÈCHE =======================
fleche = pivot('fleche', (0, FY, FZ), orient)
def J(s, u=0., v=0.): return FOOT+dir_(E0)*s+V3((u, 0, 0))+nor_(E0)*v
def lerp(a, b, t): return a+(b-a)*t
def wh(s):
    t = s/LJ
    if s < 250: return lerp(34, 46, s/250), lerp(20, 42, s/250)
    return lerp(46, 17, (s-250)/(LJ-250)), lerp(42, 15, (s-250)/(LJ-250))
with pris(fleche):
    Jb = Lot('Fleche'); S_ = [0, 90, 180, 250, 320, 395, 470, 545, 620, 695, 770, 840, 905, 960]
    for su in (-1, 1):
        for sv in (-1, 1):
            for a, b in zip(S_, S_[1:]):
                wa, ha = wh(a); wb, hb = wh(b); Jb.barreau(J(a, su*wa, sv*ha), J(b, su*wb, sv*hb), 7, 7, 'peinture_verte', haut=nor_(E0))
    for i, (a, b) in enumerate(zip(S_, S_[1:])):
        wa, ha = wh(a); wb, hb = wh(b)
        for s in (-1, 1):
            p, q = (-1, 1) if i % 2 else (1, -1)
            Jb.barreau(J(a, s*wa, p*ha), J(b, s*wb, q*hb), 4.6, 1.8, 'fer_noir', haut=(1, 0, 0))
            Jb.barreau(J(a, p*wa, s*ha), J(b, q*wb, s*hb), 4.6, 1.8, 'fer_noir', haut=nor_(E0))
            Jb.barreau(J(b, s*wb, -hb), J(b, s*wb, hb), 4, 2.4, 'fer_noir', haut=(1, 0, 0))
        Jb.barreau(J(b, -wb, hb), J(b, wb, hb), 4, 2.4, 'fer_noir', haut=nor_(E0)); Jb.barreau(J(b, -wb, -hb), J(b, wb, -hb), 4, 2.4, 'fer_noir', haut=nor_(E0))
    # goussets rivetés aux nœuds, tôles de caisson au pied et au bec, renfort daté
    for s_ in S_[1:-1]:
        w, h = wh(s_)
        for su in (-1, 1):
            for sv in (-1, 1): Jb.rivets([J(s_+d, su*(w+4), sv*h) for d in (-7, 7)], (su, 0, 0), 2, 'bronze')
    for a, b, m in ((0, 100, 'peinture_verte'), (318, 398, 'tole_rouillee'), (900, 960, 'peinture_verte')):
        for su in (-1, 1):
            wa, ha = wh(a); wb, hb = wh(b)
            Jb.add(m, [J(a, su*(wa+2), -ha), J(b, su*(wb+2), -hb), J(b, su*(wb+2), hb), J(a, su*(wa+2), ha), J(a, su*(wa+4), -ha), J(b, su*(wb+4), -hb), J(b, su*(wb+4), hb), J(a, su*(wa+4), ha)],
                   [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
            for d in np.linspace(a+10, b-10, 4):
                w, h = wh(d); Jb.rivets([J(d, su*(w+4.6), h-7), J(d, su*(w+4.6), -h+7)], (su, 0, 0), 2, 'acier')
    Jb.cyl(J(0, -48), J(0, 48), 11, 'fonte', 12)
    # attaches des vérins
    for su in (-1, 1):
        w, h = wh(300); Jb.barreau(J(300, su*30, -h+2), J(300, su*30, -h-22), 22, 8, 'fer_noir', haut=(1, 0, 0))
    w, h = wh(300); Jb.cyl(J(300, -46, -h-16), J(300, 46, -h-16), 6, 'acier_poli', 10); Jb.barreau(J(300, -w, -h), J(300, w, -h), 9, 9, 'fer_noir', haut=nor_(E0))
    # réa de pied, galets porte-câble et réa de bec
    Jb.cyl(J(0, -4), J(0, 4), 31, 'fonte', 18); Jb.cyl(J(0, -6), J(0, 6), 26, 'acier', 14)
    for s_ in (320, 640):
        w, h = wh(s_); Jb.cyl(J(s_, -9, h+4), J(s_, 9, h+4), 6, 'bronze', 10); Jb.barreau(J(s_, -w, h), J(s_, w, h), 5, 5, 'fer_noir', haut=nor_(E0))
    for su in (-1, 1):
        Jb.barreau(J(900, su*15, 10), J(LJ+4, su*15, 0), 30, 5, 'peinture_verte', haut=nor_(E0))
        Jb.cyl(J(LJ, su*16), J(LJ, su*24), 8, 'laiton', 8)
    Jb.cyl(J(LJ, -18), J(LJ, 18), 4, 'acier_poli', 8)
    for x in (-12, 12): Jb.cyl(J(LJ, x-3), J(LJ, x+3), 27, 'fonte', 18); Jb.cyl(J(LJ, x-4.5), J(LJ, x+4.5), 8, 'bronze', 8)
    # câbles le long du dos
    for x in (-12, 12):
        Jb.tube([J(0, x*.3, 31), J(320, x*.4, wh(320)[1]+11), J(640, x*.7, wh(640)[1]+11), J(LJ-8, x, 26), J(LJ+14, x, 23), J(LJ+26, x, 6), J(LJ+27, x, -5)], 1.9, 'acier', 5)
    Jb.fin()
    lampe_ampoule(J(LJ-40, 0, -34), (0, 0, -1), 4.5, puissance=80., portee=12.)
    Lp = Lot('Support_lanterne'); w, h = wh(LJ-40); Lp.cyl(J(LJ-40, 0, -34)+V3((0, 0, -2)), J(LJ-40, 0, -h), 2, 'laiton', 6); Lp.barreau(J(LJ-40, -w, -h), J(LJ-40, w, -h), 4, 4, 'fer_noir', haut=nor_(E0)); Lp.fin()
# vérins de volée : la vapeur de la chaudière les pousse
for s in (-1, 1):
    f = V3((s*38, -212, 712)); q = J(300, s*38, -wh(300)[1]-16)
    with pris(orient):
        t = Lot('Chape_verin'); t.boite(s*38-10, s*38+10, -226, -198, 702, 722, 'fonte'); t.cyl((s*38-12, -212, 712), (s*38+12, -212, 712), 5, 'acier_poli', 8); t.fin()
    verin(f, q, 22, 9, .46, 'fer_noir', prises=False, pivots=(orient, fleche))
with pris(orient):
    flexible([(30, -50, 716), (24, -140, 722), (48, -196, 736), (48, -204, 750)], 3.4)
vapeur((50, -214, 718), (.4, -.5, -.3), .25, .05, .6, parent=orient)

# ======================= 6. CÂBLES TÉLESCOPIQUES ET BENNE =======================
pend = pivot('pend', TIP+V3((0, -27, 0)), fleche)
YC = TIP.y-27; SEG = 200.; NS = 6; SP0 = (L0-SEG)/(NS-1)
segs = []
for k in range(NS):
    p = pivot(f'brin_{k}', (0, YC, ZT), pend); segs.append(p)
    with pris(p):
        c = Lot('Brin')
        for x in (-12, 12): c.cyl((x, YC, ZT-k*SP0-SEG), (x, YC, ZT-k*SP0), 4.4-.45*k, 'acier', 6)
        c.fin()
benne = pivot('benne', (0, YC, ZT), pend)
ZH = ZT-L0; ZC = ZH-120                      # moufle, axe des mâchoires
with pris(benne):
    B = Lot('Moufle')
    B.boite(-24, 24, YC-16, YC+16, ZH-34, ZH-6, 'peinture_rouge'); B.cyl((-30, YC, ZH-20), (30, YC, ZH-20), 6, 'acier_poli', 8)
    for x in (-12, 12): B.cyl((x-4, YC, ZH-4), (x+4, YC, ZH-4), 13, 'fonte', 14); B.cyl((x, YC, ZH-4), (x, YC, ZH+10), 3, 'acier', 6)
    B.rivets([(x, YC-16, z) for x in (-16, 16) for z in (ZH-28, ZH-12)], (0, -1, 0), 3, 'laiton')
    for s in (-1, 1):
        B.barreau((s*20, YC, ZH-30), (s*98, YC, ZC), 9, 7, 'fer_noir', haut=(0, 1, 0))
        B.cyl((s*92, YC, ZC), (s*108, YC, ZC), 11, 'bronze', 10)
    B.cyl((-104, YC, ZC), (104, YC, ZC), 6, 'acier_poli', 10); B.fin()
    lampe_h = None
# mâchoires
mach = []
for s in (-1, 1):
    p = pivot('machoire_av' if s < 0 else 'machoire_ar', (0, YC, ZC), benne); mach.append(p)
    with pris(p):
        M = Lot('Machoire')
        prof = [(100, 4), (97, -46), (76, -78), (42, -96), (2, -100)]
        out = [(s*y, z) for y, z in prof]
        for (y0, z0), (y1, z1) in zip(out, out[1:]):
            d = np.array((y1-y0, z1-z0)); n = np.array((-d[1], d[0])); n = n/np.linalg.norm(n)*3
            if n@np.array((y0, z0-0)) > 0: n = -n
            V = [(x, YC+y, ZC+z) for x in (-90, 90) for y, z in ((y0, z0), (y1, z1), (y1+n[0], z1+n[1]), (y0+n[0], z0+n[1]))]
            M.add('tole', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
            M.barreau((-92, YC+y1, ZC+z1), (92, YC+y1, ZC+z1), 7, 4, 'fer_noir')
        for x in (-92, 89):
            M.add('tole_rouillee' if (x < 0 and s < 0) else 'tole', [(x+dx, YC+y, ZC+z) for dx in (0, 3) for y, z in [(0, 6)]+out+[(0, -20)]], [tuple(range(7)), tuple(range(13, 6, -1))]+[(i, i+7, (i+1) % 7+7, (i+1) % 7) for i in range(7)])
        M.barreau((-94, YC+s*100, ZC+4), (94, YC+s*100, ZC+4), 8, 7, 'fer_noir')
        M.rivets([(x, YC+s*102, ZC-10) for x in range(-80, 81, 20)], (0, s, 0), 2.6, 'bronze')
        for x in range(-78+(s > 0)*9, 80, 26): M.barreau((x, YC+s*5, ZC-98), (x, YC-s*9, ZC-101), 9, 4, 'acier_poli')
        for x in (-60, 60): M.cyl((x-7, YC+s*92, ZC+10), (x+7, YC+s*92, ZC+10), 6, 'bronze', 8); M.barreau((x, YC+s*92, ZC-2), (x, YC+s*92, ZC+12), 10, 8, 'fer_noir', haut=(0, 1, 0))
        M.fin()
    for x in (-60, 60):
        a, b = V3((x*.3, YC+s*14, ZH-30)), V3((x, YC+s*92, ZC+10))
        for q0, q1, rr, mt, pv in ((a, a.lerp(b, .62), 4.6, 'fer_noir', (benne, a, p, b)), (b, b.lerp(a, .62), 2.6, 'acier_poli', (p, b, benne, a))):
            t = Lot('Tirant'); t.cyl(q0, q1, rr, mt, 6); t.cyl(q0-V3((7, 0, 0)), q0+V3((7, 0, 0)), 4.4, 'bronze', 8); objs = set(bpy.data.objects); t.fin(); viser(set(bpy.data.objects)-objs, *pv)
charge = pivot('charge', (0, YC, ZC-60), benne)
with pris(charge):
    Hc = Lot('Houille_benne')
    for i in range(55):
        y = rg.uniform(-82, 82); x = rg.uniform(-78, 78); top = 26-abs(y)*.25-abs(x)*.18
        morceau(Hc, x, YC+y, ZC+rg.uniform(max(-84+abs(y)*.6, top-34), top), rg.uniform(9, 15))
    Hc.add('charbon', [(x, YC+y, z) for x in (-84, 84) for y, z in ((-92, ZC-6), (92, ZC-6), (50, ZC-84), (-50, ZC-84))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
    Hc.fin()
chutes = []
for i in range(9):
    x, y = rg.uniform(-50, 50), rg.uniform(-14, 14); p = pivot(f'chute_{i}', (x, YC+y, ZC-8), benne); chutes.append(p)
    with pris(p):
        c = Lot('Morceau'); morceau(c, x, YC+y, ZC-8, 12); c.fin()

# ======================= 7. TÊTE : la cabine-visage, en encorbellement sur la gauche =======================
TX, TY = -152., -170.; AVy = TY-78
tete = pivot('tete', (TX, TY, 724), orient)
with pris(orient):
    Co = Lot('Consoles_tete')
    for x in (-204, -108): Co.barreau((x, -150, 690), (x, -238, 716), 8, 8, 'fer_noir'); Co.boite(x-6, x+6, -252, -148, 714, 724, 'fer_noir')
    Co.cyl((TX, TY, 714), (TX, TY, 728), 40, 'bronze', 20); Co.fin()
with pris(tete):
    plaque('Caisse_tete', [rectangle(168, 156, 34)], 196, Matrix.Translation((TX, TY, 824)), 'peinture_verte', 3.)
    plaque('Socle_tete', [rectangle(176, 164, 36)], 14, Matrix.Translation((TX, TY, 730)), 'fer_noir', 2.)
    plaque('Ceinture_tete', [rectangle(174, 162, 36)], 7, Matrix.Translation((TX, TY, 800)), 'laiton_mat', 1.)
    plaque('Toit_tete', [rectangle(190, 180, 46)], 9, Matrix.Translation((TX, TY, 926)), 'zinc', 2.)
    tour('Dome_tete', [(84, 0), (80, 10), (62, 22), (32, 30), (0, 32)], Matrix.Translation((TX, TY, 928)), 'cuivre', 20)
    Vt = Lot('Visage')
    for x in range(-70, 71, 20):
        for z in (740, 912): Vt.rivets([(TX+x*.9, AVy-.3, z)], (0, -1, 0), 2.6, 'bronze')
    for s in (-1, 1):
        ex = TX+s*40; F = repere((ex, AVy, 868), (0, -1, 0))
        tour('Oeil_bague', [(33, -3), (35, 4), (31, 10), (26, 11), (24, 4)], F, 'laiton', 24)
        Vt.rivets([(ex+30*math.cos(a), AVy-10, 868+30*math.sin(a)) for a in np.linspace(.4, 6.7, 7)[:-1]], (0, -1, 0), 2, 'acier')
        tour('Oeil_verre', [(25, 1), (20, 6), (11, 9), (0, 10)], F, 'verre_ambre', 20)
        tour('Oeil_fond', [(25, -2), (24, 1.5), (0, 1.6)], F, ('lueur') if False else 'lampe', 20)
        tour('Iris', [(8, 8), (8.6, 11), (5, 11.5)], F, 'fer_noir', 14)
        for u in (-14, 0, 14): Vt.barreau((ex+u, AVy-12, 868-math.sqrt(max(26**2-u*u, 0))), (ex+u, AVy-12, 868+math.sqrt(max(26**2-u*u, 0))), 1.8, 1.8, 'fer_noir', haut=(0, 1, 0))
    # nez : manomètre ; bouche : diaphragme à lames ; joue rapiécée
    Vt.cyl((TX, AVy+2, 826), (TX, AVy-10, 826), 14, 'laiton', 14)
    Vt.cyl((TX, AVy+2, 768), (TX, AVy-7, 768), 34, 'bronze', 22)
    Vt.cyl((TX-58, AVy-.5, 784), (TX-58, AVy+2, 784), 2, 'fer_noir', 6)
    Vt.boite(TX+48, TX+80, AVy-2.4, AVy+2, 752, 796, 'tole_rouillee'); Vt.rivets([(TX+x, AVy-2.4, z) for x in (53, 75) for z in (757, 791)], (0, -1, 0), 2.6, 'acier')
    # fenêtre du flanc gauche, porte de visite du flanc droit, poignée polie
    Vt.boite(TX-86, TX-82, TY-40, TY+36, 838, 896, 'fonte'); Vt.boite(TX-87.5, TX-84, TY-34, TY+30, 844, 890, ('lueur', .5))
    for y in (-13, 9): Vt.boite(TX-89, TX-87, TY+y-1.5, TY+y+1.5, 840, 894, 'fer_noir')
    Vt.boite(TX-86, TX-83, TY-44, TY+40, 890, 896, 'laiton_mat')
    Vt.boite(TX-86, TX-82, TY-36, TY+38, 746, 796, 'fonte')
    for i in range(4): Vt.boite(TX-87, TX-85, TY-30+i*14, TY-24+i*14, 752, 790, 'trou')
    Vt.boite(TX-85, TX-80, TY+48, TY+62, 758, 788, 'laiton')
    # sifflet et corne
    Vt.cyl((TX+30, TY+20, 950), (TX+30, TY+20, 986), 4, 'laiton', 8); Vt.rev([(5, 0), (8, 4), (8, 22), (3, 26), (0, 30)], (TX+30, TY+20, 984), UZ, 'laiton', 12)
    Vt.tube([(TX-40, TY-10, 950), (TX-40, TY-10, 966), (TX-44, TY-40, 972), (TX-50, TY-70, 968)], 6, 'laiton', 8, False, True)
    Vt.rev([(6, 0), (9, 10), (19, 22), (20, 24)], (TX-50, TY-70, 968), (-.2, -1, -.1), 'laiton', 14, bouts=False)
    Vt.fin()
    cadran(repere((TX, AVy-9, 826), (0, -1, 0)), 12, 12, 9, 7, divisions=16, animer=(.2, .5))
    plaque_id((TX-6, AVy-.6, 736), (0, -1, 0), [('GQ 2', 7)], 44, 14)
    lampe((TX, AVy-22, 862), 45., (1., .62, .22), 8., parent=tete)
paup = []
for s in (-1, 1):
    ex = TX+s*40; p = pivot('paupiere_g' if s < 0 else 'paupiere_d', (ex, AVy-10, 904), tete); paup.append(p)
    with pris(p):
        L = Lot('Paupiere'); arc = [(ex+37*math.cos(a), 904-36*math.sin(a)*.55) for a in np.linspace(0, math.pi, 9)]
        L.add('tole', [(x, AVy-14.5-d, z) for d in (0, 2.5) for x, z in arc], [tuple(range(9)), tuple(range(17, 8, -1))]+[(i, i+9, (i+1) % 9+9, (i+1) % 9) for i in range(9)])
        L.cyl((ex-39, AVy-13, 904), (ex+39, AVy-13, 904), 3.4, 'laiton', 8); L.fin()
    with pris(tete):
        L = Lot('Gond_paupiere')
        for x in (ex-38, ex+38): L.boite(x-3, x+3, AVy-14, AVy+1, 899, 909, 'fer_noir')
        L.fin()
bouche = pivot('bouche', (TX, AVy-9, 768), tete)
with pris(bouche):
    L = Lot('Diaphragme')
    L.boite(TX-24, TX+24, AVy-10, AVy-6, 748, 788, 'fer_noir')
    for z in (753, 762, 771, 780): L.boite(TX-21, TX+21, AVy-12.6, AVy-9, z, z+4.6, 'laiton')
    for x in (-25, 25): L.boite(TX+x-2, TX+x+2, AVy-13, AVy-8, 746, 790, 'bronze'); L.rivets([(TX+x, AVy-13, 752), (TX+x, AVy-13, 784)], (0, -1, 0), 2.4, 'acier')
    L.fin()
vapeur((TX+30, TY+20, 1016), (0, 0, 1), .5, .08, 1.4, rythme=.2, parent=tete)

# ======================= 8. SOUS LE PORTIQUE : ce qu'on touche à 50 cm =======================
U = Lot('Pieds')
# coffre à outils, burette, chaîne de rechange au pied avant gauche
U.boite(-274, -244, -262, -200, 96, 108, 'fer_noir')
U.boite(-280, -234, -266, -196, 108, 164, 'peinture_verte'); U.boite(-282, -232, -268, -194, 164, 172, 'tole'); U.rivets([(x, -266.5, z) for x in (-272, -243) for z in (116, 156)], (0, -1, 0), 2.6, 'bronze'); U.boite(-262, -252, -270, -266, 134, 152, 'laiton')
U.rev([(9, 0), (10, 3), (8, 18), (3, 22), (2, 26)], (-244, -210, 172), UZ, 'laiton', 10); U.tube([(-244, -210, 196), (-238, -218, 206), (-230, -226, 204)], 1.2, 'laiton', 5)
# tuyau d'eau lové sur le pied avant droit, raccord de laiton
x, y = PX, -230-22
U.cyl((x, -230, 250), (x, y-18, 250), 6, 'fer_noir', 8)
for i in range(3): U.tube([(x+(34-i*3)*math.cos(t), y-6-i*5, 250+(34-i*3)*math.sin(t)) for t in np.linspace(0, 2*math.pi, 17)], 4.4, 'toile', 6, False)
U.tube([(x, y-8, 217), (x-6, y-10, 140), (x-2, y-6, 70), (x+10, y-12, 22)], 4.4, 'toile', 6); U.cyl((x+10, y-12, 14), (x+10, y-12, 34), 7, 'laiton', 8)
for z in (284, 216): U.boite(x-3, x+3, y-22, y, z-2, z+2, 'laiton_mat')
# tableau des leviers d'arrêt au pied arrière gauche : frein de translation
U.boite(-274, -250, 150, 190, 104, 150, 'fonte')
for k, (yy, a) in enumerate(((160, -18), (180, 22))):
    q = V3((-240, yy+55*math.sin(math.radians(a)), 135+55*math.cos(math.radians(a)))); U.barreau((-240, yy, 135), q, 4, 4, 'acier'); U.cyl((-250, yy, 135), (-234, yy, 135), 5, 'bronze', 8); U.cyl(q, q+V3((0, 0, 14)), 3.6, 'laiton', 8)
U.col(-284, -230, -270, -194, 0, 172); U.fin()
# enrouleur du flexible de charge sur le flanc droit : tambour sur deux flasques, engrené à sa manivelle, raccordé à la bouche du quai
En = Lot('Enrouleur'); S = 1; ex, ey, ez = S*(PX+30), -30., 385.
En.cyl((S*(PX+14), ey, ez), (ex+S*30, ey, ez), 6, 'acier_poli', 10)
for x in (ex-S*15, ex+S*22): En.cyl((x-3, ey, ez), (x+3, ey, ez), 62, 'fonte', 20); En.rivets([(x+(3 if S*(x-ex) > 0 else -3), ey+52*math.cos(a), ez+52*math.sin(a)) for a in np.linspace(0, 6.28, 9)[:-1]], (S if S*(x-ex) > 0 else -S, 0, 0), 2.6, 'bronze')
En.cyl((ex-S*15, ey, ez), (ex+S*22, ey, ez), 30, 'fer_noir', 14)
En.tube([(ex+S*(15-i*.75), ey+37*math.cos(i*math.pi/5), ez+37*math.sin(i*math.pi/5)) for i in range(0, 40)], 7, 'toile', 5)
En.tube([(ex-S*10, ey+37, ez), (ex-S*8, ey+56, ez-120), (ex-S*4, ey+40, 90), (ex+S*2, ey+20, 26), (ex+S*20, ey-6, 8)], 6.4, 'toile', 6); En.cyl((ex+S*20, ey-6, 8), (ex+S*34, ey-14, 12), 9, 'laiton', 8)
En.boite(ex+S*24, ex+S*62, ey-32, ey+2, 0, 18, 'fonte'); En.cyl((ex+S*44, ey-15, 16), (ex+S*44, ey-15, 34), 8, 'fonte', 10); En.rev([(9, 0), (13, 3), (13, 7), (8, 9)], (ex+S*44, ey-15, 32), UZ, 'peinture_rouge', 10); En.rivets([(ex+S*u, ey+v, 18) for u in (30, 56) for v in (-26, -4)], UZ, 3, 'acier')
for y in (-230, 170):
    En.barreau((S*(PX+6), y, 385), (S*(PX+6), ey+(40 if y > 0 else -40), 385), 8, 8, 'fer_noir')
    En.barreau((S*(PX+6), y, 230), (S*(PX+6), ey+(12 if y > 0 else -12), 385), 6, 6, 'fer_noir')
En.boite(min(S*(PX+20), S*(PX-8)), max(S*(PX+20), S*(PX-8)), ey-14, ey+14, 372, 398, 'fonte'); En.fin()
Me = base3((ex+S*33, ey, ez), (0, -1, 0), (1, 0, 0))
roue('Roue_enrouleur', 2., 26, 6., Me, 'bronze', trou=6, bras=5)
M3, ph3 = engrener(Me, 2., 26, 14, math.radians(-60))
roue('Pignon_enrouleur', 2., 14, 8., M3@Matrix.Rotation(ph3, 4, 'Z'), 'acier', trou=3)
c3 = M3.translation; Mn = Lot('Manivelle_enrouleur'); Mn.cyl((S*(PX+14), c3.y, c3.z), (ex+S*42, c3.y, c3.z), 3.6, 'acier_poli', 8); Mn.barreau((ex+S*41, c3.y, c3.z), (ex+S*41, c3.y+24, c3.z-12), 6, 4, 'acier', haut=(1, 0, 0)); Mn.cyl((ex+S*40, c3.y+24, c3.z-12), (ex+S*58, c3.y+24, c3.z-12), 3.8, 'laiton', 8); Mn.barreau((S*(PX+6), ey, 385), (S*(PX+6), c3.y, c3.z), 9, 9, 'fer_noir'); Mn.fin()
# compteur de bennes plombé, sur le pied avant droit : chaque versée se facture
Cp = Lot('Compteur_bennes'); Cp.boite(PX-22, PX+22, -256, -244, 138, 196, 'fonte'); Cp.boite(PX-18, PX+18, -259, -255, 160, 188, 'email_blanc'); Cp.boite(PX-19, PX+19, -261, -258, 172, 175, 'laiton')
for i in range(5): Cp.boite(PX-15+i*7, PX-10+i*7, -260, -258.6, 164, 184, 'fer_noir' if i < 4 else 'peinture_rouge')
Cp.cyl((PX, -256, 146), (PX, -261, 146), 5, 'laiton', 8); Cp.tube([(PX+20, -250, 150), (PX+28, -252, 130), (PX+22, -250, 110), (PX+12, -247, 100)], 1.2, 'acier', 4); Cp.fin()
# plaques, matricule, consigne
plaque_id((-PX, -249.3, 205), (0, -1, 0), [('FONDERIE : À ELLE', 5), ('N° 31 867', 5)], 56, 26)
plaque_id((PX, -249.3, 355), (0, -1, 0), [('3 T', 14), ('AU-DELÀ, TU PAIES', 4)], 56, 34)
plaque_id((-PX, 187.3, 190), (0, 1, 0), [('SOUS LA BENNE,', 5), ('NE RESTE PAS', 5)], 48, 26)
for x, y, d in ((-PX, -249.3, -1), (PX, -249.3, -1), (-PX, 187.3, 1)):
    t = Lot('Fond_plaque'); t.boite(x-20, x+20, min(y, y-d*4), max(y, y-d*4), 180 if y > 0 or x < 0 else 340, 215 if y > 0 or x < 0 else 370, 'fer_noir'); t.fin()
ancre('interaction', (-PX+45, -285, 150), (0, 1, 0), action='parler'); ancre('interaction', (PX, -300, 120), (0, 1, 0), action='remplir_eau')
ancre('poste', (-210, 165, 0), (-1, 0, 0), metier='chef_de_manoeuvre'); ancre('regard', (TX, AVy-20, 868), (0, -1, 0), parent=tete)
ancre('prise_vapeur', (PX+10, -264, 24), (0, -1, 0))
ancre('chemin', (0, 190, 0), id='quai_n', liens='quai_s'); ancre('chemin', (0, -60, 0), id='quai_s', liens='quai_n')
# lanternes sous tablier
lanterne((150, -40, 622), chaine=56, puissance=90., portee=10.)
lanterne((-150, 120, 622), chaine=40, puissance=60., portee=8.)
# traînées de suie et de graisse au pied des rails, charbon tombé des godets
Z = Lot('Debris')
for i in range(20):
    a = rg.uniform(0, 6.3); q = abs(rg.normal(0, 1)); morceau(Z, -300+math.cos(a)*q*40, 182+math.sin(a)*q*9, RTOP+rg.uniform(-2, 3), rg.uniform(3, 6))
Z.boite(-345, -255, 160, 200, 0, RTOP-1, 'cendre')
Z.fin()

# ======================= 8 bis. TRÉMIE-PESEUSE sur le flanc gauche : la benne y verse, le bac suspendu pèse, la romaine compte =======================
HX, HY = -500., AY
def dalle(L, q, ep, mat):
    q = [V3(v) for v in q]; n = (q[1]-q[0]).cross(q[3]-q[0]).normalized()*ep
    L.add(mat, q+[v+n for v in q], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
def carre(h, z): return [(HX-h, HY-h, z), (HX+h, HY-h, z), (HX+h, HY+h, z), (HX-h, HY+h, z)]
Tr = Lot('Tremie')
haut_, mil, bas_ = carre(125, 470), carre(125, 405), carre(38, 280)
for i in range(4):
    j = (i+1) % 4
    dalle(Tr, [mil[i], mil[j], haut_[j], haut_[i]], 4, 'peinture_rouge')
    dalle(Tr, [bas_[i], bas_[j], mil[j], mil[i]], 4, 'tole_rouillee' if i == 3 else 'peinture_rouge')
    for a, b, w in ((haut_[i], haut_[j], 16), (mil[i], mil[j], 12), (bas_[i], bas_[j], 10), (mil[i], haut_[i], 11), (bas_[i], mil[i], 9)): Tr.barreau(a, b, w, w, 'fer_noir')
    for a, b in ((haut_[i], haut_[j]), (mil[i], mil[j])):
        for k in range(1, 9):
            q = V3(a).lerp(V3(b), k/9); n = V3((q.x-HX, q.y-HY, 0)); n = V3((math.copysign(1, n.x), 0, 0)) if abs(n.x) > abs(n.y) else V3((0, math.copysign(1, n.y), 0))
            Tr.rivets([q+n*8], tuple(n), 3, 'laiton')
    m = V3(mil[i]).lerp(V3(mil[j]), .5); b_ = V3(bas_[i]).lerp(V3(bas_[j]), .5); Tr.barreau(m, b_, 7, 7, 'fer_noir')
# goulotte de sortie et registre
for x0, x1, y0, y1 in ((-40, 40, -40, -34), (-40, 40, 34, 40), (-40, -34, -34, 34), (34, 40, -34, 34)): Tr.boite(HX+x0, HX+x1, HY+y0, HY+y1, 252, 282, 'fonte')
Tr.boite(HX-70, HX+46, HY-44, HY+44, 248, 254, 'acier')
# potence : poutre le long des pieds, deux bras, contrefiches, tirants au tablier
Tr.boite(-318, -300, -232, 172, 396, 420, 'fer_noir')
for y in (-188, 128):
    Tr.boite(-640, -300, y-9, y+9, 396, 420, 'peinture_verte'); Tr.rivets([(x, y-9, 408) for x in range(-625, -310, 35)], (0, -1, 0), 2.6, 'bronze')
    Tr.barreau((-306, y, 222), (-560, y, 398), 12, 10, 'fer_noir', haut=(0, 1, 0))
    Tr.barreau((-336, y, 652), (-630, y, 420), 5, 5, 'acier'); Tr.cyl((-630, y-12, 420), (-630, y+12, 420), 7, 'laiton', 8)
    Tr.boite(-336, -300, y-6, y+6, 640, 656, 'fonte'); Tr.boite(-320, -290, y-12, y+12, 214, 236, 'fonte')
for x in (-636, -369): Tr.barreau((x, -188, 408), (x, 128, 408), 14, 14, 'fer_noir')
for i in range(70):
    x, y = rg.uniform(-95, 95), rg.uniform(-95, 95); morceau(Tr, HX+x, HY+y, 398+30*max(0, 1-math.hypot(x, y)/100)+rg.uniform(0, 14), rg.uniform(10, 17))
Tr.boite(HX-122, HX+122, HY-122, HY+122, 396, 410, 'charbon')
Tr.col(HX-135, HX+135, HY-135, HY+135, 250, 475); Tr.fin()
# tambour doseur : volant qui tourne, train droit, cylindre à vapeur
def roulant(o, tours): return rotor(o, tours)
Vm = base3((HX-92, HY, 250), (0, -1, 0), (-1, 0, 0))
avant = set(bpy.data.objects)
jante = tour('Volant_dose', [(46, -7), (56, -6), (58, 0), (56, 6), (46, 7), (46, -7)], Vm, 'peinture_rouge', 28)
pv = rotor(jante, .35)
Vr = Lot('Rayons_volant')
for k in range(6):
    a = k*math.pi/3; Vr.barreau(Vm@V3((0, 0, 0)), Vm@V3((49*math.cos(a), 49*math.sin(a), 0)), 6, 6, 'fonte', haut=(1, 0, 0))
Vr.cyl(Vm@V3((0, 0, -10)), Vm@V3((0, 0, 12)), 12, 'laiton', 10); Vr.cyl(Vm@V3((28, 0, 6)), Vm@V3((28, 0, 24)), 5, 'laiton', 8)
av2 = set(bpy.data.objects); Vr.fin(); attacher(set(bpy.data.objects)-av2, pv)
Mg1 = Vm@Matrix.Translation((0, 0, -30))
roue('Roue_dose', 2., 30, 8., Mg1, 'laiton', .35, trou=7, bras=5)
Mg2, ph2 = engrener(Mg1, 2., 30, 14, math.radians(150))
roue('Pignon_dose', 2., 14, 10., Mg2@Matrix.Rotation(ph2, 4, 'Z'), 'acier', -.35*30/14, trou=3)
A_ = Lot('Arbres_dose'); A_.cyl((HX-108, HY, 250), (HX-36, HY, 250), 7, 'acier_poli', 10); g2 = Mg2.translation; A_.cyl((g2.x-12, g2.y, g2.z), (HX-36, g2.y, g2.z), 4.5, 'acier_poli', 8)
for y, z in ((HY, 250), (g2.y, g2.z)): A_.boite(HX-46, HX-34, y-11, y+11, z-11, z+11, 'fonte'); A_.barreau((HX-40, y, z), (HX-40, y, 300), 8, 8, 'fer_noir', haut=(1, 0, 0))
A_.boite(HX-46, HX-34, g2.y-8, HY+8, 292, 304, 'fer_noir')
A_.fin()
Cy = Lot('Cylindre_dose'); Cy.cyl((HX+38, HY+62, 262), (HX-40, HY+62, 262), 18, 'fonte', 16)
for x in (HX+40, HX-42): Cy.cyl((x-4, HY+62, 262), (x+4, HY+62, 262), 22, 'laiton', 16)
Cy.cyl((HX-42, HY+62, 262), (HX-68, HY+62, 262), 5, 'acier_poli', 8); Cy.barreau((HX-66, HY+62, 262), (HX-66, HY+40, 252), 7, 5, 'acier', haut=(1, 0, 0))
for x in (HX-20, HX+22): Cy.barreau((x, HY+62, 262), (x, HY+40, 300), 9, 7, 'fer_noir', haut=(1, 0, 0))
Cy.fin(); vapeur((HX+46, HY+62, 278), (.3, .3, 1), .4, .08, .9, rythme=.5)
# vapeur : joint tournant sous la couronne, descente calorifugée le long du pied, purge à hauteur d'oeil
Jt = Lot('Vapeur_tremie')
Jt.cyl((0, AY, 660), (0, AY, 600), 14, 'laiton', 14); Jt.cyl((0, AY, 632), (0, AY, 622), 19, 'bronze', 16)
Jt.tube(coudes([(0, AY, 604), (0, AY, 586), (-276, AY, 586), (-276, 148, 586), (-276, 148, 300), (-348, 90, 280), (-440, HY+62, 262), (HX+40, HY+62, 262)], 12), 7, 'laine_laitier', 8)
for z in (540, 440, 360): Jt.rev([(9, -4), (11, 0), (9, 4)], (-276, 148, z), UZ, 'laiton', 10); Jt.boite(-296, -280, 142, 154, z-3, z+3, 'fer_noir')
Jt.cyl((-276, 148, 330), (-276, 172, 180), 3, 'cuivre', 8); Jt.cyl((-276, 172, 180), (-276, 190, 172), 5, 'laiton', 8)
Jt.fin(); volant((-276, 130, 340), (0, -1, 0), 12, tige=16); vapeur((-276, 194, 170), (0, 1, -.2), .3, .06, .8, rythme=.6, genre='vapeur')
# goulotte inclinée vers le bac de pesée
Gl = Lot('Goulotte')
g0, g1 = V3((HX, HY-20, 252)), V3((HX, -150, 150))
for dx in (-30, 30): Gl.barreau(g0+V3((dx, 0, 0)), g1+V3((dx, 0, 0)), 5, 22, 'tole', haut=(0, -.7, .7))
dalle(Gl, [g0+V3((-30, 0, -11)), g0+V3((30, 0, -11)), g1+V3((30, 0, -11)), g1+V3((-30, 0, -11))], 3, 'tole_rouillee')
for t in (.25, .75): q = g0.lerp(g1, t); Gl.barreau(q+V3((-34, 0, 14)), q+V3((34, 0, 14)), 5, 3, 'fer_noir')
for i in range(10): q = g0.lerp(g1, rg.uniform(.15, 1.0)); morceau(Gl, q.x+rg.uniform(-18, 18), q.y, q.z-4, rg.uniform(6, 10))
Gl.fin()
# bac suspendu à quatre tringles sous les bras, romaine et cadran à hauteur d'oeil
Bc = Lot('Bac_peseur')
bx0, bx1, by0, by1 = HX-70, HX+70, -205, -105
Bc.boite(bx0, bx1, by0, by1, 62, 68, 'fer_noir')
for x0, x1, y0, y1 in ((bx0, bx1, by0, by0+5), (bx0, bx1, by1-5, by1), (bx0, bx0+5, by0, by1), (bx1-5, bx1, by0, by1)): Bc.boite(x0, x1, y0, y1, 66, 128, 'peinture_verte')
Bc.boite(bx0-3, bx1+3, by0-3, by0+2, 122, 130, 'laiton_mat'); Bc.rivets([(x, by0, z) for x in range(int(bx0)+10, int(bx1), 20) for z in (74, 114)], (0, -1, 0), 2.8, 'laiton')
for x in (bx0+6, bx1-6):
    for y in (-190, -122):
        Bc.cyl((x, y, 118), (x, -188, 398), 2.2, 'acier', 6); Bc.cyl((x-6, y, 118), (x+6, y, 118), 5, 'bronze', 8)
for i in range(45):
    x, y = rg.uniform(-55, 55), rg.uniform(-38, 38); morceau(Bc, HX+x, -155+y, 92+26*max(0, 1-math.hypot(x/60, y/45))+rg.uniform(0, 10), rg.uniform(9, 14))
Bc.boite(bx0+6, bx1-6, by0+6, by1-6, 68, 92, 'charbon')
Bc.col(bx0, bx1, by0, by1, 56, 132); Bc.fin()
Ro = Lot('Romaine')
Ro.barreau((HX-105, -222, 168), (HX+80, -222, 168), 6, 9, 'laiton', haut=(0, 0, 1))
for i in range(15): Ro.boite(HX-60+i*9, HX-58+i*9, -227, -225, 164, 172, 'fer_noir')
Ro.cyl((HX-42, -222, 150), (HX-42, -222, 186), 9, 'fonte', 10); Ro.cyl((HX-105, -222, 168), (HX-105, -222, 138), 2, 'acier', 6); Ro.cyl((HX-105, -222, 140), (HX-105, -222, 122), 14, 'fonte', 12)
for x in (bx0+6, bx1-6): Ro.barreau((x, -222, 168), (x, -190, 150), 6, 5, 'fer_noir', haut=(0, 0, 1)); Ro.cyl((x, -190, 118), (x, -190, 150), 2.4, 'acier', 6)
Ro.fin()
cadran(repere((HX+80, -225, 190), (0, -1, 0)), 18, 12, 9, 7.5, divisions=20, animer=(.12, .4))
Pn = Lot('Enseigne_pesee'); Pn.boite(HX-86, HX+86, -200, -195, 330, 374, 'email_blanc'); Pn.boite(HX-92, HX+92, -197, -193, 324, 380, 'fer_noir')
for x in (HX-70, HX+70): Pn.cyl((x, -194, 378), (x, -188, 398), 2.4, 'acier', 6)
Pn.fin()
texte('PESÉ ICI. LE MANQUE', repere((HX, -199.9, 362), (0, -1, 0)), 15, 'encre'); texte('EST À TOI.', repere((HX, -199.9, 342), (0, -1, 0)), 15, 'encre_rouge')
lanterne((-330, -188, 398), chaine=30, puissance=60., portee=7.)
ancre('interaction', (HX, -270, 120), (0, 1, 0), action='peser')

# ======================= 8 ter. PIEDS : colonnes de fonte cannelées et capots peints sur les bogies =======================
Cl = Lot('Colonnes_pied')
for sx in (-1, 1):
    for yr in RAILS:
        x = sx*PX
        Cl.rev([(34, 0), (36, 6), (30, 12), (26, 18), (24, 86), (28, 92), (31, 98), (24, 104), (19, 108)], (x, yr, 106), UZ, 'peinture_verte', 16)
        for k in range(8):
            a = k*math.pi/4+math.pi/8; Cl.cyl((x+25.5*math.cos(a), yr+25.5*math.sin(a), 126), (x+25*math.cos(a), yr+25*math.sin(a), 188), 3.4, 'fer_noir', 6)
        for z in (124, 196): Cl.rev([(29, -3), (31, 0), (29, 3)], (x, yr, z), UZ, 'laiton', 16, bouts=False)
        s = -1 if yr < 0 else 1
        Cl.boite(x-52, x+52, yr+s*22, yr+s*27, RTOP+44, RTOP+74, 'peinture_rouge'); Cl.rivets([(x+u, yr+s*27.5, RTOP+z) for u in (-44, -15, 15, 44) for z in (50, 68)], (0, s, 0), 2.6, 'laiton')
        for d in (-1, 1): Cl.cyl((x+d*106, yr, RTOP+56), (x+d*113, yr, RTOP+56), 14, 'peinture_rouge', 14)
        Cl.col(x-32, x+32, yr-32, yr+32, 100, 210)
Cl.fin()

# ======================= 9. MOUVEMENT =======================
def liss(a, b, t): u = min(1, max(0, (t-a)/(b-a))); return u*u*(3-2*u)
def cle(t, K):
    for (ta, va), (tb, vb) in zip(K, K[1:]):
        if t <= tb: return va+(vb-va)*liss(ta, tb, t)
    return K[-1][1]
def poser(th, e, h, j, c, chute=-1., bal=(0., 0.), tet=0., pau=0., bo=0.):
    de = e-E0; tourner(orient, z=th); tourner(pin_o, z=th*112/16); tourner(fleche, x=-de); tourner(pend, x=de+bal[0], y=bal[1])
    zt = FZ+LJ*math.sin(math.radians(e)); L = zt-(h+BB); sp = (L-SEG)/(NS-1)
    for k, p in enumerate(segs): placer(p, dz=-k*(sp-SP0))
    placer(benne, dz=-(L-L0))
    tourner(mach[0], x=-j); tourner(mach[1], x=j)
    # treuil : le câble déroulé fait tourner le tambour, et le pignon à l'inverse
    a = math.degrees((L-L0)/36.); tourner(tamb, z=a); tourner(pign, z=-a*50/14)
    charge.matrix_local = Matrix([list(r) for r in charge['repos']])@Matrix.Scale(max(.02, c), 4)
    for i, p in enumerate(chutes):
        u = (chute-.04*i)/.55
        if 0 < u < 1:
            p.matrix_local = Matrix.Translation((math.sin(i*2.1)*30*u, math.cos(i*1.7)*26*u, -(h-360)*u*u))@Matrix([list(r) for r in p['repos']])
        else: p.matrix_local = Matrix([list(r) for r in p['repos']])@Matrix.Scale(.02 if c < .9 else 1., 4)
    tourner(tete, z=tet)
    for p in paup: tourner(p, x=pau)
    placer(bouche, dy=-bo)

def travail(t):
    th = cle(t, [(0, 0), (.08, 0), (.26, -90), (.46, -90), (.68, 0), (1, 0)])
    e = cle(t, [(0, E0), (.02, E0), (.22, 67), (.46, 67), (.66, 23), (.86, 23), (1, E0)])
    h = cle(t, [(0, H0), (.08, 900), (.26, 900), (.31, 500), (.40, 500), (.45, 900), (.66, 900), (.70, 330), (.78, -105), (.85, -105), (1, H0)])
    j = cle(t, [(0, 0), (.31, 0), (.36, 46), (.40, 46), (.46, 0), (.60, 0), (.68, 46), (.78, 46), (.85, 0), (1, 0)])
    c = cle(t, [(0, 1), (.33, 1), (.40, 0), (.79, 0), (.85, 1), (1, 1)])
    ch = (t-.33)/.09 if .33 < t < .42 else -1
    bal = (4*math.sin(t*2*math.pi*7)*(liss(.04, .1, t)*(1-liss(.24, .32, t))+liss(.46, .52, t)*(1-liss(.66, .74, t))), 0)
    tet = cle(t, [(0, 0), (.06, -26), (.22, -8), (.3, 14), (.42, 14), (.5, 28), (.68, 0), (1, 0)])
    poser(th, e, h, j, c, ch, bal, tet, cle(t, [(0, 0), (.28, 0), (.32, 18), (.44, 18), (.5, 0), (1, 0)]))
def repos(t):
    w = 2*math.pi*t
    poser(0, E0+.5*math.sin(w), H0+7*math.sin(w), 0, 1, bal=(1.6*math.sin(w), 1.1*math.sin(2*w)), tet=17*math.sin(w), pau=cle(t, [(0, 0), (.58, 0), (.62, 44), (.66, 0), (1, 0)]), bo=1.5*max(0, math.sin(2*w)))
def parle(t):
    w = 2*math.pi*t
    poser(0, E0, H0, 0, 1, bal=(.8*math.sin(w), 0), tet=10+5*math.sin(w), pau=12+8*math.sin(2*w), bo=7*abs(math.sin(5*math.pi*t))*(.4+.6*abs(math.sin(2*math.pi*t))))
cycle('repos', 6., repos); cycle('travail', 16., travail); cycle('parle', 3., parle)
exporter(dict(titre='Grue de quai', resume='Grue à vapeur consciente sur portique roulant : cabine-visage, treuil à engrenages, benne preneuse de houille', fiche='docs/ville/transports/canaux-et-aeroport.md'), taille=(0, 0, 1400), tolerer=('Graduation', 'Ampoule', 'Filament'))
