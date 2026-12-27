# Lanterne du seuil (SOC-FOND-SYMB-06) : la braise de la maison, hors dynamo et hors Veine.
# Énergie : charbon de bois de houille. Transformation : combustion sur grille. Mouvement : l'air entre par les ouïes du cendrier,
# monte à travers la grille ; la lanterne balance à son crochet (4 degrés, 1,3 s). Chaleur perdue : quatre évents du chapeau,
# et la main qu'on y tiédit. Entretien : chapeau à charnière pour charger, cendrier à tirette vidé par dessous.
# Repère : dos en y = 0 (le mur est derrière), z = 0 sous l'anneau de la tirette.
import sys, os, math, random; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from mathutils import Matrix
demarrer('lanterne_du_seuil', 'objet')
rnd = random.Random(417)
YL = -59.0                                   # axe de la lanterne

def suie(o, s, h=0.0):
    o['suie'] = s; o['huile'] = h; return o
def P(a, r, z): return V3((r*math.sin(a), YL - r*math.cos(a), z))      # a = 0 face à la rue, + vers X
def anneau(nom, z, R0, r, mat, n=24, m=4, a0=0.0, a1=2*math.pi):
    pts = [P(a, R0, z) for a in np.linspace(a0, a1, n+1)]
    return tuyau(nom, pts, r, mat, lisse=False, n=m, bouts=(a1-a0) < 6.2)
def v(p, n, r=.45, mat='acier', tete='carree'):
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    tour('Vis', [(r*1.25,-r*.25), (r*1.2,r*.85), (0,r*1.1)], F, mat, 4 if tete == 'carree' else 6)
    if tete != 'carree':
        maillage('Fente', [F@V3(q) for q in ((-r,-r*.18,r), (r,-r*.18,r), (r,r*.18,r), (-r,r*.18,r))], [(0,1,2,3)], 'trou')
def bloc(nom, c, d, mat, Mx=None):
    V = [V3(c)+V3((x*d[0], y*d[1], z*d[2]))/2 for x in (-1,1) for y in (-1,1) for z in (-1,1)]
    if Mx is not None: V = [Mx@v for v in V]
    return maillage(nom, V, [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)], mat, lisse=25)
def sec(a, b, c=.28): return [(-a,-b+c),(-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c)]

# ============ 1. TRIANGLE DE SUIE sur le mur : cœur dense, bords en mouchetures
def tache(c, r, y, mat, n=7):
    V = [V3((c[0], y, c[1]))]
    for i in range(n):
        a = 2*math.pi*i/n; k = r*rnd.uniform(.55, 1.35)
        V.append(V3((c[0]+k*math.cos(a)*.75, y, c[1]+k*math.sin(a)*1.25)))
    return V, [(0, 1+i, 1+(i+1) % n) for i in range(n)]
V_, F_ = [], []
def ajoute(v, f):
    n = len(V_); V_.extend(v); F_.extend([tuple(i+n for i in t) for t in f])
# cœur : silhouette déchiquetée, en pointe vers le foyer
g = [(-1.5,24)]; d = [(1.5,24)]
for i in range(1, 12):
    z = 24+i*3.05; w = 1.5+i*1.55
    g.append((-w*rnd.uniform(.82, 1.06), z+rnd.uniform(-1,1))); d.append((w*rnd.uniform(.82, 1.06), z+rnd.uniform(-1,1)))
for i in range(len(g)-1):
    ajoute([V3((g[i][0],-.1,g[i][1])), V3((d[i][0],-.1,d[i][1])), V3((d[i+1][0],-.1,d[i+1][1])), V3((g[i+1][0],-.1,g[i+1][1]))], [(0,1,2,3)])
top = g[-1][1]
for k in range(13):                         # langues hautes
    x = -17+k*2.85; h = rnd.uniform(2.5, 6.5)*(1-abs(x)/30)
    ajoute([V3((x-1.8,-.105,top-2.2)), V3((x+1.8,-.105,top-2.2)), V3((x+rnd.uniform(-1,1),-.105,min(59.8, top+h)))], [(0,1,2)])
suie(maillage('Suie_coeur', V_, F_, 'encre', lisse=10), 0.0)
V_, F_ = [], []
for i in range(90):
    z = rnd.uniform(24, 59); w = 1.5+(z-24)*.62
    s = rnd.choice((-1,1)); x = s*(w+rnd.gauss(0, 2.0))
    x = max(-24.6, min(24.6, x)); z = min(z, 58.8)
    ajoute(*tache((x, z), rnd.uniform(.35, 1.3)*(1 if abs(x) < w+1 else .6), -.08-rnd.random()*.03, 'charbon', 4))
suie(maillage('Suie_mouchetures', V_, F_, 'encre', lisse=10), 0.0)

# ============ 2. PLATINE, DEUX TIREFONDS, BRAS et CONTREFICHE
def mur(y): return base3((0,y,0), UX, -UY)
contour = [(-2.6,18), (2.6,18), (4.2,20.5), (4.2,24), (2.6,27), (2.6,50), (4.2,52.5), (4.2,58), (2.6,60), (-2.6,60), (-4.2,58), (-4.2,52.5), (-2.6,50), (-2.6,27), (-4.2,24), (-4.2,20.5)]
suie(plaque('Platine', [contour], 1.0, mur(-.55), 'fer_noir', .25), .55)
for z, m in ((53.0, 'fer_noir'), (22.0, 'acier')):
    suie(tour('Rondelle_tf', [(2.3,0), (2.3,.5), (1.9,.75), (0,.75)], repere((0,-1.0,z), -UY), 'fer_noir', 10), .4)
    suie(boite('Tirefond', (0,-2.55,z), (2.8,1.9,2.8), m, .35, None), .35)
    bloc('Poinc', (0,-3.52,z), (1.1,.08,.32), 'trou')
def coulure(x, z, L, w, y):
    pts = [(x-w/2, z), (x+w/2, z), (x+w*.35, z-L*.45), (x+w*.12, z-L), (x-w*.08, z-L*.7), (x-w*.4, z-L*.3)]
    maillage('Coulure', [V3((a, y, b)) for a, b in pts], [(0,5,4,3,2,1)], 'tole_rouillee', lisse=10)
coulure(.5, 51.6, 11, 1.5, -1.09); coulure(-1.4, 51.4, 5, .9, -1.1)
coulure(.2, 20.6, 2.6, 2.0, -1.09); coulure(.7, 18.2, 12, 1.4, -.14); coulure(-1.0, 18.2, 6.5, .9, -.15); coulure(2.0, 18.2, 3.5, .7, -.14)

# bras de fer carré forgé, renflement au portage, volute en bout
ZB = 56.2
suie(balayage('Bras', [(0,-.8,ZB), (0,-30,ZB), (0,-64,ZB)], sec(1.25,1.4), 'fer_noir'), .45)
vol = [V3((0,-63.5,ZB)), V3((0,-69,ZB))]
for i in range(1, 20):
    t = i/19; a = t*math.pi*2.1; r = 3.7*(1-.55*t)
    vol.append(V3((0, -69-r*math.sin(a)*1.6, ZB-3.7+r*math.cos(a))))
suie(tuyau('Volute', vol, 1.2, 'fer_noir', lisse=False, n=6, rayons=list(np.linspace(1.3, .55, len(vol)))), .4)
for z in (54.2, 58.2):
    bloc('Patte_bras', (0,-1.9,z), (3.6,2.0,1.4), 'fer_noir')
    for x in (-1.2,1.2): v((x,-2.9,z), -UY, .38, 'acier', 'fendue')
# contrefiche : barre forgée cintrée, deux boucles aux bouts
cf = [(0,-1.6,27.5), (0,-4.0,26.0), (0,-6.2,27.6), (0,-6.0,30.5), (0,-8.5,35), (0,-18,45), (0,-30,51.5), (0,-42,54.3), (0,-45.5,52.4), (0,-43.8,49.6), (0,-41.0,50.4), (0,-41.2,52.0)]
suie(tuyau('Contrefiche', lissage(cf, 26), 1.05, 'fer_noir', lisse=False, n=6), .35)
bloc('Sabot', (0,-1.7,27.6), (3.4,1.8,3.0), 'fer_noir')
v((0,-2.6,29.1), -UY, .4, 'acier', 'carree')
# colliers chauds qui lient contrefiche et bras
for y in (-37.5,):
    boite('Collier_forge', (0,y,54.8), (3.4,2.2,5.0), 'fer_noir', .4)
    for s in (-1,1): v((s*1.75,y,56.2), (s,0,0), .45, 'acier', 'carree')

# ============ 3. PLAQUE OVALE : le Moule fermé, rivetée entre bras et contrefiche, des deux flancs
def blason(s):
    F = base3((s*1.55, -17.5, 50.2), (0, s, 0), (s, 0, 0))     # x local le long du bras, y local = haut
    def ov(a, b, n=14): return [(a*math.cos(2*math.pi*i/n), b*math.sin(2*math.pi*i/n)) for i in range(n)]
    plaque('Ovale', [ov(6.4, 5.0)], .45, F, 'fer_noir', .12)
    anneau_o = [F@V3((x, y, .25)) for x, y in ov(6.0, 4.6, 16)]
    tuyau('Jonc_ovale', anneau_o+[anneau_o[0]], .28, 'laiton_mat', lisse=False, n=4, bouts=False)
    for c in (-1,1):                                            # deux coquilles jointes
        q = [(c*.18,-1.9), (c*2.0,-1.9), (c*3.0,-1.0), (c*3.0,1.0), (c*2.2,1.8), (c*.18,1.8)]
        plaque('Coquille', [q if c > 0 else q[::-1]], .42, F@Matrix.Translation((0,0,.33)), 'peinture_creme', .1)
    for x in (-2.1,-.8,.8,2.1):                                 # quatre évents droits
        bloc('Event', (x,2.5,.42), (.55,1.5,.45), 'peinture_creme', F)
    tour('Braise', [(.95,0), (.95,.3), (.5,.6), (0,.65)], F@Matrix.Translation((0,-3.2,.15)), 'peinture_rouge', 10)
    maillage('Ecaille', [F@V3(v) for v in ((.05,-3.0,.86), (.62,-2.75,.7), (.8,-3.35,.66), (.3,-3.55,.82))], [(3,2,1,0)], 'fonte')
    for x in (-5.0,5.0): tour('Rivet_o', [(.55,0), (.45,.45), (0,.6)], F@Matrix.Translation((x,0,.2)), 'laiton', 6)
for s in (1,-1): blason(s)
bloc('Ame_plaque', (0,-17.5,50.2), (2.8,4.0,9.6), 'fer_noir')   # gousset qui la porte, soudé aux deux fers

# crochet : étrier riveté sous le bras, l'anneau de la lanterne y use le fer
boite('Selle', (0,YL,ZB-1.6), (3.2,3.6,1.2), 'fer_noir', .3)
tuyau('Etrier', [(0,YL-1.3,ZB-1.6), (0,YL-1.5,53.8), (0,YL-.6,53.0), (0,YL+.6,53.0), (0,YL+1.5,53.8), (0,YL+1.3,ZB-1.6)], .62, 'fer_noir', lisse=False, n=6)
tuyau('Etrier_use', [(0,YL-.6,53.0), (0,YL+.6,53.0)], .68, 'acier_poli', lisse=False, n=6, bouts=False)

# ============ 4. LA LANTERNE, qui balance sur l'étrier
piv = pivot('crochet', (0,YL,53.2), None, (1,0,0))
with pris(piv):
    # anneau et patte de suspension
    F = base3((0,YL,50.9), (0,1,0), (1,0,0))
    tuyau('Anneau', [V3((2.4*math.cos(a), YL, 50.9+2.6*math.sin(a))) for a in np.linspace(0, 2*math.pi, 17)], .55, 'fer_noir', lisse=False, n=6, bouts=False)
    bloc('Patte_anneau', (0,YL,47.6), (1.6,3.2,2.6), 'fer_noir')
    for s in (-1,1): v((s*.8,YL,47.4), (s,0,0), .5, 'acier', 'carree')
    # CHAPEAU de tôle : cône bas, jonc roulé, faîtage portant quatre évents alignés
    F8 = repere((0,YL,0), UZ, math.pi/8)
    suie(tour('Chapeau', [(14.4,36.8), (16.4,37.2), (16.4,37.8), (15.2,38.3), (8.2,43.3), (7.6,44.2), (0,44.6)], repere((0,YL,0), UZ), 'tole', 20), .6)
    suie(tour('Chapeau_dessous', [(0,39.6), (7,39.4), (14.4,36.8)], repere((0,YL,0), UZ), 'bitume', 16), 1.0)
    anneau('Jonc_chapeau', 37.4, 16.35, .55, 'fer_noir', 24, 4)
    suie(boite('Faitage', (0,YL,45.0), (17.0,4.6,2.0), 'tole', .35), .7)
    for x in (-6.4,-3.0,3.0,6.4):
        suie(tour('Event', [(1.45,45.6), (1.3,47.8), (1.75,48.0), (1.75,48.5), (1.05,48.55)], repere((x,YL,0), UZ), 'tole', 10), .85)
        tour('Gueule', [(1.05,48.55), (.95,47.0), (0,46.9)], repere((x,YL,0), UZ), 'trou', 8)
    # suie sur le cône, au-dessous de chaque évent ; une pièce rapportée sur un percement
    def cone(a, r, lev=.12): return P(a, r, float(np.interp(r, [8.2,15.2], [43.3,38.3]))+lev)
    q = [cone(a, r) for a, r in ((.35,9.6), (.95,9.6), (1.0,13.8), (.3,13.6))]
    maillage('Rustine', q, [(3,2,1,0)], 'tole_rouillee', lisse=10)
    for v_ in q: v(tuple(v_.lerp((q[0]+q[2])*.5, .12)+V3((0,0,.1))), (0,0,1), .38, 'bronze', 'fendue')
    # charnière arrière et moraillon avant : on lève le chapeau pour charger
    barre('Axe_charniere', (-2.6,YL+15.4,36.6), (2.6,YL+15.4,36.6), .55, 'acier', n=8)
    for x in (-1.8,0,1.8): tour('Noeud', [(.85,0), (.85,1.2)], repere((x-.6,YL+15.4,36.6), UX), 'fer_noir', 8)
    bloc('Patte_ch', (0,YL+14.6,37.2), (4.6,2.2,.9), 'fer_noir')
    tuyau('Moraillon', [P(0,14.8,38.7), P(0,16.9,37.9), P(0,16.9,35.4), P(0,14.2,34.8)], .42, 'acier_poli', lisse=False, n=6)
    tuyau('Goupille', [P(-.12,15.6,35.2), P(0,16.2,35.0), P(.14,15.4,34.6), P(.1,15.0,32.4)], .2, 'laiton', lisse=False, n=4)
    # PANIER : six montants forgés, trois cercles, couronne haute et fond
    anneau('Cercle_haut', 35.0, 13.0, .85, 'fer_noir', 18, 4)
    anneau('Cercle_milieu', 22.5, 13.3, .6, 'fer_noir', 18, 4)
    anneau('Cercle_bas', 9.0, 12.6, .95, 'fer_noir', 18, 4)
    anneau('Main_polie', 22.5, 13.34, .7, 'acier_poli', 8, 5, -.75, .75)       # mille mains s'y sont tiédies
    for i in range(6):
        a = math.pi/6+i*math.pi/3
        suie(tuyau('Montant', [P(a,10.6,37.6), P(a,12.9,35.2), P(a,13.4,29), P(a,13.4,15), P(a,12.6,9.0), P(a,11.0,7.4)], .72, 'fer_noir', lisse=False, n=6), .3)
        for z, r in ((35.0,13.0), (22.5,13.35), (9.0,12.65)):
            v(tuple(P(a,r+.55,z)), P(a,1,z)-P(a,0,z), .45, 'acier', 'carree')
    # un montant cassé, éclissé par deux colliers et un fer plat
    a = math.pi/2
    bloc('Eclisse', (0,0,0), (1.0,1.8,8.5), 'acier', Matrix.Translation(P(a,13.9,28.0)))
    for z in (25.0,31.0):
        v(tuple(P(a,14.3,z)), (1,0,0), .5, 'laiton', 'carree')
    # VERRES : six pans épais fumés ; un remplacé par du mica ambré, serti de fer-blanc
    for i in range(6):
        a0, a1 = i*math.pi/3-math.pi/6, i*math.pi/3+math.pi/6      # pan 0 : face à la rue
        q = lambda a, z: P(a, 11.9, z)
        mica = (i == 1)
        am, b0, b1 = (a0+a1)/2, a0+.025, a1-.025
        if not mica:
            maillage('Verre', [q(b0,10.0), q(b1,10.0), q(b1,34.0), q(b0,34.0)], [(0,1,2,3)], 'verre', lisse=10)
            c0, c1 = q(b0,34.6), q(b1,34.6); h0, h1, h2 = (31.4+rnd.uniform(-1.4,1.2) for _ in range(3))
            V = [q(b0,h0), q(b0,29.5).lerp(q(b1,29.5), .55)+V3((0,0,h1-29.5)), q(b1,h2), c1, c0]
            maillage('Verre_fume', [p_+(P(am,12.3,0)-P(am,12.2,0)) for p_ in V], [(0,1,2,3,4)], 'vitre_sale', lisse=10)
        else:
            o = maillage('Mica', [P(b0,12.05,10.0), P(b1,12.05,10.0), P(b1,12.05,34.6), P(b0,12.05,34.6)], [(0,1,2,3)], 'lueur', lisse=10); o['intensite'] = .07
            # feuilletage du mica : écailles de travers
            for t, z0, z1 in ((.12,11.0,19.0), (.55,14.5,18.0), (.3,24.0,33.5), (.7,27.5,31.0)):
                Q = lambda u, z, r=12.14: P(b0,r,z).lerp(P(b1,r,z), u)
                maillage('Feuillet', [Q(t,z0,11.9), Q(t+.2,z0+2.0), Q(t+.12,z1), Q(t-.08,z1-2.5)], [(0,1,2,3)], 'verre_ambre', lisse=10)
            for z in (10.4, 22.0, 34.2):
                tuyau('Serti', [P(b0,12.2,z), P(b1,12.2,z+(.5 if z == 22 else 0))], .34, 'fer_blanc', lisse=False, n=4)
            for b in (b0+.04, b1-.04):
                tuyau('Serti_v', [P(b,12.2,10.0), P(b,12.2,34.6)], .28, 'fer_blanc', lisse=False, n=4)
                for z in (12.5, 19.5, 26, 32.5): v(tuple(P(b,12.35,z)), P(b,1,z)-P(b,0,z), .32, 'laiton', 'fendue')
    # couronne haute du verre et collerette sous le chapeau
    suie(tour('Couronne', [(11.6,34.4), (12.6,34.6), (12.6,36.0), (10.4,37.8), (10.4,39.8)], repere((0,YL,0), UZ), 'fer_noir', 16), .6)
    suie(tour('Siege_verre', [(12.8,7.6), (12.8,9.6), (11.6,10.4), (10.8,10.0)], repere((0,YL,0), UZ), 'fer_noir', 16), .4)
    # GRILLE à braise : barreaux de fonte sur leur cercle
    anneau('Cercle_grille', 11.6, 10.2, .55, 'fonte', 16, 4)
    for k in range(-4,5):
        x = k*2.3; h = math.sqrt(10.2**2-x**2)
        barre('Barreau_g', (x,YL-h,11.6), (x,YL+h,11.6), .48, 'fonte', n=5)
    for x in (-10.4,10.4): bloc('Tenon', (x*.98,YL,10.8), (2.6,1.6,1.2), 'fonte')
    # braises : morceaux de charbon, rouges dessous, cendrés dessus
    def caillou(c, r, mat, inten=None):
        V = []
        for x,y,z in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
            V.append(V3(c)+V3((x,y,z))*r*rnd.uniform(.8,1.25)+V3((rnd.uniform(-.4,.4), rnd.uniform(-.4,.4), rnd.uniform(-.4,.4)))*r)
        o = maillage('Braise' if mat == 'braise' else 'Charbon', V, [(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)], mat, lisse=20)
        if inten: o['intensite'] = inten
        return o
    pos = [(0.,0.)]+[(3.3*math.cos(k*math.pi/3), 3.3*math.sin(k*math.pi/3)) for k in range(6)]+[(6.9*math.cos(k*math.pi/6+.2), 6.9*math.sin(k*math.pi/6+.2)) for k in range(12)]
    for i, (x,y) in enumerate(pos):
        z = 13.0+(1-math.hypot(x,y)/8.4)*2.0
        m = 'braise' if i % 2 == 0 or i > 6 and i % 3 else 'charbon'
        caillou((x, YL+y, z), 2.6, m, rnd.uniform(.12,.3) if m == 'braise' else None)
    for i, (x,y) in enumerate(((0,0), (2.7,1.4), (-2.4,2.0), (-1.4,-2.7), (2.2,-2.2), (0,3.0), (-3.0,-.3))):
        caillou((x, YL+y, 15.6 if i else 17.0), 2.5, ('charbon','braise','charbon')[i % 3], 0.18 if i % 3 == 1 else None)
    # CENDRIER : trémie à huit pans percée d'ouïes, tiroir à tirette vidé par dessous
    suie(tour('Tremie', [(8.6,4.6), (10.0,5.0), (12.6,7.8), (12.6,8.8)], F8, 'tole', 8), .5)
    for i in range(8):
        a = i*math.pi/4
        for da in (-.11, .11):
            maillage('Ouie', [P(a+da-.035,10.15,6.0), P(a+da+.035,10.15,6.0), P(a+da+.035,11.27,7.3), P(a+da-.035,11.27,7.3)], [(0,1,2,3)], 'trou')
    suie(boite('Tiroir', (0,YL-1.0,3.9), (14.0,14.0,2.4), 'tole_rouillee', .3), .5)
    for x in (-7.3,7.3):
        bloc('Glissiere', (x,YL,4.0), (.9,14.5,.7), 'fer_noir'); bloc('Patte_gl', (x,YL,5.3), (.9,3.0,2.6), 'fer_noir')
        v(tuple(V3((x+(.45 if x > 0 else -.45), YL, 5.2))), (1 if x > 0 else -1,0,0), .42, 'acier', 'carree')
    boite('Facade_tiroir', (0,YL-8.3,3.9), (14.8,.8,3.4), 'fer_noir', .25)
    for x in (-5.6,5.6): v((x,YL-8.7,3.9), -UY, .4, 'acier', 'fendue')
    tuyau('Patte_tirette', [(0,YL-8.6,4.4), (0,YL-9.8,4.2), (0,YL-9.8,2.8), (0,YL-8.6,2.7)], .45, 'acier_poli', lisse=False, n=6)
    tuyau('Tirette', [V3((2.0*math.sin(a), YL-9.8, 2.05+1.6*math.cos(a))) for a in np.linspace(0, 2*math.pi, 13)], .42, 'acier_poli', lisse=False, n=6, bouts=False)
    for i in range(5):   # cendre qui déborde du tiroir
        caillou((rnd.uniform(-5,5), YL-7.2+rnd.uniform(-.3,.6), 5.2), rnd.uniform(.9,1.3), 'cendre')
    lampe((0,YL,33), 90, (1.0,.45,.13), 10.0, parent=piv, ombre=True, groupe='braise')
    vapeur((0,YL,49.5), (0,0,1), .12, .05, .35, 'braises', .7, parent=piv)
    vapeur((0,YL,50), (0,0,1), .3, .1, .3, 'chaleur', parent=piv)
ancre('interaction', (0,YL-15.5,22.5), (0,-1,0), action='tiedir')
ancre('accroche', (0,-72,ZB-4), (0,-1,0), sorte='affiche')

cycle('repos', 1.3, lambda t: tourner(piv, z=4*onde(t)))
exporter(dict(titre='Lanterne du seuil', resume='la braise d’une maison de la Fonderie, au bout d’un bras de fer forgé : la seule lumière de la rue en Purge',
              fiche='docs/societe/fonderie/symboles-et-livrees.md'), au_sol=False, taille=(50, 76, 60))
