"""Cheminée de la Chaudière-mère, 240 m (fiche ENE-CHAU-CHEM). Vue surtout de loin, sept exemplaires tournés chacun autrement.
Ombre : massif octogonal, contreforts inégaux, fût de brique cerclé, tour de service au registre (angle avant gauche), chambre à poussière sur colonnes (angle arrière droit),
collerettes de pierre, galerie de tête, cage pare-étincelles, monte-charge à briques en pylône riveté avec treuil au pied,
paliers de largeurs différentes, grande guérite du guetteur en encorbellement, couronne de dents et paratonnerres, potence et nacelle de rejointoiement.
Chemin des gaz : carneaux voûtés -> chambre à poussière (trémies, bennes) -> fût -> panache. Le registre : treuil à roue de 40 dents, chaîne, contrepoids, règle graduée."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
demarrer('cheminee_mere', 'structure')
rg = np.random.default_rng(417)
G = 200.                                   # niveau de la rue : la pièce est posée 2 m sous la chaussée, le bas est le massif enterré
Ztop = 22800.
def R(z): t = min(max((z-G)/(Ztop-G), 0), 1); return 325.+575.*(1-t)**1.12
def pol(a, r, z=0.): a = math.radians(a); return V3((r*math.cos(a), r*math.sin(a), z))
ANG = lambda a: (math.cos(math.radians(a)), math.sin(math.radians(a)))
N = 28                                     # pans du fût et des ceintures
I = Matrix()

# ============ 1. massif octogonal (24 m d'un pan à l'autre) ============
ZS = G+900
def octo(d, z): return [(d/math.cos(math.pi/8)*math.cos(math.pi/8+k*math.pi/4), d/math.cos(math.pi/8)*math.sin(math.pi/8+k*math.pi/4), z) for k in range(8)]
L = Lot('Socle')
L.trajet(octo(1200, 0), [(-60, 0), (0, 0), (0, G), (-60, G)], 'pierre', True)
L.trajet(octo(1190, 0), [(-60, G-4), (0, G-4), (0, G+90), (-8, G+98), (-60, G+98)], 'pierre', True)
L.trajet(octo(1175, 0), [(-60, G+90), (0, G+90), (0, ZS-90), (-60, ZS-90)], 'brique', True)
L.trajet(octo(1175, 0), [(-30, ZS-92), (14, ZS-86), (14, ZS-60), (28, ZS-48), (28, ZS-8), (16, ZS+4), (-60, ZS+4)], 'pierre', True)
P = octo(1180, ZS); L.add('beton', P, [tuple(range(8))]); P0 = octo(1170, G); L.add('pierre', P0, [tuple(range(7, -1, -1))])
L.fin()
# modénature des pans : arcs de décharge, chaînes de brique, trappes de ramonage à volant
def face(a): return pan(pol(a, 1175), (ANG(a)[0], ANG(a)[1], 0))
for i, a in enumerate(range(0, 360, 45)):
    if a in (45, 225): continue           # masqués par la tour et la chambre
    Mx = face(a); L = Lot('Arc_socle', Mx); w = 300 + (i % 3)*30
    pts = [(-w/2, G+90)]+[(w/2*math.cos(t), G+430+w/2*math.sin(t)) for t in np.linspace(math.pi, 0, 9)]+[(w/2, G+90)]
    L.suit(pts, [(-4, -2), (14, -2), (18, 24), (-4, 34)], 'refractaire', radial=True)
    L.bosse(-w/2+4, w/2-4, G+96, G+430, 2, ('brique', .75), 1)
    for x in (-430, 430): L.bosse(x-32, x+32, G+100, ZS-90, 11, 'brique', 3)
    if a in (0, 90, 270, 180):
        L.bosse(-55, 55, G+110, G+270, 8, 'fonte', 2)
        for x in (-36, 36):
            for z in (G+128, G+252): L.boulon((x, -8, z), (0, -1, 0), 4)
        L.boite(-66, -46, -12, -7, G+130, G+145, 'fer_noir'); L.boite(-66, -46, -12, -7, G+235, G+250, 'fer_noir')
        L.tube([(math.cos(t)*24, -26, G+190+math.sin(t)*24) for t in np.linspace(0, 2*math.pi, 11)], 3, 'peinture_rouge', 5, False)
        for t in (0, math.pi/3, 2*math.pi/3): L.barreau((-24*math.cos(t), -26, G+190-24*math.sin(t)), (24*math.cos(t), -26, G+190+24*math.sin(t)), 3, 3, 'peinture_rouge')
        L.cyl((0, -26, G+190), (0, -6, G+190), 4.5, 'acier', 6)
    # coulures sous la corniche
    for k in range(3):
        x = rg.uniform(-420, 420); h = rg.uniform(120, 360); L.boite(x-7, x+7, -1.6, 1, ZS-90-h, ZS-88, ('brique', 1.), '+y')
    L.fin()
    if a in (0, 90, 180, 270): ancre('interaction', Mx@V3((0, -55, G+150)), Mx.to_3x3()@V3((0, -1, 0)), action='ramonage')

# tout ce qu'on longe à hauteur d'œil : ancres en croix, tube de prise de tirage en cuivre, affiche des ramoneurs
for a in (0, 90, 135, 180, 270, 315):
    Mx = face(a); L = Lot('Ancrages', Mx)
    for x in (-270, 270):
        for u in (1, -1): L.barreau((x-44, -9, G+560-44*u), (x+44, -9, G+560+44*u), 12, 5, 'fer_noir')
        L.rev([(16, -1), (14, 12), (6, 16)], (x, -5, G+560), (0, -1, 0), 'tole_rouillee', 8); L.boite(x-6, x+6, -2.4, 1, G+300, G+512, 'tole_rouillee', '+y')
    L.tube([(-480, -28, G+44), (-190, -28, G+44), (-190, -28, G+108), (-190, 2, G+108)], 6, 'cuivre', 6)
    for x in (-420, -300): L.boite(x-6, x+6, -32, 1, G+34, G+54, 'fonte')
    L.cyl((-300, -28, G+44), (-300, -40, G+44), 3, 'laiton', 6); L.rev([(11, -2), (11, 2)], (-300, -42, G+44), (0, -1, 0), 'peinture_rouge', 8)
    L.boite(150, 480, -2, 1, G+90, G+104, ('brique', 1.), '+y')
    L.fin()
affiche(face(0), 265, G+120, 'tarif_ramonage', 62, graine=3)
affiche(face(180), -270, G+120, 'tarif_ramonage', 62, graine=8)

# gargouilles d'évacuation de la terrasse et caniveau
for a in (22.5, 112.5, 202.5, 292.5):
    d = pol(a, 1); L = Lot('Gargouille'); p = pol(a, 1248, ZS-18); L.barreau(pol(a, 1230, ZS-12), pol(a, 1310, ZS-30), 26, 14, 'zinc'); L.fin()
    vapeur(pol(a, 1311, ZS-36), tuple(d-UZ*3), debit=.15, taille=.1, vitesse=.6, genre='goutte')

# ============ 2. fût de brique conique ============
def fut(z0, z1, mat, suie, k=5):
    # viroles à UV cylindriques remises à zéro à chaque tronçon : l'appareil de brique garde son échelle sur 240 m
    L = Lot('Fut_%d' % int(z0)); Z = np.linspace(z0, z1, k)
    for za, zb in zip(Z, Z[1:]):
        for i in range(N):
            a0, a1 = 360*i/N, 360*(i+1)/N; V = [tuple(pol(a0, R(za), za)), tuple(pol(a1, R(za), za)), tuple(pol(a1, R(zb), zb)), tuple(pol(a0, R(zb), zb))]
            u0 = (math.radians(a0)*R(z0)*.01) % 24.; u1 = u0+math.radians(a1-a0)*R(z0)*.01; v0 = ((za-z0)*.01) % 24.; v1 = v0+(zb-za)*.01
            L.add((mat, suie), V, [(0, 1, 2, 3)], [(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    L.fin()
fut(ZS-10, 3300, 'brique', .35, 4)
fut(3300, 3520, 'brique', 1.0, 2)                         # la bande sombre du premier conduit (31 m)
fut(3520, 9000, 'brique', .3); fut(9000, 15200, 'brique', .42); fut(15200, 19600, 'brique', .58); fut(19600, Ztop+20, 'brique', .82)
L = Lot('Bandeaux_fut')
for z in (3296, 3524): L.rev([(R(z)-4, z-14), (R(z)+9, z-6), (R(z)+9, z+6), (R(z)-4, z+14)], (0, 0, 0), UZ, 'pierre', N, False)
L.fin()

# ceintures de fer tous les 6 m, serrage à vis, larmes de rouille sous chaque serrage
L = Lot('Ceintures'); S = Lot('Serrages')
for k, z in enumerate(np.arange(1500, Ztop-200, 570)):
    if abs(z-3300) < 260 or abs(z-3520) < 200: z += 300
    r = R(z); L.rev([(r-5, z-30), (r+13, z-28), (r+13, z+28), (r-5, z+30)], (0, 0, 0), UZ, 'fer_noir' if k % 7 != 3 else 'tole_rouillee', N, False)
    a = -90+ (k*137.5) % 360; T = Matrix.Rotation(math.radians(a), 4, 'Z')
    S.boite(r+6, r+42, -24, 24, z-22, z+22, 'fonte', '-x', T=T)
    for y in (-14, 14): S.boite(r+38, r+48, y-5, y+5, z-44, z+44, 'acier', T=T)
    h = 80+rg.uniform(0, 260); S.boite(R(z-30-h/2)+2, R(z-30-h/2)+6, -9, 9, z-30-h, z-26, 'tole_rouillee', '-x', T=T)
L.fin(); S.fin()
# la cheminée rapiécée : quatre ceintures de secours serrées entre les autres, autour de la fissure
L = Lot('Ceintures_secours')
for z in (11260, 11830, 12970, 13540):
    r = R(z); L.rev([(r-4, z-20), (r+19, z-18), (r+19, z+18), (r-4, z+20)], (0, 0, 0), UZ, 'tole_rouillee', N, False)
L.fin()

# rapiéçages : joints refaits en bandes claires, briques remplacées
def plaque_cone(L, a0, a1, z0, z1, mat, e=4., na=4):
    A = np.linspace(a0, a1, na); Z = np.linspace(z0, z1, 3); V = [tuple(pol(a, R(z)*math.cos(math.pi/N)+R(z)*(1-math.cos(math.pi/N))+e, z)) for z in Z for a in A]
    L.add(mat, V, [(j*na+i, j*na+i+1, (j+1)*na+i+1, (j+1)*na+i) for j in range(2) for i in range(na-1)])
L = Lot('Rapiecages')
for k in range(46):
    z = rg.uniform(1400, 22000); a = rg.uniform(0, 360); da = rg.uniform(6, 26); plaque_cone(L, a, a+da, z, z+rg.uniform(60, 280), ['refractaire', ('pierre', .3), ('brique', .9), ('brique', .05)][k % 4], 3+(k % 3))
for z in (7100, 7250, 17800): plaque_cone(L, -150, -40, z, z+55, ('pierre', .25), 4.5, 12)
# traînées noires sous le vent (côté +Y)
for k in range(9):
    a = 60+rg.uniform(0, 75); z1 = Ztop-rg.uniform(0, 500); h = rg.uniform(900, 3600); plaque_cone(L, a, a+rg.uniform(3, 8), z1-h, z1, ('brique', 1.0), 6.5, 3)
L.fin()
# fissure de la foudre : trait noir brisé, agrafes de fer
L = Lot('Fissure'); pts = []; a = -115.
for z in np.arange(11100, 13800, 180): a += rg.uniform(-2.2, 2.2); pts.append(pol(a, R(z)+3, z))
L.tube(pts, 7, 'trou', 4)
for p in pts[1:-1]:
    d = V3((p.x, p.y, 0)).normalized(); t = d.cross(UZ); L.barreau(p-t*38+d*2, p+t*38+d*2, 9, 8, 'fer_noir', haut=d)
    for s in (-1, 1): L.boite(-7, 7, -7, 7, -6, 6, 'acier', T=Matrix.Translation(p+t*s*34+d*7))
L.fin()

# ============ 3. contreforts inégaux ============
def contrefort(a, zt, ep, rbas=1172., mat='brique'):
    er = V3((*ANG(a), 0)); t = er.cross(UZ); zb = ZS-4
    ext = [(R(zt)+14+(rbas-R(zt)-14)*(1-u)**1.9, zb+(zt-zb)*u) for u in np.linspace(0, 1, 7)]
    ctr = [(R(zb)-60, zb)]+[(rbas, zb)]+ext[1:]+[(R(zt)-60, zt), (R((zb+zt)/2)-60, (zb+zt)/2)]
    T = base3(t*(-ep/2), er, t); L = Lot('Contrefort_%d' % a); L.prisme(ctr, ep, (mat, .35) if mat == 'brique' else mat, T=T, dos=True)
    # rampant de pierre, à ressauts
    for (r0, z0), (r1, z1) in zip(ext, ext[1:]): L.barreau(er*r0+UZ*z0, er*r1+UZ*z1, ep+34, 26, 'pierre', haut=er)
    for u in (1, 3): r_, z_ = ext[u]; L.barreau(er*(r_-40)+UZ*z_, er*(r_+40)+UZ*z_, ep+46, 40, 'pierre', haut=UZ)
    # pierres de chaînage
    for z in np.arange(zb+160, zt-600, 340):
        ro = np.interp(z, [q[1] for q in ext], [q[0] for q in ext]); L.barreau(er*(ro-150)+UZ*z, er*(ro-8)+UZ*z, ep+8, 34, 'pierre')
    L.fin()
    q = er*(R(zt)+36)+UZ*zt; L = Lot('Tete_contrefort'); L.rev([(46, -40), (52, 0), (30, 40), (8, 120), (3, 190)], q, UZ, 'fonte', 8); L.fin()
for a, zt, ep in ((0, 6300, 170), (90, 5600, 170), (180, 6000, 190), (270, 4700, 150), (135, 3300, 130), (315, 2600, 130)):
    contrefort(a, zt, ep, mat='refractaire' if a == 90 else 'brique')
# arcs-doubleaux entre contreforts, frettes de fer haubanées
L = Lot('Frettes_bas')
for z in (2350, 2900):
    L.rev([(R(z)+2, z-24), (R(z)+38, z-20), (R(z)+38, z+20), (R(z)+2, z+24)], (0, 0, 0), UZ, 'fer_noir', N, False)
L.fin()

# ============ 4. échelle, paliers, paratonnerre ============
AL = -62.
def radial(a): return V3((*ANG(a), 0))
L = Lot('Echelle'); er = radial(AL); t = er.cross(UZ)
zz = np.linspace(ZS, Ztop+200, 16)
for s in (-1, 1): L.tube([er*(R(z)+34)+t*s*28+UZ*z for z in zz], 6, 'fer_noir', 5)
for z in np.arange(ZS+80, Ztop+150, 150):
    c = er*(R(z)+34)+UZ*z; L.barreau(c-t*28, c+t*28, 5, 5, 'acier' if z < 6200 else 'tole_rouillee', bouts=False)
for z in np.arange(ZS+330, Ztop, 450):
    r = R(z)+34; pts = [er*(r+52*math.sin(u))-t*44*math.cos(u)+UZ*z for u in np.linspace(0, math.pi, 7)]
    L.tube([er*r-t*28+UZ*z]+pts+[er*r+t*28+UZ*z], 4.5, 'fer_noir', 3)
for z in np.arange(ZS+200, Ztop, 600):
    for s in (-1, 1): L.barreau(er*(R(z)-6)+t*s*28+UZ*z, er*(R(z)+36)+t*s*28+UZ*z, 8, 8, 'fer_noir')
for u in (.5, 2.6): L.tube([er*(R(z)+34+52*math.sin(u))-t*44*math.cos(u)+UZ*z for z in zz[:-1]], 3.5, 'fer_noir', 3)
L.fin()

def palier(z, a0, a1, sail=190., k=0):
    L = Lot('Palier_%d' % k); n = max(3, int((a1-a0)/12)); A = np.linspace(a0, a1, n+1); r = R(z); ri, ro = r-12, r+sail
    V = []
    for a in A: V += [tuple(pol(a, ri, z)), tuple(pol(a, ro, z)), tuple(pol(a, ro, z-18)), tuple(pol(a, ri, z-18))]
    F = [(i*4+j, (i+1)*4+j, (i+1)*4+(j+1) % 4, i*4+(j+1) % 4) for i in range(n) for j in range(4)]+[(0, 1, 2, 3), (n*4+3, n*4+2, n*4+1, n*4)]
    L.add('plaque_sol', V, F)
    for a in A[::2].tolist()+([A[-1]] if n % 2 else []):
        L.barreau(pol(a, ro-10, z-14), pol(a, r-10, z-200), 11, 11, 'fer_noir')
    for i, a in enumerate(A):
        L.boite(-4, 4, -4, 4, z-2, z+115, 'fer_noir', T=Matrix.Translation(pol(a, ro-8, 0)))
    for h in (60, 112): L.tube([pol(a, ro-8, z+h) for a in A], 5 if h > 100 else 3, 'laiton_mat' if h > 100 else 'fer_noir', 4)
    for a in (a0, a1): L.barreau(pol(a, r+20, z+112), pol(a, ro-8, z+112), 8, 8, 'laiton_mat')
    L.tube([pol(a, ro-4, z+6) for a in A], 9, 'tole', 4)
    L.fin()
    ancre('chemin', tuple(pol((a0+a1)/2, r+100, z+2)), id='p%d' % k, liens='p%d' % (k-1) if k > 1 else '')
PAL = [(1, -130, 40), (2, -100, -20), (3, -190, -40), (4, -90, -40), (5, -215, -42), (6, -80, 10), (7, -150, -30)]
for k, a0, a1 in PAL: palier(G+3000*k, a0, a1, 270 if k % 2 else 340, k)

# barre de cuivre du paratonnerre
L = Lot('Barre_foudre'); zz = np.linspace(ZS, Ztop+250, 14); L.tube([pol(-80, R(z)+9, z) for z in zz], 4, 'cuivre', 4)
for z in zz[1:-1]: L.boite(-6, 14, -10, 10, -6, 6, 'bronze', T=Matrix.Translation(pol(-80, R(z), z))@Matrix.Rotation(math.radians(-80), 4, 'Z'))
L.fin()
# câble 110 V sur porcelaine, des feux de position jusqu'à la tour de service
L = Lot('Cable_feux'); zz = np.linspace(4200, Ztop+100, 12); L.tube([pol(-148, R(z)+20, z) for z in zz], 3.2, 'bitume', 4)
L.tube([pol(-148, R(4200)+20, 4200), pol(-140, R(4600)+70, 4300), V3((-960, -960, 4180))], 3.2, 'bitume', 4)
for z in np.arange(4600, Ztop, 1900):
    L.rev([(7, -10), (11, -4), (7, 2), (11, 8), (5, 12)], pol(-148, R(z)+18, z), UZ, 'porcelaine', 6); L.barreau(pol(-148, R(z)-4, z), pol(-148, R(z)+18, z), 6, 6, 'fer_noir')
L.fin()

# ============ 5. guérite du guetteur (palier 5, à 152 m, en encorbellement) ============
zg = G+15000; ag = -185.; er = radial(ag); t = er.cross(UZ); T = Matrix((er, t, UZ)).transposed().to_4x4()
rr = R(zg); K = 1.85; T = T@Matrix.Translation((rr-10, 0, zg))@Matrix.Scale(K, 4)@Matrix.Translation((10-rr, 0, -zg)); L = Lot('Guerite')
L.boite(rr-20, rr+250, -190, 190, zg-6, zg+22, 'plaque_sol', T=T)
L.boite(rr-10, rr+230, -170, 170, zg+20, zg+300, 'tole', T=T)
for y in (-170, -60, 60, 170): L.boite(rr+222, rr+240, y-9, y+9, zg+20, zg+300, 'fer_noir', T=T)
for z in (zg+110, zg+296): L.boite(rr-12, rr+236, -176, 176, z-7, z+7, 'fer_noir', T=T)
for y in (-115, 0, 115): L.boite(rr+228, rr+235, y-42, y+42, zg+150, zg+255, ('lueur', 1.0) if y >= 0 else ('lueur', .55), T=T)
for y in (-176, 172): L.boite(rr+80, rr+170, y-2 if y < 0 else y-4, y+4, zg+150, zg+250, ('lueur', .7), T=T)
for y in (-160, 0, 160):
    L.barreau(T@V3((rr+215, y, zg)), T@V3((rr-12, y, zg-330)), 24, 24, 'fer_noir'); L.barreau(T@V3((rr-15, y, zg-6)), T@V3((rr-15, y, zg-360)), 20, 14, 'fer_noir', haut=er)
# toit à deux pentes débordant, faîtière
V = [(rr-10, -215, zg+295), (rr+275, -215, zg+295), (rr+275, 215, zg+295), (rr-10, 215, zg+295), (rr-10, 0, zg+450), (rr+240, 0, zg+450)]
L.add('zinc', V, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (3, 2, 1, 0)], T=T)
L.cyl(T@V3((rr+120, -90, zg+330)), T@V3((rr+120, -90, zg+520)), 14, 'fer_noir', 8); L.rev([(22, 0), (3, 22)], T@V3((rr+120, -90, zg+525)), UZ, 'fer_noir', 8)
L.cyl(T@V3((rr+200, 0, zg+420)), T@V3((rr+200, 0, zg+600)), 4, 'fer_noir', 5)
L.fin()
vapeur(tuple(T@V3((rr+120, -90, zg+540))), (0, 0, 1), debit=.25, taille=.25, vitesse=.8, genre='vapeur')
# girouette tournante
o = boite('Girouette', (0, 0, 0), (150, 4, 26), 'laiton', 1); o.matrix_world = Matrix.Translation(T@V3((rr+200, 0, zg+590))); oscillant(o, 1.2, .08)
lampe(tuple(T@V3((rr+260, 0, zg+200))), 90, portee=14, groupe='signal')

# ============ 5 bis. échafaudage volant de la Rapiécée : la fissure de la foudre se rejointoie depuis quatre planchers pendus ============
L = Lot('Echafaudage'); A = np.linspace(-138, -94, 4); zz = [11300, 12000, 12700, 13400]
def q(a, d, z): return pol(a, R(z)+d, z)
for z in zz:
    V = []
    for a in A: V += [tuple(q(a, 40, z)), tuple(q(a, 300, z)), tuple(q(a, 300, z-16)), tuple(q(a, 40, z-16))]
    L.add('tole_rouillee' if z == 12000 else 'plaque_sol', V, [(i*4+j, (i+1)*4+j, (i+1)*4+(j+1) % 4, i*4+(j+1) % 4) for i in range(3) for j in range(4)]+[(0, 1, 2, 3), (15, 14, 13, 12)])
    for a in (A[0], A[-1]):
        L.barreau(q(a, -8, z-10), q(a, 300, z-10), 14, 14, 'fer_noir'); L.barreau(q(a, 290, z-14), q(a, -6, z-260), 12, 12, 'fer_noir')
    L.tube([q(a, 292, z+110) for a in A], 6, 'fer_noir', 4)
for a in A:
    L.tube([q(a, 292, zz[0]-20), q(a, 292, zz[-1]+180)], 7, 'fer_noir', 5)
for z0, z1 in zip(zz, zz[1:]): L.barreau(q(A[0], 292, z0), q(A[-1], 292, z1), 8, 8, 'fer_noir'); L.barreau(q(A[-1], 292, z0), q(A[0], 292, z1), 8, 8, 'fer_noir')
for a in (A[0], A[-1]):                    # câbles de suspente ancrés à une ceinture de secours
    L.tube([q(a, 292, zz[-1]+180), q(a, 6, 13540)], 3, 'acier', 4); L.tube([q(a, 292, zz[-1]+180), q(a, 14, 14300)], 3, 'acier', 4)
L.boite(-60, 60, -45, 45, 0, 70, 'tole', T=Matrix.Translation(q(-108, 180, 12000))); L.boite(-30, 30, -30, 30, 0, 100, 'fonte', T=Matrix.Translation(q(-126, 200, 12700)))
L.fin()
lampe(tuple(q(-116, 250, 12180)), 70, portee=12, groupe='atelier')

# ============ 6. couronne ============
r1 = R(Ztop)
L = Lot('Couronne')
L.rev([(r1-6, Ztop-40), (r1+16, Ztop+40), (r1+16, Ztop+110), (r1+46, Ztop+150), (r1+46, Ztop+240), (r1+82, Ztop+290), (r1+82, Ztop+420), (r1+106, Ztop+460), (r1+106, Ztop+560)], (0, 0, 0), UZ, ('brique', .9), N, False)
L.rev([(r1+106, Ztop+560), (r1+122, Ztop+575), (r1+122, Ztop+620), (r1+70, Ztop+640), (268, Ztop+640)], (0, 0, 0), UZ, ('pierre', .75), N, False)
L.rev([(274, Ztop+646), (258, Ztop+560), (258, Ztop+60)], (0, 0, 0), UZ, 'trou', N, False)
L.rev([(258, Ztop+90), (.1, Ztop+90)], (0, 0, 0), UZ, 'trou', N, False)
for z in (Ztop+112, Ztop+430): L.rev([(r1+50 if z < Ztop+300 else r1+84, z-18), (r1+92 if z < Ztop+300 else r1+126, z), (r1+50 if z < Ztop+300 else r1+84, z+18)], (0, 0, 0), UZ, 'fer_noir', N, False)
# corbeaux sous la couronne
for i in range(24):
    a = i*15+3; er = radial(a); L.barreau(er*(r1+4)+UZ*(Ztop+140), er*(r1+60)+UZ*(Ztop+290), 34, 40, 'pierre')
# dents de réfractaire et cage de fer : la couronne crache entre elles
for i in range(16):
    a = i*22.5; h = 330 if i % 4 == 0 else 190 + (i % 3)*30; er = radial(a)
    if i == 9: h = 80                        # une dent cassée
    L.boite(r1+34, r1+100, -34, 34, Ztop+615, Ztop+620+h, ('refractaire', .7), '-z', T=Matrix.Rotation(math.radians(a), 4, 'Z'))
    L.barreau(er*(r1+95)+UZ*(Ztop+620+h-20), er*(r1+60)+UZ*(Ztop+880), 14, 14, 'fer_noir')
L.tube([pol(a, r1+62, Ztop+870) for a in np.linspace(0, 360, 33)[:-1]], 13, 'fer_noir', 5, True)
L.tube([pol(a, r1+108, Ztop+760) for a in np.linspace(0, 360, 33)[:-1]], 9, 'tole_rouillee', 4, True)
L.fin()
# paratonnerres : cinq tiges inégales, pointes dorées
L = Lot('Paratonnerres')
for a, h in ((-80, 1200), (20, 820), (110, 940), (200, 700), (300, 600)):
    er = radial(a); p = er*(r1+80); z0 = Ztop+600; top = Ztop+h
    L.cyl(p+UZ*z0, p+UZ*(top-40), 9, 'cuivre', 6); L.rev([(14, 0), (8, 18), (.5, 40)], p+UZ*(top-42), UZ, 'laiton', 6)
    L.barreau(p+UZ*(z0+120), er*(r1+40)+UZ*(z0+40), 10, 10, 'cuivre')
L.fin()

# feux de position : couronne et 92 m
def feu(a, z, rad):
    er = radial(a); q = er*rad+UZ*z; L = Lot('Feu'); L.barreau(er*(rad-110)+UZ*(z-24), q+UZ*(-24), 14, 14, 'fer_noir')
    L.rev([(30, -26), (32, -14), (16, -10)], q, UZ, 'fonte', 8); L.rev([(22, -12), (24, 6), (14, 26), (2, 32)], q, UZ, ('signal_rouge', 4.0), 8)
    for u in range(4): d = radial(u*90+a); L.tube([q+d*28+UZ*-12, q+d*30+UZ*14, q+UZ*44], 2.2, 'fer_noir', 3)
    L.fin(); lampe(tuple(q+UZ*50), 60, (1., .08, .04), 20, groupe='signal')
for a in (-100, 0, 80, 180): feu(a, Ztop+470, r1+168)
for a in (-105, 75): feu(a, G+9000+128, R(G+9000)+270)
# la palette des deux feux du milieu tient sur une couronne de fer
L = Lot('Cercle_feux'); z = G+9000+100
for a in (-105, 75):
    L.barreau(pol(a, R(z)-6, z-40), pol(a, R(z)+240, z), 26, 18, 'fer_noir'); L.barreau(pol(a, R(z)-6, z-260), pol(a, R(z)+190, z-10), 14, 14, 'fer_noir')
L.fin()

# ============ 7. potence de rejointoiement et nacelle suspendue ============
ap = 148.; er = radial(ap); t = er.cross(UZ); zn = 20300.; rn = R(zn)+240
L = Lot('Potence'); za = Ztop+600
L.barreau(er*(r1+60)+UZ*za, er*(rn+30)+UZ*(za+60), 46, 40, 'fer_noir'); L.barreau(er*(r1+100)+UZ*(za-380), er*(rn)+UZ*(za+40), 30, 30, 'fer_noir')
L.barreau(er*(r1-4)+UZ*(za-420), er*(r1+110)+UZ*(za-370), 40, 30, 'fonte'); L.cyl(er*rn-t*24+UZ*(za+5), er*rn+t*24+UZ*(za+5), 10, 'acier', 8)
L.fin()
o = tour('Poulie_potence', [(8, -10), (62, -10), (62, -6), (50, -4), (50, 4), (62, 6), (62, 10), (8, 10)], repere(er*rn+UZ*(za+5), t), 'fonte', 14); rotor(o, .12)
L = Lot('Nacelle'); q = er*rn+UZ*zn; T = Matrix.Translation(q)@Matrix((er, t, UZ)).transposed().to_4x4()
L.boite(-75, 75, -160, 160, -10, 6, 'plaque_sol', T=T)
for x in (-70, 70):
    for y in (-155, 0, 155): L.boite(x-4, x+4, y-4, y+4, 0, 112, 'fer_noir', T=T)
    L.tube([T@V3((x, y, 112)) for y in (-155, 155)], 5, 'laiton_mat', 4); L.tube([T@V3((x, y, 58)) for y in (-155, 155)], 3, 'fer_noir', 4)
for y in (-155, 155): L.tube([T@V3((x, y, 112)) for x in (-70, 70)], 5, 'fer_noir', 4)
L.rev([(30, 0), (40, 60), (40, 64), (34, 62)], T@V3((10, 80, 4)), UZ, 'tole', 10); L.rev([(38.6, 46), (.1, 58)], T@V3((10, 80, 4)), UZ, ('pierre', .1), 10, False)
L.boite(-50, -20, -120, -60, 4, 46, 'tole_rouillee', T=T)
for y in (-140, 140):
    L.tube([T@V3((0, y, 0)), T@V3((0, y, 180)), er*rn+UZ*(zn+620)], 3, 'acier', 4); L.tube([T@V3((0, y, 110)), T@V3((0, y, 180))], 4, 'fer_noir', 4)
L.tube([er*rn+UZ*(zn+615), er*rn+UZ*(za+5)], 4.5, 'acier', 4)
for s in (-1, 1): L.tube([T@V3((-70, s*155, 60)), V3((0, 0, zn+60))+er*(R(zn)-4)+t*s*155], 2.5, 'acier', 4)
L.fin()

# ============ 6 bis. ce qui casse l'aiguille : collerettes de pierre, galerie de tête, cage pare-étincelles ============
L = Lot('Collerettes')
for z in (G+4500, G+10500, G+16600):
    r = R(z); L.rev([(r-6, z-190), (r+24, z-120), (r+24, z-70), (r+75, z), (r+75, z+80), (r+55, z+95), (r-6, z+150)], (0, 0, 0), UZ, ('pierre', .15), N, False)
    for i in range(N//2):
        er = radial(i*360/(N//2)+6); L.barreau(er*(r+10)+UZ*(z-150), er*(r+62)+UZ*(z-6), 42, 34, 'refractaire')
L.fin()
zc = Ztop-800; rc = R(zc)
L = Lot('Galerie_tete')
L.rev([(rc-8, zc-30), (rc+330, zc-30), (rc+345, zc), (rc+330, zc+30), (rc-8, zc+30)], (0, 0, 0), UZ, 'plaque_sol', N, False)
for i in range(12):
    er = radial(i*30+15)
    L.barreau(er*(rc-4)+UZ*(zc-620), er*(rc+310)+UZ*(zc-36), 34, 30, 'fer_noir'); L.barreau(er*(rc-4)+UZ*(zc-55), er*(rc+320)+UZ*(zc-55), 30, 40, 'fer_noir')
    L.barreau(er*(rc+322)+UZ*(zc+20), er*(rc+322)+UZ*(zc+180), 16, 16, 'fer_noir')
for h, ep, m in ((100, 9, 'fer_noir'), (180, 15, 'laiton_mat')):
    L.tube([pol(a, rc+322, zc+h) for a in np.linspace(0, 360, 25)[:-1]], ep, m, 4, True)
L.fin()
L = Lot('Pare_etincelles')
for i in range(8):
    er = radial(i*45+10); L.tube([er*(r1+100)+UZ*(Ztop+620), er*(r1+165)+UZ*(Ztop+830), er*(r1+110)+UZ*(Ztop+1010), er*40+UZ*(Ztop+1120)], 16, 'fer_noir', 4)
for z, ra in ((Ztop+830, r1+165), (Ztop+1010, r1+110)):
    L.tube([pol(a, ra, z) for a in np.linspace(0, 360, 25)[:-1]], 12, 'tole_rouillee', 4, True)
L.rev([(70, -20), (95, 10), (20, 90), (.5, 170)], (0, 0, Ztop+1110), UZ, 'cuivre', 10)
L.fin()

# gros fanaux rouges de la galerie et du chevalement : seuls repères de nuit à 300 m (leur verre brille sans lampe)
L = Lot('Fanaux')
for a in (15, 135, 255):
    q_ = radial(a)*(rc+345)+UZ*(zc+75); L.rev([(48, -55), (55, -40), (30, -30)], q_, UZ, 'fonte', 8); L.rev([(40, -30), (58, 15), (38, 55), (4, 70)], q_, UZ, ('signal_rouge', 5.0), 8); L.rev([(46, 55), (6, 95)], q_, UZ, 'cuivre', 8)
L.fin()

# ============ 7 bis. monte-charge à briques : pylône de fer riveté jusqu'au chantier de la Rapiécée, treuil à vapeur au pied ============
am = -45.; em = radial(am); tm = em.cross(UZ); RM = 1400.; CM = em*RM; zm = G+13900; dm = 150.
def pm(u, v, z): return CM+em*u+tm*v+UZ*z
COIN = [(-dm, -dm), (dm, -dm), (dm, dm), (-dm, dm)]
L = Lot('Pylone')
for u, v in COIN:
    L.barreau(pm(u, v, 0), pm(u, v, zm), 34, 34, 'fer_noir'); L.boite(-40, 40, -40, 40, 0, G+30, 'pierre', T=Matrix.Translation(pm(u, v, 0)))
zs_ = np.arange(G+560, zm+1, 670)
for i, (za, zb) in enumerate(zip(zs_, zs_[1:])):
    for k in range(4):
        (u0, v0), (u1, v1) = COIN[k], COIN[(k+1) % 4]
        L.barreau(pm(u0, v0, za), pm(u1, v1, za), 18, 22, 'fer_noir', bouts=False)
        d0, d1 = ((pm(u0, v0, za), pm(u1, v1, zb)) if (i+k) % 2 else (pm(u1, v1, za), pm(u0, v0, zb))); L.barreau(d0, d1, 13, 13, 'tole_rouillee', bouts=False)
for u, v in COIN: L.barreau(pm(u, v, G+560), pm(u, -v if abs(u) else v, G+560), 18, 22, 'fer_noir', bouts=False)
L.fin()
# moises qui tiennent le pylône au fût à chaque palier, et la passerelle qui décharge au palier 4
L = Lot('Moises_pylone')
for z in (G+3000, G+6000, G+9000, G+12000, G+13500):
    for s in (-1, 1):
        L.barreau(pm(-dm, s*dm, z), em*(R(z)-6)+tm*s*90+UZ*z, 26, 30, 'fer_noir')
        L.barreau(pm(-dm, s*dm, z-650), em*(R(z)-6)+tm*s*90+UZ*(z-20), 18, 18, 'fer_noir')
L.fin()
z = G+12000; L = Lot('Passerelle_monte_charge'); L.barreau(em*(R(z)+150)+UZ*z, pm(-dm, 0, z), 130, 14, 'plaque_sol', haut=UZ)
for s in (-1, 1): L.tube([em*(R(z)+170)+tm*s*62+UZ*(z+112), pm(-dm, s*62, z+112)], 8, 'laiton_mat', 4)
L.fin()
# chevalement : deux molettes de 4,4 m et leur toit de zinc
L = Lot('Chevalement')
for s in (-1, 1):
    L.barreau(pm(-dm, s*dm, zm), pm(0, s*70, zm+420), 30, 30, 'fer_noir'); L.barreau(pm(dm, s*dm, zm), pm(0, s*70, zm+420), 30, 30, 'fer_noir')
L.barreau(pm(0, -110, zm+420), pm(0, 110, zm+420), 26, 26, 'acier')
V = [tuple(pm(u, v, z)) for u, v, z in ((-260, -200, zm+660), (260, -200, zm+660), (260, 200, zm+660), (-260, 200, zm+660), (0, -200, zm+860), (0, 200, zm+860))]
L.add('zinc', V, [(0, 1, 4), (2, 3, 5), (1, 2, 5, 4), (3, 0, 4, 5), (3, 2, 1, 0)])
L.rev([(34, 0), (48, 30), (30, 75), (3, 95)], pm(0, 0, zm+855), UZ, ('signal_rouge', 5.0), 8)
for u, v in COIN: L.barreau(pm(u, v, zm), pm(u*1.6, v*1.25, zm+670), 16, 16, 'fer_noir')
L.fin()
for s in (-1, 1):
    Mx = repere(pm(0, s*70, zm+420), tm)
    o = tour('Molette', [(190, -12), (220, -12), (220, -5), (205, -3), (205, 3), (220, 5), (220, 12), (190, 12), (190, -12)], Mx, 'fonte', 20)
    W = Lot('Rayons_molette', Mx)
    for i in range(3):
        a = i*math.pi/3; W.barreau((-196*math.cos(a), -196*math.sin(a), 0), (196*math.cos(a), 196*math.sin(a), 0), 22, 14, 'fonte')
    pv = rotor(o, .06*s); attacher(W.fin(), pv)
    L = Lot('Cable_monte'); L.tube([pm(-218, s*70, zm+420), pm(-10, s*70, zm-300), pm(-10, s*70, G+470)], 5, 'acier', 4)
    L.tube([pm(-10, s*118, G+560), pm(-10, s*118, zm)], 6, 'acier_poli', 4)
    for z in (G+560, zm): L.barreau(pm(-dm, s*118, z), pm(dm, s*118, z), 14, 14, 'fer_noir')
    L.fin()
# la cage à briques monte et redescend
o = Lot('Cage', Matrix.Translation(pm(-10, 0, G+6700))@Matrix((em, tm, UZ)).transposed().to_4x4())
o.boite(-110, 110, -110, 110, -14, 8, 'plaque_sol'); o.boite(-110, 110, -110, 110, 250, 268, 'tole_rouillee')
for x in (-104, 104):
    for y in (-104, 104): o.boite(x-9, x+9, y-9, y+9, 0, 250, 'fer_noir')
for x, y, h in ((-40, -30, 120), (45, 40, 90), (40, -50, 60)): o.boite(x-38, x+38, y-34, y+34, 8, 8+h, ('brique', .2))
pv = pivot('cage', pm(-10, 0, G+6700)); attacher(o.fin(), pv); pv['libre'] = [2, .006, 1500., 0.]

# treuil au pied, tourné vers la rue : roue-tambour de 4,6 m, couronne de 40 dents et pignon, cylindre à vapeur
A = base3(em*RM+UZ*(G+275), tm, em)       # Z local de A : radial, vers l'extérieur
o = tour('Tambour_treuil', [(190, -22), (232, -22), (232, -12), (214, -9), (214, 9), (232, 12), (232, 22), (190, 22), (190, -22)], A, 'fonte', 28)
W = Lot('Rayons_treuil', A)
for i in range(4):
    a = i*math.pi/4; W.barreau((-196*math.cos(a), -196*math.sin(a), 0), (196*math.cos(a), 196*math.sin(a), 0), 26, 16, 'peinture_rouge')
W.tube([(130*math.cos(u), 130*math.sin(u), 4) for u in np.linspace(0, 2*math.pi, 21)[:-1]], 11, 'laiton_mat', 5, True)
pv = rotor(o, -.05); attacher(W.fin(), pv)
Ag = A@Matrix.Translation((0, 0, 40))
roue('Treuil_roue40', 2.0, 40, 12, Ag, 'laiton_mat', tours=-.05, bras=5, trou=10)
B, ph = engrener(Ag, 2.0, 40, 14, math.radians(-20))
roue('Treuil_pignon14', 2.0, 14, 13, B@Matrix.Rotation(ph, 4, 'Z'), 'acier', tours=.05*40/14, trou=4)
L = Lot('Bati_monte')
Q = lambda x, y, z: A@V3((x, y, z))
L.cyl(Q(0, 0, -130), Q(0, 0, 52), 17, 'acier_poli', 10)
for x in (-150, 150): L.barreau(Q(x, -265, -46), Q(0, 0, -46), 34, 26, 'fonte')
L.barreau(Q(-190, -262, -46), Q(190, -262, -46), 36, 40, 'fonte'); L.barreau(Q(-260, -262, 40), Q(260, -262, 40), 40, 22, 'fonte')
pg = B.translation; L.cyl(pg-em*170, pg+em*12, 7, 'acier', 8)
L.boite(-400, 290, -300, -262, -140, 110, 'pierre', T=A)
L.fin()
# cylindre couché sur son lit, tige qui bat ; vapeur prise au massif, échappement au sommet d'une colonne
L = Lot('Cylindre_treuil')
c0, c1 = Q(-385, -150, -10), Q(-255, -150, -10); L.cyl(c0, c1, 62, 'cuivre', 14)
for p, q in ((c0, c0.lerp(c1, .1)), (c1.lerp(c0, .1), c1)): L.cyl(p, q, 72, 'laiton_mat', 14)
L.boite(-385, -255, -262, -205, -80, 50, 'fonte', T=A)
L.tube([Q(-350, -90, -10), Q(-350, 60, -10), Q(-350, 60, -150), em*1180+tm*(-120)+UZ*(G+330)], 17, 'refractaire', 8)
L.rev([(30, -8), (30, 8)], Q(-350, 10, -10), tm.cross(em), 'peinture_rouge', 10)
L.tube([Q(-300, -90, -10), Q(-300, 80, -10), pm(dm+22, -dm-22, G+900), pm(dm+22, -dm-22, G+2600)], 19, 'zinc', 8)
L.rev([(20, 0), (34, 30), (34, 60)], pm(dm+22, -dm-22, G+2600), UZ, 'fer_noir', 10)
L.fin()
o = tour('Tige_treuil', [(.1, -110), (10, -110), (10, 90), (24, 96), (24, 122), (.1, 124)], repere(Q(-200, -150, -10), tm), 'acier_poli', 10); piston(o, 60, .05*40/14)
vapeur(tuple(pm(dm+22, -dm-22, G+2670)), (0, 0, 1), debit=.6, taille=.8, vitesse=1.6, genre='vapeur')
vapeur(tuple(Q(-255, -80, -10)), tuple(em), debit=.2, taille=.2, vitesse=.8, genre='vapeur')
lampe(tuple(Q(120, 140, 120)), 90, portee=12, groupe='atelier')

# ============ 7 ter. à hauteur d'œil : stock du chantier (briques réfractaires, demi-ceintures, tonneaux de mortier) et manomètre de tirage ============
L = Lot('Stock_chantier')
for (x, y, n) in ((-260, -1250, 5), (-60, -1262, 3), (140, -1248, 4), (-1255, 260, 4), (-1262, 40, 2)):
    for k in range(n):
        d = 6*(k % 2); L.boite(x-80+d, x+80-d, y-42, y+42, G+4+k*34, G+30+k*34, 'refractaire' if k % 3 else ('brique', .3)); L.boite(x-86, x+86, y-46, y+46, G+30+k*34, G+38+k*34, 'fer_noir')
for k, (x, y) in enumerate(((380, -1250), (480, -1262), (430, -1238), (-1250, -240), (-1262, -360))):
    z0 = G+90 if k == 2 else G
    L.rev([(34, 0), (42, 30), (42, 62), (34, 92), (.1, 92)], (x, y, z0), UZ, 'tole_rouillee' if k % 2 else 'tole', 12)
    for h in (16, 76): L.rev([(40, h-4), (43, h), (40, h+4)], (x, y, z0), UZ, 'fer_noir', 12, False)
for k, x in enumerate((650, 700, 750)):
    L.tube([(x+150*math.cos(u), -1215-k*6+0*u, G+10+150*math.sin(u)) for u in np.linspace(.05, math.pi-.05, 11)], 9, 'tole_rouillee' if k == 1 else 'fer_noir', 5)
L.fin()
depot(-380, 260, -1300, -1200, G+2, 22, 'cendre', 11)
for p in ((-160, -1262, G), (-1262, 150, G)): boite_col((p[0], p[1], G+90), (260, 100, 180) if p[1] < -1000 else (100, 320, 180))
L = Lot('Platine_tirage', face(270)); L.boite(165, 335, -20, 2, G+248, G+415, 'fonte'); L.fin()
cadran(face(270)@Matrix.Translation((250, -19, G+330))@Matrix.Rotation(math.pi/2, 4, 'X'), 42, 200, 160, 142, 20, animer=(.04, .4))
L = Lot('Prise_tirage', face(270)); L.tube([(250, -10, G+255), (250, -12, G+150), (380, -12, G+120), (380, 2, G+120)], 10, 'cuivre', 8); L.boite(160, 340, -8, 2, G+415, G+440, 'fonte'); L.fin()
applique(face(270), 120, G+360, 'gaz', puissance=90, portee=10)
boite_col(tuple(em*RM+UZ*(G+700)), (330, 330, 1400)); boite_col(tuple(em*RM+UZ*(G+200)), (260, 260, 400))

# trottoir pavé tout autour du massif : rien ne pose sur le vide
L = Lot('Trottoir'); L.trajet(octo(1330, 0), [(-175, G-40), (0, G-40), (0, G), (-175, G)], 'pierre', True); L.fin()

# ============ 8. tour de service et registre (angle avant gauche) ============
CX = CY = -1000.; H = 250.; ZT = G+4200
carre = lambda h, z: [(CX-h, CY-h, z), (CX+h, CY-h, z), (CX+h, CY+h, z), (CX-h, CY+h, z)]
L = Lot('Tour_registre')
L.trajet(carre(H, 0), [(-40, 0), (10, 0), (10, G+60), (0, G+70), (-40, G+70)], 'pierre', True)
for za, zb in zip(*[np.linspace(G+60, ZT, 4)[i:] for i in (0, 1)]): L.trajet(carre(H, 0), [(-40, za), (0, za), (0, zb), (-40, zb)], ('brique', .4), True)
for z in (G+620, G+1900, G+3100):
    L.trajet(carre(H, 0), [(-20, z-14), (16, z-8), (16, z+14), (-20, z+18)], 'pierre', True)
L.trajet(carre(H, 0), [(-20, ZT-90), (14, ZT-60), (14, ZT-20), (44, ZT), (44, ZT+40), (-30, ZT+44)], ('pierre', .5), True)
for x in (CX-H, CX+H):
    for y in (CY-H, CY+H): L.boite(x-24, x+24, y-24, y+24, G+60, ZT-40, ('brique', .25))
L.fin()
# fenêtres en fente qui grandissent vers le haut, faces -X, -Y et +Y ; quelques-unes allumées
def fente(a, x, z, w, h, lit=False):
    Mx = pan((CX+H*math.cos(math.radians(a)), CY+H*math.sin(math.radians(a)), 0), (math.cos(math.radians(a)), math.sin(math.radians(a)), 0)); L = Lot('Fente', Mx)
    pts = [(x-w/2, z)]+[(x+w/2*math.cos(u), z+h-w/2+w/2*math.sin(u)) for u in np.linspace(math.pi, 0, 7)]+[(x+w/2, z)]
    L.suit(pts, [(-3, -2), (10, 0), (10, 14), (-3, 18)], 'pierre'); L.bosse(x-w/2+2, x+w/2-2, z+2, z+h-w/2, 1.4, ('lueur', .8) if lit else 'vitre_sale', .4)
    L.boite(x-2, x+2, -4, 0, z, z+h-w/2, 'fer_noir'); L.boite(x-w/2, x+w/2, -4, 0, z+h*.45, z+h*.45+4, 'fer_noir'); L.boite(x-w/2-14, x+w/2+14, -14, 1, z-12, z, 'pierre'); L.fin()
for a, x, z, w, h, lit in ((270, 60, 820, 80, 190, True), (270, -100, 2150, 100, 260, False), (270, 130, 3350, 130, 340, True), (180, 0, 760, 70, 180, False), (180, -80, 2100, 90, 250, True), (180, 90, 3300, 110, 300, False), (90, 0, 2200, 90, 240, False), (90, 40, 3300, 110, 300, True)):
    fente(a, x, G+z-200 if z > 500 else z, w, h, lit)
# toit pyramidal de zinc à croupes, lanterneau et girouette
L = Lot('Toit_tour'); e = H+75; z0 = ZT+40
V = [(CX-e, CY-e, z0), (CX+e, CY-e, z0), (CX+e, CY+e, z0), (CX-e, CY+e, z0), (CX-60, CY-60, z0+480), (CX+60, CY-60, z0+480), (CX+60, CY+60, z0+480), (CX-60, CY+60, z0+480)]
L.add('zinc', V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0)])
for i in range(4): L.tube([V[i], V[i+4]], 9, 'zinc', 4)
L.boite(CX-62, CX+62, CY-62, CY+62, z0+476, z0+580, 'fer_noir'); L.add('cuivre', [(CX-85, CY-85, z0+575), (CX+85, CY-85, z0+575), (CX+85, CY+85, z0+575), (CX-85, CY+85, z0+575), (CX, CY, z0+700)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)])
L.cyl((CX, CY, z0+690), (CX, CY, z0+800), 4, 'fer_noir', 5); L.fin()
o = boite('Girouette_tour', (0, 0, 0), (110, 4, 20), 'laiton', 1); o.matrix_world = Matrix.Translation((CX, CY, z0+795)); oscillant(o, 1.4, .06, .3)
# gouttière et descente d'eau de la tour, jusqu'au caniveau
L = Lot('Eaux_tour'); L.trajet(carre(H+68, 0), [(-9, z0-4), (8, z0-12), (10, z0+8), (-9, z0+10)], 'cuivre', True)
L.tube([(CX-H-58, CY+H-30, z0-6), (CX-H-18, CY+H-30, ZT-120), (CX-H-18, CY+H-30, G+60), (CX-H-34, CY+H-30, G+28)], 9, 'zinc', 6)
for z in np.arange(G+180, ZT-200, 420): L.boite(CX-H-28, CX-H+2, CY+H-42, CY+H-18, z-5, z+5, 'fer_noir')
L.fin()
vapeur((CX-H-36, CY+H-30, G+20), (-.6, 0, -1), debit=.15, taille=.1, vitesse=.5, genre='goutte')

# --- porte de la tour (face avant, y = CY-H), seuil, matricule, banc, lampe
F = pan((CX, CY-H, 0))
L = Lot('Porte_tour', F)
L.suit([(-135, G)]+[(-135+60+60*math.cos(u), G+225+60*math.sin(u)) for u in np.linspace(math.pi, 0, 9)][:]+[(-15, G)], [(-4, -2), (16, -2), (16, 22), (-4, 30)], 'refractaire', radial=True)
L.bosse(-127, -23, G, G+228, 3, 'peinture_verte', 1)
for z in (G+40, G+120, G+195): L.boite(-129, -40, -6, -2, z, z+9, 'fer_noir')
for x in (-118, -90, -62, -36):
    for z in (G+44, G+124, G+199): L.boulon((x, -6, z+0), (0, -1, 0), 1.8)
L.cyl((-38, -1, G+112), (-38, -10, G+112), 2.2, 'laiton', 7); L.tube([(-38, -10, G+112), (-48, -11, G+112), (-48, -11, G+98)], 1.6, 'laiton', 5)
L.boite(-145, -5, -40, 4, G-2, G+9, 'pierre')
L.fin()
ancre('porte', F@V3((-75, -20, G+9)), (0, -1, 0), classe='P3', largeur=100, vers='interieur')
plaque_id(F@V3((-150, -3, G+150)), (0, -1, 0), [('PROPRIÉTÉ', 3.4), ('DE LA FONDERIE', 3.0), ('CH-417', 4.2)], 30, 18)
L = Lot('Banc_tour', F)
L.boite(-235, -160, -46, -4, G+44, G+52, 'fonte'); [L.barreau((x, -42, G), (x, -42, G+46), 6, 6, 'fer_noir') for x in (-228, -168)]; L.boite(-235, -160, -12, 1, G+74, G+90, 'fonte'); [L.barreau((x, -6, G+44), (x, -6, G+84), 5, 5, 'fer_noir') for x in (-228, -168)]; L.fin()
ancre('assise', F@V3((-198, -30, G+52)), (0, -1, 0))
applique(F, -160, G+285, 'gaz', puissance=90, portee=9)

# --- treuil du registre : roue de 40 dents et pignon de 14, à manivelle, sous grille ouverte
zt = G+135; A = F@Matrix.Translation((95, -30, zt))@Matrix.Rotation(math.pi/2, 4, 'X')
roue('Registre_roue40', 2.0, 40, 8, A, 'laiton_mat', tours=-.02*14/40, bras=5, trou=7)
B, ph = engrener(A, 2.0, 40, 14, math.radians(20))
roue('Registre_pignon14', 2.0, 14, 9, B@Matrix.Rotation(ph, 4, 'Z'), 'acier', tours=.02, trou=4)
L = Lot('Bati_treuil', F)
pc = F.inverted()@(A@V3((0, 0, 0))); pp = F.inverted()@(B@V3((0, 0, 0)))
for p in (pc, pp):
    L.cyl((p.x, -46, p.z), (p.x, 3, p.z), 4.5, 'acier_poli', 8); L.rev([(10, 0), (10, 8), (6, 11)], (p.x, 0, p.z), (0, -1, 0), 'bronze', 9)
for x in (pc.x-52, pp.x+22): L.boite(x-6, x+6, -44, 3, G-2, zt+70, 'fonte')
L.barreau((pc.x-58, -18, zt+66), (pp.x+28, -18, zt+66), 8, 10, 'fonte'); L.barreau((pc.x-58, -16, zt-60), (pp.x+28, -16, zt-60), 8, 8, 'fonte')
L.barreau((pp.x, -46, pp.z), (pp.x+4, -46, pp.z-34), 5, 7, 'acier'); L.cyl((pp.x+4, -46, pp.z-34), (pp.x+4, -62, pp.z-34), 3.2, 'laiton', 8)
L.cyl((pc.x, -36, pc.z), (pc.x, -44, pc.z), 14, 'fer_noir', 10)        # tambour du câble
L.tube([(pc.x-14, -40, pc.z), (pc.x-14, -40, G+560), (pc.x-14, -30, G+700)], 2.6, 'acier', 5)
L.fin()
ancre('poste', F@V3((pp.x+40, -110, G)), (0, 1, 0), metier='tireur de registre')
ancre('interaction', F@V3((pp.x+4, -66, zt-30)), (0, -1, 0), action='registre')
# consigne affichée et secteur : manomètre de tirage (142 mm d'eau)
cadran(F@Matrix.Translation((205, -10, G+190))@Matrix.Rotation(math.pi/2, 4, 'X'), 26, 200, 160, 142, 20, animer=(.04, .4))
L = Lot('Secteur', F); L.boite(195, 215, -12, 2, G+158, G+172, 'fonte'); L.tube([(205, -8, G+165), (205, -6, G+105), (232, -2, G+95)], 3, 'cuivre', 5); L.fin()
plaque_id(F@V3((205, -3.2, G+262)), (0, -1, 0), [('REGISTRE TOMBÉ ?', 3.6), ('PORTES FERMÉES', 3.6), ('AVANT DE RELEVER', 3.6)], 46, 24)

# --- la chaîne, les deux grandes poulies et le contrepoids de 8,6 t, visibles de loin
za = G+3800; yq = -28.
L = Lot('Guides_contrepoids', F)
for x in (50, 200):
    L.boite(x-7, x+7, yq+12, 2, G+1500, za+60, 'fer_noir')
    for z in np.arange(G+1600, za, 420): L.boite(x-12, x+12, yq+10, 2, z-6, z+6, 'fonte')
for x in (125,):
    L.boite(x-110, x+110, yq-2, 2, za+60, za+90, 'fer_noir'); L.barreau((x-95, 0, za-160), (x-95, yq, za+60), 12, 12, 'fer_noir'); L.barreau((x+95, 0, za-160), (x+95, yq, za+60), 12, 12, 'fer_noir')
# règle de laiton graduée, index qui monte
L.boite(228, 244, -8, 2, G+1500, G+3600, 'laiton_mat')
for i, z in enumerate(np.arange(G+1520, G+3600, 130)): L.boite(218 if i % 5 == 0 else 225, 229, -10, -7, z, z+9, 'encre')
L.tube([(125, yq, za+12), (125, yq, G+2500)], 5, 'acier', 6); L.tube([(pc.x-14, -30, G+700), (pc.x-14, yq+10, za)], 2.6, 'acier', 4)
L.fin()
for x, r_ in ((125, 56), (pc.x-14, 38)):
    o = tour('Poulie_registre', [(8, -9), (r_, -9), (r_, -5), (r_-10, -3), (r_-10, 3), (r_, 5), (r_, 9), (8, 9)], F@Matrix.Translation((x, yq if x == 125 else yq+10, za))@Matrix.Rotation(math.pi/2, 4, 'X'), 'laiton_mat', 14); rotor(o, -.03)
L = Lot('Axe_poulie', F); L.cyl((125, yq, za), (125, 2, za), 6, 'acier', 8); L.cyl((pc.x-14, yq+10, za), (pc.x-14, 2, za), 5, 'acier', 8); L.fin()
o = Lot('Contrepoids', F@Matrix.Translation((125, yq, G+2450)))
o.boite(-64, 64, -16, 8, -190, 190, 'fonte')
for z in (-150, -50, 50, 150): o.boite(-70, 70, -22, 12, z-8, z+8, 'fer_noir')
for z in (-100, 0, 100): o.boulon((-30, -16, z), (0, -1, 0), 6); o.boulon((30, -16, z), (0, -1, 0), 6)
o.boite(62, 116, -30, -14, -8, 8, 'laiton')       # index qui suit la règle
O = o.fin(); pv = pivot('contrepoids', F@V3((125, yq, G+2450))); attacher(O, pv); pv['libre'] = [2, .012, 170., 0.]

# ============ 9. chambre à poussière sur colonnes de fonte (angle arrière droit) ============
bx, by = 905., 955.; hx, hy = 370., 335.; zb0, zb1 = G+380, G+950
L = Lot('Chambre_poussiere')
L.boite(bx-hx, bx+hx, by-hy, by+hy, zb0, zb1, ('brique', .55))
for z in (zb0+10, zb0+280, zb1-12):
    L.trajet([(bx-hx, by-hy, z), (bx+hx, by-hy, z), (bx+hx, by+hy, z), (bx-hx, by+hy, z)], [(-6, -12), (7, -12), (7, 12), (-6, 12)], 'fer_noir', True)
for x in (bx-hx+40, bx-60, bx+hx-40):
    L.boite(x-14, x+14, by+hy-2, by+hy+10, zb0, zb1, 'fer_noir')
for y in (by-hy+40, by+40, by+hy-40):
    L.boite(bx+hx-2, bx+hx+10, y-14, y+14, zb0, zb1, 'fer_noir')
# toit de tôle en dents de chicane, trappes
for i in range(4):
    x0 = bx-hx+i*185; x1 = x0+185
    V = [(x0, by-hy, zb1), (x1, by-hy, zb1), (x1, by-hy, zb1+110), (x0, by+hy, zb1), (x1, by+hy, zb1), (x1, by+hy, zb1+110)]
    L.add('tole' if i != 2 else 'tole_rouillee', V, [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)])
L.fin()
L = Lot('Colonnes_chambre')
for x in (bx-hx+45, bx+hx-45):
    for y in (by-hy+45, by+hy-45):
        L.rev([(34, G), (34, G+20), (20, G+40), (17, zb0-40), (30, zb0-10), (36, zb0+4)], (x, y, 0), UZ, 'fonte', 10)
        L.boite(x-42, x+42, y-42, y+42, 0, G+8, 'pierre')
L.barreau((bx-hx+45, by-hy+45, G+60), (bx+hx-45, by-hy+45, zb0-60), 8, 12, 'fer_noir'); L.barreau((bx+hx-45, by+hy-45, G+60), (bx+hx-45, by-hy+45, zb0-60), 8, 12, 'fer_noir')
L.fin()
# trois trémies à guillotine, bennes de cendre sur rails
for i, x in enumerate((bx-230, bx, bx+230)):
    y = by+40; L = Lot('Tremie_%d' % i)
    V = [(x-105, y-105, zb0+4), (x+105, y-105, zb0+4), (x+105, y+105, zb0+4), (x-105, y+105, zb0+4), (x-28, y-28, G+190), (x+28, y-28, G+190), (x+28, y+28, G+190), (x-28, y+28, G+190)]
    L.add('tole_rouillee' if i == 1 else 'tole', V, [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
    L.boite(x-34, x+34, y-36, y+36, G+174, G+192, 'fonte'); L.boite(x-70, x-30, y-4, y+4, G+178, G+188, 'acier'); L.cyl((x-66, y, G+183), (x-82, y, G+183), 6, 'laiton', 8)
    L.fin(); ancre('interaction', (x-85, y-40, G+150), (0, -1, 0), action='tremie')
def benne(x, y, plein):
    L = Lot('Benne'); V = [(x-70, y-55, G+125), (x+70, y-55, G+125), (x+70, y+55, G+125), (x-70, y+55, G+125), (x-48, y-40, G+48), (x+48, y-40, G+48), (x+48, y+40, G+48), (x-48, y+40, G+48)]
    L.add('tole', V, [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0), (4, 7, 6, 5)])
    L.trajet([(x-70, y-55, G+124), (x+70, y-55, G+124), (x+70, y+55, G+124), (x-70, y+55, G+124)], [(-4, -4), (5, -4), (5, 5), (-4, 5)], 'fer_noir', True)
    if plein: L.add('cendre', [(x-68, y-53, G+122), (x+68, y-53, G+122), (x+68, y+53, G+122), (x-68, y+53, G+122), (x+8, y-4, G+164)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    for dx in (-48, 48):
        for dy in (-44, 44): L.rev([(20, -5), (20, 5)], (x+dx, y+dy, G+24), UY, 'fer_noir', 10); L.boite(x+dx-6, x+dx+6, y+dy-6, y+dy+6, G+24, G+52, 'fonte')
    L.fin()
benne(bx-230, by+40, True); benne(bx+230, by+40, False)
L = Lot('Rails'); [L.boite(bx-hx-20, bx+hx+20, by+40+s*44-4, by+40+s*44+4, G-2, G+6, 'acier') for s in (-1, 1)]; [L.boite(x-10, x+10, by-20, by+100, G-6, G, 'fonte') for x in np.arange(bx-hx, bx+hx+1, 148)]; L.fin()
depot(bx-90, bx+90, by-20, by+100, G+4, 26, 'cendre', 3)

# carneaux voûtés : de la chambre au fût, et la branche arrière à trappe à clapet
def voute(a, b, w, h, mat):
    a, b = V3(a), V3(b); d = (b-a).normalized(); s = d.cross(UZ); U = [(-w/2, 0)]+[(w/2*math.cos(u), h-w/2+w/2*math.sin(u)) for u in np.linspace(math.pi, 0, 11)]+[(w/2, 0)]
    n = len(U); V = [tuple(p+s*x+UZ*z) for p in (a, b) for x, z in U]; L = Lot('Carneau'); L.add(mat, V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n-1, -1, -1)), tuple(range(n, 2*n))])
    for u in np.linspace(.03, .97, 4):
        c = a.lerp(b, u); L.tube([c+s*x*1.04+UZ*(z*1.015) for x, z in U], 17, 'fer_noir' if u < .5 else 'pierre', 4)
    L.fin()
voute((660, 700, zb0-20), (420, 450, zb0-20), 380, 430, ('brique', .6))
voute((-80, 1185, ZS-10), (-60, 700, ZS-10), 420, 460, ('brique', .5))
F2 = pan((-80, 1188, 0), (0, 1, 0)); L = Lot('Trappe_carneau', F2)
L.bosse(-130, 130, ZS+40, ZS+300, 10, 'fonte', 3)
for x in (-110, 110):
    for z in (ZS+60, ZS+280): L.boulon((x, -10, z), (0, -1, 0), 8)
L.barreau((-150, -14, ZS+330), (150, -14, ZS+330), 14, 14, 'acier'); L.cyl((150, -14, ZS+330), (150, -14, ZS+180), 3, 'acier', 5); L.rev([(30, -24), (30, 24)], (150, -14, ZS+160), UZ, 'fonte', 10); L.fin()

# garde-corps et échelle d'accès à la terrasse du massif
garde_corps([(x, y, ZS+4) for x, y in [(1160*math.cos(math.radians(a)), 1160*math.sin(math.radians(a))) for a in (292.5, 337.5)]], h=110, pas=150, genre='tube')
garde_corps([(x, y, ZS+4) for x, y in [(1160*math.cos(math.radians(a)), 1160*math.sin(math.radians(a))) for a in (157.5, 112.5)]], h=110, pas=150, genre='tube')
echelle(face(270), -200, G, ZS, crinoline=True)
# la plaque de matricule sans nom, vissée d'un seul côté au premier échelon
o = plaque('Matricule_pendu', [rectangle(26, 15, 2)], .5, base3(pol(AL, R(ZS+85)+44, ZS+68), radial(AL).cross(UZ)*-1, radial(AL))@Matrix.Rotation(.3, 4, 'Z'), 'fer_blanc', .08)
L = Lot('Pendant'); L.tube([pol(AL, R(ZS+80)+34, ZS+80), pol(AL, R(ZS+80)+44, ZS+75)], .8, 'acier', 4); L.fin(); pend = pivot('matricule', pol(AL, R(ZS+80)+44, ZS+80), axe=radial(AL)); attacher(o, pend); pend['libre'] = [3, .5, .18, 0.]

# cendre sur la terrasse et le trottoir
depot(-500, 400, -1150, -950, ZS+4, 14, 'cendre', 7); depot(-1180, -950, 200, 600, ZS+4, 14, 'cendre', 9)

# ============ 10. collisions simples ============
boite_col((0, 0, ZS/2), (1700, 2400, ZS)); boite_col((0, 0, ZS/2), (2400, 1000, ZS))
boite_col((0, 0, 6000), (1300, 1300, 10200)); boite_col((CX, CY, (ZT)/2), (2*H, 2*H, ZT)); boite_col((bx, by, (zb1)/2), (2*hx, 2*hy, zb1))

def uv_propres(tuile=24.):
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        me = o.data if o.type == 'MESH' else None
        if me is None or o.name.startswith(('COL', 'Fut_')): continue
        v = np.empty(len(me.vertices)*3, 'f4'); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3)*np.array(o.matrix_world.to_scale())*.01
        li = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', li); uv = np.empty((len(me.loops), 2), 'f4')
        for p in me.polygons:
            a, n = p.loop_start, p.loop_total; q = v[li[a:a+n]]; k = int(np.argmax(np.abs(np.array(p.normal)))); c = q[:, [i for i in range(3) if i != k]]; uv[a:a+n] = c-np.floor(c.min(0)/tuile)*tuile
        lay = me.uv_layers.get('UV') or me.uv_layers.new(name='UV'); lay.data.foreach_set('uv', uv.ravel())
uv_propres()

exporter(dict(titre='Cheminée de la Chaudière-mère', resume='240 m de brique cerclée de fer : contreforts, paliers, guérite du guetteur, galerie et couronne ; monte-charge à briques et registre à contrepoids au pied', fiche='docs/energie/chaudiere-mere/cheminees-et-tirage.md'), taille=(2600, 2600, 24000))
