"""Rue à tramway, tronçon répétable de 12 x 9,6 m (VIL-TRANS-RUE-01, -02 ; VIL-TRANS-CABLE-02, -03 ; VIL-ARCHI-MOB-07).
Raccord : le plan pose les tronçons tête-bêche (0 et 180 degrés). Chaque bout touche donc le même bout de son voisin, retourné :
tout ce qui coupe x = 600 ou x = -600 est symétrique en y, sans pente ni devers, et v = |y| dans les textures."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import Lot; from export import exporter
demarrer('sol_tram', 'structure')
X = 600.; VOIE = 130.; rg = np.random.default_rng(69)            # 69 : l'année de la file de porteurs broyée
RAIL0, RAIL1 = VOIE-69, VOIE+69                                  # dehors des deux rails d'une voie (roue du tramway : table de 62 à 69 de l'axe)
AUGE0, AUGE1, BORD = 266., 289., 302.                            # caniveau, puis bordure de fonte, puis trottoir
bout = lambda x, d=70.: float(lisse01(0, d, X-abs(x)))           # 0 au raccord, 1 à d cm
def prof(y):
    """chaussée : plate entre les rails, puis tombe vers le caniveau"""
    a = max(abs(y)-RAIL1, 0); return -.3-4.3*(a/63)**1.4

# ---------------- outils
def ext(L, mat, sec, xs, sym=True):
    """relief continu le long de X : section [(y, z)] à y croissant, vue de dessus ; sym : aussi de l'autre côté de la rue"""
    xs = list(xs); m = len(sec)
    for s in (1, -1) if sym else (1,):
        q = sec if s > 0 else [(-y, z) for y, z in reversed(sec)]; V = [(x, y, z) for x in xs for y, z in q]; U = [(x*.01, (abs(y)-z)*.01) for x, y, z in V]
        L.add(mat, V, [(i*m+j, i*m+m+j, i*m+m+j+1, i*m+j+1) for i in range(len(xs)-1) for j in range(m-1)], U)
def dalle(L, mat, P, z, ch=.8, bas=1.6, pente=(0, 0), uv=None):
    """dalle posée : contour P (sens direct), dessus à z, bord cassé de ch, flancs perdus dans le joint"""
    P = np.array(P, float); c = P.mean(0); n = len(P); d = P-c; l = np.linalg.norm(d, axis=1)[:,None]; Q = c+d*(1-ch*1.35/l); u0 = rg.uniform(0, 2, 2) if uv is None else uv; h = lambda p: z+(p[0]-c[0])*pente[0]+(p[1]-c[1])*pente[1]
    V = [(*p, h(p)-bas) for p in P]+[(*q, h(q)) for q in Q]; U = [(v[0]*.01+u0[0], abs(v[1])*.01+u0[1]) for v in V]; L.add(mat, V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n, 2*n))], U)
def rect(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def trait(L, mat, x0, x1, y0, y1, z, h, dirx=True):
    """barreau : dessus et deux flancs"""
    V = [(x, y, k) for x, y in rect(x0, x1, y0, y1) for k in (z-h, z)]; f = [(1, 3, 5, 7)]+([(0, 2, 3, 1), (4, 6, 7, 5)] if dirx else [(2, 4, 5, 3), (6, 0, 1, 7)]); L.add(mat, V, f)

# ---------------- pavés de basalte à six pans : 250 entre plats, grain noir serré, joints garnis de cendre claire
TEINTES = [('bitume', .1), ('bitume', .35), ('bitume', .35), ('bitume', .55), ('bitume', .1), ('bitume', .35), ('beton', .8)]    # le dernier : pavé de réemploi
VIDES = []                                                       # rectangles sans pavés : regards, reprises
def pave(L, x, y, z, etat, jeu=1.2):
    """etat : 'taille' arêtes franches et flancs (16 triangles) ; 'plat' poli par les roues (4) ; 'noye' à demi avalé par la cendre (6)"""
    w, R = (25-jeu)/2, 13.87-jeu*.62; e = bout(x, 45); S = [(0,-R), (w,-R/2), (w,R/2), (0,R), (-w,R/2), (-w,-R/2)]; S = [(a+e*rg.normal(0, .25), b+e*rg.normal(0, .25)) for a, b in S]
    if abs(x) > X-1:                                             # demi-pavé du raccord : texture en miroir, donc continue chez le voisin
        s = 1 if x > 0 else -1; S = [(0,-R), (0,0), (0,R), (-s*w,R/2), (-s*w,-R/2)]; S = S if s > 0 else S[::-1]; L.add(TEINTES[1], [(x+a, y+b, z) for a, b in S], [tuple(range(5))], [(abs(y+b)*.01, abs(a)*.01) for a, b in S]); return
    mat = TEINTES[rg.integers(len(TEINTES))]; u0 = rg.uniform(0, 3, 2); c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][rg.integers(4)]; uv = lambda a, b: (u0[0]+(a*c-b*s)*.011, u0[1]+(a*s+b*c)*.011)
    t = rg.normal(0, .016 if etat == 'plat' else .026, 2)*e; h = lambda a, b: z+a*t[0]+b*t[1]
    if etat == 'taille':
        q = [(a*.87, b*.87) for a, b in S]; L.add(mat, [(x+a, y+b, z-2.2) for a, b in S]+[(x+a, y+b, h(a, b)) for a, b in q], [(i, (i+1) % 6, 6+(i+1) % 6, 6+i) for i in range(6)]+[tuple(range(6, 12))], [uv(a, b) for a, b in S+q])
    elif etat == 'plat': L.add(mat, [(x+a, y+b, h(a, b)) for a, b in S], [tuple(range(6))], [uv(a, b) for a, b in S])
    else: L.add(mat, [(x+a, y+b, h(a, b)-1.5) for a, b in S]+[(x, y, z+.15)], [(i, (i+1) % 6, 6) for i in range(6)], [uv(a, b) for a, b in S]+[uv(0, 0)])
def rang(L, y, pair, taille=0., noye=False, z=None, seuil=-9.):
    """un rang de pavés sur toute la longueur. taille : part de pavés à arêtes franches ; seuil : la cendre avale les pavés par nappes, pas un par un"""
    for k in range(49 if pair else 48):
        x = -X+25*k+(0 if pair else 12.5)
        if any(a-12 < x < b+12 and c-12.5 < y < d+12.5 for a, b, c, d in VIDES): continue
        if float(fbm(np.array([[x*.011, y*.02, 7.7]]), 2, 3)[0]) < seuil: continue
        pave(L, x, y, (prof(y) if z is None else z)+rg.normal(.02, .2)*bout(x, 40), 'noye' if noye else 'taille' if rg.random() < taille else 'plat')

# ================ 1. PLAN DES ACCIDENTS (asymétrie voulue : deux tronçons voisins sont tête-bêche)
REG = (92., 192.)                                                # regard à galet, voie y = +130
EGOUT = (-262., 0.)                                              # tampon de l'égout, dans l'entrevoie
BITUME = [(-332,-187), (-289,-190), (-262,-183), (-246,-160), (-251,-137), (-331,-137), (-344,-163)]
TOLE = (-452., -372., -246., -204.)
VIDES += [(REG[0]-2, REG[1]+2, VOIE-52, VOIE+52), (EGOUT[0]-27, EGOUT[0]+27, -27, 27), (-318, -266, -180, -150), (-440, -384, -240, -212)]
CPT = (-27., 57., 374., 426.)                                   # fosse du relevage de condensat, dans le trottoir y > 0

# ================ 2. VOIES : rails à gorge, rainure de câble, fosse
L = Lot('Voie')
for s in (1, -1):                                                # les deux rails d'une voie, ornière vers l'axe
    d = [(55.5,-1.9), (55.5,-.35), (57.4,-.35), (57.9,-3.6), (61.2,-3.6), (61.7,-.5), (62.5,0), (68.4,0), (69,-.6), (69,-2.2)]
    q = [(VOIE+s*a, z) for a, z in d]; q = q if s > 0 else q[::-1]; a, b = (q[:6], q[5:]) if s > 0 else (q[4:], q[:5])
    ext(L, ('fer_noir', .7), a, (-X, X)); ext(L, ('acier_poli', .05), b, (-X, X))
for s in (1, -1):                                                # fers en Z de la rainure, lèvres polies par les lames
    f = lambda p: sorted([(VOIE+s*a, z) for a, z in p], key=lambda v: v[0]) if s > 0 else [(VOIE-a, z) for a, z in reversed(p)]
    ext(L, ('fer_noir', .35), f([(3.3,-.2), (6.9,-.2), (7,-2)]), (-X, X)); LEV = [(1.5,-12), (1.52,-.7), (2,-.2), (3.3,-.2)]; ext(L, ('acier_poli', .1), sorted([(-VOIE+s*a, z) for a, z in LEV], key=lambda v: (v[0], v[1] if s > 0 else -v[1])), (-X, X), False)
    for x0, x1, q in ((-X, REG[0], LEV), (REG[0], REG[1], [(1.5,-2.2)]+LEV[1:]), (REG[1], X, LEV)): ext(L, ('acier_poli', .1), sorted([(VOIE+s*a, z) for a, z in q], key=lambda v: (v[0], v[1] if s > 0 else -v[1])), (x0, x1), False)
FOS = Lot('Fosse')
for y, x0, x1, w in ((VOIE, -X, REG[0], 14), (VOIE, REG[1], X, 14), (VOIE, *REG, 47), (-VOIE, -X, X, 14)):
    ext(FOS, ('brique', .5), [(y-w,-1.4), (y-w+.01,-29.5), (y+w-.01,-29.5), (y+w,-1.4)], (x0, x1), False)
for x, n in ((REG[0], 1), (REG[1], -1)): V = [(x, VOIE-47, -1.4), (x, VOIE+47, -1.4), (x, VOIE+47, -29.5), (x, VOIE-47, -29.5)]; FOS.add(('brique', .5), V, [(3,2,1,0) if n > 0 else (0,1,2,3)], [(v[1]*.01, v[2]*.01) for v in V])
FOS.fin()
for y, a, b in ((VOIE, -X, REG[0]-1), (VOIE, REG[1]+1, X), (-VOIE, -X, X)): L.cyl((a, y, -10), (b, y, -10), 1.5, ('acier', .4), 6, False)       # câble de 30 ; dans le regard il file (section 6)
B = [(x, s*VOIE+d, -.2) for s in (1, -1) for x in np.arange(-525, 526, 150) for d in (-5.2, 5.2) if s*d > 0 or abs(x) > 500]; L.rivets(B, UZ, 1.5, 'fer_noir', True)   # étriers noyés tous les 1,5 m
for x, y in ((214, RAIL0+3.5), (-96, -RAIL1+3.5), (-398, RAIL1-3.5)):                                                  # joints de rail et leurs éclisses
    L.add('trou', [(x+a, y+b, z) for b, z in ((-3.7, -.9), (-3.1, .03), (3.1, .03), (3.7, -.9)) for a in (-.35, .35)], [(i, i+1, i+3, i+2) for i in (0, 2, 4)])
L.fin()

# ================ 3. LIT ET PAVAGE
LIT = Lot('Lit')
JT = -.95                                                        # joints garnis de cendre jusqu'à 6 mm du dessus des pavés
for a, b in ((RAIL0+12.3, VOIE-5), (VOIE+5, RAIL1-12.3)):
    for q in ((-X, REG[0]-2), (REG[1]+2, X)): ext(LIT, ('cendre', .2), [(a, JT), (b, JT)], q, False)                # ouvert au-dessus du regard
    ext(LIT, ('cendre', .2), [(-b, JT), (-a, JT)], (-X, X), False)
for a, b in ((RAIL0+12.3, VOIE-46.8), (VOIE+46.8, RAIL1-12.3)): ext(LIT, ('cendre', .2), [(a, JT), (b, JT)], (REG[0]-2.1, REG[1]+2.1), False)
LIT.fin()
P0, P1, P2 = Lot('Pave_voie'), Lot('Pave_bord'), Lot('Pave_rue')
for s in (1, -1):
    for c in (VOIE-7-24.3, VOIE+7+24.3):                         # deux rangs de chaque côté de la rainure, polis par les roues
        rang(P0, s*(c-10.4), c > VOIE, .03, z=-.3); rang(P0, s*(c+10.4), c < VOIE, .03, z=-.3)
    rang(P1, s*(RAIL0-14.3), True, .05, z=-.35); rang(P1, s*(RAIL1+14.3), True, .5)      # relief vrai le long des rails extérieurs
    rang(P2, s*(RAIL0-14.3-20.8), False, noye=True, z=-.55, seuil=.12); rang(P2, s*(RAIL1+14.3+20.8), False, noye=True, z=prof(234)+.45, seuil=.02)
[o.__setitem__('huile', .45) for o in P0.fin()]; P1.fin(); P2.fin()

# cendre damée : elle remplit l'entrevoie et l'accotement, avale les pavés, garde les ornières gelées
def trace(x, y):
    """axe de la trace de roue la plus proche, mesuré depuis l'axe de la rue : elle serpente, sinon elle se lit comme un rail"""
    e = bout(x); return RAIL1+45+11*e*math.sin(x*.0093+(2 if y > 0 else 0)) if abs(y) > RAIL1 else 19.+9*e*math.sin(x*.0081+(1.3 if y > 0 else 4))
def relief(x, y):
    a = abs(y); e = bout(x); n = float(fbm(np.array([[x*.016, y*.05, 3.1]]), 3, 5)[0]); d = a-trace(x, y); z = prof(y)-.55+n*1.5*e
    # trace large et peu profonde, comblée par plaques ; au raccord elle reste à la même cote que chez le voisin
    cr = 1.7+e*(max(0., 1.7+7*float(bruit(np.array([[x*.012, 9.3 if y > 0 else 4.7, .4 if a > RAIL1 else 2.6]]), 8)[0]-.5))-1.7); z += -cr*math.exp(-(d/11.)**2)+.18*cr*math.exp(-((abs(d)-18)/6.)**2)
    if a > RAIL1 and a > 258: z = prof(AUGE0-4)-.05
    if abs(a-RAIL1) < .1 or abs(a-RAIL0) < .1: z = -1.5
    q = math.hypot(x-EGOUT[0], y-EGOUT[1]); return min(z, -.9-.02*max(0, 45-q)) if q < 52 else z
C = Lot('Cendre'); xs = np.linspace(-X, X, 19)
def nappe(col, mat, s):
    """col(x) : ordonnées croissantes en |y| ; s : côté de la rue"""
    G_ = [[s*v for v in col(x)] for x in xs]; m = len(G_[0]); V = [(x, y, relief(x, y)) for x, g in zip(xs, G_) for y in g]; f = [(i*m+j, i*m+m+j, i*m+m+j+1, i*m+j+1) for i in range(len(xs)-1) for j in range(m-1)]; C.add(mat, V, f if s > 0 else [q[::-1] for q in f], [(x*.01, abs(y)*.01) for x, y, z in V])
for s in (1, -1):
    nappe(lambda x: [RAIL1, (r := trace(x, s*250))-20, r-11.5, r-6, r+6, r+11.5, AUGE0-4], ('cendre', .15), s)
    nappe(lambda x: [0, (r := trace(x, s*20))-6, r+6, r+12, 45, RAIL0], ('cendre', .25), s)
C.fin()

# ================ 4. CANIVEAU À MENUAILLE : auge de fonte, grilles, ponts de tôle, bordure boulonnée
A = Lot('Caniveau'); zb = prof(AUGE0-4); zg = zb-.1; xa = np.linspace(-X, X, 5)
ext(A, ('fonte', .4), [(AUGE0-4, zb-1), (AUGE0-4, zb+.05), (AUGE0-.3, zb-.1), (AUGE0, zb-.6), (AUGE0+.4, -26), (AUGE0+4, -29.2), (AUGE1-4, -29.2), (AUGE1-.4, -26), (AUGE1, -3)], xa)
ext(A, ('acier_poli', .1), [(AUGE0+7, -29.3), (AUGE0+9.5, -29.0), (AUGE0+12, -29.3)], (-X, X))                                  # sillon des rats
for s in (1, -1):
    for i in range(8):                                           # bordures de 1,5 m boulonnées entre elles
        x0, x1 = -X+150*i+.35, -X+150*i+149.65; dz = 0 if i in (0, 7) else rg.normal(0, .22); g = -1.1 if (s, i) == (-1, 5) else 0
        ext(A, ('fonte', .25), [(AUGE1+g, -9), (AUGE1+g, -1.1+dz), (AUGE1+1.6+g, .45+dz), (BORD-.8+g, .5+dz), (BORD+g, -.3+dz), (BORD+g, -1.5)] if s > 0 else [(-BORD-g, -1.5), (-BORD-g, -.3+dz), (-BORD+.8-g, .5+dz), (-AUGE1-1.6-g, .45+dz), (-AUGE1-g, -1.1+dz), (-AUGE1-g, -9)], (x0, x1), False)
        A.rivets([(x, s*(AUGE1+7+g), .47+dz) for x in (x0+7, x1-7)], UZ, 1.7, 'fer_noir', True)
def grille(x, s, dz=0., tord=0.):
    """grille de 60 x 24, barreaux de 25 espacés de 25, posée dans sa feuillure"""
    for y in (AUGE0+.2, AUGE1-2.4): trait(A, ('fer_noir', .2), x, x+60, *sorted((s*y, s*(y+2.2))), zg+dz, 2.6)
    for k in range(10): u = x+3.2+k*5.7; q = tord*math.sin(k*.55)*2.2 if tord else 0; trait(A, ('fer_noir', .2), u+q, u+2.5+q, *sorted((s*(AUGE0+2), s*(AUGE1-2))), zg+dz-.3-abs(q)*.5, 2.4, False)
GR = {1: (-528, -467, -30, 31, 262, 323), -1: (-528, -240, -179, -118, 228, 467)}
for s in GR:
    for i, x in enumerate(GR[s]): grille(x, s, tord=1. if (s, i) == (1, 3) else 0.)
def pont(x0, x1, s, mat=('plaque_sol', .15)):
    """tôle larmée qui monte de la chaussée à la bordure, devant une porte"""
    q = [(251, prof(251)-.6), (251.4, prof(251)+.5), (AUGE0+1, prof(251)+1.3), (AUGE1+2.5, .95), (AUGE1+8.4, 1.15), (AUGE1+8.8, .3)]; q = q if s > 0 else [(-y, z) for y, z in reversed(q)]; ext(A, mat, q, (x0, x1), False)
    for x, n in ((x0, -1), (x1, 1)):
        if abs(x) < X-1: V = [(x, y, z) for y, z in q]+[(x, y, z-2.) for y, z in reversed(q)]; A.add(mat, V, [tuple(range(12)) if n < 0 else tuple(range(11, -1, -1))])
    A.rivets([(x, s*(AUGE1+6), 1.1) for x in (x0+8, x1-8)]+[(x, s*255, prof(251)+.75) for x in (x0+8, x1-8)], UZ, 1.7, 'acier', True)
for s in (1, -1): pont(-X, -532, s); pont(532, X, s)
pont(98, 236, 1); pont(-392, -262, -1, ('plaque_sol', .5)); A.fin()

# ================ 5. TROTTOIRS : dalles de laitier coulé, plaques de visite du Capillaire au pied des façades
T = Lot('Trottoir'); 
for y0, y1, x0, x1 in ((AUGE1+2, CPT[2], -X, X), (CPT[3], 480, -X, X), (CPT[2], CPT[3], -X, CPT[0]), (CPT[2], CPT[3], CPT[1], X)): ext(T, ('bitume', 1.), [(y0, -1.5), (y1, -1.5)], (x0, x1), False)      # ouvert au-dessus de la fosse
ext(T, ('bitume', 1.), [(-480, -1.5), (-AUGE1-2, -1.5)], (-X, X), False)
Y0, Y1, Y2, Y3 = BORD+.8, 367., 433., 480.
def coupes(n, a=-X, b=X): c = np.cumsum(rg.uniform(.75, 1.25, n)); return [a, *(a+(b-a)*c[:-1]/c[-1]), b]
FELE = {(1, 0, 4), (-1, 1, 6), (-1, 0, 2)}; PANSE = {(1, 0, 2), (1, 0, 6), (-1, 0, 4), (-1, 0, 5)}; SALE = (.1, .3, .5, .7, .85)      # PANSE : tranchée refermée en pavés de laitier de 20 x 10
for s in (1, -1):
    for r, (y0, y1, su) in enumerate(((Y0, Y1, .55), (Y1+1.4, Y2-.6, .8))):
        c = coupes(9 if r else 8); paires = list(zip(c, c[1:]))
        if (s, r) == (1, 1): paires = [*zip(k := coupes(4, -X, CPT[0]-5.5), k[1:]), *zip(k := coupes(4, CPT[1]+5.5, X), k[1:])]      # la fosse coupe le rang
        for i, (x0, x1) in enumerate(paires):
            su = SALE[rg.integers(5)]; fin_ = i in (0, len(paires)-1); su = .5 if fin_ else su; z = -.05 if fin_ else rg.normal(-.05, .2); p = (0, 0) if fin_ else (rg.normal(0, .003), rg.normal(0, .004)); w = lambda q: q if s > 0 else [(x, -y) for x, y in reversed(q)]
            if (s, r, i) in FELE:                                # dalle fendue par le gel : trois morceaux qui ont bougé
                m = x0+(x1-x0)*rg.uniform(.35, .65); my = (y0+y1)/2+4; n = m+rg.uniform(-14, 14); g = .4
                for q, dz, t in (([(x0+g, y0), (m-g, y0), (n-g, my), (x0+g, my+9)], -.5, (-.008, .004)), ([(m+g, y0), (x1-g, y0), (x1-g, y1), (n+15, y1), (n+g, my)], 0, (.004, 0)), ([(x0+g, my+9.8), (n-g, my+.8), (n+14, y1), (x0+g, y1)], .25, (0, -.008))): dalle(T, ('beton', su+.1), w(q), z+dz, .6, pente=t)
            elif (s, r, i) in PANSE: dalle(T, ('pave', .25), w(rect(x0+.7, x1-.7, y0, y1)), z-.3, .8, pente=p, uv=(.02, .02))
            else: dalle(T, ('pierre' if r else 'beton', su), w(rect(x0+.7, x1-.7, y0, y1)), z, 1.1, pente=p)
    c = coupes(7)
    for i, (x0, x1) in enumerate(zip(c, c[1:])):                 # tôle larmée vissée : le Capillaire passe dessous et tient la bande sans givre
        mat = ('plaque_sol', .35 if i in (0, 6) else (.1, .35, .6)[(i*2+(s > 0)) % 3]); q = rect(x0+.4, x1-.4, *sorted((s*(Y2+.6), s*Y3))); dalle(T, mat, q, 0 if i in (0, 6) else rg.normal(0, .12), .5, uv=(0, 0))
        T.rivets([(x, s*y, .02) for x, y in ((x0+7, Y2+6), (x1-7, Y3-7))], UZ, 1.6, 'acier', True)
# bouches à clé : chapeau de laiton, carré de manoeuvre ; ce qu'on touche se voit
for x, y, m in ((-150, 322, 'laiton_mat'), (-205, -331, 'fonte'), (405, -326, 'fonte')):
    T.rev([(9.5, -.6), (9.2, .35), (7.2, .4)], (x, y, 0), UZ, 'fonte', 6, False); T.rev([(6.95, -.6), (6.5, .75), (2.6, .85), (2.3, .25)], (x, y, 0), UZ, m, 6, False); T.add('trou', [(x+a*2., y+b*2., .5) for a, b in ((-1,-1), (1,-1), (1,1), (-1,1))], [(0,1,2,3)])
T.fin()

# ================ 6. REGARDS
G = Lot('Regard'); gx0, gx1 = REG                                 # regard à galet : cadre, grille côté entrevoie, trappe pleine côté chaussée
for y0, y1 in ((VOIE-52, VOIE-46), (VOIE+46, VOIE+52)): dalle(G, ('fonte', .3), rect(gx0-4, gx1+4, y0, y1), 0, .5, uv=(0, 0))
for x0, x1 in ((gx0-4, gx0+3), (gx1-3, gx1+4)):
    for y0, y1 in ((VOIE-46, VOIE-7), (VOIE+7, VOIE+46)): dalle(G, ('fonte', .3), rect(x0, x1, y0, y1), 0, .5, uv=(0, 0))
for k in range(12):                                               # deux barreaux manquent : volés pour le fer
    if k in (5, 6): continue
    u = gx0+5.6+k*7.6; trait(G, ('fer_noir', .15), u, u+2.4, VOIE-46.5, VOIE-6.8, -.25, 3.5, False)
dalle(G, ('plaque_sol', .2), rect(gx0+2.9, gx1-2.9, VOIE+7.4, VOIE+46.1), -.1, .5, uv=(0, 0))
for x in (gx0+18, gx1-18): G.rev([(3.6, -.1), (3.2, .6), (2, .5)], (x, VOIE+26, 0), UZ, 'laiton', 8, False); G.add('trou', [(x+a*2.6, VOIE+26+b*2.6, -.05) for a, b in ((-1,-1), (1,-1), (1,1), (-1,1))], [(0,1,2,3)])
# galet porteur : axe, paliers à godet de graisse ; le câble file vers -x sur cette voie
xg = (gx0+gx1)/2; ZA = -19.2; g = tour('Galet', [(1.6,-3.2), (9.6,-3), (7.6,-1.2), (7.6,1.2), (9.6,3), (1.6,3.2)], repere((xg, VOIE, ZA), -UY), 'bronze', 10); r = rotor(g, 6.3)
with pris(r): K = Lot('Axe_galet'); K.cyl((xg, VOIE+12, ZA), (xg, VOIE-15, ZA), 1.7, 'acier_poli', 6); K.fin()
for y in (VOIE-13, VOIE+9): G.boite(xg-5, xg+5, y-2, y+2, -29.6, -15.6, ('fonte', .5), '-z')
G.rev([(3.4, 0), (3.4, 5), (2, 6.4)], (xg-9.5, VOIE-13, -20), UZ, 'laiton', 8); G.boite(xg-13, xg-5, VOIE-15, VOIE-11, -29.6, -20, ('fonte', .5), '-z')                                             # godet de graisse du palier
# le câble file à 3 m/s vers -x : trois torons au pas de 60 cm, donc 5 tours/s, cote pour cote avec le galet
def toron(nom, mat, lobes):
    n = 9; lg = REG[1]-REG[0]+6; V = []; F = []
    for k in range(n):
        for l in lobes:
            for da, ra in ((-60, 1.15), (0, 1.85), (60, 1.15)): t = math.radians(l*120+da)+2*math.pi*lg*k/(n-1)/60; V.append((ra*math.cos(t), ra*math.sin(t), lg*(k/(n-1)-.5)))
    m = 3*len(lobes)
    for k in range(n-1):
        for q in range(len(lobes)): F += [(k*m+q*3+j, k*m+q*3+j+1, k*m+m+q*3+j+1, k*m+m+q*3+j) for j in (0, 1)]
    o = maillage(nom, V, F, mat, None, 30.); o.matrix_world = repere((xg, VOIE, -10), UX); return o
r = rotor(toron('Cable_vif', 'acier', (0, 1)), 5.)
with pris(r): toron('Cable_toron_neuf', 'acier_poli', (2,))                                                             # un toron remplacé : c'est lui qu'on voit courir
t = texte('CÂBLE', Matrix.Translation(((gx0+gx1)/2, VOIE-49, .03)), 4.6, 'encre', 0); t.data.resolution_u = 1; t.data.fill_mode = 'FRONT'
# RELEVAGE DE CONDENSAT, sous la grille du trottoir : une turbine prend la vapeur au Capillaire, le pignon de 12 mène la roue de 16,
# dont le maneton pousse une pompe à coulisse ; elle renvoie au retour l'eau de purge de la rue avant qu'elle gèle. La chaleur perdue sort par la grille.
H = Lot('Relevage'); a, b, c, d = CPT; Z0 = -29.5; ZR = -6.4; Y = 402.; X1 = -5.; X2 = X1+28; W = .55
H.add(('brique_vernissee', .3), [(x, y, z) for x, y in rect(a, b, c, d) for z in (Z0, -1.4)], [(2*i, 2*i+1, (2*i+3) % 8, (2*i+2) % 8) for i in range(4)]+[(0, 2, 4, 6)], [((x+y)*.01, z*.01) for x, y in rect(a, b, c, d) for z in (Z0, -1.4)])
for q in (rect(a-5, b+5, c-5, c+1.5), rect(a-5, b+5, d-1.5, d+5), rect(a-5, a+1.5, c+1.5, d-1.5), rect(b-1.5, b+5, c+1.5, d-1.5)): dalle(H, ('fonte', .1), q, .1, .6, uv=(0, 0))
for y, w_ in ((c+13.6, 1.), (Y+13.5, 1.6), (Y+18, .8), (Y+21, .8)): trait(H, ('fer_noir', .1), a+1, b-1, y-w_, y+w_, -.05, 1.2)
for x in (X1-14, X1+14, X2+17): trait(H, ('fer_noir', .1), x-1, x+1, c+1, Y+13.5, -.05, 1.2, False)                   # châssis de la dalle de verre armé ; la buée sort par la fente du fond
H.add('verre', [(x, y, -.5) for x, y in rect(a+1, b-1, c+1, Y+13.5)], [(0, 1, 2, 3)])
H.rivets([(x, y, .12) for x in (a-1.8, b+1.8) for y in (c-1.8, d+1.8)], UZ, 1.7, 'laiton', True)
H.cyl((a, d-7, -22), (b, d-7, -22), 5., ('laine_laitier', .3), 8, False); H.cyl((a, c+6, -25), (b, c+6, -25), 3., 'cuivre', 6, False)        # Capillaire calorifugé, retour nu
for x in (a+9, b-12): H.cyl((x, d-7, -22), (x+2.4, d-7, -22), 5.5, 'laiton_mat', 8)
H.rev([(12, 0), (12, 13), (9.5, 16), (4, 17.5)], (X1, Y, Z0), UZ, ('fonte', .2), 10); H.cyl((X1+7, d-8, -20), (X1+7, Y+5, -20), 1.8, 'cuivre', 6)      # turbine et sa prise
F1 = Matrix.Translation((X1, Y, ZR)); F2, ph = engrener(F1, 2., 12, 16, 0.)
def roue_nue(nom, z, F, w):
    av = set(bpy.data.objects); q = roue(nom, 2., z, 3.4, F, 'laiton', w, trou=3.); o = [x for x in set(bpy.data.objects)-av if x.type == 'CURVE'][0]; o.data.bevel_depth = 0; o.data.extrude = 1.7; o.data.fill_mode = 'FRONT'; return q
roue_nue('Pignon_12', 12, F1, W); R2 = roue_nue('Roue_16', 16, F2@Matrix.Rotation(ph, 4, 'Z'), -W*12/16)
H.cyl((X1, Y, Z0+16), (X1, Y, ZR+2.4), 3.05, 'acier_poli', 8); H.cyl((X2, Y, Z0), (X2, Y, ZR+2.4), 3.05, 'acier_poli', 8)
with pris(R2): K = Lot('Maneton'); K.rev([(1.7, 0), (1.7, 2.7), (1.2, 3.1)], (X2+9, Y, ZR+1.6), UZ, 'acier_poli', 6); K.fin()
tg = tour('Plongeur', [(1.3, 0), (1.3, 29)], repere((X2+2.2, Y, ZR+3.4), UX), 'acier_poli', 6); tg = piston(tg, 18, -W*12/16, .25)     # coulisse : la course suit exactement le maneton
with pris(tg): K = Lot('Coulisse'); [K.boite(X2+u-1.1, X2+u+1.1, Y-12.5, Y+12.5, ZR+2., ZR+4.5, 'bronze', '-z') for u in (-2.9, 2.9)]; K.fin()
H.cyl((X2+21, Y, ZR+3.4), (b, Y, ZR+3.4), 2.2, 'laiton', 8); H.cyl((b-5, Y, ZR+3), (b-5, c+6, -25), 1.8, 'cuivre', 6, False); H.boite(b-10, b-1, Y-4, Y+4, Z0, ZR+2, ('fonte', .3), '-z')
H.rev([(4, 0), (4, 3), (1.5, 4)], (a+8, c+8, Z0), UZ, 'laiton', 6); H.rev([(1.8, 0), (1.5, 4), (.2, 7)], (a+8, c+8, Z0+4), UZ, 'lampe', 5); lampe((a+10, c+10, -14), 18., (1., .6, .26), 2.2)     # veilleuse contre le gel
H.boite(15-19, 15+19, 456-12, 456+12, -.4, .55, ('fonte', .15), '-z'); H.fin(); panneau('prop_capillaire', (15, 456, .6), UZ, 34, UY)
# tampon de l'égout : côtes rayonnantes, deux trous de levage
ex, ey = EGOUT; G.rev([(35.5, -2.2), (34.8, -.15), (31, -.1), (30.6, -1)], (ex, ey, 0), UZ, ('fonte', .3), 12, False); G.rev([(30.9, -1.1), (29.4, .05), (25.6, .1), (25, -.6), (7.4, -.6), (6.8, .15), (.1, .2)], (ex, ey, 0), UZ, ('fonte', .1), 12, False)
for k in range(8): a = k*math.pi/4+.2; G.boite(7, 25.4, -1.2, 1.2, -.7, .08, ('fonte', .1), '-z-x+x', Matrix.Translation((ex, ey, 0))@Matrix.Rotation(a, 4, 'Z'))
for a in (.6, .6+math.pi): c, s_ = math.cos(a), math.sin(a); G.add('trou', [(ex+c*u-s_*v, ey+s_*u+c*v, -.52) for u, v in ((19,-1.6), (23.5,-1.6), (23.5,1.6), (19,1.6))], [(0,1,2,3)])
G.fin()

# ================ 7. REPRISES, GEL, PERTES
D = Lot('Reprises'); dalle(D, ('bitume', .8), BITUME, .35, 2.2, 1.9)
a, b, c, d = TOLE; dalle(D, ('plaque_sol', .55), rect(a, b, c, d), prof(225)+.75, .4, 1.4, (0, .042), uv=(.3, .2)); D.rivets([(x, y, prof(225)+.78+(y+225)*.042) for x in (a+6, (a+b)/2, b-6) for y in (c+5, d-5)], UZ, 1.8, 'acier', True)
D.boite(-13, 13, -2, 2, 0, 1., 'fer_noir', '-z', Matrix.Translation((150, -(AUGE1+5.6), .5)));  D.rivets([(150+u, -(AUGE1+5.6), 1.5) for u in (-10, 10)], UZ, 1.5, 'acier', True)   # crampon d'une bordure déplacée
for i in range(4):                                               # gaillettes tombées des tenders et des porteurs
    y = rg.choice((-1, 1))*rg.choice((rg.uniform(34, 57), rg.uniform(203, 262))); x = rg.uniform(-540, 540); r = rg.uniform(1.2, 2.9); q = rg.uniform(.7, 1.25, 5)*r; t = rg.uniform(0, 6); z = max(relief(x, y), prof(y)-.5 if abs(y) > RAIL1 else -1.2)
    D.add('charbon', [(x+q[k]*math.cos(t+k*1.571), y+q[k]*math.sin(t+k*1.571), z+r*.25*(k % 2)-.4) for k in range(4)]+[(x+.2*r, y, z+q[4]*.9)], [(k, (k+1) % 4, 4) for k in range(4)])
D.fin()
E = Lot('Glace')                                                 # la glace est plate : la cendre en dessine le rivage
def gel(x0, x1, y0, y1, z, su=.15, p=55.):
    """flaque gelée en fuseau ; lé de zinc sans joint : gris bleu, rayé en long par les roues"""
    u = lambda y: .18+(y-y0)*.011; m = (y0+y1)/2; P = [(x0, m), (x0+p, y0), (x1-p, y0), (x1, m), (x1-p, y1), (x0+p, y1)]
    E.add(('zinc', su), [(x, y, z) for x, y in P], [tuple(range(6))], [(u(y), x*.01) for x, y in P])
def flaque(x, y, lg, la):
    n = 8; Q = [(x+lg*r*math.cos(t), y+la*r*math.sin(t)) for t, r in zip(np.linspace(0, 2*math.pi, n+1)[:-1], rg.uniform(.5, 1.25, n))]
    E.add(('zinc', .85), [(x, y, relief(x, y)+.5)]+[(u, v, relief(u, v)+.3) for u, v in Q], [(0, 1+i, 1+(i+1) % n) for i in range(n)], [(.18+abs(v)*.011, u*.01) for u, v in [(x, y)]+Q])
for x, side, lg, la in ((-430, 1, 52, 11), (318, 1, 74, 13), (-175, -1, 40, 10), (447, -1, 58, 12)): flaque(x, trace(x, side*250)*side, lg, la)
for x, side, lg, la in ((60, 1, 44, 8), (-90, -1, 36, 9), (246, -1, 48, 8)): flaque(x, trace(x, side*20)*side, lg, la)
gel(-406, -30, AUGE0, AUGE1, -23.5, .4, 4.); gel(4, 228, -AUGE1, -AUGE0, -23.5, .4, 4.)
E.fin()

vapeur((EGOUT[0]+21, 0, .5), (0, 0, 1), .35, .16, .5, 'vapeur', .12); vapeur((X1+6, Y-8, -6), (0, -.15, 1), .5, .16, .6, 'vapeur', .3)
S = [(-480,-30), (480,-30), (480,0), (AUGE1,.3), (AUGE1-1,-4.2), (AUGE0-6,-4.2), (RAIL1+10,-.4), (-RAIL1-10,-.4), (-AUGE0+6,-4.2), (-AUGE1+1,-4.2), (-AUGE1,.3), (-480,0)]; n = len(S)   # sol porteur : un seul solide, sans joint entre tronçons
collision(maillage('COL', [(x, y, z) for x in (-X, X) for y, z in S], [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)]+[tuple(range(n-1, -1, -1)), tuple(range(n, 2*n))], 'trou'), True)
exporter(dict(titre='Rue à tramway, tronçon de 12 m', resume='Deux voies à fente de câble, pavés de basalte, ornières gelées, caniveau à menuaille et relevage de condensat sous verre', fiche='docs/ville/transports/rues-et-regles-de-circulation.md'), taille=(1200, 960, 30), ao_dist=70, tolerer=('Texte',))
