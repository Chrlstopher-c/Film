"""Ramoneur annelé (BES-RAMP-RAM). Six anneaux enfilés sur un arbre cannelé, trois griffes spirales autobloquantes chacun, couronne de 24 lames
menée par un train 15/45 + 30/30, moteur 24 V et réducteur 12/60 x 12/60 dans l'anneau du bas, queue pensante à hublot et volets, caisse dans son seau.
Posé au sol : il se tient comme dans un conduit couché, l'avant cabré, la queue droite sur son cardan."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('ramoneur', 'creature')
rad = math.radians; R6 = range(6)

# ================= petites formes
def nappe(nom, G, mat, ferme=False, lisse=40.):
    G = np.array([[tuple(p) for p in l] for l in G]); a, b = G.shape[:2]
    F = [[i*b+j, i*b+(j+1) % b, (i+1)*b+(j+1) % b, (i+1)*b+j] for i in range(a-1) for j in range(b if ferme else b-1)]
    return maillage(nom, G.reshape(-1, 3), np.array(F), mat, lisse=lisse)
def pol(M, r, a, z): return M@V3((r*math.cos(a), r*math.sin(a), z))
def secteur(nom, M, r0, r1, a0, a1, z0, z1, mat, n=6, chants=True):
    """coquille épaisse d'un secteur de cylindre (degrés)"""
    A = np.radians(np.linspace(a0, a1, n)); G = [[pol(M, r, a, z) for r, z in ((r1,z0), (r1,z1), (r0,z1), (r0,z0))] for a in A]
    o = nappe(nom, G, mat, True, 30.)
    for a in ((A[0], A[-1]) if chants else ()): maillage(nom+'_chant', [pol(M, r, a, z) for r, z in ((r0,z0), (r1,z0), (r1,z1), (r0,z1))], [(0,1,2,3) if a == A[0] else (3,2,1,0)], mat)
    return o
def rivet_c(M, r, angles, z, t=.34, mat='bronze'):
    P = [pol(M, r, rad(a), z) for a in angles]; N = [(M.to_3x3()@V3((math.cos(rad(a)), math.sin(rad(a)), 0))) for a in angles]; rivets(P, N, t, mat)
def barre(nom, a, b, r, mat, bv=0, n=6):
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, n or 6)
def rivets(P, N, r, mat='bronze', **k):
    """rivets à cinq pans, une seule pièce"""
    V = []; G = []
    for p, n in zip(P, N):
        M_ = repere(p, n); c = len(V); V += [tuple(M_@V3((r*q*math.cos(a), r*q*math.sin(a), h*r))) for q, h in ((1.05,-.3), (.72,.55)) for a in np.arange(5)*1.2566]+[tuple(M_@V3((0,0,r*.78)))]
        for i in range(5): j = (i+1) % 5; G += [(c+i, c+j, c+5+j, c+5+i), (c+5+i, c+5+j, c+10)]
    return maillage('Rivets', V, G, mat, lisse=80.)
def rouage(nom, m, z, ep, Mx, mat, tours, ri=0., bras=0):
    """roue dentée allégée : quatre points par dent, inscrite au registre de contrôle des engrenages"""
    rp = m*z/2; p_ = 2*math.pi/z; rr = rp-1.16*m; ri = ri or rp*.25; n = 4*z; rj = rr-1.6*m if bras else ri
    V = [(q*math.cos(a), q*math.sin(a), h) for h in (ep/2, -ep/2) for i in range(z) for q, a in zip((rr, rp+m, rp+m, rr), p_*(i+np.array((-.3,-.13,.13,.3))))]; G = []
    for i in range(z): b = 4*i; G += [(b, b+1, b+2, b+3)]+[(b+k, n+b+k, n+b+(k+1) % 4, b+(k+1) % 4) for k in range(3)]+[(b+3, n+b+3, n+(b+4) % n, (b+4) % n)]
    for side, h in enumerate((ep/2, -ep/2)):
        K = 20; c = len(V); V += [(q*math.cos(2*math.pi*j/K), q*math.sin(2*math.pi*j/K), h) for q in (rr+.005, rj) for j in range(K)]
        for j in range(K): f = (c+j, c+(j+1) % K, c+K+(j+1) % K, c+K+j); G.append(f[::-1] if not side else f)
    for j in range(bras):
        a = 2*math.pi*j/bras; u = V3((math.cos(a), math.sin(a), 0)); w = V3((-u.y, u.x, 0)); c = len(V)
        V += [tuple(u*q+w*e*s_+UZ*h) for h in (ep*.45, -ep*.45) for q, e in ((ri*.9, rp*.07), (rj*1.04, rp*.05)) for s_ in (1,-1)]; G += [(c, c+1, c+3, c+2), (c, c+2, c+6, c+4), (c+1, c+5, c+7, c+3), (c+4, c+6, c+7, c+5)]
    o = maillage(nom, V, G, mat, lisse=35.); o.matrix_world = Mx; rt = rotor(o, tours); ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy()))
    if bras: attacher(tour('Moyeu_roue', [(ri,-ep*.7), (rp*.24,-ep*.6), (rp*.24,ep*.8), (ri,ep*.95)], Mx, 'bronze', 10), rt)
    return rt
def graisse(p, n, r=.4):
    tour('Graisseur', [(r*.6,-.3), (r*.6,r*.8), (r*1.1,r*1.2), (r,r*2.2), (0,r*2.7)], repere(p, n), 'laiton', 6)
def helice(a, b, ra, r, tours, mat='acier'):
    a, b = V3(a), V3(b); Fh = repere(a, b-a); L = (b-a).length
    tuyau('Ressort', [Fh@V3((ra*math.cos(t), ra*math.sin(t), L*t/(2*math.pi*tours))) for t in np.linspace(0, 2*math.pi*tours, int(tours*7)+1)], r, mat, False, None, 3, False)
def fil(pts, r=.12, mat='acier', n=4, lisse=False): return tuyau('Fil', pts, r, mat, lisse, None, n, False)

# ================= cotes et ossature
# griffe : spirale r = 8 e^(0,268 θ) cm, dans le plan (s = vers l'avant, ρ = radial), axe à 10 cm de l'axe du corps
TH = np.linspace(0, 2.65, 15)
def spir(th, k=1.): r = 8*math.exp(.268*th)*k; f = rad(112)+(2.45-th); return (r*math.cos(f), r*math.sin(f))
DENTS = []
for i in range(13): a = 1.25+i*.108; DENTS += [spir(a), spir(a+.07, 1.028)]
CONTOUR = [spir(t) for t in np.linspace(0, 1.15, 7)]+DENTS+[spir(2.68)]
DEDANS = [spir(t, float(np.interp(t, [0, .8, 1.6, 2.2, 2.65], [.42, .5, .6, .73, .955]))) for t in (2.45, 2.15, 1.8, 1.45, 1.1, .75, .4, .05)]
RHO = max(p[1] for p in CONTOUR); ZC = (10+RHO)*.5+.9*.866           # hauteur d'axe : les deux griffes basses touchent le sol
PITCH = [58., 34., 10., 0., 0., -17.]; DEMI, JEU = 11., 6.2; PAS = DEMI+JEU/2
def chaine_pose(pitch, yaw, off, dz=0., leve=(0,)*6):
    """centres et axes (vers l'avant) des six anneaux ; l'anneau 3 (indice 3) est la référence posée"""
    D = [V3((math.sin(rad(y))*math.cos(rad(p)), -math.cos(rad(y))*math.cos(rad(p)), math.sin(rad(p)))) for p, y in zip(pitch, yaw)]; C = [None]*6; C[3] = V3((0, Y3, ZC+dz))
    for k in (2, 1, 0): C[k] = C[k+1]+D[k+1]*PAS+D[k]*PAS
    for k in (4, 5): C[k] = C[k-1]-D[k-1]*PAS-D[k]*PAS
    return [c+d*o+V3((0,0,h)) for c, d, o, h in zip(C, D, off, leve)], D
Y3 = 6.
C, D = chaine_pose(PITCH, [0]*6, [0]*6)
F = [base3(c, UX, d) for c, d in zip(C, D)]                           # local : X droite, Y dessus, Z vers l'avant
av = lambda k: C[k]+D[k]*DEMI; ar = lambda k: C[k]-D[k]*DEMI
A = [None]*6
A[3] = pivot('anneau_4', C[3])
for k, par in ((2,3), (1,2), (0,1), (4,3), (5,4)): A[k] = pivot(f'anneau_{k+1}', (av(k) if k > par else ar(k)), A[par])

GRIFFES = []
def mg(Fk, a):  # repère de griffe : X = axe du corps vers l'avant, Y = radial, Z = axe de la griffe
    c, s = math.cos(a), math.sin(a); return Fk@Matrix(((0, c, -s, 10*c), (0, s, c, 10*s), (1, 0, 0, 0), (0, 0, 0, 1)))
def griffe(k, j, ang):
    a = rad(ang); G = mg(F[k], a); P = G.translation; t = G.to_3x3()@UZ; u = G.to_3x3()@UY
    g = pivot(f'griffe_{k+1}_{j}', P, A[k], t, G.to_3x3()@UX); GRIFFES.append((k, g))
    mat = ('tole' if (k+j) % 4 == 1 else 'acier') if not (k == 3 and j == 1) else 'bronze'
    with pris(g):
        plaque('Griffe', [moy[::-1]+CONTOUR if False else CONTOUR+DEDANS+[(.2,1.9), (1.8,.7), (1.6,-1.2), (0,-1.9), (-1.8,-.9)]], 1.8 if k != 3 or j != 1 else 1.5, G, mat, 0)
        fil([G@V3((x, y, .98)) for x, y in [spir(t_, .955) for t_ in np.linspace(.9, 2.55, 7)]], .16, 'acier_poli')      # fil de denture luisant
        for h in (1., -1.):
            tour('Moyeu_griffe', [(1.45, 0), (1.3, .35), (0, .4)], G@Matrix.Translation((0,0,.85*h))@(Matrix.Identity(4) if h > 0 else Matrix.Rotation(math.pi, 4, 'X')), 'laiton', 6)
        for x, y, r_ in ((spir(1.2, .78)+(.62,)), (spir(1.85, .86)+(.45,))):
            for h in ((.86, -.86) if (k != 3 or j != 1) else (.71, -.71)): tour('Ajour', [(r_, 0), (0, .09)], G@Matrix.Translation((x, y, h))@(Matrix.Identity(4) if h > 0 else Matrix.Rotation(math.pi, 4, 'X')), 'trou', 5)
    with pris(A[k]):
        for h in (1.55, -1.55):
            plaque('Chape_palier', [[(-2.6,-1.9), (2.6,-1.9), (1.5,1.2), (0,1.75), (-1.5,1.2)]], .7, G@Matrix.Translation((0,0,h)), 'laiton_mat', 0)
        barre('Axe_griffe', P-t*2.5, P+t*2.5, .7, 'acier_poli', 0, 6)
        for h in (1, -1): tour('Tete_axe', [(.55,0), (.45,.35), (0,.4)], repere(P+t*2.45*h, t*h), 'acier', 4)
        helice(P+t*1.95, P+t*3.1, 1.0, .18, 2.0)
        graisse(P-t*2.4+F[k].to_3x3()@UZ*.5, (F[k].to_3x3()@UZ-t*.4).normalized(), .42)
    # câble qui referme : de la queue de la griffe à un œillet de la flasque arrière
    pa = G@V3((*spir(1.4, .8), 0.)); pb = F[k]@V3((9.4*math.cos(a), 9.4*math.sin(a), -10.6))
    cab = barre('Cable_griffe', pa, pb, .17, 'acier', 0, 5); viser([cab], g, pa, A[k], pb)
    with pris(g): barre('Embout_cable', pa-t*1.1, pa+t*.4, .4, 'bronze', 0, 5)
    with pris(A[k]): tour('Oeillet', [(.75, -.5), (.75, .5), (0, .55)], repere(pb, F[k].to_3x3()@UZ), 'fer_noir', 5)

# ================= les six anneaux
for k in R6:
    M = F[k]; R3 = M.to_3x3(); recup = k == 3
    flas = 'fer_noir' if recup else 'laiton'; vir = 'tole_rouillee' if recup else ('acier' if k != 4 else 'tole')
    with pris(A[k]):
        for s in (1, -1):
            S = M@Matrix.Translation((0,0,s*10.1))@(Matrix.Identity(4) if s > 0 else Matrix.Rotation(math.pi, 4, 'X'))
            tour('Flasque', [(3.2,-.5), (9.2,-.9), (10.15,-.9), (10.35,0), (10.1,.8), (9.3,.95), (8.7,.4), (5.9,.75), (4.2,.6), (3.2,-.5)], S, flas, 18)
            rivet_c(S, 7.6, [k*21+60*i for i in range(6)], .38, .42, 'acier' if not recup else 'bronze')
        # virole : trois pans ouverts entre les griffes, on voit tourner la came
        for a0, a1 in ((60, 122), (180, 242), (298, 360)):
            secteur('Virole', M, 9.1, 9.65, a0, a1, -9.6, 9.6, vir, 5)
            for z in (-8.3, 8.3): rivet_c(M, 9.62, np.linspace(a0+8, a1-8, 3), z, .4, 'bronze' if k % 2 else 'acier')
        for a0 in (0, 120):
            for z0, z1 in ((-9.6, -6.0), (6.0, 9.6)): secteur('Virole', M, 9.1, 9.65, a0, a0+60, z0, z1, vir, 4)
        secteur('Virole', M, 9.1, 9.65, 240, 300, -9.6, 9.6, vir, 5)
        # matricule et propriété
        for sa in (0.,):
            n = R3@V3((math.cos(rad(-9)), math.sin(rad(-9)), 0)); p = M@V3((0,0,0))+n*9.6
            plaque_id(p, n, ([(f'RAM-VII-0312-{k+1}/6', .9), ('PROPRIETE DE LA FONDERIE', .5)] if k == 2 else [(f'0312-{k+1}/6', 1.3)]), 10.5, 2.9, 'laiton' if recup else 'laiton_mat', haut=R3@V3((-math.sin(rad(-9)), math.cos(rad(-9)), 0)))
        # douilles de guidage (avant) et colonnes (arrière)
        for a in (240, 300):
            if k: tour('Douille', [(1.5, 10.2), (1.5, 12.0), (1.15, 12.4), (.85, 12.4)], M@Matrix.Translation((5.6*math.cos(rad(a)), 5.6*math.sin(rad(a)), 0)), 'bronze', 10); graisse(pol(M, 6.9, rad(a), 11.4), R3@V3((math.cos(rad(a)), math.sin(rad(a)), 0)), .36)
        barre('Arbre_cannele', M@V3((0,0,-10.5)), M@V3((0,0,10.6 if k else 11.5)), 1.05, 'acier_poli', 0, 7)
    if k < 5:                                                             # came cylindrique Ø 160, gorge à loi sinusoïdale
        with pris(A[k]):
            CM = M@Matrix.Rotation(-k*math.pi/3, 4, 'Z')
            tb = tour('Came', [(1.0,-4.6), (7.6,-4.6), (8.0,-4.2), (8.0,4.2), (7.6,4.6), (1.0,4.6)], CM, 'bronze', 20); r = rotor(tb, 1.)
            with pris(r):
                loi = lambda a: 1.75*(lisse_(min(1, a/(math.pi/3))) if a < math.pi else 1-lisse_(min(1, (a-math.pi)/(math.pi/3))))*2-1.75
                fil([pol(CM, 7.95, a, loi(a)) for a in np.linspace(0, 2*math.pi, 21)], .62, 'trou', 4, False)
                for dz in (.8, -.8): fil([pol(CM, 8.05, a, loi(a)+dz) for a in np.linspace(0, 2*math.pi, 17)], .18, 'acier_poli', 3, False)
                rivets([pol(CM, 5.2, i*1.2566, 4.6) for i in range(5)], [R3@UZ]*5, .55, 'acier')
                tour('Bosse_cable', [(.9, 0), (.7, .7), (0, .85)], repere(pol(CM, 7.9, 4.4, -3.1), R3@V3((math.cos(4.4-k*math.pi/3), math.sin(4.4-k*math.pi/3), 0))), 'acier', 6)
            # galet porté par l'anneau voisin
            barre('Porte_galet', pol(M, 9.3, rad(30), -10), pol(M, 9.3, rad(30), -.2), .55, 'acier', .08, 6)
            barre('Axe_galet', pol(M, 9.6, rad(30), 0), pol(M, 7.9, rad(30), 0), .4, 'acier_poli', 0, 6)
            tour('Galet', [(.3,-.45), (.75,-.45), (.75,.45), (.3,.45)], repere(pol(M, 8.45, rad(30), 0), R3@V3((math.cos(rad(30)), math.sin(rad(30)), 0))), 'acier', 8)
    for j, ang in enumerate((90, 210, 330)): griffe(k, j, ang)

# ================= jointures : soufflets, colonnes, cardans
for k in range(5):
    p, q = ar(k), av(k+1); d0, d1 = -D[k], -D[k+1]
    bez = lambda t: p*(1-t)**3+(p+d0*2.4)*3*t*(1-t)**2+(q-d1*2.4)*3*t*t*(1-t)+q*t**3
    with pris(A[k]):
        crev = k == 2
        G = []
        for i in range(13):
            t = -.08+i*1.16/12; c = bez(t); tg = (bez(t+.02)-bez(t-.02)).normalized(); U = UX; W = tg.cross(U).normalized(); r = 8.9 if i % 2 else 7.5
            a0, a1 = (-70, 200) if crev and 2 < i < 10 else (-90, 270)
            jag = 14*math.sin(i*2.7) if crev and 2 < i < 10 else 0
            G.append([c+(U*math.cos(rad(a))+W*math.sin(rad(a)))*r for a in np.linspace(a0+jag, a1-jag, 12)])
        nappe('Soufflet', G, 'toile', False, 20.)
        if crev: nappe('Soufflet_envers', [[c_+(bez(.5)-c_)*.02 for c_ in l][::-1] for l in G], 'toile', False, 20.)
        for t, r in ((.02, 9.2), (.98, 9.2)):
            c = bez(t); tg = (bez(t+.02)-bez(t-.02)).normalized(); Mc = base3(c, UX, tg)
            tour('Cerclage', [(r-.3,-.35), (r+.15,-.25), (r+.15,.25), (r-.3,.35)], Mc, 'fer_noir', 14); tour('Vis_cerclage', [(.6,-.2), (.45,.7), (0,.75)], repere(pol(Mc, r, rad(20), 0), Mc.to_3x3()@V3((math.cos(rad(20)), math.sin(rad(20)), 0))), 'acier', 4)
        for a in (240, 300):
            s0 = pol(F[k], 5.6, rad(a), -10.3); s1 = pol(F[k+1], 5.6, rad(a), 9.0); barre('Colonne_guidage', s0, s1, .8, 'acier_poli', 0, 6)
        m = bez(.5); barre('Arbre_amont', p+D[k]*1, m, .75, 'acier_poli', 0, 8); barre('Arbre_aval', m, q-D[k+1]*1, .75, 'acier_poli', 0, 8)
        for s, ax in ((1, UX), (-1, D[k].cross(UX).normalized())):       # cardan : deux fourches et le croisillon
            barre('Croisillon', m-ax*1.9, m+ax*1.9, .45, 'acier', 0, 5)
            for h in (1.6, -1.6): barre('Fourche', m+ax*h, m+ax*h+D[k]*s*2.3, .5, 'fer_noir', 0, 4); barre('Fourche', m+ax*h+D[k]*s*2.3, m+D[k]*s*2.5, .5, 'fer_noir', 0, 4)

# ================= tête : train 15/45 + 30/30, couronne de ramonage, nez étroit
M = F[0]; R3 = M.to_3x3(); Z = lambda z: M@Matrix.Translation((0,0,z))
ang = rad(-58); lx, ly = 3*math.cos(ang), 3*math.sin(ang)
with pris(A[0]):
    w1 = 1.; w2 = -w1*15/45; w3 = -w2
    rouage('Pignon_tete_15', .1, 15, 1.0, Z(12.0), 'acier', w1, .42)
    B, ph = engrener(Z(12.0), .1, 15, 45, ang); rouage('Roue_tete_45', .1, 45, .8, B@Matrix.Rotation(ph, 4, 'Z'), 'laiton', w2, .3, 5)
    lay = Z(0)@Matrix.Translation((lx, ly, 0))
    rouage('Roue_renvoi_30', .1, 30, .8, lay@Matrix.Translation((0,0,13.6)), 'laiton_mat', w2, .3, 4)
    B2, ph2 = engrener(lay@Matrix.Translation((0,0,13.6)), .1, 30, 30, ang+math.pi); rouage('Roue_couronne_30', .1, 30, .8, B2@Matrix.Rotation(ph2, 4, 'Z'), 'laiton', w3, .46, 4)
    barre('Arbre_renvoi', lay@V3((0,0,9.8)), lay@V3((0,0,15.6)), .34, 'acier_poli', .05, 8)
    barre('Arbre_tete', M@V3((0,0,11)), M@V3((0,0,29)), .5, 'acier_poli', .05, 10)
    pont = lambda z, mat: plaque('Pont_tete', [[(-1.4,1.3), (1.2,1.5), (lx+1.2,ly+.6), (lx+.4,ly-1.4), (lx-1.3,ly-.9)], cercle(0,0,.6,8), cercle(lx,ly,.38,8)], .45, Z(z), mat, .1)
    pont(15.3, 'laiton_mat'); vis(Z(15.5)@V3((lx, ly, 0)), R3@UZ, .36, rondelle=False); barre('Entretoise', Z(10.4)@V3((-1.1,1.1,0)), Z(15.3)@V3((-1.1,1.1,0)), .35, 'acier', .05, 6); vis(Z(15.5)@V3((-1.1,1.1,0)), R3@UZ, .36)
    for a in (35, 155, 275): barre('Tige_platine', pol(M, 8.2, rad(a), 10.5), pol(M, 8.2, rad(a), 14.6), .5, 'acier', .06, 6); vis(pol(M, 8.2, rad(a), 14.9), R3@UZ, .5, rondelle=False)
    tour('Platine_avant', [(8.9,14.4), (9.2,14.55), (9.2,14.95), (8.9,15.05), (7.0,15.05), (7.0,14.4), (8.9,14.4)], M, 'fer_noir', 24)
    for a in (35, 155, 275): barre('Bras_platine', pol(M, 7.3, rad(a), 14.7), pol(M, 2.05, rad(a), 24.4), .55, 'laiton', .08, 6)
    tour('Palier_nez', [(1.9,23.6), (2.1,24.0), (2.1,25.0), (1.5,25.4), (.5,25.4)], M, 'bronze', 14)
    tour('Nez', arrondir([(1.7,24.6), (2.2,25.2), (2.4,26.2), (1.9,27.4), (1.5,30.0), (1.1,32.6), (.55,34.2), (0,34.5)], .25), M, 'laiton', 14)
    for z, r_ in ((27.6, 1.95), (30.2, 1.55)): tour('Bague_nez', [(r_-.3,z-.3), (r_,z-.15), (r_,z+.15), (r_-.3,z+.3)], M, 'fer_noir', 14)
    # anneau de repêchage : on ne le remonte que par là
    fil([M@V3((0, 1.7*math.sin(a)+.0, 35.6-1.7*math.cos(a))) for a in np.linspace(0, 2*math.pi, 17)], .42, 'acier', 6, False)
    for s in (1, -1):                                                   # deux palpeurs qui frappent la paroi
        p0 = M@V3((s*1.6,0,28.5)); p1 = M@V3((s*6.5, 2.2+s*.8, 32)); p2 = M@V3((s*11.5-1.5*(s < 0), 3.0+s, 33.5-3*(s < 0)))
        ressort(p0, p0.lerp(p1, .4), .6, .15, 4, 'acier'); fil([p0, p1, p2], .17, 'acier_poli'); tour('Bouton', [(0,-.55), (.55,-.2), (.55,.2), (0,.55)], repere(p2, R3@UZ), 'bronze', 8)

    # couronne : 24 lames à ressort et brosse de fil
    barre('Manchon', Z(13.4)@V3((0,0,0)), Z(16.8)@V3((0,0,0)), 1.3, 'acier', 0, 10)
    hub = tour('Moyeu_couronne', ([(.48,16.4), (4.6,16.4), (5.6,17.0), (5.6,19.2), (4.8,19.8), (3.0,20.4), (2.4,21.6), (.48,21.6), (.48,16.4)]), M, 'laiton', 22); couronne = rotor(hub, w3)
    with pris(couronne):
        rivet_c(M, 3.9, range(10, 370, 45), 19.8, .45, 'acier')
        attacher([o for o in bpy.data.objects if o.name.startswith('Manchon')], couronne)
        tour('Jonc', [(5.5,17.6), (6.0,17.8), (6.0,18.6), (5.5,18.8)], M, 'fer_noir', 20)
        rng = np.random.RandomState(7)
        for i in range(24):
            a = 2*math.pi*i/24; L = 28.0-rng.rand()*3.4; mat = 'acier'
            if i in (5, 17): mat = 'laiton_mat'; L = 24.2
            if i == 11: mat = 'tole_rouillee'
            G = []
            for t in np.linspace(0, 1, 7):
                r = 5.6+(L-5.6)*t; aa = a-.30*t*t; z = 18.0+4.6*t*t+(-3.0*t**6 if i == 11 else 0); wd = .9 - .12*t; tw = rad(12+38*t)
                c = pol(M, r, aa, z); tg = (R3@V3((-math.sin(aa), math.cos(aa), 0)))*math.cos(tw)+(R3@UZ)*math.sin(tw); no = tg.cross(c-M@V3((0,0,z))).normalized()*.09
                G.append([c-tg*wd-no, c+tg*wd-no, c+tg*wd+no, c-tg*wd+no])
            nappe('Lame', G, mat, True, 30.)
            tour('Rivet_lame', [(.42,0), (.3,.35), (0,.4)], Z(18.0)@Matrix.Translation((6.3*math.cos(a-.01), 6.3*math.sin(a-.01), 0)), 'bronze', 5)
        for i in range(32):                                             # brosse : touffes de fil d'acier serties dans le jonc
            a = 2*math.pi*(i+.5)/32
            barre('Douille_touffe', pol(M, 5.4, a, 17.9), pol(M, 7.1, a, 17.0), .45, 'laiton_mat', 0, 4)
            for j in range(3):
                b = a+(j-1)*.05+rng.rand()*.03-.015; maillage('Crin', [pol(M, 6.9, a-.015+(j-1)*.02, 17.0), pol(M, 6.9, a+.015+(j-1)*.02, 17.0), pol(M, 13.5+rng.rand()*2, b, 15.2+rng.rand()*1.4), pol(M, 6.9, a+(j-1)*.02, 17.35)], [(0,1,2), (1,3,2), (3,0,2)], 'acier_poli' if (i+j) % 3 else 'fer_noir')

# ================= anneau du bas : moteur 24 V et réducteur deux étages, à nu sur la face arrière
M = F[5]; R3 = M.to_3x3(); S = M@Matrix.Rotation(math.pi, 4, 'Y')     # S : Z vers l'arrière
a1, a2 = rad(205), rad(100)
with pris(A[5]):
    B1, p1 = engrener(S@Matrix.Translation((0,0,13.6)), .1, 60, 12, a1); rouage('Roue_sortie_60', .1, 60, .8, S@Matrix.Translation((0,0,13.6)), 'laiton', 1., .9, 5)
    rouage('Pignon_inter_12', .1, 12, 1.0, B1@Matrix.Rotation(p1, 4, 'Z'), 'acier', -5., .3)
    lay = B1.translation; Lm = S.inverted()@lay
    R2 = S@Matrix.Translation((Lm.x, Lm.y, 12.1)); rouage('Roue_inter_60', .1, 60, .7, R2, 'laiton_mat', -5., .3, 5)
    B3, p3 = engrener(R2, .1, 60, 12, a2); rouage('Pignon_moteur_12', .1, 12, .9, B3@Matrix.Rotation(p3, 4, 'Z'), 'acier', 25., .3)
    m0 = B3.translation; zs = S.to_3x3()@UZ
    barre('Arbre_inter', lay-zs*3.4, lay+zs*1.5, .34, 'acier_poli', .05, 8); barre('Arbre_sortie', M@V3((0,0,-10)), M@V3((0,0,-15.6)), 1.0, 'acier_poli'); barre('Arbre_moteur', m0-zs*1.5, m0+zs*.9, .34, 'acier_poli', 0, 8)
    mm = tour('Moteur', arrondir([(0,-6.2), (2.2,-6.2), (2.5,-5.6), (2.5,-.9), (1.2,-.6), (.5,-.4)], .2), repere(m0, zs), 'peinture_rouge', 16)
    for z in np.linspace(-5.0, -2.0, 5): tour('Ailette', [(2.4,z-.14), (3.0,z-.1), (3.0,z+.1), (2.4,z+.14)], repere(m0, zs), 'cuivre', 16)
    pl = [(0,0), (lay-S.translation)]
    for z, mat in ((15.2, 'fer_noir'),):
        ll = S.inverted()@lay
        plaque('Pont_reducteur', [[(2.0,2.0), (-1.0,2.2), (ll.x-1.4,ll.y+.6), (ll.x-.6,ll.y-1.5), (ll.x+1.4,ll.y-1.0), (1.6,-1.8)], cercle(0,0,.7,8), cercle(ll.x,ll.y,.4,8)], .45, S@Matrix.Translation((0,0,z)), mat, .1)
        for x, y in ((1.2,1.2), (ll.x, ll.y), (.6,-1.1)):
            vis(S@V3((x,y,z+.25)), zs, .38)
        barre('Entretoise', S@V3((1.4,1.4,10.3)), S@V3((1.4,1.4,z)), .35, 'acier', .05, 6); barre('Entretoise', S@V3((.8,-1.2,10.3)), S@V3((.8,-1.2,z)), .35, 'acier', .05, 6)
    for i, t in enumerate((0, 1)): barre('Borne', pol(repere(m0, zs), 1.5, 1+i*1.6, -6.9), pol(repere(m0, zs), 1.5, 1+i*1.6, -6.0), .35, 'laiton', .05, 6)

# ================= queue pensante : debout sur son cardan derrière le dernier anneau
Q = ar(5)-V3((0, -28.0, 0)); Q.z = 42.0
pQ = pivot('queue', Q, A[5])
face = V3((.80, -.60, 0)).normalized(); af = math.atan2(face.y, face.x); TQ = Matrix.Translation(Q)
with pris(A[5]):                                                        # fourche : deux bras coudés vissés sous le dernier anneau
    for s in (1, -1):
        base = F[5]@V3((s*7.6, -1.0, -11.0)); tr = Q+V3((s*14.6, 0, 0))
        tuyau('Fourche_queue', [base, base+V3((s*3.5, 6.0, 0)), V3((s*14.6, Q.y-9, Q.z-4)), tr], 1.25, 'fer_noir', True, None, 8)
        vis(base+V3((0,0,1.4)), UZ, .6); tour('Palier_queue', arrondir([(0,-1.3), (2.3,-1.3), (2.3,1.0), (1.5,1.5), (0,1.5)], .2), repere(tr, (s,0,0)), 'bronze', 14); couronne_vis(repere(tr, (s,0,0)), 1.6, 4, .3, 1.35)
with pris(pQ):
    for s in (1, -1): barre('Tourillon_queue', Q+V3((s*11,0,0)), Q+V3((s*16.6,0,0)), .8, 'acier_poli', .1, 8)
    tour('Corps_queue', arrondir([(0,-12.5), (9.0,-12.5), (11.2,-11.6), (12,-9.5), (12,9.0), (11.2,11.2), (9.0,12.5), (0,13)], .3), TQ, 'laiton', 28)
    for z in (-9.6, 9.0): tour('Frette_queue', [(11.9,z-.7), (12.45,z-.5), (12.45,z+.5), (11.9,z+.7)], TQ, 'fer_noir', 28); rivet_c(TQ, 12.45, range(0, 360, 45), z, .45)
    # chapeau conique cabossé
    def cone(r, z, i):
        a = 2*math.pi*i/28; bos = 1-.14*math.exp(-((math.atan2(math.sin(a-2.2), math.cos(a-2.2)))/.35)**2) - .08*math.exp(-((math.atan2(math.sin(a+.7), math.cos(a+.7)))/.25)**2)
        k_ = bos if r > 9 else 1; return Q+V3((r*k_*math.cos(a), r*k_*math.sin(a), z-(1-bos)*14*(r > 15)))
    nappe('Chapeau', [[cone(r, z, i) for i in range(28)] for r, z in ((18.4,13.2), (18.6,14.0), (15.0,15.8), (10.0,18.4), (5.0,21.2), (1.4,23.4))], 'tole', True, 35.)
    nappe('Chapeau_dessous', [[cone(r, z, i) for i in range(28)][::-1] for r, z in ((18.4,13.2), (10.0,16.6), (2.0,19.0))], 'fer_noir', True, 35.)
    fil([cone(18.5, 13.6, i) for i in range(29)], .38, 'fer_noir', 5, False)
    for i in (0, 7, 14, 21): fil([cone(r, z+.15, i) for r, z in ((18.2,14.1), (10,18.4), (2,23.1))], .3, 'fer_noir', 4)
    tour('Epi', arrondir([(2.0,22.9), (2.2,23.8), (.9,24.4), (.9,25.6), (1.6,26.2), (1.2,27.2), (0,27.5)], .15), TQ, 'laiton_mat', 12)
    for a in (.6, 2.7, 4.8): barre('Tige_chapeau', pol(TQ, 8, a, 11.8), pol(TQ, 8.6, a, 19.8), .5, 'acier', 0, 6)
    # le hublot : verre épais, régulateur visible derrière
    H = repere(Q+face*11.2+V3((0,0,2.6)), face)
    tour('Puits', [(4.5,-.4), (4.3,1.1), (3.9,1.3)], H, 'laiton_mat', 24)
    tour('Fond_hublot', [(3.9,.75), (0,.75)], H, 'trou', 24); tour('Lueur_hublot', [(3.45,.8), (0,.85)], H, 'braise', 20)['intensite'] = 1.1
    tour('Bride_hublot', arrondir([(3.55,1.1), (4.9,1.1), (5.0,1.7), (4.4,2.3), (3.6,2.3), (3.3,1.9), (3.55,1.1)], .15), H, 'laiton', 28); rivet_c(H, 4.25, range(12, 372, 45), 2.25, .45, 'acier')
    bal = oscillant(tour('Balancier', [(2.05,1.0), (2.75,1.0), (2.75,1.45), (2.05,1.45), (2.05,1.0)], H, 'fer_noir', 18), 1.3, 2.5)   # tic-tac : la pupille bat
    with pris(bal):
        tour('Pupille', [(1.15,1.0), (1.15,1.5), (.6,1.75), (0,1.8)], H, 'fer_noir', 12)
        for i in range(3): a = i*2.094; barre('Bras_balancier', H@V3((0,0,1.2)), H@V3((2.2*math.cos(a), 2.2*math.sin(a), 1.2)), .28, 'fer_noir', 0, 4)
    barre('Axe_balancier', H@V3((0,0,.5)), H@V3((0,0,1.95)), .3, 'acier_poli')
    tour('Verre_hublot', [(3.45*math.sin(t), 1.9+1.1*math.cos(t)) for t in np.linspace(1.57, 0, 6)], H, 'verre', 24)
    # niveau d'eau de la réserve et bouchon
    na = af+rad(118); p0 = pol(TQ, 13.2, na, -6); p1 = pol(TQ, 13.2, na, 5)
    barre('Tube_niveau', p0, p1, .75, 'verre', .05, 10); barre('Eau', p0, p0.lerp(p1, .55), .5, 'verre_ambre', 0, 8)
    for p, z in ((p0, -6), (p1, 5)): barre('Raccord_niveau', pol(TQ, 11.8, na, z), p, .9, 'laiton', .08, 8)
    robinet(pol(TQ, 14.0, af-rad(125), -3), UZ, V3((math.cos(af-rad(125)), math.sin(af-rad(125)), 0)), .55)
    conduite([pol(TQ, 11.6, af-rad(125), -10), pol(TQ, 14.0, af-rad(125), -6.5), pol(TQ, 14.0, af-rad(125), 2), pol(TQ, 11.6, af-rad(125), 7)], .5, 'cuivre')
    lampe_h = Q+face*16.5+V3((0,0,2.6))
    # ouïes derrière les volets
    for i in (-1, 0, 1):
        a = af+i*rad(41)
        secteur('Ouie', TQ, 11.8, 12.12, math.degrees(a)-15, math.degrees(a)+15, -7.6, -4.0, 'trou', 4, False)
        for z in (-6.8, -5.4): secteur('Lamelle', TQ, 12.0, 12.35, math.degrees(a)-15, math.degrees(a)+15, z-.18, z+.18, 'cuivre', 4, False)
    plaque_id(pol(TQ, 12.03, af-rad(70), 2.5), V3((math.cos(af-rad(70)), math.sin(af-rad(70)), 0)), [('QUATRE-SUIES', .9)], 8.0, 2.6)
# paupière : la visière à suie, sur charnière au-dessus du hublot ; elle tombe quand il a peur ou froid
ft = V3((-face.y, face.x, 0)); oe = Q+face*11.2+V3((0,0,2.6))
pt = lambda r, a, z: oe+ft*(r*math.cos(rad(a)))+UZ*(r*math.sin(rad(a)))+face*z
pP = pivot('paupiere', pt(5.0, 90, 1.4), pQ, ft, face)
with pris(pP):
    nappe('Paupiere', [[pt(r, a, z) for a in np.linspace(12, 168, 11)] for r, z in ((5.2,1.6), (5.9,3.2), (5.6,4.2), (4.2,4.4))], 'tole_rouillee', False, 40.)
    fil([pt(4.2, a, 4.4) for a in np.linspace(12, 168, 11)], .34, 'laiton', 5, False)
    barre('Charniere_paupiere', pt(5.0,90,1.4)-ft*3.2, pt(5.0,90,1.4)+ft*3.2, .5, 'acier', 0, 6)
with pris(pQ):
    for s_ in (-3.0, 3.0): barre('Oreille_paupiere', oe+ft*s_+UZ*5.0-face*.4, oe+ft*s_+UZ*5.0+face*1.5, .55, 'fer_noir', 0, 5)

# rouage du régulateur, à nu sur le flanc : il prend le tic-tac et mène l'arbre des volets (module 2, 40/12 puis 30/12)
gm = V3((math.cos(af+rad(80)), math.sin(af+rad(80)), 0)); gt = V3((-gm.y, gm.x, 0))
GR = base3(Q+gm*12.7+V3((0,0,4.0)), gt, gm); GT = lambda x, y, z: GR@Matrix.Translation((x, y, z))
with pris(pQ):
    plaque('Platine_regulateur', [[(-6.6,-1.8), (-4.4,-3.9), (.6,-2.6), (1.6,-5.4), (4.6,-5.4), (6.4,-.8), (6.4,2.4), (3.6,4.2), (-2.2,4.8), (-6.6,2.6)]], .5, GR, 'fer_noir', .12)
    for x, y in ((-5.2,-1.6), (5.0,2.0), (3.0,-4.4)):
        barre('Plot_platine', GR@V3((x, y, -2.6)), GR@V3((x, y, 0)), .55, 'acier', 0, 6); vis(GR@V3((x, y, .35)), gm, .42, rondelle=False)
    rouage('Roue_barillet_40', .2, 40, .8, GT(-2.2, .4, .95), 'laiton', -.1, .45, 5)
    B1_, q1 = engrener(GT(-2.2, .4, .95), .2, 40, 12, 0.); rouage('Pignon_regul_12', .2, 12, 1.05, B1_@Matrix.Rotation(q1, 4, 'Z'), 'acier', 1/3, .45)
    R30 = GT(3.0, .4, 1.8); rouage('Roue_regul_30', .2, 30, .7, R30, 'laiton', 1/3, .45, 4)
    B2_, q2 = engrener(R30, .2, 30, 12, rad(-90)); rouage('Pignon_volets_12', .2, 12, .9, B2_@Matrix.Rotation(q2, 4, 'Z'), 'acier', -5/6, .45)
    for x, y, z in ((-2.2,.4,2.0), (3.0,.4,3.0), (3.0,-3.8,2.9)):
        barre('Axe_regul', GR@V3((x, y, 0)), GR@V3((x, y, z)), .46, 'acier_poli', 0, 8)

VOLETS = []
for i in (-1, 0, 1):
    a = af+i*rad(41); n = V3((math.cos(a), math.sin(a), 0)); t = V3((-n.y, n.x, 0)); h = Q+n*12.75+V3((0,0,-3.1))
    v = pivot(f'volet_{i+2}', h, pQ, t, n); VOLETS.append(v)
    for sx in (-3.9, 3.9):
        with pris(pQ): barre('Oreille_volet', Q+t*sx+n*11.0+V3((0,0,-3.1)), h+t*sx+n*.3, .6, 'fer_noir')
    with pris(v):
        Mv = base3(h+n*.35+V3((0,0,-2.5)), t, n)
        plaque('Volet', [rectangle(7.4, 4.8, 1.3)], .4, Mv, 'laiton_mat' if i else 'peinture_rouge', .12)
        barre('Charniere', h-t*3.8+n*.2, h+t*3.8+n*.2, .42, 'acier', .05, 8)
        for sx in (-2.6, 2.6): vis(Mv@V3((sx, -1.2, .2)), n, .3, 'acier', 'carree', False)
        barre('Nervure', Mv@V3((-2.4,.2,.25)), Mv@V3((2.4,.2,.25)), .28, 'laiton', .05, 6)

# ================= seau et caisse, pendus sous la queue
pS = pivot('seau', Q+V3((0,0,-13.5)), pQ, UX)
S0 = Matrix.Translation((Q.x, Q.y, 0))
with pris(pQ): tour('Rotule', arrondir([(0,-15.0), (2.4,-14.6), (2.4,-13.0), (3.6,-12.4), (3.6,-12.0)], .3), TQ, 'bronze', 16)
with pris(pS):
    zr = 23.0
    for a in (.5, 2.6, 4.7):
        fil([Q+V3((0,0,-14.2)), pol(S0, 9, a, 26.5), pol(S0, 17.2, a, zr)], .7, 'fer_noir', 6, False)
        vis(pol(S0, 18.0, a, zr-2), V3((math.cos(a), math.sin(a), 0)), .7)
    barre('Axe_seau', Q+V3((0,0,-16.5)), Q+V3((0,0,-13.8)), 1.1, 'acier_poli', .1, 8)
    # seau : parois de tôle à joint, fenêtre découpée sur la caisse
    afd = math.degrees(af)
    secteur('Seau', S0, 17.6, 18.1, afd+38, afd+322, 2.0, zr, 'tole', 30)
    secteur('Seau', S0, 17.6, 18.1, afd-38, afd+38, 2.0, 7.0, 'tole', 8); secteur('Seau', S0, 17.6, 18.1, afd-38, afd+38, 19.0, zr, 'tole', 8)
    for z, mat in ((2.4, 'fer_noir'), (zr-.2, 'laiton_mat')): tour('Cercle_seau', [(17.4,z-.9), (18.7,z-.6), (18.7,z+.6), (17.4,z+.9), (17.4,z-.9)], S0, mat, 30)
    tour('Fond_seau', [(0,2.2), (17.8,2.0), (17.8,3.0), (0,3.2)], S0, 'fer_noir', 32)
    tour('Patin', [(12.0,2.4), (12.6,0), (14.4,0), (15.0,2.4)], S0, 'acier', 32)
    rivet_c(S0, 18.55, range(0, 360, 30), 2.4, .55, 'acier'); rivet_c(S0, 18.55, range(15, 375, 30), zr-.2, .55)
    for d_ in (-38, 38):
        for z in (7.0, 11, 15, 19.0): rivet_c(S0, 18.15, [afd+d_+(4 if d_ > 0 else -4)], z, .42)
    rivet_c(S0, 18.15, [afd+150+0]*1, 12, .5)
    for z in (5, 8.5, 12, 15.5, 19): rivet_c(S0, 18.12, [afd+164], z, .42)
    # pièce rapportée, d'une autre tôle
    secteur('Rustine', S0, 18.0, 18.45, afd-105, afd-62, 6.5, 17.5, 'cuivre', 7)
    for z in (7.6, 16.4): rivet_c(S0, 18.45, np.linspace(afd-101, afd-66, 4), z, .45, 'acier')
    # la caisse : 33 x 14 x 23, vingt éléments nickel-fer
    K = base3(V3((Q.x, Q.y, 14.5))+face*1.5, V3((face.y, -face.x, 0)), UZ)
    boite('Caisse', (0,0,-1.0), (30, 14, 18.5), 'peinture_verte', .8, K)
    for i in range(7):
        x = -10.8+i*3.6
        boite('Element', (x, 7.1, -1.5), (3.0, .6, 14), 'acier', .2, K); barre('Bouchon', K@V3((x, 7.3, 5.6)), K@V3((x, 8.2, 5.6)), .8, 'porcelaine', .1, 8)
        for y in (-3.2, 3.2): barre('Borne_elem', K@V3((x, y, 8.2)), K@V3((x, y, 9.8)), .65, 'laiton', .08, 8)
    for y, d_ in ((-3.2, 0), (3.2, 1)):
        for i in range(d_, 6, 2): boite('Barrette', (-9.0+i*3.6, y, 9.6), (4.6, 1.4, .45), 'cuivre', .1, K)
    plaque_id(K@V3((0, 7.42, -5.0)), K.to_3x3()@UY, [('CAISSE 8814', 1.2)], 17, 3.6)
    flexible(pas=2.4, pts=[K@V3((-10.8, 3.2, 9.8)), K@V3((-12, 4, 14.5)), Q+V3((-face.x*3, -face.y*3, -15))+face*12+V3((0,0,.5)), pol(TQ, 13.6, af+rad(158), -8), pol(TQ, 12.0, af+rad(158), -4)], r=.7)
    # sac de goupilles : quatre de rechange sur leur fil
    g0 = pol(S0, 18.3, af-rad(50), zr)
    for i in range(4):
        p = g0+V3((0,0,-2.6))+V3((-face.y, face.x, 0))*(i*1.3-2)
        fil([p+V3((0,0,2.4)), p, p+V3((0,0,-2.4))], .24, 'acier_poli', 5); fil([p+V3((0,0,2.0))+V3((math.cos(a)*.7, 0, math.sin(a)*.7)) for a in np.linspace(0, 6.3, 9)], .15, 'laiton', 4, False)
    fil([g0+V3((-face.y, face.x, 0))*s+V3((0,0,z)) for s, z in ((-3.4,1.4), (-2.6,-.3), (2.6,-.3), (3.4,1.4))], .24, 'acier')
# câble moteur : de la queue au dernier anneau
with pris(A[5]):
    m0l = F[5]@V3((-3.0, -3.0, -16.5))
    flexible([pol(TQ, 12.0, rad(225), 6), pol(TQ, 17, rad(232), 1), V3((-7, Q.y-17, 29)), m0l], .6, pas=2.2)

# ================= usure : suie tassée
rng = np.random.RandomState(3)
def suie(P, N, r):
    Ms = repere(P, N); n = 9; V = [pol(Ms, r*(.55+rng.rand()*.7), 2*math.pi*i/n, 0) for i in range(n)]+[Ms@V3((0,0,r*.16))]
    maillage('Suie', V, [(i, (i+1) % n, n) for i in range(n)], 'charbon', lisse=80.)
for k in R6:
    with pris(A[k]):
        for i in range(6):
            a = rad(rng.choice([72, 108, 195, 228, 312, 348])+rng.rand()*6); z = rng.choice([-8.6, 8.6, -7, 7])+rng.rand()-.5
            suie(pol(F[k], 9.56, a, z), F[k].to_3x3()@V3((math.cos(a), math.sin(a), 0)), .8+rng.rand()*1.1+(1.0 if k == 0 else 0))
with pris(pQ):
    for i in range(14):
        a = rng.rand()*6.28; r = 5+rng.rand()*11; z = float(np.interp(r, [1.4, 5, 10, 15, 18.6], [23.4, 21.2, 18.4, 15.8, 14.0]))
        suie(Q+V3((r*math.cos(a), r*math.sin(a), z-.2)), V3((.5*math.cos(a), .5*math.sin(a), 1)), 1.4+rng.rand()*2.4)

# ================= lampes, émetteurs, ancres
lampe(Q+face*15+V3((0,0,2.6)), 22, (1., .55, .2), 2.5, parent=pQ, groupe='signal')
vapeur(F[0]@V3((0, 26, 20)), D[0], .5, .25, .5, 'suie', 1.0, parent=A[0])
vapeur(Q+face*13.5+V3((0,0,-6)), face, .25, .1, .2, 'chaleur', parent=pQ)
vapeur(ar(2)-D[2]*3+V3((0,0,-2.5)), (0,0,-1), .15, .02, .4, 'goutte', .5, parent=A[2])
vapeur(F[3]@V3((0, 28, -4)), UZ, .12, .15, .2, 'suie', .3, parent=A[3])
ancre('regard', Q+face*14.8+V3((0,0,2.6)), face, parent=pQ)
ancre('prise_courant', Q+V3((0,0,-28))+face*19, face, parent=pS)
ancre('interaction', F[0]@V3((0, 0, 37.5)), D[0], parent=A[0], action='repecher')
ancre('interaction', Q+face*20+V3((0,0,-26)), face, parent=pS, action='changer_caisse')

# ================= cycles
ZERO = [0]*6
def _pose(haut, pitch, yaw, off, dz, rq, seau, vol, gr, leve, paup):
    neutre(); bpy.context.view_layer.update()
    Cn, Dn = chaine_pose(pitch, yaw, off, dz, leve)
    for k in (3, 2, 1, 0, 4, 5): orienter(A[k], C[k], C[k]+D[k], Cn[k], Cn[k]+Dn[k])
    bpy.context.view_layer.update()
    q = Q+(Cn[5]-Dn[5]*DEMI)-ar(5); q = q+V3((0,0,haut-leve[5])); orienter(pQ, Q, Q+UZ, q, q+V3((math.sin(rad(rq))*.6, math.sin(rad(rq)), math.cos(rad(rq)))))
    tourner(pS, x=seau); tourner(pP, z=paup)
    for v, a in zip(VOLETS, vol): tourner(v, y=0, z=0, x=0) if not a else tourner(v, z=-a)
    for i, (k, g) in enumerate(GRIFFES):
        a = gr(k, i % 3) if gr else 0.
        tourner(g, z=a)
    bpy.context.view_layer.update()
def pose(pitch=PITCH, yaw=ZERO, off=ZERO, dz=0., rq=0., seau=0., vol=(0,0,0), gr=None, leve=(0,)*6, paup=0.):
    a_ = (pitch, yaw, off, dz, rq, seau, vol, gr, leve, paup); _pose(0., *a_)
    bas = min((o.matrix_world@V3(c)).z for o in bpy.data.objects if o.name.startswith('Patin') for c in o.bound_box)
    if bas < -.05: _pose(-bas, *a_)                                     # le seau ne s'enfonce jamais : la queue le porte
def saut(t, t0, d):
    u = (t-t0) % 1.; return math.sin(math.pi*u/d)**2 if u < d else 0.
def marche(t):
    off = []; leve = []
    for k in R6:
        u = min(1., max(0., t*6-k)); off.append(3.5*(lisse_(u)-t)); d_ = (t*6-k-.5+3) % 6-3; leve.append(7.5*(1, 1, 1, 1, .8, .3)[k]*math.cos(math.pi*d_/6)**2)   # une bosse large qui descend le corps, sans ouvrir les soufflets
    def gr(k, j):
        u = (t-k/6.) % 1.                                              # la came tire le câble avant la translation, le lâche après
        if u < 1/6.+.06: return 50.
        if u > 1-4/24.: return 50.*lisse_((u-(1-4/24.))*6)
        if u < 1/6.+.14: return 50.*(1-lisse_((u-1/6.-.06)/.08))
        return 0.
    s = math.sin(2*math.pi*t)
    pose([PITCH[0]+2*s, PITCH[1]+1*onde(t,1,.2)]+PITCH[2:], [3*onde(t), 1.5*onde(t,1,.15), 0, 0, 0, 0], off, rq=2.5*onde(t,2), seau=3*onde(t,1,.3), gr=gr, leve=leve, vol=(14*max(0, onde(t,2)), 14*max(0, onde(t,2,.33)), 14*max(0, onde(t,2,.66))), paup=10+6*onde(t,2))
def repos(t):
    w = onde(t)
    def gr(k, j):                                                       # il fait claquer ses griffes à vide, une par une : tac tac tac
        if k == 0: return 24*saut(t, .08+j*.07, .06)
        if k == 1: return 24*saut(t, .58+j*.07, .06)
        return 0.
    pose([PITCH[0]+7*w, PITCH[1]+3.5*onde(t,1,-.08), PITCH[2]+1.2*onde(t,1,-.16), 0, 0, PITCH[5]+1.2*onde(t,2)], [13*onde(t,1,.25), 6*onde(t,1,.17), 0, 0, 0, 0], rq=3*onde(t,1,.4), seau=2*onde(t,1,.6), gr=gr,
         vol=(8+10*saut(t,.3,.2), 6+22*saut(t,.36,.2), 8+10*saut(t,.42,.2)), paup=4*w+48*saut(t,.72,.07)+48*saut(t,.82,.07))
def travail(t):
    up = .5-.5*math.cos(4*math.pi*t)                                    # deux coups de tête par balayage, l'onde sur place
    off = [1.75*math.sin(2*math.pi*(3*t-k/6.)) for k in R6]
    def gr(k, j): return 14*max(0, math.sin(2*math.pi*(3*t-k/6.+.2))) if k > 1 else 8*up
    pose([PITCH[0]+10+14*up, PITCH[1]+6+10*up, PITCH[2]+4*up, 0, 0, PITCH[5]], [24*onde(t), 12*onde(t,1,-.06), 3*onde(t,1,-.12), 0, 0, 0], off, rq=2*onde(t,3), seau=4*onde(t,3,.2), gr=gr, vol=(14+8*onde(t,3), 14+8*onde(t,3,.33), 14+8*onde(t,3,.66)), paup=20+4*onde(t,3))
def peur(t):
    tr = math.sin(2*math.pi*11*t)
    pose([20+tr*.8, 11, 3, 0, 0, PITCH[5]], [tr*1.2, 0, 0, 0, 0, -tr*.6], [-2.5, -1.5, -.5, 0, .5, 1.5], rq=1.5*tr, gr=lambda k, j: -7+4*math.sin(2*math.pi*(11*t+(k+j)*.23)) if k < 3 else 3*tr, vol=(-1, -1, -1), paup=44+3*tr)
def froid(t):
    w = onde(t)
    pose([30+1.5*w, 17+w, 4, 0, 0, PITCH[5]], [62, 40, 18, 0, -6, -14], rq=4+w, gr=lambda k, j: 17., vol=(0, 0, 3), paup=36+4*w)
cycle('repos', 4.5, repos)
cycle('marche', 1.0, marche, avance=.035)
cycle('travail', 3.0, travail)
cycle('peur', 1.0, peur)
cycle('froid', 6.0, froid)
exporter(dict(titre='Ramoneur annelé', resume='Six anneaux à griffes autobloquantes qui montent les conduits de fumée ; son esprit est à la queue.', fiche='docs/bestiaire/rampants/ramoneur-annele.md', metier='ramonage'), taille=(56, 0, 0))
