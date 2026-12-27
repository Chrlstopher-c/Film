"""Pigeon télégraphe BES-VOL-PIGEON, individu « Douze-Bis ».
Parti de forme : fuseau court et ouvert, deux longues ailes raides à trois lattes, éventail de cinq lames ;
masses : bouteille au flanc gauche, moteur en étoile à droite, bosse ronde du gyroscope sous le ventre ;
asymétrie : bouteille contre moteur, une latte refaite d'un rayon de roue, rustines à gauche, un œil à visière ;
énergie : air comprimé, détendeur, étoile, pignon 12, deux roues de 60 en sens contraires, manivelles, ailes ;
geste : il picore de ses mors sur le cylindre, tourne la tête et cligne de ses volets ; ailes calées en V ; en vol, les roues battent les ailes en miroir."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('pigeon_telegraphe', 'menuaille')
rad = math.radians

# ---------------- formes économes (6 500 triangles pour tout l'oiseau)
def nappe(nom, G, mat, vers, ferme=False, lisse=60.):
    """quads sur une grille [i][j], faces tournées à l'opposé de vers(p)"""
    G = np.array([[tuple(p) for p in l] for l in G], float); a, b = G.shape[:2]; V = G.reshape(-1, 3); s = 0
    F = [[i*b+j, i*b+(j+1) % b, (i+1)*b+(j+1) % b, (i+1)*b+j] for i in range(a-1) for j in range(b if ferme else b-1)]
    for f in F: q = V[f]; s += np.cross(q[2]-q[0], q[3]-q[1])@(q.mean(0)-np.array(vers(q.mean(0))))
    if s < 0: F = [f[::-1] for f in F]
    return maillage(nom, V, np.array(F), mat, lisse=lisse)
def prisme(nom, P, ep, Mx, mat):
    """tôle mince découpée (contour dans XY local), deux faces et chant"""
    P = [tuple(p) for p in P]; n = len(P)
    if sum(P[i][0]*P[(i+1) % n][1]-P[(i+1) % n][0]*P[i][1] for i in range(n)) < 0: P = P[::-1]
    V = [(x, y, ep/2) for x, y in P]+[(x, y, -ep/2) for x, y in P]
    F = [list(range(n)), list(range(2*n-1, n-1, -1))]+[[n+i, n+(i+1) % n, (i+1) % n, i] for i in range(n)]
    o = maillage(nom, V, F, mat, lisse=35.); o.matrix_world = Mx; return o
def baton(nom, a, b, r, mat, n=4, bouts=1):
    a, b = V3(a), V3(b); L = (b-a).length
    return tour(nom, ([(0,0)] if bouts > 1 else [])+[(r,0), (r,L)]+([(0,L)] if bouts else []), repere(a, b-a), mat, n)
def fil(nom, pts, r, mat, n=4, doux=0):
    """tube le long de pts exacts ; doux : nombre de points d'une courbe souple"""
    return tuyau(nom, lissage(pts, doux) if doux else pts, r, mat, lisse=False, n=n, bouts=False)
def anneau(nom, c, axe, R0, r, mat, k=9, n=3):
    F = repere(c, axe); return tuyau(nom, [F@V3((R0*math.cos(a), R0*math.sin(a), 0)) for a in np.linspace(0, 2*math.pi, k+1)], r, mat, lisse=False, n=n, bouts=False)
def tvis(p, n, r=.2, mat='acier', a=0.):
    tour('Vis', [(r*1.5,-.04), (r*.9,r*.85), (0,r*.9)], repere(p, n, a), mat, 4)
def clou(P, N, r, mat='bronze'):
    V = []; F = []
    for p, n in zip(P, N):
        M_ = repere(p, n); c = len(V); V += [tuple(M_@V3((r*math.cos(a), r*math.sin(a), -.3*r))) for a in np.arange(4)*math.pi/2]+[tuple(M_@V3((0,0,r*.75)))]
        F += [(c+i, c+(i+1) % 4, c+4) for i in range(4)]
    return maillage('Rivets', V, F, mat, lisse=80.)

# ---------------- cotes (cm)
ZW, ZA, YW, RC, RL, m = 9.5, 13.5, -5.2, .9, 1.72, .05      # axe des roues, axe d'aile, plan du train, manivelle, levier, module
R = pivot('corps', (0, 0, 10))
AIL = {s: pivot('aile_g' if s < 0 else 'aile_d', (s*3.2, -4.7, ZA), R) for s in (-1, 1)}

# ================ 1. ossature : quille, longerons de dos, couples
with pris(R):
    for s in (-1, 1):
        fil('Quille', [(s*.7,-7.6,8.4), (s*1.5,-4,6.9), (s*1.6,3,6.7), (s*1.2,7,7.8), (s*.5,11.2,10.4)], .26, 'fer_noir', 5)
        fil('Longeron_dos', [(s*1.2,-7.4,11.6), (s*2.9,-4.4,13.4), (s*2.8,2,13.9), (s*2,7,13.1), (s*.5,11.2,11.4)], .22, 'fer_noir', 4)
        baton('Palier_aile', (s*3.2,-5.1,ZA), (s*3.2,-3.6,ZA), .45, 'bronze', 6)
        baton('Montant', (s*3.0,-4.0,ZA), (s*1.5,-4.0,7.0), .2, 'fer_noir', 4)
    baton('Traverse_cou', (-2.15,-7.5,9.98), (2.15,-7.5,9.98), .2, 'fer_noir')
    anneau('Couple_avant', (0,-7.5,10), UY, 2.15, .24, 'laiton_mat', 10)
    anneau('Couple_arriere', (0,6.6,10.6), UY, 2.85, .22, 'fer_noir', 10)
    # platine du train, ajourée, derrière les roues
    prisme('Platine', [(-3.5,8.6), (-2,8.2), (0,8.9), (1.4,6.9), (2.9,7.1), (3.4,9.2), (2.6,10.9), (0,10.2), (-2.6,10.9), (-3.6,10.0)], .35, base3((0,-4.45,0), UX, -UY), 'laiton_mat')
    for x, z in ((-3.0,9.0), (2.4,10.4), (.9,7.5)): tvis((x,-4.63,z), -UY, .17, 'acier', x)

    # dos : capot de fer-blanc en deux tôles, une refaite, et ventre partiel
    S = [(-3.9,3.45,3.55), (-1,4.25,3.85), (2,4.35,3.9), (5,3.8,3.5), (8,2.7,2.7), (11.3,.8,1.1)]
    def peau(nom, a0, a1, k, i0, i1, mat, e=0.):
        nappe(nom, [[((rx+e)*math.cos(t), y, 10.5+(rz+e)*math.sin(t)) for t in np.radians(np.linspace(a0, a1, k))] for y, rx, rz in S[i0:i1]], mat, lambda q: (0, q[1], 10.5))
    peau('Capot_dos', 40, 140, 9, 0, 6, 'fer_blanc'); peau('Capot_dos_int', 40, 140, 7, 0, 6, 'fer_noir', -.14)
    peau('Capot_refait', 8, 41, 4, 2, 6, 'zinc', .05); peau('Capot_flanc', 139, 165, 3, 3, 6, 'fer_blanc', .04)
    peau('Ventre', 236, 304, 5, 3, 6, 'fer_blanc')
    for y, rx, rz in (S[0], S[2]):
        fil('Joint', [((rx+.05)*math.cos(t), y, 10.5+(rz+.05)*math.sin(t)) for t in np.radians(np.linspace(40, 140, 7))], .13, 'laiton_mat', 3)
        P = [V3(((rx+.1)*math.cos(t), y+.45, 10.5+(rz+.1)*math.sin(t))) for t in np.radians((52, 76, 104, 128))]; clou(P, [(p-V3((0,p.y,10.5))).normalized() for p in P], .2)
    # trappe de visite et ouïes du dos
    for k in range(3): prisme('Ouie', rectangle(2.6,.35), .2, Matrix.Translation((.3,-.9+k*1.1,14.4)), 'fer_noir')

# ================ 2. bouteille d'air frettée (flanc gauche), détendeur, soupape, manomètre
BX, BZ = -3.9, 9.3
with pris(R):
    F = repere((BX,-3.7,BZ), UY)
    tour('Bouteille', [(0,0), (1.3,.1), (2.3,.55), (2.72,1.3), (2.72,11.7), (2.3,12.45), (1.3,12.9), (.6,13.0)], F, 'acier', 10)
    tour('Frette', [(2.7,1.5)]+[q for k in range(5) for q in ((2.9,1.9+k*1.75), (2.7,2.6+k*1.75))], F, 'acier_poli', 10)      # corde à piano
    tour('Anneau_poli', [(2.74,10.5), (2.96,10.8), (2.74,11.4)], F, 'laiton_mat', 10)
    tour('Bouchon', [(.8,12.8), (.85,13.6), (.55,13.7), (.55,14.2), (0,14.25)], F, 'laiton', 8)
    baton('Sifflet_purge', (BX,9.15,BZ), (BX-.9,10.4,BZ-1.3), .22, 'laiton', 6); baton('Vis_purge', (BX-.74,10.18,BZ-1.07), (BX-.95,10.47,BZ-1.37), .38, 'laiton', 6, 2)
    baton('Pied_mano', (BX-.8,7.6,BZ+2.4), (BX-1.5,7.9,BZ+2.95), .25, 'laiton', 6)
    d = V3((-.75,.25,.6)).normalized(); c = V3((BX-1.55,7.9,BZ+2.95)); M_ = repere(c, d)
    tour('Mano', [(0,-.1), (.8,-.1), (.85,.35), (.72,.45), (.65,.3)], M_, 'laiton', 10); tour('Email', [(.68,.3), (0,.3)], M_, 'email_blanc', 10)
    for k in (0,2,4): a = .6+k*.95; baton('Trait', M_@V3((.42*math.cos(a),.42*math.sin(a),.32)), M_@V3((.62*math.cos(a),.62*math.sin(a),.32)), .03, 'encre_rouge' if k == 4 else 'encre', 3, 0)
    aig = prisme('Aiguille', [(-.12,-.07), (.55,0), (-.12,.07)], .04, M_@Matrix.Translation((0,0,.32)), 'encre'); oscillant(aig, .12, 2.3, parent=R)
    for y in (-1.6, 5.2):                                        # colliers vissés à la quille
        anneau('Collier_bout', (BX,y,BZ), UY, 2.9, .18, 'fer_noir', 9)
        baton('Patte_bout', (BX+2.3,y,BZ-1.6), (-1.4,y,6.8), .24, 'fer_noir', 4)
    tour('Detendeur', [(0,-.2), (.85,-.2), (.95,.2), (.95,1.1), (.6,1.3), (.6,1.6), (0,1.65)], repere((BX,-3.5,BZ), -UY), 'bronze', 8)
    # air détendu à 6 bar : du détendeur à l'étoile, avec ailettes de cuivre
    P = [(BX,-4.6,BZ), (-3.0,-4.9,6.9), (-1.2,-3.6,5.7), (.6,-3.1,5.5), (1.3,-3.0,6.2)]
    fil('Admission', P, .24, 'cuivre', 5, 9)
    for k in range(3): x = -.95+k*.5; tour('Ailette', [(.22,-.04), (.55,0), (.22,.04)], repere((x,-3.55+.29*k,5.68-.05*k), (1,.45,-.1)), 'cuivre', 6)

# ================ 3. moteur en étoile (axe du pignon), trois cylindres de bronze
CM = V3((2.12,-3.0,7.81))
with pris(R):
    tour('Carter', [(0,-1.1), (.75,-1.0), (.95,-.6), (.95,.7), (.6,.9), (0,.95)], repere(CM, UY), 'bronze', 10)
    for a in (-8, 112, 232):
        d = V3((math.cos(rad(a)), 0, math.sin(rad(a)))); F = repere(CM+d*.7, d)
        tour('Cylindre', [(.55,0), (.55,.9), (.85,1.15), (.62,1.4), (.75,1.75), (.7,2.05), (0,2.15)], F, 'bronze', 5)
        tour('Chapeau_cyl', [(.34,2.0), (0,2.55)], F, 'acier', 4)
        fil('Tube_air', [CM+V3((0,-1.0,0))+d*.4, CM+V3((0,-1.05,0))+d*1.7, CM+d*2.5], .13, 'cuivre', 3)
    for x, L in ((4.0,.85), (4.35,.6), (4.68,.4)): prisme('Filet_huile', [(-.09,0), (.09,0), (.05,-L), (-.05,-L)], .12, base3((x,-3.0,6.93-(x-4.0)*.1), UX, -UY), 'email_blanc')
    # échappement vers le jet du gyroscope, puis purge givrée sous la queue
    fil('Echappement', [(2.6,-2.3,7.4), (2.3,-.5,7.2), (1.5,.4,7.3), (.9,1.2,7.4)], .3, 'cuivre', 5)
    fil('Purge', [(1.6,.2,7.3), (2.4,3.5,6.8), (2.2,6.6,7.2)], .2, 'cuivre', 4)
    tour('Bec_purge', [(.2,0), (.42,.5), (.3,.55), (.2,.2)], repere((2.2,6.5,7.2), (0,1,-.15)), 'email_blanc', 7)
    vapeur((2.2,7.1,7.15), (.2,1,-.3), debit=.25, taille=.02, vitesse=.6, rythme=6.)

# ================ 4. train de battement : pignon 12, deux roues de 60, manivelles
def rouage(nom, z, ep, Mx, mat, P, bras=0):
    rp = m*z/2; pas = 2*math.pi/z; rr = rp-1.16*m
    V = [(r*math.cos(a), r*math.sin(a), h) for h in (ep/2, -ep/2) for i in range(z) for r, a in zip((rr, rp+m*1.1, rr), pas*(i+np.array((-.38,0,.38))))]; n = 3*z; F = []
    for i in range(z): b = 3*i; F += [(b, b+1, b+2)]+[(b+k, n+b+k, n+b+k+1, b+k+1) for k in range(2)]
    k = 14 if bras else 8; c = len(V); ri = rp*.72 if bras else rp*.25
    V += [(r*math.cos(2*math.pi*j/k), r*math.sin(2*math.pi*j/k), ep/2) for r in (rr+.004, ri) for j in range(k)]
    F += [(c+j, c+(j+1) % k, c+k+(j+1) % k, c+k+j) for j in range(k)]
    if bras: c2 = len(V); V += [(ri*math.cos(2*math.pi*j/k), ri*math.sin(2*math.pi*j/k), -ep/2) for j in range(k)]; F += [(c+k+(j+1) % k, c+k+j, c2+j, c2+(j+1) % k) for j in range(k)]
    o = maillage(nom, V, F, mat, lisse=35.); o.matrix_world = Mx; attacher(o, P); ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0., M=Mx.copy()))
    with pris(P):
        M0 = Mx.copy()
        for j in range(bras-2): a = 2*math.pi*(j+.5)/(bras-2); u = V3((math.cos(a), math.sin(a), 0)); baton('Bras_roue', M0@(u*.2), M0@(u*(ri+.08)), .14, mat, 4, 0)
        tour('Moyeu', [(.36 if bras else .12, -ep/2), (.3 if bras else .1, ep/2+.14), (0, ep/2+.18)], M0, 'bronze' if bras else 'acier', 6)
    return o
W = {}; Md = base3((1.5,YW,ZW), UX, -UY)
Mg, ph_g = engrener(Md, m, 60, 60, math.pi); Mp, ph_p = engrener(Md, m, 60, 12, rad(-70))
for s, Mx, ph in ((1, Md, 0.), (-1, Mg, ph_g)):
    W[s] = pivot('roue_d' if s > 0 else 'roue_g', (s*1.5,YW,ZW), R, -UY, UX)
    rouage('Roue_60_d' if s > 0 else 'Roue_60_g', 60, .42, Mx@Matrix.Rotation(ph, 4, 'Z'), 'laiton', W[s], bras=5)
WP = pivot('pignon', tuple(Mp.translation), R, -UY, UX); rouage('Pignon_12', 12, .55, Mp@Matrix.Rotation(ph_p, 4, 'Z'), 'acier', WP)
with pris(WP):
    p = Mp.translation; baton('Vilebrequin', p+V3((0,-.45,0)), p+V3((0,1.3,0)), .13, 'acier_poli', 6)
    prisme('Repere_pignon', rectangle(.16,.09), .06, base3((p.x+.09,p.y-.31,p.z), UX, -UY), 'encre_rouge')
with pris(R):
    for s in (-1, 1): baton('Arbre_roue', (s*1.5,YW+.9,ZW), (s*1.5,YW-.15,ZW), .17, 'acier_poli', 6)
for s in (-1, 1):
    pin = V3((s*(1.5+RC), -5.78, ZW)); haut = V3((s*(3.2-RL), -5.78, ZA))
    with pris(W[s]): baton('Maneton', (pin.x, YW, pin.z), pin+V3((0,-.24,0)), .14, 'acier_poli', 6); baton('Joue_manivelle', (s*1.5,-5.5,ZW), (pin.x,-5.5,pin.z), .17, 'bronze', 4)
    av = set(bpy.data.objects)
    baton('Bielle', pin, haut, .14, 'acier', 5, 0)
    for c in (pin, haut): tour('Tete_bielle', [(.32,-.14), (.32,.14), (0,.17)], repere(c, -UY), 'acier', 5)
    viser(set(bpy.data.objects)-av, W[s], pin, AIL[s], haut)

# ================ 5. ailes : trois lattes, voile de laiton, levier
K = math.tan(rad(7))
def inter(x, T):
    xs, ys = zip(*T); return float(np.interp(x, xs, ys))
BA = [(0,-4.9), (10,-5.3), (24,-4.6), (36,-3.4), (41.8,-2.0)]                  # bord d'attaque
BF = [(0,6.0), (5,9.4), (9,6.4), (15,9.0), (20,5.2), (27,7.0), (33,2.6), (38,2.2), (41.8,-.9)]   # bord de fuite festonné aux lattes
for s in (-1, 1):
    def Q(x, y, e=0.): return V3((s*(3.2+x), y, ZA+K*x+e))
    def haut_voile(x, v): return .55*math.sin(math.pi*min(v*1.15, 1))*(1-x/55)+(.16*math.sin(x*2.3+s)*max(0, 1-v*4))
    with pris(AIL[s]):
        X = [.6,5,9,15,20,27,33,41.8]; V_ = [0,.18,.55,1]
        for e, nom in ((.05,'Voile'), (-.05,'Voile_dessous')):
            G = [[Q(x, inter(x,BA)+(inter(x,BF)-inter(x,BA))*v, haut_voile(x,v)+e) for v in V_] for x in X]
            nappe(nom, G, 'laiton_mat', lambda q, e=e: (q[0], q[1], q[2]-e*100), lisse=40.)
        fil('Latte_avant', [Q(x, inter(x,BA), haut_voile(x,0)) for x in (.2,6,13,20,27,34,41.8)], .38, 'fer_noir', 4)
        for nom, T, mat, r in (('Latte_milieu', [(.4,-3.6), (5,-2.8), (10,-1.9), (15,-.95), (20,0), (26,2.1), (33,4.4)], 'fer_noir' if s < 0 else 'acier_poli', .3 if s < 0 else .2),
                               ('Latte_arriere', [(.4,-2.6), (4,.3), (8,2.8), (12,4.8), (16,6.2), (20,5.0)], 'fer_noir', .3)):
            xs = [p[0] for p in T]; fil(nom, [Q(x, y, haut_voile(x, (y-inter(x,BA))/(inter(x,BF)-inter(x,BA)))) for x, y in T], r, mat, 3)
        for x in (9, 20, 33):                                    # nervures brasées, visibles sur les deux faces
            baton('Nervure_aile', Q(x, inter(x,BA), haut_voile(x,0)), Q(x, (inter(x,BA)+inter(x,BF))/2, haut_voile(x,.5)), .15, 'fer_noir', 3, 0)
            baton('Nervure_aile', Q(x, (inter(x,BA)+inter(x,BF))/2, haut_voile(x,.5)), Q(x, inter(x,BF)-.15, haut_voile(x,1)), .12, 'fer_noir', 3, 0)
        if s > 0:                                                # greffe : un rayon de roue ligaturé, avec ses deux manchons
            for x, y in ((10,-1.9), (20,0)): baton('Manchon', Q(x-.7, y-.14, .42), Q(x+.7, y+.14, .45), .32, 'cuivre', 6)
        baton('Emplanture', (s*3.2,-4.7,ZA), Q(.8,-4.9,.1), .42, 'bronze', 6)
        baton('Axe_aile', (s*3.2,-6.0,ZA), (s*3.2,-3.9,ZA), .3, 'acier_poli', 6)
        baton('Levier', (s*3.2,-5.78,ZA), (s*(3.2-RL),-5.78,ZA), .2, 'fer_noir', 5)
        baton('Axe_levier', (s*(3.2-RL),-5.4,ZA), (s*(3.2-RL),-6.05,ZA), .13, 'acier_poli', 6)
        prisme('Gousset', [(0,-1.0), (4.8,-.1), (0,2.0)], .16, Matrix.Translation((s*3.3,-3.8,ZA+.3))@Matrix.Rotation(-s*rad(7), 4, 'Y')@(Matrix.Identity(4) if s > 0 else Matrix.Scale(-1, 4, UX)), 'fer_noir')
        P = [Q(x, inter(x,BA)+.5, .12+haut_voile(x,.04)) for x in (4,14,27,33.5)]; clou(P, [UZ]*len(P), .2)
        if s < 0:
            for x, y, w, h, a, mat in ((24,1.4,3.6,2.8,14,'zinc'), (13,4.8,2.8,2.4,-23,'cuivre')):
                v = (y-inter(x,BA))/(inter(x,BF)-inter(x,BA)); M_ = Matrix.Translation(Q(x,y,haut_voile(x,v)+.14))@Matrix.Rotation(rad(7), 4, 'Y')@Matrix.Rotation(rad(a), 4, 'Z')
                prisme('Rustine', rectangle(w, h), .08, M_, mat); clou([M_@V3((sx*(w/2-.3), sy*(h/2-.3), .06)) for sx in (-1,1) for sy in (-1,1)], [UZ]*4, .16)

# ================ 6. gyroscope de cap : la bosse du ventre
CG = V3((0,1.9,4.55)); GY = pivot('volant_cap', CG, R, UX, UY)
with pris(R):
    for x in (-1.45, 1.45):
        tour('Flasque_gyro', [(2.75,-.3), (3.27,0), (2.75,.3), (2.75,-.3)], repere(CG+UX*x, UX), 'fer_blanc', 10)
        for a in (135, 315): tvis(CG+V3((x*1.09, 3.0*math.cos(rad(a)), 3.0*math.sin(rad(a)))), (np.sign(x),0,0), .16)
    nappe('Bandeau_gyro', [[CG+V3((x, 3.12*math.cos(t), 3.12*math.sin(t))) for t in np.radians(np.linspace(150, 330, 11))] for x in (-1.3, 1.3)], 'fer_blanc', lambda q: (q[0], CG.y, CG.z))
    anneau('Anneau_cardan', CG, UX, 2.62, .14, 'laiton', 12)
    anneau('Anneau_cap', CG, UZ, 2.45, .12, 'bronze', 12)
    for s in (-1, 1): baton('Pivot_cardan', CG+V3((0,s*2.4,0)), CG+V3((0,s*3.15,0)), .14, 'acier_poli', 5)
    baton('Axe_volant', CG-UX*1.6, CG+UX*1.6, .16, 'acier_poli', 6)
    fil('Croisillon', [CG+V3((1.6,0,-2.7)), CG+V3((1.65,0,0)), CG+V3((1.6,0,2.7))], .16, 'laiton_mat', 3)
    fil('Croisillon_g', [CG+V3((-1.6,0,-2.7)), CG+V3((-1.65,0,0)), CG+V3((-1.6,0,2.7))], .16, 'laiton_mat', 3)
    baton('Jet', (.9,1.2,7.5), (.45,1.5,6.5), .2, 'laiton', 6)
    # câble de la lame centrale
    fil('Cable_cap', [CG+V3((0,2.4,.3)), (0,6.6,6.4), (0,9.6,8.8), (0,12.6,10.6)], .09, 'fer_noir', 3)
with pris(GY):
    tour('Volant_cap', [(1.75,-.3), (1.75,-.55), (2.25,-.55), (2.25,.55), (1.75,.55), (1.75,.3)], repere(CG, UX), 'bronze', 12)
    for k in range(4): a = k*math.pi/2+.4; baton('Rayon_cap', CG, CG+V3((0,1.85*math.cos(a), 1.85*math.sin(a))), .24, 'bronze', 4, 0)
    tour('Moyeu_cap', [(0,-.75), (.55,-.6), (.55,.6), (0,.75)], repere(CG, UX), 'laiton', 8)
    baton('Masselotte', CG+V3((-.68,2.0*math.cos(1.18),2.0*math.sin(1.18))), CG+V3((.68,2.0*math.cos(1.18),2.0*math.sin(1.18))), .28, 'acier', 5)

# ================ 7. patin et crochet (il ne marche jamais)
with pris(R):
    for s in (-1, 1):
        fil('Patin', [(s*2.3,-2.9,1.9), (s*2.35,-2.0,.55), (s*2.4,-.4,.28), (s*2.4,4.2,.28), (s*2.3,5.9,.9)], .28, 'laiton' if s < 0 else 'laiton_mat', 5)
        for y in (.3, 3.5): baton('Jambage', (s*1.55,y,3.0 if y < 1 else 3.1), (s*2.4,y+.1,.4), .2, 'fer_noir', 4)
        baton('Semelle_usee', (s*2.4,.2,.2), (s*2.4,3.4,.2), .2, 'acier_poli', 6)
    for y in (.3, 3.5): baton('Entretoise', (-2.0,y,1.4), (2.0,y,1.4), .15, 'fer_noir', 4)
    fil('Crochet', [(0,7.2,8.1), (0,8.6,5.9), (0,8.9,3.6), (0,8.2,2.5), (0,7.2,2.6), (0,6.9,3.5)], .3, 'acier', 5)
    anneau('Oeil_crochet', (0,7.2,8.1), UX, .4, .15, 'fer_noir', 8)

# ================ 8. queue : cinq lames en éventail
QU = V3((0,12.0,10.8))
with pris(R):
    tour('Fuseau_queue', [(.95,0), (.8,1.0), (.55,1.4), (0,1.5)], repere((0,10.8,10.8), UY), 'laiton_mat', 9)
    baton('Axe_eventail', (0,QU.y,9.9), (0,QU.y,11.9), .24, 'acier_poli', 6); tvis((0,QU.y,11.86), UZ, .22, 'laiton')
    anneau('Bague_depeche', (0,8.9,10.6), UY, 2.35, .2, 'laiton', 11)
LAM = []
for i, a in enumerate((-2,-1,0,1,2)):
    P_ = pivot('lame%d' % i, (0,QU.y,10.8+.14*(2-abs(a))+.03*a), R); LAM.append(P_); L = 10.4 if a == 0 else 8.8-.35*abs(a)+(-1.0 if a == 2 else 0)
    with pris(P_):
        Mx = Matrix.Translation((0,QU.y,10.8+.14*(2-abs(a))+.03*a))@Matrix.Rotation(rad(15), 4, 'X')
        prisme('Lame', [(-.28,.2), (.28,.2), (1.22,L*.78), (.8,L-.1), (0,L+.3), (-.8,L-.1), (-1.22,L*.78)], .11, Mx, 'tole_rouillee' if a == 2 else ('laiton' if a == 0 else 'fer_blanc'))
        baton('Nervure', Mx@V3((0,0,.1)), Mx@V3((0,L*.88,.1)), .13, 'acier' if a else 'fer_noir', 4, 1)
        clou([Mx@V3((0,L*.9,.1))], [UZ], .24)
    tourner(P_, z=-a*30); bpy.context.view_layer.update(); P_['repos'] = [list(r) for r in P_.matrix_local]     # l'éventail est la pose de repos

# ================ 9. tête : calotte, yeux de sélénium, mors et cylindre, hélice de distance
T = pivot('tete', (0,-8.6,9.8), R)
with pris(T):
    tour('Soufflet_cou', [(1.2,0), (1.55,.35), (1.05,.8), (1.55,1.25), (1.3,1.75)], repere((0,-7.42,9.97), (0,-1,-.09)), 'mailles', 7)
    tour('Fond_tete', [(2.1,0), (0,.05)], repere((0,-9.02,9.85), -UY), 'fer_noir', 16)
    H = [(-9.0,2.05,2.05,9.85), (-9.7,2.55,2.45,10.0), (-11.0,2.6,2.45,10.1), (-12.2,2.3,2.05,10.0), (-13.0,1.6,1.35,9.75), (-13.35,.6,.55,9.6)]
    nappe('Calotte', [[(rx*math.cos(t), y, z+rz*math.sin(t)) for t in np.linspace(0, 2*math.pi, 13)[:-1]] for y, rx, rz, z in H], 'fer_blanc', lambda q: (0, q[1], 10), ferme=True, lisse=50.)
    tour('Nez', [(.62,0), (0,.12)], repere((0,-13.35,9.6), -UY), 'fer_blanc', 8)
    fil('Couture', [(0,y,z+rz+.02) for y, rx, rz, z in H[:5]], .13, 'laiton_mat', 3)
    anneau('Collet', (0,-9.15,9.87), UY, 2.14, .2, 'laiton', 10)
    for s in (-1, 1):
        c = V3((s*1.55,-12.45,10.55)); d = V3((s*.62,-.76,.16)).normalized(); r = 1.18 if s > 0 else .94; F = repere(c, d)
        tour('Orbite', [(r,-.5), (r*1.08,.34), (r*.9,.46), (r*.7,.3)], F, 'laiton', 10)
        tour('Pastille', [(r*.72,.12), (0,.14)], F, 'fer_noir', 8)
        tour('Selenium', [(r*.3,.11), (0,.2)], F, 'acier_poli', 7)
        tour('Verre_oeil', [(r*.73,.3), (r*.55,.55), (r*.28,.68), (0,.72)], F, 'verre_ambre', 8)
        for a in (.5, 3.6): tvis(F@V3((r*.98*math.cos(a), r*.98*math.sin(a), .4)), d, .11)
    # visière bricolée sur l'œil droit, rustine vissée sur la tempe gauche
    F = repere((1.55,-12.45,10.55), V3((.62,-.76,.16))); up = F.to_3x3().inverted()@UZ; a0 = math.atan2(up.y, up.x)
    nappe('Visiere', [[F@V3((rr*math.cos(a), rr*math.sin(a), h)) for a in np.linspace(a0-1.25, a0+1.25, 8)] for rr, h in ((1.28,.2), (1.5,1.15))], 'tole', lambda q: tuple(F.translation))
    nappe('Visiere_int', [[F@V3((rr*math.cos(a), rr*math.sin(a), h)) for a in np.linspace(a0-1.25, a0+1.25, 8)] for rr, h in ((1.23,.2), (1.45,1.15))], 'fer_noir', lambda q: tuple(F.translation+UZ*6))
    M_ = base3((-2.56,-10.6,10.45), UY, (-1,0,.14)); prisme('Rustine_tempe', rectangle(1.7,1.5), .14, M_, 'cuivre')
    clou([M_@V3((x, y, .1)) for x in (-.6,.6) for y in (-.5,.5)], [(-1,0,.14)]*4, .15)
    # mors supérieur fixe
    for s in (-1, 1):
        fil('Mors_haut', [(s*.55,-12.7,9.2), (s*.55,-14.3,9.45), (s*.55,-15.4,9.3), (s*.55,-15.95,8.75)], .27, 'acier', 4)
    baton('Traverse_mors', (-.8,-13.4,9.3), (.8,-13.4,9.3), .2, 'fer_noir', 5)
    baton('Mat_helice', (0,-10.6,12.3), (0,-10.9,14.0), .2, 'fer_noir', 5)
    baton('Moyeu_helice', (0,-10.6,14.0), (0,-11.5,14.0), .28, 'laiton', 8)
MB = pivot('machoire', (0,-12.6,8.45), T, UX, UY)
with pris(T):
    baton('Axe_machoire', (-.95,-12.6,8.45), (.95,-12.6,8.45), .22, 'acier_poli', 6)
with pris(MB):
    for s in (-1, 1): fil('Mors_bas', [(s*.75,-12.6,8.45), (s*.6,-14.2,7.85), (s*.55,-15.3,7.75), (s*.55,-15.9,8.25)], .25, 'acier_poli', 4)
    baton('Traverse_bas', (-.7,-14.0,7.95), (.7,-14.0,7.95), .18, 'acier', 5)
with pris(T):
    yc, zc = -15.2, 8.55
    baton('Cylindre_depeche', (-2.25,yc,zc), (2.25,yc,zc), .6, 'cuivre', 10)
    for x in (-1.8,1.8): tour('Gorge', [(.6,-.14), (.7,0), (.6,.14)], repere((x,yc,zc), UX), 'laiton', 9)
    
    fil('Fil_plomb', [(2.1,yc,zc-.5), (2.2,yc-.1,7.2), (2.15,yc,6.6)], .05, 'fer_noir', 3)
    tour('Plomb', [(0,-.14), (.36,-.1), (.36,.1), (0,.14)], repere((2.15,yc,6.35), -UY), 'zinc', 8)
PAUP = {}
for s in (-1, 1):                                                 # paupières : un volet de laiton sur chaque œil
    c = V3((s*1.55,-12.45,10.55)); d = V3((s*.62,-.76,.16)).normalized(); r = 1.18 if s > 0 else .94
    ax = UZ.cross(d).normalized(); up = d.cross(ax); PAUP[s] = pivot('paupiere_g' if s < 0 else 'paupiere_d', c, T, d, ax)
    with pris(PAUP[s]):
        nappe('Paupiere', [[c+d*h+(ax*math.cos(a)+up*math.sin(a))*rr for a in np.linspace(rad(12), rad(168), 7)] for rr, h in ((r*.99,.44), (r*.8,.74), (r*.36,.92))], 'laiton', lambda q, c=c: tuple(c))
        fil('Bord_paupiere', [c+d*.93+(ax*x+up*.34)*r for x in (-.5,0,.5)], .11, 'fer_noir', 3)
hel = prisme('Helice', [(-.2,-.3), (.5,-1.95), (-.15,-2.0), (-.35,-.3), (.2,.3), (-.5,1.95), (.15,2.0), (.35,.3)], .1, base3((0,-11.3,14.0), UX, -UY), 'laiton')
rotor(hel, 1.3, parent=T)

# tête ramassée autour du cou : le train d'engrenages se voit de face, sous les joues
def reduire(P_, k, lever, N=V3((0,-8.6,9.8))):
    bpy.context.view_layer.update()
    S = Matrix.Translation(N+V3((0,0,lever)))@Matrix.Scale(k, 4)@Matrix.Translation(-N)
    D = list(P_.children_recursive); W0 = {o: o.matrix_world.copy() for o in D}
    for o in D:                                                   # parents d'abord : les axes et les ancres se déplacent
        if o.type != 'MESH' and not o.name.startswith('Visee'):
            bpy.context.view_layer.update(); w = o.matrix_world.copy(); w.translation = S@W0[o].translation
            if o.name.split('.')[0] in ('Soufflet_cou',): continue
            o.matrix_world = w; bpy.context.view_layer.update()
            if 'repos' in o: o['repos'] = [list(r) for r in o.matrix_local]
    bpy.context.view_layer.update()
    for o in D:
        if o.type != 'MESH': continue
        nom = o.name.split('.')[0]; W = o.matrix_world.copy()
        if nom == 'Soufflet_cou': M_ = Matrix.Identity(4)
        elif nom in ('Cylindre_depeche', 'Gorge', 'Fil_plomb', 'Plomb', 'Helice'):      # cotes de la fiche : déplacés, pas réduits
            c = sum((W0[o]@v.co for v in o.data.vertices), V3())/len(o.data.vertices); M_ = Matrix.Translation(S@c-c)
        else: M_ = S
        o.data.transform(W.inverted()@M_@W0[o])
reduire(T, .76, 1.1)

# ================ 10. marques, vis, plaques
with pris(R):
    F = base3((3.84,4.4,11.98), UY, (.9,0,.42)); prisme('Plaque', rectangle(2.4,1.2), .14, F, 'laiton_mat'); texte('12B', F@Matrix.Translation((0,0,.08)), .78)
    for x in (-.95,.95): tvis(F@V3((x,0,.06)), (.9,0,.42), .14)

# ---------------- ancres
ancre('regard', (0,-13.2,10.5), (0,-1,0), parent=T)
ancre('interaction', (0,-15.3,8.55), (0,-1,0), parent=T, action='retirer_depeche')
ancre('interaction', (BX,10.6,BZ), (0,1,0), parent=R, action='remplir_bouteille')
ancre('accroche', (0,7.9,2.6), (0,0,-1), parent=R, sorte='crochet_perchoir')

# ---------------- cycles
def battre(a):
    """angle de manivelle a (rad) : les deux roues en sens contraires, le pignon cinq fois plus vite, les ailes en miroir"""
    d = math.degrees(a); tourner(W[1], z=d); tourner(W[-1], z=-d); tourner(WP, z=-5*d)
    th = math.degrees(math.asin(RC*math.sin(a)/RL))              # manivelle en haut : le levier monte, le saumon descend
    tourner(AIL[1], y=th); tourner(AIL[-1], y=-th); return th
def eventail(o):
    for i, a in enumerate((-2,-1,0,1,2)): tourner(LAM[i], z=-a*o)     # o : ouverture en plus du repos, en degrés par rang
def palier(t, K_):
    """interpolation à paliers : il regarde, puis tourne d'un coup"""
    for (t0, v0), (t1, v1) in zip(K_, K_[1:]):
        if t0 <= t <= t1: u = (t-t0)/max(t1-t0, 1e-6); return v0+(v1-v0)*u*u*(3-2*u)
    return K_[-1][1]
def repos(t):
    placer(R, rx=palier(t, [(0,0), (.5,0), (.56,7), (.6,3), (.64,8), (.72,0), (1,0)]))
    lacet = palier(t, [(0,0), (.08,0), (.13,38), (.3,38), (.35,-30), (.46,-30), (.52,0), (.76,0), (.8,-14), (.9,-14), (.96,0), (1,0)])
    pic = palier(t, [(0,0), (.52,0), (.57,30), (.6,10), (.64,32), (.7,0), (1,0)])
    roule = palier(t, [(0,0), (.12,0), (.18,14), (.3,14), (.36,-9), (.46,-9), (.52,0), (1,0)])
    tourner(T, x=pic, y=roule, z=lacet)
    cligne = palier(t, [(0,0), (.05,0), (.07,1), (.095,0), (.33,0), (.355,1), (.38,0), (.5,0), (.57,.45), (.72,.45), (.76,0), (.93,0), (.945,1), (.96,0), (.975,1), (.99,0), (1,0)])
    for s in (-1, 1): tourner(PAUP[s], x=48*cligne)
    clac = palier(t, [(0,0), (.55,0), (.575,-18), (.6,0), (.62,-18), (.645,0), (.84,0), (.86,-12), (.88,0), (.9,-12), (.92,0), (1,0)])
    tourner(MB, z=-clac)
    battre(rad(palier(t, [(0,-15), (.64,-15), (.72,14), (.8,-32), (.86,-15), (1,-15)])))       # au perchoir, les ailes sont calées en V
    eventail(palier(t, [(0,0), (.36,0), (.42,6), (.48,0), (.66,0), (.72,-9), (.82,0), (1,0)]))
    tourner(GY, z=0)
cycle('repos', 4.6, repos)
def marche(t):
    a = 2*math.pi*5*t; th = battre(a)
    placer(R, dz=15+.9*math.sin(a+1.2), rx=-4+1.5*math.sin(a))
    tourner(T, x=4-1.5*math.sin(a)); tourner(MB, z=0)
    for s in (-1, 1): tourner(PAUP[s], x=14)
    eventail(-7+2*math.sin(a)); tourner(LAM[2], y=6*onde(t))     # la lame centrale corrige le cap
    tourner(GY, z=360*3*t)
cycle('marche', 5*5*60/2300, marche, avance=8.3)
import anim; anim.IPS = 48                                       # six poses par battement à 7,7 Hz

exporter(dict(titre='Pigeon télégraphe', espece='pigeon télégraphe', code='BES-VOL-PIGEON', individu='Douze-Bis', metier='porteur de dépêches', fiche='docs/bestiaire/volants/pigeons-telegraphes.md',
              resume='Un fuseau de fer-blanc à air comprimé qui porte un cylindre gravé d’un relais à l’autre.'), taille=(90, 38, 0))
