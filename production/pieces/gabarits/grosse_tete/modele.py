"""Grosse-tête, compteur de gaine et aide de guichet. Fiches : docs/bestiaire/gabarits/petites-coulees.md, docs/savoirs/graver-un-esprit.md.
Silhouette : un crâne de laiton de 70 cm sur un corps en roseau, petits pieds ; de profil, une balance romaine : la tête devant, le fléau et le plomb derrière.
Masses : la tête écrase tout ; tronc en petit baril vert, quatre tambours de porcelaine sur le ventre ; plomb en disques empilés qui pend dans le dos.
Asymétrie : train d'engrenages à la tempe gauche, niveau d'eau et plaque rapportée à la tempe droite, hublot aux cames à l'arrière droit, un oeil plus grand, une jambe rallongée.
Énergie : bouteille de vapeur couchée au bas du dos -> pompe -> huile aux vérins ; pile -> yeux, moteurs fins ; chaleur par la couronne de neuf échappements.
Geste : il penche son crâne sur son ventre, pousse la molette des tambours, le plomb monte pour le retenir. Côté droit de la créature = x négatif."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import anim, random, base, meca
demarrer('grosse_tete', 'creature', tol=.24); rd = random.Random(718)
T = Matrix.Translation; V = V3; rad = math.radians

# ---------------- mode jeu : 62 000 triangles. Visserie fondue par métal, dentures en trapèzes, petits congés supprimés
if R['mode'] == 'jeu':
    def seg(r, n=None): k = int(math.ceil(math.pi/math.acos(max(-.5, 1-R['tol']/max(r, 1e-3))))); k = min(max(k, 5 if r < 1. else 7), 40); return max(3, min(k, n) if n else k)
    base.seg = meca.seg = seg; _ar, _dv, _bo, _pl, _tx = arrondir, meca._developpante, boite, plaque, texte
    def arrondir(p, b=.05, s=None, ferme=False): return list(p) if b < .22 and not ferme else _ar(p, b, 1, ferme)
    def boite(nom, c, d, mat, biseau=.1, Mx=None, sans=''):
        if biseau > .45: return _bo(nom, c, d, mat, biseau, Mx, sans)
        Q = [(i*d[0]/2, j*d[1]/2, k*d[2]/2) for i in (-1,1) for j in (-1,1) for k in (-1,1)]; o = maillage(nom, Q, [[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]], mat); C = T(V3(c)); o.matrix_world = Mx@C if Mx is not None else C; return o
    def plaque(nom, L, ep, Mx, mat, biseau=.05): return _pl(nom, L, ep, Mx, mat, biseau if biseau >= .25 else 0)
    meca.plaque = plaque
    def _dent(m, z, trou=0., bras=0, **k):
        rp = m*z/2; g = math.pi/z; rr = rp-1.16*m
        L = [[(q*math.cos(a), q*math.sin(a)) for i in range(z) for q, a in ((rr, 2*g*i-g*.95), (rp+m, 2*g*i-g*.34), (rp+m, 2*g*i+g*.34), (rr, 2*g*i+g*.95))]]
        if trou: L.append(cercle(0, 0, trou, 8))
        if bras:
            ro = rr-2.2*m; ri = max(trou*2.4, rp*.22); w = .07*rp+.25*m
            for i in range(bras):
                a0 = 2*np.pi*i/bras; a1 = a0+2*np.pi/bras; L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 4)]+[(ri*math.cos(a), ri*math.sin(a)) for a in (a1-min(w/ri, .9*np.pi/bras), a0+min(w/ri, .9*np.pi/bras))])
        return L
    meca._developpante = _dent; VIS = []
    def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): VIS.append((repere(p, n, (p[0]*7+p[2]*13) % 3.1), r, mat, tete))
    meca.vis = vis
    def _vis_poser():
        for mt in {v[2] for v in VIS}:
            Q = []; F = []
            for M_, r, m, t in VIS:
                if m != mt: continue
                k = 4 if t == 'carree' else 6; b = len(Q)
                for rr, z in ((1.4, -.35), (1.1, 1.0)): Q += [tuple(M_@V3((r*rr*math.cos(a), r*rr*math.sin(a), r*z))) for a in np.arange(k)*2*np.pi/k]
                F += [[b+i, b+(i+1) % k, b+k+(i+1) % k, b+k+i] for i in range(k)]+[[b+k+i for i in range(k)], [b+i for i in range(k-1, -1, -1)]]
            maillage('Visserie', Q, F, mt, lisse=20)
        VIS.clear()
    def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
        Q = []; F = []; a = np.arange(5)*2*np.pi/5
        for p, d in zip(P, N):
            M_ = repere(p, d); b = len(Q)
            Q += [tuple(M_@V3((r*1.1*math.cos(x), r*1.1*math.sin(x), -r*.2))) for x in a]+[tuple(M_@V3((0,0,r*.6)))]; F += [[b+i, b+(i+1) % 5, b+5] for i in range(5)]
        return maillage(nom, Q, F, mat, lisse=50.) if Q else None
    base.rivets = meca.rivets = rivets
    def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
        L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); Q = lissage(pts, int(min(L/(r*3.2), 24))+3); o = tuyau('Flexible', Q, r, mat, lisse=False, rayons=[1.2 if i % 2 else .9 for i in range(len(Q))], n=5, bouts=False); collier(Q[0], Q[2]-Q[0], r); collier(Q[-1], Q[-3]-Q[-1], r); return o
    def texte(txt, Mx, h, mat='encre', ep=.02): o = _tx(txt, Mx@T((0,0,.03)), h, mat, 0); o.data.fill_mode = 'FRONT'; o.data.resolution_u = 1; return o
    def graisseur(p, n, r=.45): tour('Graisseur', [(r*.45,-.3), (r*.45,r*.6), (r,r*.9), (r,r*2.2), (0,r*2.8)], repere(p, n), 'laiton', 6)
    meca.graisseur = graisseur
    def collier(p, d, r, mat='laiton'): tour('Collier', [(r*1.5,0), (r*1.55,r*1.8), (r*.9,r*2.1)], repere(p, d), mat, 6)
    meca.collier = collier
    _Pris = pris
    class pris(_Pris):
        def __enter__(s): _vis_poser(); return super().__enter__()
        def __exit__(s, *a): _vis_poser(); super().__exit__(*a)
else:
    def _vis_poser(): pass

def anneau(nom, c, d, r0, r1, h, mat, n=None): return tour(nom, [(r0,-h/2), (r1*.96,-h/2), (r1,-h*.3), (r1,h*.3), (r1*.96,h/2), (r0,h/2), (r0,-h/2)], repere(c, d), mat, n)
def disque(nom, c, d, prof, mat, n=None): return tour(nom, prof, repere(c, d), mat, n)
def tige(a, b, r, mat='acier', n=6): a, b = V(a), V(b); L = (b-a).length; return tour('Tige', [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, min(n, 6))
def axe_(c, d, r, L, mat='acier_poli', n=8): return barre('Axe', V(c)-V(d).normalized()*L/2, V(c)+V(d).normalized()*L/2, r, mat, .06, n)
def boulon(p, n, r=.45, mat='acier', t='carree'): vis(p, n, r, mat, t, rondelle=False)
def artic(p, ax, r, L, mat='laiton_mat'):
    p = V(p); ax = V(ax).normalized(); h = L/2
    tour('Moyeu', [(r*.5,-h), (r,-h*.8), (r,h*.8), (r*.5,h)], repere(p, ax), mat, 10)
    for s in (1,-1): tour('Chapeau', [(r*.58,-.2), (r*.4,.35), (0,.4)], repere(p+ax*s*h, ax*s), 'acier', 8); boulon(p+ax*s*(h+.3), ax*s, r*.28)

# ================================= PIVOTS
bas = pivot('bassin', (0, 2, 62))
tors = pivot('torse', (0, 2, 70), bas)
cou = pivot('cou', (0, 1, 106), tors)
tete = pivot('tete', (0, 1, 116), cou)
poids = pivot('poids', (0, 43, 113), tete)

# ================================= LA TÊTE : coque d'ellipsoïde tôlée
HC = V((0, -4, 146.5)); A, B, C = 35., 32., 32.5
def S(th, ph, k=1.):
    """point de la coque : th azimut depuis l'avant (vers +X), ph élévation, en degrés"""
    th, ph = rad(th), rad(ph); cr = max(math.cos(ph), 0)**.86; q = 1-.13*max(0, -math.sin(ph))**1.5
    return HC+V((A*cr*q*math.sin(th), -B*cr*q*math.cos(th), C*math.sin(ph)))*k
def Sn(th, ph): 
    n = (S(th+.5, ph)-S(th-.5, ph)).cross(S(th, ph+.5)-S(th, ph-.5)).normalized()
    return n if n.dot(S(th, ph)-HC) > 0 else -n
def coque(u, v, k=1.):
    th = 2*np.pi*u; ph = -np.pi/2+.04+(np.pi-.08)*v; cr = np.cos(ph)**.86; q = 1-.13*np.maximum(0, -np.sin(ph))**1.5
    return np.stack([HC.x+A*k*cr*q*np.sin(th), HC.y-B*k*cr*q*np.cos(th), HC.z+C*k*np.sin(ph)], 1)
OEIL = [(-24.5, -3.5, 10.6), (23.5, -2.5, 9.6)]          # (azimut, élévation, rayon du trou) : le droit est plus grand
FEN = (88, 3, 11.6)                                    # fenêtre du train à la tempe gauche
HUB = (-142, 0, 10.6)                                   # hublot des cames, arrière droit
BOUCHE = (0, -35)
P_, N_, TR = surface(coque, 104, 64)
def trous(P):
    f = P[:,2]-(HC.z-C+6.5)
    for th, ph, r in OEIL+[FEN, HUB]: f = np.minimum(f, np.linalg.norm(P-np.array(S(th, ph)), axis=1)-r)
    return f
q = P_-np.array(HC); az = np.degrees(np.arctan2(q[:,0], -q[:,1])); el = np.degrees(np.arcsin(np.clip(q[:,2]/C, -1, 1))); rh = np.hypot(q[:,0], q[:,1]); d_az = lambda a, b: np.minimum(az-a, b-az)*rh*math.pi/180
cal = (el-36)*.57                                      # > 0 : calotte
face = np.minimum(d_az(-52, 52), -cal)
cotes = np.minimum(np.minimum(np.abs(az)-52, 128-np.abs(az))*rh*math.pi/180, -cal)
dos = np.minimum((np.abs(az)-128)*rh*math.pi/180, -cal)
piece_r = np.minimum(d_az(-118, -68), np.minimum((el+24)*.57, (16-el)*.57))     # plaque refrappée
G_ = .28
piece_j = np.minimum(d_az(20, 50), np.minimum((el+48)*.57, (-17-el)*.57))     # seconde plaque refrappée, joue gauche
with pris(tete):
    for nom, f, mat, gr in (('Face', np.minimum(face, -piece_j), 'laiton', 3), ('Calotte', cal, 'cuivre', 7), ('Joues', np.minimum(cotes, -piece_r), 'laiton_mat', 11), ('Occiput', dos, 'bronze', 19)):
        tole(nom, P_, N_, TR, np.minimum(f-G_, trous(P_)), mat, base=0, ep=.7, r=.5, riv=(1.5, 5.4, .55), graine=gr, bosse=.18, rmat='bronze' if nom != 'Face' else 'laiton_mat')
    tole('Rapporte_joue', P_, N_, TR, np.minimum(piece_j-.2, trous(P_)), 'fer_blanc', base=.35, ep=.45, r=.4, riv=(1.0, 3.2, .65), graine=51, bosse=.25, rmat='cuivre')
    tole('Rapporte', P_, N_, TR, np.minimum(piece_r-.2, trous(P_)), 'tole', base=.45, ep=.5, r=.4, riv=(1.3, 3.6, .7), graine=41, bosse=.3, rmat='acier')
    Pi, Ni, Ti = surface(lambda u, v: coque(u, v, .962), 36, 24)
    tole('Fond_crane', Pi, Ni, Ti, trous(Pi)+.5, 'fer_noir', base=0, ep=.2, r=.3, riv=None, bosse=0)
    # cerclage de calotte et couvre-joint méridien
    tuyau('Cercle_calotte', [S(a, 36, 1.012) for a in range(-180, 181, 9)], .95, 'bronze', lisse=False, n=6, bouts=False)
    tuyau('Cercle_bas', [S(a, -52.5, 1.0) for a in range(-180, 181, 12)], 1.35, 'fer_noir', lisse=False, n=7, bouts=False)
    for a in range(-165, 181, 30): boulon(S(a, -52.5, 1.0)+Sn(a, -52.5)*1.3, Sn(a, -52.5), .75)
    for s_th in (0, 180):
        pts = [S(s_th, p, 1.012) for p in range(37 if s_th == 0 else -40, 89, 8)]
        tuyau('Couvre_joint', pts, .8, 'fer_noir', lisse=False, n=6)
    for p in range(44, 80, 9): boulon(S(0, p, 1.012)+Sn(0, p)*.8, Sn(0, p), .6, 'laiton')
    for p in range(-30, 80, 12): boulon(S(180, p, 1.012)+Sn(180, p)*.8, Sn(180, p), .6)


with_tete = []
# -------- les deux hublots d'ambre
volets = []; bas_p = []; iris = []
ZC = 22.; RP = 26.9                                   # paupières : calottes qui glissent autour d'un axe loin derrière le verre
def paupiere(nom, M, a, R, sens, mat):
    """demi-calotte au repos fermée (bord sur la ligne médiane) ; sens : +1 haute, -1 basse"""
    nu, nv = 10, 4; Q = []
    for e in (0., -.55):
        for j in range(nv+1):
            y = a*.985*j/nv; w = math.sqrt(max(a*a-y*y, 0))
            for i in range(nu+1):
                x = w*(2*i/nu-1); Q.append(tuple(M@V3((x, sens*y, math.sqrt((R+e)**2-x*x-y*y)-ZC))))
    W = nu+1; N0 = W*(nv+1); F = []
    for j in range(nv):
        for i in range(nu):
            k = j*W+i; q = [k, k+1, k+W+1, k+W]; F.append(q if sens > 0 else q[::-1]); q = [N0+k, N0+k+W, N0+k+W+1, N0+k+1]; F.append(q if sens > 0 else q[::-1])
    bord = [i for i in range(W)]+[j*W+nu for j in range(1, nv+1)]+[nv*W+i for i in range(nu-1, -1, -1)]+[j*W for j in range(nv-1, 0, -1)]
    for k, m in zip(bord, bord[1:]+bord[:1]): q = [m, k, N0+k, N0+m]; F.append(q if sens > 0 else q[::-1])
    return maillage(nom, Q, F, mat, lisse=40.)
def arcade(nom, M, r, a0, a1, mat):
    """arcade sourcilière : un secteur de collerette qui abrite la paupière relevée"""
    prof = [(1.07, 3.3), (1.13, 4.9), (1.28, 5.3), (1.46, 3.4), (1.56, -4.5), (1.36, -4.5), (1.24, 2.6)]
    nu = 14; Q = []; m = len(prof)
    for i in range(nu+1):
        t = rad(a0+(a1-a0)*i/nu); fin = .55+.45*math.sin(math.pi*i/nu)**.5
        for rr, z in prof: q = r*(1.1+(rr-1.1)*fin); Q.append(tuple(M@V3((q*math.cos(t), q*math.sin(t), z if z < 3.5 else 3.3+(z-3.3)*fin))))
    F = [[i*m+j, (i+1)*m+j, (i+1)*m+(j+1) % m, i*m+(j+1) % m] for i in range(nu) for j in range(m)]+[list(range(m-1, -1, -1))[::1], [nu*m+j for j in range(m)]]
    return maillage(nom, Q, F, mat, lisse=40.)
for i, (th, ph, r) in enumerate(OEIL):
    p = S(th, ph); n = (Sn(th, ph)*.55+V((math.sin(rad(th))*.2, -1, 0))*.45).normalized(); F = repere(p, n); X = F.to_3x3()@UX
    haut = (UZ-n*n.z).normalized(); cote = haut.cross(n).normalized()
    with pris(tete):
        tour('Gaine_oeil', [(r*.98,-3.4), (r*1.1,-1.0), (r*1.22,.3), (r*1.22,1.1), (r*1.12,1.5)], F, 'bronze', 30)
        tour('Cerclage_oeil', [(r*1.14,1.2), (r*1.16,2.6), (r*1.06,3.6), (r*.86,3.7), (r*.82,2.8), (r*.82,.6)], F, 'laiton' if i == 0 else 'laiton_mat', 30)
        couronne_vis(F, r*.99, 9 if i == 0 else 8, .6, 3.62, 'acier', a0=.3+i)
        tour('Fond_oeil', [(r*1.02,-1.0), (r*.6,-1.4)], F, 'trou', 22); tour('Couronne_ambre', [(r*1.0,.0), (r*.72,.5), (r*.44,.2)], F, 'verre_ambre', 26)
        tour('Reflecteur', [(r*1.0,.4), (r*.55,-.7), (r*.2,-1.1)], F, 'laiton_mat', 20)
        lampe(p+n*7, 11, (1.,.56,.16), 2.6, d=n, angle=80, groupe='logis')
    ir = pivot(f'iris{i}', p+n*.6, tete); iris.append(ir)
    with pris(ir):
        tour('Iris', [(r*.46,0), (r*.46,.5), (r*.34,.9), (r*.27,.6)], F, 'fer_noir', 20)
        tour('Lueur_oeil', [(r*.37,.5), (r*.2,1.3), (0,1.5)], F, 'lueur', 16); tour('Pupille', [(r*.1,1.3), (r*.08,1.7), (0,1.75)], F, 'fer_noir', 10)
        for k in range(6): a = k*math.pi/3+i*.4; tige(F@V((r*.46*math.cos(a), r*.46*math.sin(a), .3)), F@V((r*1.05*math.cos(a), r*1.05*math.sin(a), .1)), .25, 'acier', 4)
    with pris(tete): tour('Hublot_ambre', [(r*.84,2.7), (r*.6,3.7), (r*.3,4.2), (1e-3,4.35)], F, 'verre', 26); tour('Jonc_verre', [(r*.56,3.8), (r*.6,4.15), (r*.64,3.65)], F, 'bronze', 24)
    with pris(tete):
        for k in range(3): a = rad(90+120*k+i*40); tige(F@V((r*.58*math.cos(a), r*.58*math.sin(a), 3.95)), F@V((r*.86*math.cos(a), r*.86*math.sin(a), 3.0)), .3, 'bronze', 4)
    # paupières et arcade
    M = Matrix.Identity(4)
    for k_, col in enumerate((cote, haut, n)): M.col[k_][:3] = col
    M.col[3][:3] = p
    C0 = p-n*ZC; a = r*.93
    v_ = pivot(f'volet{i}', C0, tete, cote); volets.append(v_)
    w_ = pivot(f'paupiere_basse{i}', C0, tete, cote); bas_p.append(w_)
    with pris(v_):
        paupiere('Paupiere_haute', M, a, RP, 1, 'laiton_mat' if i == 0 else 'tole')
        tuyau('Levre_haute', [M@V((a*t, 0, math.sqrt(RP**2-(a*t)**2)-ZC)) for t in np.linspace(-1, 1, 11)], .55, 'bronze', lisse=False, n=6)
        for t in (-.5, 0, .5): boulon(M@V((a*t, r*.2, math.sqrt(RP**2-(a*t)**2-(r*.2)**2)-ZC+.1)), n, .42)
    with pris(w_):
        paupiere('Paupiere_basse', M, a, RP-.45, -1, 'laiton_mat' if i == 0 else 'tole')
        tuyau('Levre_basse', [M@V((a*t, -.1, math.sqrt((RP-.45)**2-(a*t)**2)-ZC)) for t in np.linspace(-1, 1, 11)], .4, 'fer_noir', lisse=False, n=6)
    with pris(tete):
        arcade('Arcade', M, r, 24+(16 if i == 0 else -16), 156+(16 if i == 0 else -16), 'bronze' if i == 0 else 'laiton')
        for t in (62, 90, 118): t = rad(t+(16 if i == 0 else -16)); boulon(M@V((r*1.29*math.cos(t), r*1.29*math.sin(t), 5.2)), n, .55, 'acier')
        for s_ in (-1, 1): disque('Pivot_paupiere', M@V((s_*r*1.13, 0, 3.0)), n, [(1.7,-.6), (1.7,.6), (.8,1.3), (0,1.3)], 'fer_noir', 8); boulon(M@V((s_*r*1.13, 0, 4.4)), n, .6, 'laiton', 'fendue')
with pris(tete):
    # -------- l'anche : grille et clapet
    p = S(0, -33); n = V((0, -1, -.35)).normalized(); Mb = base3(p+n*.4, UX, -n)
    plaque('Embrasure', [rectangle(17, 8.6, 3.2), rectangle(13, 5.2, 1.6)], 1.6, base3(p+n*.6, UX, (0,.35,1)) if False else repere(p+n*.6, n)@Matrix.Rotation(0, 4, 'Z'), 'bronze', .4)
    Fm = repere(p+n*.6, n); ux = Fm.to_3x3()@UX
    if abs(ux.x) < .9: Fm = Fm@Matrix.Rotation(math.pi/2, 4, 'Z')
    for o in list(bpy.context.scene.objects):
        if o.name.startswith('Embrasure'): o.matrix_world = Fm
    tour_ = plaque('Fond_anche', [rectangle(14, 6, 2)], .4, Fm@T((0,0,-.9)), 'trou', 0)
    for x in (-4.4, -2.2, 0, 2.2, 4.4): tige(Fm@V((x,-2.9,0)), Fm@V((x,2.9,0)), .42, 'laiton')
    for x, y in ((-7.4,-2.6), (7.4,-2.6), (-7.4,2.6), (7.4,2.6)): boulon(Fm@V((x,y,.8)), n, .5, 'laiton', 'fendue')
up = Fm.to_3x3()@UY
if up.z < 0: up = -up
CL = p+n*1.8-up*3.9
clapet = pivot('clapet', CL, tete, UX)
with pris(clapet):
    axe_(CL, UX, .55, 14.6)
    boite('Clapet_anche', (0,0,0), (11.6, 2.4, .9), 'laiton_mat', .3, base3(CL+up*1.3+n*.4, UX, n))
    boite('Levre_clapet', (0,0,0), (12.4, .8, 1.4), 'fer_noir', .25, base3(CL+up*2.5+n*.5, UX, n))
with pris(tete):
    for x in (-7.2, 7.2): boite('Oeil_clapet', (CL.x+x, CL.y+.6, CL.z), (1.2, 2.4, 1.8), 'bronze', .3)
    # -------- front : plaque refrappée
    nf = Sn(0, 22); pf = S(0, 22)+nf*1.0; up_f = (UZ-nf*nf.z).normalized(); Ff = base3(pf, UX, up_f)
    boite('Plaque_front', (0,0,0), (19, 1.0, 9), 'fer_blanc', .35, Ff)
    Tx = lambda dz, dx=0: base3(pf+nf*.55+up_f*dz+V((dx,0,0)), UX, nf)@Matrix.Identity(4)
    def Mt(dz, dx=0.):
        M = Matrix.Identity(4)
        for k_, col in enumerate((UX, up_f, nf)): M.col[k_][:3] = col
        M.col[3][:3] = pf+nf*.54+up_f*dz+V((dx,0,0)); return M
    texte('VII 2231', Mt(2.6), 2.3); tige(Mt(2.3, -5.6)@V((0,0,.05)), Mt(3.0, 5.6)@V((0,0,.05)), .17, 'encre', 4); tige(Mt(3.2, -5.2)@V((0,0,.05)), Mt(2.0, 5.3)@V((0,0,.05)), .14, 'encre', 4)
    texte('IX 0718', Mt(-.6), 3.0); texte('GAINE 4', Mt(-3.3), 1.6)
    for dx in (-8.4, 8.4):
        for dz in (-3.4, 3.4): boulon(Mt(dz, dx)@V((0,0,0)), nf, .55, 'acier' if dx < 0 else 'bronze')
    # rayures et coups : traits clairs en écorchure
    for th, ph, l, a in ((-40, 14, 9, .5), (-36, 11, 7, .5), (41, -20, 6, -.9), (-62, 45, 11, .15), (30, 52, 8, -.4), (146, 20, 9, 1.0), (-12, 46, 5, 1.2), (60, -30, 7, .3)):
        d = math.degrees(l/33)
        tuyau('Rayure', [S(th+d*math.cos(a)*(k/4-.5), ph+d*math.sin(a)*(k/4-.5), 1.0)+Sn(th, ph)*.66 for k in range(5)], .12, 'acier_poli', lisse=False, rayons=[.3, .9, 1.2, .8, .2], n=4)
    # -------- couronne : neuf échappements, bouchon de remplissage
    top = S(0, 90)
    anneau('Embase_couronne', top+V((0,1,-.3)), UZ, 9.5, 14.0, 1.8, 'bronze', 28)
    disque('Bouchon_eau', top+V((0,1,0)), UZ, [(5.8,-.4), (5.8,2.2), (4.6,3.0), (2.4,3.2), (2.4,4.0), (0,4.0)], 'laiton', 18)
    boite('Aile_bouchon', (top.x, top.y+1, top.z+4.4), (7.4, 1.1, 1.1), 'fer_noir', .3)
    BEC = []
    for k in range(9):
        a = 2*math.pi*k/9+.2; c = top+V((11.6*math.cos(a), 1+11.6*math.sin(a), -.6)); d = V((.22*math.cos(a), .22*math.sin(a), 1)).normalized(); h = 4.2 if k != 4 else 3.0
        disque('Echappement', c, d, [(1.5,0), (1.5,h*.55), (1.05,h*.65), (1.05,h), (1.55,h+.5), (1.55,h+1.2), (.8,h+1.3), (.7,h*.8)], 'laiton' if k % 3 else 'cuivre', 9)
        disque('Trou_ech', c+d*(h+.4), d, [(.82,0), (0,0)], 'trou', 8); BEC.append((c+d*(h+1.4), d))
    for k in (0, 3, 7): vapeur(BEC[k][0], BEC[k][1], .35, .03, .45, 'vapeur', rythme=(.8, .55, 1.1)[k % 3], parent=tete)
    # -------- tempe gauche : train d'engrenages derrière une lunette
    th, ph, r = FEN; c = S(th, ph); n = V((1, c.y*0, 0)); cy, cz = c.y, c.z; xs = c.x
    disque('Platine_train', (xs-4.6, cy, cz), UX, [(r+1.4,0), (r+1.4,1.0), (0,1.0)], 'fonte', 28)
    tour('Puits_train', [(r+.9,-4.6), (r+.9,.2)], repere((xs,cy,cz), UX), 'fer_noir', 28)
    anneau('Lunette_train', (xs+.5,cy,cz), UX, r-.1, r+2.0, 2.0, 'laiton', 32); couronne_vis(repere((xs+1.5,cy,cz), UX), r+1.0, 10, .65, 0, 'acier')
    Mg = base3((xs-3.0, cy-4.2, cz+3.6), UY, UX)
axes, w = train('Temporal', Mg, [(.4, 14, 36, rad(-33)), (.2, 14, 48, rad(-153)), (.2, 14, 40, rad(150))], .4, ('laiton', 'acier', 'cuivre'), 1.0)
objs_tr = [o for o in bpy.context.scene.objects if o.parent is None and o.name.startswith(('Temporal', 'Arbre'))]
attacher(objs_tr, tete)
for o in bpy.context.scene.objects:
    if o.name.startswith('Temporal') and o.parent is not None and o.parent.name.endswith('_axe') and o.parent.parent is None: attacher(o.parent, tete)
with pris(tete):
    for a in axes: pa = a.translation; disque('Palier_train', (xs-3.6, pa.y, pa.z), UX, [(1.6,0), (1.6,1.0), (.8,1.6), (0,1.6)], 'bronze', 10)
    # pont du train, au premier plan
    ya, za = axes[0].translation.y, axes[0].translation.z
    pa0, pa1, pa2 = [a.translation for a in axes[:3]]
    tuyau('Pont_train', [V((xs+1.2, cy-(r+.6)*.78, cz+(r+.6)*.62)), V((xs+3.0, pa0.y, pa0.z)), V((xs+3.0, pa1.y, pa1.z)), V((xs+1.2, cy+(r+.6)*.8, cz-(r+.6)*.6))], .75, 'fer_noir', lisse=False, n=6)
    for pa in (pa0, pa1): tige((xs-3, pa.y, pa.z), (xs+3.4, pa.y, pa.z), .55, 'acier_poli'); boulon((xs+3.7, pa.y, pa.z), UX, .9, 'laiton')
    lampe((xs+5, cy, cz+6), 6, (1.,.66,.3), 1.2, groupe='logis')
    graisseur(S(88, 27)+Sn(88, 27)*.6, Sn(88, 27), .9)
    # -------- tempe droite : niveau d'eau de tête et sa vanne
    pn_ = [S(-86, a, 1.0)+Sn(-86, a)*2.6 for a in (-18, 0, 18)]
    tuyau('Reglette_niveau', [S(-82.5, a, 1.0)+Sn(-82.5, a)*1.0 for a in (-19, -9, 0, 9, 19)], 2.3, 'porcelaine', lisse=False, n=8)
    for k, a in enumerate(range(-15, 16, 5)): q = S(-82.5, a, 1.0)+Sn(-82.5, a)*3.3; t_ = (S(-70, a)-S(-90, a)).normalized(); tige(q-t_*(1.9 if k % 3 == 0 else 1.0), q+t_*(1.9 if k % 3 == 0 else 1.0), .28, 'encre', 4)
    pn_ = [S(-89, a, 1.0)+Sn(-89, a)*2.8 for a in (-18, 0, 18)]
    tuyau('Niveau_verre', [pn_[0], pn_[1], pn_[2]], 1.5, 'verre', lisse=True, n=8, bouts=False)
    tuyau('Niveau_eau', [pn_[0], pn_[1], pn_[1].lerp(pn_[2], .25)], 1.62, 'verre_ambre', lisse=True, n=6)
    for a, pp in ((-18, pn_[0]), (18, pn_[2])):
        tige(S(-89, a, .98), pp, 1.3, 'laiton'); disque('Raccord_niveau', pp, (pp-pn_[1]).normalized(), [(1.7,-.8), (1.7,1.2), (.9,1.8), (0,1.8)], 'laiton', 10)
    for d in (-1, 1): tuyau('Garde_niveau', [S(-86+4*d, a, 1.0)+Sn(-86, a)*(3.0 if abs(a) < 20 else .3) for a in (-22, -12, 0, 12, 22)], .3, 'fer_noir', n=5)
    volant(pn_[0]+V((-.5,-.2,-3.4)), Sn(-86,-20), 1.8, 'peinture_rouge', 4, tige=1.6)
    vapeur(pn_[0]+V((-.6,0,-2.6)), (0,0,-1), .25, .02, .3, 'goutte', rythme=.45, parent=tete)
    nc = Sn(-58, 30); pc = S(-58, 30)
    tige(pc-nc*1.0, pc+nc*2.6, 2.0, 'laiton_mat'); cadran(repere(pc+nc*2.4, nc), 6.2, 80, 60, 43, 16, animer=(.05, .7)); couronne_vis(repere(pc+nc*2.5, nc), 7.2, 4, .7, 0, 'acier', a0=.8)
    anneau('Flasque_cadran', pc+nc*2.0, nc, 1.5, 8.4, 1.2, 'fer_noir', 24)
    # conduite d'eau de la calotte à la nuque
    conduite([S(-112, 52, .99), S(-112, 46, 1.09), S(-116, 8, 1.1), S(-150, -30, 1.09), S(-160, -44, 1.0), V((-4, 7, 116))], .85, 'cuivre')
    for a, b in ((-113, 30), (-132, -12)): tige(S(a, b, .98), S(a, b, 1.085), .55, 'fer_noir'); collier(S(a, b, 1.085), V((0,.25,1)), .95)
    # seconde pièce rapportée sur la calotte, boulons dépareillés
    nr = Sn(48, 56); pr = S(48, 56)+nr*.75; Fr = base3(pr, V((-nr.y, nr.x, 0)), (UZ-nr*nr.z).normalized())
    boite('Piece_calotte', (0,0,0), (13, .8, 10), 'laiton', .25, Fr)
    for x, z, m in ((-5,-3.6,'acier'), (5,-3.6,'laiton'), (-5,3.6,'bronze'), (4.6,3.4,'acier'), (0,-3.8,'cuivre')): boulon(Fr@V((x,-.5,z)), nr, .7, m, 'carree' if x else 'fendue')
    # -------- hublot des cames : un arbre, des disques taillés et des disques vierges
    th, ph, r = HUB; c = S(th, ph); n = Sn(th, ph); n = V((n.x, n.y, 0)).normalized(); F = repere(c, n); u_ = V((-n.y, n.x, 0))
    anneau('Lunette_cames', c+n*.7, n, r-.3, r+1.7, 1.9, 'laiton', 28); couronne_vis(repere(c+n*1.7, n), r+.8, 8, .6, 0, 'acier', a0=.4)
    tour('Puits_cames', [(r+.5,-6.6), (r+.5,.2)], F, 'fer_noir', 24); disque('Fond_cames', c-n*6.6, n, [(r+.6,0), (0,0)], 'fonte', 20)
    tour('Verre_cames', [(r-.2,1.0), (r*.6,2.0), (1e-3,2.4)], F, 'verre', 22)
    lampe(c+n*1.5+UZ*5, 8, (1.,.6,.24), 1.4, groupe='logis')
P2 = lambda du, dz, d: c-n*d+u_*du+UZ*dz
for k, (du, dz, d, rr, lobes, mat, v) in enumerate(((-3.6, 3.4, 3.2, 5.0, 3, 'acier', .14), (4.4, 1.0, 4.4, 4.8, 0, 'laiton', -.14), (-1.0, -4.8, 2.0, 4.0, 2, 'acier', .2))):
    ray = lambda a: rr if not lobes else rr*(.68+.32*max(0, math.cos(a*lobes))**.6)
    cont = [(ray(a)*math.cos(a), ray(a)*math.sin(a)) for a in np.linspace(0, 2*np.pi, 24, endpoint=False)]
    trous_ = [cercle(rr*.42*math.cos(a), rr*.42*math.sin(a), rr*.13, 7) for a in np.arange(3)*2*np.pi/3+.5]
    with pris(tete):
        o = plaque('Came', [cont]+trous_, .9, repere(P2(du, dz, d), n), mat, 0); r_ = rotor(o, v, parent=tete)
        tige(P2(du, dz, 6.6), P2(du, dz, d-1.2), .75, 'acier_poli', 8); disque('Moyeu_came', P2(du, dz, d-.35), n, [(1.3,0), (1.3,.6), (0,1.0)], 'bronze', 10)
        piv = P2(du+rr+2.2, dz+2.4, d); bout = P2(du+rr*.55, dz+rr*.82, d)
        tige(P2(du+rr+2.2, dz+2.4, 6.6), piv, .55, 'fer_noir'); tige(piv, bout, .42, 'laiton'); disque('Linguet', bout, n, [(0,-.6), (.9,-.6), (.9,.6), (0,.6)], 'bronze', 8); disque('Axe_linguet', piv, n, [(0,-.6), (1.0,-.6), (1.0,.8), (0,.8)], 'laiton', 8)

# -------- col de tête : étrier, moteur et fléau (tout cela hoche avec la tête)
with pris(tete):
    anneau('Collerette', (0,-2.6,120.2), UZ, 8.0, 15.4, 2.6, 'bronze', 30); couronne_vis(T((0,-2.6,121.5)), 13.8, 10, .7)
    for s in (-1, 1):
        plaque('Joue_nuque', [capsule(11.5, 3.0, 2.0), cercle(0, 0, 1.2, 8)], 1.4, base3((s*7.6, 1, 116), (0,-.15,1), (s,0,0)), 'fer_noir', .3)
    # fléau : deux lames graduées jusqu'au plomb
    for s in (-1, 1):
        plaque('Lame_fleau', [[(0,-2.6), (42,-1.5), (45,0), (42,1.7), (6,3.2), (0,2.6)], cercle(8, 0, 1.1, 8), cercle(15, .1, 1.0, 8)], 1.0, base3((s*3.6, 1, 116), (0, 42, -3), (s,0,0))@Matrix.Identity(4), 'laiton' if s > 0 else 'fer_noir', .2)
    for k in range(9):
        y = 22+2.3*k; z = 116-3*(y-1)/42
        boite('Cran_fleau', (0, y, z+1.9), (8.6, .7, 1.3 if k % 4 else 2.2), 'acier', .15)
    for y in (13, 30): axe_((0, y, 116-3*(y-1)/42), UX, .8, 9.4); boulon((4.8, y, 116-3*(y-1)/42), UX, .9, 'laiton'); boulon((-4.8, y, 116-3*(y-1)/42), -UX, .9)
    # vis de réglage et curseur
    tige((0,14,117.6), (0,47,115.2), .65, 'acier_poli', 8)
    disque('Molette_reglage', (0,47.6,115.1), UY, [(0,-1), (2.6,-1), (2.6,1), (1,1.3), (0,1.3)], 'laiton', 16)
    boite('Curseur', (0,35.5,114.6), (9.8,4.2,6.2), 'bronze', .6); vis((0,35.5,117.8), UZ, .9)
# -------- le plomb : tige, chape, cinq galettes dépareillées
with pris(poids):
    axe_((0,43,113), UX, 1.0, 10.6)
    for s in (-1, 1): tige((s*2.4,43,113), (s*1.2,43,101), .65, 'fer_noir')
    tige((0,43,103), (0,43,70), .9, 'acier_poli', 8)
    tuyau('Anse_plomb', [(-1.2,43,101), (0,43,99.6), (1.2,43,101)], .7, 'fer_noir', n=6)
    ressort((0,43,95.5), (0,43,100), 1.8, .35, 3, 'acier')
    disque('Saumon_plomb', (0,43,0), UZ, [(0,72), (4.4,72), (5.2,73.2), (7.0,74), (8.3,77.5), (8.6,80), (8.0,83.5), (6.4,87), (4.6,88), (4.4,89.6), (0,89.6)], 'zinc', 20)
    for z, w in ((76.0, 7.85), (84.0, 7.85)):
        anneau('Feuillard', (0,43,z), UZ, w-.5, w+.55, 1.3, 'fer_noir', 20)
        for x, y in ((0,-1), (0,1), (-1,0), (1,0)): boulon((x*(w+.5), 43+y*(w+.5), z), (x, y, 0), .8, 'laiton')
    disque('Galette_appoint', (0,43,89.4), UZ, [(1.0,0), (4.6,0), (5.0,.4), (5.0,2.2), (4.6,2.6), (1.0,2.6)], 'fonte', 16)
    disque('Galette_appoint', (.6,43,92.1), UZ, [(1.0,-.2), (3.6,-.2), (3.9,.2), (3.9,1.6), (3.6,1.9), (1.0,1.9)], 'zinc', 14)
    disque('Ecrou_plomb', (0,43,93.8), UZ, [(2.0,0), (2.0,1.6), (0,1.6)], 'laiton', 6)
    disque('Butee_plomb', (0,43,69.6), UZ, [(0,0), (2.0,0), (2.0,2.6), (0,2.6)], 'bronze', 10)
    boite('Plaque_plomb', (0,43+8.5,80), (8.6,.8,4.2), 'laiton_mat', .2)
    texte('3,3 KG', T((0,43+8.95,80))@Matrix.Rotation(math.pi, 4, 'Z')@Matrix.Rotation(math.pi/2, 4, 'X'), 2.2)

# ================================= COU
with pris(cou):
    disque('Fut_cou', (0,1,103), UZ, [(0,0), (4.4,0), (4.4,4), (2.8,5.2), (2.8,13), (0,13)], 'acier', 14)
    for z in (109, 111.2, 113.4): anneau('Soufflet_cou', (0,1,z), UZ, 2.6, 5.0 if z != 111.2 else 5.6, 1.1, 'fer_noir', 16)
    for s in (-1, 1): boite('Fourche_cou', (s*6.0,1,113), (1.8,4.4,8), 'fonte', .5); tige((s*2,1,108.5), (s*6,1,110), 1.1, 'fonte')
    axe_((0,1,116), UX, 1.2, 18, n=10)
    for s in (-1, 1): boulon((s*9.3,1,116), UX*s, 1.3, 'laiton')
for s in (-1, 1):
    with pris(tors): boite('Patte_amortisseur', (s*8, 10, 103.4), (2.2,3,2.6), 'fer_noir', .3)
    with pris(tete): boite('Patte_amortisseur_h', (s*7.6, 10, 117.6), (2.2,2.6,2.6), 'fer_noir', .3)
    verin((s*8.4,10.6,103.6), (s*8.4,10.4,118), 2.8, 1.2, .45, 'laiton_mat', prises=False, pivots=(tors, tete))

# ================================= BASSIN ET JAMBES
H = [V((s*9.5, 2, 61)) for s in (-1, 1)]; K = [V((-10.6, -2.0, 35)), V((10.6, -2.0, 35))]; Aj = [V((-11.4, 2, 9)), V((11.4, 2, 9))]
with pris(bas):
    disque('Bol_bassin', (0,2,60), UZ, [(0,-3), (5,-3), (7.6,-.5), (8.4,3), (8.4,5), (6,5.6), (0,5.6)], 'fonte', 20)
    anneau('Frette_bassin', (0,2,64), UZ, 8.0, 9.2, 1.4, 'laiton', 24); couronne_vis(T((0,2,65.6)), 7.4, 8, .55)
    axe_((0,2,61), UX, 1.5, 24, n=10)
    disque('Pompe_huile', (0,-6.4,61.5), -UY, [(0,-1), (3.6,-1), (3.6,1.6), (2.6,2.2), (1.2,2.4), (1.2,3.2), (0,3.2)], 'bronze', 16); couronne_vis(repere((0,-8.2,61.5), -UY), 2.6, 6, .35)
    disque('Fut_taille', (0,2,65), UZ, [(0,0), (3.6,0), (3.6,8), (0,8)], 'acier_poli', 12)
    for s in (-1, 1): flexible([(s*1.8,-6.8,59.4), (s*5,-9,56), (s*9,-4,54), (s*10.4,-1.4,50)], .65, 'fer_noir')
JAM = []
for i, s in enumerate((-1, 1)):
    Hh, Kk, Ak = H[i], K[i], Aj[i]
    cu = pivot(f'cuisse{i}', Hh, bas, UX); ti = pivot(f'tibia{i}', Kk, cu, UX); pi_ = pivot(f'pied{i}', Ak, None, UX); JAM.append((cu, ti, pi_, Hh, Kk, Ak))
    d1 = (Kk-Hh).normalized(); d2 = (Ak-Kk).normalized()
    with pris(cu):
        artic(Hh, UX, 3.2, 5.0)
        for e in (-1, 1): longeron(Hh, Kk, UX, 2.9, 2.5, .9, e*2.0, 'laiton' if (e == s) else 'fer_noir', 2)
        boite('Entretoise_cuisse', (0,0,0), (3.4,2.0,2.4), 'fer_noir', .3, base3(Hh.lerp(Kk,.55), UX, -d1))
        tige(Hh.lerp(Kk,.2)+V((0,0,0)), Hh.lerp(Kk,.2)+V((0,5.4,.6)), .7, 'fer_noir')
        artic(Kk, UX, 3.0, 6.4, 'bronze' if i else 'laiton_mat')
    with pris(ti):
        disque('Fut_tibia', Kk, d2, [(0,2), (2.2,2), (2.2,8), (1.7,9), (1.7,21), (2.4,22), (2.4,24.6), (0,24.6)], 'acier' if i else 'fonte', 12)
        plaque('Greve', [[(-3.4,-3.4), (-3.0,-17), (-1.4,-20), (1.4,-20), (3.0,-17), (3.4,-3.4)], cercle(0, -7, 1.0, 8)], .7, base3(Kk+V((0,-3.2,0)), UX, V((0,d2.z,-d2.y)))@Matrix.Identity(4), 'peinture_verte' if i == 0 else 'tole', .25)
        Mg_ = bpy.context.scene.objects
        for t in (5.5, 17.5):
            anneau('Collier_greve', Kk+d2*t, d2, 2.0, 2.9, 1.4, 'laiton_mat', 12)
            tige(Kk+d2*t+V((0,-2.4,0)), Kk+d2*t+V((0,-3.4,0)), .8, 'fer_noir')
        for t in (6, 11, 16):
            for e in (-1, 1): boulon(Kk+d2*t+V((e*2.4,-3.6,0)), -UY, .38, 'laiton')
        if i == 1:      # rallonge de tibia : manchon clair à deux brides
            anneau('Rallonge', Kk+d2*22, d2, 1.8, 3.1, 4.6, 'acier_poli', 14)
            for t in (19.6, 24.4): anneau('Bride_rallonge', Kk+d2*t, d2, 2.6, 4.0, .9, 'acier_poli', 14); couronne_vis(repere(Kk+d2*(t+(-.5 if t < 22 else .5)), d2*(-1 if t < 22 else 1)), 3.4, 4, .42)
        for e in (-1, 1): plaque('Chape_cheville', [capsule(4.4, 1.6, 2.0), cercle(4.4, 0, .7, 8)], .9, base3(Ak-d2*4.4+V((e*2.5,0,0)), d2, (e,0,0)), 'fer_noir', .2)
        artic(Ak, UX, 1.9, 6.6)
    with pris(cu): boite('Patte_vh', tuple(Hh+V((0,5.6,.4))), (2.2,2.4,2.4), 'fer_noir', .3)
    with pris(ti): tige(Kk+d2*9, Kk+d2*9+V((0,5.2,0)), .7, 'fer_noir')
    verin(Hh+V((0,6,0)), Kk+d2*9+V((0,5,0)), 3.0, 1.3, .42, 'fer_noir', prises=False, pivots=(cu, ti))
    with pris(pi_):
        Fx, Fy = Ak.x, Ak.y
        plaque('Semelle', [[(-4.6,-9), (-3,-11), (3,-11), (4.6,-9), (4.2,3), (3,5.6), (-3,5.6), (-4.2,3)]], 2.0, T((Fx, Fy, 1.0)), 'fer_noir', .5)
        plaque('Dessus_pied', [[(-3.8,-8), (-2.4,-9.6), (2.4,-9.6), (3.8,-8), (3.4,2.4), (-3.4,2.4)]], 1.4, T((Fx, Fy, 2.6)), 'laiton_mat' if i == 0 else 'tole', .4)
        disque('Bout_pied', (Fx, Fy-6.4, 2.8), UZ, [(3.4,0), (3.0,1.2), (1.8,2.0), (0,2.3)], 'laiton' if i == 0 else 'acier', 14)
        for e in (-1, 1): boite('Montant_pied', (Fx+e*2.5, Fy, 5.8), (1.0,3.6,6.4), 'fer_noir', .25)
        for x, y in ((-3,-3), (3,-3), (-2.8,1), (2.8,1)): boulon((Fx+x, Fy+y, 3.4), UZ, .5, 'bronze')
        tige((Fx, Fy+4, 3.0), (Fx, Fy+1, 8.6), .55, 'acier'); ressort((Fx, Fy+4, 3.2), (Fx, Fy+1.4, 8), 1.1, .25, 5)
# régulateur à boules au genou gauche, mené par l'articulation (le droit a perdu le sien : deux trous)
cu, ti, pi_, Hh, Kk, Ak = JAM[1]; RG = Kk+V((5.4, 0, 1.4))
with pris(ti):
    disque('Carter_regul', Kk+V((3.4,0,0)), UX, [(0,0), (2.6,0), (2.6,1.2), (1,1.8), (0,1.8)], 'laiton', 14)
    tige(Kk+V((4.6,0,0)), RG+V((0,0,6.4)), .4, 'acier_poli'); tige(Kk+V((4.0,0,0)), RG, .8, 'bronze')
    tour('Cloche_regul', [(3.3,.2), (3.6,.5), (3.6,2.4), (3.2,2.6)], T(RG), 'laiton', 16)
rg = pivot('regulateur', RG+V((0,0,3.6)), ti, UZ)
o = disque('Tete_regul', RG+V((0,0,3.6)), UZ, [(0,-1), (.9,-1), (.9,1), (0,1)], 'acier', 8); r_ = rotor(o, 2.2, parent=rg)
for e in (-1, 1):
    for ob in (tige(RG+V((0,0,4.4)), RG+V((e*2.6,0,2.8)), .25, 'acier', 4), disque('Boule', RG+V((e*2.8,0,2.6)), UZ, [(0,-.9), (.75,-.55), (.9,0), (.75,.55), (0,.9)], 'acier_poli', 8)): attacher(ob, r_)

# ================================= TORSE : baril tôlé, tambours de compte
TZ0, TZ1 = 72., 104.
def baril(u, v):
    th = 2*np.pi*u; z = TZ0+(TZ1-TZ0)*v; k = .8+.2*np.sin(np.pi*np.clip(v*.82+.06, 0, 1))-.28*np.maximum(0, v-.86)/.14
    return np.stack([15.5*k*np.sin(th), 2-12.0*k*np.cos(th), z], 1)
Pt, Nt, Tt = surface(baril, 72, 42)
qx, qy, qz = Pt[:,0], Pt[:,1], Pt[:,2]; dosf = np.where(qy > 6, np.hypot(qx*1.0, qz-90)-8.6, 1e3); flanc = np.where(np.abs(qx) > 9, np.maximum(np.abs(qz-84)-7, np.abs(qy-2)-3.4), 1e3)
ft = np.minimum(np.minimum(qz-TZ0-.3, TZ1-qz-.3), np.minimum(dosf, flanc))
with pris(tors):
    tole('Baril_avant', Pt, Nt, Tt, np.minimum(ft, np.minimum(1.5-qy, qz-79.5)-.25), 'peinture_verte', base=0, ep=.6, r=.45, riv=(1.2, 3.8, .45), graine=5, bosse=.15, rmat='laiton_mat')
    tole('Baril_bas', Pt, Nt, Tt, np.minimum(ft, np.minimum(1.5-qy, 79.5-qz)-.25), 'tole', base=0, ep=.6, r=.45, riv=(1.0, 3.2, .45), graine=15, bosse=.15, rmat='acier')
    tole('Baril_dos', Pt, Nt, Tt, np.minimum(ft, qy-1.5-.25), 'peinture_verte', base=0, ep=.6, r=.45, riv=(1.2, 4.0, .45), graine=25, bosse=.2, rmat='bronze')
    disque('Plancher_torse', (0,2,73), UZ, [(0,-1.6), (11.4,-1.6), (12.4,0), (11,1), (0,1)], 'fonte', 24)
    disque('Couvercle_torse', (0,2,103.4), UZ, [(0,-.8), (11.4,-.8), (11.6,.4), (9,1.2), (0,1.2)], 'laiton_mat', 24); couronne_vis(T((0,2,104.4)), 9.4, 8, .6)
    for z in (73.4, 102.6):
        k = .84 if z < 80 else .75
        tuyau('Jonc_torse', [V((15.8*k*math.sin(a), 2-12.3*k*math.cos(a), z)) for a in np.linspace(0, 2*math.pi, 33)], .8, 'bronze', lisse=False, n=6, bouts=False)
    # dedans : arbre du multiplicateur vu par le dos et les flancs
    Md = base3((-2.8, 8.6, 90), UX, UY)
train('Multiplicateur', Md, [(.2, 14, 40, rad(12))], .9, ('laiton','cuivre'), .9)
for o in list(bpy.context.scene.objects):
    if o.name.startswith(('Multiplicateur', 'Arbre')) and o.parent is None and abs(o.matrix_world.translation.y-8.6) < 4 and o.matrix_world.translation.z < 100 and o.type != 'EMPTY': attacher(o, tors)
    if o.type == 'EMPTY' and o.name.startswith('Multiplicateur') and o.parent is None: attacher(o, tors)
with pris(tors):
    boite('Platine_multi', (1,7.2,90), (17,1.2,12), 'fonte', .3)
    for x in (-5, 6): tige((x,7.2,85), (x,7.2,72.6), .9, 'fer_noir')
    for x in (-2.8, 2.6): tige((x,7,90+(0 if x < 0 else 1.2)), (x,11.6,90+(0 if x < 0 else 1.2)), .6, 'bronze')
    anneau('Hublot_dos', (0,13.6,90), UY, 8.2, 9.8, 1.6, 'laiton', 28); couronne_vis(repere((0,14.5,90), UY), 9.0, 8, .55)
    tige((-9.4,13.6,90), (9.4,13.6,90), .6, 'fer_noir'); boulon((0,14.3,90), UY, .9, 'laiton')
    for s in (-1, 1):
        boite('Cadre_flanc', (s*14.0, 2, 92.2), (1.6,8.4,1.4), 'laiton_mat', .3); boite('Cadre_flanc', (s*14.0, 2, 75.8+0), (1.6,8.4,1.4), 'laiton_mat', .3)
        for y in (-.4, 2, 4.4): tige((s*13.8,y,76), (s*14.2,y,92), .4, 'fer_noir', 5)

# ---- compteur ventral : quatre tambours de porcelaine, molette, hotte
DZ, DY, DR = 86.5, -16.6, 5.4
XD = (-8.1, -2.7, 2.7, 8.1)
tambours = [pivot(f'tambour{k}', (x, DY, DZ), tors, UX) for k, x in enumerate(XD)]
for k, x in enumerate(XD):
    with pris(tambours[k]):
        disque('Tambour', (x,DY,DZ), UX, [(1.2,-2.4), (DR-.4,-2.4), (DR,-2.0), (DR,2.0), (DR-.4,2.4), (1.2,2.4)], 'porcelaine', 26)
        for j in range(10):
            a = rad(j*36+(-2, 3, 0, -4)[k]*1.0); dv = V((0, -math.cos(a), math.sin(a))); up_ = V((0, math.sin(a), math.cos(a)))
            M = Matrix.Identity(4)
            for c_, col in enumerate((UX, up_, dv)): M.col[c_][:3] = col
            M.col[3][:3] = V((x, DY, DZ))+dv*(DR-.06)
            texte(str((j+(0, 7, 1, 8)[k]) % 10), M, 3.2)
    with pris(tors): anneau('Joue_tambour', (x-2.62, DY, DZ), UX, 1.0, DR+.5, .45, 'laiton' if k else 'bronze', 22)
with pris(tors):
    anneau('Joue_tambour', (XD[-1]+2.62, DY, DZ), UX, 1.0, DR+.5, .45, 'laiton', 22)
    axe_((0,DY,DZ), UX, 1.0, 27.4, n=10)
    for s in (-1, 1):
        plaque('Flasque_compteur', [[(-5.4,-7), (3.4,-7), (6.4,-3), (6.4,3), (3.4,7), (-5.4,7)], cercle(0, 0, 1.0, 10), cercle(-3.4, 4.6, .8, 8), cercle(-3.4, -4.6, .8, 8)], 1.3, base3((s*11.6, DY+.6, DZ), -UY, (s,0,0)) if s > 0 else base3((s*11.6, DY+.6, DZ), -UY, (s,0,0))@Matrix.Rotation(math.pi, 4, 'X')@Matrix.Identity(4), 'laiton', .3)
        for dz in (-4.8, 4.8): boulon((s*12.4, -13.4, DZ+dz), UX*s, .7); boite('Patte_compteur', (s*11.6, -11.0, DZ+dz), (1.6, 4.6, 1.8), 'fer_noir', .3)
    # hotte à rebord et barre de lecture
    boite('Hotte', (0,0,0), (25.4, 9.8, .9), 'fer_noir', .25, T((0,-16.4,94.6))@Matrix.Rotation(rad(14), 4, 'X'))
    boite('Rebord_hotte', (0,-21.0,93.2), (25.8,1.0,1.6), 'laiton', .25)
    boite('Dos_compteur', (0,-10.6,DZ), (24.6,1.4,14.6), 'fonte', .4)
    boite('Auge', (0,-15.4,78.8), (25.4,8.6,1.0), 'fer_noir', .25); boite('Rebord_auge', (0,-19.6,79.6), (25.6,.8,1.8), 'bronze', .25)
    for z in (DZ+2.6, DZ-2.6): tige((-11.6, DY-DR-.5, z), (11.6, DY-DR-.5, z), .32, 'laiton')
    for x in (-10.8, -5.4, 0, 5.4, 10.8): boulon((x,-21.6,93.4), -UY, .42, 'acier')
    lampe((0,-22.6,92.6), 7, (1.,.7,.36), 1.6, groupe='logis')
    tige((0,-19.0,94.4), (0,-19.0,93.2), .5, 'fer_noir'); disque('Ampoule_compteur', (0,-19.0,93.4), -UZ, [(0,-.6), (.9,-.3), (1.1,.5), (.7,1.3), (0,1.5)], 'lampe', 8)
    plaque_id((0,-13.2,75.6), -UY, [('COMPTE POUR LA FONDERIE', .9), ('TOUTE ERREUR SE PAIE', 1.0)], 17, 3.6, 'laiton_mat')
    boite('Cale_plaque', (0,-10.0,75.6), (10,6.4,2.6), 'fonte', .3)
# molette du report : grande roue à droite, menée au pouce, et son pignon
MZ = V((-13.4, DY, DZ))
mol = pivot('molette', MZ, tors, UX)
MP = MZ+V((0, -1.0, -math.sqrt(((30+14)*.2/2)**2-1.0)))
pig = pivot('pignon_report', MP, tors, UX)
with pris(mol):
    roue('Roue_report', .2, 30, 1.0, repere(MZ, UX), 'laiton', 0, trou=.9, bras=5)
    disque('Molette', MZ+V((-.6,0,0)), -UX, [(0,-.4), (1.8,-.4), (1.8,1.2), (.8,1.8), (0,1.8)], 'acier', 10)
    for k in range(6): a = k*math.pi/3; tige(MZ+V((-2.4,0,0)), MZ+V((-2.4, 4.4*math.cos(a), 4.4*math.sin(a))), .42, 'fer_noir'); disque('Picot', MZ+V((-2.4, 4.6*math.cos(a), 4.6*math.sin(a))), -UX, [(0,-.8), (.8,-.8), (.8,1.2), (0,1.2)], 'bronze', 8)
dv = MP-MZ; ang = math.atan2(dv.z, dv.y)
with pris(pig):
    Fp = repere(MP, UX); loc = Fp.to_3x3().inverted()@dv; al = math.atan2(loc.y, loc.x)
    roue('Pignon_report', .2, 14, 1.2, Fp@Matrix.Rotation(al+math.pi+math.pi/14, 4, 'Z'), 'acier', 0, trou=.5)
    axe_(MP, UX, .5, 3.2)
with pris(tors): boite('Palier_pignon', (-12.2, MP.y, MP.z), (1.4,2.2,2.2), 'bronze', .3); tige((-12.2,MP.y,MP.z), (-11.6,-13,DZ-5), .7, 'fer_noir')

# ---- dos : bouteille de vapeur, pompe, pile, cadran
with pris(tors):
    Fb = repere((-10.5, 17.2, 77.8), UX)
    tour('Accumulateur', [(0,0), (3.4,.4), (5.0,1.8), (5.2,3), (5.2,17), (4.8,18.6), (3.2,19.8), (0,20.2)], Fb, 'cuivre', 18)
    for z in (4, 15.6):
        tour('Frette_accu', [(5.1,z-.9), (5.6,z-.7), (5.6,z+.7), (5.1,z+.9)], Fb, 'laiton', 18)
        boite('Berceau', (-10.5+z, 13.2, 76), (2.2,5.6,3.4), 'fer_noir', .4)
    couronne_vis(repere((-10.6,17.2,77.8), -UX), 3.2, 6, .45)
    disque('Bouche_vapeur', (0,21.8,78), UY, [(2.4,0), (2.4,1.8), (3.0,2.2), (3.0,3.4), (1.6,3.6), (1.6,2.0), (0,2.0)], 'laiton', 16); ancre('prise_vapeur', (0,26,78), UY, parent=tors)
    for s in (-1, 1): boite('Ergot_baionnette', (s*3.3,24.6,78), (.9,1.2,1.4), 'acier', .2)
    conduite([(9.4,17.2,78), (12,17.2,78), (12.4,15,84), (10,13,92), (6,12,94)], .7, 'cuivre')
    robinet((12.3,16.2,81), (0,-.35,1), (1,0,0), .6)
    cadran(base3((9.0,14.6,98.6), -UX, UY), 3.4, 16, 13, 9.5, 16, animer=(.05, 1.6)); tige((9,10,96), (9,14.8,98.6), 1.0, 'laiton')
    boite('Pile', (-7.6,13.6,98), (9.4,5.6,7.6), 'peinture_noire', .9); boite('Sangle_pile', (-7.6,16.5,98), (10,.6,1.6), 'laiton_mat', .2)
    for x in (-10, -5.4): disque('Borne', (x,13.8,101.6), UZ, [(1.2,0), (1.2,.8), (.6,1.0), (.6,2.0), (0,2.0)], 'cuivre', 10)
    ancre('prise_courant', (-7.6,14,104), UZ, UY, parent=tors)
    flexible([(-10,13.8,103), (-13,11,106), (-8,7,106.4), (-3.4,3,108.6)], .5, 'peinture_rouge')
    flexible([(-5.4,13.8,103), (-2,11,108), (-1,6,111)], .45, 'fer_noir')
    disque('Soupape', (3.4,14.0,96.4), UY, [(1.6,-4), (1.6,.6), (1.0,1.0), (1.0,2.4), (1.5,2.6), (1.5,3.2), (0,3.4)], 'laiton', 10)
    vapeur((3.4,17.8,96.4), (0,1,.3), .25, .03, .6, 'vapeur', rythme=.14, parent=tors); vapeur((0,19,83), (0,0,1), .12, .12, .2, 'chaleur', parent=tors)
# flexibles d'huile de la pompe aux épaules et à la taille
with pris(bas):
    for s in (-1, 1): flexible([(s*3.4,-7.4,62), (s*11,-6,66), (s*9,-7,71), (s*7.6,-5.4,73.4)], .65, 'fer_noir')
    flexible([(3,9,60), (8,13,65), (7,13,72), (6,11,74)], .75, 'cuivre')

# ================================= BRAS
class Bras:
    def __init__(s, i, c):
        s.i, s.c = i, c; s.S = V((c*18.4, 2, 97.5)); s.E = V((c*23.6, 4.5, 76.5)); s.W = V((c*23.2, -2.0, 57))
        s.l1, s.l2 = (s.E-s.S).length, (s.W-s.E).length
        s.u = pivot(f'bras{i}', s.S, tors, UX); s.f = pivot(f'avant{i}', s.E, s.u, UX); s.w = pivot(f'poignet{i}', s.W, s.f, UX)
    def pose(s, W, pli, d=(0,0,-1), roll=0.):
        bpy.context.view_layer.update(); M = tors.matrix_world@anim._repos_monde(tors).inverted()
        S1 = M@s.S; W1 = M@V(W); p = M.to_3x3()@V(pli).normalized()
        E1 = cinematique2(S1, W1, s.l1, s.l2, p); W2 = E1+(W1-E1).normalized()*s.l2
        orienter(s.u, s.S, s.E, S1, E1); orienter(s.f, s.E, s.W, E1, W2)
        dm = (M.to_3x3()@V(d)).normalized(); orienter(s.w, s.W, s.W+V((0,0,-8)), W2, W2+dm*8)
        if roll: bpy.context.view_layer.update(); s.w.matrix_world = T(W2)@Matrix.Rotation(rad(roll), 4, dm)@T(-W2)@s.w.matrix_world; bpy.context.view_layer.update()
BRAS = [Bras(0, -1), Bras(1, 1)]; DOIGTS = []
for br in BRAS:
    c, S_, E, W = br.c, br.S, br.E, br.W; d1 = (E-S_).normalized(); d2 = (W-E).normalized()
    with pris(tors):
        tige((c*8,2,97.5), (c*17,2,97.5), 2.0, 'fonte', 10); disque('Bride_epaule', (c*13.6,2,97.5), UX*c, [(3.6,0), (3.6,1.2), (2.4,1.8), (0,1.8)], 'bronze', 14); couronne_vis(repere((c*15.3,2,97.5), UX*c), 2.9, 6, .4)
    with pris(br.u):
        artic(S_, UX, 3.4, 4.6, 'laiton')
        disque('Epauliere', S_+V((c*1.6,0,.6)), V((c*.55,0,1)), [(5.6,-1.6), (5.2,.6), (3.8,2.6), (2.0,3.4), (0,3.6)], 'peinture_verte' if c < 0 else 'laiton', 16)
        for e in (-1, 1): longeron(S_, E, UX, 2.4, 2.0, .8, e*1.6, 'laiton_mat' if e == c else 'fer_noir', 2)
        boite('Cale_bras', (0,0,0), (2.6,1.6,2.2), 'fer_noir', .25, base3(S_.lerp(E,.62), UX, -d1))
        artic(E, UX, 2.4, 5.2, 'bronze')
        tige(S_.lerp(E,.25), S_.lerp(E,.25)+V((0,-4.6,0)), .6, 'fer_noir')
    with pris(br.f):
        disque('Fut_avant', E, d2, [(0,1.6), (1.7,1.6), (1.7,6), (1.2,7), (1.2,15.6), (1.9,16.4), (1.9,18.6), (0,18.6)], 'acier', 10)
        plaque('Canon_bras', [[(3,-2.8), (13,-2.3), (13,2.3), (3,2.8)], cercle(8, 0, .9, 8)], .6, base3(E+V((c*2.1,0,0)), d2, (c,0,0)), 'laiton' if c > 0 else 'tole', .2)
        for t in (4.4, 11.8): anneau('Collier_avant', E+d2*t, d2, 1.05, 2.4, 1.0, 'laiton_mat', 10); boulon(E+d2*t+V((c*2.45,0,0)), UX*c, .45)
        for e in (-1, 1): boite('Chape_poignet', (0,0,0), (.7,2.6,3.6), 'fer_noir', .2, base3(W-d2*1.2+V((e*1.6,0,0)), UX, -d2))
    with pris(br.u): pass
    with pris(br.f): tige(E.lerp(W,.3), E.lerp(W,.3)+V((0,-3.8,0)), .55, 'fer_noir')
    verin(S_.lerp(E,.25)+V((0,-4.4,0)), E.lerp(W,.3)+V((0,-3.6,0)), 2.4, 1.0, .42, 'fer_noir', prises=False, pivots=(br.u, br.f))
    with pris(br.u): flexible([S_+V((0,-1.8,-1.6)), S_+V((c*.6,-6.4,-6)), S_.lerp(E,.55)+V((0,-5.2,0))], .45, 'fer_noir', colliers=False)
    with pris(br.w):
        artic(W, UX, 1.5, 3.8)
        boite('Paume', (W.x, W.y, W.z-3.6), (3.0, 5.0, 4.2), 'laiton_mat' if c < 0 else 'fonte', .8)
        boite('Dos_main', (W.x+c*1.6, W.y, W.z-3.6), (.6, 4.2, 3.6), 'laiton', .2)
        for x_, y_ in ((-1.4,-1.4), (1.4,-1.4), (-1.4,1.4), (1.4,1.4)): boulon((W.x+c*1.85, W.y+y_, W.z-3.6+x_), UX*c, .32)
    KN = W+V((0, 0, -5.6))
    dg = pivot(f'doigts{br.i}', KN, br.w, UY); DOIGTS.append(dg)
    with pris(dg):
        axe_(KN, UY, .45, 5.6)
        for j, y in enumerate((-1.9, 0, 1.9)):
            a = KN+V((0, y, 0)); b = a+V((-c*.3, y*.15, -3.6)); e_ = b+V((-c*1.6, 0, -2.6))
            tige(a, b, .62, 'acier'); tige(b, e_, .5, 'acier_poli' if (j == 1 and c < 0) else 'acier')
            for q_ in (a, b): disque('Noeud', q_, UY, [(0,-.6), (.8,-.55), (.8,.55), (0,.6)], 'bronze', 8)
    with pris(br.w):
        t0 = W+V((-c*1.2,-2.4,-2.8)); t1 = t0+V((-c*1.2,-1.6,-3.0)); tige(t0, t1, .65); tige(t1, t1+V((-c*1.4,.4,-2.0)), .5); disque('Noeud', t1, UX, [(0,-.7), (.8,-.6), (.8,.6), (0,.7)], 'bronze', 8)
        ancre('main', W+V((-c*1.8,0,-8)), (-c,0,0), parent=br.w, cote='droite' if c < 0 else 'gauche')
# la pointe à compter pendue au poignet gauche, la craie de la main droite
br = BRAS[1]
with pris(br.w):
    W = br.W
    tuyau('Chainette', [W+V((1.8,1.2,-1)), W+V((3.6,1.6,-5)), W+V((3.2,1.6,-9))], .22, 'fer_noir', n=5)
    tige(W+V((3.2,1.6,-8.6)), W+V((3.2,1.6,-17)), .6, 'laiton'); tige(W+V((3.2,1.6,-16.5)), W+V((3.2,1.6,-20)), .25, 'acier_poli'); disque('Pommeau', W+V((3.2,1.6,-8.6)), UZ, [(0,-.8), (1.1,-.4), (1.1,.4), (0,.9)], 'bronze', 8)

# ================================= ANCRES
ancre('regard', S(0, -3)+V((0,-5,0)), (0,-1,0), parent=tete)
ancre('interaction', (0,-24,DZ), (0,-1,0), parent=tors, action='lire_compte')

# ================================= CYCLES
def lis(x): x = max(0., min(1., x)); return x*x*(3-2*x)
def paliers(t, n, f=.45):
    """compte par crans : n crans sur le cycle, chaque cran pris d'un coup sec avec un petit dépassement"""
    u = t*n; k = math.floor(u); r = (u-k)/f
    return k+(1 if r >= 1 else 1-(1-r)**3+.12*math.sin(math.pi*r)*r)
def rest_arm(br, t=0., dy=0., dz=0., dx=0.): br.pose(br.W+V((dx, dy, dz)), (br.c*.55, 1, 0), (0, -.08, -1))
def jambes_fixes(d=(0,0,0)):
    for cu, ti, pi_, Hh, Kk, Ak in JAM:
        dv_ = V(d); H1 = Hh+dv_; K1 = cinematique2(H1, Ak, (Kk-Hh).length, (Ak-Kk).length, (0,-1,0)); orienter(cu, Hh, Kk, H1, K1); orienter(ti, Kk, Ak, K1, Ak)
def corps(bz=0., bx=0., by=0., brz=0., bry=0., trx=0., try_=0., trz=0., crx=0., crz=0., cry=0., hx=0., hy=0., pend=0., pendy=0.):
    placer(bas, bx, by, bz, 0, bry, brz); tourner(tors, x=trx, y=try_, z=trz); tourner(cou, x=crx, y=cry, z=crz); tourner(tete, x=hx, y=hy)
    # le plomb reste d'aplomb quelle que soit la tête, à son balancement près
    tourner(poids, x=-(hx+crx+trx)+pend, y=-(hy+cry+try_+bry)+pendy)
def yeux(ferme=0., f2=None, ix=0., iz=0.):
    for i, (v_, w_) in enumerate(zip(volets, bas_p)):
        f = ferme if i == 0 or f2 is None else f2; r_ = OEIL[i][2]
        tourner(v_, z=-math.degrees(math.asin(r_*.64/RP))*(1-f)); tourner(w_, z=math.degrees(math.asin(r_*.7/RP))*(1-f))
    for i, ir in enumerate(iris): placer(ir, ix, 0, iz)
def mains(a, b=None):
    for i, (dg, v) in enumerate(zip(DOIGTS, (a, a if b is None else b))): tourner(dg, z=(-1 if i == 0 else 1)*v)
def compteur_(c0=0., mol_=0.):
    for k, tb in enumerate(tambours): tourner(tb, z=c0[k] if c0 else 0.)
    tourner(mol, z=mol_); tourner(pig, z=-mol_*30/14)
def cligne(t, t0, d=.03): return max(0., 1-abs(t-t0)/d)
def repos(t):
    # la tête part en avant, lentement, puis le plomb la rattrape d'un coup et elle dépasse
    u = t % 1.
    h = 7*lis(u/.55)**1.6 if u < .55 else 7-10*lis((u-.55)/.12) if u < .67 else -3+3*lis((u-.67)/.33)+2.2*math.sin((u-.67)*30)*(1-lis((u-.67)/.33))*lis((u-.67)/.04)
    pend = 6*math.sin((u-.6)*24)*math.exp(-max(0,u-.6)*7)*lis((u-.55)/.08)*(1-lis((u-.9)/.1))
    jambes_fixes((0,0,0)); corps(bz=0, trx=-h*.12, crz=9*math.sin(2*math.pi*u)*lis(1-abs(u-.5)*2) if False else 7*math.sin(2*math.pi*u), hx=h, hy=2.2*onde(u,1,.2), pend=pend)
    for br in BRAS: br.pose(br.W+V((0, .5*onde(u,1,br.i*.3), .6*onde(u,1,.1*br.i))), (br.c*.55, 1, 0), (0,-.08,-1))
    f = max(cligne(u,.3), cligne(u,.72), .8*cligne(u,.78))
    yeux(.06+f*.9, None, ix=1.1*math.sin(2*math.pi*u)); clapet_(0); mains(3*onde(u,2)); compteur_()
def clapet_(a): tourner(clapet, z=0); clapet.matrix_local = Matrix([list(r) for r in clapet['repos']])@Matrix.Rotation(rad(a*CS), 4, 'Z')
CS = 1
cycle('repos', 5.0, repos)
FOUL, AP = 20., .62
def marche(t):
    d = (1.0*onde(t,1,.0), 0, -1.8+1.5*abs(onde(t,1,.12)))
    for i, (cu, ti, pi_, Hh, Kk, Ak) in enumerate(JAM): patte(cu, ti, pi_, Hh, Kk, Ak, t+(0 if i else .5), FOUL, 6.5, AP, (0,-1,0), d)
    lag = t-.2
    corps(bz=d[2], bx=d[0], bry=2.4*onde(t,1,.0), brz=5*onde(t,1,.25), trz=-6*onde(t,1,.25), trx=3, crz=1*onde(t,1,.25),
          hx=-1+4.5*onde(t,2,-.1), hy=-4.5*onde(t,1,-.06), pend=12*onde(lag,2,.1), pendy=9*onde(lag,1,0))
    for br in BRAS:
        ph = onde(t, 1, 0 if br.c > 0 else .5); br.pose(br.W+V((br.c*2.5, -8*ph, 2+2.4*ph*ph)), (br.c*.6, 1, 0), (0, -.2-.2*ph, -1))
    yeux(.12+.8*cligne(t,.5,.06)); clapet_(0); mains(12); compteur_()
cycle('marche', .84, marche, avance=FOUL/AP/100)
def travail(t):
    u = t % 1.
    pouce = paliers(u, 6, .3)          # six poussées de molette
    push = math.sin(math.pi*min(1, ((u*6) % 1)/.45))
    jambes_fixes((0,0,-1.2)); corps(bz=-1.2, trx=6+1.2*push, crx=3, hx=10+2.5*onde(u,1,.1)+1.4*push, hy=-4*onde(u,1), crz=-7*lis(1-abs(u-.3)*3)+6*lis(1-abs(u-.75)*4), pend=2.5*math.sin(u*6*math.pi*2)*.6)
    mz = MZ+V((-3.4, -3.8, 1.6))
    BRAS[0].pose(mz+V((-1.2, 0+1.6*push, 5.2-4.4*push)), (-1, .5, -.2), (.55, -.35, -.75), roll=-20)
    tap = max(0, math.sin(2*math.pi*(u*3+.15)))**3
    BRAS[1].pose(V((14.0, -24.5+2.6*tap, 93.0-1.6*tap)), (1, .5, -.3), (-.6, -.05, -.8), roll=15)
    yeux(.3+.6*cligne(u,.62,.04), .42+.5*cligne(u,.62,.04), ix=1.5*onde(u,3), iz=-1.6)
    clapet_(max(0, onde(u,6,.6))*9); mains(20+22*push, 34-20*tap)
    compteur_([360*paliers(u, 1, .8)*0+36*10*max(0, paliers(u,6,.3)-5) if False else (36*10*lis((u-.8)/.18) if False else 0) for _ in range(0)] or (360*(paliers(u,1,.22) if False else 0), 36*10*0, 0, 36*pouce+0), 60*pouce)
    # reports : les unités avancent d'un cran à chaque poussée, les dizaines font un tour en deux temps
    tourner(tambours[3], z=60*pouce); tourner(tambours[2], z=180*paliers(u,2,.2)); tourner(tambours[1], z=360*lis((u-.72)/.2)); tourner(tambours[0], z=360*lis((u-.84)/.14))
cycle('travail', 3.6, travail)
def parle(t):
    u = t % 1.
    jambes_fixes(); corps(trx=1.5*onde(u,2), hx=2+4*onde(u,2,.1)+1.5*onde(u,5), hy=5*onde(u,1,.25), crz=8*onde(u,1), pend=4*onde(u,2,-.15))
    g = lis(1-abs(u-.45)*2.4)
    BRAS[1].pose(BRAS[1].W.lerp(V((21,-27,90)), g), (1, .7, -.3), V((0,-.08,-1)).lerp(V((.3,-.9,.3)), g), roll=-60*g)
    rest_arm(BRAS[0], dy=-1.5*g)
    syl = max(0, onde(u,9))*(1 if (u*3) % 1 < .82 else 0)
    clapet_(26*syl+3*max(0,onde(u,14,.3))); yeux(.08+.7*cligne(u,.86,.04), .08+.7*cligne(u,.86,.04), ix=1.4*onde(u,2), iz=1.0*g); mains(4+10*onde(u,3), -12*g); compteur_()
cycle('parle', 2.6, parle)
def peur(t):
    u = t % 1.; j = onde(u,9); k = onde(u,13,.3)
    jambes_fixes((0, 1.4, -4.2)); corps(bz=-4.2, by=1.4, trx=-4+.5*k, crx=-2, hx=-8+1.1*j, hy=1.4*k, crz=13*paliers(u,2,.12)*0+9*onde(u,2)**3, pend=7*onde(u,9,-.2), pendy=3*k)
    for br in BRAS: br.pose(V((br.c*(8.5+.4*j), -20.0+.5*k, 100+br.i*2+.5*j)), (br.c, .2, -.7), (-br.c*.35, -.15, .9))
    clapet_(8+20*max(0, onde(u,11))); yeux(-.12, -.12, ix=1.8*onde(u,3)**5, iz=.6*k); mains(-24+8*j); compteur_()
    tourner(tambours[3], z=360*paliers(u,8,.4)/8*1.0)
cycle('peur', 1.8, peur)
def froid(t):
    u = t % 1.; fr = math.sin(2*math.pi*u*17)*max(0, onde(u,2,.1))
    jambes_fixes((0, 3.6, -11)); corps(bz=-11, by=3.6, trx=11+.5*fr, crx=4, hx=13+2*onde(u,1)+.5*fr, hy=5+.4*fr, crz=3*onde(u,1,.3), pend=1.2*fr)
    for br in BRAS: br.pose(V((br.c*(9+.3*fr), -23.5+br.i*1.6, 72+br.i*5+.6*onde(u,1,br.i*.5))), (br.c, .5, -.3), (-br.c*.9, -.1, -.35))
    yeux(.68+.05*onde(u,1), .9, iz=-1.4); clapet_(3*max(0,fr)); mains(30+4*fr); compteur_()
cycle('froid', 6.0, froid)

_vis_poser()
exporter(dict(titre='Grosse-tête', espece='petite coulée, Grosse-Tête, série IX', metier='compteur de gaine, aide de guichet', matricule='IX-0718', fiche='docs/bestiaire/gabarits/petites-coulees.md',
              resume='un crâne de laiton de 70 cm sur un corps grêle, quatre tambours de compte au ventre, un plomb dans le dos sans lequel la tête l\'emporterait'), taille=(0, 0, 184), tolerer=('Graduation', 'Texte'))
