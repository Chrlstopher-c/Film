import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter; import bmesh
demarrer('collier_a_vis', 'objet')
# Collier de prise des Souffleurs (SOC-FACT-SOUF-01). Origine sur l'axe de l'Artère (Ø 600, axe X) ; la conduite n'est pas dans la pièce.
# Angle th : 0 = sous la conduite, positif vers l'avant (-Y).
rg = np.random.default_rng(41)
def P(r, th, x=0.0):
    a = math.radians(th); return V3((x, -r*math.sin(a), -r*math.cos(a)))
def NR(th): return P(1, th)
def TG(th): a = math.radians(th); return V3((0, -math.cos(a), math.sin(a)))       # th croissant
def quad(nom, pts, mat): return maillage(nom, pts, [tuple(range(len(pts)))], mat, lisse=10.)
def patin(th, x, r, u, v, mat, nom='Patin'):
    """polygone plat posé sur la surface de rayon r : u selon X, v le long de l'arc"""
    return quad(nom, [P(r, th+math.degrees(vv/r), x+uu) for uu, vv in zip(u, v)], mat)
def cyl(nom, a, b, r_, mat, n=6):
    a, b = V3(a), V3(b); return tour(nom, [(0,0), (r_,0), (r_,(b-a).length), (0,(b-a).length)], repere(a, b-a), mat, n)
def pave(nom, dims, mat, Mx):
    """pavé nu de 12 triangles"""
    V = [(sx*dims[0]/2, sy*dims[1]/2, sz*dims[2]/2) for sz in (-1,1) for sx, sy in ((-1,-1),(1,-1),(1,1),(-1,1))]
    o = maillage(nom, V, [(3,2,1,0), (4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], mat, lisse=20.); o.matrix_world = Mx; return o
def fondre(piece, decors):
    """la peinture, la craie et les rayures font corps avec la tôle qui les porte"""
    bpy.context.view_layer.update(); mats = list(piece.data.materials); bm = bmesh.new(); bm.from_mesh(piece.data)
    for t in decors:
        me = t.data.copy(); me.transform(piece.matrix_world.inverted()@t.matrix_world); m = t.data.materials[0]
        if m not in mats: mats.append(m); piece.data.materials.append(m)
        for f in me.polygons: f.material_index = mats.index(m)
        bm.from_mesh(me); bpy.data.meshes.remove(me); bpy.data.objects.remove(t)
    bm.to_mesh(piece.data); bm.free()
def vers(o, sens):
    """tourne les faces d'une nappe vers le dehors (+1) ou le dedans (-1) du calorifuge, sinon elle s'éclaire à l'envers"""
    bm = bmesh.new(); bm.from_mesh(o.data); bm.normal_update()
    bmesh.ops.reverse_faces(bm, faces=[f for f in bm.faces if sens*(f.normal.y*f.calc_center_median().y+f.normal.z*f.calc_center_median().z) < 0])
    bm.to_mesh(o.data); bm.free(); return o
def huile(o, h, s=None):
    o['huile'] = h
    if s is not None: o['suie'] = s
    return o

# ---------------- selle : deux coquilles de fonte au rayon de 300, joint central boulonné
THS = 50.0
def coquille(x0, x1, th0=-THS, th1=THS, r0=30.0, r1=32.0, nom='Coquille', mat='fonte', nt=10):
    V = []; th = np.linspace(th0, th1, nt+1); X = (x0, x0+.45, x1-.45, x1); R1 = (r1-.45, r1, r1, r1-.45)
    for t in th:
        for x, r in zip(X, R1): V.append(P(r, t, x))
        for x in (x1, x0): V.append(P(r0, t, x))
    m = 6; F = []
    for i in range(nt):
        for j in range(m): F.append((i*m+j, i*m+(j+1) % m, (i+1)*m+(j+1) % m, (i+1)*m+j))
    F += [tuple(range(m-1, -1, -1)), tuple(nt*m+j for j in range(m))]
    return maillage(nom, V, F, mat, lisse=35.)
coquille(-15, -.14); coquille(.14, 15)
for s in (-1, 1):                                                     # nervure du joint et nervure de sangle
    coquille(s*.14 if s > 0 else -1.25, 1.25 if s > 0 else -.14, -44, 44, 31.6, 33.6, 'Nervure_joint', nt=8)
    coquille(s*11-2.1, s*11+2.1, -THS, THS, 31.6, 32.75, 'Nervure_sangle', nt=7)
for k, t in enumerate((-33, 30)):
    for s in (-1, 1):
        if (s, t) == (1, 30): continue
        vis(P(33.0, t, s*1.2), V3((s, 0, 0)), .55, 'laiton_mat' if (s, t) == (-1, 30) else 'acier', rondelle=False)
# bossage et bride de tubulure
tour('Bossage', [(4.6,30.8), (4.6,33.2), (5.4,33.5), (5.4,34.3), (0,34.3)], repere((0,0,0), (0,0,-1)), 'fonte', 16)
for k in range(4): a = math.pi/4+k*math.pi/2; vis((4.35*math.cos(a), 4.35*math.sin(a), -34.25), -UZ, .5, 'acier', rondelle=False)
# joint tressé graphité qui déborde de la selle : bourrelet à torons, brins qui pendent
def tresse(pts, r=.62):
    L = [V3(p) for p in pts]; d = sum((b-a).length for a, b in zip(L, L[1:])); k = int(d/3.2)
    Q = lissage(L, k); ra = [1.18 if i % 2 else .78 for i in range(k)]
    return huile(tuyau('Joint_tresse', Q, r, 'toile', lisse=False, rayons=ra, n=4), .7)
for x in (-15.25, 15.25): tresse([P(30.45+(.35 if 8 < t < 30 and x > 0 else 0), t, x+(.7 if 8 < t < 30 and x > 0 else 0)*1.0) for t in np.linspace(-THS, THS, 11)])
for t in (-THS-.6, THS+.6): tresse([P(30.45, t, x) for x in np.linspace(-15, 15, 4)], .55)
for t, x, l in ((14, 16.0, 4.2), (23, 15.8, 3.0), (-41, -15.4, 2.6)):
    p = P(30.6, t, x); tuyau('Brin', [p, p+V3((np.sign(x)*.8, -.3, -l*.55)), p+V3((np.sign(x)*.5, .2, -l))], .13, 'toile', lisse=False, n=3)

# ---------------- sangles d'acier 30 x 3, serrées par quatre écrous carrés
for i, x in enumerate((-11.0, 11.0)):
    pts = [P(30.15, t, x) for t in np.linspace(60, 300, 19)]
    huile(balayage('Sangle', pts, [(-.17,-1.5), (.17,-1.5), (.17,1.5), (-.17,1.5)], 'acier', haut=UX), .55, .9)
    for dt, mat in ((-3.2, 'bronze'), (3.2, 'acier')): vis(P(30.3, 180+(14 if i else -9)+dt, x), NR(180+(14 if i else -9)+dt), .6, mat, rondelle=False)
    huile(balayage('Recouvrement', [P(30.42, 180+(14 if i else -9)+t, x) for t in (-6, -2, 2, 6)], [(-.14,-1.62), (.14,-1.62), (.14,1.62), (-.14,1.62)], 'tole_rouillee', haut=UX), .4, .7)
    for s in (1, -1):                                                 # chape repliée, tige filetée, oreille de selle, écrou
        t = 60*s
        pave('Chape', (3.2, 4.6, 1.7), 'acier', base3(P(32.4, 61*s, x), UX, TG(61*s)))
        pave('Oreille', (4.0, 4.8, 1.3), 'fonte', base3(P(33.1, 48.5*s, x), UX, TG(48.5*s)))
        a, b = P(33.9, 61*s, x), P(33.9, 39*s, x); d = (b-a).normalized()
        huile(cyl('Tige_filetee', a, b, .62, 'acier', n=7), .5)
        q = P(33.9, 45.6*s, x); mat = 'laiton_mat' if (i, s) == (1, 1) else 'fer_noir'
        tour('Rondelle_s', [(1.7,-.2), (1.7,.25), (0,.25)], repere(q, d), 'acier', 10)
        boite('Ecrou_carre', (0,0,.9), (2.55, 2.55, 1.5), mat, .25, Mx=repere(q, d, .3*i+.2*s))
        tour('Filet', [(.6,0), (.82,.2), (.6,.4)], repere(q+d*1.9, d), 'acier', 7)
# cale de fortune sous une chape : un quart de tour n'a pas suffi
boite('Cale', (0,0,0), (3.6, .5, 3.0), 'cuivre', .12, Mx=base3(P(30.55, 62.5, 11), UX, TG(62.5)))

# ---------------- robinet de bronze à boisseau (passage droit, le foret le traverse)
ZR = -36.4
tour('Robinet', [(4.3,34.2), (4.3,34.9), (3.7,35.4), (3.7,37.4), (3.0,38.4), (4.0,38.7), (4.0,39.4), (0,39.4)], repere((0,0,0), (0,0,-1)), 'bronze', 16)
cyl('Noix', (0, 3.9, ZR), (0, -4.6, ZR), 2.3, 'bronze', 12)
cyl('Contre_ecrou', (0, 3.6, ZR), (0, 4.9, ZR), 1.3, 'acier', 6)
PR = pivot('robinet', (0, -5.0, ZR), axe=(0,-1,0), x=UX)
with pris(PR):
    boite('Carre_noix', (0, -5.0, ZR), (2.0, 1.3, 2.0), 'bronze', .25)
    boite('Levier', (3.6, -5.5, ZR), (8.8, .7, 1.35), 'peinture_rouge', .25)
    boite('Poignee_usee', (8.0, -5.55, ZR), (2.6, .9, 1.55), 'acier_poli', .35)     # la peinture est partie sous les doigts
    vis((0, -5.6, ZR), -UY, .5, 'acier', rondelle=False)

# ---------------- té de prise : sortie latérale à bec
tour('Te', [(2.9,39.2), (2.9,41.4), (3.9,41.6), (3.9,42.4), (0,42.4)], repere((0,0,0), (0,0,-1)), 'bronze', 14)
ZT = -40.4
tuyau('Bec', [(2.0,0,ZT), (10.2,0,ZT), (12.0,0,ZT-.5), (13.0,0,ZT-2.0), (13.2,0,ZT-3.8)], 1.15, 'cuivre', n=6)
tour('Raccord_bec', [(1.2,0), (1.75,0), (1.75,1.5), (1.45,1.7), (1.45,2.1), (.9,2.1), (.9,.4), (0,.4)], repere((13.2,0,ZT-3.2), (0,0,-1)), 'bronze', 8)
for x in (3.6, 9.4): tour('Bague_bec', [(1.1,0), (1.55,0), (1.55,.9), (1.1,.9)], repere((x,0,ZT), UX), 'laiton', 10)
# nœud à un tour de trop sur le fil de la bague, brins vers le haut
HX = [(5.6+2.2*u, 1.27*math.cos(u*2*math.pi*4), ZT+1.27*math.sin(u*2*math.pi*4)) for u in np.linspace(0, 1, 25)]
tuyau('Fil_bague', HX, .17, 'fer_blanc', lisse=False, n=3)
tuyau('Noeud', [(6.4,-1.27,ZT), (6.8,-1.7,ZT+.3), (6.4,-1.7,ZT+.8), (7.0,-1.5,ZT+1.1), (7.1,-1.9,ZT+.6), (6.7,-1.8,ZT+1.6), (6.3,-1.6,ZT+2.7)], .19, 'fer_blanc', n=3)
tuyau('Brin_noeud', [(6.9,-1.7,ZT+.6), (7.5,-1.7,ZT+1.8), (7.9,-1.5,ZT+3.0)], .19, 'fer_blanc', n=3)

# ---------------- presse-garniture de 60, étrier et pont-écrou
tour('Presse_garniture', [(3.0,42.2), (3.0,43.4), (3.8,43.6), (3.8,44.3), (1.5,44.4), (0,44.4)], repere((0,0,0), (0,0,-1)), 'laiton', 14)
for s in (-1, 1): vis((0, s*2.9, -44.3), -UZ, .5, 'acier', rondelle=False)
for s in (-1, 1):
    boite('Patte_etrier', (s*4.4, 0, -41.8), (3.6, 2.2, .9), 'acier', .2)
    cyl('Tirant', (s*5.4, 0, -41.0), (s*5.4, 0, -45.8), .55, 'acier', n=8)
    vis((s*5.4, 0, -41.4), UZ, .55, 'fer_noir', rondelle=False); vis((s*5.4, 0, -45.7), -UZ, .65, 'acier' if s > 0 else 'laiton_mat', rondelle=False)
plaque('Pont', [[(-6.4,-.9), (-2.6,-2.2), (2.6,-2.2), (6.4,-.9), (6.4,.9), (2.6,2.2), (-2.6,2.2), (-6.4,.9)], cercle(0, 0, 1.15, 8)], 1.3, Matrix.Translation((0,0,-45.2)), 'fonte', .25)
huile(tour('Ecrou_vis', [(1.1,44.3), (1.9,44.3), (1.9,46.3), (1.1,46.3)], repere((0,0,0), (0,0,-1)), 'bronze', 10), .8)
tour('Graisseur', [(.3,0), (.3,.4), (.55,.55), (.55,.9), (0,1.2)], repere((0,-2.0,-45.2), -UY), 'laiton', 8)

# ---------------- vis de rappel, foret et manivelle de 180 (pivot vis : un tour par seconde, avance de 2 mm par tour)
AV = 3.0
PV = pivot('vis', (0, 0, -47.0), axe=UZ, x=UX)
ZM = -49.4
with pris(PV):
    pr = [(0, 41.0)]; z = 43.8
    while z < 48.0: pr += [(.82, z), (1.05, z+.45), (.82, z+.85)]; z += .9
    pr += [(1.2, z+.05), (1.2, 49.6), (0, 49.6)]; pr[0:1] = [(0, 41.0), (.82, 41.0)]
    huile(tour('Vis_de_rappel', pr, repere((0,0,0), (0,0,-1)), 'acier', 8), .75)
    huile(cyl('Foret', (0,0,-33.4), (0,0,-41.0), .7, 'acier_poli', n=8), .6)
    tour('Pointe', [(.7,0), (.2,.5), (.15,1.3), (0,1.5)], repere((0,0,-33.8), UZ), 'acier_poli', 7)
    CA = math.radians(205)
    u = V3((math.cos(CA), math.sin(CA), 0)); v = V3((-u.y, u.x, 0))
    boite('Bras_manivelle', (4.4, 0, ZM), (9.6, 1.9, 1.0), 'laiton', .3, Mx=Matrix.Rotation(CA, 4, 'Z'))
    tour('Moyeu', [(0,0), (1.8,0), (1.8,1.5), (1.2,1.9), (0,1.9)], repere((0,0,ZM+.9), (0,0,-1)), 'fer_noir', 10)
    vis((0, 0, ZM-1.0), -UZ, .7, 'acier', rondelle=False)
    q = u*9.0+V3((0,0,ZM))
    cyl('Axe_poignee', q-UZ*.6, q+UZ*4.0, .42, 'acier', n=7)
    tour('Poignee', [(0,.45), (.95,.45), (.8,1.2), (.72,2.3), (.95,3.5), (.95,3.7), (0,3.7)], repere(q, UZ), 'acier_poli', 10)
    boite('Goupille', tuple(q+UZ*4.05), (1.4, .3, .3), 'laiton', .08)

# ---------------- foret de rechange dans ses deux pinces (Ø 14, pointe de 3), sur la face avant
FT = 30.0
for x in (-11.4, -6.6):
    boite('Pince', (0,0,0), (.9, 2.6, 2.3), 'acier', .2, Mx=base3(P(33.3, FT, x), UX, NR(FT)))
a, b = P(34.6, FT, -13.6), P(34.6, FT, -3.2)
cyl('Foret_rechange', a, b, .7, 'acier', n=8)
tour('Pointe_rechange', [(.7,0), (.25,.7), (.15,1.9), (0,2.2)], repere(b-V3((.05,0,0)), UX), 'acier_poli', 8)
tour('Queue_carree', [(0,-1.8), (.85,-1.8), (.85,0)], repere(a+V3((.3,0,0)), UX), 'acier', 4)
tuyau('Goujure', [b+V3((-5.5+5.5*t, .74*math.cos(t*4*math.pi), .74*math.sin(t*4*math.pi))) for t in np.linspace(0, 1, 17)], .14, 'fer_noir', lisse=False, n=3)

# ---------------- marques : poinçon limé, quarante traits et un quarante et unième plus court
F = base3(P(32.2, 24, 7.0), UX, NR(24))
TT = boite('Tole_des_traits', (0,0,0), (11.4, 4.2, .55), 'fer_blanc', .12, Mx=F); TR = []
for k in range(41):
    x = -4.95+k*.243; h = 1.0 if k == 40 else 2.3+float(rg.uniform(-.25, .25)); dx = float(rg.uniform(-.08, .08)); y = -1.15
    TR.append(maillage('Trait', [(x, y, .3), (x+.085, y, .3), (x+.085+dx, y+h, .3), (x+dx, y+h, .3)], [(0,1,2,3)], 'encre', lisse=10.)); TR[-1].matrix_world = F
fondre(TT, TR)
for sx in (-1, 1): vis(F@V3((sx*5.25, .15*sx, .28)), NR(24), .28, 'acier', 'fendue', rondelle=False)
G_ = base3(P(32.05, 25, -6.0), UX, NR(25))
CA_ = boite('Cartouche', (0,0,0), (7.4, 2.6, .3), 'fonte', .1, Mx=G_); LM = []
texte('R 300', G_@Matrix.Translation((-.6, 0, .17)), 1.6, 'acier', ep=.05)
for k in range(3): LM.append(maillage('Coup_de_lime', [(1.9+k*.45, -1.0, .18), (2.2+k*.45, -1.0, .18), (3.0+k*.45, 1.0, .18), (2.7+k*.45, 1.0, .18)], [(0,1,2,3)], 'acier_poli', lisse=10.)); LM[-1].matrix_world = G_
fondre(CA_, LM)

# ---------------- coulure blanche de condensat sous la selle, stalactites, glaçon au bec
def coulure(th0, th1, x, w):
    """couchée sur les facettes de la coquille (une tous les 10 degrés), bombée au milieu"""
    lo, hi = sorted((th0, th1)); ths = [lo]+[float(t) for t in range(-45, 50, 5) if lo+1 < t < hi-1]+[hi]; V = []; n = len(ths)-1
    for i, th in enumerate(ths):
        t = i/n; t = t if th0 < th1 else 1-t; c = 10*math.floor((th+50)/10)-45
        r = 32*math.cos(math.radians(5))/math.cos(math.radians(th-c))+.05-(.25 if i in (0, n) else 0)     # les bouts meurent dans la fonte
        l = 1.3*w*(.35+.65*math.sin(math.pi*(.12+.8*t)))*(1+.35*float(rg.uniform(-1, 1))); cx = x+.45*math.sin(t*5+x)
        V += [P(r, th, cx-l), P(r+.4, th, cx), P(r, th, cx+l)]
    maillage('Coulure', V, [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3) for i in range(n) for j in range(2)], 'porcelaine', lisse=40.)['suie'] = .0
for th0, th1, x, w in ((47, 3, -3.6, 1.7), (40, 2, 3.5, 1.1), (-46, -3, -7.0, 1.4), (49, 30, 13.6, .8), (34, 6, -8.4, .6), (-30, -4, 5.6, .7)): coulure(th0, th1, x, w)
tour('Gel_bride', [(5.45,33.6), (5.75,34.1), (5.6,34.55), (4.9,34.45)], repere((0,0,0), (0,0,-1)), 'porcelaine', 14, mod=lambda a, k: .28*np.sin(a*5+1.3)+.15*np.sin(a*11))
def glacon(p, l, r): tour('Glacon', [(r,-.3), (r*.72,l*.28), (r*.8,l*.36), (r*.35,l*.7), (0,l)], repere(p, (0,0,-1)), 'porcelaine', 5)['suie'] = .0
for x, th, l, r in ((-3.4, 4, 3.0, .55), (-7.0, -5, 2.2, .45), (3.4, 3, 1.4, .35)): glacon(P(32.1, th, x), l, r)
glacon((-4.9, -.3, -34.4), 3.0, .45); glacon((13.2, 0, ZT-5.0), 3.1, 1.15); glacon((12.0, .5, ZT-4.9), 1.5, .5)

# ---------------- charnière : deux pattes prises sous les sangles, une tringle
HY, HZ = -34.6, -7.0
cyl('Tringle', (-38.6, HY, HZ), (38.6, HY, HZ), .55, 'acier', n=8)
thh = math.degrees(math.acos(7.0/30.3))
for x in (-11.0, 11.0):
    a = P(30.2, thh, x)
    boite('Patte_charniere', (x, (a.y+HY)/2, HZ), (2.6, abs(HY-a.y)+1.4, .7), 'acier', .2)
    vis((x, a.y-1.6, HZ+.35), UZ, .55, 'fer_noir', rondelle=False)
    tour('Oeil', [(.55,-1.3), (1.1,-1.3), (1.1,1.3), (.55,1.3)], repere((x, HY, HZ), UX), 'acier', 10)

# ---------------- trappe : tôle de calorifuge rapportée, fausse rouille et rivets peints
PT = pivot('trappe', (0, HY, HZ), axe=UX, x=UY)
PROF = [(-35.2,-7.0), (-36.0,-12.0), (-36.0,-21.0), (-34.0,-31.0), (-29.0,-39.5), (-21.0,-46.5), (-11.0,-51.2), (-1.0,-52.6)]
def nrm(i):
    a = V3((0, PROF[max(i-1,0)][0], PROF[max(i-1,0)][1])); b = V3((0, PROF[min(i+1,len(PROF)-1)][0], PROF[min(i+1,len(PROF)-1)][1])); t = (b-a).normalized(); return V3((0, t.z, -t.y))   # vers le dehors
def surf(u, x, d=0.0):
    """u : abscisse sur le profil (0 à 7), d : écart vers le dehors"""
    i = min(int(u), len(PROF)-2); f = u-i; a = V3((x, *PROF[i])); b = V3((x, *PROF[i+1])); return a.lerp(b, f)+nrm(i).lerp(nrm(i+1), f).normalized()*d
XS = [-39, -38, -30, -21, -12.6, -12, -2, 9, 18, 26.4, 27, 33, 38, 39]
def nappe(nom, d, mat, xs, us, bosse=0.0, inv=False, graine=3):
    r2 = np.random.default_rng(graine); V = []
    for u in us:
        for x in xs: V.append(surf(u, x, d+(float(r2.uniform(-bosse, bosse)) if 0 < u < 7 and abs(x) < 38 else 0)))
    n = len(xs); F = []
    for i in range(len(us)-1):
        for j in range(n-1):
            f = (i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j); F.append(f[::-1] if inv else f)
    return maillage(nom, V, F, mat, lisse=38.)
US = list(range(8))
with pris(PT):
    TD = nappe('Trappe_dehors', .25, 'tole', XS, US, .03); DEC = []
    vers(TD, 1); vers(nappe('Trappe_dedans', -.25, 'tole_rouillee', XS, US), -1)
    for x in (-39, 39):                                               # chants repliés
        V = [surf(u, x, d) for u in US for d in (.55, -.55)]
        maillage('Chant', V, [((2*i, 2*i+1, 2*i+3, 2*i+2) if x > 0 else (2*i+2, 2*i+3, 2*i+1, 2*i)) for i in range(7)], 'tole', lisse=30.)
        balayage('Ourlet', [surf(u, x, 0) for u in US], [(-.55,-.45), (.55,-.45), (.55,.45), (-.55,.45)], 'tole', haut=UX)
    for u in (0, 7): balayage('Ourlet_bout', [surf(u, -39), surf(u, 39)], [(-.55,-.5), (.55,-.5), (.55,.5), (-.55,.5)], 'tole', haut=UZ)
    for x in (-22.0, 1, 24): tour('Noeud_charniere', [(.55,-1.8), (1.25,-1.8), (1.25,1.8), (.55,1.8)], repere((x, HY, HZ), UX), 'tole', 6); pave('Lame_charniere', (3.6, .5, 3.8), 'tole', Matrix.Translation((x, HY-.75, HZ-2.0)))
    # couvre-joint et vraie pièce rapportée
    for x in (-12.3, 26.7): balayage('Couvre_joint', [surf(u, x, .42) for u in US], [(-.22,-1.1), (.22,-1.1), (.22,1.1), (-.22,1.1)], 'tole', haut=UX)
    vers(huile(nappe('Vraie_rouille', .28, 'tole_rouillee', [15, 19, 24.6], [1.15, 2.0, 2.6], .08, graine=9), .7, .95), 1)
    for u, x in ((1.3, 15.8), (1.3, 23.8), (2.45, 15.8), (2.45, 23.8)): vis(surf(u, x, .3), nrm(int(u)), .45, 'bronze', 'fendue', rondelle=False)
    # fausse rouille peinte : orange, trop régulière, coulures au cordeau sous chaque faux rivet
    def pos(u, x, d): return surf(min(6.95, max(.05, u)), min(38.6, max(-38.6, x)), d)
    def peint(pts, col, d=.28, ou=None):
        o = maillage('Peinture', [pos(u, x, d) for u, x in pts], [tuple(range(len(pts)))], col, lisse=60.); (DEC if ou is None else ou).append(o)
    def tache(u0, x0, ru, rx, n=19):
        """bord rongé au pinceau sec, coeur plus sombre, éclaboussures, pleurs qui descendent"""
        f1, f2 = float(rg.uniform(0, 6)), float(rg.uniform(0, 6))
        Q = [.9+.2*math.sin(6*math.pi*k/n+f1)+.12*math.sin(10*math.pi*k/n+f2)+float(rg.uniform(-.13, .13)) for k in range(n)]
        for k_, col, d in ((1.0, 'refractaire', .28), (.46, 'tole_rouillee', .33)):
            V = [pos(u0, x0, d)]+[pos(u0+ru*k_*Q[k]*math.sin(2*math.pi*k/n), x0+rx*k_*Q[k]*math.cos(2*math.pi*k/n)+(1-k_)*1.2, d) for k in range(n)]
            DEC.append(maillage('Fausse_rouille', V, [(0, 1+k, 1+(k+1) % n) for k in range(n)], col, lisse=60.))
        for k in range(4):
            u, x, r_ = u0+float(rg.uniform(-1.6, 1.6))*ru, x0+float(rg.uniform(-1.5, 1.5))*rx, float(rg.uniform(.25, .7))
            peint([(u, x-r_), (u-r_/9, x), (u, x+r_*.7), (u+r_/8, x)], 'refractaire', .31)
        for k in range(2):
            x, L, w = x0+(k*2-1)*rx*float(rg.uniform(.2, .6)), float(rg.uniform(.7, 1.5)), float(rg.uniform(.3, .55))
            peint([(u0+ru*.4, x-w), (u0+ru*.4, x+w), (u0+ru*.4+L*.55, x+w*.4), (u0+ru*.4+L, x+.08), (u0+ru*.4+L*.55, x-w*.15)], 'refractaire', .30)
    for u0, x0, ru, rx in ((1.5,-29,.75,5.0), (3.7,-32,.5,3.4), (4.4,3,.6,5.6), (2.0,33,.6,3.2), (5.4,-20,.45,4.0), (.95,8,.3,3.2), (5.0,32,.55,3.6)): tache(u0, x0, ru, rx)
    def faux_rivet(u, x, r=.85):
        """ombre portée peinte en bas, tête, point de lumière en haut : trompe-l'oeil"""
        t = V3((0, *PROF[min(int(u)+1, 7)]))-V3((0, *PROF[min(int(u), 6)])); du = 1/t.length
        for col, ou, ox, k, n, d in (('encre', .34, .22, 1.05, 6, .30), ('tole', 0, 0, .85, 8, .36), ('zinc', -.3, -.22, .32, 4, .42)):
            peint([(u+du*r*(ou+k*math.sin(a)), x+r*(ox+k*math.cos(a))) for a in np.arange(n)*2*math.pi/n], col, d)
    for x in np.linspace(-36, 36, 10): faux_rivet(.35, float(x))
    for x in np.linspace(-36, 36, 8): faux_rivet(6.55, float(x))
    for u in (1.7, 3.3, 4.9):
        for x in (-36.6, -10.4, 36.6): faux_rivet(u, x)
    fondre(TD, DEC)
    # trois points de craie de soufre en triangle (Triple Point) : le bâton jaune, sans suie, posé après le dernier passage
    CR = []
    for u0, x0 in ((1.15, -20.0), (2.55, -24.0), (2.55, -16.0)):
        for k in range(7):                                            # le bâton repasse en hachures : bords déchiquetés, grain qui manque
            dv, L, w = -1.75+k*.58+float(rg.uniform(-.12, .12)), (2.2, 1.5)[k in (0, 6)]+float(rg.uniform(-.3, .3)), .27
            peint([(u0+(a_*.45+dv+b_)/8.5, x0+a_*.9-dv*.4) for a_, b_ in ((-L, -w*.5), (L*.8, -w), (L, w*.5), (-L*.7, w))], 'laiton', .27+.006*k, CR)
    fondre(TD, CR)
    # loquet à ergot, poli par le pouce
    boite('Loquet', tuple(surf(6.6, 16, .65)), (5.0, 1.8, .9), 'acier_poli', .3, Mx=None)
    cyl('Bouton_loquet', surf(6.6, 16, .5), surf(6.6, 16, 2.2), .8, 'acier_poli', n=8)
    # doublure de laine de laitier capitonnée au fil, qui étouffe le sifflement : coussins gonflés, points serrés
    XL, UL = np.linspace(-34, 34, 13), np.linspace(.45, 6.55, 9)
    V = [surf(float(u), float(x), -.15 if (i in (0, 8) or j in (0, 12)) else -2.6 if (i % 2 and j % 2) else (-.7 if not (i % 2 or j % 2) else -1.35)) for i, u in enumerate(UL) for j, x in enumerate(XL)]
    huile(vers(maillage('Laine', V, [(i*13+j, i*13+j+1, (i+1)*13+j+1, (i+1)*13+j) for i in range(8) for j in range(12)], 'laine_laitier', lisse=55.), -1), .05, .08)
    def couture(ij, w):
        """ganse de fer-blanc dans le creux entre les coussins, posée sur la laine : elle dessine le capiton même à l'ombre"""
        n = len(ij); V = [surf(float(UL[i])+s_*w[1], float(XL[j])+s_*w[0], (-.15 if (i in (0, 8) or j in (0, 12)) else -.7 if not (i % 2 or j % 2) else -1.35)-.2) for s_ in (1, -1) for i, j in ij]
        vers(maillage('Couture', V, [(k, k+1, n+k+1, n+k) for k in range(n-1)], 'fer_blanc', lisse=40.), -1)
    for i in (2, 4, 6): couture([(i, j) for j in range(13)], (0, .035))
    for j in (2, 4, 6, 8, 10): couture([(i, j) for i in range(9)], (.28, 0))

# ---------------- cycles
OUV = -162.0
ss = lambda a, b, t: float(lisse01(a, b, t))
def pose_ouvre(t):
    tourner(PT, z=OUV*ss(0, .62, t)+4.0*math.sin(math.pi*ss(.62, .82, t))); tourner(PR, z=-90*ss(.66, 1.0, t))
def pose_ferme(t):
    tourner(PR, z=-90*(1-ss(0, .34, t))); tourner(PT, z=OUV*(1-ss(.4, 1.0, t)**1.5))
def pose_perce(t):
    tourner(PT, z=OUV); tourner(PR, z=-90); placer(PV, dz=AV*t, rz=-360.0*18*t)
def pose_repos(t): tourner(PT, z=-.7*max(0, math.sin(2*math.pi*3*t))*math.sin(math.pi*t)**2)
# signe de la trappe : elle doit sortir vers la rue (-Y)
bpy.context.view_layer.update()
cycle('repos', 4.0, pose_repos)
cycle('ouvre', 3.2, pose_ouvre, boucle=False)
cycle('perce', 18.0, pose_perce, boucle=False)
cycle('ferme', 3.0, pose_ferme, boucle=False)

# ---------------- jeu
bec = (13.2, 0, ZT-5.4)
ancre('interaction', (0, -9, ZM), (0,-1,0), action='collier')
ancre('prise_vapeur', bec, (0,0,-1), haut=UY)
ancre('emetteur', bec, (.35, -.15, -1), haut=UY, parent=PR, genre='vapeur', debit=1.3, taille=.07, vitesse=4.5, rythme=0, quand='ouvert')
ancre('son', bec, (0,-1,0), id='sifflement_etouffe', quand='ouvert')
vapeur((-3.4, -2.4, -35.6), (0,0,-1), genre='goutte', debit=.25, taille=.02, vitesse=.2, rythme=.4)
boite_col((0, -2, -22), (70, 66, 60))
exporter(dict(titre='Collier à vis', resume="Le collier de prise des Souffleurs : une selle serrée sous l'Artère, un foret à manivelle et une fausse tôle pour le cacher.", fiche='docs/societe/factions/souffleurs.md'), taille=(78, 70, 80), au_sol=False)
