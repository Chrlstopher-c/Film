import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
# Allumeur de lampes BES-VOL-ALLUM, individu « Coupelle-Fêlée » : un fuseau roussi, un fuseau neuf.
# Parti de forme : un gros ovale couché et léger ; dessous, une quille grêle et un barillet de laiton ;
# un seul bras en zigzag qui descend vers une coupelle minuscule ; en poupe, gouvernes et deux petites hélices.
demarrer('allumeur', 'creature', tol=.17)
import meca
_vis = meca.vis
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=False):     # têtes carrées allégées : elles font moins d'un centimètre
    tour('Vis', [(r*1.3, -r*.25), (r*.95, r*1.2), (0, r*1.25)], repere(p, n, (p[0]*7+p[2]*13) % 3.1), mat, 4)
meca.vis = vis
def roue(nom, m, z, ep, Mx, mat, tours=0., parent=None, trou=0., bras=0, **k):
    rp = m*z/2; g = 2*math.pi/z
    L = [[(r*math.cos(i*g+d*g), r*math.sin(i*g+d*g)) for i in range(z) for d, r in ((-.34, rp-1.16*m), (-.14, rp+m), (.14, rp+m), (.34, rp-1.16*m))]]
    if trou: L.append(cercle(0, 0, trou*(.75 if m < .1 else 1), 8))
    if bras:
        ro = rp-2.6*m; ri = max(trou*2.2, rp*.24); w = .07*rp+.2*m
        for i in range(bras):
            a0 = 2*math.pi*i/bras; a1 = a0+2*math.pi/bras
            L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, 5)]+[(ri*math.cos(a), ri*math.sin(a)) for a in (a1-w/ri, a0+w/ri)])
    o = plaque(nom, L, ep, Mx, mat, 0.)
    r = rotor(o, tours, parent=parent) if tours or parent else o
    meca.ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy())); return r
meca.roue = roue
def rivets(P, N, r, mat='bronze'):
    V = []; F = []
    for p, n in zip(P, N):
        M = repere(p, n); b = len(V)
        for q, z in ((1., -.3), (.72, .45)): V += [tuple(M@V3((r*q*math.cos(a), r*q*math.sin(a), r*z))) for a in np.arange(5)*1.2566]
        V.append(tuple(M@V3((0, 0, r*.66))))
        for i in range(5): j = (i+1) % 5; F += [[b+i, b+j, b+5+j, b+5+i], [b+5+i, b+5+j, b+10]]
    return maillage('Rivets', V, F, mat, lisse=75.)
_barre = barre
def barre(nom, a, b, r, mat, bv=.04, n=None):
    if r >= .9: return _barre(nom, a, b, r, mat, bv, n)
    a, b = V3(a), V3(b); L = (b-a).length; return tour(nom, [(0,0), (r,0), (r,L), (0,L)], repere(a, b-a), mat, n or 6)
import random; rnd = random.Random(931)
C = V3((0, 0, 232)); AY, RA = 110., 80.
ZB = C.z - RA; ZT = C.z + RA
ZCAB = ZT + 24.; S = V3((0, -6, 112)); E1 = S+V3((0, -28.7, -41)); W = E1+V3((0, 25, -43.3)); H = W+V3((0, -43.3, -25))

# ================= pivots principaux
nac = pivot('nacelle', (0, 0, ZCAB))

# ---------------- surface de la vessie
def rayon(y, th):
    t = max(-1, min(1, y/AY)); base = RA*math.sqrt(max(1-t*t, 0))**1.0
    g = (th/(math.pi/6)) % 1.
    bulge = 1+.06*math.sin(math.pi*g)**.55-.034
    n = math.sin(y*.13+th*3.1)*math.sin(y*.047-th*5.3)*.55+math.sin(y*.31+th*11)*.18
    return max(base*bulge+n*min(1, base/30), .6)
def pe(y, th, off=0.):
    r = rayon(y, th)+off
    return V3((r*math.cos(th), y, C.z+r*math.sin(th)))
def ne(y, th):
    d = V3((math.cos(th), 0, math.sin(th))); t = max(-.999, min(.999, y/AY)); r = RA*math.sqrt(1-t*t)
    n = V3((d.x*r/RA**2, y/AY**2, d.z*r/RA**2)); return n.normalized()
def grille(nom, y0, y1, th0, th1, ny, nth, off, mat, jupe=None):
    V = []; F = []; U = []
    for i in range(ny+1):
        u = i/ny
        y = y0+(y1-y0)*u
        for j in range(nth+1):
            th = th0+(th1-th0)*j/nth; V.append(tuple(pe(y, th, off))); U.append((y*.01, th*.8))
    w = nth+1
    for i in range(ny):
        for j in range(nth): a = i*w+j; F.append([a, a+w, a+w+1, a+1][::-1])
    if jupe is not None:                 # rebord rabattu jusque dans la tôle porteuse
        bord = [j for j in range(w)]+[i*w+nth for i in range(1, ny+1)]+[ny*w+j for j in range(nth-1, -1, -1)]+[i*w for i in range(ny-1, 0, -1)]
        b0 = len(V)
        for k in bord:
            i, j = divmod(k, w); y = y0+(y1-y0)*i/ny; th = th0+(th1-th0)*j/nth; V.append(tuple(pe(y, th, jupe))); U.append((y*.01, th*.8))
        m = len(bord)
        for k in range(m): F.append([bord[k], bord[(k+1) % m], b0+(k+1) % m, b0+k])
    o = maillage(nom, V, F, mat, U, lisse=65.)
    n0 = o.data.polygons[(ny//2)*nth+nth//2]
    mid = pe((y0+y1)/2, (th0+th1)/2)-V3((0, (y0+y1)/2, C.z))
    if n0.normal.dot(mid) < 0:
        for p in o.data.polygons: p.flip()
    return o
YM = AY*.985
with pris(nac):
    # 12 fuseaux d'amiante étamée
    mats = ['zinc','tole']*6
    for k in range(12):
        th0 = k*math.pi/6; th1 = th0+math.pi/6
        m = mats[k]
        if k == 11: m = 'peinture_creme'        # fuseau neuf, clair, qu'on voit de loin (flanc bas droit)
        if k in (8, 10): m = 'toile'
                    # ventre noirci par ses propres lampes, roussi à côté du fuseau neuf
        if k == 9: m = 'tole_rouillee'
        grille(f'Fuseau_{k}', -YM, YM, th0, th1, 26, 6, 0, m)
    # coutures serties au goudron
    ys = [-YM+i*(2*YM)/26 for i in range(27)]
    for k in range(12):
        th = k*math.pi/6
        tuyau(f'Couture_{k}', [pe(y, th, .25) for y in ys], .75, 'bitume', lisse=False, n=4)
    V = []; F = []
    def agrafe(p, t, n, L=2.6, w=1.0, h=.45):
        t = t.normalized(); s = n.cross(t).normalized(); b = len(V)
        for a, c, d in ((-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)):
            V.append(tuple(p+t*a*L*.5+s*c*w*.5*(1 if d == 0 else .7)+n*(d*h-.1)))
        for q in ((4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)): F.append([b+i for i in q])
    for k in range(12):
        th = k*math.pi/6
        for i in range(9):
            y = -94+i*22.6+(k % 2)*8
            agrafe(pe(y, th, .9), pe(y+1, th, .9)-pe(y-1, th, .9), ne(y, th), 2.2+rnd.random(), 1.2)
    maillage('Agrafes', V, F, 'fer_blanc', lisse=30.)
    # embouts de laiton (coque de proue et de poupe)
    for s in (-1, 1):
        M = repere((0, s*(AY-9), C.z), (0, s, 0))
        tour('Calotte', [(36,-4),(35,1.2),(28,5.6),(18,9.2),(9,11.2),(0,11.8)], M, 'laiton_mat', n=36)
        for a in np.arange(10)*math.pi/5+.3:
            tuyau('Nervure_calotte', [M@V3((q*math.cos(a), q*math.sin(a), z)) for q, z in ((35.2,1.3),(28,5.9),(18,9.5),(13,10.6))], .55, 'laiton', lisse=False, n=4)
        tour('Jonc', [(36.5,-4.4),(38,-3.4),(36.5,-2.0),(35,-2.8)], M, 'laiton', n=36)
        nn_ = 14 if s < 0 else 10
        rivets([M@V3((31*math.cos(a), 31*math.sin(a), 4.2)) for a in np.arange(nn_)*2*math.pi/nn_], [M.to_3x3()@V3((0, 0, 1))]*nn_, .9, 'acier')

# ---------------- manomètre-regard en proue, soupape, purge
with pris(nac):
    N = V3((0, -1, -.06)).normalized(); OE = V3((0, -AY-5.0, C.z-1))
    barre('Col_capsule', (0, -AY+4, C.z-1), OE+N*.5, 6.0, 'laiton_mat')
    Mx = base3(OE, UX, N)
    tour('Fond_oeil', [(0,-1.4),(13.4,-1.4),(13.4,.4),(0,.4)], Mx, 'fer_noir', n=24)
    cadran(Mx, 12.0, 10, 7.5, 4.2, divisions=20, animer=(.06, .7))
    tour('Orbite', arrondir([(12.8,-1.5),(16.2,-1.5),(17.0,.4),(15.6,3.6),(13.9,3.8),(12.9,2.0)], .3), Mx, 'fer_noir', n=28)
    tour('Iris', [(3.9,5.15),(3.9,5.7),(2.5,5.95),(2.3,5.5)], Mx, 'bronze', 20)
    tour('Pupille', [(2.3,5.5),(1.6,6.6),(0,6.9)], Mx, 'encre', 14)
    rivets([Mx@V3((15.1*math.cos(a), 15.1*math.sin(a), 3.5)) for a in np.arange(10)*.628+.3], [N]*10, .8, 'laiton')
    plaque_id((0, -AY-6.4, C.z-30.5), N, [('BES-VOL', 2.0), ('AL 0931', 2.6)], 16, 6.8, mat='fer_blanc')
    barre('Support_plaque', (0, -AY+2, C.z-24), (0, -AY-6.6, C.z-30.6), 1.2, 'fer_noir')
# paupières de laiton : elles protègent la glace de la flamme, et disent la peur, le sommeil, l'effort
LP = []
for nom, e0, e1 in (('paupiere_h', 34, 82), ('paupiere_b', -76, -40)):
    pp = pivot(nom, OE, nac, UX); LP.append(pp)
    with pris(pp):
        RL = 17.8; V = []; F = []; nu, nv = 12, 4
        def sph(az, el, r): a, e = math.radians(az), math.radians(el); return OE+V3((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))*r
        for r in (RL, RL-.7):
            for j in range(nv+1):
                for i in range(nu+1): V.append(tuple(sph(-72+144*i/nu, e0+(e1-e0)*j/nv, r)))
        NW = nu+1; off = NW*(nv+1)
        for j in range(nv):
            for i in range(nu):
                q = [j*NW+i, j*NW+i+1, (j+1)*NW+i+1, (j+1)*NW+i]; F.append(q); F.append([off+k for k in q[::-1]])
        bord = list(range(NW))+[j*NW+nu for j in range(1, nv+1)]+[nv*NW+i for i in range(nu-1, -1, -1)]+[j*NW for j in range(nv-1, 0, -1)]
        for k in range(len(bord)): i0, i1 = bord[k], bord[(k+1) % len(bord)]; F.append([i1, i0, off+i0, off+i1])
        maillage('Paupiere', V, F, 'laiton', lisse=55.)
        el = e0 if nom == 'paupiere_h' else e1
        tuyau('Levre', [sph(a, el, RL+.1) for a in np.linspace(-72, 72, 13)], .9, 'cuivre', lisse=False, n=5)
        rivets([sph(a, (e0+e1)/2, RL+.1) for a in (-48, 0, 48)], [(sph(a, (e0+e1)/2, RL+.1)-OE).normalized() for a in (-48, 0, 48)], .8, 'bronze')
        for sx in (-1, 1):
            q = sph(sx*72, el, RL-.3); barre('Bras_paupiere', OE+V3((sx*17.0, 0, 0)), q, .9, 'fer_noir', n=6)
with pris(nac):
    for sx in (-1, 1):
        tourillon(OE+V3((sx*17.2, 0, 0)), UX, 2.0, 2.6, 'laiton', n=4, gr=False)
        barre('Ferrure_oeil', OE+V3((sx*17.2, 0, 0)), V3((sx*19, -AY+11, C.z)), 1.1, 'fer_noir', n=6)
with pris(nac):
    # soupape au sommet avant
    yv = -44; p = pe(yv, math.pi/2)
    tour('Siege_soupape', [(9,-2),(9,1.5),(5,2.5),(4,7),(5.2,7.6),(5.2,9),(0,9)], repere(p, UZ), 'laiton', n=20)
    rivets([p+V3((7.2*math.cos(a), 7.2*math.sin(a), 1.4)) for a in np.arange(6)*1.047], [UZ]*6, .6, 'acier')
    ressort(p+UZ*9, p+UZ*18, 2.6, .45, 4, 'acier')
    barre('Tige_soupape', p+UZ*8, p+UZ*21, .7, 'acier_poli'); tour('Chapeau', [(0,0),(3.6,0),(3.0,1.6),(0,2.4)], repere(p+UZ*19, UZ), 'laiton')
    conduite([p+V3((4, 0, 4)), p+V3((11, 2, 5)), p+V3((13, 2, 11))], .9, 'cuivre')
    vapeur(p+V3((13, 2, 12)), (0, 0, 1), debit=.15, taille=.05, vitesse=.4, rythme=.2, parent=nac)
    # bouchon de purge à la base
    q = pe(30, -math.pi/2)
    tour('Col_purge', [(7,-1.5),(7,1),(4.5,2),(4.5,6),(5.8,6.4),(5.8,9.6),(0,9.6)], repere(q, -UZ), 'bronze', n=18)
    rivets([q+V3((5.6*math.cos(a), 5.6*math.sin(a), -1.0)) for a in np.arange(5)*1.2566], [-UZ]*5, .55, 'acier')
    for a in range(2):
        barre('Oreille', q+V3((-6.5, 0, -8)), q+V3((6.5, 0, -8)), 1.0, 'bronze')
    ancre('interaction', q+V3((0, 0, -10)), (0, -1, 0), action='recharger_hydrogene')

# ---------------- rustines datées, pochoirs
def courbe_texte(txt, y0, th0, h, mat, miroir, off=.35):
    o = texte(txt, Matrix.Identity(4), h, mat, ep=.5)
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    co = [v.co.copy() for v in me.vertices]; F = [list(p.vertices) for p in me.polygons]
    V = [tuple(pe(y0+c.x*miroir, th0+c.y/RA*miroir, off+c.z)) for c in co]
    q = maillage('Pochoir', V, F, mat, lisse=40.)
    if miroir < 0: pass
    return q
def rustine(nom, y, th, ly, lth, mat, date=None, off=.55, riv=True):
    o = grille(nom, y-ly/2, y+ly/2, th-lth/2, th+lth/2, 6, 5, off, mat, jupe=-.8)
    if riv:
        pts = []; nn = []
        for i in range(4):
            for dth in (-.43, .43): yy = y-ly*.43+ly*.86*i/3; t = th+dth*lth; pts.append(pe(yy, t, off+.1)); nn.append(ne(yy, t))
        for j in (1,):
            for dy in (-.43, .43): t = th-lth*.43+lth*.86*j/2; yy = y+dy*ly; pts.append(pe(yy, t, off+.1)); nn.append(ne(yy, t))
        rivets(pts, nn, .75, 'bronze')
    return o
with pris(nac):
    rustine('Rustine_A', -34, .12, 34, .36, 'tole_rouillee')
    rustine('Rustine_B', 46, .52, 24, .26, 'tole_rouillee')
    rustine('Rustine_C', 8, math.pi-.2, 40, .34, 'tole')
    rustine('Rustine_D', -52, math.pi+.55, 26, .3, 'tole')
    rustine('Rustine_E', 60, math.pi-.55, 20, .2, 'fer_blanc')
    for y, th, txt in ((-34, .12, 'R 0394'), (46, .52, 'R 0411'), (8, math.pi-.2, 'R 0402')):
        side = 1 if math.cos(th) > 0 else -1
        if y != 46: courbe_texte(txt, y, th, 6.0, 'encre', side, off=.75)
    for th, side in ((.3, 1), (math.pi-.56, -1)):
        courbe_texte('AL 0931', 2 if side < 0 else 13, th, 16, 'encre', side, off=.8)
    courbe_texte('FONDERIE', 10, .02, 8, 'encre_rouge', 1)

# ---------------- sangles de maille et suspentes, quille
def anneau(y, mat, larg, off, nom):
    ths = np.linspace(0, 2*math.pi, 41)
    for dy in (-larg/2, larg/2): tuyau(nom+'_lisiere', [pe(y+dy, t, off+.2) for t in ths], .65, 'acier', lisse=False, n=3, bouts=False)
    V = []; F = []
    for i, t in enumerate(ths):
        for dy in (-larg/2, larg/2): V.append(tuple(pe(y+dy, t, off)))
    for i in range(40):
        a = 2*i; F.append([a, a+1, a+3, a+2])
    o = maillage(nom, V, F, mat, lisse=60.)
    if o.data.polygons[10].normal.z < 0:
        for p in o.data.polygons: p.flip()
    pts = [pe(y, t, off+.3) for t in np.linspace(.15, 2*math.pi+.15, 11)[:-1]]
    rivets(pts, [ne(y, t) for t in np.linspace(.15, 2*math.pi+.15, 11)[:-1]], 1.0, 'laiton')
KZ = ZB-13.
with pris(nac):
    for y in (-46, 46): anneau(y, 'mailles', 7, 1.7, f'Sangle_{y}')
    # sangle longitudinale du dos
    for dx in (-.045, .045):
        tuyau('Sangle_dos', [pe(y, math.pi/2+dx, 2.0) for y in np.linspace(-95, 95, 25)], .8, 'acier', lisse=False, n=5)
    for y in np.linspace(-80, 80, 9):
        if abs(y+44) < 12: continue
        barre('Barrette', pe(y, math.pi/2+.06, 2.0), pe(y, math.pi/2-.06, 2.0), .7, 'laiton_mat')
    # quille : deux tubes, traverses
    for x in (-3.4, 3.4): tuyau('Quille', [V3((x, -74, KZ+4)), V3((x, -52, KZ)), V3((x, 56, KZ)), V3((x, 76, KZ+5))], 1.25, 'fer_noir', lisse=False, n=8)
    for y in (-72, -52, -30, 0, 28, 56, 74):
        barre('Traverse_quille', (-4.6, y, KZ+(4 if abs(y) > 70 else 0)), (4.6, y, KZ+(4 if abs(y) > 70 else 0)), .75, 'laiton_mat')
        for x in (-4.6, 4.6): vis((x, y, KZ+(4 if abs(y) > 70 else 0)), (1 if x > 0 else -1, 0, 0), .38)
    for y in (-46, 46):
        for sx in (-1, 1):
            for dth in (.3, .85):
                th = -math.pi/2+sx*dth; a = pe(y, th, 2.2); b = V3((sx*3.4, y+(-6 if y < 0 else 6)*(1 if dth > .5 else -.4), KZ))
                barre('Suspente', a, b, .28, 'acier', n=5)
                tour('Oeil_sangle', [(0,-1.3),(1.5,-1.3),(1.5,1.3),(0,1.3)], repere(a, UY), 'laiton', 8)
                vis(a+UY*1.15, UY, .35, rondelle=False)
                barre('Ridoir', a.lerp(b, .72), a.lerp(b, .86), .75, 'bronze', n=6)
        barre('Etai_quille', (0, y, KZ), pe(y, -math.pi/2, 1.7), 1.0, 'fer_noir')
    # filet de billes de fonte (trim)
    for i, (dx, dy, dz) in enumerate(((0,0,0),(2.4,1,.4),(-2.2,.6,.6),(.6,-2.2,.9),(.2,.4,2.8),(1.5,2,2.4),(-1.4,-1.4,2.6))):
        tour('Bille', [(0,-1.5),(1.05,-1.05),(1.5,0),(1.05,1.05),(0,1.5)], Matrix.Translation((dx, -55+dy, KZ-12.2+dz)), 'fonte', 8)
    tour('Cercle_poche', [(4.2,0),(4.8,0),(4.8,.8),(4.2,.8)], Matrix.Translation((0,-55,KZ-7.4)), 'laiton', 16)
    for a in np.arange(8)*math.pi/4:
        tuyau('Filet', [V3((4.5*math.cos(a), -55+4.5*math.sin(a), KZ-7)), V3((3.9*math.cos(a), -55+3.9*math.sin(a), KZ-12)), V3((0, -55, KZ-14.2))], .16, 'acier', n=4)
    for a in np.arange(3)*2.094+.5:
        tuyau('Cordon', [V3((4.5*math.cos(a), -55+4.5*math.sin(a), KZ-7)), V3((0, -52, KZ))], .25, 'acier', n=4)
    plaque_id((0, 14, KZ-3.6), (0, -1, 0), [('PROPRIÉTÉ DE LA', 1.3), ('FONDERIE  0931', 1.6)], 16, 5)
    barre('Patte_plaque', (0, 14.3, KZ-1.6), (0, 14.3, KZ), .8, 'fer_noir')

# ---------------- gouvernes de poupe
def aileron(nom, base_a, base_b, pointe_a, pointe_b, ax):
    pts = [V3(p) for p in (base_a, base_b, pointe_b, pointe_a)]
    a, b, c, d = pts
    n = (b-a).cross(d-a).normalized()
    V = [tuple(p+n*.5) for p in pts]+[tuple(p-n*.5) for p in pts]
    F = [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
    maillage(nom, V, F, 'toile', lisse=20.)
    for p, q in ((a,b),(b,c),(c,d),(d,a)): barre('Cadre_'+nom, p, q, 1.0, 'laiton_mat', n=6)
    for t in (.33, .66): barre('Nervure_'+nom, a.lerp(b, t), d.lerp(c, t), .6, 'fer_noir', n=5)
    for p in pts: tour('Noeud', [(0,-1.6),(1.6,0),(0,1.6)], Matrix.Translation(p), 'laiton', 8)
with pris(nac):
    aileron('Derive', (0, 70, C.z+59), (0, 104, C.z+24), (0, 112, C.z+84), (0, 134, C.z+58), UX)
    aileron('Derive_bas', (0, 80, C.z-52), (0, 104, C.z-23), (0, 112, C.z-72), (0, 132, C.z-52), UX)
    for s in (1, -1):
        aileron(f'Plan_{s}', (s*51, 76, C.z), (s*23, 105, C.z), (s*76, 110, C.z), (s*56, 134, C.z), UY)
        barre('Attache_plan', (s*30, 92, C.z), (s*46, 82, C.z), 1.4, 'fer_noir')
    for p in ((0, 82, C.z+47), (0, 92, C.z-39)): barre('Attache_derive', (p[0], p[1]-10, p[2]*1.0), p, 1.6, 'fer_noir')

# ================= poulie de tournée
with pris(nac):
    selle_z = ZT+.4
    for y in (-14, 14):
        tour('Selle_pied', arrondir([(5.5,-2),(5.5,.8),(3,1.6),(3,3)], .3), repere((0, y, ZT), UZ), 'laiton_mat')
        couronne_vis(repere((0, y, ZT), UZ), 4.2, 4, .5, .8)
    zc = ZCAB-3.6
    for x in (-3.6, 3.6):
        Mx = base3((x, 0, 0), UY, UX)
        plaque('Joue_poulie', [[(-17, ZT+1), (17, ZT+1), (8, zc+2), (7, zc+11), (-7, zc+11), (-8, zc+2)], cercle(-8, ZT+6, 2.6), cercle(8, ZT+6, 2.6), cercle(0, ZT+10, 1.8)], 1.1, Mx, 'laiton', .25)
        for y, z in ((-13, ZT+3), (13, ZT+3), (-6, zc+9), (6, zc+9)): vis((x+(.55 if x > 0 else -.55), y, z), (1 if x > 0 else -1, 0, 0), .55)
    for z, y in ((ZT+3.2, -13), (ZT+3.2, 13), (zc+9, -6), (zc+9, 6)): barre('Entretoise', (-3.6, y, z), (3.6, y, z), .8, 'acier')
# réa : tourne avec le câble (255 tr/min)
with pris(nac):
    rea = tour('Rea', arrondir([(0,-1.2),(1.2,-1.2),(2.7,-1.0),(3.55,-1.1),(3.9,-.7),(2.9,0),(3.9,.7),(3.55,1.1),(2.7,1.0),(1.2,1.2),(0,1.2)], .12), repere((0, 0, zc), UX), 'bronze')
    ax = rotor(rea, 4.25, parent=nac)
    M0 = repere((0, 0, zc), UX)
    for i in range(5):
        a = i*2*math.pi/5; o = barre('Rayon_rea', M0@V3((math.cos(a)*.6, math.sin(a)*.6, 1.25)), M0@V3((math.cos(a)*2.5, math.sin(a)*2.5, 1.25)), .28, 'laiton', n=5); attacher(o, ax)
    barre('Axe_rea', (-5.75, 0, zc), (5.4, 0, zc), .75, 'acier_poli')
    for x in (-4.8, 5.0): tour('Chapeau_axe', [(1.5,-.4),(1.5,.2),(.8,.8),(0,.9)], repere((x, 0, zc), (1 if x > 0 else -1, 0, 0)), 'laiton', 10)
    # galet presseur et son ressort
    zg = ZCAB+2.1
    g = tour('Galet', arrondir([(0,-1),(1.95,-1),(1.95,-.6),(1.55,0),(1.95,.6),(1.95,1),(0,1)], .1), repere((0, 3.4, zg), UX), 'bronze')
    gax = rotor(g, -4.25*3.6/1.7, parent=nac)
    barre('Axe_galet', (-3.6, 3.4, zg), (3.6, 3.4, zg), .55, 'acier')
    for x in (-2.4, 2.4):
        plaque('Bras_galet', [capsule(10, 1.2, 1.4)], .6, base3((x, 3.4, zg), (0, -1, -.14), (1 if x > 0 else -1, 0, 0)), 'acier', .15)
    ressort((0, -5.8, zg-6), (0, -5.8, zg-1.2), 1.1, .25, 6, 'acier')
    barre('Siege_ressort', (-3.6, -5.8, zg-6.2), (3.6, -5.8, zg-6.2), .7, 'fer_noir'); barre('Chape_ressort', (-2.6, -6.3, zg-1.0), (2.6, -6.3, zg-1.0), .7, 'acier')
    # frein à sabot et sa tringle
    plaque('Sabot', [[(2.6, -3.3), (3.4, -.9), (4.6, -1.4), (3.7, -4.4)]], 2.0, base3((0, 0, zc), UY, UX), 'fonte', .2)
    barre('Tringle_frein', (2.0, 4.2, zc-2.8), (2.0, 12, ZT+8), .45, 'acier')
    tourillon((2.0, 12, ZT+8), UX, 1.3, 2.6, 'laiton', gr=False)
    graisseur((3.9, -1.5, zc+5), (1, 0, .4), .7); graisseur((-3.9, 1.5, zc+5), (-1, 0, .4), .7)
    # crochet de butoir : la lampe le touche, le frein se desserre
    tuyau('Butoir', [V3((0, -15, ZT+4)), V3((0, -23, ZT+9)), V3((0, -27, zc+5)), V3((0, -30, zc+8))], .65, 'acier', n=8)
    tour('Boule_butoir', [(0,-1.6),(1.6,0),(0,1.6)], Matrix.Translation((0, -30, zc+8)), 'laiton', 12)
    tuyau('Tirant_butoir', [V3((0, -15.2, ZT+4.2)), V3((2.6, -6, ZT+11)), V3((.8, 3.0, zc-3))], .3, 'acier_poli', n=5)
    ancre('accroche', (0, 0, ZCAB), (0, -1, 0), sorte_='cable_allumeur')
# câble sans fin (tendu le long des façades ; il appartient à la rue)
cab = tuyau('Cable', [V3((0, y, ZCAB+((y/150)**2)*2.4)) for y in np.linspace(-148, 148, 40)], .22, 'acier_poli', lisse=False, n=6)

# ================= transmission poulie -> barillet : gaine souple le long du flanc droit
with pris(nac):
    P_bar = V3((8.0, 22, ZB-24))
    path = [V3((5.4, 0, ZCAB-3.6)), V3((10, 10, ZT+4))]+[pe(16+10*math.sin(t), t, 3.4) for t in np.linspace(1.28, -1.1, 9)]+[V3((14, 26, ZB-6)), P_bar+V3((3.2, 0, 0))]
    flexible(path, .95, 'fer_noir', pas=6.4)
    for t in (.95, .35, -.3, -.9):
        y = 16+10*math.sin(t); p = pe(y, t, 3.4); n = ne(y, t)
        barre('Cavalier_tige', p-n*2.6, p, .55, 'laiton_mat'); tour('Cavalier', [(1.4,-.5),(1.8,-.5),(1.8,.5),(1.4,.5)], repere(p, pe(y, t-.1, 3.4)-pe(y, t+.1, 3.4)), 'laiton', 10)

# ================= tige, barillets, rouage, came
with pris(nac):
    barre('Tige', (0, -6, KZ+.5), (0, -6, S.z+2), 2.0, 'fer_noir', n=12)
    for z in (KZ-1.5, S.z+6): tour('Manchon_tige', arrondir([(2,-2),(2.9,-1.6),(2.9,1.6),(2,2)], .3), Matrix.Translation((0, -6, z)), 'laiton'); couronne_vis(Matrix.Translation((0,-6,z+1.6)), 2.5, 4, .28)
    barre('Jambe_force', (0, -28, KZ), (0, -7, S.z+9), .9, 'fer_noir'); barre('Jambe_force_ar', (0, 30, KZ), (0, -5, S.z+9), .9, 'fer_noir')
    # platine du rouage (flanc droit) : deux platines ajourées, colonnettes
    for x, m in ((5.2, 'laiton_mat'), (10.6, 'fer_noir')):
        holes = [cercle(-7, 4.5, 3.2, 16), cercle(1.5, -4.5, 2.4, 12), cercle(8, -7.5, 1.6, 10), cercle(0, 6, 2.0, 10)] if x > 8 else [cercle(0,0,2.2), cercle(-8, 6, 1.8)]
        outer = [(-13, -11), (12, -11), (13, -5), (13, 8), (6, 11), (-9, 11), (-13, 5)]
        if x > 8: outer = [(-13, -1), (-6, -2), (-3, -11), (-1, -5), (7, -8), (12, -11), (13, -5), (13, 3), (6, 3), (5, 10), (-9, 11), (-13, 5)]
        plaque('Platine', [outer]+holes, .8, base3((x, 6, KZ-11), UY, UX), m, .18)
        if x > 8: rivets([V3((x+.4, 6+u, KZ-11+v)) for u, v in ((-12,0),(-12,4),(-7,9.5),(3,9.8),(11.8,-3),(11,-10),(-2,-10))], [UX]*7, .5, 'laiton')
    for y, z in ((2, KZ-20), (16, KZ-20), (16, KZ-10), (-5, KZ-4)):
        barre('Colonnette', (5.2, y, z), (10.6, y, z), .75, 'acier'); vis((11.0, y, z), (1, 0, 0), .5)
    barre('Suspension_platine', (5.2, 2, KZ-4), (3.4, 2, KZ), .9, 'fer_noir'); barre('Suspension_platine2', (5.2, -6, KZ-12), (0, -6, KZ-12), 1.2, 'fer_noir')
    # train 12/48 puis 12/64, module 0,5 : entrée 4,25 tr/s, arbre 0,2 tr/s
    Mt = base3((12.0, 14, KZ-10), UY, UX)
    axes, wout = train('Rouage', Mt, [(.05, 12, 48, math.radians(180)), (.05, 12, 64, math.radians(205))], 4.25)
    barre('Entree_flex', (10.6, 14, KZ-10), P_bar+V3((3.2, 0, 0)), .7, 'acier')
    barre('Entree_axe', (10.3, 14, KZ-10), (11.9, 14, KZ-10), .35, 'acier_poli')
    for i, A in enumerate(axes[1:]):
        p = A.translation
        barre('Pont', p, V3((10.6, p.y, p.z)), .25, 'laiton')
    # barillet d'action : boîte de laiton Ø 9 cm, rochet visible, cliquet
    Mb = base3((0, 8, KZ-14), UY, UX)
    tour('Barillet', arrondir([(0,-4),(4.2,-4),(4.5,-3.5),(4.5,3.0),(4.2,3.6),(0,3.6)], .2), Mb, 'laiton')
    for z in (-1.6, 1.2): tour('Jonc_bar', [(4.5,z-.3),(4.8,z),(4.5,z+.3)], Mb, 'laiton_mat')
    couronne_vis(Mb, 3.6, 8, .35, -4.0)
    R_ = []
    nd = 22
    for i in range(nd):
        a = 2*math.pi*i/nd; R_.append((3.6*math.cos(a), 3.6*math.sin(a))); R_.append((4.55*math.cos(a+2*math.pi/nd*.82), 4.55*math.sin(a+2*math.pi/nd*.82)))
    roch = plaque('Rochet', [R_, cercle(0,0,1.0)], .55, Mb@Matrix.Translation((0,0,-4.5)), 'acier', .08)
    rax = rotor(roch, .2, parent=nac)
    barre('Arbre_bar', (-8, 8, KZ-14), (12, 8, KZ-14), .55, 'acier_poli')
    barre('Pont_bar', (-5.4, 8, KZ-14), (-5.4, 2, KZ-4), .8, 'fer_noir'); barre('Pont_bar2', (-5.4, 2, KZ-4), (0, -6, KZ-4), .8, 'fer_noir')
    cli = plaque('Cliquet', [capsule(6.0, .8, .35)], .5, base3((-4.6, 2.8, KZ-9.2), (0, .72, -.55), UX), 'acier', .1)
    oscillant(cli, .12, 2.2, parent=nac); tourillon((-4.8, 2.8, KZ-9.2), UX, 1.0, 1.4, 'laiton', gr=False)
    barre('Axe_cliquet', (-4.8, 2.8, KZ-9.2), (0, -5, KZ-7), .4, 'acier')
    # barillet d'esprit (cames et échappement), flanc gauche
    Me = base3((-7.5, -13, KZ-12), UY, -UX)
    barre('Arbre_esprit', (-9.5, -13, KZ-12), (0, -7, KZ-12), .7, 'acier')
    tour('Tambour_esprit', arrondir([(0,-1.6),(3.2,-1.6),(3.4,-1.2),(3.4,1.2),(3.2,1.6),(0,1.6)], .15), base3((-5.2, -13, KZ-12), UY, -UX), 'cuivre')
    def came(r, lobes, x, mat, v):
        pts = [((r+.55*(1 if any(abs(math.remainder(a-b, 6.283)) < .22 for b in lobes) else 0))*math.cos(a), (r+.55*(1 if any(abs(math.remainder(a-b, 6.283)) < .22 for b in lobes) else 0))*math.sin(a)) for a in np.linspace(0, 2*math.pi, 30, endpoint=False)]
        o = plaque('Came', [pts, cercle(0,0,.7)]+[cercle(r*.55*math.cos(a), r*.55*math.sin(a), r*.17) for a in (0.4, 2.5, 4.6)], .5, base3((x, -13, KZ-12), UY, -UX), mat, .1); rotor(o, v, parent=nac); return o
    came(3.9, (.5, 2.0, 3.9, 5.1), -7.4, 'laiton', .05); came(3.2, (1.2, 4.4), -8.4, 'acier', .05); came(2.6, (2.8,), -9.3, 'bronze', .05)
    for x, dz in ((-7.4, 5.0), (-8.4, 4.4)):
        barre('Suiveur', (x, -13, KZ-12+dz), (x, -20, KZ-11+dz), .28, 'acier')
        tour('Galet_suiveur', [(0,-.3),(.8,-.3),(.8,.3),(0,.3)], repere((x, -13, KZ-12+dz-.4), UX), 'bronze', 10)
    barre('Axe_suiveurs', (-9.5, -20, KZ-6.6), (-1, -10, KZ-6.6), .45, 'fer_noir'); barre('Appui_suiveurs', (-1, -10, KZ-6.6), (0, -6, KZ-6.6), .6, 'fer_noir')
    # câbles de commande : des cames à l'épaule
    for x, y in ((-7.4, -20), (-8.4, -19)):
        tuyau('Commande', [V3((x, y, KZ-6.5)), V3((-4.6, -14, S.z+9)), V3((-2.6, -8, S.z+3)), V3((-2.6, -6, S.z))], .22, 'acier_poli', n=4)
    tuyau('Commande_droite', [V3((10, -4, KZ-18)), V3((6, -10, S.z+8)), V3((2.6, -8, S.z+1))], .22, 'acier_poli', n=4)

# ================= bras à trois segments, main, coupelle
def segment(p, q, nom, x_manchon=None):
    d = (q-p).normalized()
    barre('Tube_'+nom, p, q, 1.15, 'acier', n=8)
    side = d.cross(UX).normalized()
    for off in (UX*2.1, -UX*2.1):
        barre('Cable_'+nom, p+off+d*4, q+off-d*4, .26, 'acier_poli', n=4)
    for t in (.3, .7):
        c = p.lerp(q, t)
        tour('Oeillet', [(.88,-.6),(1.45,-.6),(1.45,.6),(.88,.6)], repere(c, d), 'laiton', 8)
        for off in (UX*2.1, -UX*2.1):
            barre('Guide', c+off*.4, c+off, .22, 'laiton_mat', n=4)
            tour('Anneau_guide', [(.3,-.25),(.55,-.25),(.55,.25),(.3,.25)], repere(c+off, d), 'laiton', 8)
    for t in (.09, .91): tour('Bague_tube', arrondir([(.95,-1.3),(1.45,-1.1),(1.45,1.1),(.95,1.3)], .2), repere(p.lerp(q, t), d), 'bronze', 10)
def poulie_coude(p, r=3.0):
    for x in (-2.1, 2.1):
        g = tour('Poulie_renvoi', [(0,-.45),(r*.45,-.45),(r,-.5),(r*.82,0),(r,.5),(r*.45,.45),(0,.45)], repere(p+V3((x, 0, 0)), UX), 'laiton', 16)
        for i in range(4):
            a = i*math.pi/2+.4; tour('Trou_r', [(.55,0),(0,.02)], repere(p+V3((x+(.48 if x > 0 else -.48), r*.58*math.cos(a), r*.58*math.sin(a))), (1 if x > 0 else -1, 0, 0)), 'trou', 8)
    tourillon(p, UX, 1.7, 6.6, 'laiton_mat', n=4, gr=True)
def joue(p, q):
    for dec in (-1.45, 1.45):
        for a, b, r0, r1 in ((p, p.lerp(q, .22), 2.4, 1.3), (q.lerp(p, .22), q, 1.3, 2.4)):
            plaque('Joue', [capsule((b-a).length, r0, r1), cercle(0, 0, r0*.42, 8), cercle((b-a).length*.55, 0, .6, 8)], .5, base3(a+UX*dec, b-a, UX), 'laiton', .08)
ep = pivot('epaule', S, nac)
co = pivot('coude', E1, ep)
po = pivot('poignet', W, co)
d3 = (H-W).normalized()
def couple(nom, centre, z1, z2, ang, x_dir, p_roue, p_pignon, m=.2, ep=.8):
    Mr = base3(centre, UY, UX); Mp, ph = engrener(Mr, m, z1, z2, ang, 0)
    with pris(p_roue):
        roue(f'Roue_{nom}', m, z1, ep, Mr, 'laiton', trou=1.0, bras=5)
        tour(f'Moyeu_{nom}', arrondir([(0,-.9),(1.7,-.9),(1.7,.9),(.8,1.3),(0,1.4)], .2), Mr, 'bronze', 12)
        for a in (.3, 2.4, 4.5): vis(Mr@V3((1.25*math.cos(a), 1.25*math.sin(a), .9)), UX, .28)
    pg = pivot(f'pignon_{nom}', Mp.translation, p_pignon, None)
    with pris(pg):
        roue(f'Pignon_{nom}', m, z2, ep*1.3, Mp@Matrix.Rotation(ph, 4, 'Z'), 'acier', trou=.4)
        for a in (0, 2.09, 4.19): barre('Croix_pignon', Mp@V3((0, 0, ep*.7)), Mp@V3((.85*math.cos(a), .85*math.sin(a), ep*.7)), .2, 'laiton', n=4)
    return pg, Mp.translation.copy(), z1/z2
with pris(nac):
    for x in (-3.0, 3.0): plaque('Chape_epaule', [capsule(9, 3.4, 2.2)], .8, base3((x, -6, S.z), UZ, UX), 'fer_noir', .2)
    barre('Axe_epaule_haut', (-3.6, -6, S.z+9), (3.6, -6, S.z+9), .8, 'acier')
GT = []
GT.append(couple('epaule', V3((4.3, -6, S.z)), 72, 16, math.radians(82), 1, ep, nac))
GT.append(couple('coude', V3((4.3, E1.y, E1.z)), 44, 14, math.atan2(S.z-E1.z, S.y-E1.y)-.12, 1, co, ep))
with pris(nac): q = GT[0][1]; barre('Arbre_pignon_ep', q+UX*1.0, V3((2.0, q.y, q.z)), .45, 'acier_poli'); barre('Palier_pignon_ep', V3((2.4, q.y, q.z)), V3((0, -6, q.z+2)), .7, 'fer_noir')
with pris(ep):
    q = GT[1][1]; barre('Arbre_pignon_co', q+UX*1.0, V3((1.4, q.y, q.z)), .45, 'acier_poli'); barre('Arbre_coude', (-3.3, E1.y, E1.z), (5.2, E1.y, E1.z), .5, 'acier_poli')
with pris(nac): barre('Arbre_epaule', (-3.6, -6, S.z), (5.2, -6, S.z), .65, 'acier_poli')
with pris(ep):
    poulie_coude(S, 3.6); segment(S, E1, 'bras'); joue(S, E1)
    for x in (-3.4, 3.4): pass
    ressort(S.lerp(E1, .2)+V3((0, 2.6, -1)), S.lerp(E1, .62)+V3((0, 2.6, -1)), .85, .24, 6, 'acier')
    for t in (.2, .62): barre('Patte_ressort', S.lerp(E1, t), S.lerp(E1, t)+V3((0, 2.7, -1)), .4, 'fer_noir', n=5)
with pris(co):
    poulie_coude(E1, 3.0); segment(E1, W, 'avant'); joue(E1, W)
with pris(po):
    poulie_coude(W, 2.6); segment(W, H, 'poignet'); joue(W, H)
    # manchon bruni par la chaleur, tôle de cuivre rivetée
    a, b = W.lerp(H, .56), W.lerp(H, .76)
    tour('Manchon', arrondir([(.75,0),(1.6,.6),(1.6,(b-a).length-.6),(.75,(b-a).length)], .2), repere(a, b-a), 'cuivre')
    for t in (.2, .8):
        c = a.lerp(b, t); tour('Collier_m', [(1.55,-.35),(1.85,-.35),(1.85,.35),(1.55,.35)], repere(c, b-a), 'fer_noir', 12)
        vis(c+UX*1.75, UX, .32); vis(c-UX*1.75, -UX, .32)
# main : deux mors qui saisissent la clé carrée (quart de tour)
U = d3.cross(UX).normalized()                  # « dessus » du poignet
ma = pivot('main', H, po, d3, UX)
Mw = base3(H, UX, d3)
with pris(ma):
    tour('Poignet_tournant', arrondir([(.7,-3),(2.3,-2.8),(2.5,-1.6),(2.0,-1.0),(2.0,.4),(2.6,.8),(2.6,2.2),(1.2,2.6),(0,2.6)], .2), Mw, 'laiton')
    couronne_vis(Mw, 1.95, 6, .28, 2.2)
    for a in np.arange(8)*math.pi/4:
        barre('Cannelure', Mw@V3((2.45*math.cos(a), 2.45*math.sin(a), -2.6)), Mw@V3((2.45*math.cos(a), 2.45*math.sin(a), -1.7)), .22, 'laiton_mat', n=4)
mors = []
for s in (1, -1):
    base_p = Mw@V3((s*1.5, 0, 2.4))
    p = pivot(f'mors_{s}', base_p, ma, U if s > 0 else -U, None); mors.append((p, s))
    with pris(p):
        pts = [base_p, Mw@V3((s*3.3, 0, 4.6)), Mw@V3((s*2.6, 0, 7.4)), Mw@V3((s*1.0, 0, 8.6))]
        tuyau('Mors', pts, .65, 'acier_poli', rayons=[1.15, 1.0, .85, .7], n=8)
        boite('Patin', (0, 0, 0), (.9, 1.7, 1.7), 'acier', .18, Mx=Mw@Matrix.Translation((s*.85, 0, 8.6)))
        barre('Axe_mors', base_p-U*1.1, base_p+U*1.1, .7, 'laiton', n=8)
# coupelle à mousse de platine : un dé de porcelaine, couvercle de laiton à ressort
QC = H+U*6.2+d3*3.0
with pris(po):
    barre('Potence_coupelle', H-d3*3.6, QC-U*1.0-d3*.6, .55, 'fer_noir')
    ax_c = U
    Mc = base3(QC, UX, ax_c)
    tour('Socle_coupelle', arrondir([(.6,-2.6),(1.9,-2.0),(2.0,-1.2),(1.2,-1.0)], .15), Mc, 'laiton')
    tour('De_porcelaine', arrondir([(0,-1.2),(1.7,-1.2),(1.9,-.6),(1.95,1.8),(2.15,2.2),(1.75,2.3),(1.45,1.6),(1.3,.4),(0,.3)], .12), Mc, 'porcelaine')
    tour('Platine_mousse', [(1.3,.45),(1.25,.9),(.7,1.25),(0,1.35)], Mc, 'braise', 12, mod=lambda a, k: .08*np.sin(9*a)*(k > 0))
    tour('Grille_braise', [(1.42,1.55),(1.55,1.62),(1.42,1.7)], Mc, 'bronze')
    for a in np.arange(3)*2.094+.5:
        tuyau('Griffe', [Mc@V3((2.0*math.cos(a), 2.0*math.sin(a), -1.4)), Mc@V3((2.35*math.cos(a), 2.35*math.sin(a), .3)), Mc@V3((2.1*math.cos(a), 2.1*math.sin(a), 2.0))], .2, 'laiton', n=4)
    # pare-flamme : corolle de tôle de laiton, ouverte vers la lampe, noircie au fond ; elle tient la chaleur loin de la vessie
    V = []; F = []; prof = ((2.0, -2.4), (5.2, -1.3), (7.8, .9), (9.3, 3.8), (9.0, 4.0), (7.4, 1.4), (4.9, -.6), (2.0, -1.8)); NA = 14
    for i in range(NA+1):
        a = math.radians(-90+40+280*i/NA)        # échancrée côté mors
        for r, z in prof: V.append(tuple(Mc@V3((-r*math.cos(a), -r*math.sin(a), z))))
    n_ = len(prof)
    for i in range(NA):
        for j in range(n_): k = (j+1) % n_; q = [i*n_+j, i*n_+k, (i+1)*n_+k, (i+1)*n_+j]; F.append(q)
    F.append(list(range(n_))[::-1]); F.append([NA*n_+j for j in range(n_)])
    maillage('Pare_flamme', V, F, 'laiton', lisse=45.)
    bm_ = bpy.data.objects
    tuyau('Ourlet', [Mc@V3((-9.2*math.cos(a), -9.2*math.sin(a), 3.9)) for a in np.radians(np.linspace(-50, 230, 19))], .55, 'cuivre', lisse=False, n=6)
    for a in np.radians(np.linspace(-35, 215, 6)):
        tuyau('Cote_flamme', [Mc@V3((-r*math.cos(a), -r*math.sin(a), z)) for r, z in ((2.0,-2.6),(5.3,-1.6),(8.0,.6),(9.5,3.7))], .28, 'fer_noir', lisse=False, n=4)
    # fêlure du dé (nom de l'individu)
    tuyau('Felure', [Mc@V3((1.99*math.cos(a), 1.99*math.sin(a), z)) for a, z in ((4.7, 1.9), (4.82, 1.25), (4.68, .7), (4.85, .1), (4.78, -.5))], .06, 'encre', lisse=False, n=4)
    hp = Mc@V3((0, 2.35, 2.35))
    tourillon(hp, UX, .5, 2.2, 'laiton', gr=False, n=4)
couv = pivot('couvercle', hp, po, UX)
with pris(couv):
    tour('Couvercle', arrondir([(2.3,0),(2.3,.35),(1.6,.95),(.5,1.25),(0,1.3)], .12), base3(Mc@V3((0, 0, 2.35)), UX, ax_c), 'laiton')
    boite('Patte_couvercle', (0, 0, 0), (1.0, 1.6, .35), 'laiton', .08, Mx=Mc@Matrix.Translation((0, 2.0, 2.5)))
    tour('Bouton', [(.35,0),(.5,.5),(0,.9)], base3(Mc@V3((0, 0, 3.55)), UX, ax_c), 'acier', 8)
    for a in np.arange(5)*1.2566:
        tour('Ouie', [(.26,0),(0,.02)], base3(Mc@V3((1.25*math.cos(a), 1.25*math.sin(a), 3.55-.2)), UX, ax_c), 'trou', 6)
with pris(po):
    ressort(Mc@V3((-.95, 2.35, 1.0)), Mc@V3((-.95, 2.35, 2.35)), .3, .09, 5, 'acier')
    tuyau('Cable_couvercle', [W+V3((2.1, 0, -2)), W.lerp(H, .5)+V3((2.6, 0, 1.5)), H+V3((2.6, 0, 3)), hp+V3((1.2, 0, 0))], .15, 'acier_poli', n=4)
    lampe(Mc@V3((0, 0, 2.0)), puissance=25, couleur=(1.0, .55, .2), portee=4.0, parent=po)
    ancre('main', H, d3, parent=po, cote='droite')
    ancre('interaction', H, d3, parent=po, action='allumer_lanterne')
vapeur(Mc@V3((0, 0, 3.5)), ax_c, debit=.2, taille=.03, vitesse=.3, genre='chaleur', parent=po)

# ================= hélices de secours (repliées), pignon 15 vers deux roues de 30, module 0,5
with pris(nac):
    PY = 66
    for x in (-4.4, 4.4): plaque('Flasque_helices', [rectangle(8, 8, 1.6), cercle(0, 0, .7)], .5, base3((x*0+0, PY+1.0 if x > 0 else PY-1.3, KZ-7), UX, -UY), 'laiton_mat', .12)
    barre('Pendant', (0, PY+1.0, KZ), (0, PY+1.0, KZ-3.5), 1.0, 'fer_noir')
    barre('Pendant2', (0, PY-1.3, KZ), (0, PY-1.3, KZ-3.5), .8, 'fer_noir')
    Mg = base3((0, PY, KZ-7), UX, -UY)
    pin = roue('Pignon_helices', .05, 15, .34, Mg, 'acier', parent=nac, trou=.15)
    wheels = []
    for s, an in ((1, 0.), (-1, math.pi)):
        M2, ph = engrener(Mg, .05, 15, 30, an, 0)
        w = roue(f'Roue_helices_{s}', .05, 30, .3, M2@Matrix.Rotation(ph, 4, 'Z'), 'laiton', parent=nac, trou=.14, bras=4)
        wheels.append((w, M2.translation.copy(), s))
    barre('Arbre_pignon', (0, PY-1.9, KZ-7), (0, PY+1.6, KZ-7), .18, 'acier_poli')
    for w, p, s in wheels: barre('Arbre_roue', p+V3((0, -1.7, 0)), p+V3((0, 1.5, 0)), .17, 'acier_poli')
helices = []
for s in (1, -1):
    HP = V3((s*26, 98, KZ-4))
    with pris(nac):
        tuyau('Bras_helice', [V3((s*3.4, 58, KZ)), V3((s*14, 72, KZ-1)), V3((s*26, 90, KZ-4))], 1.0, 'fer_noir', lisse=False, n=8)
        barre('Contrefiche_h', (s*18, 78, KZ-2), (s*3.4, 74, KZ+4), .6, 'fer_noir')
        flexible([V3((s*1.1, PY+1.6, KZ-7)), V3((s*8, 72, KZ-9)), V3((s*20, 86, KZ-8)), HP+V3((0, -6, -1.5))], .45, 'fer_noir', colliers=True, pas=2.6)
        tour('Moyeu_nacelle', [(.6,-8),(2.6,-6.5),(2.9,-3),(2.9,1.4),(1.6,2.9),(0,2.9)], repere(HP, UY), 'laiton')
        couronne_vis(repere(HP, UY), 2.25, 3, .3, 1.9)
    fold = pivot(f'repli_{s}', HP+V3((0, 2, 0)), nac, UY, UX)
    spin = pivot(f'spin_{s}', HP+V3((0, 2.6, 0)), fold, UY, UX)
    with pris(spin):
        tour('Cone_helice', [(1.4,0),(1.2,1.6),(0,2.6)], repere(HP+V3((0, 2.4, 0)), UY), 'laiton', 12)
        for k in (0, 1):
            M = repere(HP+V3((0, 3.4, 0)), UY)@Matrix.Rotation(k*math.pi, 4, 'Z')
            pal = plaque('Pale', [[(1.0,-.7),(3.4,-2.0),(6.8,-3.4),(8.8,-2.4),(9.4,.2),(8.0,2.6),(4.6,2.4),(1.6,.8)]], .16, M@Matrix.Rotation(math.radians(24), 4, 'X'), 'fer_blanc', .04)
            barre('Pied_pale', M@V3((0,0,0)), M@V3((2.6,0,0)), .4, 'laiton_mat', n=6)
    helices.append((fold, spin, s))
    with pris(nac):
        cy = HP.y+3.6
        tuyau('Carenage', [V3((HP.x+10.4*math.cos(a), cy, HP.z+10.4*math.sin(a))) for a in np.linspace(0, 2*math.pi, 21)], 1.0, 'laiton', lisse=False, n=6, bouts=False)
        for a in (math.pi/2, math.pi*7/6, math.pi*11/6):
            barre('Rayon_carenage', HP+V3((2.2*math.cos(a), .9, 2.2*math.sin(a))), V3((HP.x+10.4*math.cos(a), cy, HP.z+10.4*math.sin(a))), .45, 'fer_noir', n=5)
ancre('regard', (0, -AY-13, C.z-1), (0, -1, -.06), parent=nac)

# ================= cycles
def lisse(x): x = max(0., min(1., x)); return x*x*(3-2*x)
def phase(t, a, b): return lisse((t-a)/(b-a))
def helice(a_fold, tours_):
    for fold, spin, s in helices:
        tourner(fold, x=0)
        tourner(spin, z=a_fold*s*0+ (90*s if a_fold == 0 else 0)+360*tours_*s)
def mors_(o):
    for p, s in mors: tourner(p, z=o)
def pose(bx=0., by=0., ep_=0., co_=0., po_=0., ma_=0., lid=0., mo=0., dz=0., tours_=0., ph=0., pb=None):
    placer(nac, dz=dz, rx=bx, ry=by)
    tourner(ep, x=ep_); tourner(co, x=co_); tourner(po, x=po_); tourner(ma, z=ma_)
    tourner(couv, z=lid)
    mors_(mo)
    tourner(LP[0], x=ph); tourner(LP[1], x=-ph*.55 if pb is None else pb)
    for (pg, _, rap), ang in zip(GT, (ep_, co_)): tourner(pg, x=-ang*rap)
    for fold, spin, s in helices: tourner(spin, z=(90*s)+360*tours_*s)
def cligne(t, c, d=.035): return 58*max(0, 1-abs(t-c)/d)
def repos(t):
    pose(bx=1.6*onde(t), by=2.6*onde(t, 1, .25), ep_=4*onde(t, 1, .1), co_=-6*onde(t, 1, .32), po_=5*onde(t, 1, .55), ma_=14*onde(t, 2, .1), dz=3*onde(t, 1, .4), mo=6*max(0, onde(t, 2))**3, lid=-22*max(0, onde(t, 1, .62))**8, ph=8+cligne(t, .3)+cligne(t, .82))
cycle('repos', 5.0, repos)
def marche(t):
    pose(bx=4+2.4*onde(t), by=3*onde(t, 1, .25), ep_=16+9*onde(t, 1, .3), co_=8+11*onde(t, 1, .48), po_=12+10*onde(t, 1, .66), dz=2.2*onde(t, 2), tours_=3*t, ph=14+cligne(t, .7, .06))
cycle('marche', 2.0, marche, avance=1.6)
def travail(t):
    a = phase(t, .04, .28)-phase(t, .8, .98)          # déplier
    elan = math.sin(math.pi*phase(t, .0, .1))         # recul avant le geste
    serre = phase(t, .29, .36)-phase(t, .66, .74)     # saisir la clé
    tourne = phase(t, .38, .48)-phase(t, .7, .76)     # quart de tour
    ouvre = phase(t, .5, .55)-phase(t, .68, .74)      # couvercle
    choc = math.sin(math.pi*phase(t, .55, .68))       # le « pouf » le repousse
    joie = math.sin(2*math.pi*2*phase(t, .78, .99))   # la lampe a pris : deux balancements
    pose(bx=-7*a+4*choc+2*elan, by=3.2*joie, ep_=8*elan-26*a, co_=-30*a+3*choc, po_=32*a-5*choc, ma_=90*tourne, lid=-105*ouvre, mo=20*(1-serre)*a-4*serre, dz=-4*a+2.5*choc, ph=26*a-22*choc+cligne(t, .9))
cycle('travail', 4.2, travail)
def parle(t):
    k = max(0, onde(t, 3))**.5 if t < .7 else 0
    pose(bx=1.6*onde(t, 3), lid=-70*k, ep_=-7*onde(t), co_=8*onde(t), mo=8*k, ph=20-30*k, pb=-12+18*k)
cycle('parle', 1.8, parle)
def peur(t):
    tr = .9*onde(t, 9)
    pose(bx=-14+tr, by=3*onde(t, 3), ep_=100+tr, co_=-195, po_=220, lid=0, mo=-4, dz=3*onde(t, 2), tours_=4*t, ph=-14+2*onde(t, 9), pb=12)
cycle('peur', 1.5, peur)
def froid(t):
    pose(bx=5+.5*onde(t), by=.8*onde(t, 1, .2), ep_=25+.8*onde(t), co_=-50, po_=68+.8*onde(t, 1, .5), mo=2, dz=-4+.6*onde(t), ph=40+2*onde(t))
cycle('froid', 6.0, froid)
neutre()
exporter(tolerer=('Graduation',), fiche=dict(titre='Allumeur de lampes', espece='Allumeur de lampes (BES-VOL-ALLUM), Coupelle-Fêlée', metier='allume les lanternes à gaz des hautes façades', resume="Une vessie d'hydrogène pincée à un câble sans fin, un bras qui descend vers la lampe.", fiche='docs/bestiaire/volants/allumeurs-de-lampes.md'), au_sol=False, taille=(163, 0, 0))
