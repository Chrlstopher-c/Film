"""La motrice du convoi minier, « la Longue » (BES-ROUL-MINE), tête de la rame.
Parti de forme : une grosse tête piquée du nez (chaudière couchée de travers, visage de fonte à la boîte à fumée,
cheminée penchée), deux pignons noirs plus bas que les roues, embiellage à plat sur les flancs, soute en entonnoir
qui annonce les bennes, bâche à eau bombée à gauche seulement. Énergie : houille de la soute, vis sans fin, foyer,
chaudière, dôme, tuyaux, deux cylindres, vilebrequin, pignon z 20, deux roues z 45, pignons de crémaillère.
Chaleur perdue : cheminée et purges. Geste : elle baisse la tête, ferme un œil, souffle et sonne."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from meca import _developpante
demarrer('convoi_locomotive', 'vehicule', tol=.34)

# ---------------- visserie et rivets allégés : à l'échelle d'une motrice, quatre ou cinq pans suffisent
import base, meca
def tetes(P, N, r, mat='laiton_mat', h=.7, n=4):
    a = np.arange(n)*2*np.pi/n; B = np.r_[np.c_[r*np.cos(a), r*np.sin(a), 0*a-max(.5, .35*r)], np.c_[.66*r*np.cos(a), .66*r*np.sin(a), 0*a+h*r]]; V = []; F = []
    for i, (p, d) in enumerate(zip(P, N)):
        Q = np.array(V3(d).to_track_quat('Z', 'Y').to_matrix()); V.append(B@Q.T+np.array(p)); k = 2*n*i
        F += [[k+j, k+(j+1) % n, k+n+(j+1) % n, k+n+j] for j in range(n)]+[[k+n+j for j in range(n)]]
    return maillage('Rivets', np.concatenate(V), F, mat, lisse=70.)
def rivets(P, N, r, mat='bronze', h=.7, nom='Rivets'): return tetes(P, N, r, mat, h, 3 if r < 1.9 else 4)    # trois pans : invisible au-delà d'un mètre
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True): return tetes([p], [n], r*1.35, mat, .9, 4 if r >= 1.5 else 3)
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    d = Mx.to_3x3()@UZ; a = a0+np.arange(n)*2*np.pi/n
    return tetes([Mx@V3((R0*math.cos(q), R0*math.sin(q), z)) for q in a], [d]*n, r*1.35, mat, .9, 3)
def graisseur(p, n, r=.45): return tour('Graisseur', [(r*.5,-r*.5), (r*.5,r*.6), (r,r*.9), (r,r*2.2), (0,r*2.9)], repere(p, n), 'laiton', 6)
_txt = base.texte
def texte(t, Mx, h, mat='encre', ep=.02):
    o = _txt(t, Mx, h, mat, ep); o.data.resolution_u = 1; o.data.extrude = .05; return o
arrondir = lambda pts, *a, **k: pts                       # arêtes vives sur les tours : les rayons de 1 mm ne se voient pas
meca.arrondir = arrondir
for m_ in (base, meca): m_.rivets, m_.vis, m_.couronne_vis, m_.graisseur, m_.texte = rivets, vis, couronne_vis, graisseur, texte

X, Y, Z = UX, UY, UZ; TAU = 2*math.pi
_tuy = tuyau
def tuyau(*a, **k): k['n'] = min(k.get('n', 9), 8 if a[2] >= 3 else 7); return _tuy(*a, **k)      # huit pans suffisent
def vec(*a): return V3(a)
def note(objs, **k):
    for o in objs:
        for c, v in k.items(): o[c] = v
class use_:
    def __init__(s, **k): s.k = k
    def __enter__(s): s.av = set(bpy.data.objects)
    def __exit__(s, *a): note([o for o in set(bpy.data.objects)-s.av if o.type == 'MESH' or o.type == 'CURVE'], **s.k)
def clous(a, b, n, pas=9., r=1.2, mat='laiton_mat'):
    a, b = V3(a), V3(b); k = max(2, int(round((b-a).length/(pas*2.4)))+1); return rivets([a.lerp(b, t) for t in np.linspace(0, 1, k)], [V3(n)]*k, r, mat)
def cercle_clous(p, d, R0, n, r=1.2, mat='laiton_mat'):
    F = repere(p, d); P = [F@vec(R0*math.cos(TAU*i/n), R0*math.sin(TAU*i/n), 0) for i in range(n)]; rivets(P, [V3(d).normalized()]*n, r, mat)
def rond(a, b, r, mat, n=12, nom='Tige'): return barre(nom, a, b, r, mat, n=n)
def disque(p, d, r, ep, mat, n=None, nom='Disque', b=.4):
    return tour(nom, arrondir([(0,0), (r,0), (r,ep), (0,ep)], b), repere(p, d), mat, n)
def profil(nom, pts, x, ep, mat, trous=(), bis=.4):
    """tôle dans un plan de flanc : pts (y, z)"""
    return plaque(nom, [pts]+list(trous), ep, base3((x,0,0), Y, X), mat, bis)

# ================= pivots
CAI = pivot('caisse', (0, 0, 105))
TETE = pivot('tete', (0, -250, 160), CAI)

# ================= CHASSIS : longerons, traverses, paliers (fixes)
YF0, YF1 = -335, 335
pts_l = [(YF0, 74), (YF0, 104), (YF1, 104), (YF1, 74), (300, 62), (-300, 62)]
def ovale(yc, zc, w, h): return [(yc+w*math.cos(a), zc+h*math.sin(a)) for a in np.linspace(0, TAU, 17)[:-1]]
for s in (1, -1):
    with use_(huile=.35, suie=.5):
        profil('Longeron', pts_l, s*64, 4.5, 'fer_noir', [ovale(y, 84, 17, 9) for y in (-205, -150, -95, 30, 185, 290)])
        for z, m in ((104, 'laiton_mat'), (68, 'fer_noir')): balayage('Semelle_longeron', [(s*64, YF0+2, z), (s*64, YF1-2, z)], [(-4.2,-1.8), (4.2,-1.8), (4.2,1.8), (-4.2,1.8)], m)
        clous((s*66.6, YF0+6, 98), (s*66.6, YF1-6, 98), X*s, 13, 1.3, 'fer_noir')
        for y in (-262, -238, -120, -70, 0, 62, 140, 232, 262): clous((s*66.6, y, 72), (s*66.6, y, 96), X*s, 8, 1.3, 'bronze')
for y in (YF0+4, -190, -100, 70, 170, 300, YF1-4):
    boite('Traverse', (0, y, 90), (124, 12, 16), 'fer_noir', 1.2)

# chassis-pont : joues de palier des essieux de traction (cote pignons)
PIN_Y = (-62, -18); PZ = 20.
for s in (1, -1):
    with use_(huile=.6, suie=.5):
        profil('Joue_traction', [(-94, 66), (-94, 58), (-74, 52), (-70, 13), (-66, 9), (-58, 9), (-54, 13), (-50, 50), (-40, 54), (-30, 50), (-26, 13), (-22, 9), (-14, 9), (-10, 13), (-6, 52), (14, 58), (14, 66)], s*30, 3, 'fonte', [ovale(-80, 61, 6, 2.6), ovale(0, 61, 6, 2.6)])
        clous((s*31.6, -88, 62), (s*31.6, 8, 62), X*s, 9, 1.4, 'bronze')
        for y in PIN_Y:
            disque((s*31, y, PZ), X*s, 8.5, 5, 'bronze', 20, 'Palier'); couronne_vis(repere((s*36, y, PZ), X*s), 6.4, 4, .9, 0, 'acier'); graisseur((s*31, y-6, PZ+7), Z, 1.1)
for y in (-86, 2): boite('Entretoise', (0, y, 56), (62, 8, 10), 'fonte', 1)
# chapes des joues au longeron
for s in (1, -1):
    for y in (-85, 5):
        boite('Ferrure', (s*47, y, 62), (38, 8, 5), 'fonte', 1); vis((s*55, y, 64.6), Z, 1.5)

# ---------------- pignons de crémaillère + roues z45 (axes des essieux de traction)
MZ, MY = PZ+math.sqrt(26**2-22**2), -40.
M_MOT = base3((0, MY, MZ), Y, X)
AXES = []
for y in PIN_Y:
    a = pivot(f'essieu_traction_{y}', (0, y, PZ)); AXES.append(a)
    with pris(a):
        rond((-37, y, PZ), (40, y, PZ), 3.4, 'acier', 12, 'Essieu_pignon')
        # pignon de voie z 18 module 20 : il mord la crémaillère, sous les roues
        with use_(huile=.85, suie=.6):
            plaque('Pignon_voie', _developpante(2, 18, trou=4, bras=0), 12, base3((0, y, PZ), Y, X)@Matrix.Rotation(math.radians(-90+10), 4, 'Z'), 'acier', .35)
            for s in (1, -1):
                disque((s*6, y, PZ), X*s, 12, 2.2, 'fonte', 24, 'Joue_pignon'); cercle_clous((s*8.4, y, PZ), X*s, 8.2, 6, 1.1, 'acier')
                disque((s*8.2, y, PZ), X*s, 5.2, 3, 'bronze', 12, 'Moyeu_pignon')
# train moteur : arbre z20, deux roues z45 sur les essieux
ph0 = 0.
for y, a in zip(PIN_Y, AXES):
    ang = math.atan2(PZ-MZ, y-MY); R2, p2 = engrener(M_MOT, .8, 20, 45, ang, ph0)
    with pris(a):
        roue(f'Roue_traction_z45_{y}', .8, 45, 7, R2@Matrix.Translation((0,0,22))@Matrix.Rotation(p2, 4, 'Z'), 'laiton', trou=3.4, bras=5, moyeu=6.5)
        disque((25, y, PZ), X, 6, 2.6, 'bronze', 14, 'Moyeu_roue'); cercle_clous((27.7, y, PZ), X, 4.6, 4, .9, 'acier')
MOT = pivot('vilebrequin', (0, MY, MZ))
with pris(MOT):
    roue('Pignon_moteur_z20', .8, 20, 8.5, M_MOT@Matrix.Translation((0,0,22)), 'acier', trou=2.6)
    rond((-94, MY, MZ), (94, MY, MZ), 3.2, 'acier_poli', 12, 'Vilebrequin')
    for x in (-52, 46): disque((x-3, MY, MZ), X, 5.6, 6, 'fonte', 14, 'Collier_vilebrequin')
for s in (1, -1):
    with use_(huile=.6):
        boite('Palier_moteur', (s*62, MY, MZ), (14, 18, 17), 'fonte', 2); disque((s*69, MY, MZ), X*s, 6.5, 3, 'bronze', 16, 'Chapeau_moteur'); couronne_vis(repere((s*72, MY, MZ), X*s), 4.6, 4, .7, 0, 'acier'); graisseur((s*62, MY, MZ+8.5), Z, 1.3)
        boite('Console_palier', (s*63, MY, 49), (8, 14, 32), 'fer_noir', 1.2)

# ================= EMBIELLAGE (bielle-manivelle exacte, deux côtés calés à 90°)
CR = 20.                                  # course 400 : rayon de manivelle 20
CYL_C = vec(0, -212, 68); U = (CYL_C-vec(0, MY, MZ)); U.x = 0; U.normalize(); AL = math.atan2(U.z, U.y); LB = 105.
def scap(th):
    c = math.cos(th-AL); sn = math.sin(th-AL); return CR*c+math.sqrt(LB*LB-(CR*sn)**2)
def pin(th): return vec(0, MY+CR*math.cos(th), MZ+CR*math.sin(th))
def cross(th): return vec(0, MY, MZ)+U*scap(th)
TH0 = {1: math.radians(112), -1: math.radians(22)}
XB = 91.
EMB = []
NU = vec(0, -U.z, U.y)
if NU.z < 0: NU = -NU
for s in (1, -1):
    th = TH0[s]; P = pin(th)+X*s*XB; C = cross(th)+X*s*XB
    with pris(MOT), use_(huile=.7):
        mn = (pin(th)-vec(0, MY, MZ)).normalized()
        plaque('Manivelle', [capsule(CR, 9.5, 6.5)], 4.5, base3((s*85, MY, MZ), mn, X*s), 'acier', .8)
        plaque('Contrepoids', [[(-13*math.cos(a)-1, 14*math.sin(a)) for a in np.linspace(-1.45, 1.45, 11)]], 4.6, base3((s*85, MY, MZ), mn, X*s), 'fonte', .7)
        disque((s*87, MY, MZ), X*s, 4.8, 2.8, 'laiton', 14, 'Ecrou_manivelle'); couronne_vis(repere((s*89.6, MY, MZ), X*s), 3.2, 3, .6)
        rond(vec(s*87, P.y, P.z), vec(s*96.5, P.y, P.z), 3., 'acier_poli', 12, 'Maneton')
    br = pivot(f'bielle_{s}', C); EMB.append(('bielle', s, br, C, P))
    with pris(br), use_(huile=.75):
        d = P-C; F = base3(vec(s*XB, C.y, C.z), d, X*s)
        plaque('Bielle', [capsule(LB, 7.2, 8.6), cercle(0, 0, 3.6), cercle(LB, 0, 4.2)], 4.2, F, 'acier_poli', .9)
        plaque('Gorge_bielle', [[(13, -2.2), (LB-15, -3.3), (LB-15, 3.3), (13, 2.2)]], .9, F@Matrix.Translation((0, 0, 2.3)), 'fer_noir', .2)
        for x0, r in ((0, 5.), (LB, 5.8)):
            disque(F@vec(x0, 0, 2.1), X*s, r, 1.6, 'bronze', 16, 'Coussinet'); disque(F@vec(x0, 0, 3.6), X*s, r*.45, 1.6, 'acier', 8, 'Ecrou_axe')
        graisseur(F@vec(LB, 8.4, 0), F.to_3x3()@Y, 1.4)
    cr_ = pivot(f'crosse_{s}', C); EMB.append(('crosse', s, cr_, C, None))
    with pris(cr_), use_(huile=.8):
        F = base3(C, U, X*s)
        plaque('Crosse', [rectangle(20, 14.4, 3)], 8, F, 'fonte', 1.2); disque(F@vec(0, 0, 4), X*s, 4.2, 2.2, 'laiton', 14, 'Axe_crosse'); couronne_vis(repere(F@vec(0, 0, 6.2), X*s), 2.7, 3, .55)
        for z in (-9, 9): plaque('Patin_crosse', [rectangle(24, 3.6, 1.2, 0, z)], 9.5, F, 'bronze', .8)
        rond(C+U*9, C+U*(150-scap(th)+14 if False else 62), 3.0, 'acier_poli', 10, 'Tige_piston')
    # glissières fixes et leur support
    for off in (-12.6, 12.6):
        a_, b_ = vec(s*XB, MY, MZ)+U*76+NU*off, vec(s*XB, MY, MZ)+U*138+NU*off
        balayage('Glissiere', [a_, b_], [(-4.6,-1.8), (4.6,-1.8), (4.6,1.8), (-4.6,1.8)], 'acier_poli')
        for u in (80, 134): vis(vec(s*XB, MY, MZ)+U*u+NU*(off*1.2), NU*(1 if off > 0 else -1), 1.3)
    for u in (77, 137):
        boite('Bride_glissiere', (0, 0, 0), (9, 5, 32), 'fonte', 1, base3(vec(s*XB, MY, MZ)+U*u, X, NU))
    boite('Bras_glissiere', (s*77, MY+U.y*137, MZ+U.z*137), (27, 9, 8), 'fer_noir', 1.2)
    boite('Montant_glissiere', (s*68, MY+U.y*137, MZ+U.z*137+9), (8, 10, 22), 'fer_noir', 1.2)

# ---------------- cylindres, tiroirs, excentrique
for s in (1, -1):
    with use_(huile=.6, suie=.4):
        O = vec(s*101, MY, MZ)+U*147; F = repere(O, U)
        tour('Cylindre', arrondir([(0,0), (8,0), (8,3), (17.5,3.4), (17.5,9), (15.5,10), (15.5,50), (17.5,51), (17.5,57), (13,58), (11,63), (0,64)], 1.), F, 'fonte', 18)
        tour('Chemise', [(15.8,13), (15.8,47)], F, 'laiton_mat', 18)
        for z in (13, 47): tour('Cerclage', [(16, z-1.4), (16.6, z-.7), (16.6, z+.7), (16, z+1.4)], F, 'laiton', 18)
        for z in (3, 57.2): couronne_vis(repere(F@vec(0,0,z), U*(-1 if z < 10 else 1)), 14.6, 6, .9, 0, 'acier')
        disque(F@vec(0,0,-7), U, 6.4, 8, 'bronze', 14, 'Presse_etoupe'); couronne_vis(repere(F@vec(0,0,-7), -U), 4.6, 4, .7)
        # boîte à tiroir au-dessus, inclinée comme le cylindre
        F2 = base3(F@vec(0,0,30)+NU*22, X, NU)
        boite('Boite_tiroir', (0,0,0), (20, 40, 12), 'fonte', 1.8, base3(F@vec(0,0,30)+NU*21, X, NU))
        boite('Couvercle_tiroir', (0,0,0), (15, 32, 3.4), 'laiton_mat', .9, base3(F@vec(0,0,30)+NU*28.6, X, NU))
        for k in (-1, 1):
            for j in (-1, 0, 1): vis(F@vec(0,0,30+j*12)+X*k*6+NU*30.3, NU, .9)
        graisseur(F@vec(0,0,44)+NU*30, NU, 1.8)
        # purge
        p0 = F@vec(0,0,20)-NU*15.4; disque(p0-NU*6-U*2.5, U, 2.2, 5, 'laiton', 8, 'Boisseau'); rond(p0-NU*6, p0-NU*6+X*s*5, .7, 'laiton', 6, 'Cle_purge'); rond(p0+NU*2, p0-NU*9, 1.5, 'cuivre', 8)
        tuyau('Purge', [p0-NU*9, p0-NU*13+U*3, p0-NU*17+U*9], 1.1, 'cuivre', n=8)
        vapeur(p0-NU*17+U*9, (0, -.5, -1), .35, .12, .8, rythme=.8)
        # console d'attache au longeron
        for u in (12, 50):
            p = F@vec(0,0,u); boite('Console_cylindre', (s*79, p.y, p.z), (30, 9, 12), 'fonte', 1.6); couronne_vis(repere((s*66.5, p.y, p.z), X*s), 4, 3, .9)
    # tige de tiroir et excentrique
    xe = s*75; Me = vec(0, MY, MZ); e0 = TH0[s]+math.radians(95)
    Pe = Me+vec(0, 7*math.cos(e0), 7*math.sin(e0))
    with pris(MOT):
        disque((xe-2*s, Pe.y, Pe.z), X*s, 11, 4, 'bronze', 24, 'Excentrique'); tour('Collier_excentrique', [(11, -2.6), (12.8, -2.6), (12.8, 2.6), (11, 2.6)], repere((xe, Pe.y, Pe.z), X), 'fer_noir', 24)
    C_tir = vec(s*101, MY, MZ)+U*150+NU*21
    rk = pivot(f'tiroir_{s}', C_tir-U*5); EMB.append(('tiroir', s, rk, C_tir-U*5, None))
    with pris(rk): rond(C_tir+U*8, C_tir-U*28, 1.7, 'acier_poli', 10, 'Tige_tiroir'); disque(C_tir-U*28-X*3.5, X, 3.2, 7, 'laiton', 12, 'Chape_tiroir')
    Q = C_tir-U*28; Qs = vec(s*75, Q.y, Q.z)
    av = set(bpy.data.objects); rond(vec(xe, Pe.y, Pe.z), Qs, 1.7, 'acier', 8, 'Barre_excentrique')
    viser(set(bpy.data.objects)-av, MOT, vec(xe, Pe.y, Pe.z), rk, Qs)
    with pris(rk): rond(Qs, vec(s*101, Q.y, Q.z), 1.5, 'acier', 8, 'Renvoi_tiroir')

# ================= ROUES PORTEUSES (lisses) : 3 essieux, à boîtes et ressorts
CZ = 48.; CY = (-268, 118, 258)
ROUES = []
def roue_porteuse(y):
    a = pivot(f'essieu_porteur_{y}', (0, y, CZ)); ROUES.append(a)
    with pris(a), use_(huile=.4, suie=.5):
        rond((-87, y, CZ), (87, y, CZ), 5, 'acier', 12, 'Essieu')
        for s in (1, -1):
            F = base3((s*72, y, CZ), Y*s, X*s)
            tour('Bandage', [(30.5, 1), (39, .5), (39, 3.5), (36.2, 4.6), (36, 12), (30.5, 12), (30.5, 1)], F, 'acier_poli', 26)
            L = [cercle(0, 0, 31, 28)]
            for i in range(6):
                a0 = i*math.pi/3; L.append([(q*math.cos(a0+d), q*math.sin(a0+d)) for q, d in ((26,.2), (27,.52), (26,.84), (13,.76), (13,.28))])
            plaque('Voile_roue', L, 4.6, F@Matrix.Translation((0,0,8)), 'peinture_rouge', .8)
            tour('Moyeu_roue_porteuse', arrondir([(0,0), (10.5,0), (10.5,13), (7,16), (4,17), (0,17)], 1.4), F, 'fonte', 12)
            couronne_vis(F@Matrix.Translation((0,0,13.2)), 7.6, 5, 1.1, 0, 'acier')
            for i in range(6):
                a0 = i*math.pi/3+.02; vis(F@vec(33.2*math.cos(a0), 33.2*math.sin(a0), 11.8), F.to_3x3()@Z, .9, 'acier', 'fendue', False)
    with use_(huile=.6):
        for s in (1, -1):
            boite('Boite_essieu', (s*88, y, CZ), (9, 26, 26), 'fonte', 3); disque((s*92.5, y, CZ), X*s, 8, 3, 'laiton_mat', 20, 'Couvercle_boite'); couronne_vis(repere((s*95.5, y, CZ), X*s), 5.6, 4, .9); graisseur((s*92, y-8, CZ+14), Z, 1.6)
            for k in (-1, 1): boite('Guide_boite', (s*88, y+k*15.5, CZ+6), (9, 4, 36), 'fer_noir', .8)
            boite('Plaque_garde', (s*72, y, 70), (6, 40, 20), 'fonte', 1.2)
            for i in range(4):
                l = 34-i*6; balayage('Lame_ressort', [(s*89, y+t*l, CZ+22-i*2+4*(t*t*(l/34)**2)) for t in (-1,-.5,0,.5,1)], [(-4,-.95), (4,-.95), (4,.95), (-4,.95)], 'acier')
            boite('Bride_ressort', (s*89, y, CZ+17), (10, 7, 14), 'fer_noir', .8)
            for k in (-1, 1):
                rond((s*89, y+k*33, CZ+22), (s*89, y+k*33, 74), 1.6, 'acier_poli', 8, 'Jumelle'); boite('Ferrure_ressort', (s*77, y+k*33, 75), (30, 6, 5), 'fer_noir', 1)
for y in CY: roue_porteuse(y)

# ================= CHASSE-CORPS, TAMPONS, ATTELAGE
with use_(suie=.45, huile=.2):
    boite('Traverse_avant', (0, -342, 90), (212, 18, 30), 'peinture_rouge', 2.5)
    clous((-102, -351.1, 100), (102, -351.1, 100), -Y, 9.5, 1.6, 'fer_noir'); clous((-102, -351.1, 80), (102, -351.1, 80), -Y, 9.5, 1.6, 'fer_noir')
    for s in (1, -1):
        disque((s*78, -351, 90), -Y, 8, 14, 'fer_noir', 12, 'Corps_tampon'); disque((s*78, -365, 90), -Y, 5.2, 12, 'acier_poli', 12, 'Tige_tampon'); disque((s*78, -377, 90), -Y, 15, 5, 'acier', 20, 'Tampon', 1.6)
        ressort((s*78, -354, 90), (s*78, -366, 90), 7, 1.2, 4)
        # soubassements du chasse-corps
        rond((s*88, -345, 75), (s*92, -356, 14), 3, 'fer_noir', 8, 'Jambe_chasse')
    for i in range(-6, 7):
        x = i*15.; t = abs(i)/6.; y0 = -351.5+t*9; y1 = -385+t*28
        rond((x*.9, y0, 76), (x, y1, 13), 2.4, 'peinture_rouge', 8, 'Barreau_chasse')
    tuyau('Lisse_chasse', [(-92, -357, 14), (-48, -373, 13), (0, -385, 12), (48, -373, 13), (92, -357, 14)], 3.6, 'fonte', False, n=10)
    tuyau('Lisse_haute', [(-88, -354, 46), (0, -370, 46), (88, -354, 46)], 2.2, 'fonte', False, n=8)
    # attelage court arrière
    boite('Traverse_arriere', (0, 342, 92), (180, 14, 24), 'fer_noir', 2)
    boite('Chape_attelage', (0, 353, 84), (26, 12, 18), 'fonte', 2); disque((0, 362, 75), Z, 3.6, 22, 'acier_poli', 12, 'Broche'); disque((0, 362, 97), Z, 5.4, 3, 'laiton_mat', 12, 'Tete_broche')
    tour('Anneau_attelage', [(9, -4), (13, -4), (15, 0), (13, 4), (9, 4), (7.4, 0), (9, -4)], Matrix.Translation((0, 372, 82)), 'acier', 20)
    boite('Barre_attelage', (0, 362, 82), (8, 14, 6), 'acier', 1)
    for s in (1, -1):
        disque((s*66, 349, 92), Y, 9, 9, 'fer_noir', 14, 'Tampon_arriere'); disque((s*66, 358, 92), Y, 13, 4, 'acier', 24, 'Plateau_arriere', 1.2)
        chaine([(s*30, 347, 83), (s*24, 362, 56), (s*3, 362, 77)], 8., 3., False, 'fer_noir')

# ================= MARCHEPIEDS et mains courantes (flancs arrière)
for s in (1, -1):
    boite('Marchepied', (s*102, 208, 36), (26, 70, 4), 'plaque_sol', 1); balayage('Nez_marche', [(s*114.5, 174, 36), (s*114.5, 242, 36)], [(-1.4,-2.4), (1.4,-2.4), (1.4,2.4), (-1.4,2.4)], 'laiton')
    boite_col((s*102, 208, 34), (26, 70, 4))
    for y in (180, 236): tuyau('Bras_marche', [(s*66, y, 70), (s*102, y, 65), (s*110, y, 38)], 2., 'fer_noir', False, n=8)
    for y in (178, 234): rond((s*111, y, 37), (s*111, y, 168), 1.8, 'laiton', 10, 'Montant_main'); disque((s*111, y, 167.4), Z, 3, 2.4, 'laiton', 10, 'Pommeau'); tour('Embase', [(4, 36), (4, 40), (2, 41)], Matrix.Translation((s*111, y, 0)), 'laiton_mat', 10)
    rond((s*111, 178, 150), (s*111, 234, 150), 1.6, 'laiton', 10, 'Main_courante')
    ancre('assise', (s*96, 208, 40), (s, 0, 0))

# ================= CHAUDIERE inclinée de 6,8°
B0 = vec(0, -290, 152); AX = vec(0, math.cos(math.radians(6.8)), math.sin(math.radians(6.8))); NH = vec(0, -AX.z, AX.y)
def BP(t, a=90., r=0.):
    a = math.radians(a); return B0+AX*t+X*(r*math.cos(a))+NH*(r*math.sin(a))
BF = base3(B0, X, AX)          # z local : axe de chaudière vers l'arrière
def cyl(nom, t0, t1, r, mat, n=32): return tour(nom, [(0,t0), (r,t0), (r,t1), (0,t1)], BF, mat, n)
def anneau(t, r, l, mat='laiton', nom='Cerclage', n=30): tour(nom, [(r-1, t-l/2), (r+1.4, t-l/2+.8), (r+1.4, t+l/2-.8), (r-1, t+l/2)], BF, mat, n)
def clous_anneau(t, r, n, rr=1.2, mat='bronze', a0=0.):
    P, N = [], []
    for i in range(n):
        a = a0+360*i/n; P.append(BP(t, a, r)); N.append((BP(t, a, r)-BP(t)).normalized())
    rivets(P, N, rr, mat)
with pris(CAI):
    with use_(suie=.85):
        tour('Boite_a_fumee', [(0,0), (66,0), (69,3), (69,66), (66.5,70), (0,70)], BF, 'fonte', 30)
        for t in (4, 66): anneau(t, 69, 6, 'fer_noir'); clous_anneau(t, 70.6, 28, 1.5, 'fer_noir')
    with use_(suie=.55, huile=.15):
        cyl('Virole', 68, 302, 64, 'peinture_verte')
        for t in (73, 132, 196, 252, 299): anneau(t, 64, 8, 'laiton'); clous_anneau(t, 65.6, 24, 1.2, 'laiton_mat', (t % 7))
        for a in (58, 122, 238, 302):
            for t0, t1 in ((80, 126), (140, 190), (204, 246), (258, 294)):
                P = [BP(t, a, 64.) for t in np.linspace(t0, t1, 6)]; rivets(P, [(BP(0, a, 64.)-BP(0)).normalized()]*6, 1.1, 'bronze')
    with use_(suie=.7):
        # greffe : tôle rapportée rouillée, boulonnée de travers
        plaque('Greffe_tole', [rectangle(42, 34, 3)], 1.6, base3(BP(172, 25, 65), AX, (BP(172, 25, 65)-BP(172))), 'tole_rouillee', .4)
        rivets([BP(172+dx, 25+da, 66.2) for dx, da in ((-17,-12), (17,-12), (17,12), (-17,12), (0,-13), (0,13), (-18,0), (18,0))], [(BP(172, 25, 66)-BP(172)).normalized()]*8, 1.6, 'fer_noir')
    # boîte à feu (Belpaire) à l'arrière : faces plates
    pf = [(x, z) for x, z in ((66,-58), (70,-30), (70,30), (62,58), (38,68), (-38,68), (-62,58), (-70,30), (-70,-30), (-66,-58))]
    with use_(suie=.75):
        o = balayage('Boite_a_feu', [BP(298), BP(400)], [(x, z) for x, z in pf], 'peinture_noire', NH)
        for t in (302, 350, 396):
            balayage('Cerclage_feu', [BP(t-3.2), BP(t+3.2)], [(x*1.035, z*1.035) for x, z in pf], 'laiton_mat', NH)
            for x, z in pf: rivets([BP(t, 0, 0)+X*x*1.038+NH*z*1.038], [(X*x+NH*z).normalized()], 1.7, 'fer_noir')
        for s in (1, -1):
            for z in (-42, -12, 18, 46):
                x_ = 70.2 if abs(z) <= 30 else 70.2-(8 if z > 0 else 4)*(abs(z)-30)/28.
                clous(BP(308)+X*s*x_+NH*z, BP(390)+X*s*x_+NH*z, X*s, 14, 1.3, 'bronze')
    # face arrière du foyer : plaque fermée, niveau à glace, robinets de jauge
    dos = base3(BP(399.4), X, AX)
    plaque('Dos_foyer', [[(x*1.0, -z) for x, z in pf]], 3, base3(BP(399.4), X, AX) if (dos.to_3x3()@Y).z < 0 else dos@Matrix.Rotation(math.pi, 4, 'Z'), 'peinture_noire', .6)
    for x, z in pf: rivets([BP(401.2)+X*x*.9+NH*z*.9], [AX], 2., 'bronze')
    rivets([BP(401.2)+X*x+NH*z for x in (-36, -12, 12, 36) for z in (-52, 58)], [AX]*8, 1.8, 'bronze')
    rond(BP(403)+X*34+NH*-6, BP(403)+X*34+NH*42, 2.8, 'verre', 10, 'Niveau_foyer')
    for z in (-8, 44):
        rond(BP(398)+X*34+NH*z, BP(405)+X*34+NH*z, 4, 'laiton', 8, 'Monture_foyer'); disque(BP(403)+X*40+NH*z, X, 3, 4, 'laiton', 8, 'Cle_niveau')
    for x, z in ((-34, 30), (-34, 8), (-34, -14)):
        rond(BP(399)+X*x+NH*z, BP(408)+X*x+NH*z, 2, 'laiton', 8, 'Jauge'); disque(BP(406)+X*(x-6)+NH*z, X, 1.6, 8, 'acier', 6, 'Cle_jauge')
    tuyau('Cuivre_foyer', [BP(402)+X*-20+NH*40, BP(410)+X*-8+NH*54, BP(410)+X*12+NH*50, BP(402)+X*34+NH*44], 1.8, 'cuivre', n=7)
    cadran(repere(BP(404.5)+NH*22-X*4, AX), 11, 16, 13, 9, 24)
    rond(BP(398)+NH*22-X*4, BP(405)+NH*22-X*4, 3, 'laiton', 8, 'Raccord_cadran')
    disque(BP(404.1)+NH*22-X*4, AX, 12, 1.8, 'laiton_mat', 20, 'Fond_cadran')
    # berceaux de hauteurs différentes sous la chaudière
    for t, r in ((88, 64), (268, 64)):
        c = BP(t); zf = 104; zb = c.z-r
        arc = [(math.cos(math.radians(a))*(r+1), math.sin(math.radians(a))*(r+1)) for a in np.linspace(225, 315, 9)]
        pts = [(x, c.z+z) for x, z in arc]; pts += [(pts[-1][0]+4, zf-2), (58, zf-2), (58, zf-8), (-58, zf-8), (-58, zf-2), (pts[0][0]-4, zf-2)]
        plaque('Berceau', [pts, [(-18, zf), (18, zf), (10, c.z-r-6), (-10, c.z-r-6)]], 10, base3((0, c.y, 0), X, -Y), 'fonte', 1.6)
        for s in (1, -1): clous((s*52, c.y-4.8, zf-5), (s*24, c.y-4.8, zf-5), -Y, 7, 1.6, 'acier'); clous((s*26, c.y-4.8, zb+1), (s*44, c.y-4.8, zb+11), -Y, 7, 1.6, 'acier')

# ---------------- foyer : porte ajourée à droite, braise et lueur
with pris(CAI):
    FD = BP(345)+X*72.5-NH*14; n_ = X
    Fd = base3(FD, AX, X)
    plaque('Cadre_foyer', [rectangle(56, 52, 12), rectangle(42, 38, 9)], 6, Fd, 'fonte', 1.4)
    boite('Fond_braise', (0,0,0), (1, 40, 36), 'braise', .2, Matrix.Translation(FD-X*1.5))
    o_ = plaque('Porte_foyer', [rectangle(42, 38, 9)]+[rectangle(5.4, 27, 2.7, x, 0) for x in (-13.5, -4.5, 4.5, 13.5)], 2.6, base3(FD+X*3.4, AX, X), 'fer_noir', .8)
    cercle_clous(FD+X*5, X, 23.5, 10, 1.6, 'acier')
    for dz in (-12, 12): disque(base3(FD, AX, X)@vec(-27, dz, 3), X, 3.4, 4, 'acier', 10, 'Gond_foyer')
    rond(base3(FD, AX, X)@vec(16, -3, 4.4), base3(FD, AX, X)@vec(27, 4, 9), 2, 'acier_poli', 8, 'Poignee_foyer'); disque(base3(FD, AX, X)@vec(27, 4, 9), X, 3.2, 3, 'laiton', 10, 'Bouton')
    vapeur(FD+X*5, (1, 0, .2), .15, .14, .3, genre='braises', rythme=.6)
    lampe(FD+X*10, 90, (1., .42, .12), 4, parent=CAI, groupe='forge')
    boite_col((0, 30, 120), (146, 380, 150))

# ================= CHEMINEE penchée, DOME, SOUPAPES, CLOCHE, SIFFLET, MANOMETRE
with pris(CAI):
    cb = BP(36, 90, 66); cd_ = (NH*1.0-Y*0.0+AX*(-.22)).normalized()
    with use_(suie=1.0):
        F = repere(cb, cd_)
        tour('Embase_cheminee', arrondir([(0,-6), (34,-6), (34,2), (27,6), (21,14), (0,14)], 1.2), F, 'fonte', 28)
        couronne_vis(F, 30, 10, 1.6, 2, 'acier')
        tour('Fut_cheminee', [(18,8), (16.5,52), (18,76), (26,88), (27,92), (23,94), (15,86), (13,54), (13,8)], F, 'peinture_noire', 28)
        for z, r in ((30, 17.4), (68, 17.4)): tour('Cercle_cheminee', [(r-.6,z-3), (r+1.2,z-2), (r+1.2,z+2), (r-.6,z+3)], F, 'laiton_mat', 28)
        tour('Couronne_cheminee', [(26.5,88), (28.5,89), (28.5,93), (24,95), (22,93)], F, 'laiton', 28)
        for i in range(10): a = TAU*i/10; rond(F@vec(27*math.cos(a), 27*math.sin(a), 91), F@vec(31*math.cos(a), 31*math.sin(a), 104), 1.3, 'fer_noir', 6, 'Dent_cheminee')
        tour('Trou', [(0,60), (13.4,60)], F, 'trou', 24)
        vapeur(F@vec(0,0,96), cd_, 1.3, .55, 2.0, genre='fumee', rythme=2.2)
        vapeur(F@vec(0,0,96), cd_, .7, .4, 2.4, rythme=1.1)
    # hauban de cheminée
    for s in (1, -1): rond(F@vec(s*16.6, 0, 58), BP(128, 90+s*35, 63), 1.1, 'acier', 6, 'Hauban')
    # dôme de prise de vapeur
    tDO = 190; c = BP(tDO, 90, 61)
    Fd = repere(c, NH)
    tour('Collet_dome', arrondir([(0,0), (36,0), (36,5), (29,9), (0,9)], 1), Fd, 'fonte', 28); couronne_vis(Fd, 32.5, 12, 1.5, 5.5)
    tour('Dome', arrondir([(0,5), (26,5), (26,28), (23,38), (15,46), (6,49), (0,49)], 2.4), Fd, 'laiton', 28)
    tour('Ceinture_dome', [(25.8, 12), (27.4, 13), (27.4, 17), (25.8, 18)], Fd, 'laiton_mat', 28)
    clous_dome = [Fd@vec(27.6*math.cos(TAU*i/14), 27.6*math.sin(TAU*i/14), 15) for i in range(14)]; rivets(clous_dome, [(p-Fd@vec(0,0,15)).normalized() for p in clous_dome], 1.1, 'bronze')
    # sifflet grave, orgue à deux tuyaux, sur le dôme
    top = Fd@vec(0,0,48)
    rond(top, top+NH*8, 3.6, 'bronze', 12, 'Pied_sifflet')
    for dx, h_, r_ in ((-6.5, 30, 5.6), (7, 20, 4.4)):
        o0 = top+NH*6+X*dx; Fs = repere(o0, NH)
        tour('Sifflet', arrondir([(0,0), (r_*.5,0), (r_*.7,3), (r_,6), (r_*.95,7), (r_*.95,h_), (r_*1.15,h_+1.5), (r_*.3,h_+4), (0,h_+5)], .8), Fs, 'laiton', 20)
        maillage('Fente_sifflet', [Fs@vec(-r_*.62,-r_*.9,8), Fs@vec(r_*.62,-r_*.9,8), Fs@vec(r_*.62,-r_*.9,11), Fs@vec(-r_*.62,-r_*.9,11)], [(0,1,2,3)], 'trou')
        rond(top+NH*7, o0+NH, 1.6, 'bronze', 8, 'Coude_sifflet')
    ancre('emetteur', top+NH*40, (0, 0, 1), parent=CAI, genre='vapeur', debit=.5, taille=.18, vitesse=2.6, rythme=.25)
    # soupapes de sûreté, à contrepoids sur leviers
    for s in (1, -1):
        c = BP(264, 90-s*19, 62); d = (c-BP(264)).normalized(); Fs = repere(c, d)
        tour('Soupape', arrondir([(0,-1), (11,-1), (11,4), (6,6), (6,15), (9,17), (9,20), (3,22), (0,22)], .8), Fs, 'laiton', 20); couronne_vis(Fs, 8.6, 6, .9, 4)
        head = c+d*23
        rond(head-AX*4, head+AX*30, 1.4, 'acier', 8, 'Levier_soupape'); disque(head+AX*28-X*3, X, 5, 6, 'fonte', 12, 'Contrepoids_soupape'); disque(c+d*20-X*2.5, X, 3, 5, 'acier', 10, 'Axe_soupape')
        tuyau('Echappement_soupape', [c+d*10+X*s*5, c+d*13+X*s*14, c+d*30+X*s*17], 2.2, 'cuivre', n=8)
        vapeur(c+d*32+X*s*17, d, .3, .1, 1.4, rythme=1.7)
    # manomètre à cadran émaillé côté droit, près du foyer
    pm = BP(292, 40, 66)
    cadran(repere(pm+X*7, (1, -.25, .1)), 12, 16, 13, 10, 32, animer=(.05, 2.))
    rond(pm-X*4, pm+X*8, 2.6, 'laiton', 10, 'Raccord_mano')
    tuyau('Siphon_mano', [pm+X*4, pm+X*9-Z*16, pm+X*4-Z*28, BP(292, 8, 64)], 1.1, 'cuivre', n=8)

# ---------------- cloche sur son joug
with pris(CAI):
    pc = BP(116, 90, 64)
    zt = pc.z+42
    for s in (1, -1):
        tuyau('Joug', [BP(116, 90+s*22, 62), pc+X*s*26+NH*10, vec(s*23, pc.y, zt)], 3., 'fer_noir', True, n=8); disque((s*23-3, pc.y, zt), X, 5.4, 6, 'bronze', 14, 'Palier_cloche'); graisseur((s*24, pc.y, zt+5), Z, 1.4)
    CLO = pivot('cloche', (0, pc.y, zt), CAI)
    with pris(CLO):
        rond((-29, pc.y, zt), (29, pc.y, zt), 2.2, 'acier_poli', 10, 'Axe_cloche')
        boite('Mouton', (0, pc.y, zt-3), (20, 7, 7), 'fonte', 1.2)
        Fc = repere((0, pc.y, zt-6), -Z)
        tour('Cloche', arrondir([(0,0), (7,0), (9.5,3), (10.5,14), (13,22), (17,28), (17.6,30.5), (15.2,31), (12,26), (8.4,17), (7,4), (0,3)], .6), Fc, 'bronze', 22)
        tour('Filet_cloche', [(10.6,12), (11.4,13), (11.4,14.5), (10.6,15.5)], Fc, 'laiton', 32)
        rond((0, pc.y, zt-6), (0, pc.y, zt-33), 1.2, 'acier', 6, 'Tige_battant'); disque((0, pc.y, zt-37), Z, 3.6, 5.6, 'acier', 12, 'Battant', 2)
        rond((29, pc.y, zt), (29, pc.y+2, zt-14), 1.6, 'acier', 8, 'Levier_cloche'); disque((29-2, pc.y+2, zt-14), X, 2.6, 4, 'laiton', 8, 'Oeil_levier')
    av = set(bpy.data.objects); rond((29, pc.y+2, zt-14), (30, BP(250, 55, 66).y, BP(250, 55, 66).z+5), .7, 'acier', 6, 'Cable_cloche')
    viser(set(bpy.data.objects)-av, CLO, vec(29, pc.y+2, zt-14), CAI, vec(30, BP(250, 55, 66).y, BP(250, 55, 66).z+5))
    boite('Poulie_cable', (30, BP(250, 55, 66).y, BP(250, 55, 66).z+1), (5, 8, 10), 'fonte', 1)

# ================= BACHE A EAU (flanc gauche seulement) et injecteur
with pris(CAI):
    with use_(suie=.45, huile=.2):
        pts = [(-112, 124), (-112, 196), (-104, 206), (-80, 206), (-72, 196), (-72, 124), (-78, 118), (-106, 118)]
        y0_, y1_ = -150, 6
        balayage('Bache', [(0, y0_, 0), (0, y1_, 0)], [(x, z) for x, z in pts][::-1], 'tole', Z)
        for y in (-140, -96, -52, -5):
            balayage('Frette_bache', [(0, y-2.4, 0), (0, y+2.4, 0)], [((x+92)*1.05-92, (z-162)*1.04+162) for x, z in pts][::-1], 'laiton_mat', Z)
        for z in (130, 162, 193): clous((-113.2, y0_+8, z), (-113.2, y1_-8, z), -X, 10, 1.4, 'bronze')
        for y in (-126, -76, -26):
            boite('Potence_bache', (-72, y, 118), (22, 7, 6), 'fer_noir', 1); rond((-80, y, 118), (-60, y, 100), 2.2, 'fer_noir', 8, 'Jambe_bache')
        boite('Trappe_bache', (-92, -96, 208), (26, 30, 4), 'fonte', 1.2); disque((-92, -96, 210), Z, 3, 4, 'laiton', 10, 'Poignee_trappe')
        couronne_vis(Matrix.Translation((-92, -96, 210)), 12, 4, 1., 0)
        # niveau à glace épaisse
        rond((-116, -20, 136), (-116, -20, 190), 3.6, 'verre', 12, 'Niveau'); rond((-116, -20, 135), (-116, -20, 168), 2., 'email_bleu', 8, 'Eau')
        for z in (134, 190): boite('Monture_niveau', (-114, -20, z), (10, 10, 6), 'laiton', 1.4); disque((-116, -20, z-9 if z < 160 else z+3), Z, 2.2, 6, 'laiton', 8, 'Boisseau')
        plaque_id((-112.1, -76, 178), -X, [('EAU 900 L', 4.8), ('PURGER AU FROID OU PAYER', 2.8)], 46, 17)
    # injecteur : bâche -> chaudière
    tuyau('Aspiration', [(-92, 4, 126), (-92, 20, 112), (-78, 46, 108), (-74, 70, 122)], 3.6, 'cuivre', n=10); bride((-90, 17, 115), (0, .7, -.7), 3.6, 'bronze')
    disque((-74, 70, 120), Z, 8, 16, 'bronze', 16, 'Injecteur'); robinet((-74, 70, 144), Z, -X, 2.6)
    tuyau('Refoulement', [(-74, 70, 134), (-76, 72, 160), (-72, 58, 176), (-62, 30, 186)], 2.8, 'cuivre', n=10); bride((-64, 34, 184), (.5, -.8, .3), 2.8, 'bronze')

# ================= TUYAUTERIE vapeur : dôme -> cylindres, échappement -> boîte à fumée
with pris(CAI):
    with use_(suie=.6):
        for s in (1, -1):
            p0 = BP(190, 90-s*55, 69)
            F = vec(s*101, MY, MZ)+U*180+NU*29
            tuyau('Vapeur_admission', [BP(190, 90-s*12, 90), BP(188, 90-s*40, 84), BP(150, 90-s*80, 80), vec(s*84, -185, 118), vec(F.x, F.y+2, F.z+22), vec(F.x, F.y, F.z+2)], 6, 'cuivre', n=9)
            for p, d in ((vec(F.x, F.y+.5, F.z+8), (0, 0, 1)),): bride(p, d, 6, 'bronze')
            collier(BP(150, 90-s*80, 80), AX, 6.2, 'laiton')
            tuyau('Echappement', [vec(F.x, F.y-9, F.z-1), vec(F.x, F.y-18, F.z+22), vec(s*86, -270, 108), BP(30, 90-s*108, 68)], 7, 'fonte', n=9)
            bride(BP(30, 90-s*108, 70), (s, 0, -.3), 7, 'fonte')
    # régulateur : tringle tirée du foyer au dôme
    tuyau('Tringle_regulateur', [BP(196, 90, 110)+X*27, BP(236, 62, 80), BP(296, 50, 78), BP(352, 45, 84)], 1.3, 'acier_poli', False, n=8)
    rond(BP(196, 90, 110)+X*2, BP(196, 90, 110)+X*30, 2, 'laiton', 8, 'Renvoi_regulateur')
    rond(BP(352, 45, 84), BP(372, 34, 102), 2.2, 'acier', 8, 'Levier_regulateur'); disque(BP(372, 34, 102), AX, 4.2, 5, 'laiton', 12, 'Poignee_regulateur')

# levier de renversement, cranté, côté droit
RV = vec(78, 92, 120)
with pris(CAI):
    secteur = [(math.cos(a)*40, math.sin(a)*40) for a in np.linspace(.9, 2.25, 14)]+[(math.cos(a)*30, math.sin(a)*30) for a in np.linspace(2.25, .9, 14)]
    plaque('Secteur_renversement', [secteur]+[cercle(35*math.cos(a), 35*math.sin(a), 1.8) for a in np.linspace(1.0, 2.15, 7)], 3, base3((82, 92, 110), Y, X), 'laiton_mat', .5)
    disque((76, 92, 110), X, 5.5, 8, 'bronze', 12, 'Axe_renversement')
    LEV = pivot('levier_renversement', (86, 92, 110), CAI)
    with pris(LEV):
        rond((86, 92, 108), (86, 80, 172), 2.4, 'acier', 8, 'Levier_renv'); disque((86, 80, 170), Z, 4, 8, 'peinture_rouge', 10, 'Poignee_renv'); disque((83, 92, 110), X, 4, 7, 'acier', 10, 'Moyeu_renv')
    tuyau('Barre_renversement', [(86, 91, 114), (83, 20, 104), (78, -90, 101), (90, -170, 104), (101, -214, 100)], 1.5, 'acier', False, n=8)
    for y in (20, -90): boite('Guide_barre', (78, y, 100), (26, 6, 5), 'fer_noir', .8)

# ================= SOUTE à houille (entonnoir), vis sans fin, tête de charbon
with pris(CAI):
    with use_(suie=.75, huile=.15):
        # trémie en pans inclinés
        yA, yB, yC, yD = 150, 162, 312, 326; zb, zt = 112, 224
        bas = [(-62, 168, zb), (62, 168, zb), (62, 306, zb), (-62, 306, zb)]; haut = [(-100, 142, zt), (100, 142, zt), (100, 326, zt), (-100, 326, zt)]
        V_ = [vec(*p) for p in bas+haut]
        for i in range(4):
            j = (i+1) % 4; a, b, c_, d = V_[i], V_[j], V_[4+j], V_[4+i]; n = (b-a).cross(d-a).normalized(); n = n if n.dot((a+b+c_+d)/4-vec(0, 234, 170)) > 0 else -n
            maillage('Pan_soute', [a-n*0, b, c_, d, a+n*3, b+n*3, c_+n*3, d+n*3], [(0,1,2,3), (7,6,5,4), (0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0)], 'tole_rouillee' if i == 1 else 'peinture_noire')
            for u in (.5,):
                pa, pb_ = a.lerp(b, u), d.lerp(c_, u); balayage('Nervure', [pa+n*3.6, pb_+n*3.6], [(-4,-1.8), (4,-1.8), (4,1.8), (-4,1.8)], 'fer_noir', n)
                clous(pa+n*5.3+(pb_-pa)*.05, pb_+n*5.3-(pb_-pa)*.05, n, 11, 1.6, 'bronze')
            clous(a+n*3.2+(d-a)*.06+(b-a)*.04, b+n*3.2+(c_-b)*.06+(a-b)*.04, n, 11, 1.5, 'bronze')
            clous(d+n*3.2-(d-a)*.06+(c_-d)*.04, c_+n*3.2-(c_-b)*.06+(d-c_)*.04, n, 11, 1.5, 'bronze')
        maillage('Fond_soute', [vec(*p) for p in bas], [(0,1,2,3)], 'fer_noir')
        for i in range(4):
            a, b = V_[4+i], V_[4+(i+1) % 4]; balayage('Bord_soute', [a, b], [(-3.6,-3.6), (3.6,-3.6), (3.6,3.6), (-3.6,3.6)], 'laiton_mat'); disque(a-Z*3, Z, 5.4, 9, 'laiton', 10, 'Coin')
        for s in (1, -1):
            for y in (172, 298):
                rond((s*56, y, 104), (s*62, y, 116), 4, 'fer_noir', 8, 'Pied_soute'); boite('Semelle_pied', (s*56, y, 104), (14, 14, 4), 'fonte', 1)
    # tas de houille
    rg = np.random.default_rng(417)
    with use_(suie=1.0):
        def haut_(x, y): return 30*max(0, 1-(x/96)**2-((y-236)/96)**2)**.8
        gx = np.linspace(-92, 92, 11); gy = np.linspace(147, 323, 11)
        V = [(x, y, 196+haut_(x, y)) for y in gy for x in gx]; F = [(j*11+i, j*11+i+1, (j+1)*11+i+1, (j+1)*11+i) for j in range(10) for i in range(10)]
        maillage('Masse_houille', V, F, 'charbon', lisse=25.)
        def caillou(p, r):
            V = np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)], float)*r*rg.uniform(.6, 1.2, (6,1))
            Q = np.array(Matrix.Rotation(rg.uniform(0, 6.28), 3, 'Z')@Matrix.Rotation(rg.uniform(0, 6.28), 3, 'X'))
            V = V@Q.T+np.array(p); F = [(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]; maillage('Houille', V, F, 'charbon', lisse=20.)
        for i in range(90):
            x = rg.uniform(-82, 82); y = rg.uniform(160, 308); r_ = rg.uniform(7, 14)
            caillou((x, y, 196+haut_(x, y)+r_*.2), r_)
        pass
    ancre('interaction', (0, 326, 225), (0, 1, 0), parent=CAI, action='charger la soute')
    # vis de soute : auge à droite, spire, entrée dans le foyer
    a0 = vec(84, 176, 124); a1 = vec(79, 76, 156); ad = (a1-a0).normalized(); L_ = (a1-a0).length
    Fa = base3(a0, X, ad)
    Fau = base3(a0, ad, X)
    for s_ in (1,): pass
    up = (Z-ad*Z.dot(ad)).normalized(); side = ad.cross(up).normalized()
    sec = [(math.cos(a)*14.5, math.sin(a)*14.5) for a in np.linspace(math.pi, TAU, 9)]+[(math.cos(a)*12.6, math.sin(a)*12.6) for a in np.linspace(TAU, math.pi, 9)]
    balayage('Auge', [a0-ad*6, a1+ad*2], sec, 'tole', up)
    for u in (.05, .5, .93):
        p = a0+ad*(L_*u)
        tour('Bride_auge', [(14.4,-2.4), (16.2,-2.4), (16.2,2.4), (14.4,2.4)], repere(p, ad), 'laiton_mat', 24, mod=None) if u != .5 else boite('Potence_auge', (p.x-9, p.y, p.z-17), (22, 7, 6), 'fer_noir', 1)
    for u in (.05, .93):
        p = a0+ad*(L_*u); rond(p-up*13, vec(64, p.y, p.z-16), 2.6, 'fer_noir', 8, 'Jambe_auge')
    VIS = pivot('vis_de_soute', a0, CAI, ad)
    with pris(VIS):
        rond(a0-ad*10, a1+ad*8, 2.6, 'acier', 10, 'Arbre_vis')
        P1, P2 = [], []
        e1 = up; e2 = ad.cross(e1)
        k = 17*5
        for i in range(k+1):
            u = i/k; th = TAU*5*u; d_ = e1*math.cos(th)+e2*math.sin(th); P1.append(a0+ad*(L_*u)+d_*2.4); P2.append(a0+ad*(L_*u)+d_*10.6+ad*.8)
        V = [p for p in P1]+[p for p in P2]+[p+ad*1.4 for p in P1]+[p+ad*1.4 for p in P2]
        n1 = k+1; F = []
        for i in range(k):
            F += [(i, i+1, n1+i+1, n1+i), (3*n1+i, 3*n1+i+1, 2*n1+i+1, 2*n1+i), (n1+i, n1+i+1, 3*n1+i+1, 3*n1+i)]
        maillage('Spire', V, F, 'acier_poli', lisse=60.)
        # roue de vis sans fin z 30 module 4
        plaque('Roue_vis', _developpante(.4, 30, trou=2.4, bras=0), 4, repere(a0-ad*9, ad), 'laiton', .2)
    global WP
    WP = a0-ad*9+up*7.8
    # goulotte vers la porte du foyer
    maillage('Goulotte', [vec(74, 82, 142), vec(94, 82, 142), vec(94, 60, 152), vec(74, 60, 150), vec(74, 82, 145), vec(94, 82, 145), vec(94, 60, 155), vec(74, 60, 153)], [(0,1,2,3), (7,6,5,4), (1,5,6,2), (0,3,7,4)], 'fonte')
    ancre('interaction', (96, 120, 140), (1, 0, 0), parent=CAI, action='remplacer la goupille de la vis')

# ================= TRAIN DE LA VIS DE SOUTE (flanc droit, à l'air libre)
# essieu porteur 53 tr/min -> chaîne 24/12 -> contre-arbre z45 -> folle z30 -> pignon z20 (module 8) : 240 tr/min à la vis sans fin, roue z30 : 8 tr/min
XG, XC, MG, PAS = 100., 108., .8, 5.
CA = vec(XG, 150, 102); WA = vec(XG, WP.y, WP.z)
d_ = WA-CA; r1_, r2_ = MG*37.5, MG*25
a_i = math.atan2(d_.z, d_.y)-math.acos((r1_**2+d_.length**2-r2_**2)/(2*r1_*d_.length))
M_C = base3((XG, CA.y, CA.z), Y, X)
M_I, ph_i = engrener(M_C, MG, 45, 30, a_i, 0.)
IA = M_I.translation.copy(); a_w = math.atan2(WA.z-IA.z, WA.y-IA.y); M_W, ph_w = engrener(M_I, MG, 30, 20, a_w, ph_i)
CTR = pivot('contre_arbre', CA); FOLLE = pivot('roue_folle', IA); VSF = pivot('arbre_de_vis', WA)
with pris(CTR), use_(huile=.6):
    roue('Roue_vis_z45', MG, 45, 4.6, M_C, 'laiton', trou=2.6, bras=5, moyeu=6)
    disque((XG+2, CA.y, CA.z), X, 4.6, 3, 'bronze', 12, 'Moyeu_contre'); cercle_clous((XG+5, CA.y, CA.z), X, 3.2, 4, .8, 'acier')
    rond((64, CA.y, CA.z), (XC+4, CA.y, CA.z), 2.4, 'acier_poli', 10, 'Contre_arbre')
    pignon_chaine((XC, CA.y, CA.z), X, 12, PAS, 2.2, 'acier'); disque((XC+1, CA.y, CA.z), X, 3.6, 4, 'laiton', 10, 'Ecrou_contre')
with pris(FOLLE), use_(huile=.6):
    roue('Roue_folle_z30', MG, 30, 4.6, M_I@Matrix.Rotation(ph_i, 4, 'Z'), 'laiton_mat', trou=2.2, bras=5, moyeu=4.4)
    disque((XG+2, IA.y, IA.z), X, 3.8, 3, 'acier', 10, 'Moyeu_folle')
with pris(VSF), use_(huile=.6):
    roue('Pignon_vis_z20', MG, 20, 5.2, M_W@Matrix.Rotation(ph_w, 4, 'Z'), 'acier', trou=2.2)
    disque((XG+2.4, WA.y, WA.z), X, 3.4, 2.6, 'laiton', 10, 'Ecrou_vis')
    rond((WP.x-13, WA.y, WA.z), (XG+3, WA.y, WA.z), 2.2, 'acier', 10, 'Arbre_sans_fin')
    tuyau('Vis_sans_fin', [(WP.x-6+12*t/(TAU*4), WA.y+3*math.cos(t), WA.z+3*math.sin(t)) for t in np.linspace(0, TAU*4, 44)], 1.2, 'bronze', False, n=5)
rond((64, IA.y, IA.z), (XG+1, IA.y, IA.z), 2., 'acier', 8, 'Axe_folle')
with use_(huile=.4, suie=.5):
    for a_, b_ in ((CA, IA), (IA, WA)):
        d = b_-a_
        plaque('Lyre', [capsule(d.length, 4.4, 4.4)], 2.4, base3((XG-4.4, a_.y, a_.z), d, X), 'fer_noir', .6)
    for c_ in (CA, IA):
        boite('Palier_train', (67, c_.y, c_.z), (7, 12, 12), 'bronze', 1.4); boite('Console_train', (67, c_.y, c_.z-5), (6, 9, 12), 'fer_noir', 1)
    for dx in (-10, 7): boite('Palier_sans_fin', (WP.x+dx, WA.y, WA.z), (4, 8, 8), 'bronze', 1)
    boite('Bati_sans_fin', (WP.x-10, WA.y, WA.z-9), (6, 9, 14), 'fer_noir', 1)
    rond((WP.x-10, WA.y, WA.z-12), (64, WA.y, 102), 2.4, 'fer_noir', 8, 'Jambe_sans_fin')
# chaîne : grand pignon z24 en bout d'essieu porteur
AE = vec(XC, CY[1], CZ)
with pris(ROUES[1]), use_(huile=.8):
    rond((86, AE.y, AE.z), (XC+4, AE.y, AE.z), 3.6, 'acier', 10, 'Bout_essieu')
    pignon_chaine((XC, AE.y, AE.z), X, 24, PAS, 2.2, 'acier'); disque((XC+1, AE.y, AE.z), X, 7, 4, 'laiton', 14, 'Ecrou_essieu'); couronne_vis(repere((XC+5, AE.y, AE.z), X), 4.8, 4, .8)
def brin():
    R1, R2 = PAS/2/math.sin(math.pi/24), PAS/2/math.sin(math.pi/12); d = CA-AE; th = math.atan2(d.z, d.y); be = math.acos((R1-R2)/math.hypot(d.y, d.z))
    P = [(AE.y+R1*math.cos(a), AE.z+R1*math.sin(a)) for a in np.linspace(th+be, th-be+TAU, 30)]+[(CA.y+R2*math.cos(a), CA.z+R2*math.sin(a)) for a in np.linspace(th-be, th+be, 12)]
    P.append(P[0]); L = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(P, P[1:])])]; n = 2*int(round(L[-1]/PAS/2))
    q = [vec(XC, np.interp(t, L, [a[0] for a in P]), np.interp(t, L, [a[1] for a in P])) for t in np.linspace(0, L[-1], n+1)]
    V, F = [], []
    def pave(c, u, v, w):
        k = len(V); V.extend(c+u*i+v*j+w*l for l in (-1, 1) for j in (-1, 1) for i in (-1, 1))
        F.extend([k+x for x in f] for f in ((0,2,3,1), (4,5,7,6), (0,1,5,4), (2,6,7,3), (0,4,6,2), (1,3,7,5)))
    for i in range(n):
        a, b = q[i], q[i+1]; u = (b-a).normalized(); v = X.cross(u); o = 2.2 if i % 2 else 1.5
        pave((a+b)/2+X*o, u*((b-a).length*.68), v*1.5, X*.35)      # flasque intérieure jamais visible : omise
        pave(a, (u+v)*.9, (v-u)*.9, X*2.8)
    maillage('Chaine_vis', V, F, 'fer_noir')
with use_(huile=.9): brin()

# ================= VISAGE de fonte (porte de la boîte à fumée)
FN = -AX; FU = NH
FF = base3(B0+FN*3, X, FN)    # x droite, y haut, z vers l'avant
def fp(x, y, z=0.): return FF@vec(x, y, z)
with pris(TETE):
    with use_(suie=.7, huile=.1):
        tour('Porte_boite', arrondir([(0,-4), (62,-4), (62,1), (56,4), (30,8), (0,9)], 1.6), FF, 'fonte', 32)
        tour('Cerclage_visage', [(61,-2), (67,-2), (68,2), (63,5), (59,2), (61,-2)], FF, 'laiton', 32)
        cercle_clous(fp(0, 0, 4.6), FN, 64.2, 28, 1.9, 'fer_noir')
        for s in (1,): pass
        # gonds et barres de porte : la porte s'ouvre par la gauche
        for y in (-20, 22):
            balayage('Penture', [fp(-58, y, 6.5), fp(-20, y, 10.5)], [(-1.3,-3.6), (1.3,-3.6), (1.3,3.6), (-1.3,3.6)], 'fer_noir', FN)
            disque(fp(-60, y-7, 3), FU, 4, 14, 'fer_noir', 12, 'Gond')
            clous(fp(-52, y, 9), fp(-26, y, 11.6), FN, 9, 1.4, 'acier')
        # mâchoire de joues : plaques de fonte en relief, une refaite en cuivre
        plaque('Joue_gauche', [[(-55, -8), (-20, -12), (-16, -28), (-30, -50), (-50, -30)]], 4, FF@Matrix.Translation((0, 0, 6)), 'fonte', 1.4)
        plaque('Joue_droite', [[(54, -6), (22, -10), (18, -30), (34, -48), (51, -28)]], 4, FF@Matrix.Translation((0, 0, 6)), 'cuivre', 1.4)
        for x, y in ((-48,-13), (-24,-16), (-31,-42), (-46,-30), (48,-11), (26,-14), (34,-40), (46,-28)): vis(fp(x, y, 8.4), FN, 1.5, 'acier', 'fendue')
    # deux orbites : un grand œil rond à gauche, un petit œil hublot à droite (dépareillés)
    EYES = []
    for nom_, ex, ey, r_ in (('gauche', -25, 17, 19.), ('droit', 28, 12, 13.)):
        F = base3(fp(ex, ey, 5), X, FN)
        tour('Orbite', arrondir([(r_*.8,-2), (r_*1.34,-2), (r_*1.34,6), (r_*1.16,10), (r_*.96,11), (r_*.82,6), (r_*.8,-2)], .8), F, 'fonte', 26)
        tour('Lunette', [(r_*.82,6), (r_*.96,7), (r_*.98,13), (r_*.84,14), (r_*.8,10), (r_*.82,6)], F, 'laiton', 26)
        couronne_vis(F@Matrix.Translation((0,0,9.7)), r_*1.19, 8, 1.3 if r_ > 15 else 1., 0, 'acier')
        tour('Fond_oeil', [(0,3), (r_*.82,3)], F, 'fer_noir', 32)
        tour('Ame_oeil', [(0,6.4), (r_*.26,5.8), (r_*.34,3)], F, 'lampe', 20)
        tour('Lentille', [(r_*.82,9), (r_*.66,12), (r_*.4,14), (0,15)], F, 'verre_ambre', 24)
        tour('Iris', [(r_*.36,14), (r_*.33,15.6), (r_*.24,15.8), (r_*.22,15)], F, 'laiton', 20)
        tour('Pupille', [(r_*.23,15), (r_*.15,16.2), (0,16.6)], F, 'trou', 16)
        for k in range(4 if r_ > 15 else 3):
            a = math.pi/2+TAU*k/(4 if r_ > 15 else 3); rond(F@vec(r_*.9*math.cos(a), r_*.9*math.sin(a), 13.6), F@vec(r_*.5*math.cos(a), r_*.5*math.sin(a), 15.4), .8, 'laiton_mat', 6, 'Griffe_lentille')
        lampe(fp(ex, ey, 24), 26 if r_ > 15 else 15, (1., .58, .2), 6, d=tuple(FN), angle=110, parent=TETE)
        ancre('regard', fp(ex, ey, 19), tuple(FN), parent=TETE)
        # volet : paupière de fonte en demi-coquille sur son axe horizontal au-dessus de l'œil
        hp = fp(ex, ey+r_*.98, 17)
        v = pivot('volet_'+nom_, hp, TETE, FN, X); EYES.append((nom_, v, r_))
        with pris(v):
            prof = [(math.cos(a)*r_*1.13, -r_*.98+math.sin(a)*r_*1.13) for a in np.linspace(0.04, math.pi-.04, 18)]
            prof += [(-r_*1.1, -r_*.84), (-r_*.5, -r_*.56), (r_*.5, -r_*.56), (r_*1.1, -r_*.84)]
            Fv = FF@Matrix.Translation((ex, ey+r_*.98, 22))
            plaque('Volet', [prof], 2.6, Fv, 'laiton_mat', .9)
            balayage('Bord_volet', [Fv@vec(-r_*1.05, -r_*.82, 1.8), Fv@vec(-r_*.5, -r_*.56, 1.8), Fv@vec(r_*.5, -r_*.56, 1.8), Fv@vec(r_*1.05, -r_*.82, 1.8)], [(-1.4,-1.2), (1.4,-1.2), (1.4,1.2), (-1.4,1.2)], 'fer_noir', FN)
            rivets([Fv@vec(r_*.9*math.cos(a), -r_*.98+r_*.9*math.sin(a), 1.6) for a in np.linspace(.55, 2.6, 7)], [FN]*7, 1.2, 'laiton')
            rond(Fv@vec(-r_*1.3, -r_*.7, -.4), Fv@vec(r_*1.3, -r_*.7, -.4), 1.1, 'acier', 8, 'Traverse_volet')
            for k in (-1, 1): disque(Fv@vec(k*r_*1.3-1.6, -r_*.7, -.4), X, 2.4, 3.2, 'laiton', 8, 'Coulisseau')
        for s in (1, -1):
            xg = ex+s*r_*1.3
            rond(fp(xg, ey+r_*1.35, 21.6), fp(xg, ey-r_*1.05, 21.6), 1.1, 'acier_poli', 8, 'Tringle_volet')
            for yg in (ey+r_*1.35, ey-r_*1.05): rond(fp(xg, yg, 3), fp(xg, yg, 22.6), 1.8, 'fonte', 8, 'Patte_volet')
    # loquet central à volant : la « serrure » de la porte, en lieu de nez
    pl = fp(3, -9, 9)
    boite('Platine_loquet', (0,0,0), (12, 22, 3), 'laiton_mat', 1.2, FF@Matrix.Translation((3, -9, 9.4)))
    disque(pl, FN, 5.4, 10, 'bronze', 14, 'Moyeu_loquet')
    LOQ = pivot('loquet', fp(3, -9, 19), TETE, FN, X)
    with pris(LOQ):
        Fl = FF@Matrix.Translation((3, -9, 19))@Matrix.Scale(.72, 4)
        tour('Volant_loquet', [(10.4,-1.6), (13,-1.6), (13.6,0), (13,1.6), (10.4,1.6), (9.8,0), (10.4,-1.6)], Fl, 'laiton', 32)
        for k in range(5): a = TAU*k/5+.3; rond(Fl@vec(0,0,0), Fl@vec(11.4*math.cos(a), 11.4*math.sin(a), 0), 1.4, 'laiton', 8, 'Rayon_loquet')
        disque(Fl@vec(0,0,-1), FN, 3.8, 5, 'acier', 10, 'Ecrou_loquet')
    vis(fp(3, 0, 11), FN, 1.6); vis(fp(3, -18, 11), FN, 1.6)
    # bouche : diaphragme de voix à lames, derrière elles une lueur de braise
    boite('Fond_bouche', (0,0,0), (46, 21, 2), 'braise', .2, FF@Matrix.Translation((0, -35, 6)))
    plaque('Cadre_bouche', [rectangle(58, 32, 9), rectangle(46, 22, 4)], 9, FF@Matrix.Translation((0, -35, 10)), 'laiton', 1.8)
    for x in (-25.5, -12, 12, 25.5):
        for y in (-21.5, -48.5): vis(fp(x, y, 14.6), FN, 1.2)
    LAMES = []
    for i, y in enumerate((-27.5, -32.5, -37.5, -42.5)):
        v = pivot(f'lame_bouche_{i}', fp(0, y, 13), TETE, FN, X); LAMES.append(v)
        with pris(v):
            boite('Lame', (0,0,0), (46, 5.3, 1.2), 'acier', .45, FF@Matrix.Translation((0, y, 13))@Matrix.Rotation(.12, 4, 'X'))
            rond(fp(-24, y, 13), fp(24, y, 13), .8, 'acier_poli', 6, 'Axe_lame')
    ancre('interaction', fp(0, -35, 34), tuple(FN), parent=TETE, action='parler à la tête')
    lampe(fp(0, -35, 20), 20, (1., .3, .08), 3, parent=TETE, groupe='signal')
    # casquette de tôle au-dessus du visage, de travers : la suie coule dessous
    with use_(suie=1.0):
        arc = [fp(68*math.cos(a), 68*math.sin(a), 1) for a in np.linspace(math.radians(38), math.radians(142), 16)]
        balayage('Casquette', arc, [(-1.6, 0), (1.6, 0), (1.6, 16), (-1.6, 14)], 'fer_noir', FN)
        rivets([fp(69.2*math.cos(a), 69.2*math.sin(a), 6) for a in np.linspace(math.radians(42), math.radians(138), 11)], [(fp(math.cos(a), math.sin(a), 0)-fp(0,0,0)).normalized() for a in np.linspace(math.radians(42), math.radians(138), 11)], 1.5, 'laiton_mat')
    # matricule rivé au menton
    boite('Bloc_matricule', (0,0,0), (46, 14, 7), 'fonte', 1.4, FF@Matrix.Translation((0, -57, 4.6)))
    plaque_id(fp(0, -57, 8.2), tuple(FN), [('LA LONGUE', 6.0), ('MINE-01  FONDERIE', 2.8)], 44, 13, haut=tuple(FU))

# deux lanternes de proue à volets, sur la traverse avant
for s in (1, -1):
    c = vec(s*56, -347, 106)
    boite('Socle_lanterne', (c.x, c.y, 106), (18, 14, 4), 'fonte', 1)
    disque((c.x, c.y, 108), Z, 9, 3, 'laiton_mat', 14, 'Base_lanterne')
    for k in range(4): a = math.pi/4+k*math.pi/2; rond((c.x+8*math.cos(a), c.y+8*math.sin(a), 110), (c.x+8*math.cos(a), c.y+8*math.sin(a), 126), .9, 'laiton', 6, 'Montant_lant')
    tour('Verre_lant', [(6.6,110), (6.6,126)], Matrix.Translation((c.x, c.y, 0)), 'verre_ambre', 12)
    tour('Meche_lant', [(0,110.5), (1.8,115), (1.4,121), (0,123)], Matrix.Translation((c.x, c.y, 0)), 'lampe', 8)
    tour('Toit_lant', arrondir([(0,126), (10,126), (10,128), (5,133), (2.6,134), (2.6,137), (0,137)], .6), Matrix.Translation((c.x, c.y, 0)), 'laiton', 14)
    lampe((c.x, c.y-10, 118), 50, (1., .66, .3), 7, d=(0, -1, -.15), angle=120)

# ================= TRINGLE DE NERF (came de tête -> queue) et sablières
NER = pivot('tringle_nerf', (-97, 0, 108))
with pris(NER):
    rond((-97, -318, 108), (-97, 345, 108), 1.5, 'acier_poli', 10, 'Tringle_nerf')
    for y in (-160, 70, 230): disque((-97, y-4, 108), Y, 3.4, 8, 'laiton', 10, 'Cardan'); disque((-97, y-.8, 108), X, 1.3, 1.6, 'acier', 8, 'Axe_cardan')
    for y in (-300, 334): disque((-100, y, 108), X, 4, 6, 'laiton', 12, 'Renvoi_tringle'); rond((-97, y, 108), (-97, y, 96), 1.2, 'acier', 8, 'Manette_nerf')
for y in (-240, -90, 30, 190, 300):
    boite('Guide_tringle', (-84, y, 101), (32, 6, 5), 'fer_noir', .8); tour('Oeillet', [(2.2,-3.6), (3.8,-3.6), (3.8,3.6), (2.2,3.6)], repere((-97, y, 108), Y), 'bronze', 12); boite('Col_oeillet', (-97, y, 103.6), (4, 5, 6), 'fer_noir', .6); vis((-70, y, 104), Z, 1.3)
rond((-97, 345, 108), (-20, 362, 92), 1.1, 'acier', 8, 'Renvoi_queue')
CAM = pivot('came_de_tete', (-99, -318, 108))
with pris(CAM):
    plaque('Came', [[(r*math.cos(a), r*math.sin(a)) for a, r in ((TAU*i/36, 9+7*max(0, math.cos(TAU*i/36))**2) for i in range(36))]], 4, base3((-101, -318, 108), Y, X), 'laiton', .7)
    disque((-105, -318, 108), X, 3.4, 8, 'acier', 10, 'Axe_came')
rond((-105, -318, 108), (-76, -318, 100), 3, 'fer_noir', 8, 'Potence_came')
boite('Appui_came', (-76, -318, 100), (26, 9, 9), 'fonte', 1.2)
# sablière : laitier broyé devant la roue avant
with use_(suie=.6, huile=.1):
    for s in (1, -1):
        boite('Sabliere', (s*58, -308, 100), (26, 24, 20), 'fonte', 2); tour('Bouchon_sable', arrondir([(0,110), (6,110), (6,114), (0,114)], .6), Matrix.Translation((s*58, -308, 0)), 'laiton', 12)
        tuyau('Sablage', [(s*60, -314, 92), (s*72, -328, 62), (s*76, -312, 8)], 2.2, 'cuivre', n=8)

# ================= GRIFFE DE RECUL (bec sous la queue)
GR = pivot('griffe_recul', (0, 196, 40))
with pris(GR), use_(huile=.6):
    plaque('Griffe', [[(196-5, 46), (196+8, 45), (196+28, 24), (196+34, 12), (196+38, 2), (196+28, 6), (196+22, 18), (196-4, 34)]], 6, base3((0,0,0), Y, X), 'acier', 1.2)
    disque((-6, 196, 40), X, 5, 12, 'fonte', 12, 'Moyeu_griffe')
rond((-24, 196, 40), (24, 196, 40), 3, 'acier_poli', 10, 'Axe_griffe')
for s in (1, -1): boite('Chape_griffe', (s*20, 196, 52), (6, 14, 36), 'fonte', 1.4); boite('Attache_chape', (s*42, 196, 68), (48, 12, 6), 'fer_noir', 1)
ressort((0, 204, 40), (0, 186, 76), 4.4, .9, 6)
boite('Ancre_ressort', (0, 184, 80), (10, 8, 8), 'fer_noir', 1); rond((-44, 184, 84), (44, 184, 84), 2.4, 'fer_noir', 8, 'Barre_ressort')
for s in (1,-1): boite('Pont_ressort', (s*44, 184, 80), (8, 10, 12), 'fer_noir', 1)

# dos de soute : contreventement, tôle rapportée, feu de queue, pelle du chauffeur
def dos_(x, z, e=0.): return vec(x, 306+20*(z-112)/112+3+e, z)
with pris(CAI):
    nd = vec(0, 1, -.18).normalized()
    with use_(suie=.6):
        for s in (1, -1):
            a_, b_ = dos_(s*58, 118, 1), dos_(-s*88, 214, 1+(s > 0)*1.6)
            balayage('Croisillon', [a_, b_], [(-3.6,-1.2), (3.6,-1.2), (3.6,1.2), (-3.6,1.2)], 'fer_noir', nd)
            clous(a_.lerp(b_, .06)+nd*1.6, a_.lerp(b_, .94)+nd*1.6, nd, 12, 1.5, 'bronze')
        P_ = [(18, 130), (50, 134), (47, 160), (16, 156)]
        V_ = [dos_(x, z, .2) for x, z in P_]+[dos_(x, z, 1.8) for x, z in P_]
        maillage('Rustine', V_, [(3,2,1,0), (4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], 'cuivre')
        rivets([dos_(x+(33-x)*.14, z+(145-z)*.16, 1.8) for x, z in P_+[(34, 132), (31, 158)]], [nd]*6, 1.5, 'acier')
    # feu de queue rouge
    p_ = dos_(-64, 204, 6)
    boite('Bras_feu', tuple(dos_(-64, 204, 1.5)), (8, 9, 6), 'fer_noir', 1)
    tour('Feu_queue', [(0,-10), (6,-10), (6,-7), (4.6,-6), (4.6,4), (7,5), (2,10), (0,10)], Matrix.Translation(p_), 'fer_noir', 10)
    disque(p_+Y*3.6-Z, Y, 3.6, 2.6, 'braise', 12, 'Verre_feu'); tour('Cercle_feu', [(3.6,0), (5,.4), (5,2), (3.6,2.4)], repere(p_+Y*4-Z, Y), 'laiton', 12)
    lampe(tuple(p_+Y*9), 14, (1., .15, .05), 3, parent=CAI, groupe='signal')
    # pelle pendue à deux crochets
    a_, b_ = dos_(-42, 206, 4.5), dos_(-14, 142, 4.5)
    rond(a_, b_, 1.7, 'acier', 8, 'Manche_pelle'); tour('Poignee_pelle', [(2.6,-1.6), (4.6,-1.2), (4.6,1.2), (2.6,1.6), (2.6,-1.6)], repere(a_+(a_-b_).normalized()*4, Y), 'acier', 10)
    u_ = (b_-a_).normalized(); w_ = nd.cross(u_).normalized()
    plaque('Fer_pelle', [[(0,-4), (6,-10), (24,-12), (24,12), (6,10), (0,4)]], 1.6, base3(b_-u_*1, u_, nd), 'acier', .4)
    for t_ in (.12, .78):
        q_ = a_.lerp(b_, t_); rond(vec(q_.x, dos_(q_.x, q_.z, -2).y, q_.z-2), q_+Y*1.6-Z*2, 1.2, 'fer_noir', 6, 'Crochet_pelle')

# plaques diverses (fabricant, propriété, matricule de soute)
with pris(CAI):
    plaque_id((87.1, 270, 176), (1, 0, -0.339), [('PROPRIÉTÉ DE LA FONDERIE', 4.4), ('SOUTE 1 000 KG', 3.6), ('NE CHARGE PAS, NE MONTE PAS', 2.6)], 70, 22)
    plaque_id((-87.1, 270, 176), (-1, 0, -0.339), [('MINE-01', 10)], 52, 18)
    plaque_id(BP(140, 8, 64.1), (BP(140, 8, 64.1)-BP(140)).to_tuple(), [('ÉPROUVÉE 25 BAR', 3.6), ('16 BAR EN SERVICE', 3.0)], 40, 14)
plaque_id((0, -351.1, 90), (0, -1, 0), [('MINE 01', 7.5)], 40, 14)
ancre('main', (-98, 180, 150), (-1, 0, 0), cote='gauche')
ancre('prise_vapeur', (-92, -96, 214), (0, 0, 1), parent=CAI)
ancre('poste', (-150, -40, 0), (1, 0, 0), metier='graisseur de paliers')
ancre('poste', (150, 90, 0), (-1, 0, 0), metier='chauffeur du foyer')
vapeur((40, 20, 70), (0, 0, -1), .2, .3, .4, rythme=0)

# ================= CYCLES
def secousse(t, k): return math.sin(TAU*k*t)
def poser_train(t):
    """engrenages, bielles et roues : un cycle = 9 tours de vilebrequin, 4 tours de pignon de voie, 2 tours de roue porteuse (452 cm)"""
    th_d = -360*9*t
    tourner(MOT, x=th_d)
    for a in AXES: tourner(a, x=360*4*t)
    for a in ROUES: tourner(a, x=360*2*t)
    tourner(CTR, x=360*4*t); tourner(FOLLE, x=-360*6*t); tourner(VSF, x=360*9*t)
    for kind, s, p, C0, P0 in EMB:
        th = TH0[s]+math.radians(th_d)
        if kind == 'tiroir':
            e = th+math.radians(95); e0 = TH0[s]+math.radians(95); d = 7*(math.cos(e-AL)-math.cos(e0-AL)); placer(p, 0, U.y*d, U.z*d)
            continue
        C = cross(th)+X*s*XB; d = C-C0
        if kind == 'crosse': placer(p, 0, d.y, d.z)
        else:
            P = pin(th)+X*s*XB; a0 = math.atan2(P0.z-C0.z, P0.y-C0.y); a1 = math.atan2(P.z-C.z, P.y-C.y)
            placer(p, 0, d.y, d.z, rx=math.degrees(a1-a0))
def reset_volets(g=0., d=0.):
    for nom_, v, r_ in EYES:
        k = max(-.12, min(1., (g if nom_ == 'gauche' else d)/50.)); placer(v, 0, -FU.y*r_*k, -FU.z*r_*k)
def bouche(a):
    for i, v in enumerate(LAMES): tourner(v, x=a*(1 if i % 2 == 0 else .7))
def marche(t):
    poser_train(t)
    cadence = secousse(t, 9); lent = secousse(t, 2)
    placer(CAI, 0, 0, 1.1*abs(secousse(t, 4.5))+.3*cadence, rx=.35*lent, ry=.4*secousse(t, 1))
    tourner(TETE, x=.9*secousse(t, 4.5)-.4)
    tourner(CLO, x=13*secousse(t, 2)); tourner(VIS, z=360*t)
    placer(NER, 0, 1.6*max(0, secousse(t, 4))**3, .5*secousse(t, 9))
    tourner(CAM, x=360*2*t)
    tourner(GR, x=-9*max(0, secousse(t, 9))**6)
    tourner(LEV, x=1.2*secousse(t, 4.5))
    reset_volets(-8+2*lent, -5-2*lent); bouche(-10-8*cadence); tourner(LOQ, z=4*lent)
def repos(t):
    poser_train(0)
    s = math.sin(TAU*t); s2 = math.sin(TAU*2*t)
    placer(CAI, 0, 0, .9*s, rx=.3*s2*.5)
    tourner(TETE, x=-.6+1.1*max(0, math.sin(TAU*t))**2)
    clin = lambda c, w: max(0., 1-abs((t-c)/w))
    reset_volets(-6+52*clin(.42, .05)+3*s, -4+48*clin(.45, .05)+40*clin(.82, .06)+2*s2)
    bouche(-4-3*s); tourner(LOQ, z=5*math.sin(TAU*t+.7)); tourner(CLO, x=1.6*s2); tourner(GR, x=0); tourner(LEV, x=0)
    tourner(CAM, x=6*s); placer(NER, 0, .8*max(0, math.sin(TAU*3*t))**4); tourner(VIS, z=10*s)
def parle(t):
    poser_train(0)
    syl = max(0., math.sin(TAU*5*t))*(1 if t < .82 else 0)
    placer(CAI, 0, 0, .8*syl, rx=.5*math.sin(TAU*t))
    tourner(TETE, x=1.8*math.sin(TAU*2*t)-.8*syl)
    bouche(-66*syl)
    reset_volets(-20+8*math.sin(TAU*3*t)+40*max(0, 1-abs((t-.9)/.06)), -14+30*max(0, math.sin(TAU*2*t+1.2)))
    tourner(LOQ, z=28*math.sin(TAU*t)); tourner(CLO, x=20*math.sin(TAU*2*t)*min(1, t*4)*min(1, (1-t)*4)); tourner(GR, x=0)
    tourner(CAM, x=18*math.sin(TAU*5*t)*(1 if t < .82 else 0)); placer(NER, 0, 1.6*syl); tourner(VIS, z=0); tourner(LEV, x=0)
cycle('repos', 5, repos)
cycle('marche', 2.25, marche, avance=4.524)
cycle('parle', 3, parle)

exporter(dict(titre='La Longue, motrice du convoi minier', resume='Tête d’un convoi à crémaillère : chaudière penchée, pignons qui mordent la voie, visage de fonte et soute à houille.', fiche='docs/bestiaire/rouleurs/convoi-minier.md'), taille=(240, 760, 320), tolerer=('Graduation',))   # graduations peintes sur l'émail du cadran arrière
