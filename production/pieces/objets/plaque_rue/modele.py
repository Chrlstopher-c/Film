# Plaque de rue émaillée (VIL-ARCHI-SIGN-01) sur sa platine de fonte, essuyée en rond.
# Organes : platine à quatre oreilles de scellement (vis sur rondelles de plomb, la quatrième remplacée), jonc qui tient la
# tôle émaillée, larmier contre l'eau des conduites, éclisse coudée frappée « 91 » sur l'oreille fendue. La suie couvre tout ;
# un passant à trois doigts a tourné la paume dessus pour lire. Le nom est dessiné par le jeu (panneau).
# Repère : dos en y = 0, le mur est derrière ; z = 0 au bas des oreilles.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('plaque_rue', 'objet')

def suie(o, s, h=0.0):
    o['suie'] = s; o['huile'] = h; return o
def P(x, z, y): return V3((x, y, z))
def face(nom, pts, y, mat, s=.3, mord=0.0):             # feuille vue de la rue ; pts (x, z) en sens direct ; mord : le premier point plonge dans le support
    return suie(maillage(nom, [P(x, z, y+(mord if i == 0 else 0)) for i, (x, z) in enumerate(pts)], [tuple(range(len(pts)))], mat, lisse=20), s)
def bande(nom, A, B, y, mat, s=.3, mord=0.0):           # ruban entre deux bords (x, z) de même compte ; mord : sa pointe plonge dans le support
    n = len(A); V = [P(x, z, y) for x, z in A] + [P(x, z, y+(mord if i == n-1 else 0)) for i, (x, z) in enumerate(B)]
    return suie(maillage(nom, V, [(i, n+i, n+i+1, i+1) for i in range(n-1)], mat, lisse=20), s)
def extrude(nom, C, y0, y1, ch, mat, s=.3):             # tôle découpée sans dos : face, chanfrein, chant
    n = len(C); c = np.array(C, float)
    d = np.roll(c, -1, 0)-c; d /= np.linalg.norm(d, axis=1)[:, None]; nd = np.c_[-d[:, 1], d[:, 0]]     # normales rentrantes
    m = nd+np.roll(nd, 1, 0); m /= (1+(nd*np.roll(nd, 1, 0)).sum(1))[:, None]; ci = c+m*ch
    V = [P(x, z, y0) for x, z in c] + [P(x, z, y1+ch) for x, z in c] + [P(x, z, y1) for x, z in ci]
    F = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)] + [(n+i, n+(i+1) % n, 2*n+(i+1) % n, 2*n+i) for i in range(n)]
    F.append(tuple(range(2*n, 3*n)))
    return suie(maillage(nom, V, F, mat, lisse=25), s)
def tete(nom, x, z, y, r0, r1, h, n, mat, a=0.0, s=.3):   # tronc de prisme coiffé, sans dos : y = assise, h = saillie
    V = [P(x+q*math.cos(a+2*math.pi*i/n), z+q*math.sin(a+2*math.pi*i/n), yy) for q, yy in ((r0, y), (r1, y-h)) for i in range(n)]
    return suie(maillage(nom, V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n, 2*n))], mat, lisse=35), s)
def vis_fendue(x, z, y, r, mat='acier', a=0.0, s=.3):   # tête ronde K-M05, fente
    tete('Vis', x, z, y+.25, r, r*.8, .25+r*.55, 6, mat, a, s)
    d = V3((math.cos(a), 0, math.sin(a))); e = V3((-d.z, 0, d.x)); c = P(x, z, y-r*.55-.015)
    maillage('Fente', [c+d*(k*r*.8)+e*(l*r*.17)+V3((0, .035 if l < 0 else 0, 0)) for k, l in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], 'trou')
def rondelle(x, z, y, r):                                # plomb écrasé sous la tête
    tete('Plomb', x, z, y+.12, r, r*.82, .46, 7, 'zinc', (x+z) % 1.7, .55)

# ================= 1. PLATINE de fonte : quatre oreilles de scellement, fronton bas
contour = [(-30, 1.5), (-28.5, 0), (-24.5, 0), (-22.5, 2.3), (22.5, 2.3), (24.5, 0), (28.5, 0), (30, 1.5), (30, 6), (28.6, 8),
           (28.6, 31), (30, 33), (30, 37.5), (28, 39), (23.5, 37.6), (10, 37.6), (6, 40), (-6, 40), (-10, 37.6),
           (-23.5, 37.6), (-28, 39), (-30, 37.5), (-30, 33), (-28.6, 31), (-28.6, 8), (-30, 6)]
extrude('Platine', contour, 0.0, -1.2, .35, 'fonte', .55)

# ================= 2. TÔLE émaillée et son jonc
X, Z0, Z1 = 26.6, 4.6, 35.2; YE = -1.7
jonc = [(-X+1.4, Z0), (X-1.4, Z0), (X, Z0+1.4), (X, Z1-1.4), (X-1.4, Z1), (-X+1.4, Z1), (-X, Z1-1.4), (-X, Z0+1.4)]
suie(balayage('Jonc', [P(x, z, -1.15) for x, z in jonc], [(-.95, 0), (-.4, 1.1), (.4, 1.1), (.95, 0)], 'fer_noir', haut=-UY, ferme=True), .45)

# ================= 3. LA SUIE, et le rond qu'une paume y a tourné
CX, CZ, R = -2.2, 20.4, 14.2
def pc(a, r): return (CX+r*math.cos(a), CZ+r*math.sin(a))
def bord(a):                                             # distance du centre du rond au jonc, dans la direction a
    c, s = math.cos(a), math.sin(a)
    return min((((X-.2) if c > 0 else (X-.2))*(1 if c > 0 else -1)-CX)/c if abs(c) > 1e-6 else 1e9,
               (((Z1-.2) if s > 0 else (Z0+.2))-CZ)/s if abs(s) > 1e-6 else 1e9)
coins = [math.atan2(z-CZ, x-CX) % (2*math.pi) for x in (-X+.2, X-.2) for z in (Z0+.2, Z1-.2)]
angles = sorted([2*math.pi*i/24 for i in range(24)]+coins); angles.append(angles[0]+2*math.pi)
ri = lambda a: R*(1+.035*math.sin(2*a+.6)+.022*math.sin(5*a)+.012*math.sin(11*a+2))
rm = lambda a: ri(a)+1.35+1.15*math.sin(a-2.4)+.45*math.sin(5*a+1)+.3*math.sin(13*a)   # large là où la paume a poussé, net là où elle est entrée
A = [pc(a, min(ri(a), bord(a))) for a in angles]; B = [pc(a, min(rm(a), bord(a))) for a in angles]; C = [pc(a, bord(a)) for a in angles]
face('Email', A[:-1], YE-.025, 'email_bleu', .32)     # l'émail n'affleure que dans le rond
bande('Suie_etalee', A, B, YE-.025, 'email_bleu', .9)          # voile repoussé par le chiffon
bande('Suie', B, C, YE-.025, 'bitume', .5)
# deux reprises du geste restées dans le rond : la suie n'est partie qu'aux deux tiers
def croissant(a0, a1, r, w, y, mat='cendre', n=5, s=.75):
    a = [math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]; e = [w*math.sin(math.pi*(.08+.84*i/n)) for i in range(n+1)]
    bande('Trace', [pc(t, r-k/2) for t, k in zip(a, e)], [pc(t, r+k/2) for t, k in zip(a, e)], y-.008, mat, s, .04)
croissant(42, 128, R*.86, .8, YE-.025); croissant(64, 146, R*.73, .45, YE-.025); croissant(200, 244, R*.84, .5, YE-.025)
# la sortie de la main : trois doigts ont filé hors du rond, vers la droite, à travers la suie
for k, (z, L, w) in enumerate(((11.9, 9.5, 1.25), (9.6, 12.5, 1.5), (7.2, 10.0, 1.15))):
    x0 = CX+math.sqrt(max((R*.97)**2-(z-CZ)**2, 0))-1.6; u = np.linspace(0, 1, 6)
    ax = [(x0+L*t, z-2.4*t*t) for t in u]; e = [w*(1-.45*t*t) if t < .99 else .25 for t in u]
    bande('Doigt', [(x, zz+d/2) for (x, zz), d in zip(ax, e)], [(x+(.5 if i == 5 else 0), zz-d/2) for i, ((x, zz), d) in enumerate(zip(ax, e))], YE-.05-.002*k, 'email_bleu', .25, .042)
    bande('Refoule', [(x-.1, zz-d/2+.05) for (x, zz), d in zip(ax[2:], e[2:])], [(x-.1, zz-d/2-.45) for (x, zz), d in zip(ax[2:], e[2:])], YE-.062, 'bitume', .6, .04)
# bourrelet de suie grasse là où le chiffon s'est arrêté
q = [math.radians(198+66*i/8) for i in range(9)]
q = [q[i] for i in (0, 1, 2, 4, 6, 7, 8)]
suie(tuyau('Bourrelet', [P(*pc(a, ri(a)+.15), YE) for a in q], .42, 'bitume', lisse=False, n=3, rayons=[.25, .7, .95, 1.25, .95, .65, .2], bouts=False), .4, .6)

# ================= 4. FIXATIONS : la tôle sur quatre petites vis, la platine sur quatre scellements
for x, z, a in ((-24.4, 7.4, .5), (24.4, 7.4, 2.1), (-24.4, 32.4, 1.2), (24.4, 32.4, .2)):
    rondelle(x, z, YE, 1.05); vis_fendue(x, z, YE-.34, .66, 'acier', a)
def eclat(x, z, r, n, ph, y, mat='tole_rouillee'):
    face('Eclat', [(x+r*(.95+.22*math.sin(ph+i*2.3))*math.cos(2*math.pi*i/n), z+r*(.82+.2*math.sin(ph+i*3.7))*math.sin(2*math.pi*i/n)) for i in range(n)], y, mat, .2)
for x, z, r, ph in ((-24.2, 7.2, 1.55, .3), (24.6, 32.2, 1.45, 2.2), (-24.6, 32.6, 1.2, 4.1)): eclat(x, z, r, 7, ph, YE-.05)
def coulure(x, z, L, w, y):
    face('Coulure', [(x-w*.12, z-L), (x+w*.34, z-L*.66), (x+w*.55, z), (x-w*.55, z)], y, 'tole_rouillee', .88, .07)
coulure(-24.0, 6.6, 1.8, .9, YE-.05); coulure(24.9, 31.4, 6.0, .8, YE-.05); coulure(-24.9, 31.8, 3.6, .6, YE-.05)
# coup de bât contre le bas : l'émail a sauté jusqu'au fer
eclat(-13.5, 6.0, 1.3, 7, 1.0, YE-.07, 'fonte'); eclat(-13.7, 5.9, 1.95, 7, 1.0, YE-.05)
# le concierge a bouché au minium l'éclat d'en haut à droite, au pinceau, sans s'appliquer
eclat(17.9, 32.4, 2.5, 7, 3.0, YE-.05)
face('Minium', [(15.6, 32.0), (16.9, 31.4), (19.2, 31.7), (20.2, 32.5), (19.3, 33.2), (17.0, 33.4), (15.9, 32.9)], YE-.07, 'peinture_rouge', .75, .1)
for x, z in ((-28.0, 2.6), (28.0, 36.4), (-28.0, 36.4)):
    rondelle(x, z, -1.2, 1.65); vis_fendue(x, z, -1.55, 1.05, 'acier', (x+z) % 3)
    if x < 0 or z > 30: coulure(x, z-1.3, 4.2 if z > 30 else 1.0, 1.1, -1.23)
# la quatrième vis a été perdue : une tête de laiton prise ailleurs, carrée
rondelle(28.0, 2.6, -1.2, 1.65); tete('Vis_carree', 28.0, 2.6, -1.45, 1.2, 1.05, .9, 4, 'laiton', .35, .15)

# ================= 5. ÉCLISSE coudée : l'oreille d'en bas à droite a fendu, un fer la bride au jonc
face('Fissure', [(22.6, 2.4), (24.6, 2.9), (25.7, 2.2), (27.0, 1.3), (26.0, 2.8), (24.7, 3.45)], -1.215, 'trou')
d, e, c = V3((-.55, 0, .835)), V3((-.835, 0, -.55)), V3((24.2, 0, 3.2))
prof = [(-2.9, -1.15), (-1.2, -1.15), (-.3, -2.22), (2.6, -2.22)]                               # (le long du fer, assise)
V = [c+d*u+e*(k*1.15)+V3((0, y-h, 0)) for u, y in prof for k, h in ((-1, 0), (1, 0), (1, .45), (-1, .45))]
F = [(i*4+k, i*4+(k+1) % 4, i*4+4+(k+1) % 4, i*4+4+k) for i in range(3) for k in (1, 2, 3)] + [(3, 2, 1, 0), (12, 13, 14, 15)]
suie(maillage('Eclisse', V, F, 'tole', lisse=20), .35)
for u, y, a in ((-2.05, -1.6, .4), (2.1, -2.67, 1.9)): v = c+d*u; tete('Rivet', v.x, v.z, y+.04, .62, .36, .48, 5, 'cuivre', a, .1)

# ================= 6. LARMIER de tôle : l'eau des conduites tombe devant la plaque, pas dessus
sec = [(-1.0, 38.9), (-5.2, 37.3), (-5.5, 35.9), (-4.8, 36.1), (-4.6, 36.9), (-1.0, 38.1)]     # (y, z)
xs = [-22.0, 6.0, 22.0]; fl = [0, -.35, 0]                                        # la rive a plié sous la glace
V = [V3((x, y, z+(f if y < -3 else 0))) for x, f in zip(xs, fl) for y, z in sec]; n = len(sec)
F = [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(len(xs)-1) for k in range(n)]
F += [tuple(range(n))[::-1], tuple(range((len(xs)-1)*n, len(xs)*n))]
suie(maillage('Larmier', V, F, 'tole', lisse=30), .95)
for x in (-17.0, 17.0):
    F_ = repere((x, -2.4, 38.33), (0, -.36, .93)); V = [F_@V3((q*math.cos(1.571*i), q*math.sin(1.571*i), h)) for q, h in ((.75, -.1), (.45, .42)) for i in range(4)]
    suie(maillage('Rivet_larmier', V, [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)]+[(4, 5, 6, 7)], 'bronze', lisse=35), .5)
vapeur((-7.0, -5.3, 36.0), (0, 0, -1), .12, .012, .1, 'goutte', .18)

# ================= 7. POINÇON du réparateur, frappé sur l'éclisse entre les deux rivets : an 91
SEG = dict(a=(0, 1, 1, 1), b=(1, 1, 1, .5), c=(1, .5, 1, 0), d=(0, 0, 1, 0), f=(0, 1, 0, .5), g=(0, .5, 1, .5), h=(1, 1, .35, .7))
def chiffre(segs, u0, w=.8, h=1.5, t=.105):
    for k in segs:
        x0, z0, x1, z1 = SEG[k]; A = V3((u0+x0*w, z0*h-h/2, 0)); B = V3((u0+x1*w, z1*h-h/2, 0)); m = (B-A).normalized(); p = V3((-m.y, m.x, 0))*t; A -= m*t; B += m*t
        Q = [c+d*(.55-v.x)-e*v.y for v in (A-p, B-p, B+p, A+p)]   # se lit de haut en bas
        maillage('Poincon', [P(v.x, v.z, -2.69+(.04 if i == 0 else 0)) for i, v in enumerate(Q)], [(0, 1, 2, 3)], 'encre')
chiffre('abcdfg', -.75); chiffre('bch', -.05)

panneau('rue_basse', (0, YE-.2, 20.0), (0, -1, 0), 46.0)
ancre('interaction', (CX, -3.0, CZ), (0, -1, 0), action='lire')
exporter(dict(titre='Plaque de rue', resume='tôle émaillée bleue sur platine de fonte, suie essuyée en rond par une main à trois doigts', fiche='docs/ville/architecture/signaletique-et-enseignes.md'), au_sol=False, taille=(60, 5.5, 40))
