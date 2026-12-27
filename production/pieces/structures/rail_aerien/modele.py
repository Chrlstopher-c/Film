"""Rail aérien suspendu, travée répétable de 12 m (axe X) : poutre treillis à gousset, rail en I pendu dessous, pile en portique à x = 0.
Effort : galets -> aile basse du rail -> membrure basse -> poutre treillis et tirants -> traverse de tête -> deux montants treillis -> massifs de brique et de pierre.
Signal : la roue écrase la lame-pédale -> tringle sous la membrure -> montant sud -> armoire à engrenages -> le poids tombe, le bras du sémaphore bascule ; la rame suivante le relève.
Rappel : câble du levier -> poulie du chapiteau -> roue de laiton de 150 cm (couple de frein module 20) -> gueuses guidées sur la face sud.
Huile : bidon de laiton en tête du montant nord (rempli par l'échelle) -> mèche sur le rail ; les égouttures vont à la gouttière des locataires, puis à la burette du pied.
Vapeur : la Capillaire longe la membrure nord (lyre de dilatation), descend le montant nord, purge au pied. Courant : câble sur porcelaine au sud, fusibles, deux lampes.
Assise : sous z = 0, châssis et consoles lient les six pieds ; au-dessus du puits, le montant sud porte en console sur le nord.
Limite : tout se répète tous les 12 m (sémaphore compris) ; la fiche voudrait un bras par canton de 120 m.
Entretien : brigade de voie, chaque nuit (marteau, burette, jauge). Repère : z = 0 au plancher des Presses, plan de roulement à z = 900, la rame passe entre les montants (libre : 308 cm)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import anime, train_mural; from export import exporter
demarrer('rail_aerien', 'structure'); pi = math.pi
G = 'fer_noir'; V = 'peinture_verte'; R_ = 'tole_rouillee'
YL = 172.; A = 15.                       # axe des montants, demi-côté (libre pour la rame : 2 x 154 cm)
ZB = 976.; YT = 20.                      # dessous de la membrure basse, demi-largeur de la poutre
ZT = lambda x: 1040+96*(1-(x/600)**2)    # membrure haute en arc : haute au droit de la pile, égale aux deux bouts

# ============ 1. LE RAIL : profil en I continu d'un bout à l'autre, joint de dilatation à x = -300
def rail(x0, x1, n):
    L = Lot('Rail'); L.boite(x0, x1, -16, 16, 892, 900, 'acier', '-x+x'); L.boite(x0, x1, -9, 9, 962, 976.3, 'fer_noir', '-x+x'); L.fin()
    # âme ajourée : ouvertures oblongues, plus légère et laisse passer la neige
    pas = (x1-x0)/n; trous = [[(x0+pas*(i+.5)+(pas-22)/2*c, 931+17*s_) for c, s_ in ((1,-.45),(1,.45),(.55,1),(-.55,1),(-1,.45),(-1,-.45),(-.55,-1),(.55,-1))] for i in range(n)]
    plaque('Ame_rail', [rectangle(x1-x0, 62.4, 0, (x0+x1)/2, 931)]+trous, 5, Matrix.Rotation(pi/2, 4, 'X'), 'fer_noir', .3)
rail(-600, -300.3, 5); rail(-299.7, 600, 15)
L = Lot('Eclisses')
for s in (-1, 1):
    L.boite(-336, -264, s*4.6-2.2, s*4.6+2.2, 914, 950, R_)
    for x in (-322, -278): L.boulon((x, s*6.6, 932), (0, s, 0), 2.4, 'acier' if x == -292 else G)
    for x in range(-525, 600, 300):                                   # tirefonds du rail sous la membrure
        L.boulon((x, s*6, 962), (0, 0, -1), 2.2)
L.fin()
L = Lot('Pedale'); L.boite(392, 456, 10, 14, 947, 949.4, 'acier_poli'); L.boite(392, 398, 2, 14, 948, 962.4, G); L.boite(448, 456, 9.6, 14.4, 946, 949.8, 'laiton_mat')
L.cyl((452, 12, 948), (452, 12, 1004), .9, 'acier', 5); L.cyl((452, 12, 1004), (452, -29, 1004), 1.1, 'acier', 5); L.fin()

# ============ 2. LA POUTRE : deux treillis, 8 panneaux de 150
XS = [-600+150*i for i in range(9)]
for s in (-1, 1):
    y = s*YT; L = Lot('Poutre_'+('n' if s > 0 else 's'))
    L.boite(-600, 600, y-6, y+6, ZB, ZB+5, G, '-x+x'); L.boite(-600, 600, y-1.6, y+1.6, ZB+5, ZB+18, G, '-x+x-z')
    for a, b in zip(XS, XS[1:]):
        L.barreau((a, y, ZT(a)-4), (b, y, ZT(b)-4), 11, 8, V if s < 0 else G, bouts=False)
        p, q = ((a, b) if a < 0 else (b, a))                           # diagonales tendues vers la pile
        L.barreau((p, y+s*3, ZT(p)-7), (q, y+s*3, ZB+10), 7, 1.8, G, haut=UY, bouts=False)
    for i, x in enumerate(XS):
        u0, u1 = (x, x+5) if i == 0 else (x-5, x) if i == 8 else (x-4, x+4)
        L.boite(u0, u1, y-3, y+3, ZB+4, ZT(x)-2, G, '-z+z')
        for z, sz in ((ZB+14, 1), (ZT(x)-9, -1))[:2 if i % 2 == 0 else 1]:
            g0, g1 = (x, x+15) if i == 0 else (x-15, x) if i == 8 else (x-15, x+15)
            L.boite(g0, g1, y+s*4.2-.7, y+s*4.2+.7, z-8, z+8, V if (i == 6 and s < 0) else G)
            if sz > 0 and i % 2 == 0: L.rivets([(u, y+s*4.9, z+w) for u, w in ((g0+4, -4), (g1-4, -4), ((g0+g1)/2, 4.5))], (0, s, 0), 1.5, 'acier' if i == 2 else G, True)
    L.fin()
L = Lot('Entretoises')
for i, x in enumerate(XS[1:-1], 1):
    L.boite(x-3, x+3, -YT, YT, ZT(x)-8, ZT(x)-3, G, '-y+y'); L.barreau((x, -YT, ZT(x)-5), (XS[i+1], YT, ZT(XS[i+1])-5), 4, 1.4, G, bouts=False)
L.fin()
# réparation : plat boulonné sur une diagonale fendue
L = Lot('Rustine'); p, q = V3((-450, -YT-4.2, ZT(-450)-7)), V3((-300, -YT-4.2, ZB+10)); a, b = p.lerp(q, .3), p.lerp(q, .66)
L.barreau(a, b, 13, 1.6, R_, haut=UY)
for t in (.08, .24, .76, .92): L.boulon(a.lerp(b, t)+V3((0, -.8, 0)), (0, -1, 0), 2.2, 'acier')
L.fin()

# ============ 3. LA PILE EN PORTIQUE
def montant(s):
    y0 = s*YL; L = Lot('Montant_'+('n' if s > 0 else 's'))
    for u in (-1, 1):
        for v in (-1, 1): L.boite(u*A-3.2, u*A+3.2, y0+v*A-3.2, y0+v*A+3.2, 44, 1127, V, '-z'); L.barreau((u*25, y0+v*21, 48), (u*(A+1), y0+v*(A+1), 360), 6, 6, V, bouts=False)
    H = np.linspace(52, 1110, 11)
    for i, (a, b) in enumerate(zip(H, H[1:])):
        for k, (p, q) in enumerate((((-A, -A), (A, -A)), ((A, -A), (A, A)), ((A, A), (-A, A)), ((-A, A), (-A, -A)))):
            f = (i+k) % 2; P0, P1 = (p, q) if f else (q, p); d = V3((p[0]+q[0], p[1]+q[1], 0)).normalized()*1.6
            L.barreau(V3((P0[0], y0+P0[1], a))+d, V3((P1[0], y0+P1[1], b))+d, 4, 1.2, R_ if (i*4+k) % 17 == 5 else G, haut=d, bouts=False)
    for z in (52, 360, 660, 980, 1110):
        L.boite(-A-3, A+3, y0-A-3, y0+A+3, z-3, z+3, G)
        if z in (52, 360): L.rivets([(u*A+w, y0-A-3, z) for u in (-1, 1) for w in (-2, 2)], (0, -1, 0), 1.3, G, True)
    # chapiteau : assise de brique, tablette de pierre, dé de fonte sous la tête
    L.boite(-22, 22, y0-22, y0+22, 1090, 1108, ('brique', .8)); L.boite(-29, 29, y0-29, y0+29, 1107.8, 1127, 'pierre'); L.boite(-25, 25, y0-25, y0+25, 1083, 1090.2, 'fonte')
    L.col(-A-3, A+3, y0-A-3, y0+A+3, 0, 1127); L.fin()
    M = Lot('Massif_'+('n' if s > 0 else 's'))
    M.boite(-27, 27, y0-24, y0+24, 0, 32, ('brique', .7), '-z'); M.boite(-30, 30, y0-26, y0+26, 31.8, 44, 'pierre'); M.boite(-19, 19, y0-19, y0+19, 43.8, 50, 'fonte')
    for u in (-1, 1):
        for v in (-1, 1): M.cyl((u*24, y0+v*20, 43), (u*24, y0+v*20, 62), 1.8, 'acier', 6); M.boulon((u*24, y0+v*20, 47), UZ, 3.4, 'tole_rouillee')
    M.col(-30, 30, y0-26, y0+26, 0, 44); M.fin()
montant(1); montant(-1)
def jambe(s, x, z):
    L = Lot('Jambe_de_force'); y = s*YL; u = math.copysign(1, x)
    for v in (-8, 8): L.barreau((x, y+v, 40), (u*A, y+v, z), 9.5, 5, G, haut=UY)
    for t in (.2, .5, .8):
        p = V3((x, y, 40)).lerp(V3((u*A, y, z)), t); L.boite(p.x-3.5, p.x+3.5, y-10, y+10, p.z-2.5, p.z+2.5, G)
    L.boite(min(u*(A-1), u*(A+9)), max(u*(A-1), u*(A+9)), y-13, y+13, z-26, z+12, G); L.rivets([(u*(A+4.5), y-13, z+q) for q in (-16, -4, 6)], (0, -1, 0), 1.6, G, True)
    L.boite(x-18, x+18, y-19, y+19, 0, 30, ('brique', .75), '-z'); L.boite(x-21, x+21, y-21, y+21, 29.8, 41, 'pierre'); L.boulon((x-u*10, y, 41), UZ, 3.6, 'tole_rouillee'); L.col(x-21, x+21, y-21, y+21, 0, 41)
    n = 4
    for i in range(n):
        a, b = V3((x, y, 40)).lerp(V3((u*A, y, z)), i/n), V3((x, y, 40)).lerp(V3((u*A, y, z)), (i+1)/n)
        L.col(min(a.x, b.x)-4, max(a.x, b.x)+4, y-11, y+11, a.z, b.z) if a.z < 210 else None
    L.fin()
jambe(1, -118, 560); jambe(1, 118, 560); jambe(-1, -96, 440); jambe(-1, 96, 440)
depot(12, 29, -YL-22, -YL+22, 44, 4, 'cendre', 3); depot(-29, -12, YL-22, YL+22, 44, 5, 'cendre', 7)

# traverse de tête : arc en plein treillis posé sur les montants, la poutre y pend
L = Lot('Traverse')
Y = np.linspace(-YL+A, YL-A, 11); bas = lambda y: 1090-70*(abs(y)/(YL-A))**6
for u in (-10, 10):
    L.boite(u-3.5, u+3.5, -YL-A-4, YL+A+4, 1118, 1128, G)
    for a, b in zip(Y, Y[1:]):
        L.barreau((u, a, bas(a)+4), (u, b, bas(b)+4), 7, 8, V, bouts=False)
    for i, a in enumerate(Y):
        L.barreau((u, a, bas(a)+4), (u, a, 1120), 4, 3, G, haut=UY, bouts=False)
        if i < 10: L.barreau((u, a, bas(a)+6 if i >= 5 else 1119), (u, Y[i+1], 1119 if i >= 5 else bas(Y[i+1])+6), 3, 1.4, G, haut=UX, bouts=False)
for y in (-26, 0, 26): L.boite(-13, 13, y-3, y+3, 1086 if y else 1089, 1096, G)
# contre-fiches latérales, au-dessus de l'aile du rail
for s in (-1, 1):
    for u in (-9, 9):
        L.barreau((u, s*(YL-A+1), 986), (u, s*(YT+4), 986), 6, 5, G)
        L.barreau((u, s*(YL-A+1), 1052), (u, s*(YT+5), 988), 5, 2.5, G, haut=UX)
L.fin()
# poinçon et tirants vers les bouts
L = Lot('Tirants'); L.rev([(7, 0), (5, 6), (3.2, 10), (3.2, 52), (6, 55), (6, 61), (2, 66), (.3, 72)], (0, 0, 1127), UZ, G, 8)
for u in (-1, 1):
    a, b = V3((u*3, 0, 1180)), V3((u*448, 0, ZT(448)-4)); L.cyl(a, b, 1.5, 'acier', 6, False); m = a.lerp(b, .5); d = (b-a).normalized(); L.cyl(m-d*14, m+d*14, 3.6, 'laiton_mat', 8)
    L.boite(u*450-7, u*450+7, -YT, YT, ZT(450)-8, ZT(450)-1, G)
L.fin()

# ============ 4. SÉMAPHORE (montant sud) : mât, bras battant, feu
L = Lot('Mat', ); y = -YL
L.cyl((0, y, 1126), (0, y, 1188), 3.6, G, 8); L.rev([(5, 0), (6, 3), (2.4, 7), (.3, 12)], (0, y, 1188), UZ, 'laiton', 8)
L.boite(-12, 12, y-9, y+1, 1142, 1176, 'fonte'); L.rev([(8, 0), (8, 5), (6, 6)], (-6, y-9, 1159), -UY, 'fonte', 12, False); L.rev([(6.2, 3), (4, 6), (.3, 7)], (-6, y-9, 1159), -UY, 'signal_rouge', 10, False)
L.fin(); lampe((-6, y-20, 1159), 25, (1, .12, .05), 6, groupe='signal')
B = Lot('Bras')
c, s_ = math.cos(.13), -math.sin(.13)
def pb(x, z): return (x*c-z*s_+4, 1159+x*s_+z*c)
def lame(x0, x1, h, mat, e=0.):
    pts = [pb(x0, -h), pb(x1, -h*1.25), pb(x1, h*1.25), pb(x0, h)]
    B.add(mat, [(px, y-12-e, pz) for px, pz in pts]+[(px, y-10+e, pz) for px, pz in pts], [(0,1,2,3), (7,6,5,4), (0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0)])
lame(0, 160, 13, 'peinture_rouge'); lame(112, 132, 16.4, 'email_blanc', .35); lame(-36, 0, 6, G, .1); lame(-52, -30, 13, 'fonte', 2)
B.cyl((4, y-15, 1159), (4, y-3, 1159), 3, 'laiton', 8)
anime(B.fin(), Matrix(), (4, y, 1159), (0, 1, 0), 'bat', .045, .16, nom='bras_semaphore')

# roue de rappel du bras (face sud) : câble -> poulie du chapiteau -> levier ; l'autre brin porte les gueuses
y0 = -YL-A-16; ZR = 560.; RR = 72.
# jante de laiton à six bras (diamètre 150) ; sur le même arbre, le couple module 20 (K-M01) du frein de chute
W_ = Lot('Roue_rappel'); W_.rev([(63, -5), (75, -5), (78, 0), (75, 5), (63, 5), (63, -5)], (0, y0, ZR), -UY, 'laiton', 18, False)
for k in range(6):
    t = k*pi/3; W_.barreau((10*math.cos(t), y0, ZR+10*math.sin(t)), (65*math.cos(t), y0, ZR+65*math.sin(t)), 9, 5, 'fonte', haut=UY, bouts=False)
W_.rev([(15, -8), (15, 8)], (0, y0, ZR), UY, 'fonte', 12)
anime(W_.fin(), Matrix(), (0, y0, ZR), (0, 1, 0), 'tourne', .03, nom='roue_rappel')
MR = repere((0, y0-12, ZR), (0, -1, 0))
roue('Roue_frein', 2.0, 26, 6, MR, 'laiton', tours=.03, trou=5)
MP, ph = engrener(MR, 2.0, 26, 12, math.radians(-42))
roue('Pignon_frein', 2.0, 12, 8, MP @ Matrix.Rotation(ph, 4, 'Z'), 'acier', tours=-.03*26/12, trou=3)
pp = MP.translation
L = Lot('Paliers_roue'); L.cyl((0, y0-18, ZR), (0, -YL-A+1, ZR), 5.6, 'acier', 10); L.rev([(10, 0), (8, 4), (3, 7)], (0, y0-14, ZR), -UY, 'bronze', 10)
L.cyl((pp.x, y0-18, pp.z), (pp.x, y0+10, pp.z), 3, 'acier', 8)
L.barreau((pp.x, y0+9, pp.z), (A, -YL-A+1, pp.z+30), 7, 5, G, haut=UY); L.barreau((pp.x, y0+9, pp.z), (A, -YL-A+1, pp.z-40), 7, 5, G, haut=UY)
L.boite(-A-2, A+2, -YL-A-2, -YL-A+1, ZR-16, ZR+16, 'fonte')
L.cyl((RR, y0, ZR), (36, y0, 1094), 1.2, 'acier', 5, False); L.cyl((24, y0, 1106), (4, y, 1150), 1.2, 'acier', 5, False)
L.rev([(12.5, -3), (12.5, 3)], (24, y0, 1094), UY, 'fonte', 12); L.rev([(3, -6), (3, 6)], (24, y0, 1094), UY, 'laiton', 8); L.boite(20, 28, y0+3, -YL-27, 1088, 1100, G)
L.cyl((-RR, y0, ZR), (-RR, y0, 356), 1.2, 'acier', 5, False)
for u in (-17, 17): L.cyl((-RR+u, y0, 200), (-RR+u, y0, 440), 1.8, 'acier', 6)
for z in (204, 436): L.boite(-RR-20, -RR+20, y0-4, y0+4, z-4, z+4, G); L.barreau((-RR+19, y0, z), (-A, -YL-A+1, z), 6, 4, G)
L.fin()
C = Lot('Contrepoids')
for k in range(6): C.boite(-RR-19, -RR+19, y0-13, y0+13, 260+k*17, 275+k*17, 'fonte' if k != 4 else R_)
C.cyl((-RR, y0, 361), (-RR, y0, 372), 4, 'laiton', 8)
anime(C.fin(), Matrix(), (-RR, y0, 310), (0, 0, 1), 'glisse', .045, 30, .5, nom='contrepoids')
# tringle de pédale : sous la membrure jusqu'au montant, puis jusqu'à l'armoire
L = Lot('Tringle'); L.tube(coudes([(452, -29, 1004), (16, -29, 1004), (16, -YL+A+5, 1004), (16, -YL+A+5, 180), (16, -YL-A-4, 180)], 6), 1.3, 'acier', 6)
for x in (340, 220, 100): L.boite(x-2, x+2, -31, -YT, 997, 1007, G)
for z in (880, 700, 420, 260): L.boite(A, 19, -YL+A+2, -YL+A+8, z-3, z+3, 'bronze')
L.fin()

# ============ 5. À HAUTEUR D'OEIL : armoire à engrenages du sémaphore (montant sud, face à la gare)
S = pan((0, -YL-A-1, 0), (0, -1, 0))
train_mural(S, 0, 138, dents=(30, 36, 14), angles=(12., -48.), tours=.12, m=.8, marge=9, detail=1)
affiche_ = plaque_id((0, -YL-A-5.05, 205), (0, -1, 0), [('VOIE HAUTE', 6.5), ('GRAISSEZ OU PAYEZ LA VOIE', 2.6), ('PROPRIÉTÉ DE LA FONDERIE', 2.3)], 50, 24)
L = Lot('Support_plaque'); L.boite(-26, 26, -YL-A-5, -YL-A+1, 193, 217, 'tole'); L.fin()
L = Lot('Platines_lampes'); L.boite(-A-2, A+2, -YL-A-1.6, -YL-A+1, 254, 282, 'tole'); 
for x in (-A+1, A-1): L.boulon((x, -YL-A-1.6, 260), (0, -1, 0), 2); L.boulon((x, -YL-A-1.6, 276), (0, -1, 0), 2)
L.fin()
applique(S, 0, 268, 'abat', 75, 9, 30, 2)
L = Lot('Manivelle_bras'); L.cyl((-34, -YL-A-4, 120), (-34, -YL-A-13, 120), 2, 'acier', 8); L.barreau((-34, -YL-A-12, 120), (-34, -YL-A-12, 98), 4.5, 3, G, haut=UY); L.cyl((-34, -YL-A-12, 99), (-34, -YL-A-23, 99), 2.3, 'laiton', 8); L.boite(-42, -20, -YL-A-4, -YL-A+2, 112, 128, 'fonte'); L.fin()
ancre('interaction', (-34, -YL-A-24, 100), (0, -1, 0), action='relever_semaphore')
# gong de canton : la came du poids le frappe quand le bras tombe
L = Lot('Gong'); y = -YL; L.boite(-A-24, -A+1, y-3, y+3, 372, 378, G); L.barreau((-A, y, 344), (-A-22, y, 373), 3, 3, G)
L.cyl((-A-21, y, 372), (-A-21, y, 356), .9, 'acier', 5); L.rev([(1.5, 6), (6, 4), (15, 1), (19, -3), (20, -4)], (-A-21, y-1, 336), -UY, 'bronze', 16, False); L.rev([(3.5, 5), (.3, 8)], (-A-21, y-1, 336), -UY, 'laiton', 8)
L.cyl((-A-21, y, 356), (-A-21, y, 336), .8, 'acier', 5); L.barreau((-A, y-9, 318), (-A-18, y-9, 326), 2, 2, G); L.rev([(3, -3), (3.4, 0), (3, 3)], (-A-18, y-8, 327), UY, 'laiton_mat', 8); L.boite(-A-3, -A+1, y-11, y+1, 312, 324, 'fonte'); L.fin()
ancre('interaction', (-A-36, -YL, 336), (-1, 0, 0), action='frapper_gong')
# rapiéçage sur le montant sud
rapiecage(pan((-A-3, -YL, 0), (-1, 0, 0)), 0, 215, 30, 58, R_, 5)

# ============ 6. ÉCHELLE ET BIDON D'HUILE (montant nord)
N = pan((0, YL+A+1, 0), (0, 1, 0))
echelle(N, 0, 0, 1112, larg=32, recul=14, crinoline=False)
L = Lot('Bidon'); y = YL
L.boite(-14, 14, y-14, y+14, 1127, 1131, G); L.rev([(17, 0), (19, 3), (19, 46), (17, 49), (6, 56), (6, 62), (7.5, 63), (7.5, 68), (.3, 71)], (0, y, 1129), UZ, 'laiton', 14)
for z in (1140, 1166): L.rev([(19.8, -1.6), (19.8, 1.6)], (0, y, z), UZ, 'bronze', 14, False)
L.cyl((0, y-17, 1134), (0, y-23, 1134), 2.6, 'bronze', 8)
L.tube(coudes([(0, y-22, 1134), (0, y-22, 1062), (6, 40, 1012), (6, 11, 985), (6, 8, 966)], 4), 1.1, 'cuivre', 5)
L.boite(1, 11, 5, 13, 955, 966, 'laine_laitier'); L.fin()
# gouttière des locataires : lèchefrite sous la mèche, chéneau de fer-blanc en pente, descente à la burette
L = Lot('Gouttiere_huile')
L.boite(-30, 30, 22, 40, 972, 974, 'fer_blanc'); L.boite(-30, 30, 38.8, 40, 974, 981, 'fer_blanc')
a, b = V3((-20, 36, 968)), V3((-18, YL-A-6, 942))
L.barreau(a, b, 9, 1.2, 'fer_blanc'); [L.barreau(a+V3((u, 0, 3)), b+V3((u, 0, 3)), 1, 6, 'fer_blanc') for u in (-4.5, 4.5)]
for t in (.3, .72): p = a.lerp(b, t); L.barreau(p, (-A, p.y, p.z+34), .8, .8, 'acier') if t > .5 else L.barreau(p, (p.x, p.y, 986), .8, .8, 'acier')
L.tube(coudes([tuple(b), (-20, YL-A-5, 930), (-20, YL-A-5, 156), (-32, YL-A-5, 138)], 5), 1.5, 'fer_blanc', 6)
for z in (760, 540, 330): L.boite(-22, -A+1, YL-A-7, YL-A-3, z-2.5, z+2.5, G)
L.boite(-46, -A+1, YL-A-16, YL-A+8, 100, 104, G); L.barreau((-A, YL-A-4, 72), (-44, YL-A-4, 100), 3, 3, G)
L.rev([(8, 0), (8.5, 2), (8.5, 18), (3, 23), (2.6, 30), (4.5, 31)], (-32, YL-A-5, 103.8), UZ, 'laiton_mat', 10); L.tube([(-40, YL-A-5, 121), (-45, YL-A-5, 119), (-44, YL-A-5, 110), (-40, YL-A-5, 108)], .9, 'laiton_mat', 5)
L.fin(); vapeur((-32, YL-A-5, 138), (0, 0, -1), .12, .02, .6, 'goutte', .4); ancre('interaction', (-32, YL-A-26, 118), (-1, 0, 0), action='prendre_burette')

# ============ 7. CAPILLAIRE (membrure nord) : lyre, descente, purge au pied
L = Lot('Capillaire'); yc, zc = 36., 1008.
L.tube(coudes([(-600, yc, zc), (-372, yc, zc), (-372, yc, zc+52), (-318, yc, zc+52), (-318, yc, zc), (-262, yc, zc)], 14), 7.5, 'laine_laitier', 9)
L.tube([(-262, yc, zc), (600, yc, zc)], 7.5, 'laine_laitier', 9)
for x in (-430, -90, 250, 520): L.rev([(8.4, -2.5), (8.4, 2.5)], (x, yc, zc), UX, G, 9, False)
for x in (-525, -225, 75, 375): L.boite(x-2, x+2, YT, yc+2, zc-11, zc-7, G)
L.tube(coudes([(24, yc, zc), (24, yc+16, zc), (24, YL-A-11, zc), (24, YL-A-11, zc-60), (24, YL-A-11, 130)], 10), 4.2, 'cuivre', 7)
for z in (860, 640, 420, 215): L.boite(A-1, 29, YL-A-13, YL-A-9, z-3, z+3, G)
L.rev([(7, -5), (8, 0), (7, 5)], (24, yc+14, zc), UY, 'fonte', 10)
L.rev([(3, 0), (10, 4), (10, 34), (6, 40), (4.2, 44)], (24, YL-A-11, 88), UZ, 'fonte', 10); L.cyl((24, YL-A-11, 90), (24, YL-A-11, 62), 2.4, 'cuivre', 6); L.cyl((24, YL-A-11, 63), (44, YL-A-11, 52), 2.4, 'cuivre', 6)
L.boite(A, 19, YL-A-18, YL-A-4, 96, 122, G)
# té vers la gare : la Capillaire de station se prend ici (tape pleine sur les piles sans gare)
L.cyl((24, YL-A-11, 190), (24, YL-24, 190), 4.4, 'cuivre', 7); L.rev([(7, -1.5), (7, 1.5)], (24, YL-25, 190), UY, 'laiton_mat', 9); L.fin()
robinet((24, YL-A-11, 165), UZ, (1, 0, 0), 4.2)
cadran(repere((24, YL-A-20.6, 214), (0, -1, 0)), 7.5, 10, 8, 3.2, divisions=10, animer=(.05, .7))
L = Lot('Piquage_mano'); L.cyl((24, YL-A-11, 214), (24, YL-A-20.4, 214), 1.6, 'laiton', 6); L.cyl((24, YL-A-20, 214), (24, YL-A-21, 214), 8.2, 'laiton', 10); L.fin()
vapeur((45, YL-A-11, 51), (1, 0, -.5), .35, .08, 1.2, rythme=.09)
affiche(pan((0, YL-A-4, 0), (0, -1, 0)), 0, 232, 'coup_capillaire', 40, graine=3)

# coffre de la brigade de voie (pied sud) : sable à rail, marteau, jauge ; on s'y assied pendant la ronde
L = Lot('Coffre_brigade'); y = -YL; L.boite(26, 78, y-20, y+20, 4, 40, 'peinture_verte'); L.boite(25, 79, y-21.5, y+21.5, 39.8, 44, 'tole')
for x in (30, 74): L.boite(x-4, x+4, y-18, y+18, 0, 4.2, G); L.boite(x-2, x+2, y-22, y-19.8, 10, 40, G); L.rivets([(x, y-22, z) for z in (14, 26, 37)], (0, -1, 0), 1.3, G, True)
L.boite(49, 55, y-22.6, y-20, 33, 41, 'laiton_mat'); L.cyl((36, y+4, 45.4), (68, y-6, 45.4), 1.5, 'acier', 6); L.boite(65, 72, y-12, y-1, 43.8, 50, 'acier'); L.boite(36, 46, y+8, y+16, 43.8, 45, 'laiton_mat')
L.col(25, 79, y-22, y+22, 0, 44); L.fin(); ancre('assise', (52, -YL-4, 44), (0, -1, 0)); ancre('interaction', (52, -YL-30, 40), (0, -1, 0), action='prendre_sable')

# colonne de détente de la Capillaire (montant nord, face -X) : reçoit les à-coups avant la descente
xc = -A-36
L = Lot('Colonne_detente'); L.rev([(.3, -22), (12, -18), (22, -8), (24, 0), (24, 170), (22, 178), (12, 188), (.3, 192)], (xc, YL, 440), UZ, 'cuivre', 10)
for z in (448, 525, 602): L.rev([(23, -4), (25, -4), (25, 4), (23, 4)], (xc, YL, z), UZ, 'laiton', 10, False)
for z in (470, 580): L.boite(xc+22, -A+1, YL-5, YL+5, z-4, z+4, G); L.barreau((-A, YL, z-44), (xc+23, YL, z), 4, 3, G, haut=UY)
L.tube(coudes([(xc, YL, 628), (xc, YL, 668), (xc, YL-29, 668), (24, YL-29, 668), (24, YL-A-11, 668)], 8), 3.6, 'cuivre', 7)
L.cyl((xc, YL, 420), (xc, YL, 390), 2.6, 'bronze', 8); L.fin()

# ============ 9. ASSISE : châssis riveté sous le plancher ; la pile y porte même au-dessus du puits de la chaussée
L = Lot('Sommier')
for u in (-A, A):
    L.boite(u-7, u+7, -YL-30, YL+30, -7, .4, G); L.boite(u-2.5, u+2.5, -YL-30, YL+30, -36, -6.8, V); L.boite(u-7, u+7, -YL-30, YL+30, -43, -35.8, G)
    L.barreau((u, -YL-8, -40), (u, YL-6, -186), 12, 9, V); L.barreau((u, YL-6, -36), (u, YL-6, -192), 12, 9, G, haut=UY)
    L.barreau((u, -12, -40), (u, -12, -112), 7, 5, G, haut=UY); L.barreau((u, -12, -110), (u, YL-8, -40), 6, 4, G)
    L.barreau((u, -YL-30, -4), (u, -YL-30, -40), 12, 9, G, haut=UY)
for y in (-YL, YL):
    L.boite(-142, 142, y-22, y+22, -5, .3, 'fonte'); L.boite(-142, 142, y-4, y+4, -30, -4.8, G)
L.barreau((-A, YL-6, -186), (A, YL-6, -186), 8, 7, G); L.barreau((-A, -12, -110), (A, -12, -110), 6, 5, G)
L.fin()

# ============ 8. COURANT : câble sur porcelaine au sud, descente, fusibles, lampe du montant nord
L = Lot('Cable'); yc = -31.
L.tube([(-600, yc, 1028), (600, yc, 1028)], 1.2, G, 5)
for x in range(-525, 600, 300): L.boite(x-1.5, x+1.5, yc, -YT-2, 1022, 1026, G); L.rev([(2, 0), (3.2, 2), (2, 4), (2.6, 6)], (x, yc, 1022), UZ, 'porcelaine', 5)
L.tube(coudes([(-24, yc, 1028), (-24, yc-14, 1050), (-A, -YL+A, 1100), (-A-2, -YL, 1122), (-A-2, -YL, 1132), (-A-2, YL, 1132), (-A-5, YL, 1100), (-A-5, YL, 190)], 5), 1.3, G, 5)
L.fin()
W = pan((-A-3.5, YL, 0), (-1, 0, 0))
fusibles(W, 0, 150, (2, 1), 6)
chaine_ = None
L = Lot('Brides_cable')
for z in (900, 620, 340, 240): L.boite(-A-7, -A+1, YL-2.5, YL+2.5, z-2, z+2, 'laiton_mat')
L.fin()

exporter(dict(titre='Rail aérien, travée', resume='Travée de 12 m du rail suspendu : poutre treillis, pile en portique, sémaphore à pédale', fiche='docs/ville/transports/lignes-de-rail-aerien.md'), taille=(1200, 0, 0), tolerer=('Graduation',), au_sol=False)
