"""Phalène de suie (BES-MEN-PHAL), dite « un moulinet » quand elle est posée. Au repos, une croix de quatre palettes de clinquant
tourne au-dessus d'un fuseau immobile et remonte le ressort : moyeu, pignon de 12 sur roue de 60, pignon de 12 sur roue de 64 (barillet).
En vol, le barillet rend : roue de 36 sur pignon de 12, manivelle et tringle, deux paires d'ailes battantes. Pas de tête : deux antennes
bilames tirent la bête vers le chaud. Modèle vu en nuées, donc compté au triangle près (moins de 2 500)."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from mathutils.geometry import tessellate_polygon
demarrer('phalene', 'menuaille')

# ---------------- outils au triangle près
def feuille(nom, contours, Mx, mat, ep=.04, envers=True):
    """clinquant : deux faces sans chant, trous permis. envers=False : la seule face du dessus"""
    pts = [(x, y) for c in contours for x, y in c]; n = len(pts)
    T = tessellate_polygon([[V3((x, y, 0)) for x, y in c] for c in contours]); F = []
    for t in T:
        a, b, c = (pts[i] for i in t); s = (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        F.append(list(t) if s > 0 else list(t)[::-1])
    V = [(x, y, ep/2) for x, y in pts]
    if envers: V += [(x, y, -ep/2) for x, y in pts]; F += [[i+n for i in f[::-1]] for f in F]
    o = maillage(nom, V, F, mat, lisse=20); o.matrix_world = Mx; return o
def fil(nom, pts, r, mat, n=3, bouts=False):
    return tuyau(nom, [V3(p) for p in pts], r, mat, lisse=False, n=n, bouts=bouts)
def rivet(p, n, r, mat='laiton'):
    F = repere(p, n); V = [(r,0,0), (0,r,0), (-r,0,0), (0,-r,0), (0,0,r*.8)]
    maillage('Rivet', V, [(0,1,4), (1,2,4), (2,3,4), (3,0,4)], mat, lisse=20).matrix_world = F
def tube(nom, profil, Mx, mat, n=8):
    return tour(nom, profil, Mx, mat, n=min(n, 6) if n <= 6 else n)

M_DENT = .03
def pignon(nom, z, c, mat, tours, parent, bras=0, ph=0.):
    """roues debout dans le plan de marche (axes selon X) : le train se lit de profil"""
    # module 0,3 mm, dents en scie visibles des deux faces ; inscrite au contrôle des engrenages
    rp = M_DENT*z/2; ra, rr = rp+M_DENT, rp-1.16*M_DENT; L = []
    for i in range(z):
        a = 2*math.pi*i/z; g = 2*math.pi/z
        for r, u in ((rr, -.3), (ra, .12)): L.append((r*math.cos(a+u*g+ph), r*math.sin(a+u*g+ph)))
    C = [L]
    if bras:
        for i in range(bras):
            a0 = 2*math.pi*i/bras+.17; a1 = a0+2*math.pi/bras-.34; ro, ri = rr-2.2*M_DENT, rp*.3
            C.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0, a1, 4)]+[(ri*math.cos((a0+a1)/2), ri*math.sin((a0+a1)/2))])
    Mx = Matrix.Translation(V3(c))@Matrix.Rotation(math.pi/2, 4, 'Y'); o = feuille(nom, C, Mx, mat, .1)
    e = rotor(o, tours, parent=parent); ENGRENAGES.append(dict(o=o, m=M_DENT, z=z, ep=.1, tours=tours, M=Mx.copy())); return e

# ---------------- ossature
corps = pivot('corps', (0, 0, 1.7))
ZH = 4.05                                   # plan du moyeu
ZT = 1.72                                   # ligne des arbres du train
HUB = V3((0, -.6, ZH))
moyeu = pivot('moyeu', HUB, corps)

with pris(corps):
    # nez : petite coiffe emboutie à collerette noire ; deux douilles de cuivre tiennent les bilames
    AV = repere((0, -1.35, 1.7), (0, -1, -.06))
    tour('Nez', [(.66,0), (.6,.2), (.52,.64), (.3,1.02), (0,1.18)], AV, 'laiton_mat', n=8)
    tour('Collerette', [(.62,-.1), (.82,.04), (.62,.2)], AV, 'fer_noir', n=8)
    for s in (1, -1):
        tour('Douille', [(.2,-.2), (.22,.14), (.12,.22), (0,.22)], repere((.3*s,-2.02,1.98), (.35*s,-.8,.5)), 'cuivre', n=5)
    # platine dorsale fendue : les roues passent au travers et dentellent le dos
    feuille('Platine', [[(-.34,-1.55), (.34,-1.55), (.56,-.6), (.62,1.0), (.66,1.7), (.36,2.55), (-.36,2.55), (-.62,1.7), (-.5,1.0), (-.5,-.6)],
                        [(-.2,-.2), (.48,-.2), (.48,2.3), (-.2,2.3)]], Matrix.Translation((0,0,2.42)), 'bronze', .09)
    for s in (1, -1):
        fil('Longeron', [(.62*s,-1.45,1.3), (.82*s,.3,1.14), (.74*s,1.9,1.2), (.34*s,2.55,1.55)], .11, 'bronze', 3)
        fil('Etrier', [(.4*s,-1.3,2.42), (.84*s,-1.3,1.9), (.7*s,-1.3,1.22)], .08, 'laiton_mat', 3)
        fil('Etrier', [(.4*s,2.45,2.42), (.62*s,2.4,1.9), (.44*s,2.35,1.45)], .08, 'laiton_mat', 3)
    fil('Traverse', [(-.62,-1.35,1.3), (0,-1.35,.9), (.62,-1.35,1.3)], .07, 'fer_noir', 3)
    # queue : virole et cône d'arrière, gouvernail fendu
    AR = repere((0, 2.45, 1.75), (0, 1, .12))
    tour('Queue', [(0,-.1), (.66,0), (.7,.16), (.5,.24), (.24,.75), (0,1.04)], AR, 'laiton_mat', n=7)
    feuille('Derive', [[(0,.1), (1.05,.55), (1.0,.9), (.66,.72), (.62,1.02), (.22,.5)]], base3((0,2.85,1.8), (0,1,0), (1,0,0)), 'fer_blanc', .03)
    # barillet à gauche, en bout de l'arbre de la roue de 64 : virole, cercle, fente de regard sur la lame
    B = base3((-.2, 1.62, ZT), (-1,0,0), (0,1,0))
    tour('Barillet', [(0,0), (.7,.04), (.7,.56), (0,.6)], B, 'fer_noir', n=9)
    tour('Cercle_barillet', [(.69,.4), (.77,.48)], B, 'laiton', n=9)
    L = base3((-.806, 1.62, ZT), (0,-1,0), (-1,0,0))
    for k in range(3): feuille('Lame', [[(-.3+k*.24,-.26), (-.22+k*.24,-.26), (-.14+k*.24,.26), (-.22+k*.24,.26)]], L, 'acier_poli', .004, envers=False)
    # arbres des mobiles, couchés, portés à droite par une chandelle pendue à la platine
    for y, x0, x1 in ((-.6, -.05, .58), (.48, -.14, .58), (1.62, -.3, .62), (2.34, .3, .62)):
        fil('Arbre', [(x0,y,ZT), (x1,y,ZT)], .075, 'acier_poli', 3, True)
        fil('Chandelle', [(x1-.05,y,ZT-.08), (x1-.02,y,2.44)], .055, 'laiton_mat', 3)
    fil('Rail', [(.54,-.66,2.43), (.57,2.38,2.43)], .06, 'laiton_mat', 3)
    # renvoi d'angle : le mât porte une couronne à chevilles qui mène le premier pignon
    fil('Mat', [(0,-.6,ZT+.3), (0,-.6,ZH-.1)], .075, 'acier_poli', 3, True)
    tour('Couronne', [(0,.23), (.34,.25), (.34,.34), (0,.36)], Matrix.Translation((0,-.6,ZT)), 'laiton', n=6)
    # collier du mât (palier du moyeu) sur deux jambes
    tour('Palier', [(.1,0), (.24,.04), (.24,.2), (.08,.24)], Matrix.Translation((0,-.6,3.3)), 'bronze', n=6)
    for s in (1, -1): fil('Jambe_palier', [(.3*s,-1.35,2.38), (.2*s,-.6,3.36)], .06, 'laiton_mat', 3)
    # râtelier ventral : peigne qui pousse le noir dans la poche
    fil('Ratelier', [(-.05,-1.9,1.05), (0,-.2,.62), (-.2,.9,.62)], .07, 'acier', 3)
    for k in range(5):
        y = -1.5+k*.4; z = 1.05-.253*(y+1.9) if y < -.2 else .62
        maillage('Dent_peigne', [(-.04,y-.07,z), (-.04,y+.07,z), (-.04,y+.05,z-.34), (.02,y,z+.02)], [(0,1,2), (3,2,1), (0,2,3)], 'acier', lisse=20)
    # poche à noir : soufflet de toile d'amiante, gonflée, pendue à gauche sous le barillet
    PO = repere((-.46, .8, .7), (-.08, 1, .04))
    tour('Poche', [(0,0), (.4,.25), (.3,.44), (.48,.64), (.33,.86), (.42,1.04), (0,1.36)], PO, 'toile', n=7)
    tour('Bouche', [(.24,-.12), (.34,.1)], PO, 'cuivre', n=6)
    fil('Bride_poche', [(-.78,1.5,1.2), (-.62,1.5,.35), (-.1,1.55,.55), (-.3,1.62,1.12)], .05, 'cuivre', 3)
    # poinçon à moitié limé sur la platine : quatre barrettes, la dernière rabotée
    for k, (h, l) in enumerate(((.3,.07), (.3,.14), (.3,.07), (.14,.14))):
        feuille('Poincon', [[(-h/2,-l/2), (h/2,-l/2), (h/2,l/2), (-h/2,l/2)]], Matrix.Translation((-.33+k*.02, .35+k*.22, 2.466)), 'encre', .004, envers=False)

# ---------------- moulin d'engrenages (K-M02 : entraxes 10,8 ; 11,4 ; 7,2 mm)
WA = 4/3.
pignon('Pignon_moyeu_12', 12, (.14,-.6,ZT), 'acier', WA, corps)
pignon('Roue_60', 60, (.14,.48,ZT), 'laiton', -WA/5, corps, bras=4, ph=.02)
pignon('Pignon_12', 12, (-.1,.48,ZT), 'acier', -WA/5, corps)
pignon('Roue_64', 64, (-.1,1.62,ZT), 'laiton_mat', WA/5*12/64, corps, bras=4)
pignon('Roue_36', 36, (.4,1.62,ZT), 'laiton', WA/5*12/64, corps, bras=3)
pignon('Pignon_manivelle_12', 12, (.4,2.34,ZT), 'acier', -WA/5*12/64*3, corps)

# ---------------- tringle de battement : manivelle arrière -> bague sous le moyeu
tri_ = pivot('tringle', (.6, 2.34, 1.95), corps)
with pris(tri_):
    fil('Maneton', [(.46,2.34,ZT), (.64,2.34,1.95)], .07, 'acier_poli', 3, True)
    fil('Tringle', [(.64,2.34,1.95), (.66,1.0,3.35), (.26,-.45,3.82)], .055, 'acier', 3)

# ---------------- moyeu à verrou et quatre ailes
with pris(moyeu):
    tour('Moyeu', [(.15,-.34), (.3,-.26), (.34,-.14), (.62,-.1), (.66,.08), (.3,.16), (0,.38)], Matrix.Translation(HUB), 'bronze', n=7)
# doigt de verrou, émaillé rouge : la seule couleur de la bête ; il rentre quand elle prend l'air
doigt = pivot('doigt', HUB+V3((0,.28,.2)), moyeu)
with pris(doigt):
    fil('Doigt', [HUB+V3((0,.24,.2)), HUB+V3((0,.9,.2))], .11, 'peinture_rouge', 4, True)

def contour_aile(dechirure=False):
    av = [(.55,.12), (1.4,.58), (3.2,1.08), (5.6,1.2), (7.6,.98), (8.8,.5)]
    ar = [(9.05,-.1), (8.45,-.9), (6.9,-1.55), (4.9,-1.85), (3.2,-1.65), (1.8,-1.0), (.55,-.12)]
    if dechirure: ar[3:3] = [(5.9,-1.72), (5.4,-.55), (5.0,-1.0)]
    return av+ar
def frange(W, dechirure):
    """fils d'acier du bord arrière, couchés vers le bout de l'aile : la brosse"""
    bord = [(2.0,-1.08), (3.2,-1.62), (4.9,-1.82), (6.9,-1.52), (8.45,-.88)]
    for i in range(13):
        x = 2.2+i*.5
        if dechirure and 4.7 < x < 6.1: continue
        y = float(np.interp(x, [q[0] for q in bord], [q[1] for q in bord]))
        feuille('Frange', [[(x-.12,y+.12), (x+.12,y+.1), (x+.38,y-.55-.1*(i % 3 == 0))]], W@Matrix.Translation((0,0,.01)), 'acier_poli', .02)
def trou(x0, x1, y0, y1, k=0):
    return [(x0, y0+.05), ((x0+x1)/2, y0-.08*k), (x1, y0+.12), (x1-.25, y1), (x0+.35, y1-.1)]

# (nom, azimut au moulinet, azimut en vol, matière)
AILES = (('avd', -45, -10, 'fer_blanc'), ('avg', -135, -170, 'fer_blanc'), ('arg', 135, 148, 'fer_blanc'), ('ard', 45, 32, 'fer_blanc'))
ailes = []
for nom, a0, a1, mat in AILES:
    d = V3((math.cos(math.radians(a0)), math.sin(math.radians(a0)), 0)); E = HUB+d*.5
    p = pivot('aile_'+nom, E, moyeu, axe=(0,0,1), x=d); ailes.append((p, nom, a0, a1))
    W = base3(E, d, UZ)@Matrix.Rotation(math.radians(18), 4, 'X')
    P = lambda x, y, z=0.: W@V3((x, y, z))
    with pris(p):
        C = [contour_aile(nom == 'ard'), trou(1.9,3.3,-.8,.45,1), trou(3.7,4.9,-1.25,.6,-1), trou(6.2,7.8,-.9,.5,1)]
        feuille('Aile_'+nom, C, W, mat)
        frange(W, nom == 'ard')
        # nervure maîtresse en fil d'acier, noircie au bord d'attaque, et trois nervures de chaîne
        fil('Nervure', [P(-.05,0), P(1.4,.55,.03), P(4.6,1.2,.03), P(7.8,.92,.03), P(9.05,-.08,.03)], .11, 'fer_noir', 3)
        tour('Emplanture', [(.19,-.3), (.19,.3), (0,.36)], base3(P(.22,0), UZ, d), 'laiton', n=4)
        if nom == 'arg':   # aile reprise au nid : pièce de laiton étamée de travers, quatre points
            feuille('Rustine', [[(4.6,-1.25), (6.5,-1.05), (6.35,.75), (5.3,.95), (4.45,.2)]], W@Matrix.Translation((0,0,.024)), 'laiton_mat', .006, envers=False)
            for x, y in ((4.8,-1.0), (6.25,-.85), (6.15,.55), (4.75,.2)): rivet(P(x,y,.05), W.to_3x3()@UZ, .12, 'cuivre')

# ---------------- antennes bilames : laiton et acier soudés ; la gauche a perdu sa pointe
antennes = []
for s, pts in ((1, [(.34,-2.14,2.04), (.66,-3.25,2.95), (1.05,-4.2,3.55), (1.68,-4.9,3.75), (2.22,-4.72,3.2)]),
               (-1, [(-.34,-2.14,2.04), (-.72,-3.2,3.05), (-1.22,-4.0,3.7), (-1.75,-4.35,3.9)])):
    p = pivot('antenne_d' if s > 0 else 'antenne_g', pts[0], corps); antennes.append((p, s))
    with pris(p):
        balayage('Bilame_laiton', pts, [(-.11,0), (.0,0), (.0,.06), (-.11,.06)], 'laiton')
        balayage('Bilame_acier', pts, [(.0,0), (.11,0), (.11,.06), (.0,.06)], 'acier')
        q = V3(pts[-1]); d = (q-V3(pts[-2])).normalized()
        tour('Pointe', [(0,-.15), (.17,0), (.12,.2), (0,.34)], repere(q, d), 'cuivre' if s > 0 else 'fer_noir', n=3)

# ---------------- pattes-griffes : six fils, crochets ouverts, qui se ferment sous leur poids
pattes = []
for s in (1, -1):
    p = pivot('pattes_d' if s > 0 else 'pattes_g', (.72*s, .2, 1.2), corps, axe=(0,1,0)); pattes.append((p, s))
    with pris(p):
        for k, (ya, yk, yp, xp) in enumerate(((-1.0,-1.85,-2.45,2.0), (.15,.1,.05,2.5), (1.35,2.1,2.75,2.15))):
            x0 = .68*s if k != 1 else .82*s
            greffe = s < 0 and k == 2        # griffe cassée, remplacée par un bout de fil de cuivre
            fil('Patte', [(x0,ya,1.2), (xp*.82*s,yk,1.55), (xp*s,yp,.32)], .085, 'fer_noir', 3)
            fil('Griffe', [(xp*s,yp,.34), ((xp+.22)*s,yp,.04), ((xp-.12)*s,yp,.045)], .06, 'cuivre' if greffe else 'acier', 3)

bpy.context.view_layer.update()
# pose le point le plus bas des griffes à z = 0 (le tube de la griffe descend de son rayon sous l'axe)
bas = min((o.matrix_world@V3(c)).z for o in bpy.data.objects if o.name.startswith('Griffe') for c in [v.co for v in o.data.vertices])
for o in [x for x in bpy.data.objects if x.parent is None]: o.location.z -= bas
bpy.context.view_layer.update()
corps['repos'] = [list(r) for r in corps.matrix_local]

# ---------------- cycles
def poser(dz=0., tang=0., roul=0., az=0., vol=0., batt=0., dec=0., cal=0., ant=0., pli=0., tr=0., tri=0., chute=(0,0,0,0), mo=0.):
    """vol : 0 = croix du moulinet, 1 = deux paires de vol. batt : battement (degrés, positif vers le haut)"""
    placer(corps, dz=dz, rx=tang, ry=roul)
    tourner(moyeu, z=tr)
    for i, (p, nom, a0, a1) in enumerate(ailes):
        av = nom.startswith('av'); d = ((a1-a0)*vol)+az*(1 if nom in ('avd', 'arg') else -1)
        b = batt if av else batt*.82+dec
        tourner(p, x=-13*vol*(1 if nom in ('avd', 'ard') else -1)*0+cal, y=-(b+chute[i]), z=d)
    for p, s in antennes: tourner(p, z=s*ant*.6+mo, x=ant*(1 if s > 0 else .6))
    for p, s in pattes: tourner(p, z=-s*pli)
    placer(tri_, dz=tri)
    placer(doigt, dy=-.34*vol)

def repos(t):                  # moulinet sur la grille : quatre tours, les ailes plient sous le souffle
    f = 3.2*onde(t, 4)
    poser(dz=.06*max(0, onde(t, 8)), tang=.8*onde(t, 2), roul=1.1*onde(t, 4, .2), tr=4*360*t, ant=3.5*onde(t, 1), mo=2.5*onde(t, 3, .3), batt=10+f, dec=-1.5*onde(t, 4, .5))
cycle('repos', 3.0, repos)
def marche(t):                 # vol : deux paires, trois battements par demi-seconde, le corps répond à contretemps
    b = 40*onde(t, 3); c = 26*onde(t, 3, -.17)-b*.82
    poser(dz=3.2+.5*onde(t, 3, .5), tang=7-4*onde(t, 3, .25), vol=1, batt=6+b, dec=c, cal=-13+19*onde(t, 3, .25), ant=-6+3*onde(t, 1), pli=34, tri=.2*onde(t, 3, .25))
cycle('marche', .5, marche, avance=1.8)
def travail(t):                # brossage d'un globe : nez levé, les franges essuient en ciseaux, le corps décrit un arc
    a = onde(t, 2); b = onde(t, 4, .1)
    placer_t = 3.4+1.0*onde(t, 1)
    poser(dz=placer_t, tang=-34+6*onde(t, 1, .25), roul=14*onde(t, 1), vol=.55, az=24*a, batt=26+10*b, dec=-8*a, cal=-24+10*onde(t, 2, .25), ant=8+5*b, pli=-22, tri=.2*b)
cycle('travail', 2.0, travail)
def froid(t):                  # ressort mort : ailes tombées sur la grille, une patte d'antenne tressaille
    j = max(0, onde(t))**12
    poser(tang=3, roul=4+.6*j, tr=14+5*j, batt=-13, dec=3, chute=(0, -4+2*j, 2, -1), cal=4, ant=-16+10*j, pli=4)
cycle('froid', 5.0, froid)
neutre(); bpy.context.view_layer.update()

vapeur((-.3, .55, .9), (-.3, -1, -.4), debit=.15, taille=.02, vitesse=.15, genre='suie', rythme=.4, parent=corps)
ancre('regard', (0, -2.95, 1.75), (0, -1, 0), parent=corps)
exporter(dict(titre='Phalène de suie', espece='Phalène de suie (BES-MEN-PHAL), « un moulinet »', metier='brosse les verres de lampe et garde le noir',
    resume="Quatre ailes de clinquant à frange sur un fuseau à ressort : en croix sur une grille chaude elles tournent et la remontent, par paires elles la portent.",
    fiche='docs/bestiaire/menuaille/phalenes-de-suie.md'),
    au_sol=True, tolerer=('Poincon', 'Lame', 'Rustine', 'Rivet', 'Frange'))   # clinquant sans chant : posé à plat
