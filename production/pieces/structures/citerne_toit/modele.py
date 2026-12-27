"""Citerne de toiture 12 700 L sur quatre pieds croisillonnés, réchauffée par une chaudière à son pied.
Énergie : charbon de la chaudière. Transformation : vapeur dans le serpentin. Mouvement : flotteur, câble, aiguille du cadran, girouette.
Chaleur perdue : fumée du conduit, buée de la purge. Entretien : le concierge (échelle, passerelle, vanne, cendrier).
Origine : sur la toiture, au centre de l'emprise. L'avant regarde -Y."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('citerne_toit', 'structure')

C = V3((30, 25, 0)); R = 130.0; Z0, Z1 = 300.0, 540.0
def P(a, r, z): a = math.radians(a); return V3((C.x+r*math.cos(a), C.y+r*math.sin(a), z))
def radial(a): a = math.radians(a); return V3((math.cos(a), math.sin(a), 0))
g = np.random.default_rng(7)

def vanne(p, d, n, r, nom):
    """vanne légère : corps, chapeau, tige, volant rouge à trois bras"""
    p, d, n = V3(p), V3(d).normalized(), V3(n).normalized(); L = Lot(nom); u = d.orthogonal().normalized(); v = n.cross(u)
    L.rev([(r*1.5, -r*2), (r*1.7, -r*1.4), (r*1.7, r*1.4), (r*1.5, r*2)], p, d, 'laiton', 8)
    L.cyl(p+n*r, p+n*(r*3.6), r*.8, 'laiton_mat', 6); L.cyl(p+n*r*3.4, p+n*r*4.6, r*.3, 'acier_poli', 4, False)
    c = p+n*r*4.4; a = d if abs(d.dot(n)) < .9 else u; b = n.cross(a); R2 = r*2.3
    L.tube([c+(a*math.cos(t)+b*math.sin(t))*R2 for t in np.arange(10)*np.pi/5], r*.34, 'peinture_rouge', 4, True)
    for t in (0, 2.1, 4.2): L.barreau(c, c+(a*math.cos(t)+b*math.sin(t))*R2, r*.3, r*.3, 'peinture_rouge', haut=n, bouts=False)
    L.fin()

# ================= 1. cuve : fond bombé, trois viroles dépareillées, cercles, rivets =================
T = Lot('Cuve')
T.rev([(.5, 268), (58, 271), (104, 282), (R, Z0)], C, UZ, 'tole_rouillee', 28, False)
for i, m in enumerate(('tole', 'tole_rouillee', 'tole')):
    r = R+(1.4 if i == 1 else 0); T.rev([(r, Z0+80*i), (r, Z0+80*(i+1))], C, UZ, m, 28, False)
for z in (Z0, Z0+80, Z0+160, Z1):
    T.rev([(R-.5, z-4), (R+3.6, z-1), (R-.5, z+4)], C, UZ, 'fer_noir', 28, False)
    for a in np.arange(18)*20+3: T.rivets([P(a, R+3.6, z)], radial(a), 1.6, 'bronze', True) if z in (Z0, Z0+160) else None
# joints verticaux de chaque virole, décalés
for i, a0 in enumerate((-68, 22)):
    for a in (a0, a0+180):
        for z in np.linspace(Z0+80*i+14, Z0+80*i+66, 3): T.rivets([P(a, R+1.5+(1.4 if i == 1 else 0), z)], radial(a), 1.3, 'bronze', True)
def tole_courbe(L, a0, a1, z0, z1, r, mat, riv='bronze'):
    """pièce rapportée cintrée, boulonnée sur la cuve"""
    n = 5; A = np.linspace(a0, a1, n+1); V = [P(a, r, z) for z in (z0, z1) for a in A]
    L.add(mat, V, [(j, j+1, n+2+j, n+1+j) for j in range(n)])
    for a in A: L.rivets([P(a, r+.2, z0+3), P(a, r+.2, z1-3)], radial(a), 1.6, riv, True)
    for a in (a0+1.5, a1-1.5): L.rivets([P(a, r+.2, z) for z in np.linspace(z0+14, z1-14, 3)], radial(a), 1.6, riv, True)
tole_courbe(T, -132, -104, 396, 456, R+2.6, 'zinc')
tole_courbe(T, -20, -2, 312, 356, R+2.4, 'cuivre')
tole_courbe(T, 138, 160, 478, 522, R+3.0, 'fer_blanc')
# toit conique de zinc à joints debout, égout débordant, trappe de visite, chapeau d'évent
T.rev([(R-2, Z1+2), (R+12, Z1+1), (R+12, Z1+6), (22, Z1+58), (22, Z1+68)], C, UZ, 'zinc', 28, False)
for a in np.arange(8)*45+9: T.barreau(P(a, R+10, Z1+8), P(a, 24, Z1+59), 2.0, 4.0, 'zinc')
T.rev([(16, Z1+66), (16, Z1+86), (30, Z1+86), (32, Z1+90), (3, Z1+106), (.5, Z1+112)], C, UZ, 'cuivre', 12, False)
for a in (0, 90, 180, 270): T.boite(-7, 7, -.8, .8, Z1+69, Z1+80, 'trou', T=base3(P(a, 16, 0), UZ.cross(radial(a)), UZ))
m = base3(P(-112, 76, Z1+36), V3((1, 0, 0)).cross(UZ).cross(radial(-112)) if False else radial(-22), radial(-112)*.4+UZ)
T.boite(-27, 27, -22, 22, -3, 6, 'tole_rouillee', T=m); T.boite(-30, 30, -25, -21, -1, 9, 'fer_noir', T=m); T.boite(-9, 9, -14, -11, 6, 11, 'laiton', T=m)
T.fin()

# ================= 2. neige sale sur le toit et glace =================
N = Lot('Neige')
def plaque_neige(a0, a1, r0, r1, ep):
    A = np.linspace(a0, a1, 7); V = []; F = []; prof = [(r0, 0), (r0+(r1-r0)*.3, ep), (r0+(r1-r0)*.75, ep*.8), (r1, .3)]
    for a in A:
        w = 1-.5*abs((a-(a0+a1)/2)/((a1-a0)/2+1e-6))**2
        for r, e in prof:
            rr = r+g.uniform(-9, 9); z = Z1+6+(R+12-rr)*52/120 + e*w; V.append(P(a, rr, z))
    F = [(i*4+j, i*4+j+1, (i+1)*4+j+1, (i+1)*4+j) for i in range(6) for j in range(3)]
    N.add(('porcelaine', .42), V, F)
plaque_neige(40, 130, 34, R+11, 14); plaque_neige(155, 215, 55, R+9, 10); plaque_neige(-60, -12, 62, R+12, 11)
N.fin()

# ================= 3. pieds croisillonnés et sommier =================
S = Lot('Pieds')
base = [V3((C.x+sx*118, C.y+sy*118, 0)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
haut = [V3((C.x+sx*88, C.y+sy*88, 296)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
def pied(i, z): return base[i].lerp(haut[i], z/296)
for i in range(4):
    b, h = base[i], haut[i]
    S.barreau(b+UZ*3, h, 13, 5, 'fer_noir', haut=V3((1, 0, 0)), bouts=True); S.barreau(b+UZ*3, h, 5, 13, 'fer_noir', haut=V3((1, 0, 0)))
    S.boite(b.x-17, b.x+17, b.y-17, b.y+17, 0, 4, 'fonte', '-z')
    for sx in (-1, 1):
        for sy in (-1, 1): S.boulon((b.x+sx*11, b.y+sy*11, 4), (0, 0, 1), 2.4)
    S.col(b.x-15, b.x+15, b.y-15, b.y+15, 0, 150); S.col(pied(i, 220).x-12, pied(i, 220).x+12, pied(i, 220).y-12, pied(i, 220).y+12, 150, 296)
for i in range(4):
    a, b = haut[i], haut[(i+1) % 4]; S.barreau(a+UZ*-6, b+UZ*-6, 9, 18, 'fer_noir')
    S.couture(a+UZ*-6, b+UZ*-6, 34, 1.6, 'bronze', ((a+b)/2-C).normalized().to_tuple() if False else V3(((a+b)/2-C-UZ*290)).normalized(), True)
# cercle porteur sous la cuve
S.rev([(96, 288), (112, 292), (112, 300), (96, 298)], C, UZ, 'fonte', 20, False)
def croix(i, j, z0, z1):
    for u, v in ((pied(i, z0), pied(j, z1)), (pied(j, z0), pied(i, z1))):
        S.tube([u, v], 1.7, 'acier', 4)
    m = (pied(i, z0)+pied(j, z1))/2; d = (pied(j, z1)-pied(i, z0)).normalized()
    S.cyl(m-d*9, m+d*9, 3.4, 'laiton_mat', 6)
    for k, z in ((i, z0), (j, z1), (j, z0), (i, z1)):
        p = pied(k, z); o = (p-V3((C.x, C.y, p.z))).normalized(); S.boite(-9, 9, -2, 2, -9, 9, 'fer_noir', T=base3(p+o*7, o.cross(UZ), UZ))
        S.rivets([p+o*9], o, 2.6, 'fer_noir', True)
# côtés gauche, droit et arrière croisillonnés ; l'avant reste ouvert, goussets seulement
for i, j in ((1, 2), (2, 3), (3, 0)): croix(i, j, 24, 212)
for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
    S.barreau(pied(i, 222), pied(j, 222), 6, 6, 'fer_noir')
S.barreau(pied(0, 232), pied(0, 232).lerp(pied(1, 232), .22)+UZ*62, 6, 4, 'fer_noir'); S.barreau(pied(1, 232), pied(1, 232).lerp(pied(0, 232), .22)+UZ*62, 6, 4, 'fer_noir')
S.fin()

# ================= 4. échelle à crinoline, devant =================
E = Lot('Echelle'); yE = -130.0; xE = 30.0
for s in (-1, 1): E.boite(xE+s*22-.9, xE+s*22+.9, yE-2.8, yE+2.8, 0, 640, 'fer_noir', '-z')
for i, z in enumerate(np.arange(28, 640, 30)):
    E.cyl((xE-22, yE, z), (xE+22, yE, z), 1.3, 'acier_poli' if i < 8 else 'acier', 4, False)
for s in (-1, 1):                                   # attaches à la traverse, à la cuve et à l'égout
    E.barreau((xE+s*22, yE, 214), (pied(0 if s < 0 else 1, 222).x, pied(0 if s < 0 else 1, 222).y, 222), 4, 2, 'fer_noir')
    for z in (306, 462, 538): E.boite(xE+s*22-1.2, xE+s*22+1.2, yE, -104, z-2.5, z+2.5, 'fer_noir')
for z in (262, 380, 500, 622):
    pts = [(xE-22, yE, z)]+[(xE-36*math.cos(t), yE-30-30*math.sin(t), z) for t in np.linspace(-.3, math.pi+.3, 7)]+[(xE+22, yE, z)]
    E.tube(pts, 1.5, 'fer_noir', 4)
for k in (1, 3, 5):
    t = np.linspace(-.3, math.pi+.3, 7)[k]; E.boite(xE-36*math.cos(t)-1.4, xE-36*math.cos(t)+1.4, yE-30-30*math.sin(t)-.6, yE-30-30*math.sin(t)+.6, 262, 622, 'fer_noir')
E.col(xE-24, xE+24, yE-6, yE+6, 0, 300); E.fin()
ancre('interaction', (xE, yE-24, 120), (0, -1, 0), action='echelle', sens='monter'); ancre('interaction', (xE, yE-24, 540), (0, -1, 0), action='echelle', sens='descendre')

# ================= 5. passerelle en croissant et garde-corps =================
G = Lot('Passerelle'); zP = 398.0; A = np.linspace(-76, 18, 9)
for a0, a1 in zip(A, A[1:]):
    V = [P(a0, R+2, zP), P(a0, 176, zP), P(a1, 176, zP), P(a1, R+2, zP)]
    G.add('plaque_sol', V+[v-UZ*3 for v in V], [(0, 1, 2, 3), (7, 6, 5, 4), (1, 0, 4, 5), (2, 1, 5, 6), (3, 2, 6, 7), (0, 3, 7, 4)])
    G.barreau(P(a0, R-1, zP-7), P(a0, 176, zP-7), 5, 8, 'fer_noir'); G.barreau(P(a0, R+1, zP-52), P(a0, 168, zP-9), 4, 4, 'fer_noir')
    for z, rr, m in ((zP+102, 3, 'laiton_mat'), (zP+56, 1.3, 'fer_noir')): G.tube([P(a0, 173, z), P((a0+a1)/2, 173.6, z), P(a1, 173, z)], rr if z < zP+90 else 2.6, m, 4)
    G.boite(-1, 1, -1, 1, zP, zP+104, 'fer_noir', T=Matrix.Translation(P(a0, 173, 0)))
G.boite(-1, 1, -1, 1, zP, zP+104, 'fer_noir', T=Matrix.Translation(P(18, 173, 0)))
G.tube([P(18, 173, zP+102), P(18, R, zP+102)], 2.4, 'laiton_mat', 6); G.tube([P(18, 173, zP+56), P(18, R, zP+56)], 1.3, 'fer_noir', 5)
for a in (-47, -10): c = P(a, 153, 0); G.col(c.x-24, c.x+24, c.y-24, c.y+24, zP-8, zP)
G.fin()

# ================= 6. jauge à flotteur : réglette, curseur, poulies, câble, tambour à cadran =================
aJ = -45.0; J = Lot('Jauge'); Mj = base3(P(aJ, R+5, 0), UZ.cross(radial(aJ)), UZ)   # X le long de la cuve, -Y vers dehors
J.boite(-13, 13, -2, 2, 410, 532, 'email_blanc', T=Mj)
for s in (-1, 1): J.boite(s*13-1.6, s*13+1.6, -4, 4, 406, 536, 'laiton_mat', T=Mj)
for i, z in enumerate(np.arange(416, 530, 12)): J.boite(-10, -10+(14 if i % 3 == 0 else 8), -2.6, -1.8, z, z+1.5, 'encre', T=Mj)
J.boite(-11, 11, -2.7, -1.9, 420, 431, 'signal_rouge' if False else 'encre_rouge', T=Mj)
for z in (556,):
    J.barreau(P(aJ, R-2, 546), P(aJ, R+20, z), 5, 5, 'fer_noir')
    J.rev([(9, -2), (9, 2)], P(aJ, R+20, z), UZ.cross(radial(aJ)), 'laiton', 10)
    J.rev([(3, -4), (3, 4)], P(aJ, R+20, z), UZ.cross(radial(aJ)), 'acier', 6)
J.tube([P(aJ, R+4, 566), P(aJ, R+20, 565), P(aJ, R+29, 556), P(aJ, R+29, 186)], .7, 'acier', 4)
J.fin()
K = Lot('Curseur', Mj); K.boite(-16, 16, -12, -5, 463, 473, 'peinture_rouge'); K.boite(-22, -16, -10, -7, 466, 470, 'laiton'); K.boite(-5, 5, -24.5, -12, 462, 474, 'fonte'); O = K.fin()
anime(O, Mj, (0, 0, 468), (0, 0, 1), 'glisse', .015, 38.0, nom='flotteur')

# tambour et train d'engrenages du cadran, à hauteur d'oeil sur le pied avant droit
pc = P(aJ, R+29, 162); D = Lot('Tambour')
D.boite(pc.x-20, pc.x+20, pc.y+2, pc.y+9, 132, 196, 'fonte'); 
q = pied(1, 162); D.barreau((pc.x, pc.y+8, 146), (q.x, q.y, 146), 8, 5, 'fer_noir'); D.barreau((pc.x, pc.y+8, 182), (q.x, q.y, 182), 8, 5, 'fer_noir')
for sx in (-1, 1):
    for z in (137, 191): D.boulon((pc.x+sx*15, pc.y+2, z), (0, -1, 0), 1.8)
D.fin()
Mg = Matrix.Translation(V3((pc.x, pc.y-2, 176)))@Matrix.Rotation(math.pi/2, 4, 'X')
roue('Tambour_grande', .8, 16, 3.0, Mg, 'laiton', tours=.012)
M2, ph = engrener(Mg, .8, 16, 12, -math.pi/2)
roue('Pignon_cadran', .8, 12, 3.0, M2, 'laiton_mat', tours=-.016)
B = Lot('Axes'); [B.cyl((pc.x, pc.y+3, z), (pc.x, pc.y-6, z), 2.0, 'acier', 6) for z in (176, 164)]; B.rev([(5, -1), (5, 1)], (pc.x, pc.y-.5, 176), (0, -1, 0), 'bronze', 8); B.fin()
Cd = Lot('Cadran_niveau'); oc = V3((pc.x-32, pc.y+2, 160)); nf = V3((0, -1, 0))
Cd.rev([(14, -4), (15, 4), (13.4, 7), (13.3, 4.8)], oc, nf, 'laiton', 14, False); Cd.rev([(13.9, 5), (.1, 5.3)], oc, nf, 'email_blanc', 14, False)
for k in range(11):
    t = math.radians(225-27*k); u = V3((math.cos(t), 0, math.sin(t))); Cd.barreau(oc+nf*5.2+u*(8.6 if k % 5 == 0 else 10), oc+nf*5.2+u*12, .7, .3, 'encre_rouge' if k > 7 else 'encre', haut=nf, bouts=False)
Cd.barreau(oc+nf*5.8, oc+nf*5.8+V3((4.5, 0, 9)), 1.3, .4, 'encre', haut=nf); Cd.rev([(2, 5), (1.2, 8)], oc, nf, 'laiton_mat', 6); Cd.fin()
Bk = Lot('Bras_cadran'); Bk.barreau((pc.x-32, pc.y+5, 160), (pc.x-16, pc.y+5, 160), 8, 5, 'fonte'); Bk.fin()
plaque_id((pc.x-6, pc.y+1, 138), (0, -1, 0), [], 22, 10)
ancre('interaction', (pc.x-20, pc.y-40, 160), (0, -1, 0), action='relever_jauge')

# ================= 7. chaudière de réchauffage, à gauche =================
bx, by = -152.0, 12.0; H = Lot('Chaudiere')
for a in (30, 150, 270): c = V3((bx+31*math.cos(math.radians(a)), by+31*math.sin(math.radians(a)), 0)); H.boite(c.x-6, c.x+6, c.y-6, c.y+6, 0, 22, 'fonte', '-z'); H.boite(c.x-9, c.x+9, c.y-9, c.y+9, 0, 3, 'fonte', '-z')
H.rev([(36, 20), (40, 22), (40, 148), (36, 156), (22, 168), (13, 172)], (bx, by, 0), UZ, 'tole_rouillee', 16, False)
for z in (26, 84, 144):
    H.rev([(39.5, z-4), (42, z), (39.5, z+4)], (bx, by, 0), UZ, 'fer_noir', 16, False)
    for a in np.arange(8)*45+11: H.rivets([(bx+41.2*math.cos(math.radians(a)), by+41.2*math.sin(math.radians(a)), z)], (math.cos(math.radians(a)), math.sin(math.radians(a)), 0), 1.5, 'bronze', True)
# porte de foyer : cadre, braise derrière trois barreaux, loquet de laiton
H.boite(bx-19, bx+19, by-43, by-36, 40, 80, 'fonte'); H.boite(bx-13, bx+13, by-44, by-42.6, 47, 73, 'braise')
for x in (-9, -3, 3, 9): H.boite(bx+x-1.2, bx+x+1.2, by-46, by-44, 45, 75, 'fer_noir')
for z in (50, 70): H.cyl((bx-20, by-43, z), (bx-10, by-43, z), 1.4, 'fer_noir', 5)
H.cyl((bx+17, by-42, 60), (bx+17, by-52, 60), 1.3, 'laiton', 6); H.rev([(2.8, 0), (2.8, 5)], (bx+17, by-54, 60), (0, 1, 0), 'laiton', 8)
H.boite(bx-17, bx+17, by-52, by-36, 24, 34, 'tole', '+y'); H.boite(bx-14, bx+14, by-50, by-40, 33.4, 35, 'cendre')
# conduit de fumée : sort du dôme, monte jusqu'au-delà du toit, frettes et colliers vers la cuve
H.rev([(13, 168), (15, 174), (15, 186), (11, 188), (11, 652)], (bx, by, 0), UZ, 'tole', 12, False)
for z in (236, 340, 452, 560, 646): H.rev([(10.8, z-3), (14.4, z), (10.8, z+3)], (bx, by, 0), UZ, 'fer_noir', 10, False)
for z in (340, 452): H.barreau((bx+12, by, z), (C.x-R+1, by+4, z), 4, 4, 'fer_noir'); H.boite(C.x-R-2, C.x-R+2, by-6, by+14, z-9, z+9, 'fer_noir')
H.col(bx-42, bx+42, by-52, by+42, 0, 170); H.col(bx-13, bx+13, by-13, by+13, 170, 300); H.fin()
# mitre girouette : bouche coudée et queue de tôle qui cherche le vent
M = Lot('Mitre'); M.rev([(11.4, 647), (15, 656), (14, 668), (10.6, 672)], (bx, by, 0), UZ, 'fer_noir', 12, False)
M.tube([(bx, by, 666), (bx, by, 681), (bx+5, by-6, 688), (bx+14, by-17, 690)], 11, 'tole', 10, bouts=False); M.rev([(12.4, -1), (12.4, 1)], (bx+14.5, by-17.6, 690), (.64, -.77, 0), 'trou', 10)
M.cyl((bx, by, 660), (bx, by, 697), 1.4, 'acier', 6); M.cyl((bx-30, by+36, 694), (bx+4, by-4, 694), 1.2, 'acier', 5)
M.add('tole_rouillee', [(bx-22, by+26, 680), (bx-40, by+48, 678), (bx-40, by+48, 702), (bx-22, by+26, 698)], [(0, 1, 2, 3), (3, 2, 1, 0)]); O = M.fin()
anime(O, Matrix(), (bx, by, 660), (0, 0, 1), 'bat', .13, .5, nom='girouette')
vapeur((bx+16, by-19, 692), (.3, -.4, 1), debit=1.2, genre='fumee', taille=.22, vitesse=1.2)
lampe((bx, by-60, 62), puissance=55, couleur=(1.0, .42, .1), portee=4.0, groupe='atelier')
ancre('interaction', (bx, by-70, 80), (0, 1, 0), action='charger_foyer'); ancre('poste', (bx, by-100, 0), (0, 1, 0), metier='chauffeur de citerne')
# manomètre et soupape à levier
Mm = Lot('Manometre'); nm = V3((.34, -.94, 0)).normalized(); pm = V3((bx+14, by-37.6, 118)); Mm.rev([(9.5, -1), (10, 4), (8.8, 5.6), (8.7, 3.8)], pm, nm, 'laiton', 10, False); Mm.rev([(9.3, 4.0), (.1, 4.3)], pm, nm, 'email_blanc', 10, False)
tg = nm.cross(UZ); Mm.barreau(pm+nm*4.25, pm+nm*4.25+UZ*6.6+tg*2.6, 1.0, .5, 'encre', haut=nm); Mm.barreau(pm+nm*4.25-tg*6+UZ*2, pm+nm*4.25-tg*4+UZ*5.5, 1.4, .4, 'encre_rouge', haut=nm); Mm.fin()
Sv = Lot('Soupape'); Sv.cyl((bx-22, by-8, 150), (bx-22, by-8, 184), 4, 'laiton', 8); Sv.rev([(7, 0), (7, 4), (3, 7)], (bx-22, by-8, 182), UZ, 'laiton', 8); Sv.barreau((bx-22, by-8, 192), (bx-48, by-8, 192), 2.5, 2.5, 'fer_noir'); Sv.rev([(5, -4), (5, 4)], (bx-45, by-8, 187.6), UZ, 'fonte', 8); Sv.cyl((bx-22, by-8, 189), (bx-22, by-8, 193), 1.5, 'acier', 6); Sv.fin()
vapeur((bx-22, by-8, 196), (0, 0, 1), debit=.3, taille=.1, vitesse=1.0, rythme=.18)

# seau de charbon, tas et pelle au pied de la chaudière
Q = Lot('Charbon'); Q.rev([(12, 0), (16, 30), (17.4, 31), (14, 29)], (-185, -62, 0), UZ, 'tole', 12, False); Q.tube([(-201, -62, 29), (-198, -62, 46), (-185, -62, 52), (-172, -62, 46), (-169, -62, 29)], .8, 'acier', 4)
for i in range(7):
    c = V3((-185+g.uniform(-9, 9), -62+g.uniform(-9, 9), 25+g.uniform(0, 7))) if i < 5 else V3((-170+g.uniform(-18, 26), -88+g.uniform(-14, 14), 3+g.uniform(0, 3)))
    Q.rev([(3.0, -3.4), (5.6, 0), (2.4, 3.6)], c, V3((g.uniform(-.6, .6), g.uniform(-.6, .6), 1)), 'charbon', 5)
Q.cyl((-152, -55, 4), (-143, -28, 92), 1.6, 'fer_noir', 6); Q.boite(-12, 12, -15, 15, 0, 2.4, 'fer_noir', T=Matrix.Translation((-152, -44, 1))@Matrix.Rotation(.6, 4, 'Z')); Q.boite(-150, -136, -30, -26, 88, 94, 'laiton_mat')
# plaque de foyer : protège l'étanchéité des braises
Q.boite(-204, -112, -104, -22, 0, 1.4, 'tole_rouillee', '-z'); Q.rivets([(x, y, 1.4) for x in (-199, -158, -117) for y in (-99, -27)], (0, 0, 1), 1.6, 'fer_noir', True)
Q.col(-202, -168, -79, -45, 0, 30); Q.fin()

# ================= 8. vapeur : départ, serpentin, retour, pot de purge =================
V = Lot('Serpentin'); 
V.tube(coudes([(bx+26, by+6, 154), (bx+26, by+6, 200), (-108, by+10, 250), (-108, C.y, 318), (C.x-R-7, C.y, 320)], 9), 5.0, 'cuivre', 8, bouts=True)
helix = [P(180+t*360, R+7, 320+t*26) for t in np.linspace(0, 2.5, 34)]; V.tube(helix, 5.0, 'cuivre', 4)
for a in (-135, -45, 45, 135):
    for t in (0, 1, 2):
        u = ((a-180) % 360)/360+t
        if u <= 2.5: z = 320+u*26; V.boite(-3, 3, -4, 9, -6, 6, 'fer_noir', T=base3(P(a, R+6, z), UZ.cross(radial(a)), UZ))
# un tronçon refait à la toile d'amiante, ligaturé
V.tube([P(180+t*360, R+7, 320+t*26) for t in np.linspace(.62, .78, 6)], 7.2, 'toile', 8, bouts=True)
for t in (.63, .7, .77): p = P(180+t*360, R+7, 320+t*26); d = P(180+(t+.01)*360, R+7, 320+(t+.01)*26)-p; V.cyl(p-d.normalized()*1.5, p+d.normalized()*1.5, 8, 'acier', 8)
e = helix[-1]; xr = C.x+R+24
V.tube(coudes([e, (xr, C.y, 385), (xr, C.y, 222), (xr-12, C.y, 140), (xr-12, C.y, 64)], 10), 4.2, 'cuivre', 8, bouts=True)
for z in (222,):
    V.barreau((xr, C.y, z), (pied(1, 222).x, C.y, z), 6, 3, 'fer_noir')
V.rev([(5, 30), (15, 34), (15, 62), (6, 68)], (xr-12, C.y, 0), UZ, 'fonte', 10)
V.boite(xr-26, xr+2, C.y-14, C.y+14, 0, 6, 'pierre', '-z'); V.cyl((xr-12, C.y, 6), (xr-12, C.y, 32), 3.4, 'fer_noir', 8)
V.tube(coudes([(xr-12, C.y-14, 48), (xr-12, C.y-30, 48), (xr-12, C.y-30, 10)], 6), 2.4, 'cuivre', 6, bouts=True)
V.col(xr-28, xr+4, C.y-16, C.y+16, 0, 70); V.fin()
vanne((xr-12, C.y, 108), (0, 0, 1), (.2, -1, 0), 4.2, 'Vanne_purge')
vapeur((xr-12, C.y-31, 9), (0, -.6, -.2), debit=.6, taille=.14, vitesse=.8, rythme=.12)
ancre('interaction', (xr-12, C.y-40, 108), (0, 1, 0), action='purger_vapeur')

# ================= 9. trop-plein gelé =================
W = Lot('Trop_plein'); aT = 38.0; u = radial(aT)
pts = [P(aT, R-2, 516), P(aT, R+22, 516), P(aT, R+28, 500), P(aT, R+28, 356), P(aT, R+33, 344)]
W.tube(coudes(pts, 8), 6.5, 'zinc', 9, bouts=False)
for z in (516, 420): W.boite(-3, 3, -3, 26 if z == 420 else 5, -4, 4, 'fer_noir', T=base3(P(aT, R+1, z-(0 if z == 420 else 0)), UZ.cross(u), UZ)@Matrix.Rotation(math.pi, 4, 'Z'))
W.rev([(8, 0), (8, 6)], P(aT, R+33, 341), UZ, 'fer_noir', 9)
# coulée de glace : manchon le long de la descente, glaçons, mamelon au sol
W.rev([(6.6, 338), (12, 346), (8.5, 362), (11.5, 381), (8, 396), (10, 424), (7.4, 440), (8.6, 462), (6.6, 486)], P(aT, R+28, 0), UZ, ('porcelaine', .1), 7, False)
for i in range(7):
    p = P(aT+g.uniform(-2.6, 2.6), R+33+g.uniform(-7, 7), 342); h = g.uniform(18, 130 if i % 3 == 0 else 50); W.rev([(.3, -h), (g.uniform(2.4, 4.4), -h*.35), (5.0, 0)], p, UZ, ('porcelaine', .2) if i % 3 else 'verre', 6, False)
for i, a in enumerate((-90, 0, 100)): 
    pa = P(aT, R+33, 0)+V3((math.cos(math.radians(a))*9, math.sin(math.radians(a))*9, 0)); W.rev([(12-i, 0), (9-i*.8, 5), (3, 11), (.4, 16-i)], pa, UZ, 'verre' if i % 2 else ('porcelaine', .3), 7, False)
# glaçons à l'égout
for a in np.arange(-150, 200, 27.3):
    if -100 < a < 10: continue
    h = g.uniform(5, 24); W.rev([(.2, -h), (2.0, 0)], P(a, R+11, Z1+2), UZ, ('porcelaine', .3), 4, False)
W.fin()
vapeur(tuple(P(aT, R+33, 326)), (0, 0, -1), debit=.3, taille=.03, vitesse=.2, genre='goutte', rythme=.5)
# ================= 10. colonne montante d'eau, à l'arrière =================
U = Lot('Colonne_eau'); yb = 204.0
U.tube(coudes([(62, yb, 0), (62, yb, 566), (62, 158, 592), (52, 100, 580)], 14), 7.0, 'fer_noir', 9, bouts=True)
U.tube([(62, yb, 130), (62, yb, 262)], 10.5, 'laine_laitier', 10, bouts=True)
for z in (132, 196, 260): U.cyl((62, yb, z-1.5), (62, yb, z+1.5), 11.4, 'acier', 10)
for z in (7, 90, 300, 440): U.cyl((62, yb, z-3), (62, yb, z+3), 11, 'fonte', 10)
for z, x, y in ((300, 62, C.y+R), (440, 62, C.y+R-2), (222, pied(2, 222).x, pied(2, 222).y)):
    U.barreau((62, yb, z), (x, y, z), 5, 4, 'fer_noir')
U.col(52, 72, yb-10, yb+10, 0, 300); U.fin()
vanne((62, yb, 112), (0, 0, 1), (0, 1, 0), 7.0, 'Vanne_eau')
ancre('interaction', (62, yb+36, 112), (0, -1, 0), action='manoeuvrer_vanne')
depot(40, 90, yb-20, yb+6, 0, 2.0, 'cendre', 5)

# ================= 11. lampe, plaques =================
Lp = Lot('Lanterne'); lx, ly = xE+44, yE+2
Lp.barreau((xE+22, yE, 252), (lx, ly, 252), 3, 3, 'fer_noir'); Lp.cyl((lx, ly, 240), (lx, ly, 253), 1.0, 'fer_noir', 5, False)
Lp.rev([(10, 237), (3, 243)], (lx, ly, 0), UZ, 'peinture_verte', 6); Lp.rev([(6.5, 221), (7.5, 230), (6.5, 237.5)], (lx, ly, 0), UZ, 'verre_ambre', 6, False); Lp.rev([(1.0, 221), (3.2, 228), (2.2, 238)], (lx, ly, 0), UZ, 'lampe', 5)
Lp.rev([(3, 218), (8, 221.5)], (lx, ly, 0), UZ, 'laiton', 6)
for t in (0, 2.1, 4.2): Lp.cyl((lx+7.6*math.cos(t), ly+7.6*math.sin(t), 220), (lx+7.6*math.cos(t), ly+7.6*math.sin(t), 239), .6, 'fer_noir', 4, False)
Lp.fin(); lampe((lx, ly-9, 228), puissance=70, portee=7.0)
plaque_id(tuple(P(-116, R+2.0, 360)), tuple(radial(-116)), [('7-236', 9.0)], 38, 18)

# cuve : collision en deux boîtes croisées
boite_col((C.x, C.y, 420), (R*1.84, R*1.84, 240)); boite_col((C.x, C.y, 420), (R*1.84, R*1.84, 240), Matrix.Translation((C.x, C.y, 0))@Matrix.Rotation(math.pi/4, 4, 'Z')@Matrix.Translation((-C.x, -C.y, 0)))
exporter(dict(titre='Citerne de toiture', resume='Citerne rivetée de 12 700 litres, réchauffée par sa chaudière, jauge à flotteur et trop-plein gelé', fiche='docs/ville/architecture/toits-et-cheminees.md'), taille=(420, 420, 700))
