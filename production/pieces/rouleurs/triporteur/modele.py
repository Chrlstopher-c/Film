"""Triporteur (BES-ROUL-TRIP). Livreur de caisses de batterie : cage basse à huit alvéoles entre deux roues avant, buste étroit penché dessus, tête-voltmètre.
Énergie : deux caisses sous la selle (24 V, 600 Wh) -> moteur à collecteur -> pignon 14 / roue 70 (module 2) -> chaîne 12 / 45 -> roue arrière.
Bras : pompe à huile sur le dos, vérins d'épaule et de coude, mors au câble. Perte : chaleur du moteur, buée de potasse.
Bascule : moteur sur l'avant-bras gauche, pignon 12 / roue 20 (module 4) calée sur le poignet ; le poignet droit suit, libre.
Entretien : graisseurs, burette sur le châssis, chaîne visible sous carter ajouré ; le tableautier pour l'eau des éléments."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca
demarrer('triporteur', 'vehicule', tol=.2)
V = V3

# ------------------------------------------------------------ visserie allégée (45 000 triangles)
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'):
    a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.3*r], np.c_[.55*r*np.cos(a), .55*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 8*i
        Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=45.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): rivets([V3(p)], [V3(n)], r*1.35, mat, .9, 'Vis')
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; rivets([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.35, mat, .8, 'Vis_couronne')
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*.8), (0,r*2.6)], repere(p, n), 'laiton', 6)
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = .015; return o
base.texte = meca.texte = texte
meca.couronne_vis, meca.graisseur, meca.vis, meca.rivets = couronne_vis, graisseur, vis, rivets
_plq = meca.plaque          # dentures sans chanfrein : 0,2 mm invisibles qui coûtaient la moitié des triangles des roues
meca.plaque = lambda nom, c, ep, Mx, mat, bv=0., *r, **k: _plq(nom, c, ep, Mx, mat, 0 if nom.startswith(('Roue', 'Pignon', 'Mouvement')) else bv, *r, **k)
def tige(a, b, r, mat='fer_noir', nom='Tige', n=6): a, b = V(a), V(b); l = (b-a).length; return tour(nom, [(0,0), (r,0), (r,l), (0,l)], repere(a, b-a), mat, n)
def disque(nom, c, axe, r, ep, mat, n=12, bv=.25):
    if r < 3.4: return tour(nom, [(0,-ep/2), (r,-ep/2), (r,ep/2), (0,ep/2)], repere(V(c), axe), mat, min(n, 8))
    return tour(nom, [(0,-ep/2), (r-bv,-ep/2), (r,-ep/2+bv), (r,ep/2-bv), (r-bv,ep/2), (0,ep/2)], repere(V(c), axe), mat, n)
def verin(p, q, D, tige_, sortie, mat='fer_noir', pivots=None, **k):
    """vérin à huile allégé : fût, presse-étoupe, tige, deux yeux ; les deux moitiés se visent"""
    p, q = V(p), V(q); d = (q-p).normalized(); L = (q-p).length; r = D/2; b1 = L*(1-sortie); F = repere(p, d); ax = d.orthogonal().normalized()
    av = set(bpy.data.objects)
    tour('Fut', [(0,r*.6), (r,r*.8), (r,b1-r*.5), (r*1.25,b1-r*.4), (r*1.25,b1), (0,b1)], F, mat, 8)
    anneau('Presse_etoupe', p+d*(b1+r*.25), d, 0, r*.75, r*.6, 'laiton', 6); disque('Oeil_verin', p, ax, r*.8, r*1.1, 'acier', 8)
    corps = set(bpy.data.objects)-av; av = set(bpy.data.objects)
    tige(p+d*(b1-r*2), q, tige_/2, 'acier_poli', 'Tige_verin', 6); disque('Chape_verin', q, ax, r*.75, r*1.1, 'acier', 8)
    t = set(bpy.data.objects)-av
    viser(corps, pivots[0], p, pivots[1], q); viser(t, pivots[1], q, pivots[0], p)
def tourillon(p, axe, r, L, mat, n=5, gr=True):
    p = V(p); ax = V(axe).normalized(); h = L/2
    tour('Moyeu_art', [(0,-h), (r*.75,-h), (r,-h*.7), (r,h*.7), (r*.75,h), (0,h)], repere(p, ax), mat, 10)
    for s in (1,-1): disque('Axe_art', p+ax*s*h, ax, r*.42, .7, 'acier', 8)
    couronne_vis(repere(p+ax*h, ax), r*.66, 3, r*.09)
    if gr: graisseur(p+(UZ if abs(ax.z) < .8 else -UY)*r*.85, UZ if abs(ax.z) < .8 else -UY, max(.3, r*.14))
def chaine_blocs(pts, pas, w):
    """chaîne à blocs : un bloc d'acier, puis deux flasques, en alternance"""
    P = [V(p) for p in pts]+[V(pts[0])]; d = np.r_[0, np.cumsum([(b-a).length for a, b in zip(P, P[1:])])]; n = int(d[-1]/pas); n -= n % 2
    q = [V([np.interp(t, d, [p[k] for p in P]) for k in range(3)]) for t in np.linspace(0, d[-1], n+1)]
    for i in range(n):
        a, b = q[i], q[i+1]; u = (b-a).normalized(); h = UX.cross(u)
        if i % 2: plat(a+u*.15, b-u*.15, w*.75, pas*.62, 'acier_poli', h)
        else:
            for s in (1,-1): plat(a-u*.35+UX*s*w*.5, b+u*.35+UX*s*w*.5, .3, pas*.55, 'fer_noir', h)
def couronne_chaine(c, z, pas, ep, mat, tours):
    r = pas/2/math.sin(math.pi/z); c = V(c)
    L = [((r+rr)*math.cos(2*math.pi*(i+da)/z), (r+rr)*math.sin(2*math.pi*(i+da)/z)) for i in range(z) for da, rr in ((-.3,-.2*pas), (0,.3*pas), (.3,-.2*pas))]
    trous = [cercle(r*.56*math.cos(a), r*.56*math.sin(a), r*.22, 10) for a in np.arange(5)*1.2566] if z > 20 else []
    o = plaque('Couronne_chaine', [L]+trous, ep, repere(c, UX), mat, 0); rotor(o, tours); return o, r
def anneau(nom, c, axe, r0, r1, ep, mat, n=12): return tour(nom, [(r0,-ep/2), (r1,-ep/2), (r1,ep/2), (r0,ep/2), (r0,-ep/2)], repere(V(c), axe), mat, n)
def tube(pts, r, mat, nom='Tube', n=6, lisse=False): return tuyau(nom, [V(p) for p in pts], r, mat, lisse=lisse, n=n)
def pave(nom, c, d, mat, Mx=None, bv=.25): return boite(nom, c, d, mat, bv, Mx)
def plat(a, b, w, e, mat, haut=UZ, nom='Fer'):
    """fer plat de a à b, sans biseau (12 triangles)"""
    a, b = V(a), V(b); d = b-a; L = d.length; M = base3((a+b)/2, d, haut); h = V((L, w, e))/2
    Vv = [tuple(M@V((h.x*i, h.y*j, h.z*k))) for k in (-1,1) for i, j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    return maillage(nom, Vv, [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], mat, lisse=30.)

# ============================================================ cotes
YAV, ZAV, RAV, XAV = -60., 35., 35., 50.      # essieu avant, voie 1000, roues Ø 700
YAR, ZAR, RAR = 90., 30., 30.                 # roue motrice Ø 600
W_AR = 1./(2*math.pi*RAR*.01); W_AV = 1./(2*math.pi*RAV*.01)   # tours/s à 1 m/s

CH = pivot('chassis', (0, 20, 30))

# ============================================================ roues
def roue_route(c, R, cote, w, rais, larg):
    c = V(c); F = repere(c, UX); h = larg/2
    m = tour('Moyeu', [(0,-5.6), (3.2,-5.6), (3.8,-4.6), (5.4,-3.8), (5.4,3.8), (3.8,4.6), (3.2,5.6), (0,5.6)], F, 'laiton', 12); r = rotor(m, w)
    with pris(r):
        tour('Bandage', [(R-2.8,-h*.8), (R-1,-h), (R,-h*.55), (R,h*.55), (R-1,h), (R-2.8,h*.8), (R-2.8,-h*.8)], F, 'acier', 24)
        tour('Jante', [(R-5.6,-h*.55), (R-2.6,-h*.7), (R-2.6,h*.7), (R-5.6,h*.55), (R-5.6,-h*.55)], F, 'peinture_verte', 24)
        for i in range(rais):
            a = 2*math.pi*(i+.3)/rais; d = V((0, math.cos(a), math.sin(a))); s = 1 if i % 2 else -1
            greffe = (i == 3 and cote > 0 and R > 32)
            tige(c+UX*s*3.0+d*4.6, c+d*(R-5.2), 1.25 if greffe else .95, 'cuivre' if greffe else 'acier', 'Rai', 4)
            if greffe: disque('Manchon', c+d*(R*.55)+UX*s*1.6, d, 1.5, 4.0, 'bronze', 6)
        for s in (1,-1):
            a = np.arange(rais)*2*math.pi/rais+(.12 if s > 0 else .3)
            rivets([F@V(((R-4)*math.cos(q), (R-4)*math.sin(q), s*h*.66)) for q in a], [UX*s]*rais, .55, 'bronze')
        couronne_vis(repere(c+UX*cote*3.8, UX*cote), 4.3, 5, .5, 0., 'acier')
        tour('Chapeau', [(2.6,0), (2.6,1.3), (1.4,2.2), (0,2.3)], repere(c+UX*cote*5.4, UX*cote), 'bronze', 6)
    return r
RAV_L = []
for s in (1,-1): roue_route((s*XAV, YAV, ZAV), RAV, s, W_AV, 12, 5.6)
AR = roue_route((0, YAR, ZAR), RAR, -1, W_AR, 10, 5.4)

# essieu avant coudé : poutre sous la cage, fusées à pivot
with pris(CH):
    balayage('Poutre_av', [(-42.5, YAV, 38), (-40, YAV, 36), (-35, YAV, 20.5), (-30, YAV, 19), (30, YAV, 19), (35, YAV, 20.5), (40, YAV, 36), (42.5, YAV, 38)], [(-2,-1.6), (2,-1.6), (2,1.6), (-2,1.6)], 'fer_noir', haut=UY)
    for s in (1,-1):
        tige((s*42.5, YAV, 28), (s*42.5, YAV, 44), 1.5, 'acier_poli', 'Pivot_fusee', 8); disque('Chape_fusee', (s*42.5, YAV, 41), UZ, 2.8, 2.4, 'bronze', 10); disque('Chape_fusee', (s*42.5, YAV, 31.5), UZ, 2.8, 2.4, 'bronze', 10)
        graisseur((s*42.5, YAV, 44), UZ, .9)
        tige((s*42.5, YAV, ZAV), (s*55, YAV, ZAV), 1.6, 'acier_poli', 'Fusee', 8)
        tambour = disque('Tambour_av', (s*44.6, YAV, ZAV), UX, 4.6, 2.0, 'fonte', 12)
        tige((s*42.5, YAV, 33), (s*40, YAV+13, 30), 1.1, 'fer_noir', 'Levier_dir'); disque('Rotule_dir', (s*40, YAV+13, 30), UZ, 1.6, 2.4, 'laiton', 8)
    tige((-40, YAV+13, 30), (40, YAV+13, 30), .9, 'acier', 'Barre_accouplement', 6)
    for x in (-9, 14): anneau('Manchon_barre', (x, YAV+13, 30), UX, 0, 1.5, 3.0, 'laiton', 8)

# ============================================================ cage à huit alvéoles (660 x 620, fond à 250)
XC = (-23.4, -7.8, 7.8, 23.4); YC = (-72., -48.)
COND = 2                                       # troisième alvéole condamnée
CORN = [(-1.1,-1.1), (1.1,-1.1), (1.1,-.5), (-.5,-.5), (-.5,1.1), (-1.1,1.1)]
with pris(CH):
    for z in (23.0, 44.5):
        for x in (-32.6, 32.6): plat((x, -90.5, z), (x, -29.5, z), 1.8, 1.8, 'fer_noir')
        for y in (-90.5, -29.5): plat((-33.4, y, z), (33.4, y, z), 1.8, 1.8, 'fer_noir')
    for x in (-32.6, 32.6):
        for y in (-90.5, -29.5):
            balayage('Corniere', [(x, y, 21.5), (x, y, 46.5)], CORN, 'fer_noir', haut=V((-x, -(y+60), 0)).normalized())
            rivets([V((x+math.copysign(1.0, x), y, z)) for z in (23, 30, 44.5)], [UX*math.copysign(1,x)]*3, .7, 'bronze')
            disque('Cabochon', (x, y, 47.2), UZ, 1.5, 1.6, 'laiton', 8)
        for y in (-70, -50): plat((x, y, 23), (x, y+(3 if x > 0 else -2), 44.5), 1.2, .6, 'fer_noir', UX)
    # flancs : croisillons et tôles rapportées
    plat((33.1, -89.5, 23), (33.1, -60.5, 44.5), 1.4, .5, 'fer_noir', UX); plat((33.1, -59.5, 44.5), (33.1, -30.5, 23), 1.4, .5, 'fer_noir', UX)
    plat((-33.1, -59.5, 23), (-33.1, -30.5, 44.5), 1.4, .5, 'fer_noir', UX)
    pave('Tole_flanc', (-33.3, -75, 33.5), (.5, 24, 22), 'tole_rouillee', bv=.1)
    rivets([V((-33.7, y, z)) for y in (-85.5, -78, -71, -64.5) for z in (28, 40)], [-UX]*8, .65, 'acier')
    # rails d'acier frotté, deux par alvéole, et traverses de taquets
    for i, x in enumerate(XC):
        for j, y in enumerate(YC):
            for dx in (-4.4, 4.4):
                tordu = (i == COND and j == 0 and dx > 0)
                if tordu: balayage('Rail_fausse', [(x+dx, y-11.5, 25.2), (x+dx+1.0, y-2, 25.4), (x+dx+2.6, y+4, 27.0), (x+dx, y+11.5, 25.2)], [(-.6,-.5), (.6,-.5), (.6,.5), (-.6,.5)], 'acier')
                else: plat((x+dx, y-11.5, 25.55), (x+dx, y+11.5, 25.55), 1.2, 1.1, 'acier_poli')
    for y in (-85.5, -61, -59, -34.5): plat((-33, y, 24.6), (33, y, 24.6), 2.0, 1.8, 'fer_noir')
    for y in (-59.9,): plat((-33, y, 40), (33, y, 40), .8, 1.6, 'fer_noir')
    for x in (-15.6, 0, 15.6):
        for y in (-90, -60, -30): tige((x, y, 23), (x, y, 45), .55, 'fer_noir', 'Montant', 5)
        plat((x, -90, 44.8), (x, -30, 44.8), .8, .8, 'fer_noir')
    # taquets à ressort sur les traverses avant et arrière
    for i, x in enumerate(XC):
        for y, sy in ((-90.5, -1), (-29.5, 1)):
            if i == COND and sy < 0:
                for dx in (-1.2, 1.2): tige((x+dx, y, 45), (x+dx*1.3, y-.6, 46.8), .45, 'tole_rouillee', 'Taquet_arrache', 5)
                continue
            plat((x, y+sy*.6, 45.4), (x, y-sy*3.2, 47.2), 2.2, .5, 'laiton_mat', UZ)
            disque('Axe_taquet', (x, y+sy*.6, 45.6), UX, .8, 3.0, 'acier', 6); tige((x, y+sy*1.1, 42), (x, y+sy*.8, 45.4), .55, 'acier', 'Ressort_lame', 5)
    plaque_id((-12, -91.42, 34), -UY, [('CAISSE PRISE, 0,1 TH DUE.', 1.9)], 36, 5, 'laiton_mat')
    for x in (-28, 4): plat((x, -91, 23), (x, -91.2, 36), 1.6, .5, 'fer_noir', UY)
    for x in (-27, 27):
        tige((x, -90.5, 23), (x, -94, 23), 1.0, 'fer_noir'); disque('Tampon', (x, -94.3, 23), UY, 2.6, 1.6, 'porcelaine' if x < 0 else 'fonte', 10)

# potasse séchée : croûte et stalactites sous les alvéoles
rg = np.random.default_rng(417)
def croute(p, r, k):
    tour('Potasse', [(r,0), (r*.7,.45), (r*.3,.7), (0,.75)], repere(p, UZ), 'porcelaine', 6, mod=lambda a, j: (j < 2)*r*(.25*np.sin(3*a+k)+.15*np.sin(5*a+2*k)))
with pris(CH):
    for i, x in enumerate(XC):
        for j, y in enumerate(YC):
            k = i*3+j
            croute((x+rg.uniform(-3,3), -90.5 if j == 0 else -29.5, 23.7), rg.uniform(1.0, 2.2), k)
            for _ in range(2):
                p = V((x+rg.uniform(-6,6), -91.2 if j == 0 else -28.8, 22.4)); l = rg.uniform(1.2, 4.5)
                tour('Coulure', [(0,0), (.55,l), (0,l+.2)], repere(p-UZ*l, UZ), 'porcelaine', 4)

# ============================================================ les huit caisses (330 x 140 x 230), chacune sur son pivot
CAISSES = []
TEINTES = ['peinture_verte', 'peinture_verte', 'tole_rouillee', 'peinture_verte', 'tole', 'peinture_verte', 'peinture_bleue', 'peinture_verte']
NUMS = ['2961', '0388', '1187', '4024', '0912', '2207', '3350', '0071']
HC = 33.
def caisse(i, x, y, mat, num):
    c = V((x, y, 26+HC/2)); p = pivot(f'caisse_{i+1}', c, CH)
    dz = .0
    with pris(p):
        pave('Caisse', (x, y, 26+HC/2), (13.2, 22.4, HC), mat, bv=.55)
        for z in (27.2, 57.6):
            anneau_ = [(x-6.8, y-11.4, z), (x+6.8, y-11.4, z), (x+6.8, y+11.4, z), (x-6.8, y+11.4, z)]
            for k in range(4): plat(anneau_[k], anneau_[(k+1) % 4], .7, 1.3, 'fer_noir', UZ)
        for s in (1,-1):
            plat((x+s*6.7, y, 29), (x+s*6.7, y, 44), 3.4, .5, mat, UX*s)
            disque('Tourillon', (x+s*7.3, y, 52.5), UX, 1.25, 1.6, 'acier_poli', 6)
            disque('Platine_tourillon', (x+s*6.7, y, 52.5), UX, 2.6, .5, 'laiton_mat', 6)
        if i != COND:
            tour('Temoin_serti', [(0,0), (2.3,0), (2.3,1.0), (0,1.2)], repere((x, y+1.0, 58.6), UZ), 'laiton', 6); tour('Temoin', [(1.8,.6), (1.6,2.3), (0,3.2)], repere((x, y+1.0, 58.6), UZ), 'lampe', 6)
        for s, lg in ((-1, 5.6), (1, 4.2)):           # lames de laiton en l'air, détrompées
            disque('Isolant', (x+s*3.3, y, 59.6), UZ, 2.0, 1.4, 'porcelaine', 6)
            plaque('Lame', [[(-lg/2,0), (lg/2,0), (lg/2,4.8), (lg/4,6.4), (-lg/4,6.4), (-lg/2,4.8)]], .55, base3((x+s*3.3, y, 60.0), UY, UX), 'laiton', .08)
        for dy in (7.4,):
            for dx in (-3.2 if i % 2 else 3.2,): tour('Event', [(1.1,0), (1.1,.9), (.6,1.1), (0,1.2)], repere((x+dx, y+dy, 59), UZ), 'acier' if (dx+dy) < 8 else 'laiton_mat', 6)
        plat((x-3.3, y-4.4, 59.15), (x+3.3, y-4.4, 59.15), 1.4, .5, 'cuivre')
        # plaque émaillée de face : numéro
        yf = y-11.3 if y < -60 else y+11.3; n = -UY if y < -60 else UY
        pave('Email', (x, yf, 52), (8.4, .35, 3.8), 'email_blanc', bv=0)
        if y < -60 or i == 5: texte(num, base3((x, yf+n.y*.18, 52), UX*(-n.y), n), 2.7)
        for k in range(3): plat((x-4+k*1.1, yf-n.y*.08, 33), (x-3.6+k*1.1, yf-n.y*.08, 37), .35, .18, 'porcelaine', n)
        rivets([V((x+s*5.4, yf, z)) for s in (1,-1) for z in (30, 55)], [n]*4, .5, 'acier')
        if i % 2: croute((x+rg.uniform(-4,4), y+rg.uniform(-8,8), 58.9), rg.uniform(.8,1.6), i)
    CAISSES.append(p); return p
for i in range(8): caisse(i, XC[i % 4], YC[i//4], TEINTES[i], NUMS[i])
# la condamnée : fil de fer torsadé autour de la caisse et de la traverse
with pris(CAISSES[COND]):
    x = XC[COND]; y = YC[0]
    fil = [(x-7.4, y-11.9, 44), (x-4, y-12.1, 49), (x+4, y-12.1, 47), (x+7.4, y-11.9, 51), (x+7.6, y, 49), (x+7.4, y+11.6, 47), (x-7.4, y+11.6, 50), (x-7.6, y, 47), (x-7.4, y-11.9, 44), (x-2, y-19, 45), (x, y-19.6, 43)]
    tube(fil[:9], .55, 'acier_poli', 'Fil', 3); tube(fil[8:], .55, 'acier_poli', 'Fil_pendant', 3)
    tube([(x-7.6, y-9, 44), (x-4.6, y-11.8, 59.4), (x+1, y-2, 59.8), (x+4.6, y+11.8, 59.4), (x+7.6, y+9, 44)], .55, 'acier_poli', 'Fil_dessus', 4)
    tube([(x+7.6, y-9, 44), (x+4.6, y-11.8, 59.4), (x-1, y-2, 60.2), (x-4.6, y+11.8, 59.4), (x-7.6, y+9, 44)], .55, 'acier_poli', 'Fil_dessus', 4)
    tube([V((x, y-19.6, 43))+V((1.1*math.cos(a), a*.22, 1.1*math.sin(a))) for a in np.linspace(0, 12, 17)], .45, 'acier_poli', 'Torsade', 4)

# ============================================================ châssis arrière : longerons, selle, batteries propres
with pris(CH):
    for s in (1,-1):
        balayage('Longeron', [(s*16, -29, 23), (s*16, -18, 31), (s*16, 20, 33), (s*14, 44, 37), (s*9, 62, 36), (s*8, 90, 30)], [(-1.5,-2.2), (1.5,-2.2), (1.5,2.2), (-1.5,2.2)], 'fer_noir')
        balayage('Tube_selle', [(s*15, -27, 26), (s*17.5, -24, 62), (s*16, -14, 72), (s*13, 22, 74), (s*11, 40, 70), (s*9, 62, 66), (s*7.5, 90, 30)], [(-1.2,-1.2), (1.2,-1.2), (1.2,1.2), (-1.2,1.2)], 'fer_noir', haut=UX)
        disque('Patte_roue', (s*8, YAR, ZAR), UX, 3.6, 2.2, 'fonte', 10); couronne_vis(repere((s*9.2, YAR, ZAR), UX*s), 2.4, 3, .55, mat='laiton'); graisseur((s*8, YAR, 33), UZ, .8)
    tige((-8, YAR, ZAR), (8, YAR, ZAR), 1.3, 'acier_poli', 'Essieu_ar', 8)
    for y, z, x in ((-28, 23, 17), (16, 33, 17), (44, 37, 14), (-20, 66, 17), (30, 72, 12.5)): tige((-x, y, z), (x, y, z), 1.2, 'fer_noir', 'Traverse')
    # selle : tôle larmée et charnière de taille
    plaque('Selle', [[(-15,-12), (15,-12), (13,22), (7,34), (-7,34), (-13,22)], rectangle(8, 6, 1.5, y=4)], 1.6, Matrix.Translation((0, 6, 74.6)), 'plaque_sol', .25)
    rivets([V((s*x, y, 75.5)) for s in (1,-1) for x, y in ((13, -4), (13, 14), (10, 34), (13, 26))], [UZ]*8, .7, 'bronze')
    for s in (1,-1):
        plaque('Chape_taille', [[(-7,0), (7,0), (4,10), (0,12.5), (-4,10)], cercle(0, 9, 1.6)], 2.0, base3((s*9.4, 26, 75), UY, UX), 'fonte', .3)
    # berceau et les deux caisses de selle, couchées
    for s in (1,-1):
        x = s*7.6
        pave('Caisse_selle', (x, -5.5, 48), (13.6, 33, 21), 'peinture_verte' if s > 0 else 'peinture_noire', bv=.6)
        for y in (-17, 5):
            plat((x-7, y, 58.7), (x+7, y, 58.7), 2.0, .6, 'fer_noir'); plat((x+s*6.95, y, 38), (x+s*6.95, y, 59), 2.0, .5, 'fer_noir', UX*s)
            disque('Ecrou_etrier', (x+s*7.5, y, 56), UX, 1.1, .9, 'laiton', 6)
        for k in range(3): plat((x+s*6.9, -12+k*5.2, 41.5), (x+s*6.9, -12+k*5.2, 50.5), 2.4, .3, 'trou', UX*s) if True else pave('Ouie', (x+s*6.9, -12+k*5.2, 46), (.3, 2.4, 9), 'trou', bv=.05)
        for y in (-20, 9):
            disque('Borne_selle', (x, y, 59.2), UZ, 1.3, 2.0, 'laiton', 6); vis((x, y, 60.6), UZ, .55, 'laiton')
        croute((x, -21, 37.6), 2.4, 3)
    tube([(-7.6, -20, 60.4), (-2, -23, 63), (7.6, -20, 60.4)], .75, 'cuivre', 'Pont_parallele', 6, True)
    tube([(-7.6, 9, 60.4), (-2, 13, 63), (7.6, 9, 60.4)], .75, 'cuivre', 'Pont_parallele', 6, True)
    for x, y in ((7.6, 9), (-7.6, 9)): flexible([(x, y, 60.6), (x*.9, 17, 62), (x*.5-3, 24, 58), (-7, 29, 54.5)], .65, 'fer_noir', pas=5.5, colliers=False)
    for x in (-13, 13): tige((x, -22, 37), (x, 10, 37), 1.0, 'fer_noir', 'Berceau')
    vapeur((0, -16, 62), (0, 0, 1), .06, .03, .15, rythme=.6, parent=CH)

# ============================================================ transmission : moteur 24 V, pignon 14 / roue 70 (m 2), chaîne 12 / 45
MY, MZ = 29., 48.
F_P = base3((12.6, MY, MZ), UY, UX)
F_G, PH = engrener(F_P, .2, 14, 70, math.radians(-22))
PI = F_G.translation.copy()
W_I = W_AR*45/12; W_M = -W_I*70/14
with pris(CH):
    tour('Carcasse', [(0,-13), (4.5,-13), (5,-11), (6.4,-10.6), (6.4,3), (5,3.8), (2,4.4), (0,4.4)], repere((0, MY, MZ), UX), 'fonte', 16)
    for x in (-8, -5.6, -3.2, -.8, 1.6): anneau('Ailette_moteur', (x, MY, MZ), UX, 6.2, 7.3, .7, 'fonte', 12)
    couronne_vis(repere((3.6, MY, MZ), UX), 4.6, 5, .5, .2, 'laiton')
    # collecteur apparent au bout gauche : lames de cuivre, deux porte-balais à ressort
    for y in (-3.6, 3.6):
        for z in (-3.6, 3.6): tige((-10.5, MY+y, MZ+z), (-18.9, MY+y, MZ+z), .45, 'acier', 'Entretoise', 5)
    anneau('Flasque_coll', (-19, MY, MZ), UX, 3.6, 5.8, .9, 'fer_noir', 12)
    for dz in (-1,1):
        pave('Porte_balai', (-16, MY, MZ+dz*4.9), (2.4, 2.4, 3.0), 'laiton_mat'); pave('Balai', (-16, MY, MZ+dz*3.2), (1.6, 1.6, 1.0), 'charbon', bv=.1)
        tube([(-16, MY, MZ+dz*6.4), (-13, MY-5, MZ+dz*7), (-7, MY, MZ+dz*3)], .5, 'peinture_rouge' if dz > 0 else 'peinture_noire', 'Cable_balai', 5, True)
    for y in (-4, 4): tige((-3, MY+y, MZ-4.6), (-3, MY+y*1.6, 36), 1.3, 'fonte', 'Patte_moteur')
    for y, z in ((PI.y, PI.z),):
        for x in (-15, 15): 
            disque('Palier_inter', (x, y, z), UX, 2.6, 2.2, 'bronze', 10); tige((x, y, z-1.5), (x*1.04, y+3, 36), 1.0, 'fonte', 'Chaise'); graisseur((x, y, z+2.4), UZ, .8)
    tige((-16.5, PI.y, PI.z), (16.5, PI.y, PI.z), .9, 'acier_poli', 'Arbre_inter', 8)
    # échauffement du moteur
    vapeur((-6, MY, MZ+9), (0, 0, 1), .15, .12, .2, genre='chaleur', parent=CH)
    a = disque('Arbre_moteur', (9, MY, MZ), UX, .75, 10, 'acier_poli', 8)
    # collecteur tournant
    tige((-19.4, MY, MZ), (-12.5, MY, MZ), .8, 'acier_poli', 'Bout_arbre', 8)
    col = tour('Collecteur', [(0,-2), (2.4,-2), (2.4,2), (0,2)], repere((-16, MY, MZ), UX), 'cuivre', 10); rc = rotor(col, W_M)
    with pris(rc):
        for k in range(10):
            q = 2*math.pi*k/10; plat((-17.7, MY+2.33*math.cos(q), MZ+2.33*math.sin(q)), (-14.3, MY+2.33*math.cos(q), MZ+2.33*math.sin(q)), .25, .3, 'encre', V((0, math.cos(q), math.sin(q))))
    roue('Pignon_moteur_14', .2, 14, 1.4, F_P, 'acier', W_M, trou=.5, k=2)
    g = roue('Roue_70', .2, 70, .9, F_G@Matrix.Rotation(PH, 4, 'Z'), 'laiton', W_I, trou=.9, bras=5, moyeu=1.9, k=2)
    o, rs = couronne_chaine((8.6, PI.y, PI.z), 12, 2.5, .8, 'laiton_mat', W_I)
    o2, rb = couronne_chaine((8.6, YAR, ZAR), 45, 2.5, .8, 'laiton', W_AR)
    disque('Flasque_couronne', (7.4, YAR, ZAR), UX, 5.0, 2.0, 'fonte', 12)
    d = V((0, YAR-PI.y, ZAR-PI.z)); ang = math.atan2(d.z, d.y); L = d.length; b = math.asin((rb-rs)/L)
    pts = []
    for k in range(9):
        q = ang+math.pi/2+b+(math.pi-2*b)*k/8; pts.append((8.6, PI.y+rs*math.cos(q), PI.z+rs*math.sin(q)))
    for k in range(17):
        q = ang-math.pi/2-b+(math.pi+2*b)*k/16; pts.append((8.6, YAR+rb*math.cos(q), ZAR+rb*math.sin(q)))
    chaine_blocs(pts, 2.5, 1.1)
    # carter ajouré : un cerceau et quatre entretoises, la chaîne reste visible
    def contour_c(e):
        out = []
        for k in range(9):
            q = ang+math.pi/2+b+(math.pi-2*b)*k/8; out.append((PI.y+(rs+e)*math.cos(q), PI.z+(rs+e)*math.sin(q)))
        for k in range(21):
            q = ang-math.pi/2-b+(math.pi+2*b)*k/20; out.append((YAR+(rb+e)*math.cos(q), ZAR+(rb+e)*math.sin(q)))
        return out
    Mc = Matrix(((0,0,1,10.4), (1,0,0,0), (0,1,0,0), (0,0,0,1)))
    plaque('Carter', [contour_c(3.0), contour_c(1.1)[::-1]], .7, Mc, 'peinture_noire', .15)
    qs = contour_c(2.0)
    rivets([V((10.8, *qs[k])) for k in range(0, len(qs), 3)], [UX]*len(range(0, len(qs), 3)), .55, 'laiton')
    plat((10.4, 52, PI.z-1.5), (10.4, 55, 34), 1.4, .6, 'fer_noir', UX)

# frein à ruban sur tambour, côté droit, et pédale
with pris(AR):
    disque('Tambour_frein', (-7.2, YAR, ZAR), UX, 8.0, 3.0, 'fonte', 20); couronne_vis(repere((-8.8, YAR, ZAR), -UX), 5.4, 5, .6, mat='laiton')
with pris(CH):
    balayage('Ruban_frein', [(-7.2, YAR+8.4*math.cos(q), ZAR+8.4*math.sin(q)) for q in np.linspace(-.4, 4.2, 15)], [(-1.3,-.3), (1.3,-.3), (1.3,.3), (-1.3,.3)], 'mailles', haut=UX)
    tige((-7.2, YAR+8.4*math.cos(4.2), ZAR+8.4*math.sin(4.2)), (-12, 42, 26), .55, 'acier', 'Tringle_frein')
    tige((-22, 36, 28), (-10, 36, 30), .9, 'fer_noir'); plat((-16, 36, 28.5), (-16, 36, 36), 1.6, .7, 'fer_noir', UX); plat((-12, 42, 26), (-18, 34, 25), 2.0, .8, 'fer_noir')
    disque('Pedale', (-22, 35, 26.5), UX, 2.4, 6.0, 'acier_poli', 8)
    # burette sur le châssis, côté gauche
    anneau('Panier_burette', (20.5, 14, 38), UZ, 2.7, 3.9, 1.2, 'fer_noir', 10); plat((16, 14, 34.6), (19, 14, 36.6), 3.0, 1.4, 'fer_noir'); plat((18, 14, 36.4), (21, 14, 36.4), 5.0, .8, 'fer_noir'); plat((17.9, 14, 36), (17.9, 14, 38.4), 2.0, .8, 'fer_noir', UX)
    tour('Burette', [(0,0), (2.9,0), (3.0,6.5), (1.2,8.8), (.9,10), (1.3,10.4), (0,11.5)], Matrix.Translation((20.5, 14, 36.5)), 'cuivre', 10); tube([(20.5,14,46), (21.5,11,50), (23,8,49)], .35, 'laiton', 'Bec', 5)

# garde-boue arrière, et le seul garde-boue avant qui reste
def gardeboue(x, y, z, r, a0, a1, larg, mat, n=14):
    pts = [(x, y+r*math.cos(a), z+r*math.sin(a)) for a in np.linspace(a0, a1, n)]
    balayage('Garde_boue', pts, [(-larg/2,-.9), (-larg/4,0), (0,.3), (larg/4,0), (larg/2,-.9), (larg/2,-.5), (0,.8), (-larg/2,-.5)], mat, haut=UX)
    return pts
with pris(CH):
    p = gardeboue(0, YAR, ZAR, 33, math.radians(8), math.radians(122), 9.0, 'peinture_noire')
    for k in (2, 8): 
        for s in (1,-1): tige((s*4, p[k][1], p[k][2]), (s*8, YAR, ZAR), .55, 'fer_noir', 'Hauban', 5)
    tige((0, p[10][1], p[10][2]), (s*9, 62, 66), .7, 'fer_noir')
    q = gardeboue(XAV, YAV, ZAV, 38, math.radians(35), math.radians(150), 8.0, 'tole', 12)
    for k in (3, 8): tige((XAV-3.4, q[k][1], q[k][2]-.5), (42.5, YAV, 43), .7, 'fer_noir', 'Hauban', 5)
    rivets([V((XAV, q[k][1], q[k][2]+.9)) for k in (1, 3, 5, 7, 8, 10)], [UZ]*6, .6, 'bronze')
    # côté droit : il ne reste que les deux pattes tordues
    tige((-42.5, YAV, 43), (-47, YAV-13, 63), .7, 'tole_rouillee'); tige((-42.5, YAV, 43), (-47, YAV+17, 62), .7, 'tole_rouillee')
    # feu arrière au bout du garde-boue
    disque('Feu', (0, p[1][1]+1.2, p[1][2]+.6), UY, 2.4, 2.4, 'laiton_mat', 10); disque('Verre_feu', (0, p[1][1]+2.6, p[1][2]+.6), UY, 1.7, .8, 'signal_rouge', 8)

# ============================================================ buste étroit, penché sur la cage
H = V((0, 26, 84)); NK = V((0, -6, 157))
SP = (NK-H).normalized(); LS = (NK-H).length
BU = pivot('buste', H, CH)
FB = base3(H, UX, SP)                       # x gauche, y vers le dos, z le long de l'échine
def fb(x, y, z): return FB@V((x, y, z))
def coque(sections, mat, n=24, nom='Coque', e=3.2):
    """peau fermée : sections (z, demi-largeur, demi-profondeur, y) en superellipse, dans le repère du buste"""
    a = np.linspace(0, 2*np.pi, n, endpoint=False); ca, sa = np.cos(a), np.sin(a); Vv = []; F = []
    for z, w, d, y in sections:
        for c, s in zip(ca, sa): Vv.append(tuple(fb(w*math.copysign(abs(c)**(2/e), c), y+d*math.copysign(abs(s)**(2/e), s), z)))
    for i in range(len(sections)-1):
        for j in range(n): F.append((i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j))
    F += [tuple(range(n))[::-1], tuple((len(sections)-1)*n+j for j in range(n))]
    return maillage(nom, Vv, F, mat, lisse=40.)
with pris(BU):
    # taille : axe, joues, deux longerons d'échine, vertèbres
    tige((-12.5, H.y, H.z), (12.5, H.y, H.z), 1.5, 'acier_poli', 'Axe_taille', 8)
    for s in (1,-1):
        disque('Ecrou_taille', (s*12.4, H.y, H.z), UX, 2.6, 1.6, 'laiton', 6)
        disque('Moyeu_taille', (s*6.6, H.y, H.z), UX, 3.6, 2.6, 'bronze', 12)
        longeron(fb(0,0,0), fb(0,0,40), UX, 3.6, 3.0, 1.5, s*6.6, 'fer_noir', 3)
    for z in (9, 17.5, 26):
        tour('Vertebre', [(0,-1.6), (3.4,-1.6), (4.4,-.6), (4.4,.6), (3.4,1.6), (0,1.6)], repere(fb(0, 0, z), SP), 'laiton_mat', 10)
        tige(fb(-6.6, 0, z), fb(6.6, 0, z), .8, 'acier', 'Entretoise', 5)
    tige(fb(0, 0, 70), NK+SP*1.0, 3.0, 'fer_noir', 'Colonne_col', 8)
    ressort(fb(0, -4, 4), fb(0, -4.6, 36), 2.1, .45, 7, 'acier')
    # coffre de laiton
    coque([(34, 7.5, 6, 0), (37, 10.5, 8, -.3), (48, 12.6, 9.4, -.8), (59, 14, 9.6, -.6), (66, 13.4, 8.6, 0), (71, 9, 6.5, .2), (73.5, 4.5, 4, 0)], 'laiton')
    for z, w, d, y in ((37.3, 10.9, 8.4, -.3), (48.5, 13.0, 9.8, -.8), (66, 13.8, 9.0, 0)):
        a = np.linspace(0, 2*math.pi, 23)
        balayage('Cerclage', [fb(w*math.copysign(abs(math.cos(t))**.625, math.cos(t)), y+d*math.copysign(abs(math.sin(t))**.625, math.sin(t)), z) for t in a[:-1]], [(-.3,-.9), (.3,-.9), (.3,.9), (-.3,.9)], 'bronze', haut=SP, ferme=True)
        rivets([fb(x, y-d-.25, z) for x in (-7, -2.4, 2.4, 7)], [-(FB.to_3x3()@UY)]*4, .6, 'acier')
    AVN = -(FB.to_3x3()@UY); ARN = -AVN
    # greffe : tôle rapportée de travers sur le flanc droit de la poitrine
    plaque('Greffe_buste', [[(-5,-6), (5.5,-4.6), (4.4,6.4), (-4,5)]], .5, base3(fb(-6.6, -10.1, 56), UX, AVN), 'tole_rouillee', .1)
    for x, z in ((-10.5, 51), (-3, 52), (-3.6, 61), (-9.8, 60)): vis(fb(x, -10.45, z), AVN, .6, 'acier' if z > 55 else 'laiton')
    plaque_id(fb(4.6, -10.2, 54.5), AVN, [('TRP 0388', 2.1), ('FONDERIE', 1.6)], 12.6, 7.4, 'laiton_mat', haut=SP)
    # ouïes de la pompe
    for k in range(4):
        z = 40.5+k*2.2; w = np.interp(z, (37, 48, 59), (10.5, 12.6, 14)); d = np.interp(z, (37, 48, 59), (8, 9.4, 9.6)); yc = np.interp(z, (37, 48, 59), (-.3, -.8, -.6))
        yf_ = yc-d*(1-(7.5/w)**3.2)**(1/3.2)
        pave('Ouie_buste', (0,0,0), (6.4, 1.0, .9), 'trou', Matrix.Translation(fb(4.4, yf_, z))@FB.to_3x3().to_4x4(), bv=.05)
    # dos : fenêtre d'horlogerie, barillet d'esprit remonté par la roue
    pave('Fond_mouvement', (0,0,0), (19, .8, 22), 'peinture_noire', Matrix.Translation(fb(0, 9.2, 52))@FB.to_3x3().to_4x4())
    plaque('Lunette_mouvement', [rectangle(21, 24, 4), rectangle(17.4, 20.4, 3)], .9, base3(fb(0, 11.8, 52), -UX, ARN), 'laiton', .2)
    couronne_vis(base3(fb(0, 12.3, 52), -UX, ARN), 11.0, 6, .6, 0., 'acier', a0=.5)
    for x in (-9.5, 9.5):
        for z in (42, 62): tige(fb(x, 8.8, z), fb(x, 12, z), .8, 'bronze', 'Colonnette', 5)
A0 = base3(fb(1.6, 10.4, 49.5), -UX, ARN)
with pris(BU): tige(fb(1.6, 9.2, 49.5), fb(1.6, 11, 49.5), .8, 'acier_poli', 'Arbre_barillet')
with pris(BU):
    axes, _ = train('Mouvement', A0, [(.4, 22, 12, math.radians(52)), (.4, 16, 12, math.radians(-62))], .12, mats=('laiton', 'cuivre', 'laiton_mat'), ep=.7, pas_z=1.15)
    for A_ in axes[1:]: p_ = A_.translation; tige(p_-ARN*1.4, p_+ARN*2.2, .75, 'acier_poli', 'Arbre_mobile')
    pave('Echappement', (0,0,0), (4.4, 1.6, 2.6), 'laiton_mat', Matrix.Translation(fb(-5.6, 10, 58.5))@FB.to_3x3().to_4x4())
    b = disque('Balancier', fb(-5.6, 11.2, 58.5), ARN, 2.6, .35, 'acier_poli', 12)
    oscillant(b, 1.6, 2.5)
    # pompe à huile et son moteur 24 V, sous le coffre
    tour('Moteur_pompe', [(0,-5), (2.8,-5), (3.6,-4), (3.6,3), (2.8,4), (0,4.4)], repere(fb(-1, 7.4, 29.5), UX), 'fonte', 12)
    for x in (-3.6, -1.6, .4): anneau('Ailette_pompe', fb(x, 7.4, 29.5), UX, 3.4, 4.2, .5, 'fonte', 12)
    pave('Pompe', (0,0,0), (4.6, 6, 6.6), 'bronze', Matrix.Translation(fb(5.4, 7.4, 29.8))@FB.to_3x3().to_4x4(), bv=.8)
    for z in (27.6, 32): vis(fb(7.9, 7.4, z), UX, .6, 'laiton')
    tour('Reserve_huile', [(0,-4), (2.6,-4), (2.6,4), (1.6,5), (0,5.2)], repere(fb(5.6, 8.4, 20), SP), 'verre_ambre', 10)
    for z in (-4.2, 4.2): anneau('Frette_huile', fb(5.6, 8.4, 20+z), SP, 1.4, 3.0, 1.0, 'laiton', 10)
    tube([fb(5.6, 8.4, 25), fb(5.6, 8, 27)], .8, 'cuivre')
    for s in (1,-1):
        flexible([fb(5.4, 10.4, 31), fb(s*8, 13, 36), fb(s*13.5, 8, 50), fb(s*15.2, 2, 57)], .7, 'fer_noir', pas=7)
        tube([fb(s*4, 5.5, 29), fb(s*9, 8, 40), fb(s*12.4, 3, 45)], .5, 'cuivre', 'Retour_huile', 5, True)
    tube([(-8, H.y+1, H.z), tuple(fb(-6, 7, 14)), tuple(fb(-4, 9, 28))], .6, 'peinture_noire', 'Cable_pompe', 5, True)
    # échine : barre d'épaules
    tige(fb(-16.5, 0, 58), fb(16.5, 0, 58), 2.0, 'acier', 'Barre_epaules', 8)
    for s in (1,-1):
        disque('Collier_epaule', fb(s*14.2, 0, 58), UX, 3.8, 1.6, 'bronze', 12); couronne_vis(repere(fb(s*15, 0, 58), UX*s), 2.9, 4, .45, mat='acier')
        tige(fb(s*13, -1, 68), fb(s*17.5, -4, 68), 1.4, 'fer_noir', 'Oreille')

with pris(CH): tube([(-7, 29, 54.5), (-9, 33, 70), (-8, H.y+1, H.z)], .6, 'peinture_noire', 'Cable_pompe_bas', 5, True)

# lien de direction : la barre tringlée aux hanches
with pris(CH):
    tige((11, H.y-4, 78), (16, -20, 40), .6, 'acier', 'Tringle_dir'); tige((16, -20, 40), (14, YAV+13, 31), .6, 'acier', 'Tringle_dir'); disque('Renvoi', (16, -20, 40), UX, 2.2, 1.4, 'laiton', 8); tige((16, -20, 33), (16, -20, 40), 1.0, 'fer_noir')

# vérins de taille (huile) : de la selle au dos
for s in (1,-1):
    verin((s*11.5, 40, 76), fb(s*9.2, 7.6, 37), 3.6, 1.5, .4, pivots=(CH, BU))
    with pris(CH): disque('Chape_selle', (s*11.5, 40, 75.6), UX, 2.0, 3.2, 'fonte', 8)
    with pris(BU): tige(fb(s*5, 6, 37), fb(s*10.4, 7.6, 37), 1.0, 'acier', 'Axe_verin')
# flexible de remontage : du moyeu arrière au barillet
with pris(BU): tour('Prise_remontage', [(1.6,0), (1.6,2.4), (.9,3)], repere(fb(-8, 9, 40), V((0,.6,-1))), 'laiton', 8)
with pris(CH): flexible([(-5.8, YAR, ZAR+2), (-13, 76, 45), (-13, 46, 71), (-10.5, H.y+2, H.z)], .6, 'laiton_mat', pas=7); anneau('Renvoi_taille', (-9.6, H.y, H.z), UX, 1.4, 3.3, 2.2, 'laiton', 10)
with pris(BU): flexible([(-10.5, H.y+2, H.z), tuple(fb(-11, 9, 14)), tuple(fb(-11, 11, 30)), tuple(fb(-8, 9.5, 40))], .6, 'laiton_mat', pas=9)

# ============================================================ tête : un voltmètre rond Ø 180
TE = pivot('tete', NK, BU)
HC_ = V((0, -13, 176)); NH = V((0, -1, -.12)).normalized(); FH = repere(HC_, NH)
with pris(BU):
    tour('Col', [(0,-4), (4.6,-4), (4.6,-1), (3.2,0), (0,.4)], repere(NK, SP), 'bronze', 12)
with pris(TE):
    tube([NK, V((0, -8, 163)), V((0, -8.5, 169))], 2.0, 'acier', 'Cou', 8, True)
    for z in (160, 163.4): anneau('Bague_cou', (0, -7.4, z), V((0,-.2,1)), 1.6, 2.9, 1.4, 'laiton', 10)
    for s in (1,-1): flexible([(s*3, -3, 157), (s*6.4, -2, 166), (s*4.6, -5, 173)], .45, 'fer_noir', pas=3.5, colliers=False)
    tour('Caisson', [(0,-9.6), (4,-9.4), (7.6,-7.8), (9.4,-5), (10.2,-.6), (10.4,.4), (9,.4)], FH, 'laiton', 28)
    anneau('Jonc_tete', HC_-NH*3.4, NH, 9.6, 10.4, 1.0, 'bronze', 28)
    av = set(bpy.data.objects)
    cadran(FH, 9.0, 30, 26, 22, divisions=30)
    tour('Canon', [(1.4,0), (1.4,4.1), (0,4.1)], FH, 'laiton', 8)
    aiguille = [o for o in set(bpy.data.objects)-av if o.name.startswith('Aiguille')]
    for o in set(bpy.data.objects)-av: o['suie'] = .05
    for o in aiguille: o.scale = (1., 2.6, 1.); o.data.materials.clear(); o.data.materials.append(M['encre_rouge'])
    UPH = (UZ-NH*NH.z).normalized(); FT = base3(HC_, UPH.cross(NH), NH); ZF = 9*.42+.02
    def pol(v, r):
        a = math.radians(135-270*v/30)+math.pi/2; return (r*math.cos(a), r*math.sin(a))
    for v in (0, 10, 30):
        x, y = pol(v, 4.5); texte(str(v), FT@Matrix.Translation((x, y, ZF)), 1.7)
    x, y = pol(24, 4.3); texte('24', FT@Matrix.Translation((x, y, ZF+.05))@Matrix.Rotation(.12, 4, 'Z'), 2.3, 'encre_rouge')
    couronne_vis(FT, 9.6, 6, .55, 9*.66, 'fer_noir', a0=.2)
    # auvent de pluie en tôle, de travers, qui fait sa mine
    a = np.linspace(math.radians(28), math.radians(150), 12)
    Vv = [tuple(FT@V((r*math.cos(t+.1), r*math.sin(t+.1), z))) for r, z in ((10.2, -.4), (10.9, 5.0), (11.6, 9.2)) for t in a]
    maillage('Auvent', Vv, [(i*12+j, i*12+j+1, (i+1)*12+j+1, (i+1)*12+j) for i in range(2) for j in range(11)], 'fer_noir', lisse=60.)
    tube([Vv[24+j] for j in range(12)], .42, 'bronze', 'Ourlet_auvent', 5)
    # lentille Ø 20 sous le cadran : le regard
    LP = V((0, -18.4, 163.2)); FL = repere(LP, V((0,-1,-.3)))
    tour('Tube_lentille', [(2.7,-4), (2.7,.4), (3.2,.8), (3.2,2.4), (2.2,2.6), (2.0,1.0)], FL, 'laiton_mat', 14)
    tour('Fond_lentille', [(2.8,.6), (0,.6)], FL, 'trou', 10); tour('Iris', [(.9,.4), (.7,1.3), (0,1.4)], FL, 'lampe', 8)
    tour('Lentille', [(2.1,1.6), (1.3,2.3), (0,2.6)], FL, 'verre', 12)
    couronne_vis(FL, 2.95, 4, .28, 2.4, 'acier', a0=.78)
    tige((0, -8, 166), LP+V((0, 1.6, .5)), 1.2, 'fer_noir')
    # clef de tarage et boulon de scellé au sommet
    tige(HC_-NH*5+UZ*8.6, HC_-NH*5+UZ*12.6, .9, 'acier', 'Vis_tarage', 6); disque('Molette', HC_-NH*5+UZ*12.8, UZ, 2.0, 1.2, 'laiton', 8)
    for s in (1,-1): disque('Borne_volt', HC_+V((s*10.6, 4.5, -2)), UX, 1.3, 2.2, 'laiton', 8)
    tube([HC_+V((-11.4, 4.5, -2)), HC_+V((-12.5, 7, -8)), V((-6, -1, 160))], .4, 'peinture_rouge', 'Fil_volt', 5, True)
    lampe(tuple(LP+V((0,-4,-1))), 6, (1.,.66,.3), 2.0, d=(0,-1,-.6), angle=90)
    ancre('regard', tuple(LP+V((0,-3,-.6))), tuple(V((0,-1,-.3)).normalized()))
AIG = pivot('aiguille', HC_+NH*ZF, TE, NH)
for o in aiguille: attacher([o], AIG)

# lanterne en col de cygne sur l'épaule gauche, au-dessus de la cage
with pris(BU):
    s0 = fb(14, -1, 68)
    tube([s0, s0+V((8, -1, 11)), V((24, -18, 161)), V((23, -36, 159)), V((22, -43, 149))], .8, 'laiton_mat', 'Col_de_cygne', 6, True)
    LA = V((22, -43.5, 148))
    tour('Reflecteur', [(1.2,1.4), (3.2,.4), (5.4,-3), (5.9,-3.4), (5.2,-3.4), (3, -.6), (1,.4)], repere(LA, UZ), 'peinture_verte', 14)
    tour('Ampoule', [(1.2,0), (2.1,-1.6), (1.9,-3.2), (0,-4.2)], repere(LA, UZ), 'verre_ambre', 10)
    tour('Douille_lanterne', [(0,1.8), (1.5,1.8), (1.5,-.4), (0,-.4)], repere(LA, UZ), 'laiton', 8)
    tour('Filament', [(.5,-1), (.7,-2.4), (0,-3)], repere(LA, UZ), 'lampe', 6)
    lampe(LA+V((0,0,-5)), 30, (1.,.66,.3), 3.0, d=(0,0,-1), angle=130)

# ============================================================ bras 360 + 360, pinces à mors de bronze
BRAS = {}
L1 = L2 = 36.
def pole(s): return (s*1.0, .45, -.15)
for s, cote in ((-1, 'droite'), (1, 'gauche')):
    S = V((s*17.6, 2.5, 137.2)); W = V((s*15, -42, 78)); K = V(cinematique2(S, W, L1, L2, pli=pole(s)))
    ep = pivot(f'epaule_{cote}', S, BU); co = pivot(f'coude_{cote}', K, ep); po = pivot(f'poignet_{cote}', W, co)
    u = (K-S).normalized(); f = (W-K).normalized()
    nu = u.cross(f).normalized()
    with pris(ep):
        tourillon(S, UX, 3.6, 5.0, 'laiton', n=5)
        for k in (1,-1): tige(S+nu*k*1.7+u*2, K+nu*k*1.7-u*2, 1.3, 'acier', 'Tube_bras', 6)
        for q in (.2, .55, .84): 
            c = S.lerp(K, q); plat(c-nu*2.9, c+nu*2.9, 2.0, 1.2, 'fer_noir' if q != .55 else 'laiton_mat', u)
        tige(S+u*8, S+u*8+V((0,0,-4.6)), 1.0, 'fer_noir', 'Ergot')
    with pris(co):
        tourillon(K, nu, 3.0, 6.4, 'bronze', n=5)
        if s < 0:   # avant-bras droit : greffe, un tube de chauffe plus gros et manchonné
            tige(K+f*2, W-f*.5, 1.7, 'cuivre', 'Avant_bras_greffe', 10)
            for q in (.2, .78): c = K.lerp(W, q); disque('Manchon_greffe', c, f, 2.5, 2.4, 'fer_noir', 10); vis(c+nu*2.4, nu, .6, 'laiton')
        else:
            for k in (1,-1): tige(K+nu*k*1.5+f*2, W+nu*k*1.5-f*.5, 1.15, 'acier', 'Tube_avant_bras', 6)
            for q in (.3, .7): c = K.lerp(W, q); plat(c-nu*2.5, c+nu*2.5, 1.8, 1.1, 'fer_noir', f)
        tige(K+f*9, K+f*9-u*0+V((0, 3.6, 1.4)), .9, 'fer_noir', 'Ergot')
        disque('Poulie_cable', K+nu*s*3.6, nu, 2.2, .9, 'laiton', 10)
        tube([K+nu*s*4+V((0,0,2)), K.lerp(W, .5)+nu*s*3.4+V((0,0,1)), W-f*3+nu*s*2.6], .28, 'acier_poli', 'Cable_mors', 4, True)
    verin(S+V((0,0,-4.6))+V((0, 3.6, 0)), S+u*19+V((0,0,-3.2)), 3.2, 1.3, .4, pivots=(BU, ep), prises=False)
    with pris(BU): tige(S+V((-s*1, 2, -2)), S+V((0, 3.6, -5)), 1.0, 'fer_noir', 'Chape_ep')
    verin(S+u*14+V((0, 4.4, 1.6)), K+f*9+V((0, 3.6, 1.4)), 2.7, 1.1, .42, pivots=(ep, co), prises=False)
    with pris(ep): tige(S+u*14, S+u*14+V((0, 4.4, 1.6)), .9, 'fer_noir', 'Chape_coude')
    with pris(BU): tube([fb(s*15.2, 2, 57), S+V((s*2.4, 6.4, -1)), S+V((0, 4.8, -5))], .65, 'peinture_noire', 'Huile_epaule', 5, True)
    with pris(ep): tube([S+V((s*2.6, 2.0, 0)), S+u*7+V((s*2.6, 5.4, 0)), S+u*14+V((0, 5.0, 1.8))], .6, 'peinture_noire', 'Huile_coude', 5, True)
    with pris(po):
        tourillon(W, UX, 2.2, 4.4, 'laiton', n=4, gr=False)
        tour('Carter_poignet', [(0,2), (2.6,1.6), (3.0,-.5), (3.0,-2.8), (2.2,-3.6), (0,-3.8)], Matrix.Translation(W), 'fer_noir', 12)
        anneau('Jonc_poignet', W+V((0,0,-1.6)), UZ, 2.9, 3.3, .8, 'laiton', 12)
        disque('Treuil_mors', W+V((-s*2.6, 0, -1.4)), UX, 1.5, 2.0, 'laiton_mat', 8)
        ancre('main', tuple(W+V((0,0,-10))), (0,0,-1), haut=-UY, parent=po, cote=cote)
    mors = []
    for k in (1,-1):
        m = pivot(f'mors_{cote}_{"arriere" if k > 0 else "avant"}', W+V((0, k*1.9, -3)), po)
        with pris(m):
            # profil (y, z relatifs au poignet) du mors fermé sur un tourillon à z = -10
            prof = [(k*.8, -2.4), (k*3.4, -3.0), (k*4.6, -6.4), (k*3.6, -10.6), (k*1.4, -12.4), (k*1.2, -11.2), (k*2.4, -9.8), (k*2.8, -7), (k*1.8, -4.6), (k*.8, -4.2)]
            prof = prof if k > 0 else prof[::-1]
            plaque('Mors', [prof], 1.3, Matrix(((0,0,1,W.x), (1,0,0,W.y), (0,1,0,W.z), (0,0,0,1))), 'fer_noir', .2)
            pave('Garniture', (W.x, W.y+k*1.75, W.z-10.1), (1.7, 1.1, 2.6), 'bronze', bv=.25)
            disque('Axe_mors', W+V((0, k*1.9, -3)), UX, .85, 2.2, 'acier_poli', 8)
        mors.append((m, k))
    pig = None
    if s > 0:
        d = K-W; an = math.atan2(d.z, d.y); Fw = base3(W+UX*3.0, UY, UX); Fp, php = engrener(Fw, .4, 20, 12, an); P = Fp.translation.copy()
        with pris(po):
            tige(W, W+UX*4.1, 1.0, 'acier_poli', 'Arbre_bascule')
            roue('Roue_bascule_20', .4, 20, 1.1, Fw, 'laiton', trou=.9, bras=4, moyeu=1.7, k=2)
            disque('Ecrou_bascule', W+UX*3.9, UX, 1.5, 1.0, 'acier', 6)
        with pris(co):
            disque('Moteur_bascule', P-UX*3.7, UX, 2.9, 4.4, 'fonte', 12)
            disque('Frette_bascule', P-UX*4.9, UX, 3.2, .8, 'laiton', 8)
            tige(P-UX*2, P+UX*1.2, .6, 'acier_poli', 'Arbre_pignon')
            plat(P-UX*3.7, K.lerp(W, (36-6.4)/36), 1.8, 1.4, 'fer_noir', UX, 'Patte_bascule')
            tube([K+V((s*2, 3, 0)), K.lerp(P, .5)+V((s*1.5, 3.4, 1)), P+V((-4, 2.2, 1.6))], .4, 'peinture_rouge', 'Cable_bascule', 5, True)
        pig = pivot('pignon_bascule', P, co, UX, UY)
        with pris(pig): roue('Pignon_bascule_12', .4, 12, 1.3, Fp@Matrix.Rotation(php, 4, 'Z'), 'acier_poli', trou=.6, k=2)
    BRAS[s] = dict(S=S, K=K, W=W, ep=ep, co=co, po=po, mors=mors, pig=pig)

# ============================================================ ancres
for i in range(8): ancre('prise', (XC[i % 4], YC[i//4], 62), (0, 0, 1), parent=CH, alveole=i+1, condamnee=(i == COND))
ancre('interaction', (0, -98, 55), (0, -1, 0), action='caisse', parent=CH)
ancre('prise_courant', (0, -22, 60), (0, -1, 0), parent=CH)
vapeur((-20, -75, 22), (0, 0, -1), .05, .03, .1, genre='goutte', rythme=.3, parent=CH)

# ============================================================ cycles
bpy.context.view_layer.update()
REPOS = {o: o.matrix_world.copy() for o in [CH, BU, TE] + CAISSES + [b[k] for b in BRAS.values() for k in ('ep', 'co', 'po')]+[BRAS[1]['pig']]}
def ss(x): x = max(0., min(1., x)); return x*x*(3-2*x)
def cle(t, K):
    """interpolation douce entre clés (instant, valeur)"""
    if t <= K[0][0]: return K[0][1]
    for (a, va), (b, vb) in zip(K, K[1:]):
        if t <= b: return va+(vb-va)*ss((t-a)/(b-a))
    return K[-1][1]
def cv(t, K): return V([cle(t, [(a, v[i]) for a, v in K]) for i in range(3)])
def poser(lean=0., roulis=0., lacet=0., dz=0., tz=0., tx=0., aig=0., mains=None, ouvre=(.25, .25), saute=None, prise=None, tang=0., basc=0.):
    """pose complète. lean : buste (deg, + vers la cage) ; mains : {s: poignet visé en repos du châssis} ; ouvre : mors 0 fermé, 1 ouvert ;
    saute : hauteur de chaque caisse ; prise : (index, pivot_repos, pivot_vise, bascule) la caisse tenue"""
    placer(CH, dz=dz, rx=tang); tourner(BU, x=lean, y=roulis); tourner(TE, x=tx, z=tz); tourner(AIG, z=aig)
    bpy.context.view_layer.update()
    Dc = CH.matrix_world@REPOS[CH].inverted(); Db = BU.matrix_world@REPOS[BU].inverted()
    for i, p in enumerate(CAISSES): placer(p, dz=saute[i] if saute else 0.)
    for i, (s, b) in enumerate(BRAS.items()):
        S1 = Db@b['S']
        W1 = Dc@mains[s] if mains else Db@b['W']
        d = W1-S1
        if d.length > L1+L2-.6: W1 = S1+d.normalized()*(L1+L2-.6)
        K1 = V(cinematique2(S1, W1, L1, L2, pli=pole(s)))
        orienter(b['ep'], b['S'], b['K'], S1, K1); orienter(b['co'], b['K'], b['W'], K1, W1)
        b['po'].matrix_world = Matrix.Translation(W1)@Matrix.Rotation(math.radians(basc), 4, 'X')@Matrix.Translation(-b['W'])@REPOS[b['po']]; bpy.context.view_layer.update()
        if b['pig']:
            Q = b['co'].matrix_world.to_3x3()@REPOS[b['co']].to_3x3().inverted()
            tourner(b['pig'], z=-(basc-math.degrees(math.atan2(Q[2][1], Q[1][1])))*20/12)
        for m, k in b['mors']: tourner(m, x=k*30*ouvre[i])
    if prise:
        i, p0, p1, bascule = prise
        CAISSES[i].matrix_world = Dc@Matrix.Translation(p1)@Matrix.Rotation(math.radians(bascule), 4, 'X')@Matrix.Translation(-p0)@REPOS[CAISSES[i]]
        bpy.context.view_layer.update()

def repos(t):
    r = onde(t)
    clac = max(0, math.sin(math.pi*min(1, max(0, (t-.72)/.16))*2))**2 if .72 < t < .88 else 0
    poser(lean=1.6*r+.5*onde(t, 2, .2), tz=cle(t, [(0,0), (.18,0), (.3,24), (.46,22), (.58,-14), (.7,-12), (.85,0), (1,0)]), tx=2*onde(t, 1, .25),
          aig=2.2*onde(t, 7)*(.4+.6*abs(onde(t))), ouvre=(.25+.5*clac, .25))
def marche(t):
    saute = [1.7*max(0, onde(t, 3, i*.137))**2+.6*max(0, onde(t, 5, i*.31))**4 for i in range(8)]; saute[COND] *= .2
    mains = {s: BRAS[s]['W']+V((0, -3+5*onde(t, 1, .3+.25*s), 2+2.5*abs(onde(t, 1.5, .2+.2*s)))) for s in BRAS}
    poser(lean=5+3*onde(t, 2, .15), roulis=2.6*onde(t, 1), dz=.5*abs(onde(t, 1.5))-.1, tz=5*onde(t, 1, .2), tx=-5*onde(t, 2, .32), aig=10*abs(onde(t, 1.5, .1))+3*onde(t, 6), saute=saute, ouvre=(.15+.2*abs(onde(t, 3)), .15+.2*abs(onde(t, 3, .2))), mains=mains)
IT = 5; X6 = XC[1]; Y6 = YC[1]
PIN0 = V((X6, Y6, 52.5)); OFF = V((0, 0, 10.))
def travail(t):
    pin = cv(t, [(0, PIN0), (.30, PIN0), (.45, V((X6, Y6-1, 92))), (.58, V((X6, -59, 101))), (.70, V((X6, -66, 98))), (.75, V((X6, -70, 97))), (.80, V((X6, -66, 98))), (.90, V((X6, Y6-1, 92))), (.96, PIN0), (1, PIN0)])
    basc = cle(t, [(0,0), (.45,0), (.62,90), (.82,90), (.92,0), (1,0)])
    ecart = lambda s: V((X6+s*8.1, 0, 0))
    mains = {}
    for s, b in BRAS.items():
        pris_ = V((X6+s*8.1, pin.y, pin.z))+Matrix.Rotation(math.radians(basc), 4, 'X')@OFF
        dessus = V((X6+s*8.1, Y6, PIN0.z+19))
        mains[s] = cv(t, [(0, b['W']), (.14, dessus), (.23, pris_ if t >= .23 else V((X6+s*8.1, Y6, PIN0.z+10))), (1, pris_)]) if t < .23 else (pris_ if t <= .96 else cv(t, [(.96, V((X6+s*8.1, Y6, PIN0.z+10))), (.975, dessus), (1, b['W'])]))
    lean = cle(t, [(0,0), (.16,22), (.29,27), (.45,12), (.60,16), (.75,23), (.80,20), (.90,18), (.95,27), (1,0)])
    o = cle(t, [(0,.25), (.14,1), (.23,.9), (.30,0), (.96,0), (.985,.9), (1,.25)])
    poser(lean=lean, tx=cle(t, [(0,0), (.16,12), (.45,4), (.7,-4), (.82,0), (.95,12), (1,0)]), tz=cle(t, [(0,0), (.14,-12), (.4,-6), (.7,0), (1,0)]),
          aig=cle(t, [(0,0), (.29,0), (.36,26), (.44,8), (.52,14), (.7,4), (1,0)]), mains=mains, ouvre=(o, o),
          prise=(IT, PIN0, pin, basc) if .29 <= t <= .965 else None, basc=basc)
def parle(t):
    clac = abs(math.sin(math.pi*min(t, .6)*5))**6
    clac2 = abs(math.sin(math.pi*min(max(t-.1, 0), .6)*5))**6
    poser(lean=3*onde(t, 1)+2*onde(t, 3, .1), tz=7*onde(t, 1, .1), tx=8*max(0, onde(t, 3))-2, aig=14*abs(onde(t, 2.5))*(1 if t < .75 else (1-t)*4),
          ouvre=(.1+.9*clac, .1+.9*clac2))
def froid(t):
    tr = .35*onde(t, 17)*max(0, onde(t, 1, .1))
    mains = {s: V((s*13, -20+tr, 92)) for s in BRAS}
    poser(lean=19+1.2*onde(t)+tr, tx=-4+2*onde(t, 1, .3), tz=3*tr, aig=96+2*onde(t, 9)*max(0, onde(t)), mains=mains, ouvre=(0, 0))
def peur(t):
    tr = onde(t, 12)*.6
    mains = {s: V((s*16+tr*.3, -56, 72.5)) for s in BRAS}
    poser(lean=30+tr, tx=-24, tz=5*onde(t, 3), aig=30*abs(onde(t, 4)), mains=mains, ouvre=(0, 0), saute=[.3*max(0, onde(t, 8, i*.2)) for i in range(8)])
cycle('repos', 5, repos); cycle('marche', 1.0, marche, avance=1.0); cycle('travail', 5, travail); cycle('parle', 2.4, parle); cycle('froid', 5, froid); cycle('peur', 1.6, peur)
exporter(dict(titre='Triporteur', resume='Livreur de caisses de batterie : huit alvéoles entre deux roues, un buste penché à tête de voltmètre.',
              fiche='docs/bestiaire/rouleurs/triporteur.md', metier='livreur de caisses'), taille=(110, 220, 190), tolerer=('Graduation', 'Texte'))
