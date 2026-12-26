"""Atelier, organes mécaniques. Chaque fonction pose un organe complet et vraisemblable, jamais un ornement."""
from base import *
import base

# ---------------- visserie (K-M05, K-M06)
def vis(p, n, r=.3, mat='acier', tete='carree', rondelle=True):
    """vis à tête carrée ou fendue, avec rondelle. r = demi-largeur de tête, en cm"""
    F = repere(p, n, (p[0]*7+p[2]*13) % 3.1)
    if rondelle: tour('Rondelle', [(r*1.55, -r*.12), (r*1.55, r*.24), (r*1.4, r*.3), (0, r*.3)], F, 'fer_noir', 8 if R['mode'] == 'jeu' else 20)
    b = r*.2 if rondelle else -r*.25
    if tete == 'carree': tour('Vis', [(r*1.25, b), (r*1.25, r*1.0), (r*.95, r*1.25), (0, r*1.25)], F, mat, 4)
    else:
        tour('Vis', [(r*1.15, b), (r*1.1, r*.6), (r*.7, r*.92), (0, r*.97)], F, mat, 8 if R['mode'] == 'jeu' else 20)
        maillage('Fente', [(-r*1.0,-r*.13,r*.5), (r*1.0,-r*.13,r*.5), (r*.62,-r*.13,r*1.0), (-r*.62,-r*.13,r*1.0), (-r*1.0,r*.13,r*.5), (r*1.0,r*.13,r*.5), (r*.62,r*.13,r*1.0), (-r*.62,r*.13,r*1.0)], [(3,2,6,7),(0,3,7,4),(2,1,5,6)], 'trou').matrix_world = F
def couronne_vis(Mx, R0, n, r, z=0., mat='acier', tete='carree', a0=0.):
    """n vis en cercle de rayon R0 sur une bride de repère Mx"""
    nn = Mx.to_3x3()@UZ
    for i in range(n): a = a0+i*2*np.pi/n; vis(Mx@V3((R0*math.cos(a), R0*math.sin(a), z)), nn, r, mat, tete)
def graisseur(p, n, r=.45):
    tour('Graisseur', arrondir([(r*.45,-.2-r*.3), (r*.45,r*.5), (r*.9,r*.6), (r*.9,r*1.2), (r*1.05,r*1.3), (r*1.05,r*2.4), (r*.7,r*2.75), (0,r*2.8)], r*.14), repere(p, n), 'laiton', 10 if R['mode'] == 'jeu' else 28)

# ---------------- engrenages (K-M01 à K-M04). module en cm : 0,03 0,05 0,1 0,2 0,4 0,8 2
def _developpante(m, z, pa=14.5, trou=0., bras=0, moyeu=0., jante=0., k=None):
    k = k or (5 if R['mode'] == 'film' else 3 if m >= .1 else 2); rp = m*z/2; rb = rp*math.cos(math.radians(pa)); ra = rp+m; rr = rp-1.16*m; inv = lambda r: math.sqrt(max((r/rb)**2-1, 0))-math.atan(math.sqrt(max((r/rb)**2-1, 0))); demi = math.pi/(2*z)*.97+inv(rp); p = []; rs = np.linspace(max(rb, rr), ra, k)
    for i in range(z):
        c = 2*math.pi*i/z; g = math.pi/z; p += [(rr, c-g*.98)]+([(rr, c-demi)] if rb > rr and R['mode'] == 'film' else [])+[(r, c-demi+inv(r)) for r in rs]+[(r, c+demi-inv(r)) for r in rs[::-1]]+([(rr, c+demi)] if rb > rr and R['mode'] == 'film' else [])
    L = [[(r*math.cos(a), r*math.sin(a)) for r, a in p]]
    if trou: L.append(cercle(0, 0, trou))
    if bras:
        ro = jante or rr-2.2*m; ri = moyeu or max(trou*2.4, rp*.2); w = .07*rp+.25*m; n1, n2 = (14, 6) if R['mode'] == 'film' else (6, 3)
        for i in range(bras):
            a0 = 2*np.pi*i/bras; a1 = a0+2*np.pi/bras; L.append([(ro*math.cos(a), ro*math.sin(a)) for a in np.linspace(a0+w/ro, a1-w/ro, n1)]+[(ri*math.cos(a), ri*math.sin(a)) for a in np.linspace(a1-min(w/ri, .9*np.pi/bras), a0+min(w/ri, .9*np.pi/bras), n2)])
    return L
def roue(nom, m, z, ep, Mx, mat, tours=0., parent=None, **k):
    """roue dentée à développante. m : module en cm, z : dents (12 au moins), tours : vitesse en tours/s (signe = sens autour de Z).
    k : trou, bras (nombre), moyeu, jante. Inscrite au registre : le contrôle vérifie module, entraxe et sens avec ses voisines"""
    o = plaque(nom, _developpante(m, z, **k), ep, Mx, mat, min(.02, m*.18, ep*.2)); import anim
    r = anim.rotor(o, tours, parent=parent) if tours or parent else o; ENGRENAGES.append(dict(o=o, m=m, z=z, ep=ep, tours=tours, M=Mx.copy())); return r
def engrener(Mx, m, z1, z2, angle, phase=0.):
    """repère d'une roue de z2 dents en prise avec celle de repère Mx (z1 dents, calée à phase), centre placé à l'angle donné. Rend (repère, phase)"""
    a = m*(z1+z2)/2; ph = angle+math.pi+math.pi/z2+(angle-phase)*z1/z2; return Mx@Matrix.Translation((a*math.cos(angle), a*math.sin(angle), 0)), ph
def train(nom, Mx, etages, tours, mats=('laiton','laiton_mat','cuivre'), ep=None, pas_z=None):
    """train d'engrenages complet, cinématique exacte. etages : [(m, z_menante, z_menee, angle)...] ; chaque menée partage l'axe de la menante suivante.
    Rend la liste des repères d'axes et la vitesse de sortie"""
    axes = [Mx]; w = tours; ph = 0.; dz = 0.
    for k, (m, z1, z2, an) in enumerate(etages):
        e = ep or max(.12, m*6); dz_ = pas_z or e*1.35; A = axes[-1]@Matrix.Translation((0,0,dz)); roue(f'{nom}_{k}_menante_{z1}', m, z1, e*1.25, A@Matrix.Rotation(ph, 4, 'Z'), 'acier' if z1 < 24 else mats[k % len(mats)], w, trou=m*z1*.12 if z1 >= 24 else m*z1*.16, bras=5 if z1 > 30 else 0); B, p2 = engrener(A, m, z1, z2, an, ph); w = -w*z1/z2; roue(f'{nom}_{k}_menee_{z2}', m, z2, e, B@Matrix.Rotation(p2, 4, 'Z'), mats[(k+1) % len(mats)], w, trou=m*z2*.06 if z2 > 24 else m*z2*.16, bras=5 if z2 > 30 else 0); ph = p2; axes.append(B@Matrix.Translation((0,0,-dz))); dz += dz_
    for A in axes: r = etages[0][0]*3.2; barre('Arbre', A@V3((0,0,-r*1.5)), A@V3((0,0,dz+r)), max(.05, etages[0][0]*1.6), 'acier_poli')
    return axes, w
def cremaillere(nom, m, n, h, ep, Mx, mat='acier'):
    """crémaillère de n dents le long de X local, dents vers +Y"""
    p = [(-math.pi*m*n/2, -h), ]; 
    for i in range(n): x = math.pi*m*(i-n/2); p += [(x+m*.35, -1.16*m), (x+m*1.05, m), (x+m*2.05, m), (x+m*2.75, -1.16*m)]
    p += [(math.pi*m*n/2, -h)]; return plaque(nom, [p[::-1]], ep, Mx, mat, m*.15)
def pignon_chaine(p, axe, z, pas=1.27, ep=.6, mat='acier', tours=0.):
    r = pas/2/math.sin(math.pi/z); L = [((r+rr)*math.cos(2*np.pi*(i+da)/z), (r+rr)*math.sin(2*np.pi*(i+da)/z)) for i in range(z) for da, rr in ((-.5,-.25*pas), (-.28,-.14*pas), (-.13,.3*pas), (.13,.3*pas), (.28,-.14*pas))]
    o = plaque('Pignon_chaine', [L]+([cercle(r*.58*math.cos(a), r*.58*math.sin(a), r*.19) for a in np.arange(5)*1.2566] if r > 2 else [cercle(0, 0, r*.3)]), ep, repere(p, axe), mat, .04); import anim; return (anim.rotor(o, tours) if tours else o), r
def chaine(pts, pas=1.27, w=.75, ferme=True, mat='acier'):
    """chaîne à rouleaux, plaques alternées, le long d'un tracé"""
    P = lissage(list(pts)+([pts[0]] if ferme else []), 900); d = np.r_[0, np.cumsum([(b-a).length for a, b in zip(P, P[1:])])]; n = int(d[-1]/pas); n -= n % 2; q = [V3([np.interp(t, d, [p[k] for p in P]) for k in range(3)]) for t in np.linspace(0, d[-1], n+1)]; ax = (P[len(P)//3]-P[0]).cross(P[2*len(P)//3]-P[0]); ax = ax.normalized() if ax.length > 1e-3 else (P[-1]-P[0]).orthogonal().normalized(); VV = []; FF = []; c = capsule(pas, pas*.35, pas*.35) if R['mode'] == 'film' else [(-pas*.3,-pas*.2), (0,-pas*.34), (pas,-pas*.34), (pas*1.3,-pas*.2), (pas*1.3,pas*.2), (pas,pas*.34), (0,pas*.34), (-pas*.3,pas*.2)]; k = len(c); nb = 0
    for i in range(n):
        a, b = q[i], q[i+1]; o = w/2 if i % 2 else w/2-.13
        for s in (1,-1):
            Mx = np.array(base3(a+ax*o*s, b-a, ax)); v = np.array([(x, y, z) for z in (-.06,.06) for x, y in c]); VV.append(v@Mx[:3,:3].T+Mx[:3,3]); FF += [[nb+j for j in range(k-1,-1,-1)], [nb+k+j for j in range(k)]]+[[nb+j, nb+(j+1) % k, nb+k+(j+1) % k, nb+k+j] for j in range(k)]; nb += 2*k
    o = maillage('Chaine', np.concatenate(VV), FF, mat); V2 = []; F2 = []; m = 6 if R['mode'] == 'jeu' else 14; an = np.linspace(0, 2*np.pi, m, endpoint=False); B = np.array([(pas*.24*math.cos(t), pas*.24*math.sin(t), z) for z in (-w/2-.1, w/2+.1) for t in an]); Fb = np.array([[j, (j+1) % m, m+(j+1) % m, m+j] for j in range(m)])
    for i in range(n): Q = np.array(ax.to_track_quat('Z', 'Y').to_matrix()); V2.append(B@Q.T+np.array(q[i])); F2.append(Fb+i*2*m)
    maillage('Rouleaux', np.concatenate(V2), np.concatenate(F2), 'acier_poli'); return o

# ---------------- articulations et transmissions
def tourillon(p, axe, r, L, mat, n=8, gr=True, vr=None):
    """articulation complète : moyeu, joues, axe, vis de chapeau, graisseur. r rayon, L largeur totale"""
    p = V3(p); ax = V3(axe).normalized(); h = L/2; b = min(.3, r*.12)
    tour('Moyeu', arrondir([(0,-h), (r*.62,-h), (r*.7,-h+b), (r*.98,-h+b*1.2), (r*.98,-h*.45), (r*.86,-h*.4), (r*.86,h*.4), (r*.98,h*.45), (r*.98,h-b*1.2), (r*.7,h-b), (r*.62,h), (0,h)], b*.35), repere(p, ax), mat)
    for s in (1,-1): F = repere(p+ax*s*h, ax*s); tour('Axe', arrondir([(r*.34,-.1), (r*.34,r*.1), (r*.26,r*.14), (0,r*.14)], .05), F, 'acier'); couronne_vis(F, r*.5, n if R['mode'] == 'film' or r > 3 else min(n, 5), vr or max(.12, r*.085), -.02)
    if gr: d = UZ if abs(ax.z) < .8 else -UY; graisseur(p+d*r*.84, d, max(.25, r*.11))
def longeron(p, q, axe, r0, r1, ep, dec, mat, trous=3):
    """joue ajourée entre deux articulations p et q, décalée de dec le long de l'axe"""
    p, q = V3(p), V3(q); L = (q-p).length; Mx = base3(p+V3(axe).normalized()*dec, q-p, axe); lp = [capsule(L, r0, r1), cercle(0, 0, r0*.42), cercle(L, 0, r1*.42)]; a, b = r0*1.35, L-r1*1.35; s = (b-a)/max(trous, 1)
    for i in range(trous):
        x0 = a+s*i+s*.14; x1 = a+s*(i+1)-s*.14; ra = lambda x: (r0+(r1-r0)*x/L)*.52; g = i % 2
        lp.append([(x0, -ra(x0)*(1 if g else .35)), (x1, -ra(x1)*(.35 if g else 1)), (x1, ra(x1)*(1 if g else .35)*.9), (x0, ra(x0)*(.35 if g else 1)*.9)])
    return plaque('Longeron', lp, ep, Mx, mat, min(.09, ep*.2))
def verin(p, q, D=4.4, tige=1.8, sortie=.45, mat='fer_noir', prises=True, pivots=None):
    """vérin double effet à huile entre p (fond) et q (chape de tige). sortie : part de tige visible.
    pivots=(A, B) : le corps suit le pivot A, la tige suit B, et chacun vise l'autre (animation correcte). Rend les 2 prises d'huile"""
    p, q = V3(p), V3(q); d = (q-p).normalized(); L = (q-p).length; r = D/2; b0 = r*.9; b1 = b0+(L-b0-r*1.1)*(1-sortie); F = repere(p, d); av = set(bpy.data.objects)
    tour('Fut', arrondir([(0,b0-r*.2), (r*.8,b0-r*.2), (r*1.16,b0), (r*1.16,b0+r*.5), (r,b0+r*.6), (r,b1-r*.7), (r*1.2,b1-r*.6), (r*1.2,b1-r*.05), (r*.8,b1), (r*.8,b1+r*.3), (0,b1+r*.34)], .07), F, mat)
    tour('Presse_etoupe', [(r*.92,b1+r*.2), (r*.92,b1+r*.55), (tige*.7,b1+r*.72), (tige*.4,b1+r*.72)], F, 'laiton', 6); ax = d.orthogonal().normalized(); ch = lambda c: tour('Chape', arrondir([(0,-r*.55), (r*.72,-r*.55), (r*.8,-r*.45), (r*.8,r*.45), (r*.72,r*.55), (0,r*.55)], .06), repere(c, ax), 'acier'); ch(p); out = []
    if prises:
        s = (-UY-d*(-UY).dot(d)).normalized()
        for t in (b0+r*.3, b1-r*.33): e = p+d*t+s*r*1.0; tour('Raccord', [(.5,-.2), (.5,.35), (.75,.4), (.75,1.), (.45,1.05), (.45,1.5), (0,1.5)], repere(e, s), 'laiton', 6); out.append(e+s*1.4)
    corps = set(bpy.data.objects)-av; av = set(bpy.data.objects); barre('Tige', p+d*(b0+(b1-b0)*.3), q-d*r*.4, tige/2, 'acier_poli', .02); ch(q); tg = set(bpy.data.objects)-av
    if pivots: import anim; anim.viser(corps, pivots[0], p, pivots[1], q); anim.viser(tg, pivots[1], q, pivots[0], p)
    return out
def bielle(p, q, axe, r0, r1, ep, mat='acier', pivots=None):
    """bielle à deux têtes baguées de bronze"""
    av = set(bpy.data.objects); p, q = V3(p), V3(q); L = (q-p).length; w = min(r0, r1)*.5; Mx = base3(p, q-p, axe); plaque('Bielle', [capsule(L, w, w*.85)], ep*.6, Mx, mat, ep*.12)
    for c, r in ((p, r0), (q, r1)): tour('Tete_bielle', arrondir([(0,-ep/2), (r,-ep/2), (r*1.08,-ep*.35), (r*1.08,ep*.35), (r,ep/2), (0,ep/2)], .06), repere(c, axe), mat); tour('Bague', [(r*.62,-ep*.56), (r*.62,ep*.56)], repere(c, axe), 'bronze'); tour('Tourillon', [(r*.42,-ep*.7), (r*.42,ep*.7), (0,ep*.7)], repere(c, axe), 'acier_poli')
    if pivots: import anim; anim.viser(set(bpy.data.objects)-av, pivots[0], p, pivots[1], q)
def ressort(p, q, rayon, r, n, mat='acier'):
    p, q = V3(p), V3(q); F = repere(p, q-p); L = (q-p).length; k = int(n*(9 if R['mode'] == 'jeu' else 16)); return tuyau('Ressort', [F@V3((rayon*math.cos(t), rayon*math.sin(t), L*t/(2*np.pi*n))) for t in np.linspace(0, 2*np.pi*n, k)], r, mat, lisse=False, n=5 if R['mode'] == 'jeu' else None)

# ---------------- conduites
def collier(p, d, r, mat='laiton'):
    tour('Collier', [(r*1.5,-.1), (r*1.55,0), (r*1.55,r*1.8), (r*1.25,r*2.1), (r*.9,r*2.1)], repere(p, d), mat, 6)
def flexible(pts, r=.38, mat='fer_noir', colliers=True, pas=None):
    """gaine annelée souple, colliers aux deux bouts"""
    L = sum((V3(b)-V3(a)).length for a, b in zip(pts, pts[1:])); pas = pas or r*(1.6 if R['mode'] == 'jeu' else .8); k = max(6, int(min(L/pas, 90)))
    P = lissage(pts, k*2+1); o = tuyau('Flexible', P, r, mat, lisse=False, rayons=[1.18 if i % 2 else .92 for i in range(len(P))], n=8 if R['mode'] == 'jeu' else 20)
    if colliers: collier(P[0], P[2]-P[0], r); collier(P[-1], P[-3]-P[-1], r)
    return o
def conduite(pts, r=.45, mat='cuivre', ecrous=True, coude=None):
    """conduite rigide. coude=rayon : tracé de plombier, segments droits. Sinon courbe souple"""
    P = coudes(pts, coude) if coude else [V3(p) for p in pts]; o = tuyau('Conduite', P, r, mat, lisse=not coude)
    if ecrous:
        for a, b in ((P[0], P[1]), (P[-1], P[-2])): tour('Ecrou', [(r*1.7,-.05), (r*1.7,r*1.5), (r*1.25,r*1.7), (r*1.25,r*2.4), (r*.9,r*2.4)], repere(a, b-a), 'laiton', 6)
    return o
def bride(p, d, r, mat='fonte', n=8):
    """paire de brides boulonnées sur une conduite de rayon r"""
    F = repere(p, d); e = r*.14; tour('Bride', arrondir([(r*.98,-e), (r*1.5,-e), (r*1.5,-e*.08), (r*1.42,0), (r*1.5,e*.08), (r*1.5,e), (r*.98,e)], e*.2), F, mat); couronne_vis(F, r*1.27, n, r*.07, e*.95); couronne_vis(repere(p, -V3(d)), r*1.27, n, r*.07, e*.95)
def volant(p, n, r, mat='peinture_rouge', bras=5, tige=None, pivot=None):
    """volant de vanne manœuvrable. Rend l'objet jante"""
    F = repere(p, n); k = seg(r); t = np.linspace(0, 2*np.pi, k+1); o = tuyau('Volant', [F@V3((r*math.cos(a), r*math.sin(a), 0)) for a in t], r*.085, mat, lisse=False, n=6 if R['mode'] == 'jeu' else None, bouts=False); tour('Moyeu_volant', arrondir([(r*.2,-r*.12), (r*.2,r*.12), (0,r*.12)], r*.03), F, mat)
    for i in range(bras): a = 2*np.pi*i/bras; barre('Bras_volant', F@V3((r*.15*math.cos(a), r*.15*math.sin(a), 0)), F@V3((r*math.cos(a), r*math.sin(a), 0)), r*.05, mat, n=6)
    if tige: barre('Tige_vanne', F@V3((0,0,-tige)), F@V3((0,0,r*.2)), r*.09, 'acier_poli')
    vis(F@V3((0,0,r*.12)), n, r*.07); return o
def robinet(p, d, n, r, mat='laiton'):
    """vanne à soupape sur une conduite : p centre, d direction de la conduite, n direction du volant, r rayon de la conduite"""
    F = repere(p, d); tour('Corps_vanne', arrondir([(r*1.5,-r*2.2), (r*1.5,-r*1.8), (r*1.15,-r*1.7), (r*1.6,-r*.6), (r*1.6,r*.6), (r*1.15,r*1.7), (r*1.5,r*1.8), (r*1.5,r*2.2), (r*.9,r*2.2)], r*.1), F, mat); G = repere(p, n); tour('Chapeau_vanne', arrondir([(r*1.1,r*.5), (r*1.1,r*2.), (r*1.45,r*2.05), (r*1.45,r*2.4), (r*.7,r*2.5), (r*.5,r*3.4), (0,r*3.4)], r*.08), G, mat); couronne_vis(G, r*1.22, 6, r*.09, r*2.38); return volant(V3(p)+V3(n).normalized()*r*4.6, n, r*2., tige=r*1.6)
def cadran(Mx, r, maxi, rouge, valeur, divisions=40, animer=None):
    """manomètre ou compteur gradué. animer=(amplitude, tours/s) fait vibrer l'aiguille"""
    tour('Boitier', arrondir([(r*1.05,0), (r*1.05,r*.42), (r*1.13,r*.46), (r*1.13,r*.6), (r*1.02,r*.66), (r*.94,r*.62), (r*.92,r*.42)], r*.03), Mx, 'laiton'); z = r*.42; tour('Email', [(r*.95,z), (0,z)], Mx, 'email_blanc'); tour('Verre', [(r*.94*math.sin(t), r*.55+r*.1*math.cos(t)) for t in np.linspace(1.57, 0, 5 if R['mode'] == 'jeu' else 14)], Mx, 'verre'); up = Mx.to_3x3().inverted()@UZ; au = math.atan2(up.y, up.x) if abs(up.x)+abs(up.y) > .1 else math.pi/2; an = lambda v: au+math.radians(135-270*v/maxi); N = []; W = []; g = r*.004+.004
    for k in range(divisions+1):
        a = an(maxi*k/divisions); b = k % 5 == 0; r0, r1, w = r*(.66 if b else .76), r*.86, r*(.018 if b else .009); c, s = math.cos(a), math.sin(a); (W if maxi*k/divisions > rouge+1e-6 else N).append([(r0*c-w*s, r0*s+w*c, z+g), (r0*c+w*s, r0*s-w*c, z+g), (r1*c+w*s, r1*s-w*c, z+g), (r1*c-w*s, r1*s+w*c, z+g)])
    for L, m in ((N, 'encre'), (W, 'encre_rouge')):
        if L: maillage('Graduation', np.array(L).reshape(-1, 3), np.arange(len(L)*4).reshape(-1, 4), m).matrix_world = Mx
    a = an(valeur); A = Mx@Matrix.Rotation(a, 4, 'Z')@Matrix.Translation((0,0,z+g*4)); o = maillage('Aiguille', [(-.25*r,-.04*r,0), (.76*r,0,0), (-.25*r,.04*r,0)], [(0,1,2)], 'encre'); o.matrix_world = A
    if animer: import anim; anim.oscillant(o, animer[0], animer[1])
    tour('Pivot', [(r*.1,z), (r*.1,z+r*.05), (0,z+r*.07)], Mx, 'laiton', 10)
def cheminee(p, h, r, mat='tole', brides=3, pavillon=True):
    """tuyère verticale avec brides et pavillon ouvert, conduit noir visible du dessus"""
    F = repere(p, UZ); tour('Cheminee', arrondir([(r,0), (r,h-r*2)]+([(r*1.35,h-r*.9), (r*1.35,h-r*.1), (r*1.2,h)] if pavillon else [(r,h)])+[(r*.84,h-r*.2), (r*.84,h-r*3)], r*.08), F, mat); tour('Conduit', [(r*.92,h-r*3), (0,h-r*3)], F, 'trou')
    for z in np.linspace(h*.12, h-r*3, brides) if brides else (): tour('Bride_ch', arrondir([(r,z-r*.16), (r*1.28,z-r*.16), (r*1.28,z+r*.16), (r,z+r*.16)], r*.04), F, 'laiton_mat'); couronne_vis(repere(V3(p)+UZ*(z+r*.16), UZ), r*1.14, 6, r*.06)

# ---------------- habillage
def plaque_id(p, n, lignes, w, h, mat='laiton_mat', haut=UZ):
    """petite plaque gravée vissée. lignes : [(texte, hauteur de lettre)...]"""
    F = base3(p, V3(haut).cross(V3(n)), n); plaque('Plaque_id', [rectangle(w, h, min(w, h)*.08)], .14, F, mat, .03); k = len(lignes)
    for i, (t, s) in enumerate(lignes): texte(t, F@Matrix.Translation((0, h*(.5-(i+.5)/k)*.82, .075)), s)
    for sx in (-1,1): vis(F@V3((sx*(w/2-.32), 0, .07)), n, .11, tete='fendue', rondelle=False)
def lampe_ampoule(p, d, r=2.2, cage=True, culot='laiton', puissance=60., couleur=(1.,.62,.26), portee=9.):
    """ampoule à filament sous verre, cage de protection, source de lumière du jeu incluse. d : direction du culot vers l'ampoule"""
    F = repere(p, d); tour('Culot', arrondir([(0,-r*.2), (r*.8,-r*.2), (r*.8,r*.5), (r*.62,r*.6), (r*.62,r*.9)], r*.06), F, culot); tour('Filament', [(r*.05,r*1.1), (r*.32,r*1.5), (r*.32,r*2.), (r*.05,r*2.3)], F, 'lampe', 6); tour('Ampoule', [(r*.5,r*.9), (r*.86,r*1.5), (r*.86,r*2.1), (r*.5,r*2.65), (0,r*2.8)], F, 'verre_ambre')
    if cage:
        for a in np.arange(6)*np.pi/3: tuyau('Cage', [F@V3((r*q*math.cos(a), r*q*math.sin(a), r*z)) for q, z in ((.82,.4), (1.12,1.2), (1.12,2.2), (.7,2.95), (.1,3.15))], r*.045, 'fer_noir', n=4)
        for z in (1.2, 2.2): tour('Cercle_cage', [(r*1.09,r*(z-.05)), (r*1.16,r*(z-.05)), (r*1.16,r*(z+.05)), (r*1.09,r*(z+.05))], F, 'fer_noir')
    import anim; anim.lampe(F@V3((0,0,r*1.8)), puissance, couleur, portee)
def grille_barreaux(centre, w, h, n, r, Mx=None, mat='fer_noir', cadre=True):
    """grille verticale de n barreaux dans le plan XZ"""
    c = V3(centre); X = Mx or Matrix.Identity(4)
    for x in np.linspace(-w/2, w/2, n): barre('Barreau', X@(c+V3((x,0,-h/2))), X@(c+V3((x,0,h/2))), r, mat, n=6)
    if cadre:
        for z in (-h/2, h/2): boite('Traverse', c+V3((0,0,z)), (w+4*r, 3*r, 3*r), mat, r*.4, X)
