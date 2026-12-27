# Grue marcheuse « Aplomb », série III (BES-COL-GRUE) : quatre pylônes télescopiques, maison-contrepoids coulissante, mât haubané et flèche à 88 m.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from meca import _developpante
demarrer('grue_marcheuse', 'colosse', tol=.55)    # colosse vu à plusieurs mètres : écart de corde de 5 mm
rg = np.random.default_rng(52)

# ================= lots : fers carrés, pavés et rivets réunis en une pièce par matière (UV courtes)
class Lot:
    def __init__(s): s.d = {}
    def _add(s, mat, V, F, U):
        d = s.d.setdefault(mat, ([], [], [])); n = len(d[0]); d[0].extend(V); d[1].extend([[n+i for i in f] for f in F]); d[2].extend(U)
    def fer(s, a, b, r, mat='fer_noir', r2=None, haut=UZ):
        a, b = V3(a), V3(b); t = (b-a); L = t.length; t.normalize(); u = t.cross(haut if abs(t.dot(haut)) < .97 else UX).normalized(); v = t.cross(u); r2 = r2 or r; o = rg.uniform(0, 3)
        c = [(-1,-1), (1,-1), (1,1), (-1,1)]; V = [a+u*(i*r)+v*(j*r2) for i, j in c]+[b+u*(i*r)+v*(j*r2) for i, j in c]; l = min(L*.01, 20)
        s._add(mat, V, [(0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7), (3,2,1,0), (4,5,6,7)], [(o+i*r*.02, o+j*r2*.02) for i, j in c]+[(o+i*r*.02+l, o+j*r2*.02+.1) for i, j in c])
    def pave(s, c, dims, mat, Mx=None):
        h = [x/2 for x in dims]; c = V3(c); K = [(-1,-1,-1), (1,-1,-1), (1,1,-1), (-1,1,-1), (-1,-1,1), (1,-1,1), (1,1,1), (-1,1,1)]
        V = [c+V3((i*h[0], j*h[1], k*h[2])) for i, j, k in K]; V = [Mx@v for v in V] if Mx else V; o = rg.uniform(0, 3)
        s._add(mat, V, [(3,2,1,0), (4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], [(o+(i*h[0]+k*h[2]*.5)*.01, o+(j*h[1]+k*h[2])*.01) for i, j, k in K])
    def riv(s, p, n, r=4., mat='bronze'):
        p = V3(p); n = V3(n).normalized(); u = n.orthogonal().normalized(); v = n.cross(u); V = []
        for k in range(5): a = k*1.2566; V.append(p+(u*math.cos(a)+v*math.sin(a))*r-n*(r*.3))
        V.append(p+n*r*.75); s._add(mat, V, [(k, (k+1) % 5, 5) for k in range(5)], [(math.cos(k*1.2566)*.05, math.sin(k*1.2566)*.05) for k in range(5)]+[(0,0)])
    def ligne(s, a, b, n, pas, r=3.5, mat='bronze'):
        a, b = V3(a), V3(b); k = max(1, int((b-a).length/pas))
        for i in range(k+1): s.riv(a.lerp(b, (i+.5)/(k+1)), n, r, mat)
    def fin(s, nom):
        for mat, (V, F, U) in s.d.items():
            o = maillage(nom+'_'+mat, [tuple(v) for v in V], F, mat, np.array(U, float)%24, lisse=35.)
        s.d = {}

def interp(A, B, t): return [V3(a).lerp(V3(b), t) for a, b in zip(A, B)]
def treillis(L, A, B, n, rm, rd, mat='fer_noir', gousset=True, diag_mat=None, croix=False):
    """poutre à quatre membrures entre les sections A et B (4 points chacune, en tour)"""
    S = [interp(A, B, i/n) for i in range(n+1)]; dm = diag_mat or mat
    for k in range(4): L.fer(S[0][k], S[-1][k], rm, mat)
    for i in range(n+1):
        for k in range(4): L.fer(S[i][k], S[i][(k+1) % 4], rd*1.1, dm)
    for i in range(n):
        for k in range(4):
            j = (k+1) % 4; a, b = (S[i][k], S[i+1][j]) if (i+k) % 2 == 0 else (S[i][j], S[i+1][k]); L.fer(a, b, rd, dm)
            if croix: L.fer(S[i][j] if a == S[i][k] else S[i][k], S[i+1][k] if a == S[i][k] else S[i+1][j], rd*.8, dm)
    if gousset:
        for i in range(n+1):
            C = sum(S[i], V3())/4
            for k in range(4):
                for q in (1, -1):
                    p = S[i][k]; e = (S[i][(k+q) % 4]-p).normalized(); f = (S[i][(k-q) % 4]-p).normalized(); nn = -f
                    c = p+e*rm*2.4+nn*(rm*1.05)
                    M_ = base3(c, e, nn); L.pave((0,0,0), (rm*3.4, rm*3.6, 2.4), mat, M_)
                    for dx in (-1, 1): L.riv(c+e*dx*rm*.9+nn*1.2, nn, rm*.34)

def garde(L, pts, h=110., pas=180., ferme=False, mat='fer_noir', main='laiton_mat'):
    P = [V3(p) for p in pts]; P = P+[P[0]] if ferme else P
    for a, b in zip(P, P[1:]):
        k = max(1, int(round((b-a).length/pas)))
        for i in range(k+1): p = a.lerp(b, i/k); L.fer(p, p+UZ*h, 3.2, mat)
        L.fer(a+UZ*h, b+UZ*h, 4., main); L.fer(a+UZ*h*.55, b+UZ*h*.55, 2.6, mat); L.fer(a+UZ*7, b+UZ*7, 1.2, mat, 8)
def echelle_(L, a, b, n, larg=50., mat='fer_noir'):
    a, b, n = V3(a), V3(b), V3(n).normalized(); u = (b-a).normalized().cross(n).normalized(); l = (b-a).length
    for s in (-1, 1): L.fer(a+u*s*larg/2, b+u*s*larg/2, 3., mat)
    for i in range(int(l/32)+1): p = a.lerp(b, i*32/l); L.fer(p-u*larg/2, p+u*larg/2, 1.7, 'acier')
    for i in range(int(l/220)+1):
        p = a.lerp(b, min(1, (i*220+60)/l)); arc = [p+u*(larg*.62*math.cos(t))+n*(58*math.sin(t)) for t in np.linspace(0, math.pi, 6)]
        for c, d in zip(arc, arc[1:]): L.fer(c, d, 2., mat)
        L.fer(p-u*larg/2, p-u*larg/2-n*25, 2.4, mat); L.fer(p+u*larg/2, p+u*larg/2-n*25, 2.4, mat)
def caillebotis_(L, x0, x1, y0, y1, z, mat='plaque_sol'):
    nx = max(1, int((x1-x0)/260)); ny = max(1, int((y1-y0)/260))
    for i in range(nx):
        for j in range(ny):
            cx = x0+(x1-x0)*(i+.5)/nx; cy = y0+(y1-y0)*(j+.5)/ny; wx = (x1-x0)/nx-4; wy = (y1-y0)/ny-4
            L.pave((cx, cy, z-3), (wx, wy, 6), mat if rg.random() > .18 else 'tole_rouillee')
            for dx in (-1, 1):
                for dy in (-1, 1): L.riv((cx+dx*(wx/2-10), cy+dy*(wy/2-10), z), UZ, 3.2, 'acier')

def hublot(L, p, n, r, allume=True, mat='laiton'):
    F = repere(p, n); tour('Hublot_cercle', [(r*1.3,-4), (r*1.3,r*.12), (r*1.15,r*.24), (r*.95,r*.2), (r*.9,0)], F, mat, 12)
    tour('Hublot_verre', [(r*.92,r*.05), (r*.5,r*.14), (0,r*.17)], F, 'lueur' if allume else 'vitre_sale', 12)
    u = V3(n).orthogonal().normalized(); v = V3(n).cross(u); q = V3(p)+V3(n).normalized()*r*.2
    L.fer(q-u*r*.95, q+u*r*.95, r*.045); L.fer(q-v*r*.95, q+v*r*.95, r*.045)
    for k in range(8): a = k*.785+.39; L.riv(F@V3((r*1.21*math.cos(a), r*1.21*math.sin(a), r*.18)), n, r*.075, 'acier')

def cable(nom, a, b, r, mat='acier'): return barre(nom, a, b, r, mat, 0, n=5)

# visserie, graisseurs et vannes légers : à l'échelle du colosse, une tête à cinq pans suffit
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    L = Lot(); nn = Mx.to_3x3()@UZ
    for i in range(n): a = a0+i*2*np.pi/n; L.riv(Mx@V3((R0*math.cos(a), R0*math.sin(a), z+r*.4)), nn, r*1.3, mat)
    L.fin('Couronne_vis')
def graisseur(p, n, r=.45):
    tour('Graisseur', [(r*.45,-r*.5), (r*.45,r*.6), (r,r*1.2), (r,r*2.2), (0,r*2.8)], repere(p, n), 'laiton', 6)
def vanne(p, d, n, r, mat='laiton'):
    """vanne à volant à six bras : corps, tige et jante, en version sobre"""
    F = repere(p, d); tour('Corps_vanne', [(r*1.1,-r*2.2), (r*1.6,-r*1.6), (r*1.6,r*1.6), (r*1.1,r*2.2)], F, mat, 10)
    G = repere(p, n); tour('Tige_vanne', [(r*.9,0), (r*.9,r*2.2), (r*.35,r*2.6), (r*.35,r*4.8), (0,r*4.8)], G, mat, 8)
    t = np.linspace(0, 2*np.pi, 13); tuyau('Volant', [G@V3((r*2.2*math.cos(a), r*2.2*math.sin(a), r*4.6)) for a in t], r*.2, 'peinture_rouge', lisse=False, n=4, bouts=False)
    L = Lot()
    for i in range(4): a = i*1.5708; L.fer(G@V3((0,0,r*4.6)), G@V3((r*2.2*math.cos(a), r*2.2*math.sin(a), r*4.6)), r*.14, 'peinture_rouge')
    L.fin('Bras_vanne')

EQUIPE = []
def equipier(x, y, z, cap=0., lampe_=False, teinte='laiton_mat', parent=None):
    p = pivot('equipier_%d' % len(EQUIPE), (x, y, z), parent); EQUIPE.append(p)
    with pris(p): _equipier(x, y, z, cap, lampe_, teinte)
def _equipier(x, y, z, cap, lampe_, teinte):
    """petit Ouvré d'équipe, 165 cm : chaudière ventrue, lentille unique, trois membres utiles"""
    L = Lot(); R_ = Matrix.Translation((x, y, z))@Matrix.Rotation(cap, 4, 'Z'); P = lambda a, b, c: R_@V3((a, b, c))
    for s in (-1, 1):
        L.fer(P(s*16, 0, 70), P(s*22, -12, 38), 5.5, 'fer_noir'); L.fer(P(s*22, -12, 38), P(s*22, 2, 5), 4.5, 'acier'); L.pave((s*22, -4, 4), (18, 30, 8), 'fonte', R_)
    tour('Eq_corps', [(0,62), (22,66), (30,82), (32,105), (27,128), (14,138), (0,140)], R_, teinte, 10)
    tour('Eq_bande', [(31,96), (34,98), (34,103), (31,105)], R_, 'fer_noir', 10)
    for k in range(10): a = k*.628; L.riv(P(33.5*math.cos(a), 33.5*math.sin(a), 100.5), (R_.to_3x3()@V3((math.cos(a), math.sin(a), 0))), 2.2)
    tour('Eq_tete', [(9,136), (9,143), (15,146), (16,160), (10,167), (0,168)], R_, 'fonte', 8)
    tour('Eq_lentille', [(8,0), (8,6), (5,8), (0,9)], repere(P(0, -13, 154), R_.to_3x3()@V3((0,-1,0))), 'lueur', 8)
    L.fer(P(8, 18, 130), P(8, 20, 168), 3.5, 'cuivre'); L.pave((0, 24, 104), (30, 16, 38), 'tole_rouillee', R_)
    L.fer(P(-30, 0, 122), P(-46, -16, 96), 4.5, 'acier'); L.fer(P(-46, -16, 96), P(-40, -40, 98), 3.5, 'acier')
    L.fer(P(30, 0, 122), P(50, -6, 132), 4.5, 'acier'); L.fer(P(50, -6, 132), P(54, -20, 158), 3.5, 'acier')
    if lampe_:
        L.fer(P(54,-20,158), P(54,-22,146), 1.2); tour('Eq_lanterne', [(5,0), (10,3), (10,18), (5,22), (0,25)], Matrix.Translation(P(54,-22,122)), 'lampe', 6)
        L.fer(P(54,-22,147), P(54,-22,156), 1.5)
    L.fin('Equipier')

# ================= dimensions
ZC = 3000.                       # dessous du cadre
XH, XP = 1130., 1200.            # demi-écart en tête, au pied
YH, YP = 1100., 1200.
JAMBES = [('arg', -1, 1), ('avg', -1, -1), ('avd', 1, -1), ('ard', 1, 1)]   # ordre de marche

# ================= les quatre jambes
piv_h, piv_f, piv_s, piv_pig, piv_mot = {}, {}, {}, {}, {}
def carre(cx, cy, z, d): return [V3((cx-d, cy-d, z)), V3((cx+d, cy-d, z)), V3((cx+d, cy+d, z)), V3((cx-d, cy+d, z))]
for i, (nom, sx, sy) in enumerate(JAMBES):
    hx, hy = sx*XH, sy*YH; axe = lambda z: V3((sx*(XP+(XH-XP)*(z-250)/2600), sy*(YP+(YH-YP)*(z-250)/2600), z))
    H = pivot('hanche_'+nom, (hx, hy, 2900), None); piv_h[nom] = H
    courte = 40. if nom == 'ard' else 0.
    F = pivot('fut_'+nom, axe(1600), H); piv_f[nom] = F
    S = pivot('sabot_'+nom, axe(260+courte), F); piv_s[nom] = S
    peint = 'peinture_rouge' if nom == 'avd' else 'tole_rouillee' if nom == 'arg' else 'fer_noir'
    with pris(H):
        L = Lot()
        # caisson haut du pylône (fixe par rapport à la hanche)
        a, b, c = axe(2760), axe(2050), axe(1480)
        treillis(L, carre(c.x, c.y, c.z, 132), carre(b.x, b.y, b.z, 144), 2, 19, 9, 'fer_noir', gousset=False)
        treillis(L, carre(b.x, b.y, b.z, 144), carre(a.x, a.y, a.z, 150), 3, 19, 9, 'fer_noir')
        for z, d in ((1500, 144), (2050, 156), (2740, 162)):
            p = axe(z)
            for k, (ux, uy) in enumerate(((1,0), (0,1), (-1,0), (0,-1))):
                L.pave((p.x+ux*(d-4), p.y+uy*(d-4), z), (14 if ux else 2*d, 14 if uy else 2*d, 34), 'laiton_mat' if z == 1500 else 'fer_noir')
                for t in np.linspace(-d+14, d-14, 8): L.riv((p.x+ux*(d+3)+(0 if ux else t), p.y+uy*(d+3)+(0 if uy else t), z), (ux, uy, 0), 4.5)
        # vérin Ø 32 : fût suspendu dans le treillis
        barre('Verin_fut', axe(2760), axe(1800), 24, 'fonte', 2, n=12)
        for z in (1820, 2280, 2740):
            p = axe(z); tour('Verin_collet', [(22,-14), (33,-10), (33,10), (22,14)], Matrix.Translation(p), 'laiton', 12)
            for k in range(4): a_ = k*1.5708+.785; L.fer(p, p+V3((math.cos(a_)*150, math.sin(a_)*150, 0)), 5, 'fer_noir')
        tour('Presse_etoupe', [(20,-20), (30,-14), (30,6), (20,14), (17,14)], Matrix.Translation(axe(1795)), 'bronze', 12)
        # conduite d'huile et vapeur jusqu'au presse-étoupe
        q = V3((-sx*60, -sy*30, 0))
        conduite([axe(2830)+q, axe(1850)+q, axe(1815)+V3((-sx*24, -sy*12, 0))], 7, 'cuivre', coude=20)
        L.fer(axe(2300)+q, axe(2300)+V3((-sx*105, -sy*30, 0)), 4, 'fer_noir')
        vanne(axe(2150)+q, UZ, V3((-sx, 0, 0)), 7)
        # palier de visite
        pz = 2050; c_ = axe(pz)
        for x0, x1, y0, y1 in ((-220, 220, -220, -155), (-220, 220, 155, 220), (-220, -155, -155, 155), (155, 220, -155, 155)):
            L.pave((c_.x+(x0+x1)/2, c_.y+(y0+y1)/2, pz), (x1-x0, y1-y0, 7), 'plaque_sol')
        garde(L, [c_+V3((-218, -218, 4)), c_+V3((218, -218, 4)), c_+V3((218, 218, 4)), c_+V3((-218, 218, 4))], 105, 125, ferme=True)
        for dx in (-1, 1):
            for dy in (-1, 1): L.fer(c_+V3((dx*210, dy*210, -4)), axe(1850)+V3((dx*136, dy*136, 0)), 7)
        ex = V3((sx, 0, 0)); echelle_(L, axe(1560)+ex*182, axe(2050)+ex*190, ex); echelle_(L, axe(2070)+ex*185, V3((hx+sx*185, hy, 2990)), ex)
        # chariot de hanche : caisson, galets, réducteur
        L.pave((hx, hy, 2790), (300, 420, 40), 'fonte')
        for dx in (-1, 1):
            L.pave((hx+dx*105, hy, 2865), (22, 420, 150), 'fonte')
            for y in (-150, 150):
                tour('Galet', [(0,-18), (32,-18), (38,-12), (38,12), (32,18), (0,18)], repere((hx+dx*70, hy+y, 2912), (1,0,0)), 'acier', 16)
                tour('Galet_axe', [(10,0), (10,14), (0,16)], repere((hx+dx*113, hy+y, 2912), (dx,0,0)), 'laiton', 8)
                L.fer((hx+dx*60, hy+y, 2912), (hx+dx*105, hy+y, 2912), 9, 'acier')
            L.ligne((hx+dx*117, hy-205, 2808), (hx+dx*117, hy+205, 2808), (dx,0,0), 34, 6)
            for y in np.linspace(-190, 190, 7): L.riv((hx+dx*117, hy+y, 2930), (dx,0,0), 6)
        for dx in (-1, 1):
            for dy in (-1, 1): L.fer((hx+dx*90, hy+dy*190, 2790), axe(2750)+V3((dx*112, dy*112, 0)), 12)
        graisseur((hx+sx*117, hy+120, 2850), (sx,0,0), 5); graisseur((hx+sx*117, hy-120, 2850), (sx,0,0), 5)
        # moteur à huile du réducteur
        xg = hx+sx*168; zr = 2964.; zp = zr-14
        tour('Moteur', [(0,0), (26,0), (28,6), (28,54), (22,62), (0,64)], repere((hx+sx*80, hy+96, zp), (sx,0,0)), 'laiton_mat', 14)
        barre('Arbre_mot', (hx+sx*140, hy+96, zp), (xg+sx*8, hy+96, zp), 4, 'acier_poli', 0, n=8)
        barre('Arbre_pig', (hx+sx*100, hy, zp), (xg+sx*8, hy, zp), 5, 'acier_poli', 0, n=8)
        flexible([(hx+sx*80, hy+96, zp-24), (hx+sx*70, hy+130, 2850), (hx+sx*40, hy+120, 2815)], 6)
        # garde en arc au-dessus de la grande roue et pont de palier devant son axe
        arc = [V3((xg, hy+102*math.cos(a_), zr-14+102*math.sin(a_))) for a_ in np.linspace(.35, math.pi-.35, 9)]
        for a_, b_ in zip(arc, arc[1:]): L.fer(a_, b_, 9, 'peinture_rouge')
        for q_ in (arc[1], arc[-2]): L.fer(q_, V3((hx+sx*112, q_.y, q_.z)), 7, 'fonte')
        L.fer((xg+sx*14, hy-108, zr-14), (xg+sx*14, hy+118, zr-14), 8, 'fonte')
        for y_ in (0, 96): L.riv((xg+sx*23, hy+y_, zr-14), (sx,0,0), 13, 'laiton')
        for y_ in (-108, 118): L.fer((hx+sx*112, hy+y_, zr-14), (xg+sx*14, hy+y_, zr-14), 7, 'fonte')
        L.fin('Hanche_'+nom)
        lampe_ampoule((hx+sx*150, hy-150, 2790), (sx*.3, -.3, -1), 9, False, puissance=180, portee=16) if nom in ('avg', 'avd') else None
    Pg = pivot('pignon_'+nom, (hx+sx*140, hy, zr-14), H); piv_pig[nom] = Pg
    with pris(Pg):
        plaque('Pignon_marche', _developpante(2, 14, trou=5), 15, repere((hx+sx*138, hy, zr-14), (sx,0,0)), 'acier', .3)
        roue('Reduc_grande_'+nom, 2, 84, 10, repere((xg, hy, zr-14), (1,0,0)), 'laiton', bras=6, trou=9, k=2, jante=70)
    Mo = pivot('moteur_'+nom, (xg, hy+96, zr-14), H); piv_mot[nom] = Mo
    with pris(Mo):
        A0 = repere((xg, hy, zr-14), (1,0,0)); d = A0.to_3x3().inverted()@V3((0,1,0)); ang = math.atan2(d.y, d.x)
        B, ph = engrener(A0, 2, 84, 12, ang); roue('Reduc_petit_'+nom, 2, 12, 11, B@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=4)
    # fût coulissant et sabot
    with pris(F):
        L = Lot(); a, b = axe(2050), axe(330+courte)
        treillis(L, carre(b.x, b.y, b.z+70, 88), carre(a.x, a.y, a.z, 100), 5, 16, 8, peint, croix=False)
        for z in (480+courte, 980, 1420):
            p = axe(z); d = 106
            for ux, uy in ((1,0), (0,1), (-1,0), (0,-1)):
                L.pave((p.x+ux*(d-5), p.y+uy*(d-5), z), (12 if ux else 2*d, 12 if uy else 2*d, 46), 'fonte')
                for t in (-72, -24, 24, 72): L.riv((p.x+ux*(d+2)+(0 if ux else t), p.y+uy*(d+2)+(0 if uy else t), z+12), (ux, uy, 0), 5); L.riv((p.x+ux*(d+2)+(0 if ux else t), p.y+uy*(d+2)+(0 if uy else t), z-12), (ux, uy, 0), 5)
        # patins de coulisse en bronze
        for dx in (-1, 1):
            for dy in (-1, 1): p = axe(1700); L.pave((p.x+dx*118, p.y+dy*118, p.z), (32, 32, 110), 'bronze'); L.fer(p+V3((dx*92, dy*92, 0)), p+V3((dx*118, dy*118, 0)), 8, 'acier')
        barre('Verin_tige', axe(1950), axe(1000), 15, 'acier_poli', 1, n=12)
        tour('Chape_verin', [(0,-30), (30,-26), (34,0), (26,30), (0,34)], Matrix.Translation(axe(990)), 'fonte', 12)
        p = axe(990)
        for k in range(4): a_ = k*1.5708+.785; L.fer(p, p+V3((math.cos(a_)*128, math.sin(a_)*128, 0)), 9, 'fonte')
        ex = V3((sx, 0, 0)); echelle_(L, axe(290+courte)+ex*150, axe(1620)+ex*140, ex)
        for z in (500, 1000, 1500): L.fer(axe(z)+ex*90, axe(z)+ex*140, 5)
        # tête de rotule
        p = axe(310+courte)
        tour('Chape_rotule', [(34,-60), (62,-52), (74,0), (66,40), (90,66), (90,82), (0,84)], Matrix.Translation(p), 'fonte', 16)
        couronne_vis(Matrix.Translation(p), 78, 10, 6, 84)
        tour('Rotule', [(0,-118), (30,-112), (52,-90), (58,-70), (52,-48), (30,-34), (0,-30)], Matrix.Translation(p), 'bronze', 16)
        for dx in (-1, 1):
            for dy in (-1, 1): L.fer(p+V3((dx*62, dy*62, 70)), p+V3((dx*88, dy*88, 160)), 14, peint)
        L.fin('Fut_'+nom)
    with pris(S):
        L = Lot(); p = axe(260+courte); cx, cy, z0 = axe(250).x, axe(250).y, courte
        def octo(d, c): return [(cx-d+c, cy-d), (cx+d-c, cy-d), (cx+d, cy-d+c), (cx+d, cy+d-c), (cx+d-c, cy+d), (cx-d+c, cy+d), (cx-d, cy+d-c), (cx-d, cy-d+c)]
        for nom_, d, c, za, zb, mat in (('Semelle', 250, 70, -3 if courte else 0, 34, 'fonte'), ('Socle', 214, 66, 32, 58, 'fonte'), ('Coussin', 108, 40, 56, 96, 'fonte')):
            O = octo(d, c); n_ = 8
            maillage(nom_, [(x, y, z0+za) for x, y in O]+[(x, y, z0+zb) for x, y in O], [list(range(7, -1, -1)), list(range(8, 16))]+[(k, (k+1) % 8, 8+(k+1) % 8, 8+k) for k in range(8)], mat, lisse=30.)
        # arêtes écrasées, nervures rayonnantes, boulons
        O = octo(244, 68)
        for k in range(8):
            a, b = V3((*O[k], z0+34)), V3((*O[(k+1) % 8], z0+34)); L.ligne(a.lerp(b, .02), b.lerp(a, .02), UZ, 34, 8, 'acier')
            m = (a+b)/2; nn = (m-V3((cx, cy, m.z))).normalized()
            L.pave((0,0,0), (rg.uniform(50, 110), 14, 20), 'acier', base3(m+nn*6-UZ*(16+rg.uniform(0, 6)), (b-a), UZ))
        for k in range(8):
            a_ = k*.7854+.39; e = V3((math.cos(a_), math.sin(a_), 0)); q0 = V3((cx, cy, z0+54))
            prof = [q0+e*88, q0+e*205, q0+e*205+UZ*14, q0+e*88+UZ*96]; t = V3((-e.y, e.x, 0))*9
            maillage('Nervure', [tuple(v-t) for v in prof]+[tuple(v+t) for v in prof], [(0,1,2,3), (7,6,5,4), (0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0)], 'fonte', lisse=20.)
            L.riv(q0+e*190+UZ*20, UZ, 11, 'acier')
        for k in range(0, 8, 2):
            a, b = V3((*O[k], z0+18)), V3((*O[(k+1) % 8], z0+18)); t_ = (b-a).normalized(); nn = t_.cross(UZ)
            if nn.dot((a+b)/2-V3((cx, cy, z0+18))) < 0: nn = -nn
            for j in range(5): L.pave((0,0,0), (34, 30, 6), 'peinture_rouge' if j % 2 == 0 else 'email_blanc', base3(a.lerp(b, .18+j*.16)+nn*8, t_, nn))
        tour('Logement_rotule', [(100,0), (100,26), (82,44), (58,60), (50,62), (40,44)], Matrix.Translation((cx, cy, z0+92)), 'fonte', 20)
        tour('Bague_rotule', [(62,0), (68,6), (66,16), (56,20), (52,16)], Matrix.Translation((cx, cy, z0+146)), 'bronze', 20)
        tour('Soufflet_rotule', [(72,-26), (92,10), (72,20), (90,30), (70,40), (74,48), (36,66)], Matrix.Translation((cx, cy, z0+150)), 'toile', 16)
        couronne_vis(Matrix.Translation((cx, cy, z0+118)), 92, 8, 7, 0)
        graisseur((cx+sx*100, cy, z0+110), (sx,0,.3), 8)
        if courte:
            # la semelle d'Aplomb : deux lits de rails croisés, bridés
            rail = [(-13,0), (13,0), (13,4), (4,7), (4,13), (8,15), (8,20), (-8,20), (-8,15), (-4,13), (-4,7), (-13,4)]
            for j, y in enumerate((-196, -118, -40, 42, 120, 196)):
                balayage('Rail_bas', [(cx-262-rg.uniform(0, 20), cy+y, 0), (cx+258+rg.uniform(0, 26), cy+y, 0)], rail, 'tole_rouillee')
            for x in (-190, -96, 4, 100, 192):
                balayage('Rail_haut', [(cx+x, cy-258-rg.uniform(0, 24), 18), (cx+x, cy+256+rg.uniform(0, 16), 18)], rail, 'tole_rouillee' if x != 4 else 'acier')
            for dx in (-1, 1):
                for dy in (-1, 1):
                    q = V3((cx+dx*236, cy+dy*236, 0)); L.fer(q+UZ*2, q+UZ*84, 6, 'acier'); L.pave((q.x-dx*12, q.y-dy*12, 78), (60, 60, 8), 'fonte'); L.riv(q+UZ*86, UZ, 10, 'acier')
        L.fin('Sabot_'+nom)

# ================= le cadre à 30 m
def cremaillere_seche(Mx, m, n, h, ep):
    """crémaillère module m, dents vers +Y, sans chanfrein (elle se lit de loin, pas la peine d'arrondir ses flancs)"""
    P = [(math.pi*m*n/2, -h), (-math.pi*m*n/2, -h)]
    for i in range(n): x = math.pi*m*(i-n/2); P += [(x+m*.35, -1.16*m), (x+m*1.05, m), (x+m*2.05, m), (x+m*2.75, -1.16*m)]
    k = len(P); V = [tuple(Mx@V3((x, y, z))) for z in (-ep/2, ep/2) for x, y in P]
    maillage('Cremaillere', V, [list(range(k)), list(range(2*k-1, k-1, -1))]+[(i, i+k, (i+1) % k+k, (i+1) % k) for i in range(k)], 'acier', lisse=20.)
L = Lot()
def caisson(a, b, larg, haut_, n, rm=21, rd=11, mat='fer_noir'):
    a, b = V3(a), V3(b); t = (b-a).normalized(); u = t.cross(UZ).normalized()
    s = lambda p: [p+u*larg/2, p-u*larg/2, p-u*larg/2+UZ*haut_, p+u*larg/2+UZ*haut_]
    treillis(L, s(a), s(b), n, rm, rd, mat, gousset=True)
for sx in (-1, 1):
    caisson((sx*XH, -1520, ZC), (sx*XH, 1520, ZC), 170, 190, 14)
    # rail de chariot sous la membrure, crémaillère m 20 à dents vers le bas
    for sy in (-1, 1):
        y = sy*YH
        L.pave((sx*XH, y, 2992), (60, 620, 16), 'acier'); L.pave((sx*XH, y, 2954), (170, 620, 14), 'acier')
        L.pave((sx*XH, y, 2975), (16, 620, 34), 'fer_noir')
        cremaillere_seche(Matrix(((0,0,-1,sx*(XH+138)), (1,0,0,y), (0,-1,0,2964), (0,0,0,1))), 2, 86, 14, 16)
        L.pave((sx*(XH+138), y, 2988), (22, 620, 22), 'fer_noir')
        for t in np.linspace(-290, 290, 8):
            L.pave((sx*(XH+108), y+t, 3000), (80, 24, 14), 'fer_noir'); L.riv((sx*(XH+150), y+t, 2988), (sx,0,0), 5)
        for t in (-318, 318): L.pave((sx*XH, y+t, 2905), (150, 30, 90), 'peinture_rouge'); L.riv((sx*XH, y+t+(16 if t > 0 else -16), 2905), (0, 1 if t > 0 else -1, 0), 16, 'acier')
for y in (-1420, 1420): caisson((-XH, y, ZC), (XH, y, ZC), 170, 190, 11)
# chemins de roulement X sous le cadre (maison)
for y in (-1180, 1180):
    L.pave((0, y, 2990), (2180, 44, 20), 'acier'); L.pave((0, y, 3030), (2180, 20, 60), 'fer_noir'); L.pave((0, y, 3070), (2180, 90, 20), 'fer_noir')
    for x in np.linspace(-1040, 1040, 27): L.riv((x, y-12, 3045), (0,-1,0), 6); L.riv((x, y+12, 3045), (0,1,0), 6)
    for x in (-1060, 1060): L.pave((x, y, 2955), (40, 70, 60), 'peinture_rouge')
    for x in np.linspace(-900, 900, 4): L.fer((x, y, 3075), (x+(90 if x < 0 else -90), y+(-200 if y > 0 else 200)*0+(240 if y < 0 else -240), 3190), 8)
# goussets d'angle et contreventements
for sx in (-1, 1):
    for sy in (-1, 1):
        L.fer((sx*XH, sy*900, 3185), (sx*560, sy*1420, 3185), 12)
        O = [(sx*(XH+90), sy*1505), (sx*(XH-330), sy*1505), (sx*(XH+90), sy*1090)]
        maillage('Gousset_angle', [(x, y, 3186) for x, y in O]+[(x, y, 3196) for x, y in O], [(0,1,2), (5,4,3), (0,3,4,1), (1,4,5,2), (2,5,3,0)], 'fonte', lisse=20.)
        for t in np.linspace(.08, .92, 5): L.riv((sx*(XH+90-420*t*1), sy*(1505-25), 3197), UZ, 8); L.riv((sx*(XH+90-25), sy*(1505-415*t), 3197), UZ, 8)
# tabliers : passerelles latérales et d'about, puits central ouvert
for sx in (-1, 1): caillebotis_(L, *sorted((sx*(XH-200), sx*(XH+170))), -1510, 1510, 3200)
caillebotis_(L, -930, 930, -1510, -1010, 3200); caillebotis_(L, -930, 930, 1090, 1510, 3200)
caillebotis_(L, 170, 930, -1010, -330, 3200)                       # plate-forme du treuil
for x in (170, 480, 930): L.fer((x, -1010, 3185), (x, -330, 3185), 12)
L.fer((170, -330, 3185), (930, -330, 3185), 12)
garde(L, [(-XH-168, -1508, 3200), (XH+168, -1508, 3200), (XH+168, 1508, 3200), (-XH-168, 1508, 3200)], 115, 270, ferme=True)
garde(L, [(-930, -1005, 3200), (-270, -1005, 3200)], 115, 160); garde(L, [(170, -325, 3200), (930, -325, 3200), (930, 1090, 3200), (-930, 1090, 3200), (-930, -1005, 3200)], 115, 280)
# conduites maîtresses le long des longerons, avec coulisses vers les hanches
for sx in (-1, 1):
    conduite([(sx*(XH-150), -1400, 3120), (sx*(XH-150), 1400, 3120)], 14, 'cuivre')
    conduite([(sx*(XH-120), -1300, 3080), (sx*(XH-120), 1300, 3080)], 8, 'fer_noir')
    for y in np.linspace(-1250, 1250, 9): tour('Bride_c', [(14,-6), (22,-6), (22,6), (14,6)], repere((sx*(XH-150), y, 3120), (0,1,0)), 'laiton', 8); L.fer((sx*(XH-150), y, 3120), (sx*XH, y, 3120), 4)
    for sy in (-1, 1):
        conduite([(sx*(XH-150), sy*800, 3110), (sx*(XH-150), sy*800, 2930), (sx*(XH-150), sy*1330, 2930)], 9, 'acier_poli', coude=30)
    for y in (-400, 500): vanne((sx*(XH-150), y, 3120), UY, V3((-sx, 0, 0)), 14)
# lanternes sous le cadre
for x, y in ((-700, -1420), (760, 1420), (XH, 0)):
    L.fer((x, y, 3000), (x, y, 2930), 4); lampe_ampoule((x, y, 2935), (0,0,-1), 14, False, puissance=250, portee=20)
# panneaux émaillés et matricule sur la traverse avant
boite('Plaque_nom', (380, -1534, 3095), (620, 8, 170), 'email_bleu', 2)
texte('APLOMB', repere((380, -1538.7, 3125), (0,-1,0)), 80, 'email_blanc', 1.6); texte('SÉRIE III · COULÉE 52 · PROPRIÉTÉ DE LA FONDERIE', repere((380, -1538.7, 3045), (0,-1,0)), 27, 'email_blanc', 1.6)
L.ligne((90, -1539, 3165), (670, -1539, 3165), (0,-1,0), 60, 6); L.ligne((90, -1539, 3025), (670, -1539, 3025), (0,-1,0), 60, 6)
boite('Plaque_60t', (-520, -1534, 3095), (340, 8, 150), 'email_blanc', 2); texte('60 t — PAS UNE DE PLUS', repere((-520, -1538.7, 3095), (0,-1,0)), 27, 'encre_rouge', 1.6)
for x in (-640, -400, 250, 510): L.fer((x, -1534, 3095), (x, -1505, 3095), 9)
L.fin('Cadre')

# ================= maison coulissante (contrepoids, chaufferie, logement)
RX, RY = -150., 120.
CX = pivot('chariot_x', (RX, 0, 2930), None)
with pris(CX):
    L = Lot()
    for y in (-1180, 1180):
        L.pave((RX, y, 2925), (640, 120, 44), 'fonte')
        for dx in (-240, 240):
            for dy in (-46, 46): tour('Galet_x', [(0,-9), (30,-9), (30,9), (0,9)], repere((RX+dx, y+dy, 2958), (0,1,0)), 'acier', 16); L.fer((RX+dx, y+dy, 2930), (RX+dx, y+dy, 2958), 8, 'fonte')
        L.ligne((RX-300, y+(61 if y > 0 else -61), 2925), (RX+300, y+(61 if y > 0 else -61), 2925), (0, 1 if y > 0 else -1, 0), 50, 7)
    for dx in (-250, 250):
        L.pave((RX+dx, 0, 2915), (34, 2420, 16), 'acier'); L.pave((RX+dx, 0, 2945), (18, 2320, 44), 'fer_noir'); L.pave((RX+dx, 0, 2970), (70, 2320, 10), 'fer_noir')
        for y in np.linspace(-1100, 1100, 23): L.riv((RX+dx+(9 if dx > 0 else -9), y, 2945), (1 if dx > 0 else -1, 0, 0), 6)
    for y in (-1100, 1100): L.fer((RX-250, y, 2945), (RX+250, y, 2945), 12)
    L.fin('Chariot_x')
MA = pivot('maison', (RX, RY, 2860), CX)
HX, HY, HB, HT = 440., 440., 2110., 2840.
with pris(MA):
    L = Lot(); P = lambda x, y, z: V3((RX+x, RY+y, z))
    # galets de suspension et chapes
    for dx in (-250, 250):
        for dy in (-330, 330):
            for t in (-42, 42): tour('Galet_y', [(0,-8), (24,-8), (24,8), (0,8)], repere(P(dx+(29 if t > 0 else -29), dy+t, 2940-2), (1,0,0)), 'acier', 14)
            for s in (-1, 1): L.pave(P(dx+s*44, dy, 2885), (14, 150, 120), 'fonte')
            L.pave(P(dx, dy, 2838), (120, 160, 30), 'fonte'); L.fer(P(dx-44, dy, 2938), P(dx+44, dy, 2938), 7, 'acier')
    # coque : trois faces pleines, façade percée
    boite('Coque', P(0, 0, (HB+HT)/2), (2*HX, 2*HY, HT-HB), 'peinture_creme', 6, sans='-y')
    Ff = Matrix(((1,0,0,RX), (0,0,-1,RY-HY), (0,1,0,0), (0,0,0,1)))    # repère de façade : X, Z, vers la rue
    baie_ = [(-170, 2150), (250, 2150), (250, 2430), (40, 2470), (-170, 2430)]
    plaque('Facade_maison', [[(-HX, HB), (HX, HB), (HX, HT), (-HX, HT)], baie_, cercle(-295, 2620, 86), cercle(120, 2650, 52), cercle(280, 2650, 52)], 9, Ff, 'peinture_creme', 1)
    # chambre des machines derrière la baie
    for c, d, m in ((P(40, -250, 2310), (440, 8, 330), 'refractaire'), (P(-180, -345, 2310), (8, 190, 330), 'brique'), (P(260, -345, 2310), (8, 190, 330), 'brique'), (P(40, -345, 2143), (440, 190, 10), 'plaque_sol'), (P(40, -345, 2478), (440, 190, 10), 'tole')):
        boite('Chambre', c, d, m, 1)
    # cadre de baie boulonné et meneaux
    for a, b in zip(baie_, baie_[1:]+baie_[:1]):
        A = P(a[0], -HY-6, a[1]); B = P(b[0], -HY-6, b[1]); L.fer(A, B, 11, 'laiton_mat'); L.ligne(A, B, (0,-1,0), 38, 5.5)
    for x in (-60, 80): L.fer(P(x, -HY-4, 2150), P(x, -HY-4, 2445), 5)
    L.fer(P(-170, -HY-4, 2350), P(250, -HY-4, 2350), 4)
    for x, z, r, a in ((-295, 2620, 86, True), (120, 2650, 52, True), (280, 2650, 52, False)): hublot(L, P(x, -HY-5, z), (0,-1,0), r, a)
    tour('Paupiere', [(100,-2), (116,26), (112,34), (96,6)], repere(P(-295, -HY-5, 2620), (0,-1,0)), 'peinture_rouge', 16, mod=lambda a, k: np.where(np.sin(a) > -.1, 0., -18.))
    # hublots des trois autres faces
    for n_, u in (((1,0,0), (0,1,0)), ((-1,0,0), (0,1,0)), ((0,1,0), (1,0,0))):
        n_, u = V3(n_), V3(u)
        for z, xs, r in ((2250, (-290, -90, 300), 40), (2470, (-260, 250), 52), (2710, (-300, 120, 310), 34)):
            for x in xs:
                p = P(0, 0, z)+n_*(HX+1)+u*x
                if rg.random() < .14: L.pave((0,0,0), (r*2.6, r*2.6, 6), 'tole_rouillee', base3(p+n_*3, u, n_)); [L.riv(p+n_*7+u*a*r+UZ*b*r, n_, 6, 'acier') for a in (-1,0,1) for b in (-1,1)]
                else: hublot(L, p, n_, r, rg.random() < .72)
    for n_, u, c_, z_, w_, h_ in (((-1,0,0), (0,1,0), -20, 2455, 200, 130), ((1,0,0), (0,1,0), 40, 2250, 230, 170), ((0,1,0), (1,0,0), 20, 2700, 260, 110)):
        n_, u = V3(n_), V3(u); q_ = P(0, 0, z_)+n_*(HX+4)+u*c_
        L.pave((0,0,0), (w_, h_, 6), 'trou', base3(q_, u, n_))
        for k in range(int(h_//26)): L.pave((0,0,0), (w_-6, 20, 5), 'laiton_mat' if k % 4 == 1 else 'fer_noir', base3(q_+UZ*(-h_/2+14+k*26)+n_*9, u, (n_+UZ*.55).normalized()))
        for s_ in (-1, 1): L.fer(q_+u*s_*w_/2-UZ*(h_/2+8)+n_*6, q_+u*s_*w_/2+UZ*(h_/2+8)+n_*6, 7, 'fonte')
    for n_, u, a_ in (((-1,0,0), (0,1,0), -370), ((1,0,0), (0,1,0), 345)):
        q_ = P(0, 0, 0)+V3(n_)*(HX+22)+V3(u)*a_; L.fer(q_+UZ*2130, q_+UZ*2760, 13, 'cuivre')
        for z_ in (2170, 2460, 2740): L.fer(q_+UZ*z_-V3(n_)*20, q_+UZ*z_+V3(n_)*4, 9, 'fonte')
    # ossature : cornières d'angle, lisses d'étage, couvre-joints rivetés
    for n_, u in (((0,-1,0), (1,0,0)), ((1,0,0), (0,1,0)), ((-1,0,0), (0,1,0)), ((0,1,0), (1,0,0))):
        n_, u = V3(n_), V3(u); q = lambda a, z: P(0, 0, z)+n_*(HX+6)+u*a
        for z in (HB+14, 2370, 2580, HT-14):
            if n_.y < 0 and z == 2370: segs = ((-HX, -180), (262, HX))
            else: segs = ((-HX, HX),)
            for a0, a1 in segs:
                L.pave((0,0,0), (a1-a0, 26, 12), 'fer_noir', base3(q((a0+a1)/2, z), u, n_)); L.ligne(q(a0+8, z)+n_*7, q(a1-8, z)+n_*7, n_, 44, 6)
        for a in (-HX+10, HX-10): L.fer(q(a, HB), q(a, HT), 14); L.ligne(q(a, HB+30)+n_*15, q(a, HT-30)+n_*15, n_, 46, 6)
        for a in ((-200, 190) if n_.y >= 0 else (-192, 345)):
            L.fer(q(a, HB), q(a, HT), 5)
            L.ligne(q(a-14, HB+25), q(a-14, HT-25), n_, 62, 4.5)
        # tôles refaites
        for k in range(3):
            a = rg.uniform(-330, 330); z = rg.choice((2200, 2300, 2760)); w = rg.uniform(70, 150); h_ = rg.uniform(60, 110)
            if n_.y < 0 and -230 < a < 320 and z < 2500: continue
            m = ('tole_rouillee', 'peinture_rouge', 'tole', 'zinc')[int(rg.integers(4))]
            L.pave((0,0,0), (w, h_, 5), m, base3(q(a, z)-n_*2, u, n_))
            for i_ in np.linspace(-1, 1, 4):
                for j_ in (-1, 1): L.riv(q(a+i_*(w/2-10), z+j_*(h_/2-10))+n_*1, n_, 5, 'acier')
    # coursive de l'étage et son garde-corps
    for c, d in ((P(0, -HY-45, 2500), (2*HX+180, 90, 9)), (P(0, HY+45, 2500), (2*HX+180, 90, 9)), (P(-HX-45, 0, 2500), (90, 2*HY, 9)), (P(HX+45, 0, 2500), (90, 2*HY, 9))):
        L.pave(c, d, 'plaque_sol')
    garde(L, [P(-HX-86, -HY-86, 2504), P(HX+86, -HY-86, 2504), P(HX+86, HY+86, 2504), P(-HX-86, HY+86, 2504)], 108, 150, ferme=True)
    for n_, u in (((0,-1,0), (1,0,0)), ((1,0,0), (0,1,0)), ((-1,0,0), (0,1,0)), ((0,1,0), (1,0,0))):
        for a in (-380, -130, 130, 380):
            q = P(0, 0, 0)+V3(n_)*HX+V3(u)*a; L.fer(q+UZ*2420, q+V3(n_)*86+UZ*2496, 6)
    # porte de ronde
    boite('Porte', P(-HX-6, 170, 2602), (12, 100, 190), 'peinture_rouge', 3); hublot(L, P(-HX-13, 170, 2650), (-1,0,0), 24); L.fer(P(-HX-15, 130, 2590), P(-HX-15, 130, 2620), 3, 'laiton')
    for z in (2540, 2660): L.pave(P(-HX-13, 195, z), (4, 60, 12), 'fer_noir')
    # plancher du toit, garde-corps, verrière, citerne, soute
    boite('Toit', P(0, 0, HT+8), (2*HX+40, 2*HY+40, 18), 'zinc', 3)
    for x in np.linspace(-HX+40, HX-40, 9): L.fer(P(x, -HY-16, HT+18), P(x, HY+16, HT+18), 3.5, 'zinc')
    # corne à deux tons
    for x, z, r, l in ((-330, 2760, 46, 190), (-205, 2782, 32, 150)):
        tour('Corne', [(8,0), (9,l*.3), (13,l*.62), (r*.55,l*.86), (r,l), (r*1.06,l+5), (r*.94,l+4), (r*.4,l*.84), (9,l*.56)], repere(P(x, -HY-4, z+30), (0,-1,-.42)), 'laiton', 16)
        conduite([P(x, -HY, z+30), P(x, -HY-6, z+56), P(x+40, -HY+10, z+56)], 9, 'cuivre')
    # cheminée
    cx_, cy_ = -345., 250.
    cheminee(P(cx_, cy_, HT+10), 1420, 52, 'tole', 2)
    tour('Cheminee_embase', [(52,0), (88,4), (84,30), (58,60)], Matrix.Translation(P(cx_, cy_, HT+16)), 'fonte', 20)
    tour('Cheminee_bande', [(54,0), (58,2), (58,90), (54,92)], Matrix.Translation(P(cx_, cy_, HT+1180)), 'peinture_rouge', 20)
    for dx, dy in ((-90, -150), (130, -60), (20, 180)): cable('Hauban_chem', P(cx_, cy_, HT+880), P(cx_+dx, cy_+dy, HT+16), 3.5)
    echelle_(L, P(cx_+62, cy_, HT+30), P(cx_+62, cy_, HT+1300), (1,0,0), 36)
    vapeur(P(cx_, cy_, HT+1440), (0,.15,1), 2.2, 1.1, 2.4, 'fumee', parent=MA)
    # trémie à cendre, caisses à eau, condenseur et échappement sous la maison
    def pyr(nom, c, a, b, h, mat):
        V = [(c.x+i*a, c.y+j*a, c.z) for i, j in ((-1,-1), (1,-1), (1,1), (-1,1))]+[(c.x+i*b, c.y+j*b, c.z-h) for i, j in ((-1,-1), (1,-1), (1,1), (-1,1))]
        maillage(nom, V, [(0,1,2,3), (7,6,5,4), (0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0)], mat, lisse=20.)
    pyr('Tremie', P(180, 170, HB+2), 170, 60, 180, 'tole_rouillee'); L.pave(P(180, 170, HB-188), (150, 150, 14), 'fonte'); L.fer(P(180, 90, HB-195), P(380, -40, HB-200), 6, 'acier')
    for k in range(4): a_ = k*1.5708; e = V3((math.cos(a_), math.sin(a_), 0)); L.ligne(P(180, 170, HB-14)+e*163+V3((-e.y, e.x, 0))*140, P(180, 170, HB-14)+e*163-V3((-e.y, e.x, 0))*140, e, 40, 6)
    for x in (-270, -90):
        barre('Caisse_eau', P(x, -300, HB-75), P(x, 300, HB-75), 74, 'cuivre', 6, n=18)
        for y in (-220, 0, 220): tour('Cercle_eau', [(74,-10), (80,-8), (80,8), (74,10)], repere(P(x, y, HB-75), (0,1,0)), 'fer_noir', 18); L.fer(P(x, y, HB), P(x, y, HB-10), 20)
    conduite([P(-270, -310, HB-75), P(-270, -360, HB-75), P(-270, -360, HB-160), P(40, -360, HB-160), P(40, -360, HB)], 16, 'cuivre', coude=34)
    conduite([P(340, -300, HB), P(340, -300, HB-130), P(340, -380, HB-150)], 30, 'tole', coude=40)
    vanne(P(-100, -360, HB-160), UX, V3((0,-1,0)), 16)
    cadran(repere(P(300, -HY-3, 2300), (0,-1,0)), 32, 12, 9, 7.4, animer=(.05, 1.3)); cadran(repere(P(392, -HY-3, 2290), (0,-1,0)), 24, 12, 9, 5.5, animer=(.08, 1.7))
    conduite([P(300, -HY-8, 2262), P(300, -HY-8, 2160), P(262, -HY-8, 2160)], 5, 'cuivre', coude=12)
    # tubes acoustiques vers le cadre
    for k, x in enumerate((300, 330, 360)): conduite([P(x, -HY-4, 2520), P(x, -HY-12, 2770), P(x-20, -HY+30, 2870+k*4)], 7, 'laiton_mat', ecrous=True)
    plaque_id(P(350, -HY-5, 2200), (0,-1,0), [('MAISON 420 t', 11), ('ÉQUIPE DE 12', 8)], 120, 56)
    lampe(P(40, -HY+60, 2420), 300, (1.,.5,.2), 14, parent=MA, groupe='forge')
    lampe(P(-HX-110, 0, 2420), 160, parent=MA); lampe(P(HX+110, -100, 2420), 160, parent=MA)
    lampe_ampoule(P(230, -HY-30, 2790), (0,-.7,-.7), 13, False, puissance=200, portee=18); L.fer(P(230, -HY, 2800), P(230, -HY-34, 2792), 5)
    vapeur(P(340, -390, HB-152), (0,-1,-.4), 1.4, .7, 2.2, parent=MA, rythme=.5)
    vapeur(P(180, 170, HB-200), (0,0,-1), .5, .5, .8, 'suie', parent=MA)
    vapeur(P(40, -HY+40, 2200), (0,-1,0), .4, .4, .3, 'chaleur', parent=MA)
    L.fin('Maison')
    equipier(RX-200, RY-HY-45, 2504, 0., True, parent=MA); equipier(RX+HX+45, RY+150, 2504, 1.5708, False, 'tole', parent=MA); equipier(RX-HX-45, RY+40, 2504, -1.2, False, parent=MA)
    # mécanique visible : volant, train, foyer
    # réducteur de translation de la maison, à découvert sur la façade : pignon moteur 16, roue 72, puis 14 sur 40
    yf = RY-HY-30
    def face(x, z, dy=0.): return Matrix(((1,0,0,RX+x), (0,0,-1,yf+dy), (0,1,0,z), (0,0,0,1)))
    A0 = face(-306, 2234); w0 = .12
    roue('Facade_roue_72', 2, 72, 11, A0, 'laiton', w0, parent=MA, bras=6, trou=9, k=2, jante=60)
    B_, p_ = engrener(A0, 2, 72, 16, .93)
    roue('Facade_pignon_16', 2, 16, 13, B_@Matrix.Rotation(p_, 4, 'Z'), 'acier', -w0*72/16, parent=MA, trou=5)
    A1 = face(-306, 2234, -13)
    roue('Facade_pignon_14', 2, 14, 10, A1, 'acier', w0, parent=MA, trou=5)
    C_, pc = engrener(A1, 2, 14, 40, -.22)
    roue('Facade_roue_40', 2, 40, 10, C_@Matrix.Rotation(pc, 4, 'Z'), 'laiton_mat', -w0*14/40, parent=MA, bras=5, trou=8, k=2)
    Q = [A0.translation, B_.translation, C_.translation]
    # platine de fonte derrière le train : le laiton se détache sur le noir, pas sur la crème
    L.pave(P(-306, -HY-8, 2240), (236, 6, 214), 'trou')
    for x_, z_, w_, h_ in ((-306, 2133, 250, 14), (-306, 2347, 250, 14), (-427, 2240, 14, 200), (-186, 2240, 14, 200)): L.pave(P(x_, -HY-11, z_), (w_, 10, h_), 'peinture_rouge')
    for x_ in np.linspace(-418, -196, 6):
        for z_ in (2133, 2347): L.riv(P(x_, -HY-16, z_), (0,-1,0), 6, 'bronze')
    for q_, d_ in zip(Q, (-26, -20, -26)):
        barre('Arbre_fond', V3((q_.x, RY-HY+4, q_.z)), V3((q_.x, q_.y+d_, q_.z)), 5, 'acier_poli', 0, n=8)
        L.riv((q_.x, q_.y+d_, q_.z), (0,-1,0), 14, 'laiton')
    for a_, b_ in ((Q[0], Q[1]), (Q[0], Q[2])): L.fer(a_+V3((0,-23,0)), b_+V3((0,-23 if b_ is Q[2] else -18,0)), 7, 'fonte', 3)
    for q_ in Q: L.pave((q_.x, RY-HY-7, q_.z), (30, 8, 30), 'fonte')
    # arbre de renvoi vers les galets du chariot
    L.fer(Q[1]+V3((0,22,0)), V3((Q[1].x, Q[1].y+22, HT+20)), 6, 'acier')
    for z_ in (2420, 2580, 2790): L.fer(V3((Q[1].x, Q[1].y+22, z_)), V3((Q[1].x, RY-HY, z_)), 7, 'fonte')
    L.fin('Reducteur_maison')
    V_ = tour('Volant_maison', [(8,-16), (20,-16), (20,16), (8,16)], repere(P(170, -330, 2285), (0,-1,0)), 'fonte', 14); r_ = rotor(V_, .6)
    with pris(r_):
        tour('Volant_jante', [(92,-18), (112,-18), (116,-8), (116,8), (112,18), (92,18), (88,0), (92,-18)], repere(P(170, -330, 2285), (0,-1,0)), 'peinture_rouge', 32)
        for k in range(6): a_ = k*1.047; barre('Volant_rayon', P(170, -330, 2285), P(170+95*math.cos(a_), -330, 2285+95*math.sin(a_)), 7, 'peinture_rouge', 0, n=6)
    barre('Arbre_volant', P(170, -254, 2285), P(170, -340, 2285), 11, 'acier_poli')
    tour('Foyer_porte', [(0,6), (38,4), (48,0), (50,-6)], repere(P(30, -258, 2200), (0,-1,0)), 'braise', 14)
    tour('Foyer_cadre', [(48,-4), (62,-2), (60,10), (48,8)], repere(P(30, -256, 2200), (0,-1,0)), 'fonte', 14)

# bras de vapeur à joints tournants entre le longeron gauche et le flanc gauche de la maison. Il travaille dans un
# plan vertical, coude pendant : vu d'en haut il reste entre ses deux bouts, donc hors de la maison, des chapes et des jambes
EP0 = V3((-1060, -600, 2760)); LB = 900.; prise = lambda hx_, hy_: V3((hx_-580, hy_, 2760))
P0 = prise(RX, RY); C0 = cinematique2(EP0, P0, LB, LB, (0, 0, -1))
with pris(MA):
    conduite([(RX-HX-4, RY, 2760), (RX-580, RY, 2760)], 19, 'cuivre')
    tour('Bride_prise', [(20,0), (42,0), (42,12), (20,12)], repere((RX-HX-2, RY, 2760), (-1,0,0)), 'fonte', 14)
BR1 = pivot('bras_vapeur', EP0, None); BR2 = pivot('coude_vapeur', C0, BR1)
L = Lot(); L.fer(EP0+UZ*20, EP0+UZ*320, 14); L.fer(EP0+UZ*318, (-930, -600, 3196), 12); L.fer(EP0+UZ*318, (-930, -900, 3196), 8); L.fin('Potence_vapeur')
tour('Joint_tournant', [(0,-30), (36,-26), (40,0), (36,26), (0,30)], Matrix.Translation(EP0), 'laiton', 14)
conduite([EP0+UZ*26, EP0+UZ*240, (-930, -620, 3120), (-980, -700, 3120)], 14, 'cuivre', coude=40)
with pris(BR1):
    barre('Bras_v1', EP0, C0, 17, 'cuivre', 2, n=12); tour('Joint_tournant', [(0,-32), (30,-28), (34,0), (30,28), (0,32)], Matrix.Translation(C0), 'bronze', 14)
    tour('Calorifuge', [(16,0), (27,6), (27,(C0-EP0).length-90), (16,(C0-EP0).length-84)], repere(EP0.lerp(C0, 45/(C0-EP0).length), C0-EP0), 'laine_laitier', 12)
with pris(BR2):
    barre('Bras_v2', C0, P0, 15, 'cuivre', 2, n=12); tour('Joint_tournant', [(0,-48), (28,-44), (32,0), (28,26), (0,30)], Matrix.Translation(P0), 'laiton', 14)
    for t in (.3, .6): tour('Frette', [(13,-8), (23,-8), (23,8), (13,8)], repere(C0.lerp(P0, t), P0-C0), 'fer_noir', 10)

# ================= mât haubané, fil à plomb, couronne d'orientation
MX, MY = 0., -750.
SOMMET = V3((MX, MY, 6600))
L = Lot()
def sec(z, d): return carre(MX, MY, z, d)
treillis(L, sec(3200, 135), sec(3420, 135), 1, 20, 11)
treillis(L, sec(3420, 135), sec(4500, 122), 4, 20, 10)
treillis(L, sec(4500, 122), sec(6500, 62), 8, 17, 8)
for x in (-130, 130):
    for y in (-130, 130): L.fer((MX+x, MY+y, 3190), (MX+x, MY+y, 3000), 14)
for y in (-110, 110): L.fer((-XH, MY+y, 3010), (XH, MY+y, 3010), 14, 'fer_noir', 40); [L.riv((x, MY+y+(16 if y > 0 else -16), 3010), (0, 1 if y > 0 else -1, 0), 9) for x in np.linspace(-1040, 1040, 30)]
echelle_(L, (MX, MY+142, 3420), (MX, MY+72, 6400), (0,1,0), 50)
# gaine du fil à plomb : fenêtre de verre, masse de fonte dans sa baignoire, palpeurs de laiton
for x in (-42, 42):
    for y in (-42, 42): L.fer((MX+x, MY+y, 3200), (MX+x, MY+y, 4400), 5)
for z in (3520, 4000, 4400): L.pave((MX, MY, z), (96, 96, 10), 'laiton_mat')
L.pave((MX, MY+44, 3960), (90, 6, 880), 'tole'); L.pave((MX-44, MY, 3960), (6, 90, 880), 'tole')
tour('Baignoire', [(0,0), (64,0), (70,10), (70,66), (62,70), (60,14), (0,14)], Matrix.Translation((MX, MY, 3200)), 'cuivre', 24)
for k in range(4):
    a_ = k*1.5708+.785; e = V3((math.cos(a_), math.sin(a_), 0)); L.fer(V3((MX, MY, 3292))+e*68, V3((MX, MY, 3292))+e*40, 3.5, 'laiton'); L.fer(V3((MX, MY, 3292))+e*68, V3((MX, MY, 3206))+e*68, 4, 'fer_noir')
    L.fer(V3((MX, MY, 3300))+e*68, V3((MX, MY, 3190))+e*240, 2.5, 'acier')
# tête de mât : chevêtre, peson à ressort et cadran émaillé de 1,8 m
L.pave((MX, MY, 6510), (170, 170, 24), 'fonte'); tour('Pivot_tete', [(0,0), (60,0), (64,20), (40,40), (36,110), (0,114)], Matrix.Translation((MX, MY, 6520)), 'fonte', 16)
for x in (-100, 100): L.pave((MX+x, MY, 6500), (50, 50, 60), 'acier')
cadran(repere((MX, MY-150, 6350), (0,-1,-.12)), 90, 80, 60, 12)
tour('Fond_peson', [(0,0), (96,0), (96,8), (0,8)], repere((MX, MY-146, 6350.5), (0,-1,-.12)), 'fonte', 24)
for x in (-60, 60): L.fer((MX+x, MY-60, 6350), (MX+x, MY-150, 6350), 6); L.fer((MX+x, MY-60, 6510), (MX+x, MY-140, 6440), 5)
for k in range(5): L.pave((MX, MY-105, 6462+k*11), (190-k*24, 30, 9), 'acier')
# huit haubans doubles, ridoirs
for sx in (-1, 1):
    for sy in (-1, 1):
        for q in (0, 1):
            a = V3((MX+sx*(60+q*40), MY+sy*40, 6510)); b = V3((sx*(XH-60-q*150), sy*(1420), 3190)); cable('Hauban', a, b, 4.4)
            d = (b-a).normalized(); m = b-d*260
            tour('Ridoir', [(4,0), (13,14), (13,100), (4,114)], repere(m, d), 'laiton_mat', 8); tour('Chape_hauban', [(0,-20), (16,-14), (16,18), (0,24)], repere(b-d*14, d), 'fonte', 8)
            L.pave((b.x, b.y, 3195), (60, 60, 20), 'fonte')
L.fin('Mat')
PL = pivot('plomb', (MX, MY, 4390), None)
with pris(PL):
    cable('Fil_plomb', (MX, MY, 4390), (MX, MY, 3330), 2.2, 'acier_poli')
    tour('Masse_plomb', [(0,0), (8,4), (30,26), (38,56), (30,80), (10,92), (0,94)], Matrix.Translation((MX, MY, 3245)), 'laiton', 20)
    tour('Bague_plomb', [(34,52), (43,54), (43,60), (32,62)], Matrix.Translation((MX, MY, 3245)), 'fonte', 20)
# couronne fixe m 20 et pignon d'orientation
Zr = 3262.
AR = Matrix.Translation((MX, MY, Zr)); roue('Couronne_orientation', 2, 160, 14, AR, 'laiton_mat', trou=140)
tour('Chemin_couronne', [(122,-62), (150,-62), (155,-54), (155,-7), (122,-7)], AR, 'fonte', 64)
couronne_vis(AR, 147, 30, 4.5, 7)
for k in range(8): a_ = k*.785+.39; e = V3((math.cos(a_), math.sin(a_), 0)); barre('Bras_couronne', V3((MX, MY, 3215))+e*105, V3((MX, MY, 3215))+e*140, 9, 'fonte', 0, n=6)

# ================= tourelle tournante, flèche
OR = pivot('orientation', (MX, MY, 3300), None)
PIED = V3((MX, MY-250, 3360)); TETE = V3((MX, MY-2000, 8760))
FL = pivot('fleche', PIED, OR)
ang_pig = -2.45
with pris(OR):
    L = Lot()
    tour('Plateau', [(125,0), (205,0), (210,8), (210,26), (125,26)], Matrix.Translation((MX, MY, 3282)), 'peinture_rouge', 40)
    couronne_vis(Matrix.Translation((MX, MY, 3308)), 196, 20, 6, 0)
    for x in (-105, 105):
        L.pave((MX+x, MY-215, 3332), (36, 190, 56), 'fonte'); tour('Palier_fleche', [(0,-30), (44,-30), (48,0), (44,30), (0,30)], repere((MX+x, PIED.y, PIED.z), (1,0,0)), 'fonte', 16)
        graisseur((MX+x, PIED.y, PIED.z+46), UZ, 7); L.ligne((MX+x+(19 if x > 0 else -19), MY-290, 3320), (MX+x+(19 if x > 0 else -19), MY-150, 3320), (1 if x > 0 else -1, 0, 0), 32, 6)
    # tête tournante du mât
    tour('Collier_tete', [(62,0), (90,4), (90,56), (62,60)], Matrix.Translation((MX, MY, 6550)), 'laiton_mat', 20)
    for x in (-50, 50): L.fer((MX+x, MY-60, 6580), (MX+x*.6, MY-150, 6600), 11, 'fonte')
    L.fin('Tourelle')
PIG = V3((MX+176*math.cos(ang_pig), MY+176*math.sin(ang_pig), Zr))
Pp = pivot('pignon_orientation', PIG, OR)
B_, ph_ = engrener(AR, 2, 160, 16, ang_pig)
with pris(Pp):
    roue('Pignon_orientation', 2, 16, 15, B_@Matrix.Rotation(ph_, 4, 'Z'), 'acier', trou=6)
    barre('Arbre_orient', PIG-UZ*14, PIG+UZ*92, 6, 'acier_poli')
with pris(OR):
    tour('Moteur_orient', [(0,0), (34,0), (38,8), (38,64), (24,76), (0,78)], Matrix.Translation(PIG+UZ*44), 'laiton_mat', 16)
    conduite([PIG+UZ*122, PIG+UZ*160, V3((MX-60, MY-60, 3330))], 8, 'cuivre')
    boite('Bras_moteur', (MX+(PIG.x-MX)*.82, MY+(PIG.y-MY)*.82, 3330), (90, 90, 40), 'fonte', 3)

axef = (TETE-PIED).normalized(); LF = (TETE-PIED).length; uf = V3((1,0,0)); vf = axef.cross(uf).normalized()
def secf(t, w, h_): p = PIED+axef*(LF*t); return [p-uf*w-vf*h_, p+uf*w-vf*h_, p+uf*w+vf*h_, p-uf*w+vf*h_]
with pris(FL):
    L = Lot()
    treillis(L, secf(0, 100, 50), secf(.16, 160, 140), 3, 20, 10, 'peinture_rouge')
    treillis(L, secf(.16, 160, 140), secf(.72, 130, 118), 10, 20, 9, 'peinture_rouge', diag_mat='peinture_rouge')
    treillis(L, secf(.72, 130, 118), secf(.985, 56, 48), 5, 17, 8, 'fer_noir')
    barre('Axe_pied', PIED-uf*135, PIED+uf*135, 18, 'acier_poli', 2, n=12)
    for t, w, h_ in ((.16, 160, 140), (.45, 145, 129), (.72, 130, 118)):
        S = secf(t, w+9, h_+9)
        for k in range(4):
            a, b = S[k], S[(k+1) % 4]; L.fer(a, b, 11, 'fer_noir'); L.ligne(a, b, ((a+b)/2-(PIED+axef*LF*t)).normalized()*1, 32, 6)
    # tôle refaite et matricule sur le flanc
    for t in (.3, .34):
        p = PIED+axef*(LF*t)+uf*152; L.pave((0,0,0), (150, 190, 5), 'tole_rouillee' if t > .32 else 'zinc', base3(p, axef, uf))
        for i_ in np.linspace(-65, 65, 5):
            for j_ in (-82, 82): L.riv(p+axef*i_+vf*j_+uf*3, uf, 6, 'acier')
    # tête de flèche : joues, réa, lanterne
    for x in (-52, 52): plaque('Joue_tete', [capsule(230, 62, 40), cercle(0, 0, 18), cercle(120, 0, 24)], 10, base3(TETE-axef*190+uf*x, axef, uf), 'fonte', 2)
    for d in (0, -130):
        c = TETE+axef*d
        for x in (-28, 0, 28): tour('Rea', [(0,-8), (48,-8), (58,-10), (52,0), (58,10), (48,8), (0,8)], repere(c+uf*x, uf), 'acier', 20)
        barre('Axe_rea', c-uf*68, c+uf*68, 10, 'acier_poli', 1, n=8); couronne_vis(repere(c+uf*67, uf), 7, 4, 3)
    echelle_(L, PIED+axef*200+uf*190, PIED+axef*(LF*.62)+uf*168, uf, 44)
    pl = PIED+axef*(LF*.985)
    L.fer(pl, TETE+UZ*40, 8); tour('Lanterne_fleche', [(0,0), (26,4), (30,14), (30,52), (40,58), (16,72), (0,76)], Matrix.Translation(TETE+V3((0,0,36))), 'signal_rouge', 10)
    for k in range(6): a_ = k*1.047; L.fer(TETE+V3((33*math.cos(a_), 33*math.sin(a_), 38)), TETE+V3((33*math.cos(a_), 33*math.sin(a_), 96)), 2.4)
    lampe(TETE+V3((0,0,75)), 500, (1.,.2,.08), 30, parent=FL, groupe='signal')
    L.fin('Fleche')

def tendu(nom, a, b, parent):
    """pivot d'un câble : étiré le long de son axe d'une pose à l'autre"""
    p = pivot(nom, a, parent, V3(b)-V3(a)); p['L0'] = (V3(b)-V3(a)).length; return p
# tirants de flèche (tête de mât → tête de flèche)
TA = [V3((MX+x, MY-150, 6600)) for x in (-50, 50)]; TB = [TETE-axef*190+V3((x, 0, 0)) for x in (-58, 58)]
tir = []
for i in range(2):
    p = tendu('tirant_%d' % i, TA[i], TB[i], OR); tir.append(p)
    with pris(p): cable('Tirant', TA[i], TB[i], 4.6)

# ================= treuil à deux pignons (tambour Ø 200, deux étages)
Tc = V3((560, -690, 3360)); X0 = V3((1,0,0))
def yz(x, y, z): return V3((Tc.x+x, Tc.y+y, Tc.z+z))
TR = pivot('tambour', Tc, None); R1 = pivot('renvoi_av', yz(0, -29, 61.5), None); R2 = pivot('renvoi_ar', yz(0, 29, 61.5), None); MT = pivot('moteur_treuil', yz(0, 0, 80), None)
L = Lot()
for x in (-175, 135, 205):
    for y0, y1 in ((-95, 95),):
        O = [(-95, -160), (95, -160), (60, 95), (-60, 95)]
        plaque('Flasque_treuil', [O, cercle(0, 0, 20), cercle(0, -105, 28)]+([cercle(29, 61.5, 9), cercle(-29, 61.5, 9)] if x > 100 else []), 10, Matrix(((0,0,1,Tc.x+x), (1,0,0,Tc.y), (0,1,0,Tc.z), (0,0,0,1))), 'fonte', 2)
    for y in (-80, -40, 40, 80): L.riv((Tc.x+x+(6 if x > 0 else -6), Tc.y+y, Tc.z-148), (1 if x > 0 else -1, 0, 0), 7)
L.pave((Tc.x+15, Tc.y, 3206), (440, 220, 14), 'fonte')
for y in (-35, 35): L.fer(yz(135, y, 80), yz(205, y, 80), 6)
tour('Moteur_treuil', [(0,0), (30,0), (34,8), (34,76), (22,86), (0,88)], repere(yz(212, 0, 80), (1,0,0)), 'laiton_mat', 16)
for y in (-30, 30): L.fer(yz(208, y, 80), yz(208, y*2.2, -150), 8, 'fonte')
conduite([yz(285, 0, 114), yz(285, 0, 150), yz(300, -260, 150), yz(300, -260, -150)], 11, 'cuivre', coude=28)
vanne(yz(300, -260, 20), UZ, V3((0,-1,0)), 11); plaque_id(yz(215, 0, -40), (1,0,0), [('TREUIL', 12), ('60 t · 6 BRINS', 8)], 110, 50)
L.fin('Treuil_bati')
with pris(TR):
    tour('Tambour', [(0,-150), (112,-150), (116,-140), (100,-134), (96,-130), (96,80), (100,84), (116,90), (112,100), (0,100)], repere(Tc, (1,0,0)), 'acier', 32)
    for x in np.arange(-124, 76, 15): tour('Spire', [(96,-4), (101,0), (96,4)], repere(yz(x, 0, 0), (1,0,0)), 'fer_noir', 28)
    barre('Arbre_tambour', yz(-190, 0, 0), yz(220, 0, 0), 15, 'acier_poli', 1, n=12)
    for k in range(6): a_ = k*1.047; L.fer(yz(-156, 25*math.cos(a_), 25*math.sin(a_)), yz(-156, 100*math.cos(a_), 100*math.sin(a_)), 6, 'peinture_rouge')
    L.fin('Tambour_rais')
    A2 = Matrix(((0,0,1,Tc.x+172), (1,0,0,Tc.y), (0,1,0,Tc.z), (0,0,0,1)))   # X local = +Y, Y local = +Z
    roue('Treuil_roue_52', 2, 52, 20, A2, 'laiton', bras=6, trou=15)
ph2 = []
for piv, sgn in ((R1, -1), (R2, 1)):
    ang = math.atan2(61.5, sgn*29)
    B, ph = engrener(A2, 2, 52, 16, ang)
    A1 = Matrix.Translation((-24, 0, 0))@B
    with pris(piv):
        roue('Treuil_pignon_16', 2, 16, 20, B@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=8)
        barre('Arbre_renvoi', A1.translation-X0*22, B.translation+X0*42, 7, 'acier_poli', 0, n=10)
        roue('Treuil_roue_66', .8, 66, 20, A1, 'bronze', bras=5, trou=8)
with pris(MT):
    B = Matrix(((0,0,1,Tc.x+148), (1,0,0,Tc.y), (0,1,0,Tc.z+80), (0,0,0,1)))
    # calage sur le renvoi arrière
    C_ = Matrix(((0,0,1,Tc.x+148), (1,0,0,Tc.y+29), (0,1,0,Tc.z+61.5), (0,0,0,1)))
    a_ = math.atan2(18.5, -29); _, ph = engrener(C_, .8, 66, 20, a_)
    roue('Treuil_moteur_20', .8, 20, 21, B@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=4)
    barre('Arbre_moteur', yz(125, 0, 80), yz(222, 0, 80), 4.5, 'acier_poli', 0, n=8)
equipier(850, -470, 3200, .9, False)
equipier(380, -1200, 3200, .3, True, 'laiton')

# ================= câble de charge, moufle, crochet et charge
CH = 6300.                                    # longueur libre des brins au repos
PT = TETE+V3((0, -54, 0))
BR = pivot('brins', PT, OR, (0,0,-1)); BR['L0'] = CH
MF = pivot('moufle', PT-UZ*CH, OR)
with pris(BR):
    for x in (-28, 0, 28):
        for y in (0, 30): cable('Brin', PT+V3((x, y, 0)), PT+V3((x, y, -CH)), 3.6)
TC0 = yz(-60, -99, 20); TC1 = TETE-axef*130+V3((0, 58, 0))
CM = tendu('cable_treuil', TC0, TC1, None)
with pris(CM): cable('Cable_treuil', TC0, TC1, 3.6)
with pris(MF):
    L = Lot(); c = PT-UZ*CH+V3((0, 15, 0))
    for x in (-50, 50): plaque('Flasque_moufle', [capsule(150, 66, 34), cercle(0, 0, 16)], 12, base3(c+V3((x, 0, -30)), (0,0,-1), (1,0,0)), 'peinture_rouge', 2); [L.riv(c+V3((x*1.14, y, -30-z)), (1 if x > 0 else -1, 0, 0), 8, 'acier') for y, z in ((-38,0), (38,0), (0,44), (0,80), (0,130))]
    for x in (-28, 0, 28): tour('Rea_moufle', [(0,-9), (52,-9), (62,-11), (56,0), (62,11), (52,9), (0,9)], repere(c+V3((x, 0, -30)), (1,0,0)), 'acier', 20)
    barre('Axe_moufle', c+V3((-66,0,-30)), c+V3((66,0,-30)), 14, 'acier_poli', 2, n=10)
    tour('Traverse_crochet', [(0,0), (40,4), (44,30), (26,44), (0,46)], Matrix.Translation(c+V3((0,0,-206))), 'fonte', 16)
    tuyau('Crochet', [c+V3(p) for p in ((0,0,-205), (0,0,-300), (0,-45,-340), (0,-78,-390), (0,-52,-445), (0,0,-462), (0,48,-440), (0,66,-390))], 21, 'acier', rayons=[1,1,1.05,1.2,1.25,1.2,.9,.5], n=12)
    # élingues et charge : un faisceau de rails et une virole de chaudière
    k0 = c+V3((0, 0, -445)); zl = k0.z-520
    for x in (-270, 270):
        for y in (-70, 70): cable('Elingue', k0, V3((c.x+x, c.y+y, zl+62)), 5)
    rail = [(-13,0), (13,0), (13,4), (4,7), (4,13), (8,15), (8,20), (-8,20), (-8,15), (-4,13), (-4,7), (-13,4)]
    for j in range(3):
        for i in range(6-j):
            y = c.y-(5-j)*17+i*34; balayage('Rail_charge', [(c.x-380-rg.uniform(0, 30), y, zl+j*20), (c.x+380+rg.uniform(0, 30), y, zl+j*20)], rail, 'tole_rouillee' if (i+j) % 3 else 'acier')
    for x in (-270, 270):
        for p_, q_ in (((x,-105,-6), (x,105,-6)), ((x,105,-6), (x,70,66)), ((x,70,66), (x,-70,66)), ((x,-70,66), (x,-105,-6))): L.fer(V3((c.x, c.y, zl))+V3(p_), V3((c.x, c.y, zl))+V3(q_), 7, 'acier')
    L.fin('Moufle')

# guetteur de signal en haut d'une jambe : son bras à lanterne bouge
equipier(-XH-60, -200, 3200, -1.57, False, 'tole')
SG = pivot('signal', (-XH-80, 566, 3358), None)
equipier(-XH-60, 620, 3200, -1.57, False)
with pris(SG):
    L = Lot(); L.fer((-XH-80, 566, 3358), (-XH-185, 560, 3400), 5, 'acier'); L.fer((-XH-185, 560, 3400), (-XH-190, 560, 3360), 2)
    tour('Fanal', [(6,0), (14,4), (14,24), (6,30), (0,34)], Matrix.Translation((-XH-190, 560, 3330)), 'signal_rouge', 8); L.fin('Signal')
equipier(-600, 1300, 3200, 3.14, True); equipier(XH+40, 900, 3200, 1.57, False, 'tole'); equipier(-XP-60, -YP-130, 2054, -2.2, True)
# caisses, coffre à outils, réserve de galets et de câble sur le tablier arrière
L = Lot()
for x, y, w, d, h_, m in ((500, 1300, 220, 150, 110, 'peinture_verte'), (760, 1330, 140, 140, 150, 'tole_rouillee'), (-200, 1330, 300, 130, 80, 'tole'), (-1150, -1200, 150, 220, 100, 'tole_rouillee')):
    L.pave((x, y, 3200+h_/2), (w, d, h_), m); L.pave((x, y, 3200+h_+5), (w+10, d+10, 10), 'fer_noir')
    for i_ in np.linspace(-w/2+14, w/2-14, 6): L.riv((x+i_, y-d/2, 3200+h_-14), (0,-1,0), 5); L.riv((x+i_, y-d/2, 3216), (0,-1,0), 5)
    for i_ in (-w/3, w/3): L.fer((x+i_, y-d/2-4, 3200), (x+i_, y-d/2-4, 3200+h_+8), 5, 'laiton_mat')
L.fin('Magasin')
for x in (100, 180):
    for k in range(3): tour('Galet_rechange', [(16,0), (34-k,0), (34-k,22), (16,22)], Matrix.Translation((x, 1300, 3199+k*20)), 'acier', 14)
tuyau('Couronne_cable', [(-520+80*math.cos(t), 1280+80*math.sin(t), 3205+t*2.4) for t in np.linspace(0, 6*math.pi, 90)], 5, 'fer_noir', lisse=False, n=5)

# ================= ancres
ancre('regard', (RX-295, RY-HY-30, 2620), (0,-1,0), parent=MA)
ancre('prise_vapeur', (RX+340, RY-390, HB-150), (0,-1,0), parent=MA)
ancre('interaction', (-XP-140, -YP, 300), (-1,0,0), action='monter par la jambe')
ancre('poste', (330, -760, 3200), (1,0,0), metier='treuilliste')
ancre('poste', (-700, -1250, 3200), (0,-1,0), metier='guetteur')
ancre('interaction', (RX-HX-60, RY+170, 2504), (1,0,0), parent=MA, action='entrer dans la maison')
for a_, p_ in (('a', (-XH, -YH, 2054)), ('b', (-XH, 0, 3200)), ('c', (0, 1300, 3200))): ancre('chemin', p_, id='grue_'+a_, liens={'a': 'grue_b', 'b': 'grue_a,grue_c', 'c': 'grue_b'}[a_])
ancre('accroche', (-XH-90, -1500, 3000), (0,-1,0), sorte_='lanterne')
for nom, sx, sy in JAMBES:
    vapeur((sx*(XP+(XH-XP)*(1795-250)/2600), sy*(YP+(YH-YP)*(1795-250)/2600), 1770), (0,0,-1), .35, .12, .5, 'goutte', rythme=.4, parent=piv_h[nom])
    if nom in ('avg', 'ard'): vapeur((sx*(XH-150), sy*1330, 2930), (0, sy, -.3), .9, .5, 1.6, rythme=.25)

# ================= mouvements
def lis(a, b, x): t = min(1, max(0, (x-a)/(b-a))); return t*t*(3-2*t)

def engins(slew=0., leve=0., crochet=0., hx_=RX, hy_=RY, balance=0.):
    """pose la maison, la flèche, les câbles et le treuil d'un même mouvement. crochet : montée en cm"""
    placer(CX, dx=hx_-RX); placer(MA, dy=hy_-RY)
    P1 = prise(hx_, hy_); K = cinematique2(EP0, P1, LB, LB, (0, 0, -1))
    orienter(BR1, EP0, C0, EP0, K); orienter(BR2, C0, P0, K, P1)
    tourner(OR, z=slew); tourner(FL, x=leve); tourner(Pp, z=slew*11)
    bpy.context.view_layer.update()
    Ms = Matrix.Translation((MX, MY, 0))@Matrix.Rotation(math.radians(slew), 4, 'Z')@Matrix.Translation((-MX, -MY, 0))
    Ml = Matrix.Translation(PIED)@Matrix.Rotation(math.radians(leve), 4, 'X')@Matrix.Translation(-PIED)
    def poser(p, a, b):
        p.matrix_world = repere(a, b-a)@Matrix.Diagonal((1, 1, (b-a).length/p['L0'], 1))
    for i in range(2): poser(tir[i], Ms@TA[i], Ms@(Ml@TB[i]))
    tete = Ms@(Ml@PT)
    lon = max(500, tete.z-(PT.z-CH)-crochet)
    bal = Matrix.Rotation(math.radians(balance), 4, 'X')
    bas = tete+(bal@V3((0, 0, -lon)))
    poser(BR, tete, bas)
    MF.matrix_world = Ms@Matrix.Translation(Ms.inverted()@bas)
    poser(CM, TC0, Ms@(Ml@TC1))
    th = 6*crochet/100.                                  # radians au tambour (Ø 200)
    tourner(TR, x=math.degrees(th)); w2 = -th*52/16
    tourner(R1, x=math.degrees(w2)); tourner(R2, x=math.degrees(w2)); tourner(MT, x=math.degrees(-w2*66/20))

FOULEE = 600.; APPUI = .85
def marche(t):
    A = FOULEE*APPUI
    for k, (nom, sx, sy) in enumerate(JAMBES):
        u = (t-k/4) % 1.
        if u < .10: u += 1.
        if u >= .25:  y = -A/2+A*(u-.25)/APPUI; z = 0.; s = None
        else: s = (u-.10)/.15; y = A/2-A*lis(.18, .82, s); z = 150*min(lis(0, .25, s), lis(0, .25, 1-s))
        placer(piv_h[nom], dy=y)
        placer(piv_f[nom], dx=-sx*z*(XP-XH)/2600, dy=-sy*z*(YP-YH)/2600, dz=z)
        tourner(piv_s[nom], x=(2.5*math.sin(2*math.pi*s) if s is not None else 0.))
        th = y/14.
        tourner(piv_pig[nom], x=math.degrees(th)); tourner(piv_mot[nom], x=math.degrees(-th*7))
    # la maison tourne sans s'arrêter, toujours à l'opposé de la jambe levée : 2,6 m/s au lieu d'un bond de 9 m
    th_ = 2*math.pi*(t-.175)-math.pi/4; th_ -= .11*math.sin(4*(th_+math.pi/4))      # elle s'attarde pendant la levée
    c_, s_ = math.cos(th_), math.sin(th_)
    hx_ = 480*math.copysign(abs(c_)**.7, c_); hy_ = 480*math.copysign(abs(s_)**.7, s_)
    vie(t, 2, 1.6)
    engins(slew=.8*onde(t, 1, .1), leve=.35*onde(t, 4, .3), crochet=0, hx_=hx_, hy_=hy_, balance=1.2*onde(t, 4))
    tourner(PL, x=1.4*onde(t, 4, .1), y=1.1*onde(t, 4, .35))
    tourner(SG, x=22*onde(t, 4))

def vie(t, f=1, marcheur=1.):
    """l'équipe : se tourne, se penche, piétine ; chacun à son heure"""
    for i, p in enumerate(EQUIPE):
        k = i*.137; h = f*(1+i % 2)
        tourner(p, z=28*onde(t, h, k)+9*onde(t, 3*f, k*2), x=6*marcheur*onde(t, 2*f, k+.2), y=3.5*onde(t, 4*f, k))

def repos(t):
    vie(t)
    engins(slew=1.6*onde(t), leve=.5*onde(t, 1, .3), crochet=14*onde(t, 1, .55), hx_=RX+16*onde(t), hy_=RY+10*onde(t, 2), balance=.8*onde(t, 2))
    tourner(PL, x=.35*onde(t, 3), y=.25*onde(t, 2, .2)); tourner(SG, x=10*onde(t, 1, .2))

def travail(t):
    # pivoter, descendre, reprendre, lever : la maison recule de 2,9 m avant que la charge ne parte
    vie(t, 2)
    s = 16*math.sin(2*math.pi*t); leve = 3.5*math.sin(2*math.pi*t)**2
    montee = -330*lis(.08, .42, t)+330*lis(.55, .92, t)
    r = lis(0, .16, t)-lis(.84, 1, t)
    a = math.radians(s)
    engins(slew=s, leve=leve, crochet=montee, hx_=RX+(150-290*math.sin(a))*r, hy_=RY+(290*math.cos(a)-60)*r, balance=1.6*math.sin(2*math.pi*3*t)*(1-r*.5))
    tourner(PL, x=.9*math.sin(2*math.pi*2*t), y=.7*math.sin(2*math.pi*t)); tourner(SG, x=35*math.sin(2*math.pi*4*t))

cycle('repos', 6., repos)
cycle('marche', 14., marche, avance=FOULEE*.01)
cycle('travail', 12., travail)
exporter(dict(titre='Grue marcheuse', resume='Aplomb, série III : la grue qui marche, sa maison pour contrepoids, sa flèche à 88 m.', fiche='docs/bestiaire/colosses-de-chantier/grue-marcheuse.md', famille='colosses de chantier', metier='levage hors rail'), taille=(0, 0, 8840), tolerer=('Graduation', 'Filament', 'Ampoule'))
