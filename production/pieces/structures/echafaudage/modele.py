"""Échafaudage de chantier, rue des Cornues : tubes et colliers, trois levées, planchers de tôle, échelles,
bâche d'amiante goudronnée, treuil à vapeur à engrenages, potence à seau, anémomètre de vent.
Repère : dos au mur en y = 0, face à la rue (-Y), x = -360 à 360.
Énergie : vapeur piquée au mur -> moteur réversible à disque -> pignon 14 dents -> roue 40 -> tambour -> câble ->
poulie de tête -> seau qui monte et descend sur son câble-guide. Échappement au-dessus du premier plancher."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import anime; from export import exporter
demarrer('echafaudage', 'structure')
RG = np.random.default_rng(417)
XP = [-340, -170, 10, 175, 340]                      # files de montants, pas inégal
YI, YE = -13, -119                                   # rang intérieur (au mur), rang extérieur
NIV = [260, 520, 780]                                # dessus des planchers
RT = 2.4

# ---------------------------------------------------------------- tubes, colliers, pieds
T = Lot('Tubes'); C = Lot('Colliers'); S = Lot('Pieds')
def tube(a, b, mat='acier', r=RT): T.cyl(a, b, r, mat, 6, False)
def collier(p, d=(0, 0, 1), n=(0, -1, 0), mat='fonte'):
    p, d, n = V3(p), V3(d).normalized(), V3(n).normalized()
    C.cyl(p-d*2.8, p+d*2.8, RT+1.2, mat, 5, False)
    A = base3(p+n*(RT+1.2), d.orthogonal() if abs(d.dot(n)) > .9 else d, n)
    if RG.random() < (.75 if n.y < -.5 else .4): C.boite(-1.9, 1.9, -1.5, 1.5, -1.2, 2.4, 'laiton_mat' if RG.random() > .8 else 'fonte', '-z', T=A)

HAUT = {(-340, YI): 1000, (-340, YE): 922, (-170, YI): 1000, (-170, YE): 1010, (10, YI): 985, (10, YE): 915,
        (175, YI): 898, (175, YE): 1076, (340, YI): 884, (340, YE): 892}
for (x, y), h in HAUT.items():
    tube((x, y, 10), (x, y, h), 'acier' if (x, y) != (10, YE) else 'tole_rouillee')
    for z in (398, 792):                             # manchons d'emboîtement et broche
        if z < h-40: C.cyl((x, y, z-9), (x, y, z+9), RT+.7, 'tole', 8); C.boite(x-RT-2, x+RT+2, y-.7, y+.7, z+3, z+4.4, 'fer_noir')
    C.cyl((x, y, h-.5), (x, y, h+2), RT+.3, 'fer_noir', 8)
    T.col(x-RT, x+RT, y-RT, y+RT, 0, h)
# pieds à vérin sur platines et cales : le pavé n'est pas droit
for i, (x, y) in enumerate(HAUT):
    zc = [0, 2.5, 0, 4, 0, 0, 3, 0, 1.5, 0][i]
    if zc: S.boite(x-13, x+11, y-10, y+12, 0, zc, 'tole_rouillee' if i != 3 else 'brique', '-z', T=None)
    S.boite(x-8, x+8, y-8, y+8, zc, zc+1.6, 'fer_noir', '-z' if not zc else '')
    S.cyl((x, y, zc+1.4), (x, y, 30), 1.6, 'acier_poli', 6)
    S.rev([(5, 0), (4.2, 3.4)], (x, y, 16+i % 3*2), UZ, 'bronze', 6)              # écrou à oreilles

for x0, x1 in ((-353, -172), (-168, 6), (14, 171), (179, 353)):      # semelles de tôle sous les pieds
    for y in (YE, YI): S.boite(x0, x1, y-11, y+(11 if y == YE else 9), 0, .8, 'tole_rouillee', '-z')
# longerons, traverses et colliers à chaque levée
for k, z in enumerate(NIV):
    for y in (YI, YE):
        tube((-346, y, z-10.6), (346, y, z-10.6))
        for x in XP:
            collier((x, y, z-10.6), (0, 0, 1), (0, -1 if y == YE else 1, 0))
    for x in XP:
        tube((x, YE-7, z-5.6), (x, YI+6, z-5.6), 'acier')
        if x in (-340, 340) or k == 0 and x == 10: collier((x, YE, z-5.6), (0, 1, 0), (0, 0, -1))
# garde-corps : deux lisses sur le rang extérieur, abouts, ouverture devant l'échelle de rue
def lisse(a, b, mat='acier'):
    T.cyl(a, b, 2.1, mat, 6, False); T.col(min(a[0], b[0])-2, max(a[0], b[0])+2, min(a[1], b[1])-2, max(a[1], b[1])+2, a[2]-4, a[2]+4)
for k, z in enumerate(NIV):
    for dz in (52, 104):
        for x0, x1 in ((-340, -170), (-170, -107), (-53, 10), (10, 175), (175, 340)):
            if k == 0 and (x0, x1) == (-170, -107) or k == 0 and x0 == -53: pass
            if k != 0 and x0 == -170: x1 = 10
            elif k != 0 and x0 in (-53,): continue
            if k == 2 and x0 == 175 and dz == 104: continue
            lisse((x0, YE, z+dz), (x1, YE, z+dz), 'acier' if (k+x0) % 3 else 'tole_rouillee')
            for x in (x0, x1):
                if x in XP and x == x1 and (k == 0 or abs(x) == 340): collier((x, YE, z+dz), (0, 0, 1), (0, -1, 0))
        for x in (-340, 340): lisse((x, YE, z+dz), (x, YI, z+dz)); collier((x, YI, z+dz), (0, 0, 1), (1 if x > 0 else -1, 0, 0))
    for x in (-107, -53):
        if k == 0: tube((x, YE, z-10), (x, YE, z+108), 'laiton_mat', 2.1); collier((x, YE, z-10.6), (1, 0, 0), (0, -1, 0))
# contreventements en croix (rang extérieur, hauts) et diagonales du mur
def diag(a, b, mat='acier'):
    T.cyl(a, b, 2.0, mat, 6, False); d = (V3(b)-V3(a)).normalized()
    for p in (V3(a), V3(b)): collier(p+d*6 if p == V3(a) else p-d*6, d, (0, -1, 0))
for a, b in (((-340, 262), (-170, 508)), ((10, 270), (175, 510)), ((175, 510), (340, 270)), ((340, 530), (175, 765)), ((-170, 530), (10, 765))):
    diag((a[0], YE-4.5, a[1]), (b[0], YE-4.5, b[1]), 'acier' if a[0] != 175 else 'tole_rouillee')
diag((-340, YI+4.5, 20), (-170, YI+4.5, 245)); diag((175, YI+4.5, 245), (340, YI+4.5, 20), 'tole_rouillee')
# amarrages au mur : tube, platine et deux tiges
for x, z in ((-340, 400), (10, 396), (340, 410), (-170, 705), (175, 660), (-340, 885)):
    tube((x+5, YI-3, z), (x+5, 0, z), 'peinture_rouge', 2.0); collier((x+2, YI, z), (0, 0, 1), (1, 0, 0))
    S.boite(x-3, x+13, -1.6, 0, z-8, z+8, 'fonte'); [S.boulon((x+5+s*5.5, -1.6, z+s*5), (0, -1, 0), 1.3) for s in (-1, 1)]
# réparation : tube tordu doublé d'un éclissage ligaturé
tube((15, YE, 45), (15, YE, 225), 'tole_rouillee', 2.0)
for z in (55, 135, 214):
    for q in range(2): C.cyl((12.6, YE, z+q*4), (12.6, YE, z+q*4+2.4), 6.0, 'mailles', 6, False)
T.fin(); C.fin(); S.fin()

# ---------------------------------------------------------------- planchers de tôle, plinthes, trappes
D = Lot('Planchers')
TRAPPES = {0: (30, 140, -78, -14), 1: (-150, -40, -78, -14), 2: None}
def tole_plancher(x0, x1, y0, y1, z, mat, pente=0.):
    D.boite(x0, x1, y0, y1, z-3.2, z, mat)
    D.boite(x0+4, x1-4, (y0+y1)/2-1.5, (y0+y1)/2+1.5, z-7.5, z-3, 'tole', '+z-x+x')          # nervure repliée
    for x, y in (((x0+3, y0+7),) if (y0 < -100 or z < 300) else ()): D.boite(x-3.4, x+3.4, y-2.4, y+2.4, z, z+1.2, 'fer_noir', '-z')  # crochets d'accrochage
MATS = ['plaque_sol', 'plaque_sol', 'tole', 'plaque_sol', 'tole_rouillee', 'tole']
for k, z in enumerate(NIV):
    for b, (x0, x1) in enumerate(zip(XP, XP[1:])):
        for j, (y0, y1) in enumerate(((-113, -81), (-79.5, -47.5), (-46, -12))):
            if (k, b, j) in ((2, 2, 0), (2, 2, 1), (2, 2, 2)): continue                      # travée pas encore posée
            tr = TRAPPES.get(k); m = MATS[(b*3+j+k*5) % 6]
            if (k, b, j) == (1, 3, 1): m = 'zinc'                                           # tôle neuve, rapportée
            seg_ = [(x0+1.5, x1-1.5)]
            if tr and y1 > tr[2] and y0 < tr[3] and x1 > tr[0] and x0 < tr[1]:
                seg_ = [(a, c) for a, c in ((x0+1.5, tr[0]), (tr[1], x1-1.5)) if c-a > 12]
            for a, c in seg_: tole_plancher(a, c, y0, y1, z, m)
    tr = TRAPPES.get(k)
    if tr:                                                                                   # trappe relevée, cadre laiton
        for y in (tr[2]-2, tr[3]): D.boite(tr[0], tr[1], y, y+2, z-1, z+1.6, 'laiton_mat')
        D.boite(tr[1], tr[1]+2.5, tr[2], tr[3], z, z+60, 'tole', '')
        for q in (14, 30, 46): D.boite(tr[1]-.8, tr[1]+2.5, tr[2]+4, tr[3]-4, z+q, z+q+2.5, 'fer_noir')
        D.cyl((tr[1]+1, tr[2]+16, z+54), (tr[1]-5, tr[2]+16, z+54), 1.3, 'laiton', 6)
# rapiéçage visible sous le premier plancher
D.boite(-300, -250, -105, -60, 252, 256.9, 'cuivre'); D.rivets([(-300+x, y, 252) for x in (6, 44) for y in (-99, -66)], (0, 0, -1), 1.3)
# plinthes : chants peints, une manque, une a glissé
for k, z in enumerate(NIV):
    for b, (x0, x1) in enumerate(zip(XP, XP[1:])):
        if (k, b) in ((1, 1), (2, 2)): continue
        m = ('peinture_creme', 'tole', 'peinture_rouge', 'peinture_creme')[(b+k*2) % 4]
        dz = -3 if (k, b) == (0, 3) else 0
        D.boite(x0+1, x1-1, YE+2.0, YE+4.4, z-1+dz, z+14+dz, m)
        if m == 'peinture_creme':
            for q in range(3): D.boite(x0+30+q*44, x0+52+q*44, YE+1.6, YE+2.2, z+1+dz, z+12+dz, 'peinture_noire', '+y')
for x in (-340, 340):
    for z in NIV: D.boite(x-1.2, x+1.2, -110, -20, z-1, z+13, 'tole')
for k, z in enumerate(NIV):                                                                  # collisions des planchers
    tr = TRAPPES.get(k); xf = 340
    for x0, x1 in (((-340, 340),) if k < 2 else ((-340, 10), (175, 340))):
        if tr and x0 < tr[0] < x1:
            D.col(x0, tr[0], YE, YI+2, z-8, z); D.col(tr[1], x1, YE, YI+2, z-8, z); D.col(tr[0], tr[1], YE, tr[2], z-8, z)
        else: D.col(x0, x1, YE, YI+2, z-8, z)
# planches en attente sur la travée manquante du haut, liées par un fil
for q in range(5): D.boite(20+q*2, 165-q*3, -100+q*1.5, -68+q*1.5, 781+q*3.6-19, 781+q*3.6-16, 'tole' if q % 2 else 'tole_rouillee')
D.boite(12, 172, -108, -58, 756, 762, 'acier', '')
D.fin()

# ---------------------------------------------------------------- échelles
E = Lot('Echelles')
def echelle_(a, b, larg, axe=(1, 0, 0), crans=30.):
    a, b = V3(a), V3(b); u = V3(axe).normalized(); d = b-a
    for s in (-1, 1): E.barreau(a+u*s*larg/2, b+u*s*larg/2, 3.2, 3.2, 'fer_noir', haut=(0, 1, 0) if abs(d.normalized().y) < .5 else UZ)
    n = int(d.length/crans)
    for i in range(1, n+1):
        p = a+d*(i*crans/d.length); E.cyl(p-u*larg/2, p+u*larg/2, 1.25, 'laiton_mat' if i % 5 == 3 else 'acier', 6, False)
# de la rue : dressée contre la façade extérieure
echelle_((-80, -133, 0), (-80, -124, 370), 40)
for z in (250, 362):
    for x in (-100, -60): E.boite(x-2.6, x+2.6, -130, -118, z-4, z+4, 'fonte')
for x in (-100, -60): E.boite(x-5, x+5, -138, -128, 0, 3, 'fer_noir', '-z')
# intérieures, inclinées, à travers les trappes
echelle_((48, -46, 260), (132, -46, 594), 38, (0, 1, 0)); echelle_((-55, -46, 520), (-138, -46, 854), 38, (0, 1, 0))
E.fin()
for p, n, s in (((-80, -150, 0), (0, 1, 0), 'monter'), ((-80, -90, 260), (0, -1, 0), 'descendre'), ((30, -46, 260), (1, 0, 0), 'monter'), ((160, -46, 520), (-1, 0, 0), 'descendre'), ((-35, -46, 520), (-1, 0, 0), 'monter'), ((-170, -46, 780), (1, 0, 0), 'descendre')):
    ancre('interaction', p, n, action='echelle', sens=s)

# ---------------------------------------------------------------- bâche goudronnée : toit en pente et pan de face qui bat
def toile_(nom, fn, nu, nv, ep=.7, mat='bitume'):
    P = np.array([fn(u, v) for v in np.linspace(0, 1, nv) for u in np.linspace(0, 1, nu)], float)
    Q = P.reshape(nv, nu, 3); du = np.gradient(Q, axis=1); dv = np.gradient(Q, axis=0); N = np.cross(du, dv); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)
    N = N.reshape(-1, 3); V = np.concatenate([P+N*ep/2, P-N*ep/2]); m = nu*nv; F = []
    for j in range(nv-1):
        for i in range(nu-1):
            a = j*nu+i; F.append((a, a+1, a+nu+1, a+nu)); F.append((m+a, m+a+nu, m+a+nu+1, m+a+1))
    bord = [i for i in range(nu)]+[j*nu+nu-1 for j in range(1, nv)]+[(nv-1)*nu+i for i in range(nu-2, -1, -1)]+[j*nu for j in range(nv-2, 0, -1)]
    for a, b in zip(bord, bord[1:]+bord[:1]): F.append((b, a, m+a, m+b))
    return maillage(nom, V, F, mat, lisse=55.)
def pli(x): return 6.4*math.sin(x*.093)+2.8*math.sin(x*.21+1.7)
# toit : du haut des montants du mur vers la rue, ventre d'eau au milieu
def f_toit(u, v):
    x = -352+u*372; y = -2-v*133
    za = 1004; zb = 928+(x+340)*.245
    return (x, y, za+(zb-za)*v - 15*math.sin(math.pi*((u*2) % 1))*math.sin(math.pi*v) + 3*math.sin(u*31)*math.sin(v*5))
toile_('Bache_toit', f_toit, 11, 4)
def bas(x): return (548+70*math.sin((x+346)*.022)**2+9*math.sin(x*.13)) if x < -205 else (690+(x+200)*.42+22*math.sin(x*.08))
def haut(x): return 931+(x+340)*.245-2
def f_face(u, v):
    x = -346+u*138; z = haut(x)+(bas(x)-haut(x))*v
    return (x, -129+pli(x)*v-8*math.sin(math.pi*v)*abs(math.sin(u*math.pi*2)), z)
toile_('Bache_face', f_face, 12, 8)
def f_face2(u, v):
    x = -186+u*100; z = haut(x)+(bas(x)-haut(x))*v
    return (x, -128+pli(x)*v-10*math.sin(math.pi*v)*math.sin(u*math.pi), z)
toile_('Bache_face2', f_face2, 9, 7)
def f_flap(u, v):                                                    # lé déchiré qui bat au vent
    x = -84+u*84; top = haut(x)
    z = top-(top-(668-90*u))*v
    return (x, -129+pli(x)*v-10*v*v*(u+.3), z-14*math.sin(u*math.pi)*v)
o = toile_('Bache_le', f_flap, 8, 9)
o2 = toile_('Bache_piece', lambda u, v: (lambda p: (p[0], p[1]-.8, p[2]))(f_flap(.3+u*.4, .42+v*.16)), 4, 4, .9, 'toile')
toile_('Bache_reprise', lambda u, v: (-300+u*52, -131.5+pli(-300+u*52)*.4-3, 760-v*66+u*8), 4, 3, .6, 'toile')
anime([o, o2], Matrix(), (-42, -128, 1000), (1, 0, 0), 'bat', .19, .028)
def f_cote(u, v):
    y = -4-u*128; top = 1000-72*u-2; z = top+(690-60*math.sin(u*3)-top)*v
    return (-350+pli(y*2.3)*v*.8, y, z)
toile_('Bache_cote', f_cote, 9, 6)
# châssis du toit, oeillets et laçages
B = Lot('Lacage')
for x in (-340, -170, 10): B.cyl((x, YI, 997), (x, YE-12, 925+(x+340)*.245-1), 1.9, 'acier', 6)
B.cyl((-346, YE-11, 923), (16, YE-11, 1012), 1.9, 'acier', 6)
for x in (-336, -274, -214, -180, -96):
    top = haut(x)
    B.tube([(x+2.6*math.cos(a), -131, top-7+2.6*math.sin(a)) for a in np.linspace(0, 2*np.pi, 5)], .7, 'laiton', 3)
    B.tube([(x, -131.5, top-7), (x+3, -134, top), (x+6, -130, top+4)], .6, 'acier', 3)
for x in (-336, -262, -180, -100):                                  # cordeaux du bas vers les montants
    xa = min(XP, key=lambda q: abs(q-x)); z = bas(x)
    B.tube([(x, -131+pli(x), z), ((x+xa)/2, -133, z-34), (xa, YE-3, z-62)], .7, 'acier', 4)
for x, z in ((-300, 760), (-180, 850)):
    B.boite(x-19, x+19, -141.5+pli(x)*.7, -139.6+pli(x)*.7, z-15, z+17, 'bitume') if False else None
for y, z in ((-12, 930), (-120, 860), (-20, 720), (-110, 700)): B.tube([(-350+pli(y*2.3)*.4, y, z), (-340, YI if y > -60 else YE, z-6)], 1.0, 'acier', 4)
B.fin()
vapeur((-200, -137, 600), (0, -.2, -1), .5, .05, .6, genre='goutte', rythme=.6)

# ---------------------------------------------------------------- treuil à vapeur (travée de droite)
DX, DZ, W = 252., 56., .04
MR = repere((DX, -124, DZ), (0, -1, 0))
m, zr, zp = 2., 20, 12
AMP = 200./10.                                                     # rad : course du seau / rayon du tambour
roue_ = roue('Roue_20', m, zr, 3.2, MR, 'laiton', trou=2.4, bras=0)
MP, ph = engrener(MR, m, zr, zp, math.radians(20))
pig = roue('Pignon_12', m, zp, 4.2, MP@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=1.4)
ta = [tour('Tambour', [(0, -52), (15, -52), (15, -49), (10, -48), (10, -8), (15, -7), (15, -4), (3, -3), (3, 4), (0, 4)], MR, 'fonte', 10)]
for q in np.linspace(-40, -16, 4): ta.append(tour('Spire', [(10, q-1.5), (11.3, q), (10, q+1.5)], MR, 'acier', 10))
ta.append(boite('Cle_roue', (0, 6, 3), (3, 8, 2.4), 'acier_poli', .2, MR))
anime([roue_]+ta, MR, (0, 0, 0), (0, 0, 1), 'bat', W, AMP)
man = [pig, boite('Cle_pignon', (0, 0, 2.4), (6, 1.6, 2), 'laiton', .2, MP), barre('Bout_arbre', MP@V3((0, 0, -12)), MP@V3((0, 0, 3.6)), 1.6, 'acier_poli', n=8)]
anime(man, MP, (0, 0, 0), (0, 0, 1), 'bat', W, -AMP*zr/zp)
px, pz = MP.translation.x, MP.translation.z
F = Lot('Treuil')
for y in (-66, -112):                                               # deux flasques sur châssis
    F.prisme([(212, 8), (312, 8), (310, 30), (px+12, pz+14), (px-12, pz+14), (DX+8, DZ+16), (DX-8, DZ+16), (214, 30)], 3, 'peinture_verte', T=base3((0, y, 0), (1, 0, 0), (0, -1, 0)) if False else Matrix(((1, 0, 0, 0), (0, 0, -1, y+1.5), (0, 1, 0, 0), (0, 0, 0, 1))), dos=True)
    for x in (222, 302): F.boulon((x, y-1.5, 18), (0, -1, 0), 1.7)
for x in (216, 306): F.boite(x-6, x+6, -122, -52, 0, 8, 'fonte', '-z'); [F.boulon((x, y, 8), UZ, 1.6) for y in (-118, -58)]
F.cyl((DX, -122, DZ), (DX, -62, DZ), 2.2, 'acier_poli', 8)
for y in (-113.6, -67.6): F.rev([(6, -2.6), (5, 2.6)], (DX, y, DZ), (0, -1, 0), 'bronze', 8)
F.rev([(13, 0), (13, 3), (15, 4), (15, 26), (13, 28), (8, 30), (3, 32)], (px, -110, pz), (0, 1, 0), 'laiton_mat', 12)   # moteur à disque, carter de laiton
for a in range(0, 8, 2): F.boulon((px+13.6*math.cos(a*.785), -106, pz+13.6*math.sin(a*.785)), (0, -1, 0), 1.1)
F.graisseur = None
for p in ((DX, -66, DZ+15), (px, -92, pz+15)): F.rev([(1.2, 0), (1.2, 3), (2.4, 4), (2.4, 7), (.8, 9)], p, UZ, 'laiton', 8)
# levier de marche, secteur cranté et frein
F.prisme([(296+17*math.cos(a), 46+17*math.sin(a)) for a in np.linspace(.4, 2.5, 7)]+[(296+12*math.cos(a), 46+12*math.sin(a)) for a in np.linspace(2.5, .4, 7)], 2, 'acier', T=Matrix(((1, 0, 0, 0), (0, 0, -1, -114), (0, 1, 0, 0), (0, 0, 0, 1))), dos=True)
F.barreau((296, -117, 40), (320, -122, 112), 3, 2, 'acier'); F.cyl((320, -122, 110), (324, -123, 122), 2.4, 'laiton', 8); F.cyl((296, -114, 46), (296, -119, 46), 3, 'bronze', 8)
F.col(208, 318, -130, -50, 0, 80)
F.fin()
# vapeur : piquage au mur, vanne, flexible, échappement
K = Lot('Vapeur')
K.tube(coudes([(322, -1, 190), (322, -22, 190), (322, -22, 112), (312, -30, 100)], 8), 3.4, 'cuivre', 6)
for p, d in (((322, -1.2, 190), (0, -1, 0)), ((322, -22, 176), (0, 0, -1)), ((322, -22, 126), (0, 0, -1))): K.rev([(6, -1.6), (6, 1.6)], p, d, 'fonte', 8)
V = Lot('Vanne'); V.cyl((322, -22, 138), (322, -22, 162), 5.6, 'laiton', 8); V.cyl((322, -22, 150), (322, -40, 150), 2.2, 'laiton', 6)
V.tube([(322+9*math.cos(a), -40, 150+9*math.sin(a)) for a in np.linspace(0, 2*np.pi, 10)], 1.1, 'peinture_rouge', 4)
for a in (0, 2.1, 4.2): V.cyl((322, -40, 150), (322+9*math.cos(a), -40, 150+9*math.sin(a)), .7, 'peinture_rouge', 4, False)
V.fin()
K.tube(lissage([(312, -30, 100), (296, -48, 116), (282, -72, 106), (px, -94, pz+15)], 9), 2.8, 'mailles', 6, bouts=True)
for p in ((312, -30, 100), (px, -93, pz+15.5)): K.rev([(4, -2), (4, 2)], p, (-1, -1, 0), 'laiton', 6)
ancre('prise_vapeur', (322, -8, 190), (0, -1, 0))
K.tube(coudes([(px, -92, pz+8), (px, -40, pz+20), (328, -30, pz+40), (328, -30, 326)], 10), 3.0, 'fonte', 6)
P_ = Lot('Chapeau'); P_.rev([(3, 0), (4.4, 2), (4.4, 5)], (328, -30, 325), UZ, 'fonte', 8); P_.rev([(8, 0), (1, 5)], (328, -30, 336), UZ, 'tole_rouillee', 10); [P_.boite(328+s*3.2-.5, 328+s*3.2+.5, -30.5, -29.5, 328, 337, 'fer_noir') for s in (-1, 1)]
for z in (170, 262): P_.cyl((328, -30, z), (340, -14, z), 1.2, 'fer_noir', 6)
P_.fin()
vapeur((328, -30, 340), (0, -.2, 1), .8, .1, 1.1, genre='vapeur', rythme=.8)
vapeur((300, -46, 114), (-.4, -.6, .5), .25, .05, .7, genre='vapeur')
# manomètre sur le montant de droite
M_ = Lot('Manometre')
M_.rev([(9.4, 0), (10.2, 4), (9, 4.6)], (340, -119.5, 150), (0, -1, 0), 'laiton', 10); M_.rev([(8.6, 0)], (340, -123.2, 150), (0, -1, 0), 'email_blanc', 10)
for k in range(7): a_ = math.radians(225-k*45); M_.boite(340+7*math.cos(a_)-.5, 340+7*math.cos(a_)+.5, -123.5, -123.1, 150+7*math.sin(a_)-.5, 150+7*math.sin(a_)+.5, 'encre_rouge' if k > 4 else 'encre', '+y')
M_.barreau((340, -123.9, 150), (345, -123.9, 154.5), .7, .5, 'encre')
M_.fin()
K.tube([(340, -124, 143), (340, -121, 118), (334, -26, 112), (322, -22, 112)], .8, 'laiton', 4); K.fin()

# ---------------------------------------------------------------- potence, câble, seau qui monte
G = Lot('Potence')
XT, YT, ZT = 298, -134, 1052
for z in (1000, 1052): G.boite(170, 182, YT-3, YE+3, z-4, z+4, 'fonte')                # brides sur le mât
G.barreau((168, YT, 1056), (XT+6, YT, 1056), 6, 7, 'peinture_rouge'); G.barreau((175, YT, 946), (XT-16, YT, 1049), 4, 4, 'fer_noir')
G.boite(172, 178, YT-2, YE, 942, 950, 'fonte')
G.tube([(175, YE, 1072), (XT-4, YT, 1060)], .7, 'acier', 4); G.tube([(175, YE, 1070), (30, -104, 786)], .6, 'acier', 4)
def poulie(x, y, z, r):
    G.rev([(r, -3.4), (r, -1.8), (r-2.4, 0), (r, 1.8), (r, 3.4)], (x, y, z), (0, 1, 0), 'fonte', 14)
    for s in (-1, 1): G.barreau((x, y+s*4.4, z-2), (x, y+s*4.4, z+r+5), 3.4, 1.2, 'fer_noir', haut=(0, 1, 0))
    G.cyl((x, y-6, z), (x, y+6, z), 1.6, 'laiton', 8)
poulie(XT-9, YT, ZT-11, 9); poulie(184, YT, ZT-13, 9)
G.rev([(8, -2.6), (5.6, 0), (8, 2.6)], (190, -130, 74), (0, 1, 0), 'fonte', 12); G.boite(176, 190, -127, -118, 72, 76, 'fonte'); G.cyl((190, -135, 74), (190, -126, 74), 1.4, 'laiton', 6)
G.tube([(DX-6, -112, DZ+9), (192, -130, 82)], .9, 'acier', 5)
G.tube([(184, -130, 76), (175.5, YT, ZT-13)], .9, 'acier', 5)
G.tube([(184, YT, ZT-4), (XT-9, YT, ZT-2)], .9, 'acier', 5)
G.tube([(XT, YT, ZT-11), (XT, YT, 9)], .9, 'acier', 5)                               # brin porteur, tendu à l'ancre du sol
G.boite(XT-9, XT+9, YT-9, YT+9, 0, 6, 'fonte', '-z'); G.cyl((XT, YT, 5), (XT, YT, 12), 2.6, 'laiton', 8)
G.fin()
# seau : construit à mi-course, il glisse le long du brin
ZS, AS = 430., 200.
H = Lot('Seau_leve')
H.rev([(10, 0), (10.8, 2), (13.8, 32), (15, 33), (15, 35), (13, 35), (12.6, 30)], (XT, YT, ZS-62), UZ, 'tole', 10, False)
H.rev([(10.2, 0)], (XT, YT, ZS-61.6), UZ, 'tole', 10)
H.rev([(12.4, 0), (7.4, 6), (.5, 10)], (XT, YT, ZS-36), UZ, 'charbon', 10, False)
H.rev([(11.8, 0), (11.8, 3)], (XT, YT, ZS-50), UZ, 'fer_noir', 10, False)
H.tube([(XT-14.3*math.cos(a), YT, ZS-28+22*math.sin(a)) for a in np.linspace(0, np.pi, 9)], 1.1, 'acier', 5)
H.tube([(XT, YT, ZS-6), (XT, YT, ZS+4)], 2.4, 'fonte', 6, bouts=True)
H.boite(XT-3.4, XT+3.4, YT-3.4, YT+3.4, ZS+3, ZS+15, 'laiton', '')
anime(H.fin(), Matrix(), (XT, YT, ZS), (0, 0, 1), 'glisse', W, AS)

# ---------------------------------------------------------------- goulotte à gravats : tronçons emboîtés pendus à la face, coffre au pied
Q = Lot('Goulotte')
pts = [(-214+14*(i/8)**2+(1.8 if i % 2 else -1.8), -135, 540-i*58) for i in range(9)]
Q.rev([(12, 0), (15, 26), (18, 30)], (-214, -135, 540), UZ, 'tole', 9, False)
for i, (a, b) in enumerate(zip(pts, pts[1:])):
    Q.cyl(b, a, 9.6, 'tole_rouillee' if i % 3 == 1 else 'tole', 9, False, 13)
    Q.cyl((a[0], a[1], a[2]-4), (a[0], a[1], a[2]-1), 14, 'fer_noir', 9, False)
    if i % 2 == 0: Q.tube([(a[0]-13.5, -135, a[2]-3), (a[0]-6, -121, a[2]+22), (a[0]+6, -121, a[2]+22), (a[0]+13.5, -135, a[2]-3)], .7, 'acier', 4)
for a, b, c, d in ((-226, -164, -150, -146), (-226, -164, -128, -124), (-226, -222, -146, -128), (-168, -164, -146, -128)): Q.boite(a, b, c, d, 6, 68, 'peinture_rouge', '-z')
Q.boite(-222, -168, -146, -128, 30, 44, 'cendre', '-z')
for i in range(6): q = (-214+RG.random()*40, -142+RG.random()*10, 44); Q.rev([(5+RG.random()*4, -2), (2, 6)], q, (RG.random()-.5, RG.random()-.5, 1), 'brique' if i % 2 else 'pierre', 5)
for x in (-220, -170): Q.cyl((x, -150, 6), (x, -124, 6), 6, 'fonte', 8)
Q.col(-226, -164, -150, -124, 0, 68)
Q.fin()
vapeur((-200, -135, 70), (0, -.3, 1), .3, .2, .3, genre='fumee', rythme=.1) if False else None
# tubes dressés en attente sur la dernière levée, dépassant le garde-corps
U_ = Lot('Gerbe')
for i, (x, y, h) in enumerate(((306, -30, 232), (312, -26, 205), (316, -34, 248), (322, -28, 188), (300, -24, 214))):
    U_.cyl((x, y, 780), (x+i*3-8, y+2, 780+h), 2.4, 'tole_rouillee' if i % 2 else 'acier', 6)
U_.cyl((296, -38, 870), (330, -38, 870), 1.4, 'mailles', 4); U_.cyl((298, -18, 870), (330, -38, 870), 1.2, 'mailles', 4)
U_.fin()

# ---------------------------------------------------------------- anémomètre et volet de vent
YA = -104
A = Lot('Anemometre')
A.cyl((-170, YA, 1008), (-170, YA, 1052), 2.0, 'fer_noir', 8); A.rev([(4.4, 0), (4.4, 7)], (-170, YA, 1036), UZ, 'laiton_mat', 8)
A.barreau((-170, YE, 1004), (-170, YA, 1010), 4, 3, 'fer_noir')
A.fin()
R_ = Lot('Moulinet')
for k in range(4):
    a = k*math.pi/2; u = V3((math.cos(a), math.sin(a), 0)); t = V3((-math.sin(a), math.cos(a), 0)); c = V3((-170, YA, 1055))
    R_.cyl(c, c+u*30, .8, 'acier', 5); R_.rev([(8, 0), (6.6, 4.4), (3.4, 6.6), (.5, 7.2)], c+u*34, -t, 'cuivre', 9, False)
R_.rev([(4, -3), (4, 4), (1, 7)], (-170, YA, 1055), UZ, 'laiton', 8)
anime(R_.fin(), Matrix(), (-170, YA, 1055), (0, 0, 1), 'tourne', .7)
V_ = Lot('Volet'); V_.boite(-166, -116, YA-2, YA-.6, 1012, 1044, 'peinture_rouge'); V_.boite(-146, -136, YA-2.6, YA-2, 1019, 1037, 'email_blanc', '+y'); V_.cyl((-170, YA, 1046), (-116, YA, 1046), 1.0, 'acier', 6)
V_.fin()

# ---------------------------------------------------------------- à hauteur d'oeil : seaux, tubes de rechange, outils, plaques
def seau(p, plein=None, couche=False, h=30., mat='tole'):
    Mx = Matrix.Translation(V3(p)); L = Lot('Seau', Mx@(Matrix.Translation((0, 0, 13))@Matrix.Rotation(math.pi/2, 4, 'Y') if couche else Matrix()))
    L.rev([(10, 0), (13.4, h), (14.4, h+.6), (14.2, h+2), (12.4, h+2), (11.8, h-5)], (0, 0, 0), UZ, mat, 8, False)
    L.rev([(10.2, .2)], (0, 0, 0), UZ, mat, 8); L.rev([(10.45, 0), (11.0, 1.6)], (0, 0, 6), UZ, 'fer_noir', 8, False)
    if plein: L.rev([(11.9, h-6), (6, h-2), (.4, h)], (0, 0, 0), UZ, plein, 7, False)
    L.tube([(13.6*math.cos(a), -9*math.sin(a), h-2+8*math.sin(a)) for a in np.linspace(0, np.pi, 6)], .6, 'acier', 4)
    L.fin()
seau((232, -34, 0), 'fonte'); seau((262, -32, 0), 'charbon', h=33, mat='tole_rouillee'); seau((-146, -136, 0), 'bronze', h=26)
seau((140, -38, 260), 'acier'); seau((300, -50, 520), 'charbon', mat='tole_rouillee')
boite_col((248, -33, 17), (64, 34, 34))
X = Lot('Rechange')
# tubes de rechange couchés sur deux chevalets, bouts dépareillés
for x in (-322, -208): X.boite(x-4, x+4, -150, -124, 0, 6, 'fonte', '-z'); X.boite(x-2, x+2, -150, -147, 6, 30, 'fonte', '-z')
for i, (y, z, x0, x1) in enumerate(((-143, 8.4, -340, -185), (-138, 8.4, -334, -192), (-133, 8.4, -338, -170), (-128, 8.4, -330, -196), (-140.5, 12.8, -344, -188), (-135.5, 12.8, -316, -180))):
    X.cyl((x0, y, z), (x1, y, z), 2.4, 'tole_rouillee' if i % 3 == 0 else 'acier', 6); X.rev([(1.7, 0)], (x0-.2, y, z), (-1, 0, 0), 'trou', 8)
    if i % 2: X.cyl((x1-14, y, z), (x1-9, y, z), 2.9, 'peinture_rouge', 8, False)
X.col(-344, -170, -150, -124, 0, 22)
# râtelier à crochets nominatifs, en bout de travée
X.boite(-339, -335, -112, -20, 108, 238, 'peinture_verte')
for y in (-112, -20): X.boite(-343, -336, y-4, y+4, 130, 136, 'fonte')
X.boite(-343, -339, -116, -16, 188, 194, 'fonte')
for j, y in enumerate((-100, -80, -60, -40)):
    X.cyl((-334, y, 178), (-326, y, 178), 1.1, 'laiton', 6); X.boite(-334, -333.2, y-4, y+4, 184, 190, 'laiton_mat', '-x')
    if j != 2:                                                        # clés pendues (un crochet vide)
        L_ = (52, 40, 0, 46)[j]; X.boite(-330, -327.5, y-2, y+2, 178-L_, 177, 'acier'); X.rev([(6.4, -1.3), (6.4, 1.3)], (-328.8, y, 178-L_), (1, 0, 0), 'acier', 8); X.boite(-327.6, -327, y-1.4, y+1.4, 178-L_-3, 178-L_+3, 'trou', '-x')
for z in (112, 192): X.boulon((-335, -108, z), (1, 0, 0), 1.3); X.boulon((-334, -24, z), (1, 0, 0), 1.3)
# boîte à jetons de consignation, sur le montant central
X.boite(-6, 26, -127, -121, 118, 156, 'peinture_noire'); X.boite(-4, 24, -128.4, -127, 120, 154, 'laiton_mat', '+y')
for j in range(12):
    cx, cz = 1+(j % 4)*6.4, 126+(j//4)*10
    X.boite(cx-2.2, cx+2.2, -129.6, -128.4, cz-2.2, cz+2.2, 'trou' if j in (2, 7) else 'laiton', '+y')
X.cyl((10, -128.4, 152), (10, -129, 164), 1.0, 'acier_poli', 5); X.cyl((10, -129, 163), (30, -129, 163), 1.2, 'acier_poli', 6)
for x in (-2, 22): X.boite(x-2, x+2, -122, -118, 130, 140, 'fonte')
# corde de rappel enroulée, pendue à un collier
for k in range(2): X.tube([(-170+(15-k*1.6)*math.sin(a), YE-5-k*1.3, 150+(20-k*2)*math.cos(a)) for a in np.linspace(0, 2*np.pi, 11)], 1.5, 'mailles', 4)
X.boite(-173, -167, YE-9, YE-1, 168, 173, 'fonte')
# sac de colliers : caisse de fer ouverte
for a, b, c, d in ((40, 72, -148, -146), (40, 72, -130, -128), (40, 42, -146, -130), (70, 72, -146, -130)): X.boite(a, b, c, d, 0, 18, 'tole', '-z')
for i in range(5): q = V3((46+RG.random()*20, -143+RG.random()*9, 3+i*1.6)); X.cyl(q, q+V3((RG.random()-.5, RG.random()-.5, RG.random()*.4)).normalized()*7, 3.4, 'fonte', 6, True)
X.col(40, 72, -148, -128, 0, 20)
X.fin()
def consigne(Mx, x, z, id, l, mat):
    w, h = dim_panneau(id); h *= l/w; L = Lot('Consigne', Mx)
    L.boite(x-l/2-1.5, x+l/2+1.5, -.6, .6, z-1.5, z+h+1.5, mat)
    for sx in (-1, 1): L.rivets([(x+sx*(l/2-1), -.6, z+1), (x+sx*(l/2-1), -.6, z+h-1)], (0, -1, 0), .9, fin=True)
    L.fin(); panneau(id, Mx@V3((x, -.9, z+h/2)), Mx.to_3x3()@V3((0, -1, 0)), l)
consigne(pan((0, YE-2.6, 0)), 175, 150, 'cons_plancher', 30, 'laiton_mat')
consigne(pan((0, YE-2.6, 0)), -170, 186, 'cons_deux_coups', 40, 'fonte')
consigne(pan((-335, -66, 0), (1, 0, 0)), 0, 200, 'cons_crochets', 56, 'peinture_verte')
plaque_id((10, YE-1.6, 190), (0, -1, 0), [('LOT 417', 3.4)], 20, 8)
depot(-330, -250, -100, -20, 260, 4, 'cendre', 3); depot(190, 320, -110, -40, 520, 3, 'cendre', 5); depot(-60, 120, -50, -2, 0, 3, 'cendre', 7)
# lanternes pendues sous les planchers, et une en tête
lanterne((-245, -64, 257.5), 5, 80, 8); lanterne((160, -64, 257.5), 8, 80, 8); J = Lot('Baladeuse'); J.tube([(262, -64, 517.5), (264, -64, 490), (262, -66, 470)], .6, 'fer_noir', 4); J.rev([(2, 0), (3.4, -5)], (262, -66, 470), UZ, 'laiton', 6); J.rev([(2.6, -5), (4, -10), (.5, -15)], (262, -66, 470), UZ, 'lampe', 6)
for a in range(4): J.tube([(262+2.4*math.cos(a*1.57), -66+2.4*math.sin(a*1.57), 467), (262+6*math.cos(a*1.57), -66+6*math.sin(a*1.57), 459), (262, -66, 451)], .4, 'fer_noir', 4)
J.fin(); lampe((262, -66, 459), 70, portee=9, groupe='atelier')

ancre('poste', (262, -168, 0), (0, 1, 0), metier='treuilliste')
ancre('interaction', (322, -140, 115), (0, -1, 0), action='treuil')
ancre('interaction', (10, -140, 140), (0, -1, 0), action='jetons_consignation')
ancre('accroche', (-255, -130, 250), (0, -1, 0), sorte='lanterne')
ancre('assise', (-200, -144, 22), (0, -1, 0))
for i, (p, l) in enumerate((((-330, -66, 0), 'b'), ((-80, -66, 0), 'a,c'), ((90, -66, 0), 'b,d'), ((90, -170, 0), 'c'))):
    ancre('chemin', p, id='abcd'[i], liens=l)
for p, i, l in (((-80, -96, 260), 'e', 'f,g'), ((-250, -66, 260), 'f', 'e'), ((30, -96, 260), 'g', 'e,h'), ((250, -66, 260), 'h', 'g')):
    ancre('chemin', p, id=i, liens=l)

exporter(dict(titre='Échafaudage des Cornues', resume='Trois levées de tubes et colliers, treuil à vapeur, potence à seau, bâche goudronnée',
              fiche='docs/ville/chantiers/organisation-et-cadences.md'), taille=(720, 150, 1080))
