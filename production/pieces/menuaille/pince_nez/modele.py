"""Pince-nez (BES-MEN-CHAIN-02), chasseuse de rats : une pince posée debout, presque sans corps.
Devant, deux mâchoires d'acier noir de 5 cm autour d'un carré mâle de 5 mm ; derrière, un barillet couché et vitré (à gauche),
et le train 12/36 à nu, les secteurs de synchronisation des mâchoires et le frein à ailettes (à droite) ; puis deux lames pliées et deux patins. Carré, renvoi d'angle, pignon 12, roue 36, barillet :
25 tours volés au rat en font 8 chez elle. Elle n'a ni queue ni oreille."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('pince_nez', 'menuaille')
rad = math.radians; X_ = V3((1, 0, 0))

# ---------------- cotes (cm)
H = 4.2                                          # axe du carré
YJ, DJ, A0 = -1.7, 1.05, 21.                     # pivots des mâchoires et demi-ouverture à l'affût (degrés)
YP = -.5; AW = rad(30); YW, ZW = YP+1.2*math.cos(AW), H+1.2*math.sin(AW)     # pignon 12, puis roue 36 à 12 mm
RB = 1.9                                         # rayon du barillet
XT = 1.12                                        # plan du train, flanc droit

# ---------------- petites formes économes
def baton(nom, a, b, r, mat, n=6, bouts=2, r1=None):
    a, b = V3(a), V3(b); L = (b-a).length; r1 = r if r1 is None else r1
    return tour(nom, ([(0, 0)] if bouts > 1 else [])+[(r, 0), (r1, L)]+([(0, L)] if bouts else []), repere(a, b-a), mat, n)
def tete_vis(p, n, r=.16, mat='acier', a=0.):
    F = repere(p, n, a); tour('Vis', [(r*1.3, -.04), (r, r*.95), (0, r*1.1)], F, mat, 4)
def helice(a, b, ray, r, n, mat='acier'):
    a, b = V3(a), V3(b); F = repere(a, b-a); L = (b-a).length
    return tuyau('Ressort', [F@V3((ray*math.cos(t), ray*math.sin(t), L*t/(2*math.pi*n))) for t in np.linspace(0, 2*math.pi*n, int(n*5)+1)], r, mat, False, n=3, bouts=False)
def huileur(p, n, r=.15):
    tour('Graisseur', [(r*.5, -.2), (r*.55, r*.9), (r, r*1.1), (r*.9, r*2.2), (0, r*2.6)], repere(p, n), 'laiton', 5)
def anneau(nom, c, n, R_, r, mat, k=10, s=4):
    F = repere(c, n); return tuyau(nom, [F@V3((R_*math.cos(a), R_*math.sin(a), 0)) for a in np.linspace(0, 2*math.pi, k+1)], r, mat, False, n=s, bouts=False)
def ruban(nom, pts, larg, ep, mat, haut=X_):
    """lame plate : larg selon haut, ep en travers"""
    P = [V3(p) for p in pts]; V = []; k = len(P); w = larg if isinstance(larg, (list, tuple)) else [larg]*k
    for i, p in enumerate(P):
        t = (P[min(i+1, k-1)]-P[max(i-1, 0)]).normalized(); c = V3(haut).normalized(); e = t.cross(c).normalized()
        V += [p+c*w[i]/2+e*ep/2, p-c*w[i]/2+e*ep/2, p-c*w[i]/2-e*ep/2, p+c*w[i]/2-e*ep/2]
    F = [[i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j] for i in range(k-1) for j in range(4)]+[[3, 2, 1, 0], [4*k-4, 4*k-3, 4*k-2, 4*k-1]]
    return maillage(nom, [tuple(v) for v in V], F, mat, lisse=35.)
def rouage(nom, m, z, ep, Mx, mat, ri=0., bras=0, rm=.2):
    """roue dentée allégée (4 points par dent), moyeu et bras, inscrite au registre de contrôle"""
    rp = m*z/2; p = 2*math.pi/z; rr = rp-1.16*m; n = 4*z
    V = [(r*math.cos(a), r*math.sin(a), h) for h in (ep/2, -ep/2) for i in range(z) for r, a in zip((rr, rp+m, rp+m, rr), p*(i+np.array((-.3, -.13, .13, .3))))]; F = []
    for i in range(z): b = 4*i; F += [(b, b+1, b+2, b+3)]+[(b+k, n+b+k, n+b+(k+1) % 4+(0 if k < 3 else 4), b+(k+1) % 4+(0 if k < 3 else 4)) for k in range(3)]+[(b+3, n+b+3, n+(b+4) % n, (b+4) % n)]
    F = [tuple(v % (2*n) for v in f) for f in F]
    if ri:
        c = len(V); k = 18
        V += [(r*math.cos(2*math.pi*j/k), r*math.sin(2*math.pi*j/k), h) for h in (ep/2, -ep/2) for r in (rr+.005, ri) for j in range(k)]; k_ = k
        for j in range(k):
            q = (j+1) % k
            F += [(c+k+j, c+j, c+q, c+k+q), (c+k+j, c+k+q, c+3*k+q, c+3*k+j)]
        for i in range(bras):
            a = 2*math.pi*i/bras+.3; u = V3((math.cos(a), math.sin(a), 0)); w = V3((-u.y, u.x, 0)); c = len(V)
            V += [tuple(u*r+w*e*s+UZ*h) for h in (ep*.45, -ep*.45) for r, e in ((rm*.6, .09), (ri*1.03, .065)) for s in (1, -1)]
            F += [(c, c+1, c+3, c+2), (c, c+2, c+6, c+4), (c+1, c+5, c+7, c+3)]
    else:
        c = len(V); k = 12; V += [(rr*1.01*math.cos(2*math.pi*j/k), rr*1.01*math.sin(2*math.pi*j/k), h) for h in (ep/2, -ep/2) for j in range(k)]
        F += [tuple(range(c, c+k))]
    o = maillage(nom, V, F, mat, lisse=30.); o.matrix_world = Mx; ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=0., M=Mx.copy()))
    if ri: tour('Moyeu', [(rm, -ep*.6), (rm, ep*.8), (rm*.55, ep*1.1), (0, ep*1.1)], Mx, 'bronze', 8)
    return o
def conique(nom, a, b, r0, r1, mat, z=10):
    """pignon conique du renvoi d'angle : tronc de cône taillé"""
    a, b = V3(a), V3(b); L = (b-a).length; F = repere(a, b-a); n = 2*z
    V = [tuple(F@V3((r*(1 if (i//1) % 2 else .78)*math.cos(2*math.pi*i/n), r*(1 if i % 2 else .78)*math.sin(2*math.pi*i/n), h))) for r, h in ((r0, 0), (r1, L)) for i in range(n)]
    return maillage(nom, V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n-1, -1, -1)), tuple(range(n, 2*n))], mat, lisse=20.)

C = pivot('corps', (0, -1.3, 0))
PJ = {s: pivot('machoire_haute' if s > 0 else 'machoire_basse', (0, YJ, H+s*DJ), C) for s in (1, -1)}
PW = pivot('roue_barillet', (0, YW, ZW), C); PP = pivot('arbre_renvoi', (0, YP, H), C); PC = pivot('carre', (0, YP, H), C)
PS = pivot('poussoir', (0, -3.0, H-1.2), C)

# ---------------- mâchoires : deux flasques d'acier noir, un mors en travers, des dents brillantes et inégales
def jr(s, u, v):
    """point du profil de la mâchoire haute (u vers l'avant, v au-dessus de l'axe du carré), ouvert de A0, côté s"""
    a = rad(A0); du, dv = u, v-DJ; return u if False else (du*math.cos(a)-dv*math.sin(a), s*(DJ+du*math.sin(a)+dv*math.cos(a)))
W3 = lambda s, x, u, v: V3((x, YJ-jr(s, u, v)[0], H+jr(s, u, v)[1]))
PROF = [(-.42, .72), (-.3, 1.55), (.35, 1.85), (1.3, 2.28), (2.6, 2.34), (4.2, 1.6), (5.02, .5), (4.98, .04), (4.55, .04), (4.38, .5), (3.5, .92), (2.0, 1.08), (.35, .55)]
JOUR = [(1.25, 1.45), (3.3, 1.35), (3.45, 1.55), (2.45, 1.95), (1.4, 1.88)]
for s in (1, -1):
    with pris(PJ[s]):
        for x in (-.72, .72):
            o = [jr(s, *q) for q in PROF]; t = [jr(s, *q) for q in JOUR]
            if s < 0: o, t = o[::-1], t[::-1]
            plaque('Machoire', [o, t], .3, base3((x, YJ, H), -UY, -UX), 'fer_noir', 0)
            ruban('Chant', [W3(s, x, u, v+.03) for u, v in PROF[1:6]], .36, .11, 'acier')
        # mors : barre en travers au bout des deux flasques, tranchant poli par les nez de rats
        a, b = W3(s, -.95, 4.74, .28), W3(s, .95, 4.74, .28); baton('Mors', a, b, .26, 'fer_noir', 6)
        baton('Entretoise', W3(s, -.9, 2.1, 1.98), W3(s, .9, 2.1, 1.98), .11, 'acier', 5)
        ruban('Tranchant', [W3(s, 0, 5.02, .42), W3(s, 0, 4.98, .02), W3(s, 0, 4.58, .03)], 1.2, .09, 'acier_poli')
        dents = ((-.52, .48, 4.62), (-.17, .34, 4.5), (.18, .16, 4.6), (.53, .55, 4.6)) if s > 0 else ((-.5, .4, 4.6), (.0, .55, 4.55), (.5, .3, 4.62))
        for x, l, u in dents:
            p = [W3(s, x-.14, u+.2, .1), W3(s, x+.14, u+.2, .1), W3(s, x+.14, u-.22, .16), W3(s, x-.14, u-.22, .16), W3(s, x, u, -.08-l)]
            F = [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)]
            maillage('Dent', [tuple(q) for q in p], F if s > 0 else [f[::-1] for f in F], 'acier_poli', lisse=10.)
        # ergots de traction et moyeu
        baton('Axe_machoire', (-1.02, YJ, H+s*DJ), (1.02, YJ, H+s*DJ), .2, 'acier_poli', 8)
        for x in (-1.0,): tour('Rondelle_axe', [(.18, 0), (.42, 0), (.3, .17), (0, .17)], repere((x-.08*np.sign(x), YJ, H+s*DJ), (np.sign(x), 0, 0)), 'bronze', 5); tete_vis((x+.08*np.sign(x), YJ, H+s*DJ), (np.sign(x), 0, 0), .15, a=.5*s)
with pris(PJ[1]):
    for x in (-.95, .95): huileur((x*.95, YJ+.02, H+DJ+.16), (x*.3, .15, 1), .14)
# rustine sur la mâchoire haute : une fêlure bridée par deux vis
with pris(PJ[1]):
    ruban('Attelle', [W3(1, .9, 2.55, 2.14), W3(1, .9, 3.2, 1.98), W3(1, .9, 3.75, 1.7)], .06, .3, 'laiton', haut=X_)
    for u, v in ((2.65, 2.12), (3.62, 1.76)): tete_vis(W3(1, .93, u, v), X_, .09, 'acier', u)
# anneau de queue de rat, coincé entre deux dents du mors inférieur
with pris(PJ[-1]):
    c = W3(-1, .28, 4.5, -.12); anneau('Anneau_queue', c, (.25, -1, .45), .42, .12, 'laiton', 9, 4)

# ---------------- ressorts de fermeture : un de chaque côté, entre les talons des mâchoires et la platine
for s in (1, -1):
    a = W3(s, -.18, -.0, 1.38); a.x = 1.42; b = V3((1.42, -1.0, H+s*.25))
    av = set(bpy.data.objects); helice(a, b, .14, .055, 3, 'acier_poli'); baton('Ergot', (.72, a.y, a.z), (1.52, a.y, a.z), .07, 'acier', 5)
    viser(set(bpy.data.objects)-av, PJ[s], a, C, b)
    with pris(C): baton('Plot_ressort', (.3, b.y, b.z), (1.52, b.y, b.z), .08, 'bronze', 5)

# ---------------- synchronisation : deux secteurs de 42 dents, module 0,5, sur les axes des mâchoires (entraxe 21 mm)
XS = 1.07
for s in (1, -1):
    pas = 2*math.pi/42; rp = DJ; prof = [(.3*math.cos(a), .3*math.sin(a)) for a in (s*rad(30), s*rad(90), s*rad(150))]
    centre = -s*math.pi/2+(0 if s > 0 else pas/2)
    for k in (range(-4, 5) if s > 0 else range(-5, 4)):
        for rr, da in ((rp-.058, -.3), (rp+.05, -.13), (rp+.05, .13), (rp-.058, .3)):
            a = centre+(k+da)*pas; prof.append((rr*math.cos(a), rr*math.sin(a)))
    with pris(PJ[s]):
        a, da = -s*math.pi/2, .5
        jour = [(rr*math.cos(a+t), rr*math.sin(a+t)) for rr, t in ((.48, -da), (.82, -da), (.82, da), (.48, da))]
        plaque('Secteur', [prof, jour if s > 0 else jour[::-1]], .18, base3((XS, YJ, H+s*DJ), UY, X_), 'laiton', 0)
        tete_vis((XS+.12, YJ, H+s*DJ), X_, .2, 'acier', .4)
        tete_vis((XS+.09, YJ+.3, H+s*(DJ-.3)), X_, .09, 'acier_poli', .2)
# gâchette d'armement : elle retient la mâchoire haute ouverte, la morsure la soulève
PG = pivot('gachette', (XS, -.7, H+1.5), C)
with pris(PG):
    ruban('Gachette', [(XS, -.7, H+1.5), (XS, -.9, H+1.08), (XS, -1.02, H+.5), (XS, -1.2, H+.44)], .14, .15, 'acier_poli')
    tete_vis((XS+.08, -.7, H+1.5), X_, .14, 'bronze')
with pris(C): baton('Plot_gachette', (.3, -.7, H+1.5), (XS, -.7, H+1.5), .09, 'acier', 5)

# ---------------- nez : palier du carré, carré mâle, renvoi d'angle
with pris(C):
    F = repere((0, -1.55, H), (0, -1, 0))
    tour('Nez', [(.66, -.25), (.66, .35), (.52, .5), (.52, 1.0), (.62, 1.05), (.62, 1.25), (.36, 1.3)], F, 'laiton_mat', 10)
    anneau('Jonc_nez', (0, -2.2, H), UY, .56, .06, 'laiton', 9, 3)
    for a in (.6, 2.55): tete_vis((.53*math.cos(a), -2.1-.25*math.sin(a*2), H+.53*math.sin(a)), (math.cos(a), 0, math.sin(a)), .09, a=a)
    huileur((-.2, -2.35, H+.55), (-.3, 0, 1))
with pris(PC):
    baton('Arbre_carre', (0, YP-.1, H), (0, -3.15, H), .2, 'acier_poli', 8)
    tour('Collet_carre', [(.2, 0), (.42, .02), (.42, .2), (.3, .3), (0, .3)], repere((0, -2.9, H), (0, -1, 0)), 'bronze', 9)
    boite('Carre', (0, -3.62, H), (.5, .92, .5), 'acier_poli', 0)
    tour('Pointe_carre', [(.3, 0), (.14, .22), (0, .25)], repere((0, -4.03, H), (0, -1, 0), rad(45)), 'acier_poli', 4)
    conique('Conique_menant', (0, -.95, H), (0, -.68, H), .36, .2, 'bronze')
with pris(PP):
    conique('Conique_mene', (.42, YP, H), (.17, YP, H), .36, .2, 'bronze')
    baton('Arbre_renvoi', (-.3, YP, H), (2.12, YP, H), .11, 'acier_poli', 6)
    # frein à ailettes : la succion s'y perd en air chaud au lieu de casser les dents
    tour('Moyeu_frein', [(.2, 0), (.2, .24), (0, .3)], repere((1.82, YP, H), X_), 'bronze', 7)
    for i in range(3):
        a = i*2*math.pi/3+.5; u = V3((0, math.cos(a), math.sin(a))); o = V3((1.94, YP, H))
        baton('Rayon_frein', o, o+u*.45, .05, 'acier', 4)
        ruban('Ailette', [o+u*.38, o+u*.82], .42, .06, 'laiton', haut=(X_+u.cross(X_)*.8).normalized())
M12 = base3((XT, YP, H), UY, X_); M36, ph = engrener(M12, .05, 12, 36, AW)
with pris(PP):
    rouage('Pignon_12', .05, 12, .34, M12, 'acier')
with pris(PW):
    rouage('Roue_36', .05, 36, .22, M36@Matrix.Rotation(ph, 4, 'Z'), 'laiton', ri=.69, bras=5, rm=.23)
    # rochet coaxial, derrière le cliquet : la lame ne se débande pas
    F = base3((XT-.24, YW, ZW), UY, X_); pts = []
    for i in range(14): a = 2*math.pi*i/14; pts += [(.5*math.cos(a), .5*math.sin(a)), (.37*math.cos(a+.1), .37*math.sin(a+.1))]
    plaque('Rochet', [pts], .13, F, 'acier', 0)
    baton('Arbre_barillet', (-2.95, YW, ZW), (1.68, YW, ZW), .14, 'acier_poli', 8)
    boite('Carre_secours', (-3.02, YW, ZW), (.3, .24, .24), 'acier', .03)

# ---------------- châssis : deux platines ajourées, piliers, pont du train
def platine(x, ep, mat, trous):
    out = [(-1.75, -.5), (-.9, -1.05), (.2, -1.25), (1.4, -1.0), (2.65, -.75), (2.8, -.3), (2.25, .15), (1.6, 1.0), (.55, 1.55), (-.55, 1.45), (-1.2, .75), (-1.75, .55)]
    plaque('Platine', [out]+trous, ep, base3((x, 0, H), UY, X_), mat, 0)
with pris(C):
    platine(-.33, .14, 'fer_noir', [cercle(1.75, -.4, .36, 9), cercle(-.55, .65, .38, 9), [(.0, -.95), (1.1, -.78), (.9, -.3), (.1, -.35)]])
    for y, z in ((-1.3, H-.55), (2.3, H-.45), (.4, H+1.25)): baton('Pilier', (-2.55, y, z), (-.3, y, z), .11, 'acier', 6) if y != .4 else None
    # pont du train : un doigt qui tient les deux axes sans cacher les dents
    p, w = V3((1.6, YP, H)), V3((1.6, YW, ZW))
    ruban('Pont', [p+V3((0, -.32, -.19)), p, w, w+V3((0, .42, -.5)), w+V3((0, .55, -1.45))], .1, .2, 'laiton_mat', haut=X_)
    baton('Colonne_pont', (-.3, w.y+.55, w.z-1.45), (1.62, w.y+.55, w.z-1.45), .1, 'acier', 6)
    for q, r in ((p, .17), (w, .2), (w+V3((0, .55, -1.45)), .12)): tour('Chaton', [(r*1.5, -.02), (r*1.4, .08), (r, .11), (0, .11)], repere(q, X_), 'bronze', 6); tete_vis(q+V3((.1, 0, 0)), X_, r*.62, a=q.y)
    # cliquet et son ressort-lame
    a = V3((XT-.24, YW+.62, ZW+.55))
    plaque('Cliquet', [[(0, -.14), (.14, 0), (0, .16), (-.55, -.12), (-.62, -.34)]], .12, base3(a, UY, X_), 'acier', 0)
    tete_vis(a+V3((.07, 0, 0)), X_, .09)
    ruban('Ressort_cliquet', [a+V3((0, -.2, .16)), a+V3((0, .25, .25)), a+V3((0, .46, -.2)), a+V3((0, .36, -.62))], .09, .05, 'acier_poli')
    baton('Plot_lame', (-.3, a.y+.36, a.z-.62), (a.x+.05, a.y+.36, a.z-.62), .06, 'acier', 4)
    baton('Plot_cliquet', (-.3, a.y+.0, a.z), (a.x, a.y, a.z), .07, 'acier', 5)

# ---------------- barillet couché, flanc gauche : joues de laiton, verre cerclé, lame spirale dedans
FB = base3((0, YW, ZW), UY, X_)                 # repère du barillet : Z local = +X
with pris(C):
    for x0, x1 in ((-2.55, -2.05), (-.95, -.46)):
        tour('Virole', [(RB-.14, x0), (RB+.08, x0+.08), (RB+.08, x1-.08), (RB-.14, x1)], FB, 'laiton', 12)
        for k in range(2):
            a = k*2*math.pi/2+(.3 if x0 < -2 else .9); tete_vis((np.clip((x0+x1)/2, -2.4, -.6), YW+(RB+.05)*math.cos(a), ZW+(RB+.05)*math.sin(a)), (0, math.cos(a), math.sin(a)), .085, 'bronze', a)
    tour('Verre', [(RB-.05, -2.08), (RB+.015, -1.5), (RB-.05, -.92)], FB, 'verre', 12)
    for a in (rad(8), rad(128), rad(250)):
        u = V3((0, math.cos(a), math.sin(a))); baton('Barrette', V3((-2.15, YW, ZW))+u*(RB+.04), V3((-.85, YW, ZW))+u*(RB+.04), .07, 'laiton_mat', 5)
    # joue extérieure ajourée : quatre bras, on voit la lame
    T = [cercle(0, 0, RB-.1, 14)]
    for i in range(4):
        a = i*math.pi/2+.55; T.append([(.6*math.cos(a+t), .6*math.sin(a+t)) for t in (.3, 1.27)]+[((RB-.36)*math.cos(a+t), (RB-.36)*math.sin(a+t)) for t in (1.42, .72, .15)])
    plaque('Joue_barillet', T, .13, base3((-2.52, YW, ZW), UY, X_), 'laiton_mat', 0)
    tour('Fond_barillet', [(RB-.1, 0), (0, 0)], base3((-.5, YW, ZW), UY, X_), 'fer_noir', 18)
    tour('Chapeau', [(.5, 0), (.46, .14), (.28, .22), (.2, .22)], repere((-2.58, YW, ZW), -X_), 'bronze', 12)
    for k in range(2): a = k*3.14+.4; tete_vis((-2.72, YW+.37*math.cos(a), ZW+.37*math.sin(a)), -X_, .075, a=a)
    # plaque de saisie volée, rivée de travers sur la virole
    a = rad(62); n = V3((0, math.cos(a), math.sin(a))); F = base3(V3((-.71, YW, ZW))+n*(RB+.07), n.cross(X_), n)
    plaque('Poincon', [[(-.52, -.2), (.5, -.24), (.56, .19), (-.5, .24)]], .06, F, 'cuivre', 0)
    maillage('Frappe', [tuple(F@V3((-.3+.2*k+dx, dy*h, .03))) for k, h in enumerate((.13, .13, .06, .13)) for dx, dy in ((-.03, -1), (.03, -1), (.03, 1), (-.03, 1))], np.arange(16).reshape(-1, 4), 'trou')
PT = pivot('temoin', (-2.84, YW, ZW), C)
with pris(PT):
    ruban('Temoin', [(-2.84, YW+.35, ZW+.2), (-2.84, YW, ZW), (-2.84, YW-1.0, ZW-.58), (-2.84, YW-1.45, ZW-.84)], [.3, .42, .16, .04], .07, 'peinture_rouge', haut=UY)
with pris(C):
    for k in range(3):
        a = rad(210-k*110); tete_vis((-2.6, YW+1.68*math.cos(a), ZW+1.68*math.sin(a)), -X_, .09, 'acier_poli', a)
with pris(PW):
    sp = [(.24+1.44*(i/26)**.85, i/26*2*math.pi*3.5) for i in range(27)]
    ruban('Lame_spirale', [(0, YW+r*math.cos(a), ZW+r*math.sin(a)) for r, a in sp], 1.0, .085, 'acier_poli', haut=X_).location.x = -1.55
    baton('Bonde', (-2.1, YW, ZW), (-1.0, YW, ZW), .25, 'bronze', 8, 1)

# ---------------- œil de guet : une grosse lentille unique plantée sur la mâchoire haute, sous un volet-paupière
EO = W3(1, .06, 1.55, 2.78); EN = V3((.22, -1, -.14)).normalized(); K_ = 1.5
PV = pivot('volet', EO+V3((0, .02, .1)), PJ[1]); PO = pivot('oeil', EO, PJ[1])
with pris(PJ[1]):
    ruban('Col_oeil', [W3(1, 0, 2.15, 1.98), W3(1, 0, 1.85, 2.3), EO-EN*.6], .5, .24, 'laiton_mat')
with pris(PO):
    F = repere(EO, EN); Q_ = lambda l: [(a*K_, b*K_) for a, b in l]
    tour('Lunette', Q_([(.22, -.55), (.4, -.45), (.4, -.05), (.52, 0), (.52, .17), (.38, .2)]), F, 'laiton', 10)
    tour('Iris', Q_([(.4, .1), (.17, .13)]), F, 'braise', 10)['intensite'] = .6; tour('Pupille', Q_([(.19, .08), (0, .16)]), F, 'peinture_noire', 8)
    tour('Lentille', Q_([(.38, .14), (.42, .2), (.28, .27), (0, .3)]), F, 'verre', 8)
with pris(PV):
    V = [EO+V3((.86*math.cos(a), 0, .86*math.sin(a)))+EN*h for h in (-.1, .52) for a in np.radians(np.linspace(12, 168, 8))]
    maillage('Volet', [tuple(v) for v in V], [(i, i+1, i+9, i+8) for i in range(7)], 'fer_noir', lisse=50.)
    baton('Axe_volet', EO+V3((-.95, 0, .14)), EO+V3((.95, 0, .14)), .08, 'acier', 5)

# ---------------- poussoir sous le menton : le champignon qui libère le cliquet de la proie
with pris(C):
    baton('Guide_poussoir', (0, -1.55, H-1.2), (0, -2.45, H-1.2), .2, 'laiton_mat', 8)
    ruban('Bride_poussoir', [(0, -1.75, H-1.2), (-.05, -1.55, H-.55), (0, -1.5, H-.15)], .34, .14, 'laiton_mat')
with pris(PS):
    baton('Tige_poussoir', (0, -2.1, H-1.2), (0, -3.62, H-1.2), .09, 'acier_poli', 6)
    helice((0, -2.45, H-1.2), (0, -3.3, H-1.2), .17, .04, 4)
    tour('Champignon', [(.05, 0), (.34, .05), (.36, .14), (.24, .24), (0, .27)], repere((0, -3.55, H-1.2), (0, -1, 0)), 'laiton', 10)

# ---------------- pattes arrière : lames pliées (deux feuilles), talon à galet, semelle
HY, HZ = 1.95, H-.35; KY, KZ = 5.35, H+1.15; FY, FZ = 3.95, .42
LEGS = {}
for s, x in ((-1, -2.82), (1, .55)):
    nom = 'droite' if s > 0 else 'gauche'
    P = pivot('hanche_'+nom, (x, HY, HZ), C); K = pivot('genou_'+nom, (x, KY, KZ), P); F_ = pivot('patin_'+nom, (x, FY, FZ), K); LEGS[s] = (x, P, K, F_)
    xa = -2.45 if s < 0 else -.36
    with pris(C):
        baton('Axe_hanche', (min(xa, x)-.25, HY, HZ), (max(xa, x)+.25, HY, HZ), .14, 'acier_poli', 7)
        tete_vis((x+s*(.34 if s > 0 else .27), HY, HZ), (s, 0, 0), .13)
    with pris(P):
        tour('Moyeu_hanche', [(0, -.33), (.42, -.3), (.46, 0), (.42, .3), (0, .33)], base3((x, HY, HZ), UY, X_), 'bronze', 7)
        ruban('Lame_cuisse', [(x, HY, HZ), (x, 2.9, HZ+.95), (x, 4.15, HZ+1.65), (x, KY, KZ)], [.7, .62, .54, .46], .17, 'acier')
        ruban('Contre_lame', [(x, HY+.15, HZ-.15), (x, 3.1, HZ+.72), (x, 4.1, HZ+1.32)], [.5, .42, .28], .1, 'fer_noir')
        ruban('Lien_lame', [(x, 3.0, HZ+.6), (x, 2.93, HZ+1.12)], .78, .18, 'laiton')
        tete_vis((x+.41*s, 2.96, HZ+.86), (s, 0, 0), .09)
    with pris(K):
        baton('Axe_genou', (x-.45, KY, KZ), (x+.45, KY, KZ), .1, 'acier_poli', 6)
        for d in (-1, 1): tour('Joue_genou', [(.38, 0), (.36, .08), (.2, .13), (0, .13)], repere((x+d*.27, KY, KZ), (d, 0, 0)), 'laiton', 6)
        tete_vis((x+s*.42, KY, KZ), (s, 0, 0), .09)
        ruban('Lame_jambe', [(x, KY, KZ), (x, 5.5, KZ-1.0), (x, 5.05, 2.6), (x, FY, FZ+.05)], [.46, .56, .44, .3], .16, 'acier')
        ruban('Contre_jambe', [(x, 5.15, KZ+.05), (x, 5.68, KZ-1.0), (x, 5.33, 2.85)], [.3, .42, .22], .09, 'fer_noir')
        ruban('Lien_jambe', [(x, 5.08, 3.5), (x, 5.8, 3.65)], .68, .17, 'laiton')
    with pris(F_):
        baton('Axe_talon', (x-.26, FY, FZ), (x+.26, FY, FZ), .09, 'acier', 6)
        sole = [(FY-.85, 0), (FY+.5, 0), (FY+.62, .2), (FY+.2, FZ+.14), (FY-.3, FZ), (FY-1.05, .16)]
        plaque('Patin', [[(y, z) for y, z in sole]], .5 if s < 0 else .42, base3((x, 0, 0), UY, X_), 'bronze' if s < 0 else 'cuivre', 0)

# ---------------- patins avant : deux béquilles sous le barillet et le train ; la droite est un cuilleron de rat greffé
PF = {}; SEM = {}
for s, x in ((-1, -1.85), (1, .72)):
    top = V3((x, -.25, H-1.15 if s < 0 else H-1.05)); Q = pivot('bequille_'+('droite' if s > 0 else 'gauche'), top, C); PF[s] = (Q, top)
    with pris(C):
        baton('Axe_bequille', (x-.3, top.y, top.z), (x+.3, top.y, top.z), .11, 'acier', 6)
        if s < 0: ruban('Chape_bequille', [(x, .15, ZW-RB+.05), (x, top.y, top.z)], .46, .16, 'laiton_mat')
        else: baton('Chape_bequille', (-.33, .1, H-.65), (x+.05, top.y, top.z), .11, 'laiton_mat', 5)
    with pris(Q):
        ruban('Bequille', [top, (x, -1.0, 1.75), (x, -1.45, .16)], [.34, .28, .22], .17, 'fer_noir')
        baton('Gaine_bequille', (x, -.85, 2.0), (x, -1.14, 1.23), .19, 'laiton', 7)
        tete_vis((x+.3*s, top.y, top.z), (s, 0, 0), .11)
    SEM[s] = pivot('semelle_'+('droite' if s > 0 else 'gauche'), (x, -1.45, .18), Q)
    with pris(SEM[s]):
        tete_vis((x+.2*s, -1.45, .2), (s, 0, 0), .1)
        if s < 0: tour('Semelle', [(0, 0), (.4, 0), (.46, .08), (.24, .22), (.12, .24)], repere((x, -1.47, 0), UZ), 'bronze', 8)
        else:
            tour('Semelle_greffee', [(0, 0), (.3, 0), (.55, .1), (.52, .16), (.18, .12), (.1, .2)], repere((x, -1.5, 0), UZ), 'laiton', 8)
            ruban('Ligature', [(x-.22, -1.33, .5), (x+.22, -1.35, .5)], .17, .34, 'cuivre', haut=UZ)

# ---------------- ancres
ancre('accroche', (0, -3.6, H), (0, -1, 0), parent=C, sorte='rat')
ancre('interaction', (0, -5.6, H), (0, -1, 0), parent=C, action='ecarter')
ancre('regard', tuple(EO+EN*.3), tuple(EN), parent=PO)

# ---------------- cinématique
def lerp(t, *k):
    """courbe par points (t, valeur), adoucie"""
    if t <= k[0][0]: return k[0][1]
    for (a, va), (b, vb) in zip(k, k[1:]):
        if t <= b: u = (t-a)/(b-a); u = u*u*(3-2*u); return va+(vb-va)*u
    return k[-1][1]
def jauge(w=0., g=0.):
    """w : remontage de 0 à 1 (aiguille) ; g : levée de la gâchette en degrés"""
    tourner(PT, x=-235*w); tourner(PG, x=g)
def machoires(o):
    """o : demi-ouverture en degrés (0 = closes)"""
    for s in (1, -1): tourner(PJ[s], x=-s*(o-A0))
def train_(w=0.):
    """w : tours de la roue 36 ; le pignon et le carré en font trois fois plus"""
    tourner(PW, x=360*w); tourner(PP, x=-3*360*w); tourner(PC, y=3*360*w)
L1 = math.hypot(KY-HY, KZ-HZ); L2 = math.hypot(FY-KY, FZ-KZ); ang = lambda v: math.atan2(v[2], v[1])
def pattes(dy=0., dz=0., rx=0., pieds=None):
    """pose le corps (translation, tangage autour des béquilles) et ramène les talons sur leurs cibles (y, z) monde"""
    placer(C, dy=dy, dz=dz, rx=rx); O = V3((0, -1.3, 0)); Ri = Matrix.Rotation(rad(-rx), 4, 'X')
    for s, (x, P, K, F_) in LEGS.items():
        fy, fz = pieds or (FY, FZ); T = Ri@(V3((x, fy, fz))-V3((0, dy, dz))-O)+O
        a = V3((x, HY, HZ)); k0 = V3((x, KY, KZ)); f0 = V3((x, FY, FZ)); k = cinematique2(a, T, L1, L2, (0, 1, .55)); d = (T-a); f = k+(T-k).normalized()*L2
        a1 = ang(k-a)-ang(k0-a); a2 = ang(f-k)-ang(f0-k0); tourner(P, x=math.degrees(a1)); tourner(K, x=math.degrees(a2-a1)); tourner(F_, x=-math.degrees(a2)-rx)
def bequilles(a=0.):
    for s in (1, -1): tourner(PF[s][0], x=a); tourner(SEM[s], x=-a)

def appuis(dz, rx):
    """béquilles au sol : chacune pivote pour que sa semelle reste à z = 0 quand le corps plonge"""
    Mc = Matrix.Translation((0, -1.3, dz))@Matrix.Rotation(rad(rx), 4, 'X')@Matrix.Translation((0, 1.3, 0))
    for s, (Q, top) in PF.items():
        v = V3((0, (-1.47 if s < 0 else -1.5)-top.y, -top.z)); h = (Mc@top).z
        phi = -math.pi/2-math.acos(min(h/v.length, 1.)); q = math.degrees(phi-math.atan2(v.z, v.y))-rx; tourner(Q, x=q); tourner(SEM[s], x=-q-rx)
def repos(t):
    # affût : immobile, mâchoires ouvertes ; la lame gauche tremble par à-coups, l'œil guette
    tr = max(0, math.sin(2*math.pi*t*2+.4))**3 if t < .5 else 0.
    pattes(dz=.04*onde(t)); machoires(A0+1.2*onde(t, 1, .2)+2.5*lerp(t, (.6, 0), (.66, 1), (.8, 1), (.86, 0))); train_()
    x, P, K, F_ = LEGS[-1]; v = 3.2*tr*math.sin(2*math.pi*t*30); tourner(K, x=math.degrees(0)+v+_k(K)); tourner(F_, x=_k(F_)-v)
    tourner(PO, z=lerp(t, (0, 0), (.2, 0), (.28, 20), (.52, 20), (.58, -16), (.8, -16), (.9, 0), (1, 0)))
    tourner(PV, x=lerp(t, (0, 16), (.3, 16), (.36, -6), (.5, -6), (.56, 16), (.9, 16), (.92, 50), (.95, 16), (1, 16)))
    appuis(.04*onde(t), 0); placer(PS); jauge(.04*onde(t, 3))
def _k(p):
    """angle x courant d'un pivot, en degrés"""
    M_ = Matrix([list(r) for r in p['repos']]).inverted()@p.matrix_local; return math.degrees(math.atan2(M_[2][1], M_[1][1]))

def marche(t):
    # bond de 40 cm : ramassée, détente, vol, réception sur les béquilles
    # le jeu avance de 40 cm par cycle en continu ; D est l'avance vraie, dy rattrape l'écart
    D = 40*min(max((t-.24)/.48, 0), 1); dy = 40*t-D
    vol = max(0, math.sin(math.pi*min(max((t-.3)/.42, 0), 1)))
    dz = lerp(t, (0, 0), (.2, -.75), (.3, .9), (.66, .5), (.76, -.6), (.9, .1), (1, 0))+6.5*vol
    rx = lerp(t, (0, 0), (.2, 6), (.3, -16), (.5, -4), (.66, 12), (.76, 3), (.9, 0), (1, 0))
    if t <= .24 or t >= .74: pieds = (FY+dy, FZ)                       # talons plantés au sol
    elif t <= .3: pieds = (FY+40*t, FZ)                                # poussée : les lames se déplient
    else:                                                              # vol : les lames traînent puis reviennent sous elle
        rel = lerp(t, (.3, 5.), (.42, 2.4), (.62, .4), (.74, 0))
        pieds = (FY+dy+rel, lerp(t, (.3, FZ), (.42, FZ+dz+1.0), (.62, FZ+dz+1.2), (.74, FZ)))
    pattes(dy=dy, dz=dz, rx=rx, pieds=pieds); train_()
    machoires(lerp(t, (0, A0), (.2, 6), (.36, 10), (.66, A0+7), (.8, 9), (1, A0))); 
    if t <= .24 or t >= .74: appuis(dz, rx)
    else: bequilles(lerp(t, (.24, 0), (.3, 4), (.45, 28), (.62, -10), (.74, 0)))
    jauge(0, lerp(t, (0, 0), (.1, 0), (.2, 22), (.9, 22), (1, 0))); tourner(PO); tourner(PV, x=lerp(t, (0, 0), (.2, 28), (.66, 28), (.9, 0), (1, 0))); placer(PS)
def travail(t):
    # 10 s : coup de reins, morsure, poussoir enfoncé du menton, 8 s de succion, lâcher
    dy = lerp(t, (0, 0), (.03, .35), (.07, -1.25), (.1, -.9), (.9, -.9), (.95, .2), (1, 0))
    suc = min(max((t-.11)/.8, 0), 1); w = 2*(1-(1-suc)**1.7)
    pulse = math.sin(2*math.pi*suc*16)*(.11 <= t <= .91)*(1-suc)
    dz = lerp(t, (0, 0), (.06, .15), (.12, -.3), (.88, -.15), (1, 0)); rx = lerp(t, (0, 0), (.07, -5), (.12, 3), (.9, 2), (1, 0))+.7*pulse
    pattes(dy=dy+.07*pulse, dz=dz, rx=rx)
    machoires(lerp(t, (0, A0), (.04, A0+6), (.075, 9.5), (.9, 9.5), (.95, A0+4), (1, A0)))
    placer(PS, dy=lerp(t, (0, 0), (.07, 0), (.1, .42), (.89, .42), (.93, 0), (1, 0)))
    train_(w); appuis(dz, rx); jauge(min(w/2, 1)*lerp(t, (.93, 1), (1, 0)), lerp(t, (0, 0), (.035, 24), (.93, 24), (.97, 0)))
    tourner(PO, z=lerp(t, (0, 0), (.3, 0), (.36, 30), (.52, 30), (.6, -28), (.74, -28), (.82, 0), (1, 0)))
    tourner(PV, x=lerp(t, (0, 0), (.08, 30), (.2, 14), (.88, 14), (.96, 0), (1, 0)))
def froid(t):
    # mâchoires closes, à plat : lames repliées, béquilles couchées, volet tombé
    r = .03*onde(t)
    pattes(dz=-1.78+r, pieds=(FY+1.0, FZ)); machoires(0); train_(); bequilles(-52.5)
    jauge(0, 24); tourner(PO, z=-8); tourner(PV, x=54+2*onde(t, 1, .1)); placer(PS)
cycle('repos', 4., repos); cycle('marche', 1.3, marche, avance=.4); cycle('travail', 10., travail); cycle('froid', 6., froid)

exporter(dict(titre='Pince-nez', resume="Chasseuse de rats : elle mord le nez d'un rat arrêté et remonte son barillet sur la lame d'autrui, 8 tours pour 25 volés.", espece='BES-MEN-CHAIN-02', metier='voler le remontage', fiche='docs/bestiaire/menuaille/chaine-alimentaire.md'), taille=(0, 12, 0))
