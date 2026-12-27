"""Roue de pli (BES-ROUL-PLI), courrier du Guichet : une seule roue de 1,5 m, la jante tourne autour d'un anneau immobile.
Énergie : relance à la dynamo par le carré du volant (acier, 700 mm, 3 000 tr/min, 34 Wh) sous grille de laiton.
Transformation : chaîne 12/48 -> arbre secondaire -> embrayage à cônes -> pignon 12 dans la couronne de 180 (module 4) boulonnée au voile.
Mouvement : jante à 50 tr/min sur douze galets de bronze (huit porteurs à gorge, quatre guides) ; bras à câbles, barillet remonté par un galet.
Perte : chaleur des cônes à ailettes, sifflement du volant. Entretien : graisseurs des galets, burette au flanc, roulements changés à la dynamo.
Au flanc droit, deux trains visibles : came centrifuge de béquille (30/44, 12/36, sur l'arbre du volant) et échappement du barillet (30/12).
Béquille télescopique rangée sous la sacoche droite.
La couronne intérieure et son pignon sont taillés ici sans passer par le registre : le contrôle de l'atelier ne sait juger que les dentures extérieures."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import meca, anim
from mathutils import Vector
demarrer('roue_de_pli', 'vehicule', tol=.12)
_txt = meca.texte
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = .015; return o
meca.texte = texte
V = V3; rg = np.random.default_rng(12)

# ------------------------------------------------------------ petites fabriques
def rivets2(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.3*r], np.c_[.55*r*np.cos(a), .55*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 8*i
        Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=45.)
def disque(nom, c, axe, r, ep, mat, n=12, bv=.25):
    bv = min(bv, ep*.3, r*.2)
    if r < 2.6: return tour(nom, [(0,-ep/2), (r,-ep/2), (r,ep/2), (0,ep/2)], repere(V(c), axe), mat, min(n, 7 if n > 6 else 6))
    return tour(nom, [(0,-ep/2), (r-bv,-ep/2), (r,-ep/2+bv), (r,ep/2-bv), (r-bv,ep/2), (0,ep/2)], repere(V(c), axe), mat, n)
def tige(a, b, r, mat='fer_noir', nom='Tige', n=6): a, b = V(a), V(b); return tour(nom, [(0,0), (r,0), (r,(b-a).length), (0,(b-a).length)], repere(a, b-a), mat, n)
def plat(a, b, w, e, mat, haut=UZ, nom='Fer'):
    """fer plat de a à b (axe X du repère suivant a-b, épaisseur e selon haut)"""
    a, b = V(a), V(b); d = b-a; M_ = base3((a+b)/2, d, haut); h = V((d.length, w, e))/2
    Vv = [tuple(M_@V((h.x*i, h.y*j, h.z*k))) for k in (-1,1) for i, j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    return maillage(nom, Vv, [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], mat, lisse=30.)
def graiss(p, n, r=.55): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*1.2), (0,r*2.6)], repere(p, n), 'laiton', 6)
def anneau2(nom, C, R0, r, mat, n=40, sec=6, axe=UX):
    F = repere(C, axe); return tuyau(nom, [F@V((R0*math.cos(a), R0*math.sin(a), 0)) for a in np.linspace(0, 2*np.pi, n+1)], r, mat, lisse=False, n=sec, bouts=False)

C = V((0, 0, 75)); FX = lambda x: base3((x, 0, 75), UY, UX)          # repère du plan de la roue : angle compté de l'arrière (+Y) vers le haut
def pt(a, R_, x=0.): a = math.radians(a); return V((x, R_*math.cos(a), 75+R_*math.sin(a)))
def rad(a): a = math.radians(a); return V((0, math.cos(a), math.sin(a)))
def pol(a, R_): a = math.radians(a); return (R_*math.cos(a), R_*math.sin(a))

CORPS = pivot('corps', (0, 0, 0))
JANTE = pivot('jante', C, CORPS)

# ============================================================ la jante, son bandage, son voile et la couronne
with pris(JANTE):
    tour('Jante', [(70,-4.5), (73.6,-4.5), (73.6,4.5), (70,4.5), (70,.9), (68.3,.7), (68.3,-.7), (70,-.9), (70,-4.5)], repere(C, UX), 'fer_noir', 72)
    tour('Bandage', [(73.4,-4.2), (74.5,-4.2), (75,-3.2), (75,0), (74.55,3.0), (74.1,4.1), (73.4,4.1)], repere(C, UX), 'acier', 72)
    for k in range(48):                                   # stries : la moitié usée est presque effacée
        a = k*7.5
        plat(pt(a, 74.95, -3.4), pt(a+2.4, 74.95, -.2), 1.0, .12, 'fer_noir', rad(a+1.2))
    for s in (1,-1): rivets2([pt(a*15+3, 71.8, s*4.5) for a in range(24)], [V((s,0,0))]*24, .75, 'bronze')
    # couronne intérieure : 180 dents, module 4, les creux face au pignon
    A0 = 32.4
    L = []
    for i in range(180):
        c = A0+1+i*2.
        L += [pol(c-1.0, 36.46), pol(c-.36, 35.6), pol(c+.36, 35.6)]
    plaque('Couronne_int_180', [cercle(0, 0, 39.8, 60), L[::-1]], 1.6, FX(-6.0), 'laiton_mat', 0)
    for k in range(5):                                    # voile : cinq bras ajourés vissés sur la couronne et sur la jante
        a = 72.*k+14
        M5 = FX(-7.1)@Matrix.Rotation(math.radians(a), 4, 'Z')
        plaque('Bras_voile', [[(37.4,-6.2), (41,-6.4), (52,-3.3), (66,-3.6), (72.3,-5.6), (72.3,5.6), (66,3.6), (52,3.3), (41,6.4), (37.4,6.2)], cercle(47.5, 0, 2.3, 10), cercle(58.5, 0, 1.7, 10)], .9, M5, 'fonte', .15)
        for da in (-3.6, 3.6):
            disque('Entretoise', pt(a+da, 71.4, -5.8), UX, 1.25, 2.8, 'acier', 8)
        rivets2([pt(a+da, 71.4, -7.55) for da in (-3.6, 3.6)]+[pt(a+da, 38.3, -7.55) for da in (-6, 6)], [-UX]*4, .95, 'laiton')
    rivets2([pt(a*12+8, 38.4, -5.2) for a in range(30)], [UX]*30, .55, 'acier')

# ============================================================ l'anneau fixe, ses douze galets
GAL = []; GUI = []
ANG_P = (20, 70, 110, 160, 200, 250, 290, 340); ANG_G = (0, 90, 180, 270)
with pris(CORPS):
    ext = []
    for i in range(96):
        a = i*3.75; d = min(abs((a-q+180) % 360-180) for q in ANG_P)
        ext.append(pol(a, 62.5 if d > 6.5 else 68.0 if d < 3.5 else 62.5+5.5*(6.5-d)/3))
    int_ = cercle(0, 0, 56.0, 48)
    for s in (1,-1):
        trous = []
        for k in range(16):
            a = k*22.5+11.25
            if min(abs((a-q+180) % 360-180) for q in ANG_P) > 9:
                trous.append([pol(a-4.2, 58.0), pol(a+4.2, 58.0), pol(a+4.0, 60.6), pol(a-4.0, 60.6)])
        plaque('Anneau', [ext, int_]+trous, 1.0, FX(s*2.7), 'acier' if s > 0 else 'fonte', .18)
        rivets2([pt(k*15+4, 57.2, s*3.2) for k in range(24)], [V((s,0,0))]*24, .55, 'bronze')
    for k in range(12): tige(pt(k*30+45, 59, -2.7), pt(k*30+45, 59, 2.7), .9, 'fer_noir', 'Entretoise_anneau')
for k, a in enumerate(ANG_P):
    p = pt(a, 66.0)
    g = pivot('galet%d' % k, p, CORPS); GAL.append(g)
    with pris(g):
        neuf = k == 5
        tour('Galet', [(1.0,-2.0), (3.6,-2.0), (4.0,-1.6), (4.0,-1.05), (2.2,-.85), (2.2,.85), (4.0,1.05), (4.0,1.6), (3.6,2.0), (1.0,2.0)], repere(p, UX), 'laiton' if neuf else 'bronze', 12)
        for s in (1,-1):
            for j in range(2):
                q = p+V((s*2.05, 0, 0)); d = V((0, math.cos(j*math.pi/2), math.sin(j*math.pi/2)))
                plat(q-d*3.0, q+d*3.0, .55, .25, 'fer_noir', UX)
    with pris(CORPS):
        tige(p+V((-3.9,0,0)), p+V((3.9,0,0)), 1.05, 'acier_poli', 'Axe_galet', 8)
        for s in (1,-1): tour('Ecrou_galet', [(0,-.5), (1.7,-.5), (1.7,.5), (0,.5)], repere(p+V((s*3.5,0,0)), UX), 'acier', 6)
        graiss(p+V((3.9,0,0)), UX, .65)
for k, a in enumerate(ANG_G):
    s = 1 if k % 2 == 0 else -1
    n = rad(a); p = pt(a, 68.6, s*2.9)
    g = pivot('guide%d' % k, p, CORPS, n); GUI.append((g, s))
    with pris(g):
        tour('Guide', [(.5,-.6), (1.8,-.6), (2.0,-.3), (2.0,.3), (1.8,.6), (.5,.6)], repere(p, n), 'bronze', 14)
        for j in range(2):
            d = repere(p, n).to_3x3()@V((math.cos(j*math.pi/2), math.sin(j*math.pi/2), 0))
            plat(p-d*1.4+n*.62, p+d*1.4+n*.62, .4, .2, 'fer_noir', n)
    with pris(CORPS):
        tige(pt(a, 59.5, s*2.9), p+n*1.2, .55, 'acier_poli', 'Axe_guide', 6)
        disque('Chape_guide', pt(a, 60.5, s*2.9), n, 1.5, 3.0, 'fonte', 8)

# ============================================================ le volant sous grille : la réserve
VC = V((0, 0, 57))
vol = tour('Volant', [(0,-2.4), (6,-2.4), (7,-1.0), (29,-.8), (30.5,-1.7), (34.3,-1.7), (35,-1.1), (35,1.1), (34.3,1.7), (30.5,1.7), (29,.8), (7,1.0), (6,2.6), (0,2.6)], repere(VC+UX*1.0, UX), 'acier', 56)
pv = rotor(vol, 50.0, parent=CORPS)
with pris(CORPS): pass
av = set(bpy.data.objects)
for k in range(5):
    a = k*72.; d = rad(a)
    disque('Alesage', VC+d*19+UX*1.9, UX, 4.6, .5, 'fonte', 8)
    disque('Alesage_fond', VC+d*19+UX*2.0, UX, 3.2, .5, 'trou', 8)
rivets2([VC+rad(k*30+9)*32.4+UX*2.7 for k in range(12)], [UX]*12, .8, 'laiton')
plat(VC+rad(96)*9+UX*2.05, VC+rad(96)*27+UX*2.05, 2.2, .2, 'peinture_creme', UX)       # repère d'équilibrage
rivets2([VC+rad(212)*32.5+UX*2.8, VC+rad(219)*32.5+UX*2.8], [UX]*2, 1.3, 'cuivre')     # deux masses rapportées
attacher(set(bpy.data.objects)-av, pv)

with pris(CORPS):
    # carter : ceinture, deux grilles de laiton bosselées, croisillons
    tour('Ceinture', [(36.6,-2.6), (38.0,-2.4), (38.0,5.2), (36.6,5.4), (36.6,-2.6)], repere(VC, UX), 'laiton_mat', 56)
    rivets2([VC+rad(k*22.5+4)*38+UX*(x) for k in range(16) for x in (-1.4, 4.2)], [rad(k*22.5+4) for k in range(16) for x in (0, 1)], .55, 'bronze')
    for x, rr in ((5.9, (13.5, 23.0, 31.5, 37.0)), (-2.9, (20.0, 37.0))):
        for R0 in rr:
            F = repere(VC+UX*x, UX)
            P = []
            for a in np.linspace(0, 2*np.pi, int(R0*.5)+10):
                bos = -1.6*math.exp(-((a-3.9)/.22)**2) if (R0 > 30 and x > 0) else 0
                P.append(F@V(((R0+bos)*math.cos(a), (R0+bos)*math.sin(a), 0)))
            tuyau('Grille_cercle', P, .45, 'laiton', lisse=False, n=4, bouts=False)
    for k in range(10):
        a = k*36+18
        tige(VC+rad(a)*6.0+UX*6.5, VC+rad(a)*37.6+UX*5.7, .42, 'laiton', 'Grille_rayon', 5)
    for k in range(4): tige(VC+rad(k*90+45)*6.0-UX*3.4, VC+rad(k*90+45)*37.4-UX*2.8, .55, 'laiton', 'Grille_rayon_ar', 5)
    # palier avant : bride, roue libre, carré de 22 pour la relance
    disque('Palier', VC+UX*6.6, UX, 7.2, 1.8, 'fonte', 20)
    rivets2([VC+rad(k*60+20)*5.6+UX*7.5 for k in range(6)], [UX]*6, .85, 'acier')
    tour('Roue_libre', [(4.2,0), (4.6,.3), (4.6,3.0), (3.8,3.4), (2.0,3.4), (2.0,4.2), (0,4.2)], repere(VC+UX*7.4, UX), 'laiton', 16)
    boite('Carre_22', VC+UX*13.0, (3.4, 2.2, 2.2), 'acier_poli', .2)
    graiss(VC+UX*8.6+UZ*4.5, UZ, .8)
    disque('Palier_ar', VC-UX*3.8, UX, 6.0, 1.6, 'fonte', 18)
    tige(VC-UX*9.2, VC+UX*7.0, 2.0, 'acier_poli', 'Arbre_volant', 10)
    # carter tenu dans l'anneau
    for a in (-90, -38, -142, 8, 172):
        d = rad(a)
        # point de l'anneau sur le rayon issu du volant
        b = 2*(VC-C).dot(d); c_ = (VC-C).length_squared-57.0**2; t = (-b+math.sqrt(b*b-4*c_))/2
        for s in (1,-1): plat(VC+d*37.2+UX*s*1.6, VC+d*(t+.8)+UX*s*2.6, 2.6, .7, 'fer_noir', UX)
        disque('Attache_carter', VC+d*(t+.3), UX, 1.8, 7.0, 'acier', 8)

# ============================================================ transmission : chaîne 12/48, cônes, pignon de 12
P = pt(32.4, 33.6)
with pris(CORPS):
    # flasques porte-arbre de part et d'autre, tenues au carter et à l'anneau
    for x in (-2.6, .2):
        plaque('Flasque', [[(P.y-6, P.z-5), (P.y+3, P.z-7), (P.y+10, P.z+1), (pt(33,57).y, pt(33,57).z+1), (pt(42,57).y, pt(42,57).z), (P.y-4, P.z+7)], cercle(P.y, P.z, 2.2, 10)], .7, Matrix(((0,0,1,x),(1,0,0,0),(0,1,0,0),(0,0,0,1))), 'fonte', .15)
        for q in (VC+rad(44)*37.0, VC+rad(58)*37.0): plat((x, q.y, q.z), (x, P.y-3, P.z), 2.2, .6, 'fer_noir', UX)
    tige((-7.4, P.y, P.z), (10.6, P.y, P.z), 1.25, 'acier_poli', 'Arbre_secondaire', 10)
    disque('Ecrou_arbre', (10.4, P.y, P.z), UX, 1.9, 1.3, 'laiton', 6); graiss((11.0, P.y, P.z), UX, .7)
# pignon de chaîne 12 sur le volant et 48 sur l'arbre (perpétuels : le volant tourne même à l'arrêt)
def etoile(nom, c, z, pas, mat, trous):
    R_ = pas/2/math.sin(math.pi/z); L = [pol((i+da)*360/z, R_+rr*pas) for i in range(z) for da, rr in ((-.5,-.3), (-.1,.35), (.1,.35))]
    return plaque(nom, [L]+trous(R_), .7, base3(c, UY, UX), mat, 0), R_
o, r12 = etoile('Pignon_12', VC-UX*4.6, 12, 1.27, 'acier', lambda R_: [cercle(0, 0, 1.2, 8)]); rotor(o, 50.0, parent=CORPS)
o, r48 = etoile('Pignon_48', V((-4.6, P.y, P.z)), 48, 1.27, 'acier', lambda R_: [cercle(R_*.58*math.cos(k*1.2566), R_*.58*math.sin(k*1.2566), R_*.2, 10) for k in range(5)]); p48 = rotor(o, 12.5, parent=CORPS)
with pris(CORPS):
    d = (P-VC); u = d.normalized(); w = V((0, -u.z, u.y)); L_ = d.length; be = math.asin((r48-r12)/L_)
    ch = []
    a0 = math.atan2(u.z, u.y)
    for t in np.linspace(a0+math.pi/2+be, a0+3*math.pi/2-be, 8): ch.append(VC+V((0, math.cos(t), math.sin(t)))*r12)
    for t in np.linspace(a0-math.pi/2-be, a0+math.pi/2+be, 14): ch.append(P+V((0, math.cos(t), math.sin(t)))*r48)
    ch = [V((-4.6, q.y, q.z)) for q in ch]
    Q = ch+[ch[0]]; dd_c = np.r_[0, np.cumsum([(b-a).length for a, b in zip(Q, Q[1:])])]; n_ = int(dd_c[-1]/1.27); n_ -= n_ % 2
    q = [V([np.interp(t, dd_c, [p[k] for p in Q]) for k in range(3)]) for t in np.linspace(0, dd_c[-1], n_+1)]
    for i in range(n_):
        a, b = q[i], q[i+1]; u_ = (b-a).normalized(); h_ = UX.cross(u_)
        if i % 2: plat(a+u_*.08, b-u_*.08, .9, .68, 'acier', h_)
        else:
            for s in (1,-1): plat(a-u_*.3+UX*s*.55, b+u_*.3+UX*s*.55, .28, .76, 'fer_noir', h_)
# cône mâle (mené par la chaîne) et cloche femelle (liée au pignon)
male = tour('Cone_male', [(1.8,1.4), (8.0,1.4), (8.0,2.2), (7.4,2.4), (5.6,5.6), (1.8,5.6)], repere((0, P.y, P.z), UX), 'bronze', 24)
pm = rotor(male, 12.5, parent=CORPS)
av = set(bpy.data.objects); tige((-4.6, P.y, P.z), (1.8, P.y, P.z), 2.4, 'fonte', 'Manchon', 10); rivets2([V((1.3, P.y, P.z))+rad(k*90)*5 for k in range(4)], [-UX]*4, .9, 'acier'); attacher(set(bpy.data.objects)-av, pm)
CLOCHE = pivot('cloche', (0, P.y, P.z), CORPS)
with pris(CLOCHE):
    tour('Cloche', [(8.0,4.0), (8.9,4.0), (9.0,4.4), (7.4,7.4), (6.6,7.7), (2.2,7.7), (2.2,6.8), (6.0,6.6), (8.0,4.0)], repere((0, P.y, P.z), UX), 'fonte', 26)
    for k in range(9):
        a = k*40.; plat(V((4.6, P.y, P.z))+rad(a)*8.7, V((7.6, P.y, P.z))+rad(a)*7.3, .9, 1.7, 'fonte', rad(a+90))
    for k in range(3): disque('Jour_cloche', V((7.75, P.y, P.z))+rad(k*120+30)*4.3, UX, 1.4, .25, 'trou', 8)
    disque('Gorge', (8.4, P.y, P.z), UX, 3.2, 1.6, 'laiton', 14)
PIGNON = pivot('pignon', (-6.0, P.y, P.z), CORPS)
with pris(PIGNON):
    pp = meca._developpante(.4, 12)[0]; ca, sa = math.cos(math.radians(32.4)), math.sin(math.radians(32.4))
    plaque('Menant_interne_12', [[(x*ca-y*sa, x*sa+y*ca) for x, y in pp], cercle(0, 0, .9, 8)], 1.7, base3((-6.0, P.y, P.z), UY, UX), 'acier_poli', 0)
    disque('Moyeu_pignon', (-7.2, P.y, P.z), UX, 1.7, .9, 'acier', 8)
with pris(CORPS):
    # fourchette d'embrayage et son levier, câble vers le barillet
    tige((8.4, P.y-3.4, P.z-1), (8.4, P.y-4.6, P.z+13), .7, 'acier', 'Fourchette')
    disque('Axe_fourchette', (8.4, P.y-4.2, P.z+9), UX, 1.5, 2.0, 'laiton', 8)
    plat((3, P.y-4.2, P.z+9), (8.4, P.y-4.2, P.z+9), 1.6, .6, 'fer_noir', UZ); plat((3, P.y-4.2, P.z+9), (3, P.y+4, pt(50,57).z-4), 1.6, .6, 'fer_noir', UX)
    flexible([(8.4, P.y-4.6, P.z+13), (8, P.y-14, P.z+17), (10.5, -4, 118), (11, -2, 112)], .5, 'fer_noir', pas=3.2)
    vapeur((5, P.y, P.z+9), (0, 0, 1), .12, .05, .2, genre='chaleur', parent=CORPS)


# ============================================================ les deux trains visibles au flanc droit : came centrifuge et échappement du barillet
def roue_vue(nom, m, z, x, y, zz, phase, tours, mat, bras=5):
    """roue dentée légère (quatre points par dent, dent 0 sur +Y local), ajourée, inscrite au registre du contrôle"""
    rp = m*z/2; L = [pol((i+da)*360/z, rp+rr*m) for i in range(z) for da, rr in ((-.32,-1.2), (-.14,.95), (.14,.95), (.32,-1.2))]
    trous = [cercle(0, 0, max(.6, rp*.14), 8)]
    if z > 20:
        r0, r1 = rp*.34, rp-2.1*m
        for k in range(bras):
            a0, a1 = k*360/bras+11, (k+1)*360/bras-11
            trous.append([pol(a, r1) for a in np.linspace(a0, a1, 4)]+[pol((a0+a1)/2, r0)])
    Mx = base3((x, y, zz), UY, UX); o = plaque(nom, [L]+trous, .9, Mx@Matrix.Rotation(phase, 4, 'Z'), mat, 0)
    r = anim.rotor(o, tours); meca.ENGRENAGES.append(dict(o=o, m=m, z=z, ep=.9, tours=tours, M=Mx.copy()))
    with pris(r):
        disque('Moyeu_roue', (x+.55, y, zz), UX, max(.9, rp*.24), .5, 'bronze' if z > 20 else 'acier', 8)
def prise(y, zz, ph, m, z1, z2, ang):
    a = math.radians(ang); e = m*(z1+z2)/2
    return y+e*math.cos(a), zz+e*math.sin(a), a+math.pi+math.pi/z2+(a-ph)*z1/z2
with pris(CORPS):
    # came : arbre du volant (30) -> 44 portant la came ; même axe, pignon de 12 -> masselottes (36)
    y1, z1_, p1 = prise(0., 57., 0., .4, 30, 44, 235); w1 = -50.*30/44
    y2, z2_, p2 = prise(y1, z1_, 0., .4, 12, 36, -20); w2 = -w1*12/36
    roue_vue('Came_menante_30', .4, 30, 9.1, 0, 57, 0, 50.0, 'laiton')
    roue_vue('Came_menee_44', .4, 44, 9.1, y1, z1_, p1, w1, 'laiton', 6)
    roue_vue('Came_pignon_12', .4, 12, 10.8, y1, z1_, 0, w1, 'acier')
    roue_vue('Came_regul_36', .4, 36, 10.8, y2, z2_, p2, w2, 'bronze', 4)
    plaque('Pont_came', [[(-3.4, 58.5), (y1-3.0, z1_+1.0), (y1-1.0, z1_-3.2), (y2+1.0, z2_-2.8), (y2+2.8, z2_+1.0), (y1+2, z1_+2.6), (3.0, 55)]], .8, Matrix(((0,0,1,7.5),(1,0,0,0),(0,1,0,0),(0,0,0,1))), 'fer_noir', .1)
    for yy, zz in ((y1, z1_), (y2, z2_)):
        tige((7.0, yy, zz), (12.0, yy, zz), .7, 'acier_poli', 'Axe_came', 8); disque('Ecrou_came', (12.0, yy, zz), UX, 1.2, .8, 'laiton', 6)
    for yy, zz in ((y2+1.6, z2_+.4), (-2.4, 57.5)): graiss((8.2, yy, zz), UX, .6)
    # échappement du barillet : 30 sur le tambour -> pignon de 12
    yb, zb, pb = prise(12.5, 116.5, 0., .4, 30, 12, -20)
    roue_vue('Barillet_roue_30', .4, 30, 8.6, 12.5, 116.5, 0, .25, 'laiton')
    roue_vue('Barillet_pignon_12', .4, 12, 8.6, yb, zb, pb, -.625, 'acier')
    tige((5.0, yb, zb), (9.6, yb, zb), .6, 'acier_poli', 'Axe_echappement', 8); disque('Ecrou_ech', (9.6, yb, zb), UX, 1.0, .7, 'laiton', 6)
    plat((5.6, 12.5, 116.5), (5.6, yb, zb), 2.4, .9, 'fer_noir', UX)

# ============================================================ le casier : dix-huit fentes au flanc droit
YC = [-22.6+7.6*i for i in range(6)]; ZC = [106.0, 101.6, 97.2]
CLAP = []; vides = {1, 4, 9, 14, 17}
with pris(CORPS):
    boite('Casier', (3.0, -3.6, 101.6), (11.6, 47.0, 14.6), 'laiton_mat', .5)
    boite('Corniche_casier', (3.2, -3.6, 109.4), (12.8, 48.6, 1.3), 'laiton', .35)
    boite('Socle_casier', (3.2, -3.6, 94.2), (12.8, 48.6, 1.2), 'fer_noir', .3)
    for y in (-26.6, 19.4): tige((0, y*.92, 94), (0, y*.55, 87.5 if abs(y) > 20 else 92), 1.0, 'fer_noir', 'Jambe_casier')
    for y in (-24, 16):
        for s in (1,-1): plat((s*2.4, y, 109.5), (s*2.6, pt(70 if y > 0 else 108, 57).y, pt(70 if y > 0 else 108, 57).z+1), 1.8, .6, 'fer_noir', UX)
    rivets2([V((8.85, y, z)) for y in (-26.2, 19.0) for z in (96, 99.5, 103, 107.5)], [UX]*8, .45, 'bronze')
    n = 0
    for j, z in enumerate(ZC):
        for i, y in enumerate(YC):
            n += 1; l = 7.0 if n != 7 else 7.5; h = 2.7 if n != 7 else 3.5
            boite('Fente', (8.85, y, z+.35), (.2, l, h), 'trou', .03, sans='-x')
            boite('Levre', (9.1, y, z-h/2+.2), (.8, l+.3, .45), 'laiton', .1)
            boite('Numero', (8.9, y, z-h/2-.55), (.25, 2.8, 1.0), 'email_blanc', .05, sans='-x')
            texte(str(n), base3((9.035, y, z-h/2-.55), UY, UX), .85, 'encre_rouge' if n in (7, 12) else 'encre')
            if n-1 in vides:     # clapet retombé
                plaque('Clapet', [rectangle(l-.7, h-.5), cercle(0, 0, .35, 6)], .22, base3((8.98, y, z+.35), UY, UX), 'cuivre' if n == 9 else 'laiton', .05)
                tige((8.98, y-l/2+.3, z+h/2+.25), (8.98, y+l/2-.3, z+h/2+.25), .22, 'acier', 'Charniere', 5)
            elif n != 1:
                q = V((9.3, y+rg.uniform(-.4,.4), z+.2))
                tige(q-UY*2.9, q+UY*2.9, 1.05, ['fer_blanc','cuivre','zinc','fer_blanc'][n % 4], 'Etui', 7)
                disque('Bague_etui', q+UY*2.3, UY, 1.22, .5, 'laiton', 6)
    for k, y in enumerate((-18.8, -3.6, 11.6)): tige((9.0, y, 95), (9.0, y, 108.8), .28, 'fer_noir', 'Montant', 5)
PLI = pivot('pli', (10.0, YC[0], ZC[0]+.2), CORPS)
with pris(PLI):
    q = V((10.0, YC[0], ZC[0]+.2)); tige(q-UY*3.0, q+UY*3.0, 1.08, 'porcelaine', 'Pli', 10)
    for s in (1,-1): disque('Bouchon_pli', q+UY*s*3.0, UY, 1.25, .7, 'laiton', 8)
    disque('Cachet', q+UX*1.02, UX, .65, .2, 'peinture_rouge', 8)

# ============================================================ le buste, le barillet, la tête
with pris(CORPS):
    tour('Selle_buste', [(0,0), (6.5,0), (6.5,1.0), (4.0,2.0), (0,2.0)], repere((8.0, -3, 109.6), UZ), 'fer_noir', 14)
    tour('Torse', [(3.2,0), (4.4,1.2), (5.0,3.6), (4.2,5.6), (2.4,6.4), (0,6.4)], repere((8.4, -3, 110.8), UZ), 'laiton', 18)
    tige((0.5, -5, 114), (16, -5, 114), 1.6, 'fonte', 'Palonnier_epaules', 10)
    anneau2('Ceinture_torse', (8.4, -3, 114.4), 4.9, .45, 'bronze', 22, 5, UZ)
    plaque('Plastron', [rectangle(4.6, 4.2, .8)], .35, base3((8.4, -7.85, 114.2), UX, -UY), 'peinture_rouge', .08)
    texte('PLI', base3((8.4, -8.08, 114.2), UX, -UY), 1.9, 'peinture_creme')
    # barillet des bras, remonté par le galet du haut (roulette de friction)
    pg = pt(70, 66.0)
    disque('Barillet', (4.6, 12.5, 116.5), UX, 6.0, 4.4, 'laiton_mat', 20)
    anneau2('Cercle_barillet', (3.0, 12.5, 116.5), 6.1, .28, 'fer_noir', 16, 4)
    disque('Chapeau_barillet', (10.2, 12.5, 116.5), UX, 2.0, 1.4, 'acier', 6); tige((6.6, 12.5, 116.5), (10.0, 12.5, 116.5), .9, 'acier_poli', 'Axe_barillet', 8)
    plat((3, 9, 109), (4, 12.5, 116.5), 3.0, .8, 'fer_noir', UX); plat((4, 12.5, 116.5), (4.6, 7, 112), 2.0, .6, 'fer_noir', UX)
    tige((3.0, 12.5, 116.5), (3.0, pg.y, pg.z-4.6), .7, 'acier', 'Arbre_friction')
    disque('Roulette', (1.4, pg.y, pg.z-5.0), UX, 1.25, 2.2, 'fer_noir', 10)
    flexible([(4.6, 8, 120), (7, 3, 122), (12, -1, 118), (15, -4, 115.5)], .45, 'cuivre', pas=2.4)
    flexible([(3.0, 8, 113), (1.8, 2, 117.5), (1.4, -4, 115.5)], .45, 'cuivre', pas=2.4)
COU = pivot('cou', (9.5, -3.5, 117.5), CORPS)
H = V((10.5, -8.5, 126.8))
with pris(COU):
    tour('Col', [(2.0,0), (2.6,.4), (1.7,1.0), (2.2,1.6), (1.7,2.2), (2.2,2.8), (1.7,3.4), (2.0,4.2)], repere((9.6, -3.6, 117.0), H-V((9.6,-3.6,117))), 'fer_noir', 12)
    disque('Collier_repare', (9.8, -3.85, 119.2), H-V((9.6,-3.6,117)), 2.75, 1.0, 'cuivre', 10)
    boite('Oreille_collier', (12.6, -3.8, 119.2), (1.6, 1.2, 1.0), 'cuivre', .2); rivets2([V((13.5,-3.8,119.2))], [UX], .7, 'acier')
TETE = pivot('tete', (10.0, -5.5, 120.5), COU)
with pris(TETE):
    tour('Crane', [(0,-7.4), (4.4,-7.0), (6.6,-5.0), (7.8,-2.0), (8.4,.6), (8.2,3.2), (6.8,5.6), (4.0,7.0), (0,7.6)], repere(H, UZ), 'laiton', 26)
    anneau2('Couture', H+UZ*.6, 8.4, .4, 'bronze', 28, 5, UZ)
    rivets2([H+V((8.6*math.cos(a), 8.6*math.sin(a), -.5)) for a in np.linspace(.2, 2*np.pi+.2, 15)[:-1]], [V((math.cos(a), math.sin(a), 0)) for a in np.linspace(.2, 2*np.pi+.2, 15)[:-1]], .42, 'fer_noir')
    # deux optiques inégales, la grande sous une paupière
    for dx, dz, r, nom in ((3.3, 1.5, 2.75, 'G'), (-3.0, 1.0, 2.0, 'P')):
        o = H+V((dx, -7.6, dz))
        tour('Optique_'+nom, [(r*1.05,-1.8), (r*1.2,0), (r*1.25,1.3), (r*1.05,1.7), (r*.86,1.5), (r*.82,.7)], repere(o, -UY), 'fer_noir', 18)
        tour('Bague_'+nom, [(r*1.22,.6), (r*1.36,.75), (r*1.36,1.15), (r*1.24,1.3)], repere(o, -UY), 'bronze', 18)
        tour('Lentille_'+nom, [(r*.86,.8), (r*.6,1.05), (0,1.15)], repere(o, -UY), 'trou', 14)
        anneau2('Iris_'+nom, o+V((0, -1.2, 0)), r*.56, r*.11, 'verre_ambre', 14, 4, UY)
        tour('Pupille_'+nom, [(r*.27,-.2), (r*.24,.25), (0,.35)], repere(o+V((-.14*r, -1.3, -.05*r)), -UY), 'lueur', 12)
        disque('Reflet_'+nom, o+V((.3*r, -1.45, .32*r)), -UY, r*.11, .2, 'email_blanc', 6)
    tuyau('Paupiere', [H+V((3.3+3.6*math.cos(a), -8.9, 1.5+3.6*math.sin(a))) for a in np.linspace(.25, 2.75, 10)], .65, 'fer_noir', lisse=False, n=6)
    plat(H+V((-5.2, -8.4, 3.3)), H+V((-1.2, -8.7, 4.0)), .9, .5, 'fer_noir', -UY)
    plat(H+V((.0, -8.0, 2.6)), H+V((.3, -8.6, -1.8)), .9, .8, 'bronze', -UY)
    # bouche à trois lames et mentonnière vissée
    plaque('Mentonniere', [rectangle(6.6, 3.0, 1.2)], .5, base3(H+V((.2, -7.35, -3.4)), UX, V((0,-1,-.28))), 'laiton_mat', .12)
    for k in (-1, 0, 1): boite('Lame_bouche', H+V((.2+k*1.7, -7.8, -3.5)), (1.0, .35, 2.0), 'trou', .06)
    rivets2([H+V((-2.9, -7.65, -3.4)), H+V((3.3, -7.65, -3.4))], [-UY]*2, .5, 'acier')
    # casquette de tôle rouge à visière, insigne ; rapiéçage
    tour('Calot', [(7.0,0), (7.2,1.2), (6.6,3.4), (4.4,4.3), (0,4.5)], repere(H+V((0,.4,5.2)), V((.12,.08,1))), 'peinture_rouge', 22)
    anneau2('Jonc_calot', H+V((0,.4,5.6)), 7.15, .4, 'laiton', 26, 5, V((.12,.08,1)))
    plaque('Visiere', [[(-6.0,0), (-4.6,3.2), (-1.8,4.8), (1.8,4.8), (4.6,3.2), (6.0,0), (3,1.0), (-3,1.0)]], .35, base3(H+V((.2,-6.2,5.6)), UX, V((0,.3,1)))@Matrix.Rotation(math.pi, 4, 'Z'), 'peinture_noire', .08)
    disque('Insigne', H+V((.4, -6.9, 7.3)), V((0,-1,.25)), 1.35, .5, 'laiton', 8)
    plaque('Rapiece', [rectangle(4.2, 4.6, .9)], .3, base3(H+V((8.15, 1.0, -1.0)), UY, UX), 'fer_blanc', .08)
    rivets2([H+V((8.4, 1.0+a*1.5, -1.0+b*1.6)) for a in (-1,1) for b in (-1,1)], [UX]*4, .4, 'fer_noir')
    for s, r in ((1, 2.1), (-1, 1.8)):
        disque('Charniere_oreille', H+V((s*8.5, -.5, 1.0)), UX, r, 1.1, 'bronze', 10)
    tige(H+V((-6.5, 2.0, 3.5)), H+V((-10.0, 5.0, 12.0)), .25, 'acier_poli', 'Antenne_drapeau', 5)
    plaque('Fanion', [[(0,0), (5,1.6), (0,3.2)]], .2, base3(H+V((-9.9, 4.9, 11.9)), UY, -UX), 'peinture_rouge', .03)

bpy.context.view_layer.update()
for o in TETE.children: o.matrix_local = Matrix.Scale(1.13, 4)@o.matrix_local
H = V((10.0, -5.5, 120.5))+(H-V((10.0, -5.5, 120.5)))*1.13

# ============================================================ les bras à câbles et leurs pinces plates
BRAS = {}
def bras(nom, S, E, G, mat):
    S, E, G = V(S), V(E), V(G)
    ep = pivot('epaule_'+nom, S, CORPS); co = pivot('coude_'+nom, E, ep)
    d = (E-S).normalized(); f = (G-E).normalized(); axe = d.cross(f).normalized()
    with pris(ep):
        disque('Epaule', S, axe, 2.5, 3.4, 'bronze', 14); rivets2([S+axe*1.8], [axe], 1.0, 'acier')
        for s in (1,-1): plat(S+axe*s*1.05, E+axe*s*1.05, 1.7, .55, mat, axe)
        tige(S+d*5+axe*1.0, S+d*5-axe*1.0, .6, 'acier', 'Entretoise_bras')
        tuyau('Cable', [S+V((0,0,1.6)), S+d*7+d.orthogonal().normalized()*2.6, E+V((0,0,.6))], .28, 'fer_noir', n=4)
    with pris(co):
        disque('Coude', E, axe, 1.9, 3.8, 'laiton', 12); rivets2([E+axe*2.0, E-axe*2.0], [axe, -axe], .8, 'acier')
        Wp = G-f*5.5
        tige(E, Wp, 1.05, mat, 'Avant_bras', 8); disque('Manchon_bras', E+f*4.5, f, 1.9, 2.8, 'peinture_rouge', 10)
        disque('Poignet', Wp, f, 1.55, 1.6, 'fer_noir', 10)
        lat = f.orthogonal().normalized()
        if abs(lat.z) < .7: lat = f.cross(UZ).normalized()
        lat = f.cross(lat.cross(f)).normalized()
        for s in (1,-1):
            a, b, c = Wp+lat*s*1.0, Wp+f*3.0+lat*s*2.8, G+f*2.2+lat*s*1.1
            plat(a, b, 2.4, .7, 'fer_noir', lat); plat(b, c, 3.4, .55, 'acier_poli', lat)
        tuyau('Cable_pince', [E+V((0,0,1.4)), E+f*6+V((0,0,2.2)), Wp+V((0,0,.8))], .25, 'fer_noir', n=4)
    BRAS[nom] = (ep, co, S, E, G)
bras('d', (16.6, -5, 114), (20.0, -13, 100.5), (13.0, -24, 105.0), 'acier')
bras('g', (0.4, -5, 114), (-1.2, -18, 106), (-1.6, -30, 113.5), 'acier')

# timbre : deux coups devant le poste ; le bras gauche tient le marteau
with pris(CORPS):
    tb = V((-.6, -38.0, 109.5))
    tour('Timbre', [(0,3.6), (2.4,3.2), (4.0,1.8), (4.6,0), (5.1,-.4), (4.7,-.5), (3.6,.2), (0,.6)], repere(tb, V((0,.25,1))), 'bronze', 22)
    disque('Bouton_timbre', tb+V((0,.9,3.9)), V((0,.25,1)), 1.0, 1.0, 'acier', 8)
    tige(tb+V((0,.1,.6)), (-1.0, -27, 101), .8, 'fer_noir', 'Col_timbre')
    tige((-1.0, -27, 101), (0, -24, 95), .8, 'fer_noir', 'Col_timbre')
g_ep, g_co, gS, gE, gG = BRAS['g']
with pris(g_co):
    tige(gG-V((0,.3,0)), gG+V((0,-4.5,-.6)), .35, 'acier_poli', 'Manche_marteau', 5); disque('Marteau', gG+V((0,-5.0,-.8)), UY, 1.1, 2.0, 'acier', 8)

# ============================================================ les sacoches de mailles sur cadre de fer
def sacoche(s):
    x0, x1 = 11.5, 39.0; yc, zc = 27.0, 47.0
    def fn(u, v):
        t = u*2*np.pi; c, sn = np.cos(t), np.sin(t)
        y = yc+np.sign(c)*np.abs(c)**.25*19.0*(1-.07*(v-.5)**2)
        z = zc+np.sign(sn)*np.abs(sn)**.25*14.0
        k = v*2-1; e = 1-np.abs(k)**8*.1
        y = yc+(y-yc)*e; z = zc+(z-zc)*e
        g = 1.8*np.cos(k*1.45)*(np.sin(t) < .3)*(1 if s > 0 else 1.8)
        x = x0+(x1-x0-2)*v+g*(v > .5)*np.maximum(-sn, 0)
        z = z-g*.8*np.maximum(-sn, 0)
        return np.c_[s*x, y, z]
    nu, nv = 28, 8
    u_, v_ = np.meshgrid(np.arange(nu)/nu, np.linspace(0, 1, nv), indexing='ij'); Pn = fn(u_.ravel(), v_.ravel())
    F_ = [(i*nv+j, ((i+1) % nu)*nv+j, ((i+1) % nu)*nv+j+1, i*nv+j+1) for i in range(nu) for j in range(nv-1)]
    maillage('Sacoche', Pn, [f[::-1] for f in F_] if s > 0 else F_, 'mailles', lisse=50)
    for x in (x0+.3, x1-2.3):       # fonds rigides de tôle
        cont = [(np.sign(math.cos(t))*abs(math.cos(t))**.25*19.0*.935, np.sign(math.sin(t))*abs(math.sin(t))**.25*14.0*.935) for t in np.linspace(0, 2*np.pi, 24, endpoint=False)]
        plaque('Fond_sacoche', [cont], .7, base3((s*x, yc, zc), UY, UX*s), 'fer_noir' if x < 20 else 'tole', .1)
    for yy in (yc-17.2, yc+17.2):   # cadre de fer
        for zz in (zc-12.6, zc+12.6): tige((s*x0, yy, zz), (s*(x1-1.4), yy, zz), .9, 'fer_noir', 'Cadre_sac')
        tige((s*(x1-1.4), yy, zc-12.6), (s*(x1-1.4), yy, zc+12.6), .9, 'fer_noir', 'Cadre_sac')
    for zz in (zc-12.6, zc+12.6): tige((s*(x1-1.4), yc-17.2, zz), (s*(x1-1.4), yc+17.2, zz), .9, 'fer_noir', 'Cadre_sac')
    # rabat bombé, deux sangles de tôle et serrures
    prof = [(s*(x0-.3), zc+13.6), (s*(x0+3), zc+15.6), (s*(x1-8), zc+16.4), (s*(x1-2), zc+15.2), (s*(x1+.2), zc+11), (s*(x1+.3), zc+4)]
    balayage('Rabat', [V((x, yc, z)) for x, z in prof], [(-19.8,-.3), (19.8,-.3), (19.8,.35), (-19.8,.35)], 'peinture_rouge' if s > 0 else 'tole_rouillee', haut=UZ) if False else None
    for (xa, za), (xb, zb) in zip(prof, prof[1:]):
        xm, zm = (xa+xb)/2, (za+zb)/2; dd = V((xb-xa, 0, zb-za)); nn = V((-dd.z, 0, dd.x))*(1 if s > 0 else -1)
        if nn.z < -.01 or nn.x*s < -.01: nn = -nn
        plat(V((xa, yc, za)), V((xb, yc, zb))+dd.normalized()*.4, 39.0, .6, 'peinture_rouge' if s > 0 else 'peinture_verte', nn.normalized())
    for yy in (yc-11, yc+11):
        for (xa, za), (xb, zb) in zip(prof, prof[1:]):
            dd = V((xb-xa, 0, zb-za)); nn = V((-dd.z, 0, dd.x)).normalized()
            if nn.z < -.01 or nn.x*s < -.01: nn = -nn
            plat(V((xa, yy, za))+nn*.5, V((xb, yy, zb))+nn*.5+dd.normalized()*.3, 2.6, .5, 'fer_noir', nn)
        disque('Fermoir', (s*(x1+1.2), yy, zc+4), UX, 1.9, 1.2, 'laiton', 8)
        rivets2([V((s*(x1+.9), yy, zc+9))], [V((s,0,0))], .9, 'bronze')
    rivets2([V((s*(x1-.6), y, z)) for y in (yc-17, yc-6, yc+6, yc+17) for z in (zc-12.6, zc+12.6)], [V((s,0,0))]*8, .9, 'bronze')
with pris(CORPS):
    sacoche(1); sacoche(-1)
    # porte-sacoche droit : au carter ; gauche : au bout de l'arbre du volant, à travers l'œil du voile
    for s, xa in ((1, 5.4), (-1, -8.8)):
        for yy, zz in ((14, 58), (40, 58), (14, 36)):
            d0 = V((s*abs(xa), 0 if s < 0 else (VC+V((0,yy,zz-57)).normalized()*36.6).y, 57 if s < 0 else (VC+V((0,yy,zz-57)).normalized()*36.6).z))
            tige(d0, (s*12.0, yy, zz), .95, 'fer_noir', 'Bras_porte_sac')
    disque('Moyeu_porte_sac', VC-UX*9.0, UX, 3.6, 2.0, 'fonte', 14); rivets2([VC-UX*10.1+rad(k*90+45)*2.4 for k in range(4)], [-UX]*4, .7, 'laiton')
    # étuis de réserve qui dépassent du rabat droit ; rapiéçage du sac gauche
    for k in range(3):
        a = V((21+k*4.6, 9.5, 57)); b = a+V((0, -4.6-k*.7, 5.0))
        tige(a, b, 1.6, ['fer_blanc','zinc','cuivre'][k], 'Etui_reserve', 8); disque('Bouchon_res', b, b-a, 1.85, .9, 'laiton', 8)
    plaque('Rapiece_sac', [rectangle(13, 10, 1.5)], .4, base3((-37.15, 33, 42), UY, -UX)@Matrix.Rotation(.18, 4, 'Z'), 'tole_rouillee', .1)
    rivets2([V((-37.45, 33+a*5, 42+b*3.6)) for a in (-1,1) for b in (-1,1)], [-UX]*4, .8, 'acier')
    # le flanc droit raclé : arcs au métal nu sur le patin de bas de sac
    boite('Semelle_raclee', (38.2, 27, 32.6), (2.2, 40, 4.2), 'acier', .5)
    for k, (yy, rr) in enumerate(((13, 7), (20, 10), (29, 8.5), (37, 11), (24, 5))):
        tuyau('Arc_raclure', [V((39.3, yy+rr*math.cos(a), 28.5+k*.35+rr*.55*math.sin(a))) for a in np.linspace(.75, 2.3, 7)], .2, 'acier_poli', lisse=False, n=4)
    plaque_id((39.6, 27, 50.5), UX, [('GUICHET', 2.0), ('PLI  07', 2.4)], 15, 7)

# ============================================================ béquille, lanterne, burette, plaque de fonderie
PB = V((9.0, -14.0, 34.0)); ds = V((0, 1, -.15)).normalized(); dd_ = V((59.1, 0, -10.4)).normalized()
QB = ds.rotation_difference(dd_)
BEQ = pivot('bequille', PB, CORPS)
with pris(CORPS):
    disque('Charniere_bequille', PB, UX, 3.0, 2.4, 'fonte', 12)
    for dz_, yy in ((-13, -10), (6, 4)): plat((3.0, -14+yy*.3, 34), (3.2, yy, 34+dz_), 3.0, .8, 'fer_noir', UX)
    tige((2.4, -14, 34), (10.4, -14, 34), 1.3, 'acier_poli', 'Axe_bequille', 8)
    disque('Came_loquet', (9.0, -14, 37.6), UX, 1.6, 1.6, 'laiton', 8)
o0 = PB+UX*1.6; bout = o0+ds*34; COURSE = 26.0      # deux tubes : repliée 34 cm sous la sacoche, sortie 60 cm
BEQT = pivot('bequille_tige', o0, BEQ)
with pris(BEQ):
    disque('Oeil_bequille', o0, UX, 2.6, 1.6, 'acier', 12)
    tige(o0, o0+ds*30, 1.7, 'acier', 'Jambe_bequille', 8); disque('Bague_bequille', o0+ds*29, ds, 2.3, 2.0, 'laiton', 10)
with pris(BEQT):
    tige(o0+ds*2, bout, 1.15, 'acier_poli', 'Tige_bequille', 8)
    ressort(o0+ds*30.2, o0+ds*33, 1.9, .35, 3, 'fer_noir')
    disque('Butee_ressort', o0+ds*33.2, ds, 2.5, .8, 'acier', 10)
    nn = QB.inverted()@V((-math.sin(math.radians(18)), 0, math.cos(math.radians(18))))
    tour('Patin', [(0,-1.2), (3.6,-1.2), (4.2,-.6), (3.0,.8), (1.2,1.6), (0,1.6)], repere(bout, nn), 'fonte', 14)
with pris(CORPS):
    # lanterne de course à l'avant de l'anneau
    lp = V((9.0, -48.0, 93.0))
    tige(pt(160, 58, 2.8), lp+V((0, 2.5, 0)), .9, 'fer_noir', 'Potence_lanterne')
    tour('Lanterne', [(1.0,-3.4), (3.6,-2.6), (4.4,0), (4.7,3.0), (5.1,3.6), (4.2,3.8), (3.8,3.0)], repere(lp, -UY), 'laiton', 18)
    tour('Vitre_lanterne', [(3.9,3.2), (2.6,4.0), (0,4.4)], repere(lp, -UY), 'lampe', 14)
    for a in (0, 90): d = V((math.cos(math.radians(a)), 0, math.sin(math.radians(a)))); tige(lp+V((0,-4.7,0))-d*4.4, lp+V((0,-4.7,0))+d*4.4, .3, 'fer_noir', 'Garde')
    tour('Cheminee_lanterne', [(1.4,0), (1.4,2.2), (2.2,2.6), (0,3.6)], repere(lp+V((0,-1,3.8)), UZ), 'fer_noir', 10)
    lampe(lp+V((0,-6,0)), 45, portee=7, d=(0,-1,-.25), angle=110, parent=CORPS)
    lampe(H+V((0,-12,0)), 6, portee=1.5, parent=CORPS)
    # burette au flanc, prête pour les galets
    bp = V((7.2, 36.0, 66.0))
    tour('Burette', [(0,0), (3.4,0), (3.4,6.0), (2.0,8.0), (.9,8.4), (.9,9.6), (0,9.6)], repere(bp, UZ), 'cuivre', 14)
    tuyau('Bec_burette', [bp+UZ*8.6, bp+V((0,3.5,12.0)), bp+V((0,8.0,12.6))], .35, 'laiton', n=5)
    anneau2('Collier_burette', bp+UZ*3, 3.6, .45, 'fer_noir', 16, 4, UZ)
    plat(bp+V((0,0,3)), (3.0, 31, 66), 1.6, .6, 'fer_noir', UZ); plat((3.0, 31, 66), pt(-12, 57, 2.6), 1.6, .6, 'fer_noir', UX)
    plaque_id((3.55, pt(128, 59.3).y, pt(128, 59.3).z), UX, [('PROPRIÉTÉ', 1.0), ('DE LA FONDERIE', .8)], 11, 4.2, haut=rad(128))
    plaque('Rapiece_anneau', [[pol(a, 57) for a in np.linspace(226, 246, 7)]+[pol(a, 61.6) for a in np.linspace(246, 226, 7)]], .6, FX(3.55), 'cuivre', .1)
    rivets2([pt(a, r, 3.9) for a in (229, 243) for r in (58.2, 60.4)], [UX]*4, .7, 'acier')

# ============================================================ ancres
ancre('regard', H+V((0,-10,1)), (0,-1,0), parent=TETE)
ancre('prise_volant', VC+UX*15, (1,0,0), parent=CORPS)
ancre('interaction', VC+UX*16, (1,0,0), parent=CORPS, action='relancer')
ancre('prise_plis', (12, -3.6, 101.6), (1,0,0), parent=CORPS, fentes=18)
ancre('main', BRAS['d'][4], (1,0,0), parent=BRAS['d'][1], cote='droite')

# ============================================================ mouvement
def lerp(t, K):
    """interpolation douce entre clés [(t, valeur)...]"""
    for (a, va), (b, vb) in zip(K, K[1:]):
        if a <= t <= b:
            u = (t-a)/(b-a); u = u*u*(3-2*u); return V(va).lerp(V(vb), u)
    return V(K[-1][1])
def bras_vers(nom, G):
    ep, co, S, E, G0 = BRAS[nom]
    l1, l2 = (E-S).length, (G0-E).length; G = V(G)
    if (G-S).length > (l1+l2)*.995: G = S+(G-S).normalized()*(l1+l2)*.995
    E1 = cinematique2(S, G, l1, l2, (E-S)-(G0-S)*(E-S).dot(G0-S)/(G0-S).length_squared)
    orienter(ep, S, E, S, E1); orienter(co, E, G0, E1, G)
def debraye(d=.9): placer(CLOCHE, dx=d)
def roule(t):          # un tour de jante (4,71 m) : le seul bouclage exact
    tourner(JANTE, x=360*t); tourner(PIGNON, x=5400*t); tourner(CLOCHE, x=5400*t)
    for g in GAL: tourner(g, x=6480*t)
    for g, s in GUI: tourner(g, z=s*12600*t)
def corps(roulis=0., lacet=0., dz=0.):
    CORPS.matrix_local = Matrix.Translation((0, 0, dz))@Matrix.Rotation(math.radians(lacet), 4, 'Z')@Matrix.Rotation(math.radians(roulis), 4, 'Y')
def repos(t):
    bras_vers('d', BRAS['d'][4]+V((.5*onde(t,2), 1.0*onde(t,1,.3), .8*onde(t,2,.1))))
    bras_vers('g', gG+V((0, .7*onde(t,1,.5), .7*onde(t,2))))
    tourner(COU, z=16*onde(t), x=3*onde(t,2)); tourner(TETE, z=12*onde(t,1,-.08), y=5*onde(t,2,.2))
    corps(1.0+.35*onde(t,3), 7*onde(t)); debraye()
def marche(t):
    roule(t); t = (t*5) % 1.
    bras_vers('d', BRAS['d'][4]+V((0, .5*onde(t,2), .5*onde(t,2,.25))))
    bras_vers('g', gG+V((0, .4*onde(t,2), .4*onde(t,2,.4))))
    tourner(COU, x=7+1.5*onde(t,2)); tourner(TETE, x=-3+1.2*onde(t,2,.3))
    corps(.5*onde(t), 0, .35*max(0, onde(t,2)))
def travail(t):
    debraye()
    home = V((10.0, YC[0], ZC[0]+.2)); prise = home+V((1.6,0,0))
    G0 = BRAS['d'][4]
    sortie = home+V((11, 0, 0)); poste = V((24.0, -40.0, 100.0))
    K = [(0, G0), (.16, prise), (.24, prise), (.36, sortie+V((1.6,0,0))), (.55, poste), (.66, poste), (.8, sortie+V((1.6,0,0))), (.9, prise), (1, G0)]
    G = lerp(t, K); bras_vers('d', G)
    if .2 <= t <= .9:
        d = G-prise; PLI.matrix_local = Matrix.Translation(d)@Matrix([list(r) for r in PLI['repos']])
    bras_vers('g', gG)
    k = math.sin(math.pi*t)
    tourner(COU, z=-4*k+28*k*k, x=10*k); tourner(TETE, z=14*k*k)
    corps(1.0*k, 0, .2*max(0, onde(t,2)))
def parle(t):
    coup = max(0, math.sin(math.pi*(t-.08)/.14))**2 if .08 < t < .22 else max(0, math.sin(math.pi*(t-.32)/.14))**2 if .32 < t < .46 else 0
    arme = math.sin(math.pi*min(1, t/.6))**2 if t < .6 else 0
    bras_vers('g', gG+V((0,0,3.0*arme))+V((0,-2.6,-2.0))*coup)
    bras_vers('d', BRAS['d'][4]+V((3*arme, -3*arme, 2*arme)))
    tourner(COU, x=-9*coup+4*arme, z=8*onde(t)); tourner(TETE, y=13*onde(t,1,.1)*math.sin(math.pi*t), x=-8*coup)
    corps(1.0, 4*onde(t), 0); debraye()
def froid(t):
    bras_vers('d', (13.0+.2*onde(t), -14, 103.5+.3*onde(t)))
    bras_vers('g', (-1.5, -19, 110+.3*onde(t,1,.3)))
    tourner(COU, x=20+2*onde(t), z=-10); tourner(TETE, x=14, y=10)
    BEQ.matrix_local = Matrix([list(r) for r in BEQ['repos']])@QB.to_matrix().to_4x4()
    BEQT.matrix_local = Matrix([list(r) for r in BEQT['repos']])@Matrix.Translation(ds*COURSE)
    corps(18+.25*onde(t), -6, 0); debraye()
def peur(t):
    bras_vers('d', (18, -18, 112+2*onde(t,3))); bras_vers('g', (-1.5, -22, 117+2*onde(t,3,.5)))
    tourner(COU, x=-10, z=22*onde(t,2)); tourner(TETE, z=16*onde(t,2,.12))
    corps(9*onde(t), 6*onde(t,1,.25), 0); debraye(0)
cycle('repos', 6, repos); cycle('marche', 5.0, marche, avance=4.712); cycle('travail', 2.0, travail); cycle('parle', 2.2, parle); cycle('froid', 5, froid); cycle('peur', 1.6, peur)

exporter(dict(titre='Roue de pli', espece='Rouleur', metier='courrier du Guichet', resume='Une seule roue : la jante tourne, le buste reste droit, le volant la tient debout.', fiche='docs/bestiaire/rouleurs/roue-de-pli.md'), taille=(80, 150, 150))
