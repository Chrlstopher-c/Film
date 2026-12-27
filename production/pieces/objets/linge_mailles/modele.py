# Linge de mailles : fil à sécher en boucle entre deux façades (tabliers de mailles, manches à filtres, chaîne, chiffons de cotte).
# Gauche (x = -480) : la fenêtre qui loue le fil : manivelle, pignon de 12 sur roue de 18 calée sur la poulie, cliquet qui retient la charge.
# Droite : poulie de renvoi sur coulisse, tendue par trois plateaux de fonte qui pendent. Derrière, un capillaire de vapeur
# sèche le linge (il ne sèche que quand la conduite est chaude), robinet à gauche, purge au point bas.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('linge_mailles', 'objet')

# ---------------- outils à budget serré
def tige(nom, a, b, r, mat, n=4): return tuyau(nom, [V3(a), V3(b)], r, mat, lisse=False, n=n)
def fil(nom, P, r, mat, n=4, bouts=True): return tuyau(nom, [V3(p) for p in P], r, mat, lisse=False, n=n, bouts=bouts)
def bloc(nom, centre, dims, mat, Mx=None):
    h = V3(dims)/2; V = [(sx*h.x, sy*h.y, sz*h.z) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    o = maillage(nom, V, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat)
    o.matrix_world = (Mx if Mx is not None else Matrix.Identity(4))@Matrix.Translation(V3(centre)); return o
def boulon(p, n, r, mat='acier'):
    V = [(sx*r*k, sy*r*k, z) for k, z in ((1.1, -r*.3), (.85, r*.9)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    o = maillage('Boulon', V, [(4,5,6,7)]+[(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)], mat); o.matrix_world = repere(p, n, (p[0]*7+p[2]*13) % 3.1); return o
def grave(txt, Mx, h, mat='encre'):
    o = texte(txt, Mx, h, mat, ep=0); o.data.resolution_u = 1; return o
def anneau(nom, c, axe, R_, r, mat, k=8, n=3, x=1.):
    """tore grossier : anneau de fil fermé (x : aplatissement)"""
    F = repere(c, axe); P = [F@V3((R_*math.cos(a), R_*x*math.sin(a), 0)) for a in np.linspace(0, 2*np.pi, k+1)]
    return fil(nom, P, r, mat, n, False)

def pignon(nom, m, z, ep, Mx, mat, trou):
    """roue dentée taillée à quatre points par dent (budget), inscrite au registre du contrôle"""
    rp = m*z/2; g = math.pi/z; N = 4*z
    prof = [(rp-1.16*m, -.66), (rp+m, -.27), (rp+m, .27), (rp-1.16*m, .66)]
    ext = [(r_*math.cos(2*i*g+d*g), r_*math.sin(2*i*g+d*g)) for i in range(z) for r_, d in prof]
    ins = [(trou*math.cos(2*i*g), trou*math.sin(2*i*g)) for i in range(z)]
    V = [(x, y, h) for h in (ep/2, -ep/2) for L in (ext, ins) for x, y in L]; n1 = N+z; F = []
    for i in range(N):
        j = (i+1) % N; F.append((i, n1+i, n1+j, j))
    for h, o_ in ((0, 1), (n1, -1)):   # face avant puis arrière
        for i in range(z):
            k = (i+1) % z; dents = [h+4*i+t for t in range(4)]+[h+4*k]
            f = dents+[h+N+k, h+N+i]; F.append(f if o_ > 0 else f[::-1])
    o = maillage(nom, V, F, mat, lisse=20.); o.matrix_world = Mx
    ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0, M=Mx.copy())); return o

# ---------------- les axes et la forme des deux brins
XG, XD, ZC, RP = -458., 452., 47., 9.          # poulies : gauche, droite, hauteur d'axe, rayon à fond de gorge
XM, DL = (XG+XD)/2, (XD-XG)/2
CHARGES = [(-322, 1.0), (-270, 1.0), (-176, 3.0), (-64, 3.0), (44, 2.0), (138, 2.0), (236, 3.0)]
def zbas(x):
    t = (x-XM)/DL; z = (ZC-RP)*t*t-1.
    for xc, d in CHARGES: z -= d*max(0., 1-abs(x-xc)/70.)*.8
    return z+1.5*(t**8)
def zhaut(x): t = (x-XM)/DL; return ZC+RP-24.*(1-t*t)
xs_bas = sorted(set([XG, XD, -410, -224, -128, -16, 90, 290, 372, 414]+[x for x, d in CHARGES]))
def W(x, dz=0., y=0.): return V3((x, y, float(np.interp(x, xs_bas, [zbas(q) for q in xs_bas]))+dz))

# boucle : brin porteur (bas), poulie droite, brin de retour (haut), poulie gauche
P = [W(x) for x in xs_bas]
P += [V3((XD+RP*math.sin(a), 0, ZC-RP*math.cos(a))) for a in np.radians((45, 90, 135, 180))]
P += [V3((x, 0, zhaut(x))) for x in (400, 320, 230, 130, 40, -60, -160, -260, -360, -420)]
P += [V3((XG, 0, ZC+RP))]+[V3((XG-RP*math.sin(a), 0, ZC+RP*math.cos(a))) for a in np.radians((45, 90, 135))]+[V3((XG-.01, 0, ZC-RP+.01)), P[0]]
P[0] = V3((XG, 0, ZC-RP)); P[-1] = P[0]
fil('Fil', P[:-2]+[P[-1]], .9, 'acier', 3, False)

# épissure du brin de retour : deux serre-câbles, un brin qui rebique
for x in (96, 112):
    c = V3((x, 0, zhaut(x))); bloc('Serre_cable', c+V3((0, 0, -.3)), (4.2, 2.8, 2.6), 'fonte')
    for dx in (-1.1, 1.1): boulon(c+V3((dx, 0, 1.0)), UZ, .55, 'laiton')
fil('Brin_libre', [V3((112, 0, zhaut(112))), V3((121, -1.5, zhaut(121)-2)), V3((126, -2, zhaut(126)-8))], .35, 'cuivre', 3)

# ---------------- poulies
def poulie(x):
    F = repere((x, 0, ZC), -UY)
    tour('Poulie', [(0,-2.3), (6.8,-.8), (9.9,-1.7), (8.4,0), (9.9,1.7), (6.8,.8), (0,2.3)], F, 'fonte', 8)

# ---------------- façade gauche : la fenêtre qui loue le fil
def platine(s, contour):
    plaque('Platine', [contour], 1.6, base3((s*479.2, 0, 0), UY, UX), 'fonte', 0)
for s in (-1, 1):
    platine(s, [(-10, 6), (4, 2), (25, 8), (25, 30), (10, 34), (10, 72), (-10, 76)] if s < 0 else [(-10, 10), (25, 10), (25, 30), (10, 34), (10, 68), (-10, 68)])
    for y, z in ((-7, 71 if s < 0 else 64),): boulon((s*478.4, y, z), (-s, 0, 0), 1.5)
poulie(XG); poulie(XD)
def joue(y):
    c = [(-479, 12), (-459, 29), (-452, 33), (-449, 47), (-450, 60), (-454, 64), (-479, 73)]
    plaque('Joue', [c, [(-475, 46), (-467, 55), (-475, 63)]], 1.1, base3((0, y, 0), UX, -UY), 'fer_noir', 0)
joue(-4.4); joue(4.4)
# arbre de la poulie, roue de 18 ; arbre de manivelle, pignon de 12 (module 8 mm, entraxe 12 cm)
PIG = (XG+1.0, ZC-math.sqrt(12.0**2-1.0))
tige('Arbre_poulie', (XG, 6.4, ZC), (XG, -12.6, ZC), 1.3, 'acier_poli', 6)
tige('Arbre_pignon', (PIG[0], 6, PIG[1]), (PIG[0], -13.5, PIG[1]), 1.1, 'acier_poli', 5)
FR = base3((XG, -8.2, ZC), UX, -UY)
dphi = math.atan2(PIG[1]-ZC, PIG[0]-XG)
pignon('Roue_18', .8, 18, 1.8, FR, 'laiton', 1.4)
for k in range(5):   # trous d'allègement
    a = k*2*math.pi/5+.3; o = maillage('Allegement', [(4.3*math.cos(a)+1.5*math.cos(b), 4.3*math.sin(a)+1.5*math.sin(b), .93) for b in np.linspace(0, 2*np.pi, 6, endpoint=False)]+[(4.3*math.cos(a), 4.3*math.sin(a), .75)], [(i, (i+1) % 6, 6) for i in range(6)], 'trou'); o.matrix_world = FR
M2, ph2 = engrener(FR, .8, 18, 12, dphi, 0.)
pignon('Pignon_12', .8, 12, 2.4, M2@Matrix.Rotation(ph2, 4, 'Z'), 'acier', 1.0)
boulon((XG, -10.9, ZC), -UY, 1.7, 'laiton')
# manivelle : bras forgé et poignée tournante polie par les mains
M0 = V3((PIG[0], -13, PIG[1])); M1 = M0+V3((-9.5, 0, -10.5))
tige('Bras_manivelle', M0+V3((1.4, 0, 1.5)), M1-V3((1.0, 0, 1.1)), 1.25, 'fer_noir', 4)
tige('Axe_poignee', M1, M1-UY*3, .7, 'acier', 4)
tour('Poignee', [(0, 0), (1.9, .2), (1.45, 3.5), (1.5, 6.5), (1.9, 9.4), (0, 9.8)], repere(M1-UY*1.6, -UY), 'acier_poli', 7)
# cliquet : retient la charge quand on lâche la manivelle
A_ = V3((-452, -8.2, 60.5)); T_ = V3((XG+7.5*math.cos(1.1), -8.2, ZC+7.5*math.sin(1.1)))
tige('Axe_cliquet', (A_.x, -4.5, A_.z), (A_.x, -10.2, A_.z), .9, 'acier', 5)
u = (A_-T_).normalized(); v = V3((-u.z, 0, u.x))
plaque('Cliquet', [[(0, 0), (3.5, -1.3), ((A_-T_).length+1.2, -1.6), ((A_-T_).length+1.8, 1.4), (2.5, 1.7)]], 1.2, base3(T_, u, -v.cross(u)), 'acier', 0)
boulon((A_.x, -10.0, A_.z), -UY, .9, 'laiton')
fil('Ressort_cliquet', [A_+V3((.5, -.4, .6)), A_+V3((2.6, -.4, -2.5)), A_+V3((1.2, -.4, -5)), A_+V3((-2.0, -.4, -4.4))], .35, 'acier_poli', 3)

# plaque de location : un prix, rivetée sous la manivelle
F = base3((-462, -5.6, 8.5), UX, -UY)
for dx in (-9, 9): tige('Patte_plaque', (-462+dx, -5.3, 13), (-462+dx*.95, -4.7, 27 if dx < 0 else 33), .6, 'fer_noir', 3)
plaque('Plaque_prix', [[(-13, -8.5), (13, -8.5), (13, 6), (10.5, 8.5), (-13, 8.5)]], .8, F, 'laiton_mat', 0)
grave('FIL 6', F@Matrix.Translation((0, 4.4, .45)), 4.2)
grave('1 BOULON', F@Matrix.Translation((0, -.9, .45)), 4.6)
grave('LA PIÈCE', F@Matrix.Translation((0, -5.8, .45)), 3.8)
for x, y in ((-10.8, 6.0),): boulon(F@V3((x, y, .4)), -UY, .65)

# ---------------- façade droite : coulisse de tension et contrepoids
for y in (-4.4, 4.4):
    bloc('Glissiere', (466.5, y, ZC), (25, 1.3, 3.2), 'fer_noir')
    tige('Jambe', (478.8, y, 20), (458, y, ZC-1.2), 1.0, 'fer_noir')
    plaque('Chape', [[(-4, -3.4), (13, -2.6), (13, 2.6), (-4, 3.4)]], .9, base3((XD, y*1.34, ZC), UX, -UY), 'fonte', 0)
tige('Arbre_renvoi', (XD, -9.0, ZC), (XD, 7.4, ZC), 1.3, 'acier_poli', 6); boulon((XD, -7.4, ZC), -UY, 1.6, 'laiton')
bloc('Traverse_coulisse', (464, 0, ZC), (2.4, 13, 3.0), 'fonte')
XR, ZR = 469.5, 43.5
tour('Galet', [(0,-1.3), (3.8,-1.3), (2.8,0), (3.8,1.3), (0,1.3)], repere((XR, 0, ZR), -UY), 'laiton', 7)
tige('Axe_galet', (XR, -5, ZR), (XR, 5, ZR), .7, 'acier', 4)
fil('Cordon', [(464.5, 0, ZC), (XR, 0, ZR+3.2), (XR+2.6, 0, ZR+1.8), (XR+3.2, 0, ZR), (XR+3.2, 0, 22)], .6, 'acier', 4)
tige('Tringle_poids', (472.7, 0, 24), (472.7, 0, -.5), .7, 'fer_noir', 4)
anneau('Oeil_poids', (472.7, 0, 24), UY, 1.6, .55, 'fer_noir', 6)
for i, (z, r) in enumerate(((10, 6.2), (.6, 6.5))):
    tour('Plateau', [(0, 0), (r, 1.2), (r, 8.2), (0, 9.2)], repere((472.7+(.4 if i == 1 else 0), 0, z), UZ, i*.5), 'tole_rouillee' if i == 1 else 'fonte', 9)
boulon((472.7, 0, 1.0), -UZ, 1.8)

# ---------------- le capillaire de vapeur : il passe derrière et chauffe le linge
YV = 20.
def zv(x): return 20.-58.*(1-((x-0.)/478.)**2)
Q = [V3((x, YV, zv(x))) for x in (-478, -430, -330, -180, -10, 150, 320, 430, 478)]
fil('Capillaire', Q, 1.6, 'cuivre', 4)
for s in (-1, 1):
    tour('Bride', [(4.4, -.3), (4.4, 1.5), (2.0, 4.6)], repere((s*479, YV, zv(478)), (-s, 0, 0)), 'fonte', 6)
# robinet à gauche (le locataire paie la vapeur à part)
pr = V3((-430, YV, zv(-430))); d_ = (Q[2]-Q[1]).normalized()
tour('Corps_vanne', [(2.0, -4.5), (3.3, -3), (3.3, 3), (2.0, 4.5)], repere(pr, d_), 'laiton', 7)
tige('Tige_vanne', pr, pr+V3((0, -1, 8.5)), .7, 'acier_poli', 4)
F = repere(pr+V3((0, -1, 8.5)), (0, -.12, 1))
anneau('Volant', F.translation, (0, -.12, 1), 4.6, .75, 'peinture_rouge', 8, 3)
for a in (0, math.pi/2): tige('Rayon', F@V3((4.6*math.cos(a), 4.6*math.sin(a), 0)), F@V3((-4.6*math.cos(a), -4.6*math.sin(a), 0)), .45, 'peinture_rouge', 3)
for x in (-230, 150):   # raccords à écrous, un refait en fer blanc
    t_ = V3((60, 0, zv(x+30)-zv(x-30))).normalized()
    tour('Raccord', [(1.5, -3), (2.8, 0), (1.5, 3)], repere((x, YV, zv(x)), t_), 'fer_blanc' if x == 150 else 'laiton', 6)
# purge au point bas : le condensat doit sortir, sinon il gèle et fend le cuivre
b = V3((-10, YV, zv(-10)))
tour('Purgeur', [(1.2, 0), (2.2, 3.4), (2.2, 6.5), (0, 7.6)], repere(b-UZ*1.0, -UZ), 'laiton', 6)
vapeur(b-UZ*9, -UZ, debit=.3, taille=.04, vitesse=.3, genre='goutte', rythme=.6)
vapeur((150, YV, zv(150)+3), (0, -.3, 1), debit=.4, taille=.08, vitesse=.4, rythme=.15)

# ---------------- pinces, crochets
def pince(x, dz=0., incl=0., y=0.):
    """pince à linge de fer : deux branches et le ressort en boucle"""
    c = W(x, dz, y); R_ = Matrix.Rotation(incl, 4, 'Y')
    for s in (-1, 1):
        F = Matrix.Translation(c)@R_@Matrix.Rotation(s*.14, 4, 'X')
        bloc('Pince', (0, s*1.15, -.8), (2.0, .9, 10.5), 'fer_noir', F)
    bloc('Ressort_pince', c+V3((0, 0, 2.2)), (1.3, 4.2, 1.3), 'acier_poli')
def crochet(x, bas, mat='fer_noir'):
    """esse de fer posée sur le fil, descend jusqu'à bas (cm sous le fil)"""
    c = W(x)
    fil('Esse', [c+V3((0, -1.3, -1.0)), c+V3((0, 0, 1.3)), c+V3((0, 1.3, -.8)), c+V3((0, 0, -3.5)), c+V3((0, 0, -bas+1.2)), c+V3((0, -2.3, -bas+.6))], .6, mat, 3)
    return c+V3((0, -.6, -bas))

# ---------------- tissus : deux peaux, l'avant en mailles bordées de toile, l'envers en toile
def feuille(nom, f, U, Vv, maille=lambda i, j: True, ep=.22, envers='toile', bord='toile', face='mailles'):
    nu, nv = len(U), len(Vv); P_ = [[V3(f(u, v)) for v in Vv] for u in U]; Fv = []; Bv = []
    for i in range(nu):
        for j in range(nv):
            du = P_[min(i+1, nu-1)][j]-P_[max(i-1, 0)][j]; dv = P_[i][min(j+1, nv-1)]-P_[i][max(j-1, 0)]; n = du.cross(dv).normalized()
            Fv.append(P_[i][j]-n*ep/2); Bv.append(P_[i][j]+n*ep/2)
    k = lambda i, j: i*nv+j
    faces = {face: [], bord: []}
    for i in range(nu-1):
        for j in range(nv-1): faces[face if maille(i, j) else bord].append((k(i, j), k(i, j+1), k(i+1, j+1), k(i+1, j)))
    def pose(nm, V, F, mat):
        u_ = sorted({v for q in F for v in q}); m = {v: t for t, v in enumerate(u_)}
        return maillage(nm, [tuple(V[v]) for v in u_], [[m[v] for v in q] for q in F], mat, lisse=45.)
    for mat, F in faces.items():
        if F: pose(nom+'_face', Fv, F, mat)
    pose(nom+'_envers', Bv, [(k(i, j), k(i+1, j), k(i+1, j+1), k(i, j+1)) for i in range(nu-1) for j in range(nv-1)], envers)
    return P_
def brulure(p, n, r, graine):
    """trou rond de braise : couronne roussie et cœur noir, posé sur la face"""
    rg = np.random.default_rng(graine); F = repere(p, n); k = 7
    for nom, rr, z, mat in (('Roussi', r*1.75, .08, 'tole_rouillee'), ('Trou', r, .2, 'trou')):
        e = rg.uniform(.7, 1.3, k)
        o = maillage(nom, [(rr*e[i]*math.cos(i*2*np.pi/k), rr*e[i]*math.sin(i*2*np.pi/k), z) for i in range(k)]+[(0, 0, -.3 if nom == 'Roussi' else -.1)], [(i, (i+1) % k, k) for i in range(k)], mat, lisse=20.); o.matrix_world = F
def roussi(P, i, j, r, graine):
    """brûlure posée à plat sur le pli, à un nœud de la toile"""
    n = -(P[i+1][j]-P[i-1][j]).cross(P[i][j+1]-P[i][j-1]).normalized(); brulure(P[i][j]+n*.14, n, r, graine)
def maille_ouverte(p, r=1.5, mat='acier', tw=0., n=2):
    """anneaux défaits qui pendent à la file"""
    p = V3(p)
    for i, (dx, dz) in enumerate(((0, 0), (.6, -2.6))[:n]):
        anneau('Anneau_defait', p+V3((dx, 0, dz)), (math.sin(i*1.6+tw), math.cos(i*1.6+tw), 0), r, .38, mat, 5)

U6 = [0, .08, .29, .5, .71, .92, 1]
def larg(v): return float(np.interp(v, [0, .24, .38, 1], [36, 40, 68, 74]))
poids = []   # pivots qui se balancent : (pivot, phase, ampleur)
def pendu(nom, x, phase, amp):
    p = pivot(nom, W(x), None, (1, 0, 0), (0, 1, 0)); poids.append((p, phase, amp)); return p

# -- tablier 1 : pendu par sa bride de nuque, liens de taille qui traînent
p1 = pendu('tablier_nuque', -176, 0., 2.6)
with pris(p1):
    X0, H = -176., 84.; Z0 = zbas(X0)-17
    V1 = [0, .08, .2, .3, .42, .58, .74, .9, 1]
    def f1(u, v):
        w = larg(v); x = X0+(u-.5)*w+2.5*v*v
        return (x, -.4+4.2*math.sin(u*8.2+.6)*(.15+v)*(1 if v > .25 else .3), Z0-v*H-1.6*math.sin(u*math.pi*3)*v)
    P1 = feuille('Tablier1', f1, U6, V1, lambda i, j: 0 < i < 5 and 0 < j < 7)
    top = W(X0, 1.3)
    fil('Bride', [P1[0][0]+V3((1.5, 0, -1)), top+V3((-6, -1.2, -3)), top+V3((-2, -.8, .2)), top+V3((2, .8, .4)), top+V3((6, 1.2, -3)), P1[6][0]+V3((-1.5, 0, -1))], 1.05, 'toile', 4)
    for i, s, L in ((0, -1, 46), (6, 1, 33)):
        a = P1[i][4]
        fil('Lien', [a+V3((-s*1.5, 0, 0)), a+V3((s*7, -1, -4)), a+V3((s*9, -.5, -18)), a+V3((s*7.5, 0, -L))], .9, 'toile', 3)
        boulon(a+V3((-s*1.8, -.3, 0)), -UY, 1.0, 'laiton')
    roussi(P1, 2, 6, 2.6, 1); roussi(P1, 3, 7, 1.7, 2)
    maille_ouverte(V3(f1(.29, 1))+V3((0, -.8, -1.0)), tw=1.2)
    # étiquette de propriétaire, cousue au fil
    c = V3(f1(.5, .2))+V3((0, -.45, 0)); F = base3(c, UX, -UY)
    bloc('Matricule', (0, 0, 0), (15, 6, .5), 'laiton', F); grave('4-1187', F@Matrix.Translation((0, 0, .32)), 3.8)

# -- tablier 2 : plié à cheval sur le fil, pièce de cuivre rapportée
p2 = pendu('tablier_plie', -64, .23, 2.0)
with pris(p2):
    X0 = -64.
    prof = [(6.0, -33, 38), (4.2, -21, 40), (2.8, -9, 54), (1.4, -.4, 66), (0, .45, 68), (-1.4, -.4, 68), (-3.4, -14, 70), (-5.0, -32, 72), (-4.2, -50, 74)]
    def f2(u, v):
        j = int(round(v*8)); dy, dz, w = prof[j]; x = X0+(u-.5)*w; low = max(0, -dz-4)/46
        coin = math.sin(u*math.pi) if j == 8 else 0   # ourlet arrondi ; le pan de devant a glissé d'un côté
        return (x, dy+3.4*math.sin(u*9.4+2.1)*low*(1 if dy < 0 else .5), zbas(x)+dz-2.4*math.sin(u*math.pi*2+.5)*low-7*coin-(9*u*low if j > 4 else 0))
    P2 = feuille('Tablier2', f2, U6, [j/8 for j in range(9)], lambda i, j: 0 < i < 5 and (j in (1, 2) or 4 < j < 7))
    # rapiéçage : anneaux de cuivre de récupération, cousus de fil
    q = [P2[3][6]+V3((-2, -.5, -1)), P2[5][6]+V3((-4, -.6, 2)), P2[5][7]+V3((-3, -.7, 3)), P2[3][7]+V3((0, -.6, 1))]
    o = maillage('Piece_cuivre', [tuple(v) for v in q], [(0, 3, 2, 1)], 'cuivre')
    for a, b in zip(q, q[1:]+q[:1]):
        for t in (.5,):
            m = a.lerp(b, t); d = (b-a).normalized().cross(UY)
            tige('Point', m-d*1.5+V3((0, .3, 0)), m+d*1.5+V3((0, -.4, 0)), .28, 'acier_poli', 3)
    roussi(P2, 2, 7, 2.2, 7)
    for i, s_, L in ((0, -1, 41), (6, 1, 27)):
        a = P2[i][5]; fil('Lien', [a+V3((-s_*1.5, 0, 0)), a+V3((s_*8, -1.5, -5)), a+V3((s_*7, -1, -L))], .9, 'toile', 3)
pince(-33, -.5, -.08, 0)

# -- tablier 3 : suspendu tête en bas par l'ourlet, une pince a glissé
p3 = pendu('tablier_envers', 236, .57, 3.0)
with pris(p3):
    X0, H = 236., 82.
    V3_ = [0, .08, .2, .36, .52, .68, .78, .9, 1]
    def f3(u, v):
        w = larg(1-v); x = X0+(u-.5)*w-7*v*u*u
        zt = zbas(X0+(u-.5)*74)-2.0-5.5*math.sin(u*math.pi)-13*u**4
        return (x, -3.8*math.sin(u*7.4+1.0)*(.25+v)*(1 if v < .7 else .4), zt-v*(H-3*u))
    P3 = feuille('Tablier3', f3, U6, V3_, lambda i, j: 0 < i < 5 and 0 < j < 7)
    pince(X0-33, -2.2, .06)
    pince(X0+12, -3.6, -.1)
    a, b = P3[1][8], P3[5][8]
    fil('Bride_envers', [a+V3((0, 0, .8)), a+V3((2, -.5, -11)), (a+b)/2+V3((-1, -.6, -17)), b+V3((-2, -.4, -10)), b+V3((0, 0, .8))], 1.05, 'toile', 3)
    a = P3[0][5]; fil('Lien', [a+V3((1.5, 0, 0)), a+V3((-6, -1, -6)), a+V3((-7, 0, -24)), a+V3((-5, 0, -37))], .9, 'toile', 3)
    roussi(P3, 3, 2, 2.6, 11); roussi(P3, 2, 4, 1.4, 12)
    maille_ouverte(P3[3][3]+V3((-3, -1.6, 2)), tw=.4, n=1)

# ---------------- manches à filtres en toile d'amiante : cerceau, trois suspentes, fond noirci
def manche(x, L, r, phase, graine, rustine=False):
    p = pendu(f'manche_{graine}', x, phase, 3.4)
    with pris(p):
        c = crochet(x, 9); zt = c.z-12; C = V3((x, c.y, zt))
        for k in range(3):
            a = k*2*np.pi/3+graine; tige('Suspente', c+V3((0, 0, .5)), C+V3((r*math.cos(a), r*math.sin(a), 0)), .32, 'acier', 3)
        anneau('Cerceau', C, UZ, r, 1.0, 'fer_noir', 9, 3)
        def plis(a, k, g=graine): return r*.11*np.sin(3*a+k*1.7+g)+r*.05*np.sin(5*a-k*2.3)
        F = repere(C, UZ, graine*.4)
        tour('Manche_haut', [(r*1.0, 0), (r*1.06, -L*.07), (r*.86, -L*.3), (r*.96, -L*.56)], F, 'laine_laitier', 8, mod=lambda a, k: plis(a, k)*(k > 0))['suie'] = .05
        o = tour('Manche_bas', [(r*.86, -L*.525), (r*1.02, -L*.575), (r*.9, -L*.76), (r*.62, -L*.93), (r*.18, -L*.97), (0, -L*1.04)], F, 'cendre', 8, mod=lambda a, k: plis(a, np.where(k < 2, 3, k+2))*(k < 4))
        o['suie'] = .7
        if not rustine: anneau('Ligature', C-UZ*L*.96, UZ, r*.22, .6, 'fer_noir', 5)
        o = maillage('Gueule', [(r*1.1*math.cos(a), r*1.1*math.sin(a), -3.5) for a in np.linspace(0, 2*np.pi, 8, endpoint=False)], [list(range(8))], 'trou'); o.matrix_world = F
        if not rustine: anneau('Couture', C-UZ*L*.56, UZ, r*.99, .5, 'acier', 9)   # couture au fil d'acier
        if rustine:
            bloc('Rustine', (0, -r*.93, -L*.42), (r*.9, 1.6, L*.16), 'toile', Matrix.Translation(C)@Matrix.Rotation(-.12, 4, 'Z'))
    return C-UZ*L*1.04
b1 = manche(-326, 74, 13., .41, 1)
b2 = manche(-274, 58, 11.5, .72, 2, True)
vapeur(b1, -UZ, debit=.25, taille=.03, vitesse=.25, genre='goutte', rythme=.3)

# ---------------- la chaîne dégraissée, en guirlande sur deux esses, avec son bout libre et son crochet
def maillons(pts, pas=10.0, a0=0):
    P_ = lissage(pts, 120); d = np.r_[0, np.cumsum([(b-a).length for a, b in zip(P_, P_[1:])])]; n = max(1, int(round(d[-1]/pas)))
    for i in range(n+1):
        t = d[-1]*i/n; q = V3([np.interp(t, d, [p[k] for p in P_]) for k in range(3)])
        t2 = min(t+1, d[-1]); t1 = max(t-1, 0)
        tg = (V3([np.interp(t2, d, [p[k] for p in P_]) for k in range(3)])-V3([np.interp(t1, d, [p[k] for p in P_]) for k in range(3)])).normalized()
        s1 = tg.cross(UY).normalized(); s2 = tg.cross(s1)
        s = (s1+s2*.45).normalized() if (i+a0) % 2 else (s2-s1*.45).normalized()
        mat = 'tole_rouillee' if i == 6 else 'acier'
        if (i+a0) % 2: o = fil('Maillon', [q+tg*x+s*y for x, y in ((-6.2, 0), (-3.6, 3.2), (3.6, 3.2), (6.2, 0), (3.6, -3.2), (-3.6, -3.2), (-6.2, 0))], 1.05, mat, 3, False)
        else: o = tige('Maillon', q-tg*5.9, q+tg*5.9, 1.35, mat, 3)
        o['huile'] = .8
pc = pendu('chaine', 91, .86, 1.4)
with pris(pc):
    a = crochet(44, 10); b = crochet(138, 10)
    maillons([a+V3((0, 0, -1)), a+V3((7, 0, -27)), a+V3((28, 0, -52)), a+V3((52, 0, -60)), a+V3((73, 0, -47)), b+V3((-7, 0, -24)), b+V3((0, 0, -1))])
    fin = b+V3((6, -.5, -37))
    maillons([b+V3((1, -.5, -3)), b+V3((5, -.5, -18)), fin], 10.0, 1)
    fil('Crochet_chaine', [fin, fin+V3((0, 0, -7)), fin+V3((-.8, 0, -13)), fin+V3((-4.5, 0, -16.5)), fin+V3((-8.5, 0, -13.5)), fin+V3((-8, 0, -9))], 1.35, 'fonte', 4)
    bas = a+V3((52, -1.4, -63))
    vapeur(bas, -UZ, debit=.2, taille=.03, vitesse=.2, genre='goutte', rythme=.25)

# ---------------- chiffons de cotte et pinces oubliées
for x, w, h_av, h_ar, g in ((328, 27, 29, 17, .9),):
    p = pendu(f'chiffon_{int(abs(x))}', x, g*.3, 4.5)
    with pris(p):
        prof = [(2.6, -h_ar), (1.7, -4), (0, 1.7), (-1.7, -4), (-2.8, -h_av)]
        def f(u, v, prof=prof, x=x, w=w, g=g):
            dy, dz = prof[int(round(v*4))]; X = x+(u-.5)*w*(1-.12*(v > .8))
            return (X, dy+1.6*math.sin(u*7+g)*(abs(dz)/20)*(1 if dy < 0 else -.4), zbas(X)+dz-3.2*(u-.3)**2*(v in (0, 1))*4)
        feuille(f'Chiffon{int(abs(x))}', f, [0, .34, .67, 1], [0, .25, .5, .75, 1], bord='mailles', envers='mailles', ep=.22)

# ---------------- ancres
ancre('interaction', tuple(M1-UY*8), (0, -1, 0), action='tirer le fil')
ancre('interaction', (-430, YV-2, zv(-430)+10), (0, -1, 0), action='ouvrir la vapeur')
ancre('accroche', (-479, 0, 66), (-1, 0, 0), pour='façade', bout='manivelle')
ancre('accroche', (479, 0, 60), (1, 0, 0), pour='façade', bout='contrepoids')

# ---------------- le vent
def pose(t):
    for p, ph, amp in poids: tourner(p, z=amp*onde(t, 1, ph)+amp*.35*onde(t, 2, ph*1.7))
cycle('repos', 5.0, pose)
exporter(dict(titre='Linge de mailles', resume="Fil à sécher en boucle, loué à la pièce : tabliers de mailles, manches à filtres, chaîne dégraissée.", fiche='docs/societe/langage-et-culture/habillage-et-parures.md'), au_sol=False, taille=(960, 0, 0), tolerer=('Texte',))
