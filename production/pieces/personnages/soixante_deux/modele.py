"""Soixante-Deux, IX-1147, Grosse-Tête de série IX livrée sans accumulateur. Cotes en cm, avant vers -Y, sa droite = x négatif.
Forme : une tête de cuivre large comme les épaules sur un cou trop fin, un buste ajouré de compteur, des jambes courtes aux genoux rentrés, un registre de tôle qui lui arrive à l'aisselle.
Asymétrie : œil gauche plus gros, avant-bras gauche d'un autre corps, trop large ; cheminée haute à droite, cheminée basse tamponnée à gauche ; bras de pointage replié à droite.
Énergie : caisse nickel-fer au bas du dos, moteur et train de poitrine, pompe à huile, détendeur plombé. La gouttière du dos attend une cuve ; la bouche à 62 cm ne mène à rien.
Livret : ses feuilles réglementaires tiennent dans la couverture du registre d'un compteur de charbon des Presses, arrêté en 93, dont elle porte aussi les cames."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca
demarrer('soixante_deux', 'creature', tol=.02 if os.environ.get('ATELIER_MODE', 'jeu') == 'jeu' else None)
rad = math.radians; I4 = Matrix.Identity(4); T4 = lambda *p: Matrix.Translation(p if len(p) == 3 else p[0]); RZ = lambda a: Matrix.Rotation(a, 4, 'Z'); JEU = R['mode'] == 'jeu'
LAI, LAM, CUI_, FER, BLE = 'laiton', 'laiton_mat', 'cuivre', 'fer_noir', 'peinture_bleue'

# ================ outils de la pièce
def solide(nom, V, F, mat, lisse=45.):
    """volume fermé, faces retournées vers l'extérieur si besoin"""
    V = np.array([tuple(v) for v in V]); s = sum(float(np.dot(V[f[0]], np.cross(V[f[i]], V[f[i+1]]))) for f in F for i in range(1, len(f)-1))
    return maillage(nom, V, [f[::-1] for f in F] if s < 0 else F, mat, lisse=lisse)
def anneau(c, X, Y, w, h, e=2.6, n=20):
    c, X, Y = V3(c), V3(X), V3(Y); g = lambda q: math.copysign(abs(q)**(2/e), q); return [c+X*(w/2*g(math.cos(a)))+Y*(h/2*g(math.sin(a))) for a in np.linspace(0, 2*np.pi, n, endpoint=False)+np.pi/n]
def loft(nom, S, mat, lisse=45.):
    n = len(S[0]); F = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(len(S)-1) for j in range(n)]+[list(range(n))[::-1], [(len(S)-1)*n+j for j in range(n)]]; return solide(nom, [p for s in S for p in s], F, mat, lisse)
def arc(nom, c, rx, ry, a0, a1, n, sec, mat, Mx=I4, lisse=45.):
    """section fermée [(écart au rayon, hauteur)] balayée autour d'une ellipse ; angle 0 = avant, sens vers +X"""
    plein = abs(a1-a0-360) < 1e-6; A = np.radians(np.linspace(a0, a1, n+1))[:n+(not plein)]; k = len(sec); V = [Mx@V3((c[0]+(rx+d)*math.sin(a), c[1]-(ry+d)*math.cos(a), c[2]+z)) for a in A for d, z in sec]; m = len(A)
    F = [[i*k+j, i*k+(j+1) % k, ((i+1) % m)*k+(j+1) % k, ((i+1) % m)*k+j] for i in range(m if plein else m-1) for j in range(k)]+([] if plein else [list(range(k))[::-1], [(m-1)*k+j for j in range(k)]]); return solide(nom, V, F, mat, lisse)
def coque(nom, a, b, av, prof, a0, a1, n, ep, mat, plat=1.):
    """tôle roulée autour de l'axe a-b. prof : [(part de longueur, rayon)], angles comptés depuis la direction av"""
    a, b = V3(a), V3(b); L = (b-a).length; F0 = base3(a, av, b-a); A = np.radians(np.linspace(a0, a1, n)); k = len(prof); V = []
    for e in (0, -ep): V += [F0@V3(((r+e)*math.cos(t), (r*plat+e)*math.sin(t), L*q)) for q, r in prof for t in A]
    N = k*n; F = [[i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j] for i in range(k-1) for j in range(n-1)]; F += [[N+v for v in f[::-1]] for f in F]; bd = [j for j in range(n)]+[i*n+n-1 for i in range(1, k)]+[(k-1)*n+j for j in range(n-2, -1, -1)]+[i*n for i in range(k-2, 0, -1)]; F += [[p, N+p, N+q, q] for p, q in zip(bd, bd[1:]+bd[:1])]; return solide(nom, V, F, mat, 40.)
def sur_coque(a, b, av, prof, plat, L):
    a, b = V3(a), V3(b); F = base3(a, av, b-a); r = lambda q: np.interp(q, *zip(*prof)); P = [F@V3((r(q)*math.cos(rad(t)), r(q)*plat*math.sin(rad(t)), (b-a).length*q)) for q, t in L]; return P, [F.to_3x3()@V3((math.cos(rad(t)), math.sin(rad(t))/plat, 0)) for q, t in L]
def tol(nom, Q, f, mat, r=.2, ep=.25, base_=.1, riv=None, graine=3, bosse=.09, rm='bronze', vis_=None, allege=1.):
    """tôle formée, rivets (retrait, pas, rayon) ou vis à tête carrée (retrait, pas, demi-tête) le long du bord"""
    P, N, T = Q; o = tole(nom, P, N, T, f, mat, base_, ep, r, None, graine, bosse)
    if o and JEU and allege < 1: q = o.modifiers.new('Allege', 'DECIMATE'); q.ratio = allege
    for L, k in ((riv, 0), (vis_, 1)):
        if L:
            pp, pn = points_iso(P, N, T, f, L[0], L[1])
            if len(pp) and not k: rivets(pp+pn*(base_+ep), pn, L[2], rm)
            if len(pp) and k: [vis(V3(p)+V3(n)*(base_+ep), n, L[2], ('acier', 'acier', 'laiton', 'fer_noir')[i*7 % 4], 'carree' if i % 3 else 'fendue') for i, (p, n) in enumerate(zip(pp, pn))]
    return o
def mot(t, Mx, h, mat='encre'): o = texte(t, Mx, h, mat, 0.); o.data.resolution_u = 1; return o
def plaquette(p, n, lignes, w, h, mat=LAM, haut=UZ, r=.12):
    F = base3(p, V3(haut).cross(V3(n)), n); plaque('Plaquette', [rectangle(w, h, .12)], .14, F, mat, .03)
    for y, t, s in lignes: mot(t, F@T4(0, y, .085), s)
    for sx in (-1, 1): vis(F@V3((sx*(w/2-.32), 0, .07)), n, r, 'acier', 'fendue', False)
    return F
def flex(pts, r, mat=FER): return flexible(pts, r, mat, pas=r*1.5)
def bande(nom, pts, w, ep, mat, haut): return balayage(nom, pts, [(-ep/2,-w/2), (ep/2,-w/2), (ep/2,w/2), (-ep/2,w/2)], mat, haut)

_G = {}; _vis0 = meca.vis
def _mult(nom, V, F, mi, mats, Mx, lisse=50.):
    o = maillage(nom, V, F, None, lisse=lisse); [o.data.materials.append(M[m]) for m in mats]; o.data.polygons.foreach_set('material_index', mi); o.matrix_world = Mx; return o
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    """même vis que l'atelier, en une seule pièce : rondelle, tête carrée ou fendue, fente"""
    if not JEU: return _vis0(p, n, r, mat, tete, rondelle)
    c = (tete, rondelle)
    if c not in _G:
        V = []; F = []; mi = []
        def rev(prof, k, m):
            b = len(V); V.extend((q*math.cos(t), q*math.sin(t), z) for q, z in prof for t in np.arange(k)*2*math.pi/k); F.extend([b+i*k+j, b+i*k+(j+1) % k, b+(i+1)*k+(j+1) % k, b+(i+1)*k+j] for i in range(len(prof)-1) for j in range(k)); F.append([b+(len(prof)-1)*k+j for j in range(k)]); mi.extend([m]*((len(prof)-1)*k+1))
        if rondelle: rev([(1.55,-.12), (1.55,.24), (1.4,.3)], 8, 0)
        b = .2 if rondelle else -.25
        if tete == 'carree': rev([(1.25,b), (1.25,1.), (.95,1.25)], 4, 1)
        else: rev([(1.15,b), (1.1,.6), (.7,.95)], 9, 1); q = len(V); V.extend([(-.95,-.13,.66), (.95,-.13,.66), (.68,-.13,1.), (-.68,-.13,1.), (-.95,.13,.66), (.95,.13,.66), (.68,.13,1.), (-.68,.13,1.)]); F.append([q+3,q+2,q+6,q+7]); mi.append(2)
        _G[c] = (np.array(V), F, mi)
    V, F, mi = _G[c]; return _mult('Vis', V*r, F, mi, (FER, mat, 'trou'), repere(p, n, (p[0]*7+p[2]*13) % 3.1))
def rivets(P, N, r, mat='bronze', h=.6):
    """têtes rondes à six pans et pointe, une seule pièce par ligne"""
    if not JEU: return base.rivets(P, N, r, mat, h)
    a = np.arange(6)*1.0472; B = np.array([(0,0,r*h)]+[(.72*r*math.cos(t), .72*r*math.sin(t), r*h*.7) for t in a]+[(1.05*r*math.cos(t), 1.05*r*math.sin(t), -r*.4) for t in a]); F0 = [(0,1+i,1+(i+1) % 6) for i in range(6)]+[(1+i,7+i,7+(i+1) % 6,1+(i+1) % 6) for i in range(6)]; V = []; F = []
    for i, (p, d) in enumerate(zip(P, N)): Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); V.append(B@Q.T+np.array(p)); F += [tuple(i*13+k for k in f) for f in F0]
    return maillage('Rivets', np.concatenate(V), F, mat, lisse=80.) if V else None
def rivets_ligne(a, b, n, pas, r, mat='bronze'): a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [n]*k, r, mat)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    nn = Mx.to_3x3()@UZ; [vis(Mx@V3((R0*math.cos(a0+i*2*np.pi/n), R0*math.sin(a0+i*2*np.pi/n), z)), nn, r, mat, tete) for i in range(n)]
meca.vis = vis; meca.couronne_vis = couronne_vis
if os.environ.get('RAPIDE'):                          # mise en volume : occultation neutre, le reste du contrôle inchangé
    import export, ctypes
    class _neutre:
        def ao(self, *a): np.ctypeslib.as_array(a[-1], (a[5],))[:] = .8
    export._so = lambda: _neutre()

# ================ axes du corps (neutre = pose de repos)
s_ = (1, -1)
H = {s: V3((s*6.4, .5, 45.)) for s in s_}; K = {s: V3((s*6.9, -4., 26.)) for s in s_}; A = {s: V3((s*7.7, 1.5, 7.)) for s in s_}; O = {s: V3((s*8.1, -6.2, 1.9)) for s in s_}
S = {s: V3((s*13.2, .2, 76.)) for s in s_}; LB, LH, LT = 42., 72., 6.4                                            # registre : largeur, hauteur, épaisseur
LIVRE = pivot('livret', (18.,-10.5,11.), None, axe=(-.04,.04,1), x=(.53,.85,-.02)); L0 = LIVRE.matrix_world.copy()   # x : du dos vers la tranche, z : haut, couverture avant du côté -y local
PRISE = (V3((6.2,-5.6,43.)), V3((-1,0,-.18)), V3((0,1,0)))                                                        # main gauche sur le registre : poignet, doigts, paume, en cotes du livre
l1, l2 = 14.4, 14.2; W = {1: L0@PRISE[0], -1: V3((-16.6,-4.6,49.6))}; E = {1: cinematique2(S[1], W[1], l1, l2, (1,.45,.15)), -1: cinematique2(S[-1], W[-1], l1, l2, (-.35,1,0))}
DM = {1: (L0.to_3x3()@PRISE[1]).normalized(), -1: V3((.05,-.22,-1)).normalized()}; NM = {1: (L0.to_3x3()@PRISE[2]).normalized(), -1: V3((1,-.25,0)).normalized()}
AXB = {s: (E[s]-S[s]).cross(W[s]-E[s]).normalized() for s in s_}; AXJ = {s: (K[s]-H[s]).cross(A[s]-K[s]).normalized() for s in s_}
BAS = pivot('bassin', (0,1,46)); LOM = pivot('lombes', (0,2,50.5), BAS); TRO = pivot('tronc', (0,1.6,57), LOM); COU = pivot('cou', (0,-.4,78.5), TRO); TETE = pivot('tete', (0,-2.4,84.5), COU); MACH = pivot('machoire', (0,-7.,90.4), TETE)
CLA = {s: pivot(f'clavicule_{s}', (s*6,.2,75.5), TRO) for s in s_}; BRAS = {s: pivot(f'bras_{s}', S[s], CLA[s], AXB[s]) for s in s_}; AVB = {s: pivot(f'avant_bras_{s}', E[s], BRAS[s], AXB[s]) for s in s_}; MAIN = {s: pivot(f'main_{s}', W[s], AVB[s]) for s in s_}
CUI = {s: pivot(f'cuisse_{s}', H[s], BAS) for s in s_}; TIB = {s: pivot(f'tibia_{s}', K[s], CUI[s]) for s in s_}; PIED = {s: pivot(f'pied_{s}', A[s], TIB[s]) for s in s_}; ORT = {s: pivot(f'orteil_{s}', O[s], PIED[s]) for s in s_}
CPD = pivot('contrepoids', (0,7.4,80.6), TRO); COUV = pivot('couverture', L0@V3((0,-LT/2+.3,0)), LIVRE, L0.to_3x3()@UZ); FEU = [pivot(f'feuille_{i}', L0@V3((.3,-LT/2+.55+.3*i,0)), LIVRE, L0.to_3x3()@UZ) for i in range(3)]
DOI = {1: [], -1: []}; REG = {}; PVD = {}; MHG = {}
for s in s_:                                                                                                       # doigts : pivots posés tant que la scène est vide
    Mh = base3(W[s], DM[s], NM[s]); hd, hy, hn = [Mh.to_3x3()@q for q in (UX, UY, UZ)]; MHG[s] = (Mh, hd, hy, hn); L = []
    for k, y_ in enumerate((-2.1, -.7, .7, 2.1)): y_ *= s; L.append((Mh@V3((5.3,y_,-.05)), (hd+hy*y_*.02).normalized(), -hy, (2.1,2.3,2.25,1.9)[k], (1.75,1.9,1.85,1.6)[k], .64))
    dp = (hd*.62+hy*s*.72+hn*.32).normalized(); L.append((Mh@V3((1.9,s*2.2,.5)), dp, dp.cross(hd*.5-hy*s*.75+hn*.55).normalized(), 2.1, 1.9, .72))
    for k, (p0, d, ax, la, lb, r) in enumerate(L): q0 = pivot(f'doigt_{s}_{k}a', p0, MAIN[s], ax); q1 = pivot(f'doigt_{s}_{k}b', p0+d*la, q0, ax); PVD[s, k] = (p0, d, ax, la, lb, r, q0, q1); DOI[s].append((q0, q1))

# ================ TÊTE : calotte double de cuivre, face de compteur, 48 cames au hublot gauche
_pt = [(86.,6.,6.,-4.6), (86.7,9.6,10.,-5.), (89.2,12.6,13.2,-5.), (93.,14.7,15.2,-4.6), (98.,15.7,16.1,-4.2), (104.,15.8,16.1,-4.), (109.,14.8,15.,-3.6), (113.,12.3,12.4,-3.2), (116.,8.,8.,-3.), (117.3,3.6,3.6,-3.), (117.5,.2,.2,-3.)]
_a = np.array([tuple(p) for p in lissage([p[:3] for p in _pt], 220)]); _b = np.array([tuple(p) for p in lissage([(p[3],0,0) for p in _pt], 220)])[:,0]; _z = np.maximum.accumulate(_a[:,0]); _d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_a, axis=0), axis=1))]; _d /= _d[-1]; ET = 2.35
def _tt(v): return [np.interp(v, _d, q) for q in (_a[:,0], _a[:,1], _a[:,2], _b)]
def _tz(z): return [np.interp(z, _z, q) for q in (_a[:,1], _a[:,2], _b)]
def ftete(u, v): z, ax, ay, yc = _tt(v); a = 2*np.pi*u; g = lambda q: np.sign(q)*np.abs(q)**(2/ET); return np.stack([ax*g(np.sin(a)), yc-ay*g(np.cos(a)), z], 1)
def surt(a, z, dehors=0.):
    """point et normale de la tête à l'azimut a (0 = face, 90 = sa gauche) et à la hauteur z"""
    def f(a, z): ax, ay, yc = _tz(z); g = lambda q: np.sign(q)*np.abs(q)**(2/ET); return V3((ax*g(math.sin(a)), yc-ay*g(math.cos(a)), z))
    a = rad(a); p = f(a, z); n = (f(a+.02, z)-f(a-.02, z)).cross(f(a, z+.15)-f(a, z-.15)).normalized(); n = n if n.dot(p-V3((0,-4,100))) > 0 else -n; return p+n*dehors, n
QT = surface(ftete, 300, 190, 0); PT, NT, TT_ = QT; az = np.degrees(np.arctan2(PT[:,0], -(PT[:,1]+4.2))); zt = PT[:,2]; aa = np.abs(az)
def disque(a, z, r, Q=QT, s=surt): p = np.array(s(a, z)[0]); return r-np.linalg.norm(Q[0]-p, axis=1)
HUB = (97., 99.6, 5.7)
with pris(TETE):
    i_ = surface(ftete, 110, 70, 0); maillage('Crane_joint', i_[0]-i_[1]*.35, i_[2], 'bitume', lisse=70.)
    face = np.minimum.reduce([(60-aa)*.275, zt-88.3, 104.2-zt+.9*np.cos(np.radians(az*1.5))]); face = np.where(face > 0, face, face)
    tol('Face', QT, face, LAM, vis_=(.75, 4.6, .2), graine=5, bosse=.12, base_=.25, ep=.28)
    cal = np.maximum(zt-105.3-.9*np.cos(np.radians(np.minimum(aa, 60)*1.5))*(aa < 60), np.minimum((aa-62.5)*.275, zt-90.2)); cal = np.minimum(cal, -disque(*HUB)); cote_d = az < 0
    tol('Calotte', QT, np.minimum(cal, np.where(aa < 177.6, 9, -1)), CUI_, base_=.75, ep=.3, riv=(.7, 1.15, .17), graine=11, bosse=.16, r=.3, allege=.6)
    for a in (0, 180):                                                                                             # couture sagittale de la double calotte : bande rivetée
        L = [surt(a, z, 1.05)[0] for z in np.linspace(93 if a else 107.2, 112.6, 14)]; bande('Couvre_joint', L, 1.7, .22, LAM, UX); rivets([surt(a, z, 1.2)[0]+UX*sx*.55 for z in np.linspace(94 if a else 108, 112.4, 13 if a else 5) for sx in s_], [surt(a, z)[1] for z in np.linspace(94 if a else 108, 112.4, 13 if a else 5) for _ in s_], .14)
    pa, na = surt(-46, 110.4); piece = np.minimum.reduce([3.6-np.abs((PT-np.array(pa))@np.array((na.cross(UZ)).normalized())*1.-.22*(zt-110.4)), 2.7-np.abs(zt-110.4+.12*(PT[:,0]-pa.x))]); piece[np.linalg.norm(PT-np.array(pa), axis=1) > 7] = -9
    tol('Piece_calotte', QT, piece, 'tole', base_=1.05, ep=.2, riv=(.45, .95, .15), graine=21, rm='acier')           # soudure refusée, on a riveté
    # couronne : collecteur et neuf échappements dépareillés
    c0 = V3((0,-3,115.4)); arc('Collecteur', c0, 7.6, 7.6, 0, 360, 34, [(.62*math.cos(t), .62*math.sin(t)) for t in np.linspace(0, 6.283, 8, endpoint=False)], LAM, lisse=80.); COURONNE = []
    for i in range(9):
        a = i*2*math.pi/9+.2; p = c0+V3((7.6*math.sin(a), -7.6*math.cos(a), .2)); d = V3((.28*math.sin(a), -.28*math.cos(a), 1)).normalized(); h = (3.1,3.5,2.7,3.6,3.2,2.2,3.5,3.,3.3)[i]; r = (.62,.62,.7,.62,.55,.8,.62,.62,.7)[i]; m = (LAI, CUI_, LAI, LAI, 'acier', CUI_, LAI, CUI_, LAI)[i]
        tour('Echappement', arrondir([(r*1.5,-.2), (r*1.5,.35), (r,.5), (r*.86,h*.72), (r*1.35,h), (r*1.05,h), (r*.6,h*.72)], .08), repere(p, d), m, 14); tour('Trou_echappement', [(r*.75,h*.8), (0,h*.8)], repere(p, d), 'trou', 10); COURONNE.append((p+d*(h+.3), d))
        vis(c0+V3((7.6*math.sin(a+.35), -7.6*math.cos(a+.35), .55)), UZ, .15)
    F = repere((0,-3,116.8), UZ); tour('Bouchon_eau', arrondir([(2.9,0), (2.9,.7), (2.3,.8), (2.3,1.5), (2.6,1.6), (2.6,2.2), (1.,2.4), (0,2.4)], .1), F, LAI); couronne_vis(F, 2.55, 6, .13, .7); barre('Ailette_bouchon', F@V3((-2.1,0,2.5)), F@V3((2.1,0,2.5)), .28, LAI); chaine_p = [F@V3((2.2,0,2.4)), F@V3((3.8,.4,1.2)), F@V3((5.2,1.6,-.1))]; tuyau('Chainette', chaine_p, .12, 'acier', n=5)

# ---------------- yeux de compteur : cadran d'émail, puits, objectif orientable, aiguille, deux volets
OEIL = []; AIG = []; PAU = []; PAB = []
def oeil(k, a, z, Rr, sail, dv, lun, bague, bas=True, chiffres=True):
    p, n0 = surt(a, z); n = V3((math.sin(rad(a))*.42+dv[0], -1, dv[1])).normalized(); c = p+n*sail; F = base3(c, UX, n); X = F.to_3x3()@UX
    tour('Corps_oeil', arrondir([(Rr*.86,-sail-1.6), (Rr*.86,-1.5), (Rr*.98,-1.35), (Rr*.98,-.75), (Rr*.9,-.7)], .08), F, FER, 40); tour('Lunette', arrondir([(Rr*.9,-.8), (Rr*1.,-.7), (Rr*1.02,-.05), (Rr*.97,.12), (Rr*.9,.1), (Rr*.87,-.3), (Rr*.89,-.48)], .07), F, lun, 48); tour('Embase', arrondir([(Rr*1.12,-sail-1.2), (Rr*1.12,-sail+.35), (Rr*1.04,-sail+.5), (Rr*.86,-sail+.6)], .08), F, bague, 40)
    for i in range(8 if Rr > 3 else 4): t = i*2*math.pi/(8 if Rr > 3 else 4)+.3; vis(F@V3((Rr*1.*math.cos(t), Rr*1.*math.sin(t), -sail+.5)), n, .15, LAI if i % 3 else 'acier', 'fendue', False)
    tour('Email', [(Rr*.93,-.34), (Rr*.415,-.34)], F, 'email_blanc', 40); tour('Puits', [(0,-1.7), (Rr*.5,-1.7), (Rr*.5,-.33)][::-1], F, 'trou', 24); N = []; G = []
    div = 50 if Rr > 3 else 20
    for i in range(div):
        t = 2*math.pi*i/div; b = i % 5 == 0; r0, r1, w = Rr*(.74 if b else .8), Rr*.86, Rr*(.013 if b else .007); u, v = math.cos(t), math.sin(t); (G if i >= div*.8 else N).append([(r0*u-w*v, r0*v+w*u, -.32), (r0*u+w*v, r0*v-w*u, -.32), (r1*u+w*v, r1*v-w*u, -.32), (r1*u-w*v, r1*v+w*u, -.32)])
    for L, m in ((N, 'encre'), (G, 'encre_rouge')): maillage('Graduation', np.array(L).reshape(-1, 3), np.arange(len(L)*4).reshape(-1, 4), m).matrix_world = F
    if chiffres:
        for i in range(10): t = math.pi/2-2*math.pi*i/10; mot(str(i), F@T4(Rr*.655*math.cos(t), Rr*.655*math.sin(t), -.31), Rr*.17)
    q = pivot(f'oeil_{k}', c-n*1.3, TETE, n, X); OEIL.append(q)
    with pris(q):
        tour('Objectif', arrondir([(Rr*.3,-1.55), (Rr*.43,-1.2), (Rr*.43,.05), (Rr*.45,.12), (Rr*.45,.42), (Rr*.4,.5), (Rr*.36,.42), (Rr*.35,.1), (Rr*.33,-.16), (Rr*.31,-1.5)], .05), F, LAI, 28)
        for i in range(24 if Rr > 3 else 12): t = i*2*math.pi/(24 if Rr > 3 else 12); barre('Moletage', F@V3((Rr*.452*math.cos(t), Rr*.452*math.sin(t), .16)), F@V3((Rr*.452*math.cos(t), Rr*.452*math.sin(t), .4)), .05, LAM, n=4)
        nb = 9; I = []                                                                                             # neuf lames d'iris
        for i in range(nb): t0 = 2*math.pi*i/nb; I.append([(Rr*.38*math.cos(t0), Rr*.38*math.sin(t0), .12), (Rr*.38*math.cos(t0+.75), Rr*.38*math.sin(t0+.75), .1), (Rr*.17*math.cos(t0+1.15), Rr*.17*math.sin(t0+1.15), -.06), (Rr*.17*math.cos(t0+.4), Rr*.17*math.sin(t0+.4), .0)])
        maillage('Lames', np.array(I).reshape(-1, 3), np.arange(nb*4).reshape(-1, 4), 'cuivre', lisse=10.).matrix_world = F; tour('Fond_iris', [(Rr*.4,-.12), (Rr*.2,-.14)], F, 'trou', 18); fi = tour('Filament', [(Rr*.21,-.14), (Rr*.13,-.12), (0,-.11)], F, 'lueur', 18); fi['intensite'] = .1
        tour('Verre_oeil', [(Rr*.37*math.sin(t), .2+Rr*.17*math.cos(t)) for t in np.linspace(1.57, 0, 7)], F, 'verre', 22)
    g = pivot(f'aiguille_{k}', c, TETE, n, X); AIG.append(g)
    with pris(g): tour('Moyeu_aiguille', [(Rr*.54,-.36), (Rr*.54,-.2), (Rr*.47,-.2), (Rr*.47,-.36)], F, 'encre', 22); maillage('Aiguille', [(Rr*.52,-Rr*.035,-.22), (Rr*.84,0,-.22), (Rr*.52,Rr*.035,-.22)], [(0,1,2)], 'encre').matrix_world = F
    def volet(nom, t0, t1, m, cote, Rl):
        nt, nf = (12, 18) if Rr > 3 else (8, 12); V = []
        for e in (0, .16):
            for t in np.radians(np.linspace(t0, t1, nt)):
                for f in np.radians(np.linspace(-82, 82, nf)): r = Rl+e; V.append(F@V3((r*math.sin(f), r*math.cos(f)*math.sin(t), r*math.cos(f)*math.cos(t)*.62)))
        kk = nt*nf; Fa = [[i*nf+j, i*nf+j+1, (i+1)*nf+j+1, (i+1)*nf+j] for i in range(nt-1) for j in range(nf-1)]; bd = list(range(nf))+[i*nf+nf-1 for i in range(1, nt)]+[(nt-1)*nf+j for j in range(nf-2, -1, -1)]+[i*nf for i in range(nt-2, 0, -1)]; solide(nom, V, [f[::-1] for f in Fa]+[[kk+v for v in f] for f in Fa]+[[u, w, kk+w, kk+u] for u, w in zip(bd, bd[1:]+bd[:1])], m, 45.)
        L = [F@V3(((Rl+.2)*math.sin(f), (Rl+.2)*math.cos(f)*math.sin(rad(cote)), (Rl+.2)*math.cos(f)*math.cos(rad(cote))*.62)) for f in np.radians(np.linspace(-80, 80, 17))]; tuyau('Ourlet_volet', L, .15, LAI, lisse=False, n=6); return L
    q = pivot(f'paupiere_{k}', c, TETE, X, n); PAU.append(q)
    with pris(q):
        volet('Volet', 42, 112, LAM if k != 1 else 'tole', 42, Rr*1.05)
        for s in s_: tour('Axe_volet', arrondir([(0,-.3), (.42,-.3), (.42,.35), (.2,.4), (0,.4)], .06), repere(c+X*s*(Rr*1.06), X*s), LAI, 12)
    if bas:
        q = pivot(f'volet_bas_{k}', c, TETE, X, n); PAB.append(q)
        with pris(q): volet('Volet_bas', -52, -100, LAM if k != 1 else 'tole', -52, Rr*1.02)
    for s in s_: bande('Bras_volet', [c+X*s*(Rr*1.1), c+X*s*(Rr*1.12)-n*1.2, c+X*s*(Rr*1.08)-n*(sail+.3)], .7, .16, FER, UZ)
    ancre('regard', c+n*.6, n, parent=OEIL[-1]); lampe(c+n*1.2, 2. if Rr > 3 else .8, (1.,.66,.3), 1.6, tuple(n), 80., OEIL[-1], groupe='logis'); return F
with pris(TETE):
    FO = [oeil(0, 25., 97.4, 4.75, 2.5, (.02,-.03), LAI, LAM), oeil(1, -25.5, 96.7, 4.1, 2.9, (-.02,-.02), 'acier', FER), oeil(2, -5., 107.6, 2.15, 2.3, (0,-.02), LAI, 'fer_noir', False, False)]
    SOU = []                                                                                                       # sourcils : réglettes de laiton sur axe, coin intérieur relevé
    for k, az_, z_, Rr, sail in ((0, 25., 97.4, 4.75, 2.5), (1, -25.5, 96.7, 4.1, 2.9)):
        F = FO[k]; sg = 1 if az_ > 0 else -1; nf = (F.to_3x3()@UZ).normalized(); R_ = Rr*1.34
        L = [F@V3((R_*math.cos(t), R_*math.sin(t)-sg*R_*math.cos(t)*.22, 1.5)) for t in np.radians(np.linspace(48, 132, 11))]; c_ = L[5]
        q = pivot(f'sourcil_{k}', c_, TETE, nf, F.to_3x3()@UX); SOU.append((q, sg))
        with pris(q):
            bande('Sourcil', L, 1.4, 1., LAI, nf); [tour('Embout_sourcil', [(0,-.45), (.85,-.45), (.85,.45), (.45,.65), (0,.65)], repere(p_, nf), 'fer_noir', 12) for p_ in (L[0], L[-1])]
            barre('Axe_sourcil', c_, c_-nf*(sail+3.2), .42, 'acier', n=8); vis(c_+nf*.75, nf, .24, 'acier', 'fendue', False)
    # courant des yeux : boîte à bornes au front, trois câbles, chacun à son œil
    pb, nb_ = surt(9.5, 104.6, .5); Fb = base3(pb, nb_.cross(UZ)*-1, nb_); boite('Boite_bornes', (0,0,.35), (3.,1.9,1.), FER, .15, Fb); [vis(Fb@V3((x,.0,.85)), nb_, .16, LAI, 'fendue') for x in (-.95,0,.95)]
    tuyau('Cable_oeil', [Fb@V3((1.,-.8,.4)), surt(17, 103.4, 1.2)[0], surt(22, 102.4, 1.5)[0]], .2, 'bitume', n=7); tuyau('Cable_oeil', [Fb@V3((-1.2,-.8,.4)), surt(-2, 102.6, 1.)[0], surt(-14, 101.6, 1.2)[0], surt(-20, 101., 1.6)[0]], .2, 'bitume', n=7); tuyau('Cable_oeil', [Fb@V3((-1.2,.5,.4)), surt(2.5, 106.4, 1.3)[0], surt(-1, 106.8, 2.)[0]], .2, 'bitume', n=7)
    tuyau('Cable_oeil', [Fb@V3((.6,.8,.4)), surt(14, 107., 1.4)[0], surt(20, 110., 1.5)[0], surt(26, 112.4, 1.2)[0]], .26, 'bitume', n=7); tour('Passe_fil', [(.7,-.6), (.7,.3), (.4,.5), (.3,.5)], repere(*surt(26.5, 112.6, 1.05)), LAI, 12)

# ---------------- bouche : boîte à anches, mentonnière portée par deux bras
with pris(TETE):
    p, n = surt(0, 90.4, .55); Fm = base3(p, UX, n); plaque('Boite_anches', [rectangle(10.4, 3., .7)]+[rectangle(.5, 1.7, .2, x, .1) for x in np.arange(-3.6, 3.7, .9)], .4, Fm, LAI, .07); boite('Fond_anches', (0,.1,-.5), (8.4,2.,.5), 'trou', .05, Fm)
    for i, x in enumerate(np.arange(-3.6, 3.7, .9)): boite('Anche', (x,.1+.1*(i % 2),-.22), (.26,1.5,.08), 'bronze', .02, Fm)
    for x in (-4.6, 4.6): vis(Fm@V3((x,.1,.2)), n, .2, 'acier', 'fendue')
    for s in s_: p, n = surt(s*78, 90.6, .3); tourillon(p+n*.5, n, 1.25, 1.8, LAM, 5, False)
with pris(MACH):
    arc('Mentonniere', (0,-5.1,87.4), 11.8, 12.9, -44, 44, 24, [(-1.6,-2.1), (-.2,-2.2), (.5,-1.6), (.7,-.2), (.55,.9), (.1,1.1), (-.5,1.), (-.3,-1.2), (-1.6,-1.5)], LAM); arc('Lisere_menton', (0,-5.1,87.4), 12.45, 13.55, -43, 43, 24, [(-.2,.75), (.12,.75), (.12,1.12), (-.2,1.12)], 'acier')
    for a in range(-36, 37, 12): p = V3((12.45*math.sin(rad(a)), -5.1-13.55*math.cos(rad(a)), 86.8)); vis(p, (math.sin(rad(a)), -math.cos(rad(a)), -.1), .17, 'acier', 'fendue')
    for s in s_:
        L = [V3((s*8.6,-14.4,87.2)), V3((s*11.6,-11.6,88.2)), surt(s*66, 89.8, 1.4)[0], surt(s*78, 90.6, 1.9)[0]]; bande('Bras_menton', lissage(L, 12), 1.1, .3, FER, UZ); vis(L[0]+V3((s*.2,-.2,.1)), (s*.7,-.7,0), .22)


# ---------------- hublot des cames, côté gauche ; niveau d'eau et écouteur, côté droit
with pris(TETE):
    ph, nh = surt(HUB[0], HUB[1], .5); Fh = base3(ph, nh.cross(UZ)*-1, nh); Rh = 5.3
    tour('Hublot', arrondir([(Rh*.94,-1.2), (Rh*1.2,-.8), (Rh*1.2,.45), (Rh*1.12,.6), (Rh*1.04,.62), (Rh*.98,1.05), (Rh*.88,1.1), (Rh*.86,-.8)], .09), Fh, LAI, 48); couronne_vis(Fh, Rh*1.11, 10, .19, .55)
    tour('Chambre', [(Rh*.93,-.6), (Rh*.93,-7.), (0,-7.)], Fh, 'trou', 30); tour('Verre_hublot', [(Rh*.9*math.sin(t), .75+.35*math.cos(t)) for t in np.linspace(1.57, 0, 6)], Fh, 'verre', 32)
    X = Fh.to_3x3()@UX; ca = np.random.default_rng(48); wc = .12
    for j, y in enumerate((2.3, -2.3)):                                                                            # deux arbres couplés 46/46 au module 1
        c = Fh@V3((0,y,-3.2)); ax = repere(c, X); sg = 1 if j else -1; V = []; Fc = []; b = 0; n = 16
        for i in range(17):
            x = -3.9+i*.47; e0 = .16; lob = ca.uniform(0, 6.28); h_ = ca.uniform(.25, .75) if ca.random() > .3 else 0.
            for z in (x-e0, x+e0): V += [(q*math.cos(t), q*math.sin(t), z) for t in np.linspace(0, 2*np.pi, n, endpoint=False) for q in (1.25+h_*max(0, math.cos((t-lob)))**3,)]
            Fc += [[b+k, b+(k+1) % n, b+n+(k+1) % n, b+n+k] for k in range(n)]+[[b+k for k in range(n)][::-1], [b+n+k for k in range(n)]]; b += 2*n
        o = maillage('Cames', V, Fc, LAI, lisse=35.); o.matrix_world = ax; r_ = rotor(o, sg*wc); attacher(barre('Arbre_cames', ax@V3((0,0,-4.6)), ax@V3((0,0,4.8)), .4, 'acier_poli', n=10), r_)
        attacher(rotor(tour('Came_vierge', [(1.35,-.14), (1.35,.14), (0,.14)], ax@T4(0,0,-4.35), 'cuivre', 18), sg*wc), None)
    M1 = repere(Fh@V3((0,-2.3,-3.2)), X)@T4(0,0,4.35); vz = (M1.inverted()@(Fh@V3((0,2.3,-3.2)))); an_ = math.atan2(vz.y, vz.x); roue('Couplage_cames_a', .1, 46, .32, M1, LAM, wc, trou=.4, bras=5); M2, ph_ = engrener(M1, .1, 46, 46, an_); roue('Couplage_cames_b', .1, 46, .32, M2@RZ(ph_), LAI, -wc, trou=.4, bras=5)
    oscillant(tour('Balancier', arrondir([(1.7,-.12), (1.9,-.12), (1.9,.12), (1.7,.12), (1.7,-.12)], .02), Fh@T4(-2.4,0,-1.1), LAI, 24), 1.9, 1.25); bo = barre('Bras_balancier', Fh@V3((-4.1,0,-1.1)), Fh@V3((-.7,0,-1.1)), .12, LAI, n=6); bo2 = bo; o = bo
    barre('Pont_balancier', Fh@V3((-2.4,-4.6,-.75)), Fh@V3((-2.4,4.6,-.75)), .26, LAM, n=8); tour('Rubis', [(.5,-.55), (.5,-.3), (.2,-.25), (0,-.25)], Fh@T4(-2.4,0,0), 'acier', 12)
    plaquette(surt(97, 91.8, 1.15)[0], surt(97, 91.8)[1], [(0,'48 CAMES',.62)], 5.6, 1.1)
    # niveau de la chemise
    pg = [surt(-88, z, 2.3)[0] for z in (93.2, 104.6)]; dg = (pg[1]-pg[0]).normalized(); barre('Verre_niveau', pg[0], pg[1], .62, 'verre', n=14); barre('Eau', pg[0], pg[0].lerp(pg[1], .57), .42, 'email_bleu', n=10)
    for i, z in enumerate((93., 104.8)):
        p, n = surt(-88, z, .8); q = pg[i]; barre('Raccord_niveau', p, q, .75, LAI, n=14); tour('Ecrou_niveau', [(1.,-.5), (1.,.5), (.75,.8), (.6,.8)], repere(q, dg*(1 if i == 0 else -1)), LAI, 6); tour('Embase_niveau', [(1.7,-.3), (1.7,.3), (.9,.5), (.7,.5)], repere(p, n), LAM, 18); [vis(repere(p, n)@V3((1.3*math.cos(t), 1.3*math.sin(t), .3)), n, .12) for t in (.5, 2.6, 4.7)]
        volant(q+n*1.5 if i else q+n*1.3, n, .85, 'peinture_rouge', 4, .6)
    for s in s_: barre('Garde_niveau', pg[0]+surt(-88, 99)[1]*.5+UY*s*.75, pg[1]+surt(-88, 99)[1]*.5+UY*s*.75, .1, 'acier', n=5)
    pe, ne = surt(-124, 98, .9); Fe = base3(pe, ne.cross(UZ), ne); plaque('Ecouteur', [cercle(0, 0, 3.)]+[cercle(r*math.cos(t), r*math.sin(t), .32, 7) for r, m in ((1., 5), (2.1, 10)) for t in np.arange(m)*6.283/m], .35, Fe@T4(0,0,.8), LAM, .08); tour('Cuve_ecouteur', arrondir([(3.3,-.4), (3.3,.75), (3.,.95), (2.8,.9), (2.8,.2), (0,.2)], .08), Fe, FER); couronne_vis(Fe, 3.12, 4, .14, .85)
    # nuque : raccord de la chemise vers la cheminée haute, purge
    pn, nn = surt(196, 95.5, .9); tour('Raccord_nuque', arrondir([(2.,-.3), (2.,.5), (1.3,.7), (1.3,1.8), (1.6,1.9), (1.6,2.7), (1.,2.8)], .07), repere(pn, nn), LAI); couronne_vis(repere(pn, nn), 1.65, 6, .13, .45); NUQ = pn+nn*2.6
    mot('IX', base3(surt(38, 108.8, 1.12)[0], UZ.cross(surt(38, 108.8)[1]), surt(38, 108.8)[1]), 2.6, 'peinture_creme')

# ================ COU trop fin : colonne à rotule, soufflet court, deux tirants à ressort
with pris(TRO): tour('Plateau_cou', arrondir([(0,-.35), (6.7,-.35), (6.7,.35), (3.,.5), (0,.5)], .1), T4(0,-.4,79.2), FER, 28); couronne_vis(T4(0,-.4,79.2), 4.8, 6, .18, .34)
with pris(COU):
    tour('Colonne_cou', arrondir([(2.1,-1.5), (2.1,1.), (1.35,1.4), (1.35,5.4), (2.,6.), (2.6,7.4), (2.6,9.2), (0,9.2)], .12), repere((0,-1.2,78.6), (0,-.16,1)), 'acier', 20)
    P = lissage([(0,-1.,79.6), (0,-1.6,82.5), (0,-2.2,86.4)], 15); tuyau('Soufflet_cou', P, 2.3, 'bitume', lisse=False, rayons=[1.16 if i % 2 else .92 for i in range(15)], n=22)
    for s in s_:
        ressort((s*3.6,1.4,79.), (s*3.4,.8,86.8), .62, .13, 7); barre('Tirant_cou', (s*3.6,1.4,77.8), (s*3.4,.8,87.6), .2, 'acier_poli', n=8); tour('Ecrou_tirant', [(.6,-.3), (.6,.4), (0,.5)], repere((s*3.6,1.4,79.), UZ), LAI, 6)
        flex([(s*2.8,-3.6,79.4), (s*4.4,-5.4,82.), (s*3.6,-5.,87.4)], .34, 'cuivre' if s > 0 else 'bitume')
    flex([(-1.2,3.6,79.), (-1.6,5.4,82.6), (-1.2,4.2,87.6)], .42, 'bitume')

# ================ TRONC : cage trop légère, coque de laiton en deux moitiés dont une manque de fenêtre
ST = np.array([(57.6,7.4,6.2,1.), (61.5,10.2,8.,.6), (68,11.7,9.,.2), (73.5,11.5,8.7,.2), (77.4,9.2,7.4,.1), (80.2,5.6,5.6,-.2)]); EXT = 2.6
_st = np.array([tuple(p) for p in lissage([p[:3] for p in ST], 120)]); _sy = np.array([p[0] for p in lissage([(q,0,0) for q in ST[:,3]], 120)])
def st(z): return [np.interp(z, _st[:,0], q) for q in (_st[:,1], _st[:,2], _sy)]
def ftronc(u, v): z = 57.6+22.6*v; ax, ay, yc = st(z); a = 2*np.pi*u; g = lambda q: np.sign(q)*np.abs(q)**(2/EXT); return np.stack([ax*g(np.sin(a)), yc-ay*g(np.cos(a)), z], 1)
def sur(x, z, dehors=0.):
    f = lambda X, Z: -(st(Z)[1]*(1-min(abs(X/st(Z)[0]), .999)**EXT)**(1/EXT))+st(Z)[2]; y = f(x, z); n = V3(((f(x+.2, z)-f(x-.2, z))/.4, -1, (f(x, z+.2)-f(x, z-.2))/.4)).normalized(); return V3((x, y, z))+n*dehors, n
def cote(a, z, dehors=0.):
    def f(a, z): ax, ay, yc = st(z); g = lambda q: math.copysign(abs(q)**(2/EXT), q); return V3((ax*g(math.sin(a)), yc-ay*g(math.cos(a)), z))
    a = rad(a); p = f(a, z); n = (f(a+.02, z)-f(a-.02, z)).cross(f(a, z+.15)-f(a, z-.15)).normalized(); n = n if n.dot(p-V3((0,0,p.z))) > 0 else -n; return p+n*dehors, n
QC = surface(ftronc, 250, 130, 0); PC = QC[0]; x, y, z = PC.T
cadre = lambda x0, x1, z0, z1, r=1.6: r-np.sqrt(np.maximum(np.maximum(x0+r-x, x-x1+r), 0)**2+np.maximum(np.maximum(z0+r-z, z-z1+r), 0)**2)-np.minimum(np.maximum(np.maximum(x0+r-x, x-x1+r), np.maximum(z0+r-z, z-z1+r)), 0)
with pris(TRO):
    fen = np.where(y < 0, cadre(.5, 8.7, 62., 74.2), -9.); dos = 5.6-y; flanc = np.where(np.abs(y-.4) < 6, np.minimum(3.3-np.abs(y-.6), 3.8-np.abs(z-66.4)), -9.)   # côtés ouverts : on voit au travers
    tol('Coque_droite', QC, np.minimum.reduce([-.25-x, z-60.4, 76.4-z, dos, -flanc]), LAM, riv=(.6,1.05,.15), graine=4, bosse=.12, allege=.5); tol('Coque_gauche', QC, np.minimum.reduce([x+.1, z-60.4, 76.4-z, dos, -fen, -flanc]), LAM, riv=(.6,1.05,.15), graine=8, bosse=.12, allege=.55)
    tol('Collet', QC, np.minimum.reduce([z-75.7, 79.6-z, 9-y]), CUI_, base_=.4, vis_=(.8,3.2,.17), graine=6, allege=.4)
    arc('Cercle_bas', (0,.75,60.5), 9.3, 7.4, 0, 360, 40, [(-1.4,-.7), (.4,-.7), (.55,-.4), (.55,.5), (.3,.75), (-1.4,.75)], FER); boite('Plancher', (0,1.2,59.6), (15,10.5,1.1), 'fonte', .25)
    boite('Dos_plaque', (0,8.1,69.4), (18.5,1.1,19.4), FER, .25); boite('Traverse_haute', (0,.6,75.8), (19,9,1.8), 'fonte', .4)
    for sx in s_:
        for zz in (62., 69.4, 76.8): vis((sx*8.3,8.64,zz), UY, .22)
        barre('Montant', (sx*7.6,5.4,60), (sx*7.6,5.4,76), .75, 'acier', n=12); 
        for zz in (63.8, 69.): bande('Cote', [cote(sx*t, zz, -.05)[0] for t in np.linspace(62, 132, 9)], 1.1, .3, FER, UZ)           # deux côtes de fer, vues par les flancs ouverts
    tuyau('Arete_colonne', [(0,3.6,59), (0,4.4,68), (0,3.,76)], 1.5, 'acier', n=16); [tour('Bague_colonne', arrondir([(1.5,-.45), (2.1,-.45), (2.1,.45), (1.5,.45)], .08), repere((0,3.6+.8*math.sin((zz-59)/17*3.1),zz), UZ), LAM, 18) for zz in (62., 65., 68., 71., 74.)]
    # couture : fermoirs, dont un remplacé par un fil d'acier
    for zz in (62.2, 73.6): p, n = sur(-.2, zz, .42); boite('Fermoir', (0,0,0), (2.8,1.1,.36), LAI, .08, base3(p, UX, n)); [vis(p+UX*q+n*.12, n, .15) for q in (-.95,.95)]
    p, n = sur(-.2, 68., .36); [barre('Fil_couture', p+V3((-1.1,-.05,dz)), p+V3((1.1,-.05,-dz)), .09, 'acier', n=5) for dz in (.5, .1, -.45)]
    # pompe à huile de fortune : moteur, train au module 2, coulisse, pompe. Seule source d'huile tant qu'il n'y a pas de cuve
    boite('Fond_fenetre', (4.6,-2.6,68.2), (10.4,.5,14.), FER, .08); w0 = 1.1; Yg = -5.7
    G1 = repere((4.5,Yg,67.9), -UY); w1 = -w0*14/40; r1 = roue('Pompe_40', .2, 40, .75, G1, LAI, w1, trou=.5, bras=5); G0, ph0 = engrener(G1, .2, 40, 14, rad(60)); roue('Pompe_14_moteur', .2, 14, 1.05, G0@RZ(ph0), 'acier', w0, trou=.35)
    G2 = G1@T4(0,0,.95); roue('Pompe_14b', .2, 14, .8, G2, 'acier', w1, trou=.5); G3, ph3 = engrener(G2, .2, 14, 26, rad(248)); w3 = -w1*14/26; r3 = roue('Pompe_26', .2, 26, .55, G3@RZ(ph3), CUI_, w3, trou=.4, bras=4)
    c3 = G3.translation; ec = 1.15; mp = barre('Maneton', c3+V3((0,.2,ec)), c3+V3((0,-1.25,ec)), .26, 'acier_poli', n=10); attacher(mp, r3)
    Fy = base3(c3+V3((0,-.78,0)), UX, -UY); cad = [plaque('Coulisse', [rectangle(1.15, 3.6, .3), rectangle(.56, 2.9, .2)], .3, Fy, LAM, .05)]                                                                    # cadre : la rotation devient va-et-vient sans bielle
    tp = barre('Tige_pompe', c3+V3((.5,-.78,0)), c3+V3((3.1,-.78,0)), .24, 'acier_poli', n=10); piv = piston(tp, 2*ec, abs(w3), 0. if w3 < 0 else .5); attacher(cad, piv)
    tour('Corps_pompe', arrondir([(0,2.3), (1.,2.3), (1.,2.8), (.8,2.9), (.8,5.2), (1.,5.3), (1.,5.7), (0,5.7)], .07), repere(c3+V3((0,-.78,0)), UX), LAI, 18); boite('Patte_pompe', c3+V3((4.2,.9,-.7)), (2.2,3.4,.9), FER, .1)
    tour('Moteur', arrondir([(0,.6), (1.9,.6), (2.1,.8), (2.1,1.2), (2.3,1.3), (2.3,5.6), (0,5.6)], .1), repere((G0.translation.x,Yg-.1,G0.translation.z), UY), 'fonte', 22)
    for g, d_, r in ((G1,1.75,.42), (G3,1.1,.34), (G0,.9,.3)): c = g.translation; barre('Arbre_pompe', (c.x,-2.5,c.z), (c.x,Yg-d_,c.z), r, 'acier_poli', n=10); tour('Palier', arrondir([(r*2.8,0), (r*2.8,.5), (r*1.9,.8), (r*1.9,1.6), (0,1.6)], .06), repere((c.x,-2.8,c.z), -UY), 'bronze', 16)
    pc = c3+V3((5.2,-.9,.2)); conduite([pc+V3((-1.2,.0,.6)), pc+V3((-1.2,0,2.2)), (8.4,-4.6,67.4), (8.2,-3.,73.)], .3, CUI_, coude=.8)
    # détendeur bridant, plomb de la Fonderie (COUL-01) ; manomètre d'huile
    p, n = cote(47, 63.2, .3); Fd = repere(p+n*1.2, UZ); tour('Detendeur', arrondir([(0,-2.2), (.9,-2.2), (1.1,-1.8), (1.1,.4), (1.5,.5), (1.5,1.1), (1.,1.2), (1.,3.6), (1.25,3.8), (1.25,4.4), (.5,4.6), (.5,5.4), (0,5.4)], .08), Fd, LAI, 20); boite('Bride_detendeur', p+n*.5+UZ*-.4, (1.6,1.8,1.4), FER, .1); tuyau('Fil_plomb', [Fd@V3((.55,0,5.)), Fd@V3((1.5,.4,4.2)), Fd@V3((1.75,.2,2.4))], .05, 'acier', n=4); tour('Plomb', arrondir([(0,-.16), (.62,-.16), (.62,.16), (0,.16)], .06), repere(Fd@V3((1.8,.15,2.)), n), 'zinc', 14)
    conduite([Fd@V3((0,0,-2.)), Fd@V3((0,.0,-3.6)), (6.4,-3.2,58.8), (5.6,-1.,58.8)], .3, CUI_, coude=.7)
    p, n = sur(5.9, 76.9, .75); cadran(base3(p, UX, n), 1.55, 100, 25, 21, 20, (.07, 1.9)); boite('Patte_mano', p-n*.3, (1.6,1.2,1.6), FER, .1)
    pl, nl = sur(-4.9, 75.1, .42); plaquette(pl, nl, [(.38,'IX-1147',.95), (-.5,'PROPRIÉTÉ DE LA FONDERIE',.4)], 7., 1.9)

# ================ DOS : gouttière vide, sangles ouvertes, bouche à 62, cheminées inégales, contrepoids
CV = V3((0,15.4,0)); RG = 6.7; SAN = {}
with pris(TRO):
    coque('Gouttiere', (0,15.4,64.6), (0,15.4,79.6), -UY, [(0,RG+.4), (.03,RG), (.97,RG), (1,RG+.4)], -98, 98, 26, .22, 'fer_blanc'); boite('Selle', (0,8.9,72), (7,1.6,11), FER, .2)
    P, N = sur_coque((0,15.4,64.6), (0,15.4,79.6), -UY, [(0,RG), (1,RG)], 1., [(q, t) for q in (.09,.91) for t in np.arange(-88, 89, 11)]); rivets([p-n*.2 for p, n in zip(P, N)], [-n for n in N], .15)
    for q in (.24, .76): arc('Berceau', (0,15.4,64.6+15*q), RG, RG, -94, 94, 22, [(-.0,-.75), (.55,-.75), (.55,.75), (0,.75)], LAM)
    for t in (-52, 52):                                                                                             # quatre pattes percées, trous sans boulons
        for zz in (66.4, 77.8): a = rad(t); d = V3((math.sin(a), -math.cos(a), 0)); c = V3((0,15.4,zz))+d*(RG-.34); plaque('Patte_vide', [rectangle(2., 1.6, .25), cercle(0, 0, .42)], .3, base3(c, UZ.cross(d), -d), 'acier', .05); tour('Fond_trou', [(.42,0), (0,0)], repere(c+d*.12, -d), 'trou', 10)
    Fc = base3((0,15.4-RG+.26,75.2), -UX, UY); mot('CUVE :', Fc@T4(0,.9,0), 1.9, 'peinture_creme'); mot('PLUS TARD', Fc@T4(0,-1.1,0), 1.55, 'peinture_creme')
    plaque('Tablette', [rectangle(12.4, 9.4, 2.2), cercle(0, -.6, 1.1)], .5, T4(0,14.6,64.3), FER, .1); plaque('Joint_attente', [cercle(0, 0, 3.2), cercle(0, 0, 1.7)], .3, T4(0,14.,64.6), 'bitume', .05)
    for i in range(6): t = i*1.0472; tour('Trou_vis', [(.3,-.45), (.3,.02), (0,.02)], T4(4.1*math.cos(t),14+4.1*math.sin(t),64.545), 'trou', 8)
    # bouche à baïonnette : axe à 62 cm du sol, puis un bout de tube, puis un tampon
    BP = V3((0,8.6,62.)); Fb = repere(BP, UY); tour('Bouche', arrondir([(2.9,-.2), (2.9,.7), (2.,.9), (2.,3.2), (2.5,3.4), (2.5,4.), (1.95,4.2), (1.95,7.), (2.3,7.1), (2.3,7.8), (1.4,7.9), (1.3,5.6), (0,5.6)], .09), Fb, LAI, 32); tour('Fond_bouche', [(1.32,5.7), (0,5.7)], Fb, 'trou', 16); couronne_vis(Fb, 2.5, 6, .15, .7)
    for t in (.4, .4+math.pi): barre('Ergot', Fb@V3((1.8*math.cos(t), 1.8*math.sin(t), 6.)), Fb@V3((2.65*math.cos(t), 2.65*math.sin(t), 6.)), .32, 'acier', n=10)
    arc('Trait_craie', (0,0,0), 1.97, 1.97, 60, 170, 10, [(0,-.12), (.03,-.12), (.03,.12), (0,.12)], 'peinture_creme', Fb@T4(0,0,2.1)); ancre('prise_vapeur', Fb@V3((0,0,7.8)), UY, hauteur=62)
    barre('Bout_tube', (0,14,61.5), (0,14,66.4), 1.15, CUI_, n=16); tour('Tampon_tube', arrondir([(1.08,-.3), (1.55,-.2), (1.55,.8), (1.2,.95), (0,.95)], .1), T4(0,14,66.3), 'zinc', 18); tuyau('Fil_tampon', [V3((0,14,66.7))+V3((1.62*math.cos(t), 1.62*math.sin(t), .02*t)) for t in np.linspace(0, 12.8, 22)], .08, 'acier', lisse=False, n=5)
    # cheminée haute : chemise de tête ; cheminée basse : rien, tamponnée
    CH = V3((-11.2,12.2,67.)); dc = V3((-.07,.1,1)).normalized(); Fh_ = repere(CH, dc); hh = 57.5
    tour('Cheminee_haute', arrondir([(0,0), (2.6,0), (3.2,.5), (3.2,3.4), (2.5,4.), (2.35,4.2), (2.35,26), (2.1,26), (2.1,hh-7), (2.2,hh-6.5), (3.8,hh-1.6), (4.1,hh), (3.6,hh), (2.,hh-4.4)], .1), Fh_, FER, 28); tour('Conduit', [(2.15,hh-4.2), (0,hh-4.2)], Fh_, 'trou', 16); BCH = Fh_@V3((0,0,hh+.5))
    for q, m in ((9, LAM), (26, 'acier'), (43, LAM)): tour('Bride_cheminee', arrondir([(2.,-.75), (3.3,-.75), (3.35,-.12), (3.2,0), (3.35,.12), (3.3,.75), (2.,.75)], .08), Fh_@T4(0,0,q), m, 26); couronne_vis(Fh_@T4(0,0,q), 2.8, 6, .18, .7)
    plaque('Collier_cheminee', [rectangle(5.2, 1.8, .2)], .5, base3(Fh_@V3((1.2,-1.6,6.5)), UX, UZ), FER, .1); barre('Console_haute', (-8.6,8.2,73.6), Fh_@V3((.6,-1,6.5)), .5, FER, n=10); barre('Console_basse', (-8.6,8.2,65.), CH+V3((.6,-.6,1.2)), .5, FER, n=10)
    p = Fh_@V3((1.5,-.4,14)); q = Fh_@V3((1.4,.2,20)); tole_ = coque('Piece_cheminee', Fh_@V3((0,0,30)), Fh_@V3((0,0,36)), (.7,.7,0), [(0,2.17), (1,2.15)], -80, 80, 12, .12, 'tole_rouillee'); P, N = sur_coque(Fh_@V3((0,0,30)), Fh_@V3((0,0,36)), (.7,.7,0), [(0,2.19), (1,2.17)], 1., [(q_, t) for q_ in (.1,.9) for t in (-68,-34,0,34,68)]); rivets(P, N, .16)
    CB = V3((10.6,12.4,66.4)); db = V3((.06,.06,1)).normalized(); Fb_ = repere(CB, db); hb = 21.5
    tour('Cheminee_basse', arrondir([(0,0), (2.2,0), (2.6,.4), (2.6,2.6), (2.05,3.), (2.05,hb)], .1)+[(0,hb)], Fb_, CUI_, 28); tour('Bride_cheminee', arrondir([(2.,-.5), (2.8,-.5), (2.8,.5), (2.,.5)], .08), Fb_@T4(0,0,hb-3.6), LAM, 26)
    plaque('Tampon', [[(3.1*math.cos(t)*(1+.05*math.sin(3*t)), 3.1*math.sin(t)*(1+.04*math.cos(5*t))) for t in np.linspace(0, 6.283, 13, endpoint=False)]], .22, Fb_@T4(.2,.1,hb+.08), 'tole', .05); vis(Fb_@V3((.2,.1,hb+.24)), db, .42); barre('Etrier_tampon', Fb_@V3((-2.7,.1,hb+.36)), Fb_@V3((2.9,.1,hb+.36)), .22, 'acier', n=6)
    for sx in s_: tuyau('Fil_tampon', [Fb_@V3((sx*2.75,.1,hb+.4)), Fb_@V3((sx*2.75,.1,hb-1.5)), Fb_@V3((sx*2.5,.1,hb-3.))], .11, 'acier', n=5)
    barre('Console_haute', (8.6,8.2,73.6), Fb_@V3((-.6,-1.5,7.)), .5, FER, n=10); barre('Console_basse', (8.6,8.2,65.), CB+V3((-.8,-.8,1.2)), .5, FER, n=10)
    conduite([CB+V3((-.4,.2,.6)), CB+V3((-.6,.4,-2.2)), (5.4,13.,62.6), (3.4,13.4,63.2)], .55, CUI_, coude=1.2); tour('Bouchon', arrondir([(.8,-.2), (.95,-.1), (.95,1.), (0,1.2)], .08), repere((3.6,13.4,63.1), (-1,.1,.3)), 'zinc', 14)

with pris(COU): flex([NUQ, NUQ+V3((-1.6,4.2,-3.)), (-8.4,17.8,84.), Fh_@V3((1.5,.6,13.5))], .8, 'bitume'); tour('Piquage_cheminee', arrondir([(1.2,-1.2), (1.2,.4), (.9,.6)], .06), repere(Fh_@V3((1.7,.8,13.4)), V3((.75,.6,.35))), LAI, 14)
for s in s_:
    SAN[s] = [];
    for i, zz in enumerate((68.4, 76.)):
        c = V3((s*(RG+.35)*.99, 15.6, zz)); q = pivot(f'sangle_{s}_{i}', c, TRO); SAN[s].append(q); lo = (1.,.72)[i] if s > 0 else (.8,1.1)[i]
        with pris(q):
            barre('Axe_sangle', c-UZ*1.1, c+UZ*1.1, .3, 'acier', n=10); L = lissage([c, c+V3((s*1.2,1.6,-.2)), c+V3((s*2.4*lo,3.2,-2.6*lo)), c+V3((s*2.2*lo,3.6,-6.4*lo)), c+V3((s*(1.2+.6*i)*lo,3.4+i*.5,-10.*lo))], 15); bande('Sangle', L, 1.35, .12, 'mailles', V3((-s*.75,.65,0)))
            e = L[-1]; d = (L[-1]-L[-3]).normalized(); n_ = d.cross(V3((-s*.75,.65,0))).normalized()
            if s > 0: plaque('Boucle', [rectangle(2.1, 1.9, .3), rectangle(1.5, 1.1, .15)], .26, base3(e+d*.5, n_.cross(d), n_), LAI, .06); barre('Ardillon', e+d*1.2, e-d*.2+n_*.2, .11, 'acier', n=6)
            else: plaque('Embout', [rectangle(1.7, 1.2, .3)], .3, base3(e+d*.3, n_.cross(d), n_), LAI, .06)
with pris(TRO): boite('Socle_contrepoids', (0,7.,79.4), (6.4,3.4,2.6), 'fonte', .3); boite('Montant_contrepoids', (0,7.6,77.), (3.6,2.2,4.), FER, .2)
with pris(CPD):
    d = V3((.05,1,.2)).normalized(); Fq = repere((0,7.4,80.6), d); tourillon((0,7.4,80.6), UX, 1.15, 4.4, LAM, 5, True); barre('Tige_filetee', Fq@V3((0,0,.8)), Fq@V3((0,0,16.4)), .42, 'acier_poli', n=12)
    tuyau('Filet', [Fq@V3((.45*math.cos(t), .45*math.sin(t), 3.+t*.072)) for t in np.arange(0, 175, .9)], .07, 'acier', lisse=False, n=4)
    boite('Plomb_contrepoids', (0,0,0), (5.6,5.,4.6), 'zinc', .5, base3(Fq@V3((0,0,11.6)), UX, d)); [tour('Ecrou_contrepoids', [(1.05,-.45), (1.05,.45), (0,.5)] if i else [(1.05,-.45), (1.05,.45), (.4,.45)], Fq@T4(0,0,q), 'acier', 6) for i, q in enumerate((8.6, 14.6))]; mot('3,3 KG', base3(Fq@V3((0,0,13.92)), -UX, d), 1.15); boite('Butee', (0,0,0), (1.5,1.5,.5), LAI, .1, Fq@T4(0,0,16.4))

# ================ TAILLE et BASSIN : colonne nue, faisceau, caisse nickel-fer
with pris(LOM):
    for i, zz in enumerate((51.2, 53.4, 55.6, 57.6)): boite('Vertebre', (0,2.2+.2*i,zz), (4.6-.3*i,4.4,1.5), 'fonte' if i % 2 else 'acier', .35); barre('Axe_vertebre', (-3.1,2.2+.2*i,zz), (3.1,2.2+.2*i,zz), .45, 'acier_poli', n=10)
    barre('Colonne', (0,2.4,49), (0,2.6,59.4), 1.25, 'acier_poli', n=14)
    for s in s_: ressort((s*4.7,4.6,49.4), (s*4.9,4.4,59.2), .85, .17, 8); barre('Tirant', (s*4.7,4.6,48.6), (s*4.9,4.4,59.6), .28, 'acier_poli', n=8)
    for i, (x0, x1, m, r) in enumerate(((-3.6,-4.4,'bitume',.45), (-2.2,-1.6,CUI_,.36), (1.9,2.6,'bitume',.45), (3.4,4.6,CUI_,.36))): flex([(x0,-2.6,48.8), (x0*1.2,-4.4,52.), (x1*1.1,-4.8,56.), (x1,-3.6,60.)], r, m)
    for s in s_: verin((s*6.7,-.6,48.4), (s*6.9,-.4,59.4), 1.7, .75, .34, LAM, True, (BAS, TRO))
with pris(BAS):
    boite('Bassin', (0,1.6,46.6), (10.4,8.4,5.), 'fonte', .8); arc('Ceinture', (0,1.2,47.6), 8., 6.6, 0, 360, 40, [(-1.4,-1.1), (.2,-1.1), (.5,-.7), (.5,.7), (.2,1.1), (-1.4,1.1)], LAM); [vis((8.5*math.sin(a), 1.2-7.1*math.cos(a), 47.6), (math.sin(a), -math.cos(a), 0), .2, 'acier', 'fendue' if i % 3 else 'carree') for i, a in enumerate(np.arange(12)*.5236+.26)]
    for s in s_: tourillon(H[s], UX, 3.1, 4.6, LAM, 6); barre('Fusee_hanche', (s*3,.5,45), (s*5,.5,45), 1.5, 'acier', n=14)
    boite('Pubis', (0,-3.4,44.4), (5.6,3.2,4.4), FER, .5); plaquette((0,-5.02,44.6), -UY, [(0,'62',1.5)], 3.6, 2.2, 'email_blanc', r=.14)
    BA = V3((0,15.6,45.6)); boite('Caisse', BA, (20.,10.4,13.6), 'tole', .5); boite('Couvercle_caisse', BA+UZ*6.9, (20.8,11.2,1.6), FER, .3); boite('Support_caisse', (0,8.6,46.4), (9,6.4,3.4), FER, .4)
    for sx in (-6.4, 6.4): arc_ = [BA+V3((sx,-5.4,7.8)), BA+V3((sx,5.4,7.8)), BA+V3((sx,5.45,-6.95)), BA+V3((sx,-5.4,-6.95))]; [boite('Feuillard', (p+q)/2, (1.5, abs(p.y-q.y)+.3, abs(p.z-q.z)+.3) if abs(p.y-q.y) > 1 else (1.5,.3,abs(p.z-q.z)+.3), LAM, .06) for p, q in zip(arc_, arc_[1:])]; boite('Tendeur', BA+V3((sx,5.8,1.5)), (2.2,.9,2.6), LAI, .15); vis(BA+V3((sx,6.2,1.5)), UY, .28)
    for sx in s_:
        for sz in (-6., 5.4): rivets_ligne(BA+V3((sx*9.3,5.2,sz)), BA+V3((sx*7.6,5.2,sz)), UY, .9, .15)
        rivets_ligne(BA+V3((sx*9.4,5.2,-5.2)), BA+V3((sx*9.4,5.2,5.)), UY, .95, .15); rivets_ligne(BA+V3((sx*10.,-4.4,-6.)), BA+V3((sx*10.,4.4,-6.)), (sx,0,0), .95, .15)
        for k in range(4): boite('Ouie', BA+V3((sx*10.,0,-2.6+1.7*k)), (.3,6.2,.7), 'trou', .05); boite('Auvent_ouie', BA+V3((sx*10.15,0,-2.1+1.7*k)), (.5,6.6,.16), 'tole', .04)
    plaquette(BA+V3((0,5.22,2.6)), UY, [(.62,'24 V  300 WH',.95), (-.6,'2 TH L\'ÉCHANGE',.8)], 9.2, 2.9, 'email_blanc'); tuyau('Poignee_caisse', coudes([BA+V3((-2.8,5.,-2.2)), BA+V3((-2.8,7.,-2.6)), BA+V3((2.8,7.,-2.6)), BA+V3((2.8,5.,-2.2))], .7), .32, 'acier', lisse=False, n=10)
    for s, m in ((-1,'peinture_rouge'), (1,'acier')): p = BA+V3((s*3.4,-1.4,7.7)); tour('Borne', arrondir([(.9,-.1), (.9,.5), (.45,.6), (.45,1.7), (0,1.7)], .06), repere(p, UZ), m, 12); tour('Papillon', [(.75,.75), (.75,1.15), (0,1.2)], repere(p, UZ), LAI, 6); flex([p+UZ*1., p+V3((s*.6,-2.4,2.6)), V3((s*5.4,8.2,57.)), V3((s*5.2,6.,60.4))], .4, 'bitume')
    ancre('prise_courant', BA+V3((0,5.4,-5)), UY)
    patch = plaque('Rustine_caisse', [arrondir([(-2.2,-1.6), (2.3,-1.4), (2.,1.7), (-2.,1.5)], .4, ferme=True)], .18, base3(BA+V3((-10.12,2.2,-4.2)), UY, -UX), BLE, .04); [vis(BA+V3((-10.2,2.2+u,-4.2+v)), -UX, .13) for u, v in ((-1.6,-1.1), (1.7,-1.), (1.4,1.2), (-1.5,1.))]
# ================ BRAS : le droit d'origine, laiton maigre ; l'avant-bras gauche vient d'un coursier, trop large pour son poignet
def doigt(s, k, bout):
    """deux phalanges trop courtes, câble au dos, patin mat"""
    p0, d, ax, la, lb, r, q0, q1 = PVD[s, k]; p1 = p0+d*la; up = V3(ax).cross(d).normalized()       # up : côté paume
    with pris(q0):
        barre('Jointure', p0-V3(ax)*r*1.05, p0+V3(ax)*r*1.05, r*.98, LAM, n=14); [vis(p0+V3(ax)*r*sx*1.05, V3(ax)*sx, r*.3, 'acier', 'fendue', False) for sx in s_]
        loft('Phalange', [anneau(p0+d*la*q, ax, up, w*r, h*r, 3., 14) for q, w, h in ((.12,1.5,1.5), (.3,1.85,1.75), (.62,1.8,1.7), (.8,1.35,1.4))], LAM); barre('Cable_doigt', p0-up*r*1.02, p1-up*r*1., .08, 'acier_poli', n=5)
    with pris(q1):
        barre('Jointure', p1-V3(ax)*r*.98, p1+V3(ax)*r*.98, r*.88, 'acier', n=14)
        loft('Bout_doigt', [anneau(p1+d*lb*q-up*r*o, ax, up, w*r, h*r, 2.4, 14) for q, w, h, o in ((.1,1.4,1.4,0), (.28,1.9,1.75,0), (.7,1.95,1.7,0), (.9,1.6,1.35,-.05), (1.02,.9,.7,-.12), (1.05,.2,.2,-.15))], bout, 60.); loft('Patin', [anneau(p1+d*lb*q+up*r*.55, ax, up, w*r, .8*r, 2.6, 10) for q, w in ((.3,.9), (.42,1.35), (.78,1.35), (.92,.8))], 'bitume', 60.)
for s in s_:
    U = base3(S[s], E[s]-S[s], AXB[s]); V = base3(E[s], W[s]-E[s], AXB[s]); lu, lv = l1, l2; u_, v_ = (E[s]-S[s]).normalized(), (W[s]-E[s]).normalized(); ext_ = V3((s,0,0)); G_ = s > 0
    lv = (W[s]-E[s]).length; lu = (E[s]-S[s]).length
    with pris(CLA[s]):
        barre('Clavicule', (s*5,.2,75.6), S[s]-ext_*1., 1.25, 'acier', n=16); tour('Rotule', [(2.5*math.cos(t), 2.5*math.sin(t)) for t in np.linspace(-1.57, 1.57, 11)], repere(S[s], ext_), LAM, 26)
        d = V3((s*.72,-.03,.7)).normalized(); Fp = repere(S[s]+d*1.1, d); rp = 4.5 if s < 0 else 4.1; prof = [(rp*math.sin(t), rp*.72*math.cos(t)) for t in np.linspace(1.62, .0, 9)]
        barre('Tige_epauliere', S[s], Fp@V3((0,0,rp*.72)), .45, 'acier', n=8)
        tour('Epauliere', [(rp-.3,-.5), (rp+.22,-.5), (rp+.22,-.1)]+prof[:-1]+[(0,rp*.72)], Fp, LAM if s < 0 else 'tole', 34); rivets([Fp@V3(((rp+.02)*.97*math.cos(t), (rp+.02)*.97*math.sin(t), .75)) for t in np.arange(0, 6.28, .28)], [Fp.to_3x3()@V3((math.cos(t), math.sin(t), .3)) for t in np.arange(0, 6.28, .28)], .15)
        if s < 0: tour('Poli_epaule', [(1.75*math.sin(t)*1., rp*.72*math.cos(math.asin(min(.99, 1.75*math.sin(t)/rp)))-.01) for t in np.linspace(1.57, 0, 6)], Fp@T4(0,0,0), LAI, 26)              # là où elle s'appuie à la coquille d'Anselme
        else: vis(Fp@V3((0,0,rp*.72)), d, .3); [vis(Fp@V3((1.9*math.cos(t), 1.9*math.sin(t), rp*.66)), d, .17, 'laiton', 'fendue') for t in (.4,2.5,4.6)]
        flex([(s*7.4,-3.4,73.8), (s*10.4,-4.6,74.4), S[s]+V3((s*.4,-3.,-1.4))], .34, 'bitume')
    with pris(BRAS[s]):
        for z in (-1.75, 1.75): longeron(S[s]+u_*1.6, E[s], AXB[s], 2.1, 1.75, .38, z, LAM if s < 0 else FER, 2)
        barre('Fut_bras', U@V3((1.4,-.7,0)), U@V3((lu-1.6,-.7,0)), .72, 'acier', n=12); tourillon(E[s], AXB[s], 1.85, 4.7, LAM, 5, True)
        for q in (.36, .62): boite('Entretoise', (lu*q,-.2,0), (.7,1.7,3.4), 'fonte', .1, U)
        c_ = coque('Tole_bras', U@V3((2.9,0,0)), U@V3((lu-3.2,0,0)), U.to_3x3()@V3((0,-1,0)), [(0,2.5), (.06,2.62), (.94,2.3), (1,2.2)], -72, 72, 14, .2, LAM if s < 0 else BLE); P, N = sur_coque(U@V3((2.9,0,0)), U@V3((lu-3.2,0,0)), U.to_3x3()@V3((0,-1,0)), [(0,2.6), (1,2.3)], 1., [(q, t) for q in (.1,.9) for t in (-62,-37,-12,12,37,62)]+[(q, t) for t in (-62,62) for q in (.3,.5,.7)]); rivets(P, N, .15, 'bronze' if s < 0 else 'acier')
        flex([U@V3((2.2,.5,1.8)), U@V3((lu*.5,1.9,2.7)), U@V3((lu-1.2,.9,1.8))], .3, 'bitume' if s < 0 else CUI_)
    pq = verin(U@V3((2.7,1.7,0)), V@V3((4.,1.5,0)), 1.9, .8, .4, FER, True, (BRAS[s], AVB[s]))
    with pris(AVB[s]):
        for z in (-.95, .95): longeron(E[s], W[s]-v_*1.2, AXB[s], 1.6, 1.15, .32, z, 'acier', 1)
        if s < 0:                                                                                                  # avant-bras d'origine : manchette fendue, moteurs de doigts à l'air
            prof = [(0,2.1), (.05,2.25), (.55,2.15), (.95,1.75), (1,1.8)]; a_, b_ = E[s]+v_*2.6, W[s]-v_*1.7; av_ = V.to_3x3()@V3((0,-1,0)); coque('Manchette', a_, b_, av_, prof, -118, 96, 24, .2, LAM); P, N = sur_coque(a_, b_, av_, prof, 1., [(q, t) for t in (-110,88) for q in np.linspace(.08, .92, 8)]+[(.93, t) for t in np.arange(-96, 80, 18)]); rivets(P, N, .15)
            for q in (.3, .72): arc('Frette', (0,0,0), np.interp(q, *zip(*prof))+.03, np.interp(q, *zip(*prof))+.03, -118, 96, 22, [(0,-.32), (.16,-.32), (.16,.32), (0,.32)], CUI_, base3(a_.lerp(b_, q), v_.cross(av_), v_))
        else:                                                                                                      # manchette rapportée : jeu de 2 cm autour du poignet, trois cales
            prof = [(0,3.), (.04,3.2), (.4,3.35), (.86,3.05), (.9,3.45), (1,3.6)]; a_, b_ = E[s]+v_*2.2, W[s]-v_*.7; av_ = V.to_3x3()@V3((0,-1,0)); coque('Manchette_rapportee', a_, b_, av_, prof, -168, 168, 34, .24, BLE); P, N = sur_coque(a_, b_, av_, prof, 1., [(q, t) for t in (-160,160) for q in np.linspace(.1, .82, 9)]+[(q, t) for q in (.1,.8) for t in np.arange(-140, 141, 20)]); rivets(P, N, .16, 'acier')
            for t in (30,150,270): q = V3((math.cos(rad(t)), math.sin(rad(t)), 0)); F_ = base3(b_-v_*2.2, av_, v_); barre('Cale', F_@(q*.9), F_@(q*3.1), .3, 'acier', n=8); vis(F_@(q*3.08), F_.to_3x3()@q, .24)
            arc('Frette', (0,0,0), 3.4, 3.4, 0, 360, 34, [(-.25,-.4), (.14,-.4), (.14,.4), (-.25,.4)], LAM, base3(a_.lerp(b_, .42), v_.cross(av_), v_)); P, N = sur_coque(a_, b_, av_, prof, 1., [(.62,-52)]); mot('C-418', base3(P[0]+N[0]*.04, -v_, N[0]), 1.5, 'peinture_creme')
        for k in range(4): c = V@V3((3.4,-.55+(k % 2)*1.1,(-.5+(k//2))*1.05)); barre('Moteur_doigt', c, c+v_*4.6, .5, CUI_ if k % 2 else 'fonte', n=12); barre('Cable_doigt', c+v_*4.6, W[s]+(c-V@V3((3.4,0,0)))*.8, .09, 'acier_poli', n=5)
        tour('Bague_poignet', arrondir([(0,-1.9), (1.25,-1.9), (1.25,-1.3), (1.5,-1.2), (1.5,-.5), (1.2,-.4), (1.2,0), (0,0)], .07), repere(W[s], v_), LAI, 24)
    # main : large paume, quatre doigts trop courts et un pouce
    Mh = base3(W[s], DM[s], NM[s]); hd, hy, hn = [Mh.to_3x3()@q for q in (UX, UY, UZ)]; th = s
    with pris(MAIN[s]):
        tour('Rotule_main', [(1.25*math.cos(t), 1.25*math.sin(t)) for t in np.linspace(-1.57, 1.57, 9)], repere(W[s], hd), 'acier', 20)
        loft('Paume', [anneau(Mh@V3((q,0,z_)), hy, hn, w, h, 3.2, 22) for q, w, h, z_ in ((.5,2.6,2.0,0), (1.1,3.9,2.3,.05), (2.6,5.3,2.35,.1), (4.4,5.9,2.1,.05), (5.0,5.7,1.6,0))], LAM if s < 0 else FER); plaque('Dos_main', [arrondir([(-1.9,-2.), (1.9,-2.5), (1.9,2.5), (-1.9,2.)], .7, ferme=True), rectangle(2.3, .6, .25, .1, -1.3), rectangle(2.3, .6, .25, .1, 0), rectangle(2.3, .6, .25, .1, 1.3)], .26, Mh@T4(2.9,0,-1.2), LAI if s < 0 else 'tole', .06)
        for q in ((1.4,-1.7), (1.4,1.7), (4.5,-2.1), (4.5,2.1)): vis(Mh@V3((*q,-1.28)), -hn, .18, 'acier', 'fendue')
        plaque('Coussin', [arrondir([(-1.6,-2.1), (1.7,-2.3), (1.7,2.3), (-1.6,2.1)], .8, ferme=True)], .3, Mh@T4(3.,0,1.26), 'bitume', .08); barre('Axe_doigts', Mh@V3((5.2,-2.75,-.1)), Mh@V3((5.2,2.75,-.1)), .34, 'acier_poli', n=10)
    for k in range(5): doigt(s, k, 'bronze' if k == 4 or (k == 0 and s > 0) else 'acier' if s > 0 or k == 2 else 'bronze')
    ancre('main', Mh@V3((4.4,0,1.6)), hn, haut=-hd, parent=MAIN[s], cote='gauche' if s > 0 else 'droite')
# molette des jours, au poignet gauche
v_ = (W[1]-E[1]).normalized(); om = (UZ-v_*UZ.dot(v_)).normalized(); PM = W[1]-v_*3.4+om*5.6
MOL = pivot('molette', PM, AVB[1], v_)
with pris(AVB[1]): boite('Semelle_molette', (0,0,0), (2.8,.9,.5), 'acier', .06, base3(PM-om*2.1, v_, om))
with pris(AVB[1]): arc('Collier_molette', (0,0,0), 3.5, 3.5, 0, 360, 30, [(-.05,-.45), (.16,-.45), (.16,.45), (-.05,.45)], 'acier', base3(W[1]-v_*3.4, om.cross(v_), v_)); barre('Axe_molette', PM-v_*1.5, PM+v_*1.5, .2, 'acier', n=8); [bande('Fourche_molette', [PM+v_*q, PM+v_*q-om*2.35], .8, .16, 'acier', v_.cross(om)) for q in (-1.25, 1.25)]; boite('Doigt_repere', PM+v_*1.35+om*1.5, (.3,.3,1.6), 'peinture_rouge', .05)
with pris(MOL):
    F_ = repere(PM, v_); tour('Tambour_jours', arrondir([(0,-.9), (1.8,-.9), (2.,-.75), (1.92,-.6), (1.92,.6), (2.,.75), (1.8,.9), (0,.9)], .05), F_, 'fer_blanc', 40)
    for i in range(10): t = i*.6283; q = V3((math.cos(t), math.sin(t), 0)); mot(str(i), F_@base3(q*1.945, V3((0,0,1)), q), 1.05)

# ================ JAMBES courtes, rallongées à la bride ; régulateur à boules au genou (COUL-02)
MREG = {}
for s in s_:
    TH = base3(H[s], K[s]-H[s], AXJ[s]); SH = base3(K[s], A[s]-K[s], AXJ[s]); t_, b_ = (K[s]-H[s]).normalized(), (A[s]-K[s]).normalized(); lt, ls = (K[s]-H[s]).length, (A[s]-K[s]).length; o = AXJ[s]*s; av = TH.to_3x3()@V3((0,-1,0)); as_ = SH.to_3x3()@V3((0,-1,0))
    with pris(CUI[s]):
        for z in (-1.7, 1.7): longeron(H[s], K[s], AXJ[s], 2.5, 2.1, .42, z, FER if s > 0 else 'acier', 2)
        prof = [(0,3.7), (.05,3.9), (.5,3.7), (.95,2.95), (1,3.)]; m = LAM if s < 0 else 'tole'; a, b = TH@V3((3.4,.6,0)), TH@V3((lt-3.6,.6,0)); coque('Tole_cuisse', a, b, av, prof, -96, 96, 26, .24, m); P, N = sur_coque(a, b, av, prof, 1., [(q, t) for t in (-88,88) for q in np.linspace(.1, .9, 8)]+[(q, t) for q in (.08,.92) for t in np.arange(-70, 71, 17.5)]); rivets(P, N, .16, 'bronze' if s < 0 else 'acier')
        barre('Fut_cuisse', TH@V3((2,0,0)), TH@V3((lt-2,0,0)), .95, 'acier', n=12); [boite('Entretoise', (q,0,0), (.9,3.,3.4), 'fonte', .15, TH) for q in (5., lt-5.5)]; tourillon(K[s], AXJ[s], 2.35, 5.6, LAM, 6); flex([TH@V3((1.8,2.4,-1.2*s)), TH@V3((lt*.5,3.5,-1.6*s)), TH@V3((lt-1.4,2.2,-2.*s))], .36, 'bitume')
        if s > 0: patch = P; F_ = base3(*(lambda P_, N_: (P_[0]+N_[0]*.06, t_, N_[0]))(*sur_coque(a, b, av, prof, 1., [(.45, 22)]))); plaque('Rustine', [arrondir([(-2.2,-1.5), (2.,-1.3), (2.3,1.4), (-1.9,1.6)], .3, ferme=True)], .2, F_, CUI_, .05); [vis(F_@V3((q, w, .1)), F_.to_3x3()@UZ, .14) for q, w in ((-1.7,-1.), (1.6,-.9), (1.8,1.), (-1.5,1.1))]
    verin(TH@V3((4.2,2.5,0)), SH@V3((4.6,2.3,0)), 2.1, .9, .36, FER, True, (CUI[s], TIB[s]))
    with pris(TIB[s]):
        barre('Tibia', SH@V3((1.2,0,0)), SH@V3((ls-1.2,0,0)), 1.15, 'acier' if s < 0 else FER, n=16); boite('Chape_tibia', (4.4,1.3,0), (2.,2.4,1.5), 'fonte', .2, SH)
        prof = [(0,2.95), (.06,3.15), (.45,3.1), (.94,2.35), (1,2.4)]; a, b = SH@V3((2.7,.5,0)), SH@V3((ls*.6,.4,0)); m = LAM if s < 0 else BLE; coque('Jambiere', a, b, as_, prof, -104, 104, 26, .24, m); P, N = sur_coque(a, b, as_, prof, 1., [(q, t) for t in (-96,96) for q in np.linspace(.12, .88, 6)]+[(q, t) for q in (.1,.9) for t in np.arange(-80, 81, 16)]); rivets(P, N, .16, 'bronze' if s < 0 else 'acier')
        for z in (-1.35, 1.35): longeron(K[s], SH@V3((ls*.45,0,0)), AXJ[s], 1.9, 1.2, .36, z, FER, 1)
        # rallonge de 100 mm : collier clair, brides à têtes carrées. Soixante thermes au livret
        x0, x1 = ls*.6, ls-2.7; tour('Rallonge', arrondir([(1.2,x0), (2.15,x0), (2.15,x0+.6), (1.5,x0+.75), (1.45,x1-.75), (2.05,x1-.6), (2.05,x1), (1.2,x1)], .08), repere(K[s], b_), 'acier_poli' if s > 0 else 'zinc', 28)
        for q, rr in ((x0+.62, 1.82), (x1-.04, 1.72)): couronne_vis(repere(SH@V3((q,0,0)), b_), rr, 6, .16)
        if s < 0: plaquette(SH@V3(((x0+x1)/2,-1.52,0)), as_, [(0,'60 TH',.62)], 2.4, .95, 'fer_blanc', -b_, .08)
        ressort(SH@V3((ls*.66,2.6,0)), SH@V3((ls-.6,2.4,0)), .55, .13, 7); barre('Tirant_talon', SH@V3((ls*.6,2.7,0)), SH@V3((ls-.2,2.4,0)), .2, 'acier_poli', n=8); boite('Patte_talon', (ls*.62,1.8,0), (.8,2.6,.9), FER, .1, SH)
        if s > 0:                                                                                                  # chiffon de toile bitumée contre le gel, ligaturé au fil
            rg = np.random.default_rng(3); tour('Toile_genou', [(2.5,2.)]+[(3.35+.22*math.sin(i*2.1)+.1*(i % 2), 2.1+i*.42) for i in range(9)]+[(2.4,5.9)], repere(K[s], b_), 'toile', 26, lambda t, k: .16*np.sin(3*t+k*.9)+.09*np.sin(7*t-k*1.7)); [tuyau('Ligature', [repere(K[s], b_)@V3((3.62*math.cos(t), 3.62*math.sin(t), q+.05*t)) for t in np.linspace(0, 6.6, 26)], .09, 'acier', lisse=False, n=5) for q in (2.9, 4.6)]
    # régulateur : couronne 72 sur le tibia, pignon 12 et boules sur la cuisse, module 0,5 mm
    Mg = repere(K[s]+o*3.35, o); vh = Mg.inverted()@(H[s]+o*3.35); an = math.atan2(vh.y, vh.x)-.5*s
    with pris(TIB[s]): roue('Regulateur_72', .05, 72, .3, Mg, LAM, trou=.7, bras=5); barre('Moyeu_regulateur', K[s]+o*2.6, K[s]+o*3.8, .7, 'acier', n=14)
    Mp, pp_ = engrener(Mg, .05, 72, 12, an); REG[s] = pivot(f'regulateur_{s}', Mp.translation, CUI[s], o)
    with pris(REG[s]):
        roue('Regulateur_12', .05, 12, .5, Mp@RZ(pp_), 'acier', trou=.12); c = Mp.translation; barre('Axe_boules', c-o*1.4, c+o*2.1, .16, 'acier_poli', n=8); barre('Bras_boules', c+o*1.5-UY*1.15, c+o*1.5+UY*1.15, .13, 'acier', n=6)
        for q in s_: tour('Boule', [(.46*math.cos(t), .46*math.sin(t)) for t in np.linspace(-1.57, 1.57, 8)], repere(c+o*1.5+UY*q*1.15, UZ), 'acier_poli', 14)
    with pris(CUI[s]): barre('Console_regulateur', c-o*2.4, c-o*.55, .5, 'bronze', n=12); arc('Patin_bronze', (0,0,0), 1.75, 1.75, 0, 360, 18, [(0,-.35), (.25,-.35), (.25,.35), (0,.35)], 'bronze', repere(c+o*1.5, o)); barre('Bras_patin', c-o*1.2+t_*-1.9, c+o*1.6+t_*-1.9, .22, FER, n=8); barre('Pont_patin', c-o*1.2-t_*1.9, c-o*1.2, .24, FER, n=8)
    # pied : sabot de fonte et bout articulé
    f0 = lambda y_, w, h, z0, zc=0: anneau((A[s].x+s*.35*(1.5-y_)/8, y_, z0+h/2), UX, UZ, w, h, 3.2, 26); my = s*.2
    with pris(PIED[s]):
        tourillon(A[s], UX, 1.9, 4.2, LAM, 5); boite('Etrier', (A[s].x,A[s].y,4.8), (5.,3.4,3.2), 'fonte', .4)
        loft('Sabot', [f0(6.4,4.4,2.6,.7), f0(6.,5.8,3.8,.6), f0(4.2,7.,4.5,.5), f0(1.,7.6,4.7,.5), f0(-2.6,8.,4.2,.5), f0(-5.2,8.2,3.4,.5), f0(-5.9,8.,3.1,.5)], FER if s > 0 else 'fonte', 50.); loft('Semelle', [anneau((A[s].x+s*.35*(1.5-y_)/8, y_, .4), UX, UZ, w, .8, 6., 22) for y_, w in ((7.,4.2), (6.4,6.2), (3.5,7.6), (0,8.1), (-6.,8.7))], 'bitume', 40.)
        for sx in s_:
            for y_, hw in ((4.6,3.28),(1.,3.64),(-2.6,3.86)): vis((A[s].x+s*.35*(1.5-y_)/8+sx*hw,y_,1.7), (sx,0,.05), .19)
        bande('Sangle_pied', lissage([(A[s].x-3.9,-.6,2.2), (A[s].x-3.1,-.9,4.9), (A[s].x,-1.1,5.55), (A[s].x+3.1,-.9,4.9), (A[s].x+3.9,-.6,2.2)], 13), 1.5, .2, LAM if s < 0 else CUI_, UY); barre('Levier_talon', A[s]+V3((0,1.6,-.6)), A[s]+V3((0,4.4,.4)), .5, 'acier', n=10); barre('Axe_orteil', O[s]-UX*4.3, O[s]+UX*4.3, .55, 'acier_poli', n=12); [vis(O[s]+UX*q*4.3, UX*q, .3) for q in s_]
    with pris(ORT[s]):
        g0 = lambda y_, w, h, z0=.5: anneau((O[s].x+s*.04*(-6-y_), y_, z0+h/2), UX, UZ, w, h, 2.7, 26); loft('Bout_sabot', [g0(-6.4,7.9,2.9), g0(-7.2,8.4,3.4), g0(-9.,8.5,3.5), g0(-10.6,7.6,3.), g0(-11.7,5.6,2.2), g0(-12.2,3.,1.2,.7)], LAI if s < 0 else 'acier', 60.); loft('Semelle_bout', [anneau((O[s].x+s*.04*(-6-y_), y_, .4), UX, UZ, w, .8, 4., 22) for y_, w in ((-6.3,8.6), (-9.,9.), (-11.,7.8), (-12.3,5.), (-12.7,2.6))], 'bitume', 40.)
        for q in (-3.1,-1.05,1.05,3.1): vis((O[s].x+q*.92,-8.,3.95-abs(q)*.12), (q*.09,.12,1), .2, 'acier', 'fendue')

# ================ BRAS DE POINTAGE, replié contre le côté droit de la poitrine
T0, T1, T2, T3 = V3((-8.3,-8.6,60.8)), V3((-10.2,-11.4,73.6)), V3((-7.,-14.2,62.)), V3((-6.2,-15.2,56.6)); a1, a2, a3 = (T1-T0).length, (T2-T1).length, (T3-T2).length; AP = (T1-T0).cross(T2-T1).normalized(); AP2 = (T2-T1).cross(V3((0,-1,0))).normalized()
PB = [pivot('pointage_epaule', T0, TRO), pivot('pointage_coude', T1, None), pivot('pointage_poignet', T2, None)]
for q, pa_ in ((PB[1], PB[0]), (PB[2], PB[1])): W_ = q.matrix_world.copy(); q.parent = pa_; q.matrix_parent_inverse = Matrix.Identity(4); q.matrix_local = pa_.matrix_world.inverted()@W_; bpy.context.view_layer.update(); q['repos'] = [list(r) for r in q.matrix_local]
with pris(TRO): boite('Platine_pointage', (-7.7,-6.3,60.6), (3.4,3.4,2.2), 'fonte', .3); [vis((-7.7+q,-8.,60.6), -UY, .17) for q in (-1.2,1.3)]; tour('Rotule_pointage', arrondir([(0,-1.6), (1.,-1.6), (1.,-.6), (1.3,-.5), (1.3,.2), (0,.2)], .06), repere(T0-UZ*.2, UZ), LAI, 18)
with pris(PB[0]):
    [longeron(T0, T1, AP, 1.15, .95, .24, z, LAI, 3) for z in (-.75,.75)]; tourillon(T0, AP, .95, 2.2, LAM, 4, False); tourillon(T1, AP, .85, 2.2, LAM, 4, False); ressort(T0.lerp(T1,.16)+AP*0, T0.lerp(T1,.6), .4, .09, 8); barre('Tirant_pointage', T0, T0.lerp(T1,.62), .34, 'acier_poli', n=6)
with pris(PB[1]):
    barre('Tube_pointage', T1.lerp(T2,.06), T1.lerp(T2,.94), .42, LAI, n=12); [tour('Bague_pointage', [(.4,-.3), (.68,-.3), (.68,.3), (.4,.3)], repere(T1.lerp(T2,q), T2-T1), 'acier', 14) for q in (.2,.5,.8)]; tourillon(T2, AP, .7, 1.7, LAM, 4, False); tuyau('Cable_pointage', [T1+AP*.9, T1.lerp(T2,.3)+AP*1., T1.lerp(T2,.7)+AP*.9, T2+AP*.6], .12, 'bitume', n=6)
with pris(PB[2]):
    d = (T3-T2).normalized(); F_ = repere(T2, d); tour('Porte_pointe', arrondir([(0,.3), (.5,.3), (.72,.7), (.72,2.2), (.55,2.4), (.4,3.4), (.2,3.6), (.16,a3-.8), (.03,a3), (0,a3)], .05), F_, LAI, 16); barre('Bague_pointe', F_@V3((0,0,1.)), F_@V3((0,0,1.7)), .8, 'acier', n=16); plaque('Reglette', [[(-.35,0), (.35,0), (.25,2.6), (-.25,2.6)]], .1, F_@T4(0,.6,2.3)@Matrix.Rotation(-1.45, 4, 'X')@T4(0,0,0), 'acier_poli', .02)
ancre('main', T3, (T3-T2), parent=PB[2], cote='pointage')

# ================ REGISTRE : couverture d'un compteur de charbon, deux ais de tôle, feuilles de fer-blanc, son livret réglementaire à l'intérieur
def ais(y0, sn, titre):
    """un ais : tôle bordée, deux traverses, coins vissés. sn : sens de la face extérieure"""
    f = lambda x, z, d=0.: L0@V3((x, y0+sn*d, z)); nn_ = L0.to_3x3()@V3((0,sn,0)); X_ = L0.to_3x3()@V3((-sn,0,0)); Z_ = L0.to_3x3()@UZ
    plaque('Ais', [rectangle(LB, LH, 1.2)], .3, base3(f(LB/2,LH/2), X_, nn_), 'peinture_verte', .06); bd = [f(1.,1.,.2), f(LB-1.,1.,.2), f(LB-1.,LH-1.,.2), f(1.,LH-1.,.2)]
    balayage('Bord_ais', bd, [(-.85,-.1), (.85,-.1), (.85,.22), (.6,.36), (-.6,.36), (-.85,.22)], FER, nn_, True)
    for z in (LH*.27, LH*.73): plaque('Traverse_ais', [rectangle(LB-3.4, 2.1, .2)], .3, base3(f(LB/2,z,.26), X_, nn_), FER, .06); rivets([f(q,z+w,.42) for q in np.arange(3., LB-2, 2.7) for w in (-.62,.62)], [nn_]*(2*len(np.arange(3., LB-2, 2.7))), .16, 'acier')
    for q, w in ((LB,0), (LB,LH)): sx, sz = -1, 1 if w == 0 else -1; plaque('Coin_ais', [[(q+a*sx, w+b*sz) for a, b in ((-.25,-.25), (5.4,-.25), (5.2,1.6), (1.6,5.2), (-.25,5.4))][::(1 if sx*sz > 0 else -1)]], .26, L0@Matrix((( 1,0,0,0), (0,0,-1 if sn < 0 else 1,y0+sn*.55), (0,1,0,0), (0,0,0,1)))@(T4(0,0,0)), LAI, .07); [vis(f(q-a, w+b*sz, .66), nn_, .17, 'acier', 'fendue') for a, b in ((1.,1.), (3.9,.9), (.9,3.9))]
    rivets([f(q,w,.5) for q in np.arange(3., LB-6., 1.9) for w in (1.,LH-1.)], [nn_]*(2*len(np.arange(3., LB-6., 1.9))), .15, 'acier'); return f, nn_, X_, Z_
with pris(COUV):
    f, n, X_, Z_ = ais(-LT/2, -1, True); T_ = lambda x, z, d=.36: base3(f(x,z,d), X_, n)
    plaque('Etiquette', [rectangle(25, 11.5, .6)], .3, T_(LB/2+.4,LH*.5,.26), LAM, .06); [vis(f(LB/2+.4+a,LH*.5+b,.4), n, .24, 'acier', 'fendue') for a in (-11.5,11.5) for b in (-4.7,4.7)]; mot('IX-1147', T_(LB/2+.4,LH*.5+2.,.55), 5.2); mot('COULÉE F9 J14 AN 93', T_(LB/2+.4,LH*.5-1.9,.55), 1.55); mot('DÛ AU PREMIER JOUR : 2 600 TH', T_(LB/2+.4,LH*.5-4.,.55), 1.2)
    mot('CHARBON', T_(LB/2+.6,LH*.925,.17), 5.4, 'peinture_creme'); mot('ENTRÉES  PRESSES 9', T_(LB/2+.6,LH*.862,.17), 2., 'peinture_creme'); barre('Rature', f(7.,LH*.9,.2), f(35.,LH*.95,.2), .16, 'encre_rouge', n=4)     # le titre d'avant, barré d'un coup de pinceau
    plaquette(f(LB/2,LH*.135,.2), n, [(.55,'PROPRIÉTÉ DE LA FONDERIE',1.), (-.75,'À PRÉSENTER FERMÉ',.8)], 17, 2.9, 'zinc', Z_, .16)
    # contreplat : son livret réglementaire, vingt feuilles de cuivre de 80 x 120 sur un anneau
    fi = lambda x, z, d=0.: L0@V3((x,-LT/2+.11+d,z)); ni = L0.to_3x3()@UY; Ti = lambda x, z, d=0.: base3(fi(x,z,d), L0.to_3x3()@-UX, ni)
    for i in range(6): plaque('Feuille_cuivre', [rectangle(8, 12, .3)], .06, Ti(13+.12*i,LH*.32,.05+.052*i)@RZ(.02*(i % 3)), CUI_, .015)
    tuyau('Anneau_livret', [fi(13.4+.9*math.cos(t),LH*.32+6.+.9*math.sin(t),.35) for t in np.linspace(0, 6.283, 18)], .11, 'acier', lisse=False, n=6); mot('LIVRET', Ti(13.6,LH*.32+3.4,.5), 1.3); mot('IX-1147', Ti(13.6,LH*.32+1.4,.5), 1.1); mot('2 600', Ti(13.6,LH*.32-1.8,.5), 2.)
    mot('INTÉRÊTS', Ti(LB/2,LH*.93,.02), 3.); mot('3 TH PAR JOUR', Ti(LB/2,LH*.875,.02), 1.7); V_ = []; F__ = []        # un trou rond par jour couru : 379
    for k in range(379): xh, zh = 5.+(k % 25)*1.25, LH*.82-(k//25)*1.35; b = len(V_); V_ += [fi(xh+.3*math.cos(t),zh+.3*math.sin(t),.012) for t in np.arange(6)*1.0472]; F__.append([b+i for i in range(6)][::-1])
    maillage('Trous_interets', np.array([tuple(q) for q in V_]), F__, 'trou')
with pris(LIVRE):
    ais(LT/2, 1, False); f = lambda x, y_, z: L0@V3((x,y_,z)); coque('Dos_registre', f(.2,0,.4), f(.2,0,LH-.4), L0.to_3x3()@-UX, [(0,LT/2+.2), (1,LT/2+.2)], -96, 96, 16, .22, FER, 1.)
    for z in np.linspace(5, LH-5, 5): arc('Anneau_registre', (0,0,0), LT/2+.15, LT/2+.15, -100, 100, 16, [(0,-1.2), (.65,-.85), (.8,0), (.65,.85), (0,1.2)], LAI if round(z) % 2 else CUI_, base3(f(.2,0,z), L0.to_3x3()@UY, L0.to_3x3()@UZ)); barre('Broche_registre', f(.7,-LT/2,z), f(.7,LT/2,z), .24, 'acier_poli', n=8)
    rg = np.random.default_rng(12)
    for i in range(12): y_ = LT/2-.34-.34*i; boite('Feuillet', (0,0,0), (LB-2.-rg.uniform(0,1.1), .22, LH-1.8-rg.uniform(0,1.3)), ('fer_blanc','tole','zinc','fer_blanc','tole_rouillee')[i % 5], .02, None).matrix_world = L0@T4(LB/2+.3+rg.uniform(-.3,.3), y_, LH/2+rg.uniform(-.3,.2))
    tuyau('Poignee_registre', coudes([f(LB*.42,LT/2,LH-1.), f(LB*.42,LT/2,LH+2.2), f(LB*.7,LT/2,LH+2.2), f(LB*.7,LT/2,LH-1.)], 1.1), .34, 'acier', lisse=False, n=10); tuyau('Gaine_poignee', [f(LB*q,LT/2,LH+2.2) for q in (.48,.52,.56,.6,.64)], .55, 'bitume', n=12)
    boite('Moraillon', (0,0,0), (.7,LT+.7,2.2), LAI, .1, L0@T4(LB+.1,0,LH*.5)); vis(L0@V3((LB+.45,0,LH*.5)), L0.to_3x3()@UX, .3); ancre('interaction', L0@V3((LB*.5,-LT/2-1,LH*.5)), L0.to_3x3()@-UY, action='lire le livret')
for i, q in enumerate(FEU):
    with pris(q): y_ = -LT/2+.55+.3*i; boite('Feuillet', (0,0,0), (LB-3.-i*.5, .08, LH-2.8-i*.4), ('fer_blanc','zinc','tole')[i], .02).matrix_world = L0@T4(LB/2+.2-i*.2, y_, LH/2-.1*i); [barre('Oeillet', L0@V3((1.6,y_-.08,z)), L0@V3((1.6,y_+.08,z)), .34, LAI, n=10) for z in np.linspace(5, LH-5, 5)]

# page des journées, sur la première feuille volante : la grille des 24 x 27 frappes, vide
with pris(FEU[0]):
    yp = -LT/2+.505; f = lambda x, y_, z: L0@V3((x,y_,z)); Tp = lambda x, z, d=.012: base3(f(x,yp-d,z), L0.to_3x3()@UX, L0.to_3x3()@-UY); mot('JOURNÉES', Tp(LB/2,LH*.92), 4.6); mot('14 TH LA FRAPPE', Tp(LB/2,LH*.85), 2.5); G_ = []
    for k in range(13): xh = 5.+k*2.6; G_ += [(xh-.07,LH*.13), (xh+.07,LH*.13), (xh+.07,LH*.79), (xh-.07,LH*.79)]
    for k in range(16): zh = LH*.13+k*LH*.044; G_ += [(5.,zh-.07), (5.+12*2.6,zh-.07), (5.+12*2.6,zh+.07), (5.,zh+.07)]
    maillage('Grille_frappes', np.array([tuple(f(q[0],yp-.012,q[1])) for q in G_]), np.arange(len(G_)).reshape(-1, 4), 'encre'); mot('TOTAL  0', Tp(LB*.62,LH*.065), 3.8, 'encre_rouge')

vapeur(BCH, (-.05,.1,1), debit=.35, taille=.05, vitesse=.35, genre='vapeur', rythme=.6, parent=TRO)
vapeur(COURONNE[3][0], tuple(COURONNE[3][1]), debit=.15, taille=.02, vitesse=.25, genre='vapeur', rythme=1.3, parent=TETE)
vapeur(COURONNE[7][0], tuple(COURONNE[7][1]), debit=.1, taille=.02, vitesse=.2, genre='vapeur', rythme=.9, parent=TETE)
# regard inquiet : volets roulés, coin intérieur relevé
for q, a in ((PAU[0], -15.), (PAU[1], 13.)):
    q.matrix_world = q.matrix_world@Matrix.Rotation(rad(11), 4, 'Z'); bpy.context.view_layer.update()
    n_ = q.matrix_world.to_3x3()@UX; W_ = q.matrix_world.copy(); c_ = W_.translation.copy()
    q.matrix_world = T4(c_)@Matrix.Rotation(rad(a), 4, n_)@T4(-c_)@W_; bpy.context.view_layer.update(); q['repos'] = [list(l) for l in q.matrix_local]
bpy.context.view_layer.update()
def _sous(p):
    for c in list(p.children): yield c; yield from _sous(c)
def echelle(racine, T):
    """les descendants de racine sont transformés par T (monde) : les maillages en forme, les pivots et ancres en position seule"""
    L = list(_sous(racine)); W = {o: o.matrix_world.copy() for o in L}
    for o in L:
        N = W[o].copy()
        if o.type == 'EMPTY': N.translation = T@W[o].translation
        elif o.type == 'MESH':
            if o.data.users > 1: o.data = o.data.copy()
            o.data.transform(W[o].inverted()@T@W[o])
        else: N = T@W[o]
        o.matrix_world = N; bpy.context.view_layer.update()
        if 'repos' in o: o['repos'] = [list(l) for l in o.matrix_local]
for s in s_: echelle(MAIN[s], T4(W[s])@Matrix.Scale(1.32, 4)@T4(-W[s]))
echelle(LIVRE, L0@Matrix.Diagonal((.72, 1., .8, 1.))@L0.inverted()); LB, LH = LB*.72, LH*.8
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gestes.py'), encoding='utf-8').read())
exporter(dict(titre='Soixante-Deux', espece='Petite coulée, Grosse-Tête', metier='Aucune journée inscrite', matricule='IX-1147', resume='Coulée sans accumulateur pour 2 600 thermes, elle lit tout ce qui porte un chiffre.', fiche='docs/societe/personnages/la-petite-coulee.md', masse_kg=70), taille=(0, 0, 120), heros=True, ao_dist=22, tolerer=('Texte', 'Graduation', 'Trous_interets', 'Grille_frappes'))
if os.environ.get('COMPTE'):                          # décompte des facettes par organe, pour tenir le budget
    dg = bpy.context.evaluated_depsgraph_get(); D = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT'): me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.calc_loop_triangles(); k = o.name.split('.')[0]; a = D.setdefault(k, [0, 0]); a[0] += len(me.loop_triangles); a[1] += 1
    print(' | '.join(f'{k} {v[0]}/{v[1]}' for k, v in sorted(D.items(), key=lambda q: -q[1][0])[:60]))
