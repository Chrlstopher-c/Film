"""Chauffeur anonyme des nefs, matricule CHAUF 1683. Fiche : docs/bestiaire/gabarits/chauffeurs-et-soutiers.md
Forme : coin penché ; grand masque pare-feu de laiton pendu aux épaules, fente de mica ; cuve et cheminées en arrière, dos ailetté ;
bras droit démesuré fini en pelle derrière un poignet à retournement, bras gauche court avec tisonnier couché qui dépasse l'épaule.
Énergie : vapeur de la cuve -> moteur et multiplicateur de poitrine -> pompe à huile -> vérins ; batterie de reins -> tête et masque."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import meca, anim, random
demarrer('chauffeur', 'creature', tol=.16); rd = random.Random(1683)
T = Matrix.Translation

# ---------------- mode jeu : vis et rivets fondus, petits congés et biseaux supprimés pour tenir dans le budget
if R['mode'] == 'jeu':
    import base
    def seg(r, n=None): k = int(math.ceil(math.pi/math.acos(max(-.5, 1-R['tol']/max(r, 1e-3))))); k = min(max(k, 5 if r < .8 else 7), 40); return max(3, min(k, n) if n else k)
    base.seg = meca.seg = seg; _ar, _dv, _pl, _bo = arrondir, meca._developpante, plaque, boite
    def boite(nom, c, d, mat, biseau=.1, Mx=None, sans=''):
        if biseau > .31: return _bo(nom, c, d, mat, biseau, Mx, sans)
        V = [(i*d[0]/2, j*d[1]/2, k*d[2]/2) for i in (-1,1) for j in (-1,1) for k in (-1,1)]; o = maillage(nom, V, [[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]], mat); C = T(V3(c)); o.matrix_world = Mx@C if Mx is not None else C; return o
    def arrondir(p, b=.05, s=None, ferme=False): return list(p) if b < .13 and not ferme else _ar(p, b, 1, ferme)
    def _dent(m, z, trou=0., **k):
        if m > .25 and z > 16: return _dv(m, z, **{**k, 'trou': trou, 'k': 2})
        rp = m*z/2; g = math.pi/z
        return [[(q*math.cos(a), q*math.sin(a)) for i in range(z) for q, a in ((rp-1.16*m, 2*g*i-g), (rp+m, 2*g*i-g*.36), (rp+m, 2*g*i+g*.36))]]+([cercle(0, 0, trou)] if trou else [])
    base.arrondir = meca.arrondir = arrondir; meca._developpante = _dent
    def _plate(nom, L, ep, Mx, mat, biseau=.05): return _pl(nom, L, ep, Mx, mat, biseau if nom == 'Plaque_id' else 0)
    meca.plaque = plaque = _plate; VIS = []
    def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): VIS.append((repere(p, n, (p[0]*7+p[2]*13) % 3.1), r, mat, tete))
    meca.vis = vis
    def _vis_poser():
        for mt in sorted({v[2] for v in VIS}):
            V = []; F = []
            for M_, r, m, t in VIS:
                if m != mt: continue
                k = 4 if t == 'carree' else 6; b = len(V); q = (1.3, 1.1, 1.1) if k == 4 else (1.2, .9, .8)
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
            Q = repere(p, d); b = len(V)
            V += [tuple(Q@V3((r*1.1*math.cos(x), r*1.1*math.sin(x), -r*.25))) for x in a]+[tuple(Q@V3((0,0,r*.55)))]; F += [[b+i, b+(i+1) % 5, b+5] for i in range(5)]
        return maillage(nom, V, F, mat, lisse=80.) if V else None
    def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
        L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); P = lissage(pts, int(L/(r*3.2))*2+1); tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.2 if i % 2 else .9 for i in range(len(P))], n=6, bouts=False); collier(P[0], P[2]-P[0], r); collier(P[-1], P[-3]-P[-1], r)
    def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
        p = V3(p); ax = V3(axe).normalized(); h = L/2; nm = seg(r)+3; tour('Moyeu', [(r*.6,-h),(r*.98,-h+.3),(r*.98,-h*.45),(r*.86,-h*.4),(r*.86,h*.4),(r*.98,h*.45),(r*.98,h-.3),(r*.6,h)], repere(p, ax), mat, nm)
        for s in (1,-1): F = repere(p+ax*s*h, ax*s); tour('Axe', [(r*.62,-.05),(r*.34,-.02),(r*.34,r*.12),(0,r*.14)], F, 'acier', 9); couronne_vis(F, r*.5, 5, max(.16, r*.09), -.02)
        if gr: graisseur(p+UZ*r*.84, UZ, max(.3, r*.11))
    def rivets_ligne(a, b, n, pas, r, mat='bronze'): a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [n]*k, r, mat)

def anneau(nom, c, d, r0, r1, h, mat, b=.15, n=None): return tour(nom, arrondir([(r0,-h/2), (r1,-h/2), (r1,h/2), (r0,h/2), (r0,-h/2)], b), repere(c, d), mat, n)
def disque(nom, c, d, r, h, mat, b=.15, n=None): return tour(nom, arrondir([(0,-h/2), (r,-h/2), (r,h/2), (0,h/2)], b), repere(c, d), mat, n)
def feuille(nom, G, ep, mat, lisse=50.):
    """tôle fermée : grille de points G (nu, nv, 3), épaisseur ep"""
    G = np.asarray(G, float); a, b = G.shape[:2]; du = np.gradient(G, axis=0); dv = np.gradient(G, axis=1); n = np.cross(du, dv); n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9)
    V = np.concatenate([G.reshape(-1, 3), (G-n*ep).reshape(-1, 3)]); k = a*b; q = lambda i, j: i*b+j; F = []
    for i in range(a-1):
        for j in range(b-1): F.append([q(i,j), q(i+1,j), q(i+1,j+1), q(i,j+1)]); F.append([k+q(i,j), k+q(i,j+1), k+q(i+1,j+1), k+q(i+1,j)])
    bord = [q(i,0) for i in range(a)]+[q(a-1,j) for j in range(1,b)]+[q(i,b-1) for i in range(a-2,-1,-1)]+[q(0,j) for j in range(b-2,0,-1)]
    for x, y in zip(bord, bord[1:]+bord[:1]): F.append([y, x, x+k, y+k])
    return maillage(nom, V, F, mat, lisse=lisse)
def charbon(c, r, graine):
    """morceau de houille : octaèdre subdivisé et cabossé"""
    g = random.Random(graine); V = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; F = [(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]; V = [V3(v) for v in V]; mid = {}; G = []
    def m(a, b):
        k = (min(a,b), max(a,b))
        if k not in mid: mid[k] = len(V); V.append((V[a]+V[b]).normalized())
        return mid[k]
    for a, b, c_ in F: x, y, z = m(a,b), m(b,c_), m(c_,a); G += [(a,x,z), (x,b,y), (z,y,c_), (x,y,z)]
    P = [V3(c)+v*r*g.uniform(.65, 1.2) for v in V]; return maillage('Houille', [tuple(p) for p in P], [list(f) for f in G], 'charbon', lisse=25.)

# ================================================================ repères de repos
S_ = {-1: V3((-31,-6,141)), 1: V3((31,-5,142))}
E_ = {-1: V3((-47,-1,103)), 1: V3((42,0,113))}
W_ = {-1: V3((-49,-20,67)), 1: V3((43,-16,89))}
L1 = {s: (E_[s]-S_[s]).length for s in S_}; L2 = {s: (W_[s]-E_[s]).length for s in S_}
H_ = {s: V3((s*13,4,87)) for s in (-1,1)}; K_ = {s: V3((s*17,-9,50)) for s in (-1,1)}; A_ = {s: V3((s*18,4,13)) for s in (-1,1)}
DP = V3((-.02,-.52,-.854)).normalized()          # axe de la pelle au repos

bas = pivot('bassin', (0,4,88)); tor = pivot('torse', (0,4,94), bas); cou = pivot('cou', (0,-12,147), tor); tete = pivot('tete', (0,-17,150), cou)
msq = pivot('masque', (0,-19,167), tor); volh = pivot('volet_haut', (0,-37,156), msq); volb = pivot('volet_bas', (0,-37,148), msq)
tab = pivot('tablier', (0,-14,89), bas)
ep = {s: pivot('epaule_%s' % 'dg'[s>0], S_[s], tor) for s in S_}; co = {s: pivot('coude_%s' % 'dg'[s>0], E_[s], ep[s]) for s in S_}
pel = pivot('pelle', W_[-1], co[-1]); poi = pivot('poignet_g', W_[1], co[1]); doi = pivot('doigts', W_[1]+V3((0,-4,-7)), poi, axe=UX); pou = pivot('pouce', W_[1]+V3((-5,-2,-2)), poi, axe=(0,-.5,1))
cu = {s: pivot('cuisse_%d' % s, H_[s]) for s in H_}; ti = {s: pivot('tibia_%d' % s, K_[s], cu[s]) for s in H_}; pi_ = {s: pivot('pied_%d' % s, A_[s], ti[s]) for s in H_}
clap = {1: pivot('clapet_g', (15.5,23,188), tor), -1: pivot('clapet_d', (-13,30,176), tor)}
chg = pivot('charge', W_[-1]+DP*47, None)

# ================================================================ bassin et jambes
with pris(bas):
    boite('Bassin', (0,4,88), (24,19,10), 'fonte', 1.2); boite('Sellette', (0,4,93.6), (16,14,3), 'fer_noir', .4)
    for s in (-1,1): tourillon(H_[s], UX, 6.6, 8, 'bronze')
    anneau('Ceinture', (0,3,91), UZ, 14.4, 16.4, 4, 'fer_noir', .4)
    for a in np.linspace(0, 2*np.pi, 17)[:-1]: vis((16.4*math.sin(a), 3-16.4*math.cos(a), 91), (math.sin(a), -math.cos(a), 0), .5)
    for x in (-13,-8,-3,3,8,13):   # six crochets du tablier
        y = 3-math.sqrt(16.4**2-x*x); tuyau('Crochet', [(x,y+.8,92), (x,y-1.6,92), (x,y-2.4,90), (x,y-2.2,88)], .55, 'acier', n=6)
    plaque_id((0,13.55,87), UY, [('CHAUF 1683', 1.5), ('PROPRIÉTÉ DE LA FONDERIE', .62)], 13, 5)
for s in (1,-1):
    H, K, A = H_[s], K_[s], A_[s]
    with pris(cu[s]):
        for d in (4.6, -4.6): longeron(H, K, UX, 6.2, 5.0, 1.4, d, 'fer_noir', 3)
        tourillon(K, UX, 5.6, 12.5, 'bronze'); barre('Entretoise', H.lerp(K,.17)-V3((4.6,0,0)), H.lerp(K,.17)+V3((4.6,0,0)), 1.2, 'acier'); barre('Entretoise', H.lerp(K,.84)-V3((4.6,0,0)), H.lerp(K,.84)+V3((4.6,0,0)), 1.2, 'acier')
        d_ = (K-H).normalized(); n_ = UX.cross(d_); n_ = n_ if n_.y < 0 else -n_
        G = [[H.lerp(K, t)+UX*math.sin(a)*7.2+n_*(2.4+5*math.cos(a)) for t in np.linspace(.2,.82,4)] for a in np.linspace(-1.25, 1.25, 7)]; feuille('Cuissard', G, -.7 if d_.z < 0 else .7, 'fer_noir' if s > 0 else 'tole')
        for t in (.26,.76):
            for a in (-1,0,1): p = H.lerp(K,t)+UX*math.sin(a)*7.2+n_*(2.4+5*math.cos(a)); vis(p+(UX*math.sin(a)+n_*math.cos(a))*.3, UX*math.sin(a)+n_*math.cos(a), .5)
        flexible([H+V3((s*5.6,6,2)), H.lerp(K,.4)+V3((s*7,7.5,0)), K+V3((s*5,7,6)), K+V3((s*4,5,-2))], .8)
    verin(H+V3((s*2,10,3)), H.lerp(K,.62)+V3((0,6.5,0)), 4.6, 2.0, .42, 'fonte', False, pivots=(bas, cu[s]))
    with pris(bas): barre('Oreille', H+V3((s*2,2,3)), H+V3((s*2,10.5,3)), 1.6, 'fonte')
    with pris(cu[s]): barre('Oreille', H.lerp(K,.62), H.lerp(K,.62)+V3((0,7,0)), 1.3, 'fer_noir')
    with pris(ti[s]):
        for d in (3.2, -3.2): longeron(K, A, UX, 4.6, 3.6, 1.3, d, 'fer_noir', 2)
        tourillon(A, UX, 3.8, 10, 'bronze'); barre('Entretoise', K.lerp(A,.16)-V3((3.2,0,0)), K.lerp(A,.16)+V3((3.2,0,0)), 1.1, 'acier')
        d_ = (A-K).normalized(); n_ = UX.cross(d_); n_ = n_ if n_.y < 0 else -n_
        G = [[K.lerp(A, t)+UX*math.sin(a)*(6.6-1.6*t)+n_*(1.2+4.6*math.cos(a)) for t in np.linspace(.06,.86,5)] for a in np.linspace(-1.45, 1.45, 7)]; feuille('Greve', G, .7 if s > 0 else .8, 'tole' if s < 0 else 'fonte')
        G = [[K+V3((math.sin(a)*6.4*math.cos(b), -math.cos(a)*math.cos(b)*6.6-1, math.sin(b)*6.4+.5)) for b in np.linspace(-.6,1.0,4)] for a in np.linspace(-1.1,1.1,6)]; feuille('Genouillere', G, -.8, 'laiton_mat' if s > 0 else 'fer_noir')
        for t in (.14,.47,.8):
            for a in (-1.2, 1.2): u = UX*math.sin(a)+n_*math.cos(a); vis(K.lerp(A,t)+UX*math.sin(a)*(6.6-1.6*t)+n_*(1.2+4.6*math.cos(a))+u*.2, u, .5)
        barre('Oreille', K.lerp(A,.72), K.lerp(A,.72)+V3((0,6,0)), 1.1, 'fer_noir')
    verin(K+V3((0,8.6,5)), K.lerp(A,.72)+V3((0,5.6,0)), 3.6, 1.6, .42, 'fonte', False, pivots=(cu[s], ti[s]))
    with pris(cu[s]): barre('Oreille', K+V3((0,1,2)), K+V3((0,9,5)), 1.3, 'fer_noir')
    with pris(pi_[s]):   # sabot de 30 x 16
        x = s*18; y0 = -1
        cont = [(-8,-11),(-6,-15.2),(6,-15.2),(8,-11),(8,11),(5.5,14.6),(-5.5,14.6),(-8,11)]
        plaque('Semelle', [cont], 3.0, T((x, y0, 1.5)), 'fonte', .4)
        G = [[(x+math.sin(a)*6.8, y0+v, 2.8+math.cos(a)*(6.0 if v > -8 else 6.0*max(.35,(v+15)/7))) for v in (-14.4,-11,-8,-4,0)] for a in np.linspace(-1.5708,1.5708,8)]; feuille('Coque', G, .8, 'fer_noir')
        anneau('Bride_orteil', (x, y0-5, 6.2), UY, 2.0, 3.0, 2.2, 'bronze')
        for q in (-1,1):
            boite('Chape', (x+q*5.6, 4, 9.5), (2, 9, 13), 'fonte', .5)
            for yy in (-9,-3,3,9): vis((x+q*7.4, y0+yy, 3.05), UZ, .5)
        boite('Talon', (x, 11.5, 5), (11, 5, 5), 'fer_noir', .8)
        for yy in (-10,-4,2,8): boite('Crampon', (x, y0+yy, .5), (16.4, 1.6, 1.0), 'acier', .2)
        flexible([(x+s*2,11,6.5), (x+s*4,12,14), (x+s*2,6,22), (x+s*1,4,26)], .7, colliers=False)
        ressort((x,11,7.4), (x,6,13), 1.4, .35, 5)

# ================================================================ torse : bâti, poitrine-multiplicateur, cuve, dos ailetté
with pris(tor):
    disque('Couronne_hanche', (0,4,95.2), UZ, 8.5, 3, 'acier', .3)
    for s in (-1,1):
        tuyau('Longeron', [(s*8,2,95), (s*19,-3,104), (s*22,-7,124), (s*25,-7,140)], 2.2, 'fer_noir', n=8)
        tuyau('Longeron_dos', [(s*7,8,95), (s*15,15,106), (s*15,12,128), (s*22,-2,141)], 1.7, 'fer_noir', n=8)
        for z in (108,128): barre('Traverse', (s*20.4,-6,z), (s*15,14,z), 1.1, 'acier')
    barre('Clavicule', (-29,-6,141), (29,-6,142), 3.2, 'fer_noir'); barre('Sternum_bas', (-19,-6,103), (19,-6,103), 1.8, 'fer_noir')
    boite('Platine', (0,-10.6,118), (40,2.4,33), 'peinture_noire', .3)
    for x in (-18,-9,0,9,18):
        for z in (103.5,132.5): vis((x,-11.9,z), -UY, .65)
    for x in (-20.6,20.6): boite('Cadre', (x,-14,118), (2.2,9,34), 'fer_noir', .3); rivets_ligne((x,-18.5,103), (x,-18.5,133), -UY, 3.6, .55, 'bronze')
    boite('Cadre', (0,-14,100.5), (43.4,9,2.2), 'fer_noir', .3); rivets_ligne((-18,-18.5,100.5), (18,-18.5,100.5), -UY, 3.6, .55, 'bronze')
    boite('Gouttiere', (0,-14,135.4), (43.4,10,1.6), 'tole', .2)
    # multiplicateur : volant de moteur, deux étages, pompe
    Mt = base3((-11.5,-15.4,115), UX, -UY)
    axes, wfin = train('Multiplicateur', Mt, [(.4,14,42,0.0), (.4,14,34,math.radians(40))], 1.2, ('laiton','laiton','laiton_mat'), ep=1.3, pas_z=1.9)
    P0 = axes[0].translation; P1 = axes[1].translation; P2 = axes[2].translation
    for P in (P0,P1,P2): disque('Palier', (P.x,-12.7,P.z), UY, 2.3, 2.6, 'bronze'); couronne_vis(repere((P.x,-13.4,P.z), -UY), 1.7, 4, .35)
    plaque('Pont', [[(P0.x-2,P0.z-1.6),(P1.x,P1.z-1.9),(P2.x+2,P2.z-1),(P2.x+1,P2.z+2),(P1.x,P1.z+1.8),(P0.x-2,P0.z+1.6)]], .8, base3((0,-22.0,0), UX, -UY), 'fer_noir', .15)
    for P in (P0,P1,P2): disque('Chapeau', (P.x,-22.6,P.z), UY, 1.3, 1.0, 'laiton'); vis((P.x,-23.1,P.z), -UY, .55)
    for x_, z_ in ((P0.x-2,P0.z+8), (P2.x+4,P2.z-9)): barre('Colonnette', (x_,-22,P0.z if x_ < 0 else P2.z), (x_,-11,P0.z if x_ < 0 else P2.z), .8, 'acier')
    # volant moteur et cylindre à vapeur
    vol = tour('Volant_moteur', [(1.2,-.5),(1.4,-.9),(2.4,-.6),(2.4,-.25),(4.6,-.25),(4.8,-.9),(6.1,-.9),(6.1,.9),(4.8,.9),(4.6,.25),(2.4,.25),(1.2,.5)], repere((P0.x,-19.6,P0.z), -UY), 'peinture_rouge', 24)
    mn = disque('Maneton', (P0.x,-20.8,P0.z-3.8), UY, .9, 1.6, 'acier_poli')
    rv = rotor(vol, 1.2); attacher(mn, rv)
    cyl = V3((P0.x,-21.6,101.5))
    tour('Cylindre', arrondir([(0,-3),(3.4,-3),(3.4,-2),(2.8,-1.8),(2.8,4),(3.4,4.2),(3.4,5.2),(1.0,5.6)], .2), repere(cyl, UZ), 'laiton', 14); couronne_vis(repere(cyl+UZ*5.3, UZ), 2.4, 6, .28)
    tg = barre('Tige_moteur', (P0.x,-21.6,105), (P0.x,-21.6,111.5), .65, 'acier_poli'); piston(tg, 3.0, 1.2)
    barre('Console_cyl', (P0.x,-21.6,101), (P0.x,-11,101), 1.4, 'fer_noir')
    # pompe à huile : pignon de 16 sur l'arbre lent, roue de 24 sur l'arbre de pompe (module 4)
    Mp = base3((P2.x,-20.2,P2.z), UX, -UY); an_ = math.radians(-65)
    roue('Pompe_pignon16', .4, 16, 1.2, Mp, 'acier_poli', wfin, trou=.8); Bp, php = engrener(Mp, .4, 16, 24, an_)
    roue('Pompe_roue24', .4, 24, 1.1, Bp@Matrix.Rotation(php, 4, 'Z'), 'laiton', -wfin*16/24, trou=.8, bras=5)
    Pp = Bp.translation
    disque('Moyeu_pompe', (Pp.x,-21.0,Pp.z), UY, 1.5, 1.2, 'bronze'); vis((Pp.x,-21.6,Pp.z), -UY, .6)
    boite('Pompe', (Pp.x,-15,Pp.z-.5), (8.6,7,9), 'fonte', 1.0); couronne_vis(repere((Pp.x,-18.5,Pp.z-.5), -UY), 3.4, 6, .4)
    barre('Arbre_pompe', (Pp.x,-17,Pp.z), (Pp.x,-20.8,Pp.z), .8, 'acier')
    cadran(repere((15.5,-19.2,104.5), -UY), 4.0, 16, 12, 9, divisions=20, animer=(.4,2.3)); barre('Tige_cadran', (15.5,-10,104.5), (15.5,-19,104.5), .9, 'laiton')
    robinet((8,-19.4,103), UX, -UY, .8); tuyau('Huile_cadran', [(13,-19,103), (8,-19.4,103), (4,-19,103), (-1,-19,100.5), (P0.x,-21,99.4)], .8, 'cuivre', n=7)
    for z0, x0 in ((117,-1),(121,1),(125,-1)): pass
    for x in (-16.5,16.5): tuyau('Grille', [(x,-17.5,101), (x,-24.6,108), (x,-24.6,129), (x,-17.5,135.6)], .75, 'fer_noir', n=6)
    # vapeur : de la cuve au cylindre
    tuyau('Vapeur_vive', coudes([(-14,14,140), (-24,8,138), (-24.5,-9,122), (-23,-16,103), (-16,-21,101.5), (P0.x-3,-21.6,101.5)], 3.5), 1.5, 'cuivre', lisse=False, n=10)
    bride((-24.2,-6,125), V3((0,-.7,-.7)), 1.5, 'fonte', 6); robinet((-24.5,-12,115), (0,-.4,-1), (-1,0,0), 1.2)
    # huile : pompe vers épaules et hanches
    for s in (-1,1):
        flexible([(Pp.x+s*3,-13.5,Pp.z+2), (s*19+1,-13.5,130), (s*25,-13,137), (s*30,-9,135)], 1.0)
        flexible([(Pp.x+s*2,-14,Pp.z-4.5), (s*13,-15,99), (s*15,-9,95), (s*15,-2,92)], 1.0)
    # cuve dorsale
    C0 = V3((0,19,98)); Cz = V3((0,-.07,1)).normalized(); Fc = repere(C0, Cz)
    tour('Cuve', arrondir([(0,0),(9,0),(14,2.5),(15.4,6),(15.4,44),(14,48),(9,51),(3,52),(0,52)], 1.0), Fc, 'tole', 24)
    for z in (7,25,43): anneau('Cercle_cuve', C0+Cz*z, Cz, 15.2, 16.2, 2.4, 'laiton_mat', .3, 24); couronne_vis(repere(C0+Cz*z, Cz), 16.3, 4, .2)
    for z in (7,25,43):
        for a in np.linspace(.25, 2*np.pi+.25, 17)[:-1]:
            d_ = V3((math.cos(a), math.sin(a), 0))
            if abs(d_.x) > .3 or d_.y < 0: rivets([C0+Cz*z+d_*16.05], [d_], .55, 'bronze')
    # soupape à levier, niveau, purge
    tour('Soupape', arrondir([(2.6,0),(2.6,1),(1.6,1.4),(1.6,5),(2.2,5.4),(1.2,6.4),(0,6.6)], .2), repere((-7,8,148.5), UZ), 'laiton', 10); barre('Levier', (-7,8,154.8), (-18,7,155.4), .55, 'acier'); disque('Poids', (-17,7,155.3), UX, 2.0, 2.4, 'fonte', .4); barre('Point_appui', (-4.6,8,149), (-4.6,8,155.4), .5, 'acier'); barre('Axe_lev', (-4.6,8,155), (-7,8,155), .45, 'acier')
    cadran(repere((-16.2,16,136), (-1,0,0)), 3.6, 10, 8, 6, divisions=10, animer=(.3,1.7))
    barre('Verre_niveau', (16.6,20,110), (16.6,20,132), 1.0, 'verre')
    for z in (110,132): tuyau('Raccord_niveau', [(14,20,z), (17,20,z)], 1.3, 'laiton', lisse=False, n=8)
    barre('Purge', (9,27,101), (11,31,96), 1.0, 'cuivre'); robinet((10,29,98.5), (.4,.8,-1), (1,0,0), 1.0)
    # dos ailetté : 28 lames de cuivre sur la tôle dorsale
    for x in (-13.5,13.5): boite('Montant_ailettes', (x,33.0,122), (2.4,3.4,37), 'fer_noir', .3); rivets_ligne((x,34.8,106), (x,34.8,138), UY, 5, .6, 'bronze')
    boite('Tole_dorsale', (0,32.0,122), (28,1.6,35), 'fonte', .2)
    for i in range(28):
        z = 105.4+i*1.2; w = 31 if i not in (6,7,19) else 27+rd.uniform(-1,1); y = 36.2; tilt = rd.uniform(-.6,.6) if i in (6,7,19) else 0
        boite('Ailette', (0,y,z), (w,6,.34), 'cuivre', .02, T((0,0,0))) if not tilt else boite('Ailette', (tilt,y,z+tilt*.3), (w,5,.34), 'cuivre', .02)
    # batterie de reins et barillet à carré
    boite('Batterie', (-3,21,93.5), (17,9,8), 'peinture_noire', .8); barre('Sangle', (-12,25.7,96), (6,25.7,96), .5, 'laiton_mat')
    for x in (-8,2): tour('Borne', arrondir([(1.6,0),(1.6,1.6),(.9,1.8),(1.2,3),(.6,3.6),(0,3.8)], .15), repere((x,24,97.2), UZ), 'porcelaine', 8)
    flexible([(-8,24,100.6), (-14,22,108), (-18,14,120), (-14,2,140), (-5,-10,148)], .75)
    disque('Barillet', (11,29.6,143), UY, 6.2, 5, 'laiton_mat', .6, 18); couronne_vis(repere((11,32.1,143), UY), 4.6, 8, .45); boite('Carre', (11,33.4,143), (.9*1.6,3,.9*1.6), 'acier', .15); barre('Patte_barillet', (11,28,143), (8,22,141), 2.0, 'fer_noir')
    # collecteur de cheminées
    for p, h, r, br in (((11.5,23,146), 40, 4.4, 3), ((-9,27,142), 32, 3.4, 2)):
        cheminee(p, h, r, 'tole_rouillee' if h < 35 else 'fer_noir', br)
        barre('Coude_fumee', (p[0]*.6,19,p[2]-1), (p[0],p[1],p[2]+4), r*.85, 'fonte')
    tuyau('Hauban', [(11.5,26.5,174), (-2,28,166), (-9,27,166)], .35, 'acier', lisse=False, n=5)
    # flancs : tôles rivetées, ouvertes sur la gauche de la créature
    for s in (-1,1):
        for z0, z1, mat in (((101,139,'fer_noir'),) if s < 0 else ((101,113,'tole'), (129,139,'peinture_verte'))):
            G = [[(s*(22.0+2.2*math.sin(u*math.pi)+ (z-101)*.05), -10+u*24, z) for z in np.linspace(z0,z1,4)] for u in np.linspace(0,1,6)]
            feuille('Flanc', G, .8*s, mat)
            for u in (.08,.92):
                for z in np.linspace(z0+2, z1-2, max(2,int((z1-z0)/6))): rivets([(s*(21.85+2.2*math.sin(u*math.pi)*.93+(z-101)*.05), -10+u*24, z)], [V3((s,0,0))], .6, 'bronze')
    for z in (110.5,114,117.5): tuyau('Ouie', [(-24.6,-4,z), (-25.3,3,z), (-24.2,10,z)], .7, 'trou', n=5)
    for x, z in ((23.6,118), (23.6,124)): tuyau('Circuit', [(x-4,-8,z), (x,-4,z), (x,8,z+2), (x-6,16,z+4)], .9, 'cuivre', n=7)
    # épaulières et pattes de charnière du masque
    for s in (-1,1):
        barre('Potence', (s*24,-7,141), (s*18.5,-19,167), 1.6, 'fer_noir'); tourillon((s*18.5,-19,167), UX, 2.3, 4, 'bronze', gr=False)
        r = 12.5 if s < 0 else 9.5; cS = S_[s]
        barre('Support_epauliere', cS+V3((s*1,0,3)), cS+V3((s*(r*.62),0,r*.62)), 1.4, 'fer_noir')
        G = [[cS+V3((s*(math.sin(b)*r*.95-1.5), math.sin(a)*math.cos(b*.4)*r, math.cos(a)*math.cos(b*.5)*r*.82)) for b in np.linspace(-.5,1.45,6)] for a in np.linspace(-1.3,1.3,8)]; feuille('Epauliere', G, .9*s, 'fer_noir' if s < 0 else 'tole')
        for a in np.linspace(-1.1,1.1,6):
            p = cS+V3((s*(math.sin(1.3)*r*.95-1.5), math.sin(a)*math.cos(.52)*r, math.cos(a)*math.cos(.65)*r*.82)); rivets([p-V3((s*.15,0,.1))], [V3((s,0,.6))], .7, 'bronze')
        G = [[cS+V3((s*(math.sin(b)*(r+.7)*.95-1.5), math.sin(a)*math.cos(b*.4)*(r+.7), math.cos(a)*math.cos(b*.5)*(r+.7)*.82)) for b in (.2,.55)] for a in np.linspace(-1.28,1.28,8)]; feuille('Jonc', G, .6*s, 'laiton_mat')
    boite('Rapiece', (33.5,-8,150.4), (9,7,1.0), 'peinture_rouge', .3)
    for dx, dy in ((-3.4,-2.4),(3.4,-2.4),(-3.4,2.4),(3.4,2.4)): vis((33.5+dx,-8+dy,151), UZ, .5, 'bronze')
    # houille tombée sur les épaules
    for i, p in enumerate(((-33,0,151.5), (-29,3,150.2), (-36,-2,150), (-33,-3,150.4), (8,17,151.2))): charbon(p, 1.6, i+3)

# ================================================================ cheminées : clapets (la couronne qui claque)
for s, c, r in ((1,(11.5,23,186),4.4), (-1,(-9,27,174),3.4)):
    with pris(clap[s]):
        x, y, z = c; disque('Clapet', (x,y,z+.3), UZ, r*1.3, .9, 'fer_noir', .2); barre('Charniere', (x+s*r*1.0,y,z-.8), (x+s*r*1.45,y,z+.3), .55, 'acier'); barre('Bouton', (x,y,z+.3), (x,y,z+2.2), .6, 'laiton')

# ================================================================ cou, tête : une fente
with pris(tor):
    for x in (-4.5,4.5): tuyau('Cable_cou', [(x,-8,140), (x*1.3,-15,143), (x,-18,148)], .8, 'fer_noir', n=6)
with pris(cou):
    tour('Col', [(5.4,-4),(5.4,-3),(4.2,-2.6),(5.0,-1.8),(4.2,-1),(5.0,-.2),(4.2,.6),(5.4,1),(5.4,2)], repere((0,-14,147), (0,-.45,1)), 'laine_laitier', 14); barre('Vertebre', (0,-9,141), (0,-17,151), 2.4, 'acier')
with pris(tete):
    tour('Crane', arrondir([(0,-7),(7.4,-7),(9,-5),(9,3),(7.4,6),(4,7.4),(0,7.8)], .8), repere((0,-20,152), UZ), 'fer_noir', 18); anneau('Cercle_tete', (0,-20,149), UZ, 8.8, 9.8, 1.6, 'laiton_mat', .2, 18)
    boite('Nasal', (0,-28,153), (15,3,8), 'fonte', .6); boite('Fente', (0,-29.6,153), (13,.5,2.4), 'trou', .1)
    for x in (-3.4,3.4):
        disque('Oeil', (x,-29.9,153), UY, 1.25, .6, 'lueur', .1, 9)['intensite'] = 1.0; anneau('Monture_oeil', (x,-30.0,153), UY, 1.25, 1.9, .7, 'laiton', .1, 10)
    for k, a in enumerate(np.linspace(-1.9, 1.9, 7)):   # couronne de tubes
        x, y = 6.4*math.sin(a), -20+6.4*math.cos(a); h = 4.2+2.6*(k % 3)*.6; barre('Tube_couronne', (x,y,155), (x*1.12,y+.4,158+h), 1.0, 'cuivre', n=8); anneau('Bague_couronne', (x*1.1,y+.3,157.6+h), UZ, .5, 1.5, 1.0, 'laiton', .1, 8); disque('Trou_couronne', (x*1.12,y+.4,158.1+h), UZ, .55, .1, 'trou', 0, 6)
    for x in (-9.3,9.3): disque('Ouie_tete', (x,-20,152), UX, 3.0, 1.4, 'bronze', .3, 12); couronne_vis(repere((x*1.08,-20,152), (x,0,0)), 1.9, 5, .3)

# ================================================================ masque pare-feu : 38 x 30, pendu aux épaules
def Mm(y=-37.0): return base3((0,y,151), UX, -UY)
ext = [(-19,12),(-13,16.5),(13,16.5),(19,12),(17.6,-7),(9.5,-14),(0,-17),(-9.5,-14),(-17.6,-7)]
inn = [(x*.84, y*.82-.2) for x, y in ext]
with pris(msq):
    plaque('Masque_bord', [ext, inn[::-1]], 1.5, Mm(), 'peinture_noire', .3)
    fente = rectangle(23, 2.8, 1.3, 0, 1.2); ouies = [rectangle(1.6, 5.5, .7, x, -7.6+abs(x)*.12) for x in (-7.2,-3.6,3.6,7.2)]
    plaque('Masque_champ', [[(x*1.02,y*1.02) for x, y in inn], fente]+ouies, .9, Mm(-36.8), 'laiton', .1)
    boite('Mica', (0,-36.3,152.2), (23.6,.3,3.6), 'braise', .05)['intensite'] = .12
    for x in (-5.2,5.2):   # deux obturateurs : fentes inclinées vers le nez
        o = boite('Oeil_mica', (0,0,0), (4.6,.25,.95), 'braise', .02, T((x,-36.5,152.2))@Matrix.Rotation(math.radians(9 if x > 0 else -9), 4, 'Y')); o['intensite'] = 1.0
    for x in (-10.4,-8.3,-6.2,-4.1,-2.0,2.0,4.1,6.2,8.3,10.4): boite('Grille_mica', (x,-37.0,152.2), (.32,.5,3.0), 'fer_noir', .02)
    boite('Membrure', (0,-37.0,152.2), (1.7,.8,3.4), 'fer_noir', .1)
    boite('Carene', (0,-37.8,160.6), (2.0,1.4,10.5), 'laiton_mat', .3); boite('Carene', (0,-37.6,144.0), (1.6,1.1,11), 'laiton_mat', .3)
    for s in (-1,1):   # visière : lèvre pliée au-dessus de la fente
        G = [[(s*u, -37.4-d, 155.4+(2.4-u*.14) - d*.35) for d in (0,1.8,3.8)] for u in (0,3,6,9,12.6)]; feuille('Visiere', G, -.6*s, 'fer_noir')
        boite('Trait_fente', (s*12.2,-37.6,152.2), (1.4,1.2,5.4), 'bronze', .2)
    for k in range(len(ext)):
        a, b = V3((ext[k][0]*.92, 0, ext[k][1]*.91)), V3((ext[(k+1)%len(ext)][0]*.92, 0, ext[(k+1)%len(ext)][1]*.91)); n = max(1,int((b-a).length/4.2))
        for i in range(n): p = a.lerp(b, i/n); rivets([(p.x, -37.9, 151+p.z)], [-UY], .6, 'bronze')
    plaque_id((10.5,-37.35,162), -UY, [('CHAUF 1683', 1.25)], 9, 2.6)
    for x, z, l_, a in ((-11,160,6,.5), (-13,141.5,3.5,-.7), (8,141,4,.25)): boite('Rayure', (x,-37.3,z), (l_,.12,.35), 'fer_noir', .02, T((0,0,0)))
    boite('Piece_masque', (-11.5,-37.5,144.6), (7,.7,5.4), 'tole_rouillee', .2)
    for dx, dz in ((-2.6,-1.8),(2.6,-1.8),(-2.6,1.8),(2.6,1.8)): vis((-11.5+dx,-37.9,144.6+dz), -UY, .45)
    for s in (-1,1):   # bras de charnière
        tuyau('Bras_masque', [(s*18.5,-19,167), (s*17,-28,170), (s*14,-36,164), (s*13,-36.4,156)], 1.15, 'acier', n=8)
        disque('Attache', (s*13,-37.8,161), UY, 1.6, 1.0, 'bronze', .2); vis((s*13,-38.3,161), -UY, .7)
for v, z, s in ((volh, 155.9, 1), (volb, 148.5, -1)):
    with pris(v):
        boite('Volet', (0,-37.55,z), (25,.55,2.4), 'fer_noir', .1)
        for x in (-10,10): vis((x,-37.9,z+s*.5), -UY, .4, 'bronze'); boite('Guide', (x*1.3,-37.3,z), (1.4,1.0,3.6), 'bronze', .1)

# ================================================================ bras droit : long, poignet à retournement, pelle
for s in (-1,1):
    S, E, W = S_[s], E_[s], W_[s]; big = s < 0; r = 8.6 if big else 6.6
    with pris(ep[s]):
        tourillon(S, UX, r, 11 if big else 9, 'bronze')
        for d in ((4.2,-4.2) if big else (3.2,-3.2)): longeron(S, E, UX, r*.78, 5.0 if big else 4.0, 1.4, d, 'fer_noir', 2)
        tourillon(E, UX, 5.6 if big else 4.4, 12 if big else 9.4, 'laiton_mat')
        d_ = (E-S).normalized(); o_ = V3((s,0,0)); o_ = (o_-d_*o_.dot(d_)).normalized(); w_ = d_.cross(o_); rr = 6.8 if big else 5.0
        G = [[S.lerp(E, t)+o_*math.cos(a)*(rr-1.2*t)+w_*math.sin(a)*(rr-1.0*t) for t in np.linspace(.24,.8,4)] for a in np.linspace(-1.2,1.2,6)]; feuille('Brassard', G, .7 if s > 0 else -.7, 'fer_noir' if big else 'peinture_verte')
        for t in (.3,.74):
            for a in (-.72,.24,.72): u = o_*math.cos(a)+w_*math.sin(a); rivets([S.lerp(E,t)+u*(rr-.9*t-.05)], [u], .65, 'bronze')
        flexible([S+V3((0,5,-6)), S.lerp(E,.5)+V3((-s*4,7.5,2)), E+V3((-s*3,6.5,1))], 1.0)
        barre('Entretoise', S.lerp(E,.55)-V3((4.4 if big else 3.4,0,0)), S.lerp(E,.55)+V3((4.4 if big else 3.4,0,0)), 1.3, 'acier')
        barre('Oreille', S.lerp(E,.55), S.lerp(E,.55)+V3((0,-6.5,0)), 1.2, 'fer_noir')
    with pris(co[s]):
        L = (W-E).length; d_ = (W-E).normalized()
        for d in ((3.4,-3.4) if big else (2.6,-2.6)): longeron(E, E+d_*(L-6), UX, 4.6 if big else 3.6, 3.4 if big else 2.8, 1.2, d, 'fer_noir', 3)
        barre('Entretoise', E+d_*(L*.55)-V3((3.4,0,0)), E+d_*(L*.55)+V3((3.4,0,0)), 1.0, 'acier')
        barre('Oreille', E+d_*(L*.5), E+d_*(L*.5)+V3((0,-5,3)), 1.1, 'fer_noir')
        flexible([E+V3((-s*3,6.5,1)), E+d_*14+V3((-s*5.5,3,0)), E+d_*(L-9)+V3((-s*4,2,0))], .8)
    verin(S+V3((0,-9,0)), E+(W-E).normalized()*((W-E).length*.5)+V3((0,-5,3)), 4.8 if big else 3.6, 2.0, .4, 'fonte', False, pivots=(ep[s], co[s]))
    with pris(ep[s]): barre('Oreille', S+V3((0,0,0)), S+V3((0,-9.5,0)), 1.6, 'fer_noir')

# poignet à retournement (avant-bras droit) : moteur, 12/60 module 1, 14/56 module 2
W = W_[-1]; zz = DP; xx = V3((-1,0,0)); xx = (xx-zz*xx.dot(zz)).normalized(); yy = zz.cross(xx)
G = Matrix(((xx.x,yy.x,zz.x,0),(xx.y,yy.y,zz.y,0),(xx.z,yy.z,zz.z,0),(0,0,0,1))); G.translation = W-DP*3.2
ai = math.radians(115); I = V3((7.0*math.cos(ai), 7.0*math.sin(ai), 0)); am = math.radians(205); M_ = I+V3((3.6*math.cos(am), 3.6*math.sin(am), 0))
A2 = G@T(I); roue('Poignet_pignon14', .2, 14, 1.2, A2, 'acier'); B2, ph2 = engrener(A2, .2, 14, 56, ai+math.pi)
roue_sortie = roue('Poignet_roue56', .2, 56, 1.1, B2@Matrix.Rotation(ph2, 4, 'Z'), 'laiton', trou=1.4, bras=6); attacher(roue_sortie, pel)
A1 = G@T(V3((M_.x, M_.y, -1.8))); roue('Poignet_pignon12', .1, 12, .9, A1, 'acier'); B1, ph1 = engrener(A1, .1, 12, 60, am+math.pi)
r60 = roue('Poignet_roue60', .1, 60, .8, B1@Matrix.Rotation(ph1, 4, 'Z'), 'laiton_mat', trou=.8, bras=5)
pv_i = pivot('pv_inter', G@I, co[-1], DP, x=G.to_3x3()@UX); pv_m = pivot('pv_moteur', G@V3((M_.x, M_.y, 0)), co[-1], DP, x=G.to_3x3()@UX)
bpy.context.view_layer.update()
for o in [o for o in bpy.data.objects if o.name.startswith(('Poignet_pignon14','Poignet_roue60')) and o.parent is None]: attacher(o, pv_i)
for o in [o for o in bpy.data.objects if o.name.startswith('Poignet_pignon12') and o.parent is None]: attacher(o, pv_m)
for o in [o for o in bpy.data.objects if o.name.startswith('Poignet_') and o.parent is None]: attacher(o, co[-1])
with pris(co[-1]):
    Pm = G@V3((M_.x, M_.y, 0)); PI = G@I
    tour('Moteur_poignet', arrondir([(0,0),(2.4,.2),(3.0,1),(3.0,8),(2.4,9),(1,9.4)], .3), repere(Pm-DP*12, DP), 'fonte', 12)
    for q in (2.2, 4, 5.8): anneau('Ailette_moteur', Pm-DP*(12-q), DP, 2.8, 3.7, .5, 'cuivre', 0, 12)
    barre('Arbre_moteur', Pm-DP*3, Pm+DP*.5, .45, 'acier_poli'); barre('Arbre_inter', PI-DP*3.6, PI+DP*1.8, .7, 'acier_poli')
    plaque('Flasque', [[(-4.6,-1.5),(2,-4.4),(5.2,1),(2,10),(-6.5,9)]], 1.0, G@T((0,0,-3.6)), 'fer_noir', .2)
    for x, y in ((-3.8,-.8), (3.6,1), (-5,8)): barre('Pilier', G@V3((x,y,-4)), G@V3((x*.5,y*.3,-8)), .8, 'acier'); vis(G@V3((x,y,-3.0)), DP, .55, 'bronze')
    disque('Palier_av', W-DP*7.0, DP, 4.2, 6, 'bronze', .6, 14); barre('Porte_palier', E_[-1]+(W-E_[-1]).normalized()*(L2[-1]-9), W-DP*8, 2.6, 'fer_noir')
    flexible([Pm-DP*11, Pm-DP*16+V3((2,4,4)), E_[-1].lerp(W,.45)+V3((2,6,0))], .5, colliers=False)
with pris(pel):
    zn = V3((0,-.854,.52)); zn = (zn-DP*zn.dot(DP)).normalized(); xa = DP.cross(zn).normalized()
    def Q(u, v, h=0.): return W+xa*u+DP*v+zn*h     # repère de pelle : u travers, v le long, h vers le creux
    disque('Nez_arbre', W+DP*.4, DP, 3.0, 8, 'acier', .5, 12); anneau('Collier_sortie', W+DP*4.6, DP, 2.6, 4.4, 2.4, 'laiton', .3, 16); couronne_vis(repere(W+DP*5.9, DP), 3.5, 6, .45)
    barre('Manche', Q(0,4), Q(0,30), 2.4, 'fer_noir', n=10); barre('Broche', Q(-4.6,7.5), Q(4.6,7.5), .7, 'acier_poli'); disque('Tete_broche', Q(5,7.5), xa, 1.3, .8, 'laiton', .2, 8)
    for v in (10,18,26): anneau('Frette', Q(0,v), DP, 2.2, 3.0, 1.3, 'acier', .2, 12)
    for u in (-1,1): tuyau('Etrier', [Q(u*1.6,23,0), Q(u*6,30,-.4), Q(u*9,37,-.3)], 1.1, 'fer_noir', n=7)
    # lame : creux, joues hautes à l'arrière, bord d'attaque aminci
    us = np.linspace(-1,1,11); vs = [29,31,37,45,53,60,65]
    def lame(u, v):
        larg = 12+5.5*lisse01(29,50,v)-1.5*lisse01(58,65,v); e = abs(u)**6
        fond = -1.6+1.0*u*u; joue = e*(8.5-6.5*lisse01(34,62,v)); dos = 7.5*(1-lisse01(29,33.5,v))*(1-.35*u*u)
        return Q(u*larg, v+(1.6*(1-u*u) if v > 62 else 0), fond+max(joue, dos))
    feuille('Lame', [[lame(u, v) for v in vs] for u in us], .9, 'acier', 45)
    feuille('Fil', [[lame(u, v)+zn*.35 for v in (61,65)] for u in us], .5, 'acier_poli', 45)
    for s in (-1,1): tuyau('Ourlet', [lame(s, v)+zn*.2 for v in vs], .75, 'fer_noir', lisse=False, n=7)
    tuyau('Ourlet', [lame(u, 29) for u in us], .75, 'fer_noir', lisse=False, n=7)
    for u in (-.55,-.2,.2,.55): rivets([lame(u, 37)+zn*.25, lame(u, 45)+zn*.25], [zn, zn], .7, 'bronze')
    for u in (-.62,0,.62): tuyau('Nervure', [lame(u, v)-zn*1.2 for v in (31,45,57)], .65, 'fer_noir', n=5)
    for i, (u, v, r_) in enumerate(((-6,34,2.6), (3,33,2.2), (7,36,1.7), (-2,37,1.5))): charbon(Q(u, v, r_*.5-1.0), r_, 20+i)
with pris(chg):
    for i in range(16):
        u = rd.uniform(-10,10); v = rd.uniform(-10,9); h = rd.uniform(0,1.4)*(1-abs(u)/13); c = W+DP*47; zn = V3((0,-.854,.52)); zn = (zn-DP*zn.dot(DP)).normalized()
        charbon(c+DP.cross(zn).normalized()*u*.85+DP*v*.9+zn*(h+.2), rd.uniform(2.2,3.9), 40+i)

# ================================================================ bras gauche : main à trois doigts, tisonnier couché
W = W_[1]; E = E_[1]; d_ = (W-E).normalized()
with pris(co[1]):
    disque('Poignet_palier', W-d_*4.6, d_, 3.8, 4, 'bronze', .5, 14); barre('Porte_main', E+d_*(L2[1]-8), W-d_*5, 2.2, 'fer_noir')
    a = E-d_*12+V3((8.2,0,0)); b = W+d_*16+V3((8.2,0,0))
    pass
tison = pivot('tisonnier', W+V3((8.2,0,0)), co[1])
with pris(tison):
    barre('Tisonnier', a, b, 1.0, 'acier', n=8); tuyau('Crochet_tison', [b-d_*.5, b+d_*3.5, b+d_*4.5+V3((0,-3,0)), b+d_*2+V3((0,-5.5,.5)), b-d_*1.5+V3((0,-5,0))], .9, 'fer_noir', n=8)
    anneau('Oeil_tison', a-d_*2.2, V3((1,0,0)), 1.3, 2.4, 1.2, 'acier', .2, 10)
with pris(co[1]):
    for t in (4, L2[1]-7): p = E+d_*t; anneau('Collier_tison', p+V3((8.2,0,0)), d_, 1.0, 2.1, 2.6, 'bronze', .2, 10); barre('Bras_collier', p+V3((2.6,0,0)), p+V3((7,0,0)), 1.0, 'bronze')
with pris(poi):
    tour('Paume', arrondir([(0,-4),(3.6,-4),(5,-2.6),(4.6,3),(3,4.4),(0,4.6)], .6), repere(W+V3((0,-1.6,-3)), -d_), 'fer_noir', 10); barre('Arbre_main', W-d_*5.6, W+d_*1, 1.8, 'acier')
    boite('Dos_main', (W.x+4,W.y-2.4,W.z-3.6), (2.2,7,7), 'laiton_mat', .5); couronne_vis(repere((W.x+5.1,W.y-2.4,W.z-3.6), UX), 2.2, 4, .4)
    barre('Tendon', (W.x+3,W.y+1,W.z+1), (W.x+3,W.y-3,W.z-6.5), .35, 'acier_poli')
    tourillon(W+V3((0,-4,-7)), UX, 1.7, 8.6, 'bronze', gr=False)
def doigt(p0, p1, p2, r):
    barre('Phalange', p0, p1, r, 'fer_noir', n=8); disque('Nodule', p1, UX, r*1.35, r*2.2, 'bronze', .2, 8); barre('Phalange', p1, p2, r*.85, 'fer_noir', n=8); barre('Bout', p2, p2+(V3(p2)-V3(p1)).normalized()*1.8, r*.95, 'acier_poli', n=8)
with pris(doi):
    B = W+V3((0,-4,-7))
    for x in (-2.8,0,2.8): doigt(B+V3((x,0,0)), B+V3((x*1.2,-3,-6.4)), B+V3((x*1.2,.2,-11.4)), 1.25)
with pris(pou):
    B = W+V3((-5,-2,-2)); barre('Attache_pouce', W+V3((-2,-2,-2)), B, 1.5, 'bronze'); doigt(B, B+V3((-2.2,-4.6,-3.4)), B+V3((-.4,-6.2,-8.6)), 1.35)

# ================================================================ tablier : toile d'amiante sur cotte de mailles
def tb(a, z, d=0.): 
    k = (89-z)/62.; rx = 17.5+6.5*k; ry = 17.8+3.5*k; return V3(((rx+d)*math.sin(a), 3-(ry+d)*math.cos(a)-1.2*math.sin(a*7)*k*k, z))
with pris(tab):
    A = 1.02
    def bas_z(a): return 29+2.6*math.sin(a*5.3)+1.6*math.sin(a*13)+27*max(0, 1-abs(a)/.22)
    feuille('Toile', [[tb(a, 89-(89-bas_z(a))*t) for t in np.linspace(0,1,9)] for a in np.linspace(-A,A,29)], -.55, 'toile', 60)
    feuille('Mailles', [[tb(a, bas_z(a)+1.5-7.5*t, -.3) for t in (0,.5,1)] for a in np.linspace(-A,A,33)], -.4, 'mailles', 60)
    for a in np.linspace(-A*.98,A*.98,21): anneau('Anneau', tb(a, bas_z(a)-6.2, -.3), tb(a,60,1)-tb(a,60,0), .6, 1.3, .5, 'acier', 0, 7)
    tuyau('Ourlet_haut', [tb(a, 88.4, .3) for a in np.linspace(-A,A,15)], .9, 'fer_noir', lisse=False, n=7)
    for a in (-A, A): tuyau('Ourlet_cote', [tb(a, z, .2) for z in np.linspace(88, bas_z(a), 9)], .55, 'fer_noir', lisse=False, n=6)
    for x in (-13,-8,-3,3,8,13):
        a = math.asin(x/17.6); anneau('Oeillet', tb(a, 87.6, .6), V3((math.sin(a), -math.cos(a), 0)), .5, 1.4, .7, 'laiton', 0, 8)
    # pièce cousue au fil de fer, brûlures rondes
    feuille('Piece_cousue', [[tb(a, z, .5) for z in (58,51,44)] for a in np.linspace(.18,.66,5)], -.35, 'tole_rouillee')
    for a in np.linspace(.2,.64,6):
        for z in (58,44): tuyau('Point', [tb(a-.02, z+1.4, .5), tb(a+.02, z-1.4, .5)], .34, 'fer_blanc', lisse=False, n=4)
    for z in (55,49): tuyau('Point', [tb(.155, z, .45), tb(.215, z, .45)], .34, 'fer_blanc', lisse=False, n=4); tuyau('Point', [tb(.63, z, .45), tb(.69, z, .45)], .34, 'fer_blanc', lisse=False, n=4)
    for a, z, r_ in ((-.6,47,2.2), (-.42,42,1.1), (-.7,62,1.4), (.36,36,1.7), (-.15,72,.9), (.8,39,1.3)):
        n = V3((math.sin(a), -math.cos(a), 0)); disque('Brulure', tb(a, z, .12), n, r_, .4, 'trou', 0, 9)
    plaque_id(tb(-.3, 68, .15), V3((math.sin(-.3), -math.cos(-.3), 0)), [('NEF II', 1.6), ('ÉQUIPE 3', 1.1)], 8.5, 4.6)

# ---------------- usure : suie partout, huile aux joints, laiton poli là où le chiffon passe
for o in list(bpy.data.objects):
    if o.type not in ('MESH','CURVE','FONT') or not o.data.materials: continue
    m = o.data.materials[0].name.split('.')[0]; n = o.name.split('.')[0]
    o['suie'] = .96 if m in ('fer_noir','fonte','tole','peinture_noire','toile') else {'laiton': .25, 'acier_poli': .1, 'verre': .2, 'verre_ambre': .2, 'lueur': 0, 'email_blanc': .25, 'porcelaine': .3, 'acier': .45}.get(m, .8)
    if n in ('Masque_champ',): o['suie'] = .12
    if n.startswith(('Multiplicateur','Poignet_','Pompe_r','Pompe_p')): o['suie'] = .15
    if n in ('Moyeu','Axe','Fut','Tige','Volant_moteur','Pompe','Palier','Semelle','Coque'): o['huile'] = .55

# ================================================================ lampes, vapeur, ancres
lampe((0,-19,124), 5, (1.,.45,.14), 1.6, parent=tor, groupe='atelier'); lampe((0,-33,152), 9, (1.,.55,.2), 1.6, parent=tete)
for x, z, d in ((11.5,190,(0,.15,1)), (-9,178,(0,.1,1))): vapeur((x,23 if x > 0 else 27,z), d, .5 if x > 0 else .3, .12, .9, 'fumee', .0, tor)
vapeur((-7,8,157), (-.2,0,1), .5, .06, 1.4, 'vapeur', .3, tor); vapeur((11,31,95.5), (.2,.7,-1), .2, .04, .4, 'goutte', .4, tor); vapeur((0,42,124), (0,.3,1), .4, .2, .2, 'chaleur', 0, tor)
ancre('regard', (0,-37.5,152.2), (0,-1,0), parent=tete)
ancre('main', W_[-1]+DP*16, (0,-1,0), parent=pel, cote='droite'); ancre('main', W_[1]+V3((-1,-4,-12)), (0,-1,0), parent=poi, cote='gauche')
ancre('prise_vapeur', (9,31,104), (0,1,0), parent=tor); ancre('prise_courant', (-3,26,93.5), (0,1,0), parent=tor)
ancre('interaction', (11,35,143), (0,1,0), parent=tor, action='remonter le barillet, 40 tours')
ancre('interaction', (0,-40,112), (0,-1,0), parent=tor, action='parler au chauffeur')
_vis_poser() if R['mode'] == 'jeu' else None

# ================================================================ mouvement
BI = bas.matrix_world.inverted(); TI = None
bpy.context.view_layer.update(); TI = tor.matrix_world.inverted()
def V(*a): return V3(a)
def corps(dx=0, dy=0, dz=0, lean=0, tw=0, roll=0, br=0):
    placer(bas, dx, dy, dz, br, 0, 0); tourner(tor, x=lean, y=roll, z=tw); bpy.context.view_layer.update()
def jambes(t=None, foulee=0, leve=0):
    for s in (1,-1):
        d = bas.matrix_world@BI@H_[s]-H_[s]; patte(cu[s], ti[s], pi_[s], H_[s], K_[s], A_[s], 0 if t is None else t+(0 if s > 0 else .5), foulee if t is not None else 0, leve, .62, bassin=d)
def jambes_pas(pas):
    """pas : {côté: (avance en y, levée)} ; le pied non levé reste planté"""
    for s in (1,-1):
        y, z = pas[s]; H1 = H_[s]+(bas.matrix_world@BI@H_[s]-H_[s]); A1 = A_[s]+V3((0,y,z)); K1 = cinematique2(H1, A1, (K_[s]-H_[s]).length, (A_[s]-K_[s]).length, (0,-1,0))
        orienter(cu[s], H_[s], K_[s], H1, K1); orienter(ti[s], K_[s], A_[s], K1, A1)
        pi_[s].matrix_world = T(A1-A_[s])@anim._repos_monde(pi_[s]); bpy.context.view_layer.update()
def pas_(t, t0, t1, t2, t3, d):
    """pose le pied à d entre t1 et t2, parti à t0, revenu à t3"""
    u = lisse01(t0,t1,t); w = lisse01(t2,t3,t); return (d*(u-w), 7*(math.sin(math.pi*u)+math.sin(math.pi*w)))
def dans_torse(p): return tor.matrix_world@TI@V3(p)
def bras(s, cible, pli=None, pdir=None, roll=0.):
    """coude par cinématique inverse ; cible du poignet en monde ; pdir : axe voulu de la pelle (monde)"""
    S = dans_torse(S_[s]); pli = V3(pli if pli is not None else (s*.6, 1, -.2)); El = cinematique2(S, cible, L1[s], L2[s], pli); Wr = El+(V3(cible)-El).normalized()*L2[s]
    orienter(ep[s], S_[s], E_[s], S, El); orienter(co[s], E_[s], W_[s], El, Wr)
    if pdir is not None:
        d = V3(pdir).normalized(); orienter(pel, W_[s], W_[s]+DP, Wr, Wr+d)
        if roll: pel.matrix_world = T(Wr)@Matrix.Rotation(math.radians(roll), 4, d)@T(-Wr)@pel.matrix_world; bpy.context.view_layer.update()
    return Wr
def porte_charge(k=0., vol=None):
    """k : taille du tas (0 = vide) ; vol : (position monde, rotation) pendant la jetée"""
    bpy.context.view_layer.update(); c0 = W_[-1]+DP*47
    if vol is None:
        M = pel.matrix_world@anim._repos_monde(pel).inverted(); W2 = M@T(c0)@Matrix.Scale(max(k, .02), 4)@T(-c0)@anim._repos_monde(chg)
    else: W2 = T(vol[0])@Matrix.Rotation(vol[1], 4, 'X')@Matrix.Scale(max(k, .02), 4)@T(-c0)@anim._repos_monde(chg)
    chg.matrix_world = W2
def tete_(lac=0., tan=0., m=0., v=0.): tourner(cou, z=lac*.5); tourner(tete, x=tan, z=lac*.5); tourner(msq, x=-m); placer(volh, 0, 0, -v*1.9); placer(volb, 0, 0, v*1.9)
def clapets(a=0., b=0.): tourner(clap[1], y=a); tourner(clap[-1], y=-b)
def main_(f=0., p=None): tourner(doi, z=f); tourner(pou, z=f*.7 if p is None else p)
def base_(): neutre(); bpy.context.view_layer.update()

def repos(t):
    base_(); r = onde(t); b = onde(t,1,.25); corps(1.8*r, 0, -.8+.6*onde(t,2), 3+1.2*onde(t,2,.1), 2.5*onde(t,1,.1), -1.0*r); jambes()
    bras(-1, dans_torse(W_[-1]+V(0,.5*b,.8*onde(t,2,.3))), pdir=DP+V(.02*b,0,.01*onde(t,2)))
    bras(1, dans_torse(W_[1]+V(1.0*b,-1.5*max(0,onde(t,1,.6)),1.5*max(0,onde(t,1,.6)))))
    g = max(0, onde(t,1,-.2))**3; tete_(22*onde(t,1,.05)*max(0,onde(t,1,.0))**.5 if t < .5 else -10*math.sin(2*math.pi*(t-.5))**2, 3*onde(t,2), 5*g, .35*max(0,onde(t,3,.1))**6)
    main_(14*max(0,onde(t,2,.2))); tourner(tab, x=1.2*onde(t,2,-.15)); clapets(24*max(0,onde(t,4))**8, 18*max(0,onde(t,4,.5))**8); porte_charge(0)
def marche(t):
    base_(); c = onde(t,2,.25); corps(2.2*onde(t,1,.06), 0, -2.6+1.5*c, 11+1.6*onde(t,2), 5*onde(t), 2.0*onde(t,1,.25), 0); jambes(t, 42, 11)
    bras(-1, dans_torse(W_[-1]+V(-1, 8*onde(t,1,.5), 2+2.5*onde(t,2,-.12))), pdir=DP+V(0,.06*onde(t,1,.45),.05*onde(t,2,-.2)))
    bras(1, dans_torse(W_[1]+V(0, 10*onde(t,1,0), 1.5-2*onde(t,2))))
    tete_(-4*onde(t), -6+2.5*onde(t,2,-.1), 3*abs(onde(t,2,-.15)), .1); main_(8); tourner(tab, x=7*onde(t,2,-.33)-3, y=2.5*onde(t,1,-.33)); clapets(30*max(0,onde(t,2,-.1))**4, 24*max(0,onde(t,2,.3))**4); porte_charge(0)
# travail : (t, bassin z, bassin y, inclinaison, torsion, poignet, pelle, rotation de poignet, masque)
K_T = [(0.00,  -1,  0,  8,   0, (-49,-22,68),  (0,-.55,-.84),    0, 34),
       (0.15, -11,  2, 30,  14, (-52,-34,52),  (-.08,-.74,-.67), 0, 40),
       (0.27, -13, -3, 34,   8, (-49,-48,43),  (0,-.86,-.51),    0, 40),
       (0.42,  -6,  2, 14,  12, (-50,-36,72),  (0,-1,-.02),      0, 34),
       (0.53,  -6,  6,  5,  22, (-52,-8,84),   (0,-1,.06),       0, 4),
       (0.64,  -4, -5, 20, -10, (-46,-55,102), (-.04,-.95,.3),    0, 0),
       (0.70,  -3, -6, 22, -14, (-45,-57,106), (-.06,-.88,.47),  150, 0),
       (0.80,  -2, -2, 14,  -8, (-40,-46,94),  (0,-.9,.1),      110, -4),
       (0.90,  -1,  0,  9,  -2, (-48,-28,74),  (0,-.62,-.78),    0, 30),
       (1.00,  -1,  0,  8,   0, (-49,-22,68),  (0,-.55,-.84),    0, 34)]
def cle(t):
    for a, b in zip(K_T, K_T[1:]):
        if a[0] <= t <= b[0]:
            u = (t-a[0])/(b[0]-a[0]); u = u*u*(3-2*u)
            return [ (V3(x).lerp(V3(y), u) if isinstance(x, tuple) else x+(y-x)*u) for x, y in zip(a[1:], b[1:])]
    return [V3(x) if isinstance(x, tuple) else x for x in K_T[-1][1:]]
d_t = (W_[1]-E_[1]).normalized()
def travail(t):
    base_(); dz, dy, lean, tw, wr, pd, rl, mq = cle(t); tr = .25*onde(t,29)*max(0, 1-abs(t-.34)*8)
    recul = lisse01(.74,.84,t)*(1-lisse01(.9,1.0,t))
    corps(tr, dy+8*recul, dz, lean, tw, 0); jambes_pas({1: pas_(t, .73,.83,.9,.99, 24), -1: pas_(t, .5,.6,.78,.9, -13)})
    bras(-1, wr, (-1, .8, .1), pd, rl)
    lg = lisse01(.2,.5,t)*(1-lisse01(.55,.75,t))
    tourner(pv_i, z=-4*rl); tourner(pv_m, z=20*rl)
    bras(1, dans_torse(W_[1]+V(-3*lg, -14*lg, 8*lg+4*lisse01(.6,.7,t)*(1-lisse01(.8,.95,t)))))
    tete_(-tw*.5, 14*lisse01(0,.2,t)*(1-lisse01(.45,.6,t))-4, mq, .55*lisse01(.58,.66,t)*(1-lisse01(.76,.86,t))); main_(30*lg); placer(tison, *(d_t*26*lisse01(.36,.5,t)*(1-lisse01(.58,.72,t))))
    tourner(tab, x=-lean*.55+5*onde(t,3,-.2)); clapets(48*max(0,onde(t,5,.1))**2*lisse01(.3,.45,t)*(1-lisse01(.75,.9,t)), 40*max(0,onde(t,5,.55))**2*lisse01(.3,.45,t)*(1-lisse01(.75,.9,t)))
    if t < .2 or t > .93: porte_charge(0)
    elif t < .66: porte_charge(lisse01(.2,.31,t))
    elif t < .86:
        u = (t-.66)/.2; travail_depart = V(-48,-106,126)
        p = travail_depart+V(3*u, -110*u, 34*u-70*u*u); porte_charge(1-lisse01(.55,1,u), (p, -u*3.4))
    else: porte_charge(0)
def parle(t):
    base_(); corps(0, 0, -.6, 2+2*onde(t,2), 6*onde(t), 1.0*onde(t)); jambes()
    bras(-1, dans_torse(W_[-1]+V(0,0,1.5*onde(t,2))), pdir=DP)
    g = .5-.5*math.cos(2*math.pi*t); bras(1, dans_torse(W_[1]+V(9*g, -12*g+3*onde(t,3)*g, 13*g+3*onde(t,4)*g)))
    bat = abs(onde(t,4))*(.5+.5*onde(t,1,.2)); tete_(14*onde(t,1,.1), 6*onde(t,3), 9*max(0,onde(t,2))**2, .75*bat)
    main_(25-35*g*abs(onde(t,3)), 10*onde(t,3)); tourner(tab, x=1.5*onde(t,2)); clapets(52*bat, 40*abs(onde(t,4,.12))*g); porte_charge(0)
def froid(t):
    base_(); q = .3*onde(t,19)+.2*onde(t,27); r = onde(t); corps(q, 3, -17+.5*r, 30+1.4*r+q, 0, .6*q); jambes()
    bras(-1, V(-40+q,-34,52+q), (-1,.9,.3), V(.28,-.86,-.43))
    bras(1, V(43+q,-30,68+q+.8*r), (.8,1,-.2))
    tete_(5*r+2*q, 22+2*r, -6+3*max(0,onde(t,23))*max(0,r), .8); main_(46+3*q); tourner(tab, x=-18+q*4); clapets(6*max(0,onde(t,2))**6, 0); porte_charge(0)
if not os.environ.get('RAPIDE'):
    cycle('repos', 5.0, repos); cycle('marche', 1.12, marche, avance=.68); cycle('travail', 6.0, travail); cycle('parle', 3.0, parle); cycle('froid', 4.0, froid)
exporter(dict(titre='Chauffeur', matricule='CHAUF 1683', espece='BES-GAB-CHAUF', metier='chauffeur des nefs', masse_kg=170, resume='Un coin penché derrière un masque de laiton à fente de mica, noir de charbon, un bras démesuré fini en pelle.', fiche='docs/bestiaire/gabarits/chauffeurs-et-soutiers.md'), taille=(0,0,190), tolerer=('Graduation','Texte'))
