"""Rail aérien suspendu, travée répétable de 12 m (axe X) : poutre treillis à gousset, rail en I pendu dessous, pile en portique à x = 0.
Effort : galets -> aile basse du rail -> membrure basse -> poutre treillis et tirants -> traverse de tête -> deux montants treillis -> massifs de brique et de pierre.
Signal : la roue écrase la lame-pédale -> tringle sous la membrure -> montant sud -> armoire à engrenages -> le poids tombe, le bras du sémaphore bascule ; la rame suivante le relève.
Rappel : câble du levier -> poulie du chapiteau -> roue de laiton de 150 cm (couple de frein module 20) -> gueuses guidées sur la face sud.
Huile : bidon de laiton en tête du montant nord (rempli par l'échelle) -> mèche sur le rail ; les égouttures vont à la gouttière des locataires, puis à la burette du pied.
Vapeur : la Capillaire longe la membrure nord (lyre de dilatation), descend le montant nord, purge au pied. Courant : câble sur porcelaine au sud, fusibles, deux lampes.
Assise : sous z = 0, châssis et consoles lient les deux pieds ; au-dessus du puits, le montant sud porte en console sur le nord.
Limite : tout se répète tous les 12 m (sémaphore compris) ; la fiche voudrait un bras par canton de 120 m.
Gabarit : la rame (demi-largeur 140,1 cm, de z = 587 à 937) a au moins 16 cm de jeu de chaque côté ; rien ne descend côté intérieur.
Entretien : brigade de voie, chaque nuit (marteau, burette, jauge). Repère : z = 0 au plancher des Presses, plan de roulement à z = 900, la rame passe entre les montants (libre : 314 cm)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import anime, train_mural; from export import exporter
demarrer('rail_aerien', 'structure'); pi = math.pi
G = 'fer_noir'; V = 'peinture_verte'; R_ = 'tole_rouillee'
YL = 174.; A = 14.                       # axe des montants, demi-côté en Y (libre pour la rame : 2 x 157 cm)
def wx(z): return 19.+45.*max(0., 1-(z-44)/720.)**2    # demi-largeur en X : pied évasé, fût droit
ZB = 976.; YT = 20.                      # dessous de la membrure basse, demi-largeur de la poutre
ZT = lambda x: 1040+96*(1-(x/600)**2)    # membrure haute en arc : haute au droit de la pile, égale aux deux bouts

# ============ 1. LE RAIL : profil en I continu d'un bout à l'autre, joint de dilatation à x = -300
def rail(x0, x1):
    L = Lot('Rail'); L.boite(x0, x1, -16, 16, 892, 900, 'acier', '-x+x'); L.boite(x0, x1, -2.5, 2.5, 899.8, 914, 'fer_noir', '-x+x')
    L.boite(x0, x1, -4.5, 4.5, 913.8, 920, 'fer_noir', '-x+x'); L.boite(x0, x1, -9, 9, 962, 976.3, 'fer_noir', '-x+x'); L.fin()
rail(-600, -300.3); rail(-299.7, 600)
L = Lot('Etriers')                                                    # tous les 150 : tige plate chapée, le jour passe entre elles
for x in range(-525, 600, 150):
    L.boite(x-3.5, x+3.5, -2.2, 2.2, 919.5, 962.4, 'fer_noir', '-z+z'); L.boite(x-11, x+11, -5, 5, 919.6, 925, 'fer_noir'); L.boite(x-11, x+11, -8, 8, 955, 962.4, 'fer_noir')
    for u in (-7, 7): L.boulon((x+u, -5.1, 922.3), (0, -1, 0), 2.2); L.boulon((x+u, -8.1, 958.6), (0, -1, 0), 2.2)
L.fin()
L = Lot('Eclisses')
for s in (-1, 1):
    L.boite(-336, -264, s*3.9-1.5, s*3.9+1.5, 903, 917, R_)
    for x in (-322, -278): L.boulon((x, s*5.4, 910), (0, s, 0), 2.4, 'acier' if x == -292 else G)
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
        L.barreau((a, y, ZT(a)-4), (b, y, ZT(b)-4), 14, 11, V, bouts=False)
        p, q = ((a, b) if a < 0 else (b, a))                           # diagonales tendues vers la pile
        L.barreau((p, y+s*3, ZT(p)-7), (q, y+s*3, ZB+10), 9, 2.4, G, haut=UY, bouts=False)
    for i, x in enumerate(XS):
        u0, u1 = (x, x+5) if i == 0 else (x-5, x) if i == 8 else (x-4, x+4)
        L.boite(u0, u1, y-3, y+3, ZB+4, ZT(x)-2, G, '-z+z')
        for z, sz in ((ZB+14, 1), (ZT(x)-9, -1))[:2 if i % 4 == 0 else 1]:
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
def chord(z, u, v, s): return V3((u*wx(z), s*YL+v*A, z))
def montant(s):
    y0 = s*YL; L = Lot('Montant_'+('n' if s > 0 else 's'))
    H = [44, 125, 215, 300, 390, 480, 575, 670, 765, 865, 970, 1055, 1127]
    for u in (-1, 1):
        for v in (-1, 1):
            for a, b in zip(H, H[1:]): L.barreau(chord(a, u, v, s), chord(b, u, v, s), 7.5, 6.4, V, haut=UY, bouts=False)
    for i, (a, b) in enumerate(zip(H, H[1:])):
        for v in (-1, 1):                                              # faces larges : croix en bas, zigzag en haut
            for u in ((-1, 1) if a < 480 else ((-1,) if i % 2 else (1,))):
                L.barreau(chord(a, u, v, s)+V3((0, v*(.8+.5*u), 0)), chord(b, -u, v, s)+V3((0, v*(.8+.5*u), 0)), 5, 1.2, R_ if (i*3+u+v) % 11 == 0 else G, haut=UY, bouts=False)
        for u in (-1, 1): L.barreau(chord(a, u, -u if i % 2 else u, s), chord(b, u, u if i % 2 else -u, s), 3.6, 1.2, G, haut=UX, bouts=False)
    for z in (50, 215, 390, 575, 765, 970, 1110):
        w = wx(z)
        for v in (-1, 1): L.boite(-w-3, w+3, y0+v*A-3.6, y0+v*A+3.6, z-3.5, z+3.5, G)
        for u in (-1, 1): L.boite(u*w-3, u*w+3, y0-A+3, y0+A-3, z-2.5, z+2.5, G, '-y+y')
        for u in (-1, 1): L.boite(u*w-9, u*w+9, y0+s*(A+3), y0+s*(A+4.4), z-10, z+10, G); L.rivets([(u*w+q, y0+s*(A+4.4), z+r) for q, r in ((-4, -5), (4, 5))], (0, s, 0), 1.6, G, True)
    # chapiteau : assise de brique, tablette de pierre, dé de fonte sous la tête
    L.boite(-26, 26, y0-20, y0+20, 1090, 1108, ('brique', .8)); L.boite(-34, 34, y0-25, y0+25, 1107.8, 1127, 'pierre'); L.boite(-29, 29, y0-22, y0+22, 1083, 1090.2, 'fonte')
    for a, b in zip(H, H[1:]): L.col(-wx(a)-3, wx(a)+3, y0-A-3, y0+A+3, a if a > 44 else 0, b)
    L.fin()
    M = Lot('Massif_'+('n' if s > 0 else 's'))
    M.boite(-78, 78, y0-21, y0+21, 0, 32, ('brique', .7), '-z'); M.boite(-82, 82, y0-23, y0+23, 31.8, 44, 'pierre')
    for u in (-1, 1):
        M.boite(u*64-13, u*64+13, y0-19, y0+19, 43.8, 52, 'fonte')
        for v in (-1, 1): M.cyl((u*73, y0+v*13, 50), (u*73, y0+v*13, 66), 2, 'acier', 6); M.boulon((u*73, y0+v*13, 53), UZ, 3.6, 'tole_rouillee')
    M.col(-82, 82, y0-23, y0+23, 0, 44); M.fin()
montant(1); montant(-1)
depot(12, 46, -YL-20, -YL+20, 44, 4, 'cendre', 3); depot(-46, -12, YL-20, YL+20, 44, 5, 'cendre', 7)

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
lame(0, 205, 17, 'peinture_rouge'); lame(145, 172, 21.6, 'email_blanc', .35); lame(-36, 0, 6, G, .1); lame(-52, -30, 13, 'fonte', 2)
B.cyl((4, y-15, 1159), (4, y-3, 1159), 3, 'laiton', 8)
lx, lz = pb(-46, -12); B.rev([(13, -2), (17, -2), (17, 2), (13, 2), (13, -2)], (lx, y-11, lz), -UY, 'fonte', 12, False); B.rev([(13.2, 0), (.3, 1.5)], (lx, y-11, lz), -UY, 'signal_rouge', 12, False)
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
L.barreau((pp.x, y0+9, pp.z), (wx(pp.z+30), -YL-A+1, pp.z+30), 7, 5, G, haut=UY); L.barreau((pp.x, y0+9, pp.z), (wx(pp.z-40), -YL-A+1, pp.z-40), 7, 5, G, haut=UY)
L.boite(-wx(ZR)-2, wx(ZR)+2, -YL-A-3.8, -YL-A+1, ZR-16, ZR+16, 'fonte')
L.cyl((RR, y0, ZR), (36, y0, 1094), 1.2, 'acier', 5, False); L.cyl((24, y0, 1106), (4, y, 1150), 1.2, 'acier', 5, False)
L.rev([(12.5, -3), (12.5, 3)], (24, y0, 1094), UY, 'fonte', 12); L.rev([(3, -6), (3, 6)], (24, y0, 1094), UY, 'laiton', 8); L.boite(20, 28, y0+3, -YL-27, 1088, 1100, G)
L.cyl((-RR, y0, ZR), (-RR, y0, 356), 1.2, 'acier', 5, False)
for u in (-17, 17): L.cyl((-RR+u, y0, 200), (-RR+u, y0, 440), 1.8, 'acier', 6)
for z in (204, 436): L.boite(-RR-20, -RR+20, y0-4, y0+4, z-4, z+4, G); L.barreau((-RR+19, y0, z), (-wx(z), -YL-A+1, z), 6, 4, G)
L.fin()
C = Lot('Contrepoids')
for k in range(6): C.boite(-RR-19, -RR+19, y0-13, y0+13, 260+k*17, 275+k*17, 'fonte' if k != 4 else R_)
C.cyl((-RR, y0, 361), (-RR, y0, 372), 4, 'laiton', 8)
anime(C.fin(), Matrix(), (-RR, y0, 310), (0, 0, 1), 'glisse', .045, 30, .5, nom='contrepoids')
# tringle de pédale : sous la membrure jusqu'au montant, puis jusqu'à l'armoire
def flanc(z, s, u=1, e=5., dy=0.): return (u*(wx(z)+e), s*YL+dy, z)
L = Lot('Tringle'); L.tube(coudes([(452, -29, 1004), (30, -29, 1004), (30, -YL, 1004)]+[flanc(z, -1, 1, 6) for z in (960, 575, 390, 215, 180)]+[(wx(180)+6, -YL-A-4, 180), (20, -YL-A-4, 180)], 4), 1.3, 'acier', 5)
for x in (340, 220, 100): L.boite(x-2, x+2, -31, -YT, 997, 1007, G)
for z in (765, 575, 390, 215): L.boite(wx(z)+1, wx(z)+8, -YL-3, -YL+3, z-3, z+3, 'bronze')
L.fin()

# ============ 5. À HAUTEUR D'OEIL : armoire à engrenages du sémaphore (montant sud, face à la gare)
S = pan((0, -YL-A-1, 0), (0, -1, 0))
L = Lot('Fond_armoire'); L.boite(-wx(130)-2, wx(130)+2, -YL-A-1.2, -YL-A+2, 92, 186, 'tole'); L.fin()
train_mural(S, 0, 138, dents=(30, 24), angles=(-18.,), tours=.12, m=.8, marge=8, grille=False, detail=0)
affiche_ = plaque_id((0, -YL-A-5.05, 205), (0, -1, 0), [('VOIE HAUTE', 8.5), ('GRAISSEZ OU PAYEZ LA VOIE', 2.9)], 56, 24, 'email_blanc')
L = Lot('Support_plaque'); L.boite(-wx(215)-2, wx(215)+2, -YL-A-5, -YL-A+1, 193, 218, 'tole'); L.fin()
L = Lot('Platines_lampes'); L.boite(-wx(268)-2, wx(268)+2, -YL-A-1.6, -YL-A+1, 254, 282, 'tole'); 
for x in (-wx(268)+3, wx(268)-3): L.boulon((x, -YL-A-1.6, 260), (0, -1, 0), 2); L.boulon((x, -YL-A-1.6, 276), (0, -1, 0), 2)
L.fin()
applique(S, 0, 268, 'abat', 75, 9, 30, 2)
L = Lot('Manivelle_bras'); L.cyl((-34, -YL-A-4, 120), (-34, -YL-A-13, 120), 2, 'acier', 8); L.barreau((-34, -YL-A-12, 120), (-34, -YL-A-12, 98), 4.5, 3, G, haut=UY); L.cyl((-34, -YL-A-12, 99), (-34, -YL-A-23, 99), 2.3, 'laiton', 8); L.boite(-42, -20, -YL-A-4, -YL-A+2, 112, 128, 'fonte'); L.fin()
ancre('interaction', (-34, -YL-A-24, 100), (0, -1, 0), action='relever_semaphore')
# gong de canton : la came du poids le frappe quand le bras tombe
gx = -wx(350)-22
L = Lot('Gong'); y = -YL; L.boite(gx-3, -wx(375)+2, y-3, y+3, 372, 378, G); L.barreau((-wx(340), y, 340), (gx-1, y, 373), 3, 3, G)
L.cyl((gx, y, 373), (gx, y, 340), .9, 'acier', 5); L.rev([(1.5, 6), (6, 4), (15, 1), (19, -3), (20, -4)], (gx, y-1, 328), -UY, 'bronze', 12, False); L.rev([(3.5, 5), (.3, 8)], (gx, y-1, 328), -UY, 'laiton', 8); L.fin()
ancre('interaction', (gx-15, -YL, 328), (-1, 0, 0), action='frapper_gong')

# ============ 6. ÉCHELLE ET BIDON D'HUILE (montant nord)
N = pan((0, YL+A+1, 0), (0, 1, 0))
echelle(N, 0, 0, 1112, larg=32, recul=14, crinoline=False)
L = Lot('Scellements')
for z in np.linspace(40, 1092, 6): L.boite(-wx(z), wx(z), YL+A-1, YL+A+1.5, z-2.5, z+2.5, G)
L.fin()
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
for t in (.3, .72): p = a.lerp(b, t); L.barreau(p, (-wx(p.z+34), p.y, p.z+34), .8, .8, 'acier') if t > .5 else L.barreau(p, (p.x, p.y, 986), .8, .8, 'acier')
L.tube(coudes([tuple(b), (-30, YL, 935)]+[flanc(z, 1, -1, 6) for z in (880, 575, 390, 215, 140)], 5), 1.5, 'fer_blanc', 5)
for z in (765, 575, 390): L.boite(-wx(z)-8, -wx(z)-1, YL-3, YL+3, z-2.5, z+2.5, G)
bx = -wx(104)-13
L.boite(bx-14, -wx(102)+2, YL-12, YL+12, 100, 104, G); L.barreau((-wx(72), YL, 72), (bx-10, YL, 100), 3, 3, G)
L.rev([(8, 0), (8.5, 2), (8.5, 18), (3, 23), (2.6, 30), (4.5, 31)], (bx, YL, 103.8), UZ, 'laiton_mat', 10); L.tube([(bx-8, YL, 121), (bx-13, YL, 119), (bx-12, YL, 110), (bx-8, YL, 108)], .9, 'laiton_mat', 5)
L.fin(); vapeur((flanc(140, 1, -1, 6)), (0, 0, -1), .12, .02, .6, 'goutte', .4); ancre('interaction', (bx, YL-26, 118), (0, 1, 0), action='prendre_burette')

# ============ 7. CAPILLAIRE (membrure nord) : lyre, descente, purge au pied
L = Lot('Capillaire'); yc, zc = 36., 1008.
L.tube(coudes([(-600, yc, zc), (-372, yc, zc), (-372, yc, zc+52), (-318, yc, zc+52), (-318, yc, zc), (-262, yc, zc)], 14), 7.5, 'laine_laitier', 9)
L.tube([(-262, yc, zc), (600, yc, zc)], 7.5, 'laine_laitier', 9)
for x in (-430, -90, 250, 520): L.rev([(8.4, -2.5), (8.4, 2.5)], (x, yc, zc), UX, G, 9, False)
for x in (-525, -225, 75, 375): L.boite(x-2, x+2, YT, yc+2, zc-11, zc-7, G)
L.tube(coudes([(34, yc, zc), (34, yc+16, zc), (34, YL, zc), (34, YL, zc-50)]+[flanc(z, 1, 1, 9) for z in (880, 575, 390, 215, 130)], 6), 4.2, 'cuivre', 7)
for z in (765, 575, 390, 215): L.boite(wx(z)+1, wx(z)+10, YL-3.5, YL+3.5, z-3, z+3, G)
L.rev([(7, -5), (8, 0), (7, 5)], (34, yc+14, zc), UY, 'fonte', 10)
px = wx(130)+9
L.rev([(3, 0), (10, 4), (10, 34), (6, 40), (4.2, 44)], (px, YL, 88), UZ, 'fonte', 10); L.cyl((px, YL, 90), (px, YL, 62), 2.4, 'cuivre', 6); L.cyl((px, YL, 63), (px+20, YL, 52), 2.4, 'cuivre', 6)
L.boite(wx(110), px-6, YL-6, YL+6, 96, 122, G)
# té vers la gare : la Capillaire de station se prend ici (tape pleine sur les piles sans gare)
L.cyl((wx(190)+9, YL, 190), (wx(190)+9, YL-22, 190), 4.4, 'cuivre', 7); L.rev([(7, -1.5), (7, 1.5)], (wx(190)+9, YL-23, 190), UY, 'laiton_mat', 9); L.fin()
robinet((wx(165)+9, YL, 165), UZ, (1, 0, 0), 4.2)
vapeur((px+21, YL, 51), (1, 0, -.5), .35, .08, 1.2, rythme=.09)

# coffre de la brigade de voie (pied sud) : sable à rail, marteau, jauge ; on s'y assied pendant la ronde
L = Lot('Coffre_brigade'); y = -YL; L.boite(82, 130, y-19, y+19, 4, 40, 'peinture_verte'); L.boite(81, 131, y-20.5, y+20.5, 39.8, 44, 'tole')
for x in (87, 125): L.boite(x-4, x+4, y-17, y+17, 0, 4.2, G)
L.boite(103, 109, y-21.6, y-19, 33, 41, 'laiton_mat'); L.cyl((90, y+4, 45.4), (120, y-6, 45.4), 1.5, 'acier', 6); L.boite(117, 124, y-12, y-1, 43.8, 50, 'acier')
L.col(81, 131, y-21, y+21, 0, 44); L.fin(); ancre('assise', (110, -YL-4, 44), (0, -1, 0)); ancre('interaction', (110, -YL-29, 40), (0, -1, 0), action='prendre_sable')

# ============ 9. ASSISE : châssis riveté sous le plancher ; la pile y porte même au-dessus du puits de la chaussée
L = Lot('Sommier')
for u in (-48, 48):
    L.boite(u-7, u+7, -YL-30, YL+30, -7, .4, G); L.boite(u-2.5, u+2.5, -YL-30, YL+30, -36, -6.8, V); L.boite(u-7, u+7, -YL-30, YL+30, -43, -35.8, G)
    L.barreau((u, -YL-8, -40), (u, YL-6, -186), 12, 9, V); L.barreau((u, YL-6, -36), (u, YL-6, -192), 12, 9, G, haut=UY)
    L.barreau((u, -12, -40), (u, -12, -112), 7, 5, G, haut=UY); L.barreau((u, -12, -110), (u, YL-8, -40), 6, 4, G)
    L.barreau((u, -YL-30, -4), (u, -YL-30, -40), 12, 9, G, haut=UY)
for y in (-YL, YL):
    L.boite(-84, 84, y-22, y+22, -5, .3, 'fonte'); L.boite(-84, 84, y-4, y+4, -30, -4.8, G)
L.barreau((-48, YL-6, -186), (48, YL-6, -186), 8, 7, G); L.barreau((-48, -12, -110), (48, -12, -110), 6, 5, G)
L.fin()

# ============ 8. COURANT : câble sur porcelaine au sud, descente, fusibles, lampe du montant nord
L = Lot('Cable'); yc = -31.
L.tube([(-600, yc, 1028), (600, yc, 1028)], 1.2, G, 5)
for x in range(-525, 600, 300): L.boite(x-1.5, x+1.5, yc, -YT-2, 1022, 1026, G); L.rev([(2, 0), (3.2, 2), (2, 4), (2.6, 6)], (x, yc, 1022), UZ, 'porcelaine', 5)
L.tube(coudes([(-24, yc, 1028), (-24, yc-14, 1050), (-22, -YL+A, 1100), (-A-12, -YL, 1122), (-A-12, -YL, 1132), (-A-12, YL, 1132)]+[flanc(z, 1, -1, 4, 8.) for z in (1083, 970, 765, 575, 390, 215, 190)], 4), 1.3, G, 5)
L.fin()
W = pan((-wx(150)-4, YL, 0), (-1, 0, 0))
L = Lot('Dos_fusibles'); L.boite(-wx(150)-12, -wx(175)+3, YL-13, YL+13, 138, 190, 'tole'); L.fin()
fusibles(W, 0, 150, (2, 1), 6)
chaine_ = None
L = Lot('Brides_cable')
for z in (970, 765, 575, 390, 215): L.boite(-wx(z)-6, -wx(z)+1, YL+5.5, YL+10.5, z-2, z+2, 'laiton_mat')
L.fin()

exporter(dict(titre='Rail aérien, travée', resume='Travée de 12 m du rail suspendu : poutre treillis, pile en portique, sémaphore à pédale', fiche='docs/ville/transports/lignes-de-rail-aerien.md'), taille=(1200, 0, 0), tolerer=('Graduation',), au_sol=False)
