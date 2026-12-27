"""Ajusteur à quatre bras, matricule AJUS 3312. Fiche : docs/bestiaire/gabarits/ajusteurs-a-quatre-bras.md
Silhouette : trépied trapu, torse carré et plat, marbre tiré en tablier, coudes de force très bas, deux compas grêles qui montent plus haut que la tête.
Masses : bouteille d'huile à gauche de l'image, batterie carrée à droite, accumulateur couché en bas du dos ; tête petite, un tambour à cinq optiques qui avance.
Énergie : accumulateur -> multiplicateur -> pompe -> bouteille à 80 bar -> vérins des bras de force et des jambes ; batterie -> moteurs fins -> tambours -> câbles des compas.
Geste : il serre, lime et mesure en même temps sans se pencher ; le palpeur dit le centième. Côté droit de la créature = x négatif."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import meca, base, random
demarrer('ajusteur', 'creature', tol=.29); rd = random.Random(3312)
T = Matrix.Translation; V = V3

# ---------------- mode jeu : mille pièces dans 62 000 triangles. Vis fondues par métal, petits congés supprimés, dentures fines en trapèzes
if R['mode'] == 'jeu':
    def seg(r, n=None): k = int(math.ceil(math.pi/math.acos(max(-.5, 1-R['tol']/max(r, 1e-3))))); k = min(max(k, 5 if r < 1. else 7), 48); return max(3, min(k, n) if n else k)
    base.seg = meca.seg = seg; _ar, _dv, _bo, _pl = arrondir, meca._developpante, boite, plaque
    def arrondir(p, b=.05, s=None, ferme=False): return list(p) if b < .22 and not ferme else _ar(p, b, 1, ferme)
    def boite(nom, c, d, mat, biseau=.1, Mx=None, sans=''):
        if biseau > .24: return _bo(nom, c, d, mat, biseau, Mx, sans)
        Q = [(i*d[0]/2, j*d[1]/2, k*d[2]/2) for i in (-1,1) for j in (-1,1) for k in (-1,1)]; o = maillage(nom, Q, [[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]], mat); C = T(V3(c)); o.matrix_world = Mx@C if Mx is not None else C; return o
    def plaque(nom, L, ep, Mx, mat, biseau=.05): return _pl(nom, L, ep, Mx, mat, biseau if biseau >= .15 else 0)
    meca.plaque = plaque
    def _dent(m, z, trou=0., bras=0, **k):
        if m > .25 and z < 30: return _dv(m, z, trou=trou, k=2)
        rp = m*z/2; g = math.pi/z; rr = rp-1.16*m
        fin = m < .08 and z > 40   # denture fine dans un carter : trois points par dent suffisent
        L = [[(q*math.cos(a), q*math.sin(a)) for i in range(z) for q, a in (((rr, 2*g*i-g*.9), (rp+m, 2*g*i), (rr, 2*g*i+g*.9)) if fin else ((rr, 2*g*i-g*.95), (rp+m, 2*g*i-g*.34), (rp+m, 2*g*i+g*.34), (rr, 2*g*i+g*.95)))]]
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
                k = 4 if t == 'carree' else 5; b = len(Q)
                for rr, z in ((1.35, -.3), (1.1, 1.05)): Q += [tuple(M_@V3((r*rr*math.cos(a), r*rr*math.sin(a), r*z))) for a in np.arange(k)*2*np.pi/k]
                F += [[b+i, b+(i+1) % k, b+k+(i+1) % k, b+k+i] for i in range(k)]+[[b+k+i for i in range(k)]]
            maillage('Visserie', Q, F, mt, lisse=20)
        VIS.clear()
    def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
        Q = []; F = []; a = np.arange(5)*2*np.pi/5
        for p, d in zip(P, N):
            M_ = repere(p, d); b = len(Q)
            Q += [tuple(M_@V3((r*1.1*math.cos(x), r*1.1*math.sin(x), -r*.2))) for x in a]+[tuple(M_@V3((0,0,r*.55)))]; F += [[b+i, b+(i+1) % 5, b+5] for i in range(5)]
        return maillage(nom, Q, F, mat, lisse=50.) if Q else None
    def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
        L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); Q = lissage(pts, int(min(L/(r*2.6), 34))+2); tuyau('Flexible', Q, r, mat, lisse=False, rayons=[1.2 if i % 2 else .9 for i in range(len(Q))], n=5, bouts=False); collier(Q[0], Q[2]-Q[0], r); collier(Q[-1], Q[-3]-Q[-1], r)
    def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
        p = V3(p); ax = V3(axe).normalized(); h = L/2; k = 14 if r > 4 else 10
        tour('Moyeu', [(r*.6,-h), (r*.98,-h+.3), (r*.98,-h*.45), (r*.84,-h*.4), (r*.84,h*.4), (r*.98,h*.45), (r*.98,h-.3), (r*.6,h)], repere(p, ax), mat, k)
        for s in (1,-1): F = repere(p+ax*s*h, ax*s); tour('Axe', [(r*.62,-.05), (r*.34,r*.04), (r*.3,r*.16), (0,r*.16)], F, 'acier', 8); couronne_vis(F, r*.5, 4, max(.18, r*.09), -.02)
        if gr: graisseur(p+(UZ if abs(ax.z) < .8 else -UY)*r*.84, UZ if abs(ax.z) < .8 else -UY, max(.3, r*.11))
    def graisseur(p, n, r=.45): tour('Graisseur', [(r*.45,-.3), (r*.45,r*.6), (r,r*.9), (r,r*2.2), (0,r*2.8)], repere(p, n), 'laiton', 6)
    meca.graisseur = graisseur
    _tx = texte
    def texte(txt, Mx, h, mat='encre', ep=.02): o = _tx(txt, Mx@T((0,0,.03)), h, mat, 0); o.data.fill_mode = 'FRONT'; o.data.resolution_u = 1; return o
    meca.texte = texte; _Pris = pris
    class pris(_Pris):
        def __exit__(s, *a): _vis_poser(); super().__exit__(*a)
else:
    def _vis_poser(): pass

def anneau(nom, c, d, r0, r1, h, mat, b=.1, n=None): return tour(nom, arrondir([(r0,-h/2), (r1,-h/2), (r1,h/2), (r0,h/2), (r0,-h/2)], b), repere(c, d), mat, n)
def disque(nom, c, d, prof, mat, n=None): return tour(nom, prof, repere(c, d), mat, n)
def boule(nom, c, r, mat, n=10): return tour(nom, [(1e-3 if k in (0, 6) else r*math.sin(math.pi*k/6), -r*math.cos(math.pi*k/6)) for k in range(7)], T(V(c)), mat, n)
def poli(nom, c, d, r, L, mat='acier_poli', n=10): return barre(nom, V(c)-V(d).normalized()*L/2, V(c)+V(d).normalized()*L/2, r, mat, .06, n)

# =============================== PIVOTS PRINCIPAUX
CB = V((0, 2, 0))
bas = pivot('bassin', (0, 2, 53))
tors = pivot('torse', (0, 2, 71), bas)

# =============================== BASSIN : plateau triangulaire, niveau à bulle, barillet
DIRS = [V((-.866, -.5, 0)), V((.866, -.5, 0)), V((0, 1, 0))]
HJ = [CB+d*13+V((0,0,48)) for d in DIRS]; KJ = [CB+d*36+V((0,0,42)) for d in DIRS]; AJ = [CB+d*39+V((0,0,9.5)) for d in DIRS]
with pris(bas):
    ang = [math.atan2(d.y, d.x) for d in DIRS]
    contour_ = []
    for a in (ang[0], ang[1], ang[2]):
        for s in (-.34, .34): contour_.append((16*math.cos(a+s), 2+16*math.sin(a+s)))
    ctr = sorted(contour_, key=lambda p: math.atan2(p[1]-2, p[0]))
    plaque('Plateau_bassin', [ctr, cercle(0, 2, 4.5)], 3.2, T(V((0,0,50))), 'fonte', .4)
    plaque('Semelle_bassin', [[(x*.82, 2+(y-2)*.82) for x, y in ctr]], 1.2, T(V((0,0,46.6))), 'laiton_mat', .2)
    rivets([V((x*.9, 2+(y-2)*.9, 51.7)) for x, y in ctr], [UZ]*len(ctr), .55, 'laiton')
    for i, d in enumerate(DIRS):
        n = V((-d.y, d.x, 0))
        for s in (-1, 1): plaque('Chape_hanche', [capsule(7, 3.4, 2.8), cercle(7, 0, 1.0)], 1.2, base3(CB+d*6+V((0,0,48))+n*3.6*s, d, n), 'fer_noir', .25)
        poli('Axe_hanche', HJ[i], n, 1.25, 10.4)
    tour('Colonne_taille', arrondir([(0,51), (13.4,51), (13.4,55.5), (10.8,57), (10.8,64.5), (13.4,66), (13.4,68.6), (7,69), (7,73.4), (0,73.4)], .4), T(CB), 'fonte', 20)
    for z_, m_ in ((55.2,'laiton'), (65.6,'laiton')): anneau('Frette_taille', CB+V((0,0,z_)), UZ, 12.6, 14.0, 1.5, m_, .3, 24)
    for k in range(8):
        a_ = k*math.pi/4+.2; boite('Nervure_taille', (0,0,0), (1.6,1.4,9.4), 'fer_noir', .25, T(CB+V((11.1*math.cos(a_),11.1*math.sin(a_),60.4)))@Matrix.Rotation(a_, 4, 'Z'))
    couronne_vis(T(CB+V((0,0,69))), 9.5, 8, .6)
    # niveau à bulle sphérique et tubulaire, face au regard
    disque('Niveau_boitier', (0,-10.8,49.4), -UY, [(0,-1.4), (2.6,-1.4), (2.6,.4), (2.1,.6), (2.0,.3)], 'laiton', 14)
    disque('Niveau_bulle', (0,-10.8,49.4), -UY, [(2.35,.45), (.0,.8)], 'verre_ambre', 14); boule('Bulle', (.35,-11.4,49.7), .42, 'porcelaine', 8)
    for x in (-5.6, 5.6): vis((x,-10.4,50), -UY, .5)
    for d in (DIRS[0], DIRS[1]): conduite([CB+V((0,0,55))+d*8, CB+V((0,0,46))+d*10, CB+V((0,0,44))+d*14], .65, 'cuivre')
    conduite([(0,8,58), (0,14,55), (0,16,48), (0,14,44)], .65, 'cuivre')

with pris(bas):
    roue('Couronne_taille', .4, 85, 2.6, T(V((CB.x, CB.y, 70.4))), 'laiton', 0, trou=6.8, bras=6)
    for a_d in (-58, -122):
        a_ = math.radians(a_d); q_ = CB+V((math.cos(a_)*19.8, math.sin(a_)*19.8, 70.4))
        roue('Pignon_taille', .4, 14, 3.0, T(q_)@Matrix.Rotation(a_+math.pi+math.pi/14, 4, 'Z'), 'acier', 0, trou=.7)
        barre('Axe_pignon_taille', (q_.x, q_.y, 65.6), (q_.x, q_.y, 73.0), .75, 'acier_poli', n=8); vis(q_+V((0,0,2.5)), UZ, .65)
        boite('Palier_pignon_taille', (0,0,0), (10, 3.2, 1.8), 'fonte', .5, T(CB+V((math.cos(a_)*16.4, math.sin(a_)*16.4, 66.6)))@Matrix.Rotation(a_, 4, 'Z'))

# =============================== JAMBES ET PIEDS
JAM = []
for i, d in enumerate(DIRS):
    n = V((-d.y, d.x, 0)); H, K, A = HJ[i], KJ[i], AJ[i]
    cu = pivot(f'cuisse{i}', H, bas, n); ti = pivot(f'tibia{i}', K, cu, n); pi_ = pivot(f'pied{i}', A, None, n)
    mat_c = 'peinture_creme' if i != 2 else 'tole'
    with pris(cu):
        for s in (-1, 1): longeron(H, K, n, 7.6, 6.2, 1.8, 3.2*s, 'fer_noir' if s*(1 if i else -1) > 0 else 'fonte', 2)
        tourillon(H, n, 3.8, 5.0, 'laiton_mat', 6, gr=False)
        tourillon(K, n, 4.3, 8.0, 'laiton', 6)
        m = H.lerp(K, .5); up = (K-H).cross(n).normalized(); up = up if up.z > 0 else -up
        boite('Cale_cuisse', (0,0,0), (1.6, 5.2, 4.2), mat_c, .3, base3(m+up*1.6, K-H, up)); vis(m+up*3.8, up, .55)
    with pris(ti):
        dd = (A-K).normalized(); o = dd.cross(n).normalized(); o = o if o.dot(d) > 0 else -o
        tour('Fut_tibia', arrondir([(0,3), (4.6,3), (4.6,7), (4.0,8), (3.4,(A-K).length-9), (4.6,(A-K).length-7), (4.6,(A-K).length-2.5), (0,(A-K).length-2.5)], .3), repere(K, dd), 'acier', 12)
        # carter de tôle sur la face extérieure, rivets
        plaque('Jambiere', [[(-6.2, 1), (6.2, 1), (5.0, 21), (2.8, 25), (-2.8, 25), (-5.0, 21)]], .7, base3(K+o*4.9, n, o), mat_c, .25)
        Mj = base3(K+o*4.9, n, o); sg = 1 if (Mj.to_3x3()@UY).dot(dd) > 0 else -1
        if sg < 0: bpy.context.scene.objects[-1].matrix_world = Mj@Matrix.Rotation(math.pi, 4, 'Z')
        rivets([K+dd*a+o*5.2+n*s*(5.0-a*.05) for a in (4, 9, 14, 19) for s in (-1,1)], [o]*8, .42, 'laiton')
        boite('Entretoise_carter', (0,0,0), (2.2, 2.4, 2.4), 'fer_noir', .2, base3(K+dd*12+o*3.6, n, o))
        for s in (-1, 1): boite('Chape_cheville', (0,0,0), (.9, 3.4, 5.6), 'fer_noir', .2, base3(A-dd*2.4+n*2.2*s, n, dd))
        tourillon(A, n, 2.1, 5.6, 'laiton_mat', 5, gr=False)
    with pris(pi_):
        Fp = T(V((A.x, A.y, 0)))
        tour('Semelle', arrondir([(0,0), (7.8,0), (8.4,.5), (8.4,2.4), (6.0,3.4), (3.6,3.6), (0,3.6)], .25), Fp, 'fer_noir', 18)
        tour('Cercle_semelle', arrondir([(8.35,.8), (8.8,.9), (8.8,2.1), (8.35,2.2)], .1), Fp, 'laiton_mat', 18)
        tour('Colonne_pied', [(3.2,3), (3.2,7), (2.2,7.6), (0,7.6)], Fp, 'fonte', 10)
        boite('Boule_cheville', (A.x, A.y, 8.3), (3.0, 3.0, 3.4), 'acier', .6)
        # vis micrométrique de calage : tige filetée, écrou moleté, tête carrée arrondie (K-M05)
        q = V((A.x, A.y, 0))+d*6.0
        tour('Vis_calage', [(.7,2.0)]+[(.9 if k % 2 else .66, 3+k*.45) for k in range(13)]+[(.6,9.2), (0,9.2)], T(q), 'acier_poli', 8)
        tour('Moletage', arrondir([(.8,3.4), (2.1,3.4), (2.1,4.6), (.8,4.6)], .15), T(q), 'laiton', 16, mod=lambda a, k: .12*np.cos(a*16))
        boite('Tete_vis', (q.x, q.y, 9.6), (1.7,1.7,1.4), 'fer_noir', .5)
        rivets([V((A.x+5.9*math.cos(a), A.y+5.9*math.sin(a), 3.5)) for a in np.arange(5)*1.2566+i], [UZ]*5, .45, 'bronze')
        if i == 2: boite('Cale_cuivre', (A.x+4.0, A.y+5.6, .25), (5.2, 4.0, .5), 'cuivre', .1)
    pa = K.lerp(H, .25)+V((0,0,6)); pb = K.lerp(A, .42)+d*-2.6
    with pris(cu): boite('Patte_verin_h', tuple((pa+H.lerp(K,.3))/2), (1.6,1.6,4.6), 'fer_noir', .2)
    with pris(ti): barre('Patte_verin_b', pb, K.lerp(A,.42), .8, 'fer_noir', n=8)
    for o_ in verin(pa, pb, 4.4, 1.8, .4, 'fer_noir', prises=False, pivots=(cu, ti)): pass
    with pris(bas): flexible([CB+d*11+V((0,0,51)), H+V((0,0,10))+d*4, pa+V((0,0,2))+d*1], .7, 'fer_noir')
    JAM.append((cu, ti, pi_, H, K, A, d))

# =============================== TORSE : cage carrée et plate
with pris(tors):
    boite('Plancher_cage', (0,1,74), (40,22,3), 'fonte', .6)
    boite('Plafond_cage', (0,1,137), (42,22,3.4), 'fonte', .7)
    for x in (-19.5, 19.5):
        for y in (-8, 10):
            boite('Montant', (x,y,105.5), (3.6,3.6,65), 'fer_noir', .5)
            for z in (76, 137): vis((x, y-1.8 if y < 0 else y+1.8, z), -UY if y < 0 else UY, .65)
    boite('Traverse_hinge', (0,-9,104), (37,3,3.6), 'fer_noir', .5)
    # façade haute : tôle peinte, fenêtre d'échappement, ouïes
    Fa = base3((0,-9.95,122), UX, -UY)
    plaque('Tole_avant_haut', [rectangle(36, 27, 2.5), rectangle(13, 12, 2, 8.5, -2), rectangle(8, 1.0, .5, -9, -7), rectangle(8, 1.0, .5, -9, -9.4)], .7, Fa, 'peinture_creme', .25)
    rivets([Fa@V((x, y, .45)) for x in (-16.6, -10, -3, 4, 11, 16.6) for y in (-12, 12)]+[Fa@V((x, y, .45)) for x in (-16.6, 16.6) for y in (-6, 0, 6)], [-UY]*18, .55, 'laiton')
    anneau('Lunette', Fa@V((8.5,-2,.45)), -UY, 0, 0, 0, 'laiton') if False else plaque('Cadre_fenetre', [rectangle(15.2, 14.2, 2.8, 8.5, -2), rectangle(12.4, 11.4, 1.8, 8.5, -2)], .5, Fa@T(V((0,0,.55))), 'laiton', .12)
    for x, y in ((1.6,-8.4), (15.4,-8.4), (1.6,4.4), (15.4,4.4)): vis(Fa@V((x,y,.8)), -UY, .42)
    boite('Fond_fenetre', (8.5,-6.9,120), (23,1.2,14), 'laiton_mat', .2)
    # logique horlogère : came, roues d'échappement derrière la fenêtre
    Me = base3((5.6,-8.4,117.6), UX, -UY)
    axes, w_ = train('Logique', Me, [(.1, 24, 56, math.radians(38))], .35, ('laiton','acier'), .5)
    for x, z in ((5.6,117.6), (axes[1].translation.x, axes[1].translation.z)): barre('Palier_logique', (x,-6.4,z), (x,-8.4,z), .55, 'bronze', n=8)
    disque('Came', (13.2,-7.6,124), -UY, [(0,-.4), (2.3,-.4), (2.3,.4), (0,.4)], 'acier', 14); barre('Axe_came', (13.2,-6.4,124), (13.2,-8.4,124), .5, 'bronze', n=8)
    # manomètre de bouteille, plaques
    cadran(base3((-10,-10.2,128), UX, -UY), 4.4, 100, 90, 71, 20, animer=(.04, 1.4)); couronne_vis(base3((-10,-10.3,128), UX, -UY), 5.2, 4, .35, .1, a0=.78)
    plaque_id((-9,-10.38,119), -UY, [('AJUS 3312',1.7), ('SERIE III  DISTR. 6',.8)], 13, 4.2)
    plaque_id((8.5,-10.38,132.2), -UY, [('PROPRIETE DE LA FONDERIE',.95)], 17, 2.4, 'laiton_mat')
    # bas de façade ouvert : le multiplicateur et la pompe à huile
    plaque('Platine_pompe', [rectangle(36, 28, 2.5), rectangle(11, 8, 1.5, -11, -8.5), rectangle(10, 8, 1.5, 12, 8), rectangle(10, 9, 1.5, 12, -7)], 1.4, base3((0,-3.6,89), UX, -UY), 'fonte', .3)
    rivets([V((x,-4.3,z)) for x in (-16,-8,0,8,16) for z in (76.6,101.6)], [-UY]*10, .55, 'bronze')
    Mp = base3((-9,-6,93), UX, -UY)
    ax2, wp = train('Multiplic', Mp, [(.4, 30, 14, math.radians(-24)), (.4, 24, 14, math.radians(8))], .12, ('laiton','laiton','cuivre'), .9)
    qp = ax2[2].translation
    tour('Pompe', arrondir([(0,-1.2), (3.0,-1.2), (3.0,.4), (4.2,.6), (4.2,2.4), (3.4,2.8), (3.4,4), (0,4)], .25), repere((qp.x,-3.0,qp.z), UY), 'bronze', 16); couronne_vis(repere((qp.x,-4.3,qp.z), -UY), 2.4, 6, .3)
    for k, a in enumerate(ax2): p = a.translation; barre('Canon_palier', (p.x,-3.0,p.z), (p.x,-6.8,p.z), 1.6 if k < 2 else 1.0, 'bronze' if k < 2 else 'acier', n=10)
    conduite([(qp.x+3,-1,qp.z), (16,-1,qp.z+2), (17,4,100), (-4,10,100), (-16,13,108)], .75, 'cuivre', coude=2.2)
    robinet((8,6.2,100), (-1,.3,0), (0,-.2,1), .75)
    # flancs : tôles ajourées et écailles
    for s in (-1, 1):
        Ms = base3((19.9*s,1,106), UY*s, UX*s)
        plaque('Flanc', [rectangle(16, 56, 3), cercle(0, 14, 4.6), rectangle(8, 14, 2, 0, -6), rectangle(9, 1.2, .5, 0, -19), rectangle(9, 1.2, .5, 0, -22)], .7, Ms, 'peinture_creme' if s < 0 else 'tole', .25)
        anneau('Hublot', (20.4*s,1,120), UX*s, 4.5, 5.6, 1.0, 'laiton', .2)
        couronne_vis(repere((20.8*s,1,120), UX*s), 5.05, 6, .3)
        rivets([Ms@V((x, y, .45)) for x in (-6.4, 6.4) for y in (-19, -10, -1, 8, 19)], [UX*s]*10, .5, 'bronze')
    # tambours de câbles (visibles par les hublots et dans le dos)
    for k, x in enumerate((-12, -4, 4, 12)):
        q = V((x, 6.5, 118))
        tb = tour('Tambour_cable', arrondir([(0,-2.4), (3.6,-2.4), (3.6,-1.8), (2.8,-1.6), (2.8,1.6), (3.6,1.8), (3.6,2.4), (0,2.4)], .15), repere(q, UX), 'laiton_mat' if k % 2 else 'bronze', 16)
        oscillant(tb, .5, .3+.11*k, k*.23, parent=tors)
        anneau('Spires', q, UX, 2.75, 3.15, 2.2, 'acier', .1, 16)
    poli('Arbre_tambours', (0,6.5,118), UX, .9, 38, 'acier', 8)
    for x in (-19, -8, 0, 8, 19): boite('Palier_tambour', (x,7.4,118), (1.6,3.6,3.4), 'fer_noir', .3)
    # dos : grille ajourée et moteurs fins sous le plafond
    for x in (-8, 8):
        tour('Moteur_fin', arrondir([(0,0), (3.2,0), (3.2,1), (3.5,1.2), (3.5,6.4), (2.6,7), (0,7)], .25), repere((x,0,128.5), UY), 'fer_noir', 14)
        anneau('Bobinage', (x,4.4,128.5), UY, 3.4, 3.75, 2.4, 'cuivre', .15, 14)
        boite('Berceau_moteur', (x,3,132.8), (5,6,5), 'fonte', .4)
        conduite([(x,7,128.5), (x,9,124), (x,9,121)], .35, 'acier', ecrous=False)
    for z in (108, 112): boite('Barre_dos', (0,11,z), (37,1.2,1.6), 'fer_noir', .3)
    # épaulettes et col
    for s in (-1, 1):
        boite('Corniche_epaule', (16*s,1,139.6), (13,23,2.0), 'laiton_mat', .6)
        rivets([V((x*s, y, 140.7)) for x in (11, 16, 21) for y in (-9, 11)], [UZ]*6, .5, 'laiton')
    tour('Collet_cou', arrondir([(0,138.5), (6.4,138.5), (6.4,140.6), (4.4,141.2), (4.4,143), (0,143)], .3), T(CB+V((0,-3,0))), 'laiton', 20); couronne_vis(T(V((0,-1,140.6))), 5.4, 8, .4)

# =============================== DOS : accumulateur, batterie, bouteille, barillet, purge
with pris(tors):
    # accumulateur couché, calorifugé, cerclé (eau saturée 16 bar)
    Fa = repere((-17,21.5,94), UX)
    tour('Accumulateur', arrondir([(0,0), (5.6,.6), (8.4,2.6), (9,4.5), (9,29.5), (8.4,31.4), (5.6,33.4), (0,34)], .8), Fa, 'tole', 20)
    for z in (6, 17, 28): tour('Frette', arrondir([(8.9,z-1.1), (9.5,z-1.1), (9.5,z+1.1), (8.9,z+1.1)], .2), Fa, 'laiton_mat' if z != 17 else 'fer_noir', 20)
    rivets([Fa@V((9.05*math.cos(a), 9.05*math.sin(a), z)) for z in (4, 30.5) for a in np.arange(12)*math.pi/6], [Fa.to_3x3()@V((math.cos(a), math.sin(a), 0)) for z in (4, 30.5) for a in np.arange(12)*math.pi/6], .4, 'bronze')
    for x in (-11, 11): boite('Berceau_accu', (x,13.5,92), (3,9,7), 'fer_noir', .4)
    disque('Bride_vapeur', (-18,21.5,94), -UX, [(0,-1), (3.4,-1), (3.4,.6), (2.2,.8), (2.2,2.2), (2.8,2.4), (2.8,3.4), (1.6,3.6), (1.4,2.0), (0,2.0)], 'laiton', 14); couronne_vis(repere((-18.7,21.5,94), -UX), 2.9, 6, .3)
    ancre('prise_vapeur', (-23,21.5,94), -UX)
    disque('Soupape', (8,21.5,103), UZ, [(0,-1), (1.9,-1), (1.9,.8), (1.1,1.0), (1.1,2.6), (1.6,2.8), (1.6,3.6), (.5,4.0), (.5,5.0), (0,5.0)], 'laiton', 12)
    barre('Levier_soupape', (8,21.5,107.6), (15,21.5,108.6), .4, 'acier', n=8); disque('Contrepoids', (14.6,21.5,108.5), UX, [(0,-1.2), (1.6,-1.2), (1.6,1.2), (0,1.2)], 'fonte', 12); barre('Chape_levier', (5.8,21.5,103), (5.8,21.5,107.8), .4, 'fer_noir', n=6)
    conduite([(12,21.5,86), (13,21.5,80), (13,18,76), (13,18,72)], .8, 'cuivre', coude=1.6); robinet((13,21.5,81.5), UZ, UY, .75)
    conduite([(0,21.5,103), (0,16,103), (-5,8,101), (-8,-1,100), (-10,-4,99)], .9, 'cuivre', coude=2)   # vapeur au multiplicateur
    # batterie nickel-fer 24 V à gauche de la créature
    boite('Bac_batterie', (12,19,122), (17,13,21), 'peinture_noire', 1.0)
    boite('Couvercle_batterie', (12,19,133), (18,14,1.8), 'fer_noir', .4)
    for z in (116, 128): boite('Sangle_batterie', (12,25.7,z), (18,.8,2.0), 'laiton_mat', .2)
    for x in (7, 17):
        barre('Borne', (x,20,133), (x,20,137), .9, 'cuivre', n=10); anneau('Porcelaine_borne', (x,20,134.4), UZ, .9, 1.9, 1.4, 'porcelaine', .3, 12)
    ancre('prise_courant', (17,21,137), UZ)
    conduite([(7,20,136.4), (2,19,139.6), (-3,12,136), (-8,8,133), (-8,7,129)], .4, 'encre' if False else 'peinture_rouge', ecrous=False)
    conduite([(17,20,136.4), (13,15,138), (9,10,133), (8,7,129)], .4, 'peinture_noire', ecrous=False)
    plaque_id((12,25.65,122), UY, [('24 V  12,5 Ah',1.3), ('ACCU. 20 ELEM.',.9)], 12, 4.4, 'fer_blanc')
    for x in (7, 12, 17): boite('Ouie', (x,25.55,114), (2.6,.5,.7), 'trou', .1)
    # bouteille à air et huile de 1 L à 80 bar (le silence d'huile) à droite : soupape 90 bar, manomètre, purge
    Fb = repere((-13,19.5,104), UZ)
    tour('Bouteille', arrondir([(0,0), (3.6,.5), (5.6,2.4), (5.8,5), (5.8,30), (5.2,32.6), (3.2,34.6), (1.6,35.2), (1.6,37), (0,37)], .6), Fb, 'peinture_rouge', 18)
    for z in (8, 26): tour('Collier_bouteille', arrondir([(5.75,z-1.2), (6.4,z-1.2), (6.4,z+1.2), (5.75,z+1.2)], .2), Fb, 'laiton', 18); boite('Patte_bouteille', (-13,13.5,104+z), (5,4,2.4), 'fer_noir', .3)
    disque('Tete_bouteille', (-13,19.5,141), UZ, [(0,0), (2.2,0), (2.2,2.6), (1.4,3.0), (0,3.0)], 'laiton', 10)
    cadran(base3((-13,23.0,143.5), UX*-1, UY), 3.2, 100, 90, 71, 16, animer=(.05, 2.0)); barre('Col_mano', (-13,19.5,142.6), (-13,23.5,143.5), .7, 'laiton', n=8)
    disque('Fond_mano', (-13,23,143.5), UY, [(0,-.2), (3.45,-.2), (3.45,.4), (0,.4)], 'laiton', 12)
    volant((-7.4,19.5,142.4), UX, 2.3, 'peinture_noire', 4, tige=3.4)
    conduite([(-13,19.5,104.2), (-13,19.5,101), (-17.5,15,100), (-17.5,6,100)], .75, 'cuivre', coude=1.8); robinet((-13.5,19.2,101), (-1,-1,0), UY, .65)
    conduite([(-13,21,142), (-18,20,145), (-21,14,141), (-23,8,135), (-22,4,128)], .5, 'acier', ecrous=True)
    # barillet de remontage au dos du bassin
    disque('Barillet', (-9,13,80), UY, [(0,-1), (7,-1), (7,3), (6.2,3.4), (6.2,3.9), (0,3.9)], 'laiton', 26); anneau('Cercle_barillet', (-9,15,80), UY, 6.9, 7.4, 1.2, 'bronze', .2, 26)
    disque('Cle_barillet', (-9,17,80), UY, [(0,-.2), (1.4,-.2), (1.4,1.8), (0,1.8)], 'acier', 8); boite('Aile_cle', (-9,19.1,80), (7,.9,1.8), 'laiton_mat', .3)
    couronne_vis(repere((-9,16.9,80), UY), 4.8, 6, .4); barre('Support_barillet', (-9,8,80), (-9,12,80), 3.2, 'fonte', n=10); barre('Patte_barillet', (-9,6,83), (-9,9,82), 1.6, 'fonte', n=8)
    ancre('interaction', (-9,26,80), UY, action='remonter_barillet')
    vapeur((13,18,72.5), (0,.3,-1), .4, .05, .5, 'goutte', rythme=.6); vapeur((8,21.5,109), UZ, .25, .08, .7, 'vapeur', rythme=.12); vapeur((0,25,96), UZ, .15, .25, .3, 'chaleur')
    # sa pierre à huile et sa burette, pendues à la hanche droite
    barre('Crochet_pierre', (-18.5,-6,88), (-24,-8,84), .45, 'acier', n=8); tuyau('Anse_pierre', [(-24,-8,84.6), (-24.6,-8,81.5), (-23.4,-8,79.5)], .35, 'fer_noir', n=6)
    boite('Pierre_a_huile', (-23.4,-8,74.5), (3.4,2.4,11), 'pierre', .5); boite('Monture_pierre', (-23.4,-8,80), (4.0,3.0,1.6), 'laiton_mat', .3)
    disque('Burette', (19,-13,86.5), UZ, [(0,0), (2.6,0), (3,.6), (3,5.6), (1.2,7.6), (.9,8.6), (0,8.6)], 'cuivre', 14); tuyau('Bec_burette', [(19,-13,94.6), (19,-15.4,97.4), (19,-18.4,98.2)], .35, 'laiton', n=6, rayons=[1.3, 1, .7])
    anneau('Porte_burette', (19,-13,89), UZ, 2.9, 3.6, 1.2, 'fer_noir', .2, 14); barre('Bras_burette', (19,-10.4,89), (19,-8,88), .7, 'fer_noir', n=8)

# râtelier des porte-outils de rechange (racloir, pointe, clé) au flanc droit, à portée des compas
with pris(tors):
    boite('Ratelier', (-21.4,1,111), (2.2,15,1.4), 'laiton_mat', .3)
    for y in (-4.5, 1, 6.5):
        boite('Patte_ratelier', (-20.6,y+2.4,111), (1.6,1.0,1.0), 'fer_noir', .1)
        disque('Culot_outil', (-22,y,111.2), UZ, [(0,-1.6), (1.0,-1.6), (1.0,1.2), (.6,1.6), (0,1.6)], 'laiton', 8)
    barre('Racloir', (-22,-4.5,109.8), (-22.3,-4.5,101), .42, 'acier', n=6); boite('Lame_racloir', (-22.35,-4.5,99.6), (.35,1.7,3.6), 'acier_poli', .08)
    barre('Pointe_tracer', (-22,1,109.8), (-22.2,1,102), .38, 'fer_noir', n=6); tour('Pointe', [(.38,0), (1e-3,3.2)], repere((-22.2,1,102), -UZ), 'acier_poli', 6)
    barre('Manche_cle', (-22,6.5,109.8), (-22,6.5,101.5), .5, 'acier', n=6); plaque('Cle_plate', [[(-1.8,-2.6), (-.6,-2.6), (-.6,-1.0), (.6,-1.0), (.6,-2.6), (1.8,-2.6), (1.8,.2), (.7,1.6), (-.7,1.6), (-1.8,.2)]], .6, base3((-22,6.5,100.2), UY, -UX), 'acier', .1)

# =============================== MARBRE DE POITRINE : établi portatif (30 x 22 x 4 cm, 19 kg), bascule sur charnière
HZ = V((0,-12.6,104))
tab = pivot('marbre', HZ, tors, UX)
for x in (-13.6, 13.6):
    with pris(tors): boite('Joue_charniere', (x,-11,104), (2.2,4.2,5.4), 'fer_noir', .4); poli('Axe_charniere', (x,-12.6,104), UX, .9, 3.4, 'acier', 8)
with pris(tab):
    poli('Axe_marbre', HZ, UX, .9, 27, 'acier', 10)
    for x in (-13.6+2.4, 13.6-2.4): boite('Nervure_marbre', (x,-24,105), (2.2,21,3), 'fonte', .5); boite('Oeil_charniere', (x,-13,104.4), (2.4,3.6,3.6), 'fonte', .9)
    boite('Marbre', (0,-25.6,108.4), (30,22,4), 'fonte', .45)
    boite('Table_rectifiee', (0,-25.6,110.5), (28.4,20.4,.3), 'acier_poli', .08)
    for y in (-36.4, -14.8): boite('Lisere_h', (0,y,109.4), (30.6,1.0,2.0), 'laiton', .3)
    for x in (-15.1, 15.1): boite('Lisere_v', (x,-25.6,109.4), (1.0,21.4,2.0), 'laiton', .3)
    # sous-face de fonderie : nervures droites venues de moule, bossage central et plaque d'étalonnage (visible quand il marche)
    for y in (-31.5, -20.0): boite('Nervure_long', (0,y,106.0), (27,1.4,1.4), 'fonte', .3)
    boite('Nervure_mediane', (0,-25.6,106.0), (1.6,21,1.4), 'fonte', .3)
    disque('Bossage', (0,-25.6,106.6), -UZ, [(0,-.2), (4.2,-.2), (3.6,1.5), (0,1.5)], 'fonte', 14); couronne_vis(repere((0,-25.6,105.1), -UZ), 2.6, 4, .45)
    plaque_id((-7,-25.8,106.42), -UZ, [('MARBRE 19 KG',1.0), ('RECTIFIE 3 FOIS',.75)], 9, 3.4, haut=UY)
    for x in (-11.5, 11.5):
        for y in (-34.3, -16.9): disque('Plot_dessous', (x,y,106.6), -UZ, [(0,-.3), (1.3,-.3), (1.0,.9), (0,.9)], 'bronze', 10)
    boite('Voile_use', (-1,-25,110.68), (14,10,.06), 'zinc', .02)
    for x in (-12.2, 12.2):
        for y in (-33.8, -17.4): boite('Coin_bleu', (x,y,110.67), (2.6,2.6,.08), 'peinture_bleue', .02); vis((x,y+(1.8 if y > -25 else -1.8),110.55), UZ, .35, 'laiton', 'fendue')
    # fêlure de coin : il ne mesure plus juste
    pts_ = [(14.9,-31.8), (11.4,-31.2), (10.2,-32.6), (7.2,-31.6), (5.6,-32.2)]
    for a, b in zip(pts_, pts_[1:]): barre('Felure', (a[0],a[1],110.62), (b[0],b[1],110.62), .13, 'encre', 0, 5)
    for x in (-15.2, 15.2): boite('Plot_bronze', (x*.98,-25.6,108.4), (.8,3,3), 'bronze', .3)
    boite('Verrou_marbre', (7,-15,106.2), (2.2,2,3), 'laiton', .3); boite('Bec_verrou', (7,-13.6,105.6), (1.4,1.6,1.2), 'acier', .2)
    # équerre de traçage, pointe et cales étalons
    boite('Equerre_a', (-10.6,-20,111.1), (1.0,7.6,.8), 'acier_poli', .12); boite('Equerre_b', (-9,-16.6,111.1), (4,1.0,.8), 'acier_poli', .12)
    for k, h in enumerate((1.0, 1.6, 2.2)): boite('Cale_etalon', (9.4+1.9*k,-18.6,110.6+h/2), (1.6,3.2,h), 'acier_poli', .1)
# pièce en retaille : roue de rechange, une dent cassée, bridée sur le marbre
PC = V((0,-25.6,113))
piece = pivot('piece', PC, tab, UZ)
with pris(piece):
    L_ = meca._developpante(.58, 17, trou=.9); ext = [p if not (abs(math.atan2(p[1], p[0])) < .2 and math.hypot(*p) > 4.8) else (p[0]*.82, p[1]*.82) for p in L_[0]]
    plaque('Roue_a_retailler', [ext, L_[1]]+[cercle(2.8*math.cos(a), 2.8*math.sin(a), 1.0) for a in np.arange(5)*1.2566+.6], 1.8, T(PC), 'laiton', .12)
    disque('Mandrin', PC, UZ, [(0,-2.4), (1.6,-2.4), (1.6,-1.0), (.85,-.8), (.85,1.6), (1.35,1.8), (1.35,2.6), (0,2.6)], 'acier', 12); vis(PC+V((0,0,2.6)), UZ, .55)
for s in (-1, 1):
    with pris(tab): barre('Bride_piece', (7.4*s,-31.4,110.4), (7.4*s,-31.4,113.6), .5, 'acier_poli', n=8); boite('Etrier', (6.3*s,-30.8,113.2), (3.4,1.3,.8), 'fer_noir', .25); vis((7.4*s,-31.4,113.7), UZ, .55)

# =============================== TÊTE : cou, tambour à cinq optiques, couronne de 120 dents, anche
cou = pivot('cou', (0,-1,143), tors)
with pris(cou):
    disque('Fut_cou', (0,-1,141.6), UZ, [(0,-6.6), (3.2,-6.6), (3.2,3.4), (2.4,3.8), (2.4,8), (0,8)], 'acier', 12)
    for z in (145.6, 147.4): anneau('Bague_cou', (0,-1,z), UZ, 2.3, 3.4, .9, 'bronze', .2, 14)
    for s in (-1, 1): boite('Fourche_cou', (6.6*s,-.6,153.6), (1.6,3.6,9), 'fer_noir', .4); poli('Axe_tete', (7.0*s,-.6,157), UX, .9, 2.4)
    boite('Traverse_cou', (0,-.6,149.6), (14.6,3.6,2.4), 'fer_noir', .4)
    flexible([(2.6,0,136), (5.6,4,146), (4,5.4,153), (2.5,3,157)], .55, 'fer_noir')
tete = pivot('tete', (0,-.6,157), cou, UX)
fw = V((0, -math.cos(math.radians(24)), -math.sin(math.radians(24)))); HC = V((0,-7.4,156.4)); FH = base3(HC, UX, fw); Rh = FH.to_3x3()
P = lambda x, y, z: FH@V((x, y, z))
with pris(tete):
    tour('Carter_tete', arrondir([(0,-10.4), (4.4,-10.4), (6.4,-8.6), (6.6,-3.6), (7.0,-3.4), (7.0,-2.6), (5.6,-2.5), (0,-2.5)], .5), FH, 'laiton', 24)
    anneau('Cercle_tete', P(0,0,-6.2), fw, 6.45, 6.9, 1.0, 'fer_noir', .2, 24)
    rivets([P(6.7*math.cos(a), 6.7*math.sin(a), -4.6) for a in np.arange(10)*math.pi/5], [Rh@V((math.cos(a), math.sin(a), 0)) for a in np.arange(10)*math.pi/5], .4, 'bronze')
    for s in (-1, 1): disque('Moyeu_tete', P(6.7*s,.4,-6.4), Rh@UX*s, [(0,-.4), (2,-.4), (2,.8), (1,1.2), (0,1.2)], 'bronze', 12); vis(P(8.0*s,.4,-6.4), Rh@UX*s, .55)
    boite('Lumiere_capteur', (0,0,0), (3.2,2.4,.5), 'lueur', .1, FH@T(V((0,-4.2,-2.3))))
    disque('Axe_tambour', P(0,0,-1.2), fw, [(0,-1.4), (.8,-1.4), (.8,1.4), (0,1.4)], 'acier_poli', 10)
    # visière à copeaux, en tôle, un bord tordu
    plaque('Visiere', [[(-6.6,-4), (6.6,-4), (6.4,3), (4.0,6.4), (-3.0,6.6), (-5.8,4.6), (-6.4,1)]], .5, FH@T(V((0,8.6,-3.4)))@Matrix.Rotation(math.radians(96), 4, 'X'), 'fer_noir', .15)
    rivets([P(x, 9.0, z) for x in (-5,0,5) for z in (-5.5,0)], [Rh@UY]*6, .45, 'laiton')
    for x in (-4.6, 4.6): boite('Support_visiere', (x,0,0), (1.2,3.6,2.2), 'fer_noir', .25, FH@T(V((0,7.4,-5.4)))); vis(P(x,9.1,-5.4), Rh@UY, .4)
    # moteur du cran, son support
    mx_, my_ = -2.53, 3.2
    disque('Moteur_cran', P(mx_,my_,-4.6), fw, [(0,-1.6), (1.4,-1.6), (1.6,-1.2), (1.6,2.0), (.6,2.2), (0,2.2)], 'fer_noir', 12)
    barre('Canon_inter', P(-2.53,2.12,-2.6), P(-2.53,2.12,-.7), .22, 'acier_poli', 0, 8)
    ancre('regard', P(0,-4.2,10), fw)
    lampe(P(0,-4.2,10), 14, (1.,.58,.18), 3.2, d=fw, angle=70, groupe='logis')
with pris(tete):
    # dos du carter : trappe vissée, ouïes, remontoir du verrou à bille, plaque
    Fd = FH@T(V((0,0,-10.5)))
    disque('Trappe_tete', P(0,0,-10.5), -fw, [(0,-.2), (3.6,-.2), (3.6,.35), (3.0,.6), (0,.6)], 'laiton_mat', 14)
    for q in range(5): a_ = q*1.2566+.3; vis(P(2.95*math.cos(a_), 2.95*math.sin(a_), -11.1), -fw, .34, tete='fendue')
    for y in (-1.0, 0, 1.0): boite('Ouie_tete', (0,0,0), (3.0,.45,.25), 'trou', .02, FH@T(V((0,y-.6,-11.1))))
    disque('Remontoir', P(0,1.9,-11.1), -fw, [(0,-.2), (.55,-.2), (.55,.9), (0,.9)], 'acier', 8); boite('Ailette', (0,0,0), (2.6,.5,.6), 'laiton', .1, FH@T(V((0,1.9,-12.1))))

# trains du tambour, exactement ceux de la fiche : 12/60 module 0,3 puis 12 sur couronne de 120 module 0,5
tbr = pivot('barillet_optique', P(0,0,0), tete, fw, Rh@UX)
inter = pivot('inter_cran', P(-2.53,2.12,-1.2), tete, fw, Rh@UX)
mot = pivot('moteur_cran', P(mx_,my_,-1.9), tete, fw, Rh@UX)
# (train 12/60 puis 12/120 de la fiche : enfermé dans le carter fermé, non modélisé ; les engrenages visibles sont aux têtes de compas)
_tol = R['tol']; R['tol'] = min(_tol, .06)
OPT = [(2.2, 2.2, 1), (2.0, 3.0, 2), (1.85, 3.8, 4), (2.75, 3.4, 8), (1.55, 6.0, 16)]
with pris(tbr):
    trous = [cercle(4.4*math.cos(-math.pi/2+(k-3)*2*math.pi/5), 4.4*math.sin(-math.pi/2+(k-3)*2*math.pi/5), OPT[k][0]*.55, 12) for k in range(5)]   # face d'émail : les cinq verres se comptent à dix mètres
    plaque('Disque_tambour', [cercle(0,0,7.0,32)]+trous, 1.6, FH@T(V((0,0,.8))), 'email_blanc', .25)
    anneau('Cran_tambour', P(0,0,1.0), fw, 6.7, 7.4, 1.6, 'laiton', .25, 30)
    for k in range(10):
        a = k*math.pi/5+.31; boite('Encoche', (0,0,0), (.55,.7,.9), 'trou', .05, FH@T(V((7.3*math.cos(a), 7.3*math.sin(a), .8)))@Matrix.Rotation(a, 4, 'Z'))
    disque('Moyeu_tambour', P(0,0,1.6), fw, [(0,0), (1.6,0), (1.6,.7), (.8,1.3), (0,1.3)], 'bronze', 12); vis(P(0,0,2.9), fw, .55)
    for k, (r, L, g) in enumerate(OPT):
        a = -math.pi/2+(k-3)*2*math.pi/5; c = (4.4*math.cos(a), 4.4*math.sin(a)); G = FH@T(V((c[0], c[1], 1.5)))
        tour('Barillet_lentille', arrondir([(r*.62,0), (r,0), (r,L*.55), (r*.86,L*.6), (r*.86,L-.5), (r*1.04,L-.35), (r*1.04,L), (r*.74,L), (r*.70,L-.6)], .12), G, 'fer_noir' if k in (1, 4) else 'laiton', 16)
        tour('Bague_lentille', [(r*.9,L*.28), (r*1.14,L*.3), (r*1.14,L*.44), (r*.9,L*.46)], G, 'acier_poli' if g == 8 else 'laiton_mat', 16, mod=lambda t, i: .06*np.cos(t*16))
        tour('Verre_lentille', [(r*.72,L-.6), (r*.4,L-.32), (1e-3,L-.22)], G, 'verre', 14)
        tour('Fond_lentille', [(r*.68,.01), (1e-3,.01)], G, 'trou' if g != 8 else 'verre_ambre', 12)
        texte(str(g), FH@T(V((c[0]*1.52, c[1]*1.52, 1.68))), .9, 'encre')
        if g == 2:                         # lentille fêlée en étoile
            o_ = G@V((0,0,L-.2))
            for q in range(5): b = q*1.33+.4; barre('Etoile', o_, G@V((r*.68*math.cos(b), r*.68*math.sin(b), L-.52)), .05, 'porcelaine', 0, 4)
        if g == 8:                         # l'oeil ouvert : la mosaïque luit derrière le verre
            tour('Iris', [(r*.73,L-.56), (r*.45,L-.27), (1e-3,L-.17)], G, 'lueur', 16); tour('Pupille', [(r*.22,L-.22), (1e-3,L-.1)], G, 'trou', 10)
            anneau('Paupiere', G@V((0,0,L+.05)), fw, r*.78, r*1.12, .5, 'laiton', .12, 18)
# trois loupes sur un même axe au flanc : une abaissée devant l'oeil, deux relevées
LH = P(8.4, .4, -3.0)
loupe = pivot('loupe', LH, tete, Rh@UX)
def une_loupe(c, r, verre='verre'):
    anneau('Monture_loupe', c, fw, r*.84, r, .9, 'laiton', .2, 18); tour('Verre_loupe', [(r*.86,0), (r*.5,.45), (1e-3,.6)], repere(c, fw), verre, 14)
with pris(loupe):
    poli('Axe_loupe', P(8.2,.4,-3.0), Rh@UX, .7, 2.8, 'acier', 8)
    c_ = P(0, -4.4, 9.6); une_loupe(c_, 3.7)
    for q in range(3): a_ = q*math.pi*2/3+1.6; vis(c_+fw*.5+Rh@V((math.cos(a_)*3.4, math.sin(a_)*3.4, 0)), fw, .3)
    tuyau('Bras_loupe', [LH, P(8.8,-.6,4.0), P(7.0,-3.4,9.2), P(3.6,-4.4,9.6)], .42, 'laiton_mat', n=6)
with pris(tete):
    for k_, (ay, az, r_) in enumerate(((6.4, .6, 2.7), (7.8, -5.2, 2.1))):   # les deux au repos, verres ambrés : elles se lisent comme des verres
        c_ = P(8.6+k_*.9, ay, az); une_loupe(c_, r_, 'verre_ambre'); barre('Tige_loupe', P(8.2,.4,-3.0), c_-Rh@V((0,r_*.9,0)), .4, 'laiton_mat', n=6)
R['tol'] = _tol

# anche : un pavillon plat et ses deux volets sous la tête
with pris(cou):
    disque('Caisson_anche', (0,-4.6,147.5), (0,-1,-.15), [(0,-1.4), (3.6,-1.4), (3.9,0), (3.9,1.2), (2.9,1.5), (2.9,.7), (0,.7)], 'bronze', 18); disque('Fond_anche', (0,-5.3,147.4), (0,-1,-.15), [(2.9,.1), (0,.1)], 'trou', 18)
    barre('Tige_anche', (0,-1,147.5), (0,-3.6,147.6), 1.0, 'acier', n=8); couronne_vis(repere((0,-6.1,147.3), (0,-1,-.15)), 3.45, 4, .35, a0=.78)
VOL = []
for k, z in enumerate((148.7, 146.3)):
    v_ = pivot(f'volet{k}', (0,-6.4,z+1.0), cou, UX); VOL.append(v_)
    with pris(cou):
        for x in (-3.2, 3.2): boite('Palier_volet', (x,-5.8,z+1.0), (.8,1.9,.9), 'bronze', .15)
    with pris(v_): boite('Volet_anche', (0,-6.7,z), (5.4,.35,1.9), 'laiton', .12); poli('Axe_volet', (0,-6.5,z+1.0), UX, .3, 6.6, 'acier', 6)


# le cou monte de 6 cm : la tête dépasse les épaules, taille de la fiche
bpy.context.view_layer.update(); cou.matrix_local = T(V((0,0,6)))@cou.matrix_local; bpy.context.view_layer.update(); cou['repos'] = [list(q) for q in cou.matrix_local]
with pris(tors): anneau('Gaine_cou', (0,-1,144.6), UZ, 3.0, 4.2, 2.0, 'laiton_mat', .3, 14)

# =============================== BRAS
def lien_tors(p): return tors
class Bras:
    def __init__(s, nom, S, W, pole, l1, l2, tip):
        s.S, s.W, s.pole, s.l1, s.l2 = V(S), V(W), V(pole).normalized(), l1, l2
        s.E = cinematique2(s.S, s.W, l1, l2, s.pole); s.W = s.E+(s.W-s.E).normalized()*l2; s.tip = s.W+V(tip).normalized()*10
        s.n = (s.E-s.S).cross(s.W-s.E).normalized()
        s.u = pivot(nom+'_bras', s.S, tors, s.n); s.f = pivot(nom+'_avant', s.E, s.u, s.n); s.w = pivot(nom+'_poignet', s.W, s.f)
    def pose(s, M, W=None, d=None, pole=None, roll=0.):
        S1 = M@s.S; W1 = M@V(W if W is not None else s.W); p = M.to_3x3()@(V(pole).normalized() if pole is not None else s.pole)
        E1 = cinematique2(S1, W1, s.l1, s.l2, p); W2 = E1+(W1-E1).normalized()*s.l2
        orienter(s.u, s.S, s.E, S1, E1); orienter(s.f, s.E, s.W, E1, W2)
        dv = M.to_3x3()@(V(d).normalized() if d is not None else (s.tip-s.W).normalized())
        orienter(s.w, s.W, s.tip, W2, W2+dv*10)
        if getattr(s, 'sat', None):
            coude = lambda a, b, c: (b-a).angle(c-b)
            tourner(s.sat, z=-(20/12)*math.degrees(coude(S1, E1, W2)-coude(s.S, s.E, s.W)))
        if roll: s.w.matrix_world = T(W2)@Matrix.Rotation(roll, 4, dv)@T(-W2)@s.w.matrix_world; bpy.context.view_layer.update()

# ---- bras-étaux : épaules basses, gros coudes, vérins à huile, mâchoires à cuivre doux
FORCE = []
for s in (-1, 1):
    b = Bras(f'etau{s}', (25*s,1,96), (13*s,-23,112.5), (s*.9,.4,-.75), 27, 33, (-s*1,-.1,-.05)); FORCE.append(b)
    S, E, W, n = b.S, b.E, b.W, b.n
    with pris(tors):
        boite('Portee_epaule', (21.5*s,1,96), (5,9,11), 'fonte', 1.0); couronne_vis(repere((24.1*s,1,96), UX*s), 4.0, 4, .55, a0=.78) if False else None
        poli('Pivot_epaule', (24*s,1,96), UX, 2.2, 5, 'acier_poli', 12)
    with pris(b.u):
        tourillon(S, n, 5.0, 7.6, 'laiton_mat', 6)
        for q in (-1, 1): longeron(S, E, n, 4.6, 5.4, 1.4, 3.0*q, 'fer_noir', 2)
        dd = (E-S).normalized(); o = dd.cross(n).normalized(); o = o if o.dot(V((s,0,-1))) > 0 else -o
        for t in (.32, .66): barre('Entretoise_etau', S.lerp(E,t)-n*3, S.lerp(E,t)+n*3, 1.1, 'acier', n=8)
        boite('Coquille_bras', (0,0,0), (13, 4.6, 6.6), 'peinture_creme' if s > 0 else 'tole', 1.6, base3(S.lerp(E,.52)+o*3.6, dd, n))
        rivets([S.lerp(E,t)+o*5.8+n*q*2.2 for t in (.32,.72) for q in (-1,1)], [o]*4, .5, 'laiton')
    with pris(b.f):
        tourillon(E, n, 4.8, 9.6, 'laiton_mat', 8)
        anneau('Flasque_coude', E+n*5.2, n, 2.4, 4.9, .7, 'bronze', .15, 16); anneau('Flasque_coude2', E-n*5.2, n, 2.4, 4.9, .7, 'bronze', .15, 20)
        de = (W-E).normalized(); L = (W-E).length
        tour('Fut_avant_bras', arrondir([(0,4), (3.4,4), (3.6,7), (3.0,8), (2.8,L-9), (3.4,L-8), (3.4,L-5), (2.6,L-4.4), (0,L-4.4)], .35), repere(E, de), 'acier', 12)
        for t in (.3, .55, .66): anneau('Bague_avant', E+de*L*t, de, 2.8, 3.55, 1.1 if t != .55 else 3.6, 'laiton_mat' if t != .55 else ('peinture_creme' if s > 0 else 'tole'), .2, 14)
        o2 = de.cross(n).normalized(); o2 = o2 if o2.z > 0 else -o2
        conduite([E+o2*3.6+de*5, E+o2*4.6+de*11, E+o2*4.2+de*(L-9), E+o2*2.6+de*(L-5)], .5, 'cuivre')
    # poignet sans fin et étau à mâchoires de 80 mm
    dv = (b.tip-W).normalized(); up = (UZ-dv*dv.z).normalized(); si = dv.cross(up).normalized()
    with pris(b.w):
        tour('Plateau_poignet', arrondir([(0,-4.6), (3.9,-4.6), (3.9,-2.6), (3.3,-2.2), (3.3,-1.0), (4.2,-.6), (4.2,.8), (0,.8)], .3), repere(W, dv), 'laiton', 20)
        anneau('Cran_poignet', W-dv*3.4, dv, 3.8, 4.4, 1.0, 'acier', .15, 20); couronne_vis(repere(W+dv*.8, dv), 3.0, 5, .45)
        boite('Corps_etau', (0,0,0), (3.6, 8.4, 4.4), 'fer_noir', .7, base3(W+dv*2.6, dv, up))
        for q in (-1, 1): poli('Glissiere', W+dv*4.6+up*1.4*q, si, .55, 9.0, 'acier_poli', 8)
        vv = W+dv*3.2; poli('Vis_etau', vv, si, .7, 11.5, 'acier', 8); poli('Levier_vis', vv+si*5.9*s, up, .28, 5.4, 'acier_poli', 6); boule('Pommeau', vv+si*5.9*s+up*2.7, .55, 'laiton', 8)
        for q in (-1, 1):
            c = W+dv*6.6+si*2.6*q
            boite('Machoire', (0,0,0), (5.0, 2.2, 4.6), 'fonte', .45, base3(c, dv, up))
            boite('Garniture_cuivre', (0,0,0), (3.4, .7, 3.6), 'cuivre', .15, base3(c+dv*1.0-si*1.35*q, dv, up)); vis(c+up*2.4, up, .4)
        ancre('main', W+dv*8, dv, parent=b.w, cote='droite' if s < 0 else 'gauche', sorte_='etau')
    # vérins : épaule (tronc -> bras) et coude (bras -> avant-bras), alésage 32 course 90
    po = V((21.5*s, 7.0, 84)); pt_ = S.lerp(E,.55)+n*0+V((0,0,-4))
    with pris(tors): boite('Patte_verin_epaule', (21*s,6.5,84.6), (3,3,3.4), 'fer_noir', .4)
    with pris(b.u): barre('Patte_bras', S.lerp(E,.55), pt_, 1.0, 'fer_noir', n=8)
    verin(po, pt_, 4.4, 1.8, .4, 'fer_noir', True, (tors, b.u))
    inn = ((S+W)/2-E).normalized(); pa = S.lerp(E,.28)+inn*6.6; pc = E.lerp(W,.34)+inn*5.4
    with pris(b.u): barre('Lug_coude_h', S.lerp(E,.28), pa, 1.1, 'fer_noir', n=8)
    with pris(b.f): barre('Lug_coude_b', E.lerp(W,.34), pc, 1.1, 'fer_noir', n=8)
    verin(pa, pc, 4.4, 1.9, .42, 'fer_noir', True, (b.u, b.f))
    with pris(tors): flexible([(17*s,4,101), (27*s,8,103), (27*s,6,97)], .7, 'fer_noir')
    with pris(b.u): flexible([S+n*4.6*(1 if n.x*s > 0 else -1), S.lerp(E,.5)+V((5.5*s,1.5,2)), E+V((4.5*s,1,3))], .6, 'fer_noir')

# ---- bras-compas : tubes minces, câbles de 1,2 mm, poulies, porte-outil à baïonnette ; le droit est neuf (série VII)
FINS = []
for s in (-1, 1):
    b = Bras(f'compas{s}', (19.6*s,2,135), ((10.5 if s > 0 else 8.5)*s,-21,125.5), (s*.95,.3,1.15), 42, 38, (-s*.45,-.45,-.78) if s < 0 else (-s*.35,-.35,-.87)); FINS.append(b)
    S, E, W, n = b.S, b.E, b.W, b.n; neuf = s < 0; mt = 'laiton' if neuf else 'acier'; mj = 'acier_poli' if neuf else 'laiton_mat'
    nx = n if n.x*s > 0 else -n
    with pris(tors):
        for q in (-1, 1): boite('Chape_compas', (0,0,0), (5.4, 6.4, 1.0), 'fer_noir', .35, base3(S+n*2.4*q, UX, n))
        boite('Socle_compas', (19.2*s,2,139.6), (5,7,4), 'fonte', .8)
        for q in (-.9, .9): flexible([(12*s+q,6,121), (16*s+q,9,130), (S.x+nx.x*3+q*.4, S.y+3, S.z+1)], .32, 'acier' if q > 0 else 'fer_noir', colliers=True)
    for seg_, (p0, p1, piv) in enumerate(((S, E, b.u), (E, W, b.f))):
        with pris(piv):
            d_ = (p1-p0).normalized(); o = d_.cross(n).normalized()
            ecart = 2.6 if seg_ == 0 else 2.0; lg = (p1-p0).length
            for q in (-1, 1):
                tour('Tube_compas', [(1.05,2.0), (1.05,lg-2.0)], repere(p0+o*ecart*q, d_), mt, 8)
                barre('Cable', p0+d_*2+o*.45*q+nx*.3, p1-d_*2+o*.45*q+nx*.3, .24, 'fer_noir' if neuf else 'cuivre', 0, 5)
            for t in (3.2, lg-3.2): boite('Etrier_compas', (0,0,0), (2.2, ecart*2+2.4, 2.3), mj, .25, base3(p0+d_*t, d_, n))
            ts = np.linspace(4.4, lg-4.4, 6)
            for k_ in range(5): barre('Croisillon', p0+d_*ts[k_]+o*ecart*(1 if k_ % 2 else -1), p0+d_*ts[k_+1]+o*ecart*(-1 if k_ % 2 else 1), .5, mj, 0, 5)
    with pris(b.u):
        tourillon(S, n, 2.8, 3.8, mj, 5, gr=False)
        anneau('Poulie_epaule', S+nx*2.0, n, .8, 3.0, .8, 'bronze', .2, 16)
    # tête de compas : roue de 20 solidaire de l'avant-bras, pignon de 12 sur le bras (module 4 mm) : on lit l'angle, le jeu est rattrapé
    Mg = repere(E+nx*2.6, n); du = Mg.to_3x3().inverted()@(S-E).normalized(); Bg, ph = engrener(Mg, .4, 20, 12, math.atan2(du.y, du.x))
    b.sat = pivot(f'satellite{s}', Bg.translation, b.u, n)
    with pris(b.f):
        tourillon(E, n, 3.0, 4.4, mj, 5)
        roue('Roue_compas', .4, 20, 1.0, Mg, 'laiton', 0, trou=1.1)
        barre('Axe_roue_compas', E, E+nx*3.6, .8, 'acier_poli', n=8); vis(E+nx*3.6, nx, .7)
        if not neuf:                                           # brin effiloché à la tête du compas
            for q in range(3): barre('Brin', E+nx*1.6+V((0,0,3.2)), E+nx*2.4+V((rd.uniform(-1.4,1.4), rd.uniform(-1,1), 4.4+rd.random())), .09, 'acier_poli', 0, 4)
    with pris(b.sat):
        roue('Pignon_compas', .4, 12, 1.1, Bg@Matrix.Rotation(ph, 4, 'Z'), 'acier_poli', 0, trou=.4)
    with pris(b.u):
        Pg = Bg.translation; barre('Axe_pignon_compas', Pg-nx*2.6, Pg+nx*.8, .5, 'acier', n=8); vis(Pg+nx*.8, nx, .5)
        boite('Platine_compas', (0,0,0), (2.2, 4.6, .9), mj, .25, base3(Pg-nx*1.7, (E-S).normalized(), n))
    dv = (b.tip-W).normalized(); up = (UZ-dv*dv.z).normalized(); si = dv.cross(up).normalized()
    with pris(b.w):
        tourillon(W, n, 2.0, 3.0, mj, 4, gr=False)
        tour('Baionnette', arrondir([(0,.6), (1.7,.6), (1.7,3.2), (1.35,3.4), (1.35,4.2), (1.75,4.4), (1.75,5.4), (0,5.4)], .2), repere(W, dv), 'laiton', 14)
        for a in (0, math.pi): v_ = repere(W, dv).to_3x3()@V((math.cos(a), math.sin(a), 0)); barre('Ergot', W+dv*3.8+v_*1.2, W+dv*3.8+v_*2.2, .32, 'acier', n=6)
        ancre('main', W+dv*9, dv, parent=b.w, cote='droite' if s < 0 else 'gauche', sorte_='compas')
    b.dv, b.up, b.si = dv, up, si

# lime à la baïonnette droite : soie, virole et lame taillée
b = FINS[0]
with pris(b.w):
    W, dv, up, si = b.W, b.dv, b.up, b.si
    tour('Virole_lime', [(0,5.2), (1.0,5.2), (1.0,6.8), (.55,7.2), (0,7.2)], repere(W, dv), 'bronze', 10)
    boite('Lime', (0,0,0), (13, 1.5, .55), 'fer_noir', .18, base3(W+dv*13.4, dv, up))
    for k in range(14): boite('Taille_lime', (0,0,0), (.22, 1.7, .66), 'acier', .02, base3(W+dv*(8.4+k*.72), dv, up)@Matrix.Rotation(.5, 4, 'Z'))
    b.outil = W+dv*16
# palpeur amplificateur à la baïonnette gauche : boîtier, pignon 12, roue 96, pignon 12 et aiguille de 20 mm
b = FINS[1]
with pris(b.w):
    W, dv = b.W, b.dv
    n_ = V((-.15,-.92,.36)); n_ = (n_-dv*n_.dot(dv)).normalized(); xx = n_.cross(-dv).normalized()
    Mp = base3(W+dv*9.4+n_*.4, xx, n_); b.Mp = Mp            # local : X à droite, Y vers l'épaule, Z vers l'observateur
    if (Mp.to_3x3()@UY).dot(dv) > 0: Mp = Mp@Matrix.Rotation(math.pi, 4, 'Z'); b.Mp = Mp
    plaque('Boitier_palpeur', [rectangle(5.6, 7.6, 1.6)], 1.6, Mp@T(V((0,.3,-.9))), 'acier', .3)
    plaque('Lunette_palpeur', [rectangle(5.9, 7.9, 1.7, 0, .3), rectangle(4.9, 6.9, 1.2, 0, .3)], .6, Mp@T(V((0,0,.15))), 'laiton', .12)
    plaque('Cadran_palpeur', [rectangle(4.2, 2.0, .8, 0, 2.6)], .1, Mp@T(V((0,0,-.08))), 'email_blanc', .02)
    for k in range(11):
        a = math.radians(40+k*10); boite('Trait', (0,0,0), (.45,.09,.05), 'encre', 0, Mp@T(V((1.9*math.cos(a), .72+2.55*math.sin(a), .03)))@Matrix.Rotation(a, 4, 'Z'), sans='-z')
    L1 = meca._developpante(.03, 12); plaque('Pignon_tige', [L1[0], cercle(0,0,.07,8)], .28, Mp@T(V((0,-.9,.0))), 'acier', .02)
    roue('Roue_96', .03, 96, .16, Mp@T(V((0,-.9,.32))), 'laiton', 0, trou=.14, bras=5)
    roue('Pignon_aiguille', .03, 12, .24, Mp@T(V((0,-.9+1.62,.32)))@Matrix.Rotation(math.pi/12-math.pi/2+math.pi/2, 4, 'Z'), 'acier', 0, trou=.07)
    for y in (-.9, .72): barre('Axe_palpeur', Mp@V((0,y,-.3)), Mp@V((0,y,.72)), .09, 'acier_poli', 0, 8)
    tuyau('Spiral', [Mp@V(((.07+.035*t)*math.cos(t*2.4), .72+(.07+.035*t)*math.sin(t*2.4), .58)) for t in np.linspace(0, 9, 36)], .025, 'fer_noir', lisse=False, n=3, bouts=False)
    for x, y in ((-2.2,-2.8), (2.2,-2.8), (-2.2,3.4), (2.2,3.4)): vis(Mp@V((x,y,.45)), n_, .25, 'laiton', 'fendue')
    # tige à crémaillère et pointe de rubis
    barre('Tige_palpeur', Mp@V((-.39,-.66,0)), Mp@V((-.39,-5.8,0)), .2, 'acier_poli', 0, 8)
    for k in range(9): boite('Dent_tige', (0,0,0), (.14,.06,.2), 'acier', .01, Mp@T(V((-.2,-1.5+k*.094,0))))
    disque('Guide_tige', Mp@V((-.39,-3.8,0)), Mp.to_3x3()@UY, [(0,-.6), (.55,-.6), (.55,.6), (0,.6)], 'laiton', 10)
    boule('Rubis', Mp@V((-.39,-6.0,0)), .36, 'peinture_rouge', 8)
    barre('Col_boitier', W+dv*5.2, Mp@V((0,4.0,-.9)), .8, 'laiton', n=8)
    b.outil = Mp@V((-.39,-6.0,0))
    aig = maillage('Aiguille_palpeur', [(-.5,-.09,0), (2.0,0,0), (-.5,.09,0), (-.5,0,.1)], [(0,1,3), (1,2,3), (2,0,3), (0,2,1)], 'encre_rouge')
    aig.matrix_world = Mp@T(V((0,.72,.66)))@Matrix.Rotation(math.radians(97), 4, 'Z')
oscillant(aig, .16, 2.3, 0, parent=b.w)

# =============================== ancres
ancre('interaction', (0,-42,111), -UY, action='faire_retailler')
ancre('poste', (0,-62,0), (0,1,0), metier='client')
ancre('file', (0,-110,0), (0,1,0), rang=0)

# =============================== CYCLES
def monde_repos(p):
    from anim import _repos_monde
    return _repos_monde(p)
def M_tors(): return tors.matrix_world@monde_repos(tors).inverted()
def M_tab(): return tab.matrix_world@monde_repos(tab).inverted()
def corps(dx=0, dy=0, dz=0, rx=0, ry=0, rz=0, tz=0):
    neutre(); placer(bas, dx, dy, dz, rx, ry, rz); tourner(tors, z=tz); bpy.context.view_layer.update()
def jambes_plantees():
    for i, (cu, ti, pi_, H, K, A, d) in enumerate(JAM):
        h = bas.matrix_world@monde_repos(bas).inverted()@H-H
        patte(cu, ti, pi_, H, K, A, .3, 0, 0, .68, pli=d, bassin=h)
def tambour(a):
    tourner(tbr, z=a); tourner(inter, z=-10*a); tourner(mot, z=50*a)
rampe = lambda x, a, b: lisse_(min(1, max(0, (x-a)/(b-a))))
def cran(t, t0, t1, a=72, d=.035):
    return a*(rampe(t, t0, t0+d)-rampe(t, t1, t1+d))
def bras_rel(M, fo=(None, None), fi=(None, None)):
    for b, k in zip(FORCE, fo): b.pose(M, **(k or {}))
    for b, k in zip(FINS, fi): b.pose(M, **(k or {}))
def W_(b, dx=0, dy=0, dz=0): return b.W+V((dx,dy,dz))

def repos(t):
    corps(dz=.5*onde(t), dx=.6*onde(t,1,.25), tz=1.2*onde(t,1,.1)); jambes_plantees()
    tourner(cou, z=14*onde(t)*rampe(onde(t,1,0)+1, .2, 1.8), x=2*onde(t,2)); tourner(tete, z=-4*onde(t,1,.3))
    tambour(cran(t, .3, .78)); tourner(loupe, z=-38*(rampe(t,.05,.15)-rampe(t,.85,.95)))
    for v_ in VOL: tourner(v_, z=-2*abs(onde(t,3)))
    tourner(piece, z=0)
    M = M_tors()
    q = .5*onde(t)
    FORCE[0].pose(M, W=W_(FORCE[0], -.2*q, 0, .2*q)); FORCE[1].pose(M, W=W_(FORCE[1], .2*q, 0, .2*q))
    for i, b in enumerate(FINS):
        u = rampe(t, .1+.4*i, .25+.4*i)-rampe(t, .45+.4*i, .62+.4*i) if i == 0 else rampe(t, .5, .66)-rampe(t, .8, .95)
        b.pose(M, W=W_(b, (1 if i else -1)*1.2*u, -1.4*u, .5*onde(t,2,.3*i)+2.2*u))

def travail(t):
    k = onde(t, 4)                                                     # quatre allers-retours de lime, 18 images chacun
    corps(dz=-.5+.5*abs(onde(t,4)), tz=3.0*onde(t,1,.15), dx=.7*onde(t)); jambes_plantees()
    tourner(piece, z=360/17*(rampe(t,.45,.5)+rampe(t,.95,1.0))*.5*0+(360/17)*(rampe(t,.46,.52)-rampe(t,.94,.99)))
    tourner(cou, z=-20*onde(t,1,.1), x=5+6*onde(t,2,.2)); tourner(tete, z=6+9*onde(t,1,.4)); tourner(loupe, z=0)
    tambour(cran(t, .12, .7, 72))
    M = M_tors()
    s = rampe(t,.0,.06)-rampe(t,.94,1.0)
    a = rampe(t,.45,.49)-rampe(t,.52,.57)                             # l'étau desserre, la roue tourne d'un pas
    for i, b in enumerate(FORCE):
        sg = -1 if i == 0 else 1
        b.pose(M, W=W_(b, sg*(5.5*a)-sg*.5*(1-a), -2.0*a, .3*onde(t,8)*(1-a)+1.5*sg*onde(t,1,.2)*(1-a)), roll=sg*.7*onde(t,1,.2))
    lime, pal = FINS
    u = (lime.outil-lime.W).normalized()
    lime.pose(M, W=W_(lime, -.5*onde(t,1), 0, -.4+3.0*max(0,-k)) + u*8.5*onde(t,4,.25), pole=(-1.35,.3,.85))
    c = max(0, onde(t,2,.1))**.5
    pal.pose(M, W=W_(pal, -2.5+6.0*onde(t,1,.1), 2.5*onde(t,2), 11.0*c-1.0), pole=(1.35,.3,.85))

def marche(t):
    corps(dx=1.1*onde(t,1,.0), dy=.6*onde(t,1,.25), dz=-1.0+.7*abs(onde(t,3)), ry=.9*onde(t,1,.25), tz=1.6*onde(t))
    for i, (cu, ti, pi_, H, K, A, d) in enumerate(JAM):
        h = bas.matrix_world@monde_repos(bas).inverted()@H-H
        patte(cu, ti, pi_, H, K, A, t+i/3., 20, 8, .68, pli=d, bassin=h)
    tourner(tab, z=-88); tourner(cou, x=-3+2*onde(t,3)); tambour(0); tourner(loupe, z=-50)
    M = M_tors()
    for i, b in enumerate(FORCE):
        sg = -1 if i == 0 else 1
        b.pose(M, W=(sg*25, -15+1.5*onde(t,1,.3*i), 92+1.0*onde(t,3)), d=(-sg*.4, -.9, -.1))
    for i, b in enumerate(FINS):
        sg = -1 if i == 0 else 1
        b.pose(M, W=(sg*19, -18+1.2*onde(t,3,.2*i), 132+.8*onde(t,3,.4*i)), d=(-sg*.35, -.25, -.9), pole=(sg*1.25, .55, .75))

def parle(t):
    corps(dz=.4*onde(t,2), tz=3*onde(t)); jambes_plantees()
    tourner(cou, z=9*onde(t), x=-9+4*onde(t,2)); tourner(tete, z=-8)
    tambour(cran(t, .15, .65, 72, .08)); tourner(loupe, z=-55*(rampe(t,.08,.2)-rampe(t,.8,.92)))
    o = max(0, onde(t,5))*max(0, onde(t,1,.0)+.6)
    tourner(VOL[0], z=-30*o); tourner(VOL[1], z=-14*o)
    M = M_tors()
    for i, b in enumerate(FORCE): b.pose(M)
    u = rampe(t,.05,.3)-rampe(t,.75,.98)
    lime, pal = FINS
    pal.pose(M, W=W_(pal, 16*u, -16*u, 13*u+1.0*onde(t,4)*u), d=(pal.dv.lerp(V((-.25,-.5,-.83)), u)), pole=(pal.pole.lerp(V((1,.3,.6)), u)))
    lime.pose(M, W=W_(lime, -6*u, 1*u, 9*u+1.5*onde(t,3)*u), d=(lime.dv.lerp(V((.1,-.3,.95)), u)))

def froid(t):
    q = onde(t)
    corps(dz=-4.5+.3*q, dy=1.0); jambes_plantees()
    tourner(cou, z=3*q, x=24+1*q); tourner(tete, z=14)
    tourner(loupe, z=-20); tambour(36+1.5*max(0,onde(t,2))**4)                                # tambour resté entre deux crans
    for v_ in VOL: tourner(v_, z=0)
    M = M_tors()
    for i, b in enumerate(FORCE):
        sg = -1 if i == 0 else 1
        b.pose(M, W=W_(b, sg*.8, 0, -.8+.2*q))
    for i, b in enumerate(FINS):
        sg = -1 if i == 0 else 1
        b.pose(M, W=(sg*9, -17+.3*q, 116+.3*q+2*(i == 0)), d=(-sg*.9, -.35, -.3), pole=(sg*1.0, .5, .05))   # les bras fins posés à plat sur la poitrine

cycle('repos', 5.5, repos); cycle('marche', 1.1, marche, avance=.294); cycle('travail', 3.0, travail); cycle('parle', 2.6, parle); cycle('froid', 5.0, froid)

_vis_poser()
if os.environ.get('COMPTE'):
    dg = bpy.context.evaluated_depsgraph_get(); D = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT'): me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.calc_loop_triangles(); k = o.name.split('.')[0]; a = D.setdefault(k, [0, 0]); a[0] += len(me.loop_triangles); a[1] += 1
    print(' | '.join(f'{k} {v[0]}/{v[1]}' for k, v in sorted(D.items(), key=lambda q: -q[1][0])[:80]))

exporter(dict(titre='Ajusteur à quatre bras', nom_propre='Vernier', matricule='AJUS 3312', espece='BES-GAB-AJUS', metier='ajusteur de précision', masse_kg=175, resume='Trépied à quatre bras : deux étaux à huile, deux compas à câbles, un marbre de traçage sur la poitrine et cinq lentilles.', fiche='docs/bestiaire/gabarits/ajusteurs-a-quatre-bras.md', voix='anche à deux volets, parle en cotes'), taille=(0, 0, 176), tolerer=('Texte', 'Graduation', 'Trait', 'Brin'))
