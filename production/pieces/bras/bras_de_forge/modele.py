"""Bras de forge n° 58, tenant de série V (BES-BRAS-FORGE).
Parti de forme : une mante de fer pendue à une potence rivetée. Épaule sous la poutre, coude haut lancé vers l'avant, avant-bras
qui revient, tenailles noires tendues vers l'enclume. Le bras a perdu son frappeur, le n° 57, parti à la refonte : la forge a boulonné
la masse du mort sur son propre poignet. Il tient et il frappe, seul.
Énergie : Veine 10 bar -> détendeur -> cylindre vapeur 253 mm -> piston d'huile 80 mm -> distributeur de tourelle -> vérins et moteurs à huile.
Chaleur perdue : retour des condensats, purge, cheminée de la boîte d'esprit. Entretien : graisseur, échelons au dos du poteau, clé carrée cachée.
Montage : tenailles horizontales à 0,89 m (enclume à 0,84 m), donc épaule à 2,85 m. Le poteau occupe les 60° que l'azimut de ±150° n'atteint jamais."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('bras_de_forge', 'creature', tol=.055)
rad, deg = math.radians, math.degrees
ZS, L1, L2 = 285., 160., 140.                       # épaule, bras, avant-bras (fiche 4)
AZR = 42.; RP = 115.; ZP = 89.                      # azimut du réchaud ; poignet en prise : rayon, hauteur
def cin(r, z):
    """angles absolus du bras et de l'avant-bras pour un poignet au rayon r, à la hauteur z ; coude haut"""
    x, y = r, z-ZS; d = min(math.hypot(x, y), L1+L2-.1); a1 = math.atan2(y, x)+math.acos((L1*L1+d*d-L2*L2)/(2*L1*d)); return a1, math.atan2(y-L1*math.sin(a1), x-L1*math.cos(a1))
class Rep:
    """repère d'un membre dans son plan : u le long, w au-dessus, x en travers (x du monde)"""
    def __init__(s, o, a): s.o = V3(o); s.a = a; s.U = V3((0, -math.cos(a), math.sin(a))); s.W = V3((0, math.sin(a), math.cos(a)))
    def p(s, u, w, x=0.): return s.o+s.U*u+s.W*w+UX*x
    def m(s, u=0., w=0., x=0.): return base3(s.p(u, w, x), s.U, -UX)
    def pol(s, r, a, x=0.): return s.p(r*math.cos(rad(a)), r*math.sin(rad(a)), x)
arc = lambda x, y, r, a0, a1, n=7: [(x+r*math.cos(rad(a)), y+r*math.sin(rad(a))) for a in np.linspace(a0, a1, n)]
N0 = dict(r=92., z=122., tilt=-12., masse=14.)      # pose de repos
a1, a2 = cin(N0['r'], N0['z']); a4 = rad(N0['tilt'])
S = V3((0, 0, ZS)); F0 = Rep(S, 0); F1 = Rep(S, a1); E = F1.p(L1, 0); F2 = Rep(E, a2); W = F2.p(L2, 0); F3 = Rep(W, a4); H = F3.p(26, 17); F4 = Rep(H, a4+rad(N0['masse']))
_n = [0]
def compte(nom):
    if not os.environ.get('COMPTE'): return
    dg = bpy.context.evaluated_depsgraph_get(); t = 0
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT'): me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); t += sum(len(p.vertices)-2 for p in me.polygons); bpy.data.meshes.remove(me)
    print(f'{nom:28s} {t-_n[0]:7d}  total {t}'); _n[0] = t
def detail():
    if not os.environ.get('COMPTE'): return
    dg = bpy.context.evaluated_depsgraph_get(); d = {}
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT'): me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); q = d.setdefault(o.name.split('.')[0], [0, 0]); q[0] += 1; q[1] += sum(len(p.vertices)-2 for p in me.polygons); bpy.data.meshes.remove(me)
    L = sorted(d.items(), key=lambda q: -q[1][1])[:90]
    for i in range(0, len(L), 5): print('   '.join(f'{n[:20]} {a}x={b}' for n, (a, b) in L[i:i+5]))

# ---------------- petits assemblages propres à la pièce
def boulon(p, n, r=1.1, mat='acier'): vis(p, n, r, mat, rondelle=False)
def articulation(p, r, L, mat='fer_noir', n=5, gr=True):
    """axe de travers complet : manchon, bagues de bronze, plaques d'arrêt boulonnées, graisseur"""
    p = V3(p); h = L/2; tour('Manchon', [(r*.7,-h), (r*.78,-h+.4), (r*.78,h-.4), (r*.7,h)], repere(p, UX), mat, 20)
    for s in (1, -1):
        F = repere(p+UX*s*h, UX*s); tour('Bague', arrondir([(r*1.02,-1.6), (r*1.02,.1), (r*.86,.6), (r*.66,.6)], .15), F, 'bronze', 24); tour('Axe', arrondir([(r*.7,.2), (r*.7,1.2), (r*.5,1.5), (0,1.5)], .12), F, 'acier', 20)
        for i in range(n): a = i*2*np.pi/n+.4; boulon(F@V3((r*.52*math.cos(a), r*.52*math.sin(a), 1.45)), UX*s, max(.45, r*.075))
    if gr: graisseur(p+UX*(h-1.6)+UZ*r*.96, UZ, .8)
def presse(p, q, D, tige, fut, piv, mat='fer_noir', cote=1, tuyere=True):
    """vérin entre p et q avec un fût de longueur fixe, tube d'huile rigide au flanc, raccords des deux bouts"""
    p, q = V3(p), V3(q); L = (q-p).length; r = D/2; b0 = r*.9; av = set(bpy.data.objects); verin(p, q, D, tige, 1-(fut-b0)/(L-b0-r*1.1), mat, False, piv)
    e = [o for o in bpy.data.objects if o not in av and o.name.startswith('Visee')][0]
    if not tuyere: return e
    d = (q-p).normalized(); lat = UX*cote
    with pris(e):
        a = p+d*(b0+r*.25)+lat*r*1.05; b = p+d*(fut-r*.35)+lat*r*1.1
        for c in (a, b): tour('Raccord', [(.95,-.6), (.95,.9), (.7,1.1), (0,1.1)], repere(c, lat), 'laiton', 6)
        tuyau('Tube_huile', coudes([b+lat*.6, b+lat*2, a+lat*2+d*2.4, a+lat*2-d*(r*.9), p+lat*2.2], 1.4), .5, 'cuivre', lisse=False, n=6)
        for z in (.35, .7): tour('Collier_fut', [(r*1.0,-.7), (r*1.12,-.7), (r*1.12,.7), (r*1.0,.7)], repere(p+d*(b0+(fut-b0)*z), d), 'laiton', 18)
    return e
def cornieres(F, pts, x, ep=.9, l=3.2, pas=6.5, mat='fer_noir', riv=True, sens=1):
    """cornière rivetée sur le bord d'une joue : aile à plat contre la joue, talon vers l'extérieur"""
    s = 1 if x > 0 else -1; P = lissage([F.p(u, w, x) for u, w in pts], len(pts)*2); t = (P[-1]-P[0]).normalized(); c = t.cross(F.W).normalized(); k = 1 if c.x*s > 0 else -1; j = 1 if c.cross(t).dot(F.W) > 0 else -1; g = -sens*j
    sec = [(0,-ep*g*.4), (l*k,-ep*g*.4), (l*k,ep*g*.6), (ep*k,ep*g*.6), (ep*k,l*g), (0,l*g)]; balayage('Corniere', P, sec if k*g < 0 else sec[::-1], mat, haut=F.W)
    if riv: d = [0]+list(np.cumsum([(b-a).length for a, b in zip(P, P[1:])])); n = int(d[-1]/pas); Q = [V3([np.interp((i+.5)*d[-1]/n, d, [p[k_] for p in P]) for k_ in range(3)])+UX*s*ep*.95-F.W*sens*l*.62 for i in range(n)]; rivets(Q, [UX*s]*n, .85, 'acier', .55)

# ================ 1. potence, socle, Veine
YC = 121.; XC = 17.; YCa, YCb = YC-17, YC+17
with_ = None
plaque('Semelle', [rectangle(74, 72, 5)], 5, Matrix.Translation((0, YC, 2.5)), 'fonte', .5)
for sx in (1, -1):
    for sy in (1, -1):
        x, y = sx*XC, YC+sy*17; c = 7.; L = [(0,0), (-sx*c,0), (-sx*c,-sy*1.1), (-sx*1.1,-sy*1.1), (-sx*1.1,-sy*c), (0,-sy*c)]
        if sx*sy < 0: L = L[::-1]
        V = [(x+a, y+b, z) for z in (4.8, 378) for a, b in L]; maillage('Montant', V, [[5,4,3,2,1,0], [6,7,8,9,10,11]]+[[i, (i+1) % 6, 6+(i+1) % 6, 6+i] for i in range(6)], 'fer_noir', lisse=30.)
        boulon((sx*31, YC+sy*30, 5), UZ, 2.7); plaque('Gousset_pied', [[(0,0), (15,0), (15,3), (2,26), (0,26)]], 1.4, base3((sx*XC, YC+sy*13, 4.8), UX*sx, UY*-sx), 'fer_noir', .2)
    # treillis : lattes croisées, chaque croisement est rivé
    zz = np.linspace(34, 336, 11); P = []
    for i, (za, zb) in enumerate(zip(zz, zz[1:])):
        s = 1 if i % 2 else -1; a, b = V3((sx*XC, YC-s*13.5, za)), V3((sx*XC, YC+s*13.5, zb)); boite('Latte', (0,0,0), ((b-a).length+5, 4.2, .9), 'fer_noir', .12, base3(a.lerp(b, .5)+UX*sx*.45, b-a, UX*sx)); P += [a+UX*sx*.9, b+UX*sx*.9-UZ*0]
    rivets(P, [UX*sx]*len(P), .95, 'acier', .55)
for z in (62, 334): boite('Barrette', (0, YCa-.4, z), (36, 1.0, 13), 'fer_noir', .15); rivets([(x, YCa-.9, z+dz) for x in (-14.5, 14.5) for dz in (-4, 4)], [-UY]*4, .95, 'acier', .55)
# échelons du graisseur, au dos : usés au milieu
for i, z in enumerate(range(38, 340, 30)): tuyau('Echelon', coudes([(-12, YCb-1, z), (-12, YCb+13, z), (12, YCb+13, z-(1.6 if i == 4 else 0)), (12, YCb-1, z)], 2.5), .95, 'acier' if i % 4 else 'fer_noir', lisse=False, n=6)
# poutre double, consoles, traverses
YA, YB = -56., 142.
for sx in (1, -1):
    x = sx*15; sec = [(-5.5,-18), (5.5,-18), (5.5,-16.2), (.8,-16), (.8,16), (5.5,16.2), (5.5,18), (-5.5,18), (-5.5,16.2), (-.8,16), (-.8,-16), (-5.5,-16.2)]
    balayage('Poutre', [(x, YB, 360), (x, YA, 360)], sec[::-1], 'fer_noir')
    for y in (-48, 60, 84): boite('Raidisseur', (x+sx*2.9, y, 360), (4.2, 1.2, 32.4), 'fer_noir', .15)
    for z in (352, 368): rivets_ligne((sx*15.8, 54, z), (sx*15.8, -44, z), UX*sx, 9.5, .95, 'acier')
    plaque('Console', [[(0,-52), (6,-52), (37,-7), (40,0), (0,0)], [(5,-34), (22,-9), (5,-9)]], 1.6, base3((sx*(XC-1.9), YCa+.4, 342.2), -UY, -UX), 'fer_noir', .2)
boite('About', (0, YA-.3, 360), (43, 1.6, 38), 'fonte', .4); rivets([(sx*19, YA-1.1, 360+dz) for sx in (1,-1) for dz in (-15,-5,5,15)], [-UY]*8, 1.1, 'acier')
for y in (-38, 38): boite('Sellette', (0, y, 382), (92, 9, 8), 'fer_noir', .4)
# platine de voûte : 900 x 900 x 80, huit boulons de 36
plaque('Platine', [rectangle(90, 90, 7), cercle(0, 0, 7)], 8, Matrix.Translation((0, 0, 338)), 'fonte', .7)
for sx in (1, -1):
    for sy in (1, -1):
        barre('Tirant', (sx*39, sy*38, 333.6), (sx*39, sy*38, 391), 1.8, 'acier', n=10); boulon((sx*39, sy*38, 386), UZ, 2.7, 'fer_noir'); boulon((sx*39, sy*38, 334), -UZ, 2.7, 'fer_noir'); boulon((sx*15, sy*41, 334), -UZ, 2.7, 'laiton' if sx*sy > 0 and sx > 0 else 'fer_noir')
rivets_ligne((-36, -45, 338), (36, -45, 338), -UY, 12, .9, 'fer_noir')
tour('Chemin_roulement', arrondir([(37,334.4), (37,328), (30,327.2), (30,334.4)], .5), Matrix.Identity(4), 'acier', 40)
# multiplicateur 10:1 couché sur la poutre
ZM = 396.; FM = repere((0, 112, ZM), -UY)
tour('Cylindre_vapeur', arrondir([(0,-2), (13,-2), (16.6,0), (16.6,3.4), (14.6,3.6), (14.6,44.4), (16.6,44.6), (16.6,48), (13,50), (4.5,50.5), (4.2,55), (0,55)], .5), FM, 'fonte', 34)
tour('Enveloppe', [(14.7,5), (15.3,5), (15.3,43), (14.7,43)], FM, 'laiton', 34)
for z in (11, 24, 37): tour('Cerclage', [(15.2,z-1), (15.7,z-1), (15.7,z+1), (15.2,z+1)], FM, 'fer_noir', 34); boite('Fermoir', (0,0,0), (2.4, 2, 2.6), 'laiton', .3, FM@Matrix.Rotation(2.6, 4, 'Z')@Matrix.Translation((16.2, 0, z)))
for k, z in ((-1, -.2), (1, 48.2)): couronne_vis(FM@Matrix.Translation((0,0,z)) if k > 0 else FM@Matrix.Translation((0,0,z))@Matrix.Rotation(math.pi, 4, 'X'), 14.9, 9, .95, 0, 'acier')
for y in (74, 104): boite('Berceau_cylindre', (0, y, 381), (40, 7, 6), 'fonte', .5)
FH = repere((0, 12, ZM), UY)
tour('Cylindre_huile', arrondir([(0,0), (6.4,0), (6.4,3), (5.6,3.2), (5.6,24), (7.2,24.2), (7.2,28), (3.2,28.6), (3.2,30.5), (2.4,30.8)], .3), FH, 'laiton', 22); boite('Patte_huile', (0, 19, 384), (34, 8, 12.4), 'fonte', .5); boite('Patte_huile_b', (0, 37, 387.6), (12, 5, 6), 'fonte', .4)
tg = barre('Tige_multiplicateur', (0, 20, ZM), (0, 80, ZM), 2.2, 'acier_poli', n=16); piston(tg, 7, .9)
cx = boite('Crosse', (0,0,0), (13, 9, 5), 'acier', .6); cx.matrix_world = repere((0, 50, ZM), UY); piston(cx, 7, .9)
for s in (1, -1): barre('Glissiere', (s*4.8, 39, ZM), (s*4.8, 62, ZM), 1.0, 'acier_poli', n=8)
boite('Tiroir', (19, 89, ZM), (9, 30, 12), 'fonte', .7); [boulon((23.5, y, ZM+dz), UX, .8) for y in (77, 89, 101) for dz in (-4, 4)]
tt = barre('Tige_tiroir', (19, 78, ZM), (19, 50, ZM), .8, 'acier_poli', n=8); piston(tt, 4, .9, .25); boite('Bras_tiroir', (12.5, 52, ZM), (16, 2, 2.4), 'acier', .3) and None
tour('Soupape', arrondir([(2.2,0), (2.2,4), (3,4.4), (3,6), (1.6,6.6), (1.6,11), (2.3,11.4), (2.3,13), (0,13.4)], .2), repere((0, 100, ZM+15), UZ), 'laiton', 12); barre('Levier_soupape', (0, 103, ZM+24), (0, 80, ZM+24.8), .6, 'fer_noir', n=6); tour('Masselotte', arrondir([(0,-2.4), (2.4,-2.4), (2.4,2.4), (0,2.4)], .3), repere((0, 82, ZM+22), UZ), 'fonte', 12)
cadran(repere((-8, 57, ZM+13), (-.5, -1, .1)), 6, 12, 9, 7.6, 20, animer=(.05, 1.8)); tuyau('Siphon_mano', [(-5, 64, ZM+12), (-6, 60, ZM+7), (-7, 58.5, ZM+12)], .7, 'cuivre', n=6)
compte('potence')
# Veine : descente calorifugée, vanne d'isolement à hauteur de main, détendeur, manomètre
XV = 29.
conduite([(XV, 108, 0), (XV, 108, ZM), (24, 97, ZM)], 2.6, 'cuivre', coude=7, ecrous=False); bride((XV, 108, 64), UZ, 3, 'fonte', 6); bride((XV, 108, 212), UZ, 3, 'fonte', 6)
tour('Calorifuge', arrondir([(2.6,0), (4.5,.8), (4.5,96), (2.6,97)], .4), Matrix.Translation((XV, 108, 236)), 'toile', 14)
for z in (242, 262, 286, 308, 326): tour('Feuillard', [(4.4,-.6), (4.75,-.6), (4.75,.6), (4.4,.6)], Matrix.Translation((XV, 108, z)), 'laiton_mat', 14)
robinet((XV, 108, 122), UZ, -UY, 3.4); tour('Rosette', [(3.2,-9), (4.6,-9), (4.6,-7), (3.2,-7)], Matrix.Translation((XV, 108, 122)), 'laiton', 14)
tour('Detendeur', arrondir([(2.6,-8), (4.4,-7.4), (4.4,-5), (7.4,-3), (7.4,3), (4.4,5), (4.4,7.4), (2.6,8)], .5), Matrix.Translation((XV, 108, 172)), 'laiton', 20); tour('Chapeau_detendeur', arrondir([(4.6,5), (4.6,9), (3,10), (1,10.6), (1,14), (0,14)], .4), repere((XV, 108, 172), UX), 'laiton', 16)
conduite([(-30, 104, ZM-6), (-30, 104, 60), (-30, 104, 0)], 3.1, 'fer_noir', ecrous=False); conduite([(-13, 104, ZM-6), (-30, 104, ZM-6)], 3.1, 'fer_noir', ecrous=False); tour('Coude_retour', arrondir([(0,-4), (4,-4), (4,4), (0,4)], 1), repere((-30, 104, ZM-6), UZ), 'fonte', 14)
for z in (40, 190, 320):
    for x, r in ((XV, 3.2), (-30, 3.7)): boite('Etrier', ((x+(XC if x > 0 else -XC))/2, 106, z), (abs(x)-XC+3, 3, 4), 'fer_noir', .3); tour('Collet', [(r-.4,-2), (r+.6,-2), (r+.6,2), (r-.4,2)], Matrix.Translation((x, 108 if x > 0 else 104, z)), 'fer_noir', 14)
bride((-30, 104, 96), UZ, 3.4, 'fonte', 6); conduite([(-30, 104, 74), (-30, 92, 74), (-30, 92, 58)], 1.1, 'cuivre', coude=3); robinet((-30, 96.5, 74), -UY, UZ, 1.2); vapeur((-30, 92, 56), (0, -.2, -1), .5, .06, 1.2, rythme=.3)
# tableau : compteur de platine, tension, matricule
boite('Tableau', (0, YCa-1.8, 172), (40, 2.6, 46), 'peinture_noire', .5); [boulon((x, YCa-3.1, 172+dz), -UY, .8, 'laiton') for x in (-17.5, 17.5) for dz in (-20.5, 20.5)]
cadran(repere((-9, YCa-3, 183), -UY), 7, 16, 10.5, 9.2, 20, animer=(.04, 2.3)); cadran(repere((9.5, YCa-3, 184), -UY), 5.4, 150, 120, 108, 15)
boite('Compteur', (0, YCa-5, 161), (22, 6, 9), 'laiton', .6); boite('Fenetre_compteur', (0, YCa-8, 162), (15, .5, 3.4), 'email_blanc', .1); texte('0 4 1 8 6 kg', base3((0, YCa-8.3, 162), UX, -UY), 2.1)
conduite([(XV, 105.5, 146), (XV, 99, 146), (-9, 99, 146), (-9, 101, 170)], .6, 'cuivre', coude=2, ecrous=False)
boite('Coffret_110V', (0, YCa-5, 128), (22, 9, 24), 'fonte', .8); boite('Porte_coffret', (0, YCa-9.7, 128), (18, .8, 20), 'laiton_mat', .3); [barre('Gond', (-8.6, YCa-10.2, z-2), (-8.6, YCa-10.2, z+2), .8, 'acier', n=6) for z in (121, 135)]; flexible([(0, YCa-5, 140), (0, YCa-6, 150), (-19, YCa-5, 160), (-21, YCa-4, 230), (-21, YCa-6, 318), (-23, 70, 342), (-24, 10, 346), (-25, 0, 343)], .8, 'toile', pas=9)
panneau('prop_colonie', (0, YCa-1.3, 226), -UY, 34); boite('Tole_panneau', (0, YCa-.6, 226), (36, 1.2, 19), 'tole', .1)
# longrines : elles fixent l'écart entre l'axe d'azimut et l'enclume
for sx in (1, -1): balayage('Longrine', [(sx*17, YC-34, 3), (sx*17, -222, 3)], [(-4,-3), (4,-3), (4,3), (3,3), (3,-1.8), (-3,-1.8), (-3,3), (-4,3)], 'fer_noir')
for y in (20, -80, -170): boite('Entretoise_sol', (0, y, 2.4), (30, 7, 1.6), 'fer_noir', .2); [boulon((sx*17, y, 1.2), UZ, 1.3) for sx in (1, -1)]
compte('veine et tableau')

# ================ 2. enclume, chabotte, réchaud, lingot
YE = -(RP+109.)
tour('Chabotte', arrondir([(29,0), (29,5), (26,6), (25,46), (27,46.5), (27,50), (0,50)], .6), Matrix.Translation((0, YE, 0)), 'fonte', 30)
for z in (16, 34): tour('Frette', [(24.6,-2.4), (26.8,-2.4), (26.6,2.4), (24.4,2.4)], Matrix.Translation((0, YE, z)), 'fer_noir', 30)
boite('Pied_enclume', (0, YE, 54), (40, 28, 9), 'fer_noir', 1.4); boite('Taille_enclume', (0, YE, 63), (24, 17, 14), 'fer_noir', 1.5)
V = [(x, y, z) for x, hy, z in ((-15,9,66), (13,9,66), (-34,13,76), (22,13,75)) for y in (-hy, hy)]; V = [(x, YE+y, z) for x, y, z in V]+[(x, YE+y, 83.2) for x in (-34, 22) for y in (-13, 13)]
maillage('Corps_enclume', V, [[0,1,3,2], [0,2,6,4], [1,5,7,3], [0,4,5,1], [2,3,7,6], [4,6,10,8], [5,9,11,7], [4,8,9,5], [6,7,11,10], [8,10,11,9]], 'fer_noir', lisse=30.)
boite('Table_enclume', (-6, YE, 82.6), (57, 27, 2.8), 'acier_poli', .35)
tour('Bigorne', [(8.4,0), (7.9,8), (6.4,18), (3.8,27), (1.6,31), (0,31.6)], base3((21, YE, 76), UZ, UX)@Matrix.Rotation(-.05, 4, 'Y'), 'acier', 16); boite('Trou_tranche', (-28, YE+4, 84), (3.4, 3.4, .1), 'trou', .01)
[boulon((sx*17, YE+sy*11, 58.4), UZ, 1.3) for sx in (1, -1) for sy in (1, -1)]; texte('58', base3((0, YE-14.1, 79), UX, -UY), 6, 'encre')
rg = np.random.default_rng(58); Q = []
for _ in range(46): a = rg.uniform(0, 6.28); q = rg.uniform(20.5, 26); c = V3((q*math.cos(a), YE+q*math.sin(a), 50.1+rg.uniform(0, .3))); t = rg.uniform(0, 6.28); s = rg.uniform(.6, 1.7); Q += [c+V3((s*math.cos(t+k), s*math.sin(t+k)*.7, .15*(k % 2))) for k in (0, 1.6, 3.1, 4.7)]
maillage('Battitures', Q, np.arange(len(Q)).reshape(-1, 4), 'fer_noir')
MR = Matrix.Rotation(rad(AZR), 4, 'Z'); YR = -(RP+118.); R_ = lambda x, y, z: MR@V3((x, y, z))
for a, b, l in ((-1, 0, 46), (1, 0, 46)): boite('Flanc_rechaud', (a*22, YR, 74), (2, 46, 20), 'fonte', .3, MR)
boite('Face_rechaud', (0, YR-23, 74), (46, 2, 20), 'fonte', .3, MR); boite('Seuil_rechaud', (0, YR+23, 71), (46, 2, 14), 'fonte', .3, MR); boite('Cendrier', (0, YR, 63), (44, 46, 3), 'fonte', .3, MR)
for x in (-18.6, 18.6): boite('Brique', (x, YR, 73.6), (5.4, 43, 19), 'refractaire', .5, MR)
boite('Brique', (0, YR-19.4, 73.6), (32, 5.4, 19), 'refractaire', .5, MR); boite('Brique', (0, YR+19.4, 70), (32, 5.4, 12.6), 'refractaire', .5, MR); boite('Lit_de_braise', (0, YR, 74), (33, 34, 13), 'braise', .5, MR)
ico = np.array([(0,0,1), (.89,0,.45), (.28,.85,.45), (-.72,.53,.45), (-.72,-.53,.45), (.28,-.85,.45), (.72,.53,-.3), (-.28,.85,-.3), (-.89,0,-.3), (-.28,-.85,-.3), (.72,-.53,-.3)]); fi = [(0,1,2), (0,2,3), (0,3,4), (0,4,5), (0,5,1), (1,6,2), (2,7,3), (3,8,4), (4,9,5), (5,10,1), (1,10,6), (2,6,7), (3,7,8), (4,8,9), (5,9,10)]
for m, k in (('braise', 15), ('charbon', 17), ('cendre', 6)):
    V, T = [], []
    for i in range(k): c = V3((rg.uniform(-14, 14), YR+rg.uniform(-15, 14), rg.uniform(79.5, 81.6))); s = rg.uniform(2.2, 3.6); A = Matrix.Rotation(rg.uniform(0, 6), 3, 'Z'); T += [[len(V)+j for j in f] for f in fi]; V += [MR@(c+A@V3(q*s*rg.uniform(.75, 1.15))) for q in ico]
    maillage('Coke', V, T, m, lisse=20.)
for sx in (1, -1):
    for sy in (1, -1): balayage('Pied_rechaud', [R_(sx*21, YR+sy*21, 63), R_(sx*25, YR+sy*24, 0)], [(-2,-2), (2,-2), (2,2), (-2,2)], 'fer_noir', haut=UX)
boite('Tablette', (0, YR, 22), (46, 44, 1.6), 'tole', .2, MR); V, T = [], []
for i in range(14): c = V3((rg.uniform(-15, 15), YR+rg.uniform(-15, 15), 25)); T += [[len(V)+j for j in f] for f in fi]; V += [MR@(c+V3(q*4.4*rg.uniform(.7, 1.2))) for q in ico]
maillage('Reserve_coke', V, T, 'charbon', lisse=20.)
[boulon(R_(sx*15, YR+24, 71), MR.to_3x3()@UY, .8) for sx in (-1, 0, 1)]
# soufflage : jet de vapeur pris sur la Veine, conduite couchée le long de la longrine
tu = R_(0, YR+22, 0); conduite([(XV, 105, 30), (XV, 60, 30), (XV, 60, 2.2), (XV, -70, 2.2), (tu.x, tu.y, 2.2), (tu.x, tu.y, 40)]+[R_(0, YR+4, 48), R_(0, YR+4, 62)], 1.5, 'cuivre', coude=5, ecrous=False); robinet((XV, 82, 30), UY, UZ, 1.7); tour('Prise_souffle', arrondir([(2.8,-4), (4,-3.6), (4,3.6), (2.8,4)], .3), Matrix.Translation((XV, 107, 30)), 'laiton', 12)
tour('Tuyere', arrondir([(1.6,0), (4,0), (6,12), (1.6,12)], .3), Matrix.Translation(R_(0, YR+4, 50)), 'fonte', 14)
lampe(R_(0, YR, 90), 170, (1, .36, .09), 6, groupe='forge', ombre=True); vapeur(R_(0, YR, 86), UZ, .8, .3, .7, 'chaleur'); vapeur(R_(4, YR, 86), UZ, .5, .02, 1.1, 'braises', rythme=.4)
LG = pivot('lingot', R_(0, -(RP+99), ZP))
with pris(LG):
    M_ = base3(R_(0, -(RP+99), ZP), MR.to_3x3()@UY*-1, UZ); boite('Lingot', (3, 0, 0), (36, 9.8, 9.8), 'braise', .9, M_); boite('Queue_lingot', (-16.5, 0, 0), (9, 9.4, 9.4), 'tole_rouillee', .7, M_); lampe(R_(0, -(RP+99), ZP+9), 120, (1, .33, .08), 5, groupe='forge')
compte('enclume et rechaud')

# ================ 3. azimut : couronne 112 x 14, tourelle, distributeur
A1 = pivot('A1_azimut', S); MC = Matrix.Translation((0, 0, 325))
with pris(A1):
    roue('Couronne', .8, 112, 5, MC, 'acier', trou=33, k=2); MD, ph = engrener(MC, .8, 112, 14, rad(-22)); tour('Plateau', arrondir([(0,321), (41,321), (41,317), (36,315), (0,315)], .6), Matrix.Identity(4), 'fonte', 40)
    tour('Virole', arrondir([(35,322), (35,328.5), (31,329), (31,322)], .3), Matrix.Identity(4), 'laiton', 40); couronne_vis(Matrix.Translation((0,0,317.6))@Matrix.Rotation(math.pi, 4, 'X'), 38.4, 12, 1.1, .2, 'acier')
    barre('Arbre_azimut', (0,0,320), (0,0,384), 5, 'acier', n=20); boite('Dent_reparee', (0,0,0), (3.2, 1.3, 5.3), 'cuivre', .15, MC@Matrix.Rotation(-math.pi/2+2*np.pi/112*3.0, 4, 'Z')@Matrix.Translation((44.9, 0, 0)))
    for s in (1, -1):
        x = s*14; plaque('Flasque', [[(-34,31), (-34,25), (-19,2)]+arc(0, 0, 17.5, 172, 330, 12)+[(24,11)]+arc(35, 22, 6.4, -60, 62, 5)+[(37,31)], cercle(0, 0, 7), [(-24,25), (-13,17), (-13,25)], [(-6,25), (-6,19.5), (8,19.5), (22,25)]], 2.5, F0.m(0, 0, x), 'fonte', .3)
        for u in (-28, -9, 8, 27): boite('Equerre', F0.p(u, 28.5, x+s*2.9), (4, 6, 5), 'fonte', .5); boulon(F0.p(u, 28.5, x+s*4.6), UX*s, .95)
        tour('Oreille', arrondir([(0,0), (3.2,0), (3.2,17), (4,17.2), (4,18.6), (0,18.6)], .3), repere(F0.p(35, 22, s*12.8), UX*s), 'acier', 16)
    articulation(S, 13, 32, 'acier', 6)
    # distributeur : cinq tiroirs, un par axe, commandés par la tringle d'ordres
    boite('Distributeur', (0, 27, 303), (22, 13, 17), 'laiton', .7); boite('Semelle_distributeur', (0, 27, 313), (25, 16, 4), 'fonte', .4)
    for i in range(5): x = -8+i*4; tour('Tiroir_axe', arrondir([(1.7,0), (1.7,2), (1.2,2.3), (1.2,5), (0,5.2)], .2), repere((x, 33.4, 299), UY), 'bronze', 8); piston(barre('Poussoir', (x, 34, 307.5), (x, 41, 307.5), .6, 'acier_poli', n=6), 1.6, .35+.13*i, i*.21)
    for s in (1, -1): flexible([(s*9, 24, 295.5), (s*10.5, 22, 283), (s*18, 14, 272), (s*19.5, 3, 279), (s*18.3, 0, 285)], 1.1, 'toile' if s > 0 else 'fer_noir', pas=4.5)
    for s in (1, -1): conduite([(s*11, 24, 309), (s*17.5, 24, 309), (s*17.5, -18, 311), (s*26, -30, 311), (s*30.2, -35, 307)], .8, 'cuivre', coude=3)
PG = pivot('pignon_A1', MD.translation)
with pris(PG): roue('Pignon', .8, 14, 6.4, MD@Matrix.Rotation(ph, 4, 'Z'), 'laiton', trou=1.8); barre('Arbre_pignon', MD.translation-UZ*4.4, MD.translation+UZ*12, 1.9, 'acier_poli', n=10)
p = MD.translation; plaque('Chaise_moteur', [arc(0, 0, 11, -110, 110, 12)+[(-22,10.3), (-22,-10.3)]], 4, base3((p.x, p.y, 336.4), V3((p.x, p.y, 0)), UZ), 'fonte', .4)
tour('Moteur_huile', arrondir([(0,0), (10,0), (10,3), (7.8,3.6), (7.8,17), (9,17.6), (9,20.6), (5,22.4), (0,22.4)], .4), Matrix.Translation((p.x, p.y, 338.2)), 'laiton', 22); couronne_vis(Matrix.Translation((p.x, p.y, 341)), 9, 6, .7, .1); [boulon((p.x+x, p.y+y, 360.4), UZ, .7) for x, y in ((3,3), (-3,3), (3,-3), (-3,-3))]
flexible([(p.x-7, p.y+3, 351), (p.x-13, p.y+5, 353), (24, 2, 372), (18, 12, 390), (6, 15, ZM)], 1.1, 'fer_noir', pas=5)
# remontoir : roue de 96 sur l'arbre d'azimut, pignon de 12 sur la tringle qui monte au barillet
MW = Matrix.Translation((0, 0, 385)); MX, px = engrener(MW, .2, 96, 12, rad(-140))
with pris(A1): roue('Roue_remontoir', .2, 96, 1.6, MW, 'laiton', trou=2, bras=5, k=2)
PR = pivot('tringle_remontoir', MX.translation)
with pris(PR): roue('Pignon_remontoir', .2, 12, 2.4, MX@Matrix.Rotation(px, 4, 'Z'), 'acier', trou=.3); barre('Tringle_barillet', MX.translation-UZ*6.6, MX.translation+UZ*60, .75, 'acier_poli', n=8)
oscillant(barre('Tringle_ordres', (0, 0, 383), (0, 0, 446), .65, 'acier_poli', n=8), .5, .7); boite('Palier_tringles', (-4, -3, 378.6), (24, 14, 1.2), 'fonte', .2)
compte('azimut')

# ================ 4. boîte de toit : l'esprit, dans le froid
ZB = 444.
for x, y in ((-15, -10), (15, -10), (-15, 10), (15, 10)): barre('Potelet', (x, y, 377.8), (x, y, ZB+.5), 1.3, 'fer_noir', n=8); boite('Pied_potelet', (x, y, 378.6), (6, 6, 1.4), 'fonte', .2)
tour('Solin', arrondir([(8,428), (9,427.6), (13,421), (34,416), (34,414.8), (12.4,419.6), (8,426.4)], .2), Matrix.Identity(4), 'zinc', 30); tour('Ourlet_solin', [(33.4,414.4), (34.6,414.4), (34.6,416.2), (33.4,416.2)], Matrix.Identity(4), 'zinc', 30); rivets([(31*math.cos(a), 31*math.sin(a), 416.4) for a in np.arange(12)*.5236], [UZ]*12, .6, 'laiton')
boite('Caisse_esprit', (0, 0, ZB+13), (42, 30, 26), 'laiton', .5, sans='-y'); plaque('Facade_esprit', [rectangle(41.6, 25.6, .8), cercle(-9, 0, 5.4, 20), cercle(10, 1, 6.4, 18)], .7, base3((0, -15, ZB+13), UX, -UY), 'laiton', .12); boite('Fond_esprit', (0, -11.4, ZB+13), (40, .4, 24), 'fer_noir', .05)
rivets([(x, -15.4, ZB+z) for x in np.linspace(-19.4, 19.4, 8) for z in (1.6, 24.4)], [-UY]*16, .5, 'bronze')
tour('Hublot', arrondir([(4.7,0), (6.4,0), (6.4,1), (5.6,1.7), (4.7,1.7)], .2), repere((-9, -15.3, ZB+13), -UY), 'laiton_mat', 20); tour('Verre_hublot', [(4.9,.9), (2.6,1.3), (0,1.4)], repere((-9, -15.3, ZB+13), -UY), 'verre', 16)
FB = repere((-9, -12.8, ZB+13), -UY); plaque_b = plaque('Balancier', [cercle(0, 0, 4.4, 22), [(3.7*math.cos(a), 3.7*math.sin(a)) for a in np.linspace(.2, 2.94, 8)], [(3.7*math.cos(a), 3.7*math.sin(a)) for a in np.linspace(3.34, 6.08, 8)]], .5, FB, 'laiton', .06); oscillant(plaque_b, 2.2, 2.5); tuyau('Spiral', [FB@V3((r*math.cos(t), r*math.sin(t), .5)) for t, r in zip(np.linspace(0, 15, 40), np.linspace(.5, 2.6, 40))], .09, 'acier', lisse=False, n=3); barre('Pivot_balancier', FB@V3((0,0,-1.4)), FB@V3((0,0,1)), .35, 'acier', n=6)
FC = repere((7.2, -13, ZB+12.4), -UY); FD, pd = engrener(FC, .1, 14, 60, rad(12)); roue('Echappement_14', .1, 14, .8, FC, 'acier', .5, trou=.2, k=2); roue('Moyenne_60', .1, 60, .6, FD@Matrix.Rotation(pd, 4, 'Z'), 'laiton', -.5*14/60, trou=.4, bras=5, k=2)
for F in (FC, FD): barre('Arbre_esprit', F@V3((0,0,-1.8)), F@V3((0,0,.9)), .3, 'acier_poli', n=6)
plaque('Toit_boite', [[(-24,0), (0,6.5), (24,0), (24,-.9), (0,5.4), (-24,-.9)]], 36, base3((0, 0, ZB+26.6), UX, -UY), 'zinc', .2); [plaque('Pignon_boite', [[(-21,-.6), (21,-.6), (0,5.6)]], .6, base3((0, s*14.6, ZB+26.4), UX, -UY), 'laiton', .1) for s in (1, -1)]
cheminee((12, 6, ZB+27), 13, 2.2, 'cuivre', 0); vapeur((12, 6, ZB+41), UZ, .6, .08, .7); boite('Loquet', (20.9, 0, ZB+14), (1.6, 5, 8), 'fer_noir', .3); cadran(repere((21, 8, ZB+18), UX), 3.4, 30, 26, 19, 6)
flexible([(-20.5, 4, ZB+8), (-27, 5, ZB+2), (-29, 4, 424), (-28, 3, 412), (-26, 1, 380), (-25, 0, 343)], .8, 'toile', pas=8)
compte('boite de toit')

# ================ 5. bras : joues ventrues, contrepoids, vérins d'épaule
A2 = pivot('A2_epaule', S, A1); T = (56*math.cos(rad(240)), 56*math.sin(rad(240)))
haut = [(152,12.6), (118,16.5), (78,19.5), (38,20)]; bas = [(16,-21.5), (44,-22), (84,-20.5), (122,-16.5), (152,-12.6)]
cont = arrondir(arc(L1, 0, 14.4, -66, 66, 9)+haut[1:]+[(12,18.6)]+arc(0, 0, 18, 104, 190, 6)+arc(T[0], T[1], 10.5, 152, 325, 8)+bas[:-1], 3)
trous = [cercle(0, 0, 6), cercle(L1, 0, 5.4), arrondir([(24,-12), (46,-14), (40,11), (26,11)], 2.5, 2, True), arrondir([(50,13), (57,-14), (84,-12.5), (70,12.5)], 2.5, 2, True), arrondir([(79,11.6), (92,-11.8), (112,-9.6), (104,9.6)], 2.5, 2, True), arrondir([(112,8.8), (119,-8.6), (138,-6.6), (138,6.6)], 2.5, 2, True), cercle(-13, -23, 5)]
with pris(A2):
    for s in (1, -1):
        plaque('Joue_bras', [cont]+trous, 2.4, F1.m(0, 0, s*9), 'peinture_rouge', .3); cornieres(F1, haut[::-1], s*10.1, sens=1); cornieres(F1, bas, s*10.1, sens=-1)
        tour('Bossage', arrondir([(9,0), (9,1.4), (6.6,1.9), (6.6,0)], .3), repere(F1.p(L1, 0, s*10), UX*s), 'fonte', 22)
        tour('Axe_verin', arrondir([(0,0), (5.4,0), (5.4,2), (3,2.4), (3,17.6), (4,17.8), (4,19), (0,19)], .3), repere(F1.p(92, 6, s*10), UX*s), 'acier', 16)
    for u, w in ((34, 15), (64, -17), (108, 13), (136, -11)): barre('Entretoise', F1.p(u, w, -8.6), F1.p(u, w, 8.6), 2.2, 'acier', n=10); [boulon(F1.p(u, w, s*10.2), UX*s, 1.1) for s in (1, -1)]
    # contrepoids : trois galettes de fonte, la dernière rapportée avec la masse du 57
    for x, L, m in ((0, 14.6, 'fonte'), (15.4, 9.6, 'fonte'), (-14.6, 8, 'fonte'), (-21.5, 5, 'tole_rouillee')): R0 = 17 if m == 'fonte' else 14.5; tour('Contrepoids', arrondir([(0,-L/2), (R0-3,-L/2), (R0,-L/2+1.4), (R0,L/2-1.4), (R0-3,L/2), (R0-5,L/2), (R0-6,L/2-1.2), (6,L/2-1.2), (5,L/2), (0,L/2)], .3), repere(F1.p(*T, x), UX if x >= 0 else -UX), m, 28)
    for s, x in ((1, 20.2), (-1, 24)): barre('Broche', F1.p(*T, 0), F1.p(*T, s*(x+3)), 2.4, 'acier', n=10); boulon(F1.p(*T, s*(x+.2)), UX*s, 3.6, 'fer_noir')
    texte('220 KG', F1.m(*T, 0)@Matrix.Identity(4) if 0 else base3(F1.p(T[0], T[1]-8.6, 19.1), UY, UX), 3.4, 'peinture_creme')
    # oreilles du vérin de coude, conduites, bornier
    for s in (1, -1): plaque('Oreille_coude', [arc(58, 25, 6, -20, 200, 9)+[(48,12), (70,12)], cercle(58, 25, 2)], 1.6, F1.m(0, 0, s*7.1), 'fonte', .2); [boulon(F1.p(u, 15.6, s*7.9) if 0 else F1.p(u, 15.6, s*10.2), UX*s, .9) for u in (52, 66)]
    barre('Axe_verin_coude', F1.p(58, 25, -9.6), F1.p(58, 25, 9.6), 2.2, 'acier', n=12)
    for i, (x, r, m) in enumerate(((3.6, 1.1, 'cuivre'), (0, 1.1, 'cuivre'), (-3.6, .8, 'toile'))): tuyau('Ligne_bras', coudes([F1.p(4, -6, x), F1.p(18, -18.5, x), F1.p(60, -20.5, x), F1.p(128, -17, x), F1.p(L1-2, -4, x)], 6), r, m, lisse=False, n=7)
    for u in (30, 58, 88, 118): boite('Bride_lignes', F1.p(u, -20.2+max(0, u-60)*.045, 0), (17, 2.4, 3), 'laiton', .3, None)
    plaque_id(F1.p(66, 0, 11.4) if 0 else F1.p(22, 2, 10.3), UX, [('58', 5.2)], 11, 8, haut=F1.W)
    # greffe : tôle dépareillée sur la fêlure de la joue gauche
    plaque('Greffe', [arrondir([(74,-15), (102,-13), (104,8), (88,14), (72,9)], 2, 2, True)], .9, F1.m(0, 0, -10.6), 'tole_rouillee', .15); rivets([F1.p(u, w, -11) for u, w in ((76,-12.6), (84,-12.2), (92,-11.6), (100,-10.8), (101.4,-3), (101.6,5), (95,9), (88,11.6), (80,9.4), (74.6,6), (74.8,-3))], [-UX]*11, .75, 'laiton')
A3 = pivot('A3_coude', E, A2)
for s in (1, -1): presse(F0.p(35, 22, s*21.6), F1.p(92, 6, s*21.6), 10, 4.6, 50, (A1, A2), 'fer_noir', s)
presse(F1.p(58, 25), F2.pol(30, 150), 11, 5, 80, (A2, A3), 'fer_noir', 1)
with pris(A2): articulation(E, 10.5, 23, 'acier', 5)
vapeur(F1.p(92, 2, 21.6), -UZ, .2, .01, .4, 'goutte', rythme=.25, parent=A2)
compte('bras')

# ================ 6. avant-bras : volets, lignes, moteur de poignet
C = (30*math.cos(rad(150)), 30*math.sin(rad(150)))
with pris(A3):
    c2 = arrondir(arc(L2, 0, 10.5, -72, 72, 8)+[(112,9), (60,10.5), (22,12.5), (-6,19)]+arc(C[0], C[1], 6.2, 60, 240, 8)+[(-14,-3)]+arc(0, 0, 13.4, 205, 290, 6)[0:]+[(40,-12.6), (84,-11)], 2.5)
    for s in (1, -1):
        plaque('Joue_avant_bras', [c2, cercle(0, 0, 5), cercle(L2, 0, 4), cercle(C[0], C[1], 2.2), arrondir([(20,-7), (42,-8), (36,6), (22,7)], 2, 2, True), arrondir([(46,6), (52,-7.6), (76,-7), (66,6)], 2, 2, True), arrondir([(75,5.6), (83,-6.6), (102,-6), (96,5.4)], 2, 2, True)], 1.8, F2.m(0, 0, s*5.6), 'peinture_rouge', .25); cornieres(F2, [(16,-13), (40,-12.4), (84,-10.8), (124,-9.2)], s*6.4, .8, 2.6, 7, sens=-1)
    barre('Axe_crosse', F2.p(*C, -8), F2.p(*C, 8), 2.2, 'acier', n=12); [boulon(F2.p(*C, s*7.6), UX*s, 1.6) for s in (1, -1)]
    for u, w in ((14, -9), (46, -9.6), (80, -8.6), (108, 6)): barre('Entretoise', F2.p(u, w, -5.4), F2.p(u, w, 5.4), 1.7, 'acier', n=8); [boulon(F2.p(u, w, s*6.4), UX*s, .9) for s in (1, -1)]
    for x, r, m in ((3, .95, 'cuivre'), (.4, .95, 'cuivre'), (-2.4, .75, 'toile')): tuyau('Ligne_avant_bras', coudes([F2.p(3, 5, x), F2.p(20, 9.4, x), F2.p(70, 7.6, x), F2.p(118, 5.4, x), F2.p(L2-3, 2, x)], 5), r, m, lisse=False, n=7)
    # cadre des volets thermiques, côté métal chaud
    for s in (1, -1): balayage('Rive_volets', [F2.p(24, 15.4, s*12.6), F2.p(104, 13.4, s*12.6)], [(-.9,-2), (.9,-2), (.9,2), (-.9,2)], 'laiton', haut=F2.W); [boite('Potence_volets', F2.p(u, 11.2, s*9.4), (6.6, 2, 2.6), 'laiton', .3) for u in (28, 64, 100)]
    for u, w in ((24, 15.4), (104, 13.4)): boite('Tete_volets', (0,0,0), (3, 3.4, 27), 'laiton', .4, F2.m(u, w))
    # moteur à huile de A4, porté par un palier extérieur
    K = F2.p(L2-14.4, 0); plaque('Palier_exterieur', [arc(0, 0, 7.4, -90, 90, 9)+[(-26,6), (-30,3), (-30,-3), (-26,-6)], cercle(0, 0, 2)], 1.4, F2.m(L2-14.4, 0, 18.6), 'fonte', .2)
    for u, w in ((L2-38, 3), (L2-38, -3), (L2-25, 0)): barre('Colonnette', F2.p(u, w, 6), F2.p(u, w, 19.4), 1.3, 'acier', n=8); boulon(F2.p(u, w, 19.3), UX, .8)
    tour('Moteur_poignet', arrondir([(0,0), (6.6,0), (6.6,2), (5.2,2.4), (5.2,12), (6.2,12.4), (6.2,14.6), (3,16), (0,16)], .3), repere(F2.p(L2-14.4, 0, 19.2), UX), 'laiton', 18); couronne_vis(repere(F2.p(L2-14.4, 0, 21.2), UX), 5.9, 5, .5)
    flexible([F2.p(L2-14.4, -4.6, 26), F2.p(L2-22, -13, 25), F2.p(L2-42, -17, 17), F2.p(L2-60, -12, 9), F2.p(L2-66, -7, 5)], .9, 'fer_noir', pas=4.5)
    rivets([F2.p(8, w, 6.6) for w in (-8, 8)], [UX]*2, .8)
VO = []
for i in range(6):
    u = 33.4+i*12.4; w = 15.2-i*.32; v = pivot(f'volet_{i}', F2.p(u, w), A3, UX); VO.append(v)
    with pris(v):
        g = Rep(F2.p(u, w), a2+rad(-32)); balayage('Lame', [g.p(0, 0, -11.4), g.p(0, 0, 11.4)], [(a, b) for a, b in ((-6,-.5), (-3,.55), (0,.95), (3,.55), (6,-.5), (6,-1), (3,.05), (0,.45), (-3,.05), (-6,-1))], 'email_blanc' if i != 3 else 'tole', haut=g.W); barre('Axe_lame', g.p(0, 0, -14), g.p(0, 0, 14), .6, 'acier', n=6)
        tour('Moteur_volet', arrondir([(0,0), (1.7,0), (1.7,3.6), (1,4.2), (0,4.2)], .2), repere(g.p(0, 0, 13.4), UX), 'cuivre', 8)
compte('avant-bras')

# ================ 7. poignet, masse greffée
A4 = pivot('A4_poignet', W, A3); MG = F3.m(0, 0, 14.4); R4 = base3(F3.p(0, 0, 14.4), F3.U, UX)
with pris(A4):
    ang = math.atan2((K-W).dot(R4.to_3x3()@UY), (K-W).dot(R4.to_3x3()@UX)); roue('Secteur_poignet', .4, 56, 3, R4, 'laiton', trou=3, bras=5, k=2); MP, pp = engrener(R4, .4, 56, 16, ang)
    c3 = arrondir(arc(0, 0, 11, 100, 270, 10)+[(12,-13), (26,-14)]+arc(30, -9, 4.6, -75, 60, 5)+[(29,2)]+arc(26, 17, 5.6, -20, 150, 7)+[(12,10.6)], 1.6)
    for s in (1, -1): plaque('Fourche', [c3, cercle(0, 0, 4.2), arrondir([(12,-8), (22,-9), (22,4), (13,5)], 1.6, 2, True)], 2, F3.m(0, 0, s*10.5), 'fonte', .3)
    articulation(W, 7.6, 25, 'acier', 5, False); boite('Tablier', (0,0,0), (4, 17, 19.4), 'fonte', .5, F3.m(20.6, -2)); boite('Culasse', (0,0,0), (14, 3, 19.4), 'fonte', .5, F3.m(15, -12))
    tour('Palier_A5', arrondir([(0,0), (8.2,0), (8.2,2), (6,2.6), (6,3.4)], .3), repere(F3.p(22.4, 0), F3.U), 'bronze', 22)
    for s in (1, -1): barre('Tourillon_verin', F3.p(30, -9, s*9), F3.p(30, -9, s*16.4), 1.9, 'acier', n=10); boulon(F3.p(30, -9, s*16.2), UX*s, 1.1); barre('Axe_masse', H+UX*s*2, H+UX*s*13, 2.6, 'acier', n=12); boulon(H+UX*s*12.8, UX*s, 1.7, 'fer_noir')
    M5 = base3(F3.p(28.6, 0), UX, F3.U); a5_ = math.atan2((M5.to_3x3().inverted()@-F3.W).y, (M5.to_3x3().inverted()@-F3.W).x); MQ, pq = engrener(M5, .4, 40, 14, a5_); tour('Moteur_pinces', arrondir([(0,0), (4,0), (4.6,1), (4.6,14), (3.4,15), (0,15)], .3), repere(MQ.translation-F3.U*18, F3.U), 'laiton', 16); boite('Etrier_moteur', (0,0,0), (5, 5, 10), 'fonte', .4, F3.m(16, -9.6))
    # joint tournant et tubes d'huile de la masse
    for s in (1, -1): tuyau('Huile_masse', coudes([F3.p(-4, 7, s*12), F3.p(6, 15, s*13.4), F3.p(17, 9, s*13.4), F3.p(20, -5, s*13), F3.p(28, -9, s*15.4)], 3), .55, 'cuivre', lisse=False, n=6)
    tour('Joint_tournant', arrondir([(0,0), (4.4,0), (4.4,2.6), (3,3.2), (3,5), (0,5)], .3), repere(F3.p(0, 0, 13.6)+UX*2.6, UX), 'laiton', 14)
PP = pivot('pignon_A4', K+UX*14.4, A3, UX)
with pris(PP): roue('Pignon_poignet', .4, 16, 3.6, MP@Matrix.Rotation(pp, 4, 'Z'), 'acier', trou=1.2, k=2); barre('Arbre_moteur', F2.p(L2-14.4, 0, 5), F2.p(L2-14.4, 0, 20), 1.3, 'acier_poli', n=8)
PQ = pivot('pignon_A5', MQ.translation, A4, F3.U)
with pris(PQ): roue('Pignon_pinces', .4, 14, 3, MQ@Matrix.Rotation(pq, 4, 'Z'), 'acier', trou=1, k=2); barre('Arbre_pinces', MQ.translation-F3.U*4, MQ.translation+F3.U*2.4, 1.2, 'acier_poli', n=8)
MA = pivot('masse', H, A4)
with pris(MA):
    plaque('Manche', [arrondir(arc(0, 0, 6, 100, 260, 7)+[(12,-5.4), (34,-5), (60,-3.4), (84,-3.4), (84,3.4), (60,3.4), (34,5), (12,5.4)], 1.5), cercle(0, 0, 2.6), arrondir([(12,-2.6), (28,-2.4), (28,2.4), (12,2.6)], 1, 2, True)], 4.4, F4.m(), 'acier', .8)
    boite('Masse', (0,0,0), (12.4, 17, 12.4), 'fer_noir', 1.6, F4.m(83, 0)); boite('Face_trempee', (0,0,0), (11.4, 3.6, 11.4), 'acier_poli', .7, F4.m(83, -10.2)); boite('Panne', (0,0,0), (9, 3, 11), 'acier', 1.0, F4.m(83, 9.4)); [boite('Frette_masse', (0,0,0), (13.2, 1.6, 13.2), 'laiton', .4, F4.m(83, w)) for w in (-5.6, 5.6)]
    boite('Clavette', (0,0,0), (2.4, 4.8, 3), 'laiton', .3, F4.m(90, 0)); texte('57', base3(F4.p(83, 0, 6.3), -F4.U, UX), 6, 'peinture_creme'); texte('57', base3(F4.p(83, 0, -6.3), F4.U, -UX), 6, 'peinture_creme')
    barre('Traverse_masse', F4.p(34, 0, -15.6), F4.p(34, 0, 15.6), 2, 'acier', n=10); [tour('Moyeu_traverse', arrondir([(2,0), (3.6,0), (3.6,8), (2,8)], .3), repere(F4.p(34, 0, s*2), UX*s), 'fonte', 12) for s in (1, -1)]; [boulon(F4.p(34, 0, s*15.4), UX*s, 1.1) for s in (1, -1)]
    tour('Moyeu_manche', arrondir([(2.6,-4.6), (5.4,-4.6), (5.4,4.6), (2.6,4.6)], .4), repere(H, UX), 'bronze', 16); graisseur(H+F4.W*5.2, F4.W, .6)
for s in (1, -1): presse(F3.p(30, -9, s*13), F4.p(34, 0, s*13), 5, 2.4, 27, (A4, MA), 'laiton', s, False)
compte('poignet et masse')

# ================ 8. tenailles
A5 = pivot('A5_tenailles', F3.p(28.6, 0), A4, F3.U)
with pris(A5):
    roue('Couronne_pinces', .4, 40, 3, M5, 'laiton', trou=2.4, k=2); tour('Fourreau', arrondir([(0,-5), (4.6,-5), (4.6,1), (6.4,1.6), (6.4,3), (4.4,3.6), (4.4,9), (5,9.4), (5,11), (1.4,11.6)], .3), repere(F3.p(28.6, 0), F3.U), 'fer_noir', 18)
    for i in range(6): a = i*1.047+.5; boulon(M5@V3((5.6*math.cos(a), 5.6*math.sin(a), 2.9)), F3.U, .6)
    for s in (1, -1):
        plaque('Chape_pinces', [arrondir([(35,-3.6), (46,-4.4), (49,-8.6), (56,-8.6), (58,-4), (58,4), (56,8.6), (49,8.6), (46,4.4), (35,3.6)], 1.2, None, True), arrondir([(39,-1.6), (47,-1.6), (47,1.6), (39,1.6)], .6, None, True)], 1.2, F3.m(0, 0, s*3.9), 'fer_noir', .2)
        for w in (-5, 5): boulon(F3.p(52, w, s*4.5), UX*s, 1.2)
    for w in (-5, 5): barre('Axe_mors', F3.p(52, w, -4.6), F3.p(52, w, 4.6), 1.5, 'acier', n=10)
CR = pivot('crosse_pinces', F3.p(42, 0), A5)
with pris(CR): barre('Tige_pinces', F3.p(33, 0), F3.p(42, 0), 1.2, 'acier_poli', n=10); boite('Noix', (0,0,0), (4, 4.6, 6.2), 'bronze', .5, F3.m(42, 0)); barre('Coulisse', F3.p(42, 0, -5), F3.p(42, 0, 5), .9, 'acier', n=8)
MO = []
for s, nom in ((1, 'haut'), (-1, 'bas')):
    m = pivot('mors_'+nom, F3.p(52, 5*s), A5); MO.append(m)
    with pris(m):
        L = [(43,9.6), (45.4,11.6), (51,8.6), (57,9), (66,12.4), (76,12), (86,8.6), (90.4,8), (90.4,5.1)]+[q for u in (88.4, 86, 83.6, 81.2) for q in ((u,5.1), (u-1.2,5.7))]+[(78.4,5.4), (76,8), (68,9), (60,5.4), (53,1.8), (49,3.4), (44,7.6)]
        plaque('Mors', [arrondir([(u, w*s) for u, w in L][::s], .3, 1, True)], 4.6, F3.m(), 'fer_noir', .5); boite('Joue_mors', (0,0,0), (9, 2.2, 8.4), 'acier', .5, F3.m(85.6, 6.7*s)); [boulon(F3.p(u, 8.6*s, 2.6), F3.W*s, .55) for u in (83.6,)]
    bielle(F3.p(42, .9*s), F3.p(44.6, 9.4*s), UX, 1.5, 1.4, 1.8, 'acier', (CR, m))
compte('tenailles')

# ================ 9. l'œil de poignet : lentille de 45 mm, visière en deux paupières, tourelle de verres fumés
OX = -22.; PO = F3.p(6, 13, OX)
with pris(A4): barre('Bras_oeil', F3.p(4, 5, -11), F3.p(5, 11, OX), 2.2, 'laiton_mat', n=10); tour('Rotule_oeil', arrondir([(0,-3.4), (3.4,-3.4), (4,-2.6), (4,0), (3,.6), (0,.6)], .3), repere(F3.p(5, 11, OX)-F3.W*4, F3.W), 'laiton', 16); boite('Patte_oeil', (0,0,0), (7, 7, 2), 'laiton_mat', .4, F3.m(3, 4, -12)); flexible([F3.p(-2, -3, -13), F3.p(-10, 2, -17), F3.p(-14, 10, OX), F3.p(-8, 14, OX)], .8, 'toile', pas=3.5)
OE = pivot('oeil', PO, A4)
with pris(OE):
    FO = repere(PO, F3.U); tour('Boitier_oeil', arrondir([(0,-10), (3.6,-10), (4.4,-8.6), (4.4,-6), (7.6,-4.4), (7.6,5), (8.6,5.4), (8.6,7.4), (7.4,8), (6,8), (5.6,5.6)], .3), FO, 'laiton', 26)
    tour('Iris', [(5.9,6.2), (2.5,5)], FO, 'fer_noir', 18); tour('Selenium', [(2.5,4.4), (1.1,4.2)], FO, 'cuivre', 14); tour('Pupille', [(1.15,4.3), (0,4.3)], FO, 'lueur', 10); tour('Lentille', [(5.9,6.7), (4.4,8.2), (2.2,9.1), (0,9.4)], FO, 'verre_ambre', 18)
    for i in range(8): a = i*np.pi/4; boite('Lame_iris', (0,0,0), (2.9, .9, .25), 'acier', .08, FO@Matrix.Rotation(a, 4, 'Z')@Matrix.Translation((4.1, .5, 6.0))@Matrix.Rotation(.45, 4, 'Z')@Matrix.Rotation(.4, 4, 'Y'))
    couronne_vis(FO, 8.0, 6, .42, 7.3, 'acier', 'fendue'); [tour('Ailette', [(4.4,z), (6.4,z), (6.4,z+.5), (4.4,z+.5)], FO, 'laiton_mat', 18) for z in (-8.4, -7.2, -6)]
    [tour('Pivot_visiere', arrondir([(0,0), (2,0), (2,1.6), (0,2)], .3), repere(PO+UX*s*7.4, UX*s), 'acier', 12) for s in (1, -1)]
    # verres fumés en revolver, au flanc
    FV = FO@Matrix.Translation((0,0,0)); ce = PO-UX*9.6-F3.W*2+F3.U*4; plaque('Revolver', [cercle(0, 0, 4.6, 18)]+[cercle(2.6*math.cos(a), 2.6*math.sin(a), 1.4, 8) for a in (0, 1.57, 3.14, 4.71)], .5, repere(ce, F3.U), 'laiton_mat', .1); [tour('Verre_fume', [(1.45,0), (0,.15)], repere(ce, F3.U)@Matrix.Translation((2.6*math.cos(a), 2.6*math.sin(a), 0)), m, 8) for a, m in ((0, 'verre_ambre'), (1.57, 'vitre_sale'), (3.14, 'verre_ambre'), (4.71, 'vitre_sale'))]; barre('Axe_revolver', ce-F3.U*5, ce+F3.U*1, .7, 'acier', n=6); boite('Bras_revolver', ce-F3.U*4+UX*2, (4.6, 2, 2), 'laiton', .3)
def coque(r, a0, a1, n=5, m=9, ep=.5):
    """calotte de visière : tournée autour de l'axe X, de l'élévation a0 à a1"""
    V = []
    for q in (r, r-ep):
        for a in np.linspace(a0, a1, n):
            for b in np.linspace(-78, 78, m): V.append(PO+(F3.U*math.cos(rad(a))+F3.W*math.sin(rad(a)))*q*math.cos(rad(b))*1.06+UX*q*math.sin(rad(b))*.98)
    k = n*m; G = lambda i, j, c: c*k+i*m+j; f = []
    for i in range(n-1):
        for j in range(m-1): f += [[G(i,j,0), G(i,j+1,0), G(i+1,j+1,0), G(i+1,j,0)], [G(i,j,1), G(i+1,j,1), G(i+1,j+1,1), G(i,j+1,1)]]
    for i in range(n-1): f += [[G(i,0,0), G(i+1,0,0), G(i+1,0,1), G(i,0,1)], [G(i,m-1,0), G(i,m-1,1), G(i+1,m-1,1), G(i+1,m-1,0)]]
    for j in range(m-1): f += [[G(0,j,0), G(0,j,1), G(0,j+1,1), G(0,j+1,0)], [G(n-1,j,0), G(n-1,j+1,0), G(n-1,j+1,1), G(n-1,j,1)]]
    return maillage('Paupiere', V, f, 'peinture_rouge', lisse=40.)
PH = pivot('paupiere_haut', PO, OE); PB = pivot('paupiere_bas', PO, OE)
with pris(PH): coque(10.6, 22, 100)
with pris(PB): coque(10.2, -96, -24)
compte('oeil')

# ================ 10. éclairage, traces de vie, ancres
lampe_ampoule((-30, -47, 332), (-.1, -.25, -1), 3.2, puissance=110, portee=8); boite('Patte_lampe', (-30, -45.6, 334.6), (6, 6, 3), 'fer_noir', .3)
tuyau('Cle_carree', [(33, -40.5, 333.5), (33, -40.5, 318)], .5, 'acier', n=4); barre('Poignee_cle', (28.6, -40.5, 318), (37.4, -40.5, 318), .55, 'acier', n=6)          # clé de 9 mm, glissée dans un creux de platine
tour('Emmaillotage', arrondir([(4.4,-5), (5.2,-4), (5.8,0), (5.3,4), (4.4,5)], .5), repere((0, 58, ZM), UY), 'toile', 14); [tour('Fil_cuivre', [(5.4,-.25), (6.05,-.25), (6.05,.25), (5.4,.25)], repere((0, 58+z, ZM), UY), 'cuivre', 14) for z in (-2, -.4, 1.4)]
plaque_id((0, YA-1.2, 364), -UY, [('BRAS DE FORGE', 3.4), ('SÉRIE V   N° 58', 3.4), ('PROPRIÉTÉ DE LA FONDERIE', 2.2)], 34, 15)
plaque_id((0, -20.4, ZB+2.2) if 0 else (23.8, 89, ZM) if 0 else (0, YA-1.2, 349.5), -UY, [('VISSÉ EN 71', 2.4)], 20, 4.4, 'cuivre')
vapeur((0, 58, ZM+6), UZ, .35, .05, .9, rythme=.9); vapeur((0, 100, ZM+29), UZ, .4, .08, 1.6, rythme=.12)
ancre('regard', F3.p(16, 13, OX), F3.U, parent=OE); ancre('main', F3.p(88, 0), F3.U, parent=A5, cote='droite'); ancre('prise_vapeur', (XV, 108, 100), -UY); ancre('prise_courant', (0, YCa-10, 128), -UY)
ancre('interaction', (XV, 84, 122), -UY, action='isoler la Veine'); ancre('interaction', (33, -46, 320), -UY, action='prendre la clé carrée'); ancre('interaction', (0, 84, 170), -UY, action='lire le compteur de platine')
ancre('poste', (62, 70, 0), (-.8, .6, 0), metier='graisseur'); ancre('poste', (-105, -190, 0), (1, -.2, 0), metier='aide de forge'); ancre('poste', tuple(R_(62, YR, 0)), MR.to_3x3()@-UX, metier='chauffeur de réchaud'); [ancre('accroche', q, -UZ).__setitem__('info', json.dumps(dict(sorte=k))) for q, k in (((-39, -38, 330), 'lanterne'), ((20, 60, 340), 'palan'))]

# ================ mouvement
D0 = [deg(a1), deg(a2-a1), deg(a4-a2)]; bpy.context.view_layer.update(); PRISE = None
def pose(az=0., r=92., z=122., tilt=-12., masse=14., a5=0., ouvre=9., volets=(0,)*6, pan=0., tete=0., pau=0., tenu=False):
    """met la machine en place. ouvre : écart des mors en degrés (0 = lingot serré) ; volets : 0 mi-clos, -32 à plat fermé, +50 ouvert ; pau : 0 ouvert, 1 clos"""
    b1, b2 = cin(r, z); tourner(A1, z=az); tourner(PG, z=-8*az); tourner(PR, z=-8*az); tourner(A2, x=-(deg(b1)-D0[0])); tourner(A3, x=-(deg(b2-b1)-D0[1])); q = -(tilt-deg(b2)-D0[2]); tourner(A4, x=q); tourner(PP, z=-q*56/16)
    tourner(MA, x=-(masse-N0['masse'])); tourner(A5, z=a5); tourner(PQ, z=-a5*40/14); tourner(MO[0], x=-ouvre); tourner(MO[1], x=ouvre); placer(CR); CR.matrix_local = Matrix([list(l) for l in CR['repos']])@Matrix.Translation(-F3.U*ouvre*.16) if False else _crosse(ouvre)
    for v, a in zip(VO, volets): tourner(v, z=a)
    tourner(OE, x=-tete, z=pan); tourner(PH, x=pau*46); tourner(PB, x=-pau*22)
    if tenu: bpy.context.view_layer.update(); LG.matrix_local = A5.matrix_world@PRISE
def _crosse(o):
    L = Matrix([list(l) for l in CR['repos']]); d = A5.matrix_world.to_3x3().inverted()@F3.U if False else V3((0, 0, 1)); return Matrix.Translation(-d*o*.15)@L
def piste(t, cles):
    """valeur au temps t d'une suite de clés (temps, valeur, allure de l'arrivée) : s douce, c chute, r relèvement freiné, l linéaire"""
    if t <= cles[0][0]: return cles[0][1]
    for a, b in zip(cles, cles[1:]):
        if t <= b[0]: q = (t-a[0])/max(b[0]-a[0], 1e-6); k = b[2] if len(b) > 2 else 's'; q = q*q*(3-2*q) if k == 's' else q*q if k == 'c' else 1-(1-q)**2 if k == 'r' else q; return a[1]+(b[1]-a[1])*q
    return cles[-1][1]
choc = lambda t, t0, k=9., f=7.: math.exp(-k*(t-t0))*math.sin(2*math.pi*f*(t-t0)) if t >= t0 else 0.
neutre(); pose(AZR, RP, ZP, 0, 14, 0, 0); bpy.context.view_layer.update(); PRISE = A5.matrix_world.inverted()@Matrix([list(l) for l in LG['repos']]); neutre()
OUV = 9.
def repos(t):
    s = 5*t; b = onde(t); p = .5*onde(t, 5)*(.6+.4*onde(t, 1, .3))                                                # la pompe fait frémir tout le bras à 0,9 coup par seconde
    pose(3.2*onde(t, 1, .1)+1.1*onde(t, 2), 92+2.2*onde(t, 1, .55)+.35*p, 122+3.4*b+.5*p, -12+2.6*onde(t, 1, .8)+.4*p, 14+1.4*onde(t, 1, .62)+.5*p, 9*onde(t, 1, .35), OUV+1.5*onde(t, 2, .1), [10*onde(t, 1, .13*i)+(24*max(0, onde(t, 1, .45))**6 if i in (1, 4) else 0) for i in range(6)], 26*piste(s, [(0,0), (.8,0), (1.15,1), (2.3,1), (2.6,-.55), (3.7,-.55), (4.1,0), (5,0)]), 6*onde(t, 2, .2), .06+.94*max(0, 1-abs(s-2.45)/.14)+.94*max(0, 1-abs(s-4.05)/.12))
TF = (4.6, 5.65, 6.6, 6.95); DT = 10.
def travail(t):
    s = DT*t; az = piste(s, [(0,0), (1.15,43.2), (1.4,AZR), (2.55,AZR), (3.45,-1.6), (3.75,0), (7.35,0), (8.2,43.0), (8.45,AZR), (9.15,AZR), (10,0)])
    r = piste(s, [(0,92), (.9,97), (1.45,97), (1.8,RP), (8.85,RP), (9.15,97), (10,92)]); z = piste(s, [(0,122), (.9,116), (1.4,ZP), (2.1,ZP), (2.65,121), (3.3,121), (3.85,ZP-.0), (7.0,ZP), (7.5,121), (8.1,119), (8.6,ZP), (9.1,ZP), (9.6,118), (10,122)])
    a5 = piste(s, [(4.8,0), (5.2,94), (5.32,90), (5.85,90), (6.2,184), (6.32,180), (7.3,180), (8.2,0)]); lev = 0
    for a, b in ((4.72, 5.36), (5.77, 6.36)):
        if a < s < b: lev += 4.4*math.sin(math.pi*(s-a)/(b-a))**.7
    m = piste(s, [(0,14), (1.2,9), (3.3,12), (3.8,20), (4.3,40,'r'), (4.45,40), (4.6,0,'c'), (4.7,7,'r'), (4.85,10), (5.35,40,'r'), (5.5,40), (5.65,0,'c'), (5.75,7,'r'), (5.9,10), (6.3,41,'r'), (6.45,41), (6.6,0,'c'), (6.76,13,'r'), (6.95,0,'c'), (7.05,5,'r'), (7.5,16), (8.3,9), (10,14)])
    k = sum(choc(s, a)*(1 if i < 3 else .4) for i, a in enumerate(TF)); o = piste(s, [(0,OUV), (1.2,11), (1.85,11), (2.08,-.1), (2.2,0), (8.62,0), (8.85,11), (10,OUV)])
    ch = piste(s, [(0,0), (1.2,-31), (2.6,-26), (7.2,-31), (9.2,-31), (10,0)]); pose(az, r+.5*k, z+lev+1.1*abs(k)*0+max(0, k)*.0, piste(s, [(0,-12), (1.3,0), (9.1,0), (10,-12)]), m, a5, o, [ch+k*7*(1+.3*i) for i in range(6)], piste(s, [(0,0), (.5,18), (1.3,0), (7.3,0), (7.7,16), (8.4,0), (10,0)]), piste(s, [(0,0), (1.4,-9), (8.8,-9), (10,0)])+k*2, min(1, .1+piste(s, [(0,0), (3.6,.25), (7.1,.25), (8,0)])+sum(.75*max(0, 1-abs(s-a-.02)/.13) for a in TF)), 2.08 <= s <= 8.62)
def parle(t):
    """il descend et frappe l'enclume nue : deux coups longs, un roulé, puis les deux coups de son nom"""
    s = 5*t; q = lisse_(min(1, s/.7))*lisse_(min(1, (5-s)/.7)); C_ = (.95, 1.55, 2.5, 2.66, 2.82, 3.7, 4.0); m = 0.
    for i, c in enumerate(C_):
        a = 13 if i < 2 else 5 if i < 5 else 17 if i == 5 else 9; av = .3 if i in (0, 1, 5) else .08 if i < 5 else .15; ap = .22 if i in (0, 1, 6) else .08 if i < 5 else .15
        if c-av <= s < c: m = max(m, a*(1-((s-c+av)/av)**2))
        elif c <= s < c+ap: m = max(m, a*.45*math.sin(math.pi*(s-c)/ap))
        if c-av*2 <= s < c-av: m = max(m, a*lisse_((s-c+2*av)/av))
    k = sum(choc(s, c, 11, 8) for c in C_); pose(-2.5*q*onde(t), 92+(RP-92)*q, 122+(79-122)*q, -12+12*q, 14+(m+.3-14)*q if q > .98 else 14+(max(m, 6)-14)*q, 35*q*onde(t, 1, .1), OUV+3*q*onde(t, 3), [q*(-12+38*max(0, onde(t, 3, .1*i)))+4*k for i in range(6)], 24*q*onde(t, 1, .15), 10*q+2*k, .08+.5*sum(max(0, 1-abs(s-c)/.12) for c in C_ if c not in (2.66,)) if s < 4.4 else .08)
def peur(t):
    """replié contre la voûte, mors clos, volets serrés, il tremble"""
    v = .5*onde(t, 9)+.3*onde(t, 14, .2); pose(7*onde(t, 1, .2)+.5*v, 84+v, 141+1.6*onde(t)+.8*v, 4+2*onde(t, 1, .4)+v, 26+1.2*v, 0, 0, [-32+1.5*v]*6, 30*onde(t, 1, .3), 8, .72+.12*onde(t, 2))
def froid(t):
    """la veille : tête basse, il balance son premier axe de 60 degrés pour remonter son ressort"""
    pose(30*onde(t), 72+2*onde(t, 2), 118+2.5*onde(t, 2, .2), -52+3*onde(t, 1, -.12), 5+1.5*onde(t, 1, -.15), 6*onde(t, 1, -.1), 3, [26+5*onde(t, 1, .04*i) for i in range(6)], 10*onde(t, 1, -.1), -8, .8+.1*onde(t, 2))
cycle('repos', 5, repos); cycle('travail', DT, travail); cycle('parle', 5, parle); cycle('peur', 2.5, peur); cycle('froid', 9, froid)
ancre('emetteur', (0, YE, ZP+5), (0, -.4, .6), UZ, None, genre='etincelles', debit=2.2, taille=.02, vitesse=4.5, rythme=.4, cycle='travail', instants=[round(a/DT, 3) for a in TF])
detail()
exporter(dict(titre='Bras de forge n° 58', espece='Bras de forge', code='BES-BRAS-FORGE', metier='tenant et frappeur', resume="Tenant de série V dont le frappeur, le n° 57, est parti à la refonte : il porte sa masse au poignet et frappe seul.", fiche='docs/bestiaire/main-d-oeuvre/bras-de-forge.md', coups=[round(a/DT, 3) for a in TF]), taille=(0, 0, 0))
