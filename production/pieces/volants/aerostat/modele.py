# Laveuse de Verrière « Sainte-Amarre » (BES-VOL-AEROSTAT) : ancienne nef-mère des clans du vent, 60 m x 14 m, six flèches à balais.
# Repère : proue vers -Y, z = 0 au bas des brosses (le vitrage qu'elle lave).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('aerostat', 'colosse', tol=.55)
rg = np.random.default_rng(417)
CZ = 1850.; YA, YB = -2900., 2880.

# ====================== lots : fers, têtes de rivets et touffes réunis par matière
class Lot:
    def __init__(s): s.d = {}
    def add(s, mat, V, F):
        d = s.d.setdefault(mat, ([], [])); n = len(d[0]); d[0].extend(V); d[1].extend([[n+i for i in f] for f in F])
    def fer(s, a, b, r, mat='fer_noir', n=4, r2=None, bouts=True):
        a, b = V3(a), V3(b); t = (b-a).normalized(); u = t.orthogonal().normalized(); v = t.cross(u); r2 = r if r2 is None else r2
        c = [u*math.cos(k*2*math.pi/n+.785)+v*math.sin(k*2*math.pi/n+.785) for k in range(n)]
        V = [a+q*r for q in c]+[b+q*r2 for q in c]; F = [(k, (k+1) % n, n+(k+1) % n, n+k) for k in range(n)]
        if bouts: F += [tuple(range(n-1, -1, -1)), tuple(range(n, 2*n))]
        s.add(mat, V, F)
    def riv(s, p, d, r=3., mat='bronze'):
        p = V3(p); d = V3(d).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); V = [p+(u*math.cos(k*1.2566)+v*math.sin(k*1.2566))*r-d*r*.3 for k in range(5)]+[p+d*r*.8]
        s.add(mat, V, [(k, (k+1) % 5, 5) for k in range(5)])
    def ligne(s, a, b, d, pas, r=3., mat='bronze'):
        a, b = V3(a), V3(b); k = max(1, int((b-a).length/pas))
        for i in range(k+1): s.riv(a.lerp(b, i/k), d, r, mat)
    def fin(s, nom, **at):
        for mat, (V, F) in s.d.items():
            o = maillage(nom+'_'+mat, [tuple(v) for v in V], F, mat, lisse=40.)
            for k, v in at.items(): o[k] = v
        s.d = {}
L = Lot()
_pris = pris
class pris(_pris):
    """les fers déjà en lot restent où ils sont ; ceux du bloc suivent le pivot"""
    def __enter__(s): L.fin('Fixe', suie=.4); return super().__enter__()
    def __exit__(s, *a): L.fin('Mobile_'+s.p.name, suie=.35); super().__exit__(*a)

# ====================== l'enveloppe : forme
def rayon(y):
    t = min(1., max(0., (y-YA)/(YB-YA)))
    if t < .40: q = math.sqrt(max(0., 1-((.40-t)/.40)**2))**.92
    else: q = max(0., 1-((t-.40)/.60)**2.15)**.82
    return max(28., 700.*q)
def creux(y): return lisse01(-2150, -1650, y)*(1-lisse01(150, 750, y))
def S(y, th, off=0., plis=True):
    """point de la toile. th : 0 au sommet, 90 vers +X (radians)"""
    r = rayon(y); rr = r
    if plis:
        b = (y-RY[0])/(RY[1]-RY[0]); f = b-math.floor(b)
        if RY[0] <= y <= RY[-1]: rr *= 1-.030*math.sin(math.pi*f)**.7
        rr *= 1-.012*abs(math.sin(th*8))
    k = creux(y)*lisse01(-.72, -.97, math.cos(th))
    return V3(((rr+off)*math.sin(th), y, CZ+(rr+off)*math.cos(th)+k*215.))
def Nn(y, th):
    a = S(y+2, th, 0, False)-S(y-2, th, 0, False); b = S(y, th+.01, 0, False)-S(y, th-.01, 0, False); return b.cross(a).normalized()
RY = list(np.linspace(-2500, 2300, 13))
TH = lambda d: math.radians(d)

# ---- toile : lés de matières différentes, un panneau ouvert sur le ballonnet 10
ys = sorted(set([YA, YA+25, YA+80, YA+170, YA+280]+list(np.linspace(RY[-1], YB, 7))))
for a, b in zip([ys[4]]+RY[:-1], RY+[]): ys += list(np.linspace(a, b, 7))
ys = sorted(set(round(float(y), 2) for y in ys)); NU = 64
toiles = {}
def ouvert(y, d): return RY[8] < y < RY[10] and 68 < d < 112
alea_les = rg.random((20, 8))
for j in range(len(ys)-1):
    ym = (ys[j]+ys[j+1])/2; bay = int(np.searchsorted(RY, ym))
    for i in range(NU):
        dm = (i+.5)*360/NU
        if ouvert(ym, dm): continue
        sec = int(dm//45); a = alea_les[bay, sec]; haut = math.cos(TH(dm)) > .1
        mat = 'zinc' if a < .62 else 'tole' if a < .84 else 'laine_laitier' if a < .93 else 'fer_blanc'
        if math.cos(TH(dm)) < -.75 and abs(ym+600) < 1900: mat = 'tole'
        V, F = toiles.setdefault((mat, haut), ([], []))
        n = len(V); V += [S(ys[j], TH(i*360/NU)), S(ys[j], TH((i+1)*360/NU)), S(ys[j+1], TH((i+1)*360/NU)), S(ys[j+1], TH(i*360/NU))]; F.append((n, n+1, n+2, n+3))
for (mat, haut), (V, F) in toiles.items():
    o = maillage('Toile', [tuple(v) for v in V], F, mat, lisse=50.); o['suie'] = .85 if haut else .4
tour('Pointe_avant', [(rayon(YA+40)+3, 0), (34, 46), (18, 80), (0, 86)], repere((0, YA+40, CZ), -UY), 'laiton_mat', 20)
tour('Pointe_arriere', [(rayon(YB-70)+2, 0), (30, 80), (0, 135)], repere((0, YB-70, CZ), UY), 'laiton_mat', 16)

# ---- côtes : cerces de laiton, lisses de fer, noeuds de bronze
def cerce(y, r, mat, n=48, off=2.):
    pts = [S(y, TH(i*360/n), off, False) for i in range(n+1)]
    tuyau('Cote', pts, r, mat, lisse=False, n=5, bouts=False)
for k, y in enumerate(RY):
    cerce(y, 10., 'laiton' if k % 2 == 0 else 'laiton_mat')
    for i in range(32):
        th = TH(i*11.25+5.6); L.riv(S(y, th, 12, False), Nn(y, th), 4.2, 'bronze')
for y in (-2730, 2560): cerce(y, 7., 'bronze', 64)
for i in range(16):
    th = TH(i*22.5); yy = [YA+30, YA+120, YA+250]+list(np.linspace(RY[0], RY[-1], 25))+[2450, 2650, YB-20]
    seg_ = []
    for y in yy:
        if ouvert(y, i*22.5 % 360):
            if len(seg_) > 1: tuyau('Lisse', seg_, 5., 'fer_noir', lisse=False, n=5)
            seg_ = []; continue
        seg_.append(S(y, th, 1.5, False))
    if len(seg_) > 1: tuyau('Lisse', seg_, 5., 'fer_noir', lisse=False, n=5)
    for y in RY:
        if not ouvert(y+1, i*22.5) and i % 2 == 0: tour('Noeud', [(13, -3), (13, 6), (8, 12), (0, 13)], repere(S(y, th, 6, False), Nn(y, th)), 'bronze', 5)

# ---- la baie ouverte : ballonnet d'étain à côtes, treillis, soupape, manomètre, purge
y0, y1 = RY[8], RY[10]
pts = [(0., 0.)]
for k in range(2):
    ya = RY[8+k]+18; yb = RY[9+k]-18
    prof = [(0, ya), (rayon(ya)-130, ya)]
    for i in range(1, 12):
        y = ya+(yb-ya)*i/12; prof.append((rayon(y)-92-(14 if i % 2 else 0), y))
    prof += [(rayon(yb)-130, yb), (0, yb)]
    nb_ = len(prof)
    o = tour('Ballonnet', prof, repere((0, 0, CZ), UY), 'toile', 48, mod=lambda a, k, nb_=nb_: np.where((k > 1) & (k < nb_-2), -34.*(1-np.abs(np.sin(a*8))**.5), 0.)); o['suie'] = .5
    # filet de retenue : cordes en losange devant le ballonnet
    for d0 in (60, 76, 92, 108):
        for sens in (1, -1):
            tuyau('Filet', [S(ya+(yb-ya)*i/8, TH(d0+sens*(i/8-.5)*44), -62, False) for i in range(9)], 3.2, 'mailles', lisse=False, n=3, bouts=False)
for y in (RY[8]+40, RY[9]-40, RY[9]+40, RY[10]-40):
    for d in (45, 135, 225, 315):
        p_ = S(y, TH(d), 0, False); L.fer(V3((0, y, CZ)).lerp(p_, (rayon(y)-125)/rayon(y)), p_.lerp(V3((0, y, CZ)), .0), 4., 'acier')
def arc_(y, d0, d1, r, mat='acier', off=-14.):
    tuyau('Arceau', [S(y, TH(d), off, False) for d in np.linspace(d0, d1, 9)], r, mat, lisse=False, n=6)
for y in (RY[8], RY[9], RY[10]): arc_(y, 0, 360 if False else 180, 6.)
for d in (68, 90, 112):
    L.fer(S(y0, TH(d), -14, False), S(y1, TH(d), -14, False), 5., 'acier', 6)
for a, b in ((RY[8], RY[9]), (RY[9], RY[10])):
    L.fer(S(a, TH(68), -14, False), S(b, TH(112), -14, False), 1.6, 'acier_poli'); L.fer(S(a, TH(112), -14, False), S(b, TH(68), -14, False), 1.6, 'acier_poli')
# bord du panneau rabattu : lisière boulonnée et toile roulée
for d in (68, 112):
    pts_ = [S(y, TH(d), 3, True) for y in np.linspace(y0, y1, 12)]; tuyau('Liseret', pts_, 7., 'laiton_mat', lisse=False, n=6)
    for y in np.linspace(y0+20, y1-20, 14): L.riv(S(y, TH(d), 11, True), Nn(y, TH(d)), 4.5, 'acier')
tuyau('Toile_roulee', [S(y, TH(118), 22) for y in np.linspace(y0+15, y1-15, 10)], 24., 'toile', lisse=False, n=8)
for y in np.linspace(y0+60, y1-60, 4): tuyau('Sangle', [S(y, TH(d), 24+22*abs(d-118 < 0)) for d in (108, 116, 122, 128)], 3., 'mailles', n=4); L.fer(S(y, TH(108), 2), S(y, TH(118), 22), 3, 'mailles')
pm = S(RY[9], TH(80), -30, False); cadran(repere(pm+V3((8, 0, 0)), UX), 30, 16, 12, 7, animer=(.05, .7)); barre('Tige_mano', pm, S(RY[9], TH(80), -100, False), 6, 'laiton')
conduite([S(RY[9], TH(80), -40, False), S(RY[9]+30, TH(96), -30, False), S(RY[9]+30, TH(110), 8, False), S(RY[9]+30, TH(118), 45, False)], 6, 'cuivre')
robinet(S(RY[9]+30, TH(110), 8, False), V3((-1, 0, -1)).normalized(), UX, 6)

# ---- soupapes de crête : une par ballonnet, et la grande vanne
for k in range(12):
    y = (RY[k]+RY[k+1])/2; th = TH(4 if k % 2 else -4); p = S(y, th, -4, False); n = Nn(y, th)
    g = 1.9 if k == 5 else 1.
    F = repere(p, n); tour('Soupape', arrondir([(34*g, 0), (34*g, 10*g), (18*g, 16*g), (16*g, 36*g), (27*g, 40*g), (27*g, 52*g), (8*g, 58*g), (0, 58*g)], 2), F, 'laiton' if k != 9 else 'cuivre', 8)
    for a_ in range(6): L.riv(F@V3((27*g*math.cos(a_), 27*g*math.sin(a_), 10*g)), n, 4., 'acier')
    a = F@V3((0, 0, 58*g)); L.fer(a, a+V3((0, 0, 22*g)), 3, 'acier'); L.fer(a+V3((-6, -30*g, 24*g)), a+V3((-6, 40*g, 17*g)), 4, 'fer_noir'); tour('Contrepoids', [(0, -9*g), (11*g, -6*g), (11*g, 6*g), (0, 9*g)], repere(a+V3((-6, 40*g, 17*g)), UY), 'fonte', 10)
    if k in (2, 5, 9): vapeur(a+V3((0, 0, 20)), n, debit=.3, taille=.35, vitesse=.8, rythme=.13+k*.01)
# câble de tirage de la grande vanne et ligne de vie des gréeurs, sur chandeliers
crete = [S(y, TH(9), 70, False) for y in np.linspace(-2450, 2250, 30)]
tuyau('Ligne_de_vie', crete, 2.6, 'acier_poli', lisse=False, n=4)
for y in np.linspace(-2450, 2250, 30)[::2]: L.fer(S(y, TH(9), -3, False), S(y, TH(9), 74, False), 4., 'fer_noir', 5)

# ---- rustines de clans différents, cousues et rivetées
def rustine(y, d, ly, ld, mat, off=6., suie=.4):
    nu_, nv_ = 6, 6; rot = rg.uniform(-.12, .12); G = []
    for i in range(nu_+1):
        for j in range(nv_+1):
            a = i/nu_-.5; b = j/nv_-.5; yy = y+a*ly+b*ly*rot; dd = d+b*ld-a*ld*rot; G.append(S(yy, TH(dd), off))
    F = [((i*(nv_+1)+j), (i*(nv_+1)+j+1) , ((i+1)*(nv_+1)+j+1), ((i+1)*(nv_+1)+j)) for i in range(nu_) for j in range(nv_)]
    o = maillage('Rustine', [tuple(v) for v in G], [tuple(f) for f in F] if ld > 0 else F, mat, lisse=60.); o['suie'] = suie
    bord = [(a/8-.5, -.5) for a in range(8)]+[(.5, b/8-.5) for b in range(8)]+[(.5-a/8, .5) for a in range(8)]+[(-.5, .5-b/8) for b in range(8)]
    for a, b in bord:
        a *= .9; b *= .9; yy = y+a*ly+b*ly*rot; dd = d+b*ld-a*ld*rot; L.riv(S(yy, TH(dd), off+1), Nn(yy, TH(dd)), 3.6, 'acier')
for y, d, ly, ld, mat in ((-1750, 62, 250, 17, 'tole_rouillee'), (-1600, 74, 140, 10, 'cuivre'), (-300, -70, 330, 20, 'peinture_verte'), (820, 48, 220, 14, 'peinture_creme'),
        (1350, -96, 260, 22, 'tole_rouillee'), (-2250, -48, 200, 24, 'peinture_rouge'), (400, 100, 180, 12, 'toile'), (1900, 40, 210, 26, 'cuivre'), (-900, 30, 190, 11, 'toile'),
        (150, -40, 240, 15, 'tole_rouillee'), (-1250, -108, 170, 12, 'peinture_creme'), (1150, 122, 250, 18, 'peinture_verte'), (-2050, 105, 190, 20, 'tole_rouillee')):
    rustine(y, d, ly, ld, mat)

# ---- coulures de suie du dos : elles partent des soupapes et descendent le long des côtes
for k in range(14):
    y = RY[k % 12]+rg.uniform(25, 120); c = 1 if k % 2 else -1; d1 = rg.uniform(42, 72); w = rg.uniform(14, 34)
    G = []
    for i in range(7):
        t = i/6; d = 3+(d1-3)*t
        for e in (-1, 1): G.append(S(y+e*w*(1-t*.85)+14*math.sin(t*7+k), TH(c*d), 2.2))
    o = maillage('Coulure', [tuple(v) for v in G], [(2*i, 2*i+1, 2*i+3, 2*i+2) if c < 0 else (2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(6)], 'bitume' if k % 3 else 'cendre', lisse=60.); o['suie'] = .9

# ---- livrée : bande bleue du clan sous le maître-couple, puis le nom peint sur les deux flancs
def bande(d0, d1, mat, ya, yb, off):
    yy = np.linspace(ya, yb, max(12, int(abs(yb-ya)/70))); G = [S(y, TH(d0+(d1-d0)*j/3), off) for y in yy for j in range(4)]
    F = [(i*4+j, i*4+j+1, (i+1)*4+j+1, (i+1)*4+j) if d1 > d0 else (i*4+j, (i+1)*4+j, (i+1)*4+j+1, i*4+j+1) for i in range(len(yy)-1) for j in range(3)]
    maillage('Livree', [tuple(v) for v in (G if abs(off-11.5) > .1 else [S(y, TH(d0+(d1-d0)*j/3), off, False) for y in yy for j in range(4)])], F, mat, lisse=60.)
bande(100, 112, 'peinture_bleue', -2620, 2200, 3.5); bande(-100, -112, 'peinture_bleue', -2620, 2200, 3.5)
bande(114, 117, 'peinture_creme', -2580, 2100, 3.5); bande(-114, -117, 'peinture_creme', -2580, 2100, 3.5)
def peint(txt, y, d, h, mat, cote, off=8.):
    o = texte(txt, Matrix.Identity(4), h, mat, ep=.01); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    V = [v.co.copy() for v in me.vertices]; me.calc_loop_triangles(); T = [tuple(t.vertices) for t in me.loop_triangles if me.polygons[t.polygon_index].normal.z > .5]
    W = []; F = []
    def proj(u, v): yy = y+cote*u; dd = cote*(d-math.degrees(v/rayon(yy))); return tuple(S(yy, TH(dd), off, False))
    def decoupe(a, b, c, k):
        if k and max((a-b).length, (b-c).length, (c-a).length) > 45:
            ab, bc, ca = (a+b)/2, (b+c)/2, (c+a)/2
            for t in ((a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca)): decoupe(*t, k-1)
            return
        n = len(W); W.extend([proj(q.x, q.y) for q in (a, b, c)]); F.append((n, n+1, n+2))
    for t in T: decoupe(V[t[0]], V[t[1]], V[t[2]], 4)
    maillage('Nom_peint', W, F, mat, lisse=60.)
for c in (1, -1):
    bande(c*74, c*101, 'peinture_creme', -1700, -100, 11.5) if c > 0 else bande(-74, -101, 'peinture_creme', -1700, -100, 11.5)
    bande(c*68.5, c*95, 'peinture_creme', -2400, -1900, 11.5)
    for y in np.linspace(-1680, -120, 22):
        for d in (75.5, 99.5): L.riv(S(y, TH(c*d), 13, False), Nn(y, TH(c*d)), 5, 'acier')
    peint('SAINTE-AMARRE', -900, 84, 190, 'encre', c, 12.5)
    peint('III', -2150, 82, 240, 'encre_rouge', c, 12.5)
    peint('PROPRIÉTÉ DE LA FONDERIE', -880, 96, 64, 'encre', c, 12.5)
o = None

# ---- empennage : quatre plans à nervures, gouvernes mobiles (la quille arrière est courte)
gouvernes = {}
def plan(nom, dirn, y_av, y_bf, haut, mat, rep=0):
    u = V3(dirn).normalized(); o0 = V3((0, 0, CZ))
    def P(y, h): return o0+V3((0, y, 0))+u*h
    r = lambda y: rayon(y)-25
    bord = [(y_av, r(y_av)), (y_av+260, r(y_av)+haut*.55), (y_av+520, haut+r(y_bf)*.35), (y_bf, haut+r(y_bf)*.3), (y_bf, r(y_bf))]
    mid = [(y, r(y)) for y in np.linspace(y_bf, y_av, 7)[1:-1]]
    n = V3((0, 1, 0)).cross(u).normalized(); Mx = base3(o0, UY, n)
    if (Mx.to_3x3()@UY).dot(u) < 0: Mx = base3(o0, UY, -n)
    ctr = [(y, h) for y, h in bord]+[(y, h) for y, h in mid]
    o = plaque('Plan_'+nom, [ctr], 9., Mx, mat, biseau=2.); o['suie'] = .7
    for c in (1, -1):
        e = n*c*5
        for a, b in zip(bord[:4], bord[1:]): L.fer(P(*a), P(*b), 8., 'laiton_mat', 6)
        for k in range(5):
            t = (k+.6)/5.4; y = y_av+(y_bf-y_av)*t; h1 = np.interp(y, [y_av, y_av+260, y_av+520, y_bf], [r(y_av), r(y_av)+haut*.55, haut+r(y_bf)*.35, haut+r(y_bf)*.3])
            L.fer(P(y, r(y))+e, P(y, h1)+e, 4.5, 'fer_noir')
            L.ligne(P(y+16, r(y)+40)+e, P(y+16, h1-30)+e, n*c, 62, 3.2)
    for k in range(3):
        y = y_av+200+k*170; h = haut*.75+r(y)*.2
        L.fer(P(y, h), S(y-140, math.atan2(u.x, u.z)+.55, -2, False), 1.8, 'acier_poli'); L.fer(P(y, h), S(y-140, math.atan2(u.x, u.z)-.55, -2, False), 1.8, 'acier_poli')
    # gouverne
    h0, h1 = r(y_bf)+10, haut+r(y_bf)*.3-10
    g = pivot('gouverne_'+nom, P(y_bf+16, (h0+h1)/2), None, u)
    with pris(g):
        plaque('Gouverne_'+nom, [[(y_bf+14, h0+40), (y_bf+210, h0+90), (y_bf+250, h1-60), (y_bf+200, h1), (y_bf+14, h1)]], 7., Mx, mat if not rep else 'peinture_rouge', biseau=1.5)
        tuyau('Axe_gouv', [P(y_bf+14, h0-25), P(y_bf+14, h1+10)], 9., 'acier', lisse=False, n=8)
        for k in range(4):
            h = h0+70+(h1-h0-120)*k/3
            for c in (1, -1): L.fer(P(y_bf+14, h)+n*c*5, P(y_bf+215, h+8)+n*c*5, 3.5, 'fer_noir')
        barre('Guignol', P(y_bf+40, h0+80)-n*45, P(y_bf+40, h0+80)+n*45, 5, 'bronze', n=8)
    for h in (h0+60, (h0+h1)/2, h1-40): tour('Charniere', [(0, -16), (15, -16), (15, 16), (0, 16)], repere(P(y_bf+12, h), u), 'bronze', 10)
    for c in (1, -1): L.fer(P(y_bf+40, h0+80)+n*c*45, P(y_av+350, r(y_av+350)+8)+n*c*22, 1.6, 'acier')
    gouvernes[nom] = g
plan('dorsal', (0, 0, 1), 1750, 2660, 820, 'zinc', 1)
plan('droit', (1, 0, -.04), 1850, 2680, 660, 'zinc')
plan('gauche', (-1, 0, -.04), 1850, 2680, 660, 'tole')
plan('ventral', (0, 0, -1), 2150, 2680, 430, 'tole')
# feu de poupe
tour('Culot_disque', [(0, 7), (7, 7), (7, 10), (0, 10)], repere((0, YB+62, CZ), UY), 'laiton', 10); lampe_ampoule((0, YB+62, CZ), (0, 1, 0), 9, puissance=90, couleur=(1., .3, .12), portee=14)
L.fin('Enveloppe', suie=.55)

# ====================== la quille : poutre suspendue qui porte tout
KY0, KY1 = -2050., 1750.; KZ0, KZ1 = 852., 940.; KX = 190.
stations = list(np.linspace(KY0, KY1, 17))
for sx in (-1, 1):
    for z in (KZ0, KZ1):
        L.fer((sx*KX, KY0, z), (sx*KX, KY1, z), 9., 'fer_noir', 6)
    for i, y in enumerate(stations):
        L.fer((sx*KX, y, KZ0), (sx*KX, y, KZ1), 6.)
        if i < len(stations)-1:
            a, b = (KZ0, KZ1) if i % 2 == 0 else (KZ1, KZ0); L.fer((sx*KX, y, a), (sx*KX, stations[i+1], b), 4.5)
        for z in (KZ0, KZ1):
            L.riv((sx*(KX+10), y-12, z), (sx, 0, 0), 4.5); L.riv((sx*(KX+10), y+12, z), (sx, 0, 0), 4.5)
for i, y in enumerate(stations):
    for z in (KZ0, KZ1): L.fer((-KX, y, z), (KX, y, z), 5.5)
    if i < len(stations)-1: L.fer((-KX, y, KZ0), (KX, stations[i+1], KZ0), 3.5)
# pattes de cordage : suspentes et contreventements jusqu'aux côtes de la toile
def attache(y, d):
    p = S(y, TH(d), 0, False); tour('Cosse', [(16, -4), (16, 8), (7, 14), (0, 14)], repere(p, Nn(y, TH(d))), 'bronze', 8); return p
for k, y in enumerate(RY[1:11]):
    for sx in (-1, 1):
        a = attache(y, sx*(132 if k % 3 else 141)); ky = min(KY1, max(KY0, y+rg.uniform(-60, 60)))
        L.fer((sx*KX, ky, KZ1), a, 4.5, 'fer_noir', 5)
        b = attache(y, sx*118); ky2 = min(KY1, max(KY0, y+(240 if k % 2 else -240)))
        L.fer((sx*KX, ky2, KZ1), b, 1.9, 'acier_poli')
        m = V3((sx*KX, ky, KZ1)).lerp(a, .16); tour('Ridoir', [(0, -16), (7, -13), (7, 13), (0, 16)], repere(m, a-V3((sx*KX, ky, KZ1))), 'laiton_mat', 8)
# noeuds de clan : filins noués et pendants, que personne n'a osé couper
for y, sx, l in ((-1180, 1, 330), (-640, 1, 250), (260, -1, 380), (1120, -1, 290), (1500, 1, 210)):
    p = V3((sx*KX, y, KZ0))
    q = p+V3((sx*30, 14, -l))
    tuyau('Filin', [p, p+V3((sx*26, 4, -l*.45)), q], 3.4, 'mailles', n=5)
    for t in (.55, .72, .9): tour('Noeud_clan', [(0, -10), (8, -6), (10, 0), (8, 6), (0, 10)], repere(p.lerp(q, t)+V3((sx*4, 0, 0)), (0, .2, 1)), 'toile', 8)
    for c in (-6, 0, 6): L.fer(q+V3((0, 0, 4)), q+V3((c, c*.6, -34)), 1.4, 'mailles')
# passerelle de quille (caillebotis) derrière la nacelle, garde-corps et échelle
for y in np.arange(360, 1720, 34): L.fer((-150, y, KZ1+8), (150, y, KZ1+8), 4., 'plaque_sol')
for sx in (-1, 1):
    L.fer((sx*150, 340, KZ1+6), (sx*150, 1730, KZ1+6), 7.)
    for y in np.arange(360, 1740, 172): L.fer((sx*165, y, KZ1), (sx*165, y, KZ1+110), 4.5)
    L.fer((sx*165, 360, KZ1+110), (sx*165, 1736, KZ1+110), 5., 'laiton_mat', 6); L.fer((sx*165, 360, KZ1+60), (sx*165, 1736, KZ1+60), 2.4)
L.fin('Quille', suie=.4)

# ====================== la nacelle vitrée
NY = [-2120, -2040, -1880, -1680, -1440, -1200, -960, -720, -480, -240, 0, 200, 330]
def nw(y): return 230*min(1., .34+.66*math.sqrt(max(0, min(1, (y+2140)/560))))*(1 if y < 100 else 1-.16*(y-100)/230)
def nsec(y):
    w = nw(y); zb = KZ1-8+70*max(0, (-1800-y)/320); zt = 1352
    return [V3((x, y, z)) for x, z in ((w*.62, zb), (w, zb+105), (w*1.04, zb+120), (w*.93, zt-55), (w*.6, zt), (-w*.6, zt), (-w*.93, zt-55), (-w*1.04, zb+120), (-w, zb+105), (-w*.62, zb))]
SEC = [nsec(y) for y in NY]
def quad(mat, pts, suie=.35):
    o = maillage('Panneau_nac', [tuple(p) for p in pts], [tuple(range(len(pts)))], mat, lisse=30.); o['suie'] = suie; return o
for i in range(len(NY)-1):
    a, b = SEC[i], SEC[i+1]
    for k in range(10):
        j = (k+1) % 10; q = [a[k], a[j], b[j], b[k]]
        vitre = k in (2, 6)
        if vitre:
            c = sum(q, V3())/4; allume = rg.random() < .55
            quad('lueur' if (allume and i % 4 == 0) else 'verre' if i < 4 or i in (6, 7) else 'vitre_sale', q)
            # petits bois
            L.fer(q[0].lerp(q[3], .5), q[1].lerp(q[2], .5), 3.5, 'laiton_mat')
            L.fer(q[0].lerp(q[1], .62), q[3].lerp(q[2], .62), 3.5, 'laiton_mat'); L.fer(q[0].lerp(q[1], .3), q[3].lerp(q[2], .3), 3.5, 'fer_noir')
            for t_ in (.25, .75): L.fer(q[0].lerp(q[3], t_), q[1].lerp(q[2], t_), 2.6, 'fer_noir')
        else:
            mat = {0: 'tole', 8: 'tole', 9: 'plaque_sol', 1: 'laiton_mat', 7: 'laiton_mat', 3: 'peinture_verte', 5: 'peinture_verte', 4: 'tole'}[k]
            if k in (0, 8) and rg.random() < .2: mat = 'tole_rouillee'
            if k == 9: mat = 'tole'
            quad(mat, q)
    for k in (1, 2, 3, 6, 7, 8):
        L.fer(a[k], b[k], 6.5, 'laiton' if k in (2, 7) else 'fer_noir', 6)
        d = V3((1 if a[k].x > 0 else -1, 0, 0)); L.ligne(a[k]+d*8, b[k]+d*8, d, 56, 3.)
for i, s in enumerate(SEC):
    for k in range(10): L.fer(s[k], s[(k+1) % 10], 8. if i in (0, len(SEC)-1) else 5.5, 'fer_noir', 6)
quad('tole', SEC[0][::-1]); quad('tole', SEC[-1])
# suspentes du toit de nacelle
for y in NY[1:-1:2]:
    for sx in (-1, 1): L.fer((sx*nw(y)*.6, y, 1350), S(y, TH(180-sx*9), 0, False), 7., 'fer_noir', 6)
# porte arrière, hublots d'étrave
boite('Porte_nac', (0, 334, 1100), (130, 8, 250), 'peinture_rouge', 2)
for z in (1010, 1190): L.fer((-60, 341, z), (-20, 341, z), 4, 'acier')
tour('Hublot_porte', [(30, 0), (30, 7), (22, 7), (22, 2), (0, 4)], repere((0, 338, 1170), UY), 'laiton', 14)
for x in (-55, 0, 55):
    tour('Hublot', [(24, 0), (24, 8), (18, 10), (17, 3)], repere((x, -2119, 1140+abs(x)*.3), -UY), 'laiton', 14); tour('Verre_h', [(18, 4), (0, 7)], repere((x, -2119, 1140+abs(x)*.3), -UY), 'lueur', 14)
plaque_id((0, -2119.9, 1060), -UY, [('BES-VOL-AEROSTAT III', 6), ('PROPRIÉTÉ DE LA FONDERIE', 5)], 120, 26)
L.fin('Nacelle')
for y in (-1700, -900, -100): lampe((0, y, 1290), 110, portee=8, groupe='logis')

# ---- l'intérieur : deux piles de cames, barillet et turbine ; les batteries
for sx in (-1, 1):
    c = V3((sx*92, -1620, 928))
    barre('Arbre_cames', c, c+UZ*300, 7, 'acier', n=8)
    for k in range(12):
        z = 24+k*21; e = 9*math.sin(k*1.7+sx)
        tour('Came', [(10, -3), (38+e*.4, -3), (38+e*.4, 3), (10, 3)], Matrix.Translation(c+UZ*z), 'laiton' if k % 3 else 'bronze', 14, mod=lambda a, i, k=k: 7*np.cos(a-k*.8))
    L.fer(c+V3((sx*-55, -40, 0)), c+V3((sx*-55, -40, 300)), 5.)
    for z in (30, 150, 270): L.fer(c+V3((-sx*55, -40, z)), c+V3((-sx*8, 0, z)), 3., 'bronze')
train('Barillet', repere((-70, -1462, 1030), -UY), [(.8, 14, 48, 0)], .35)
for p in ((-70, -1462, 1030), (-45.2, -1462, 1030)): pass
for x, z in ((-70, 1030), (-45.2, 1030)): L.fer((x, -1470, z), (x, -1440, z), 3, 'acier', 6); L.fer((x, -1442, z), (x, -1442, 928), 4, 'fonte')
tour('Barillet_tambour', arrondir([(0, 0), (30, 0), (30, 42), (0, 42)], 3), repere((-45.2, -1462, 1030), UY), 'bronze', 18)
# batteries nickel-fer : quatre rangs de bacs sur châssis, barres de cuivre, isolateurs de porcelaine
for j, y in enumerate(np.arange(-620, 120, 74)):
    for x in (-130, -65, 65, 130):
        boite('Bac', (x, y, 1010), (50, 60, 110), 'fer_noir' if (j+int(x)) % 7 else 'tole_rouillee', 3)
        for dx in (-13,): tour('Borne', [(7, 0), (7, 8), (4, 9), (4, 18), (0, 19)], repere((x+dx, y, 1063), UZ), 'porcelaine', 6)
        L.fer((x-13, y, 1080), (x-13, y+74 if j < 9 else y, 1080), 2.6, 'cuivre', 6)
L.fin('Interieur')
# galerie de cable 110 V vers les moteurs
for sx in (-1, 1):
    flexible([(sx*130, 60, 1080), (sx*205, 300, 960), (sx*195, 900, 900), (sx*195, 1500, 930), (sx*230, 1560, 1150)], 9, 'fer_noir', pas=54)

# ====================== l'eau, le lest, la neige
F_ = repere((0, 560, 770), UY)
tour('Cuve_eau', arrondir([(0, 0), (50, 8), (74, 30), (74, 350), (50, 372), (0, 380)], 4), F_, 'cuivre', 28)
for z in (60, 190, 320):
    tour('Cercle_cuve', [(74, z-9), (80, z-9), (80, z+9), (74, z+9)], F_, 'laiton_mat', 28)
    for sx in (-1, 1): L.fer((sx*60, 560+z, 815), (sx*KX, 560+z, KZ0), 7., 'fer_noir', 6)
    L.fer((-KX, 560+z, KZ0), (KX, 560+z, KZ0), 6.)
tour('Trou_cuve', [(24, 0), (24, 12), (0, 16)], repere((0, 700, 841), UZ), 'laiton', 16); couronne_vis(repere((0, 700, 853), UZ), 17, 5, 3.)
cadran(repere((70, 660, 780), UX), 20, 6, 5, 3.2, animer=(.04, .9))
vapeur((0, 700, 868), UZ, debit=.5, taille=.3, vitesse=.6)
# pompe, descente et rampe à jets en travers du peigne
conduite([(0, 570, 700), (0, 520, 690), (0, 480, 640), (0, 480, 470)], 9, 'cuivre', coude=20); robinet((0, 480, 560), UZ, (1, 0, 0), 9)
tuyau('Rampe', [(-500, 480, 470), (500, 480, 470)], 11, 'cuivre', lisse=False, n=10)
for x in np.arange(-480, 481, 80):
    tour('Buse', [(9, 0), (7, 14), (3, 24), (0, 22)], repere((x, 486, 466), (0, .5, -1)), 'laiton', 8)
for x in (-440, -260, -90, 90, 260, 440): vapeur((x, 500, 440), (0, .5, -1), debit=.25, taille=.15, vitesse=2., genre='goutte')
for x in (-500, 500): tour('Bouchon', [(0, -4), (15, -4), (15, 14), (0, 18)], repere((x, 480, 470), (1 if x > 0 else -1, 0, 0)), 'laiton', 8)
for x in (-430, -200, 200, 430):
    L.fer((x, 480, 470), (x*.42, 480, KZ0), 5.); L.fer((x, 480, 470), (x*.42, 720, KZ0), 2.4, 'acier')
# goulotte en auge sous la rampe, vis sans fin remontant la neige vers les caisses
def auge(a, b, w, h, mat):
    a, b = V3(a), V3(b); tuyau_ = balayage('Goulotte', [a, b], [(-w, h), (-w, 0), (-w*.5, -h*.5), (w*.5, -h*.5), (w, 0), (w, h), (w-5, h), (w-5, 3), (0, -h*.5+6), (-w+5, 3), (-w+5, h)], mat); return tuyau_
auge((-520, 640, 350), (520, 640, 325), 34, 34, 'cuivre')
for x in (-470, -230, 230, 470):
    L.fer((x, 640, 350), (x, 480, 470), 4.); L.fer((x, 640, 350), (x*.4, 640, KZ0), 2.4, 'acier')
a, b = V3((500, 660, 320)), V3((250, 1010, 1085))
tuyau('Vis_carter', [a, a.lerp(b, .34)], 27, 'tole', lisse=False, n=14); tuyau('Vis_carter', [a.lerp(b, .66), b], 27, 'tole', lisse=False, n=14)
u = (b-a).normalized(); e1 = u.orthogonal().normalized(); e2 = u.cross(e1); Lg = (b-a).length
tuyau('Vis_helice', [a+u*s+(e1*math.cos(s/13)+e2*math.sin(s/13))*20 for s in np.linspace(Lg*.3, Lg*.7, 90)], 4, 'acier_poli', lisse=False, n=5)
barre('Vis_ame', a, b+u*30, 6, 'acier')
for t in (.34, .5, .66):
    q = a.lerp(b, t); tour('Bague_vis', [(27, -5), (33, -5), (33, 5), (27, 5)], repere(q, u), 'bronze', 14)
for k in (-1, 1): L.fer(a.lerp(b, .34)+e1*k*30, a.lerp(b, .66)+e1*k*30, 4.)
L.fer(a.lerp(b, .34), (KX, 800, KZ0), 5); L.fer(a.lerp(b, .66), (KX, 930, KZ0), 5)
tour('Moteur_vis', arrondir([(0, 0), (34, 0), (34, 70), (20, 84), (0, 84)], 3), repere(b+u*20, u), 'fonte', 16)
for sx, nom in ((1, 'N 1'), (-1, 'N 2')):
    c = V3((sx*255, 1090, 1010))
    boite('Caisse_neige', c, (150, 150, 130), 'tole_rouillee' if sx < 0 else 'tole', 4)
    for z in (-60, 0, 60): boite('Frette', c+UZ*z, (160, 160, 9), 'fer_noir', 1.5)
    for dx in (-70, 70):
        for dy in (-70, 70): L.fer(c+V3((dx*1.1, dy*1.1, -68)), c+V3((dx*1.1, dy*1.1, 68)), 5.)
    for y in np.linspace(-66, 66, 5):
        for z in (-60, 0, 60): L.riv(c+V3((sx*81, y, z)), (sx, 0, 0), 3.5)
    o = tour('Neige_sale', [(72, 0), (50, 16), (22, 28), (0, 30)], repere(c+UZ*63, UZ), 'cendre', 14, mod=lambda a, k: 8*np.sin(a*3+k))
    for j in range(1 if sx > 0 else 2): boite('Marque', c+V3((sx*76, -14+j*28, 28)), (4, 12, 44), 'peinture_creme', 1)
    L.fer((sx*KX, 1020, KZ1), c+V3((-sx*20, -70, -65)), 7); L.fer((sx*KX, 1160, KZ1), c+V3((-sx*20, 70, -65)), 7)
    L.fer((sx*KX, 1090, KZ0), c+V3((sx*40, 0, -64)), 5)
# bouteilles de gaz comprimé, l'équilibre de la nef
for k, y in enumerate((-1850, -1560, -1270)):
    for sx in (-1, 1):
        o = tour('Bouteille', arrondir([(0, 0), (30, 6), (38, 30), (38, 225), (26, 252), (9, 262), (9, 280), (0, 280)], 3), repere((sx*145, y, 800), UY), 'peinture_rouge' if (k+sx) % 3 == 0 else 'fonte', 10)
        for z in (70, 190):
            tour('Sangle_b', [(38, z-7), (42, z-7), (42, z+7), (38, z+7)], repere((sx*145, y, 800), UY), 'laiton_mat', 14); L.fer((sx*145, y+z, 836), (sx*KX, y+z, KZ0), 5)
        tour('Pointeau', [(9, 0), (9, 10), (4, 12), (4, 28), (0, 28)], repere((sx*145, y+270, 806), UZ), 'bronze', 8); tour('Molette_b', [(10, 20), (12, 23), (10, 26), (0, 26)], repere((sx*145, y+270, 806), UZ), 'peinture_rouge', 8)
conduite([(145, -1576, 815), (145, -1576, 838), (60, -1530, 838), (60, -1480, 960)], 5, 'cuivre')
L.fin('Lest')

# ====================== le peigne : six flèches, tambours, contrepoids, brosses
fleches = []; brosses = []
def cable(A, B, pa, pb, r=2.2):
    """câble tendu entre deux pièces mobiles : deux brins qui se recouvrent"""
    A, B = V3(A), V3(B); d = B-A
    a = barre('Cable_a', A, A+d*.66, r, 'acier_poli', n=5); b = barre('Cable_b', B, B-d*.66, r*.85, 'acier_poli', n=5)
    bpy.context.view_layer.update()
    viser([a], pa, A, pb, B); viser([b], pb, B, pa, A)
quille = pivot('quille', (0, 0, KZ1))
stat = [(-1500, -430), (-920, 90), (-350, -255), (190, 260), (860, -85), (1440, 430)]
for k, (y, bx) in enumerate(stat):
    sx = 1 if bx > 0 else -1
    H = V3((bx*.42, y, 815)); B = V3((bx, y+310, 165))
    p = pivot('fleche%d' % (k+1), H, None, (1, 0, 0), x=(0, 1, 0))
    d = (B-H); l = d.length; u = d/l; side = u.cross(UY).normalized()
    if side.x < 0: side = -side
    fw = side.cross(u).normalized()
    if fw.y > 0: fw = -fw
    for c in (-1, 1): tour('Palier_fleche', arrondir([(0, -11), (26, -11), (26, 11), (0, 11)], 2), repere(H+UX*c*36, UX), 'bronze', 9)
    for c in (-1, 1): L.fer(H+UX*c*36, V3((H.x+c*36, y-30, KZ0)), 9., 'fonte', 6); L.fer(H+UX*c*36, V3((H.x+c*36, y+50, KZ0)), 7., 'fonte', 6); L.fer((-KX, y-30, KZ0), (KX, y-30, KZ0), 6); L.fer((-KX, y+50, KZ0), (KX, y+50, KZ0), 6)
    with pris(p):
        barre('Axe_fleche', H-UX*56, H+UX*56, 9, 'acier_poli', n=10)
        for c in (-1, 1): L.riv(H+UX*c*57, UX*c, 6., 'laiton')
        # flèche en treillis effilé, trois membrures
        def sec(t):
            q = H+d*t; w = 46*(1-t)+16
            return [q+side*w+fw*w*.6, q-side*w+fw*w*.6, q-fw*w*.9]
        N_ = 7
        for c in range(3): L.fer(sec(0)[c], sec(1)[c], 10.5, 'peinture_rouge' if k in (1, 4) else 'acier', 5, r2=8.)
        for i in range(N_+1):
            s = sec(i/N_)
            for c in range(3): L.fer(s[c], s[(c+1) % 3], 3.4, 'fer_noir')
            if i < N_:
                t_ = sec((i+1)/N_)
                for c in range(3): L.fer(s[c], t_[(c+1) % 3], 2.6, 'fer_noir')
        tour('Manchon', [(0, -20), (24, -20), (24, 20), (0, 20)], repere(H+u*30, u), 'fonte', 12)
        for t in (.34, .67): tour('Bague', [(0, -7), (20*(1-t)+17, -7), (20*(1-t)+17, 7), (0, 7)], repere(H+d*t, u), 'laiton_mat', 12)
        # contrepoids : bras vers l'avant et le haut, pains de fonte empilés
        Q = H+V3((0, -150, -30))
        for c in (-1, 1): L.fer(H+UX*c*14, Q+UX*c*10, 8., 'fer_noir', 6)
        barre('Broche_cp', Q-UX*34, Q+UX*34, 6, 'acier', n=8)
        for c in (-1, 1):
            for j in range(2): tour('Pain_cp', arrondir([(5, 0), (40-j*7, 0), (40-j*7, 12), (5, 12)], 2), repere(Q+UX*c*(12+j*13), UX*c), 'fonte', 9)
        # chape de câble
        Cb = H+d*.56+fw*26
        barre('Chape', H+d*.56, Cb, 6, 'bronze', n=8); tour('Oeil', [(0, -9), (10, -9), (10, 9), (0, 9)], repere(Cb, UX), 'acier', 10)
        # manche d'eau le long de la flèche jusqu'au capot
        tuyau('Manche_eau', [H+d*.02+fw*44, H+d*.35+fw*44, H+d*.7+fw*30, B+V3((26, -26, -32))], 5.5, 'cuivre' if k % 2 else 'toile', n=5)
        barre('Fourche', B-u*14, B+V3((0, 0, -4)), 16, 'fonte', n=8)
        L.fin('Fleche%d' % (k+1), suie=.35)
    # tête de brosse : elle pend à sa rotule et reste d'aplomb quand la flèche se lève
    pb = pivot('brosse%d' % (k+1), B, p, (1, 0, 0), x=(0, 1, 0))
    with pris(pb):
        barre('Rotule', B-UX*36, B+UX*36, 13, 'bronze', n=10)
        capot = 'cuivre' if k % 3 else 'peinture_verte'
        balayage('Capot_brosse', [V3((B.x-66, B.y, 158)), V3((B.x+66, B.y, 158))], [(-34, -14), (34, -14), (30, 8), (16, 22), (0, 26), (-16, 22), (-30, 8)], capot)
        boite('Semelle', (B.x, B.y, 140), (144, 64, 12), 'fer_noir', 2)
        def fil(x, y_, t):
            # point d'un fil : t = 0 à la semelle, 1 au vitrage ; le balai s'évase vers le bas
            return V3((B.x+x*(66+40*t**1.4), B.y+y_*(22+30*t)+22*t*t, 138*(1-t)))
        for j in range(34):
            for i in range(4):
                x = -1+j*2/33+rg.uniform(-.02, .02); yy = -1+i*2/3+rg.uniform(-.15, .15)
                couche = 14 if (j+i*3+k*7) % 29 < 3 else 0
                q = fil(x+rg.uniform(-.03, .03), yy, 1.); q += V3((0, couche*1.5, couche+rg.uniform(0, 7)))
                L.fer(fil(x, yy, 0), q, 3.8, 'acier' if (j//6+k) % 3 else 'laiton_mat', 3, r2=1.6, bouts=False)
        # ligatures : deux lisses de laiton serrent les fils, devant et derrière
        for t, mat_ in ((.3, 'laiton'), (.52, 'fer_noir')):
            for c in (-1, 1): L.fer(fil(-1.03, c*1.12, t), fil(1.03, c*1.12, t), 4.5, mat_, 4)
            for x in (-1.03, 1.03): L.fer(fil(x, -1.12, t), fil(x, 1.12, t), 4.5, mat_, 4)
        for c in (-1, 1):
            # étrier mince et patin de fonte graphitée, à fleur du verre
            L.fer((B.x+c*66, B.y, 152), (B.x+c*118, B.y+8, 14), 4., 'fer_noir', 5)
            balayage('Patin', [V3((B.x+c*120, B.y-42, 24)), V3((B.x+c*120, B.y-22, 6)), V3((B.x+c*120, B.y+40, 6)), V3((B.x+c*120, B.y+60, 24))], [(-6, -6), (6, -6), (6, 6), (-6, 6)], 'fonte')
            a = V3((B.x+c*104, B.y+10, 46)); L.fer(a+V3((c*7, 0, 0)), a+V3((0, 5, -2)), 2, 'acier')
            tour('Clochette', [(0, 0), (6, -1), (9, -12), (14, -24), (11, -24)], Matrix.Translation(a+V3((0, 5, 0))), 'laiton', 6)
        for x in np.linspace(-52, 52, 5): L.riv((B.x+x, B.y-28, 170), (0, -.6, .8), 5, 'laiton')
        for j in range(k+1): L.riv((B.x-30+j*12, B.y-35, 154), -UY, 5, 'email_blanc')
        L.fin('Brosse%d' % (k+1), suie=.3)
    brosses.append(pb)
    # treuil : pignon de 12 et roue de 36, module 20 mm, tambour sur l'axe de la roue
    wx = sx*(KX+30)
    A = repere((wx, y-215, 885), UX*sx)
    axes, _ = train('Treuil%d' % (k+1), A, [(4., 12, 36, 0 if sx > 0 else 180)], .16 if k % 2 else -.16)
    c0, c1 = axes[0].translation, axes[1].translation
    for c_, r_ in ((c0, 14), (c1, 22)):
        barre('Axe_treuil', c_-UX*sx*(40), c_+UX*sx*16, r_*.55, 'acier', n=10); tour('Chapeau', [(0, -1), (r_, 0), (r_, 7), (0, 10)], repere(c_+UX*sx*15, UX*sx), 'bronze', 10)
        L.fer(c_-UX*sx*28, V3((sx*KX, c_.y, KZ0)), 6.); L.fer(c_-UX*sx*28, V3((sx*KX, c_.y, KZ1)), 6.)
    tour('Tambour', [(0, -40), (38, -40), (56, -32), (30, -30), (30, -18), (56, -16), (56, -14), (0, -14)], repere(c1-UX*sx*2, UX*sx), 'fonte', 18)
    for j in range(5): tour('Spire', [(30, -2.2), (34, 0), (30, 2.2)], repere(c1-UX*sx*(18+j*4.), UX*sx), 'acier_poli', 14)
    tour('Moteur_treuil', arrondir([(0, 0), (20, 0), (20, 48), (12, 56), (0, 56)], 3), repere(c0-UX*sx*30, -UX*sx), 'fonte', 12)
    L.fer(c0-UX*sx*54, V3((sx*KX*.4, c0.y, KZ0)), 6.); L.fer((-KX, c0.y, KZ0), (KX, c0.y, KZ0), 4.)
    for z in (10, 22, 34): tour('Ailette', [(17, z), (25, z), (25, z+4), (17, z+4)], repere(c0-UX*sx*30, -UX*sx), 'fonte', 12)
    A_c = c1+V3((-sx*20, 20, -14))
    Cb0 = H+d*.56+fw*26
    cable(A_c, Cb0+V3((0, 0, 0)), quille, p)
    # poulie de renvoi et second brin vers le contrepoids
    cable((H.x, y-150, KZ0), H+V3((0, -150, -30)), quille, p, 1.8)
    tour('Poulie', [(4, -5), (18, -5), (14, 0), (18, 5), (4, 5)], repere((H.x, y-150, KZ0-6), UX), 'bronze', 14); L.fer((-KX, y-150, KZ0), (KX, y-150, KZ0), 5)
    fleches.append(p)
    L.fin('Treuils', huile=.5)

# ====================== les hélices : moteurs de 20 kW, réducteurs 15/90, orientables
helices = []
for sx in (-1, 1):
    C = V3((sx*965, 1560, 1330))
    ax = (C.x-sx*130, C.y, C.z)
    # bâti : deux bras et jambes de force jusqu'à la quille et aux côtes
    for dy in (-60, 60):
        r_ = attache(1560+dy*2.2, sx*104)
        L.fer(ax, r_, 11, 'fer_noir', 8); L.fer(ax, (sx*KX, 1560+dy*2.5, KZ1), 11, 'fer_noir', 8)
        L.fer(V3(ax).lerp(r_, .55), V3(ax).lerp(V3((sx*KX, 1560+dy*2.5, KZ1)), .55), 6)
        b_ = attache(1100+dy, sx*112); L.fer(ax, b_, 2.6, 'acier_poli')
    tour('Couronne_orient', arrondir([(0, -26), (44, -26), (44, 26), (0, 26)], 3), repere(ax, UX*sx), 'bronze', 20); couronne_vis(repere(V3(ax)+UX*sx*26, UX*sx), 34, 6, 4)
    o = pivot('helice_%s' % ('d' if sx > 0 else 'g'), ax, None, (1, 0, 0), x=(0, 1, 0))
    with pris(o):
        barre('Arbre_orient', ax, (C.x-sx*8, C.y, C.z), 20, 'acier', n=12)
        F = repere((C.x, C.y-150, C.z), UY)
        tour('Nacelle_moteur', arrondir([(0, 0), (26, 4), (52, 40), (58, 90), (58, 120)], 4), F, 'tole', 24)
        tour('Carter_moteur', arrondir([(48, 120), (48, 210), (30, 226), (0, 228)], 3), F, 'fonte', 24)
        for z in np.arange(128, 206, 13): tour('Ailette_m', [(48, z), (60, z), (60, z+4), (48, z+4)], F, 'fonte', 24)
        tour('Bande_m', [(58, 92), (62, 92), (62, 118), (58, 118)], F, 'laiton_mat', 24); couronne_vis(repere((C.x, C.y-30, C.z), UY), 53, 6, 3.5)
        L.fer((C.x, C.y-90, C.z+50), (C.x, C.y+60, C.z+50), 4, 'cuivre', 6)
        for k in (-1, 1): tour('Isolateur', [(9, 0), (9, 12), (5, 14), (5, 24), (0, 25)], repere((C.x+k*14, C.y-40, C.z+56), UZ), 'porcelaine', 8)
        # réducteur à carter ouvert, côté poupe
        A = repere((C.x, C.y+112, C.z), UY)
        axes, _ = train('Reducteur%d' % (sx+1), A, [(.4, 15, 90, -90)], 7.2)
        c0, c1 = axes[0].translation, axes[1].translation
        for c_ in (c0, c1): tour('Moyeu_red', [(0, -2.6), (8, -2.6), (8, 2.6), (0, 2.6)], repere(c_, UY), 'bronze', 10)
        barre('Arbre_moteur', (C.x, C.y+70, C.z), c0+UY*8, 3, 'acier', n=10)
        barre('Arbre_helice', c1-UY*22, c1+UY*70, 5, 'acier_poli', n=12)
        for dz in (-34, 34): L.fer((C.x+dz, C.y+76, C.z-12), (C.x+dz*.6, c1.y-22, c1.z), 5, 'fonte', 6)
        boite('Flasque_red', (c1.x, c1.y-20, (c1.z+c0.z)/2+1), (16, 7, 46), 'fonte', 1.5)
        L.fer((C.x, C.y+76, C.z), (c1.x, c1.y-20, c0.z-4), 6, 'fonte', 6)
        tour('Arceau_carter', [(22, -6), (25, -6), (25, 6), (22, 6)], repere(c1, UY), 'laiton', 24)
        for a_ in (0, 2.1, 4.2): L.fer(c1+V3((24*math.cos(a_), 0, 24*math.sin(a_))), c1+V3((0, -18, 0)), 2.6, 'laiton', 6)
        hub = tour('Moyeu', arrondir([(0, -16), (30, -16), (30, 16), (20, 36), (0, 48)], 3), repere(c1+UY*76, UY), 'laiton', 20)
        rot = rotor(hub, -1.2)
        hc = c1+UY*76
        for s2 in (1, -1):
            pale = [(a_, b_*1.5) for a_, b_ in ((0, -14), (30, -24), (66, -42), (112, -48), (140, -38), (151, -16), (150, 10), (132, 34), (92, 40), (48, 26), (24, 13), (0, 12))]
            Mp = Matrix.Translation(hc)@Matrix.Rotation(0 if s2 > 0 else math.pi, 4, 'Y')@Matrix.Rotation(math.radians(24), 4, 'X')@base3((0, 0, 0), (0, 0, 1), (0, 1, 0))
            bl = plaque('Pale', [pale], 3.2, Mp, 'acier', biseau=.8)
            lis = tuyau('Bord_pale', [Mp@V3((a_, b_, 0)) for a_, b_ in pale[1:8]], 3, 'acier_poli', lisse=False, n=6)
            pied = barre('Pied_pale', Mp@V3((0, 0, 0)), Mp@V3((60, -2, 0)), 9, 'fer_noir', n=8)
            bout = tour('Bout_rouge', [(0, -2.4), (30, -2.4), (30, 2.4), (0, 2.4)], Mp@Matrix.Translation((116, -6, 0)), 'peinture_rouge', 12)
            rv = rivets([Mp@V3((a_, -2, 2.4)) for a_ in (36, 48, 60, 72)], [Mp.to_3x3()@UZ]*4, 3, 'bronze')
            attacher([bl, lis, pied, bout, rv], rot)
        Fc = repere(hc, UY)
        tour('Carene', [(170, -20), (184, -15), (184, 15), (170, 20), (170, -20)], Fc, 'laiton_mat', 36)
        for a_ in (math.pi/2, math.pi*7/6, math.pi*11/6):
            e_ = V3((math.cos(a_), 0, math.sin(a_)))
            L.fer((C.x, C.y+40, C.z)+e_*0 if False else V3((C.x, C.y+40, C.z))+e_*52, hc+e_*172+UY*(-18), 7, 'fer_noir', 6)
        for a_ in np.arange(16)*math.pi/8: L.riv(hc+V3((184*math.cos(a_), 0, 184*math.sin(a_))), (math.cos(a_), 0, math.sin(a_)), 6, 'acier')
        L.fin('Moteur%d' % (sx+1), huile=.4)
    helices.append(o)
    vapeur((C.x, C.y-40, C.z+70), UZ, debit=.15, taille=.4, vitesse=.4, genre='chaleur')

# ====================== la proue : crochet de mât, cordon, l'oeil, la voix, le projecteur
# croisillon de nez et pivot d'acier de 120 mm, griffe et verrou à clavette
NZ = V3((0, YA, CZ))
tour('Collier_nez', arrondir([(86, -10), (104, -6), (104, 16), (86, 22)], 3), repere((0, YA+30, CZ), -UY), 'fer_noir', 28)
for a_ in range(6):
    th = a_*math.pi/3+.3; e = V3((math.cos(th), 0, math.sin(th)))
    L.fer(V3((0, YA+20, CZ))+e*96, S(YA+260, math.atan2(e.x, e.z), 4, False), 8, 'fer_noir', 6)
    L.fer(V3((0, YA+10, CZ))+e*90, (0, YA-70, CZ), 9, 'fer_noir', 6)
barre('Pivot_amarre', (0, YA-40, CZ), (0, YA-150, CZ), 14, 'acier', n=14)
tour('Anneau_poli', [(14, -8), (19, -8), (19, 8), (14, 8)], repere((0, YA-112, CZ), -UY), 'acier_poli', 18)
tour('Chape_nez', arrondir([(0, -30), (26, -30), (26, 14), (0, 18)], 3), repere((0, YA-68, CZ), -UY), 'bronze', 16)
for sx in (-1, 1):
    balayage('Griffe', [V3((sx*12, YA-140, CZ)), V3((sx*38, YA-165, CZ)), V3((sx*36, YA-200, CZ)), V3((sx*10, YA-214, CZ))], [(-7, -13), (7, -13), (7, 13), (-7, 13)], 'fer_noir', haut=UZ)
barre('Clavette', (0, YA-144, CZ-32), (0, YA-144, CZ+32), 4.5, 'laiton', n=8); tour('Tete_clav', [(0, 0), (10, 0), (10, 8), (0, 10)], repere((0, YA-144, CZ+30), UZ), 'laiton', 10)
ancre('interaction', (0, YA-190, CZ), -UY, action='amarrer')
# cordon de mât : conduite d'eau et câble 110 V lovés au flanc tribord de l'étrave, loin de l'oeil
for off, mat, r_ in ((14, 'cuivre', 11), (-14, 'fer_noir', 9)):
    flexible([(off, YA-60, CZ-20), (110+off, YA-50, CZ-90), tuple(S(-2690+off, TH(100), 26)), tuple(S(-2450+off, TH(112), 26)), tuple(S(-2220+off, TH(128), 24)), tuple(S(-2050+off, TH(146), 14))], r_, mat, pas=48)
tour('Raccord_mat', [(0, -16), (22, -16), (22, 16), (0, 16)], repere(S(-2690, TH(100), 30), (0, 1, -.3)), 'laiton', 10)
ancre('prise_courant', tuple(S(-2700, TH(103), 45)), -UY); ancre('prise_vapeur', tuple(S(-2680, TH(97), 45)), -UY)

# ---- l'oeil : tourelle de laiton sous la proue, lentille à iris, deux paupières de tôle
E = V3((0, -2410, 1285)); KO = 1.38
for sx in (-1, 1):
    for y, d in ((-2500, 160), (-2250, 165)):
        L.fer(E+V3((sx*207, 0, 55)), S(y, TH(sx*d), 2, False), 8, 'laiton_mat', 6)
    L.fer(E+V3((sx*207, 26, -40)), (sx*nw(-2040), -2040, 1150), 8, 'fer_noir', 6)
    L.fer(E+V3((sx*207, 26, -40)), (sx*KX, KY0, KZ0), 8, 'fer_noir', 6)
    av_oeil = set(bpy.data.objects)
    tour('Tourillon_oeil', arrondir([(0, -14), (38, -14), (38, 14), (16, 20), (0, 20)], 3), repere(E+UX*sx*148, UX*sx), 'bronze', 18)
    couronne_vis(repere(E+UX*sx*162, UX*sx), 29, 6, 4)
    balayage('Fourche_oeil', [E+V3((sx*150, 0, 0)), E+V3((sx*150, 0, 90)), E+V3((sx*100, 30, 165)), E+V3((0, 50, 190))], [(-12, -7), (12, -7), (12, 7), (-12, 7)], 'laiton_mat', haut=UY)
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-av_oeil: o.matrix_world = Matrix.Translation(E)@Matrix.Scale(KO, 4)@Matrix.Translation(-E)@o.matrix_world
oeil = pivot('oeil', E, None, (1, 0, 0), x=(0, 1, 0))
with pris(oeil):
    F = repere(E, -UY)
    tour('Globe', [(0, -128), (60, -116), (102, -82), (126, -36), (133, 10), (128, 50), (114, 70)], F, 'laiton', 36)
    for z, r_ in ((-60, 116), (6, 133)): tour('Jonc_globe', [(r_-2, z-8), (r_+7, z-8), (r_+7, z+8), (r_-2, z+8)], F, 'laiton_mat', 36)
    couronne_vis(repere(E+V3((0, -14, 0)), -UY), 139, 12, 4.5)
    tour('Lunette', arrondir([(114, 66), (122, 74), (122, 112), (108, 120), (96, 112), (94, 96)], 3), F, 'fer_noir', 36)
    tour('Cuvette', [(96, 100), (70, 84), (0, 84)], F, 'trou', 36)
    tour('Iris_feu', [(30, 83), (60, 93), (58, 95), (30, 95)], F, 'lueur', 36)
    tour('Prunelle', [(40, 90), (36, 98), (0, 100)], F, 'trou', 36)
    for k in range(9):
        a0 = k*2*math.pi/9
        lame = [(58*math.cos(a0), 58*math.sin(a0)), (98*math.cos(a0-.18), 98*math.sin(a0-.18)), (98*math.cos(a0+.62), 98*math.sin(a0+.62)), (64*math.cos(a0+.6), 64*math.sin(a0+.6))]
        plaque('Lame_iris', [lame], 2.2, F@Matrix.Translation((0, 0, 98+(k % 3)*1.6)), 'acier' if k % 3 else 'bronze', biseau=.5)
    tour('Cristallin', [(98, 106), (76, 130), (46, 146), (0, 152)], F, 'verre', 36)
    for a_ in np.arange(12)*math.pi/6: L.riv(E+V3((115*math.cos(a_), -120, 115*math.sin(a_))), -UY, 5, 'laiton')
    ancre('regard', E+V3((0, -155*KO/KO, 0)), -UY)
    lampe(E+V3((0, -165, 0)), 160, (1., .55, .18), 12, d=(0, -1, -.3), angle=80)
    L.fin('Oeil', huile=.2)
# paupières : deux calottes à côtes qui tournent autour des tourillons
def paupiere(nom, a0, a1, r0, mat):
    p = pivot(nom, E, None, (1, 0, 0), x=(0, 1, 0))
    with pris(p):
        nu_, nv_ = 16, 8; G = []
        for i in range(nu_+1):
            ph = math.radians(-64+128*i/nu_)
            for j in range(nv_+1):
                a = math.radians(a0+(a1-a0)*j/nv_); r_ = r0
                G.append(E+V3((r_*math.sin(ph), -r_*math.cos(ph)*math.cos(a), r_*math.cos(ph)*math.sin(a))))
        F_ = []
        for i in range(nu_):
            for j in range(nv_):
                q = (i*(nv_+1)+j, (i+1)*(nv_+1)+j, (i+1)*(nv_+1)+j+1, i*(nv_+1)+j+1); F_.append(q)
        maillage(nom+'_tole', [tuple(v) for v in G], F_, mat, lisse=60.)
        maillage(nom+'_dos', [tuple(E+(v-E)*.975) for v in G], [f[::-1] for f in F_], 'fer_noir', lisse=60.)
        for j in (0, nv_):
            tuyau(nom+'_jonc', [G[i*(nv_+1)+j] for i in range(nu_+1)], 6, 'laiton', lisse=False, n=6)
        for i in (0, nu_//4, nu_//2, 3*nu_//4, nu_):
            tuyau(nom+'_nerf', [G[i*(nv_+1)+j] for j in range(nv_+1)], 4.5, 'laiton_mat', lisse=False, n=5)
        for i in range(1, nu_): L.riv(G[i*(nv_+1)+1], G[i*(nv_+1)+1]-E, 4)
        for i, sx in ((0, -1), (nu_, 1)):
            for j in (0, nv_): L.fer(G[i*(nv_+1)+j], E+V3((sx*146, 0, 0)), 5, 'fer_noir', 6)
        L.fin(nom+'_r')
    return p
paup_h = paupiere('paupiere_h', 34, 104, 166, 'tole')
paup_b = paupiere('paupiere_b', -84, -36, 160, 'tole_rouillee')
bpy.context.view_layer.update()
for o in (oeil, paup_h, paup_b): o.matrix_world = Matrix.Translation(E)@Matrix.Scale(KO, 4)@Matrix.Translation(-E)@o.matrix_world
bpy.context.view_layer.update()

# ---- la voix : six soupapes à anche, pavillons de 30 à 90 cm sous l'étrave
voix = []
conduite([(-150, -2010, 905), (150, -2010, 905)], 16, 'laiton_mat')
for sx in (-1, 1): L.fer((sx*130, -2010, 905), (sx*KX, -1960, KZ0), 7)
for k, (x, r_) in enumerate(zip((-132, -88, -46, -2, 50, 116), (20, 24, 28, 32, 38, 46))):
    a = V3((x, -2016, 900)); l = 70+r_*3.2; u = V3((x*.0016, -1, -.34)).normalized()
    F = repere(a, u)
    tour('Anche_boite', arrondir([(0, 0), (16, 0), (16, 40), (9, 46)], 2), F, 'bronze', 12)
    tour('Pavillon', [(9, 44), (10, l*.45), (13+r_*.15, l*.7), (r_*.66, l*.9), (r_, l), (r_+3, l+1), (r_-2, l+2), (r_*.55, l*.9), (8, l*.66)], F, 'laiton' if k % 2 else 'cuivre', 20)
    tour('Fond_pav', [(9, l*.66), (0, l*.66)], F, 'trou', 10)
    pv = pivot('anche%d' % k, F@V3((0, 17, 16)), None, (1, 0, 0), x=(0, 1, 0))
    with pris(pv):
        barre('Clapet_tige', F@V3((0, 17, 16)), F@V3((0, 46, 30)), 3, 'acier', n=6); tour('Clapet', [(0, 0), (12, 0), (10, 5), (0, 7)], F@Matrix.Translation((0, 40, 27)), 'laiton', 10)
    voix.append(pv)
vapeur((0, -2200, 840), (0, -1, -.3), debit=.2, taille=.25, vitesse=1.)

# ---- le projecteur, à bâbord : tambour sur fourche, lentille à échelons
PA = V3((-330, -1760, 740))
for q in ((-KX, -1700, KZ0), (-KX, -1850, KZ0), (-nw(-1760), -1760, 1062)): L.fer(PA+V3((0, 0, 118)), q, 9, 'fer_noir', 6)
tour('Platine_proj', arrondir([(0, -10), (40, -10), (40, 10), (0, 10)], 2), repere(PA+V3((0, 0, 116)), UZ), 'bronze', 18)
lac = pivot('proj_lacet', PA+V3((0, 0, 110)))
with pris(lac):
    for sx in (-1, 1): balayage('Fourche_proj', [PA+V3((0, 0, 108)), PA+V3((sx*72, 0, 90)), PA+V3((sx*76, 0, 0))], [(-9, -5), (9, -5), (9, 5), (-9, 5)], 'fer_noir', haut=UY)
tang = pivot('proj_tangage', PA, lac, (1, 0, 0), x=(0, 1, 0))
with pris(tang):
    d = V3((0, -1, -.42)).normalized(); F = repere(PA, d)
    tour('Tambour_proj', arrondir([(0, -86), (34, -80), (60, -54), (60, 60), (68, 68), (68, 84), (56, 86), (54, 70)], 3), F, 'laiton_mat', 28)
    tour('Verre_proj', [(56, 76), (40, 84), (22, 88), (0, 90)], F, 'lampe', 28)
    for r_ in (20, 34, 46): tour('Echelon', [(r_-2, 84), (r_, 91), (r_+2, 84)], F, 'verre_ambre', 28)
    for a_ in range(4):
        e = F.to_3x3()@V3((math.cos(a_*math.pi/2+.78), math.sin(a_*math.pi/2+.78), 0))
        L.fer(PA+d*84+e*66, PA+d*100+e*30, 2.6, 'fer_noir'); L.fer(PA+d*100+e*30, PA+d*100, 2.6, 'fer_noir')
    for z in (-44, -30, -16): tour('Ouie', [(60, z), (66, z+3), (60, z+7)], F, 'fer_noir', 28)
    tour('Cheminee_proj', [(14, 0), (14, 34), (22, 38), (0, 46)], repere(PA-d*30+V3((0, 0, 48)), UZ), 'fer_noir', 12)
    couronne_vis(repere(PA+d*85, d), 61, 8, 3.5)
    barre('Axe_proj', PA-UX*84, PA+UX*84, 8, 'acier', n=10)
    for sx in (-1, 1): tour('Molette', [(0, 0), (17, 0), (17, 10), (0, 12)], repere(PA+UX*sx*80, UX*sx), 'bronze', 12)
    lampe(PA+d*115, 1400, (1., .72, .4), 45, d=tuple(d), angle=28, ombre=True, groupe='signal')
    vapeur(PA-d*30+V3((0, 0, 98)), UZ, debit=.15, taille=.3, vitesse=.5, genre='chaleur')
    L.fin('Projecteur')
flexible([(-130, -1740, 900), (-260, -1700, 920), (-330, -1760, 862)], 8, 'fer_noir', pas=28)

# feux de bord sur les flancs de la nacelle
for sx, col in ((-1, 'signal_rouge'), (1, 'lampe')):
    p = V3((sx*252, -1320, 1020)); L.fer((sx*228, -1320, 1055), p+V3((0, 0, 22)), 4)
    tour('Feu', [(0, -20), (16, -16), (18, 0), (13, 16), (0, 20)], Matrix.Translation(p), col, 14); tour('Feu_chapeau', [(22, 15), (6, 30), (0, 30)], Matrix.Translation(p), 'fer_noir', 12)
    lampe(p+V3((sx*25, 0, 0)), 70, (1., .1, .05) if sx < 0 else (1., .7, .35), 10, groupe='signal')

# ====================== l'équipage : des Ouvrés attachés à une laisse d'acier
def greeur(P, lacet, teinte, h=1.0, lanterne_=True, nom='greeur'):
    R = Matrix.Translation(P)@Matrix.Rotation(lacet, 4, 'Z')@Matrix.Scale(h, 4)
    w = lambda x, y, z: R@V3((x, y, z))
    p = pivot(nom, w(0, 0, 80), None)
    for sx in (-1, 1):
        L.fer(w(sx*10, 0, 100), w(sx*22, -12, 44), 6, 'fer_noir', 6); L.fer(w(sx*22, -12, 44), w(sx*24, 2, 8), 5, 'acier', 6)
        boite('Pied_g', (sx*24, -4, 6), (18, 32, 12), 'fonte', 3, R)
        tour('Genou', [(0, -9), (8, -9), (8, 9), (0, 9)], repere(w(sx*22, -12, 44), R.to_3x3()@UX), 'bronze', 8)
    with pris(p):
        tour('Chaudron', arrondir([(0, 74), (24, 78), (32, 98), (30, 128), (18, 142), (0, 144)], 3), R, teinte, 16)
        for z in (90, 130): tour('Cercle_g', [(27, z-3), (33.5, z-3), (33.5, z+3), (27, z+3)] if z == 90 else [(25, z-3), (31.5, z-3), (31.5, z+3), (25, z+3)], R, 'laiton', 16)
        tour('Cou', [(8, 140), (8, 154)], R, 'fer_noir', 8)
        tour('Tete_g', arrondir([(0, 152), (15, 154), (16, 172), (10, 180), (0, 182)], 2), R, 'laiton_mat', 12)
        tour('Oeil_g', [(7, 0), (7, 8), (4, 9), (0, 8)], repere(w(0, -13, 166), R.to_3x3()@V3((0, -1, 0))), 'lueur', 10)
        tour('Cheminee_g', [(4, 0), (4, 30), (6, 32), (0, 33)], repere(w(9, 14, 138), UZ), 'fer_noir', 8)
        for sx in (-1, 1):
            e = w(sx*46, -6, 108); m = w(sx*(40 if sx > 0 else 52), -34 if sx > 0 else -10, 96 if sx > 0 else 76)
            L.fer(w(sx*30, 0, 130), e, 5.5, 'fer_noir', 6); L.fer(e, m, 4.5, 'acier', 6)
            tour('Coude_g', [(0, -7), (7, -7), (7, 7), (0, 7)], repere(e, R.to_3x3()@UX), 'bronze', 8)
            for c in (-4, 4): L.fer(m, m+V3((c, -6, -10)), 1.6, 'fer_noir')
        if lanterne_:
            m = w(-52, -10, 76); L.fer(m, m+V3((0, 0, -20)), 1.5, 'acier'); c = m+V3((0, 0, -26))
            tour('Lant_g', [(0, -13), (10, -12), (10, 8), (0, 14)], Matrix.Translation(c), 'verre_ambre', 8); tour('Lant_f', [(4, -3), (6, 0), (4, 6)], Matrix.Translation(c), 'lampe', 6)
            L.fer(c+V3((-12, 0, 0)), c+V3((12, 0, 0)), 1.5, 'laiton'); L.fer(c+V3((0, 0, -13)), c, 1.5, 'laiton'); tour('Lant_chap', [(12, 8), (3, 17), (0, 17)], Matrix.Translation(c), 'laiton', 8); lampe(c, 40, portee=5, groupe='atelier')
    return p
g1 = greeur(V3((60, 620, KZ1+12)), 1.3, 'peinture_verte', 1.05, True, 'greeur1')
g2 = greeur(V3((-70, 1500, KZ1+12)), -2.4, 'cuivre', .92, False, 'greeur2')
g3 = greeur(V3((0, -1150, 930)), .2, 'peinture_bleue', .95, False, 'greeur3')
tuyau('Laisse', [(60, 645, KZ1+110), (110, 700, KZ1+60), (165, 740, KZ1+110)], 2, 'acier_poli', n=4)
tuyau('Laisse', [(-70, 1480, KZ1+100), (-130, 1450, KZ1+55), (-165, 1400, KZ1+110)], 2, 'acier_poli', n=4)
ancre('poste', (60, 620, KZ1+12), (1, 0, 0), metier='gréeur'); ancre('poste', (-90, -1850, 955), (0, -1, 0), metier='veilleur des cames')
for i, y in enumerate((380, 800, 1250, 1700)): ancre('chemin', (0, y, KZ1+12), id='q%d' % i, liens=','.join('q%d' % j for j in (i-1, i+1) if 0 <= j < 4))
# échelle de la quille à la crête, plaquée sur le flanc tribord près de la nacelle
for dd in (-1, 1):
    tuyau('Montant', [(KX+dd*0, 450+dd*26, KZ1)]+[S(450+dd*26, TH(d), 14, False) for d in np.linspace(140, 14, 26)], 4.5, 'fer_noir', lisse=False, n=5)
for d in np.linspace(138, 16, 52): L.fer(S(424, TH(d), 14, False), S(476, TH(d), 14, False), 2.4, 'acier')
for d in np.linspace(138, 16, 9):
    for y in (424, 476): L.fer(S(y, TH(d), -2, False), S(y, TH(d), 16, False), 3.4)
L.fin('Equipage', suie=.3)

# ====================== tout tient à la nef : un pivot maître
corps = pivot('corps', (0, -200, CZ))
attacher([o for o in bpy.data.objects if o.parent is None and o is not corps and o is not quille], corps)
attacher([quille], corps)
bpy.context.view_layer.update()
for o in bpy.data.objects:
    if 'repos' in o and 'libre' not in o: o['repos'] = [list(r) for r in o.matrix_local]
# ====================== cycles
saccade = lambda u: max(0., math.sin(math.pi*min(1., max(0., u))))**2
def base_(t, k_houle=1., amp=1.):
    placer(corps, dz=16*amp*onde(t, k_houle), rx=.45*amp*onde(t, k_houle, .22), ry=.5*amp*onde(t, k_houle, .4))
def paupieres(h=0., b=0.):
    tourner(paup_h, z=h); tourner(paup_b, z=b)
def clin(t, t0, d=.05): return saccade((t-t0)/d)
def leve(i, z, ballant=0.):
    tourner(fleches[i], z=z); tourner(brosses[i], z=-z+ballant)
def pose_repos(t):
    base_(t)
    for i, p in enumerate(fleches): leve(i, 1.6+1.6*onde(t, 1, -i/6))
    tourner(oeil, z=9*onde(t)+3*onde(t, 3, .1), y=0)
    c = clin(t, .42)+clin(t, .5)
    paupieres(-58*min(1, c), 30*min(1, c))
    tourner(lac, z=26*onde(t, 1, .13)); tourner(tang, z=6*onde(t, 2))
    for i, h in enumerate(helices): tourner(h, z=4*onde(t, 1, i*.3))
    for i, g in enumerate(gouvernes.values()): tourner(g, z=5*onde(t, 1, i*.25))
    for i, g in enumerate((g1, g2, g3)): tourner(g, z=14*onde(t, 1, i*.31), x=3*onde(t, 2, i*.2))
def pose_marche(t):
    placer(corps, dz=22*onde(t, 1), rx=-1.1+.6*onde(t, 1, .25), ry=1.1*onde(t, 1, .1))
    for i, p in enumerate(fleches):
        u = (t-i/6.)%1.
        # la flèche traîne, puis saute d'une saccade le faîtage
        v_ = (u-.2)/.3
        rebond = -3.*math.sin(math.pi*min(1., max(0., v_))*2)*(1-min(1., max(0., v_)))
        leve(i, 3.5+1.4*onde(t, 3, -i/6)+34*saccade(u/.2)+rebond, 7*onde(t, 3, -i/6-.1))
    tourner(oeil, z=-12+4*onde(t, 2)); paupieres(-10, 6)
    tourner(lac, z=14*onde(t, 1)); tourner(tang, z=-6+3*onde(t, 2))
    for i, h in enumerate(helices): tourner(h, z=7*onde(t, 1, i*.5))
    for i, (n, g) in enumerate(gouvernes.items()): tourner(g, z=(12 if n in ('dorsal', 'ventral') else 7)*onde(t, 1, .2 if i % 3 == 0 else .7))
    for i, g in enumerate((g1, g2, g3)): tourner(g, z=10*onde(t, 1, i*.4), x=6*onde(t, 2, i*.3))
def pose_travail(t):
    # sur un toit neuf de neige : le peigne s'abaisse une flèche après l'autre, puis remonte en bloc
    base_(t, 1, .7)
    for i, p in enumerate(fleches):
        a = lisse01(.08+i*.09, .16+i*.09, t); b = lisse01(.78, .95, t)
        leve(i, 36*(1-a)+36*b*a+(1.5*onde(t, 4, -i/6))*a*(1-b)+1.5, 9*math.sin(t*50+i)*a*(1-b))
    tourner(oeil, z=-30*lisse01(0, .1, t)*(1-lisse01(.85, 1, t))); paupieres(-22*saccade(t*1.0), 10*saccade(t))
    tourner(lac, z=18*onde(t)); tourner(tang, z=16*saccade(t))
    for h in helices: tourner(h, z=0)
    for k, v in enumerate(voix): tourner(v, z=26*saccade((t-.6-k*.03)/.12))
def pose_parle(t):
    base_(t, 2, .35)
    for k, v in enumerate(voix):
        ph = (.0, .12, .27, .06, .2, .33)[k]
        tourner(v, z=30*max(0, onde(t, 2+k % 3, ph))**2)
    tourner(oeil, z=5*onde(t, 2)); c = clin(t, .7); paupieres(-12+-40*c, 10+18*c)
    for i, p in enumerate(fleches): leve(i, 1.5+1.2*onde(t, 2, -i/6))
def pose_peur(t):
    a = lisse01(0, .1, t)*(1-lisse01(.7, 1, t)); s = a*(1+.18*math.sin(t*40)*(1-t))
    placer(corps, dz=130*a, rx=-9*s)
    for i, p in enumerate(fleches): leve(i, max(0, 56*lisse01(.0+i*.008, .09+i*.008, t)*(1-lisse01(.7+i*.02, .95, t))), 22*a*math.sin(t*24+i)*(1-t))
    tourner(oeil, z=16*a); paupieres(14*a, -12*a)
    tourner(lac, z=-35*a); tourner(tang, z=-20*a)
    for h in helices: tourner(h, z=75*a)
    for k, v in enumerate(voix): tourner(v, z=34*a)
    for g in (g1, g2, g3): tourner(g, x=18*a)
cycle('repos', 6., pose_repos)
cycle('marche', 8., pose_marche, avance=40.)
cycle('travail', 10., pose_travail)
cycle('parle', 3., pose_parle)
cycle('peur', 4., pose_peur, boucle=False)

import collections
_c = collections.Counter()
for o in bpy.data.objects:
    if o.type == 'MESH':
        o.data.calc_loop_triangles(); _c[o.name.split('.')[0]] += len(o.data.loop_triangles)
print('POSTES', ' '.join('%s=%d' % x for x in _c.most_common(45)))
exporter(dict(titre='Laveuse de Verrière « Sainte-Amarre »', resume="Aérostat vivant de 60 m : toile à côtes, nacelle vitrée, peigne de six flèches à balais, deux hélices orientables, l'oeil sous la proue.",
    fiche='docs/bestiaire/volants/aerostat-vivant.md', espece='BES-VOL-AEROSTAT', metier='laveuse de verrière'), taille=(0, 6100, 0), au_sol=False, tolerer=('Graduation',))
