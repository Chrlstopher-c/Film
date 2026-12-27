"""Moule-nid (BES-MEN-CHAIN-01) : atelier clandestin de la menuaille, collé à la bride de l'Artère (axe à z = 540, y = -75).
Trois corps : la tête (boîte de tôle, poinçons et tambour à nu, barillet, soupape, trémie évasée), la jambe (monte-limaille à dix-huit godets, chaîne mobile, tamis rotatif à mi-hauteur), le pied (engrenages, tiroir, chatière, balance, clé).
Vapeur : bride -> piquage -> soupape à levier -> cliquet -> barillet -> tambour et arbre de descente (couples coniques) -> bout carré à 4 cm où boivent les rats ; le carré de remontage à 1,3 m reprend le même arbre. Échappement : col de cygne au-dessus de la soupape.
Chaleur : bride -> selle -> plateau d'étamage. L'effort descend par les quatre cornières du monte-limaille jusqu'à la semelle boulonnée ; la selle ne fait que plaquer."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import Lot; from machines import anime, _roue_dentee; from export import exporter
demarrer('moule_nid', 'structure')
sin, cos, pi, rad = math.sin, math.cos, math.pi, math.radians
YA, HA = -75., 540.                                    # axe de l'Artère
alea = np.random.default_rng(417)
def arc(t, r, x=0.): return V3((x, YA+r*cos(rad(t)), HA+r*sin(rad(t))))
def nrm(t): return V3((0, cos(rad(t)), sin(rad(t))))
def denture(nom, m, z, ep, Mx, mat, parent, bras=5):   # roue légère (20 triangles par dent), calée sur le pivot
    return _roue_dentee(nom, Mx, (0, 0, 0), (0, 0, 1), m, z, ep, mat, 0., x=(1, 0, 0), parent=parent, bras=bras)
def vis6(L, p, n, r, mat='acier'): L.boite(-r, r, -r, r, -.2, r*1.1, mat, '-z', repere(p, n, float(alea.random()*1.5)))
def YZ(x): return base3((x, 0, 0), UY, UX)             # plan en travers : X local = y, Y local = z
def XZ(y): return base3((0, y, 0), UX, UY*-1) if False else Matrix(((1,0,0,0),(0,0,-1,y),(0,1,0,0),(0,0,0,1)))   # plan de face : X = x, Y = z, Z = -y

# ================= 1. LA SELLE : tôle emboutie cintrée sur la conduite, couronnes nues bleuies
L = Lot('Selle')
def bande_arc(t0, t1, r0, r1, x0, x1, mat, n=8):
    T = np.linspace(t0, t1, n+1); V = []
    for t in T: V += [tuple(arc(t, r, x)) for r, x in ((r0, x0), (r0, x1), (r1, x1), (r1, x0))]
    F = [(i*4+j, i*4+4+j, i*4+4+(j+1) % 4, i*4+(j+1) % 4) for i in range(n) for j in range(4)]
    L.add(mat, V, [f[::-1] for f in F]+[(0, 1, 2, 3), tuple(n*4+k for k in (3, 2, 1, 0))])
bande_arc(-33, 33, 41.2, 43., -17, 17, ('tole_rouillee', .3), 10)
for x in (-13.5, 13.5):                                   # les deux couronnes de la bride, nues : acier bleui puis brun
    bande_arc(-30, 30, 40.6, 45.6, x-2, x+2, ('acier', .35), 9)
    for t in (-25, -9, 8, 24): vis6(L, arc(t, 45.6, x), nrm(t), 1.25, 'fer_noir')
bande_arc(-30, 30, 40.4, 45., -11.3, -10.9, 'cuivre', 9)   # joint recuit qui dépasse
for t in (-30, 30):                                        # étriers à vis : ce qui tient vraiment le nid
    for x in (-17.6, 17.6):
        L.barreau(arc(t, 44, x), (x, -31.5, HA+(t/30)*18), 2.2, 1., 'fer_noir', UX)
    L.cyl(arc(t, 44.2, -21.2), arc(t, 44.2, 21.2), .55, 'acier', 6)
    for x in (-19, 19): vis6(L, arc(t, 44.2, x), UX*(1 if x > 0 else -1), 1.1, 'bronze')
L.boite(-12, 12, -33.6, -31, 500, 562, ('tole', .45))                    # âme de la selle
for z in (504, 535, 558):
    for x in (-9.5, 9.5): vis6(L, (x, -31, z), UY, .8)
L.boite(-5, 5, -34, -32.6, 532, 548, 'acier')
L.fin()

# ================= 2. LA BOÎTE : 40 x 25 x 30, fond percé, fenêtre au dos sur le plateau d'étamage
BX, BY0, BY1, BZ0, BZ1 = 20., -31.6, -6.6, 500., 530.
L = Lot('Boite'); T1, T2, T3 = ('tole', .55), ('tole_rouillee', .4), ('fer_noir', .35)
L.boite(-BX, BX, BY0, BY0+.7, BZ0, BZ1, T3)                                # paroi contre la selle
for s in (-1, 1): L.boite(s*BX-(.7 if s > 0 else 0), s*BX+(.7 if s < 0 else 0), BY0, BY1, BZ0, BZ1, T1 if s < 0 else ('acier', .5))
for a, b, c, d in ((-BX, -12, BZ0, BZ1), (11, BX, BZ0, BZ1), (-12, 11, BZ0, 508), (-12, 11, 524, BZ1)): L.boite(a, b, BY1-.7, BY1, c, d, T1)   # dos à fenêtre
for x in (-6.5, -1, 4.8): L.cyl((x, BY1-.3, 507), (x+alea.uniform(-.5, .5), BY1-.3, 525), .35, 'fer_noir', 5)
for a, b in (((-12.6, 508), (11.6, 508)), ((-12.6, 524), (11.6, 524))): L.boite(a[0], b[0], BY1-.2, BY1+.5, a[1]-.7, a[1]+.7, 'fer_noir')
for x in (-12, 11): L.boite(x-.7, x+.7, BY1-.2, BY1+.45, 508, 524, 'fer_noir')
# fond : deux rives et une traverse autour des trappes de la chaîne et du rat
for a, b, c, d in ((-BX, -18.5, BY0, BY1), (-12.5, -10, BY0, BY1), (10, BX, BY0, BY1), (-10, 10, BY0, -18), (-10, 10, -8, BY1), (-18.5, -12.5, BY0, -25), (-18.5, -12.5, -14, BY1)): L.boite(a, b, c, d, BZ0, BZ0+.8, T2)
for a, b, c, d in ((-BX, BX, BY0, -18), (-BX, -16, -18, BY1), (14, BX, -18, BY1)): L.boite(a, b, c, d, BZ1-.8, BZ1, T2)   # dessus, ouvert sur la trémie
for s in (-1, 1):                                                          # cornières d'angle
    for y in (BY0, BY1): L.boite(s*BX-1.1, s*BX+.35 if s > 0 else s*BX+1.1, y-.35 if y == BY0 else y-1.1, y+1.1 if y == BY0 else y+.35, BZ0-.4, BZ1+.4, 'fer_noir') if s > 0 else L.boite(s*BX-.35, s*BX+1.1, y-.35 if y == BY0 else y-1.1, y+1.1 if y == BY0 else y+.35, BZ0-.4, BZ1+.4, 'fer_noir')
    L.rivets([(s*BX+s*.05, y, z) for y in np.arange(-28.5, -8, 6.4) for z in (502, 528)], UX*s, .55, 'bronze' if s < 0 else 'acier', True)
    L.rivets([(s*BX+s*.05, y, z) for y in (BY0+1.6, BY1-1.6) for z in np.arange(507, 527, 8.)], UX*s, .55, 'acier', True)
L.rivets([(x, BY1+.05, z) for x in np.arange(-17, 18, 6.8) for z in (502.4, 527.6)], UY, .55, 'acier', True)
L.rivets([(x, y, BZ0) for x in (-16, 12, 17) for y in np.arange(-29, -7, 10.)], -UZ, .55, 'acier', True)
L.boite(12.4, 18.6, BY1, BY1+.5, 509, 521, ('fer_blanc', .35))             # pièce taillée dans une gamelle
L.rivets([(x, BY1+.5, z) for x in (13.4, 17.6) for z in (510, 520)], UY, .5, 'cuivre', True)
L.boite(-20.55, -20, -26, -14, 505, 522, ('cuivre', .5))
L.rivets([(-20.55, y, z) for y in (-24.8, -15.2) for z in (506.3, 520.7)], -UX, .5, 'acier', True)
for k, y in enumerate((-27, -23, -19, -15)): L.boite(20, 20.35, y, y+1.6, 511-k % 2, 519, 'trou')   # ouïes
for z in (505.5, 524.5): L.rev([(1, 0), (1, 2.4)], (-BX-.6, -8.5, z), UZ, 'bronze', 7)   # gonds de la trappe de flanc
L.boite(-20.9, -20, -9.6, -7.4, 505, 527, 'fer_noir')
L.col(-BX, BX, BY0, BY1, BZ0, BZ1)
L.fin()
# plateau d'étamage sur la paroi chaude, braise de l'étain
L = Lot('Plateau')
L.boite(-9, 17, -31, -20.5, 505, 507, ('acier', .4)); [L.boite(a, b, c, d, 507, 508.4, ('acier', .3)) for a, b, c, d in ((-9, 17, -31, -30), (-9, 17, -21.5, -20.5), (-9, -8, -30, -21.5), (16, 17, -30, -21.5))]
L.boite(-8, 16, -30, -21.5, 507, 507.5, ('fer_blanc', .1))                  # bain d'étain
L.boite(-8, 16, -31, -30.4, 508.6, 510, ('lueur', .5))
for x in (-7, 15): L.barreau((x, -31, 500.4), (x, -21, 505.2), 1.4, .8, 'fer_noir', UX)
for i, x in enumerate((-4, 3, 9.5)): L.rev([(2.1, 0), (2.3, 1.2), (1.5, 2.4)], (x, -25.5-i % 2, 507.4), UZ, 'laiton', 8)   # coques embouties
L.boite(-18.5, -12, -30.5, -28, 512, 514, 'fer_noir')
L.fin()
L = Lot('Coulures')                                                        # l'étain qui a débordé des années
def coulure(p, l, r=.55, mat='fer_blanc'):
    p = V3(p); L.tube([p, p+V3((.15, 0, -l*.5)), p+V3((-.1, 0, -l))], r*.55, mat, 4); L.rev([(r*.2, 0), (r, -r*1.6), (r*.35, -r*2.3)][::-1], p+V3((-.1, 0, -l+r)), UZ, mat, 5)
for x, y, l in ((-7, -8, 5), (-4.5, -7, 2.4), (13, -7.2, 7), (16, -12, 3), (-19, -22, 4), (8, -28, 2.5)): coulure((x, y, BZ0+.4), l)
for x, l in ((-2, 9), (1, 4), (6.5, 13)): coulure((x, BY1+.45, 507.6), l, .6)
coulure((20.2, -24, 505), 6); coulure((-20.3, -29, 508), 10, .45)
L.fin()
lampe((3, -26, 517), 9., (1., .55, .2), 1.8, groupe='atelier')

# ================= 3. LA MACHINE À NU : quatre poinçons, tambour à cames, barillet, rochet
YT, ZT = -19., 566.; XP = (-11., -5., 1., 7.)
L = Lot('Bati')
L.boite(-15.5, 11.5, -26, -12, BZ1-.2, 533, 'fonte'); L.boite(-13.5, 9.5, -23.5, -14.5, 533, 537.5, ('acier', .35))   # porte-matrices
for x in XP:
    L.rev([(1.7, 0), (2.2, .2), (2.2, .9), (1.5, .9)], (x, YT, 537.3), UZ, 'bronze', 8); L.rev([(1.35, 0), (1.35, .5)], (x, YT, 537.9), UZ, 'trou', 8)
for x in (-14.4, 10.4):
    for y in (-24.6, -13.4): L.boite(x-.8, x+.8, y-.8, y+.8, 533, 550, 'fer_noir')
L.boite(-15.6, 11.6, -26, -12, 549, 551.4, ('fonte', .4))                    # guide des poinçons
for x in XP: L.rev([(1.5, 0), (1.5, 1.2)], (x, YT, 550.9), UZ, 'bronze', 8)
for x in (-15.3, 12.2):
    plaque('Flasque', [[(-31, 529.5), (-8, 529.5), (-8, 537), (-15.8, 568), (-19, 570.5), (-22.2, 568), (-31, 546)], [(-28, 533.5), (-27, 543), (-18, 559), (-13, 540), (-13, 533.5)][::-1]], 1.4, YZ(x), 'fonte', .12)
    L.rev([(2.6, -1.1), (2.6, 1.1)], (x, YT, ZT), UX, 'bronze', 10); graisseur((x, YT, ZT+2.5), UZ, .55)
    for y, z in ((-27, 533), (-12, 533)): vis6(L, (x+(.8 if x > 0 else -.8), y, z), UX*(1 if x > 0 else -1), .9)
L.boite(-16, 13, -33, -30, 544, 547, 'fer_noir'); L.boite(-16, 13, -33, -30, 560, 563, 'fer_noir')   # reprise sur l'âme de la selle
for x in (-15.3, 12.2): L.boite(x-.7, x+.7, -31, -28, 544, 563, 'fer_noir')
L.fin()
tambour = pivot('tambour', (0, YT, ZT), axe=(1, 0, 0))
def came(t): return 3.6+2.4*max(0., cos(4*t))**2
PH = [rad(a) for a in (0, 22.5, 45, 67.5)]
with pris(tambour):
    L = Lot('Tambour'); L.cyl((-21, YT, ZT), (16.6, YT, ZT), 1.25, 'acier_poli', 8)
    for x, ph in zip(XP, PH):
        c = [(YT+came(t-ph)*cos(t), ZT+came(t-ph)*sin(t)) for t in np.arange(28)*2*pi/28]; L.prisme(c, 2.6, ('acier', .25), YZ(x-1.3), True)
        L.rev([(2.3, -.5), (2.3, .5)], (x+2, YT, ZT), UX, 'laiton_mat', 8)
    L.fin()
poincons = []
def zfol(ph, a): return ZT-came(-pi/2-a-ph)-1.2                              # galet sous la came, tambour tourné de a
for i, (x, ph) in enumerate(zip(XP, PH)):
    p = pivot(f'poincon_{i}', (x, YT, 550)); z = zfol(ph, 0); poincons.append(p)
    with pris(p):
        L = Lot('Poincon'); L.rev([(1.2, -1), (1.2, 1)], (x, YT, z), UX, 'bronze', 9); L.boite(x-1.4, x-.8, YT-.8, YT+.8, z-2.4, z+.9, 'fer_noir'); L.boite(x+.8, x+1.4, YT-.8, YT+.8, z-2.4, z+.9, 'fer_noir')
        L.boite(x-1.5, x+1.5, YT-1, YT+1, z-3.4, z-2, 'acier'); L.cyl((x, YT, z-18.5), (x, YT, z-3), .75, 'acier_poli', 7); L.cyl((x, YT, z-21), (x, YT, z-18), 1.15, 'acier', 7, r2=1.3)
        L.rev([(1.4, 0), (1.4, 1)], (x, YT, 552.6), UZ, 'laiton', 7); L.fin()
# barillet et sa paire de roues, côté -X
denture('Pignon_tambour', .4, 12, 1.4, base3((-18, YT, ZT), UY, UX*-1), 'acier', tambour)
Ay, Az = YT+7.2*cos(rad(-20)), ZT+7.2*sin(rad(-20))
barillet = pivot('barillet', (-18, Ay, Az), axe=(1, 0, 0))
M2 = base3((-18, Ay, Az), UY, UX*-1); denture('Roue_barillet', .4, 24, 1.1, M2@Matrix.Rotation(rad(6), 4, 'Z'), 'laiton', barillet, 8)
with pris(barillet):
    L = Lot('Barillet')
    L.rev([(5.6, 0), (6.2, .4), (6.2, 4.4), (5.6, 4.8), (4.8, 4.8), (4.8, 1.2)], (-18.8, Ay, Az), -UX, ('laiton_mat', .3), 16, False); L.rev([(4.9, 0), (.1, .05)], (-20, Ay, Az), -UX, ('fer_noir', .2), 14, False)
    L.tube([(-21.6, Ay+(.7+3.5*k/44)*cos(k*.5), Az+(.7+3.5*k/44)*sin(k*.5)) for k in range(45)], .28, 'acier_poli', 4)
    L.cyl((-17, Ay, Az), (-25, Ay, Az), .8, 'acier', 6); L.boite(-25, -23.8, Ay-.9, Ay+.9, Az-.9, Az+.9, 'bronze')
    for k in range(5): vis6(L, (-23.6, Ay+5.4*cos(k*1.26), Az+5.4*sin(k*1.26)), -UX, .5)
    L.fin()
L = Lot('Bras_barillet'); L.barreau((-16.4, YT, ZT-4), (-16.4, Ay, Az), 2., 1.2, 'fer_noir', UX); L.rev([(1.6, -.8), (1.6, .8)], (-16.4, Ay, Az), UX, 'bronze', 8); L.boite(-17, -15, -20, -18, 560, 564, 'fer_noir')
L.tube([(-24.6, Ay, Az), (-24.6, -8, 551), (-19.8, -8, 543), (-19.8, -8, 530)], .45, 'fer_noir', 5); L.fin()
# rochet côté +X, cliquet et soupape voisine
with pris(tambour):
    c = []
    for k in range(16): a = k*2*pi/16; c += [(5.6*cos(a), 5.6*sin(a)), (4.3*cos(a+.05), 4.3*sin(a+.05))]
    plaque('Rochet', [c[::-1] if False else c, cercle(0, 0, 1.1, 8)], 1.1, base3((15, YT, ZT), UY, UX), 'acier', .08)
L = Lot('Soupape')
VX, VY, VZ = 21.5, -23., 551.
L.tube([(14, -37, 556), (21.5, -37, 556), (21.5, -28, 556), (21.5, VY, 554), (21.5, VY, VZ)], 1.1, 'cuivre', 7)   # piquage pris sous la bride
L.rev([(1.9, 0), (1.9, 1)], (15, -37, 556), UX, 'fer_noir', 8); L.boite(13, 16.5, -37.6, -33, 554, 558, 'fer_noir')
L.rev([(1.3, 0), (2.9, .6), (2.9, 7.4), (1.5, 8.6), (1.5, 10)], (VX, VY, VZ-6), UZ, 'bronze', 10)
for z in (VZ-4.5, VZ+.5): L.rev([(3.4, 0), (3.4, .8)], (VX, VY, z), UZ, 'acier', 10)
L.boite(17.5, 21, VY-1.5, VY+1.5, 529.6, 546, 'fer_noir'); L.boite(17.5, 21, VY-2.5, VY+2.5, 529.6, 531, 'fer_noir')
L.tube([(21.5, VY+2.5, 548), (21.5, -14, 548), (21.5, -10, 552), (21.5, -10, 571), (21.5, -10, 574), (20, -8, 576)], 1., 'cuivre', 7)   # col de cygne d'échappement
L.rev([(.9, 0), (1.9, 2.2), (1.6, 2.3)], (20.3, -8.4, 575.6), (-.6, .8, .7), ('cuivre', .6), 8, False)
for z in (556, 567): L.rev([(1.5, 0), (1.5, 1.1)], (21.5, -10, z), UZ, 'laiton_mat', 7)
L.boite(19.6, 23.4, VY-.4, VY+.4, VZ+3, VZ+9, 'acier'); L.fin()
P0 = (VX, VY, VZ+8)
L = Lot('Levier'); L.barreau((VX, -30, VZ+8), (VX, -9, VZ+8), 1.1, 1.3, 'acier_poli', UX); L.rev([(1, -1.6), (1, 1.6)], P0, UX, 'laiton', 8)
L.rev([(.4, 0), (2.4, .9), (2.6, 2.8), (1.8, 4.4), (.5, 4.8)], (VX, -28.5, VZ+3), UZ, 'fonte', 9); L.cyl((VX, -28.5, VZ+7), (VX, -28.5, VZ+9), .45, 'fer_noir', 5)
L.cyl((VX, -15, VZ+8), (17.4, -15, VZ+8), .45, 'acier', 5); L.barreau((17.4, -15, VZ+8.3), (15.6, -17.3, 570.6), .9, .7, 'acier', UX); L.boite(14.6, 16.4, -18.3, -16.6, 570, 571.8, 'fer_noir')   # tringle et cliquet
levier = pivot('levier', P0, axe=(1, 0, 0))
with pris(levier): L.fin()
vapeur((20, -8, 577), (-.2, .5, 1), debit=.5, taille=.08, vitesse=.9, rythme=.55)
vapeur((0, -34, 564), (0, 0, 1), debit=.5, taille=.25, vitesse=.25, genre='chaleur')
vapeur((6, -9, 529), (0, .3, 1), debit=.2, taille=.05, vitesse=.3, genre='fumee')

# ================= 4. LA JAMBE : quatre cornières, treillis, pignons, chaîne
GX, GY0, GY1, YC = 10.8, -23.6, -2.4, -13.
L = Lot('Cornieres')
for sx in (-1, 1):
    for y in (GY0, GY1):
        x = sx*GX; L.boite(x-1.2, x+1.2, y-.3, y+.3, 0, 501, ('fer_noir', .35)); L.boite(x+sx*.9-.3, x+sx*.9+.3, min(y, y+(1.6 if y == GY0 else -1.6)), max(y, y+(1.6 if y == GY0 else -1.6)), 0, 501, ('fer_noir', .35))
L.fin()
L = Lot('Treillis'); zz = [44, 112, 158, 236, 268, 352, 398, 498]
for k, (a, b) in enumerate(zip(zz, zz[1:])):
    for sx in (-1, 1):
        x = sx*(GX+.9); L.boite(x-.35, x+.35, GY0, GY1, a-.9, a+.9, ('tole', .4) if k % 3 else 'tole_rouillee')
        if (k, sx) in ((0, -1), (0, 1), (2, -1), (5, -1), (6, 1)):      # contreventements posés où ça a cédé, pas partout
            L.barreau((x, YC-sx*10, a+1), (x, YC+sx*10, b-1), 1.5, .6, ('fer_noir', .3), UX)
        L.rivets([(x+sx*.3, y, a) for y in (GY0+.6, GY1-.6)], UX*sx, .7, 'bronze' if k % 4 == 0 else 'acier', True)
    if k % 2 == 1: L.boite(-GX, GX, GY1-.3, GY1+.4, a-.8, a+.8, 'fer_noir'); L.rivets([(x, GY1+.4, a) for x in (-GX, GX)], UY, .6, 'acier', True)
for y in (GY0, GY1): L.boite(-GX, GX, y-.35, y+.35, 497, 501, 'fer_noir')
def rustine(x0, x1, a, b, m, y=None, rv=3):              # tôle de récupération, débordant d'un côté
    y = GY1+.45 if y is None else y
    L.boite(x0, x1, y, y+.6, a, b, m); L.rivets([(x, y+.6, z) for x in (x0+1.5, x1-1.5) for z in np.linspace(a+2.5, b-2.5, rv)], UY, .65, 'acier', True)
    for z in (a+(b-a)*.33, a+(b-a)*.67): L.boite(x0+.5, x1-.5, y+.5, y+.95, z-.5, z+.5, m)
rustine(-17, 8, 46, 104, ('tole_rouillee', .4)); rustine(-9, 17.5, 168, 214, ('zinc', .35)); rustine(-19, 4, 352, 396, ('tole_rouillee', .75)); rustine(-6, 14, 420, 444, ('fer_blanc', .5), rv=2)
for a, b, m, sx in ((330, 366, ('tole_rouillee', .4), -1), (118, 152, ('zinc', .4), 1), (404, 446, ('tole', .5), 1)):
    x = sx*(GX+1.5); L.boite(x-.3, x+.3, -16, GY1, a, b, m); L.rivets([(x+sx*.3, y, z) for y in (-14.5, -3.8) for z in np.linspace(a+2, b-2, 2)], UX*sx, .65, 'acier', True)
# trémie évasée sous la boîte : les godets y basculent, elle dit le métier de loin
for sx, m in ((-1, ('tole_rouillee', .35)), (1, ('zinc', .3))):
    A = [(sx*12.2, -23.4, 452), (sx*12.2, -2.6, 452), (sx*22.5, -1.2, 494+sx*2), (sx*20.5, -28, 497)]
    B = [(x-sx*.7, y, z) for x, y, z in A]; F = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    L.add(m, A+B, F if sx > 0 else [f[::-1] for f in F])
    L.tube([A[3], A[2], A[1], A[0], A[3]], .6, 'laiton' if sx > 0 else 'fer_noir', 4)
    for q in (.3, .75): L.rivets([V3(A[1]).lerp(V3(A[2]), q)+V3((sx*.1, 0, 0)), V3(A[0]).lerp(V3(A[3]), q)+V3((sx*.1, 0, 0))], UX*sx, .8, 'acier', True)
V = [(-12.6, -2.6, 452), (12.6, -2.6, 452), (17.4, -1.7, 473), (-16.4, -1.7, 471)]     # fond de la trémie côté ruelle
L.add(('tole', .5), V+[(x, y-.7, z) for x, y, z in V], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
L.tube([V[3], V[2]], .6, 'laiton', 4); L.rivets([(x, -1.7, z) for x in (-11, 0, 11) for z in (456,)], UY, .8, 'acier', True)
# éclisse sur une cornière fendue
L.boite(-GX-1.6, -GX+1.6, GY0-1, GY0-.3, 286, 308, 'acier'); [vis6(L, (-GX, GY0-1, z), -UY, .9, 'bronze' if z == 293 else 'fer_noir') for z in (289, 293, 301, 305)]
L.fin()
ZB, ZH, RC = 14., 486., 6.
L = Lot('Pignons')
for z in (ZB, ZH):
    L.cyl((0, GY0, z), (0, GY1, z), .8, 'acier_poli', 7)
    for y in (GY0, GY1): L.boite(-GX, GX, y-.6, y+.6, z-1.4, z+1.4, 'fonte'); L.rev([(2, -.9), (2, .9)], (0, y, z), UY, 'bronze', 8)
L.fin()
pignons = []
for k, z in enumerate((ZB, ZH)):
    p = pivot(f'pignon_chaine_{k}', (0, YC, z), axe=(0, 1, 0)); pignons.append(p)
    with pris(p):
        L = Lot('Pignon_chaine_tete'); c = []
        for i in range(12): a = i*2*pi/12; c += [((RC+.9)*cos(a), z+(RC+.9)*sin(a)), ((RC-.8)*cos(a+.2), z+(RC-.8)*sin(a+.2)), ((RC-.8)*cos(a+.33), z+(RC-.8)*sin(a+.33))]
        L.prisme(c, 1., 'acier', XZ(YC+.5), True); L.rev([(2.2, -1.6), (2.2, 1.6)], (0, YC, z), UY, 'bronze', 9)
        for i in range(3): L.rev([(1., -.7), (1., .7)], (3.4*cos(i*2.1), YC, z+3.4*sin(i*2.1)), UY, 'laiton', 6)
        L.fin()
H = ZH-ZB; LB = 2*H+2*pi*RC; NG = 18; PAS = LB/NG
def boucle(s):
    """position (x, z) du brin et angle du godet : monte en +x, redescend en -x"""
    s %= LB
    if s < H: return (RC, ZB+s), 0.
    s -= H
    if s < pi*RC: a = s/RC; return (RC*cos(a), ZH+RC*sin(a)), -a
    s -= pi*RC
    if s < H: return (-RC, ZH-s), -pi
    a = (s-H)/RC; return (-RC*cos(a), ZB-RC*sin(a)), -pi-a
PM = PAS/4                                               # motif de la chaîne : un maillon plein, un joint de laiton
L = Lot('Chaine_tours'); nt = int(pi*RC/(PM/2))+1
for z, a0 in ((ZH, 0.), (ZB, pi)):
    for i in range(nt):
        a, b = a0+i*pi/nt, a0+(i+1)*pi/nt
        L.barreau((RC*cos(a), YC, z+RC*sin(a)), (RC*cos(b), YC, z+RC*sin(b)), 1.6, .7, ('acier', .15), UY, False)
L.fin()
brins = []
for sens in (1, -1):
    br = pivot('brin_montant' if sens > 0 else 'brin_descendant', (sens*RC, YC, ZB)); brins.append((br, sens))
    z0 = ZB if sens > 0 else ZB+PM; n = int((H-PM)/PM)
    with pris(br):
        L = Lot('Brin')
        for i in range(n):
            z = z0+i*PM
            L.barreau((sens*RC, YC, z), (sens*RC, YC, z+PM*.64), 1.7, .8, ('acier', .15), UY, False)
            L.boite(sens*RC-1.5, sens*RC+1.5, YC-.6, YC+.6, z+PM*.64, z+PM, 'laiton_mat')
        L.fin()
godets = []
for i in range(NG):
    s0 = 9+i*PAS; (x, z), a = boucle(s0); R0 = Matrix.Translation((x, YC, z))@Matrix.Rotation(-a, 4, 'Y') if False else Matrix.Translation((x, YC, z))@Matrix.Rotation(a, 4, 'Y')
    p = pivot(f'godet_{i}', (x, YC, z)); q = pivot(f'charge_{i}', (x, YC, z), p); plein = boucle(s0)[0][0] > 0
    with pris(p):
        L = Lot('Godet', R0)
        o = [(.3, -6.), (5.6, -8.8), (5.6, 8.8), (.3, 6.)]; bas = [(.6, -4.2), (3.5, -6.), (3.5, 6.), (.6, 4.2)]
        V = [(u, v, 5.5) for u, v in o]+[(u, v, -8.5) for u, v in bas]+[(u*.86+.3, v*.86, 5.5) for u, v in o]+[(u*.86+.2, v*.86, -7.2) for u, v in bas]
        F = [(k, k+4, (k+1) % 4+4, (k+1) % 4) for k in range(4)]+[(4, 7, 6, 5)]+[(k, (k+1) % 4, (k+1) % 4+8, k+8) for k in range(4)]+[(k+8, (k+1) % 4+8, (k+1) % 4+12, k+12) for k in range(4)]+[(12, 13, 14, 15)]
        L.add(('zinc', 0. if i % 5 else .5) if i not in (4, 11) else ('cuivre', .2), V, F); L.boite(-.5, .6, -1.5, 1.5, -2, 2, 'fer_noir'); L.tube([(o[k][0], o[k][1], 5.5) for k in (0, 1, 2, 3)]+[(o[0][0], o[0][1], 5.5)], .75, ('laiton', 0.), 3); L.fin()
    with pris(q):
        L = Lot('Charge', R0); L.add(('laiton', 0.), [(.9, -5.2, 3.2), (4.8, -7.2, 3.), (4.7, 7., 3.4), (.8, 5., 3.1), (2.9, -.3, 10.+1.*sin(i*2.1))], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]); L.fin()
    godets.append((p, q, s0, x, z, a))
def pose_godets(av_):
    for p, q, s0, x, z, a in godets:
        (x1, z1), a1 = boucle(s0+av_); d = math.degrees(a1-a)
        placer(p, x1-x, 0, z1-z, ry=d)
        # à la descente le godet est vide : la charge rentre dans le fond
        vide = x1 < 0 or abs(x1) < RC-.01 and z1 < 200
        a0 = a
        R_ = Matrix.Rotation(a0, 4, 'Y')@V3((0, 0, -5. if vide else 0.)); placer(q, R_.x, 0, R_.z)
# état de repos : les godets du brin descendant sont vides
for p, q, s0, x, z, a in godets:
    if x < 0:
        v = Matrix.Rotation(a, 4, 'Y')@V3((0, 0, -5.)); q.matrix_local = Matrix.Translation(v); bpy.context.view_layer.update(); q['repos'] = [list(r) for r in q.matrix_local]
vides = {q.name for p, q, s0, x, z, a in godets if x < 0}
def pose_godets(av_):
    for p, q, s0, x, z, a in godets:
        (x1, z1), a1 = boucle(s0+av_); placer(p, x1-x, 0, z1-z, ry=math.degrees(a1-a))
        v0 = V3((0, 0, -5. if q.name in vides else 0.)); v1 = V3((0, 0, 0. if x1 > 0 else -5.)); d = Matrix.Rotation(a, 4, 'Y')@(v1-v0); placer(q, d.x, 0, d.z)

TZm, TXm, YR = 278., 17., GY1+1.5                        # tamis rotatif : prend la chaîne, trie la limaille
EA = .8*(28+16)/2; a_t = math.acos(TXm/EA); ZTm = TZm+EA*sin(a_t)
menant = pivot('tamis_menant', (0, YR, TZm), axe=(0, -1, 0))
with pris(menant):
    denture('Roue_chaine_tamis', .8, 28, 1.2, XZ(YR)@Matrix.Translation((0, TZm, 0)), 'laiton', menant, 6)
    L = Lot('Galet_tamis'); L.cyl((0, YR+1, TZm), (0, YC-2, TZm), .9, 'acier_poli', 7); L.rev([(5.2, -1), (6., -.3), (6., .3), (5.2, 1)], (0, YC, TZm), UY, 'bronze', 12); L.fin()
B_, ph_ = engrener(XZ(YR)@Matrix.Translation((0, TZm, 0)), .8, 28, 16, a_t, 0.)
tamis = pivot('tamis', (TXm, YR, ZTm), axe=(0, -1, 0))
with pris(tamis):
    denture('Pignon_tamis', .8, 16, 1.4, B_@Matrix.Rotation(ph_, 4, 'Z'), 'acier', tamis)
    L = Lot('Tambour_tamis'); L.cyl((TXm, YR+.9, ZTm), (TXm, -23, ZTm), .9, 'acier_poli', 7)
    L.rev([(6., 0), (7.3, 16)], (TXm, -3.6, ZTm), -UY, 'mailles', 14, False)
    for y, r in ((-3.6, 6.1), (-11.6, 6.8), (-19.6, 7.4)): L.rev([(r-.5, -.7), (r+.4, -.7), (r+.4, .7), (r-.5, .7), (r-.5, -.7)], (TXm, y, ZTm), UY, 'laiton', 14, False)
    for i in range(3): a = i*2.09; L.barreau((TXm, -3.6, ZTm), (TXm+6*cos(a), -3.6, ZTm+6*sin(a)), 1., .5, 'fer_noir', UY)
    L.fin()
L = Lot('Chaise_tamis')
for y in (-23.3, -2.4):
    L.barreau((GX, y, TZm-10), (TXm, y, ZTm), 1.6, .7, 'fer_noir', UY); L.barreau((GX, y, ZTm+12), (TXm, y, ZTm), 1.4, .7, 'fer_noir', UY); L.rev([(1.8, -.7), (1.8, .7)], (TXm, y, ZTm), UY, 'bronze', 8)
    L.boite(-GX, GX, y-.4, y+.4, TZm-1.2, TZm+1.2, 'fonte')
L.add(('zinc', .35), [(12, -20, ZTm-9), (23, -20, ZTm-9), (23, -5, ZTm-9), (12, -5, ZTm-9), (11, -19, ZTm-21), (14, -19, ZTm-21), (14, -14, ZTm-21), (11, -14, ZTm-21)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
L.fin()

# goulotte de tri : de la trémie au tiroir ; arbre de descente du barillet au bout carré
L = Lot('Goulotte')
for a, b in (((8.4, -26.5, 501), (8.4, -26.5, 330)), ((8.4, -26.5, 327), (6, -26.5, 210)), ((6, -26.5, 208), (6, -26.5, 103))):
    L.boite(-1.6, 1.6, -1.4, 1.4, 0, (V3(b)-V3(a)).length, ('zinc', .45) if a[2] > 300 else ('tole', .5), T=repere(a, V3(b)-V3(a)))
for z, x in ((478, 8.4), (398, 8.4), (329, 8.4), (268, 7.2), (209, 6), (151, 6), (112, 6)):
    L.boite(x-2.1, x+2.1, -28.4, -23.3, z-1, z+1, 'fer_noir'); vis6(L, (x, -28.4, z), -UY, .6)
L.boite(5, 7.2, -28.3, -27.9, 180, 192, 'trou'); L.boite(4.6, 7.6, -28.6, -27.9, 191.6, 193, 'laiton')   # regard à clapet
L.cyl((-8.6, -25.6, 14), (-8.6, -25.6, 500), .75, 'acier_poli', 6); L.cyl((-8.6, -25.6, 500), (-18, -16, 545), .6, 'acier', 6); L.cyl((-18, -16, 545), (-18, Ay, Az), .6, 'acier', 6)
for z in (62, 160, 250, 340, 430, 494):
    L.rev([(1.25, -1.2), (1.25, 1.2)], (-8.6, -25.6, z), UZ, 'bronze', 7); L.boite(-11.6, -8.6, -25.8, -23.6, z-.8, z+.8, 'fer_noir')
def conique(p, d1, d2, r=2.4):
    p = V3(p)
    for d in (V3(d1).normalized(), V3(d2).normalized()):              # pignon conique : dix dents taillées dans le cône
        A = repere(p-d*r, d); n = 20
        V = [A@V3((k*(1. if i % 4 < 2 else .78)*cos(i*2*pi/n), k*(1. if i % 4 < 2 else .78)*sin(i*2*pi/n), z)) for k, z in ((r*1.12, 0.), (r*.55, r*.7)) for i in range(n)]
        L.add('laiton', V, [(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)]+[tuple(range(n))[::-1], tuple(range(n, 2*n))])
conique((-8.6, -25.6, 500), (0, 0, 1), (-9.4, 9.6, 45)); conique((-18, -16, 545), (9.4, -9.6, -45), (0, -1, 0), 2.)
conique((-8.6, -25.6, 14), (0, 0, -1), (0, 1, 0), 2.6); conique((-8.6, -25.6, 132.8), (0, 0, 1), (0, 1, 0))
L.boite(-19.4, -17, -17.4, -14.6, 543.6, 546.4, 'fonte'); L.boite(-18.6, -15, -17, -15, 537, 544, 'fer_noir'); L.boite(-18, -15, -17, -15, 529.6, 538, 'fer_noir')
L.fin()

# ================= 5. CORPS DU MILIEU : collerette contre les pince-nez, boîte à carcasses, contrepoids
L = Lot('Collerette')
for sx, sy, m in ((1, 0, ('tole', .5)), (-1, 0, ('zinc', .45)), (0, -1, ('tole_rouillee', .4)), (0, 1, ('tole', .35))):
    hx, hy0, hy1 = GX+1.4, GY0-1.4, 0.
    a, b = {(1, 0): ((hx, hy0), (hx, hy1)), (-1, 0): ((-hx, hy1), (-hx, hy0)), (0, -1): ((-hx, hy0), (hx, hy0)), (0, 1): ((hx, hy1), (-hx, hy1))}[(sx, sy)]
    ex = {(1, 0): (8.5, 0), (-1, 0): (-8.5, 0), (0, -1): (0, -8), (0, 1): (0, 0)}[(sx, sy)]
    g = lambda p: (p[0]+(7 if p[0] > 0 else -7), p[1]-7 if p[1] < -5 else 0.)
    A, B = g(a), g(b); zb = 162-(3 if sx < 0 else 0)
    V = [(a[0], a[1], 178), (b[0], b[1], 178), (B[0], B[1], zb), (A[0], A[1], zb-1.5*sx)]
    L.add(m, V+[(x, y, z-.5) for x, y, z in V], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    if sy != 1: L.tube([V[3], V[2]], .45, 'fer_noir', 4); L.rivets([V3(V[0]).lerp(V3(V[1]), q) for q in (.15, .5, .85)], UZ, .7, 'acier', True)
L.fin()
L = Lot('Carcasses', Matrix.Translation((11.8, -13, 214))@Matrix.Rotation(rad(3), 4, 'Y'))   # panier aux rats morts, en attente de désossage
L.boite(0, 10, -8, 8, 0, 1, 'tole_rouillee'); [L.boite(x, x+.5, -8, 8, 1, 12, 'mailles') for x in (9.5,)]
for y in (-8, 7.5): L.boite(0, 10, y, y+.5, 1, 9, ('tole', .5))
for y in (-5, 0, 5): L.cyl((10, y, 1), (10.3, y, 14), .4, 'fer_noir', 5)
for z in (1.5, 11): L.boite(-2.2, .6, -11.5, 11.5, z-.6, z+.6, 'fer_noir')
L.tube([(10.3, -8, 13), (10.3, 8, 13)], .5, 'fer_noir', 5); L.tube([(.2, 0, 34), (10.3, 0, 13)], .35, 'fer_noir', 4); L.boite(-1.4, .6, -2, 2, 32, 36, 'fer_noir')
for x, y, z, a, m in ((3.5, -3.5, 2.8, .4, 'laiton_mat'), (6, 3, 2.8, 2.1, 'bronze'), (4.5, .5, 6, 1.2, 'laiton'), (6.5, -4, 7.5, -.5, 'tole_rouillee')):
    d = V3((cos(a), sin(a), .15)); c = V3((x, y, z)); L.cyl(c-d*2.6, c+d*1.8, 1.9, m, 7, r2=1.5); L.cyl(c+d*1.8, c+d*4, 1.4, m, 6, r2=.3); L.tube([c-d*2.6, c-d*4.5+V3((0, 1, -1)), c-d*5.5+V3((0, 1.6, 1.5))], .25, 'cuivre', 3)
L.fin()
L = Lot('Contrepoids')                                                      # tire la trappe de flanc ; fil recuit d'araignée
L.cyl((-20.3, -9, 515), (-22.6, -9, 515), .35, 'fer_noir', 5); L.rev([(.6, -.5), (1.8, -.2), (1.8, .2), (.6, .5)], (-22.6, -9, 515), UX, 'bronze', 10)
L.tube([(-20.8, -9, 522), (-22.6, -9, 517), (-22.9, -10.8, 515), (-22.9, -10.8, 303)], .18, 'cuivre', 3)
L.rev([(.4, 0), (2.2, 1), (2.4, 12), (1.2, 13.5), (.4, 15)], (-22.9, -10.8, 288), UZ, ('fonte', .6), 8)
for z in (292, 298): L.rev([(2.55, 0), (2.55, .8)], (-22.9, -10.8, z), UZ, 'laiton_mat', 8)
L.tube([(-GX-1, -10.8, 320), (-22.9, -12.6, 320), (-24.6, -10.8, 320), (-22.9, -9, 320), (-GX-1, -10.8, 320)], .25, 'fer_noir', 4)
L.fin()

# ================= 6. LE PIED : semelle, jupe, engrenages, arbre à boire, tiroir, chatière, balance, clé
L = Lot('Semelle')
L.boite(-14.5, 14.5, -27.5, 0, 0, 2.2, ('fonte', .65))
for x in (-12.8, 12.8):
    for y in (-25.6, -2): vis6(L, (x, y, 2.2), UZ, 1.3, 'fer_noir'); L.rev([(2.1, 0), (2.1, .4)], (x, y, 2.1), UZ, 'acier', 8)
for s in (-1, 1): L.prisme([(0, 2), (5, 2), (0, 22)], .9, 'fonte', base3((s*(GX+1.2), GY1-1, 0), UX*s, -UY*s), True)
# jupe : dos plein, flanc -X rapiécé, flanc +X percé de la chatière
L.boite(-GX, GX, -1.9, -1.3, 2, 40, ('tole_rouillee', .5)); L.boite(-GX-1.8, -GX-1.2, GY0, GY1, 2, 34, ('tole', .6))
L.rivets([(-GX-1.8, y, z) for y in (-21, -5) for z in (6, 18, 30)], -UX, .65, 'acier', True)
trou_ = [(-18, 2)]+[(YC-5*cos(a), 12+5*sin(a)) for a in np.linspace(0, pi, 9)]+[(-8, 2)]
L.prisme([(GY0, 2)]+trou_+[(GY1, 2), (GY1, 38), (GY0, 38)], .6, ('tole', .55), YZ(GX+1.2), True)
L.tube([(GX+2, y, z) for y, z in trou_], .65, ('acier_poli', .05), 5)       # le métal poli par les ventres
for y, z in ((-21, 6), (-5, 6), (-21, 34), (-5, 34), (-13, 33)): vis6(L, (GX+1.8, y, z), UX, .7)
L.boite(GX+1.4, GX+6.5, -17.5, -8.5, 2, 2.8, ('plaque_sol', .3))           # seuil
for k in range(9): L.boite(GX+1.6+alea.random()*4, GX+2.2+alea.random()*4.4, -18+alea.random()*9, -17.4+alea.random()*9.4, 2.8 if k < 6 else 2.2, 3.1 if k < 6 else 2.6, 'laiton')
for k in range(22):                                                        # limaille tombée des godets, poussée aux coins
    x, y = alea.uniform(-13, 13), alea.uniform(-27, -18) if k < 14 else alea.uniform(-8, -2)
    L.rivets([(x, y, 2.3)], UZ, alea.uniform(.3, .8), 'laiton' if k % 4 else 'acier', True)
L.col(-13, 13, -27, 0, 0, 40)
L.col(-GX-1.5, GX+1.5, GY0-1, 0, 40, 500)
L.fin()
flap = pivot('chatiere', (GX+2.1, YC, 16.5), axe=(0, 1, 0))
with pris(flap):
    L = Lot('Clapet'); L.prisme([(YC-4.3, 5)]+[(YC+4.3, 5)]+[(YC+4.3*cos(a), 12+4.3*sin(a)) for a in np.linspace(0, pi, 8)], .35, ('cuivre', .2), YZ(GX+2.3), True)
    L.cyl((GX+2.4, YC-3, 16.5), (GX+2.4, YC+3, 16.5), .55, 'bronze', 6); L.boite(GX+2.6, GX+3, YC-.8, YC+.8, 6, 8, 'laiton'); L.fin()
L = Lot('Gond'); [L.boite(GX+1.6, GX+3, YC+s*3.8-.8, YC+s*3.8+.8, 15.6, 17.6, 'fer_noir') for s in (-1, 1)]; L.fin()
# paire 36 / 12, module 4 mm : l'arbre du barillet sort au ras du sol
ZG, YG = 14., -27.6
roue_pied = pivot('roue_pied', (-8.6, YG, ZG), axe=(0, -1, 0))
denture('Roue_pied', .4, 36, 1.2, XZ(YG)@Matrix.Translation((-8.6, ZG, 0)), 'laiton', roue_pied)
a_ = rad(-52); px, pz = -8.6+9.6*cos(a_), ZG+9.6*sin(a_)
B, ph = engrener(XZ(YG)@Matrix.Translation((-8.6, ZG, 0)), .4, 36, 12, a_, 0.)
arbre_boire = pivot('arbre_a_boire', (px, YG, pz), axe=(0, -1, 0))
denture('Pignon_boire', .4, 12, 1.4, B@Matrix.Rotation(ph, 4, 'Z'), 'acier', arbre_boire)
L = Lot('Paliers')
L.cyl((-8.6, -24, ZG), (-8.6, -28.8, ZG), .65, 'acier_poli', 6); L.boite(-10.2, -7, -26.8, -23.3, ZG-1.6, ZG+1.6, 'fonte'); L.boite(-9.6, -7.6, -26.8, -24.6, ZG-1, 62, 'fer_noir')
L.rev([(1.3, 0), (1.3, 1.4)], (px, -26.8, pz), -UY, 'bronze', 8); L.boite(px-1.6, px+1.6, -27, -23.6, 2, pz+1.4, 'fonte'); L.boite(-10, px, -25.6, -24, ZG-1, ZG+1, 'fonte')
vis6(L, (-8.6, -28.8, ZG), -UY, .9, 'bronze'); graisseur((-8.6, -25, ZG+1.7), UZ, .5); L.fin()
L = Lot('Carre'); L.boite(px-.25, px+.25, -31.6, -27, pz-.25, pz+.25, ('acier_poli', 0.)); L.rev([(.9, 0), (.7, .5)], (px, -28.3, pz), -UY, 'laiton', 8)
with pris(arbre_boire): L.fin()
L = Lot('Abri_carre'); L.boite(px-3, px+3, -31, -27.6, pz+3, pz+3.6, ('cuivre', .3)); L.boite(px+2.4, px+3, -28, -26.8, pz-1, pz+3.6, 'fer_noir'); L.fin()
# tiroir à laiton
TX, TZ = 2.5, 90.
L = Lot('Caisson'); [L.boite(*a, ('tole', .5)) for a in ((TX-8.5, TX+8.5, -28.6, -23.3, TZ+10.4, TZ+11.4), (TX-8.5, TX+8.5, -28.6, -23.3, TZ-1, TZ), (TX-8.5, TX-7.5, -28.6, -23.3, TZ, TZ+10.4), (TX+7.5, TX+8.5, -28.6, -23.3, TZ, TZ+10.4))]
L.boite(TX-7.5, TX+7.5, -24, -23.4, TZ, TZ+10.4, 'trou'); L.boite(-GX, GX, -24.4, -23.2, TZ-2, TZ-.6, 'fer_noir'); L.boite(-GX, GX, -24.4, -23.2, TZ+10.8, TZ+12.2, 'fer_noir')
L.rivets([(x, -28.6, z) for x in (TX-8, TX+8) for z in (TZ-.4, TZ+10.8)], -UY, .55, 'acier', True)
for x in (TX-7, TX+7): L.barreau((x, -28, TZ-.8), (x, -23.6, TZ-9), 1.2, .7, 'fer_noir', UX)
L.fin()
tiroir = pivot('tiroir', (TX, -28, TZ+5))
with pris(tiroir):
    L = Lot('Tiroir'); L.boite(TX-7.9, TX+7.9, -30, -28.5, TZ-.3, TZ+10.7, ('tole_rouillee', .25)); L.boite(TX-7, TX+7, -29, -24.6, TZ-.1, TZ+1, 'tole')
    for x in (TX-7, TX+6.4): L.boite(x, x+.6, -29, -24.6, TZ+1, TZ+7, 'tole')
    L.boite(TX-7, TX+7, -25.2, -24.6, TZ+1, TZ+7, 'tole')
    for k in range(14): L.rivets([(TX+alea.uniform(-5.5, 5.5), alea.uniform(-28, -25.5), TZ+1.2)], UZ, alea.uniform(.6, 1.2), 'laiton', True)
    L.boite(TX-4.5, TX+4.5, -30.4, -30, TZ+2, TZ+4.4, ('laiton', 0.)); L.cyl((TX-3.2, -32, TZ+3.2), (TX+3.2, -32, TZ+3.2), .6, ('laiton', 0.), 7)   # la barre qu'on tire
    for x in (TX-3.2, TX+3.2): L.cyl((x, -30, TZ+3.2), (x, -32.2, TZ+3.2), .5, 'laiton_mat', 6)
    L.rev([(1.2, 0), (1., .4)], (TX, -30, TZ+7.8), -UY, 'laiton_mat', 9); L.boite(TX-.18, TX+.18, -30.5, -30.3, TZ+7.1, TZ+8.5, 'trou')
    L.rivets([(x, -30, z) for x in (TX-6.6, TX+6.6) for z in (TZ+1, TZ+9.4)], -UY, .65, 'acier', True); L.fin()
# comptes du nicheur, à la pointe
L = Lot('Comptes')
L.boite(-5.5, 3.5, -28.6, -27.9, 108, 118, ('zinc', .3)); L.boite(-4, 2, -28, -23.4, 110, 116, 'fer_noir')
for g in range(3):
    for k in range(4 if g < 2 else 2): L.boite(-4.6+g*2.9+k*.5, -4.4+g*2.9+k*.5, -28.75, -28.5, 111, 115.2, 'encre')
    if g < 2: L.barreau((-4.9+g*2.9, -28.7, 111.6), (-2.6+g*2.9, -28.7, 114.6), .2, .25, 'encre', UY)
vis6(L, (-4.7, -28.6, 117), -UY, .5); vis6(L, (2.7, -28.6, 109), -UY, .5)
L.fin()
# carré de remontage à hauteur de main, et la clé au bout de son fil
L = Lot('Remontoir')
L.boite(-11.5, -2, -26.4, -23.4, 126, 132, 'fonte'); L.rev([(3, 0), (3, .8), (2, 1.6)], (-4.5, -26.2, 129), -UY, 'bronze', 10); L.boite(-5.1, -3.9, -29.8, -27.4, 128.4, 129.6, 'acier_poli')
for k in range(3): vis6(L, (-4.5+2.35*cos(k*2.1+.5), -27, 129+2.35*sin(k*2.1+.5)), -UY, .45)
L.cyl((-8.6, -28.8, 132.8), (-8.6, -25.6, 132.8), .7, 'acier_poli', 6); L.boite(-10, -7.2, -25.4, -23.4, 131.4, 134.2, 'fonte')
L.cyl((2.5, -23.6, 148), (2.5, -29, 148), .45, 'fer_noir', 6); L.boite(.8, 4.2, -24.4, -23.2, 146, 150, 'fer_noir'); L.boite(-GX, GX, -24.2, -23.4, 147, 149, 'fer_noir')
L.fin()
a_r = math.atan2(3.81, -4.1); RB = XZ(-28.2)@Matrix.Translation((-4.5, 129, 0))
remontoir = pivot('roue_carre', (-4.5, -28.2, 129), axe=(0, -1, 0)); renvoi = pivot('roue_renvoi', (-8.6, -28.2, 132.81), axe=(0, -1, 0))
denture('Pignon_carre', .4, 12, 1., RB, 'laiton', remontoir)
B_, ph_ = engrener(RB, .4, 12, 16, a_r, 0.)
denture('Roue_renvoi', .4, 16, 1., B_@Matrix.Rotation(ph_, 4, 'Z'), 'laiton_mat', renvoi)
L = Lot('Cle')
L.tube([(2.5, -28.6, 148.2), (2.1, -28.8, 138), (2.5, -29, 128)], .14, 'cuivre', 3)
L.tube([(2.5+1.8*cos(a), -29, 126+1.8*sin(a)) for a in np.linspace(0, 2*pi, 9)], .45, 'bronze', 5)
L.cyl((2.5, -29, 124.3), (2.5, -29, 115), .55, 'acier', 7); L.boite(1.5, 3.5, -30, -28, 111.5, 115.4, 'acier'); L.boite(1.95, 3.05, -30.1, -29.6, 111.4, 112.8, 'trou')
anime(L.fin(), Matrix(), (2.5, -28.8, 148.2), (0, 1, 0), 'bat', .37, amp=.05, nom='cle')
# balance du nicheur, pliée contre le flanc -X
L = Lot('Balance'); XB = -GX-3.2
L.cyl((-GX-.5, YC, 158), (XB, YC, 158), .5, 'fer_noir', 6); L.tube([(XB, YC, 158.4), (XB, YC, 154)], .3, 'laiton_mat', 5); L.boite(XB-.6, XB+.6, YC-1.2, YC+1.2, 148, 155, 'laiton_mat')
L.barreau((XB, YC-1.5, 150), (XB, YC+4, 112), 1.3, .7, ('laiton', .1), UX); L.rev([(1.2, -.7), (1.2, .7)], (XB, YC, 150.5), UX, 'laiton', 9)
L.tube([(XB, YC, 150), (XB-.4, YC-6, 124)], .2, 'acier', 3)                 # aiguille rabattue
for k, (z, y) in enumerate(((100, YC+3), (103.5, YC+2))):
    L.rev([(.3, 0), (5.2, 1.2), (6, 2.8), (5.5, 2.8), (4.8, 1.6), (.3, .6)], (XB-.3*k, y, z), (-.08, 0, 1), 'laiton_mat' if k else 'cuivre', 14, False)
    for a in (0, 2.1, 4.2): L.tube([(XB-.3*k+5.6*cos(a), y+5.6*sin(a), z+2.8), (XB, YC+4 if k else YC+3, 113)], .14, 'acier', 3)
L.boite(-GX-1.9, -GX, YC+1, YC+5, 108, 110, 'fer_noir'); L.tube([(-GX-1.5, YC+3, 109), (XB, YC+3.4, 110), (XB, YC+4, 112.5)], .25, 'fer_noir', 4)
L.fin()
L = Lot('Burette'); L.boite(-GX-7, -GX, -9, -2.5, 58, 58.8, 'fer_noir'); L.rev([(2.6, 0), (2.8, 5), (1, 7), (.8, 8.5)], (-GX-4, -5.8, 58.6), UZ, ('cuivre', .6), 10); L.tube([(-GX-4, -5.8, 66.5), (-GX-5.5, -9, 70), (-GX-6, -13, 71)], .3, 'laiton', 5)
L.barreau((-GX-6, -5.8, 58.4), (-GX-1, -5.8, 48), 1., .6, 'fer_noir', UY); L.fin()

# le rat neuf : il attend derrière la grille, puis descend les deux fils jusqu'au sol
L = Lot('Fils')
for y in (-21.8, -17.2): L.tube([(-14.6, y, 512), (-14.6, y, 2)], .22, 'acier_poli', 4)
for z in (3, 96, 205, 312, 420, 497): L.boite(-15, -GX, -22.4, -16.6, z-.6, z+.6, 'fer_noir')
L.boite(-15.2, -12, -23, -16, 511, 513, 'fer_noir'); L.boite(-12.6, -11.6, -20.4, -18.4, 500.5, 512, 'fer_noir'); L.fin()
rat = pivot('rat_neuf', (-16.6, -19.5, 510))
with pris(rat):
    L = Lot('Rat'); c = V3((-17, -19.5, 510))
    L.rev([(.6, -5), (2., -3.4), (2.3, -.5), (2., 2), (1.3, 3.6)], c, UZ, ('laiton', 0.), 9); L.rev([(1.3, 0), (1.5, 1.2), (.35, 4)], c+V3((0, 0, -5)), -UZ, ('laiton', 0.), 8)
    for s in (-1, 1): L.rev([(1.2, -.2), (1.2, .2)], c+V3((-1., s*1.6, -5.2)), UX, 'cuivre', 8)
    for z in (-3.4, 2.4):
        for y in (-21.8, -17.2): L.rev([(1., -.35), (1., .35)], (-15.6, y, 510+z), UY, 'acier', 8)
        L.cyl((-15.6, -21.8, 510+z), (-15.6, -17.2, 510+z), .25, 'acier', 4)
    L.tube([c+V3((0, 0, 3.4)), c+V3((-1.8, 0, 6.5)), c+V3((-2.2, 1, 9)), c+V3((-1, 1.6, 10.5))], .28, 'cuivre', 4)
    L.boite(-19.6, -19, -20.1, -18.9, 508, 512, 'acier'); L.fin()

# fil recuit que les araignées laissent aux cornières : festons de cuivre
L = Lot('Festons')
for k, (a, b, f) in enumerate((((-12, -23.8, 470), (12, -23.8, 455), 16), ((12, -2.2, 372), (12, -23.8, 340), 9), ((-12, -2.2, 275), (12, -2.2, 262), 13), ((-12, -23.8, 196), (-12, -2.2, 212), 8), ((12, -23.8, 74), (8, -26.5, 118), 7), ((-9, -25.6, 434), (-12, -2.2, 420), 6))):
    A, B = V3(a), V3(b)
    for j in range(2): L.tube([A.lerp(B, q)-UZ*(f+j*4)*4*q*(1-q) for q in np.linspace(0, 1, 7)], .16+.06*j, ('cuivre', .2+.3*(k % 2)), 3)
    L.rev([(.5, -1), (1.1, 0), (.5, 1)], A.lerp(B, .5)-UZ*f, UX, 'cuivre', 6)
L.fin()
# cône de casse : deux tôles rivées de travers, casquette contre les gouttes de la conduite
L = Lot('Casquette')
L.add(('tole', .4), [(-21, -31, 493), (-12, -31, 499.5), (-12, -5, 499.5), (-21, -5, 493), (-21, -31, 492.4), (-12, -31, 498.9), (-12, -5, 498.9), (-21, -5, 492.4)], [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])
L.boite(-13, -11, -23.4, -22.6, 497, 501, 'fer_noir'); L.rivets([(-18, y, 495.2) for y in (-27, -18, -9)], V3((-.6, 0, .8)), .6, 'acier', True); L.fin()

# ---------------- cycles
def douce(u): return u*u*(3-2*u)
def cran(t):                                     # deux « clonk » : départ lent, frappe, léger rebond
    k = min(int(t*2), 1); u = t*2-k; v = douce(min(u/.7, 1.))
    if .7 < u < .9: v = 1+.05*sin((u-.7)/.2*pi)
    return (k+v)/2
def mecanique(a):
    tourner(tambour, z=math.degrees(a)); tourner(barillet, z=-math.degrees(a)/2)
    for p, ph in zip(poincons, PH): placer(p, dz=zfol(ph, a)-zfol(ph, 0))
def ligne(c):
    d = 2*PAS*c; pose_godets(d)
    for br, sens in brins: placer(br, dz=sens*(d % PM if c < 1 else 0.))
    for p in pignons: tourner(p, z=-1080*c)                      # trois tours : 2 PAS de chaîne, à 1 % près
    w = 1080*c
    tourner(menant, z=w); tourner(tamis, z=-w*28/16)
    tourner(arbre_boire, z=c*720); tourner(roue_pied, z=-c*240)
    tourner(renvoi, z=c*360); tourner(remontoir, z=-c*480)
def travail(t):
    c = cran(t); ligne(c); mecanique(c*pi/2); tourner(levier, z=4.5*sin(c*8*pi))
    tourner(flap, z=-28*max(0., sin(pi*min(max(t-.6, 0)/.4, 1))))
    if t < .74: dz, e = -504*douce(t/.74), 1.
    elif t < .82: dz, e = -504, max(.01, 1-(t-.74)/.06)          # il file entre les tôles
    elif t < .92: dz, e = 0., .01
    else: dz, e = 0., min(1., .01+(t-.92)/.07)                   # le suivant glisse derrière la grille
    rat.matrix_local = Matrix.Translation((0, 0, dz))@Matrix([list(r) for r in rat['repos']])@Matrix.Scale(e, 4)
def repos(t): tourner(flap, z=-5*max(0., sin(2*pi*t*2))**3)
def froid(t):
    mecanique(rad(31)+rad(.4)*sin(2*pi*t)); tourner(flap, z=-9)
cycle('repos', 5., repos)
cycle('travail', 3., travail, boucle=False)
cycle('froid', 8., froid)
cycle('ouvrir', .8, lambda t: placer(tiroir, dy=-5.5*douce(t)), boucle=False)

# ---------------- ancres
ancre('interaction', (TX, -33, TZ+3.2), (0, -1, 0), action='ouvrir_tiroir')
ancre('interaction', (-4.5, -30, 129), (0, -1, 0), action='remonter_nid')
ancre('accroche', (px, -32, pz), (0, -1, 0), sorte='rat')
ancre('accroche', (GX+6, YC, 3), (1, 0, 0), sorte='rat')
ancre('accroche', (-14.6, -19.5, 205), (-1, 0, 0), sorte='rat')
ancre('accroche', (16, -13, 226), (1, 0, 0), sorte='rat')
ancre('poste', (-2, -70, 0), (0, 1, 0), metier='nicheur')

exporter(dict(titre='Moule-nid', resume='Atelier clandestin de la menuaille, collé à la bride chaude : la limaille monte par godets, un rat neuf redescend', fiche='docs/bestiaire/menuaille/chaine-alimentaire.md'),
    taille=(50, 42, 578), tolerer=('Texte',))
