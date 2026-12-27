"""Scarabée riveur (BES-MEN-SCAR), « les maillets ». Cloche de laiton fendue en deux élytres sur six pattes aimantées, marteau frontal en col de cygne,
enclume plate, deux antennes à bille. Dedans : barillet à axe vertical, roue de 48 sur pignon de 12 (module 0,3, entraxe 9), volant et came escargot
frontale sur le même arbre ; la came lève le bras du marteau puis le lâche. Masselotte de récolte à l'arrière, godet à huit rivets sous le ventre."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('scarabee_riveur', 'menuaille')
rad = math.radians

# ---------------- petites formes économes (6 500 triangles pour toute la bête)
def nappe(nom, G, mat, vers=None, lisse=50.):
    """quads sur une grille [i][j], faces tournées à l'opposé de vers(p)"""
    G = np.array([[tuple(p) for p in l] for l in G]); a, b = G.shape[:2]; F = [[i*b+j, i*b+j+1, (i+1)*b+j+1, (i+1)*b+j] for i in range(a-1) for j in range(b-1)]; V = G.reshape(-1, 3)
    if vers is not None:
        s = 0
        for f in F: q = V[f]; s += np.cross(q[2]-q[0], q[3]-q[1])@(q.mean(0)-np.array(vers(q.mean(0))))
        if s < 0: F = [f[::-1] for f in F]
    return maillage(nom, V, np.array(F), mat, lisse=lisse)
def baton(nom, a, b, r, mat, n=6, bouts=2, r1=None):
    a, b = V3(a), V3(b); L = (b-a).length; r1 = r if r1 is None else r1; return tour(nom, ([(0,0)] if bouts > 1 else [])+[(r,0), (r1,L)]+([(0,L)] if bouts else []), repere(a, b-a), mat, n)
def clou(P, N, r, mat='bronze', nom='Rivets'):
    """têtes rondes à cinq pans, une seule pièce"""
    V = []; F = []
    for p, n in zip(P, N):
        M_ = repere(p, n); c = len(V); V += [tuple(M_@V3((r*k*math.cos(a), r*k*math.sin(a), h*r))) for k, h in ((1.,-.25), (.65,.55)) for a in np.arange(5)*1.2566]+[tuple(M_@V3((0,0,r*.75)))]
        for i in range(5): j = (i+1) % 5; F += [(c+i, c+j, c+5+j, c+5+i), (c+5+i, c+5+j, c+10)]
    return maillage(nom, V, F, mat, lisse=80.)
def vis_f(p, n=UZ, r=.07, a=0., mat='acier'):
    """vis à tête fendue"""
    F = repere(p, n, a); tour('Vis', [(r,-.02), (r*.9,r*.5), (0,r*.6)], F, mat, 6)
    maillage('Fente', [tuple(F@V3((x*r*.85, y*r*.17, r*.62))) for x, y in ((-1,-1), (1,-1), (1,1), (-1,1))], [(0,1,2,3)], 'trou')
def rouage(nom, m, z, ep, Mx, mat, ri=0., bras=0, moyeu=.1):
    """roue dentée allégée, face visible côté +Z, inscrite au registre de contrôle (mouvement donné par les cycles)"""
    rp = m*z/2; p = 2*math.pi/z; rr = rp-1.16*m; V = [(r*math.cos(a), r*math.sin(a), h) for h in (ep/2, -ep/2) for i in range(z) for r, a in zip((rr, rp+m, rp+m, rr), p*(i+np.array((-.3,-.13,.13,.3))))]; n = 4*z; F = []
    for i in range(z): b = 4*i; F += [(b, b+1, b+2, b+3)]+[(b+k, n+b+k, n+b+(k+1) % n if False else n+(b+k+1) % n, (b+k+1) % n) for k in range(4)]
    k = 16 if ri else 10; c = len(V); V += [(r*math.cos(2*math.pi*j/k), r*math.sin(2*math.pi*j/k), ep/2) for r in ((rr+.008,) if not ri else (rr+.008, ri)) for j in range(k)]
    F += [(c+j, c+(j+1) % k, c+k+(j+1) % k, c+k+j) for j in range(k)] if ri else [tuple(range(c, c+k))]
    for j in range(bras):
        a = 2*math.pi*j/bras; u = V3((math.cos(a), math.sin(a), 0)); w = V3((-u.y, u.x, 0)); c = len(V); V += [tuple(u*r+w*.075*s+UZ*ep*.4) for r in (moyeu*.7, ri+.01) for s in (1,-1)]; F += [(c, c+1, c+3, c+2)]
    o = maillage(nom, V, F, mat, lisse=35.); o.matrix_world = Mx; ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0., M=Mx.copy()))
    if ri: tour('Moyeu', [(moyeu,-ep*.5), (moyeu,ep*.9), (0,ep*1.1)], Mx, 'bronze', 8)
    return o

def boudin(nom, a, b, R_, r, spires, mat, k=7):
    """ressort hélicoïdal de fil, trois pans"""
    a, b = V3(a), V3(b); F = repere(a, b-a); L = (b-a).length; n = int(spires*k)
    tuyau(nom, [a]+[F@V3((R_*math.cos(2*math.pi*i/k), R_*math.sin(2*math.pi*i/k), L*i/n)) for i in range(n+1)]+[b], r, mat, False, None, 3, False)

C = pivot('corps', (0, .1, .55))

# ---------------- platine de ventre et traverses
with pris(C):
    YP = [-1.55,-1.3,-.7,.3,1.0,1.4,1.62]; WP = [.3,.52,.8,.9,.82,.55,.25]
    plaque('Platine', [[(w, y) for y, w in zip(YP, WP)]+[(-w, y) for y, w in zip(YP[::-1], WP[::-1])]], .08, Matrix.Translation((0,0,.52)), 'fer_noir', .02)
    for x, y in ((.55,-.75), (-.55,-.75)): vis_f((x,y,.565), a=x*3+y)

# ---------------- mouvement d'horlogerie : barillet, roue 48, pignon 12, volant, came
M_ = .03; BX, BY, CY = 0., .62, -.28
MB = Matrix.Translation((BX, BY, .96)); R48 = pivot('barillet', (BX, BY, .96), C, UZ, UX); G2, ph = engrener(MB, M_, 48, 12, rad(-90)); P12 = pivot('arbre_came', (0, CY, .96), C, UZ, UX)
with pris(R48):
    rouage('Roue_48', M_, 48, .09, MB, 'laiton', .48, 4, .2)
with pris(C):
    # tambour du barillet sous la roue ; la lame spirale est posée à nu sur l'arbre, on voit ce qui reste de charge
    tour('Tambour', [(0,0), (.4,0), (.43,.04), (.43,.27), (.36,.27)], Matrix.Translation((BX,BY,.6)), 'laiton_mat', 12)
    sp = [(.1+.28*s, s*2*math.pi*3.2) for s in np.linspace(0, 1, 26)]; nappe('Lame', [[(BX+(r+d)*math.cos(a), BY+(r+d)*math.sin(a), 1.075-d*.5) for d in (0, .045)] for r, a in sp], 'acier_poli', lambda q: (q[0], q[1], 0), lisse=30.)
    baton('Lien_lame', (BX,BY,1.06), (BX+.11,BY,1.06), .025, 'acier', 4, 0)
    baton('Arbre_barillet', (BX,BY,.55), (BX,BY,1.14), .08, 'acier', 6); tour('Carre', [(.11,1.11), (.1,1.19), (0,1.195)], Matrix.Translation((BX,BY,0)), 'bronze', 4)
with pris(P12):
    rouage('Pignon_12', M_, 12, .09, G2@Matrix.Rotation(ph, 4, 'Z'), 'acier')
    baton('Arbre_came', (0,CY,.55), (0,CY,1.26), .055, 'acier_poli', 6)
    # volant : jante, trois bras, deux masselottes de réglage
    tour('Moyeu_volant', [(.1,-.05), (.1,.05), (0,.06)], Matrix.Translation((0,CY,.74)), 'bronze', 6)
    tour('Volant', [(.34,-.035), (.41,-.02), (.41,.035), (.34,.035), (.34,-.035)], Matrix.Translation((0,CY,.74)), 'laiton', 16)
    for j in range(3):
        a = j*2.094+.5; u = V3((math.cos(a), math.sin(a), 0)); baton('Bras_volant', V3((0,CY,.74))+u*.05, V3((0,CY,.74))+u*.36, .03, 'laiton', 4, 0)
    for a in (1.55, 4.69): tour('Vis_volant', [(.055,.02), (.05,.075), (0,.085)], Matrix.Translation((.375*math.cos(a), CY+.375*math.sin(a), .74)), 'bronze', 6)
    # came frontale en escargot : la hauteur croît comme la racine de l'angle, puis la marche tombe
    n = 18; A = [-math.pi/2+2*math.pi*i/n for i in range(n+1)]; h = [1.095+.145*math.sqrt(i/n) for i in range(n+1)]
    nappe('Came_dessus', [[(r*math.cos(a), CY+r*math.sin(a), z) for r in (.07, .25)] for a, z in zip(A, h)], 'acier_poli', lambda q: (q[0], q[1], 0), lisse=40.)
    nappe('Came_flanc', [[(.25*math.cos(a), CY+.25*math.sin(a), z) for z in (1.04, zz)] for a, zz in zip(A, h)], 'acier', lambda q: (0, CY, q[2]), lisse=40.)
    maillage('Marche_came', [(0,CY-.07,1.095), (0,CY-.25,1.095), (0,CY-.25,1.24), (0,CY-.07,1.24)], [(0,1,2,3), (3,2,1,0)], 'acier')
with pris(C):
    # pont en laiton qui porte les deux arbres, à la manière d'un mouvement de montre
    for s in (1,-1):
        baton('Colonnette', (s*.8,.35,.53), (s*.8,.35,1.2), .065, 'bronze', 6); vis_f((s*.8,.35,1.24), r=.08, a=s)
        baton('Colonnette_ar', (s*.55,1.25,.53), (s*.55,1.25,.82), .05, 'bronze', 5, 1)
    baton('Axe_bras', (-.8,.35,1.17), (.8,.35,1.17), .05, 'acier', 6)
    # cliquet de retenue du barillet, avec son ressort à lame
    baton('Pied_cliquet', (-.72,1.04,.55), (-.72,1.04,1.02), .055, 'acier', 6)
    plaque('Cliquet', [[(-.76,1.02), (-.66,.93), (-.54,.83), (-.62,1.03), (-.73,1.09)]], .06, Matrix.Translation((0,0,.97)), 'acier', .01)

# ---------------- marteau frontal : bras en col de cygne, suiveur sur la came, panne matée en champignon
MT = pivot('marteau', (0,.35,1.17), C)
with pris(MT):
    for x in (-.13,.13): tuyau('Bras', [(x,.42,1.17), (x,-.1,1.31), (x,-.75,1.47), (x,-1.45,1.52), (x*.55,-1.98,1.36), (0,-2.14,1.08)], .058, 'acier', False, [1.3,1.2,1,1,1.1,1.2], 4, True)
    baton('Entretoise', (-.16,-.95,1.49), (.16,-.95,1.49), .05, 'bronze', 6); baton('Entretoise_av', (-.14,-1.5,1.51), (.14,-1.5,1.51), .05, 'bronze', 5)
    baton('Moyeu_bras', (-.2,.35,1.17), (.2,.35,1.17), .11, 'bronze', 8)
    baton('Traverse_suiveur', (-.14,-.52,1.41), (.14,-.52,1.41), .045, 'acier', 5); baton('Doigt', (0,-.52,1.4), (0,-.52,1.215), .045, 'acier', 5, 0, .03); tour('Galet', [(0,-.06), (.055,-.03), (.055,.03), (0,.06)], repere((0,-.52,1.215), UX), 'bronze', 8)
    # tête : douille, tige, panne d'acier trempé matée
    baton('Tige', (0,-2.14,1.12), (0,-2.14,.66), .095, 'acier_poli', 7)
    tour('Frette', [(.1,0), (.17,.02), (.17,.13), (.11,.17)], Matrix.Translation((0,-2.14,.76)), 'bronze', 10)
    tour('Panne', [(0,.0), (.2,.0), (.31,.05), (.3,.11), (.21,.17), (.22,.3), (.11,.36), (0,.37)], Matrix.Translation((0,-2.14,.42)), 'acier', 9, lambda a, k: .016*np.sin(3*a+1)*np.isin(k, (2,3)))
    # ressort de frappe : de la tête de bras à la platine du pont
    boudin('Ressort_frappe', (.2,-.8,1.45), (.45,-.66,.93), .05, .018, 4, 'acier_poli'); baton('Ergot', (.1,-.8,1.45), (.23,-.8,1.45), .03, 'acier', 4)
with pris(C):
    baton('Ergot_bas', (.45,-.66,.53), (.45,-.66,.95), .035, 'fer_noir', 5, 1)

# ---------------- tête : corselet, enclume plate, isolateurs d'antennes, détentes
with pris(C):
    # enclume : table trempée tournée vers l'avant, col étroit, pied sur la platine
    plaque('Enclume', [[(-.2,.5), (.2,.5), (.17,.6), (.36,.7), (.4,.9), (-.4,.9), (-.36,.7), (-.17,.6)]], .3, base3((0,-1.55,0), UX, -UY), 'acier', .05)
    boite('Table', (0,-1.72,.79), (.72,.06,.19), 'acier_poli', .015)
    for x in (-.26,.26): vis_f((x,-1.55,.937), r=.065, a=x*7)
    # corselet : bande de laiton emboutie qui couvre la charnière, bord roulé
    A = np.linspace(rad(8), rad(78), 7)
    for s in (1,-1):
        G = [[(s*w*math.cos(a)**.8, y, .56+h*math.sin(a)**.8) for a in A] for y, w, h in ((-.93,.84,.6), (-1.16,.83,.62), (-1.36,.66,.5), (-1.45,.56,.42))]
        nappe('Corselet', G, 'laiton_mat', lambda q: (0, q[1], .5), lisse=60.)
        tuyau('Bord_corselet', [G[3][i] for i in (0,2,4,6)], .03, 'bronze', False, None, 4, False)
        baton('Patte_corselet', (s*.7,-1.0,.54), (s*.78,-1.02,.72), .04, 'fer_noir', 4, 0)
        clou([V3(G[1][1])+V3((s*.01,0,.01)), V3(G[1][4])+V3((0,0,.012))], [V3((s*.9,-.1,.4)), V3((s*.45,-.1,.9))], .055)
ANT = {}
for s in (1,-1):
    p = V3((s*.42,-1.27,1.02)); d = V3((s*.34,-.55,.76)).normalized(); P = pivot('antenne_'+('d' if s > 0 else 'g'), p+d*.2, C); ANT[s] = P
    with pris(C):
        F = repere(p, d); tour('Isolateur', [(.14,-.08), (.16,.04), (.09,.09), (.13,.15), (.09,.23), (0,.25)], F, 'email_blanc' if s > 0 else 'email_bleu', 8); tour('Ferrure', [(.19,-.08), (.18,-.01), (.14,.0)], F, 'bronze', 8)
    with pris(P):
        q = p+d*.22; pts = [q, V3((s*.7,-1.9,1.55)), V3((s*.98,-2.55,1.58)), V3((s*1.2,-3.05,1.14)), V3((s*1.32,-3.25,.5))]
        if s < 0: pts = [q, V3((-.7,-1.88,1.6)), V3((-1.0,-2.4,1.62)), V3((-1.1,-2.82,1.48)), V3((-1.55,-2.9,1.3)), V3((-1.55,-3.2,.62))]   # tordue : il marche en spirale
        tuyau('Antenne', lissage(pts, 11), .03, 'acier', False, np.interp(np.linspace(0,1,11), [0,.25,1], [1.5,1,.85]), 3, False)
        tour('Bille', [(0,-.1), (.072,-.07), (.1,0), (.072,.07), (0,.1)], Matrix.Translation(pts[-1]), 'laiton' if s > 0 else 'cuivre', 6)
        tour('Spire', [(.045,-.08), (.072,-.05), (.042,0), (.072,.05), (.045,.08)], repere(q.lerp(pts[1], .1), pts[1]-q), 'cuivre', 5)
    with pris(C): plaque('Detente', [[(-.04,0), (.04,0), (.025,-.3), (-.025,-.3)]], .035, base3(p+V3((0,.02,-.1)), UX, V3((0,-.6,.8))), 'acier', .008)

# ---------------- élytres-cloche
YS = [-.98,-.72,-.3,.2,.7,1.15,1.5,1.72,1.82]; WS = [.78,1.0,1.17,1.22,1.18,1.03,.8,.5,.22]; ZT = [1.2,1.36,1.47,1.5,1.47,1.34,1.12,.9,.72]; ZB = [.64,.6,.57,.56,.57,.59,.62,.65,.66]
CA = CubicY = None
def peau(s, u, y, k=1.):
    """s côté, u du bord (0) à la suture (1) ; bosses, coups et enfoncement du côté droit"""
    w, zt, zb = (np.interp(y, YS, q) for q in (WS, ZT, ZB)); gap = .012+.2*lisse01(.55, 1.6, y)+.52*max(0., math.sin(math.pi*min(max((y+.72)/2.2, 0), 1)))**.7
    t = u*math.acos(min(gap/w, .9)**(1/.82)) if u > 0 else 0.; c, sn = max(math.cos(t), 0), math.sin(t)
    x = w*c**.82*k; z = zb+(zt-zb)*sn**.82*(k if u > 0 else 1)
    d = math.exp(-(((u-.55)/.2)**2+((y-.95)/.3)**2)) if s > 0 else .55*math.exp(-(((u-.4)/.16)**2+((y+.25)/.22)**2))
    x = x*(1-.1*d*(1-u)); z -= .12*d*sn
    return V3((s*x, y, z))
def nor(s, u, y):
    u = min(max(u, .02), .96); e = .01; n = (peau(s,u+e,y)-peau(s,u-e,y)).cross(peau(s,u,y+e)-peau(s,u,y-e)); n.normalize()
    return n if n.dot(peau(s,u,y)-V3((0,y,.55))) > 0 else -n
YY = [-.98,-.78,-.55,-.22,.12,.45,.72,.95,1.18,1.42,1.62,1.74,1.82]; UU = [0,.1,.28,.48,.68,.85,1.]
ELY = {}
for s in (1,-1):
    E = pivot('elytre_'+('d' if s > 0 else 'g'), (s*.5,-.91,1.09), C); ELY[s] = E
    with pris(E):
        axe = lambda q: (0, q[1], .5)
        nappe('Elytre', [[peau(s,u,y) for u in UU] for y in YY], 'laiton', axe, lisse=65.)
        nappe('Envers', [[peau(s,u,y,.93) for u in (0,.25,.55,.8,1.)] for y in YY[::3]], 'laiton_mat', lambda q: (q[0]*3, q[1], q[2]*3), lisse=65.)
        nappe('Ourlet', [[peau(s,0,y,.93), peau(s,0,y,1.02)+V3((s*.02,0,-.04)), peau(s,0,y,1.05)+V3((0,0,.01)), peau(s,.07,y,1.012)] for y in YY], 'bronze', lambda q: (0, q[1], q[2]), lisse=40.)
        tuyau('Jonc_suture', [peau(s,1,y) for y in YY[:2]+YY[3::2]+YY[-1:]], .048, 'bronze', False, None, 4, False)
        clou([peau(s,.99,y)+V3((0,0,.04)) for y in (.05,1.1)], [UZ]*2, .045, 'acier')
        nappe('Fond_av', [[peau(s,u,-.98), peau(s,u,-.98,.93)] for u in (0,.17,.4,.65,.85,1.)], 'bronze', lambda q: (q[0], 0, q[2]))
        # nervures embouties : deux filets en long, qui suivent la cloche
        for u in (.45,): tuyau('Nervure', [peau(s,u,y)+nor(s,u,y)*.004 for y in (-.8,-.3,.45,1.2,1.62)], .027, 'laiton', False, [.2,1,1,1,.2], 3, False) if s > 0 else None
        Q = [(.1,y) for y in (-.7,.05,.8,1.5)]+[(.89,y) for y in (-.45,)]; clou([peau(s,u,y) for u, y in Q], [nor(s,u,y) for u, y in Q], .05, 'bronze' if s > 0 else 'acier')
        # charnière : goupille et trois nœuds
        a, b = V3((s*.12,-1.02,1.19)), V3((s*.56,-.9,1.07)); baton('Goupille', a, b, .045, 'acier', 5)
        for t in (.12,.82): baton('Noeud', a.lerp(b, t-.1), a.lerp(b, t+.1), .085, 'bronze', 5)
    with pris(C): baton('Chape', (s*.34,-.96,.55), a.lerp(b, .5)-V3((0,0,.01)), .05, 'fer_noir', 5, 0)
with pris(ELY[1]):
    # la tôle enfoncée a été couverte d'une pièce de cuivre prise ailleurs, quatre rivets dépareillés
    Q = [(.34,.68), (.76,.72), (.74,1.22), (.36,1.28)]
    nappe('Rustine', [[peau(1, a, b)+nor(1, a, b)*.03 for a, b in [(Q[0][0]+(Q[1][0]-Q[0][0])*i/4, Q[0][1]+(Q[3][1]-Q[0][1])*j/4+.04*i*(j == 0)/4)for i in range(5)]] for j in range(5)], 'cuivre', lambda q: (0, q[1], .4), lisse=60.)
    R_ = [(.38,.74), (.71,.79), (.69,1.16), (.4,1.21)]; clou([peau(1,u,y)+nor(1,u,y)*.035 for u, y in R_], [nor(1,u,y) for u, y in R_], .065, 'acier')
with pris(ELY[-1]):
    # plaque de la Fonderie et fêlure de la cloche
    u, y = .5, .72; n = nor(-1,u,y); p = peau(-1,u,y)+n*.016; F = base3(p, UX-n*n.x, n)
    plaque('Plaque', [rectangle(.92, .42, 0)], .04, F, 'fer_blanc', .008); texte('F·4471', F@Matrix.Translation((0,0,.026)), .27, 'encre', 0.)
    clou([F@V3((x,0,.02)) for x in (-.41,.41)], [n, n], .032, 'acier')
    F_ = [(.0,.12), (.1,.19), (.17,.13), (.27,.2), (.34,.17), (.42,.22)]
    nappe('Felure', [[peau(-1,u,y+d)+nor(-1,u,y+d)*.006 for d in (-.016*(1-u*1.8), .016*(1-u*1.8))] for u, y in F_], 'trou', lambda q: (0, q[1], .5))

# ---------------- masselotte de récolte : bronze sur deux lames, cliquet à 40 dents
MS = pivot('masselotte', (0,1.05,.74), C)
with pris(MS):
    for x in (-.24,.24): plaque('Lame_plate', [rectangle(.1, .55, 0, x, 1.3)], .025, Matrix.Translation((0,0,.74)), 'acier_poli', .005)
    baton('Masselotte', (-.36,1.55,.76), (.36,1.55,.76), .15, 'bronze', 10); tour('Bague', [(.13,0), (.175,.01), (.175,.09), (.13,.1)], repere((-.05,1.55,.76), UX), 'acier', 10)
    plaque('Doigt_cliquet', [[(1.44,.74), (1.56,.74), (1.3,1.0), (1.26,.98)]], .03, base3((.43,0,0), UY, UX), 'acier', .006)
RQ = pivot('rochet', (.45,1.18,.84), C, UX, UY)
with pris(RQ):
    rq = [((.19+(.035 if i % 2 else 0))*math.cos(i*math.pi/40), (.19+(.035 if i % 2 else 0))*math.sin(i*math.pi/40)) for i in range(80)]
    maillage('Rochet_40', [(x, y, z) for z in (.025, -.025) for x, y in rq], [tuple(range(80))]+[(i, 80+i, 80+(i+1) % 80, (i+1) % 80) for i in range(80)], 'laiton', lisse=20.).matrix_world = RQ.matrix_world.copy()
with pris(C):
    for x in (-.24,.24): boite('Sabot', (x,1.03,.66), (.16,.14,.2), 'fer_noir', .02)
    baton('Axe_rochet', (0,1.18,.84), (.52,1.18,.84), .035, 'acier', 5); baton('Support_rochet', (0,1.18,.52), (0,1.18,.86), .05, 'fer_noir', 5, 1)

# ---------------- godet à huit rivets sous le ventre : berceau ouvert, poussoir à ressort, bec
zg, rg = .28, .2
with pris(C):
    A = np.linspace(rad(195), rad(345), 6)
    nappe('Godet', [[(rg*math.cos(a), y, zg+rg*math.sin(a)) for a in A] for y in (-1.3,1.28)], 'fer_blanc', lambda q: (0, q[1], zg))
    for y in (-1.26,1.26):
        tuyau('Collier_godet', [(rg*1.06*math.cos(a), y, zg+rg*1.06*math.sin(a)) for a in np.linspace(rad(170), rad(370), 4)]+[(.2,y,.52)], .03, 'fer_noir', False, None, 3, False)
    tour('Bec', [(.205,0), (.17,.2), (.15,.32), (.18,.36), (.1,.36)], repere((0,-1.28,zg), (0,-1,-.16)), 'fer_blanc', 10)
    baton('Butee', (0,1.5,zg), (0,1.54,zg), .2, 'fer_noir', 8); baton('Lien_butee', (0,1.52,zg), (0,1.45,.52), .035, 'fer_noir', 4, 0)
    boudin('Ressort_godet', (0,.98,zg), (0,1.5,zg), .12, .024, 4, 'acier')
PO = pivot('poussoir', (0,.93,zg), C)
with pris(PO):
    baton('Poussoir', (0,.9,zg), (0,1.0,zg), .17, 'bronze', 8); baton('Tirette', (-.16,.95,zg), (-.34,.95,zg+.06), .035, 'laiton', 5); tour('Bouton', [(0,-.07), (.07,0), (0,.07)], Matrix.Translation((-.34,.95,zg+.06)), 'peinture_rouge', 8)
    for i in range(7):
        y = .8-i*.29; baton('Tige_rivet', (0,y,zg-.055), (0,y-.295,zg-.055), .065, 'cuivre', 5, 0); tour('Tete_rivet', [(0,0), (.15,0), (.11,.055), (0,.085)], repere((0,y,zg-.055), UY), 'cuivre', 5)
with pris(C):
    tour('Rivet_presente', [(0,0), (.12,0), (.1,.05), (0,.075)], repere((0,-1.6,zg-.07), (0,-1,-.16)), 'cuivre', 8)

# ---------------- six pattes de fil à semelle aimantée
PAT = {}
HY = (-.72,.2,1.05); FY = (-1.12,.28,1.68)
for s in (1,-1):
    for i in range(3):
        H = V3((s*.72,HY[i],.53)); A = V3((s*(1.4,1.56,1.38)[i], FY[i], .11)); K = V3((s*(1.24,1.38,1.2)[i], (HY[i]+FY[i])/2, .8))
        cu = pivot(f'cuisse_{i}{"d" if s > 0 else "g"}', H, C); ti = pivot(f'tibia_{i}{"d" if s > 0 else "g"}', K, cu); pi = pivot(f'pied_{i}{"d" if s > 0 else "g"}', A, ti); refait = s < 0 and i == 2
        with pris(C): baton('Hanche', (H.x, H.y-.14, .52), (H.x, H.y+.14, .52), .095, 'bronze', 4)
        with pris(cu): tuyau('Femur', [H, H.lerp(K, .55)+V3((0,0,.06)), K], .11, 'cuivre' if refait else 'acier', False, [1.15,1,.95], 4, False); baton('Genou', K-V3((0,.11,0)), K+V3((0,.11,0)), .11, 'bronze', 4)
        with pris(ti):
            tuyau('Tibia', [K, K.lerp(A, .5)+V3((s*.1,0,.02)), A], .09, 'laiton' if refait else 'acier', False, [1.1,1,.85], 4, False)
            if refait:
                for k in range(2): tour('Ligature', [(.098,-.02), (.128,0), (.098,.02)], repere(K.lerp(A, .25+.09*k), A-K), 'fer_noir', 6)
        with pris(pi):
            k = 1.2 if (s > 0 and i == 0) else 1.0; F = Matrix.Translation((A.x, A.y, 0))
            tour('Semelle', [(0,.0), (.29*k,.0), (.29*k,.06), (.11,.1), (0,.15)], F, 'fer_noir' if not refait else 'bronze', 8)
            tour('Aimant', [(.21*k,.06), (.16*k,.11), (.09,.1)], F, 'peinture_rouge' if i != 1 else 'peinture_noire', 7)
            if (s, i) in ((1,0), (-1,1), (1,2)):        # barbe de paillettes de fer
                V = []
                for j in range(9):
                    a = j*.72+i; q = V3((A.x+.28*k*math.cos(a), A.y+.28*k*math.sin(a), .012)); o = V3((math.cos(a), math.sin(a), 0)); t = V3((-o.y, o.x, 0)); V += [q+t*.025, q-t*.025, q+o*(.09+.05*(j % 3))+UZ*(.03*(j % 2))]
                maillage('Barbe', [tuple(v) for v in V], [(j*3, j*3+1, j*3+2) for j in range(9)]+[(j*3+2, j*3+1, j*3) for j in range(9)], 'fer_rouille' if 'fer_rouille' in NOMS_MATIERES else 'fer_noir')
        PAT[(s, i)] = (cu, ti, pi, H, K, A)

# ---------------- commande de marche : un balancier laiton pousse une tringle par côté, qui décroche les trois hanches
BAL = pivot('balancier_marche', (0,-.9,.62), C); TR = {}
with pris(BAL):
    baton('Balancier', (-.95,-.9,.47), (.95,-.9,.47), .05, 'laiton', 4)
with pris(C): baton('Pivot_balancier', (0,-.9,.42), (0,-.9,.56), .07, 'bronze', 6, 1)
for s in (1,-1):
    TR[s] = pivot('tringle_'+('d' if s > 0 else 'g'), (s*.91,.2,.44), C)
    with pris(TR[s]):
        baton('Tringle', (s*.91,-.98,.46), (s*.91,1.13,.43), .05, 'laiton', 4)
        for y in HY: baton('Levier', (s*.93,y,.445), (s*.72,y,.53), .04, 'acier', 4, 0)

# ---------------- ancres et émetteurs
ancre('regard', (0,-1.6,1.1), (0,-1,0), parent=C)
ancre('main', (0,.3,1.52), UZ, parent=C, cote='dos')
ancre('interaction', (.45,1.18,1.05), UZ, parent=C, action='huiler_cliquet')
ancre('interaction', (0,0,1.6), UZ, parent=C, action='decoller')
vapeur((0,-2.14,.05), (0,0,1), .06, .006, .15, 'suie', 2.0, C)       # poussière de calamine chassée à chaque coup
vapeur((.5,1.18,.7), (0,0,-1), .03, .004, .08, 'goutte', .1, C)     # la goutte d'huile du cliquet

# ---------------- poses
def poser_pattes(dz=0., dy=0., t=None, foulee=0., leve=0., but=None):
    """t : marche à trépied ; sinon pieds posés (but : décalage par patte), la caisse déplacée de dz, dy"""
    bpy.context.view_layer.update(); Mc = C.matrix_world@_inv
    for (s, i), (cu, ti, pi, H, K, A) in PAT.items():
        if t is not None:
            ph = 0. if (i % 2 == 0) == (s > 0) else .5
            patte(cu, ti, pi, H, K, A, t+ph, foulee, leve, .5, (s, 0, 1), (0, 0, dz))
        else:
            d = V3(but(s, i)) if but else V3((0,0,0)); A1 = A+d; H1 = Mc@H; K1 = cinematique2(H1, A1, (K-H).length, (A-K).length, (s, 0, 1)); orienter(cu, H, K, H1, K1); orienter(ti, K, A, K1, A1)
            W = _repos_monde(pi); pi.matrix_world = Matrix.Translation(A1-A)@W; bpy.context.view_layer.update()
from anim import _repos_monde
bpy.context.view_layer.update(); _inv = C.matrix_world.inverted()
FRAPPE = math.degrees(math.atan(.42/2.49))
def elytres(ouv, v=0.):
    """ouv : 0 fermées, 1 écartées (environ 40 degrés par coque) ; v : tintement"""
    for s in (1,-1): tourner(ELY[s], x=15*ouv+v, y=s*34*ouv, z=-s*26*ouv)
def antennes(x=0., z=0., xg=None, zg_=None):
    tourner(ANT[1], x=x, z=z); tourner(ANT[-1], x=x if xg is None else xg, z=z if zg_ is None else zg_)
def mouvement(tours_came):
    tourner(P12, z=-360*tours_came); tourner(R48, z=90*tours_came)

def repos(t):
    """4 s, récolte : collé à la tôle, la masselotte rebondit, le rochet avance, les antennes tâtent"""
    choc = abs(onde(t, 8)); placer(C, dz=.008*choc, rx=1.2*onde(t, 1))
    mouvement(0.); tourner(RQ, z=360*t); tourner(MS, x=11*max(0, onde(t, 16))**.7-5*max(0, -onde(t, 16)))
    elytres(.04+.035*onde(t, 2)*max(0, onde(t, 1)), .3*onde(t, 16)); antennes(3*onde(t, 1)-2, 13*onde(t, 1, .1), 3*onde(t, 2, .3), -11*onde(t, 1, -.2))
    tourner(MT, x=.8*onde(t, 8)); tourner(PO); poser_pattes()
def marche(t):
    """0,4 s : trépied alterné, caisse qui trottine, antennes qui tremblent"""
    dz = .035*abs(onde(t, 1, .25)); placer(C, dz=dz, ry=2.5*onde(t), rz=3*onde(t, 1, .25), rx=1.5*onde(t, 2))
    mouvement(.07*onde(t, 1)); tourner(RQ); tourner(MS, x=1.5*onde(t, 2))
    for s_ in (1,-1): placer(TR[s_], dy=.08*s_*onde(t))
    tourner(BAL, z=5*onde(t)); elytres(.0, 1.2*max(0, onde(t, 2)))
    antennes(4*onde(t, 2)-3, 14*onde(t), 4*onde(t, 2, .25)-3, 14*onde(t))
    tourner(MT, x=1.5*onde(t, 2, .2)); tourner(PO); poser_pattes(dz, t=t, foulee=.6, leve=.2)
def travail(t):
    """2 s : élytres écartés, quatre coups. La came lève le bras comme la racine de l'angle, puis la marche le lâche"""
    u = (4*t+.55) % 1.
    if u < .86: h = math.sqrt(u/.86)
    elif u < .93: h = 1-(u-.86)/.07
    else: h = .0
    x = FRAPPE*(1-h*1.35)                                   # h = 0 : panne sur la tête du rivet ; h = 1 : armé au-dessus du repos
    d = (u-.93) % 1.; choc = math.exp(-d*9)                 # temps depuis l'impact, en tours de came
    tourner(MT, x=x); mouvement(4*t); tourner(RQ); tourner(MS, x=10*choc*math.sin(d*40))
    placer(C, dz=.045*choc*math.sin(d*25)+.01*h, rx=2.4*choc-1.4*h)
    elytres(1., 2.8*choc*math.sin(d*55)); antennes(-5+2.5*choc*math.sin(d*45), 3*onde(t)); tourner(PO, y=0)
    placer(PO, dy=-.035*choc); poser_pattes(.01*h)
def peur(t):
    """1,2 s : secoué, il rentre pattes et antennes et se plaque ; élytres serrés qui tintent"""
    tr = onde(t, 14); placer(C, dz=-.05+.008*tr, rz=1.2*tr)
    mouvement(0.); tourner(RQ); tourner(MS, x=4*tr); elytres(0., .5*abs(tr)); antennes(-9+tr, -32, -9-tr, 30); tourner(MT, x=3+tr); tourner(PO)
    poser_pattes(but=lambda s, i: (-.3*s, (.22, 0, -.28)[i], 0))
def froid(t):
    """5 s : ressort à bout, élytres à demi ouverts, un coup mou qui ne frappe plus"""
    r = .5-.5*math.cos(2*math.pi*t); c = bosse(t)
    placer(C, dz=-.03+.012*r, rx=2.2+.6*r); mouvement(0.); tourner(RQ); tourner(MS, x=2*onde(t, 3)*r)
    elytres(.38+.06*r, 1.5*c*onde(t, 20)); antennes(-7+1.5*r, -8, -6, 6+2*r); tourner(MT, x=3.5+2.5*c-1.5*r); tourner(PO); poser_pattes()
bosse = lambda t: float(lisse01(.55, .7, t)*(1-lisse01(.72, .76, t)))
cycle('repos', 4., repos); cycle('marche', .4, marche, avance=.012); cycle('travail', 2., travail); cycle('peur', 1.2, peur); cycle('froid', 5., froid)

exporter(dict(titre='Scarabée riveur', resume='Riveteur à ressort de 35 mm : il colle ses six semelles à la tôle, écarte sa cloche et frappe tout ce qui ferraille.', espece='BES-MEN-SCAR', metier='river les tôles qui vibrent', fiche='docs/bestiaire/menuaille/scarabees-riveurs.md'), tolerer=('Texte', 'Fente', 'Barbe', 'Felure'), ao_dist=.45)
