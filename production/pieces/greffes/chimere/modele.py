"""Chimère de ruelle (BES-CHI-RUELLE), la Réclame. Cotes en cm, avant vers -Y, sa droite = x négatif.
Forme : torse court d'affiches émaillées sur un bassin à deux peignes, jambe longue pliée (côté rigole) et jambe courte à genou inversé.
Masses : cuve au dos, tête étroite à un seul oeil, bras de trieur trop long fini en crochet, petit bras de porteur qui tient le seau à la galoche.
Asymétrie : tout ce qui travaille la glace est à droite (crochet, lanterne, sabot-ciseau), tout ce qui se vend ou se recharge à gauche.
Énergie : accumulateur au dos rempli par la bouche de collier volée, boîte de batterie au bassin, barillet visible au flanc de poitrine.
Geste : boite très bas sur la courte, casse la glace du ciseau et du crochet, frappe quatre longs deux brefs."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('chimere', 'creature', tol=.2)
import meca, anim
rad = math.radians; upd = lambda: bpy.context.view_layer.update()
LAI, LAM, CUI, FER, ACI, BLE, BLA, VER, ROU, BRO = 'laiton', 'laiton_mat', 'cuivre', 'fer_noir', 'acier', 'email_bleu', 'email_blanc', 'peinture_verte', 'peinture_rouge', 'bronze'

# ---- visserie, articulations, vérins et gaines allégés (budget de créature)
_G = {}
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    gros = r >= .5; c = (tete, rondelle and gros)
    if c not in _G:
        V = []; F = []; mi = []
        def rev(prof, k, m):
            b = len(V); V.extend((q*math.cos(t), q*math.sin(t), z) for q, z in prof for t in np.arange(k)*2*math.pi/k); F.extend([b+i*k+j, b+i*k+(j+1) % k, b+(i+1)*k+(j+1) % k, b+(i+1)*k+j] for i in range(len(prof)-1) for j in range(k)); F.append([b+(len(prof)-1)*k+j for j in range(k)]); mi.extend([m]*((len(prof)-1)*k+1))
        if c[1]: rev([(1.6,-.8), (1.45,.3)], 6, 0)
        rev([(1.2,.1 if c[1] else -1.2), (1.0,1.0)], 4 if tete == 'carree' else 6, 1)
        if tete != 'carree': q = len(V); V.extend([(-.8,-.16,1.06), (.8,-.16,1.06), (.8,.16,1.06), (-.8,.16,1.06)]); F.append([q,q+1,q+2,q+3]); mi.append(2)
        _G[c] = (np.array(V), F, mi)
    V, F, mi = _G[c]; o = maillage('Vis', V*r, F, None, lisse=40.); [o.data.materials.append(M[m]) for m in (FER, mat, 'trou')]; o.data.polygons.foreach_set('material_index', mi); o.matrix_world = repere(p, n, (p[0]*7+p[2]*13) % 3.1); return o
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    nn = Mx.to_3x3()@UZ; [vis(Mx@V3((R0*math.cos(a0+i*2*np.pi/n), R0*math.sin(a0+i*2*np.pi/n), z)), nn, r, mat, tete) for i in range(n)]
meca.vis = vis; meca.couronne_vis = couronne_vis
def rivets(P, N, r, mat=BRO, h=.6):
    B = np.array([(0,0,r*h)]+[(r*math.cos(t), r*math.sin(t), -r*.15) for t in np.arange(6)*math.pi/3]); V = []; F = []
    for i, (p, d) in enumerate(zip(P, N)): Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); V.append(B@Q.T+np.array(p)); F += [(i*7, i*7+1+k, i*7+1+(k+1) % 6) for k in range(6)]
    return maillage('Rivets', np.concatenate(V), F, mat, lisse=80.)
def rivets_ligne(a, b, n, pas, r, mat=BRO): a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [n]*k, r, mat)
def graisseur(p, n, r=.45): return tour('Graisseur', [(r,-.3*r), (r,.5*r), (r*.4,.9*r), (r*.7,2.*r), (0,2.4*r)], repere(p, n), LAI, 5)
def tourillon(p, axe, r, L, mat, gr=True):
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    tour('Moyeu', [(0,-h), (r*.72,-h), (r,-h+r*.2), (r,h-r*.2), (r*.72,h), (0,h)], repere(p, ax), mat, 12)
    for s in (1,-1):
        G = repere(p+ax*s*h, ax*s); tour('Axe', [(r*.4,-.1), (r*.36,r*.18), (0,r*.2)], G, ACI, 8); couronne_vis(G, r*.62, 3, max(.2, r*.1), 0.)
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.85, d, max(.35, r*.13))
def verin(p, q, D=4.4, tige=1.8, sortie=.45, mat='fer_noir', pivots=None):
    p, q = V3(p), V3(q); d = (q-p).normalized(); L = (q-p).length; r = D/2; b0 = r*.9; b1 = b0+(L-b0-r*1.1)*(1-sortie); F = repere(p, d); av = set(bpy.data.objects)
    tour('Fut', [(0,b0-r*.2), (r*1.15,b0), (r*1.15,b0+r*.4), (r,b0+r*.5), (r,b1-r*.6), (r*1.2,b1-r*.5), (r*1.2,b1), (r*.6,b1+r*.3)], F, mat, 10)
    tour('Presse_etoupe', [(r*.85,b1), (tige*.7,b1+r*.7), (tige*.4,b1+r*.72)], F, LAI, 6); ax = d.orthogonal().normalized(); ch = lambda c: tour('Chape', [(0,-r*.55), (r*.78,-r*.5), (r*.78,r*.5), (0,r*.55)], repere(c, ax), ACI, 8); ch(p)
    tour('Raccord', [(.5,-.2), (.5,.8), (.3,1.2), (0,1.2)], repere(p+d*(b0+r*.4)-UY*r, -UY), LAI, 6)
    corps = set(bpy.data.objects)-av; av = set(bpy.data.objects); barre('Tige', p+d*(b0+(b1-b0)*.3), q-d*r*.4, tige/2, 'acier_poli', .02, n=8); ch(q); tg = set(bpy.data.objects)-av
    if pivots: anim.viser(corps, pivots[0], p, pivots[1], q); anim.viser(tg, pivots[1], q, pivots[0], p)
def flexible(pts, r=.38, mat=FER, colliers=True):
    L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); P = lissage(pts, max(6, int(min(L/(r*3.2), 24)))*2+1)
    o = tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.2 if i % 2 else .9 for i in range(len(P))], n=6)
    if colliers: meca.collier(P[0], P[2]-P[0], r); meca.collier(P[-1], P[-3]-P[-1], r)
    return o
def mot(*a, **k): o = texte(*a, **k); o.data.resolution_u = 1; return o
def boule(nom, p, r, mat, n=8): return tour(nom, [(0,-r), (r*.7,-r*.7), (r,0), (r*.7,r*.7), (0,r)], repere(p, UZ), mat, n)
def anneau(nom, p, d, r, e, h, mat, n=20): return tour(nom, [(r-e,-h/2), (r,-h/2), (r,h/2), (r-e,h/2), (r-e,-h/2)], repere(p, d), mat, n)
def loft(nom, S, mat, lisse=50.):
    n = len(S[0]); F = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(len(S)-1) for j in range(n)]+[list(range(n))[::-1], [(len(S)-1)*n+j for j in range(n)]]
    return maillage(nom, [p for s in S for p in s], F, mat, lisse=lisse)
def superr(z, rx, ry, yc, n=24, k=3.2):
    g = lambda q: math.copysign(abs(q)**(2/k), q); return [V3((rx*g(math.sin(a)), yc-ry*g(math.cos(a)), z)) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
def lettres(t, p, x, n, h, mat=BLA): return mot(t, base3(p, x, n), h, mat, .05)

def affiche_(nom, p, x, n, w, h, lignes, coins=4, coupe=(0,0,0,0), mat=BLE, lis=True, eclats=True, k=0, prof=0.):
    """pan de tôle émaillée recoupé : bord replié blanc usé, rondelles de porcelaine, éclats d'émail, lettres coupées."""
    F = base3(p, x, n); c = coupe
    pts = [(-w/2+c[0], -h/2), (w/2-c[1], -h/2), (w/2, -h/2+c[1]), (w/2, h/2-c[2]), (w/2-c[2], h/2), (-w/2+c[3], h/2), (-w/2, h/2-c[3]), (-w/2, -h/2+c[0])]
    Q = [q for i, q in enumerate(pts) if math.dist(q, pts[i-1]) > .05]
    plaque(nom, [Q], .5, F, mat, .1)
    if lis:
        tuyau('Lisere', [F@V3((qx*(1-1.5/w), qy*(1-1.5/h), .28)) for qx, qy in Q+[Q[0]]], .16, BLA, lisse=False, n=4)
    for i, (t, s, dy, dx) in enumerate(lignes): mot(t, F@Matrix.Translation((dx, dy, .28)), s, BLA, .05)
    for i, (sx, sy) in enumerate(((-1,-1), (1,-1), (1,1), (-1,1))[:coins]):
        q = V3((sx*(w/2-1.7-max(c)*.4), sy*(h/2-1.7-max(c)*.4), .25))
        tour('Rondelle_porcelaine', [(1.05,-.1), (.95,.3), (.45,.4)], F@Matrix.Translation(q), 'porcelaine', 7)
        if prof: barre('Plot', F@q, F@(q-V3((0,0,prof))), .7, FER, n=6)
        vis(F@(q+V3((0,0,.5))), n, .42, (ACI, LAI, ACI, BRO)[(i+k) % 4], 'fendue', False)
    if eclats:
        for i, (ex, ey) in enumerate(((-.52, -.52), (.52, .52))):
            r = .9+((i*7+k*3) % 5)*.25; o = (ex*(w-2*r)*.96, ey*(h-2*r)*.96)
            poly = [(o[0]+r*(.6+.5*((j*5+i+k) % 3)/2)*math.cos(j*.9), o[1]+r*(.6+.4*((j*3+k) % 4)/3)*math.sin(j*.9)) for j in range(7)]
            plaque('Eclat', [poly], .08, F@Matrix.Translation((0, 0, .27+i*.004)), 'tole_rouillee', .0)

def moyeux(prefixe):
    for g in meca.ENGRENAGES:
        if g['o'].name.startswith(prefixe):
            A = g['M']; barre('Moyeu_roue', A@V3((0,0,-g['ep']*.6)), A@V3((0,0,g['ep']*.6)), g['m']*g['z']*.17, ACI, n=8)
# ================================================================ SQUELETTE
HL, AL = V3((-13, 1, 80)), V3((-17, 1, 23))      # longue jambe : hanche, cheville
HC, AC = V3((13, 1, 80)), V3((15, 0, 9.5))       # courte
KL = cinematique2(HL, AL, 40, 39, (0,-1,0)); KC = cinematique2(HC, AC, 37.4, 36, (0,1,0))
BASSIN = pivot('bassin', (0, 1, 84))
TORSE = pivot('torse', (0, 2, 91), BASSIN)
def jambe(n, H, K, A):
    c = pivot('cuisse_'+n, H, BASSIN); t = pivot('tibia_'+n, K, c); p = pivot('pied_'+n, A, t); return c, t, p
CL, TL, PL = jambe('longue', HL, KL, AL); CC, TC, PC = jambe('courte', HC, KC, AC)

# ================================================================ BASSIN à deux peignes
with pris(BASSIN):
    def trou(cx, cz, r, n=6): return [(cx+r*math.cos(-a), cz+r*math.sin(-a)) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
    contour = [(-18,-3.5), (-13,-7), (-7,-6), (-3,-3.5), (4,-3.5), (8,-6), (15,-7), (18,-2), (18,5), (13,6), (-12,6), (-18,4)]
    trous = [trou(-16.2+2.25*i, 3.4, .48, 5) for i in range(8)]+[trou(-15.1+2.25*i, -.2, .48) for i in range(3)]+[trou(3.6+3*i, 3.2, .56) for i in range(5)]+[trou(6+3*i, -.6, .56) for i in range(2)]
    for y, tr in ((-7.4, True), (9.4, False)):
        plaque('Peigne', [contour]+(trous if tr else []), .8, base3((0, y, 84), UX, -UY), ACI if tr else FER, .12)
    for i, x in enumerate((-12.6, -3.6, 5.4, 14.4)):      # quatre vis sur les trous communs
        vis((x, -7.85, 84+(1.2 if i % 2 else -2)), -UY, .9, (ACI, LAI, ACI, ACI)[i], ('fendue', 'carree')[i % 2])
    rivets_ligne((-11, -7.8, 89), (12, -7.8, 89), -UY, 1.8, .34, BRO)
    boite('Caisson', (0, 1, 84.5), (17, 15.5, 8), FER, .8)
    barre('Arbre_hanches', (-18.5, 1, 80), (18.5, 1, 80), 1.6, 'acier_poli')
    for x, m in ((-7.5, BRO), (7.5, BRO)): boite('Palier', (x, 1, 81.5), (2.4, 6, 6), m, .7); graisseur((x, -1.4, 84), (0,-.4,1), .55)
    tour('Pivot_taille', arrondir([(0,0), (8,0), (8,1.4), (6.2,1.8), (6.2,4.4), (7.4,4.8), (7.4,6), (0,6)], .3), repere((0,2,87.6), UZ), LAM, 24)
    couronne_vis(repere((0,2,93.5), UZ), 6.6, 8, .42, 0, ACI)
    # batterie nickel-fer au dos du bassin
    boite('Batterie', (2, 15.5, 80.5), (22, 9, 12), 'peinture_noire', .8)
    for x in (-6, 10): boite('Sangle', (x, 15.5, 80.5), (1.6, 9.6, 12.6), FER, .2)
    for i in range(6): tour('Bouchon', [(.9,0), (.9,.8), (0,1)], repere((-6+i*3.2, 15.5, 86.4), UZ), BRO, 8)
    for x, m in ((-4, ROU), (8, FER)):
        tour('Borne', [(1.1,0), (1.1,1.4), (.5,1.6), (.5,2.6), (0,2.6)], repere((x, 19, 86.4), UZ), LAI, 8)
        flexible([(x, 19, 88.5), (x*1.2, 17, 92.5), (x*.6, 11.5, 90.5), (x*.5, 8.6, 86)], .45, m)
    for x in (-7.5, 11): barre('Patte_batterie', (x*.8, 8, 83), (x, 12, 83), .9, FER)
    plaque_id((2, 20.05, 81), UY, [('SOUFFLEURS', 1.2), ('24 V', 1.4)], 10, 4.6)
    # burette pendue : entretien
    B = repere((17, -6, 73), UZ)
    tour('Burette', arrondir([(0,0), (2.4,0), (2.6,.6), (2.4,4.4), (.9,6), (.9,7), (0,7.2)], .3), B, CUI, 12)
    tuyau('Bec', [(17,-6,80), (18.4,-6.8,82.6), (21,-8,83.2)], .28, CUI, n=5)
    tuyau('Laniere', [(17,-6,80), (16.5,-7,83), (15.5,-7.8,85)], .28, FER, n=4)

# ================================================================ JAMBE LONGUE : porteur de série III, fourreau, sabot-ciseau
ex = V3((1, 0, 0))
with pris(CL):
    for d in (-3.6, 3.6): longeron(HL, KL, ex, 4.6, 3.8, 1.0, d, LAM, 3)
    tourillon(HL, ex, 5, 10, LAI)
    a, b = HL.lerp(KL, .18), HL.lerp(KL, .82); barre('Entretoise', a-ex*3.6, a+ex*3.6, .8, ACI); barre('Entretoise', b-ex*3.6, b+ex*3.6, .8, ACI)
    u = (KL-HL).normalized(); w = ex.cross(u).normalized(); w = w if w.z > 0 else -w
    flexible([HL+V3((0,3,4)), HL.lerp(KL,.4)+w*6, KL+w*5.5+V3((0,1,1))], .6, FER)
with pris(TL):
    for d in (-2.6, 2.6): longeron(KL, AL, ex, 3.8, 3.0, .9, d, LAI, 3)
    tourillon(KL, ex, 4.3, 9.4, LAM)
    # rotule forgée et jambière de tôle rouge, refaite
    v = (AL-KL).normalized(); nv = ex.cross(v).normalized(); nv = nv if nv.y < 0 else -nv
    F = base3(KL.lerp(AL, .48)+nv*3.6, ex, nv)
    plaque('Jambiere', [[(-3.6,-9), (3.6,-9), (4.2,6), (2,10), (-2,10), (-4.2,6)]], .7, F, ROU, .2)
    for s in (-1, 1):
        for q in (-7, 5): vis(F@V3((s*2.6, q, .4)), nv, .42, (ACI if s > 0 else LAI), 'fendue'); barre('Patte_j', F@V3((s*2.6, q, 0)), F@V3((s*2.6, q, -3.8)), .5, FER)
    lettres('III', F@V3((0, -1, .37)), ex, nv, 2.6)
with pris(PL):
    # cheville d'origine, chape, semelle de porteur, puis le fourreau de 120
    tourillon(AL, ex, 3.4, 8, LAM)
    for d in (-3.6, 3.6): plaque('Joue_pied', [[(-3.4,-6.5), (3.4,-6.5), (2.4,1), (-2.4,1)]], .8, base3((AL.x+d, AL.y, AL.z), UY, UX), FER, .15)
    boite('Semelle_origine', (AL.x, AL.y-.5, 15.5), (10, 13, 2.6), 'fonte', .7)
    for x in (-3.4, 3.4):
        for y in (-4.6, 3.6): vis((AL.x+x, AL.y+y, 16.9), UZ, .55, ACI, 'fendue')
    tour('Fourreau', arrondir([(0,3.2), (3.3,3.2), (3.3,4.2), (2.8,4.6), (2.8,12.6), (3.9,13), (3.9,14.4), (0,14.4)], .2), repere((AL.x, AL.y-.5, 0), UZ), ACI, 16)
    for k, z in enumerate((5.6, 8.0, 10.2)): anneau('Rayure', (AL.x, AL.y-.5, z), UZ, 2.9, .3, .22+k*.08, FER, 16)
    barre('Goupille', (AL.x-4.4, AL.y-.5, 11.4), (AL.x+4.4, AL.y-.5, 11.4), .55, LAI)
    tuyau('Anneau_goupille', [(AL.x-4.4, AL.y-.5, 11.4), (AL.x-5.2, AL.y-.5, 10.4), (AL.x-4.6, AL.y-.5, 9.4), (AL.x-3.6, AL.y-.5, 10)], .16, ACI, n=4)
    # ciseau à arête trempée, en travers
    plaque('Ciseau', [[(-6,0), (6,0), (5.2,1.6), (3.6,3.6), (-3.6,3.6), (-5.2,1.6)]], 1.2, base3((AL.x, AL.y-2.2, 0), UX, -UY), ACI, .0)
    boite('Arete', (AL.x, AL.y-2.2, .28), (12, .55, .56), 'acier_poli', .1)
    plaque('Talon', [[(-4,0), (4,0), (3,3.6), (-3,3.6)]], 1.0, base3((AL.x, AL.y+2.4, 0), UX, -UY), FER, .0)
    for x in (-2.4, 2.4): vis((AL.x+x, AL.y-2.85, 2.2), -UY, .42, FER)
verin(HL.lerp(KL,.2)+V3((0,6.8,1)), KL.lerp(AL,.3)+V3((0,5,1)), 4.2, 1.8, .42, FER, pivots=(CL, TL))
for p_, piv in ((HL.lerp(KL,.2), CL), (KL.lerp(AL,.3), TL)):
    with pris(piv): barre('Oreille', p_, p_+V3((0, 7 if piv == CL else 5.2, 1)), 1.1, FER)
verin(KL.lerp(AL,.3)+V3((0,-5.4,0)), V3((AL.x, AL.y-7, 17.4)), 3.0, 1.3, .4, ACI, pivots=(TL, PL))
with pris(TL): barre('Oreille', KL.lerp(AL,.3), KL.lerp(AL,.3)+V3((0,-5.6,0)), .9, FER)
with pris(PL): barre('Oreille', (AL.x, AL.y-4, 16), (AL.x, AL.y-7.2, 17.4), .9, FER)

# ================================================================ JAMBE COURTE : série VII, tubes verts, genou à l'envers, pied rond
with pris(CC):
    tourillon(HC, ex, 4.2, 8, BRO)
    u = (KC-HC).normalized()
    tuyau('Femur', [HC, KC], 2.9, VER, lisse=False, n=10)
    for t in (.2, .5, .83): anneau('Frette', HC.lerp(KC, t), u, 3.45, .7, 1.3, LAM, 14)
    conduite([HC+V3((3.2,-2,-2)), HC.lerp(KC,.45)+V3((4,-2,0)), KC+V3((4.6,-1,3))], .42, CUI)
with pris(TC):
    tourillon(KC, ex, 3.8, 8.6, LAI)
    u = (AC-KC).normalized()
    for d in (-2.1, 2.1): tuyau('Tibia', [KC+ex*d, AC+ex*d*.8], 1.25, ACI, lisse=False, n=8)
    for t in (.28, .66):
        c = KC.lerp(AC, t); boite('Bride_tibia', c, (7, 3.4, 2.2), VER, .5); vis(c+V3((0,-1.8,0)), -UY, .5, ACI, 'carree')
    boite('Plat_soude', KC.lerp(AC,.47)+V3((3.3,0,0)), (.7, 2.6, 13), 'tole_rouillee', .1, None)
with pris(PC):
    tourillon(AC, ex, 2.8, 6.6, BRO)
    tour('Pied_rond', arrondir([(0,0), (7,0), (7.6,.8), (7,2.2), (4,3.4), (2.4,5), (2.2,8.4), (0,8.4)], .3), repere((AC.x, AC.y-1, 0), UZ), 'fonte', 20)
    anneau('Cercle_pied', (AC.x, AC.y-1, 1.1), UZ, 7.75, .5, .9, BRO, 24)
    for i in range(6): a = rad(60*i+10); vis((AC.x+5.4*math.sin(a), AC.y-1-5.4*math.cos(a), 2.9), UZ, .5, (ACI, LAI)[i % 3 == 0], 'carree')
verin(HC.lerp(KC,.25)+V3((0,-5.6,0)), KC.lerp(AC,.34)+V3((0,-5,0)), 3.6, 1.5, .42, FER, pivots=(CC, TC))
with pris(CC): barre('Oreille', HC.lerp(KC,.25), HC.lerp(KC,.25)+V3((0,-5.8,0)), 1.0, FER)
with pris(TC): barre('Oreille', KC.lerp(AC,.34), KC.lerp(AC,.34)+V3((0,-5.2,0)), .9, FER)

# ================================================================ TORSE : caisson calorifugé, affiches, bouche de collier, barillet
with pris(TORSE):
    S = [(93, 8, 7, 1.5), (96, 13.5, 9.5, 1.5), (104, 14.8, 10.2, 1.5), (118, 17.6, 11, 1.5), (128, 17.8, 10.6, 1.8), (132, 14, 8.6, 2), (133.5, 7, 5, 2)]
    loft('Caisson_laitier', [superr(*s, n=28) for s in S], 'laine_laitier')
    for z, rx, ry in ((97.5, 14.3, 10.1), (128.6, 18, 10.9)): balayage('Nervure', superr(z, rx, ry, 1.6, 28), [(-.4,-.9), (.4,-.9), (.4,.9), (-.4,.9)], FER, UZ, True)
    # épaulière : traverse rivetée qui porte les deux bras
    boite('Traverse_epaules', (0, 2, 123), (40, 7, 6), FER, 1.2)
    rivets_ligne((-16, -1.45, 123), (-1, -1.45, 123), -UY, 2.2, .42, BRO)
    # pan de dos haut : LE 3
    affiche_('Pan_dos', (-3, 12.9, 118), -UX, UY, 24, 15, [('CORPS', 5.6, -.4, 0)], coupe=(0,3,0,2), k=1)
    barre('Cale', (-3, 9, 118), (-3, 12.8, 118), 1.4, FER)
    # devant, côté mur : le tarif entier de la Réclame, ce que les passants lisent
    affiche_('Pan_tarif', (10.6, -11.6, 102.8), V3((.96,.28,0)), V3((.28,-.96,0)), 18.5, 18, [('INJECTION', 2.3, 3.5, 0), ('1 TH', 7.6, -2.8, 0)], coupe=(2,0,0,1.5), k=2, eclats=False)
    for x in (6, 13): barre('Entretoise_pan', (x, -7, 99), (x, -11.6+(x-10.6)*.29, 99), 1.1, FER)
    # flanc droit : recoupe
    affiche_('Pan_droit', (-18.6, 3, 108), -UY, -UX, 15, 17, [('AVANT', 3.6, 2.4, -.4), ('LE', 4.4, -3.6, 1.2)], coupe=(0,0,3,0), k=3)
    for z in (102, 115): barre('Entretoise_pan', (-13.5, 3, z), (-18.5, 3, z), 1.1, FER)
    # poitrine : bandeau coupé
    affiche_('Pan_poitrine', (-5, -10.9, 124), UX, -UY, 28.5, 9.6, [('VOTRE CORPS', 2.5, 1.9, 0), ('EST CONT', 2.9, -2.0, -.3)], coupe=(0,2.6,0,0), k=0, prof=3.8, eclats=False)
    # remontage : la marche arme le barillet (K-E14), trois étages de laiton sous un capot ouvert
    Fh = base3((-7.0, -9.8, 108), UX, -UY)
    plaque('Fond_barillet', [rectangle(15.6, 20.4, 2)], 2.0, Fh, 'peinture_noire', .2)
    plaque('Cadre_hublot', [rectangle(17.2, 22.0, 3.4), rectangle(14.8, 19.6, 2.4)[::-1]], 2.8, Fh@Matrix.Translation((0,0,1.0)), LAI, .35)
    for sx, sy in ((-1,-1), (1,-1), (1,1), (-1,1), (-1,0), (0,-1)): vis(Fh@V3((sx*7.95, sy*10.35, 2.5)), -UY, .5, ACI if sx else LAI, 'fendue')
    train('Barillet', Fh@Matrix.Translation((1.8, 5.2, 1.5)), [(.2, 40, 14, rad(-125)), (.2, 36, 12, rad(-55)), (.2, 28, 14, rad(-162))], .025, (LAI, CUI, LAI), ep=.75, pas_z=1.1)
    moyeux('Barillet')
    tuyau('Spiral', [Fh@V3((1.8+r*math.cos(t), 5.2+r*math.sin(t), 2.3)) for t, r in ((t, .25+t*.09) for t in np.linspace(0, 15, 24))], .15, 'acier_poli', lisse=False, n=4)
    boite('Pont_barillet', Fh@V3((0, -8.9, 1.6)), (15, 1.0, 1.4), FER, .3)
    lampe(Fh@V3((-3,0,6)), 7, (1., .6, .25), 1.4)

    # BOUCHE DE COLLIER, à gauche de la poitrine
    P = V3((11.5, -10, 117))
    tour('Siege', arrondir([(0,0), (4.4,0), (4.4,1.2), (3.2,1.6), (3.2,4.2), (3.8,4.6), (3.8,5.8), (1.2,5.8), (1.2,3.4), (0,3.4)], .2), repere(P, -UY), LAI, 18)
    couronne_vis(repere(P+V3((0,-1.2,0)), -UY), 3.8, 4, .4, 0, ACI)
    tour('Clapet', [(1.15,3.4), (1.0,4.4), (0,4.9)], repere(P, -UY), BRO, 10)
    for i in range(9):        # croûte de tartre blanche
        a = i*2.4; r = 3.6+(i % 3)*.3; boule('Tartre', P+V3((r*math.cos(a)*.95, -5.6+(i % 4)*.35, r*math.sin(a))) if i < 7 else P+V3(((i-9)*.8, -1.6, -4.2-(i % 3)*1.1)), .45+(i % 4)*.14, 'porcelaine', 6)
    conduite([P+V3((2,-2.4,2.4)), (16.5,-12.4,121.4), (17.6,-9,127), (14,-6,132.5)], .65, CUI)
    cadran(base3((10.2, -13.2, 126.2), UX, -UY), 3.6, 20, 12, 10, 10, animer=(.05, 1.8))
    barre('Fond_cadran', (10.2, -12.9, 126.2), (10.2, -13.35, 126.2), 3.9, LAI, n=10)
    barre('Patte_cadran', (10.2, -7, 126.2), (10.2, -14.45, 126.2), 1.1, FER)
    conduite([(10.2,-12.2,123), (11,-12,121), (11.4,-11.4,119.5)], .55, LAI)
    # purge sous la bouche
    conduite([P+V3((0,-2,-3)), (11.8,-13.4,113), (14.4,-13,111.6)], .45, CUI, coude=1.6)
    robinet((11.7,-13.2,113.4), (0,0,1), (.3,-1,0), .8, LAI)
    vapeur((14.6, -13, 111), (.3,-.4,-1), .35, .03, .4, genre='goutte', rythme=.5)
    plaque_id((9.6, -8.25, 86.6), -UY, [('LA RÉCLAME', 1.15), ('N° 92-4417', .95)], 9, 3.6)

    # CUVE dorsale (accumulateur récupéré), virole refaite
    cx, cy = 1.0, 18.5
    tour('Cuve', arrondir([(0,93), (4,93.4), (7.2,95), (8,97), (8,133), (7.2,135.4), (4,137), (0,137.4)], .3), repere((cx, cy, 0), UZ), 'tole', 24)
    for z, m in ((99, FER), (113, BRO), (131, FER)):
        anneau('Virole', (cx, cy, z), UZ, 8.55, .9, 2.2, m, 22)
        A_ = np.linspace(.2, 2*math.pi+.2, 13, endpoint=False); rivets([V3((cx+8.5*math.cos(a), cy+8.5*math.sin(a), z)) for a in A_], [V3((math.cos(a), math.sin(a), 0)) for a in A_], .42, LAM)
    for z in (101, 126): boite('Berceau', (cx, 11.5, z), (12, 5, 2.6), FER, .5)
    plaque_id((cx, cy+8.6, 120), UY, [('PROPRIÉTÉ DE', 1.0), ('LA FONDERIE', 1.0)], 9.4, 3.8)
    boite('Semelle_matricule', (cx, cy+8.1, 120), (6, .9, 2.4), FER, .15)
    # soupape à levier et poids
    tour('Soupape', arrondir([(1.8,0), (1.8,2), (1.2,2.4), (1.2,4), (0,4.4)], .2), repere((cx-3, cy, 136), UZ), LAI, 10)
    barre('Levier_soupape', (cx-3, cy, 140.4), (cx+6.5, cy+1, 141), .45, ACI); boule('Poids_soupape', (cx+6.8, cy+1, 141), 1.6, 'fonte')
    barre('Fourche', (cx+1, cy+.4, 136.6), (cx+1, cy+.4, 140.8), .5, FER)
    vapeur((cx-3, cy, 141), (0, .2, 1), .2, .05, .7, rythme=.25)
    # échappement : tuyère coudée par-dessus l'épaule droite
    conduite([(cx-5, cy, 133), (-11, 20, 135), (-12.5, 19, 141)], 1.3, CUI, coude=3)
    cheminee((-12.5, 19, 140), 17, 2.4, 'tole_rouillee', 2)
    vapeur((-12.5, 19, 158), (0,.1,1), .5, .08, 1.0, rythme=.45)
    # prise vapeur vers les huiles : pompe et conduites
    conduite([(14,-6,132.5), (13,6,134), (7,14,134), (cx+4, cy, 134)], .65, CUI)
    tour('Pompe', arrondir([(0,0), (3.2,0), (3.2,7), (2.2,7.6), (2.2,9), (0,9)], .25), repere((-9.5, 14, 94), UZ), BRO, 14)
    anneau('Bride_pompe', (-9.5,14,98), UZ, 3.8, .8, 1.0, FER, 14); barre('Patte_pompe', (-8, 10, 98), (-10, 14, 98), 1.1, FER)
    conduite([(-9.5,14,94), (-9,13,90.5), (-6,10,92)], .5, LAI)
    flexible([(-9.5,14,103), (-17,12,112), (-20,6,120)], .7, FER)
    flexible([(-9.5,14,103), (8,11,104), (18,6,115)], .55, FER)
    # carré de remontage, et l'écrou au fil (aplomb)
    boite('Carre_remontage', (-14.6, 6, 96.6), (3, 2.4, 2.4), LAI, .2)
    # col
    tour('Col_base', arrondir([(0,0), (6,0), (6,1.2), (4.4,2), (4.4,3.2), (0,3.2)], .25), repere((0,-1,132.4), UZ), FER, 20)
    couronne_vis(repere((0,-1,133.7), UZ), 5.2, 6, .38, 0, LAI)

# pans bas qui battent
PANS = []
for i, (x, y, w, h, t, m) in enumerate(((-9.5, -10.6, 10.4, 11, 'LE 3', BLE), (15.2, 6, 9, 13, 'FROI', BLE))):
    n_ = -UY if i == 0 else UX; xx = UX if i == 0 else UY
    pv = pivot(f'pan_{i}', (x, y, 95.5) if i == 0 else (17.4, 6, 98.6), TORSE, xx); PANS.append(pv)
    with pris(pv):
        if i == 0:
            barre('Tringle', (x-5.5, y, 95.5), (x+5.5, y, 95.5), .45, ACI)
            for s in (-3.4, 3.4): anneau('Charniere', (x+s, y, 95.5), UX, 1.0, .5, 1.6, BRO, 8)
            affiche_('Pan_bas', (x, y-.3, 89.6), xx, n_, w, h, [(t, 3.6, -.5, 0)], coins=2, coupe=(2.5,0,0,0), mat=m, k=2, eclats=True)
        else:
            barre('Tringle', (17.4, y-5.5, 98.6), (17.4, y+5.5, 98.6), .45, ACI)
            affiche_('Pan_bas', (17.7, y, 92), xx, n_, w, h, [(t, 2.6, 1, 0)], coins=2, coupe=(0,2.5,0,0), mat=m, k=1)
    if i == 0:
        with pris(TORSE):
            for s in (-5.2, 5.2): barre('Support_tringle', (x+s, y, 95.5), (x+s*.8, -7, 97), .7, FER)
    else:
        with pris(TORSE):
            for s in (-5.2, 5.2): barre('Support_tringle', (17.4, y+s, 98.6), (11.5, y+s*.6, 99), .7, FER)

# ================================================================ TÊTE : un seul oeil, l'autre bouché, diaphragme, sifflet
TETE = pivot('tete', (0, -2, 137), TORSE)
with pris(TETE):
    barre('Axe_cou', (0, -1.6, 134.5), (0, -2.4, 146), 1.6, 'acier_poli')
    for k in range(4): anneau('Soufflet_cou', (0, -1.8-k*.14, 137.2+k*1.9), UZ, 3.1-(k % 2)*.4, 1.6, 1.1, 'toile', 14)
    for s in (-1, 1): tuyau('Cable_cou', [(s*4, 0, 134.5), (s*3.6, -.5, 140), (s*5.2, -2, 147)], .3, ACI, n=4)
    # crâne : cloche de tôle d'une trieuse
    S = [(145, 4.5, 4.5, -2.5), (146.6, 8, 8, -2.5), (153, 8.6, 8.8, -2.3), (162, 8, 8.4, -2), (167, 6, 6.6, -1.8), (169.4, 2.6, 3, -1.6)]
    loft('Crane', [superr(*s, n=24, k=2.6) for s in S], 'tole')
    balayage('Jonc', superr(147.4, 8.75, 8.75, -2.5, 24, 2.6), [(-.35,-.8), (.35,-.8), (.35,.8), (-.35,.8)], LAI, UZ, True)
    # visage : plaque d'émail blanc, haute et étroite, fendue
    Fv = base3((0, -11.6, 156.5), UX, -UY)
    vis_c = [(-6.4,-10.5), (-2.2,-12.6), (2.6,-12.6), (6,-9), (7.2,2), (6.2,8.6), (2.4,11.4), (-3.4,11), (-7,7)]
    plaque('Face', [vis_c], 1.3, Fv, BLA, .4)
    tuyau('Sertissage', [Fv@V3((x, y, .55)) for x, y in vis_c+[vis_c[0]]], .42, LAM, lisse=False, n=6)
    for x, y in ((-5.4,-9.2), (5.0,-8), (5.8,6.2), (-5.8,6.4), (.2,10.2)): vis(Fv@V3((x, y, .75)), -UY, .42, ACI, 'fendue', False)
    boite('Fixation_face', (0, -10.6, 156), (7, 2.2, 14), FER, .5)
    # l'oeil vivant, à droite (côté rigole)
    O = V3((-2.6, -12, 158.6))
    tour('Orbite', arrondir([(4.5,-.4), (4.5,1.4), (3.9,2.0), (3.5,2.6), (2.9,2.6), (2.8,1.2), (2.6,.6)], .2), repere(O, -UY), LAI, 24)
    tour('Iris', [(2.9,.8), (1.55,1.0)], repere(O, -UY), 'peinture_noire', 24)
    tour('Pupille', [(1.75,.85), (1.0,1.45), (0,1.6)], repere(O, -UY), 'lampe', 16)
    tour('Verre_oeil', [(2.9,2.1), (2.0,2.7), (0,3.0)], repere(O, -UY), 'verre', 20)
    couronne_vis(repere(O+V3((0,-1.5,0)), -UY), 4.15, 6, .3, 0, ACI)
    lampe(O+V3((0,-4,0)), 3, (1., .66, .3), 1.0, (0,-1,-.3), 100)
    ancre('regard', O+V3((0,-3,0)), (0,-1,-.15))
    # l'autre oeil : bouché d'une pièce de fer rivetée, et son larmier d'huile
    Q = V3((3.6, -12.4, 157.4))
    tour('Bouchon_oeil', arrondir([(0,.0), (2.5,0), (2.5,.6), (1.8,.9), (0,.9)], .2), repere(Q, -UY), 'tole_rouillee', 14)
    rivets([Q+V3((1.7*math.cos(a), -.8, 1.7*math.sin(a))) for a in (.6, 2.2, 3.8, 5.4)], [-UY]*4, .42, BRO)
    barre('Barrette', Q+V3((-2.3,-1.1,-.9)), Q+V3((2.3,-1.1,1.1)), .34, ACI)
    tuyau('Coulure', [(3.8,-12.35,154.8), (4,-12.33,151.5), (3.7,-12.33,149)], .14, 'bitume', n=4)
    lettres('92', Fv@V3((3.1, 7.2, .7)), UX, -UY, 2.3, 'encre')
    # diaphragme : boîte et volets
    boite('Boite_voix', (-.2, -12.6, 148.4), (7.6, 1.6, 6), FER, .4)
    anneau('Cadre_voix', (-.2, -13.3, 148.4), UY, 3.5, .7, 1.0, BRO, 20)
    # joues : charnières et conduit acoustique
    tour('Pavillon', arrondir([(1.4,0), (1.6,2), (3.4,4.4), (3.0,4.4), (1.2,2.4)], .2), repere((8, -2, 154), (1,-.25,.1)), LAI, 16)
    barre('Fond_pavillon', (8, -2, 154), (10.4, -2.6, 154.3), 1.3, FER)
    tourillon((-8.9, -2, 154), UX, 2.8, 2.6, BRO)
    # sifflet et mollette à gauche, sommet asymétrique
    tour('Sifflet', arrondir([(1.1,0), (1.1,3), (1.9,3.4), (1.9,8), (.6,9), (.6,10), (0,10.2)], .2), repere((3.8, 1, 166.6), (.14,.12,1)), LAI, 12)
    barre('Fente_sifflet', (4.3, -.6, 171.4), (5.6, -.3, 171.4), .35, 'trou')
    conduite([(4, 3, 168.4), (6, 8, 162), (2, 8.5, 150), (1, 4, 141), (0, 0, 138)], .38, CUI)
    vapeur((5, 1.8, 177), (0,0,1), .25, .03, .8, rythme=.12)
    # calotte : un coin d'affiche vissé de travers, et couture rivetée
    affiche_('Calotte', (-2.6, -1.2, 169.4), V3((1,.2,.12)), V3((-.14,-.06,1)), 9.4, 8, [], coins=4, coupe=(3,0,2,0), lis=False, k=3, prof=2.6)
    A_ = np.linspace(.35, math.pi-.35, 7); rivets([V3((8.6*math.cos(a), -2.3, 150+17*math.sin(a)**.8)) for a in A_], [V3((math.cos(a), 0, math.sin(a))) for a in A_], .4, BRO)
    plaque_id((0, 6.4, 160), UY, [('TRIEUSE 6', 1.0)], 7, 2.6)
    boite('Trappe_nuque', (0, 6.3, 153), (8.4, .9, 9), LAM, .3)
    for z in (150.6, 153, 155.4): boite('Ouie', (0, 6.9, z), (6, .7, 1.0), 'trou', .15)
    for x in (-3.4, 3.4):
        for z in (149.6, 156.4): vis((x, 6.8, z), UY, .42, ACI, 'fendue', False)
# volet de paupière et lames de voix
VOLET = pivot('paupiere', (-2.6, -14.4, 163), TETE, UX, UY)
with pris(VOLET):
    Fp = base3((-2.6, -14.9, 162.7), UX, -UY)
    plaque('Paupiere', [[(-4.6,.6), (4.6,.6), (4.4,-1.2), (2.6,-2.4), (-2.6,-2.4), (-4.4,-1.2)]], .5, Fp, FER, .12)
    barre('Axe_paupiere', (-8, -14.4, 163), (2.8, -14.4, 163), .45, ACI)
    for x in (-5.4, .2): vis((x, -15.2, 162.6), -UY, .3, LAI)
with pris(TETE):
    for x in (-7.8, 2.6): barre('Patte_paupiere', (x, -10, 162), (x, -14.4, 163), .55, FER)
LAMES = []
for i, z in enumerate((146.6, 148.4, 150.2)):
    pv = pivot(f'lame_{i}', (-.2, -13.7, z+.5), TETE, UX, UY); LAMES.append(pv)
    with pris(pv): boite('Lame', (-.2, -13.8, z), (5.6, .35, 1.3), LAM, .1)

# ================================================================ BRAS LONG : épaule de porteur, avant-bras de trieur, poignet à arbre double, crochet
SL, EL, WL = V3((-23, 1.5, 122)), V3((-33, 4, 93)), V3((-36.5, -5, 69))
EPL = pivot('epaule_longue', SL, TORSE); COL = pivot('coude_long', EL, EPL); POI = pivot('poignet', WL, COL)
with pris(TORSE):
    tourillon(SL+V3((2,0,0)), UX, 4.6, 6, FER)
with pris(EPL):
    tourillon(SL, UY, 4.6, 8, LAM)
    for d in (-3, 3): longeron(SL, EL, UY, 3.8, 3.0, .9, d, FER, 3)
    # spallière : couvercle de chaudron
    tour('Spalliere', arrondir([(0,6.8), (3.6,6.2), (6.4,4), (7.2,1.6), (6.6,1.4), (5.8,3.4), (3.2,5.4), (0,6)], .2), repere(SL+V3((-.6,0,.4)), (-.45,0,1)), ROU, 22)
    barre('Goujon', SL, SL+V3((-.45,0,1)).normalized()*6.4+V3((-.6,0,.4)), 1.0, FER)
    a = SL.lerp(EL, .5); barre('Entretoise', a-UY*3, a+UY*3, .8, ACI)
with pris(COL):
    tourillon(EL, UY, 3.6, 7.6, BRO)
    for d in (-1.9, 1.9):
        tuyau('Radius', [EL+V3((0,d,0)), WL+V3((-.6,d*.8,2))], .95, 'acier_poli', lisse=False, n=8)
    for t in (.28, .7): c = EL.lerp(WL+V3((-.6,0,2)), t); boite('Manchon', c, (3.6, 6.4, 2.4), LAI, .6); vis(c+V3((-1.9,0,0)), -UX, .48, ACI, 'fendue')
    u = (WL-EL).normalized()
    ressort(EL.lerp(WL,.34)+V3((.4,0,0)), EL.lerp(WL,.66)+V3((.4,0,0)), 1.1, .25, 9, ACI)
    flexible([EL+V3((2,2,3)), EL.lerp(WL,.5)+V3((4,3,2)), WL+V3((1.5,2,4))], .55, FER)
verin((-18, 1.5, 108), SL.lerp(EL,.62)+V3((3,0,0)), 4, 1.7, .4, FER, pivots=(TORSE, EPL))
with pris(TORSE): barre('Ancre_verin', (-13, 1.5, 108), (-18.6, 1.5, 108), 1.3, FER)
with pris(EPL): barre('Oreille', SL.lerp(EL,.62), SL.lerp(EL,.62)+V3((3.4,0,0)), 1.0, FER)
verin(SL.lerp(EL,.4)+V3((0,6,0)), EL.lerp(WL,.34)+V3((0,5,0)), 3.2, 1.4, .42, ACI, pivots=(EPL, COL))
with pris(EPL): barre('Oreille', SL.lerp(EL,.4)+V3((0,3,0)), SL.lerp(EL,.4)+V3((0,6.2,0)), .9, FER)
with pris(COL): barre('Oreille', EL.lerp(WL,.34)+V3((0,1.6,0)), EL.lerp(WL,.34)+V3((0,5.2,0)), .9, FER)
with pris(POI):
    # carter en bride d'épaule : platine découpée côté corps, les quatre roues nues au-dehors
    boite('Bride_poignet', WL+V3((0,0,2)), (4.2, 7, 4), FER, .8)
    Cw = V3((-36.5, -5, 0)); W = Matrix.Translation(Cw)@Matrix.Rotation(rad(48), 4, 'Z')@Matrix.Translation(-Cw); Wr = W.to_3x3()
    Ga = W@base3((-39.6, -5.4, 67.5), (0,-1,0), (-1,0,0))
    axes, _ = train('Poignet', Ga, [(.2, 14, 42, rad(-92)), (.1, 20, 40, rad(-38))], .22, (LAI, LAM, CUI), ep=1.0, pas_z=1.2)
    moyeux('Poignet')
    Fc = W@base3((-37.8, -5.4, 67.5), (0,-1,0), (-1,0,0))
    plaque('Carter', [[(-4,2.6), (3.4,2.6), (5.6,-4), (7.2,-9), (4.4,-12), (-2.4,-9.4), (-4.6,-3)]], .9, Fc, FER, .25)
    for x, y in ((-3, 1.4), (2.6, 1.4), (-3.4,-3), (5.8,-9.4), (-1.6,-8.4)): vis(Fc@V3((x, y, .6)), Wr@-UX, .48, ACI, 'fendue')
    barre('Arbre_bride', W@V3((-37.8, -5.4, 67.5)), (-35, -5, 69.5), 1.5, ACI)
    q = [W.inverted()@A.translation for A in axes]
    for c in q: tour('Coussinet', [(1.5,-.3), (1.5,1.0), (.8,1.2)], repere(W@V3((-38.3, c.y, c.z)), Wr@-UX), BRO, 10)
    # patte avant des axes : un étrier de laiton
    tuyau('Etrier', [W@V3(v) for v in [(-38, q[0].y-.4, q[0].z+2.8), (-42.8, q[0].y, q[0].z+1.4), (-42.8, q[0].y, q[0].z), (-42.8, q[1].y, q[1].z), (-42.8, q[2].y, q[2].z), (-38, q[2].y-1, q[2].z-3)]], .55, LAI, lisse=False, n=8)
    for c in q: barre('Bout_arbre', W@V3((-42.4, c.y, c.z)), W@V3((-43.8, c.y, c.z)), .75, LAI)
    # crochet forgé de 22 cm, poli à l'intérieur
    o = W@V3((-39.5, q[2].y, q[2].z-2.6))
    barre('Queue_crochet', W@V3((-38.4, q[2].y, q[2].z)), (o.x, o.y, o.z-1), 1.5, FER)
    anneau('Virole_crochet', o+V3((0,0,-2)), UZ, 2.1, .9, 2.4, BRO, 12)
    H_ = [o+V3((0,0,-1)), o+V3((0,.4,-9)), o+V3((0,-.6,-15)), o+V3((0,-4,-19.2)), o+V3((0,-9,-19.6)), o+V3((0,-12,-16)), o+V3((0,-11.6,-11.4))]
    P_ = lissage(H_, 26); tuyau('Crochet', P_, 1.6, FER, lisse=False, rayons=[1.0 if i < 18 else max(.12, 1.0-(i-17)*.11) for i in range(len(P_))], n=10)
    tuyau('Poli', [p+(o+V3((0,-5,-12))-p).normalized()*1.25 for p in P_[10:23]], .55, 'acier_poli', lisse=False, n=6)
    graisseur(W@V3((-37.8, -2, 70.6)), (0,.3,1), .5)
    PointeC = o+V3((0,-11.6,-11.4))
    ancre('main', o+V3((0,-6,-17)), (0,-1,0), cote='droite')

# ================================================================ PETIT BRAS : porteur, pince à trois doigts, seau et galoche
SC, EC, WC = V3((23.5, 3.5, 121)), V3((33, 9, 101)), V3((33, -7, 89))
EPC = pivot('epaule_courte', SC, TORSE); COC = pivot('coude_court', EC, EPC); SEAU = pivot('seau', (33, -9, 83), COC)
with pris(EPC):
    tourillon(SC, UX, 3.6, 7, BRO)
    boite('Coiffe', SC+V3((.4,0,3.6)), (7.4, 8, 2.4), VER, 1.0)
    for d in (-1.7, 1.7): tuyau('Humerus', [SC+V3((d,0,0)), EC+V3((d,0,0))], 1.1, LAM, lisse=False, n=8)
    boite('Manchon', SC.lerp(EC,.5), (6, 3.2, 3), FER, .6)
with pris(COC):
    tourillon(EC, UX, 3.0, 6.6, LAM)
    tuyau('Avant_bras', [EC, WC+V3((0,.6,0))], 2.2, FER, lisse=False, n=10)
    for t in (.3, .72): anneau('Bague', EC.lerp(WC,t), WC-EC, 2.7, .7, 1.4, CUI, 14)
    boite('Paume', WC+V3((0,-1.4,0)), (5.6, 3.4, 4), BRO, .9)
    for x, s in ((-1.8, 0), (1.8, 0), (0, 1)):
        pts = [WC+V3((x,-2,1.4)), WC+V3((x,-4.4,1.0)), WC+V3((x,-5,-2)), WC+V3((x,-3.2,-3.4))] if not s else [WC+V3((x,-.4,-1.6)), WC+V3((x,-.8,-4)), WC+V3((x,-2.6,-4.4))]
        tuyau('Doigt', pts, .8, ACI, lisse=False, n=7)
        for p_ in pts[1:-1]: boule('Phalange', p_, 1.0, LAI, 8)
    for y in (-3,): vis(WC+V3((0,y-.1,.6)), -UY, .55, ACI)
    ancre('main', WC+V3((0,-4,-2)), (0,-1,0), cote='gauche')
verin((17, 1.5, 107), SC.lerp(EC,.7)+V3((-.5,3.6,0)), 3.2, 1.4, .42, ACI, pivots=(TORSE, EPC))
with pris(TORSE): barre('Ancre_verin', (13, 1.5, 107), (17.6, 1.5, 107), 1.1, FER)
with pris(EPC): barre('Oreille', SC.lerp(EC,.7), SC.lerp(EC,.7)+V3((-.6,4,0)), .9, FER)
with pris(SEAU):
    c = V3((33, -10, -3))
    tuyau('Anse', [c+V3((-8.6,0,76)), c+V3((-6,0,84)), c+V3((0,0,89.4)), c+V3((6,0,84)), c+V3((8.6,0,76))], .55, ACI, n=7)
    tour('Seau', [(0,61), (6.8,61), (7.2,61.6), (9.2,77.6), (9.7,78), (9.2,78.6), (8.6,77.6), (6.6,62.2), (0,62.2)], repere(c, UZ), 'zinc', 24)
    for z, r in ((64, 7.75), (72, 8.8)): anneau('Cercle_seau', c+V3((0,0,z)), UZ, r, .45, 1.0, FER, 24)
    for s in (-1, 1): vis(c+V3((s*9.0, 0, 76)), (s,0,0), .7, BRO)
    lettres('1,5 TH', c+V3((0,-8.03,69)), UX, (0,-1,-.125), 2.6, 'encre')
    # la galoche de 120 : semelle de fonte, sangles de maille, debout dans le seau
    G = base3(c+V3((-.6, .6, 76.5)), V3((1,.1,.22)), V3((.05,-1,.1)))
    plaque('Galoche', [[(-6,-12), (5,-12), (6,-8), (4,-6), (3.6,4), (5.4,6), (4.6,9), (-5,9), (-6,5), (-4,3), (-4.4,-6), (-6.4,-8)]], 3.6, G, 'fonte', .7)
    boite('Arete_galoche', (0, 9.6, 0), (9.6, 1.4, 4), ACI, .3, G)
    for y in (-2, 2.8):
        tuyau('Sangle', [G@V3((x, y, z)) for x, z in ((-4.2,0), (-3.4,3), (0,4.2), (3.4,3), (4.2,0))], .7, 'mailles', n=6)
        boite('Boucle', (3.4, y, 3), (1.6, 2.2, 1.2), LAI, .2, G)
    for x in (-2.6, 2.2): vis(G@V3((x, 7.4, 1.9)), G.to_3x3()@UZ, .6, ACI, 'fendue')

# ================================================================ LANTERNE DE GENOU (sur la jambe longue)
LP = V3((-27, -9, 25))
with pris(TL):
    a = KL.lerp(AL,.66); conduite([a+V3((-2.6,0,0)), V3((-24.5,a.y-2,31)), LP+V3((0,0,7.6))], .65, FER, ecrous=False)
    flexible([KL+V3((-4,3,0)), a+V3((-4.4,1,1)), V3((-25.4,-8,33.2))], .28, 'toile', False)
    tour('Chapeau', arrondir([(0,4.2), (1.4,4), (4.6,5.0), (4.4,5.8), (1.6,6.8), (0,7.8)], .2), repere(LP, UZ), LAI, 16)
    tour('Socle_lant', arrondir([(0,-6.2), (3.4,-6), (4.4,-4.8), (4.4,-4), (0,-4)], .2), repere(LP, UZ), LAI, 16)
    tour('Verre_lant', [(3.3,-4), (3.6,0), (3.3,4.4)], repere(LP, UZ), 'verre_ambre', 16)
    lampe_ampoule(LP+V3((0,0,-4.2)), UZ, 1.9, False, FER, 28, portee=4.5)
    barre('Tige_lampe', LP+V3((0,0,-5)), LP+V3((0,0,-1.5)), 1.1, FER)
    for a_ in (.4, 2.0, 3.55, 5.1): tuyau('Montant', [LP+V3((3.9*math.cos(a_), 3.9*math.sin(a_), -4.4)), LP+V3((4.1*math.cos(a_), 4.1*math.sin(a_), 4.8))], .32, FER, n=5, lisse=False)
VL = pivot('volet_lanterne', LP+V3((0,0,5)), TL, UZ)
with pris(VL):
    A_ = np.linspace(rad(150), rad(268), 9)
    loft('Volet', [[LP+V3((r*math.cos(a), r*math.sin(a), z)) for a, r in [(a, 4.8) for a in A_]+[(a, 4.45) for a in A_[::-1]]] for z in (-3.8, 4.4)], LAM, 30.)
    boule('Bouton', LP+V3((4.9*math.cos(rad(209)), 4.9*math.sin(rad(209)), 0)), .8, LAI, 8)

# ================================================================ ANCRES
ancre('prise_vapeur', (11.5, -16, 117), (0,-1,0), parent=TORSE)
ancre('prise_courant', (8, 20, 90), (0,1,0), parent=BASSIN)
ancre('interaction', (20, -16, 100), (0,-1,0), action='payer_chimere')

# ================================================================ CYCLES
TOUS = [BASSIN, TORSE, CL, TL, PL, CC, TC, PC, TETE, VOLET, VL, EPL, COL, POI, EPC, COC, SEAU]+PANS+LAMES
def bas(dx=0, dy=0, dz=0, ry=0, rz=0):
    placer(BASSIN, dx, dy, dz, ry=ry, rz=rz); upd()
    C = V3((0,1,84)); R = Matrix.Rotation(rad(ry), 3, 'Y')@Matrix.Rotation(rad(rz), 3, 'Z')
    return lambda H: C+R@(H-C)+V3((dx,dy,dz))
def jambes(h, fl=(0,0,0), fc=(0,0,0), tl=0., tc=0.):
    for (c, t, p, H, K, A, f, pli, inc) in ((CL, TL, PL, HL, KL, AL, fl, (0,-1,0), tl), (CC, TC, PC, HC, KC, AC, fc, (0,1,0), tc)):
        H1 = h(H); A1 = A+V3(f); K1 = cinematique2(H1, A1, (K-H).length, (A-K).length, pli); orienter(c, H, K, H1, K1); orienter(t, K, A, K1, A1)
        upd(); orienter(p, A, A+UY*10, A1, A1+V3((0, math.cos(rad(inc))*10, math.sin(rad(inc))*10)))
def reset():
    for p in TOUS: tourner(p)
    upd()
def lisse(a, b, t): x = min(1, max(0, (t-a)/(b-a))); return x*x*(3-2*x)
def fen(t, a, b, c, d): return lisse(a, b, t)*(1-lisse(c, d, t))

def repos(t):
    reset(); s = onde(t); h = bas(dx=1.6*s, dz=-.6-.6*onde(t,2), ry=1.6*s); jambes(h)
    tourner(TORSE, x=1.2*onde(t,2,.1), z=2.5*onde(t,1,.3)); 
    g = fen(t,.15,.25,.5,.6); tourner(TETE, z=-24*g+14*fen(t,.62,.7,.86,.95), x=7*g)
    tourner(VOLET, x=-45*(fen(t,.34,.36,.37,.39)+fen(t,.78,.8,.81,.83)))
    tourner(VL, z=-55*fen(t,.55,.6,.8,.85))
    for i, l in enumerate(LAMES): tourner(l, x=10*max(0, onde(t,4,i*.09)))
    tourner(EPL, x=2*onde(t,1,.2)); tourner(POI, x=4*onde(t,1,.5)); tourner(EPC, x=1.5*s); tourner(SEAU, x=2.5*onde(t,2,.4))
    for i, p in enumerate(PANS): tourner(p, x=1.5*onde(t,2,i*.3))
FOULEE, APPUI = 32., .62
def marche(t):
    reset(); c = math.cos(2*math.pi*(t-.31))
    h = bas(dx=-2.2*c, dz=-3.8+3*c, ry=13*c, rz=4*onde(t,1,.0))
    for (cu, ti, pi_, H, K, A, ph, pli, lv) in ((CL, TL, PL, HL, KL, AL, 0, (0,-1,0), 10), (CC, TC, PC, HC, KC, AC, .5, (0,1,0), 7)):
        H1 = h(H); patte(cu, ti, pi_, H, K, A, t+ph, FOULEE, lv, APPUI, pli, bassin=tuple(H1-H))
    tourner(TORSE, x=4+2.5*onde(t,2), y=-8.5*math.cos(2*math.pi*(t-.36))); upd()
    tourner(TETE, y=-3.5*math.cos(2*math.pi*(t-.42)), x=-3-2*onde(t,2,.12))
    tourner(EPL, x=-9*onde(t,1,.05)); tourner(COL, x=-6*max(0, onde(t,1,.15))); tourner(POI, x=7*onde(t,1,.3))
    tourner(EPC, x=6*onde(t,1,.5)); tourner(SEAU, x=9*onde(t,2,.22), y=6*c)
    tourner(VL, z=-55)
    for i, p in enumerate(PANS): tourner(p, x=(12 if i == 0 else 9)*max(0, onde(t,2,.15+i*.25)))
def travail(t):
    reset()
    leve = fen(t,.05,.3,.42,.5); choc = fen(t,.47,.5,.56,.7); arme = fen(t,.1,.42,.5,.57); coup = fen(t,.5,.58,.74,.95)
    h = bas(dx=3.5*leve-2*choc, dz=-3-4*choc, ry=4*leve-4*choc, rz=-6*coup)
    jambes(h, fl=(0, -7*fen(t,.05,.3,.75,.95), 15*leve), tl=16*leve)
    tourner(TORSE, x=7+10*coup-8*arme, y=-6*choc, z=-8*arme+6*coup); upd()
    tourner(EPL, x=-62*arme-26*coup, y=10*arme); tourner(COL, x=-40*arme-6*coup); tourner(POI, x=-24*arme+20*coup)
    tourner(TETE, x=12+8*coup-10*arme, z=-12); tourner(VOLET, x=-30*choc); tourner(VL, z=-58)
    tourner(EPC, x=10*arme-6*coup); tourner(SEAU, x=8*onde(t,2)*choc+4*arme)
    for i, p in enumerate(PANS): tourner(p, x=22*fen(t,.48,.56,.6,.8))
def parle(t):
    reset(); h = bas(dz=-1.5, ry=-2); jambes(h)
    # quatre coups longs, deux brefs : le crochet frappe la conduite
    coup = 0
    for a, l in ((.04,.11), (.19,.11), (.34,.11), (.49,.11), (.66,.05), (.75,.05)): coup = max(coup, fen(t, a, a+l*.7, a+l*.75, a+l))
    g = fen(t,0,.05,.82,.95)
    tourner(EPL, x=-30*g-6*coup); tourner(COL, x=-34*g-24*coup*g); tourner(POI, x=18*coup*g)
    tourner(TORSE, x=2*coup, z=-5*g); upd()
    tourner(TETE, x=-6*g+4*onde(t,3), z=10*g, y=7*onde(t,1))
    tourner(VOLET, x=-35*fen(t,.84,.87,.93,.97))
    for i, l in enumerate(LAMES): tourner(l, x=38*max(0, onde(t,7,i*.17))*g)
    tourner(VL, z=-55*(1 if coup > .5 else 0)); tourner(SEAU, x=2*onde(t,3))
def froid(t):
    reset(); s = onde(t); tr = onde(t,14)*.5*fen(t,.3,.4,.7,.8)
    h = bas(dy=1.5, dz=-11+.6*s, ry=1); jambes(h)
    tourner(TORSE, x=17+1.5*s, y=tr); upd()
    tourner(TETE, x=20+2*onde(t,1,.2), y=tr*2); tourner(VOLET, x=-52)
    tourner(EPL, x=-4, y=-9); tourner(COL, x=-48); tourner(POI, x=18)
    tourner(EPC, x=-12, y=5); tourner(COC, x=-20); tourner(SEAU, x=26)
    tourner(VL, z=2)
    for p in PANS: tourner(p, x=-2)
cycle('repos', 5.0, repos); cycle('marche', 1.15, marche, avance=FOULEE/APPUI/100); cycle('travail', 2.4, travail); cycle('parle', 3.2, parle); cycle('froid', 6.0, froid)

exporter(dict(titre='Chimère de ruelle', surnom='Caniveau', individu='la Réclame', metier='casseur de glace des rigoles', resume='Trois corps sur deux jambes inégales : crochet et lanterne côté rigole, seau et galoche côté mur.', fiche='docs/bestiaire/greffes-et-chimeres/chimeres-de-ruelle.md'), taille=(0, 0, 178), tolerer=('Graduation',))
