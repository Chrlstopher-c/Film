"""Étal au seau de la Halle (VIL-RUE-MAR-03 et 04) : tambour à calibres à la manivelle et fléau du seau.
Énergie : le bras du charbonnier (et la lampe brûle du pétrole). Transformation : pignon de 16 sur roue de 48, module 4.
Mouvement : un tour de manivelle, un tiers de tour de tambour ; la houille descend la pente de 6° et tombe par calibres.
Chaleur perdue : le verre de la lanterne. Entretien : graisseurs des deux paliers de bronze, trous débouchés à la broche,
plomb de la Fonderie sur le couteau. Le départ de tube emporte le relevé du jour."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('etal_au_seau', 'objet')
rg = np.random.default_rng(417)
_tour = tour
def tour(nom, profil, Mx, mat, n=None, mod=None): return _tour(nom, profil, Mx, mat, max(5, int(round((n or 10)*.66))), mod)

def pave(nom, centre, dims, mat, Mx=None):
    c, h = np.array(centre, float), np.array(dims, float)/2
    V = [tuple(c+h*(x, y, z)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    o = maillage(nom, V, [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], mat, lisse=30.)
    if Mx is not None: o.matrix_world = Mx
    return o
def fer(nom, a, b, c=4., mat='fer_noir'):
    a, b = V3(a), V3(b); d = b-a
    if c > 2.8: return pave(nom, (0, 0, 0), (c, c, d.length), mat, repere((a+b)/2, d))
    h = c/2; l = d.length/2       # petits fers : bouts noyés dans ce qui les porte, pas de fond
    o = maillage(nom, [(x*h, y*h, z*l) for z in (-1, 1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
                 [(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)], mat, lisse=30.)
    o.matrix_world = repere((a+b)/2, d); return o
def rond(nom, a, b, r, mat, n=5):
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0, 0), (r, 0), (r, L), (0, L)], repere(a, b-a), mat, n)
def clous(pts, n, r=.9, mat='bronze'):
    for p in pts:
        F = repere(p, n); q = r*1.15
        maillage('Rivet', [tuple(F@V3(v)) for v in ((q, 0, -.15), (0, q, -.15), (-q, 0, -.15), (0, -q, -.15), (0, 0, r*.7))], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat, lisse=75.)
def houille(p, r, plat=.85):
    """bloc de houille : octaèdre cabossé"""
    V = [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    Rm = Matrix.Rotation(float(rg.uniform(0, 6.3)), 3, 'Z')@Matrix.Rotation(float(rg.uniform(-.6, .6)), 3, 'X')
    W = [tuple(V3(p)+Rm@(V3(v)*r*float(rg.uniform(.75, 1.3)))*1.) for v in V]
    F = [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)]
    maillage('Houille', W, F, 'charbon', lisse=10.)
def tas(cx, cy, z0, lx, ly, h, nx=7, ny=5, grain=.6):
    """tas de poussier : nappe bosselée"""
    V = []; F = []
    for j in range(ny):
        for i in range(nx):
            u = i/(nx-1)*2-1; v = j/(ny-1)*2-1; q = max(0., (1-u*u)*(1-v*v))
            V.append((cx+u*lx/2, cy+v*ly/2, z0+h*q**.6+(float(rg.uniform(-grain, grain)) if q > 0 else 0)))
    for j in range(ny-1):
        for i in range(nx-1): a = j*nx+i; F.append((a, a+1, a+nx+1, a+nx))
    maillage('Poussier', V, F, 'charbon', lisse=40.)

def denture(nom, m, z, ep, Mx, mat, ri):
    """roue à dents trapézoïdales, sobre, inscrite au registre du contrôle (module et entraxe vrais)"""
    rp = m*z/2; ra = rp+m; rr = rp-1.16*m; g = 2*math.pi/z
    ext = [(q*math.cos(i*g+d*g), q*math.sin(i*g+d*g)) for i in range(z) for q, d in ((rr, -.36), (ra, -.15), (ra, .15), (rr, .36))]
    n = 4*z; V = [(x, y, h) for h in (-ep/2, ep/2) for x, y in ext]+[(ri*math.cos(i*g), ri*math.sin(i*g), h) for h in (-ep/2, ep/2) for i in range(z)]
    F = [(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)]
    b, t = 2*n, 2*n+z
    for i in range(z):
        j = (i+1) % z; o = 4*i; o2 = 4*j
        for dn, c in ((n, t), (0, b)):
            f = [(c+i, o+dn, o+1+dn), (c+i, o+1+dn, o+2+dn), (c+i, o+2+dn, o+3+dn), (c+i, o+3+dn, c+j), (c+j, o+3+dn, o2+dn)]
            F += f if dn else [q[::-1] for q in f]
        F.append((b+j, b+i, t+i, t+j))
    o = maillage(nom, V, F, mat, lisse=25.); o.matrix_world = Mx; ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0., M=Mx.copy())); return o
def huileur(p):
    tour('Graisseur', [(.45, -.6), (.45, .6), (1.1, .9), (1.1, 2), (0, 2.6)], repere(p, UZ), 'laiton', 6)

# ================================================================ tambour à calibres
ANG = math.radians(6); U = V3((math.cos(ANG), 0, -math.sin(ANG))); E1 = V3((0, 1, 0)); E2 = V3((math.sin(ANG), 0, math.cos(ANG)))
C = V3((-52, 5, 121)); R = 35.; DL = 75.
def Q(s, th, r=R): return C+U*s+(E1*math.cos(th)+E2*math.sin(th))*r
tambour = pivot('tambour', C, None, U)

def manchon(s0, s1, r, mat, n=24, dedans=True):
    a = np.linspace(0, 2*np.pi, n+1)[:-1]; V = [tuple(Q(s, t, r)) for s in (s0, s1) for t in a]
    F = [(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)]
    maillage('Virole', V, F, mat, lisse=40.)
    if dedans:
        maillage('Virole_int', [tuple(Q(s, t, r-.35)) for s in (s0, s1) for t in a], [f[::-1] for f in F], 'tole', lisse=40.)
def trous(s0, s1, rang, autour, d, ovale=False):
    """trous emboutis en quinconce : losanges noirs posés sur la tôle"""
    V = []; F = []
    for i in range(rang):
        s = s0+(s1-s0)*(i+.5)/rang
        for k in range(autour):
            th = 2*math.pi*(k+.5*(i % 2))/autour
            et = 1.9 if (ovale and i < 3) else 1.        # ovalisés côté entrée
            da = d/2*et/R; n0 = len(V)
            V += [tuple(Q(s-d/2, th, R+.18)), tuple(Q(s, th-da, R+.18)), tuple(Q(s+d/2, th, R+.18)), tuple(Q(s, th+da, R+.18))]
            F.append((n0, n0+3, n0+2, n0+1))
    o = maillage('Trous', V, F, 'trou', lisse=20.)
def grille(s0, s1, rang, autour, plein):
    """tôle réellement percée : un cadre par maille, deux faces"""
    V = []; F = []; ds = (s1-s0)/rang; dt = 2*math.pi/autour
    for i in range(rang):
        for k in range(autour):
            sa, sb = s0+i*ds, s0+(i+1)*ds; ta = (k+.5*(i % 2))*dt; tb = ta+dt
            m = plein/2
            ext = [(sa, ta), (sb, ta), (sb, tb), (sa, tb)]; inn = [(sa+m, ta+m/R), (sb-m, ta+m/R), (sb-m, tb-m/R), (sa+m, tb-m/R)]
            for r, sens in ((R, 1), (R-.3, -1)):
                n0 = len(V); V += [tuple(Q(s, t, r)) for s, t in ext+inn]
                for j in range(4):
                    f = (n0+j, n0+(j+1) % 4, n0+4+(j+1) % 4, n0+4+j); F.append(f if sens > 0 else f[::-1])
    maillage('Grille_30', V, F, 'tole', lisse=25.)

with pris(tambour):
    manchon(-75, -26, R, 'tole')
    trous(-72, -28, 6, 20, 1.1, ovale=True)             # calibre 4
    manchon(-26, 23, R, 'tole')
    trous(-23, 20, 5, 17, 2.4)                          # calibre 12
    grille(24, 73, 3, 14, 3.6)                          # calibre 30
    for s in (-75, -26, 23.5, 74):
        _tour('Cercle_t', [(R-.6, -1.6), (R+.9, -1.6), (R+.9, 1.6), (R-.6, 1.6)], repere(C+U*s, U), 'fer_noir', 18)
    for s in (-75, 74):
        for k in range(6):
            th = k*math.pi/3+.2; clous([Q(s, th, R+.45)], (Q(0, th)-C).normalized(), .8)
    # longerons de la virole, rivetés
    for k in range(2):
        th = k*math.pi+.9
        fer('Couture', Q(-75, th, R+.3), Q(73, th, R+.3), 1.3, 'fer_noir')
    # pièce rapportée sur la tôle, d'une autre teinte, à quatre rivets
    V = [tuple(Q(s, th, R+.2)) for th in (-1.95, -1.84, -1.72, -1.61, -1.5) for s in (-14, 9)]
    maillage('Rustine', V, [(i, i+1, i+3, i+2) for i in (0, 2, 4, 6)], 'tole_rouillee', lisse=40.)
    for s in (-12.5, 7.5):
        for th in (-1.91, -1.54): clous([Q(s, th, R+.18)], (Q(0, th)-C).normalized(), .9, 'acier')
    # deux croisillons et l'arbre
    for s in (-74.5, 73.5):
        for k in range(4):
            th = k*math.pi/2+.5; fer('Rayon', C+U*s, Q(s, th, R-.3), 2.6, 'fer_noir')
        tour('Moyeu', [(0, -3), (5.5, -3), (5.5, 3), (0, 3)], repere(C+U*s, U), 'fonte', 10)
    rond('Arbre', C-U*82, C+U*88, 2.0, 'acier', 8)

# ---------------- engrenages : roue de 48 sur l'arbre, pignon de 16 à la manivelle, module 4, entraxe 12,8
A = repere(C+U*83.5, U)
ang = math.atan2(*reversed([(A.to_3x3().inverted()@V3((0, -.93, -.37))).x, (A.to_3x3().inverted()@V3((0, -.93, -.37))).y]))
Bp, ph = engrener(A, .4, 48, 16, ang)
pp = Bp.translation.copy()
with pris(tambour):
    denture('Roue_48', .4, 48, 2.0, A, 'laiton', 7.4)
    for k in range(4):
        v = A.to_3x3()@V3((math.cos(k*1.571+.3), math.sin(k*1.571+.3), 0)); fer('Bras_roue', C+U*83.5, C+U*83.5+v*7.8, 1.5, 'laiton')
    tour('Moyeu_roue', [(0, -1.6), (3.4, -1.6), (3.4, 1.6), (0, 1.6)], A, 'laiton_mat', 8)
    tour('Ecrou_roue', [(0, 0), (3.6, 0), (3.6, 2), (1.5, 3.2), (0, 3.2)], repere(C+U*84.3, U), 'acier', 6)
manivelle = pivot('manivelle', pp, None, U)
with pris(manivelle):
    denture('Pignon_16', .4, 16, 2.4, Bp@Matrix.Rotation(ph, 4, 'Z'), 'acier', 1.2)
    rond('Axe_pignon', pp-U*7, pp+U*9, 1.25, 'acier', 7)
    d = V3((0, -.45, .9)); d = (d-U*d.dot(U)).normalized()
    a0 = pp+U*6.5; a1 = a0+d*19
    fer('Bras_manivelle', a0-d*3, a1+d*2, 2.6, 'fonte')
    tour('Oeil_man', [(0, -2), (3.2, -2), (3.2, 2), (0, 2)], repere(a0, U), 'fonte', 8)
    rond('Contrepoids', a0-d*5.5-U*1.6, a0-d*5.5+U*1.6, 3.4, 'fonte', 8)
    fer('Queue', a0, a0-d*5.5, 2.2, 'fonte')
    rond('Axe_poignee', a1, a1+U*11, .9, 'acier', 6)
    tour('Poignee', [(0, 0), (1.5, 0), (2.1, 2), (1.6, 5.5), (2.2, 9), (0, 10)], repere(a1+U*1.6, U), 'acier_poli', 9)

# ---------------- chevalets du tambour, paliers de bronze graissés
for s, pied_x in ((-79, -126.), (79, 22.)):
    P = C+U*s; x = P.x; z = P.z
    for sg in (-1, 1):
        fer('Jambe', (x, 5+sg*30, 1.2), (x, 5+sg*3.5, z-4), 4.2)
        pave('Patin', (x, 5+sg*30, .9), (9, 9, 1.8), 'fonte')
        clous([(x+3, 5+sg*30, 1.8), (x-3, 5+sg*30, 1.8)], UZ, .8)
    fer('Entretoise_c', (x, -16, z*.32), (x, 26, z*.32), 2.8)
    tour('Palier', [(2.0, -3.2), (4.2, -3.2), (4.2, 3.2), (2.0, 3.2)], repere(P, U), 'bronze', 12)
    pave('Semelle_pal', (x, 5, z-5), (7, 12, 3), 'fonte')
    clous([(x, 5-4.5, z-3.5), (x, 5+4.5, z-3.5)], UZ, .9, 'acier')
    huileur((x, 5, z+3.6))
# lisses qui lient les deux chevalets, derrière
for k in (.18, .62):
    fer('Lisse', (-126, 5+30*(1-k)+3.5*k, C.z*k+3), (22, 5+30*(1-k)+3.5*k, (C+U*79).z*k+1), 3.)
# support du pignon : bras coudé boulonné au chevalet droit
q = pp-U*4.5
fer('Bras_pignon', (21, 5, (C+U*79).z-9), q, 3.2, 'fonte')
tour('Palier_pignon', [(1.2, -2), (2.8, -2), (2.8, 2), (1.2, 2)], repere(q, U), 'bronze', 10)
# plaque du métier, au chevalet gauche, et plaque du tambour
pave('Plaque_n', (-130.5, -16.2, 58), (14, .8, 6), 'laiton_mat'); texte('0238', base3((-130.5, -16.6, 58), UX, -UY), 4.2)
clous([(-130.5+sx*5.8, -16.6, 58) for sx in (-1, 1)], -UY, .6, 'acier')
fer('Porte_plaque', (-130.5, -16.2, 58), (-130.5, -10, 58), 3.)

# ---------------- trémie d'entrée, à gauche
def loft(nom, A_, B_, mat, ep=.5):
    """goulotte à quatre pans entre deux rectangles (4 points chacun), double face"""
    V = [tuple(p) for p in A_+B_]
    F = [(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)]
    maillage(nom, V, F, mat, lisse=20.)
    ca = sum((V3(p) for p in A_), V3())/4; cb = sum((V3(p) for p in B_), V3())/4
    V2 = [tuple(V3(p).lerp(ca, .05)) for p in A_]+[tuple(V3(p).lerp(cb, .05)) for p in B_]
    maillage(nom+'_int', V2, [f[::-1] for f in F], mat, lisse=20.)
def rect(c, lx, ly): c = V3(c); return [c+V3((sx*lx/2, sy*ly/2, 0)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
loft('Tremie', rect((-118, 8, 201), 30, 36), rect((-126, 6, 176), 11, 14), 'tole_rouillee')
loft('Bec_tremie', rect((-126, 6, 177), 11, 14), rect((-117, 5, 150), 10, 13), 'tole')
for c, lx, ly in (((-118, 8, 201), 31, 37),):
    P4 = rect(c, lx, ly)
    for i in range(4): fer('Ourlet', P4[i], P4[(i+1) % 4], 1.6, 'fer_noir')
    clous([V3((x, -9.35, 199)) for x in (-130, -122, -114, -106)], -UY, .8)
tas(-118, 8, 193, 31, 37, 4, 5, 5, .3)
for i in range(5): houille((-118+float(rg.uniform(-11, 11)), 8+float(rg.uniform(-14, 14)), 196+float(rg.uniform(-1, 2))), float(rg.uniform(2.6, 4.4)))

# ---------------- trois goulottes, trois bacs
def bac(cx, etiquette, mat='tole'):
    cy = -33.; l, p, h = 44., 46., 34.
    bas = rect((cx, cy, 1.8), l-5, p-6); haut = rect((cx, cy, h), l, p)
    loft('Bac', haut, bas, mat)
    pave('Fond_bac', (cx, cy, 1.9), (l-5.5, p-6.5, .8), 'fer_noir')
    for i in range(4): fer('Jonc_bac', haut[i], haut[(i+1) % 4], 2.8, 'fer_noir')
    for sx in (-1, 1):
        fer('Patin_bac', (cx+sx*14, cy-18, 1.2), (cx+sx*14, cy+18, 1.2), 2.4)
    for sx in (1,):
        tuyau('Oreille', [(cx+sx*(l/2-1), cy-7, h-6), (cx+sx*(l/2+2), cy-5, h-9), (cx+sx*(l/2+2), cy+5, h-9), (cx+sx*(l/2-1), cy+7, h-6)], .7, 'acier', lisse=False, n=4)
    y = cy-20.6
    pave('Ecusson', (cx, y-1.0, h*.55), (15, 2.2, 10), 'email_blanc')
    q = {'4': (.7, 3), '12': (1.4, 2), '30': (3.2, 1)}[etiquette]          # le calibre se lit aux trous percés dans l'écusson
    for i in range(q[1]):
        u = cx+(i-(q[1]-1)/2)*3.2
        V = [(u+q[0]*math.cos(t), y-2.16, h*.55+q[0]*math.sin(t)) for t in np.arange(7)*2*math.pi/7]
        maillage('Calibre', V+[(u, y-1.9, h*.55)], [list(range(7)), (1, 0, 7)], 'trou')      # la pointe cachée l'ancre dans l'écusson
    clous([(cx+sx*5.8, y-2.1, h*.55) for sx in (-1, 1)], -UY, .7, 'acier')
for cx, et in ((-102., '4'), (-54., '12'), (-6., '30')): bac(cx, et, 'tole' if cx != -54 else 'tole_rouillee')
# goulottes : de la virole au bac, penchées vers l'allée
for k, cx in enumerate((-102., -54., -6.)):
    zb = (C+U*(cx+52)).z-R-2.5
    loft('Goulotte', rect((cx, 2, zb), 44, 34), rect((cx, -22, 47), 18, 14), 'tole_rouillee' if k == 2 else 'tole')
    haut = rect((cx, 2, zb), 45, 35)
    for i in range(4): fer('Ourlet_g', haut[i], haut[(i+1) % 4], 1.5, 'fer_noir')
    # deux fers la tiennent à la lisse arrière
    for sx in (-1, 1): fer('Tenon_g', (cx+sx*20, 17, zb-1), (cx+sx*20, 24, (C+U*(cx+52)).z*.18+3), 1.6)
    clous([(cx+sx*18, -15.3, zb-1.2) for sx in (-1, 1)], -UY, .8)
# contenu : poussier, braisette, gaillette
tas(-102, -33, 25, 43, 45, 13, 9, 7, .7)
tas(-54, -33, 24, 43, 45, 8, 5, 5, .4)
for i in range(12):
    a = float(rg.uniform(0, 6.3)); q = math.sqrt(float(rg.uniform(0, 1)))
    u = 17*q*math.cos(a); v = 18*q*math.sin(a)
    houille((-54+u, -33+v, 23.8+8*max(0, (1-(u/21.5)**2)*(1-(v/22.5)**2))**.6), float(rg.uniform(1.7, 2.6)))
tas(-6, -33, 24, 43, 45, 6, 4, 4, .2)
for x, y, z in ((-18, -45, 29), (-7, -47, 29), (5, -42, 29), (-17, -31, 30), (-4, -32, 32), (8, -28, 29), (-12, -19, 29), (2, -17, 29), (-7, -38, 34)):
    houille((x, y, z), float(rg.uniform(5, 6.6)))
# grains en chute et poussier répandu
tas(-100, -48, .0, 58, 40, 2.6, 8, 6, .35)
for x, y, q in ((-72, -62, 3.), (-31, -60, 2.2), (17, -56, 2.8), (26, -44, 2.), (-78, -22, 2.6), (20, -36, 1.8)):   # tombés au sol
    maillage('Eclat', [(x+q, y, 0), (x, y+q*.8, 0), (x-q*.9, y, 0), (x, y-q, 0), (x+q*.2, y-q*.1, q*1.1)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], 'charbon', lisse=10.)
fer('Semelle_av', (-128, -22, 1.4), (24, -22, 1.4), 2.8)

# ================================================================ potence et fléau du seau
FX, FY, FZ, L = 86., -18., 168., 40.
PX, PY = 127., 30.
fer('Potence', (PX, PY, 0), (PX, PY, 214), 6.5)
pave('Pied_pot', (PX, PY, 2), (20, 20, 4), 'fonte'); clous([(PX+sx*7, PY+sy*7, 4) for sx in (-1, 1) for sy in (-1, 1)], UZ, 1.4)
for sx, sy in ((-1, 0), (0, -1), (0, 1)): fer('Gousset_pot', (PX+sx*9, PY+sy*9, 3), (PX, PY, 28), 2.8)
fer('Bras_pot', (FX-4, PY, 210), (PX+2, PY, 210), 5)
fer('Bras_av', (FX, PY+2, 210), (FX, FY-4, 210), 4.5)
fer('Jambe_pot', (PX, PY, 172), (FX+12, PY, 208), 3.4)
clous([(PX, PY-3.2, z) for z in (206, 214-2, 172)], -UY, 1.3)
for y in (FY-2.6, FY+2.6): pave('Chasse', (FX, y, 188), (3.6, 1.2, 46), 'fer_noir')
pave('Tete_chasse', (FX, FY, 209), (7, 9, 5), 'fonte')
rond('Couteau', (FX, FY-4.2, FZ), (FX, FY+4.2, FZ), 1.2, 'acier_poli', 6)
# secteur gravé en haut de l'aiguille
pts = [(math.sin(a)*35, math.cos(a)*35) for a in np.linspace(-.3, .3, 7)]+[(math.sin(a)*27, math.cos(a)*27) for a in np.linspace(.3, -.3, 7)]
plaque('Secteur', [pts[::-1]], .5, base3((FX, FY-3.35, FZ), UX, -UY), 'laiton_mat', .1)
for k, a in enumerate(np.linspace(-.24, .24, 5)):
    r0 = 29.5 if k != 2 else 27.8
    fer('Grad', (FX+math.sin(a)*r0, FY-3.7, FZ+math.cos(a)*r0), (FX+math.sin(a)*33.5, FY-3.7, FZ+math.cos(a)*33.5), .55 if k != 2 else 1., 'encre' if k != 2 else 'encre_rouge')
fleau = pivot('fleau', (FX, FY, FZ))
with pris(fleau):
    tour('Moyeu_f', [(0, -1.8), (4.2, -1.8), (4.2, 1.8), (0, 1.8)], repere((FX, FY, FZ), UY), 'laiton', 10)
    for s in (-1, 1):
        fer('Fleau', (FX, FY, FZ+.5), (FX+s*L, FY, FZ-.5), 2.8, 'acier')
        fer('Nervure', (FX, FY, FZ-6.5), (FX+s*L*.62, FY, FZ-.8), 1.4, 'acier')
        rond('Bout', (FX+s*L, FY-2.2, FZ-.5), (FX+s*L, FY+2.2, FZ-.5), 1.7, 'laiton', 8)
    fer('Jambette', (FX, FY, FZ-7), (FX, FY, FZ), 2, 'acier')
    maillage('Aiguille', [(FX-1.6, FY-4.3, FZ), (FX+1.6, FY-4.3, FZ), (FX, FY-4.3, FZ+31)], [(0, 1, 2)], 'encre')
    rond('Contre', (FX, FY-4.8, FZ-6), (FX, FY-3.6, FZ-6), 2, 'laiton_mat', 8)
    fer('Queue_aig', (FX, FY-4.2, FZ-6), (FX, FY-4.2, FZ+1), 1.2, 'encre')
    rond('Axe_aig', (FX, FY-4.9, FZ), (FX, FY-1.6, FZ), 1.4, 'laiton', 8)
# plomb de la Fonderie sur le couteau central
tuyau('Fil_plomb', [(FX-1, FY-3.4, FZ), (FX-6, FY-5, FZ-8), (FX-5.5, FY-5, FZ-13)], .3, 'acier', lisse=False, n=3)
tour('Plomb', [(0, -.8), (2.1, -.8), (2.1, .8), (0, .8)], repere((FX-5.5, FY-5, FZ-14.6), -UY), 'zinc', 8)

def anneau(p, r, e, mat, axe=UY, n=8):
    tour('Anneau', [(r-e, 0), (r+e*.6, e), (r+e*.6, -e), (r-e, 0)], repere(p, axe), mat, 6)
pg = pivot('plateau_g', (FX-L, FY, FZ-.5), fleau); pd = pivot('plateau_d', (FX+L, FY, FZ-.5), fleau)
with pris(pg):
    x = FX-L; zp = 134.
    anneau((x, FY, FZ-3), 2.2, .6, 'fer_noir')
    for a in (90, 210, 330):
        c, sn = math.cos(math.radians(a)), math.sin(math.radians(a))
        fer('Chaine', (x, FY, FZ-4), (x+10*c, FY+10*sn, zp+1.5), .8)
    tour('Plateau_poids', [(0, -.6), (10.4, .4), (11.6, 2.4), (10.6, 2.4), (9.8, 1), (0, .2)], repere((x, FY, zp), UZ), 'tole', 12)
    _tour('Poids', [(0, 0), (5.7, 0), (6.5, 1.2), (6.25, 7.5), (2.5, 9.2), (1.7, 11.2), (3, 13), (0, 14.2)], repere((x-1, FY, zp), UZ, math.radians(22.5)), 'fonte', 8)
    texte('5', base3((x-1, FY-5.93, zp+4), UX, -UY), 4.2, 'email_blanc')
with pris(pd):
    x = FX+L
    anneau((x, FY, FZ-3), 2.2, .6, 'fer_noir')
    for k in range(2): anneau((x, FY, FZ-7.5-k*5), 3.0, .7, 'acier', UY if k % 2 else UX)
    rond('Tige_croc', (x, FY, FZ-14), (x, FY, FZ-25), .9, 'acier')
    tuyau('Croc', [(x, FY, FZ-24), (x+2.6, FY, FZ-27), (x+1.4, FY, FZ-31), (x-1.6, FY, FZ-30), (x-2.2, FY, FZ-27)], .9, 'acier', lisse=False, n=5)
    zs = 108.; F = repere((x, FY, zs), UZ)
    tour('Seau', [(0, 0), (9, 0), (9.6, 1.2), (11.4, 22), (12.2, 23), (11.2, 23.6), (10.6, 22), (9, 3), (0, 3)], F, 'tole', 14)
    for z, r in ((17, 11.2),): tour('Cercle_s', [(r-.5, z-1), (r+.5, z), (r-.3, z+1)], F, 'fer_noir', 14)
    tuyau('Anse', [(x-11.4, FY, zs+20), (x-9, FY, zs+27), (x, FY, zs+30.4), (x+9, FY, zs+27), (x+11.4, FY, zs+20)], .8, 'fer_noir', lisse=False, n=5)
    for s in (1,): rond('Oreille_s', (x+s*10, FY, zs+20), (x+s*12.6, FY, zs+20), 1.5, 'laiton_mat', 7)
    for i in range(8):
        a = i*.8; houille((x+7*math.cos(a), FY+7*math.sin(a), zs+21.5), 3.6)
    for p in ((0, 0, 25.5), (3, -2, 26.5)): houille((x+p[0], FY+p[1], zs+p[2]), 4)
    pave('Plaque_s', (x, FY-11.1, zs+11), (8, 1.2, 6), 'laiton_mat')
    clous([(x+sx*2.6, FY-11.7, zs+11) for sx in (-1, 1)], -UY, .8, 'acier')

def bal(t, a):
    q = a*onde(t); tourner(fleau, y=q); tourner(pg, y=-q); tourner(pd, y=-q)
cycle('repos', 5, lambda t: (bal(t, .8), tourner(tambour), tourner(manivelle)))
cycle('travail', 6, lambda t: (bal(3*t % 1, 3.), tourner(tambour, z=360*t), tourner(manivelle, z=-1080*t)))

# ================================================================ comptoir de tôle usé en creux
X0, X1, Y0, Y1, ZC = 40., 129., -68., -40., 88.
nx, ny = 11, 5; V = []; F = []
for j in range(ny):
    for i in range(nx):
        x = X0+(X1-X0)*i/(nx-1); y = Y0+(Y1-Y0)*j/(ny-1)
        creux = 3.4*math.exp(-((x-78)/15)**2)*max(0, 1-((y-Y0-9)/18)**2)+.8*math.exp(-((x-112)/9)**2)*(1 if 0 < j < ny-1 else 0)
        V.append((x, y, ZC-creux))
for j in range(ny-1):
    for i in range(nx-1): a = j*nx+i; F.append((a, a+1, a+nx+1, a+nx))
maillage('Dessus_comptoir', V, F, 'tole', lisse=60.)
bord = [V3(V[i]) for i in range(nx)]
for i in range(0, nx-1, 2): fer('Nez', bord[i]+V3((0, 0, -1)), bord[min(i+2, nx-1)]+V3((0, 0, -1)), 2.2, 'acier_poli' if i in (2, 4) else 'fer_noir')
fer('Rive_ar', (X0, Y1, ZC-1), (X1, Y1, ZC-1), 2.2)
for x in (X0, X1): fer('Rive_c', (x, Y0, ZC-1), (x, Y1, ZC-1), 2.4)
for x in (X0+1.5, X1-1.5):
    for y in (Y0+2, Y1-2): fer('Pied_c', (x, y, 0), (x, y, ZC-1), 3.6)
    fer('Echarpe_c', (x, Y0+2, 14), (x, Y1-2, 70), 2)
    fer('Trav_c', (x, Y0+2, 14), (x, Y1-2, 14), 2.6)
pave('Tablier', ((X0+X1)/2, Y0+2.2, 62), (X1-X0-2, 1, 48), 'peinture_verte')
for x in (X0+30,): pave('Couvre_joint', (x, Y0+1.5, 62), (3.6, .8, 48), 'fer_noir')
for z in (39, 85): fer('Corniere', (X0, Y0+1.6, z), (X1, Y0+1.6, z), 2.4)
clous([(x, Y0+.5, z) for z in (39, 85) for x in np.linspace(X0+5, X1-5, 5)], -UY, 1.0)
pave('Rapiece_c', (X1-15, Y0+1.5, 52), (17, .8, 15), 'tole_rouillee')
clous([(X1-15+sx*6.6, Y0+1.15, 52+sz*5.6) for sx in (-1, 1) for sz in (-1, 1)], -UY, .9, 'acier')
pave('Fond_email', (84, Y0+1.0, 66), (36, 1.2, 22), 'email_blanc')
panneau('cons_braise_seuil', (84, Y0+.3, 66), -UY, 34)
for i in range(8): houille((float(rg.uniform(94, 104)), float(rg.uniform(-58, -48)), ZC-.5), float(rg.uniform(.9, 1.5)))
tas(112, -52, ZC-1.2, 30, 20, 1.8, 5, 4, .2)
# poids plombés enfilés sur la tringle, devant
ty, tz = Y0-3.6, 27.
rond('Tringle_poids', (X0+1, ty, tz), (X1-1, ty, tz), 1.0, 'acier', 7)
for x in (X0+1.5, X1-1.5): fer('Patte_tr', (x, ty-.5, tz), (x, Y0+2, tz), 2.2)
for x, k in ((52, 1.45), (69, 1.2), (83, 1.0), (95, .8)):
    r = 6.*k
    pave('Bride_m', (x, ty, tz-1.6), (1.6, 3.2, 6.4), 'fonte')
    tour('Masse', [(0, -1.7*k), (r*.86, -1.7*k), (r, -.8*k), (r, .8*k), (r*.86, 1.7*k), (0, 1.7*k)], repere((x, ty, tz-1.8-r), UY), 'fonte', 11)
    tour('Plomb_p', [(0, -.5), (1.6, -.5), (1.6, .5), (0, .5)], repere((x, ty-1.7*k-.3, tz-1.8-r), -UY), 'zinc', 5)
fer('Etrier', (X0+1, Y0+2, tz), (X1-1, Y0+2, tz), 1.8)

# ================================================================ potence haute : porte-prix et lanterne
fer('Mat_g', (-126, 30, 0), (-126, 30, 214), 5)
pave('Pied_mat', (-126, 30, 1.6), (13, 13, 3.2), 'fonte')
fer('Mat_tremie', (-126, 30, 182), (-124, 14, 182), 2.8); fer('Mat_tremie2', (-126, 30, 160), (-122, 12, 178), 2.4)
fer('Traverse_h', (-129, 30, 213), (FX, 30, 213), 4)
fer('Jambe_h', (-126, 30, 188), (-102, 30, 212), 2.6)
# porte-prix à deux tambours : le jeu écrit dessus
for x in (-58, -4):
    fer('Flasque', (x, 27.5, 213), (x, 27.5, 176), 3)
for z, nom in ((202, 'Prix_haut'), (186, 'Prix_bas')):
    p = pivot(nom.lower(), (-31, 27.5, z), None, UX)
    with pris(p):
        tour(nom, [(0, -25), (6.6, -25), (6.6, 25), (0, 25)], repere((-31, 27.5, z), UX), 'email_blanc', 12)
    rond('Axe_prix', (-59, 27.5, z), (-3, 27.5, z), .9, 'acier')
    rond('Molette', (-2.6, 27.5, z), (.6, 27.5, z), 3.2, 'laiton_mat', 10)
    panneau('tarif_seau', (-31, 20.3, z), -UY, 22)
# lanterne à pétrole pendue à un crochet de la traverse
lx, ly, lz = 26., 14., 178.
fer('Croc_lan', (lx, 30, 212), (lx, ly, 212), 2)
anneau((lx, ly, 209), 2.6, .6, 'acier'); fer('Maillon', (lx, ly, 204.5), (lx, ly, 207), 1.4)
F = repere((lx, ly, lz), UZ)
tour('Reservoir_l', [(0, 0), (6, 0), (8.4, 2), (8.4, 6), (5, 7.5), (0, 7.5)], F, 'laiton', 10)
tour('Verre_l', [(4.4, 7), (6.4, 11), (5.6, 16), (3.8, 19)], F, 'verre_ambre', 10)
tour('Flamme', [(.2, 9), (1.4, 11), (.9, 13), (0, 15)], F, 'lampe', 6)
tour('Meche', [(0, 7), (1, 7), (.8, 9.4), (0, 9.4)], F, 'laiton_mat', 6)
tour('Chapeau', [(3.6, 19), (8.6, 20), (6, 21.6), (2.6, 22.6), (2.6, 26), (3.4, 26.5), (0, 28)], F, 'fer_noir', 10)
for a in np.arange(4)*math.pi/2+.4:
    tuyau('Cage_l', [(lx+r*math.cos(a), ly+r*math.sin(a), lz+z) for r, z in ((7.6, 5.5), (8.2, 13), (6.4, 21))], .4, 'fer_noir', lisse=False, n=3)
rond('Molette_l', (lx-6, ly, lz+4), (lx-11, ly, lz+4), 1.3, 'laiton_mat', 7)
lampe((lx, ly, lz+12), 90., (1.0, 0.6, 0.24), 8.0)
vapeur((lx, ly, lz+29), UZ, debit=.12, taille=.04, vitesse=.4, genre='chaleur')

# ================================================================ départ de tube pneumatique Ø 6
tx, ty_ = 114., 44.
tuyau('Tube_pneu', coudes([(tx, ty_, 0), (tx, ty_, 238), (tx, ty_+18, 238)], 9), 3.0, 'laiton', lisse=False, n=8)
tour('Sol_tube', [(3, 0), (6.5, 0), (6.5, 1.8), (3, 3)], repere((tx, ty_, 0), UZ), 'fonte', 10)
for z in (68, 172): fer('Collier_tube', (tx, ty_, z), (PX, PY, z), 2.2)
# boîte d'envoi : clapet à verrou, une cartouche attend
pave('Boite_envoi', (tx, ty_-2.5, 126), (11, 11, 26), 'fonte')
pave('Clapet', (tx, ty_-8.4, 126), (8, 1.4, 19), 'laiton_mat')
rond('Charniere_cl', (tx-4.6, ty_-9, 117), (tx-4.6, ty_-9, 135), .8, 'acier')
rond('Verrou', (tx+1, ty_-9, 126), (tx+1, ty_-11.4, 126), 1.3, 'acier_poli', 7)
clous([(tx+sx*4.2, ty_-8, z) for sx in (-1, 1) for z in (115, 137)], -UY, .8)
pave('Godet', (tx-8, ty_-4, 114.5), (8, 8, 1), 'tole'); fer('Bras_godet', (tx-3, ty_-3, 114.5), (tx-9, ty_-4, 114.5), 1.6)
tour('Cartouche', [(0, 0), (2.7, 0), (2.7, 2), (2.3, 2.4), (2.3, 11), (2.7, 11.4), (2.7, 13), (0, 14)], repere((tx-8, ty_-4, 114.9), UZ), 'cuivre', 9)

# ================================================================ siège de fonte, tourné vers l'allée
sx_, sy_ = 58., 40.
tour('Embase_s', [(0, 0), (17, 0), (17, 2.4), (8, 5), (4.6, 12), (3.8, 40), (6, 45), (0, 46)], repere((sx_, sy_, 0), UZ), 'fonte', 12)
tour('Assise_s', [(0, 45), (17, 45), (19, 47), (19, 50), (16.5, 50.5), (12, 49), (0, 48.4)], repere((sx_, sy_, 0), UZ), 'fonte', 16)
for i in (-1, 1): pave('Jour_s', (sx_+i*4, sy_, 48.9), (3, 10, .5), 'trou')
for s in (-1, 1):
    tuyau('Montant_s', [(sx_+s*10, sy_+14, 46), (sx_+s*12, sy_+21, 66), (sx_+s*12, sy_+23, 92)], 1.8, 'fonte', lisse=False, n=6)
fer('Dossier_h', (sx_-14, sy_+23, 90), (sx_+14, sy_+23, 90), 5, 'fonte')
fer('Dossier_m', (sx_-13, sy_+22, 74), (sx_+13, sy_+22, 74), 3, 'fonte')
fer('Croix_s', (sx_-11, sy_+22, 74), (sx_+11, sy_+23, 90), 1.6, 'fonte'); fer('Croix_s2', (sx_+11, sy_+22, 74), (sx_-11, sy_+23, 90), 1.6, 'fonte')

fer('Sole_c', (127.5, -42, 1.6), (127.5, 30, 1.6), 3.2)
fer('Sole_s', (sx_, sy_, 1.6), (127.5, 30, 1.6), 3.2)

# ================================================================ jeu
ancre('poste', (52, 6, 0), (0, -1, 0), metier='charbonnier')
ancre('assise', (sx_, sy_, 50), (0, -1, 0))
ancre('interaction', (86, Y0-6, ZC), (0, -1, 0), action='acheter')
for i in range(3): ancre('file', (84-i*5, -125-i*70, 0), (0, 1, 0), rang=i)
vapeur((-54, -20, 70), -UZ, debit=.5, taille=.25, vitesse=.5, genre='suie', rythme=0.)
boite_col((-52, -12, 82), (168, 96, 164)); boite_col(((X0+X1)/2, -56, 44), (X1-X0, 34, 88)); boite_col((PX, PY, 107), (10, 10, 214))
boite_col((sx_, sy_+4, 25), (38, 44, 50)); boite_col((tx, ty_, 119), (12, 14, 238))
exporter(dict(titre="Étal au seau", resume="Étal de charbon de la Halle : tambour à calibres à la manivelle, trois bacs et fléau qui pèse le seau sous les yeux de l'acheteur.",
              fiche='docs/ville/vie-de-rue/marches-huile-et-charbon.md', metier='charbonnier'), taille=(260, 140, 240), tolerer=('Eclat',))
