import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter; import bmesh
demarrer('bouche_purge', 'objet')
# Bouche à purge VIL-STRATE-CEN-03. Repère : cadre 114 x 74 x 4 cm, givre jusqu'à 120 x 80.
# Gauche : grille sur la fosse et sa rampe de soufflage. Droite : trappe (purgeur à flotteur, vanne) et manomètre (R-M08, R-M10).
rg = np.random.default_rng(217)
PENTE = lambda d: 1.1 + d*(2.9/2.8)                        # hauteur du chanfrein à d cm vers l'intérieur

def pave(nom, x0, x1, y0, y1, z0, z1, mat, a=0.):
    """pavé nu (12 triangles) pour ce qu'on ne voit qu'entre les barreaux"""
    c, s = math.cos(a), math.sin(a); cx, cy = (x0+x1)/2, (y0+y1)/2; V = []
    for z in (z0, z1):
        for x, y in ((x0,y0), (x1,y0), (x1,y1), (x0,y1)): V.append((cx+(x-cx)*c-(y-cy)*s, cy+(x-cx)*s+(y-cy)*c, z))
    return maillage(nom, V, [(3,2,1,0), (4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], mat, lisse=20.)
def pastille(nom, pts, z, ep, mat, ret=.25):
    """pièce rapportée mince à bord fuyant : contour (x,y), de z à z+ep"""
    n = len(pts); c = np.mean(pts, 0); V = [(x, y, z) for x, y in pts]
    for x, y in pts:
        v = np.array((x, y))-c; l = np.linalg.norm(v); q = c+v*max(0, l-ret)/max(l, 1e-6); V.append((q[0], q[1], z+ep))
    F = [(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)]+[tuple(range(n, 2*n))]
    return maillage(nom, V, F, mat, lisse=35.)
def trait(a, b, w, z, mat='acier', ep=.07):
    a, b = V3((a[0], a[1], 0)), V3((b[0], b[1], 0)); u = (b-a).normalized(); v = V3((-u.y, u.x, 0))*w/2
    return pastille('Trait', [(a-v).to_2d(), (b-v*.4).to_2d(), (b+v*.4).to_2d(), (a+v).to_2d()], z-.02, ep, mat, .02)
def tete(p, r, fendue=False, a=0., mat='acier', rond=False):
    """tête de vis noyée dans le sol : basse, carrée ou fendue (K-M05)"""
    x, y, z = p
    def prisme(nom, n, r0, r1, z0, z1, da, m):
        V = [(x+q*math.cos(a+da+k*2*math.pi/n), y+q*math.sin(a+da+k*2*math.pi/n), h) for q, h in ((r0, z0), (r1, z1)) for k in range(n)]
        maillage(nom, V, [(k, (k+1) % n, (k+1) % n+n, k+n) for k in range(n)]+[tuple(range(n, 2*n))], m, lisse=25.)
    if rond: prisme('Rondelle', 6, r*1.55, r*1.4, z-.08, z+r*.24, 0, 'fer_noir')
    if fendue: prisme('Tete', 8, r*1.12, r*.8, z, z+r*.55, .39, mat); maillage('Fente', [(x+u*math.cos(a)-v*math.sin(a), y+u*math.sin(a)+v*math.cos(a), z+h) for u, v, h in ((-r*.8,-r*.15,r*.57), (r*.8,-r*.15,r*.57), (r*.8,r*.15,r*.57), (-r*.8,r*.15,r*.57), (-r*.6,0,r*.3), (r*.6,0,r*.3))], [(0,1,5,4), (2,3,4,5)], 'trou')
    else: prisme('Tete', 4, r*1.2, r*.92, z, z+r*.72, .785, mat)
def cyl(nom, a, b, r, mat, n=6):
    a, b = V3(a), V3(b); L = (b-a).length
    o = maillage(nom, [(r*math.cos(k*2*math.pi/n), r*math.sin(k*2*math.pi/n), z) for z in (0, L) for k in range(n)], [(k, (k+1) % n, (k+1) % n+n, k+n) for k in range(n)]+[tuple(range(n-1, -1, -1)), tuple(range(n, 2*n))], mat, lisse=50.)
    o.matrix_world = repere(a, b-a); return o
def grave(txt, Mx, h, mat='encre'):
    """gravure à plat : une seule face, sans épaisseur"""
    o = texte(txt, Mx, h, mat); o.data.extrude = 0; o.data.fill_mode = 'FRONT'; o.data.resolution_u = 1; return o
def fondre(piece, gravures):
    """une gravure fait corps avec la pièce qui la porte"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); mats = list(piece.data.materials); bm = bmesh.new(); bm.from_mesh(piece.data)
    for t in gravures:
        me = bpy.data.meshes.new_from_object(t.evaluated_get(dg), depsgraph=dg); me.transform(piece.matrix_world.inverted()@t.matrix_world); m = t.data.materials[0]
        if m not in mats: mats.append(m); piece.data.materials.append(m)
        for f in me.polygons: f.material_index = mats.index(m)
        bm.from_mesh(me); bpy.data.meshes.remove(me); bpy.data.objects.remove(t)
    bm.to_mesh(piece.data); bm.free()
def plaquette(p, lignes, w, h, mat):
    o = pastille('Plaquette', [(p[0]-w/2, p[1]-h/2), (p[0]+w/2, p[1]-h/2), (p[0]+w/2, p[1]+h/2), (p[0]-w/2, p[1]+h/2)], p[2]-.08, .2, mat, .12); k = len(lignes)
    fondre(o, [grave(t, Matrix.Translation((p[0], p[1]+h*(.5-(i+.5)/k)*.82, p[2]+.14)), t_h) for i, (t, t_h) in enumerate(lignes)])
    for sx in (-1,1): tete((p[0]+sx*(w/2-.55), p[1], p[2]+.08), .26, True, .4+sx)

# ---------------- cadre de fonte : chanfrein extérieur, feuillure de 2 cm pour les barreaux
def contour(w, h, r, k=5):
    P = []
    for sx, sy, a0 in ((1,1,0), (-1,1,90), (-1,-1,180), (1,-1,270)):
        for a in np.radians(np.linspace(a0, a0+90, k)): P.append((sx*(w/2-r)+r*math.cos(a), sy*(h/2-r)+r*math.sin(a), 0))
    return P
CADRE = balayage('Cadre', contour(114, 74, 9.5), [(0,0), (0,1.1), (-2.55,3.75), (-3.0,4.0), (-6.7,4.0), (-7,3.7), (-7,2.0), (-8.2,2.0), (-8.2,0)], 'fonte', ferme=True)
boite('Traverse_cadre', (26, 0, 2.0), (4, 58.6, 4.0), 'fonte', .3)

# ---------------- fosse : fond mouillé, chemise de brique, rampe de soufflage perforée
pave('Fond', -49.5, 49.5, -29.5, 29.5, 0, .35, 'bitume')
for sy in (-1,1):
    x = -48.8
    while x < 23:
        l = min(float(rg.uniform(8.5, 11.5)), 24-x); pave('Brique', x, x+l-.45, sy*28.9-1.3, sy*28.9+.3, .2, 1.75+float(rg.uniform(-.12, .12)), 'brique', float(rg.uniform(-.02, .02))); x += l
y = -27.3
while y < 26: pave('Brique_b', -48.9, -47.2, y, y+8.6, .2, 1.7+float(rg.uniform(-.15, .12)), 'brique'); y += 9.1
for y in (-15, 15): pave('Entretoise', -49.2, 24.6, y-.7, y+.7, .2, 2.05, 'fonte')
ZR = 1.15
cyl('Rampe', (-43, 3, ZR), (24.4, 3, ZR), .95, 'cuivre', 8); cyl('Bouchon', (-45.2, 3, ZR), (-42.6, 3, ZR), 1.15, 'bronze', 4)
for x, l in ((-33, 19), (-13, 22), (8, 20)):
    for s in (-1, 1):
        cyl('Antenne', (x, 3, ZR), (x+4.5, 3+s*l*.8, ZR-.1), .6, 'cuivre', 5)
def event(x, y, z): maillage('Event', [(x+.45*math.cos(a), y+.45*math.sin(a), z+.03) for a in np.arange(6)*np.pi/3]+[(x, y, z-.25)], [(k, (k+1) % 6, 6) for k in range(6)], 'trou')
for x in np.arange(-39, 22, 6.1): event(float(x)+1.3, 3, ZR+.97)
collier((23, 3, ZR), (1,0,0), .98, 'laiton')
# dépôt de tartre et glaçons dans les coins froids de la fosse
for cx, cy, r in ((-44, -24, 4.2), (-45, 22, 3.2), (19, -25, 2.8)):
    pastille('Glace', [(cx+r*(1+.35*float(rg.uniform(-1,1)))*math.cos(a), cy+r*(.8+.3*float(rg.uniform(-1,1)))*math.sin(a)) for a in np.arange(9)*2*np.pi/9], .3, .55, 'porcelaine', 1.0)

# ---------------- grille : 13 barreaux de 30, polis là où les semelles traversent en biais
XB = [-48.0+2.5+1.5+i*5.5 for i in range(13)]
def bande(x, y0, y1, w, z, mat, nom='Poli'):
    l = y1-y0
    pastille(nom, [(x-w*.22, y0), (x+w*.28, y0+.4), (x+w/2, y0+l*.16), (x+w/2, y1-l*.2), (x+w*.2, y1-.3), (x-w*.3, y1), (x-w/2, y1-l*.14), (x-w/2, y0+l*.2)], z, .08, mat, .12)
ROMPU = 9
for i, x in enumerate(XB):
    u = (x+12)/40.; h = 26*math.sqrt(max(0, 1-u*u)); cy = .32*(x+12)
    if i == ROMPU: continue
    dz = float(rg.uniform(-.08, .04)); S6 = ((-1.3,2.0), (1.3,2.0), (1.5,3.2), (.95,3.7), (-.95,3.7), (-1.5,3.2))
    maillage('Barreau', [(x+dx, y, z+dz) for y in (-29.7, 29.7) for dx, z in S6], [(k, k+6, (k+1) % 6+6, (k+1) % 6) for k in range(6)]+[(0,1,2,3,4,5), (11,10,9,8,7,6)], 'fonte', lisse=40.)
    if h > 5: bande(x+float(rg.uniform(-.2,.2)), max(-27.5, cy-h), min(27.5, cy+h), 2.15, 3.68+dz, 'acier_poli')
    else: bande(x, cy-6, cy+5, 1.2, 3.68+dz, 'acier')
# le barreau rompu : les deux moignons restés dans la feuillure, et un carré d'acier bridé par-dessus
xr = XB[ROMPU]
for s, L in ((-1, 9.5), (1, 6.0)):
    V = [(xr+dx, s*29.7, z) for dx, z in ((-1.5,2.0), (1.5,2.0), (1.5,3.7), (-1.5,3.7))]+[(xr+dx, s*(29.7-L-d), z) for (dx, z), d in zip(((-1.5,2.0), (1.5,2.0), (1.5,3.7), (-1.5,3.7)), (1.6, -.8, .5, 2.4))]
    F = [(0,1,2,3), (7,6,5,4), (0,4,5,1), (1,5,6,2), (2,6,7,3), (3,7,4,0)]; maillage('Moignon', V, F if s < 0 else [f[::-1] for f in F], 'tole_rouillee', lisse=20.)
boite('Barre_greffee', (0, 0, 0), (2.8, 66.5, 1.3), 'peinture_rouge', .25, Mx=Matrix.Translation((xr+.25, 0, 3.75))@Matrix.Rotation(math.radians(1.1), 4, 'Z'))
for y, a in ((-32.6, .12), (32.6, -.09)):
    x = xr+.25-y*math.tan(math.radians(1.1))
    boite('Bride_barre', (0,0,0), (8.2, 4.0, .5), 'tole', .15, Mx=Matrix.Translation((x, y, 4.35))@Matrix.Rotation(a, 4, 'Z'))
    boite('Cavalier', (x, y, 4.2), (3.2, 3.2, .75), 'acier', .2)
    tete((x-2.7, y+.3*a*9, 4.58), .62, False, .4); tete((x+2.75, y-.3*a*9, 4.58), .55, y > 0, 1.1, 'laiton_mat')
# ---------------- côté trappe : purgeur à flotteur, vanne d'isolement (visibles trappe levée)
C = (38.5, -17, 0)
tour('Purgeur', [(7.6,.2), (7.6,1.35), (7.3,1.65), (6.4,1.7), (6.4,2.1), (6.1,2.25), (2.2,2.45), (1.9,2.75), (0,2.75)], repere(C, UZ), 'bronze', 12)
for k in range(5): a = k*2*math.pi/5+.35; tete((C[0]+5.0*math.cos(a), C[1]+5.0*math.sin(a), 2.28), .5, k == 3, a)
cyl('Conduite_amont', (38.5, -10, 1.25), (38.5, 9.5, 1.25), 1.15, 'cuivre', 8)
cyl('Conduite_aval', (32, -17, 1.25), (26, -17, 1.25), 1.15, 'cuivre', 8)
cyl('Coude_a', (24.6, -17, 1.2), (19.2, -17, 1.2), .95, 'cuivre'); cyl('Coude_b', (20, -17.6, 1.2), (20, 3, 1.2), .95, 'cuivre')
cyl('Piquage', (38.5, 8.5, 1.25), (38.5, 30, 1.25), 1.5, 'fonte', 8)
boite('Corps_vanne', (38.5, -1, 1.3), (5.4, 6.4, 2.2), 'bronze', .6); cyl('Raccord', (38.5, -5.6, 1.25), (38.5, -3.9, 1.25), 1.7, 'laiton'); cyl('Raccord', (38.5, 1.9, 1.25), (38.5, 3.6, 1.25), 1.7, 'laiton')
cyl('Presse_etoupe', (38.5, -1, 2.3), (38.5, -1, 2.8), 1.7, 'laiton')
boite('Carre_manoeuvre', (38.5, -1, 2.95), (1.5, 1.5, .5), 'acier_poli', .12)
for s in (-1,1): trait((38.5+s*2.25, -1-s*1.8), (38.5+s*2.25, -1+s*1.8), .55, 2.42, 'peinture_rouge', .14)

# ---------------- trappe basculante : charnière côté droit, poignée noyée, tôle à boutons
PT = pivot('trappe', (49.0, -10, 3.75), axe=UY, x=UX)          # Z local = +Y monde
for y in (-22, 2):
    for dy in (-3.2, 3.2): cyl('Noeud_fixe', (49.0, y+dy-1.5, 3.75), (49.0, y+dy+1.5, 3.75), .85, 'fer_noir'); pave('Patte_fixe', 49.0, 51.2, y+dy-1.5, y+dy+1.5, 3.4, 4.2, 'fer_noir')
    cyl('Axe', (49.0, y-5.4, 3.75), (49.0, y+5.4, 3.75), .34, 'acier_poli', 5)
for y in (-26, 6): pave('Appui_trappe', 27.6, 29.8, y-1.5, y+1.5, 2.2, 2.95, 'fonte')
trappe = []
def T(o): trappe.append(o); return o
T(plaque('Trappe', [rectangle(20.2, 38, 1.0, 38.5, -10), rectangle(2.6, 8.4, 1.2, 31.6, -10)], 1.0, Matrix.Translation((0,0,3.4)), 'plaque_sol', .18))
avant = set(bpy.context.scene.objects)
for y in (-22, 2): cyl('Noeud_trappe', (49.0, y-1.55, 3.75), (49.0, y+1.55, 3.75), .83, 'tole'); pave('Patte_trappe', 45.4, 49.0, y-1.5, y+1.5, 3.7, 4.12, 'tole'); tete((46.6, y, 4.1), .45, True, .3)
pave('Creux', 30.1, 33.1, -14.4, -5.6, 2.55, 2.9, 'fer_noir'); cyl('Anse', (31.9, -14.8, 3.45), (31.9, -5.2, 3.45), .48, 'acier_poli')
# boutons antidérapants, rabotés au milieu
def bouton(x, y, h):
    pastille('Bouton', [(x+1.5, y), (x, y+.8), (x-1.5, y), (x, y-.8)] if (int(x*7+y*3) % 2) else [(x+.8, y), (x, y+1.5), (x-.8, y), (x, y-1.5)], 3.86, h*.5, 'tole', .7)
for j, y in enumerate(np.arange(-26, 8, 3.7)):
    for i, x in enumerate((31.0, 34.6, 38.2, 41.8, 45.4)):
        x += 1.7*(j % 2)
        if x > 46.5 or (x < 34.5 and -17 < y < -3) or (32.5 < x and -18.5 < y < -1.5) or (x > 44 and (abs(y+22) < 3.5 or abs(y-2) < 3.5)): continue
        bouton(float(x), float(y), .34 if (x-38)**2+(y+10)**2 > 200 else .18)
plaquette((40.6, -10, 3.97), [('ELLE TOUSSE.', 1.55), ('RECULEZ.', 1.55), ('4-0217', .9)], 13.6, 7.6, 'laiton')
tete((30.6, -26.8, 3.9), .62, True, .9); tete((46.8, -26.8, 3.9), .62, True, -.3); tete((30.6, 6.8, 3.9), .75, False, .25, 'laiton_mat')
tour('Trou_vis', [(.8,0), (0,.05)], repere((46.6, 6.8, 3.9), UZ), 'trou', 8)          # la quatrième vis manque
trappe += [o for o in set(bpy.context.scene.objects)-avant if o.type != 'EMPTY']
attacher(trappe, PT)
cycle('ouvre', 2.2, lambda t: tourner(PT, z=-105*(t*t*(3-2*t))+4*math.sin(math.pi*max(0, t-.75)*4)), boucle=False)

# ---------------- manomètre sous verre et soupape, sur la platine fixe (R-M10)
MX, MY = 38.6, 21.4
plaque('Platine', [rectangle(20.4, 19.0, .6, MX, 19.6), [(MX+4.95*math.cos(a), MY+4.95*math.sin(a)) for a in np.linspace(0, 2*np.pi, 14, endpoint=False)]], .9, Matrix.Translation((0,0,3.45)), 'tole', .15)
cyl('Siege_mano', (MX, MY, .2), (MX, MY, 2.0), 2.4, 'bronze', 8)
tour('Boitier', [(5.2,1.8), (5.2,3.0), (4.7,3.2), (4.55,2.5), (0,2.5)], repere((MX,MY,0), UZ), 'laiton', 14)
EM = tour('Email', [(4.62,2.45), (4.4,2.62), (0,2.62)], repere((MX,MY,0), UZ), 'email_blanc', 14)
TRAITS = []
def rayon(a, r0, r1, w, m, z=2.635):
    c, s = math.cos(a), math.sin(a); TRAITS.append(maillage('Trait_cadran', [(MX+r*c-w*q*s, MY+r*s+w*q*c, z) for r, q in ((r0,1), (r0,-1), (r1,-1), (r1,1))], [(0,1,2,3)], m))
ang = lambda v: math.radians(225-270*v/16)                                  # 0 à 16 bar, rouge au-dessus de 10
for v in range(17): rayon(ang(v), 3.0 if v % 5 == 0 else 3.4, 4.0, .13 if v % 5 == 0 else .07, 'encre_rouge' if v > 10 else 'encre')
for v in range(10, 16): rayon(ang(v+.5), 4.05, 4.35, .42, 'encre_rouge')
aig = maillage('Aiguille', [(-1.2,-.38,0), (3.9,0,0), (-1.2,.38,0)], [(0,1,2)], 'encre'); aig.matrix_world = Matrix.Translation((MX,MY,2.76))@Matrix.Rotation(ang(10), 4, 'Z'); oscillant(aig, .05, 2.3)
cyl('Moyeu_aiguille', (MX, MY, 2.6), (MX, MY, 2.95), .42, 'laiton')
fondre(EM, TRAITS+[grave('BAR', Matrix.Translation((MX, MY-2.0, 2.65)), 1.0)])
tour('Verre', [(4.62,3.05), (3.0,3.65), (0,3.85)], repere((MX,MY,0), UZ), 'verre', 14)
tour('Lunette', [(5.9,3.8), (5.9,4.3), (5.45,4.6), (4.75,4.55), (4.55,3.0)], repere((MX,MY,0), UZ), 'laiton', 14)
for dx in (-3.1, 3.1): cyl('Garde', (MX+dx, 16.5, 4.5), (MX+dx, 26.3, 4.5), .27, 'acier_poli', 5)
for k in range(4): a = math.pi/4+k*math.pi/2; tete((MX+7.1*math.cos(a), MY+6.6*math.sin(a), 3.9), .48, k % 2 == 0, a)
tour('Soupape', [(1.9,0), (1.9,.3), (1.35,.4), (1.35,.85), (.9,1.05), (0,1.08)], repere((31.0,13.2,3.88), UZ), 'bronze', 8)
trait((30.3, 13.2), (31.7, 13.2), .28, 4.96, 'trou', .05)
plaquette((40.6, 13.0, 3.95), [('JET CONTINU :', 1.15), ('LE QUARTIER PAIE', 1.15)], 13.2, 3.9, 'laiton_mat')

# ---------------- ce que le geste laisse sur le cadre
# quatre places assises : la fonte y est polie par les plaques de hanche
def usure(cx, cy, a, L, w):
    """deux plages rondes, une par plaque de hanche"""
    c, s = math.cos(a), math.sin(a)
    for k, P in ((-1, [(-4.6,0), (-2.4,-1.25), (1.8,-1.05), (3.9,.1), (1.2,1.3), (-3.1,.95)]), (1, [(-3.3,.15), (-1.6,-1.0), (2.9,-1.25), (4.4,-.2), (2.2,1.05), (-1.9,1.25)])):
        o = k*L*.27; pastille('Assise_polie', [(cx+(o+x*L/19)*c-y*w/2.8*s, cy+(o+x*L/19)*s+y*w/2.8*c) for x, y in P], 3.955, .08, 'acier', .2)
PLACES = [(-17, -32.4, 0), (8, 32.4, 0), (-52.3, 5, math.pi/2), (52.3, -9, math.pi/2)]
for x, y, a in PLACES: usure(x, y, a, 17, 2.4)
# vis d'ancrage au sol
for k, (x, y) in enumerate(((-33,-32.5), (-1,-32.5), (48.5,-32.3), (49.5,32.3), (-27,32.5), (-49.5,32.3), (-52.4,-16), (-52.4,22), (52.4,14))):
    tete((x, y, 3.98), .85 if k != 1 else .65, k in (1, 6), .3*k, 'acier' if k != 4 else 'laiton_mat', rond=k in (0, 4))
# coin fendu au gel, cerclé d'une plaque rapportée
CC = V3((-47.5, -27.5, 0)); A0 = math.radians(221)
F4 = []
for r, da, w in ((9.45,0,.18), (8.3,.05,.3), (6.5,-.03,.26), (5.0,.09,.22), (3.6,.02,.16), (2.9,.12,.04)):
    d = 9.5-r; z = 1.1+d*(2.9/2.8) if d < 3 else 4.0; u = V3((math.cos(A0+da), math.sin(A0+da), 0)); v = V3((-u.y, u.x, 0)); p = CC+u*r+UZ*(z+.06); F4 += [p-v*w, p+v*w]
maillage('Fissure', F4, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(5)], 'trou')
u = V3((math.cos(A0), math.sin(A0), 0)); M_ = Matrix.Translation(CC+u*4.6+UZ*4.2)@Matrix.Rotation(A0+math.pi/2, 4, 'Z')
plaque('Cerce_coin', [[(-5.6,-1.5), (-4.6,-1.9), (4.7,-1.8), (5.7,-.8), (5.3,1.6), (-4.9,1.9), (-5.8,.8)]], .5, M_, 'tole_rouillee', .12)
for k, (dx, dy) in enumerate(((-4.0,.75), (-3.7,-.8), (3.9,-.65), (4.1,.75))):
    q = M_@V3((dx, dy, .24)); tete((q.x, q.y, q.z), (.62, .46, .68, .52)[k], k % 2 == 1, .5+k, ('acier','acier','laiton_mat','acier')[k])
# paris sur le souffle : bâtons gravés au burin et mise de boulons
for g, x0 in enumerate((2.0, 7.6, 13.0)):
    for k in range(4 if g < 2 else 2): trait((x0+k*.95, -34.0+.12*k), (x0+k*.95+.25, -31.1), .28, 4.0)
    if g < 2: trait((x0-.6, -33.3), (x0+3.5, -31.8), .28, 4.02)
def boulon(x, y, a):
    u = V3((math.cos(a), math.sin(a), 0)); p = V3((x, y, 4.45)); cyl('Tige_boulon', p-u*1.3, p+u*.9, .5, 'acier', 5); cyl('Tete_boulon', p+u*.8, p+u*1.45, .57, 'laiton_mat')
for x, y, a in ((19.5,-32.9,.3), (21.6,-31.9,1.9), (22.4,-33.2,-.5)): boulon(x, y, a)
# numéro de pose barré au burin puis refrappé ; poinçon de fonderie
g1 = grave('186', Matrix.Translation((-33.5, 32.6, 4.03)), 2.7, 'acier'); trait((-36.3, 32.0), (-30.8, 33.4), .34, 4.02, 'trou', .09)
fondre(CADRE, [g1, grave('217', Matrix.Translation((-41.2, 32.6, 4.03)), 2.7, 'acier_poli')])
PO = tour('Poincon', [(1.75,0), (1.7,.14), (1.35,.14), (1.3,.03), (0,.03)], repere((33,32.4,3.98), UZ), 'acier', 8); fondre(PO, [grave('F4', Matrix.Translation((33, 32.4, 4.02)), 1.5, 'encre')])

# ---------------- givre : croûte mince en plaques sales, grenaille qui meurt sur le sol, rien là où l'on s'assied
P_ = np.array([p[:2] for p in contour(114, 74, 9.5, 8)]); P_ = np.r_[P_, P_[:1]]; D_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]; TOUR_ = float(D_[-1])
def bord(s):
    """point et normale sortante à l'abscisse s du tour du cadre"""
    q = np.array([np.interp((s+e) % TOUR_, D_, P_[:,k]) for e in (0,) for k in (0,1)])
    t = np.array([np.interp((s+.8) % TOUR_, D_, P_[:,k])-np.interp((s-.8) % TOUR_, D_, P_[:,k]) for k in (0,1)]); t /= np.linalg.norm(t)
    return q, np.array((t[1], -t[0])), t
def assis(q):
    f = 1.
    for x, y, a in PLACES: f = min(f, float(lisse01(8.0, 14.0, math.hypot(q[0]-x, q[1]-y))))
    return f
def froid(q): return .45+.55*float(lisse01(14, 40, math.hypot(q[0]+8, q[1]-3)))      # loin de la rampe chaude, le givre tient
GV, GF = [], []
def eclat(x, y, z, r, a, n=(0, 0)):
    """paillette : un triangle ; n donne la pente du support pour la coucher dessus"""
    b = len(GV)
    for k, q in enumerate((1.0, float(rg.uniform(.35, .7)), float(rg.uniform(.45, .9)))):
        t = a+k*2.1+float(rg.uniform(-.4, .4)); dx, dy = r*q*math.cos(t), r*q*math.sin(t)
        GV.append((x+dx, y+dy, z-(dx*n[0]+dy*n[1])*PENTE_K+(.07 if k == 0 else 0)))
    GF.append((b, b+1, b+2))
PENTE_K = 2.9/2.8
def borne(x, y): return max(-59.7, min(59.7, x)), max(-39.7, min(39.7, y))
# plaques de croûte : (début, longueur) en fraction du tour, avec des manques
for s0, L in ((.005,.085), (.11,.05), (.19,.115), (.335,.04), (.40,.10), (.53,.07), (.625,.12), (.775,.035), (.835,.085), (.945,.045)):
    s0 *= TOUR_; L *= TOUR_; k = max(4, int(L/2.3)); base = len(GV); ph = float(rg.uniform(0, 9))
    for i in range(k+1):
        sa = s0+L*i/k; q, nn, t = bord(sa); u = i/k; bout = min(1., u/.22, (1-u)/.22)**.6 if 0 < i < k else .04
        f = assis(q)*froid(q)*bout; c0, c1 = bruit(np.array([[sa*.13+ph, 0, 0], [sa*.31, 3+ph, 0]]), 7)
        dehors = .1+max(.05, .7+.7*c0+float(rg.uniform(-.5, .9 if i % 2 else .1)))*f; dedans = .02+max(.0, .5+1.0*c1+float(rg.uniform(-.35, .35)))*f
        h = 1.13*min(1., .3+.8*f*float(rg.uniform(.6, 1.1)))       # la croûte épouse le pied du cadre et mord le chanfrein
        haut = ((-dedans, PENTE(min(2.7, dedans))+.04), (.12, 1.2)) if h > .9 else ((.04, h), (.12+dehors*.3, h*.55))
        for off, z in haut+((max(dehors, .5+dehors*.4), .02),):
            p = q+nn*off; x, y = borne(*p); GV.append((x, y, z))
    GF.extend((base+i*3+j, base+i*3+j+1, base+(i+1)*3+j+1, base+(i+1)*3+j) for i in range(k) for j in range(2))
CROUTE = (len(GV), len(GF))
# grenaille au sol, de plus en plus rare vers le dehors
for _ in range(430):
    sa = float(rg.uniform(0, TOUR_)); q, nn, t = bord(sa); f = assis(q)*froid(q)
    if float(rg.uniform(0, 1)) > f: continue
    d = .1+3.8*float(rg.uniform(0, 1))**2.2; x, y = borne(*(q+nn*d))
    eclat(x, y, .06, float(rg.uniform(.22, .6))*(1-d*.12), float(rg.uniform(0, 6.3)))
# grains blancs sur la croûte et au pied du chanfrein, tout le tour
for _ in range(175):
    sa = float(rg.uniform(0, TOUR_)); q, nn, t = bord(sa)
    if float(rg.uniform(0, 1)) > assis(q)*froid(q)+.15 or assis(q) < .4: continue
    d = .1+2.4*float(rg.uniform(0, 1))**1.5; p = q-nn*d
    eclat(p[0], p[1], PENTE(d)-.01, float(rg.uniform(.2, .55)), float(rg.uniform(0, 6.3)), tuple(nn))
# cristaux remontés sur le chanfrein et le dessus, en grappes dans les coins froids
for sx, sy, m in ((-1,-1,1.), (-1,1,.9), (1,1,.6), (1,-1,.5)):
    q0 = np.array((sx*54.2, sy*34.2)); s0 = D_[int(np.argmin(np.linalg.norm(P_-q0, axis=1)))]
    for _ in range(int(34*m)):
        sa = s0+float(rg.normal(0, 6.5)); q, nn, t = bord(sa); d = .15+4.6*float(rg.uniform(0, 1))**1.8
        if assis(q) < .8: continue
        p = q-nn*d; eclat(p[0], p[1], (PENTE(d) if d < 2.8 else 4.0)+.04, float(rg.uniform(.18, .55))*(1.1-d*.12), float(rg.uniform(0, 6.3)), tuple(nn) if d < 2.8 else (0, 0))
# et sur les bouts de barreaux que personne ne foule
for i, lg in ((0,11), (1,7), (2,4), (3,3), (11,5), (12,10)):
    for s in (-1, 1):
        if (i, s) in ((2, 1), (11, -1)): continue
        for _ in range(int(lg*1.1)):
            d = lg*float(rg.uniform(0, 1))**1.6
            eclat(XB[i]+float(rg.uniform(-.8, .8))*(1-d/lg*.6), s*(29.3-d), 3.73, float(rg.uniform(.45, 1.25))*(1-d/lg*.55), float(rg.uniform(0, 6.3)))
givre = maillage('Givre', GV[:CROUTE[0]], GF[:CROUTE[1]], 'porcelaine', lisse=45.); givre['suie'] = .75
maillage('Grains_givre', GV[CROUTE[0]:], [tuple(k-CROUTE[0] for k in f) for f in GF[CROUTE[1]:]], 'porcelaine', lisse=12.)['suie'] = .35

# ---------------- jeu : souffle rythmé, places assises, interactions, collision
vapeur((-12, 3, 2.4), UZ, debit=2.2, taille=.45, vitesse=2.6, rythme=1/240)          # toutes les quatre minutes
vapeur((-30, -4, 2.4), (-.25,-.1,1), debit=.7, taille=.2, vitesse=1.4, rythme=1/240)
vapeur((-10, 0, 3.0), UZ, debit=.25, taille=.5, vitesse=.25, genre='chaleur')
for x, y in ((-17,-49), (8,49), (-70,5), (70,-9)):
    d = V3((-x if abs(x) > 60 else 0, -y if abs(y) > 45 else 0, 0)).normalized(); ancre('assise', (x, y, 0), d)
ancre('interaction', (31.9, -10, 4), (-1,0,0), action='ouvrir_trappe')
ancre('interaction', (38.5, -1, 3), (0,0,1), action='fermer_purge')
boite_col((0, 0, 2.0), (112, 72, 4.0))
exporter(dict(titre='Bouche à purge', resume='Grille de fonte sur une purge de Veine : elle tousse, souffle, et quatre endettés se chauffent autour.', fiche='docs/ville/strates/etage-de-cendre.md', periode_s=240), taille=(120, 80, 4))
