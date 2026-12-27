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

# ---------------- pavés de basalte à six pans : 250 entre plats ; chaque pavé prend sa teinte dans une pierre de la texture
BLEU = [(1.245,1.65), (1.255,1.45), (.943,.75), (1.35,.55), (1.067,.85), (1.328,1.75), (.84,.25), (1.245,.25), (1.626,.25), (1.423,.45), (.756,.75), (1.429,1.05), (.249,1.45), (1.845,1.65), (1.83,.25), (.268,.85), (1.757,.95), (.32,1.35), (.523,1.35), (.726,1.35), (1.847,1.45), (.252,1.85), (.851,1.85), (.13,.15), (1.844,.65), (1.356,.95), (1.832,1.25), (1.647,1.45), (1.624,.05), (.715,.35)]
GRIS = [(.931,.15), (1.521,1.15), (.339,1.75), (1.712,.35), (.584,1.95), (.522,1.15), (1.227,1.25), (1.781,1.95), (1.33,.15), (.454,1.85), (.222,.05), (.54,.15), (1.658,.65), (1.229,1.05)]
BRUN = [(1.531,.15), (.915,1.15), (.648,.25), (.721,1.15), (1.731,1.75), (.393,1.95), (.513,.35), (.552,.95), (1.388,1.95), (1.109,.35), (1.269,1.85), (.82,.45)]
VIDES = []                                                       # rectangles sans pavés : regards, reprises
def pave(L, mat, x, y, z, casse, jeu=1.1):
    """casse : pavé taillé à arêtes franches (16 triangles) ; sinon pavé bombé par l'usure (6 triangles)"""
    w, R = (25-jeu)/2, 13.87-jeu*.62; e = bout(x, 45); S = [(0,-R), (w,-R/2), (w,R/2), (0,R), (-w,R/2), (-w,-R/2)]; S = [(a+e*rg.normal(0, .28), b+e*rg.normal(0, .28)) for a, b in S]
    coupe = abs(x) > X-1; use = rg.random() < .5; T = BLEU if (k := rg.random()) < .66 else GRIS if k < .88 else BRUN; u0 = T[rg.integers(len(T))]; f = rg.choice((-1, 1)); t = rg.normal(0, .022, 2)*e; h = lambda a, b: z+a*t[0]+b*t[1]; uv = lambda a, b: (u0[0]+b*f*.0046, u0[1]+a*.0042)
    if coupe: s = 1 if x > 0 else -1; S = [(0,-R), (0,0), (0,R), (-s*w,R/2), (-s*w,-R/2)]; S = S if s > 0 else S[::-1]; L.add(mat, [(x+a, y+b, z-(.35 if a or b else 0)) for a, b in S], [tuple(range(5))], [uv(a, b) for a, b in S]); return
    if casse and use: casse = False; use = False
    if casse:
        q = [(a*.80, b*.80) for a, b in S]; L.add(mat, [(x+a, y+b, z-2.3) for a, b in S]+[(x+a, y+b, h(a, b)) for a, b in q], [(i, (i+1) % 6, 6+(i+1) % 6, 6+i) for i in range(6)]+[tuple(range(6, 12))], [uv(a, b) for a, b in S+q]); return
    if use: L.add(mat, [(x+a, y+b, h(a, b)-.15) for a, b in S], [tuple(range(6))], [uv(a, b) for a, b in S]); return      # usé à plat par les roues
    L.add(mat, [(x+a, y+b, h(a, b)-.75) for a, b in S]+[(x, y, z+.25)], [(i, (i+1) % 6, 6) for i in range(6)], [uv(a, b) for a, b in S]+[uv(0, 0)])
def rang(L, mat, y, pair, casse=False, garde=1., z=None, seuil=None):
    """un rang de pavés sur toute la longueur. garde : part des pavés encore là ; seuil(x) : cote de cendre qui avale le pavé"""
    for k in range(49 if pair else 48):
        x = -X+25*k+(0 if pair else 12.5)
        if any(a-12 < x < b+12 and c-12.5 < y < d+12.5 for a, b, c, d in VIDES): continue
        if rg.random() > garde and bout(x, 30) > .9: continue
        pave(L, mat, x, y, (prof(y) if z is None else z)+rg.normal(.05, .28)*bout(x, 40), casse)

# ================ 1. PLAN DES ACCIDENTS (asymétrie voulue : deux tronçons voisins sont tête-bêche)
REG = (92., 192.)                                                # regard à galet, voie y = +130
EGOUT = (-262., 0.)                                              # tampon de l'égout, dans l'entrevoie
BITUME = [(-332,-187), (-289,-190), (-262,-183), (-246,-160), (-251,-137), (-331,-137), (-344,-163)]
TOLE = (-452., -372., -246., -204.)
VIDES += [(REG[0]-2, REG[1]+2, VOIE-52, VOIE+52), (EGOUT[0]-27, EGOUT[0]+27, -27, 27), (-318, -266, -180, -150), (-440, -384, -240, -212), (318, 352, 205, 222), (-60, -20, -56, -36)]

# ================ 2. VOIES : rails à gorge, rainure de câble, fosse
L = Lot('Voie')
for s in (1, -1):                                                # les deux rails d'une voie, ornière vers l'axe
    d = [(55.5,-1.9), (55.5,-.35), (57.4,-.35), (57.9,-3.6), (61.2,-3.6), (61.7,-.5), (62.5,0), (68.4,0), (69,-.6), (69,-2.2)]
    q = [(VOIE+s*a, z) for a, z in d]; q = q if s > 0 else q[::-1]; a, b = (q[:6], q[5:]) if s > 0 else (q[4:], q[:5])
    ext(L, ('fer_noir', .7), a, (-X, X)); ext(L, ('acier_poli', .05), b, (-X, X))
for s in (1, -1):                                                # fers en Z de la rainure, lèvres polies par les lames
    f = lambda p: sorted([(VOIE+s*a, z) for a, z in p], key=lambda v: v[0]) if s > 0 else [(VOIE-a, z) for a, z in reversed(p)]
    ext(L, ('fer_noir', .35), f([(3.3,-.2), (6.9,-.2), (7,-2)]), (-X, X)); ext(L, ('acier_poli', .1), f([(1.5,-12), (1.52,-.7), (2,-.2), (3.3,-.2)]), (-X, X))
FOS = Lot('Fosse')
for y, x0, x1, w in ((VOIE, -X, REG[0], 14), (VOIE, REG[1], X, 14), (VOIE, *REG, 47), (-VOIE, -X, X, 14)):
    ext(FOS, ('brique', .5), [(y-w,-1.4), (y-w+.01,-29.5), (y+w-.01,-29.5), (y+w,-1.4)], (x0, x1), False)
for x, n in ((REG[0], 1), (REG[1], -1)): V = [(x, VOIE-47, -1.4), (x, VOIE+47, -1.4), (x, VOIE+47, -29.5), (x, VOIE-47, -29.5)]; FOS.add(('brique', .5), V, [(3,2,1,0) if n > 0 else (0,1,2,3)], [(v[1]*.01, v[2]*.01) for v in V])
FOS.fin()
for s in (1, -1): L.cyl((-X, s*VOIE, -10), (X, s*VOIE, -10), 1.5, ('acier', .4), 6, False)                                # câble de 30
B = [(x, s*VOIE+d, -.2) for s in (1, -1) for x in np.arange(-525, 526, 150) for d in (-5.2, 5.2)]; L.rivets(B, UZ, 1.5, 'acier', True)   # étriers noyés tous les 1,5 m
for x, y in ((214, RAIL0+3.5), (-96, -RAIL1+3.5), (-398, RAIL1-3.5)):                                                  # joints de rail et leurs éclisses
    L.add('trou', [(x+a, y+b, z) for b, z in ((-3.7, -.9), (-3.1, .03), (3.1, .03), (3.7, -.9)) for a in (-.35, .35)], [(i, i+1, i+3, i+2) for i in (0, 2, 4)])
L.fin()

# ================ 3. LIT ET PAVAGE
LIT = Lot('Lit')
for a, b in ((RAIL0+12.3, VOIE-5), (VOIE+5, RAIL1-12.3)): ext(LIT, ('bitume', 1.), [(a, -1.45), (b, -1.45)], (-X, X))
LIT.fin()
P0, P1, P2 = Lot('Pave_voie'), Lot('Pave_bord'), Lot('Pave_rue')
for s in (1, -1):
    for c in (VOIE-7-24.3, VOIE+7+24.3):                         # deux rangs de chaque côté de la rainure
        rang(P0, ('pave', .38), s*(c-10.4), c > VOIE, z=-.3); rang(P0, ('pave', .38), s*(c+10.4), c < VOIE, z=-.3)
    rang(P1, ('pave', .5), s*(RAIL0-14.3), True, z=-.35); rang(P1, ('pave', .5), s*(RAIL1+14.3), True, casse=True, garde=.96)
    rang(P2, ('pave', .6), s*(RAIL0-14.3-20.8), False, garde=.45, z=-.7); rang(P2, ('pave', .6), s*(RAIL1+14.3+20.8), False, garde=.62)
[o.__setitem__('huile', .5) for o in P0.fin()]; P1.fin(); P2.fin()

# cendre damée : elle remplit l'entrevoie et l'accotement, avale les pavés, garde les ornières gelées
def relief(x, y):
    a = abs(y); e = bout(x); n = float(fbm(np.array([[x*.013, y*.035, 3.1]]), 3, 5)[0]); z = prof(y)-(.95 if a > RAIL1 else .95)+n*1.2*e
    r = RAIL1+44+6.5*e*math.sin(x*.014+(2 if y > 0 else 0)) if a > RAIL1 else 15.+6*e*math.sin(x*.012+(1.3 if y > 0 else 4)); d = a-r; cr = 1.5+1.5*e*float(bruit(np.array([[x*.017, 9.3 if y > 0 else 4.7, a*.004]]), 8)[0]); z += -cr*math.exp(-(d/6)**2)+(1.15*math.exp(-((d-10)/5)**2)+1.2*math.exp(-((d+10)/6)**2))*(.75+.6*e*n)
    if a > RAIL1: z = min(z, prof(y)+.75) if a < 255 else z*(1-(t := (a-255)/(AUGE0-4-255)))+t*(prof(AUGE0-4)-.05)
    if abs(a-RAIL1) < .1 or abs(a-RAIL0) < .1: z = -1.5
    q = math.hypot(x-EGOUT[0], y-EGOUT[1]); return min(z, -.9-.02*max(0, 45-q)) if q < 52 else z
C = Lot('Cendre'); xs = np.linspace(-X, X, 19)
def nappe(ys, mat):
    m = len(ys); V = [(x, y, relief(x, y)) for x in xs for y in ys]; C.add(mat, V, [(i*m+j, i*m+m+j, i*m+m+j+1, i*m+j+1) for i in range(len(xs)-1) for j in range(m-1)], [(x*.01, abs(y)*.01) for x, y, z in V])
yo = [RAIL1, 222, 233, 243, 253, AUGE0-4]; nappe(yo, ('cendre', .35)); nappe([-y for y in reversed(yo)], ('cendre', .35)); nappe([-RAIL0, -36, -24, -14, 0, 14, 24, 36, RAIL0], ('cendre', .45)); C.fin()

# ================ 4. CANIVEAU À MENUAILLE : auge de fonte, grilles, ponts de tôle, bordure boulonnée
A = Lot('Caniveau'); zb = prof(AUGE0-4); zg = zb-.1; xa = np.linspace(-X, X, 7)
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
GR = {1: (-528, -467, -30, 31, 262, 323, 384), -1: (-528, -240, -179, -118, -57, 228, 467)}
for s in GR:
    for i, x in enumerate(GR[s]): grille(x, s, tord=1. if (s, i) == (1, 3) else 0.)
def pont(x0, x1, s, mat=('plaque_sol', .15)):
    """tôle larmée qui monte de la chaussée à la bordure, devant une porte"""
    q = [(251, prof(251)-.6), (251.4, prof(251)+.5), (AUGE0+1, prof(251)+1.3), (AUGE1+2.5, .95), (AUGE1+8.4, 1.15), (AUGE1+8.8, .3)]; q = q if s > 0 else [(-y, z) for y, z in reversed(q)]; ext(A, mat, q, (x0, x1), False)
    for x, n in ((x0, -1), (x1, 1)):
        if abs(x) < X-1: V = [(x, y, z) for y, z in q]+[(x, y, z-2.) for y, z in reversed(q)]; A.add(mat, V, [tuple(range(12)) if n < 0 else tuple(range(11, -1, -1))])
    A.rivets([(x, s*(AUGE1+6), 1.1) for x in (x0+8, x1-8)]+[(x, s*255, prof(251)+.75) for x in (x0+8, x1-8)], UZ, 1.7, 'acier', True)
for s in (1, -1): pont(-X, -532, s); pont(532, X, s)
pont(98, 236, 1); pont(-392, -262, -1, ('tole_rouillee', .3)); A.fin()

# ================ 5. TROTTOIRS : dalles de laitier coulé, plaques de visite du Capillaire au pied des façades
T = Lot('Trottoir'); ext(T, ('bitume', 1.), [(AUGE1+2, -1.5), (480, -1.5)], (-X, X)); Y0, Y1, Y2, Y3 = BORD+.8, 367., 433., 480.
def coupes(n, a=-X, b=X): c = np.cumsum(rg.uniform(.75, 1.25, n)); return [a, *(a+(b-a)*c[:-1]/c[-1]), b]
FELE = {(1, 0, 4), (-1, 1, 6), (-1, 0, 2)}
for s in (1, -1):
    for r, (y0, y1, su) in enumerate(((Y0, Y1, .55), (Y1+1.4, Y2-.6, .8))):
        c = coupes(9 if r else 8)
        for i, (x0, x1) in enumerate(zip(c, c[1:])):
            fin_ = i in (0, len(c)-2); z = -.05 if fin_ else rg.normal(-.05, .2); p = (0, 0) if fin_ else (rg.normal(0, .003), rg.normal(0, .004)); w = lambda q: q if s > 0 else [(x, -y) for x, y in reversed(q)]
            if (s, r, i) in FELE:                                # dalle fendue par le gel : trois morceaux qui ont bougé
                m = x0+(x1-x0)*rg.uniform(.35, .65); my = (y0+y1)/2+4; n = m+rg.uniform(-14, 14); g = .4
                for q, dz, t in (([(x0+g, y0), (m-g, y0), (n-g, my), (x0+g, my+9)], -.5, (-.008, .004)), ([(m+g, y0), (x1-g, y0), (x1-g, y1), (n+15, y1), (n+g, my)], 0, (.004, 0)), ([(x0+g, my+9.8), (n-g, my+.8), (n+14, y1), (x0+g, y1)], .25, (0, -.008))): dalle(T, ('beton', su+.1), w(q), z+dz, .6, pente=t)
            else: dalle(T, ('beton', su), w(rect(x0+.7, x1-.7, y0, y1)), z, 1.1, pente=p)
    c = coupes(7)
    for i, (x0, x1) in enumerate(zip(c, c[1:])):                 # tôle larmée vissée : le Capillaire passe dessous et tient la bande sans givre
        mat = ('tole_rouillee', .4) if (s, i) in ((1, 2), (-1, 4)) else ('plaque_sol', .35); q = rect(x0+.4, x1-.4, *sorted((s*(Y2+.6), s*Y3))); dalle(T, mat, q, 0 if i in (0, 6) else rg.normal(0, .12), .5, uv=(0, 0))
        T.rivets([(x, s*y, .02) for x, y in ((x0+7, Y2+6), (x1-7, Y3-7))], UZ, 1.6, 'acier', True)
# bouches à clé : chapeau de laiton, carré de manoeuvre ; ce qu'on touche se voit
for x, y, m in ((-150, 322, 'laiton'), (-118, 322, 'laiton_mat'), (405, -326, 'laiton')):
    T.rev([(9.5, -.6), (9.2, .35), (7.2, .4)], (x, y, 0), UZ, 'fonte', 8, False); T.rev([(6.95, -.6), (6.5, .75), (2.6, .85), (2.3, .25)], (x, y, 0), UZ, m, 8, False); T.add('trou', [(x+a*2., y+b*2., .5) for a, b in ((-1,-1), (1,-1), (1,1), (-1,1))], [(0,1,2,3)])
T.fin()

# ================ 6. REGARDS
G = Lot('Regard'); gx0, gx1 = REG                                 # regard à galet : cadre, grille côté entrevoie, trappe pleine côté chaussée
for y0, y1 in ((VOIE-52, VOIE-46), (VOIE+46, VOIE+52)): dalle(G, ('fonte', .3), rect(gx0-4, gx1+4, y0, y1), 0, .5, uv=(0, 0))
for x0, x1 in ((gx0-4, gx0+3), (gx1-3, gx1+4)):
    for y0, y1 in ((VOIE-46, VOIE-7), (VOIE+7, VOIE+46)): dalle(G, ('fonte', .3), rect(x0, x1, y0, y1), 0, .5, uv=(0, 0))
for k in range(12):                                               # deux barreaux manquent : volés pour le fer
    if k in (5, 6): continue
    u = gx0+5.6+k*7.6; trait(G, ('fer_noir', .15), u, u+2.4, VOIE-46.5, VOIE-6.8, -.25, 3.5, False)
dalle(G, ('plaque_sol', .2), rect(gx0+3.6, gx1-3.6, VOIE+7.4, VOIE+45.4), -.1, .5, uv=(0, 0))
for x in (gx0+18, gx1-18): G.rev([(3.6, -.1), (3.2, .6), (2, .5)], (x, VOIE+26, 0), UZ, 'laiton', 8, False); G.add('trou', [(x+a*2.6, VOIE+26+b*2.6, -.05) for a, b in ((-1,-1), (1,-1), (1,1), (-1,1))], [(0,1,2,3)])
# galet porteur : axe, paliers à godet de graisse ; le câble file vers -x sur cette voie
xg = (gx0+gx1)/2; ZA = -19.2; g = tour('Galet', [(1.6,-3.2), (9.6,-3), (7.6,-1.2), (7.6,1.2), (9.6,3), (1.6,3.2)], repere((xg, VOIE, ZA), -UY), 'bronze', 10); r = rotor(g, 6.3)
with pris(r): barre('Axe_galet', (xg, VOIE+12, ZA), (xg, VOIE-20, ZA), 1.6, 'acier_poli', n=6); barre('Vis_sans_fin', (xg, VOIE-15, ZA), (xg, VOIE-10, ZA), 2.4, 'acier', n=6)
for y in (VOIE-22, VOIE+9): G.boite(xg-5, xg+5, y-2, y+2, -29.6, -15.6, ('fonte', .5), '-z')
# pompe à graisse : la vis sans fin (1 pour 12) mène deux roues de laiton qui poussent la graisse sur le câble
W = 6.3/12; F1 = base3((xg-9, VOIE-26, -15.5), UX, -UY); F2, ph = engrener(F1, .8, 12, 16, -.25)
def roue_nue(nom, z, F, w):
    av = set(bpy.data.objects); q = roue(nom, .8, z, 3.4, F, 'laiton', w, trou=1.5, k=2); o = [x for x in set(bpy.data.objects)-av if x.type == 'CURVE'][0]; o.data.bevel_depth = 0; o.data.extrude = 1.7; o.data.fill_mode = 'FRONT'; return q
roue_nue('Roue_menante_12', 12, F1, W); roue_nue('Roue_pompe_16', 16, F2@Matrix.Rotation(ph, 4, 'Z'), -W*12/16)
for F in (F1, F2): c = F.translation; G.cyl(c+V3((0, 9, 0)), c-V3((0, 3, 0)), 1.7, 'acier_poli', 6)
c = F2.translation; G.rev([(5.5, 0), (5.5, 7), (3, 8.5)], c+V3((0, 4, 0)), UY, 'laiton_mat', 8); G.tube(coudes([c+V3((0, 12, 0)), c+V3((0, 14, 0)), c+V3((0, 14, 9)), c+V3((-9, 17, 9))], 2), .8, 'cuivre', 5); G.boite(xg-20, xg+14, VOIE-22, VOIE-17, -29.6, -21, ('fonte', .4), '-z')
# tampon de l'égout : côtes rayonnantes, deux trous de levage
ex, ey = EGOUT; G.rev([(35.5, -2.2), (34.8, -.15), (31, -.1), (30.6, -1)], (ex, ey, 0), UZ, ('fonte', .3), 16, False); G.rev([(30.9, -1.1), (29.4, .05), (25.6, .1), (25, -.6), (7.4, -.6), (6.8, .15), (.1, .2)], (ex, ey, 0), UZ, ('fonte', .1), 16, False)
for k in range(8): a = k*math.pi/4+.2; G.boite(7, 25.4, -1.2, 1.2, -.7, .08, ('fonte', .1), '-z-x+x', Matrix.Translation((ex, ey, 0))@Matrix.Rotation(a, 4, 'Z'))
for a in (.6, .6+math.pi): c, s_ = math.cos(a), math.sin(a); G.add('trou', [(ex+c*u-s_*v, ey+s_*u+c*v, -.52) for u, v in ((19,-1.6), (23.5,-1.6), (23.5,1.6), (19,1.6))], [(0,1,2,3)])
G.fin()

# ================ 7. REPRISES, GEL, PERTES
D = Lot('Reprises'); dalle(D, ('bitume', .8), BITUME, .35, 2.2, 1.9)
a, b, c, d = TOLE; dalle(D, ('tole_rouillee', .2), rect(a, b, c, d), prof(225)+.75, .4, 1.4, (0, .042), uv=(.3, .2)); D.rivets([(x, y, prof(225)+.78+(y+225)*.042) for x in (a+6, (a+b)/2, b-6) for y in (c+5, d-5)], UZ, 1.8, 'acier', True)
D.boite(-13, 13, -2, 2, 0, 1., 'fer_noir', '-z', Matrix.Translation((150, -(AUGE1+5.6), .5)));  D.rivets([(150+u, -(AUGE1+5.6), 1.5) for u in (-10, 10)], UZ, 1.5, 'acier', True)   # crampon d'une bordure déplacée
for i in range(16):                                              # gaillettes tombées des tenders et des porteurs
    y = rg.choice((-1, 1))*rg.choice((rg.uniform(34, 57), rg.uniform(203, 262))); x = rg.uniform(-540, 540); r = rg.uniform(1.2, 2.9); q = rg.uniform(.7, 1.25, 5)*r; t = rg.uniform(0, 6); z = max(relief(x, y), prof(y)-.5 if abs(y) > RAIL1 else -1.2)
    D.add('charbon', [(x+q[k]*math.cos(t+k*1.571), y+q[k]*math.sin(t+k*1.571), z+r*.25*(k % 2)-.4) for k in range(4)]+[(x+.2*r, y, z+q[4]*.9)], [(k, (k+1) % 4, 4) for k in range(4)])
D.fin()
E = Lot('Glace')                                                 # la glace est plate : la cendre en dessine le rivage
def gel(mat, x0, x1, y0, y1, z, z1=None): z1 = z if z1 is None else z1; E.add(mat, [(x0, y0, z), (x1, y0, z), (x1, y1, z1), (x0, y1, z1)], [(0,1,2,3)], [(x0*.01, y0*.01), (x1*.01, y0*.01), (x1*.01, y1*.01), (x0*.01, y1*.01)])
BLANC = ('zinc', .2)
for x0, x1, y, dz, m in ((-560, -330, 243, 1.1, BLANC), (-250, 40, 243, 1.2, 'verre'), (250, 520, 243, 1., BLANC), (-180, 120, -243, 1.2, BLANC), (330, 560, -243, 1., 'verre'), (-520, -330, 14, 1.1, BLANC), (-120, 90, -14, 1., BLANC), (240, 470, 14, 1.1, 'verre')): gel(m, x0, x1, y-8, y+8, prof(y)-2.75+dz)
gel(BLANC, 318, 352, 203, 226, -1.5, -1.9); gel('verre', -62, -18, -58, -34, -1.2)
for s, x0, x1 in ((1, -406, -30), (-1, 4, 228), (-1, 290, 467)): gel(BLANC, x0, x1, *sorted((s*AUGE0, s*AUGE1)), -23.5)
E.fin()

vapeur((EGOUT[0]+21, 0, .5), (0, 0, 1), .35, .16, .5, 'vapeur', .12); vapeur((xg-14, VOIE-26, -1), (0, 0, 1), .3, .14, .4, 'vapeur', .07); vapeur((-86, 456, .5), (0, -.3, 1), .4, .12, .7, 'vapeur', .1)
S = [(-480,-30), (480,-30), (480,0), (AUGE1,.3), (AUGE1-1,-4.2), (AUGE0-6,-4.2), (RAIL1+10,-.4), (-RAIL1-10,-.4), (-AUGE0+6,-4.2), (-AUGE1+1,-4.2), (-AUGE1,.3), (-480,0)]; n = len(S)   # sol porteur : un seul solide, sans joint entre tronçons
collision(maillage('COL', [(x, y, z) for x in (-X, X) for y, z in S], [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)]+[tuple(range(n-1, -1, -1)), tuple(range(n, 2*n))], 'trou'), True)
exporter(dict(titre='Rue à tramway, tronçon de 12 m', resume='Deux voies à fente de câble, pavés de basalte, cendre damée et caniveau à menuaille', fiche='docs/ville/transports/rues-et-regles-de-circulation.md'), taille=(1200, 960, 30), ao_dist=70)
