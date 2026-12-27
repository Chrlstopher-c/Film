# Sept marques de corps (SOC-FOND-SYMB-04, SOC-FACT-SOUF, SOC-FACT-MOULE-02, SOC-LOI-SURV-03).
# Chaque marque est un sous-objet porté par son propre pivot, au nom de la marque, placé à sa fixation : plan y = 0 local = tôle du corps,
# la marque dépasse vers -Y. Le jeu sépare les sept par l'os des sommets. Les pivots « ballant_* » sont les pièces libres qui tintent.
#   plastron (poitrine) · premier_ecrou (épaule) · poche_de_tole (flanc droit) · mousqueton (ceinture)
#   goupille (patte d'épaule) · fiche (dos) · dent (sangle)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('insignes_de_corps', 'objet')
rg = np.random.default_rng(417)

def face(y): return base3((0, y, 0), UX, -UY)                       # repère de face : x local = X, y local = Z
def plat(nom, pts, y, ep, mat, b=.04, trous=()): return plaque(nom, [pts, *trous], ep, face(y), mat, b)
def aplat(nom, pts, y, mat):                                         # émail, craie, rouille : polygone sans épaisseur tourné vers -Y
    return maillage(nom, [(x, y, z) for x, z in pts], [tuple(range(len(pts)))], mat, lisse=10.)
def tache(nom, x, z, rx, rz, y, mat, n=9, j=.3, a0=0.):
    a = [a0+2*math.pi*i/n for i in range(n)]; r = [1+rg.uniform(-j, j) for _ in a]
    return aplat(nom, [(x+rx*k*math.cos(t), z+rz*k*math.sin(t)) for t, k in zip(a, r)], y, mat)
def trait(nom, pts, y, e, mat):                                      # rayure : ruban mince
    P = [V3((x, 0, z)) for x, z in pts]; G, D = [], []
    for i, p in enumerate(P):
        d = (P[min(i+1, len(P)-1)]-P[max(i-1, 0)]).normalized(); n = V3((-d.z, 0, d.x))*e*(.5 if 0 < i < len(P)-1 else .15)
        G.append((p.x+n.x, p.z+n.z)); D.append((p.x-n.x, p.z-n.z))
    V = [(x, y, z) for x, z in D+G]; m = len(P)
    return maillage(nom, V, [(i, i+1, m+i+1, m+i) for i in range(m-1)], mat, lisse=10.)
def rond(x, z, r, n=8): return [(x+r*math.cos(2*math.pi*i/n), z+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def cintre(nom, pts, r, mat, n=6, ferme=False):
    pts = [V3(p) for p in pts]
    if ferme: pts.append(pts[0])
    return tuyau(nom, pts, r, mat, lisse=False, n=n, bouts=not ferme)
def rivet(x, y, z, r, mat='bronze', s=-1):
    tour('Rivet', [(r, -.04), (r*.75, r*.6), (0, r*.75)], repere((x, y, z), (0, s, 0)), mat, 5)
def fondre(*objs):
    """émail, craie, gravures et rayures font corps avec la tôle qui les porte : un seul maillage (le nom du porteur reste)"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V, F, I, mats = [], [], [], []
    base = objs[0]; nom = base.name; parent = base.parent
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); W = o.matrix_world; n = len(V)
        V += [tuple(W @ v.co) for v in me.vertices]
        for q in me.polygons:
            m = me.materials[q.material_index]
            if m not in mats: mats.append(m)
            F.append([n+i for i in q.vertices]); I.append(mats.index(m))
        bpy.data.meshes.remove(me)
    lisse = base.get('lisse', 50.)
    for o in objs: bpy.data.objects.remove(o)
    me = bpy.data.meshes.new(nom); me.from_pydata(V, [], F); me.update()
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index', I); o = bpy.data.objects.new(nom, me); bpy.context.scene.collection.objects.link(o); o['lisse'] = lisse
    if parent: bpy.context.view_layer.update(); attacher(o, parent)
    return o
class groupe:
    """with groupe(porteur) : tout ce qui est créé dans le bloc est fondu dans le porteur"""
    def __init__(s, porteur): s.p = porteur
    def __enter__(s): s.avant = set(bpy.context.scene.objects)
    def __exit__(s, *e):
        if e[0] is None: fondre(s.p, *[o for o in bpy.context.scene.objects if o not in s.avant])
TRAITS = {'0': '00-04 04-24 24-20 20-00', '3': '04-14 14-23 23-12 12-02 12-21 21-10 10-00', '7': '04-24 24-10', '8': '00-04 04-24 24-20 20-00 02-22', '9': '22-02 02-04 04-24 24-20 20-00',
    '-': '02-22', 'O': '00-04 04-24 24-20 20-00', 'R': '00-04 04-24 24-22 22-02 02-20', 'D': '00-04 04-14 14-23 23-21 21-10 10-00', 'E': '00-04 04-24 02-12 00-20',
    'M': '00-04 04-12 12-24 24-20'}
def grave(t, x, y, z, h, mat='encre', e=None, incl=0.):
    """lettres frappées, centrées en (x, z), hauteur de capitale h"""
    e = e or h*.14; lg = h*.55; pas = lg+h*.3; x0 = x-(len(t)*pas-h*.3)/2
    for i, c in enumerate(t):
        for s_ in TRAITS[c].split():
            a, b = [V3((x0+i*pas+int(s_[k])/2*lg, 0, z+(int(s_[k+1])/4-.5)*h)) for k in (0, 3)]
            d = (b-a).normalized(); n = V3((-d.z, 0, d.x))*e/2; a, b = a-d*e*.45, b+d*e*.45
            maillage('Frappe_lettre', [(q.x, y, q.z) for q in (a-n, b-n, b+n, a+n)], [(0, 1, 2, 3)], mat, lisse=10.)
def feuillard(nom, contours, y, ep, mat):
    """tôle de 0,3 mm : deux faces découpées, sans chants"""
    from mathutils.geometry import tessellate_polygon
    T = tessellate_polygon([[V3((x, z, 0)) for x, z in c] for c in contours]); P = [q for c in contours for q in c]; n = len(P); F = []
    for t in T:
        a, b, c = (P[i] for i in t)
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0: t = t[::-1]
        F += [tuple(t), tuple(n+i for i in t[::-1])]
    return maillage(nom, [(x, y, z) for x, z in P]+[(x, y+ep, z) for x, z in P], F, mat, lisse=10.)
def marque(nom, p):
    q = pivot(nom, p); ancre('accroche', p, (0, -1, 0), parent=q, sorte=nom); return q

# ================= 1. plastron de la Coulée : tôle émaillée ivoire 80 x 50, bord rabattu, deux vis
X, Z = -17.0, 27.0
P1 = marque('plastron', (X, 0, Z+1.75))
with pris(P1):
    def cadre(w, h, c=.55): return [(X-w/2+c, Z-h/2), (X+w/2-c, Z-h/2), (X+w/2, Z-h/2+c), (X+w/2, Z+h/2-c), (X+w/2-c, Z+h/2), (X-w/2+c, Z+h/2), (X-w/2, Z+h/2-c), (X-w/2, Z-h/2+c)]
    email = plat('Plastron', cadre(8.0, 5.0), -.36, .22, 'email_blanc', .06)
    cintre('Bord_rabattu', [(x, -.2, z) for x, z in cadre(8.02, 5.02)], .2, 'acier', 5, ferme=True)
    F = -.475
    with groupe(email):
        # chiffre de service (20 mm), cuit noir, et point de braise sous la ligne de base
        grave('3', X, F-.015, Z+.3, 2.0, 'encre', .36)
        trait('Ligne_de_base', [(X-1.7, Z-.95), (X+1.7, Z-.95)], F-.012, .13, 'encre')
        aplat('Point_de_braise', rond(X, Z-1.68, .55, 11), F-.012, 'cuivre')
        tache('Ecaille_braise', X+.28, Z-1.45, .25, .2, F-.022, 'fer_noir', 7, .35)
        # éclats aux coins : rouille en étoile, tôle nue au cœur
        def eclat(x, z, r, n=11, y=F-.014):
            a = [2*math.pi*i/n+rg.uniform(-.15, .15) for i in range(n)]
            aplat('Rouille', [(x+(r if i % 2 == 0 else r*.45)*rg.uniform(.75, 1.25)*math.cos(t), z+(r if i % 2 == 0 else r*.45)*rg.uniform(.75, 1.25)*math.sin(t)) for i, t in enumerate(a)], y, 'tole_rouillee')
            tache('Tole_nue', x, z, r*.38, r*.34, y-.01, 'fer_noir', 7)
        eclat(X-3.3, Z-1.9, .72); eclat(X+3.45, Z+1.75, .42, 9); eclat(X+3.55, Z-1.75, .3, 8)
        trait('Coulure', [(X-3.3, Z-2.0), (X-3.22, Z-2.4)], F-.02, .24, 'tole_rouillee')
        # claquement contre le capot : le bas est battu jusqu'au métal
        trait('Bas_battu', [(X-1.9, Z-2.38), (X-.6, Z-2.3), (X+.9, Z-2.4), (X+2.2, Z-2.36)], F-.012, .16, 'fer_noir')
        # retouche au brai, virée au noir
        tache('Brai', X+2.55, Z-.35, .72, .55, F-.016, 'bitume', 10, .25)
        trait('Rayure', [(X-3.1, Z+.9), (X-2.3, Z+.35), (X-1.9, Z-.25)], F-.012, .07, 'fer_noir')
    vis((X-2.95, F, Z+1.75), -UY, .4, 'acier', 'fendue', rondelle=False)
    vis((X+2.95, F, Z+1.75), -UY, .36, 'bronze', 'carree', rondelle=False)           # vis perdue et remplacée : dépareillée

# ================= 2. premier écrou de 36 dans un anneau d'épaule, puis un par service rendu
X, Z = 0.0, 32.0
P2 = marque('premier_ecrou', (X, 0, Z))
with pris(P2):
    tour('Embase', [(2.0, 0), (2.0, .3), (1.75, .45), (0, .45)], repere((X, 0, Z), -UY), 'fer_noir', 12)
    for s in (-1, 1): vis((X+s*1.38, -.45, Z-s*.35), -UY, .28, 'acier', rondelle=False)
    cintre('Oeil', [(X, -1.0+.8*math.cos(a), Z+.8*math.sin(a)) for a in np.linspace(0, 2*math.pi, 9)[:-1]], .32, 'acier', 5, ferme=True)
BAL2 = pivot('ballant_ecrous', (X, -1.0, Z-.1), P2)
ANG = math.radians(38); U = V3((math.cos(ANG), -math.sin(ANG), 0)); RA = 4.2; C = V3((X, -1.0, Z-.12-RA))
def surA(th): return C+U*(RA*math.sin(th))-UZ*(RA*math.cos(th))
with pris(BAL2):
    cintre('Anneau', [surA(a) for a in np.linspace(0, 2*math.pi, 19)[:-1]], .4, 'acier_poli', 5, ferme=True)
    ligature = surA(math.pi*.72)
    tour('Soudure', [(0, -.55), (.52, -.45), (.55, .45), (0, .55)], repere(ligature, surA(math.pi*.72+.05)-ligature), 'bronze', 7)
    def ecrou(th, mat, roul, n_coups, chf):
        p = surA(th); rad = (p-C).normalized(); tg = (U*math.cos(th)+UZ*math.sin(th)).normalized()
        o = p+rad*1.37; x = Matrix.Rotation(roul, 3, tg)@rad; M = base3(o, x, tg)
        def hexa(R, z):                                            # douze points : six pans et leurs milieux
            out = []
            for i in range(12):
                a = math.pi/6+i*math.pi/6; r = R if i % 2 == 0 else R*math.cos(math.pi/6); out.append((r*math.cos(a), r*math.sin(a), z))
            return out
        alesage = lambda z: [(1.8*math.cos(math.pi/6+i*math.pi/6), 1.8*math.sin(math.pi/6+i*math.pi/6), z) for i in range(12)]
        L_ = [alesage(-1.45), hexa(2.95, -1.45), hexa(3.17, -1.17), hexa(3.17, 1.17), hexa(2.95, 1.45), alesage(1.45)]
        corps = maillage('Ecrou', [v for l in L_ for v in l], [(j*12+i, j*12+(i+1) % 12, ((j+1) % 6)*12+(i+1) % 12, ((j+1) % 6)*12+i)[::-1] for j in range(6) for i in range(12)], mat, lisse=30.); corps.matrix_world = M
        with groupe(corps):
            for s in (1,):               # la face tournée vers qui regarde
                F_ = M@Matrix.Translation((0, 0, s*1.47))
                if s < 0: F_ = F_@Matrix.Rotation(math.pi, 4, 'X')
                tour('Chanfrein', [(2.66, -.08), (2.45, chf), (2.1, -.08)], F_, mat, 12)
                # coups de poinçon : un trait par nuit donnée
                for k in range(n_coups):
                    a = math.radians(105+17*k)
                    Q = F_@Matrix.Translation((2.42*math.cos(a), 2.42*math.sin(a), chf+.012))@Matrix.Rotation(a, 4, 'Z')
                    maillage('Coup', [(-.42, -.1, 0), (.42, -.1, 0), (.42, .1, 0), (-.42, .1, 0)], [(0, 1, 2, 3)], 'trou').matrix_world = Q
        return M
    ecrou(1.1, 'laiton_mat', .35, 1, .09)                 # le premier : poli par le pouce
    ecrou(-1.12, 'acier', -.2, 3, .07)
    ecrou(0.02, 'fonte', .12, 2, .07)

# ================= 3. poche de tôle du Premier Moule : 80 x 60 x 40, fer-blanc plié, doublé de mailles, rivé au flanc droit
X, Z = -18.0, 9.0
P3 = marque('poche_de_tole', (X, 0, Z+3.6))
with pris(P3):
    plat('Dos', [(X-4.9, Z+1.7), (X-4.0, Z+.9), (X-4.0, Z-3.0), (X+4.0, Z-3.0), (X+4.0, Z+.9), (X+4.9, Z+1.7), (X+4.9, Z+4.0), (X+4.4, Z+4.5), (X-4.4, Z+4.5), (X-4.9, Z+4.0)], -.1, .2, 'fer_blanc', .05)
    for s, m in ((-1, 'bronze'), (1, 'cuivre')): rivet(X+s*3.2, -.2, Z+3.6, .42, m); aplat('Aureole', rond(X+s*3.2, Z+3.6, .66, 10), -.206, 'tole_rouillee' if s > 0 else 'fer_noir')
    # face avant emboutie, bosselée par la carotte
    xs = [-4.0, -2.2, -.2, 1.9, 4.0]; zs = [-3.0, -2.2, -.6, 1.1, 2.6]; V = []
    for j, z in enumerate(zs):
        for i, x in enumerate(xs):
            y = -4.0 + (.55 if j == 0 else 0) + {(1, 1): .7, (2, 1): .2, (3, 2): -.28, (1, 2): .22}.get((i, j), 0)
            V.append((X+x, y, Z+z+(.35 if j == 0 and i in (0, 4) else 0)))
    avant = maillage('Face', V, [(j*5+i, j*5+i+1, (j+1)*5+i+1, (j+1)*5+i) for j in range(4) for i in range(4)], 'fer_blanc', lisse=25.)
    for s in (-1, 1):                                               # joues pliées
        maillage('Joue', [(X+s*4, -.15, Z-3), (X+s*4, -3.45, Z-2.65), (X+s*4, -4, Z-2.2), (X+s*4, -4, Z+2.6), (X+s*4, -.15, Z+3.0)], [(0, 1, 2, 3, 4) if s > 0 else (4, 3, 2, 1, 0)], 'fer_blanc', lisse=10.)
        maillage('Doublure', [(X+s*3.82, -.2, Z-2.8), (X+s*3.82, -3.8, Z-2.0), (X+s*3.82, -3.8, Z+2.55), (X+s*3.82, -.2, Z+2.9)], [(3, 2, 1, 0) if s > 0 else (0, 1, 2, 3)], 'mailles', lisse=10.)
        cintre('Agrafe_pli', [(X+s*4.0, -4.0, Z-2.2), (X+s*4.0, -4.0, Z+2.6)], .13, 'fer_blanc', 5)
    maillage('Fond', [(X-4, -.15, Z-3), (X+4, -.15, Z-3), (X+4, -3.45, Z-2.65), (X-4, -3.45, Z-2.65)], [(3, 2, 1, 0)], 'fer_blanc')
    maillage('Doublure_dos', [(X-3.85, -.22, Z-2.6), (X+3.85, -.22, Z-2.6), (X+3.85, -.22, Z+2.95), (X-3.85, -.22, Z+2.95)], [(0, 1, 2, 3)], 'mailles')
    # ourlet de l'ouverture : blanchi devant, là où l'on tire la carotte
    cintre('Ourlet', [(X-4, -.15, Z+3.0), (X-4, -4.0, Z+2.62), (X-2.2, -4.05, Z+2.6)], .24, 'fer_blanc', 6)
    cintre('Ourlet_blanchi', [(X-2.3, -4.05, Z+2.6), (X+1.9, -4.05, Z+2.55), (X+4, -4.0, Z+2.62), (X+4, -.15, Z+3.0)], .26, 'acier_poli', 6)
    # réparation : pièce de tôle vissée sur le fond percé
    piece = plat('Piece', [(X+.9, Z-2.0), (X+3.5, Z-1.85), (X+3.35, Z-.2), (X+1.05, Z-.45)], -4.1, .16, 'tole', .04)
    for x, z in ((1.3, -1.65), (3.1, -.55)): vis((X+x, -4.18, Z+z), -UY, .22, 'acier', 'fendue', rondelle=False)
    # trois points frappés au poinçon
    with groupe(avant):
        trait('Pli_blanc', [(X-3.6, Z+2.15), (X-.8, Z+2.05), (X+1.4, Z+2.2), (X+3.4, Z+2.1)], -4.02, .11, 'acier_poli')
        for x, z in ((-2.2, .65), (-2.75, -.3), (-1.65, -.3)): aplat('Point', rond(X+x, Z+z, .27), -4.03, 'trou')
BAL3 = pivot('ballant_carotte', (X+.3, -2.1, Z-1.8), P3, (0, 1, 0))
with pris(BAL3):
    # la carotte : talon de canal scié, limé d'une face
    d = V3((.42, -.08, 1)).normalized(); o = V3((X-.4, -2.1, Z-2.88))
    carotte = tour('Carotte', [(0, 0), (1.35, .1), (1.5, 2.6), (1.15, 3.9), (.95, 5.8), (1.25, 6.6), (1.2, 7.1), (0, 7.15)], repere(o, d), 'bronze', 8, mod=lambda a, k: .07*np.sin(3*a+k)-.28*((np.cos(a+1.9) > .55) & (k > 3)))
    with groupe(carotte): tour('Trait_de_scie', [(.9, 7.12), (.85, 7.26), (0, 7.28)], repere(o, d), 'laiton', 9)

# ================= 4. ceinture des Souffleurs : mousqueton vide, trois points de craie jaune de 25 mm
X, Z = -3.0, 10.0
P4 = marque('mousqueton', (X, 0, Z))
with pris(P4):
    sangle = plat('Sangle', [(X-6.5, Z-2.9), (X+6.5, Z-2.9), (X+6.5, Z+2.9), (X-6.5, Z+2.9)], -.2, .34, 'mailles', .08)
    for s in (-1, 1):
        cintre('Lisiere', [(X-6.5, -.3, Z+s*2.85), (X+6.5, -.3, Z+s*2.85)], .2, 'fer_noir', 5)
        boite('Mord', (X+s*6.45, -.3, Z), (.9, .6, 6.3), 'tole', .12, sans='+y')
        for t in (-1, 1): rivet(X+s*6.45, -.6, Z+t*1.9, .28, 'bronze' if (s, t) != (1, -1) else 'acier')
    # trois points en triangle, à la craie : bord gras, grain qui accroche les mailles
    with groupe(sangle):
        for x, z in ((-3.9, 1.22), (-5.0, -1.22), (-2.3, -1.3)):
            tache('Craie', X+x, Z+z, .98, .98, -.383-rg.uniform(0, .004), 'peinture_creme', 11, .16, rg.uniform(0, 1))
            for k in range(6):                                       # coups de craie en travers, qui débordent
                w = -1.1+k*.44+rg.uniform(-.08, .08); h = math.sqrt(max(1.3-w*w, .12))*rg.uniform(.85, 1.12); c, sn = math.cos(.6), math.sin(.6)
                trait('Hachure', [(X+x+c*u-sn*w, Z+z+sn*u+c*w) for u in (-h, 0, h+rg.uniform(-.1, .2))], -.39-.001*k, rg.uniform(.22, .34), 'peinture_creme')
            for k in range(3):
                a = rg.uniform(0, 6.28); tache('Grain', X+x+1.5*math.cos(a), Z+z+1.5*math.sin(a), .12, .1, -.38, 'peinture_creme', 4)
    # passant de tôle et sa chape
    boite('Passant', (X+2.9, -.55, Z+.2), (2.6, .35, 6.6), 'fer_noir', .14, sans='+y')
    for t in (-1, 1): boite('Retour', (X+2.9, -.25, Z+.2+t*3.2), (2.6, .7, .35), 'fer_noir', .1, sans='+y')
    for t in (2.1, -.3): vis((X+2.9, -.73, Z+t), -UY, .36, 'acier', 'carree' if t > 0 else 'fendue', rondelle=False)
    boite('Chape', (X+2.9, -1.0, Z-2.2), (1.7, .9, 1.3), 'fer_noir', .18)
    barre('Axe_chape', (X+1.9, -1.2, Z-2.55), (X+3.9, -1.2, Z-2.55), .22, 'acier', n=5)
BAL4 = pivot('ballant_mousqueton', (X+2.9, -1.2, Z-2.55), P4, (1, 0, 0))
with pris(BAL4):
    x, y = X+2.9, -1.2
    cintre('Emerillon', [(x+.62*math.sin(a), y, Z-3.2+.72*math.cos(a)) for a in np.linspace(0, 2*math.pi, 9)[:-1]], .2, 'acier', 5, ferme=True)
    pt = lambda u, w: (x+u, y, Z+w)
    cintre('Corps', [pt(1.25, -5.0), pt(.9, -4.1), pt(.1, -3.7), pt(-.9, -3.95), pt(-1.55, -4.8), pt(-1.75, -6.4), pt(-1.55, -8.8), pt(-1.05, -9.75), pt(-.2, -10.15)], .42, 'acier', 6)
    cintre('Gorge_usee', [pt(-.25, -10.14), pt(.55, -10.05), pt(1.2, -9.45), pt(1.35, -8.55)], .36, 'acier_poli', 5)   # creusée par l'outil qui n'y est plus
    cintre('Bec', [pt(1.35, -8.6), pt(1.0, -8.25), pt(1.15, -7.85)], .24, 'acier_poli', 4)
    cintre('Doigt', [pt(1.3, -5.0), pt(.98, -8.4)], .26, 'bronze', 5)
    barre('Charniere', (x+1.27, y-.55, Z-5.05), (x+1.27, y+.55, Z-5.05), .34, 'fer_noir', n=8)
    rivet(x+1.27, y-.55, Z-5.05, .28, 'laiton')
    cintre('Ressort', [(x+1.27+.34*math.cos(a), y+.34*math.sin(a), Z-4.75-a*.03) for a in np.linspace(0, 16, 17)], .07, 'acier_poli', 3)

# ================= 5. goupille de rechange des Insolvables, plantée dans une patte d'épaule
X, Z = 10.0, 9.0
P5 = marque('goupille', (X, 0, Z))
with pris(P5):
    plat('Semelle', [(X-1.9, Z-2.0), (X+1.9, Z-2.0), (X+1.9, Z+.9), (X+1.2, Z+1.5), (X-1.2, Z+1.5), (X-1.9, Z+.9)], -.18, .36, 'tole_rouillee', .08)
    rivet(X-1.2, -.36, Z-1.2, .34, 'bronze'); vis((X+1.2, -.36, Z-1.25), -UY, .32, 'acier', 'fendue', rondelle=False)
    plaque('Patte', [[(-1.3, 0), (1.3, 0), (1.3, 1.7), (.75, 2.35), (-.75, 2.35), (-1.3, 1.7)], cercle(0, 1.35, .54, 8)], .5, base3((X, -.25, Z), UX, UZ)@Matrix.Rotation(math.pi, 4, 'X'), 'fer_noir', 0.)
    for s in (-1, 1): maillage('Gousset', [(X+s*1.25, -.3, Z-.02), (X+s*1.25, -1.9, Z-.02), (X+s*1.25, -.3, Z-1.3)], [(0, 1, 2) if s < 0 else (0, 2, 1)], 'fer_noir', lisse=10.)
    tour('Frottement', [(.95, 0), (.9, .04), (.64, .04), (.62, 0)], repere((X, -1.6, Z+.25), UZ), 'acier_poli', 7)
BAL5 = pivot('ballant_goupille', (X, -1.6, Z+.3), P5, (0, 1, 0))
with pris(BAL5):
    y = -1.6
    q = lambda u, w: (X+u, y, Z+w)
    boucle = [q(1.35*math.sin(a), 2.55+1.45*math.cos(a)) for a in np.linspace(-2.75, 2.75, 11)]
    cintre('Jambe_a', [q(-.27, -3.4), q(-.27, .6)]+boucle+[q(.27, .6), q(.27, -1.0)], .28, 'acier', 5)
    cintre('Jambe_b', [q(.27, -.95), q(.33, -1.7), q(.95, -2.6), q(2.0, -3.1)], .28, 'acier', 5)       # ouverte à la pince, déjà servie
    cintre('Polissage', [boucle[i] for i in range(2, 6)], .295, 'acier_poli', 5)

# ================= 6. fiche à encoches de l'Ordre : 180 x 80, quarante trous au bord haut, dans une pince de dos
X, Z = 17.0, 30.0
P6 = marque('fiche', (X, 0, Z-3.0))
with pris(P6):
    boite('Platine', (X, -.15, Z-3.6), (5.0, .3, 3.4), 'fer_noir', .1, sans='+y')
    for s, m in ((-1, 'acier'), (1, 'bronze')): vis((X+s*1.9, -.3, Z-4.6), -UY, .34, m, rondelle=False)
    boite('Cale', (X, -.4, Z-3.3), (4.2, .3, 1.8), 'fer_noir', .08)
BAL6 = pivot('ballant_fiche', (X, -.62, Z-3.0), P6, (0, 1, 0))
with pris(BAL6):
    ouvertes = {3, 4, 11, 17, 26, 27, 33}; bouchee = 21
    haut = Z+4.0; xi = lambda i: X-8.19+.42*i; contour = [(X-9.0, Z-4.0), (X+9.0, Z-4.0), (X+9.0, haut-1.5), (X+7.7, haut)]
    for i in sorted(ouvertes, reverse=True):                         # encoche : le trou rouvert jusqu'au bord
        x = xi(i); contour += [(x+.16, haut), (x+.16, haut-.55), (x+.09, haut-.66), (x-.09, haut-.66), (x-.16, haut-.55), (x-.16, haut)]
    contour += [(X-8.55, haut), (X-9.0, haut-.45)]
    trous = [rond(xi(i), haut-.45, .16, 4) for i in range(40) if i not in ouvertes and xi(i) < X+7.6]
    carte = feuillard('Fiche', [contour, *trous], -.69, .1, 'fer_blanc')
    with groupe(carte):
        aplat('Etain', rond(xi(bouchee), haut-.45, .25, 9), -.697, 'zinc')
        # coin corné à force de piles : il revient vers l'avant
        maillage('Coin_corne', [(X+9.0, -.66, haut-1.5), (X+7.7, -.66, haut), (X+7.85, -1.35, haut-1.55)], [(0, 1, 2)], 'fer_blanc', lisse=10.)
        F = -.697
        grave('7-3908', X-3.6, F-.008, Z+1.55, 1.25)
        for z, x0, x1 in ((.25, -8.1, 1.2), (-.55, -8.1, -1.4), (.25, 2.6, 8.1), (-.55, 2.6, 6.4), (-1.35, 2.6, 7.6)):
            trait('Reglure', [(X+x0, Z+z), (X+x1, Z+z)], F, .09, 'encre')
        for x, z in ((3.1, .7), (4.3, .7), (6.6, -.1), (-6.8, -.1), (-4.1, -.1), (3.6, -.9)): aplat('Frappe', [(X+x, Z+z), (X+x+.55, Z+z), (X+x+.55, Z+z+.5), (X+x, Z+z+.5)], F, 'encre')
        cintre('Cercle_rouge', [(X+6.0+1.25*math.cos(a), F, Z+2.0+.95*math.sin(a)) for a in np.linspace(.3, 6.6, 11)], .07, 'encre_rouge', 3)
        tache('Pouce', X+7.5, Z-2.9, .95, .75, F, 'tole', 9, .2)
with pris(P6):
    # mâchoire avant, sa charnière, son ressort et son levier poli
    machoire = plat('Machoire', [(X-2.6, Z-4.2), (X+2.6, Z-4.2), (X+2.6, Z-2.9), (X+2.1, Z-2.4), (X-2.1, Z-2.4), (X-2.6, Z-2.9)], -.86, .34, 'laiton_mat', .08)
    with groupe(machoire): grave('ORDRE', X, -1.035, Z-3.4, .8)
    for s in (-1, 1):
        boite('Oreille', (X+s*2.85, -.68, Z-4.25), (.45, 1.1, .9), 'fer_noir', .1)
        rivet(X+s*1.7, -1.03, Z-2.85, .24, 'acier')
    barre('Axe', (X-3.25, -.95, Z-4.3), (X+3.25, -.95, Z-4.3), .24, 'acier', n=5)
    cintre('Ressort_pince', [(X-1.5+a*.075, -.95+.42*math.sin(a), Z-4.3+.42*math.cos(a)) for a in np.linspace(0, 30, 20)], .085, 'acier_poli', 3)
    levier = plat('Levier', [(X-1.3, Z-5.9), (X+1.3, Z-5.9), (X+1.0, Z-4.35), (X-1.0, Z-4.35)], -1.15, .28, 'laiton_mat', .06)
    with groupe(levier): trait('Levier_poli', [(X-.9, Z-5.55), (X+.9, Z-5.55)], -1.29, .4, 'laiton')

# ================= 7. dent d'acier de la Commune : module 8, sciée d'une roue morte, pendue à la sangle
X, Z = 19.0, 11.0
P7 = marque('dent', (X, 0, Z))
with pris(P7):
    bande = plat('Sangle_dent', [(X-4.0, Z-1.2), (X+4.0, Z-1.2), (X+4.0, Z+1.2), (X-4.0, Z+1.2)], -.18, .32, 'toile', .08)
    for s in (-1, 1):
        boite('Mord', (X+s*3.85, -.27, Z), (.8, .54, 2.8), 'tole', .1, sans='+y'); rivet(X+s*3.85, -.54, Z, .3, 'bronze' if s < 0 else 'cuivre')
    with groupe(bande):
        for z in (-.75, .75): trait('Couture', [(X-3.3, Z+z), (X+3.3, Z+z)], -.342, .1, 'acier')
    boite('Chape_dent', (X, -.55, Z-.35), (1.3, .6, 1.5), 'fer_noir', .14)
    vis((X, -.85, Z-.05), -UY, .24, 'acier', rondelle=False)
BAL7 = pivot('ballant_dent', (X, -1.0, Z-.9), P7, (0, 1, 0))
with pris(BAL7):
    cintre('Manille', [(X+.2*math.sin(a), -1.0+.55*math.sin(a), Z-1.65+.95*math.cos(a)) for a in np.linspace(0, 2*math.pi, 9)[:-1]], .2, 'acier_poli', 5, ferme=True)
    z0 = Z-2.0                                                        # haut de la jante sciée
    # jante : sciée droit à gauche, cassée en dents de rupture à droite ; dent à développante vers le bas
    prof = [(-1.75, 0), (1.35, 0), (1.9, -.35), (1.55, -.6), (2.05, -.95), (1.65, -1.25), (1.0, -1.45),
            (.82, -1.65), (.70, -2.05), (.63, -2.45), (.53, -2.85), (.38, -3.22), (.28, -3.3), (-.28, -3.3), (-.38, -3.22),
            (-.53, -2.85), (-.63, -2.45), (-.70, -2.05), (-.82, -1.65), (-1.0, -1.45), (-1.75, -1.35)]
    dent = plat('Dent_M8', [(X+u, z0+w) for u, w in prof], -1.0, 1.5, 'acier', .16, [rond(X, z0-.55, .42, 8)])
    with groupe(dent):
        f = -1.757
        cintre('Flanc_poli', [(X-.93, -1.0, z0-1.5), (X-.77, -1.0, z0-1.85), (X-.66, -1.0, z0-2.25), (X-.57, -1.0, z0-2.65), (X-.44, -1.0, z0-3.05)], .1, 'acier_poli', 4)
        trait('Arete_polie', [(X-.62, z0-1.6), (X-.45, z0-2.4), (X-.22, z0-3.05)], f-.004, .2, 'acier_poli')
        aplat('Cassure', [(X+u, z0+w) for u, w in ((1.15, -.1), (1.72, -.38), (1.38, -.6), (1.86, -.93), (1.45, -1.18), (1.0, -1.25), (1.2, -.8), (.95, -.5))], f-.006, 'fonte')
        grave('M8', X-1.05, f-.008, z0-.55, .6)
        tache('Huile_noire', X+.15, z0-1.75, .42, .3, f-.008, 'bitume', 8, .3)

# ---------------- mouvement : ce qui pend ballotte et tinte
def repos(t):
    tourner(BAL2, y=5*onde(t), x=2.5*onde(t, 2, .2)); tourner(BAL3, z=4*max(0, onde(t, 2))**3)
    tourner(BAL4, x=5*onde(t, 1, .35)); tourner(BAL5, z=4*onde(t, 1, .55)); tourner(BAL6, z=.8*onde(t, 3)); tourner(BAL7, z=7*onde(t, 1, .1))
cycle('repos', 3.2, repos)
exporter(dict(titre='Insignes de corps', resume='sept marques portées, une par sous-objet, origine à la fixation',
              sous_objets=['plastron', 'premier_ecrou', 'poche_de_tole', 'mousqueton', 'goupille', 'fiche', 'dent'], fiche='docs/societe/fonderie/symboles-et-livrees.md'),
         au_sol=False, tolerer=('Plastron', 'Embase', 'Dos', 'Sangle', 'Semelle', 'Platine', 'Sangle_dent'))
