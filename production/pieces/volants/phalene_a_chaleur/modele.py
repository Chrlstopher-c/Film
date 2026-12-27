"""Phalène à chaleur (BES-VOL-PHAL), limier de la Fonderie. 20 cm d'envergure, corps de 5 cm, 22 g.
Parti de forme : quatre lames de laiton en éventail, bord dentelé, qui se recouvrent ; corps court et dense portant sur le dos le mouvement
à nu (roue de 60, pignon de 12, deux bielles) ; deux antennes plates en crosse, l'une tordue ; une lame de queue debout.
Énergie : l'air chaud des fuites porte le plané, un ressort de 6 g fait le saut. Geste : posée tête en bas, les ailes respirent et les antennes cherchent.
Origine au plan des griffes : le mur est le plan y = 0. En vol le pivot 'corps' bascule de 90° (tête vers -Y, dos en haut).
Vue en essaim de vingt-quatre : comptée au triangle près (1 800 au plus)."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
from mathutils.geometry import tessellate_polygon
demarrer('phalene_a_chaleur', 'menuaille')

# ---------------- outils au triangle près
def feuille(nom, contours, Mx, mat, ep=.02, envers=True, dessous=None):
    """clinquant : une ou deux faces sans chant, trous permis. Z local = face du dessus"""
    pts = [(x, y) for c in contours for x, y in c]; n = len(pts)
    T = tessellate_polygon([[V3((x, y, 0)) for x, y in c] for c in contours]); F = []
    for t in T:
        a, b, c = (pts[i] for i in t); s = (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        F.append(list(t) if s > 0 else list(t)[::-1])
    o = maillage(nom, [(x, y, ep/2) for x, y in pts], F, mat, lisse=20); o.matrix_world = Mx
    if envers:
        q = maillage(nom+'_envers', [(x, y, -ep/2) for x, y in pts], [f[::-1] for f in F], dessous or mat, lisse=20); q.matrix_world = Mx
    return o
def fil(nom, pts, r, mat, n=3, bouts=False, rayons=None):
    return tuyau(nom, [V3(p) for p in pts], r, mat, lisse=False, n=n, bouts=bouts, rayons=rayons)
def rivet(p, n, r=.07, mat='bronze'):
    F = repere(p, n); V = [(r,0,0), (0,r,0), (-r,0,0), (0,-r,0), (0,0,r*.8)]
    maillage('Rivet', V, [(0,1,4), (1,2,4), (2,3,4), (3,0,4)], mat, lisse=20).matrix_world = F
def anneau(nom, rx, ry, c, larg, mat, n=10, a0=0., a1=360., ep=.05):
    """virole emboutie : bande fermée ou ouverte autour de l'axe Z, section ovale rx × ry"""
    V = []; F = []; A = np.radians(np.linspace(a0, a1, n+1))
    for a in A:
        for k, (dz, g) in enumerate(((-larg/2, -ep), (0, 0), (larg/2, -ep))):
            V.append((c[0]+(rx+g)*math.cos(a), c[1]+(ry+g)*math.sin(a), c[2]+dz))
    for i in range(n):
        for k in (0, 1):
            p = i*3+k; F.append((p, p+3, p+4, p+1))
    return maillage(nom, V, F, mat, lisse=60)

M = .03                                     # module 0,3 mm
def pignon(nom, z, c, mat, ph, bras=0):
    """roue dans le plan du dos, face vers l'arrière du mur (-Y) ; dents en scie, inscrite au contrôle"""
    rp = M*z/2; ra, rr = rp+M*.95, rp-1.1*M; L = []; g = 2*math.pi/z
    for i in range(z):
        a = i*g+ph
        L += [(rr*math.cos(a-.3*g), rr*math.sin(a-.3*g)), (ra*math.cos(a+.12*g), ra*math.sin(a+.12*g))]
    C = [L]
    for i in range(bras):
        a0 = 2*math.pi*i/bras+.15; a1 = a0+2*math.pi/bras-.3; ro, ri = rp-3.6*M, rp*.3
        C.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0, a1, 4)]+[(ri*math.cos(a), ri*math.sin(a)) for a in (a1-.1, a0+.1)])
    Mx = base3(c, (1,0,0), (0,-1,0)); o = feuille(nom, C, Mx, mat, .09, envers=False)
    ENGRENAGES.append(dict(o=o, m=M, z=z, ep=.09, tours=0., M=Mx.copy())); return o

# ---------------- ossature : le corps, centré à 1,25 cm du mur
YC = -1.25
corps = pivot('corps', (0, YC, 0))
ZW = .42; ZP = ZW-M*(60+12)/2               # arbre du barillet, arbre du vilebrequin (entraxe 10,8 mm)
YG = -2.2                                   # plan du train

with pris(corps):
    # ---- échine : deux longerons d'acier, traverses
    for s in (1, -1):
        fil('Longeron', [(.3*s,YC,-1.75), (.66*s,YC-.1,-.9), (.68*s,YC-.1,.9), (.34*s,YC,2.25)], .085, 'fer_noir', 3)
    for z, w in ((1.0, .66),):
        fil('Traverse', [(-w,YC-.1,z), (0,YC-.5,z), (w,YC-.1,z)], .06, 'fer_noir', 3)
    # ---- ventre (côté mur) : coque de laiton à deux pans, frappée du numéro
    V = [(x, y, z) for z, k in ((-1.6, .55), (-.7, 1.0), (1.2, 1.0), (2.0, .5)) for x, y in ((-.68*k, YC), (-.42*k, YC+.34*k+.06), (.42*k, YC+.34*k+.06), (.68*k, YC))]
    F = [(i*4+j, i*4+j+1, i*4+j+5, i*4+j+4) for i in range(3) for j in range(3)]
    maillage('Ventre', V, F, 'laiton_mat', lisse=30)
    SEG = dict(a=(-.09,.17,.09,.2), b=(.07,.02,.11,.18), c=(.07,-.18,.11,-.02), d=(-.09,-.2,.09,-.17), e=(-.11,-.18,-.07,-.02), f=(-.11,.02,-.07,.18), g=(-.09,-.015,.09,.015))
    for k, ch in enumerate(('abged', 'afgecd', 'abc', 'abgcd')):   # 2 6 7 3
        z0 = -.3+k*.34                                              # lu de la tête vers la queue
        for t in ch:
            x0, y0, x1, y1 = SEG[t]; yy = YC+.40+.012
            maillage('Numero', [(y0*1.1, yy, z0+x0), (y1*1.1, yy, z0+x0), (y1*1.1, yy, z0+x1), (y0*1.1, yy, z0+x1)], [(0,3,2,1)], 'encre', lisse=20)
    # ---- platine dorsale : porte les paliers du train
    feuille('Platine', [[(-.34,-1.35), (.34,-1.35), (.62,-.55), (.62,.75), (.4,1.3), (-.4,1.3), (-.62,.75), (-.62,-.55)]], base3((0,-1.82,0), (1,0,0), (0,-1,0)), 'bronze', .08)
    for s in (1, -1):
        for z in (.8,): fil('Entretoise', [(.52*s,YC-.1,z), (.52*s,-1.82,z)], .065, 'laiton_mat', 3)
        for z in (-.55, .75): rivet((.5*s,-1.86,z), (0,-1,0), .08, 'acier')
    # ---- barillet sous la grande roue : virole, lame du ressort visible par les bras
    B = base3((0,-1.82,ZW), (1,0,0), (0,-1,0))
    tour('Barillet', [(.8,0), (.8,.3)], B, 'fer_noir', n=12)
    feuille('Fond_barillet', [[(.8*math.cos(a), .8*math.sin(a)) for a in np.linspace(0, 2*math.pi, 13)[:-1]]], B@Matrix.Translation((0,0,.03)), 'trou', envers=False)
    sp = [(math.cos(a)*(.14+.6*a/17), -1.82-.12, ZW+math.sin(a)*(.14+.6*a/17)) for a in np.linspace(0, 16.6, 11)]
    balayage('Spiral', sp, [(-.025,-.08), (.025,-.08), (.025,.08), (-.025,.08)], 'acier_poli', haut=(0,-1,0))
    # ---- tête : grosse calotte emboutie, deux verres de visée cerclés, paupières de tôle, cloison de fer-blanc en arête de nez
    H = repere((0,YC-.12,-1.5), (0,-.12,-1))
    tour('Tete', [(.66,0), (.92,.45), (.66,1.05), (0,1.35)], H, 'laiton', n=7)
    tour('Collier', [(.56,-.16), (.86,0), (.68,.12)], H, 'fer_noir', n=7)
    feuille('Cloison', [[(-.05,.0), (.95,-.12), (1.3,.14), (1.05,.42), (.5,.48), (0,.22)]], base3((0,YC-.82,-2.0), (0,-.2,-1), (1,0,0)), 'fer_blanc', .06)
    for s in (1, -1):
        d = V3((.36*s,-.88,-.3)).normalized(); p = V3((.5*s,YC-.9,-2.22)); g = 1.0 if s > 0 else .93     # verre gauche remplacé, plus petit
        tour('Lunette', [(.38*g,-.4), (.47*g,.08), (.33*g,.14)], repere(p, d), 'laiton' if s > 0 else 'cuivre', n=7)
        tour('Verre', [(.42*g,.1), (.24*g,.23), (0,.28)], repere(p, d), 'verre_ambre', n=7)
        tour('Pupille', [(.11,.25), (0,.31)], repere(p, d), 'encre', n=5)
        fil('Paupiere', [p+d*.14+V3((-.4*s,0,.22)), p+d*.2+V3((0,0,.5*g)), p+d*.1+V3((.45*s,.05,.34))], .09, 'fer_noir', 3)
        tour('Douille', [(.17,-.1), (.12,.22)], repere((.5*s,YC-.14,-2.3), (.6*s,0,-1)), 'cuivre', n=5)
    # ---- abdomen : trois viroles à claire-voie, ressort et lest à découvert
    for k, (z, r) in enumerate(((1.3, .66), (1.72, .54), (2.1, .4))):
        anneau('Virole', r, r*.85, (0, YC-.08, z), .3, 'laiton' if k != 1 else 'cuivre', n=6)
        if k != 1: fil('Croisillon', [(-r,YC-.08,z), (r,YC-.08,z)], .05, 'bronze', 3)
    fil('Quille', [(0,YC-.08,.95), (0,YC-.08,2.55)], .07, 'fer_noir', 3)
    # fourreau de cuivre de la bille de plomb, sous l'abdomen
    fil('Fourreau', [(0,YC-.52,1.05), (0,YC-.45,2.2)], .1, 'cuivre', 5, True)
    tour('Bille', [(0,-.18), (.17,-.08), (.17,.08), (0,.18)], repere((0,YC-.51,1.4), (0,.06,1)), 'fonte', n=5)
    # ---- arbres et paliers
    fil('Arbre_barillet', [(0,-1.82,ZW), (0,YG-.14,ZW)], .075, 'acier_poli', 5, True)
    fil('Arbre_manivelle', [(0,-1.82,ZP), (0,YG-.2,ZP)], .055, 'acier_poli', 4, True)
    # pont du barillet : une barrette de laiton à deux vis, qui tient l'arbre
    fil('Pont', [(-.86,-1.84,ZW+.5), (-.72,YG-.12,ZW+.36), (0,YG-.12,ZW), (.3,YG-.12,ZW-.14)], .06, 'laiton', 3)
    rivet((-.86,-1.9,ZW+.5), (0,-1,0), .09, 'acier')
    # cliquet de remontage et son ressort, carré de remontoir rouge : la seule couleur
    fil('Cliquet', [(.82,-1.84,ZW+.62), (.78,YG,ZW+.55), (.66,YG,ZW+.62)], .05, 'acier', 3)
    fil('Bras_cliquet', [(.55,-1.82,ZW+.6), (.82,-1.84,ZW+.62)], .05, 'bronze', 3)
    tour('Carre', [(.14,0), (.14,.16), (0,.17)], base3((0,YG-.12,ZW), (1,0,0), (0,-1,0)), 'peinture_rouge', n=4)

# ---------------- train vivant : roue de 60 menante, pignon de 12 au vilebrequin
roue60 = pivot('barillet', (0,YG,ZW), corps, axe=(0,-1,0))
g = 2*math.pi/60
with pris(roue60):
    pignon('Roue_60', 60, (0,YG,ZW), 'laiton', -math.pi/2-.12*g, bras=5)
    rivet((.69,YG-.02,ZW+.47), (0,-1,0), .09, 'email_blanc')       # repère de remontage
vile = pivot('vilebrequin', (0,YG,ZP), corps, axe=(0,-1,0))
MAN = V3((0,YG-.16,ZP-.19))
with pris(vile):
    pignon('Pignon_12', 12, (0,YG,ZP), 'acier', math.pi/2+.3*2*math.pi/12)
    fil('Manivelle', [(0,YG-.16,ZP+.08), MAN], .075, 'fer_noir', 4, True)
    fil('Maneton', [MAN+V3((0,.04,0)), MAN+V3((0,-.14,0))], .05, 'acier_poli', 4, True)

# ---------------- quatre ailes en éventail, plissées au marteau : chaque brin est une arête, chaque secteur un pan qui prend sa lumière
def peau(nom, tris, Mx, faces_dessus):
    """tris : (matière, trois points (u, v, w)). Une maille par matière, facettes vives, normales orientées"""
    par = {}
    for mat, T in tris:
        a, b, c = T; s = (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        par.setdefault(mat, []).append(T if (s > 0) == faces_dessus else T[::-1])
    for mat, L in par.items():
        V = []; idx = {}; F = []
        for T in L:
            f = []
            for p in T:
                k = tuple(round(x, 4) for x in p)
                if k not in idx: idx[k] = len(V); V.append(p)
                f.append(idx[k])
            F.append(f)
        maillage(nom, V, F, mat, lisse=2).matrix_world = Mx
def aile(nom, s, E, a0, a1, R, mord=(), piece=False):
    """éventail de clinquant : angles en degrés depuis le travers (positif vers la queue), rayon par arête. s : côté"""
    p = pivot(nom, E, corps)
    def U(a, r): return (s*r*math.cos(math.radians(a)), r*math.sin(math.radians(a)))
    def W(a, r, w): return (*U(a, r), w)
    # plan légèrement incliné : la pointe s'écarte du mur. Repère orthonormé (un objet ne garde pas de cisaillement)
    eu = V3((1, -.05*s, 0)).normalized()
    Wx = Matrix(((eu.x,0,eu.y,E[0]), (eu.y,0,-eu.x,E[1]), (0,1,0,E[2]), (0,0,0,1)))   # (u, v) -> travers, queue ; w -> vers le spectateur
    n = 7; da = (a1-a0)/(n-1); bord = []
    for i in range(n):
        a = a0+i*da; k = i/(n-1); r = R*(.86+.14*math.sin(math.pi*min(1, k*1.25+.12)))
        if i in mord: r *= .84
        bord.append((a, r))
    pli = [.34 if i % 2 == 0 else -.08 for i in range(n)]
    O = (0., 0., .02)
    M1 = [W(a, r*.42, h*.55) for (a, r), h in zip(bord, pli)]
    M2 = [W(a, r*.73, h) for (a, r), h in zip(bord, pli)]
    TIP = [W(a, r, h*.7) for (a, r), h in zip(bord, pli)]
    haut = []; bas = []
    for i in range(n-1):
        a, r = bord[i]; rr = min(r, bord[i+1][1])
        Fe = W(a+da*.5, rr*.86, (pli[i]+pli[i+1])*.35)                  # feston du bord
        cuit = (nom == 'aile_avd' and i == 3) or (nom == 'aile_arg' and i == 1)     # laiton bleui où l'air chaud stagne
        ecaille = (i+len(nom)*(s+2)) % 7 == 3                          # émail parti, le métal reparaît
        int_ = (O, M1[i], M1[i+1])
        mil = ((M1[i], M2[i], M2[i+1]), (M1[i], M2[i+1], M1[i+1]))
        ext = ((M2[i], TIP[i], Fe), (M2[i], Fe, M2[i+1]), (M2[i+1], Fe, TIP[i+1]))
        haut.append(('laiton_mat', int_))
        haut += [('laiton' if i % 3 != 1 else 'laiton_mat', T) for T in mil]
        haut += [('bronze' if cuit else 'laiton', T) for T in ext]
        dec = lambda T: tuple((x, y, w-.035) for x, y, w in T)
        bas.append(('laiton_mat', dec(int_)))
        bas += [('laiton_mat' if ecaille else 'email_blanc', dec(T)) for T in mil]
        bas += [('laiton_mat', dec(ext[0])), ('email_blanc' if i % 2 == 0 else 'laiton_mat', dec(ext[1])), ('laiton_mat', dec(ext[2]))]
    with pris(p):
        peau('Aile', haut, Wx, True); peau('Aile', bas, Wx, False)
        def q(P, h=.04): return Wx@V3((P[0], P[1], P[2]+h))
        # côte maîtresse au bord d'attaque, brins sur les arêtes hautes
        fil('Cote', [q((*U(a0-6, .1), 0)), q(M2[0], .02), q(TIP[0], .0)], .12, 'fer_noir', 3, rayons=[1.3, .9, .35])
        for i in (2, 4):
            fil('Brin', [q((*U(bord[i][0], .2), 0), .02), q(M2[i], .025), q(TIP[i], .0)], .065, 'bronze', 3, rayons=[1.2, .9, .35])
        # emplanture : noix et corne de bielle
        fil('Noix', [V3(E)+V3((0,.02,-.22)), V3(E)+V3((0,.02,.22))], .16, 'bronze', 3, True)
        corne = V3((E[0]-s*.1, YG-.2, E[2]+.02))
        fil('Corne', [V3(E), V3((E[0]-s*.02, E[1]-.2, E[2]+.02)), corne], .065, 'acier', 3)
        if piece:   # reprise à la Fonderie : pièce de cuivre rouge de travers, cousue de quatre rivets
            i = 2; quad = [M1[i], M2[i], M2[i+1], M1[i+1]]
            c = tuple(sum(v[k] for v in quad)/4 for k in range(3))
            Q = [tuple(c[k]+(v[k]-c[k])*f for k in range(3)) for v, f in zip(quad, (.7, .92, .62, .85))]
            Q = [(x, y, w+.05) for x, y, w in Q]
            peau('Rustine', [('cuivre', (Q[0], Q[1], Q[2])), ('cuivre', (Q[0], Q[2], Q[3]))], Wx, True)
            for P in Q[:3]: rivet(q(P, -.02), (0,-1,0), .14, 'acier_poli')
    return p, corne

# avant (vers la tête, en bas quand elle est posée) et arrière, séparées par un jour où passe la griffe du milieu
AILES = []
for s in (1, -1):
    av = aile('aile_av'+('d' if s > 0 else 'g'), s, (.72*s, -1.86, -.42), -43, 4, 10.0 if s > 0 else 9.85, mord=(4,) if s < 0 else ())
    ar = aile('aile_ar'+('d' if s > 0 else 'g'), s, (.72*s, -1.6, .42), 14, 58, 8.8, mord=(2,) if s > 0 else (), piece=s < 0)
    AILES += [(av, s, 1), (ar, s, 0)]

# ---------------- bielles : du maneton aux cornes des ailes avant ; une biellette lie avant et arrière
for k, ((p, corne), s, av) in enumerate(AILES):
    if av:
        a = MAN+V3((0,-.04-.05*(s < 0),0))
        o = fil('Bielle', [a, corne], .045, 'acier_poli', 3, True)
        viser(o, vile, a, p, corne)
for s in (1, -1):
    pav = [q for q in AILES if q[1] == s and q[2]][0][0]; arr = [q for q in AILES if q[1] == s and not q[2]][0][0]
    o = fil('Biellette', [pav[1], arr[1]], .035, 'acier', 3, True); viser(o, pav[0], pav[1], arr[0], arr[1])

# ---------------- antennes bilames : deux lames soudées, laiton et fer, en crosse, 7 cm
def ruban(nom, pts, larg, matg, matd, ep=.05):
    V = []; P = [V3(p) for p in pts]; n = len(P)
    for i, p in enumerate(P):
        t = (P[min(i+1, n-1)]-P[max(i-1, 0)]).normalized(); c = t.cross(V3((0,-1,0))).normalized()
        w = larg*(1 if i < n-1 else .55)
        V.append([p+c*w/2, p, p-c*w/2])
    for k, mat in ((0, matg), (1, matd)):
        vv = [v for r in V for v in (r[k]+V3((0,-ep/2,0)), r[k+1]+V3((0,-ep/2,0)))]; F = []
        for i in range(n-1): F.append((2*i, 2*i+1, 2*i+3, 2*i+2))
        for sens, dy in ((1, -ep/2), (-1, ep/2)):
            vv = [V3((v.x, v.y, v.z)) for r in V for v in (r[k], r[k+1])]
            G = []
            for i in range(n-1):
                f = (2*i, 2*i+1, 2*i+3, 2*i+2)
                nrm = (vv[f[1]]-vv[f[0]]).cross(vv[f[3]]-vv[f[0]])
                G.append(f if (nrm.y < 0) == (sens > 0) else f[::-1])
            maillage(nom, [(v.x, v.y+dy, v.z) for v in vv], G, mat, lisse=40)
ANT = []
for s in (1, -1):
    if s > 0: pts = [(.36,-2.25,.0), (.85,-2.45,-1.25), (1.6,-2.62,-2.3), (2.55,-2.7,-2.95), (3.5,-2.7,-2.95), (4.2,-2.64,-2.15), (3.75,-2.6,-1.2)]
    else:     pts = [(-.36,-2.25,.0), (-.8,-2.45,-1.35), (-1.45,-2.6,-2.55), (-2.6,-2.74,-3.65), (-3.45,-2.6,-3.0), (-4.3,-2.3,-2.9), (-4.7,-2.2,-2.25)]   # tordue d'un choc
    pts = [(x, y+.82 if i == 0 else y+.82-min(i,3)*.2, z-2.3 if i else -2.2) for i, (x, y, z) in enumerate(pts)]
    p = pivot('antenne_d' if s > 0 else 'antenne_g', pts[0], corps); ANT.append((p, s))
    with pris(p):
        ruban('Antenne', pts, .46, 'laiton', 'fer_noir')
        fil('Soie', [pts[0], pts[1]], .12, 'acier', 3)

# ---------------- queue : lame verticale sur deux pointes
queue = pivot('queue', (0,YC-.08,2.45), corps, axe=(0,-1,0))
with pris(queue):
    T = base3((0,YC-.08,2.45), (0,0,1), (1,0,0))           # u vers l'arrière, v vers le dos
    if (T.to_3x3()@V3((0,1,0))).y > 0: T = base3((0,YC-.08,2.45), (0,0,1), (-1,0,0))
    C = [(0,-.14), (.5,-.42), (1.75,-.3), (2.25,.35), (2.3,1.55), (1.95,1.9), (1.45,1.5), (.9,1.6), (.1,.3)]
    feuille('Derive', [C, [(.95,.15), (1.7,.2), (1.8,.95), (1.3,.8)]], T, 'fer_blanc', .06, dessous='fer_blanc')
    fil('Cadre_derive', [T@V3((u, v, 0)) for u, v in ((0,-.1), (.1,.3), (.9,1.6), (1.95,1.9), (2.3,1.55))], .06, 'fer_noir', 3)
    fil('Axe_derive', [(.0,YC-.36,2.45), (.0,YC+.2,2.45)], .065, 'acier_poli', 4, True)
# levier du bilame vers le gouvernail
with pris(corps):
    fil('Tirant', [(.3,YC-.55,-1.2), (.36,YC-.6,1.0), (.14,YC-.3,2.45)], .03, 'cuivre', 3)
    fil('Guide', [(.36,YC-.6,1.0), (.4,YC-.1,.95)], .04, 'bronze', 3)

# ---------------- six griffes d'acier à ressort, jusqu'au mur : elles débordent la voilure ou passent dans ses jours
GRIF = []
for s in (1, -1):
    for k, (z0, K0, F0) in enumerate(((-.9, (2.2,-3.0), (3.5,-4.9)), (.05, (3.1,.62), (5.6,.95)), (.9, (1.9,3.1), (3.2,5.2)))):
        H = V3((.65*s, YC-.09, z0))
        p = pivot(f'griffe_{"d" if s > 0 else "g"}{k}', H, corps); GRIF.append((p, s, k))
        greffe = s < 0 and k == 1
        with pris(p):
            K = V3((K0[0]*s, YC+.05, K0[1])); F_ = V3((F0[0]*s, -.24, F0[1]))
            fil('Patte', [H, K, F_], .11, 'cuivre' if greffe else 'fer_noir', 3, rayons=[1.45, 1.15, .8])
            rivet(K+V3((0,-.06,0)), (0,-1,0), .19, 'laiton')                  # axe du genou
            d = V3((F_.x-K.x, 0, F_.z-K.z)).normalized(); t = V3((-d.z, 0, d.x))*(1 if k == 2 else -1)*s
            fil('Crochet', [F_-d*.2, F_+d*.55+t*.2+V3((0,.14,0)), F_+d*.2+t*.65+V3((0,.23,0))], .09, 'acier_poli', 3, rayons=[1.3, 1.1, .25])
bpy.context.view_layer.update()

# ---------------- cycles
def poser(bas=0., roul=0., dy=0., av=0., ar=None, ant=0., antz=0., q=0., tr=0., gr=0., ouv=0.):
    """bas : bascule (0 posée, -90 en vol). av, ar : levée des ailes (degrés, positif vers le dos). tr : tours du barillet. gr : griffes repliées"""
    ar = av if ar is None else ar
    placer(corps, dy=dy, rx=bas, ry=roul)
    for (p, corne), s, avant in AILES: tourner(p, z=-s*(av if avant else ar))
    for p, s in ANT: tourner(p, x=ant*(1 if s > 0 else .7), y=s*antz)
    tourner(queue, z=q)
    tourner(roue60, z=-360*tr); tourner(vile, z=360*5*tr)
    for p, s, k in GRIF: tourner(p, y=-s*gr, z=-s*ouv*(1, .7, .8)[k])
def repos(t):       # posée : les ailes respirent, l'arrière en retard ; les antennes cherchent la source l'une après l'autre
    poser(av=3.5+3.5*onde(t, 2), ar=2+3*onde(t, 2, -.14), ant=4*onde(t, 3), antz=7*onde(t), q=5*onde(t, 12)*max(0, onde(t, 1, .1)))
cycle('repos', 4.0, repos)
def marche(t):      # plané : dièdre fixe, deux virages ; le dessous blanc se montre en éclair
    v = onde(t); r = 48*math.copysign(abs(v)**3, v)
    poser(bas=-90+3*onde(t, 2), roul=r, av=25+1.5*onde(t, 6), ar=16+1.5*onde(t, 6, .2), ant=-3, antz=-9+2*onde(t, 3), q=-r*.4+3*onde(t, 9), gr=38)
cycle('marche', 3.0, marche, avance=12.9)
def travail(t):     # saut : elle lâche la paroi, le ressort rend douze battements par seconde, puis elle se raccroche
    e = math.sin(math.pi*t); e2 = e*e; c = math.cos(2*math.pi*15*t); c2 = math.cos(2*math.pi*15*t-.9)
    poser(bas=-62*e2, dy=-7*e, av=4+(6+36*e)*c, ar=3+(5+30*e)*c2, ant=-6*e, antz=-6*e, q=7*e*onde(t, 6), tr=3*t, gr=34*min(1, e*3))
cycle('travail', 1.25, travail)
def froid(t):       # paroi froide : à plat, ailes retombées contre le mur, les bilames relâchent les crochets
    j = max(0, onde(t))**10
    poser(av=-7+1.2*j, ar=-6, ant=-12+5*j, antz=16, q=14, ouv=13, gr=-9)
cycle('froid', 6.0, froid)
neutre(); bpy.context.view_layer.update()

ancre('regard', (0, YC-.95, -2.3), (0, -.3, -1), parent=corps)
exporter(dict(titre='Phalène à chaleur', espece='Phalène à chaleur (BES-VOL-PHAL)', metier='trouve la chaleur perdue et désigne le mur',
    resume="Quatre lames de laiton en éventail sur un ressort de six grammes : lâchée à la nuit, elle se pose où la paroi est tiède. Le matin, un vannier vient.",
    fiche='docs/bestiaire/volants/nuee-de-phalenes.md'),
    au_sol=False, tolerer=('Numero', 'Rustine'))

import collections
_c = collections.Counter()
for o in bpy.data.objects:
    if o.type == 'MESH': _c[o.name.split('.')[0]] += sum(len(f.vertices)-2 for f in o.data.polygons)
print('DECOMPTE', dict(_c.most_common()))
