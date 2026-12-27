"""Tuyaux de Veine et brides en attente de pose : neuf pièces couchées sur deux traverses, une chaîne, des brides enfilées sur broche.
Veine de maille (alésage 150, ENE-VAP-VEIN) ; brides à huit trous. La pile ne produit rien : la chaîne et son tendeur la tiennent,
les coins arrêtent le rang du bas, les lisses séparent les rangs, les tapes empêchent la suie d'entrer, l'étiquette dit à qui c'est.
Entretien : les poseurs de la visite du cinquième jour. Avant (-Y) : la rue. Les tubes courent selon X."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter; import bmesh
from archi import Lot
demarrer('tuyaux_empiles', 'objet')

R, RI, RF = 8.4, 7.2, 14.5                      # tube 168 mm, alésage, bride
RP = R*math.cos(math.pi/12)                    # demi-plat du tube à douze pans, un pan face à la rue
Z1 = 10+RP; Z2 = Z1+2*RP+4.6; Z3 = Z2+2*RP+4.6     # axes des trois rangs
XT = (-124.0, 62.0)                             # traverses
XC = -96.0                                      # plan de la chaîne
N = 12

def tete(L, p, n, r=.9, mat='acier'):
    """tête de vis carrée (K-M05), 10 triangles"""
    A = repere(p, n, (p[0]*.7+p[2]*1.3) % 1.5); c = ((1, 1), (-1, 1), (-1, -1), (1, -1))
    L.add(mat, [A@V3((x*q, y*q, h)) for q, h in ((r*.85, -.15), (r*.72, r*.9)) for x, y in c], [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)]+[(4, 5, 6, 7)])
def disque(L, c, d, r, mat, n=6, h=0.0):
    A = repere(V3(c)+V3(d).normalized()*h, d); L.add(mat, [A@V3((r*math.cos(t), r*math.sin(t), 0)) for t in np.arange(n)*2*math.pi/n], [tuple(range(n))])
def grave(txt, Mx, h, mat='encre'):
    o = texte(txt, Mx, h, mat); o.data.extrude = 0; o.data.fill_mode = 'FRONT'; o.data.resolution_u = 1; return o
def fondre(piece, gravures):
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); mats = list(piece.data.materials); bm = bmesh.new(); bm.from_mesh(piece.data)
    for t in gravures:
        me = bpy.data.meshes.new_from_object(t.evaluated_get(dg), depsgraph=dg); me.transform(piece.matrix_world.inverted()@t.matrix_world); m = t.data.materials[0]
        if m not in mats: mats.append(m); piece.data.materials.append(m)
        for f in me.polygons: f.material_index = mats.index(m)
        bm.from_mesh(me); bpy.data.meshes.remove(me); bpy.data.objects.remove(t)
    bm.to_mesh(piece.data); bm.free()
def face_x(x, y, z, s):
    """repère de gravure sur une face verticale de normale s.X"""
    return Matrix.Translation((x, y, z))@Matrix.Rotation(s*math.pi/2, 4, 'Z')@Matrix.Rotation(math.pi/2, 4, 'X')
def face_av(x, y, z): return Matrix.Translation((x, y, z))@Matrix.Rotation(math.pi/2, 4, 'X')

B = Lot('Tubes'); F = Lot('Brides'); S = Lot('Seams'); T = Lot('Tapes')
def bride_(c, d, mat='fonte', trous=True, a0=0.0, manque=None):
    """bride posée en c (face arrière), face de joint vers d : couronne, face surélevée, huit trous, âme noire"""
    d = V3(d).normalized(); c = V3(c)
    F.rev([(R-.2, 0), (RF, 0), (RF, 3.1), (RI, 3.5)], c, d, mat, 10, False)
    disque(F, c, d, RI+.05, 'trou', 10, 3.52)
    A = repere(c, d)
    for k in range(8):
        a = a0+k*math.pi/4; p = A@V3((11.7*math.cos(a), 11.7*math.sin(a), 0))
        disque(F, p, d, 1.7, 'trou', 4, 3.33)
def virole(x0, x1, y, z, mat, r=R):
    V = [(x, y-r*math.cos((k+.5)*math.pi/6), z+r*math.sin((k+.5)*math.pi/6)) for x in (x0, x1) for k in range(12)]
    B.add(mat, V, [(i, 12+i, 12+(i+1) % 12, (i+1) % 12) for i in range(12)])
def tube(x0, x1, y, z, mat, seam=55.0, tapes=(), rouge=None, m0='fonte', m1='fonte'):
    """tube rivé de x0 à x1 (faces de brides), couture à l'angle seam au-dessus de la face avant"""
    virole(x0+3, x1-3, y, z, mat)
    for xe, s, mm in ((x0+3.4, -1, m0), (x1-3.4, 1, m1)):
        bride_((xe, y, z), UX*s, mm, a0=(y*.13+z*.07) % .8)
    a = math.radians(seam); nv = V3((0, -math.cos(a), math.sin(a))); c = V3((0, y, z))+nv*R
    S.barreau(c+UX*(x0+6)+nv*.1, c+UX*(x1-6)+nv*.1, 2.6, .35, mat, nv, bouts=False)
    S.rivets([c+UX*float(x)+nv*.3 for x in (np.arange(x0+12, x1-10, 15.0) if y < 40 else [])], nv, .75, 'tole_rouillee' if mat != 'tole_rouillee' else 'acier', fin=True)
    for s in tapes:                                                                          # tape vissée contre la suie
        xe = x0+1.0 if s < 0 else x1-1.0
        T.rev([(RI+2.4, 0), (RI+1.8, 1.7)], (xe, y, z), UX*s, 'tole_rouillee' if s < 0 else 'tole', 10)
        for dy in (-1, 1): tete(T, (xe+s*1.7, y+dy*5.8, z+dy*2.0), UX*s, 1.1, 'acier' if dy < 0 else 'laiton_mat')
    if rouge is not None: virole(rouge, rouge+11, y, z, 'peinture_rouge', R+.35)          # bague de lot peinte au pinceau

# rang du bas : quatre
tube(-200, 130, -45, Z1, 'fer_noir', 62, rouge=-160, m0='acier', m1='acier')
tube(-196, 127, -15, Z1, 'acier', 80, tapes=(-1,))
tube(-199, 131, 15, Z1, 'tole_rouillee', 70)
tube(-197, 128, 45, Z1, 'acier', 100, tapes=(1,), rouge=96)
# rang du milieu : trois, décalés pour que les brides ne se touchent pas
tube(-184, 142, -30, Z2, 'tole_rouillee', 40, tapes=(1,), rouge=100, m0='acier', m1='acier')
tube(-182, 139, 0, Z2, 'acier', 90)
tube(-185, 141, 30, Z2, 'fer_noir', 110, tapes=(-1,))
# rang du haut : un tube droit et un coude dont le bout monte
tube(-192, 134, -15, Z3, 'acier', 58, tapes=(-1,), rouge=-168, m0='acier')
XA, XB_, RC = -130.0, 82.0, 20.0
bride_((XA+3.4, 15, Z3), -UX, 'fonte')
arc = [V3((XB_+RC*math.sin(a), 15, Z3+RC*(1-math.cos(a)))) for a in np.radians((0, 18, 36, 54, 72, 90))]
haut = V3((XB_+RC, 15, Z3+RC+4.5))
B.tube([V3((XA+3, 15, Z3))]+arc+[haut], R, 'fer_noir', N)
bride_(haut, UZ, 'fonte', a0=.2)
nv = V3((0, -math.cos(1.0), math.sin(1.0)))
S.rivets([V3((float(x), 15, Z3))+nv*R for x in np.arange(XA+12, XB_-4, 16.0)], nv, .75, 'tole_rouillee', fin=True)
# manchette boulonnée sur le tube rouillé : un trou rebouché avant la repose
B.rev([(R+.3, 0), (R+.9, 1), (R+.9, 17), (R+.3, 18)], (30, 15, Z1), UX, 'zinc', N, False)
TUBES = B.fin(); S.fin(); T.fin(); F.fin()

# ------------------------------------------------ traverses, lisses, coins
C = Lot('Traverses')
for k, x in enumerate(XT):
    C.boite(x-7, x+7, -65, 65, 0, 1.8, 'fonte', '-z'); C.boite(x-1.6, x+1.6, -64, 64, 1.6, 8.4, 'fonte'); C.boite(x-6, x+6, -65, 65, 8.2, 10.1, 'fonte')
    for y in (-30, 0, 30): C.boite(x-5.5, x+5.5, y-.7, y+.7, 1.6, 8.4, 'fonte', '-z+z')     # raidisseurs
    for s in (-1, 1):
        # coin de calage, vissé : il tient le tube de rive
        T_ = Matrix.Translation((x-4.5, 0, 0))@Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
        pr = [(48.3, 10), (64, 10), (64, 12.4), (57.2, 17.6), (54.2, 17.0)]
        C.prisme([(s*y, z) for y, z in pr][::s], 9, 'laiton_mat' if (k, s) == (1, -1) else 'tole_rouillee', T_, True)
        tete(C, (x, s*60.5, 15.0), (0, s*.6, .8), 1.35, 'acier' if (k, s) != (0, -1) else 'laiton_mat')
    for zt, yl in ((Z1+R, 57), (Z2+R, 42)):
        C.boite(x-4, x+4, -yl, yl, zt-.15, zt+4.75, 'fer_noir')
        for s in (-1, 1): C.boite(x-4, x+4, s*yl-2.6 if s > 0 else s*yl, s*yl if s > 0 else s*yl+2.6, zt+4.6, zt+8.6, 'tole_rouillee', '-z')   # talon plié
for y in (-24, 28):                              # deux longrines : toute la livraison se traîne d'un bloc au crochet
    C.boite(XT[0], 196, y-3, y+3, 0, 1.2, 'fer_noir', '-z')
C.fin()

# ------------------------------------------------ la chaîne par-dessus, tendue au levier
def enveloppe():
    P = [(-62.5, 10.5), (62.5, 10.5)]
    for y, z in [(-45, Z1), (45, Z1), (-30, Z2), (30, Z2), (-15, Z3), (15, Z3)]:
        P += [(y+(R+.75)*math.cos(t), z+(R+.75)*math.sin(t)) for t in np.linspace(0, math.pi, 7)]
    P.sort(); H = []
    for p in P:
        while len(H) > 1 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0]) >= 0: H.pop()
        H.append(p)
    return [V3((XC, y, z)) for y, z in H]
E = enveloppe()
L_ = np.r_[0, np.cumsum([(b-a).length for a, b in zip(E, E[1:])])]
def sur(s):
    i = min(max(int(np.searchsorted(L_, s, 'right'))-1, 0), len(E)-2); a, b = E[i], E[i+1]; return a.lerp(b, (s-L_[i])/(L_[i+1]-L_[i])), (b-a).normalized()
K = Lot('Chaine')
TD = (9.0, 27.0)                                # place du tendeur, sur le pan avant
s = 1.5; i = 0
while s < L_[-1]-1:
    if not TD[0] < s < TD[1]:
        p, t = sur(s); u = UX if i % 2 else UX.cross(t).normalized()
        K.tube([p+t*(3.7*a)+u*(2.1*b) for a, b in ((-1, 0), (0, 1), (1, 0), (0, -1))], .8, 'acier' if i % 9 else 'tole_rouillee', 3, ferme=True)
    s += 5.6; i += 1
p0, t0 = sur(TD[0]-.5); p1, t1 = sur(TD[1]+.5); d = (p1-p0).normalized(); m = p0.lerp(p1, .5)
K.cyl(p0, p0+d*5, 1.0, 'acier_poli', 5); K.cyl(p1, p1-d*5, 1.0, 'acier_poli', 5)
for sx in (-1, 1): K.barreau(p0+d*3.6+UX*sx*2.2, p1-d*3.6+UX*sx*2.2, 1.3, 1.6, 'bronze', UX)
for q in (p0+d*4, p1-d*4): K.boite(q.x-3, q.x+3, q.y-1.5, q.y+1.5, q.z-1.3, q.z+1.3, 'bronze')
n = V3((0, -d.z, d.y)).normalized(); n = -n if n.y > 0 else n
K.cyl(m-UX*3, m+UX*3, .9, 'fer_noir', 5); K.cyl(m, m+n*2-UX*10-d*3, .85, 'acier_poli', 5)     # la broche qui a servi à le serrer, restée dedans
for y in (-62.5, 62.5):                          # étriers d'ancrage sur les bouts : la chaîne part d'une plaque vissée
    x = XC
    K.boite(XT[0]-1, XC+3, y-2.2, y+2.2, 8.6, 10.4, 'fer_noir')
    K.tube([(x-2.6, y, 10), (x-1.8, y, 13.2), (x+1.8, y, 13.2), (x+2.6, y, 10)], .9, 'fer_noir', 5)
    tete(K, (XT[0]+3, y, 10.4), UZ, 1.1)
K.fin()
# tôle lustrée sous la chaîne : chaque pose la fait riper au même endroit
U = Lot('Lustre')
for y, z in ((-15, Z3), (15, Z3), (-30, Z2), (-45, Z1)):
    for a in (XC-3.4, XC+1.4): U.add('acier_poli', [(x, y-(R+.12)*math.cos(k*math.pi/6), z+(R+.12)*math.sin(k*math.pi/6)) for x in (a, a+1.6) for k in range(7)], [(i, 7+i, 8+i, i+1) for i in range(6)])
U.fin()

# ------------------------------------------------ brides sur broche, comptées et cadenassées
XS, YS = 178.0, -24.0
Q = Lot('Broche')
Q.boite(XS-18, XS+18, YS-18, YS+18, 0, 2.2, 'fonte', '-z')
for sx in (-1, 1):
    for sy in (-1, 1): tete(Q, (XS+sx*16, YS+sy*16, 2.2), UZ, 1.2, 'acier' if sx*sy > 0 else 'tole_rouillee')
Q.cyl((XS, YS, 2), (XS, YS, 66), 2.4, 'acier', 8)
z = 2.0
for k in range(11):
    ang = k*.55+.2; dx, dy = .9*math.sin(k*2.4), .9*math.cos(k*1.7); c = V3((XS+dx, YS+dy, z))
    mat = 'tole_rouillee' if k == 6 else ('acier' if k in (3, 9) else 'fonte')
    Q.rev([(RF, 0), (RF, 3.8), (RI-4.0, 4.3)], c, UZ, mat, 10, False)
    for j in range(8 if k == 10 else 0):
        a = ang+j*math.pi/4; disque(Q, c+V3((11.7*math.cos(a), 11.7*math.sin(a), 4.2)), UZ, 1.5, 'trou', 4)
    z += 4.7
Q.boite(XS-9, XS+9, YS-3, YS+3, z, z+2.4, 'fer_noir')                                        # barrette d'arrêt
Q.cyl((XS, YS, z+2.4), (XS, YS, z+5), 1.5, 'acier', 6)
Q.tube([(XS, YS, z+4.6), (XS-3.2, YS, z+7.4), (XS, YS, z+10.6), (XS+3.2, YS, z+7.4)], .9, 'acier_poli', 6, ferme=True)   # œil de levage
Q.boite(XS+4.6, XS+10, YS-3.6, YS-1.4, z-3.4, z+2.2, 'laiton')                               # cadenas
Q.tube([(XS+5.8, YS-2.5, z+2), (XS+5.8, YS-2.5, z+4.6), (XS+8.8, YS-2.5, z+4.6), (XS+8.8, YS-2.5, z+2)], .45, 'acier', 4)
disque(Q, (XS+7.3, YS-3.6, z-.8), -UY, .8, 'trou')
# trois brides encore à plat derrière, et une au rebut, debout contre la pile
for k in range(3):
    c = V3((174+2.5*k, 28-1.5*k, 1.0+k*4.1)); Q.rev([(RI, 0), (RF, 0), (RF, 3.7), (RI, 4.3), (RI, 0)], c, UZ, 'fonte' if k != 2 else 'acier', 10, False)
    for j in range(8): a = k*.4+j*math.pi/4; disque(Q, c+V3((11.7*math.cos(a), 11.7*math.sin(a), 4.34)), UZ, 1.5, 'trou', 4)
Q.fin()
W = Lot('Rebut')
d = V3((1, 0, .28)).normalized(); c = V3((136.2, 31, RF*.962+1.6))
W.rev([(RI, -1.8), (RF, -1.8), (RF, 1.6), (RI+1.5, 2.0), (RI, 1.6), (RI, -1.8)], c, d, 'tole_rouillee', N, False)
up = V3((-d.z, 0, d.x))
for a in (math.pi/4, -math.pi/4):
    v = UY*math.cos(a)+up*math.sin(a); W.barreau(c+d*2.15-v*13.6, c+d*2.15+v*13.6, 2.2, .3, 'peinture_rouge', d)
W.fin()
# une tape tombée, qu'on n'a pas revissée
P = Lot('Tombee')
P.rev([(RI+2.4, 0), (RI+1.8, .9)], (146, -24, 1.6), (.05, -.05, 1), 'tole', 10)
for dx in (-5.8, 5.8): P.cyl((146+dx, -24, 1.9), (146+dx, -24, 2.9), 1.0, 'trou', 5)
P.fin()

# ------------------------------------------------ l'étiquette de chantier, pendue à la chaîne par deux fils
p, t = sur(31.0); yE = -62.0; zE = 24.0
G = Lot('Etiquette')
G.boite(XC+1, XC+41, yE, yE+.7, zE-13, zE+12, 'peinture_creme')
for z0, z1 in ((zE-13, zE-11.4), (zE+10.4, zE+12)): G.boite(XC+1, XC+41, yE-.2, yE+.1, z0, z1, 'peinture_rouge', '+y')
for x, q in ((XC+3.5, 31.0), (XC+38.5, 40.0)):
    pc, _ = sur(q); G.tube([(x, yE-.3, zE+9), (x, yE-.5, zE+13), (XC, pc.y, pc.z)], .35, 'cuivre', 4)
et = G.fin()
pl = [o for o in et if o.name.endswith('peinture_creme')][0]
fondre(pl, [grave(tx, face_av(XC+21, yE-.05, zE+z), h, m) for tx, z, h, m in (('VEINE 4-17', 5.8, 6.0, 'encre'), ('POSE AU 5e JOUR', -.4, 3.8, 'encre'), ('BRIDE MANQUANTE :', -5.0, 3.0, 'encre_rouge'), ('AU LIVRET', -8.9, 3.6, 'encre_rouge'))])
# marques au pochoir, à la craie de lait de chaux
peint = []
for tx, x, y, z in (('4-17 / 3', -38, -45, Z1), ('4-17 / 5', 30, -30, Z2), ('4-17 / 8', -20, -15, Z3)):
    peint.append(grave(tx, face_av(x, y-RP-.05, z), 4.2, 'email_blanc'))
grave('12', face_x(-199.86, -45, Z1-12.0, -1), 2.6, 'email_blanc')
fondre(TUBES[0], peint)
# poinçon de la Fonderie sur le chant d'une bride d'about, face à la rue
H = Lot('Poincon')
for x, y, z in ((-198.0, -45, Z1),):
    H.cyl((x, y-RF-.25, z), (x, y-RF+1.0, z), 1.3, 'laiton', 8)
H.fin()
yP = YS-13.85
I = Lot('Plaque'); I.boite(XS-7.5, XS+7.5, yP, yP+.7, 20.6, 26.6, 'laiton_mat')
for sx in (-1, 1): tete(I, (XS+sx*6.4, yP, 23.6), -UY, .5)
pi_ = [o for o in I.fin() if o.name.endswith('laiton_mat')][0]
fondre(pi_, [grave(t_, face_av(XS, yP-.04, z_), 2.0, 'encre') for t_, z_ in (('12 BRIDES', 25.0), ('COMPTÉES', 22.2))])
boite_col((-34, 0, 40), (334, 130, 80)); boite_col((XS, YS, 30), (36, 36, 60)); boite_col((172, 28, 14), (54, 30, 28))
ancre('interaction', (XC+21, yE-2, zE), (0, -1, 0), action='lire_etiquette')
exporter(dict(titre='Tuyaux empilés', resume="Neuf longueurs de Veine et leurs brides, enchaînées, en attente de la visite du cinquième jour.", fiche='docs/energie/reseau-vapeur/veines-et-capillaires.md'), taille=(400, 130, 90))
