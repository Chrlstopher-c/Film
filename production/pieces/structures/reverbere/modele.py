# Réverbère à filament de rue (ENE-ELEC-ECL-04), H 520. Trente exemplaires au sol, autres sur le premier plancher.
# Chemin du courant : départ enterré -> fût creux -> coffre à fusibles -> compteur d'heures de feu -> tube de fer -> pipe de porcelaine -> isolateur -> boucle de goutte -> coiffe -> douille.
# Repère : axe du fût en (0,0) ; la rue est vers -Y ; coffre à +X, borne de pied à -X ; la lanterne pend en y = -82.
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
import meca, anim
demarrer('reverbere', 'objet')
cos, sin, pi = math.cos, math.sin, math.pi

def u(o, suie=.35, huile=0., lisse=None):                # réglages d'usure d'une pièce
    o['suie'] = suie; o['huile'] = huile
    if lisse: o['lisse'] = float(lisse)
    return o
def bloc(nom, c, d, mat, Mx=None, p=(1, 1)):             # pavé à douze triangles ; p = rétrécissement du dessus en x et y
    V = [(x*d[0]/2*(p[0] if z > 0 else 1), y*d[1]/2*(p[1] if z > 0 else 1), z*d[2]/2) for x in (-1,1) for y in (-1,1) for z in (-1,1)]
    o = maillage(nom, V, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)], mat, lisse=30); T = Matrix.Translation(V3(c)); o.matrix_world = Mx@T if Mx is not None else T; return o
def v(p, n, r=.6, mat='acier', tete='carree'):           # vis comptée : carrée 12 triangles, fendue 18
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    if tete == 'carree': return u(tour('Vis', [(r*1.3,-r*.4), (r*1.3,r*.8), (0,r*1.05)], F, mat, 4), .3, lisse=30)
    tour('Vis', [(r*1.25,-r*.4), (r*1.1,r*.65), (0,r*.75)], F, mat, 6)
    maillage('Fente', [(-r,-r*.17,r*.72), (r,-r*.17,r*.72), (r,r*.17,r*.72), (-r,r*.17,r*.72)], [(0,1,2,3)], 'trou').matrix_world = Matrix.Translation(V3(n).normalized()*r*.06)@F
def cercle3(nom, c, axe, R0, r, mat, n=14, m=4, a0=0., a1=2*pi):
    F = repere(c, axe); return tuyau(nom, [F@V3((R0*cos(a), R0*sin(a), 0)) for a in np.linspace(a0, a1, n+1)], r, mat, lisse=False, n=m, bouts=a1-a0 < 6.2)
def bande(nom, z, R0, h, ep, mat, n=14): return tour(nom, [(R0-.4, z-h/2), (R0+ep, z-h/2), (R0+ep, z+h/2), (R0-.4, z+h/2)], Matrix(), mat, n)
def peau(nom, R0, az, larg, z0, z1, mat, graine, k=9, dent=2.2):   # plaque de surface à bords déchirés, collée au fût. R0(z) : rayon
    g = np.random.default_rng(graine); V = []; F = []
    for i in range(k+1):
        a = az+larg*(i/k-.5); b = 0 if larg > 6.2 else abs(2*i/k-1)**3*(z1-z0)*.42; g0, g1 = g.uniform(0, dent, 2) if not (larg > 6.2 and i == k) else e0
        if i == 0: e0 = (g0, g1)
        for z in (z0+b+g0, z1-b-g1): V.append((R0(z)*cos(a), R0(z)*sin(a), z))
        if i: F.append((2*i-2, 2*i, 2*i+1, 2*i-1))
    return maillage(nom, V, F, mat)
def usure(nom, R0, az, larg, zc, h, mat, k=6, axe=lambda z: (0,0), pente=0.):   # poli de frottement : contour ovale, un peu couché
    V = []; F = []
    for i in range(k+1):
        t = 2*i/k-1; a = az+larg*t/2; q = h/2*math.sqrt(max(0, 1-t*t))*(1+.18*sin(i*2.3))+.15
        for z in (zc+pente*t-q, zc+pente*t+q): c = axe(z); V.append((c[0]+R0(z)*cos(a), c[1]+R0(z)*sin(a), z))
        if i: F.append((2*i-2, 2*i, 2*i+1, 2*i-1))
    return maillage(nom, V, F, mat)
ID = Matrix(); OCT = Matrix.Rotation(pi/8, 4, 'Z'); AV = lambda x, y, z: base3((x, y, z), UX, -UY)

# ================= 1. PIED : semelle, coffre octogonal, regard, borne
u(boite('Semelle', (0,0,1.7), (38,38,3.4), 'fonte', .9), .5)
for x, y in ((15.8,15.8), (15.8,-15.8), (-15.8,15.8)): v((x,y,3.8), UZ, 1.25, 'acier')
u(tour('Pied', [(18.4,2.6), (18.4,7.5), (16.6,10.5), (16.6,12.5), (16,13.2), (16,46), (16.6,46.8), (18.2,50), (18.2,54), (14.5,58), (12.8,63), (11,64)], OCT, 'peinture_verte', 8), .45, lisse=30)
for k in range(4):                                       # goussets de fonte sur les diagonales : ils reprennent le moment de la crosse
    a = pi/4+k*pi/2
    if k == 2: continue                                  # la borne de pied tient lieu de quatrième gousset
    maillage('Gousset', [(14,-.9,46), (14,.9,46), (20.6,.7,3), (20.6,-.7,3), (20.6,-.7,7), (20.6,.7,7), (16.6,.7,24), (16.6,-.7,24)], [(3,2,5,4), (4,5,6,7), (7,6,1,0), (0,3,4,7), (1,6,5,2)], 'peinture_verte', lisse=30).matrix_world = Matrix.Rotation(a, 4, 'Z')
# regard du pied : la boîte de jonction est derrière ; charnières à gauche, carré de laiton à droite
Y0 = -14.78
u(plaque('Regard', [[(-4.9,-14), (4.9,-14), (4.9,11), (3.2,14), (-3.2,14), (-4.9,11)]], .9, AV(0, Y0-.3, 29), 'fonte', .3), .5, lisse=30)
bloc('Regard_pli', (0,Y0-.85,20), (6.4,.5,1.2), 'fonte')
for z in (20.5, 37.5): tuyau('Charniere', [(-5.0,Y0-.6,z-1.8), (-5.0,Y0-.6,z+1.8)], .7, 'fer_noir', lisse=False, n=6)
tour('Entree_carre', [(1.7,-.2), (1.7,.35), (1.2,.6), (0,.6)], repere((3.1,Y0-.7,29.5), -UY), 'laiton', 9); bloc('Carre', (3.1,Y0-1.55,29.5), (.95,1.0,.95), 'laiton')
texte('DYN. 4', AV(-.2, Y0-.72, 38.6), 2.9, 'laiton', .4)
# borne de pied : les roues montent dessus avant d'atteindre la fonte. Le métal est à nu là où elles frottent
B0, B1 = V3((-18.6,-18.6,0)), V3((-11.8,-11.8,43)); BR = repere(B0, UZ); d_ = B1-B0
o = u(tour('Borne', [(8.2,0), (8.0,3), (6.0,5.5), (5.4,12), (4.4,25), (4.7,27), (4.2,30), (0,32.5)], ID, 'fonte', 10), .4)
for q in o.data.vertices: q.co.x += B0.x+d_.x*q.co.z/43; q.co.y += B0.y+d_.y*q.co.z/43     # la borne penche vers le pied
u(usure('Frottement', lambda z: 5.92-(z-5.5)*.083, -2.2, 1.5, 15, 15, 'acier', 6, lambda z: (B0.x+d_.x*z/43, B0.y+d_.y*z/43), 1.6), .85)
# choc de convoi : pied fendu à droite, éclissé d'une tôle à six rivets
E1 = base3((14.83,0,30), UY, UX)
u(plaque('Eclisse', [[(-5,-9), (3.6,-10), (5.2,-4), (5,8.6), (-4.4,9)]], .7, E1, 'tole_rouillee', .1), .5, lisse=30)
for x, y in ((-3.6,-7.4), (2.8,-8), (-3.7,0), (3.7,1), (-3.2,7.2), (3.6,7)): tour('Rivet', [(.85,-.1), (.65,.45), (0,.62)], E1@Matrix.Translation((x,y,.35)), 'fer_noir', 5)
maillage('Fente_choc', [(14.9,-.5,13.6), (14.82,.5,13.4), (14.86,1.2,17), (14.86,.7,21), (14.86,.2,21), (14.86,.3,17)], [(0,1,2,5), (5,2,3,4)], 'trou')
# cendre tassée par le vent contre la semelle, côté façade
maillage('Cendre', [(-20,17,0), (-9,26,0), (6,29,0), (18,24,0), (22,14,0), (-18.8,17.5,2.0), (-4,19.2,3.6), (12,19.2,2.8), (19.2,13,1.4), (0,17,3.7)], [(0,1,6,5), (1,2,6), (2,7,6), (2,3,7), (3,4,8,7), (5,6,9), (6,7,9), (7,8,9)], 'cendre')

# ================= 2. FUT : tambour cannelé, tige peinte, tige nue au-dessus de la portée du peintre
def canneles(n, prof): 
    m = np.array([0,-1,-1])*prof
    return lambda a, k: np.where((k > 0) & (k < n-1), m[np.round(a/(2*pi/36)).astype(int) % 3], 0)
u(tour('Tambour', [(10.9,63.5), (10.7,67), (9.7,112), (9.7,115.5)], ID, 'peinture_verte', 36, canneles(4, .95)), .5)
u(tour('Tore', [(9.4,115), (11.2,116), (11.8,118), (11.2,120), (9.0,121.5), (7.4,124)], ID, 'peinture_verte', 12), .4)
RB = lambda z: 7.4-(z-124)*.0115
u(tour('Tige_basse', [(7.4,123.6), (RB(176),176), (RB(230),230)], ID, 'peinture_verte', 18), .35)
u(tour('Bague_mediane', [(6.0,226.5), (8.6,228.5), (9.1,231), (8.6,233.5), (5.7,237)], ID, 'fonte', 14), .5)
RH = lambda z: 5.9-(z-236)*.0095
u(tour('Tige_haute', [(5.9,236), (5.9,239), (5.05,326), (5.05,329)], ID, 'fonte', 36, canneles(4, .6)), .5)
u(tour('Chapiteau', [(5,328), (6.8,330.5), (5.4,334), (6.0,343), (9.6,349), (9.6,352.5), (4.4,356)], ID, 'fonte', 14), .55)
RT = lambda z: 4.4-(z-357)*.0052
u(tour('Fleche', [(4.4,356), (RT(500),500)], ID, 'fonte', 10), .55)
u(tour('Chapeau_perchoir', [(3.6,495.5), (6.4,499.5), (6.6,503.6), (5.4,504.9), (0,505.2)], ID, 'fonte', 12), .7)
# bande crème : un colosse ne voit pas un fût noir dans le brouillard ; repeinte deux fois, écaillée
peau('Bande_creme', lambda z: RB(z)+.07, 0, 2*pi, 210, 226.8, 'peinture_creme', 4, 18, 2.4)
peau('Ecaille', lambda z: RB(z)+.13, -1.9, .75, 213, 222, 'fonte', 9, 4, 3); peau('Ecaille', lambda z: RB(z)+.13, .9, .5, 217, 224, 'fonte', 3, 3, 2)
# dos poli par ceux qui s'y adossent en attendant le tramway ; sous-couche visible autour
peau('Usure_fonte', lambda z: RB(z)+.06, 2.2, 1.9, 126, 172, 'fonte', 7, 8, 2); usure('Usure_poli', lambda z: RB(z)+.12, 2.15, 1.2, 148, 27, 'acier', 6, pente=2.)
# douilles d'échelons amovibles : le lampiste apporte les siens, pour que personne d'autre ne monte au cuivre
for az, z, R0 in ((pi, 92, 9.7), (pi*.62, 178, 6.8)):
    n = V3((cos(az), sin(az), 0)); tour('Douille_echelon', [(2.1,-.8), (2.1,1.4), (1.7,1.8), (0,1.8)], repere(n*R0+UZ*z, n), 'laiton', 7); tour('Alesage', [(1.2,1.85), (0,1.85)], repere(n*R0+UZ*z, n), 'trou', 6)

# ================= 3. ECHELONS, barre du lampiste
for i, z in enumerate(np.arange(247, 325, 26).tolist()+[372, 398, 424, 450]):
    s = 1 if i % 2 else -1; r0 = (RH(z) if z < 330 else RT(z))-.6; P = [(s*r0,0,z), (s*(r0+14.2),0,z), (s*(r0+15.8),0,z+1.2), (s*(r0+16),0,z+3.8)]
    if i == 2:                                           # cassé net : il reste le moignon, un tube de cuivre ligaturé fait l'échelon
        tuyau('Moignon', [P[0], (s*(r0+4.6),.3,z-.3)], 1.05, 'fer_noir', lisse=False, n=6); tuyau('Echelon_greffe', [(s*(r0+.4),1.9,z+.2), (s*(r0+9),1.7,z), (s*(r0+15),1.2,z-2.2)], .95, 'cuivre', lisse=False, n=6)
        for q in (1.8, 3.6): cercle3('Ligature', (s*(r0+q),.95,z), UX, 1.95, .28, 'acier', 6, 3)
        bande('Bride_greffe', z, RH(z), 2.2, .5, 'tole_rouillee', 12); continue
    u(tuyau('Echelon', P, 1.1, 'fer_noir', lisse=False, n=5), .3); tour('Bossage', [(2.7,-.6), (2.4,1.2), (1,1.9)], repere((s*r0,0,z), (s,0,0)), 'fonte', 6)
    if i in (0, 1, 3): tuyau('Echelon_poli', [(s*(r0+5),0,z+.12), (s*(r0+12.5),0,z+.12)], 1.11, 'acier_poli', lisse=False, n=5, bouts=False)
ZB = 361.5                                               # on y cale l'échelle, on y passe la sangle ; le bout droit a plié sous un palan
u(tuyau('Barre_lampiste', [(-47,0,ZB), (-20,0,ZB), (20,0,ZB), (31,-.6,ZB-1.2), (41,-1.6,ZB-4.6)], 1.25, 'fer_noir', lisse=False, n=7), .35)
for p, q in (((-47,0,ZB), (-1,0,0)), ((41,-1.6,ZB-4.6), (1,-.1,-.33))): tour('Pomme', [(1.2,-.6), (2.4,.6), (2.5,1.9), (1.4,3.1), (0,3.3)], repere(p, q), 'laiton_mat', 8)
u(tour('Noix_barre', [(4.2,ZB-4), (6.4,ZB-3), (6.4,ZB+3), (4.2,ZB+4)], ID, 'fonte', 8), .5); v((0,-6.2,ZB), -UY, .9)
for s in (-1, 1): maillage('Console_barre', [(s*8.4,-.7,350.5), (s*8.4,.7,350.5), (s*22,.6,ZB-.9), (s*22,-.6,ZB-.9), (s*18.5,-.6,ZB-.6), (s*18.5,.6,ZB-.6), (s*6.6,.7,354.5), (s*6.6,-.7,354.5)], [(0,1,2,3), (7,6,5,4), (0,3,4,7), (1,6,5,2)], 'fonte', lisse=30)

# ================= 4. CROSSE en double té, jambe de force, oeil
C = lissage([(0,-5.6,372), (0,-5.4,410), (0,-5.8,445), (0,-10,468), (0,-22,490), (0,-42,506.5), (0,-64,512.5), (0,-78.5,505), (0,-82,491)], 14)
I_ = [(3.2,2.1), (3.2,-2.1), (2.3,-2.1), (2.1,-.55), (-2.1,-.55), (-2.3,-2.1), (-3.2,-2.1), (-3.2,2.1), (-2.3,2.1), (-2.1,.55), (2.1,.55), (2.3,2.1)]
u(balayage('Crosse', C, I_, 'fonte', haut=UX), .5, lisse=35)
for z in (380, 436): u(bande('Collier_crosse', z, 5.6, 4.4, 1.9, 'fer_noir', 12), .5); bloc('Coin_collier', (0,-6.6,z), (4.6,6.4,4.2), 'fer_noir'); [v((s*4.9,-5.6,z), (s*.8,-.6,0), .85) for s in (-1, 1)]
J0, J1 = V3((0,-3.6,418)), V3((0,-46,507)); u(tuyau('Jambe_force', [J0, J0.lerp(J1,.42), J0.lerp(J1,.5), J0.lerp(J1,.58), J1], 1.15, 'fer_noir', lisse=False, rayons=[1,1,1.9,1,1], n=7), .4)
bloc('Patte_jambe', (0,-4.9,418), (4.4,3,6), 'fonte')
D2 = lambda p: min((p-a.lerp(b, max(0, min(1, (p-a).dot(b-a)/(b-a).length_squared)))).length for a, b in zip(C, C[1:]))   # l'oeil est tangent à la crosse et à la jambe
YC = lambda z: float(np.interp(z, [p.z for p in C[:9]], [p.y for p in C[:9]])); YJ = lambda z: J0.y+(J1.y-J0.y)*(z-J0.z)/(J1.z-J0.z)
OR, OY, OZ = max((min(D2(p)-2.4, (p.y-YJ(p.z))*(J1.z-J0.z)/(J1-J0).length-.4), p.y, p.z) for p in (V3((0,y,z)) for z in np.arange(440,494,1.) for y in np.arange(YJ(z)+.5, YC(z)-.5, .4)))
u(cercle3('Oeil', (0,OY,OZ), UX, OR, .95, 'fonte', 12, 4), .5)
u(tour('Noix_crosse', [(2.2,-3), (4,-2), (4.2,1), (3.4,4.5), (2.4,6)], repere((0,-82,488), UZ), 'laiton', 10), .4)

# hauban arrière : quarante kilos de lanterne à 82 cm du fût, la tige travaille en flexion et on la retient par derrière
u(tuyau('Hauban', [(0,3.4,494), (0,27,431), (0,5.6,ZB)], .75, 'acier', lisse=False, n=5), .4); tuyau('Tendeur', [(0,13.3,386.3), (0,20,408)], 1.5, 'laiton_mat', lisse=False, n=6)
u(tuyau('Bossoir', [(0,3,431), (0,16,430), (0,28.5,431)], 1.5, 'fonte', lisse=False, rayons=[1.5,.9,1.1], n=6), .5); bande('Collier_bossoir', 431, RT(431), 4, 1, 'fer_noir', 9); bande('Collier_tete', 493, RT(493), 3, .9, 'fer_noir', 9)

# ================= 5. LANTERNE hexagonale : cuivre, laiton, verre fumé
TY = -82.; L_ = Matrix.Translation((0,TY,0)); H = lambda R0, k, z: V3((R0*cos(k*pi/3), TY+R0*sin(k*pi/3), z))
hexa = lambda nom, prof, mat, s=.5, n=6: u(tour(nom, prof, L_, mat, n), s, lisse=30)
Z1, Z0, R1, R0_, ZP = 452., 401., 21.5, 14., 389.
hexa('Toit', [(20.4,450.5), (27.8,446.8), (28.4,449.2), (22.5,455), (12.4,463.5), (9.6,466.5), (9.4,468)], 'cuivre', .75)
for k in range(6): tuyau('Arete_toit', [H(28.2,k,449.4), H(12.6,k,463.7)], .6, 'laiton_mat', lisse=False, n=4); tour('Goutte_toit', [(1.2,1.2), (0,-2.4)], Matrix.Translation(H(27.8,k,447.2)), 'laiton_mat', 4)
u(tour('Chemise', [(8.6,466), (8.6,479)], L_, 'tole', 12), .8)
for k in range(6): a = k*pi/3+pi/6; maillage('Ouie', [(-2.1,0,-.8), (2.1,0,-.8), (2.1,0,.8), (-2.1,0,.8)], [(3,2,1,0)], 'trou').matrix_world = base3((8.68*cos(a), TY+8.68*sin(a), 471), (-sin(a),cos(a),0), UZ); bloc('Auvent_ouie', (0,0,0), (4.8,1.6,.35), 'tole', base3((9.1*cos(a), TY+9.1*sin(a), 472.2), (-sin(a),cos(a),-.0), (cos(a)*.35,sin(a)*.35,1)))
u(tour('Chapeau', [(8,477.6), (12.8,476.4), (13.2,478), (9,482.4), (3.6,485), (2.6,489)], L_, 'cuivre', 12), .8)
hexa('Couronne', [(20.2,449), (22.6,449), (22.6,453), (20.2,453)], 'laiton_mat', .4); hexa('Ceinture', [(13.2,399.2), (15.3,399.2), (15.3,403), (13.2,403), (13.2,399.2)], 'laiton_mat', .35)
o = tour('Eclat_reflecteur', [(2.6,455.9), (12,454.2), (20.4,449.4)], L_, 'lueur', 12); o['intensite'] = .35
for k in range(6):
    tuyau('Montant', [H(R1,k,Z1-2), H(R0_+.3,k,Z0)], .85, 'laiton_mat', lisse=False, n=4); tuyau('Nervure_cul', [H(R0_,k,Z0-1), H(1.2,k,ZP)], .55, 'laiton_mat', lisse=False, n=4)
    a, b = H(R1-.2,k,Z1-2.5), H(R1-.2,k+1,Z1-2.5); c, d = H(R0_,k+1,Z0+1), H(R0_,k,Z0+1); w = lambda s, t: d.lerp(c, s).lerp(a.lerp(b, s), t)
    if k == 2:                                           # verre fendu remplacé par une tôle percée (fiche ECL-05, même remède)
        u(maillage('Tole_percee', [a, b, c, d], [(0,1,2,3)], 'tole_rouillee'), .5); n = (b-a).cross(d-a).normalized(); n = n if n.dot(w(.5,.5)-V3((0,TY,430))) > 0 else -n
        for i in range(3):
            for j in range(3): p = w(.22+.28*i, .2+.3*j); q = tour('Percage', [(1.0,.06), (0,.06)], repere(p, n), 'lueur', 6); q['intensite'] = .55
        for s, t in ((.06,.05), (.94,.05), (.05,.95), (.95,.95)): v(w(s,t)+n*.1, n, .45, 'acier')
    else: u(maillage('Verre_fume', [a, b, w(1,.5), w(0,.5), c, d], [(0,1,2,3), (3,2,4,5)], 'verre_ambre'), .4)
    maillage('Verre_cul', [H(R0_-.4,k,Z0-1), H(R0_-.4,k+1,Z0-1), V3((0,TY,ZP+.3))], [(0,1,2)], 'verre_ambre')
    if k == 4:                                           # porte de garnissage face à la rue
        for t in (.02, .98): tuyau('Cadre_porte', [w(.05,t), w(.95,t)], .55, 'laiton', lisse=False, n=4)
        for s in (.07, .93): tuyau('Cadre_porte', [w(s,.02), w(s,.98)], .55, 'laiton', lisse=False, n=4)
        for t in (.2, .8): tuyau('Gond', [w(.03,t-.05)+V3((0,-.9,0)), w(.03,t+.05)+V3((0,-.9,0))], .75, 'bronze', lisse=False, n=6)
        bloc('Loquet', w(.93,.46)+V3((0,-1.1,0)), (3.6,1.2,1.3), 'laiton')
        maillage('Felure', [w(.93,.7)+V3((0,-.1,0)), w(.7,.62)+V3((0,-.1,0)), w(.52,.7)+V3((0,-.1,0)), w(.7,.605)+V3((0,-.1,0)), w(.93,.685)+V3((0,-.1,0))], [(0,1,3,4), (1,2,3)], 'cendre')
tour('Cul_lanterne', [(1.8,390.5), (2.1,389), (1.1,387.5), (1.6,386), (0,384)], L_, 'laiton', 6)
u(tour('Douille', [(5,457), (4.6,451.5), (2.9,449), (2.9,444.5), (2.2,443.5)], L_, 'porcelaine', 9), .3); tour('Culot', [(2.7,444.6), (1.9,441.6), (1.2,440.2)], L_, 'laiton', 8)
o = tour('Ampoule', [(1.4,441), (2.3,438.5), (3.5,435), (3.3,432), (2,429.8), (0,429)], L_, 'lampe', 10); o['intensite'] = .8
lampe((0,TY,416), 140, (1.0,.62,.26), 13.0, d=(0,0,-1), angle=150, ombre=True, groupe='rue')
# chaîne de porte : le lampiste la tire du barreau ; elle bat au vent du tramway
Q = H(R0_,5,Z0-2)+V3((.4,-.6,0)); av = set(bpy.data.objects); a = tour('Oeillet_chaine', [(.9,-.5), (.9,.5), (0,.5)], repere(Q, UX), 'laiton', 6)
tuyau('Chaine_porte', [Q+V3((.45*(i % 2),0,-i*2.6)) for i in range(9)], .32, 'acier', lisse=False, n=3); cercle3('Anneau_chaine', Q+V3((0,0,-23.2)), UY, 2.1, .42, 'laiton', 8, 4)
R_ = oscillant(a, .075, .31); attacher(set(bpy.data.objects)-av-{a, R_}, R_)

# ================= 6. COFFRE : fusibles et compteur d'heures de feu
X0, X1, YF, YD, ZA, ZH = 10.5, 32.5, -9., 8., 121., 168.; XC = (X0+X1)/2
for z in (128, 160): u(bande('Feuillard', z, RB(z), 2.6, .45, 'fer_noir', 12), .4); bloc('Patte_coffre', (9.6,0,z), (5,7,2.6), 'fer_noir')
for c, d in (((XC,YD-.4,(ZA+ZH)/2), (22,.8,47)), ((X0+.4,-.5,(ZA+ZH)/2), (.8,16.6,47)), ((X1-.4,-.5,(ZA+ZH)/2), (.8,16.6,47)), ((XC,-.5,ZA+.4), (22,16.6,.8))): u(bloc('Coffre', c, d, 'peinture_verte'), .4)
u(maillage('Toit_coffre', [(X0-1.2,YF-3.4,ZH-1.6), (X1+1.2,YF-3.4,ZH-1.6), (X1+1.2,YD+.6,ZH+3.6), (X0-1.2,YD+.6,ZH+3.6), (X0-1.2,YF-3.4,ZH-.4), (X1+1.2,YF-3.4,ZH-.4), (X1+1.2,YD+.6,ZH+4.8), (X0-1.2,YD+.6,ZH+4.8)], [(3,2,1,0), (4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)], 'cuivre', lisse=30), .6)
for z in (129, 160): u(bloc('Nervure_dos', (XC,YD+.3,z), (19,.9,2.4), 'fonte'), .5)      # le dos, vu du trottoir
for s, x in ((-1, X0+.4), (1, X1-.4)): maillage('Joue_toit', [(x,YF,ZH-1), (x,YD,ZH-1), (x,YD,ZH+4), (x,YF,ZH-.6)], [(0,1,2,3)], 'fonte')
MB = AV(XC, YF, 0)
stade = [(8.3*cos(a), 154.5+max(-1.6, min(1.6, 9*sin(a)))+8.6*sin(a)) for a in np.linspace(0, 2*pi, 16, endpoint=False)]; bas = rectangle(15, 11.5, 0, 0, 131.2)
u(plaque('Porte_compteur', [[(-10.8,142.4), (10.8,142.4), (10.8,ZH-1), (-10.8,ZH-1)], stade], 1.1, MB, 'peinture_verte', .2), .35, lisse=30)   # portillon plombé : lu, jamais ouvert
u(plaque('Porte_fusibles', [[(-10.8,ZA+.6), (10.8,ZA+.6), (10.8,142), (-10.8,142)], bas], 1.1, MB, 'peinture_verte', .2), .35, lisse=30)
u(balayage('Lunette', [MB@V3((x, z, .55)) for x, z in stade], [(-.9,-.3), (.9,-.3), (.7,.7), (-.5,.7)], 'laiton', haut=-UY, ferme=True), .3)
maillage('Verre_compteur', [MB@V3((x, z, .1)) for x, z in stade], [tuple(range(16))], 'verre')
for x in (-5, 0, 5): tuyau('Barreau_coffre', [MB@V3((x,125,.2)), MB@V3((x,137.3,.2))], .4, 'fer_noir', lisse=False, n=4)
for z in (128, 160): tuyau('Charniere_coffre', [(X1,YF-.7,z-2.2), (X1,YF-.7,z+2.2)], .95, 'fer_noir', lisse=False, n=6); bloc('Penture', (X1-3,YF-.7,z), (5.6,.4,2), 'fer_noir'); v((X1-4.4,YF-.85,z), -UY, .42)
tour('Serrure', [(2,-.1), (2,.5), (1.5,.8), (0,.8)], repere((X0+2.3,YF-.55,139.2), -UY), 'laiton', 10); bloc('Carre_serrure', (X0+2.3,YF-1.8,139.2), (1.1,1.2,1.1), 'laiton')
tuyau('Fil_plomb', [(X0+3.4,YF-.4,144.4), (X0+3.9,YF-1.9,140), (X0+2.4,YF-1.2,134.9)], .13, 'cuivre', lisse=False, n=3); tour('Plomb', [(1.1,0), (1.1,.45), (0,.5)], repere((X0+2.4,YF-.75,134.2), -UY), 'zinc', 8)
# fusibles : une cartouche d'origine, un cordon de cuivre tortillé à la place de l'autre
u(bloc('Socle_fusibles', (XC,-1.5,129.8), (17,2.4,15.2), 'porcelaine'), .4); bloc('Traverse_fusibles', (XC,.3,131), (21.6,1.4,3), 'fer_noir')
for i, x in enumerate((XC-3.9, XC+3.9)):
    for z in (126.6, 135.4): bloc('Machoire', (x,-3.4,z), (2.8,1.6,1.5), 'laiton'); v((x,-4.2,z), -UY, .45, 'acier', 'fendue')
    if i == 0: u(tour('Cartouche', [(1.0,127), (1.35,127.3), (1.35,134.7), (1.0,135)], Matrix.Translation((x,-5.0,0)), 'porcelaine', 8), .2)
    else:
        for k in (0, pi): tuyau('Cordon', [(x+.42*cos(k+t*15), -4.4+.42*sin(k+t*15), 135.8-t*9.6) for t in np.linspace(0, 1, 11)], .24, 'cuivre', lisse=False, n=3)
# compteur : le moteur en série tourne quand la lampe brûle, le train divise, l'aiguille compte les heures jusqu'à la relève de l'ampoule
u(bloc('Platine_compteur', (XC,-3.5,154.5), (20.6,.8,25), 'acier'), .05)
def rouage(nom, m, z, ep, Mx, mat, tours):               # denture vraie de meca, sans chanfrein ni dos : lue à travers une vitre
    P = [q for i, q in enumerate(meca._developpante(m, z, k=2)[0]) if i % 5]; n = len(P); g = [(x, y, ep/2) for x, y in P]+[(x, y, -ep/2) for x, y in P]
    o = u(maillage(nom, g, [tuple(range(n))]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)], mat, lisse=30), .1); o.matrix_world = Mx; p = anim.rotor(o, tours); ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy())); return p
A1 = AV(XC-5.4, -5.4, 160.6); w1 = .42
def noix(M_, r, mat, h=.35): return tour('Bout_arbre', [(r,-.4), (r,h*.6), (0,h)], M_, mat, 6)
p1 = rouage('Pignon_moteur_12', .4, 12, .8, A1, 'acier', w1); B2, ph = engrener(A1, .4, 12, 24, math.radians(-18)); w2 = -w1/2
p2 = rouage('Roue_24', .4, 24, .6, B2@Matrix.Rotation(ph, 4, 'Z'), 'laiton', w2)
DE = B2@Matrix.Translation((0,0,.8)); p3 = rouage('Pignon_12', .4, 12, .8, DE@Matrix.Rotation(ph, 4, 'Z'), 'acier', w2); B3, p_ = engrener(DE, .4, 12, 24, math.radians(-112), ph); w3 = -w2*12/24
p4 = rouage('Roue_sortie_24', .4, 24, .5, B3@Matrix.Rotation(p_, 4, 'Z'), 'laiton', w3)
with pris(p1): tour('Disque_moteur', [(3.6,-1.2), (3.6,-.8), (0,-.75)], A1, 'cuivre', 14); noix(A1@Matrix.Translation((0,0,.4)), .7, 'acier_poli', .8)
with pris(p2):
    for k in range(5): tour('Allegement', [(1.0,0), (0,.01)], B2@Matrix.Translation((3.1*cos(k*1.2566), 3.1*sin(k*1.2566), .32)), 'trou', 6)
with pris(p3): noix(DE@Matrix.Translation((0,0,.45)), .6, 'acier_poli', .6)
with pris(p4): noix(B3@Matrix.Translation((0,0,.3)), .5, 'acier_poli', .8); bloc('Aiguille', (0,1.0,.75), (.4,3.0,.15), 'encre_rouge', B3)
for M_ in (A1, B2, B3): F_ = M_.translation; tuyau('Arbre', [(F_.x,-3.6,F_.z), (F_.x,F_.y-.5,F_.z)], .45, 'acier_poli', lisse=False, n=6, bouts=False)
CE = B3.translation                                      # cadran émaillé devant la dernière roue, porté par la platine ; ses dents dépassent autour. Dix graduations
u(tour('Cadran_heures', [(3.3,-.1), (3.3,.12), (0,.12)], B3@Matrix.Translation((0,0,.36)), 'email_blanc', 14), .05)
for k in range(10): l = .12 if k else .28; maillage('Graduation', [(-l,2.3,.5), (l,2.3,.5), (l,3.0,.5), (-l,3.0,.5)], [(0,1,2,3)], 'encre').matrix_world = AV(CE.x,CE.y,CE.z)@Matrix.Rotation(k*pi/5, 4, 'Z')

# ================= 7. LIGNE : tube, colliers, pipe de porcelaine, isolateur, boucle de goutte
VX, VY = 7.0, 7.6
u(tuyau('Tube_ligne', coudes([(23,3.5,171), (23,3.5,184), (VX,VY,196), (VX,VY,486)], 7), 1.05, 'fer_noir', lisse=False, n=6), .4)
tour('Raccord_coffre', [(2.1,-1.5), (2.1,1.4), (1.6,2), (1.1,2)], repere((23,3.5,171.5), UZ), 'laiton', 8)
for z in (204, 262, 318, 392, 462):
    r = RB(z) if z < 230 else RH(z) if z < 330 else RT(z); bande('Collier_ligne', z, r, 1.8, .4, 'tole_rouillee' if z == 318 else 'fer_noir', 10); e = V3((VX,VY,0)).normalized(); bloc('Etrier', (0,0,0), (12.6-r,2.9,1.7), 'fer_noir', base3(e*((r+11.6)/2)+UZ*z, e, UZ))
u(tuyau('Pipe_porcelaine', [(VX,VY,484), (VX,VY,491), (VX-.4,VY-2.4,494.6), (VX-.8,VY-6,494)], 1.8, 'porcelaine', lisse=False, rayons=[1,1,1,1.25], n=8), .25)
IS = V3((0,-50,513.0)); tour('Ferrure', [(.8,-2), (.8,2.4)], repere(IS, UZ), 'fer_noir', 5); u(tour('Isolateur', [(1.7,1.6), (2.9,1.8), (2.7,3), (1.5,3.6), (1.5,4.3), (2.4,4.8), (2.1,6.2), (0,6.8)], repere(IS, UZ), 'porcelaine', 9), .2)
u(tuyau('Cable', lissage([(VX-.8,VY-5,494), (6.2,-3,494.5), (4.6,-20,502), (1.7,-49,517.5), (3.4,-60,506), (7.4,-71,484), (10.6,-79,470), (10.2,-82,469), (8.2,-82,472)], 19), .55, 'bitume', n=5, lisse=False), .3)
tour('Presse_etoupe', [(1.5,-1), (1.5,.7), (.8,1.4)], repere((8.6,-82,472), (1,0,-.35)), 'laiton', 7)

# ================= 8. COLLIER D'AFFICHE
ZC = 192.5
for z in (183.5, 201.5): u(bande('Feuillard_affiche', z, RB(z), 2.6, .5, 'fer_noir', 12), .4); bloc('Ecarteur', (0,-9.8,z), (4.2,6.4,2.4), 'fer_noir'); bloc('Oreille', (0,8.4,z), (1.6,3.4,2.6), 'fer_noir'); v((.8,8.8,z), UX, .7)
u(plaque('Dos_affiche', [[(-21,-15.8), (20,-16.2), (21.2,-14), (21,14.6), (19.6,16), (-19.8,16), (-21.2,14)]], .5, AV(0,-12.8,ZC), 'tole_rouillee', .1), .5, lisse=30)
for s in (-1, 1): bloc('Glissiere', (s*20.6,-13.3,ZC), (1.4,.9,29), 'fer_noir')
bloc('Glissiere_bas', (0,-13.3,ZC-15.4), (42.4,.9,1.4), 'fer_noir')
panneau('aff_nuit', (0,-13.12,ZC), (0,-1,0), 39.6)
for s, z in ((-1,14), (1,14), (1,-13.4)): v((s*18.6,-13.05,ZC+z), -UY, .55, 'laiton' if s > 0 else 'acier', 'fendue')

# plaques : lampe et dynamo sur la tige, avis de tension sur la joue du coffre
u(tour('Email_lampe', [(0,.02), (7.3,0), (7.3,.35), (6.9,.6), (0,.6)], repere((0,-8.7,150), -UY), 'fonte', 14), .5); bloc('Patin_plaque', (0,-7.9,150), (5,2.4,8), 'fonte'); panneau('prop_lampe', (0,-9.36,150), (0,-1,0), 13)
for x in (-6.3, 6.3): v((x,-9.25,150), -UY, .4, 'laiton', 'fendue')
panneau('cons_cable_110', (X1+.12,-.6,144), (1,0,0), 14.5)
for y, z in ((-7.2,150.6), (6,137.4)): v((X1+.05,y,z), UX, .4, 'acier', 'fendue')

# ================= 9. COLLISIONS, ANCRES
boite_col((0,0,29), (37,37,58)); boite_col((0,0,195), (19,19,275)); boite_col((XC-1,-.5,145), (25,19,52)); boite_col((-16,-16,20), (11,11,40)); boite_col((0,-11,ZC), (43,6,33))
ancre('interaction', (XC,-14,150), (0,-1,0), action='lire_compteur'); ancre('accroche', (-44,0,ZB-1.5), (0,0,-1), pour='lanterne'); ancre('accroche', (0,0,505.2), (0,0,1), pour='perchoir'); ancre('accroche', (0,-13.2,ZC), (0,-1,0), pour='affiche')
exporter(dict(titre='Réverbère à filament', resume='candélabre de fonte à crosse, lanterne à verre fumé, coffre à fusibles et compteur d\'heures de feu, 110 V', fiche='docs/energie/reseau-electrique/eclairage-public.md', courant='110 V, 55 W, départ enterré'), taille=(0, 0, 520),
    tolerer=('Percage', 'Fente', 'Graduation', 'Allegement', 'Alesage', 'Ouie', 'Ecaille', 'Bande_creme', 'Usure_fonte', 'Usure_poli', 'Frottement', 'Felure'))   # marques de surface, pas des pièces
