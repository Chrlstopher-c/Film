# Huissier de chaleur (BES-ORD-HUIS). Un héron en frac : coffre d'horloge laqué à dos cintré, compte-temps sous verre dans la voûte, plastron d'émail, col de cygne d'où pend la mâchoire-collet,
# jambes d'échassier pliées vers l'arrière pour laisser la place du débiteur, basques poussées par les cuisses, béquille de guet.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('huissier', 'creature', tol=.05)
NOIR, OR, OS = 'peinture_noire', 'laiton', 'fer_noir'

# ---------------- petits outils locaux
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    """visserie fine de la carrosserie : tête et fente, 20 triangles"""
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1); c = tete == 'carree'; k = 4 if c else 5; a = np.arange(k)*2*np.pi/k; V = [(q*r*math.cos(t), q*r*math.sin(t), z*r) for q, z in ((1.25,-.5), (1.1,.75)) for t in a]; T_ = [(i, (i+1) % k, k+(i+1) % k, k+i) for i in range(k)]+[tuple(range(k,2*k))]
    if not c: V += [(x*r,y*r,.8*r) for x, y in ((-.85,-.15), (.85,-.15), (.85,.15), (-.85,.15))]; T_.append(tuple(range(2*k,2*k+4)))
    o = maillage('Vis', V, T_, mat, lisse=20.); o.matrix_world = F
    if not c: o.data.materials.append(M['trou']); o.data.polygons[-1].material_index = 1
    return o
_arr = arrondir
def arrondir(pts, b=.05, s=None, ferme=False): return _arr(pts, b, s or (1 if R['mode'] == 'jeu' else None), ferme)
def ressort(p, q, rayon, r, n): F = repere(p, V3(q)-V3(p)); L = (V3(q)-V3(p)).length; return tuyau('Ressort', [F@V3((rayon*math.cos(t), rayon*math.sin(t), L*t/(2*np.pi*n))) for t in np.linspace(0, 2*np.pi*n, n*7)], r, 'acier', lisse=False, n=4)
def bague(p, d, r, h=.5, ri=None, mat='laiton'): return tour('Bague', [(ri or r*.75,-h), (r,-h*.8), (r,h*.8), (ri or r*.75,h)], repere(p, d), mat, 12)
def denture(*a, **k):
    """roue dentée à flancs nets : biseau supprimé là où l'œil ne le voit pas"""
    o = roue(*a, k=2, **k); c = ENGRENAGES[-1]['o'].data
    if R['mode'] == 'jeu': c.extrude += c.bevel_depth; c.bevel_depth = 0
    return o
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    nn = Mx.to_3x3()@UZ; [vis(Mx@V3((R0*math.cos(a0+i*2*np.pi/n), R0*math.sin(a0+i*2*np.pi/n), z)), nn, r, mat, tete) for i in range(n)]
def flexible(pts, r=.38, mat='fer_noir'): return tuyau('Gaine', lissage(pts, 11), r, mat, lisse=False, n=6)
def verin(p, q, D, tige, sortie, mat, prises, pivots):
    """vérin à vis électrique : moteur au pied, fourreau laiton, tige polie ; suit ses deux pivots"""
    p, q = V3(p), V3(q); L = (q-p).length; F = repere(p, q-p); r = D/2; av = set(bpy.data.objects); m = L*(1-sortie)
    tour('Verin', [(0,-r*.7), (r*.8,-r*.7), (r*1.15,r*.3), (r*1.15,r*2.6), (r*.9,r*2.9), (r*.9,m-r), (r*1.12,m-r*.9), (r*1.12,m), (tige*.6,m+r*.4)], F, mat, 12); tour('Capot_moteur', [(r*1.1,r*.6), (r*1.3,r*.8), (r*1.3,r*2.1), (r*1.1,r*2.3)], F, NOIR, 12); a = set(bpy.data.objects)-av; av = set(bpy.data.objects)
    tour('Tige', [(tige/2,L*.3), (tige/2,L-r*.5)], F, 'acier_poli', 8); tour('Oeil', [(0,-r*.6), (r*.8,-r*.6), (r*.8,r*.6), (0,r*.6)], repere(q, UX), 'acier', 10); viser(a, pivots[0], p, pivots[1], q); viser(set(bpy.data.objects)-av, pivots[1], q, pivots[0], p)
GL = dict(zip('ABCDEFGHIJLMNOPQRSTUVXYZÉ0123456789-.+', '00 26 40|12 32;00 06 36 45 44 33 03|33 42 41 30 00;41 30 10 01 05 16 36 45;00 06 26 44 42 20 00;40 00 06 46|03 33;00 06 46|03 33;45 36 16 05 01 10 30 41 43 23;00 06|40 46|03 43;20 26;01 10 30 41 46;06 00 40;00 06 22 46 40;00 06 40 46;10 01 05 16 36 45 41 30 10;00 06 36 45 44 33 03;10 01 05 16 36 45 41 30 10|22 40;00 06 36 45 44 33 03|23 40;01 10 30 41 42 33 13 04 05 16 36 45;20 26|06 46;06 01 10 30 41 46;06 20 46;00 46|06 40;06 23 46|23 20;06 46 00 40;40 00 06 46|03 33|27 38;10 01 05 16 36 45 41 30 10;05 26 20;05 16 36 45 44 00 40;05 16 36 45 44 33 42 41 30 10 01|33 13;30 36 02 42;46 06 03 33 42 41 30 10 01;45 36 16 05 01 10 30 41 42 33 03;06 46 10;13 04 05 16 36 45 44 33 13 02 01 10 30 41 42 33;01 10 30 41 45 36 16 05 04 13 43;13 33;20 21;13 33|22 24'.split(';')))
GL['W'] = '00 16 23 36 40'
def graver(txt, Mx, h, mat='encre', g=.16, tambour=None):
    """lettres au trait, 14 triangles pièce. tambour=(rayon, angle) : enroulées sur un cylindre d'axe X"""
    V = []; F = []; e = h/6; x0 = -(len(txt)*6-2)*e/2
    for i, c in enumerate(txt):
        for l in GL.get(c, '').split('|'):
            q = [np.array((x0+(i*6+int(a[0]))*e, (int(a[1])-3)*e)) for a in l.split()]
            for a, b in zip(q, q[1:]):
                d = (b-a)/np.linalg.norm(b-a)*g*h/2; n = np.array((-d[1], d[0])); k = len(V); V += [a-d-n, b+d-n, b+d+n, a-d+n]; F.append((k, k+1, k+2, k+3))
    if not V: return
    k = len(V); V += [V[0], V[1], V[0]+(V[2]-V[1])*2.5]; V = np.array(V); F.append((k, k+1, k+2))        # talon planté dans le support
    if tambour: r, a0 = tambour; a = a0+V[:,1]/r; V = np.c_[V[:,0], r*np.sin(a), r*np.cos(a)]; V[-1,1:] *= .9
    else: V = np.c_[V, np.full(len(V), .035)]; V[-1,2] = -.4          # décollé d'un tiers de millimètre : lisible à 3 m
    o = maillage('Gravure', V, F, mat); o.matrix_world = Mx; return o
def nappe(nom, fn, nu, nv, ep, mat, dos=None):
    """tôle courbe : fn(u, v) -> point, épaisseur ep vers l'intérieur. dos : peinture du revers"""
    P = np.array([[np.array(fn(u, v), float) for v in np.linspace(0, 1, nv)] for u in np.linspace(0, 1, nu)]); N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9); k = nu*nv; ix = lambda i, j: i*nv+j
    V = np.r_[P.reshape(-1, 3), (P-N*ep).reshape(-1, 3)]; F = [(ix(i,j), ix(i+1,j), ix(i+1,j+1), ix(i,j+1)) for i in range(nu-1) for j in range(nv-1)]; Fd = [tuple(k+a for a in f[::-1]) for f in F]
    B = [ix(i,0) for i in range(nu)]+[ix(nu-1,j) for j in range(1, nv)]+[ix(i,nv-1) for i in range(nu-2,-1,-1)]+[ix(0,j) for j in range(nv-2,0,-1)]; T = [(a, k+a, k+b, b) for a, b in zip(B, B[1:]+B[:1])]
    if dos: maillage(nom+'_revers', V, Fd, dos, lisse=40.); return maillage(nom, V, F+T, mat, lisse=40.)
    return maillage(nom, V, F+Fd+T, mat, lisse=40.)
FA = lambda y=0., x=0., z=0.: base3((x, y, z), UX, -UY)              # plan de façade : (x, z) à plat, cote vers l'avant
def demi(z): return 16.5+4.5*(z-99)/69                                 # demi-largeur du coffre à la hauteur z
def FL(s): u = V3((s*4.5,0,69)).normalized(); n = V3((s*69,0,-4.5)).normalized(); return base3((s*16.5,0,99), u.cross(n), n)   # flanc : (s*y, hauteur)
_cb = np.array(lissage([(0,11,97), (0,9.6,104), (0,9.2,112), (0,10,122), (0,12.8,132), (0,16.6,142), (0,19.2,152), (0,19.6,161), (0,17.8,168)], 60))
dosy = lambda z: float(np.interp(z, _cb[:,2], _cb[:,1]))               # profil du dos : taille prise au-dessus des basques, voûte aux épaules
cde = lambda z: 2.2+.24*(dosy(z)-9.2)                                  # pan coupé des angles arrière
def FD(z, x=0., d=0.): return base3((0,dosy(z),z), -UX, V3((0,1.2,dosy(z-.6)-dosy(z+.6))))@Matrix.Translation((-x,0,d))      # repère du dos à la hauteur z
PD = lambda x, z, d=0.: FD(z, x, d)@V3((0,0,0))
def axe(p, ax, r, L, mat, vs=4, cap=OR):
    """articulation légère : tambour rainuré, chapeaux vissés"""
    p = V3(p); ax = V3(ax).normalized(); h = L/2; b = r*.09; tour('Moyeu', [(r*.7,-h), (r,-h+b)]+([(r,-h*.35), (r*.9,-h*.3), (r*.9,h*.3), (r,h*.35)] if r > 2.95 else [])+[(r,h-b), (r*.7,h)], repere(p, ax), mat, 13)
    for s in (1,-1): G = repere(p+ax*s*h, ax*s); tour('Chapeau', [(r*.8,-.1), (r*.8,r*.08), (r*.34,r*.12), (r*.3,r*.3), (0,r*.3)], G, cap, 10); couronne_vis(G, r*.57, vs, max(.12, r*.085), r*.1, tete='fendue')

# ---------------- pivots
H = {s: V3((s*11, 1, 95)) for s in (1,-1)}; K = {s: V3((s*12, 15.5, 53)) for s in (1,-1)}; A = {s: V3((s*12, -3, 10)) for s in (1,-1)}
T = pivot('coffre', (0, 1, 95)); S0, E0, W0 = V3((0,9,176)), V3((0,25,193)), V3((0,-25,189.5))
EP = pivot('epaule_col', S0, T); CO = pivot('coude_col', E0, EP); PO = pivot('poignet_col', W0, CO); CLE = pivot('cle', (0,-25,174), PO)
MO = {s: pivot('mors_'+'gd'[s > 0], (s*2.4, -25, 176.6), PO) for s in (1,-1)}
CU, TI, PI, BA = {}, {}, {}, {}
for s in (1,-1): n = 'gd'[s < 0]; CU[s] = pivot('cuisse_'+n, H[s], T); TI[s] = pivot('tibia_'+n, K[s], CU[s]); PI[s] = pivot('pied_'+n, A[s], TI[s]); BA[s] = pivot('basque_'+n, (s*10, 12.3, 101.5), T)
B0, P0 = V3((0,9,96.5)), V3((0,48,4)); G0 = B0.lerp(P0, .46)+V3((0,1,.4)); BH = pivot('bequille_haut', B0, T); BB = pivot('bequille_bas', G0, BH); SA = pivot('sabot', P0, BB)
VO = pivot('volet_guichet', (0,-14.2,150), T); TR = pivot('tiroir', (0,-14,147.5), T); AV = pivot('avis', (0,-.6,148.5), TR); PAU = pivot('volet_niche', (8.7,-16,160.5), T)
DR = [pivot(f'tambour_{i}', (-11.6+i*1.98,-14.5,160.5), T) for i in range(6)]
BR = pivot('epaule_pince', (-24.4,2,134), T); CB = pivot('coude_pince', (-24.4,10,110), BR); PB = pivot('poignet_pince', (-24.4,-13,113), CB); MB = {s: pivot('mors_batterie_'+'hb'[s < 0], (-24.4,-15,113+s*2.6), PB) for s in (1,-1)}
CH = pivot('compte_pose', (20.8,-9,141), T); INT = pivot('renvoi_epaule', (0,0,0), T); MOT = pivot('pignon_epaule', (0,0,0), T)

# ================= coffre
with pris(T):
    sec = lambda z, w, y0, y1, c: [(w-c,y0,z), (w,y0+c,z), (w,y1-c,z), (w-c,y1,z), (-w+c,y1,z), (-w,y1-c,z), (-w,y0+c,z), (-w+c,y0,z)]
    secd = lambda z, w, e=0.: sec(z,w,-15-e,dosy(min(z,168))+e,3)[:2]+sec(z,w,-15-e,dosy(min(z,168))+e,cde(min(z,168)))[2:6]+sec(z,w,-15-e,dosy(min(z,168))+e,3)[6:]
    ZN = [99,104,110,117,124,131,138,145,152,160,168]; V = [p for z in ZN for p in secd(z, demi(z))]+secd(168,21.7,.7)+sec(172,15,-9.5,13.6,3.4); k0 = 8*len(ZN)
    maillage('Coffre', V, [(j*8+i, j*8+i+1, j*8+i+9, j*8+i+8) for j in range(len(ZN)-1) for i in range(7) if i != 1]+[(k0+i, k0+(i+1) % 8, k0+8+(i+1) % 8, k0+8+i) for i in range(8)]+[tuple(range(k0+8,k0+16)), tuple(range(k0+7,k0-1,-1)), tuple(range(7,-1,-1))], NOIR, lisse=30.)
    balayage('Corniche', [V3(p) for p in secd(168,21)], [(-.4,-1.), (.55,-1.), (.7,-.55), (1.05,-.3), (1.15,.35), (.4,.7), (-.4,.7)][::-1], OR, ferme=True)
    boite('Semelle', (0,-1.9,98.6), (32,25.2,2.2), OS, .5)
    for s in (1,-1):
        for y, c in ((-15.05,3), (-12,0)): barre('Filet', (s*(16.5-c), y, 99.6), (s*(21-c), y, 167.4), .24, OR, n=5)
        for q in (0, 1): tuyau('Filet_dos', [V3((s*(demi(z)-cde(z)*q), dosy(z)-cde(z)*(1-q), z)) for z in [99.6]+ZN[1:-1]+[167.4]], .26, OR, lisse=False, n=5)
    # façade percée, plastron d'émail
    fen = [(-6.2,106.2), (6.2,106.2), (7.4,130.4), (-7.4,130.4)]; D = rectangle(12.4,4.3,.6,-6.65,160.5); GU = rectangle(22,6,.8,0,149.7); LE = cercle(8.7,160.5,4.5,22); FE = [rectangle(.95,5.4,.4,-10.6+i*1.75,140.4) for i in range(6)]
    plaque('Facade', [[(13.5,99.6), (18,167.9), (-18,167.9), (-13.5,99.6)], D, GU, LE, fen]+FE, .5, FA(-14.9), NOIR, .1)
    em = arrondir([(16.6,143), (17.1,164.6), (14.9,166.8), (-14.9,166.8), (-17.1,164.6), (-16.6,143), (-9.4,134.2), (9.4,134.2)], .6, ferme=True); g = lambda c, k: [(c0[0]+(x-c0[0])*k, c0[1]+(y-c0[1])*k) for c0 in [np.mean(c, 0)] for x, y in c]
    plaque('Plastron', [em, D, GU, LE]+FE, .5, FA(-15.3), 'email_blanc', .14)
    balayage('Jonc_plastron', [V3((x*1.018,-15.35,150.5+(z-150.5)*1.022)) for x, z in em], [(-.22,-.3), (.22,-.3), (.22,.2), (0,.4), (-.22,.2)][::-1], OR, haut=-UY, ferme=True)
    plaque('Fond_noir', [[(16,136), (17,167), (-17,167), (-16,136)]], .2, FA(-9.5), 'trou')
    # compteur : cadre, verre, capot plombé
    plaque('Cadre_compteur', [rectangle(14.2,6.1,.9,-6.65,160.5), rectangle(12.0,3.9,.5,-6.65,160.5)], 1.5, FA(-16.1), OR, .3); plaque('Verre_compteur', [rectangle(12.4,4.3,.4,-6.65,160.5)], .12, FA(-16.75), 'verre', .02)
    for x in (-13.2,-.1):
        for z in (158,163): vis((x,-16.85,z), -UY, .19, tete='fendue', rondelle=False)
    barre('Arbre_tambours', (-13.2,-14.5,160.5), (-.2,-14.5,160.5), .5, 'acier_poli')
    tuyau('Fil_plomb', [(-13.2,-17,163.1), (-13.9,-17.3,164.6), (-13.3,-17.1,165.6)], .07, 'acier', lisse=False, n=4); tour('Plomb', arrondir([(0,-.25), (.62,-.25), (.62,.25), (0,.25)], .1), repere((-13.4,-15.7,165.3), -UY), 'zinc', 10)
    # lampe de lecture sous capot, au-dessus du livret
    nappe('Capot_lampe', lambda u, v: (-6.65+(u-.5)*11, -15.4-2.1*math.sin(v*1.9), 155.1+1.5*math.cos(v*1.9)), 2, 7, .14, OR); 
    for x in (-12.15,-1.15): boite('Joue_lampe', (x,-16.3,155.6), (.3,2.1,1.9), OR, .2)
    barre('Tube_lampe', (-12.2,-16.5,155.4), (-1.1,-16.5,155.4), .36, 'lampe', n=8)['intensite'] = 1.; lampe((-6.6,-18.4,154), 12., (1.,.7,.38), 2.2, (0,-.35,-1), 110)
    # guichet : cadre, seuil poli
    plaque('Cadre_guichet', [rectangle(24.4,8,1.2,0,149.7), rectangle(21.6,5.8,.7,0,149.7)], 1.1, FA(-15.9), OR, .3); boite('Seuil', (0,-16.4,146.2), (22.4,1.9,.7), 'acier_poli', .2)
    for x in (-11.6,11.6):
        for z in (146.4,153): vis((x,-16.4,z), -UY, .2, tete='fendue', rondelle=False)
    g = np.random.default_rng(7); V = []; [V.extend([(x+.22*math.cos(a), y+.22*math.sin(a), 146.535+.09*math.sin(a+q)) for a in np.arange(5)*1.2566]) for x, y, q in zip(g.uniform(-9.6,9.6,13), g.uniform(-17.1,-15.9,13), g.uniform(0,6,13))]
    maillage('Confettis', V, [tuple(range(i*5,i*5+5)) for i in range(13)], 'cuivre', lisse=5.)          # rognures du poinçon, restées dans la rainure
    # voix : six anches derrière la grille
    boite('Sommier', (-6.2,-14.2,143.2), (10.4,1.4,.8), OS, .1)
    for i in range(6): h = 5.4-i*.45; boite('Anche', (-10.6+i*1.75,-13.6,143-h/2), (.5,.16,h), OR, .04)
    plaque('Cadre_voix', [rectangle(11.4,7.4,.8,-6.2,140.4), rectangle(10.3,6.2,.5,-6.2,140.4)], .5, FA(-15.6), OS, .12)
    # bosse : le tiroir ajouté sous la niche, tôle d'une autre main
    boite('Bosse', (8.4,-17.2,140.6), (11,5.2,9), 'tole', .5); plaque('Collerette_bosse', [rectangle(13,10.8,.5,8.4,140.6)], .3, FA(-15.6), 'tole', .08)
    for a, b in (((2.4,135.6),(14.4,135.6)), ((2.4,145.6),(14.4,145.6)), ((2.4,137.4),(2.4,143.8)), ((14.4,137.4),(14.4,143.8))): rivets_ligne((a[0],-15.75,a[1]), (b[0],-15.75,b[1]), -UY, 1.7, .2, 'fer_noir')
    plaque('Face_bosse', [rectangle(9.6,7.4,.4,8.4,140.6)], .24, FA(-19.85), 'tole', .08); tour('Entree_cle', [(.62,0), (.62,.22), (.3,.25), (.3,.05), (0,.05)], repere((11.2,-19.9,140.6), -UY), 'laiton_mat', 10)
    # niche à portraits : boule, objectif, iris
    Fn = repere((8.7,-16,160.5), -UY); tour('Collet_niche', arrondir([(4.3,-1.5), (4.3,.1), (5.5,.1), (5.75,-.15), (5.75,-.7), (4.5,-.8)][::-1], .1), Fn, OR); couronne_vis(Fn, 5.15, 8, .16, .1, tete='fendue')
    tour('Boule', [(4.25*math.sin(a), 4.25*math.cos(a)) for a in np.linspace(2., .62, 8)], Fn, OS); tour('Objectif', arrondir([(2.35,2.6), (2.75,3.3), (2.75,4.55), (2.5,4.75), (2.2,4.75), (2.05,4.2), (2.05,3.)], .1), Fn, OS, 18); bague(Fn@V3((0,0,4.35)), -UY, 2.95, .38, 2.7); tour('Lentille', [(2.1*math.sin(t), 3.45+.75*math.cos(t)) for t in np.linspace(1.57,0,5)], Fn, 'verre')
    for i in range(7): maillage('Lame_iris', [(q*math.cos(a), q*math.sin(a), h) for q, a, h in ((2.08,-.15,3.02), (2.08,.45,3.06), (2.08,1.05,3.12), (1.2,1.35,3.2), (1.2,.45,3.1))], [(0,1,2,3,4)], 'acier', lisse=5.).matrix_world = Fn@Matrix.Rotation(i*2*math.pi/7, 4, 'Z')
    tour('Fond_chambre', [(2.62,2.95), (0,2.95)], Fn, 'arc', 14)['intensite'] = 1.3; ancre('regard', (8.7,-20.6,160.5), -UY, parent=T)          # la plaque argentée renvoie un jour froid
    for s in (1,-1): vis((8.7+s*5.0,-17.2,160.5), UX*s, .3, tete='fendue')
    # horlogerie visible : barillet de 30 h, rouage, échappement, balancier
    plaque('Platine', [[(-7.6,105.4), (7.6,105.4), (8.4,131.2), (-8.4,131.2)]], .3, FA(-9.6), 'email_blanc', .05); boite('Veilleuse', (0,-14.2,130.62), (9,.7,.6), 'lampe', .1)['intensite'] = .7; lampe((0,-14.4,128.6), 5., (1.,.74,.42), .7, (0,.35,-1), 120, parent=T)          # l'huissier éclaire son horloge : le débiteur voit l'heure tourner
    for p0, p1 in (((-7.4,105.6),(7.4,105.6)), ((8.2,131),(-8.2,131)), ((-7.4,105.6),(-8.2,131)), ((7.4,105.6),(8.2,131))): boite('Joue_vitrine', ((p0[0]+p1[0])/2,-12.2,(p0[1]+p1[1])/2), (max(.3,abs(p0[0]-p1[0])),5.4,max(.3,abs(p0[1]-p1[1]))), OS, .05)
    f2 = lambda d: [(-6.2-d,106.2-d), (6.2+d,106.2-d), (7.4+d,130.4+d), (-7.4-d,130.4+d)]; plaque('Cadre_vitrine', [arrondir(f2(1.3), .5, ferme=True), arrondir(f2(-.25), .5, ferme=True)], .9, FA(-15.6), OR, .25); plaque('Vitre', [f2(.2)], .14, FA(-15.45), 'verre', .02)
    for x, z in f2(.55): vis((x,-16,z), -UY, .2, tete='fendue', rondelle=False)
    M0 = repere((-1.4,-11.6,112), -UY); M0 = base3((-1.4,-11.6,112), UX, -UY); denture('Barillet', .2, 48, .5, M0, OR, .03, trou=1., bras=5); tour('Tambour_barillet', arrondir([(0,-1.6), (3.2,-1.6), (3.2,-.4), (0,-.4)], .15), M0, OR); M1, f1 = engrener(M0, .2, 48, 12, math.radians(62)); denture('Pignon_1', .2, 12, .6, M1@Matrix.Rotation(f1,4,'Z'), 'acier', -.12, trou=.3)
    M1b = M1@Matrix.Translation((0,0,.9)); denture('Moyenne', .2, 30, .4, M1b@Matrix.Rotation(f1,4,'Z'), OR, -.12, trou=.35, bras=5); M2, f2_ = engrener(M1b, .2, 30, 12, math.radians(118), f1); denture('Pignon_2', .2, 12, .5, M2@Matrix.Rotation(f2_,4,'Z'), 'acier', .3, trou=.3)
    Ec = M2@Matrix.Translation((0,0,-1.1)); o = plaque('Roue_echappement', [[(r*math.cos(a), r*math.sin(a)) for i in range(15) for r, a in ((2.1, i*.41888), (1.6, i*.41888+.08), (1.6, i*.41888+.34))], cercle(0,0,.3,8)], .2, Ec, OR, .03); rotor(o, .3)
    c2 = M2.translation; bal = V3((-2.6,-12.4,126.3)); Fb = base3(bal, UX, -UY); o = plaque('Balancier', [cercle(0,0,2.9,24)]+[[(2.45*math.cos(a), 2.45*math.sin(a)) for a in np.linspace(q+.09, q+2*math.pi/3-.09, 8)]+[(.5*math.cos(q+1.05), .5*math.sin(q+1.05))] for q in (0, 2.0944, 4.1888)], .35, Fb, OR, .08); oscillant(o, 1.9, 1.25)
    tuyau('Spiral', [Fb@V3((r*math.cos(a), r*math.sin(a), .4)) for r, a in zip(np.linspace(.2,1.7,28), np.linspace(0,18,28))], .05, 'acier_poli', lisse=False, n=4)
    for c, r in ((M0.translation,.5), (M1.translation,.32), (c2,.32), (bal,.28)): barre('Arbre', (c.x,-9.5,c.z), (c.x,-13.6,c.z), r, 'acier_poli')
    for c0, c1 in ((M0.translation, M1.translation), (bal, c2)): p, q = V3((c0.x,-13.3,c0.z)), V3((c1.x,-13.3,c1.z)); plaque('Pont', [capsule((q-p).length, 1., .8)], .3, base3(p, q-p, -UY), 'laiton_mat', .08); [vis(V3((k.x,-13.5,k.z)), -UY, .3, 'acier', 'fendue', False) for k in (p, q)]
    # voltmètre, trou de remontage, plaques
    cadran(repere((-11.8,-15.05,124), -UY), 2.7, 30, 26, 23, 30, animer=(.015,.7)); graver('V', FA(-16.42,-11.8,122.8), .8)
    tour('Entree_remontage', arrondir([(1.9,-.1), (1.9,.3), (1.1,.5), (1.05,-.2)], .08), repere((11.9,-15.05,124), -UY), OR); boite('Carre_8', (11.9,-15.4,124), (.8,1.4,.8), 'acier_poli', .1); graver('30 H', FA(-15.17,11.9,120.9), .8, OR)
    plaque('Plaque_fonderie', [rectangle(19,3.6,.3,0,102.2)], .24, FA(-15.2), 'laiton_mat', .06); graver('IV-2207', FA(-15.34,0,103), 1.05); graver('PROPRIÉTÉ DE LA FONDERIE', FA(-15.34,0,101.2), .62)
    for x in (-8.9,8.9): vis((x,-15.3,102.2), -UY, .16, tete='fendue', rondelle=False)
    graver('SAISIE 6 TH', FA(-15.57,-4.7,135.45), .86, 'encre_rouge')
    # flancs : portes de caisse, panneaux hauts, ouïes, charnières
    for s in (1,-1):
        F = FL(s); n = F.to_3x3()@UZ; plaque('Porte_caisse', [rectangle(17.2,30,.8,-2.2*s,19)]+([rectangle(12.4,14,.6,-1.2,25.3)] if s > 0 else []), .5, F@Matrix.Translation((0,0,.2)), NOIR, .14); plaque('Panneau_flanc', [arrondir([(-10.8*s,36.7), (-10.8*s,65.3)]+[(s*(dosy(z)-cde(z)-1.7), z-99) for z in (164.2,158,151,144,135.7)], .5, ferme=True)[::-s]], .5, F@Matrix.Translation((0,0,.2)), NOIR, .14)
        for ys, zs in (((-9.8,5.8), (6,32)), ((-9.8,7.8), (38.6,63.6))): [vis(F@V3((y*s,z,.45)), n, .26, tete='fendue', rondelle=False) for y in ys for z in zs]
        for z in (10,27): barre('Charniere', F@V3((6.3*s,z-2,.5)), F@V3((6.3*s,z+2,.5)), .45, OR, n=8)
        yp, zp = (-9.2*s, 22) if s > 0 else (-8*s, 16); barre('Poignee', F@V3((yp,zp,1.7)), F@V3((yp,zp+6,1.7)), .35, OR, n=8); [barre('Pied_poignee', F@V3((yp,z,.3)), F@V3((yp,z,1.7)), .3, OR, n=6) for z in (zp+.4,zp+5.6)]
        # revers à pointe : pare-suie du compteur et du guichet
        X = V3((s,.2,0)); W = lambda x, z, d=0: V3((0,-15.75,z))+V3((s*x,(x-16.5)*.2,0))-UY*d; ct = [(12.8,128.6), (15.8,141.6), (17.0,150), (17.3,165.5), (17.4,170.2), (22.4,169.6), (23.1,166.2), (26.9,164.9), (26.3,156.5), (22.9,144.5), (17.6,133.4)]
        Mr = base3(W(16.5,150), X*s if s > 0 else -X, V3((0,-1,0))); inv = Mr.inverted(); q = [inv@W(x,z) for x, z in ct]; plaque('Revers', [arrondir([(a.x,a.y) for a in q], .5, ferme=True)], .55, Mr, NOIR, .16)
        tuyau('Passepoil', [W(x,z,.1) for x, z in ct[4:]+ct[:1]], .24, OR, lisse=False, n=5); [vis(W(x,z,.28), -UY, .22, OR, 'fendue', False) for x, z in ((18.6,164), (18.4,152), (17.3,141.5))]
        # col droit : écran d'arbre d'épaule, bas devant, haut dans le dos, doublé de rouge ; fendu au milieu pour laisser basculer le col de cygne
        cb = lissage([(17.2,-16,168.3), (20.4,-15.2,168.3), (22,-11.5,168.3), (22,-2,168.3), (21.9,9,168.3), (21.2,14,168.3), (17.6,17.8,168.3), (11.5,18.5,168.3), (5.6,18.5,168.3)], 81)
        def co(u, v): i = min(79, int(round(u*80))); p = cb[i]; t = (cb[i+1]-cb[max(0,i-1)]).normalized(); p = cb[int(round(u*80))]; h = float(np.interp(u, (0,.14,.4,.62,.8,.95,1), (2.6,4.4,6.6,9.2,10.2,9.4,7.6))); e = h*(.05*v+.42*v*v); return (s*(p[0]+t.y*e), p[1]-t.x*e, p[2]+h*v)
        nappe('Col_droit', co if s > 0 else (lambda u, v: co(1-u, v)), 17, 5, .3, NOIR, 'peinture_rouge'); tuyau('Jonc_col', [V3(co(0,v)) for v in (0,.5)]+[V3(co(u,1)) for u in np.linspace(0,1,17)]+[V3(co(1,v)) for v in (.5,0)], .26, OR, lisse=False, n=5)
        for u in (.3,.5): vis(V3(co(u,.16))+UX*s*.02, UX*s, .24, OR, 'fendue', False)
        vis(V3(co(.9,.16))+UY*.02, UY, .24, OR, 'fendue', False)
    # caisse nickel-fer visible : éléments, barrettes, bornes ; on lit sa charge sans l'ouvrir
    F = FL(1); n = F.to_3x3()@UZ; q = [(-12,0)]+[(dosy(z)-cde(z), (z-99)*1.0021) for z in ZN]+[(-12,69.15)]; plaque('Tole_flanc', [q, rectangle(12.8,14.4,.6,-1.2,25.3)], .3, F@Matrix.Translation((0,0,-.13)), NOIR, .03)
    boite('Alveole', (-1.2,25.3,-5.2), (14,15.6,.3), 'trou', .05, F); boite('Tablette_caisse', (-1.2,17.9,-2.6), (13.6,.6,5.4), OS, .1, F)
    for i in range(4): y = -5.7+i*3; boite('Element', (y,23.2,-3.1), (2.75,10.2,3.6), 'zinc', .25, F); tour('Borne', arrondir([(.62,-.2), (.62,.5), (.3,.6), (.3,1.3), (0,1.3)], .08), F@Matrix.Translation((y,28.2,-2.8))@Matrix.Rotation(-math.pi/2, 4, 'X'), 'cuivre' if i % 2 else 'porcelaine', 8)
    for y in (-4.2,1.8): boite('Barrette', (y,28.9,-2.8), (3.9,.35,.9), 'cuivre', .08, F)
    tuyau('Cable_caisse', [F@V3((3.4,29,-2.8)), F@V3((4.6,30.4,-2.4)), F@V3((5.,32.6,-1.6)), F@V3((4.6,33.4,-1))], .34, 'peinture_rouge', n=6); plaque('Etiquette', [rectangle(6.4,2.6,.2)], .12, F@Matrix.Translation((-2.7,22.4,-1.26)), 'laiton_mat', .03); graver('300 WH', F@Matrix.Translation((-2.7,22.4,-1.18)), 1.05)
    plaque('Cadre_caisse', [rectangle(14.2,15.8,1.2,-1.2,25.3), rectangle(12.2,13.8,.6,-1.2,25.3)], .4, F@Matrix.Translation((0,0,.55)), OR, .12)
    for y in (-4.2,-1.2,1.8): barre('Barreau_caisse', F@V3((y,18.2,.5)), F@V3((y,32.4,.5)), .22, OR, n=6)
    for y, z in ((-7.6,18.2),(5.2,18.2),(-7.6,32.4),(5.2,32.4)): vis(F@V3((y,z,.75)), n, .19, tete='fendue', rondelle=False)
    # rapiéçage du flanc droit : le coin enfoncé par une porte claquée
    plaque('Piece_flanc', [[(-3,57), (7.4,56), (7.8,66.4), (-2,67)]], .3, FL(-1)@Matrix.Translation((0,0,.55)), 'tole', .06); [rivets_ligne(FL(-1)@V3((a,b,.68)), FL(-1)@V3((c,d,.68)), FL(-1).to_3x3()@UZ, 2, .2, 'fer_noir') for a, b, c, d in ((-2.2,57.6,6.8,56.7), (-1.3,66.3,7.2,65.8))]
    for i in range(9): boite('Ouie', (-1,48.5+i*1.35,.75), (15,.9,.7), NOIR, .12, FL(1))
    vapeur((21.5,3,152), UX, .12, .08, .25, 'chaleur')
    # burette à bec, pendue au creux du dos : il graisse son empreinte tous les soirs
    Bu = FD(113,-8,3.1)@Matrix.Rotation(-math.pi/2, 4, 'X'); tour('Burette', arrondir([(0,-3.6), (2.9,-3.6), (3.,-3.2), (2.7,-.6), (1.2,1.8), (.75,2.2), (.75,3), (0,3)], .15), Bu, 'cuivre', 12); tuyau('Bec_burette', [Bu@V3(q) for q in ((0,0,2.8), (.2,0,5), (1.2,0,7.4), (2.8,0,9))], .3, OR, rayons=np.linspace(1.3,.45,10), n=6)
    barre('Berceau_burette', PD(-4.9,110.4,3.1), PD(-11.1,110.4,3.1), .3, OS, n=6); [barre('Patte_burette', PD(x,110.4,.2), PD(x,110.4,3.1), .3, OS, n=6) for x in (-5,-11)]
    # dos : porte cintrée, ouïes, prise de charge, plaque
    nappe('Porte_dos', lambda u, v: PD(12.3-24.6*u, 104+60*v, .5), 3, 14, .6, NOIR); [vis(PD(x,z,.5), FD(z).to_3x3()@UZ, .28, tete='fendue', rondelle=False) for x in (-11.4,11.4) for z in (105.5,118,131,144,162.5)]
    for i in range(7): boite('Ouie_dos', (0,0,.75), (16,1.05,.7), NOIR, .14, FD(115.5+i*1.75))
    boite('Boite_prise', (0,0,1.6), (8,9,3), OS, .4, FD(136.2,7)); plaque('Couvercle_prise', [rectangle(7,8,.5)], .4, FD(136.2,7,3.2), OR, .1); [boite('Lame_prise', (x,-1,4), (.5,3,2.4), 'cuivre', .1, FD(136.2,7)) for x in (-1.6,1.6)]; ancre('prise_courant', PD(7,135.4,5), UY, parent=T)
    Mp = FD(136.6,-5.4,.7); plaque('Plaque_dos', [rectangle(11,6,.4)], .5, Mp, 'email_blanc', .08); graver('ÉTUDE', Mp@Matrix.Translation((0,1.1,.27)), 1.5); graver('SECTEUR II', Mp@Matrix.Translation((0,-1.5,.27)), .9, 'encre_rouge')
    tuyau('Conduite_charge', [PD(x,z,d) for x, z, d in ((7,133,1.6), (7,130.6,1.5), (7.5,129.6,1.4), (9.9,128.6,1.1), (10.5,127.6,1.), (10.6,122,1.), (10.6,114,1.), (10.6,106,1.), (10.6,101.5,-.3))], .5, 'cuivre', lisse=False, n=7); [bague(PD(10.6,z,1.), FD(z).to_3x3()@UY, .85, .5) for z in (124,107)]
    # compte-temps : le rouage qui facture la visite, sous verre plombé dans la voûte du dos. 48 dents, 12, 30, 12, volant à ailettes
    Fo = FD(153.4); tour('Tambour_compte', [(9.7,-1.6), (9.7,.9), (9.,1.2), (9.,3.5), (9.6,3.8), (9.6,4.7), (8.3,5.), (8.,4.5), (8.,.7)], Fo, OR, 28); tour('Fond_compte', [(8.1,.75), (0,.75)], Fo, 'email_blanc', 24); tour('Verre_compte', [(8.2,4.3), (4.5,4.6), (0,4.7)], Fo, 'verre', 20); couronne_vis(Fo, 9.35, 6, .2, .95, tete='fendue', a0=.4)
    at = lambda M_, z: M_@Matrix.Translation((0,0,z)); C0 = Fo@Matrix.Translation((-2.4,-1.4,0)); denture('Compte_48', .2, 48, .4, at(C0,1.7), OR, .05, trou=.4, bras=5); C1, g1 = engrener(C0, .2, 48, 12, math.radians(38)); denture('Compte_12a', .2, 12, .55, at(C1,1.7)@Matrix.Rotation(g1,4,'Z'), 'acier', -.2, trou=.3)
    denture('Compte_30', .2, 30, .4, at(C1,2.6)@Matrix.Rotation(g1,4,'Z'), OR, -.2, trou=.35, bras=3); C2, g2 = engrener(C1, .2, 30, 12, math.radians(-62), g1); denture('Compte_12b', .2, 12, .55, at(C2,2.6)@Matrix.Rotation(g2,4,'Z'), 'acier', .5, trou=.3)
    rotor(plaque('Volant_ailettes', [[(-2.3,-.75), (-.5,-.35), (.5,-.35), (2.3,-.75), (2.3,.75), (.5,.35), (-.5,.35), (-2.3,.75)]], .25, at(C2,3.3), 'cuivre', 0.), .5)
    for c, r_ in ((C0,.42), (C1,.32), (C2,.32)): barre('Arbre', at(c,.6).translation, at(c,3.8).translation, r_, 'acier_poli', n=8)
    p, q = at(C0,3.6).translation, at(C1,3.6).translation; plaque('Pont', [capsule((q-p).length, 1.1, .8)], .3, base3(p, q-p, Fo.to_3x3()@UZ), 'laiton_mat', 0.); [vis(at(c,3.75).translation, Fo.to_3x3()@UZ, .34, 'acier', 'fendue', False) for c in (C0,C1)]
    tuyau('Fil_plomb', [Fo@V3(q) for q in ((-3.6,-8.4,4.7), (-4.4,-9.6,5.), (-4.2,-10.6,3.6), (-3.4,-9.,2.4))], .07, 'acier', lisse=False, n=4); tour('Plomb', [(0,-.3), (.7,-.3), (.7,.3), (0,.3)], Fo@Matrix.Translation((-4.4,-9.8,4.5)), 'zinc', 10)
# tambours chiffrés
for i, d in enumerate(DR):
    with pris(d):
        c = V3((-11.6+i*1.98,-14.5,160.5)); tour('Tambour', [(.5,-.9), (2.,-.86), (2.,.86), (.5,.9)], repere(c, UX), 'peinture_creme' if i == 2 else 'email_blanc', 20)          # le chiffre des milliers a jauni : il bouge peu
        v = (0,0,4,3,1,8)[i]; [graver(str((v+k) % 10), base3(c, UX, UZ), .92, 'encre', .15, (2.02, math.pi/2+k*math.pi/5)) for k in range(10)]
with pris(VO):
    plaque('Volet', [rectangle(22.6,6.1,.5,0,150.2)], .45, FA(-14.1), OR, .12); boite('Bouton_volet', (0,-14.6,148), (3,.8,.7), OR, .2); [barre('Nervure', (-10,-14.4,z), (10,-14.4,z), .16, OR, n=6) for z in (150.2,151.6)]
with pris(TR):
    boite('Fond_tiroir', (0,-7.6,147.3), (20.4,17,.35), 'acier', .08); boite('Levre', (0,-15.7,147.6), (20.8,.6,1.2), 'acier_poli', .15); [boite('Joue_tiroir', (x,-7.6,147.8), (.4,17,1.2), 'acier', .08) for x in (-10.1,10.1)]
    barre('Poincon', (7,-13,146.6), (7,-13,148.2), .3, 'bronze')
with pris(AV):
    boite('Avis', (0,-6.2,148.47), (15,13,.16), 'fer_blanc', .02); FV = base3((0,-6.2,148.56), UX, UZ); plaque('Bandeau', [rectangle(14.2,3.4,0,0,4)], .04, FV, 'encre_rouge', .01); graver('AVIS DE SAISIE', FV@Matrix.Translation((0,4,.04)), 1., 'email_blanc'); graver('FRAIS 6 + 2 TH', FV@Matrix.Translation((0,.7,.02)), 1.); graver('PAYEZ SOUS 3 JOURS', FV@Matrix.Translation((0,-1.7,.02)), .76); graver('VANNE FERMÉE SINON', FV@Matrix.Translation((0,-3.8,.02)), .76)
with pris(PAU):
    c = V3((8.7,-16,160.5)); nappe('Volet_niche', lambda u, v: c+V3((math.cos(math.pi*u), -math.sin(math.pi*u)*math.cos(.35+v*1.55), math.sin(math.pi*u)*math.sin(.35+v*1.55)))*4.75, 13, 7, .22, OR)
    for s in (1,-1): tour('Oreille', arrondir([(0,-.3), (1.05,-.3), (1.05,.3), (0,.3)], .1), repere(c+UX*s*4.75, UX*s), OR)
# compte-pose à sa chaînette
with pris(CH):
    P = [(20.8,-9,141-i*1.02) for i in range(10)]; [tuyau('Maillon', [V3(p)+(UX if i % 2 else UY)*.32*math.cos(a)+UZ*.62*math.sin(a) for a in np.linspace(0,2*np.pi,7)], .12, OR, lisse=False, n=3, bouts=False) for i, p in enumerate(P)]
    cadran(repere((20.3,-9,128.6), UX), 2.15, 40, 40, 12, 20, animer=(.05,1.)); tour('Poussoir', [(.5,0), (.5,.9), (.75,1.), (.75,1.6), (0,1.7)], repere((21.1,-9,130.8), UZ), OR, 8)
with pris(T):
    barre('Crochet', (19.2,-9,141.5), (21.4,-9,141.5), .3, 'acier', n=8)
    # ceinture des six empreintes, burette
    F = FL(1); zc = 14.2; barre('Rail_empreintes', F@V3((-10.4,zc,1.6)), F@V3((6.8,zc,1.6)), .45, OR); [barre('Patte_rail', F@V3((y,zc,.2)), F@V3((y,zc,1.6)), .4, OR) for y in (-9.9,-3.2,6.4)]
    for i in range(6): y = -9+i*2.9; q = F@V3((y,zc,1.75)); r = (.62,.7,.78,.86,.95,1.04)[i]; tour('Empreinte', [(0,.7), (.6,.7), (.6,-.4), (r+.25,-.7), (r+.25,-3.), (0,-3.1)], Matrix.Translation(q), 'acier', 8); boite('Carre', q+UZ*-2.6, (r*1.3,r*1.3,4), 'acier_poli', .08)

# ================= col de cygne
YZ = lambda p, x: base3((x, p[1], p[2]), UY, UX)
with pris(T):
    tour('Embase_col', arrondir([(8,-.6), (8,.5), (7.4,1.), (0,1.)], .2), repere((0,7,171.9), UZ), OR, mod=None); couronne_vis(repere((0,7,171.9), UZ), 6.9, 8, .26, .95)
    Mi, fi = engrener(YZ(S0,6.1), .1, 60, 12, math.radians(160)); Mi2 = Mi@Matrix.Translation((0,0,1.05)); Mm, fm = engrener(Mi2, .1, 48, 12, math.radians(196), fi)
    ci, cm = Mi.translation, Mm.translation
    for x, L in ((4.7, 1), (-4.7, 0)): plaque('Flasque_col', [arrondir([(12.6,172.5), (12.6,176.5), (10.6,179.4), (7.6,179.4)]+([(4,180), (0,179), (0,172.5)] if L else [(5,177), (3.6,172.5)]), .7, ferme=True)], .8, base3((x,0,0), UY, UX), NOIR, .15)
    barre('Axe_epaule', (-7,9,176), (7.6,9,176), .7, 'acier_poli'); barre('Axe_renvoi', (4.4,ci.y,ci.z), (8,ci.y,ci.z), .35, 'acier_poli'); barre('Arbre_moteur', (0,cm.y,cm.z), (8.2,cm.y,cm.z), .3, 'acier_poli')
    tour('Moteur_col', arrondir([(0,-10.4), (1.4,-10.4), (2.3,-9.8), (2.3,-7.2), (2.15,-7), (2.15,-1), (2.3,-.8), (2.3,0), (0,0)], .12), repere((4.4,cm.y,cm.z), UX), OR); boite('Berceau', (-1,cm.y,173.1), (6,3.6,2.4), OS, .3)
    flexible([(-5.8,cm.y,cm.z), (-8,cm.y+1,175.5), (-8.5,5,173), (-8,8,172)], .35, OS)
    for i, r in enumerate((.0,)): barre('Cliquet_axe', (-7.4,4.4,178.2), (-4.4,4.4,178.2), .3, 'acier_poli'); plaque('Cliquet', [capsule(2.2, .5, .22)], .4, base3((-6.1,4.4,178.2), (0,1,.12), UX), 'acier', .08)
    boite('Support_cliquet', (-5.2,4.6,177.2), (.8,2,3), NOIR, .2)
with pris(INT): denture('Pignon_12', .1, 12, 1.1, Mi@Matrix.Rotation(fi,4,'Z'), 'acier', trou=.25); denture('Roue_48', .1, 48, .6, Mi2@Matrix.Rotation(fi,4,'Z'), OR, trou=.3, bras=5)
with pris(MOT): denture('Pignon_moteur', .1, 12, .7, Mm@Matrix.Rotation(fm,4,'Z'), 'acier', trou=.25)
for p, c in ((INT, ci), (MOT, cm)): p.matrix_world = Matrix.Translation((c.x,c.y,c.z)) if 0 else p.matrix_world
with pris(EP):
    denture('Roue_60', .1, 60, .7, YZ(S0,6.1), OR, trou=.6, bras=5); axe(S0, UX, 3.1, 6.6, 'laiton_mat', 6)
    plaque('Rochet', [[(r*math.cos(a), r*math.sin(a)) for i in range(18) for r, a in ((3.0, i*.34907), (2.45, i*.34907+.04))], cercle(0,0,.65,10)], .5, YZ(S0,-6.1), 'acier', .06)
    for x in (2.7,-2.7): longeron(S0, E0, UX, 2.9, 2.6, .8, x, NOIR, 2)
    barre('Entretoise', S0.lerp(E0,.5)-UX*2.8, S0.lerp(E0,.5)+UX*2.8, .5, OR); axe(E0, UX, 3., 7.4, OR, 6)
    
CR = [(0,25,195), (0,22.6,199.4), (0,15,203), (0,4,204.2), (0,-9,203.4), (0,-19,199.6), (0,-24.2,193.8), (0,-25,190.6)]
with pris(CO):
    cr = lissage(CR, 40); tuyau('Col', cr, 1.75, NOIR, lisse=False, rayons=np.linspace(1.12,.72,40), n=12); d = [(a-V3((0,2,184))).normalized() for a in cr]; tuyau('Col_use', [p-q*.16 for p, q in zip(cr, d)][8:35], 1.75, 'acier', lisse=False, rayons=(np.linspace(1.12,.72,40)-.03)[8:35], n=12)
    tour('Pied_col', arrondir([(0,-.5), (2.7,-.5), (2.7,1.4), (2.2,2.), (2.2,3.2), (1.9,3.4)], .15), repere((0,25,192.4), cr[1]-cr[0]), OR)
    for i in (9,17,25,32): bague(cr[i], cr[i+1]-cr[i], 1.95*(1.1-.0095*i)+.12, .55)
    q = [p-e*(1.75*(1.12-.4*i/39)+.45) for i, (p, e) in enumerate(zip(cr, d))]; tuyau('Cable_col', [V3((.0,24.2,190.6))]+q[3:37:2]+[V3((0,-22.6,191))], .4, 'cuivre', lisse=False, n=6)
    for i in (13,21,29): tour('Bride_cable', [(.62,-.3), (.62,.3), (.3,.3)], repere(q[i], q[i+1]-q[i]), OS, 8)
    tour('Contrepoids', arrondir([(0,-2.4), (2.4,-1.9), (3.1,-.6), (3.1,.6), (2.4,1.9), (0,2.4)], .5), repere((0,30.6,189.4), (0,1,-.6)), OR); barre('Tige_contrepoids', (0,26,192.4), (0,30,189.7), .8, 'acier_poli')
    for x in (2.1,-2.1): plaque('Chape_poignet', [capsule(3.6, 1.7, 1.)], .7, base3((x,-25,189.5), (0,.15,1), UX), NOIR, .12)
    tour('Culot_chape', arrondir([(0,-.6), (2.3,-.6), (2.3,.6), (1.6,1.3), (1.2,1.3)], .15), repere((0,-24.6,192.4), (0,.12,1)), OR)
with pris(PO):
    axe(W0, UX, 1.7, 3.4, 'acier', 3); barre('Axe_poignet', W0-UX*2.9, W0+UX*2.9, .5, 'acier_poli'); Fm = repere(W0, -UZ)
    tour('Corps_machoire', arrondir([(1.1,.6), (1.5,1.8), (2.1,2.2), (2.1,2.9), (2.7,3.2), (2.7,8.4), (3.2,8.6), (3.2,9.5), (2.4,9.7), (2.2,11.2), (1.5,12.4), (1.1,12.5), (1.1,14.6), (.8,14.7)], .14), Fm, OR); couronne_vis(repere(W0-UZ*9.5, -UZ), 2.85, 6, .18, 0, tete='fendue')
    for i in range(10): a = i*.6283; boite('Ailette', (2.75,0,5.8), (.5,.24,4.4), 'laiton_mat', 0, Fm@Matrix.Rotation(a,4,'Z'))
    boite('Traverse_mors', (0,-25,176.8), (6.4,2.2,1.5), 'acier', .3); graver('11', FA(-26.16,0,176.8), .9)
    flexible([(-.6,-22.9,190.6), (-1.6,-21.4,187.5), (-1.4,-21.9,184.6), (0,-22.6,183.6)], .34, OS)
    ancre('main', (0,-25,170.5), -UZ, parent=PO, cote='centre')
with pris(CLE): boite('Cle_carree', (0,-25,173.6), (1.1,1.1,3.4), 'acier_poli', .1); tour('Porte_empreinte', arrondir([(.6,-.7), (1.35,-.7), (1.35,.7), (.6,.7)], .12), repere((0,-25,175), UZ), 'bronze')
for s, m in MO.items():
    with pris(m):
        an = np.linspace(math.radians(66), math.radians(-80), 15); c = (0,170.6); Fj = FA(-25)
        ct = [(s*r*math.cos(a), c[1]+r*math.sin(a)) for r, a in [(5.9-.5*abs(i/14-.4), a) for i, a in enumerate(an)]]+[(s*4.7*math.cos(a), c[1]+4.7*math.sin(a)) for a in an[::-1]]
        plaque('Mors', [ct], 1.5, Fj, 'acier', .3); tour('Axe_mors', arrondir([(0,-1.3), (1.15,-1.3), (1.15,1.3), (0,1.3)], .12), repere((s*2.4,-25,176.6), -UY), 'acier'); vis((s*2.4,-26.3,176.6), -UY, .45, tete='fendue', rondelle=False)
        for a in (.5,-.35,-1.1): tour('Tampon', [(0,0), (.62,0), (.62,.7), (.45,.9), (0,.9)], repere((s*4.8*math.cos(a),-25,c[1]+4.8*math.sin(a)), (-s*math.cos(a),0,-math.sin(a))), 'bronze', 8)

# ================= jambes d'échassier
with pris(T):
    for s in (1,-1):
        for x in (6.9,15.3): plaque('Palier_hanche', [arrondir([(-4.6,98.4), (5.8,98.4), (4.6,94), (2.2,91.4), (-.6,91.4), (-3.2,94)], .8, ferme=True)], 1., base3((s*x,0,0), UY, UX), OS, .18)
        barre('Axe_hanche', H[s]-UX*5, H[s]+UX*5, 1.1, 'acier_poli'); G = repere((s*15.4,1,95), UX*s)
        tour('Moteur_hanche', arrondir([(0,0), (4.7,0), (4.7,.9), (4.3,1.1), (4.3,4.6), (4.6,4.8), (4.6,5.3), (3.2,5.9), (0,5.9)], .15), G, OR, 18); couronne_vis(G, 3.9, 6, .2, 5.45, tete='fendue')
        tour('Collecteur', arrondir([(2.2,5.7), (2.2,6.5), (1.8,6.8), (0,6.8)], .12), G, NOIR); [boite('Ailette_hanche', (4.4,0,2.9), (.6,.35,3), 'laiton_mat', 0, G@Matrix.Rotation(i*.7854,4,'Z')) for i in range(8)]
        flexible([(s*18.5,-3.4,96), (s*19,-6,98), (s*17.4,-7,100.5), (s*15.6,-7,99.4)] if s > 0 else [(s*18.5,-3.4,96), (s*18.6,-5.4,97.4), (s*17,-6,99), (s*15.6,-6,98.8)], .4, OS)
for s in (1,-1):
    h, k, a = H[s], K[s], A[s]; dh = (k-h).normalized(); nh = V3((0,-1,0)); nh = (nh-dh*nh.dot(dh)).normalized(); dt = (a-k).normalized(); nt = (V3((0,-1,0))-dt*(-dt.y)).normalized(); Lh, Lt = (k-h).length, (a-k).length
    with pris(CU[s]):
        axe(h, UX, 3.3, 6.6, 'laiton_mat', 5); tour('Cuisse', arrondir([(2.5,2.4), (2.9,5), (2.75,9), (2.1,20), (1.75,32), (1.75,Lh-4.4), (2.3,Lh-3.6), (2.3,Lh-2)], .4), repere(h, dh), NOIR)
        for z, r in ((4.6,3.05), (12,2.72), (33.4,1.95)): bague(h+dh*z, dh, r)
        for x in (2.9,-2.9): plaque('Joue_genou', [capsule(6.4, 2.5, 1.5)], .7, base3(k+UX*x, -dh, UX), 'tole' if s < 0 and x < 0 else OS, .12)
        p1 = h+dh*10.5+nh*4.6; boite('Oreille_verin', (0,0,2.4), (1.6,2,4.4), OS, .25, base3(h+dh*10.5, UX, nh))
    with pris(TI[s]):
        axe(k, UX, 2.6, 5., OR, 5); tour('Tibia', arrondir([(2.,1.8), (2.1,4), (1.7,10), (1.3,24), (1.15,Lt-3)], .4), repere(k, dt), NOIR); q1 = k+dt*9.5+nt*4.2; boite('Levier_tibia', (0,0,2.2), (1.5,2.2,4), OS, .25, base3(k+dt*9.5, UX, nt))
        # guêtre : tôle laquée boutonnée de vis, tibia poli au-dessus
        tour('Guetre', arrondir([(1.1,Lt-20), (1.8,Lt-19.6), (2.0,Lt-12), (2.5,Lt-4.4), (2.9,Lt-2.6), (2.6,Lt-2.2)], .25), repere(k, dt), 'porcelaine', 14); [vis(k+dt*(Lt-z)+(UX*s)*r, UX*s, .2, OR, 'fendue', False) for z, r in ((17.4,1.86), (14.6,1.92), (11.8,2.0), (9,2.18), (6.2,2.36))]
        bague(k+dt*(Lt-19.8), dt, 1.95, .4); axe(a, UX, 1.9, 4., 'laiton_mat', 0)
    verin(p1, q1, 2.7, 1.1, .5, OR, False, pivots=(CU[s], TI[s]))
    with pris(PI[s]):
        x0 = s*12; ov = lambda k_, z: [(x0+7*k_*math.copysign(abs(math.cos(t))**.75, math.cos(t))*(1-.12*max(0,math.sin(t))), -5-14*k_*math.copysign(abs(math.sin(t))**.8, math.sin(t))) for t in np.linspace(0,2*np.pi,26,endpoint=False)]
        zs = ((.9,.35), (.97,.8), (1.,1.9), (.96,2.9), (.86,3.5)); V = [(x, y, z) for k_, z in zs for x, y in ov(k_, z)]; nn = 26; maillage('Patin', V, [(i*nn+(j+1) % nn, i*nn+j, (i+1)*nn+j, (i+1)*nn+(j+1) % nn) for i in range(4) for j in range(nn)]+[tuple(range(nn))], 'mailles', lisse=60.)
        plaque('Dessus_patin', [ov(.89,0)], .5, Matrix.Translation((0,0,3.55)), NOIR, .12); plaque('Lisse_patin', [ov(1.02,0), ov(.96,0)], .5, Matrix.Translation((0,0,1.2)), 'laiton_mat', 0.)
        for i, (x, y) in enumerate([(x, y) for y in (-15.5,-9.5,-4,1,5.5) for x in (-4,4)]):
            if not (s < 0 and i == 8): tour('Plomb_semelle', [(0,0), (.8,0), (.7,.6)], Matrix.Translation((x0+x,y,0)), 'zinc', 6)
        for x in (2.5,-2.5): plaque('Chape_cheville', [arrondir([(-7,3.6), (3,3.6), (1.4,9.4), (0,12), (-3,12.2), (-4.6,10.8)], .8, ferme=True)[::1]], .7, base3((x0+x,0,0), UY, UX), NOIR, .14)
        barre('Axe_cheville', a-UX*3.1, a+UX*3.1, .8, 'acier_poli'); [vis((x0+x,y,3.8), UZ, .36, tete='fendue') for x in (-3.9,3.9) for y in (-8.5,2)]
        ressort((x0,-11,3.6), (x0,-6.6,8.2), .8, .16, 4); boite('Butee', (x0,-6.4,8.2), (4.6,1.2,1.6), OS, .2)
        for i in range(5): r = i*1.3; tuyau('Meche_laine', [(x0+(i-2)*1.5,8.1,1.6), (x0+(i-2)*1.7,9.6,1.3+.2*(i % 2)), (x0+(i-2)*1.9+.4,10.4,.7)], .3, 'laine_laitier', lisse=False, rayons=(1,.8,.2), n=3) if s > 0 or i < 2 else None

# ================= basques
for s in (1,-1):
    with pris(BA[s]):
        def bq(u, v): x = 2.2+(16.2-8.2*v**1.5)*u; return (s*x, 12.5+1.2*math.sin(u*2.4)*(1-v*.5)+6.6*v**1.6, 101.6-(31+5*(1-u)*v)*v)
        nappe('Basque', bq if s > 0 else (lambda u, v: bq(1-u, v)), 8, 10, .28, NOIR, 'peinture_rouge')
        barre('Gond_basque', (s*2.4,12.5,101.5), (s*17.6,12.5,101.5), .55, OR); br = [V3(bq(1,v))+UY*.02 for v in np.linspace(0,1,12)]+[V3(bq(u,1)) for u in (.75,.5,.25,0)]; tuyau('Jonc_basque', br, .22, OR, lisse=False, n=5)
        [vis(V3(bq(.22+.55*i,.1))+UY*.02, UY, .28, OR, 'fendue', False) for i in (0,1)]
with pris(T): [boite('Charnon', (x,11.2,101), (1.6,3.4,2.2), OS, .2) for x in (-16.4,-9,-3,3,9,16.4)]

# ================= béquille
u1, u2 = (G0-B0).normalized(), (P0-G0).normalized()
with pris(T):
    for x in (2.4,-2.4): plaque('Palier_bequille', [arrondir([(4.5,98.4), (11,98.4), (11.4,94.4), (9,93.6), (6.6,94.4)], .8, ferme=True)], .9, base3((x,0,0), UY, UX), OS, .15)
    ressort((3.6,-2,97.6), (3.6,8,95.4), .7, .15, 6); barre('Axe_bequille', B0-UX*4.4, B0+UX*4.4, .7, 'acier_poli')
with pris(BH):
    axe(B0, UX, 2.3, 3.6, OR, 4); barre('Bequille_haute', B0+u1*1.6, G0-u1*1.5, 1.4, NOIR); [bague(B0.lerp(G0,t), u1, 1.75) for t in (.12,.9)]
    for x in (1.9,-1.9): plaque('Joue_genouillere', [capsule(6, 2.1, 1.2)], .6, base3(G0+UX*x, -u1, UX), OS, .1)
    boite('Came_verrou', G0-u1*3.4+V3((0,2,1)), (2.6,1.6,2.4), 'bronze', .3)
with pris(BB):
    axe(G0, UX, 2., 3.1, OR, 4); barre('Bequille_basse', G0+u2*1.4, P0-u2*1, 1.4, 'acier'); barre('Fourreau', G0+u2*3, G0+u2*30, 1.62, NOIR); [bague(G0+u2*z, u2, 1.95) for z in (3.4,30)]
    for i in range(4): tour('Trait_reglage', [(1.36,-.1), (1.46,0), (1.36,.1)], repere(G0+u2*(36+i*3), u2), 'encre')
with pris(SA):
    axe(P0, UX, 1.5, 2.6, 'bronze', 0); tour('Sabot', arrondir([(0,0), (3.3,0), (3.5,.5), (3.2,1.3), (1.9,2.), (1.6,3.4), (0,3.6)], .2), Matrix.Translation((0,48,0)), 'bronze')

# ================= bras à batterie, flanc droit
a0, c0, p0 = V3((-24.4,2,134)), V3((-24.4,10,110)), V3((-24.4,-13,113))
with pris(T): tour('Embase_bras', arrondir([(5.4,-.4), (5.4,.8), (4.4,1.2), (3.2,1.6), (2.8,3), (0,3)], .2), repere((-19.4,2,134), -UX), OR); couronne_vis(repere((-19.4,2,134), -UX), 4.7, 6, .24, .9)
with pris(BR):
    axe(a0, UX, 3., 4.6, OR, 5); [longeron(a0, c0, UX, 2.6, 2.1, .7, x, NOIR, 2) for x in (1.7,-1.7)]; barre('Entretoise', a0.lerp(c0,.5)-UX*1.9, a0.lerp(c0,.5)+UX*1.9, .45, OR)
with pris(CB):
    axe(c0, UX, 2.4, 5., OR, 5); d = (p0-c0).normalized(); tour('Avant_bras', arrondir([(1.7,1.8), (1.9,3), (1.9,10), (1.35,11), (1.2,22.4)], .2), repere(c0, d), NOIR); [bague(c0+d*z, d, r, .45) for z, r in ((3.4,2.1), (10.2,2.1), (20,1.6))]
    flexible([(-26.4,8.6,113.6), (-27.2,3,114.6), (-26.6,-4,114.2), (-25.6,-9,113.6)], .36, OS)
verin(a0.lerp(c0,.3)+V3((0,-3.4,-.6)), c0.lerp(p0,.45)+V3((0,.3,2.4)), 1.9, 1.15, .5, OR, False, pivots=(BR, CB))
with pris(BR): boite('Oreille', a0.lerp(c0,.3)+V3((0,-1.7,-.2)), (3.,4,1.4), OS, .2)
with pris(CB): boite('Oreille', c0.lerp(p0,.45)+V3((0,.3,1.4)), (1.1,1.5,2.4), OS, .2)
with pris(PB):
    axe(p0, UX, 1.9, 4.4, OR, 4); boite('Rail', (-24.4,-15.4,113), (2.6,1.6,20), OS, .3); [boite('Butee_rail', (-24.4,-16.6,113+s*9.6), (3.2,3.6,1.), 'acier', .2) for s in (1,-1)]
    barre('Vis_mere', (-24.4,-17.4,103.4), (-24.4,-17.4,122.6), .5, 'acier_poli'); tuyau('Filet_vis', [(-24.4+.52*math.cos(t),-17.4+.52*math.sin(t),104+t*.0955*1.12) for t in np.linspace(0,2*np.pi*27/1.6,66)], .12, 'acier', lisse=False, n=3)
    tour('Moteur_vis', arrondir([(0,0), (1.6,0), (1.8,.3), (1.8,4.4), (1.2,5), (0,5)], .15), repere((-24.4,-17.2,123.), UZ), OR); ancre('main', (-24.4,-26,113), -UY, parent=PB, cote='droite')
for s, m in MB.items():
    with pris(m):
        z = 113+s*2.6; boite('Ecrou_mors', (-24.4,-17.2,z), (3.4,3,2.4), 'bronze', .3); plaque('Mors_batterie', [arrondir([(-16.4,-.75), (-32.4,-.55), (-33.6,-1.1), (-33.6,-2.6), (-32.6,-2.6), (-32.4,-1.2) , (-32,.5), (-20,1.1), (-16.4,1.1)] if 0 else [(-16.2,1.2), (-21,1.1), (-32.6,.5), (-33.4,.2), (-33.4,-2.1), (-32.5,-2.1), (-32.3,-.7)]+[(-30.6+i*1.1,-.72-(.5 if i % 2 else 0)) for i in range(12)]+[(-16.2,-.9)], .05, ferme=True)], 3.6, base3((-24.4,0,z), UY*1., UX) if s > 0 else base3((-24.4,0,z), UY, -UX), 'acier', .3)

for o in bpy.data.objects:
    if o.type in ('MESH','CURVE'): o['suie'] = .35 if any(n in o.name for n in ('Patin','sabot','Sabot','Meche')) else .06
def laquer(hauts=13., sain=(.348, .62)):
    """laque entretenue : au-dessus des patins, la peinture noire est prise dans une zone saine de la texture et lustrée d'huile ; en bas elle s'écaille"""
    clair = dict(Plastron=.0026, Platine=.002, Fond_compte=.002, Plaque_dos=.002); ech = lambda o: clair.get(o.name.split('.')[0]) if o.type in ('MESH','CURVE') and o.data.materials else None          # émail essuyé chaque soir : même procédé
    noir = [o for o in bpy.data.objects if o.type in ('MESH','CURVE') and o.data.materials and (o.data.materials[0].name == NOIR or ech(o))]; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    for o in [o for o in noir if o.type == 'CURVE']:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); n = lies(bpy.data.objects.new(o.name, me)); me.materials.clear(); me.materials.append(o.data.materials[0]); n.parent = o.parent; n.matrix_parent_inverse = o.matrix_parent_inverse; n.matrix_local = o.matrix_local; n['lisse'] = o.get('lisse', 50.); bpy.data.objects.remove(o)
    bpy.context.view_layer.update(); L = [o for o in bpy.context.scene.objects if o.type in ('MESH','CURVE') and (o.type == 'CURVE' or len(o.data.polygons))]
    for o, d in zip(L, np.random.default_rng(len(L)).uniform(0, 1, (len(L), 2))):             # même tirage que l'export : il décale chaque pièce dans la texture
        e = ech(o)
        if o.type == 'CURVE' or not o.data.materials or not (e or o.data.materials[0].name == NOIR): continue
        me = o.data; v = np.empty(len(me.vertices)*3, 'f4'); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3)
        if (o.matrix_world@V3(v.mean(0).tolist())).z < hauts: o['suie'] = .2; continue
        li = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', li); a, b = np.argsort(-np.ptp(v, axis=0))[:2]; uv = np.stack([v[:,a]-v[:,a].mean(), v[:,b]-v[:,b].mean()], 1)*(e or .0009)+np.array((.508,.01) if e else sain)-d
        (me.uv_layers.get('UV') or me.uv_layers.new(name='UV')).data.foreach_set('uv', uv[li].astype('f4').ravel()); o['huile'] = 0. if e else .85; o['suie'] = .06 if e else .02
laquer()

# ================= attitudes
def membre(a, b, c, p, q, r, but, pli, rot=0.):
    """hanche emportée par le coffre, pied posé au point voulu"""
    bpy.context.view_layer.update(); p1 = T.matrix_world@Ti@p; k1 = cinematique2(p1, but, (q-p).length, (r-q).length, pli); orienter(a, p, q, p1, k1); orienter(b, q, r, k1, but); W = Matrix([list(x) for x in c['repos']]); z = c.parent
    c.matrix_world = Matrix.Translation(but)@Matrix.Rotation(math.radians(rot), 4, 'X'); bpy.context.view_layer.update(); return math.degrees(math.atan2(k1.y-p1.y, p1.z-k1.z))
bpy.context.view_layer.update(); Ti = T.matrix_world.inverted()
def corps(dx=0., dy=0., dz=0., rx=0., ry=0., rz=0., pieds=None, bq=None):
    """place le coffre, garde les patins et le sabot où ils sont. pieds : {côté: (dy, dz, rot)} ; bq : (dy, dz)"""
    placer(T, dx, dy, dz, rx, ry, rz); pieds = pieds or {1: (0,0,0), -1: (0,0,0)}
    for s in (1,-1):
        y, z, r = pieds[s]; th = membre(CU[s], TI[s], PI[s], H[s], K[s], A[s], A[s]+V3((0,y,z)), (0,1,0), r); tourner(BA[s], x=6*math.log1p(math.exp((th-25-rx)/6))*.95)
    y, z = bq or (0,0); membre(BH, BB, SA, B0, G0, P0, P0+V3((0,y,z)), (0,1,0))
def col(e=0., c=0., p=0., mors=0., cle=0.):
    """e épaule, c coude, p poignet en degrés, + vers l'avant ; mors : ouverture ; cle : rotation"""
    tourner(EP, x=e); tourner(CO, x=c); tourner(PO, x=p); [tourner(m, y=-s*mors) for s, m in MO.items()]; tourner(CLE, z=cle)
    for q, c_, k in ((INT, ci, -5), (MOT, cm, 20)): R_ = Matrix.Rotation(math.radians(e*k), 4, 'X'); q.matrix_local = Matrix([list(r) for r in q['repos']])@(Matrix.Translation(V3((0,c_.y,c_.z)))@R_@Matrix.Translation(-V3((0,c_.y,c_.z))))
L1, L2 = (E0-S0).length, (W0-E0).length; ang = lambda v: math.degrees(math.atan2(v.z, v.y))
def crosse(y, z, inc=0., mors=0., cle=0.):
    """mène le poignet du col au point (y, z) du coffre, coude haut ; inc : balancement de la mâchoire"""
    v = V3((0,y,z))-S0; d = min(max(v.length, L2-L1+.6), L1+L2-.3); e = ang(v)-math.degrees(math.acos((L1*L1+d*d-L2*L2)/(2*L1*d))); E = S0+V3((0,math.cos(math.radians(e)),math.sin(math.radians(e))))*L1; c = ang(S0+v.normalized()*d-E); k = lambda a: (a+180) % 360-180
    e = k(e-ang(E0-S0)); c = k(c-ang(W0-E0)-e); col(e, c, inc-e-c, mors, cle)
def toc(t, D, t0, t1, t2, t3, h=9.):
    """la béquille se lève, cherche, tombe d'un coup sec à D cm derrière, puis revient"""
    for a, b, y0, y1 in ((t0,t1,0,D), (t2,t3,D,0)):
        if a < t < b: q = (t-a)/(b-a); return y0+(y1-y0)*lisse_(min(1,q*1.35)), h*math.sin(math.pi*q**1.7)
    return (D if t1 <= t <= t2 else 0), 0
def guichet(v=0., t=0., a=0., inc=0.): placer(VO, dz=5.6*v); placer(TR, dy=-9*t); placer(AV, dy=-15*a, dz=.5*min(1,a*2), rx=inc)
def pince(e=0., c=0., p=0., o=0.): tourner(BR, x=e); tourner(CB, x=c); tourner(PB, x=p); [placer(m, dz=s*o) for s, m in MB.items()]
def paupiere(f):
    """f = fermeture : 0 œil grand ouvert, 1 clos"""
    tourner(PAU, x=62*f-8)
def compteur(unites=0., tous=0.): [tourner(d, x=(36*unites if i == 5 else 0)+360*tous) for i, d in enumerate(DR)]
def cle_(t, pts):
    """valeur interpolée avec départ et arrêt doux entre les instants donnés"""
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if t <= b: return x+(y-x)*lisse_(max(0, (t-a)/max(b-a, 1e-6)))
    return pts[-1][1]
cran = lambda x: math.floor(x)+lisse_(min(1, (x-math.floor(x))/.3))
def repos(t):
    r = cle_(t, [(0,0), (.28,0), (.36,1), (.62,1), (.72,0), (1,0)]); corps(dx=.35*onde(t), dz=-.25+.2*onde(t,1,.3), rx=.5*onde(t,1,.1)+1.6*r, rz=-8*r)
    crosse(-25-9*r+1.2*onde(t,1,.1), 189.5+6*r+.8*onde(t,1,.3), 2.2*onde(t,2,.3)-.5*onde(t)+3*r, 3*cle_(t, [(0,0), (.78,0), (.82,1), (.88,0), (1,0)])); guichet(); pince(1.2*onde(t,1,.4), -1.5*onde(t,1,.45), 0, .3*cle_(t, [(0,0), (.45,0), (.5,1), (.6,0), (1,0)]))
    paupiere(.26+.74*cle_(t, [(0,0), (.18,0), (.2,1), (.23,0), (.66,0), (.68,1), (.71,0), (1,0)])-.18*r); compteur(); tourner(CH, x=2.5*onde(t,2), y=0)
def marche(t):
    ap = .56; fo = 74.; P = {}
    for s, d in ((1,0.), (-1,.5)):
        u = (t+d) % 1.
        if u < ap: P[s] = (fo*(u/ap-.5), 0, 0)
        else: q = (u-ap)/(1-ap); P[s] = (fo*(.5-lisse_(q)), 7.5*math.sin(math.pi*q)**1.1, 13*math.sin(2*math.pi*q)*(1-q))
    u = (t+.42) % 1.; ab = .5; fb = 132*ab; q = (u-ab)/(1-ab); y = -21+(fb*(u/ab-.5) if u < ab else fb*(.5-lisse_(q))); z = 0 if u < ab else 11*math.sin(math.pi*q)**1.2
    m = -math.cos(4*math.pi*(t-.03)); corps(dx=-1.5*math.cos(2*math.pi*(t-.31))*-1, dz=-6.2+.9*m, rx=2.4+.5*onde(t,2), ry=.9*onde(t,1,-.06), rz=2.2*math.cos(2*math.pi*t), pieds=P, bq=(y,z))
    col(-7+1.2*onde(t,2,.1), 4-1.2*onde(t,2,.05), .6+3.4*onde(t,2,-.08)); guichet(); pince(-6+5*onde(t,1,.25), 5-3*onde(t,1,.3), 1); paupiere(.2); compteur(); tourner(CH, x=9*onde(t,1,.15), y=-abs(3*onde(t,1,.1)))
def travail(t):
    c = lambda *p: cle_(t, p); b = c((0,0), (.27,0), (.41,1), (.6,1), (.7,0), (1,0)); f = c((0,0), (.4,0), (.44,1), (.56,1), (.6,0), (1,0)); o = c((0,0), (.12,0), (.26,1), (.41,1), (.445,.1), (.57,.1), (.61,1), (.72,1), (.86,0), (1,0)); k = c((0,0), (.46,0), (.55,1), (.84,1), (.94,0), (1,0))
    y = c((0,-25), (.1,-25), (.32,-58), (.68,-58), (.9,-25), (1,-25)); z = c((0,189.5), (.04,189.5), (.2,204), (.27,204), (.41,174), (.445,175.5), (.6,175.5), (.74,204), (.8,204), (.96,189.5), (1,189.5)); w = c((0,0), (.1,0), (.2,8), (.32,-6), (.4,2), (.44,0), (.66,0), (.78,-8), (.9,4), (1,0)); x = c((0,0), (.1,0), (.32,1), (.66,1), (.88,0), (1,0)); choc = math.exp(-((t-.55)/.012)**2)
    corps(dy=-3*x, dz=-1.5*x-1.6*b-.5*choc, rx=3*x+1.2*b); crosse(y, z, w-(3*x+1.2*b)*f, 34*o, 90*k); guichet()
    e = c((0,0), (.5,0), (.64,1), (.76,1), (.92,0), (1,0)); pince(-62*e, 20*e, 40*e, 5.4*c((0,0), (.54,0), (.63,1), (.68,1), (.73,.75), (.84,.75), (.95,0), (1,0))); paupiere(.3-.22*x); compteur(); tourner(CH, x=3*onde(t,3))
def parle(t):
    c = lambda *p: cle_(t, p); g = c((0,0), (.16,1), (.84,1), (1,0)); v = c((0,0), (.12,0), (.18,1), (.84,1), (.9,0), (1,0)); a = c((0,0), (.22,0), (.38,1), (.7,1), (.82,0), (1,0)); voix = max(0, onde(t,1,-.1))*(.5+.5*onde(t,9))
    corps(dz=-15*g+.4*onde(t,3)*g, dy=2*g, rx=2.6*g, rz=2*onde(t)*g, bq=toc(t,16,.05,.18,.84,.97)); crosse(-25-3*g, 189.5+5*g, 2*onde(t,2)-3*g, 5*voix); guichet(v*(.9+.1*voix), .35*a, a, 24*c((0,0), (.32,0), (.4,1), (.66,1), (.74,0), (1,0))+1.5*voix*a); pince(-5*g, 6*g, 0, .5*voix); paupiere(.28-.2*a+.7*c((0,0), (.5,0), (.52,1), (.55,0), (1,0))); compteur(); tourner(CH, x=2*onde(t,2))
def constate(t):
    c = lambda *p: cle_(t, p); g = c((0,0), (.2,1), (.82,1), (1,0)); r = c((0,0), (.2,0), (.34,1), (.86,1), (1,1)); n = 10*min(1, max(0, (t-.36)/.44)); reg = c((0,0), (.36,0), (.44,1), (.52,-.6), (.62,.7), (.72,0), (1,0))
    corps(dz=-45*g, dy=3*g, rx=1.5*g, rz=3.5*reg, bq=toc(t,44,.04,.24,.8,.98,12)); crosse(-25+2*g, 189.5+6*g, 1.5*onde(t,2)+3*reg); guichet(.5*c((0,0), (.36,0), (.42,1), (.78,1), (.84,0), (1,0))); pince(-3*g, 4*g); paupiere(.26*(1-g)+.02+.6*c((0,0), (.33,0), (.35,1), (.38,0), (.78,0), (.8,1), (.84,0), (1,0))); compteur(cran(n) if n < 10 else 10, r); tourner(CH, x=2.5*onde(t,4))
def froid(t):
    f = max(0, onde(t,1))**2; corps(dz=-24+.8*onde(t), dy=2, rx=7+.5*onde(t,6)*f, ry=1.4, bq=(18,0)); col(-20, 16+1.2*onde(t,1,.2), 5+1.5*onde(t,6)*f, 0); guichet(); pince(-9, 14, 0); paupiere(.8+.12*onde(t)); compteur(); tourner(CH)
def peur(t):
    f = onde(t,5); corps(dz=-1.5+.4*f, dy=4, rx=-2.5, rz=1.2*onde(t), bq=(-9,9+1.2*onde(t,2))); crosse(-16+.4*f, 198.6, 6+2*f, 0); guichet(); pince(9, -10+.8*f, 0); paupiere(.05+.5*max(0, onde(t,2))**6); compteur(); tourner(CH, x=4*f)
cycle('repos', 6, repos); cycle('marche', 1.2, marche, avance=1.32); cycle('travail', 6.5, travail); cycle('parle', 5, parle); cycle('constate', 6, constate); cycle('froid', 4, froid); cycle('peur', 1.6, peur)
ancre('interaction', (0,-24,148), -UY, parent=T, action='presenter_livret'); ancre('accroche', (0,30.6,186), -UZ, parent=CO, usage='lanterne')
exporter(dict(titre='Huissier de chaleur', resume="Il ferme la vanne de nuque et facture sa marche. Seul agent sans vapeur : on n'entend que sa béquille.", metier='huissier', fiche='docs/bestiaire/ordre-et-police/huissier-de-chaleur.md'), taille=(0, 0, 205), tolerer=('Graduation', 'Gravure'))
