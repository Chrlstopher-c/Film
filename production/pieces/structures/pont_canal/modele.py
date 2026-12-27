"""Pont levant de la Gueuse sur la Grise : la chaussée lourde franchit le canal, une bascule à flèches la lève pour les péniches (VIL-TRANS-CANAL).
Repère : origine à la rive des terres (jeu z = 52,8), Y = -700 nez de quai, Y = -1800 pile du large ; z = 0 le pavé, l'eau à -160, le pied à -260. X = travers de la chaussée (16 m).
Raccord : nez de fonte, mur, assises, conduites sous le nez, rails de grue et caniveau reprennent la section du quai (quai_mur) en x = -800 et x = 800.
La mécanique : vapeur de la conduite du quai -> cylindre de l'abri de machine -> volant -> arbre vertical -> pignon de chaîne -> roue de 60 -> arbre des pignons
-> deux grands secteurs de module 20 boulonnés aux flèches ; la flèche tire le tablier par deux bielles pendantes, la caisse de gueuses fait l'équilibre.
Échappement par la colonne de l'abri ; les eaux de pluie fuient par le caniveau et les dalots du tablier. Le pontier commande des leviers dans sa guérite de rive est."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import anime; from export import exporter
import meca
demarrer('pont_canal', 'structure')
rg = np.random.default_rng(31)
NEZ, EAU, BQ, FOND = -700., -160., -200., -260.
AY, AZ, LZ = -760., 660., -30.          # axe des flèches (y, z) et cote de l'articulation du tablier
AV, AR = 700., 420.                      # bras de flèche avant et arrière
MX = 720.                                # plan des flèches
TIP = AY-AV                              # y des attaches des bielles

def extr(L, mat, sec, x0, x1, bouts=True):
    n = len(sec); V = [(x0, y, z) for y, z in sec]+[(x1, y, z) for y, z in sec]; per = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(sec, float), axis=0).T))]*.01
    u = [(x0*.01, p) for p in per]+[(x1*.01, p) for p in per]; L.add(mat, V, [(j, n+j, n+j+1, j+1) for j in range(n-1)], u)
    if bouts: L.add(mat, V, [tuple(range(n)), tuple(range(2*n-1, n-1, -1))])

# ===================== 1. CULÉE DES TERRES : même section que le quai, chaussée lourde sur le tablier fixe
T = Lot('Culee')
T.boite(-800, 800, -678, 0, -30, -1.5, 'pierre', '-z', col=True)
# pavés de rive (bords) et chaussée de fonte au centre
for x0, x1 in ((-800, -600), (600, 800)):
    ys = np.linspace(-678, 0, 9)
    for i in range(8):
        for j in range(4):
            xa = x0+(x1-x0)*j/4; xb = xa+(x1-x0)/4; zz = -.3+rg.uniform(-.5, .9)
            T.boite(xa+1.4, xb-1.4, ys[i]+1.4, ys[i+1]-1.4, -3, zz, 'pave', '-z')
ylim = [-676, -556, -532, -444, -358, -270, -176, -124, -90, -12]
for i in range(len(ylim)-1):
    a, b = ylim[i], ylim[i+1]
    if b-a < 30: continue
    x = -598.
    while x < 596:
        w = min(rg.choice((128., 150., 172.)), 598-x)
        if w < 40: break
        mat = 'tole_rouillee' if rg.random() < .09 else 'plaque_sol'; z = .2+rg.uniform(0, .5)
        T.boite(x+1.5, x+w-1.5, a+1.5, b-1.5, -3, z, mat, '-z')
        for u in (x+10, x+w-10):
            T.rivets([(u, a+9 if u < x+w/2 else b-9, z)], UZ, 2., 'acier', True)
        x += w
# nervures antidérapantes là où les colosses attaquent la pente
for y in np.arange(-660, -470, 24.): 
    for x0, x1 in ((-420, -180), (180, 420)): T.boite(x0, x1, y-2.5, y+2.5, .4, 2.4, 'fonte', '-z')
for x in (-330, -270, 270, 330):     # ornières polies par les roues de convoi
    T.boite(x-13, x+13, -672, -14, .7, 1.1, 'acier_poli', '-z')
T.fin()
R_ = Lot('Voie_grue')
for yr in (-150., -550.):
    extr(R_, 'acier', [(yr-5.5, -.8), (yr-5.5, 1.6), (yr-1.8, 2.8), (yr-1.8, 6.8), (yr-3.6, 8), (yr-3.6, 10.6), (yr-2.2, 11.6), (yr+2.2, 11.6), (yr+3.6, 10.6), (yr+3.6, 8), (yr+1.8, 6.8), (yr+1.8, 2.8), (yr+5.5, 1.6), (yr+5.5, -.8)], -800, 800, False)
    for s in (-1, 1): R_.boite(-800, 800, yr+s*5.5 if s > 0 else yr-19, yr+19 if s > 0 else yr-5.5, -1.2, 1.3, 'fonte', '-z')
    for x in np.arange(-700, 800, 400.): R_.rivets([(x, yr+s*11, 1.3) for s in (-1, 1)], UZ, 2., 'acier', True)
for y in (-112, -96): R_.boite(-800, 800, y-1.4, y+1.4, -.8, 1.8, 'fonte', '-z')
R_.boite(-800, 800, -110.6, -97.4, -.6, .2, 'trou', '-z')
for x in np.arange(-780, 800, 40.): R_.boite(x-1.6, x+1.6, -110.6, -97.4, -.5, 1.6, 'fer_noir', '-z')
R_.fin()
NZ = Lot('Nez')
SEC = [(-708, -22), (-712, -17), (-712, -10), (-707, -7), (-712, -3), (-714, 4), (-712, 9), (-706, 12.5), (-694, 13), (-686, 8), (-684, 1.2), (-676, 1.2), (-674, -.6), (-674, -22), (-708, -22)]
for k in range(5):
    x0 = -800+320*k; x1 = x0+320
    extr(NZ, 'fonte', SEC, x0+.7, x1-.7); NZ.boulon((x0+14, -680, 1.2), UZ, 2.4)
    NZ.rivets([(x, -712.05, -13.5) for x in np.arange(x0+50, x1-30, 66)], (0, -1, 0), 2.2, 'bronze', True)
NZ.boite(-640, 640, -712, -676, 13, 15, 'acier_poli', '-z')   # cornière d'usure du seuil : le tablier mobile la frappe
NZ.fin()
F = pan((0, -690, FOND))
mur(F, 1600, -22-FOND, mat='brique', ep=34, chants='', col=False, pas=150, suie=.6)
W = Lot('Assises')
extr(W, 'pierre', [(-698, -34), (-700, -30), (-700, -22), (-684, -20), (-684, -34), (-698, -34)], -800, 800, False)
x = -800.
for k in range(20):
    l = (136, 98, 160, 112, 144, 92)[k % 6]; x1 = min(x+l, 800)
    if x >= 799: break
    W.boite(x+1, x1-1, -701-rg.uniform(0, 3.5), -689, -178+(k % 2)*3, -146, 'pierre', '+y'); x = x1
W.boite(-800, 800, -693, -689, -176, -150, 'bitume', '+y-x+x')
W.boite(-800, 800, -862, -689, FOND, BQ, 'pierre', '+y-z-x+x', col=True)
W.col(-800, 800, -700, -672, FOND, -30); W.fin()
C = Lot('Conduites'); YV = -708.
C.cyl((-800, YV, -56), (800, YV, -56), 10.5, 'laine_laitier', 10, False); C.cyl((-800, -700, -84), (800, -700, -84), 5.5, 'cuivre', 8, False)
for x in np.arange(-650, 700, 300.):
    C.cyl((x-4, YV, -56), (x+4, YV, -56), 11.4, 'tole', 10); C.boite(x-3.5, x+3.5, -705, -689, -72, -66, 'fer_noir'); C.boite(x-3.5, x+3.5, -697, -689, -92, -66, 'fer_noir')
C.fin()

# ===================== 2. PILES DES MÂTS : deux piles de brique à bec, coiffées de pierre
for s in (-1, 1):
    P = Lot('Pile_mat')
    x0, x1 = sorted((s*645, s*800))
    P.boite(x0, x1, -860, -704, FOND, -30, 'brique', '-z', col=True)
    P.boite(x0-(4 if s < 0 else 0), x1+(4 if s > 0 else 0), -866, -700, -30, -8, 'pierre', '-z')
    for z in (-196, -112): P.boite(x0-2, x1+2, -862, -704, z, z+12, 'pierre', '+y')
    P.prisme([(x0, -860), ((x0+x1)/2, -910), (x1, -860)][::1], 60, 'pierre', Matrix.Translation((0, 0, -200)), True)
    P.boite(x0+10, x1-10, -712, -704, -150, -60, 'cendre', '+y'); P.fin()

# ===================== 3. MÂTS : deux montants de fonte à treillis, palier de laiton, cime
def mat_portail(s):
    M = Lot('Mat_portail'); x = s*745
    for y in (-722, -838):
        M.boite(x-26, x+26, y-20, y+20, -8, 14, 'fonte', col=False)
        M.rev([(17, 14), (15, 40), (11.5, 52), (11, 560), (13, 566), (13, 590), (10, 600), (10, 700), (14, 706)], (x, y, 0), UZ, 'fonte', 9, False)
        for zz in (60, 250, 440, 600): M.rev([(13.6, zz-4), (13.6, zz+4)], (x, y, 0), UZ, 'fer_noir', 9, False)
        M.boulon((x-18, y, 14), UZ, 2.8); M.boulon((x+18, y, 14), UZ, 2.8)
    for k, z in enumerate((70, 190, 310, 430, 550)):
        a, b = (-731, -829) if k % 2 == 0 else (-829, -731)
        M.barreau((x, a, z), (x, b, z+112), 7, 4, 'fer_noir', UX)
        M.boite(x-3, x+3, -832, -728, z-4, z+4, 'fer_noir')
        for y in (-731, -829): M.rivets([(x-s*4.5, y, z)], (-s, 0, 0), 2., 'acier', True)
    # chapiteau et paliers de la flèche (bronze), capot graisseur
    M.boite(x-26, x+26, -852, -708, 700, 714, 'fonte')
    for y in (-793, -727): M.boite(x-s*4-22, x-s*4+22, y-9, y+9, 700, 672, 'fonte') if False else None
    M.boite(x-18, x+18, -792, -776, 620, 706, 'fonte'); M.boite(x-18, x+18, -744, -728, 620, 706, 'fonte')
    M.boite(x-20, x+20, -806, -714, 610, 624, 'fonte')
    M.rev([(12, 0), (13, 8), (7, 20), (.5, 24)], (x, -838, 706), UZ, 'laiton', 10); M.rev([(12, 0), (13, 8), (7, 20), (.5, 24)], (x, -722, 706), UZ, 'laiton', 10)
    M.col(x-30, x+30, -860, -704, 0, 700); M.fin()
for s in (-1, 1): mat_portail(s)
barre('Axe_fleches', (-MX-14, AY, AZ), (MX+14, AY, AZ), 9, 'acier_poli')
for s in (-1, 1):
    L = Lot('Palier_axe'); L.rev([(22, -10), (22, 10)], (s*745, AY, AZ), UX, 'bronze', 16); L.rev([(12, -16), (13, 16)], (s*767, AY, AZ), UX, 'laiton', 12)
    couronne_vis(repere((s*754.6, AY, AZ), (s, 0, 0)), 17, 6, 1.6, mat='acier'); L.fin()
poutre_treillis((-700, -838, 650), (700, -838, 650), h=44, l=16, detail=0, pas=110)
barre('Entretoise_cime', (-745, -838, 650), (-700, -838, 650), 6, 'fer_noir'); barre('Entretoise_cime', (700, -838, 650), (745, -838, 650), 6, 'fer_noir')

# ===================== 4. FLÈCHES : longerons rivetés, bielles, grand secteur denté, caisse de gueuses
fl = pivot('fleches', (0, AY, AZ))
with pris(fl):
    for s in (-1, 1):
        B = Lot('Fleche'); x = s*MX
        def joue(y0, y1, h0, h1, ex=15):     # poutre à deux membrures et treillis, côté x
            for dz0, dz1 in ((h0/2, h1/2), (-h0/2, -h1/2)):
                B.barreau((x, y0, AZ+dz0), (x, y1, AZ+dz1), ex*1.6, 8, 'peinture_noire', UZ)
            n = max(2, int(abs(y1-y0)/70))
            for i in range(n):
                a = i/n; b = (i+1)/n; ya = y0+(y1-y0)*a; yb = y0+(y1-y0)*b; ha = h0+(h1-h0)*a; hb = h0+(h1-h0)*b; g = 1 if i % 2 == 0 else -1
                B.barreau((x, ya, AZ-g*ha/2), (x, yb, AZ+g*hb/2), 9, 4, 'fer_noir', UX)
                B.barreau((x, ya, AZ-ha/2), (x, ya, AZ+ha/2), 7, 4, 'fer_noir', UX)
                for zz in (ha/2, -ha/2): B.boite(x-7, x+7, ya-9, ya+9, AZ+zz-7, AZ+zz+7, 'fer_noir'); B.rivets([(x+s*7, ya+d, AZ+zz) for d in (-4, 4)], (s, 0, 0), 1.8, 'laiton_mat', True)
        joue(AY, TIP, 76, 34); joue(AY, AY+AR, 76, 58)
        B.cyl((x-s*15, AY, AZ), (x+s*15, AY, AZ), 28, 'fonte', 16)
        B.boite(x-16, x+16, TIP-16, TIP+10, AZ-24, AZ+18, 'fonte'); B.cyl((x-20, TIP, AZ), (x+20, TIP, AZ), 9, 'laiton', 12)
        B.fin()
    # traverse arrière et caisse de gueuses
    K = Lot('Caisse')
    yc, zc = AY+AR, AZ
    K.boite(-MX, MX, yc-14, yc+14, zc-14, zc+14, 'peinture_noire')
    for x in (-300, -100, 100, 300): K.boite(x-7, x+7, yc-7, yc+7, zc-56, zc-10, 'fer_noir')
    bx0, bx1, by0, by1, bz0, bz1 = -350, 350, yc-66, yc+70, zc-150, zc-48
    for y in (by0, by1): K.boite(bx0, bx1, y-3, y+3, bz0, bz1, 'tole')
    for x in (bx0, bx1): K.boite(x-3, x+3, by0, by1, bz0, bz1, 'tole')
    K.boite(bx0, bx1, by0, by1, bz0-5, bz0+1, 'fer_noir')
    for x in np.arange(bx0, bx1+1, 140.):
        for y, n_ in ((by0-4, -1), (by1+4, 1)):
            K.boite(x-4, x+4, y-2.5, y+2.5, bz0-4, bz1+2, 'fonte'); K.rivets([(x, y+n_*2.5, z) for z in np.linspace(bz0+8, bz1-8, 3)], (0, n_, 0), 2.6, 'acier')
    K.boite(bx0-4, bx1+4, by0-5, by0+5, bz1-4, bz1+5, 'fonte'); K.boite(bx0-4, bx1+4, by1-5, by1+5, bz1-4, bz1+5, 'fonte')
    # gueuses empilées, deux rangs de guingois, une reprise de tôle rouillée
    x = bx0+8
    while x < bx1-60:
        w = rg.uniform(52, 84)
        for j, yy in enumerate((by0+14, yc+8)):
            h = rg.uniform(28, 68); K.boite(x, x+w-6, yy, yy+44, bz1-22-rg.uniform(0, 8), bz1+h-6, ('fonte', 'fer_noir', 'tole_rouillee')[int(rg.integers(3))])
        x += w
    K.boite(40, 180, by0-8, by0-3, bz0+10, bz1-10, 'tole_rouillee'); K.rivets([(x, by0-8, z) for x in (50, 170) for z in (bz0+18, bz1-18)], (0, -1, 0), 2.6, 'laiton_mat')
    K.fin()
    panneau('cons_je_monte', (-170, by1+4, bz0+50), (0, 1, 0), 80)
    plaque_id((180, by1+3.2, bz0+40), (0, 1, 0), [('CONTREPOIDS 6 200 KG', 5)], 74, 14)
# bielles pendantes : parallélogramme avec le tablier
bi = pivot('bielles', (0, TIP, AZ))
with pris(bi):
    for s in (-1, 1):
        B = Lot('Bielle_pendante'); x = s*MX
        B.cyl((x, TIP, AZ), (x, TIP, LZ+14), 6.5, 'acier', 10)
        for z in (LZ+40, (AZ+LZ)/2, AZ-40): B.rev([(10, -9), (10, 9)], (x, TIP, z), UZ, 'fonte', 10)
        B.boite(x-12, x+12, TIP-12, TIP+12, LZ-8, LZ+24, 'fonte'); B.boite(x-12, x+12, TIP-12, TIP+12, AZ-22, AZ+10, 'fonte')
        B.cyl((x-16, TIP, LZ+6), (x+16, TIP, LZ+6), 6, 'laiton', 10)
        B.fin()

# ---- grands secteurs de module 20 et pignons
PHI = math.radians(-60); R_SEC = 220; ZP = 24
PCE = (AY+(R_SEC+ZP)*math.cos(PHI), AZ+(R_SEC+ZP)*math.sin(PHI))
def secteur(s):
    x = s*688; M = base3((x, AY, AZ), (0, 1, 0), (1, 0, 0))
    full = meca._developpante(2., R_SEC)[0]
    a0, a1 = math.radians(-80), math.radians(16)
    pts = [(px, py) for px, py in full if a0 <= math.atan2(py, px) <= a1]
    pts.sort(key=lambda p: math.atan2(p[1], p[0]))
    R_in = 190
    inner = [(R_in*math.cos(a), R_in*math.sin(a)) for a in np.linspace(a1, a0, 14)]
    contour = pts+inner
    o = plaque('Secteur', [contour], 9., M, 'laiton_mat', 0.)
    ENGRENAGES.append(dict(o=o, m=2., z=R_SEC, ep=9., tours=0., M=M.copy()))
    L = Lot('Bras_secteur', M)
    for a in (math.radians(-76), math.radians(-48), math.radians(-20), math.radians(10)):
        L.barreau((0, 0, 0), (192*math.cos(a), 192*math.sin(a), 0), 14, 8, 'fonte', UZ)
        L.rivets([(t*math.cos(a), t*math.sin(a), s*4.) for t in (195, 205)], (0, 0, s), 3, 'acier')
    L.tube([(188*math.cos(a), 188*math.sin(a), 0) for a in np.linspace(a0, a1, 16)], 5, 'fonte', 6)
    L.tube([(100*math.cos(a), 100*math.sin(a), 0) for a in np.linspace(a0, a1, 10)], 3.5, 'fer_noir', 6)
    L.cyl((0, 0, -10), (0, 0, 10), 38, 'fonte', 16); L.cyl((0, 0, -12), (0, 0, 12), 17, 'laiton', 12)
    L.fin()
    B = Lot('Attache_secteur'); 
    for a in (math.radians(8), math.radians(-70)):
        B.cyl((x, AY+100*math.cos(a), AZ+100*math.sin(a)), (s*MX, AY+100*math.cos(a), AZ+100*math.sin(a)), 7, 'acier', 8)
    B.cyl((x, AY, AZ), (s*MX, AY, AZ), 20, 'fonte', 14); B.fin()
with pris(fl):
    for s in (-1, 1): secteur(s)

arbre = pivot('arbre_pignons', (0, PCE[0], PCE[1]))
Mref = base3((-688, AY, AZ), (0, 1, 0), (1, 0, 0))
_, ph = engrener(Mref, 2., R_SEC, ZP, PHI)
with pris(arbre):
    for s in (-1, 1):
        Mp = base3((s*688, PCE[0], PCE[1]), (0, 1, 0), (1, 0, 0))
        roue('Pignon_secteur', 2., ZP, 16, Mp@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=7)
    barre('Arbre_pignons', (-705, PCE[0], PCE[1]), (705, PCE[0], PCE[1]), 8, 'acier_poli')
    # roue menante de 60 dents sur le même arbre, côté machine
    Mg = base3((-640, PCE[0], PCE[1]), (0, 1, 0), (1, 0, 0))
    roue('Roue_reducteur', 2., 60, 14, Mg, 'bronze', trou=8)
    Mp16, ph16 = engrener(Mg, 2., 60, 16, -math.pi/2)
p16 = Mp16.translation
pa = pivot('pignon_machine', p16)
with pris(pa):
    roue('Pignon_reducteur', 2., 16, 18, Mp16@Matrix.Rotation(ph16, 4, 'Z'), 'acier', trou=4)
    barre('Arbre_machine', (-662, p16.y, p16.z), (-590, p16.y, p16.z), 5, 'acier_poli')
    pignon_chaine((-610, p16.y, p16.z), (1, 0, 0), 12, pas=12, ep=5, mat='acier')
# paliers des pignons : consoles rivetées depuis les mâts, et un palier médian suspendu au treillis
for s in (-1, 1):
    L = Lot('Console_pignon')
    for x in (s*714, s*668 if s > 0 else s*662):
        L.boite(x-6, x+6, PCE[0]-14, PCE[0]+14, PCE[1]-14, PCE[1]+14, 'bronze')
        L.barreau((x, -722, PCE[1]-90), (x, PCE[0]-4, PCE[1]-12), 9, 6, 'fer_noir', UZ)
        L.barreau((x, -722, PCE[1]), (x, PCE[0]-10, PCE[1]), 10, 7, 'fer_noir', UZ)
    L.boite(min(s*662, s*745), max(s*662, s*745), -728, -716, PCE[1]-96, PCE[1]-84, 'fonte'); L.boite(min(s*662, s*745), max(s*662, s*745), -728, -716, PCE[1]-6, PCE[1]+6, 'fonte')
    L.fin()
L = Lot('Palier_reducteur'); L.boite(-600, -588, p16.y-8, p16.y+8, p16.z-8, p16.z+8, 'bronze'); L.boite(-598, -590, p16.y-6, -724, p16.z-4, p16.z+4, 'fer_noir') if False else None
L.barreau((-594, p16.y, p16.z), (-594, -722, p16.z-12), 8, 8, 'fer_noir', UZ); L.barreau((-662, -722, p16.z-12), (-594, -722, p16.z-12), 8, 8, 'fer_noir', UZ); L.barreau((-662, -722, p16.z-12), (-745, -722, p16.z-12), 10, 8, 'fer_noir', UZ); L.fin()

# ===================== 5. TABLIER MOBILE : deux poutres pleines, traverses, plancher de fonte, garde-corps
tab = pivot('tablier', (0, AY, LZ))
with pris(tab):
    G = Lot('Poutres_tablier')
    for s in (-1, 1):
        x = s*610
        G.boite(x-6, x+6, -1610, -722, -104, -4, 'peinture_noire')
        for z in (-108, -6): G.boite(x-18, x+18, -1610, -722, z, z+8, 'fer_noir')
        for y in np.arange(-1590, -730, 90.):
            G.boite(x+s*6-2, x+s*6+2, y-3, y+3, -100, -6, 'fer_noir'); G.rivets([(x+s*8, y, z) for z in (-88, -62, -36, -14)], (s, 0, 0), 2.6, 'laiton_mat', True)
        G.boite(x-12, x+12, -790, -730, -46, -22, 'fonte'); G.cyl((x-18, AY, LZ), (x+18, AY, LZ), 11, 'laiton', 12)
        # potelets et attache des bielles
        a, b = sorted((s*612, s*(MX-4)))
        G.boite(a, b, TIP-14, TIP+14, -44, -14, 'fonte')
        G.barreau((s*622, TIP+70, -60), (s*(MX-14), TIP, -34), 10, 8, 'fer_noir', UZ)
        G.boite(x-s*3-10, x-s*3+10, TIP-20, TIP+20, -14, 14, 'fonte')
    for y in np.arange(-1590, -730, 108.):
        G.boite(-606, 606, y-7, y+7, -72, -60, 'fer_noir', '-x+x'); G.boite(-606, 606, y-2, y+2, -60, -12, 'fer_noir', '-x+x')
    for s in (-1, 1): G.barreau((s*600, -1520, -66), (-s*600, -940, -66), 8, 5, 'fer_noir', UZ)
    G.fin()
    D = Lot('Plancher_tablier')
    ys = np.linspace(-1610, -722, 13)
    for i in range(12):
        x = -600.
        while x < 598:
            w = min(float(rg.choice((100., 134., 160.))), 600-x)
            if w < 30: break
            mat = 'tole_rouillee' if rg.random() < .1 else ('fonte' if i % 3 == 0 else 'plaque_sol'); z = .1+rg.uniform(0, .5)
            D.boite(x+1.2, x+w-1.2, ys[i]+1.2, ys[i+1]-1.2, -9, z, mat, '-z')
            D.rivets([(x+8, ys[i]+9, z)], UZ, 2., 'acier', True)
            x += w
    for x in (-330, -270, 270, 330): D.boite(x-13, x+13, -1605, -726, .4, 1., 'acier_poli', '-z')
    for y in np.arange(-1580, -740, 46.):
        for a, b in ((-430, -370), (370, 430)): D.boite(a, b, y-2, y+2, .4, 2.6, 'fonte', '-z')
    for y in (-1100, -900, -1420):     # dalots : les eaux de pluie coulent au canal
        for s in (-1, 1): D.boite(s*590-9, s*590+9, y-6, y+6, -.1, .9, 'trou', '-z'); D.cyl((s*590, y, -10), (s*590, y, -112), 5, 'zinc', 8)
    D.boite(-600, 600, -1610, -1598, -4, 3, 'acier_poli', '-z'); D.fin()
    Pa = Lot('Parapet')     # parapet à âme pleine, ajouré de trois fenêtres par travée, main courante de laiton
    for s in (-1, 1):
        x = s*630
        for y0, y1 in ((-1606, -1490), (-1430, -730)):
            n = max(1, round((y1-y0)/140.)); w = (y1-y0)/n
            for i in range(n):
                a, b = y0+i*w, y0+(i+1)*w
                Pa.boite(x-3, x+3, a, b, -2, 34, 'peinture_noire'); Pa.boite(x-4, x+4, a+6, b-6, 62, 74, 'peinture_noire')
                for t in (.3, .7): Pa.boite(x-3, x+3, a+w*t-4, a+w*t+4, 34, 62, 'peinture_noire')
                Pa.rivets([(x-s*3, a+w*t, 16) for t in (.2, .5, .8)], (-s, 0, 0), 2.4, 'bronze', True)
            for i in range(n+1):
                y = y0+i*w; Pa.boite(x-6, x+6, y-5, y+5, -8, 104, 'fonte'); Pa.rivets([(x-s*6, y, z) for z in (22, 68)], (-s, 0, 0), 2.6, 'acier', True)
            Pa.boite(x-5, x+5, y0, y1, 100, 108, 'laiton_mat')
            Pa.boite(x-7, x+7, y0+40, y0+100, 34, 36, 'acier_poli')     # coin poli où l'on s'accoude
    Pa.fin()
    panneau('cons_tram_cheminee', (-622, -1100, -54), (-1, 0, 0), 90)
    panneau('cons_tram_cheminee', (622, -1180, -54), (1, 0, 0), 90)
    # feux de gabarit au nez du tablier
    for s in (-1, 1):
        L = Lot('Feu_tablier'); L.boite(s*596-5, s*596+5, -1612, -1602, -60, -40, 'fonte'); L.rev([(8, 0), (8, 10), (2, 13)], (s*596, -1612, -50), (0, -1, 0), 'signal_rouge', 10); L.fin()
boite_col((0, -699, -10), (1600, 52, 20))     # seuil du nez : le passage continu entre culée et tablier
# butée du tablier, ferme sur les côtés
for o in (-1, 1):
    boite_col((o*630, -1166, 55), (8, 880, 110))
boite_col((0, -1166, -20), (1260, 890, 40))

# ===================== 6. ABRI DE MACHINE (rive ouest) : cylindre, volant, arbre vertical, pignon de chaîne
ax0, ax1, ay0, ay1 = -796, -562, -430, -190
A = Lot('Abri')
A.boite(ax0, ax1, ay0, ay1, 0, 2.2, 'plaque_sol', '-z', col=True)
for x in (ax0+9, ax1-9):
    for y in (ay0+9, ay1-9):
        A.rev([(11, 0), (9, 14), (7, 20), (6.5, 286), (10, 292)], (x, y, 0), UZ, 'fonte', 10, False); A.boite(x-13, x+13, y-13, y+13, 0, 8, 'fonte', '-z'); A.col(x-9, x+9, y-9, y+9, 0, 290)
for x in (ax0+9, ax1-9): A.boite(x-5, x+5, ay0, ay1, 288, 302, 'fer_noir')
for y in (ay0+9, ay1-9): A.boite(ax0, ax1, y-5, y+5, 288, 302, 'fer_noir')
for x in (ax0+9, ax1-9): A.barreau((x, ay0+9, 220), (x, ay0+70, 290), 6, 4, 'fer_noir', UX); A.barreau((x, ay1-9, 220), (x, ay1-70, 290), 6, 4, 'fer_noir', UX)
A.barreau((ax0+9, ay1-9, 30), (ax0+9, ay0+9, 270), 5, 3, 'fer_noir', UX); A.barreau((ax0+9, ay0+9, 30), (ax0+9, ay1-9, 270), 5, 3, 'fer_noir', UX)
# toit de tôle ondulée en appentis, une feuille remplacée
xs = np.linspace(ax0-4, ax1+22, 9)
for i in range(8):
    mat = 'tole_rouillee' if i in (2, 5) else 'zinc'; z0 = 342-xs[i]*0 ; t = lambda x: 332-(x-ax0)*.11
    a, b = xs[i], xs[i+1]
    V = [(a, ay0-14, t(a)), (b, ay0-14, t(b)), (b, ay1+14, t(b)), (a, ay1+14, t(a))]
    A.add(mat, V+[(px, py, pz+3) for px, py, pz in V], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)])
    A.tube([((a+b)/2, ay0-14, t((a+b)/2)+4.5), ((a+b)/2, ay1+14, t((a+b)/2)+4.5)], 2.4, mat, 5)
for x in (-718, -622, ax1+4): A.barreau((x, ay0-10, 332-(x-ax0)*.11-2), (x, ay1+10, 332-(x-ax0)*.11-2), 6, 8, 'fer_noir', UZ)
for y in (ay0+9, ay1-9): A.barreau((ax0+9, y, 296), (ax0+9, y, 330), 6, 6, 'fer_noir', UY); A.barreau((ax1-9, y, 296), (ax1-9, y, 309), 6, 6, 'fer_noir', UY)
A.fin()
# volant sur le côté de la route (x = -585), axe transversal
FX, FY, FZ = -640., -300., 112.
def jante_volant():
    L = Lot('Volant')
    M = base3((-592, FY, FZ), (0, 1, 0), (1, 0, 0))
    L.tube([M@V3((86*math.cos(t), 86*math.sin(t), 0)) for t in np.linspace(0, 2*math.pi, 29)[:-1]], 7, 'fonte', 8, True)
    for i in range(6): a = i*math.pi/3; L.barreau(M@V3((0, 0, 0)), M@V3((83*math.cos(a), 83*math.sin(a), 0)), 6, 6, 'peinture_rouge', UX)
    L.cyl((-604, FY, FZ), (-580, FY, FZ), 14, 'fonte', 14); L.cyl((-604, FY, FZ), (-578, FY, FZ), 6, 'laiton', 10)
    return L.fin()
anime(jante_volant(), Matrix(), (-592, FY, FZ), (1, 0, 0), 'tourne', .12)
E = Lot('Machine')
E.boite(-720, -580, -416, -200, 2, 16, 'fonte', '-z')
E.cyl((-612, FY, FZ), (-662, FY, FZ), 6, 'acier_poli', 10)
for x in (-606, -660):
    E.boite(x-7, x+7, FY-20, FY+20, 16, FZ-6, 'fonte'); E.cyl((x-9, FY, FZ), (x+9, FY, FZ), 13, 'bronze', 12)
# cylindre horizontal, tiroir et crosse
E.cyl((-690, -418, 92), (-690, -346, 92), 27, 'cuivre', 16)
for y in (-418, -382, -346): E.cyl((-690, y-4, 92), (-690, y+4, 92), 31, 'fonte', 16)
E.boite(-705, -675, -410, -356, 118, 142, 'peinture_verte'); E.cyl((-690, -346, 92), (-690, -306, 92), 3.5, 'acier_poli', 8)
E.boite(-702, -678, -318, -296, 80, 104, 'bronze')
for z in (78, 108): E.boite(-704, -676, -340, -268, z-2.5, z+2.5, 'acier_poli')
E.barreau((-690, -307, 92), (-676, FY, FZ+20), 8, 7, 'acier', UX); E.cyl((-690, FY, FZ+20), (-612, FY, FZ+20), 4, 'acier_poli', 8)
E.boite(-700, -680, -372, -352, 16, 66, 'fonte'); E.boite(-704, -676, -280, -262, 16, 80, 'fonte')
# vapeur : piquage sur la conduite du nez, montée dans l'abri, échappement vers la colonne
E.tube(coudes([(-770, -708, -56), (-770, -208, -56), (-770, -208, 130), (-706, -208, 130), (-706, -390, 130), (-706, -390, 142)], 18), 7, 'cuivre', 9)
E.cyl((-770, -208, -2), (-770, -208, 6), 14, 'fonte', 12)
E.tube(coudes([(-680, -415, 92), (-680, -426, 92), (-765, -426, 92), (-765, -426, 96)], 8), 8, 'fer_noir', 9)
E.col(-712, -656, -424, -262, 0, 145); E.col(-602, -578, FY-92, FY+92, 0, 200)
E.fin()
robinet((-770, -208, 70), (0, 0, 1), (1, 0, 0), 7)
cadran(base3((-706, -340, 165), (0, 1, 0), (1, 0, 0)), 15, 10, 7, 5.4, 10, animer=(.03, .7))
barre('Tige_cadran', (-706, -340, 130), (-706, -340, 152), 2.2, 'cuivre')
# arbre vertical et renvoi d'angle vers le pignon de chaîne au-dessus du toit
V_ = Lot('Arbre_vertical')
V_.cyl((-645, -300, 100), (-645, -300, 384), 5.5, 'acier_poli', 10); V_.boite(-660, -630, -314, -286, 345, 385, 'fonte'); V_.cyl((-645, -300, 346), (-645, -300, 356), 14, 'bronze', 12)
for z in (300, 225): V_.boite(-652, -638, -306, -292, z-5, z+5, 'bronze'); V_.barreau((-645, -300, z), (-647, -421, z), 7, 6, 'fer_noir', UZ)
V_.cyl((-640, FY, FZ), (-640, FY, FZ+18), 18, 'fonte', 10)
V_.fin()
pignon_chaine((-610, -300, 365), (1, 0, 0), 16, pas=12, ep=5, mat='bronze')
barre('Arbre_renvoi', (-645, -300, 365), (-604, -300, 365), 5, 'acier_poli')
rc1 = 16*12/(2*math.pi); rc2 = 12*12/(2*math.pi)
chaine([(-610, -300, 365+rc1), (-610, p16.y, p16.z+rc2), (-610, p16.y-rc2, p16.z), (-610, p16.y, p16.z-rc2), (-610, -300, 365-rc1), (-610, -300+rc1, 365)], pas=13, w=5, mat='acier')
# colonne d'échappement
X_ = Lot('Colonne_echappement')
ex, ey = -767., -426.
X_.rev([(24, 0), (24, 10), (17, 20), (15, 100)], (ex, ey, 0), UZ, 'fonte', 14, False); X_.rev([(14.5, 98), (14.5, 560)], (ex, ey, 0), UZ, 'tole', 14, False)
X_.rev([(14.5, 558), (24, 582), (24, 668), (13, 694), (13, 860)], (ex, ey, 0), UZ, 'tole_rouillee', 14, False)
for z in (190, 300, 420, 540, 700, 780): X_.rev([(17, z-4), (17, z+4)], (ex, ey, 0), UZ, 'fer_noir', 14, False)
X_.rev([(13, 846), (19, 852), (19, 862), (13, 863)], (ex, ey, 0), UZ, 'fer_noir', 14, False); X_.rev([(13.2, 857), (0.5, 857.2)], (ex, ey, 0), UZ, 'trou', 12, False)
for a in (.5, 2.6, 4.7): X_.barreau((ex+13*math.cos(a), ey+13*math.sin(a), 852), (ex+17*math.cos(a), ey+17*math.sin(a), 884), 3, 2, 'fer_noir', UX)
X_.rev([(26, 880), (24, 884), (2, 900)], (ex, ey, 0), UZ, 'zinc', 14)
for sx, sy in ((-1, 0), (0, -1), (0, 1)):
    X_.tube([(ex, ey, 640), (max(-796, ex+sx*28), ey+sy*240, 302)], 1.1, 'acier', 4)
X_.col(ex-18, ex+18, ey-18, ey+18, 0, 300); X_.fin()
vapeur((ex, ey, 905), (0, 0, 1), 1.8, .35, 2.2, 'vapeur', .12)
B_ = Lot('Chaudiere_toit')     # réchauffeur vertical posé sur le toit : il garde la vapeur sèche pour le cylindre
bx_, by_ = -712., -382.
B_.rev([(46, 0), (50, 8), (50, 130), (44, 146), (26, 162), (10, 168)], (bx_, by_, 298), UZ, 'tole_rouillee', 16)
for z in (20, 60, 110): B_.rev([(51.5, z-4), (51.5, z+4)], (bx_, by_, 298), UZ, 'fer_noir', 16)
B_.rev([(10, 0), (12, 22), (4, 34)], (bx_, by_, 462), UZ, 'laiton', 10)
B_.tube(coudes([(bx_, by_-48, 350), (bx_-10, by_-66, 350), (-767, by_-66, 350), (ex, ey, 350)], 8), 7, 'cuivre', 8)
B_.fin()
vapeur((bx_, by_, 500), (0, 0, 1), .25, .08, 1.2, 'vapeur', .25)
vapeur((-706, -372, 150), (.2, -.2, 1), .35, .08, .8)
ancre('poste', (-650, -245, 2), (-1, -1, 0), metier='mecanicien_du_pont')
L = Lot('Falot_abri'); L.cyl((-640, -200, 252), (-640, -200, 264), 6, 'laiton', 8); L.cyl((-640, -200, 234), (-640, -200, 253), 5, 'lampe', 8); L.fin(); lampe((-640, -200, 240), 80, portee=6); barre('Potence_lampe', (-640, -190, 292), (-640, -200, 292), 2, 'fer_noir'); barre('Potence_lampe', (-640, -200, 292), (-640, -200, 262), 1.6, 'fer_noir')

# ===================== 7. GUÉRITE DU PONTIER (rive est) : fonte et verre, porte sur la chaussée, leviers, poêle
gx0, gx1, gy0, gy1 = 566, 794, -446, -172; H = 262; dy0, dy1 = -366, -250      # porte 116 sur la face -x
Q = Lot('Guerite')
Q.boite(gx0, gx1, gy0, gy1, 0, 2.4, 'plaque_sol', '-z', col=True)
def pan_g(a, b, plan, axe, fen=None, n_=1):
    """paroi : axe 'x' = paroi en x = plan, de a à b en y ; 'y' = en y = plan, de a à b en x. fen = (u0, u1, z0, z1) ouverture"""
    def bx(u0, u1, z0, z1, mat, d=(0, 8), col=False):
        if axe == 'x': Q.boite(plan+d[0]*n_-4, plan+d[0]*n_+4, u0, u1, z0, z1, mat)
        else: Q.boite(u0, u1, plan+d[0]*n_-4, plan+d[0]*n_+4, z0, z1, mat)
        if col:
            if axe == 'x': Q.col(plan-6, plan+6, u0, u1, z0, z1)
            else: Q.col(u0, u1, plan-6, plan+6, z0, z1)
    if fen is None: bx(a, b, 2, H, 'peinture_verte', col=True); return
    u0, u1, z0, z1 = fen
    bx(a, u0, 2, H, 'peinture_verte', col=True); bx(u1, b, 2, H, 'peinture_verte', col=True)
    bx(u0, u1, 2, z0, 'peinture_verte', col=True); bx(u0, u1, z1, H, 'peinture_verte', col=True)
    for t in np.linspace(u0, u1, 4): bx(t-2, t+2, z0, z1, 'fer_noir', (1, 0))
    for z in (z0, (z0+z1)/2, z1): bx(u0-4, u1+4, z-3, z+3, 'laiton_mat', (2, 0))
    if axe == 'x': Q.boite(plan-1, plan+1, u0, u1, z0, z1, 'vitre_sale', col=False)
    else: Q.boite(u0, u1, plan-1, plan+1, z0, z1, 'vitre_sale', col=False)
    if axe == 'x': Q.col(plan-6, plan+6, u0, u1, z0, z1)
    else: Q.col(u0, u1, plan-6, plan+6, z0, z1)
# face -x (chaussée) : porte + petite fenêtre ; face +x (quai aval) ; face -y (canal) grande vitre ; face +y (terres)
pan_g(gy0, dy0, gx0, 'x', (gy0+22, dy0-16, 112, 196))
pan_g(dy1, gy1, gx0, 'x', None)
Q.boite(gx0-4, gx0+4, dy0, dy1, 214, H, 'peinture_verte'); Q.col(gx0-6, gx0+6, dy0, dy1, 214, H)
pan_g(gy0, gy1, gx1, 'x', (-390, -300, 110, 200))
pan_g(gx0, gx1, gy0, 'y', (gx0+28, gx1-28, 96, 216), -1)
pan_g(gx0, gx1, gy1, 'y', (gx0+52, gx0+138, 120, 190), 1)
for x in (gx0, gx1):
    for y in (gy0, gy1): Q.boite(x-8, x+8, y-8, y+8, 0, H+8, 'fonte'); Q.rivets([(x+(8 if x > 680 else -8), y, z) for z in (30, 90, 150, 210)], (1 if x > 680 else -1, 0, 0), 2, 'bronze', True)
# cadre de porte et vantail ouvert rabattu vers l'intérieur
for y in (dy0, dy1): Q.boite(gx0-7, gx0+7, y-4, y+4, 2, 216, 'fonte')
Q.boite(gx0-7, gx0+7, dy0-4, dy1+4, 214, 224, 'fonte')
Q.boite(gx0+6, gx0+104, dy0+2, dy0+8, 4, 210, 'peinture_verte'); Q.boite(gx0+20, gx0+90, dy0+8, dy0+9.5, 130, 190, 'vitre_sale'); Q.boite(gx0+90, gx0+96, dy0+8, dy0+13, 104, 110, 'laiton')
for z in (40, 120, 186): Q.boite(gx0+6, gx0+104, dy0+8, dy0+9, z-3, z+3, 'fer_noir'); Q.rivets([(x, dy0+9, z) for x in (gx0+16, gx0+56, gx0+96)], (0, 1, 0), 1.6, 'acier', True)
# seuil usé, bandeau et corniche
Q.boite(gx0-14, gx0+10, dy0, dy1, 0, 4, 'acier_poli', '-z'); 
for y, s in ((gy0-4, -1), (gy1+4, 1)): Q.boite(gx0-10, gx1+10, y-5, y+5, H-6, H+10, 'fonte')
for x in (gx0-4, gx1+4): Q.boite(x-5, x+5, gy0-10, gy1+10, H-6, H+10, 'fonte')
# toit à deux pans, faîtage selon Y, pignons
xm = (gx0+gx1)/2
for s in (-1, 1):
    a, b = xm, gx0-20 if s < 0 else gx1+20
    V = [(a, gy0-20, H+84), (b, gy0-20, H+6), (b, gy1+20, H+6), (a, gy1+20, H+84)]
    Q.add('zinc', V+[(px, py, pz+5) for px, py, pz in V], [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (2, 6, 7, 3), (1, 5, 6, 2), (3, 7, 4, 0)])
    for y in np.arange(gy0-12, gy1+20, 40.): Q.tube([(a, y, H+91), (b, y, H+13)], 2, 'zinc', 5)
for y in (gy0, gy1):
    Q.add('peinture_verte', [(gx0, y-3, H), (gx1, y-3, H), (xm, y-3, H+78), (gx0, y+3, H), (gx1, y+3, H), (xm, y+3, H+78)], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)])
    Q.cyl((xm, y-5 if y == gy0 else y+5, H+38), (xm, y-1 if y == gy0 else y+1, H+38), 16, 'verre_ambre', 12)
Q.tube([(xm, gy0-20, H+91), (xm, gy1+20, H+91)], 4.5, 'fer_noir', 8)
# poêle et tuyau, banquette, pupitre à cartouches
px_, py_ = 752, -200
Q.col(px_-19, px_+19, py_-19, py_+19, 0, 72); Q.rev([(17, 2), (19, 10), (19, 54), (14, 62), (16, 68), (6, 72)], (px_, py_, 0), UZ, 'fonte', 14); Q.boite(px_-19, px_-17, py_-8, py_+8, 18, 34, 'braise')
Q.tube(coudes([(px_, py_, 70), (px_, py_, 300), (px_, py_-30, 330), (px_, py_-30, 440)], 14), 6, 'tole', 9); Q.rev([(12, 0), (12, 3), (2, 12)], (px_, py_-30, 440), UZ, 'fer_noir', 10)
Q.boite(732, 788, -444+10, -360, 40, 46, 'plaque_sol'); Q.boite(734, 786, -432, -430, 2, 40, 'fer_noir'); Q.boite(734, 786, -366, -364, 2, 40, 'fer_noir'); Q.boite(780, 788, -434, -360, 46, 92, 'peinture_verte')
Q.col(732, 790, -434, -360, 0, 46)
Q.boite(620, 716, -436, -424, 2, 96, 'fonte'); Q.boite(616, 720, -440, -416, 96, 102, 'fonte'); Q.col(616, 720, -440, -416, 0, 102)
Q.fin()
# banc des leviers : trois leviers à poignée de laiton le long de la face canal, secteurs crantés et timonerie vers l'arbre des pignons
L = Lot('Leviers')
L.boite(624, 712, -414, -378, 2, 22, 'fonte', '-z'); L.cyl((624, -396, 24), (712, -396, 24), 4, 'acier_poli', 8)
for i, x in enumerate((640, 668, 696)):
    ang = (-22, 8, -4)[i]*math.pi/180
    top = V3((x, -396+math.sin(ang)*100, 24+math.cos(ang)*100))
    L.barreau((x, -396, 24), top, 4, 6, 'acier', UX); L.cyl(top, top+V3((0, math.sin(ang)*14, math.cos(ang)*14)), 4.4, 'laiton', 8)
    L.tube([(x-4, -396+34*math.sin(t), 24+34*math.cos(t)) for t in np.linspace(-.6, .6, 8)], 2., 'fonte', 5)
L.col(624, 712, -416, -376, 0, 110); L.fin()
barre('Cale_plaque', (668, -382, 12), (668, -377, 12), 4, 'fer_noir')
plaque_id((668, -377.4, 12), (0, 1, 0), [('LEVER  CALE  FEUX', 3.4)], 60, 9)
tl = Lot('Tringlerie'); tl.tube(coudes([(640, -396, 14), (600, -396, 14), (600, -480, 14), (600, -480, -18), (600, -690, -18), (600, -690, -50), (600, -724, -50)], 8), 1.8, 'acier', 5); tl.fin()
cadran(base3((581, -441, 160), (1, 0, 0), (0, 1, 0)), 13, 12, 9, 3.2, 12, animer=(.05, .4))
ancre('poste', (668, -346, 2.4), (0, -1, 0), metier='pontier'); ancre('interaction', (668, -360, 100), (0, 1, 0), action='lever_pont')
ancre('assise', (756, -400, 46), (-1, 0, 0)); ancre('porte', (gx0, (dy0+dy1)/2, 2.4), (-1, 0, 0), classe='P3', largeur=116, vers='interieur')
ancre('chemin', (gx0-60, -308, 0), id='a', liens='b'); ancre('chemin', (640, -310, 2.4), id='b', liens='a')
barre('Entrait_guerite', (gx0, -300, H+40), (gx1, -300, H+40), 4, 'fer_noir')
suspension((668, -300, H+39), chute=56, puissance=110, portee=6, groupe='atelier')
boite_livrets(pan((600, gy1+4, 0), (0, 1, 0)), 0, 125, graine=3)
panneau('rue_gueuse', (gx0-6.5, -218, 190), (-1, 0, 0), 66)
panneau('cons_essieu', (gx0-6.5, -218, 150), (-1, 0, 0), 60)
plaque_id((gx0-4, -218, 112), (-1, 0, 0), [('PONT-VII-0021', 4), ('FONDERIE', 3)], 40, 14)
applique(pan((gx0, -310, 0), (-1, 0, 0)), 0, 244, 'abat', puissance=90, portee=8, sail=30)

# ===================== 8. CIME EST : sémaphore à feux et sifflet ; CIME OUEST : réservoir d'air du sifflet
S = Lot('Semaphore')
sx = 745; S.cyl((sx, -780, 712), (sx, -780, 862), 6, 'fonte', 10); S.boite(sx-34, sx+34, -784, -776, 752, 760, 'fer_noir'); S.boite(sx-30, sx+30, -784, -776, 806, 814, 'fer_noir')
for k, (dx, z, mat) in enumerate(((-30, 776, 'signal_rouge'), (28, 830, 'lampe'))):
    S.boite(sx+dx-13, sx+dx+13, -792, -776, z-20, z+20, 'peinture_noire'); S.cyl((sx+dx, -792, z), (sx+dx, -803, z), 9.5, mat, 12, False)
    S.cyl((sx+dx, -802, z), (sx+dx, -812, z+2), 11.5, 'fer_noir', 12, False); S.cyl((sx+dx, -784, z-24), (sx+dx, -784, z-20), 3, 'fer_noir', 6)
S.boite(sx-6, sx+6, -786, -774, 776, 792, 'fonte') if False else None
S.rev([(9, 0), (9, 12), (14, 26), (15, 30)], (sx, -780, 862), UZ, 'laiton', 12); S.rev([(2, 30), (.3, 44)], (sx, -780, 862), UZ, 'laiton', 8)
S.boite(sx-3, sx+3, -812, -786, 720, 726, 'fer_noir')
for dz_, ang, mat_ in ((850, 8, 'peinture_rouge'), (790, -52, 'peinture_creme')):
    a_ = math.radians(ang); d_ = V3((-math.cos(a_), 0, math.sin(a_))); p0 = V3((sx, -786, dz_))
    S.barreau(p0, p0+d_*135, 5, 24, mat_, UZ); S.barreau(p0+d_*95, p0+d_*115, 7, 27, 'fer_noir', UZ); S.cyl(p0+V3((0, -6, 0)), p0+V3((0, 6, 0)), 9, 'laiton', 8)
S.fin()
lampe((745-30, -806, 776), 70, (1., .08, .03), 7, groupe='signal'); lampe((745+28, -806, 830), 70, (1., .66, .3), 7, groupe='signal')
vapeur((745, -780, 904), (0, 0, 1), .25, .1, 2.2, 'vapeur', .05)
S = Lot('Reservoir_air')
S.rev([(10, 0), (30, 4), (32, 14), (32, 86), (30, 96), (10, 102)], (-745, -780, 712), UZ, 'tole', 16); [S.rev([(33.5, z-3), (33.5, z+3)], (-745, -780, 712), UZ, 'fer_noir', 16) for z in (26, 60, 88)]
S.cyl((-745, -780, 812), (-745, -780, 842), 4, 'cuivre', 8); S.cyl((-745, -780, 842), (-700, -780, 842), 4, 'cuivre', 8); S.rev([(5, 0), (9, 18), (1, 26)], (-700, -780, 838), UZ, 'laiton', 10); S.fin()
# échelle de service du mât ouest
for s in (-1, 1): barre('Echelle_montant', (s*9-745, -704, 0), (s*9-745, -704, 640), 2, 'fer_noir')
L = Lot('Echelle'); [L.cyl((-754, -704, z), (-736, -704, z), 1.4, 'acier_poli', 5) for z in np.arange(30, 640, 30.)]
[L.boite(-750, -740, -722, -702, z-3, z+3, 'fer_noir') for z in (60, 250, 440, 620)]; L.fin()
ancre('interaction', (-745, -680, 100), (0, -1, 0), action='monter')

# ===================== 9. PILE DU LARGE : brique à becs, repos du tablier, verrous à crémaillère, grille du péage
P = Lot('Pile_large')
P.boite(-700, 700, -1800, -1612, FOND, -46, 'brique', '-z', col=True)
for s in (-1, 1):
    P.prisme([(s*700, -1612), (s*790, -1706), (s*700, -1800)] if s > 0 else [(s*700, -1800), (s*790, -1706), (s*700, -1612)], 214, 'brique', Matrix.Translation((0, 0, FOND)), True)
    P.prisme([(s*702, -1608), (s*798, -1706), (s*702, -1800)] if s > 0 else [(s*702, -1800), (s*798, -1706), (s*702, -1608)], 14, 'pierre', Matrix.Translation((0, 0, -50)), True)
P.boite(-706, 706, -1800, -1604, -46, -20, 'pierre', '-z'); 
for z in (-190, -110): P.boite(-704, 704, -1802, -1610, z, z+14, 'pierre', '-z')
P.boite(-700, 700, -1800, -1612, -20, -1.5, 'pierre', '-z', col=True)
x = -700.
for w in (150, 180, 130, 170, 160, 190, 140, 180, 100):
    if x >= 699: break
    x1 = min(x+w, 700); mat = 'tole_rouillee' if w == 130 else 'plaque_sol'
    P.boite(x+1.5, x1-1.5, -1798, -1614, -3, .6, mat, '-z'); P.rivets([(x+9, -1630, .6), (x1-9, -1780, .6)], UZ, 2.2, 'acier'); x = x1
for x in (-600, 600): P.boite(x-24, x+24, -1634, -1608, -104, -46, 'fonte'); P.boite(x-18, x+18, -1630, -1608, -108, -98, 'bronze')
for x in np.arange(-640, 641, 160.): P.cyl((x, -1812, FOND), (x, -1812, -70), 14, 'fonte', 10) if False else None
P.fin()
# défenses de fonte contre les péniches et guides de flottaison
for x in (-470, 0, 470):
    F_ = Lot('Voute'); n_ = 10
    pts_ = [(x-95, -240)]+[(x+95*math.cos(t), -150+70*math.sin(t)) for t in np.linspace(math.pi, 0, n_)]+[(x+95, -240)]
    F_.add('trou', [(u, -1801.5, z) for u, z in pts_], [tuple(range(len(pts_)-1, -1, -1))])
    F_.tube([(u, -1803, z) for u, z in pts_], 9, 'pierre', 6)
    for u in (-52, 0, 52): F_.cyl((x+u, -1803, -245), (x+u, -1803, -150+70*math.sin(math.acos(u/95))), 3.2, 'fer_noir', 6)
    F_.fin()
F_ = Lot('Chainage')
for x in (-235, 235): F_.boite(x-11, x+11, -1806, -1798, -176, -52, 'fer_noir'); F_.rivets([(x, -1806, z) for z in (-160, -112, -68)], (0, -1, 0), 5, 'acier')
F_.fin()
D_ = Lot('Defenses')
for x in np.arange(-620, 621, 248.):
    D_.cyl((x, -1604, FOND), (x, -1604, -56), 11, 'fonte', 10); D_.cyl((x, -1604, -60), (x, -1604, -50), 15, 'fer_noir', 10); D_.boite(x-4, x+4, -1614, -1604, -120, -108, 'fer_noir')
for x in (-690, 690): D_.tube([(x+22*math.sin(t), -1604, -100+22*math.cos(t)) for t in np.linspace(0, 6.28, 11)[:-1]], 4, 'acier', 6, True); D_.boite(x-6, x+6, -1612, -1600, -82, -66, 'fer_noir')
D_.fin()
# verrous : crémaillère à plat, pignon de 14, roue de 28 à manivelle
for s in (-1,):
    xr = s*560
    cremaillere('Verrou_cremaillere', 2., 12, 14, 8, Matrix.Translation((xr, -1630, 8)), 'acier')
    P1 = Matrix.Translation((xr-s*4, -1616, 8))
    roue('Verrou_pignon', 2., 14, 8, P1, 'bronze', trou=3)
    P2, ph2 = engrener(P1, 2., 14, 28, math.radians(-60 if s > 0 else -120))
    roue('Verrou_roue', 2., 28, 7, P2@Matrix.Rotation(ph2, 4, 'Z'), 'laiton_mat', trou=4)
    c = P2.translation
    L = Lot('Verrou_axe'); L.cyl((c.x, c.y, -2), (c.x, c.y, 40), 3.4, 'acier_poli', 10); L.cyl((c.x, c.y, 36), (c.x-s*30, c.y, 36), 2.8, 'acier', 8); L.cyl((c.x-s*28, c.y, 36), (c.x-s*28, c.y, 52), 3.4, 'laiton', 10)
    L.cyl((xr-s*4, -1616, -2), (xr-s*4, -1616, 16), 3, 'acier_poli', 8)
    for y in (-1650, -1608): L.boite(xr-45, xr+45, y-3, y+3, -1, 6, 'fonte', '-z') if y < -1630 else None
    L.boite(xr-46, xr-34, -1650, -1628, -1, 10, 'fonte'); L.boite(xr+34, xr+46, -1650, -1628, -1, 10, 'fonte'); L.fin()
    ancre('interaction', (c.x-s*28, c.y, 45), (0, 1, 0), action='verrouiller')
# grille du péage : la chaussée s'arrête là, chaîne et deux vantaux
G = Lot('Grille_large')
for x0, x1 in ((-560, -5), (5, 560)):
    for x in np.arange(x0+14, x1-6, 45.): G.cyl((x, -1765, 0), (x, -1765, 168), 2.4, 'fer_noir', 6); G.rev([(3.8, 0), (.3, 12)], (x, -1765, 168), UZ, 'fonte', 6)
    for z in (18, 100, 150): G.boite(x0, x1, -1768, -1762, z-3, z+3, 'fer_noir')
    G.barreau((x0+4, -1765, 20), (x1-4, -1765, 148), 6, 4, 'fer_noir', UY)
for x in (-575, 0, 575): G.boite(x-13, x+13, -1778, -1752, -1, 190, 'fonte'); G.boite(x-18, x+18, -1783, -1747, 190, 200, 'fonte'); G.rev([(10, 0), (12, 10), (1, 22)], (x, -1765, 200), UZ, 'laiton', 10)
G.col(-590, 590, -1778, -1752, 0, 190)
G.tube([(-40, -1757, 112), (-14, -1757, 92), (14, -1757, 92), (40, -1757, 112)], 2.8, 'acier', 6); G.boite(-11, 11, -1761, -1753, 72, 94, 'laiton')
G.fin()
plaque_id((0, -1752, 140), (0, 1, 0), [('PÉAGE 2 TH', 9)], 74, 24)
panneau('cons_essieu', (-270, -1761, 128), (0, 1, 0), 80); panneau('cons_controle', (290, -1761, 126), (0, 1, 0), 90)
for s in (-1, 1):
    L = Lot('Pylone'); x = s*672
    L.boite(x-20, x+20, -1756, -1716, 0, 14, 'fonte', '-z'); L.rev([(11, 14), (8, 36), (7, 380), (12, 386), (12, 392)], (x, -1736, 0), UZ, 'fonte', 12, False)
    for z in (120, 260): L.rev([(10, z-4), (10, z+4)], (x, -1736, 0), UZ, 'fer_noir', 12)
    L.boite(x-15, x+15, -1748, -1724, 392, 440, 'peinture_noire'); L.cyl((x, -1724, 416), (x, -1710, 416), 10, 'signal_rouge' if s < 0 else 'lampe', 12, False); L.cyl((x, -1718, 416), (x, -1702, 420), 12, 'fer_noir', 12, False)
    L.rev([(19, 437), (17, 444), (2, 462)], (x, -1736, 0), UZ, 'zinc', 10); L.tube(coudes([(x, -1736, 300), (x, -1716, 340), (x, -1724, 410)], 10), 1.4, 'cuivre', 5); L.col(x-20, x+20, -1756, -1716, 0, 392); L.fin()
lampe((-672, -1700, 416), 80, (1., .08, .03), 9, groupe='signal'); lampe((672, -1700, 416), 100, (1., .66, .3), 9, groupe='rue')
L = Lot('Falot'); L.cyl((0, -1765, 200), (0, -1765, 214), 7, 'fonte', 8); L.cyl((0, -1765, 214), (0, -1765, 232), 8, 'verre_ambre', 8); L.cyl((0, -1765, 232), (0, -1765, 238), 10, 'fer_noir', 8); L.fin(); lampe((0, -1765, 224), 110, portee=9)
ancre('file', (-40, -1690, 0), (0, -1, 0), rang=0)
# garde-corps du repos, entre tablier et grille
for s in (-1, 1): garde_corps([(s*630, -1612, 0), (s*630, -1716, 0)], h=108, pas=100, genre='tube')

# ===================== 10. FEUX DE ROUTE au seuil de la culée et usure
for s in (-1, 1):
    L = Lot('Feu_seuil'); x = s*622
    L.boite(x-14, x+14, -684, -656, 0, 8, 'fonte', '-z'); L.rev([(8, 8), (6, 24), (5, 250), (8, 256)], (x, -670, 0), UZ, 'fonte', 10, False)
    L.boite(x-14, x+14, -682, -658, 256, 310, 'peinture_noire'); 
    L.cyl((x, -658, 284), (x, -646, 284), 9.5, 'signal_rouge' if s < 0 else 'signal_rouge', 12, False); L.cyl((x, -659, 284), (x, -634, 288), 11.5, 'fer_noir', 12, False)
    L.rev([(16, 310), (14, 314), (1.5, 328)], (x, -670, 0), UZ, 'zinc', 10); L.boite(x-10, x+10, -667, -660, 120, 150, 'laiton_mat'); L.col(x-14, x+14, -684, -656, 0, 310); L.fin()
    lampe((x, -630, 284), 40, (1., .08, .03), 5, groupe='signal')
    ancre('interaction', (x, -640, 130), (0, -1, 0), action='sonner_pont')
# barrière à contrepoids, levée, au seuil ouest
L = Lot('Barriere')
L.boite(-606, -580, -690, -668, 0, 100, 'fonte'); L.cyl((-615, -679, 95), (-575, -679, 95), 6, 'acier', 10)
L.barreau((-593, -679, 95), (-560, -679, 415), 8, 8, 'peinture_rouge', UY); L.boite(-610, -582, -690, -668, 40, 90, 'tole_rouillee')
for t in (.25, .55, .85): p = V3((-593, -679, 95)).lerp(V3((-560, -679, 415)), t); L.boite(p.x-5, p.x+5, -684, -674, p.z-16, p.z+16, 'peinture_creme')
L.col(-606, -580, -690, -668, 0, 100); L.fin()
ancre('chemin', (0, -40, 0), id='c', liens='d'); ancre('chemin', (0, -700, 0), id='d', liens='c,e'); ancre('chemin', (0, -1600, 0), id='e', liens='d')

U = Lot('Usure')
def tache(x, y, a, b, mat, z=.45):
    V = []
    for i in range(9):
        t = i*2*math.pi/9; q = rg.uniform(.55, 1.25); V.append((x+a*q*math.cos(t), y+b*q*math.sin(t), z))
    U.add(mat, V, [tuple(range(9))], [(u*.01, v*.01) for u, v, w in V])
for x, y, a, b in ((-600, -250, 34, 55), (520, -620, 40, 24), (-380, -600, 30, 18), (90, -430, 46, 90), (440, -80, 40, 22), (-150, -500, 20, 70)): tache(x, y, a, b, 'bitume')
for x, y, a, b in ((-310, -300, 14, 140), (300, -360, 14, 160), (-280, -620, 30, 40), (560, -200, 26, 40)): tache(x, y, a, b, 'cendre', .45)
for x, y, a, b in ((220, -30, 60, 16), (-460, -40, 70, 18)): tache(x, y, a, b, 'vitre_sale', .45)
U.fin()
# charbon de réserve de la machine et seau, traîne au pied de l'abri
D2 = Lot('Charbon')
def morceau(x, y, z, r):
    V = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, .8), (0, 0, -.5)], float)*r*rg.uniform(.6, 1.3, (6, 1)); D2.add('charbon', V+(x, y, z), [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)])
for i in range(26): morceau(-770+rg.uniform(-18, 30), -240+rg.uniform(-28, 26), 6+rg.uniform(0, 14), rg.uniform(5, 10))
D2.rev([(12, 2), (15, 26), (16, 28)], (-556, -205, 0), UZ, 'tole_rouillee', 10, False); D2.rev([(12, 2), (.5, 2.2)], (-556, -205, 0), UZ, 'fer_noir', 10); D2.fin()
for x0, x1, y0, y1, e, g in ((-796, -700, -24, -4, 5, 1), (640, 794, -468, -450, 4, 2), (-796, -640, -190, -176, 4, 3)): depot(x0, x1, y0, y1, -.8, e, 'cendre', g)

# ===================== 11. CYCLE 'ouvre' : le pont se lève, 14 s
def pose(t):
    u = lisse01(0, 1, t); a = 60*u; r = math.radians(-a)
    tourner(fl, x=-a); tourner(tab, x=-a)
    y = -AV; dy = y*math.cos(r)-y; dz = y*math.sin(r)
    placer(bi, dy=dy, dz=dz)
    tourner(arbre, x=a*R_SEC/ZP); tourner(pa, x=-a*R_SEC/ZP*60/16)
cycle('ouvre', 14., pose, boucle=False)

exporter(dict(titre='Pont levant de la Gueuse', resume='Bascule à flèches sur la Grise : secteurs de module 20, caisse de gueuses, machine à vapeur, guérite du pontier, grille du péage', fiche='docs/ville/transports/canaux-et-aeroport.md'), taille=(1600, 1800, 0), au_sol=False, tolerer=('Graduation',))
