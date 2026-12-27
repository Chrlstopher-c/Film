# Le Crieur de carrefour (BES-FIX-CRIEUR), CRI-VII-0915. Mât de 5 m, l'avant regarde -Y.
# Silhouette : un chandelier à trois cornets (dont un remplacé par un tuyau de poêle) sur un mât, ventre rond à hauteur de gabarit.
# Masses : ventre rond au milieu, couronne en haut, soufflet pendu à droite, herse de neuf tuyaux à gauche, lecteur de cartes devant le pied.
# Énergie : 110 V par le câble sur porcelaine, barillet à l'arrière (30 h de régulation), porte-vent du soufflet aux tuyaux et à la voix.
# Geste : il prévient (galets qui grincent), tourne d'un tiers, crie ; la carte avance, les volets du ventre battent.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import random; rnd = random.Random(915)
demarrer('crieur', 'creature', tol=3.2)
LA, LM, CU, FN, FO, AC, BZ, VERT = 'laiton', 'laiton_mat', 'cuivre', 'fer_noir', 'fonte', 'acier_poli', 'bronze', 'peinture_verte'
TAU = 2*np.pi
# budget : la visserie sans rondelle, têtes à quatre pans (la pièce porte plus de 400 vis)
import meca as M_
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False):
    a, b_, c = r*.95, -r*.9, r*.95
    if r < .75:   # petite visserie : une pointe de quatre faces suffit
        o = maillage('Vis', [(-a,-a,0),(a,-a,0),(a,a,0),(-a,a,0),(0,0,c)], [(0,1,4),(1,2,4),(2,3,4),(3,0,4)], mat, lisse=30.)
        o.matrix_world = repere(p, n, (p[0]*7+p[2]*13) % 3.1); return
    o = maillage('Vis', [(-a,-a,b_),(a,-a,b_),(a,a,b_),(-a,a,b_),(-a*.8,-a*.8,c),(a*.8,-a*.8,c),(a*.8,a*.8,c),(-a*.8,a*.8,c)], [(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], mat, lisse=30.)
    o.matrix_world = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
M_.vis = vis
def _dents(m, z, trou=0., bras=0, moyeu=0., jante=0., **k):
    """denture à quatre points par dent : la forme se lit, le budget tient"""
    rp = m*z/2; ra = rp+m; rr = rp-1.16*m; g = math.pi/z
    L = [[(q_*math.cos(2*g*i+o), q_*math.sin(2*g*i+o)) for i in range(z) for q_, o in ((rr,-g*.68),(ra,-g*.27),(ra,g*.27),(rr,g*.68))]]
    if trou: L.append(cercle(0,0,trou*(.5 if m < .5 else 1),8))
    if bras:
        ro = jante or rr-2.2*m; ri = moyeu or max(trou*1.5, rp*.22); w_ = .07*rp+.25*m
        for i in range(bras):
            a0 = TAU*i/bras; a1 = a0+TAU/bras
            L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w_/ro, a1-w_/ro, 4)]+[(ri*math.cos(a), ri*math.sin(a)) for a in (a1-w_/ri, a0+w_/ri)])
    return L
M_._developpante = lambda m, z, **k: _dents(m, z, **{a: b for a, b in k.items() if a in ('trou','bras','moyeu','jante')})
_barre0 = barre
def barre(nom, a, b, r, mat, bv=.04, n=None):
    a, b = V3(a), V3(b); L = (b-a).length
    if r >= 1.7: return _barre0(nom, a, b, r, mat, bv, n)
    o = tour(nom, [(0,0),(r,0),(r,L),(0,L)], repere(a, b-a), mat, 5 if r < 1 else 6); o['lisse'] = 60.; return o
_boite0 = boite
def tourillon(p, axe, r, L, mat, n=4, gr=False):
    """moyeu à joues, deux chapeaux vissés"""
    p = V3(p); ax = V3(axe).normalized(); h = L/2
    tour('Moyeu', [(0,-h),(r*.7,-h),(r,-h*.6),(r,h*.6),(r*.7,h),(0,h)], repere(p, ax), mat, 12)
    for s_ in (1,-1): vis(p+ax*s_*h, ax*s_, r*.3)
_tuyau0 = tuyau
def tuyau(nom, pts, r, mat, lisse=True, rayons=None, n=None, bouts=True):
    return _tuyau0(nom, pts, r, mat, lisse, rayons, n or (5 if r < 2 else None), bouts)
class fin:
    """cercles fins pour les organes de précision (cadrans, iris, ampoules)"""
    def __enter__(s): s.t = R['tol']; R['tol'] = .15
    def __exit__(s, *a): R['tol'] = s.t
def boite(nom, centre, dims, mat, biseau=.1, Mx=None, sans=''):
    if biseau >= .5 and max(dims) > 5: return _boite0(nom, centre, dims, mat, biseau, Mx, sans)
    h = np.array(dims, float)/2; V = [(x*h[0], y*h[1], z*h[2]) for x in (-1,1) for y in (-1,1) for z in (-1,1)]
    o = maillage(nom, V, [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)], mat); C = Matrix.Translation(V3(centre)); o.matrix_world = Mx@C if Mx is not None else C; return o
def bride(p, d, r, mat=FO if False else 'fonte', n=4):
    F = repere(p, d); e = r*.16
    tour('Bride', [(r*.95,-e),(r*1.45,-e),(r*1.5,0),(r*1.45,e),(r*.95,e)], F, mat, 10)
    for i in range(n): a = TAU*i/n; vis(F@V3((r*1.22*math.cos(a), r*1.22*math.sin(a), e)), F.to_3x3()@UZ, r*.13)
def rot(a): return V3((math.cos(a), math.sin(a), 0))

# ======================================================== 1. PIED : platine scellée, plinthe, fût cannelé
tour('Platine', arrondir([(0,0),(62,0),(62,5),(56,8),(44,9),(0,9)],1.), repere((0,0,0),UZ), FO, 24)
for i in range(8):
    a = TAU*(i+.5)/8; p = rot(a)*53
    tour('Plot', [(5,6),(5,10),(3.5,11),(0,11)], repere((p.x,p.y,0),UZ), FN, 8); vis((p.x,p.y,11), UZ, 2.1, 'acier' if i != 7 else BZ)
tour('Plinthe', arrondir([(0,8),(40,8),(40,13),(36,16),(34,38),(30,42),(27,44),(23,52),(0,52)],1.), repere((0,0,0),UZ), FO, 8)
for i in range(8):
    if i % 2: continue
    a = TAU*i/8+TAU/16; n = rot(a)
    F = base3(rot(a)*33.6+V3((0,0,27)), UZ.cross(rot(a)), rot(a))
    plaque('Panneau_plinthe', [rectangle(17,16,2), rectangle(11,10,1.5)], 1.2, F, FN, .2)
    for sx in (-1,1):
        for sz in (-1,1): vis(F@V3((sx*6.8,sz*6.2,.6)), rot(a), .55)
# fût : colonne de fonte cannelée
tour('Fut', [(21,50),(19,56),(16.5,60),(15.5,120),(14,180),(17,186),(20,190),(0,190)], repere((0,0,0),UZ), FO, 32, mod=lambda a,k: np.cos(a*8)*.8*((k>=2)&(k<=3)))
for z, r in ((62,17.6),(118,16.8),(176,15.6)):
    tour('Bague_fut', [(r-2,z-3),(r,z-2),(r+1,z),(r,z+2),(r-2,z+3)], repere((0,0,0),UZ), LA, 32)
    couronne_vis(repere((0,0,z),UZ), r+.6, 0, .4)
    for i in range(8): a = TAU*i/8+.2; vis(rot(a)*(r+.3)+V3((0,0,z)), rot(a), .7)

# ======================================================== 2. VENTRE : coque de laiton mat percée, bandes, rivets
ZB0, ZB1 = 186., 304.
PROF_Z = [186,192,204,220,238,256,274,288,298,304]; PROF_R = [22,38,50,56,58,55,47,37,24,13]
def Rv(z): return float(np.interp(z, PROF_Z, PROF_R))
def pv(a, z, d=0.): r = Rv(z)+d; return V3((r*math.cos(a), r*math.sin(a), z))
def nv(a, z):
    dr = (Rv(z+2)-Rv(z-2))/4.; return V3((math.cos(a), math.sin(a), -dr)).normalized()
def coque(u, v):
    a = u*TAU; z = ZB0+v*(ZB1-ZB0); r = np.interp(z, PROF_Z, PROF_R)
    return np.stack([r*np.cos(a), r*np.sin(a), z], 1)
# fenêtres : (azimut deg, z, demi-largeur cm, demi-hauteur cm)
FEN = [(-90, 236, 29, 30), (0, 232, 25, 28), (105, 236, 19, 22), (-90, 285, 16, 14.5)]
P, N, T = surface(coque, 58, 36)
ang = np.arctan2(P[:,1], P[:,0]); f = np.minimum(P[:,2]-ZB0, ZB1-P[:,2])+.6
for az, z, a, b in FEN:
    d = (ang-math.radians(az)+np.pi) % TAU-np.pi; x = d*np.interp(z, PROF_Z, PROF_R)
    f = np.minimum(f, (np.sqrt((x/a)**2+((P[:,2]-z)/b)**2)-1)*min(a,b))
tole('Ventre', P, N, T, f, VERT, base=.0, ep=1.0, r=1.2, riv=(1.7,30.,1.05), graine=5, bosse=.35, rmat=BZ)
# greffe : tôle rapportée rouillée à l'arrière gauche, vis dépareillées
d = (ang-math.radians(152)+np.pi) % TAU-np.pi
fp = np.minimum(19-np.abs(d*52), 20-np.abs(P[:,2]-231+d*9))
tole('Greffe', P, N, T, fp, 'tole_rouillee', base=1.1, ep=.6, r=.8, riv=(2.,13.,.9), graine=9, bosse=.2, rmat='acier')
for z in (206, 268):
    tour('Ceinture', [(Rv(z)-1,z-2.6),(Rv(z)+1.4,z-2.4),(Rv(z)+2.1,z),(Rv(z)+1.4,z+2.4),(Rv(z)-1,z+2.6)], repere((0,0,0),UZ), LA, 64) if z==268 else None
# ceinture basse en deux arcs (interrompue devant les fenêtres)
for a0, a1 in ((-62,-28),(28,79),(131,240)):
    z = 206; balayage('Ceinture_basse', [pv(math.radians(a), z, .6) for a in np.linspace(a0,a1,18)], [(-1,-2.4),(1.6,-1.8),(1.6,1.8),(-1,2.4)], LA)
tour('Cul', arrondir([(0,180),(24,180),(27,184),(24.5,190),(0,190)],.5), repere((0,0,0),UZ), LA, 40)
couronne_vis(repere((0,0,184),UZ), 27, 0, .5)
tour('Calotte', arrondir([(0,300),(17,300),(17,303),(13,308),(9,309),(9,314),(0,314)],.6), repere((0,0,0),UZ), LA, 20)
for i in range(10): a = TAU*i/10; vis(rot(a)*15+V3((0,0,304.5)), UZ, .8)
# cadres des fenêtres (encadrement boulonné suivant la coque)
def cadre_fen(az, z, a, b, mat=LA, sec=1.6, n=22, rv=10):
    pts = []
    for t in np.linspace(0, TAU, n, endpoint=False):
        zz = z+b*math.sin(t); aa = math.radians(az)+a*math.cos(t)/Rv(z); pts.append(pv(aa, zz, .7))
    balayage('Cadre', pts, [(-sec,-sec*.55),(sec,-sec*.55),(sec*.7,sec*.8),(-sec*.7,sec*.8)], mat, haut=nv(math.radians(az), z), ferme=True)
    for k in range(rv):
        t = TAU*(k+.5)/rv; zz = z+(b+1.6)*math.sin(t); aa = math.radians(az)+(a+1.6)*math.cos(t)/Rv(z); vis(pv(aa, zz, 1.2), nv(aa, zz), .7, 'acier' if k % 4 else BZ)
cadre_fen(*FEN[0], LA, 2.2, 22, 10); cadre_fen(*FEN[1], LM, 1.8, 22, 8); cadre_fen(*FEN[2], FN, 1.5, 18, 6); cadre_fen(*FEN[3], LA, 1.6, 14, 6)

# ======================================================== 3. BOUCHE : fond noir, anches, volets
tour('Gorge', [(0,0),(31,0),(33,3),(0,3)], repere((0,-37,236),UY), 'trou', 40)
for i, x in enumerate(np.linspace(-20,20,9)):
    h = 40.6; barre('Anche', (x,-40,236-h/2), (x,-40,236+h/2), 1.1, BZ, n=8)
    barre('Rasette', (x,-41.2,236+h/2-8), (x+.8,-41.2,236-h/2+6), .28, AC, n=5)
for z in (216,256): boite('Sommier_anche', (0,-40,z), (46,3.6,3), LM, .4)
volets = []
for i, z in enumerate((214,225,236,247,258)):
    w = 2*29*math.sqrt(max(0, 1-((z-236)/31.)**2))-3; y = -(Rv(z)-3.5)
    pv_ = pivot(f'volet{i}', (0, y, z+4.5), None, (1,0,0)); volets.append(pv_)
    with pris(pv_):
        xs = np.linspace(-w/2, w/2, 9); pts = [V3((x, y-1.6*(1-(2*x/w)**2), z+4.2)) for x in xs]
        balayage('Volet', pts, [(-.6,-6.0),(.6,-6.2),(1.8,-4.6),(.5,.2),(-.6,.2)], LA if i % 2 == 0 else LM, haut=UZ)
        barre('Axe_volet', (-w/2-1.4,y,z+4.5), (w/2+1.4,y,z+4.5), .75, AC)
        for x in (-w/2+4, w/2-4): vis((x, y-1.1, z+2.0), -UY, .7)
for i, z in enumerate((214,225,236,247,258)):   # paliers des axes, fixés au fond de la gorge
    w = 2*29*math.sqrt(max(0, 1-((z-236)/31.)**2))-3; y = -(Rv(z)-3.5)
    for x in (-w/2-1.4, w/2+1.4): barre('Palier_volet', (x,y,z+4.5), (x*.9,-35.5,z+4.5), .9, FO, n=6)
# tringle de commande des volets, à gauche, et son levier de moteur
barre('Tringle', (-25,-52,208), (-25,-52,262), .8, AC)
for i,z in enumerate((214,225,236,247,258)): barre('Bielette', (-25,-52,z+1), (-17,-49,z+4.5), .55, BZ)
barre('Levier_tringle', (-25,-52,209), (-14,-34,206), 1.0, LM)
# cadran d'humeur (côté droit de la bouche) et son support
tour('Dos_humeur', [(0,-3),(8,-3),(8,.6),(0,.6)], repere(pv(math.radians(-52), 262, 1.5), nv(math.radians(-52), 262)), FN, 12)
with fin(): cadran(base3(pv(math.radians(-52), 262, 1.5), V3((math.cos(math.radians(38)), math.sin(math.radians(38)),0)), nv(math.radians(-52), 262)), 7.5, 10, 8, 4, animer=(.14,.7))

# ======================================================== 4. OEIL : grosse lunette sur rotule, sourcil de tôle mobile
OZ, K = 285, 1.22
def prof_k(p): return [(r*K, h) for r, h in p]
tour('Orbite', arrondir(prof_k([(14,0),(15.5,1.5),(14,4),(11,4.5),(10.5,0)]),.4), repere((0,-37,OZ),-UY), LM, 32)
tour('Fond_oeil', prof_k([(0,0),(12,0),(12,2),(0,2)]), repere((0,-33,OZ),-UY), 'trou', 24)
oeil = pivot('oeil', (0,-38,OZ))
with pris(oeil):
    F = repere((0,-39,OZ),-UY)
    tour('Lunette', arrondir(prof_k([(0,-6),(9.5,-6),(9.5,6),(10.8,7),(10.8,10),(9,10),(9,13),(10,13.6),(10,16),(8,16),(8,14.5),(0,14.5)]),.35), F, LA, 24)
    tour('Lentille', prof_k([(8,14.5),(7,16.5),(4,17.8),(0,18.2)]), F, 'verre_ambre', 24)
    R['tol'] = .15
    tour('Iris', arrondir(prof_k([(3.2,14.3),(7,14.3),(7,15.0),(3.2,15.3)]),.1), F, FN, 24)
    tour('Pupille', prof_k([(0,15.0),(3.3,15.0),(3.0,15.6),(0,15.9)]), F, 'lueur', 16)
    R['tol'] = 3.2
    for i in range(6): a = TAU*i/6; vis((10.2*K*math.cos(a), -49.2, OZ+10.2*K*math.sin(a)), -UY, .7)
    lampe((0,-62,OZ), 30, (1.,.55,.18), 3., parent=oeil, groupe='signal')
# sourcil : arc épais de fer noir sur deux tourillons, c'est lui qui menace
sourcil = pivot('sourcil', (0,-36,OZ), None, (1,0,0))
with pris(sourcil):
    arc = [V3((16.5*math.cos(a), -55+3*abs(math.cos(a)), OZ+16.5*math.sin(a))) for a in np.linspace(.14*np.pi, .86*np.pi, 13)]
    balayage('Sourcil', arc, [(-1.2,-6),(1.6,-5),(1.6,5),(-1.2,6)], FN, haut=-UY)
    balayage('Lisere_sourcil', [p_+V3((0,-4.6,0)) for p_ in arc], [(-.9,-1.4),(1.9,-1.2),(1.9,1.2),(-.9,1.4)], LA, haut=-UY)
    for i in (1,4,8,11): vis(arc[i]+V3((0,-6.3,0)), -UY, .9)
    for s_, p_ in ((1,arc[0]),(-1,arc[-1])):
        barre('Flanc_sourcil', p_, (s_*17.5,-36,OZ), 1.3, FN)
for s_ in (1,-1): barre('Tourillon_sourcil', (s_*21,-36,OZ), (s_*13,-36,OZ), 2.0, BZ)
ancre('regard', (0,-60,285), -UY)

# ======================================================== 5. MOTEUR ET TRAIN (fenêtre droite)
boite('Platine_train', (33,0,233), (2,50,54), LM, .5)
A0 = repere((43,-13,222), UX); axes, w = train('Regulation', A0, [(.4,14,36,1.25),(.4,12,30,-.35),(.4,12,26,-1.9)], .35, ep=2.2, pas_z=2.8)
for a in axes:
    p = a.translation; barre('Douille', (34,p.y,p.z), (42,p.y,p.z), 1.6, BZ)
pf = [axes[0].translation, axes[-1].translation]
for p in pf: barre('Pont', (53,p.y,p.z-11), (53,p.y,p.z+11), 1.3, LM); barre('Entretoise', (33,p.y,p.z-11), (53,p.y,p.z-11), .9, AC); barre('Entretoise', (33,p.y,p.z+11), (53,p.y,p.z+11), .9, AC)
# moteur électrique à ailettes (chaleur perdue) sous le train
F = repere((30,14,208), -UY)
tour('Moteur', [(0,-2),(9,-2),(9,2)]+[q for i in range(8) for q in ((9,3+i*2.4),(12,3.4+i*2.4),(12,4.2+i*2.4),(9,4.6+i*2.4))]+[(9,23),(0,23)], F, FN, 10)
tour('Flasque_moteur', arrondir([(0,23),(10,23),(10,26),(4,27),(0,27)],.4), F, LA, 24); couronne_vis(F, 7.5, 5, .6, 26.2)
boite('Selle_moteur', (30,2,197), (14,26,4), FO, .6)
R['tol'] = .5
lampe_ampoule((42,14,249), (0,0,-1), 2.0, cage=False, puissance=35, portee=2.5)
R['tol'] = 3.2
barre('Patte_lampe', (33,14,250), (42,14,250), .9, FN)
# ressort de rappel et came à trois bossages
ressort((46,18,218), (46,18,256), 3.2, .7, 5)
for z_ in (217,257): barre('Patte_ressort', (33,18,z_), (46,18,z_), 1.2, FN)
# ======================================================== 6. ARRIÈRE : barillet, clef, trappe, ouïes
F = repere((0,48,236), UY)
tour('Fond_barillet', [(0,-18),(18,-18),(18,-6),(0,-6)], F, 'trou', 32)
tour('Barillet', arrondir([(0,-6),(15,-6),(15,5),(16.5,5.5),(16.5,8),(12,9),(4,9.5),(0,9.5)],.5), F, LM, 16)
couronne_vis(F, 13.8, 8, .75, 8.6)
roue('Rochet', .4, 24, 2.0, F@Matrix.Translation((0,0,11)), LA)
roue('Cliquet_pignon', .4, 12, 2.0, engrener(F@Matrix.Translation((0,0,11)), .4, 24, 12, math.radians(40))[0]@Matrix.Rotation(engrener(F@Matrix.Translation((0,0,11)), .4, 24, 12, math.radians(40))[1],4,'Z'), 'acier')
barre('Arbre_barillet', F@V3((0,0,8)), F@V3((0,0,20)), 2.2, AC)
tuyau('Clef', [F@V3((-9,0,20)), F@V3((-4,0,19)), F@V3((4,0,19)), F@V3((9,0,20))], 1.4, AC)
for s in (-1,1): tour('Anneau_clef', [(1.3,-1),(4,-1),(4.4,0),(4,1),(1.3,1)], base3(F@V3((s*12,0,20)), UX, UY), BZ, 16)
for i in range(5):
    z = 192+i*4.2; balayage('Ouie', [pv(math.radians(a), z+10, .4) for a in np.linspace(36,62,10)], [(-.3,-.2),(1.8,-1.4),(2.1,-.9),(0,.8)], LM)
vapeur((pv(math.radians(50),210,4)), (.6,.7,.4), .15, .12, .3, 'chaleur')
plaque_id(pv(math.radians(120), 268, .9), nv(math.radians(120), 268), [('ENTRETIEN 30',1.5)], 15, 5)

# ======================================================== 7. MÂT, tube de voix, crampons, câble
tour('Mat', [(9,312),(8,320),(7,418),(9,422),(0,422)], repere((0,0,0),UZ), FN, 24)
for z in (330,372,408):
    tour('Frette_mat', arrondir([(7,z-2.5),(10,z-2),(10,z+2),(7,z+2.5)],.4), repere((0,0,0),UZ), LA, 16)
    for i in range(4): a = TAU*i/4+.5; vis(rot(a)*10.2+V3((0,0,z)), rot(a), .7)
# tube de voix : cuivre, du ventre au pivot de la couronne, brides
tube = [V3((-14,8,296)), V3((-15,9,318)), V3((-12.5,6,345)), V3((-13,5,390)), V3((-10,4,414)), V3((-4,2,424))]
tuyau('Tube_voix', tube, 4.0, CU, n=7)
for i in (1,3): bride(tube[i], (tube[i+1]-tube[i-1]), 4.0, FO, 4)
for z in (346,392): barre('Patte_tube', (-6,3,z), (-13,6,z), 1.2, FN); collier(V3((-12.8,5.5,z-1)), UZ, 3.8, BZ)
# crampons de la Fonderie
for i in range(6):
    z = 320+i*17; s = 1 if i % 2 else -1
    tuyau('Crampon', coudes([V3((s*5,4,z)), V3((s*19,6,z)), V3((s*19,13,z)), V3((s*5,11,z))], 2), .95, AC, lisse=False, n=6)
# câble 110 V sur isolateurs de porcelaine, du sol au mât, puis la couronne
for z in (335,398):
    barre('Ferrure', (5,-3,z), (15,-9,z), 1.1, FN)
    tour('Isolateur', arrondir([(0,-3),(2,-3),(4,-1.5),(2.4,0),(4.2,1.6),(2,3.4),(0,3.6)],.3), repere((15,-9,z),UZ), 'porcelaine', 8)
tuyau('Cable_haut', [(17,-11,421),(19,-10,398),(18,-10,360),(19,-11,335),(16,-14,312),(19,-24,304),(24,-30,292),(28,-34,283),(30,-36,276)], 1.3, 'toile', lisse=True)
tuyau('Cable_bas', [(30,26,212),(38,32,196),(30,28,178),(18,13,160),(19,11,100),(20,12,40),(30,22,18),(46,36,9),(54,42,5)], 1.8, 'toile')
for z in (64,108,150): tour('Collier_cable', [(1.6,-1),(2.8,-1),(2.8,1),(1.6,1)], repere((18.5,11.2,z),UZ), LA, 10); barre('Patte_cable',(18.5,11.2,z),(12,8,z),.8,FN)
tour('Presse_etoupe', [(0,0),(5,0),(5,3),(3,5),(0,5)], repere((54,42,4),UZ), BZ, 10)

# train du remontage : grandes roues de laiton à l'arrière du fût, du barillet au peigne
for x in (-19,15): barre('Montant_train', (x,19,86), (x,19,162), 2.0, FN)
for z in (92,122,152):
    barre('Traverse_train', (-21,19,z), (17,19,z), 1.7, FN)
    boite('Ancrage_train', (0,16,z), (10,7,5), FO, .6)
    for x in (-19,15): vis((x,21,z), UY, 1.3, BZ)
AT = base3((5,23.5,97), -UX, UY)
axt, _ = train('Remontage', AT, [(.8,14,42,math.radians(84)),(.8,12,28,math.radians(58)),(.8,12,22,math.radians(112))], .05, ep=2.2, pas_z=2.9)
for i, A in enumerate(axt):
    p = A.translation; barre('Traverse_axe', (-19,19,p.z), (15,19,p.z), 1.2, LM); barre('Portee', (p.x,19,p.z), (p.x,23,p.z), 2.4, BZ)
for i, A in enumerate(axt): barre('Arbre_train', A@V3((0,0,-1.5)), A@V3((0,0,min(i,3)*2.9+2.2)), 3.0, AC)
p = axt[-1].translation
barre('Renvoi', (p.x,24,p.z), (p.x*.5,22,187), 1.3, AC)
tour('Crapaudine', [(0,-3),(4,-3),(4,3),(0,3)], repere((p.x*.5,22,184),UZ), BZ, 10)

# ======================================================== 8. COURONNE : roulement, engrenage, pinion, trois pavillons
CZ = 432.
tour('Sellette', arrondir([(8,416),(14,418),(22,420),(22,424),(8,424)],.5), repere((0,0,0),UZ), FO, 24)
couronne_vis(repere((0,0,424),UZ), 19, 8, .7)
for i in range(6):   # galets de la couronne
    a = TAU*i/6+.35; p = rot(a)*17.5+V3((0,0,426.3))
    tour('Galet', arrondir([(0,-2),(2.6,-2),(2.6,2),(0,2)],.4), repere(p, rot(a)), AC, 8); barre('Axe_galet', p-rot(a)*3, p+rot(a)*3, .7, BZ)
couronne = pivot('couronne', (0,0,CZ))
m_ = .8; Mg = repere((0,0,431), UZ)
roue('Roue_couronne', m_, 60, 3.4, Mg, LA, parent=couronne, bras=6, trou=8.)
Mp, ph = engrener(Mg, m_, 60, 12, math.radians(52))
Mp = Mp@Matrix.Rotation(ph,4,'Z'); pp = Mp.translation
pignon = pivot('pignon', pp)
roue('Pignon_couronne', m_, 12, 3.8, Mp, 'acier', parent=pignon)
with pris(pignon):
    barre('Arbre_pignon', pp+V3((0,0,-7)), pp+V3((0,0,5)), 1.3, AC)
    vis(pp+V3((0,0,5)), UZ, 1.1)
tour('Moteur_couronne', arrondir([(0,0),(6.5,0),(6.5,3),(5.4,4),(6.5,5),(5.4,6),(6.5,7),(5.4,8),(6.5,9),(6.5,12),(0,12)],.3), repere(pp+V3((0,0,-19)),UZ), FN, 20)
barre('Console_moteur', (0,0,416), (pp.x,pp.y,416), 2.6, FO)
for t in (.45,.9): vis((pp.x*t,pp.y*t,418.6), UZ, .8)
tuyau('Fil_moteur', [(17,-11,421),(pp.x*1.05,pp.y*1.05-6,414),(pp.x+5,pp.y-2,415)], .8, 'toile')
with pris(couronne):
    tour('Moyeu_couronne', arrondir([(0,430),(9,430),(9,434),(13,436),(14,442),(14,468),(12,472),(9,478),(0,478)],.6), repere((0,0,0),UZ), LM, 14)
    for z in (438,466): tour('Cercle_moyeu', [(13,z-2),(15.5,z-1.6),(15.5,z+1.6),(13,z+2)], repere((0,0,0),UZ), LA, 40)
    for i in range(6): a = TAU*i/6+.26; vis(rot(a)*15.3+V3((0,0,438)), rot(a), .75); vis(rot(a)*15.3+V3((0,0,466)), rot(a), .75)
    for k, az in enumerate((-90, 30, 150)):
        a = math.radians(az); d = V3((math.cos(a), math.sin(a), -.13)).normalized(); base_ = rot(a)*12+V3((0,0,452)); F = repere(base_, d, .4*k)
        bride(base_+d*3.2, d, 6.2, FO, 6)
        if k != 1:
            prof = [(5.6,0),(5.6,6),(5.9,12),(6.6,24),(8,38),(10.2,50),(13.5,60),(18,67),(23.5,72),(24.6,73.2),(24,74.4),(22,73),(16.6,66),(12.4,58),(9.2,48),(6.8,36),(5,22),(4.4,6),(4.4,0)]
            bos = [(rnd.uniform(0,TAU), rnd.uniform(1.2,2.4)) for _ in range(4)]
            def mod(ang_, kk, bos=bos):
                v = 0.
                for aa, amp in bos: v = v-amp*np.exp(-(((ang_-aa+np.pi)%TAU-np.pi)/.22)**2)
                return v*((kk>=8)&(kk<=11))+0.*kk
            R['tol'] = .12
            tour('Pavillon', prof, F, LA, 20, mod=mod)
            tour('Gorge_pav', [(0,14),(5.6,14),(5.6,15),(0,15)], F, 'trou', 16)
            for z, r in ((24,6.9),(50,10.6),(67,18.4)): tour('Jonc', [(r-.4,z-1.2),(r+.7,z-.7),(r+.7,z+.7),(r-.4,z+1.2)], F, LM, 16)
            for i in range(8): t = TAU*i/8; vis(F@V3((10.7*math.cos(t),10.7*math.sin(t),50)), F.to_3x3()@V3((math.cos(t),math.sin(t),0)), .65)
            # hauban de maintien
            barre('Hauban', V3((0,0,474))+rot(a)*9, base_+d*49+V3((0,0,10.2)), .65, AC)
            R['tol'] = 3.2
        else:
            # réparation de fortune : un tronçon de tuyau de poêle, coude et clef
            tour('Poele', [(5.6,0),(7.4,4),(7.4,6),(9,7),(9,31),(10,31.5),(10,34),(9,34.5),(9,58),(10.2,58.5),(11,63),(17,73),(15.6,73.4),(9.4,64),(8.8,60),(7.8,8),(4.4,0)], F, 'tole_rouillee', 16)
            tour('Gorge_poele', [(0,40),(8.6,40),(8.6,41),(0,41)], F, 'trou', 24)
            tour('Jonc', [(8.6,18),(10,18.5),(10,21),(8.6,21.5)], F, FN, 16)
            for i in range(10): t = TAU*i/10; vis(F@V3((10*math.cos(t),10*math.sin(t),19.7)), F.to_3x3()@V3((math.cos(t),math.sin(t),0)), .7, 'acier' if i % 3 else BZ)
            barre('Clef_poele', F@V3((-12,0,45)), F@V3((12,0,45)), .7, FN); tour('Bouton', [(0,-1),(2.4,-1),(2.4,1),(0,1)], base3(F@V3((12,0,45)), UY, F.to_3x3()@UX), FN, 10)
            boite('Ruban', (0,0,0), (9,1.2,14), 'tole', .2, F@Matrix.Translation((0,9.1,48)))
            for sx in (-3,3):
                for sz in (-5,5): vis(F@V3((sx,9.7,48+sz)), F.to_3x3()@UY, .65)
            barre('Hauban', V3((0,0,474))+rot(a)*9, base_+d*49+V3((0,0,9.4)), .65, 'acier')
        vapeur(base_+d*72, d, .25, .15, .6, rythme=.3, parent=couronne) if k == 0 else None
    # faîte : girouette-lanterne de signal
    barre('Epi', (0,0,477), (0,0,488), 1.6, AC)
    with fin(): lampe_ampoule((0,0,486), UZ, 3.2, cage=False, puissance=45, couleur=(1.,.3,.12), portee=8)
    tour('Chapeau', arrondir([(0,497),(2,497),(9,494),(9.4,495),(3,500),(0,500)],.2), repere((0,0,0),UZ), CU, 20)
    for i in range(4): a = TAU*i/4; barre('Patte_chapeau', rot(a)*.8+V3((0,0,486.5)), rot(a)*7+V3((0,0,495)), .6, FN)

# ======================================================== 9. SOUFFLET (droite) : sommier, plis, plateau lesté, levier
BX, BY = 88., -2.
def cadre_s(z, w, d, ep, mat, nom='Flasque'): return plaque(nom, [rectangle(w, d, 6)], ep, repere((BX,BY,z),UZ), mat, .8)
cadre_s(125, 52, 62, 6, FO, 'Sommier_soufflet')
for sx in (-1,1):
    for sy in (-1,1): vis((BX+sx*21, BY+sy*26, 128), UZ, 1.0)
# console du sommier depuis le fût
for y in (-18,16):
    tuyau('Console', [(14,y*.4,124),(40,y,121),(64,y,121),(100,y,121)], 2.6, FN, lisse=False)
    barre('Contrefiche', (16,y*.4,70), (70,y,120), 2.0, FN)
tour('Bride_console', arrondir([(14.5,112),(19,113),(19,130),(14.5,131)],.5), repere((0,0,0),UZ), FO, 24)
for i in range(6): a = TAU*i/6; vis(rot(a)*19+V3((0,0,121)), rot(a), .9)
NPL, H0, HP = 4, 128., 12.3
plis = []
for i in range(NPL):
    z = H0+HP*i+HP/2; pl = pivot(f'pli{i}', (BX,BY,z)); plis.append(pl)
    with pris(pl):
        sec = lambda s, dz: [V3((BX+x, BY+y, z+dz)) for x, y in rectangle(46*s, 56*s, 8)]
        V = sec(.62,-HP*.68)+sec(1.12,0)+sec(.62,HP*.68); n_ = len(V)//3
        Fq = [(j+n_*k, (j+1)%n_+n_*k, (j+1)%n_+n_*(k+1), j+n_*(k+1)) for k in range(2) for j in range(n_)]
        maillage('Pli', np.array(V), Fq, 'toile', lisse=30.)
        tuyau('Arete_pli', sec(1.13,0)+[sec(1.13,0)[0]], 1.3, LM, lisse=False, n=4)
        for x, y in ((-1,-1),(1,-1),(1,1),(-1,1)): boite('Coin', (BX+x*24.4, BY+y*29.8, z), (4.4,4.4,3.6), FN, .5)
# une pièce rapiécée à la tôle mince sur un pli
with pris(plis[2]):
    boite('Rustine', (0,0,0), (18,1.6,7), 'tole', .2, repere((BX-6,BY-31.3,H0+HP*2.5),UZ))
    for sx in (-7,7): vis((BX-6+sx, BY-32.3, H0+HP*2.5), -UY, .8)
for sx in (-1,1): barre('Guide_soufflet', (BX+sx*23,BY+27,128), (BX+sx*23,BY+27,H0+HP*NPL-6), 1.2, AC)
haut = pivot('plateau', (BX,BY,H0+HP*NPL))
TOP = H0+HP*NPL
with pris(haut):
    cadre_s(TOP+3, 52, 62, 6.4, LA, 'Plateau')
    for sx in (-1,1):
        for sy in (-1,1): vis((BX+sx*21, BY+sy*26, TOP+6.4), UZ, 1.0)
    for k, (sx, sy, h) in enumerate(((-9,-11,9),(8,8,13),(10,-16,6))):
        tour('Poids', [(0,0),(8-k,0),(8-k,h),(3,h+1),(2,h+4),(0,h+4)], repere((BX+sx,BY+sy,TOP+6),UZ), FO if k != 2 else LM, 8)
    tourillon((BX-20, BY+20, TOP+12), UY, 3.6, 8, LM, 6)
    boite('Chape', (BX-20,BY+20,TOP+8), (7,9,7), FO, .6)
# levier oscillant : axe sur la console du ventre
P0 = V3((50,20,232)); P1 = V3((BX-20,BY+20,TOP+12))
levier = pivot('levier', P0, None, (0,1,0))
for y in (13,24): barre('Support_levier', (30,y*.7,232), (50,y,232), 2.2, FO)
tourillon(P0, UY, 5.5, 14, FO, 6)
with pris(levier):
    Q = V3((68,20,244)); longeron(P0, Q, UY, 4.6, 3.6, 1.8, 0, LA, 2)
    tourillon(Q, UY, 3.6, 7, LM, 6)
    barre('Queue', P0, (30,20,224), 2.4, LA); tour('Contre', arrondir([(0,-4),(5.5,-4),(5.5,4),(0,4)],1), repere((30,20,224),UY), FO, 16)
bielle(V3((68,20,244)), P1, UY, 3.4, 3.4, 1.6, AC, pivots=(levier, haut))
# clapet d'aspiration et soupape lestée du soufflet
with pris(haut):
    tour('Clapet', arrondir([(0,0),(5,0),(5,2),(3,3),(3,6),(4.4,7),(4.4,8),(0,9)],.4), repere((BX+17,BY-20,TOP+6),UZ), BZ, 18)
# porte-vent : du sommier par l'arrière, au-dessus du train, jusqu'au sommier des tuyaux
pv1 = [(BX-10,26,123),(62,36,128),(46,38,152),(22,37,170),(0,37,175),(-30,34,177),(-52,22,185),(-66,8,196),(-70,0,204)]
tuyau('Porte_vent', pv1, 5.2, CU, n=7)
for i in (1,3,5,7): bride(V3(pv1[i]), V3(pv1[i+1])-V3(pv1[i-1]), 5.2, FO, 4)
robinet(V3((11,37,173)), V3((-22,-1,4)), UY, 4.2)
conduite([(-4,36,175),(-2,30,183),(0,21,188)], 3.0, CU, ecrous=False)
with fin(): cadran(repere((38,45,159), (0,1,.1)), 6.5, 10, 8, 3.5, animer=(.2,1.1))
tour('Dos_mano', [(0,-1.2),(6.8,-1.2),(6.8,.5),(0,.5)], repere((38,45,159),(0,1,.1)), FN, 16)
barre('Raccord_mano',(38,45,159),(38,37,157),1.8,BZ)

# ======================================================== 10. TUYAUX (gauche) : sommier, neuf tuyaux bouchés, clapets
boite('Sommier_tuyaux', (-88,0,207), (58,20,12), FN, 1.5)
for x in (-112,-100,-88,-76,-64): 
    for z in (203,211): vis((x,-10,z), -UY, .9)
balayage('Listel', [(-116,-10.6,213),(-60,-10.6,213)], [(-.8,-1),(.8,-1),(.8,1),(-.8,1)], LA)
for y in (-6,6):
    barre('Bras_sommier', (-44,y,204), (-66,y,204), 2.4, FO); barre('Jambe_sommier', (-15,y*.6,134), (-74,y,201), 2.0, FN)
tour('Bride_sommier', arrondir([(14,128),(18,129),(18,141),(14,142)],.5), repere((0,0,0),UZ), FO, 24)
caps = []
for i in range(9):
    x = -61-6.6*i; L = 112*(2**(-i/6.4)); r = 3.9-i*.22; z0 = 213.
    tour('Pied_tuyau', [(1.4,0),(2,1),(r,13),(r+.5,14),(r+.5,16),(0,16)], repere((x,0,z0-1),UZ), BZ, 8)
    mat = CU if i != 4 else 'zinc'
    tour('Tuyau', [(r,15),(r,15+L),(r+.5,15+L+.4),(r+.5,15+L+1.6),(r*.7,15+L+1.8),(0,15+L+1.8)], repere((x,0,z0),UZ), mat, 8)
    boite('Lumiere', (x,-r*.93,z0+19), (r*1.25,1.2,2.4), 'trou', .1)
    boite('Biseau', (x,-r-.2,z0+16.6), (r*1.5,1.0,1.4), LM, .2)
    tour('Frette_t', [(r,0),(r+.6,.3),(r+.6,2.3),(r,2.6)], repere((x,0,z0+15+L*.6),UZ), 'porcelaine' if i % 2 else LA, 10)
    tip = z0+15+L+1.8
    c = pivot(f'clapet{i}', (x, r+.8, tip+1.2), None, (1,0,0)); caps.append(c)
    with pris(c):
        tour('Bouchon', [(0,0),(r+.9,0),(r+.9,1.8),(r*.4,3),(0,3.2)], repere((x,0,tip+.4),UZ), LM if i % 3 else BZ, 9)
        barre('Charniere', (x-r*.6,r+1,tip+1.2), (x+r*.6,r+1,tip+1.2), .55, AC, n=8)
    barre('Oreille', (x,r*.8,tip-1), (x,r+.9,tip+1.2), .6, AC, n=6)
    if i % 3 == 0: vapeur((x, -r-1, z0+19), (0,-.6,.8), .12, .08, .7, rythme=.5+.09*i)
# traverse de maintien des tuyaux, haubanée au ventre
barre('Traverse', (-52,4,250), (-118,4,250), 1.3, FN); barre('Hauban_t', (-44,6,262), (-56,4,250), 1.0, FN)
for i in range(9): x = -61-6.6*i; collier(V3((x,0,247)), UZ, 3.9-i*.22-.35, FN); barre('Patte_t',(x,(3.9-i*.22)*.7,250),(x,4,250),.7,FN)
graisseur((-116,4,251.2), UZ, 1.2)

# ======================================================== 11. LECTEUR DE CARTES (devant le fût)
# coffre : deux joues, magasin en haut, panier en bas ; la carte descend devant, de palpeur en palpeur
CY = -35.
def joue(x):
    plaque('Joue', [[(y, z) for y, z in ((-21,54),(-42,58),(-44,130),(-41,160),(-22,168),(-13,158),(-13,62))], cercle(-28,82,6), cercle(-28,128,5)], 2.4, base3((x,0,0), UY, UX) if False else Matrix(((0,0,1,x),(1,0,0,0),(0,1,0,0),(0,0,0,1))), VERT, .4)
    for y, z in ((-38,62),(-40,128),(-37,156),(-17,66),(-17,154)): vis((x+(1.2 if x > 0 else -1.2), y, z), V3((1 if x > 0 else -1,0,0)), .8)
for x in (-15.5,15.5): joue(x)
boite('Dos_lecteur', (0,-18,110), (31,2,108), FN, .4)
for z in (70,150): boite('Attache', (0,-15,z), (16,6,5), FO, .5)
# magasin des cartes, en haut, capot à serrure
boite('Magasin', (0,-33,155), (32,22,20), LM, 1.4)
plaque('Capot_fente', [rectangle(30,18,2), rectangle(24,2.6,1.2)], 1.2, repere((0,-44.6,155),-UY), LA, .3)
for x in (-12,12): vis((x,-45.3,161), -UY, .8); vis((x,-45.3,149), -UY, .8)
tour('Serrure', arrondir([(0,0),(3,0),(3,1.4),(2,2),(0,2)],.3), repere((9,-44.8,162),-UY), BZ, 16); boite('Trou_serrure', (9,-47,162), (.8,.4,2), 'trou', .05)
# panier de réception
for z in (58,64,70):
    tuyau('Panier', [(-17,-20,z),(-18,-46,z),(-10,-50,z),(10,-50,z),(18,-46,z),(17,-20,z)], .7, BZ, lisse=False, n=4)
for x in (-18,-9,0,9,18): barre('Barreau_panier', (x,-49+abs(x)*.17,50), (x,-49+abs(x)*.17,71), .65, BZ, n=6)
boite('Fond_panier', (0,-35,51), (37,30,2), FN, .5)
# cartes de fer-blanc articulées (24 x 22), percées selon trois rangées
PAS = 22.5
cartes = pivot('cartes', (0,CY,0))
with pris(cartes):
    for k in range(4):
        z = 80+k*PAS
        trous = [rectangle(24,21.6,1.6)]; rg = random.Random(7)   # toutes les plaques portent le même passage
        for row in range(3):
            for col in range(9):
                if rg.random() < .13: trous.append(rectangle(1.3,1.6,0,-9.6+col*2.4, -6+row*6))
        plaque('Carte', trous, .35, repere((0,CY-4,z),-UY), 'fer_blanc', .08)
        for x in (-9,9): tuyau('Anneau', [V3((x,CY-4,z+9.4)), V3((x,CY-4.9,z+11.2)), V3((x,CY-4,z+13.1))], .45, AC, lisse=False, n=4)
# fond noir derrière les cartes, rouleaux et leur train
boite('Guide', (0,CY-.8,108), (25,1.0,78), 'trou', .1)
for z in (80,132):
    barre('Rouleau', (-14,CY-7.6,z), (14,CY-7.6,z), 2.9, AC, n=14); barre('Axe_rouleau', (-18.5,CY-7.6,z), (18.5,CY-7.6,z), 1.1, LA, n=8)
    for x in (-18,18): boite('Palier_r', (x,CY-6,z), (3,7,6), FO, .5)
roue('Pignon_r1', .4, 20, 2.0, repere((19.8,CY-7.6,80),UX), LA, tours=.12)
m12, ph12 = engrener(repere((19.8,CY-7.6,80),UX), .4, 20, 110, math.pi/2)
roue('Pignon_r_inter', .4, 30, 2.0, engrener(repere((19.8,CY-7.6,80),UX), .4, 20, 30, 0.)[0]@Matrix.Rotation(engrener(repere((19.8,CY-7.6,80),UX), .4, 20, 30, 0.)[1],4,'Z'), 'acier', tours=-.08)
barre('Axe_inter', (13,CY-7.6+10,80), (21,CY-7.6+10,80), 1.0, AC)
tuyau('Courroie_rouleaux', [(21.5,CY-7.6,77),(21.5,CY-9,105),(21.5,CY-7.6,134),(21.5,CY-6,105),(21.5,CY-7.6,77)], .9, 'mailles', lisse=False, n=6)
# peigne de 40 palpeurs : quatre groupes mobiles sur un bâti
for x in (-16.8,16.8): boite('Bras_peigne', (x,CY-9,105), (2,14,3), FO, .4)
barre('Barre_peigne', (-16.8,CY-13,105), (16.8,CY-13,105), 1.8, LA, n=12)
palps = []
for g in range(4):
    xs = -10.5+g*7; pg = pivot(f'palpeur{g}', (xs,CY-13,105), None, (1,0,0)); palps.append(pg)
    with pris(pg):
        boite('Sabot', (xs,CY-13,105), (6.4,3.4,4.2), BZ, .6)
        for j in range(5):
            x = xs-2.4+j*1.2; tuyau('Palpeur', [(x,CY-11.8,104.4),(x,CY-8,102),(x,CY-5,103.2),(x,CY-4.3,105)], .28, AC, lisse=False, n=4)
# fil de commande des palpeurs vers les anches
for x in (-13,13): tuyau('Vergette', [(x,CY-13,106),(x*.9,-46,140),(x*.8,-44,170),(x*.7,-40,194),(x*.6,-37,212)], .45, AC, n=5)
# lampe du lecteur
tuyau('Col_lampe', [(-15,-38,162),(-24,-46,176),(-20,-54,166),(-14,-55,155)], 1.1, LM)
tour('Abat_jour', [(1.6,0),(2.4,0),(7.5,-6),(7,-6.4),(2,-1)], repere((-14,-55,156),(.0,.35,1)), VERT, 24)
R['tol'] = .15
lampe_ampoule((-14,-55,154.5), (0,.3,-1), 1.7, cage=False, puissance=45, portee=4)
R['tol'] = 3.2

# ======================================================== 12. CÔNE D'INTONATION (devant gauche, sous le ventre)
for x in (-44,-22): 
    boite('Flasque_cone', (x,-32,156), (2.4,14,17), LM, .5)
    for z in (151,161): vis((x-1.3 if x < -30 else x+1.3,-37,z), V3((-1 if x < -30 else 1,0,0)), .6)
barre('Bras_cone_g', (-44,-28,162), (-15,-8,162), 1.6, FO); barre('Bras_cone_d', (-22,-28,150), (-9,-10,150), 1.6, FO)
tour('Cone', [(0,0),(2,0),(2.4,1),(2.6,2)]+[(2.6+i*.55+ (.3 if i % 3 == 1 else 0),2+i*2.2) for i in range(7)]+[(6,16.5),(0,16.5)], repere((-41.5,-34,156),UX), BZ, 20)
barre('Axe_cone', (-47,-34,156), (-19,-34,156), 1.0, AC)
roue('Pignon_cone', .4, 24, 1.8, repere((-47.3,-34,156),-UX), LA, tours=.15)
roue('Pignon_cone_m', .4, 14, 1.8, engrener(repere((-47.3,-34,156),-UX), .4, 24, 14, math.radians(20))[0]@Matrix.Rotation(engrener(repere((-47.3,-34,156),-UX), .4, 24, 14, math.radians(20))[1],4,'Z'), 'acier', tours=-.15*24/14)
barre('Axe_m', (-49,-34+7.6,156+2.77), (-44,-34+7.6,156+2.77), .8, AC)
barre('Glissiere', (-46,-39,167), (-20,-39,167), .8, AC)
galet = pivot('galet', (-33,-39,167))
with pris(galet):
    boite('Chariot', (-33,-39,167), (5,4,4), LA, .5)
    tour('Galet_cone', arrondir([(0,-1),(3.2,-1),(3.2,1),(0,1)],.3), repere((-33,-37.6,162.6),UX), AC, 18)
    barre('Levier_galet', (-33,-39,166), (-33,-37.6,162.6), .9, FO)
    tuyau('Tige_soupape', [(-33,-39,169),(-30,-42,178),(-21,-44,190),(-14,-40,198)], .5, AC, n=5)

# ======================================================== 13. PLAQUES, MATRICULE, VOLET, USURE
panneau('prop_crieur', (0,-48.8,198), (0,-1,0), 20)
boite('Fond_prop', (0,-47,198), (23,3,12), FN, .6, None)
for x in (-9,9): barre('Patte_prop', (x,-47,198), (x*.6,-37,196), 1.2, FN)
plaque_id((0,-44.3,70), -UY, [('CRI-VII-0915',2.2),('Ne pas ouvrir',1.2)], 20, 7) if False else None
plaque_id((27,-39.6,47), (0,-1,.0), [('0915',5.4)], 23, 10)
barre('Patte_plaque', (15,-36,48), (24,-37.5,48), 1.2, FN); barre('Patte_plaque2', (10,-28,52), (17,-36,48), 1.2, FN)
# gravure de la poignée : éclats de mâchefer (bosses et échardes sur la platine)
for i in range(10):
    a = rnd.uniform(0,TAU); r = rnd.uniform(44,55); s = rnd.uniform(1.2,3.6); p = rot(a)*r
    tour('Machefer', [(0,0),(s,0),(s*.7,s*.5),(0,s*.9)], repere((p.x,p.y,7.4),UZ,rnd.random()*3), 'cendre' if i % 3 else 'charbon', 5)

# ======================================================== 14. CYCLES
ease = lambda x: x*x*(3-2*x)
def pompe(a):   # a : -1 (vide) à 1 (plein)
    d = 9.*a
    for i, pl in enumerate(plis): placer(pl, dz=d*(i+.5)/NPL)
    placer(haut, dz=d)
    tourner(levier, z=-math.degrees(math.asin(max(-1,min(1,d/18.)))) )
def ouvre(vals):
    for p_, v in zip(volets, vals): tourner(p_, z=v)
def tuyaux(vals):
    for c, v in zip(caps, vals): tourner(c, z=v)
def couronner(deg):
    tourner(couronne, z=deg); tourner(pignon, z=-deg*5)
def cartes_(u): placer(cartes, dz=-PAS*(u % 1.))

def repos(t):
    pompe(-.6+.5*math.sin(TAU*t))
    ouvre([16+5*math.sin(TAU*(t+i*.05)) for i in range(5)])
    tourner(sourcil, z=5*math.sin(TAU*t))
    couronner(1.5*math.sin(TAU*2*t)); tourner(oeil, z=14*math.sin(TAU*t)*ease(abs(math.sin(TAU*t))), x=3*math.sin(TAU*2*t))
    cartes_(0); tuyaux([0]*9); placer(galet, dx=2.5*math.sin(TAU*t))
    for g, p_ in enumerate(palps): tourner(p_)
def parle(t):
    # trois phrases ; entre deux, la couronne tourne d'un tiers avec dépassement
    k = min(2, int(t*3)); u = t*3-k
    base_ = 120*k
    if u < .72: ang_ = base_
    else:
        s = (u-.72)/.28; s2 = ease(min(1,s*1.25)); ang_ = base_+120*s2+4*math.sin(math.pi*max(0,(s-.8)/.2))*(1 if s > .8 else 0)
    couronner(ang_)
    voix = ease(min(1,u/.08))*ease(max(0,min(1,(.72-u)/.08))) if u < .72 else 0.
    syl = [abs(math.sin(TAU*(t*18+i*.13)))*voix for i in range(5)]
    tourner(sourcil, z=14*voix-6*(1-voix)+5*abs(math.sin(TAU*t*9))*voix)
    ouvre([10+38*s*(1-.12*i) for i, s in enumerate(syl)])
    pompe(.9-1.8*ease(min(1,u/.72)) if u < .72 else -.9+1.8*ease((u-.72)/.28))
    w_ = (-10,0,9); v_ = ease(max(0,u-.72)/.28)
    tourner(oeil, z=w_[k]*(1-v_)+w_[(k+1)%3]*v_, x=-6*voix)
    cartes_(t*6)
    for g, p_ in enumerate(palps): tourner(p_, z=6*abs(math.sin(TAU*(t*24+g*.27)))*voix)
    tuyaux([28*max(0,math.sin(TAU*(t*3-i*.022))) if u < .16 else 0 for i in range(9)])
    placer(galet, dx=7*math.sin(TAU*t*3)*voix)
def travail(t):
    # il joue : les clapets s'ouvrent en cascade, montant puis descendant
    vals = []
    for i in range(9):
        a = max(0, math.sin(TAU*(2*t-i*.075))); b = max(0, math.sin(TAU*(4*t+(8-i)*.06)))
        vals.append(55*(a**3*max(0,math.sin(TAU*t))**.4+b**3*max(0,-math.sin(TAU*t))**.4))
    tuyaux(vals)
    pompe(math.sin(TAU*4*t)*.95)
    tourner(sourcil, z=-8+7*math.sin(TAU*4*t))
    ouvre([20+18*max(0,math.sin(TAU*(8*t-i*.1))) for i in range(5)])
    couronner(14*math.sin(TAU*t)); tourner(oeil, z=18*math.sin(TAU*2*t), x=4*math.sin(TAU*4*t))
    cartes_(t*2)
    for g, p_ in enumerate(palps): tourner(p_, z=5*abs(math.sin(TAU*(8*t+g*.25))))
    placer(galet, dx=5*math.sin(TAU*2*t))
cycle('repos', 6, repos); cycle('parle', 12, parle); cycle('travail', 8, travail)

# ======================================================== 15. ANCRES, VAPEUR, COLLISIONS
ancre('interaction', (0,-52,155), -UY, action='carte'); ancre('interaction', (0,-60,236), -UY, action='parler')
ancre('prise_courant', (54,42,9), UZ); ancre('accroche', (-118,4,250), -UX, objet='lanterne')
ancre('poste', (0,-110,0), (0,1,0), metier='lecture')
vapeur((-70,0,203), (0,-.3,-1), .1, .05, .2, genre='goutte', rythme=.4)
vapeur((pv(math.radians(105),236,6)), (-.2,1,.4), .2, .2, .25, 'chaleur')
boite_col((0,0,25), (80,80,50)); boite_col((0,0,120), (36,36,150)); boite_col((0,0,245), (110,110,110))
exporter(dict(titre='Crieur de carrefour', resume='Mât de cinq mètres à trois cornets : une carte perforée entre, une annonce sort, et la rue se fige.', espece='crieur', metier='annonce', matricule='CRI-VII-0915', fiche='docs/bestiaire/fixes/orgues-et-crieurs.md'), taille=(0,0,500), tolerer=('Graduation','Ampoule','Filament'))
