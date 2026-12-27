# Poste de recharge de Mathurine. Façade 160 cm ; façade dans le plan y = 0, le corps va vers +Y, le client se gare à reculons côté -Y.
# Parti : une borne de fonte étroite coiffée d'une roue hérissée de fourreaux (le tambour de clés d'une Vannière, vidé), un oeil au moyeu de cette roue.
# Gauche fermée et bavarde (guichet, main gauche, pavillon), centre à barreaux (noria de 12 caisses), droite en cage ouverte (bras-lance replié en mante).
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import random; rnd = random.Random(62)
demarrer('poste_mathurine', 'structure', tol=.075)
BL, FN, FO, LA, LM = 'peinture_bleue', 'fer_noir', 'fonte', 'laiton', 'laiton_mat'

# ---------------------------------------------------------------- outils locaux
# Le poste porte 1 700 pièces pour 110 000 triangles : en mode jeu, les petites pièces perdent les chanfreins qu'on ne voit pas à 50 cm.
import base as B_, meca as M_
JEU = R['mode'] == 'jeu'; EC = 1.9 if JEU else 1.; ORD = []; COLLES = []
def fin(t):                                   # finesse des cercles, zone par zone
    R['tol'] = t*EC*(1 if JEU else .12)
_lies, _arr, _barre, _plaque, _boite = B_.lies, B_.arrondir, B_.barre, B_.plaque, B_.boite
def lies(o, mat=None): ORD.append(o); return _lies(o, mat)
B_.lies = lies
if JEU:
    def arrondir(pts, b=.05, s=None, ferme=False):
        """profil : ne casse que les arêtes saillantes ; un creux reste vif"""
        if ferme or b > .6: return _arr(pts, b, s or (1 if b < 1 else 2), ferme)
        so = sum((p[0]+q[0])*(q[1]-p[1]) for p, q in zip(pts, pts[1:])); so = 1 if so >= 0 else -1; out = [pts[0]]
        for a, c, d in zip(pts, pts[1:], pts[2:]):
            u = np.subtract(a, c); w = np.subtract(d, c); lu, lw = np.linalg.norm(u), np.linalg.norm(w)
            if lu < 1e-9 or lw < 1e-9: continue
            cr = (-u[0]*w[1]+u[1]*w[0])*so/lu/lw; k = min(b, lu*.45, lw*.45)
            if cr > .5 and k > .07: out += [tuple(c+u/lu*k), tuple(c+w/lw*k)]
            else: out.append(tuple(c))
        return out+[pts[-1]]
    def barre(nom, a, b, r, mat, bv=.04, n=None):
        a, b = V3(a), V3(b); L = (b-a).length; n = min(n or 99, seg(r)); c = min(bv, r*.3); o = tour(nom, [(0, 0), (r, 0), (r, L), (0, L)] if r < 1.4 else [(0, 0), (r-c*2, 0), (r, c*2), (r, L-c*2), (r-c*2, L), (0, L)], repere(a, b-a), mat, n); o['lisse'] = 64.; return o
    def plaque(nom, contours, ep, Mx, mat, biseau=.05): return _plaque(nom, contours, ep, Mx, mat, 0. if biseau < .1 or sum(map(len, contours)) > 44 else biseau)
    def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
        if biseau > .1 and max(dims) > 3.4 and not sans: return _boite(nom, centre, dims, mat, biseau, Mx, sans)
        h = np.array(dims, float)/2; V = [(x*h[0], y*h[1], z*h[2]) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; Fc = {'-x': (0, 1, 3, 2), '+x': (4, 6, 7, 5), '-y': (0, 4, 5, 1), '+y': (2, 3, 7, 6), '-z': (0, 2, 6, 4), '+z': (1, 5, 7, 3)}
        o = maillage(nom, V, [q for k, q in Fc.items() if k not in sans], mat); C = Matrix.Translation(V3(centre)); o.matrix_world = Mx@C if Mx is not None else C; return o
    def rivets(P, N, r, mat='bronze', h=.6, nom='Rivets'):
        a = np.arange(6)*math.pi/3; B = np.array([(r*1.02*math.cos(t), r*1.02*math.sin(t), -r*.3) for t in a]+[(r*.72*math.cos(t), r*.72*math.sin(t), r*.45) for t in a]+[(0, 0, r*.62)]); Fq = [[i, (i+1) % 6, 6+(i+1) % 6, 6+i] for i in range(6)]+[[6+i, 6+(i+1) % 6, 12] for i in range(6)]; VV, FF = [], []
        for p, d in zip(P, N): Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); FF += [[k+13*len(VV) for k in q] for q in Fq]; VV.append(B@Q.T+np.array(p))
        return maillage(nom, np.concatenate(VV), FF, mat, lisse=80.)
    def rivets_ligne(a, b, n, pas, r, mat='bronze'): a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [n]*k, r, mat)
    def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
        F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); w = rondelle and r >= .38; h = r*.25 if w else -r*.25
        if w: tour('Rondelle', [(r*1.55, -r*.15), (r*1.45, r*.28), (0, r*.28)], F, 'fer_noir', 8)
        if tete == 'carree': tour('Vis', [(r*1.25, h), (r*1.2, r*1.05), (0, r*1.25)], F, mat, 4)
        else:
            n_ = len(ORD); tour('Vis', [(r*1.15, h), (r*.95, r*.7), (0, r*.9)], F, mat, 6); None
            if r >= .3: maillage('Fente', [(-r*.9, -r*.13, r*.93), (r*.9, -r*.13, r*.93), (r*.9, r*.13, r*.93), (-r*.9, r*.13, r*.93)], [(0, 1, 2, 3)], 'trou').matrix_world = F; COLLES.append(ORD[n_:])
    def graisseur(p, n, r=.45): tour('Graisseur', [(r*.5, -.2-r*.3), (r*.5, r*.6), (r, r*.7), (r*1.05, r*2.3), (0, r*2.8)], repere(p, n), 'laiton', 6)
    def _dents(m, z, trou=0., bras=0, moyeu=0., jante=0., **k):
        """denture droite à quatre points par dent, assez fine pour un module de 4 mm"""
        rp = m*z/2; ra = rp+m; rr = rp-1.16*m; g = math.pi/z; L = [[(rr*math.cos(c+q), rr*math.sin(c+q)) if h == 0 else (ra*math.cos(c+q), ra*math.sin(c+q)) for i in range(z) for c in [2*g*i] for h, q in ((0, -g*.68), (1, -g*.27), (1, g*.27), (0, g*.68))]]
        if trou: L.append(cercle(0, 0, trou*(.5 if m < .2 else 1), 10))
        if bras:
            ro = jante or rr-2.2*m; ri = moyeu or max(trou*2.4, rp*.2); w = .07*rp+.25*m
            for i in range(bras): a0 = 2*np.pi*i/bras; a1 = a0+2*np.pi/bras; L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 5)]+[(ri*math.cos(a), ri*math.sin(a)) for a in np.linspace(a1-min(w/ri, .9*np.pi/bras), a0+min(w/ri, .9*np.pi/bras), 2)])
        return L
    M_._developpante = lambda m, z, **k: _dents(m, z, **{a: b for a, b in k.items() if a in ('trou', 'bras', 'moyeu', 'jante')})
    def ressort(p, q, rayon, r, n, mat='acier'): p, q = V3(p), V3(q); F = repere(p, q-p); L = (q-p).length; return tuyau('Ressort', [F@V3((rayon*math.cos(t), rayon*math.sin(t), L*t/(2*np.pi*n))) for t in np.linspace(0, 2*np.pi*n, int(n*7))], r, mat, lisse=False, n=3)
    for k_ in ('arrondir', 'barre', 'plaque', 'boite', 'rivets', 'rivets_ligne', 'vis', 'graisseur', 'ressort'): setattr(M_, k_, globals()[k_]); setattr(B_, k_, globals()[k_])
class colle:
    """with colle(): peinture, gravure et émail ne font qu'une pièce avec ce qui les porte (la première créée dans le bloc)"""
    def __enter__(s): s.n = len(ORD)
    def __exit__(s, *a): COLLES.append(ORD[s.n:])
_cadran, _ampoule = cadran, lampe_ampoule
def cadran(Mx, r, *a, **k):
    with colle(): tour('Fond_cadran', [(0, 0), (r*1.06, 0), (r*1.06, r*.1)], Mx, LM, 16); _cadran(Mx, r, *a, **k)
def lampe_ampoule(*a, **k):
    with colle(): _ampoule(*a, **k)
def souder():
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); pris_d = set(); mort = []
    for g in COLLES:
        g = [o for o in g if o.name not in pris_d]; g = [o for o in g if os_de(o) == os_de(g[0])] if g else g
        if len(g) < 2: continue
        inv = g[0].matrix_world.inverted(); V, Fc, mi, mats, uv = [], [], [], [], []
        for o in g:
            pris_d.add(o.name); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); T = inv@o.matrix_world; n = len(V); V += [tuple(T@v.co) for v in me.vertices]; m = o.data.materials[0]; mats.append(m) if m not in mats else None; fl_ = T.determinant() < 0; u = me.uv_layers.get('UV')
            for p in me.polygons:
                L = list(p.loop_indices); L = L[::-1] if fl_ else L; Fc.append([me.loops[i].vertex_index+n for i in L]); mi.append(mats.index(m)); 
                if u: uv += [tuple(u.data[i].uv) for i in L]
                else: k = max(range(3), key=lambda c: abs((T.to_3x3()@p.normal)[c])); q = [c for c in range(3) if c != k]; uv += [(V[i][q[0]]*.01, V[i][q[1]]*.01) for i in Fc[-1]]
            bpy.data.meshes.remove(me)
        a = g[0]; me = bpy.data.meshes.new(a.name); me.from_pydata(V, [], Fc); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index', mi); me.shade_smooth()
        me.uv_layers.new(name='UV').data.foreach_set('uv', np.array(uv, 'f4').ravel())
        o = bpy.data.objects.new(a.name+'_', me); bpy.context.scene.collection.objects.link(o); o['lisse'] = a.get('lisse', 50.); o.parent = a.parent; o.matrix_parent_inverse = a.matrix_parent_inverse.copy(); o.matrix_basis = a.matrix_basis.copy(); mort += g
    for o in mort: bpy.data.objects.remove(o)
def face(y, x=0, z=0): return base3((x, y, z), UX, -UY)              # x local = X, y local = Z, normale vers la rue
def flanc(x, s, y=0, z=0): return base3((x, y, z), UY*s, UX*s)       # normale vers s*X, y local = Z
def rect(x0, x1, z0, z1): return [(x1, z1), (x0, z1), (x0, z0), (x1, z0)]
def bx(nom, x, y, z, mat, b=.3): return boite(nom, ((x[0]+x[1])/2, (y[0]+y[1])/2, (z[0]+z[1])/2), (x[1]-x[0], y[1]-y[0], z[1]-z[0]), mat, b)
def txt(s, F, h, mat='encre'):
    o = texte(s, F, h, mat, 0); o.data.resolution_u = 1; return o
def pid(p, n, lignes, w, h, mat=LM, haut=UZ, enc='encre', vs=True):
    F = base3(p, V3(haut).cross(V3(n)), n); k = len(lignes)
    with colle():
        plaque('Plaque_id', [rectangle(w, h)], .24, F, mat, .06)
        for i, (t, s) in enumerate(lignes): txt(t, F@Matrix.Translation((0, h*(.5-(i+.5)/k)*.84, .135)), s, enc)
    if vs:
        for sx in (-1, 1): vis(F@V3((sx*(w/2-.5), 0, .1)), n, .22, tete='fendue', rondelle=False)
def cadre(x0, x1, z0, z1, w, y, mat=LA, ep=1., pas=5., r=.42, riv='bronze'):
    plaque('Cadre', [rect(x0-w, x1+w, z0-w, z1+w), rect(x0, x1, z0, z1)], ep, face(y), mat, .15); P = []
    if pas:
        for a, b in (((x0-w/2, z0-w/2), (x1+w/2, z0-w/2)), ((x1+w/2, z0-w/2), (x1+w/2, z1+w/2)), ((x1+w/2, z1+w/2), (x0-w/2, z1+w/2)), ((x0-w/2, z1+w/2), (x0-w/2, z0-w/2))):
            n = max(1, round(math.hypot(b[0]-a[0], b[1]-a[1])/pas)); P += [(a[0]+(b[0]-a[0])*i/n, y-ep/2-.02, a[1]+(b[1]-a[1])*i/n) for i in range(n)]
        rivets(P, [-UY]*len(P), r, riv)
def rl(a, b, n, pas=5., r=.42, mat='bronze'): return rivets_ligne(a, b, n, pas, r, mat)
def pose_monde(p, de0, de1, q): p.matrix_local = Matrix.Translation(V3(de1))@q.to_matrix().to_4x4()@Matrix.Translation(-V3(de0))@Matrix([list(r) for r in p['repos']])     # pivots sans parent
def seg_monde(p, a0, b0, a1, b1): pose_monde(p, a0, a1, (V3(b0)-V3(a0)).rotation_difference(V3(b1)-V3(a1)))

# ================================================================ 1. SOCLE, BÂTI
fin(.09)
for s in (-1, 1):
    X = (-80, -34) if s < 0 else (32, 80)
    bx('Socle_brique', X, (-2, 71), (0, 17.6), 'brique', .4); bx('Appui_fonte', (X[0]-0, X[1]+0), (-5, 71), (17.4, 20.4), FO, .6)
    for y in (2, 66): x = -76 if s < 0 else 76; barre('Tirant', (x, y, 19), (x, y, 26), 1.2, 'acier'); vis((x, y, 20.3), UZ, 1.9, 'acier')
bx('Seuil', (-34.2, 32.2), (-3, 1), (0, 21), FO, .5); bx('Fond_de_fosse', (-34.2, 32.2), (1, 71), (0, 5), FO, .3)
rl((-31, -3, 18.4), (29, -3, 18.4), -UY, 6)
bx('Tole_de_fond', (-79.5, 79.5), (69.6, 70.8), (20, 188), 'tole', .2)
for x in (-79, -34, 34, 79): bx('Montant_arriere', (x-1.5, x+1.5), (66.5, 70), (20, 187), FO, .3)
for z in (62, 104, 146): bx('Lisse_interieure', (34, 79), (67.6, 70), (z-1.6, z+1.6), FO, .3); rl((37, 67.6, z), (76, 67.6, z), -UY, 7, .6); bx('Lisse_arriere', (-79, 79), (70.6, 72), (z-2, z+2), FO, .3)
# --- caisson gauche, fermé
FL = -4.   # plan de façade du caisson gauche
plaque('Facade_gauche', [rect(-80, -34, 20, 186), rect(-76.5, -38.5, 113.5, 150.5), rect(-71, -45, 25.5, 44.5), rect(-65.5, -46.5, 101, 107)], 1.6, face(FL+.8), BL, .2)
bx('Flanc_gauche', (-80, -78.4), (-3.3, 70), (20, 186), BL, .2); bx('Joue_interieure', (-35.6, -34), (-3.3, 70), (20, 186), BL, .2)
for y in (17, 52):                          # nervures de fonte et porte du flanc, vue par la file
    bx('Nervure', (-81.4, -79.8), (y-1.6, y+1.6), (21, 185), FO, .5)
for z in (24, 110, 182): bx('Traverse_flanc', (-81.2, -79.8), (-2, 69), (z-1.8, z+1.8), FO, .5); rl((-81.2, 0, z), (-81.2, 67, z), -UX, 6)
F = flanc(-80.2, -1); plaque('Porte_flanc', [rectangle(29, 74, 2, -34.5, 67)], 1.4, F, BL, .4)
for z in (38, 96): bx('Penture', (-82.2, -80.6), (19, 37), (z-1.4, z+1.4), FN, .3); barre('Gond', (-81.6, 18.6, z-3), (-81.6, 18.6, z+3), 1., 'acier'); vis((-82.1, 34, z), -UX, .5)
tour('Serrure', arrondir([(2.2, 0), (2.2, .8), (1.3, 1.2), (0, 1.2)], .2), repere((-80.7, 46, 67), -UX), LA); bx('Trou_de_cle', (-82, -81.85), (45.8, 46.2), (66, 68), 'trou', .02)
# --- bandeau central gauche
plaque('Bandeau_central', [rect(-34.4, -19.4, 21, 186)], 1.4, face(-.7), BL, .2); bx('Rive_noria', (-20.6, -18.8), (-1, 30), (21, 186), FO, .3)
# --- cage droite : montants, voile haut, plancher
for x in (34, 77.6): bx('Montant_cage', (x-2.4, x+2.4), (-4, 1.6), (20, 187), FO, .5)
bx('Montant_cage_arriere', (75.2, 80), (64, 70), (20, 187), FO, .5); plaque('Tole_refaite', [arrondir([(46.5, 107), (72, 106), (71.4, 139), (47, 140)], 1.5, 1, True)], .8, face(69.3), 'tole_rouillee', .1); rivets([(x, 68.9, z) for x, z in ((48, 109), (59, 108.4), (70.4, 108), (70, 123), (69.8, 137), (59, 138), (48.4, 138.4), (48.2, 124))], [-UY]*8, .6, 'acier')
bx('Tole_plancher', (33, 80), (-2, 70), (20, 21.4), 'plaque_sol', .2)
plaque('Voile_haut', [arrondir([(80, 186), (31.6, 186), (31.6, 156), (40, 156), (47, 163), (65, 163), (72, 156), (80, 156)], 2, 3, True)], 1.4, face(-3.6), BL, .2)
plaque('Voile_flanc', [arrondir([(70, 186), (-3, 186), (-3, 160), (8, 166), (58, 166), (70, 160)], 2, 3, True)], 1.4, flanc(79.4, 1), BL, .2)
for a, b in (((79, 1, 22), (79, 66, 98)), ((79, 66, 22), (79, 1, 98))): barre('Croix', a, b, 1., FN, n=8)
bx('Lisse_cage', (77.6, 80), (0, 66), (98, 101), FO, .4); tour('Noeud_croix', [(3, -.6), (3, .6), (0, .8)], repere((79.2, 33.5, 60), UX), LA)
rl((36, -4.3, 183), (77, -4.3, 183), -UY); rl((80.1, 2, 183), (80.1, 66, 183), UX, 6)
# fond calme derrière le bras : une seule tôle de zinc, pour que le bras de laiton se détache
with colle():
    bx('Fond_calme', (50.2, 77.4), (65.2, 66.4), (22, 158), 'zinc', .15); rl((52, 65.1, 25), (76, 65.1, 25), -UY, 8, .55, 'acier'); rl((52, 65.1, 155), (76, 65.1, 155), -UY, 8, .55, 'acier')
# --- corniche et linteau
cor = [(0, 0), (4.6, 0), (4.6, 1.2), (3.4, 1.8), (3.2, 3.2), (1.6, 4.4), (1.6, 5.4), (0, 5.4)]
balayage('Corniche', [(-80, 71, 185.6), (-80, FL, 185.6), (80, FL, 185.6), (80, 71, 185.6)], cor, LM)
bx('Toit_gauche', (-80, -30), (FL, 71), (186, 190.2), FO, .3); bx('Toit_droit', (30, 80), (FL, 71), (186, 190.2), FO, .3); bx('Toit_avant', (-31, 31), (FL, 11), (186, 190.2), FO, .3); bx('Toit_arriere', (-31, 31), (60, 71), (186, 190.2), FO, .3)
JX = ((-42, -10), (10, 42)); JZ = (193.5, 211.5)
lt = arrondir([(63, 189), (52, 206), (52, 217), (19, 217), (14, 213.6), (-14, 213.6), (-19, 217), (-52, 217), (-52, 206), (-63, 189)], 1.4, 2, True)
plaque('Linteau_avant', [lt]+[rect(a, b, *JZ) for a, b in JX], 2., face(-1), BL, .3); plaque('Linteau_arriere', [lt], 1.6, face(64), FO, .3)
for s in (-1, 1):
    boite('Linteau_flanc', (s*51.4, 31.8, 211.2), (1.6, 64.6, 11.6), BL, .3)
    boite('Linteau_epaule', (0, 0, 0), (64, 20.6, 1.5), BL, .3, base3((s*57., 31.5, 197.4), UY, (17*s, 0, 11.4)))
for a, b in JX: cadre(a, b, *JZ, 2.2, -2.3, LA, .9, 5.4)

# ================================================================ 2. JALOUSIES
JAL = []
for k, (a, b) in enumerate(JX):
    bx('Fond_jalousie', (a-.5, b+.5), (4.6, 5.4), (JZ[0]-.5, JZ[1]+.5), 'lueur', .05)['intensite'] = .75; bx('Caisson_jal', (a-.5, b+.5), (5.2, 9), (JZ[0]-1, JZ[1]+1), FO, .1)
    for z in (JZ[0]-.6, JZ[1]+.6): bx('Joue_jal', (a-1, b+1), (-1, 6), (z-.5, z+.5), FO, .05)
    for i in range(5):
        z = JZ[0]+1.9+i*3.55; p = pivot(f'jalousie_{k}{i}', ((a+b)/2, -.6, z)); JAL.append(p)
        with pris(p):
            Fz = Matrix.Translation((0, -.6, z))@Matrix.Rotation(math.radians(42), 4, 'X'); boite('Lame', ((a+b)/2, 0, 0), (b-a-.5, 3.7, .42), LA if not (k == 1 and i == 1) else 'tole_rouillee', .1, Fz); barre('Axe_lame', (a-.5, -.6, z), (b+.5, -.6, z), .34, 'acier', n=6)
    xt = b-3 if k == 0 else a+3; tr = pivot(f'tringle_jal_{k}', (xt, -3, 202.5)); JAL.append(tr)
    with pris(tr): barre('Tringle_jal', (xt, -1.9, JZ[0]+.6), (xt, -1.9, JZ[1]-1), .32, 'acier_poli', n=6)

# ================================================================ 3. NORIA
Rn = 7/2/math.sin(math.pi/16); Y0, ZB, ZH = 35.2, 43., 155.; Lb = ZH-ZB; La = math.pi*Rn; PER = 2*(Lb+La); PM = PER/48; XC = 16.
def boucle_(s):
    s %= PER
    if s < Lb: return V3((0, Y0-Rn, ZB+s))
    s -= Lb
    if s < La: a = s/Rn; return V3((0, Y0-Rn*math.cos(a), ZH+Rn*math.sin(a)))
    s -= La
    if s < Lb: return V3((0, Y0+Rn, ZH-s))
    a = (s-Lb)/Rn; return V3((0, Y0+Rn*math.cos(a), ZB-Rn*math.sin(a)))
S0 = 62-2*4*PM; ZC = 96.; BERC = []; LIENS = []; CAS = 4*PM
def caisse(c, num, neuve=False):
    """caisse nickel-fer 33 x 23 x 14, contacts côté rue, poignée et oreilles côté noria"""
    x, y, z = c; m = 'tole' if not neuve else FN; boite('Caisse', (x, y, z), (22.6, 32.6, 13.6), m, .35)
    for sx in (-1, 1): boite('Corniere', (x+sx*10.8, y-16, z), (1.7, 1.2, 13.9), FN, 0); boite('Oreille', (x+sx*9.6, y+17.2, z), (1.6, 2.6, 3), 'acier', .2); boite('Lame_contact', (x+sx*4, y-17, z+3.6), (1.3, 2, 3.2), 'bronze', .15)
    boite('Porcelaine', (x, y-16.4, z+3.6), (13, .7, 4.4), 'porcelaine', .2); COL_ = len(ORD); boite('Email_serie', (x, y-16.4, z-3.2), (11, .5, 3.6), 'email_blanc', .1); txt(num, face(y-16.68, x, z-3.2), 2.2); COLLES.append(ORD[COL_:])
    tuyau('Poignee', [(x-4.5, y+16, z), (x-4.5, y+18.8, z), (x+4.5, y+18.8, z), (x+4.5, y+16, z)], .55, LA, lisse=False, n=6)
with_num = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']
fin(.12); caisses = {}
for k in range(12):
    s = S0+k*CAS; q = boucle_(s); p = pivot(f'berceau_{k}', q); BERC.append((p, s))
    with pris(p):
        for sx in (-1, 1):
            F = flanc(sx*12.35, 1, q.y, q.z); plaque('Joue_berceau', [[(17, 1.6), (2.2, 2.2), (-2.2, 2.2), (-17, 1.6), (-17, -17.6), (17, -17.6)], [(14.8, -1.2), (-14.8, -1.2), (-14.8, -14.6), (14.8, -14.6)]], .5, F, FN, .08); barre('Tourillon_berceau', (sx*12, q.y, q.z), (sx*XC, q.y, q.z), 1., 'acier', n=8); boite('Rail_berceau', (sx*9, q.y, q.z-16.5), (1.6, 34, 1.4), 'acier_poli', 0)
        boite('Traverse_berceau', (0, q.y+16, q.z-17.4), (25, 1.8, 1.), FN, 0)
        with colle(): boite('Traverse_berceau', (0, q.y-16, q.z-17.4), (25, 1.8, 2.2), FN, 0); txt(with_num[k], face(q.y-16.95, -7.4, q.z-17.4), 1.7, 'email_blanc')
        D = face(q.y-16.6, 7.4, q.z-17.6); COL_ = len(ORD); tour('Minuterie', [(2.5, -.6), (2.5, .3), (0, .35)], D, 'email_blanc', 12); g = np.radians(np.linspace(0, 180, 7)); maillage('Rouge', [(2.1*math.cos(t), 2.1*math.sin(t), .38) for t in g], [list(range(7))], 'encre_rouge').matrix_world = D@Matrix.Rotation(rnd.uniform(0, 6), 4, 'Z'); COLLES.append(ORD[COL_:])
        if k not in (2, 3): caisse((0, q.y, q.z-9), f'{rnd.randint(1000, 9899)}', k in (5, 9))
cB = boucle_(S0+3*CAS); cA = boucle_(S0+2*CAS); CB = pivot('caisse_chargee', cB)
with pris(CB): caisse((0, cB.y, cB.z-9), '4471')
CX = V3((-57, 40, 62)); CC = pivot('caisse_morte', CX)          # rangée au fond du caisson gauche hors du travail
with pris(CC): caisse(tuple(CX), '0893', True)
bx('Etagere', (-79, -35), (22, 58), (53.5, 55.4), FN, .2)
def maillons(ids):
    V, Fc, V2, F2 = [], [], [], []; c = [(-1.3, 0), (-.3, -1.45), (3.5, -1.), (7.3, -1.45), (8.3, 0), (7.3, 1.45), (3.5, 1.), (-.3, 1.45)]; k = len(c)
    for i in ids:
        a, b = boucle_(S0+i*PM), boucle_(S0+(i+1)*PM); o = .75 if i % 2 else .45
        for sx in (-1, 1):
            for e in (-1, 1):
                Mx = np.array(base3(a+UX*(sx*XC+e*o), b-a, UX)); v = np.array([(x, y, z) for z in (-.13, .13) for x, y in c]); n = len(V)*2*k; V.append(v@Mx[:3,:3].T+Mx[:3,3]); Fc += [[n+j for j in range(k-1, -1, -1)], [n+k+j for j in range(k)]]+[[n+j, n+(j+1) % k, n+k+(j+1) % k, n+k+j] for j in range(k)]
            n = len(V2)*12; q = a+UX*sx*XC; V2.append(np.array([(q.x+h, q.y+1.15*math.cos(t), q.z+1.15*math.sin(t)) for h in (-1., 1.) for t in np.arange(6)*math.pi/3])); F2 += [[n+j, n+(j+1) % 6, n+6+(j+1) % 6, n+6+j] for j in range(6)]
    maillage('Chaine_noria', np.concatenate(V), Fc, FN); maillage('Rouleaux_noria', np.concatenate(V2), F2, 'acier_poli')
av_, ar_ = [], []
for i in range(48):
    s = [(S0+i*PM+d) % PER for d in (0, PM, -CAS, PM-CAS)]
    if all(x <= Lb for x in s) and max(s)-min(s) < 60: av_.append(i)
    elif all(Lb+La <= x <= 2*Lb+La for x in s): ar_.append(i)
    else:
        p = pivot(f'maillon_{i}', boucle_(S0+i*PM)); LIENS.append((p, i))
        with pris(p): maillons([i])
BAV = pivot('brin_avant', (0, Y0-Rn, 100)); BAR = pivot('brin_arriere', (0, Y0+Rn, 100))
with pris(BAV): maillons(av_)
with pris(BAR): maillons(ar_)
PIG = []
for z in (ZB, ZH):
    p = pivot('pignons_haut' if z > 99 else 'pignons_bas', (0, Y0, z), None, UX); PIG.append(p)
    with pris(p):
        for sx in (-1, 1): pignon_chaine((sx*XC, Y0, z), UX, 16, 7., .8, FO)
        barre('Arbre_noria', (-19.5, Y0, z), (31.5, Y0, z), 1.5, 'acier_poli')
    for x in (-19, 31): bx('Palier_noria', (x-1.2, x+1.2), (Y0-4, Y0+4), (z-4, z+4), 'bronze', .8)
    bx('Longeron_palier', (30, 32), (Y0-3, 69), (z-2.4, z+2.4), FO, .4)
fin(.06); tour('Boite_collecteur', arrondir([(0, 0), (7, 0), (7.6, .6), (7.6, 7), (7, 7.6), (0, 7.6)], .4), repere((21, Y0, ZH), UX), 'email_blanc')
# barreaux et trappe
for z0, z1 in ((21, 83), (112, 185)):
    for x in np.linspace(-15.4, 15.4, 7): barre('Barreau', (x, -2.2, z0), (x, -2.2, z1), .85, FN, n=8)
    bx('Traverse_barreaux', (-20, 34 if z0 > 99 else 20), (-3.4, -1), (z0-1 if z0 > 99 else z1-1, z0+1.6 if z0 > 99 else z1+1.6), FN, .3); zm = (z0+z1)/2; bx('Traverse_barreaux', (-20, 20), (-3.3, -1.2), (zm-1, zm+1), FN, .3)
bx('Rive_noria', (18.8, 20.6), (-3.2, 30), (21, 84), FO, .3); bx('Rive_noria', (18.8, 20.6), (-3.2, 2), (112, 186), FO, .3); bx('Linteau_barreaux', (-20, 34), (-3, 2), (181, 187), FO, .4)

# ================================================================ 4. TIROIR-POUSSEUR
plaque('Cadre_trappe', [rect(-19.6, 20.6, 82.5, 113.4), rect(-15.2, 15.2, 86, 107.5)], 2.2, face(-3.4), LA, .3)
rivets([(x, -4.55, z) for z in (84, 111) for x in np.linspace(-17, 18, 8)], [-UY]*16, .5)
for sx in (-1, 1):
    bx('Fourreau_glissiere', (sx*13.8-1.1, sx*13.8+1.1), (-24, -3), (86.2, 89.4), FN, .25); bx('Rail_borne', (sx*9-1, sx*9+1), (-24, -2), (86.6, 88.4), 'acier_poli', .2); tour('Galet', arrondir([(0, -.8), (1.5, -.8), (1.5, .8), (0, .8)], .2), repere((sx*15.4, -22, 88), UX), 'bronze')
bx('Traverse_glissiere', (-14.4, 14.4), (-24.2, -22.6), (84.8, 87), FN, .3); 
for sx in (-1, 1): barre('Console', (sx*13.8, -20, 86), (sx*13.8, -3.4, 72), .9, FN, n=8); bx('Patte_console', (sx*13.8-1.6, sx*13.8+1.6), (-3.8, -2.4), (68, 76), FN, .3)
FK = []
for j, z in enumerate((90.7, 93.6, 96.5)):
    p = pivot(f'glissiere_{j+1}', (0, -13, z)); FK.append(p)
    with pris(p):
        for sx in (-1, 1):
            bx('Coulisseau', (sx*13.8-.7, sx*13.8+.7), (-24, -2), (z-1.55, z+1.55), 'acier' if j % 2 else 'bronze', .15)
            if j == 2: tour('Tete_doigt', arrondir([(0, -2), (1.3, -2), (1.3, 2), (0, 2)], .2), repere((sx*13.8, -23, z), UZ), 'bronze')
DG = []
for sx in (-1, 1):
    p = pivot('doigt_d' if sx > 0 else 'doigt_g', (sx*13.8, -23, 96.5), FK[2], UZ); DG.append((p, sx))
    with pris(p): bx('Doigt', (sx*13.8-.6, sx*13.8+.6), (-23, -17.6), (95.3, 97.7), 'acier_poli', .2)
barre('Vis_tiroir', (17.4, -23, 85.6), (17.4, 8, 85.6), .8, 'acier_poli'); tour('Moteur_tiroir', arrondir([(0, 0), (2.6, 0), (2.9, .4), (2.9, 9), (2.4, 9.6), (0, 9.6)], .3), repere((17.4, -4, 78.6), UZ), LM); bx('Renvoi_tiroir', (15.6, 19.4), (-6, -2), (84, 89), FO, .4)

# ================================================================ 5. BRAS-LANCE (genouillère 42 + 42)
fin(.05)
S = V3((65, 49.1, 88)); L1 = 42.; rk = 22.; K = S+V3((0, -rk, -math.sqrt(L1*L1-rk*rk))); rw = 50.; W = V3((65, S.y-rw, K.z+math.sqrt(L1*L1-(rw-rk)**2))); LT = 16.; ZL = 118.; MB = V3((10, -30, ZL))
for x in (54, 75): barre('Colonne', (x, 60, 21), (x, 60, 172), 2., 'acier_poli', n=14); [tour('Embase', arrondir([(3.6, 0), (3.6, 2), (2.6, 3), (2, 3)], .3), repere((x, 60, z), UZ*q), FO) for z, q in ((21, 1), (172, -1))]
bx('Sommier_haut', (50, 79), (56, 70), (171.6, 176), FO, .5); barre('Vis_chariot', (64.5, 62, 22), (64.5, 62, 176), 1.2, 'acier'); k_ = int(140/1.6)
tuyau('Filet', [(64.5+1.3*math.cos(t), 62+1.3*math.sin(t), 26+t/(2*math.pi)*3.2) for t in np.linspace(0, 2*math.pi*45, 45*5)], .24, 'acier_poli', lisse=False, n=3)
tour('Moteur_chariot', arrondir([(0, 0), (4.6, 0), (4.6, 1), (4, 1.4), (4, 8.4), (4.6, 8.8), (4.6, 9.6), (3, 10), (0, 10)], .3), repere((64.5, 61, 175.6), UZ), LM)
CH = pivot('chariot', S)
with pris(CH):
    bx('Platine', (50, 79), (56, 63.6), (S.z-6, S.z+6), FO, .6)
    for x in (54, 75): tour('Coulisseau_bronze', arrondir([(2, -8.5), (3.1, -8.5), (3.1, -6.5), (2.7, -6), (2.7, 6), (3.1, 6.5), (3.1, 8.5), (2, 8.5)], .2), repere((x, 60, S.z), UZ), 'bronze')
    for z in (-7, 7): bx('Chape_tourelle', (61, 69), (45, 57), (S.z+z-1.3, S.z+z+1.3), FO, .6); vis((65, S.y, S.z+z+math.copysign(1.3, z)), UZ*math.copysign(1, z), .9)
    for x in (52, 77): vis((x, 56, S.z), -UY, .8)
    barre('Tube_telescope', (45, 61, S.z), (45, 61, S.z-32), .9, 'acier_poli'); conduite([(45, 61, S.z-1), (45, 61, S.z+5), (45, 50, S.z+5), (58, 49.1, S.z+5)], .9, 'cuivre', coude=3); bx('Bras_telescope', (44, 51), (59.8, 62.2), (S.z-2, S.z+1), FO, .3)
TO = pivot('tourelle', S, CH, UZ)
with pris(TO):
    barre('Pivot_tourelle', S-UZ*7, S+UZ*7, 2.4, 'acier'); boite('Noix', (S.x, S.y, S.z), (4.6, 7, 9), FO, .8); tourillon(S, UX, 4.6, 12.6, LM, 6)
BH = pivot('bielle_haute', S, TO, UX)
with pris(BH):
    for x in (-4.4, 4.4): longeron(S, K, UX, 6.4, 5.6, 1.4, x, LM, 2)
    barre('Tube_vapeur', S+UX*6.4, K+UX*6.4, 1., 'cuivre'); [tour('Boite_joint', arrondir([(2.7, -1.4), (2.7, 1.2), (1.9, 1.7), (1.9, 2.6), (0, 2.6)], .2), repere(c+UX*6.4, UX), 'bronze') for c in (S, K)]
    [vis(c+UX*8.2+V3((0, a, b)), UX, .4) for c in (S, K) for a, b in ((-2.2, 0), (2.2, 0))]
    d = (K-S).normalized(); tz = (S.z-62)/-d.z; c = S+d*tz; boite('Trait_de_craie', (0, 0, 0), (.12, 4., .55), 'email_blanc', .02, Matrix.Translation((S.x-4.96, c.y, 62))@Matrix.Rotation(math.radians(3), 4, 'X'))
    m = S.lerp(K, .5); bx('Entretoise', (S.x-4.4, S.x+4.4), (m.y-1.2, m.y+1.2), (m.z-1.2, m.z+1.2), FN, .3)
BB = pivot('bielle_basse', K, BH, UX)
with pris(BB):
    tourillon(K, UX, 4.2, 7.6, LM, 6); u = (W-K).normalized(); barre('Fut_bielle', K+u*3, W-u*3, 3., LM); [tour('Bague_bielle', arrondir([(2.9, -1), (3.8, -1), (3.8, 1), (2.9, 1)], .2), repere(K+u*t, u), LA) for t in (6, 21, 35)]
    n_ = u.cross(UX).normalized(); conduite([K+UX*4.6-u*0, K+UX*4.6+u*8, K+UX*3.4+u*12, W+UX*3.4-u*9, W+UX*3.6-u*0], .8, 'cuivre', coude=2)
    cq = K+u*24+n_*(-2.2 if n_.y > 0 else 2.2); ny = n_ if n_.y < 0 else -n_
    boite('Butee_genou', K+u*4.4-ny*3.4, (3.6, 2.4, 2.4), 'acier', .3); barre('Levier_rouge', K+u*4, K+u*4+ny*9, .6, 'acier'); tour('Pommeau', arrondir([(0, 0), (1.3, .2), (1.5, 1.6), (.9, 2.8), (0, 3)], .3), repere(K+u*4+ny*8.6, ny), 'peinture_rouge')
PO = pivot('poignet', W, BB, UX)
with pris(PO): tourillon(W, UX, 3.3, 6.4, LM, 6); 
LN = pivot('lance', W, PO, UY)
with pris(LN):
    F = repere(W, UZ)
    tour('Corps_lance', arrondir([(0, -9), (1.5, -9), (1.8, -8.6), (1.8, -3), (2.6, -2.4), (2.6, 2), (1.7, 3), (1.7, 5), (3.3, 5.4), (3.3, 6.2), (1.9, 6.6), (1.9, 8), (0, 8)], .2), F, LA)
    for i in range(3): a = i*2.094+.5; ressort(F@V3((2.6*math.cos(a), 2.6*math.sin(a), 6)), F@V3((2.6*math.cos(a), 2.6*math.sin(a), 10)), .62, .17, 5)
    tour('Cone_lance', arrondir([(1.2, 7), (1.2, 13), (2, 13.4), (1.35, LT-.2), (.8, LT), (.5, LT-1), (0, LT-1)], .1), F, LA); tour('Joint_cuivre', [(1.25, LT-.9), (1.6, LT-.7), (1.35, LT-.2)], F, 'cuivre')
    cadran(base3(W+V3((0, -3.2, -6)), UX, -UY), 3.1, 20, 16.5, 4, 20, animer=(.02, 5)); barre('Prise_cadran', W+V3((0, -1, -6)), W+V3((0, -3.3, -6)), .7, LA)
    robinet(W+V3((-2.7, 0, -5)), UZ, V3((-1, .1, .1)), .7); conduite([W+V3((-2.7, 0, -6)), W+V3((-2.7, 0, -8.4)), W+V3((-2.7, -2, -8.8)), W+V3((-2.7, -4.6, -9.8))], .6, 'cuivre', coude=1.); vapeur(W+V3((-2.7, -5, -10)), (0, -.8, -.4), .35, .05, 1.1, rythme=.16)
    vapeur(W+V3((0, 0, LT)), (0, 0, 1), .12, .03, .5, rythme=.1); ancre('prise', W+V3((0, 0, LT)), UZ, UY, sorte_prise='lance')
BG = pivot('bague_lance', W, LN, UZ)
with pris(BG):
    tour('Bague_baionnette', arrondir([(1.3, 9.8), (3.5, 9.8), (3.7, 10.2), (3.7, 10.8), (3.1, 11), (3.1, 14.2), (2.8, 14.6), (2.2, 14.6)], .15), F, 'acier'); tour('Molette', [(3.7, 10.1), (4., 10.3), (4., 11.6), (3.7, 11.8), (3., 11.8)], F, LA, mod=lambda a, k: .18*np.sign(np.sin(a*12)))
    for a in (0, math.pi): boite('Poignee_bague', F@V3((4.4*math.cos(a), 4.4*math.sin(a), 11)), (2.4, 1.2, 1.2), 'acier_poli', .2); boite('Rainure_J', F@V3((3.05*math.cos(a+.9), 3.05*math.sin(a+.9), 13.2)), (.5, .5, 2.4), 'trou', .05)
bx('Berceau_lance', (62.4, 67.6), (-4, 4), (97.6, 99.6), FO, .3) if 0 else None
AZ1 = math.degrees(math.atan2(S.x-MB.x, S.y-(MB.y+LT))); ph0 = math.degrees(math.atan2(K.z-S.z, rk)); pb0 = math.degrees(math.atan2(W.z-K.z, rw-rk))
def bras_lance(zs=0., az=0., r=rw, dz=W.z-S.z, el=90., yaw=0., bague=0.):
    """zs : montée du chariot ; az : tourelle ; r, dz : poignet dans le plan du bras ; el : site de la lance ; genou toujours dessous"""
    D = min(math.hypot(r, dz), 2*L1-1e-3); r *= D/max(math.hypot(r, dz), 1e-6) if math.hypot(r, dz) > D else 1; b = math.degrees(math.atan2(dz, r)); g = math.degrees(math.acos(D/2/L1)); h = b-g; l = b+g
    placer(CH, dz=zs); tourner(TO, z=-az); dh = -(h-ph0); tourner(BH, z=dh); tourner(BB, z=-(l-pb0)-dh); tourner(PO, z=-(el-90)+(l-pb0)); tourner(LN, z=yaw); tourner(BG, z=bague)
# alimentation : Veine et tampon montent du trottoir, inverseur, pointeau, tube coulissant à presse-étoupe
fin(.07)
bx('Embase_vannes', (38, 60), (50, 69), (21, 24), FO, .4); tour('Tube_fixe', arrondir([(1.7, 24), (1.7, 58), (2.4, 58.4), (2.4, 61), (1.6, 61.6), (.95, 61.6)], .2), repere((45, 61, 0), UZ), 'cuivre'); couronne_vis(repere((45, 61, 61), UZ), 1.95, 4, .28, 0)
for (x, y, m, z) in ((40, 20, 'cuivre', 40), (52, 20, 'laine_laitier', 34)): conduite([(x, y, 20), (x, y, z), (x, 61, z)] if x < 45 else [(x, y, 20), (x, y, z), (x, 61, z)], 1.5 if x < 45 else 2.3, m, coude=5); bride((x, y, 23), UZ, 1.7, FO, 6)
conduite([(40, 61, 40), (45, 61, 40)], 1.5, 'cuivre'); conduite([(52, 61, 34), (45, 61, 34)], 1.5, 'cuivre'); robinet((40, 38, 40), UY, V3((-.5, -.2, 1)), 1.4); robinet((52, 38, 34), UY, V3((.3, -.3, 1)), 1.4)
VP = pivot('volant_pointeau', (47, 14, 47), None, V3((0, -1, .35)))
boite('Corps_inverseur', (46, 20, 44), (15, 9, 8), 'bronze', .8); [vis((46+a, 15.5, 44+b), -UY, .5) for a in (-6, 6) for b in (-3, 3)]; barre('Pied_inverseur', (46, 21, 21), (46, 21, 41), 1.6, FO)
with pris(VP): volant((47, 12, 47.7), (0, -1, .35), 4.4, LA, 4, 5)
plaque_id((46, 15.3, 41.6), -UY, [], 1, 1) if 0 else None

# ================================================================ 6. CORNES, TRINGLES, DALLE
fin(.06); CO = []
for s in (-1, 1):
    xr = -31.6 if s < 0 else 34; yr = -1.4 if s < 0 else -4; n = 26; z0 = 96; pas = 3.; c = [(1.9, z0+n*pas), (-1.9, z0+n*pas), (-1.9, z0)]+[q for i in range(n) for q in ((1.2, z0+i*pas), (1.9, z0+i*pas+.6), (1.9, z0+i*pas+2.4))]
    plaque('Coulisse_crans', [c], 1.4, face(yr-.6, xr)if s > 0 else face(yr-.6, xr)@Matrix.Rotation(math.pi, 4, 'Y')@Matrix.Translation((0, 0, 0)), 'acier', .1)
    p = pivot('corne_d' if s > 0 else 'corne_g', (xr, yr-2, 150)); CO.append((p, s))
    with pris(p):
        boite('Coulant', (xr, yr-1.6, 150), (6.4, 3.6, 12), FO, .6); barre('Vis_blocage', (xr+s*2.5, yr-1.6, 153), (xr+s*6.4, yr-1.6, 153), .6, 'acier'); tour('Bouton', arrondir([(0, 0), (1.3, 0), (1.3, 1.2), (0, 1.4)], .2), repere((xr+s*6.2, yr-1.6, 153), UX*s), LA)
        x1 = s*27; q = [(xr, yr-2, 150), (xr+s*3.4, -13, 151), (xr+s*3, -25, 151.5), (s*31, -36, 150), (s*27, -42, 148)]; tuyau('Corne', q, 2.6, LM, rayons=[1.25, 1.15, 1.05, .9, .7]); tour('Boule', arrondir([(0, -1.6), (1.2, -1.2), (1.7, 0), (1.2, 1.2), (0, 1.6)], .3), repere(q[-1], UY), LA)
        G = Matrix.Translation((s*29.6, -27, 150)); boite('Dos_patin', (s*1.6, 0, 0), (1.6, 17.5, 17.5), LA, .5, G); [barre('Tige_patin', G@V3((s*1.6, y, 0)), G@V3((s*5.6, y, .8)), .8, 'acier') for y in (-3.5, 3.5)]
        P, N, T = surface(lambda u, v: np.stack([-s*(1.9*np.sin(np.pi*v)*np.maximum(.35, 1)+.0)*np.ones_like(u)-s*0+s*1.2*(1-v)*0, 7.6*np.cos(2*np.pi*u)*np.sqrt(np.clip(1-(v*0), 0, 1))*np.minimum(1, 1), 7.6*np.sin(2*np.pi*u)], 1), 40, 24) if 0 else (None,)*3
        for i, (h, w_) in enumerate(((0, 13.6), (1.3, 12.6), (2.3, 9.6))): boite('Mailles', (-s*(h*.75), 0, 0), (2.4, w_, w_+.6), 'mailles', .9, G)
        rivets([G@V3((s*-.2, y, z)) for y in (-6.9, 6.9) for z in (-6, 0, 6)], [V3((-s, 0, 0))]*6, .5)
    tx = -20.3 if s < 0 else 37.6; barre('Tringle_corne', (tx, -3.4 if s < 0 else -5.2, 8), (tx, -3.4 if s < 0 else -5.2, 146), .75, 'acier_poli', n=8)
    for z in (30, 68, 124): boite('Guide_tringle', (tx, -2.2 if s < 0 else -4.4, z), (3, 3.4, 2.4), 'bronze', .3)
    boite('Doigt_tringle', ((tx+xr)/2, yr-2.4, 145.6), (abs(tx-xr)+2.6, 2, 2), 'acier', .3); bx('Levier_dalle', (tx-1.2, tx+1.2), (-20, -2), (6.4, 9), FN, .3)
bx('Traverse_levier', (-27, 39), (-6.6, -4), (6, 8.4), FN, .3)
DA = pivot('dalle', (0, -15, 3), None, UX); YD = (-85, -15)
with pris(DA):
    H_ = [rect(-26, -10, -78, -30), rect(10, 26, -78, -30)]; plaque('Dalle', [rect(-40, 40, *YD)]+H_, 1.2, Matrix.Translation((0, 0, 3.4)), 'plaque_sol', .25)
    for s in (-1, 1):
        x = s*18; V = [(x-8.2, 3.7), (x, 1.2), (x+8.2, 3.7), (x+8.2, 2.6), (x, .4), (x-8.2, 2.6)]; maillage('Rainure_V', [(a, y, z) for y in (-78.2, -29.8) for a, z in V], [[0, 1, 7, 6], [1, 2, 8, 7], [4, 5, 11, 10], [3, 4, 10, 9]], 'bronze'); bx('Butee_talon', (x-8, x+8), (-30.4, -28), (2.6, 6), 'bronze', .4)
        for y in (-72, -60, -48, -36): bx('Strie', (x-8, x-.4), (y-.5, y+.5), (2.2, 3.4), 'bronze', .1) if 0 else None
    for y in (-81, -22): rl((-37, y, 4), (37, y, 4), UZ, 9, .7, 'acier')
    for x in (-26, 0, 26): bx('Charnon', (x-4, x+4), (-17, -10.5), (2.9, 4.6), FN, .3)
    for x in (-40, 40): bx('Rive_dalle', (x-1, x+1), YD, (.8, 4.2), FN, .3)
    bx('Rive_dalle', (-41, 41), (-86, -84), (.8, 4.2), FN, .3); [bx('Raidisseur', (x-1, x+1), (-84, -16), (.7, 3), FN, .1) for x in (-32, 0, 32)]
for x in (-43, 43): bx('Cadre_sol', (x-1.6, x+1.6), (-90, -1.4), (0, 3.2), FO, .4)
bx('Cadre_sol', (-44.6, 44.6), (-90, -87), (0, 3.2), FO, .4); bx('Axe_dalle', (-44, 44), (-14.4, -9), (0, 4), FO, .5); [vis((x, -11.5, 4), UZ, 1.) for x in (-39, -13, 13, 39)]; bx('Gorge', (-42, 42), (-88, -10), (0, .5), 'trou', .05)

# ================================================================ 7. TAMBOUR DE CLÉS
fin(.07); CT = V3((0, 35, 240)); YF, YR = 14., 56.; RT = 35.
TB = pivot('tambour', CT, None, -UY)                       # l'axe Z local regarde la rue
def rad(a): return V3((math.sin(a), 0, math.cos(a)))         # a = 0 en haut, sens horaire vu de la rue
occ = {0: 'III-0417', 4: 'IV-2206', 8: 'II-0931', 13: 'V-1178', 17: 'III-0764', 21: 'VI-0052', 26: 'IV-3390', 32: 'V-2047', 37: 'III-1620', 41: 'II-0338', 45: 'VI-1904', 50: 'IV-0711', 54: 'V-0466', 58: 'III-2815', 61: 'VI-3127', 29: 'IV-1553', 11: 'V-3002', 35: 'II-1249'}
pris_ = sorted(occ); assert len(occ) == 18
with pris(TB):
    for y, s in ((YF, 1), (YR, -1)):
        F = face(y, 0, CT.z) if s > 0 else face(y, 0, CT.z); L = [cercle(0, 0, RT)]; 
        for i in range(6): a0 = i*math.pi/3+.12; L.append([(29.5*math.cos(a), 29.5*math.sin(a)) for a in np.linspace(a0, a0+.8, 7)]+[(21*math.cos(a), 21*math.sin(a)) for a in np.linspace(a0+.76, a0+.04, 5)])
        plaque('Flasque', L, 1.2, F, 'acier', .2); tour('Cornier', arrondir([(RT-2.6, -.4), (RT+.8, -.4), (RT+.8, 2.4), (RT-.2, 2.4), (RT-.2, .5), (RT-2.6, .5)], .15), repere((0, y-s*.0, CT.z), UY*s), FN)
        rivets([V3((0, y-s*.65, CT.z))+rad(a)*(RT-1.6) for a in np.arange(24)*math.pi/12+.06], [UY*-s]*24, .55)
    tour('Virole', [(RT-1.4, YF), (RT-.6, YF), (RT-.6, YR), (RT-1.4, YR)], Matrix.Translation((0, 0, CT.z))@Matrix.Rotation(-math.pi/2, 4, 'X'), LM)
    tour('Cercle_milieu', arrondir([(RT-1, -1.6), (RT+.6, -1.6), (RT+.6, 1.6), (RT-1, 1.6)], .3), repere((0, 35, CT.z), UY), FN)
    barre('Arbre_tambour', (0, 5, CT.z), (0, 65, CT.z), 2.4, 'acier_poli'); tour('Moyeu_tambour', arrondir([(0, -21), (6, -21), (6.6, -20), (6.6, -18), (4, -16), (4, 16), (6.6, 18), (6.6, 20), (6, 21), (0, 21)], .4), repere((0, 35, CT.z), UY), FO)
    for i in range(64):
        rg = i % 2; k = i//2; a = (k+rg*.5)*2*math.pi/32; y = 24.5+rg*21; j = i; d = rad(a); lg = 9.+rnd.choice((0, 1.5, 3., 4.5)); lib = j in occ; ouvert = i == 30
        if lib: lg = 10.5
        F = repere(V3((0, y, CT.z))+d*(RT-1), d); m = 'bronze' if not (i % 7 == 3) else ('cuivre' if i % 2 else FN); vide = lib or ouvert
        with colle():
            tour('Fourreau', [(1.75, -.9), (2.9, 1.2), (2.9, 1.9), (1.75, 2.3), (1.75, lg-1.4), (2.3, lg-1.1), (2.3, lg)]+([(1.45, lg), (1.45, lg-5), (0, lg-5)] if vide else [(1.5, lg)]), F, m, 8 if not ouvert else 12)
            if not vide: tour('Plomb', [(1.55, lg-.02), (.9, lg+.6), (0, lg+.7)], F, 'zinc', 7)
            if lib:
                c = V3((0, y, CT.z))+d*(RT+lg+3.); boite('Tige_plaque', (0, 0, 0), (1.4, .4, 7), LA, .08, Matrix.Translation(V3((0, y, CT.z))+d*(RT+lg-2.4))@Matrix.Rotation(a, 4, 'Y')); Fp = base3(c-UY*.2, rad(a+math.pi/2), -UY)
                plaque('Plaque_inscrit', [arrondir(rectangle(11, 4.4), .7, 1, True)], .3, Fp, 'email_blanc' if j not in (13, 45) else 'encre', .06); txt(occ[j], Fp@Matrix.Translation((0, 0, .17)), 2.5, 'encre' if j not in (13, 45) else 'email_blanc')
            elif i % 5 == 1 and rg == 0: txt(str(rnd.randint(11, 98)), base3(V3((0, y, CT.z))+d*(RT+4)-UY*1.8, rad(a+math.pi/2), -UY), 1.6, 'email_blanc')
    F = face(11.6, 0, CT.z); roue('Couronne_tambour', .4, 96, 2., F, LA, bras=6, trou=2.4, moyeu=6.4, jante=14.4); [barre('Colonnette', V3((0, 12, CT.z))+rad(i*math.pi/3+.5)*16, V3((0, 14, CT.z))+rad(i*math.pi/3+.5)*16, .9, LM) for i in range(6)]
# pignon de 12 et réducteur du tambour
F = face(11.6, 0, CT.z); ang = math.radians(-38); FP, php = engrener(F, .4, 96, 12, ang, 0); cp = FP.translation.copy()
PT = pivot('pignon_tambour', cp, None, -UY)
with pris(PT): roue('Pignon_tambour', .4, 12, 2.6, FP@Matrix.Rotation(php, 4, 'Z'), 'acier', trou=.9); barre('Arbre_pignon', cp+UY*1.5, cp-UY*11.5, 1., 'acier_poli'); F2 = FP@Matrix.Translation((0, 0, 5)); roue('Roue_reducteur', .2, 60, 1.2, F2, LM, trou=1., bras=5)
F3, ph3 = engrener(F2, .2, 60, 12, math.radians(24), 0); c3 = F3.translation.copy(); PM_ = pivot('pignon_moteur', c3, None, -UY)
with pris(PM_): roue('Pignon_moteur', .2, 12, 1.6, F3@Matrix.Rotation(ph3, 4, 'Z'), 'acier', trou=.4); barre('Arbre_moteur', c3+UY*3, c3-UY*5, .55, 'acier_poli')
tour('Moteur_tambour', arrondir([(0, 0), (3.6, 0), (4, .5), (4, 1.4), (3.5, 1.8), (3.5, 7), (4, 7.4), (4, 8.2), (3, 8.8), (0, 8.8)], .3), repere(c3-UY*2.4, -UY), FN); [tour('Bobine', [(3.5, z), (3.75, z+.3), (3.5, z+.6)], repere(c3-UY*2.4, -UY), 'cuivre') for z in (3, 4.2, 5.4)]
bx('Support_moteur', (c3.x-3, c3.x+3), (c3.y-9, c3.y-4.4), (212, c3.z-2.6), FO, .5); bx('Palier_pignon', (cp.x-2, cp.x+2), (cp.y-10.4, cp.y-7.6), (212, cp.z+2.4), FO, .6); bx('Talon_moteur', (c3.x-5, c3.x+4), (-3, 3), (211, 214.5), FO, .5)
flexible([(c3.x+2, c3.y-10, c3.z-1.8), (c3.x+5, -6, 222), (c3.x+4.6, -4, 217), (c3.x+3, -2.5, 213)], .5)
# chevalets et paliers
for y, s in ((5.5, 1), (63.5, -1)):
    plaque('Chevalet', [arrondir([(20, 212), (16.6, 214.6), (5.6, 243), (3, 246.4), (-3, 246.4), (-5.6, 243), (-16.6, 214.6), (-20, 212)], .8, 2, True), [(10.6, 217), (3.8, 233), (-3.8, 233), (-10.6, 217)]], 3., face(y), FO, .5)
    tour('Palier_tambour', arrondir([(0, 0), (5.4, 0), (5.4, 1.6), (4, 2.2), (4, 3.2), (0, 3.4)], .3), repere((0, y-s*1.2, CT.z), UY*-s), 'bronze'); [vis((x, y-s*1.5, 214.8), UY*-s, .9) for x in (-16, 16)]; graisseur((0, y, 246), UZ, .9)
for y in (3, 65): bx('Semelle_chevalet', (-22, 22), (y-3, y+3), (210.4, 213.8), FO, .4)

# ================================================================ 8. L'OEIL DE LINTEAU
fin(.02); PO_ = V3((0, 1., 240)); OE = pivot('oeil', PO_, None, -UY); d0 = -UY
KO = 1.55; SKO = Matrix.Scale(KO, 4)                 # l'oeil doit se lire de la file : plus gros que le moyeu, sombre sur une orbite peinte
with colle():
    tour('Orbite_oeil', arrondir([(0, -2.6), (14.6, -2.6), (15.4, -1.8), (15.4, -.4), (13.2, .2), (12.2, -.6), (0, -.6)], .2), repere((0, 3.6, 240), -UY), BL, 24)
    couronne_vis(repere((0, 3.6, 240), -UY), 14.2, 10, .55, -.1, tete='fendue')
tour('Rotule_socle', arrondir([(0, -1), (6.4, -1), (6.4, 1), (5.6, 2), (4.6, 3)], .3), repere((0, 2.4, 240), -UY)@SKO, LM); couronne_vis(repere((0, 2.4, 240), -UY), 5.6*KO, 6, .45, 1.4*KO)
with pris(OE):
    F = repere(PO_, -UY)@SKO; tour('Rotule', [(4.6*math.sin(t), 4.6*math.cos(t)) for t in np.linspace(math.pi*.72, .3, 7)], F, 'acier_poli')
    tour('Tube_oeil', arrondir([(0, 2.6), (4.8, 2.6), (5.2, 3), (5.2, 5.4), (6.2, 6), (6.2, 8.2), (5.7, 8.8), (5.7, 13), (7.4, 13.8), (7.9, 14.4), (7.9, 16.6), (7.3, 17.2), (6.2, 17.2), (5.9, 16.4), (5.2, 13.6), (4.4, 12.4), (0, 12.4)], .22), F, FN)
    tour('Ourlet_oeil', arrondir([(7.6, 15.6), (8.5, 15.8), (8.5, 17), (7.2, 17.5)], .2), F, LA)
    tour('Molette_oeil', [(6.2, 6.4), (6.75, 6.6), (6.75, 7.8), (6.2, 8)], F, LM, mod=lambda a, k: .16*np.sign(np.sin(a*18)))
    couronne_vis(repere(PO_, -UY), 6.9*KO, 8, .4, 17.*KO, tete='fendue')
    for i in range(9):                    # iris à neuf lames
        a = i*2*math.pi/9; z = 13.05+.1*(i % 3); P = [(2.15*math.cos(a), 2.15*math.sin(a)), (2.15*math.cos(a+.75), 2.15*math.sin(a+.75)), (5.3*math.cos(a+1.15), 5.3*math.sin(a+1.15)), (5.4*math.cos(a+.7), 5.4*math.sin(a+.7)), (5.3*math.cos(a+.25), 5.3*math.sin(a+.25))]
        maillage('Lame_iris', [(x, y, z+(.18 if k < 2 else 0)) for k, (x, y) in enumerate(P)], [[0, 1, 2, 3, 4]], ('acier', FO, LM)[i % 3], lisse=15).matrix_world = F
    tour('Couronne_iris', arrondir([(2.5, 13.1), (2.6, 13.6), (2.1, 13.7), (1.9, 13)], .08), F, LA); o = tour('Feu_oeil', [(3.6, 12.3), (2.3, 13.1), (0, 13.3)], F, 'lampe'); o['intensite'] = 1.5; tour('Selenium', [(.62, 13.0), (.5, 13.5), (0, 13.55)], F, 'encre')
    tour('Lentille', [(6.*math.sin(t), 14.3+2.3*math.cos(t)) for t in np.linspace(1.5, 0, 6)], F, 'verre')
    for i, x in enumerate((-1, 1)): conduite([F@V3((x*2.4, 4.4, 5)), F@V3((x*2.6, 7.2, 2.5)), F@V3((x*3, 7, -1.6))], .32, 'cuivre')
    lampe(F@V3((0, 0, 20)), 14, portee=3., d=(0, -1, -.2), angle=110); ancre('regard', F@V3((0, 0, 17)), -UY)
VI = pivot('visiere', PO_-UY*13*KO, OE, UX)
with pris(VI):          # visière cabossée, essuyée en demi-lune
    n = 15; V = []
    for r_, y in ((8.1, -11.5), (8.35, -15), (8.7, -19.5), (8.9, -22.), (8.65, -22.), (8.4, -19.5), (8.1, -15), (7.95, -11.5)):
        for k in range(n): a = math.radians(-14+208*k/(n-1)); b = .55*math.exp(-((a-2.1)/.28)**2)*(1 if y < -14 else .2); V.append(tuple(PO_+(V3(((r_-b)*math.cos(a), y+(0 if abs(y) < 20 else 2.4*(1-math.sin(max(0, min(math.pi, a))))), 240+(r_-b)*math.sin(a)))-PO_)*KO))
    maillage('Visiere', V, [[i*n+k, i*n+k+1, ((i+1) % 8)*n+k+1, ((i+1) % 8)*n+k] for i in range(8) for k in range(n-1)]+[[i*n for i in range(8)], [i*n+n-1 for i in range(7, -1, -1)]], FN); [tour('Axe_visiere', arrondir([(0, -.6), (1.3, -.6), (1.3, .5), (0, .8)], .15), repere(PO_+V3((s*8.2, -13.6, -1))*KO, UX*s), LA) for s in (-1, 1)]

# ================================================================ 8b. BARILLET DU POSTIER
# Le rochet du surpresseur arme le ressort : la grande roue tourne lentement, le pignon de 14 et la roue de 24 la suivent.
fin(.06); FB0 = face(-6.4, 63, 209); w0 = .03
roue('Roue_barillet', .4, 72, 2., FB0, LA, tours=w0, bras=5, trou=2., moyeu=4.6, jante=11.2)
FB1, pb1 = engrener(FB0, .4, 72, 14, math.radians(76), 0); roue('Pignon_barillet', .4, 14, 2.4, FB1@Matrix.Rotation(pb1, 4, 'Z'), 'acier', tours=-w0*72/14, trou=.8)
FB2, pb2 = engrener(FB1, .4, 14, 30, math.radians(122), pb1); roue('Roue_renvoi', .4, 30, 1.8, FB2@Matrix.Rotation(pb2, 4, 'Z'), LM, tours=w0*72/30, bras=4, trou=.9)
for Fb, ra in ((FB0, 2.6), (FB1, 1.1), (FB2, 1.4)):
    c = Fb.translation; barre('Arbre_barillet', c-UY*2.6, V3((c.x, 1.5, c.z)), .8, 'acier_poli'); tour('Chapeau_arbre', arrondir([(0, 0), (ra, 0), (ra*.9, 1.2), (0, 1.5)], .2), face(c.y-1.4, c.x, c.z), 'bronze', 12); vis((c.x, c.y-2.8, c.z), -UY, ra*.35)
c0, c1, c2 = FB0.translation, FB1.translation, FB2.translation
with colle():
    plaque('Platine_barillet', [arrondir([(54, 190), (72, 190), (74, 209), (72.4, 229), (62, 236), (55, 234), (56, 222), (52, 209)], 2, 2, True)], 1.6, face(1.8), FO, .4)
    for x, z in ((56, 193), (70, 193), (70.6, 224), (57.6, 231)): vis((x, 1., z), -UY, .8)
tour('Tambour_ressort', arrondir([(0, -1), (8.4, -1), (8.4, 3.6), (7.6, 4.4), (0, 4.4)], .3), face(-2.6, 63, 209), FN, 24)
tuyau('Spirale', [FB0@V3(((2.4+i*.085)*math.cos(i*.42), (2.4+i*.085)*math.sin(i*.42), 1.5)) for i in range(48)], .34, 'acier', n=3)

# ================================================================ 9. LAMPE HAUTE ET INDEX
fin(.06); P = coudes([(0, 66, 214), (0, 66, 316), (0, 20, 322), (0, -34, 322), (0, -34, 312)], 16); tuyau('Col_lampe', P, 1.6, FO, lisse=False); tour('Pied_col', arrondir([(1.6, 0), (4, 0), (4, 2), (2.4, 4), (1.6, 7)], .4), repere((0, 66, 213), UZ), LM); bx('Collier_col', (-3, 3), (62, 68.4), (243, 246), LM, .4)
F = repere((0, -34, 312), -UZ); tour('Douille', arrondir([(0, -2), (2.4, -2), (2.4, 3), (3, 3.4), (3, 5), (0, 5)], .3), F, LA)
tour('Abat_jour', arrondir([(2.8, 2.6), (4, 3), (6, 5), (14.6, 11.4), (15.4, 12.8), (15., 13), (14.2, 12), (5.6, 5.8), (3.6, 4), (2.8, 4)], .2), F, 'email_bleu'); tour('Email_interieur', [(14.1, 11.8), (5.5, 5.7), (3, 3.9)], F, 'email_blanc'); tour('Ourlet', arrondir([(14.8, 12.2), (15.7, 12.4), (15.7, 13.4), (14.8, 13.4)], .2), F, LA)
o = tour('Ampoule_haute', [(1.4, 5), (2.9, 7.4), (3.3, 9.4), (2.4, 11.8), (0, 12.8)], F, 'lampe'); o['intensite'] = 1.
for k in range(5): a = k*1.2566; tuyau('Arceau', [F@V3((r_*math.cos(a), r_*math.sin(a), z)) for r_, z in ((14.9, 12.6), (8, 15.4), (0, 16.6))], .22, FN, n=4)
lampe((0, -36, 296), 210, portee=9., d=(0, .12, -1), angle=150, ombre=True)
bx('Bras_index', (-.8, .8), (22, 24), (302, 322), LA, .2); tour('Index', [(0, 0), (1.5, 4), (1.5, 6), (0, 6)], repere((0, 23, 297.4), UZ), 'peinture_rouge', 8)
# cheminée grillagée du râtelier (hydrogène) et isolateurs de la ligne 110 V
F = repere((67, 58, 190), UZ); tour('Cheminee_gaz', arrondir([(6.4, 0), (6.4, 1.6), (4.6, 2.4), (4.6, 26), (5.6, 27), (5.6, 28.4), (4.2, 28.4), (4.2, 20)], .3), F, 'tole'); tour('Noir', [(4.4, 20), (0, 20)], F, 'trou'); couronne_vis(F, 5.6, 6, .4, 1.6)
for a in np.arange(5)*1.2566: barre('Montant_chapeau', F@V3((4.8*math.cos(a), 4.8*math.sin(a), 27)), F@V3((4.8*math.cos(a), 4.8*math.sin(a), 35)), .3, FN, n=5)
for z in (29.4, 31, 32.6): tour('Jonc', [(4.7, z), (5.1, z), (5.1, z+.4), (4.7, z+.4)], F, FN, 12)
tour('Chapeau', arrondir([(0, 34), (7, 34), (7.4, 34.6), (4, 37.4), (1, 39), (0, 39)], .3), F, LM); vapeur(F@V3((0, 0, 31)), (0, .1, 1), .25, .12, .5, rythme=.2)
for i, x in enumerate((-74, -66)):
    F = repere((x, 60, 190), UZ); barre('Ferrure', (x, 60, 189), (x, 60, 196), .8, FN); tour('Isolateur', arrondir([(0, 4), (3.2, 4), (3.4, 5), (2, 6), (3, 7), (3, 8), (1.8, 9), (2.4, 10), (2.4, 11.4), (1.4, 12.4), (0, 12.6)], .3), F, 'porcelaine'); tuyau('Cable_ligne', [(x, 71.5, 208), (x, 66, 202.5), (x, 60, 200.5), (x+2, 54, 200), (x+1, 48, 194), (x+1, 46, 189)], .55, 'bitume', n=4)
bx('Coupe_circuit', (-76, -62), (38, 50), (190, 199), FO, .7); tour('Manette', arrondir([(0, 0), (1., 0), (1., 5), (1.5, 6), (1.2, 8), (0, 8.4)], .2), repere((-69, 37.6, 195), V3((0, -1, .8))), 'porcelaine')

# ================================================================ 10. MIROIR À COL DE CYGNE
fin(.05); MI = V3((-37, -118, 207)); Pc = lissage([(-69, -1, 190), (-69, -3, 206), (-67, -14, 222), (-60, -44, 231), (-49, -84, 230), (-39.5, -113, 226), (-37, -119, 220)], 34)
tuyau('Col_de_cygne', Pc, 1.6, LA, lisse=False); tour('Pied_cygne', arrondir([(1.6, 0), (4.6, 0), (4.6, 1.6), (3, 2.4), (2.2, 6), (1.6, 6.4)], .3), repere((-69, -1, 190), UZ), LM); couronne_vis(repere((-69, -1, 191.9), UZ), 3.7, 5, .4)
tuyau('Hauban', [(-69, 30, 191), (-62, -34, 230.4)], .5, 'acier', lisse=False, n=6); tour('Ridoir', arrondir([(.4, 0), (1.1, .4), (1.1, 5), (.4, 5.4)], .2), repere(V3((-69, 30, 191)).lerp(V3((-62, -34, 230.4)), .2), V3((7, -64, 39))), LM); bx('Chape_hauban', (-70.4, -67.6), (28, 32), (189, 192.4), FN, .3)
for k in (0, 1): tuyau('Cable_miroir', [Pc[i]+V3((1.2+k*.9, 0, 1.9)) for i in range(3, 34, 5)]+[MI+V3((1+k*2-.5, 1, 11.4))], .16, 'acier', n=3)
for i in (8, 18, 27): tour('Guide_cable', arrondir([(1.5, -.6), (2.3, -.6), (2.3, .6), (1.5, .6)], .15), repere(Pc[i], Pc[i+1]-Pc[i]), LM); boite('Oeillet', Pc[i]+V3((1.6, 0, 1.8)), (2.4, .8, 1.2), LM, .2)
oe = V3((0, -16, 240)); cl = V3((-2, -46, 122)); nm = ((oe-MI).normalized()+(cl-MI).normalized()).normalized()
MR = pivot('miroir', MI+UZ*11.4, None, UZ)
with pris(MR):
    F = base3(MI, nm.cross(UZ)*-1, nm); arc = [(15.6, -10.4), (15.6, 7)]+[(15.6*math.cos(a), 7+4.6*math.sin(a)) for a in np.linspace(.25, math.pi-.25, 9)]+[(-15.6, 7), (-15.6, -10.4)]; inn = [(x*.915, (y-.4)*.89+.4) for x, y in arc]
    plaque('Cadre_miroir', [arc, inn], 2., F, LA, .3)
    # dos repoussé : godrons rayonnants, bosse centrale au numéro du poste. C'est ce que la rue voit d'abord.
    def bord(t):
        d = np.array([math.cos(t), math.sin(t)]); best = 99.
        for (x0, y0), (x1, y1) in zip(arc, arc[1:]+arc[:1]):
            M2 = np.array([[d[0], x0-x1], [d[1], y0-y1]]); de = np.linalg.det(M2)
            if abs(de) > 1e-9:
                u, w_ = np.linalg.solve(M2, (x0, y0))
                if u > 0 and -1e-6 <= w_ <= 1+1e-6: best = min(best, u)
        return d*best
    nk = 40; V = []; [V.append((*(bord(2*math.pi*k/nk)*q), -z-(.62*(k % 2)*math.sin(math.pi*min(1, (q-.3)/.66))**.7 if .3 < q < .96 else 0))) for q, z in ((.97, .5), (.93, 1.1), (.66, 2.3), (.34, 3.)) for k in range(nk)]; V.append((0, 0, -3.1))
    maillage('Dos_repousse', V, [[i*nk+k, (i+1)*nk+k, (i+1)*nk+(k+1) % nk, i*nk+(k+1) % nk] for i in range(3) for k in range(nk)]+[[3*nk+k, 4*nk, 3*nk+(k+1) % nk] for k in range(nk)], LA, lisse=30).matrix_world = F
    FB = F@Matrix.Translation((0, .4, -3.))@Matrix.Rotation(math.pi, 4, 'Y')
    with colle(): tour('Bosse_miroir', arrondir([(4.4, -.6), (4.4, .5), (3.9, .9), (3.5, .6), (0, .8)], .15), FB, FN, 20); txt('4-0113', FB@Matrix.Translation((0, 0, .8)), 1.7, 'laiton')
    rivets([F@V3((*(bord(t)*.955), 1.)) for t in np.arange(14)*2*math.pi/14+.2], [nm]*14, .4)
    with colle():
        plaque('Glace', [[(x*.96, (y-.4)*.94+.4) for x, y in arc]], .5, F@Matrix.Translation((0, 0, .1)), 'acier_poli', .05)
        # le visage dans la glace : ce que le client, de dos, voit de Mathurine. La roue de fourreaux en couronne, l'oeil sous sa visière,
        # et les deux jalousies du linteau qui font la bouche. Images plates posées sur le tain, chacune à son étage de 0,3 mm.
        G = F@Matrix.Translation((0, 3.0, .37))
        def img(pts, z, m): maillage('Reflet', [(x, y, z) for x, y in pts], [list(range(len(pts)))], m).matrix_world = G
        def anneau(r0, r1, z, m, a0=0., a1=2*math.pi, n=18):
            for i in range(n):
                u, v = a0+(a1-a0)*i/n, a0+(a1-a0)*(i+1)/n; img([(r0*math.cos(u), r0*math.sin(u)), (r1*math.cos(u), r1*math.sin(u)), (r1*math.cos(v), r1*math.sin(v)), (r0*math.cos(v), r0*math.sin(v))], z, m)
        anneau(5.6, 6.9, .0, 'bronze')                                                   # flasque du tambour
        for i in range(20):                                                              # fourreaux rayonnants
            a = i*math.pi/10+.1; u = np.array((math.cos(a), math.sin(a))); w_ = np.array((-u[1], u[0])); R1 = 8.5+.7*(i % 3 == 0)
            if u[1] > -.55: img([tuple(u*6.7-w_*.42), tuple(u*R1-w_*.55), tuple(u*R1+w_*.55), tuple(u*6.7+w_*.42)], .03, 'cuivre' if i % 3 else FN)
        for i in range(4): a = i*math.pi/2+.79; img([(-.45*math.sin(a), .45*math.cos(a)), (5.7*math.cos(a)-.45*math.sin(a), 5.7*math.sin(a)+.45*math.cos(a)), (5.7*math.cos(a)+.45*math.sin(a), 5.7*math.sin(a)-.45*math.cos(a)), (.45*math.sin(a), -.45*math.cos(a))], .06, 'bronze')
        tour('Reflet_tube', [(4.3, .09), (2.9, .11)], G, LA, 20); tour('Reflet_iris', [(2.9, .12), (1.35, .14)], G, FN, 20); o = tour('Reflet_pupille', [(.75, .2), (0, .21)], G, 'encre', 10)
        anneau(3.6, 5.4, .17, FN, math.radians(8), math.radians(172), 14)                 # la visière : une paupière lourde
        anneau(2.2, 2.6, .17, 'laiton', math.radians(200), math.radians(340), 8)          # la lèvre de l'oeil, en bas
        for sx in (-1, 1):                                                               # jalousies : la bouche
            img([(sx*1.0, -9.6), (sx*8.4, -9.6), (sx*8.4, -6.5), (sx*1.0, -6.5)][::sx], .0, FN)
            for k in range(3): y = -9.2+k*.95; img([(sx*1.4, y), (sx*8.0, y), (sx*8.0, y+.5), (sx*1.4, y+.5)][::sx], .03, LA)
        maillage('Tain_pique', [(x, y, .37) for x, y in ((-14, -9), (-9, -9), (-10, -7.4), (-12, -6.6), (-13.4, -4.6), (-14, -4))], [list(range(6))], 'laiton_mat').matrix_world = F
    o = tour('Reflet_feu', [(1.3, -.1), (1.15, .18), (.62, .19)], G, 'lampe', 14); o['intensite'] = .6
    tour('Rotule_miroir', [(1.9*math.sin(t), -1.9*math.cos(t)) for t in np.linspace(.01, math.pi-.01, 7)], repere(MI+UZ*11.8-UY*.8, UZ), 'acier_poli'); barre('Tige_miroir', MI+UZ*12.4-UY*.9, F@V3((0, 9, -1.2)), 1., LA)
    boite('Levier_miroir', MI+V3((.6, 1, 11.6)), (5.6, 1, 1), 'acier', .2); boite('Suie_du_bord', (0, 11.9, .3), (13, .9, 1.4), 'charbon', .3, F)
tour('Cage_rotule', arrondir([(2.6, -2.4), (2.6, .6), (1.6, 1.4), (0, 1.4)], .3), repere((-37, -118.8, 220), UZ), LM)

# ================================================================ 11. GUICHET : TRONC ANCIEN, CAME, RÉGULATEUR
fin(.05); YG = 17.
cadre(-76.5, -38.5, 113.5, 150.5, 3., FL-.4, LA, 1.4, 4.6, .5); bx('Meneau', (-65.6, -63.8), (-5, 1), (113, 151), LA, .3)
for (x, y, z) in (((-77, -38), (YG, YG+1), (113, 151)), ((-78, -76.4), (-3, YG+1), (113, 151)), ((-38.6, -37), (-3, YG+1), (113, 151)), ((-78, -37), (-3, YG+1), (150.4, 152)), ((-78, -37), (-3, YG+1), (111.6, 113.6))): bx('Loge_guichet', x, y, z, FO, .1)
plaque('Vitre', [rect(-64, -38, 113, 151)], .5, face(-2.6), 'verre', .05)
# plastron de la Vannière, boulonné au fond
nu, nv = 13, 9; V = []; 
for j in range(nv):
    for i in range(nu): u, v = i/(nu-1)*2-1, j/(nv-1); w_ = 17.5*(.74+.26*math.sin(math.pi*min(1, v*.9+.12))); V.append((-58+u*w_, YG-1-8.4*(1-u*u)**.6*(.55+.45*math.sin(math.pi*(v*.8+.12))), 114.5+v*34))
maillage('Plastron', V, [[j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)], 'peinture_rouge', lisse=70); 
for x, z in ((-72, 118), (-72, 146), (-43, 118), (-43, 146)): vis((x, YG-1.6, z), -UY, .8); boite('Patte_tronc', (x, YG-.8, z), (5, 1.6, 3.6), 'acier', .3)
# platine du régulateur : balancier 2,5 Hz et rouage
bx('Platine_laiton', (-63, -39.5), (5.4, 6.4), (114.4, 131), LM, .3); [barre('Pilier', (x, 6, z), (x, 13, z), .8, 'acier') for x in (-61, -41.5) for z in (116, 129)]
A = face(5.2, -43.2, 120.6); ax_, w_ = train('Rouage', A, [(.1, 12, 60, math.pi*.93), (.1, 12, 48, math.pi*.72)], .5, ep=.45)
B = face(4.6, -57, 123); bal = tour('Balancier', [(4.7, -.4), (5.4, -.4), (5.4, .4), (4.7, .4), (4.7, -.4)], B@Matrix.Translation((0, 0, 1.6)), LA); eb = oscillant(bal, 2.2, 2.5)
with pris(eb):
    for a in (0, math.pi): barre('Bras_balancier', B@V3((0, 0, 1.6)), B@V3((5*math.cos(a), 5*math.sin(a), 1.6)), .35, LA, n=6)
    for a in np.arange(8)*math.pi/4+.39: tour('Masselotte', [(0, 0), (.45, 0), (.45, .8), (0, .8)], repere(B@V3((5.3*math.cos(a), 5.3*math.sin(a), 1.6)), (B.to_3x3()@V3((math.cos(a), math.sin(a), 0)))), 'acier', 6)
barre('Axe_balancier', B@V3((0, 0, -1)), B@V3((0, 0, 3)), .4, 'acier_poli'); tuyau('Spiral', [B@V3((r_*math.cos(t), r_*math.sin(t), 2.4)) for t, r_ in zip(np.linspace(0, 6*math.pi, 40), np.linspace(.4, 3.3, 40))], .1, 'acier_poli', lisse=False, n=4); boite('Coq', B@V3((0, -3, 2.8)), (1.6, .5, 7), LM, .15); barre('Pied_coq', B@V3((0, -6.2, -.4)), B@V3((0, -6.2, 3)), .7, LM)
# came-maîtresse de 240 s, 31 entailles
KC = V3((-49.5, 3.2, 140.6)); CM = pivot('came', KC, None, -UY); c = []
ent = sorted({0, 5, 6, 9, 11, 12, 14, 15, 22, 26, 33, 39, 47, 59, 69, 72, 76, 78, 80, 81, 84, 85, 90, 98, 105, 160, 201, 225, 230, 233, 238})
for s in ent: a = -2*math.pi*s/240+math.pi/2; e = .011 if s-1 in ent or s+1 in ent else .034; q = 7.45 if e < .02 else 7.1; c += [(8*math.cos(a+e), 8*math.sin(a+e)), (q*math.cos(a), q*math.sin(a)), (8*math.cos(a-e), 8*math.sin(a-e))]
arrd = []; 
for q0, q1 in zip(c, c[1:]+c[:1]):
    arrd.append(q0); a0, a1 = math.atan2(q0[1], q0[0]), math.atan2(q1[1], q1[0]); da = (a0-a1) % (2*math.pi)
    if .25 < da < 3: arrd += [(8*math.cos(a0-da*t), 8*math.sin(a0-da*t)) for t in np.linspace(0, 1, int(da/.2)+2)[1:-1]]
with pris(CM):
    plaque('Came_maitresse', [arrd[::-1]]+[[(5.8*math.cos(a), 5.8*math.sin(a)) for a in np.linspace(k*1.2566+.16, k*1.2566+1.1, 5)]+[(2.4*math.cos(a), 2.4*math.sin(a)) for a in np.linspace(k*1.2566+.95, k*1.2566+.3, 3)] for k in range(5)], .7, face(KC.y, KC.x, KC.z), LA, .08); tour('Moyeu_came', arrondir([(0, -.6), (1.5, -.6), (1.5, .9), (0, 1.1)], .15), repere(KC, -UY), 'acier')
barre('Axe_came', KC-UY*.5, KC+UY*9, .7, 'acier_poli'); boite('Touche', (KC.x+9.4, KC.y, KC.z+2.4), (3.4, 1., 1.), 'acier_poli', .2); barre('Axe_touche', (KC.x+10.6, KC.y-1, KC.z+2.4), (KC.x+10.6, 17, KC.z+2.4), .6, 'acier')
lampe((-52, -.6, 147), 16, portee=1.6, groupe='atelier'); F = repere((-61, 8, 150.6), -UZ); tour('Veilleuse', [(1.3, 0), (1.3, 1.4), (1, 1.6)], F, LA); tour('Ampoule_veilleuse', [(1.2, 1.3), (1.3, 2.4), (.9, 3.6), (0, 4)], F, 'lampe')
# tirette à livret, poinçonneuse, compteur, trieur
fin(.04); cadre(-65.5, -46.5, 101, 107, 1.6, FL-.3, LA, 1., 3.4, .34); TI = pivot('tirette', (-56, -4, 104)); [bx('Coulisse_tirette', (x-.7, x+.7), (-4.2, 10), (101.5, 103.6), 'acier', .1) for x in (-64.4, -47.6)]; bx('Traverse_tirette', (-67, -45), (-2.9, -.8), (99.4, 101.8), FO, .2)
with pris(TI):
    bx('Plateau', (-64, -48), (-15, 9), (102.2, 103.2), LA, .2); [bx('Rebord', (x-.4, x+.4), (-15, 4), (103, 104.2), LA, .12) for x in (-63.6, -48.4)]; bx('Nez_tirette', (-64.4, -47.6), (-16, -14.6), (101.6, 104.4), LM, .3); [bx('Butee', (x-.6, x+.6), (-6, -4.6), (103, 104.3), 'acier', .1) for x in (-60.6, -51.4)]
    bx('Livret_couverture', (-60, -52), (-14, -2), (103.1, 103.4), LA, .06); COL_ = len(ORD); bx('Livret_feuilles', (-59.8, -52.2), (-13.8, -2.2), (103.3, 104.), 'cuivre', .05); P = [(-59+c_*.55+.27, -12.9+l*.62, 104.02) for l in range(14) for c_ in range(11) if l < 9 or (l == 9 and c_ < 5)]; maillage('Trous_livret', [(x+a, y+b, z) for x, y, z in P for a, b in ((-.12, -.12), (.12, -.12), (.12, .12), (-.12, .12))], np.arange(len(P)*4).reshape(-1, 4), 'trou'); COLLES.append(ORD[COL_:]); [tour('Anneau_livret', [(.6, -.15), (.75, 0), (.6, .15), (.45, 0), (.6, -.15)], repere((-60, y, 103.8), UY), 'acier', 8) for y in (-11, -5)]
PC = pivot('poincon', (-56, -8.6, 111)); bx('Potence_poincon', (-58, -54), (-9.6, -3.6), (113.4, 116), FO, .4)
with pris(PC): barre('Tige_poincon', (-56, -8.6, 108), (-56, -8.6, 119.4), .7, 'acier_poli'); tour('Pommeau_poincon', arrondir([(0, 0), (1.6, 0), (1.6, 1), (.9, 2), (0, 2.2)], .2), repere((-56, -8.6, 118.8), UZ), LA)
BP = pivot('barillet_poincon', (-56, -8.6, 109), PC, UZ)
with pris(BP): tour('Barillet_poincon', arrondir([(0, -1.6), (4, -1.6), (4.4, -1.2), (4.4, .8), (3.8, 1.3), (0, 1.3)], .2), repere((-56, -8.6, 109), UZ), 'bronze'); [tour('Tete_poincon', [(.9, 0), (.9, 1), (.35, 1.4), (.35, 2.2), (0, 2.2)], repere((-56+2.8*math.cos(a), -8.6+2.8*math.sin(a), 107.6), -UZ), 'acier', 8) for a in np.arange(3)*2.094-1.57]
F = face(FL-.2, -43.4, 164); bx('Capot_compteur', (-50, -36.8), (-7.6, -3.4), (160.4, 167.6), LM, .6); cadre(-47.6, -39.2, 162.7, 165.3, .8, -7.8, LA, .5, 0); bx('Noir_compteur', (-47.6, -39.2), (-7.72, -7.62), (162.7, 165.3), 'trou', .01)
TA = []
for i, c_ in enumerate('48213'):
    x = -46.8+i*1.7; p = pivot(f'tambour_facture_{i}', (x, -6.4, 164), None, UX); TA.append(p)
    with pris(p), colle():
        tour('Tambour_chiffres', [(0, -.8), (1.65, -.8), (1.65, .8), (0, .8)], repere((x, -6.4, 164), UX), 'email_blanc', 20)
        for q in range(10) if i > 2 else (-1, 0, 1):
            a = -q*math.pi/5; n_ = V3((0, -math.cos(a), math.sin(a))); txt(str((int(c_)+q) % 10), base3(V3((x, -6.4, 164))+n_*1.68, UX, n_), 1.3)
for (x, z) in ((-49, 161.4), (-37.8, 166.6)): tour('Plomb_scelle', arrondir([(0, 0), (.9, 0), (.9, .5), (0, .7)], .1), repere((x, -7.6, z), -UY), 'zinc')
bx('Fente_jetons', (-41.6, -36.6), (-5.4, -3.6), (152.8, 158.4), LA, .3) if 0 else None
# loge de la treizième caisse, la sienne
bx('Loge_13', (-72, -44), (12, 13), (24, 46), FN, .1); [bx('Joue_13', x, (-3, 13), z, FN, .1) for x, z in (((-72.6, -71), (24, 46)), ((-45, -43.4), (24, 46)), ((-72, -44), (44.4, 46)), ((-72, -44), (24, 25.6)))]
boite('Caisse_13', (-60, 5, 34), (22.6, 12, 13.6), 'tole', .35); COL_ = len(ORD); boite('Email_13', (-60, -1.2, 31), (11, .6, 3.6), 'email_blanc', .1); txt('XIII', face(-1.55, -60, 31), 2.4); COLLES.append(ORD[COL_:]); [boite('Contact_13', (-60+q, -1.4, 37.6), (1.3, 1.6, 3.2), 'bronze', .15) for q in (-4, 4)]; cadran(face(-1, -48, 39), 2.6, 30, 28, 24, 15, animer=(.03, 2.)); barre('Pied_cadran13', (-48, 0, 39), (-48, 12.5, 39), .7, LA)
cadre(-71, -45, 25.5, 44.5, 2., FL-.3, LA, 1., 5., .4); [barre('Barreau_13', (-71.6, -5, z), (-44.4, -5, z), .6, FN, n=6) for z in (29, 35, 41)]
[bx('Corniere_facade', (x-1.8, x+1.8), (FL-1.2, FL+.6), (20.4, 185), FO, .4) for x in (-78.2, -35.8)]; [rl((x, FL-1.2, 24), (x, FL-1.2, 182), -UY, 6) for x in (-78.2, -35.8)]
[bx('Bandeau_facade', (-78, -36), (FL-.9, FL+.5), (z-1.5, z+1.5), FO, .4) for z in (48.8, 98.2, 154.6)]
# pavillon et anches
fin(.05); PV = V3((-62, -4.4, 168.6)); dv = V3((.22, -1, -.12)).normalized(); F = repere(PV, dv); tour('Pavillon', [(2.2, -1), (2.3, 1.5), (2.8, 4), (3.8, 7), (5.6, 10), (8.4, 12.4), (10.7, 13.4), (11.2, 13.6), (11.2, 14.1), (10.6, 14.), (8.2, 12.9), (5.3, 10.5), (3.4, 7.2), (2.4, 4), (1.9, 1.4), (1.9, 0), (0, 0)], F, LA); tour('Bride_pavillon', arrondir([(0, -.8), (5, -.8), (5, .6), (3, 1.2), (2.2, 1.2)], .2), F, 'bronze'); couronne_vis(F, 4.1, 6, .4, .6); rivets([F@V3((9.6*math.cos(a), 9.6*math.sin(a), 13.7)) for a in np.arange(12)*.5236], [-dv]*12, .3) if 0 else None
VO = pivot('volet_timbre', F@V3((0, 0, 5)), None, F.to_3x3()@UX)
with pris(VO): barre('Axe_volet', F@V3((-3.4, 0, 5)), F@V3((3.4, 0, 5)), .3, 'acier'); tour('Volet', [(0, -.12), (2.6, -.12), (2.6, .12), (0, .12)], F@Matrix.Translation((0, 0, 5)), LM)
bx('Sommier_anches', (-76.4, -72.4), (-7.6, -3.4), (158, 181), 'bronze', .4)
for i in range(6): z = 160+i*3.6; lg = 5.5-.6*i; bx('Anche', (-72.6, -72.6+lg*.5+1.4), (-7.2, -6.8), (z-.7, z+.7), LA if i != 3 else 'cuivre', .06); vis((-74.4, -7.5, z), -UY, .4, tete='fendue', rondelle=False)
conduite([(-74.4, -5.4, 158.4), (-74.4, -5.4, 152)], .7, 'cuivre') if 0 else None
vapeur(F@V3((0, 0, 14)), dv, .22, .06, .6, rythme=.3)
F = repere((-58, -2, 199), V3((-.5, -1, .1))); tour('Cornet_rue', [(1.2, -1), (1.3, 3), (2.2, 6.4), (4.2, 9), (6, 10), (6, 10.5), (4, 9.6), (1.8, 6.6), (.9, 3), (0, 3)], F, 'cuivre'); tour('Embase_cornet', arrondir([(0, -2.6), (3, -2.6), (3, 0), (1.3, .6)], .2), F, LA); tour('Grillage', [(5.2, 9.7), (0, 8.4)], F, 'mailles')
F = repere((34, -7, 124), V3((-.75, -.6, -.2))); tour('Cornet_lance', [(.8, -1), (.8, 3), (1.6, 5.4), (3, 6.6), (3, 7), (1.4, 5.8), (0, 4)], F, 'cuivre'); bx('Embase_cornet', (32.4, 35.6), (-7.4, -3.6), (121.6, 126.4), LM, .4)

# ================================================================ 12. PETIT BRAS GAUCHE (trois segments, 72 cm)
fin(.022); A0 = V3((-70.6, 4, 138)); A1 = V3((-73.5, -22.5, 124.4)); l1 = (A1-A0).length; A2 = V3((-62.5, -31, 101+20)); l2 = 27.; A2 = cinematique2(A0, (-60, -21.5, 118.5), 30., 27., (-.2, -.93, -.4)); A1 = A2; A2 = V3((-60, -21.5, 118.5)); l1, l2 = (A1-A0).length, (A2-A1).length; A3 = A2+V3((2., 1.6, -13))
barre('Epaule_axe', A0+V3((0, 12.6, 0)), A0+V3((0, -1, 0)), 2.6, 'acier'); tour('Epaule_boite', arrondir([(0, 0), (5, 0), (5, 4), (4, 5), (0, 5)], .3), repere(A0+UY*8, -UY), FO)
SB = pivot('bras_petit', A0); SA = pivot('avant_bras_petit', A1); SM = pivot('main_petite', A2)
def os_bras(a, b, r0, r1, m):
    u = (b-a).normalized(); n = u.cross(UZ).normalized(); w_ = n.cross(u)
    for s in (-1, 1): tuyau('Tringle_bras', [a+n*s*r0*.62+u*2, b+n*s*r1*.62-u*1.6], .62, LA, lisse=False, n=7)
    tuyau('Cable_bras', [a+w_*r0*.8+u*1.6, a.lerp(b, .5)+w_*r0*.55, b+w_*r1*.8-u*1.2], .22, 'acier', n=5); tuyau('Cable_bras', [a-w_*r0*.8+u*1.6, a.lerp(b, .5)-w_*r0*.55, b-w_*r1*.8-u*1.2], .22, 'acier', n=5)
    for t in (.3, .68): plaque('Entretoise_bras', [rectangle(r0*1.9, r0*1.15, .5)], .7, base3(a.lerp(b, t), n, u), m, .12)
hx = (A1-A0).cross(A2-A1).normalized()
with pris(SB): tour('Rotule_epaule', [(3.4*math.sin(t), -3.4*math.cos(t)) for t in np.linspace(.02, math.pi-.02, 8)], repere(A0, UY), 'acier_poli'); os_bras(A0, A1, 2.9, 2.5, LM); tour('Collier_epaule', arrondir([(2.6, 1.6), (3.3, 2), (3.3, 3.6), (2, 4), (0, 4)], .2), repere(A0, A1-A0), LA)
with pris(SA): tourillon(A1, hx, 2.6, 5.4, LM, 5, gr=False); os_bras(A1, A2, 2.4, 1.8, LM); m_ = A1.lerp(A2, .5); u = (A2-A1).normalized(); tour('Manchette', arrondir([(2.5, 13), (2.8, 13.4), (2.6, 19.5), (2.2, 20), (1.6, 20)], .15), repere(A1, u), 'peinture_rouge'); tour('Tambour_cable', arrondir([(0, -1.2), (1.5, -1.2), (1.5, -.8), (1.1, -.7), (1.1, .7), (1.5, .8), (1.5, 1.2), (0, 1.2)], .1), repere(A1+u*6.6, hx), 'acier')
DO = []
with pris(SM):
    dm = (A3-A2).normalized(); xm = UX-dm*dm.x; xm.normalize(); zm = xm.cross(dm); Fm = Matrix.Translation(A2)@Matrix((xm, zm, dm)).transposed().to_4x4()      # z = vers les doigts, y = paume/dos
    if Fm.determinant() < 0: Fm = Fm@Matrix.Diagonal((1, -1, 1, 1))
    tour('Poignet_petit', [(1.9*math.sin(t), -1.9*math.cos(t)) for t in np.linspace(.02, math.pi-.02, 7)], Fm, 'acier_poli'); tour('Bague_poignet', arrondir([(0, 1), (1.8, 1), (2.1, 1.3), (2.1, 2), (1.6, 2.4), (0, 2.4)], .12), Fm, LA)
    COL_ = len(ORD); boite('Paume', (0, 0, 4.4), (5.2, 1.9, 4.6), LM, .45, Fm); F = Fm@Matrix.Translation((0, 1., 4.4))@Matrix((( -1, 0, 0), (0, 0, 1), (0, 1, 0))).to_4x4(); txt('PROPRIÉTÉ', F@Matrix.Translation((0, .5, .02)), .75); txt('DE LA FONDERIE', F@Matrix.Translation((0, -.5, .02)), .6); COLLES.append(ORD[COL_:]); boite('Dos_de_main', (0, -1.1, 4.4), (4.2, .5, 3.8), LA, .15, Fm); [vis(Fm@V3((x, -1.3, z)), Fm.to_3x3()@-UY, .26, tete='fendue', rondelle=False) for x in (-1.7, 1.7) for z in (3, 5.8)]
    ancre('main', Fm@V3((0, 1.6, 8)), Fm.to_3x3()@UZ, Fm.to_3x3()@UY, cote='gauche')
for i, (x, y, inc) in enumerate(((-1.7, -.3, -5), (1.7, -.3, 5), (0, .6, 0))):
    s = -1 if i < 2 else 1; B0 = Fm@V3((x, y, 6.6)); hz = (Fm.to_3x3()@UX); p = pivot(f'phalange_{i}', B0, SM, hz); DO.append((p, -s))
    with pris(p):
        dv_ = lambda a: Fm.to_3x3()@V3((math.sin(math.radians(inc))*.6, s*math.sin(a), math.cos(a))).normalized(); c0 = B0+dv_(.55)*3.2; c1 = c0+dv_(-.25)*2.9
        tour('Joint_doigt', arrondir([(0, -.75), (.85, -.75), (.85, .75), (0, .75)], .1), repere(B0, hz), 'acier'); barre('Phalange', B0, c0, .58, LA); tour('Joint_doigt', arrondir([(0, -.65), (.7, -.65), (.7, .65), (0, .65)], .1), repere(c0, hz), 'acier'); tour('Bout_doigt', arrondir([(0, 0), (.52, 0), (.6, 1.4), (.5, 2.6), (.25, 3), (0, 3.1)], .1), repere(c0, c1-c0), 'cuivre')
        if i == 1: tour('Anneau_offert', arrondir([(.5, -.3), (.86, -.3), (.86, .3), (.5, .3)], .08), repere(B0.lerp(c0, .42), c0-B0), 'acier_poli')

# ================================================================ 13. BANDEAU CENTRAL : CLOCHE, VOLTMÈTRE, CARRÉ, CRAIE, POIGNÉE ROUGE
fin(.05); cadran(face(-1.2, -25.5, 126), 3.9, 30, 23, 26, 30, animer=(.015, 3)); 
for z in (112, 140): bx('Trait_craie_repere', (-29, -26), (-1.5, -1.36), (z, z+.3), 'email_blanc', .02)
plaque('Tole_percee', [rect(-33, -21, 34, 58)]+[cercle(-31+(k % 5)*2.4+(.0), 36.5+(k//5)*2.4, .8, 5) for k in range(45)], .5, face(-1.6), LM, .05); bx('Noir_rheostat', (-33, -21), (-1.38, -1.3), (34, 58), 'trou', .01); [vis((x, -1.8, z), -UY, .35, tete='fendue') for x in (-32.2, -21.8) for z in (34.9, 57.1)]
F = repere((-27, -1.4, 176), -UY); barre('Pied_cloche', (-27, 0, 176), (-27, -6, 176), .8, 'acier'); tour('Cloche', arrondir([(0, 6.4), (2, 6.2), (3.6, 4.8), (4.2, 2.8), (4.6, 1.6), (4.3, 1.4), (3.9, 2.8), (3.2, 4.4), (0, 5.6)], .15), F, 'bronze'); MT = pivot('marteau_cloche', (-21.6, -4, 169), None, UY)
barre('Axe_marteau', (-21.6, -1, 169), (-21.6, -5.4, 169), .6, 'acier')
with pris(MT): barre('Manche_marteau', (-21.6, -4, 169), (-21.4, -4, 175.4), .35, 'acier_poli', n=6); tour('Tete_marteau', arrondir([(0, -1.3), (.9, -1.3), (.9, 1.3), (0, 1.3)], .15), repere((-21.6, -4, 175.6), UX), LA)
F = repere((-25.7, -1.25, 100), -UY); tour('Rosace_remontage', arrondir([(0, 0), (3.8, 0), (3.8, .7), (3, 1.2), (1.4, 1.3), (1.4, .9), (0, .9)], .15), F, LA); roch = [(r_*math.cos(a), r_*math.sin(a)) for i in range(18) for a, r_ in ((i*math.pi/9, 2.9), (i*math.pi/9+.3, 2.3))]; plaque('Rochet', [roch], .4, F@Matrix.Translation((0, 0, 1.4)), 'acier', .04); boite('Carre_de_neuf', (0, 0, 2.6), (.95, .95, 2.6), 'acier_poli', .16, F); boite('Cliquet_rochet', F@V3((2.9, 1.7, 1.4)), (2.6, .5, .6), 'acier', .1); vis(F@V3((3.5, 1.8, .6)), -UY, .3)
tuyau('Chainette', [(-23.1, -2.3, 98.6), (-22.6, -3, 95), (-22.8, -2.8, 91.6)], .16, LA, n=4); tour('Capuchon', arrondir([(0, 0), (1.1, 0), (1.1, 2), (.7, 2.4), (0, 2.5)], .15), repere((-22.8, -2.6, 91.9), -UZ), LA); panneau('tarif_cle', (-27.2, -1.65, 81), -UY, 11.2); bx('Fond_cle', (-33, -21.4), (-1.6, -1.2), (77, 85), 'email_blanc', .08)
F = repere((-26.6, -1.4, 68), -UY); tour('Base_cliquet', arrondir([(0, 0), (2.4, 0), (2.4, .8), (0, 1)], .15), F, LA); CQ = pivot('cliquet_arret', (-26.6, -3, 68), None, -UY)
with pris(CQ): barre('Levier_cliquet', (-26.6, -2.6, 68), (-22, -3.4, 71), .5, 'acier'); tour('Porcelaine_rouge', arrondir([(0, 0), (.9, .2), (1.2, 1.6), (.7, 2.8), (0, 3)], .2), repere((-22.4, -3.3, 70.7), V3((4.6, -.6, 3))), 'peinture_rouge')
# craie : étui de cuivre sous le guichet
tuyau('Chainette_craie', [(-42, -5.2, 98.3), (-41.8, -5.8, 95.4), (-42.6, -5.8, 92.4)], .16, LA, n=4); F = repere((-42.6, -5.8, 92.6), V3((.1, 0, -1))); tour('Etui_craie', arrondir([(0, 0), (1.05, 0), (1.05, 6.4), (.7, 6.6), (.7, 6.2), (0, 6.2)], .1), F, 'cuivre'); tour('Craie', arrondir([(0, 5), (.6, 5), (.6, 9), (.45, 9.3), (0, 9.4)], .06), F, 'email_blanc'); vis((-42, -4.9, 98.5), -UY, .4)
# poignée de dégagement
bx('Support_poignee', (36, 42), (-6, -3), (133.6, 138.4), FO, .4); barre('Cable_poignee', (39, -5.4, 134), (39, -5.4, 126), .3, 'acier', n=6); tuyau('Poignee_rouge', [(39, -5.4, 127), (35.6, -5.4, 122.4), (35.6, -5.4, 119.8), (42.4, -5.4, 119.8), (42.4, -5.4, 122.4), (39, -5.4, 127)], .8, 'peinture_rouge', lisse=False, n=7); tuyau('Cable_genou', [(39, -5, 138), (41, 0, 144), (46, 30, 150), (52.6, 58.4, 140)], .3, 'acier', n=5); ancre('poignee', (39, -6.4, 120), -UY, action='degagement')
# manomètres du voile haut, plaques
for x, v, m, t in ((46.4, 10, 16, 'VEINE'), (62, 19, 25, 'TAMPON')): cadran(face(-4.25, x, 173.6), 5.6, m, m*.8, v, 32, animer=(.012, 4)); pid((x, -4.35, 165.6), -UY, [(t, 1.7)], 9, 2.6, vs=False)
conduite([(46.4, -3, 173.6), (46.4, 5, 173.6), (46.4, 5, 179), (74.4, 5, 179), (74.4, 5, 27), (74.4, 12, 27), (45, 12, 27), (40.6, 19, 27)], .5, 'cuivre', coude=2.5); conduite([(62, -3, 173.6), (62, 8.4, 173.6), (76.8, 8.4, 173.6), (76.8, 8.4, 24.6), (76.8, 20, 24.6), (53, 20, 27)], .5, 'cuivre', coude=2.5); [(boite('Bride_tube', (76, 4.6, z), (5, 1.4, 1.2), LM, .1), barre('Patte_tube', (76.6, 4.6, z), (77.6, 0, z), .5, FN)) for z in (52, 96, 140)]
tour('Lampe_cage_socle', arrondir([(0, 0), (3, 0), (3, 1.6), (2, 2.4), (0, 2.4)], .2), repere((57, 30, 186), -UZ), LA); lampe_ampoule((57, 30, 183.8), -UZ, 2.4, cage=False, puissance=110, portee=3.5); [tuyau('Cage_lampe', [V3((57+a*2., 30+b*2., 183.4)), V3((57+a*3, 30+b*3, 179.6)), V3((57+a*1.6, 30+b*1.6, 176.8)), V3((57, 30, 176.2))], .16, FN, lisse=False, n=3) for a, b in ((1, 0), (-.5, .866), (-.5, -.866))]
pid((0, -2.15, 203.4), -UY, [('MATHURINE', 2.5), ('COULÉE 62 · FIXÉE 91', 1.05)], 16.4, 6.4, 'email_blanc'); pid((0, -3.1, 183.6), -UY, [('PROPRIÉTÉ DE LA FONDERIE', 1.5)], 26, 2.6); pid((71.6, -4.4, 170), -UY, [('4 bar', 1.2), ('9 bar', 1.2), ('16 bar', 1.2)], 5.4, 7, vs=False) if 0 else None
pid((0, -4.7, 110.6), -UY, [('RECULEZ JUSQU\'À LA BUTÉE', 1.35)], 25, 2.2, 'email_blanc', vs=False)
pid((-57, -5.1, 156.9), -UY, [('COULÉE 62 · FIXÉE 91', 1.3)], 17, 2.2, vs=False) if 0 else None
pid((77.6, -4.08, 128), -UY, [('4-', 1.1), ('0113', 1.1), ('P. F.', .9)], 4.2, 5.4, vs=False)
bx('Fond_tarif', (-74.6, -39.4), (FL-.45, FL+.2), (50.8, 96.4), 'email_blanc', .1); panneau('tarif_poste_0113', (-57, FL-.5, 73.6), -UY, 34); [vis((x, FL-.4, z), -UY, .6) for x in (-73.4, -40.6) for z in (52, 95.2)]
panneau('aff_cinquieme', (-81, 34.5, 142), -UX, 32); bx('Fond_affiche', (-80.9, -80), (18, 51), (129.6, 154.4), 'email_blanc', .1); [vis((-80.9, y, z), -UX, .6) for y in (19.4, 49.6) for z in (131, 153)]
fin(.07); tour('Reflecteur_noria', arrondir([(5.4, 3.2), (4.8, 1.4), (2.2, 0), (0, 0)], .2), repere((0, 6, 186), V3((0, .35, -1))), 'email_blanc', 14); F = repere((0, 6, 186), V3((0, .35, -1))); tour('Ourlet_noria', [(5.2, 3.), (5.7, 3.1), (5.7, 3.7), (5.2, 3.6)], F, LA, 14); o = tour('Ampoule_noria', [(1., 0), (1.7, 2.2), (1.7, 3.6), (0, 4.8)], F, 'lampe', 10); o['intensite'] = .8; tour('Tige_noria', [(.9, -3), (.9, .4)], F, LM, 8)
lampe(F@V3((0, 0, 7)), 46, portee=2.6, d=(0, -.35, -1), angle=140, groupe='atelier')
bx('Ardoise_lignes', (36.6, 49), (66.6, 68.4), (112, 138), 'encre', .3); [vis((x, 66.6, z), -UY, .5) for x in (37.8, 47.8) for z in (113.2, 136.8)]
for i in range(4):          # les quatre lignes de charge : coupe-circuit de porcelaine, départ vers le collecteur à bagues
    z = 116+i*6; [boite('Plot', (x, 66, z), (2.4, 2.6, 3), LA, .2) for x in (39.4, 46.2)]; tour('Fusible', arrondir([(0, -2.9), (1.2, -2.9), (1.2, 2.9), (0, 2.9)], .3), repere((42.8, 64.8, z), UX), 'porcelaine' if i != 2 else 'cuivre', 10); tuyau('Cable_charge', [(39.4, 65.4, z), (37+i*.5, 60, z-3), (35.4+i*.4, 50, 140-i*2), (31+i*.5, 40+i*1.2, 150-i*.8), (27.6, Y0+2+i*1.1, 151-i*.6)], .5, 'bitume', n=4)
tour('Gobelet_purge', arrondir([(0, 0), (3.6, 0), (4.2, 8.6), (4.6, 9), (3.9, 9), (3.3, .6), (0, .6)], .2), repere((62.2, -.6, 21.2), UZ), 'cuivre', 16); tour('Eau_distillee', [(3.8, 5.2), (0, 5.2)], repere((62.2, -.6, 21.2), UZ), 'verre', 16)
# greffes : tôle rapportée, soudure, coup ancien
plaque('Rustine', [arrondir([(-44, 112), (-37.6, 111), (-37, 99.8), (-43, 100.6)], .8, 2, True)], .5, face(FL-.95), 'tole_rouillee', .1) if 0 else None
F = flanc(-80.2, -1); plaque('Rustine_flanc', [arrondir([(-68, 60), (-55, 62), (-54, 84), (-60, 88), (-68, 85)], 1.2, 2, True)], .9, F, 'tole_rouillee', .15); rivets([(-80.75, y, z) for y, z in ((66.6, 61.6), (61, 62.4), (56.4, 63.6), (55.6, 73), (55.6, 82.6), (60, 86), (66.4, 83.6), (66.8, 72))], [-UX]*8, .6, 'acier')

# ================================================================ 14. CYCLES
# rampes temporelles : départ lent, arrivée amortie
def rp(t, a, b): return lisse_(min(1, max(0, (t-a)/(b-a))))
def suite(t, cles):
    """interpolation amortie entre clés (temps, valeur)"""
    v = cles[0][1]
    for (ta, va), (tb, vb) in zip(cles, cles[1:]):
        if t >= ta: v = va+(vb-va)*rp(t, ta, tb)
    return v
def rebond(t, a, amp, f=5., d=4.): return amp*math.exp(-d*(t-a))*math.sin(2*math.pi*f*(t-a)) if t > a else 0.
CRAN = 360/32
def noria(ds):
    for p, s in BERC: q0, q = boucle_(s), boucle_(s+ds); placer(p, 0, q.y-q0.y, q.z-q0.z)
    for p, i in LIENS: seg_monde(p, boucle_(S0+i*PM), boucle_(S0+(i+1)*PM), boucle_(S0+i*PM+ds), boucle_(S0+(i+1)*PM+ds))
    placer(BAV, dz=ds); placer(BAR, dz=-ds)
    for p in PIG: tourner(p, z=-math.degrees(ds/Rn))
def tambour(cr): a = -cr*CRAN; tourner(TB, z=a); tourner(PT, z=-a*8); tourner(PM_, z=a*40)
def jalousies(f):
    """f(cote, rang) : 0 fermée, 1 grande ouverte"""
    for k in (0, 1):
        m = 0
        for i in range(5): o = f(k, i); m += o/5; tourner(JAL[k*6+i], x=-48+66*o if not (k == 1 and i == 1) else -20+16*o)
        placer(JAL[k*6+5], dz=1.3*(m-.7), dy=-.5*(m-.7))
def petit(but=None, dirm=None, pince=0., roul=0.):
    b = V3(but or A2); g = cinematique2(A0, b, l1, l2, (-.2, -.93, -.4)); dm1 = V3(dirm or (A3-A2)); seg_monde(SB, A0, A1, A0, g); seg_monde(SA, A1, A2, g, b); q = (A3-A2).rotation_difference(dm1)@__import__('mathutils').Quaternion((A3-A2).normalized(), math.radians(roul)); pose_monde(SM, A2, b, q)
    for p, s in DO: tourner(p, z=s*pince)
def tiroir(y, ferme=0.):
    d = y+24
    for j, p in enumerate(FK): placer(p, dy=d*(j+1)/3)
    for p, s in DG: tourner(p, z=s*90*ferme)
def etat(**k):
    g = dict(dalle=0, corne=0, ox=0, oz=0, vis_=0, mx=0, mz=0, cran=0, jal=lambda c, i: .7, volet=0, tir=0, poin=0, bar=0, came=0, fact=0, point=0, cloche=0, cliq=0, main=None, dirm=None, pince=0, roul=0, bl={}, nor=0, fy=-24, fd=0); g.update(k)
    tourner(DA, z=g['dalle']*.55); [placer(p, dx=-s*4*g['corne']) for p, s in CO]; tourner(OE, x=g['ox'], y=g['oz']); tourner(VI, z=g['vis_']); tourner(MR, x=g['mx'], z=g['mz']); tambour(g['cran']); jalousies(g['jal']); tourner(VO, z=g['volet']); placer(TI, dy=-g['tir']); placer(PC, dz=-g['poin']); tourner(BP, z=g['bar']); tourner(CM, z=-g['came']); tourner(TA[4], z=g['fact']); tourner(VP, z=g['point']); tourner(MT, z=g['cloche']); tourner(CQ, z=g['cliq'])
    petit(g['main'], g['dirm'], g['pince'], g['roul']); bras_lance(**g['bl']); noria(g['nor']); tiroir(g['fy'], g['fd'])
def repos(t):
    s = t*6; j = lambda c, i: .62+.16*onde(t, 2, .13*c-.05*i)*(1 if i != 4 else .4)+(.1 if c == 0 else -.06)
    cl = suite(s, [(0, 0), (4.05, 0), (4.17, 1), (4.35, 0), (6, 0)])
    etat(jal=j, ox=-4+3*onde(t, 1, .2)+suite(s, [(0, 0), (1.4, 0), (1.7, 9), (3., 9), (3.3, 0), (6, 0)]), oz=suite(s, [(0, 0), (1.4, 0), (1.75, -22), (2.9, -20), (3.3, 6), (4.4, 6), (4.9, 0), (6, 0)]), vis_=14*cl+2*onde(t, 1), mx=1.6*onde(t, 1, .4), mz=suite(s, [(0, 0), (1.5, 0), (2.2, 6), (3.2, 6), (4.2, 0), (6, 0)]),
        cran=suite(s, [(0, 0), (4.5, 0), (4.75, .5), (5.2, .46), (5.6, 0), (6, 0)]), main=A2+V3((.5*onde(t, 1), .4*onde(t, 2, .1), .7*onde(t, 1, .3))), dirm=(A3-A2)+V3((1.2*onde(t, 1, .1), .8*onde(t, 1, .4), 0)), pince=max(0, 9*onde(t, 3, .1))*(1 if .1 < t < .55 else .25*abs(math.sin(math.pi*t))), bl=dict(zs=.25*onde(t, 1, .6), el=90-1.2*onde(t, 1)), volet=4*onde(t, 1), cloche=0)
def travail(t):
    s = t*12
    # caisses
    fy = suite(s, [(0, -24), (1.8, -24), (2.75, 33), (2.8, 33), (3.2, -24), (4., -24), (4.4, 33), (4.55, 33), (5.4, -24), (12, -24)]); fd = suite(s, [(0, 0), (1.4, 0), (1.65, 1), (2.75, 1), (2.85, 0), (4.38, 0), (4.52, 1), (5.42, 1), (5.6, 0), (12, 0)]); nor = -CAS*rp(s, 3.25, 3.95) if s < 5.62 else 0.
    # bras-lance : monte, pivote replié, se tend, cherche, verrouille d'un coup de genou
    zs = suite(s, [(0, 0), (3.7, 0), (5.0, ZL-S.z), (10.7, ZL-S.z), (12, 0)]); az = suite(s, [(0, 0), (4.2, 0), (5.3, AZ1), (10.6, AZ1), (11.6, 0), (12, 0)]); D1 = 83.72; r0, r1 = rw, D1-3.2
    e = suite(s, [(0, 0), (5.2, 0), (6.1, 1), (10.02, 1), (10.7, 0), (12, 0)]); r = r0+(r1-r0)*e; dz = (W.z-S.z)*(1-e); ch = 0 if not 6.1 < s < 6.45 else .8*math.sin((s-6.1)/.35*4*math.pi)
    co = suite(s, [(0, 0), (6.62, 0), (6.76, 1), (9.86, 1), (9.98, 0), (12, 0)]); r += 3.2*co; dz += ch*.8+rebond(s, 6.76, .35, 9, 7)*(1 if s < 9.8 else 0)
    bl = dict(zs=zs, az=az+ch*.7, r=r, dz=dz, el=90-90*suite(s, [(0, 0), (4.3, 0), (5.2, 1), (10.6, 1), (11.4, 0), (12, 0)])+rebond(s, 6.76, 1.2, 8, 6)*(1 if s < 9.8 else 0), yaw=AZ1*suite(s, [(0, 0), (5.66, 0), (6.15, 1), (9.96, 1), (10.3, 0), (12, 0)]), bague=60*suite(s, [(0, 0), (6.45, 0), (6.6, 1), (9.84, 1), (9.96, 0), (12, 0)]))
    # main gauche : prend le livret, poinçonne deux fois, ouvre le pointeau en l'air (tringle), rend
    pl = V3((-57.5, -20, 118)); ph = V3((-56, -19, 134.2)); go = lambda a, b, c: V3(a).lerp(V3(b), c)
    kh = suite(s, [(0, 0), (6.9, 0), (7.4, 1), (9.4, 1), (10., 0), (12, 0)]); fr = max(0, math.sin(math.pi*min(1, max(0, (s-7.6)/.24))))+max(0, math.sin(math.pi*min(1, max(0, (s-8.5)/.24)))); kt = suite(s, [(0, 0), (.7, 0), (1.1, 1), (1.7, 1), (2.2, 0), (10.6, 0), (11., 1), (11.4, 1), (12, 0)])
    mn = go(go(A2, V3((-57, -28, 116.5)), kt), ph, kh)-V3((0, 0, 1.6*fr)); dm = go(go(A3-A2, V3((1, 6, -13)), kt), V3((0, 7.5, -11)), kh)
    ferme = suite(s, [(0, 0), (.9, 0), (1.2, 26), (1.6, 26), (2, 0), (7., 0), (7.4, 20), (9.4, 20), (9.8, 0), (10.8, 0), (11., 26), (11.4, 0), (12, 0)])
    act = suite(s, [(0, .75), (.5, .95), (6.6, .55), (6.9, .3), (8, .6), (10, .95), (12, .75)])
    etat(dalle=suite(s, [(0, 0), (.3, 1), (11.5, 1), (11.9, 0), (12, 0)])+rebond(s, .3, .12)*(1 if s < 3 else 0), corne=suite(s, [(0, 0), (.45, 0), (.9, 1), (11.1, 1), (11.5, 0), (12, 0)])+rebond(s, .9, .07)*(1 if s < 3 else 0),
        ox=suite(s, [(0, -4), (.4, 6), (1.1, -10), (1.6, 18), (5.2, 16), (6., 14), (7.2, 2), (9.8, -8), (10.4, 12), (11.4, -4), (12, -4)]), oz=suite(s, [(0, 0), (.4, -16), (1.1, -20), (1.6, 4), (5.2, 4), (6, 16), (7.2, -24), (8.6, -18), (9.8, 14), (10.4, 18), (11.4, -14), (12, 0)]), vis_=suite(s, [(0, 0), (6.5, 0), (6.7, 15), (6.95, -4), (9.8, -4), (12, 0)]),
        mx=suite(s, [(0, 0), (.6, -5), (1.6, -5), (5, 0), (7, 3), (10, -3), (12, 0)]), mz=suite(s, [(0, 0), (.6, 5), (6, 5), (7, -3), (11, 8), (12, 0)]), cran=suite(s, [(0, 0), (.55, 3.12), (.7, 3), (10.9, 3), (11.6, -.1), (11.8, 0), (12, 0)]), jal=lambda c, i: act+.1*onde(t, 9, .1*i+.3*c)*(1 if 6.7 < s < 10 else .25), volet=10*onde(t, 11)*(1 if 6.9 < s < 9.9 else 0),
        tir=8*suite(s, [(0, 0), (.5, 0), (.9, 1), (1.9, 1), (2.3, 0), (10.5, 0), (10.9, 1), (11.5, 1), (12, 0)]), poin=2.3*fr, bar=120*suite(s, [(0, 0), (8, 0), (8.25, 1), (9.3, 1), (9.6, 0), (12, 0)]), came=360*t, fact=360*rp(s, 6.95, 9.7), point=suite(s, [(0, 0), (6.8, 0), (7.1, 80), (8.2, 80), (8.4, 170), (9.2, 170), (9.4, 260), (9.8, 0), (12, 0)]),
        cloche=-suite(s, [(0, 0), (.02, 16), (.12, -3), (.3, 0), (5.6, 0), (5.7, 16), (5.8, -3), (6, 0), (9.8, 0), (9.9, 16), (10, -3), (10.2, 0), (12, 0)]), main=mn, dirm=dm, pince=ferme, bl=bl, nor=nor, fy=fy, fd=fd)
    # caisse morte : sort du client (y = -24), entre au berceau vide, descend d'une case ; caisse chargée : du berceau suivant au client
    yq = Y0-Rn; p0 = lambda y, z: (0-CX.x, y-CX.y, z-CX.z)
    if 1.5 <= s < 5.62: ym = fy-16.6 if s < 2.76 else 33-16.6; placer(CC, *p0(ym+.7, ZC+(nor if s >= 2.8 else 0)))
    if s < 5.62: yb = 0 if s < 4.45 else fy-33; placer(CB, 0, yb, nor)
def parle(t):
    s = t*4; v = abs(onde(t, 5.0, .0))*(.6+.4*onde(t, 2, .2)); v2 = max(0, onde(t, 7, .3))
    etat(jal=lambda c, i: .5+.38*math.sin(2*math.pi*(3*t-.09*i+.12*c))*(.6+.4*onde(t, 1)), volet=34*v, ox=-6+5*onde(t, 2, .1), oz=-14*onde(t, 1, .05)-4, vis_=-5+7*onde(t, 2, .35), mx=3*onde(t, 2), mz=5*onde(t, 1, .3), cran=suite(s, [(0, 0), (.9, 0), (1.05, 1.08), (1.2, 1), (1.7, 1), (1.85, 2.08), (2., 2), (3.2, 2), (3.7, -.05), (3.85, 0), (4, 0)]),
        main=A2+V3((3.4*onde(t, 1, .1)-1, -3.2+3*onde(t, 1, .85), 3.5+3.2*onde(t, 2, .1)))-V3((-1, -3.2, 3.5))*(1-math.sin(math.pi*t)**.5)*1., dirm=(A3-A2)+V3((3*onde(t, 1, .2), (-7+3*onde(t, 2))*math.sin(math.pi*t), 3*math.sin(math.pi*t))), pince=-10*math.sin(math.pi*t)+8*onde(t, 2)*math.sin(math.pi*t), roul=24*onde(t, 1)*math.sin(math.pi*t), bl=dict(zs=.3*onde(t, 1), el=90-2*onde(t, 2)))
cycle('repos', 6, repos); cycle('travail', 12, travail); cycle('parle', 4, parle)

# ================================================================ 15. ANCRES, VAPEUR, COLLISIONS
ancre('interaction', (0, -52, 4), -UY, action='recharge'); ancre('prise_vapeur', MB, -UY); ancre('prise_courant', (0, -24, ZC), -UY)
for i in range(4): ancre('file', (-122-78*i, -58-6*(i % 2), 0), (1, .1, 0), rang=i)
ancre('interaction', (-57, -64, 0), UY, action='parler'); ancre('assise', (52, -9, 20.4), -UY); ancre('accroche', (-81, 60, 176), -UX, objet='lanterne')
vapeur((45, 61, 62), (0, -.4, 1), .15, .04, .5, rythme=.12); vapeur((60, 10, 2), (0, -1, .5), .3, .2, .25, 'chaleur')
boite_col((-57, 33.5, 94), (46, 76, 188)); boite_col((0, 35, 94), (68, 70, 188)); boite_col((56, 33.5, 94), (48, 76, 188)); boite_col((0, -48, 2), (89, 84, 4)); boite_col((0, 32, 245), (100, 66, 110))
souder()
exporter(dict(titre='Mathurine, poste de recharge', resume='Ancienne Vannière boulonnée en façade : elle rend quatre minutes de vapeur et une caisse, et compte tout.', espece='postier', metier='recharge', fiche='docs/societe/personnages/le-postier.md', note='Cycle travail : la caisse morte apparaît dans la loge du client (y = -24 cm) à 1,5 s et la caisse chargée y disparaît à 5,6 s ; le client doit être en place.'), taille=(160, 0, 0))
