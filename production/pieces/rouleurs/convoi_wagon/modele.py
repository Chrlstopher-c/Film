"""Benne du convoi minier « la Longue » (BES-ROUL-MINE-04, 05, 06), attelée derrière convoi_locomotive.
Parti de forme : un grand entonnoir de tôle cerclé de laiton, posé bas sur deux bogies courts, coiffé d'une bosse de
houille en deux bosses, porté à ses bouts par quatre goussets rouges ajourés ; à droite la mécanique d'ouverture (deux roues de laiton qui se mordent, vérin, deux
bielles), à gauche les contrepoids, le treuil de secours, l'accumulateur et l'échelle ; sous la queue un bec d'acier
qui suit la crémaillère. Énergie : huile 80 bar de la conduite à raccords souples, vérin, roues z 30, bielles, manivelles
d'axe, deux portes de fond ; les contrepoids referment. Pertes : gouttes d'huile, poussier. Geste : il secoue, ouvre,
vomit sa charge, claque et se referme."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from meca import _developpante
demarrer('convoi_wagon', 'vehicule', tol=.34)
import base, meca

# ---------------- visserie allégée, comme sur la motrice
def tetes(P, N, r, mat='laiton_mat', h=.7, n=4):
    a = np.arange(n)*2*np.pi/n; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-.3], np.c_[.66*r*np.cos(a), .66*r*np.sin(a), 0*a+h*r]]; V = []; F = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); V.append(B@Q.T+np.array(p)); k = 2*n*i
        F += [[k+j, k+(j+1) % n, k+n+(j+1) % n, k+n+j] for j in range(n)]+[[k+n+j for j in range(n)]]
    return maillage('Rivets', np.concatenate(V), F, mat, lisse=70.)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): return tetes([p], [n], r*1.35, mat, .9, 4)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n
    return tetes([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.35, mat, .9, 4)
def graisseur(p, n, r=.45): return tour('Graisseur', [(r*.5,-r*.5), (r*.5,r*.6), (r,r*.9), (r,r*2.2), (0,r*2.9)], repere(p, n), 'laiton', 6)
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.02):
    o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = .04; return o
for m_ in (base, meca): m_.vis, m_.couronne_vis, m_.graisseur, m_.texte = vis, couronne_vis, graisseur, texte

X, Y, Z = UX, UY, UZ; TAU = 2*math.pi
def vec(*a): return V3(a)
class use_:
    def __init__(s, **k): s.k = k
    def __enter__(s): s.av = set(bpy.data.objects)
    def __exit__(s, *a):
        for o in set(bpy.data.objects)-s.av:
            if o.type in ('MESH', 'CURVE'):
                for c, v in s.k.items(): o[c] = v
def clous(a, b, n, pas=12., r=1.4, mat='bronze'):
    a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/pas))+1); return tetes([a.lerp(b, t) for t in np.linspace(0, 1, k)], [V3(n)]*k, r, mat)
def rond(a, b, r, mat, n=10, nom='Tige'): return barre(nom, a, b, r, mat, n=n)
def disque(p, d, r, ep, mat, n=None, nom='Disque', b=.4): return tour(nom, arrondir([(0,0), (r,0), (r,ep), (0,ep)], b), repere(p, d), mat, n)
def bande(a, b, l, e, mat, haut, nom='Bande'): return balayage(nom, [a, b], [(-l/2,-e/2), (l/2,-e/2), (l/2,e/2), (-l/2,e/2)], mat, haut)
def dalle(nom, q, ep, ref, mat):
    """panneau quadrilatère ou polygone plan, épaissi vers l'extérieur (ref : point intérieur)"""
    q = [V3(p) for p in q]; n = (q[1]-q[0]).cross(q[2]-q[0]).normalized(); c = sum(q, V3((0,0,0)))/len(q)
    if n.dot(c-V3(ref)) < 0: n = -n
    k = len(q); V = q+[p+n*ep for p in q]; F = [list(range(k)), list(range(2*k-1, k-1, -1))]+[[i, k+i, k+(i+1) % k, (i+1) % k] for i in range(k)]
    o = maillage(nom, V, F, mat); o.data.update()
    return o, n

CAI = pivot('caisse', (0, 0, 100))
rg = np.random.default_rng(1187)

# =============== géométrie de l'entonnoir
ZB, ZM, ZT, ZH = 108., 190., 265., 235.        # fond, début des faces droites, bord, fin des pentes de bout
WB, WT = 60., 116.                            # demi-largeur au fond et en haut
def yfin(z): return 90+(min(z, ZH)-ZB)*210/(ZH-ZB)   # demi-longueur au niveau z
def wfin(z): return WB+(min(z, ZM)-ZB)*(WT-WB)/(ZM-ZB)
INT = vec(0, 0, 200)

with pris(CAI):
    with use_(suie=.55, huile=.15):
        for s in (1, -1):
            # face inclinée (bas) puis face droite (haut)
            q = [(s*WB, -90, ZB), (s*WB, 90, ZB), (s*WT, yfin(ZM), ZM), (s*WT, -yfin(ZM), ZM)]
            o, n = dalle('Flanc_bas', q, 2.6, INT, 'peinture_verte')
            q2 = [(s*WT, -yfin(ZM), ZM), (s*WT, yfin(ZM), ZM), (s*WT, 300, ZH), (s*WT, 300, ZT), (s*WT, -300, ZT), (s*WT, -300, ZH)]
            dalle('Flanc_haut', q2, 2.6, INT, 'peinture_verte')
            # nervures verticales rivetées et lisse basse
            for y in (-222, -148, -76, 0, 76, 148, 222):
                if s > 0 and y == 0: continue
                zz = min(ZT, max(ZB+4, ZB+(abs(y)-90)*(ZH-ZB)/210+4))
                if zz < ZM-6: a = vec(s*(wfin(zz)+3.2), y, zz); b = vec(s*(WT+3.2), y, ZM); bande(a, b, 8, 2.6, 'fer_noir', (s, 0, -.7), 'Nervure_bas'); clous(a.lerp(b, .08)+vec(s*1.6,0,0), a.lerp(b, .92)+vec(s*1.6,0,0), (s,0,-.5), 13, 1.5)
                a = vec(s*(WT+3.4), y, max(ZM, zz)-2); b = vec(s*(WT+3.4), y, ZT); bande(a, b, 8, 2.6, 'fer_noir', (s, 0, 0), 'Nervure_haut'); clous(a+vec(s*1.6,0,4), b+vec(s*1.6,0,-6), (s,0,0), 13, 1.5)
            bande((s*(WT+3), -yfin(ZM)-2, ZM), (s*(WT+3), yfin(ZM)+2, ZM), 7, 3, 'fer_noir', (s, 0, 0), 'Lisse_pli')
            clous((s*(WT+4.8), -215, ZM), (s*(WT+4.8), 215, ZM), (s,0,0), 19, 1.6, 'laiton_mat')
            zc_ = 132; bande((s*(wfin(zc_)+2.6), -yfin(zc_)+3, zc_), (s*(wfin(zc_)+2.6), yfin(zc_)-3, zc_), 7, 2.6, 'laiton_mat', (s*(ZM-ZB), 0, -(WT-WB)), 'Ceinture_basse')
            clous((s*(wfin(zc_)+4.2), -yfin(zc_)+10, zc_), (s*(wfin(zc_)+4.2), yfin(zc_)-10, zc_), (s*(ZM-ZB), 0, -(WT-WB)), 15, 1.7, 'fer_noir')
            # arête des pentes de bout
            for e in (-1, 1):
                bande((s*(wfin(ZB)+2), e*(90+2), ZB), (s*(WT+1), e*yfin(ZM), ZM), 6, 5, 'fer_noir', (s, 0, -.5), 'Arete')
                bande((s*(WT+1), e*yfin(ZM), ZM), (s*(WT+1), e*300, ZH), 6, 5, 'fer_noir', (s, 0, 0), 'Arete')
                bande((s*(WT+1), e*300, ZH-2), (s*(WT+1), e*300, ZT), 6, 5, 'fer_noir', (s, e*.01, 0), 'Arete')
        # bouts
        for e in (-1, 1):
            q = [(-WB, e*90, ZB), (WB, e*90, ZB), (WT, e*yfin(ZM), ZM), (WT, e*300, ZH), (-WT, e*300, ZH), (-WT, e*yfin(ZM), ZM)]
            o, n = dalle('Bout_pente', q, 2.6, INT, 'tole' if e > 0 else 'peinture_verte')
            dalle('Bout_droit', [(-WT, e*300, ZH), (WT, e*300, ZH), (WT, e*300, ZT), (-WT, e*300, ZT)], 2.6, INT, 'peinture_verte')
            nn = vec(0, e*(ZH-ZB), -210).normalized()
            for x in (-70, 0, 70):
                a = vec(x*.45, e*92, ZB+2)+nn*4; b = vec(x, e*299, ZH-1)+nn*4
                bande(a, b, 9, 3, 'fer_noir', nn, 'Nervure_bout'); clous(a.lerp(b, .06)+nn*1.8, a.lerp(b, .94)+nn*1.8, nn, 17, 1.7)
            for k in (0, 1):
                z = 126 if k == 0 else 182; y = e*yfin(z); a = vec(-wfin(z), y, z)+nn*3.4; b = vec(wfin(z), y, z)+nn*3.4
                bande(a, b, 6, 2.4, 'fer_noir', nn, 'Traverse_bout'); clous(a+vec(6,0,0)+nn*1.4, b-vec(6,0,0)+nn*1.4, nn, 16, 1.5)
            clous((-108, e*302.7, ZH+4), (108, e*302.7, ZH+4), (0,e,0), 13, 1.6, 'laiton_mat')
    # bord supérieur roulé de laiton, et bronze aux angles
    with use_(suie=.35):
        P = [(-WT-1, -300, ZT), (WT+1, -300, ZT), (WT+1, 300, ZT), (-WT-1, 300, ZT)]
        for i in range(4):
            a, b = vec(*P[i]), vec(*P[(i+1) % 4]); tuyau('Ourlet', [a, b], 4.6, 'laiton_mat', False, n=12)
            disque(a-Z*6, Z, 6.4, 12, 'bronze', 12, 'Coin_bord', 1.4); disque(a+Z*5.6, Z, 2.8, 3, 'laiton', 8, 'Bouchon_coin')
            clous(a.lerp(b, .03)+Z*4.4, a.lerp(b, .97)+Z*4.4, Z, 21, 1.4, 'fer_noir')

    # ---------- greffe : panneau d'une autre rame (bleu), vis dépareillées, ancien numéro barré
    with use_(suie=.5, huile=.1):
        xx = WT+2.55
        dalle('Greffe_panneau', [(xx, -66, ZM+5), (xx, -6, ZM+7), (xx, -3, ZT-9), (xx, -70, ZT-7)], 1.6, (0, -36, 220), 'peinture_creme')
        tetes([vec(xx+1.8, y, z) for y, z in ((-62,201), (-46,202), (-28,202), (-10,203), (-64,251), (-47,252), (-24,250), (-8,249), (-65,226), (-7,228))], [X]*10, 2.4, 'fer_noir')
        texte('2-14', base3((xx+1.63, -36, 236), Y, X), 17, 'encre')
        boite('Biffure', (xx+1.85, -36, 234), (.6, 46, 2.2), 'peinture_rouge', .2)
        texte('III', base3((xx+1.63, -36, 213), Y, X), 24, 'encre_rouge')
    with use_(suie=.55):
        for s_ in (1, -1):
            x = s_*(WT+2.9)
            bande((x, -298, 253), (x, 298, 253), 7, 2.2, 'peinture_rouge', (s_, 0, 0), 'Lisere_rouge')
            for z in (248.6, 257.4): bande((x+s_*.3, -298, z), (x+s_*.3, 298, z), 2.2, 2.6, 'laiton_mat', (s_, 0, 0), 'Filet_laiton')
            tetes([vec(x+s_*1.1, y, 253) for y in np.arange(-285, 290, 38)], [V3((s_,0,0))]*16, 2.1, 'laiton')
    # pièce de tôle rouillée sur le bout arrière
    with use_(suie=.8):
        nn = vec(0, ZH-ZB, -210).normalized(); u = vec(0, 210, ZH-ZB).normalized(); c = vec(38, yfin(160), 160)+nn*1.6
        dalle('Rustine', [c+X*-24-u*22, c+X*22-u*18, c+X*25+u*24, c+X*-20+u*20], 1.2, c-nn*20, 'tole_rouillee')
        tetes([c+X*a+u*b+nn*1.3 for a, b in ((-19,-17), (0,-15), (18,-14), (21,3), (20,19), (0,18), (-16,16), (-21,0))], [nn]*8, 2., 'fer_noir')
    # plaques
    with use_(suie=.3):
        plaque_id((-WT-2.62, -112, 232), -X, [('BENNE 3', 7.5), ('PROPRIÉTÉ DE LA FONDERIE', 3.5), ('SÉRIE 1187-B · TARE 8 T', 3.2)], 74, 30)
        plaque_id((-WT-2.62, 112, 232), -X, [('PESÉE AU DÉPART ET AU RETOUR', 3.6), ('TOUT BLOC MANQUANT S’INSCRIT', 3.6), ('AU LIVRET', 3.6)], 82, 26, 'fer_blanc')
        plaque_id((WT+2.62, 112, 224), X, [('13,3 T', 11), ('NE RIEN AJOUTER', 4)], 66, 32, 'laiton')

# trappes de décolmatage sur les pans bas, et la pique pour crever les voûtes de houille
with pris(CAI), use_(suie=.6, huile=.2):
    for s in (1, -1):
        u = vec(s*(WT-WB), 0, ZM-ZB).normalized(); nn = vec(s*(ZM-ZB), 0, -(WT-WB)).normalized()
        for y in (-112, 112):
            c = vec(s*(wfin(160)+2.6), y, 160); F = base3(c+nn*.9, V3((0, s, 0)), nn)
            plaque('Trappe', [rectangle(34, 28, 6)], 2.4, F, 'fer_noir', .8)
            couronne_vis(F@Matrix.Translation((0, 0, 1.4)), 17.5, 6, 1.6, 0, 'laiton')
            rond(c+nn*1.6+V3((0,-9,0)), c+nn*5+V3((0,-9,0)), 1.4, 'acier', 6, 'Pied_poignee'); rond(c+nn*1.6+V3((0,9,0)), c+nn*5+V3((0,9,0)), 1.4, 'acier', 6, 'Pied_poignee'); rond(c+nn*5+V3((0,-11,0)), c+nn*5+V3((0,11,0)), 1.7, 'acier_poli', 8, 'Poignee_trappe')
    zp = 196; xp = -(WT+9)
    for y in (-62, 50): tuyau('Crochet_pique', [(-WT-2, y, zp+2), (xp, y, zp-3), (xp, y, zp+5)], 1.3, 'fer_noir', False, n=6)
    rond((xp, -84, zp), (xp, 92, zp), 1.7, 'acier', 8, 'Pique'); rond((xp, 90, zp), (xp, 104, zp), 2.6, 'laiton', 8, 'Pommeau_pique'); tour('Pointe_pique', [(0,0), (2.6,1), (0,13)], repere((xp, -83, zp), (0, -1, 0)), 'acier_poli', 6)

# =============== houille : surface en bosse, déjetée vers l'arrière, puis des blocs
CHG = pivot('charge', (0, 0, ZT-4), CAI)
def haut_tas(x, y):
    a = max(0., 1-(x/120)**4)*max(0., 1-(y/303)**4)
    return 254+a*(52*math.exp(-((x+18)/70)**2-((y-75)/105)**2)+34*math.exp(-((x-30)/55)**2-((y+165)/70)**2)+5)
BASEC = [(math.cos(TAU*i/6), math.sin(TAU*i/6)) for i in range(6)]
def caillou(p, r, nom='Houille'):
    V = []
    for k, (h, rr) in enumerate(((-.55, .7), (.15, 1.0), (.7, .55))):
        for i, (c, s) in enumerate(BASEC[::2] if k == 2 else BASEC[1::2] if k == 0 else BASEC[::2]):
            V.append((c*rr, s*rr, h))
    V = np.array([(math.cos(TAU*i/4+.3)*.85, math.sin(TAU*i/4+.3)*.85, -.3) for i in range(4)]+[(math.cos(TAU*i/4), math.sin(TAU*i/4), .25) for i in range(4)]+[(.15, .1, .85), (0, 0, -.75)])*r*rg.uniform(.65, 1.15, (10, 1))
    Q = np.array(Matrix.Rotation(rg.uniform(0, 6.28), 3, 'Z')@Matrix.Rotation(rg.uniform(-1.2, 1.2), 3, 'X'))
    V = V@Q.T+np.array(p); F = []
    for i in range(4):
        j = (i+1) % 4; F += [(i, j, 4+j, 4+i), (4+i, 4+j, 8), (j, i, 9)]
    return maillage(nom, V, F, 'charbon', lisse=25.)
# au vidage le milieu s'ouvre en entonnoir et les deux bouts glissent le long des pentes : la benne montre son vide
CHB = {e: pivot(f'charge_bout_{"av" if e < 0 else "ar"}', (0, e*300, 249), CAI) for e in (-1, 1)}
def nappe(y0, y1, ny, x0=-117., x1=117., nx=15, creux=0.):
    xs = np.linspace(x0, x1, nx); ys = np.linspace(y0, y1, ny)
    V = [vec(x+rg.uniform(-4,4)*(0 < i < nx-1), y+rg.uniform(-4,4)*(0 < j < ny-1), haut_tas(x, y)-5+rg.uniform(-2, 3)-creux*(abs(y) > 148)) for i, x in enumerate(xs) for j, y in enumerate(ys)]
    F = [(i*ny+j, (i+1)*ny+j, (i+1)*ny+j+1, i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]
    maillage('Tas', V, F, 'charbon', lisse=30.)
CAILLOUX = []
for i in range(540):
    x = rg.uniform(-106, 106); y = rg.uniform(-290, 290); CAILLOUX.append((x, y, haut_tas(x, y)-rg.uniform(3, 7), rg.uniform(6.5, 13.5)))
for i in range(40):
    x = rg.uniform(-95, 95)*.7; y = rg.uniform(20, 140) if i % 3 else rg.uniform(-200, -130); CAILLOUX.append((x, y, haut_tas(x, y)+rg.uniform(-4, 1), rg.uniform(10, 16)))
CHV = {s: pivot(f'charge_{"g" if s < 0 else "d"}', (s*108, 0, 244), CHG) for s in (-1, 1)}
for piv, x0, x1, nx, y0, y1, ny, creux, dans in (
        (CHV[-1], -117., 1., 8, -165., 165., 20, 4., lambda x, y: x < 0 and -150 <= y < 150),
        (CHV[1], -1., 117., 8, -165., 165., 20, 4., lambda x, y: x >= 0 and -150 <= y < 150),
        (CHB[-1], -117., 117., 15, -299.5, -150., 10, 0., lambda x, y: y < -150),
        (CHB[1], -117., 117., 15, 150., 299.5, 10, 0., lambda x, y: y >= 150)):
    with pris(piv), use_(suie=1.0):
        nappe(y0, y1, ny, x0, x1, nx, creux)
        for x, y, z, r in CAILLOUX:
            if dans(x, y): caillou((x, y, z), r)

# =============== chargement qui tombe (caché dans l'entonnoir au repos)
CHUTES = []; NCH = 16
for k in range(NCH):
    x0 = (-30, 12, 34, -8)[k % 4]+rg.uniform(-6, 6); y0 = (-62, 30, -14, 66, -40, 10, 48, -2)[k % 8]+rg.uniform(-6, 6); z0 = 134+(k % 3)*12
    p = pivot(f'chute_{k}', (x0, y0, z0), CAI)
    with pris(p), use_(suie=1.0):
        for i in range(15): caillou((x0+rg.uniform(-16, 16), y0+rg.uniform(-15, 15), z0+rg.uniform(-30, 56)), rg.uniform(7.5, 15.5), 'Chute')
    CHUTES.append(p)

# =============== CHÂSSIS
YF0, YF1 = -330, 320
with pris(CAI):
    for s in (1, -1):
        with use_(huile=.35, suie=.55):
            ajours = [[(y+20*math.cos(a), 92+6*math.sin(a)) for a in np.linspace(0, TAU, 14)[:-1]] for y in (-270, -150, 150, 270)]
            plaque('Longeron', [[(YF0, 82), (YF0, 104), (YF1, 104), (YF1, 82), (130, 74), (-130, 74)]]+ajours, 4.6, base3((s*64, 0, 0), Y, X), 'fer_noir', .8)
            balayage('Semelle', [(s*64, YF0+2, 104), (s*64, YF1-2, 104)], [(-4.4,-1.6), (4.4,-1.6), (4.4,1.6), (-4.4,1.6)], 'laiton_mat')
            clous((s*66.8, YF0+8, 99), (s*66.8, YF1-8, 99), X*s, 19, 1.4)
            # deux goussets ajourés portent les pentes de bout : la charge descend droit dans le longeron
            for e in (-1, 1):
                zp = lambda y: ZB+(y-90)*(ZH-ZB)/210+1.5
                trous = [[(152, 111), (190, 111), (190, zp(190)-17), (152, zp(152)-12)], [(204, 111), (250, 111), (250, zp(250)-17), (204, zp(204)-15)], [(264, 111), (300, 111), (294, zp(290)-18), (264, zp(264)-16)]]
                with use_(suie=.6, huile=.25):
                    plaque('Gousset', [[(e*y, z) for y, z in [(132, 103), (318, 103), (303, zp(294)), (286, zp(286)), (132, zp(132))]]]+[[(e*y, z) for y, z in t] for t in trous], 4.2, base3((s*65, 0, 0), Y, X), 'peinture_rouge', .9)
                    bande((s*65, e*134, zp(134)-4), (s*65, e*288, zp(288)-4), 8.4, 3, 'fer_noir', (0, -e*(ZH-ZB), 210), 'Semelle_gousset')
                    for y in (197, 257): bande((s*67.6, e*y, 104), (s*67.6, e*y, zp(y)-6), 6, 1.6, 'fer_noir', (s, 0, 0), 'Raidisseur')
                    tetes([vec(s*68.6, e*y, z) for y in (197, 257) for z in np.linspace(108, zp(y)-12, 4)], [V3((s,0,0))]*8, 1.6, 'laiton_mat')
                    clous((s*67.2, e*140, 107), (s*67.2, e*312, 107), (s,0,0), 19, 1.7, 'laiton_mat')
    for y in (YF0+5, -205, -112, 112, 205, YF1-5):
        with use_(suie=.6): boite('Traverse', (0, y, 90), (130, 12, 15), 'fer_noir', 1.2)

# =============== AXES de porte, portes, contrepoids, bielles, roues
SA = vec(0, -90, ZB); SB = vec(0, 90, ZB); Dmax = 75.
PA = pivot('porte_avant', SA, CAI); PB = pivot('porte_arriere', SB, CAI)
for e, P_, S in ((-1, PA, SA), (1, PB, SB)):
    y0 = S.y; y1 = e*1.2        # bord libre au milieu
    with pris(P_):
        with use_(huile=.6, suie=.6):
            rond((-113, y0, ZB), (113, y0, ZB), 3.4, 'acier', 10, 'Axe_porte')
            ya, yb = sorted((y0-e*2, y1))
            boite('Porte', (0, (ya+yb)/2, ZB-1.4), (116, yb-ya, 3.6), 'tole', .9)
            for x in (-42, -14, 14, 42):
                bande((x, y0, ZB-5), (x, y1+e*3, ZB-5), 7, 4.4, 'fer_noir', Z, 'Nervure_porte')
                tetes([vec(x, y0-e*d, ZB-7.1) for d in (12, 34, 56, 78)], [-Z]*4, 1.7, 'bronze')
            bande((-58, y1+e*1.8, ZB-1.4), (58, y1+e*1.8, ZB-1.4), 3.6, 5.2, 'acier_poli', Z, 'Levre_luisante')
            clous((-52, y0-e*8, ZB+.7), (52, y0-e*8, ZB+.7), Z, 16, 1.3, 'fer_noir')
            for x in (-57, 57): bande((x, y0, ZB-1), (x, y1, ZB-1), 2.6, 6, 'fer_noir', Z, 'Joue_porte')
    # paliers sur longerons (fixes)
    with pris(CAI), use_(huile=.8):
        for s in (1, -1):
            boite('Palier_axe', (s*64, y0, ZB-3), (11, 18, 14), 'bronze', 2.5)
            disque((s*69, y0, ZB), X*s, 7, 3, 'bronze', 14, 'Chapeau_axe'); couronne_vis(repere((s*72, y0, ZB), X*s), 5, 4, .8, 0, 'fer_noir'); graisseur((s*64, y0+e*7, ZB+4), Z, 1.5)

# contrepoids (côté gauche seulement, deux axes) : retombent et referment
CPL = 52.
for e, P_, S in ((-1, PA, SA), (1, PB, SB)):
    ang = math.radians(-12)
    w = vec(-107, S.y+e*CPL*math.cos(ang), ZB+CPL*math.sin(ang))
    with pris(P_), use_(huile=.35, suie=.5):
        d = (w-vec(-107, S.y, ZB)).normalized()
        plaque('Bras_contrepoids', [capsule(CPL, 8, 5.4)], 4, base3((-107, S.y, ZB), d, -X), 'fer_noir', .8)
        disque((-110, S.y, ZB), -X, 7.4, 5, 'fonte', 14, 'Moyeu_contrepoids'); vis((-115, S.y, ZB), -X, 3.2, 'laiton')
        tour('Contrepoids', arrondir([(0,0), (14,0), (15.4,2), (15.4,11), (14,13), (0,13)], 1.6), repere((-101, w.y, w.z), -X), 'fonte', 20)
        tour('Bandeau_poids', [(15.6,4.2), (16.2,5), (16.2,8), (15.6,8.8)], repere((-101, w.y, w.z), -X), 'peinture_rouge', 20)
        couronne_vis(repere((-114, w.y, w.z), -X), 9, 4, 1.5, 0, 'acier')
        texte('41 KG' if e < 0 else '38 KG', base3((-114.03, w.y, w.z), -Y, -X), 4.6, 'email_blanc')

# manivelles (côté droit) calculées
G = {'A': vec(0, -30, 150), 'B': vec(0, 30, 150)}
RP, CR, BETA0, G0 = 22., 22., 130., 230.
def pinA(dg): a = math.radians(G0+dg); return (G['A'].y+RP*math.cos(a), G['A'].z+RP*math.sin(a))
def crankA(d): b = math.radians(BETA0-d); return (SA.y+CR*math.cos(b), SA.z+CR*math.sin(b))
L_BIELLE = math.dist(pinA(0), crankA(0))
def angle_roue(d):
    """angle de la roue avant qui ouvre la porte de d degrés (bielle de longueur exacte)"""
    g = 0.; E = crankA(d); n = max(1, int(abs(d)/2)+1)
    for i in range(1, n+1):
        E = crankA(d*i/n)
        for k in range(12):
            f = math.dist(pinA(g), E)-L_BIELLE; df = (math.dist(pinA(g+.01), E)-math.dist(pinA(g-.01), E))/.02
            if abs(df) < 1e-6: break
            g -= max(-8, min(8, f/df))
    return g

# roues dentées m 20 mm, z 30 : entraxe 600 mm, sens opposés
XG = 113.
MA = base3((XG, G['A'].y, G['A'].z), Y, X); ROT0 = 0.3
MB, phB = engrener(MA, 2., 30, 30, 0., ROT0)
RA = pivot('roue_avant', (XG, -30, 150), CAI); RB = pivot('roue_arriere', (XG, 30, 150), CAI)
for nom_, R_, M_, ph, sx in (('A', RA, MA, ROT0, 1), ('B', RB, MB, phB, -1)):
    c = M_.translation
    with pris(R_), use_(huile=.55, suie=.2):
        roue('Roue_ouverture_'+nom_, 2., 30, 6.4, M_@Matrix.Rotation(ph, 4, 'Z'), 'laiton', trou=4.2, bras=5, moyeu=9, jante=4)
        disque((XG+3, c.y, c.z), X, 7.4, 3.4, 'bronze', 16, 'Moyeu_roue'); couronne_vis(repere((XG+6.4, c.y, c.z), X), 5, 4, .8)
        rond((XG-7, c.y, c.z), (XG+8, c.y, c.z), 3.4, 'acier', 12, 'Arbre_roue')
        # maneton de bielle (face extérieure)
        py, pz = pinA(0); py = py if nom_ == 'A' else -py
        plaque('Toile_maneton', [capsule(RP, 8, 5.4)], 2.6, base3((XG+4, c.y, c.z), vec(0, py-c.y, pz-c.z), X), 'fer_noir', .7)
        rond((XG-1, py, pz), (XG+10, py, pz), 2.8, 'acier_poli', 10, 'Maneton'); disque((XG+10, py, pz), X, 4.2, 2.2, 'laiton_mat', 10, 'Ecrou_maneton')
with pris(CAI), use_(huile=.4, suie=.4):
    # flasques de support des deux roues
    for s in (-1, 1):
        yc = s*30
        plaque('Flasque', [[(yc-14, 112), (yc+14, 112), (yc+9, 146), (yc+9, 156), (yc-9, 156), (yc-9, 146)], [(yc-5, 120), (yc+5, 120), (yc+3, 138), (yc-3, 138)]], 3.4, base3((XG-7.5, 0, 0), Y, X), 'fonte', .8)
        disque((XG-10, yc, 150), X, 8, 3.4, 'bronze', 16, 'Palier_roue'); graisseur((XG-9, yc, 157), Z, 1.6)
        rond((XG-7, yc, 116), (62, yc, 100), 4.4, 'fer_noir', 8, 'Potence_flasque')
    boite('Semelle_flasques', (XG-7.5, 0, 114), (6, 94, 8), 'fer_noir', 1.2)
    rond((XG-8, -44, 114), (62, -108, 98), 3.6, 'fer_noir', 8, 'Contrefiche'); rond((XG-8, 44, 114), (62, 108, 98), 3.6, 'fer_noir', 8, 'Contrefiche')

# bielles (roue -> manivelle d'axe) : pivots orientés à chaque image
BIELLES = []
for nom_, P_, e, R_ in (('A', PA, -1, RA), ('B', PB, 1, RB)):
    m = (lambda v: v) if nom_ == 'A' else (lambda v: (-v[0], v[1]))
    P0 = m(pinA(0)); E0 = m(crankA(0)); XB = 119.
    a = vec(XB, P0[0], P0[1]); b = vec(XB, E0[0], E0[1])
    with pris(P_), use_(huile=.7):
        S = SA if nom_ == 'A' else SB
        plaque('Manivelle_axe', [capsule(CR, 8, 5.6)], 3.6, base3((XB+3.8, S.y, S.z), b-vec(XB, S.y, S.z), X), 'acier', .8)
        disque((XB+5, S.y, S.z), X, 6.2, 3, 'laiton', 14, 'Ecrou_axe_porte'); rond((XB-3, E0[0], E0[1]), (XB+6, E0[0], E0[1]), 2.4, 'acier_poli', 10, 'Axe_crosse')
    B = pivot('bielle_'+nom_, a, CAI); BIELLES.append((B, nom_, a, b))
    with pris(B), use_(huile=.75):
        L = (b-a).length; F = base3(a, b-a, X)
        plaque('Bielle', [capsule(L, 6, 5.4), cercle(0, 0, 3), cercle(L, 0, 2.6)], 3, F, 'acier_poli', .8)
        for x0, r in ((0, 5.6), (L, 5.)): tour('Bague', [(r*.55, -2.2), (r*.85, -2.2), (r*.85, 2.2), (r*.55, 2.2), (r*.55, -2.2)], F@Matrix.Translation((x0, 0, 0)), 'bronze', 14)

# vérin d'huile sur la roue avant
pV = vec(124, -30+20*math.cos(math.radians(-10)), 150+20*math.sin(math.radians(-10))); bV = vec(124, 40, 96)
with pris(RA), use_(huile=.8): rond((XG+2, pV.y, pV.z), (127, pV.y, pV.z), 2.6, 'acier_poli', 10, 'Axe_chape'); disque((127, pV.y, pV.z), X, 3.8, 1.8, 'laiton_mat', 10, 'Ecrou_chape')
with use_(huile=.85):
    verin(bV, pV, D=8.4, tige=3.2, sortie=.45, mat='fonte', prises=True, pivots=(CAI, RA))
with pris(CAI), use_(huile=.6, suie=.3):
    rond((64, 40, 93), (126, 40, 96), 4.4, 'fonte', 8, 'Console_verin'); disque((118, 40, 96), X, 6.4, 3, 'bronze', 12, 'Chape_fond')
    vapeur((124, 20, 118), (0, 0, -1), .25, .05, .3, genre='goutte', rythme=.6, parent=CAI)

# treuil de secours sur l'axe arrière, côté gauche : manivelle -> pignon z 14 -> roue z 40 (module 8 mm)
XW = -90.
MW = base3((XW, SB.y, SB.z), Y, X); MP, phP = engrener(MW, .8, 40, 14, math.pi/2, .0)
PIGN = pivot('pignon_treuil', MP.translation, CAI)
with pris(PB), use_(huile=.6):
    roue('Roue_treuil_z40', .8, 40, 4, MW, 'laiton_mat', trou=3.4, bras=5, moyeu=6)
    disque((XW+2, SB.y, SB.z), -X, 5.4, 4.4, 'bronze', 12, 'Moyeu_treuil')
with pris(PIGN), use_(huile=.6):
    c = MP.translation
    roue('Pignon_treuil_z14', .8, 14, 5, MP@Matrix.Rotation(phP, 4, 'Z'), 'acier', trou=1.8)
    rond((-66, c.y, c.z), (-104, c.y, c.z), 2.2, 'acier', 10, 'Arbre_pignon'); boite('Carre_manivelle', (-106, c.y, c.z), (6, 5, 5), 'acier', .6)
    d = vec(0, .5, .86).normalized(); a = vec(-106.4, c.y, c.z); b = a+d*19
    bande(a, b, 4, 3, 'fer_noir', X, 'Manivelle_secours'); rond(b, b+vec(-10,0,0), 2.4, 'laiton', 10, 'Poignee_secours')
with pris(CAI):
    c = MP.translation
    boite('Palier_pignon', (-83, c.y, c.z), (7, 13, 13), 'bronze', 2); rond((-83, c.y, c.z-6), (-64, c.y, 101), 3.4, 'fer_noir', 8, 'Patte_palier')
    graisseur((-83, c.y, c.z+7), Z, 1.4)
    # cliquet d'arrêt du treuil
    bande((-83, c.y+5, c.z+3), (-90, c.y-4, c.z+10), 2.6, 3, 'acier', X, 'Cliquet_treuil')

# =============== distributeur, conduite d'huile, accumulateur
with pris(CAI):
    with use_(huile=.7, suie=.4):
        xc = -97.; zc = 157.
        tuyau('Conduite_huile', [(xc, -305, zc), (xc, 305, zc)], 2.6, 'cuivre', False, n=10)
        for y in (-260, -185, -40, 45, 200, 270):
            tour('Collier_conduite', [(2.4,-2), (4,-2), (4,2), (2.4,2), (2.4,-2)], repere((xc, y, zc), Y), 'laiton_mat', 8)
            xw = wfin(zc)
            zz = ZB+(abs(y)-90)*(ZH-ZB)/210
            if zz < zc: rond((xc, y, zc), (-wfin(zc)+2, y, zc), 1.8, 'fer_noir', 6, 'Patte_conduite')
            else: rond((xc, y, zc), (-63, y, 101), 1.8, 'fer_noir', 6, 'Patte_conduite')
        # raccords souples aux deux bouts : vers la motrice et vers la benne suivante
        for e in (-1, 1):
            a = vec(xc, e*305, zc); yb = -346 if e < 0 else 336
            robinet((xc, e*286, zc), (0, 1, 0), (-1, 0, .2), 2.4)
            disque(a, (0, e, 0), 4.4, 5, 'bronze', 12, 'Union')
            tuyau('Flexible', [a+vec(0,e*4,0), (xc+6, e*325, 140), (xc+16, e*338, 112), (xc+28, yb, 96), (-58, yb-e*8, 94)], 3.4, 'fer_noir', True, n=8)
            disque((-58, yb-e*8, 94), (1, -e*.2, 0), 4.8, 8, 'laiton', 12, 'Raccord_rapide'); tour('Bague_raccord', [(4.6,2), (5.6,2), (5.6,5), (4.6,5)], repere((-58, yb-e*8, 94), (1, -e*.2, 0)), 'laiton_mat', 12)
            boite('Patte_raccord', (-54, yb-e*16, 94), (12, 12, 5), 'fonte', 1)
        # accumulateur : bouteille à l'avant gauche, avec manomètre, soupape et purge
        ya0, ya1 = -298, -222; zA = 126; xa = -90
        tour('Accumulateur', arrondir([(0,0), (10,0), (15,5), (15,71), (10,76), (0,76)], 3), repere((xa, ya0, zA), Y), 'peinture_rouge', 24)
        for y in (ya0+14, ya1-14):
            tour('Frette_accu', [(14.8,-3), (16,-2.4), (16,2.4), (14.8,3)], repere((xa, y, zA), Y), 'laiton_mat', 24)
            boite('Berceau_accu', (-76, y, 106), (30, 8, 9), 'fer_noir', 1)
        rond((xa, ya0+38, zA+14), (xa, ya0+38, zA+30), 2, 'laiton', 8, 'Piquage'); rond((xa, ya0+38, zA+29), (xc, ya0+38, zc), 1.6, 'cuivre', 8, 'Raccord_accu')
        cadran(base3((-109, ya0+54, zA+15), -Y, -X), 8.4, 100, 80, 52, 20, animer=(2., 1.1))
        disque((-109.6, ya0+54, zA+15), X, 9, 2., 'laiton', 16, 'Dos_mano')
        rond((-108.4, ya0+54, zA+14), (xa-6, ya0+54, zA+10), 2, 'laiton', 8, 'Pied_mano')
        tour('Soupape_accu', [(0,0), (4.4,0), (4.4,4), (2.6,6), (2.6,11), (4,12), (0,14)], repere((xa, ya0+20, zA+14), Z), 'laiton', 10)
        rond((xa, ya0, zA-14), (xa-4, ya0-4, zA-24), 1.4, 'cuivre', 6, 'Purge_accu'); robinet((xa-2, ya0-2, zA-19), (0, 0, 1), (-1, -.3, 0), 1.3)
        vapeur((xa-5, ya0-5, zA-25), (0, 0, -1), .15, .04, .2, genre='goutte', rythme=.4, parent=CAI)
        plaque_id((xa-14.95, ya0+22, zA-2), -X, [('HUILE 80 BAR', 3), ('PURGER AU FROID', 2.2)], 30, 11)
    # distributeur sous le longeron gauche et flexibles vers le vérin
    with use_(huile=.85, suie=.6):
        boite('Distributeur', (-78, -112, 74), (22, 30, 20), 'fonte', 2.4)
        couronne_vis(repere((-89, -112, 74), -X), 8, 4, 1.2); graisseur((-82, -112, 84), Z, 1.4)
        boite('Couvercle_dist', (-90, -112, 74), (3, 22, 14), 'laiton_mat', .8)
        boite('Console_dist', (-67, -112, 82), (10, 22, 8), 'fer_noir', 1)
        tuyau('Alim_dist', [(xc, -112, zc), (-105, -112, 138), (-106, -112, 100), (-90, -112, 80)], 2.2, 'cuivre', True, n=8)
        for dz, y in ((68, -108), (62, -118)):
            tuyau('Flex_verin', [(-70, y, dz+2), (-30, y, dz-2), (30, y, dz-2), (72, y, dz+6), (104, -60 if dz > 65 else -40, 96), (121, 20 if dz > 65 else 36, 104 if dz > 65 else 102), (125, 30 if dz > 65 else 38, 112 if dz > 65 else 104)], 1.9, 'fer_noir', True, n=6)
        rond((-63, -112, 80), (-63, -112, 70), 2, 'fer_noir', 6, 'Patte_flex')

# =============== TRINGLE DE NERF, cardans, sabots
NER = pivot('tringle_nerf', (-97, 0, 108), CAI)
with pris(NER), use_(huile=.6):
    rond((-97, -330, 108), (-97, 326, 108), 1.6, 'acier_poli', 10, 'Tringle_nerf')
    for y in (-330, 326):
        disque((-97, y-(1.5 if y > 0 else -1.5), 108), (0, 1 if y > 0 else -1, 0), 3.4, 7.5, 'bronze', 10, 'Chape_cardan')
        rond((-103, y+(6 if y > 0 else -6), 108), (-91, y+(6 if y > 0 else -6), 108), 1.6, 'acier', 8, 'Croisillon'); boite('Fourche', (-97, y+(10 if y > 0 else -10), 108), (5, 7, 7), 'acier', 1)
    for y in (-92, 40):
        disque((-101, y, 108), X, 4, 8, 'laiton', 10, 'Renvoi'); rond((-97, y, 108), (-97, y, 92), 1.2, 'acier', 8, 'Manette')
with pris(CAI):
    for y in (-270, -170, 120, 250):
        boite('Guide_tringle', (-82, y, 101), (36, 6, 5), 'fer_noir', .8); tour('Oeillet', [(2,-3.4), (3.8,-3.4), (3.8,3.4), (2,3.4), (2,-3.4)], repere((-97, y, 108), Y), 'bronze', 10)
        boite('Col_oeillet', (-97, y, 103.6), (4, 5, 6), 'fer_noir', .5); vis((-70, y, 104), Z, 1.3)
    # renvoi tringle -> distributeur
    rond((-97, -92, 92), (-92, -108, 80), 1.3, 'acier', 8, 'Biellette_dist')

# =============== GRIFFE DE RECUL (bec d'acier sous la queue)
GR = pivot('griffe_recul', (0, 312, 50), CAI)
with pris(GR), use_(huile=.75, suie=.5):
    plaque('Bec_griffe', [[(-6, 6), (6, 8), (14, -10), (24, -30), (31, -48.1), (22, -44.5), (14, -30), (4, -16), (-6, -6)], cercle(0, 0, 2.8)], 6, base3((0, 312, 50), Y, X), 'acier', 1.)
    disque((-6, 312, 50), X, 5, 12, 'bronze', 14, 'Moyeu_griffe')
    boite('Rechargement', (0, 312+28, 50-45), (6.6, 6, 6), 'acier_poli', 1.2, None)
with pris(CAI), use_(huile=.6):
    rond((-18, 312, 50), (18, 312, 50), 2.6, 'acier', 10, 'Axe_griffe')
    for x in (-15, 15):
        plaque('Chape_griffe', [[(302, 90), (324, 90), (320, 46), (306, 46)]], 3.4, base3((x, 0, 0), Y, X), 'fonte', .8)
        disque((x+2*(1 if x > 0 else -1), 312, 50), (1 if x > 0 else -1, 0, 0), 5, 2.4, 'bronze', 12, 'Ecrou_griffe')
    ressort((0, 306, 74), (0, 322, 46), 3, .8, 7, 'acier')
    boite('Traverse_griffe', (0, 314, 87), (44, 14, 8), 'fer_noir', 1)
    # tringle de relevage vers la tringle de nerf
    tuyau('Tringle_griffe', [(-97, 318, 108), (-60, 320, 104), (-20, 322, 86), (0, 318, 66)], 1.1, 'acier', False, n=6)

# =============== BOUTS : attelages, tampons, lanterne
with use_(suie=.5, huile=.25):
    with pris(CAI):
        for e, yb in ((-1, -333), (1, 323)):
            boite('Traverse_bout_chassis', (0, yb, 91), (212, 15, 26), 'peinture_rouge', 2.6)
            fy = yb+e*7.6
            clous((-100, fy, 100), (100, fy, 100), (0, e, 0), 13, 1.8, 'fer_noir'); clous((-100, fy, 82), (100, fy, 82), (0, e, 0), 13, 1.8, 'fer_noir')
            face = -350 if e < 0 else 330
            for s in (1, -1):
                disque((s*66, fy-e*1, 92), (0, e, 0), 9, abs(face-fy)-4, 'fer_noir', 12, 'Corps_tampon')
                disque((s*66, face-e*4, 92), (0, e, 0), 13, 4, 'acier', 20, 'Plateau_tampon', 1.2)
                ressort((s*66, fy, 92), (s*66, face-e*4, 92), 10, 1.3, 3)
                couronne_vis(repere((s*66, face, 92), (0, e, 0)), 8, 4, 1.4)
        # attelage avant : chape et broche, au droit de l'anneau de la motrice
        for z in (75, 89):
            plaque('Joue_chape', [[(-9, -330), (9, -330), (7, -340), (5, -344), (-5, -344), (-7, -340)]], 3.4, Matrix.Translation((0, 0, z)), 'fonte', .8)
        boite('Pied_chape', (0, -329, 82), (20, 10, 18), 'fonte', 1.6)
        disque((0, -340, 68), Z, 3.6, 28, 'acier_poli', 12, 'Broche'); disque((0, -340, 96), Z, 5.6, 3.4, 'laiton_mat', 12, 'Tete_broche')
        chaine([(6, -340, 98), (18, -337, 102), (22, -333, 98)], 4, 2, False, 'acier')
        for s in (1, -1): tuyau('Crochet_surete', [(s*30, -336, 86), (s*30, -348, 80), (s*27, -350, 72), (s*23, -346, 74)], 2.2, 'fer_noir', True, n=8)
        # attelage arrière : anneau, barre, chaînes de sûreté
        boite('Pied_anneau', (0, 327, 82), (22, 12, 16), 'fonte', 1.8)
        boite('Barre_attelage', (0, 330, 82), (8, 14, 6), 'acier', 1)
        tour('Anneau_attelage', [(9,-4), (13,-4), (15,0), (13,4), (9,4), (7.4,0), (9,-4)], Matrix.Translation((0, 340, 82)), 'acier', 20)
        for s in (1, -1): chaine([(s*30, 326, 83), (s*24, 345, 55), (s*9, 344, 74)], 5.4, 2.4, False, 'fer_noir')
    ancre('attelage', (0, -340, 82), (0, -1, 0), cote='avant')
    ancre('attelage', (0, 340, 82), (0, 1, 0), cote='arriere')

# lanterne de queue (rouge) et lampe de vidage
with pris(CAI):
    bx, by, bz = -86, 305, 246
    rond((bx, 301, 262), (bx, 322, 262), 1.8, 'fer_noir', 8, 'Potence_lanterne'); rond((bx, 320, 262), (bx, 320, 252), 1, 'fer_noir', 6, 'Anse')
    tour('Lanterne', arrondir([(0,0), (8,0), (8,3), (6,5), (6,17), (8.6,19), (4,24), (0,25)], 1), repere((bx, 320, 228), Z), 'peinture_noire', 14)
    tour('Verre_rouge', [(5.9,5), (6.5,11), (5.9,17)], repere((bx, 320, 228), Z), 'signal_rouge', 14)
    for i in range(4):
        a = TAU*i/4+.78; rond((bx+8*math.cos(a), 320+8*math.sin(a), 231), (bx+8*math.cos(a), 320+8*math.sin(a), 247), .8, 'laiton', 5, 'Cage')
    lampe((bx, 331, 238), 18, (1., .12, .06), 5, d=(0, 1, -.1), angle=150, parent=CAI, groupe='signal')
    # lampe de vidage sous la console droite
    rond((64, -120, 100), (100, -126, 108), 1.8, 'fer_noir', 8, 'Potence_lampe')
    tour('Capot_lampe', [(0,7), (3,6.6), (9,1), (9.6,0), (8,0)], repere((100, -126, 107), Z), 'laiton_mat', 14)
    tour('Ampoule_vidage', [(0,-7), (3.4,-6), (4.4,-3), (3,0), (0,1)], repere((100, -126, 108), Z), 'lampe', 12)
    for i in range(4):
        a = TAU*i/4; rond((100+8*math.cos(a), -126+8*math.sin(a), 108), (100+1.5*math.cos(a), -126+1.5*math.sin(a), 97), .5, 'fer_noir', 5, 'Grille_lampe')
    lampe((100, -126, 98), 40, (1., .6, .24), 5, d=(-.5, .4, -.75), angle=130, parent=CAI, groupe='signal')

# =============== échelle, marchepied, mains courantes (flanc gauche)
with pris(CAI), use_(suie=.45, huile=.15):
    for y in (158, 194):
        tuyau('Montant_echelle', [(-108, y, 40), (-121, y, 110), (-121, y, 252), (-121, y, 274), (-108, y, 276)], 1.8, 'laiton', False, n=8)
        rond((-108, y, 40), (-63, y, 96), 2.2, 'fer_noir', 8, 'Bras_echelle'); rond((-121, y, 180), (-WT-1, y, 182), 1.8, 'fer_noir', 6, 'Patte_echelle'); rond((-121, y, 250), (-WT-1, y, 250), 1.8, 'fer_noir', 6, 'Patte_echelle')
    for z in np.arange(62, 270, 27.):
        x = -108-13*min(1, max(0, (z-40)/70))
        rond((x, 156, z), (x, 196, z), 1.5, 'acier_poli', 8, 'Barreau')
    boite('Marchepied', (-103, 176, 38), (30, 62, 4), 'plaque_sol', 1)
    balayage('Nez_marche', [(-117, 145, 38), (-117, 207, 38)], [(-1.4,-2.4), (1.4,-2.4), (1.4,2.4), (-1.4,2.4)], 'laiton')
    for y in (150, 202): tuyau('Bras_marche', [(-64, y, 84), (-90, y, 70), (-96, y, 38)], 2, 'fer_noir', False, n=8)
    ancre('assise', (-103, 176, 40), (-1, 0, 0), parent=CAI)
    ancre('main', (-121, 176, 143), (-1, 0, 0), parent=CAI, cote='gauche')

# =============== BOGIES
CZ = 48.
ESSIEUX = []
def roue_porteuse(y):
    a = pivot(f'essieu_{int(y)}', (0, y, CZ)); ESSIEUX.append(a)
    with pris(a), use_(huile=.45, suie=.55):
        rond((-87, y, CZ), (87, y, CZ), 5, 'acier', 10, 'Essieu')
        for s in (1, -1):
            F = base3((s*72, y, CZ), Y*s, X*s)
            tour('Bandage', [(30.5,1), (39,.5), (39,3.5), (36.2,4.6), (36,12), (30.5,12), (30.5,1)], F, 'acier_poli', 30)
            L = [cercle(0, 0, 31, 26)]
            for i in range(5):
                a0 = i*TAU/5; L.append([(q*math.cos(a0+d), q*math.sin(a0+d)) for q, d in ((26,.2), (27,.6), (26,1.0), (13,.9), (13,.3))])
            plaque('Voile_roue', L, 4.6, F@Matrix.Translation((0,0,8)), 'peinture_rouge', .8)
            tour('Moyeu', arrondir([(0,0), (10,0), (10,13), (7,16), (0,17)], .8), F, 'fonte', 14)
            couronne_vis(F@Matrix.Translation((0,0,15.4)), 7.2, 4, 1.1)
for yc in (-210, 210):
    for dy in (-46, 46): roue_porteuse(yc+dy)
    with use_(huile=.5, suie=.6):
        for s in (1, -1):
            # joue de bogie en fonte, ajourée, deux boîtes d'essieu, ressort à lames
            trous = [[(yc+q*(10+a), b) for a, b in ((0,52), (22,52), (14,66), (0,66))] for q in (1,-1)]
            plaque('Joue_bogie', [[(yc-64, 46), (yc-64, 62), (yc-30, 74), (yc+30, 74), (yc+64, 62), (yc+64, 46), (yc+30, 38), (yc+14, 46), (yc-14, 46), (yc-30, 38)]]+trous, 4, base3((s*92, 0, 0), Y, X), 'fer_noir', 1)
            for dy in (-46, 46):
                y = yc+dy
                boite('Boite_essieu', (s*92, y, CZ), (10, 22, 22), 'fonte', 3); disque((s*97, y, CZ), X*s, 7.4, 3, 'laiton_mat', 14, 'Couvercle_boite'); couronne_vis(repere((s*100, y, CZ), X*s), 5, 4, .9)
                graisseur((s*96, y, CZ+11), Z, 1.6)
                for i in range(3):
                    l = 24-i*6; balayage('Lame', [(s*92, y+t*l, CZ+16+i*-2.2+3.4*(t*t*(l/24)**2)) for t in (-1,0,1)], [(-3.6,-1), (3.6,-1), (3.6,1), (-3.6,1)], 'acier')
                boite('Bride_lames', (s*92, y, CZ+14), (8, 6, 10), 'fer_noir', .8)
            clous((s*94.4, yc-56, 58), (s*94.4, yc-20, 70), (s,0,0), 14, 1.5); clous((s*94.4, yc+20, 70), (s*94.4, yc+56, 58), (s,0,0), 14, 1.5)
            disque((s*92, yc, 66), X*s, 6, 4, 'bronze', 14, 'Pivot_bogie'); couronne_vis(repere((s*96, yc, 66), X*s), 4, 4, .8)
        boite('Traverse_bogie', (0, yc, 70), (190, 20, 12), 'fonte', 2)
        disque((0, yc, 74), Z, 17, 10, 'bronze', 20, 'Crapaudine', 1.4); couronne_vis(Matrix.Translation((0, yc, 84)), 13, 6, 1.4)
    # sabots de frein (commandés par la tringle de nerf)
    with pris(CAI), use_(suie=.6, huile=.2):
        for s in (1, -1):
            for dy, side in ((-46, 1), (46, -1)):
                y = yc+dy+side*43
                plaque('Sabot', [[(y-side*2+side*(-4), 34), (y+side*5, 36), (y+side*7, 62), (y-side*2, 64), (y-side*7, 50)]], 8, base3((s*78, 0, 0), Y, X), 'fonte', 1.2)
                rond((s*78, y+side*3, 62), (s*66, y+side*3, 96), 1.8, 'fer_noir', 8, 'Suspente_sabot')
            rond((s*78, yc-4, 50), (s*78, yc+4, 50), 3, 'acier', 8, 'Noeud')
            rond((s*78, yc-4, 49), (s*78, yc-46+43+3, 46), 1.4, 'acier', 6, 'Biellette')
            rond((s*78, yc+4, 49), (s*78, yc+46-43-3, 46), 1.4, 'acier', 6, 'Biellette')
        rond((-80, yc, 50), (80, yc, 50), 2.4, 'acier', 8, 'Arbre_frein')
        rond((-78, yc, 50), (-97, yc+2, 104), 1.2, 'acier', 6, 'Tirant_frein')

# =============== poussier et postes
vapeur((0, 0, 264), (0, 0, 1), .25, .5, .4, genre='suie', rythme=.3, parent=CAI)
vapeur((0, -55, 100), (0, -.2, -1), .5, .35, 1.2, genre='suie', rythme=1.4, parent=CAI)
vapeur((0, 55, 100), (0, .2, -1), .5, .35, 1.2, genre='suie', rythme=1.7, parent=CAI)
ancre('interaction', (112, -108, 108), (1, 0, 0), parent=CAI, action='frapper la porte coincée')
ancre('interaction', (-112, 92, 128), (-1, 0, 0), parent=CAI, action='tourner le treuil de secours')
ancre('poste', (160, -60, 0), (-1, 0, 0), metier='porteur débloqueur de porte')
ancre('poste', (-170, -150, 0), (1, 0, 0), metier='graisseur de paliers')
ancre('accroche', (-121, -120, 252), (-1, 0, 0), parent=CAI, sorte='lanterne')
with pris(CAI):
    tuyau('Crochet_lanterne', [(-WT-3, -120, 250), (-124, -120, 252), (-124, -120, 244)], 1.4, 'fer_noir', False, n=6)
# plaque « frapper ici » sur la traverse de porte et tôle d'enclume
with pris(CAI), use_(suie=.4, huile=.3):
    boite('Enclume_frappe', (110, -108, 108), (5, 16, 16), 'acier', 1.6); rond((64, -108, 104), (110, -108, 108), 3, 'fer_noir', 8, 'Bras_enclume')
    plaque_id((112.4, -108, 100), X, [('FRAPPER ICI', 3.6)], 28, 10, 'laiton_mat')
    rond((108, -108, 100), (110, -108, 92), 1.2, 'fer_noir', 6, 'Tige_plaque')

# collisions de véhicule
for s in (1, -1): boite_col((s*90, 0, 190), (52, 600, 160))
boite_col((0, 0, 190), (180, 600, 150)); boite_col((0, 0, 92), (140, 660, 24))

# =============== CYCLES
def lis(a, b, t): return max(0., min(1., (t-a)/(b-a)))
def imp(t, c, w): return max(0., 1-abs((t-c)/w))
def pose_portes(d):
    """porte ouverte de d degrés : portes, roues, pignon de secours"""
    g = angle_roue(d)
    tourner(PA, x=-d); tourner(PB, x=d); tourner(RA, x=g); tourner(RB, x=-g); tourner(PIGN, x=-d*40/14)
def suivre_bielles():
    bpy.context.view_layer.update()
    W = CAI.matrix_world@Matrix([list(r) for r in CAI['repos']]).inverted()
    d = -math.degrees(PA.matrix_local.to_euler().x); g = angle_roue(d)
    for B, nom_, a, b in BIELLES:
        P = pinA(g); E = crankA(d)
        if nom_ == 'B': P = (-P[0], P[1]); E = (-E[0], E[1])
        orienter(B, a, b, W@vec(a.x, P[0], P[1]), W@vec(a.x, E[0], E[1]))
def rouler(t):
    for p in ESSIEUX: tourner(p, x=720*t)
def statique():
    for p in ESSIEUX: tourner(p, x=0)
def sync(d, cai=(0,0,0), rx=0., ry=0., dz=0., tas=0., ner=0., griffe=0., chutes=(0,)*NCH, vide=0.):
    placer(CAI, cai[0], cai[1], cai[2], rx=rx, ry=ry)
    pose_portes(d); placer(CHG, 0, 0, tas-6*vide)
    for c, p in CHV.items(): tourner(p, y=-c*57*vide)
    for e, p in CHB.items(): tourner(p, x=e*22.5*vide)
    for p, h in zip(CHUTES, chutes): placer(p, 0, 0, h)
    placer(NER, 0, ner); tourner(GR, x=griffe)
    suivre_bielles()
def repos(t):
    statique()
    s = math.sin(TAU*t)
    sync(.9*max(0, math.sin(TAU*t*2))**6, cai=(0,0,.35*s), rx=.08*s, griffe=2.5*imp(t, .6, .05), ner=1.2*imp(t, .3, .05)+1.2*imp(t, .36, .05), vide=0.)
def marche(t):
    rouler(t)
    j = math.sin(TAU*9*t); l = math.sin(TAU*2*t)
    sync(1.4*max(0, math.sin(TAU*9*t+.8))**8, cai=(0,0,.7*abs(math.sin(TAU*4.5*t))+.35*j), rx=.22*l, ry=.45*math.sin(TAU*t),
         tas=.8*abs(math.sin(TAU*9*t)), ner=1.4*max(0, math.sin(TAU*4*t))**3, griffe=11*((t*9) % 1.)**1.6)
def travail(t):
    statique()
    # loquet, secousse, ouverture avec dépassement, trois coups, fermeture par contrepoids, claquement
    ouvre = lisse_(lis(.12, .34, t)); over = 6*imp(t, .36, .05)
    ferme = lis(.66, .80, t)**2
    d = Dmax*ouvre*(1-ferme)+over*(1-ferme)-0.
    d = max(0., d)+7*imp(t, .835, .03)+2.5*imp(t, .895, .025)
    coups = imp(t, .43, .028)+imp(t, .51, .028)+imp(t, .59, .028)
    d += -4*coups
    tombe = []
    for k in range(NCH):
        t0 = .16+(k*5 % NCH)/NCH*.14; per = .14
        if t < t0: tombe.append(0.)                        # avalanche : chaque paquet retombe trois fois, tant que les portes bâillent
        elif t < t0+3*per: u = ((t-t0)/per) % 1.; tombe.append(-36-209*u**1.4)
        else: tombe.append(-245. if t < .93 else 0.)
    vide = lisse_(lis(.18, .6, t))*(1-lisse_(lis(.9, 1., t)))
    sync(d, cai=(0, 0, 5*coups+2.4*imp(t, .1, .03)-1.5*imp(t, .815, .025)+2.5*lisse_(lis(.3, .6, t))*(1-lisse_(lis(.86, 1., t)))),
         rx=.5*imp(t, .43, .03)-.4*imp(t, .51, .03)+.5*imp(t, .59, .03), ry=.3*imp(t, .815, .03), vide=vide,
         ner=5*(lis(.04, .1, t)-lis(.84, .94, t)), griffe=0., chutes=tombe)
def parle(t):
    statique()
    syl = max(0, math.sin(TAU*5*t))*(1 if t < .8 else 0)
    ech = max(0, math.sin(TAU*3*t+.4))**2*(1 if t < .8 else 0)
    sync(8*syl**2, cai=(0, 0, .5*syl), rx=.15*ech, ner=2.2*ech, griffe=9*syl**4)
cycle('repos', 5, repos)
cycle('marche', 2.25, marche, avance=4.524)
cycle('travail', 6., travail)
cycle('parle', 2.6, parle)

exporter(dict(titre='Benne du convoi minier', resume='Benne à fond ouvrant du convoi à crémaillère : portes de fond menées par deux roues de laiton, contrepoids, griffe de recul.', fiche='docs/bestiaire/rouleurs/convoi-minier.md', charge='13,3 t'), taille=(240, 700, 312), tolerer=('Chute',))
