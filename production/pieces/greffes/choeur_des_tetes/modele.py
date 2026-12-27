"""Le Chœur des têtes, « la Roue » (BES-CHI-CHOEUR). Cotes en cm, avant vers -Y.
Silhouette : une grande roue debout, vingt-quatre têtes pendues en couronne, toutes penchées de 17 degrés ; au centre un vide où luit le train de laiton.
Masses : couronne dense de nacelles, moyeu et rayons calmes, deux bâtis de fonte derrière, scellés à la voûte.
Asymétrie : à droite le poids de 200 kg, sa poulie et la manivelle ; à gauche le soufflet à pédale ; au pied la chaufferette.
Énergie : bras (poids, échappement, toc toutes les deux secondes) et jambe (soufflet, moyeu creux, sommier de cuivre aux trois lumières du haut).
Geste : la roue avance d'un pas, la tête du haut s'étrangle au bord de la rampe, la suivante finit la phrase."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('choeur_des_tetes', 'creature', tol=.12)
import random
rad = math.radians; T = Matrix.Translation
LAI, LAM, CUI, BRO, FER, FON, ACI, POL, TOL, ROU, VER, CRE, BLE, NOI, ZIN, EMA, POR = ('laiton', 'laiton_mat', 'cuivre', 'bronze', 'fer_noir', 'fonte', 'acier', 'acier_poli',
    'tole', 'peinture_rouge', 'peinture_verte', 'peinture_creme', 'peinture_bleue', 'peinture_noire', 'zinc', 'email_blanc', 'porcelaine')

# ---------------- formes légères (le budget va aux visages : visserie et petites boîtes sans chanfrein)
import meca
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); V = [F@V3((q*math.cos(t), q*math.sin(t), z)) for q, z in ((r*1.35, -r*.3), (r*1.05, r*1.05)) for t in (0, 1.5708, 3.1416, 4.7124)]
    return maillage('Vis', [tuple(v) for v in V], [[k, (k+1) % 4, 4+(k+1) % 4, 4+k] for k in range(4)]+[[4, 5, 6, 7]], mat, lisse=35.)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    nn = Mx.to_3x3()@UZ
    for i in range(n): a = a0+i*2*math.pi/n; vis(Mx@V3((R0*math.cos(a), R0*math.sin(a), z)), nn, r, mat)
meca.vis = vis; meca.couronne_vis = couronne_vis
def rivets(P, N, r, mat='bronze', h=.7):
    V = []; F = []
    for i, (p, d) in enumerate(zip(P, N)):
        G = repere(p, d); V += [tuple(G@V3((r*math.cos(t), r*math.sin(t), -r*.3))) for t in (0, 1.571, 3.142, 4.712)]+[tuple(G@V3((0, 0, r*h)))]
        F += [(i*5+k, i*5+(k+1) % 4, i*5+4) for k in range(4)]
    return maillage('Rivets', V, F, mat, lisse=75.) if V else None
def rivets_ligne(a, b, n, pas, r, mat='bronze'): a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [n]*k, r, mat)
def bx(nom, c, d, mat, *_, Mx=None):
    c = V3(c); M_ = Mx or Matrix.Identity(4); x, y, z = d[0]/2, d[1]/2, d[2]/2
    V = [tuple(M_@(c+V3((i*x, j*y, k*z)))) for k in (-1, 1) for j in (-1, 1) for i in (-1, 1)]
    return maillage(nom, V, [(0,2,3,1), (4,5,7,6), (0,1,5,4), (2,6,7,3), (0,4,6,2), (1,3,7,5)], mat, lisse=30.)
def prisme(nom, pts, ep, Mx, mat, lisse=35., dessous=True):
    n = len(pts); V = [Mx@V3((x, y, -ep/2)) for x, y in pts]+[Mx@V3((x, y, ep/2)) for x, y in pts]
    F = ([list(range(n))[::-1]] if dessous else [])+[list(range(n, 2*n))]+[[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]
    return maillage(nom, [tuple(v) for v in V], F, mat, lisse=lisse)
def solide(nom, V, F, mat, lisse):
    V = np.array([tuple(v) for v in V]); s = sum(float(np.dot(V[f[0]], np.cross(V[f[i]], V[f[i+1]]))) for f in F for i in range(1, len(f)-1))
    return maillage(nom, V, [f[::-1] for f in F] if s < 0 else F, mat, lisse=lisse)
def loft(nom, S, mat, lisse=50.):
    n = len(S[0]); F = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(len(S)-1) for j in range(n)]+[list(range(n))[::-1], [(len(S)-1)*n+j for j in range(n)]]
    return solide(nom, [p for s in S for p in s], F, mat, lisse)
def ovale(w, h, p, n=12):
    """super-ellipse : p = 2 ronde, 5 presque carrée"""
    out = []
    for k in range(n):
        a = 2*math.pi*(k+.5)/n; c, s = math.cos(a), math.sin(a); out.append((w/2*math.copysign(abs(c)**(2/p), c), h/2*math.copysign(abs(s)**(2/p), s)))
    return out
def disque(nom, p, n, r, ep, mat, k=12): return tour(nom, [(0, -ep/2), (r, -ep/2), (r, ep/2), (0, ep/2)], repere(p, n), mat, k)
def anneau(nom, p, n, r0, r1, ep, mat, k=12): return tour(nom, [(r1, -ep/2), (r1, ep*.2), (r1-(r1-r0)*.35, ep/2), (r0, ep/2), (r0, -ep/2)], repere(p, n), mat, k)
def mot(t, Mx, h, mat='encre'): o = texte(t, Mx, h, mat, .03); o.data.resolution_u = 1; return o
SEG = dict(zip('0123456789', ('abcdef', 'bc', 'abged', 'abgcd', 'fgbc', 'afgcd', 'afgedc', 'abc', 'abcdefg', 'abcfgd')))
_boite = boite
def boite(nom, c, d, mat, biseau=.1, Mx=None, sans=''):
    return _boite(nom, c, d, mat, biseau, Mx) if max(d) >= 20 else bx(nom, c, d, mat, Mx=Mx)
def axe_(nom, a, b, r, mat, n=5):
    a, b = V3(a), V3(b); L = (b-a).length
    return tour(nom, [(0, 0), (r, 0), (r, L), (0, L)], repere(a, b-a), mat, n)
def chiffres(txt, Mx, h, mat='encre'):
    """matricule frappé au pochoir : sept segments, deux triangles chacun"""
    w, e = h*.5, h*.15; V = []; F = []; x0 = -(len(txt)*(w+e*1.6)-e*1.6)/2
    G_ = dict(a=(0, h/2, w, e), g=(0, 0, w, e), d=(0, -h/2, w, e), b=(w/2, h/4, e, h/2), c=(w/2, -h/4, e, h/2), f=(-w/2, h/4, e, h/2), e=(-w/2, -h/4, e, h/2))
    for i, ch in enumerate(txt):
        for k in SEG[ch]:
            cx, cy, a, b = G_[k]; cx += x0+i*(w+e*1.6)+w/2; n = len(V)
            V += [tuple(Mx@V3((cx+sx*a/2, cy+sy*b/2, -.008 if sy < 0 else .08))) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; F.append((n, n+1, n+2, n+3))
    return maillage('Matricule', V, F, mat, lisse=20.)
def graisseur(p, n, r=.45): return tour('Graisseur', [(r, -.3*r), (r, .6*r), (r*.45, 1.1*r), (r*.7, 1.9*r), (0, 2.4*r)], repere(p, n), LAI, 6)
meca.graisseur = graisseur
def face_av(M, x, y, z): return M@base3((x, y, z), UX, -UY)          # repère d'une plaque qui regarde l'avant

CZ, R = 172., 122.5
ROUE = pivot('roue', (0, 0, CZ))
ANG = [90+15*i for i in range(24)]                                   # 0 = tête du haut
axe_de = lambda a: V3((R*math.cos(rad(a)), 0, CZ+R*math.sin(rad(a))))
NAC, VOLET, MACHOIRE = [], [], {}
CHANTEURS = (22, 23, 0, 1, 2)                                        # angles 60, 75, 90, 105, 120

# ================= roue : volant de dynamo réformé
with pris(ROUE):
    F = repere((0, 0, CZ), UY)
    tour('Jante', [(116.5, 3.4), (117.5, 2.8), (119.5, 3.0), (127, 3.0), (129.5, 3.6), (129.5, 13.4), (127.5, 14.2), (118, 14.2), (116.5, 13), (116.5, 3.4)], F, FON, 52).__setitem__('huile', .5)
    tour('Frette', [(123.4, 2.55), (126.2, 2.55), (126.2, 3.1), (123.4, 3.1), (123.4, 2.55)], F, ACI, 48)
    P = [V3((124.8*math.cos(rad(a)), 2.5, CZ+124.8*math.sin(rad(a)))) for a in np.arange(56)*(360/56)+1.9]; rivets(P, [-UY]*56, .65, ACI)
    # rayons d'origine, courbes, en S
    for i in range(6):
        a = rad(60*i+22); pts = []
        for t in np.linspace(0, 1, 7):
            r = 13+105*t; b = a+rad(11)*math.sin(math.pi*t); pts.append(V3((r*math.cos(b), 11.5, CZ+r*math.sin(b))))
        tuyau('Rayon_fonte', pts, 3.4, FON, lisse=False, rayons=[1.45, 1.15, .95, .85, .85, .95, 1.25], n=6)
    # rayons rapportés d'acier, plats, boulonnés
    for i in range(6):
        a = 60*i+52; c, s = math.cos(rad(a)), math.sin(rad(a)); Mr = T((0, 13.6, CZ))@Matrix.Rotation(rad(-a), 4, 'Y')
        boite('Rayon_acier', (68, 0, 0), (104, 1.6, 4.6 if i != 4 else 7), ACI if i != 4 else 'tole_rouillee', .3, Mx=Mr)
        for r in (21, 27, 108, 114): vis(V3((r*c, 12.7, CZ+r*s)), -UY, .75, POL if (i+r) % 3 else LAI)
    tour('Cercle_entretoise', [(74, 12.2), (78, 12.2), (78, 14.6), (74, 14.6), (74, 12.2)], F, ACI, 56)
    rivets([V3((76*math.cos(rad(a)), 12.1, CZ+76*math.sin(rad(a)))) for a in range(7, 360, 15)], [-UY]*24, .7, BRO)
    tour('Moyeu', [(3, 1.0), (10, 1.0), (13, 3), (13, 8), (17, 9), (17, 17), (10, 18), (7, 21), (3, 21)], F, FON, 24)
    couronne_vis(repere((0, 8.9, CZ), -UY), 14.8, 8, .9, 0, BRO)
    for i in range(24):                                              # axes, plaquettes numérotées sous chaque pendant
        p = axe_de(ANG[i]); axe_('Axe_nacelle', p+V3((0, -1.2, 0)), p+V3((0, 15.5, 0)), .8, POL)
        if i % 4 == 0: disque('Ecrou_axe', p+V3((0, 14.6, 0)), UY, 1.6, 1.4, BRO, 6)
        a = rad(ANG[i]); u = V3((math.cos(a), 0, math.sin(a))); q = V3((0, 2.7, CZ))+u*120.3
        if i % 2 == 0: disque('Jeton', q+V3((-4.2*math.sin(a), 0, 4.2*math.cos(a))), UY, 2.2, .7, EMA, 5)
        if i % 2 == 0: chiffres(str((i*7) % 24+1), base3(q+V3((-4.2*math.sin(a), -.35, 4.2*math.cos(a))), UX, -UY), 2.0)
    for a in (37, 143, 261):                                         # réparations de jante
        Mr = T((0, 2.4, CZ))@Matrix.Rotation(rad(-a), 4, 'Y'); bx('Eclisse', (121.5, 0, 0), (8, 1.4, 17), ZIN if a == 143 else TOL, .25, Mx=Mr)
        for dx, dz in ((-2.6, -6.5), (2.6, -6.5), (-2.6, 6.5), (2.6, 6.5)): vis(Mr@V3((dx, -.8, dz)), -UY, .6, LAI)

# ================= les vingt-quatre têtes
rg = random.Random(417)
PALETTE = [LAI, VER, CUI, EMA, NOI, ROU, TOL, BLE, CRE, ZIN, LAM, FON, CUI, VER, ROU, 'tole_rouillee']
FORMES = dict(ronde=(17.5, 19, 2.1), carree=(17.5, 17.5, 5.5), haute=(14.5, 21, 3.2), large=(20.5, 15.5, 3.4), obus=(16, 20, 2.6), octo=(18, 18, 3.0))
ORDRE = ['ronde', 'carree', 'haute', 'large', 'obus', 'ronde', 'octo', 'carree', 'large', 'haute', 'ronde', 'obus']
def pignon_leger(z, m, ep, Mx, mat, nom):
    pts = []
    for k in range(z):
        a = 2*math.pi*k/z; d = math.pi/z; r = m*z/2
        pts += [((r-1.1*m)*math.cos(a-d*.75), (r-1.1*m)*math.sin(a-d*.75)), ((r+m)*math.cos(a), (r+m)*math.sin(a))]
    return prisme(nom, pts, ep, Mx, mat, 20., False)

def tete(i, nom_=None):
    forme = ORDRE[(i*5) % 12]; w, h, p = FORMES[forme]; w *= (1.0, 1.1, .9, 1.04, .95)[(i*3) % 5]; h *= (1.0, .94, 1.08, .97, 1.03, .9, 1.05)[(i*4) % 7]
    mat = PALETTE[(i*7+3) % 16]; face = [EMA, ROU, CRE, NOI, POR, VER, EMA, BLE, CUI, ZIN, CRE][(i*3+1) % 11]
    if face == mat: face = EMA if mat != EMA else NOI
    yeux = ['deux', 'deux', 'un', 'inegaux', 'deux', 'tubes'][(i*5+2) % 6]; bouche = ['lames', 'machoire', 'pavillon', 'lames', 'peigne'][(i*3+1) % 5]
    if i == 0: forme, w, h, p, mat, face, yeux, bouche = 'carree', 18, 19, 5.5, LAI, CRE, 'deux', 'lames'    # la Somme
    if i == 1: forme, w, h, p, mat, face, yeux, bouche = 'haute', 14.5, 21.5, 3, VER, LAM, 'tubes', 'peigne'  # Jalon
    if i == 23: forme, w, h, p, mat, face, yeux, bouche = 'ronde', 18, 19, 2.2, ZIN, TOL, 'inegaux', 'machoire'  # Lacune
    w *= 1.13; h *= 1.12
    a = ANG[i]; pa = axe_de(a); M = T(pa)@Matrix.Rotation(rad(17), 4, 'Y')
    nac = pivot(f'nacelle_{i:02d}', pa, ROUE); NAC.append(nac)
    P = lambda x, y, z: M@V3((x, y, z))
    zc = -5.4; zh = zc+h/2                                            # centre et sommet du crâne
    nu = i in (0, 12)                                  # capot manquant : le train se voit
    if nu:
      with pris(ROUE):                                               # pignon de 12, solidaire de la jante
        pignon_leger(12, .1, 1.0, repere(pa+V3((0, 1.6, 0)), UY), ACI, 'Pignon_12')
    with pris(nac):
        Mz = M@T((0, 0, -3.0))
        if nu: pignon_leger(48, .1, .55, Mz@repere((0, 1.6, 0), UY), LAI, 'Roue_48')
        bx('Carre_cle', (0, .9, -3), (.7, 3, .7), ACI, Mx=M)
        # étrier : platine ajourée, deux bras, berceau
        prisme('Platine', [(-3, 2.6), (3, 2.6), (4, -2), (12.6, -17), (12.6, -20.5), (-12.6, -20.5), (-12.6, -17), (-4, -2)], .7, face_av(M, 0, -.2, 0), FER, dessous=False)
        for s in (-1, 1):
            tuyau('Bras_etrier', [P(s*2.6, -.6, .6), P(s*9, -1.6, -3.2), P(s*12, -4, -8), P(s*12, -8, -20.6)], .85, LAI, lisse=False, n=3)
        bx('Berceau', (0, -11.5, -21.6), (26, 21, 1.6), FER, Mx=M)
        tour('Assise', [(8.6, -.8), (8.6, .8), (0, .8)], M@T((0, -12, -20.1)), POR, 8)
        for sx in (-1, 1):
            for sy in (-1,): bx('Plot', (sx*4.6, -12+sy*4.6, -18.6), (2.2, 2.2, 1.8), POR, Mx=M)
        for sx in (-1, 1): vis(P(sx*11, -21.8, -21.6), M.to_3x3()@V3((0, -1, 0)), .55, ACI)
        # cou : bride posée sur les quatre plots, câbles coupés
        tour('Col', [(7.2, 0), (7.2, 1.4), (4.6, 2.2), (5.4, 3.6), (5.4, 6)], M@T((0, -12, -18.2)), BRO if i % 3 else FER, 6)
        # crâne
        def sec(y, sx, sz): return [P(x*sx, y, zc+z*sz) for x, z in ovale(w, h, p)]
        arr = .5 if forme in ('obus', 'ronde') else .72
        S = [sec(-3.2, arr*.62, arr*.62), sec(-4.6, arr, arr), sec(-13, 1.02, 1.02), sec(-19.2, 1.0, 1.0), sec(-20.4, .93, .93)]
        if i == 23:                                                  # Lacune : cylindre cabossé
            S[2] = [v if k not in (1, 2) else v.lerp(P(0, -13, zc), .26) for k, v in enumerate(S[2])]
        loft('Crane', S, mat, 48.)
        maillage('Cercle_face', [tuple(v) for v in sec(-20.4, 1.08, 1.08)+sec(-21.0, .9, .9)], [(k, (k+1) % 12, 12+(k+1) % 12, 12+k) for k in range(12)], (LAI if i % 3 == 0 else FER) if mat != LAI else FER, lisse=20.)
        prisme('Masque', ovale(w*.88, h*.88, max(p, 2.6)), .9, face_av(M, 0, -20.7, zc), face, dessous=False)
        yf = -21.15; av_ = M.to_3x3()@V3((0, -1, 0))
        # yeux : diaphragmes restés comme au dernier jour
        def oeil(x, z, r, ouvert, saillie=0.):
            y = yf-saillie
            if saillie: tour('Tube_optique', [(r*.95, -.4), (r*.95, saillie*.6), (r*1.1, saillie*.65), (r*1.1, saillie)], repere(P(x, yf+.3, z), av_), LAM, 8)
            anneau('Lunette', P(x, y-.3, z), av_, r*.74, r*1.16, 1.3, LAI if (i+int(x > 0)*(i % 4 == 0)) % 3 else BRO, 7)
            tour('Glace', [(r*.78, 0), (0, 0)], repere(P(x, y-.1, z), av_), 'trou', 8)
            for k in range(4):
                b = 2*math.pi*k/4+i; q = [(r*.76*math.cos(b+d), r*.76*math.sin(b+d)) for d in (0, .7)]
                q.append((r*(.06+ouvert*.5)*math.cos(b+1.7), r*(.06+ouvert*.5)*math.sin(b+1.7)))
                maillage('Lamelle', [P(x+u, y-.2-k*.02, z+v) for u, v in q], [(0, 1, 2)], ACI)
        ouv = (i*13 % 10)/10
        ez = zc+h*.055
        if yeux == 'deux': oeil(-w*.215, ez, 3.15, ouv); oeil(w*.215, ez, 3.15, ouv)
        elif yeux == 'un': oeil(0, ez+.4, 5.0, ouv)
        elif yeux == 'inegaux': s = 1 if i % 2 else -1; oeil(s*w*.2, ez+.5, 4.1, ouv); oeil(-s*w*.24, ez-.6, 2.0, ouv*.4)
        else: oeil(-w*.21, ez, 2.8, ouv, 2.4); oeil(w*.21, ez, 2.8, ouv, 1.6 if i != 1 else 3.4)
        # sourcil de tôle : triste, buté, étonné ou de travers
        ta = {0: (0, 0), 1: (16, 16), 23: (20, -8)}.get(i, [(14, 14), (-15, -15), (0, 0), (18, -6), (-4, -4), (10, 10)][(i*5+1) % 6])
        ys = ez+(5.3 if yeux == 'un' else 3.6)
        for s, t_ in zip((-1, 1), ta):
            bx('Sourcil', (0, 0, 0), (w*.29, .8, 1.25), FER if face not in (NOI, FER) else LAI, Mx=M@T((s*w*.215, yf-.3, ys))@Matrix.Rotation(rad(s*t_), 4, 'Y'))
        # bouche : anche et mâchoire
        bz = zc-h*.235
        mch = pivot(f'machoire_{i:02d}', P(0, -19.6, bz+1.3), nac, axe=M.to_3x3()@UX); MACHOIRE[i] = mch
        def lame_bouche(nom, pts, ep, y, m): prisme(nom, pts, ep, face_av(M, 0, y, bz), m, dessous=False)
        bx('Fosse', (0, yf+.05, bz-.2), (w*.56, .5, 4.6), 'trou', Mx=M)
        bx('Levre', (0, yf-.3, bz+1.9), (w*.6, 1.0, 1.1), LAI, Mx=M)
        av = set(bpy.data.objects)
        if bouche in ('lames', 'pavillon'):
            for k in range(2): bx('Anche', ((k-.5)*w*.18, yf-.25, bz-.2), (w*.07, .5, 3.4), POL if k != i % 3 else CUI, Mx=M)
        elif bouche == 'peigne':
            for k in range(6): bx('Dent_peigne', ((k-2.5)*w*.085, yf-.25, bz+.5-.1*k), (.6, .45, 2.2+.2*k), LAI, Mx=M)
        av = set(bpy.data.objects)
        lame_bouche('Machoire', [(-w*.33, -1.2), (-w*.2, -4.0 if bouche == 'machoire' else -3.2), (w*.2, -4.0 if bouche == 'machoire' else -3.2), (w*.33, -1.2), (w*.3, -.4), (w*.22, -1.7), (-w*.22, -1.7), (-w*.3, -.4)], 1.3, yf-.45, face if bouche != 'machoire' else LAI)
        if mch: [disque('Gond_machoire', P(s*w*.34, yf-.4, bz-.8), av_, .95, 1.2, ACI, 6) for s in (-1, 1)]
        if bouche == 'machoire':
            for k in range(3): bx('Ergot', ((k-1)*w*.13, yf-.45, bz-1.9), (.8, .9, 1.0), POL, Mx=M)
        if mch: attacher(set(bpy.data.objects)-av, mch)
        if bouche == 'pavillon':
            tour('Pavillon', [(1.0, -.2), (1.1, 1.6), (1.8, 2.8), (3.1, 3.6), (2.7, 3.6), (1.4, 2.6), (.7, .6)], repere(P(w*.22, yf+.1, bz+.2), M.to_3x3()@V3((.45, -1, -.1))), LAI if mat != LAI else CUI, 9)
        # matricule au front
        zf = zc+h*.39
        bx('Plaque_front', (0, yf-.1, zf), (w*.5, .5, 2.9), LAI if face != LAI else LAM, Mx=M)
        for s in (-1, 1): rivets([P(s*w*.215, yf-.3, zf)], [av_], .38, ACI)
        chiffres(['4117', '0386', '2051', '7730', '1188', '0904', '5263', '3310', '1187', '6602', '0417', '8125'][i % 12] if i < 12 else str(1000+(i*373) % 8999), base3(P(0, yf-.35, zf), M.to_3x3()@UX, av_), 1.9)
        # histoire de chaque crâne
        k = (i*7+2) % 8
        if i in (0, 1, 23): k = -1
        if k == 0:                                                   # plaque rapportée au sommet, boulonnée
            bx('Greffe', (-2.5, -11, zc+h*.5-.1), (8, 9, 1.1), TOL if mat != TOL else CUI, .25, Mx=M@Matrix.Rotation(0, 4, 'Y'))
            for sx, sy in ((-5.5, -14), (.5, -14), (-5.5, -8), (.5, -8)): vis(P(sx, sy, zc+h*.5+.45), M.to_3x3()@UZ, .5, LAI)
        elif k == 1:                                                 # cheminée de souffle
            barre('Event', P(3, -11, zh-1.5), P(3.6, -11, zh+4.2), 1.3, CUI if mat != CUI else FER, n=8); disque('Chapeau', P(3.6, -11, zh+4.3), M.to_3x3()@UZ, 2.0, .7, LAI, 8)
        elif k == 2:                                                 # ouïes latérales
            for s in (-1, 1):
                disque('Pavillon_ouie', P(s*(w/2+.4), -12, zc), M.to_3x3()@UX, 3.4, 1.6, LAI if mat != LAI else BRO, 12)
                for dz in (-1.2, 0, 1.2): bx('Ouie', (s*(w/2+1.2), -12, zc+dz), (.3, 3.8, .45), 'trou', Mx=M)
        elif k == 3:                                                 # crête à rivets
            prisme('Crete', [(-7, -1.2), (7, -1.2), (5.5, 1.4), (2, 2.6), (-4, 2.0)], .9, M@base3((0, -11.5, zh+.5), UY, UX), BRO if mat != BRO else FER)
            rivets([P(.5, -11.5+d, zh+.9) for d in (-3.5, -.5, 2.5)], [M.to_3x3()@UX]*3, .5, LAI)
        elif k == 4:                                                 # cerclage rivé
            loft('Cerclage', [[P(x*1.06, y, zc+z*1.06) for x, z in ovale(w, h, p)] for y in (-11.6, -9.6)], FER if mat != NOI else LAI, 30.)
            rivets([P(x*1.065, -10.6, zc+z*1.065) for x, z in ovale(w, h, p)[1:6]], [M.to_3x3()@V3((x, 0, z)).normalized() for x, z in ovale(w, h, p)[1:6]], .5, LAI)
        elif k == 5:                                                 # graisseurs de tempe
            for s in (-1, 1): graisseur(P(s*(w/2-.3), -14, zc+h*.18), M.to_3x3()@V3((s, 0, .5)), .9)
        elif k == 6:                                                 # joue refaite d'une autre teinte
            prisme('Rustine', [(-3.4, -2.6), (3.0, -3.0), (3.4, 2.4), (-2.8, 2.8)], .5, face_av(M, w*.28, -21.45, zc-h*.08), ROU if face != ROU else VER)
            for dx, dz in ((-2.3, -1.8), (2.3, 1.7), (2.1, -2.1), (-2, 1.9)): vis(P(w*.28+dx, -21.8, zc-h*.08+dz), av_, .38, ACI)
        else:                                                        # anneau de levage
            tuyau('Anneau_levage', [P(2.4*math.cos(t), -12, zh-1.1+2.6*math.sin(t)) for t in np.linspace(0, math.pi, 7)], .55, ACI, lisse=False, n=4)
        # volet de tôle en visière : levé en service, il claque sur la face (vote et peur)
        zg = zh+.7; vh = h*.93; vm = ['tole', 'zinc', 'tole_rouillee', 'fer_blanc', 'peinture_noire', VER, 'tole', ROU][(i*5) % 8]
        for sx in (-1, 1): bx('Patte_gond', (sx*w*.27, -20.9, zg-.9), (1.6, 5.6, 1.6), ACI, Mx=M)
        axe_('Gond', P(-w*.36, -23.7, zg), P(w*.36, -23.7, zg), .6, ACI, 4)
        vol = pivot(f'volet_{i:02d}', P(0, -23.7, zg), nac, axe=M.to_3x3()@UX); leve = 86+(i*11) % 10; VOLET.append((vol, leve))
        av = set(bpy.data.objects)
        Mv = M@T((0, -23.7, zg))@Matrix.Rotation(rad(-leve), 4, 'X')@T((0, 23.7, -zg))
        prisme('Volet', [(-w*.47, 0), (-w*.47, -vh+3), (-w*.3, -vh), (w*.3, -vh), (w*.47, -vh+3), (w*.47, 0)], .6, Mv@base3((0, -23.9, zg), UX, -UY), vm)
        bx('Penture', (w*.27*(1 if i % 2 else -1), -24.35, zg-vh*.45), (1.3, .35, vh*.8), FER, Mx=Mv)
        bx('Bouton_volet', (0, -24.6, zg-vh+2), (3.0, 1.0, 1.2), LAI, Mx=Mv)
        attacher(set(bpy.data.objects)-av, vol)
    return M, nac, w, h, zc

INFO = [tete(i) for i in range(24)]

# ---------------- les trois individus
M, nac, w, h, zc = INFO[0]                                           # la Somme : compteur de dette à tambours
with pris(nac):
    bx('Chasse_compte', (0, -13, zc+h/2+1.6), (13, 7, 4.6), LAI, .5, Mx=M)
    for k, c in enumerate('0417'):
        x = (k-1.5)*2.8; bx('Tambour', (x, -16.45, zc+h/2+1.7), (2.3, .5, 3.0), EMA, Mx=M); chiffres(c, base3(M@V3((x, -16.69, zc+h/2+1.7)), M.to_3x3()@UX, M.to_3x3()@V3((0, -1, 0))), 2.3)
    for s in (-1, 1): disque('Molette', M@V3((s*7, -13, zc+h/2+1.6)), M.to_3x3()@UX, 2.0, 1.4, BRO, 10)
M, nac, w, h, zc = INFO[1]                                           # Jalon : cliquet à lever sous la nacelle
with pris(nac):
    disque('Rochet', M@V3((6, -4, -24.2)), M.to_3x3()@V3((0, -1, 0)), 2.0, 1.2, ACI, 8)
    bx('Chape_cliquet', (6, -4, -22.9), (2, 2.6, 2.6), LAI, Mx=M)
    barre('Levier_cliquet', M@V3((6, -5, -24.4)), M@V3((-5, -23.4, -25.2)), .6, ACI, n=6); disque('Pomme', M@V3((-5.4, -23.9, -25.2)), M.to_3x3()@V3((-.4, -1, 0)), 1.6, 2.4, ROU, 10)
    mot('JALON', base3(M@V3((0, -22.0, -21.6)), M.to_3x3()@UX, M.to_3x3()@V3((0, -1, 0))), 1.9)
M, nac, w, h, zc = INFO[23]                                          # Lacune : couvercle manquant, cylindre à picots à nu
with pris(nac):
    bx('Fenetre_noire', (3.2, -12, zc+h/2-1.0), (8.5, 10, 1.6), 'trou', .3, Mx=M)
    barre('Cylindre', M@V3((-.6, -12, zc+h/2+.6)), M@V3((7, -12, zc+h/2+.6)), 2.4, LAI, n=12)
    for k in range(16):
        t = k*2.4; x = .2+k*.4; bx('Picot', (x, -12+2.5*math.cos(t), zc+h/2+.6+2.5*math.sin(t)), (.45, .45, .45), POL, Mx=M)
    for x in (-1, 7.4): bx('Palier_cyl', (x, -12, zc+h/2-.2), (1, 3, 3.6), ACI, .2, Mx=M)
    prisme('Bosse_couture', [(-.5, -5), (.5, -5), (1.3, -1), (-.2, 1), (.9, 5), (-.3, 5), (-1.2, 1), (.3, -1)], .4, face_av(M, -5, -21.55, zc), FER)

# ================= sommier à trois lumières, nourri par le moyeu creux
RS = 108.
arc = lambda r, y, a0, a1, n: [V3((r*math.cos(rad(a)), y, CZ+r*math.sin(rad(a)))) for a in np.linspace(a0, a1, n)]
pts = arc(RS, 1.0, 67.5, 112.5, 14)
balayage('Sommier', pts, [(-2.6, -3.2), (2.6, -3.2), (3.2, -2.4), (3.2, 2.4), (2.6, 3.2), (-2.6, 3.2), (-3.2, 2.4), (-3.2, -2.4)], CUI, haut=UY)
balayage('Joint_toile', arc(RS+3.5, .2, 68, 112, 14), [(-.6, -1.9), (.6, -1.9), (.6, 1.9), (-.6, 1.9)], NOI, haut=UY)
for a in (75, 90, 105):
    u = V3((math.cos(rad(a)), 0, math.sin(rad(a)))); q = V3((0, .2, CZ))+u*(RS+4.2); anneau('Lumiere', q, u, .7, 1.7, 1.2, LAI, 10); disque('Trou_lumiere', q+u*.1, u, .75, .9, 'trou', 8)
for a in (68.5, 90, 111.5):
    u = V3((math.cos(rad(a)), 0, math.sin(rad(a)))); q = V3((0, -2.2, CZ))+u*RS
    for r_ in (-1.8, 1.8): vis(q+u*r_, -UY, .65, LAI)
# nez fixe et porte-vent
barre('Fusee_fixe', (0, -5, CZ), (0, 62, CZ), 2.9, ACI, n=12)
tour('Nez', [(0, -1), (6.5, -1), (7.5, 0), (7.5, 4), (5, 5.5), (5, 6.6), (0, 6.6)], repere((0, -5.2, CZ), UY), LAI, 20); couronne_vis(repere((0, -6.3, CZ), -UY), 5.4, 6, .6, 0, ACI)
tuyau('Porte_vent', coudes([(0, -4.4, CZ), (0, -4.4, CZ+24), (0, 1.0, CZ+36), (0, 1.0, CZ+RS-2)], 6), 2.3, CUI, lisse=False, n=8)
for z_ in (CZ+12, CZ+52, CZ+86): anneau('Frette_pv', (0, -4.4 if z_ < CZ+20 else 1.0, z_), UZ, 2.0, 3.1, 2.0, LAI, 10)
bx('Boite_vent', (0, 1, CZ+RS-6), (11, 6.4, 7), CUI, 1.0)
cadran(repere((-11.6, -5.6, CZ+2), -UY), 6.2, 2, 1.4, .9, 20, (.05, 2.3))
anneau('Raccord_pv', (0, 1.0, CZ+66), UZ, 2.0, 3.4, 3.0, BRO, 8)
plaque_id((0, -6.5, CZ-12), -UY, [('LA ROUE', 2.8)], 17, 8)
bx('Attache_plaque', (0, -4.6, CZ-7.6), (3, 4, 2.4), ACI, .3)

# ================= bâtis de fonte, scellés à la voûte
for y in (31., 58.):
    for s in (-1, 1):
        a, b = V3((s*92, y, 9)), V3((s*5, y, CZ-4)); d = b-a; Mj = base3(a, d, -UY); L = d.length
        trous = []
        for k in range(5): x0 = 16+k*(L-34)/5; x1 = x0+(L-34)/5-7; trous.append([(x0, -3.6), (x1, -3.2), (x1, 3.2), (x0, 3.6)])
        plaque('Jambe_bati', [[(-2, -9), (L, -6), (L+4, 0), (L, 6), (-2, 9)]]+trous, 4.2, Mj, FON, .5)
        bx('Patin', (s*93, y, 4), (30, 13, 8), FON, .6)
        for dx in (-10, 10): vis((s*93+dx, y, 8.1), UZ, 1.5, ACI)
    zt = 62.; xt = 92-(zt-3)/(CZ-7)*87
    bx('Entretoise', (0, y, zt), (2*xt+6, 3.2, 7), FON, .5); rivets_ligne((-xt, y-1.7, zt), (xt, y-1.7, zt), -UY, 14, .8, ACI)
    tour('Palier', [(3, -5), (9, -5), (11, -3.5), (11, 3.5), (9, 5), (3, 5)], repere((0, y, CZ), UY), FON, 18)
    anneau('Coussinet', (0, y-5.2, CZ), -UY, 2.9, 5.4, 1.4, BRO, 14); couronne_vis(repere((0, y-5.0, CZ), -UY), 8, 4, 1.1, 0, ACI, a0=.78); graisseur((0, y, CZ+10.8), UZ, 1.5)
    bx('Poteau_voute', (0, y, (CZ+9+343)/2), (7, 5.5, 343-CZ-9), FON, .8)
    disque('Scellement', (0, y, 343.5), UZ, 11, 3, FON, 16); couronne_vis(repere((0, y, 342), -UZ), 8, 6, 1.2, 0, ACI)
    for s in (-1, 1): barre('Contrefiche', (s*46, y, CZ*.56), (s*4, y, CZ+46), 2.0, FER, n=8)
    bx('Lien_contrefiche', (0, y, CZ+44), (11, 4, 9), FON, .6)
    for s in (-1, 1):
        m_ = V3((s*46, y, CZ*.56)); xb = 92-(m_.z-3)/(CZ-7)*87; barre('Pied_contrefiche', m_, (s*xb, y, m_.z), 2.2, FER, n=8)
bx('Poutre_haute', (76, 44.5, 330), (162, 8, 9), FON, .7)
disque('Calotte', (-40, -26, 327), UZ, 2.0, 1.6, BRO, 8)
bx('Traverse_voute', (0, 44.5, 330), (12, 27, 7), FON, .6)
rivets_ligne((6, 40.4, 330), (154, 40.4, 330), -UY, 10, .8, ACI)
barre('Jambe_de_force', (68, 44.5, 326), (4, 44.5, 275), 1.8, FER, n=8)

for s_ in (-1, 1):
    bx('Massif_brique', (s_*86, 44.5, 2.0), (50, 46, 4.0), 'brique')
    bx('Semelle_massif', (s_*86, 44.5, 4.2), (44, 40, 1.0), FER)
bx('Longrine', (0, 44.5, 1.6), (130, 6, 3.2), FER, .4)
# tôle de service du gardien : seau, burette et tréteau posent dessus, une traverse la tient aux massifs
bx('Tole_service', (1, -17, .6), (86, 24, 1.2), 'tole_rouillee'); bx('Traverse_service', (0, 18, 1.0), (7, 50, 2.0), FER)
rivets([V3((x, y, 1.2)) for x in (-39, -20, 16, 41) for y in (-27, -7)], [UZ]*8, .7, ACI)
bx('Lisse_manivelle', (140, 40, 1.2), (30, 9, 2.4), FER, .3); bx('Lisse_guides', (150, 49.5, 1.2), (48, 7, 2.4), FER, .3)

# ================= train de remontage et échappement (entre les bâtis)
def ang(Mx, d): v = Mx.to_3x3().inverted()@V3(d); return math.atan2(v.y, v.x)
W0 = -1/600.
G0 = repere((0, 22, CZ), UY); roue('Grande_roue_96', .8, 96, 2.4, G0, LAI, W0, bras=6, trou=3.2, moyeu=9, k=2)
couronne_vis(repere((0, 20.6, CZ), -UY), 6.2, 6, .8, 0, ACI)
dA = V3((math.cos(rad(-38)), 0, math.sin(rad(-38)))); G1, ph1 = engrener(G0, .8, 96, 16, ang(G0, dA))
wA = -W0*6; roue('Pignon_A16', .8, 16, 3.0, G1@Matrix.Rotation(ph1, 4, 'Z'), ACI, wA, trou=2.2)
A = G1.translation.copy()
# même arbre, plan arrière : menée du tambour et menante de l'échappement
B1 = repere((A.x, 40, A.z), UY)
dD = V3((math.cos(rad(-42)), 0, math.sin(rad(-42))))
roue('Pignon_B16', .8, 16, 2.6, B1, ACI, wA, trou=2.2)
D0, ph2 = engrener(B1, .8, 16, 48, ang(B1, dD)); wD = -wA*16/48; roue('Roue_tambour_48', .8, 48, 2.2, D0@Matrix.Rotation(ph2, 4, 'Z'), LAM, wD, bras=5, trou=2.4, k=2)
D = D0.translation.copy()
B2 = repere((A.x, 47, A.z), UY); roue('Roue_C48', .4, 48, 1.4, B2, LAI, wA, bras=5, trou=2.2, k=2)
dE = V3((math.cos(rad(58)), 0, math.sin(rad(58)))); E0, ph3 = engrener(B2, .4, 48, 14, ang(B2, dE)); wE = -wA*48/14; roue('Pignon_echap_14', .4, 14, 1.8, E0@Matrix.Rotation(ph3, 4, 'Z'), ACI, wE)
E = E0.translation.copy()
for p_, r_ in ((A, 2.2), (D, 2.4), (E, 1.1)):
    barre('Arbre_train', (p_.x, 17, p_.z) if p_ != E else (p_.x, 29, p_.z), (p_.x, 61, p_.z), r_, POL, n=10)
    for y in (31, 58): anneau('Palier_train', (p_.x, y, p_.z), UY, r_*.9, r_+2.4, 6, BRO, 12)
for y in (31, 58):
    for p_, q_ in ((V3((0, y, A.z-10)), A), (A, D), (A, E)):
        u = V3((q_.x-p_.x, 0, q_.z-p_.z)); bielle_ = base3((p_.x, y, p_.z), u, -UY); prisme('Bras_palier', [(-4, -4.6), (u.length, -4.6), (u.length+4.6, 0), (u.length, 4.6), (-4, 4.6)], 2.4, bielle_, FON)
    bx('Semelle_bras', (0, y, A.z-10), (26, 4, 7), FON, .6)
# roue d'échappement à dents couchées, ancre et balancier : un toc toutes les deux secondes
pts = []
for k in range(15):
    a = 2*math.pi*k/15; pts += [(5.6*math.cos(a), 5.6*math.sin(a)), (9.6*math.cos(a+.33), 9.6*math.sin(a+.33)), (8.4*math.cos(a+.38), 8.4*math.sin(a+.38))]
Er = repere((E.x, 33.9, E.z), -UY); roue_e = prisme('Roue_echap', pts, 1.2, Er, LAI, 20.); rotor(roue_e, -wE)
Pa = V3((E.x, 34.6, E.z+13.5))
anc_ = prisme('Ancre_echap', [(x_, y_-3.4) for x_, y_ in ((-10.2, -9), (-7.6, -8.4), (-7.8, -4.4), (-4, -.2), (0, 2.6), (4, -.2), (7.8, -4.4), (7.6, -8.4), (10.2, -9), (10.6, -3), (6, 2.6), (0, 4.6), (-6, 2.6), (-10.6, -3))], 1.3, repere(Pa, -UY), ACI, 25.)
piv_a = oscillant(anc_, rad(7), .25)
av = set(bpy.data.objects)
barre('Tige_balancier', Pa+V3((0, -1.6, 0)), Pa+V3((0, -1.6, -36)), .7, ACI, n=6); disque('Lentille', Pa+V3((0, -1.6, -38)), -UY, 5.2, 2.2, LAI, 16); disque('Ecrou_lentille', Pa+V3((0, -1.6, -44)), UZ, 1.3, 1.6, BRO, 6); barre('Vis_reglage', Pa+V3((0, -1.6, -42)), Pa+V3((0, -1.6, -46)), .5, ACI, n=6)
disque('Axe_ancre_bout', Pa+V3((0, -1.3, 0)), -UY, 1.6, 2.2, BRO, 10)
attacher(set(bpy.data.objects)-av, piv_a)
barre('Axe_ancre', Pa, (Pa.x, 58, Pa.z), 1.0, POL, n=8)
bx('Potence_ancre', (Pa.x, 58, (Pa.z+A.z)/2), (4, 2.4, Pa.z-A.z+4), FON, .4)

# ================= tambour, chaîne de la manivelle, câble et poids de 200 kg
tour('Tambour', [(2.4, -4.5), (11.5, -4.5), (11.5, -3.2), (8, -3), (8, 3), (11.5, 3.2), (11.5, 4.5), (2.4, 4.5)], repere((D.x, 49.5, D.z), UY), FON, 20)
for k in (0, 2, 4): anneau('Spire', (D.x, 47.2+k*1.15, D.z), UY, 7.8, 8.7, 1.0, ACI, 20)
MX, MY, MZ = 168., 49.5, 92.
PX = 150.
poulie = (PX-8, 49.5, 312.)
tuyau('Cable_montee', [V3((D.x-6.2, 49.5, D.z+5.6)), V3((poulie[0]-7.6, 49.5, poulie[2]+4.2))], .75, ACI, lisse=False, n=6)
tuyau('Cable_gorge', [V3((poulie[0]+8.6*math.cos(t), 49.5, poulie[2]+8.6*math.sin(t))) for t in np.linspace(rad(151), 0, 10)], .75, ACI, lisse=False, n=6)
tour('Poulie', [(1.5, -2.2), (10.5, -2.2), (10.5, -1.4), (8, -.6), (8, .6), (10.5, 1.4), (10.5, 2.2), (1.5, 2.2)], repere(poulie, UY), FON, 20)
for y in (45.6, 53.4): plaque('Chape_poulie', [capsule(21, 3.4, 4.5)], 1.2, base3((poulie[0], y, poulie[2]), UZ, -UY), FON, .25)
barre('Axe_poulie', (poulie[0], 44.6, poulie[2]), (poulie[0], 54.4, poulie[2]), 1.5, POL, n=8)
bx('Sabot_poulie', (poulie[0], 49.5, 329), (10, 12, 8), FON, .6)
xw = poulie[0]+8.6
barre('Cable_poids', (xw, 49.5, poulie[2]), (xw, 49.5, 190), .75, ACI, n=6)
for k in range(8):
    z = 140+k*5.6; tour('Gueuse', [(0, -2.6), (13.4, -2.6), (14.2, -1.6), (14.2, 1.8), (13, 2.8), (0, 2.8)], repere((xw+(.5 if k % 3 == 1 else -.3 if k % 3 == 2 else 0), 49.5, z), UZ), FON if k != 5 else 'tole_rouillee', 10)
barre('Tringle_poids', (xw, 49.5, 136), (xw, 49.5, 188), 1.4, ACI, n=8); disque('Ecrou_poids', (xw, 49.5, 184), UZ, 3.4, 3, BRO, 6)
tuyau('Etrier_poids', [V3((xw+3.2*math.cos(t), 49.5, 190+3.2*math.sin(t))) for t in np.linspace(-rad(90), rad(270), 11)], .8, ACI, lisse=False, n=6)
plaque_id((xw, 49.5-13.5, 156.8), -UY, [('200 KG', 4.0)], 18, 7.5, mat=LAM)
for s in (-1, 1):
    x = xw+s*19; barre('Guide_poids', (x, 49.5, 4), (x, 49.5, 328), 1.2, FER, n=8); disque('Pied_guide', (x, 49.5, 1.5), UZ, 4.5, 3, FON, 10)
    bx('Coulisseau', (xw+s*16.4, 49.5, 157), (6.4, 4.5, 5), BRO, .5)
# colonne de manivelle
bx('Socle_manivelle', (MX, 36, 3), (36, 44, 6), FON, .8)
for sx in (-13, 13):
    for sy in (-16, 16): vis((MX+sx, 36+sy, 6.1), UZ, 1.4, ACI)
loft('Colonne_manivelle', [[V3((MX+x, 36+y, z)) for x, y in ovale(w_, d_, 4, 12)] for z, w_, d_ in ((5.5, 22, 20), (20, 14, 13), (78, 12, 11), (86, 17, 15), (99, 16, 14))], FON, 40.)
tour('Boite_palier', [(0, -10), (8, -10), (9.5, -8), (9.5, 8), (8, 10), (0, 10)], repere((MX, 38, MZ), UY), FON, 16); couronne_vis(repere((MX, 27.6, MZ), -UY), 6, 4, 1.2, 0, ACI, a0=.78)
barre('Arbre_manivelle', (MX, -14, MZ), (MX, 56, MZ), 2.0, POL, n=10)
Mman = pivot('manivelle', (MX, -12, MZ), None, axe=(0, 1, 0))
with pris(Mman):
    an = rad(35); u = V3((math.cos(an), 0, math.sin(an))); c = V3((MX, -12, MZ)); e = c+u*25
    plaque('Manivelle', [capsule(25, 4.4, 2.8), cercle(12.5, 0, 1.4, 8)], 2.4, base3(c, u, -UY), ACI, .4)
    disque('Moyeu_man', c+V3((0, -1.4, 0)), -UY, 3.4, 2.4, BRO, 8); barre('Soie', e, e+V3((0, -16, 0)), 1.1, ACI, n=8)
    tour('Poignee', [(0, 0), (2.5, 0), (2.9, 2), (2.2, 6.5), (2.9, 11), (2.5, 13), (0, 13)], repere(e+V3((0, -2.6, 0)), -UY), LAI, 12)
# rochet de retenue
pts = []
for k in range(14):
    a = 2*math.pi*k/14; pts += [(7*math.cos(a), 7*math.sin(a)), (9.6*math.cos(a+.08), 9.6*math.sin(a+.08))]
prisme('Rochet_man', pts, 2, repere((MX, 26.5, MZ), UY), ACI, 20.)
plaque('Cliquet', [capsule(11, 2.2, .8)], 1.6, base3((MX-5, 26.4, MZ+14), V3((.45, 0, -1)), -UY), BRO, .25); barre('Axe_cliquet', (MX-5, 24.8, MZ+14), (MX-5, 30, MZ+14), .9, POL, n=6); bx('Oreille_cliquet', (MX-4, 29.5, MZ+9), (5, 3.4, 13), FON, .5)
# chaîne du tambour à la manivelle
r1, r2 = 9.5, 6.5
p1, p2 = V3((D.x, 55, D.z)), V3((MX, 55, MZ))
for p_, r_, z_ in ((p1, r1, 18), (p2, r2, 13)):
    pts = []
    for k in range(z_):
        a = 2*math.pi*k/z_; pts += [((r_-.7)*math.cos(a-.09), (r_-.7)*math.sin(a-.09)), ((r_+1.0)*math.cos(a), (r_+1.0)*math.sin(a)), ((r_-.7)*math.cos(a+.09), (r_-.7)*math.sin(a+.09))]
    prisme('Pignon_chaine', pts, 1.4, repere(p_, UY), ACI, 20.)
    disque('Moyeu_pc', p_+V3((0, 1.4, 0)), UY, 3.2, 1.8, BRO, 8)
u = (p2-p1).normalized(); nrm = V3((-u.z, 0, u.x))
if nrm.z < 0: nrm = -nrm
a0 = math.atan2(nrm.z, nrm.x); tr = []
th = math.atan2(u.z, u.x)
tr += [p1+V3((r1*math.cos(t), 0, r1*math.sin(t))) for t in np.linspace(th+rad(90), th+rad(270), 9)]
tr += [p2+V3((r2*math.cos(t), 0, r2*math.sin(t))) for t in np.linspace(th-rad(90), th+rad(90), 7)]
tr += [tr[0]]
L = [(b-a).length for a, b in zip(tr, tr[1:])]; cum = np.r_[0, np.cumsum(L)]; n = int(cum[-1]/3.8)
q = [V3(tuple(np.interp(s, cum, [p[k] for p in tr]) for k in range(3))) for s in np.linspace(0, cum[-1], n+1)]
for k in range(n):
    a, b = q[k], q[k+1]; d = b-a
    bx('Maillon', (d.length/2, 0, 0), (d.length+.5, .5 if k % 2 else 1.6, 1.3), ACI if k % 2 else FER, Mx=base3(a, d, UY)) 

# ================= soufflet à pédale, réservoir et arrivée d'air au moyeu
BX, BY = -156., -6.
bx('Sommier_soufflet', (BX, BY, 5), (42, 50, 10), FON, 1.0)
for sx in (-17, 17):
    for sy in (-20, 20): vis((BX+sx, BY+sy, 10.1), UZ, 1.3, ACI)
SOU = pivot('soufflet', (BX, BY+23, 14), None, axe=(1, 0, 0))
def pli(y_av, z_top, k, n=7):
    t = k/n; z = 10+(z_top-10)*t; s = 1.0 if k % 2 == 0 else .84
    return [V3((BX+x*17*s, BY+y*22*s, z if y < 0 else 10+(z_top-10)*t*.28)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
# chaque pli a sa charnière : il s'écrase avec le plateau au lieu d'être traversé
PLIS = []
for k in range(7):
    pv = SOU if k == 6 else pivot(f'pli_{k}', (BX, BY+23, 14), None, axe=(1, 0, 0))
    if k < 6: PLIS.append((pv, (k+1)/7))
    with pris(pv):
        bas, haut = pli(0, 38, k), pli(0, 38, k+1)
        loft('Pli_amiante', [[v-V3((0, 0, .5)) for v in bas], haut], NOI if k % 2 else 'tole_rouillee', 15.)
        if k in (1, 3, 5):
            for a, b in zip(haut, haut[1:]+haut[:1]): axe_('Cerce', a, b, .7, LAI, 4)
def plan_haut(y): return 10+28*(1-(y-(BY-22))/44*.72)
av_s = set(bpy.data.objects)
p_av, p_ar = V3((BX, BY-24, 39)), V3((BX, BY+24, 18.5)); d = p_ar-p_av
bx('Plateau_soufflet', (d.length/2, 0, 0), (d.length+4, 37, 2.6), 'tole', .5, Mx=base3(p_av, d, UZ))
bx('Semelle_pedale', (13, 0, 2.2), (22, 26, 2), LAI, .4, Mx=base3(p_av, d, UZ))
for k in range(4): bx('Strie', (6+k*4.6, 0, 3.4), (1.2, 22, .7), BRO, Mx=base3(p_av, d, UZ))
attacher(set(bpy.data.objects)-av_s, SOU)                          # le plateau et la pédale s'enfoncent
for s in (-1, 1):
    bx('Joue_charniere', (BX+s*19.5, BY+23, 14), (2.4, 7, 12), FON, .4); disque('Axe_charniere', (BX+s*20.6, BY+23, 17.5), UX, 2.2, 1.6, BRO, 8)
ressort((BX-20, BY-21, 10), (BX-20, BY-21, 36), 2.2, .45, 7, ACI); bx('Patte_ressort', (BX-19, BY-21, 36.5), (4.4, 3, 1.6), ACI, .2)
# réservoir d'air avec manomètre et soupape
RX, RY = -156., 38.
tour('Reservoir', [(0, 0), (13, 0), (15, 4), (15, 62), (13, 67), (4, 69), (0, 69)], repere((RX, RY, 10), UZ), CUI, 20)
disque('Pied_res', (RX, RY, 5), UZ, 17, 10, FON, 14)
for z in (24, 62): anneau('Cercle_res', (RX, RY, z), UZ, 14.6, 16, 3.4, LAM, 20)
rivets([V3((RX+16*math.cos(t), RY+16*math.sin(t), 24)) for t in np.linspace(3.4, 6.0, 7)], [V3((math.cos(t), math.sin(t), 0)) for t in np.linspace(3.4, 6.0, 7)], .8, ACI)
cadran(repere((RX, RY-14.7, 50), -UY), 7, 3, 2.2, 1.1, 20, (.07, .9))
barre('Col_soupape', (RX, RY, 78), (RX, RY, 86), 2.2, LAI, n=8); disque('Clapet_soupape', (RX, RY, 86.5), UZ, 3.6, 2, BRO, 10); barre('Levier_soupape', (RX-1, RY, 88), (RX+14, RY, 90), .7, ACI, n=6); disque('Contrepoids_s', (RX+14, RY, 90), UY, 3, 3, FON, 10)
flexible([(BX, BY+20, 16), (BX-3, BY+34, 15), (RX, RY-13, 18)], 2.6, FER, pas=5.5)
conduite([(RX+13, RY, 58), (RX+32, RY, 62), (-86, 62, 70), (-40, 68, 130), (0, 66, CZ-6), (0, 60, CZ)], 2.2, CUI)
for p_ in ((-40, 68, 130),): bride(p_, (.55, -.03, .8), 2.2, FON, 6)
robinet((RX+24, RY, 60.4), (1, 0, .22), -UY, 1.8)
disque('Collet_fusee', (0, 61, CZ), UY, 4.6, 4, LAI, 12)
bx('Console_conduite', (-40, 63.5, 130), (6, 11, 5), FON, .5); barre('Tirant_conduite', (-40, 58, 130), (-22, 58, 118), 1.4, FER, n=6)

# ================= chaufferette de gravure, sous la nacelle du bas
bx('Chauffe_boite', (0, -12, 16), (12, 8, 6), FON, .6)
bx('Chauffe_gueule', (0, -16.1, 16), (8, .5, 2.6), 'braise', .1)['intensite'] = .8
for x in (-2.4, 0, 2.4): bx('Chauffe_barreau', (x, -16.4, 16), (.6, .5, 3.4), FON, .1)
for x in (-4, 0, 4): bx('Chauffe_grille', (x, -12, 19.2), (1.4, 7, .8), 'braise' if x == 0 else FER, .15)
barre('Tige_chauffe', (0, -12, 19), (0, -12, 25), .8, CUI, n=8); disque('Plot_chauffe', (0, -12, 25.3), UZ, 3, .9, CUI, 12)
cadran(repere((11, -16, 17), -UY), 4, 80, 60, 50, 16, (.02, .7)); axe_('Sonde', (5, -13, 17), (11, -17.6, 17), .5, CUI, 5)
tuyau('Anse', [V3(p) for p in ((-6, -14, 17), (-12, -20, 17), (-12, -26, 19))], .7, ACI, lisse=False, n=6); disque('Bouton_anse', (-12, -27, 19.3), (0, -1, .2), 1.6, 2.6, POR, 8)
bx('Treteau', (0, -10, 12), (18, 14, 2.4), FER, .3)
for x in (-7, 7):
    for y in (-15, -5): barre('Pied_treteau', (x*1.3, y, 0), (x, y, 12), .9, FER, n=6)
vapeur((0, -12, 21), (0, 0, 1), .3, .06, .4, genre='braises'); vapeur((0, -12, 23), (0, 0, 1), .25, .1, .5, genre='chaleur')
# seau de charbon (1,5 th)
tour('Seau', [(0, 0), (9, 0), (11.5, 20), (12, 21), (11, 21), (9, 4), (0, 4)], repere((36, -20, 0), UZ), ZIN, 14)
for k in range(9):
    a = k*2.4; r = 2+k*.8; bx('Charbon', (36+r*math.cos(a), -20+r*math.sin(a), 18.2+(k % 3)*.9), (5.5-k*.2, 5, 4), NOI)
bx('Lit_charbon', (36, -20, 16), (16, 16, 4), NOI, 1.5)
tuyau('Anse_seau', [V3((36+11.6*math.cos(t), -20-4*math.sin(t), 20+12*math.sin(t))) for t in np.linspace(0, math.pi, 9)], .5, FER, lisse=False, n=5)
# burette et coupelle du gardien
tour('Burette', [(0, 0), (5, 0), (5.5, 2), (5, 9), (2, 12), (1.2, 14), (0, 14)], repere((-34, -18, 0), UZ), LAI, 12); barre('Bec', (-34, -18, 13), (-44, -24, 20), .45, LAI, n=6)

# ================= lanterne au-dessus des têtes
tuyau('Potence_lampe', [V3(p) for p in ((-2, 30, 336), (-24, 24, 346), (-38, -2, 346), (-40, -26, 338))], 1.5, FER, lisse=True, n=5)
barre('Chainette', (-40, -26, 338), (-40, -26, 326), .45, ACI, n=5)
tour('Reflecteur', [(1.4, 0), (4, -1.2), (11, -7), (11.8, -8), (10.4, -7.6), (3.6, -2.2), (1.2, -1.4)], repere((-40, -26, 327), UZ), VER, 18)
disque('Douille', (-40, -26, 323.6), UZ, 1.9, 1.4, LAI, 6)
lampe_ampoule((-40, -26, 326), (0, .25, -1), 2.6, False, puissance=140, portee=7)
lampe((0, -18, 24), 26, (1.0, .42, .12), 2.5)

for o in bpy.data.objects:                                        # les traits des cadrans mordent l'émail
    if o.name.startswith('Graduation'):
        rs = [math.hypot(v.co.x, v.co.y) for v in o.data.vertices]; mi = (min(rs)+max(rs))/2; z0 = o.data.vertices[0].co.z
        for v, q in zip(o.data.vertices, rs): v.co.z = z0-.045 if q < mi else z0+.02

# ================= ancres
for i in (0, 1, 23):
    M, nac = INFO[i][0], INFO[i][1]; ancre('regard', M@V3((0, -22, -4)), M.to_3x3()@V3((0, -1, 0)), parent=nac)
ancre('interaction', (MX, -30, MZ), (0, -1, 0), action='remonter le poids (42 tours)')
ancre('interaction', (BX, BY-24, 40), (0, -1, 0), action='pomper le soufflet')
ancre('interaction', (0, -90, 100), (0, -1, 0), action='consulter la Roue')
ancre('interaction', (0, -30, 19), (0, -1, 0), action='chauffer une nacelle')
ancre('poste', (MX, -60, 0), (0, 1, 0), metier='gardien Souffleur')
ancre('poste', (BX, -62, 0), (0, 1, 0), metier='souffleur à la pédale')
ancre('file', (-60, -110, 0), (0, 1, 0), rang=0)

# ================= cycles
def bosse(t, a, b): return math.sin(math.pi*(t-a)/(b-a))**2 if a < t < b else 0.
def toc(t, duree):
    """échappement : un choc toutes les deux secondes, recul amorti. Rend (angle roue, balancement)"""
    u = (t*duree/2) % 1.
    k = math.exp(-u*7)*math.sin(u*26) if u < .96 else 0.
    return .28*k, k
def poser(t, delta, balance, volets, bouches, sway=None):
    tourner(ROUE, y=-delta)
    for i, nac in enumerate(NAC):
        sw = balance*math.cos(i*.9)*.9+(sway(i) if sway else 0)
        tourner(nac, y=delta+sw)
    for i, (vol, leve) in enumerate(VOLET):
        tourner(vol, z=leve*volets(i))
    for i, m in MACHOIRE.items(): tourner(m, z=-40*bouches(i))
def syllabes(u, motif):
    return max([0.]+[amp*bosse(u, a, a+d) for a, d, amp in motif])
CHANT = [(0.00, .055, 1.), (.07, .04, .55), (.12, .09, .9), (.25, .04, .5), (.30, .045, .7), (.37, .12, 1.), (.53, .03, .4)]
RUMEUR = [(.10, .03, .35), (.15, .02, .2), (.19, .03, .3), (.64, .03, .3), (.69, .025, .25)]
def p_repos(t):
    d, k = toc(t, 6)
    poser(t, d, k, lambda i: .45*bosse(t, .3, .62) if i == 9 else .45*bosse(t, .38, .7) if i == 10 else 0., lambda i: syllabes(t, RUMEUR) if i == 1 else syllabes((t-.3) % 1, RUMEUR) if i == 22 else .8*syllabes((t-i*.137) % 1, RUMEUR) if i % 5 == 2 else 0.)
def p_parle(t):
    d, k = toc(t, 12)
    voix = {1: 0., 0: 1/6, 23: 1/3}                                  # canon à trois voix, de gauche à droite
    b = lambda i: syllabes((t-voix[i]) % 1, CHANT) if i in voix else .3*syllabes((t-.55) % 1, RUMEUR) if i == 2 else 0.
    poser(t, d, k, lambda i: 0., b, sway=lambda i: 7*b(i)+2*b(i)*math.sin(2*math.pi*(t*9+i*.3)) if i in voix else 0.)
def p_froid(t):
    d, k = toc(t, 8)
    poser(t, d*.4, k*.3, lambda i: .55+.06*onde(t, 1, i*.07), lambda i: .1*max(0, onde(t, 11, i*.31))*bosse((t+i*.13) % 1, .2, .7), sway=lambda i: .5*onde(t, 1, i/24))
def p_peur(t):
    d, k = toc(t, 6)
    def v(i):
        r = min(i, 24-i)/12                                          # les volets claquent du haut vers le bas
        a = .04+r*.2; b = .80+r*.08
        return lisse01(a, a+.045, t)*(1-lisse01(b, b+.1, t))
    poser(t, d, k, v, lambda i: .8*bosse(t, 0., .09) if i in (0, 23) else 0., sway=lambda i: 2.2*math.exp(-max(0, t-.1-min(i, 24-i)/60)*14)*math.sin(40*t) if .1+min(i, 24-i)/60 < t < .9 else 0.)
def p_travail(t):
    s = t*24/2; n = min(int(s), 11); u = s-int(s) if s < 12 else 1.
    d = 1.25*(n+float(lisse01(0, .35, u)))+(.18*math.exp(-(u-.35)*9)*math.sin((u-.35)*30) if .35 < u < .9 else 0)
    if t >= 1: d = 15.
    def b(i):
        if i == 0: return syllabes(t*1.6 % 1, CHANT)*(1-lisse01(.56, .6, t))          # s'étrangle au bord de la rampe
        if i == 23: return syllabes((t-.55)*2 % 1, CHANT)*lisse01(.55, .6, t)         # la suivante finit la phrase
        if i == 22: return .9*bosse(t, .9, .96)
        return 0.
    poser(t, d, 0, lambda i: 0., b, sway=lambda i: .7*math.sin(2*math.pi*s)*math.exp(-u*4)*math.cos(i))
    tourner(Mman, z=-360*3*t)
def fige(f):
    def g(t):
        tourner(Mman); f(t)
    return g
def souffle(f, coups):
    def g(t):
        f(t); a = 8*(.5-.5*math.cos(2*math.pi*coups*t))
        tourner(SOU, z=a)
        for pv, q in PLIS: tourner(pv, z=a*q)
    return g
def p_parle_(t): souffle(p_parle, 4)(t)
cycle('repos', 6, fige(souffle(p_repos, 1)))
cycle('parle', 8, fige(p_parle_))
cycle('peur', 6, fige(souffle(p_peur, 0)))
cycle('froid', 8, fige(souffle(p_froid, 1)))
cycle('travail', 24, souffle(p_travail, 10), boucle=False)
exporter(dict(titre='Le Chœur des têtes', espece='BES-CHI-CHOEUR', metier='témoins : vingt-quatre mémoires sur une roue',
              resume='Vingt-quatre têtes sans corps pendues à une roue qui les remonte et les amène une à une devant l’arrivée d’air.',
              fiche='docs/bestiaire/greffes-et-chimeres/le-choeur-des-tetes.md'))
