"""Col de recharge (VIL-TRANS-COL). Colonne de plein des rouleurs, piquée sous l'Artère (axe à 540).
Repère : -Y = côté Rivets (chevalet pendulaire de l'Artère à y = -150), +Y = côté des cols au repos, +X = chaussée (porteuse), -X = trottoir et façade (à 140).
Vapeur : selle sur l'Artère -> col de cygne -> tête du fût -> (montée cachée) -> boîte à tiroir -> cylindre moteur -> échappement au Capillaire.
Refoulement 20 bar : cylindre de compression -> vanne à volant (verrou) -> montant -> joint tournant -> col de cuivre -> baïonnette. Eau : vanne enterrée -> montant -> col de tôle -> manche.
Effort : pistons -> crosse -> bielle -> maneton -> roue z120 m4 -> pignon z30 -> volant Ø700. Tout est posé sur le bâti de fonte, lui-même scellé dans le socle."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
demarrer('col_de_recharge', 'structure')
cos, sin, pi, rad = math.cos, math.sin, math.pi, math.radians
F = ('fer_noir', .4); G = ('fonte', .4); LA = ('laiton_mat', .2)
XM = 'peinture_noire'
Lot.boulon = lambda s, p, n, r=1.4, mat='fer_noir': s.rivets([p], n, r*1.3, mat)     # budget du brief : têtes de 10 triangles

def carre(a, z): return [(-a, -a, z), (a, -a, z), (a, a, z), (-a, a, z)]
def face(x=0., y=0., z=0., n=(1, 0, 0)):            # repère plan : X le long de la face, Y en haut, Z dehors
    n = V3(n); return base3((x, y, z), UZ.cross(n), n)

def grave(t, M, h, m='encre', _=0):
    o = texte(t, M, h, m, ep=.14); o.data.resolution_u = 1; return o          # la gravure mord la tôle ; courbes au plus juste pour le budget

# ================= 1. SOCLE : maçonnerie de scellement, fosse de purge, quatre montants, platine
L = Lot('Socle')
for k, (x0, x1, y0, y1) in enumerate(((-55, 55, -55, -38), (-55, 55, 38, 55), (-55, -30, -38, 38), (48, 55, -38, 38))):
    L.boite(x0, x1, y0, y1, 0, 7, ('brique', .5), '-z')
for i in range(-4, 5):                                                     # joints du scellement
    L.boite(i*12.2-.3, i*12.2+.3, -55.2, 55.2, .5, 6.6, ('cendre', .6))
L.boite(-30, 48, -38, 38, 0, 1.2, 'bitume', '-z')                          # fond de fosse, huile et eau
for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
    x, y = s*50, t*50
    L.boite(x-5.5, x+5.5, y-5.5, y+5.5, 6, 13, G)
    h = 154 if t < 0 else 98
    L.boite(x-3.8, x+3.8, y-3.8, y+3.8, 12, h, G)
    for a, b in ((13, 18), (58, 63), (h-6, h)): L.boite(x-4.8, x+4.8, y-4.8, y+4.8, a, b, G)
    L.boulon((x+s*5.4, y, 9.5), (s, 0, 0), 1.5); L.boulon((x, y+t*5.4, 9.5), (0, t, 0), 1.5)
L.trajet([(-49.5, -49.5, 156), (49.5, -49.5, 156), (49.5, 28, 156), (-49.5, 28, 156)], [(-3, -4), (2, -3), (3, 1), (5.5, 5), (5.5, 8), (3.5, 10), (-6, 10)], G, True)      # corniche de la platine
L.boite(-45, 45, -45, 27, 160, 166.5, G)
# capot de zinc en pente au-dessus du volant : la caisse n'est pas un bloc
for x0, x1 in ((-52, -18), (-18, 17), (17, 52)):
    L.add(('zinc', .25+.01*x0), [(x0+.4, 30, 167), (x1-.4, 30, 167), (x1-.4, 57, 99), (x0+.4, 57, 99), (x0+.4, 30, 164), (x1-.4, 30, 164), (x1-.4, 55, 97), (x0+.4, 55, 97)], [(0,3,2,1), (4,5,6,7), (0,1,5,4), (2,3,7,6), (0,4,7,3), (1,2,6,5)])
    L.barreau((x0, 30, 168), (x0, 57, 100), 2.2, 1.4, F)
    L.rivets([(x, y, z) for x in (x0+4, x1-4) for y, z in ((34, 157), (52, 111.6))], (0, .93, .37), 1., 'bronze', True)
L.barreau((52, 30, 168), (52, 57, 100), 2.2, 1.4, F)
for t in (-1, 1): L.rivets([(t*55.2, u, 162) for u in np.arange(-42, 25, 13)], (t, 0, 0), 1.3, F, True)
L.rivets([(u, -55.2, 162) for u in np.arange(-42, 43, 14)], (0, -1, 0), 1.3, F, True)
for s in (-1, 1):                                                          # consoles ajourées sous la platine
    for t in (-1,):
        L.prisme([(0, 0), (13, 16), (13, 19), (0, 19)], 2.4, G, base3((s*33, t*50+1.2, 138), UX*s, -UY*s), True)
def rect(a, y1, z): return [(-a, -a, z), (a, -a, z), (a, y1, z), (-a, y1, z)]
prof = [(56.5, 33, 155), (57, 33, 160), (50, 31, 167), (39, 29, 172), (32, 28, 181), (29, 27.5, 193), (27, 27, 197)]
for i, (p0, p1) in enumerate(zip(prof, prof[1:])):                        # toit galbé à quatre arêtiers : la caisse finit en cloche
    pts = rect(*p0)+rect(*p1)
    L.add(('fonte', .35) if i == 0 else ('cuivre', .8) if i in (2, 3) else ('zinc', .4), pts, [(j, (j+1) % 4, 4+(j+1) % 4, 4+j) for j in range(4)])
for j in range(4):
    L.tube([rect(*p)[j] for p in prof[1:]], 2.2, 'laiton_mat', 6, bouts=True)
    L.rev([(3.4, -2), (4.4, 1), (1.6, 4), (2.6, 7), (.3, 11)], rect(*prof[1])[j], UZ, 'laiton', 8)
for x in (-36, -18, 0, 18, 36): L.tube([(x, -a-.3, z) for a, y1, z in prof[1:] if a >= abs(x)], .9, F, 4)
L.col(-55, 55, -55, 34, 0, 166); L.col(-55, 55, 34, 57, 0, 100)
L.fin()

# ---- tôles des faces pleines (trottoir -X et repos +Y), trappe, traits du pompiste
L = Lot('Toles')
L.boite(-51.5, -49, -46, 30, 12, 156, ('tole', .45)); L.boite(-51.4, -49.1, 29, 50, 12, 98, ('tole_rouillee', .25))
L.add(('tole_rouillee', .25), [(-51.4, 29, 98), (-51.4, 52, 98), (-51.4, 29, 160), (-49.1, 29, 98), (-49.1, 52, 98), (-49.1, 29, 160)], [(0,2,1), (3,4,5), (1,2,5,4)])
L.add('tole', [(51.4, 29, 98), (51.4, 52, 98), (51.4, 29, 160), (49.6, 29, 98), (49.6, 52, 98), (49.6, 29, 160)], [(0,1,2), (3,5,4), (1,4,5,2)])
for z, y1 in ((13, 46), (62, 46), (105, 46), (154, 30)):
    L.boite(-52.6, -51, -46, y1, z-1.6, z+1.6, F); L.rivets([(-52.6, y, z) for y in np.linspace(-42, y1-4, 6)], (-1, 0, 0), .9, 'bronze', True)
L.boite(-53.4, -51, -37, 3, 22, 56, ('tole_rouillee', .35))                 # trappe de la purge du bâti
for z in (28, 49): L.boite(-54.6, -53, -39, -30, z-1.5, z+1.5, F)
L.cyl((-54.2, -3, 37), (-54.2, -3, 43), 1.3, 'laiton', 8)
L.boite(-52.8, -51, 14, 43, 70, 99, ('peinture_rouge', .5))                 # plaque rapportée, minium
L.rivets([(-52.9, y, z) for y in (16.5, 40.5) for z in (72.5, 96.5)], (-1, 0, 0), 1.1, 'fer_noir')
for k in range(11):                                                        # onze traits : pleins où le volant n'a pas fait ses tours
    y = -34+k*3.3+(k % 3)*.4; L.boite(-51.75, -51.4, y-.28, y+.28, 80+(k % 4)*.5, 90+(k % 5)*.6, 'acier_poli')
# face +Y : porte à deux gonds, ouïes
L.boite(-46, 46, 49, 51.5, 12, 99, ('tole', .35))
for x in (-44, 0, 44): L.boite(x-1.6, x+1.6, 51, 52.8, 12, 99, F); L.rivets([(x, 52.8, z) for z in range(18, 99, 19)], (0, 1, 0), .9, 'bronze', True)
for i in range(6): L.boite(6, 38, 50.5, 53.4, 22+i*7.5, 24.5+i*7.5, F)
L.boite(-38, -8, 51, 53, 24, 92, ('peinture_verte', .5)); L.cyl((-12, 54.5, 52), (-12, 54.5, 66), 1.1, 'laiton', 8)
for z in (34, 82): L.boite(-41, -32, 52.5, 54.6, z-1.4, z+1.4, F)
L.fin()
grave('V-2290', face(-51.55, -15, 74, (-1, 0, 0)), 4.6, 'email_blanc', 0)
grave('ONZE', face(-51.55, -20, 97, (-1, 0, 0)), 3.6, 'email_blanc', 0)

YP_V, ZC_V = 18., 42.
# ---- portails en arc : la machine se voit de la chaussée et des Rivets, sur un fond de tôle émaillée qui renvoie la lampe
def arc_(L, n, plan, c, demi, z0=106, fleche=40, z1=155):
    """tympan de fonte au-dessus d'un arc, archivolte de laiton rivée ; plan = abscisse de la face le long de n."""
    P = lambda u, z, d=0.: V3((plan+d, u, z)) if n == 'x' else V3((u, -plan-d, z))
    us = [c-demi*cos(pi*i/10) for i in range(11)]
    zs = [z0+fleche*sin(pi*i/10)**.8 for i in range(11)]
    for i in range(10):
        pts = [P(us[i], zs[i]), P(us[i+1], zs[i+1]), P(us[i+1], z1), P(us[i], z1)]
        pts += [V3(q)+(V3((2, 0, 0)) if n == 'x' else V3((0, -2, 0))) for q in pts]
        L.add(('fonte', .3), [tuple(q) for q in pts], [(0,1,2,3), (7,6,5,4), (0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0)])
    L.tube([tuple(P(u, z, 2.4)) for u, z in zip(us, zs)], 2.3, 'laiton', 6, bouts=True)
    L.rivets([P(us[i], zs[i]+5.5, 2) for i in range(1, 10, 2)], (1, 0, 0) if n == 'x' else (0, -1, 0), 1.5, 'fer_noir')
    for u in (c-demi, c+demi): L.tube([tuple(P(u, 9, 2.4)), tuple(P(u, z0, 2.4))], 2.3, 'laiton', 7, bouts=True)
L = Lot('Grilles')
arc_(L, 'x', 51.5, -8, 38); arc_(L, 'y', 52, 0, 43)
for x in (-22, 0, 22): L.tube([(x, -52.5, 11), (x, -52.5, 143 if x else 147)], .8, F, 4)
L.boite(-46.5, 46.5, -53.8, -51, 12.5, 15.5, F); L.boite(-46.5, 46.5, -53.8, -51, 84, 87, F)
L.boite(51, 53.8, -46.5, 46.5, 12.5, 15.5, F)
L.boite(51, 54.6, -46.5, 46.5, 61.5, 64.5, F)
L.boite(53.8, 55.4, -46, 46, 59.5, 66.5, ('acier', .25))                    # lisse de choc polie par les garde-boue
L.tube([(53, -28, 15), (53, -28, 140)], .9, F, 5)
L.rev([(36.5, -1.2), (39.5, -1.2), (40, 0), (39.5, 1.6), (36.5, 1.6), (36.5, -1.2)], (53.4, YP_V, ZC_V), UX, 'laiton_mat', 20, False)  # oculus du volant
for a in np.arange(10)*pi/5+.2: L.boulon((55.2, YP_V+38*cos(a), ZC_V+38*sin(a)), UX, 1.2)
for z in (14, 63): L.boulon((54 if z != 63 else 55.5, -46, z), (1, 0, 0), 1.2); L.boulon((54 if z != 63 else 55.5, 46, z), (1, 0, 0), 1.2)
for s in (-1, 1):                                                          # chocs de garde-boue à 60 : minium repris sur les montants d'angle
    L.boite(54.2, 55.3, s*50-4.4, s*50+4.4, 54, 72, ('peinture_rouge', .25 if s > 0 else .55))
    L.boite(55.2, 55.55, s*50-3, s*50+2, 59+s, 61+s, 'acier_poli')
L.fin()
L = Lot('Fond_clair')
for k in range(3):                                                         # carreaux d'émail rivés, quelques remplacés au zinc
    for h in range(4):
        m = ('zinc', .3) if (k*3+h) % 7 == 4 else ('email_blanc', .6+.1*((k+h) % 3))
        y0 = -45+k*25; z0 = 9+h*35.3
        L.boite(-49.4, -48.2, y0+.5, y0+24.5, z0+.5, z0+34.8, m); L.rivets([(-48.2, y0+q, z0+w) for q in (3, 22) for w in (3.5, 31.5)], (1, 0, 0), .9, 'fer_noir', True)
        if h < 3:
            x0 = -46+k*30.6; z0 = 9+h*29
            L.boite(x0+.5, x0+30.1, 47.8, 49.2, z0+.5, z0+28.5, m); L.rivets([(x0+q, 47.8, z0+w) for q in (3, 27) for w in (3.5, 25)], (0, -1, 0), .9, 'fer_noir', True)
L.fin()

# ================= 2. BÂTI ET PALIERS
ZC, YR, YP = 42., -12., 18.                                                # axe des arbres, centre de la roue, centre du pignon
L = Lot('Bati')
for x in (-19, 14): L.boite(x-3, x+3, -40, 38, 1, 11, G)
for y in (-34, 33): L.boite(-24, 40, y-3, y+3, 1, 9, G)
for x in (-19, 14):                                                        # paliers de l'arbre de roue, chapeau de bronze
    L.prisme([(-11, 0), (11, 0), (6, 31), (-6, 31)], 5, G, base3((x-2.5, YR, 10), UY, UX), True)
    L.rev([(6.2, -3.4), (6.2, 3.4)], (x, YR, ZC), UX, 'bronze', 12)
    for q in (-5, 5): L.boulon((x, YR+q*1.7, 11), UZ, 1.3)
    L.rev([(1.3, 0), (1.3, 3), (2, 4), (1.2, 5.5)], (x, YR, ZC+5.5), UZ, 'laiton', 8)
for x in (22.5, 34):                                                       # paliers de l'arbre du pignon
    L.prisme([(-9, 0), (9, 0), (5, 31), (-5, 31)], 4, G, base3((x-2, YP, 10), UY, UX), True)
    L.rev([(5, -2.6), (5, 2.6)], (x, YP, ZC), UX, 'bronze', 10); L.boite(x-3, x+3, YP-9, YP+9, 1, 11, G)
    L.rev([(1.1, 0), (1.1, 2.6), (1.7, 3.4), (1, 4.6)], (x, YP, ZC+4.4), UZ, 'laiton', 8)
# glissières de la crosse, portées par deux joues montées du bâti
for s in (-1, 1):
    y = YR+s*7.6
    L.boite(-2.2, 2.2, y-1.1, y+1.1, 56, 94, 'acier_poli')
    L.boite(-4, 4, min(y+s*1, y+s*4), max(y+s*1, y+s*4), 88, 93, G)
    L.barreau((-19, YR+s*15.5, 11), (-6, y+s*3, 90), 4.5, 2, G, UX)
    L.barreau((-6, y+s*3, 90), (0, y+s*2, 91), 3, 3, G, UZ)
L.fin()

# ================= 3. CYLINDRES EN TANDEM, tiroir, soupape
L = Lot('Cylindres'); o = (0, YR, 0)
L.rev([(13, 92), (19.5, 93), (19.5, 97), (17, 98), (17, 121), (19.5, 122), (19.5, 126), (10, 128)], o, UZ, ('peinture_rouge', .3), 20)
for z in (103, 109, 115): L.rev([(17.2, z-1), (17.9, z), (17.2, z+1)], o, UZ, 'laiton', 20, False)
L.rev([(4, 87), (4.6, 89), (4.6, 93)], o, UZ, 'laiton', 8)                   # presse-étoupe
L.rev([(8, 126), (8, 131), (14.5, 132), (14.5, 135), (12, 136), (12, 152), (14.5, 153), (14.5, 156), (8, 158), (5, 160.5)], o, UZ, ('cuivre', .3), 18)
for z in (139, 148): L.rev([(12.2, z-1.2), (13, z), (12.2, z+1.2)], o, UZ, 'laiton', 18, False)
for r, z in ((18.6, 97), (13.6, 135), (13.6, 153)):
    for a in np.arange(6)*pi/3+.2: L.boulon((r*cos(a)*.96, YR+r*sin(a)*.96, z), UZ, 1.)
L.boite(-27, -15.5, YR-9, YR+9, 97, 120, ('fonte', .35)); L.boite(-28.4, -26.8, YR-7, YR+7, 99, 118, 'laiton_mat')
for y in (-5.5, 5.5):
    for z in (101, 116): L.boulon((-28.4, YR+y, z), (-1, 0, 0), .9, 'acier')
L.boite(-46, 2, YR-2.5, YR+2.5, 156, 160.5, G)                              # entretoise sous la platine
L.col(-28, 18, YR-18, YR+18, 92, 160)
L.fin()
L = Lot('Tuyaux_cage')
# admission : descend du fût, détendeur, boîte à tiroir
L.tube(coudes([(-12, 4, 164), (-22, 4, 150), (-22, YR, 140), (-22, YR, 119)], 6), 3.6, 'laine_laitier', 8, bouts=True)
L.rev([(4.6, -3), (6.4, -1), (6.4, 3), (4.6, 5)], (-22, YR, 134), UZ, 'bronze', 10); L.rev([(2, 0), (2, 7), (3.6, 8), (3.6, 10)], (-22, YR-5, 135), (0, -1, 0), 'laiton', 8)
for z in (122, 148): L.rev([(4.8, -1), (4.8, 1)], (-22, YR if z < 140 else -.5, z), UZ, 'laiton_mat', 8)
# échappement à 4 bar, vers le Capillaire, sous le trottoir
L.tube(coudes([(-21, YR+9, 104), (-36, 8, 104), (-40, 26, 90), (-40, 26, 0)], 9), 4.2, ('cuivre', .5), 9, bouts=True)
for z in (6, 72): L.rev([(5.8, -1.5), (5.8, 1.5)], (-40, 26, z), UZ, 'fer_noir', 9)
# refoulement : compression -> vanne du coin
L.tube(coudes([(8, YR-4, 148), (28, -36, 144), (44, -36, 132), (44, -36, 119), (58, -36, 119)], 6), 2.6, 'cuivre', 8, bouts=True)
L.fin()

# ================= 4. ENGRENAGE, VOLANT, ÉQUIPAGE MOBILE (posé par le cycle « travail »)
R_M, BL = 12.5, 30.                                                        # manivelle, bielle
def zc_(t): a = 2*pi*t; return ZC+R_M*cos(a)+math.sqrt(BL**2-(R_M*sin(a))**2)
def pin(t): a = 2*pi*t; return V3((0, YR-R_M*sin(a), ZC+R_M*cos(a)))
pr = pivot('arbre_roue', (0, YR, ZC), None, UX)
pp = pivot('arbre_pignon', (0, YP, ZC), None, UX)
M1 = base3((27, YR, ZC), UY, UX); M2, ph = engrener(M1, .4, 120, 30, 0.)
with pris(pr):
    o1 = roue('Roue_120', .4, 120, 3.2, M1, 'bronze', 0., trou=2.2, bras=5, k=2); o1.data.bevel_depth = 0
    L = Lot('Arbre_roue'); L.cyl((-25, YR, ZC), (31, YR, ZC), 2.6, 'acier_poli', 12)
    L.rev([(5.6, -3), (5.6, 3.2), (3.4, 4)], (27, YR, ZC), UX, G, 12)
    for x in (-5.5, 5.5):                                                  # flasques de manivelle et contrepoids
        L.prisme([(-5, -3), (-4.6, R_M), (0, R_M+4.6), (4.6, R_M), (5, -3), (9, -9), (0, -12.5), (-9, -9)], 2.6, ('acier', .3), base3((x-1.3, YR, ZC), UY, UX), True)
    L.cyl((-7.5, YR, ZC+R_M), (7.5, YR, ZC+R_M), 2.4, 'acier_poli', 10)
    L.rev([(7, -1.6), (7, 1.6)], (-12, YR, ZC+3), UX, 'bronze', 14)        # excentrique du tiroir et du compteur
    L.fin(pr)
with pris(pp):
    o2 = roue('Pignon_30', .4, 30, 4.6, M2@Matrix.Rotation(ph, 4, 'Z'), 'acier', 0., trou=1.8, k=2); o2.data.bevel_depth = 0
    L = Lot('Volant'); c = V3((42, YP, ZC))
    L.cyl((19, YP, ZC), (47.5, YP, ZC), 2.2, 'acier_poli', 10)
    for x0, r0, r1 in ((38, 29.5, 34.4),):
        L.rev([(r0, x0), (r1, x0), (35, x0+1), (35, x0+7), (r1, x0+8), (r0, x0+8), (r0, x0)], (0, YP, ZC), UX, ('peinture_creme', .45), 36, False)
    for x in (37.9, 46.1): L.rev([(32.2, -.3), (34.3, -.3), (34.3, .3), (32.2, .3), (32.2, -.3)], (x, YP, ZC), UX, 'acier_poli', 36, False)   # jante brillante
    for i in range(7):                                                     # sept rais : la pose stroboscopique reste lisible à 24 images
        T = base3(c, UY, UX)@Matrix.Rotation(i*2*pi/7, 4, 'Z')
        L.prisme([(4, -3), (30.5, -1.9), (30.5, 1.9), (4, 3)], 4, ('peinture_rouge', .3), T@Matrix.Translation((0, 0, -2)), True)
    L.rev([(6.5, -5.5), (6.5, 5), (3.5, 6.5), (2, 7)], c, UX, G, 14)
    L.boite(46, 47, YP-2, YP+2, ZC+29.6, ZC+34, 'email_blanc')              # repère de tour, repeint
    L.fin(pp)
pc = pivot('crosse', (0, YR, zc_(0)))
with pris(pc):
    L = Lot('Crosse'); z = zc_(0)
    L.boite(-4.5, 4.5, YR-6.4, YR+6.4, z-4, z+4, 'bronze'); L.cyl((-7, YR, z), (7, YR, z), 1.8, 'acier_poli', 8)
    L.cyl((0, YR, z+3), (0, YR, z+36), 2.1, 'acier_poli', 10); L.rev([(3.4, -1.5), (3.4, 2)], (0, YR, z+5), UZ, 'acier', 6)
    L.fin(pc)
pb = pivot('bielle', pin(0))
with pris(pb):
    L = Lot('Bielle'); a, b = pin(0), V3((0, YR, zc_(0)))
    for x in (-3.2, 3.2):
        L.prisme([(-3.4, -2), (3.4, -2), (2.4, BL+2), (-2.4, BL+2)], 1.6, ('acier', .15), base3((x-.8, a.y, a.z), UY, UX), True)
    L.rev([(4.8, -4.4), (4.8, 4.4)], a, UX, 'bronze', 12); L.rev([(3.4, -4.4), (3.4, 4.4)], b, UX, 'bronze', 10); L.fin(pb)
pt = pivot('tige_tiroir', (-22, YR, ZC+3))
with pris(pt):
    L = Lot('Tige_tiroir')
    L.tube([(-12, YR, ZC+3), (-22, YR, ZC+14), (-22, YR, 101)], 1.2, 'acier_poli', 7, bouts=True)
    L.rev([(8.2, -1.9), (8.2, 1.9)], (-12, YR, ZC+3), UX, 'laiton', 16)
    L.fin(pt)
L = Lot('Guide_tiroir'); L.boite(-26, -18.5, YR-3, YR+3, 76, 81, G); L.barreau((-22, YR, 78), (-19, YR-18, 11), 3, 1.4, G, UX); L.fin()

# ================= 5. FÛT CANNELÉ, tête, bras de la lanterne
cann = lambda a, k: 1.25*np.cos(16*a)
for a, b in ((172, 262), (268, 392), (398, 442)):
    o = tour('Fut', [(22.2-(a-170)*.004, a), (22.2-(b-170)*.004, b)], Matrix(), 'peinture_rouge' if a < 200 else 'fonte', 48, cann); o['lisse'] = 30.
L = Lot('Brides_fut')
L.rev([(29, 165), (31, 167), (31, 173), (26, 176), (23.5, 188), (23, 190)], (0, 0, 0), UZ, G, 18, False)
for z in (265, 395):
    L.rev([(21, -5), (25.4, -4), (26.4, -2), (26.4, 2), (25.4, 4), (21, 5)], (0, 0, z), UZ, G, 14, False)
    for a in np.arange(6)*pi/3+.15: L.boulon((24.6*cos(a), 24.6*sin(a), z+4), UZ, 1.1)
for a in np.arange(8)*pi/4+.4: L.boulon((28*cos(a), 28*sin(a), 173), UZ, 1.5)
L.rev([(21.5, 436), (26, 440), (23.5, 444), (27.5, 452), (27.5, 472), (31, 475), (31, 479), (24, 482), (10, 488), (4, 489), (3.2, 494)], (0, 0, 0), UZ, ('fonte', .5), 18)
for a in np.arange(8)*pi/4: L.boulon((29*cos(a), 29*sin(a), 479), UZ, 1.1)
L.fin()
L = Lot('Potence_lanterne'); u = V3((.82, -.57, 0))
L.barreau(u*21+UZ*263, u*58+UZ*263, 3, 2.2, F, UZ); L.tube([u*22+UZ*230, u*30+UZ*238, u*38+UZ*253, u*48+UZ*262], .9, F, 5)
L.rev([(25.6, -2), (25.6, 2)], (0, 0, 231), UZ, F, 14, False); L.fin()
L = Lot('Habit_fut')
for z in (219, 243): L.rev([(23.4, -2), (24.4, 0), (23.4, 2)], (0, 0, z), UZ, 'laiton', 14, False)
L.rev([(23.3, -7), (23.7, 0), (23.3, 7)], (0, 0, 231), UZ, ('email_blanc', .75), 16, False)
for i in range(8):                                                          # échelons du graisseur, côté Rivets
    z = 196+i*31+(6 if i > 4 else 0)
    if 340 < z < 382 or 282 < z < 318: continue
    L.tube([(-8, -19, z), (-8, -28, z), (4, -28, z), (4, -19, z)], 1., 'acier_poli', 4)
L.fin()
Md = face(-6, -30.5, 420, (0, -1, 0))
L = Lot('Medaillon'); L.rev([(19, 0), (19, 2), (17, 3)], (-6, -28, 420), (0, -1, 0), ('email_blanc', .4), 18); L.rev([(18.4, 0), (21.4, 0), (21.4, 3.4), (18.4, 4)], (-6, -28, 420), (0, -1, 0), 'laiton', 18, False)
L.boite(-12, 0, -28.5, -19, 414, 426, F)
for a in np.arange(6)*pi/3+pi/6: L.boulon((-6+20*cos(a), -31.6, 420+20*sin(a)), (0, -1, 0), 1.1)
L.fin()
grave('4-07', face(-6, -31.1, 420, (0, -1, 0)), 12, 'encre', 0); lanterne(u*54+UZ*262, chaine=8, puissance=75, portee=9)

# ================= 6. PIQUAGE SUR L'ARTÈRE, col de cygne, robinet d'isolement à tige longue
L = Lot('Piquage')
def secteur(L, r0, r1, y0, y1, a0, a1, m, n=10):
    for i in range(n):
        q = [(r*cos(a), y, 540+r*sin(a)) for y in (y0, y1) for r, a in ((r0, a0+(a1-a0)*i/n), (r1, a0+(a1-a0)*i/n), (r1, a0+(a1-a0)*(i+1)/n), (r0, a0+(a1-a0)*(i+1)/n))]
        L.add(m, q, [(0,1,2,3), (7,6,5,4), (0,4,5,1), (2,6,7,3), (1,5,6,2), (0,3,7,4)])
secteur(L, 40.2, 50, 8, 28, pi, 2*pi, ('fonte', .35))                     # berceau : c'est lui qui porte
for y in (8, 28): secteur(L, 47, 55, y-2, y+2, pi, 2*pi, ('peinture_rouge', .45))
secteur(L, 40.2, 43.4, 11, 25, 0, pi, ('tole_rouillee', .3))              # sangle
for a in np.arange(1, 8)*pi/8: L.boulon((43.4*cos(a), 18, 540+43.4*sin(a)), (cos(a), 0, sin(a)), 1.6)
for a in np.arange(1, 8)*pi/8+pi: L.boulon((52*cos(a), 5.9, 540+52*sin(a)), (0, -1, 0), 1.7)
for s in (-1, 1):
    L.boite(s*49-8, s*49+8, 7, 29, 532, 540, G); L.boite(s*49-8, s*49+8, 7, 29, 541, 548, G)
    for y in (12, 24): L.boulon((s*52, y, 548), UZ, 2.2); L.cyl((s*52, y, 524), (s*52, y, 553), 1.1, 'acier', 6)
    L.barreau((s*19, 4, 481), (s*36, 15, 510), 6, 3.4, G, UY)             # goussets : la selle tient au fût
L.rev([(12, 582), (12, 586), (8, 588), (7.4, 592)], (0, 18, 0), UZ, ('bronze', .3), 10)
for a in np.arange(6)*pi/3: L.boulon((10*cos(a), 18+10*sin(a), 586), UZ, 1.1)
trajet = [(0, 18, 590), (0, 18, 610), (-36, 14, 614), (-61, 4, 600), (-61, 0, 560), (-61, 0, 500), (-61, 0, 462), (-24, 0, 462)]
L.tube(coudes(trajet, 13), 6.6, ('tole', .35), 8, bouts=True)
for p, d in (((0, 18, 598), UZ), ((-61, 0, 548), UZ), ((-61, 0, 478), UZ), ((-31, 0, 462), UX)):
    L.rev([(9, -1.8), (9, 1.8)], p, d, 'fer_noir', 10)
    for a in np.arange(3)*2*pi/3: q = repere(p, d)@V3((7.8*cos(a), 7.8*sin(a), 1.8)); L.boulon(q, d, .9)
L.rev([(7, -11), (10, -6), (10.6, 0), (10, 6), (7, 11)], (-61, 0, 515), UZ, ('bronze', .25), 12)   # robinet d'isolement
L.rev([(5, 0), (5, 9), (6.6, 10), (6.6, 13), (2, 15)], (-61, -8, 515), (0, -1, 0), 'laiton', 10)
# tige de manœuvre : renvoi d'angle puis volant à hauteur de bras, côté trottoir
L.tube(coudes([(-61, -22, 515), (-61, -26, 515), (-61, -26, 500), (-59, -26, 186)], 4), 1.3, 'acier', 6, bouts=True)
L.boite(-65, -57, -30, -19, 511, 520, G)
for z in (250, 380):
    L.barreau((-61+(380-z)*.008, -26, z), (-18, -12, z), 2.6, 1.4, F, UZ); L.rev([(2.8, -2), (2.8, 2)], (-61+(515-z)*.0064, -26, z), UZ, 'bronze', 8)
L.boite(-63, -52, -32, -20, 176, 188, G); L.barreau((-57, -26, 180), (-44, -26, 164), 5, 2, F, UY)
L.fin()
volant((-66, -26, 182), (-1, 0, 0), 11, 'peinture_rouge', 4, tige=6)

# ================= 7. CE QU'ON TOUCHE : vanne du col et son verrou, dérivation, cadran double, compteur, purge
L = Lot('Vanne_col')
L.rev([(4.2, -8), (6.4, -5), (6.4, 5), (4.2, 8)], (58, -36, 119), UZ, ('bronze', .25), 12)                    # corps de la vanne du col, dehors
L.cyl((58, -36, 119), (64, -36, 119), 2.4, 'laiton', 8)
L.boite(53, 57, -42, -30, 116, 122, G)
# montant à 20 bar vers le joint tournant : suivre du doigt
m_ = [(58, -36, 124), (58, -36, 160), (40, -30, 182), (27, -20, 200), (27, -20, 336), (23, -15, 346)]
L.tube(coudes(m_, 8), 2.9, 'cuivre', 8, bouts=True)
for z in (206, 248, 278, 322): L.rev([(4, -1.3), (4, 1.3)], (27, -20, z), UZ, 'laiton_mat', 6); L.barreau((27, -20, z), (17, -12, z), 2.4, 1.4, F, UZ)
# verrou : une tringle monte de la broche à un doigt qui entre dans le disque du col
L.tube(coudes([(61, -44, 127), (61, -44, 160), (43, -40, 184), (33, -16, 206), (33, -16, 341)], 6), .9, 'acier_poli', 4)
L.boite(58, 63, -46, -36, 124, 130, F)
for z in (232, 262): L.barreau((33, -16, z), (19, -9, z), 2, 1.2, F, UZ)
L.boite(30, 36, -19, -13, 336, 346, G)
# dérivation vers l'Artère pour la citerne, sous le volant de vanne
L.tube(coudes([(58, -36, 113), (58, -36, 84), (58, -52, 84), (58, -52, 74)], 5), 2.3, 'cuivre', 8, bouts=True)
L.rev([(3.6, -5), (4.8, -2), (4.8, 2), (3.6, 5)], (58, -36, 96), UZ, 'laiton', 10); L.rev([(3.2, -3), (3.2, 3)], (58, -52, 72), UZ, ('bronze', .2), 8)
L.fin()
volant((71, -36, 119), (1, 0, 0), 15, 'laiton', 4, tige=8)
volant((66, -36, 96), (1, 0, 0), 6, 'peinture_rouge', 3, tige=4)

# cadran double (noir : Artère ; rouge : refoulement) et compteur à tambours, face trottoir
Mc = face(-55, 12, 140, (-1, 0, 0))
L = Lot('Support_cadran'); L.boite(-55.6, -51, -5, 29, 122, 158, G); L.fin()
cadran(Mc, 12.5, 25, 20, 16, 50, animer=(.03, 1.1))
A = Mc@Matrix.Rotation(rad(90+135-270*20/25), 4, 'Z')@Matrix.Translation((0, 0, 12.5*.42+.55))
o = maillage('Aiguille_rouge', [(-3, -.5, 0), (10, 0, 0), (-3, .5, 0)], [(0, 1, 2)], 'peinture_rouge'); o.matrix_world = A; oscillant(o, .09, 1.)
L = Lot('Compteur')
L.boite(-57.5, -51, -36, 2, 108, 134, ('peinture_verte', .35))
L.boite(-58.6, -57.2, -34, 0, 119.5, 131, 'laiton_mat'); L.boite(-58.6, -57.2, -28, -6, 109.5, 117.5, 'laiton_mat')
for k, c in enumerate('2318'): L.cyl((-58.2, -5-k*7.6+1.6, 125.2), (-58.2, -5-k*7.6-5, 125.2), 4.3, 'email_blanc' if k else 'peinture_rouge', 14)
L.boite(-57.5, -52, -36, 2, 134, 136.5, 'zinc')
L.rivets([(-57.6, y, z) for y in (-34.5, .5) for z in (110, 132.5)], (-1, 0, 0), .9, 'laiton')
L.tube(coudes([(-52, -30, 108), (-46, -30, 100), (-46, -16, 60), (-20, -12, 52)], 5), .7, 'acier', 5)   # commande prise sur l'excentrique
L.fin()
for k, c in enumerate('2318'): grave(c, face(-62.6, -6.7-k*7.6, 125.2, (-1, 0, 0)), 5.6, 'encre' if k else 'email_blanc', 0)
grave('TH', face(-58.62, -24, 113.5, (-1, 0, 0)), 4, 'encre', 0); grave('128 L', face(-58.62, -11, 113.5, (-1, 0, 0)), 4, 'encre', 0)

# purge : robinet de laiton côté Rivets, langue de glace, flaque gelée
L = Lot('Purge')
L.tube(coudes([(-6, YR-17, 98), (-6, -48, 96), (-30, -55, 96), (-30, -61, 96), (-30, -61, 40)], 5), 1.7, 'cuivre', 7, bouts=True)
L.rev([(2.8, -4), (3.8, 0), (2.8, 4)], (-30, -61, 80), UZ, 'laiton', 10); L.cyl((-30, -61, 80), (-30, -67, 80), .9, 'laiton', 6); L.boite(-35, -25, -68.4, -67, 79, 81.4, 'laiton')
for z in (60, 92): L.barreau((-30, -61, z), (-30, -53, z), 2.4, 1.2, F, UZ)
for dx, z0, l, r in ((0, 40, 17, 2.3), (-2, 41, 9, 1.4), (2.2, 40.5, 6, 1.1)):
    L.rev([(.15, -l), (r*.45, -l*.55), (r, 0)], (-30+dx, -61, z0), UZ, 'verre', 6)
for x, y, r, h in ((-30, -62, 13, 5.5), (-22, -59, 8, 2.8), (-39, -64, 7, 2)): L.rev([(r, 0), (r*.7, h*.45), (r*.2, h), (.2, h*1.05)], (x, y, 0), UZ, 'verre', 7)
L.fin()

# plaques : tarif du plein, consigne du verrou, métrage, propriété
plaque_id((-51.65, -29, 92), (-1, 0, 0), [('UN THERME', 3.8), ('ONZE COUPS', 3.8)], 30, 13, 'laiton_mat')
L = Lot('Cons_verrou'); L.boite(53.5, 55.4, -25, 13, 84, 103, ('email_blanc', .35)); L.boite(52, 54, -23, -19, 63, 86, F); L.boite(52, 54, 7, 11, 63, 86, F); L.fin()
grave('FERMEZ', face(55.42, -6, 98), 5.4, 'encre_rouge', 0); grave('PUIS TOURNEZ', face(55.42, -6, 89.5), 4.3, 'encre', 0)
plaque_id((0, -55.9, 162.5), (0, -1, 0), [('COL 4-07', 4.2)], 30, 6.6)

# ================= 8. EAU : vanne enterrée à vis, montant galvanisé ; strapontin, gaffe, burette
L = Lot('Eau')
e_ = [(-44, 46, 0), (-44, 46, 28), (-58, 30, 44), (-58, 30, 150), (-40, 30, 184), (-20, 19, 204), (-20, 19, 280), (-17, 16, 290)]
L.tube(coudes(e_, 9), 4.2, ('zinc', .45), 9, bouts=True)
for z in (60, 140): L.rev([(5.8, -2), (5.8, 2)], (-58, 30, z), UZ, 'fer_noir', 9); L.barreau((-58, 30, z), (-51, 30, z), 4, 2, F, UZ)
L.rev([(5.8, -2), (5.8, 2)], (-20, 19, 240), UZ, 'fer_noir', 9)
L.rev([(10, 0), (10, 2.4), (7, 3)], (-46, 66, 0), UZ, G, 12); L.cyl((-46, 66, 0), (-46, 66, 58), 1.8, F, 8); L.boite(-48.4, -43.6, 63.6, 68.4, 56, 62, 'acier'); L.cyl((-58, 66, 63), (-34, 66, 63), 1.4, 'acier_poli', 8)
L.rev([(3, 0), (4, 3), (3, 7)], (-44, 55, 9), (0, 1, 0), 'laiton', 8); L.cyl((-44, 46, 12), (-44, 57, 12), 1.8, 'cuivre', 7)      # vidange
L.fin()
L = Lot('Gaffe')                                                           # le croc qui ramène la chaînette
L.cyl((33, 58, 3), (30, 54.5, 164), 1.5, 'acier', 7); L.tube([(30, 54.5, 162), (30, 56, 172), (30, 61, 172), (30, 62, 165)], .9, 'fer_noir', 6, bouts=True)
L.cyl((33, 58, 0), (33, 58, 4), 2.4, 'fer_noir', 7); L.boite(27, 34, 51, 57, 90, 95, F); L.boite(29, 37, 51, 61, 0, 2, F)
L.fin()
L = Lot('Strapontin')
L.boite(-30, 8, 53, 76, 45, 48.5, ('tole', .2)); L.boite(-28, 6, 55, 74, 48.3, 48.9, 'acier_poli')          # deux fesses de fonte ont poli la tôle
for x in (-27, 5): L.barreau((x, 52, 20), (x, 72, 45), 3, 1.6, F, UX); L.barreau((x, 52, 45), (x, 74, 45), 3, 1.6, F, UZ)
L.boite(12, 40, 51, 64, 76, 79, F); L.rev([(4.6, 0), (4.6, 12), (1.6, 15), (1.2, 19)], (18, 58, 79), UZ, ('laiton', .3), 10); L.tube([(18, 58, 95), (20, 58, 102), (27, 58, 106)], .55, 'laiton', 5); L.rev([(3.6, 0), (3.6, 9), (2, 10)], (23, 57, 79), UZ, ('fer_blanc', .5), 9)
L.fin()

# ================= 9. SOUPAPE à 22 bar : sort de la platine, côté Rivets
L = Lot('Soupape'); p = (-34, -34, 0)
L.rev([(7, 166), (7, 169), (3.6, 171), (3.6, 196), (6.4, 198), (6.4, 210), (3, 212)], p, UZ, ('bronze', .3), 12)
L.tube(coudes([(-34, -34, 204), (-48, -44, 204), (-52, -47, 224)], 5), 2.8, 'cuivre', 8, bouts=True); L.rev([(3, 0), (5, 6), (4.2, 6.2)], (-52, -47, 223), (-.2, -.15, 1), 'cuivre', 10)
L.barreau((-42, -34, 215), (-5, -34, 215), 1.8, 2.4, 'acier', UZ); L.boite(-44, -40, -37, -31, 205, 217, G); L.cyl((-34, -34, 210), (-34, -34, 214), 1.2, 'acier_poli', 7)
L.rev([(3, -5), (6.4, -3), (6.4, 3), (3, 5)], (-9, -34, 208), UZ, G, 12); L.cyl((-9, -34, 213), (-9, -34, 216), .8, 'acier', 6)
L.fin()

# ================= 10. LES DEUX COLS : collier tournant, bras, haubans (repos vers +Y, travail vers +X)
def treillis(L, p0, p1, haut, q0, q1, m, n=5):
    """membrure haute cintrée sur mât, montants et diagonales jusqu'au tube : la flèche se lit de loin."""
    p0, p1, q0, q1 = V3(p0), V3(p1), V3(q0), V3(q1)
    hs = [p0.lerp(p1, i/n) for i in range(n+1)]; bs = [q0.lerp(q1, i/n) for i in range(n+1)]
    L.tube([tuple(h) for h in hs], 2., m, 6, bouts=True)
    for i in range(n):
        L.tube([tuple(hs[i]), tuple(bs[i])], 1.3, F, 4); L.tube([tuple(hs[i]), tuple(bs[i+1])], 1.1, m, 4)
        L.rivets([tuple(hs[i]+UX*2)], (1, 0, 0), 2.4, 'laiton')
def collier_(L, z0, z1):
    L.rev([(23.5, z0), (29, z0), (30.5, z0+2), (30.5, z0+6), (28, z0+7), (28, z1-7), (30.5, z1-6), (30.5, z1-2), (29, z1), (23.5, z1)], (0, 0, 0), UZ, ('bronze', .3), 20, False)
    for a in np.arange(8)*pi/4: L.boulon((28.6*cos(a), 28.6*sin(a), z1), UZ, 1.1)
    for a in (pi*.75, pi*1.25): L.rev([(1.4, 0), (1.4, 3), (2.2, 4), (1.2, 5.6)], (27.4*cos(a), 27.4*sin(a), (z0+z1)/2), (cos(a), sin(a), 0), 'laiton', 8)
cv = pivot('col_vapeur', (0, 0, 360))
with pris(cv):
    L = Lot('Col_vapeur'); collier_(L, 345, 378)
    L.rev([(10.5, 26), (12, 29), (12, 36), (9, 38)], (0, 0, 360), UY, ('bronze', .3), 16)            # presse-étoupe du joint tournant
    for y0, y1, m, r in ((37, 92, ('tole', .3), 8), (92, 128, ('tole_rouillee', .25), 8.4), (128, 186, ('tole', .45), 8), (186, 240, ('cuivre', .45), 7.6)):
        L.rev([(r*.92, 0), (r, 1.5), (r, y1-y0-1.5), (r*.92, y1-y0)], (0, y0, 360), UY, m, 14, False)
    for y in (38, 92, 128, 186, 238): L.rev([(8.9, -1.2), (8.9, 1.2)], (0, y, 360), UY, F, 10); L.boite(-1.6, 1.6, y-1.2, y+1.2, 367.5, 371.5, F)
    for y, x, z in ((104, 7.2, 362), (112, 6, 366), (150, -7, 364), (168, 7, 358)):                      # coups de lance dans la tôle
        L.rev([(3.6, -1.5), (2.8, .6), (1, 1.2)], (x, y, z), (x, 0, z-360), ('tole', .7), 7)
    L.cyl((0, 238, 360), (0, 252, 360), 4, 'cuivre', 12); L.rev([(7, -3), (7, 3)], (0, 248, 360), UY, 'fer_noir', 12)
    L.tube(coudes([(0, 248, 360), (0, 261, 360), (0, 261, 347)], 8), 4.4, 'cuivre', 12, bouts=True)
    L.rev([(4.6, 0), (6.6, -2), (6.6, -9), (5, -10), (3, -10)], (0, 261, 353), UZ, 'laiton', 16)
    L.rev([(8.5, -1.4), (10.5, 0), (8.5, 1.4)], (0, 261, 346), UZ, 'peinture_rouge', 16, False)          # bec à baïonnette
    for a in np.arange(3)*2*pi/3+.5: L.cyl((6*cos(a), 261+6*sin(a), 346), (10*cos(a), 261+10*sin(a), 346), 1.5, 'laiton', 8)
    L.rev([(4, 0), (.2, .2)], (0, 261, 343), UZ, 'trou', 12)
    # contrepoids et mât de hauban
    L.boite(-3.5, 3.5, -46, -27, 356, 364, F); L.rev([(10, -12), (15, -9), (15, 9), (10, 12)], (0, -48, 359), UX, G, 16)
    for x in (-10, 10): L.rev([(15.6, -1.4), (15.6, 1.4)], (x, -48, 359), UX, ('peinture_rouge', .4), 16)
    L.cyl((0, 30, 376), (0, 30, 404), 2.6, F, 8); L.boite(-2.4, 2.4, 26.5, 33.5, 376, 379, F); L.rev([(3.6, -2), (3.6, 2)], (0, 30, 404), UX, 'bronze', 10)
    treillis(L, (0, 30, 414), (0, 224, 372), 0, (0, 40, 368), (0, 224, 367), ('peinture_rouge', .35), 4); L.tube([(0, -46, 372), (0, 30, 414)], 1.2, 'acier', 6); L.cyl((0, 30, 376), (0, 30, 414), 2.8, F, 8)
    L.rev([(12, -1.4), (12, 1.4)], (0, 212, 388), UX, ('email_blanc', .4), 20); L.rev([(11.4, -1.9), (13.8, -1.9), (13.8, 1.9), (11.4, 1.9), (11.4, -1.9)], (0, 212, 388), UX, 'peinture_rouge', 20, False)
    for s in (-1, 1): L.rev([(5.5, 0), (5.5, .8)], (s*1.4, 212, 388), (s, 0, 0), 'peinture_rouge', 14)
    L.fin(cv)
    vapeur((0, 32, 371), (0, .2, 1), .25, .05, .35, 'vapeur', .4, cv)
    ancre('prise_vapeur', (0, 261, 343), (0, 0, -1), (0, -1, 0), cv)
ce = pivot('col_eau', (0, 0, 300))
with pris(ce):
    L = Lot('Col_eau'); collier_(L, 288, 314)
    L.rev([(11.5, 26), (11.5, 34), (9.5, 36)], (0, 0, 300), UY, G, 16)
    L.rev([(7.5, 0), (7.5, 205)], (0, 36, 300), UY, ('zinc', .35), 14, False)
    for y in (38, 90, 145, 196, 239): L.rev([(8.4, -1.5), (8.4, 1.5)], (0, y, 300), UY, F, 10)
    L.boite(-7.8, 7.8, 116, 134, 292, 304, ('tole_rouillee', .3))                                       # manchon de fortune
    L.tube(coudes([(0, 240, 300), (0, 254, 300), (0, 254, 290)], 8), 7.4, ('zinc', .35), 12, bouts=True)
    pts = [(12.5, 292), (10.4, 282), (12, 274), (9.6, 266), (11, 260), (8.6, 254)]                       # manche de mailles
    L.rev([(r, z) for r, z in pts[::-1]], (0, 254, 0), UZ, 'mailles', 14, False)
    for r, z in ((13, 291), (12.4, 274), (11.4, 261), (9.2, 254.5)):
        L.rev([(r-1.4, -1.3), (r, -1.3), (r+.5, 0), (r, 1.3), (r-1.4, 1.3)], (0, 254, z), UZ, 'bronze', 10, False)
    L.rev([(6, 0), (.2, .2)], (0, 254, 255), UZ, 'trou', 12)
    L.tube([(0, 254, 254)]+[(8.4, 254-84*q, 254+42*q+(-4)*4*q*(1-q)) for q in np.linspace(.08, 1, 12)], .7, 'acier_poli', 4)   # chaînette polie
    L.boite(-1.2, 9, 168, 172, 292, 297, F)
    for l, dy, dx in ((11, 6, 2), (7, 2, -5), (5, -5, 3)): L.rev([(.15, -l), (1.5, 0)], (dx, 254+dy, 254), UZ, 'verre', 6)
    L.cyl((0, 28.5, 313), (0, 28.5, 334), 2.2, F, 8); treillis(L, (0, 28.5, 336), (0, 216, 310), 0, (0, 40, 307), (0, 216, 307), ('zinc', .3), 4)
    L.fin(ce)
    vapeur((0, 254, 250), (0, 0, -1), .6, .03, .5, 'goutte', 1.4, ce)

# cône de glace sous la manche au repos
L = Lot('Glace')
for x, y, r, h in ((0, 254, 24, 14), (9, 244, 13, 6), (-12, 268, 10, 4)):
    L.rev([(r, 0), (r*.66, h*.3), (r*.34, h*.55), (r*.14, h), (.2, h*1.1)], (x, y, 0), UZ, 'verre', 8)
L.fin()

# ================= 11. COLLISIONS, LUMIÈRE, VAPEUR, ANCRES
L = Lot('Corps'); L.col(-26, 26, -26, 26, 166, 480); L.col(-68, -52, -34, 36, 0, 200); L.col(-30, 8, 52, 76, 0, 49); L.fin()
L = Lot('Lueur'); L.boite(-6, 4, 40, 44, 118, 121, F); L.rev([(1.8, 0), (2.6, 3), (.4, 6)], (-1, 40, 112), UZ, 'lampe', 8); L.rev([(3, 0), (3, 2)], (-1, 40, 118), UZ, 'laiton', 8); L.barreau((-1, 42, 120), (-1, 50, 120), 2, 1, F); L.fin()
lampe((-1, 34, 108), 75, (1., .62, .36), 3.5, groupe='atelier')
lampe((36, -22, 88), 55, (1., .66, .38), 2.5, groupe='atelier')
L = Lot('Veilleuse'); L.rev([(2, 0), (3, 3), (.5, 7)], (34, -26, 88), UZ, 'lampe', 8); L.rev([(3.4, -2), (3.4, 0)], (34, -26, 88), UZ, 'laiton', 8); L.barreau((34, -26, 87), (53, -28, 87), 1.6, 1., F); L.fin()
vapeur((-30, -62, 40), (0, -.3, -1), .25, .03, .4, 'goutte', .7)
vapeur((-30, -60, 88), (-.3, -.8, .3), .35, .05, .9, 'vapeur', .12)
vapeur((-52, -47, 231), (-.2, -.15, 1), .5, .08, 1.6, 'vapeur', .07)
vapeur((0, YR-20, 122), (0, -.4, 1), .2, .12, .25, 'chaleur')
ancre('interaction', (90, -36, 119), (1, 0, 0), action='vanne')
ancre('interaction', (-82, -26, 182), (-1, 0, 0), action='isoler')
ancre('poste', (95, -55, 0), (-1, .3, 0), metier='pompiste')
ancre('assise', (-11, 66, 49), (0, 1, 0))
ancre('file', (260, 0, 0), (0, 1, 0), rang=0)

# ================= 12. CYCLES
def liss(x): x = min(max(x, 0.), 1.); return x*x*(3-2*x)
def machine(t):
    """un tour de la grande roue par seconde. Volant et pignon posés à 2 tr/s au lieu de 4 : à 24 images, 60° par image écraserait la jante entre deux poses."""
    tourner(pr, z=360*t); tourner(pp, z=-720*t)
    a, b = pin(t), V3((0, YR, zc_(t)))
    placer(pc, dz=zc_(t)-zc_(0)); orienter(pb, pin(0), (0, YR, zc_(0)), a, b); placer(pt, dz=3*sin(2*pi*t+pi/2)-3)
def repos(t):
    machine(0); tourner(cv, z=0); tourner(ce, z=0)
def travail(t):
    machine(t); tourner(cv, z=-90); tourner(ce, z=-90)
def ouvre(t):
    machine(0); k = liss(t/.82); r = sin(pi*min(max((t-.82)/.18, 0), 1))*1.6                                  # arrivée lourde : léger dépassement
    tourner(cv, z=-90*k-r); tourner(ce, z=-90*liss((t-.08)/.82)-r*.7)
cycle('repos', .1, repos)
cycle('travail', 1.0, travail)
cycle('ouvre', 5.0, ouvre, boucle=False)

exporter(dict(titre='Col de recharge', resume='Colonne de plein des rouleurs : surpresseur au pied, col à vapeur et col à eau sous l\'Artère', fiche='docs/ville/transports/col-de-recharge.md', metier='pompiste'), tolerer=('Glace_verre', 'Graduation'))
