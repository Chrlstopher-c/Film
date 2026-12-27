# La Grande Aiguilleuse de carrefour (BES-FIX-HORL), HORL-V-0041. Dix-huit mètres, l'avant regarde -Y.
# Silhouette : fût étroit de brique et de fonte, cage vitrée de rouages qui déborde en encorbellement, tête à quatre disques blancs, cloche à nu sous son arceau.
# Masses : socle de pierre, fût, galerie aux automates, cage (le cœur), tête, cornets, arceau.
# Asymétrie : fenêtre du balancier au flanc droit, échelle du Régleur au flanc gauche, marteau d'un côté de la cloche, tôles rapportées.
# Face avant : second poids et train de sonnerie à nu, roue de 1,3 m qui déborde du fût ; estrade des automates en encorbellement ; barillet au dos.
# Énergie : poids de 900 kg dans le fût, remonté par un moteur 110 V, vis sans fin ; rien d'autre ne l'alimente.
# Geste : elle sonne (marteau, rouage de sonnerie, volant à ailettes, ronde des automates) ; peur : les volets des cornets se ferment.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from archi import Lot, pan, echelle, garde_corps, console, lanterne
_riv = Lot.rivets
Lot.rivets = lambda s, P, n, r, mat='bronze', fin=False: _riv(s, P, n, r, mat, True)
_tuyau = tuyau
def tuyau(nom, pts, r, mat, lisse=True, rayons=None, n=None, bouts=True): return _tuyau(nom, pts, r, mat, lisse, rayons, n or 6, bouts)
import random; rnd = random.Random(41)
demarrer('horloge_publique', 'structure', tol=.65)
import meca as M_
def _dents(m, z, trou=0., bras=0, **k):
    """denture à quatre points par dent : la forme se lit, le budget tient"""
    rp = m*z/2; ra = rp+m; rr = rp-1.16*m; g = math.pi/z
    L = [[(q*math.cos(2*g*i+o), q*math.sin(2*g*i+o)) for i in range(z) for q, o in ((rr,-g*.68),(ra,-g*.27),(ra,g*.27),(rr,g*.68))]]
    if trou: L.append(cercle(0, 0, trou, 10))
    if bras:
        ro = rr-2.2*m; ri = max(trou*2.4, rp*.22); w = .07*rp+.25*m
        for i in range(bras):
            a0 = 2*math.pi*i/bras; a1 = a0+2*math.pi/bras
            L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 4)]+[(ri*math.cos(a), ri*math.sin(a)) for a in (a1-w/ri, a0+w/ri)])
    return L
M_._developpante = lambda m, z, **k: _dents(m, z, **{a: b for a, b in k.items() if a in ('trou', 'bras')})
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False):
    a, c = r*.95, r*.95
    o = maillage('Vis', [(-a,-a,-r*.6),(a,-a,-r*.6),(a,a,-r*.6),(-a,a,-r*.6),(-a*.75,-a*.75,c),(a*.75,-a*.75,c),(a*.75,a*.75,c),(-a*.75,a*.75,c)], [(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], mat, lisse=30.)
    o.matrix_world = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
M_.vis = vis
_pl = M_.plaque
M_.plaque = lambda nom, c, ep, Mx, mat, biseau=0.: _pl(nom, c, ep, Mx, mat, 0.)     # roues à chants vifs : le budget paie les trains ajoutés
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    for i in range(n): a = a0+i*TAU_/n; vis(Mx@V3((R0*math.cos(a), R0*math.sin(a), z)), Mx.to_3x3()@UZ, r, mat)
TAU_ = 2*math.pi
LA, LM, CU, BZ, FN, FO, AC, AP, BR, PI, VT, EM, EN, RG, TR = 'laiton', 'laiton_mat', 'cuivre', 'bronze', 'fer_noir', 'fonte', 'acier', 'acier_poli', 'brique', 'pierre', 'peinture_verte', 'email_blanc', 'encre', 'tole_rouillee', 'trou'
TAU = 2*math.pi; rad = math.radians
W0 = -1./3600.                      # arbre des minutes : un tour par heure

def anneau(nom, r0, r1, ep, Mx, mat, n=48, z=0.):
    """couronne pleine à bords biseautés"""
    return tour(nom, [(r0,z-ep/2),(r1-ep*.2,z-ep/2),(r1,z-ep*.2),(r1,z+ep*.2),(r1-ep*.2,z+ep/2),(r0,z+ep/2),(r0,z-ep/2)], Mx, mat, n)
def face(c, x, n): return base3(c, x, n)      # repère de face : x horizontal, y en haut, z dehors

# ============================================================ 1. SOCLE : deux marches de pierre, platine, chasse-roues
S = Lot('Socle')
S.boite(-150,150,-150,150,0,30,PI,'-z', col=True); S.boite(-132,132,-132,132,30,62,PI,'-z', col=True)
S.boite(-122,122,-122,122,62,74,FO,'-z')
for sx in (-1,1):
    for sy in (-1,1):
        S.rev([(19,30),(17,42),(9,70),(10,76),(4,82),(0,82)], (sx*141,sy*141,0), UZ, FO, 10)
        S.boulon((sx*113,sy*113,74), UZ, 3.2, AC)
for k in range(9):                                   # joints des marches
    x = -140+k*35+rnd.uniform(-4,4); S.boite(x-.6,x+.6,-150.4,-150,2,28,FN,'+y'); S.boite(x+9,x+10.2,150,150.4,2,28,FN,'-y')
S.fin()

# ============================================================ 2. FÛT : brique cerclée de fonte, ajouré où la machine se voit
F = Lot('Fut_brique'); C = Lot('Fut_fonte')
def paroi(axe, sgn, demi, z0, z1, trou=None, ep=20.):
    """mur de brique d'une face (axe 'x' ou 'y', côté sgn), trou = (u0, u1, t0, t1)"""
    def b(u0,u1,t0,t1):
        if u1-u0 < .5 or t1-t0 < .5: return
        a, c = sorted((sgn*(demi-ep), sgn*demi))
        if axe == 'y': F.boite(u0,u1,a,c,t0,t1,BR)
        else: F.boite(a,c,u0,u1,t0,t1,BR)
    d = demi if axe == 'y' else demi-ep
    if trou is None: b(-d,d,z0,z1); return
    u0,u1,t0,t1 = trou; b(-d,u0,z0,z1); b(u1,d,z0,z1); b(u0,u1,z0,t0); b(u0,u1,t1,z1)
# base 220, fût 190
paroi('y',-1,110,74,430,(-62,62,120,360)); paroi('y',1,110,74,430); paroi('x',1,110,74,430); paroi('x',-1,110,74,430)
paroi('y',-1,95,470,955,(-52,-12,540,900),18); paroi('y',1,95,470,955,None,18); paroi('x',1,95,470,955,(-44,44,500,935),18); paroi('x',-1,95,470,955,None,18)
F.fin()
def cadre_baie(Mx, l, z0, z1, mat=FO, e=8.):
    for x in (-l/2-e/2, l/2+e/2): C.boite(x-e/2,x+e/2,-6,3,z0-e,z1+e,mat,T=Mx)
    for z in (z0-e/2, z1+e/2): C.boite(-l/2,l/2,-7,3,z-e/2,z+e/2,mat,T=Mx)
    for x in (-l/2-e/2, l/2+e/2): C.couture(Mx@V3((x,-6.4,z0)), Mx@V3((x,-6.4,z1)), 24, 1.6, BZ, Mx.to_3x3()@V3((0,-1,0)))
FAV = pan((0,-110,0)); FAV2 = pan((-32,-95,0)); FDR = pan((95,0,0),(1,0,0))
cadre_baie(FAV, 124, 120, 360, FO, 12); cadre_baie(FAV2, 40, 540, 900); cadre_baie(FDR, 88, 500, 935)
for z in np.linspace(560,880,5): C.boite(-55,-9,-99,-96,z-1,z+1,FN)          # petits fers de la meurtrière
for x in np.linspace(-62,62,9): C.cyl((x,-113,120),(x,-113,360),1.5,FN,6,False)   # grille du puits du poids
for z in (170,250,310): C.boite(-64,64,-115.5,-112.5,z-2,z+2,FN); C.rivets([(x,-116,z) for x in np.linspace(-62,62,9)], -UY, 2.1, BZ, True)
# chaînes d'angle de fonte et cerclages
for demi, z0, z1 in ((110,74,430), (95,470,955)):
    for sx in (-1,1):
        for sy in (-1,1):
            C.boite(sx*demi-6, sx*demi+6, sy*demi-6, sy*demi+6, z0, z1, FO)
            C.couture((sx*(demi+6.2), sy*(demi-1), z0+20), (sx*(demi+6.2), sy*(demi-1), z1-20), 20, 2.1, BZ, V3((sx,0,0)), True)
            C.couture((sx*(demi-1), sy*(demi+6.2), z0+20), (sx*(demi-1), sy*(demi+6.2), z1-20), 20, 2.1, BZ, V3((0,sy,0)), True)
for z, d in ((100,113), (398,113), (640,98), (790,98)):
    for sy in (-1,1):
        if not (d == 113 and z == 100 and False): C.boite(-d-4,d+4,sy*d-2,sy*d+3,z-6,z+6,FN) if not (z in (640,790)) else C.boite(-d-4 if sy > 0 else -d-4, -60 if sy < 0 else d+4, sy*d-2, sy*d+3, z-6, z+6, FN)
    if z in (640,790): C.boite(-4,d+4,-d-3,-d+2,z-6,z+6,FN); C.boite(-d-4,-d+2,-d,d,z-6,z+6,FN); C.boite(d-2,d+4,-d,-52,z-6,z+6,FN); C.boite(d-2,d+4,52,d,z-6,z+6,FN)
    else:
        for sx in (-1,1): C.boite(sx*d-2.5,sx*d+2.5,-d,d,z-6,z+6,FN)
    for sx in (-1,1):
        for sy in (-1,1): C.boulon((sx*(d-8), sy*(d+3), z), V3((0,sy,0)), 2.6, BZ if (sx+sy) == 0 else FN)
# bandeaux moulurés entre base et fût
for z0, prof in ((424, [(112,0),(124,8),(126,22),(116,26),(118,40),(104,50)]), (950, [(96,0),(100,10),(118,30),(122,44),(100,50)])):
    for (r0,h0),(r1,h1) in zip(prof, prof[1:]):
        for sy in (-1,1): C.add(PI if z0 < 500 else FO, [(-r0,sy*r0,z0+h0),(r0,sy*r0,z0+h0),(r1,sy*r1,z0+h1),(-r1,sy*r1,z0+h1)], [(0,1,2,3) if sy < 0 else (3,2,1,0)])
        for sx in (-1,1): C.add(PI if z0 < 500 else FO, [(sx*r0,-r0,z0+h0),(sx*r0,r0,z0+h0),(sx*r1,r1,z0+h1),(sx*r1,-r1,z0+h1)], [(0,1,2,3) if sx > 0 else (3,2,1,0)])
C.fin()
boite_col((0,0,500),(212,212,860))

# ============================================================ 3. POIDS MOTEUR (900 kg) et son câble, visibles à la grille
P = Lot('Poids')
P.rev([(0,175),(30,178),(33,188),(33,292),(30,304),(12,310),(0,310)], (-10,-52,0), UZ, FO, 20)
for z in (200,236,272): P.rev([(33,z-4),(36,z-2),(36,z+2),(33,z+4)], (-10,-52,0), UZ, FN, 20, False)
P.rev([(7,308),(9,318),(4,330),(0,330)], (-10,-52,0), UZ, AC, 10)
P.rev([(0,-6),(12,-6),(14,0),(12,6),(0,6)], (-10,-52,330), UY, BZ, 12)                      # poulie mouflée
for x in (-44,24): P.cyl((x,-52,124),(x,-52,420),2.2,AP,8,False)                         # guides
P.boite(-48,28,-58,-46,118,128,FN); P.boite(-48,28,-58,-46,416,426,FN)
for x in (-22,2): P.tube([(x,-52,332),(x,-56,700),(x,-72,1000),(x,-80,1092)], 1.1, AC, 5)
P.fin()
plaque_id((-10,-85.3,238), -UY, [('900 kg',6)], 24, 11, BZ)
panneau('cote_poids', (40,-116,388), (0,-1,0), 24)

def prise(c, z1, ph, z2, an, m):
    a = m*(z1+z2)/2; c2 = (c[0]+a*math.cos(an), c[1]+a*math.sin(an))
    return c2, an+math.pi+math.pi/z2+(an-ph)*z1/z2
def R_(nom, m, z, ep, T, c, dz, ph, mat, w, br=None):
    return roue(nom, m, z, ep, T@Matrix.Translation((c[0],c[1],dz))@Matrix.Rotation(ph,4,'Z'), mat, w, trou=min(m*z*(.05 if z > 40 else .1), 1.5), bras=(br if br is not None else (6 if z > 60 else 5 if z > 30 else 0)))
def arbre(T, c, z0, z1, r=2.2):
    barre('Arbre', T@V3((c[0],c[1],z0)), T@V3((c[0],c[1],z1)), r, AP, n=8)
    tour('Ecrou_arbre', [(0,0),(r*1.9,0),(r*1.7,r),(r*.8,r*1.3),(0,r*1.3)], T@Matrix.Translation((c[0],c[1],z1-r)), BZ, 6)

# ---- 3b. second poids, second rouage : la sonnerie, à nu sur la face avant (roue de 1,3 m qui déborde du fût)
TF = face((0,-112,0), UX, -UY)
w1 = (78., 832.); w2, f2 = prise(w1, 64, 0., 16, rad(205), 2.)
w3, f3 = prise(w2, 36, 0., 12, rad(100), 2.)
W1 = pivot('remontoir_grande', TF@V3((w1[0],w1[1],0)), None, (0,-1,0), (1,0,0))
W2 = pivot('remontoir_pignon', TF@V3((w2[0],w2[1],0)), None, (0,-1,0), (1,0,0))
W3 = pivot('remontoir_volee', TF@V3((w3[0],w3[1],0)), None, (0,-1,0), (1,0,0))
with pris(W1):
    R_('Sonnerie_grande_roue', 2., 64, 5., TF, w1, 0, 0., LA, 0., 4)
    Tb_ = TF@Matrix.Translation((w1[0],w1[1],12))
    tour('Tambour_sonnerie', [(0,-7),(30,-7),(30,-4),(24,-4),(24,4),(30,4),(30,7),(0,7)], Tb_, BZ, 22)
    for k in range(4):
        a = TAU*k/4+.4; vis(TF@V3((w1[0]+17*math.cos(a), w1[1]+17*math.sin(a), 19)), -UY, 3.4, AC)
with pris(W2):
    R_('Sonnerie_pignon', 2., 16, 8., TF, w2, 0, f2, AC, 0.); R_('Sonnerie_roue_volee', 2., 36, 4., TF, w2, 8, 0., CU, 0., 4)
with pris(W3): R_('Sonnerie_pignon_volee', 2., 12, 6., TF, w3, 8, f3, AC, 0.)
for c, z1 in ((w1,22), (w2,15), (w3,13)): arbre(TF, c, -18, z1, 4. if c == w1 else 2.8)
Q = Lot('Bati_sonnerie')
for c in (w1,w2,w3):
    Q.boite(-36,108,-103,-97,c[1]-5,c[1]+5,FN); Q.rev([(8,0),(8,7),(4,9),(0,9)], (c[0],-101,c[1]), -UY, BZ, 12)
for x in (-32,100): Q.boite(x-4,x+4,-99,-95,770,852,FN); Q.boulon((x,-103,832),-UY,3,AC); Q.boulon((x,-103,798),-UY,3,AC)
for x in (71,133):                                                             # glissières du poids de sonnerie
    Q.cyl((x,-126,474),(x,-126,700),2.6,AP,8,False)
    for z in (476,698): Q.boite(x-5,x+5,-128,-95,z-4,z+4,FO)
for z in (476,698): Q.boite(56,138,-99,-94,z-5,z+5,FN); Q.boulon((64,-99,z),-UY,2.8,AC); Q.boulon((86,-99,z),-UY,2.8,AC)
Q.fin()
Q = Lot('Poids_sonnerie')
Q.rev([(0,532),(21,535),(25,544),(25,632),(21,642),(8,648),(0,648)], (102,-124,0), UZ, FO, 16)
for z in (556,588,620): Q.rev([(25,z-4),(28,z-2),(28,z+2),(25,z+4)], (102,-124,0), UZ, LA, 16, False)
Q.boite(69,135,-129,-119,582,594,FN); Q.rev([(5,646),(7,656),(3,664),(0,664)], (102,-124,0), UZ, AC, 10)
Q.fin()
chaine([(102,-124,834),(102,-124,745),(102,-124,662)], 9., 4., False, AC)
# barillet de réserve au dos (K-E13)
TK = face((0,108,0), -UX, UY); k1 = (-4., 712.); k2, h2 = prise(k1, 40, 0., 16, rad(32), 2.)
R_('Barillet_roue', 2., 40, 5., TK, k1, 0, 0., BZ, .01, 4); R_('Barillet_pignon', 2., 16, 7., TK, k2, 0, h2, AC, -.025)
tour('Barillet', [(0,3),(27,3),(27,14),(22,17),(0,17)], TK@Matrix.Translation((k1[0],k1[1],0)), LA, 24)
for c in (k1,k2): arbre(TK, c, -14, 19, 3.4)
Q = Lot('Bati_barillet')
for c in (k1,k2):
    Q.boite(-66,66,95,101,c[1]-5,c[1]+5,FN)
    for x in (-60,60): Q.boulon((x,101,c[1]),UY,3,AC)
Q.fin()

# ============================================================ 4. BALANCIER À GRIL (4 s), fenêtre du flanc droit
PX, ZS = 62., 1000.
hub = tour('Suspension_lames', [(0,-7),(3.4,-7),(3.4,7),(0,7)], repere((PX,0,ZS), UX), AC, 10)
bal = oscillant(hub, rad(2.), .25)
B = Lot('Gril')
for y in (-4.2, 4.2): B.boite(PX-.4,PX+.4,y-1.4,y+1.4,975,998,AP)
B.boite(PX-4,PX+4,-17,17,968,977,LA); B.boite(PX-4,PX+4,-17,17,668,677,LA); B.boite(PX-4,PX+4,-15,15,914,922,LM)
for i, y in enumerate((-14,-10.5,-7,-3.5,0,3.5,7,10.5,14)):                              # 5 tiges d'acier, 4 de laiton, alternées
    acier = i % 2 == 0; z0 = 672 if y else 628
    B.cyl((PX,y,z0),(PX,y,972 if y else 918), .95 if acier else 1.1, AP if acier else LA, 6, False)
    for z in (972, 672): B.rev([(1.5,z-6 if z > 800 else z+4),(1.5,z-3 if z > 800 else z+7)], (PX,y,0), UZ, FN, 6)
for z in (760,850): B.boite(PX-1.6,PX+1.6,-16,16,z-1.6,z+1.6,FN)
B.cyl((PX,0,540),(PX,0,628),1.4,AP,8,False)
B.rev([(0,-7),(17,-7),(23,-4.5),(26,-1),(26,1),(23,4.5),(17,7),(0,7)], (PX,0,602), UX, LA, 36)     # lentille polie
B.rev([(26.2,-1.4),(27.2,0),(26.2,1.4)], (PX,0,602), UX, AP, 36, False)
B.rev([(8,0),(9,1.5),(5,3),(0,3)], (PX+7,0,602), UX, BZ, 14)
B.rev([(5,0),(5,4),(8,5),(8,9),(5,10),(0,10)], (PX,0,552), UZ, BZ, 12)                             # écrou de marche gradué
B.rivets([(PX+8*math.cos(a), 8*math.sin(a), 559) for a in np.linspace(0,TAU,10,endpoint=False)], UZ, 1., FN, True)
B.cyl((PX,0,528),(PX,0,554),1.1,AC,8); B.rev([(2,526),(3.4,530),(2,534)], (PX,0,0), UZ, 'fer_blanc', 8)   # plomb de scellement
B.fin(bal)
K = Lot('Fond_balancier')
K.boite(36,39,-60,60,490,970,'peinture_noire'); K.boite(39,40,-2,2,500,960,FN); K.boite(36,82,-62,-58,486,492,FN); K.boite(36,82,58,62,486,492,FN)
for y in (-24,24): K.boite(93.5,96,y-1,y+1,500,935,FN)
for z in (640,790): K.boite(93.5,96.5,-44,44,z-1.4,z+1.4,FN)
K.boite(38,78,-62,-60,960,968,FN); K.boite(38,78,60,62,960,968,FN)
K.fin()
K = Lot('Console_balancier')
K.boite(PX-9,PX+9,-30,-24,1004,1014,FO); K.boite(PX-9,PX+9,24,30,1004,1014,FO); K.boite(PX-4,PX+4,-30,30,1006,1012,FN)
for y in (-27,27): K.cyl((PX,y,956),(PX,y,1006),2.5,FN,8,False); K.cyl((PX,y,956),(95,y,940),2.5,FN,8,False); K.boulon((PX-4,y,1009),-UX,2.2,AC)
K.boite(PX+1,PX+10,-44,44,492,497,FN); K.rivets([(PX+10,y,497) for y in range(-40,41,10)], UZ, 1.4, BZ)   # arc gradué sous la lentille
for y in range(-24,25,4): K.boite(PX+9.6,PX+10.6,y-.25,y+.25,492,497 if y % 12 else 500,EN)
K.boite(PX+2,95,-3,3,490,494,FN)
K.fin()
lampe_ampoule((30,28,900),(.5,-.3,-1),3.4, puissance=45., portee=6.); barre('Douille_fut', V3((30,28,900))+V3((.5,-.3,-1)).normalized()*2, V3((30,28,900))+V3((.5,-.3,-1)).normalized()*4.6, 2.45, BZ, n=8)
barre('Potence_lampe', (30,28,900), (30,80,930), 1.3, FN)

# ============================================================ 5. GALERIE des automates sur consoles (z = 1000)
G = Lot('Galerie')
def dalle(x0,x1,y0,y1): G.boite(x0,x1,y0,y1,992,1002,'plaque_sol', col=True)
dalle(-182,182,-182,-60); dalle(-182,182,60,182); dalle(-182,-164,-60,60); dalle(-112,-90,-60,60); dalle(90,182,-60,60)
G.boite(-90,90,-90,90,986,998,FO)
for sy in (-1,1): G.boite(-185,185,sy*182-4,sy*182+4,988,1004,FN); G.couture((-176,sy*186.3,996),(176,sy*186.3,996),22,2,BZ,V3((0,sy,0)))
for sx in (-1,1): G.boite(sx*182-4,sx*182+4,-178,178,988,1004,FN); G.couture((sx*186.3,-170,996),(sx*186.3,170,996),22,2,BZ,V3((sx,0,0)))
dalle(-166,166,-266,-182)                                  # estrade de parade : les automates sortent de la cage
G.boite(-170,170,-270,-262,988,1004,FN); G.couture((-160,-270.3,996),(160,-270.3,996),14,2.2,BZ,-UY,True)
for x in (-166,166): G.boite(x-4,x+4,-266,-182,988,1004,FN)
for x, x1, z1 in ((-96,-88,876),(136,88,934)):
    G.boite(x-5,x+5,-264,-90,978,992,FO); G.barreau((x,-250,980),(x1,-93,z1),8,8,FN)
    G.boite(x1-9,x1+9,-99,-93,z1-20,z1+18,FO); G.boulon((x1,-99,z1-12),-UY,2.6,AC); G.boulon((x1,-99,z1+10),-UY,2.6,AC)
garde_corps([(-178,-178,1002),(-162,-178,1002),(-162,-262,1002),(162,-262,1002),(162,-178,1002),(178,-178,1002),(178,178,1002),(-178,178,1002)], 62, 72, FN, 'croix' if False else 'tube', LM, False, True, G)
G.fin()
for d, o in (((0,-1,0),(0,-95,0)), ((1,0,0),(95,0,0)), ((0,1,0),(0,95,0)), ((-1,0,0),(-95,0,0))):
    Mx = pan(o, d)
    for x in (-74,74): console(Mx, x, 990, 82, FN, x > 0 and d[1] < 0)

lanterne((174,-174,993.5), 34, puissance=55., portee=8.)

# ============================================================ 6. ÉCHELLE DU RÉGLEUR, flanc gauche, puis conduites
echelle(pan((-116,0,0),(-1,0,0)), 0, 66, 996, 42, 24, True)
for z in (130,330,560,760,930):
    for y in (-18,18): barre('Scellement', (-92 if z > 430 else -105, y, z), (-140, y, z), 1.6, FN, n=6)
cable = [(-60,116,66),(-60,116,420),(-60,102,470),(-60,102,950),(-60,110,1040),(-96,110,1066)]
tuyau('Cable_110V', cable, 2.4, 'peinture_noire', False)
for z in (130,230,330,520,620,720,820,920):
    yy = 116 if z < 430 else 102
    tour('Isolateur', [(0,0),(3,0),(3,4),(5,6),(3,8),(5,10),(3,12),(0,12)], repere((-60,yy-9 if z > 430 else yy-6,z), UY), 'porcelaine', 8)
tuyau('Tube_porte_voix', coudes([(34,110,70),(34,120,100),(34,120,380),(34,102,480),(34,102,940),(34,120,1000),(34,150,1040),(34,150,1290),(34,118,1315)], 9), 3.2, CU, False)
for z in (140,320,600,800,1100,1240): tour('Collier_tube', [(3.4,-3),(4.6,-2),(4.6,2),(3.4,3)], repere((34,120 if z < 430 else 150 if z > 1030 else 102,z), UZ), LA, 8)

# ============================================================ 7. CAGE VITRÉE (z 1002 à 1300)
K = Lot('Cage'); V = Lot('Vitres')
K.boite(-156,156,-156,156,1002,1014,FO); K.boite(-150,150,-150,150,1014,1018,LA,'-z')
for sx in (-1,1):
    for sy in (-1,1):
        K.boite(sx*144-6,sx*144+6,sy*144-6,sy*144+6,1012,1300,FO)
        for z in (1022,1288): K.rev([(8.5,-5),(10,-3),(10,3),(8.5,5)], (sx*144,sy*144,z), UZ, LA, 12, False)
        K.rev([(3.6,1030),(4.4,1036),(3.2,1046),(3.2,1270),(4.4,1280),(3.6,1286)], (sx*153,sy*153,0), UZ, LA, 10, False)
for axe in range(4):
    T = Matrix.Rotation(rad(90*axe), 4, 'Z')
    for x in (-72, 72): K.boite(x-2,x+2,-147,-143,1018,1296,FN,T=T); K.couture(T@V3((x,-147.3,1040)), T@V3((x,-147.3,1270)), 22, 1.9, LA, T.to_3x3()@(-UY), True)
    for z in (1024, 1236, 1292): K.boite(-140,140,-148,-143,z-3,z+3,FN,T=T)
    for x0, x1 in ((-139,-74),(-70,70),(74,139)):
        for z0, z1 in ((1028,1232),(1240,1288)):
            if axe == 0 and x0 > 0 and z0 > 1100: continue           # carreau parti, remplacé par une tôle
            V.boite(x0,x1,-145.3,-145,z0,z1,'verre','-x+x-z+z+y',T=T)
    K.rivets([T@V3((x,-148.4,z)) for x in np.linspace(-132,132,9) for z in (1024,1292)], T.to_3x3()@(-UY), 2, BZ, True)
K.boite(73,140,-147.5,-145,1239,1290,RG); K.rivets([(x,-147.8,z) for x in (78,135) for z in (1244,1285)], -UY, 2.2, AC)
K.boite(-158,158,-158,158,1298,1304,FO)
for sy in (-1,1): K.boite(-164,164,sy*158-6,sy*158+6,1302,1314,FO); K.boite(-168,168,sy*162-6,sy*162+6,1312,1320,LM)
for sx in (-1,1): K.boite(sx*158-6,sx*158+6,-152,152,1302,1314,FO); K.boite(sx*162-6,sx*162+6,-156,156,1312,1320,LM)
K.boite(-150,150,-150,150,1304,1344,VT)
for sy in (-1,1): K.couture((-156,sy*168.3,1316),(156,sy*168.3,1316),18,1.6,BZ,V3((0,sy,0)),True)
K.fin(); V.fin()
# platines ajourées et piliers : elles portent les quatre trains
def platine(T, pts_trous, z0=1016, z1=1240, x0=-112, x1=112):
    """montants et traverses de laiton, paliers de bronze sur les axes"""
    Q = Lot('Platine', T)
    for x in (x0, x1): Q.boite(x-4,x+4,z0,z1,-2,2,FN)
    for z in (z0+8, z1-4): Q.boite(x0,x1,z-4,z+4,-2.5,1.5,FN)
    for (x,y) in pts_trous:
        Q.boite(x0,x1,y-2.6,y+2.6,-1.8,1.8,FN); Q.rev([(6,-2),(6,3.5),(3,4.5),(0,4.5)], (x,y,0), UZ, BZ, 12)
        for u in (x0, x1): Q.rivets([(u,y,2.3)], UZ, 2.2, BZ)
    for x in (x0, x1):
        for y in (z0+8, z1-4): Q.boulon((x,y,2), UZ, 2.6, AC)
    Q.fin()
# ---- 7a. face avant : le rouage de l'heure
TA = face((0,-108,0), UX, -UY)
cG = (-66., 1096.); R_('Grande_roue_poids', 2., 60, 4., TA, cG, 0, 0., LA, -W0*16/60, 6)
cM, p = prise(cG, 60, 0., 16, rad(30), 2.); R_('Pignon_minutes', 2., 16, 6., TA, cM, 0, p, AC, W0, 0)
cF, pF = prise(cM, 16, 0., 48, rad(-30), 2.); R_('Pignon_fournee_1', 2., 16, 4., TA, cM, 6, 0., AC, W0, 0); R_('Roue_fournee', 2., 48, 4., TA, cF, 6, pF, BZ, -W0*16/48, 5)
cH, pH = prise(cF, 16, 0., 72, rad(72), .8); R_('Pignon_fournee_2', .8, 16, 3., TA, cF, 12, 0., AC, -W0*16/48); R_('Roue_compteur', .8, 72, 3., TA, cH, 12, pH, LM, W0*16/48*16/72)
cU, pU = prise(cM, 48, 0., 48, rad(104), .8); R_('Roue_renvoi_a', .8, 48, 3., TA, cM, -6, 0., LA, W0); R_('Roue_renvoi_b', .8, 48, 3., TA, cU, -6, pU, CU, -W0)
cV, pV = prise(cU, 16, 0., 64, rad(20), .8); R_('Pignon_renvoi', .8, 16, 3., TA, cU, -11, 0., AC, -W0); R_('Roue_haute', .8, 64, 3., TA, cV, -11, pV, LA, W0*16/64)
# train de la fiche : 12/72 puis 12/60, module 2 mm, roue d'échappement d'un tour en deux minutes
cI, pI = prise(cM, 72, 0., 12, rad(215), .2); R_('Fiche_roue_72', .2, 72, 1., TA, cM, 18, 0., LA, W0, 5); R_('Fiche_pignon_12a', .2, 12, 1.4, TA, cI, 18, pI, AC, -W0*6)
cE, pE = prise(cI, 60, 0., 12, rad(100), .2); R_('Fiche_roue_60', .2, 60, 1., TA, cI, 21, 0., LM, -W0*6, 5); R_('Fiche_pignon_12b', .2, 12, 1.4, TA, cE, 21, pE, AC, W0*30)
# roue d'échappement (30 dents en rochet) et ancre à palettes d'acier
E = TA@Matrix.Translation((cE[0],cE[1],27))
rE = 17.; dents = []
for i in range(30):
    a = TAU*i/30; dents += [(rE*.82*math.cos(a), rE*.82*math.sin(a)), (rE*math.cos(a+TAU/30*.1), rE*math.sin(a+TAU/30*.1)), (rE*.84*math.cos(a+TAU/30*.42), rE*.84*math.sin(a+TAU/30*.42))]
trous = [[(r*math.cos(a), r*math.sin(a)) for r, a in ((13,TAU*k/5+.14),(13,TAU*k/5+.62),(13,TAU*k/5+1.06),(4.6,TAU*k/5+.95),(4.6,TAU*k/5+.3))] for k in range(5)]
ech = plaque('Roue_echappement', [dents]+trous, 1.4, E, LA, .1); rotor(ech, W0*30)
cA = (cE[0], cE[1]+22.)
anc = plaque('Ancre', [[(-2.6,3),(2.6,3),(9,-2),(16.5,-10),(15,-13.5),(12,-7.5),(5,-3),(0,-4),(-5,-3),(-12,-7.5),(-15,-13.5),(-16.5,-10),(-9,-2)]], 1.6, TA@Matrix.Translation((cA[0],cA[1],29)), AC, .2); pa = oscillant(anc, rad(3.), .25)
for s in (-1,1): o = boite('Palette', (cA[0]+s*15, -137.5, cA[1]-11.6), (3.4,2.2,4.4), AP, .3); attacher(o, pa)
for c, z0, z1, r in ((cG,-16,8,4.), (cM,-16,22,3.), (cF,-16,17,3.), (cH,-16,16,2.4), (cU,-18,0,2.4), (cV,-18,-6,2.4), (cI,-16,25,1.6), (cE,-16,32,1.6), (cA,-16,32,1.6)): arbre(TA, c, z0, z1, r)
platine(TA@Matrix.Translation((0,0,-15)), [cG, cM, cV], 1016, 1250)
platine(TA@Matrix.Translation((0,0,-19)), [cF, cI, cA], 1016, 1250, -100, 100)
# la chambre pensante : caisson noir riveté au cœur de la cage, où aboutissent les porte-voix
Q = Lot('Chambre')
Q.boite(-58,58,-58,58,1016,1296,FN)
for T in (Matrix.Rotation(rad(90*a_),4,'Z') for a_ in range(4)):
    Q.boite(-52,52,-59.6,-58,1030,1282,'peinture_noire',T=T); Q.couture(T@V3((-48,-60,1034)), T@V3((48,-60,1034)), 16, 1.6, BZ, T.to_3x3()@(-UY)); Q.couture(T@V3((-48,-60,1278)), T@V3((48,-60,1278)), 16, 1.6, BZ, T.to_3x3()@(-UY))
    Q.boite(-20,20,-61,-59.6,1196,1236,BZ,T=T); Q.boite(-14,14,-61.6,-61,1202,1230,('lueur',.6),T=T)
Q.fin()
# tambour du poids sur l'axe de la grande roue, câble enroulé
Tb = TA@Matrix.Translation((cG[0],cG[1],-9))
tour('Tambour', [(0,-6),(15,-6),(15,-4),(10,-4),(10,4),(15,4),(15,6),(0,6)], Tb, BZ, 24)
for z in (-2.8,-1,.8,2.6): tour('Spire', [(9.5,z-.9),(11.2,z),(9.5,z+.9)], Tb, AC, 24)
barre('Fourchette', TA@V3((cA[0],cA[1],-12)), TA@V3((cA[0]+40,cA[1]-10,-12)), .9, AC)
barre('Fourchette_b', TA@V3((cA[0]+40,cA[1]-10,-12)), (PX,-12,992), .9, AC)
# arbre vertical de renvoi vers la tête et son couple conique
for z, r0, r1 in ((1234, 11, 5.5), (1288, 5.5, 11)):
    tour('Conique', [(0,0),(r0,0),(r1,8),(0,8)], repere((0,-92,z), UZ), BZ, 18, mod=lambda a,k: (np.cos(a*14)*.7)*((k==1)|(k==2)))
barre('Arbre_vertical', (0,-92,1228), (0,-92,1350), 2.6, AP, n=8)
barre('Traverse_conique', (-100,-92,1232), (100,-92,1232), 3, LM, n=8)
for x in (-100,100): barre('Montant_conique', (x,-92,1018), (x,-92,1234), 2.6, LM, n=8)

# ---- 7b. flanc droit : la sonnerie (ne tourne que quand elle sonne)
TS = face((108,0,0), UY, UX)
def statique(nom, m, z, ep, T, c, dz, ph, mat, piv=None):
    if piv:
        with pris(piv): R_(nom, m, z, ep, T, c, dz, ph, mat, 0.)
    else: R_(nom, m, z, ep, T, c, dz, ph, mat, 0.)
c1 = (-38., 1092.); c2, p2 = prise(c1, 96, 0., 32, rad(32), .8); c3, p3 = prise(c2, 48, 0., 16, rad(72), .8); c4, p4 = prise(c3, 32, 0., 16, rad(-12), .8)
S1, S2, S3, S4 = [pivot('sonnerie_%d' % i, TS@V3((c[0],c[1],0)), None, (1,0,0)) for i, c in enumerate((c1,c2,c3,c4), 1)]
statique('Grande_roue_sonnerie', .8, 96, 3., TS, c1, 0, 0., LA, S1)
statique('Pignon_son_2', .8, 32, 4., TS, c2, 0, p2, AC, S2); statique('Roue_son_2', .8, 48, 3., TS, c2, 5, 0., CU, S2)
statique('Pignon_son_3', .8, 16, 4., TS, c3, 5, p3, AC, S3); statique('Roue_son_3', .8, 32, 3., TS, c3, 10, 0., LM, S3)
statique('Pignon_volant', .8, 16, 4., TS, c4, 10, p4, AC, S4)
with pris(S1):                                           # roue à chaperon : les encoches comptent les coups
    pts = []; a = 0.
    for k in range(1, 13):
        da = TAU*k/78
        for t in np.linspace(a, a+da-.05, max(2, int(da*14))): pts.append((30*math.cos(t), 30*math.sin(t)))
        pts += [(30*math.cos(a+da-.045), 30*math.sin(a+da-.045)), (23*math.cos(a+da-.03), 23*math.sin(a+da-.03)), (23*math.cos(a+da-.008), 23*math.sin(a+da-.008))]; a += da
    plaque('Chaperon', [pts, cercle(0,0,2)], 2., TS@Matrix.Translation((c1[0],c1[1],-7)), BZ, .2)
    for k in range(8): a = TAU*k/8; barre('Cheville_levee', TS@V3((c1[0]+36.4*math.cos(a), c1[1]+36.4*math.sin(a), -1)), TS@V3((c1[0]+36.4*math.cos(a), c1[1]+36.4*math.sin(a), 7)), 1.4, AP, n=6)
with pris(S4):                                           # volant à ailettes : il espace les coups de deux secondes
    for k in range(3):
        a = TAU*k/3; R3 = TS@Matrix.Translation((c4[0],c4[1],19))@Matrix.Rotation(a,4,'Z')
        boite('Bras_volant', (15,0,0), (30,2.2,1.6), AC, .3, R3); boite('Ailette', (27,0,0), (13,.8,11), LM, .2, R3)
    tour('Moyeu_volant', [(0,-3),(5,-3),(5,3),(2,4),(0,4)], TS@Matrix.Translation((c4[0],c4[1],19)), BZ, 14)
for c, z0, z1 in ((c1,-12,6), (c2,-12,9), (c3,-12,14), (c4,-12,24)): arbre(TS, c, z0, z1, 2.4)
platine(TS@Matrix.Translation((0,0,-11)), [c1, c2, c3], 1016, 1232, -106, 106)
barre('Levier_detente', TS@V3((-86,1150,-4)), TS@V3((c1[0],c1[1]+36,-4)), 1.6, AC); barre('Axe_detente', TS@V3((-86,1150,-12)), TS@V3((-86,1150,1)), 2.6, BZ)
barre('Tringle_marteau', TS@V3((-86,1150,-4)), (108,-86,1348), 1.4, AC)

# ---- 7c. dos : le grand mobile du remontoir de sonnerie, module 20 mm
TB = face((0,108,0), -UX, UY)
b1 = (26., 1108.); b2, q2 = prise(b1, 48, 0., 16, rad(168), 2.); b3, q3 = prise(b2, 16, q2, 24, rad(115), 2.)
R_('Mobile_grande', 2., 48, 4., TB, b1, 0, 0., LM, 0., 6); R_('Mobile_pignon', 2., 16, 6., TB, b2, 0, q2, AC, 0.); R_('Mobile_compte', 2., 24, 4., TB, b3, 0, q3, BZ, 0., 5)
for c in (b1,b2,b3): arbre(TB, c, -12, 9, 4.)
platine(TB@Matrix.Translation((0,0,-10)), [b1,b2,b3], 1016, 1232, -106, 106)
tour('Tambour_son', [(0,-9),(20,-9),(20,-6),(14,-6),(14,6),(20,6),(20,9),(0,9)], TB@Matrix.Translation((b1[0],b1[1],12)), BZ, 24)
barre('Cliquet', TB@V3((b1[0]+52,b1[1]+38,0)), TB@V3((b1[0]+33,b1[1]+37,0)), 2, AC); barre('Axe_cliquet', TB@V3((b1[0]+52,b1[1]+38,-12)), TB@V3((b1[0]+52,b1[1]+38,3)), 3, BZ)

# ---- 7d. flanc gauche : remontoir 110 V, vis sans fin et renvoi
TG = face((-108,0,0), -UY, -UX)
g1 = (-10., 1100.); g2, r2 = prise(g1, 80, 0., 16, rad(150), .8)
R_('Roue_vis_sans_fin', .8, 80, 4., TG, g1, 0, 0., BZ, 0.); R_('Pignon_remontoir', .8, 16, 5., TG, g2, 0, r2, AC, 0.)
for c in (g1,g2): arbre(TG, c, -12, 8, 2.6)
platine(TG@Matrix.Translation((0,0,-10)), [g1,g2], 1016, 1232, -106, 106)
# vis sans fin tangente sous la roue, moteur à côté
ax_v = TG@V3((g1[0], g1[1]-36.5, 0)); d = (TG.to_3x3()@UX)
barre('Arbre_vis', ax_v-d*30, ax_v+d*44, 2.2, AP, n=8)
tour('Vis_sans_fin', [(3,z) if i % 2 == 0 else (6,z) for i, z in enumerate(np.linspace(-14,14,23))], repere(ax_v, d), AC, 14)
M = Lot('Moteur', repere(ax_v+d*52, d))
M.rev([(0,-10),(15,-10),(17,-8),(17,22),(15,24),(5,24),(5,30),(0,30)], (0,0,0), UZ, VT, 20)
for z in (-6,0,6,12,18): M.rev([(16.4,z-1),(19,z),(16.4,z+1)], (0,0,0), UZ, FN, 20, False)
M.rev([(6,30),(6,34),(0,34)], (0,0,0), UZ, CU, 10); M.fin()
for k in (-10,26):
    p0 = ax_v+d*(52+k); barre('Berceau_moteur', (p0.x, p0.y, 1018), (p0.x, p0.y, p0.z-13), 3, FN, n=8)
for k in (-24,22): p0 = ax_v+d*k; barre('Palier_vis', (p0.x,p0.y,1018), (p0.x,p0.y,p0.z-1), 2.6, BZ, n=8)
tuyau('Fil_moteur', [(-96,110,1066), (-112,100,1080), (-112,78,1090), (-108,62,1070)], 1.6, CU)
lampe((-60,-60,1270), 130., (1.,.66,.3), 9.); lampe((60,60,1270), 90., (1.,.62,.26), 8.)
for x, y in ((-60,-70), (62,70)):
    barre('Tige_lampe', (x,y,1300), (x,y,1276), 1., FN); tour('Abat_jour', [(3,10),(7,7),(17,0),(15.5,0),(6,6),(0,8)], repere((x,y,1272), UZ), VT, 18); tour('Globe', [(0,-7),(5,-4),(6,0),(4,4),(0,5)], repere((x,y,1272), UZ), 'lampe', 10)

# ============================================================ 8. TÊTE : quatre cadrans (Ø 2,4 m)
H = Lot('Tete')
H.boite(-150,150,-150,150,1344,1348,FN)
for sx in (-1,1):
    for sy in (-1,1):
        H.boite(sx*146-9,sx*146+9,sy*146-9,sy*146+9,1340,1622,FO)
        H.rev([(9,1622),(12,1630),(6,1640),(9,1648),(3,1660),(0,1672)], (sx*146,sy*146,0), UZ, LA, 12)
        H.couture((sx*155.2,sy*146,1356),(sx*155.2,sy*146,1608),13,2.4,BZ,V3((sx,0,0)),True)
        H.couture((sx*146,sy*155.2,1356),(sx*146,sy*155.2,1608),13,2.4,BZ,V3((0,sy,0)),True)
H.fin()
FACES = [face((0,-150,1482), UX, -UY), face((150,0,1482), UY, UX), face((0,150,1482), -UX, UY), face((-150,0,1482), -UY, -UX)]
for k, D in enumerate(FACES):
    trou = [cercle(0,0,74,40)] if k == 0 else []
    plaque('Face_tete', [rectangle(276,270,6)]+trou, 3., D@Matrix.Translation((0,0,0)), VT, .3)
    Q = Lot('Orne_face', D)
    for sx in (-1,1):
        for sy in (-1,1):
            Q.prisme([(sx*134,sy*130),(sx*134,sy*70),(sx*70,sy*130)][::(1 if sx*sy < 0 else -1)], 1.2, LM, T=Matrix.Translation((0,0,1.5)))
            Q.boulon((sx*124,sy*120,2.7), UZ, 3.4, AC); Q.boulon((sx*124,sy*84,2.7), UZ, 2.4, FN); Q.boulon((sx*88,sy*120,2.7), UZ, 2.4, FN)
    Q.rivets([(x,y,1.6) for x in np.linspace(-130,130,9) for y in (-131,131)], UZ, 2., BZ, True)
    Q.fin()
    # cadran d'émail
    if k == 0: anneau('Email', 70, 120, 2.4, D@Matrix.Translation((0,0,4)), EM, 40)
    else: tour('Email', [(0,2.4),(120,2.4),(120,5),(0,5.6)], D, EM, 36)
    anneau('Lunette', 119, 129, 7, D@Matrix.Translation((0,0,5)), LA if k != 2 else LM, 40)
    if k == 0: anneau('Jonc', 117, 119.5, 3, D@Matrix.Translation((0,0,7)), FN, 36)
    couronne_vis(D, 124.2, 16, 1.9, 8.4, AC, a0=.19)
    z = 5.3 if k == 0 else 5.1
    Q = Lot('Graduations', D)
    for i in range(0, 60, 1 if k == 0 else 5):
        a = TAU*i/60; R2 = Matrix.Rotation(-a,4,'Z'); g = i % 5 == 0; gg = 1 if k == 0 or i % 15 else 2.2
        Q.boite(-(1.9 if g else .6)*(gg if k else 1), (1.9 if g else .6)*(gg if k else 1), (105 if g else 110) if k == 0 else (84 if gg > 1 else 94), 115, z-.6, z+.1, EN, '-z', T=R2)
    for r in (104.2, 115.6):
        for i in range(36): a0, a1 = TAU*i/36, TAU*(i+1)/36; Q.add(EN, [(r2*math.cos(a), r2*math.sin(a), z) for r2, a in ((r-.6,a0),(r+.6,a0),(r+.6,a1),(r-.6,a1))], [(0,1,2,3)])
    Q.fin()
    for h in (range(1,13) if k == 0 else (3,6,9,12)):
        a = TAU*h/12; texte(str(h), D@Matrix.Translation((90*math.sin(a), 90*math.cos(a), z+.1)), 21 if k == 0 else 20, EN, .25)
    if k == 0: anneau('Jonc_interieur', 68, 74, 6, D@Matrix.Translation((0,0,4)), LA, 48); couronne_vis(D, 71, 12, 1.1, 7.6, FN)
    # éclats d'émail au bas et coulures de rouille sous l'axe
    for x, y, s in ((-38,-107,7), (22,-112,5), (48,-103,3.5)) if k in (0,3) else ((30,-108,6),):
        plaque('Eclat', [[(x-s,y),(x-s*.3,y+s*.7),(x+s*.8,y+s*.2),(x+s*.4,y-s*.5),(x-s*.4,y-s*.4)]], .5, D@Matrix.Translation((0,0,z+.1)), RG, .1)
    if k:
        for x, l in ((-2,44), (4,26)): boite('Coulure', (x,-l/2-8,z+.4), (1.6,l,.3), RG, .05, D)
def aiguille(nom, D, contour, mat, z, contre=True):
    plaque(nom, [contour, cercle(0,0,2)], 1.4, D@Matrix.Translation((0,0,z)), mat, .25)
H_AIG = [(-6,-24),(-12,-30),(0,-38),(12,-30),(6,-24),(5,-6),(8,30),(5,42),(15,52),(7,64),(0,80),(-7,64),(-15,52),(-5,42),(-8,30),(-5,-6)]
M_AIG = [(-8,-34),(-11,-43),(11,-43),(8,-34),(3.6,-8),(5.4,10),(3.6,72),(7,84),(0,114),(-7,84),(-3.6,72),(-5.4,10),(-3.6,-8)]
# face avant : quatre aiguilles coaxiales ; les deux premières sont tournées par le jeu (les trois autres cadrans : aiguille_heure_2..4, aiguille_minute_2..4)
D0 = FACES[0]; C0 = D0@V3((0,0,0))
ph = pivot('aiguille_heure', D0@V3((0,0,15)), None, (0,-1,0), (1,0,0))
pm = pivot('aiguille_minute', D0@V3((0,0,19)), None, (0,-1,0), (1,0,0))
tremb = pivot('tremblement', D0@V3((0,0,19)), pm, (0,-1,0), (1,0,0))
with pris(ph):
    aiguille('Heure', D0, H_AIG, FN, 15)
    anneau('Anneau_heure', 9, 15, 2.4, D0@Matrix.Translation((0,59,15.6)), LA, 24)
    tour('Moyeu_heure', [(0,-2),(9,-2),(9,1.5),(0,2)], D0@Matrix.Translation((0,0,15)), BZ, 20)
with pris(tremb):
    aiguille('Minute', D0, M_AIG, FN, 19)
    tour('Moyeu_minute', [(0,-2),(6,-2),(6,2),(3,4),(0,4.5)], D0@Matrix.Translation((0,0,20)), LA, 20)
    tour('Contrepoids', [(0,-1.5),(9,-1.5),(9,1.5),(0,1.5)], D0@Matrix.Translation((0,-42,19)), LM, 18)
pf = pivot('aiguille_fournee', D0@V3((0,0,11)), None, (0,-1,0), (1,0,0))
with pris(pf):
    G4 = D0@Matrix.Rotation(rad(-128),4,'Z')
    aiguille('Fournee', G4, [(-2.4,-20),(2.4,-20),(1.6,10),(1.2,84),(7,90),(0,104),(-7,90),(-1.2,84),(-1.6,10)], 'peinture_rouge', 11)
pp = pivot('aiguille_pression', D0@V3((0,0,8)), None, (0,-1,0), (1,0,0))
with pris(pp):
    aiguille('Pression', D0@Matrix.Rotation(rad(138),4,'Z'), [(-3,-14),(3,-14),(2,10),(0,88),(-2,10)], 'email_bleu', 8)
for k, D in enumerate(FACES[1:], 2):                  # mêmes conventions que la face avant : 12 h au repos, le jeu les tourne
    nz, nx = D.to_3x3()@UZ, D.to_3x3()@UX
    h_ = pivot('aiguille_heure_%d' % k, D@V3((0,0,11)), None, nz, nx); m_ = pivot('aiguille_minute_%d' % k, D@V3((0,0,14)), None, nz, nx)
    with pris(h_): aiguille('Heure', D, H_AIG, FN, 11); anneau('Anneau_heure', 9, 15, 2.4, D@Matrix.Translation((0,59,11.6)), LA, 20)
    with pris(m_): aiguille('Minute', D, M_AIG, FN, 14); tour('Moyeu_minute', [(0,-2),(7,-2),(7,2),(0,4)], D@Matrix.Translation((0,0,15)), LA, 14)
    barre('Axe_aiguilles', D@V3((0,0,0)), D@V3((0,0,16)), 2.6, AP, n=8)
barre('Axe_aiguilles', D0@V3((0,0,-44)), D0@V3((0,0,24)), 2.6, AP, n=10)
tour('Canon', [(3,0),(4.4,0),(4.4,14),(3,14)], D0, BZ, 14)
# minuterie de la fiche, module 4 mm : 20/60 puis 16/64 (entraxes 160), vue par le cœur ajouré
TM = D0@Matrix.Translation((0,0,-8)); o = (0.,0.)
j, pj = prise(o, 20, 0., 60, rad(150), .4)
R_('Minuterie_pignon_20', .4, 20, 2., TM, o, 0, 0., AC, W0); R_('Minuterie_roue_60', .4, 60, 2., TM, j, 0, pj, LA, -W0/3, 5)
_, ph64 = prise(j, 16, 0., 64, rad(-30), .4)
R_('Minuterie_pignon_16', .4, 16, 2.4, TM, j, 4, 0., AC, -W0/3); R_('Minuterie_roue_64', .4, 64, 2., TM, o, 4, ph64, LM, W0/12, 5)
TM2 = D0@Matrix.Translation((0,0,-22))
R_('Renvoi_central', .8, 64, 2.4, TM2, o, 0, 0., LA, W0, 6)
sats = []
for k, an in enumerate((rad(215), rad(-35), rad(90))):
    c, q = prise(o, 64, 0., 16, an, .8); R_('Pignon_renvoi_cadran_%d' % k, .8, 16, 3.4, TM2, c, 0, q, AC, -W0*4); sats.append(c)
for c in sats+[j]: arbre(D0, c, -36, -5, 2.)
Q = Lot('Croisillon_minuterie', D0@Matrix.Translation((0,0,-32)))
for c in sats+[j]:
    u = V3((c[0],c[1],0)).normalized(); Q.barreau((0,0,0), u*80, 6, 4, LM, UZ); Q.barreau(u*78, u*78+V3((0,0,33)), 5, 4, LM, UY); Q.rev([(5,-2),(5,3),(0,3)], (c[0],c[1],0), UZ, BZ, 10)
Q.fin()
anneau_ = tour('Fond_minuterie', [(0,-49),(96,-49),(96,-47),(0,-47)], D0, 'peinture_noire', 24)
for x in (-92,92): barre('Patte_fond', D0@V3((x,-52,-44)), D0@V3((x*.9,-30,-48)), 2, FN, n=6)
for s in (-1,1):
    b0, d0 = D0@V3((s*56,-52,-43.5)), D0.to_3x3()@V3((-s*.3,0,.6)).normalized(); lampe_ampoule(b0, d0, 3.6, cage=False, puissance=110., portee=10.)
    barre('Douille', b0+d0*2.2, b0+d0*4.6, 2.6, BZ, n=8)
barre('Traverse_lampes', D0@V3((-150,-52,-44)), D0@V3((150,-52,-44)), 2, FN)
for D in FACES[1:]: lampe(D@V3((0,0,42)), 7., (1.,.8,.55), 5.)

# ============================================================ 9. CORNETS (huit, Ø 30) et volets
volets = []
for i in range(8):
    a = TAU*i/8-math.pi/2; d = V3((math.cos(a), math.sin(a), 0)); diag = i % 2
    r0 = 244. if diag else 184.; base_ = d*(r0-26)+V3((0,0,1324)); bout = d*(r0+26)+V3((0,0,1322))
    ch = (i == 5)
    tour('Cornet', [(4,0),(4.5,16),(6,28),(9,40),(15,52),(16.4,53),(15.4,54.6),(8,42),(3.4,20),(3,0)], repere(base_, bout-base_), RG if ch else LA, 14)
    tour('Col_cornet', [(5,-2),(7,0),(7,4),(5,6)], repere(base_+d*14, d), BZ, 10)
    barre('Tube_cornet', d*96+V3((0,0,1324)), base_+d*26, 4.5, CU, n=8)
    barre('Hauban_cornet', d*(150 if not diag else 196)+V3((0,0,1306)), base_+d*30+V3((0,0,-5)), 1.6, FN, n=4)
    u = d.cross(UZ)
    for s in (-.45,.45): barre('Grillage', bout+u*s*14-UZ*math.sqrt(1-s*s)*14, bout+u*s*14+UZ*math.sqrt(1-s*s)*14, .5, FN, n=4)
    hinge = bout+UZ*17+d*1.5
    pv = pivot('volet_%d' % i, hinge, None, UZ.cross(d)); volets.append(pv)
    with pris(pv):
        T = base3(hinge, d, UZ)
        plaque('Volet', [[(1+x, y) for x, y in cercle(16,0,16.4,20)]], 1.2, T, 'peinture_rouge' if i != 2 else CU, .3)
        boite('Patte_volet', (3,0,0), (8,8,2), BZ, .4, T)
    barre('Charniere_volet', hinge-u*7, hinge+u*7, 1.3, AC)
    barre('Support_charniere', hinge+UZ*0, base_+d*40+UZ*9, 1.1, FN)

# ============================================================ 10. TOIT, ARCEAU, CLOCHE (Ø 900), MARTEAU
R4 = Lot('Toit')
R4.boite(-164,164,-164,164,1620,1632,LM)
for axe in range(4):
    T = Matrix.Rotation(rad(90*axe),4,'Z')
    R4.add('zinc' if axe != 2 else CU, [T@V3(p) for p in ((-164,-164,1632),(164,-164,1632),(92,-92,1668),(-92,-92,1668))], [(0,1,2,3)])
    for t in (-.72,-.36,0,.36,.72): R4.barreau(T@V3((t*164,-164,1634)), T@V3((t*92,-92,1670)), 4, 3, FN)
    R4.barreau(T@V3((-164,-164,1634)), T@V3((-92,-92,1670)), 7, 5, LA)
    R4.couture(T@V3((-156,-164.2,1626)), T@V3((156,-164.2,1626)), 20, 2, BZ, T.to_3x3()@(-UY))
R4.boite(-92,92,-92,92,1666,1672,FO)
R4.fin()
A4 = Lot('Arceau')
for sx in (-1,1):
    A4.boite(sx*76-6,sx*76+6,-9,9,1668,1740,FN)
    A4.boite(sx*76-13,sx*76+13,-16,16,1670,1678,FO)
    A4.tube([(sx*76,0,1736),(sx*68,0,1762),(sx*48,0,1782),(sx*22,0,1793),(0,0,1795)], 4.6, FN, 8)
    A4.barreau((sx*76,0,1726),(sx*40,0,1750),7,7,FN); A4.barreau((sx*76,30,1670),(sx*76,0,1724),6,6,FN); A4.barreau((sx*76,-30,1670),(sx*76,0,1724),6,6,FN)
    A4.tube([(sx*(48+9*math.cos(t)), 0, 1766+9*math.sin(t)) for t in np.linspace(0, TAU*.85, 14)], 1.6, LA, 6)
    for z in (1688,1710,1732): A4.boulon((sx*76,-9,z), -UY, 2.6, AC)
A4.boite(-70,70,-6,6,1742,1752,FO); A4.rev([(5,1795),(3,1798),(5,1800),(0,1800)], (0,0,0), UZ, LA, 8)
A4.fin()
cl = pivot('cloche', (0,0,1744), None)
with pris(cl):
    tour('Cloche', [(45,1668),(46,1671),(43,1676),(36,1686),(31,1700),(29,1716),(26,1727),(18,1734),(6,1737),(0,1737),(0,1732),(16,1729),(24,1721),(27,1700),(34,1682),(40,1670),(45,1668)], repere((0,0,0),UZ), BZ, 32)
    for z, r in ((1678,41.4),(1681.5,39.2),(1722,27.8)): tour('Filet', [(r-1.2,z-1),(r+.9,z),(r-1.6,z+1)], repere((0,0,0),UZ), LA, 32)
    for a in (0, math.pi):                                                     # deux taches jaunes aux points de frappe
        tour('Tache', [(0,0),(5,0),(4,.7),(0,.9)], repere((41.6*math.cos(a), 41.6*math.sin(a), 1678), (math.cos(a), 0, .55)), LA, 10)
    boite('Mouton', (0,0,1741), (46,16,10), FN, 1.)
    for x in (-10,10): boite('Anse', (x,0,1736), (5,8,9), BZ, .8)
    for x in (-27,27): barre('Tourillon_cloche', (x-4,0,1746), (x+4,0,1746), 3.6, AP)
    barre('Battant', (0,0,1734), (0,0,1678), 1.6, FN); tour('Poire', [(0,-6),(4.5,-3),(5.5,0),(3,4),(0,5)], repere((0,0,1678),UZ), FN, 10)
# marteau, levé au repos
pmt = pivot('marteau', (94,0,1682), None)
with pris(pmt):
    tete = V3((104,0,1738))
    barre('Manche', (94,0,1682), tete, 2.8, AC, n=8)
    barre('Tete_marteau', tete+V3((-13,0,2.4)), tete+V3((9,0,-1.6)), 8, AC, n=12)
    tour('Frappe', [(8,0),(6,3.4),(0,4.4)], repere(tete+V3((-12.4,0,2.3)), (-1,0,.18)), AP, 12)
    barre('Queue_marteau', (94,0,1682), (120,0,1670), 2.8, AC, n=8); tour('Contrepoids_marteau', [(0,-6),(9,-4),(9,4),(0,6)], repere((120,0,1670), UY), FO, 12)
tourillon((94,0,1682), UY, 6.4, 18, LA)
for y in (-9,9): barre('Palier_marteau', (94,y,1682), (86,y,1642), 3, FN, n=6)
barre('Appui_marteau', (94,-9,1672), (80,-9,1676), 2.6, FN, n=6)
tige = pivot('tringle', (108,-57,1486), None)
with pris(tige): barre('Tige_marteau', (108,-86,1340), (108,-28,1632), 2.2, AC); barre('Tige_marteau_b', (108,-28,1632), (106,0,1670), 2.2, AC)
with pris(pmt): barre('Renvoi_tige', (106,0,1670), (112,0,1673), 2., AC)
barre('Guide_tige', (146,-146,1500), (108,-57,1486), 1.2, FN)

# potence de levage du Régleur : de quoi descendre une aiguille ou un globe (flanc gauche)
Q = Lot('Potence')
Q.boite(-154,-146,-12,12,1356,1600,FO); Q.barreau((-150,0,1590),(-252,0,1590),9,9,FN); Q.barreau((-150,0,1470),(-232,0,1584),6,6,FN)
Q.barreau((-150,0,1530),(-196,0,1590),4,4,FN); Q.rev([(0,-4),(9,-4),(9,-2),(5,-1),(5,1),(9,2),(9,4),(0,4)], (-246,0,1579), UY, BZ, 14)
for y in (-3,3): Q.boite(-249,-243,y-.6,y+.6,1578,1590,FN)
Q.tube([(-150,3,1420),(-160,3,1580),(-232,3,1586),(-246,0,1588),(-255,0,1580),(-255,0,1270)], 1., AC, 5)
Q.rev([(0,1250),(5,1252),(6,1266),(3,1272),(0,1272)], (-255,0,0), UZ, FO, 10)
Q.tube([(-255+9*math.cos(t),0,1242+9*math.sin(t)) for t in np.linspace(math.pi*.5,math.pi*2.1,12)], 1.8, AC, 6)
Q.rev([(0,-5),(11,-5),(11,5),(0,5)], (-155,3,1420), UY, BZ, 14); Q.cyl((-155,8,1420),(-155,14,1420),1.4,AC,6); Q.cyl((-155,14,1420),(-155,14,1408),1.4,AC,6)
Q.fin()

# ============================================================ 11. AUTOMATES de la galerie
def fig(x, y, z, kind, ang):
    """petit automate de métier : jambes, caisse, tête, attribut"""
    T = Matrix.Translation((x,y,z))@Matrix.Rotation(ang,4,'Z')@Matrix.Scale(1.55,4); Q = Lot('Automate_%d' % kind, T)
    m = (LA, CU, LM, BZ)[kind]
    for s in (-1,1): Q.cyl((s*4,0,0),(s*4,0,12),1.6,FN,6); Q.boite(s*4-2.6,s*4+2.6,-5,3,0,2.5,AC)
    Q.rev([(0,11),(8,12),(9.5,16),(9,27),(6,31),(0,32)], (0,0,0), UZ, m, 12)
    for zz in (16,27): Q.rev([(9.4,zz-1),(10.3,zz),(9.4,zz+1)], (0,0,0), UZ, FN, 12, False)
    if kind == 0:     # porteur : hotte de caisses
        Q.boite(-9,9,6,18,18,40,RG); Q.boite(-7,7,7,16,40,48,FO); Q.boite(-5,5,-6,6,32,39,m); Q.cyl((-2.4,-6,36),(-2.4,-8,36),2,EM,8); Q.cyl((2.4,-6,36),(2.4,-8,36),2,EM,8)
    elif kind == 1:   # chauffeur : pelle
        Q.rev([(0,31),(6,32),(6,39),(0,42)], (0,0,0), UZ, VT, 10); Q.cyl((-12,-4,20),(14,-12,6),1.1,AC,6); Q.boite(10,19,-16,-9,2,5,FN); Q.cyl((0,-4.5,35),(0,-8,35),2.6,'lueur',8)
    elif kind == 2:   # crieur : cornet
        Q.cyl((0,0,32),(0,0,40),2,FN,6); Q.rev([(2,0),(3,8),(8,14),(7,15)], (0,-1,44), -UY, LA, 12, False); Q.rev([(0,38),(5,39),(5,48),(0,50)], (0,3,0), UZ, m, 10)
    else:             # porte-clé : grande clé de remontage
        Q.boite(-6,6,-6,6,32,42,m); Q.cyl((13,-5,6),(13,-5,46),1.4,AC,6); Q.tube([(13+5*math.cos(t),-5,51+5*math.sin(t)) for t in np.linspace(0,TAU,13)], 1.3, AC, 6); Q.boite(13,18,-6,-4,7,12,AC)
    for s in (-1,1): Q.tube([(s*9,0,27),(s*13,-3,21),(s*11,-8,17)], 1.5, AC, 6)
    return Q.fin()
RX, RY = -86, -218
ronde = pivot('ronde', (RX,RY,1008), None)
tour('Socle_ronde', [(0,1002),(44,1002),(44,1006),(20,1008),(0,1008)], repere((RX,RY,0),UZ), FO, 24)
with pris(ronde):
    tour('Plateau_ronde', [(0,1007),(57,1007),(60,1010),(57,1013),(0,1013)], repere((RX,RY,0),UZ), BZ, 32)
    for k in range(4):
        a = TAU*k/4+.3; fig(RX+37*math.cos(a), RY+37*math.sin(a), 1013, k, a+math.pi/2)
    tour('Pivot_ronde', [(6,1013),(4,1070),(9,1080),(0,1092)], repere((RX,RY,0),UZ), LA, 12)
    couronne_vis(repere((RX,RY,1013),UZ), 55, 12, 1.2, 0, AC)
# le Régleur d'acier qui frappe les quarts sur sa petite cloche
MR = Matrix.Translation((66,-222,1002))@Matrix.Scale(1.55,4)@Matrix.Translation((-86,152,-1002))
reg = pivot('regleur', MR@V3((86,-152,1036)), None)
Q = Lot('Regleur', MR)
Q.rev([(0,1002),(20,1002),(18,1008),(0,1008)], (86,-152,0), UZ, FO, 14)
for s in (-1,1): Q.cyl((86+s*7,-152,1006),(86+s*6,-152,1032),2.6,AC,8); Q.boite(86+s*7-4,86+s*7+4,-162,-148,1006,1010,FN)
Q.boite(74,98,-160,-144,1030,1037,BZ)
Q.fin()
with pris(reg):
    Q = Lot('Regleur_tronc', MR)
    Q.rev([(0,1036),(13,1039),(15,1052),(14,1066),(9,1074),(0,1076)], (86,-152,0), UZ, VT, 16)
    for z in (1044,1064): Q.rev([(14.6,z-1.4),(16,z),(14.6,z+1.4)], (86,-152,0), UZ, LA, 16, False)
    Q.cyl((86,-167,1055),(86,-164,1055),7,EM,14); Q.boite(85.4,86.6,-167.6,-167,1055,1061,EN)
    Q.cyl((86,-152,1074),(86,-152,1080),3,FN,8); Q.boite(78,94,-161,-145,1079,1092,LA); Q.cyl((82,-161,1086),(82,-164,1086),3,'lueur',10); Q.cyl((90,-161,1086),(90,-164,1086),3.6,AC,10); Q.rev([(9,1092),(5,1096),(0,1098)], (86,-152,0), UZ, BZ, 10)
    Q.fin()
bras = pivot('regleur_bras', MR@V3((101,-152,1066)), reg, (1,0,0))
with pris(bras):
    Q = Lot('Regleur_bras', MR)
    Q.tube([(101,-152,1066),(108,-156,1054),(112,-166,1052)], 2.4, AC, 8); Q.cyl((112,-166,1052),(122,-168,1064),1.3,FN,6); Q.rev([(0,-5),(4,-3),(4,3),(0,5)], (123,-168,1066), UX, BZ, 10); Q.rev([(4,-4),(4,4)], (100,-152,1066), UX, LA, 10)
    Q.fin()
barre('Epaule_regleur', MR@V3((92,-152,1066)), MR@V3((101,-152,1066)), 4.6, AC)
Q = Lot('Petite_cloche', MR)
Q.cyl((134,-168,1002),(134,-168,1092),2.4,FN,8); Q.cyl((134,-168,1092),(123,-168,1094),1.8,FN,6); Q.cyl((123,-168,1094),(123,-168,1086),1.2,FN,6)
Q.rev([(13,1062),(12,1066),(9,1072),(8,1080),(5,1085),(0,1087)], (123,-168,0), UZ, BZ, 18)
Q.boulon((134,-171,1006), UZ, 3, AC); Q.fin()

# ============================================================ 12. HABILLAGE : plaques, manomètres, greffes, matricules, usure
plaque_id((0,-112,398), -UY, [('HORL-V-0041',7), ('Propriété de la Fonderie',4.6)], 86, 22, BZ)
panneau('horloge_vieille', (0,-116,98), (0,-1,0), 44)
panneau('prop_horl', (-84,-111.4,262), (0,-1,0), 28)
panneau('cote_horloge', (109,0,470), (1,0,0), 26)
panneau('graf_vieille', (-86,-111,156), (0,-1,0), 30)
Q = Lot('Plaques_fonte', FAV)
for x, z, l, h, m in ((-84,262,34,22,FN), (-86,156,36,22,FO), (40,388,30,12,FN)):
    Q.boite(x-l/2,x+l/2,-1.6,1,z-h/2,z+h/2,m); Q.rivets([(x+a*(l/2-2.4),-1.9,z+b*(h/2-2.4)) for a in (-1,1) for b in (-1,1)], -UY, 1.6, BZ)
Q.boite(-32,32,-5,1,87,109,FN); Q.fin()
# manomètres de la conduite du quartier, sur la face du fût
for x, v, r in ((30,6.5,17), (68,3.1,11)):
    cadran(repere((x,-101,720 if r > 12 else 690), -UY), r, 10, 8, v, 40, (.03,.8) if r > 12 else None)
    tuyau('Prise_mano', coudes([(x,-101,(720 if r > 12 else 690)-r), (x,-101,610), (34,-101,610)], 5), 1.6, CU, False)
    barre('Embase_mano', (x,-93,720 if r > 12 else 690), (x,-103,720 if r > 12 else 690), r*1.09, BZ, n=10)
tuyau('Ligne_mano', coudes([(34,-101,612), (34,-101,478), (100,-101,470), (100,-70,450), (100,110,450), (34,116,460)], 6), 1.8, CU, False)
robinet((34,-101,545), UZ, -UY, 1.8)
# trappe du Régleur au flanc droit : serrure carrée, charnières
Q = Lot('Trappe', pan((110,0,0),(1,0,0)))
Q.boite(-38,38,-3,1,120,330,FO); Q.boite(-30,30,-4.5,-3,132,318,VT)
for z in (150,295): Q.boite(-46,-28,-6,-3,z-5,z+5,FN); Q.cyl((-42,-6,z-12),(-42,-6,z+12),3,AC,8)
Q.boite(18,30,-8,-4,218,240,BZ); Q.boite(22,26,-8.6,-8,224,232,TR)
Q.couture((-34,-3.2,126),(-34,-3.2,324),26,2,BZ); Q.couture((34,-3.2,126),(34,-3.2,324),26,2,BZ)
for z in range(150,200,9): Q.boite(-20,20,-5,-4.4,z,z+3,TR)
Q.fin()
texte('7 j.', repere((114.6,0,268), UX, math.pi/2), 13, 'email_blanc', .15)
# tôles rapportées, boulons dépareillés
for c, dims, m in (((-30,110.9,210), (64,2.4,78), RG), ((-95.9,30,700), (2.4,52,66), 'zinc'), ((-20,95.9,800), (44,2.4,90), CU)):
    boite('Rapiece', c, dims, m, .3)
    ax = dims.index(2.4); n = V3((0,0,0)); n[ax] = 1. if c[ax] > 0 else -1.
    for i in (-1,1):
        for j_ in (-1,1):
            p = V3(c); p[1-ax] += i*(dims[1-ax]/2-5); p.z += j_*(dims[2]/2-5); vis(p+n*1.6, n, 2.6, AC if i*j_ > 0 else BZ, 'carree' if i > 0 else 'fendue')
# caniveau, brasero de gel au pied du fût (réparation de fortune)
Q = Lot('Trottoir')
Q.boite(-150,150,-190,-150,0,8,'pave','-z'); Q.rivets([(x,-170,8) for x in range(-130,131,52)], UZ, 2.4, FN)
Q.rev([(14,30),(20,60),(21,66),(18,66),(13,34),(0,34)], (146,-118,0), UZ, RG, 12)
for k in range(3): a = TAU*k/3; Q.cyl((146+22*math.cos(a),-118+22*math.sin(a),30),(146+13*math.cos(a),-118+13*math.sin(a),40),2,FN,6)
Q.rev([(0,54),(14,56),(10,62),(0,63)], (146,-118,0), UZ, 'braise', 10); Q.fin()

# ============================================================ 13. vapeurs, ancres
vapeur((-108,100,1150), (0,0,1), .3, .4, .4, 'chaleur')
vapeur((146,-118,68), (0,0,1), .4, .2, .5, 'fumee')
vapeur((-70,-164,1310), (0,0,-1), .2, .05, .2, 'goutte', .3)
lampe((146,-118,70), 18., (1.,.45,.12), 3.)
ancre('regard', (0,-170,1482), (0,-1,0))
ancre('interaction', (0,-156,60), (0,-1,0), action='lire_plaque')
ancre('interaction', (120,0,225), (1,0,0), action='regler_balancier')
ancre('poste', (175,0,30), (-1,0,0), metier='regleur')
for i, x in enumerate((-60,0,60)): ancre('file', (x,-240,0), (0,1,0), rang=i)
ancre('prise_courant', (-60,120,80), (0,1,0))
ancre('accroche', (184,-184,996), (0,-1,0), sorte='lanterne')

# ============================================================ 14. CYCLES
def doux(t): t = max(0., min(1., t)); return t*t*(3-2*t)
def repos(t):
    tourner(tremb, z=.5*onde(t,9)*max(0,onde(t,1)))
    for i, v in enumerate(volets): tourner(v, z=7*max(0, onde(t,1,i*.13))**3)
    tourner(reg, z=9*onde(t,1)); tourner(bras, x=-4*onde(t,2,.1))
    tourner(pmt, y=1.2*max(0,onde(t,4))**8); tourner(pf, z=.3*onde(t,2))
cycle('repos', 6, repos)
def coup(u):
    """angle du marteau sur une période de 2 s : armé lentement, lâché, rebond"""
    if u < .55: return 10*doux(u/.55)
    if u < .68: return 10-92*((u-.55)/.13)**2
    if u < .80: return -82+58*doux((u-.68)/.12)
    return -24+24*doux((u-.80)/.2)
def travail(t):
    u = (t*4) % 1.
    tourner(pmt, y=coup(u))
    d = max(0., u-.68); tourner(cl, y=(2.6*math.sin(d*28)*math.exp(-d*7)) if .68 <= u else 0.)
    a_ = coup(u); placer(tige, dz=12-12*math.sin(rad(a_))-12*math.cos(rad(a_)))
    tourner(W1, z=360*t); tourner(W2, z=-1440*t); tourner(W3, z=4320*t)
    tourner(S1, z=360*t); tourner(S2, z=-1080*t); tourner(S3, z=3240*t); tourner(S4, z=-6480*t)
    tourner(ronde, z=360*t)
    q = (t*8) % 1.; tourner(bras, x=-26*doux(q/.7) if q < .7 else -26+38*doux((q-.7)/.12) if q < .82 else 12-12*doux((q-.82)/.18))
    tourner(reg, z=14*onde(t,2)); tourner(tremb, z=.7*onde(t,16)*max(0, 1-u*3))
    for i, v in enumerate(volets): tourner(v, z=14*max(0, onde(t,4,-.17))*(1 if i % 2 else .6))
cycle('travail', 8, travail)
def peur(t):
    for i, v in enumerate(volets): tourner(v, z=92*doux(t*9-i))
    tourner(pmt, y=32*doux(t*3)); a_ = 32*doux(t*3); placer(tige, dz=12-12*math.sin(rad(a_))-12*math.cos(rad(a_))); tourner(reg, x=-14*doux(t*4)); tourner(tremb, z=1.4*onde(t,14)*doux(t*4)*(1-t))
cycle('peur', 5, peur, boucle=False)

exporter(dict(titre='La Grande Aiguilleuse', resume='Horloge publique vivante du carreau : elle tient l\'heure, sonne la relève, et ment de sept minutes.', fiche='docs/bestiaire/fixes/horloges-publiques.md', matricule='HORL-V-0041'), taille=(0, 0, 1800), tolerer=('Graduation',))
