"""Demi-corps, un Posé (BES-CHI-DEMI). Cotes en cm, avant vers -Y, sa droite = x négatif.
Forme : un torse droit sur un chariot bas, deux bras démesurés aux coudes écartés, poings ferrés au sol, petite tête à visière de guichet.
Asymétrie : sa main gauche porte, sa main droite se tend ; avant-bras droit d'un autre corps (cuivre), loupe d'ajusteur à droite, échappements d'un seul côté.
Énergie : accumulateur à 80 bar au dos, caisse de batterie sur l'embase, barillet en poitrine qu'un voisin remonte par le carré du dos ; cheminée de cuve à l'arrière.
Geste : il se pousse poing après poing, et tourne la clé d'un voisin contre une burette."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('demi_corps', 'creature', tol=.08)
import meca
rad = math.radians; T4 = lambda *p: Matrix.Translation(p if len(p) == 3 else p[0]); upd = lambda: bpy.context.view_layer.update()
LAI, LAM, CUI, FER, BLE, ROU = 'laiton', 'laiton_mat', 'cuivre', 'fer_noir', 'peinture_bleue', 'peinture_rouge'

def solide(nom, V, F, mat, lisse=45.):
    V = np.array([tuple(v) for v in V]); s = sum(float(np.dot(V[f[0]], np.cross(V[f[i]], V[f[i+1]]))) for f in F for i in range(1, len(f)-1))
    return maillage(nom, V, [f[::-1] for f in F] if s < 0 else F, mat, lisse=lisse)
def loft(nom, S, mat, lisse=45.):
    n = len(S[0]); F = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(len(S)-1) for j in range(n)]+[list(range(n))[::-1], [(len(S)-1)*n+j for j in range(n)]]; return solide(nom, [p for s in S for p in s], F, mat, lisse)
def bande(nom, pts, w, ep, mat, haut=UZ, ferme=False): return balayage(nom, pts, [(-ep/2,-w/2), (ep/2,-w/2), (ep/2,w/2), (-ep/2,w/2)], mat, haut, ferme)
def flex(pts, r, mat=FER): return flexible(pts, r, mat, pas=r*2.5)
def boule(nom, p, r, mat, n=12): return tour(nom, [(0,-r), (r*.5,-r*.87), (r*.87,-r*.5), (r,0), (r*.87,r*.5), (r*.5,r*.87), (0,r)], repere(p, UZ), mat, n)

# ---- visserie allégée : une pièce par vis, rondelle à six pans
_G = {}
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    r_big = r >= .52; c = (tete, rondelle and r_big)
    if c not in _G:
        V = []; F = []; mi = []
        def rev(prof, k, m, coiffe=True):
            b = len(V); V.extend((q*math.cos(t), q*math.sin(t), z) for q, z in prof for t in np.arange(k)*2*math.pi/k); F.extend([b+i*k+j, b+i*k+(j+1) % k, b+(i+1)*k+(j+1) % k, b+(i+1)*k+j] for i in range(len(prof)-1) for j in range(k)); mi.extend([m]*(len(prof)-1)*k)
            if coiffe: F.append([b+(len(prof)-1)*k+j for j in range(k)]); mi.append(m)
        if rondelle and r_big: rev([(1.6,-.8), (1.45,.3)], 6, 0)
        zb = .1 if (rondelle and r_big) else -1.3
        if tete == 'carree': rev([(1.25,zb), (1.05,1.2)], 4, 1)
        else:
            rev([(1.15,zb), (.8,.85)], 5, 1); q = len(V); V.extend([(-.75,-.14,.9), (.75,-.14,.9), (.75,.14,.9), (-.75,.14,.9)]); F.append([q,q+1,q+2,q+3]); mi.append(2)
        _G[c] = (np.array(V), F, mi)
    V, F, mi = _G[c]; o = maillage('Vis', V*r, F, None, lisse=40.); [o.data.materials.append(M[m]) for m in (FER, mat, 'trou')]; o.data.polygons.foreach_set('material_index', mi); o.matrix_world = repere(p, n, (p[0]*7+p[2]*13) % 3.1); return o
def rivets(P, N, r, mat='bronze', h=.6):
    a = np.arange(5)*1.2566; B = np.array([(0,0,r*h)]+[(.72*r*math.cos(t), .72*r*math.sin(t), r*h*.75) for t in a]+[(1.05*r*math.cos(t), 1.05*r*math.sin(t), -r*.4) for t in a]); F0 = [(0,1+i,1+(i+1) % 5) for i in range(5)]+[(1+i,6+i,6+(i+1) % 5,1+(i+1) % 5) for i in range(5)]; V = []; F = []
    for i, (p, d) in enumerate(zip(P, N)): Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); V.append(B@Q.T+np.array(p)); F += [tuple(i*11+k for k in f) for f in F0]
    return maillage('Rivets', np.concatenate(V), F, mat, lisse=80.) if V else None
def rivets_ligne(a, b, n, pas, r, mat='bronze'): a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [n]*k, r, mat)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    nn = Mx.to_3x3()@UZ; [vis(Mx@V3((R0*math.cos(a0+i*2*np.pi/n), R0*math.sin(a0+i*2*np.pi/n), z)), nn, r, mat, tete) for i in range(n)]
meca.vis = vis; meca.couronne_vis = couronne_vis
def graisseur(p, n, r=.45): F = repere(p, n); return tour('Graisseur', [(r,-.3*r), (r,.5*r), (r*.45,.8*r), (r*.45,1.5*r), (r*.7,2.*r), (0,2.5*r)], F, LAI, 5)
def mot(t, Mx, h): o = texte(t, Mx, h, 'encre', .05); o.data.resolution_u = 1; return o
def tourillon(p, axe, r, L, mat, gr=True):
    p = V3(p); ax = V3(axe).normalized(); h = L/2; F = repere(p, ax)
    tour('Moyeu', [(0,-h), (r*.68,-h), (r,-h+r*.14), (r,-h*.45), (r*.84,-h*.4), (r*.84,h*.4), (r,h*.45), (r,h-r*.14), (r*.68,h), (0,h)], F, mat, 10)
    for s in (1,-1):
        G = repere(p+ax*s*h, ax*s); tour('Axe', [(r*.36,-.1), (r*.34,r*.14), (0,r*.16)], G, 'acier', 8); couronne_vis(G, r*.56, 3, max(.18, r*.09), 0.)
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.82, d, max(.3, r*.12))

# ================================================================ CHARIOT (48 x 40, galets de 10)
ZP = 14.                                             # dessus du plateau
plaque('Plateau', [rectangle(48, 40, 4.5)], 1.4, T4(0, 0, ZP-.7), 'plaque_sol', .15)
cadre = [V3((x, y, ZP-2.3)) for x, y in rectangle(47.2, 39.2, 4.2)]
bande('Cadre', cadre, 2.4, 1.1, FER, UZ, True)
for sx in (-1, 1):
    rivets_ligne((sx*24.15, -15, ZP-2.3), (sx*24.15, 15, ZP-2.3), (sx,0,0), 3.4, .42, LAM)
    boite('Traverse', (sx*13, 0, ZP-2.4), (3, 37, 2.2), FER, .25)
for sy in (-1, 1): rivets_ligne((-19, sy*20.15, ZP-2.3), (19, sy*20.15, ZP-2.3), (0,sy,0), 3.6, .42, LAM)
for i, (x, y) in enumerate([(x, y) for x in (-21, -7, 7, 21) for y in (-17, 17)]): vis((x, y, ZP), UZ, .5, ('acier','laiton')[i % 3 == 0], ('fendue','carree')[i % 2])
# pare-chocs de laiton poli à l'avant, usé
tuyau('Parechoc', coudes([(-22,-19,ZP-2.6), (-22,-23,ZP-2.6), (22,-23,ZP-2.6), (22,-19,ZP-2.6)], 3), .9, LAI, lisse=False)
ROUES = []
def galet(x, y, pivotant):
    c = V3((x, y, 5.)); s = 1 if x > 0 else -1
    R_ = pivot(f'galet_{len(ROUES)}', c, None, (1,0,0), (0,1,0)); ROUES.append(R_)
    with pris(R_):
        F = repere(c, (s,0,0)); tour('Galet', [(1.6,-1.75), (4.5,-1.75), (5.,-1.3), (5.,1.3), (4.5,1.75), (1.6,1.75)], F, 'fonte', 14)
        tour('Flasque', arrondir([(3.4,1.6), (3.4,2.), (2.9,2.05), (2.9,1.6)], .1), F, FER, 14)
        tour('Moyeu', arrondir([(1.9,1.6), (1.9,2.35), (1.1,2.5), (0,2.5)], .12), F, 'bronze', 10)
        for k in range(5): a = k*1.2566; vis(F@V3((2.55*math.cos(a), 2.55*math.sin(a), 1.95)), (s,0,0), .26, 'acier', 'fendue', False)
        vis(F@V3((0,0,2.5)), (s,0,0), .65, LAI)
    # chape
    for d in (-2.45, 2.45): plaque('Chape_galet', [capsule(6.8, 2.6, 1.3)], .55, base3((x+d, y, 10.3), (0,0,-1), (1,0,0)), FER, .1)
    barre('Axe_galet', (x-3.3, y, 5), (x+3.3, y, 5), .55, 'acier_poli')
    boite('Tete_chape', (x, y, 10.9), (6, 5.4, 1.1), FER, .25)
    if pivotant:
        tour('Couronne_billes', arrondir([(3.1,0), (3.3,.4), (3.3,1.2), (2.8,1.5), (0,1.5)], .12), T4(x, y, 11.3), 'bronze', 16); graisseur((x+s*3.3, y, 12.1), (s,0,0), .4)
    else: boite('Semelle_chape', (x, y, 12.15), (6.6, 6, 1.5), FER, .2)
    for a in (-1, 1): vis((x+a*2.2, y-3.0, 11.6), (0,-1,0), .35, 'acier')
for x in (-17, 17): galet(x, -13, True); galet(x, 13, False)
# frein à patin sur le galet arrière droit (levier rouge, poli)
FREIN = pivot('frein', (-25.2, 4, 12.), None, (1,0,0))
with pris(FREIN):
    barre('Levier_frein', (-25.2,4,12), (-26.6,-3,25), .7, FER); boule('Poignee_frein', (-26.8,-3.5,26), 1.7, ROU)
    barre('Tringle_frein', (-25.2,4,12), (-20.5,8,9.5), .55, 'acier'); boite('Patin', (-19.4,9.3,8.6), (4,2.2,4.6), 'fonte', .5)
    tourillon((-25.2,4,12), (1,0,0), 1.4, 2.2, LAM)
boite('Chape_frein', (-24., 4, 12.2), (2.4, 3.2, 2.6), FER, .3)
# râtelier à burettes (les paiements) et clé rangée
def burette(x, y, mat, h=6.5, bec=1):
    z = ZP; F = T4(x, y, z-.1)
    tour('Burette', arrondir([(0,0), (2.5,0), (2.7,.6), (2.5,h*.7), (1.,h), (1.,h+1.2), (.45,h+1.5), (0,h+1.5)], .3), F, mat, 14)
    tuyau('Bec', [(x, y, z+h+1.2), (x+bec*1.2, y-1.2, z+h+3.6), (x+bec*3, y-3.4, z+h+4.6)], .28, mat, n=5)
    tuyau('Anse', [(x, y+2.3, z+h*.7), (x, y+4, z+h*.55), (x, y+3.8, z+2), (x, y+2.4, z+1.5)], .28, FER, n=5)
    tour('Cercle', [(2.62,h*.3), (2.85,h*.3), (2.85,h*.42), (2.62,h*.42)], F, LAI, 14)
burette(17, -15.5, CUI, 6.8, 1); burette(11.2, -16.6, 'fer_blanc', 5.2, -1)
for x0, r_ in ((17, 3.2), (11.2, 3.0)):
    tour('Anneau_ratelier', [(r_-.3,0), (r_,0), (r_,.6), (r_-.3,.6)], T4(x0, -15.8 if x0 > 14 else -16.6, ZP+2.6), FER, 14)
    for a in (.8, 3.9): barre('Patte', (x0+(r_-.15)*math.cos(a), (-15.8 if x0 > 14 else -16.6)+(r_-.15)*math.sin(a), ZP-.2), (x0+(r_-.15)*math.cos(a), (-15.8 if x0 > 14 else -16.6)+(r_-.15)*math.sin(a), ZP+2.9), .3, FER)
# godet de vis de rechange
tour('Godet', arrondir([(0,0), (2.8,0), (3.2,3.4), (3.5,3.6), (3.1,3.7), (2.7,.6), (0,.6)], .1), T4(-17, -15.5, ZP-.1), 'fer_blanc', 14)
for k in range(9): a = k*2.4; barre('Vis_vrac', (-17+1.7*math.cos(a)*(k % 3)/2, -15.5+1.7*math.sin(a)*(k % 3)/2, ZP-.05), (-17+1.9*math.cos(a+.7), -15.5+1.9*math.sin(a+.7), ZP+3.4+(k % 3)*.4), .32, ('acier', LAI, 'bronze')[k % 3], n=5)
# veilleuse du chariot : qu'on ne marche pas sur lui
barre('Pied_veilleuse', (-21, 17, ZP-.2), (-21, 17, ZP+3), .9, FER); lampe_ampoule((-21, 17, ZP+2.6), (0,0,1), 1.9, cage=False, puissance=18, portee=4.)
tour('Douille_veilleuse', [(.9,.9), (1.6,1.1), (1.6,2.2), (.9,2.4)], T4(-21, 17, ZP+3), LAI, 10)

# ================================================================ EMBASE DE REPRISE (disque 38, huit vis, sauterelles)
TORSE = pivot('torse', (0, 2, 19.5))
CY = 2.
tour('Disque_reprise', arrondir([(0,0), (19,0), (19,.6), (17.8,1.0), (0,1.)], .15), T4(0, CY, ZP-.35), 'fer_blanc', 40)
barre('Boulon_pivot', (0, CY, ZP-3), (0, CY, ZP+2), 3.2, FER, n=10)
tour('Couronne_bassin', arrondir([(0,.8), (17,.8), (17,1.6), (15.6,2.2), (15.6,5.6), (16.6,6.1), (16.6,7.3), (0,7.3)], .25), T4(0, CY, ZP), FER, 40)
for i in range(8):
    a = rad(22.5+45*i); vis((19*.93*math.sin(a), CY-19*.93*math.cos(a), ZP+.95), UZ, .75, ('acier', 'acier', LAI, 'acier')[i % 4], 'fendue')
for i in range(14): a = rad(25.7*i+7); rivets([V3((15.65*math.sin(a), CY-15.65*math.cos(a), ZP+3.9))], [V3((math.sin(a), -math.cos(a), 0))], .5, LAM)
# deux obturateurs d'huile, l'un fuit
for sx in (-1, 1):
    p = (sx*11.5, CY-13.2, ZP+1.); tour('Obturateur', arrondir([(1.5,0), (1.5,.7), (.9,.9), (.9,1.7), (.5,1.9), (0,1.9)], .1), T4(p), LAI, 6)
tour('Traine_huile', [(0,0), (1.6,0), (1.3,.12), (0,.16)], T4(12.6, CY-15.4, ZP+.9), 'bitume', 10)
vapeur((12.6, CY-16, ZP+.5), (0,0,-1), .25, .03, .3, genre='goutte', rythme=.3)
# sauterelles à levier : l'embase tient au plateau
for s in (1, -1):
    y = CY+2
    boite('Semelle_saut', (s*21.4, y, ZP+.4), (3.6, 6, 1), FER, .2); [vis((s*21.8, y+d, ZP+.9), UZ, .42, 'acier') for d in (-2, 2)]
    tourillon((s*21, y, ZP+2.6), (0,1,0), 1.1, 4.6, LAM, gr=False)
    barre('Bras_saut', (s*21, y, ZP+2.6), (s*23.6, y, ZP+10.5), .65, FER); boule('Boule_saut', (s*23.8, y, ZP+11), 1.25, ROU if s < 0 else LAI, 10)
    tuyau('Crochet_saut', [(s*21, y-1.6, ZP+3), (s*19, y-1.6, ZP+7.8), (s*16.4, y-1.6, ZP+7.4)], .4, 'acier', lisse=False); tuyau('Crochet_saut', [(s*21, y+1.6, ZP+3), (s*19, y+1.6, ZP+7.8), (s*16.4, y+1.6, ZP+7.4)], .4, 'acier', lisse=False)
    boite('Gache', (s*16.6, y, ZP+7), (1.8, 5.4, 1.8), LAM, .25)
# plaque de saisie au pochoir
Mp = base3((0, CY-17.3, ZP+4.3), (1,0,0), (0,-1,0))
plaque('Plaque_saisie', [rectangle(19, 5.2, .5)], .3, Mp, 'email_blanc', .08)
mot('REPRISE DE MATÉRIEL', Mp@T4(0,.95,.14), 1.55); mot('93 · 2 jambes · 1 120 th', Mp@T4(0,-1.35,.14), 1.2)
for sx in (-1, 1): vis(Mp@V3((sx*8.8, -1.4, .15)), (0,-1,0), .3, 'acier', 'fendue', False)

# ================================================================ TORSE : cuve rivetée
PROF = [(21., 12., 10.5, 2.), (24., 13., 11.2, 2.), (30., 12.2, 10.4, 2.), (38., 13.2, 10.8, 1.8), (48., 16.6, 12.6, 1.4), (58., 18.6, 13.4, 1.6), (65., 17.6, 12.4, 2.2), (69.5, 13.5, 10., 2.6), (72., 7., 6., 2.4)]
def dim(z): return [float(np.interp(z, [p[0] for p in PROF], [p[i] for p in PROF])) for i in (1, 2, 3)]
def surf(a, z, d=0.):
    rx, ry, yc = dim(z); a = rad(a); g = lambda q: math.copysign(abs(q)**(2/2.7), q); return V3(((rx+d)*g(math.sin(a)), yc-(ry+d)*g(math.cos(a)), z))
def norm(a, z): n = (surf(a+1.5, z)-surf(a-1.5, z)).cross(surf(a, z+.6)-surf(a, z-.6)).normalized(); return n if n.dot(surf(a, z)-V3((0, dim(z)[2], z))) > 0 else -n
def ceinture(z, h, mat, d=.35, a0=0., a1=360., n=44, riv=True, rm='bronze'):
    P = [surf(a, z, d) for a in np.linspace(a0, a1, n+1)]; plein = a1-a0 >= 360
    bande('Ceinture', P[:-1] if plein else P, h, .55, mat, UZ, plein)
    if riv: A = np.arange(a0+3, a1-2, 15.); rivets([surf(a, z, d+.28) for a in A], [norm(a, z) for a in A], .48, rm)
with pris(TORSE):
    N = 30; AA = np.linspace(0, 360, N, endpoint=False)
    loft('Cuve', [[surf(a, z) for a in AA] for z in (20.4, 22.5, 24, 27, 30, 34, 38, 43, 48, 53, 58, 62, 65, 67.5, 69.5, 71, 72)], BLE, 50.)
    ceinture(23.2, 2.4, FER, rm=LAM); ceinture(36.5, 1.8, LAM); ceinture(64., 2.0, LAI, rm=LAI)
    for a in (-62, 62, 180):                                                       # coutures verticales
        P = [surf(a, z, .25) for z in np.linspace(37.6, 62.8, 12)]; bande('Couture', P, 1.5, .4, FER, norm(a, 50)); rivets([surf(a, z, .55) for z in np.linspace(39, 61.5, 10)], [norm(a, z) for z in np.linspace(39, 61.5, 10)], .42, 'bronze')
    # rapiéçages : tôle d'un autre corps
    for a0, a1, z0, z1, m in ((96, 140, 41, 53, 'tole'), (-150, -112, 50, 61, 'tole_rouillee'), (20, 52, 25, 34, CUI)):
        loft_ = [[surf(a, z, .08) for a in np.linspace(a0, a1, 9)] for z in np.linspace(z0, z1, 6)]
        V = [p for r in loft_ for p in r]; F = [[i*9+j, i*9+j+1, (i+1)*9+j+1, (i+1)*9+j] for i in range(5) for j in range(8)]; maillage('Rapiece', V, F, m, lisse=50.)
        for a in (a0+3, a1-3):
            for z in (z0+1.3, (z0+z1)/2, z1-1.3): vis(surf(a, z, .1), norm(a, z), .48, ('acier', LAI, 'bronze')[int(a+z) % 3], ('carree', 'fendue')[int(z) % 2])
    # ---- poitrine : boîte du barillet, ouverte, avec son train
    zc = 52.; yf = surf(0, zc).y
    boite('Fond_barillet', (0, yf-.2, zc), (19, 1.4, 17), 'trou', .2)
    cad = [V3((x, yf-2.3, zc+z)) for x, z in rectangle(19.6, 17.6, 4.5)]; bande('Cadre_barillet', cad, 1.9, 1.3, LAI, (0,-1,0), True)
    for i, p in enumerate(cad[::max(1, len(cad)//10)]): vis(p+V3((0,-1,0)), (0,-1,0), .45, ('acier', 'fer_noir')[i % 2], 'fendue')
    for x, z in ((-8.6, -7.6), (8.6, -7.6), (-8.6, 7.6), (8.6, 7.6)): barre('Entretoise', (x, yf, zc+z), (x, yf-2.3, zc+z), .7, LAM)
    A0 = repere((-3.6, yf-2.0, zc+1.), (0,-1,0)); m = .2
    tour('Barillet', arrondir([(0,-1.3), (4.6,-1.3), (4.9,-.9), (4.9,-.35), (0,-.35)], .15), A0, LAM, 28)
    roue('Roue_barillet', m, 40, .45, A0, LAI, .012, TORSE, bras=5)
    A1, p1 = engrener(A0, m, 40, 14, rad(-12))
    roue('Pignon_1', m, 14, .6, A1@Matrix.Rotation(p1, 4, 'Z'), 'acier', -.012*40/14, TORSE)
    roue('Roue_2', m, 30, .4, A1@T4(0,0,.55)@Matrix.Rotation(p1, 4, 'Z'), LAI, -.012*40/14, TORSE, bras=4)
    A2, p2 = engrener(A1@T4(0,0,.55), m, 30, 12, rad(-115), p1)
    roue('Pignon_2', m, 12, .5, A2@Matrix.Rotation(p2, 4, 'Z'), 'acier', .012*40/14*30/12, TORSE)
    for Ax in (A0, A1, A2):
        q = Ax.translation; barre('Arbre', q+V3((0,1.8,0)), q+V3((0,-1.4,0)), .42, 'acier_poli'); vis(q+V3((0,-1.4,0)), (0,-1,0), .42, 'bronze', 'carree')
    bande('Pont', [A0.translation+V3((0,-1.2,0)), A1.translation+V3((0,-1.2,0)), A2.translation+V3((0,-1.2,0))], 1.2, .35, FER, (0,-1,0))
    boite('Glace_cassee', (6.6, yf-2.9, zc+5.2), (5, .25, 4.4), 'verre', .05)
    # ressort spiral visible au centre du barillet
    tuyau('Spiral', [A0@V3(((.5+.11*k)*math.cos(k*.7), (.5+.11*k)*math.sin(k*.7), .55)) for k in range(30)], .12, 'acier', n=4)
    # ---- treuil d'escalier sous le barillet : z 15 et 60, module 1 mm, entraxe 37,5 mm (K-M02)
    yt = surf(0, 34).y-2.6
    W0_ = repere((3.2, yt, 33.), (0,-1,0)); roue('Treuil_60', .1, 60, .8, W0_, LAI, trou=.5, bras=4)
    W1_, q1 = engrener(W0_, .1, 60, 15, rad(180)); roue('Treuil_15', .1, 15, 1.0, W1_@Matrix.Rotation(q1, 4, 'Z'), 'acier')
    tour('Tambour', arrondir([(0,-6), (3.8,-6), (3.8,-5.3), (3.,-5.1), (3.,-1.3), (3.8,-1.1), (3.8,-.5), (0,-.5)], .15), W0_, FER, 20)
    tuyau('Cable_tambour', [W0_@V3((3.18*math.cos(k*.785), 3.18*math.sin(k*.785), -4.7+k*.064)) for k in range(44)], .27, 'acier', lisse=False, n=5)
    for Ax, sx in ((W0_, 1), (W1_, -1)):
        q = Ax.translation; barre('Axe_treuil', q+V3((0,6,0)), q+V3((0,-1.6,0)), .55, 'acier_poli')
        e = q+V3((0,-1.6,0)); f = e+V3((sx*1.6,0,-6.6)); barre('Manivelle', e, f, .55, FER); barre('Poignee', f, f+V3((0,-2.6,0)), .75, LAI); vis(e+V3((0,-.5,0)), (0,-1,0), .55, LAI)
    for x in (-3.4, 8.0): boite('Flasque_treuil', (x, yt+3, 33), (1.1, 6, 5), FER, .3)
    tuyau('Cliquet', [(6.8, yt-.5, 38.2), (5.7, yt-.6, 36.6), (5.3, yt-.6, 35.6)], .42, 'acier', lisse=False); barre('Axe_cliquet', (6.8, yt-.5, 38.2), (6.8, surf(20, 38).y+1, 38.2), .45, FER, n=8); vis((6.8, yt-.8, 38.2), (0,-1,0), .5, 'acier')
    tuyau('Cable_grappin', [(3.2, yt+3.4, 30), (6.5, yt+2, 27.5), (9.5, yt+1.5, 30), (11.2, yt+2.6, 37)], .28, 'acier', n=5)
    gx, gy = 11.2, yt+2.4; barre('Grappin_fut', (gx, gy, 37), (gx, gy, 44), .5, FER); tour('Oeil_grappin', [(.6,-.25), (1.1,-.25), (1.1,.25), (.6,.25)], repere((gx, gy, 36.4), (0,1,0)), FER, 10)
    for dx in (-1, 0, 1): tuyau('Griffe', [(gx, gy, 43.8), (gx+dx*2.2, gy-(.0 if dx else 1.8), 45.3), (gx+dx*2.6, gy-(0 if dx else 2.4), 43)], .36, 'acier', n=5)
    boite('Clip_grappin', (gx, gy+1.2, 40), (2.2, 2.6, 1.4), LAM, .3)
    # matricule
    plaque_id(surf(-33, 29, .35), norm(-33, 29), [('PROPRIÉTÉ DE LA FONDERIE', .6), ('VII-30518', 1.3)], 9.5, 4)
    barre('Piquage', surf(-42, 60, -.5), surf(-42, 60, 1.), 1.6, LAM, n=10)
    cadran(repere(surf(-42, 60, .8), norm(-42, 60)), 3.1, 100, 80, 62, animer=(.02, 2.))
    conduite([surf(-42, 57.5, .6), surf(-52, 50, 1.8), surf(-64, 40, 1.2), surf(-66, 30, .4)], .55, CUI)
    robinet(surf(-64, 40, 1.2), (0,0,1), norm(-64, 40), .8, LAI)
    for a, z in ((55, 62), (-100, 45), (100, 33), (40, 67)): graisseur(surf(a, z, -.15), norm(a, z), .7)
    # ---- col, collier des épaules
    tour('Col', arrondir([(8,0), (8,1.6), (6.4,2.4), (5.6,2.4), (5.6,0)], .2), T4(0, 2.4, 70.8), LAI, 28); couronne_vis(T4(0, 2.4, 70.8), 7, 8, .38, 1.9)
    # poutre d'épaules
    barre('Poutre_epaules', (-21, 2.4, 62), (21, 2.4, 62), 2.6, FER)
    for s in (1, -1):
        tour('Bride_epaule', arrondir([(5.2,0), (5.2,1.2), (4.,1.8), (3.,1.8)], .2), repere((s*17.2, 2.4, 62), (s,0,0)), LAM, 20); couronne_vis(repere((s*17.2, 2.4, 62), (s,0,0)), 4.3, 6, .42, 1.6)
    # ---- dos : accumulateur (droite), cheminée de cuve (gauche), carré de remontage
    ax_, ay_ = -8.5, 18.8
    tour('Accumulateur', arrondir([(0,32), (3.4,32.4), (4.8,34), (4.8,56), (3.4,58), (1.6,58.6), (0,58.6)], .4), T4(ax_, ay_, 0), CUI, 20)
    for z in (37, 52): tour('Sangle', [(4.9,0), (5.25,0), (5.25,2), (4.9,2)], T4(ax_, ay_, z), FER, 20); boite('Patte_accu', (ax_, ay_-6, z+1), (3, 4.4, 1.6), FER, .3); vis((ax_, ay_+5.25, z+1), (0,1,0), .5, 'acier')
    barre('Piquage_accu', (ax_, ay_, 58), (ax_, ay_+1.6, 61.6), .9, LAM, n=8)
    cadran(repere((ax_, ay_+1, 60.6), (0,.35,1)), 2.2, 120, 100, 80)
    tour('Soupape_accu', [(.9,0), (.9,2), (1.4,2.2), (1.4,2.8), (0,3)], T4(ax_-2.4, ay_-1, 57), LAI, 8)
    conduite([(ax_, ay_, 32.2), (ax_-1, ay_-1, 28.5), (-13, 12, 30), surf(-118, 34, .2)], .8, CUI)
    conduite([(ax_+3.5, ay_, 56), (-3, 19, 64), (-9, 13, 68.5), (-18, 5, 66)], .5, CUI)
    cx_ = 8.5
    conduite([surf(152, 40, -.5), (cx_, 19, 40), (cx_, 19.5, 46)], 2.0, FER, coude=3)
    tour('Cheminee', arrondir([(2.3,0), (2.3,27), (2.8,27.4), (2.8,29), (2.3,29.4), (2.3,31), (3.3,34), (2.7,34), (1.8,31), (1.8,28)], .2), T4(cx_, 19.5, 45.5), 'tole', 16)
    tour('Conduit_noir', [(2.55,33.), (0,33.)], T4(cx_, 19.5, 45.5), 'trou', 12)
    for z in (52, 66): tour('Bride_chem', [(2.35,0), (3.1,0), (3.1,1.2), (2.35,1.2)], T4(cx_, 19.5, z), LAM, 16); barre('Patte_chem', (cx_, 17.5, z+.6), (cx_-2, 12, z+.6 if z < 60 else 64), .6, FER)
    vapeur((cx_, 19.5, 80.5), (0,.15,1), .45, .08, .5, genre='vapeur', rythme=.5, parent=TORSE)
    # barillet : carré de remontage qui sort du dos, repéré au rouge
    yb = surf(180, 52).y
    tour('Rosace_cle', arrondir([(4,0), (4,1), (3,1.6), (1.8,1.6), (1.8,0)], .2), repere((-0.4, yb-.3, 52), (0,1,0)), LAI, 20); couronne_vis(repere((-0.4, yb-.3, 52), (0,1,0)), 3.3, 4, .4, 1.3)
    tour('Collet_cle', [(1.6,0), (1.6,3.6), (1.2,4.), (0,4.)], repere((-0.4, yb, 52), (0,1,0)), ROU, 14)
    boite('Carre_cle', (-0.4, yb+5, 52), (.9*1.5, 2.6, .9*1.5), 'acier_poli', .12)
    plaque_id((-0.4, yb+.5, 45.8), (0,1,0), [('40 TOURS', 1.15)], 7, 2.2, LAI)
    # caisse de batterie, basse, au dos
    boite('Batterie', (0, 17.6, 26.8), (12, 6.6, 8.4), 'peinture_noire', .6); boite('Couvercle_batt', (0, 17.6, 31.3), (12.6, 7.2, 1), 'fonte', .3)
    for x in (-3.4, 3.4): tour('Borne', arrondir([(1,0), (1,.8), (.55,1.), (.55,2), (0,2.1)], .08), T4(x, 18.6, 31.7), 'bronze', 8)
    for x in (-4.8, 4.8): boite('Sangle_batt', (x, 21.0, 26.8), (1.2, .4, 9.6), LAM, .1); vis((x, 21.2, 23.5), (0,1,0), .4)
    flex([(-3.4, 18.6, 33.6), (-5, 17, 37), (-3, surf(180, 40).y+.5, 39), surf(170, 42, -.3)], .5)
    flex([(3.4, 18.6, 33.6), (5, 18, 36), surf(140, 37, -.3)], .5, 'bitume')
    plaque_id((0, 20.95, 26.8), (0,1,0), [('110 V · LOUÉ', 1.)], 7, 2.4)

# ================================================================ TÊTE : tambour de guichet, visière, loupe
TETE = pivot('tete', (0, 1.6, 75.5), TORSE)
def anneau_t(z, rx, ry, yc, e=2.4, n=32):
    g = lambda q: math.copysign(abs(q)**(2/e), q); return [V3((rx*g(math.sin(a)), yc-ry*g(math.cos(a)), z)) for a in np.linspace(0, 2*np.pi, n, endpoint=False)]
flex([(0, 2.4, 70), (0, 2.0, 74), (0, 1.4, 79)], 3.3)
for s in (1, -1): tuyau('Cable_cou', [(s*5, 4, 71.5), (s*5.6, 4.5, 75), (s*4.4, 2.6, 80)], .35, 'bitume', n=5); tuyau('Tige_cou', [(s*3.6, -1, 71.5), (s*3.4, -1.6, 80)], .45, 'acier_poli', n=6)
with pris(TETE):
    tour('Embase_tete', arrondir([(3,0), (7,0), (8,1.2), (8,2.4), (3,2.4)], .25), T4(0, 1.2, 77), FER, 28)
    loft('Tambour', [anneau_t(*q) for q in ((79., 7.6, 7.4, .8), (80, 9.8, 9.4, .6), (84, 10.6, 10., .6), (90, 11.4, 10.4, .6), (94.5, 11.6, 10.6, .8))], LAI, 50.)
    loft('Dome', [anneau_t(*q) for q in ((94.3, 12., 11., .8), (96, 11.8, 10.8, .8), (99, 9.8, 9., 1.2), (101, 6.5, 6., 1.5), (101.9, 2.5, 2.4, 1.6))], FER, 50.)
    bande('Jonc', anneau_t(94.4, 12.2, 11.2, .8), 1.1, .7, LAM, UZ, True)
    bande('Jonc_bas', anneau_t(80.2, 10.1, 9.7, .6), 1.0, .5, FER, UZ, True)
    AD = np.arange(0, 360, 36.); DR = []
    for a in AD:
        g = lambda q: math.copysign(abs(q)**(2/2.4), q); d = V3((math.sin(rad(a)), -math.cos(rad(a)), 0)); DR.append((V3((12.45*g(d.x), .8+11.45*g(d.y), 94.4)), d))
    rivets([p for p, d in DR], [d for p, d in DR], .42, LAI)
    couture = [V3((0, y, z)) for y, z in ((-9.8, 95), (-8, 98.8), (-4.4, 101), (1.6, 102.2), (7, 101), (10.4, 98.8), (11.6, 95.4))]; bande('Couture_dome', couture, 1.2, .5, LAM, UX)
    for p in couture[1:-1]: vis(p+V3((0,0,.35)), UZ, .35, 'acier', 'fendue', False)
    tour('Bouton_dome', arrondir([(2,0), (2,.9), (1,1.3), (1,2.2), (1.5,2.6), (1.2,3.4), (0,3.6)], .2), T4(0, 1.6, 102), LAI, 14)
    # face : platine vissée
    plaque('Platine_face', [rectangle(17.5, 13.5, 4)], .9, base3((0, -9.95, 87), (1,0,0), (0,-1,0)), 'fer_blanc', .2)
    for x, z in ((-7.4, 92.2), (7.4, 92.2), (-7.4, 81.8), (7.4, 81.8), (0, 81.2)): vis((x, -10.35, z), (0,-1,0), .48, ('acier', 'laiton')[x > 0], 'fendue')
    # visière de guichet, émail vert, inclinée
    A = np.radians(np.linspace(-78, 78, 17))
    R1 = [V3((11.6*math.sin(a), .8-10.6*math.cos(a), 94.0)) for a in A]; R2 = [V3((16.*math.sin(a), .8-18.6*math.cos(a), 91.4-.9*math.cos(a))) for a in A]
    V = R1+R2+[p-V3((0,0,.6)) for p in R1]+[p-V3((0,0,.6)) for p in R2]; n = 17; F = []
    for i in range(16): F += [[i, i+1, n+i+1, n+i], [2*n+i, 3*n+i, 3*n+i+1, 2*n+i+1], [n+i, n+i+1, 3*n+i+1, 3*n+i], [i, 2*n+i, 2*n+i+1, i+1]]
    F += [[0, n, 3*n, 2*n], [16, 2*n+16, 3*n+16, n+16]]; solide('Visiere', V, F, 'peinture_verte', 35.)
    tuyau('Bord_visiere', [p-V3((0,0,.3)) for p in R2], .45, LAI, n=6)
    rivets([p+V3((0,-.9,-.55)) for p in R1[1:-1:2]], [V3((0,-.25,1))]*7, .34, LAI)
    # joues : ouïes d'échappement et pivots de loupe
    for s in (1, -1):
        F_ = repere((s*11.1, .4, 87), (s,0,0)); tour('Ecouteur', arrondir([(4.2,0), (4.2,1.4), (3.4,2), (2.2,2), (2.2,1.6), (0,1.6)], .25), F_, LAM if s > 0 else CUI, 20); couronne_vis(F_, 3.2, 5, .34, 2.0)
        for k in (-1, 0, 1): boite('Ouie', (s*12.8, .4, 87+k*1.1), (.4, 2.8, .45), 'trou', .08)
    # couronne d'échappements d'un seul côté (sa gauche)
    for k, (a, h) in enumerate(((35, 4.), (70, 6.5), (105, 8.4), (138, 5.2), (168, 3.6))):
        d = V3((math.sin(rad(a))*.3, -math.cos(rad(a))*.3, 1)).normalized(); p = V3((8.6*math.sin(rad(a)), 1.2-7.8*math.cos(rad(a)), 98.6))
        tour('Echappement', arrondir([(1.25,-.6), (1.25,.6), (.8,.9), (.72,h*.8), (1.15,h), (.8,h), (.55,h*.82)], .12), repere(p, d), (CUI, LAI, CUI, 'acier', LAI)[k], 10); tour('Trou_ech', [(.95,h*.9), (0,h*.9)], repere(p, d), 'trou', 8)
    vapeur(V3((9.6, -.3, 107)), (.2,0,1), .2, .03, .25, genre='fumee', rythme=.7, parent=TETE)
    # ---- nuque ouverte : le train qui commande volets et lames
    Mn = base3((0, 11.0, 87.2), (-1,0,0), (0,1,0))
    plaque('Trappe_nuque', [rectangle(14.6, 10.4, 3.6)], 3.0, Mn@T4(0, 0, -1.15), 'trou', .12)
    bande('Cadre_nuque', [Mn@V3((x, y, .55)) for x, y in rectangle(15, 10.8, 3.8)], 1.0, .7, LAI, (0,1,0), True)
    N0 = Mn@T4(-2.6, -.6, .95); roue('Roue_nuque', .2, 30, .45, N0, LAI, .05, TETE, bras=5)
    N1, pn = engrener(N0, .2, 30, 14, rad(14)); roue('Pignon_nuque', .2, 14, .65, N1@Matrix.Rotation(pn, 4, 'Z'), 'acier', -.05*30/14, TETE)
    N2, pm = engrener(N1, .2, 14, 16, rad(-58), pn); roue('Roue_nuque2', .2, 16, .45, N2@Matrix.Rotation(pm, 4, 'Z'), CUI, .05*30/16, TETE)
    for Ax in (N0, N1, N2): q = Ax.translation; barre('Arbre_nuque', q+V3((0,-1.2,0)), q+V3((0,.9,0)), .4, 'acier_poli', n=6); vis(q+V3((0,.9,0)), (0,1,0), .36, 'bronze', 'carree', False)
    for x in (-7.5, 7.5): vis(Mn@V3((x, 0, .9)), (0,1,0), .42, 'acier', 'fendue', False)
    # ---- yeux : deux objectifs inégaux, volets mobiles
    YEUX = ((-4.3, 88.6, 3.3, 3.2), (4.5, 88.2, 2.7, 2.4))
    for x, z, r, sail in YEUX:
        F_ = repere((x, -10.3, z), (0,-1,0))
        tour('Corps_oeil', arrondir([(r*1.12,0), (r*1.12,.8), (r,1.1), (r,sail-.5), (r*1.14,sail-.4), (r*1.14,sail+.3), (r*.86,sail+.35), (r*.8,sail-.5)], .12), F_, LAI, 24)
        tour('Fond_oeil', [(r*1.02,sail-.55), (0,sail-.55)], F_, 'trou', 16)
        tour('Iris', [(r*.56,sail-.65), (r*.5,sail-.25), (r*.3,sail-.2), (r*.3,sail-.62)], F_, LAM, 20)
        tour('Pupille', [(r*.33,sail-.45), (r*.22,sail-.3), (0,sail-.26)], F_, 'lampe', 10)
        tour('Verre_oeil', [(r*.86,sail), (r*.55,sail+.55), (0,sail+.75)], F_, 'verre', 18)
        couronne_vis(F_, r*1.05, 4, .26, .95)
        ancre('regard', (x, -10.3-sail-.8, z), (0,-1,0), parent=TETE)
    # bouche : grille de parole, quatre lames
    boite('Niche_bouche', (0, -10.3, 82.9), (8.2, .5, 3.6), 'trou', .1)
    bande('Cadre_bouche', [V3((x, -10.7, 82.9+z)) for x, z in rectangle(9, 4.2, 1.2)], .7, .7, FER, (0,-1,0), True)

VOLETS = []
for x, z, r, sail in YEUX:
    hinge = V3((x, -10.3-sail-.55, z+r*1.14))
    P = pivot(f'volet_{len(VOLETS)}', hinge, TETE, (1,0,0)); VOLETS.append(P)
    with pris(P):
        a_ = np.radians(np.linspace(15, 165, 11)); rr = r*1.2
        L = [(rr*math.cos(a), rr*math.sin(a)-r*1.14) for a in a_]
        plaque('Volet', [L+[(-r*.9, -r*.36), (0, -r*.55), (r*.9, -r*.36)]], .35, base3((x, hinge.y-.35, z+r*1.14), (1,0,0), (0,-1,0)), FER if x > 0 else LAM, .08)
        barre('Charniere', (x-r*.9, hinge.y, hinge.z), (x+r*.9, hinge.y, hinge.z), .32, 'acier', n=6)
LAMES = []
for k in range(4):
    z = 84.2-k*.88; P = pivot(f'lame_{k}', (0, -10.65, z), TETE, (1,0,0)); LAMES.append(P)
    with pris(P): boite('Lame', (0, -10.7, z-.3), (8.6, .28, .7), LAM, .08)
# loupe d'ajusteur sur bras, à sa droite
LOUPE = pivot('loupe', (-12.9, .4, 87), TETE, (1,0,0))
with pris(LOUPE):
    tourillon((-13.6, .4, 87), (1,0,0), 1.3, 1.6, LAI, gr=False)
    tuyau('Bras_loupe', [(-14, .4, 87), (-13.8, -4, 94.5), (-11.8, -11, 97.4), (-8.0, -14.8, 96.6)], .45, LAM, n=7)
    F_ = repere((-5.6, -15, 95.2), (0,-1,.55)); tour('Loupe', arrondir([(2.5,-.6), (3.2,-.5), (3.2,.7), (2.5,.8)], .15), F_, LAI, 22); tour('Verre_loupe', [(2.85,.1), (1.5,.45), (0,.55)], F_, 'verre', 16)
    tour('Loupe_2', arrondir([(2.1,.6), (2.5,.7), (2.5,1.5), (2.1,1.6)], .1), F_, FER, 18)

# ================================================================ BRAS
L1, L2 = 33., 31.
S0 = {s: V3((s*22.5, 2.4, 62.)) for s in (1, -1)}; Wr = {s: V3((s*31.5, -6., 10.5)) for s in (1, -1)}
def pole(s): return V3((s*1., .45, 0.))
E0 = {s: cinematique2(S0[s], Wr[s], L1, L2, pole(s)) for s in (1, -1)}
def axe_coude(S, E, W): return (E-S).cross(W-E).normalized()
BR, AV, MAIN, DOI, COQ = {}, {}, {}, {}, {}
def repm(d, n, W): d = V3(d).normalized(); n = V3(n); n = (n-d*n.dot(d)).normalized(); return base3(W, d, n)
for s in (1, -1):
    S, E, W = S0[s], E0[s], Wr[s]; ax = axe_coude(S, E, W); du = (E-S).normalized(); df = (W-E).normalized(); autre = s < 0
    out_u = du.cross(ax).normalized(); out_u = out_u if out_u.x*s > 0 else -out_u; out_f = df.cross(ax).normalized(); out_f = out_f if out_f.x*s > 0 else -out_f
    BR[s] = pivot(f'bras_{s}', S, TORSE, ax); AV[s] = pivot(f'avant_bras_{s}', E, BR[s], ax); MAIN[s] = pivot(f'main_{s}', W, AV[s])
    with pris(BR[s]):
        tourillon(S, ax, 4.4, 9.4, LAM)
        boule('Rotule', S-V3((s*2.6,0,0)), 3.4, FER, 16)
        for d in (-3.6, 3.6): longeron(S, E, ax, 3.6, 3., 1.0, d, LAI, 2)
        barre('Ame', S+du*3, E-du*3, 1.5, FER)
        for q in (.3, .72): barre('Entretoise', S.lerp(E, q)-ax*3.6, S.lerp(E, q)+ax*3.6, .7, 'acier')
        # épaulière en tôle peinte, rivetée
        F_ = base3(S, ax, du)
        def cop(t, q, d=0.): return F_@V3(((5.0+d)*math.sin(t), 0, 0))+du*q+out_u*(5.4+d)*math.cos(t)
        AT = np.linspace(-1.45, 1.45, 11); QS = [(-4.2, -2.4), (-2, -.2), (3, 0), (10, -.6), (13, -1.6)]
        V = [cop(t, q, d) for q, d in QS for t in AT]; F = [[i*11+j, i*11+j+1, (i+1)*11+j+1, (i+1)*11+j] for i in range(4) for j in range(10)]; maillage('Epauliere', V, F, BLE if s > 0 else 'tole', lisse=55.)
        tuyau('Bord_epau', [cop(t, 13, -1.5) for t in AT], .45, LAI, n=6)
        rivets([cop(t, 10.6, -.55) for t in AT[1:-1]], [out_u]*9, .42, LAI)
        tuyau('Huile_bras', [S+ax*2.6-out_u*2, S.lerp(E, .45)+out_u*.5+ax*2, E-du*5+ax*2.4], .55, CUI, n=7)
        collier(S.lerp(E, .45)+out_u*.5+ax*2, du, .75, LAI)
    with pris(AV[s]):
        tourillon(E, ax, 4.2, 10.2, LAI)
        F_ = base3(E, ax, df); Lf = (W-E).length
        if autre:                                           # avant-bras d'un autre corps : cuivre, plus gros
            tour('Manchon', arrondir([(2.6,3.4), (4.2,4.6), (4.9,8), (5.1,15), (3.9,24.5), (3.0,Lf-3.6)], .3), F_, CUI, 20)
            for q in (6.5, 14, 22.5): r = np.interp(q, [4.6,8,15,24.5], [4.2,4.9,5.1,3.9]); tour('Cerce', [(r,q-.55), (r+.45,q-.45), (r+.45,q+.45), (r,q+.55)], F_, FER, 20)
            for q in (10, 18.5):
                for a in np.arange(6)*1.047+.3: r = np.interp(q, [8,15,24.5], [4.9,5.1,3.9]); vis(F_@V3((r*math.cos(a), r*math.sin(a), q)), F_.to_3x3()@V3((math.cos(a), math.sin(a), 0)), .42, ('acier', LAI, 'bronze')[int(a*3) % 3], 'fendue', False)
            barre('Bout_av', E+df*(Lf-5), W-df*.5, 2.0, FER)
            plaque_id(E+df*14+out_f*5.3, out_f, [('VIII-771', .9)], 6, 2.2, LAM, haut=-df)
        else:
            for d in (-3.2, 3.2): longeron(E, W, ax, 3.4, 2.2, .9, d, LAI, 2)
            tour('Gaine', arrondir([(1.8,7), (3.0,8), (3.0,17), (1.8,18)], .3), F_, BLE, 16)
            for q in (9.5, 15.5): tour('Cerce', [(3.0,q-.5), (3.4,q-.4), (3.4,q+.4), (3.0,q+.5)], F_, LAM, 16)
            barre('Ame', E+df*3, W-df*3, 1.4, FER)
            for q in (.2, .78): barre('Entretoise', E.lerp(W, q)-ax*3.2, E.lerp(W, q)+ax*3.2, .65, 'acier')
        tuyau('Huile_av', [E+ax*3+df*2.5, E.lerp(W, .45)+ax*(5.4 if autre else 3.9), W-df*4+ax*2.6], .45, CUI, n=7)
        for k in (-.9, .9): tuyau('Cable_fin', [E+df*4-out_f*(4.6 if autre else 2)+ax*k, E.lerp(W, .6)-out_f*(5.2 if autre else 2.4)+ax*k, W-df*2.5-out_f*2+ax*k], .22, 'acier', n=4)
    # vérin du coude et vérin d'épaule (huile, 80 bar)
    a_ = S+du*7+out_u*5.2; b_ = E+df*9+out_f*(5.4 if autre else 3.6)
    with pris(BR[s]): barre('Oreille', S+du*7, a_, .9, FER)
    with pris(AV[s]): barre('Oreille', E+df*9, b_, .9, FER)
    verin(a_, b_, 3.4, 1.6, .45, 'acier', False, pivots=(BR[s], AV[s]))
    c_ = V3((s*19.5, -5.5, 46.)); d_ = S+du*12-ax*0+V3((-s*.5, -5.2, 0))
    with pris(TORSE): barre('Oreille_torse', surf(s*62, 46, -.5), c_, 1.1, FER); tourillon(c_, (1,0,0), 1.2, 2.4, LAM, gr=False)
    with pris(BR[s]): barre('Oreille', S+du*12, d_, .9, FER)
    verin(c_, d_, 3.6, 1.7, .45, FER, False, pivots=(TORSE, BR[s]))
    with pris(TORSE): flex([surf(s*78, 56, -.3), V3((s*23, -4, 56)), c_+V3((s*1.4, .5, 4))], .55)
    # ---- main, construite doigts droits, puis repliés par la pose
    M0 = repm((0,0,-1), (0,1,0), W); hx, hy, hz = [M0.to_3x3()@q for q in (UX, UY, UZ)]
    P_ = lambda x, y, z: M0@V3((x, y, z))
    with pris(MAIN[s]):
        tourillon(W, hy, 2.3, 6.8, LAM, gr=False)
        tour('Bride_poignet', arrondir([(2.6,-2.6), (3.6,-2.2), (3.6,-.8), (2.6,-.4)], .2), repere(W, hx), FER if not autre else LAI, 18); couronne_vis(repere(W, -hx), 3.0, 6, .34, 2.3)
        plaque('Paume', [[(.8,-3.), (5.2,-4.1), (5.8,-3.6), (5.8,3.6), (5.2,4.1), (.8,3.)]], 2.2, M0, FER, .35)
        plaque('Dos_main', [[(1.6,-2.8), (4.8,-3.5), (4.8,3.5), (1.6,2.8)]], .5, M0@T4(0,0,-1.35), LAI if not autre else CUI, .15)
        for y_ in (-2, 0, 2): rivets([P_(4.2, y_, -1.62)], [-hz], .34, 'acier')
        barre('Axe_doigts', P_(5.6,-3.9,0), P_(5.6,3.9,0), .45, 'acier_poli')
        barre('Charniere_coque', P_(1.4,-6.1,-2.4), P_(1.4,6.1,-2.4), .42, 'acier')
        for y_ in (-4, 4): barre('Patte_coque', P_(1.4, y_, -2.4), P_(2.4, y_*.7, -.8), .45, FER)
    L = []
    for k, y_ in enumerate((-2.9, 0, 2.9)):
        p0 = P_(5.7, y_, 0); l_ = (4.1, 4.5, 3.9)[k]
        q0 = pivot(f'doigt_{s}_{k}a', p0, MAIN[s], hy); q1 = pivot(f'doigt_{s}_{k}b', p0+hx*l_, q0, hy)
        with pris(q0): barre('Phalange', p0+hx*.3, p0+hx*(l_-.3), 1.05, LAM if not autre else CUI, .15, n=10); barre('Noeud', p0+hx*l_-hy*1.05, p0+hx*l_+hy*1.05, .55, 'acier', n=8); tuyau('Tendon', [p0+hx*.3-hz*1.0, p0+hx*(l_*.6)-hz*1.05, p0+hx*l_-hz*.8], .16, 'acier', n=4)
        with pris(q1): barre('Phalange', p0+hx*(l_+.4), p0+hx*(l_+3.5), .9, LAM if (not autre or k) else LAI, .15, n=10); boule('Bout', p0+hx*(l_+3.55), 1.0, 'bronze', 8); vis(p0+hx*(l_+1.6)-hz*.8, -hz, .3, 'acier', 'fendue', False)
        L.append((q0, q1))
    p0 = P_(2.4, s*3.7, .5); dt = (hx*.62+hy*s*.7+hz*.35).normalized(); at = dt.cross(hz*.6-hy*s).normalized()
    q0 = pivot(f'pouce_{s}a', p0, MAIN[s], at); q1 = pivot(f'pouce_{s}b', p0+dt*3, q0, at)
    with pris(q0): barre('Pouce', p0, p0+dt*2.7, 1.0, LAM, .15, n=10); boule('Noeud_pouce', p0, 1.15, FER, 10)
    with pris(q1): barre('Pouce', p0+dt*3.2, p0+dt*5.6, .9, LAM, .15, n=10); boule('Bout_pouce', p0+dt*5.6, .95, 'bronze', 8); boule('Noeud_pouce2', p0+dt*3, .95, FER, 8)
    DOI[s] = (L, (q0, q1), (p0, dt, at, hz, hy))
    # coquille d'acier et semelle de bronze (110 x 90, semelle 8), se rabat sur le dos de la main
    C = pivot(f'coque_{s}', P_(1.4, 0, -2.4), MAIN[s], hy); COQ[s] = C
    with pris(C):
        Mc = M0
        for y_ in (-5.1, 5.1):
            for q0_, q1_, r_ in (((1.4,-2.4), (9.8,-2.6), .62), ((9.8,-2.9), (10,5.6), .62), ((9.8,5.2), (3.4,-2.2), .42)): barre('Joue_coque', P_(q0_[0], y_, q0_[1]), P_(q1_[0], y_, q1_[1]), r_, 'acier_poli', n=6)
            vis(P_(9.6, y_*1.1, -2.4), hy*(1 if y_ > 0 else -1), .5, LAI); vis(P_(9.8, y_*1.1, 4.8), hy*(1 if y_ > 0 else -1), .42, LAI)
        boite('Sangle_coque', (9.2, 0, 5.55), (1.3, 11.2, .55), LAI, .15, M0)
        boite('Semelle', (10.1, 0, 1.4), (.9, 11, 9), 'bronze', .3, M0)
        for y_ in (-3.6, 0, 3.6): rivets([P_(9.2, y_, 5.85)], [hz], .5, FER)
        barre('Gond', P_(1.4,-5.4,-2.4), P_(1.4,5.4,-2.4), .85, FER, n=8)

# ---------------- clé de remontage à papillon, dressée sur son porte-clé : on sait son métier de loin
def rep_cle(sock, ang): a = rad(ang); return base3(sock, (math.cos(a), 0, math.sin(a)), (0,1,0))
K_RANGE = base3((-24, 18, 62), (1,0,0), (0,0,1))
CLE = pivot('cle', K_RANGE.translation); CLE.matrix_world = K_RANGE; upd(); CLE['repos'] = [list(r) for r in CLE.matrix_local]
with pris(CLE):
    tour('Douille', arrondir([(1.3,0), (2.4,.3), (2.4,4), (1.6,4.6), (1.2,5)], .15), K_RANGE, 'acier', 4)
    tour('Tige_cle', [(1.25,4.6), (1.25,11)], K_RANGE, 'acier_poli', 10)
    tour('Noix_cle', arrondir([(1.2,9.6), (2.8,10.2), (2.3,11.4), (2.7,15.5), (3.2,16.4), (1.8,18.4), (0,19)], .25), K_RANGE, LAI, 14)
    for s in (1, -1):
        tuyau('Aile_cle', [K_RANGE@V3((s*(10+7.6*math.cos(a)), 0, 14+6.6*math.sin(a)*(1+.18*math.cos(a)))) for a in np.linspace(0, 2*np.pi, 19)], 1.45, LAI, lisse=False, n=6, bouts=False)
        barre('Rayon_cle', K_RANGE@V3((s*1.8,0,14)), K_RANGE@V3((s*17.4,0,14)), .65, LAI, n=6)
        tour('Manchon_cle', [(1.7,-2.2), (1.9,-1.8), (1.9,1.8), (1.7,2.2)], repere(K_RANGE@V3((s*17.7,0,14)), K_RANGE.to_3x3()@UZ), ROU, 8)
barre('Porte_cle', (-24, 18, ZP-.3), (-24, 18, 63), 1.05, FER, n=8)
barre('Jambe_de_force', (-18.5, 13, ZP-.2), (-24, 18, 42), .7, FER, n=6)
tour('Collet_porte', [(.9,0), (2.1,.2), (2.1,1.1), (.9,1.4)], T4(-24, 18, 60.8), LAI, 8)
boite('Pied_porte', (-23.2, 17.6, ZP+.3), (4.2, 3.8, .9), FER, .2)

# ---------------- matricule, ancres
plaque_id((0, -20.05, ZP-2.2), (0,-1,0), [('BT-6047', 1.1)], 7, 2.2)
ancre('prise_vapeur', (8.5, 22.4, 40), (0,1,0)); ancre('prise_courant', (0, 21.3, 30), (0,1,0))
ancre('interaction', (-.4, surf(180, 52).y+6, 52), (0,1,0), action='remonter le barillet')

# ---------------- allègement : les solides lisses perdent les facettes qu'on ne voit pas
for o in list(bpy.context.scene.objects):
    if o.type == 'FONT': o.data.resolution_u = 1
    elif o.type == 'MESH':
        k = o.name.split('.')[0]; n = len(o.data.polygons)
        if n > 30 and k not in ('Vis', 'Rivets', 'Cuve', 'Volant', 'Couronne_bassin', 'Corps_vanne', 'Tige_vanne', 'Chapeau_vanne', 'Moyeu_volant', 'Bras_volant', 'Moyeu', 'Ecouteur', 'Godet', 'Graisseur', 'Email', 'Graduation', 'Boitier', 'Verre', 'Verre_loupe', 'Loupe', 'Loupe_2', 'Fond_oeil', 'Culot', 'Ampoule', 'Cage', 'Plateau', 'Cadre') and not k.startswith(('Treuil', 'Roue', 'Pignon', 'COL', 'Galet', 'Rapiece', 'Disque')):
            o.modifiers.new('Allege', 'DECIMATE').ratio = .6 if k in ('Fut', 'Presse_etoupe') else .39

# ================================================================ POSES
upd()
def monde0(p): return p.matrix_world.copy()
W0 = {p: monde0(p) for p in [TORSE, TETE, LOUPE, FREIN, CLE]+VOLETS+LAMES+list(BR.values())+list(AV.values())+list(MAIN.values())+list(COQ.values())+ROUES}
L0 = {p: p.matrix_local.copy() for p in bpy.data.objects if 'os' in p and 'libre' not in p and p.type == 'EMPTY' and p.constraints.__len__() == 0}
GLIS = {}
for s in (1, -1):
    M_ = repm((0,0,-1), (0,1,0), Wr[s]).to_3x3(); GLIS[s] = COQ[s].parent.matrix_world.to_3x3().inverted()@(M_@V3((-1.2, 0, 4.6)))
def rot(p, x=0., y=0., z=0.): p.matrix_local = L0[p]@Matrix.Rotation(rad(z), 4, 'Z')@Matrix.Rotation(rad(y), 4, 'Y')@Matrix.Rotation(rad(x), 4, 'X')
def rot_monde(p, pt, x=0., y=0., z=0.):
    """tourne p autour des axes du monde passant par son pivot (le père est déjà posé)"""
    upd(); par = p.parent; base = (par.matrix_world@L0[p]) if par else L0[p]; c = base.translation; R_ = Matrix.Rotation(rad(z), 4, 'Z')@Matrix.Rotation(rad(y), 4, 'Y')@Matrix.Rotation(rad(x), 4, 'X'); p.matrix_world = T4(c)@R_@T4(-c)@base
def bras_(s, S1, W1, pli, d, n):
    E1 = cinematique2(S1, W1, L1, L2, pli); Wc = E1+(W1-E1).normalized()*L2; ax0 = axe_coude(S0[s], E0[s], Wr[s]); ax1 = axe_coude(S1, E1, Wc)
    for p, a0, b0, a1, b1 in ((BR[s], S0[s], E0[s], S1, E1), (AV[s], E0[s], Wr[s], E1, Wc)):
        p.matrix_world = base3(a1, ax1, b1-a1)@base3(a0, ax0, b0-a0).inverted()@W0[p]; upd()
    MAIN[s].matrix_world = repm(d, n, Wc)@repm((0,0,-1), (0,1,0), Wr[s]).inverted()@W0[MAIN[s]]
def doigts(s, c, pouce, coque):
    """c : repli des doigts (0 ouverts, 1 poing) ; coque : 0 sur les doigts, 1 rabattue sur le dos (elle bascule puis glisse sur sa charnière)"""
    L, T, _ = DOI[s]
    for k, (q0, q1) in enumerate(L): v = c[k] if isinstance(c, (tuple, list)) else c; rot(q0, z=-82*v); rot(q1, z=-88*v)
    rot(T[0], z=40*pouce); rot(T[1], z=38*pouce)
    C = COQ[s]; C.matrix_local = T4(GLIS[s]*coque)@L0[C]@Matrix.Rotation(rad(98*coque), 4, 'Z')
OUVERTE = dict(W=(-28, -33, 39), d=(-.3, -1, .25), n=(.1, -.55, 1), pli=(-1, .4, -.25), c=(.12, .2, .3), pouce=.1, coque=1.)
def poing(s, y=-6., z=10.5, x=31.5): return dict(W=(s*x, y, z), d=(0,0,-1), n=(0,1,0), pli=(s, .45, 0), c=1., pouce=.7, coque=0.)
def pose(D=None, G=None, torse=(0,0,0), tete=(0,0,0), volet=12., bouche=0., loupe=0., cle=None, frein=1., roues=0.):
    D = D or OUVERTE; G = G or poing(1)
    rot(TORSE, *torse); upd(); TT = TORSE.matrix_world@W0[TORSE].inverted()
    for s, A in ((-1, D), (1, G)):
        bras_(s, TT@S0[s], V3(A['W']), V3(A['pli']), A['d'], A['n']); upd(); doigts(s, A['c'], A['pouce'], A['coque'])
    rot_monde(TETE, None, *tete)
    for i, v in enumerate(VOLETS): rot(v, x=volet if not isinstance(volet, tuple) else volet[i])
    for k, p in enumerate(LAMES): rot(p, x=bouche*(1 if k % 2 else .7))
    rot(LOUPE, x=loupe); rot(FREIN, x=0 if frein else 16)
    for r in ROUES: rot(r, z=roues)
    CLE.matrix_world = cle or K_RANGE
def mix(a, b, u): return tuple(V3(a).lerp(V3(b), u))
def melange(A, B, u):
    r = {}
    for k in ('W', 'd', 'n', 'pli'): r[k] = mix(A[k], B[k], u)
    ca = A['c'] if isinstance(A['c'], (tuple, list)) else (A['c'],)*3; cb = B['c'] if isinstance(B['c'], (tuple, list)) else (B['c'],)*3
    r['c'] = tuple(x+(y-x)*u for x, y in zip(ca, cb)); r['pouce'] = A['pouce']+(B['pouce']-A['pouce'])*u; r['coque'] = A['coque']+(B['coque']-A['coque'])*u; return r
bosse = lambda t, c, l: math.exp(-((((t-c+.5) % 1)-.5)/l)**2)

def c_repos(t):
    o = onde(t); appel = bosse(t, .55, .07)+bosse(t, .72, .07); D = dict(OUVERTE); D['W'] = (-28, -33+1.2*o, 39+1.0*onde(t, 1, .2))
    D['c'] = (.12+.5*appel, .2+.5*bosse(t, .6, .08), .3+.5*bosse(t, .66, .08))
    pose(D, poing(1), torse=(2+1.2*o, 0, 1.2*onde(t, 1, .3)), tete=(5+2*onde(t, 2), 0, -13+9*onde(t, 1, .1)-6*bosse(t, .3, .1)), volet=(8+55*bosse(t, .36, .025), 14+55*bosse(t, .39, .025)), loupe=-4*o)
ROULE = 30*math.pi/100                                      # trois tours de galet par cycle : 0,942 m
def c_marche(t):
    av = ROULE*100; arm = {}
    for s in (1, -1):
        u = (t+(0 if s > 0 else .5)) % 1
        if u < .5: y = -25+av*u; z = 10.5
        else: v = (u-.5)*2; v_ = v*v*(3-2*v); y = -25+av*.5*(1-v_); z = 10.5+13*math.sin(math.pi*v)
        arm[s] = poing(s, y, z)
        if u >= .5: arm[s]['d'] = (0, .45*math.sin(2*math.pi*(u-.5)*2), -1)
    elan = math.cos(4*math.pi*t)
    pose(arm[-1], arm[1], torse=(8+4*math.sin(4*math.pi*t+.6), 0, 6*onde(t, 1, .25)), tete=(-4-2.5*math.sin(4*math.pi*t), 0, -4*onde(t, 1, .25)), volet=18, loupe=-3*elan, frein=0, roues=1080*t)
SOCK = V3((0, -53, 55))
lisse_ = lambda u: u*u*(3-2*u)
def c_travail(t):
    if t < .72: k = t/.72*3; i = min(int(k), 2); f = k-i; ang = -34+(i+lisse_(min(f/.65, 1)))*68/3; effort = math.sin(math.pi*min(f/.65, 1))   # trois crans
    else: ang = 34-68*lisse_((t-.72)/.28); effort = 0.
    K = rep_cle(SOCK, ang); ax_ = K.to_3x3()@UX; A = {}
    for s in (1, -1):
        W = K@V3((s*20.4, 0, 14))+V3((0, 7.4, 0)); A[s] = dict(W=tuple(W), d=(0,-1,0), n=tuple(-s*ax_), pli=(s, .2, -.35-s*ang*.006), c=.8, pouce=.75, coque=1.)
    u = ang/34
    pose(A[-1], A[1], torse=(8+3*effort, 3.5*u, 2*u), tete=(15+3*effort, -7*u, -2*u), volet=22+24*effort, loupe=26, cle=K, frein=1)
def c_parle(t):
    syl = max(0, onde(t, 5))*(.4+.6*max(0, onde(t, 2, .15))); g = .5-.5*math.cos(2*math.pi*t); toc = bosse(t, .1, .035)+bosse(t, .22, .035)
    D = dict(OUVERTE); D['W'] = (-23-4*g, -27-3*onde(t, 2), 45+10*g); D['n'] = (-.35*g, -.05, 1); D['c'] = (.1, .15+.3*g, .25+.4*g)
    pose(D, poing(1, -6-3*toc, 10.5+7*(bosse(t, .05, .03)+bosse(t, .16, .03))), torse=(1+2.5*onde(t, 2), 0, -3*g), tete=(2+5*onde(t, 3)*g, 5*onde(t, 1), -8-10*g), volet=(6-10*g, 10+22*g), bouche=-48*syl, loupe=-8)
def c_froid(t):
    tr = .5*onde(t, 17)+.3*onde(t, 29, .3)
    D = dict(W=(-7+tr*.4, -20, 49), d=(.85, -.2, .35), n=(.1, 1, 0), pli=(-1, .1, -.45), c=.8, pouce=.6, coque=1.)
    G = dict(W=(9-tr*.4, -20.5, 41), d=(-.85, -.2, .3), n=(0, 1, .15), pli=(1, .1, -.45), c=.85, pouce=.6, coque=1.)
    pose(D, G, torse=(13+.6*onde(t), 0, tr*.5), tete=(19+1.5*onde(t, 1, .2), tr*1.5, -5+tr*1.5), volet=40+4*tr, loupe=-6, frein=1)

cycle('repos', 5., c_repos); cycle('marche', 2., c_marche, avance=ROULE); cycle('travail', 3., c_travail); cycle('parle', 2.6, c_parle); cycle('froid', 6., c_froid)

# pose de repos : poing gauche au sol, main droite tendue
c_repos(0.); upd()
for p in L0:
    if p.name != 'cle': p['repos'] = [list(r) for r in p.matrix_local]
ancre('main', MAIN[-1].matrix_world@V3((0,0,0))+V3((0,-6,2)), (0,0,1), parent=MAIN[-1], cote='droite')
ancre('main', V3((31.5, -6, 6)), (0,-1,0), parent=MAIN[1], cote='gauche')
exporter(dict(titre='Demi-corps', resume='Un Posé sur son chariot : il remonte le barillet d\'un voisin contre une burette.', fiche='docs/bestiaire/greffes-et-chimeres/demi-corps.md', metier='remonteur à la clé'), taille=(0, 0, 105), tolerer=('Graduation', 'Filament'))
