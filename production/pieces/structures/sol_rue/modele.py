"""Rue de 6 m, tronçon répétable de 12 m (VIL-TRANS-RUE-01, -02, -03).
De y = -300 (mur tiède) à y = +300 : bordure qui porte le Capillaire, couloir des « à 4 » (70 cm, liseré de 4), auge à menuaille, chaussée de cendre et de pavés, rigole de rive.
Raccord : le plan pose tous les tronçons d'une rue dans le même sens ; la coupe en x = -600 est donc la coupe en x = +600 (bruit périodique de 12 m, rien ne change au bord).
Le couloir est côté -Y : dans les venelles et sur le quai cette rive passe sous les façades, seul le milieu reste vu."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import Lot; from export import exporter
demarrer('sol_rue', 'structure')
X = 600.; rg = np.random.default_rng(4)                          # 4 bar : le droit du couloir
MUR, TOLE, LIS, A0, A1, CH = -282., -212., -208., -196., -176., -164.   # bordure du mur, fin du couloir, liseré, auge, chaussée
CRETE, RIG = 70., 266.
ORN = (-112., -8., 128., 232.)                                   # quatre ornières : deux files de roues
NID = (-318., 92.); REGARD = (318., 28.); FOSSE = (112., 232.)   # nid-de-poule sur conduite percée, tampon, trappe à claire-voie du couloir

def per(x, y, f, s, o=3):
    """bruit périodique en x (12 m) : on l'enroule sur un cercle"""
    a = 2*math.pi*(x+X)/(2*X); R = 2*X/(2*math.pi)*f; return float(fbm(np.array([[R*math.cos(a), R*math.sin(a), y*f+s]]), o, 5)[0])
def plat(y):
    """bombement de 1,5 % vers l'auge et vers la rigole"""
    if y <= RIG: return -.2-.015*abs(y-CRETE)
    return float(np.interp(y, [RIG, 279, 290, 300], [-3.14, -4.6, -3.4, -2.6]))
def relief(x, y):
    """cendre : bombement, grandes ondes, quatre traces de roues qui serpentent et se comblent par endroits (jamais deux lignes nettes)"""
    z = plat(y)+per(x, y, .011, 1.3, 3)*1.3
    for k, o in enumerate(ORN):
        d = y-voie(k, x); pr = max(0., min(1.6, .55+2.6*per(x, k*31., .0065, 2.+k, 2)))
        z += -pr*math.exp(-(d/10.)**2)+.25*pr*math.exp(-((abs(d)-17)/6.)**2)
    q = math.hypot(x-NID[0], (y-NID[1])*1.35)
    if q < 75: z -= 1.3*(1-(q/75)**2)**2
    if y <= CH+.1: z = plat(CH)
    return z
def voie(k, x): return ORN[k]+17*per(x, k*50., .0048, 7.+k, 2)

# ---------------- outils
def ext(L, mat, sec, xs):
    """relief continu le long de X : section [(y, z)] à y croissant, vue de dessus"""
    xs = list(xs); m = len(sec); V = [(x, y, z) for x in xs for y, z in sec]; U = [(x*.01, (y-z)*.01) for x, y, z in V]
    L.add(mat, V, [(i*m+j, i*m+m+j, i*m+m+j+1, i*m+j+1) for i in range(len(xs)-1) for j in range(m-1)], U)
def dalle(L, mat, P, z, ch=.8, bas=1.6, pente=(0, 0), uv=None):
    """dalle posée : contour P (sens direct), dessus à z, bord cassé de ch"""
    P = np.array(P, float); c = P.mean(0); n = len(P); d = P-c; l = np.linalg.norm(d, axis=1)[:, None]; Q = c+d*(1-ch*1.35/l); u0 = rg.uniform(0, 2, 2) if uv is None else uv; h = lambda p: z+(p[0]-c[0])*pente[0]+(p[1]-c[1])*pente[1]
    V = [(*p, h(p)-bas) for p in P]+[(*q, h(q)) for q in Q]; L.add(mat, V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n, 2*n))], [(v[0]*.01+u0[0], v[1]*.01+u0[1]) for v in V])
def rect(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def trait(L, mat, x0, x1, y0, y1, z, h, dirx=True):
    """barreau : dessus et deux flancs"""
    V = [(x, y, k) for x, y in rect(x0, x1, y0, y1) for k in (z-h, z)]; f = [(1, 3, 5, 7)]+([(0, 2, 3, 1), (4, 6, 7, 5)] if dirx else [(2, 4, 5, 3), (6, 0, 1, 7)]); L.add(mat, V, f)
def vis_sol(L, pts, r=1.5, mat='acier'):
    """têtes fendues (K-M05) : pointe de 4 triangles et la fente en trait noir"""
    L.rivets([(x, y, z) for x, y, z in pts], UZ, r, mat, True)
    for x, y, z in pts:
        a = rg.uniform(0, math.pi); c, s = math.cos(a)*r*.75, math.sin(a)*r*.75; w = .22
        L.add('trou', [(x+c-s*w, y+s+c*w, z+r*.7), (x-c-s*w, y-s+c*w, z+r*.7), (x-c+s*w, y-s-c*w, z+r*.7), (x+c+s*w, y+s-c*w, z+r*.7)], [(0, 1, 2, 3)])

# ================ 1. CENDRE DAMÉE : deux files d'ornières gelées, bombement, nid-de-poule
C = Lot('Cendre'); xs = np.linspace(-X, X, 13)
ys = [CH, -138]
for o in ORN: ys += [o-13, o, o+13]
ys += [-60, 62, 184, 205, RIG, 279, 290, 300]; ys = sorted(set(ys))
ys = [y for i, y in enumerate(ys) if i == 0 or y-ys[i-1] > 6 or y > RIG]
ZG = np.array([[relief(x, y) for y in ys] for x in xs])
def zsol(x, y):
    """cote de la cendre maillée (et non de la fonction) : un pavé posé dessus n'est jamais percé par une facette"""
    i = min(max(int(np.searchsorted(xs, x))-1, 0), len(xs)-2); j = min(max(int(np.searchsorted(ys, y))-1, 0), len(ys)-2)
    u = (x-xs[i])/(xs[i+1]-xs[i]); v = (y-ys[j])/(ys[j+1]-ys[j]); a, b, c, d = ZG[i, j], ZG[i+1, j], ZG[i+1, j+1], ZG[i, j+1]
    return float(max(a+(b-a)*u+(c-b)*v if v <= u else a+(c-d)*u+(d-a)*v, a+(b-a)*u+(d-a)*v if u+v <= 1 else c+(d-c)*(1-u)+(b-c)*(1-v)))
V = [(x, y, ZG[i, j]) for i, x in enumerate(xs) for j, y in enumerate(ys)]; m = len(ys)
for j in range(m-1):
    ym = (ys[j]+ys[j+1])/2; su = .6 if ym > RIG-20 or ym < CH+25 else .3
    C.add(('cendre', su), V, [(i*m+j, i*m+m+j, i*m+m+j+1, i*m+j+1) for i in range(len(xs)-1)], [(x*.01, y*.01) for x, y, z in V])
C.fin()

# ================ 2. PAVÉS DE BASALTE à six pans, 250 entre plats : ce qui reste du pavage, par nappes
P = Lot('Pave'); PU = Lot('Pave_use'); R = 13.87-.55; W = 12.25
HEX = [(0, -R), (W, -R/2), (W, R/2), (0, R), (-W, R/2), (-W, -R/2)]
REPRISE = (-108., 4., 154., 240.)                                # tranchée refermée : pavés plus noirs, plus serrés
TROUS = [(REGARD[0], REGARD[1], 40)]
def pose(L, x, y, mat, bombe, dz, t, uv0, jit):
    S = [(a+jit[i][0], b+jit[i][1]) for i, (a, b) in enumerate(HEX)]
    z0 = zsol(x, y)+dz; h = lambda a, b: z0+a*t[0]+b*t[1]; uv = lambda a, b: (uv0[0]+a*.011, uv0[1]+b*.011)
    V = [(x+a, y+b, max(h(a, b), zsol(x+a, y+b)-(.9 if dz < 0 else .2))) for a, b in S]
    if bombe: L.add(mat, V+[(x, y, max(v[2] for v in V)+1.1)], [(i, (i+1) % 6, 6) for i in range(6)], [uv(a, b) for a, b in S]+[uv(0, 0)])
    else: L.add(mat, V, [(0, 1, 2, 3), (0, 3, 4, 5)], [uv(a, b) for a, b in S])
nrow = int((RIG-4-(CH+15))/(1.5*R+1.))
for j in range(nrow+1):
    y = CH+15+j*(1.5*R+1.); pair = j % 2 == 0
    for k in range(48):
        x = -X+25*k+(0 if pair else 12.5)
        neuf = REPRISE[0] < x < REPRISE[1] and REPRISE[2] < y < REPRISE[3]
        # plaques où la cendre a tout repris (périodiques) ; aux rives le bord s'effrange
        masque = per(x, y*1.3, .0062, 11.4, 3)+.5*per(x, y, .028, 3.3, 2)
        rive = max(0., (CH+70-y)/70, (y-(RIG-75))/75)
        if not neuf and masque < -.11+.34*rive: continue
        if any(math.hypot(x-a, y-b) < r for a, b, r in TROUS): continue
        if not neuf and rg.random() < .025: continue              # pavé arraché
        jit = rg.normal(0, .3, (6, 2)); uv0 = rg.uniform(0, 3, 2); t = rg.normal(0, .034, 2)
        d_orn = min(abs(y-voie(q, x)) for q in range(4)); use = d_orn < 15
        teinte = per(x, y*1.6, .0045, 21.7, 2)+rg.normal(0, .07)
        if neuf: mat = ('bitume', 0.)
        elif use: mat = ('bitume', .15)
        elif teinte < -.12: mat = ('bitume', .1)
        elif teinte < .09: mat = ('bitume', .45)
        elif rg.random() < .86: mat = ('bitume', .65)
        else: mat = ('beton', .8)                                 # réemploi clair, par poignées
        dz = .34+rg.normal(0, .18)-(1.35 if not neuf and masque < -.05+.34*rive else 0)   # au bord des plaques la cendre les avale
        L = PU if use else P
        if k == 0 and pair:                                      # demi-pavé aux deux bouts : le même des deux côtés du raccord
            for s_, xx in ((1, -X), (-1, X)):
                S = [(0, -R), (s_*W, -R/2), (s_*W, R/2), (0, R)]; S = S if s_ > 0 else S[::-1]
                L.add(mat, [(xx+a, y+b, zsol(xx, y)+.42) for a, b in S], [(0, 1, 2, 3)], [((xx+a)*.011, (y+b)*.011) for a, b in S])
            continue
        pose(L, x, y, mat, not use and not neuf and rg.random() < .07, dz, t, uv0, jit)
# deux pavés descellés, posés de travers
for x, y, a in ((-196., -122., .5), (452., 190., 1.9)):
    M = Matrix.Translation((x, y, zsol(x, y)+1.4))@Matrix.Rotation(a, 4, 'Z')@Matrix.Rotation(.09, 4, 'X')
    P.prisme([(p*.95, q*.95) for p, q in HEX], 3., ('bitume', .2), T=M@Matrix.Translation((0, 0, -2.4)))
P.fin()
for o_ in PU.fin(): o_['huile'] = .3                             # le bandage des roues lustre le basalte

# ================ 3. RIGOLE DE RIVE : un rang de pavés en creux contre l'autre mur
RG = Lot('Rigole')
c = [-X]
while c[-1] < X-60: c.append(c[-1]+rg.uniform(38, 56))
c[-1] = X
for i, (a, b) in enumerate(zip(c, c[1:])):
    fin_ = i in (0, len(c)-2); z = -3.9 if fin_ else -3.9+rg.normal(0, .25)
    dalle(RG, ('beton', .65 if i % 3 else .4), rect(a+.6, b-.6, 270, 289), z, 1.2, 2.2, (0, 0) if fin_ else (rg.normal(0, .004), rg.normal(0, .02)))
ext(RG, ('zinc', .5), [(276, -3.75), (281, -3.7)], (-X, -470)); ext(RG, ('zinc', .5), [(276, -3.75), (281, -3.7)], (300, X))   # filet de glace
RG.fin()

# ================ 4. AUGE À MENUAILLE : fonte 200 x 350, bordures boulonnées, grilles, ponts de tôle
A = Lot('Auge'); zc = plat(CH)
ext(A, ('fonte', .45), [(A0, .5), (A0+.6, -.4), (A0+1, -25), (A0+4, -28), (A1-4, -28), (A1-1, -25), (A1-.6, -.4), (A1, .5)], (-X, X))
ext(A, ('acier_poli', .2), [(A0+8, -28.05), (A0+10, -27.7), (A0+12, -28.05)], (-X, X))                  # sillon des rats
for y0, y1, haut in ((LIS+.1, A0+.1, 1.0), (A1-.1, CH, .9)):     # deux bordures : éléments de 150 boulonnés bout à bout
    cote = y1 == CH
    for i in range(8):
        x0, x1 = -X+150*i+.4, -X+150*i+149.6; bord = i in (0, 7); d = 0 if bord else rg.normal(0, .2); g = 1.6 if (cote and i == 5) else 0
        ext(A, ('fonte', .25 if i % 3 else .5), [(y0+g, -3), (y0+g, haut-.5+d), (y0+1+g, haut+d), (y1-1.2+g, haut+d), (y1+g, haut-1.2+d), (y1+g, zc-2 if cote else -3)], (x0, x1))
        vis_sol(A, [(x, (y0+y1)/2+g, haut+d-.1) for x in (x0+8, x1-8)], 1.6, 'fer_noir')
    ext(A, ('trou', 1.), [(y0, -3), (y1, -3)], (-X, X))       # fond sombre des joints
def grille(x0, lg=60., tord=None, manque=()):
    for y in (A0-.3, A1-2.1): trait(A, ('fer_noir', .25), x0, x0+lg, y, y+2.4, .45, 2.6)
    n = int(lg/8.5)
    for k in range(n):
        if k in manque: continue
        u = x0+1.4+k*(lg-2.4)/(n-.5); q = 0 if tord != k else 2.6
        trait(A, ('fer_noir', .25), u+q, u+3.2+q, A0+2, A1-2, .15-q*.6, 2.4, False)
for x0, lg, kw in ((-574, 60, {}), (-440, 75, dict(tord=4)), (-112, 45, {}), (40, 90, dict(manque=(6, 7))), (356, 60, dict(tord=3)), (528, 50, {})):
    grille(x0, lg, **kw)
def pont(x0, x1, mat):
    """tôle larmée qui franchit l'auge devant une porte, bouts rabattus sur les bordures"""
    sec = [(LIS+1, .9), (LIS+2.4, 1.7), (CH-2.4, 1.6), (CH-1, .8)]; ext(A, mat, sec, (x0, x1))
    for x, n in ((x0, -1), (x1, 1)): V = [(x, y, z) for y, z in sec]+[(x, y, z-.9) for y, z in reversed(sec)]; A.add(mat, V, [tuple(range(8)) if n < 0 else tuple(range(7, -1, -1))])
    vis_sol(A, [(x, y, 1.55) for x in (x0+6, x1-6) for y in (LIS+5, CH-5)], 1.7)
pont(-222, -122, ('plaque_sol', .15)); pont(432, 500, ('tole_rouillee', .3))
# eau de fonte prise en glace, bouchon de limaille
for x0, x1, y0, y1 in ((-512, -446, A0+.5, A1-.5), (-60, 36, A0+.5, A1-.5), (150, 262, A0+.5, A1-.5)):
    A.add(('zinc', .35), [(x, y, -23) for x, y in ((x0, (y0+y1)/2), (x0+14, y0), (x1-20, y0), (x1, (y0+y1)/2), (x1-9, y1), (x0+22, y1))], [tuple(range(6))])
A.add(('acier', .5), [(-365, A0+1, -27), (-338, A0+1, -27), (-333, A1-1, -27), (-371, A1-1, -27), (-352, (A0+A1)/2, -13)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
for i in range(22):                                              # copeaux que les rats n'ont pas encore ramassés
    x = rg.uniform(-575, 575); y = rg.uniform(A0+4, A1-4) if i < 9 else rg.uniform(CH+3, CH+40); z = -27.4 if i < 9 else zsol(x, y)+.05; a = rg.uniform(0, 6.3); l = rg.uniform(1.5, 4)
    A.add(rg.choice(['acier_poli', 'laiton_mat', 'acier']), [(x+l*math.cos(a), y+l*math.sin(a), z), (x+.6*math.cos(a+1.6), y+.6*math.sin(a+1.6), z+.5), (x-l*math.cos(a), y-l*math.sin(a), z), (x+.6*math.cos(a-1.6), y+.6*math.sin(a-1.6), z)], [(0, 1, 2, 3)])
A.fin()

# ================ 5. COULOIR DES « À 4 » : bordure du mur, tôle striée vissée sur le Capillaire, liseré émaillé
K = Lot('Couloir')
# bordure du mur, fonte, avec les bouches d'entretien de la conduite
c = [-X, -446, -300, -153, 0, 148, 301, 452, X]
for i, (a, b) in enumerate(zip(c, c[1:])):
    fin_ = i in (0, len(c)-2); d = 0 if fin_ else rg.normal(0, .2)
    dalle(K, ('fonte', .65 if i % 2 else .4), rect(a+.5, b-.5, -300, MUR-.6), 1.1+d, .9, 3.5, uv=(0, 0))
    vis_sol(K, [(x, -291, 1.0+d) for x in (a+9, b-9)], 1.7, 'fer_noir')
# plaques : longueurs inégales, une rouillée posée en reprise, une neuve
CUTS = [-X, -488, -372, -241, -112, 0, FOSSE[0], FOSSE[1], 352, 396, 494, X]
MATS = [('plaque_sol', .2), ('plaque_sol', .45), ('plaque_sol', .1), ('tole_rouillee', .25), ('plaque_sol', .35), ('plaque_sol', .15), None, ('plaque_sol', .3), ('acier', .5), ('plaque_sol', .55), ('plaque_sol', .2)]
for i, (a, b) in enumerate(zip(CUTS, CUTS[1:])):
    if MATS[i] is None: continue
    fin_ = i in (0, len(CUTS)-2); d = 0 if fin_ else rg.normal(0, .18); tilt = (0, 0) if fin_ else (rg.normal(0, .0025), rg.normal(0, .004))
    if i == 4: tilt = (.011, .006); d = .7                       # une plaque qui bascule sous le pas
    dalle(K, MATS[i], rect(a+.7, b-.7, MUR-1, TOLE+.4), .35+d, .6, 2.2, tilt, uv=(0, 0) if fin_ else None)
    zz = lambda x, y: .35+d+(x-(a+b)/2)*tilt[0]+(y-(MUR+TOLE)/2)*tilt[1]
    vis_sol(K, [(x, y, zz(x, y)-.15) for x, y in (((a+7, MUR+7), (b-7, TOLE-7)) if i % 2 else ((a+7, TOLE-7), (b-7, MUR+7), (b-7, TOLE-7)))], 1.6)
    if i in (1, 7):                                           # poignée de levage en laiton : ce qu'on entretient
        xm = (a+b)/2
        K.rev([(6.4, -.2), (5.9, .55), (4.3, .6)], (xm, -247, zz(xm, -247)), UZ, 'laiton', 8, False)
        K.boite(xm-4, xm+4, -248, -246, zz(xm, -247)-.2, zz(xm, -247)+.5, 'laiton'); K.add('trou', [(xm+u*4.3, -247+v*4.3, zz(xm, -247)+.06) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)])
for x0, x1 in ((-X, FOSSE[0]+1), (FOSSE[1]-1, X)): ext(K, ('trou', 1.), [(-299.5, -2.), (LIS+1.5, -2.)], (x0, x1))
# trois rangs de pas : la tôle est polie là où les files posent leurs semelles, dans les deux sens
for y, x0, l in [(-262, -570, 62), (-262, -350, 48), (-262, -96, 70), (-262, 282, 40), (-262, 510, 66), (-231, -470, 54), (-231, -214, 66), (-231, -20, 44), (-231, 250, 74), (-231, 406, 50)]:
    for k in range(int(l//22)+1):
        x = x0+k*23+rg.uniform(-3, 3); yy = y+rg.uniform(-5, 5); zz = .93 if x < FOSSE[0]-12 or x > FOSSE[1]+12 else None
        if zz is None: continue
        for v, da in ((-2.2, 0), (2.6, .5)):
            K.add(('acier_poli', .25), [(x-6, yy+v, zz), (x+1+da, yy+v-.5, zz), (x+6, yy+v+.3, zz), (x+1, yy+v+.7, zz)], [(0, 1, 2, 3)])
# liseré émaillé de 4 cm, éclaté par endroits : la fonte reparaît
x = -X
for i, l in enumerate([116, 104, 120, 9, 88, 131, 6, 110, 94, 14, 122, 120, 166]):
    x1 = min(x+l, X)
    if i not in (3, 6, 9): ext(K, ('email_blanc', .2 if i % 4 else .55), [(TOLE, -2.4), (TOLE+.6, 1.05), (LIS-.2, 1.05), (LIS+.5, -2.4)], (x+.5, x1-.5))
    else: ext(K, ('fonte', .5), [(TOLE, -2.4), (TOLE+.6, .5), (LIS-.2, .5), (LIS+.5, -2.4)], (x, x1))
    x = x1
K.fin()

# ================ 6. TRAPPE À CLAIRE-VOIE : le Capillaire, sa purge, la veilleuse
F = Lot('Fosse'); a, b = FOSSE; y0, y1 = MUR+.5, TOLE-.5
pts = rect(a, b, y0, y1); F.add(('brique_vernissee', .5), [(x, y, z) for x, y in pts for z in (-28., -.5)], [(2*i, 2*i+1, (2*i+3) % 8, (2*i+2) % 8) for i in range(4)]+[(0, 2, 4, 6)], [((x+y)*.01, z*.01) for x, y in pts for z in (-28., -.5)])
F.cyl((a, -262, -18), (b, -262, -18), 10.5, ('laine_laitier', .35), 10, False)                      # Capillaire 4 bar calorifugé
for x in (a+14, a+52, b-18): F.cyl((x, -262, -18), (x+3, -262, -18), 11.4, 'laiton_mat', 10, False)
F.cyl((a, -231, -23), (b, -231, -23), 2.8, 'cuivre', 6, False)                                      # retour de condensat, nu
F.cyl((a+68, -262, -9), (a+68, -240, -9), 2.4, 'cuivre', 6); F.cyl((a+68, -240, -9), (a+68, -240, -23), 2.4, 'cuivre', 6, False)     # prise de purge
F.rev([(4.6, -3), (5.2, 0), (4.6, 3), (2, 4)], (a+68, -240, -12), UZ, 'laiton', 8)
F.cyl((a+68, -240, -8), (a+68, -240, -3.6), 1., 'acier_poli', 6, False)
ring = [(a+68+8*math.cos(t), -240+8*math.sin(t), -3.6) for t in np.linspace(0, 2*math.pi, 11)[:-1]]
F.tube(ring, 1.1, ('peinture_rouge', .2), 4, True)
for t in (0, math.pi/2, math.pi, 3*math.pi/2): F.barreau((a+68, -240, -3.6), (a+68+8*math.cos(t), -240+8*math.sin(t), -3.6), 1.4, .9, ('peinture_rouge', .2), bouts=False)
F.rev([(3.4, 0), (3.4, 2.5), (1.4, 3.6)], (a+22, -224, -28.), UZ, 'laiton_mat', 6); F.rev([(1.8, 0), (1.6, 3.6), (.2, 6.5)], (a+22, -224, -24.5), UZ, ('lueur', 1.), 5)
for x, yy, w, l_ in ((a, y0, 5, 0), (b, y0, 5, 0)):                                                  # cadre et barreaux
    dalle(F, ('fonte', .15), rect(x-2, x+3, y0, y1) if x == a else rect(x-3, x+2, y0, y1), 1.0, .5, 2.4, uv=(0, 0))
for yy in (y0+2.5, y1-2.5): trait(F, ('fer_noir', .15), a+2, b-2, yy-2.5, yy+2.5, .9, 2.4)
for k in range(12):
    if k == 8: continue                                          # un barreau manque : parti à la ferraille
    u = a+8+k*9.2; trait(F, ('fer_noir', .15), u, u+2.6, y0+4.5, y1-4.5, .55, 2.6, False)
vis_sol(F, [(x, y, 1.0) for x in (a+.5, b-.5) for y in (y0+5, y1-5)], 1.8, 'laiton')
F.fin()
lampe((a+24, -228, -17), 14., (1., .58, .24), 2.2)
vapeur((a+68, -240, -5), (0, .25, 1), .5, .12, .55, 'vapeur', .25)
ancre('interaction', (a+68, -240, 2), (0, 0, 1), action='purger')

# ================ 7. TAMPON, REPRISE, NID-DE-POULE, CHUTES
G = Lot('Tampon'); ex, ey = REGARD; zt = plat(ey)+.9
G.rev([(36, -3), (35, .1), (31, .25), (30.4, -.8)], (ex, ey, zt), UZ, ('fonte', .7), 12, False)
G.rev([(30.6, -.9), (29, .2), (7.6, -.3), (.1, .4)], (ex, ey, zt), UZ, ('fonte', .55), 12, False)
for k in range(8): G.boite(7.2, 25.4, -1.3, 1.3, -.6, .3, ('fonte', .1), '-z-x+x', Matrix.Translation((ex, ey, zt))@Matrix.Rotation(k*math.pi/4+.17, 4, 'Z'))
for ang in (.55, .55+math.pi): G.boite(19, 23.8, -1.7, 1.7, -.8, .12, 'trou', '-z', Matrix.Translation((ex, ey, zt))@Matrix.Rotation(ang, 4, 'Z'))
# affaissement sans forme : quelques éclats de pavé dans la cendre, là où la conduite suinte dessous
nx, ny = NID
for i in range(9):
    t = rg.uniform(0, 6.3); d = rg.uniform(4, 62); x, y = nx+d*math.cos(t), ny+d*math.sin(t)*.7; z = zsol(x, y); q = rg.uniform(3, 8, 4); w = rg.uniform(0, 3)
    G.add(('bitume', .45), [(x+q[k]*math.cos(w+k*2.1), y+q[k]*math.sin(w+k*2.1), z-.2) for k in range(3)]+[(x, y, z+q[3]*.3+.4)], [(0, 1, 3), (1, 2, 3), (2, 0, 3)])
# traces des semelles de fer : deux files de gabarits à contresens ; chaque pas laisse le talon et la pointe à crampons
for y0, x0, sens in ((-62., -560., 1), (184., -545., -1)):
    k = 0; x = x0
    while x < 565:
        yy = y0+14*math.sin(2*math.pi*x/600)+(8 if k % 2 else -8)
        if math.hypot(x-NID[0], yy-NID[1]) > 60 and math.hypot(x-REGARD[0], yy-REGARD[1]) > 45 and not (abs(x) > 250 and y0 > 0 and x < 330) and rg.random() < .7:
            for u0, u1, w in ((-8, -2.5, 4.6), (1., 9, 5.4)):        # talon, pointe
                q = [(u0, -w), (u1, -w*.8), (u1, w*.8), (u0, w)]; V = [(x+sens*u, yy+sens*v, zsol(x+sens*u, yy+sens*v)+.66) for u, v in q]
                G.add(('cendre', 1.), V, [(0, 1, 2, 3)])
        x += rg.uniform(27, 33); k += 1
for i in range(13):                                              # gaillettes tombées des porteurs, surtout dans les ornières
    o = ORN[rg.integers(4)]; x = rg.uniform(-560, 560); y = o+rg.uniform(-35, 35); r = rg.uniform(1.2, 2.6); q = rg.uniform(.7, 1.3, 5)*r; t = rg.uniform(0, 6); z = zsol(x, y)+.5
    G.add('charbon', [(x+q[k]*math.cos(t+k*1.571), y+q[k]*math.sin(t+k*1.571), z+r*.3*(k % 2)-.3) for k in range(4)]+[(x+.3*r, y, z+q[4]*.95)], [(k, (k+1) % 4, 4) for k in range(4)])
# un boulon perdu, un écrou, une clavette
for x, y, mm in ((74, -88, 'acier'), (-402, -36, 'laiton_mat')):
    z = zsol(x, y)+.5; G.cyl((x, y, z+.9), (x+7, y+3, z+1.0), 1.1, mm, 6); G.cyl((x, y, z+.9), (x-1.8, y-.8, z+.9), 2.3, mm, 6)
G.fin()
vapeur((nx+8, ny+2, zsol(nx, ny)+3), (0, 0, 1), .45, .2, .45, 'vapeur', .15)
vapeur((ex+20, ey+13, zt), (0, 0, 1), .2, .1, .35, 'vapeur', .1)

# ================ 8. MARQUES ET PLAQUES
T = Lot('Marques')
T.boite(-206-30, -206+30, -270, -224, -.8, 1.3, ('fonte', .2), '-z')
vis_sol(T, [(x, y, 1.2) for x in (-231, -181) for y in (-266, -228)], 1.6, 'laiton')
T.fin()
panneau('prop_capillaire', (-206, -247, 1.4), UZ, 34, UY)
for x, y, s in ((66, -247, '4'),):                               # un seul chiffre par tronçon, à demi effacé par les semelles
    t = texte(s, Matrix.Translation((x, y, 1.0)), 30, 'email_blanc', 0); t.data.resolution_u = 1; t.data.fill_mode = 'FRONT'; t['suie'] = .8
t = texte('4-B', Matrix.Translation((ex, ey-16, zt+.62)), 7, 'encre', 0); t.data.resolution_u = 1; t.data.fill_mode = 'FRONT'

# ================ 9. SOL PORTEUR : un seul solide, sans joint entre tronçons
S = [(-300, -28.5), (300, -28.5), (300, plat(300)), (279, -4.0), (RIG, plat(RIG)), (CRETE, plat(CRETE)), (CH, plat(CH)+.3), (A1, .8), (LIS, .8), (MUR, .5), (-300, .8)]; n = len(S)
collision(maillage('COL', [(x, y, z) for x in (-X, X) for y, z in S], [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)]+[tuple(range(n-1, -1, -1)), tuple(range(n, 2*n))], 'trou'), True)
exporter(dict(titre='Rue de 6 m, tronçon de 12 m', resume='Cendre damée et pavés de basalte usés, couloir des « à 4 » sur le Capillaire, liseré émaillé, auge à menuaille', fiche='docs/ville/transports/rues-et-regles-de-circulation.md'), taille=(1200, 600, 30), ao_dist=60, tolerer=('Texte',))
