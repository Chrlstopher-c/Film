"""Passerelle large des Presses : 20 m, 3 m utiles, au-dessus de la chaussée lourde. Poste de contrôle de chauffe à mi-portée.
Effort : tôle -> solives -> pièces de pont -> deux poutres treillis -> sommiers des culées (x = ±800 à ±1000). La poutre nord (+Y) porte le kiosque : sa membrure monte en arc.
Énergie : Capillaire sous le tablier -> moteur à vapeur (volant visible à travers le treillis, côté -Y) -> arbre -> renvoi -> train d'engrenages sous grille -> tambours du compteur de passages.
Chaleur perdue : échappement par le tuyau du toit, purge sous le tablier. Entretien : riveurs, graisseurs, trappe du tablier, le guichetier.
Repère : X franchit la chaussée, dessus du tablier à z = 0, kiosque côté +Y, grand portique au bout -X."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from archi import _ga, _ampoule; from machines import anime, train_mural, horloge_tambours; from export import exporter
demarrer('passerelle_large', 'structure'); rg = np.random.default_rng(417); cos, sin, pi = math.cos, math.sin, math.pi
G = 'fer_noir'; V = 'peinture_verte'
XS = [-800+100*i for i in range(17)]; YG = 160.
ZB = lambda x: -14-44*(1-(x/800.)**2)                                                   # membrure basse en ventre de poisson
ZN = lambda x: 112+152*max(0., 1-((x-40)/(840 if x < 40 else 760))**2)**.9              # poutre nord : arc, sommet au-dessus du poste
ZS = lambda x: 112.                                                                     # poutre sud : membrure droite, main courante

def corn(L, a, b, w, h, mat, s):
    """cornière : aile et âme"""
    a, b = V3(a), V3(b); L.barreau(a, b, w, 1.6, mat, bouts=True); L.barreau(a+V3((0, -s*w/2+s*.9, h/2)), b+V3((0, -s*w/2+s*.9, h/2)), 1.6, h, mat, bouts=True)

# ============ 1. LES DEUX POUTRES
for s, top, nom in ((1, ZN, 'Poutre_nord'), (-1, ZS, 'Poutre_sud')):
    L = Lot(nom); y = s*YG
    P = [(x, y, ZB(x)) for x in XS]; Q = [(x, y, top(x)) for x in XS]
    for i in range(16):
        corn(L, P[i], P[i+1], 13, 7, G, s); corn(L, Q[i], Q[i+1], 13 if s > 0 else 9, -7 if s > 0 else -5, G if s > 0 else V, s)
        L.col(XS[i], XS[i+1], y-8, y+8, 0, 112)
    for i, x in enumerate(XS):
        zt = top(x); w = 12 if i in (0, 16) else (9 if i % 4 == 0 else 6.5)
        L.barreau((x, y, ZB(x)), (x, y, zt), w, w, G, haut=UY, bouts=False)
        for z, sz in ((ZB(x), 1), (zt, -1)):                                            # goussets rivés aux noeuds
            g = 15 if 0 < i < 16 else 11
            L.prisme([(x-g, z-2*sz), (x+g, z-2*sz), (x+g*.6, z+sz*11), (x, z+sz*17), (x-g*.6, z+sz*11)][::sz], 1.3, G, _ga(0, 0, y+(5.4 if s > 0 else -4.1)), True)
            L.rivets([(x+a, y+s*6.8, z+sz*b) for a, b in ((-8, 1), (0, 1), (8, 1), (-4, 8), (4, 8))], (0, s, 0), 1.3, 'acier' if i in (5, 11) else G, True)
    for i in range(16):                                                                 # diagonales tendues vers le milieu
        a, b = (i, i+1) if i < 8 else (i+1, i)
        L.barreau((XS[a], y+s*2, top(XS[a])-4), (XS[b], y+s*2, ZB(XS[b])+4), 7.5, 1.6, V if s > 0 else G, haut=UY)
        if s > 0 and top(XS[i]+50) > 190: L.barreau((XS[b], y-s*2, top(XS[b])-4), (XS[a], y-s*2, ZB(XS[a])+4), 5, 1.2, G, haut=UY)
    if s > 0:                                                                           # lisse de hauteur d'appui dans l'arc, écharpes d'arc
        L.barreau((-800, y, 112), (800, y, 112), 8, 6, V)
        for x in XS[2:15]:
            L.rivets([(x+50, y+7.2, top(x+50)-1)], (0, 1, 0), 1.6, G, True)
    # lisses et main courante de laiton
    L.tube([(-1000, y-s*9, 112), (-804, y-s*9, 112), (804, y-s*9, 112), (1000, y-s*9, 112)], 2.6, 'laiton_mat', 7, False, True)
    for x in XS[::1]: L.barreau((x, y-s*9, 110), (x, y, 108), 3, 3, G, bouts=False)
    for z in (58,): L.tube([(-1000, y-s*3, z), (1000, y-s*3, z)], 1.7, G, 5, False, True)
    L.boite(-1000, 1000, y-s*9-1.2, y-s*9+1.2, -1, 13, G, '')
    for e in (-1, 1):                                                                   # bouts : montants du garde-corps et contre-fiche d'appui
        for x in (870, 940, 996):
            L.barreau((e*x, y-s*6, -2), (e*x, y-s*6, 112), 5, 5, V, haut=UY); L.rev([(4.6, 0), (5.2, 3), (.4, 8)], (e*x, y-s*9, 113), UZ, 'laiton', 8)
        L.barreau((e*800, y-s*5, 112), (e*870, y-s*6, 14), 6, 1.6, G, haut=UY); L.barreau((e*870, y-s*5, 112), (e*940, y-s*6, 14), 6, 1.6, G, haut=UY)
    # éclisse de réparation au gel, plus neuve, et rouille sous les goussets
    i = 4 if s < 0 else 12; x0, x1 = XS[i], XS[i+1]; L.boite(x0+14, x1-20, y+s*6.6-1, y+s*6.6+1, ZB(x0)-8, ZB(x0)+2, 'tole_rouillee'); L.rivets([(x0+20+13*k, y+s*7.8, ZB(x0)-3) for k in range(5)], (0, s, 0), 1.5, 'acier', True)
    for x in (XS[2], XS[7], XS[13]): L.boite(x-9, x+5, y+s*6.9-.3, y+s*6.9+.3, ZB(x)-16, ZB(x)-2, 'tole_rouillee')
    for x0, x1 in ((-1000, -804), (804, 1000)): L.col(x0, x1, y-12, y+4, 0, 112)
    L.fin()

# ============ 2. TABLIER
L = Lot('Pieces_de_pont')
for x in XS:
    z = ZB(x); L.boite(x-3, x+3, -YG, YG, -14, -2, G, '-y+y'); L.boite(x-7, x+7, -YG, YG, -16, -13.4, G, '-y+y'); L.boite(x-5, x+5, -YG, YG, z-2, z+1, G, '-y+y') if z < -30 else None
    if int(x/100) % 2 == 0: L.rivets([(x+3.3, y, -8) for y in (-118, -60, 0, 60, 118)], (1, 0, 0), 1.4, G, True)
for y in (-96, 0, 96): L.boite(-800, 800, y-3, y+3, -10, -2, G)
for i in range(0, 16, 2):                                                               # contreventement bas en croix
    for s in (-1, 1): L.barreau((XS[i], -YG*s, ZB(XS[i])+2+s), (XS[i+2], YG*s, ZB(XS[i+2])+2+s), 6, 1.2, G)
for e in (-1, 1):                                                                       # culées : sommiers en caisson sur le plancher voisin
    for x in (812, 976):
        L.boite(e*x-12, e*x+12, -172, 172, -30, -2, 'fonte'); L.rivets([(e*x+q, y, -12) for y in np.linspace(-150, 150, 8) for q in (-12.4, 12.4) if q*e < 0], (-e, 0, 0), 2, G, True)
    for y in (-YG, YG, -52, 52): L.boite(min(e*800, e*990), max(e*800, e*990), y-6, y+6, -28, -4, G)
    for y in (-YG, YG):                                                                 # chariot de dilatation : galets d'acier sous la semelle
        L.boite(e*800-20, e*800+20, y-14, y+14, -50, -42, 'fonte'); L.boite(e*800-20, e*800+20, y-14, y+14, -34, -29, 'acier')
        for q in (-11, 0, 11): L.cyl((e*800+q, y-12, -38), (e*800+q, y+12, -38), 5.2, 'acier', 8)
L.fin()
L = Lot('Tablier'); ep = -2.2
def plaque_(x0, x1, y0, y1, mat, z=0., riv=True):
    L.boite(x0+.5, x1-.5, y0+.5, y1-.5, ep, z, mat, '-z')
    if riv: L.rivets([(x, y, z) for x in np.linspace(x0+7, x1-7, 4) for y in (y0+6, y1-6)]+[(x, (y0+y1)/2, z) for x in (x0+7, x1-7)], UZ, 1.3, 'acier', True)
for i in range(8):
    x0, x1 = -800+200*i, -600+200*i
    if i == 2:                                                                          # claire-voie au-dessus du Capillaire : la tiédeur monte
        plaque_(x0, x1, -151, -62, 'plaque_sol'); plaque_(x0, x1, 42, 151, 'plaque_sol')
        for y in np.linspace(-62, 42, 9): L.boite(x0+2, x1-2, y-.7, y+.7, -3.4, -.1, G, '-x+x-z')
        for x in np.linspace(x0+2, x1-2, 16): L.boite(x-.9, x+.9, -62, 42, -3.8, -.6, G, '-y+y-z')
    else:
        d = (-24, 36, -8, 50, 14, -40, 2, 28)[i]; plaque_(x0, x1, -151, d, 'plaque_sol', (0, -.1, 0, .2, 0, .1, 0, .15)[i]); plaque_(x0, x1, d, 151, 'plaque_sol')
for e in (-1, 1):
    plaque_(min(e*800, e*1000), max(e*800, e*1000), -151, 151, 'plaque_sol', .8)
    L.boite(min(e*796, e*808), max(e*796, e*808), -150, 150, .8, 1.5, 'acier', '-z')
for x0, x1, y0, y1 in ((-560, -500, -40, 30), (330, 420, -110, -50), (610, 650, 20, 90), (-905, -850, -100, -30)):
    L.boite(x0, x1, y0, y1, -.3, 1.1, 'tole_rouillee', '-z'); L.rivets([(x, y, 1.1) for x in (x0+5, x1-5) for y in (y0+5, y1-5)], UZ, 1.6, 'acier', True)
# trappe d'entretien à charnières et anneau, au-dessus du moteur
L.boite(128, 208, -138, -82, -.2, .9, 'fonte', '-z'); [L.boite(x-6, x+6, -142, -136, -.2, 1.4, G, '-z') for x in (142, 194)]; L.tube([(168+6*cos(a), -92+6*sin(a), 1.3) for a in np.linspace(0, 2*pi, 9)], .9, 'laiton', 5, False)
# plate de pesée devant le guichet, cadre d'acier poli
L.boite(-48, 112, -72, 42, -.2, .5, 'fonte', '-z'); [L.boite(*r, -.2, 1.2, 'acier_poli', '-z') for r in ((-52, 116, -76, -72), (-52, 116, 42, 46), (-52, -48, -72, 42), (112, 116, -72, 42))]
# larmes polies par les sabots, serrées dans l'axe
VL = []; FL = []
for x in np.arange(-792, 795, 17):
    if -400 <= x <= -196 or -55 < x < 118: continue
    for y in np.arange(-60, 51, 14):
        if rg.random() > .62-.5*(abs(y)/80)**2: continue
        a = .785 if (int(x/17)+int(y/14)) % 2 else -.785; u = V3((cos(a), sin(a), 0))*3.2; v = V3((-sin(a), cos(a), 0))*.9; c = V3((x+rg.uniform(-2, 2), y, .34)); k = len(VL); VL += [tuple(c-u), tuple(c-v), tuple(c+u), tuple(c+v)]; FL.append((k, k+1, k+2, k+3))
L.add('acier', VL, FL); L.col(-1000, 1000, -151, 151, -12, 0); L.fin()

# ============ 3. CONDUITES SOUS LE TABLIER
L = Lot('Conduites')
def ligne(y, z, r, mat, x0=-890, x1=890, lyre=None, n=8):
    P = [(x0, y, -14), (x0, y, z+r), (x0+r*1.4, y, z), ]
    if lyre is not None: P += [(lyre-34, y, z), (lyre-26, y, z-12), (lyre+26, y, z-12), (lyre+34, y, z)]
    P += [(x1-r*1.4, y, z), (x1, y, z+r), (x1, y, -14)]
    L.tube(P, r, mat, n, False, True)
ligne(-72, -78, 15, 'toile', lyre=-330, n=10); ligne(-30, -76, 6.5, 'cuivre', lyre=-330); ligne(-8, -76, 6.5, 'cuivre', lyre=-300, n=7); ligne(62, -70, 10, 'tole_rouillee', n=8); ligne(100, -52, 2.6, G, n=5)
for x in np.arange(-750, 760, 150):
    L.rev([(14.9, -3), (15.9, -3), (15.9, 3), (14.9, 3)], (x+31, -72, -78), UX, 'laiton_mat' if int(x) % 300 == 0 else G, 10, False)
    for y, z, r in ((-72, -78, 15), (-19, -76, 17), (62, -70, 10)):
        L.boite(x-2, x+2, y-r-2, y-r+.6, z, -12, G); L.boite(x-2, x+2, y+r-.6, y+r+2, z, -12, G); L.boite(x-2, x+2, y-r-2, y+r+2, z-r-3, z-r+.6, G)
for x, y, z, r in ((-520, -72, -78, 15), (420, -72, -78, 15), (-120, -30, -76, 6.5), (520, 62, -70, 10), (-600, 62, -70, 10)):
    for q in (-3.4, 1.4): L.rev([(r*1.45, q), (r*1.45, q+2.4)], (x, y, z), UX, 'fonte', 10)
    L.rivets([(x-3.6, y+r*1.2*cos(a), z+r*1.2*sin(a)) for a in np.arange(6)*pi/3], (-1, 0, 0), 1.6, G, True)
# vanne d'isolement et pot de purge
L.rev([(9, -10), (12, -4), (12, 4), (9, 10)], (-440, -30, -76), UX, 'bronze', 10); L.cyl((-440, -30, -76), (-440, -52, -88), 1.6, 'acier', 6); L.tube([(-440+9*cos(a), -52+4.5*sin(a), -88+9*sin(a)) for a in np.linspace(0, 2*pi, 11)], 1.4, 'peinture_rouge', 5)
L.rev([(3, 0), (8, 3), (8, 18), (4, 22)], (300, -30, -99), UZ, 'fonte', 9); L.cyl((300, -30, -80), (300, -30, -77), 3, 'fonte', 7)
L.fin()
vapeur((300, -30, -100), (.2, -.4, -1), .5, .12, .9, 'vapeur', .2); vapeur((-440, -52, -92), (0, 0, -1), .3, .05, .3, 'goutte', .6); vapeur((420, -88, -80), (0, -1, -.4), .6, .12, .9, 'vapeur', .1); vapeur((-300, -10, -10), (0, 0, 1), .45, .45, .4, 'vapeur')
vapeur((-700, 160, -46), (0, 0, -1), .3, .05, .3, 'goutte', .3)

# ============ 4. LE MOTEUR ET SON ARBRE (sous le tablier, volant visible côté -Y)
XM, ZM = 170., -46.
def volant_(nom, x, y, z, r, mat, v, n=6):
    L = Lot(nom); L.rev([(r-4.5, -3), (r-.6, -3), (r, -2.4), (r, 2.4), (r-.6, 3), (r-4.5, 3), (r-4.5, -3)], (x, y, z), UY, mat, 24, False)
    for k in range(n): a = 2*pi*k/n; L.barreau((x+3*cos(a), y, z+3*sin(a)), (x+(r-4)*cos(a), y, z+(r-4)*sin(a)), 3.4, 2.4, mat, haut=UY, bouts=False)
    L.rev([(6, -5), (6, 5)], (x, y, z), UY, 'bronze', 10); L.rev([(2.4, -6), (2.4, 9)], (x+r*.45, y-5, z), UY, 'acier', 7); anime(L.fin(), Matrix(), (x, y, z), (0, 1, 0), 'tourne', v, nom=nom)
volant_('Volant_moteur', XM, -138, ZM, 34, 'fonte', .8)
L = Lot('Moteur')
L.rev([(12, 0), (14, 2), (14, 46), (12, 48)], (XM+64, -138, ZM), UX, 'fonte', 12); [L.rev([(15.6, q), (15.6, q+3)], (XM+64, -138, ZM), UX, 'laiton_mat', 12) for q in (1, 44)]
L.cyl((XM+22, -138, ZM), (XM+64, -138, ZM), 2.2, 'acier_poli', 7); L.boite(XM+38, XM+46, -143, -133, ZM-5, ZM+5, 'bronze'); [L.boite(XM+22, XM+62, -141, -135, ZM+q-1, ZM+q+1, 'acier') for q in (-7, 7)]
L.boite(XM+40, XM+114, -150, -124, -20, -15, G); [L.boite(x-2, x+2, -150, -124, ZM+8, -18, G) for x in (XM+68, XM+106)]
L.tube([(XM+90, -138, ZM-12), (XM+90, -138, ZM-28), (XM+90, -72, ZM-28), (XM+90, -72, -68)], 4, 'cuivre', 7); L.tube([(XM+100, -138, ZM+12), (XM+100, -138, -18), (XM+100, 30, -18)], 4.5, 'tole_rouillee', 7)
# arbre transversal, paliers, renvoi d'angle sous le kiosque
L.cyl((XM, -142, ZM), (XM, 108, ZM), 3.4, 'acier', 8)
for y in (-112, -20, 70): L.rev([(6.5, -6), (6.5, 6)], (XM, y, ZM), UY, 'fonte', 9); L.boite(XM-4, XM+4, y-4, y+4, ZM+5, -13, 'fonte'); L.rev([(1.8, 0), (2.8, 3), (1, 6)], (XM, y-7, ZM+6), UZ, 'laiton', 6)
L.cyl((XM-22, 108, ZM), (XM-22, 108, 2), 3, 'acier', 7); L.boite(XM-32, XM+6, 96, 122, ZM-10, ZM+12, 'fonte'); L.rivets([(XM-26+9*k, 95.6, ZM+1) for k in range(4)], (0, -1, 0), 1.5, 'laiton', True)
L.fin()
vapeur((XM+90, -140, ZM-14), (0, -.5, -1), .4, .08, .7, 'vapeur', .8)

# ============ 5. LE POSTE DE CONTRÔLE (x de -60 à 160, y de 60 à 150)
KX0, KX1, KY0, KY1, H = -60., 160., 62., 150., 228.
L = Lot('Kiosque')
for x in (KX0, 68, KX1):
    for y in (KY0, KY1):
        L.boite(x-4, x+4, y-4, y+4, 0, H, G); L.rev([(8, 0), (7, 8), (5, 11)], (x, y, 0), UZ, 'fonte', 8); L.rivets([(x, y-4.3 if y < 100 else y+4.3, z) for z in np.arange(24, H, 34)], (0, -1 if y < 100 else 1, 0), 1.5, G, True)
def panneaux_(x0, x1, y, z0, z1, mats, n, sy):
    for i in range(n):
        a = x0+(x1-x0)*i/n; b = x0+(x1-x0)*(i+1)/n; m = mats[i % len(mats)]; q = .6*(i % 2)
        L.boite(a+.3, b-.3, y-1.5-q, y+1.5+q, z0, z1, m); L.rivets([(x, y+sy*(1.8+q), z) for x in (a+4, b-4) for z in (z0+5, (z0+z1)/2, z1-5)], (0, sy, 0), 1.2, 'bronze' if m != V else G, True)
panneaux_(KX0+4, 64, KY0, 0, 98, (V, V, 'tole_rouillee'), 3, -1); panneaux_(KX0+4, 64, KY0, 190, H, (V, 'tole'), 4, -1); panneaux_(72, KX1-4, KY0, 0, H, (V, 'tole', V), 2, -1); panneaux_(KX0+4, KX1-4, KY1, 0, H, ('tole', V, V, 'tole_rouillee'), 4, 1)
for x in (KX0, KX1):                                                                    # pignons
    if x == KX1:
        L.boite(x-1.5, x+1.5, KY0+4, KY1-4, 0, 120, V); L.boite(x-1.5, x+1.5, KY0+4, KY1-4, 185, H, V); L.boite(x-1.5, x+1.5, KY0+4, 86, 120, 185, 'tole'); L.boite(x-1.5, x+1.5, 126, KY1-4, 120, 185, V)
        L.rev([(20.5, -3), (24, -2), (24, 3), (20.5, 4)], (x+1.5, 106, 152), UX, 'laiton_mat', 18, False); L.rev([(21, 0), (21, .6)], (x+.5, 106, 152), UX, 'verre_ambre', 18)
        L.rivets([(x+5.8, 106+22*cos(a), 152+22*sin(a)) for a in np.arange(8)*pi/4], (1, 0, 0), 1.4, 'laiton', True)
        L.barreau((x+2, KY0+6, 6), (x+2, KY1-6, 112), 6, 1.2, G, haut=UX); L.barreau((x+2.6, KY1-6, 6), (x+2.6, KY0+6, 112), 6, 1.2, G, haut=UX)
    else:
        L.boite(x-1.5, x+1.5, KY0+4, 68, 0, H, V); L.boite(x-1.5, x+1.5, 140, KY1-4, 0, H, V); L.boite(x-1.5, x+1.5, 68, 140, 192, H, V)
        # porte close : vantail de tôle en retrait, gonds, hublot, poignée de laiton
        L.boite(x-.2, x+2.6, 68.6, 139.4, 1.5, 191, 'peinture_noire'); [L.boite(x-3, x+1, y0, y1, z0, z1, G) for y0, y1, z0, z1 in ((65, 69, 0, 196), (139, 143, 0, 196), (65, 143, 191, 196))]
        L.rev([(9, -1), (13, 0), (13, 2.4), (9.5, 3)], (x-.2, 104, 152), -UX, 'laiton', 16, False); L.rev([(9.6, 0), (9.6, .8)], (x+.2, 104, 152), -UX, ('lueur', .5), 14)
        for z in (32, 100, 165): L.boite(x-2.6, x, 116, 139, z-2.5, z+2.5, G); L.rev([(2.4, -7), (2.4, 7)], (x-2.6, 140, z), UZ, 'acier', 6)
        L.tube([(x-.5, 77, 96), (x-7, 77, 98), (x-7, 77, 116), (x-.5, 77, 118)], 1.8, 'laiton', 6, False, True); L.rivets([(x-.4, y, z) for y in (73, 135) for z in np.arange(12, 190, 30)], (-1, 0, 0), 1.3, 'bronze', True)
# guichet : cadre, meneaux de laiton, grille, tablette usée, volet relevé
for x0, x1, z0, z1 in ((-56, 64, 98, 104), (-56, 64, 184, 190), (-56, -50, 104, 184), (58, 64, 104, 184)): L.boite(x0, x1, KY0-5, KY0+2, z0, z1, 'fonte')
for x in (-22, 30): L.boite(x-1.4, x+1.4, KY0-4, KY0-1, 104, 184, 'laiton_mat')
for x in np.arange(-18, 28, 6.5): L.cyl((x, KY0-3, 128), (x, KY0-3, 184), .8, 'laiton', 5, False)
L.boite(-19, 29, KY0-4, KY0-2, 125, 129, 'laiton_mat')
L.boite(-50, -23.4, KY0-.2, KY0+.6, 104, 184, 'vitre_sale'); L.boite(31.4, 58, KY0-.2, KY0+.6, 104, 184, 'vitre_sale')
L.boite(-62, 68, 46, KY0, 99, 104, 'laiton_mat'); L.boite(-62, 68, 44.5, 46.5, 100, 105, 'laiton'); [L.barreau((x, KY0, 70), (x, 50, 98), 4, 4, G) for x in (-54, 62)]
L.boite(-20, 24, 48, 60, 104, 104.6, 'acier_poli'); L.boite(-6, 10, 50, 55, 104.6, 106, G)        # creux poli où l'on pose son livret, fente
L.prisme([(-52, 0), (-23, 0), (-23, 36), (-52, 36)], 1.6, 'tole', base3((0, KY0-7, 186), UX, V3((0, -.72, .7))), True)
L.col(KX0-3, KX1+2, KY0-3, KY1+3, 0, H); L.col(-62, 68, 44, KY0, 92, 106)
# intérieur visible : fond noir, casiers à cartouches, lampe basse
L.boite(-56, 64, 118, 120, 104, 184, 'peinture_creme'); [L.boite(x, x+14, 112, 118, z, z+9, 'laiton_mat' if (x+z) % 3 else 'tole') for x in (-48, -30, -12, 20, 38) for z in (150, 164)]
L.rev([(5, 0), (9, 8), (8, 14), (2, 17)], (38, 96, 150), UZ, 'peinture_verte', 10); _ampoule(L, (38, 96, 148), -UZ, 2.6); L.cyl((38, 96, 167), (38, 96, 190), .7, G, 5)
L.boite(-30, 30, 94, 118, 92, 96, 'fonte'); L.boite(-20, -4, 98, 108, 96, 102, 'peinture_rouge'); L.cyl((12, 104, 96), (12, 104, 120), 3, 'laiton', 8)
# toit en appentis débordant, tôles à joints, lambrequin découpé
def toit(x0, x1, y0, z0, y1, z1, mat):
    L.add(mat, [(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1), (x0, y0, z0+3), (x1, y0, z0+3), (x1, y1, z1+3), (x0, y1, z1+3)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)])
for i, m in enumerate(('zinc', 'zinc', 'tole', 'zinc', 'tole_rouillee', 'zinc')):
    a = KX0-14+i*41.5; toit(a, a+41, 34, 252, 160, 232+(i % 2)*.6, m); L.tube([(a, 34, 255.5), (a, 160, 235.5)], 2, 'zinc', 5, False, True)
for x in np.arange(KX0-14, KX1+28, 14): L.prisme([(x+1, 0), (x+13, 0), (x+13, -8), (x+7, -15), (x+1, -8)], 1.2, 'peinture_rouge', _ga(0, 252, 34.6), True)
L.boite(KX0-14, KX1+32, 30, 36, 250, 256, G); L.boite(KX0-4, KX1+4, KY0-4, KY0+4, H, H+18, V); L.boite(KX0-4, KX1+4, KY1-4, KY1+4, H-2, H+6, G)
for x in (KX0, 68, KX1): L.barreau((x, KY0-3, H-30), (x, 38, 248), 4, 4, G, haut=UX)
# guette vitrée sur le toit : le veilleur compte les corps sur la chaussée
TX, TY = 14., 104.
L.rev([(30, 236), (33, 246), (31, 254), (27, 256)], (TX, TY, 0), UZ, V, 8, False)
for k in range(8):
    a = 2*pi*k/8+pi/8; L.cyl((TX+27*cos(a), TY+27*sin(a), 254), (TX+27*cos(a), TY+27*sin(a), 296), 1.8, G, 5, False)
L.rev([(25, 256), (25, 294)], (TX, TY, 0), UZ, 'verre_ambre', 8, False); L.rev([(26.5, 273), (26.5, 276)], (TX, TY, 0), UZ, 'laiton', 8, False)
L.rev([(33, 294), (36, 296), (33, 298), (26, 303), (18, 311), (9, 316), (3, 317)], (TX, TY, 0), UZ, 'cuivre', 16, False); L.rev([(36, 296), (26, 296)], (TX, TY, 0), UZ, G, 16, False)
L.rev([(3, 317), (6, 320), (1.5, 324), (.5, 330)], (TX, TY, 0), UZ, 'laiton_mat', 8, False); _ampoule(L, (TX, TY, 280), -UZ, 3.2); L.cyl((TX, TY, 280), (TX, TY, 314), .7, G, 4, False)
# tuyau de poêle : échappement du moteur
L.tube([(XM-70, 130, H), (XM-70, 130, 248), (-40, 130, 268), (-40, 130, 306)], 7.5, 'tole', 9, False, True); L.tube([(XM+100-170, 130, -18), (30, 130, -18)], 4.5, 'tole_rouillee', 6)
for z in (268, 296): L.rev([(8.8, 0), (8.8, 4)], (-40, 130, z), UZ, G, 9, False)
L.rev([(15, 0), (9, 7), (2, 11)], (-40, 130, 309), UZ, 'tole_rouillee', 10); [L.cyl((-40+q, 130, 304), (-40+q, 130, 310), 1, G, 4) for q in (-8, 8)]
# mât de signal : fût, haubans, fanal rouge, palette de sémaphore
XF = 132.
L.cyl((XF, 112, 236), (XF, 112, 322), 4.2, G, 8, True, 2.8); L.rev([(11, 0), (8, 6), (5, 9)], (XF, 112, 236), UZ, 'fonte', 8)
for p in ((KX0+20, 148, 236), (KX1, 46, 248)): L.cyl((XF, 112, 298), p, .7, 'acier', 4, False)
L.rev([(7, 0), (7, 3)], (XF, 112, 300), UZ, 'laiton', 10); L.rev([(5.6, 0), (5.6, 13)], (XF, 112, 303), UZ, ('signal_rouge', 2.5), 10); L.rev([(8, 0), (3, 6), (.4, 10)], (XF, 112, 316), UZ, 'cuivre', 10)
for a in np.arange(4)*pi/2+.4: L.cyl((XF+7*cos(a), 112+7*sin(a), 303), (XF+7*cos(a), 112+7*sin(a), 316), .8, G, 4)
L.cyl((XF-14, 112, 284), (XF+2, 112, 284), 1.8, 'acier', 6)
L.fin()
L = Lot('Palette'); L.boite(XF-64, XF-12, 108, 111, 276, 292, 'peinture_rouge'); L.boite(XF-54, XF-44, 107.4, 111.6, 276, 292, 'email_blanc'); L.boite(XF-12, XF+6, 109, 111, 281, 287, G); L.rev([(8, 0), (8, 3)], (XF-58, 108.6, 284), -UY, 'laiton_mat', 10); anime(L.fin(), Matrix(), (XF-4, 110, 284), (0, 1, 0), 'bat', .12, .35, nom='semaphore')
lampe((XF, 108, 309), 45, (1., .16, .08), 8, groupe='signal'); lampe((TX, TY, 270), 40, portee=7, groupe='signal'); lampe((38, 92, 142), 40, portee=5, groupe='logis'); lampe((0, 40, 232), 90, portee=9, d=(0, -.25, -1), angle=150)
L = Lot('Lampe_auvent'); L.cyl((0, 56, 240), (0, 40, 238), 1.4, G, 5); L.rev([(17, 0), (12, 7), (4, 12)], (0, 40, 228), UZ, 'email_blanc', 12, False); _ampoule(L, (0, 40, 236), -UZ, 3.6); L.fin()
# chapeau tournant de la cheminée d'air du poste
L = Lot('Aspirateur'); L.rev([(10, 0), (13, 5), (13, 9), (8, 14), (1, 16)], (84, 120, 249), UZ, 'cuivre', 12); [L.barreau((84, 120, 254), (84+19*cos(a), 120+19*sin(a), 259), 9, 1, 'laiton_mat') for a in np.arange(5)*2*pi/5]; anime(L.fin(), Matrix(), (84, 120, 250), (0, 0, 1), 'tourne', .5, nom='aspirateur')
L = Lot('Col_aspirateur'); L.cyl((84, 120, 236), (84, 120, 250), 6, G, 8); L.fin()
vapeur((-40, 130, 318), (.3, -.1, 1), .9, .2, 1., 'fumee'); vapeur((84, 120, 268), (0, 0, 1), .35, .2, .5, 'vapeur', .35)

# ---- mécanique du compteur sur la face du poste, tambours, peson
M = pan((0, KY0-2, 0))
train_mural(M, 112, 66, dents=(14, 26, 16, 24), angles=(35., -40., 30.), tours=.3, m=.8, marge=8)
horloge_tambours(M, 112, 150, valeur=4170, rangs=4, r=10., l=9., tours=.08, sail=9., puissance=18.)
cadran(base3((14, KY0-2.2, 210), UX, V3((0, -1, 0))), 15, 800, 600, 215, 32, (.05, .8))
L = Lot('Tringlerie'); L.boite(12, 16, KY0-6, KY0-2, 186, 196, G); L.tube([(XM-22, KY0-6, 66), (XM-22, KY0-6, 0)], 1.6, 'acier', 6, False, True); L.tube([(112, KY0-6, 40), (112, KY0-6, 8), (40, KY0-6, 8), (40, KY0-6, 1)], 1.3, 'acier', 5, False, True); [L.boite(x-3, x+3, KY0-8, KY0-1, z-2, z+2, 'bronze') for x, z in ((XM-22, 30), (76, 8))]; L.fin()

# ============ 6. LA BARRIÈRE À CONTREPOIDS
PV = (-74., 40., 106.)
L = Lot('Poteau_barriere'); L.boite(-80, -68, 34, 46, 0, 100, V); L.rev([(12, 0), (10, 5), (7, 8)], (-74, 40, 0), UZ, 'fonte', 8); L.rivets([(-74, 33.6, z) for z in (20, 48, 76)], (0, -1, 0), 1.6, G, True); [L.boite(x-1.5, x+1.5, 34, 46, 98, 114, 'fonte') for x in (-79.5, -68.5)]; L.cyl((-83, 40, 106), (-65, 40, 106), 2.6, 'acier', 8)
# levier à main et secteur à crans
L.tube([(-66, 40, 62), (-64, 24, 92), (-64, 18, 108)], 1.8, 'acier', 6, False, True); L.rev([(3, 0), (3.6, 9), (1, 12)], (-64, 18, 106), V3((0, -.35, 1)), 'laiton', 8); L.tube([(-66.5, 40+26*sin(a), 62+26*cos(a)) for a in np.linspace(-1.1, .4, 8)], 1.1, G, 4); L.col(-82, -64, 30, 50, 0, 115); L.fin()
B = pivot('barriere', PV, axe=V3((1, 0, 0))); D = V3((0, -cos(1.27), sin(1.27)))
with pris(B):
    L = Lot('Lisse_barriere'); P0 = V3(PV)
    for i in range(7): L.barreau(P0+D*(2+i*29), P0+D*(31+i*29), 3.2, 7.5-i*.55, 'peinture_rouge' if i % 2 == 0 else 'email_blanc', haut=D.cross(UX))
    L.cyl(P0-D*4, P0-D*26, 2.2, 'acier', 7); L.rev([(9, -8), (11, -5), (11, 5), (9, 8)], P0-D*24, UX, 'fonte', 12); L.rev([(6, 0), (6, 3)], P0+D*205, UX, 'laiton', 8); L.rev([(5.5, -4), (5.5, 4)], P0, UX, 'bronze', 10); L.fin()
def pose(t):
    f = min(1., max(0., min(t-.1, .9-t)/.2)); tourner(B, z=74*f*f*(3-2*f))
cycle('travail', 9., pose)

# ============ 7. LES DEUX PORTIQUES DE BOUT
L = Lot('Portique_ouest'); X = -904.
for s in (-1, 1):
    y = s*166; L.boite(X-7, X+7, y-7, y+7, -4, 262, V); L.rev([(13, 0), (12, 14), (8, 20)], (X, y, 0), UZ, 'fonte', 8); L.rev([(8, 0), (11, 5), (6, 14), (8, 18), (.4, 27)], (X, y, 262), UZ, 'laiton_mat', 8); L.rivets([(x, y-s*7.4, z) for x in (X-3.5, X+3.5) for z in np.arange(34, 250, 30)], (0, -s, 0), 1.5, G, True)
    L.tube([(X, y-s*(6+42*(1-cos(a))), 190+58*sin(a)) for a in np.linspace(0, pi/2, 8)], 3, G, 6); L.tube([(X, y-s*(20+9*cos(a)), 230+9*sin(a)) for a in np.linspace(0, 2*pi, 11)], 1.4, V, 4)
    L.col(X-9, X+9, y-9, y+9, 0, 262)
L.boite(X-4, X+4, -160, 160, 246, 258, G); L.tube([(X, y, 260+30*(1-(y/160)**2)) for y in np.linspace(-160, 160, 13)], 3.6, V, 7, False, True)
for y in (-105, -52, 0, 52, 105): L.cyl((X, y, 258), (X, y, 260+30*(1-(y/160)**2)), 1.6, G, 5, False)
[L.cyl((X, y, 246), (X, y, 228), .8, 'acier', 4, False) for y in (-32, 32)]
L.boite(X-2, X+2, -40, 40, 206, 228, 'tole')
for s in (-1, 1):
    L.add('zinc', [(X-34, s*178, 270), (X+34, s*178, 270), (X+34, 0, 300), (X-34, 0, 300), (X-34, s*178, 273), (X+34, s*178, 273), (X+34, 0, 303), (X-34, 0, 303)], [(0, 1, 2, 3)[::s], (7, 6, 5, 4)[::s], (4, 5, 1, 0)[::s], (5, 6, 2, 1)[::s], (7, 4, 0, 3)[::s], (6, 7, 3, 2)[::s]])
    for x in (X-31, X+31):
        L.barreau((x, s*174, 269), (x, 0, 298), 3.5, 3.5, G, haut=UX); L.barreau((X, s*166, 240), (x, s*166, 268), 4, 4, G, haut=UY)
L.tube([(X-34, 0, 304), (X+34, 0, 304)], 2.6, 'laiton_mat', 6, False, True)
for x in (X-34, X+34): L.rev([(2.6, 0), (5, 4), (.4, 14)], (x, 0, 303), UZ, 'cuivre', 7)
L.fin()
for n, x in ((-1, X-2.6), (1, X+2.6)): panneau('cons_controle', (x, 0, 217), (n, 0, 0), 68)
lanterne((X, 105, 276), 14, 75, 9)
L = Lot('Portique_est'); X = 906.
for s in (-1, 1):
    y = s*166; L.boite(X-6, X+6, y-6, y+6, -4, 176, V); L.rev([(11, 0), (10, 10), (7, 16)], (X, y, 0), UZ, 'fonte', 8); L.rev([(8, 0), (6, 6), (9, 10), (.4, 16)], (X, y, 176), UZ, 'fonte', 8); L.col(X-8, X+8, y-8, y+8, 0, 190)
L.tube([(X, -166, 188), (X, -166, 216), (X, -150, 224)], 2.4, G, 6)
L.boite(X-3, X+3, 148, 170, 140, 168, 'fonte'); L.tube([(X, 152, 150), (X-14, 140, 150)], 1.5, G, 5); L.fin()
lanterne((X, -150, 223), 6, 60, 8)
panneau('cons_plancher', (X-7, 166, 130), (-1, 0, 0), 30); panneau('cons_plancher', (-X+8, -166, 130), (1, 0, 0), 30)

# ---- portique ouest : cloche d'appel, conduite de lampe, manomètre
L = Lot('Cloche_et_conduite'); X = -904.
L.tube([(X+8.4, -166, -10), (X+8.4, -166, 236), (X+2, -166, 252), (X+2, -20, 252)], 2.2, 'cuivre', 6, False, True)
for z in (30, 96, 168, 222): L.boite(X+5, X+11.5, -169.5, -162.5, z-1.5, z+1.5, 'laiton_mat')
L.rev([(12, -16), (9.5, -13), (8, -4), (4, 1), (1.6, 3)], (X, -80, 243), UZ, 'bronze', 12, False); L.cyl((X, -80, 244), (X, -80, 248), 1.6, G, 5); L.cyl((X, -80, 228), (X, -80, 243), .6, G, 4); L.rev([(2.6, -2), (2.6, 2)], (X, -80, 227), UZ, G, 7)
L.tube([(X-4, -80, 232), (X-7, -108, 214), (X-8, -152, 180), (X-8, -160, 120)], .7, G, 4, False, True); L.tube([(X-8+5*cos(a), -160, 112+8*sin(a)) for a in np.linspace(0, 2*pi, 9)], 1, 'laiton', 5)
L.boite(X-14, X-7, -172, -160, 126, 130, G); L.fin()
cadran(base3((X+7, 166, 150), UY, UX), 10, 16, 12, 7, 20, (.04, 1.1)); vapeur((X+8.4, -166, 238), (1, -.3, .2), .25, .06, .4, 'vapeur', .15)
# ---- portique est : treuil de la barrière d'incendie, chaîne et tambour
L = Lot('Treuil'); X = 906.
L.boite(X-9, X+9, -178, -160, 62, 92, 'fonte'); L.rivets([(X+x, -178.4, z) for x in (-6, 6) for z in (66, 88)], (0, -1, 0), 1.3, 'laiton', True)
L.cyl((X-16, -171, 78), (X+16, -171, 78), 7, 'bronze', 10); [L.rev([(10, -1.2), (10, 1.2)], (X+q, -171, 78), UX, G, 12) for q in (-15, 15)]
L.tube([(X+19, -171, 78), (X+19, -171, 96), (X+28, -171, 96)], 1.8, 'acier', 6, False, True); L.cyl((X+28, -171, 93), (X+28, -171, 105), 2.4, 'laiton', 7); L.cyl((X+14, -171, 78), (X+19.5, -171, 78), 2.2, 'acier', 6)
L.tube([(X-6, -171, 85), (X-6, -169, 178)], .9, G, 4, False, True); L.fin()
# ---- câble 110 V sur isolateurs le long de l'arc et lanternes suspendues sous la membrure
L = Lot('Cable')
pts = [(x, 169, ZN(x)-3) for x in XS[1:16]]
L.tube([(-800, 169, 108)]+pts+[(800, 169, 108)], 1.1, G, 4, False, True)
for x, y, z in pts: L.rev([(2.6, -2), (3.4, 0), (2, 3)], (x, 167.5, z), UZ, 'porcelaine', 6); L.boite(x-1.2, x+1.2, 164, 169, z-1.2, z+1.2, G)
L.fin()
for x, ch in ((-380, 12), (500, 16)):
    L = Lot('Potence_lanterne'); z = ZN(x)-6; L.tube([(x, 160, z), (x, 138, z+4), (x, 128, z-6)], 1.8, G, 5, False, True); L.fin(); lanterne((x, 128, z-6), ch, 55, 7, (1., .62, .26))
# gouttière de cuivre sous la membrure sud, crochets, goutte
L = Lot('Gouttiere'); P_ = [(x, -170, ZB(x)-9) for x in XS]
L.tube(P_, 3.6, 'cuivre', 6, False, True); [L.boite(x-1.2, x+1.2, -171, -163, ZB(x)-7, ZB(x)-3, G) for x in XS]
L.tube([(-800, -170, -23), (-800, -170, -90)], 3, 'cuivre', 6, False, True); L.fin()
vapeur((-800, -170, -92), (0, 0, -1), .4, .05, .3, 'goutte', .7)

# ============ 8. CE QU'ON LIT, CE QU'ON TOUCHE, CE QUI S'ACCUMULE
affiche(M, -28, 26, 'aff_livret_perdu', 40); affiche(M, 34, 30, 'aff_jour', 46, graine=2); plaque_id((110, KY0-1.7, 104), (0, -1, 0), [('POSTE DE CHAUFFE', 3.2), ('PC-4-0057', 3.6)], 36, 14)
def plaque_sur(id, x, y, z, l, sy, h):
    L = Lot('Support_plaque'); L.boite(x-l/2-3, x+l/2+3, min(y, y-sy*12), max(y, y-sy*12), z-h/2-3, z+h/2+3, G); L.rivets([(x+q*(l/2), y, z+r*h/2) for q in (-1, 1) for r in (-1, 1)], (0, sy, 0), 1.3, 'laiton', True); L.fin(); panneau(id, (x, y+sy*.6, z), (0, sy, 0), l)
plaque_sur('cons_plancher', -300, -169.5, 62, 30, -1, 15); plaque_sur('aff_quarante', -500, -168, 56, 72, -1, 48); plaque_sur('prop_capillaire', 150, -170, -2, 34, -1, 20); plaque_sur('cons_conduite_nuit', -200, -91, -78, 40, -1, 24); plaque_sur('cons_plancher', 420, 154, 62, 30, -1, 15); plaque_sur('graf_tient', -420, 156, 60, 38, -1, 20)
# banc d'appui contre la poutre nord, sous l'arc : deux creux polis
L = Lot('Banc'); L.boite(-372, -222, 108, 150, 44, 49, 'fonte'); [L.boite(x-3, x+3, 112, 146, 0, 44, G) for x in (-362, -232)]; [L.boite(x-24, x+24, 111, 140, 49, 49.6, 'acier_poli') for x in (-334, -262)]; L.boite(-372, -222, 144, 150, 68, 84, V); [L.boite(x-2, x+2, 144, 149, 47, 70, G) for x in (-362, -232)]; L.col(-372, -222, 108, 150, 0, 49); L.fin()
# coffre à gueuses de tarage et burette oubliée
L = Lot('Coffre'); L.boite(236, 318, 112, 150, 0, 42, 'tole_rouillee'); L.boite(234, 320, 110, 151, 42, 47, G); [L.boite(x-2, x+2, 110, 151, 0, 43, G) for x in (246, 308)]; L.boite(270, 284, 108.6, 112, 28, 40, 'laiton')
for k, x in enumerate((332, 356)): L.rev([(10, 0), (11, 4), (10, 18), (4, 20), (2.5, 24)], (x, 132+k*5, 0), UZ, 'fonte', 9)
L.rev([(5, 0), (5.6, 12), (2, 17), (1, 22)], (270, 128, 47), UZ, 'cuivre', 9); L.tube([(270, 128, 62), (262, 126, 70)], .7, 'laiton', 5); L.col(236, 364, 108, 151, 0, 47); L.fin()
depot(240, 310, 118, 146, 47, 2, 'cendre', 4); depot(-780, -640, 128, 150, .2, 3.5, 'cendre', 5); depot(600, 790, -150, -130, .2, 3, 'cendre', 6); depot(-996, -920, 100, 148, 1, 4, 'cendre', 7); depot(876, 990, -148, -104, 1, 3, 'cendre', 8)
rapiecage(pan((0, KY1+2.5, 0), (0, 1, 0)), -40, 40, 60, 70, graine=2)

# ============ 9. ANCRES
for i, (x, l) in enumerate(((-990, 'b'), (-500, 'a,c'), (20, 'b,d'), (500, 'c,e'), (990, 'd'))): ancre('chemin', (x, -30, 0), (0, 0, 1), UY, id='abcde'[i], liens=l, charge=600)
ancre('poste', (0, 100, 0), (0, -1, 0), metier='guichetier'); ancre('interaction', (0, 30, 0), (0, 1, 0), action='pointer_livret'); ancre('interaction', (112, 30, 0), (0, 1, 0), action='graisser_compteur'); ancre('interaction', (-64, 8, 0), (0, 1, 0), action='lever_barriere')
for r in range(3): ancre('file', (-112-78*r, 10, 0), (1, 0, 0), rang=r)
ancre('porte', (KX0, 104, 0), (-1, 0, 0), classe='P2', largeur=70, vers='interieur')
ancre('assise', (-334, 122, 49), (0, -1, 0)); ancre('assise', (-262, 122, 49), (0, -1, 0))
ancre('accroche', (-600, -160, 112), (0, -1, 0), sorte='lanterne'); ancre('accroche', (500, -160, 112), (0, -1, 0), sorte='affiche')
if os.environ.get('COMPTE'):
    c = {}
    for o in bpy.data.objects:
        if o.type == 'MESH': k = o.name.split('.')[0]; c[k] = c.get(k, 0)+sum(len(p.vertices)-2 for p in o.data.polygons)
    print(sum(c.values()), sorted(c.items(), key=lambda q: -q[1])[:25])
exporter(dict(titre='Passerelle large des Presses', resume='Treillis de 20 m au-dessus de la chaussée lourde, poste de contrôle de chauffe à mi-portée', fiche='docs/ville/architecture/structures-et-passerelles.md'), au_sol=False, taille=(2000, 360, 420), tolerer=('Graduation',))
