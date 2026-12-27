"""Porteur, matricule PORT 0908, dit la Commode. Fiche : docs/bestiaire/gabarits/porteurs.md
Forme : deux cuves couchées en bât sur deux piliers courts, tête pendue entre les cuisses sous un auvent, échelle de sept traverses, tour de charge de travers, couronne de tube en débord d'un côté, tubes dressés de l'autre.
Énergie : vapeur des cuves -> moteur et pompe entre les cuves -> huile vers hanches et genoux ; batterie à l'arrière -> tête, pinces, treuil."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import meca, random
demarrer('porteur', 'creature', tol=.15); rd = random.Random(908)
T = Matrix.Translation

# ---------------- mode jeu : mille pièces dans 62 000 triangles. Vis et rivets fondus par bloc, engrenages sans biseau, petits congés supprimés
if R['mode'] == 'jeu':
    import base
    def seg(r, n=None): k = int(math.ceil(math.pi/math.acos(max(-.5, 1-R['tol']/max(r, 1e-3))))); k = min(max(k, 5 if r < .8 else 7), 64); return max(3, min(k, n) if n else k)
    base.seg = meca.seg = seg; _ar, _dv, _pl, _bo = arrondir, meca._developpante, plaque, boite
    def boite(nom, c, d, mat, biseau=.1, Mx=None, sans=''):
        if biseau > .31: return _bo(nom, c, d, mat, biseau, Mx, sans)
        V = [(i*d[0]/2, j*d[1]/2, k*d[2]/2) for i in (-1,1) for j in (-1,1) for k in (-1,1)]; o = maillage(nom, V, [[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]], mat); C = T(V3(c)); o.matrix_world = Mx@C if Mx is not None else C; return o
    def arrondir(p, b=.05, s=None, ferme=False): return list(p) if b < .13 and not ferme else _ar(p, b, 1, ferme)
    def _dent(m, z, trou=0., **k):
        if m > .25 and z > 16: return _dv(m, z, **{**k, 'trou': trou, 'k': 2})
        rp = m*z/2; g = math.pi/z                       # dents de 1 et 2 mm de module : trapèze à trois points
        return [[(q*math.cos(a), q*math.sin(a)) for i in range(z) for q, a in ((rp-1.16*m, 2*g*i-g), (rp+m, 2*g*i-g*.36), (rp+m, 2*g*i+g*.36))]]+([cercle(0, 0, trou)] if trou else [])
    base.arrondir = meca.arrondir = arrondir; meca._developpante = _dent
    def _plate(nom, L, ep, Mx, mat, biseau=.05): return _pl(nom, L, ep, Mx, mat, biseau if nom == 'Plaque_id' else 0)
    meca.plaque = plaque = _plate; VIS = []
    def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): VIS.append((repere(p, n, (p[0]*7+p[2]*13) % 3.1), r, mat, tete))
    meca.vis = vis
    def _vis_poser():
        for mt in {v[2] for v in VIS}:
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
            if r < .43: V += [tuple(Q@V3((r*1.1*math.cos(x), r*1.1*math.sin(x), -r*.25))) for x in a]+[tuple(Q@V3((0,0,r*.42)))]; F += [[b+i, b+(i+1) % 5, b+5] for i in range(5)]; continue
            V += [tuple(Q@V3((r*k*math.cos(x), r*k*math.sin(x), r*z))) for k, z in ((1.05,-.4), (.72,.45)) for x in a]; F += [[b+i, b+(i+1) % 5, b+5+(i+1) % 5, b+5+i] for i in range(5)]+[[b+5+i for i in range(5)]]
        return maillage(nom, V, F, mat, lisse=80.) if V else None
    def ressort(p, q, rayon, r, n, mat='acier'):
        F = repere(p, V3(q)-V3(p)); L = (V3(q)-V3(p)).length; k = int(n*6); return tuyau('Ressort', [F@V3((rayon*math.cos(t), rayon*math.sin(t), L*t/(2*np.pi*n))) for t in np.linspace(0, 2*np.pi*n, k)], r*1.1, mat, lisse=False, n=3, bouts=False)
    def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
        L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); P = lissage(pts, int(L/(r*3.))*2+1); tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.2 if i % 2 else .9 for i in range(len(P))], n=5, bouts=False); collier(P[0], P[2]-P[0], r); collier(P[-1], P[-3]-P[-1], r)
    def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
        p = V3(p); ax = V3(axe).normalized(); h = L/2; nm = seg(r)+3; o_ = R['tol']; R['tol'] = .05 if r > 4 else o_; tour('Moyeu', [(r*.6,-h),(r*.98,-h+.3),(r*.98,-h*.45),(r*.86,-h*.4),(r*.86,h*.4),(r*.98,h*.45),(r*.98,h-.3),(r*.6,h)], repere(p, ax), mat, 17 if r > 4 else nm); R['tol'] = o_
        for s in (1,-1): F = repere(p+ax*s*h, ax*s); tour('Axe', [(r*.62,-.05),(r*.34,-.02),(r*.34,r*.12),(0,r*.14)], F, 'acier'); couronne_vis(F, r*.5, 5, max(.14, r*.085), -.02)
        if gr: graisseur(p+UZ*r*.84, UZ, max(.25, r*.11))
    def rivets_ligne(a, b, n, pas, r, mat='bronze'): a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [n]*k, r, mat)
class fin:
    """grandes masses rondes : corde plus serrée"""
    def __init__(s, t): s.t = t
    def __enter__(s): s.o = R['tol']; R['tol'] = min(s.t, s.o)
    def __exit__(s, *a): R['tol'] = s.o

# ---------------- outils locaux
def feuille(nom, G, ep, mat, lisse=50.):
    """tôle fermée : grille de points G (nu, nv, 3), épaisseur ep vers l'intérieur"""
    G = np.asarray(G, float); a, b = G.shape[:2]; du = np.gradient(G, axis=0); dv = np.gradient(G, axis=1); n = np.cross(du, dv); n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9)
    V = np.concatenate([G.reshape(-1, 3), (G-n*ep).reshape(-1, 3)]); k = a*b; q = lambda i, j: i*b+j; F = []
    for i in range(a-1):
        for j in range(b-1): f = [q(i,j), q(i+1,j), q(i+1,j+1), q(i,j+1)]; F += [f, [k+x for x in f[::-1]]]
    bord = [q(i,0) for i in range(a)]+[q(a-1,j) for j in range(1, b)]+[q(i,b-1) for i in range(a-2, -1, -1)]+[q(0,j) for j in range(b-2, 0, -1)]
    for x, y in zip(bord, bord[1:]+bord[:1]): F.append([y, x, k+x, k+y])
    return maillage(nom, V, F, mat, lisse=lisse)
def anneau(nom, c, d, r0, r1, h, mat, b=.1): return tour(nom, arrondir([(r0,-h/2), (r1,-h/2), (r1,h/2), (r0,h/2)], b), repere(c, d), mat)
def disque(nom, c, d, prof, mat, n=None): return tour(nom, prof, repere(c, d), mat, n)
def rochet(nom, r, z, h, ep, Mx, mat):
    L = []
    for i in range(z): a = 2*np.pi*i/z; L += [((r-h)*math.cos(a), (r-h)*math.sin(a)), (r*math.cos(a+.1/z), r*math.sin(a+.1/z))]
    return plaque(nom, [L]+[cercle(.56*r*math.cos(a), .56*r*math.sin(a), r*.17, 8) for a in np.arange(5)*1.2566], ep, Mx, mat, .05)

# ================= BASSIN : poutres, berceaux, cuves
H = lambda s: V3((23*s, 4, 70)); K = lambda s: V3((23*s, -10, 41)); A = lambda s: V3((23*s, 3, 11.5))
bas = pivot('bassin', (0, 2, 72))
with pris(bas):
    boite('Coffre_bassin', (0,4,72.5), (31,17,12), 'fonte', .8); boite('Pont_cuves', (0,5,78.4), (84,15,3.2), 'fer_noir', .4)
    for y in (-1.5, 11.5):
        for x in (-38,-24,24,38): vis((x,y,80), UZ, .55)
    for s in (1,-1):
        boite('Longrine', (13*s,14,81.2), (4,72,6), 'fer_noir', .5); boite('Flasque_hanche', (30.6*s,4,71), (2,13,18), 'laiton_mat', .5); barre('Axe_hanche', (14*s,4,70), (33*s,4,70), 2.4, 'acier_poli'); disque('Joint_tournant', (32.6*s,4,70), UX*s, arrondir([(0,-1),(3.4,-1),(3.4,.8),(2.2,1),(2.2,2.6),(1.4,3),(0,3)], .12), 'laiton'); couronne_vis(repere((33.3*s,4,70), UX*s), 2.75, 6, .22)
        rivets_ligne((15.52*s,-3,68.5), (15.52*s,11,68.5), UX*s, 3.4, .5)
    boite('Traverse_1', (0,-18,76), (90,5,6), 'peinture_bleue', .5); [boite('Sabot_traverse', (43*s,-18,76), (6,5.8,6.8), 'laiton_mat', .3) for s in (1,-1)]
    for x in (-27,-9,9,27): vis((x,-20.5,76), -UY, .6)
def cuve(s, mat, greffe):
    c = V3((30.5*s, 0, 90)); F = repere((c.x, 27.5, c.z), -UY); r = 10.5
    tour('Cuve', arrondir([(0,-1.6),(5,-1.2),(8.6,.6),(r,3.4),(r,51),(8.6,53.8),(5,55.4),(0,55.9)], 1.2), F, mat)
    for z in (4.6, 27, 49.6): tour('Virole', arrondir([(r-.1,z-1.5),(r+.32,z-1.5),(r+.32,z+1.5),(r-.1,z+1.5)], .12), F, mat if z == 27 else 'laiton_mat')
    for z, n in ((3.7,18),(48.7,18),(50.6,18),(27,14)): rivets([F@V3(((r+.3)*math.cos(a), (r+.3)*math.sin(a), z)) for a in np.arange(n)*2*np.pi/n], [F.to_3x3()@V3((math.cos(a), math.sin(a), 0)) for a in np.arange(n)*2*np.pi/n], .42, 'laiton' if s < 0 else 'acier')
    for y in (-11, 14):
        anneau('Sangle_cuve', (c.x,y,c.z), UY, r-.1, r+.55, 2.6, 'fer_noir' if greffe else 'laiton', .12); boite('Tendeur', (c.x+(r-1.2)*s*.72,y,c.z+(r+.9)*.72), (2.2,3.4,2.2), 'acier', .2, None); 
    if greffe:                                        # rustine de forge sur la cuve gauche
        G = [[(c.x+(r+.45)*math.cos(a), y, c.z+(r+.45)*math.sin(a)) for y in np.linspace(-6,8,4)] for a in np.linspace(math.radians(18), math.radians(-52), 7)]; feuille('Rustine', G, .5, 'zinc')
        rivets([(c.x+(r+.5)*math.cos(a), y, c.z+(r+.5)*math.sin(a)) for a in np.radians((14,-3,-19,-35,-48)) for y in (-5,7)], [(math.cos(a),0,math.sin(a)) for a in np.radians((14,-3,-19,-35,-48)) for y in (-5,7)], .5, 'acier')
with pris(bas):
    with fin(.08): cuve(-1, 'peinture_bleue', False); cuve(1, 'tole', True)
    # droite : raccord d'injection et sa vanne ; gauche : manomètre ; soupape sur chacune (R-M10)
    p = V3((-30.5,-28,90)); tour('Bride_injection', arrondir([(0,-1),(5.2,-1),(5.2,.8),(3.4,1),(3.4,3.2),(4.1,3.4),(4.1,5.4),(3.5,5.8),(2.6,5.8),(2.6,2.6),(0,2.6)], .15), repere(p,-UY), 'laiton'); couronne_vis(repere(p+V3((0,-.8,0)),-UY), 4.4, 8, .3); disque('Clapet', p+V3((0,-3.2,0)), -UY, [(2.6,0),(1.2,.7),(0,.7)], 'acier_poli')
    ancre('prise_vapeur', p+V3((0,-6,0)), -UY)
    tour('Col_manometre', [(4.6,-1),(4.6,.6),(2.6,.9),(2.6,4.6),(0,4.6)], repere((30.5,-28,90),-UY), 'laiton'); couronne_vis(repere((30.5,-28.5,90),-UY), 3.8, 6, .28); cadran(repere((30.5,-30,90),(0,-1,.12)), 6, 20, 16, 13.4, 20, animer=(.035,2.2))
    for s in (1,-1):
        b = V3((30.5*s-9*s,-22,95.5)); d = V3((-.75*s,-.1,1)).normalized(); tour('Soupape', arrondir([(1.9,-1.5),(1.9,1),(1.2,1.2),(1.2,2.4),(1.7,2.6),(1.7,3.6),(.6,3.9),(.6,5.6),(0,5.6)], .1), repere(b,d), 'laiton'); barre('Levier_soupape', b+d*4.6+V3((-1.6*s,0,0)), b+d*4.4+V3((5*s,-1,1.2)), .28, 'acier')
        conduite([(22.5*s,-3,84.5),(18*s,-3,84.5),(18*s,-8,87),(14.5*s,-8,87)], .9, 'cuivre', coude=1.8)
    # batterie nickel-fer, arrière
    yb = 15; boite('Bac_batterie', (0,yb,92.2), (25,15,15.6), 'tole', .4); boite('Couvercle_batterie', (0,yb,100.2), (26,16,1.6), 'fer_noir', .3)
    for x in (4.4,9.8): barre('Borne', (x,yb+7.4,96), (x,yb+10.6,96), 1.3, 'cuivre'); anneau('Collet_borne', (x,yb+7.8,96), UY, 1.2, 2.2, .8, 'porcelaine')
    tuyau('Poignee_batterie', coudes([(-10,yb+7.4,94),(-10,yb+11,94),(-3,yb+11,94),(-3,yb+7.4,94)], 1.4), .5, 'acier', lisse=False)
    for x in (-10.5,10.5): boite('Loquet', (x,yb+7.9,86.6), (2,1,4), 'laiton', .15)
    ancre('prise_courant', (7,yb+11,96), UY)
    [boite('Demi_entretoise', (9.8*s,46.5,80.4), (10.4,5,7), 'fer_noir', .5) for s in (1,-1)]
    for s in (1,-1): boite('Joue_bequille', (5.6*s,49,76.5), (1.6,9,14), 'fonte', .3); vis((13*s,49,81), UY, .6)
    barre('Axe_bequille', (-7.4,50,74), (7.4,50,74), 1.5, 'acier_poli')
    disque('Poulie_cable', (8.6,50,79), UX, [(0,-.7),(2.6,-.7),(1.9,-.15),(1.9,.15),(2.6,.7),(0,.7)], 'bronze'); barre('Axe_poulie', (5,50,79), (9.6,50,79), .5, 'acier')

# ================= MOTEUR ET POMPE entre les cuves
with pris(bas):
    boite('Bloc_moteur', (0,-6,91), (30,13,14), 'fonte', .8)
    for z in np.linspace(86.5,95.5,6): boite('Ailette', (-9.5,-13.4,z), (9,2.4,.55), 'fonte', .1)
    E = repere((-6.6,-20.8,96), -UY); ax, w = train('Multi', E, [(.4,14,38,-.12),(.4,14,32,-1.95)], 1.1, ('laiton','laiton'), 1.7)
    q = ax[2].translation; tour('Pompe_huile', arrondir([(0,1.4),(3.2,1.4),(3.2,2.4),(5.6,2.7),(5.6,4.6),(4.9,5),(4.9,7.6),(0,7.6)], .3), repere(q,UY), 'bronze', 18); couronne_vis(repere(q+UY*2.7,-UY), 4.7, 8, .36)
    for a in ax: barre('Canon', a@V3((0,0,-1)), a@V3((0,0,4.2 if a is not ax[0] else 1)), 1.05, 'acier', n=8)
    for a in ax[:2]: q = a.translation; barre('Palier_moteur', q+UY*1.2, q+UY*8.5, 2.1, 'bronze')
    cy = V3((-9.5,-15,96)); 
    for x in (-13.5,-10): 
        o = barre('Queue_tiroir', (x,-14.6,84), (x,-14.6,103), .55, 'acier_poli'); piston(o, 2.4, 1.1, .0 if x < -11 else .5, bas); anneau('Presse_tiroir', (x,-14.6,97.6), UZ, .5, 1.3, 1.8, 'laiton')
    for x in (4,9): conduite([(x*1.6,-12.4,88),(x*1.6,-16.5,88),(x*1.6+(3 if x > 5 else 0),-16.5,83.5)], .7, 'cuivre', coude=1.4)
    ancre('interaction', (0,-24,90), -UY, action='graisser')

# ================= TÊTE DE VENTRE
with pris(bas):
    flexible([(9,22.2,88),(9,25.6,84),(9.6,22,75),(8,15.5,64.8),(5.4,5,63.6),(3.4,-4,68.4)], .75)
    boite('Potence_tete', (0,-8.5,69.8), (11,10,5.4), 'fonte', .5)
    G = [[(16.6*u, -5-32*v, 72.4-8.6*v**1.4-5.2*abs(u)**2.4*(1-.15*v)) for u in np.linspace(-1,1,13)] for v in np.linspace(0,1,8)]; feuille('Auvent', G, .45, 'peinture_bleue')
    balayage('Ourlet_auvent', [V3(p)+V3((0,-.2,-.2)) for p in G[-1]], rectangle(.9,1.3), 'laiton')
    for v in (1,3,5): rivets([V3(G[v][i])+V3((0,0,.05)) for i in (1,4,8,11)], [V3((0,-.25,1))]*4, .42, 'laiton')
    for s in (1,-1): barre('Hauban_auvent', (12*s,-19,74.6), (11.6*s,-31.6,66.2), .55, 'fer_noir'); boite('Chape_auvent', (12*s,-20.6,74.4), (2.2,2.2,2.6), 'laiton_mat', .2); vis((11.6*s,-31.8,66.4), (0,-.3,1), .55)
cou = pivot('cou', (0,-9,67), bas)
with pris(cou): barre('Col', (0,-9,59), (0,-9,67.6), 3.3, 'acier_poli'); anneau('Bague_col', (0,-9,64), UZ, 3.2, 4.4, 2.2, 'bronze')
with pris(bas): pc = pivot('pignon_cou', (0,-15.8,66.2), bas, UZ)
with pris(cou): roue('Couronne_cou', .4, 22, 1.3, repere((0,-9,66.2), UZ)@Matrix.Rotation(-math.pi/2, 4, 'Z'), 'laiton', trou=3)
with pris(pc): roue('Pignon_lacet', .4, 12, 1.5, repere((0,-15.8,66.2), UZ)@Matrix.Rotation(math.pi/2+math.pi/12, 4, 'Z'), 'acier', trou=.4); barre('Arbre_lacet', (0,-15.8,65.4), (0,-15.8,73.6), .6, 'acier_poli')
tete = pivot('tete', (0,-9,60), cou)
CY = -13
def coupe(rx, ry, z, k=1., n=26, e=2.7): return [(k*rx*math.copysign(abs(math.cos(a))**(2/e), math.cos(a)), CY+k*ry*math.copysign(abs(math.sin(a))**(2/e), math.sin(a)), z) for a in np.arange(n)*2*np.pi/n]
PT = [(5.5,5,40.6),(9.6,8.2,41.6),(12,10.2,45),(13,11,50),(13,11,54.5),(12,10.2,58),(9,7.8,60.4),(4.6,4.4,61.6)]
with pris(tete):
    V = [p for q in PT for p in coupe(*q)]; n = 26; F = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(len(PT)-1) for j in range(n)]+[list(range(n-1,-1,-1)), [(len(PT)-1)*n+j for j in range(n)]]; maillage('Calotte', V, F, 'fer_noir', lisse=42)
    balayage('Couture_calotte', coupe(13,11,56.2,1.0), rectangle(.7,1.7), 'laiton_mat', ferme=True); q = coupe(13.35,11.35,56.2,1.,22); rivets(q, [(p[0]*.7, p[1]-CY, 0) for p in q], .36, 'acier')
    I = V3((0,-.978,-.208)); Hh = UX.cross(I)*-1; mq = base3((0,-24,51.6), UX, I)
    plaque('Lunette', [[(x-7.4, y) for x, y in capsule(14.8,5.7,5.1)]], 1.6, mq, 'laiton', .2)
    boite('Pontet', (0,-25.4,51.8), (3.2,1.6,3.2), 'laiton_mat', .3); vis((0,-26.2,51.7), I, .45, tete='fendue')
    couronne_vis(mq@T((-7.4,0,.7)), 5.45, 6, .24, a0=.5); couronne_vis(mq@T((7.4,0,.7)), 4.8, 6, .24, a0=.5)
    yeux = []
    for s, r in ((-1,4.8),(1,4.2)):                  # l'oeil gauche, remplacé, est plus petit et cerclé de cuivre
        d = (I+V3((.12*s,0,0))).normalized(); c = V3((7.4*s,-24.6,51.5)); m = 'laiton' if s < 0 else 'cuivre'; L = repere(c, d)
        tour('Fut_optique', arrondir([(r,-1),(r,1.6),(r*.9,1.8),(r*.9,3),(r*1.02,3.2),(r*1.02,5),(r*.86,5.3),(r*.8,5),(r*.76,3.4),(r*.72,2.2)], .1), L, m, 22)
        tour('Iris', [(r*.76,2.9),(r*.62,2.1),(r*.6,1.3)], L, 'laiton_mat', 14); tour('Fond_oeil', [(r*.64,1.32),(0,1.32)], L, 'trou', 14); tour('Halo_oeil', [(r*.61,1.36),(r*.5,1.75),(r*.18,2.)], L, 'lueur', 14); tour('Lueur_oeil', [(r*.24,1.7),(r*.15,2.15),(0,2.25)], L, 'lampe', 9); tour('Anneau_lueur', [(r*.75,2.98),(r*.66,2.74)], L, 'lueur', 9)
        tour('Lentille', [(r*.79*math.sin(t), 3.1+r*.34*math.cos(t)) for t in np.linspace(1.57,0,5)], L, 'verre', 18)
        ancre('regard', c+d*6, d); lampe(c+d*7, 48, (1.,.6,.24), 5.5, d=d+V3((0,0,-.35)), angle=110, groupe='logis'); yeux.append((c, d, r))
    # anche grave : sept lames de bronze dans leur sommier
    boite('Sommier_anche', (0,-22.6,44), (13,4.4,4.6), 'laiton_mat', .4)
    for i in range(7): x = -4.8+1.6*i; boite('Lumiere_anche', (x,-24.82,44), (.95,.1,3.3), 'trou', .02); boite('Lame_anche', (x,-24.9,43.7), (.6,.12,2.6), 'bronze', .02)
    for x in (-5.9,5.9): vis((x,-24.8,44), -UY, .26, tete='fendue')
    # hublot de tempe droite : balancier du régulateur, 18 000 alternances/h
    h = repere((-12.7,-12.5,50.5), -UX); tour('Hublot', arrondir([(4.2,-.4),(4.2,1.7),(3.6,2),(3.3,1.8),(3.3,.5)], .12), h, 'laiton', 22); tour('Fond_hublot', [(3.6,.75),(0,.6)], h, 'trou', 16); barre('Axe_balancier', h@V3((0,0,.4)), h@V3((0,0,1.4)), .45, 'acier_poli'); o = plaque('Balancier', [cercle(0,0,2.7,18)]+[[(2.2*math.cos(a), 2.2*math.sin(a)) for a in np.linspace(b+.14,b+1.95,6)]+[(.42*math.cos(b+1.05), .42*math.sin(b+1.05))] for b in (0,2.094,4.189)], .3, h@T((0,0,1.05)), 'laiton', .03); oscillant(o, 2.2, 2.5, 0, tete); tour('Verre_hublot', [(3.4,1.6),(2,1.95),(0,2.05)], h, 'verre', 18); couronne_vis(h, 3.85, 6, .18, 1.75, tete='fendue')
    # tempe gauche : cornet d'écoute et prise du faisceau
    g = repere((12.6,-13,49.5), V3((1,-.25,.1))); tour('Cornet', arrondir([(1.2,-.6),(1.2,1.2),(1.6,2),(2.9,3),(3.3,3.2),(3.1,3.3),(1.4,2.1),(0,1.8)], .1), g, 'cuivre', 16)
    # oeil arrière
    tour('Oeil_arriere', arrondir([(3.2,-1.4),(3.2,.6),(2.6,.8),(2.6,2.6),(2.2,2.8),(1.9,1.4),(0,1.4)], .1), repere((0,-2.3,49),(0,1,-.25)), 'laiton'); tour('Lueur_arriere', [(2.,1.35),(1.7,1.5),(.8,1.9),(0,2)], repere((0,-2.3,49),(0,1,-.25)), 'lueur', 12); lampe((0,2.5,48), 22, (1.,.6,.24), 3, d=(0,1,-.35), angle=130, groupe='logis')
    for x in (-5,0,5): tour('Event_tete', arrondir([(1,-1),(1,1.8),(1.35,2.1),(1.35,2.7),(.8,2.7),(.7,1.6),(0,1.6)], .08), repere((x,-6.2+abs(x)*.1,60), (x*.03,.35,1)), 'laiton', 10)
    vapeur((0,-4,63), (0,.8,.6), .35, .06, .5, rythme=.4)
paup = []
for (c, d, r), s in zip(yeux, (-1,1)):
    o = c+d*2.4; pv = pivot('paupiere', o, tete); paup.append(pv); R_ = r*1.24
    with pris(pv):
        G = [[o+V3((R_*math.sin(b), -R_*math.cos(b)*math.cos(a), R_*math.cos(b)*math.sin(a))) for b in np.radians(np.linspace(-74,74,9))] for a in np.radians(np.linspace(100,30,5))]; feuille('Paupiere', G, .28, 'tole' if s > 0 else 'laiton_mat')
        for t in (1,-1): disque('Tourillon_paupiere', o+UX*t*r*1.05, UX*t, [(0,-.2),(.75,-.2),(.75,.75),(.4,.9),(0,.9)], 'acier', 8)
meche = pivot('meche', (0,-26.4,55.6), tete, I)
with pris(meche): barre('Bras_meche', (0,-26.6,55.6), (-6.6,-30.6,55.4), .22, 'acier'); barre('Meche', (-8.6,-30.9,55.6), (-4.4,-30.9,55.2), .5, 'toile'); disque('Axe_meche', (0,-26.2,55.6), I, [(0,-1.6),(.9,-1.6),(.9,.6),(0,.8)], 'laiton', 8)

# ================= JAMBES
cu = {}; ti = {}; pi_ = {}; dg = {}
for s in (1,-1):
    h, k, a = H(s), K(s), A(s); X = UX*s; vieux = s > 0
    cu[s] = pivot('cuisse', h, bas); ti[s] = pivot('tibia', k, cu[s]); pi_[s] = pivot('pied', a, ti[s]); m = 'fer_noir'
    ph = V3((23*s,14.6,63.5)); qh = V3((23*s,4.6,31.5)); pv = V3((34*s,-18,71.5)); qv = V3((34*s,-3.7,54))
    with pris(cu[s]):
        for d in (4.7,-4.7): longeron(h, k, UX, 7.4, 6.4, 1.4, d, ('peinture_bleue' if not vieux else 'tole') if d*s > 0 else 'acier', 2); longeron(h, ph, UX, 6.4, 3.4, 1.2, d*.72, m, 0)
        tourillon(h, UX, 6.2, 11.6, 'laiton'); barre('Entretoise_cuisse', (17.6*s,-2.5,57), (28.4*s,-2.5,57), 1.7, 'acier'); barre('Axe_verin', (18.6*s,14.6,63.5), (27.4*s,14.6,63.5), 1.3, 'acier_poli'); barre('Teton_verin', (27*s,-3.7,54), (36*s,-3.7,54), 1.5, 'acier_poli'); anneau('Bossage_verin', (29.2*s,-3.7,54), UX, 1.4, 3, 2.4, 'bronze')
        flexible([(34.6*s,5.6,68.4),(35.5*s,11,64),(31*s,17.5,60),(25.5*s,14,58),(23*s,11.2,56)], .6)
    with pris(ti[s]):
        for d in (3.3,-3.3): longeron(k, a, UX, 5.8, 4.8, 1.3, d, 'acier' if vieux else m, 2); longeron(k.lerp(a,.42), qh, UX, 4.2, 2.8, 1.1, d*.86, m, 0)
        tourillon(k, UX, 4.9, 12.4, 'bronze'); barre('Axe_talon', (19.4*s,4.6,31.5), (26.6*s,4.6,31.5), 1.2, 'acier_poli')
        rochet('Rochet_genou', 6.5, 36, .75, 2.2, base3(k+X*7.7, UY, X), 'laiton'); disque('Moyeu_rochet', k+X*8.6, X, arrondir([(0,0),(2.8,0),(2.8,.9),(1.5,1.1),(1.5,1.9),(0,1.9)], .1), 'acier'); couronne_vis(repere(k+X*9.4, X), 2.15, 5, .22)
        u = (a-k).normalized(); f = V3((0,-u.z*-1,0)); f = V3((0, u.z, -u.y)).normalized(); f = f if f.y < 0 else -f     # normale avant du tibia
        G = [[k+u*(5.5+21*v)+f*((6.6-1.1*v)*math.cos(b)*1.02-.6)+UX*((7.2-1.3*v)*math.sin(b)) for b in np.radians(np.linspace(-98,98,13))] for v in np.linspace(0,1,6)]; feuille('Jambiere', G, .45, 'peinture_bleue' if not vieux else 'tole')
        for v in (0,5): balayage('Jonc_jambiere', G[v], rectangle(.7,1.1), 'laiton_mat', haut=u)
        for j in (1,3,9,11): rivets([V3(G[v][j])+(V3(G[v][j])-(k+u*(5.5+4.2*v))).normalized()*.1 for v in (1,2,3,4)], [V3(G[2][j])-(k+u*(5.5+8.4))]*4, .4, 'acier')
        if vieux: boite('Rustine_jambiere', (0,0,0), (6,.5,8), 'zinc', .1, base3(k+u*16+f*5.6, UX, -u)); [vis(k+u*(16+z)+f*5.85+UX*x, f, .32, tete='fendue') for x in (-2.2,2.2) for z in (-3,3)]
        else: plaque_id(k+u*13+f*5.75, f, [('0908',2.6)], 8.4, 4.2, haut=-u)
    verin(ph, qh, 5.4, 2.5, .5, 'fer_noir', pivots=(cu[s], ti[s])); verin(pv, qv, 4., 1.8, .4, 'fer_noir', prises=False, pivots=(bas, cu[s]))
    with pris(bas): boite('Chape_hanche', (34*s,-18,72.6), (5,4.2,3.4), 'fonte', .3); barre('Axe_chape', (31*s,-18,71.5), (37*s,-18,71.5), .9, 'acier_poli'); conduite([(37.4*s,9,79),(37.4*s,9,74),(37.4*s,4,70),(35*s,4,70)], .75, 'cuivre', coude=2)
    # doigt de rochet, levé par came au balancement
    D0 = V3((30.7*s,-1.6,46.4)); dg[s] = pivot('doigt', D0, cu[s])
    with pris(cu[s]): barre('Axe_doigt', (27.6*s,-1.6,46.4), (32.8*s,-1.6,46.4), .7, 'acier_poli'); ressort((30.7*s,-.2,51.4), (30.7*s,.4,46.6), .8, .16, 5)
    with pris(dg[s]): plaque('Doigt', [[(-1.4,-1.2),(1.2,-1.3),(4.6,-1.9),(5.3,-.9),(1.4,1.2),(-1.4,1.2)]], 1.8, base3(D0, (0,-.9,-.44), X), 'acier_poli', .1)
    with pris(pi_[s]):
        x = 23*s; tourillon(a, UX, 3.9, 12.2, 'laiton_mat', gr=False); boite('Semelle', (x,1,1.9), (18,40,1.8), 'fer_noir', .4); boite('Table_pied', (x,2,6.4), (15,26,1.6), 'fer_noir', .4)
        for y in np.linspace(-15,17,5): boite('Crampon', (x,y,.65), (17,4,1.3), 'fonte', .3)
        for d in (5.2,-5.2): plaque('Joue_cheville', [[(-8,-4.6),(9,-4.6),(4.2,1.8),(3.2,3.6),(0,4.6),(-3.2,3.6),(-4.4,1.4)]], 1.3, base3((x+d,3,a.z), UY, UX), m, .12)
        for y in (-8.5,12.5):
            for d in (-5.4,5.4): ressort((x+d,y,2.6), (x+d,y,5.8), 1.5, .38, 2.4); vis((x+d,y,7.2), UZ, .5)
        G = [[(x+8.8*u, y, z*(1-.28*abs(u)**3)) for u in np.linspace(-1,1,9)] for y, z in ((-11,6.6),(-15,5.9),(-18.2,4.4),(-19.8,2.4))]; feuille('Coque_orteil', G, .5, 'laiton' if not vieux else 'acier'); rivets([(x+u,-11.8,z) for u, z in ((-6,6.05),(-2,6.6),(2,6.6),(6,6.05))], [(0,-.15,1)]*4, .4, 'acier')

# ================= BRAS DE CALAGE
ep = {}; co = {}; po = {}; ma = {}
for s in (1,-1):
    P = V3((51.5*s,-10,86)); E = V3((54*s,8,64)); W = V3((50.5*s,-15,54)); g = s > 0; ep[s] = pivot('epaule', P, bas); co[s] = pivot('coude', E, ep[s]); po[s] = pivot('poignet', W, co[s]); d = (W-E).normalized(); mt = 'fer_noir' if g else 'laiton'
    with pris(bas): boite('Console_bras', (46*s,-13,86), (2.4,16,11), 'fonte', .5); [vis((47.2*s,y,z), UX*s, .4) for y in (-19,-16.5) for z in (82.5,89.5)]; disque('Moteur_palettes', (47*s,-10,86), UX*s, arrondir([(0,0),(5.4,0),(5.4,1.8),(0,1.8)], .2), 'fer_noir')
    with pris(ep[s]):
        tourillon(P, UX, 4.8, 6, 'laiton_mat'); [longeron(P, E, UX, 4.4, 3.4, .9, q, m, 2) for m, q in (('fer_noir',2.1),('fer_noir',-2.1))]
    fd = V3((0, d.z, -d.y)); fd = fd if fd.z > 0 else -fd
    with pris(co[s]):
        tourillon(E, UX, 3.1, 6.2, 'bronze'); L = repere(E, d); ll = (W-E).length
        tour('Avant_bras', arrondir([(0,1.5),(2.5,1.5),(2.9,3.5),(2.9,8),(3.3,8.2),(3.3,9.6),(2.7,9.8),(2.1,ll-5),(2.7,ll-4.8),(2.7,ll-2.6),(1.5,ll-2),(0,ll-2)], .12), L, mt); couronne_vis(repere(E+d*9.6, d), 2.95, 6, .16)
        q = E-d*4.2+UZ*3.4; longeron(E, q, UX, 2.6, 1.7, 1.6, 0, 'acier', 0)
        if g: anneau('Collier_greffe', E+d*13, d, 2.2, 3.4, 2, 'zinc'); vis(E+d*13+UZ*3.2, UZ, .4)
    verin(P+V3((0,5,-.4)), q, 2.9, 1.3, .42, 'fer_noir', prises=False, pivots=(ep[s], co[s]))
    with pris(ep[s]): barre('Teton_bras', P+V3((-2.6,5,-.4)), P+V3((2.6,5,-.4)), .8, 'acier_poli')
    flex = [(47.4*s,-6,82),(49.6*s,-1.5,80),(50*s,2.5,82.4),(51.6*s,-3.6,84.4)]
    with pris(bas): flexible(flex, .45)
    with pris(po[s]):
        tourillon(W, UX, 2.4, 5.4, 'laiton_mat', gr=False); Mm = base3(W+d*2.2, UX, d); boite('Paume', (0,0,1.6), (4.6,5.6,3.2), 'fer_noir', .4, Mm)
    ma[s] = []; ph = 0.
    for i, t in enumerate((1,-1)):
        c = Mm@V3((0, 1.4*t, 3.6)); mp = pivot('mors', c, po[s]); ma[s].append(mp)
        with pris(mp):
            B = base3(c, d, UX)          # x le long de la main, y perpendiculaire
            roue('Secteur_mors', .2, 14, 1.5, B@Matrix.Rotation(math.pi/2+(math.pi/14 if i else 0), 4, 'Z'), 'laiton', trou=.45); sg = 1 if (B.to_3x3()@UY).dot((Mm.to_3x3()@UY)*t) > 0 else -1
            for x in (-1.5,1.5): plaque('Mors', [[(px, py*sg) for px, py in ((-1,.4),(-.5,1.3),(1.6,2.8),(5,3.2),(8.6,1.5),(10,-.8),(8.8,-.9),(7.8,0),(6.6,.2),(5.6,1.1),(4,1.2),(2.4,.7),(1,-.6),(-.5,-.6))][::sg]], .75, B@T((0,0,x)), 'acier', .1)
            barre('Axe_mors', c-UX*2.5, c+UX*2.5, .6, 'acier_poli'); boite('Patin', (7.9,-.2*sg,0), (2.6,.9,3.8), 'acier_poli', .15, B)
    ancre('main', W+d*12, d, parent=po[s], cote='gauche' if s > 0 else 'droite')

# ================= BÉQUILLE À ROCHET
PB = V3((0,50,74)); SB = V3((0,94,5)); ub = (SB-PB).normalized(); LB = (SB-PB).length
gb = pivot('guide_bequille', PB, bas); cb = pivot('bequille', PB, gb); sb = pivot('sabot', SB, cb); clq = pivot('cliquet', PB+V3((0,3.9,3.4)), gb); nb = V3((0,-ub.z,ub.y)); nb = nb if nb.y > 0 else -nb
with pris(gb): tour('Fourreau', arrondir([(3.15,-7),(4.7,-7),(4.7,-5),(4,-4.6),(4,4.6),(4.7,5),(4.7,7),(3.15,7)], .2), repere(PB, ub), 'laiton'); boite('Porte_cliquet', (0,0,0), (3.4,3,4.4), 'fonte', .3, base3(PB+nb*4.6-ub*4.4, UX, nb)); ressort(PB+nb*5.6-ub*2.4, PB+nb*5+ub*1.6, .7, .16, 5)
with pris(clq): plaque('Cliquet', [[(-1.6,1),(-1.6,-.8),(3,-1.6),(4.6,-.6),(3.4,.4),(0,1.2)]], 1.6, base3(PB+nb*5-ub*2.2, ub, UX), 'acier_poli', .1)
with pris(cb):
    barre('Tube_bequille', SB, SB-ub*108, 3, 'acier', .3); n = 34; pas = 2.1; L = [(0,-.9)]
    for i in range(n): L += [(i*pas, 0), (i*pas+pas*.95, .95)]
    L += [(n*pas,-.9)]; plaque('Dents_bequille', [L], 1.6, base3(SB-ub*(24+n*pas)+nb*2.9, ub, UX), 'acier_poli', .08)
    anneau('Bague_haute', SB-ub*106.5, ub, 2.9, 3.9, 2.4, 'laiton'); anneau('Bague_basse', SB-ub*12, ub, 2.9, 4, 3, 'laiton'); barre('Oeillet_cable', SB-ub*12, SB-ub*12+UX*8.6, .7, 'acier'); disque('Boule_sabot', SB, UX, arrondir([(0,-3.4),(2.9,-3.4),(2.9,3.4),(0,3.4)], .3), 'bronze')
    anneau('Repere_rouge', SB-ub*18, ub, 2.9, 3.12, 5, 'peinture_rouge', .05)
with pris(sb):
    boite('Semelle_sabot', (0,94,.9), (18,12,1.8), 'fonte', .4); [boite('Joue_sabot', (4.2*t,94,4.4), (1.4,6,7), 'fer_noir', .4) for t in (1,-1)]; barre('Axe_sabot', (-5.6,94,5), (5.6,94,5), 1.1, 'acier_poli'); [vis((x,y,1.7), UZ, .5) for x in (-7,7) for y in (91,97)]
Y0 = V3((8.6,50,76.6)); Y1 = SB-ub*12+UX*8.6; dc = (Y1-Y0).normalized()
viser(barre('Cable_haut', Y0, Y0+dc*39, .32, 'acier', n=5), bas, Y0, cb, Y1); viser(barre('Cable_bas', Y1, Y1-dc*39, .3, 'acier', n=5), cb, Y1, bas, Y0)

# ================= BÂT À ÉCHELONS
bat = pivot('bat', (0,-18,79), bas); TZ = [96,116,136,156,176,196]
with pris(bat):
    for s in (1,-1):
        balayage('Longeron_bat', [(43*s,-18,73),(43*s,-18,211)], [(-2,-2.6),(2,-2.6),(2,-1.6),(-1,-1.6),(-1,1.6),(2,1.6),(2,2.6),(-2,2.6)] if s > 0 else [(2,2.6),(-2,2.6),(-2,1.6),(1,1.6),(1,-1.6),(-2,-1.6),(-2,-2.6),(2,-2.6)], 'fer_noir', haut=UY)
        disque('Chapeau_longeron', (43*s,-18,211), UZ, [(0,-1),(3,-1),(3,.4),(1.2,1.6),(0,1.8)], 'laiton', 12)
    for i, z in enumerate(TZ):
        dz = -3.2 if i == 3 else 0                     # goupille cisaillée : la traverse penche d'un cran à gauche
        a, b = V3((-42,-18,z)), V3((42,-18,z+dz)); barre('Traverse', a, b, 1.9, 'acier', .1)
        for s, p in ((-1,a),(1,b)):
            boite('Etrier', (p.x-1.2*s,-18,p.z), (4.6,6.4,5.6), 'laiton_mat' if (i+s) % 3 else 'fonte', .3); barre('Goupille', (p.x-1.4*s,-22.6,p.z), (p.x-1.4*s,-13.8,p.z), .5, 'acier_poli')
# régulation : barillet, rouage, cahier de cames, sur platine de laiton
rot_c = None
with pris(bat):
    yp = -21.6; plaque('Platine', [arrondir([(-17,-12),(14,-12),(14,5),(8,12),(-17,12)], 1.6, ferme=True), cercle(5.4,-7.6,2.4), cercle(-1.4,7.4,2.4), cercle(-14.6,-9,1.8)], .8, base3((-4,yp,126), UX, -UY), 'peinture_bleue', .1)
    for x, z in ((-19,116),(8,116),(-19,136),(2,136)): barre('Entretoise_platine', (x,-18,z), (x,yp-.2,z), 1.1, 'acier'); vis((x,yp-.4,z), -UY, .5)
    R0 = repere((-13.2,yp-1.4,127.4), -UY); axr, wr = train('Rouage', R0, [(.4,40,14,-.6),(.4,34,12,.75),(.4,28,12,-.9)], .03, ('laiton','laiton'), 1.)
    for a in axr: q = a.translation; anneau('Chaton', (q.x,yp-.5,q.z), UY, .5, 1.7, 1., 'bronze'); barre('Canon', a@V3((0,0,-.4)), a@V3((0,0,3.5)), 1., 'acier', n=8)
    tour('Barillet', arrondir([(0,.6),(3.3,.6),(3.3,4.4),(2.8,4.8),(0,4.8)], .2), R0, 'laiton_mat'); boite('Carre_remontage', (0,0,5.6), (.9,.9,1.8), 'acier_poli', .05, R0); couronne_vis(R0, 2.2, 6, .26, 4.7, tete='fendue')
    ancre('interaction', R0@V3((0,0,7)), -UY, action='remonter_barillet')
    fin = axr[-1].translation; tour('Volant_regulation', arrondir([(2.2,-.5),(2.9,-.5),(2.9,.5),(2.2,.5),(2.2,-.5)], .1), repere((fin.x,fin.y-5.8,fin.z), -UY), 'laiton'); barre('Traverse_volant', (fin.x-2.4,fin.y-5.8,fin.z), (fin.x+2.4,fin.y-5.8,fin.z), .3, 'acier'); barre('Pivot_volant', (fin.x,fin.y-1,fin.z), (fin.x,fin.y-6.4,fin.z), .4, 'acier_poli')
    # cahier de cames : douze disques sur un arbre, douze palpeurs
    Mx = base3((-22,-25.4,144.5), UZ, UX); pr = [(0,0),(.9,0),(.9,1.4)]; cam = {}
    for i in range(12): z = 1.4+2.1*i; pr += [(1.9,z),(1.9,z+1.1),(1.1,z+1.1),(1.1,z+2.1)]; cam[len(pr)-4] = cam[len(pr)-3] = i
    pr += [(.9,30),(0,30)]; pr[-3] = (.9, 26.7)
    def lobe(a, k): r = np.zeros(np.broadcast(a, k).shape); [r.__setitem__(slice(None), r+np.where(k == kk, .95*np.clip(np.cos(a-i*2.1), 0, 1)**2+.35*np.clip(np.cos(2*a+i*1.3), 0, 1), 0)) for kk, i in cam.items()]; return r
    o = tour('Cahier_de_cames', pr, Mx, 'laiton', 12, lobe); rotor(o, .12, bat)
    for x in (-22.5,8): boite('Palier_cames', (x,-22.6,142.6), (1.8,8.4,8), 'fonte', .4); vis((x,-26.8,142), -UY, .4)
    barre('Axe_palpeurs', (-22,-22.4,149), (8,-22.4,149), .5, 'acier_poli'); boite('Pied_palpeurs', (-7,-20.6,150.5), (31,4.4,1.4), 'fer_noir', .2)
    for i in range(12): x = -20.05+2.1*i; barre('Palpeur', (x,-22.4,149), (x,-26.6,147.6), .32, 'acier', n=4)
    plaque_id((24,-20.9,126), -UY, [('PORT 0908',2.4),('PROPR. FONDERIE',1.3)], 20, 7.2); [barre('Tige_plaque', (x,-20.8,126), (x,-18,z), .5, 'acier') for x in (16.5,31.5) for z in (116,136)]
# treuil d'arrimage : moteur, 12/48 module 1, vis sans fin et roue de 40, deux tambours
arb = pivot('arbre_treuil', (0,-20,188), bat, UX); vsf = pivot('vis_treuil', (2,-22.55,184), bat, UZ); mot = pivot('moteur_treuil', (-1,-22.55,180), bat, UZ)
with pris(bat):
    for x in (-29,-14,14,29): boite('Palier_treuil', (x,-20,190.6), (1.8,5,10), 'fonte', .4)
    tour('Moteur_treuil', arrondir([(0,0),(3,0),(3.3,.6),(3.3,10.4),(2.6,11),(1.2,11),(1.2,12),(0,12)], .15), repere((-1,-22.55,167.6), UZ), 'peinture_bleue'); boite('Bride_moteur', (-1,-20.3,174), (8,4,3), 'fonte', .3)
    for z in (169,177.4): anneau('Frette_moteur', (-1,-22.55,z), UZ, 3.2, 3.6, 1, 'laiton')
    boite('Carter_vis', (3.4,-19.6,184), (1.2,7,12), 'laiton_mat', .3); flexible([(-1,-25.6,172),(-4,-27,164),(-9,-25,157),(-12,-22.6,151.5)], .45)
with pris(arb):
    barre('Arbre_treuil', (-30.5,-20,188), (30.5,-20,188), .9, 'acier_poli'); plaque('Roue_vis_sans_fin', meca._developpante(.1,40,trou=.8), 1., repere((2,-20,188), UX), 'bronze', .02)
    for x in (-20,22): tour('Tambour', arrondir([(0,-4.6),(3.8,-4.6),(3.8,-3.8),(2,-3.7),(2,3.7),(3.8,3.8),(3.8,4.6),(0,4.6)], .1), repere((x,-20,188), UX), 'bronze'); [vis((x+4.6,-20+2.6*math.cos(a),188+2.6*math.sin(a)), UX, .3) for a in (0,2.1,4.2)]
with pris(vsf):
    barre('Arbre_vis', (2,-22.55,179), (2,-22.55,191.4), .3, 'acier_poli'); tuyau('Filet', [(2+.42*math.cos(t), -22.55+.42*math.sin(t), 186.2+3.6*t/(2*np.pi*9)*.9) for t in np.linspace(0, 2*np.pi*9, 42)], .15, 'acier', lisse=False, n=3, bouts=False)
    E0 = repere((-1,-22.55,180.4), UZ); E1, ph1 = engrener(E0, .1, 12, 48, 0.); roue('Menee_treuil_48', .1, 48, .7, E1@Matrix.Rotation(ph1, 4, 'Z'), 'laiton', trou=.35)
with pris(mot): roue('Menante_treuil_12', .1, 12, .9, E0, 'acier', trou=.2); barre('Arbre_moteur', (-1,-22.55,179), (-1,-22.55,181), .22, 'acier_poli')
# échappement général, le long du longeron droit
with pris(bat):
    pts = [(-13,-14,99.5),(-13,-24.6,103.4),(-37.5,-24.6,103.4),(-37.5,-24.6,204),(-41,-27,216)]; conduite(pts, 2.3, 'cuivre', coude=6); e = V3((-41,-27,216)); de = V3((-.27,-.18,1)).normalized(); tour('Pavillon', arrondir([(2.2,-2),(2.8,-1.6),(2.8,1.4),(3.9,7),(4.3,7.6),(3.8,7.6),(2.3,2)], .12), repere(e, de), 'laiton'); tour('Suie', [(2.9,3),(0,3)], repere(e, de), 'trou', 12)
    for z in (122,152,182): anneau('Collier_echappement', (-37.5,-24.6,z), UZ, 2.2, 2.9, 1.8, 'fer_noir'); boite('Patte_echappement', (-40.6,-22.6,z), (4.4,3,1.6), 'fer_noir', .2); bride((-37.5,-24.6,z+9), UZ, 2.2, 'laiton_mat', 6) if z == 152 else None
    vapeur(e+de*8, de, 1.6, .16, 1.8, rythme=1.1); vapeur(e+de*8, de, .5, .2, 1., 'fumee')
# fanal de marche, pendu au longeron gauche ; tiroir aux goupilles
with pris(bat): tuyau('Potence_fanal', [(43,-19,203),(43,-26,208),(42.4,-34,207),(42,-36.4,203.5)], .9, 'laiton'); boite('Pied_potence', (43,-20.6,202), (4.4,2,6), 'laiton_mat', .3); vis((43,-21.6,200.2), -UY, .4)
fan = pivot('fanal', (42,-36.4,203), bat)
with pris(fan): anneau('Anse', (42,-36.4,202), UX, 1, 1.45, .5, 'acier', .1); tour('Abat_jour', arrondir([(.9,.4),(1.6,0),(2,-2.4),(6.2,-6.2),(6.3,-6.7),(5.9,-6.6),(1.8,-3),(0,-2.6)], .1), repere((42,-36.4,201), UZ), 'email_bleu'); lampe_ampoule((42,-36.4,198.4), (0,0,-1), 2.1, cage=False, puissance=70, portee=8); [tuyau('Cage', [(42+2.6*u*q,-36.4+2.6*v*q,198.4-z) for q, z in ((1.3,0),(1.15,5),(0,7.4))], .16, 'fer_noir', lisse=False, n=4) for u, v in ((1,0),(-1,0),(0,1),(0,-1))]
with pris(bat):
    c = V3((49.4,-17,117)); boite('Corps_tiroir', c, (9,18,11), 'peinture_bleue', .4); boite('Tiroir', c+V3((0,-11,-1)), (7.4,8,.6), 'tole', .1); [boite('Cote_tiroir', c+V3((x,-11,1)), (.5,8,4.4), 'tole', .1) for x in (-3.6,3.6)]; boite('Facade_tiroir', c+V3((0,-15.2,.8)), (8.6,.8,7), 'peinture_bleue', .2); disque('Bouton_tiroir', c+V3((0,-15.6,.8)), -UY, [(.4,0),(.4,.8),(1,1.2),(.9,1.8),(0,2)], 'laiton', 10)
    for i in range(8): x = rd.uniform(-2.6,2.6); y = rd.uniform(-13.5,-10); z = rd.uniform(-1,-.3); a = rd.uniform(-.9,.9); q = c+V3((x,y,z)); v = V3((math.sin(a)*.5,1,.55+rd.uniform(0,.5))).normalized(); barre('Goupille_ancienne', q-v*1.4, q+v*4.4, .42, rd.choice(('acier','acier_poli','tole_rouillee','laiton')), n=5)
    rivets([c+V3((4.55,y,z)) for y in (-7.5,0,7.5) for z in (-4,4)], [UX]*6, .4, 'acier'); boite('Equerre_tiroir', c+V3((-4.6,0,-5)), (2,8,2), 'fer_noir', .2)

# ================= COURONNE DE TUBE pendue à une potence, en débord du flanc droit : elle balance à chaque pas
PC = V3((-68,-15,190)); RC = 20
with pris(bat):
    boite('Semelle_potence', (-45.5,-18,186), (1.6,7,20), 'fonte', .3); [vis((-46.6,-18+y,z), -UX, .5) for y in (-2,2) for z in (178.5,193)]
    barre('Bras_potence', (-46,-18,193.4), (-72,-15,193.4), 1.5, 'fer_noir'); barre('Jambe_potence', (-46,-18,179), (-63.5,-16,192.8), 1.1, 'fer_noir'); disque('Arret_potence', (-72,-15,193.4), -UX, [(0,-.6),(2.5,-.6),(2.5,.6),(0,1)], 'laiton', 12); anneau('Collet_potence', (-68,-15.6,193.4), UX, 1.4, 2.3, 2, 'bronze')
crn = pivot('couronne', PC+V3((0,-.6,3.4)), bat)
with pris(crn):
    tuyau('Crochet_S', [PC+V3(q) for q in ((1.6,-.6,1.2),(1.6,-.6,4.6),(0,-.6,5.6),(-1.8,-.6,4),(-1.4,-.6,0),(.2,-.6,-4),(1.6,-.6,-7.4),(0,-.6,-9.4),(-2.6,-.6,-8))], .55, 'acier', n=6)
    P0 = PC+V3((0,-.6,-8.2-RC+2)); L = [(P0.x+q*math.cos(a+1.2), P0.y+5.6*(a/(8*np.pi)-.5), P0.z+q*1.03*math.sin(a+1.2)) for a in np.linspace(0, 8*np.pi+.7, 81) for q in (RC-2+1.1*math.sin(a*.75+.6),)]; tuyau('Couronne_tube', L, 1.5, 'cuivre', lisse=False, n=7)
    for a in (.5, 2.5, 4.6): q = V3((math.cos(a),0,math.sin(a))); boite('Lien_couronne', (0,0,0), (2.4,9.4,6.6), 'acier', .2, base3(P0+q*(RC-2), UY.cross(q), q))
    for i in (0,-1): j = 1 if i == 0 else -2; d = (V3(L[i])-V3(L[j])).normalized(); tour('Ecrou_couronne', [(1.4,-2.6),(2.3,-2.6),(2.3,.2),(1.6,.5),(1.6,1.8),(0,1.8)], repere(L[i], d), 'laiton', 6)

# ================= TABLIER ET CHARGE (la pile est une masse à part, en retard sur le bassin)
tab = pivot('tablier', (0,8,103), bas)
with pris(bas):
    for s in (1,-1):
        boite('Glissiere', (15*s,9,101), (3.4,48,2.2), 'acier_poli', .3)
        for y in (-10,7,26): boite('Potelet', (13.6*s,y,92.2), (2.6,3,17), 'fer_noir', .3)
verin((8,-10,99.6), (8,30,101), 3., 1.4, .3, prises=False, pivots=(bas, tab))
with pris(tab):
    boite('Tablier', (0,9.5,103.4), (84,47,2.4), 'tole', .4)
    for y in (-13.6,32.8): boite('Rive_tablier', (0,y,103), (86,1.6,4.4), 'fer_noir', .3); 
    boite('Butee_verin', (8,31,101.6), (5,3,4), 'fonte', .3); rivets_ligne((-40,33.6,103), (-14,33.6,103), UY, 8, .5); rivets_ligne((14,33.6,103), (40,33.6,103), UY, 8, .5); plaque_id((0,33.62,103), UY, [('CHARGE 250 KG',2.5)], 24, 4.)
pil = pivot('pile', (0,9,104.6), tab); Z0 = 104.5
with pris(pil):
    # rang 1 : douze bacs d'accumulateurs en châssis de cornière
    w, d, h = 80, 42, 33; cx, cy = 0, 9
    for i in range(6):
        for j in range(2):
            if i == 4 and j == 0: continue            # un bac manque : rendu au poste
            x = cx-32.5+13*i; y = cy-10+20*j; boite('Bac', (x,y,Z0+12.3), (11.8,18.4,25), 'tole' if (i*2+j) % 5 else 'tole_rouillee', .3)
            for t in ((-3,3)[(i+j) % 2],): tour('Borne_bac', [(1.5,-.2),(1.5,.9),(.8,1),(.8,2.6),(0,2.7)], repere((x+t,y-4*(1 if j else -1),Z0+24.7), UZ), 'porcelaine' if t > 0 else 'laiton', 5)
            if j == 0 or i in (0,5): boite('Etiquette', (x,y-9.3 if j == 0 else y+9.3,Z0+17), (6,.3,4), 'email_blanc', .05)
    for sx in (1,-1):
        for sy in (1,-1): boite('Montant', (cx+sx*(w/2),cy+sy*(d/2),Z0+h/2), (2.6,2.6,h), 'fer_noir', .3)
        for z in (1.4,17,h-1.3): boite('Lisse_cote', (cx+sx*(w/2+.2),cy,Z0+z), (1.1,d,3), 'fer_noir', .2)
        boite('Lisse_haute', (cx,cy+sx*(d/2+.2),Z0+h-1.3), (w,1.1,3), 'fer_noir', .2); boite('Lisse_basse', (cx,cy+sx*(d/2+.2),Z0+1.4), (w,1.1,3), 'fer_noir', .2); boite('Lisse_mi', (cx,cy+sx*(d/2+.2),Z0+17), (w,.9,2.6), 'fer_noir', .2)
    plaque('Plancher_2', [rectangle(w+2,d+1,1)], .8, T((cx,cy,Z0+h+.2)), 'tole', .1); Z1 = Z0+h+.5
    # rang 2 droite de la charge : touret de câble de cuivre
    r = 23.8; F = repere((-3.5,9,Z1+r), UX); n = 10; lar = 42; prof = [(0,2.6),(9,2.6)]
    for i in range(n): z = 3+(lar-6)*i/n; dz = (lar-6)/n; prof += [(17.4,z),(18.8,z+dz*.3),(18.8,z+dz*.7)]
    tour('Cable_bobine', prof+[(9,lar-2.6),(0,lar-2.6)], F, 'cuivre', 20)
    for z in (1.3,lar-1.3):
        plaque('Flasque_touret', [cercle(0,0,r,34)]+[cercle(12.5*math.cos(a), 12.5*math.sin(a), 3.2, 8) for a in np.arange(5)*1.2566+.3]+[cercle(0,0,3,12)], 1.1, F@T((0,0,z)), 'fer_noir', .15); anneau('Jante_touret', F@V3((0,0,z)), UX, r-.8, r+.3, 2.2, 'acier'); q = [F@V3((21*math.cos(a), 21*math.sin(a), z+(.6 if z > 9 else -.6))) for a in np.arange(12)*.5236]; rivets(q, [UX if z > 9 else -UX]*12, .6, 'acier')
    anneau('Moyeu_touret', F@V3((0,0,lar)), UX, 2.4, 5, 2.4, 'fonte', .2); couronne_vis(F@T((0,0,lar+1)), 3.8, 5, .4)
    for y in (-8.5,26.5): boite('Cale', (17,y,Z1+4), (30,6,8.6), 'fonte', .8)
    tuyau('Bout_cable', [F@V3((18.4,-2,lar-6)),(35,-10.5,Z1+36),(38,-12,Z1+24),(40.6,-9,Z1+12)], 1.2, 'cuivre')
    # rang 2 gauche : bonbonne de verre en panier
    b = V3((-24.5,9,Z1)); FB = T(b); tour('Bonbonne', arrondir([(0,-.2),(11,-.2),(14,4.5),(14.4,22),(12.6,29),(6,35),(3.4,37.5),(3.4,42),(4.2,42.4),(4.2,44),(0,44)], 1.6), FB, 'verre_ambre', 20); tour('Bouchon', arrondir([(0,43),(3.9,43),(3.9,46.6),(0,46.6)], .3), FB, 'porcelaine'); tour('Calage_laine', [(10,-.2),(15.2,-.2),(15.7,3),(15.2,8.5),(14.2,9)], FB, 'laine_laitier', 20, lambda a, k: .4*np.sin(a*7+k*2)+.3*np.sin(a*11))
    for z in (1,15,29,46.6): anneau('Cercle_panier', b+UZ*z, UZ, 15.8, 16.5, 1.5, 'fer_noir', .1)
    for a in np.arange(10)*np.pi/5: barre('Fer_panier', b+V3((16.1*math.cos(a),16.1*math.sin(a),.4)), b+V3((16.1*math.cos(a),16.1*math.sin(a),47)), .5, 'fer_noir', n=5)
    Z2 = Z1+2*r+.2
    # rang 3 : caisse de rechanges en tôle nervurée, posée de travers ; brai, vanne
    C3 = T((-13,9.5,Z2+11.9))@Matrix.Rotation(math.radians(3.5), 4, 'Z')@Matrix.Rotation(math.radians(-1.6), 4, 'Y'); boite('Caisse', (0,0,0), (78,38,23), 'peinture_verte', .5, C3)
    for x in (-37.8,-13,13,37.8): 
        for y in (-19.3,19.3): boite('Nervure', (x,y,0), (3,1.4,23.6), 'fer_noir', .3, C3)
        rivets([C3@V3((x,-20.05,z)) for z in (-9,-3,3,9)], [C3.to_3x3()@-UY]*4, .55, 'acier')
    for z in (-10.6,10.6): [boite('Cerclage', (0,y,z), (78.6,1,2.4), 'fer_noir', .2, C3) for y in (-19.4,19.4)]; [boite('Cerclage', (x,0,z), (1,38,2.4), 'fer_noir', .2, C3) for x in (-39.2,39.2)]
    for x in (38.6,-38.6): tuyau('Poignee_caisse', [C3@V3(q) for q in coudes([(x,-6,3),(x*1.09,-6,1),(x*1.09,6,1),(x,6,3)], 1.2)], .6, 'acier', lisse=False)
    texte('98 KG', C3@T((22.8,-19.01,.5))@Matrix.Rotation(math.pi/2, 4, 'X'), 4.9, 'email_blanc'); Z3 = Z2+23.3
    for i, (x, y, z, a, dm) in enumerate(((-34,2,5.1,4,(24,15,11)),(-10,1.6,5.6,-7,(15,17,11)),(-23,6,16.2,21,(22,14,10.4)))): boite('Pain_de_brai', (x,y,Z3+z-.3), dm, 'bitume', 1.7, T((x,y,Z3+z))@Matrix.Rotation(math.radians(a), 4, 'Z')@T((-x,-y,-Z3-z)))
    ra, rb = V3((-69,24,Z3+7)), V3((17,18.6,Z3+8.6)); Lr = (rb-ra).length; FR = repere(ra, rb-ra)       # bâche roulée : protège la charge du suint de voûte
    tour('Rouleau_bache', [(1.4,2.2),(3,2.2),(3.2,.3),(5,.3),(5.2,1.8),(6.4,1.8),(6.7,-.4),(8.3,.2),(8.7,3),(8.4,14),(7.9,16.5),(8.5,19),(8.8,Lr*.5),(8.4,Lr-17),(7.8,Lr-15),(8.4,Lr-13),(8.6,Lr-2),(7.6,Lr),(0,Lr-.6)], FR, 'laine_laitier', 16, lambda a, k: .28*np.sin(a*3+k*1.7)+.16*np.sin(a*5-k))
    for z in (16.5, Lr-15): anneau('Lien_bache', FR@V3((0,0,z)), rb-ra, 7.6, 8.5, 1.7, 'acier', .1); boite('Boucle_bache', (0,-8.4,z), (2.6,1.2,3), 'laiton_mat', .2, FR)
    v = V3((10,1.6,Z3+6.5)); robinet(v, UX, UZ, 4.4, 'fonte'); [bride(v+UX*t*9.8, UX*t, 4.4, 'fonte', 6) for t in (1,-1)]
    brins = []
    # sangles de mailles : du treuil au bord arrière du tablier
    for x, haut in ((-20,[(-10.8,Z3+.4),(-9.4,Z3+11.4),(1.5,Z3+22),(17.6,Z3+22.2),(24,Z3+17.6),(29,Z3+12.5),(30.7,Z3+7.5),(29.8,Z3+.3),(26.5,Z1+46.8),(26.5,Z1+1),(31,Z1-.2)]), (24,[(-10.4,Z3+.7),(29.8,Z3+.3),(33.6,Z1+r+4),(33.4,Z1+r-6)])):
        L = [(-10.4 if x > 0 else -10.8,Z3-3)]+haut+[(34.4,Z0+20),(34.2,Z0-1)]; L = arrondir([(-y, z) for y, z in L], 1.8, 3); pt = [(x,-y,z) for y, z in L]; balayage('Sangle', pt, rectangle(.55,5.2), 'mailles', haut=UX); boite('Crochet_sangle', (x,34.4,Z0-1.4), (6.4,1.6,4.4), 'acier', .3); vis((x,35.1,Z0-1.2), UY, .5)
        brins.append((V3((x,-10.6,Z3-2.5)), V3((x,-21.9,188.6))))
    balayage('Feuillard', [(cx+qx*(w/2+1.5), cy+qy*(d/2+1.5), Z0+24.5-qx*1.2) for qx, qy in ((1,-1),(1,1),(-1,1),(-1,-1))], rectangle(.4,3), 'acier', ferme=True); boite('Boucle_feuillard', (24,cy-d/2-1.8,Z0+24), (6,1.4,4.4), 'laiton_mat', .2)
for q0, q1 in brins:
    l = (q0-q1).length; d = (q0-q1).normalized(); av = set(bpy.data.objects); boite('Brin_bas', (0,0,0), (5.,.5,l*.86), 'mailles', .06, base3(q1+d*l*.43, UX, d)); viser(set(bpy.data.objects)-av, bat, q1, pil, q0); av = set(bpy.data.objects); boite('Brin_haut', (0,0,0), (5.2,.56,l*.7), 'mailles', .06, base3(q0-d*l*.35, UX, d)); viser(set(bpy.data.objects)-av, pil, q0, bat, q1)
# tubes en débord, feu rouge de gabarit
tub = pivot('tubes', (45,26,106), pil)
with pris(pil): boite('Etrier_tubes', (45,26,105.4), (10,10,3), 'fonte', .4); boite('Console_tubes', (41,26,104), (9,6,2), 'fer_noir', .3)
with pris(tub):
    for x, y, r, z, m in ((43.8,24,2.6,259,'acier'),(48.4,27.4,2.1,240,'cuivre'),(43.9,29,1.8,226,'tole_rouillee')): e = V3((x+22*(z-105)/154,y+5*(z-105)/154,z)); a = V3((x,y,105.6)); tour('Tube', [(r*.72,1),(r,0),(r,(e-a).length),(r*.72,(e-a).length),(r*.72,(e-a).length-9),(0,(e-a).length-9)], repere(a, e-a), m)
    for z in (134,206): k = (z-105.6)/150; tuyau('Lien_tubes', [(45.6+22.4*k+4.9*math.cos(a), 26.6+5*k+4.9*math.sin(a), z+.5*math.sin(a)) for a in np.linspace(0,2*np.pi,11)], .5, 'acier', lisse=False, n=5)
    q = V3((68.6,29,251.4)); boite('Bride_feu', (66.4,28.8,250.4), (8,6,2), 'laiton', .2); tour('Culot_feu', [(0,-1.4),(1.7,-1.4),(1.7,.6),(1.4,.8)], repere(q, UZ), 'laiton', 12); tour('Feu_rouge', [(1.5,.7),(1.7,1.8),(1.3,3.2),(0,3.9)], repere(q, UZ), 'signal_rouge', 12); lampe(q+UZ*3, 14, (1.,.12,.05), 5, groupe='signal')
ancre('accroche', (43,-21,160), -UY, parent=bat, usage='outil'); ancre('interaction', (0,36,120), UY, parent=pil, action='decharger')
vapeur((21,-23,102), (-.4,-.3,1), .5, .06, 2.2, rythme=.25, parent=bas); vapeur((23,-10,34), (0,-.3,-1), .12, .02, .2, 'goutte', .3, parent=ti[1])

# ================= MOUVEMENT
W0 = {id(p): p.matrix_world.copy() for p in (bas,)}; BI = bas.matrix_world.inverted()
frac = lambda t: t % 1.
def rampe(t, *cles):
    """valeurs clés (t, v) reliées en douceur"""
    for (a, x), (b, y) in zip(cles, cles[1:]):
        if t <= b: return x+(y-x)*lisse_(max(0, min(1, (t-a)/max(b-a, 1e-6))))
    return cles[-1][1]
def corps(dx=0, dy=0, dz=0, rx=0, ry=0, rz=0): placer(bas, dx, dy, dz, rx, ry, rz); bpy.context.view_layer.update()
def hanche(s): return bas.matrix_world@BI@H(s)-H(s)
def plante(s, dy=0): patte(cu[s], ti[s], pi_[s], H(s), K(s), A(s), .31, dy, 0, .62, bassin=hanche(s))
def bequille(k, lache=0., recul=0.):
    """k = 1 : sabot au sol à sa place de repos ; k = 0 : relevée par le câble"""
    P1 = bas.matrix_world@BI@PB; d = SB+V3((0,recul,0))-P1; a1 = math.degrees(math.atan2(d.y, -d.z)); a0 = math.degrees(math.atan2(ub.y, -ub.z)); inc = math.degrees(bas.matrix_world.to_euler().x); ang = k*(a1-a0)+(1-k)*(-27+lache); sl = k*(d.length-LB)+(1-k)*-30
    tourner(gb, x=ang-inc*k); v = ub*sl; placer(cb, v.x, v.y, v.z); tourner(sb, x=-ang*max(k,.6)); bpy.context.view_layer.update()
def tete_(lac=0, tan=0, pf=0, me=0, pg=None): tourner(cou, z=lac); tourner(pc, z=-lac*22/12); tourner(tete, x=tan); tourner(paup[0], x=pf); tourner(paup[1], x=pf if pg is None else pg); tourner(meche, z=me)
def bras_(s, e=0, c=0, p=0, o=0): tourner(ep[s], x=e); tourner(co[s], x=c); tourner(po[s], x=p); tourner(ma[s][0], x=o); tourner(ma[s][1], x=-o)
def charge(rx=0, ry=0, dy=0, tx=None): tourner(bat, x=rx*.5, y=ry*.55); placer(tab, 0, dy, 0); tourner(pil, x=rx, y=ry); tourner(tub, x=(tx if tx is not None else rx)*1.2, y=ry*.8)
def balance(x=0, y=0): tourner(crn, x=x, y=y)
def treuil(a): tourner(arb, z=a); tourner(vsf, z=a*40); tourner(mot, z=-a*160)
clin = lambda t, c, l=.02: max(0., 1-abs((t-c)/l))
def base_(): neutre(); treuil(0); tourner(clq); [tourner(dg[s]) for s in (1,-1)]; tourner(fan)

def repos(t):
    base_(); r = onde(t); corps(1.1*onde(t,1,.1), .5*onde(t,1,.3), -1.1+.5*onde(t,2), .5*onde(t,2,.1), .7*onde(t,1,.1), .5*r)
    plante(1); plante(-1); bequille(1); charge(.35*onde(t,2,-.08), -.7*onde(t,1,-.02)); tourner(fan, x=2.5*onde(t,3), y=2*onde(t,2,.2)); balance(1.2*onde(t,2,-.1), 1.6*onde(t,2,.1))
    tete_(rampe(t,(0,0),(.12,0),(.2,-34),(.42,-34),(.52,22),(.72,22),(.82,0),(1,0)), rampe(t,(0,5),(.2,2),(.42,2),(.52,12),(.75,12),(.86,5),(1,5)), 44*(clin(t,.2)+clin(t,.55)+clin(t,.6))+6, rampe(t,(0,0),(.84,0),(.88,-46),(.92,0),(.96,-40),(1,0)))
    bras_(-1, 3*onde(t,1,.2), 4*onde(t,1,.4), 0, 9*(clin(t,.34,.03)+clin(t,.42,.03))); bras_(1, -2*onde(t,1,.1), rampe(t,(0,0),(.55,0),(.65,-16),(.8,-16),(.92,0),(1,0)), 0, 4+3*onde(t,2)); tourner(clq, x=3*max(0,onde(t,2,.3)))
def marche(t):
    base_(); f = 92*.64; dz = -5.2+1.6*onde(t,2,.02); corps(3.4*onde(t,1,.07), 1.2*onde(t,2,.2), dz, 4+1.2*onde(t,2,.3), -2.2*onde(t,1,.09), 3.5*onde(t,1,.25))
    for s, ph in ((1,0.),(-1,.5)):
        patte(cu[s], ti[s], pi_[s], H(s), K(s), A(s), t+ph, f, 10, .64, bassin=hanche(s)); u = frac(t+ph); tourner(dg[s], x=-20*lisse_(max(0,min(1,(u-.62)/.05)))*lisse_(max(0,min(1,(1-u)/.05))))
    bequille(0, 3.5*onde(t,2,.4)); charge(1.3*onde(t,2,.05)-1, 1.9*onde(t,1,-.06), tx=2*onde(t,2,-.1)); tourner(fan, x=9*onde(t,2,.35), y=6*onde(t,1,.2)); balance(6*onde(t,2,.3)+2, 4.4*onde(t,1,-.18)+1*onde(t,2,.1))
    tete_(-3.5*onde(t,1,.25)+3*onde(t,1,.6), 9+2.5*onde(t,2,.75), 8); bras_(-1, 9*onde(t,1,.0)-10, -10+4*onde(t,1,.1), 0, 3); bras_(1, -8*onde(t,1,.0)-4, -4-5*onde(t,1,.1), 0, 5)
def travail(t):
    """il s'accroupit sous la charge, la canne claque, le treuil serre les sangles, il pousse, la pile hésite, il se redresse"""
    base_(); dz = rampe(t,(0,-1),(.16,-16),(.52,-16.6),(.57,-17),(.74,-1),(.79,1.4),(.86,-1.6),(.93,-.6),(1,-1)); pen = rampe(t,(0,0),(.06,-1.6),(.17,8),(.3,5),(.5,5),(.58,11),(.72,3.5),(.8,-2),(.9,1),(1,0)); eff = rampe(t,(0,0),(.52,0),(.57,1),(.72,1),(.8,0),(1,0)); vib = eff*.35*onde(t,31)
    corps(vib, rampe(t,(0,0),(.16,4),(.5,4),(.6,-1),(.78,0),(1,0)), dz, pen, 1.6*eff*onde(t,2), 0); plante(1); plante(-1); bequille(rampe(t,(0,1),(.02,1),(.09,.05),(.13,.05),(.19,1),(.8,1),(.86,.05),(.89,.05),(.94,1),(1,1)), 0, rampe(t,(0,0),(.09,0),(.13,24),(.86,24),(.89,0),(1,0)))
    am = math.exp(-14*max(0,t-.76))*(t > .76); charge(rampe(t,(0,0),(.2,-4.4),(.34,-3.6),(.46,-.4),(.53,-.4),(.62,-3.6),(.74,-2.6),(.8,0),(1,0))+3*am*math.sin(2*math.pi*9*(t-.76)), 1.1*eff*onde(t,3)+1.6*am*math.sin(2*math.pi*6*(t-.76)), rampe(t,(0,0),(.2,0),(.33,14),(.37,14),(.5,-.6),(.52,.5),(.54,0),(1,0))); DL = lambda y: math.degrees((math.hypot(11.3+y,18)-21.25)/2); treuil(-DL(rampe(t,(0,0),(.2,0),(.33,14),(.37,14),(.5,0),(1,0)))+rampe(t,(0,0),(.5,0),(.56,30),(.9,30),(1,0))); balance(rampe(t,(0,0),(.1,5),(.18,-4),(.26,2),(.34,-3),(.44,2),(.58,-5),(.74,3),(.82,-6),(.9,3),(1,0)), 4.5*am*math.sin(2*math.pi*5*(t-.76))+2*eff*onde(t,3))
    tete_(rampe(t,(0,0),(.2,0),(.27,-40),(.36,-40),(.43,38),(.5,38),(.56,0),(1,0)), rampe(t,(0,5),(.16,-8),(.5,-6),(.6,16),(.76,16),(.86,-4),(1,5)), rampe(t,(0,6),(.53,6),(.57,40),(.72,40),(.8,-8),(.92,6),(1,6)))
    for s in (1,-1): bras_(s, rampe(t,(0,0),(.16,-22),(.5,-26),(.58,14),(.74,10),(.88,0),(1,0)), rampe(t,(0,0),(.16,-18),(.5,-24),(.58,8),(.74,6),(.88,0),(1,0))+vib*4, 0, rampe(t,(0,2),(.2,16),(.3,16),(.34,-2),(.54,-2),(.8,12),(.84,0),(1,2)))
    k = frac((t-.57)/.17*5) if .57 < t < .74 else 0; [tourner(dg[s], x=-13*k) for s in (1,-1)]; tourner(clq, x=-16*frac((t-.57)/.2*7) if .57 < t < .77 else 0); tourner(fan, x=8*am*onde(t,7)+3*onde(t,2))
def parle(t):
    base_(); a = max(0,onde(t,1,0)); corps(.8*onde(t,1,.1), 0, -1+.5*onde(t,3), 1.4*onde(t,2), .6*onde(t,1), 1.4*onde(t,1,.1)); plante(1); plante(-1); bequille(1); charge(.6*onde(t,3,-.1), -.6*onde(t,1))
    m = abs(onde(t,4.5))*(.4+.6*abs(onde(t,1.5))); tete_(13*onde(t,1,.05)+5*onde(t,3), -9+8*m, 12+14*clin(frac(t*2),.5,.1), 0, 4+30*clin(t,.7,.05))
    bras_(-1, -26-8*onde(t,2), -34+11*onde(t,2,.15), 10*onde(t,3), 9+8*onde(t,5)); bras_(1, -4+3*onde(t,1), -6, 0, 6+5*onde(t,3)); tourner(fan, x=2*onde(t,2)); balance(1.5*onde(t,1,.1), 2*onde(t,1,.2)); treuil(1.6*onde(t,3))
def froid(t):
    base_(); g = .28*onde(t,17)+.2*onde(t,23); corps(g, 1.5, -11+.7*onde(t), 7+.8*onde(t,1,.2), 1.2+g*.4, 0); plante(1); plante(-1); bequille(1, 0, 16); charge(-1.4+.4*onde(t,1,-.1), .8+g*.5); tete_(7*onde(t,1,.3), 24+3*onde(t), 58+12*max(0,onde(t,2)), 0, 74); tourner(fan, x=g*5); balance(g*3, g*4)
    bras_(-1, 10, -42+g*7, 0, 1.5*onde(t,17)); bras_(1, 8, -46-g*7, 0, 1.5*onde(t,19))
if not os.environ.get('RAPIDE'): cycle('repos', 5.5, repos); cycle('marche', 1.32, marche, avance=.92); cycle('travail', 8, travail); cycle('parle', 3, parle); cycle('froid', 5, froid)
if os.environ.get('COMPTE'):
    dg_ = bpy.context.evaluated_depsgraph_get(); D = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH','CURVE','FONT'): me = o.evaluated_get(dg_).to_mesh(); me.calc_loop_triangles(); q = D.setdefault(o.name.split('.')[0], [0,0]); q[0] += len(me.loop_triangles); q[1] += 1
    print(' '.join(f'{k}:{v[0]}/{v[1]}' for k, v in sorted(D.items(), key=lambda x: -x[1][0])[:60]), sum(v[0] for v in D.values()))
exporter(dict(titre='Porteur', nom_propre='La Commode', matricule='PORT 0908', espece='BES-GAB-PORT', metier='portage entre strates', masse_kg=240, charge_kg=250, resume='Deux cuves couchées sur deux piliers courts, la tête pendue entre les cuisses, une tour de charge sur le dos.', fiche='docs/bestiaire/gabarits/porteurs.md'), taille=(0,0,258), tolerer=('Graduation','Ampoule','Filament','Texte'))
