"""Tassard, Dameur (BES-ROUL-VOIR) : rouleau de voirie vivant, tout le poids devant.
Énergie : houille (soute arrière gauche, vis de soute menée par le vilebrequin, 18/45 puis 18/60, et cardan) -> foyer (porte rouge) -> chaudière debout 16 bar -> moteur vertical à deux
cylindres (flanc gauche) -> train droit module 8 (14/42, 14/48) -> essieu des roues arrière striées ; le cylindre de 4,5 t est poussé.
Direction : moteur à huile -> vis -> roue z36 -> pignon z12 module 20 -> secteur z60 boulonné à la chape.
Chaleur perdue : cheminée à chapeau, soupape, échappement du moteur, cendrier. Entretien : graisseurs, trappes, rampe, racloirs.
Prêt : potence et flexible à mailles, raccord à baïonnette, pour remplir la Glaneuse."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import base, meca
demarrer('dameur', 'vehicule', tol=.3)
V = V3; rg = np.random.default_rng(417)

# ---------------- organes communs allégés : à l'échelle d'un rouleur, un chanfrein de 6 mm ne se voit pas
_arr, _plq, _bte, _txt = base.arrondir, base.plaque, base.boite, base.texte
def arrondir(pts, b=.05, s=None, ferme=False): return [(float(a), float(c)) for a, c in pts] if b < .75 else _arr(pts, b, 1, ferme)
def plaque(nom, contours, ep, Mx, mat, biseau=.05):
    o = _plq(nom, contours, ep, Mx, mat, biseau)
    if biseau < .65 or ep < 2: o.data.bevel_depth = 0; o.data.extrude = ep/2
    return o
def rivets(P, N, r, mat='bronze', h=.75, nom='Rivets'):
    a = np.arange(4)*np.pi/2; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.3], np.c_[.6*r*np.cos(a), .6*r*np.sin(a), 0*a+h*r]]; Vv = []; Ff = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); Vv.append(B@Q.T+np.array(p)); k = 8*i; Ff += [[k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j] for j in range(4)]+[[k+4+j for j in range(4)]]
    if Vv: return maillage(nom, np.concatenate(Vv), Ff, mat, lisse=75.)
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    if biseau > .75: return _bte(nom, centre, dims, mat, biseau, Mx, sans)
    h = np.array(dims, float)/2; v = np.array([(x, y, z) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)])*h
    o = maillage(nom, v, [[0,2,3,1],[4,5,7,6],[0,1,5,4],[2,6,7,3],[0,4,6,2],[1,3,7,5]], mat, lisse=30.); C = Matrix.Translation(V3(centre)); o.matrix_world = Mx@C if Mx is not None else C; return o
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = 0; return o
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*.8), (r,r*2.3), (0,r*2.8)], repere(p, n), 'laiton', 6)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): rivets([V3(p)], [V3(n)], r*1.35, mat, .9, 'Vis')
for m_ in (meca, base): m_.arrondir, m_.texte, m_.rivets, m_.plaque = arrondir, texte, rivets, plaque
meca.graisseur, meca.vis = graisseur, vis
_vol = meca.volant
meca.volant = lambda p, n, r, mat='peinture_rouge', bras=5, tige=None, pivot=None: _vol(p, n, r, mat, 3, tige, pivot)

# ---------------- petits outils
def T(pts, n, r=1.0, mat='laiton_mat'): return rivets([V(p) for p in pts], [V(n)]*len(pts), r, mat, .75)
def L(a, b, k, n, r=1.0, mat='laiton_mat'): a, b = V(a), V(b); return T([a.lerp(b, (i+.5)/k) for i in range(k)], n, r, mat)
def anneau_riv(c, axe, R_, k, r=1.0, mat='laiton_mat', a0=0., face=True):
    F = repere(V(c), axe); P = [F@V((R_*math.cos(a0+i*2*math.pi/k), R_*math.sin(a0+i*2*math.pi/k), 0)) for i in range(k)]
    N = [V(axe).normalized()]*k if face else [(p-V(c)).normalized() for p in P]
    return rivets(P, N, r, mat, .75)
def disque(nom, c, axe, r, ep, mat, bv=.4, n=None): return tour(nom, arrondir([(0,-ep/2), (r,-ep/2), (r,ep/2), (0,ep/2)], bv), repere(V(c), axe), mat, n)
def anneau(nom, c, axe, r0, r1, ep, mat, n=None, bv=.4): return tour(nom, arrondir([(r0,-ep/2), (r1,-ep/2), (r1,ep/2), (r0,ep/2)], bv, ferme=True)+[(r0,-ep/2+bv*.29)], repere(V(c), axe), mat, n)
def cyl(a, b, r, mat, n=10, nom='Barre', bv=.4): return barre(nom, a, b, r, mat, bv, n)
def tube(pts, r, mat='cuivre', n=6, nom='Tube', k=None):
    P = lissage([V(p) for p in pts], k or (len(pts)-1)*3+1) if len(pts) > 2 else [V(p) for p in pts]
    return tuyau(nom, P, r, mat, lisse=False, n=n)
def profil_x(nom, contours, x, ep, mat, bv=.6):
    """tôle dans le plan YZ (points (y, z)) à l'abscisse x"""
    return plaque(nom, contours, ep, base3((x, 0, 0), UY, UX), mat, bv)
def FX(x, y, z): return base3((x, y, z), UY, UX)
def ecrou(p, n, r, mat='acier'): return tour('Ecrou', [(r,0), (r,r*.8), (r*.55,r), (0,r)], repere(V(p), n), mat, 6)

RD, XD, YD, ZD = 75., 85., -130., 75.          # cylindre
RR, YA, ZA, XR = 52., 120., 52., 83.5           # roues arrière
YB, RB = 70., 45.                               # chaudière
V1 = 1.0                                        # m/s nominal
WD = V1/(2*math.pi*RD*.01); WR = V1/(2*math.pi*RR*.01); DUREE = 1/WD

# ================= pivots
ROOT = pivot('racine', (0, YA, ZA))                    # va-et-vient et saut de la bosse autour de l'essieu arrière
CAISSE = pivot('caisse', (0, YA, ZA), ROOT)
CHAPE = pivot('chape', (0, YD, 176), CAISSE)
ROUL = pivot('roulement_cylindre', (0, YD, ZD), CHAPE, axe=(1, 0, 0), x=(0, 1, 0))

# ================= 1. CYLINDRE : virole de fonte polie par la rue, fonds d'acier, bosse de Tassard
def breche(a, k):
    d = 0*a
    for a0, w, h, bout in ((.5, .05, 3.0, 0), (2.2, .03, 2.0, 0), (3.9, .07, 3.4, 1), (5.1, .03, 2.2, 1), (1.3, .025, 1.6, 1)):
        d = d-h*np.exp(-((a-a0)/w)**2)*((k == (9 if bout else 0)) | (k == (8 if bout else 1)))
    return d
Fd = base3((0, YD, ZD), UY, UX)
prof = [(70,-XD), (73.6,-XD), (75,-83.2), (75,-60), (74.6,-59.4), (75,-58.8), (75,58.8), (75,83.2), (73.6,XD), (70,XD), (66,XD-1.6), (66,-XD+1.6), (70,-XD)]
vir = tour('Virole', prof, Fd, 'acier', 64, mod=breche)
virole_rot = rotor(vir, WD, parent=ROUL)
with pris(virole_rot):
    for s in (1, -1):
        # rives : là où la rue ne polit plus, la fonte rouille ; une rangée de rivets noyés tient le fond
        tour('Rive_rouillee', [(75.04, s*70.0), (75.1, s*72.0), (75.1, s*82.6), (74.0, s*84.6)][::s], Fd, 'tole_rouillee', 64, mod=breche)
        tour('Filet_rive', [(75.0, s*68.4), (75.18, s*69.2), (75.0, s*70.2)][::s], Fd, 'fonte', 64)
        rivets([V((s*77.5, YD+74.75*math.cos(a), ZD+74.75*math.sin(a))) for a in np.linspace(0, 2*math.pi, 37)[:-1]],
               [V((0, math.cos(a), math.sin(a))) for a in np.linspace(0, 2*math.pi, 37)[:-1]], 1.7, 'fonte', .22, 'Rivets_noyes')
        disque('Fond_cylindre', (s*76, YD, ZD), UX, 67, 4, 'fonte', .8, 48)
        anneau('Cercle_fond', (s*79, YD, ZD), UX, 56, 65, 4, 'fer_noir', 48)
        anneau_riv((s*81.2, YD, ZD), (s, 0, 0), 60.5, 30, 1.7, 'acier')
        for i in range(8):
            a = i*math.pi/4+.2; u = V((0, math.cos(a), math.sin(a)))
            boite('Nervure', (0,0,0), (3.4, 40, 6), 'fonte', 1.2, base3(V((s*79.4, YD, ZD))+u*38, UX, UX.cross(u)) if False else base3(V((s*79.4, YD, ZD))+u*38, UX, u.cross(UX)))
        anneau('Moyeu_cylindre', (s*81, YD, ZD), UX, 9, 20, 8, 'bronze', 24, 1.)
        anneau_riv((s*85.2, YD, ZD), (s, 0, 0), 15, 8, 1.6, 'acier', .2)
        anneau_riv((s*78.1, YD, ZD), (s,0,0), 66.3, 30, 1.3, 'fonte', .1)
        for i in range(8):
            a = i*math.pi/4+.2; u = V((0, math.cos(a), math.sin(a)))
            T([V((s*81.2, YD, ZD))+u*r_ for r_ in (26, 34, 44, 52)], (s,0,0), 1.3, 'fer_noir')
        # trou de vidange et bouchon à carré
        disque('Bouchon_vidange', (s*79, YD+44*math.cos(2.6), ZD+44*math.sin(2.6)), UX, 5.5, 4, 'laiton', .8, 12)
        boite('Carre_vidange', (s*82, YD+44*math.cos(2.6), ZD+44*math.sin(2.6)), (3, 4.4, 4.4), 'acier', .6)
    plaque_id((81.0, YD+2, ZD+46), (1, 0, 0), [('FONTE 4 500 KG', 3.0), ('EAU TIEDE 2 600 L', 2.6)], 34, 10)
    plaque_id((-81.0, YD-2, ZD-46), (-1, 0, 0), [('TASSARD', 4.6), ('0417-V-0912', 2.6)], 34, 12)
    boite('Support_plaque', (79.4, YD+2, ZD+46), (3.2, 30, 8), 'fonte', .5); boite('Support_plaque', (-79.4, YD-2, ZD-46), (3.2, 30, 9), 'fonte', .5)
    # LA BOSSE : large d'une main, 14 mm, à 50 degrés en avant du sol au repos ; cordon de vieille soudure tout autour
    AB = math.radians(50); BX = -34.
    def bosse(u, v):
        a = u*2*np.pi; k = np.sin(v*np.pi/2)
        dx = 6.6*k*np.cos(a); da = 9.0*k*np.sin(a)/RD; r = RD-.5+1.9*np.cos(v*np.pi/2)**.8
        ang = -AB+da
        return np.stack([BX+dx, YD+r*np.sin(ang), ZD-r*np.cos(ang)], 1)
    uu = np.linspace(0, 1, 21)[:-1]; VV = [bosse(uu, np.full(20, v)) for v in (1., .8, .55, .3, .08)]
    Ff = [[i*20+j, i*20+(j+1) % 20, (i+1)*20+(j+1) % 20, (i+1)*20+j] for i in range(4) for j in range(20)]+[[80+j for j in range(20)]]
    maillage('Bosse', np.concatenate(VV), Ff, 'laiton_mat', lisse=70.)
    def surf(x, d, h): a = -AB+d/RD; return V((x, YD+(RD+h)*math.sin(a), ZD-(RD+h)*math.cos(a)))
    ct = [(-19, -13), (-13, -18), (14, -17), (19, -9), (18, 14), (9, 19), (-15, 17), (-20, 8)]      # plaque de réparation, de travers
    bord = [V((ct[i][0], ct[i][1], 0)).lerp(V((ct[(i+1) % 8][0], ct[(i+1) % 8][1], 0)), j/4) for i in range(8) for j in range(4)]
    VP = [surf(BX+q.x*f, q.y*f, .45) for f in (1.0, .72, .45) for q in bord]+[surf(BX, 0, .45)]
    m_ = len(bord); FP = [[i*m_+j, i*m_+(j+1) % m_, (i+1)*m_+(j+1) % m_, (i+1)*m_+j] for i in range(2) for j in range(m_)]+[[2*m_+j, 2*m_+(j+1) % m_, 3*m_] for j in range(m_)]
    maillage('Piece_bosse', VP, FP, 'tole_rouillee', lisse=60.)
    rivets([surf(BX+q.x*.86, q.y*.86, .4) for q in bord[::4]+bord[2::4]], [(surf(BX+q.x*.86, q.y*.86, 1)-surf(BX+q.x*.86, q.y*.86, 0)) for q in bord[::4]+bord[2::4]], 1.7, 'acier', .55, 'Rivets_bosse')
    a = np.linspace(0, 2*np.pi, 29)
    tuyau('Cordon_bosse', [V((BX+8.2*math.cos(t), YD+(RD+.1)*math.sin(-AB+10.8*math.sin(t)/RD), ZD-(RD+.1)*math.cos(-AB+10.8*math.sin(t)/RD))) for t in a], 1.7, 'fer_noir', lisse=False, n=6, bouts=False)

# ================= 2. CHAPE à deux bras : tourne avec le cylindre
with pris(CHAPE):
    for s in (1, -1):
        profil_x('Bras_chape', [[(YD-34,166), (YD+30,166), (YD+27,150), (YD+17,86), (YD+15,66), (YD+6,58), (YD-6,58), (YD-15,66), (YD-17,86), (YD-30,150)],
                  [(YD-20,153), (YD-3,153), (YD-3,102), (YD-10,102)], [(YD+3,153), (YD+19,153), (YD+10,102), (YD+3,102)], cercle(YD, ZD, 8, 16)], s*91.5, 5.0, 'peinture_verte', 1.2)
        for y0, z0, y1, z1 in ((-28,158,-13,92), (25,158,13,92)): L((s*94.2, YD+y0, z0), (s*94.2, YD+y1, z1), 7, (s,0,0), 1.2)
        L((s*94.2, YD-28, 162), (s*94.2, YD+26, 162), 6, (s,0,0), 1.2)
        disque('Chapeau_essieu', (s*93, YD, ZD), UX, 12, 4, 'laiton', 1.2, 20); anneau_riv((s*94.9, YD, ZD), (s,0,0), 9, 6, 1.1, 'acier')
        graisseur((s*92, YD, ZD+12), UZ, 1.5)
        cyl((s*84, YD, ZD), (s*93, YD, ZD), 9.4, 'acier_poli', 14, 'Essieu_creux')
        # flèches d'attelage avant
        tube([(s*91.5, YD-30, 156), (s*80, YD-58, 150), (s*48, YD-74, 138), (s*20, YD-77, 134)], 3.4, 'fer_noir', 6)
    boite('Traverse_chape', (0, YD, 160), (188, 34, 9), 'fer_noir', 1.5)
    boite('Traverse_avant', (0, YD-30, 160), (188, 8, 7), 'fer_noir', 1.2)
    for x in np.linspace(-84, 84, 13): T([(x, YD-12, 164.8), (x+4, YD+13, 164.8)], UZ, 1.3, 'bronze')
    cyl((-24, YD-77, 134), (24, YD-77, 134), 3.6, 'fer_noir', 10, 'Barre_attelage')
    # crochet d'attelage : la Glaneuse s'y prend
    tube([(0, YD-72, 134), (0, YD-78.5, 134), (0, YD-79, 127), (0, YD-76, 123.5), (0, YD-73, 126)], 2.3, 'acier_poli', 6)
    anneau('Oeil_attelage', (0, YD-74, 134), UX, 3.4, 6, 4, 'bronze', 14)
    # pivot de cheville
    cyl((0, YD, 160), (0, YD, 205), 9, 'acier_poli', 16, 'Cheville')
    disque('Platine_cheville', (0, YD, 166), UZ, 22, 5, 'fonte', 1, 24); anneau_riv((0, YD, 168.6), UZ, 17, 10, 1.4, 'acier')
    # secteur de direction module 20, z 60 (arc seul), à découvert
    Ls = meca._developpante(2., 60)[0]
    arc = [p for p in Ls if abs(math.atan2(p[1], p[0])-math.pi/2) < math.radians(46)]
    arc.sort(key=lambda p: math.atan2(p[1], p[0]))
    a0, a1 = math.atan2(arc[0][1], arc[0][0]), math.atan2(arc[-1][1], arc[-1][0])
    inner = [(46*math.cos(a), 46*math.sin(a)) for a in np.linspace(a1, a0, 14)]
    Fs = repere((0, YD, 173), UZ) if False else base3((0, YD, 173), UX, UZ)
    sec = plaque('Secteur_60', [arc+inner], 6, Fs, 'laiton', .5); ENGRENAGES.append(dict(o=sec, m=2., z=60, ep=6, tours=0., M=Fs.copy()))
    for ad in (55, 90, 125):
        a = math.radians(ad)
        cyl((12*math.cos(a), YD+12*math.sin(a), 171), (50*math.cos(a), YD+50*math.sin(a), 171), 3.6, 'fonte', 8, 'Rayon_secteur')
        disque('Cale_secteur', (50*math.cos(a), YD+50*math.sin(a), 167.5), UZ, 5, 7, 'fonte', .8, 12)
        T([(50*math.cos(a), YD+50*math.sin(a), 176)], UZ, 2.2, 'acier')
    # racloirs à ressorts, devant et derrière
    for s, av in ((1, 38.), (-1, 52.)):   # s : 1 arrière, -1 avant
        a = math.radians(av); y = YD+s*(RD+1.0)*math.cos(a); z = ZD+(RD+1.0)*math.sin(a)
        n = V((0, s*math.cos(a), math.sin(a)))
        boite('Lame_racloir', (0,0,0), (168, 9, 2.2), 'acier', .5, base3(V((0, y, z))+n*3.4, UX, n.cross(UX)))
        cyl((-92, y+n.y*9, z+n.z*9), (92, y+n.y*9, z+n.z*9), 3.0, 'fer_noir', 10, 'Porte_racloir')
        for x in (-70, -25, 25, 70):
            boite('Patte_racloir', (0,0,0), (5, 9, 4), 'fer_noir', .5, base3(V((x, y, z))+n*7, UX, n.cross(UX)))
            ecrou(V((x, y, z))+n*11.8, n, 1.8)
        for x in (-89, 89):
            e = V((x, y+n.y*9, z+n.z*9)); cyl(e, (x, YD+s*19, 140), 1.5, 'acier_poli', 8, 'Tige_ressort')
            f_ = V((x, YD+s*19, 140)); ressort(e.lerp(f_, .2), e.lerp(f_, .8), 3.2, .8, 5)
            for k_ in (.2, .8): cyl(e.lerp(f_, k_-.04), e.lerp(f_, k_+.04), 4.0, 'fer_noir', 8, 'Coupelle')
    # rampe d'arrosage à l'avant, nourrie par le moyeu (joint tournant)
    cyl((-84, YD-62, 147), (84, YD-62, 147), 2.6, 'cuivre', 10, 'Rampe_arrosage')
    for x in np.linspace(-76, 76, 13):
        tour('Ajutage', [(1.5,0), (1.5,3), (.8,4), (.8,5.6), (0,5.6)], repere((x, YD-63, 146), (0, -.35, -1)), 'laiton', 6)
    for x in (-84, 84):
        disque('Bout_rampe', (x, YD-62, 147), UX, 3.6, 3, 'laiton', .6, 10)
        tube([(x, YD-62, 147), (x*1.08, YD-58, 156), (x*1.1, YD-31, 160)], 1.4, 'fer_noir', 6)
    tube([(95.5, YD, ZD+1), (96.5, YD-4, 100), (95.5, YD-26, 132), (87, YD-60, 147), (84, YD-62, 147)], 1.8, 'cuivre', 6)
    disque('Joint_tournant', (94.4, YD, ZD), UX, 5, 3, 'laiton', .8, 14)
    vapeur((-30, YD-66, 139), (0, -.3, -1), .25, .03, .8, 'goutte'); vapeur((42, YD-66, 139), (0, -.3, -1), .25, .03, .8, 'goutte')
    plaque_id((40, YD-34.02, 160), (0, -1, 0), [('TENIR SA DROITE', 2.6), ('LA CENDRE SE PAIE', 2.2)], 36, 9)
    ancre('accroche', (0, YD-78, 134), (0, -1, 0), sorte='attelage')

# ================= 3. COL DE CYGNE et direction
with pris(CAISSE):
    for s in (1, -1):
        pts = [V((s*17, y, z)) for y, z in ((44, 118), (28, 140), (17, 170), (2, 187), (-20, 191), (-60, 191), (-96, 190), (YD-4, 189))]
        balayage('Col_de_cygne', pts, [(-3.2,-9), (3.2,-9), (3.2,9), (-3.2,9)], 'peinture_verte')
        for a, b in zip(pts[1:-1], pts[2:]): L(a+V((s*3.3, 0, 4)), b+V((s*3.3, 0, 4)), max(1, int((b-a).length/9)), (s,0,0), 1.1)
        tube([p+V((0, 0, 9.6)) for p in pts[1:]], 2.0, 'fer_noir', 6, 'Membrure')
    anneau('Palier_cheville', (0, YD, 190), UZ, 9, 20, 24, 'fonte', 24, 2)
    for z in (179.5, 201.5): anneau('Bague_cheville', (0, YD, z), UZ, 9, 14, 3, 'bronze', 20)
    anneau_riv((0, YD, 202.6), UZ, 11.6, 8, 1.4, 'acier'); graisseur((13, YD-13, 199), (.7, -.7, .5), 1.6)
    ecrou((0, YD, 205), UZ, 7, 'laiton')
    for y in (-94, -28): boite('Entretoise_col', (0, y, 190), (34, 8, 15), 'fer_noir', 1)
    # boîtier de vis : platines ajourées, pignon, roue, vis, moteur à huile
    YP = YD+72.
    boite('Platine_vis', (0, YP, 196), (40, 24, 3), 'fonte', .8)
    cyl((0, YP, 164), (0, YP, 214), 3.4, 'acier_poli', 10, 'Arbre_pignon'); disque('Ecrou_pignon', (0, YP, 165), UZ, 5, 3, 'acier', .6, 6)
    anneau('Palier_pignon', (0, YP, 198.5), UZ, 3.4, 7, 4, 'bronze', 16)
    PIGN = pivot('pignon_direction', (0, YP, 173), CAISSE)
    Fp, pp = engrener(base3((0, YD, 173), UX, UZ), 2., 60, 12, math.pi/2, 0.)
    pg = plaque('Pignon_12', meca._developpante(2., 12, trou=3.4), 7.5, Fp@Matrix.Rotation(pp, 4, 'Z'), 'acier', .6); ENGRENAGES.append(dict(o=pg, m=2., z=12, ep=7.5, tours=0., M=Fp.copy())); attacher(pg, PIGN)
    with pris(PIGN):
        wv = plaque('Roue_de_vis_36', meca._developpante(.8, 36, trou=3.4, bras=5, moyeu=5), 4.5, repere((0, YP, 207), UZ), 'bronze', .3)
        anneau('Moyeu_roue_vis', (0, YP, 210), UZ, 3, 6, 4, 'laiton', 14)
    VIS = pivot('vis_direction', (0, YP+18, 207), CAISSE)
    with pris(VIS):
        cyl((-20, YP+18, 207), (20, YP+18, 207), 2.6, 'acier', 10, 'Ame_vis')
        k = 56; tuyau('Filet_vis', [V((-10+20*i/k, YP+18+3.5*math.cos(i/k*8*2*math.pi), 207+3.5*math.sin(i/k*8*2*math.pi))) for i in range(k+1)], 1.0, 'acier_poli', lisse=False, n=5)
    for x in (-15, 15):
        boite('Palier_vis', (x, YP+18, 203), (6, 10, 14), 'fonte', 1.4); boite('Semelle_vis', (x, YP+10, 196.5), (7, 24, 3), 'fonte', .6)
    disque('Moteur_huile', (27, YP+18, 207), UX, 8.5, 15, 'laiton', 2, 20); anneau_riv((34.7, YP+18, 207), UX, 6, 6, 1.0, 'acier')
    for dz, x in ((3.5, 24), (-3.5, 30)): flexible([V((x, YP+25, 207+dz)), V((x+2, YP+36, 205+dz)), V((x, 3, 202)), V((24, 24, 186)), V((21, 33, 170+dz))], 1.5, 'fer_noir', pas=5)

# ================= 4. TOUR DE CHAUFFE
def chaudiere_tour():
    Fb = repere((0, YB, 0), UZ)
    tour('Boite_a_feu', arrondir([(0,66), (43,66), (47,70), (47,82), (45.6,84), (45.6,146), (47.5,148), (47.5,153), (45,155)], 1.), Fb, 'fonte', 44)
    tour('Corps_chaudiere', [(44,153), (44,196), (44.6,197), (44,198), (44,247), (45,248)], Fb, 'peinture_verte', 44)
    tour('Dome', arrondir([(45,247), (47,249), (47,254), (43,256), (38,265), (26,272), (12,275.5), (0,276)], 1.2), Fb, 'fer_noir', 44)
    for z, r, m in ((84, 46.6, 'fer_noir'), (153, 47.6, 'laiton'), (199, 45.2, 'laiton_mat'), (247, 46.4, 'laiton')):
        anneau('Cerclage', (0, YB, z), UZ, r-3, r, 4.6, m, 44, .9)
    for z, r in ((91, 45.8), (141, 45.8), (160, 44.2), (192, 44.2), (205, 44.2), (240, 44.2), (251.5, 47.2)):
        anneau_riv((0, YB, z), UZ, r, 34, 1.15, 'bronze' if z < 150 else 'laiton_mat', z, False)
    for a in (-2.3, -.85, .62, 2.5):
        L((45*math.cos(a)-0, YB+45*math.sin(a), 90), (45.8*math.cos(a), YB+45.8*math.sin(a), 140), 6, (math.cos(a), math.sin(a), 0), 1.1, 'bronze')
    # tôles rapportées, de travers
    def piece(a, z, w, h, mat):
        n = V((math.cos(a), math.sin(a), 0)); t = UZ.cross(n)
        M = base3(V((0, YB, z))+n*44.3, t, n)
        def P(u, v): b = u/44.; return V((0, YB, z+v))+V((math.cos(a+b), math.sin(a+b), 0))*44.6
        us = np.linspace(-w/2, w/2, 7); vs = (-h/2, h/2)
        maillage('Tole_rapportee', [P(u, v+u*.08) for v in vs for u in us], [[i, i+1, i+8, i+7] for i in range(6)], mat)
        rivets([P(u, v+u*.08)+(P(u, v)-V((0, YB, z+v))).normalized()*.3 for u in us for v in (-h/2+2, h/2-2)], [(P(u, v)-V((0, YB, z+v))).normalized() for u in us for v in (-h/2+2, h/2-2)], 1.2, 'acier', .8)
    piece(math.radians(215), 222, 34, 30, 'tole_rouillee'); piece(math.radians(-22), 178, 28, 24, 'tole'); piece(math.radians(128), 231, 26, 20, 'cuivre')
    # trou de poing et bouchon fusible
    for a, z in ((math.radians(200), 120), (math.radians(-30), 112)):
        n = V((math.cos(a), math.sin(a), 0)); c = V((0, YB, z))+n*46
        disque('Trappe_visite', c, n, 8, 3.4, 'fer_noir', 1., 18); boite('Barre_trappe', (0,0,0), (13, 3, 3), 'acier', .8, repere(c+n*2.6, n)); ecrou(c+n*3.4, n, 2.2, 'laiton')
    # bouilleur : soupape à levier sur le dôme, piquage
    cyl((-17, YB+16, 266), (-17, YB+16, 284), 5.5, 'laiton', 12, 'Soupape')
    disque('Chapeau_soupape', (-17, YB+16, 284), UZ, 7, 4, 'laiton_mat', 1, 14)
    cyl((-17, YB+16, 287), (-17, YB+40, 289), 1.2, 'acier', 8, 'Levier_soupape'); disque('Poids_soupape', (-17, YB+40, 289), UY, 4.6, 7, 'fonte', 1.4, 14)
    boite('Guide_levier', (-17, YB+16, 287), (4, 5, 4), 'acier', .6)
    vapeur((-17, YB+10, 287), (-.2, -.2, 1), .5, .18, 1.4, 'vapeur', .25)
    # niveau à verre et manomètre (flanc droit avant)
    a = math.radians(-48); n = V((math.cos(a), math.sin(a), 0)); c = V((0, YB, 222))+n*48
    cadran(repere(c, n), 11, 25, 16, 11.5, 25, (.04, 1.7)); cyl(V((0, YB, 222))+n*43, c+n*1, 3.4, 'laiton', 10, 'Siege_cadran')
    a = math.radians(-20); n = V((math.cos(a), math.sin(a), 0)); c = V((0, YB, 0))+n*49
    cyl(c+V((0,0,166)), c+V((0,0,194)), 1.7, 'verre', 8, 'Niveau_verre'); cyl(c+V((0,0,166)), c+V((0,0,179)), 1.1, 'email_bleu', 6, 'Eau_niveau')
    for z in (166, 194): cyl(c-n*6+V((0,0,z)), c+V((0,0,z)), 2.2, 'laiton', 8, 'Robinet_niveau'); disque('Bague_niveau', c+V((0,0,z)), UZ, 3.6, 4, 'laiton', .7, 10)
    for dx in (-3, 3): cyl(c+UZ.cross(n)*dx+n*1.5+V((0,0,166)), c+UZ.cross(n)*dx+n*1.5+V((0,0,194)), .5, 'laiton_mat', 6, 'Garde_niveau')
with pris(CAISSE):
    chaudiere_tour()
    # ---- visage : deux fanaux inégaux sur une bretèche de tôle, diaphragme à volets
    av_ = set(bpy.data.objects)
    profil_x('Joue_breteche', [[(30,203), (16,206), (13,216), (13,252), (20,258), (34,260)]], -35, 3, 'fer_noir', .7)
    profil_x('Joue_breteche', [[(30,203), (16,206), (13,216), (13,252), (20,258), (34,260)]], 33, 3, 'fer_noir', .7)
    plaque('Masque', [[(-36,206), (-20,202), (22,203), (34,212), (34,248), (20,260), (-22,262), (-36,250)]]+[cercle(-15, 237, 12, 24), cercle(18, 240, 8, 20), [(-15,208), (15,208), (15,222), (-15,222)]], 3.4, base3((0, 17, 0), UX, -UY), 'laiton_mat', .9)
    for x, z in ((-32,210), (-32,230), (-32,247), (-22,256), (0,258), (20,255), (30,244), (30,228), (30,214), (-22,205), (22,206)): T([(x, 15.2, z)], -UY, 1.5, 'acier')
    for x, z, r, pw in ((-15, 237, 12, 45), (18, 240, 8, 28)):
        tour('Fanal', arrondir([(r+1,-8), (r+1,6), (r+3.4,7), (r+3.4,12), (r+.6,13), (r-.4,11)], .6), repere((x, 18, z), -UY), 'laiton', 28)
        disque('Fond_fanal', (x, 22, z), UY, r+1, 3, 'trou', .2, 20)
        disque('Reflecteur', (x, 14.4, z), UY, r+1.2, 1.4, 'fer_blanc', .3, 20)
        disque('Ampoule', (x, 12, z), UY, r*.42, 4, 'lampe', 1.4, 14)
        tour('Vitre_fanal', [((r+3.5)*math.sin(t), r*.22*math.cos(t)) for t in np.linspace(1.5708, .02, 5)], repere((x, 9, z), -UY), 'verre_ambre', 24)
        anneau_riv((x, 5.6, z), (0,-1,0), r+2, 8, .9, 'acier', .3)
        cyl((x, 5.4, z-r), (x, 5.4, z+r), .8, 'fer_noir', 6, 'Cage_fanal'); cyl((x-r, 5.8, z), (x+r, 5.8, z), .8, 'fer_noir', 6, 'Cage_fanal')
        lampe((x, 2, z), pw, portee=8, d=(0, -1, -.25), angle=110, groupe='rue'); ancre('regard', (x, 4, z), (0, -1, 0), parent=CAISSE)
    # cadre du diaphragme
    boite('Caisson_diaphragme', (0, 24, 215), (32, 8, 16), 'trou', .4)
    for x in (-16.5, 16.5): boite('Montant_diaphragme', (x, 17, 215), (3, 7, 18), 'laiton', .7)
    for z in (206.5, 223.5): boite('Traverse_diaphragme', (0, 17, z), (36, 7, 3), 'laiton', .7)

VOLETS = []
for i, z in enumerate((211., 215.8, 220.6)):
    p = pivot(f'volet_{i}', (0, 16, z+1.8), CAISSE); VOLETS.append(p)
    with pris(p):
        boite('Volet', (0, 14.6, z), (30, 1.6, 3.4), 'acier', .5); cyl((-16, 15.5, z+1.8), (16, 15.5, z+1.8), .9, 'acier', 6, 'Axe_volet')
# paupières : visières de tôle rabattables au-dessus des fanaux
def visiere(nom, x, z, r, mat):
    p = pivot(nom, (x, 13, z+r*.55), CAISSE)
    with pris(p):
        a = np.linspace(-.25, math.pi+.25, 17); ri = r+4.0
        P = [V((x+rr*math.cos(t), y, z+rr*math.sin(t))) for y, rr in ((13, ri), (2.5, ri+.6), (2.5, ri+2.4), (13, ri+1.8)) for t in a]
        k = 17; F = [[i*k+j, ((i+1) % 4)*k+j, ((i+1) % 4)*k+j+1, i*k+j+1] for i in range(4) for j in range(k-1)]+[[0, k, 2*k, 3*k], [k-1+3*k, k-1+2*k, k-1+k, k-1]]
        maillage(nom, P, F, mat, lisse=40.)
        for s in (1, -1): disque('Axe_visiere', (x+s*(ri+1.2), 12, z+r*.1), UX, 2.4, 3, 'bronze', .5, 10); boite('Patte_visiere', (x+s*(ri+.9), 12, z+r*.2), (1.8, 4, r*.9), mat, .4)
        T([V((x+(ri+1.6)*math.cos(t), 5, z+(ri+1.6)*math.sin(t))) for t in (.5, 1.2, 1.9, 2.6)], -UY, .9, 'acier')
    return p
VG = visiere('visiere_grande', -15, 237, 12, 'fer_noir'); VD = visiere('visiere_petite', 18, 240, 8, 'tole')
bpy.context.view_layer.update()
neuf = set(bpy.data.objects)-av_                     # tout le visage, remonté de 11 cm : le diaphragme passe au-dessus de la cheville
for o in neuf:
    if o.parent not in neuf:
        W = o.matrix_world.copy(); W.translation.z += 11.; o.matrix_world = W; bpy.context.view_layer.update()
        if 'os' in o: o['repos'] = [list(r) for r in o.matrix_local]
bpy.context.view_layer.update()

# ---- cheminée et son chapeau (hors axe)
CHX, CHY = 13., YB+10
with pris(CAISSE):
    tour('Cheminee', [(14,268), (14,272), (11,274), (10,296), (11.6,297), (11.6,301), (9,301), (8,286)], repere((CHX, CHY, 0), UZ), 'fer_noir', 24)
    disque('Fond_cheminee', (CHX, CHY, 290), UZ, 9.2, 1, 'trou', .1, 18)
    for z in (275, 288): anneau('Frette_cheminee', (CHX, CHY, z), UZ, 9.6, 12.4, 3, 'laiton_mat', 24)
    anneau_riv((CHX, CHY, 272.5), UZ, 13, 8, 1.2, 'bronze')
    vapeur((CHX, CHY, 302), (0, .15, 1), 1.0, .28, 1.3, 'fumee')
    boite('Charniere_chapeau', (CHX, CHY+13, 299), (10, 4, 5), 'fer_noir', .8)
CHAP = pivot('chapeau', (CHX, CHY+13, 302), CAISSE)
with pris(CHAP):
    tour('Chapeau', arrondir([(0,310), (6,309), (14,304.5), (15,303), (13.6,302.6), (6,305.6), (0,306)], .5), repere((CHX, CHY, 0), UZ), 'tole', 24)
    boite('Bras_chapeau', (CHX, CHY+11, 304), (6, 9, 2), 'fer_noir', .5); cyl((CHX-6, CHY+13, 302), (CHX+6, CHY+13, 302), 1.4, 'acier', 8, 'Axe_chapeau')
    T([(CHX, CHY, 309.6)], UZ, 2., 'laiton')

# ---- sifflet deux tons et son levier
with pris(CAISSE):
    tube([(-28, YB-8, 262), (-31, YB-10, 272), (-31, YB-10, 276)], 2.6, 'cuivre', 6)
    boite('Barillet_sifflet', (-31, YB-10, 277), (19, 7, 5), 'laiton', 1.2)
    for dx, h, r in ((-6, 24, 3.4), (6, 17, 2.8)):
        tour('Sifflet', arrondir([(0,278), (r*.6,278), (r*.6,282), (r*1.15,283), (r*1.15,284.5), (r*.5,285), (r,287), (r,278+h), (r*.5,279.5+h), (0,281+h)], .25), repere((-31+dx, YB-10, 0), UZ), 'laiton', 14)
        boite('Lumiere_sifflet', (-31+dx, YB-10-r*.9, 288), (r*1.2, 1, 1.6), 'trou', .1)
    vapeur((-37, YB-13, 289), (-.3, -.6, .6), .25, .1, 2.0, 'vapeur', .12)
LEV = pivot('levier_sifflet', (-31, YB-15, 277), CAISSE, axe=(1, 0, 0), x=(0, 1, 0))
with pris(LEV):
    cyl((-31, YB-15, 277), (-31, YB-31, 271), 1.3, 'acier', 8, 'Levier'); disque('Pommeau', (-31, YB-31, 271), UY, 2.8, 5, 'peinture_rouge', 1, 10)
    disque('Moyeu_levier', (-31, YB-15, 277), UX, 2.6, 5, 'bronze', .6, 10)
with pris(CAISSE):
    pts_ = [V((-31, YB-31, 271)), V((-35, YB-35, 240)), V((-37, YB-31, 205)), V((-40, YB-27, 170))]
    tuyau('Tringle_sifflet', pts_, .8, 'laiton_mat', lisse=False, n=5)
    for q in pts_[1:]:
        u_ = V((q.x, q.y-YB, 0)).normalized()
        cyl(V((0, YB, q.z))+u_*43, q+u_*.8, 1.3, 'fer_noir', 6, 'Guide_tringle_sifflet'); disque('Oeil_guide', q, UZ, 2.0, 3, 'bronze', .4, 8)
    u_ = V((-40, -27, 0)).normalized(); disque('Renvoi_sifflet', V((0, YB, 170))+u_*47, u_, 4.6, 3, 'laiton', .6, 12)

# ---- porte de foyer rouge, à l'arrière
YF = YB+45.4
with pris(CAISSE):
    plaque('Cadre_foyer', [[(-25,88), (25,88), (25,130), (18,142), (0,147), (-18,142), (-25,130)], [(-17,95), (17,95), (17,126), (11,134), (0,137), (-11,134), (-17,126)]], 8, base3((0, YF, 0), -UX, UY), 'fer_noir', 1.4)
    for x, z in ((-21,92), (0,91.5), (21,92), (-21,112), (21,112), (-21,129), (21,129), (-12,141), (12,141)): T([(x, YF+4.2, z)], UY, 1.7, 'acier')
    boite('Fond_foyer', (0, YF-.8, 114), (35, 2, 44), 'braise', .2)
    for x in np.linspace(-13, 13, 6): cyl((x, YF+1.5, 96), (x, YF+1.5, 108), 1.3, 'fer_noir', 6, 'Barreau_grille')
    for x, y, z in rg.uniform((-14, YF, 97), (14, YF+2, 103), (14, 3)): disque('Houille_rouge', (x, y, z), UY, 3.2, 3, 'charbon' if rg.random() < .5 else 'braise', 1.2, 6)
    for z in (101, 127): boite('Gond_fixe', (-21.5, YF+5, z), (6, 5, 9), 'fer_noir', 1)
PORTE = pivot('porte_foyer', (-20, YF+7, 114), CAISSE)
with pris(PORTE):
    plaque('Porte_foyer', [[(-18,94), (18,94), (18,127), (12,136), (0,139), (-12,136), (-18,127)], [(-9,117), (9,117), (9,120), (-9,120)], [(-9,123), (9,123), (9,126), (-9,126)]], 4, base3((0, YF+7, 0), UX, -UY) if False else base3((0, YF+7, 0), -UX, UY), 'peinture_rouge', 1.2)
    for z in (101, 127):
        boite('Penture', (-4, YF+9.6, z), (32, 1.8, 4.4), 'fer_noir', .6); cyl((-20.5, YF+8, z-5), (-20.5, YF+8, z+5), 2.0, 'acier', 8, 'Gond')
        T([(x, YF+10.6, z) for x in (-13, -3, 7)], UY, 1.2, 'acier')
    for x, z in ((-14,97), (0,97), (14,97), (14,112), (-14,112), (0,135.5)): T([(x, YF+9.2, z)], UY, 1.4, 'laiton_mat')
    cyl((13, YF+9, 111), (13, YF+14, 111), 1.4, 'acier', 8, 'Loquet'); cyl((13, YF+14, 111), (2, YF+14.5, 108), 1.6, 'laiton', 8, 'Poignee_foyer'); disque('Boule_loquet', (2, YF+14.5, 108), UY, 3, 4.6, 'laiton', 1.4, 10)
with pris(CAISSE):
    lampe((0, YF+14, 112), 340, (1., .42, .12), 6, d=(0, 1, -.35), angle=130, groupe='braise'); lampe((0, YF-2, 60), 60, (1., .36, .1), 3, groupe='braise')
    vapeur((0, YF+12, 130), (0, .6, 1), .5, .2, .7, 'chaleur')
    # cendrier sous la boîte à feu
    boite('Cendrier', (0, YB+8, 56), (56, 62, 20), 'tole', 1.5); boite('Ouie_cendrier', (0, YB+39.4, 55), (44, 1.2, 7), 'braise', .2)
    for x in np.linspace(-20, 20, 7): boite('Lame_cendrier', (x, YB+40.2, 55), (2.6, 1.6, 10), 'fer_noir', .4)
    for s in (1, -1): L((s*28.3, YB-20, 63), (s*28.3, YB+36, 63), 6, (s,0,0), 1.2, 'bronze')
    vapeur((0, YB+44, 48), (0, 1, -.5), .15, .06, .3, 'braises')
    boite('Support_plaque', (0, YB+41.9, 171), (36, 4.2, 16), 'fer_noir', .5)
    plaque_id((0, YB+43.98, 171), (0, 1, 0), [('CHAUDIERE 16 BAR', 3.2), ('PROPRIETE DE LA FONDERIE', 2.3), ('N. 0417-V-0912', 2.3)], 36, 16)

# ================= 5. BÂTI, essieu, marchepied
with pris(CAISSE):
    for s in (1, -1):
        boite('Longeron', (s*34, 106, 76), (7, 196, 14), 'fer_noir', 1.4)
        L((s*37.6, 14, 79), (s*37.6, 200, 79), 17, (s,0,0), 1.3, 'bronze'); L((s*37.6, 14, 72), (s*37.6, 200, 72), 13, (s,0,0), 1.3, 'bronze')
        profil_x('Flasque_palier', [[(YA-17,70), (YA+17,70), (YA+9,ZA-8), (YA,ZA-11), (YA-9,ZA-8)], cercle(YA, ZA, 5.5, 14)], s*34, 6, 'fonte', .8)
        anneau('Palier_essieu', (s*34, YA, ZA), UX, 5.4, 9.5, 11, 'bronze', 20, 1); graisseur((s*39.2, YA+7.6, ZA+4.8), (s*.6, .6, .5), 1.4)
        # montants qui remontent au col de cygne
        boite('Gousset_col', (s*21, 37, 98), (8, 24, 34), 'fer_noir', 1.6); boite('Pied_col', (s*26, 37, 84), (20, 30, 5), 'fer_noir', 1)
        T([(s*25.4, y, z) for y in (31, 43) for z in (90, 108)], (s,0,0), 1.6, 'acier')
    for y in (20, 160, 200): boite('Traverse_bati', (0, y, 74), (68, 8, 9), 'fer_noir', 1)
    # tôle larmée du poste de chauffe
    boite('Plancher_poste', (0, 172, 58), (86, 68, 4), 'plaque_sol', .8)
    for s in (1, -1): boite('Joue_plancher', (s*34, 180, 65), (6, 30, 12), 'fer_noir', .8)
    boite('Marche', (0, 203, 36), (60, 14, 3.4), 'plaque_sol', .8)
    for s in (1, -1): boite('Etrier_marche', (s*27, 204, 47), (3, 4, 22), 'fer_noir', .7)
    boite('Traverse_arriere', (0, 207, 59), (92, 6, 11), 'tole', 1.2)
    for x in (-38, -19, 0, 19, 38): T([(x, 210, 59)], UY, 2.0, 'acier')
    anneau('Anneau_arriere', (0, 207.5, 50), UY, 3, 6, 3, 'acier', 12)
    for x, y in ((-40, 196), (40, 196)): cyl((x, y, 60), (x, y, 142), 1.6, 'fer_noir', 8, 'Montant_gc')
    cyl((40, 196, 142), (40, 122, 116), 1.8, 'laiton', 8, 'Main_courante'); disque('Pomme_gc', (40, 196, 142), UZ, 3.2, 5, 'laiton', 1.4, 12); disque('Pomme_gc', (-40, 196, 142), UZ, 3.2, 5, 'laiton', 1.4, 12)

# ================= 6. ROUES ARRIÈRE à bandage strié
ROUES = []
for s in (1, -1):
    piv = pivot('roulement_roue_'+('d' if s > 0 else 'g'), (s*XR, YA, ZA), CAISSE, axe=(1, 0, 0), x=(0, 1, 0)); ROUES.append(piv)
    Fw = FX(s*XR, YA, ZA)
    j = tour('Jante', [(42,-6.2), (48.5,-7), (50.6,-6), (50.6,6), (48.5,7), (42,6.2), (41,0), (42,-6.2)], Fw, 'fonte', 44)
    rw = rotor(j, WR, parent=piv)
    with pris(rw):
        anneau('Bandage', (s*XR, YA, ZA), UX, 49.6, 50.8, 14.6, 'fer_noir', 44, .3)
        for i in range(32):
            a = 2*math.pi*i/32; u = V((0, math.cos(a), math.sin(a)))
            for c_ in (1, -1):      # deux demi-barrettes en chevron
                F_ = base3(V((s*XR, YA, ZA))+u*50.95, UX, u.cross(UX))
                boite('Strie', (0,0,0), (8.0, 2.0, 2.8), 'fonte', .0, F_@Matrix.Translation((c_*3.7, 0, 0))@Matrix.Rotation(c_*math.radians(30), 4, 'Y'))
        for i in range(8):
            a = 2*math.pi*i/8; u = V((0, math.cos(a), math.sin(a))); t = UX.cross(u)
            plaque('Rais', [[(9,-4.4), (43,-2.6), (43,2.6), (9,4.4)]], 4.6, base3((s*(XR+1), YA, ZA), u, UX), 'peinture_rouge' if i != 3 or s < 0 else 'acier', 1.0)
        anneau('Moyeu', (s*(XR+1), YA, ZA), UX, 4.6, 13, 13, 'laiton', 22, 1.4)
        anneau_riv((s*(XR+7.35), YA, ZA), (s,0,0), 9.5, 6, 1.2, 'acier')
        disque('Chapeau_roue', (s*(XR+9.5), YA, ZA), UX, 5.5, 4, 'laiton_mat', 1.6, 8)
        anneau_riv((s*(XR+6.9), YA, ZA), (s,0,0), 45.5, 16, 1.1, 'bronze')
ess = cyl((-92, YA, ZA), (92, YA, ZA), 4.8, 'acier_poli', 14, 'Essieu'); attacher(ess, CAISSE)

# ================= 7. MOTEUR et train d'engrenages, flanc gauche
M8 = .8
F48 = FX(-62, YA, ZA)
FB1, p14 = engrener(F48, M8, 48, 14, math.radians(137), 0.)
b = V(FB1.translation); FB2 = FX(-49, b.y, b.z)
FC, pc = engrener(FB2, M8, 42, 14, math.radians(101), 0.)
c = V(FC.translation)
W48 = WR; WB = -W48*48/14; WC = -WB*42/14
G_A = pivot('g_essieu', (-62, YA, ZA), CAISSE, axe=(1,0,0), x=(0,1,0)); G_B = pivot('g_renvoi', (-55, b.y, b.z), CAISSE, axe=(1,0,0), x=(0,1,0)); G_C = pivot('g_vilo', (-49, c.y, c.z), CAISSE, axe=(1,0,0), x=(0,1,0))
roue('Roue_48', M8, 48, 4.0, F48, 'laiton', W48, parent=G_A, trou=4.8, bras=6, moyeu=8, k=2)
roue('Pignon_14_renvoi', M8, 14, 4.6, FB1@Matrix.Rotation(p14, 4, 'Z'), 'acier', WB, parent=G_B, trou=2.2, k=2)
roue('Roue_42', M8, 42, 4.0, FB2, 'laiton_mat', WB, parent=G_B, trou=2.2, bras=5, moyeu=5, k=2)
roue('Pignon_14_vilo', M8, 14, 4.6, FC@Matrix.Rotation(pc, 4, 'Z'), 'acier', WC, parent=G_C, trou=2.2, k=2)
with pris(CAISSE):
    cyl((-38, b.y, b.z), (-66, b.y, b.z), 2.2, 'acier_poli', 10, 'Arbre_renvoi'); cyl((-36, c.y, c.z), (-78, c.y, c.z), 2.0, 'acier_poli', 10, 'Vilebrequin')
    # platine ajourée portant les arbres
    profil_x('Platine_moteur', [[(b.y-13,68), (YA-4,68), (c.y+13,c.z-4), (c.y+13,c.z+11), (c.y-13,c.z+11), (b.y-13,b.z+6)], cercle(c.y-3, b.z+2, 6, 12), cercle(YA-13, b.z+4, 4.5, 10)], -39.5, 3.4, 'fonte', .7)
    for y, z in ((b.y, b.z), (c.y, c.z)):
        anneau('Palier_moteur', (-42.5, y, z), UX, 2.1, 6, 5, 'bronze', 16); anneau_riv((-45.2, y, z), (-1,0,0), 4.4, 4, .8, 'acier', .7)
# manivelles et deux cylindres verticaux
XCY = (-59.5, -76.); CM = 5.0
for i, x in enumerate(XCY):
    xm = x+(3.6 if i == 0 else 0)
    d_ = disque('Plateau_manivelle', (x+(4.6 if i == 0 else 4.4), c.y, c.z), UX, 7.6, 2.4, 'laiton', .5, 20); rm = rotor(d_, WC, parent=CAISSE)
    ph = .0 if i == 0 else .25
    a = 2*math.pi*ph
    with pris(rm):
        my = c.y+CM*math.cos(a); mz = c.z+CM*math.sin(a)
        cyl((x+4.6, my, mz), (x-2.4, my, mz), 1.5, 'acier_poli', 8, 'Maneton'); disque('Chapeau_maneton', (x-2.6, my, mz), UX, 2.6, 1.6, 'bronze', .4, 8)
    with pris(CAISSE):
        z0 = c.z+27
        tour('Cylindre_vapeur', arrondir([(0,z0-2), (5.4,z0-2), (8.4,z0), (7,z0+2), (7,z0+22), (8.6,z0+23), (8.6,z0+27), (4,z0+29), (3,z0+33), (0,z0+33)], .8), repere((x, c.y, 0), UZ), 'laiton' if i == 0 else 'laiton_mat', 20)
        for z in (z0+7, z0+16): anneau('Frette_cyl', (x, c.y, z), UZ, 6.4, 7.9, 2.4, 'bronze', 20, .5)
        anneau_riv((x, c.y, z0+27.4), UZ, 6.2, 6, .9, 'acier')
        for dy in (-7.4, 7.4): cyl((x, c.y+dy, c.z+8), (x, c.y+dy, z0+1), 1.0, 'acier', 6, 'Colonnette')
        boite('Entablement', (x, c.y, c.z+9), (5, 18, 2.6), 'fonte', .6)
    tg = tour('Tige_piston', [(0,0), (2.6,0), (2.6,3), (1.3,3.2), (1.3,17), (0,17)], repere((x, c.y, c.z+9.5), UZ), 'acier_poli', 8); piston(tg, 2*CM*.8, WC, ph+.25, parent=CAISSE)
with pris(CAISSE):
    boite('Console_moteur', (-54, c.y, 153.5), (30, 9, 4), 'fonte', .8); boite('Console_moteur', (-44, c.y, 133), (6, 9, 42), 'fonte', .8)
    boite('Console_bas', (-42, c.y, 112), (6, 12, 8), 'fer_noir', .8)
    # admission depuis la chaudière (vanne), échappement vers la cheminée
    tube([(-38, 88, 188), (-52, 96, 184), (-60, c.y, 182), (-59.5, c.y, c.z+58)], 2.8, 'cuivre', 6)
    tube([(-60, c.y, 180), (-70, c.y, 178), (-76, c.y, c.z+58)], 2.2, 'cuivre', 6)
    robinet((-48, 94, 185.4), (-.9, .5, -.25), (0, 0, 1), 2.8)
    bride((-39, 89, 188), (-.8, .5, -.2), 2.8, 'fonte', 6)
    tube([(-76, c.y+6, c.z+26), (-76, c.y+14, c.z+34), (-70, c.y+18, 176), (-52, 96, 215), (-33, 88, 234)], 3.2, 'fer_noir', 7, 'Echappement_moteur')
    tube([(-59.5, c.y+6, c.z+26), (-59.5, c.y+12, 140), (-62, c.y+16, 160), (-73, c.y+17, 166)], 2.4, 'fer_noir', 7, 'Echappement_moteur')
    cyl((-76, c.y-6, c.z+26), (-76, c.y-14, c.z+16), 1.4, 'laiton', 8, 'Purgeur'); vapeur((-77, c.y-16, c.z+14), (-.6, -.5, -.3), .4, .1, 1.2, 'vapeur', 1.6)
    flexible([V((-59.5, c.y-6, c.z+45)), V((-52, c.y-22, 150)), V((-45, 62, 168)), V((-41, 60, 182))], .9, 'mailles', pas=3.5)

# ---- train de distribution à découvert, au-dessus de la roue gauche : vilebrequin -> vis de soute (18/45, 18/60 : 1/8,3)
XD1, XD2 = -66., -70.5
E0 = FX(XD1, c.y, c.z)
E1, pe1 = engrener(E0, M8, 18, 45, math.radians(6), 0.)
e1 = V(E1.translation); E1b = FX(XD2, e1.y, e1.z)
E2, pe2 = engrener(E1b, M8, 18, 60, math.radians(74), 0.)
e2 = V(E2.translation)
WD1 = -WC*18/45; WD2 = -WD1*18/60
G_D1 = pivot('g_distrib_1', (XD1, e1.y, e1.z), CAISSE, axe=(1,0,0), x=(0,1,0)); G_D2 = pivot('g_distrib_2', (XD2, e2.y, e2.z), CAISSE, axe=(1,0,0), x=(0,1,0))
roue('Pignon_18_vilo', M8, 18, 3.8, E0, 'acier', WC, parent=G_C, trou=2.0, k=2)
roue('Roue_45_distrib', M8, 45, 3.2, E1@Matrix.Rotation(pe1, 4, 'Z'), 'laiton', WD1, parent=G_D1, trou=2.2, bras=5, moyeu=5, k=2)
roue('Pignon_18_distrib', M8, 18, 3.8, E1b, 'acier', WD1, parent=G_D1, trou=2.2, k=2)
roue('Roue_60_vis', M8, 60, 3.4, E2@Matrix.Rotation(pe2, 4, 'Z'), 'laiton', WD2, parent=G_D2, trou=2.4, bras=6, moyeu=6, k=2)
with pris(CAISSE):
    cyl((-44, e1.y, e1.z), (-73.5, e1.y, e1.z), 2.0, 'acier_poli', 10, 'Arbre_distrib'); cyl((-58, e2.y, e2.z), (-74, e2.y, e2.z), 2.2, 'acier_poli', 10, 'Arbre_distrib')
    disque('Bout_arbre', (-73.6, e1.y, e1.z), UX, 3.2, 2, 'bronze', .5, 6); disque('Bout_arbre', (-73.8, e2.y, e2.z), UX, 4.0, 2.4, 'laiton', .6, 6)
    # platine ajourée derrière les roues, reprise sur le longeron
    u12 = (e2-e1).normalized(); n12 = UX.cross(u12)
    for q in (e1, e2): anneau('Palier_distrib', (-60.5, q.y, q.z), UX, 2.0, 6.4, 5, 'bronze', 14); anneau_riv((-58, q.y, q.z), (-1,0,0), 4.8, 4, .9, 'acier')
    cyl((-58.5, e1.y, e1.z), (-58.5, e2.y, e2.z), 3.2, 'fonte', 8, 'Flasque_distrib')
    for q in (e1, e2): cyl((-58.5, q.y, q.z), (-36, q.y-6, 80), 2.6, 'fonte', 8, 'Bras_distrib'); boite('Semelle_distrib', (-37.5, q.y-6, 80), (5, 10, 10), 'fer_noir', .8)

# ================= 8. FLANC DROIT : caisse à eau, potence et bras de prêt
with pris(CAISSE):
    XT = 66
    profil_x('Caisse_a_eau', [[(92,116), (100,108), (178,108), (186,116), (186,162), (178,168), (100,168), (92,162)]], XT, 44, 'peinture_verte', 3.0)
    for y in (104, 139, 174):
        boite('Sangle_caisse', (XT, y, 169), (46, 4.4, 1.8), 'laiton_mat', .5); boite('Sangle_flanc', (XT+22.6, y, 138), (1.8, 4.4, 62), 'laiton_mat', .5)
        T([(XT+23.8, y, z) for z in (112, 128, 146, 162)], UX, 1.2, 'acier'); T([(XT+x, y, 170.2) for x in (-14, 0, 14)], UZ, 1.2, 'acier')
    L((XT+22.2, 96, 164), (XT+22.2, 184, 164), 12, UX, 1.0); L((XT+22.2, 96, 112), (XT+22.2, 184, 112), 12, UX, 1.0)
    for y in (100, 176):
        boite('Console_caisse', (43, y, 105), (20, 6, 8), 'fer_noir', 1); boite('Console_montant', (38, y, 92), (7, 6, 28), 'fer_noir', .8)
    disque('Bouche_a_eau', (XT+4, 164, 171), UZ, 9, 6, 'laiton', 1.5, 20); disque('Couvercle_eau', (XT+4, 164, 175), UZ, 7, 3, 'laiton_mat', 1.2, 20); boite('Poignee_eau', (XT+4, 164, 177.4), (10, 2.4, 2.4), 'fer_noir', .7)
    cyl((XT+23, 176, 114), (XT+23, 176, 160), 1.3, 'verre', 8, 'Jauge_caisse')
    for z in (114, 160): disque('Bague_jauge', (XT+23, 176, z), UZ, 2.4, 3, 'laiton', .6, 8)
    plaque_id((XT+22.02, 122, 146), UX, [('EAU 500 L', 4.0), ('AUX BOUCHES SEULEMENT', 2.0)], 30, 13)
    plaque_id((XT+22.02, 154, 125), UX, [('PRET DE VAPEUR', 2.6), ('13 KG DE HOUILLE', 2.6)], 30, 11, 'fer_blanc')
    tube([(XT, 94, 116), (58, 74, 104), (46, 66, 100)], 2.6, 'cuivre', 8); robinet((56, 73, 104), (-.5, -.8, -.2), (1, -.3, .5), 2.4)
    # eau d'arrosage : de la caisse au moyeu par le col de cygne
    tube([(50, 96, 112), (48, 60, 140), (44, 30, 160), (24, 6, 197), (20, -60, 202), (18, -104, 201)], 1.8, 'cuivre', 6)
    for y in (-60, -96): boite('Collier_col', (20, y, 200), (7, 3, 5), 'laiton', .6)
    flexible([V((18, -104, 201)), V((40, -128, 206)), V((76, -140, 196)), V((96, -140, 160)), V((96, -134, 100)), V((95, -130, 82))], 1.5, 'fer_noir', pas=5.5)
# potence
XP_, YP_ = 58., 42.
with pris(CAISSE):
    disque('Socle_potence', (XP_, YP_, 108), UZ, 8, 14, 'fonte', 1.6, 18); boite('Console_potence', (46, YP_, 102), (28, 10, 8), 'fer_noir', 1)
    cyl((XP_, YP_, 108), (XP_, YP_, 232), 3.8, 'fer_noir', 12, 'Fut_potence')
    for z in (150, 210): boite('Collier_potence', (48, YP_, z), (22, 6, 5), 'fer_noir', .8); anneau('Bague_potence', (XP_, YP_, z), UZ, 3.6, 6, 7, 'bronze', 14)
    cyl((42, 50, 176), (XP_, YP_+5, 160), 2.2, 'cuivre', 8, 'Vapeur_pret'); robinet((48, 48, 171), (XP_-42, -3, -16), (1, -.5, .3), 2.6)
    tube([(XP_, YP_+5, 160), (XP_+2, YP_+7, 200), (XP_+2, YP_+6, 230)], 2.4, 'cuivre', 6)
POT = pivot('potence', (XP_, YP_, 234), CAISSE)
with pris(POT):
    disque('Tete_potence', (XP_, YP_, 236), UZ, 6, 9, 'bronze', 1.4, 16); graisseur((XP_, YP_, 240.6), UZ, 1.8)
    cyl((XP_, YP_, 236), (XP_+6, 150, 238), 3.0, 'fer_noir', 10, 'Fleche_potence')
    cyl((XP_, YP_+3, 214), (XP_+4, 108, 236), 1.8, 'fer_noir', 8, 'Contrefiche'); anneau('Bague_mat', (XP_, YP_, 213), UZ, 3.8, 6.6, 6, 'bronze', 14)
    boite('Lien_contrefiche', (XP_, YP_+1, 225), (3, 3, 26), 'fer_noir', .5)
    for y in (90, 148): x = XP_+6*(y-YP_)/108; anneau('Collier_fleche', (x, y, 237), UY, 3, 5.2, 4, 'laiton', 12)
    flexible([V((XP_+2, YP_+6, 230)), V((XP_+4, 56, 243)), V((XP_+7, 92, 243)), V((XP_+9, 140, 244)), V((XP_+10, 158, 232)), V((XP_+16, 148, 204)), V((XP_+22, 124, 190)), V((XP_+24, 104, 204)), V((XP_+22, 96, 218))], 2.3, 'mailles', pas=5.5)
    # raccord à baïonnette, pendu à son crochet
    tube([(XP_+5, 90, 236), (XP_+18, 92, 232), (XP_+22, 96, 224)], 1.0, 'acier', 6, 'Crochet_raccord')
    cyl((XP_+22, 96, 216), (XP_+22, 96, 233), 4.2, 'bronze', 14, 'Raccord_baionnette'); anneau('Bague_baionnette', (XP_+22, 96, 228), UZ, 4, 6.2, 4, 'laiton', 14)
    for a in (0, math.pi): cyl((XP_+22+4*math.cos(a), 96+4*math.sin(a), 231), (XP_+22+8*math.cos(a), 96+8*math.sin(a), 231), 1.3, 'acier', 6, 'Ergot')

# ================= 9. SOUTE et vis de soute (arrière gauche), tisonnier
with pris(CAISSE):
    boite('Fond_soute', (-64, 176, 64), (42, 56, 4), 'fer_noir', 1)
    boite('Paroi_soute', (-84, 176, 92), (3, 58, 56), 'tole', .8); boite('Paroi_soute', (-44, 182, 88), (3, 46, 48), 'tole', .8)
    boite('Paroi_soute', (-64, 204, 89), (42, 3, 50), 'tole_rouillee', .8); boite('Paroi_soute', (-64, 148, 88), (42, 3, 48), 'tole', .8)
    for y in (148, 204):
        boite('Corniere_soute', (-85, y, 92), (4.5, 4.5, 58), 'fer_noir', .8)
        L((-82, y+(1.8 if y > 170 else -1.8), 70), (-82, y+(1.8 if y > 170 else -1.8), 112), 4, (0, 1 if y > 170 else -1, 0), 1.2)
    L((-85.8, 152, 112), (-85.8, 200, 112), 6, -UX, 1.2); L((-85.8, 152, 70), (-85.8, 200, 70), 6, -UX, 1.2)
    boite('Lisse_soute', (-84.5, 176, 121.5), (4.6, 62, 4), 'laiton_mat', 1)
    boite('Console_soute', (-41, 160, 70), (16, 8, 7), 'fer_noir', 1)
    for i in range(30):
        p = rg.uniform((-78, 154, 100), (-50, 198, 108)); p[2] += 8*max(0, 1-((p[0]+64)/16)**2-((p[1]-176)/24)**2)
        boite('Houille', (0,0,0), tuple(rg.uniform(7, 12.5, 3)), 'charbon', 1.4, repere(V(p), V(rg.uniform(-1, 1, 3))))
    boite('Lit_houille', (-64, 176, 97), (40, 54, 8), 'charbon', 2)
    plaque_id((-85.52, 176, 94), -UX, [('SOUTE 130 KG', 3.2), ('25 KG A L HEURE', 2.4)], 30, 12, 'fer_blanc')
    # vis de soute : auge ouverte qui monte vers la porte
    A_, B_ = V((-52, 160, 80)), V((-24, 121, 100)); d = (B_-A_).normalized(); e = d.cross(UZ).normalized(); f = e.cross(d)
    for s_ in (1, -1): cyl(A_+e*s_*7+f*-2, B_+e*s_*7+f*-2, 1.5, 'fer_noir', 8, 'Rive_auge')
    cyl(A_-f*7, B_-f*7, 2.4, 'tole', 8, 'Fond_auge')
    for t in (.1, .5, .9):
        p = A_.lerp(B_, t); tube([p+e*7-f*2, p+e*4-f*6.6, p-f*7.6, p-e*4-f*6.6, p-e*7-f*2], 1.0, 'laiton_mat', 6)
    disque('Palier_vis_soute', B_+d*1.5, d, 5, 4, 'bronze', 1, 12)
    boite('Goulotte_foyer', (-22, 119, 97), (12, 10, 10), 'fer_noir', 1.2)
Lv = (B_-A_).length
ame = cyl(A_-d*4, B_, 1.8, 'acier_poli', 8, 'Ame_vis_soute')
ame.matrix_world = repere(A_-d*4, d)
rv = rotor(ame, abs(WD2), parent=CAISSE)
J0, J1 = V((-61, e2.y, e2.z)), A_-d*8; dj = (J1-J0).normalized()
arbre_j = cyl(J0, J1, 1.7, 'acier', 8, 'Arbre_cardan'); arbre_j.matrix_world = repere(J0, dj)
rj = rotor(arbre_j, abs(WD2), parent=CAISSE)
with pris(rj):
    for q in (J0, J1):
        disque('Noix_cardan', q, dj, 3.6, 5, 'bronze', 1., 8)
        boite('Croisillon', (0,0,0), (9, 2.2, 2.2), 'fer_noir', .5, repere(q, dj)); boite('Croisillon', (0,0,0), (2.2, 9, 2.2), 'fer_noir', .5, repere(q, dj))
with pris(CAISSE):
    t_ = (148-J0.y)/(J1.y-J0.y); disque('Traversee_soute', J0.lerp(J1, t_)+V((0, -2, 0)), UY, 5.5, 2.4, 'laiton', .6, 12)
with pris(rv):
    Fv = repere(A_, d); n_ = 60
    Pa = [Fv@V((r*math.cos(i/n_*5*2*math.pi), r*math.sin(i/n_*5*2*math.pi), Lv*i/n_)) for r in (1.6, 5.8) for i in range(n_+1)]
    maillage('Helice_soute', Pa, [[i, i+1, n_+2+i, n_+1+i] for i in range(n_)], 'acier', lisse=60.)
    tuyau('Bord_helice', Pa[n_+1:], .5, 'acier', lisse=False, n=4)
    disque('Pignon_vis_soute', A_-d*4.5, d, 5, 3, 'laiton', .6, 10)
    boite('Carre_vis_soute', (0,0,0), (4, 4, 4), 'acier', .5, repere(A_-d*7, d))
with pris(CAISSE):
    # ringard et pelle au râtelier
    cyl((-42, 210, 64), (-42, 206, 158), 1.4, 'fer_noir', 8, 'Ringard'); tube([(-42, 206, 158), (-42, 205.6, 166), (-36, 205.6, 167), (-36, 206, 160)], 1.4, 'fer_noir', 6, 'Oeil_ringard')
    boite('Ratelier', (-43, 205, 120), (8, 6, 4), 'laiton_mat', .8); boite('Ratelier', (-43, 207, 68), (8, 7, 4), 'laiton_mat', .8)
# tringle de grille
GRIL = pivot('tringle_grille', (30, YB+30, 72), CAISSE)
with pris(GRIL):
    cyl((24, YB+20, 72), (24, 182, 72), 1.6, 'acier', 8, 'Tringle_grille'); cyl((24, 182, 72), (24, 186, 104), 1.6, 'acier', 8, 'Levier_grille'); disque('Boule_grille', (24, 186.4, 106), UZ, 3.6, 7, 'peinture_rouge', 2, 10)
with pris(CAISSE):
    boite('Guide_tringle', (26, 160, 73), (10, 5, 8), 'bronze', .8)
    ancre('poste', (0, 176, 60), (0, -1, 0), metier='chauffeur')
    ancre('interaction', (0, YF+16, 112), (0, 1, 0), action='charger_foyer')
    ancre('prise_vapeur', (XP_+22, 96, 214), (0, 0, -1))
    plaque_id((24, YB-44.6+6.2, 180), (.5, -.866, 0), [('TASSARD', 5.0), ('40 ANS DE SERVICE', 2.2)], 26, 12)

# ================= 10. ce qu'un chauffeur laisse à bord : feu de gabarit, burette, pelle, graisseur central
with pris(CAISSE):
    # feu rouge de recul, récupéré d'un wagonnet (monture dépareillée)
    boite('Potelet_feu', (-40, 196, 147), (3, 3, 10), 'fer_blanc', .5)
    tour('Corps_feu', [(0,150), (5.5,150), (6.5,152), (6.5,154), (4.5,155)], repere((-40, 196, 0), UZ), 'tole_rouillee', 10)
    tour('Verre_feu', [(4.6,155), (5.4,159), (4.6,165)], repere((-40, 196, 0), UZ), 'signal_rouge', 10)
    tour('Chapeau_feu', [(6.4,165), (6.8,166.4), (2.5,170), (0,170.5)], repere((-40, 196, 0), UZ), 'laiton_mat', 10)
    for a in range(4): q = a*math.pi/2+.4; cyl((-40+5.8*math.cos(q), 196+5.8*math.sin(q), 153), (-40+5.8*math.cos(q), 196+5.8*math.sin(q), 166), .55, 'fer_noir', 5, 'Cage_feu')
    lampe((-40, 202, 160), 25, (1., .08, .03), 4, groupe='signal')
    # burette à long bec sur le plancher
    tour('Burette', arrondir([(0,60), (6,60), (6.4,61), (6.4,70), (3,75), (2,77), (2,79), (0,79)], .8), repere((-24, 196, 0), UZ), 'cuivre', 12)
    tube([(-20, 196, 71), (-12, 195, 81), (-3, 193, 86)], .8, 'laiton', 5, 'Bec_burette'); tube([(-29, 196, 63), (-34, 196, 71), (-29, 196, 76), (-25, 196, 74)], 1.1, 'fer_noir', 5, 'Anse_burette')
    # pelle couchée contre la soute
    plaque('Pelle', [[(-9,-12), (9,-12), (11,8), (-11,8)]], 1.6, base3((-37, 190, 74), UY, -UX), 'acier', .3)
    cyl((-37, 190, 80), (-40, 204, 128), 1.5, 'fer_noir', 8, 'Manche_pelle')
    # graisseur central à six départs, sur le flanc droit de la boîte à feu : un tour de vis par quart
    boite('Graisseur_central', (45.5, 74, 130), (8, 24, 14), 'laiton', 1.2)
    for i, y in enumerate((66, 72, 78, 84)):
        tour('Godet', [(1.8,137), (2.4,138), (2.4,143), (1,144), (0,144.5)], repere((46.5, y, 0), UZ), 'verre_ambre' if i % 2 else 'laiton_mat', 8)
    boite('Manivelle_graisseur', (50.5, 62.5, 130), (2.4, 2.4, 12), 'acier', .5); cyl((49, 62.5, 130), (54, 62.5, 130), 1.6, 'bronze', 8, 'Axe_graisseur')
    for k, pts in enumerate(([(47, 68, 123), (48, 80, 104), (42, 104, 84), (39, 118, 68)], [(47, 74, 123), (50, 70, 100), (42, 50, 88), (38, 30, 92)],
                             [(46, 80, 123), (48, 96, 112), (44, 112, 90), (38, 140, 82)], [(48, 66, 123), (52, 50, 120), (55, 42, 114), (58, 42, 112)])):
        tube(pts, .6, 'cuivre', 4, 'Fil_huile')
    # chaîne de sûreté pendue à la traverse arrière
    for i in range(9):
        x = -30+i*4.9; z = 55-2.5*math.sin(i/8*math.pi)
        tuyau('Maillon', [V((x+2.8*math.cos(q), 210.15+(1.3*math.sin(q) if i % 2 else 0), z+(0 if i % 2 else 2.1*math.sin(q)))) for q in np.linspace(0, 2*math.pi, 9)], .55, 'fer_noir', lisse=False, n=4, bouts=False)

# ================= suie en haut, huile aux organes, fonte nette en bas
bpy.context.view_layer.update()
for o in bpy.data.objects:
    if o.type not in ('MESH', 'CURVE', 'FONT'): continue
    z = sum((o.matrix_world@V(q)).z for q in o.bound_box)/8
    o['suie'] = float(min(1., max(.06, (z-70)/170)))
    nm = o.name.split('.')[0]
    if nm in ('Virole', 'Bosse', 'Lame_racloir', 'Strie'): o['suie'] = .02
    if nm in ('Cheminee', 'Chapeau', 'Dome', 'Cadre_foyer', 'Fond_cheminee'): o['suie'] = 1.
    if nm.startswith(('Palier', 'Secteur', 'Pignon', 'Roue', 'Arbre', 'Vilebrequin', 'Noix', 'Tige', 'Essieu', 'Cheville', 'Moyeu')): o['huile'] = .6
    if nm.startswith(('Secteur', 'Pignon_12', 'Roue_de_vis', 'Filet_vis')): o['suie'] = .08      # dents graissées, frottées à chaque braquage : le métal reste lisible

# ================= 10. CYCLES
def cl(t): return max(0., min(1., t))
def ss(t): t = cl(t); return t*t*(3-2*t)
def pic(t, c, w): d = (t-c+.5) % 1.-.5; return math.exp(-(d/w)**2)
def pose(y=0., saut=0., assiette=0., roulis=0., chape=0., dist=None, visg=0., visd=0., vol=(0, 0, 0), chap=0., lev=0., porte=0., pot=0., gril=0.):
    # y : avance (cm, vers -Y). saut : levée du cylindre en cm. assiette : tangage de la caisse, degrés
    placer(ROOT, dy=-y, rx=-math.degrees(saut/250.))
    tourner(CAISSE, x=assiette, y=roulis)
    tourner(CHAPE, z=chape); tourner(PIGN, z=-5*chape); tourner(VIS, x=-5*chape*12)
    d = y if dist is None else dist
    tourner(ROUL, z=math.degrees(d/RD))
    a = math.degrees(d/RR)
    for p in ROUES: tourner(p, z=a)
    tourner(G_A, z=a); tourner(G_B, z=-a*48/14); tourner(G_C, z=a*48/14*42/14)
    tourner(VG, x=visg); tourner(VD, x=visd)
    for p, v in zip(VOLETS, vol): tourner(p, x=v)
    tourner(CHAP, x=chap); tourner(LEV, z=lev); tourner(PORTE, z=porte); tourner(POT, z=pot); placer(GRIL, dy=gril)

def repos(t):
    s = onde(t); r = onde(t, 2, .2); g = pic(t, .62, .025)+pic(t, .68, .025)
    pose(assiette=.35*s, roulis=.1*r, chape=1.2*onde(t, 1, .3), dist=0., visg=26*pic(t, .3, .035)+4*r, visd=30*pic(t, .33, .03)+3*r,
         vol=(8*max(0, onde(t, 2)), 8*max(0, onde(t, 2, .15)), 8*max(0, onde(t, 2, .3))), chap=12+7*s+10*pic(t, .8, .04), porte=14*pic(t, .48, .09), pot=2.0*onde(t, 1, .1), gril=6*g)
cycle('repos', 6.0, repos)

TB = 50/360.     # la bosse touche le sol : un tour de cylindre par cycle
def marche(t):
    u = (t-TB+.5) % 1.-.5                                  # instant relatif au choc
    mont = math.exp(-(u/.022)**2)                           # la bosse passe sous la génératrice : 12 mm
    reb = math.exp(-max(0, u-.03)*14)*math.sin(max(0, u-.03)*2*math.pi*11) if u > .03 else 0.
    pose(saut=1.2*mont-.35*reb, assiette=.18*onde(t, 3)+.5*reb, roulis=-.35*mont+.12*onde(t, 2), chape=2.2*onde(t)+.6*onde(t, 3, .2), dist=0.,
         visg=6+5*onde(t, 3)+18*mont, visd=5+4*onde(t, 3, .2)+22*mont, vol=(10*mont+4*onde(t, 9), 10*mont+4*onde(t, 9, .3), 10*mont+4*onde(t, 9, .6)),
         chap=26+9*onde(t, 6)+16*reb, porte=3.5*max(0, reb), pot=1.6*onde(t, 2, .4)+3*reb, gril=5*pic(t, .45, .02)+5*pic(t, .5, .02))
cycle('marche', DUREE, marche, avance=DUREE*V1)

def travail(t):
    y = 75*math.sin(2*math.pi*t); v = math.cos(2*math.pi*t); acc = -math.sin(2*math.pi*t)
    k = pic(t, .25, .05)+pic(t, .75, .05)                   # renversements
    pose(y=y, assiette=1.0*acc+.25*onde(t, 6)*abs(v), roulis=.15*onde(t, 3), chape=6*math.sin(4*math.pi*t)*abs(math.sin(2*math.pi*t)),
         visg=12+10*k, visd=10+14*k, vol=(14*abs(v), 12*abs(v), 10*abs(v)), chap=14+24*abs(v), porte=28*pic(t, .5, .06), pot=2.5*acc, gril=8*(pic(t, .24, .02)+pic(t, .76, .02)))
cycle('travail', 6.5, travail)

def parle(t):
    s1 = pic(t, .15, .06)+pic(t, .36, .05); s2 = pic(t, .62, .09); u = cl(s1+s2)
    pose(assiette=-.7*u, dist=0., visg=-8*s1+18*s2, visd=20*s1-10*s2, lev=-22*s1-34*s2,
         vol=(36*s1+10*s2, 20*s1+34*s2, 8*s1+40*s2), chap=10+24*s1+38*s2, pot=1.5*onde(t, 2), chape=.8*onde(t))
cycle('parle', 2.8, parle)

def peur(t):
    u = ss(t/.15)*(1-ss((t-.8)/.2))
    pose(assiette=1.4*u+.2*onde(t, 9)*u, dist=0., visg=40*u, visd=44*u, vol=(-4*u, -4*u, -4*u), chap=20*(1-u)-1*u, chape=1.0*onde(t, 8)*u)
cycle('peur', 3.2, peur)

def froid(t):
    s = onde(t)
    pose(assiette=1.1+.1*s, dist=0., chape=-3, visg=34+2*s, visd=38+2*s, vol=(0, 0, 0), chap=-.5+.5*s, porte=0., pot=-1.0, lev=6)
cycle('froid', 7.0, froid)

exporter(dict(titre='Tassard', espece='dameur', metier='tasser la cendre neuve devant la voirie', resume='Rouleau de voirie vivant : cylindre de fonte bosselé à la proue, chaudière debout qui regarde par-dessus',
              fiche='docs/bestiaire/rouleurs/rouleaux-et-balayeuses.md', vitesse_nominale=V1), taille=(190, 420, 310), tolerer=('Graduation', 'Texte'))
