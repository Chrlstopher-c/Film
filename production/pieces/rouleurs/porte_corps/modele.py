"""Porte-corps (BES-ROUL-PCOR). Char de livraison des nouveaux coulés, mû par eux : un long bac rouge sur quatre roues, un tapis de 38 lames incliné de 4°, une lisse de laiton, un masque de fonte à la proue.
Énergie : la marche de six corps (37 W chacun). Transformation : lames -> tambours à six pans Ø 300 (80 tr/min) -> pignon z16 / roue z64 module 4, entraxe 160 -> essieu avant (20 tr/min), sens inversé, 0,6 m/s.
La fiche dit module 5 : hors de K-M01, on prend le module 4 du brief.
Côté -X : la transmission. Côté +X : le barillet (z12/z36), le train du compte-pas (12/40 x 16/32, 12 tr/min) et le frein à sabot.
Rejet : bronze chaud du sabot, claquement des lames. Entretien : graisseurs des axes, carré de 9 du barillet.
marche : un cycle = un tour complet du ruban (5,70 m à 1,2 m/s = 4,75 s), le char avance de 2,85 m, les roues font 1,5 tour (5 % de glissement, invisible).
Rien de ce que mène le ruban ne tourne hors de la marche ; seul le balancier du barillet bat toujours."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('porte_corps', 'vehicule')
import meca
V = V3; T = Matrix.Translation; rad = math.radians
g_ = np.random.default_rng(127)

TOURNE = []   # (pivot, vitesse) : tout ce qui est lié au ruban ne tourne que dans la marche ; w*4,5 = tours par cycle, entiers ou demi-tour symétrique
def lie(r, w):
    del r['libre']; bpy.context.view_layer.update(); r['repos'] = [list(x) for x in r.matrix_local]; TOURNE.append((r, w)); return r
def sale(o, suie=None, huile=None):
    if suie is not None: o['suie'] = suie
    if huile is not None: o['huile'] = huile
    return o
def tige(a, b, r, mat='fer_noir', n=8, nom='Tige'):
    a, b = V(a), V(b); l = (b-a).length
    return tour(nom, [(0,0), (r,0), (r,l), (0,l)], repere(a, b-a), mat, n)
def disque(nom, c, axe, r, ep, mat, n=None, bv=.3):
    return tour(nom, [(0,-ep/2), (r-bv,-ep/2), (r,-ep/2+bv), (r,ep/2-bv), (r-bv,ep/2), (0,ep/2)], repere(V(c), axe), mat, n)
def anneau(nom, c, axe, r0, r1, ep, mat, n=None, bv=.25):
    return tour(nom, [(r0,-ep/2), (r1-bv,-ep/2), (r1,-ep/2+bv), (r1,ep/2-bv), (r1-bv,ep/2), (r0,ep/2), (r0,-ep/2)], repere(V(c), axe), mat, n)
def tetes(pts, n, r=.6, mat='bronze', h=.65):
    """têtes de rivet à quatre pans"""
    a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.3], np.c_[.55*r*np.cos(a), .55*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    Q = np.array(V(n).to_track_quat('Z', 'Y').to_matrix())
    for i, p in enumerate(pts):
        Vv.append(B@Q.T+np.array(p)); k = 8*i; Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    return maillage('Rivets', np.concatenate(Vv), Ff, mat, lisse=75.)
def ligne(a, b, n, pas, r=.6, mat='bronze'):
    a, b = V(a), V(b); k = max(2, int(round((b-a).length/pas))+1)
    return tetes([a.lerp(b, t) for t in np.linspace(0, 1, k)], n, r, mat)
def boulon(p, n, r=.7, mat='acier'):
    F = repere(p, n, (p[0]*3+p[1]) % 3.1)
    if r <= 1.05: return tetes([V(p)], n, r*1.3, mat, .9)
    if r > .75: tour('Rondelle', [(r*1.6,-r*.3), (r*1.5,r*.25), (0,r*.25)], F, 'fer_noir', 6)
    tour('Vis', [(r*1.3,-r*.3), (r*1.1,r), (0,r*1.05)], F, mat, 4)
meca.vis = lambda p, n, r=.3, mat='acier', tete='carree', rondelle=True: tetes([V3(p)], V3(n), r*1.3, mat, .9)
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*.9), (0,r*2.5)], repere(p, n), 'laiton', 6)
def bague(c, axe, r0, r1, ep, mat, n=8, nom='Bague'):
    return tour(nom, [(r0,-ep/2), (r1,-ep/2), (r1,ep/2), (r0,ep/2)], repere(V(c), axe), mat, n)
def dent(nom, m, z, ep, Mx, mat, tours, **k):
    """roue dentée inscrite au registre, sans chanfrein"""
    k.setdefault('k', 2); o = roue(nom, m, z, ep, Mx, mat, tours, **k); q = ENGRENAGES[-1]['o']; q.data.bevel_depth = 0; q.data.extrude = ep/2; return lie(o, tours) if tours else o
def mot(t, Mx, h, mat='encre'):
    o = texte(t, Mx, h, mat, 0.); o.data.resolution_u = 1; return o
def plaquette(p, n, lignes, w, h, mat='laiton_mat'):
    F = base3(p, UZ.cross(V(n)), n); plaque('Plaquette', [rectangle(w, h, .5)], .5, F, mat, .1)
    for y, t, s in lignes: mot(t, F@T((0, y, .26)), s)
    for sx in (-1, 1): boulon(F@V((sx*(w/2-1), 0, .25)), n, .35)

# ====================== cinématique du tapis ======================
INC = rad(4); U = V((0, math.cos(INC), -math.sin(INC))); N_ = V((0, math.sin(INC), math.cos(INC)))
ENT, RP = 240., 14.324            # entraxe des tambours, rayon primitif : ruban = 570
L_RUB = 2*ENT+2*math.pi*RP; PAS = L_RUB/38
YF, ZF = -112., 37.98
DF = V((0, YF, ZF)); DR = DF+U*ENT
ZA = 28.65; YAV = YF+13.; YAR = 149.
def chemin(s):
    """point et normale du ruban à l'abscisse s ; s croît dans le sens de marche (brin du dessus vers l'arrière)"""
    s %= L_RUB; a = math.pi*RP
    if s < ENT: u, v, n = s, RP, (0, 1)
    elif s < ENT+a: q = (s-ENT)/RP; u, v, n = ENT+RP*math.sin(q), RP*math.cos(q), (math.sin(q), math.cos(q))
    elif s < 2*ENT+a: u, v, n = ENT-(s-ENT-a), -RP, (0, -1)
    else: q = (s-2*ENT-a)/RP; u, v, n = -RP*math.sin(q), -RP*math.cos(q), (-math.sin(q), -math.cos(q))
    return DF+U*u+N_*v, U*n[0]+N_*n[1]
def zdeck(y): return ZF+(RP+1.95)/math.cos(INC)-(y-YF)*math.tan(INC)

# ====================== tapis : 38 lames et leurs deux chaînes ======================
LAMES = []
TRACES = [s*(31+d+f) for s in (1, -1) for d in (-8, 0, 8) for f in (-12, 12)]   # bruit d'usure par place
BANDES = sorted({s*x for s in (1, -1) for x in (11, 19, 27, 35, 43, 51)})
def lame(i):
    p, n = chemin(i*PAS); q = pivot(f'lame_{i:02d}', p, None, n, UX); F = base3(p, UX, n); LAMES.append(q)
    mat = 'tole_rouillee' if i == 23 else ('zinc' if i == 9 else 'tole')
    with pris(q):
        # lame cintrée : un dos, deux lèvres tombantes
        sec = [(-7.0,.2), (-6.5,1.55), (6.5,1.55), (7.0,.2), (6.3,.2), (5.9,.85), (-5.9,.85), (-6.3,.2)]
        maillage('Lame', [F@V((x, y, z)) for x in (-59.5, 59.5) for y, z in sec], [[j, j+8, 8+(j+1) % 8, (j+1) % 8] for j in range(8)]+[list(range(8)), list(range(15, 7, -1))], mat, lisse=35.)
        # traces polies par six paires de pieds : la lame neuve n'en a presque pas
        VT = []
        for k, x in enumerate(BANDES):
            if i == 23 and k % 3: continue
            w = 1.7+.5*math.sin(i*1.7+k); h = 4.6+1.2*math.sin(i*2.3+k*.9)
            VT += [F@V((x+a*w, b*h, 1.55+a*.06)) for a, b in ((-1,-1), (1,-1), (1,1), (-1,1))]
        maillage('Traces', VT, [tuple(range(j, j+4)) for j in range(0, len(VT), 4)], 'acier_poli')
        # deux maillons de chaîne, axes de bronze à tête, rivets
        VM, FM, VA, FA = [], [], [], []
        for s in (1, -1):
            k = len(VM); VM += [F@V((s*x, y, z)) for x in (56.9, 57.9) for y, z in ((-7.6,-.7), (8.3,-.7), (8.3,1.0), (-7.6,1.0))]
            FM += [tuple(k+j for j in f[::s]) for f in ((4,5,6,7), (3,2,1,0), (0,1,5,4), (2,3,7,6))]
            c = V((s*59.6, -PAS*.5, .1)); k = len(VA)
            for dx, r in ((-2.3, 1.3), (1.3, 1.2)): VA += [F@(c+V((s*dx, r*math.cos(j*1.5708+.6), r*math.sin(j*1.5708+.6)))) for j in range(4)]
            VA.append(F@(c+V((s*1.6, 0, 0))))
            FA += [tuple(k+v for v in (j, (j+1) % 4, 4+(j+1) % 4, 4+j)[::s]) for j in range(4)]+[tuple(k+v for v in (4+j, 4+(j+1) % 4, 8)[::s]) for j in range(4)]
        maillage('Maillons', VM, FM, 'fer_noir', lisse=30.); maillage('Axes_lame', VA, FA, 'bronze', lisse=50.)
        if i == 23:   # lame refaite : deux pattes boulonnées en travers
            for x in (-40, 38):
                boite('Patte', (0,0,0), (5, 13, .6), 'fer_noir', .15, F@T((x, 0, 1.8))); tetes([F@V((x, y, 2.1)) for y in (-4.5, 4.5)], n, .8, 'acier')
for i in range(38): lame(i)

# ====================== tambours à six pans, galets porteurs ======================
def tambour(c, w, nom):
    F = base3(c, UY, UX); prof = [(0,-57), (11,-57), (14.4,-55), (14.4,-52), (12.6,-51), (12.6,51), (14.4,52), (14.4,55), (11,57), (0,57)]
    o = tour(nom, prof, F, 'fonte', 6); r = lie(rotor(o, w), w)
    with pris(r):
        for x in (-52, 52): bague(c+UX*x, UX, 12.0, 13.6, 2.4, 'fer_noir', 12, 'Frette')
    return r
T_AV = tambour(DF, -4/3, 'Tambour_avant'); T_AR = tambour(DR, -4/3, 'Tambour_arriere')
tige((-66, DF.y, DF.z), (66, DF.y, DF.z), 2.0, 'acier_poli', 10, 'Arbre_avant'); tige((-67, DR.y, DR.z), (67.5, DR.y, DR.z), 2.0, 'acier_poli', 10, 'Arbre_arriere')
for k in range(6):                 # douze galets sous le brin portant
    c = DF+U*(30+k*36)+N_*(RP-3.75)
    for s in (1, -1):
        o = tour('Galet', [(0,-2), (3.25,-2), (3.25,2), (0,2)], repere(c+UX*s*56.5, UX), 'bronze', 5)
        tige(c+UX*s*52, c+UX*s*65, .9, 'acier', 4, 'Axe_galet')
    tige(c+UX*-52, c+UX*52, 1.3, 'fer_noir', 6, 'Entretoise')

# ====================== roues et essieux ======================
def roue_route(c, cote, repare=False):
    c = V(c); F = base3(c, UY, UX*cote); W = 1/3
    m = tour('Moyeu', [(0,-3.2), (3.6,-3.2), (4.6,-2.6), (6.0,-2.2), (6.0,2.6), (4.2,3.4), (0,3.6)], base3(c, UY, UX*cote), 'fonte', 12); r = lie(rotor(m, W*cote), W*cote)
    with pris(r):
        for nom, prof, mat in (('Bandage', [(26.4,-2.3), (28.0,-2.6), (28.65,-1.8), (28.65,1.8), (28.0,2.6), (26.4,2.3), (26.4,-2.3)], 'acier'),
                               ('Jante', [(23.6,-1.6), (26.5,-2.0), (26.5,2.0), (23.6,1.6), (23.6,-1.6)], 'fer_noir')):
            tour(nom, prof, F, mat, 20)
        bague(c+UX*cote*2.1, UX, 24.2, 25.2, .5, 'laiton_mat', 16, 'Filet')
        for i in range(8):
            a = 2*math.pi*i/8+.2; d = V((0, math.cos(a), math.sin(a))); neuf = repare and i % 4 == 3
            tuyau('Rai', [c+d*5, c+d*15, c+d*24.2], 1.4, 'acier' if neuf else 'peinture_rouge', lisse=False, rayons=[1.7, 1.2, 1.0], n=5)
            if neuf: anneau('Frette_rai', c+d*15, d, .8, 1.9, 2.4, 'laiton', 8)
            boulon(c+d*4.6+UX*cote*2.8, UX*cote, .55)
        tetes([c+UX*cote*2.6+V((0, 25.6*math.cos(a), 25.6*math.sin(a))) for a in np.arange(8)*math.pi/4+.6], UX*cote, .65, 'fer_noir')
        tour('Chapeau', [(2.8,0), (2.8,1.4), (1.6,2.6), (0,2.8)], repere(c+UX*cote*3.4, UX*cote), 'laiton', 10)
        boite('Clavette', (0,0,0), (.8, 4.4, .9), 'acier', .1, T(c+UX*cote*5.2))
for s in (1, -1):
    roue_route((s*68.6, YAV, ZA), s); roue_route((s*68.6, YAR, ZA), s, repare=(s > 0))
tige((-70, YAV, ZA), (70, YAV, ZA), 2.4, 'acier_poli', 10, 'Essieu_avant'); tige((-70, YAR, ZA), (70, YAR, ZA), 2.4, 'acier_poli', 10, 'Essieu_arriere')
for s in (1, -1):
    for y in (YAV, YAR):
        anneau('Palier', (s*65.4, y, ZA), UX, 2.3, 4.6, 3.6, 'bronze', 10); graisseur((s*65.4, y, ZA+4.3), UZ, .8)

# ====================== joues ======================
def zhaut(y): return zdeck(y)+24
def zbas(y): return max(10., zdeck(y)-37)
def fenetre_(y0, y1, z0, z1, n=4):
    """trou oblong qui suit la pente ; z0, z1 comptés depuis le pont"""
    return [(y, zdeck(y)+z0) for y in np.linspace(y0+3, y1-3, n-1)]+[(y1, zdeck(y1)+(z0+z1)/2)]+[(y, zdeck(y)+z1) for y in np.linspace(y1-3, y0+3, n-1)]+[(y0, zdeck(y0)+(z0+z1)/2)]
def secteur(a0, a1, r0, r1, c=(YAV, ZA), n=6):
    return [(c[0]+r1*math.cos(a), c[1]+r1*math.sin(a)) for a in np.linspace(a0, a1, n)]+[(c[0]+r0*math.cos(a), c[1]+r0*math.sin(a)) for a in np.linspace(a1, a0, n)]
for s in (1, -1):
    x = s*65.0; F = base3((x, 0, 0), UY, UX)
    haut = [(y, zhaut(y)) for y in (168, 100, 30, -40, -110, -140)]; bas = [(y, zbas(y)) for y in (-132, -100, -40, 40, 100, 140, 168)]
    bord = [(172, zbas(168)+5), (172, zhaut(168)-5)]+haut+[(-156, zhaut(-140)-6), (-158, 60), (-146, 40)]+bas
    trous = [fenetre_(a, b, -27, -7) for a, b in ((-62, -22), (-14, 26), (34, 74), (82, 116))]+[fenetre_(a, b, 5, 17) for a, b in ((-66, -12), (-2, 52), (62, 116))]
    trous += [secteur(rad(a)+.2, rad(a+120)-.2, 7.0, 17.0) for a in ((100, 220, 340) if s < 0 else (220, 340))]
    if s > 0: trous.append([(-128,33), (-127,55), (-113,61), (-103,52), (-103,39), (-108,35), (-107,23), (-121,22.5)])
    if s > 0: trous.append([(119,13), (138,13), (141,28), (137,44), (123,45), (118,32)])      # regard du frein
    sale(plaque('Joue', [bord]+trous, 1.6, F, 'peinture_rouge', .3), .25)
    # lisse de rive en laiton, semelle de fer
    balayage('Rive', [V((x, y, zhaut(y)+.6)) for y in (169, 100, 30, -40, -110, -141)], [(-1.7,-1.1), (1.7,-1.1), (1.7,.6), (.9,1.5), (-.9,1.5), (-1.7,.6)], 'laiton_mat')
    balayage('Semelle', [V((x, y, zbas(y)+1.6)) for y in (170, 140, 100, 40, -40, -100, -133)], [(-1.4,-1.8), (1.4,-1.8), (1.4,1.8), (-1.4,1.8)], 'fer_noir')
    xr = x+s*.95
    for y0, y1 in ((-138, -60), (-52, 56), (64, 164)):
        ligne((xr, y0, zhaut(y0)-3.2), (xr, y1, zhaut(y1)-3.2), UX*s, 25., 1.0)
        ligne((xr, y0, zbas(y0)+6), (xr, y1, zbas(y1)+6), UX*s, 36., 1.0)
    # montants extérieurs et couvre-joints
    for y in (-68, -18, 30, 78, 122):
        tuyau('Couvre_joint', [V((xr, y, zbas(y)+2)), V((xr, y, zhaut(y)-1))], 1.2, 'fer_noir', lisse=False, n=4)
        tetes([V((x+s*2.0, y, z)) for z in (zbas(y)+11, zhaut(y)-9)], UX*s, .8, 'acier')
    anneau('Regard', (x+s*.9, YAV, ZA), UX, 17.2, 19.4, 1.0, 'fer_noir', 18)
    tetes([V((x+s*1.4, YAV+18.3*math.cos(a), ZA+18.3*math.sin(a))) for a in np.arange(6)*math.pi/3], UX*s, .9, 'laiton')
# pièces rapportées, chacune d'un geste
def rapiece(s, y, dz, w, h, mat, tourne):
    Mx = base3((s*66.0, y, zdeck(y)+dz), V((0, math.cos(tourne), math.sin(tourne))), UX*s)
    plaque('Rapiecage', [rectangle(w, h, 1.5)], .7, Mx, mat, .15); tetes([Mx@V((a*(w/2-1.6), b*(h/2-1.6), .4)) for a in (-1, 0, 1) for b in (-1, 1)], UX*s, .7, 'acier')
rapiece(1, 100, -2, 25, 17, 'tole', -.13); rapiece(-1, -40, -1, 21, 15, 'fer_blanc', .09); rapiece(-1, 140, 6, 28, 19, 'tole_rouillee', -.05)
# traverses du bac, marchepied arrière, plancher de proue
for y in (-30, 50, 120):
    tige((-65, y, zbas(y)+3), (65, y, zbas(y)+3), 1.6, 'fer_noir', 8, 'Traverse')
boite('Marche', (0, 169, zdeck(146)-3.5), (130, 9, 2.0), 'fer_noir', .5)
for k in range(9): boite('Barrette', (-55+k*13.75, 169, zdeck(146)-2.3), (2.2, 8, .8), 'acier_poli' if 1 < k < 7 else 'acier', .2)
sale(boite('Tablier_arriere', (0, 155.5, 34.4), (130, 19, 1.4), 'tole', .4), .5, .2)
for x in np.linspace(-56, 56, 9): boulon((x, 162, 35.1), UZ, .9)
for x in (-40, 0, 40): boite('Nervure_tablier', (x, 155, 35.3), (2.6, 16, .8), 'fer_noir', .2)
for s in (1, -1): tige((s*62, 165, 34), (s*66, 165, 34), 1.0, 'fer_noir', 6)
tige((-65, 168, zdeck(146)-6), (65, 168, zdeck(146)-6), 1.4, 'fer_noir', 8, 'Longrine')
for s in (1, -1):
    tige((s*65, 170, zbas(168)+3), (s*65, 170, zhaut(168)+8), 1.8, 'fer_noir', 8, 'Jambette'); disque('Pommeau', (s*65, 170, zhaut(168)+9), UZ, 2.6, 3.2, 'laiton', 10, 1.0)

# ====================== transmission principale, côté -X ======================
G = -62.3
A = base3((G, YF, ZF), UY, UX); ang = math.atan2(ZA-ZF, YAV-YF)
sale(dent('Pignon_z16', .4, 16, 2.2, A, 'acier', -4/3, trou=1.6), .5, .8)
B, ph = engrener(A, .4, 16, 64, ang)
sale(dent('Roue_z64', .4, 64, 1.8, B@Matrix.Rotation(ph, 4, 'Z'), 'laiton', 1/3, trou=2.2, bras=6, moyeu=4.5), .1, .15)
for c in ((G, YF, ZF), (G, YAV, ZA)):
    disque('Chapeau_arbre', V(c)+UX*-1.8, UX, 2.6, 1.4, 'bronze', 10, .4); boite('Clavette', (0,0,0), (1.6, .8, .8), 'acier_poli', .1, T(V(c)+UX*-2.6))
sale(disque('Graisse', (G, YF+4.4, ZF-4.0), UX, 1.6, 3.0, 'peinture_noire', 7, .9), .2, 1.)
vapeur((G, YF+5, ZF-6), (0, 0, -1), .15, .03, .4, 'goutte', .5)

# ====================== côté +X : barillet et train du compte-pas ======================
G2 = 62.3
P1 = base3((G2, YF, ZF), UY, UX)
dent('Pignon_z12', .4, 12, 2.0, P1, 'acier', -4/3, trou=1.4)
Bb, phb = engrener(P1, .4, 12, 36, rad(-90))
dent('Couronne_barillet', .4, 36, 1.6, Bb@Matrix.Rotation(phb, 4, 'Z'), 'laiton_mat', 4/9, trou=1.4, bras=4)
cb = Bb.translation
disque('Barillet', cb+UX*2.2, UX, 6.2, 2.8, 'laiton', 18, .7); couronne_vis(repere(cb+UX*3.6, UX), 4.6, 6, .55, 0, 'acier')
boite('Carre_9', (0,0,0), (2.2, .9, .9), 'acier_poli', .1, T(cb+UX*4.6))
Bc, phc = engrener(P1, .4, 12, 36, rad(122))
dent('Roue_z36', .4, 36, 1.6, Bc@Matrix.Rotation(phc, 4, 'Z'), 'laiton', 4/9, trou=1.4, bras=5)
C2 = Bc@T((0,0,2.3))
dent('Pignon_z16b', .4, 16, 1.8, C2@Matrix.Rotation(phc, 4, 'Z'), 'acier', 4/9, trou=1.3)
Bd, phd = engrener(C2, .4, 16, 32, rad(163), phc)
dent('Roue_z32', .4, 32, 1.6, Bd@Matrix.Rotation(phd, 4, 'Z'), 'cuivre', -2/9, trou=1.3, bras=4)
AXES_X = [cb, Bc.translation, Bd.translation]
for c, x1 in zip(AXES_X, (68.4, 68.4, 68.4)):
    tige(V((57, c.y, c.z)), V((x1, c.y, c.z)), 1.1, 'acier_poli', 8, 'Arbre_train'); disque('Ecrou', V((x1, c.y, c.z)), UX, 1.9, 1.2, 'bronze', 6, .3)
# croisillon extérieur du train (ajouré) : il porte les paliers
CR = [V((67.2, c.y, c.z)) for c in (V((0, YF, ZF)), AXES_X[0], AXES_X[1], AXES_X[2])]
for i, j in ((0, 1), (0, 2), (2, 3), (0, 3)): tige(CR[i], CR[j], 1.0, 'fer_noir', 6, 'Bras_platine')
for c in CR: bague(c, UX, .8, 2.3, 1.8, 'bronze', 10, 'Palier_train')
for y, z in ((-128.5, 56), (-102, 52)):
    tige((64.6, y, z), (67.2, y, z), 1.2, 'bronze', 6, 'Entretoise')
tige((67.2, -128.5, 56), CR[3], .9, 'fer_noir', 6, 'Bras_platine'); tige((67.2, -102, 52), CR[2], .9, 'fer_noir', 6, 'Bras_platine')

# ====================== frein à sabot (tambour arrière, +X) ======================
disque('Poulie_frein', (63, DR.y, DR.z), UX, 10.5, 3.2, 'fonte', 18, .5); anneau('Joue_frein', (65.0, DR.y, DR.z), UX, 6.0, 9.0, .8, 'fer_noir', 18, .2)
lie(rotor(disque('Moyeu_frein', (66.3, DR.y, DR.z), UX, 3.4, 2.2, 'bronze', 6, .4), -4/3), -4/3)
PF = V((63, DR.y-19, DR.z+17)); FREIN = pivot('frein', PF, None, UX, UY)
with pris(FREIN):
    a_ = np.linspace(rad(55), rad(122), 7)
    plaque('Sabot', [[(DR.y+13.6*math.cos(a), DR.z+13.6*math.sin(a)) for a in a_]+[(DR.y+10.6*math.cos(a), DR.z+10.6*math.sin(a)) for a in a_[::-1]]], 3.2, base3((63, 0, 0), UY, UX), 'bronze', .4)
    tuyau('Levier', [PF, V((63, DR.y-8, DR.z+16)), V((63, DR.y, DR.z+12.6)), V((63, DR.y+10, DR.z+17)), V((63, DR.y+17, DR.z+26))], 1.3, 'fer_noir', n=6)
    tige((66, DR.y+17, DR.z+26), (61, DR.y+17, DR.z+26), 1.6, 'laiton', 8, 'Poignee')
    vapeur((64, DR.y, DR.z+14), (0, 0, 1), .25, .06, .3, 'chaleur', 0, parent=FREIN)
tige((60.5, PF.y, PF.z), (66, PF.y, PF.z), 1.5, 'acier_poli', 8, 'Axe_frein'); anneau('Bossage', (65, PF.y, PF.z), UX, 1.4, 3.0, 2.6, 'bronze', 8)
ressort((64.6, DR.y+13, DR.z+22), (64.6, DR.y+28, zbas(155)+6), 1.8, .4, 5)
tige((63.5, DR.y+13, DR.z+22), (65.6, DR.y+13, DR.z+22), .6, 'acier', 6); tige((63.5, DR.y+28, zbas(155)+6), (66, DR.y+28, zbas(155)+6), .8, 'acier', 6)
# tringle du sabot, de la came du masque à l'arrière, sur guides
TR = [V((63, PF.y, PF.z+3)), V((63, 40, zdeck(40)+13)), V((63, -40, zdeck(-40)+13)), V((63, -120, zdeck(-120)+13)), V((40, -141, 84)), V((10, -146, 92))]
tuyau('Tringle', coudes(TR, 5), .75, 'acier', lisse=False, n=6); tige((63, PF.y, PF.z), TR[0], 1.0, 'acier', 6)
for y in (-100, -52, -4, 44): boite('Guide', (63.6, y, zdeck(y)+13), (2.6, 2.4, 2.6), 'bronze', .4); boulon((64.8, y, zdeck(y)+10.6), UX, .5)
for y in (-100, -52, -4, 44): boite('Patte_guide', (64, y, zdeck(y)+11.5), (1.4, 1.6, 4), 'fer_noir', .2)

# ====================== lisse de laiton et montants ======================
LISSE = pivot('lisse', (0, -24, zdeck(-24)+100))
RANGS = (-72., 8., 88.)
def zl(y): return zdeck(y)+100
with pris(LISSE):
    tuyau('Lisse', [V((0, -122, zl(-122))), V((0, 118, zl(118)))], 2.0, 'laiton_mat', lisse=False, n=10)
    for y in (-122, 118): disque('Bouton', (0, y, zl(y)), U, 3.3, 3.4, 'laiton', 12, 1.2)
    for k, yr in enumerate(RANGS):
        y = yr-31; z = zl(y)
        tige((-61, y, z), (61, y, z), 1.8, 'laiton_mat', 10, 'Traverse_lisse')
        disque('Brasure', (0, y, z), UX, 3.0, 5.0, 'bronze', 10, .8)
        for s in (1, -1):    # poignées dorées par les mains
            bague((s*31+(k-1)*8, y, z), UX, 1.6, 2.35, 17, 'laiton', 10, 'Poignee')
            for d in (-9.4, 9.4): bague((s*31+(k-1)*8+d, y, z), UX, 1.6, 3.0, 1.4, 'bronze', 6)
for s in (1, -1):
    for y, nom in ((-103, 0), (57, 1)):
        a = V((s*64.4, y+6, zhaut(y+6)+.5)); b = V((s*61, y, zl(y)))
        tuyau('Montant', [a, V((s*64.5, y+4, zhaut(y)+22)), V((s*63, y+1, zl(y)-14)), b], 1.7, 'fer_noir', n=6)
        boite('Embase', (a.x, a.y, a.z+.6), (3.4, 9, 1.4), 'fer_noir', .3); boulon((a.x, a.y-3, a.z+1.3), UZ, .6); boulon((a.x, a.y+3, a.z+1.3), UZ, .6)
        disque('Manchon', (s*61, y, zl(y)), UX, 3.0, 4.0, 'bronze', 10, .7); graisseur((s*61, y, zl(y)+2.8), UZ, .6)
        tige(V((s*64.5, y+5, zhaut(y)+14)), V((s*65, y+22, zhaut(y+22)+.5)), 1.0, 'fer_noir', 6, 'Contrefiche')

# ====================== livrets pendus à la lisse ======================
LIVRETS = []
for k, (x, y, lg, txt) in enumerate(((-47, -103, 14, '4202'), (48, -103, 20, '4202'), (-13, -23, 11, '4217'), (45, -23, 16, '4202'), (-50, 57, 18, '4209'), (14, 57, 12, '4202'))):
    z = zl(y)-2; q = pivot(f'livret_{k}', (x, y, z), LISSE, UX, UY); LIVRETS.append(q)
    with pris(q):
        anneau('Anneau', (x, y, z+1.6), UX, 1.7, 2.6, .7, 'acier', 10, .1)
        chaine([V((x, y, z)), V((x, y, z-lg))], 5.4, 1.2, False, 'fer_noir')
        tige((x, y, z-lg+2.5), (x, y, z-lg-2.0), .5, 'acier', 6, 'Crochet_livret')
        boite('Livret', (x, y, z-lg-6.6), (9.5, 1.8, 12.5), 'fer_blanc' if k % 3 else 'email_blanc', .5)
        boite('Dos', (x-4.6, y, z-lg-6.6), (1.4, 2.4, 13), 'laiton_mat', .4); boite('Oreille', (x, y, z-lg), (2.4, 1.2, 2.4), 'laiton', .3)
        for s in (-1,):     # la somme est peinte côté rue : un passant la lit
            F = base3((x+.4, y+s*.95, z-lg-6), UX*-s, UY*s); mot(txt+' TH', F, 2.5)
ancre('interaction', (48, -96, zl(-103)-30), (0, 1, 0), action='livret', nom='Livrets pendus à la lisse')

# ====================== proue ======================
def yn(x, k=0.): return -152-24*(1-(x/66.)**2)-k
def tole_proue(z0, z1, mat, k=0., ep=1.2, x0=-66, x1=66, nx=16, nom='Etrave'):
    X = np.linspace(x0, x1, nx); Vv = []
    for e in (k, k-ep):
        for z in (z0, z1): Vv += [(x, yn(x, e), z(x) if callable(z) else z) for x in X]
    n = nx; F = []
    for i in range(n-1):
        F += [[i, i+1, n+i+1, n+i], [2*n+i+1, 2*n+i, 3*n+i, 3*n+i+1], [n+i, n+i+1, 3*n+i+1, 3*n+i], [i+1, i, 2*n+i, 2*n+i+1]]
    F += [[0, n, 3*n, 2*n], [n-1, 3*n-1, 4*n-1, 2*n-1]]
    return maillage(nom, Vv, F, mat, lisse=35.)
zet = lambda x: 90+9*(1-(x/66.)**2)
sale(tole_proue(58, zet, 'peinture_rouge'), .35)
tole_proue(52, 58.4, 'fer_noir', .6, 2.2, nom='Semelle_etrave'); tole_proue(lambda x: zet(x)-.6, lambda x: zet(x)+2.8, 'laiton_mat', .8, 2.6, nom='Liston')
for z in (61.5, lambda x: zet(x)-4): tetes([V((x, yn(x, .1), z(x) if callable(z) else z)) for x in np.linspace(-61, 61, 8)], -UY, .9)
for x in (-44,):    # couvre-joints verticaux
    tuyau('Joint', [V((x, yn(x), 60)), V((x, yn(x), zet(x)-3))], 1.0, 'fer_noir', lisse=False, n=4)
for s in (1, -1):
    # cornière d'angle boulonnée entre joue et étrave
    tuyau('Corniere', [V((s*65.6, -154.0, 54)), V((s*65.6, -154.0, 90))], 2.0, 'fer_noir', lisse=False, n=6)
    for z in (58, 74):
        boite('Gousset', (s*65.3, -147, z), (1.8, 15, 5.5), 'fer_noir', .4); boulon((s*66.3, -144, z), UX*s, 1.0, 'laiton'); boulon((s*66.3, -150, z), UX*s, 1.0, 'acier')
    # décrottoir : il part sur la cendre damée, la lame nettoie le bandage
    tuyau('Bras_decrottoir', [V((s*65.5, -134, zbas(-132)+3)), V((s*67, -132.5, 24)), V((s*68.6, -127.5, 17))], 1.2, 'fer_noir', n=6)
    boite('Lame_decrottoir', (s*68.6, -126.9, 17), (7.5, 1.4, 5.0), 'acier', .3)
    # ferrures sous l'étrave, qui laissent voir le tambour
    tuyau('Jambe_etrave', [V((s*40, yn(40, -1.4), 55)), V((s*54, -150, 40)), V((s*65, -133, zbas(-132)+2))], 1.3, 'fer_noir', n=6)
# numéro de course : tôle émaillée que lisent les files des postes
plaque('Numero', [rectangle(34, 19, 4)], 1.0, base3((-24, yn(-24, -.1), 76), V((1, -.264, 0)), V((-.264, -1, 0))), 'email_blanc', .25)
Fn = base3((-24, yn(-24, .55), 76), V((1, -.264, 0)), V((-.264, -1, 0))); mot('127', Fn@T((0, 1.2, 0)), 13); mot('COULERIE  ·  2 100 TH', Fn@T((0, -6.8, 0)), 2.4)
for x in (-14.5, 14.5):
    for z in (-6.5, 6.5): boulon(Fn@V((x, z, -.1)), -UY, 1.0, 'laiton')
plaquette((-24, yn(-24, .5), 91.5), V((-.264, -1, 0)), [(1.4, 'PROPRIÉTÉ', 2.3), (-1.8, 'DE LA FONDERIE', 2.3)], 23, 8.5)
# pare-chocs de cendre et crochet de remorquage (tiré à la chaîne quand il meurt)
tuyau('Butoir', [V((x, yn(x, 2.2), 55)) for x in np.linspace(-50, 50, 5)], 2.2, 'fer_noir', n=6)
for x in (-34, 34): tige((x, yn(x, -1), 55), (x, yn(x, 2.4), 55), 1.6, 'fonte', 8)
anneau('Crochet', (14, yn(14, 3.6), 50.5), UY, 2.8, 4.4, 1.6, 'acier', 12, .4)
chaine([V((14, yn(14, 3.8), 47.4)), V((2, yn(2, 5.0), 36)), V((-16, yn(-16, 5.0), 34)), V((-32, yn(-32, 4.6), 41)), V((-36, yn(-36, 2.6), 53.5))], 5.5, 1.6, False, 'fer_noir')
rapiece_p = plaque('Rapiecage_etrave', [rectangle(17, 16, 2)], .8, base3((-53, yn(-53, .4), 72), V((.89, -.45, .1)), V((-.45, -.89, 0))), 'tole', .2)
tetes([V((x, yn(x, 1.3), z)) for x in (-58, -48) for z in (67, 77)], -UY, .8, 'acier')
# train du compte-pas à découvert : z16 (2 tours par cycle) -> z32 -> z16, module 8, sur une platine tangente à l'étrave
Fg = base3((28, yn(28, 0), 75), V((1, .3085, 0)), V((.3085, -1, 0)))
def G_(u, v, w): return Fg@V((u, v, w))
plaque('Platine_train', [[(-23, 8), (-18, 16), (-10, 15), (11, 10), (24, -1), (24, -11), (16, -13), (4, -14), (-10, -9), (-21, 2)]], 1.2, Fg@T((0, 0, 1.5)), 'fer_noir', .3)
Ga = Fg@T((18.04, -6.57, 3.3))
Gb, pa = engrener(Ga, .8, 16, 32, rad(160))
Gc, pb = engrener(Gb, .8, 32, 16, rad(150), pa)
dent('Etrave_z16', .8, 16, 2.2, Ga, 'acier', 4/9, trou=1.6)
dent('Etrave_z32', .8, 32, 2.0, Gb@Matrix.Rotation(pa, 4, 'Z'), 'laiton', -2/9, trou=1.8, bras=6, moyeu=3.6)
dent('Etrave_z16h', .8, 16, 2.2, Gc@Matrix.Rotation(pb, 4, 'Z'), 'cuivre', 4/9, trou=1.6)
AXG = [M.translation for M in (Ga, Gb, Gc)]
for c in AXG:
    n_ = Fg.to_3x3()@UZ; tige(c-n_*7, c+n_*3.4, 1.9, 'acier_poli', 8, 'Axe_etrave'); disque('Chapeau_etrave', c+n_*1.6, n_, 2.7, 1.4, 'bronze', 8, .4)
n_ = Fg.to_3x3()@UZ
for a, b in zip(AXG, AXG[1:]): tige(a+n_*2.4, b+n_*2.4, 1.0, 'laiton_mat', 6, 'Pont_etrave')
for u, v in ((-19, 12), (20, -10), (-4, -9), (10, 9)): tige(G_(u, v, -5.5), G_(u, v, 1.6), 1.1, 'bronze', 6, 'Entretoise_etrave'); boulon(G_(u, v, 2.1), n_, 1.0, 'acier')
tige(AXG[0]-n_*6, V((46, -148, 70)), 1.0, 'acier', 6, 'Arbre_etrave')

# ====================== mât, arbres et compte-pas ======================
YM = -150.
tige((-65, -137, 84), (65, -137, 84), 2.4, 'fer_noir', 10, 'Poutre_proue')
for s in (1, -1): anneau('Patte_poutre', (s*63.5, -137, 84), UX, 2.2, 4.6, 1.8, 'fer_noir', 10)
tour('Pied_mat', [(0,0), (11,0), (11,2.5), (7,5), (5.6,12), (0,12)], T((0, YM, 72)), 'fonte', 14); couronne_vis(T((0, YM, 74.6)), 9, 6, .9, 0, 'acier')
tuyau('Bras_pied', [V((0, -137, 84)), V((0, YM, 76))], 3.0, 'fonte', n=8)
for x in (-26, 26): tuyau('Hauban_pied', [V((x, -137, 84)), V((x*.3, YM+1, 75))], 1.2, 'fer_noir', n=6)
tour('Fut_mat', [(0,0), (7.8,0), (6.0,22), (5.0,58), (6.4,61), (6.4,65), (0,65)], T((0, YM, 83)), 'fonte', 12)
for z in (98, 136): anneau('Bague_mat', (0, YM, z), UZ, 4.8, 7.6 if z < 100 else 6.6, 2.2, 'laiton_mat', 14)
for s in (1, -1):
    tige((s*64.6, -124, zhaut(-124)), (s*4.8, YM+1, 136), 1.1, 'fer_noir', 6, 'Hauban_mat')
    bague((s*64.6, -124, zhaut(-124)+1.2), UZ, 0, 2.6, 2.6, 'bronze', 8)
    anneau('Ridoir', V((s*64.6, -124, zhaut(-124))).lerp(V((s*4.8, YM+1, 136)), .25), V((s*4.8, YM+1, 136))-V((s*64.6, -124, zhaut(-124))), 1.0, 2.2, 8, 'laiton_mat', 6)
# deux arbres montent du côté +X : barillet -> came du masque, train -> compte-pas
def renvoi(p): boite('Renvoi', p, (4.6, 4.6, 4.6), 'fonte', .9); boulon((p[0], p[1]-2.3, p[2]), -UY, .8, 'laiton')
def arbre(pts, r=.8):
    for a, b in zip(pts, pts[1:]):
        tige(a, b, r, 'acier', 6, 'Arbre_renvoi')
        d = V(b)-V(a)
        for t in (.5,): bague(V(a)+d*t, d, r*.8, r*1.9, 1.4, 'bronze', 6, 'Collier_arbre')
    for p in pts[1:-1]: renvoi(p)
cd = Bd.translation; arbre([V((68.2, cd.y, cd.z)), V((68.2, -142, 62)), V((46, -148, 70)), V((11, -154, 100)), V((11, -156, 128))])
arbre([V((68.2, cb.y, cb.z)), V((68.2, -130, 47)), V((68.2, -136, 72)), V((14.4, -143, 112)), V((14.4, YM, 146.5))])
for x, y, z in ((68.2, -142, 62), (68.2, -136, 72)): tige((64, -137, z+6), (x, y, z), 1.0, 'fer_noir', 6, 'Potence_renvoi')
# compte-pas : quatre tambours d'émail sous le masque, tournés vers la rue
CP = V((0, -159, 126))
def tambour_chiffre(x, val, nom, tous=False):
    c = V((x, CP.y, CP.z)); o = disque(nom, c, UX, 4.6, 4.7, 'email_blanc', 20, .25)
    for k in (range(10) if tous else (-1, 0, 1)):
        a = k*rad(36); d = V((0, -math.cos(a), math.sin(a))); up = V((0, math.sin(a), math.cos(a)))
        mot(str((val+k) % 10), base3(c+d*4.66, UX, d), 4.0)
    return o
for i, v in enumerate((0, 1, 2)): tambour_chiffre(-7.8+i*5.2, v, 'Chiffre_fixe')
UNIT = pivot('unites', (7.8, CP.y, CP.z), None, UX, UY)
with pris(UNIT):
    tambour_chiffre(7.8, 7, 'Chiffre_unites', True); disque('Roue_a_doigt', (10.9, CP.y, CP.z), UX, 3.4, .8, 'laiton', 10, .15)
tige((-13, CP.y, CP.z), (13.5, CP.y, CP.z), .8, 'acier_poli', 6)
# châsse de fonte, ouverte devant
for x in (-11.6, 12.4): plaque('Flasque', [arrondir([(-166, 119), (-150, 118), (-148, 134), (-160, 135), (-166, 130)], .1)], 1.4, base3((x, 0, 0), UY, UX), 'fonte', .3); boulon((x+(1 if x > 0 else -1)*.8, CP.y, CP.z), UX*(1 if x > 0 else -1), .8, 'laiton')
boite('Fond_chasse', (0, -153, 126), (24, 2, 14), 'fonte', .5); boite('Toit_chasse', (0, -158.5, 134.2), (26, 13, 1.6), 'laiton_mat', .5); boite('Sole', (0, -157, 119), (24, 8, 1.6), 'fonte', .4)
for z in (121.4, 130.6): boite('Lisiere', (0, -164.6, z), (23, .8, 1.4), 'laiton', .2)
boite('Doigt', (10.9, CP.y+1.5, CP.z-4.4), (.9, 3.6, 1.0), 'acier', .2); tige((10.9, -154, CP.z-4.4), (10.9, CP.y+3, CP.z-4.4), .5, 'acier', 6)
boite('Cle_zero', (-14.2, CP.y, CP.z), (1.0, 4.5, 1.6), 'acier_poli', .3); tige((-14.2, CP.y, CP.z), (-12, CP.y, CP.z), .6, 'acier', 6)
plaquette((0, -165.3, 116.6), -UY, [(0, 'PAS LIVRÉS', 2.2)], 19, 3.8)
tige((0, -165.2, 117.5), (0, -156, 119), .8, 'fer_noir', 6)

# ====================== le masque ======================
MC = V((0, -146, 171))
tige((0, YM, 146), (0, YM, 152), 3.2, 'acier_poli', 10, 'Pivot_axe'); anneau('Crapaudine', (0, YM, 149), UZ, 3.0, 6.6, 2.6, 'bronze', 16)
MASQ = pivot('masque', (0, YM, 150))
IRIS = []
def MW(x, y, z): return MC+V((x, y, z))     # y local : vers les marcheurs
def bombe(x, z): return 6.0*max(0., 1-(x/29.)**2)+1.6*max(0., 1-(z/24.)**2)
def contour_m(a):
    """52 x 42 : front large, menton coupé, coin haut ébréché"""
    c, s = math.cos(a), math.sin(a); e = 3.4 if s > 0 else 2.3
    x = 26*math.copysign(abs(c)**(2/e), c); z = 21*math.copysign(abs(s)**(2/e), s)
    if s < 0: x *= 1-.16*(-z/21)**2
    k = math.degrees(a) % 360
    if 36 < k < 52: q = 1-((36, .985), (40, .9), (44, .93), (47, .86), (52, 1.0))[0][1]*0; f = np.interp(k, [36, 39, 43, 46, 49, 52], [1, .9, .92, .84, .93, 1]); x *= f; z *= f
    return x, z
AS = np.unique(np.r_[np.linspace(0, 2*np.pi, 44, endpoint=False), np.radians([39, 43, 46, 49])])
def coque_masque():
    n = len(AS); Q = (0.001, .4, .7, .9, 1.0); Vv = []
    for face, dy in ((1, 0.), (-1, -2.6)):
        for q in Q:
            for a in AS:
                x, z = contour_m(a); x *= q; z *= q; Vv.append(MW(x, bombe(x, z)+dy, z))
    F = []; m = len(Q)
    for i in range(m-1):
        for j in range(n):
            a, b, c, d = i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j
            F.append([a, d, c, b]); F.append([m*n+a, m*n+b, m*n+c, m*n+d])
    for j in range(n):
        a, b = (m-1)*n+j, (m-1)*n+(j+1) % n; F.append([a, m*n+a, m*n+b, b])
    F.append(list(range(n))); F.append([m*n+j for j in range(n)][::-1])
    return maillage('Masque', Vv, F, 'fonte', lisse=40.)
with pris(MASQ):
    sale(coque_masque(), .45)
    # bourrelet de coulée et vis de bord
    bord = [MW(*(lambda x, z: (x*.93, bombe(x*.93, z*.93)+.5, z*.93))(*contour_m(a))) for a in AS]
    tuyau('Bourrelet', bord+[bord[0]], 1.8, 'laiton', lisse=False, n=5, bouts=False)
    for a in np.arange(12)*math.pi/6+.13:
        x, z = contour_m(a); x *= .845; z *= .845; boulon(MW(x, bombe(x, z)+.1, z), UY, .75, 'laiton')
    # arête de joint de moule, du front à la base, contournant l'optique
    tuyau('Arete', [MW(x, bombe(x, z)+.2, z) for x, z in ((3, 18.5), (4.5, 12), (6.5, 6), (5.5, -1), (2.5, -8), (1, -18))], .8, 'fonte', n=4)
    # orbite : une seule optique, profonde
    oy = bombe(-9, 4); O = MW(-9, oy, 4)
    tour('Orbite', [(10.8,-.8), (10.4,1.2), (9.0,2.6), (8.0,2.2), (7.4,3.4), (6.3,4.4), (5.6,4.2), (5.2,2.2)], repere(O, UY), 'laiton', 28)
    couronne_vis(repere(O+UY*2.3, UY), 9.2, 8, .5, 0, 'acier', a0=.3)
    disque('Fond_oeil', O+UY*.9, UY, 5.6, 1.4, 'trou', 20, .2)
    tour('Lentille', [(4.3,0), (3.9,.8), (2.6,1.5), (0,1.9)], repere(O+UY*1.5, UY), 'verre_ambre', 18)
    tour('Ame', [(1.5,0), (1.5,2.3), (1.0,2.7), (0,2.8)], repere(O+UY*1.2, UY), 'lampe', 10)['intensite'] = .7
    # diaphragme : six lames pivotant sur leur couronne
    bague(O+UY*4.0, UY, 4.5, 5.9, 1.0, 'fer_noir', 18, 'Porte_lames')
    for k in range(6):
        a = k*math.pi/3; C_ = O+V((5.0*math.cos(a), 4.55+.07*k, 5.0*math.sin(a)))
        q = pivot(f'iris_{k}', C_, MASQ, UY); IRIS.append(q)
        with pris(q):
            def pt(r, b): return (O.x+r*math.cos(b), O.z+r*math.sin(b))
            L_ = [pt(5.5, a-.2), pt(5.4, a+.75), pt(3.3, a+1.25), pt(2.5, a+.75), pt(3.4, a-.05)]
            maillage('Lame_iris', [V((x, O.y+4.55+.07*k, z)) for x, z in L_], [(0,1,2,3,4)], 'acier' if k % 2 else 'fer_noir').data.flip_normals()
            disque('Pivot_lame', C_, UY, .65, .8, 'laiton', 6, .2)
    lampe(O+UY*9, 25, (1., .6, .2), 2.5, d=(0, 1, -.35), angle=70, parent=MASQ, groupe='signal')
    ancre('regard', O+UY*5, (0, 1, 0), parent=MASQ)
    # grille de voix : rosace de seize anches, l'une manque
    R0 = MW(10.5, bombe(10.5, -7)+.2, -7)
    disque('Fond_voix', R0, UY, 10.6, 1.6, 'trou', 24, .2)
    anneau('Cadre_voix', R0+UY*1.3, UY, 10.2, 12.0, 2.2, 'laiton_mat', 24, .5)
    couronne_vis(repere(R0+UY*2.3, UY), 11.1, 6, .45, 0, 'acier', a0=.5)
    PEIGNES = [pivot(f'peigne_{j}', R0, MASQ, UY) for j in (0, 1)]
    for k in range(16):
        a = k*math.pi/8+.1; d = V((math.cos(a), 0, math.sin(a))); t = V((-d.z, 0, d.x))
        if k == 11:     # anche faussée, cassée au pied : il ne sait plus dire droite
            boite('Moignon', (0,0,0), (.9, .7, 2.2), 'acier', .1, base3(R0+d*3.8+UY*1.2, t, UY)@T((0,0,0))); tetes([R0+d*3.6+UY*1.0], UY, .55, 'cuivre'); continue
        Mx = base3(R0+UY*.86, d, UY); avant_ = set(bpy.data.objects)
        maillage('Anche', [Mx@V((x, y, 0)) for x, y in ((3.0,-.55), (9.6,-1.15), (9.6,1.15), (3.0,.55))], [(0,1,2,3)], 'laiton' if k % 5 else 'cuivre').data.flip_normals()
        tetes([R0+d*3.6+UY*1.0], UY, .5, 'fer_noir')
        attacher(set(bpy.data.objects)-avant_, PEIGNES[k % 2])
    disque('Moyeu_voix', R0+UY*1.6, UY, 2.7, 2.0, 'bronze', 14, .6); boulon(R0+UY*2.7, UY, .9)
    for x, z in ((-15, -10), (-18, -6), (-12, -14)):   # ouïes de refroidissement
        boite('Ouie', (0,0,0), (6, 1.2, 1.1), 'trou', .2, T(MW(x, bombe(x, z)+.1, z))@Matrix.Rotation(rad(24), 4, 'Y'))
    plaquette(MW(12.5, bombe(12.5, 12)+.6, 12.5), UY, [(1.0, 'N° 127', 3.2), (-2.4, 'GAUCHE', 1.9)], 16, 8.5)
    # --- dos, côté rue : nervures, boîte à came, balancier
    for x in (-16, 0, 16):
        tuyau('Nervure', [MW(x*1.1, bombe(x, z)-3.0, z) for z in (-17, -8, 0, 8, 17)], 1.1, 'fonte', n=4)
    tuyau('Nervure_h', [MW(x, bombe(x, 11)-3.0, 11) for x in (-23, -12, 0, 12, 23)], 1.1, 'fonte', n=6)
    for x, z in ((-21, 15), (21, 15), (-19, -13), (19, -13), (-23, 0), (23, 0)):
        boulon(MW(x, bombe(x, z)-2.7, z), -UY, 1.0)
    CB = MW(0, 1.6, -4)
    disque('Boite_came', CB, UY, 11.5, 7.0, 'laiton_mat', 24, 1.0)
    anneau('Lunette_came', CB+UY*-3.9, UY, 8.6, 11.0, 1.6, 'laiton', 24, .4); couronne_vis(repere(CB+UY*-4.6, -UY), 9.8, 8, .5, 0, 'acier')
    disque('Fond_came', CB+UY*-3.7, UY, 8.8, .6, 'trou', 20, .1)
    plaque('Came', [[((3.4+1.6*max(0, math.sin(a*2))+.9*math.sin(a*5))*math.cos(a)-2.6, (3.4+1.6*max(0, math.sin(a*2))+.9*math.sin(a*5))*math.sin(a)) for a in np.linspace(0, 2*np.pi, 36, endpoint=False)]], 1.0, base3(CB+UY*-4.3, UX, -UY), 'acier_poli', .15)
    disque('Axe_came', CB+V((-2.6, -5.1, 0)), UY, 1.1, 1.0, 'bronze', 8, .2)
    tige(CB+V((2.0, -4.8, .5)), CB+V((8.0, -4.8, 6.0)), .55, 'laiton', 6, 'Suiveur'); disque('Galet_came', CB+V((2.0, -4.8, .5)), UY, 1.1, .9, 'acier', 8, .2)
    BAL = CB+V((3.4, -5.0, -3.6))
    bal = anneau('Balancier', BAL, -UY, 3.0, 3.9, .7, 'laiton', 20, .15); os_b = oscillant(bal, 1.9, 2.0, 0, parent=MASQ)
    with pris(os_b):
        tige(BAL+V((-3.2, 0, 0)), BAL+V((3.2, 0, 0)), .35, 'laiton', 6); tige(BAL+V((0, 0, -3.2)), BAL+V((0, 0, 3.2)), .35, 'laiton', 6)
    tige(BAL+V((0, 1.6, 0)), BAL+V((0, -1.0, 0)), .5, 'acier_poli', 6)
    # fourche qui le porte sur le mât
    for s in (1, -1):
        tuyau('Fourche', [V((0, YM, 151)), V((s*9, YM-1, 154)), V((s*13.5, -147.6, 160)), V((s*14, -143.6, 166))], 1.7, 'fer_noir', n=8)
        boulon(V((s*14, -145.6, 166)), -UY, 1.2, 'laiton')
    disque('Tete_pivot', (0, YM, 152.6), UZ, 5.2, 3.0, 'fonte', 12, .6)
    # tube de la came vers le miroir
    tuyau('Tube_miroir', coudes([MW(3, 1.0, 6), MW(8, -8.5, 10), MW(17, -8.5, 20), MW(17, -8.5, 58)], 4), 1.5, 'laiton_mat', lisse=False, n=8)
    anneau('Bride_tube', MW(17, -8.5, 32), UZ, 1.4, 2.8, 1.6, 'bronze', 10); anneau('Bride_tube', MW(17, -8.5, 46), UZ, 1.4, 2.8, 1.6, 'bronze', 10)
    tuyau('Patte_tube', [MW(17, -7.5, 24), MW(17, 2.6, 20)], 1.0, 'fer_noir', n=6)
    # miroir d'angle : la came surveille la route
    MI = MW(17, -10.5, 63)
    Mm = base3(MI, UX, V((0, -.85, -.52)))
    plaque('Cadre_miroir', [rectangle(17, 12, 4), rectangle(13.4, 8.8, 2.5)], 1.6, Mm, 'laiton', .4)
    plaque('Miroir', [rectangle(14, 9.4, 2.5)], .5, Mm@T((0,0,-.1)), 'acier_poli', .1)
    boite('Dos_miroir', MI+V((0, 2.2, -.4)), (16.6, 2.4, 11), 'laiton_mat', 1.0)
    boite('Auvent_miroir', MI+V((0, -.6, 5.9)), (19, 7.5, .9), 'fer_noir', .3)

# la came du masque le tourne par un pignon de 12 sur une couronne de 24, module 8, sous le menton
CR_ = T((0, YM, 145.6))
Gp, pg = engrener(CR_, .8, 24, 12, 0.)
with pris(MASQ): dent('Couronne_masque', .8, 24, 2.4, CR_, 'laiton', 0., trou=6.1)
PIGN = pivot('pignon_masque', Gp.translation)
with pris(PIGN): dent('Pignon_masque', .8, 12, 2.8, Gp@Matrix.Rotation(pg, 4, 'Z'), 'acier', 0., trou=.7)
disque('Ecrou_masque', (14.4, YM, 147.8), UZ, 2.0, 1.6, 'bronze', 6, .3)

# ====================== lanterne de proue (il sort à 5 h 10) ======================
tuyau('Crosse', [V((0, YM, 98)), V((-12, -154, 110)), V((-27, -164, 126)), V((-34, -168, 120))], 1.4, 'fer_noir', n=8)
LANT = pivot('lanterne', (-34, -168, 119.6))
with pris(LANT):
    anneau('Maille', (-34, -168, 118.2), UY, 1.4, 2.1, .7, 'acier', 10, .1)
    tour('Chapeau_l', [(0,7), (1.6,6.6), (2.0,5), (7.0,1.6), (7.4,0), (0,0)], T((-34, -168, 109.8)), 'laiton_mat', 8)
    tour('Verre_l', [(5.0,0), (5.6,7), (5.0,13)], T((-34, -168, 97.0)), 'verre', 8)
    tour('Cul_l', [(0,-3), (2.0,-2.4), (6.2,-.4), (6.2,1.0), (0,1.0)], T((-34, -168, 97.0)), 'laiton_mat', 8)
    for a in np.arange(4)*math.pi/2+.4: tige((-34+5.8*math.cos(a), -168+5.8*math.sin(a), 97.5), (-34+5.8*math.cos(a), -168+5.8*math.sin(a), 110.5), .45, 'fer_noir', 5)
    tour('Flamme', [(0,0), (1.5,1.5), (1.0,4), (0,6)], T((-34, -168, 100)), 'lampe', 8)['intensite'] = 1.
    tige((-34, -168, 97.5), (-34, -168, 100.5), 1.2, 'cuivre', 6); tige((-34, -168, 116), (-34, -168, 117.5), .5, 'acier', 6)
    lampe((-34, -168, 103), 80, (1., .66, .3), 7., parent=LANT, groupe='rue')

# ====================== places et collisions ======================
rang = 0
for k, yr in enumerate(RANGS):
    for s in (-1, 1):
        x = s*31+(k-1)*8
        ancre('poste', (x, yr, zdeck(yr)), (0, -1, 0), metier='marcheur', rang=rang, piece='ouvre_serie_vii', cycle='marche', vitesse_pas=1.2); rang += 1
boite_col((0, 0, 30), (142, 300, 40)); boite_col((0, -158, 130), (50, 30, 110))
for s in (1, -1): boite_col((s*66, 15, 66), (4, 310, 30))

# ====================== mouvements ======================
MOIT = lambda x: x*x*(3-2*x)
def tapis(s0):
    for i, q in enumerate(LAMES):
        p, n = chemin(i*PAS+s0); q.matrix_local = base3(p, UX, n)
def commun(t, ballant, k=2, masque=0., pique=0., frein=0., vibr=0., iris=0., voix=0.):
    for q in IRIS: tourner(q, z=iris)
    for j, q in enumerate(PEIGNES): tourner(q, z=voix*(1 if j else -1))
    for i, q in enumerate(LIVRETS): tourner(q, z=ballant*onde(t, k, i*.17))
    tourner(MASQ, x=pique, z=masque); tourner(PIGN, z=-2*masque)
    tourner(FREIN, z=frein)
    placer(LISSE, dz=vibr)
    tourner(LANT, x=ballant*.6*onde(t, k, .3), y=ballant*.4*onde(t, k, .1))
def repos(t):
    commun(t, 2.0, 1, masque=9*onde(t)+3*onde(t, 2, .2), pique=2*onde(t, 2), frein=0., iris=7+9*onde(t, 1, .3))
def marche(t):
    u = t % 1.; tapis(L_RUB*u)
    for q, w in TOURNE: tourner(q, z=360*4.5*w*u)
    n = u*10; k = math.floor(n); a = 36*(k+MOIT(min(1., (n-k)/.3)))
    tourner(UNIT, z=a % 360 if u else 0.)
    commun(u, 7.0, 8, masque=20*math.sin(2*math.pi*u)+3*onde(u, 3), pique=1.2*onde(u, 10), frein=7., vibr=.35*onde(u, 19), iris=3+4*onde(u, 3), voix=6*onde(u, 10))
def parle(t):
    u = t % 1.
    commun(u, 1.5, 2, masque=13*onde(u, 1), pique=-5*abs(onde(u, 2)), frein=0., iris=6-8*abs(onde(u, 2)), voix=9*onde(u, 4))
def froid(t):
    u = t % 1.; tr = .5*onde(u, 17) if .55 < u < .75 else 0.
    commun(u, 1.0, 1, masque=34+2*onde(u)+tr, pique=-11+1.0*onde(u, 1, .25), frein=-2., iris=30)
def peur(t):
    u = t % 1.
    commun(u, 4.0, 3, masque=180+4*onde(u, 3), pique=1.5*onde(u, 7), frein=-2.5, iris=-6)
cycle('repos', 5.0, repos)
cycle('marche', L_RUB/120., marche, avance=L_RUB/200.)
cycle('parle', 2.0, parle)
cycle('froid', 6.0, froid)
cycle('peur', 2.4, peur)

exporter(dict(titre='Porte-corps', resume='char de livraison des nouveaux coulés, mû par leur marche', fiche='docs/bestiaire/rouleurs/porte-corps.md', vitesse=.6, places=6, individu='Gauche-Seule'), taille=(140, 360, 250), tolerer=('Texte',))
