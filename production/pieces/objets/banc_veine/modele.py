"""Banc à Veine VIL-ARCHI-MOB-01 : lames de fonte ajourées sur trois berceaux, pris par colliers sur la Veine calorifugée.
Source : la Veine à 10 bar (K-N06). Transformation : conduction à travers la laine et les colliers. Mouvement : la conduite
s'allonge, elle roule sur deux patins et les colliers glissent. Rejet : la chaleur monte par les fentes, la purge goutte.
Entretien : riveurs (colliers, vis carrées, éclisses), graisseurs des patins, robinet de section à volant.
Repère : l'avant (-Y) est la rue, le mur est à +Y ; la Veine sort du mur à gauche et redescend au sol à droite."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter; import bmesh
from archi import Lot
demarrer('banc_veine', 'objet')
rg = np.random.default_rng(417)

CY, CZ, RL, RT = 5.5, 23.0, 12.5, 7.5          # axe de la Veine, rayon calorifugé, rayon du tube nu
XB = (-56.0, -1.0, 54.0)                       # berceaux
CREUX = (-28.5, 26.5); LC = 19.0               # les deux places des habitués, entre deux berceaux
def surV(x, phi, r=RL):
    """point de la peau de la Veine : phi en degrés, 0 vers la rue, 90 dessus"""
    a = math.radians(phi); return V3((x, CY-r*math.cos(a), CZ+r*math.sin(a)))
def norV(phi):
    a = math.radians(phi); return V3((0, -math.cos(a), math.sin(a)))
def tete(L, p, n, r=.8, mat='acier', rond=False):
    """tête de vis carrée (K-M05), 10 triangles ; rond : rondelle dessous, 10 de plus"""
    A = repere(p, n, (p[0]*.7+p[2]*1.3) % 1.5); c = ((1, 1), (-1, 1), (-1, -1), (1, -1))
    L.add(mat, [A@V3((x*q, y*q, h)) for q, h in ((r*.85, -.12), (r*.72, r*.9)) for x, y in c], [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)]+[(4, 5, 6, 7)])
    if rond: L.add('fer_noir', [A@V3((r*1.5*math.cos(t), r*1.5*math.sin(t), h)) for h in (-.14, r*.22) for t in np.arange(6)*math.pi/3], [(i, (i+1) % 6, 6+(i+1) % 6, 6+i) for i in range(6)]+[(6, 7, 8, 9, 10, 11)])
def grave(txt, Mx, h, mat='encre'):
    """gravure à plat : une seule face"""
    o = texte(txt, Mx, h, mat); o.data.extrude = 0; o.data.fill_mode = 'FRONT'; o.data.resolution_u = 1; return o
def fondre(piece, gravures):
    """une gravure fait corps avec la pièce qui la porte"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); mats = list(piece.data.materials); bm = bmesh.new(); bm.from_mesh(piece.data)
    for t in gravures:
        me = bpy.data.meshes.new_from_object(t.evaluated_get(dg), depsgraph=dg); me.transform(piece.matrix_world.inverted()@t.matrix_world); m = t.data.materials[0]
        if m not in mats: mats.append(m); piece.data.materials.append(m)
        for f in me.polygons: f.material_index = mats.index(m)
        bm.from_mesh(me); bpy.data.meshes.remove(me); bpy.data.objects.remove(t)
    bm.to_mesh(piece.data); bm.free()

# ---------------------------------------------------------------- la Veine
V = Lot('Veine')
# calorifuge de tôle : quatre viroles à recouvrement, la dernière refaite en tôle de récupération
for x0, x1, m, r in ((-60, -29, 'tole', RL), (-29.6, 3, 'tole', RL+.18), (2.4, 35, 'tole', RL), (34.4, 66, 'tole_rouillee', RL+.22)):
    V.rev([(r, 0), (r, 1.6), (r-.12, 1.9), (r-.12, x1-x0)], (x0, CY, CZ), UX, m, 16, False)
for x in (-29.3, 2.7, 34.7):
    for phi in (-52, -26, 0, 26, 52): V.rivets([surV(x+.9, phi, RL+.2)], norV(phi), .65, 'bronze', True)
for x in np.arange(-55, 63, 8.6): V.rivets([surV(float(x), -16, RL+.1)], norV(-16), .6, 'bronze', True)
V.barreau(surV(-60, -20, RL+.05), surV(66, -20, RL+.05), 1.3, .3, 'tole', norV(-20))
# coude à secteurs vers le mur, rosace boulonnée
ARC = [V3((-60-15*math.sin(a), CY+15-15*math.cos(a), CZ)) for a in np.radians((0, 22.5, 45, 67.5, 90))]+[V3((-75, 22, CZ))]
V.tube(ARC, RL, 'tole', 14)
for i in (0, 2, 4):
    d = (ARC[min(i+1, 5)]-ARC[max(i-1, 0)]).normalized(); V.rev([(RL+.45, -.5), (RL+.45, .5)], ARC[i], d, 'tole' if i != 2 else 'tole_rouillee', 14, False)
V.rev([(14.4, 0), (13.6, 1.2)], (-75, 22.5, CZ), -UY, 'fonte', 14)
for a in (35, 145, 215, 325): tete(V, (-75+13.4*math.cos(math.radians(a)), 21.3, CZ+13.4*math.sin(math.radians(a))), -UY, .9, rond=True)
# bout coupé du calorifuge : la laine de laitier à nu, arrachée par endroits
V.rev([(RL+.25, -.3), (RL-.6, .6)], (66, CY, CZ), UX, 'fer_noir', 14, False)
V.rev([(RL-.6, 0), (RL-2.2, 1.3), (RT+2.4, .8), (RT, 1.9)], (66, CY, CZ), UX, 'laine_laitier', 12, False)
# tube d'acier nu, brides, robinet de section, retour qui plonge au sol
V.cyl((64, CY, CZ), (74, CY, CZ), RT, 'fer_noir', 10, False)
for x, m in ((70.0, 'fonte'), (71.9, 'fonte')): V.rev([(11.2, 0), (11.2, 1.7)], (x, CY, CZ), UX, m, 14)
V.rev([(11.4, 0), (11.4, .3)], (71.65, CY, CZ), UX, 'cuivre', 14, False)        # le joint qui dépasse
for k in range(5):
    a = math.radians(k*72+180); p = (CY+9.2*math.cos(a), CZ+9.2*math.sin(a))
    tete(V, (73.6, p[0], p[1]), UX, .75); tete(V, (70.0, p[0], p[1]), -UX, .75)
V.rev([(8.0, 0), (9.0, 1.4), (9.0, 5.6), (6.0, 7)], (73.4, CY, CZ), UX, 'bronze', 10)
V.rev([(5.4, 0), (5.4, 2.2), (4.0, 3), (4.0, 8.6), (2.2, 9.4), (2.2, 11.4)], (77, CY, CZ), -UY, 'bronze', 8)
V.cyl((77, -5.6, CZ), (77, -13.4, CZ), .85, 'acier_poli', 6, False)
RET = [V3((79, CY, CZ)), V3((82.2, CY, CZ-1.3)), V3((84, CY, CZ-5)), V3((84, CY, 0))]
V.tube(RET, 4.4, 'fer_noir', 10)
V.rev([(6.0, 0), (6.0, .9), (5.0, 1.5)], (84, CY, 0), UZ, 'fonte', 10)
V.rev([(4.9, 0), (5.2, .4), (5.2, 2.0), (4.9, 2.4)], (84, CY, 9), UZ, 'laiton_mat', 10)
for s in (-1, 1): tete(V, (84, CY+s*4.9, 1.2), UZ, .6)
# purgeur sous le robinet : la goutte, et la glace qu'elle fait
V.cyl((76.5, CY-1, CZ-8), (76.5, CY-1, 10.5), 1.1, 'cuivre', 6)
V.cyl((76.5, CY-1, 11), (76.5, -2.2, 10.2), .9, 'cuivre', 6)
V.rev([(1.5, 0), (1.5, 2.2), (.8, 2.8)], (76.5, CY-1, 10), UZ, 'bronze', 6)
V.boite(75.1, 77.9, CY-1.35, CY-.65, 12.7, 13.4, 'peinture_rouge')
V.fin()
# volant du robinet, peinture usée là où on le prend
W = Lot('Volant')
C = V3((77, -12.4, CZ)); Rv = 6.4
P = [C+V3((Rv*math.cos(a), 0, Rv*math.sin(a))) for a in np.arange(14)*2*math.pi/14]
W.tube(P, .8, 'peinture_rouge', 5, ferme=True)
W.tube(P[1:5], .86, 'acier', 5)
for a in (math.pi/4+k*math.pi/2 for k in range(4)): W.cyl(C, C+V3((Rv*math.cos(a), 0, Rv*math.sin(a))), .55, 'peinture_rouge', 5, False)
W.rev([(1.9, -.9), (1.9, .9), (1.2, 1.4)], C, -UY, 'peinture_rouge', 6)
tete(W, C+V3((0, -1.4, 0)), -UY, .75, 'laiton')
W.fin()

# ---------------------------------------------------------------- deux patins : la Veine s'allonge, les sabots roulent
S = Lot('Patins')
for k, x in enumerate((-37.0, 41.0)):
    S.boite(x-8, x+8, -6.5, 17.5, 0, 1.5, 'fonte', '-z')
    T = Matrix.Translation((x-5, 0, 0))@Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
    for dx in (0, 8.6): S.prisme([(-3.5, 1.3), (14.5, 1.3), (12, 6.2), (10.5, 9.1), (.5, 9.1), (-1, 6.2)], 1.4, 'fonte', T@Matrix.Translation((0, 0, dx)), True)
    S.cyl((x, -1.5, 7.9), (x, 12.5, 7.9), 1.55, 'acier_poli', 8)               # le galet
    S.boite(x-5.5, x+5.5, CY-3.6, CY+3.6, 9.35, CZ-RL+.6, 'acier')             # sabot soudé au tube, à travers la laine
    for i, (dx, y) in enumerate(((-6.2, -4.6), (6.2, -4.6), (-6.2, 15.4), (6.2, 15.4))):
        if (k, i) == (1, 1): S.rev([(.9, 0), (.1, .05)], (x+dx, y, 1.5), UZ, 'trou', 6)          # une vis volée
        else: tete(S, (x+dx, y, 1.5), UZ, 1.0, 'acier' if (k, i) != (0, 0) else 'laiton_mat', rond=i < 2)
S.fin()
G = Lot('Graisseurs')
for x in (-37.0, 41.0):
    G.rev([(.55, -.2), (.55, .7), (1.05, .8), (1.05, 2.0), (.5, 2.5)], (x, -1.5, 7.9), -UY, 'laiton', 6)
G.fin()

# ---------------------------------------------------------------- berceaux de fonte
def yF(z): return 13.2+(z-52)*.165              # face avant du montant de dossier
def arc(a0, a1, n=6, r=RL+.65): return [(CY+r*math.cos(a), CZ+r*math.sin(a)) for a in np.radians(np.linspace(a0, a1, n))]
B = Lot('Berceaux')
for k, x in enumerate(XB):
    haut = 81.0 if k != 1 else 80.5
    ext = [(-20.5, 45.4), (-20.5, 47.8), (12.4, 47.8), (yF(56), 56), (yF(haut), haut), (yF(haut)+1.6, haut+1), (yF(haut)+3.5, haut-.4), (17.4, 50), (18.6, 40)]
    ext += arc(36, 144)+[(-8.6, 31.4)]
    trous = [[(-15.5, 45.2), (-4.2, 45.2), (-4.6, 36.2), (-6.4, 35.4)], [(-1.0, 40.2), (3.4, 38.9), (7.6, 38.9), (12, 40.2), (12, 44.8), (-1.0, 44.8)]]
    plaque('Berceau', [ext]+trous, 2.8, base3((x, 0, 0), UY, UX), 'fonte', 0.)
    B.boite(x-3.2, x+3.2, -21, 12.8, 46.7, 47.9, 'fonte')                          # semelle sous les lames
    B.barreau((x, -20.2, 45.6), (x, -8.4, 31.6), 4.6, 1.2, 'fonte')               # aile de la contrefiche
    B.barreau((x, 17.9, 50), (x, yF(haut)+3.3, haut-.6), 4.2, .9, 'fonte')
    if k != 1:                                                                     # pommeaux des montants d'about, polis par les mains
        c = V3((x, yF(haut)+1.6, haut-.4))
        B.rev([(1.3, 0), (1.0, .9), (2.1, 2.2), (1.5, 3.3), (.3, 3.75)], c+V3((0, 0, .65)), UZ, 'laiton', 7)
B.fin()

# ---------------------------------------------------------------- colliers à vis carrées, sans percer (le dernier a cédé)
K = Lot('Colliers')
for k, x in enumerate(XB):
    for x0, x1 in ((x-2.4, x+2.4),):
        K.rev([(RL+.75, x0-x), (RL+.75, x1-x)], (x, CY, CZ), UX, 'fer_noir', 16, False)
    # oreilles serrées en bas devant : deux talons et la vis qui les tire
    ecart = 2.1 if k == 2 else .35
    for s in (-1, 1):
        phi = -38+s*(ecart*3.4+4); n = norV(phi); c = surV(x, phi, RL+2.1)
        t = V3((0, math.sin(math.radians(phi)), math.cos(math.radians(phi))))       # tangente au collier
        K.barreau(c-n*1.7, c+n*1.1, 4.6, 1.5, 'fer_noir', t)
    a, b = surV(x, -38-(ecart*3.4+4)-8, RL+2.3), surV(x, -38+(ecart*3.4+4)+8, RL+2.3)
    if k < 2:
        d = (b-a).normalized(); K.cyl(a-d*1.5, b+d*1.5, .55, 'acier', 5, False); tete(K, b, d, 1.15, 'laiton_mat'); tete(K, a, -d, 1.0, 'acier')
    else:                                                                          # tige rompue, ligature de fil de fer
        d = (b-a).normalized(); K.cyl(a, a+d*2.2, .6, 'tole_rouillee', 5, False); tete(K, a, -d, 1.0, 'tole_rouillee'); K.cyl(b-d*1.5, b, .6, 'tole_rouillee', 5, False); tete(K, b, d, 1.15, 'tole_rouillee')
        for i, dx in enumerate((-1.5, 0, 1.5)):
            ph = [-56, -48, -38, -28, -20]
            K.tube([surV(x+dx+(j % 2)*.5, p, RL+(3.6 if 0 < j < 4 else 1.0)) for j, p in enumerate(ph)], .3, 'acier' if i != 1 else 'cuivre', 4, bouts=True)
    # trace de glissement : la tôle lustrée par le collier qui va et vient
    if k < 2: K.rev([(RL+.3, 2.55), (RL+.32, 3.5)], (x, CY, CZ), UX, 'acier_poli', 16, False)
# témoin de dilatation : l'index du berceau central sur la réglette rivée à la Veine
n = norV(8)
K.barreau(surV(5.6, 8, RL+.45), surV(16, 8, RL+.45), 2.6, .4, 'laiton', n)
for i in range(7):
    x = 6.8+i*1.4; h = 1.9 if i % 3 == 0 else 1.1
    K.barreau(surV(x, 8+3.6, RL+.7), surV(x, 8+3.6-h*4.2, RL+.7), .22, .16, 'encre', n)
K.barreau((1.2, -7.6, 29.2), (10.4, CY-(RL+1.3)*math.cos(math.radians(14)), CZ+(RL+1.3)*math.sin(math.radians(14))), .9, .45, 'laiton')
K.boite(-.6, 2.8, -8.6, -6.4, 27.4, 31.6, 'laiton')
tete(K, (1.1, -8.6, 29.6), -UY, .65)
for x in (6, 15.6): K.rivets([surV(x, 8, RL+.7)], n, .45, 'acier')
K.fin()

# ---------------------------------------------------------------- lames de fonte ajourées, creusées aux places des habitués
def creux(x, A):
    return sum(A*math.cos(math.pi*(x-c)/(2*LC))**2 for c in CREUX if abs(x-c) < LC)
def lame(nom, Mx, x0, x1, w, th, s, fentes, zf, matf, chanfrein=.0, pas_x=()):
    """lame à fentes : section balayée selon X local, dessus en Z local. zf(x) : affaissement ; matf(x, bande) : matière de la face"""
    X = sorted({round(float(v), 2) for v in [x0, x1, *pas_x]+[v for f in fentes for v in f] if x0 <= v <= x1})
    ch = chanfrein
    prof = [(-w/2, -th), (-w/2, -ch), (-w/2+ch, 0), (-s/2, 0), (s/2, 0), (w/2, 0), (w/2, -th), (s/2, -th), (-s/2, -th)] if ch else [(-w/2, -th), (-w/2, 0), (-s/2, 0), (s/2, 0), (w/2, 0), (w/2, -th), (s/2, -th), (-s/2, -th)]
    n = len(prof); i0 = 3 if ch else 2; bas = (n-2, n-1)
    Vt = [Mx@V3((x, y, z-zf(x))) for x in X for y, z in prof]; faces = {}
    ouvert = lambda x: any(a < x < b for a, b in fentes)
    def f(m, *q): faces.setdefault(m, []).append(q)
    for k in range(len(X)-1):
        xm = (X[k]+X[k+1])/2; o = ouvert(xm)
        if not o:                                                                   # hors des fentes : un dessus et un dessous d'un seul tenant
            f(matf(xm, i0), k*n+i0-1, (k+1)*n+i0-1, (k+1)*n+i0+2, k*n+i0+2); f(matf(xm, n-3), k*n+n-3, (k+1)*n+n-3, (k+1)*n, k*n)
            for i in [*range(i0-1), i0+2]: f(matf(xm, i), k*n+i, (k+1)*n+i, (k+1)*n+i+1, k*n+i+1)
            continue
        for i in range(n):
            if o and (i == i0 or i == bas[0]): continue
            j = (i+1) % n; f(matf(xm, i), k*n+i, (k+1)*n+i, (k+1)*n+j, k*n+j)
        if o:
            a, b, c, d = i0, i0+1, bas[0], bas[1]                                   # joues de la fente
            f('fonte', k*n+a, k*n+d, (k+1)*n+d, (k+1)*n+a); f('fonte', k*n+b, (k+1)*n+b, (k+1)*n+c, k*n+c)
    for a, b in fentes:
        for x, sens in ((a, 1), (b, -1)):
            k = X.index(round(float(x), 2)); q = [k*n+i0, k*n+i0+1, k*n+bas[0], k*n+bas[1]]
            f('fonte', *(q[::-1] if sens > 0 else q))
    base = list(range(n)); f('fonte', *base); f('fonte', *[(len(X)-1)*n+i for i in base][::-1])
    ordre = list(faces); o = maillage(nom, Vt, [q for m in ordre for q in faces[m]], ordre[0], lisse=35.)
    for m in ordre[1:]: o.data.materials.append(M[m])
    for p, i in zip(o.data.polygons, [i for i, m in enumerate(ordre) for _ in faces[m]]): p.material_index = i

W_, TH = 7.4, 2.2
Y_LAMES = (-18.2, -9.3, -.4, 8.5); AMPL = (3.1, 3.3, 2.7, 1.7)
for j, (y, A) in enumerate(zip(Y_LAMES, AMPL)):
    dec_ = 0 if j % 2 == 0 else 8.5
    fentes = [(c-6.5, c+6.5) for c in (-74+dec_*1.4+i*25.0 for i in range(7)) if c+6.5 < 82 and all(abs(c-x) > 9 for x in XB) and j < 3]
    echant = [c+d for c in CREUX for d in (-19, -13, -6, 0, 6, 13, 19)]+([63.0] if j == 0 else [])
    def matf(x, i, j=j, A=A):
        d = max((1-abs(x-c-(j-1.5)*1.3*(1 if c < 0 else -1))/LC for c in CREUX if abs(x-c) < LC+3), default=0)
        dessus = i in ((2, 3, 4) if j == 0 else (1, 2, 3))
        if j == 0 and x > 63: return 'tole_rouillee' if dessus or i == 1 else 'fonte'     # la place froide
        if dessus or (j == 0 and i == 1):
            if d > .3-.03*j: return 'acier_poli'
            if d > .02+.1*(j == 3): return 'acier'
        return 'fonte'
    lame('Lame', Matrix.Translation((0, y, 50)), -88.0, 87.0+(j % 2), W_, TH, 2.3, fentes, lambda x, A=A: creux(x, A), matf, .8 if j == 0 else 0., echant)
# feuillards d'about qui lient les quatre lames
A_ = Lot('Abouts')
for x in (-85.6, 84.6):
    A_.boite(x-1.6, x+1.6, -22.1, 12.6, 46.4, 47.9, 'fer_noir')
    A_.boite(x-1.6, x+1.6, -22.5, -21.7, 46.4, 49.3, 'fer_noir')
    for y in Y_LAMES: tete(A_, (x, y, 50), UZ, .6, 'acier' if y != -18.2 else 'laiton_mat')
# vis carrées dans les semelles des berceaux ; une dépareillée, une manquante
for k, x in enumerate(XB):
    for j, y in enumerate(Y_LAMES):
        if (k, j) == (2, 2): A_.rev([(.75, 0), (.1, .04)], (x, y, 50.02), UZ, 'trou', 6); continue
        tete(A_, (x, y+(.0 if j % 2 else .7), 50), UZ, .75, 'laiton_mat' if (k, j) == (0, 1) else 'acier')
# éclisse : la troisième lame a cassé, on l'a recousue d'une tôle peinte prise ailleurs
x = -68.0
A_.boite(x-7.5, x+7.5, -3.6, 2.9, 49.7, 50.5, 'peinture_verte')
for dx in (-5.6, -2.6, 2.6, 5.6): tete(A_, (x+dx, -.4+(.9 if dx in (-2.6, 5.6) else -.9), 50.5), UZ, .55, 'acier')
A_.tube([(x-.9, -3.9, 50.5), (x+.6, -1.5, 50.62), (x-.4, .6, 50.62), (x+.8, 3.2, 50.3)], .22, 'trou', 4)

# ---------------------------------------------------------------- dossier : deux lames penchées, lustrées à hauteur d'épaule
a = math.atan(.165); NF = V3((0, -math.cos(a), math.sin(a))); HAUT = V3((0, math.sin(a), math.cos(a)))
def Md(z): return base3((0, yF(z), z), UX, NF)@Matrix.Translation((0, 0, 1.9))
for i, (z, w) in enumerate(((63.0, 8.2), (76.0, 8.8))):
    dec_ = 0 if i else 9.5
    fentes = [(c-7.5, c+7.5) for c in (-72+dec_*1.4+k*26.0 for k in range(7)) if c+7.5 < 82 and all(abs(c-x) > 10 for x in XB) and not (i == 1 and abs(c+1) < 16)]
    lame('Dossier', Md(z), -87.5+i*.6, 87.5-(1-i)*.8, w, 2.0, 2.4, fentes, lambda x: 0.0, lambda x, k: 'fonte', 0.)
def surD(x, z, s=0.):
    """point sur la face avant du dossier"""
    return V3((x, yF(z), z))+NF*(1.9+s)
# la cuve dorsale d'un série VII frotte en bande verticale ; un autre moule a fait la sienne à côté
def frotte(x, z0, z1, w, pente, mat):
    P = [(x-w*.35, z0), (x+w*.3, z0+.15), (x+w*.5, (z0+z1)/2-1.2), (x+w*.38, z1-.1), (x-w*.3, z1), (x-w*.5, (z0+z1)/2+.8)]
    h = .05 if mat == 'acier' else .09                                               # lame mince, à peine saillante
    V = [surD(px+pente*(pz-70), pz, d) for d in (-.08, h) for px, pz in P]
    maillage('Frotte', V, [(6, 7, 8, 9, 10, 11)]+[(i, (i+1) % 6, (i+1) % 6+6, i+6) for i in range(6)], mat, lisse=20.)
for x, w, pente, deux in ((CREUX[0], 7.0, 0, True), (CREUX[1]-1, 6.0, .04, True), (CREUX[0]+10.5, 2.6, -.1, False)):
    for z0, z1 in ((59.3, 66.6), (72.0, 79.9) if deux else (72.0, 77.0)):
        frotte(x, z0, z1, w, pente, 'acier')
        if deux: frotte(x+.4, z0+.1, z1-.1, w*.42, pente, 'acier_poli')
for x in XB:
    for z in ((63.0,) if x == XB[1] else (63.0, 76.0)): tete(A_, surD(x, z, 0), NF, .75, 'acier' if (x, z) != (54.0, 63.0) else 'laiton_mat')
for x in (-85.0, 84.0):                                                              # feuillards verticaux d'about
    A_.barreau(surD(x, 57.8, -2.5), surD(x, 80.8, -2.5), 3.0, .9, 'fer_noir', NF)
    for z in (63, 76): tete(A_, surD(x, z, 0), NF, .45, 'acier')
# le jeton qui garde la place : un crochet, sa chaînette, le disque de laiton percé
q = surD(72, 78.5)
A_.tube([q, q+NF*1.6, q+NF*2.0-HAUT*1.2, q+NF*1.8-HAUT*2.0, q+NF*1.0-HAUT*1.5], .35, 'acier', 5, bouts=True)
p0 = q+NF*1.9-HAUT*1.6
for i in range(4):
    c = p0+V3((.35*i*.3, -.05*i, -1.25*i))
    u = UX if i % 2 else NF
    A_.tube([c+u*(.5*math.cos(t))+UZ*(.85*math.sin(t)) for t in np.arange(5)*math.pi/2.5], .17, 'laiton_mat', 3, ferme=True)
J = p0+V3((.45, -.25, -7.0))
JT = tour('Jeton', [(.7, -.28), (3.0, -.28), (3.0, .28), (.7, .28), (.7, -.28)], repere(J, -UY), 'laiton', 10)
fondre(JT, [grave('37', Matrix.Translation(J+V3((0, -.3, -1.6)))@Matrix.Rotation(math.pi/2, 4, 'X'), 1.6, 'encre')])
# la file : une encoche au burin par tour, groupées par cinq
for g in range(4):
    for i in range(4 if g < 3 else 2):
        x = 58.5+g*4.6+i*.75
        if 64.5 < x < 0: continue
        A_.barreau(surD(x, 72.8+.1*i, .02), surD(x+.25, 75.4-.15*(i % 3), .02), .26, .14, 'acier_poli', NF)
    if g < 3: A_.barreau(surD(58.1+g*4.6, 73.4, .06), surD(61.4+g*4.6, 74.9, .06), .24, .14, 'acier_poli', NF)
A_.fin()
# plaque de la Fonderie sur le montant central
Mp = base3(surD(-1, 76.0, .15), UX, NF)
P_ = Lot('Plaque', Mp); P_.boite(-8.8, 8.8, -3.2, 3.2, -.5, .12, 'laiton', '-z')
for sx in (-1, 1): tete(P_, (sx*7.9, 0, .1), UZ, .45, 'acier')
pl = P_.fin()[0]
fondre(pl, [grave(t, Mp@Matrix.Translation((0, y, .14)), h) for t, y, h in (('NE PERCEZ PAS', 1.35, 1.6), ('10 BAR', -1.35, 1.9))])

# ---------------------------------------------------------------- béquille à vis sous le bout dont le collier a lâché
Q = Lot('Bequille')
x, y = 68.0, -17.0
Q.rev([(5.2, 0), (5.2, .8), (3.0, 1.6)], (x, y, 0), UZ, 'tole_rouillee', 8)
Q.cyl((x, y, 1), (x, y, 31), 2.1, 'tole_rouillee', 8)
Q.rev([(2.6, 0), (2.6, 2.4)], (x, y, 29.6), UZ, 'fer_noir', 8)
Q.cyl((x, y, 31), (x, y, 46), 1.25, 'acier', 6, False)
for z in np.arange(33.2, 40, 1.7): Q.rev([(1.25, 0), (1.55, .35), (1.25, .7)], (x, y, float(z)), UZ, 'acier', 6, False)
Q.rev([(3.0, 0), (3.0, 2.3)], (x, y, 40), UZ, 'bronze', 4)
Q.cyl((x-6.5, y-.8, 41.1), (x+6.5, y+.8, 41.1), .6, 'acier_poli', 5)
Q.boite(x-3.8, x+3.8, y-3.4, y+3.4, 45.4, 46.6, 'fer_noir')
Q.boite(x-3.4, x+3.4, y-3.0, y+3.0, 46.4, 47.9, 'tole')                             # la cale
Q.fin()

# ---------------------------------------------------------------- plaques de la Veine : propriété, et ce qu'on y a gratté
def ecusson(x, w, h, z, mat, ident, largeur):
    y = CY-RL-.9
    o = Lot('Ecusson'); o.boite(x-w/2, x+w/2, y, y+.6, z-h/2, z+h/2, mat)
    for sx in (-1, 1):
        for sz in (-1, 1): tete(o, (x+sx*(w/2-1.1), y, z+sz*(h/2-1.1)), -UY, .5, 'acier')
        o.boite(x+sx*(w/2-3.2)-.9, x+sx*(w/2-3.2)+.9, y+.4, CY-math.sqrt(max(RL**2-(h/2-1)**2, 0))+.6, z-h/2+.4, z-h/2+1.8, 'fer_noir')
        o.boite(x+sx*(w/2-3.2)-.9, x+sx*(w/2-3.2)+.9, y+.4, CY-math.sqrt(max(RL**2-(h/2-1)**2, 0))+.6, z+h/2-1.8, z+h/2-.4, 'fer_noir')
    o.fin()
    panneau(ident, (x, y-.06, z), -UY, largeur)
ecusson(-23.0, 18.0, 11.0, 21.5, 'fer_blanc', 'prop_veine', 17.0)
ecusson(24.0, 13.0, 13.0, 19.5, 'peinture_verte', 'graf_banc', 12.5)

# ---------------------------------------------------------------- jeu
vapeur((-28, -6, 50), UZ, debit=.3, taille=.35, vitesse=.25, genre='chaleur')
vapeur((26, -6, 50), UZ, debit=.3, taille=.35, vitesse=.25, genre='chaleur')
vapeur((76.5, -2.4, 9.8), -UZ, debit=.4, taille=.03, vitesse=.6, genre='goutte', rythme=.4)
vapeur((77, -5, CZ+1), (0, -.3, 1), debit=.25, taille=.1, vitesse=.5, rythme=.12)
rz = [(79.5+r*math.cos(t), -.3+r*.75*math.sin(t)) for t, r in zip(np.arange(9)*2*math.pi/9, (6, 4.4, 5.6, 3.8, 5.0, 4.2, 5.8, 3.6, 4.8))]
maillage('Glace', [(px, py, 0) for px, py in rz]+[(79.5+(px-79.5)*.6, -.3+(py+.3)*.6, .7) for px, py in rz]+[(79.5, -.3, .95)],
         [(i, (i+1) % 9, (i+1) % 9+9, i+9) for i in range(9)]+[(9+i, 9+(i+1) % 9, 18) for i in range(9)], 'porcelaine', lisse=30.)
for x, z in ((CREUX[0], 47.4), (CREUX[1], 47.4), (71.0, 50.0)): ancre('assise', (x, -10, z), (0, -1, 0), dossier=True, chaleur=35)
ancre('interaction', (77, -14, CZ), (0, -1, 0), action='fermer_veine')
boite_col((0, -2, 25), (176, 40, 50)); boite_col((0, 17, 68), (176, 7, 34))
exporter(dict(titre='Banc à Veine', resume="Lames de fonte sur la conduite chaude : treize minutes de plus pour qui attend sans pouvoir payer. Le banc est une file.", fiche='docs/ville/architecture/mobilier-urbain.md'), taille=(180, 45, 85))
