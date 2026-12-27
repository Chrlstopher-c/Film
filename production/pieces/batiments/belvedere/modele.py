"""Belvédère des Presses : la place haute de l'îlot nord-est (58 x 23,2 m, plancher à z = 0, posée à 25,2 m par le jeu).
Bord -Y (rue des Chandeliers) et bord -X (chaussée) : garde-corps de fonte et longues-vues à jetons. Bord +X : rang de conduites. Bord +Y : couvre-joint vers les planchers.
Le sommet : la Vigie des sept fumées (14 m, un bras à disque par cheminée), sa machine à volant qui prend la Veine à la colonne.
Trois corps encore : la Grande Lunette (tambour à l'angle sud-ouest), le kiosque à huile à dôme de cuivre, la colonne de détente qui chauffe les bancs, le préau de zinc.
Vapeur : Veine montante sous le plancher -> colonne de détente (soupape, manomètres) -> bancs à Veine -> retour de condensat -> grilles et bac sous le plancher.
Effort : tôle -> solives -> poutres maîtresses en I (pas de 600) -> poutres de rive -> piliers de l'îlot. Eau : pente vers les chéneaux, descentes aux angles."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from archi import _ampoule; from machines import anime, train_mural, horloge_tambours, machine_a_volant, _roue_dentee; from export import exporter
demarrer('belvedere', 'structure'); pi, cos, sin = math.pi, math.cos, math.sin; rg = np.random.default_rng(25)
XW, XE, YS, YN = -2900., 2900., 0., 2320.
G = 'fer_noir'; V = 'peinture_verte'; R_ = 'tole_rouillee'; LM = 'laiton_mat'
def pol(r, a, z=0., c=(0, 0)): return (c[0]+r*cos(a), c[1]+r*sin(a), z)

# =============================================== 1. LE PLANCHER
# cellules de 2 m : pavés de laitier sur la promenade, tôles larmées ailleurs, cinq grilles d'où monte la lumière du bas
CX = lambda i: XW+200*i
RY = lambda j: (200*j, min(200*j+200, YN))
GRILLES = [((6, 7), 2), ((9, 10), 7), ((16, 17), 8), ((22, 23), 2), ((25,), 7)]
trous = {(i, j) for I, j in GRILLES for i in I}
P = Lot('Paves'); T = Lot('Toles'); R = Lot('Rivets_sol'); U = Lot('Sous_face')
for i in range(29):
    for j in range(12):
        if (i, j) in trous: continue
        x0, x1 = CX(i), CX(i+1); y0, y1 = RY(j)
        bas = -1.5 if (x1 <= -2700 and 1340 <= y0 <= 1700) or (x0 < 200 and x1 > 0 and y1 <= 200) or (x0 < 2400 and x1 > 2200 and y1 <= 200) else 0.
        U.add(('tole', .9), [(x0, y0, -5), (x1, y0, -5), (x1, y1, -5), (x0, y1, -5)], [(3, 2, 1, 0)])
        paves = (j < 2) or (j == 2 and i in (0, 1, 2, 12, 13, 27, 28)) or (i in (13, 14) and j < 11)   # la promenade et l'allée du carrefour
        if paves and bas == 0.:
            T.boite(x0, x1, y0, y1, -5, -3.4, ('cendre', .5), '-z-x+x-y+y')          # lit de mortier
            y = y0; k = 0
            while y < y1-4:
                h = min(66., y1-y); x = x0+(k % 2)*16
                if x > x0: P.boite(x0+1, x-1, y+1, y+h-1, -4, -.6, 'pave', '-z')
                while x < x1-6:
                    w = min(float(rg.choice([80., 100., 132.])), x1-x)
                    dz = float(rg.uniform(-.5, .4)); m = 'pave' if rg.random() > .05 else ('pierre' if rg.random() < .6 else 'fonte')
                    P.boite(x+1.1, x+w-1.1, y+1.1, y+h-1.1, -4, dz, m, '-z'); x += w
                y += h; k += 1
                if y1-y < 12: break
        else:
            m = [('plaque_sol', .15), ('plaque_sol', .5), ('plaque_sol', .3), ('fonte', .3), ('plaque_sol', .75), ('tole', .4)][int(rg.integers(6))]
            z = bas + float(rg.uniform(.05, .35))
            cut = [(x0+1.2, x1-1.2, y0+1.2, y1-1.2)]
            if rg.random() < .35: c = x0+float(rg.integers(60, 140)); cut = [(x0+1.2, c-1, y0+1.2, y1-1.2), (c+1, x1-1.2, y0+1.2, y1-1.2)]
            for a, b, c, d in cut:
                T.add(m, [(a, c, z), (b, c, z), (b, d, z), (a, d, z)], [(0, 1, 2, 3)], [(a*.01, c*.01), (b*.01, c*.01), (b*.01, d*.01), (a*.01, d*.01)])
                if rg.random() < .5: R.rivets([(a+7, c+7, z)], (0, 0, 1), 2.2, 'acier', True)
            T.boite(x0, x1, y0, y1, -5, bas, ('tole_rouillee', .8), '-z-x+x-y+y')
# rustines rapportées (réparations) et témoins de laiton sur les fissures
for x, y, a, b in ((-1850, 1150, 90, 60), (-280, 1180, 70, 110), (700, 260, 60, 45), (1980, 1700, 120, 70), (-2400, 1800, 80, 80), (2500, 900, 70, 90)):
    T.boite(x-a/2, x+a/2, y-b/2, y+b/2, -1, 1.1, R_, '-z'); R.couture((x-a/2+6, y-b/2+6, 1.1), (x+a/2-6, y-b/2+6, 1.1), 16, 1.6, 'acier', UZ, True); R.couture((x-a/2+6, y+b/2-6, 1.1), (x+a/2-6, y+b/2-6, 1.1), 16, 1.6, 'acier', UZ, True)
for x, y, a in ((-600, 780, .4), (940, 1960, -.7), (-2050, 1420, 1.3)):
    T.barreau((x, y, .4), (x+46*cos(a), y+46*sin(a), .4), 2.2, 1., 'encre'); T.barreau((x+20*cos(a)-9*sin(a), y+20*sin(a)+9*cos(a), .7), (x+20*cos(a)+9*sin(a), y+20*sin(a)-9*cos(a), .7), 7, 1.4, LM); R.rivets([(x+20*cos(a)-7*sin(a), y+20*sin(a)+7*cos(a), 1.4), (x+20*cos(a)+7*sin(a), y+20*sin(a)-7*cos(a), 1.4)], UZ, 1.2, LM)
# rigole de ruissellement devant la rive sud, et ses avaloirs
T.boite(XW+60, -100, 128, 140, -3.5, -.9, ('fonte', .9), '-z'); T.boite(300, 2100, 128, 140, -3.5, -.9, ('fonte', .9), '-z')
for x in range(-2760, 2120, 480):
    if -100 < x < 300: continue
    [T.boite(x+6*k, x+6*k+2.6, 124, 144, -.8, .3, G, '-z') for k in range(6)]
P.fin(); T.fin(); R.fin(); U.fin()

# ---------- grilles de lumière : cadre, barreaux, puits, ampoules sous la grille
def grille(I, j, k):
    x0, x1 = CX(I[0]), CX(I[-1]+1); y0, y1 = RY(j); L = Lot('Grille_%d' % k)
    a, b, c, d = x0+14, x1-14, y0+14, y1-14
    for q in ((x0-2, x1+2, y0-2, c), (x0-2, x1+2, d, y1+2), (x0-2, a, c, d), (b, x1+2, c, d)): L.boite(*q, -3, .6, 'fonte', '-z')
    for x in np.arange(a+6, b, 12.5): L.boite(x-1.5, x+1.5, c, d, -4, -.2, G if rg.random() > .06 else R_, '-y+y')
    for y in np.arange(c+50, d-10, 80): L.boite(a, b, y-2, y+2, -5.5, -3, G, '-x+x')
    for q in ((a-1.5, a, c, d), (b, b+1.5, c, d), (a, b, c-1.5, c), (a, b, d, d+1.5)): L.boite(*q, -52, -3, ('brique', .9), '-z+z')
    L.add(('lueur', .5), [(a-.8, c-.8, -50), (b+.8, c-.8, -50), (b+.8, d+.8, -50), (a-.8, d+.8, -50)], [(0, 1, 2, 3)])
    L.boite(a-2, b+2, c-2, d+2, -54, -51.5, ('tole', .8), '+z'); L.rivets([(u, v, -54) for u in (a+8, (a+b)/2, b-8) for v in (c+8, d-8)], (0, 0, -1), 2.4, 'fer_noir', True)
    for x in (x0+(x1-x0)*.3, x0+(x1-x0)*.7):
        L.rev([(9, -46), (9, -38), (5, -36)], (x, (y0+y1)/2, 0), UZ, 'fonte', 8); _ampoule(L, (x, (y0+y1)/2, -38), UZ, 5.5)
    for x, y in ((a+6, c+6), (b-6, c+6), (a+6, d-6), (b-6, d-6)): L.boulon((x-9, y-9, .6), UZ, 3, 'acier')
    L.fin(); lampe(((x0+x1)/2, (y0+y1)/2, -14), 170, (1., .58, .22), 6, groupe='atelier')
    if k in (0, 3): vapeur(((x0+x1)/2+30, (y0+y1)/2, -2), (0, 0, 1), .5, .5, .35, 'vapeur', .12)
for k, (I, j) in enumerate(GRILLES): grille(I, j, k)
boite_col((0, YN/2, -8), (XE-XW, YN, 16))

# =============================================== 2. LE DESSOUS (vu de la rue)
S = Lot('Charpente'); Rv = Lot('Rivets_dessous')
def i_x(x0, x1, y, z0, z1, w=14, m=G):
    S.boite(x0, x1, y-w/2, y+w/2, z0, z0+2.4, m); S.boite(x0, x1, y-w/2, y+w/2, z1-2.4, z1, m, '+z'); S.boite(x0, x1, y-1.2, y+1.2, z0+2.4, z1-2.4, m, '-z+z-x+x')
def i_y(y0, y1, x, z0, z1, w=16, m=G):
    S.boite(x-w/2, x+w/2, y0, y1, z0, z0+2.6, m); S.boite(x-w/2, x+w/2, y0, y1, z1-2.6, z1, m, '+z'); S.boite(x-1.3, x+1.3, y0, y1, z0+2.6, z1-2.6, m, '-z+z-y+y')
XS = [XW+14]+[XW+600*k+100 for k in range(1, 10)]+[XE-14]
for x in XS:
    i_y(14, YN-14, x, -58, -5)
    for y in range(90, 2300, 760): Rv.rivets([(x-1.4, y, -15), (x-1.4, y, -46)], (-1, 0, 0), 2, G, True); S.boite(x-7, x+7, y+70, y+73, -55, -8, G, '-x+x' if False else '')
for y in (250, 710, 1170, 1630, 2090): i_x(XW+14, XE-14, y, -30, -5, 11)
# croix de contreventement entre les poutres de rive
for x0, x1 in zip(XS, XS[1:]):
    for a, b in (((x0, 30), (x1, 250)), ((x0, 250), (x1, 30))): S.barreau((a[0], a[1], -52), (b[0], b[1], -52), 5, 1.2, G)
# rives : poutres à âme pleine rivetées, moulure et chéneau de cuivre (façade sud et façade ouest)
for y, s in ((0, -1), (YN, 1)):
    S.boite(XW, XE, min(y, y-s*7), max(y, y-s*7), -66, -3, ('tole', .7))
    for z in (-66, -6): S.boite(XW, XE, min(y+s*3, y-s*9), max(y+s*3, y-s*9), z, z+3.4, G)
    for x in np.arange(XW+30, XE, 200):
        S.boite(x-4, x+4, min(y, y+s*4.5), max(y, y+s*4.5), -63, -6, G)
        Rv.rivets([(x+u, y+s*4.7 if abs(u) < 4 else y, z) for u in (-2,) for z in (-55, -40, -25, -12)], (0, s, 0), 1.6, G, True)
    Rv.couture((XW+10, y, -10), (XE-10, y, -10), 320, 1.9, G, (0, s, 0), True); Rv.couture((XW+10, y, -58), (XE-10, y, -58), 320, 1.9, G, (0, s, 0), True)
for x, s in ((XW, -1), (XE, 1)):
    S.boite(min(x, x-s*7), max(x, x-s*7), 7, YN-7, -66, -3, ('tole', .7))
    for z in (-66, -6): S.boite(min(x+s*3, x-s*9), max(x+s*3, x-s*9), 0, YN, z, z+3.4, G)
    Rv.couture((x, 10, -10), (x, YN-10, -10), 320, 1.9, G, (s, 0, 0), True); Rv.couture((x, 10, -58), (x, YN-10, -58), 320, 1.9, G, (s, 0, 0), True)
# conduites transversales, goussets, boîtes de courant et une trappe de visite : le plafond de la rue n'est pas lisse
for x, rr, m in ((-2440, 9, 'laine_laitier'), (-1210, 4, 'cuivre'), (-20, 7, 'laine_laitier'), (1290, 3, 'bitume'), (2180, 9, 'laine_laitier')):
    S.cyl((x, 130, -40), (x, 2260, -40), rr, m, 8, False)
    for y in (480, 940, 1400, 1860): S.boite(x-rr-2, x+rr+2, y-2, y+2, -40, -5, G); S.boite(x-20, x+20, y+180, y+216, -18, -4, 'peinture_noire' if rr < 5 else 'zinc')
for x in XS[1:-1]:
    for y in (250, 1170, 2090): S.boite(x-22, x+22, y-22, y+22, -56, -53, G)
S.boite(-700, -580, 900, 1020, -10, -4, 'fonte'); S.boite(-688, -592, 912, 1008, -12, -9, 'peinture_rouge')
# rapiéçages de la rive sud
for x, w, m in ((-2050, 130, R_), (-700, 70, 'cuivre'), (1500, 160, R_), (2650, 60, 'zinc')):
    S.boite(x, x+w, -4.2, -1, -52, -14, m, '+y'); Rv.rivets([(x+u, -4.4, z) for u in np.arange(7, w, 18) for z in (-47, -19)], (0, -1, 0), 1.7, 'acier', True)
S.fin(); Rv.fin()
# chéneau et descentes (la pluie et le condensat tombent à la rue)
L = Lot('Cheneau')
for x0, x1 in ((XW+6, -20), (220, 2180)):
    L.boite(x0, x1, -13, -1, -76, -68, 'cuivre', '+z'); L.boite(x0, x1, -14.4, -12.6, -71, -67, 'cuivre')
    for x in np.arange(x0+40, x1, 250): L.boite(x-2, x+2, -14.6, 0, -78, -76, G); L.boite(x-2, x+2, -3, 0, -76, -60, G); L.boite(x-2, x+2, -14.6, -13, -76, -66, G)
for x in (XW+40, -60, 2140):
    L.tube([(x, -8, -74), (x, -8, -86), (x, 8, -92)], 5, 'cuivre', 8); L.rev([(6.6, 0), (6.6, 4)], (x, -8, -88), UZ, G, 8)
L.fin(); vapeur((-60, 6, -96), (0, 0, -1), .4, .05, .8, 'goutte', 1.2); vapeur((XW+40, 4, -96), (0, 0, -1), .3, .05, .8, 'goutte', .7)
# conduites du dessous : Veine calorifugée, retour de condensat, câbles de 110 V, avec brides et suspentes
L = Lot('Conduites_dessous')
def cond(x0, x1, y, z, r, m, n=10, col=200):
    L.cyl((x0, y, z), (x1, y, z), r, m, n-2, False); col *= 2.6; n = 8 if r > 6 else 5
    for x in np.arange(x0+col*.5, x1, col): L.rev([(r+1.2, -2.2), (r+1.2, 2.2)], (x, y, z), UX, G, n, False); L.boite(x-1.2, x+1.2, y-1.2, y+1.2, z+r, -5, G)
cond(XW+20, XE-20, 120, -46, 14, 'laine_laitier', 12, 230); cond(XW+20, XE-20, 165, -40, 5, 'cuivre', 8, 190)
for k in range(3): cond(XW+20, XE-20, 420+k*13, -34, 2.6, 'bitume', 5, 340)
cond(XW+20, XE-20, 1700, -44, 10, 'laine_laitier', 10, 260); cond(XW+20, XE-20, 950, -46, 12, 'tole_rouillee', 10, 330); cond(XW+20, XE-20, 1760, -38, 4, 'cuivre', 6, 260)
for x in (-2340, -880, 640, 1930): L.rev([(19, -4), (19, 4)], (x, 120, -46), UX, 'fonte', 12); L.rev([(4, 0), (4, 14)], (x, 107, -46), -UY, 'laiton', 8); L.rev([(11, 14), (12, 16), (11, 18)], (x, 106, -46), -UY, 'peinture_rouge', 10)
# lyre de dilatation à mi-portée
L.tube(coudes([(-190, 120, -46), (-190, 215, -46), (60, 215, -46), (60, 120, -46)], 30), 9, 'laine_laitier', 10)
# bac de palier à condensats
L.boite(1180, 1330, 180, 280, -76, -56, 'cuivre', '+z'); L.boite(1178.6, 1331.4, 178.6, 281.4, -61, -60, 'verre'); [L.boite(x-2, x+2, y-2, y+2, -58, -20, G) for x in (1182, 1328) for y in (182, 278)]
L.tube([(1255, 165, -40), (1255, 200, -44), (1255, 215, -56)], 3, 'cuivre', 6)
L.fin()
vapeur((-880, 108, -55), (0, -.4, -1), .5, .2, .8, 'vapeur', .15); vapeur((1255, 215, -58), (0, 0, -1), .3, .04, .5, 'goutte', .9)
# lampes de rue sous le plancher : ampoules grillagées qui éclairent la rue des Chandeliers et la chaussée
def hublot(p, k, P_=95):
    L = Lot('Lampe_dessous_%d' % k); x, y = p
    L.rev([(3, 0), (3, -18)], (x, y, -5), UZ, G, 6); L.rev([(15, 0), (15, -5), (9, -9)][::-1], (x, y, -38), UZ, 'fonte', 10); L.rev([(12, 0), (10, -14), (4, -22)][::-1], (x, y, -46), UZ, 'verre_ambre', 10, False); _ampoule(L, (x, y, -46), -UZ, 4.5)
    for a in range(4): t = a*pi/4; L.tube([pol(13.5*q, t, z, (x, y)) for q, z in ((1, -46), (.95, -58), (0, -72), (-.95, -58), (-1, -46))], .8, G, 4)
    L.fin(); lampe((x, y, -74), P_, (1., .64, .28), 10)
for k, x in enumerate((-2550, -1500, -450, 900, 1850, 2650)): hublot((x, 60 if k % 2 else 85), k)
hublot((-2820, 800), 6); hublot((-2820, 1960), 7, 80)

# nacelle de riveur pendue sous la rive sud : elle roule, lentement, d'un rivet à l'autre
L = Lot('Rail_nacelle'); L.boite(-1350, -250, 36, 44, -68, -62, 'acier'); [L.boite(x-2, x+2, 38, 42, -62, -5, G) for x in range(-1340, -240, 270)]; L.fin()
L = Lot('Nacelle')
L.boite(-860, -740, 28, 52, -76, -70, 'fonte')
for x in (-840, -760): L.rev([(7, -3), (7, 3)], (x, 33, -60), UY, G, 10); L.rev([(2.5, -5), (2.5, 5)], (x, 40, -60), UY, LM, 6)
for x in (-858, -745): L.boite(x, x+3, 26, 33, -96, -74, G)
L.boite(-860, -740, 26, 56, -97, -95, 'mailles')
for a, b in (((-858, 27), (-742, 27)), ((-858, 27), (-858, 55)), ((-742, 27), (-742, 55))): L.barreau((a[0], a[1], -86), (b[0], b[1], -86), 2, 2, 'laiton')
L.rev([(6, 0), (6, 14)], (-790, 40, -95), UZ, 'fonte', 8); _ampoule(L, (-790, 40, -81), UZ, 3)
O = L.fin(); anime(O, Matrix(), (-800, 40, -70), (1, 0, 0), 'glisse', .02, 430., 0., nom='nacelle')

# =============================================== 3. LES BORDS
# couvre-joint nord : bavettes rivées sur consoles, pour passer sur les planchers voisins sans trou
L = Lot('Couvre_joint'); Rr = Lot('Rivets_joint')
x = XW
while x < XE-1:
    w = min(float(rg.choice([140., 180., 230.])), XE-x); L.boite(x+1, x+w-1, YN-24, YN+82, -.2, 1.2, ('plaque_sol', float(rg.uniform(.2, .8))), '-z'); Rr.rivets([(u, v, 1.2) for u in (x+10, x+w-10) for v in (YN-14, YN+72)], UZ, 1.7, 'acier', True); x += w
for x in np.arange(XW+100, XE, 600): L.barreau((x, YN+78, .4), (x, YN+2, -52), 6, 6, G)
L.col(XW, XE, YN, YN+82, -12, 0); L.fin(); Rr.fin()

# garde-corps de fonte : potelets à boule de laiton, main courante lustrée, panneaux de quatre modèles, deux réparés au rabais
def panneau_gc(L, w, k):
    """panneau dans le plan XZ local de 0 à w, z de 12 à 98"""
    L.boite(2, w-2, -2.2, 2.2, 14, 19, 'fonte'); L.boite(2, w-2, -1.8, 1.8, 92, 96, 'fonte')
    if k == 0:          # arcs en plein cintre et barreaux
        n = max(2, round(w/32)); p = (w-8)/n
        for i in range(n+1): L.boite(4+i*p-1.4, 4+i*p+1.4, -1.4, 1.4, 19, 72, 'fonte', '-z+z')
        for i in range(n): L.tube([(4+i*p+p/2-p/2*cos(t), 0, 72+p/2*sin(t)*.9) for t in np.linspace(0, pi, 5)], 1.5, 'fonte', 4)
    elif k == 1:        # grandes croix à moyeu
        n = max(1, round(w/80)); p = (w-8)/n
        for i in range(n):
            a, b = 4+i*p, 4+(i+1)*p
            L.barreau((a, 0, 19), (b, 0, 92), 4, 2, 'fonte'); L.barreau((a, 0, 92), (b, 0, 19), 4, 2, 'fonte'); L.rev([(13, -2), (13, 2), (8, 2), (8, -2), (13, -2)], ((a+b)/2, 0, 55.5), UY, 'fonte', 8, False); L.rev([(4, -3), (4, 3)], ((a+b)/2, 0, 55.5), UY, LM, 6)
            L.boite(a-1.6, a+1.6, -1.6, 1.6, 19, 92, 'fonte', '-z+z')
    elif k == 2:        # roues : des ronds de fonte, numéro de modèle
        n = max(1, round(w/58)); p = (w-8)/n
        for i in range(n):
            c = 4+(i+.5)*p; r = min(p/2-1, 34)
            L.tube([(c+r*cos(t), 0, 55.5+r*sin(t)) for t in np.linspace(0, 2*pi, 11)], 2., 'fonte', 4)
            for t in np.arange(4)*pi/2+pi/4: L.barreau((c, 0, 55.5), (c+r*cos(t), 0, 55.5+r*sin(t)), 2, 1.6, 'fonte', haut=UY)
            L.rev([(5, -2.6), (5, 2.6)], (c, 0, 55.5), UY, 'fonte', 8)
    elif k == 3:        # barreaux serrés
        n = max(2, round(w/15)); p = (w-8)/n
        for i in range(n+1): L.boite(4+i*p-1., 4+i*p+1., -1., 1., 19, 92, 'fonte', '-z+z')
        L.boite(4, w-4, -1.6, 1.6, 52, 56, 'fonte', '-x+x')
    elif k == 4:        # réparation : tôle d'affiche rivée et fil de fer
        L.boite(3, w*.55, -1.2, .4, 17, 94, R_); L.rivets([(u, -1.3, z) for u in (15, w*.55-6) for z in (28, 55, 82)], (0, -1, 0), 1.6, 'acier', True)
        for z in (30, 48, 66, 82): L.tube([(w*.55, 0, z), (w*.78, float(rg.uniform(-3, 3)), z-4), (w-1, 0, z+1)], .7, 'acier', 4)
def rambarde(a, b, modeles, nom, pas=180.):
    a, b = V3(a), V3(b); d = b-a; W = d.length; n = max(1, round(W/pas)); p = W/n; Tm = base3(a, d, UZ)
    L = Lot(nom, Tm); Lm = Lot(nom+'_main', Tm)
    for i in range(n+1):
        x = i*p; L.boite(x-6, x+6, -6, 6, -1, 9, 'fonte', '-z'); L.rev([(5.2, 9), (3.8, 14), (3.8, 56), (5.6, 59), (3.8, 62), (3.8, 104), (5.6, 107), (5.6, 111)], (x, 0, 0), UZ, 'fonte', 6, False); L.rev([(3, 111), (6.2, 118), (4.4, 124), (.3, 127)], (x, 0, 0), UZ, 'laiton' if i % 3 else LM, 6)
        L.barreau((x, 16, 0), (x, 3, 44), 3, 3, G)
        for u in (-4, 4): L.rivets([(x+u, -4 if u < 0 else 4, 9)], UZ, 1.7, G, True) if i % 2 == 0 else None
    for i in range(n):
        k = modeles[i % len(modeles)]
        P_ = Lot(nom+'_p%d' % i, Tm@Matrix.Translation((i*p, 0, 0))); panneau_gc(P_, p, k); P_.fin()
    Lm.cyl((-4, 0, 108), (W+4, 0, 108), 4.2, LM, 10); Lm.cyl((0, 0, 102), (W, 0, 102), 1.6, G, 6, False)
    for x in np.arange(p*.5, W, p): Lm.boite(x-1.6, x+1.6, -1.6, 1.6, 96, 105, G)
    L.col(0, W, -4, 4, 0, 112); L.fin(); Lm.fin()
rambarde((XW+8, 8, 0), (-2420, 8, 0), [1, 2], 'Gc_s0')
rambarde((-2420, 8, 0), (-900, 8, 0), [0, 0, 2, 0, 4, 0, 1, 0], 'Gc_s1')
rambarde((-900, 8, 0), (-2, 8, 0), [2, 3, 2, 1, 2], 'Gc_s2')
rambarde((202, 8, 0), (2198, 8, 0), [0, 1, 0, 3, 0, 1, 0, 0, 4, 1, 0], 'Gc_s3')
rambarde((2402, 8, 0), (XE-8, 8, 0), [3, 1, 3], 'Gc_s4')
rambarde((XW+8, 1325, 0), (XW+8, 8, 0), [1, 0, 2, 0, 0, 4, 0], 'Gc_o0')
rambarde((XW+8, YN-8, 0), (XW+8, 1715, 0), [0, 3, 2], 'Gc_o1')
# enseignes et plaques sur la rive (lues depuis la passerelle)
L = Lot('Plaques_rive')
for x, id_, w in ((-380, 'cons_plancher', 40), (1020, 'sifflets', 66)):
    L.boite(x-w/2-4, x+w/2+4, 2, 6, 46, 90, LM); panneau(id_, (x, 1.6, 68), (0, -1, 0), w); panneau(id_, (x, 6.4, 68), (0, 1, 0), w)
    for u in (-w/2, w/2): L.boite(x+u-2, x+u+2, 3, 8, 90, 100, G)
L.boite(100-118, 100-102, 2, 16, 96, 130, 'fonte'); panneau('cons_plancher', (100-110, 1.6, 114), (0, -1, 0), 14)
L.fin()

# rang de conduites du bord est (personne ne tombe : on s'y brûle la main)
L = Lot('Rang_est'); x = XE-30
for y in np.linspace(40, YN-60, 9):
    L.boite(x-7, x+7, y-7, y+7, 0, 6, 'fonte', '-z'); L.boite(x-4, x+4, y-4, y+4, 6, 134, G, '-z'); L.boite(x-10, x+18, y-3, y+3, 100, 106, G); L.boulon((x, y-4.5, 18), (0, -1, 0), 2.2, LM)
for z, r, m, xx in ((34, 20, 'laine_laitier', x), (78, 11, 'cuivre', x-2), (116, 14, 'laine_laitier', x+4), (134, 4.5, LM, x-12)):
    L.cyl((xx, 30, z), (xx, YN-40, z), r, m, 10)
    for y in np.arange(120, YN-100, 260): L.rev([(r+2.6, -3), (r+2.6, 3)], (xx, y+z, z), UY, 'fonte' if z != 134 else LM, 10)
for y in (520, 1540): L.rev([(4, 0), (4, 26)], (x-22, y, 116), -UX, 'fonte', 8); L.rev([(17, 0), (18, 2), (17, 4)], (x-46, y, 116), -UX, 'peinture_rouge', 14); [L.barreau((x-48, y, 116), (x-48, y+17*cos(t), 116+17*sin(t)), 2, 2, 'peinture_rouge') for t in (0, 2.1, 4.2)]
L.boite(x-3, x+3, 30, YN-40, -1, 8, 'fonte'); L.col(x-30, XE, 0, YN, 0, 140); L.fin()
for y in (810, 1810): vapeur((x-20, y, 80), (-1, 0, .6), .4, .12, .9, 'vapeur', .1)
panneau('prop_veine', (x-18.5, 1180, 120), (-1, 0, 0), 26); panneau('cons_purge_voisin', (x-22.5, 300, 40), (-1, 0, 0), 30)
L = Lot('Plaques_est'); L.boite(x-18, x-15, 1163, 1197, 108, 132, LM); L.boite(x-22, x-19, 282, 318, 30, 50, 'fonte'); L.fin()

# =============================================== 4. LA GRANDE LUNETTE (le sommet)
# tambour de fonte octogonal, escalier à l'est, lunette de 3,4 m qui balaie lentement ; le train d'engrenages du pied se voit sous la grille
C = (-2070., 700.); H = 100.; L = Lot('Tambour_lunette'); Rt = Lot('Rivets_tambour')
oct_ = [pol(215, pi/8+k*pi/4, 0, C) for k in range(8)]
for k in range(8):
    a, b = V3(oct_[k]), V3(oct_[(k+1) % 8]); mid = a.lerp(b, .5); n = V3((mid.x-C[0], mid.y-C[1], 0)).normalized(); Mx = pan(mid, n); l = (b-a).length
    L.boite(-l/2, l/2, 0, 6, 0, H-8, ('tole', .55), '-z', T=Mx)
    L.boite(-l/2-3, l/2+3, -5, 4, 0, 12, 'fonte', '-z', T=Mx); L.boite(-l/2-5, l/2+5, -10, 4, H-12, H, 'fonte', T=Mx)
    L.boite(-l/2, -l/2+9, -4, 2, 12, H-12, G, T=Mx); Rt.rivets([Mx@V3((-l/2+4.5, -4.2, z)) for z in range(20, int(H-12), 14)], n, 2, G, True)
    if k in (3, 5): L.boite(-42, 42, -1.6, 0, 26, 70, R_, '+y', T=Mx); Rt.rivets([Mx@V3((u, -1.8, z)) for u in (-36, -12, 12, 36) for z in (31, 65)], n, 1.8, 'acier', True)
L.prisme([(p[0], p[1]) for p in oct_], 6, 'plaque_sol', Matrix.Translation((0, 0, H-6)))
L.rev([(72, 0), (68, 6), (50, 9)], (C[0], C[1], H), UZ, 'fonte', 20)
L.fin(); Rt.fin()
# collision du tambour : deux pavés en croix couvrent l'octogone
boite_col((C[0], C[1], H/2), (396, 166, H)); boite_col((C[0], C[1], H/2), (166, 396, H)); boite_col((C[0], C[1], H/2), (270, 270, H), None)
# escalier d'accès à l'est : six marches, rampe de collision
L = Lot('Escalier_lunette')
x0 = C[0]+198
for i in range(6):
    z = H-(i+1)*16.6; L.boite(x0+i*26, x0+i*26+30, C[1]-62, C[1]+62, max(z-2.6, 0), z+1, 'plaque_sol'); L.boite(x0+i*26, x0+i*26+3, C[1]-62, C[1]+62, max(z-6, 0), z, 'fonte', '-z')
for s in (-1, 1):
    y = C[1]+s*65; L.barreau((x0-4, y, H-8), (x0+162, y, 2), 4, 20, G, haut=UZ)
    L.cyl((x0, y, H), (x0, y, H+104), 2.6, G, 6); L.cyl((x0+160, y, 0), (x0+160, y, 104), 2.6, G, 6); L.cyl((x0, y, H+104), (x0+160, y, 104), 3.6, LM, 8); L.cyl((x0, y, H+55), (x0+160, y, 55), 1.4, G, 5, False)
    for q in (x0, x0+160): L.rev([(3, 104), (5.4, 109), (.3, 116)], (q, y, H if q == x0 else 0), UZ, 'laiton', 8)
    L.col(x0, x0+162, y-3, y+3, 0, 104)
L.pente((x0+168, C[1], 0), (x0-6, C[1], H), 124, 14); L.fin()
# garde-corps du haut, ouvert à l'est
haut = [pol(204, pi/8+k*pi/4, H, C) for k in range(8)]
L = Lot('Gc_lunette')
garde_corps([haut[0]]+haut[1:]+[], h=104, genre='barreaux', main=LM, L=L, col=True)
L.fin()
# pied et fourche de la lunette
L = Lot('Pied_lunette'); z = H
L.rev([(34, 0), (36, 6), (24, 14), (17, 60), (19, 66), (19, 74), (15, 80), (15, 92), (30, 96), (30, 108)], (C[0], C[1], z), UZ, 'fonte', 16)
for a in range(4): t = a*pi/2+pi/4; L.barreau(pol(62, t, z+4, C), pol(16, t, z+66, C), 8, 8, G); L.boulon(pol(62, t, z+8, C), UZ, 4, LM)
L.rev([(40, 108), (42, 112), (40, 116)], (C[0], C[1], z), UZ, LM, 24); L.col(C[0]-40, C[0]+40, C[1]-40, C[1]+40, z, z+200); L.fin()
# tête tournante : fourche, lunette, contrepoids, arc denté de hausse, siège
TP = V3((C[0], C[1], H+200)); AXE = V3((-.80, .25, .55)).normalized(); LAT = AXE.cross(UZ).normalized()
L = Lot('Tete_lunette')
L.rev([(32, 116), (30, 124), (22, 130), (22, 140)], (C[0], C[1], H), UZ, 'fonte', 16)
for s in (-1, 1):
    p = TP+LAT*s*40
    L.barreau(V3((C[0], C[1], H+132))+LAT*s*26, p-UZ*6, 12, 9, 'fonte', haut=LAT); L.rev([(14, -6), (14, 6)], p, LAT, 'fonte', 14); L.rev([(8, -9), (8, 9)], p, LAT, LM, 12); L.rev([(18, 0), (19, 4), (17, 6)], p+LAT*s*9, LAT*s, 'laiton', 16)
L.barreau(V3((C[0], C[1], H+136))-LAT*30, V3((C[0], C[1], H+136))+LAT*30, 14, 10, 'fonte')
a, b = TP-AXE*125, TP+AXE*205
def tr(s0, s1, r0, r1, m, n=16, bouts=True):
    f = lambda v: v*1.28 if v > -100 else v
    L.rev([(r0*1.2, 0), (r1*1.2, f(s1)-f(s0))], TP+AXE*f(s0), AXE, m, n, bouts)
tr(-125, -40, 19, 25, 'laiton_mat'); tr(-40, 100, 27, 27, 'peinture_verte'); tr(100, 196, 29, 33, 'laiton_mat')
for s, r in ((-124, 21), (-78, 24), (-40, 29), (8, 29), (56, 29), (100, 31), (148, 33.4), (194, 36)): tr(s, s+7, r, r, 'laiton' if s in (-40, 100, 194) else G, 20)
tr(196, 204, 36, 36, LM); L.rev([(36, 0), (.1, 0.6)], TP+AXE*257, AXE, 'verre', 20, False)
tr(-150, -125, 9, 11, G, 12); tr(-160, -150, 13, 9, 'bitume' if False else 'peinture_noire', 12)
L.rev([(8, -2), (8, 46)], TP+AXE*-20+UZ*26, AXE, LM, 10); L.rev([(10, 46), (10.5, 52)], TP+AXE*-20+UZ*26, AXE, G, 10)
for s in (-15, 30): L.barreau(TP+AXE*s+UZ*24, TP+AXE*s+UZ*40, 6, 3, G, haut=LAT)
tr(-118, -106, 30, 30, 'fonte', 18)
L.rev([(20, -8), (20, 8)], TP-AXE*96-UZ*40, AXE, 'fonte', 14); L.cyl(TP-AXE*96, TP-AXE*96-UZ*40, 4, G, 6)       # contrepoids
arc = [TP+AXE*-4+(UZ*-cos(t)+V3((-AXE.x, -AXE.y, 0)).normalized()*sin(t))*66+LAT*31 for t in np.linspace(-.9, .9, 15)]
L.tube(arc, 3.4, LM, 6)
for t in np.linspace(-.9, .9, 23): c = TP+AXE*-4+LAT*31; q = UZ*-cos(t)+V3((-AXE.x, -AXE.y, 0)).normalized()*sin(t); L.barreau(c+q*66, c+q*74, 3.4, 5, LM, haut=LAT)
L.barreau(TP+AXE*-4+LAT*31, TP+AXE*-4+LAT*31-UZ*66, 3, 5, G, haut=LAT)
L.rev([(12, -2), (12, 2)], TP-UZ*70+LAT*44, LAT, 'peinture_rouge', 14); L.cyl(TP-UZ*70+LAT*31, TP-UZ*70+LAT*46, 2, 'acier', 6); L.cyl(TP-UZ*70+LAT*45, TP-UZ*59+LAT*52, 1.6, 'laiton', 6)
O = L.fin(); anime(O, Matrix(), tuple(TP), (0, 0, 1), 'bat', .035, .28, 0., nom='lunette')
ancre('interaction', (C[0]+70, C[1]-40, H+110), (-1, 0, 0), action='viser_grande_lunette')
ancre('poste', (C[0]+110, C[1]-50, H), (-1, .2, 0), metier='guetteur_de_fumees')
ancre('chemin', (C[0]+130, C[1], H), id='lun_haut', liens='lun_pied'); ancre('chemin', (x0+190, C[1], 0), id='lun_pied', liens='lun_haut')
# train d'entraînement sur la face sud du tambour, sous grille, et son arbre qui monte
train_mural(pan((C[0], C[1]-198.6, 0), (0, -1, 0)), 0, 47, dents=(14, 30, 18), angles=(12., -20.), tours=.35, m=2., marge=7, detail=1)
L = Lot('Arbre_lunette'); L.cyl((C[0]-44, C[1]-204, 46), (C[0]-44, C[1]-222, 46), 3, 'acier', 8); L.rev([(8, -3), (8, 3)], (C[0]-44, C[1]-222, 46), UY, LM, 12); L.cyl((C[0]-44, C[1]-222, 46), (C[0]-44, C[1]-222, 56), 1.6, 'laiton', 6)
L.tube(coudes([(C[0]+70, C[1]-202, 47), (C[0]+120, C[1]-214, 47), (C[0]+120, C[1]-214, 2)], 10), 3.5, 'cuivre', 8, False, True); L.fin()
panneau('cote_treuil', (C[0]+88, C[1]-198.6, 76), (0, -1, 0), 20)
lampe((C[0]+20, C[1]-250, 130), 70, (1., .7, .36), 6, d=(0, .5, -1), angle=120)
L = Lot('Lampe_lunette'); p = V3((C[0]+20, C[1]-200, 122)); L.tube([p+V3((0, 0, -30)), p+V3((0, -16, 8)), p+V3((0, -34, 6))], 1.4, G, 6); L.rev([(3, 4), (12, -4), (11, -5), (3, 1)][::-1], p+V3((0, -34, 4)), UZ, 'email_blanc', 12, False); _ampoule(L, p+V3((0, -34, 3.4)), -UZ, 2.6); L.fin()

# =============================================== 5. LE KIOSQUE À HUILE
K = (-900., 760.); R0 = 165.; L = Lot('Kiosque'); Rk = Lot('Rivets_kiosque')
A = [pi/8+k*pi/4 for k in range(8)]; S_ = [pol(R0, a, 0, K) for a in A]
# faces : 5 = sud (guichet), 4 et 6 = vitrées basses, 1 = porte au nord
for k in range(8):
    a, b = V3(S_[k]), V3(S_[(k+1) % 8]); mid = a.lerp(b, .5); n = V3((mid.x-K[0], mid.y-K[1], 0)).normalized(); Mx = pan(mid, n); l = (b-a).length
    L.rev([(9, 0), (9, 8), (6, 14), (5.4, 250), (8, 256), (8, 262)], a, UZ, 'fonte', 8, False)
    if k == 1: L.col(*(-l/2, -52, -5, 5, 0, 260), T=Mx); L.col(*(52, l/2, -5, 5, 0, 260), T=Mx); L.boite(-l/2, l/2, -3, 3, 224, 262, V, T=Mx); L.boite(-56, -51, -4, 4, 0, 224, G, T=Mx); L.boite(51, 56, -4, 4, 0, 224, G, T=Mx); continue
    L.boite(-l/2, l/2, -2, 3, 0, 98, V, '-z', T=Mx); L.boite(-l/2+9, l/2-9, -4, -2, 16, 84, V, '+y', T=Mx); L.boite(-l/2+14, l/2-14, -5, -4, 21, 79, ('tole', .4) if k % 3 else 'peinture_creme', '+y', T=Mx)
    L.boite(-l/2-2, l/2+2, -9, 3, 98, 106, LM, T=Mx); L.boite(-l/2, l/2, -1, 1, 222, 262, V, T=Mx)
    Rk.rivets([Mx@V3((u, -5.2, z)) for u in (-l/2+17, l/2-17) for z in (25, 50, 75)], n, 1.6, LM, True)
    L.col(-l/2, l/2, -4, 4, 0, 262, T=Mx)
    if k == 5: continue
    for u in (-l/6, l/6): L.boite(u-1.4, u+1.4, -1.4, 1.4, 106, 222, G, '-z+z', T=Mx)
    L.boite(-l/2+6, l/2-6, -.4, .4, 106, 222, 'verre_ambre' if k == 7 else 'verre', '-z+z-x+x', T=Mx); L.boite(-l/2+6, l/2-6, -1.8, 1.8, 186, 190, G, T=Mx)
# porte nord ouverte, pivotée dehors
an = pi/4+A[0]
M1 = pan((K[0]+ (R0*cos(pi/8))*cos(pi/2), K[1]+R0*cos(pi/8), 0), (0, 1, 0))
D = Lot('Porte_kiosque', M1@Matrix.Translation((-50, -5, 0))@Matrix.Rotation(math.radians(-112), 4, 'Z'))
D.boite(0, 96, -3, 3, 2, 104, V); D.boite(0, 96, -3, 3, 204, 222, V); [D.boite(u, u+14, -3, 3, 104, 204, V) for u in (0, 82)]; D.boite(14, 82, -.8, .8, 104, 204, 'verre_ambre', '-x+x-z+z')
for u in (38, 58): D.boite(u-1.2, u+1.2, -4, 4, 104, 204, G, '-z+z')
D.boite(14, 82, -4, 4, 152, 156, G)
for z0_, z1_ in ((14, 52), (60, 96)):
    for f_ in (-4.4, 3): D.boite(12, 84, f_, f_+1.4, z0_, z1_, 'peinture_creme' if z0_ > 50 else ('tole', .5))
    D.rivets([(u, -4.6, z) for u in (16, 80) for z in (z0_+5, z1_-5)], (0, -1, 0), 1.6, LM, True); D.rivets([(u, 4.6, z) for u in (16, 80) for z in (z0_+5, z1_-5)], (0, 1, 0), 1.6, LM, True)
for z in (30, 180):
    for f_ in (-4.6, 3.2): D.boite(0, 62, f_, f_+1.4, z-3, z+3, G)
D.boite(2, 94, -4.6, -3, 2, 10, LM); D.boite(2, 94, 3, 4.6, 2, 10, LM); D.col(0, 96, -3, 3, 0, 222); D.rev([(3, 0), (4, 5), (.3, 8)], (82, -2.8, 104), -UY, 'laiton', 10); [D.boite(-2, 12, -5, 5, z-3, z+3, G) for z in (24, 190)]; D.fin()
ancre('porte', (K[0], K[1]+R0*.92, 0), (0, 1, 0), classe='P3', largeur=100, vers='exterieur')
# plancher intérieur, comptoir, cuve, bouteilles
L.prisme([(p[0], p[1]) for p in [pol(R0-4, a, 0, K) for a in A]], 1.2, 'carreau_ciment', Matrix.Translation((0, 0, 0)))
ys = K[1]-R0*cos(pi/8)
L.boite(K[0]-78, K[0]+78, ys-34, ys+26, 104, 112, 'zinc'); [L.barreau((K[0]+u, ys-30, 104), (K[0]+u, ys-2, 66), 5, 5, G) for u in (-62, 62)]
# comptoir intérieur et casiers à burettes
L.boite(K[0]+72, K[0]+122, K[1]-80, K[1]+50, 80, 86, 'zinc'); [L.boite(K[0]+x, K[0]+x+4, K[1]+y, K[1]+y+4, 0, 80, G, '-z') for x in (76, 114) for y in (-76, 42)]; L.col(K[0]+72, K[0]+122, K[1]-80, K[1]+50, 0, 86)
for z in (132, 172, 212):
    L.boite(K[0]+112, K[0]+136, K[1]-72, K[1]+52, z-3, z, 'fonte')
    for i in range(6):
        y = K[1]-62+i*21+float(rg.uniform(-3, 3)); m = ['laiton', 'cuivre', 'fer_blanc', 'verre_ambre'][int(rg.integers(4))]; h = float(rg.uniform(16, 24))
        L.rev([(6, 0), (6.4, h*.6), (3, h*.8), (2, h)], (K[0]+124, y, z), UZ, m, 8); L.tube([(K[0]+124, y, z+h*.6), (K[0]+110, y, z+h+4)], .9, m, 4)
for i in range(4): x = K[0]-50+i*26; L.rev([(7, 0), (7.6, 14), (3.4, 20), (2.4, 25)], (x, ys-6, 112), UZ, 'verre_ambre' if i % 2 else 'laiton', 9); L.tube([(x, ys-6, 126), (x-12, ys-16, 140)], 1, 'laiton', 4)
L.boite(K[0]+36, K[0]+56, ys-28, ys-8, 112, 128, 'fonte'); L.boite(K[0]+40, K[0]+52, ys-27.5, ys-26, 128, 130, 'trou')
# cuve d'huile à l'intérieur, contre la face ouest
L.rev([(36, 0), (40, 8), (40, 128), (36, 138), (10, 144)], (K[0]-82, K[1]+30, 0), UZ, 'cuivre', 18); [L.rev([(41.4, -3), (41.4, 3)], (K[0]-82, K[1]+30, z), UZ, G, 18) for z in (26, 74, 120)]; L.col(K[0]-122, K[0]-42, K[1]-10, K[1]+70, 0, 144)
L.tube(coudes([(K[0]-82, K[1]+30, 140), (K[0]-82, K[1]+30, 196), (K[0]-30, ys+30, 196), (K[0]-24, ys+2, 150), (K[0]-24, ys-20, 132)], 12), 2.4, 'cuivre', 6); L.rev([(3, 0), (5, -5), (2.6, -11)][::-1], (K[0]-24, ys-20, 132), UZ, 'laiton', 8)
# toit : plateau, dôme de cuivre à côtes, lanternon, cheminée de tirage
L.rev([(196, 262), (206, 268), (206, 274), (186, 278)], (K[0], K[1], 0), UZ, 'zinc', 8, True, T=None) if False else None
def rv(prof, m, n=8, b=True, o=None): L.rev(prof, o or (K[0], K[1], 0), UZ, m, n, b, T=None)
L.prisme([(p[0], p[1]) for p in [pol(206, a, 0, K) for a in A]], 9, 'zinc', Matrix.Translation((0, 0, 262)), True)
L.prisme([(p[0], p[1]) for p in [pol(186, a, 0, K) for a in A]], 14, V, Matrix.Translation((0, 0, 271)), True)
prof = [(182, 285), (170, 312), (146, 340), (110, 364), (70, 378), (44, 384)]
rv(prof, 'cuivre', 16, False)
for k in range(8): t = k*pi/4+pi/8; L.tube([pol(r+1.6, t, z+1, K) for r, z in prof], 3, 'cuivre' if k != 3 else R_, 5)
for k in range(8):
    a, b = V3(pol(196, A[k], 0, K)), V3(pol(196, A[(k+1) % 8], 0, K))
    for i in range(1, 8): q = a.lerp(b, i/8); nq = V3((q.x-K[0], q.y-K[1], 0)).normalized(); L.barreau((q.x, q.y, 248 if i % 2 else 254), (q.x, q.y, 263), 17, 1.4, 'zinc', haut=nq)
rv([(48, 382), (50, 390), (44, 394)], LM, 12); 
for k in range(6): t = k*pi/3; L.boite(-2, 2, -2, 2, 394, 420, G, T=Matrix.Translation(pol(36, t, 0, K)))
L.rev([(30, 394), (30, 418)], (K[0], K[1], 0), UZ, 'verre_ambre', 10, False); _ampoule(L, (K[0], K[1], 398), UZ, 6)
rv([(52, 418), (54, 424), (34, 436), (10, 444), (8, 452)], 'cuivre', 12); rv([(3, 452), (8, 458), (2, 468)], 'laiton', 10)
L.fin(); Rk.fin()
lampe((K[0], K[1], 408), 140, (1., .68, .30), 14, groupe='signal'); lampe((K[0]-10, K[1]-20, 238), 90, (1., .7, .34), 6, groupe='atelier')
L = Lot('Lampe_kiosque'); L.tube([(K[0]-10, K[1]-20, 262), (K[0]-10, K[1]-20, 238)], 1, 'bitume', 5); L.rev([(1, 245), (2.4, 246), (1, 248)], (K[0]-10, K[1]-20, 0), UZ, 'laiton', 8); L.rev([(2, 6), (16, -4), (14, -5), (2, 1)][::-1], (K[0]-10, K[1]-20, 240), UZ, 'peinture_verte', 12, False); _ampoule(L, (K[0]-10, K[1]-20, 242), -UZ, 2.8); L.fin()
# enseigne, tarif et consigne
L = Lot('Enseigne_kiosque'); L.boite(K[0]-80, K[0]+80, ys-14, ys-10, 224, 262, 'peinture_noire'); [L.boite(K[0]+u-2, K[0]+u+2, ys-12, ys-4, 250, 258, G) for u in (-70, 70)]
L.boite(K[0]-84, K[0]+84, ys-16, ys-12, 260, 264, LM); L.boite(K[0]-84, K[0]+84, ys-16, ys-12, 222, 226, LM)
L.boite(K[0]+56, K[0]+92, ys-9, ys-3.5, 130, 170, 'email_blanc'); L.fin()
panneau('tarif_burette', (K[0]+74, ys-9.4, 150), (0, -1, 0), 32)
panneau('menu_consigne_burette', (K[0]-40, ys-4.6, 62), (0, -1, 0), 40); panneau('cons_huile_tole', (K[0], ys-14.4, 243), (0, -1, 0), 100)
ancre('poste', (K[0]+10, K[1]-55, 0), (0, -1, 0), metier='marchand_huile')
ancre('interaction', (K[0]+20, ys-40, 112), (0, -1, 0), action='acheter_huile')
for r in range(3): ancre('file', (K[0]-4*r, ys-80-90*r, 0), (0, 1, 0), rang=r) if ys-80-90*r > 240 else None
ancre('chemin', (K[0], K[1]+40, 0), id='kio_int', liens='kio_nord'); ancre('chemin', (K[0], K[1]+R0+80, 0), id='kio_nord', liens='kio_int')
# la pompe à huile : volant et train d'engrenages sur la face est, qu'on voit tourner
E = pan((K[0]+R0*cos(pi/8)+1, K[1], 0), (1, 0, 0))
L = Lot('Coffre_pompe', E); L.boite(-60, 60, -22, 2, 0, 40, 'fonte', '-z'); L.boite(-56, 56, -24, -22, 6, 34, 'peinture_noire', '+y'); [L.boulon((u, -23.6, z), (0, -1, 0), 2, LM) for u in (-48, 48) for z in (11, 29)]; L.col(-60, 60, -24, 2, 0, 40); L.fin()
L = Lot('Volant_pompe', E); L.rev([(44, -3), (46, 0), (44, 3), (39, 3), (39, -3), (44, -3)], (-20, -34, 74), UY, 'peinture_rouge', 20, False)
for t in np.arange(5)*2*pi/5: L.barreau((-20, -34, 74), (-20+40*cos(t), -34, 74+40*sin(t)), 6, 4, 'peinture_rouge', haut=UY)
L.rev([(8, -5), (8, 5)], (-20, -34, 74), UY, G, 12); L.cyl((-10.7, -35, 102.5), (-10.7, -46, 102.5), 2.6, 'laiton', 8)
anime(L.fin(), E, (-20, -34, 74), (0, 1, 0), 'tourne', .3, nom='volant_pompe')
L = Lot('Pompe_fixe', E); L.cyl((-20, -34, 74), (-20, 0, 74), 3.4, 'acier', 8); L.boite(-28, -12, -10, 2, 40, 74, 'fonte'); L.rev([(12, 40), (12, 92), (14, 94), (14, 98), (6, 101)], (34, -14, 0), UZ, 'laiton_mat', 14); L.cyl((34, -14, 101), (34, -14, 118), 2.4, 'acier', 8); L.tube(coudes([(34, -14, 96), (52, -14, 96), (52, 2, 150), (52, 2, 176)], 8), 3, 'cuivre', 8); L.fin()
L = Lot('Piston_pompe', E); L.cyl((34, -14, 104), (34, -14, 130), 3.6, 'acier_poli', 8); L.boite(24, 44, -20, -8, 128, 136, G); anime(L.fin(), E, (34, -14, 118), (0, 0, 1), 'glisse', .3, 7., 0., nom='piston_pompe')
panneau('prop_lampe', E@V3((0, -24.6, 20)), E.to_3x3()@V3((0, -1, 0)), 22)
vapeur((K[0], K[1], 470), (0, 0, 1), .4, .15, .8, 'chaleur', 0)

# =============================================== 6. LA COLONNE DE DÉTENTE ET LES BANCS À VEINE
X, Y = 660., 820.
L = Lot('Colonne_detente'); Rc = Lot('Rivets_colonne')
L.boite(X-105, X+105, Y-105, Y+105, 0, 14, 'pierre', '-z'); L.rev([(95, 14), (90, 30), (74, 40)], (X, Y, 0), UZ, 'fonte', 16)
L.rev([(64, 40), (66, 46), (66, 250), (64, 256), (52, 262), (52, 330), (56, 336), (48, 352), (22, 372), (20, 385)], (X, Y, 0), UZ, ('tole', .5), 20)
for z in (60, 130, 200, 250, 270, 322):
    r = 68 if z <= 250 else 54
    L.rev([(r, z-4), (r+1.5, z), (r, z+4)], (X, Y, 0), UZ, G, 20, False); Rc.rivets([pol(r+1.6, t, z, (X, Y)) for t in np.arange(14)*2*pi/14], (0, 0, 0) if False else (0, -1, 0), 2.2, G, True) if False else None
    Rc.rivets([pol(r+1.8, t, z, (X, Y)) for t in np.linspace(pi*1.1, pi*1.9, 5)], (0, -1, 0), 2.1, LM if z == 130 else G, True)
L.rev([(28, 385), (30, 398), (16, 406)], (X, Y, 0), UZ, LM, 14); L.cyl((X, Y, 406), (X, Y, 446), 5, 'laiton', 8); L.rev([(12, 424), (14, 440), (12, 450), (3, 458)], (X, Y, 0), UZ, 'laiton', 12)   # sifflet
L.boite(X-52, X+52, Y-9, Y+9, 398, 404, G); [L.rev([(8, 0), (8, 16)], (X+u, Y, 402), UZ, 'fonte', 10) for u in (-48, 48)]; L.cyl((X-48, Y, 424), (X+48, Y, 424), 2.4, 'acier', 8); L.rev([(16, -6), (16, 6)], (X+48, Y, 424), UX, 'peinture_noire', 14)   # soupape à levier
# piquages : montée sous le plancher, départs aux bancs
L.tube(coudes([(X+40, Y+62, -4), (X+40, Y+62, 100), (X+40, Y+45, 100)], 18), 17, 'laine_laitier', 12); L.rev([(24, -3), (24, 3)], (X+40, Y+62, 5), UZ, 'fonte', 12)
for s in (-1, 1):
    L.tube(coudes([(X+s*60, Y+10, 80), (X+s*112, Y+10, 80), (X+s*112, Y+55, 27), (X+s*150, Y+55, 27)], 16), 9, 'cuivre', 10); L.rev([(12, -3), (12, 3)], (X+s*72, Y+10, 80), UX, G, 10)
    L.rev([(16, 0), (17, 2), (16, 4)], (X+s*112, Y-8, 80), -UY, 'peinture_rouge', 14); L.cyl((X+s*112, Y+10, 80), (X+s*112, Y-10, 80), 2.6, 'acier', 6)
# lyre de dilatation au flanc
L.tube(coudes([(X-58, Y-22, 120), (X-100, Y-22, 120), (X-100, Y-22, 230), (X-58, Y-22, 230)], 22), 8, 'laine_laitier', 10)
L.col(X-70, X+70, Y-70, Y+70, 0, 385); L.fin(); Rc.fin()
def cadran_(p, n, r, val):
    L = Lot('Manometre'); n = V3(n).normalized(); p = V3(p); u = V3((-n.y, n.x, 0)).normalized()
    L.rev([(r*1.15, -3), (r*1.18, 3), (r*1.02, 5)], p, n, LM, 16, False); L.rev([(r*1.2, 2.6), (.1, 2.6)], p, n, 'email_blanc', 16, False)
    for k in range(9): t = math.radians(225-33.7*k); c = p+n*3.4+u*cos(t)*r*.78+UZ*sin(t)*r*.78; L.boite(-1, 1, -1, 1, -1, 1, 'encre_rouge' if k > 6 else 'encre', T=Matrix.Translation(c))
    t = math.radians(225-270*val); L.barreau(p+n*4, p+n*4+u*cos(t)*r*.7+UZ*sin(t)*r*.7, 2, 1, 'encre', haut=n); L.rev([(2.6, 0), (2, 2)], p+n*3, n, 'laiton', 8); L.fin()
cadran_((X-24, Y-62, 176), (-.34, -.94, 0), 19, .62); cadran_((X+26, Y-62, 164), (.36, -.93, 0), 12, .35)
horloge_tambours(pan((X, Y-66, 0)), 0, 296, valeur=417, rangs=3, r=24, l=26, tours=.03, sail=20, puissance=50)
vapeur((X+48, Y, 458), (0, 0, 1), 1.0, .3, 1.6, 'vapeur', .08); vapeur((X-48, Y, 424), (-1, 0, .5), .4, .12, 1.0, 'vapeur', .2)
ancre('interaction', (X-28, Y-100, 120), (0, -1, 0), action='lire_pression')
ancre('poste', (X-130, Y-40, 0), (1, 0, 0), metier='veinier')
# bancs à Veine : on tient la Veine, dos au chaud, face au puits
for k, x in enumerate((-420, X-260, 1710)):
    banc_veine(pan((x, 905 if k < 1 else Y+69, 0)), 0, 260 if k == 0 else 200 if k == 1 else 170, graine=k)
# retour de la Veine : rampe basse entre les bancs
L = Lot('Veine_basse')
for x0, x1, y in ((-655, -135, 919), (X-150+0, X-150, Y+83), (X+390, 1570, Y+83)):
    if x1 > x0+5: L.cyl((x0, y, 27), (x1, y, 27), 11, 'laine_laitier', 10); [L.rev([(13, -3), (13, 3)], (q, y, 27), UX, 'fonte', 10) for q in np.arange(x0+10, x1, 80)]; L.col(x0, x1, y-14, y+14, 0, 42)
for x, y in ((-655, 919), (-135, 919), (1570, Y+83)): L.tube(coudes([(x, y, 27), (x, y+22, 27), (x, y+22, -6)], 10), 10, 'laine_laitier', 10); L.rev([(16, 0), (16, 4)], (x, y+22, -1), UZ, 'fonte', 12)
L.fin()
vapeur((-135, 935, 8), (0, 0, 1), .3, .12, .5, 'vapeur', .15)

# =============================================== 7. LE PRÉAU (abri d'attente à toit de zinc)
PX0, PX1, PY0, PY1 = 1380., 2180., 1530., 1900.
for i, x in enumerate((PX0, PX0+260, PX0+540, PX1)):
    C_ = Lot('Poteau_preau_%d' % i)
    for y_, h_ in ((PY0, 270 if i else 262), (PY1, 330)):
        C_.rev([(15, -1), (15, 6), (8.5, 20), (7, h_-16), (11, h_-8), (11, h_)], (x, y_, 0), UZ, 'fonte', 8, False)
        for z_ in (108, h_-44): C_.rev([(8, z_-3), (10.5, z_), (8, z_+3)], (x, y_, 0), UZ, G, 8, False)
        for q_ in (-1, 1): C_.barreau((x, y_, h_-46), (x+q_*40, y_, h_-4), 4, 3, G, haut=UY)
        C_.col(x-9, x+9, y_-9, y_+9, 0, h_)
    C_.fin()
L = Lot('Toit_preau'); Rp = Lot('Rivets_preau')
za, zb = 272., 334.
for x in (PX0, PX0+260, PX0+540, PX1):
    L.barreau((x, PY0-50, za-4), (x, PY1+30, zb+6), 8, 12, G); L.barreau((x, PY0, za-28), (x, (PY0+PY1)/2, (za+zb)/2-8), 4, 4, G); L.barreau((x, PY1, za-4), (x, (PY0+PY1)/2, (za+zb)/2-8), 4, 4, G)
for k in range(14):
    x0 = PX0-50+k*(PX1-PX0+100)/14; x1 = x0+(PX1-PX0+100)/14-1.5
    dy = 0 if k != 9 else 70
    m = 'zinc' if k not in (4, 11) else (R_ if k == 4 else 'verre')
    q = [(x0, PY0-70+dy, za+4-70*(zb-za)/(PY1-PY0)+dy*(zb-za)/(PY1-PY0)), (x1, PY0-70+dy, za+4-70*(zb-za)/(PY1-PY0)+dy*(zb-za)/(PY1-PY0)), (x1, PY1+34, zb+12), (x0, PY1+34, zb+12)]
    L.add(m, q+[(a, b, c-2.5) for a, b, c in q], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (2, 6, 7, 3), (1, 5, 6, 2), (3, 7, 4, 0)])
    L.barreau((x0, PY0-70, za+6-70*.17), (x0, PY1+34, zb+14), 4, 4, 'zinc')
L.boite(PX0-50, PX1+50, PY1+30, PY1+46, zb-4, zb+10, 'zinc'); L.boite(PX0-52, PX1+52, PY0-82, PY0-68, za-16, za-6, 'cuivre', '+z'); L.boite(PX0-52, PX1+52, PY0-82, PY0-80, za-10, za-2, 'cuivre')
for x in (PX0-44, PX1+44): L.tube(coudes([(x, PY0-74, za-12), (x, PY0-74, za-40), (x+(8 if x < PX0 else -8), PY0-2, za-60), (x+(8 if x < PX0 else -8), PY0-2, 4)], 16), 4, 'cuivre', 8)
# lanterneau et cheminée de poêle
L.boite(PX0+120, PX0+440, PY0+150, PY0+240, 298, 336, 'peinture_verte', '-z'); L.boite(PX0+128, PX0+432, PY0+147, PY0+150, 304, 330, 'verre_ambre'); L.boite(PX0+110, PX0+450, PY0+136, PY0+254, 336, 344, 'zinc'); [L.boite(x-1.5, x+1.5, PY0+145, PY0+147, 304, 330, G) for x in range(int(PX0+170), int(PX0+420), 50)]
# brasero-poêle sous l'abri et sa cheminée à travers le toit
bx, by = PX1-90, PY0+230
L.rev([(26, 0), (30, 8), (34, 30), (36, 70), (30, 92), (14, 100)], (bx, by, 0), UZ, 'fonte', 14); L.cyl((bx, by, 98), (bx, by, 400), 9, 'fer_noir', 10); L.rev([(15, 0), (16, 4), (8, 14)], (bx, by, 396), UZ, 'tole', 10); L.rev([(12, 0), (12, 3)], (bx, by, 318), UZ, G, 10)
L.boite(bx-11, bx+11, by-37.5, by-34, 36, 56, ('braise', .8), '+y'); [L.boite(bx+u-1.2, bx+u+1.2, by-39, by-37, 34, 58, G) for u in (-7, 0, 7)]; L.col(bx-36, bx+36, by-36, by+36, 0, 100)
# vitrage au vent du nord : panneaux rayés, un remplacé par une tôle d'affiche
for i in range(6):
    x0 = PX0+20+i*105; x1 = x0+100
    if x0 > bx-80: break
    m = R_ if i == 3 else 'vitre_sale'; L.boite(x0, x1, PY1-2, PY1-.5, 64, 214, m); [L.boite(u-2, u+2, PY1-4, PY1+1, 40, 224, G) for u in (x0, x1)]; L.boite(x0, x1, PY1-3, PY1+.5, 40, 64, 'peinture_verte'); L.boite(x0, x1, PY1-3, PY1+.5, 214, 222, G)
    if i == 3: Rp.rivets([(u, PY1-2, z) for u in (x0+10, x1-10) for z in (74, 140, 204)], (0, -1, 0), 1.8, 'acier', True)
L.col(PX0+20, PX0+20+105*5, PY1-4, PY1+2, 0, 222)
# banc du préau
x0, x1 = PX0+40, PX1-190
L.boite(x0, x1, PY1-52, PY1-14, 44, 49, 'fonte'); L.boite(x0, x1, PY1-16, PY1-10, 66, 96, 'fonte'); [L.boite(x-3, x+3, PY1-50, PY1-12, 0, 44, G, '-z') for x in np.linspace(x0+20, x1-20, 5)]; [L.boite(x, x+44, PY1-48, PY1-20, 49, 49.6, 'acier_poli', '-z') for x in (x0+60, x0+250)]
L.col(x0, x1, PY1-54, PY1-8, 0, 49)
L.fin(); Rp.fin()
for x in (x0+82, x0+272, x0+420): ancre('assise', (x, PY1-34, 49.6), (0, -1, 0), dossier=True)
vapeur((bx, by, 414), (0, 0, 1), .5, .2, 1.0, 'fumee', 0); lampe((bx, by-60, 50), 45, (1., .42, .12), 3.5, groupe='atelier')
lanterne((PX0+260, (PY0+PY1)/2, 302.5), 20, 110, 9, groupe='rue'); lanterne((PX0+540, (PY0+PY1)/2, 302.5), 20, 90, 8)
L = Lot('Affiches_preau'); L.boite(PX0+140, PX0+240, PY1-6, PY1-1.5, 110, 180, 'email_blanc'); L.boite(PX0+344, PX0+420, PY1-6, PY1-1.5, 120, 176, 'tole'); L.fin()
panneau('aff_neuf_dos', (PX0+190, PY1-6.5, 145), (0, -1, 0), 80); panneau('aff_nuit', (PX0+382, PY1-6.5, 148), (0, -1, 0), 55)

# =============================================== 8. LONGUES-VUES À JETONS
def longue_vue(p, n, k):
    """longue-vue à jetons : socle, boîte à sous, fourche, tube incliné qui regarde par-dessus la rambarde"""
    n = V3(n).normalized(); u = n.cross(UZ); Mx = pan((p[0], p[1], -1.2), n); L = Lot('Longue_vue_%d' % k, Mx)
    L.rev([(17, 0), (18, 5), (9, 14), (6.4, 46), (8, 50), (6.4, 54), (5.6, 112), (9, 118)], (0, 0, 0), UZ, 'fonte', 8, False)
    L.boite(-13, 13, -13, 13, 4, 7, G)
    L.boite(-11, 11, 3, 18, 66, 100, ['fonte', 'peinture_rouge', 'peinture_verte'][k % 3]); L.boite(-6, 6, 18, 19, 92, 95, LM); L.boite(-4, 4, 18.1, 19.2, 93, 94, 'trou'); L.boite(-7, 7, 18, 19.4, 70, 82, LM, '-y'); L.rivets([(u_, 18.4, z) for u_ in (-8, 8) for z in (69, 97)], (0, 1, 0), 1.2, LM, True)
    for s in (-1, 1): L.boite(s*13-1.6, s*13+1.6, -3, 3, 116, 138, LM); L.rev([(4, 0), (5, 3), (2, 5)], (s*14.6, 0, 134), UX*s, G, 8)
    L.cyl((-13, 0, 120), (13, 0, 120), 3, G, 8); L.cyl((-13, 0, 134), (13, 0, 134), 2.6, 'acier', 6)
    d = V3((0, -cos(.16), -sin(.16))) if k % 4 != 3 else V3((0, -cos(.35), sin(.35)))
    o = V3((0, 0, 134)); L.rev([(8.4, -30), (8.4, -18), (7.2, -16), (8, 24), (10.6, 26), (10.6, 40), (11.4, 41), (11.4, 46)], o, d, LM if k % 3 else 'laiton', 9, False); L.rev([(11.5, 0), (.1, .4)], o+d*44, d, 'verre', 9, False); L.rev([(8.6, 1), (4.4, -1), (5.4, -8), (6.4, -9)][::-1], o-d*30, d, 'peinture_noire', 8); L.rev([(9, -2), (9, 2)], o+d*-6, d, 'laiton', 9)
    L.col(-15, 15, -12, 20, 0, 140); L.fin()
    ancre('interaction', Mx@V3((0, 34, 130)), n, action='longue_vue', jetons=1)
for k, (x, y, n) in enumerate(((-2620, 56, (0, -1, 0)), (-1700, 52, (0, -1, 0)), (-620, 54, (0, -1, 0)), (420, 52, (0, -1, 0)), (1400, 58, (0, -1, 0)), (2620, 54, (0, -1, 0)), (XW+56, 560, (-1, 0, 0)), (XW+54, 1960, (-1, 0, 0)))): longue_vue((x, y, 0), n, k)
L = Lot('Tarifs_vue')
for x, y, n in ((-1660, 12, (0, -1, 0)), (1440, 12, (0, -1, 0)), (XW+12, 610, (-1, 0, 0))):
    Mx = pan((x, y, 0), n); L.boite(-19, 19, -3, 3, 74, 94, 'fonte', T=Mx); panneau('tarif_jetons', Mx@V3((0, 4.6, 84)), (-V3(n)), 30)
L.fin()

# =============================================== 9. SOCLES, BORNE DE REMONTAGE, COFFRE À CENDRE, MÂT
def socle(p, h, r, k, vide=True):
    L = Lot('Socle_%d' % k, Matrix.Translation(V3(p))); L.boite(-r*1.25, r*1.25, -r*1.25, r*1.25, 0, 14, 'pierre', '-z'); L.boite(-r, r, -r, r, 14, h-12, ('brique', .5), '-z+z'); L.boite(-r*1.18, r*1.18, -r*1.18, r*1.18, h-12, h, 'pierre')
    for u in (-1, 1):
        for v in (-1, 1): L.boite(u*r*1.02-3, u*r*1.02+3, v*r*1.02-3, v*r*1.02+3, 14, h-12, G, '-z')
    L.boite(-r*.7, r*.7, -r-2.4, -r, h*.42, h*.68, LM, '+y'); L.rivets([(u*r*.6, -r-2.8, z) for u in (-1, 1) for z in (h*.46, h*.64)], (0, -1, 0), 1.2, G, True)
    if vide:
        for u in (-1, 1):
            for v in (-1, 1): L.cyl((u*r*.55, v*r*.55, h), (u*r*.55, v*r*.55, h+12), 2.4, R_, 6); L.boite(u*r*.55-4, u*r*.55+4, v*r*.55-4, v*r*.55+4, h, h+3, R_)
        L.boite(-r*.5, r*.3, -r*.45, r*.5, h, h+1.2, ('cendre', .4), '-z')
    else:                                                                 # une sphère armillaire : le seul objet qui reste entier
        L.rev([(16, 0), (6, 6), (5, 22), (9, 29)], (0, 0, h), UZ, LM, 10)
        for ax in ((1, 0, 0), (0, 1, 0), (.5, .2, 1)):
            A_ = repere((0, 0, h+62), ax); L.tube([A_@V3((36*cos(t), 36*sin(t), 0)) for t in np.linspace(0, 2*pi, 21)], 2, 'laiton' if ax[2] < 1 else LM, 5)
        L.rev([(.5, -10), (9, -6), (11, 0), (9, 6), (.5, 10)], (0, 0, h+62), UZ, 'cuivre', 12); L.cyl((-42, -18, h+30), (42, 18, h+94), 1.6, 'acier', 6); L.cyl((0, 0, h+26), (0, 0, h+100), 1.8, 'acier', 6)
    L.col(-r*1.25, r*1.25, -r*1.25, r*1.25, 0, h); L.fin()
socle((-1540, 620, 0), 92, 38, 0, False); socle((1060, 480, 0), 60, 34, 1); socle((2420, 700, 0), 110, 30, 2)
ancre('interaction', (-1540, 540, 80), (0, -1, 0), action='lire_plaque')
# borne de remontage (VIL-ARCHI-MOB-03) : roue 48, pignon 12, capot ouvert
bx, by = 2460., 1180.
L = Lot('Borne_fut'); L.rev([(20, 0), (22, 6), (15, 14), (14, 100), (18, 104), (16, 110), (4, 118)], (bx, by, 0), UZ, 'fonte', 14); L.boite(bx-22, bx+22, by-24, by-14, 56, 108, 'fonte', '+y') if False else None
L.boite(bx-20, bx+20, by-19, by-14.5, 46, 106, 'peinture_noire'); L.boite(bx-22, bx+22, by-30, by-12, 104, 112, G); L.col(bx-20, bx+20, by-20, by+20, 0, 118); L.fin()
Mx = pan((bx, by-24, 0)); _roue_dentee('Roue_borne', Mx, (-6, -3, 78), (0, -1, 0), .4, 48, 2.4, LM, .15, x=UX); _roue_dentee('Pignon_borne', Mx, (6, -3, 78), (0, -1, 0), .4, 12, 2.4, 'acier', -.6, phase=pi/12, x=UX)
L = Lot('Manivelle_borne', Mx); L.barreau((-6, -9, 78), (-26, -9, 78), 4, 2.4, G, haut=UY); L.cyl((-26, -8, 78), (-26, -21, 78), 2.4, 'acier_poli', 8); L.cyl((-6, 6, 78), (-6, -10, 78), 1.4, 'acier', 8); anime(L.fin(), Mx, (-6, 0, 78), (0, -1, 0), 'tourne', .15, nom='manivelle_borne')
L = Lot('Cle_borne', Mx); L.cyl((6, 6, 78), (6, -8, 78), 1.2, 'acier', 6); L.boite(4.5, 7.5, -11, -7, 76.5, 79.5, 'acier'); L.fin()
L = Lot('Plaque_borne'); L.boite(bx-20, bx+20, by-18, by-15, 114, 132, 'fonte'); L.cyl((bx, by-16, 100), (bx, by-16, 116), 3, G, 6); L.fin()
panneau('cons_barillet_rue', (bx, by-18.4, 123), (0, -1, 0), 34); ancre('interaction', (bx-24, by-55, 78), (0, -1, 0), action='remonter_barillet')
# coffre à cendre de verglas, couvercle entrouvert, pelle enchaînée
cx_, cy_ = -2400., 2010.
L = Lot('Coffre_cendre'); L.boite(cx_-35, cx_+35, cy_-25, cy_+25, 0, 52, 'peinture_verte', '-z+z'); L.boite(cx_-31, cx_+31, cy_-21, cy_+21, 0, 34, ('cendre', .2), '-z')
for u in (-1, 1): L.boite(cx_+u*35-2, cx_+u*35+2, cy_-27, cy_+27, 0, 54, G, '-z')
Tc = Matrix.Translation((cx_, cy_+25, 52))@Matrix.Rotation(math.radians(-48), 4, 'X'); L.boite(-37, 37, -52, 0, 0, 4, 'tole', T=Tc); L.boite(-8, 8, -54, -50, 1, 5, LM, T=Tc)
L.barreau((cx_+46, cy_-10, 2), (cx_+40, cy_+4, 76), 3.4, 3.4, G); L.boite(cx_+36, cx_+58, cy_-22, cy_-2, 0, 3, 'tole'); L.tube([(cx_+35, cy_, 46), (cx_+42, cy_-4, 30), (cx_+43, cy_-3, 60)], .8, 'acier', 4)
L.col(cx_-37, cx_+37, cy_-27, cy_+27, 0, 54); L.fin(); ancre('interaction', (cx_, cy_-50, 54), (0, -1, 0), action='prendre_cendre')
depot(cx_-60, cx_+60, cy_-55, cy_-30, 0, 5, 'cendre', 11)
# main courante de brume, le long de la traversée nord
L = Lot('Main_courante')
for x0, x1 in ((-2620, -1600), (-1380, -240), (280, 1020), (1180, 2560)):
    n = max(1, round((x1-x0)/300))
    for i in range(n+1): x = x0+(x1-x0)*i/n; L.cyl((x, 2236, 0), (x, 2236, 100), 2.6, G, 6); L.rev([(6, -1), (3, 4)], (x, 2236, 0), UZ, G, 6)
    L.cyl((x0-6, 2236, 100), (x1+6, 2236, 100), 2, LM, 8)
    for x in np.arange(x0+100, x1-20, 300): L.rev([(3.2, -5), (3.2, 5)], (x, 2236, 100), UX, 'laiton', 6)
    L.col(x0, x1, 2233, 2239, 0, 102)
L.fin()
# mât de brume au nord-ouest : trompe, drapeau de tôle, haubans
mx_, my_ = -1600., 2010.
L = Lot('Mat_brume'); L.rev([(24, 0), (26, 8), (13, 24), (10, 190), (7, 380), (6, 410)], (mx_, my_, 0), UZ, 'fonte', 10)
for z in (120, 250, 370): L.rev([(12, -4), (12, 4)], (mx_, my_, z), UZ, G, 10)
L.boite(mx_-60, mx_+60, my_-3, my_+3, 366, 372, G)
for s in (-1, 1): L.tube([(mx_+s*56, my_, 369), (mx_+s*130, my_+40, 4)], .9, 'acier', 4); L.rev([(8, 0), (3, 8)], (mx_+s*130, my_+40, 0), UZ, G, 8)
o = V3((mx_, my_, 338)); d = V3((-.85, -.52, .06)).normalized(); L.rev([(6, 0), (6, 30), (8, 46), (14, 66), (26, 80), (34, 86)], o, d, 'cuivre', 14, False); L.tube(coudes([(mx_, my_-12, 4), (mx_, my_-12, 326), (mx_-6, my_-6, 338)], 9), 3.2, 'cuivre', 8)
L.add('tole_rouillee', [(mx_+6, my_, 404), (mx_+86, my_, 392), (mx_+66, my_, 378), (mx_+86, my_, 364), (mx_+6, my_, 372)], [(0, 1, 2), (0, 2, 4), (2, 3, 4), (2, 1, 0), (4, 2, 0), (4, 3, 2)])
L.rev([(8, 408), (9, 418), (2, 430)], (mx_, my_, 0), UZ, 'laiton', 8); L.col(mx_-26, mx_+26, my_-26, my_+26, 0, 410); L.fin()
ventilateur((mx_+2, my_-38, 0), 24, 190, (0, -1, 0), 1.4)
vapeur(tuple(o+d*92), tuple(d), .7, .25, 1.4, 'vapeur', .05)
panneau('coup_grand_froid', (mx_, my_-17, 150), (0, -1, 0), 40)
L = Lot('Plaque_mat'); L.boite(mx_-23, mx_+23, my_-16, my_-13.5, 136, 164, 'email_blanc'); L.boite(mx_-4, mx_+4, my_-14, my_-8, 146, 154, G); L.fin()
# accessoires : burettes abandonnées, seau, rouleau de chaîne, outils de riveur
L = Lot('Menu_objets')
for x, y, m in ((-505, 850, 'cuivre'), (-231, 846, 'laiton'), (1722, 772, 'fer_blanc'), (-1500, 540, 'fer_blanc')):
    L.rev([(7, 0), (7.4, 12), (3, 16), (2.4, 20)], (x+80, y+30, -1), UZ, m, 9); L.tube([(x+80, y+30, 10), (x+92, y+24, 26)], .9, m, 4)
L.rev([(17, 0), (21, 34), (22, 35)], (-1120, 1010, 0), UZ, 'tole', 12); L.rev([(20.6, 30), (.1, 30)], (-1120, 1010, 0), UZ, ('charbon', .2), 12, False); L.tube([(-1141, 1010, 34), (-1120, 996, 52), (-1099, 1010, 34)], .8, 'acier', 4)
for k in range(4): L.tube([(380+(30-k*3)*cos(t), 1050+(30-k*3)*sin(t), 2+k*3.4) for t in np.linspace(0, 2*pi, 13)], 2, 'fer_noir', 4)
L.barreau((-285, 1110, 2), (-205, 1150, 2), 5, 3, G); L.boite(-214, -196, 1140, 1164, 0, 10, 'fer_noir')
L.fin()
# lanternes de rive sur potences, entre les réverbères posés par le jeu
def potence(p, n, k):
    Mx = pan((p[0], p[1], -1.2), n); L = Lot('Potence_%d' % k, Mx); L.rev([(9, 0), (9, 8), (4.4, 14), (4, 240), (5.4, 244)], (0, 0, 0), UZ, 'fonte', 9); L.tube(lissage([(0, 0, 236), (0, -6, 270), (0, -34, 276), (0, -52, 260)], 8), 2.2, G, 6); L.tube([(0, -3, 214), (0, -22, 232), (0, -14, 250), (0, -2, 246)], 1.2, G, 5); L.col(-7, 7, -7, 7, 0, 240); L.fin()
    lanterne(Mx@V3((0, -52, 263.5)), 14, 95, 9)
potence((-2780, 110, 0), (-.7, -.7, 0), 0); potence((-250, 100, 0), (0, -1, 0), 1); potence((1780, 100, 0), (0, -1, 0), 2); potence((XW+70, 1180, 0), (-1, 0, 0), 3)
# =============================================== 10. LA CHÈVRE DE LEVAGE : elle remonte les paniers de la rue par-dessus la rambarde
hx, hy = 2790., 340.
L = Lot('Chevre'); Rh = Lot('Rivets_chevre')
L.boite(hx-34, hx+34, hy-34, hy+34, -1, 12, 'fonte', '-z'); [L.boulon((hx+u*26, hy+v*26, 12), UZ, 3.4, G) for u in (-1, 1) for v in (-1, 1)]
for u in (-12, 12):
    L.boite(hx+u-3, hx+u+3, hy-9, hy+9, 10, 400, G); L.rivets([(hx+u, hy-9.4, z) for z in range(40, 396, 48)], (0, -1, 0), 2, G, True)
for z in range(60, 340, 72): L.barreau((hx-12, hy-7, z), (hx+12, hy-7, z+60), 4, 1.4, G, haut=UY)
tip = V3((hx, -92, 398)); tail = V3((hx, hy+150, 392))
for u in (-7, 7):
    L.barreau((hx+u, hy+150, 362), (hx+u, -92, 398), 5, 12, 'peinture_rouge')
    L.barreau((hx+u, hy, 438), (hx+u, -80, 402), 2.6, 2.6, G); L.barreau((hx+u, hy, 438), (hx+u, hy+142, 366), 2.6, 2.6, G)
    L.barreau((hx+u, hy, 220), (hx+u, 70, 370), 4, 8, G)
L.boite(hx-10, hx+10, hy-4, hy+4, 394, 440, G); L.rev([(5, 440), (8, 446), (.4, 454)], (hx, hy, 0), UZ, 'laiton', 8)
L.boite(hx-26, hx+26, hy+120, hy+170, 310, 362, 'fonte'); L.boite(hx-28, hx+28, hy+136, hy+154, 306, 366, R_)     # contrepoids de gueuses
L.rev([(16, -9), (16, -5), (11, -3), (11, 3), (16, 5), (16, 9)], (hx, -92, 398), UX, 'bronze', 14)
L.tube([(hx, hy+10, 180), (hx, -76, 414), (hx, -108, 398), (hx, -108, 20)], .9, 'acier', 5)
L.rev([(2, 0), (6, 8), (3, 14)], (hx, -108, 8), UZ, G, 8)
L.tube([(hx, -108, 10), (hx-32.5, -108, -21)], .6, 'acier', 4); L.tube([(hx, -108, 10), (hx+32.5, -108, -21)], .6, 'acier', 4)
L.rev([(22, -70), (32, -22), (33, -20)], (hx, -108, 0), UZ, 'tole', 12, False); L.rev([(22, -68), (.1, -68)], (hx, -108, 0), UZ, 'tole', 12); L.rev([(29.6, -38), (.1, -34)], (hx, -108, 0), UZ, ('charbon', .2), 12, False)
L.col(hx-20, hx+20, hy-14, hy+14, 0, 430); L.col(hx-34, hx+34, hy-34, hy+34, 0, 12); L.fin(); Rh.fin()
# treuil à engrenages derrière le mât, roues vers le puits
ty = hy+92
L = Lot('Flasques_treuil'); [L.boite(hx+u-3, hx+u+3, ty-30, ty+30, -1, 128, 'fonte') for u in (-30, 30)]; L.cyl((hx-34, ty, 100), (hx+34, ty, 100), 16, 'tole', 14); L.boite(hx-33, hx+33, ty-30, ty-24, 40, 108, 'fonte'); L.col(hx-33, hx+33, ty-30, ty+30, 0, 128); L.fin()
_roue_dentee('Roue_treuil', Matrix(), (hx-4, ty-36, 100), (0, -1, 0), 2., 30, 6, LM, .12, x=UX)
_roue_dentee('Pignon_treuil', Matrix(), (hx-4, ty-36, 100-42), (0, -1, 0), 2., 12, 6, 'acier', -.3, phase=pi/12, x=UX)
L = Lot('Manivelle_treuil'); L.cyl((hx-4, ty-30, 58), (hx-4, ty-47, 58), 2.4, 'acier', 8); L.barreau((hx-4, ty-47, 58), (hx-28, ty-47, 58), 5, 3, G, haut=UY); L.cyl((hx-28, ty-47, 58), (hx-28, ty-60, 58), 2.6, 'laiton', 8); anime(L.fin(), Matrix(), (hx-4, ty-47, 58), (0, -1, 0), 'tourne', .3, nom='manivelle_treuil')
L = Lot('Axes_treuil'); L.cyl((hx-4, ty-30, 100), (hx-4, ty-36, 100), 4, 'acier', 8); L.fin()
ancre('interaction', (hx-60, ty-40, 60), (1, 0, 0), action='tourner_treuil'); ancre('poste', (hx-90, ty-40, 0), (1, 0, 0), metier='monteur_de_paniers')
L = Lot('Plaque_chevre'); L.boite(hx-15, hx+15, hy-12, hy-8, 150, 190, LM); L.fin(); panneau('cons_je_monte', (hx, hy-12.4, 170), (0, -1, 0), 28)

# =============================================== 11. LE PORTIQUE DE PESÉE, à l'arrivée de la passerelle : on lit la charge avant d'aller au puits
qx0, qx1, qy = -30., 230., 330.
L = Lot('Portique'); Rh = Lot('Rivets_portique')
for x in (qx0, qx1):
    L.boite(x-18, x+18, qy-18, qy+18, -1, 14, 'pierre', '-z')
    for u in (-7, 7): L.boite(x+u-2.4, x+u+2.4, qy-8, qy+8, 12, 300, G, '-z')
    for k, z in enumerate(range(20, 290, 46)): L.barreau((x-7, qy-8, z), (x+7, qy-8, z+46) if k % 2 == 0 else (x+7, qy-8, z-0.1), 3, 1.2, G, haut=UY); L.boite(x-9, x+9, qy-9, qy+9, z-2, z+2, G)
    L.boite(x-12, x+12, qy-12, qy+12, 296, 306, 'fonte'); L.rev([(8, 306), (10, 314), (5, 326), (.4, 338)], (x, qy, 0), UZ, 'laiton', 10); L.col(x-10, x+10, qy-10, qy+10, 0, 300)
arc = [(qx0+(qx1-qx0)*k/12, qy, 300+74*sin(pi*k/12)) for k in range(13)]
for a, b in zip(arc, arc[1:]): L.barreau(a, b, 12, 6, G)
L.barreau((qx0, qy, 262), (qx1, qy, 262), 12, 6, G)
for k in range(1, 12, 2): L.barreau((arc[k][0], qy, 262), arc[k], 4, 3, G, haut=UY); L.barreau((arc[k][0], qy, 262), arc[k+1], 4, 3, G, haut=UY)
Rh.rivets([(a[0], qy-6, a[2]) for a in arc[1:-1]], (0, -1, 0), 2.4, LM, True)
xm = (qx0+qx1)/2
L.rev([(46, -5), (50, 0), (46, 5)], (xm, qy, 318), -UY, LM, 24, False); L.rev([(48.6, 0), (.1, 0)], (xm, qy-2, 318), -UY, 'email_blanc', 24, False); L.rev([(48.6, 0), (.1, 0)], (xm, qy+2, 318), UY, 'email_blanc', 24, False)
for k in range(9): t = math.radians(225-33.75*k); m_ = 'encre_rouge' if k > 6 else 'encre'; L.barreau((xm+34*cos(t), qy-2.7, 318+34*sin(t)), (xm+43*cos(t), qy-2.7, 318+43*sin(t)), 3, 1.6, m_, haut=UY)
L.barreau((xm, qy-4.4, 318), (xm-32, qy-4.4, 296), 4, 1.6, 'encre', haut=UY); L.rev([(5, 2), (4, 6)], (xm, qy-2, 318), -UY, 'laiton', 10)
L.boite(xm-44, xm+44, qy-10, qy-6, 226, 258, LM); [L.boite(xm+u-1.5, xm+u+1.5, qy-8, qy-4, 256, 264, G) for u in (-34, 34)]
L.fin(); Rh.fin()
panneau('cons_plancher', (xm, qy-10.4, 242), (0, -1, 0), 42)
lanterne((qx0, qy-26, 262), 14, 85, 8); L = Lot('Bras_lanterne_portique'); L.barreau((qx0, qy-6, 262), (qx0, qy-28, 262), 3, 3, G); L.fin()

# =============================================== 12. CE QUI TRAÎNE : regards, fûts d'huile, chantier de riveur, fanal de Veine
L = Lot('Regards')
for x, y, rr, m in ((-1780, 1650, 34, 'fonte'), (-430, 1420, 28, 'fonte'), (320, 1180, 40, 'tole_rouillee'), (1500, 800, 30, 'fonte'), (1950, 1150, 34, 'fonte'), (-2350, 1250, 26, 'tole_rouillee'), (820, 2000, 30, 'fonte')):
    L.rev([(rr+6, -1), (rr+5, .9), (rr, 1.1), (rr-1, .2)], (x, y, 0), UZ, 'fer_noir', 10, False); L.rev([(rr-1, 1), (.1, 1)], (x, y, 0), UZ, m, 10, False)
    for k in (-1, 0, 1): L.boite(x-rr*.7, x+rr*.7, y+k*rr*.4-1.4, y+k*rr*.4+1.4, .6, 1.7, 'fonte', '-z')
    L.rivets([(x+rr*.8*cos(t), y+rr*.8*sin(t), 1) for t in (.8, 2.4, 3.9, 5.5)], UZ, 1.6, 'laiton_mat', True)
L.fin()
L = Lot('Futs')
for x, y, m, h in ((2470, 1650, 'peinture_rouge', 88), (2540, 1610, 'tole', 88), (2500, 1565, 'tole_rouillee', 70), (-2500, 1600, 'peinture_verte', 88)):
    L.rev([(29, -1), (30, 3), (30, h-3), (29, h), (24, h-2)], (x, y, 0), UZ, m, 10, False); L.rev([(24, h-2), (.1, h-2)], (x, y, 0), UZ, m, 10, False)
    for z in (h*.3, h*.7): L.rev([(30, z-2), (32, z), (30, z+2)], (x, y, 0), UZ, 'fer_noir', 10, False)
    L.rev([(4, h-2), (4, h+2)], (x+12, y, 0), UZ, 'laiton', 8); L.col(x-30, x+30, y-30, y+30, 0, h)
L.fin()
# le chantier du riveur : tréteaux, tôle neuve qui attend, brasero à rivets
L = Lot('Chantier'); x, y = 1560., 1220.
for u in (-60, 60):
    for v in (-22, 22): L.barreau((x+u, y+v*1.6, -1), (x+u, y+v*.4, 70), 4, 4, G)
    L.boite(x+u-4, x+u+4, y-20, y+20, 68, 74, G)
L.boite(x-82, x+82, y-26, y+26, 73, 76, 'tole'); L.rivets([(x+u, y+v, 76) for u in range(-70, 80, 46) for v in (-18, 18)], UZ, 1.8, 'fer_noir', True)
L.barreau((x-30, y-8, 77), (x+8, y+2, 77), 3, 3, 'acier'); L.boite(x+4, x+22, y-4, y+8, 75.5, 84, 'fer_noir')
L.rev([(16, -1), (6, 14), (18, 34), (22, 52)], (x+128, y, 0), UZ, 'fer_noir', 10, False); L.rev([(21.8, 48), (.1, 50)], (x+128, y, 0), UZ, ('braise', .7), 10, False)
L.col(x-84, x+84, y-36, y+36, 0, 78); L.col(x+106, x+150, y-22, y+22, 0, 52); L.fin()
vapeur((x+128, y, 58), (0, 0, 1), .3, .12, .6, 'braises', 0); ancre('poste', (x, y-70, 0), (0, 1, 0), metier='riveur'); ancre('interaction', (x, y-45, 76), (0, -1, 0), action='examiner_tole')
chasse_roue((2806, 1480, -1)); chasse_roue((-2812, 1280, -1))

# =============================================== 13. LA VIGIE DES SEPT FUMÉES (le sommet : un bras et un disque par cheminée)
TX, TY = 980., 1830.
L = Lot('Vigie'); Rg = Lot('Rivets_vigie')
L.boite(TX-175, TX+175, TY-175, TY+175, -1, 16, 'pierre', '-z'); L.boite(TX-158, TX+158, TY-158, TY+158, 16, 98, 'brique', '-z+z'); L.boite(TX-170, TX+170, TY-170, TY+170, 98, 114, 'pierre')
for u in (-1, 1):
    for v in (-1, 1): L.boite(TX+u*158-9, TX+u*158+9, TY+v*158-9, TY+v*158+9, 16, 98, 'fonte', '-z')
L.boite(TX-46, TX+46, TY-162, TY-157, 16, 92, 'peinture_rouge', '+y'); Rg.rivets([(TX+u, TY-162.4, z) for u in (-38, 38) for z in (24, 54, 84)], (0, -1, 0), 2.2, LM, True)
hz = lambda z: 146-(146-84)*(z-114)/(716-114)
for u in (-1, 1):
    for v in (-1, 1):
        L.barreau((TX+u*hz(114), TY+v*hz(114), 114), (TX+u*hz(716), TY+v*hz(716), 716), 17, 17, G)
        L.boite(TX+u*146-17, TX+u*146+17, TY+v*146-17, TY+v*146+17, 112, 124, 'fonte', '-z')
NIV = (116, 316, 516, 712)
for z0_, z1_ in zip(NIV, NIV[1:]):
    a0, a1 = hz(z0_), hz(z1_)
    for k in range(4):
        T_ = Matrix.Translation((TX, TY, 0))@Matrix.Rotation(k*pi/2, 4, 'Z'); n_ = T_.to_3x3()@V3((0, -1, 0))
        L.barreau(T_@V3((-a1, -a1, z1_)), T_@V3((a1, -a1, z1_)), 9, 7, 'fonte')
        L.barreau(T_@V3((-a0, -a0, z0_)), T_@V3((a1, -a1, z1_)), 5.5, 2.4, G, haut=n_); L.barreau(T_@V3((a0, -a0-3, z0_)), T_@V3((-a1, -a1-3, z1_)), 5.5, 2.4, R_ if (k, z0_) == (0, 316) else G, haut=n_)
        Rg.rivets([T_@V3((q*a1*.94, -a1-6, z1_)) for q in (-1, 1)], n_, 3.2, LM, True)
# échelle à crinoline sur la face est
for q in (-20, 20): L.barreau((TX+hz(114)+26, TY+q, 114), (TX+hz(716)+40, TY+q, 830), 4, 4, G)
for z in range(140, 720, 34): x_ = TX+hz(z)+26+14*(z-114)/600; L.cyl((x_, TY-20, z), (x_, TY+20, z), 1.6, 'acier', 5, False)
for z in (330, 440, 550, 660): x_ = TX+hz(z)+26+14*(z-114)/600; L.tube([(x_, TY-20, z), (x_+40, TY-28, z), (x_+52, TY, z), (x_+40, TY+28, z), (x_, TY+20, z)], 1.4, G, 4); L.barreau((TX+hz(z), TY, z), (x_, TY, z), 3, 3, G)
# galerie et guérite vitrée, allumée
O8 = lambda r, z: [pol(r, pi/8+k*pi/4, z, (TX, TY)) for k in range(8)]
L.prisme([(p[0], p[1]) for p in O8(168, 0)], 12, 'plaque_sol', Matrix.Translation((0, 0, 716)), True)
for k in range(8):
    a, b = V3(O8(162, 728)[k]), V3(O8(162, 728)[(k+1) % 8]); L.cyl(a, a+UZ*104, 2.8, G, 5); L.barreau(a+UZ*104, b+UZ*104, 7, 5, LM); L.barreau(a+UZ*52, b+UZ*52, 3, 2, G); L.barreau(a, b+UZ*104, 2.4, 1.4, G)
    L.barreau(pol(hz(560)*1.3, pi/8+k*pi/4, 590, (TX, TY)), pol(150, pi/8+k*pi/4, 716, (TX, TY)), 7, 6, 'fonte')
    c, d = V3(O8(108, 728)[k]), V3(O8(108, 728)[(k+1) % 8]); mid = c.lerp(d, .5); n_ = V3((mid.x-TX, mid.y-TY, 0)).normalized(); Mx = pan((mid.x, mid.y, 0), n_); l = (d-c).length
    L.boite(-l/2, l/2, -2, 3, 728, 806, V, T=Mx); L.boite(-l/2+5, l/2-5, -3.4, -2, 738, 796, ('tole', .5) if k % 3 else R_, '+y', T=Mx)
    L.boite(-l/2, l/2, -.5, .5, 806, 936, 'verre_ambre', '-z+z-x+x', T=Mx); L.boite(-1.6, 1.6, -2.4, 2.4, 806, 936, G, '-z+z', T=Mx); L.boite(-l/2, l/2, -3, 3, 936, 958, V, T=Mx); L.boite(-l/2-2, l/2+2, -6, 3, 803, 811, LM, T=Mx)
    L.cyl(c, c+UZ*230, 6, 'fonte', 6, False)
L.rev([(150, 952), (152, 964), (112, 990), (64, 1038), (24, 1070), (12, 1084)], (TX, TY, 0), UZ, 'zinc', 8, False)
for k in range(8): L.tube([pol(r, pi/8+k*pi/4, z+2, (TX, TY)) for r, z in ((152, 964), (112, 990), (64, 1038), (24, 1070))], 3, 'cuivre', 4)
# mât des sept bras, face au sud : disque rouge levé = la cheminée fume, disque noir couché = elle est froide
L.cyl((TX, TY, 1075), (TX, TY, 1390), 9, 'fonte', 8); L.rev([(30, -16), (34, -8), (34, 8), (30, 16)], (TX, TY, 1150), UY, 'laiton_mat', 14); L.rev([(12, 16), (8, 26)], (TX, TY, 1150), -UY, G, 8)
L.fin(); Rg.fin()
for k in range(7):
    t = math.radians(-6+32*k); froid = k in (1, 5); u_ = V3((cos(t), 0, sin(t))); o = V3((TX, TY-18-(k % 2)*4, 1150)); R7 = 232 if k % 2 else 205
    A = Lot('Bras_fumee_%d' % k); A.barreau(o, o+u_*R7, 9, 4, G, haut=UY); A.barreau(o, o-u_*48, 14, 5, 'fonte', haut=UY)
    w_ = V3((-u_.z, 0, u_.x)); P0 = o+u_*(R7-74); P1 = o+u_*(R7+34)
    A.barreau(P0, P1, 46, 3, 'peinture_noire' if froid else 'peinture_rouge', haut=UY)
    A.barreau(o+u_*(R7+8)+V3((0, -2, 0)), o+u_*(R7+20)+V3((0, -2, 0)), 46.5, 1.6, 'email_blanc', haut=UY)
    for q_ in (-23, 23): A.barreau(P0+w_*q_, P1+w_*q_, 3.4, 5, LM, haut=UY)
    A.barreau(P1-w_*24, P1+w_*24, 3.4, 5, LM, haut=UY)
    for i in range(k+1): c_ = o+u_*(R7-64+i*10); A.boite(c_.x-3.4, c_.x+3.4, c_.y-3.4, c_.y-1, c_.z-3.4, c_.z+3.4, 'email_blanc')
    A.fin() if froid else anime(A.fin(), Matrix(), (TX, o.y, 1150), (0, 1, 0), 'bat', .025+.006*k, .11+.02*k, k*.9, nom='bras_fumee_%d' % k)
A = Lot('Anemometre')
for k in range(3): t = k*2*pi/3; c = V3((TX+70*cos(t), TY+70*sin(t), 1376)); A.barreau((TX, TY, 1376), c, 4, 4, G); d_ = V3((-sin(t), cos(t), 0)); A.rev([(2, -16), (17, -6), (21, 6)], c, d_, 'cuivre', 10, False)
A.rev([(14, 1360), (10, 1392), (.4, 1412)], (TX, TY, 0), UZ, 'laiton', 8); anime(A.fin(), Matrix(), (TX, TY, 1376), (0, 0, 1), 'tourne', .45, nom='anemometre')
boite_col((TX, TY, 57), (350, 350, 114))
for u in (-1, 1): boite_col((TX+u*122, TY, 215), (44, 290, 200))
train_mural(pan((TX-92, TY-158.6, 0), (0, -1, 0)), 0, 58, dents=(14, 26), angles=(8.,), tours=.3, m=2., marge=7, detail=0)
L = Lot('Tringle_vigie'); L.cyl((TX-40, TY-150, 110), (TX-12, TY-22, 1150), 3, 'acier', 6); [L.boite(TX-40+28*q-7, TX-40+28*q+7, TY-150+128*q-7, TY-150+128*q+7, 110+1040*q-5, 110+1040*q+5, 'bronze') for q in (.2, .58)]; L.fin()
lampe((TX, TY, 890), 190, (1., .66, .28), 16, groupe='signal'); L = Lot('Lampe_vigie'); L.cyl((TX, TY, 1085), (TX, TY, 905), 1.6, 'bitume', 5); _ampoule(L, (TX, TY, 905), -UZ, 7); L.boite(TX-40, TX+40, TY-30, TY+30, 728, 800, 'fonte'); L.fin()
lampe((TX, TY-200, 140), 60, (1., .6, .25), 5, groupe='atelier'); ancre('interaction', (TX, TY-205, 90), (0, -1, 0), action='lire_fumees'); ancre('poste', (TX-230, TY-120, 0), (1, 0, 0), metier='guetteur_de_fumees')

# =============================================== 14. LA MACHINE DE LA VEINE : volant de 2,8 m, vapeur prise à la colonne, rendue à la vigie
MX, MY = 1350., 720.
machine_a_volant(pan((MX, MY, 0)), 0, 0, r=140., y=0., tours=.3, cote=1, detail=1)
boite_col((MX+95, MY-6, 45), (510, 84, 90)); boite_col((MX, MY, 150), (300, 40, 290))
L = Lot('Garde_machine')
for x in np.arange(MX-170, MX+371, 90): L.cyl((x, MY-66, -1), (x, MY-66, 96), 2.6, G, 5); L.rev([(4, 96), (5.4, 101), (.4, 107)], (x, MY-66, 0), UZ, 'laiton', 6)
L.cyl((MX-170, MY-66, 96), (MX+370, MY-66, 96), 2.8, LM, 8); L.cyl((MX-170, MY-66, 50), (MX+370, MY-66, 50), 1.4, G, 5); L.col(MX-174, MX+374, MY-70, MY-62, 0, 100); L.fin()
depot(MX-60, MX+120, MY-56, MY-30, 0, 2., 'cendre', 3)
L = Lot('Vapeur_haute')
L.tube(coudes([(X+40, Y, 300), (X+140, Y, 340), (1230, Y-10, 340), (1590, MY, 340), (1590, MY, 190)], 28), 11, 'laine_laitier', 8)
L.tube(coudes([(1230, Y-10, 340), (1230, TY, 340), (TX+112, TY, 340)], 40), 10, 'laine_laitier', 8)
for q in ((1230, 1085), (1230, 1520)): L.cyl((q[0], q[1], -1), (q[0], q[1], 330), 5, 'fonte', 8); L.rev([(12, -1), (6, 8)], (q[0], q[1], 0), UZ, 'fonte', 8); L.boite(q[0]-16, q[0]+16, q[1]-4, q[1]+4, 322, 330, G); L.col(q[0]-8, q[0]+8, q[1]-8, q[1]+8, 0, 330)
for q in ((900, Y-6, 340), (1230, 1260, 340)): L.rev([(14, -3), (14, 3)], q, UX if q[1] < 900 else UY, 'fonte', 10)
L.tube(coudes([(1660, MY, 130), (1760, MY, 130), (1760, MY, 520)], 24), 13, 'tole', 9); L.rev([(17, 512), (20, 530), (12, 540)], (1760, MY, 0), UZ, 'fer_noir', 9); L.cyl((1760, MY, -1), (1760, MY, 140), 6, 'fonte', 6); L.col(1746, 1774, MY-14, MY+14, 0, 190); L.fin()
vapeur((1760, MY, 548), (0, 0, 1), .8, .35, 1.6, 'vapeur', .5)
panneau('prop_veine', (MX+95, MY-69.5, 74), (0, -1, 0), 34); L = Lot('Plaque_machine'); L.boite(MX+75, MX+115, MY-68, MY-66, 62, 86, LM); L.fin()
ancre('interaction', (MX+95, MY-115, 90), (0, 1, 0), action='graisser')

# =============================================== 15. LA TABLE DES SEPT CHEMINÉES, incrustée dans le sol, et la voie des paniers
QX, QY = -360., 1500.
L = Lot('Rose_sol')
def anneau_plat(r0, r1, z, m, n=28):
    V_ = [pol(r, k*2*pi/n, z, (QX, QY)) for k in range(n) for r in (r0, r1)]
    L.add(m, V_, [(2*k, 2*k+1, (2*k+3) % (2*n), (2*k+2) % (2*n)) for k in range(n)])
anneau_plat(78, 320, .7, 'fonte'); anneau_plat(320, 346, 1.3, 'laiton_mat'); anneau_plat(196, 206, 1.1, 'laiton'); anneau_plat(78, 96, 1.3, 'laiton_mat')
for k in range(7):
    t = math.radians(-6+32*k)+0.; a, b, c = pol(96, t-.16, 0.9, (QX, QY)), pol(318, t, 0.9, (QX, QY)), pol(96, t+.16, 0.9, (QX, QY))
    L.add('cuivre' if k not in (1, 5) else 'peinture_noire', [a, b, c], [(0, 1, 2)])
    for i in range(k+1): q = pol(362, t+(i-k/2)*.032, 0, (QX, QY)); L.boite(q[0]-4, q[0]+4, q[1]-4, q[1]+4, .4, 2, LM, '-z')
for k in range(7): t = math.radians(186+28*k); L.barreau(pol(100, t, 1.2, (QX, QY)), pol(316, t, 1.2, (QX, QY)), 5, 1, 'acier')
L.rev([(52, -1), (44, 10), (22, 26), (20, 78), (28, 86), (68, 92), (70, 100), (62, 103)], (QX, QY, 0), UZ, 'fonte', 14); L.rev([(63, 102), (.1, 106)], (QX, QY, 0), UZ, 'laiton_mat', 20, False)
for k in range(7): t = math.radians(-6+32*k); q = pol(44, t, 0, (QX, QY)); L.rev([(6.5, 104), (4.5, 124 if k % 2 else 132), (5.6, 126 if k % 2 else 134)], (q[0], q[1], 0), UZ, 'cuivre', 8); L.barreau((QX, QY, 107), (q[0], q[1], 107), 2, 1, 'encre')
L.col(QX-55, QX+55, QY-55, QY+55, 0, 108); L.fin()
ancre('interaction', (QX, QY-100, 106), (0, -1, 0), action='lire_plaque')
L = Lot('Voie_paniers')
for y in (952, 1000): L.boite(-640, 2560, y-2.6, y+2.6, -.4, 4, 'acier', '-z')
for x in range(-620, 2560, 92): L.boite(x-7, x+7, 932, 1020, -1, 1.2, 'fer_noir', '-z')
for x, s_ in ((-640, -1), (2560, 1)): L.boite(x-6, x+6, 946, 1006, 0, 18, 'peinture_rouge', '-z')
L.fin()
L = Lot('Wagonnet'); wx = 240.
for x in (wx-48, wx+48):
    for y in (952, 1000): L.rev([(17, -4), (17, 4), (10, 5)], (x, y, 21), UY, 'fer_noir', 12); L.rev([(4, -7), (4, 7)], (x, y, 21), UY, LM, 6)
    L.cyl((x, 944, 21), (x, 1008, 21), 2.6, 'acier', 6, False)
L.boite(wx-76, wx+76, 938, 1014, 30, 40, 'fonte')
for x, y, m, h in ((wx-42, 962, 'tole', 58), (wx+2, 990, 'peinture_verte', 46), (wx+46, 966, 'tole_rouillee', 70)):
    L.rev([(19, 0), (24, h*.8), (23, h), (19, h-3)], (x, y, 40), UZ, m, 10, False); L.rev([(23.8, h-12), (.1, h-2)], (x, y, 40), UZ, ('charbon', .2), 10, False); L.tube([(x-22, y, 40+h), (x, y, 40+h+22), (x+22, y, 40+h)], 1.2, 'acier', 4)
L.barreau((wx+76, 952, 36), (wx+104, 952, 96), 3.4, 3.4, G); L.barreau((wx+76, 1000, 36), (wx+104, 1000, 96), 3.4, 3.4, G); L.cyl((wx+104, 946, 96), (wx+104, 1006, 96), 2.6, 'laiton', 8)
L.col(wx-76, wx+106, 938, 1014, 0, 100); L.fin()

# ancres de circulation
for k, (x, y) in enumerate(((-2700, 220), (100, 220), (2700, 220), (-2700, 2120), (100, 2120), (2700, 2120))): ancre('chemin', (x, y, 0), id='bv%d' % k, liens=['bv1,bv3', 'bv0,bv2,bv4', 'bv1,bv5', 'bv0,bv4', 'bv3,bv1,bv5', 'bv4,bv2'][k])
ancre('poste', (260, 150, 0), (0, -1, 0), metier='regardeur_du_puits')

exporter(dict(titre='Belvédère des Presses', resume='Place haute de tôle et de pavés de laitier au-dessus du carrefour : grande lunette, kiosque à huile, colonne de détente, préau et bancs à Veine', fiche='docs/ville/architecture/structures-et-passerelles.md'), au_sol=False, taille=(5800, 2400, 1510))
