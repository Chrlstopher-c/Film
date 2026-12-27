"""Scolopendre de conduite, « la bandeuse » (BES-RAMP-SCOL). Ouvrée qui rhabille l'Artère.
Origine sur l'axe du tube (non modélisé, Ø 82 cm) ; corps le long de Y, tête en -Y. Cinq tronçons à cardans, dix paires de pattes-pinces
(ressort qui serre, huile qui ouvre) menées par un arbre à cames, couronne ouverte module 4, 250 dents, deux pignons de 25 liés par chaîne,
deux bobines, quatre caisses nickel-fer à l'échine, deux tâteurs et un marteau à parler. Individu : onze ans de service, une patte ligotée."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('scolopendre_de_conduite', 'creature')
rad = math.radians

# ================= petites formes (triangles comptés : budget de créature)
def revolution(nom, profil, Mx, mat, n):
    """solide de révolution dont les fonds sont des faces pleines, sans triangles perdus au centre"""
    p = [(r, z) for r, z in profil]; c0 = p[0][0] <= 1e-6 and abs(p[0][1]-p[1][1]) < 1e-6; c1 = p[-1][0] <= 1e-6 and abs(p[-1][1]-p[-2][1]) < 1e-6; t0 = p[0][0] <= 1e-6 and not c0; t1 = p[-1][0] <= 1e-6 and not c1
    z0_, z1_ = p[0][1], p[-1][1]; p = p[1:] if c0 or t0 else p; p = p[:-1] if c1 or t1 else p
    a = np.arange(n)*2*math.pi/n; V = [(r*math.cos(t), r*math.sin(t), z) for r, z in p for t in a]; k = len(p)
    F = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(k-1) for j in range(n)]
    if c0: F.append(list(range(n-1, -1, -1)))
    if c1: F.append([(k-1)*n+j for j in range(n)])
    if t0: V.append((0, 0, z0_)); F += [[len(V)-1, (j+1) % n, j] for j in range(n)]
    if t1: V.append((0, 0, z1_)); F += [[len(V)-1, (k-1)*n+j, (k-1)*n+(j+1) % n] for j in range(n)]
    if sum((r0+r1)*(z1-z0) for (r0, z0), (r1, z1) in zip(profil, profil[1:])) < 0: F = [f[::-1] for f in F]
    o = maillage(nom, V, F, mat, lisse=40.); o.matrix_world = Mx; return o
def tour(nom, profil, Mx, mat, n=None, plein=False):
    r = max(p[0] for p in profil); n = n or (6 if r < 1.6 else 8 if r < 4 else 10)
    return revolution(nom, profil, Mx, mat, n if plein else n if n <= 6 else max(6, int(n*.6)))
def barre(nom, a, b, r, mat, n=6):
    a, b = V3(a), V3(b); L = (b-a).length; return revolution(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, 4 if r < 1.6 else 5 if r < 2.6 else 6)
def disque(nom, p, d, r, ep, mat, n=12, b=0): return revolution(nom, [(0,0), (r,0), (r,ep), (0,ep)], repere(p, d), mat, max(6, int(n*.7)))
def rivets(P, N, r, mat='bronze'):
    """rivets à tête en pointe de diamant, une seule pièce"""
    V = []; G = []
    for p, n in zip(P, N):
        M_ = repere(p, n); c = len(V); V += [tuple(M_@V3((r*1.15*math.cos(a), r*1.15*math.sin(a), -.2*r))) for a in np.arange(4)*1.5708]+[tuple(M_@V3((0, 0, r*.75)))]
        for i in range(4): G.append((c+i, c+(i+1) % 4, c+4))
    return maillage('Rivets', V, G, mat, lisse=30.)
def graisse(p, n, r=.55): revolution('Graisseur', [(r*.55,-.3), (r*1.0,r*1.6), (0,r*2.6)], repere(p, n), 'laiton', 4)
def fil(pts, r, mat='acier', n=3, lisse=False, nom='Fil'): return tuyau(nom, pts, r, mat, lisse, None, 3, False)
def helice(a, b, ra, r, tours, mat='acier'):
    a, b = V3(a), V3(b); F = repere(a, b-a); L = (b-a).length
    return tuyau('Ressort', [F@V3((ra*math.cos(t), ra*math.sin(t), L*t/(2*math.pi*tours))) for t in np.linspace(0, 2*math.pi*tours, int(tours*2.8)+1)], r*1.15, mat, False, None, 3, False)
def hexa(p, d, r, mat='acier', h=None): h = h or r*1.1; revolution('Ecrou', [(r,-.2), (r*.85,h), (0,h)], repere(p, d), mat, 3 if r < 1.25 else 4)
def vis(p, n, r=.3, mat='acier', **k): hexa(p, n, r*1.25, mat)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', a0=0.):
    n = max(3, int(n*.6+.5))
    for i in range(n): a = a0+i*2*np.pi/n; hexa(Mx@V3((R0*math.cos(a), R0*math.sin(a), z)), Mx.to_3x3()@UZ, r*1.2, mat)
def souple(pts, r, mat, k=9): return tuyau('Flexible', lissage(pts, k), r, mat, False, None, 4, False)
def tube(pts, r, mat, n=5): return tuyau('Conduite', [V3(p) for p in pts], r, mat, False, None, n, False)
def plq(nom, pts, ep, Mx, mat, trous=(), b=0): return plaque(nom, [pts]+list(trous), ep, Mx, mat, 0)
def XZ(y): return base3((0, y, 0), UX, -UY)      # plan de face : (x, z) locaux, épaisseur vers -Y
def YZ(x): return base3((x, 0, 0), UY, UX)       # plan de profil : (y, z) locaux, épaisseur vers +X
def bande(pts, w):
    """contour d'une tôle cintrée : ligne médiane pts et demi-largeurs w"""
    A, B = [], []
    for i, p in enumerate(pts):
        d = np.subtract(pts[min(i+1, len(pts)-1)], pts[max(i-1, 0)]); d = d/np.linalg.norm(d); n = np.array((-d[1], d[0])); A.append(tuple(np.add(p, n*w[i]))); B.append(tuple(np.subtract(p, n*w[i])))
    return A+B[::-1]
def roue_chaine(p, z, pas, ep, mat):
    r = pas/2/math.sin(math.pi/z); L = [((r+q*pas)*math.cos(2*math.pi*(i+d)/z), (r+q*pas)*math.sin(2*math.pi*(i+d)/z)) for i in range(z) for d, q in ((-.4,-.22), (0,.3), (.4,-.22))]
    return plaque('Pignon_chaine', [L, [(r*.3*math.cos(a), r*.3*math.sin(a)) for a in np.arange(6)*1.0472]], ep, base3(p, UX, -UY), mat, 0)
_boite = boite
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    if min(dims) > 8: return _boite(nom, centre, dims, mat, biseau, Mx, sans)
    c = V3(centre); h = [d/2 for d in dims]; X = Mx or Matrix.Identity(4)
    V = [tuple(X@(c+V3((sx*h[0], sy*h[1], sz*h[2])))) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    return maillage(nom, V, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat, lisse=30.)
_texte = texte
def texte(t, Mx, h, mat='encre'):
    o = _texte(t, Mx, h, mat); o.data.resolution_u = 1; o.data.extrude = 0; o.data.fill_mode = 'FRONT'; o.location += o.matrix_world.to_3x3()@V3((0, 0, .03)); return o
def cyl(r, a, y): return V3((r*math.cos(rad(a)), y, r*math.sin(rad(a))))      # autour de l'axe du tube ; 90 = dessus
def secteur(nom, r0, r1, a0, a1, y0, y1, mat, n=5):
    A = np.linspace(a0, a1, n); V = [tuple(cyl(r, a, y)) for a in A for r, y in ((r1,y0), (r1,y1), (r0,y1), (r0,y0))]
    F = [[i*4+j, i*4+(j+1) % 4, (i+1)*4+(j+1) % 4, (i+1)*4+j] for i in range(n-1) for j in range(4)]+[[3,2,1,0], [4*n-4, 4*n-3, 4*n-2, 4*n-1]]
    return maillage(nom, V, [f[::-1] for f in F], mat, lisse=30.)

def denture(nom, m, z, ri, ep, Mx, mat, phase, tours, garde=None):
    """roue à quatre points par dent, inscrite au registre du contrôle ; garde(angle) retire un secteur"""
    rp = m*z/2; p = 2*math.pi/z; rr = rp-1.16*m; ra = rp+m; V = []; F = []
    idx = [i for i in range(z) if garde is None or garde(phase+i*p)]
    if garde:                                                   # l'ouverture : dents rangées depuis un bord du vide
        cut = next((j for j in range(1, len(idx)) if idx[j] != idx[j-1]+1), 0); idx = idx[cut:]+idx[:cut]
    h = ep/2
    def v(r, a, s): V.append((r*math.cos(a), r*math.sin(a), s)); return len(V)-1
    T = []
    for i in idx:
        c = phase+i*p; T.append([(v(r, c+q*p, h), v(r, c+q*p, -h)) for r, q in ((rr,-.34), (ra,-.1), (ra,.14))]+[(v(ri, c-.34*p, h), v(ri, c-.34*p, -h))])
    for k, t in enumerate(T):
        suiv = T[(k+1) % len(T)] if (garde is None or k < len(T)-1) else None
        o = t[:3]
        for a, b in zip(o, o[1:]): F.append((a[1], b[1], b[0], a[0]))
        if suiv:
            F.append((o[2][1], suiv[0][1], suiv[0][0], o[2][0]))
            F.append((o[0][0], o[1][0], o[2][0], suiv[0][0], suiv[3][0], t[3][0])); F.append((t[3][1], suiv[3][1], suiv[0][1], o[2][1], o[1][1], o[0][1]))
            F.append((t[3][0], suiv[3][0], suiv[3][1], t[3][1]))
        else:
            e = (v(ri, phase+idx[k]*p+.34*p, h), v(ri, phase+idx[k]*p+.34*p, -h))
            F.append((o[0][0], o[1][0], o[2][0], e[0], t[3][0])); F.append((t[3][1], e[1], o[2][1], o[1][1], o[0][1])); F.append((t[3][0], e[0], e[1], t[3][1])); F.append((o[2][0], o[2][1], e[1], e[0]))
            f0 = T[0]; F.append((f0[3][0], f0[3][1], f0[0][1], f0[0][0]))
    o = maillage(nom, V, F, mat, lisse=35.); o.matrix_world = Mx; ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy())); return o

# ================= ossature : cinq tronçons, cardans
CY = [-240., -120., 0., 120., 240.]; ZP = 62.
T = [None]*5
T[2] = pivot('troncon_3', (0, 0, ZP))
T[1] = pivot('troncon_2', (0, -60, ZP), T[2]); T[0] = pivot('troncon_1', (0, -180, ZP), T[1])
T[3] = pivot('troncon_4', (0, 60, ZP), T[2]); T[4] = pivot('troncon_5', (0, 180, ZP), T[3])
def arche(k, u):
    """surélévation du deuxième tronçon : le pont sous lequel passent les bobines"""
    if k != 1: return 0.
    v = (u-.12)/.76; return 19.*math.sin(math.pi*v)**.5 if 0 < v < 1 else 0.
def Hc(k, u): return 7.0+[18., 6., 20., 17., 14.][k]*math.sin(math.pi*min(max(u, 0), 1))**1.3
def dessus(k, y):
    u = (y-CY[k]+53)/106; return 62+Hc(k, u)+arche(k, u)
def larg(u): return 13.6+5.8*math.sin(math.pi*min(max(u, 0), 1))**.7      # pincé aux cardans, gonflé au milieu
def peau(k, y, th, plus=0.):
    u = (y-CY[k]+53)/106; t = rad(th); return V3(((larg(u)+plus)*math.sin(t), y, 62+arche(k, u)+(Hc(k, u)+plus)*math.cos(t)))
def norm_peau(k, y, th):
    u = (y-CY[k]+53)/106; t = rad(th); return V3((math.sin(t)/larg(u), 0, math.cos(t)/Hc(k, u))).normalized()

def capot(k, y0, y1, a0, a1, mat, ny=8, na=5, ep=.45, plus=0.):
    ny = max(3, int(ny*.7)) if ny < 6 else 7; na = max(2, int(na*.85+.5))
    Y = np.linspace(y0, y1, ny); A = np.linspace(a0, a1, na)
    V = [tuple(peau(k, y, a, plus+d)) for d in (ep, 0) for y in Y for a in A]; n = ny*na; F = []
    for i in range(ny-1):
        for j in range(na-1):
            q = (i*na+j, i*na+j+1, (i+1)*na+j+1, (i+1)*na+j); F.append(q); F.append(tuple(n+x for x in q[::-1]))
    bord = [j for j in range(na)]+[i*na+na-1 for i in range(1, ny)]+[(ny-1)*na+j for j in range(na-2, -1, -1)]+[i*na for i in range(ny-2, 0, -1)]
    for a, b in zip(bord, bord[1:]+bord[:1]): F.append((a, n+a, n+b, b))
    return maillage('Capot', V, F, mat, lisse=45.)
def riv_capot(k, ys, angles, t=.42, mat='bronze', plus=.45):
    rivets([peau(k, y, a, plus) for y in ys for a in angles], [norm_peau(k, y, a) for y in ys for a in angles], t, mat)

TEINTE = ['laiton', 'laiton', 'laiton', 'laiton_mat', 'laiton']
for k in range(5):
    cy = CY[k]
    with pris(T[k]):
        # longerons d'acier ajourés, entretoises rivetées
        for s in (1, -1):
            us = np.linspace(0, 1, 15); haut = [(cy-57+114*u, 65.5+arche(k, u)+[13, 4, 14, 12, 10][k]*math.sin(math.pi*u)**1.3) for u in us]; bas = [(cy-57+114*u, 54+arche(k, u)) for u in us]
            trous = []
            for c in (.3, .7):
                y = cy-55+110*c; z = 60+arche(k, c)+1.3*math.sin(math.pi*c); trous.append([(y+3.6*math.cos(t), z+2.7*math.sin(t)) for t in np.arange(6)*1.0472])
            plq('Longeron', bas+haut[::-1], 1.2, YZ(s*12.), 'fer_noir', trous)
        for c in (.04, .27, .73, .96):
            y = cy-55+110*c; z = 63+arche(k, c)
            barre('Entretoise', (-12, y, z), (12, y, z), 1.3, 'acier', 6)
            for s in (1, -1): hexa((s*12.5, y, z), V3((s,0,0)), 1.5, 'fonte')
        # capots de laiton cintrés, brunis en bas par la chaleur du tube
        y0, y1 = cy-50, cy+50
        trous_av = (k == 2)                                   # tôle déposée : le réducteur à nu
        ya = -1. if trous_av else y0
        capot(k, ya, y1, -44, 44, TEINTE[k] if k != 3 else 'tole', 9 if k == 1 else 7, 7)
        for s in (1, -1):
            capot(k, y0, y1, s*44 if s > 0 else -74, 74 if s > 0 else -44, TEINTE[k] if (k, s) != (0, -1) else 'tole_rouillee', 9 if k == 1 else 6, 3, plus=.12)
            # bas brûlé : festonné, ouvert entre les pieds droits
            for a, b in ((y0, y0+22), (cy-9, cy+9), (y1-22, y1)): capot(k, a, b, s*74 if s > 0 else -101, 101 if s > 0 else -74, 'cuivre', 4, 3, .35, .2)
            capot(k, y0, y1, s*97 if s > 0 else -106, 106 if s > 0 else -97, 'bronze', 9 if k == 1 else 5, 2, .7, .4)
            riv_capot(k, np.linspace(y0+3, y1-3, 6), (s*70,), .42, 'bronze', .6)
        # cerclages
        for y in ((y0+1.4, cy-17, cy+17, y1-1.4) if k in (1, 3) else (y0+1.4, cy-17 if k else cy+17, y1-1.4)):
            if trous_av and y < ya: angles = [np.linspace(-106, -53, 3), np.linspace(53, 106, 3)]
            else: angles = [np.linspace(-106, 106, 9)]
            for A in angles: tuyau('Cerclage', [peau(k, y, a, .8) for a in A], .9, 'fer_noir' if k % 2 else 'bronze', False, None, 4, True)
            riv_capot(k, (y,), [a for a in (-79.5, -53, -26.5, 0, 26.5, 53, 79.5) if not (trous_av and y < ya and abs(a) < 45)], .5, 'laiton', 1.3)
        riv_capot(k, np.linspace(max(ya, y0)+4, y1-4, 5), (-40, 40), .45)
        # matricule émaillé
        s = 1 if k % 2 else -1
        for sg in (s, -s):
            p = peau(k, cy+(0 if sg == s else 1), sg*57, .45 if k != 1 else -.35); n = norm_peau(k, cy, sg*57)
            F = base3(p, V3((0, sg, 0)), n)
            if sg == s:
                plq('Email_matricule', rectangle(24, 7.4), .9, F, 'email_blanc')
                for x in (-10.8, 10.8): boite('Cale_email', (x, 0, -1.0), (1.8, 4.5, 2.4), 'fer_noir', .2, F)
                texte(f'388-{k+1}', F@Matrix.Translation((0, 1.3, .56)), 3.6)
                if k == 0: texte('FONDERIE', F@Matrix.Translation((0, -2.0, .56)), 1.9)
                else: boite('Filet', (0, -2.0, .5), (17, .35, .12), 'encre', .02, F)
                for x in (-10.8, 10.8): vis(F@V3((x, 0, .2)), n, .4, tete='fendue', rondelle=False)
            else:
                texte(['R14', '///', 'V3', '212', 'R9'][k], F@Matrix.Translation((2, 0, .05)), 4.2, 'email_blanc')
# pièce rapportée et greffes
with pris(T[3]):
    capot(3, 128, 152, -36, 18, 'tole_rouillee', 4, 5, .5, .55); riv_capot(3, (130, 150), (-32, -10, 13), .55, 'acier', .85)
with pris(T[0]):
    capot(0, -258, -232, 8, 40, 'laiton_mat', 4, 4, .5, .55); riv_capot(0, (-256, -234), (11, 24, 37), .5, 'cuivre', .85)

# cardans entre tronçons
for i, yb in enumerate((-180, -60, 60, 180)):
    a, b = i, i+1
    for k, sg in ((a, -1), (b, 1)):
        with pris(T[k]):
            for s in (1, -1):
                if (k == a): 
                    plq('Fourche', [(yb-8, 55), (yb, 56.5), (yb+2.6, 59.5), (yb+2.6, 63), (yb, 66), (yb-8, 66)], 1.6, YZ(s*8.), 'acier')
                else:
                    plq('Fourche', [(yb+8, 64), (yb+2, 66), (yb-.5, 68), (yb-3, 66), (yb-3, 64), (yb, 62), (yb+8, 56)], 1.6, YZ(s*5.), 'acier')
            x = 8. if k == a else 5.
            barre('Traverse_cardan', (-12.4, yb+(-7 if k == a else 7), 61), (12.4, yb+(-7 if k == a else 7), 61), 1.6, 'fonte', 6)
    with pris(T[a if a >= 2 else b]):
        pass
    with pris(T[b] if b <= 2 else T[a]):
        barre('Croisillon_x', (-10, yb, 61.5), (10, yb, 61.5), 1.5, 'acier_poli', 8)
        for s in (1, -1): hexa((s*9.6, yb, 61.5), V3((s,0,0)), 2.0, 'bronze'); graisse((s*7, yb, 63), UZ)
        barre('Croisillon_z', (0, yb, 57), (0, yb, 68), 1.2, 'acier', 6)
        disque('Noix_cardan', (0, yb, 59.5), UZ, 2.8, 4, 'fonte', 8)
        # soufflet de toile autour du joint du haut
        for j, dy in enumerate((-3.0, 0, 3.0)):
            r = 1. if j % 2 else .93
            tuyau('Soufflet', [V3((12.2*math.sin(t), yb+dy*1.0, 62+9.5*r*math.cos(t))) for t in np.linspace(rad(-92), rad(92), 6)], 2.3, 'toile', False, None, 4, False)

# ================= arbre à cames de marche
ZA = 55.
ARBRES = []
for k in range(5):
    cy = CY[k]; a = pivot(f'arbre_{k+1}', (0, cy, ZA), T[k], (0, -1, 0), UX); ARBRES.append(a)
    with pris(a):
        barre('Arbre_cames', (0, cy-55, ZA), (0, cy+55, ZA), 1.75, 'acier_poli', 8)
        for e in (-1, 1): tour('Noix_arbre', [(1.75,-2), (2.7,-1.5), (2.7,1.5), (1.75,2)], repere((0, cy+e*55, ZA), UY), 'acier', 8)
    with pris(T[k]):
        for y in (cy-27, cy+27):
            plq('Palier_cames', [(-12, 56), (-4, 52.4), (4, 52.4), (12, 56), (12, 60), (3, 58), (-3, 58), (-12, 60)], 2.4, XZ(y), 'fonte', [cercle(0, ZA, 1.9, 8)])
            if k == 1:                                        # sous l'arche, les paliers pendent aux longerons
                for sg in (1, -1): barre('Suspente_palier', (sg*11.2, y, 58.5), (sg*12, y, 56+arche(k, (y-cy+55)/110)), 1.1, 'fonte')

# ================= pattes-pinces
def verin_leger(p, q, pa, pb, r=2.1):
    p, q = V3(p), V3(q); d = (q-p).normalized(); L = (q-p).length
    f = [barre('Fut', p+d*1.2, p+d*L*.66, r, 'fer_noir', 8), tour('Presse_etoupe', [(r*1.2,0), (r*1.2,1.6), (r*.7,2.4), (0,2.4)], repere(p+d*(L*.66-.6), d), 'laiton', 8),
         tour('Fond', [(r*1.22,0), (r*1.22,1.4), (0,1.4)], repere(p+d*1., d), 'acier', 8), barre('Chape', p-UY*2.4, p+UY*2.4, 1.25, 'acier', 6)]
    t = [barre('Tige', p+d*L*.45, q, r*.45, 'acier_poli', 6), barre('Chape', q-UY*2.4, q+UY*2.4, 1.15, 'acier', 6)]
    viser(f, pa, p, pb, q); viser(t, pb, q, pa, p)

PATTES = []
def patte_pince(n, k, j, s):
    """n : rang de la paire (0 à 9), k : tronçon, s : côté (+1 = X)"""
    cy = CY[k]; y = cy+(-46 if j == 0 else 46)
    H = V3((s*19, y, 58)); G = V3((s*53, y, 13))
    greffe = (n == 4 and s < 0); neuf = (n == 8 and s < 0); lig = (n == 7 and s > 0)
    bal = pivot(f'hanche_{n}_{s}', H, T[k]); lev = pivot(f'cuisse_{n}_{s}', H, bal); mors = pivot(f'mors_{n}_{s}', G, lev)
    PATTES.append(dict(n=n, k=k, s=s, y=y, bal=bal, lev=lev, mors=mors, lig=lig))
    mf = 'peinture_verte' if greffe else ('acier' if neuf else 'fer_noir')
    mc = 'tole_rouillee' if greffe else 'fer_noir'
    # hanche : axe Ø 30 dans le longeron, chape, graisseur, levier de came
    with pris(T[k]):
        tour('Palier_hanche', [(3.6,0), (3.6,1.6), (2.4,2.2), (2.4,3.2)], repere((s*11.6, y, 58), V3((s,0,0))), 'bronze', 10)
    with pris(bal):
        barre('Axe_hanche', (s*9.5, y, 58), (s*19, y, 58), 1.6, 'acier_poli', 8)
        for e in (-1, 1):
            plq('Chape_hanche', [(s*14.5, 54.5), (s*22.5, 54.5), (s*23.5, 58), (s*22.5, 61.5), (s*14.5, 61.5)][::s], 1.1, XZ(y+e*4.0), 'acier')
        plq('Levier', bande([(s*14, 58), (s*9.5, 53.5), (s*7, 49.2)], (2.2, 1.7, 1.3))[::1], 1.0, XZ(y+s*1.2), 'acier')
        barre('Teton', (s*7, y-2.6, 49.2), (s*7, y+2.6, 49.2), .7, 'bronze', 6)
    with pris(lev):
        barre('Axe_cuisse', (s*20.5, y-5, 58), (s*20.5, y+5, 58), 1.35, 'acier_poli', 8)
        for e in (-1, 1): hexa((s*20.5, y+e*4.55, 58), V3((0,e,0)), 1.9, 'bronze')
        # fémur : deux joues cintrées ajourées, 60 cm
        L = [(s*18, 58.5), (s*29, 59.5), (s*40, 52), (s*48, 38), (s*52, 24), (s*53, 13)]; W = (3.4, 5.6, 5.8, 4.8, 3.8, 3.9)
        for e in (-1, 1):
            plq('Femur', bande(L, W)[::s], 1.2, XZ(y+e*2.9), mf, (), .25)
            rivets([V3((s*x, y+e*3.6, z)) for x, z in ((24, 58.8), (44.5, 44.5), (50, 31))], [V3((0,e,0))]*3, .65, 'laiton' if not neuf else 'acier')
        barre('Entretoise_femur', (s*35, y-3, 55), (s*35, y+3, 55), 1.1, 'bronze') if n % 4 == 1 else None
        plq('Semelle_femur', bande([(s*29, 65), (s*42, 56.6), (s*51, 40.5)], (.7,.7,.7))[::s], 6.6, XZ(y), 'laiton_mat' if not greffe else 'cuivre')
        # oreilles du ressort et du vérin
        plq('Oreille_verin', [(s*40, 52), (s*48, 57), (s*52, 55), (s*47, 45)][::s], 1.1, XZ(y-4.0), 'acier')
        plq('Oreille_ressort', [(s*48, 44), (s*62, 43.5), (s*63.5, 40), (s*51, 34)][::s], 1.1, XZ(y+4.0), 'acier')
        barre('Pivot_genou', (s*53, y-4.6, 13), (s*53, y+4.6, 13), 1.7, 'acier_poli'); graisse((s*53, y-4.4, 13.6), -UY, .55)
    B = V3((s*61, y-4.2, 20.5)); A = V3((s*48.5, y-4.2, 53))
    verin_leger(A, B, lev, mors)
    ra = V3((s*61, y+4.2, 41)); rb = V3((s*62, y+4.2, 20.5))
    sp = [helice(ra, rb, 2.4, .6, 4, 'acier'), disque('Coupelle', ra, rb-ra, 2.9, .8, 'fonte', 8, .15)]
    viser(sp, lev, ra, mors, rb)
    with pris(mors):
        # mâchoire courbe, talon et mors de bronze garni d'amiante graphitée
        plq('Machoire', bande([(s*53, 13), (s*55.5, -1), (s*51, -15), (s*42, -27), (s*30.5, -35)], (4.6, 4.4, 3.7, 3.0, 2.7))[::s], 2.6, XZ(y), mc, (), .35)
        plq('Talon', [(s*50, 15), (s*59, 23.5), (s*65, 22), (s*64, 17), (s*55, 8)][::s], 3.4, XZ(y), mc if greffe else 'laiton_mat')
        barre('Axe_talon', (s*61.5, y-5.6, 20.5), (s*61.5, y+5.6, 20.5), 1.0, 'acier_poli')
        a0 = -90+s*38                                      # angle du mors sous le tube
        usure = .9 if n % 3 == 0 else 0.
        secteur('Mors', 42.1, 45.2-usure*.3, a0-10, a0+10, y-7.5, y+7.5, 'bronze', 3)
        secteur('Garniture', 41.0, 42.2, a0-9, a0+9, y-7, y+7-usure*2.2, 'toile', 3)
        secteur('Levre', 42.0, 46.2, a0-10*s-1.1, a0-10*s+1.1, y-7.5, y+7.5, 'bronze', 2)
        for e in (-1, 1):
            rivets([cyl(44.95-usure*.3, a0+da, y+e*5.2) for da in (-6, 6)], [cyl(1, a0+da, 0) for da in (-6, 6)], .7, 'cuivre')
        hexa((s*31, y-1.5, -35), V3((0,-1,0)), 1.6, 'laiton'); barre('Axe_mors', (s*31, y-2.6, -35), (s*31, y+2.6, -35), 1.0, 'acier_poli', 6)
        if n in (1, 5, 9) and s > 0 or n in (2, 6) and s < 0:         # bourrelets de bitume collés
            for i in range(3): p = cyl(44.6, a0+s*(8-5.5*i), y+5.5-4.5*i); disque('Bitume', p-cyl(1, a0, 0)*.8, cyl(1, a0+s*(8-5.5*i), 0), 1.9-.25*i, 1.7, 'bitume', 7, .7)
    # flexible d'huile : de la rampe de l'échine au vérin, le long du fémur
    d = (B-A).normalized(); p1 = A+(B-A)*.2+V3((0,-3.6,0)); p2 = A+(B-A)*.58+V3((0,-3.6,0))
    with pris(lev):
        souple([(s*19.6, y-10, 57), (s*24, y-9, 66.5), (s*37, y-7.5, 64), p1], .8, 'fer_noir', 5)
        souple([(s*19.6, y+9, 56), (s*27, y+2, 63), (s*44, y-6, 58), (s*57, y-8.5, 40), p2], .7, 'cuivre' if neuf else 'fer_noir', 5)
    with pris(T[k]):
        hexa((s*18.8, y-10, 56), V3((s,0,0)), 1.4, 'laiton')
    return bal

n = 0
for k in range(5):
    for j in range(2):
        for s in (1, -1): patte_pince(n, k, j, s)
        a = ARBRES[k]; y = CY[k]+(-46 if j == 0 else 46)
        # came plate et tringles : calage de 72° d'une paire à la suivante
        ph = rad(72*(n % 5)+90); e = V3((2.6*math.cos(ph), 0, 2.6*math.sin(ph)))
        with pris(a):
            for dy in (0,):
                disque('Came', V3((0, y+dy-1.3, ZA))+e*.55, UY, 3.9, 2.6, 'laiton' if n % 2 else 'bronze', 14)
            barre('Maneton', V3((0, y-3.4, ZA))+e, V3((0, y+3.4, ZA))+e, .75, 'acier_poli', 6)
        for p in [q for q in PATTES if q['n'] == n]:
            s = p['s']
            if p['lig']: continue
            P0 = V3((0, y+s*2.6, ZA))+e; P1 = V3((s*7, y+s*2.6, 49.2))
            tg = [barre('Tringle', P0, P1, .65, 'acier', 4), barre('Tete_tringle', P1-UY*.7, P1+UY*.7, 1.35, 'bronze')]
            viser(tg, a, P0, p['bal'], P1)
        n += 1

# patte ligotée : repliée, mâchoire rentrée, fil de fer
for p in PATTES:
    if not p['lig']: continue
    s = p['s']; bpy.context.view_layer.update()
    for piv, ang in ((p['lev'], -94*s), (p['mors'], 108*s)):
        piv['repos'] = [list(r) for r in Matrix([list(r) for r in piv['repos']])@Matrix.Rotation(rad(ang), 4, 'Y')]; tourner(piv)
    bpy.context.view_layer.update(); y = p['y']; k = p['k']
    W = p['lev'].matrix_world@Matrix.Translation(-V3((s*19, y, 58))); c = W@V3((s*46, y, 42))
    with pris(p['lev']):
        U = (W.to_3x3()@V3((s*.5, 0, -.87))).normalized(); Fh = repere(c, U)
        fil([Fh@V3((8.2*math.cos(t), 6.4*math.sin(t), t*.45-4)) for t in np.linspace(0, 6*math.pi, 40)], .95, 'cuivre', 3)
    with pris(T[k]):
        for dy in (-3, 3):
            fil([peau(k, y+dy, -8, .9), peau(k, y+dy, 25, 1.6), peau(k, y+dy, 58, 2.0), c+V3((0, dy, 7)), c+V3((s*5, dy, 1))], .75, 'acier_poli', 3)
        hexa(peau(k, y, -8, 1.0), norm_peau(k, y, -8), 1.6, 'laiton'); disque('Plomb', c+V3((s*6, -4, -5)), UY, 1.9, 1, 'zinc', 8)
        plq('Etiquette', rectangle(19, 11, 1.5), .6, base3(c+V3((s*7, -4.6, -13)), UX, -UY), 'email_blanc'); fil([c+V3((s*6, -4, -5)), c+V3((s*7, -4.6, -9))], .2)
        texte('HS', base3(c+V3((s*7, -5.4, -13)), UX, -UY), 7.6, 'encre_rouge')

# ================= couronne ouverte (module 4, 250 dents) sur le deuxième tronçon
YR = -122.
FC = base3((0, YR, 0), UX, -UY)
cour = pivot('couronne', (0, YR, 0), T[1], (0, -1, 0), UX)
vide = lambda a: abs((math.degrees(a)-90+180) % 360-180) > 5.9
pas_d = 2*math.pi/250
with pris(cour):
    denture('Couronne_250', .4, 250, 47.6, 4.4, FC, 'acier', rad(60), -.1, vide)
    # voile en C : jante, rail et nervures ; les deux becs de l'ouverture sont renforcés
    A = np.linspace(96.2, 443.8, 34)
    for r0, r1, y0, y1, m_ in ((45.4, 47.9, -3.3, 3.3, 'laiton_mat'), (44.0, 45.6, -1.2, 1.2, 'acier_poli')):
        V = [tuple(cyl(r, a, y+YR)) for a in A for r, y in ((r1,y0), (r1,y1), (r0,y1), (r0,y0))]
        F = [[i*4+j, i*4+(j+1) % 4, (i+1)*4+(j+1) % 4, (i+1)*4+j][::-1] for i in range(len(A)-1) for j in range(4)]+[[0,1,2,3], [len(V)-1, len(V)-2, len(V)-3, len(V)-4]]
        maillage('Jante', V, F, m_, lisse=30.)
    for a in (98, 442): secteur('Bec', 43.8, 49.2, a-2.2, a+2.2, YR-4, YR+4, 'bronze', 3)
    for i, a in enumerate(range(108, 440, 18)):
        for e in (-1, 1): hexa(cyl(46.6, a, YR+e*3.25), V3((0,e,0)), .85, 'laiton' if i % 3 else 'acier')
    # deux dents rapportées à la brasure
    for a in (251.5, 252.94):
        secteur('Dent_brasee', 48.6, 50.55, a-.3, a+.3, YR-2.5, YR+2.5, 'cuivre', 2)
    secteur('Brasure', 47.0, 49.2, 249.5, 255, YR-2.4, YR+2.4, 'cuivre', 4)

# pignons, arbres, paliers
FY = -108.6                                                 # plan de la chaîne
PIG = []
for s, ang, ph in ((1, 60, 240+7.2), (-1, 120, 295.2+7.2)):
    c = V3((55*math.cos(rad(ang)), YR, 55*math.sin(rad(ang))))
    piv = pivot(f'pignon_{s}', c, T[1], (0, -1, 0), UX); PIG.append(piv)
    with pris(piv):
        denture(f'Pignon_25_{s}', .4, 25, 2.6, 5.0, base3(c, UX, -UY), 'laiton', rad(ph), 1.)
        for i in range(5): barre('Bras_pignon', c+cyl(1.5, i*72+10, 0), c+cyl(3.2, i*72+10, 0), .65, 'laiton', 5)
        tour('Moyeu_pignon', [(.0,-3.6), (1.4,-3.6), (2.1,-2.8), (2.1,2.8), (1.4,3.6), (0,3.6)], base3(c, UX, -UY), 'bronze', 10)
        barre('Arbre_pignon', c+UY*-8, c+UY*16, 1.25, 'acier_poli', 8); hexa(c-UY*5, -UY, 1.9)
        roue_chaine(V3((c.x, FY, c.z)), 14, 2.54, .8, 'acier')
    with pris(T[1]):
        for yy in (YR+6.6,):
            tour('Palier_pignon', [(1.3,-2), (3.1,-2), (3.1,2), (1.3,2)], repere((c.x, yy, c.z), UY), 'fonte', 10)
            plq('Potence_pignon', bande([(c.x, c.z), (s*22, c.z+10), (s*13, 66+4)], (3.0, 2.4, 3.2))[::s], 2.0, XZ(yy), 'fonte', [cercle(c.x, c.z, 1.4, 8)], .3)
            for a in (30, 150, 270): hexa(V3((c.x+2.4*math.cos(rad(a)), yy-2, c.z+2.4*math.sin(rad(a)))), -UY, .55)
            graisse((c.x, yy, c.z+2.5), UZ, .6)
# chaîne et moteur de couronne pendu sous l'arche
SM = V3((0, FY, 66.))
cm = pivot('pignon_moteur', SM, T[1], (0, -1, 0), UX)
with pris(cm):
    roue_chaine(SM, 14, 2.54, .8, 'laiton'); barre('Arbre_moteur', SM-UY*5, SM+UY*9, 1.0, 'acier_poli', 8); hexa(SM-UY*1.6, -UY, 1.5)
with pris(T[1]):
    disque('Moteur_couronne', (0, FY+4, 66), UY, 5.2, 17, 'peinture_noire', 14, .8)
    for yy in (FY+7, FY+11, FY+15, FY+19): tour('Ailette', [(5.2,-.35), (6.0,-.35), (6.0,.35), (5.2,.35)], repere((0, yy, 66), UY), 'fer_noir', 14)
    disque('Flasque_moteur', (0, FY+3.2, 66), UY, 5.8, 1.4, 'laiton', 14); couronne_vis(repere((0, FY+3.2, 66), -UY), 4.4, 5, .55)
    for yy in (FY+6, FY+18):
        for s in (1, -1): barre('Suspente_moteur', (s*4, yy, 68.5), (s*9, yy, dessus(1, yy)-3), 1.0, 'acier', 6)
        barre('Traverse', (-12, yy, dessus(1, yy)-4), (12, yy, dessus(1, yy)-4), 1.2, 'fer_noir', 6)
    ry = 14*2.54/6.2832; rm = 14*2.54/6.2832
    pl, pr = V3((-27.5, FY, 47.63)), V3((27.5, FY, 47.63))
    ch = [V3((0, FY, SM.z+rm)), V3((4.2, FY, 70.0)), V3((28.6, FY, 53.2)), V3((33.0, FY, 49)), V3((31, FY, 43.8)), V3((27, FY, 42.1)), V3((12, FY, 45.6)), V3((0, FY, 48)),
          V3((-12, FY, 45.6)), V3((-27, FY, 42.1)), V3((-31, FY, 43.8)), V3((-33, FY, 49)), V3((-28.6, FY, 53.2)), V3((-4.2, FY, 70.0))]
    Pc = lissage(ch+[ch[0]], 400); dc = np.r_[0, np.cumsum([(b-a).length for a, b in zip(Pc, Pc[1:])])]; nm = int(dc[-1]/2.54)
    Q = [V3([np.interp(t, dc, [p[i] for p in Pc]) for i in range(3)]) for t in np.linspace(0, dc[-1], nm+1)]
    for i in range(nm):
        a, b = Q[i], Q[i+1]; u = (b-a).normalized(); v = UY.cross(u); e = .75 if i % 2 else .55
        for sg in (1, -1):
            o_ = UY*sg*e; V = [tuple(p+o_) for p in (a-u*.8, a+v*.85, b+v*.85, b+u*.8, b-v*.85, a-v*.85)]
            maillage('Chaine', V, [(0,1,2,3,4,5) if sg < 0 else (5,4,3,2,1,0)], 'acier')
        revolution('Chaine', [(.75,0), (.75,1.7)], repere(a-UY*.85, UY), 'acier_poli', 3)
    # galet de renvoi qui garde la chaîne loin de la couronne
    disque('Galet_renvoi', (0, FY-1, 51), UY, 2.6, 2, 'bronze', 10); barre('Axe_renvoi', (0, FY-1.6, 51), (0, FY+3, 51), .8, 'acier_poli', 6)
    plq('Patte_renvoi', [(-2, 50), (2, 50), (3, 62), (-3, 62)], 1.2, XZ(FY+2.5), 'fer_noir')
# quatre galets qui portent la couronne par le rail intérieur
for a in (64, 116, 42, 138):
    c = cyl(42.15, a, YR); s = 1 if a < 90 else -1
    gp = pivot(f'galet_{a}', c, T[1], (0, -1, 0), UX)
    with pris(gp):
        tour('Galet', [(.8,-1.8), (2.1,-1.8), (2.1,-1.1), (1.5,-.7), (1.5,.7), (2.1,1.1), (2.1,1.8), (.8,1.8)], base3(c, UX, -UY), 'acier', 12)
        for i in range(3): hexa(c+cyl(.9, i*120, -1.9), -UY, .35, 'laiton')
    with pris(T[1]):
        barre('Axe_galet', c+UY*-2.6, c+UY*8, 1.15, 'acier_poli', 8); hexa(c-UY*2.3, -UY, 1.2)
        pts = [(c.x, c.z), (c.x*1.25+s*3, c.z+13), (s*12, 71)] if a in (42, 138) else [(c.x, c.z), (s*17, 56), (s*10, 71)]
        yy = YR+7.4 if a in (42, 138) else YR+5.0
        plq('Bras_galet', bande(pts, (2.0, 1.6, 2.4))[::s], 1.4, XZ(yy if a in (42, 138) else YR+9.4), 'acier', [cercle(c.x, c.z, .9, 6)], .2)
        barre('Moyeu_bras', c+UY*4, V3((c.x, (yy if a in (42, 138) else YR+9.4)+.8, c.z)), 1.5, 'bronze', 8)

# bobinier : toile goudronnée (200 de large) et fil de fer, sur la face avant de la couronne
def bobine(nom, ang, r, long, rcent, mat_roul, flasque):
    c = cyl(rcent, ang, 0); y1 = YR-4.4; y0 = y1-long
    with pris(cour):
        barre('Broche', c+UY*(y0-4.5), c+UY*(YR), 1.3, 'acier_poli', 8); hexa(c+UY*(y0-1.6), -UY, 2.2, 'laiton')
        plq('Console_bobine', capsule(rcent-45.5, 3.6, 3.0), 1.6, base3(cyl(45.8, ang, YR-3.6), cyl(1, ang, 0), -UY), 'acier', [cercle(rcent-45.8, 0, 1.2, 8)])
        for d in (-2.3, 2.3): hexa(cyl(46.8, ang+d, YR-4.3), -UY, .7)
    b = pivot(nom, c+UY*(y0+long/2), cour, (0, -1, 0), UX)
    with pris(b):
        for yy, e in ((y0, -1), (y1, 1)):
            F = base3(c+UY*yy, UX, -UY)
            plq('Flasque_bobine', cercle(0, 0, flasque, 18), .7, F, 'tole', [cercle(flasque*.55*math.cos(i*1.571), flasque*.55*math.sin(i*1.571), flasque*.22, 5) for i in range(4)])
            disque('Moyeu_flasque', c+UY*(yy-.9), UY, 2.6, 1.8, 'bronze', 10)
        tour('Rouleau', [(1.3, -long/2+.3), (r*.93, -long/2+.3), (r, -long/2+1.4), (r*.97, -long*.17), (r*1.02, long*.1), (r*.98, long/2-1.4), (r*.9, long/2-.3), (1.3, long/2-.3)], base3(c+UY*(y0+long/2), UX, -UY), mat_roul, 16, True)
    return b, c, y0, y1
BT = bobine('bobine_toile', 212, 8.6, 20.6, 54.0, 'toile', 10.6)
BF = bobine('bobine_fil', 330, 4.4, 7.0, 54.0, 'acier', 7.4)
with pris(BT[0]):
    for dy in (3.5, 11, 17):
        tour('Spire_bitume', [(8.3,-.5), (9.15,0), (8.3,.5)], base3(BT[1]+UY*(BT[2]+dy), UX, -UY), 'bitume', 16)
with pris(BF[0]):
    for dy in (1.5, 3, 4.5, 6): tour('Spire_fil', [(4.3,-.22), (4.75,0), (4.3,.22)], base3(BF[1]+UY*(BF[2]+dy), UX, -UY), 'acier_poli', 18)
with pris(cour):
    # la bande : quitte le rouleau par la tangente, colle au tube et laisse un pan
    c = BT[1]; ym = (BT[2]+BT[3])/2; a0 = cyl(1, 212, 0); t0 = cyl(1, 212+62, 0)
    P = [c+t0*8.7, cyl(46.5, 226, 0), cyl(41.35, 238, 0), cyl(41.3, 250, 0), cyl(41.3, 262, 0), cyl(41.6, 271, 0)]
    V = [(p.x, ym+e*10, p.z) for p in P for e in (-1, 1)]
    F = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(P)-1)]
    V2 = [(x*1.006, y, z*1.006) for x, y, z in V]; nv = len(V)
    maillage('Bande', V+V2, F+[tuple(nv+q for q in f[::-1]) for f in F], 'toile', lisse=45.)
    for e in (-1, 1): fil([V3((p.x*1.004, ym+e*9.6, p.z*1.004)) for p in P], .55, 'bitume', 4)
    # guide-fil de porcelaine et brin de fil ; frein à sabot brûlé
    g = cyl(48.5, 300, YR-9)
    barre('Tige_guide', cyl(46.5, 300, YR-2.8), g, .7, 'acier', 6); tour('Guide_porcelaine', [(.6,-1.6), (1.7,-1.4), (.9,0), (1.7,1.4), (.6,1.6)], repere(g, cyl(1, 300, 0)), 'porcelaine', 10)
    fil([BF[1]+UY*(BF[2]+3.5-BF[1].y)+cyl(4.7, 240, 0), g+cyl(1.4, 300, 0), cyl(41.4, 292, YR-10)], .24, 'acier_poli', 3)
    for b, a, r in ((BT, 212, 10.6), (BF, 330, 7.4)):
        c = b[1]; q = c+cyl(r+.5, a+105, 0)+UY*(b[3]-c.y)
        plq('Sabot', bande([(r+.1)*np.array((math.cos(rad(t)), math.sin(rad(t)))) for t in (80, 105, 130)], (1.,1.2,1.))[::1], 2.4, base3(c+UY*(b[3]-c.y), cyl(1, a, 0), -UY), 'fer_noir')
        ressort(c+cyl(r+1.2, a+a*0+105, 0)+UY*(b[3]-c.y), cyl(48.5, a+(9 if a < 300 else 9), YR-4), 1.1, .25, 6, 'acier')

# accumulateur d'huile sur l'arche : manomètre, soupape, purge
with pris(T[1]):
    za = dessus(1, -120)+7.0
    for yy in (-136, -106):
        plq('Berceau', [(-10, dessus(1, yy)-1.5), (10, dessus(1, yy)-1.5), (9, za-3), (6, za-6), (-6, za-6), (-9, za-3)], 2.2, XZ(yy), 'fonte')
        tuyau('Sangle', [V3((7.4*math.sin(t), yy, za+7.4*math.cos(t))) for t in np.linspace(-2.2, 2.2, 12)], .7, 'fer_noir', False, None, 4, True)
    tour('Accumulateur', [(0,-22), (3.5,-21.5), (5.9,-19.6), (6.8,-17), (6.8,17), (5.9,19.6), (3.5,21.5), (0,22)], repere((0, -121, za), UY), 'cuivre', 20, True)
    for yy in (-130, -112): tour('Frette', [(6.8,-.8), (7.3,-.8), (7.3,.8), (6.8,.8)], repere((0, yy, za), UY), 'laiton', 20); couronne_vis(repere((0, yy+.8, za), UY), 7.0, 6, .35)
    cadran(base3((0, -148, za+3), UX, -UY), 5.0, 120, 95, 80, 30, animer=(.03, 2.3))
    barre('Piquage', (0, -142, za-1), (0, -149, za-2.3), 1.2, 'laiton', 8)
    barre('Soupape', (0, -112, za+6), (0, -112, za+12.5), 1.4, 'laiton', 8); hexa((0, -112, za+8), UZ, 2.2, 'laiton', 1.6); barre('Levier_soupape', (0, -112, za+12.5), (0, -100, za+13.5), .55, 'acier', 6); disque('Contrepoids', (0, -101.5, za+13.4), UY, 1.9, 2.6, 'fonte', 10)
    robinet_c = V3((0, -100, za-1)); barre('Purge', (0, -100.5, za-2), (0, -95, za-4), .8, 'laiton', 6); volant(V3((0, -95, za-4)), (0, .92, -.4), 2.2, 'peinture_rouge', 4)
    tube(lissage([(3, -101, za-3), (9, -95, za-8), (19.6, -92, 68), (19.6, -80, 57)], 9), .9, 'cuivre')

# ================= rampes d'huile, pompe, câbles
for k in range(5):
    with pris(T[k]):
        cy = CY[k]
        for s in (1, -1):
            tube([(s*19.6, cy-57, 56), (s*19.6, cy-42, 56.5), (s*19.6, cy-18, 55), (s*19.6, cy+18, 55), (s*19.6, cy+42, 56.5), (s*19.6, cy+57, 56)], .95, 'cuivre')
            for yy in (cy-24, cy+24):
                barre('Bride_rampe', (s*12, yy, 55.5), (s*20.6, yy, 55.3), .7, 'acier', 5)
for i, yb in enumerate((-180, -60, 60, 180)):
    with pris(T[i+1] if i < 2 else T[i]):
        for s in (1, -1): souple([(s*19.6, yb-4, 56), (s*23, yb, 52.5), (s*19.6, yb+4, 56)], 1.25, 'fer_noir', 5)

# moteur 24 V et réducteur 12/99 (m 1) puis 12/100 (m 2) au tronçon central, à nu
def arbre_r(nom, c, tours):
    piv = pivot(nom, c, T[2], (0, -1, 0), UX); piv['libre'] = [1, tours, 0., 0.]; return piv
C0 = V3((0, 0, ZA)); di = lambda a, d: V3((d*math.cos(rad(a)), 0, d*math.sin(rad(a))))
CI = C0+di(68, 11.2); CM = CI+di(150, 5.55)
YA, YB = -13.5, -9.5
def gear(nom, m, z, c, y, ep, mat, phase, tours, piv, ri):
    o = denture(nom, m, z, ri, ep, base3((c.x, y, c.z), UX, -UY), mat, phase, tours); attacher(o, piv); return o
pm = arbre_r('rotor_moteur', CM, 25.); pi_ = arbre_r('rotor_inter', CI, -25*12/99); pc = arbre_r('rotor_sortie', C0, 25*12/99*12/100)
gear('Pignon_moteur_12', .1, 12, CM, YA, 1.4, 'acier', 0., 25., pm, .25)
gear('Roue_99', .1, 99, CI, YA, 1.0, 'laiton', rad(150)+math.pi/99, -25*12/99, pi_, 4.1)
gear('Pignon_12', .2, 12, CI, YB, 2.4, 'acier', 0., -25*12/99, pi_, .5)
gear('Roue_100', .2, 100, C0, YB, 1.8, 'laiton', rad(68)+math.pi/100, 25*12/99*12/100, pc, 8.6)
with pris(pi_):
    for i in range(5): barre('Bras_99', CI+cyl(1.0, i*72, YA), CI+cyl(4.3, i*72, YA), .42, 'laiton', 5)
    barre('Arbre_inter', CI+UY*(YA-3), CI+UY*(YB+3), .8, 'acier_poli', 8); disque('Moyeu_99', CI+UY*(YA-1), UY, 1.5, 2, 'bronze', 10)
with pris(pc):
    for i in range(6): barre('Bras_100', C0+cyl(2.0, i*60+15, YB), C0+cyl(8.9, i*60+15, YB), .8, 'laiton', 6)
    barre('Arbre_sortie', C0+UY*(YB-3), C0+UY*(2), 1.75, 'acier_poli', 8); disque('Moyeu_100', C0+UY*(YB-1.6), UY, 3.0, 3.2, 'bronze', 12)
    for i in range(4): hexa(C0+cyl(2.3, i*90, YB-1.6), -UY, .55)
with pris(pm):
    barre('Arbre_mot', CM+UY*(YA-2), CM+UY*(YA+4), .35, 'acier_poli', 8); hexa(CM+UY*(YA-1), -UY, .6)
with pris(T[2]):
    disque('Moteur_24V', CM+UY*(YA+3.5), UY, 5.4, 19, 'peinture_noire', 16, .9)
    for yy in (YA+6, YA+9.5, YA+13, YA+16.5, YA+20): tour('Ailette', [(5.4,-.4), (6.3,-.4), (6.3,.4), (5.4,.4)], repere((CM.x, yy, CM.z), UY), 'fer_noir', 16)
    disque('Flasque_mot', CM+UY*(YA+2.6), UY, 6.0, 1.3, 'laiton', 16); couronne_vis(repere(CM+UY*(YA+2.6), -UY), 4.6, 6, .55)
    # platine du réducteur, entretoisée aux longerons
    plq('Platine', [(-12.3, 57), (-8, 52.5), (8, 52.5), (12.3, 57), (12.3, 70), (5, 75), (-6, 75), (-12.3, 68)], 1.2, XZ(-5.6), 'laiton_mat', [cercle(0, ZA, 2.2, 10), cercle(CI.x, CI.z, 1.2, 8)])
    for x, z in ((-10, 58), (10, 58), (-10, 68), (10, 69), (0, 73.5)): hexa((x, -6.2, z), -UY, .9)
    barre('Palier_inter', CI+UY*(-8), CI+UY*(-4), 1.7, 'bronze', 8)
    # embrayage à crabots et son levier
    tour('Crabot', [(1.75,-2.6), (3.6,-2.6), (3.6,-.4), (2.6,0), (2.6,2.6), (1.75,2.6)], repere((0, -2, ZA), UY), 'fonte', 8)
    barre('Levier_embrayage', (2.8, -2, ZA), (15, -2, 72), .8, 'acier', 6); disque('Pomme', (15, -3.4, 72), UY, 1.7, 2.8, 'peinture_rouge', 10)
    # pompe à huile à engrenages, sur le flanc
    disque('Pompe', (15.5, 14, 62), UY, 4.6, 12, 'fonte', 12); disque('Couvercle_pompe', (15.5, 13, 62), UY, 5.2, 1.4, 'laiton', 12); couronne_vis(repere((15.5, 13, 62), -UY), 3.9, 6, .55)
    disque('Cloche_air', (17, 33, 58), UZ, 3.4, 10, 'cuivre', 12, 1.2)
    tube([(17, 24, 62), (18, 33, 63), (17, 33, 62)], .9, 'cuivre'); tube([(17, 33, 59), (19.6, 36, 55)], .9, 'cuivre')
    tube([(15, 25, 60), (11, 30, 58), (10, 40, 57)], .8, 'cuivre')
    barre('Attache_pompe', (11.5, 20, 61), (15, 20, 62), 2, 'fonte', 8); barre('Attache_cloche', (12, 33, 60), (15, 33, 60), 1.3, 'fonte', 6)

# quatre caisses nickel-fer sur des claies, sanglées
def caisse(k, yc, mat, chiffre):
    zb = max(dessus(k, yc+e) for e in (-18, 0, 18))+2.2
    with pris(T[k]):
        for e in (-13, 13):
            tuyau('Claie', [peau(k, yc+e, a, 1.7) for a in np.linspace(-58, 58, 9)], 1.1, 'fer_noir', False, None, 4, True)
            barre('Traverse_claie', (-13.5, yc+e, zb-1.0), (13.5, yc+e, zb-1.0), 1.1, 'fer_noir', 6)
            for s in (1, -1): barre('Montant_claie', peau(k, yc+e, s*38, 1.4), (s*12.5, yc+e, zb-1), 1.1, 'fer_noir', 6)
        for s in (1, -1): barre('Rive_claie', (s*13.5, yc-19, zb-.6), (s*13.5, yc+19, zb-.6), .9, 'fer_noir', 6)
        boite('Caisse', (0, yc, zb+8.4), (25, 35, 17), mat, 1.4)
        boite('Couvercle', (0, yc, zb+17.6), (26.4, 36.4, 2.0), 'fer_noir', .6)
        for s in (1, -1):
            for dy in (-10.5, -3.5, 3.5, 10.5): boite('Nervure', (s*12.7, yc+dy, zb+8), (.9, 2.2, 13), mat, .3)
            for dy in (-13, 13):
                boite('Sangle', (s*13.0, yc+dy, zb+8.8), (.7, 3.0, 19.6), 'laiton_mat', .15); hexa((s*13.4, yc+dy, zb+2), V3((s,0,0)), 1.0)
        for dy in (-14, 14):
            boite('Sangle', (0, yc+dy, zb+18.9), (26.8, 3.0, .7), 'laiton_mat', .15)
        for x, dy in ((-7, -10), (7, -10), (-7, 10), (7, 10)):
            disque('Isolateur', (x, yc+dy, zb+18.4), UZ, 2.0, 1.9, 'porcelaine', 8); hexa((x, yc+dy, zb+20.3), UZ, 1.1, 'laiton')
        for x in (-7, 7): boite('Barrette', (x, yc, zb+20.9), (1.6, 21, .5), 'cuivre', .1)
        for dy in (0,): disque('Bouchon', (0, yc+dy, zb+18.4), UZ, 1.7, 1.3, 'bronze', 8, .3)
        for e in (-1, 1):
            tuyau('Poignee', [(-6, yc+e*17.3, zb+10), (-5.4, yc+e*20.4, zb+11), (5.4, yc+e*20.4, zb+11), (6, yc+e*17.3, zb+10)], .7, 'acier', False, None, 5, True)
        F = base3((-13.1, yc, zb+9), (0,-1,0), (-1,0,0)); plq('Plaque_caisse', rectangle(13, 5.2, .6), .5, F, 'email_blanc'); texte(f'N{chiffre}', F@Matrix.Translation((0, 0, .3)), 3.0)
        F = base3((13.2, yc, zb+9), (0,1,0), (1,0,0)); plq('Plaque_caisse', rectangle(6, 6, 3), .5, F, 'peinture_rouge'); texte(chiffre, F@Matrix.Translation((0, 0, .3)), 4.0, 'email_blanc')
    return zb
ZB = {}
ZB[0] = caisse(0, -238, 'peinture_noire', '17')
ZB[2] = caisse(2, 28, 'peinture_noire', '41')
ZB[3] = caisse(3, 112, 'peinture_verte', '08')
ZB[4] = caisse(4, 238, 'peinture_noire', '23')
# câbles de force, rouge et noir, d'une caisse à la suivante et vers le moteur
for k, pts in ((1, [(-7, -228, ZB[0]+21), (-10, -205, ZB[0]+22), (-14, -188, 77), (-12, -170, 74), (-9, -150, dessus(1, -150)+1.6), (-11, -118, dessus(1, -118)+1.6), (-11, -88, dessus(1, -90)+1.6), (-13, -64, 77), (-13, -45, 77), (-9, -20, 72), (CM.x-2, 6, CM.z+4)]),
               (2, [(-7, 38, ZB[2]+21), (-12, 52, ZB[2]+18), (-14, 62, 78), (-10, 80, ZB[3]+19), (-7, 102, ZB[3]+21)]),
               (3, [(-7, 122, ZB[3]+21), (-13, 150, ZB[3]+17), (-14, 182, 78), (-10, 205, ZB[4]+19), (-7, 228, ZB[4]+21)])):
    with pris(T[k]):
        for sg, m_ in ((1, 'peinture_rouge'), (-1, 'peinture_noire')):
            tuyau('Cable', lissage([V3((p[0]*sg, p[1], p[2])) for p in pts], len(pts)*3), 1.05, m_, False, None, 3, False)
with pris(T[2]):
    boite('Coupe_circuit', (-10, 8, dessus(2, 8)+1.2), (8, 9, 4), 'porcelaine', .8)
    for dy in (-2.5, 2.5): barre('Fusible', (-13, 8+dy, dessus(2, 8)+4), (-7, 8+dy, dessus(2, 8)+4), .9, 'laiton', 8)
    vapeur((CM.x, 8, CM.z+7), genre='chaleur', taille=.15, vitesse=.4, parent=T[2])

# ================= tête : masque, hublots, cornet, tâteurs, marteau
with pris(T[0]):
    avant_tete = set(bpy.data.objects)
    masque = [(-19, 53), (-12, 49.5), (-6, 52), (6, 52), (12, 49.5), (19, 53), (20, 63), (15, 75), (4, 80), (-8, 79), (-17, 72), (-20, 62)]
    plq('Masque', masque, 2.4, XZ(-292), 'laiton_mat', [cercle(5.5, 66, 6.6, 20), cercle(-10, 68.5, 3.2, 12)], .5)
    plq('Fond_masque', [(x*.93, 64+(z-64)*.93) for x, z in masque], 1.0, XZ(-290), 'fer_noir')
    rivets([V3((x*.9, -293.2, 64+(z-64)*.9)) for x, z in masque], [-UY]*len(masque), .9, 'laiton')
    # grand œil : lentille de fanal dans son barillet, avec paupière à lames
    tour('Barillet', [(6.6,0), (8.6,0), (8.6,3.2), (7.8,3.8), (7.8,7.5), (6.8,8.3), (5.6,8.3), (5.3,6.8)], repere((5.5, -292, 66), -UY), 'laiton', 24, True)
    tour('Cannelure', [(7.8,4.6), (8.3,5.0), (7.8,5.4)], repere((5.5, -292, 66), -UY), 'bronze', 24)
    tour('Reflecteur', [(7.2,0), (5.3,6.4), (3.4,3), (0,2)], repere((5.5, -292, 66), -UY), 'acier_poli', 20)
    tour('Lentille', [(5.9,6.6), (4.4,7.8), (2.6,8.6), (0,8.9)], repere((5.5, -292, 66), -UY), 'verre_ambre', 24, True)
    tour('Filament', [(0,1.5), (1.4,3.5), (1.7,5), (0,6.6)], repere((5.5, -292, 66), -UY), 'lampe', 12, True)
    couronne_vis(repere((5.5, -295.2, 66), -UY), 7.7, 8, .55, a0=.2)
    # petit œil : hublot d'écoute, l'un des verres fendu et remplacé par une tôle percée
    tour('Barillet2', [(3.2,0), (4.4,0), (4.4,4.6), (3.6,5.2), (2.8,4.6)], repere((-10, -292, 68.5), (-.22,-1,.08)), 'bronze', 16)
    tour('Lentille2', [(4.55,4.0), (1.7,4.8), (0,5.1)], repere((-10, -292, 68.5), (-.22,-1,.08)), 'verre', 16)
    couronne_vis(repere((-10, -293.2, 68.5), -UY), 4.6, 4, .45, a0=.7)
    # ouïes du masque
    for i in range(4): boite('Ouie', (-9.5, -293.6, 61-2.2*i), (10-i*.8, 1.0, .9), 'fer_noir', .3); 
    F = base3((11, -293.4, 56), (1,0,0), (0,-1,0)); plq('Plaque_tete', rectangle(9, 3.6, .6), .3, F, 'fer_blanc'); texte('388', F@Matrix.Translation((0,0,.2)), 2.4)
    for x in (-17, 17):
        for z in (56, 72): boite('Patte_masque', (x*.72, -290, z), (3, 5, 2), 'fer_noir', .4)
    barre('Lien_masque', (-12, -291, 63), (-12, -288, 63), 2, 'fonte', 8); barre('Lien_masque', (12, -291, 63), (12, -288, 63), 2, 'fonte', 8)
    # cornet acoustique : elle écoute la conduite et les coups des autres
    pts = [(-9, -282, 74), (-11, -285, 84), (-12.5, -293, 88), (-13.5, -302, 88.5)]
    tuyau('Cornet', pts, 1.3, 'cuivre', True, [1., 1.1, 1.3, 1.9], 8, False)
    tour('Pavillon', [(2.3,0), (2.8,2.5), (4.3,5), (7.0,6.5), (6.7,6.9), (3.8,5.2), (2.2,2.6), (1.6,0)], repere((-13.3, -300.5, 88.4), (-.1,-1,0)), 'laiton', 18)
    disque('Embase_cornet', (-9, -282, 72), UZ, 2.6, 3, 'fonte', 10); barre('Equerre_cornet', (-9, -282, 72.6), (-12, -284, 63), 1.2, 'fonte')
    lampe((5.5, -303, 66), 70, (1., .6, .22), 6., (0, -1, -.25), 100)
    bpy.context.view_layer.update(); G_ = Matrix.Translation((0, -289, 62))@Matrix.Scale(1.24, 4)@Matrix.Translation((0, 289, -62))
    for o in set(bpy.data.objects)-avant_tete:
        if o.parent is None: o.matrix_world = G_@o.matrix_world
ancre('regard', (6.8, -304, 67), (0, -1, 0), parent=T[0])
CO = V3((6.82, -296.4, 66.96))
def paupiere(nom, f0, f1, R0, mat):
    pv = pivot(nom, CO, T[0])
    def pt(R_, l, f): return CO+V3((R_*math.sin(l), -R_*math.cos(l)*math.cos(f), R_*math.cos(l)*math.sin(f)))
    L = np.linspace(rad(-84), rad(84), 11); Fi = np.linspace(rad(f0), rad(f1), 5); n = len(L); m = len(Fi)
    V = [tuple(pt(R_, l, f)) for R_ in (R0+.8, R0) for f in Fi for l in L]; Q = []
    for i in range(m-1):
        for j in range(n-1):
            q = (i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j); Q.append(q); Q.append(tuple(n*m+x for x in q[::-1]))
    bord = list(range(n))+[i*n+n-1 for i in range(1, m)]+[(m-1)*n+j for j in range(n-2, -1, -1)]+[i*n for i in range(m-2, 0, -1)]
    for a_, b_ in zip(bord, bord[1:]+bord[:1]): Q.append((a_, b_, n*m+b_, n*m+a_)[::-1])
    with pris(pv):
        maillage('Paupiere', V, Q, mat, lisse=45.)
        fe = rad(f0 if f0 > 0 else f1)                                        # ourlet sombre au bord libre : le trait du regard
        tuyau('Ourlet', [pt(R0+.7, l, fe) for l in L], .75, 'fer_noir', False, None, 4, False)
        rivets([pt(R0+.62, l, rad((f0+f1)/2)) for l in L[2:-2:2]], [(pt(R0+2, l, rad((f0+f1)/2))-CO).normalized() for l in L[2:-2:2]], .6, 'bronze')
    return pv
PH = paupiere('paupiere_haut', 24, 92, 11.9, 'laiton')
PB = paupiere('paupiere_bas', -80, -38, 11.6, 'bronze')
with pris(T[0]):
    for s in (1, -1):
        disque('Charniere_oeil', CO+UX*(s*11.4)-UX*.9, UX, 2.6, 1.8, 'fonte', 10); hexa(CO+UX*(s*12.3), UX*s, 1.3, 'laiton')
        barre('Bras_charniere', CO+UX*(s*11.4), V3((CO.x+s*7.5, -293, CO.z)), 1.0, 'fonte', 5)
def yeux(h, b): tourner(PH, x=h); tourner(PB, x=-b)

# ================= trains de flanc, à l'air libre : pompe à huile à droite, modérateur à ailettes à gauche (entraînés par le moteur, en amont du crabot)
def train_flanc(s, roues, nom):
    x = s*22.6; prec = None; res = []
    for i, (z, ang, tr) in enumerate(roues):
        if prec is None: c = V3((x, -15, 55.5)); ph = rad(ang)
        else:
            c0, z0, ph0, = prec; th = rad(ang); d = .2*(z0+z); c = c0+V3((0, math.cos(th)*d, math.sin(th)*d))
            f = ((th-ph0)/(2*math.pi/z0)) % 1.; ph = th+math.pi-(.5-f)*2*math.pi/z
        piv = pivot(f'{nom}_{i}', c, T[2], UX, UY); piv['libre'] = [1, tr, 0., 0.]
        ri = .2*z-1.6 if z > 12 else 1.0
        o = denture(f'{nom}_z{z}_{i}', .4, z, ri, 1.8, base3(c, UY, UX), 'laiton' if z > 12 else 'acier', ph, tr); attacher(o, piv)
        with pris(piv):
            if z > 12:
                for j in range(5):
                    a_ = 2*math.pi*j/5; barre('Bras_flanc', c+V3((0, 1.2*math.cos(a_), 1.2*math.sin(a_))), c+V3((0, (ri+.4)*math.cos(a_), (ri+.4)*math.sin(a_))), .8, 'laiton', 4)
                disque('Moyeu_flanc', c-UX*1.4, UX, 2.4, 2.8, 'bronze', 10)
            hexa(c+UX*(s*1.0), UX*s, 1.25, 'laiton' if z == 12 else 'acier')
        with pris(T[2]): barre('Arbre_flanc', V3((s*11.5, c.y, c.z)), c+UX*(s*1.4), .9, 'acier_poli', 6)
        prec = (c, z, ph); res.append((c, piv))
    with pris(T[2]):
        pts = [(c.y, c.z) for c, _ in res]
        plq('Platine_flanc', bande([(pts[0][0]-3, pts[0][1])]+pts[1:-1]+[(pts[-1][0]+3, pts[-1][1])], [3.6]*len(pts)), 1.0, YZ(s*20.4-.5), 'fer_noir')
        for c, _ in res: tour('Palier_flanc', [(1.0,0), (2.1,0), (1.6,1.2), (1.0,1.2)], repere(V3((s*20.9, c.y, c.z)), UX*s), 'bronze', 10)
    return res
train_flanc(1, [(12, 20, 1.5), (40, -8, -.45), (12, 14, 1.5), (28, -12, -9/14)], 'flanc_pompe')
MOD = train_flanc(-1, [(12, 20, 1.5), (40, -8, -.45), (12, 14, 1.5)], 'flanc_moder')
with pris(MOD[2][1]):
    c = MOD[2][0]-UX*2.6
    for j in range(3):
        a_ = 2*math.pi*j/3; d_ = V3((0, math.cos(a_), math.sin(a_)))
        barre('Tige_ailette', c, c+d_*6, .55, 'acier', 4); boite('Ailette_moder', (0, 0, 0), (.5, 3.2, 4.2), 'cuivre', .1, repere(c+d_*7, d_))
    barre('Bout_moder', MOD[2][0], c-UX*.8, .9, 'acier_poli', 6)

TAT = []
for s in (1, -1):
    R0 = V3((s*13.5, -295.5, 55)); tip = V3((s*(20.5 if s > 0 else 17), -362 if s > 0 else -358, 40 if s > 0 else 41.5))
    with pris(T[0]):
        tour('Douille_rotule', [(3.9,0), (3.9,2.4), (3.0,3.4), (2.2,3.6)], repere(R0-V3((0,-3.5,0)), -UY), 'bronze', 12); couronne_vis(repere(R0+V3((0,1.1,0)), -UY), 3.2, 4, .5)
        boite('Patte_douille', (s*13, -290, 54), (4, 5, 4), 'fer_noir', .6)
    p = pivot(f'tateur_{s}', R0, T[0]); TAT.append(p)
    d = (tip-R0).normalized()
    with pris(p):
        tour('Rotule', [(0,-2.4), (1.7,-1.7), (2.4,0), (1.7,1.7), (0,2.4)], repere(R0, d), 'acier_poli', 10)
        barre('Tige_tateur', R0, tip-d*3, .72, 'acier' if s > 0 else 'acier_poli', 8)
        tour('Cornet_tateur', [(.6,0), (1.4,3), (2.4,6), (4.0,8.2), (3.7,8.6), (2.0,6.3), (.8,3.2)], repere(R0+d*4, d), 'laiton', 14)
        for t_ in (.42, .66): tour('Bague_tige', [(.7,-1), (1.35,-.6), (1.35,.6), (.7,1)], repere(R0.lerp(tip, t_), d), 'bronze', 8)
        boite('Bilame', (0, 0, 2.1), (1.5, .5, 5.2), 'fer_noir', .12, repere(tip-d*4.2, d))
        tour('Pointe', [(.95,0), (1.25,1.2), (.7,2.4), (0,2.8)], repere(tip-d*2.4, d), 'trou', 8)
        fil([R0+d*13+V3((0,0,.9)), R0.lerp(tip, .5)+V3((0,0,2.6)), tip-d*5+V3((0,0,.7))], .2, 'cuivre', 3, True)
        if s < 0:
            tuyau('Ligature', [repere(R0.lerp(tip, .58), d)@V3((1.0*math.cos(t), 1.0*math.sin(t), t*.22-3)) for t in np.linspace(0, 8*math.pi, 34)], .3, 'cuivre', False, None, 3, False)
            barre('Eclisse', R0.lerp(tip, .5)+V3((0,0,-1)), R0.lerp(tip, .66)+V3((0,0,-1)), .55, 'bronze', 6)

# marteau à parler : came à deux coups sur ressort, sous le menton
PM = V3((0, -274, 52))
with pris(T[0]):
    for x in (-3, 3): plq('Chape_marteau', [(-278, 55), (-270, 55), (-271.5, 50), (-276, 50)], 1.0, YZ(x), 'fer_noir')
    barre('Traverse_marteau', (-12.3, -274, 55.5), (12.3, -274, 55.5), 1.1, 'fer_noir', 6)
mar = pivot('marteau', PM, T[0])
with pris(mar):
    barre('Axe_marteau', PM-UX*4.5, PM+UX*4.5, 1.0, 'acier_poli', 8)
    plq('Manche_marteau', bande([(-274, 52), (-283, 49.5), (-291, 47.5)], (2.0, 1.3, 1.5)), 2.2, YZ(0.), 'acier')
    disque('Tete_marteau', (0, -291, 43.6), UZ, 3.2, 6.4, 'bronze', 12, .9)
    hexa((0, -291, 50), UZ, 1.6, 'laiton')
with pris(T[0]):
    helice((0, -282, 60), (0, -284, 50), 2.0, .42, 6, 'acier'); barre('Butee', (-12.3, -282, 61), (12.3, -282, 61), 1.0, 'fer_noir', 6)

# queue : plaque arrière, anneau de remorque, lanterne rouge grillagée
with pris(T[4]):
    plq('Poupe', [(-18, 54), (-9, 51), (9, 51), (18, 54), (19, 63), (13, 71), (0, 73), (-13, 71), (-19, 63)], 2.0, XZ(292), 'fer_noir', [cercle(-8, 64, 3.6, 12)], .4)
    rivets([V3((x*.86, 293.1, 62+(z-62)*.86)) for x, z in ((-18,54), (-9,51), (9,51), (18,54), (19,63), (13,71), (0,73), (-13,71), (-19,63))], [UY]*9, .9, 'laiton')
    boite('Liaison_poupe', (0, 290.5, 62), (24, 4, 6), 'fonte', .8)
    tour('Feu', [(3.6,0), (4.4,0), (4.4,2.6), (3.6,3.0)], repere((-8, 292, 64), UY), 'laiton', 16); tour('Verre_feu', [(3.6,2.4), (2.6,4.2), (0,5)], repere((-8, 292, 64), UY), 'signal_rouge', 14)
    for a in range(0, 360, 90): tuyau('Cage_feu', [V3((-8+q*math.cos(rad(a)), y, 64+q*math.sin(rad(a)))) for q, y in ((4.3, 294), (3.9, 297.6), (0, 298.6))], .3, 'fer_noir', False, None, 3, False)
    tuyau('Anneau_remorque', [V3((8+4*math.cos(t), 296+4*math.sin(t), 58)) for t in np.linspace(0, 6.2832, 17)], 1.1, 'acier', False, None, 6, False)
    barre('Tenon', (8, 291, 58), (8, 293, 58), 2.2, 'fonte', 8)
    tube([(19.6, 296, 56), (10, 299, 53), (-10, 299, 53), (-19.6, 296, 56)], .95, 'cuivre'); robinet_q = volant((0, 301.2, 53), UY, 2.6, 'peinture_rouge', 4); barre('Tige_q', (0, 298.5, 53), (0, 301.2, 53), .6, 'acier', 5)
    lampe((-8, 300, 64), 25, (1., .12, .05), 3.)
vapeur((53, CY[1]+46, 6), (0, 0, -1), genre='goutte', debit=.3, taille=.02, vitesse=.2, rythme=.4, parent=T[1])

# ================= ancres
ancre('interaction', (-15, 112, ZB[3]+10), (-1, 0, 0), parent=T[3], action='donner_caisse')
ancre('chemin', (0, -238, ZB[0]+22), parent=T[0], id='echine_avant', liens='echine_milieu')
ancre('chemin', (0, 28, ZB[2]+22), parent=T[2], id='echine_milieu', liens='echine_avant,echine_arriere')
ancre('chemin', (0, 238, ZB[4]+22), parent=T[4], id='echine_arriere', liens='echine_milieu')

# ================= cycles
def pattes_pose(f):
    for p in PATTES:
        if p['lig']: continue
        yy, ouv, ecart = f(p)
        tourner(p['bal'], x=math.degrees(math.asin(yy/93.)))
        tourner(p['lev'], y=-p['s']*ecart); tourner(p['mors'], y=-p['s']*ouv)
S01 = lisse_
def bosse(t, a, b, c, d): return 0. if t < a or t > d else (S01((t-a)/(b-a)) if t < b else (1. if t < c else 1-S01((t-c)/(d-c))))
def marche(t):
    def f(p):
        u = (t-(p['n'] % 5)*.2+(.012 if p['s'] < 0 else 0.)) % 1.
        if u < .2:                                              # levée : le mors s'ouvre, la patte file vers l'avant, clonc
            v = u/.2; return 22-44*S01(min(1, max(0, (v-.12)/.72))), 20*bosse(v, 0, .2, .72, .94), 7*bosse(v, .02, .3, .65, .96)
        yy = -22+44*(u-.2)/.8; return yy, 2.5*(yy/22.)**2, 0.
    pattes_pose(f); yeux(7+2*onde(t, 2), 3)
    for k, a in enumerate(ARBRES): tourner(a, z=360*t)
    for k in range(5):
        if k != 2: tourner(T[k], x=.7*onde(t, 1, -.2*k), z=1.0*onde(t, 1, -.2*k+.25))
    placer(T[2], dz=.35*onde(t, 5))
    for i, p in enumerate(TAT): s = 1-2*i; tourner(p, x=2.5*max(0, onde(t, 2, .5*i))-1, z=6*onde(t, 1, .5*i))
def repos(t):
    cl = bosse(t, .30, .325, .335, .37)+bosse(t, .78, .80, .805, .83)+bosse(t, .84, .86, .865, .89); yeux(3*onde(t, 1)+44*min(1, cl), 25*min(1, cl))
    pattes_pose(lambda p: (0., 1.5*max(0, onde(t, 1, -.11*p['n']))**6, 0.))
    for i, p in enumerate(TAT):
        u = (t*2+.5*i) % 1.                                      # deux coups, silence, en alternance
        coup = bosse(u, .05, .11, .12, .2)+bosse(u, .24, .3, .31, .4); haut = bosse(u, 0, .05, .42, .6)
        tourner(p, x=-4.2*haut+5.8*min(1, coup), z=(1-2*i)*7*onde(t, 1, .5*i))
    for k in (0, 4): tourner(T[k], z=.8*onde(t, 1, k*.1), x=.3*onde(t, 2))
    placer(T[2], dz=.3*onde(t))
def couronne_a(ang):
    tourner(cour, z=ang)
    for p in PIG: tourner(p, z=-10*ang)
    tourner(cm, z=-10*ang)
def travail(t):
    couronne_a(360*t); yeux(17+3*onde(t, 1), 9)
    tourner(BT[0], z=-4*360*t+5*onde(t, 7)); tourner(BF[0], z=-9*360*t)
    for i in range(4): pass
    pattes_pose(lambda p: (0., 0., 1.2*max(0, onde(t, 2, p['n']*.13)) if p['n'] > 1 else .8*onde(t, 4)))
    for i, p in enumerate(TAT): tourner(p, x=-6+1.5*onde(t, 3, .5*i), z=(1-2*i)*(3+3*onde(t, 1, .5*i)))
    for k in (0, 2, 3, 4): tourner(T[k], x=.25*onde(t, 10, k*.2))
def parle(t):
    u = t % 1.
    coup = sum(bosse(u, a, a+.045, a+.05, a+.11) for a in (.06, .19, .56, .69))
    arme = sum(bosse(u, a-.06, a-.01, a, a+.045) for a in (.06, .19, .56, .69))
    tourner(mar, x=-7*arme+6.2*coup); yeux(30*min(1, coup)-12*bosse(u, .02, .1, .88, .98), 14*min(1, coup))
    pattes_pose(lambda p: (0., .7*coup if p['n'] < 2 else 0., 0.))
    placer(T[2], dz=0.)
    tourner(T[0], x=1.0*coup)
    for i, p in enumerate(TAT): tourner(p, x=-9*bosse(u, .02, .1, .85, .98), z=(1-2*i)*9*bosse(u, .02, .12, .85, .98))
def peur(t):
    f = bosse(t, .04, .12, .72, .98); g = bosse(t, .08, .34, .66, .95)
    pattes_pose(lambda p: (0., -3.2*f+14*bosse(t, 0, .03, .03, .07), -1.2*f))
    couronne_a(180*g); yeux(-20*f, -12*f)
    placer(T[2], dz=-1.5*f)
    for k in (0, 1): tourner(T[k], x=-1.5*f)
    for k in (3, 4): tourner(T[k], x=1.5*f)
    for i, p in enumerate(TAT): tourner(p, x=-28*f+2*f*onde(t, 9, .5*i), z=(1-2*i)*14*f)
    tourner(mar, x=-6*f)
def froid(t):
    yeux(33+3*onde(t, 1), 17)
    pattes_pose(lambda p: (0., 0., 0.))
    for i, p in enumerate(TAT): tourner(p, x=7.5-1.2*max(0, onde(t, 1, .5*i))**4, z=(1-2*i)*(2+onde(t, 1, .3*i)))
    for k in (0, 4): tourner(T[k], x=(2.0 if k == 0 else -2.0)+.2*onde(t))
    placer(T[2], dz=-.8)
cycle('repos', 4.0, repos)
cycle('marche', 2.75, marche, avance=.55)
cycle('travail', 10.0, travail)
cycle('parle', 3.0, parle)
cycle('peur', 3.2, peur)
cycle('froid', 6.0, froid)

exporter(tolerer=('Texte', 'Graduation'), fiche=dict(titre='Scolopendre de conduite', resume='Ouvrée à vingt pattes-pinces qui rhabille l’Artère : couronne ouverte, deux bobines, quatre caisses à l’échine.',
              fiche='docs/bestiaire/rampants/scolopendre-de-conduite.md', espece='BES-RAMP-SCOL', metier='bandeuse'), au_sol=False)
