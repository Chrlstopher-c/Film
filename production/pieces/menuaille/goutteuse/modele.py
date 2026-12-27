"""Goutteuse (ECL-SAUV-06), buveuse de condensat : petite brouette couronnée d'une roue à dix godets.
L'eau tombe dans un entonnoir sur col de cygne qui cherche l'aplomb, coule sur la roue ; la roue porte un pignon de 12 en prise avec
une roue de 60 (module 0,5 mm, entraxe 18 mm) qui remonte le barillet ; un cliquet retient chaque godet. Quand la goutte tarit, le
tambour du barillet se déroule : courroie de fil d'acier vers l'essieu arrière, étoile et ancre pour régler l'avance."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('goutteuse', 'menuaille')
rad = math.radians

# ---------------- petites formes économes
def baton(nom, a, b, r, mat, n=5, bouts=2, r1=None):
    a, b = V3(a), V3(b); L = (b-a).length; r1 = r if r1 is None else r1
    if r < .45: n = min(n, 5)
    if r < .2: n = 4
    return tour(nom, ([(0,0)] if bouts > 1 else [])+[(r,0), (r1,L)]+([(0,L)] if bouts else []), repere(a, b-a), mat, n)
def fil(nom, pts, r, mat, doux=True, n=4, rayons=None, k=0):
    if doux:
        k = k or max(len(pts)*2-1, 5); 
        if rayons is not None: rayons = np.interp(np.linspace(0,1,k), np.linspace(0,1,len(rayons)), rayons)
        pts = lissage(pts, k)
    return tuyau(nom, pts, r, mat, False, rayons, 3 if r < .185 else n, False)
def clou(P, N, r, mat='bronze', nom='Rivets'):
    V = []; F = []
    for p, n in zip(P, N):
        M_ = repere(p, n); c = len(V); V += [tuple(M_@V3(q)) for q in ((r,0,-r*.15), (0,r,-r*.15), (-r,0,-r*.15), (0,-r,-r*.15), (0,0,r*.75))]; F += [(c+i, c+(i+1) % 4, c+4) for i in range(4)]
    return maillage(nom, V, F, mat, lisse=80.)
def ecaille(p, n, r, mat, graine, nom='Tartre', h=.1):
    """écaille irrégulière posée à plat, bombée"""
    g = np.random.default_rng(graine); M_ = repere(V3(p)-V3(n).normalized()*.018, n, g.uniform(0, 6)); k = 4
    V = [tuple(M_@V3((r*g.uniform(.5,1.2)*math.cos(i*6.283/k), r*g.uniform(.5,1.2)*math.sin(i*6.283/k), 0))) for i in range(k)]+[tuple(M_@V3((0,0,h)))]
    return maillage(nom, V, [(i, (i+1) % k, k) for i in range(k)], mat, lisse=20.)
def rouage(nom, m, z, ep, Mx, mat, ri=0., bras=0, moyeu=.1, larg=.11):
    """roue dentée allégée à deux faces, inscrite au registre de contrôle (mouvement donné par les cycles)"""
    rp = m*z/2; p = 2*math.pi/z; rr = rp-1.16*m; q_ = 3 if ri else 4; n = q_*z
    V = [(r*math.cos(a), r*math.sin(a), h) for h in (ep/2, -ep/2) for i in range(z) for r, a in zip((rr, rp+m, rr) if ri else (rr, rp+m, rp+m, rr), p*(i+np.array((-.3,0,.3) if ri else (-.3,-.13,.13,.3))))]; F = []
    for i in range(z):
        b = q_*i; F += [tuple(range(b, b+q_))]+([] if ri else [(n+b+3, n+b+2, n+b+1, n+b)])+[(b+k, n+b+k, n+(b+k+1) % n, (b+k+1) % n) for k in range(q_-1 if ri else q_)]
    k = 12 if ri else 8
    for h, inv in ((ep/2, False), (-ep/2, True)):
        c = len(V); V += [(r*math.cos(2*math.pi*j/k), r*math.sin(2*math.pi*j/k), h) for r in ((rr+.01,) if not ri else (rr+.01, ri)) for j in range(k)]
        f = [(c+j, c+(j+1) % k, c+k+(j+1) % k, c+k+j) for j in range(k)] if ri else [tuple(range(c, c+k))]
        F += [q[::-1] for q in f] if inv else f
    if ri:
        c = len(V); V += [(ri*math.cos(2*math.pi*j/k), ri*math.sin(2*math.pi*j/k), h) for h in (ep/2, -ep/2) for j in range(k)]; F += [(c+j, c+k+j, c+k+(j+1) % k, c+(j+1) % k) for j in range(k)]
    for j in range(bras):
        a = 2*math.pi*j/bras; u = V3((math.cos(a), math.sin(a), 0)); w = V3((-u.y, u.x, 0))
        for h, o_ in ((ep*.3, 1), (-ep*.3, -1)):
            c = len(V); V += [tuple(u*r+w*larg*s+UZ*h) for r in (moyeu*.7, ri+.01) for s in (1,-1)]; F += [(c, c+2, c+3, c+1)[::o_]]
    o = maillage(nom, V, F, mat, lisse=35.); o.matrix_world = Mx; ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0., M=Mx.copy()))
    if ri: tour('Moyeu', [(0,-ep*.9), (moyeu,-ep*.7), (moyeu,ep*.9), (0,ep*1.2)], Mx, 'bronze', 10)
    return o
def anneau(nom, centre, axe, R0, lr, ep, mat, n=20):
    tour(nom, [(R0-lr,-ep/2), (R0,-ep/2), (R0,ep/2), (R0-lr,ep/2), (R0-lr,-ep/2)], repere(centre, axe), mat, n)
def cuve(nom, prof, x0, x1, mat, ep=.07):
    """tôle pliée de profil ouvert prof [(y, z)...], large de x0 à x1, avec deux joues ; les deux faces existent"""
    k = len(prof); V = [(x, y, z) for x in (x0, x1) for y, z in prof]; F = [(i, i+1, k+i+1, k+i) for i in range(k-1)]+[tuple(range(k)), tuple(range(2*k-1, k-1, -1))]
    return maillage(nom, V, F+[f[::-1] for f in F], mat, lisse=30.)
def pave(nom, c, d, mat):
    x, y, z = [v/2 for v in d]; V = [(c[0]+i*x, c[1]+j*y, c[2]+k*z) for k in (-1,1) for j in (-1,1) for i in (-1,1)]
    return maillage(nom, V, [(0,2,3,1), (4,5,7,6), (0,1,5,4), (2,6,7,3), (0,4,6,2), (1,3,7,5)], mat, lisse=20.)
def echelle(p, s, d=(0,0,0)):
    p.matrix_local = Matrix.Translation(V3(d))@Matrix([list(r) for r in p['repos']])@Matrix.Scale(max(s, .001), 4)

C = pivot('corps', (0, .5, 2.4))
RY, RZ = .5, 12.5                       # arbre de la roue
BZ = RZ-1.8                             # arbre du barillet : entraxe 18 mm
YA, ZA = 4.6, 1.15                      # essieu arrière
YF, RF = -5.0, 1.15/1.2                 # galet avant

# ================ châssis bas : auge de cuivre qui reçoit les éclaboussures
with pris(C):
    XS = [(-3.7, 1.15, 2.35, 3.45), (-2.4, 2.35, 1.85, 3.45), (1.2, 2.8, 1.75, 3.35), (4.1, 2.75, 1.8, 3.4), (5.3, 2.2, 2.2, 3.6)]   # y, demi-largeur, fond, bord
    def sect(y, w, zf, zb): return [(-w, y, zb), (-w*.93, y, zf+.45), (-w*.66, y, zf), (w*.66, y, zf), (w*.93, y, zf+.45), (w, y, zb)]
    def auge(nom, L, mat, haut):
        V = [p for s in L for p in s]; k = len(L[0]); F = []
        for i in range(len(L)-1):
            for j in range(k-1): q = (i*k+j, i*k+j+1, (i+1)*k+j+1, (i+1)*k+j); F.append(q if haut else q[::-1])
        for i, inv in ((0, True), (len(L)-1, False)):
            f = tuple(i*k+j for j in range(k)); F.append(f[::-1] if (inv != haut) else f)
        maillage(nom, V, F, mat, lisse=42.)
    auge('Auge', [sect(*s) for s in XS], 'cuivre', False)
    auge('Auge_interieur', [sect(y*.97, w-.13, zf+.13, zb) for y, w, zf, zb in XS], 'cuivre', True)
    for s in (1,-1):
        fil('Ourlet', [(s*w, y, zb+.02) for y, w, zf, zb in XS], .14, 'laiton' if s > 0 else 'bronze', False, 5)
        P = [(s*(w-.02), y, zb-.3) for y, w, zf, zb in XS[1:4]]; clou(P, [V3((s,0,.1))]*3, .12)
    fil('Ourlet_av', [(-1.15,-3.7,3.47), (0,-3.95,3.5), (1.15,-3.7,3.47)], .13, 'laiton', False, 4)
    fil('Ourlet_ar', [(-2.2,5.3,3.62), (2.2,5.3,3.62)], .13, 'laiton', False, 4)
    # caillebotis au fond et bonde qui goutte
    for y in (-1.3,.7,2.7): baton('Barreau', (-2.75,y,2.62), (2.75,y,2.62), .09, 'fer_noir', 5, 0)
    fil('Bonde', [(-2.3,3.3,2.0), (-3.0,3.3,1.75), (-3.05,3.3,1.25)], .17, 'cuivre', False, 7)
    # plaque de flanc, côté droit, et matricule à gauche
    F_ = base3((2.7,1.4,2.62), UY, UX); plaque('Plaque', [rectangle(2.5, .95, .12)], .08, F_, 'laiton_mat', .02); texte('06·0417', F_@Matrix.Translation((0,0,.05)), .5, 'encre', .01)
    clou([F_@V3((x,0,.04)) for x in (-1.08,1.08)], [UX]*2, .09, 'acier')
    # rustine rivetée et vert-de-gris là où l'eau stagne
    Fg = base3((-2.64,-.4,2.6), -UY, -UX); plaque('Rustine', [[(-.9,-.45), (.7,-.6), (.95,.4), (-.7,.55)]], .08, Fg, 'fer_blanc', .02); clou([Fg@V3((x,y,.04)) for x, y in ((-.7,-.3), (.6,-.4), (.72,.25), (-.55,.38))], [-UX]*4, .11, 'acier')
    for i, (p, n, r) in enumerate((((-2.6,1.2,2.22), -UX, .42), ((-2.56,4.1,2.27), -UX, .25), ((2.19,-2.4,2.32), UX, .3), ((-1.45,5.31,2.22), UY, .35), ((1.45,5.3,2.22), UY, .22))): ecaille(p, n, r, 'peinture_verte', 40+i, 'Vert_de_gris')
    # brancards de brouette vers l'arrière, poignées émaillées, béquille
    for s in (1,-1):
        fil('Brancard', [(s*1.75,3.6,3.3), (s*1.85,5.4,3.75), (s*2.0,6.6,4.7), (s*2.05,7.45,4.95)], .2, 'fer_noir', True, 4, None, 6)
        baton('Poignee', (s*2.05,7.05,4.89), (s*2.06,7.95,5.0), .34, 'peinture_rouge' if s > 0 else 'email_blanc', 6)
        baton('Virole', (s*2.05,6.98,4.88), (s*2.05,7.14,4.9), .39, 'laiton', 5)
    baton('Entretoise', (-1.9,5.55,3.85), (1.9,5.55,3.85), .12, 'fer_noir', 6, 0)

# ================ deux montants fins en A, paliers, croisillon
def palier(p, r=.42, L=.5):
    p = V3(p); baton('Palier', p-V3((L/2,0,0)), p+V3((L/2,0,0)), r, 'bronze', 6)
with pris(C):
    for s in (1,-1):
        x = s*1.75
        for y0, dy in ((-2.1,-.22), (3.0,.22)):
            fil('Montant', [(x,y0,2.7), (x,y0*.55+RY*.45+dy,7.2), (x,RY+(y0-RY)*.07,RZ-.25)], .2, 'fer_noir', False, 5, [1.25,1,.9])
            pave('Semelle', (x*1.02,y0,2.85), (.55,.65,.22), 'fer_noir'); clou([(x*1.02,y0,2.96)], [UZ], .14, 'acier')
        baton('Lisse', (x,-1.25,6.4), (x,2.18,6.4), .11, 'laiton', 6, 0)
        baton('Palier', (x-.28,RY,RZ), (x+.28,RY,RZ), .46, 'bronze', 5); baton('Graisseur', (x,RY,RZ+.35), (x,RY,RZ+.85), .11, 'laiton', 5, 1)
    baton('Traverse', (-1.75,2.18,6.4), (1.75,2.18,6.4), .11, 'fer_noir', 6, 0)
    fil('Croix_a', [(-1.75,2.7,3.6), (1.75,2.2,6.3)], .08, 'acier', False, 4); fil('Croix_b', [(1.75,2.7,3.6), (-1.75,2.2,6.3)], .08, 'acier', False, 4)
    # bras qui porte le pivot bas du barillet
    fil('Console', [(1.75,1.55,7.3), (1.75,RY,BZ)], .18, 'fer_noir', False, 6); palier((1.8,RY,BZ), .34, .4)

# ================ la roue à dix godets (Ø 9 cm)
RO = pivot('roue', (0,RY,RZ), C, UX, UY)
def pol(r, phi, x=0.): return V3((x, RY+r*math.cos(phi), RZ+r*math.sin(phi)))
with pris(RO):
    baton('Arbre', (-2.8,RY,RZ), (2.62,RY,RZ), .17, 'acier_poli', 7)
    baton('Moyeu_roue', (-.95,RY,RZ), (.95,RY,RZ), .5, 'bronze', 10)
    for s in (1,-1):
        anneau('Jante', (s*1.05,RY,RZ), UX, 3.55, .34, .16, 'laiton', 16)
        for i in range(5):
            a = i*1.2566+.35+(.2 if s < 0 else 0)
            fil('Rayon', [pol(.45, a, s*.8), pol(1.9, a+.17, s*1.03), pol(3.35, a+.06, s*1.05)], .12, 'laiton', False, 4)
    for i in range(10):
        a = i*.6283+1.95
        prof = [(p.y, p.z) for p in (pol(3.3, a+.02), pol(3.95, a+.02), pol(4.5, a), pol(4.5, a-.2), pol(4.3, a-.34))]
        if i == 6:      # godet perdu : un capuchon de soupape ligaturé à sa place
            F_ = repere(pol(3.95, a-.14, -1.05), UX); tour('Capuchon', [(0,0), (.62,0), (.66,.2), (.56,.3), (.56,1.75), (.68,1.82), (.68,2.05), (.3,2.12), (.24,2.35), (0,2.38)], F_, 'fonte', 5)
            anneau('Ligature', pol(3.95, a-.14, .35), UX, .66, .14, .14, 'fer_noir', 4)
            baton('Queue', pol(3.4, a-.14, 0), pol(3.6, a-.14, 0), .2, 'fer_noir', 6)
            continue
        cuve('Godet', prof, -1.16, 1.16, 'cuivre')
        cy, cz = (sum(v)/len(prof) for v in zip(*prof))
        for s in (1,-1):      # feuillard de joue : il dessine la pelle et raidit la tôle
            V = [(s*1.13, y, z) for y, z in prof]+[(s*1.21, y+(cy-y)*.3, z+(cz-z)*.3) for y, z in prof]; k = len(prof)
            F = [(j, j+1, k+j+1, k+j)[::s] for j in range(k-1)]
            maillage('Feuillard', V, F, 'laiton', lisse=20.)
        fil('Jonc', [pol(4.3, a-.34, -1.18), pol(4.3, a-.34, 1.18)], .085, 'laiton' if i != 3 else 'fer_blanc', False)
        clou([pol(3.5, a-.04, s*1.17) for s in (1,-1)], [UX, -UX], .11, 'acier' if i % 3 else 'bronze')
        g = np.random.default_rng(i+5)
        for j in range(1):      # tartre en écailles : sur la lèvre et le fond
            f_ = .07 if j else .93; ecaille(pol(4.5, a).lerp(pol(4.5, a-.2), f_)+V3(((1 if j else -1)*1.1,0,0)), pol(1, a-.1)-pol(0, a-.1), g.uniform(.15,.3), 'pierre' if j else 'porcelaine', 100+i*3+j)
    for s, a in ((1,.9), (-1,3.8)): ecaille(pol(3.4, a, s*1.11), UX*s, .3, 'pierre', int(a*10))
# pignon de 12 sur l'arbre de roue, roue de 60 sur l'arbre du barillet
M_ = .05; MP = base3((2.34,RY,RZ), UY, UX); MG, ph = engrener(MP, M_, 12, 60, rad(-90))
with pris(RO): rouage('Pignon_12', M_, 12, .3, MP, 'acier')
BA = pivot('arbre_barillet', (2.34,RY,BZ), C, UX, UY)
with pris(BA):
    rouage('Roue_60', M_, 60, .24, MG@Matrix.Rotation(ph, 4, 'Z'), 'laiton', 1.22, 5, .34, .11)
    baton('Arbre_bar', (1.6,RY,BZ), (4.12,RY,BZ), .14, 'acier_poli', 5); baton('Carre', (4.1,RY,BZ), (4.45,RY,BZ), .17, 'acier', 5)
# tambour du barillet et poulie : libres sur l'arbre, ils tournent quand le ressort se détend
TA = pivot('tambour', (3.0,RY,BZ), C, UX, UY)
with pris(TA):
    tour('Tambour', [(0,0), (.56,0), (.64,.08), (.64,.66), (.74,.7), (.74,.8), (0,.8)], repere((2.56,RY,BZ), UX), 'fer_noir', 8)
    tour('Gorge', [(.5,3.5), (.86,3.52), (.7,3.66), (.7,3.84), (.86,3.98), (.5,4.0)], repere((0,RY,BZ), UX), 'bronze', 10)
    for i in range(5):
        a = i*1.2566; fil('Rai', [(3.75,RY,BZ), (3.75,RY+.62*math.cos(a),BZ+.62*math.sin(a))], .11, 'bronze', False, 4)
# lame spirale visible sur le carré, côté dehors
sp = [(.2+.55*s, s*6.283*2.6) for s in np.linspace(0,1,11)]
with pris(C):
    fil('Spiral', [(4.06, RY+r*math.cos(a), BZ+r*math.sin(a)) for r, a in sp], .055, 'acier', False, 3)
    baton('Piton', (4.06,RY+.75*math.cos(sp[-1][1]),BZ+.75*math.sin(sp[-1][1])), (3.9,RY+1.55,BZ+.6), .08, 'acier', 4)
    fil('Bras_piton', [(3.9,RY+1.55,BZ+.6), (3.0,RY+1.75,BZ-.2), (1.8,RY+1.0,8.2)], .1, 'fer_noir', False, 4)

# ================ cliquet de retenue (un clic par godet), côté gauche
CQ = pivot('rochet', (-2.45,RY,RZ), C, UX, UY)
with pris(CQ):
    rq = [p for i in range(10) for p in ((1.12, i*.6283), (.82, i*.6283+.05))]
    V = [(x, RY+r*math.cos(a), RZ+r*math.sin(a)) for x in (-2.34,-2.62) for r, a in rq]
    maillage('Rochet_10', V, [tuple(range(19,-1,-1)), tuple(range(20,40))]+[(i, (i+1) % 20, 20+(i+1) % 20, 20+i) for i in range(20)], 'acier', lisse=20.)
    clou([(-2.62, RY, RZ)], [-UX], .3, 'bronze')
CL = pivot('cliquet', (-2.48,RY+1.75,RZ+.55), C, UX, UY)
with pris(CL):
    Fc = base3((-2.48,0,0), UY, UX)
    plaque('Cliquet', [[(RY+1.9,RZ+.8), (RY+1.55,RZ+.85), (RY+.2,RZ+1.2), (RY+.1,RZ+.98), (RY+1.6,RZ+.35), (RY+1.95,RZ+.45)]], .22, Fc, 'acier_poli', .03)
    baton('Axe_cliquet', (-2.7,RY+1.75,RZ+.57), (-2.2,RY+1.75,RZ+.57), .17, 'bronze', 8)
with pris(C):
    fil('Patte_cliquet', [(-1.75,1.25,9.4), (-2.0,2.2,11.2), (-2.2,RY+1.75,RZ+.55)], .14, 'fer_noir', False, 5)
    fil('Ressort_clic', [(-1.95,2.0,11.0), (-2.48,RY+2.25,RZ-.3), (-2.48,RY+2.25,RZ+1.25), (-2.48,RY+1.55,RZ+1.6), (-2.48,RY+1.0,RZ+1.1)], .055, 'acier', True, 4)

# ================ galets : deux à l'arrière sur essieu, un en fourche à l'avant
def galet(x, y, z, r, larg, mat):
    tour('Bandage', [(r-.34,-larg/2), (r,-larg/2+.12), (r,larg/2-.12), (r-.34,larg/2), (r-.34,-larg/2)], repere((x,y,z), UX), mat, 10)
    baton('Moyeu_galet', (x-larg*.62,y,z), (x+larg*.62,y,z), .26, 'laiton', 5)
    for i in range(5): a = i*1.2566+.2; fil('Rai_galet', [(x,y,z), (x, y+(r-.12)*math.cos(a), z+(r-.12)*math.sin(a))], .11, 'bronze', False, 4)
ES = pivot('essieu', (0,YA,ZA), C, UX, UY)
with pris(ES):
    baton('Essieu', (-4.75,YA,ZA), (5.05,YA,ZA), .14, 'acier', 6)
    galet(4.55, YA, ZA, 1.15, .75, 'fer_noir'); galet(-4.4, YA, ZA, 1.15, .75, 'bronze')
    clou([(5.0,YA,ZA)], [UX], .25, 'acier')
    tour('Poulie', [(0,3.55), (.42,3.57), (.27,3.68), (.27,3.82), (.42,3.93), (0,3.95)], repere((0,YA,ZA), UX), 'laiton', 9)
    # étoile d'échappement, dix pointes : elle règle l'avance
    st = [p for i in range(10) for p in ((1.0, i*.6283), (.55, i*.6283+.2))]
    V = [(x, YA+r*math.cos(a), ZA+r*math.sin(a)) for x in (-3.38,-3.56) for r, a in st]
    maillage('Etoile', V, [tuple(range(19,-1,-1)), tuple(range(20,40))]+[(i, (i+1) % 20, 20+(i+1) % 20, 20+i) for i in range(20)], 'laiton', lisse=20.)
with pris(C):
    for s in (1,-1):
        fil('Chaise', [(s*2.55,3.3,2.1), (s*2.95,YA,ZA)], .2, 'fer_noir', False, 6); fil('Chaise2', [(s*2.3,5.2,2.35), (s*2.95,YA,ZA)], .14, 'fer_noir', False, 5); palier((s*2.95,YA,ZA), .34, .34)
    # courroie de fil : deux brins tangents et les enroulements
    A, B, ra, rb = V3((0,RY,BZ)), V3((0,YA,ZA)), .75, .3
    u = (B-A).normalized(); d = (B-A).length; c = (ra-rb)/d; s_ = math.sqrt(1-c*c); n1 = V3((0,-u.z,u.y)); n1 = n1 if n1.y > 0 else -n1
    pts = []
    for sg in (1,-1):
        nn = u*c+n1*sg*s_
        pts.append((A+nn*ra, B+nn*rb, nn))
    for a, b, nn in pts: fil('Courroie', [V3((3.75,0,0))+a, V3((3.75,0,0))+b], .085, 'acier', False, 4)
    for centre, r, sens in ((A, ra, -1), (B, rb, 1)):
        a1 = math.atan2(pts[0][2].z, pts[0][2].y); a2 = math.atan2(pts[1][2].z, pts[1][2].y); m = math.atan2((u*sens).z, (u*sens).y)
        d1 = (a1-m+math.pi) % 6.283-math.pi; d2 = (a2-m+math.pi) % 6.283-math.pi
        fil('Courroie_tour', [V3((3.75, centre.y+r*math.cos(m+t), centre.z+r*math.sin(m+t))) for t in np.linspace(d1, d2, 6)], .085, 'acier', False, 4)
AN = pivot('ancre_ech', (-3.47,3.45,2.75), C, UX, UY)
with pris(AN):
    plaque('Ancre_ech', [[(3.3,2.95), (3.6,2.95), (4.5,2.5), (4.55,2.0), (4.3,2.05), (4.2,2.35), (3.55,2.6), (3.2,2.0), (2.95,2.1), (3.1,2.75)]], .16, base3((-3.47,0,0), UY, UX), 'acier_poli', .025)
    fil('Tige_mas', [(-3.47,3.4,2.9), (-3.47,3.15,4.2)], .08, 'acier', False, 4); tour('Masse', [(0,-.14), (.36,-.1), (.36,.1), (0,.14)], repere((-3.47,3.15,4.3), UX), 'bronze', 8)
with pris(C):
    baton('Axe_ancre', (-3.62,3.45,2.75), (-2.5,3.45,2.75), .14, 'acier', 6)
    pave('Patin_ancre', (-2.65,3.45,2.75), (.4,.55,.55), 'fer_noir')

FO = pivot('fourche', (0,-3.55,2.5), C)
with pris(FO):
    for s in (1,-1): fil('Fourche', [(s*.25,-3.55,2.45), (s*.66,-4.2,2.2), (s*.68,YF,RF)], .16, 'fer_noir', False, 4)
    baton('Couronne', (-.5,-3.85,2.3), (.5,-3.85,2.3), .15, 'laiton', 6)
with pris(C): baton('Pivot_fourche', (0,-3.55,2.1), (0,-3.55,3.0), .27, 'bronze', 8)
GA = pivot('galet_avant', (0,YF,RF), FO, UX, UY)
with pris(GA):
    galet(0, YF, RF, RF, .85, 'bronze'); baton('Axe_galet', (-.84,YF,RF), (.84,YF,RF), .13, 'acier', 6)

# ================ col de cygne, cardan, entonnoir, fil à plomb
CO = pivot('col', (0,-3.6,3.35), C)
GI = V3((0,-5.55,17.25))
with pris(CO):
    col = [V3((0,-3.6,3.3)), V3((0,-5.5,4.8)), V3((0,-6.75,8.5)), V3((0,-7.05,12.5)), V3((0,-6.9,15.6)), V3((0,-6.55,17.0))]
    fil('Col', col, .24, 'laiton', True, 6, [1.3,1.1,1,.9,.85,.8], 9)
    # hauban de rappel tendu derrière le col
    fil('Hauban', [V3((0,-3.2,3.4)), V3((0,-6.4,12.5))], .055, 'acier', False, 3); pave('Oreille', (0,-6.7,12.5), (.3,.75,.3), 'fer_noir')
with pris(C): pave('Sabot_col', (0,-3.45,3.2), (.9,.75,.6), 'fer_noir'); clou([(s*.47,-3.45,3.25) for s in (1,-1)], [UX, -UX], .14, 'acier')
with pris(CO):
    # anneau de cardan porté par deux bras
    for s in (1,-1): fil('Fourchon', [(0,-6.55,16.9), (s*1.2,-6.3,17.3), (s*1.66,-5.55,17.95)], .14, 'laiton', False, 4)
EN = pivot('entonnoir', GI, CO)
with pris(EN):
    Fe = Matrix.Translation((0,-5.55,0))
    tour('Entonnoir', [(.3,16.75), (.42,17.05), (2.15,18.55), (2.32,18.66), (.0+2.25,18.7)], Fe, 'laiton', 12)
    tour('Levre_ent', [(2.2,18.62), (2.55,18.7), (2.55,18.98), (2.36,19.06), (2.12,18.9), (2.2,18.62)], Fe, 'laiton', 12)
    tour('Pavillon_int', [(2.3,18.93), (.78,17.74)], Fe, 'cuivre', 12)
    tour('Pupille', [(1.0,18.0), (.55,17.4), (0,17.25)], Fe, 'trou', 12)
    anneau('Cercle_cardan', (0,-5.55,17.95), UZ, 1.5, .22, .22, 'bronze', 9)
    for s in (1,-1): baton('Tourillon_c', (s*1.3,-5.55,17.95), (s*1.85,-5.55,17.95), .17, 'acier', 6)
    # crépine contre les écailles de rouille
    tour('Crepine', [(.62,17.45), (0,18.1)], Fe, 'bronze', 6)
    clou([V3((1.93*math.cos(a), -5.55+1.93*math.sin(a), 18.36)) for a in (.5,3.6)], [V3((math.cos(a), math.sin(a), -.6)) for a in (.5,3.6)], .11, 'bronze')
    ecaille((1.2,-6.4,18.04), (.55,-.45,-.7), .4, 'peinture_verte', 7, 'Vert_de_gris')
    bec = [(0,-5.55,16.85), (0,-5.2,16.4), (0,-3.9,16.75), (0,-2.4,17.25), (0,-1.55,17.0), (0,-1.45,16.7)]
    fil('Bec', bec, .2, 'cuivre', True, 6, None, 10); tour('Levre', [(.2,0), (.29,.04), (.29,.22), (.2,.26)], repere((0,-1.45,16.66), UZ), 'laiton', 6)
    anneau('Raccord', (0,-5.5,16.8), UZ, .46, .2, .24, 'bronze', 5)
PL = pivot('plomb', (1.74,-5.55,17.9), CO)
with pris(PL):
    fil('Fil_plomb', [(1.74,-5.55,17.95), (1.74,-5.55,14.2)], .035, 'acier', False, 3)
    tour('Plomb', [(0,13.1), (.34,13.75), (.34,13.95), (.12,14.1), (.1,14.3), (0,14.32)], Matrix.Translation((1.74,-5.55,0)), 'laiton', 5)

# ================ fanion de clinquant, à l'arrière gauche
MA = pivot('mat', (-2.35,4.9,3.4), C)
with pris(MA):
    fil('Hampe', [(-2.35,4.9,3.3), (-2.4,5.25,9.5), (-2.4,5.45,17.2)], .11, 'acier', True, 4, [1.4,1,.7], 5)
    tour('Boule', [(0,-.22), (.22,0), (0,.22)], Matrix.Translation((-2.4,5.45,17.35)), 'laiton', 5)
with pris(C): pave('Sabot_mat', (-2.3,4.9,3.35), (.55,.5,.55), 'fer_noir')
FA = pivot('fanion', (-2.4,5.45,16.3), MA)
FA2 = pivot('fanion_bout', (-2.4,6.6,16.05), FA)
def lame(nom, pts, mat):
    n = len(pts); V = [(x+d, y, z) for d in (.025,-.025) for x, y, z in pts]
    maillage(nom, V, [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)], mat, lisse=20.)
with pris(FA):
    lame('Clinquant', [(-2.4,5.45,17.0), (-2.33,6.65,16.65), (-2.33,6.65,15.3), (-2.4,5.45,15.2)], 'laiton')
    lame('Bande', [(-2.355,5.55,16.3), (-2.335,6.6,16.13), (-2.335,6.6,15.8), (-2.355,5.55,15.83)], 'peinture_rouge')
with pris(FA2):
    lame('Clinquant_bout', [(-2.33,6.6,16.68), (-2.42,7.95,16.55), (-2.37,7.25,16.1), (-2.4,8.0,15.55), (-2.37,7.3,15.55), (-2.33,6.6,15.3)], 'laiton')

# ================ eau : goutte, godet qui se remplit, glaçon, rond de glace
def larme(c, r, nom):
    c = V3(c); tour(nom, [(0,-r), (r*.82,-r*.6), (r,0), (r*.7,r*.7), (0,r*1.9)], Matrix.Translation(c), 'verre', 6)
GT = pivot('goutte', (0,-1.45,16.45), C)
with pris(GT): larme((0,-1.45,16.4), .3, 'Goutte')
EA = pivot('eau', (0,-1.1,15.75), C)
with pris(EA): tour('Eau', [(0,-.2), (.75,-.05), (.85,.1), (.5,.22), (0,.26)], Matrix.Translation((0,-1.1,15.8))@Matrix.Diagonal((1.15,.75,1,1)), 'verre', 6)
def stalactite(p, L, r, d=V3((0,0,-1)), mat='porcelaine'):
    tour('Glacon', [(r,0), (0,L)], repere(p, d), mat, 4)
GL = pivot('glacon', (0,RY,RZ), RO)
with pris(GL):
    g = np.random.default_rng(3); d = Matrix.Rotation(rad(-12), 3, 'X')@V3((0,0,-1))
    for i, n_ in ((3,3), (4,5), (5,3)):          # les trois godets pris au bas de la roue (roue calée à 12 degrés)
        q = pol(4.47, i*.6283+1.95-.1)
        for j in range(n_):
            x = -1.0+2.0*(j+.5)/n_+g.uniform(-.12,.12); L = g.uniform(.6,1.3)*(1.6 if j == n_//2 else 1)
            stalactite(V3((x, q.y, q.z))-d*.12, L, g.uniform(.18,.27), d)
GE = pivot('glacon_ent', (0,-7.8,18.7), EN)
with pris(GE):
    for a, L in ((3.5,.9), (4.15,1.9), (4.6,1.1), (5.05,1.5), (5.85,.7)):
        stalactite(V3((2.42*math.cos(a), -5.55+2.42*math.sin(a), 18.8)), L, .2)
RG = pivot('rond_glace', (0,.3,0), C)
with pris(RG):
    g = np.random.default_rng(9)
    for i in range(17):         # plaques disjointes, dentelées, de tailles inégales
        a = i*6.283/17+g.uniform(-.12,.12); d = g.uniform(.86,1.04)
        c = V3((4.7*d*math.cos(a), .3+5.9*d*math.sin(a), 0)); R = g.uniform(1.25,1.9); k = 7
        V = [tuple(c+V3((R*(1.0 if j % 2 else .68)*g.uniform(.7,1.2)*math.cos(a+j*6.283/k), R*(1.0 if j % 2 else .68)*g.uniform(.7,1.2)*math.sin(a+j*6.283/k), .1+.03*(i % 3)))) for j in range(k)]+[tuple(c+V3((0,0,g.uniform(.35,.65))))]
        maillage('Glace_sol', V, [(j, (j+1) % k, k) for j in range(k)], 'zinc' if i % 4 == 1 else 'porcelaine', lisse=20.)
        if i % 2: tour('Aiguille_givre', [(.16,0), (0,g.uniform(.6,1.3))], Matrix.Translation(c+V3((0,0,.12))), 'porcelaine', 4)

# ================ ancres et émetteurs
ancre('regard', (0,-5.55,19.0), (0,-.4,.9), parent=EN)
ancre('interaction', (0,6.0,5.2), UZ, parent=C, action='ramasser')
ancre('interaction', (4.5,RY,BZ), UX, parent=C, action='remonter')
vapeur((0,-1.45,16.6), (0,0,-1), .25, .005, .3, 'goutte', 1.2, C)          # la goutte, du bec au godet
vapeur((0,-3.4,9.4), (0,-.5,-.85), .12, .01, .25, 'goutte', 1.6, C)          # éclaboussures du godet qui verse
vapeur((-3.05,3.3,1.2), (0,0,-1), .08, .004, .15, 'goutte', .3, C)          # la bonde

# ================ poses
def cacher(*P):
    for p in P: echelle(p, 0)
def fanion(a, b=0.):
    tourner(FA, z=a); tourner(FA2, z=b)
def aplomb(x, y):
    """le col penche de x (avant-arrière), y (côté) ; cardan et plomb restent d'aplomb, avec un peu de retard"""
    tourner(CO, x=x, y=y); tourner(EN, x=-x*.9, y=-y*.9)
def rochet(deg):
    tourner(RO, z=deg); tourner(CQ, z=deg); tourner(BA, z=-((deg/5) % 72))
    tourner(CL, z=-9*(((deg % 36)/36)**2 if (deg % 36) < 35.5 else 0))
def repos(t):
    """8 s, dix pas : un godet se remplit, la roue bascule de 36 degrés, le cliquet retombe avec un clic"""
    u = (t*10) % 1.; i = math.floor(t*10+1e-6) % 10
    if u < .68: k = 0.; rem = u/.68
    else:
        s = (u-.68)/.32; k = 1+2.6*(s-1)**3+1.6*(s-1)**2 if s < 1 else 1.; rem = max(0, 1-s*3)
    deg = 36*(math.floor(t*10+1e-6)+k); rochet(deg)
    echelle(EA, rem) if rem > .02 else cacher(EA)
    g = (u*2) % 1.
    if u < .68: echelle(GT, min(1, g*2.2) if g < .7 else 1, (0,0,-.55*max(0, (g-.6)/.4)**2))
    else: cacher(GT)
    choc = math.exp(-max(0, u-.84)*22)*(u > .84)
    placer(C, rx=.22*choc*math.sin(u*90)); tourner(TA); tourner(ES); tourner(AN); tourner(GA); tourner(FO, z=3*onde(t))
    aplomb(1.6*onde(t,1)+.4*choc, 2.2*onde(t,2)*(1-.3*onde(t,1)))
    tourner(PL, x=3*onde(t,6), y=2*onde(t,5)); tourner(MA, y=.8*onde(t,2)); fanion(6*onde(t,3), 9*onde(t,3,-.18))
    cacher(GL, GE, RG)
def marche(t):
    """2 s : la roue est retenue, le ressort se détend, l'engin roule ; l'ancre hache l'avance, le fanion claque"""
    pas = t*10; a = (math.floor(pas)+lisse01(0, 1, min(1, (pas % 1)/.6)))/10      # avance réglée, à petits coups
    rochet(0); tourner(TA, z=(144*a) % 72 if a > .999 else 144*a); tourner(ES, z=360*a); tourner(GA, z=(432*a) % 72 if a > .999 else 432*a); tourner(AN, z=11*onde(t,5))
    cacher(EA, GT, GL, GE, RG)
    placer(C, dz=.012*abs(onde(t,5)), rx=.18*onde(t,2)+.1*onde(t,5), ry=.25*onde(t,1))
    tourner(FO, z=13*onde(t,1)); aplomb(-4+3*onde(t,2,.2), 6*onde(t,1,.25)); tourner(PL, x=13*onde(t,2), y=10*onde(t,1))
    tourner(MA, x=2.5*onde(t,5), y=2*onde(t,3)); fanion(17*onde(t,6), 28*onde(t,6,-.2))
def travail(t):
    """1,2 s sous un filet : deux tours de roue, le cliquet crépite, le col tient l'aplomb"""
    rochet(1800*t); tourner(TA); tourner(ES); tourner(AN); tourner(GA); tourner(FO)
    echelle(EA, .8+.25*abs(onde(t,25))); echelle(GT, 1, (0,0,-.55*((t*35) % 1)))
    cacher(GL, GE, RG)
    placer(C, dz=.03*abs(onde(t,25)), rx=.5*onde(t,10)); aplomb(.8*onde(t,5), 1.2*onde(t,7)); tourner(PL, y=3*onde(t,5))
    tourner(MA, y=1.2*onde(t,10)); fanion(3*onde(t,5), 5*onde(t,5,-.2))
def froid(t):
    """6 s : roue prise, glaçon au bord, rond de glace ; le ressort tire sur la glace et lâche un craquement"""
    c = float(lisse01(.55,.6,t)*(1-lisse01(.62,.75,t))); tr = c*onde(t,24)
    rochet(12+1.6*tr); tourner(CL, z=-3); tourner(TA, z=2*tr); tourner(ES, z=3*tr); tourner(AN, z=5*tr); tourner(GA); tourner(FO, z=-7)
    cacher(EA, GT); tourner(GL); tourner(GE); tourner(RG)
    placer(C, rx=.2+.25*tr); aplomb(7+.5*onde(t), -5); tourner(PL, x=-7, y=5+1.0*tr)
    tourner(MA, x=-4, y=-3+.6*tr); tourner(FA, x=-22+2*tr, z=4*tr); tourner(FA2, x=-14, z=5*tr)
cycle('repos', 8., repos); cycle('marche', 2., marche, avance=2*math.pi*1.15*.01); cycle('travail', 3., travail); cycle('froid', 6., froid)
exporter(dict(titre='Goutteuse', resume="Buveuse de condensat : sa roue à dix godets remonte un barillet sous les fuites que personne n'a déclarées.", espece='ECL-SAUV-06', metier='boire le condensat, signaler la fuite', fiche='docs/ecologie/machines-sauvages.md'), taille=(0, 16, 19), tolerer=('Goutte', 'Eau', 'Texte', 'Glace_sol', 'Aiguille_givre'), ao_dist=4)
