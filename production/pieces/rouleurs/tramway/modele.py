"""Tramway à soufflet « Grince-Tôt », ligne 4 (BES-ROUL-TRAM). Deux caisses, un seul bogie chacune, une taille en toile.
Énergie : accumulateur 16 bar en queue -> conduite de toit -> joint tournant au-dessus de la taille -> deux cylindres du bogie avant
-> coulisses et vilebrequin -> cinq roues dentées -> essieux. Échappement : sous le plancher -> boîte du museau -> cheminée basculante."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('tramway', 'vehicule', tol=.17)

# ---------------- version allégée des organes communs : à l'échelle d'un véhicule, un chanfrein sur deux ne se voit pas
import base, meca
_arr, _plq, _bte, _txt = base.arrondir, base.plaque, base.boite, base.texte
def arrondir(pts, b=.05, s=None, ferme=False): return _arr(pts, b, 1, ferme)
def barre(nom, a, b, r, mat, bv=.04, n=None): a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, n)
def plaque(nom, contours, ep, Mx, mat, biseau=.05):
    o = _plq(nom, contours, ep, Mx, mat, biseau)
    if nom not in ('Crabot', 'Coulisse', 'Flanc'): o.data.bevel_depth = 0; o.data.extrude = ep/2
    return o
CHANFREIN = ('Boite_essieu', 'Patin', 'Socle_tambour', 'Coffre_pince', 'Trappe', 'Latte', 'Oreille', 'Malle', 'Tiroir', 'Girouette')
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    if nom in CHANFREIN: return _bte(nom, centre, dims, mat, biseau, Mx, sans)
    h = np.array(dims)/2; V = np.array([(a,b,c) for a in (-1,1) for b in (-1,1) for c in (-1,1)])*h; o = maillage(nom, V, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat); C = Matrix.Translation(V3(centre)); o.matrix_world = Mx@C if Mx is not None else C; return o
def texte(t, Mx, h, mat='encre', ep=.02): o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = 0; return o
def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5,-r*.6), (r*.5,r*.6), (r,r*.8), (r,r*2.3), (0,r*2.8)], repere(p, n), 'laiton', 6)

# ---------------- outils locaux
def tetes(P, N, r, mat='laiton_mat', h=.7, n=4):
    """têtes de rivets légères, une seule pièce"""
    a = np.arange(n)*2*np.pi/n; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.15], np.c_[.62*r*np.cos(a), .62*r*np.sin(a), 0*a+h*r]]; V = []; F = []; B[:n,2] = -.5
    for i, (p, d) in enumerate(zip(P, N)): Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); V.append(B@Q.T+np.array(p)); k = 2*n*i; F += [[k+j, k+(j+1) % n, k+n+(j+1) % n, k+n+j] for j in range(n)]+[[k+n+j for j in range(n)]]
    return maillage('Rivets', np.concatenate(V), F, mat, lisse=75.)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.): d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n; tetes([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.35, mat, .8)
def bride(p, d, r, mat='fonte', n=6):
    F = repere(p, d); e = r*.16; tour('Bride', [(r*.98,-e), (r*1.5,-e), (r*1.5,e), (r*.98,e)], F, mat, 18); couronne_vis(F, r*1.27, n, r*.1, e); couronne_vis(repere(p, -V3(d)), r*1.27, n, r*.1, e)
for m_ in (meca, base): m_.arrondir, m_.barre, m_.plaque, m_.boite, m_.texte = arrondir, barre, plaque, boite, texte
meca.arrondir = lambda pts, *a, **k: pts                       # arêtes vives sur les vannes, cadrans et vérins : rayons de 0,5 mm
meca.couronne_vis, meca.graisseur = couronne_vis, graisseur
def verinet(p, q, r, t, pivots):
    """petit vérin : fût, presse-étoupe, tige, deux chapes"""
    p, q = V3(p), V3(q); d = q-p; L = d.length; F = repere(p, d); av = set(bpy.data.objects); tour('Fut', [(0,-r*.5), (r*.8,-r*.5), (r,r*.4), (r,L*.62), (r*.7,L*.66), (0,L*.66)], F, 'fer_noir', 8); tour('Presse', [(r*.85,L*.55), (r*1.15,L*.55), (r*1.15,L*.61), (r*.7,L*.62)], F, 'laiton', 8); viser(set(bpy.data.objects)-av, pivots[0], p, pivots[1], q)
    av = set(bpy.data.objects); barre('Tige', p+d*.4, q, t, 'acier_poli', n=6); tour('Chape', [(0,-r*.7), (r*.75,-r*.7), (r*.75,r*.7), (0,r*.7)], repere(q, d.orthogonal()), 'acier', 8); viser(set(bpy.data.objects)-av, pivots[1], q, pivots[0], p)
def clous(pts, n, pas, r, mat='laiton_mat'):
    P = []
    for a, b in zip(pts, pts[1:]): a, b = V3(a), V3(b); k = max(1, round((b-a).length/pas)); P += [a.lerp(b, (i+.5)/k) for i in range(k)]
    return tetes(P, [n]*len(P), r, mat)
def rect8(w, h, c=4., x=0., y=0.): return [(x+a*(w/2-(c if k else 0)), y+b*(h/2-(0 if k else c))) for a, b, k in ((1,1,0), (1,1,1), (-1,1,1), (-1,1,0), (-1,-1,0), (-1,-1,1), (1,-1,1), (1,-1,0))]
def arche(w, h, f, x, y): return [(x+w/2, y-h/2), (x+w/2, y+h/2-f)]+[(x+w/2*math.cos(a), y+h/2-f+f*math.sin(a)) for a in np.linspace(.35, math.pi-.35, 5)]+[(x-w/2, y+h/2-f), (x-w/2, y-h/2)]
def vitre(P, mat='verre'): return maillage('Vitre', P, [[0,1,2,3]], mat)
def bande(pts, l, e, mat, haut=UZ): return balayage('Bande', pts, [(-e/2,-l/2), (e/2,-l/2), (e/2,l/2), (-e/2,l/2)], mat, haut)
def noter(objs, **k):
    for o in objs:
        for c, v in k.items(): o[c] = v
class note:
    """tout ce qui est créé dans le bloc reçoit suie=, huile="""
    def __init__(s, **k): s.k = k
    def __enter__(s): s.av = set(bpy.data.objects)
    def __exit__(s, *a): noter([o for o in set(bpy.data.objects)-s.av if o.type != 'EMPTY'], **s.k)
rond = lambda p, a, r, m, n=None, nom='Tube': barre(nom, p, a, r, m, n=n)
YZ = lambda x: base3((x,0,0), UY, UX); XZ = lambda y: base3((0,y,0), UX, -UY)

# ---------------- pivots
CHA = pivot('chassis_avant', (0,0,48)); CHB = pivot('chassis_arriere', (0,0,48)); A = pivot('caisse_avant', (0,-350,52), CHA); B = pivot('caisse_arriere', (0,350,52), CHB)
GA = pivot('bogie_avant', (0,-350,44), CHA); GB = pivot('bogie_arriere', (0,350,44), CHB); PLIS = [pivot(f'pli_{i}', (0, -48+16*i, 148)) for i in range(7)]
Rr, Rb = 30., 32.5; W = 4/(2*math.pi*Rr*.01); ZE = Rb             # 4 m/s à pleine cadence ; table de roulement à z = 2,5 (tête de rail)

# ================ BOGIES
def essieu(y):
    o = rond((-91,y,ZE), (91,y,ZE), 5.5, 'acier', 12, 'Essieu'); r = rotor(o, W)
    with pris(r):
        for s in (1, -1):
            F = base3((s*59,y,ZE), UY*s, UX*s); tour('Bandage', [(25,.3), (Rb,0), (Rb,2.2), (Rr+.4,3.2), (Rr,11), (25,11), (25,.3)], F, 'acier_poli', 28)
            L = [cercle(0, 0, 25.6, 24)]
            for i in range(6): a0 = i*math.pi/3; L.append([(q*math.cos(a0+d), q*math.sin(a0+d)) for q, d in ((21.5,.2), (21.5,.52), (21.5,.84), (11,.72), (11,.32))])
            plaque('Voile', L, 4, F@Matrix.Translation((0,0,5.5)), 'peinture_rouge' if y < 0 else 'fonte', .5); tour('Moyeu', [(0,0), (8.6,.2), (8.6,10.5), (6,12), (0,12)], F, 'fonte', 14)
def ressort_lames(x, y, z):
    for i in range(5): l = 34-i*5.6; balayage('Lame', [(x, y+t*l, z-i*1.5-5.5*(1-(t*l/34)**2)) for t in (-1,-.5,0,.5,1)], [(-3.5,-.65), (3.5,-.65), (3.5,.65), (-3.5,.65)], 'acier')
    boite('Bride_ressort', (x,y,z-8.4), (9,5,11), 'fer_noir', .5)
    for s in (1,-1): rond((x-5*(1 if x > 0 else -1),y+s*33.5,z), (x+4.5,y+s*33.5,z) if x > 0 else (x-4.5,y+s*33.5,z), 1.6, 'acier_poli', 8); boite('Jumelle', (x-4.6*(1 if x > 0 else -1), y+s*33.5, z-4), (1.6,5,12), 'fer_noir', .3)
def bogie(yc, moteur):
    for s in (1, -1):
        eng = moteur and s > 0; ajour = [] if eng else [[(yc+q*(20+a), 26+b) for a, b in ((0,0), (26,0), (32,8), (22,15), (0,15))] for q in (1,-1)]
        plaque('Flanc', [[(yc+a, b) for a, b in ((-101,22), (-101,42), (-54,52), (54,52), (101,42), (101,22), (62,20), (32,11), (-32,11), (-62,20))]]+ajour, 3, YZ(s*76.5), 'fer_noir', .5)
        clous([(s*78, yc-96, 38.5), (s*78, yc-53, 48.5), (s*78, yc+53, 48.5), (s*78, yc+96, 38.5)], UX*s, 14, 1.3, 'fonte')
        for d in (-76, 76):
            if eng: continue
            boite('Boite_essieu', (s*84,yc+d,ZE), (12,25,25), 'fonte', 1.5); F = repere((s*90,yc+d,ZE), UX*s); tour('Couvercle', arrondir([(10.5,-.5), (10.5,1), (8,1.8), (0,2.2)], .5), F, 'laiton_mat', 14); tetes([F@V3((8.8*math.cos(a), 8.8*math.sin(a), 1)) for a in np.arange(4)*1.571+.785], [UX*s]*4, 1.2, 'acier'); graisseur((s*85,yc+d-9,ZE+12), UZ, 1.6); ressort_lames(s*84.5, yc+d, ZE+27)
    boite('Traverse', (0,yc,31), (152,34,22), 'fonte', 2); tour('Crapaudine', [(24,40), (24,43), (17,45.5), (0,45.5)], Matrix.Translation((0,yc,0)), 'acier', 20)
    for d in (-97, 97): rond((-76,yc+d,33), (76,yc+d,33), 3.6, 'fer_noir', 10)
with pris(GA), note(huile=.75, suie=.55):
    Y = -350; essieu(Y-76); essieu(Y+76); bogie(Y, True)
    # cinq roues dentées module 8 en ligne : essieu, relais, arbre moteur, relais, essieu
    F = base3((83,Y,ZE), UY, UX); m = .8; C0 = F; ph0 = 0.
    ks = dict(trou=2.4, moyeu=5.5, k=2)
    roue('Roue_motrice_50', m, 50, 4.4, C0, 'laiton', W, bras=5, **ks)
    for an in (0., math.pi):
        R1, p1 = engrener(C0, m, 50, 45, an, 0.); roue('Relais_45', m, 45, 4, R1@Matrix.Rotation(p1, 4, 'Z'), 'laiton_mat', -W*50/45, bras=5, **ks); R2, p2 = engrener(R1, m, 45, 50, an, p1); roue('Roue_essieu_50', m, 50, 4, R2@Matrix.Rotation(p2, 4, 'Z'), 'laiton', W, bras=5, **ks)
        for M_, r in ((R1, 4.6), (R2, 7)):
            c = M_.translation; rond(c-UX*8, c+UX*4, 2.6, 'acier', 10); tour('Chapeau', arrondir([(2.3,2), (r,2), (r,4.6), (r*.6,6), (0,6)], .5), repere(c, UX), 'bronze', 14); tetes([repere(c, UX)@V3((r*.7*math.cos(a), r*.7*math.sin(a), 4.9)) for a in np.arange(4)*1.571], [UX]*4, .8, 'acier')
    # vilebrequin, coulisses, cylindres : le maneton pousse une coulisse droite, le piston suit un sinus exact
    ar = rond((-87,Y,ZE), (88,Y,ZE), 4.5, 'acier', 12, 'Arbre_moteur'); va = rotor(ar, W)
    for s, th in ((1, math.pi/2), (-1, 0.)):
        mn = V3((0, 15*math.cos(th), 15*math.sin(th)))
        with pris(va): plaque('Manivelle', [capsule(15, 7, 4.5)], 3.4, base3((s*88.4,Y,ZE), mn, UX), 'acier', .5); rond(V3((s*87,Y,ZE))+mn, V3((s*98,Y,ZE))+mn, 2.6, 'acier_poli', 10)
        t = rond((s*94,Y+7,ZE), (s*94,Y+118,ZE), 1.7, 'acier_poli', 10, 'Tige_piston'); cp = piston(t, 30, W, .5 if s > 0 else .25)
        with pris(cp): plaque('Coulisse', [rect8(15, 47, 4, Y, ZE), rect8(5.5, 37, 1.5, Y, ZE)], 3.6, YZ(s*94), 'laiton' if s > 0 else 'acier', .4); rond((s*94,Y-7,ZE), (s*94,Y-74,ZE), 1.7, 'acier_poli', 10); tetes([(s*95.8,Y+a,ZE+b) for a in (-5,5) for b in (-20,20)], [UX*s]*4, 1., 'acier')
        boite('Potence_guide', (s*85.5,Y-52,49), (21,6,4), 'fer_noir', .5); boite('Montant_guide', (s*94,Y-52,41), (4,6,18), 'fer_noir', .5); rond((s*94,Y-57,ZE), (s*94,Y-47,ZE), 3.6, 'bronze', 12)
        F = repere((s*95,Y+100,ZE), UY); tour('Cylindre', arrondir([(0,0), (3.4,-4), (3.4,0), (9.6,0), (9.6,3), (8,3.4), (8,46), (9.6,46.4), (9.6,49.5), (4,51), (0,51)], .5), F, 'fonte', 18); tour('Chemise', [(8.7,7), (8.7,42)], F, 'laiton_mat', 18)
        for z, d in ((0,-1), (49.8,1)): tetes([F@V3((7.8*math.cos(a), 7.8*math.sin(a), z)) for a in np.arange(6)*1.047], [UY*d]*6, .9, 'acier')
        boite('Tiroir', (s*88,Y+124,ZE+9), (12,30,8), 'fonte', 1); boite('Console_cylindre', (s*82,Y+112,ZE+1), (14,34,8), 'fer_noir', .6); graisseur((s*95,Y+124,ZE+8), UZ, 1.7)
    # sablières : laitier broyé jeté devant la première roue
    for s in (1,-1): tuyau('Sablage', [(s*66,Y-97,33), (s*66,Y-112,26), (s*65,Y-114,12)], 1.6, 'cuivre', n=7)
with pris(GB), note(huile=.5, suie=.6):
    Y = 350; essieu(Y-76); essieu(Y+76); bogie(Y, False)
FREINS = []
for s in (1, -1):                                                # freins de voie : ressorts qui serrent, huile qui écarte
    f = pivot(f'frein_{s}', (s*64,350,20), GB); FREINS.append(f)
    with pris(f), note(huile=.2): boite('Patin', (s*64,350,9), (9,66,7), 'fonte', 1); boite('Semelle', (s*64,350,5), (6.5,62,2.4), 'bronze', .5); [boite('Chape_patin', (s*64,350+d,14), (7,5,6), 'fer_noir', .5) for d in (-24,24)]
    with pris(GB):
        for d in (-24, 24): verinet((s*64,350+d,43), (s*64,350+d,15), 3.4, 1.4, (GB, f)); boite('Attache_frein', (s*70,350+d,43), (16,6,5), 'fer_noir', .5)
        ressort((s*64,350,16), (s*64,350,42), 5, 1., 3)

# ================ CAISSES
ROUGE, BLEU, CREME = 'peinture_rouge', 'peinture_bleue', 'peinture_creme'
def caisse(k, bas):
    """k = -1 : avant, 1 : arrière. Les cotes y sont données en valeur absolue, 62 côté taille"""
    Yk = lambda y: y*k
    for x in (-46, 46): balayage('Longeron_chassis', [(x,Yk(62),38), (x,Yk(575),38)], [(-4,-7), (4,-7), (4,-5.6), (.8,-5.6), (.8,5.6), (4,5.6), (4,7), (-4,7), (-4,5.6), (-.8,5.6), (-.8,-5.6), (-4,-5.6)], 'fer_noir')
    for y0_, y1_, l_ in ((60,238,213), (238,462,107), (462,575,213)): boite('Plancher', (0,Yk((y0_+y1_)/2),46.2), (l_,y1_-y0_+.4,3.6), 'plaque_sol', .4)     # échancré au droit du bogie : roues et ressorts montent dans les coffres
    for i in range(5):                                           # plancher à fléaux
        for s in (1, -1): y = 108+82*i; boite('Dalle', (s*24.5,Yk(y),48.4), (47,79.5,1.6), 'plaque_sol', .4)
    for x in (-34, 0, 34): boite('Dalle', (x*1.0,Yk(520),48.4), (32,80,1.6), 'plaque_sol', .4)
    for s in (1, -1):
        X = s*107; plaque('Tole_basse', [[(Yk(a), b) for a, b in ((468,38), (463,38), (463,58), (450,70), (250,70), (237,58), (237,38), (62,38), (62,121), (468,121))]], 2, YZ(X), bas, .2)
        bouche = k > 0 and s < 0; T = []
        for i in range(4):
            y = 117+98*i; T.append(arche(82, 88, 12, Yk(y), 170) if k < 0 else rect8(82, 88, 5, Yk(y), 170)); xe = X+s*1.2
            if bouche and i == 2: continue
            plaque('Cadre', [arche(89, 95, 13, Yk(y), 170) if k < 0 else rect8(89, 95, 7, Yk(y), 170), arche(80, 86, 11.5, Yk(y), 170) if k < 0 else rect8(80, 86, 5, Yk(y), 170)], 1.6, YZ(xe), 'laiton_mat', .3)
            vitre([(X,Yk(y)-43,125), (X,Yk(y)+43,125), (X,Yk(y)+43,192), (X,Yk(y)-43,192)], 'verre'); vitre([(X,Yk(y)-43,194), (X,Yk(y)+43,194), (X,Yk(y)+43,213.6), (X,Yk(y)-43,213.6)], 'verre_ambre'); boite('Petit_fer', (X,Yk(y),193), (3,81,2.4), 'laiton_mat', .4)
        for i, bas_ in {(-1,1): ((0,146), (2,176)), (-1,-1): ((3,132), (1,184)), (1,1): ((1,150), (3,180)), (1,-1): ((0,140), (3,166))}[(k,s)]:   # stores de toile, un galon de laiton pour les tirer
            y = 117+98*i; x = X-s*3.4; vitre([(x,Yk(y)-39,bas_), (x,Yk(y)+39,bas_), (x,Yk(y)+39,212), (x,Yk(y)-39,212)], 'toile'); rond((x,Yk(y)-41,bas_), (x,Yk(y)+41,bas_), 1.1, 'laiton', 6, 'Galon'); rond((x-s*1.2,Yk(y)-43,212), (x-s*1.2,Yk(y)+43,212), 2.6, 'toile', 8, 'Rouleau_store'); [boite('Patte', (X-s*2.4,Yk(y)+q*42,212), (7,2,5), 'laiton_mat', .2) for q in (-1,1)]
        plaque('Tole_haute', [[(Yk(a), b) for a, b in ((468,120.5), (62,120.5), (62,236), (468,236))]]+T, 2, YZ(X), CREME, .2)
        if bouche: y = 313; plaque('Tole_rapportee', [rect8(96, 100, 3, Yk(y), 170)], 1.2, YZ(X-1.4), 'tole_rouillee', .3); clous([(X-2,y-45,123), (X-2,y+45,123), (X-2,y+45,217), (X-2,y-45,217), (X-2,y-45,123)], -UX, 9, 1.3, 'fer_noir')
        for i in range(4):                                       # panneaux emboutis et leurs filets
            y = 117+98*i; h0 = 75 if i > 0 else 45; h0 = 45 if y < 190 else 75
            plaque('Panneau_bas', [rect8(86, 114-h0, 5, Yk(y), (114+h0)/2)], 1., YZ(X+s*1.3), bas, .4); i < 3 and plaque('Filet', [rect8(78, 106-h0, 5, Yk(y), (114+h0)/2), rect8(75, 103-h0, 4.4, Yk(y), (114+h0)/2)], .5, YZ(X+s*1.95), 'laiton', .1)
        balayage('Ceinture', [(X,Yk(62),121), (X,Yk(468),121)], [(-2.6,-3), (2.6,-3), (2.9,0), (2.6,3), (-2.6,3)], 'laiton'); balayage('Bas_de_caisse', [(X-s*1,Yk(62),40), (X-s*1,Yk(237),40)], [(-3,-3.5), (3,-3.5), (3,3.5), (-3,3.5)], 'fer_noir')
        bande([(X+s*1.3,Yk(a),b) for a, b in ((237,38), (237,58), (250,70), (450,70), (463,58), (463,38))], 3, 1.4, 'fer_noir', UX); clous([(X+s*1.2,Yk(62),233), (X+s*1.2,Yk(468),233)], UX*s, 19, 1.1); clous([(X+s*1.2,Yk(64.5),44), (X+s*1.2,Yk(64.5),232)], UX*s, 15, 1.2); clous([(X+s*1.2,Yk(465),74), (X+s*1.2,Yk(465),232)], UX*s, 15, 1.2); clous([(X+s*1.2,Yk(240),75), (X+s*1.2,Yk(460),75)], UX*s, 15, 1.1)
        for i in range(5): y = 68+98*i if i < 4 else 463; boite('Montant', (s*104,Yk(y),178), (4,6,116), CREME, .5)
        boite_col((X,Yk(265),142), (6,406,192)); boite_col((s*82,Yk(265),70), (46,380,44))
        # banquettes : lattes de tôle, coffre au-dessus des roues, arceaux
        boite('Coffre', (s*54,Yk(268),67), (2,390,42), 'tole', .3)
        boite('Fond_coffre', (s*79.5,Yk(268),87.05), (53,380,1.6), 'fer_noir', .3)
        for j in range(4): boite('Latte', (s*(62+j*10.6),Yk(268),89.3-(.8 if j in (1,2) else 0)), (8.6,382,3.4), 'fer_blanc' if j else 'laiton_mat', .8)
        for j in range(2): boite('Dossier', (s*104.8,Yk(268),101+j*11), (3,382,8), 'fer_blanc', .8)
        for y in (78, 268, 458): tuyau('Accoudoir', [(s*105,Yk(y),109), (s*70,Yk(y),110), (s*63,Yk(y),107), (s*61,Yk(y),101), (s*60,Yk(y),88)], 1.5, 'laiton', lisse=False, n=6)
        rond((s*50,Yk(80),216), (s*50,Yk(458),216), 1.6, 'laiton', 8, 'Main_courante')
        for y in ((98, 262, 426) if s > 0 else (180, 344)): rond((s*50,Yk(y),48), (s*50,Yk(y),246), 1.7, 'laiton', 8, 'Barre_appui'); tour('Embase', [(4,49), (4,50.4), (1.7,52)], Matrix.Translation((s*50,Yk(y),0)), 'laiton_mat', 10)
        for i in range(5): ancre('assise', (s*78,Yk(118+76*i),91.5), (-s,0,0), place=i+1)
    for i, y in enumerate((149, 231, 313, 395)): ancre('poste', (22*(1 if i % 2 else -1),Yk(y),49.2), (1 if i % 2 else -1,0,0), metier='passager debout')
    # toit : voûte, chéneaux, lanterneau vitré
    ya, yb = (58, 602) if k < 0 else (58, 596); ar = [(x, 234+20*(1-(x/110)**2)) for x in np.linspace(-108.5, 108.5, 11)]
    with note(suie=.85): balayage('Toit', [(0,Yk(min(ya,yb)) if k > 0 else -yb,0), (0,yb if k > 0 else -ya,0)], [(x, z-2.6) for x, z in ar]+[(x, z) for x, z in ar[::-1]], 'zinc')
    for y in np.linspace(ya+8, yb-8, 6): balayage('Joint_debout', [(x, Yk(y), z+.6) for x, z in ar[::2]], [(-.9,-1), (.9,-1), (.9,1), (-.9,1)], 'zinc')
    for s in (1,-1): balayage('Cheneau', [(s*107.6,Yk(ya),233), (s*107.6,Yk(yb),233)], [(-2.4,-3), (2.4,-3), (2.4,3), (-2.4,3)], 'laiton_mat'); barre('Bec', (s*107.6,Yk(yb-6),231), (s*107.6,Yk(yb-6),224), 1.5, 'fer_noir', n=6)
    y0, y1 = (92, 486) if k < 0 else (92, 330)
    for s in (1,-1):
        n = 5 if k < 0 else 3; pas = (y1-y0-10)/n; X = s*44; plaque('Lanterneau', [[(Yk(y0),244), (Yk(y1),244), (Yk(y1),274), (Yk(y0),274)]]+[rect8(pas-12, 12, 2, Yk(y0+5+pas*(i+.5)), 263) for i in range(n)], 2, YZ(X), CREME, .2); vitre([(X,Yk(y0+4),256.4), (X,Yk(y1-4),256.4), (X,Yk(y1-4),269.6), (X,Yk(y0+4),269.6)], 'verre_ambre')
    for y in (y0+1, y1-1): boite('Bout_lanterneau', (0,Yk(y),261), (89,2.4,28), CREME, .3)
    ar2 = [(x, 273+8*(1-(x/50)**2)) for x in np.linspace(-50, 50, 7)]
    with note(suie=.8): balayage('Toit_lanterneau', [(0,min(Yk(y0-5),Yk(y1+5)),0), (0,max(Yk(y0-5),Yk(y1+5)),0)], [(x, z-2) for x, z in ar2]+[(x, z) for x, z in ar2[::-1]], 'zinc')
    plaque('Tympan', [[(-106,233)]+[(x, z-1) for x, z in ar[1:-1]]+[(106,233)]], 2, XZ(Yk(572)), CREME, .2)
    # cloison de la taille : portail rond
    plaque('Cloison', [[(-107,44), (107,44), (107,234), (60,246), (-60,246), (-107,234)], [(-46,49), (46,49), (46,190)]+[(46*math.cos(a), 190+30*math.sin(a)) for a in np.linspace(.3, 2.84, 7)]+[(-46,190)]], 3, XZ(Yk(62)), CREME, .3)
    # luminaires à mèche
    for y in (170, 370):
        rond((0,Yk(y),276), (0,Yk(y),242.8), 1.3, 'laiton', 8); tour('Abat_jour', [(1.1,250.5), (4,248.5), (13,241), (13.6,240), (12.6,240.4), (4.4,243.6), (1.1,243.6)], Matrix.Translation((0,Yk(y),0)), 'laiton', 13); tour('Globe', [(4,244), (7,239), (7,234), (4,230), (0,229)], Matrix.Translation((0,Yk(y),0)), 'verre_ambre', 12); tour('Meche', [(0,244.2), (2.4,241), (2.4,234), (0,232)], Matrix.Translation((0,Yk(y),0)), 'lampe', 8); lampe((0,Yk(y),227), 75, (1.,.62,.28), 6, groupe='logis')
    boite_col((0,Yk(318),46), (214,516,5))
    for s in (1,-1): boite_col((s*77,Yk(62),145), (62,5,196))
with pris(A): caisse(-1, ROUGE)
with pris(B): caisse(1, BLEU)


# ================ PLATEFORME AVANT, PORTES À PERSIENNES
VANT, GRILLES = [], []
def vantail(x, y, d, s):
    """demi-porte : charnière en y, le vantail va vers y + 47 d"""
    v = pivot('vantail', (x,y,50), A); m = y+d*24
    with pris(v):
        plaque('Cadre_porte', [rect8(47, 175, 2, m, 137.5), rect8(34, 66, 4, m, 181), rect8(34, 78, 2, m, 101)], 3, YZ(x), ROUGE, .4); vitre([(x,m-18,147), (x,m+18,147), (x,m+18,215), (x,m-18,215)], 'verre')
        for i in range(9): boite('Lame_persienne', (0,0,0), (.8,35,9.4), 'laiton_mat', .25, Matrix.Translation((x,m,66+i*8.8))@Matrix.Rotation(-s*.7, 4, 'Y'))
        rond((x+s*3.4,m+d*17,110), (x+s*3.4,m+d*17,142), 1.1, 'laiton', 8, 'Poignee_porte'); [boite('Patte', (x+s*2.4,m+d*17,z), (3,2.4,2.4), 'laiton', .4) for z in (111,141)]
        for z in (62, 212): boite('Paumelle', (x+s*2,y+d*5,z), (1.4,12,5), 'laiton_mat', .4); tetes([(x+s*2.6,y+d*(2+4*i),z) for i in range(3)], [UX*s]*3, .8, 'acier')
        q = V3((x-s*2,y+d*20,228)); rond(q-UZ*5, q+UZ*2, 1.2, 'acier', 8)
    verinet((x-s*42,y+d*24,231), q, 2.4, 1., (A, v)); rond((x-s*42,y+d*24,228), (x-s*42,y+d*24,246), 1.4, 'fer_noir', 6); VANT.append((v, d*s))
with pris(A):
    for s in (1, -1):
        X = s*106; boite('Linteau', (X,-517,231), (6,104,11), CREME, .6); boite('Seuil', (X,-517,43), (6,104,9), 'fer_noir', .6); balayage('Nez_de_seuil', [(s*108.4,-566,48), (s*108.4,-469,48)], [(-1.4,-1.4), (1.4,-1.4), (1.4,1.4), (-1.4,1.4)], 'laiton')
        rond((s*101,-568,38), (s*101,-568,236), 8, ROUGE, 16, 'Poteau')
        for z in (40, 120, 228): tour('Collier_poteau', [(7.6,-3.2), (9.4,-2.2), (9.4,2.2), (7.6,3.2)], Matrix.Translation((s*101,-568,z)), 'laiton', 14)
        vantail(s*104, -565, 1, s); vantail(s*104, -470, -1, s)
        boite('Marchepied', (s*98,-538,21), (22,46,2.4), 'plaque_sol', .4); balayage('Nez_marche', [(s*109,-561,21), (s*109,-515,21)], [(-1,-1.6), (1,-1.6), (1,1.6), (-1,1.6)], 'laiton')
        for y in (-557, -519): tuyau('Bras_marche', [(s*92,y,21), (s*92,y,34), (s*96,y,45.5)], 1.6, 'fer_noir', lisse=False, n=6)
        boite_col((s*98,-538,21), (22,46,3)); boite_col((0,0,0), (62,96,2), Matrix.Translation((s*127,-517,24))@Matrix.Rotation(s*.79, 4, 'Y'))
        ancre('porte', (s*107,-517,48.4), (s,0,0), classe='P3', largeur=96, vers='interieur'); ancre('interaction', (s*116,-486,125), (-s,0,0), action='monter')
        rond((s*109,-464.5,95), (s*109,-464.5,165), 1.3, 'laiton', 8, 'Montoir'); [boite('Patte', (s*108,-464.5,z), (4,2.6,2.6), 'laiton', .4) for z in (97,163)]
    # coffre de pince et son levier forgé
    boite('Coffre_pince', (0,-508,66), (34,62,36), 'fonte', 1.2); boite('Trappe', (0,-508,84.6), (30,56,1.8), 'laiton_mat', .5); tetes([(a*13,-508+b*25,85.4) for a in (-1,1) for b in (-1,0,1)], [UZ]*6, 1.1, 'acier'); tour('Presse_etoupe', arrondir([(5,85), (5,90), (3.4,93), (0,93)], .5), Matrix.Translation((0,-520,0)), 'bronze', 14)
    boite_col((0,-508,66), (34,62,38)); boite_col((0,-575,142), (206,5,190)); boite_col((0,-626,100), (206,100,130))
LEV = pivot('levier_pince', (13,-492,86), A, UX)
with pris(A): plaque('Secteur', [[(-492+26*math.cos(a), 86+26*math.sin(a)) for a in np.linspace(.5, 2.64, 14)]+[(-492+21*math.cos(a), 86+21*math.sin(a)) for a in np.linspace(2.64, .5, 14)]], 1.2, YZ(9.5), 'laiton', .2); [boite('Pied_secteur', (9.5,-492+d,92), (2,3,16), 'laiton_mat', .3) for d in (-20,20)]
with pris(LEV): plaque('Levier', [capsule(52, 4.5, 2)], 2, base3((13,-492,86), (0,.25,1), UX), 'acier', .4); rond((10,-492,86), (16,-492,86), 2.4, 'bronze', 10); rond((13,-479.4,136.4), (13,-475.5,152), 2, 'laiton', 10, 'Manche'); rond((13,-487,106), (7,-487,106), 1., 'acier_poli', 6)
PIN = pivot('pince', (0,-508,30), CHA); MORS = pivot('mors', (0,-508,3), PIN)
with pris(PIN), note(huile=.9):
    plaque('Lame_pince', [[(-538,46), (-538,16), (-528,7), (-488,7), (-478,16), (-478,46)], rect8(18, 12, 3, -522, 28), rect8(18, 12, 3, -494, 28)], 2.5, YZ(0), 'acier', .3); boite('Mors_fixe', (0,-508,6.2), (2.9,25,3), 'bronze', .4); rond((0,-520,30), (0,-520,124), 1.8, 'acier_poli', 10, 'Tige_pince'); tour('Pommeau', arrondir([(0,122), (3.4,123), (3.8,126), (2,129), (0,129.4)], .6), Matrix.Translation((0,-520,0)), 'laiton', 12)
with pris(MORS): boite('Mors_mobile', (0,-508,2.), (2.9,25,2.8), 'bronze', .4); [boite('Etrier', (0,-508+d,5.4), (2.2,2.4,9.6), 'acier', .3) for d in (-13.4,13.4)]
with pris(CHA): 
    for s in (1,-1): boite('Glissiere', (s*3.4,-508,36), (4,66,15), 'fonte', .6); boite('Bras_glissiere', (s*24,-508,40), (42,10,6), 'fer_noir', .6)

# ================ MUSEAU : boîte d'échappement, lampe, paupières
ZT, RM, SL = 127, 59, 1.23
with pris(A):
    plaque('Tablier', [[(-97,38), (97,38), (97,236), (-97,236)], rect8(26, 62, 4, -74, 158), rect8(24, 66, 4, 75, 130)], 3, XZ(-572), ROUGE, .4); vitre([(-89,-572,125), (-59,-572,125), (-59,-572,191), (-89,-572,191)]); plaque('Cadre', [rect8(33, 69, 6, -74, 158), rect8(25, 61, 4, -74, 158)], 1.6, XZ(-574), 'laiton_mat', .3)
    clous([(-92,-573.6,46), (-92,-573.6,230), (92,-573.6,230), (92,-573.6,46)], -UY, 15, 1.2)
    D = repere((0,-572,ZT), -UY)
    with note(suie=.7): tour('Museau', arrondir([(0,-2), (RM,-2), (RM,74), (RM-4,78), (0,78)], 2), D, 'peinture_noire', 40)
    for z in (3, 38, 70): tour('Cerclage', [(RM-1,z-3), (RM+1.4,z-3), (RM+1.4,z+3), (RM-1,z+3)], D, 'laiton', 40)
    tetes([D@V3(((RM+1.3)*math.cos(a), (RM+1.3)*math.sin(a), z)) for z in (3,70) for a in np.arange(22)*2*math.pi/22], [D.to_3x3()@V3((math.cos(a), math.sin(a), 0)) for z in (3,70) for a in np.arange(22)*2*math.pi/22], 1.2, 'bronze')
    tour('Porte_museau', arrondir([(0,77), (RM-5,77), (RM-5,80), (RM-10,83), (32,86), (0,87)], 1.5), D, CREME, 40); tour('Lunette', arrondir([(RM-7,77), (RM-2.5,77), (RM-2.5,81), (RM-7,82)], .7), D, 'laiton', 40)
    for i, a in enumerate((.55, 1.25, 1.9, 2.6, 3.7, 4.4, 5.0, 5.75)):          # crabots de porte, l'un forgé trop long après une perte
        c, s_ = math.cos(a), math.sin(a); L = 13 if i != 3 else 19; F = base3(D@V3(((RM-5-L*.28)*c, (RM-5-L*.28)*s_, 82.6)), D.to_3x3()@V3((c,s_,0)), -UY); plaque('Crabot', [capsule(L*.62, 2.7, 3.4)], 2.6, F, 'acier' if i != 3 else 'fer_noir', .5); vis(F@V3((L*.2,0,1.2)), -UY, 1.5, 'acier' if i != 3 else 'bronze')
    for z in (-24, 24): plaque('Penture', [capsule(15, 3.6, 2.4)], 1.8, base3((-55,-655.5,ZT+z), (1,-.1,0), -UY), 'fer_noir', .4); rond((-56,-653,ZT+z-5), (-56,-653,ZT+z+5), 3, 'laiton_mat', 10)
    # berceaux et traverse de choc
    for y in (-592, -640): plaque('Berceau', [[(RM*math.cos(a), ZT+RM*math.sin(a)) for a in np.linspace(-2.62, -.52, 13)]+[(52,42), (-52,42)], rect8(26, 14, 4, -20, 57), rect8(26, 14, 4, 20, 57)], 4, XZ(y), 'fonte', .6)
    for s in (1,-1): boite('Bras_de_choc', (s*46,-617,45), (9,92,14), 'fer_noir', .8)
    bp = [(-103,-628,50), (-98,-650,50), (-80,-662,50), (-40,-667,50), (40,-667,50), (80,-662,50), (98,-650,50), (103,-628,50)]; balayage('Traverse_de_choc', bp, [(-5,-11), (5,-11), (5,11), (-5,11)], ROUGE); balayage('Filet_choc', [(x,y-3,62) for x, y, z in bp], [(-3,-1.2), (4,-1.2), (4,1.2), (-3,1.2)], 'laiton'); clous([(-38,-672,57.4), (38,-672,57.4)], -UY, 11, 1.6, 'acier')
    for s in (1,-1): boite('Retour_choc', (s*100,-600,50), (7,60,18), ROUGE, .8)
    for i in range(11):                                          # chasse-corps
        u = (i-5)/5; balayage('Lame_chasse', [(u*70,-664+6*u*u,44), (u*74,-680+8*u*u,28), (u*78,-690+10*u*u,14), (u*80,-697+12*u*u,6.5)], [(-2,-.7), (2,-.7), (2,.7), (-2,.7)], 'fer_noir' if i != 7 else 'laiton_mat', -UY)
    tuyau('Barre_chasse', [(u*80,-695.5+12*u*u,8) for u in np.linspace(-1.04, 1.04, 7)], 1.9, 'acier', lisse=False, n=7); tuyau('Barre_chasse', [(u*75,-683+8*u*u,26) for u in np.linspace(-1.04, 1.04, 7)], 1.5, 'fer_noir', lisse=False, n=6)
    for s in (1,-1): rond((s*62,-688,10), (s*58,-622,40), 1.9, 'fer_noir', 8)
    # lampe-marmite : une rotule de bronze serrée dans la collerette de la porte. Elle tourne, elle vise ; six lames règlent la pupille
    LC = V3((0,-665.5,ZT))
    with note(suie=1.): tour('Fond_collerette', [(24,85.4), (24,86.6), (36.8,86.2), (36.8,84)], D, 'fer_noir', 24)
    for a0, a1 in ((30,150), (220,320)):
        ar_ = [LC+V3((38.2*math.cos(a), 6, 38.2*math.sin(a))) for a in np.radians(np.linspace(a0, a1, 12))]; balayage('Collerette', ar_, [(-2.2,-5), (2.6,-5), (2.6,3.4), (1,5.4), (-2.2,5.4)], 'laiton', -UY); b_ = np.radians(np.linspace(a0+6, a1-6, 5)); tetes([LC+V3((37.8*math.cos(a), .8, 37.8*math.sin(a))) for a in b_], [-UY]*5, 1.3, 'acier')
    tour('Cheminee_lampe', arrondir([(4,0), (4,9), (6.5,10), (6.5,13), (2,15), (0,15)], .5), repere((0,-660,ZT+39), UZ), 'laiton', 12)
OEIL = pivot('oeil', LC, A); IRIS = []
with pris(OEIL):
    L = repere(LC, -UY)@Matrix.Scale(SL, 4); tour('Marmite', arrondir([(0,-16), (19,-16), (19,-13), (23,-11), (25,-5), (24.6,2), (22.6,3.4), (21.5,2), (20,-4), (10,-10), (0,-11)], 1.2), L, 'laiton', 28); tour('Reflecteur', [(20.4,-1), (15,-7), (8,-9.6), (0,-10)], L, 'acier_poli', 24); tour('Lentille', [(22.4,1.6), (19,5.4), (13,8.6), (6,10.4), (0,11)], L, 'verre', 24)
    tour('Echelon', [(14.2,7.2), (14.8,8.4), (15.5,6.4)], L, 'verre', 24); tour('Couronne_iris', [(16.2,1.), (16.2,1.7), (21.6,2.2), (21.6,1.2)], L, 'laiton', 24)
    tour('Flamme', [(0,-10), (4.6,-8.6), (7,-4.6), (4.6,-1.1), (0,-.3)], L, 'lampe', 14); lampe(LC-UY*16, 1500, (1.,.60,.25), 28, (0,-1,-.13), 62, ombre=True)
    for s in (1,-1): boite('Oreille', (s*32,-665.5,ZT), (6,10,10), 'laiton_mat', 1)
    rond((31,-668,ZT+4), (38.5,-668,ZT+4), 1.5, 'acier', 8, 'Doigt')
for i in range(6):
    f = math.radians(60*i+12); u = V3((math.cos(f), 0, math.sin(f))); pv = pivot(f'iris_{i}', LC, OEIL); IRIS.append((pv, u))
    with pris(pv): plaque('Lame_iris', [[(9,-10.5), (9,10.5), (18,10), (21.5,0), (18,-10)]], .16, base3(LC-UY*.4*SL, u, -UY)@Matrix.Rotation(.075, 4, 'X')@Matrix.Scale(SL, 4), ('laiton_mat', 'bronze')[i % 2] if i != 4 else 'acier')
def paupiere(nom, e0, e1, mat, r=27.2*SL, ep=1.):
    na, ne = 13, 7; V = []; g = []
    for q in (r, r-ep):
        for i in range(na):
            for j in range(ne): a = math.radians(-78+156*i/(na-1)); e = math.radians(e0+(e1-e0)*j/(ne-1)); V.append((LC.x+q*math.sin(a), LC.y-q*math.cos(a)*math.cos(e), LC.z+q*math.cos(a)*math.sin(e)))
    F = []; I = lambda k, i, j: k*na*ne+i*ne+j
    for i in range(na-1):
        for j in range(ne-1): F += [(I(0,i,j), I(0,i+1,j), I(0,i+1,j+1), I(0,i,j+1)), (I(1,i,j), I(1,i,j+1), I(1,i+1,j+1), I(1,i+1,j))]
    for i in range(na-1): F += [(I(0,i,0), I(1,i,0), I(1,i+1,0), I(0,i+1,0)), (I(0,i,ne-1), I(0,i+1,ne-1), I(1,i+1,ne-1), I(1,i,ne-1))]
    for j in range(ne-1): F += [(I(0,0,j), I(0,0,j+1), I(1,0,j+1), I(1,0,j)), (I(0,na-1,j), I(1,na-1,j), I(1,na-1,j+1), I(0,na-1,j+1))]
    maillage(nom, V, F, mat); bd = [V[I(0,i,0)] for i in range(na)]; tuyau('Ourlet', bd, 1.25, 'laiton', lisse=False, n=6)
    for s in (1,-1): plaque('Joue_paupiere', [capsule(11, 5.6, 5)], 1.6, base3(LC+UX*s*35, (0,-math.cos(math.radians((e0+e1)/2)),math.sin(math.radians((e0+e1)/2))), UX), 'laiton_mat', .3)
PH, PB = pivot('paupiere_haute', LC, OEIL), pivot('paupiere_basse', LC, OEIL)
with pris(PH):
    paupiere('Paupiere_haute', 40, 128, 'laiton'); c = LC+V3((-38.6,0,0)); rond(c, c+UX*5, 3, 'acier', 10); QL = LC+V3((-39,9,9)); plaque('Biellette', [capsule((QL-c).length, 3, 2.2)], 1.6, base3(c+UX*.6, V3((0,9,9)), UX), 'acier', .3); tetes([(27.4*SL*math.sin(b), LC.y-27.4*SL*math.cos(b)*.70, LC.z+27.4*SL*math.cos(b)*.714) for b in np.linspace(-.8, .8, 7)], [(math.sin(b), -math.cos(b)*.70, math.cos(b)*.714) for b in np.linspace(-.8, .8, 7)], .9, 'bronze')
with pris(PB): paupiere('Paupiere_basse', -52, -118, 'fer_noir'); rond(LC+UX*34, LC+UX*39.5, 3.4, 'acier', 10)
verin((-39,-652,ZT-24), QL, 4.4, 1.8, .4, 'laiton_mat', prises=False, pivots=(A, PH))
with pris(A): boite('Ancrage_paupiere', (-39,-648,ZT-25), (6,12,6), 'fer_noir', .6); boite('Ancrage_regard', (54,-657,ZT+12), (5,10,6), 'fer_noir', .4)
verinet((54,-662,ZT+12), (37.6,-668,ZT+4), 2.2, 1., (A, OEIL))     # tourne l'œil vers celui qui monte

# joue droite : tambour des habitués sous verre, et son horlogerie
with pris(A):
    TX, TY = 75, -587
    for z in (94, 166): boite('Socle_tambour', (TX,-586,z), (31,28,4), 'laiton', .8)
    for a in (-14, 14): rond((TX+a,-598,94), (TX+a,-598,166), 1.3, 'laiton', 8)
    vitre([(TX-14,-598.5,95), (TX+14,-598.5,95), (TX+14,-598.5,165), (TX-14,-598.5,165)], 'verre'); [vitre([(TX+a,-598,95), (TX+a,-573,95), (TX+a,-573,165), (TX+a,-598,165)], 'verre') for a in (-14.6,14.6)]
    boite('Fond_tambour', (TX,-573.5,130), (28,1.4,70), 'fer_noir', .2)
    ax = tour('Tambour_habitues', arrondir([(0,0), (8,0), (8,50), (0,50)], .4), Matrix.Translation((TX,TY,108)), 'laiton', 20); tb = rotor(ax, .04); rg = np.random.default_rng(417)
    with pris(tb):
        th = rg.uniform(0, 6.283, 95); zz = 110+np.floor(rg.uniform(0, 24, 95))*1.95; tetes([(TX+8*math.cos(a), TY+8*math.sin(a), z) for a, z in zip(th, zz)], [(math.cos(a), math.sin(a), 0) for a in th], .5, 'acier_poli', 1.6, 4); rond((TX,TY,95), (TX,TY,165), 1.4, 'acier_poli', 8)
    F = Matrix.Translation((TX,TY,102)); roue('Roue_tambour', .4, 30, 2.4, F, 'laiton_mat', .04, trou=1.4, bras=5, k=2); G1, p1 = engrener(F, .4, 30, 12, -2.6); roue('Pignon_tambour', .4, 12, 2.8, G1@Matrix.Rotation(p1, 4, 'Z'), 'acier', -.1, trou=.6, k=2); c = G1.translation; rond(c-UZ*7, c+UZ*61, .7, 'acier_poli', 6)
    boite('Peigne', (TX-10.6,TY-2,130), (1.6,3,70), 'bronze', .3); [boite('Palpeur', (TX-9,TY-2.6,109+i*4.1), (2.4,1.6,.7), 'acier_poli', .1) for i in range(13)]
    # joue gauche : pression, eau, robinet de purge du museau
    cadran(repere((-74,-573.5,108), -UY), 10, 25, 18, 14.5, 30, (.02,2.3)); cadran(repere((-86,-573.5,88), -UY), 5.4, 10, 8, 5, 20, (.05,3.1)); conduite([(-74,-575.5,99), (-74,-577,80), (-60,-586,76), (-38,-592,88)], 1.3, 'cuivre'); tour('Boisseau', [(0,-4), (2.6,-3), (2.6,3), (0,4)], repere((-74,-577,76), UZ), 'laiton', 8); rond((-74,-577,76), (-74,-584,76), 1., 'laiton', 6); boite('Manette', (-74,-584,79), (2,1.2,9), 'laiton', .2); conduite([(-74,-577,72), (-74,-577,40)], 1.3, 'cuivre')
    # girouette de ligne et visière
    boite('Girouette', (14,-577,212), (118,9,47), 'fer_noir', 1); plaque('Cadre_girouette', [rect8(119, 48, 3, 14, 212), rect8(111, 40.6, 1.5, 14, 212)], 2, XZ(-582), 'laiton', .4); boite('Tole_girouette', (14,-581.2,212), (112,.8,41), 'peinture_bleue', .1); panneau('tram_ligne4_arrets', (14,-581.9,212), -UY, 110)
    for x in (-20, 48): tuyau('Col_de_cygne', [(x,-582,234), (x,-594,241), (x,-603,238)], 1.2, 'laiton', n=6); tour('Calotte', [(1,2), (3,1), (7,-4), (6.4,-4), (1,0)], repere((x,-602,238), (0,-.4,1)), 'laiton', 12); tour('Meche', [(0,0), (2.4,-1), (2.4,-3), (0,-4.6)], repere((x,-602,238), (0,-.4,1)), 'lampe', 8)
    lampe((14,-603,230), 30, (1.,.62,.28), 3.5, (0,.7,-.7), 120)
    plaque_id((-20,-672.05,50), -UY, [('TRAM-IV-0193', 5)], 46, 9); plaque_id((36,-672.05,50), -UY, [('PROPRIÉTÉ DE LA FONDERIE', 2.6)], 42, 6, 'fer_noir')

with pris(A):                                                    # côté cabine : fond du museau, régulateur, came qui connaît la ligne et couche la cheminée
    K = repere((0,-570.8,ZT), UY); tour('Fond_museau', [(RM-1,0), (RM-1,2.6), (46,4), (43,6.4), (16,8.4), (0,8.8)], K, 'fonte', 30); tour('Cerclage', [(RM-1,1), (RM+2.6,1), (RM+2.6,3.6), (RM-3,3.8)], K, 'laiton', 32); tetes([K@V3(((RM-.4)*math.cos(a), (RM-.4)*math.sin(a), 3.6)) for a in np.arange(20)*math.pi/10], [UY]*20, 1.5, 'bronze')
    for a in np.arange(6)*math.pi/3+.26: d = K.to_3x3()@V3((math.cos(a), math.sin(a), 0)); balayage('Nervure', [K@V3((44*math.cos(a), 44*math.sin(a), 6)), K@V3((17*math.cos(a), 17*math.sin(a), 8))], [(-1.2,-1), (1.2,-1), (.8,2), (-.8,2)], 'fonte', UY)
    tour('Boite_regulateur', [(15,7.6), (15,11), (12,13), (5,13.6), (5,17), (0,17.6)], K, 'laiton_mat', 20); tetes([K@V3((13*math.cos(a), 13*math.sin(a), 12)) for a in np.arange(8)*math.pi/4], [UY]*8, 1.2, 'acier')
    q0 = V3((0,-556.4,ZT)); plaque('Levier_regulateur', [capsule(44, 4.4, 2.2)], 1.8, base3(q0, (.9,0,.44), UY), 'acier', .2); q1 = q0+V3((.9,0,.44)).normalized()*44; rond(q1, q1+UY*11, 1.9, 'laiton', 8, 'Manche')
    cadran(repere((-27,-565,ZT+28), UY), 8, 25, 18, 14.2, 25, (.03,2.1)); conduite([(-27,-564,ZT+20), (-27,-561.5,ZT+8), (-13,-561,ZT+3)], 1., 'cuivre')
    CL = repere((-32,-566,207), UY); cr = [(q*math.cos(a), q*math.sin(a)) for a in np.arange(30)*2*math.pi/30 for q in (11.5 if int(a*4.6) % 5 == 1 or int(a*4.6) % 11 == 6 else 8.6,)]; cd = plaque('Came_de_ligne', [cr]+[[(5.6*math.cos(b)+1.7*math.cos(c), 5.6*math.sin(b)+1.7*math.sin(c)) for c in np.arange(6)*math.pi/3] for b in np.arange(3)*2.094], 1.8, CL, 'laiton', .1); rotor(cd, -.01); rond((-32,-571,207), (-32,-562,207), 1.8, 'acier_poli', 8, 'Axe_came')
    rond((-43.4,-568,209), (-43.4,-563,209), 2.3, 'bronze', 10, 'Galet_came'); plaque('Bras_palpeur', [capsule(23, 2.6, 2.6)], 1.4, base3((-43.4,-568,209), (-.42,0,.9), UY), 'acier', .2); rond((-53,-571.5,229.7), (-53,-566,229.7), 2., 'laiton', 8); rond((-53,-567,230), (-35,-537,234), 1.1, 'acier_poli', 6, 'Tringle_cheminee')
    tour('Cylindre_cheminee', [(0,0), (2.4,-2), (2.4,0), (4.8,0), (4.8,2.4), (4,2.6), (4,33), (4.8,33.4), (4.8,36), (0,36)], repere((-35,-550,239.5), UY), 'laiton', 14); boite('Tiroir', (-35,-533,233.6), (6,16,5), 'fonte', .5); [boite('Suspente', (-35,y,246), (4,4,8), 'fer_noir') for y in (-544,-519)]
with pris(B):                                                    # dossier de la plateforme : nervures, main courante, horaire de la ligne d'origine
    for x in (-32, 32): balayage('Nervure', [(x,570.6,49), (x,570.6,234)], [(-2.6,-1.6), (2.6,-1.6), (2.6,1), (-2.6,1)], 'laiton_mat', UY)
    balayage('Lisse', [(-96,570.4,112), (96,570.4,112)], [(-1.6,-3), (1.6,-3), (1.6,3), (-1.6,3)], 'laiton'); rond((-88,563,121), (88,563,121), 1.8, 'laiton', 8, 'Main_courante'); [rond((x,563,121), (x,572,121), 1.4, 'laiton', 6, 'Patte') for x in (-86,-30,30,86)]
    boite('Tole_horaire', (0,569.8,172), (60,1.8,74), 'fer_blanc', .3); panneau('tram_ligne7_horaire', (0,568.6,172), -UY, 56); tetes([(a*27,568.9,172+b*34) for a in (-1,1) for b in (-1,1)], [-UY]*4, 1.3, 'laiton')
    clous([(-92,570.4,54), (-36,570.4,54)], -UY, 14, 1.3, 'acier'); clous([(36,570.4,54), (92,570.4,54)], -UY, 14, 1.3, 'acier')

def lanterne(p, coul, puissance, s=1., groupe='signal'):
    F = Matrix.Translation(V3(p))@Matrix.Scale(s, 4); tour('Socle_lanterne', [(5.6,0), (5.6,2.4), (4,3), (0,3)], F, 'fer_noir', 6); tour('Verre_lanterne', [(4.4,3), (5,9), (4.4,15)], F, 'verre_ambre' if coul == 'lampe' else 'verre', 6); tour('Feu', [(0,2.4), (2.4,6), (2.6,10), (0,13)], F, coul, 8); tour('Chapeau_lanterne', [(3.6,14.8), (5.8,14.8), (5.8,16), (2.6,20), (2.6,22), (3.4,22.4), (1.4,24.6), (0,24.6)], F, 'laiton', 6); a = [F@V3((5.2*math.cos(q), 5.2*math.sin(q), 2)) for q in np.arange(6)*1.047]; [rond(q, q+UZ*14*s, .5, 'fer_noir', 4) for q in a]
    lampe(F@V3((0,0,9)), puissance, (1.,.62,.27) if coul == 'lampe' else (1.,.06,.03), 5, groupe=groupe)
with pris(A):
    for s in (1,-1): boite('Console_lanterne', (s*88,-652,62), (13,13,3), 'fer_noir', .4); lanterne((s*88,-652,63), 'lampe', 28)

# ================ CHEMINÉE BASCULANTE, CLOCHE
CP = V3((-62,-630,262))
with pris(A), note(suie=.9):
    tuyau('Culotte', coudes([(-26,-630,150), (-62,-630,186), (-62,-630,258)], 26), 11, 'tole', lisse=False, n=20); bride(CP-UZ*50, UZ, 11, 'fonte', 8); tour('Siege_conique', arrondir([(10.6,-12), (15,-10), (15,-7), (12,-1.5), (10.6,-1.5)], .5), Matrix.Translation(CP), 'laiton', 20)
    for s in (1,-1): boite('Joue_charniere', CP+V3((s*15.5,2,-4)), (2.4,12,17), 'fer_noir', .6)
    rond((-62,-619,238), (-62,-572,238), 2.2, 'fer_noir', 8, 'Entretoise'); collier((-62,-619,238), UY, 2.2)
    tuyau('Berceau_couchage', [(-83,-540,240), (-80,-540,264), (-73,-540,272)], 1.6, 'fer_noir', n=6); tuyau('Berceau_couchage', [(-42,-540,250), (-46,-540,266), (-51,-540,273)], 1.6, 'fer_noir', n=6)
CHEM = pivot('cheminee', CP, A)
GX = CP.x+27; G0 = base3((GX,CP.y,CP.z), UY, UX); G1, gp = engrener(G0, .8, 40, 14, -math.pi/4); gc = V3(G1.translation); PIG = pivot('pignon_cheminee', gc, A); CRE = pivot('cremaillere_cheminee', gc, A)
with pris(CHEM), note(huile=.8): roue('Roue_cheminee_40', .8, 40, 3, G0, 'laiton', bras=5, trou=2.2, moyeu=5, k=2); rond(CP+UX*15, CP+UX*31, 2.4, 'acier', 10, 'Axe_cheminee')
with pris(PIG), note(huile=.8): roue('Pignon_cheminee_14', .8, 14, 4, G1@Matrix.Rotation(gp, 4, 'Z'), 'acier', trou=1.5, k=2); rond(gc-UX*28, gc+UX*4, 1.6, 'acier_poli', 8)
dl = (gp+math.pi/2+math.pi/14) % (2*math.pi/14)-math.pi/14; yc = gc.y+5.6*dl-4*math.pi*.8; zc = gc.z-5.6     # une dent du pignon dans un creux de la crémaillère
with pris(CRE), note(huile=.9): cremaillere('Cremaillere_cheminee', .8, 12, 3, 2.6, base3((GX,yc,zc), UY, UX), 'acier'); rond((GX,yc+14,239.5), (GX,-546,239.5), 1.3, 'acier_poli', 8, 'Tige_cheminee')
with pris(A): boite('Palier', (-62,gc.y,243), (5,7,13), 'laiton_mat', .5); boite('Palier', (-42.5,-607,247.4), (3,21,6.4), 'laiton_mat', .5); boite('Glissiere', (GX,-589,236.6), (5,38,2.6), 'bronze')
def cheminer(x=0., y=0.): tourner(CHEM, x=x, y=y); tourner(PIG, x=-x*40/14); placer(CRE, dy=-math.radians(x)*16)
with pris(CHEM), note(suie=1.):
    cheminee(CP-UZ*1, 99, 11, 'tole', 0); [tour('Frette', arrondir([(10.8,z-2), (12.6,z-2), (12.6,z+2), (10.8,z+2)], .4), Matrix.Translation(CP), 'laiton', 20) for z in (6,40,76)]; tetes([CP+V3((12.5*math.cos(a), 12.5*math.sin(a), z)) for z in (6,40,76) for a in np.arange(8)*.785], [V3((math.cos(a), math.sin(a), 0)) for z in (6,40,76) for a in np.arange(8)*.785], .9, 'acier')
    rond(CP-UX*18.5, CP+UX*18.5, 2.4, 'acier', 10); plaque('Bras_contrepoids', [capsule(27, 4, 3)], 2.4, base3(CP+UX*18, (0,-1,-.12), UX), 'fer_noir', .4); rond(CP+V3((14.5,-27,-3.2)), CP+V3((23,-27,-3.2)), 9, 'fonte', 18, 'Contrepoids'); QC = CP+V3((-18,-17,-4)); plaque('Bras_verin', [capsule((QC-CP-UX*-18).length, 4, 3)], 2.4, base3(CP-UX*18, (0,-17,-4), UX), 'fer_noir', .4)
    plaque('Piece_de_cheminee', [rect8(14, 17, 2)], .8, base3(CP+V3((0,-11.2,58)), UX, -UY), 'cuivre', .2); tetes([CP+V3((a,-11.6,58+b)) for a in (-5,0,5) for b in (-6.5,6.5)], [-UY]*6, .8, 'fer_noir'); vapeur(CP+UZ*99, (0,.25,1), 1.4, .35, 2.2, 'fumee', 1.6, CHEM)
    vapeur(CP+UZ*97, (0,.2,1), .5, .25, 2.6, 'suie', .8, CHEM)
verin((-80,-636,196), QC, 6, 2.6, .35, pivots=(A, CHEM))
with pris(A): boite('Ancrage_verin', (-72,-634,197), (20,7,6), 'fer_noir', .6); tuyau('Conduite', [(-80,-641.5,204), (-84,-630,186), (-88,-600,196), (-90,-571,206)], 1., 'cuivre', n=6)
with pris(A):
    rond((52,-548,240), (52,-548,303), 3, 'laiton', 12, 'Potence'); tour('Embase', arrondir([(8,248), (8,252), (4,255), (3,255)], .5), Matrix.Translation((52,-548,0)), 'laiton_mat', 14); tuyau('Bras_potence', [(52,-548,300), (52,-560,306), (52,-583,305)], 2.4, 'laiton', n=10); tuyau('Volute', [(52,-548,280), (52,-558,288), (52,-566,303)], 1.6, 'laiton', n=8)
CLO = pivot('cloche', (52,-581,303), A); MAR = pivot('marteau', (52,-548,276), A)
with pris(CLO): tour('Cloche', arrondir([(0,0), (4,0), (4,-3), (7.6,-5), (9.4,-12), (11,-20), (15,-27), (15,-29), (13.4,-29), (9.6,-21), (8,-12), (0,-7)], .8), Matrix.Translation((52,-581,302)), 'bronze', 18); rond((52,-581,300), (52,-581,307), 2, 'acier', 8); tour('Frappe', [(14.3,-29.2), (15.35,-28), (14.1,-26.4)], Matrix.Translation((52,-581,302)), 'acier_poli', 18)
with pris(MAR): rond((52,-548,276), (52,-560,276), 1.2, 'acier', 8); tour('Marteau', arrondir([(0,-4.4), (3.2,-4.4), (3.6,0), (3.2,3), (0,3)], .5), repere((52,-560.5,276), -UY), 'acier', 12); rond((48,-548,276), (56,-548,276), 2.4, 'bronze', 8)
with pris(A): ressort((56,-549,262), (56,-549,275), 1.6, .4, 5)

# ================ TAILLE À SOUFFLET
def anneau(rx, rz, n=36, k=3.2): return [(rx*np.sign(math.cos(a))*abs(math.cos(a))**(2/k), rz*np.sign(math.sin(a))*abs(math.sin(a))**(2/k)) for a in np.arange(n)*2*math.pi/n]
basz = lambda z, q, e: z*q*e if z > 0 else z*(1.063-.03*(1-q)/.14)      # en bas les plis s'aplatissent sous la plaque tournante : le passage reste de plain-pied
EP = [1.]+[(1 if i % 2 else .985)*(1-.30*math.sin(math.pi*i/6)) for i in range(7)]+[1.]; EZ = [1.]+[(1 if i % 2 else .985)*(1-.17*math.sin(math.pi*i/6)) for i in range(7)]+[1.]
fond = lambda E, i, j, v: 1-(1-v*(E[i+1]+E[j+1])/2/E[i+1])*13/8       # la toile file 5 cm au-delà du creux : les plis se recouvrent encore quand la courbe les ouvre
for i, p in enumerate(PLIS):
    y = -48+16*i; e, ez = EP[i+1], EZ[i+1]; n = 28; prof = [(fond(EP,i,i-1,.85), fond(EZ,i,i-1,.9), -13), (1.,1.,0), (fond(EP,i,i+1,.85), fond(EZ,i,i+1,.9), 13)]
    with pris(p), note(suie=.7):
        rg = [(q, qz, yy, d) for d in (0, 2.2) for q, qz, yy in prof]; V = []; 
        for q, qz, yy, d in rg: V += [(x*e*(q+(max(q,.96)-q)*min(1,(z/98)**2) if z < 0 else q)-(d*np.sign(x) if d else 0), y+yy, 148+basz(z,qz if z > 0 else max(q,.84),ez)-(d*np.sign(z) if d and z > 0 else 0)) for x, z in anneau(92, 98, n)]
        F = [(k*n+j, k*n+(j+1) % n, (k+1)*n+(j+1) % n, (k+1)*n+j) for k in (0,1,3,4) for j in range(n)]; F = [f if (l//n) < 2 else f[::-1] for l, f in enumerate(F)]; maillage('Pli', V, F, 'toile', lisse=30.)
        an = [V3((x*e*1.004, y, 148+basz(z,1.,ez*1.004))) for x, z in anneau(92, 98, n)]; tuyau('Cerceau', an+[an[0]], 1.6, 'fer_noir', lisse=False, n=3, bouts=False)
with pris(PLIS[3]), note(huile=.6): 
    for x in (-9, 9): rond((x,0,222), (x,0,254), 1.8, 'fer_noir', 8)
    tour('Joint_tournant', arrondir([(0,252), (12,252), (12,255), (8.6,256), (8.6,273), (10.6,274), (10.6,277), (5,279), (0,279)], .5), Matrix.Identity(4), 'bronze', 20); tetes([(9.4*math.cos(a), 9.4*math.sin(a), 276.8) for a in np.arange(6)*1.047], [UZ]*6, 1.1, 'acier'); graisseur((0,0,278.5), UZ, 1.8)
    vapeur((0,-9,272), (0,-.4,1), .25, .1, .8, 'vapeur', .7)
with pris(PLIS[1]): plaque('Rustine', [rect8(15, 26, 3)], .7, base3((-74.4,-36.6,150), (.9,.5,0) , (-.5,.9,0)), 'mailles', .1)
with pris(PLIS[4]): plaque('Rustine', [rect8(13, 21, 3)], .7, base3((64.6,20.5,170), (.86,-.5,0), (.5,.86,0)), 'mailles', .1)
with pris(CHA): tour('Plaque_tournante', arrondir([(0,46), (58,46), (58,49.4), (0,50)], .4), Matrix.Identity(4), 'plaque_sol', 28); [boite('Bavette', (s*46,0,54), (1.6,84,11), 'laiton_mat') for s in (1,-1)]; tour('Rotule', arrondir([(0,22), (13,22), (17,28), (17,38), (13,46), (0,46)], .8), Matrix.Identity(4), 'fonte', 20); boite('Fleche_attelage', (0,-34,33), (18,58,9), 'fer_noir', .8); boite_col((0,0,48), (112,130,3))
with pris(CHB): boite('Fleche_attelage', (0,34,30), (18,58,9), 'fer_noir', .8)
with pris(CHA), note(huile=.5): boite('Entretoise', (0,-64,36), (100,8,12), 'fer_noir', .8)
with pris(CHB), note(huile=.5): boite('Entretoise', (0,64,36), (100,8,12), 'fer_noir', .8)
for P_, k, m in ((A,-1,ROUGE), (B,1,BLEU)):
    with pris(P_): an = anneau(97, 100, 28); plaque('Cadre_taille', [[(x,148+(min(z,97) if z > 0 else z*1.06)) for x, z in an], [(x*.86,148+(z*.86 if z > 0 else z*1.015)) for x, z in anneau(92, 98, 28)]], 3, XZ(k*58.5), 'laiton_mat', .4); tetes([(x*.955,k*56.8,148+(min(z,96)*.955 if z > 0 else z*1.035)) for x, z in an[::1]], [(0,-k,0)]*28, 1.3, 'acier')

# ================ VAPEUR VIVE ET ÉCHAPPEMENT
with pris(B):
    conduite([(0,612,170), (0,612,262), (62,612,262), (62,44,262), (0,44,262), (0,8,262)], 4.2, 'cuivre', coude=13)
    for y in (560, 430, 300, 170, 84): z0 = 254 if y < 560 else 250; boite('Berceau_conduite', (62,y,253), (5,3,13), 'fer_noir', .4); tour('Collier_conduite', [(4,-2), (5.4,-2), (5.4,2), (4,2)], repere((62,y,262), UY), 'laiton', 12)
    bride((62,500,262), UY, 4.15, 'laiton_mat', 6); robinet((0,612,205), UZ, UY, 4.4)
with pris(A):
    conduite([(0,-8,268), (0,-40,268), (100,-40,268), (100,-53,268), (100,-53,30), (100,-120,30), (62,-120,30), (62,-170,30)], 3.4, 'cuivre', coude=9)
    for z in (226, 150, 74): boite('Bride_descente', (100,-58,z), (9,7,4), 'laiton_mat', .5)
    robinet((100,-53,118), UZ, UY, 3.4)
    for s in (1,-1): tuyau('Flexible', [(62,-166,30), (s*74,-184,20), (s*88,-206,30), (s*88,-222,37)], 2.6, 'mailles', n=8)
    tour('Clarinette', arrondir([(0,0), (6,0), (6,10), (0,10)], .6), repere((62,-160,30), -UY), 'laiton_mat', 14)
    # échappement : sous les traverses, puis dans le museau par le bas
    conduite([(-80,-232,16), (30,-232,14), (30,-600,14), (30,-600,86)], 4.6, 'tole', coude=14, ecrous=False); bride((30,-600,62), UZ, 4.6, 'fonte', 6); conduite([(88,-222,22), (80,-232,15), (28,-232,14)], 4., 'tole', ecrous=False); [boite('Suspente', (30,y,27), (2,4,24), 'fer_noir', .3) for y in (-540,-250)]
    vapeur((30,-592,16), (0,-.3,-1), .3, .12, .9, 'goutte', .5)
    for s in (1, -1): vapeur((s*98,-190,24), (s*.7,.6,-.3), .8, .22, 2.4, 'vapeur', 2.)
    # huile à 80 bar : bâche, pompe à main, deux conduites le long du brancard gauche
    F = repere((-86,-78,26), -UY); tour('Bache_huile', arrondir([(0,0), (9,1), (12,4), (12,70), (9,73), (0,74)], 1), F, 'laiton_mat', 20); [tour('Sangle', [(12,z-1.6), (12.8,z-1.6), (12.8,z+1.6), (12,z+1.6)], F, 'fer_noir', 20) for z in (14,58)]; [boite('Suspente', (-86,-78-z,40), (4,3.4,10), 'fer_noir', .4) for z in (14,58)]; graisseur((-86,-112,37.5), UZ, 2.2)

# ================ ARRIÈRE : plateforme ouverte, accumulateur, échelle
with pris(B):
    plaque('Portique', [[(-107,44), (107,44), (107,234), (60,246), (-60,246), (-107,234)], [(-56,49), (56,49), (56,204), (42,220), (-42,220), (-56,204)]], 3, XZ(466.5), BLEU, .3)
    plaque('Dossier_arriere', [[(-97,38), (97,38), (97,236), (-97,236)], rect8(44, 38, 5, -66, 202), rect8(44, 38, 5, 66, 202)], 3, XZ(572), BLEU, .4); [vitre([(x-23,572,182), (x+23,572,182), (x+23,572,222), (x-23,572,222)]) for x in (-66,66)]; [plaque('Cadre', [rect8(51, 45, 7, x, 202), rect8(43, 37, 4.6, x, 202)], 1.6, XZ(574), 'laiton_mat', .3) for x in (-66,66)]
    clous([(-92,573.6,46), (-92,573.6,230), (92,573.6,230), (92,573.6,46)], UY, 15, 1.2)
    for s in (1, -1):
        X = s*106; boite('Linteau', (X,517,231), (6,104,11), CREME, .6); boite('Seuil', (X,517,43), (6,104,9), 'fer_noir', .6); balayage('Nez_de_seuil', [(s*108.4,469,48), (s*108.4,566,48)], [(-1.4,-1.4), (1.4,-1.4), (1.4,1.4), (-1.4,1.4)], 'laiton'); rond((s*101,568,38), (s*101,568,236), 8, BLEU, 16, 'Poteau')
        for z in (40, 120, 228): tour('Collier_poteau', [(7.6,-3.2), (9.4,-2.2), (9.4,2.2), (7.6,3.2)], Matrix.Translation((s*101,568,z)), 'laiton', 14)
        boite('Marchepied', (s*98,517,21), (22,76,2.4), 'plaque_sol', .4); balayage('Nez_marche', [(s*109,479,21), (s*109,555,21)], [(-1,-1.6), (1,-1.6), (1,1.6), (-1,1.6)], 'laiton'); [tuyau('Bras_marche', [(s*92,y,21), (s*92,y,34), (s*96,y,45.5)], 1.6, 'fer_noir', lisse=False, n=6) for y in (486,548)]
        boite_col((s*98,517,21), (22,76,3)); boite_col((0,0,0), (62,96,2), Matrix.Translation((s*127,517,24))@Matrix.Rotation(s*.79, 4, 'Y')); ancre('porte', (s*107,517,48.4), (s,0,0), classe='P3', largeur=96, vers='interieur'); ancre('interaction', (s*116,517,120), (-s,0,0), action='ouvrir le portillon')
        g = pivot('portillon', (s*104,470,52), B); GRILLES.append((g, s))
        with pris(g):
            for z in (56, 104, 142): rond((s*104,470,z), (s*104,564,z), 1.7 if z < 140 else 2.2, 'fer_noir' if z < 140 else 'laiton', 8)
            for i in range(8): y = 470+i*13.4; rond((s*104,y,56), (s*104,y,142 if i in (0,7) else 104), 1.4 if i in (0,7) else .9, 'fer_noir', 6)
            tuyau('Croix', [(s*104,470,104), (s*104,517,128), (s*104,564,104)], 1.2, 'fer_noir', n=6); tour('Paumelle', [(0,0), (2.8,0), (2.8,6), (0,6)], Matrix.Translation((s*104,470,60)), 'laiton_mat', 8)
        ancre('poste', (s*62,520,49.2), (s,0,0), metier='passager debout'); ancre('poste', (s*62,-528,49.2), (0,-1,0), metier='passager debout', parent=A)
    boite_col((0,574,142), (200,5,190)); boite_col((0,634,110), (206,118,140))
    for s in (1,-1): boite_col((s*81.5,466.5,142), (51,5,190))
    # accumulateur calorifugé sous chemise de laiton
    ZA = 122; K = repere((0,572,ZA), UY)
    with note(suie=.6): tour('Chemise_accumulateur', arrondir([(0,-1), (53,-1), (53,92), (50,95), (0,95)], 1.5), K, 'laiton_mat', 36); tour('Fond_bombe', arrondir([(0,94), (50,94), (49,100), (40,109), (22,115.6), (0,118)], 3), K, 'fonte', 30)
    for z in (4, 34, 64, 90): tour('Cerclage', [(52.6,z-2.6), (54.6,z-2.6), (54.6,z+2.6), (52.6,z+2.6)], K, 'laiton' if z != 34 else 'acier', 30)
    tetes([K@V3((47.6*math.cos(a), 47.6*math.sin(a), 100.4)) for a in np.arange(22)*2*math.pi/22], [UY]*26, 1.7, 'fer_noir')
    tour('Trou_d_homme', arrondir([(0,112), (16,112), (16,118), (13,119.6), (0,120)], .6), K, 'fonte', 24); tetes([K@V3((13.4*math.cos(a), 13.4*math.sin(a), 119)) for a in np.arange(8)*.785], [UY]*8, 1.5, 'acier'); plaque_id((0,692,ZA+5), UY, [('16 BAR', 4.4), ('600 KG D\'EAU', 2.2)], 19, 9)
    for y in (592, 648): plaque('Berceau', [[(53*math.cos(a), ZA+53*math.sin(a)) for a in np.linspace(-2.62, -.52, 13)]+[(52,42), (-52,42)], rect8(26, 14, 4, -20, 55), rect8(26, 14, 4, 20, 55)], 4, XZ(y), 'fonte', .6)
    for s in (1,-1): boite('Bras_de_choc', (s*46,612,45), (9,82,14), 'fer_noir', .8)
    bp = [(103,612,50), (98,640,50), (80,654,50), (-80,654,50), (-98,640,50), (-103,612,50)]; balayage('Traverse_de_choc', bp, [(-5,-11), (5,-11), (5,11), (-5,11)], BLEU); balayage('Filet_choc', [(x,y+3,62) for x, y, z in bp], [(-3,-1.2), (4,-1.2), (4,1.2), (-3,1.2)], 'laiton'); [boite('Retour_choc', (s*100,592,50), (7,46,18), BLEU, .8) for s in (1,-1)]
    tour('Dome', arrondir([(12,48), (12,60), (9,66), (0,67)], 1), Matrix.Translation((0,612,ZA)), 'laiton', 20)
    for x in (-15, -24): tour('Soupape', [(4,48), (4,58), (5.4,59), (5.4,61), (3,63), (3,72), (4,73), (0,75)], Matrix.Translation((x,642,ZA)), 'bronze', 12); ressort((x,642,ZA+62), (x,642,ZA+72), 3.8, .5, 4)
    vapeur((-15,642,ZA+76), (0,.1,1), .5, .15, 2.8, 'vapeur', .3)
    cadran(repere((29,690,ZA+30), UY), 9, 25, 18, 13, 30, (.03,2.7)); tuyau('Siphon', [(29,691.5,ZA+21), (29,694,ZA+13), (25,684,ZA+12)], 1.1, 'cuivre', n=7); boite('Patte_cadran', (29,680,ZA+30), (8,22,6), 'fer_noir', .5)
    # niveau d'eau, bouche d'injection, purge
    for z in (-24, 24): rond((-31,678,ZA+z), (-31,697,ZA+z), 1.6, 'laiton', 8)
    rond((-31,695,ZA-28), (-31,695,ZA+28), 1.7, 'verre', 10, 'Tube_niveau'); rond((-31,695,ZA-26), (-31,695,ZA+6), 1.2, 'encre', 8, 'Eau')
    F = repere((24,682,ZA-26), UY); tour('Bouche_injection', arrondir([(0,-6), (6,-6), (6,8), (8.6,9), (8.6,12), (4.6,12), (4.6,4), (0,4)], .5), F, 'bronze', 18); tetes([F@V3((7.2*math.cos(a), 7.2*math.sin(a), 11.8)) for a in np.arange(6)*1.047], [UY]*6, .9, 'acier'); ancre('prise_vapeur', (24,696,ZA-26), UY)
    conduite([(-10,630,72), (-10,630,22)], 2, 'cuivre'); tour('Boisseau', [(0,-5), (3.2,-4), (3.2,4), (0,5)], repere((-10,630,33), UZ), 'laiton', 8); rond((-10,630,33), (-10,639,33), 1.1, 'laiton', 6); boite('Manette', (-10,639,36), (2.2,1.4,11), 'laiton', .2); vapeur((-10,630,21), (0,.2,-1), .25, .08, .8, 'goutte', .4)
    for x in (-88, -62): rond((x,583,64), (x,583,242), 1.7, 'fer_noir', 8, 'Echelle'); [boite('Patte', (x,578,z), (3,12,3), 'fer_noir', .4) for z in (70,150,226)]
    for i in range(7): rond((-88,583,76+i*25), (-62,583,76+i*25), 1.3, 'acier', 6, 'Barreau')
    for s in (1,-1): boite('Console_lanterne', (s*88,644,62), (13,13,3), 'fer_noir', .4); lanterne((s*88,644,63), 'signal_rouge', 16)
    plaque_id((-34,659.05,50), UY, [('CAISSE 2 REPRISE LIGNE 7', 3)], 46, 7); plaque_id((40,659.05,50), UY, [('TRAM-III-0058', 4)], 40, 8, 'fer_noir')
    boite('Tole_consigne', (0,574.3,202), (74,2,38), 'fer_blanc', .3); panneau('cons_tram_pince', (0,575.5,202), UY, 70)

with pris(B):                                                    # galerie : malles de tôle des passagers, sanglées
    for s in (1,-1):
        rond((s*48,345,268), (s*48,552,268), 1.5, 'laiton', 8, 'Galerie'); [rond((s*48,y,246), (s*48,y,268), 1.3, 'laiton', 6, 'Galerie') for y in (346,414,482,551)]
    for y in (345,552): rond((-48,y,268), (48,y,268), 1.5, 'laiton', 8, 'Galerie')
    for x, y, z, w, l, h, m in ((-18,382,266,52,62,28,'tole'), (27,378,263,32,50,22,'peinture_verte'), (6,452,264,80,56,24,'fer_noir'), (-20,520,264,46,48,24,'fer_blanc'), (0,446,283,48,38,15,'tole_rouillee')):
        boite('Malle', (x,y,z), (w,l,h), m, 1.6); [boite('Sangle_malle', (x+d,y,z), (3,l+1.2,h+1.2), 'laiton_mat', .2) for d in (-w*.28, w*.28)]
    tour('Rouleau_toile', [(0,0), (12,0), (12.6,20), (12,42), (0,42)], repere((8,522,264), UX), 'toile', 14); [tour('Sangle_toile', [(12.2,z), (13,z), (13,z+3), (12.4,z+3)], repere((8,522,264), UX), 'laiton_mat', 14) for z in (8,30)]

# ================ MARQUES, TARIF, POIGNÉES, COFFRES SOUS CAISSE
for k, P_ in ((-1,A), (1,B)):
    with pris(P_):
        for s in (1,-1): boite('Tole_tarif', (s*109.3,k*411,96), (2.2,48,36), 'fer_blanc', .3); plaque('Cadre', [rect8(53, 38, 2, k*411, 95.5), rect8(46, 33, 1, k*411, 95.5)], 1.6, YZ(s*110), 'laiton', .2); panneau('tarif_tram', (s*110.5,k*411,96), UX*s, 46); tetes([(s*110.8,k*411+a*24.6,95.5+b*17) for a in (-1,1) for b in (-1,1)], [UX*s]*4, 1.1, 'laiton')
        for i in range(4):
            for s in (1,-1):
                y = k*(120+98*i+(20 if s > 0 else 0)); o = tour('Bague_poignee', [(1.5,-2), (2.4,-2), (2.4,2), (1.5,2)], repere((s*50,y,216), UY), 'laiton_mat', 6); e = oscillant(o, .09+.03*(i % 3), .55+.06*i, .17*i+(.4 if s > 0 else 0))
                with pris(e): boite('Sangle_mailles', (s*50,y,206), (.8,2.6,18), 'mailles', .2); tuyau('Poignee', [(s*50,y-1,198), (s*50,y-6,188), (s*50,y+6,188), (s*50,y+1,198)], .9, 'laiton', lisse=False, n=6)
with pris(A):
    for s in (1,-1): texte('4', base3((s*109.0,-117,79), UY*s, UX*s), 46, 'laiton', .35)
    plaque_id((108.1,-215,220), UX, [('QUARANTE PLACES PESEES', 3)], 46, 6)
with pris(B):
    texte('7', base3((109.0,117,79), UY, UX), 46, 'tole_rouillee', .1); texte('4', base3((-109.0,117,79), -UY, -UX), 46, 'laiton_mat', .35)
    boite('Coffre_outils', (84,205,24), (34,54,26), 'tole', 1); boite('Couvercle_coffre', (102,205,31), (2.4,50,9), 'laiton_mat', .4); [boite('Suspente', (84,205+d,40.5), (30,4,9.5), 'fer_noir', .4) for d in (-18,18)]
    boite('Coffre_barillet', (-86,190,24), (30,64,26), 'fer_noir', 1); F = base3((-102.4,176,24), UY, -UX); T_, w_ = train('Remontoir', F, [(.4,14,30,0.)], .25, ep=1.8); [rond(a.translation+UX*4, a.translation-UX*2.6, 1.6, 'bronze', 8) for a in T_]; [boite('Suspente', (-86,190+d,40.5), (26,4,9.5), 'fer_noir', .4) for d in (-22,22)]

# ================ REGARD
ancre('regard', LC-UY*12, (0,-1,0), parent=OEIL); e = ancre('accroche', (0,-660,ZT+54), (0,-1,0), parent=A); e['info'] = json.dumps(dict(sorte='lanterne'))
for i in range(4): ancre('file', (170,-500+90*i,0), (-1,0,0), rang=i)
ancre('poste', (150,-300,0), (-1,0,0), metier='graisseur de bogie'); ancre('poste', (60,780,0), (0,-1,0), metier='injecteur de terminus')

# ================ MOUVEMENT
J = V3((0,0,148)); W0 = {}
def plier(serre=0.):
    """les sept plis partagent l'angle et le décalage entre les deux caisses"""
    bpy.context.view_layer.update(); D = []
    for c in (A, B): D.append(c.matrix_world@W0[c.name].inverted())
    qa, qb = D[0].to_quaternion(), D[1].to_quaternion(); a, b = D[0]@J, D[1]@J
    for i, p in enumerate(PLIS): w = (i+.5)/7; p.matrix_world = Matrix.Translation(a.lerp(b, w))@qa.slerp(qb, w).to_matrix().to_4x4()@Matrix.Translation(-J)@Matrix.Translation((0,0,serre*math.sin(math.pi*w)))@W0[p.name]
bpy.context.view_layer.update()
for p in PLIS+[A, B]: W0[p.name] = p.matrix_world.copy()
bosse = lambda t, c, l: math.exp(-((t-c)/l)**2)
def pas(t, *P):
    """suite de paliers adoucis : P = (temps, valeur)..."""
    for (a, u), (b, v) in zip(P, P[1:]):
        if t <= b: return u+(v-u)*lisse_(min(max((t-a)/max(b-a, 1e-6), 0), 1))
    return P[-1][1]
def rebond(t, t0, amp, f=9., k=9.): return 0 if t < t0 else amp*math.exp(-k*(t-t0))*math.sin(2*math.pi*f*(t-t0)) 
def yeux(h=0., b=0., az=0., el=0., iris=0.):
    """paupières ; az > 0 : regarde à droite de l'image, el > 0 : vers le haut ; iris > 0 : pupille ouverte, en cm"""
    tourner(PH, x=h); tourner(PB, x=-b); tourner(OEIL, x=-el, z=az)
    for p, u in IRIS: placer(p, dx=u.x*iris*SL, dz=u.z*iris*SL)
def repos(t):
    r = onde(t); tourner(A, x=.10*r+.03*onde(t,3,.2), y=.10*onde(t,1,.3)); tourner(B, x=-.08*onde(t,1,.1), y=-.08*onde(t,2,.1))
    cl = bosse(t,.38,.022)+bosse(t,.455,.018); yeux(8+4*onde(t,1,.6)+44*cl, 3+34*cl, pas(t, (0,0), (.12,0), (.17,10), (.375,10), (.405,-11), (.70,-11), (.76,0), (1,0)), pas(t, (0,0), (.12,0), (.17,-3), (.375,-3), (.405,2), (.70,2), (.76,0), (1,0)), pas(t, (0,0), (.17,1.5), (.375,1.5), (.44,-3.4), (.70,-1.5), (1,0))); cheminer( x=-(1.2+1.2*onde(t,1,.15)+.4*onde(t,4))); tourner(CLO, y=1.5*onde(t,2), x=1.5*onde(t,1,.4)); tourner(LEV, x=.8*onde(t,5)); plier(.6*onde(t,1,.5))
def marche(t):
    c = abs(onde(t,1))**3*.10; tourner(A, x=.16*onde(t,2)+.05*onde(t,5,.2), y=.42*onde(t,1)+.10*onde(t,3,.1)); tourner(B, x=-.14*onde(t,2,.17), y=.38*onde(t,1,-.16)); tourner(CHA, z=.35*onde(t,1,.08)); tourner(CHB, z=-.35*onde(t,1,-.05)); tourner(GA, z=-.5*onde(t,1,.12)); tourner(GB, z=.5*onde(t,1,-.02))
    yeux(2+2*onde(t,2), 0, 4*onde(t,1,.1)+1.2*onde(t,3), 1+onde(t,2,.2), 2+.4*onde(t,2)); cheminer( x=-(2.4+1.2*onde(t,2,.3)+.5*onde(t,6)), y=.7*onde(t,1,.4)); tourner(CLO, x=5*onde(t,2,.1), y=4*onde(t,1,.2)); tourner(MAR, x=-1.5+1.5*onde(t,4)); tourner(LEV, x=1.2*onde(t,8)); [tourner(v, z=d*(.5+.5*onde(t,6,.2*i))) for i, (v, d) in enumerate(VANT)]; [tourner(g, z=-s*(.8+.8*onde(t,2,.3))) for g, s in GRILLES]; plier(.8*onde(t,2,.4))
COUPS = (.08, .20, .44, .52, .60)
def parle(t):
    m = 0; cl = 0
    for c in COUPS: m += 15*bosse(t, c-.035, .02)*(1 if t < c else 0)-6.2*bosse(t, c, .008); cl += rebond(t, c, 5, 14, 12) if t < .97 else 0
    f = 1-lisse_(max(0, (t-.9)/.1)); tourner(MAR, x=m*f); tourner(CLO, x=cl*f, y=.4*cl*f); n = sum(bosse(t, c+.03, .035) for c in COUPS); tourner(A, x=-.22*n+.08*onde(t), y=.12*onde(t,2)); tourner(B, x=.10*onde(t,1,.2)); yeux(4+16*n*(t < .3)-14*bosse(t,.5,.09)+24*bosse(t,.78,.05), 4*n-3*bosse(t,.5,.09)+10*bosse(t,.78,.05), pas(t, (0,0), (.05,8), (.34,8), (.42,-7), (.72,-7), (.86,0), (1,0)), 3*n-4*bosse(t,.78,.05), 2.4*n-3*bosse(t,.78,.06)); cheminer( x=-(1.5+7*bosse(t,.24,.06)+11*bosse(t,.68,.07)-1.2*bosse(t,.82,.05))); plier(1.5*n)
def ouvre(t):
    a = pas(t, (0,0), (.06,-1.5), (.42,84), (.52,80), (.60,82)); b = pas(t, (0,0), (.16,0), (.22,-1.5), (.62,84), (.72,80), (.80,82)); 
    for i, (v, d) in enumerate(VANT): tourner(v, z=d*(a if i % 2 == 0 else b))
    for g, s in GRILLES: tourner(g, z=s*pas(t, (0,0), (.3,0), (.8,88), (.9,84), (1,86)))
    tourner(A, x=.12*rebond(t,.45,1,5,7), y=.35*rebond(t,.42,1,4,6)); yeux(pas(t, (0,8), (.3,24), (.7,2), (1,4)), pas(t, (0,3), (.3,14), (.7,0), (1,1)), pas(t, (0,0), (.08,0), (.2,11), (1,11)), pas(t, (0,0), (.2,-5), (.7,-5), (1,-2)), pas(t, (0,0), (.3,-2), (.8,2), (1,1.5))); cheminer( x=-pas(t, (0,1.5), (.4,5), (.8,1), (1,1.5))); plier(1.5*bosse(t,.45,.12))
def pont(t):
    a = pas(t, (0,1), (.05,-2), (.30,82), (.345,78.5), (.385,80), (.60,80), (.64,82), (.86,-3), (.90,2), (.95,.4), (1,1)); cheminer( x=-a); v = pas(t, (0,2), (.12,2), (.30,38), (.62,38), (.74,-6), (.88,0), (1,2)); yeux(v, v*.8 if v > 0 else 0, 0, pas(t, (0,0), (.05,7), (.22,7), (.34,-3), (.62,-3), (.78,4), (1,0)), pas(t, (0,0), (.12,1), (.30,-4), (.62,-4), (.76,3), (1,0))); tourner(A, x=.10*onde(t,3)-.3*bosse(t,.33,.03)+.25*bosse(t,.88,.03), y=.15*onde(t,2)); tourner(B, x=-.08*onde(t,3,.2), y=.12*onde(t,2,-.1)); plier(-2*bosse(t,.45,.15))
def pince(t):
    d = pas(t, (0,0), (.04,1.2), (.24,-33), (.28,-32), (.70,-32), (.75,-33), (.94,1), (1,0)); s = pas(t, (0,0), (.28,0), (.42,1), (.62,1), (.70,0), (1,0)); placer(PIN, dz=d); placer(MORS, dz=1.05*s); tourner(LEV, x=pas(t, (0,0), (.22,-22), (.28,-20), (.42,24), (.46,22), (.62,22), (.72,-10), (.95,1), (1,0))); tourner(A, x=.5*bosse(t,.46,.035)-.25*bosse(t,.53,.035)-.2*bosse(t,.70,.04)); tourner(B, x=.45*bosse(t,.49,.035)-.2*bosse(t,.56,.04)); yeux(6+20*bosse(t,.40,.06)-8*bosse(t,.5,.05), 4+8*bosse(t,.40,.06), 0, pas(t, (0,0), (.10,-8), (.36,-8), (.52,2), (1,0)), pas(t, (0,0), (.28,-1), (.42,-4), (.52,2.5), (1,0))); cheminer( x=-(1+6*bosse(t,.49,.04)-2*bosse(t,.56,.04))); tourner(CLO, x=6*rebond(t,.45,1,10,9)*(t < .97)); plier(-2*bosse(t,.47,.05))
def courbe(t):
    c = pas(t, (0,0), (.22,12), (.36,12), (.62,-12), (.76,-12), (1,0)); k = pas(t, (0,0), (.10,0), (.32,12), (.46,12), (.72,-12), (.84,-12), (1,0)); tourner(CHA, z=-c); tourner(CHB, z=k); tourner(GA, z=-.22*c); tourner(GB, z=.22*k); tourner(A, y=.07*c+.08*onde(t,6), x=.06*onde(t,7)); tourner(B, y=-.07*k+.08*onde(t,6,.3)); yeux(4+2*onde(t,3), 1, pas(t, (0,0), (.12,-11), (.30,-11), (.50,11), (.70,11), (.92,0), (1,0)), 0, 1.5); cheminer( x=-2, y=.25*c); plier()
cycle('repos', 5, repos); cycle('marche', 2.5, marche, avance=1.); cycle('parle', 3.2, parle); cycle('ouvre', 1.8, ouvre, boucle=False); cycle('pont', 5, pont); cycle('pince', 5, pince); cycle('courbe', 7, courbe)
if os.environ.get('COMPTE'):
    import collections; dg = bpy.context.evaluated_depsgraph_get(); c = collections.Counter(); q = collections.Counter()
    for o in bpy.context.scene.objects:
        if o.type in ('MESH','CURVE','FONT') and o.get('col') != 2: m_ = o.evaluated_get(dg).to_mesh(); k = o.name.split('.')[0]; c[k] += sum(len(p.vertices)-2 for p in m_.polygons); q[k] += 1
    print(sum(c.values()), [(k, v, q[k]) for k, v in c.most_common(45)])
if os.environ.get('COMPTE'):
    import controle; exec(compile(open(controle.__file__).read().replace('r[:7]', 'r[:90]'), controle.__file__, 'exec'), controle.__dict__)
exporter(dict(titre='Tramway à soufflet Grince-Tôt', espece='rouleur', metier='transport de voyageurs, ligne 4', resume='Deux caisses de lignes différentes, pincées par un accordéon de toile ; une lampe grosse comme une marmite, une cheminée qui se couche sous les ponts.', fiche='docs/bestiaire/rouleurs/tramways.md', vitesse_nominale=4, places=40, tete_de_rail_cm=2.5, voie_mm=1200), taille=(220, 1400, 360), tolerer=('Texte', 'Graduation'))   # marques peintes et gravées : tenues par la surface qui les porte
