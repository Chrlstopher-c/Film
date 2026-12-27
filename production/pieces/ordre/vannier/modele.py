"""Vannier, matricule VANN 2261. Fiche : docs/bestiaire/ordre-et-police/vannier.md
Forme : un outil avant un corps. Un tambour de soixante-quatre clés hérissé derrière la tête, plus haut qu'elle ; une tête en écrou à six pans, basse et en avant ;
une cuve rouge en travers de la poitrine ; un bras droit double, moteur à pistons en étoile et mandrin à trois griffes au ras du sol ; bras gauche maigre au marteau.
Énergie : vapeur de la Veine (suçon) -> cuve -> multiplicateur sous le tambour -> huile 80 bar vers les membres ; batterie -> yeux et doigts."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import meca, random
demarrer('vannier', 'creature', tol=.15); rd = random.Random(2261)
T = Matrix.Translation; ROUGE = 'peinture_rouge'; NOIR = 'fer_noir'; OR = 'laiton'; OS = 'fonte'
pi = math.pi

# ---------------- mode jeu : 62 000 triangles. Vis et rivets fondus par bloc, engrenages en trapèzes, petits congés supprimés
if R['mode'] == 'jeu':
    import base
    def seg(r, n=None): k = int(math.ceil(math.pi/math.acos(max(-.5, 1-R['tol']/max(r, 1e-3))))); k = min(max(k, 5 if r < 1.2 else 7), 40); return max(3, min(k, n) if n else k)
    base.seg = meca.seg = seg; _ar, _dv, _pl, _bo = arrondir, meca._developpante, plaque, boite
    def boite(nom, c, d, mat, biseau=.1, Mx=None, sans=''):
        if biseau > .45: return _bo(nom, c, d, mat, biseau, Mx, sans)
        V = [(i*d[0]/2, j*d[1]/2, k*d[2]/2) for i in (-1,1) for j in (-1,1) for k in (-1,1)]; o = maillage(nom, V, [[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]], mat); C = T(V3(c)); o.matrix_world = Mx@C if Mx is not None else C; return o
    def arrondir(p, b=.05, s=None, ferme=False): return list(p) if b < .5 and not ferme else _ar(p, b, 1, ferme)
    def _dent(m, z, trou=0., **k):
        rp = m*z/2; g = math.pi/z
        L = [[(q*math.cos(a), q*math.sin(a)) for i in range(z) for q, a in ((rp-1.16*m, 2*g*i-g*.55), (rp+m, 2*g*i-g*.3), (rp+m, 2*g*i+g*.3), (rp-1.16*m, 2*g*i+g*.55))]]
        bras = k.get('bras', 0)
        if trou: L.append(cercle(0, 0, trou, 8))
        if bras:
            ro = k.get('jante') or rp-1.16*m-2.2*m; ri = k.get('moyeu') or max(trou*2.4, rp*.2); w = .07*rp+.25*m
            for i in range(bras):
                a0 = 2*np.pi*i/bras; a1 = a0+2*np.pi/bras; L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 5)]+[(ri*math.cos(a), ri*math.sin(a)) for a in np.linspace(a1-min(w/ri, .9*np.pi/bras), a0+min(w/ri, .9*np.pi/bras), 2)])
        return L
    base.arrondir = meca.arrondir = arrondir; meca._developpante = _dent
    def plaque(nom, L, ep, Mx, mat, biseau=.05): return _pl(nom, L, ep, Mx, mat, biseau if biseau >= .3 else 0)
    meca.plaque = plaque; VIS = []
    def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): VIS.append((repere(p, n, (p[0]*7+p[2]*13) % 3.1), r, mat, tete))
    meca.vis = vis
    def _vis_poser():
        for mt in {v[2] for v in VIS}:
            V = []; F = []
            for M_, r, m, t in VIS:
                if m != mt: continue
                k = 4; b = len(V); q = (1.3, 1.1, 1.1)
                for rr, z in ((q[0], -.35), (q[1], q[2])): V += [tuple(M_@V3((r*rr*math.cos(a), r*rr*math.sin(a), r*z))) for a in np.arange(k)*2*np.pi/k]
                F += [[b+i, b+(i+1) % k, b+k+(i+1) % k, b+k+i] for i in range(k)]+[[b+k+i for i in range(k)]]
            maillage('Visserie', V, F, mt, lisse=20)
        VIS.clear()
    _tx = texte
    def texte(txt, Mx, h, mat='encre', ep=.02): o = _tx(txt, Mx@T((0,0,.03)), h, mat, 0); o.data.fill_mode = 'FRONT'; o.data.resolution_u = 1; return o
    meca.texte = texte; _Pris = pris
    class pris(_Pris):
        def __exit__(s, *a): _vis_poser(); super().__exit__(*a)
    def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
        V = []; F = []; a = np.arange(5)*2*np.pi/5
        for p, d in zip(P, N):
            Q = repere(p, d); b = len(V); V += [tuple(Q@V3((r*1.1*math.cos(x), r*1.1*math.sin(x), -r*.25))) for x in a]+[tuple(Q@V3((0,0,r*.5)))]; F += [[b+i, b+(i+1) % 5, b+5] for i in range(5)]
        return maillage(nom, V, F, mat, lisse=80.) if V else None
    def ressort(p, q, rayon, r, n, mat='acier'):
        F = repere(p, V3(q)-V3(p)); L = (V3(q)-V3(p)).length; k = int(n*6); return tuyau('Ressort', [F@V3((rayon*math.cos(t), rayon*math.sin(t), L*t/(2*np.pi*n))) for t in np.linspace(0, 2*np.pi*n, k)], r*1.1, mat, lisse=False, n=3, bouts=False)
    def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
        L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); P = lissage(pts, int(L/(r*3.))*2+1); o = tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.2 if i % 2 else .9 for i in range(len(P))], n=5, bouts=False); collier(P[0], P[2]-P[0], r); collier(P[-1], P[-3]-P[-1], r); return o
    def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
        p = V3(p); ax = V3(axe).normalized(); h = L/2
        tour('Moyeu', [(r*.6,-h),(r*.98,-h+.4),(r*.98,h-.4),(r*.6,h)], repere(p, ax), mat, 14 if r > 4 else 9)
        for s in (1,-1): F = repere(p+ax*s*h, ax*s); tour('Axe', [(r*.6,-.05),(r*.34,r*.12),(0,r*.14)], F, 'acier', 9); couronne_vis(F, r*.5, 5, max(.18, r*.09), -.02)
        if gr: graisseur(p+UZ*r*.84, UZ, max(.3, r*.11))
    def graisseur(p, n, r=.45): tour('Graisseur', [(r*.45,-.2-r*.3),(r*.45,r*.5),(r,r*.7),(r,r*1.3),(r*.6,r*2.4),(0,r*2.7)], repere(p, n), 'laiton', 6)

def anneau(nom, c, d, r0, r1, h, mat, b=.15): return tour(nom, arrondir([(r0,-h/2), (r1,-h/2), (r1,h/2), (r0,h/2)], b, ferme=True), repere(c, d), mat)
def disque(nom, c, d, prof, mat, n=None): return tour(nom, prof, repere(c, d), mat, n)
def boulon_cercle(c, d, R_, n, r, mat='acier', a0=0.):
    couronne_vis(repere(c, d), R_, n, r, 0, mat, a0=a0)
def cle(base, d, L, panneton, roll=0., mat='acier', tige=.55, chainon=False):
    """clé de secteur : tige, béquille en T, panneton à dents. base : bout inséré, d : vers la béquille"""
    base = V3(base); d = V3(d).normalized(); tip = base+d*L
    barre('Tige_cle', base, tip, tige, mat, n=4, bv=0)
    F = repere(tip, d); barre('Bequille_cle', F@V3((-2.6,0,0)), F@V3((2.6,0,0)), tige*.95, NOIR, n=4, bv=0)
    if panneton: boite('Panneton', (1.2,0,0), (2.4,.7,1.6), mat, .08, repere(base+d*1.0, d, roll))
    return tip

# ================= BASSIN ET JAMBES
H = lambda s: V3((19*s, 6, 72)); K = lambda s: V3((30*s, -13, 44)); A = lambda s: V3((31*s, 2, 13))
bas = pivot('bassin', (0, 6, 74))
with pris(bas):
    boite('Coffre_bassin', (0,6,73), (26,20,14), OS, 2.2)
    boite('Ceinture', (0,6,80.6), (36,25,3), NOIR, .8)
    boite('Panneau_bassin', (0,-4.6,73), (17,1.2,10), ROUGE, .4)
    for x in (-7,7):
        for z in (69,77): vis((x,-5.4,z), -UY, .6)
    plaque_id((0,-5.4,73), -UY, [('VANN 2261', 1.5), ('PROPRIÉTÉ DE LA FONDERIE', .75)], 13, 5.2)
    barre('Axe_hanche', (-27,6,72), (27,6,72), 2.6, 'acier_poli')
    for s in (1,-1):
        disque('Moyeu_hanche', (23.5*s,6,72), UX*s, arrondir([(0,-1.5),(7.4,-1.5),(8,0),(7.4,3.4),(5,4.4),(0,4.4)], .5), OR)
        boulon_cercle((27.8*s,6,72), UX*s, 5.4, 6, .45)
        graisseur((23.5*s,6,79.8), UZ, .7)
    # anneau du suçon de Veine : flexible annelé enroulé à la taille, sous toile goudronnée
    sp = []
    for i in range(64):
        a = 2*pi*i/22; k = i/63; R_ = 22+1.2*math.sin(i*1.7)
        sp.append((R_*math.cos(a+pi/2), 6+16.5*math.sin(a+pi/2), 84.5-4.6*k+.6*math.sin(a*2)))
    tuyau('Sucon', sp, 1.6, 'toile', rayons=[1.0 if i % 4 else 1.22 for i in range(len(sp))], n=7)
    bout = sp[-1]
    flexible([bout, (20,-9,77), (21,-14,72), (20,-17,66)], 1.7, 'toile')
    for q_ in ((20.3,-11,75),(20.4,-16,69)): anneau('Frette_sucon', q_, (0,-1,-.6), 1.5, 2.4, 1.0, 'laiton_mat', .1)
    c = V3((20,-17,63))
    disque('Etrier', c, -UZ, [(2.2,-2.6),(2.6,-1.6),(2.6,.4),(1.4,1),(1.4,2.4),(0,2.4)], OR, 14)
    plaque('Machoires_etrier', [arrondir([(-3.6,1.6),(3.6,1.6),(3.6,-4),(2.2,-4),(2.2,-.6),(-2.2,-.6),(-2.2,-4),(-3.6,-4)], .5, ferme=True)], 1.4, base3(c+V3((0,0,-3)), UX, -UY), NOIR, .2)
    barre('Vis_etrier', c+V3((0,0,-7.8)), c+V3((0,0,-1.6)), .5, 'acier_poli'); barre('Poignee_etrier', c+V3((-2,0,-7.8)), c+V3((2,0,-7.8)), .4, NOIR)
    vapeur((20,-17,57), (0,-.3,-1), .15, .03, .25, genre='goutte', rythme=.4)
    ancre('prise_vapeur', (20,-17,58), -UY)

cu, ti, pied_ = {}, {}, {}
for s in (1,-1):
    h, k, a = H(s), K(s), A(s); neuf = s > 0
    cu[s] = pivot('cuisse_'+'gd'[s < 0], h, bas); ti[s] = pivot('tibia_'+'gd'[s < 0], k, cu[s]); pied_[s] = pivot('pied_'+'gd'[s < 0], a, ti[s])
    d = (k-h).normalized()
    with pris(cu[s]):
        tourillon(h, UX, 6.6, 9, OR)
        for x in (3.8,-3.8): longeron(h, k, UX, 6.6, 5.6, 1.6, x, NOIR, 2)
        barre('Os_cuisse', h+d*4, k-d*4, 5.4, ROUGE if s < 0 else 'tole', .3)
        for t in (7, 22): anneau('Frette', h+d*t, d, 5.1, 6.4, 2.6, OR)
        boite('Oreille_cuisse', (0,0,0), (3,4,5), OS, .4, base3(h+d*11+V3((0,6,0)), UX, d))
        for t in (7,22): vis(h+d*t+V3((s*6.3,0,0)), UX*s, .55)
    e = (a-k).normalized()
    with pris(ti[s]):
        tourillon(k, UX, 5.6, 10.6, OS)
        disque('Rotule', k+UY*-3.2, -UY, [(0,0),(4.4,.1),(3.8,1.8),(2,2.8),(0,3)], 'tole', 14)
        for x in (4,-4): longeron(k, a, UX, 5.4, 4.4, 1.5, x, NOIR, 2)
        barre('Os_tibia', k+e*5, a-e*4, 4.2, 'acier', .3)
        tour('Guetre', arrondir([(4.4,8),(6.2,9.5),(7.2,14),(8.4,24),(9.2,27),(8.4,28.4)], .5), repere(k, e), ROUGE if s > 0 else 'tole_rouillee', 14)
        for t in (12, 20, 27): anneau('Collier_guetre', k+e*t, e, 6.2 if t == 12 else 7.6, {12: 8.0, 20: 8.9, 27: 10.0}[t], 1.6, OR)
        for t in (15, 23): 
            for s2 in (1,-1): vis(k+e*t+V3((s2*(8.3 if t > 20 else 7.5),0,0)), UX*s2, .5)
    verin(h+d*11+V3((0,8,0)), k+e*13+V3((0,7.5,0)), 4.6, 2.2, .5, OR, False, pivots=(cu[s], ti[s]))
    with pris(ti[s]): boite('Oreille_tibia', (0,0,0), (3,6,4), OS, .3, base3(k+e*13+V3((0,4.6,0)), UX, e))
    with pris(pied_[s]):
        x = a.x
        boite('Semelle', (x,-2,2.2), (19,30,4.4), OS, 1.0)
        boite('Dessus_pied', (x,-4,6), (15,22,3.6), NOIR, 1.2)
        for i in range(5): boite('Crampon', (x,-14.6+i*6.4,.6), (19.8,2.2,1.2), 'acier', .2)
        for xx in (-7.6,7.6):
            for yy in (-13,-2,9): vis((x+xx,yy,4.4), UZ, .55)
        boite('Butee_avant', (x,-15.8,5), (15,3,4.2), OR, .9)
        for xx in (-4.8,4.8): plaque('Chape_cheville', [arrondir([(-6,0),(7,0),(3.6,9.4),(1.6,11),(-1.6,11),(-3,9)], .8, ferme=True)], 1.4, base3((x+xx,1,4.6), UY, UX), NOIR, .25)
        barre('Axe_cheville', (x-6.6,2,13), (x+6.6,2,13), 1.6, 'acier_poli')
        for s2 in (1,-1): disque('Joue_cheville', (x+5.8*s2,2,13), UX*s2, [(0,0),(3,0),(2.6,1),(0,1.3)], OR, 10)
        ressort((x,6.4,7.4), (x,3.4,12.6), 2.0, .4, 5)

# ================= TRONC
tr = pivot('tronc', (0,6,84))
with pris(tr):
    disque('Embase_tronc', (0,6,82.5), UZ, arrondir([(0,-1),(15,-1),(16,.8),(14,2.6),(9,2.8),(9,6),(0,6)], .4), OS, 24)
    for x in (-9,9):
        barre('Montant_cage', (x,11,85), (x*1.25,12,156), 1.9, NOIR, .4)
    barre('Montant_avant', (-15,-3,86), (-15,-3,122), 1.6, NOIR, .3); barre('Montant_avant', (15,-3,86), (15,-3,122), 1.6, NOIR, .3)
    for z in (87, 120, 155):
        boite('Traverse_cage', (0,11.6,z), (26,3.2,3.6), NOIR, .6)
        for x in (-11,0,11): vis((x,9.8,z), -UY, .55)
    boite('Poutre_epaules', (0,1,118.5), (67,8,7.6), OS, 1.4)
    for x in (-27,-18,18,27): vis((x,-3.2,118.5), -UY, .65)
    # CUVE de 20 kg d'eau : virole rouge en travers, fonds bombés
    F = repere((-27,-9,101), UX)
    tour('Cuve', arrondir([(0,-4),(9,-3.2),(14,-1.4),(16,1),(16,53),(14,55.4),(9,57.2),(0,58)], 1.6), F, ROUGE, 34)
    for z in (1.6, 26, 29, 52.4): tour('Virole', arrondir([(15.8,z-1.1),(16.7,z-1.1),(16.7,z+1.1),(15.8,z+1.1)], .2, ferme=True), F, OR, 34)
    for z, n in ((3.8,22),(50.4,22),(23.6,20),(31.4,20)):
        ang = np.arange(n)*2*pi/n; rivets([F@V3((16.2*math.cos(a), 16.2*math.sin(a), z)) for a in ang], [F.to_3x3()@V3((math.cos(a), math.sin(a), 0)) for a in ang], .65, 'bronze')
    anneau('Cerce_fond', F@V3((0,0,56.6)), UX, 8.6, 11.2, 1.8, OR, .3)
    disque('Trou_de_poing', F@V3((0,0,57.2)), UX, [(0,0),(6.4,0),(6.4,1.4),(5,2),(0,2.2)], OS, 18)
    boulon_cercle(F@V3((0,0,58.8)), UX, 5.2, 6, .6)
    barre('Etrier_fond', F@V3((-7,0,59.6)), F@V3((7,0,59.6)), 1.0, 'acier_poli'); barre('Vis_fond', F@V3((0,0,57.6)), F@V3((0,0,60.4)), 1.1, OR)
    for x in (-18,18):
        anneau('Sangle_cuve', (x,-9,101), UX, 16, 17.4, 4, NOIR)
        for z in (89.4,112.6): boite('Patte_cuve', (x,3,z), (5,10,2.6), NOIR, .5)
    # rustine de forge sur le flanc droit de la cuve
    Mr = base3((-14,-24.9,103), UX, -UY)
    plaque('Rustine', [arrondir([(-7,-5.5),(7.6,-6),(7,5),(-6.4,5.8)], 1.2, ferme=True)], .9, Mr, 'zinc', .15)
    for x,y in ((-5.8,-4.4),(0,-4.8),(6,-4.6),(5.6,3.6),(0,4),(-5.4,4.4)): vis(Mr@V3((x,y,.6)), -UY, .5, 'bronze')
    # manomètre de poitrine, gros : un canal d'expression
    Mm = repere((7,-25.6,103), -UY)
    disque('Col_mano', (7,-24,103), -UY, [(6.6,0),(6.6,3),(4,3.4),(0,3.4)], OR, 20)
    cadran(repere((7,-26.6,103), -UY), 6.0, 10, 8, 5.2, 20, animer=(.04, 2.0))
    conduite([(7,-25,108), (7,-25,117), (14,-20,118), (14,-4,118)], .7, 'cuivre', coude=1.8)
    # niveau à verre
    for z in (95, 111): disque('Robinet_niveau', (23,-23,z), -UY, [(1.3,0),(1.3,2.4),(1.8,2.8),(1.8,4),(0,4)], OR, 10)
    barre('Verre_niveau', (23,-26,96), (23,-26,110), .9, 'verre_ambre', 0)
    barre('Garde_niveau', (24.5,-25.4,95), (24.5,-25.4,111), .35, OR); barre('Garde_niveau', (21.5,-25.4,95), (21.5,-25.4,111), .35, OR)
    # soupape à levier sur la cuve (R-M10) et sifflet
    b = V3((-22,-9,116.6))
    disque('Soupape', b, UZ, [(2.6,-1),(2.6,1.5),(1.6,2),(1.6,4),(2.4,4.4),(2.4,6),(.8,6.4),(.8,8),(0,8)], OR, 14)
    barre('Levier_soupape', b+V3((-1,0,7)), b+V3((-10,0,6.4)), .45, 'acier'); disque('Contrepoids_soupape', b+V3((-9.6,0,4.4)), UZ, [(0,0),(1.8,.4),(1.8,2.6),(.6,3.4),(0,3.4)], OS, 12)
    vapeur(b+V3((0,0,9)), (-.3,-.1,1), .25, .06, 1.0, rythme=.12)
    # boîte à batterie en sous-cuve, côté gauche, avec sa porte à hublot
    boite('Batterie', (15,-15,87.5), (20,12,9.6), 'tole', .8); boite('Couvercle_batterie', (15,-15,93), (21,13,1.6), NOIR, .4)
    for x in (9,21): 
        barre('Borne', (x,-20.6,93.6), (x,-20.6,96), 1.0, 'cuivre'); anneau('Isolateur', (x,-20.6,94), UZ, .8, 1.9, 1.2, 'porcelaine')
    plaque_id((15,-21.3,87.5), -UY, [('BATTERIE 6 V', 1.0), ('NE PAS NOYER', .7)], 14, 4)
    ancre('prise_courant', (15,-22,94), -UY)
    # raccord de prise au réservoir de la chaîne d'épreuve
    conduite([(19,-22,100),(27,-22,96),(27,-16,85),(20,-10,83)], 1.1, 'cuivre', coude=2)
    robinet((27,-19,90), (0,.5,-1), (1,0,0), .9)
    # MULTIPLICATEUR visible à l'arrière, sous le tambour
    boite('Bloc_pompe', (0,20,88.5), (30,9,14), OS, 1.0)
    for z in (84,87,90,93): boite('Ailette', (-10,25.3,z), (8,2,.7), OS, .15)
    E = repere((-4,30,89), (0,1,0))
    axes, w = train('Multi', E, [(.4,14,38,pi*.0),(.4,14,30,pi*1.12)], 1.1, ('laiton','laiton_mat'), 1.7)
    for a_ in axes[1:]: q = a_.translation; barre('Moyeu_train', (q.x,29,q.z), (q.x,34,q.z), 1.0, 'bronze', 0)
    for a_ in axes: q = a_.translation; barre('Palier', (q.x,24,q.z), (q.x,31,q.z), 1.8, 'bronze', .3)
    q = axes[-1].translation
    disque('Pompe_huile', (q.x,29,q.z), UY, [(0,0),(4,0),(4,2),(5,2.6),(5,5),(0,5.6)], 'bronze', 18); boulon_cercle((q.x,34.6,q.z), UY, 3.8, 6, .45)
    conduite([(13,22,95),(20,20,100),(22,14,112),(25,6,118)], .9, 'cuivre', coude=3)
    conduite([(-13,22,95),(-20,19,101),(-23,13,112),(-29,6,117)], 1.3, 'cuivre', coude=3)
    conduite([(10,22,82),(13,16,80),(13,9,79)], 1.0, 'cuivre', coude=2)
    ancre('interaction', (0,-30,95), -UY, action='graisser')
    # cheminée d'échappement à côté du tambour
    conduite([(13,20,93),(36,26,104),(40,40,122),(41,40,132),(41,40,171)], 2.3, 'tole', ecrous=False, coude=4)
    for z in (135, 150, 165): anneau('Bride_echapt', (41,40,z), UZ, 2.3, 3.3, 1.2, OR)
    disque('Chapeau', (41,40,171), UZ, [(2.2,-.6),(3.6,2),(3.6,3),(0,4.8)], NOIR, 16)
    vapeur((41,40,176), (.2,.3,1), .7, .14, 1.4, rythme=.8)
    barre('Ancrage_echapt', (38,30,126), (16,14,122), .8, NOIR)

# ---- berceau du tambour, sur la cage dorsale
C_T = V3((0,33,142))
with pris(tr):
    for y in (10.8, 56.6):
        for s in (1,-1):
            a = V3((s*13,y,104)); barre('Bras_berceau', a, (s*3,y,139), 1.7, NOIR, .3)
        plaque('Palier_berceau', [arrondir([(-6,-6),(6,-6),(5,6),(-5,6)], 2.5, ferme=True), cercle(0,0,2.7,14)], 2.6, base3((0,y,142), UX, -UY), OS, .5)
        for x in (-3.6,3.6): vis((x,y-1.4 if y < 20 else y+1.4,146), -UY if y < 20 else UY, .65)
    boite('Longeron_berceau', (0,33,102.5), (28,48,3.6), NOIR, .8)
    for x in (-12,12): vis((x,56,104.4), UZ, .7)
    boite('Selle', (0,33,97.8), (10,12,7), OS, .8)

# ---- le tambour : deux flasques, 64 clés sur deux rangs de 32, roue de 96 dents
tb = pivot('tambour', C_T, tr, UY)
with pris(tb):
    barre('Axe_tambour', (0,8,142), (0,61,142), 2.5, 'acier_poli', .3)
    for y in (15.5, 50.5):
        plaque('Flasque', [cercle(0,0,32.5,48)]+[[(r*math.cos(a), r*math.sin(a)) for a, r in ((b+.19,13),(b+.19,27),(b+1.05-.19,27),(b+1.05-.19,13))] for b in np.arange(6)*pi/3], 1.8, base3((0,y,142), UX, -UY), NOIR if y < 30 else 'acier', .3)
        anneau('Jante', (0,y,142), UY, 31.2, 33.4, 2.6, OR, .4)
        a_ = np.arange(24)*2*pi/24; rivets([V3((32.3*math.cos(a), y+(-1.4 if y < 30 else 1.4), 142+32.3*math.sin(a))) for a in a_], [V3((0,-1 if y < 30 else 1,0))]*24, .6, 'bronze')
        anneau('Moyeu_flasque', (0,y,142), UY, 2.5, 7.4, 3.2, OR)
        boulon_cercle((0,y+(-1.7 if y < 30 else 1.7),142), UY if y > 30 else -UY, 5.2, 6, .55)
    barre('Entretoise_1', (0,15.5,132), (0,50.5,132), 1.4, NOIR); barre('Entretoise_2', (-9,15.5,148), (-9,50.5,148), 1.4, NOIR); barre('Entretoise_3', (9,15.5,148), (9,50.5,148), 1.4, NOIR)
    tour('Virole_tambour', [(27.2,-7.0),(28.6,-6.6),(28.6,6.6),(27.2,7.0),(26.4,6.6),(26.4,-6.6),(27.2,-7.0)], repere((0,33,142), UY), 'tole', 40)
    for y in (27.6, 38.4):
        a_ = np.arange(30)*2*pi/30; rivets([V3((28.7*math.cos(a), y, 142+28.7*math.sin(a))) for a in a_], [V3((math.cos(a),0,math.sin(a))) for a in a_], .55, 'bronze')
    for i in range(3):
        a = 2.2+i*1.9; texte('%02d' % (37+i*3), base3((28.9*math.cos(a), 33, 142+28.9*math.sin(a)), UY, V3((math.cos(a),0,math.sin(a)))), 3.4, 'email_blanc')
    anneau('Cercle_fourreaux', (0,23,142), UY, 28.6, 29.8, 2.0, NOIR); anneau('Cercle_fourreaux', (0,43,142), UY, 28.6, 29.8, 2.0, NOIR)
    vides = {(0,5), (1,13), (1,14), (0,22)}
    for j, y in enumerate((23.6, 42.4)):
        for i in range(32):
            a = 2*pi*(i+.5*j)/32+.03; u = V3((math.cos(a), 0, math.sin(a)))
            base_ = V3((0,y,142))+u*26.5; bout_ = V3((0,y,142))+u*34.2
            tube_ = repere(base_, u)
            tour('Fourreau', [(1.55,0),(1.55,7.0),(2.0,7.2),(2.0,8.3),(.45,8.3)], tube_, 'bronze' if (i+j) % 7 else 'cuivre', 7)
            if (j,i) in vides:
                disque('Bouchon_plomb', bout_, u, [(1.4,-.2),(1.2,.6),(0,.8)], 'zinc', 7); continue
            L = 9.5+5.6*((i*7+j*3) % 5)/4+(2.2 if i % 8 == 0 else 0)
            tip = cle(base_+u*4, u, L+3.6-0, False, mat='acier' if (i*3+j) % 11 else 'laiton_mat')
            if (i+2*j) % 6 == 0: anneau('Bague_couleur', bout_+u*2.4, u, .5, 1.25, 1.4, ('email_blanc','email_bleu',ROUGE)[(i+j) % 3], .1)
    # numéros repeints sur la jante arrière
    for i, n in enumerate((4, 12, 20, 28)):
        a = i*pi/2+.3; texte('%02d' % n, base3((28.6*math.cos(a), 51.5, 142+28.6*math.sin(a)), -UX, UY), 3.2, 'email_blanc')
    # plombs et chaînettes aux clés du bas
# roue 96 dents et pignon 12 (module 4 mm, entraxe 216 mm) sur la flasque arrière
MW = base3((0,53.4,142), -UX, UY)
with pris(tb): roue('Roue_tambour', .4, 96, 1.7, MW, OR, trou=2.6, bras=6, moyeu=6.5, jante=15.4)
MP, fp = engrener(MW, .4, 96, 12, -pi/2)
pig = pivot('pignon_tambour', MP.translation, tr, UY)
with pris(pig):
    roue('Pignon_tambour', .4, 12, 2.4, MP@Matrix.Rotation(fp,4,'Z'), 'acier', trou=.9)
with pris(tr):
    barre('Arbre_pignon', (0,44,120.4), (0,56.4,120.4), 1.0, 'acier_poli')
    boite('Palier_pignon', (0,56.8,120.4), (8,2.4,6), OS, .6)
    for x in (-2.8,2.8): vis((x,58.2,120.4), UY, .6)
    disque('Moteur_tambour', (0,44.5,120.4), -UY, [(0,0),(4.2,0),(4.2,7.4),(3,8.6),(0,8.6)], NOIR, 16)
    flexible([(0,38,120.4),(-5,32,112),(-11,23,99)], .8)
    boite('Support_moteur', (0,41,111), (6,7,14), NOIR, .5)
    cadran(repere((8.4,58.0,126), UY), 3.0, 64, 56, 17, 16)

# ---- bâche roulée et sanglée sous le tambour, à l'arrière
with pris(tr):
    Fb = repere((-18,54,98), UX)
    tour('Bache', arrondir([(0,0),(4.4,.2),(5.6,3),(5.3,18),(5.8,33),(4.4,36),(0,36)], 1.2), Fb, 'toile', 16)
    for x in (-9,9): anneau('Sangle_bache', (x,54,98), UX, 5.5, 6.2, 1.8, OR, .2)

# ================= TÊTE : un écrou à six pans, qui écoute et surveille
cou = pivot('cou', (0,-3,124), tr)
with pris(cou):
    barre('Col', (0,-2,121), (0,-17,129), 4.2, NOIR, .5); anneau('Bague_col', (0,-9,124.7), (0,-15,8), 4.2, 5.8, 2.4, OR)
    for x in (-6,6): flexible([(x,3,122),(x*1.3,-6,130),(x,-18,131)], .55)
tete = pivot('tete', (0,-18,130), cou)
_av = set(bpy.data.objects)
with pris(tete):
    HC = V3((0,-23,135)); FH = repere(HC, -UY, pi/6)
    tour('Calotte', arrondir([(0,-10),(10,-10),(14.4,-7),(14.4,5),(12.4,7.2),(11,7.2)], 1.0), FH, NOIR, 6)
    tour('Jonc_ecrou', arrondir([(11.0,6.8),(12.6,7.2),(12.6,8.6),(10.2,8.8)], .3, ferme=True), FH, OR, 6)
    disque('Face', HC+V3((0,-6.6,0)), -UY, [(0,0),(11.6,0),(11,1.4),(0,1.4)], OS, 28)
    for i in range(6):
        a = i*pi/3+pi/6; vis(HC+V3((12*math.cos(a),-8.8,12*math.sin(a))), -UY, .75, 'bronze')
    # un grand œil à gauche, un petit à droite (greffé, cerclé de cuivre)
    yeux = []
    for x, z, r, m in ((3.8, 2.8, 4.5, OR), (-6.0, 1.0, 2.7, 'cuivre')):
        c = HC+V3((x,-8.3,z)); L = repere(c, -UY)
        tour('Fut_oeil', arrondir([(r*1.28,0),(r*1.28,1.8),(r*1.05,2.2),(r*1.05,3.6),(r*1.18,4),(r*1.0,4.4),(r*.86,4),(r*.86,2.2),(r*.8,1.6)], .2), L, m, 22)
        tour('Fond_oeil', [(r*.9,2.0),(0,2.0)], L, 'trou', 16)
        tour('Iris', [(r*.6,1.8),(r*.6,2.1),(r*.3,2.4),(0,2.5)], L, 'laiton_mat', 12); tour('Pupille', [(r*.3,2.35),(r*.2,2.75),(0,2.8)], L, 'lampe', 10); tour('Halo', [(r*.78,1.7),(r*.78,2.4),(r*.62,2.2)], L, 'lueur', 16)
        tour('Lentille', [(r*.9*math.sin(t), 3.3+r*.28*math.cos(t)) for t in np.linspace(1.5,0,5)], L, 'verre', 16)
        yeux.append((c,r))
    c0, r0 = yeux[0]
    ancre('regard', c0+V3((0,-5,0)), -UY)
    lampe(c0+V3((0,-7,0)), 40, (1.,.62,.26), 5, d=(0,-1,-.35), angle=100, groupe='logis')
    # arcade-visière de fer sur les deux yeux, inégale
    for x, z, l, a_ in ((3.8, 8.6, 12.4, -.14), (-6.0, 4.8, 8.4, .26)):
        boite('Arcade', (0,0,0), (l,5.2,2.0), OR if x > 0 else NOIR, .5, T(HC+V3((x,-10.2,z)))@Matrix.Rotation(a_,4,'Y')@Matrix.Rotation(-.18,4,'X'))
    # entrée de serrure carrée et volets de voix
    boite('Sommier_voix', (0,-31.6,126.6), (14,3,7), OR, .8)
    boite('Fond_voix', (0,-33.05,126.6), (12.4,.5,5.6), 'trou', .05)
    for x, z in ((0,132.6),): boite('Entree_cle', (x,-31.6,z), (2.6,1.2,2.6), 'acier_poli', .2); boite('Trou_cle', (x,-32.3,z), (1.3,.3,1.3), 'trou', .02)
    vapeur((0,-34,126), (0,-1,-.2), .3, .04, .5, rythme=.35)
    # cornet d'écoute, tempe gauche ; lampe de service sous grille, tempe droite
    g = repere((13.4,-23,135), V3((1,-.1,.15)))
    tour('Cornet', arrondir([(1.6,-1),(1.6,1.4),(2.2,2.4),(4.2,4.8),(4.8,5),(4.4,5.4),(2.0,3.4),(0,3)], .15), g, 'cuivre', 18)
    disque('Oreillon', (-11.8,-22,136), -UX, [(4,-.6),(4,1.4),(3,2.2),(0,2.2)], OR, 16); boulon_cercle((-14,-22,136), -UX, 2.6, 6, .35)
    # crête : bride de manomètre
    for x in (-5.4,5.4): boite('Crete', (x,-19,147), (2.4,8,3.4), OR, .6)
    barre('Barre_crete', (-7,-19,148.6), (7,-19,148.6), .9, 'acier_poli')

# tête agrandie (la clé de l'allure : un écrou qu'on lit de loin)
KT = 1.25; HK = V3((0,-23,135)); SK = T(HK)@Matrix.Scale(KT,4)@T(-HK)
bpy.context.view_layer.update()
for o in set(bpy.data.objects)-_av:
    if o.parent == tete: o.matrix_world = SK@o.matrix_world
bpy.context.view_layer.update()
# paupières de tôle : deux volets mobiles, inégaux
paup = []
for x, z, r, m in ((3.8,2.8,4.5,OR),(-6.0,1.0,2.7,'cuivre')):
    c = HK+V3((x,-8.3-5.0,z)); h_ = c+V3((0,0,r*1.15)); pv_ = pivot('paupiere', SK@h_, tete, UX)
    with pris(pv_):
        G = [(r*1.12*math.cos(a), r*1.12*math.sin(a)*.82-r*1.15+r*1.15) for a in np.linspace(0,pi,9)]
        plaque('Paupiere', [[(p[0], p[1]) for p in G]+[(-r*1.12,-r*.12),(r*1.12,-r*.12)]], .7, SK@base3(c+V3((0,0,r*.34)), UX, -UY), 'tole' if r < 3 else NOIR, .1)
        barre('Axe_paupiere', SK@V3((c.x-r*1.3, c.y+.45, c.z+r*1.12)), SK@V3((c.x+r*1.3, c.y+.45, c.z+r*1.12)), .45, 'acier_poli', 0)
    with pris(tete):
        # glissieres des paupieres, scellees dans l'ecrou
        for sx in (-1.3, 1.3):
            x_ = c.x+r*sx; z0, z1 = c.z-r*.7, c.z+r*1.35
            barre('Glissiere_paupiere', SK@V3((x_, c.y+.45, z0)), SK@V3((x_, c.y+.45, z1)), .45, 'fer_noir', 0)
            barre('Scellement', SK@V3((x_, c.y+.45, z1-.3)), SK@V3((x_, HK.y-7.0, z1-.3)), .55, 'fer_noir', 0)
    paup.append(pv_)
def paupieres(f):
    for i, p in enumerate(paup): tourner(p, z=0, x=0); placer(p, dz=-f*(4.5 if i == 0 else 2.7)*1.9)

# volets de voix mobiles
volets_ = []
for i, x in enumerate((-4.8,-2.4,0,2.4,4.8)):
    v = pivot('volet_%d' % i, SK@V3((x,-33.3,129)), tete, x=None)
    with pris(v): boite('Volet', SK@V3((x,-33.3,126.6)), (1.4*KT,.5,5.0*KT), 'laiton_mat', .12)
    volets_.append(v)

# ================= ÉPAULES ET BRAS DROIT (l'énorme) : côté -X
SD = V3((-37,-3,118)); ED = V3((-48,0,82)); WD = V3((-45,-22,49)); TD = V3((-43,-36,17))
SG = V3((36,-3,117)); EG = V3((41,2,92)); WG = V3((41,-22,78))
with pris(tr):
    disque('Roulement_epaule', (-30,-3,118), -UX, arrondir([(0,0),(11.4,0),(12,1.2),(11.4,4),(9,4.4),(9,6),(0,6)], .5), OS, 30)
    boulon_cercle((-34.6,-3,118), -UX, 10.2, 10, .6)
    anneau('Couronne_epaule', (-33,-3,118), UX, 11.4, 13.4, 2.0, OR, .3)
    disque('Epaule_g', (31,-3,117), UX, arrondir([(0,0),(7,0),(7,3.6),(5,4.4),(0,4.4)], .4), OS, 20); boulon_cercle((35.2,-3,117), UX, 5.2, 6, .5)
    graisseur((-31,-3,130), UZ, .9)
bd = pivot('bras_d', SD, tr); cd = pivot('coude_d', ED, bd); pd = pivot('poignet_d', WD, cd)
u = (ED-SD).normalized(); Lu = (ED-SD).length
with pris(bd):
    tourillon(SD, UX, 10, 11, OR, n=8)
    for s2 in (1,-1): longeron(SD, ED, UX, 8.6, 7.4, 1.8, s2*6.2, NOIR, 3)
    tour('Fourreau_bras', arrondir([(0,3),(8.6,3),(10.4,5),(10.4,Lu-8),(8.6,Lu-6),(0,Lu-6)], 1.0), repere(SD, u), ROUGE, 24)
    for t in (7, 18, 29): anneau('Frette_bras', SD+u*t, u, 10.2, 11.5, 2.4, OR, .3)
    for t in (12.4, 23.6):
        for i in range(8): a = i*pi/4; F = repere(SD+u*t, u); vis(F@V3((10.3*math.cos(a), 10.3*math.sin(a), 0)), F.to_3x3()@V3((math.cos(a), math.sin(a), 0)), .5, 'bronze')
    boite('Oreille_verin', (0,0,0), (3,6,8), OS, .5, base3(SD+u*9+V3((0,11,0)), UX, u))
# train 12 / 48, module 2 mm, entraxe 60 : à l'air sur la face avant du bras, là où le quartier le voit
MB1 = base3(SD+u*14+V3((0,-13.6,0)), UX, -UY)
MB2, f2 = engrener(MB1, .2, 48, 12, math.atan2(u.z, u.x))
q1, q2 = MB1.translation, MB2.translation
pt48 = pivot('roue_bras', q1, bd, -UY); pt12 = pivot('pignon_bras', q2, bd, -UY)
with pris(bd):
    dq = q2-q1; lq = dq.length
    plaque('Platine_train', [capsule(lq, 6.4, 3.0)], 1.2, base3(q1+V3((0,1.7,0)), dq.normalized(), -UY), NOIR, .3)
    anneau('Cerce_platine', q1+V3((0,1.2,0)), UY, 5.6, 6.8, 1.0, OR, .2)
    for q, r_ in ((q1, 1.0), (q2, .7)):
        barre('Arbre_train', (q.x,q.y+9,q.z), (q.x,q.y-1.6,q.z), r_, 'acier_poli')
    for k_ in (2.3, 3.6, 4.9):
        vis(q1+V3((5.8*math.cos(k_), 1.1, 5.8*math.sin(k_))), -UY, .5, 'bronze')
with pris(pt48):
    roue('Roue_bras', .2, 48, 1.8, MB1, OR, trou=1.0, bras=5)
    disque('Chapeau', q1+V3((0,-.9,0)), -UY, [(0,0),(1.8,0),(1.5,1),(0,1.2)], 'bronze', 10)
with pris(pt12):
    roue('Pignon_bras', .2, 12, 2.4, MB2@Matrix.Rotation(f2,4,'Z'), 'acier', trou=.45)
    disque('Chapeau', q2+V3((0,-1.2,0)), -UY, [(0,0),(.8,0),(.6,.6),(0,.7)], 'bronze', 8)
verin(SD+u*9+V3((0,12,0)), ED+(WD-ED).normalized()*11+V3((0,10,-2)), 6.4, 3, .5, OR, False, pivots=(bd, cd))
u2 = (WD-ED).normalized(); L2 = (WD-ED).length
with pris(cd):
    tourillon(ED, UX, 8, 15, OR, n=8)
    boite('Oreille_coude', (0,0,0), (3,5,5), OS, .5, base3(ED+u2*11+V3((0,-5,3)), UX, u2))
    tour('Avant_bras', arrondir([(0,3),(7,3),(8.4,5),(8.4,L2-7),(5.6,L2-4),(4.4,L2-3),(4.4,L2+1),(0,L2+1)], 1.0), repere(ED, u2), NOIR, 20)
    # moteur à huile à pistons en étoile autour du fourreau : la masse du bras
    Fm_ = repere(ED+u2*20, u2)
    tour('Carter_moteur', arrondir([(8.2,-9),(11,-8),(11,8),(8.2,9)], .8), Fm_, ROUGE, 24)
    for z in (-8.6,8.6): anneau('Bride_carter', Fm_@V3((0,0,z)), u2, 10.4, 12.4, 1.8, OR, .3)
    for i in range(5):
        a = 2*pi*i/5+pi/2; d_ = Fm_.to_3x3()@V3((math.cos(a), math.sin(a), 0)); o_ = Fm_@V3((0,0,0))+d_*10.4
        tour('Cylindre', arrondir([(0,0),(3.8,0),(3.8,6.2),(4.5,6.5),(4.5,7.6),(3.2,8),(0,8)], .25), repere(o_, d_), 'bronze', 14)
        for h_ in (2.0,4.2): anneau('Nervure', o_+d_*h_, d_, 3.6, 4.6, .7, OS, .1)
        conduite([o_+d_*7.6, o_+d_*9.4+u2*2, ED+u2*29+d_*11, ED+u2*31+d_*5.6], .55, 'cuivre', ecrous=False, coude=1.2)
    anneau('Collecteur', ED+u2*31, u2, 5.2, 7, 2.4, 'bronze', .4)
    disque('Joint_tournant', ED+u2*(L2-7), u2, [(7,0),(8.4,1),(8.4,3),(6,3.6),(0,3.6)], OR, 22)
    boulon_cercle(ED+u2*(L2-3.2), u2, 6.4, 8, .5)
    vapeur(ED+u2*(L2-3)+V3((0,-6,-4)), (0,0,-1), .05, .02, .15, genre='goutte', rythme=.25)
# POIGNET : arbre, régulateur à boules (96/12 module 1 mm), mandrin à trois griffes
ax = (TD-WD).normalized()
with pris(pd):
    tour('Arbre_poignet', arrondir([(0,0),(4.6,0),(4.6,9),(3.2,10),(3.2,13),(0,13)], .5), repere(WD, ax), NOIR, 20)
    anneau('Bague_poignet', WD+ax*3, ax, 4.4, 6.2, 3, OR, .3)
    # mandrin
    _av_m = set(bpy.data.objects)
    Fn = repere(WD+ax*12.4, ax)
    tour('Mandrin', arrondir([(0,0),(8,0),(11.4,2),(11.4,7.6),(10,9),(3.2,9),(3.2,7.4),(0,7.4)], .6), Fn, OS, 30)
    for z in (2.6,7): anneau('Frette_mandrin', Fn@V3((0,0,z)), ax, 11.0, 12.2, 1.3, OR if z < 5 else NOIR, .2)
    a_ = np.arange(14)*2*pi/14; rivets([Fn@V3((11.5*math.cos(a), 11.5*math.sin(a), 4.8)) for a in a_], [Fn.to_3x3()@V3((math.cos(a), math.sin(a), 0)) for a in a_], .65, 'bronze')
    disque('Carre_central', Fn@V3((0,0,7.4)), ax, [(2.4,0),(2.4,3.4),(1.8,3.8),(0,3.8)], 'acier_poli', 4)
    griffes = []
    for i in range(3):
        a = 2*pi*i/3+pi/2
        M_ = Fn@Matrix.Rotation(a,4,'Z')
        boite('Glissiere', (6.8,0,9.4), (7.4,3.6,1.4), 'acier', .2, M_)
        prof = [(2.6,9.4),(8.6,9.4),(10.2,13),(10.4,19),(8.4,23.4),(4.0,24.6),(3.6,22.4),(6.4,21),(7.4,18),(7.0,14),(5.8,12.4),(2.6,12.4)]
        plaque('Griffe', [prof], 4.6, M_@Matrix.Rotation(pi/2,4,'X'), 'acier', .35)
        boite('Mors_poli', (3.9,0,23.3), (2.4,4.4,3.2), 'acier_poli', .25, M_)
        vis(M_@V3((9.0,1.5,13)), M_.to_3x3()@V3((0,1,0)), .55)
    bpy.context.view_layer.update()
    OM = Fn.translation; SM = T(OM)@Matrix.Scale(1.18,4)@T(-OM)
    for o in set(bpy.data.objects)-_av_m:
        if o.parent == pd: o.matrix_world = SM@o.matrix_world
    bpy.context.view_layer.update()
    # train du régulateur, sur la face extérieure du poignet
    Nx = V3((-.6,-1,0)); Nx = (Nx-ax*Nx.dot(ax)).normalized()
    tourillon(WD, UX, 5.2, 10, OR)
    Pw = WD+ax*6+Nx*7.2; boite('Chaise_reg', (0,0,0), (3.6,4.6,7.2), OS, .5, base3(WD+ax*6+Nx*4.4, ax, Nx)); Mg = base3(Pw, ax.cross(Nx), Nx)
    Mg2, fg = engrener(Mg, .1, 96, 12, 0.0)
    barre('Traverse_reg', WD+ax*6+Nx*3.4, Mg2.translation-Nx*4.4, 1.0, OS, .2)
    barre('Canon_reg', Pw-Nx*3.4, Pw+Nx*1.2, 1.0, 'acier_poli')
    barre('Arbre_reg_fixe', Mg2.translation-Nx*5, Mg2.translation+Nx*2.4, .5, 'acier_poli')
    boite('Plomb', (0,0,0), (2.2,2.2,1.4), 'zinc', .6, base3(Pw+Nx*1.6, UX, Nx))
pg96 = pivot('roue_reg', Mg.translation, pd, Nx); pg12 = pivot('pignon_reg', Mg2.translation, pd, Nx)
with pris(pg96): roue('Roue_reg', .1, 96, 1.2, Mg, OR, trou=1.0, bras=5)
with pris(pg12): roue('Pignon_reg', .1, 12, 1.8, Mg2@Matrix.Rotation(fg,4,'Z'), 'acier', trou=.2)
# régulateur à boules : tourne avec l'arbre du poignet
RG = WD+ax*6+Nx*7.2+ax*0; RQ = Mg2.translation
rg = pivot('regulateur', RQ+Nx*3.4, pd, Nx)
with pris(rg):
    barre('Axe_boules', RQ+Nx*2, RQ+Nx*10.6, .5, 'acier_poli'); anneau('Manchon', RQ+Nx*5.4, Nx, .5, 1.6, 2.2, OR, .2)
    Fr = repere(RQ+Nx*10.2, Nx)
    for s2 in (1,-1):
        p_ = Fr@V3((s2*7,0,-2.8))
        barre('Bras_boule', RQ+Nx*10.2, p_, .42, 'acier')
        barre('Biellette', RQ+Nx*5.6, Fr@V3((s2*3.5,0,-1.4)), .3, 'acier')
        tour('Boule', [(0,-2.4),(1.7,-1.7),(2.4,0),(1.7,1.7),(0,2.4)], T(p_), OR, 12)
    disque('Chapeau_reg', RQ+Nx*10.2, Nx, [(1,0),(.8,1.4),(0,1.8)], OR, 8)
ancre('main', TD+V3((0,-2,0)), ax, parent=pd, cote='droite')

# ================= BRAS GAUCHE : maigre, main-clé et marteau des trois coups
bg = pivot('bras_g', SG, tr); cg = pivot('coude_g', EG, bg); pg = pivot('poignet_g', WG, cg)
u = (EG-SG).normalized()
with pris(bg):
    tourillon(SG, UX, 5.6, 8, OR)
    for s2 in (1,-1): longeron(SG, EG, UX, 4.8, 3.6, 1.2, s2*2.9, NOIR, 2)
    barre('Os_bras_g', SG+u*4, EG-u*3, 2.0, 'acier', .3)
    anneau('Frette', SG+u*11, u, 1.9, 3.4, 2.2, OR, .3)
u2 = (WG-EG).normalized(); L2 = (WG-EG).length
with pris(cg):
    tourillon(EG, UX, 4.6, 8, OS)
    tour('Avant_bras_g', arrondir([(0,2),(3.4,2),(4,4),(3.6,L2-7),(2.6,L2-5),(2.6,L2-2),(0,L2-2)], .6), repere(EG, u2), ROUGE, 18)
    for t in (7,18): anneau('Frette', EG+u2*t, u2, 3.6, 4.7, 1.8, OR, .25)
verin(SG+u*7+V3((0,-4.6,0)), EG+u2*9+V3((0,-4,0)), 3.4, 1.6, .5, OR, False, pivots=(bg, cg))
with pris(bg): boite('Oreille', (0,0,0), (2,4,3), OS, .3, base3(SG+u*7+V3((0,-3,0)), UX, u))
with pris(cg): boite('Oreille', (0,0,0), (2,4,3), OS, .3, base3(EG+u2*9+V3((0,-2.4,0)), UX, u2))
# main gauche : trois doigts qui sont des clés
_av_g = set(bpy.data.objects)
ax_g = V3((-.05,-.8,-.6)).normalized()
with pris(pg):
    tour('Paume', arrondir([(0,-3),(3.4,-3),(4.2,-1),(4.2,3),(3,4.6),(0,4.6)], .4), repere(WG, ax_g), OR, 18)
    anneau('Bague_paume', WG+ax_g*1.2, ax_g, 4.0, 5.0, 1.4, NOIR, .2)
    Fg = repere(WG+ax_g*4.6, ax_g)
    for i in range(3):
        a = 2*pi*i/3+pi/6; d_ = (ax_g+Fg.to_3x3()@V3((math.cos(a)*.56, math.sin(a)*.56, 0))).normalized()
        p0 = Fg@V3((math.cos(a)*2.8, math.sin(a)*2.8, -.4)); p1 = p0+d_*7.4
        d2_ = (ax_g*1.0-Fg.to_3x3()@V3((math.cos(a)*.3, math.sin(a)*.3, 0))).normalized(); p2 = p1+d2_*7.0
        barre('Phalange', p0, p1, 1.35, OR); barre('Phalange_2', p1, p2, 1.1, 'acier_poli')
        disque('Noeud', p1, Fg.to_3x3()@V3((-math.sin(a), math.cos(a), 0)), [(0,-1.8),(1.9,-1.5),(1.9,1.5),(0,1.8)], OR, 10)
        boite('Panneton_doigt', (1.6,0,0), (3.2,1.1,2.6), 'laiton_mat', .15, repere(p2-d2_*1.2, d2_, a+pi))
    ancre('main', WG+ax_g*16, ax_g, parent=pg, cote='gauche')
# sector key tenue : la clé en usage, pendante à sa chaînette
    k0 = WG+ax_g*12.5; kd = V3((0,.05,1)).normalized()
    cle(k0-kd*38, kd, 38, True, pi/2, 'acier', 1.0)
bpy.context.view_layer.update()
SG_ = T(WG)@Matrix.Scale(1.22,4)@T(-WG)
for o in set(bpy.data.objects)-_av_g:
    if o.parent == pg: o.matrix_world = SG_@o.matrix_world
bpy.context.view_layer.update()
# marteau sur l'avant-bras, armé par came
hm = pivot('marteau', EG+u2*5+V3((4.6,0,3)), cg, UX)
with pris(cg):
    pm = EG+u2*5+V3((4.6,0,3))
    boite('Palier_marteau', (0,0,0), (3,5,5), OS, .5, T(pm))
    for x, y in ((0,-1.8),(0,1.8)): vis(pm+V3((1.5,y,1.4)), UX, .4)
    disque('Came', pm+V3((-.2,4,-2)), UX, [(0,-1),(3.2,-1),(3.2,1),(0,1)], 'bronze', 12)
with pris(hm):
    mh = V3((2.6,-5,10)).normalized()
    pm2 = EG+u2*5+V3((5.4,0,3))
    tete_m = pm2+V3((2.0,-19,23))
    barre('Manche', pm2, tete_m, .9, 'acier', .2)
    ressort(pm2+(tete_m-pm2)*.04, pm2+(tete_m-pm2)*.34, 1.8, .34, 8)
    Fh = repere(tete_m, UX)
    tour('Masse', arrondir([(0,-6.4),(3.8,-6.2),(4.9,-4),(4.9,4),(3.8,6.2),(0,6.4)], .5), repere(tete_m, (0,-.77,-.64)), 'acier', 16)
    for z in (-2.2,2.2): anneau('Jonc_masse', tete_m+V3((0,-.77,-.64))*z*1.5, (0,-.77,-.64), 4.7, 5.3, 1.2, OR, .15)
    disque('Butee', pm2, UX, [(0,-1.6),(1.8,-1.6),(1.8,1.6),(0,1.6)], 'bronze', 12)

# ================= CANNE D'ÉCOUTE et fourreau, derrière la tête
with pris(tr):
    a0 = V3((22,8,94)); a1 = V3((30,0,166))
    barre('Canne', a0, a1, .55, 'acier')
    barre('Manchon_canne', a1-(a1-a0).normalized()*5, a1, 1.0, OR, .1); tour('Fourreau_canne', arrondir([(1.5,0),(1.6,32),(2.2,33),(2.2,35),(1.0,35)], .3), repere(a0, a1-a0), NOIR, 12)
    tour('Pavillon', arrondir([(.6,0),(1.4,3),(4.5,6),(4.6,6.6),(3.8,6.2),(1.0,3.4)], .2), repere(a1-(a1-a0).normalized()*3, a1-a0), OR, 18)
    for t in (.12,.34): 
        p = a0.lerp(a1,t); anneau('Collier_canne', p, a1-a0, 1.4, 2.4, 1.4, OR, .2); barre('Patte_canne', p, V3((16,9,p.z)), .5, NOIR)

# ================= TROUSSEAUX pendants qui se heurtent
pend = []
for i, (x, y, z, n, l) in enumerate(((-25,-10,80,3,14),(-14,-12.5,79,2,19),(26,-4,80,3,12),(18,20,80,2,17),(-22,22,79,3,16))):
    p = pivot('trousseau_%d' % i, (x,y,z), bas); pend.append(p)
    with pris(p):
        anneau('Anneau_cles', (x,y,z-2), UY, 1.8, 2.6, .9, OR, .2); barre('Patte', (x,y,z), (max(-16,min(16,x)), max(-5,min(17,y)), 80.6), .7, NOIR)
        for j in range(n):
            a = (j-(n-1)/2)*.22; d_ = V3((math.sin(a), 0, -math.cos(a)))
            p0 = V3((x,y+(j % 2)*.7,z-3.2))
            tuyau('Chainette', [p0, p0+d_*3.0], .28, 'acier', n=4)
            tip = cle(p0+d_*(3+l+j*1.4), -d_, l+j*1.4, True, a*3+j, 'acier' if j % 2 else 'laiton_mat', .48)

# ================= CYCLES
def rp(x, y, z=0.): return math.radians(x)
def monde_tr(p):
    """position monde d'un point fixé au tronc, selon sa pose courante"""
    bpy.context.view_layer.update(); return tr.matrix_world@_repos_monde(tr).inverted()@p
from anim import _repos_monde
def bras_d(wrist, axe_outil, pli=(-1,.6,0)):
    bpy.context.view_layer.update(); S = monde_tr(SD); W = V3(wrist)
    L1, L2_ = (ED-SD).length, (WD-ED).length
    E = cinematique2(S, W, L1, L2_, pli); W2 = E+(W-E).normalized()*L2_
    orienter(bd, SD, ED, S, E); orienter(cd, ED, WD, E, W2)
    Ax = (TD-WD).normalized(); orienter(pd, WD, TD, W2, W2+V3(axe_outil).normalized()*(TD-WD).length)
def bras_g(wrist, pli=(1,.7,0)):
    bpy.context.view_layer.update(); S = monde_tr(SG); W = V3(wrist)
    L1, L2_ = (EG-SG).length, (WG-EG).length
    E = cinematique2(S, W, L1, L2_, pli); W2 = E+(W-E).normalized()*L2_
    orienter(bg, SG, EG, S, E); orienter(cg, EG, WG, E, W2)
def pieds_au_sol(dz=0.):
    bpy.context.view_layer.update()
    for s in (1,-1):
        patte(cu[s], ti[s], pied_[s], H(s), K(s), A(s), .2, 0, 0, bassin=(0,0,dz), sol=0)
def cl(t, pts):
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if t <= b: return x+(y-x)*lisse_(max(0, (t-a)/max(b-a, 1e-6)))
    return pts[-1][1]
def cles_(t, amp, k=1, base=0.):
    for i, p in enumerate(pend):
        tourner(p, x=base+amp*onde(t,k,i*.19), y=amp*.6*onde(t,k,.31+i*.23))
def tb_(deg): tourner(tb, z=deg); tourner(pig, z=-deg*8)
def regul(ouv, turn=0.):
    tourner(rg, z=turn); tourner(pg96, z=turn/8); tourner(pg12, z=-turn)

def corps(dy=0., dz=0., rx=0., ry=0., rz=0., dzb=0., dxb=0., rot_t=0.):
    placer(bas, dxb, 0, dzb, 0, 0, rot_t); placer(tr, dxb, dy, dz+dzb, rx, ry, rz+rot_t)

def repos(t):
    br = onde(t,1); b2 = onde(t,1,.22)
    corps(dz=.35*br, rx=.8*b2, ry=.7*onde(t,1,.4), dzb=-.5+.3*br)
    pieds_au_sol(-.5+.3*br)
    look = cl(t, [(0,0),(.2,0),(.3,1),(.52,1),(.62,-.7),(.8,-.7),(.92,0),(1,0)])
    placer(cou, dz=.3*br, rx=2*b2)
    tourner(tete, z=20*look, x=4*br+3*abs(look))
    tb_(cl(t, [(0,0),(.55,0),(.6,5.6),(.8,5.6),(.85,0),(1,0)])); paupieres(cl(t, [(0,0),(.4,0),(.43,1),(.46,0),(.9,0),(.93,1),(.96,0),(1,0)]))
    bras_d((WD.x, WD.y+.8*b2, WD.z+.8*br), ax)
    bras_g((WG.x+1.2*br, WG.y, WG.z+1.4*br))
    tourner(hm, x=-2*br); regul(0)
    for v in volets_: tourner(v, x=0)
    cles_(t, 2.2, 1)

def marche(t):
    dz = -2.6+2.2*abs(math.sin(2*pi*t))
    dx = 3.0*onde(t,1,0)
    paupieres(.12)
    for s, ph in ((1,0.), (-1,.5)):
        patte(cu[s], ti[s], pied_[s], H(s), K(s), A(s), t+ph, 40, 9, appui=.64, bassin=(dx,0,dz), sol=0)
    placer(bas, dx,0,dz, 0, 3.0*onde(t,1,.25), 3.5*onde(t,1,.25))
    placer(tr, dx,0,dz, 3.5+1.4*onde(t,2,.1), 4.0*onde(t,1,.2), -4.5*onde(t,1,.25))
    placer(cou, rx=2.4*onde(t,2,.3))
    tourner(tete, x=3*onde(t,2,.4), z=3*onde(t,1,.3))
    tb_(1.6*onde(t,1,.35))
    bras_d((WD.x-1, WD.y+14*onde(t,1,.5)+3, WD.z+1+6*max(0,onde(t,1,.6))), ax+V3((0,.14*onde(t,1,.5),0)))
    bras_g((WG.x, WG.y+10*onde(t,1,0), WG.z+2+1.5*onde(t,2,0)))
    tourner(hm, x=4*onde(t,2,.2)); regul(0)
    for v in volets_: tourner(v, x=0)
    for i, p in enumerate(pend): tourner(p, x=16*onde(t,2,.17*i)+3*onde(t,1,.1*i), y=12*onde(t,1,.23*i))

def travail(t):
    # 1. choisir la clé (le tambour avance), 2. le mandrin s'avance et tourne deux tours, 3. retour
    g = cl(t, [(0,0),(.14,1),(.84,1),(1,0)])
    corps(dy=-2.5*g, dz=-3*g+.3*onde(t,6)*g, rx=6*g, rz=4*g, dzb=-3.2*g, dxb=-1.6*g)
    pieds_au_sol(-3.2*g)
    tb_(cl(t, [(0,0),(.04,0),(.12,11.25*3),(.9,11.25*3),(.98,0),(1,0)]))
    cible = V3((-42,-55,80)); wr = WD.lerp(cible, g)+V3((1.4*onde(t,6)*g, 0, 1.2*onde(t,6,.25)*g))
    da = (ax*(1-g)+V3((0,-1,-.06))*g)
    tour_ = cl(t, [(0,0),(.16,0),(.82,720),(1,720)])
    bras_d(wr, da, pli=(-1,.9,.0))
    if g > 0:
        bpy.context.view_layer.update()
        Wm = pd.matrix_world.copy(); axw = V3(da).normalized()
        o_ = Wm.translation
        pd.matrix_world = T(o_)@Matrix.Rotation(math.radians(-tour_), 4, axw)@T(-o_)@Wm
    regul(1, turn=8*tour_); tourner(pt48, z=-tour_); tourner(pt12, z=4*tour_); paupieres(.55*g)
    bras_g((WG.x+1, WG.y-14*g, WG.z+14*g))
    hammer = 0
    placer(cou, rx=4*g)
    tourner(tete, x=13*g+1.6*onde(t,6)*g, z=-14*g)
    tourner(hm, x=cl(t, [(0,0),(.86,0),(.88,-30),(.90,18),(.92,-30),(.94,18),(.96,-30),(.98,18),(1,0)]))
    for v in volets_: tourner(v, x=0)
    cles_(t, 4*g+1.2, 2)

def parle(t):
    e = cl(t, [(0,0),(.1,1),(.82,1),(1,0)])
    corps(dz=.3*onde(t,2)*e, rx=-2*e, dzb=0)
    pieds_au_sol(0)
    placer(cou, rx=-3*e, dz=.5*e)
    tourner(tete, x=(-3+4*onde(t,4))*e, z=6*onde(t,1)*e)
    for i, v in enumerate(volets_): tourner(v, x=(16+14*onde(t,9,i*.13))*e)
    tb_(0); paupieres(.3*e*(.5+.5*onde(t,3)))
    bras_d((WD.x+2*e, WD.y-10*e, WD.z+14*e+2*onde(t,2)*e), ax+V3((0,-.35*e,0)))
    bras_g((WG.x-5*e, WG.y-10*e, WG.z+30*e+4*onde(t,3)*e))
    tourner(hm, x=cl(t, [(0,0),(.22,0),(.26,18),(.3,-6),(.34,18),(.38,-6),(.42,18),(.46,0),(1,0)])); regul(0)
    cles_(t, 1.4, 2)

def froid(t):
    # recroquevillé : il serre le bras contre la cage et couvre ses clés
    br = onde(t,1)
    corps(dz=-6+.25*br, dy=5, rx=21+.8*br, dzb=-14); pieds_au_sol(-14)
    paupieres(.9); placer(cou, dz=-6, rx=16); tourner(tete, x=12+1.5*br, z=-6); tb_(0)
    bras_d((-34,-30,56), V3((.55,-.15,-.8))); bras_g((19,-33,70))
    tourner(hm, x=-12); regul(0)
    for v in volets_: tourner(v, x=0)
    cles_(t, .5, 1)

cycle('repos', 5.0, repos)
cycle('marche', 1.15, marche, avance=.625)
cycle('travail', 5.0, travail)
cycle('parle', 4.0, parle)
cycle('froid', 6.0, froid)

exporter(dict(titre='Vannier', resume="Il porte les soixante-quatre clés des vannes d'un quartier et ferme la vapeur au jour dit.", fiche='docs/bestiaire/ordre-et-police/vannier.md', metier='vannier'), taille=(0, 0, 0), tolerer=('Texte', 'Graduation'))
