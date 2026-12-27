"""Araignée tireuse de fil (BES-MEN-ARAI), « la sifflette ». Corps plat de deux flancs d'horlogerie pendu entre huit pattes plus hautes que lui.
Sur le dos, roue à 24 augets dans une écope à cornet orientable ; à nu sur le flanc droit, le train 12/60, 12/56, 12/54 (module 0,3) qui mène le cabestan
du ventre à l'inverse de la roue. Devant, barillet de six filières (six yeux de verre), trompe, fil tendu jusqu'à la pelote grillée tenue par deux pinces.
Derrière, bobine et festons. Flanc gauche : ressort de marche, roue de 36 sur pignon de 12, came et tendons."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from anim import _repos_monde
demarrer('araignee', 'menuaille')
rad = math.radians; R_ = random = __import__('random').Random(7)

# ---------------- petites formes économes (6 500 triangles pour toute la bête)
def baton(nom, a, b, r, mat, n=6, bouts=2, r1=None):
    """prisme : bouts=2 deux fonds, 1 le fond b seul, 0 ouvert"""
    a, b = V3(a), V3(b); F = repere(a, b-a); L = (b-a).length; r1 = r if r1 is None else r1
    V = [tuple(F@V3((q*math.cos(2*math.pi*i/n), q*math.sin(2*math.pi*i/n), h))) for q, h in ((r,0), (r1,L)) for i in range(n)]
    Fc = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+([tuple(range(n-1,-1,-1))] if bouts > 1 else [])+([tuple(range(n, 2*n))] if bouts else [])
    return maillage(nom, V, Fc, mat, lisse=40.)
def fil(nom, pts, r, mat, n=3, lisse=False, rayons=None, bouts=False):
    return tuyau(nom, pts, r, mat, lisse, rayons, n, bouts)
def nappe(nom, G, mat, vers=None, lisse=55.):
    G = np.array([[tuple(p) for p in l] for l in G]); a, b = G.shape[:2]; F = [[i*b+j, i*b+j+1, (i+1)*b+j+1, (i+1)*b+j] for i in range(a-1) for j in range(b-1)]; V = G.reshape(-1, 3)
    if vers is not None:
        s = 0
        for f in F: q = V[f]; s += np.cross(q[2]-q[0], q[3]-q[1])@(q.mean(0)-np.array(vers(q.mean(0))))
        if s < 0: F = [f[::-1] for f in F]
    return maillage(nom, V, np.array(F), mat, lisse=lisse)
def clou(P, N, r, mat='bronze'):
    """têtes rondes à quatre pans, une seule pièce"""
    V = []; F = []
    for p, n in zip(P, N):
        M_ = repere(p, n); c = len(V); V += [tuple(M_@V3((r*math.cos(a), r*math.sin(a), -r*.3))) for a in np.arange(4)*1.5708]+[tuple(M_@V3((0,0,r*.75)))]
        F += [(c+i, c+(i+1) % 4, c+4) for i in range(4)]
    return maillage('Rivets', V, F, mat, lisse=70.)
def vis_f(p, n, r=.09, a=0., mat='acier'):
    F = repere(p, n, a); baton('Vis', F@V3((0,0,-.03)), F@V3((0,0,r*.55)), r, mat, 5, 1, r*.82)
    maillage('Fente', [tuple(F@V3((x*r*.8, y*r*.17, r*.6))) for x, y in ((-1,-1), (1,-1), (1,1), (-1,1))], [(0,1,2,3)], 'trou')
def rouage(nom, m, z, ep, Mx, mat, ri, bras=0, moyeu=.1):
    """roue dentée allégée : dents à quatre points, toile ajourée, face visible côté +Z, inscrite au registre"""
    rp = m*z/2; p = 2*math.pi/z; rr = rp-1.16*m; n = 3*z
    V = [(r*math.cos(a), r*math.sin(a), h) for h in (ep/2, -ep/2) for i in range(z) for r, a in zip((rr, rp+m*1.05, rr), p*(i+np.array((-.3,0,.3))))]; F = []
    for i in range(z): b = 3*i; F += [(b, b+1, b+2)]+[(b+j, n+b+j, n+b+j+1, b+j+1) for j in (0,1)]
    k = 16 if z > 20 else 8; c = len(V); V += [(r*math.cos(2*math.pi*j/k), r*math.sin(2*math.pi*j/k), ep/2) for r in (rr+.008, ri) for j in range(k)]
    F += [(c+j, c+(j+1) % k, c+k+(j+1) % k, c+k+j) for j in range(k)]
    for j in range(bras):
        a = 2*math.pi*j/bras; u = V3((math.cos(a), math.sin(a), 0)); w = V3((-u.y, u.x, 0)); c = len(V); V += [tuple(u*r+w*.055*s+UZ*ep*.4) for r in (moyeu*.7, ri+.02) for s in (1,-1)]; F += [(c, c+1, c+3, c+2)]
    o = maillage(nom, V, F, mat, lisse=35.); o.matrix_world = Mx; ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0., M=Mx.copy()))
    baton('Moyeu', Mx@V3((0,0,-ep*.6)), Mx@V3((0,0,ep*.9)), moyeu, 'bronze', 5, 1)
    return o
def disque(nom, c, axe, r, ep, mat, n=16):
    a = V3(axe).normalized(); c = V3(c); return baton(nom, c-a*ep/2, c+a*ep/2, r, mat, n)
def MX(x, y, z): return base3((x,y,z), UY, UX)          # plan d'un flanc : u = Y monde, v = Z monde
def YZ(x, y, z): return V3((x, y, z))

C = pivot('corps', (0, 0, 2.6))
TY, TZ = .3, 4.5                                          # arbre de la turbine
M_ = .03
A1 = (TY+1.08*math.cos(rad(-130)), TZ+1.08*math.sin(rad(-130)))
A2 = (A1[0]+1.02*math.cos(rad(-40)), A1[1]+1.02*math.sin(rad(-40)))
A3 = (A2[0]+.99*math.cos(rad(-93)), A2[1]+.99*math.sin(rad(-93)))     # cabestan
BY, BZ = 3.05, 3.05                                       # bobine

# ================= 1. châssis : deux flancs ajourés, entretoises
FL = [(-3.15,2.35), (-2.7,2.05), (-.75,2.0), (-.35,1.62), (.75,1.62), (1.15,2.05), (2.3,2.1), (3.25,2.8), (3.25,3.3), (1.3,3.3), (.75,3.9), (.66,4.68), (-.08,4.72), (-1.0,3.55), (-3.0,3.4)]
with pris(C):
    for s in (1,-1):
        trous = [cercle(y, z, r, 6) for y, z, r in (((-2.0,2.65,.42), (1.9,2.7,.42)) if s > 0 else ((-1.95,2.68,.36),))]
        plaque('Flanc', [FL]+[t[::-1] for t in trous], .14, MX(s*.72,0,0), 'laiton_mat' if s > 0 else 'laiton', 0.)
        clou([V3((s*.8, y, z)) for y, z in ((-2.9,3.22), (2.9,3.14))], [V3((s,0,0))]*2, .09)
    for y, z in ((-2.9,2.45), (-1.2,2.2), (1.7,2.3), (2.55,3.15)):
        baton('Entretoise', (-.86,y,z), (.86,y,z), .11, 'fer_noir', 5, 0)
    # paliers de la turbine et des arbres
    for s in (1,-1):
        disque('Palier', (s*.79,TY,TZ), (s,0,0), .24, .14, 'bronze', 6)
        disque('Palier', (s*.79,A3[0],A3[1]), (s,0,0), .26, .14, 'bronze', 6)
    graisseur((-.6,TY-.05,TZ+.32), UZ, .09) if False else None

# ================= 2. train à nu sur le flanc droit
P0 = pivot('arbre_turbine', (0,TY,TZ), C, UX, UY); P1 = pivot('arbre_1', (0,*A1), C, UX, UY); P2 = pivot('arbre_2', (0,*A2), C, UX, UY); P3 = pivot('cabestan', (0,*A3), C, UX, UY)
def etage(k, z2, A, B, ang, mm, mn, pa, pb):
    x = 1.08+.25*k; Ma = MX(x, *A); Mb, ph = engrener(Ma, M_, 12, z2, ang)
    with pris(pa): rouage(f'Pignon_{k}', M_, 12, .13, Ma, 'acier', .06, 0, .09)
    with pris(pb): rouage(f'Roue_{z2}', M_, z2, .12, Mb@Matrix.Rotation(ph, 4, 'Z'), mm, z2*M_/2-.14, mn, .13)
etage(0, 60, (TY,TZ), A1, rad(-130), 'laiton', 6, P0, P1)
etage(1, 56, A1, A2, rad(-40), 'laiton_mat', 4, P1, P2)
etage(2, 54, A2, A3, rad(-93), 'laiton', 6, P2, P3)
with pris(P0): baton('Arbre_turbine', (-.86,TY,TZ), (1.2,TY,TZ), .075, 'acier_poli', 6)
with pris(P1): baton('Arbre_1', (.66,*A1), (1.46,*A1), .065, 'acier_poli', 5)
with pris(P2): baton('Arbre_2', (.66,*A2), (1.7,*A2), .065, 'acier_poli', 5)
with pris(P3):
    baton('Arbre_cab', (-.9,*A3), (1.72,*A3), .09, 'acier_poli', 6)
    tour('Cabestan', [(.3,-.52), (1.0,-.52), (.88,-.33), (.88,.33), (1.0,.52), (.3,.52)], MX(0,*A3), 'acier_poli', 12)
    disque('Ecrou', (-.56,*A3), (-1,0,0), .24, .08, 'bronze', 5)
    # trois tours de fil sur la gorge
    fil('Spires', [(-.24+.48*i/12, A3[0]+.915*math.cos(-math.pi/2+2*math.pi*2*i/12), A3[1]+.915*math.sin(-math.pi/2+2*math.pi*2*i/12)) for i in range(13)], .045, 'cuivre', 3)

# ================= 3. roue à augets et écope
TU = pivot('roue_augets', (0,TY,TZ), P0, UX, UY)
def T(x, r, a): return V3((x, TY+r*math.cos(a), TZ+r*math.sin(a)))
with pris(TU):
    for s in (1,-1):
        tour('Jante', [(1.2,.04), (1.2,-.04), (1.04,-.04), (1.04,.04)] if s < 0 else [(1.04,-.04), (1.2,-.04), (1.2,.04), (1.04,.04)], MX(s*.27,TY,TZ), 'laiton', 14)
        for j in range(4):
            a = j*math.pi/2+.4; fil('Rayon', [T(s*.27,.15,a), T(s*.27,1.07,a)], .08, 'laiton', 3)
    disque('Moyeu_roue', (0,TY,TZ), UX, .24, .66, 'bronze', 6)
    V = []; F = []; Vi = []
    for i in range(24):                       # augets emboutis : deux joues en amande autour d'un creux, ouverts au jet
        a = i*2*math.pi/24
        if i == 17: continue                  # un auget arraché, la roue bat
        bord = [T(x, r, a+da) for x, r, da in ((-.13,1.17,0), (.13,1.17,0), (.34,1.37,-.04), (.18,1.57,.045), (-.18,1.57,.045), (-.34,1.37,-.04))]
        fond = T(0, 1.37, a-.07); c = len(V); V += [tuple(x) for x in bord+[fond]]; Vi += [tuple(x+(fond-x)*.04+T(0,1,a+1.57)*.0) for x in bord]+[tuple(fond+(T(0,1.37,a)-fond)*.1)]
        F += [(c+j, c+(j+1) % 6, c+6) for j in range(6)]
    q_ = V3(V[6])-V3(V[0]); n_ = (V3(V[1])-V3(V[0])).cross(V3(V[2])-V3(V[1]))
    if (V3(V[1])-V3(V[0])).cross(q_).dot(V3(V[0])-T(0,1.37,0)) < 0: F = [f[::-1] for f in F]
    maillage('Augets', V, F, 'laiton', lisse=75.)
    maillage('Augets_creux', Vi, [f[::-1] for f in F], 'bronze', lisse=75.)
with pris(C):
    # écope : capot de cuivre sur l'arrière et le dessus, flasque gauche, côté droit ouvert
    AA = np.linspace(rad(-18), rad(112), 9)
    nappe('Ecope', [[T(x, r, a) for a in AA] for x, r in ((-.48,1.6), (-.44,1.7), (0,1.76), (.44,1.7), (.48,1.6))], 'cuivre', lambda q: (q[0]*.3, TY, TZ))
    nappe('Flasque', [[T(-.48, r, a) for a in AA] for r in (.95, 1.62)], 'cuivre', lambda q: (0, q[1], q[2]))
    nappe('Flasque_in', [[T(-.47, r, a) for a in AA] for r in (.95, 1.62)], 'bronze', lambda q: (-2, q[1], q[2]))
    for x in (-.49,): fil('Jonc', [T(x,1.62,a) for a in AA[::2]], .05, 'laiton', 3, bouts=True)
    clou([T(x,1.69,a) for x in (-.4,.4) for a in (rad(0), rad(45), rad(92))], [T(0,1,a)-V3((0,TY,TZ)) for x in (-.4,.4) for a in (rad(0), rad(45), rad(92))], .065, 'laiton')
    for x in (-.6,.6):     # bras de l'écope, pris sur les flancs
        fil('Bras_ecope', [(x*1.2,1.5,3.2), (x*1.05,TY+1.55,TZ-.45), (x*.75,*T(0,1.66,rad(8))[1:])], .085, 'fer_noir', 4, bouts=True)
    # sifflet : tube de laiton à lumière, au sommet arrière
    n_ = T(0,1,rad(55))-V3((0,TY,TZ)); p = V3((-.2,TY,TZ))+n_*1.66
    tour('Sifflet', [(.09,0), (.1,.22), (.15,.25), (.14,.6), (0,.74)], repere(p, n_), 'laiton', 5)
    maillage('Lumiere', [tuple(p+n_*h+V3((x,0,0))+n_.orthogonal().normalized()*0 + V3((0,-n_.z,n_.y))*.155) for x, h in ((-.08,.3), (.08,.3), (.08,.4), (-.08,.4))], [(0,1,2,3), (3,2,1,0)], 'trou')
# cornet orientable : col sur le dessus de l'écope, lèvre Ø 1,2 tournée vers l'avant
CP = T(0, 1.74, rad(102)); CD = V3((0,-1,.3)).normalized()
EC = pivot('ecope', CP, C)
with pris(C): tour('Col', [(.34,-.14), (.34,.06), (.28,.1)], repere(CP, (0,-.3,1)), 'bronze', 7)
with pris(EC):
    pts = [CP-V3((0,0,.04)), CP+V3((0,-.06,.34)), CP+V3((0,-.34,.55)), CP+V3((0,-.62,.65))]
    fil('Coude_cornet', pts, .25, 'cuivre', 7)
    q = pts[-1]+V3((0,.02,-.005))
    tour('Cornet', [(.24,0), (.29,.3), (.42,.62), (.62,.86), (.66,.87), (.4,.7), (.25,.38), (.19,.02)], repere(q, CD), 'cuivre', 10)
    tour('Bague_cornet', [(.25,-.02), (.33,.02), (.33,.12), (.27,.16)], repere(q, CD), 'laiton', 6)
    baton('Oreille', q+V3((-.66,0,0))+CD*.1, q+V3((.66,0,0))+CD*.1, .06, 'fer_noir', 5)   # poignées où les pattes avant prennent
LIP = q+CD*.1

# ================= 4. filière à six pierres (ses yeux), trompe, fil
FY, FZ = -3.4, 3.12
with pris(C):
    baton('Axe_filiere', (0,-2.9,FZ), (0,-3.5,FZ), .13, 'acier', 6)
    plaque('Porte_filiere', [[(-.75,2.25), (.75,2.25), (.66,3.55), (.22,3.7), (-.22,3.7), (-.66,3.55)]], .14, base3((0,-3.06,0), UX, -UY), 'fer_noir', 0.)
    for s in (1,-1): vis_f((s*.52,-3.14,2.45), -UY, .09, s); baton('Patte_filiere', (s*.55,-3.05,2.4), (s*.72,-2.85,2.45), .09, 'fer_noir', 5)
    tour('Trompe', [(.26,0), (.3,.05), (.3,.16), (.17,.22), (.15,.5), (.11,.78), (.14,.84), (.14,.92), (.05,.93)], repere((0,-3.4,2.45), (0,-1,0)), 'laiton', 5)
    # cliquet du barillet
    plaque('Cliquet', [[(.5,4.0), (.64,4.1), (.3,4.06), (.08,3.93), (.2,3.9)]], .07, base3((0,-3.33,0), UX, -UY), 'acier', .01)
    baton('Axe_cliquet', (.52,-3.0,3.5), (.56,-3.4,4.06), .06, 'acier', 5)
FI = pivot('filiere', (0,-3.36,FZ), C, -UY, UX)
with pris(FI):
    disque('Barillet', (0,-3.36,FZ), -UY, .82, .22, 'fer_noir', 12)
    tour('Cerclage', [(.84,-.08), (.84,.15), (.73,.12)], repere((0,-3.36,FZ), -UY), 'laiton', 12)
    for j, rr in zip(range(6), (.17, .27, .27, .17, .12, .12)):   # deux grands yeux en haut : les grosses passes
        a = j*math.pi/3; d = .47 if rr > .2 else .53; p = V3((d*math.cos(a), -3.47, FZ+d*math.sin(a)))
        tour('Chaton', [(rr+.07,0), (rr,.13)], repere(p, -UY), 'laiton', 6)
        tour('Pierre', [(rr+.05,.085), (rr*.72,.21), (rr*.34,.242)], repere(p, -UY), 'verre_ambre', 6)
        Fo = repere(p, -UY); maillage('Oeil_filiere', [tuple(Fo@V3((rr*.46*math.cos(k*math.pi/3), rr*.46*math.sin(k*math.pi/3), .234))) for k in range(6)], [(0,1,2,3,4,5)], 'trou')
    vis_f((0,-3.47,FZ), -UY, .13, .7, 'bronze')

# dévidoir de récupération : deux pinces et un carrousel sous la tête, la pelote grillée
DY, DZ = -4.85, 1.05
with pris(C):
    for s in (1,-1): fil('Potence', [(s*.45,-2.85,2.25), (s*.34,-4.0,1.95), (s*.08,DY,1.92)], .09, 'fer_noir', 4)
    disque('Palier_devidoir', (0,DY,1.93), UZ, .2, .16, 'bronze', 6)
DV = pivot('devidoir', (0,DY,1.9), C)
with pris(DV):
    baton('Axe_devidoir', (0,DY,.55), (0,DY,1.95), .07, 'acier_poli', 5)
    for z in (.66, 1.46):
        disque('Plateau', (0,DY,z), UZ, .56, .07, 'fer_noir', 8)
    tour('Pelote', [(.22,.7), (.5,.78), (.6,1.06), (.48,1.34), (.22,1.42)], Matrix.Translation((0,DY,0)), 'tole_rouillee', 10, lambda a, k: .1*np.sin(3*a+2.1*k)+.05*np.sin(4*a-1.3*k))
    for k0, mat in ((0, 'fer_noir'), (1, 'cuivre')):          # spires sorties de la masse
        fil('Boucle', [(r*math.cos(a), DY+r*math.sin(a), z) for a, r, z in ((k0*3+i*.75, (.52,.72,.84,.74,.55)[i], .85+.3*k0+(0,.16,.05,-.12,0)[i]) for i in range(5))], .045, mat, 3)
    fil('Bout', [(.5,DY-.1,.95), (.85,DY-.2,.6), (1.05,DY-.45,.78)], .03, 'fer_noir', 3)
for s in (1,-1):                             # pinces d'acier qui tiennent le moyeu
    with pris(C):
        fil('Pince', [(s*.34,-4.0,1.95), (s*.72,-4.5,1.6), (s*.55,-4.85,1.46)], .06, 'acier', 4, bouts=True)
        baton('Mors', (s*.66,-4.85,1.46), (s*.56,-4.85,1.46), .13, 'acier', 6)
# le fil : pelote -> trompe -> filière -> dessous du cabestan -> bobine
with pris(C):
    fil('Fil_tendu', [(.0,DY-.47,1.33), (0,-4.45,2.45), (0,-3.4,2.48), (0,-2.75,2.4), (-.24,A3[0]-.15,A3[1]-.91)], .055, 'cuivre', 4)
    fil('Fil_bobine', [(.24,A3[0],A3[1]-.915), (.1,BY-.3,BZ-.98), (0,BY,BZ-1.02)], .055, 'cuivre', 4)
    disque('Galet_guide', (0,-2.72,2.27), UX, .15, .16, 'bronze', 6); baton('Axe_galet', (-.75,-2.72,2.27), (.75,-2.72,2.27), .05, 'acier', 5)

# ================= 5. bobine, guide à came, festons
BO = pivot('bobine', (0,BY,BZ), C, UX, UY)
with pris(BO):
    for s in (1,-1):
        V = []; F = []; n = 12
        for i in range(n):
            a = 2*math.pi*i/n; V += [(s*.49, BY+q*math.cos(a), BZ+q*math.sin(a)) for q in (1.45, 1.05)]+[(s*.41, BY+1.45*math.cos(a), BZ+1.45*math.sin(a)), (s*.41, BY+1.05*math.cos(a), BZ+1.05*math.sin(a))]
        for i in range(n):
            a, b = 4*i, 4*((i+1) % n); qf = [(a,a+1,b+1,b), (a+2,b+2,b+3,a+3), (a,b,b+2,a+2)]; F += [f if s > 0 else f[::-1] for f in qf]
        maillage('Joue_bobine', V, F, 'fer_blanc', lisse=30.)
        for j in range(3):
            a = j*math.pi*2/3+(s > 0); fil('Rais', [(s*.45, BY, BZ), (s*.45, BY+1.1*math.cos(a), BZ+1.1*math.sin(a))], .09, 'fer_blanc', 3)
    tour('Enroulement', [(.5,-.4), (1.0,-.4), (1.08,-.2), (1.02,0), (1.1,.22), (1.0,.4), (.5,.4)], MX(0,BY,BZ), 'cuivre', 8)
    baton('Axe_bobine', (-.82,BY,BZ), (.82,BY,BZ), .1, 'acier', 6)
    for s in (1,-1): disque('Ecrou', (s*.56,BY,BZ), (s,0,0), .22, .13, 'bronze', 5)
with pris(C):
    for s in (1,-1): disque('Palier_bobine', (s*.72,BY,BZ), UX, .24, .2, 'bronze', 5)
    baton('Vis_guide', (-.86,2.55,1.95), (.86,2.55,1.95), .06, 'acier', 6)
    for s in (1,-1): baton('Porte_guide', (s*.74,2.55,1.95), (s*.72,2.3,2.3), .08, 'fer_noir', 5)
GU = pivot('guide_fil', (0,2.55,1.95), C)
with pris(GU):
    disque('Chariot', (.05,2.55,1.95), UX, .13, .22, 'laiton', 5)
    fil('Oeil_guide', [(.05,2.55,2.0), (-.05,2.53,1.7), (.05,2.5,1.62), (.16,2.53,1.72), (.05,2.55,2.0)], .035, 'acier_poli', 3)
def feston(a, b, chute, mat, n=7, r=.045, dx=0.):
    a, b = V3(a), V3(b); fil('Feston', [a.lerp(b, t)+V3((dx*math.sin(math.pi*t), 0, -chute*math.sin(math.pi*t)**.8)) for t in np.linspace(0, 1, n-1)], r, mat, 3)
with pris(C):
    baton('Ratelier', (-1.25,3.2,3.1), (1.25,3.2,3.1), .07, 'fer_noir', 5)
    feston((-1.15,3.2,3.1), (-.8,3.2,3.1), 1.9, 'cuivre', 8, r=.07, dx=-.25)
    feston((.92,3.22,3.1), (1.1,3.2,3.1), 2.1, 'cuivre', 8, r=.065)
    feston((-.9,3.22,3.1), (.9,3.22,3.1), .75, 'cuivre', 7)
    fil('Barbe_bouts', [(1.0,3.2,3.12), (1.25,3.55,3.0), (1.5,3.62,2.55), (1.42,3.8,2.2)], .03, 'cuivre', 3)
    fil('Barbe_bouts', [(-1.0,3.2,3.12), (-1.05,3.65,3.3), (-1.4,3.9,3.1)], .03, 'bronze', 3)

# ================= 6. marche (flanc gauche) : ressort, roue de 36 sur son barillet, pignon de 12, came, tendons
SY, SZ, KMY = .45, 2.72, -.75
with pris(C):
    tour('Tambour_ressort', [(.62,-.2), (.72,-.16), (.72,.14), (.55,.06), (0,.06)], base3((-.97,SY,SZ), UY, -UX), 'laiton_mat', 9)
    sp = [V3((-1.06, SY+(.1+.42*s)*math.cos(s*13), SZ+(.1+.42*s)*math.sin(s*13))) for s in np.linspace(0, 1, 13)]
    fil('Lame_ressort', sp, .04, 'acier_poli', 3)
Ms = base3((-1.24,SY,SZ), -UY, -UX)
Mp, ph36 = engrener(Ms, .05, 36, 12, 0.)
RS = pivot('roue_ressort', (-1.24,SY,SZ), C, -UX, UY); CA = pivot('came_marche', (-.95,KMY,SZ), C, -UX, UY)
with pris(RS):
    rouage('Roue_36', .05, 36, .11, Ms, 'laiton', .72, 4, .16)
    boite('Carre', (-1.4,SY,SZ), (.14,.17,.17), 'acier', 0.)
with pris(CA):
    rouage('Pignon_12', .05, 12, .13, Mp@Matrix.Rotation(ph36, 4, 'Z'), 'acier', .06, 0, .11)
    plaque('Came', [[(r*math.cos(a), r*math.sin(a)) for a, r in ((a, .34+.12*math.cos(a)) for a in np.linspace(0, 2*math.pi, 10)[:-1])]], .14, base3((-.95,KMY,SZ), -UY, -UX), 'acier', 0.)
with pris(C):
    baton('Arbre_ressort', (-.6,SY,SZ), (-1.36,SY,SZ), .09, 'acier', 6)
    baton('Arbre_came', (-.66,KMY,SZ), (-1.32,KMY,SZ), .07, 'acier_poli', 5)
    for y in (-2.4,-1.3,1.4,2.3):
        fil('Tendon_hanche', [(-.9,KMY,SZ+.42), (-.93,y,2.55)], .03, 'fer_noir', 3)

# ================= 7. capot gauche, bouclier, matricule, rustine
def capot(u, y, k=1.):
    """u : 0 bord bas gauche, 1 arête (un peu à droite) ; y le long du corps"""
    ys = (-2.95,-2.5,-1.8,-1.1); w = np.interp(y, ys, (.86,1.06,1.1,.9)); h = np.interp(y, ys, (.3,.62,.68,.42))
    a = rad(178)-u*rad(128); return V3((w*math.cos(a)*k, y, 3.15+h*math.sin(a)*k))
with pris(C):
    U = np.linspace(0, 1, 8); YS = (-2.95,-2.5,-1.8,-1.1)
    nappe('Capot', [[capot(u,y) for u in U] for y in YS], 'laiton', lambda q: (0, q[1], 3), lisse=60.)
    nappe('Capot_in', [[capot(u,y,.93) for u in U[::2].tolist()+[1]] for y in (-2.95,-2.0,-1.1)], 'bronze', lambda q: (q[0]*3, q[1], q[2]*3-6), lisse=60.)
    for y in (-2.95,): fil('Jonc_capot', [capot(u,y,1.01) for u in U[::2].tolist()+[1]], .055, 'bronze', 3, bouts=True)
   
    def nc(u, y): return (capot(u,y,1.1)-capot(u,y)).normalized()
    clou([capot(u,y,1.01) for u, y in ((.1,-2.75), (.1,-1.3), (.9,-2.75), (.9,-1.3), (.5,-2.82), (.5,-1.22))], [nc(u,y) for u, y in ((.1,-2.75), (.1,-1.3), (.9,-2.75), (.9,-1.3), (.5,-2.82), (.5,-1.22))], .075)
    # rustine de tôle sur l'ouïe, vis dépareillées
    nappe('Rustine', [[capot(u,y,1.035) for u in (.52,.66,.8,.93)] for y in (-2.55,-2.15,-1.75)], 'tole', lambda q: (0, q[1], 3))
    for u, y, a in ((.56,-2.47,.3), (.89,-1.83,1.8)): vis_f(capot(u,y,1.045), nc(u,y), .09, a)
    n = nc(.24,-1.85); p = capot(.24,-1.85)+n*.04; F = base3(p, -UY+n*n.y, n)
    plaque('Plaque', [rectangle(1.15, .42)], .05, F, 'fer_blanc', .01); texte('F·8023', F@Matrix.Translation((0,0,.035)), .27, 'encre', 0.)

# ================= 8. palpeurs de chuintement : deux fanions de clinquant
FA = {}
for s in (1,-1):
    b = V3((s*.55,-2.9,3.35)); d = V3((s*.42,-.68,.6)).normalized(); L = 2.5 if s > 0 else 2.2; e = b+d*L
    with pris(C): tour('Isolateur', [(0,-.16), (.19,.02), (.1,.08), (.14,.16), (0,.22)], repere(b, d), 'email_blanc' if s > 0 else 'email_bleu', 4)
    P = FA[s] = pivot('fanion_'+('d' if s > 0 else 'g'), b+d*.15, C)
    with pris(P):
        fil('Tige', [b, b+d*L*.55+V3((0,0,.12)), e], .045, 'acier', 4)
        u = V3((s*.25,.12,-1)).normalized(); v = V3((s*.3,-1,-.1)).normalized(); w_, h_ = (.95, .52) if s > 0 else (.8, .42)
        F_ = [e, e+v*w_+u*.04, e+v*w_*.7+u*h_*.5, e+v*w_+u*h_, e+u*h_*.9]
        maillage('Fanion', [tuple(x) for x in F_], [(0,1,2), (0,2,4), (4,2,3), (2,1,0), (4,2,0), (3,2,4)], 'fer_blanc' if s > 0 else 'laiton', lisse=10.)
        tour('Oeillet', [(0,-.08), (.09,0), (0,.08)], Matrix.Translation(e), 'bronze', 4)

# ================= 9. huit pattes à crochet, un tendon chacune
HY = (-2.45,-1.3,1.45,2.3); KY = (-4.3,-2.3,2.35,4.2); AY = (-5.0,-2.8,2.9,5.0); FY_ = (-5.25,-2.95,3.05,5.3)
KX = (3.2,4.0,4.1,3.35); AX = (5.0,6.1,6.2,5.2); FX = (5.55,6.75,6.85,5.75); KZ = (4.9,5.25,5.2,4.75)
PAT = {}
for s in (1,-1):
    for i in range(4):
        H = V3((s*.98, HY[i], 2.35)); K = V3((s*KX[i], KY[i], KZ[i])); A = V3((s*AX[i], AY[i], 1.55)); F = V3((s*FX[i], FY_[i], 0.))
        greffe = s < 0 and i == 3; m1 = 'cuivre' if greffe else 'acier'
        cu = pivot(f'femur_{i}{"d" if s > 0 else "g"}', H, C); ti = pivot(f'tibia_{i}{"d" if s > 0 else "g"}', K, cu); ta = pivot(f'tarse_{i}{"d" if s > 0 else "g"}', A, ti)
        o = (K-H).cross(UZ).normalized()                        # axe du genou
        with pris(C):
            disque('Hanche', H, UY, .3, .34, 'bronze', 4)
        with pris(cu):
            fil('Femur', [H, H.lerp(K, .5)+V3((0,0,.22)), K], .15, m1, 4, False, [1.25,1,.9])
            if i == 1: tour('Manchon', [(.14,0), (.22,.12), (.14,.42)], repere(H.lerp(K, .12), K-H), 'laiton' if not greffe else 'fer_noir', 5)
            disque('Genou', K, o, .28, .24, 'bronze', 6)
            up = V3((0,0,.42)); fil('Tendon', [H+V3((0,0,.3)), K+up*.82], .03, 'fer_noir', 3)
        with pris(ti):
            fil('Tibia', [K, K.lerp(A, .5)+V3((s*.2,0,.14)), A], .12, m1, 4, False, [1.15,1,.85])
            disque('Cheville', A, o, .21, .24, 'bronze' if i != 2 else 'laiton', 4)
            if greffe:
                for k in (1,): tour('Ligature', [(.12,-.035), (.19,0), (.12,.035)], repere(K.lerp(A, .36+.07*k), A-K), 'fer_noir', 6)
        with pris(ta):
            r = V3((F.x-A.x, F.y-A.y, 0)).normalized()
            Q = F-r*.12+V3((0,0,.5))
            fil('Tarse', [A, A.lerp(Q, .55)+r*.2+V3((0,0,.1)), Q], .1, 'fer_noir', 3)
            fil('Crochet', [Q, F+r*.2+V3((0,0,.24)), F-r*.3+V3((0,0,.05))], .1, 'acier', 3, False, [1.1,.9,.3])
            pp = V3((F.x-r.x*.12, F.y-r.y*.12, 0)); baton('Patin', pp+V3((0,0,.06)), pp+V3((0,0,.22)), .24, 'toile', 5, 1, .12)
        PAT[(s,i)] = (cu, ti, ta, H, K, A)

# point bas : le bec du crochet touche la tôle
zmin = min((o.matrix_world@v.co).z for o in bpy.context.scene.objects if o.type == 'MESH' and o.name.startswith('Crochet') for v in o.data.vertices)
for o in list(bpy.context.scene.objects):
    if o.type == 'MESH' and o.name.startswith('Crochet'):
        Mi = o.matrix_world.inverted()
        for v in o.data.vertices:
            w = o.matrix_world@v.co
            if w.z < .12: w.z = max(0., (w.z-zmin)*(.12/(.12-zmin))); v.co = Mi@w

# ---------------- ancres et émetteurs
ancre('regard', (0,-3.72,FZ), (0,-1,0), parent=C)
ancre('main', (0,.3,6.45), UZ, parent=C, cote='dos')
ancre('prise_vapeur', tuple(LIP+CD*.6), tuple(CD), parent=EC)
ancre('interaction', tuple(LIP+CD*1.2), tuple(-CD), parent=C, action='souffler_dans_ecope')
ancre('interaction', (0,DY,1.9), UZ, parent=C, action='donner_vieux_fil')
vapeur(tuple(LIP+CD*2.4), tuple(-CD), .08, .006, .6, 'vapeur', 0, EC)          # le jet de la bride, pris par le cornet
vapeur((0,TY+1.35,TZ-.95), (0,1,-.35), .1, .008, .25, 'vapeur', 3.0, C)          # vapeur détendue sous l'écope
vapeur((0,TY+1.3,TZ+2.0), (0,.4,1), .05, .004, .3, 'vapeur', 1.2, C)            # le sifflet
vapeur((0,TY+1.0,TZ-1.55), (0,0,-1), .02, .003, .05, 'goutte', .3, C)           # purge par gravité

# ================= 10. cycles
bpy.context.view_layer.update(); _inv = C.matrix_world.inverted()
def pattes(t=None, foulee=0., leve=0., bassin=(0,0,0), but=None):
    """t : marche à quatre et quatre ; sinon pieds posés en but(s, i) = (dx, dy, dz) du pied"""
    bpy.context.view_layer.update(); Mc = C.matrix_world@_inv
    for (s,i), (cu, ti, ta, H, K, A) in PAT.items():
        if t is not None:
            ph = (0. if (i % 2 == 0) == (s > 0) else .5)+.03*i
            patte(cu, ti, ta, H, K, A, t+ph, foulee, leve, .6, (0,0,1), bassin)
        else:
            d = V3(but(s,i)) if but else V3((0,0,0)); A1_ = A+d; H1 = Mc@H; K1 = cinematique2(H1, A1_, (K-H).length, (A-K).length, (0,0,1)); orienter(cu, H, K, H1, K1); orienter(ti, K, A, K1, A1_)
            W = _repos_monde(ta); ta.matrix_world = Matrix.Translation(A1_-A)@W; bpy.context.view_layer.update()
def rouages(cab):
    """cab : angle du cabestan en degrés ; la turbine tourne 105 fois plus vite, à l'inverse"""
    th = -105*cab; tourner(P0, z=th); tourner(TU); tourner(P1, z=-th/5); tourner(P2, z=th*3/70); tourner(P3, z=cab)
def cran(t, a, b): return float(lisse01(a, b, t))
def empoigne(s, k, yaw):
    """la patte avant monte prendre la poignée du cornet tourné de yaw"""
    cu, ti, ta, H, K, A = PAT[(s,0)]; Mc = C.matrix_world@_inv
    h = q+V3((s*.69,0,0))+CD*.1; h = CP+Matrix.Rotation(rad(yaw), 3, 'Z')@(h-CP)
    pt = V3((s*FX[0], FY_[0], 0.)); Ab = A.lerp(h+V3((s*1.25,-.2,.55))-V3((0,0,0)), k)
    Ab.z += 1.2*math.sin(math.pi*k)
    H1 = Mc@H; K1 = cinematique2(H1, Ab, (K-H).length, (A-K).length, (s*.6,-.5,.6)); orienter(cu, H, K, H1, K1); orienter(ti, K, A, K1, Ab)
    # le tarse se rabat : son crochet va de la cheville à la poignée
    tip = A.lerp(Ab, 1.); orienter(ta, A, pt, Ab, Ab+(pt-A).lerp(Mc@h-Ab, k).normalized()*(pt-A).length)

def repos(t):
    """6 s : la sifflette respire sur ses pattes, les pattes avant tournent l'écope d'un côté puis de l'autre sans trouver de souffle"""
    placer(C, dz=.12*onde(t,2)+.02*onde(t,7), rx=1.2*onde(t,1))
    k = cran(t,.12,.3)*(1-cran(t,.74,.9)); yaw = 32*math.sin(2*math.pi*cran(t,.28,.76))*k
    tourner(EC, z=yaw); rouages(0.); tourner(BO); tourner(FI); tourner(DV); tourner(CA); tourner(RS); placer(GU)
    tourner(FA[1], x=5*onde(t,9)*onde(t,1,.1), z=7*onde(t,3)); tourner(FA[-1], x=4*onde(t,11)*onde(t,1,.6), z=6*onde(t,2,.4))
    pattes()
    if k > 0:
        for s in (1,-1): empoigne(s, k, yaw)
def marche(t):
    """2,25 s, trois pas de 0,75 s : quatre pattes tiennent pendant que quatre avancent ; le ressort lâche sa roue, la came fait un tour par pas"""
    u = 3*t; d = (0, 0, .14*onde(u,2)); placer(C, dz=d[2], ry=1.8*onde(u), rz=1.5*onde(u,1,.25))
    tourner(EC, z=4*onde(u,1,.2)); rouages(0.); tourner(BO); tourner(FI); tourner(DV, z=5*onde(u,2)); tourner(CA, z=360*u); tourner(RS, z=-360*t); placer(GU)
    for s in (1,-1): tourner(FA[s], x=8*onde(u,2,.1*s), z=12*onde(u,1,.25*(1-s)))
    pattes(u, 1.45, .9, d)
def travail(t):
    """1,96 s, deux tours de cabestan (57 tr/min) : les huit ancrent, caisse basse ; la roue file, le cabestan tire, le barillet avance d'un cran, la pelote saute"""
    tr = .012*onde(t,13); placer(C, dz=-.55+tr, dy=.06*onde(t,1), rx=-2.2)
    rouages(720*t); tourner(BO, z=720*t); tourner(FI, z=60*(math.floor(t*6)+cran(t*6-math.floor(t*6), .7, .98))); placer(GU, dx=.28*onde(t,1)); tourner(CA); tourner(RS)
    k = math.floor(t*6); tourner(DV, z=60*(k+cran(t*6-k, 0, .45)))
    tourner(EC, z=3*onde(t,2)); tourner(FA[1], x=9*onde(t,12), z=4*onde(t,3)); tourner(FA[-1], x=6*onde(t,10,.3))
    pattes(but=lambda s,i: (.3*s, (-.35,-.15,.15,.35)[i], 0))
def peur(t):
    """1,6 s : la vapeur coupe d'un coup ; elle s'aplatit contre la bride, pattes rassemblées, et frissonne"""
    tr = onde(t,7); placer(C, dz=-1.15+.025*tr, rz=1.0*tr)
    tourner(EC); rouages(0.); tourner(BO); tourner(FI); tourner(DV); tourner(CA); tourner(RS); placer(GU)
    for s in (1,-1): tourner(FA[s], x=-24+2*tr, z=s*22)
    pattes(but=lambda s,i: (-.8*s, (.7,.2,-.2,-.7)[i], 0))
cycle('repos', 6., repos); cycle('marche', 2.25, marche, avance=round(3*1.45/.6/100, 4)); cycle('travail', 47/24, travail); cycle('peur', 1.6, peur)

exporter(dict(titre='Araignée tireuse de fil', resume='La sifflette : une roue à augets présentée aux fuites, un train de 105 et un cabestan de ventre pour redresser et affiner le vieux fil de cuivre.', espece='BES-MEN-ARAI', metier='tirer et recuire le fil des bobinages grillés', fiche='docs/bestiaire/menuaille/araignees-tireuses-de-fil.md'), taille=(14, 0, 0), tolerer=('Fente', 'Texte', 'Lumiere', 'Jour'), ao_dist=.9)
