"""Atelier, machines d'architecture : les organes qui font d'un bâtiment une machine (docs/production/charte-des-batiments.md).
Repère de façade `Mx` comme dans archi.py : X le long du mur, Z en haut, -Y vers la rue ; sinon `p` est un point du monde et `lacet` tourne la machine (degrés).
Chaque mouvement est exact : une vitesse par arbre, une course par manivelle. Le jeu n'imbrique pas deux mouvements perpétuels, d'où les bielles à cadre, les têtes d'arc à chaîne et les câbles compensés.
`detail` : 0 loin, 1 courant, 2 à portée de main. `tours` et `coups` par seconde. Les machines rendent un dict de repères utiles (points du monde)."""
from base import *
import anim, meca, archi
from anim import ancre, lampe, vapeur, pivot, attacher
from archi import Lot, pan, dec, baie, baie_porte, mur, soubassement, bandeau, pilastre, corniche, fenetre, verriere, oeil_de_boeuf, bow_window, porte, colonne, console, contour, garde_corps, poutre_i, rapiecage, STYLES, _FA, _I, _alea_
R1 = Matrix.Rotation

# ---------------- aides
def anime(O, Mx, p, axe, genre, v, amp=0., phase=0., parent=None, nom='axe'):
    """attache les pièces O à un mouvement perpétuel : p et axe en cotes de Mx. genre : 'tourne' (v tours/s), 'glisse' (amp = demi-course en cm, v coups/s) ou 'bat' (amp = demi-angle en radians). Rend le pivot"""
    A = Mx.to_3x3()@V3(axe); e = pivot(nom, Mx@V3(p), parent, A); attacher(O, e); e['libre'] = [float(dict(tourne=1, glisse=2, bat=3)[genre]), float(v), float(amp), float(phase)]; return e
def _monde(p, lacet=0.): return Matrix.Translation(V3(p))@R1(math.radians(lacet), 4, 'Z')
def _jante(L, o, d, r, ep, h, mat, n=28): L.rev([(r-h, -ep/2), (r-ep*.08, -ep/2), (r, -ep/2+ep*.08), (r, ep/2-ep*.08), (r-ep*.08, ep/2), (r-h, ep/2), (r-h, -ep/2)], o, d, mat, n, False)
def _rayons(L, o, d, r0, r1, n, w, e, mat, a0=0.):
    A = repere(o, d)
    for i in range(n): t = a0+2*math.pi*i/n; u = V3((math.cos(t), math.sin(t), 0)); L.barreau(A@(u*r0), A@(u*r1), w, e, mat, A.to_3x3()@UZ, False)
def _palier(L, p, axe, r, pied, mat='fonte'):
    """palier à chapeau : coussinets de bronze, chapeau boulonné, godet graisseur, pied de hauteur donnée"""
    p = V3(p); A = base3(p, V3(axe).cross(UZ), axe) if abs(V3(axe).z) < .9 else repere(p, axe); w = r*1.5
    L.rev([(r*1.25, -w*1.15), (r*1.25, w*1.15)], p, axe, 'bronze', 10); L.boite(-r*2.1, r*2.1, -r*1.5, r*1.7, -w, w, mat, T=A)
    if pied > r*1.5: L.boite(-r*1.3, r*1.3, -pied, -r*1.4, -w*.8, w*.8, mat, T=A); L.boite(-r*3, r*3, -pied-1, -pied+r*.7, -w*1.2, w*1.2, mat, T=A)
    q = A@V3((0, r*1.6, 0)); u = A.to_3x3()@UY; L.rev([(r*.28, 0), (r*.28, r*.4), (r*.6, r*.5), (r*.6, r*1.3), (.1, r*1.5)], q, u, 'laiton', 7); [L.boulon(A@V3((s*r*1.65, r*1.7, 0)), u, r*.3, 'acier') for s in (-1, 1)]
def _roue_dentee(nom, Mx, p, axe, m, z, ep, mat, tours, phase=0., x=None, parent=None, bras=5):
    """roue dentée légère (20 triangles par dent) à la cote p de Mx, inscrite au registre du contrôle ; module m en cm parmi 0,4 0,8 2. Rend le pivot"""
    A = base3(p, x or V3(axe).orthogonal(), axe); L = Lot(nom, Mx); g = math.pi/z; rp = m*z/2; ra, rr = rp+m*.95, rp-1.16*m; plein = z < 26; ri = max(m*1.2, rp*.18) if plein else rr-2.3*m; V = []; F = []; B = A@R1(phase, 4, 'Z')
    for i in range(z):
        c = 2*g*i; V += [(r*math.cos(c+a*g), r*math.sin(c+a*g), k*ep/2) for k in (-1, 1) for r, a in ((ri, -.74), (rr, -.74), (ra, -.27), (ra, .27), (rr, .74))]
    for i in range(z):
        a = 10*i; b = 10*((i+1) % z); F += [(a+5, a+6, a+7, a+8, a+9, b+6, b+5), (b, b+1, a+4, a+3, a+2, a+1, a), (a, a+5, b+5, b)]+[(a+j, u, u+5, a+j+5) for j, u in ((1, a+2), (2, a+3), (3, a+4), (4, b+1))]
    L.add(mat, V, F, T=B); o = B.translation; d = B.to_3x3()@UZ
    if not plein: _rayons(L, o, d, rp*.1, ri+m*.4, bras, m*2.4, ep*.62, mat, phase)
    L.rev([(max(ri*1.02, m*2.2) if plein else max(m*2.6, rp*.17), -ep*.72), (max(ri*1.02, m*2.2) if plein else max(m*2.6, rp*.17), ep*.72)], o, d, mat, 10); L.rev([(m*1.1, -ep*.95), (m*1.1, ep*.95)], o, d, 'acier_poli', 8); O = L.fin(); e = anime(O, Mx, o, d, 'tourne', tours, parent=parent, nom=nom)
    archi_reg = dict(o=O[0], m=m, z=z, ep=ep, tours=tours, M=Mx@A); ENGRENAGES.append(archi_reg); return e
def _bride(L, p, d, r, mat='fonte', n=6):
    p, d = V3(p), V3(d).normalized(); L.rev([(r*1.55, -r*.22), (r*1.55, r*.22)], p, d, mat, 10); u = d.orthogonal().normalized(); w = d.cross(u); L.rivets([p+d*r*.2+(u*math.cos(t)+w*math.sin(t))*r*1.28 for t in np.arange(n)*2*math.pi/n], d, max(.9, r*.17), 'acier', r < 8)
def _volant(L, p, d, r, mat='peinture_rouge', tige=10.):
    """volant de manœuvre au bout de sa tige, p sur la conduite"""
    p, d = V3(p), V3(d).normalized(); q = p+d*tige; A = repere(q, d); L.cyl(p, q+d*1.5, max(.7, r*.1), 'laiton', 6); L.tube([A@V3((r*math.cos(t), r*math.sin(t), 0)) for t in np.arange(12)*math.pi/6], r*.11, mat, 5, True); _rayons(L, q, d, 0, r, 4, r*.16, r*.12, mat)
def _vanne(L, p, axe, n, r, vol=None):
    """vanne à corps de laiton sur une conduite de rayon r, volant vers n"""
    L.rev([(r*1.5, -r*2), (r*1.5, -r*1.5), (r*1.2, -r*1.4), (r*1.7, 0), (r*1.2, r*1.4), (r*1.5, r*1.5), (r*1.5, r*2)], p, axe, 'laiton', 10); L.rev([(r*1.1, r*.6), (r*1.1, r*2), (r*.6, r*2.2), (r*.5, r*3)], p, n, 'laiton', 8); _volant(L, V3(p)+V3(n).normalized()*r*2, n, vol or r*2.2, tige=r*2.2)
def _manometre(L, p, d, r=7.):
    p, d = V3(p), V3(d).normalized(); L.rev([(r, -r*.5), (r*1.1, -r*.4), (r*1.1, r*.12), (r*.92, r*.2)], p, d, 'laiton', 14); L.rev([(r*.93, 0), (r*.93, r*.1)], p, d, 'email_blanc', 14); A = repere(p, d); u = V3((.6, .8, 0)); L.barreau(A@(-u*r*.2+UZ*r*.14), A@(u*r*.75+UZ*r*.14), r*.09, r*.06, 'encre', d); L.rev([(r*.14, 0), (r*.14, r*.2)], p, d, 'laiton', 6)
def _cercles(L, o, d, r, zs, mat='fer_noir', n=20, h=3., e=1.4):
    for z in zs: L.rev([(r-.3, z-h), (r+e, z-h), (r+e, z+h), (r-.3, z+h)], o, d, mat, n, False)

# ---------------- 1. machines motrices
def loge(Mx, x, z, l, h, prof=260., y=30., mat='brique_vernissee', puissance=170., col=True):
    """chambre de machine derrière une baie : sol larmé, fond et côtés, plafond, deux lampes d'atelier. À placer derrière un vitrage posé avec fond=False. z = sol, y = face arrière du mur"""
    L = Lot('Loge', dec(Mx, x, 0, z)); a = l/2; L.boite(-a-3, a+3, y, y+prof+3, -3, 0, 'plaque_sol', '-z'); L.boite(-a, a, y-14, y+3, -3.4, -.4, 'fonte', '-z'); L.boite(-a, a, y+prof, y+prof+8, -2, h, mat, '+y-z'); [L.boite(min(s*a, s*(a+8)), max(s*a, s*(a+8)), y, y+prof+2, -2, h, mat, '-z') for s in (-1, 1)]; L.boite(-a-3, a+3, y, y+prof+2, h-1, h+6, 'fer_noir', '+z')
    L.boite(-a, a, y+prof-3, y+prof, 0, 110, 'peinture_verte', '+y-z'); L.boite(-a, a, y+prof-4, y+prof, 110, 114, 'laiton_mat', '+y')
    for s in (-1, 1): u = s*a*.5; L.cyl((u, y+prof*.45, h), (u, y+prof*.45, h-34), 1, 'fer_noir', 5); L.rev([(4, -34), (22, -46), (22, -48), (3, -36)], (u, y+prof*.45, h), UZ, 'peinture_verte', 12, False); archi._ampoule(L, (u, y+prof*.45, h-37), -UZ, 4); lampe(Mx@V3((x+u, y+prof*.4, z+h-58)), puissance, portee=max(8, l*.02), groupe='atelier')
    if col: L.col(-a, a, y+prof, y+prof+8, 0, h)
    L.fin()
def machine_a_volant(Mx, x, z, r=150., y=130., course=None, tours=.45, cote=1, axe_z=None, vapeur_=True, detail=1):
    """machine à vapeur horizontale vue de face : volant à jante de fonte, manivelle, bielle à cadre, glissières, cylindre et tiroir du côté cote (1 droite). x, z : aplomb de l'arbre au sol, y : plan du volant. Encombrement : 1,1 r d'un côté, 3 r de l'autre. Rend admission, echappement, axe, pivot"""
    c = course or r*.5; rm = c/2; zc = z+(axe_z if axe_z is not None else r*1.06); F = -UY; s = cote; n = (24, 32, 40)[detail]; o = V3((x, y, zc)); yb = y-26
    V = Lot('Volant_moteur', Mx); _jante(V, o, F, r, 22, r*.13, 'fonte', n); [_rayons(V, o+F*q, F, 8, r*.9, 6, r*.075, 5, 'peinture_rouge') for q in (0,)]; V.rev([(r*.16, -15), (r*.16, 15)], o, F, 'fonte', 14); _cercles(V, o, F, r-.4, (-8, 8), 'laiton_mat', n, .8, .8)
    V.cyl(o-F*34, o+F*40, 6, 'acier_poli', 10); V.prisme([(-13, -11), (9, -14), (rm+9, -8), (rm+12, 0), (rm+9, 8), (9, 14), (-13, 11)], 7, 'acier', base3(o+F*17, UZ, F), True); V.cyl(o+UZ*rm+F*18, o+UZ*rm+F*35, 4.2, 'acier_poli', 10); V.boite(-r*.34, -r*.12, -r*.3, r*.3, -2, 7, 'fonte', T=base3(o+F*17, UZ, F)); pv = anime(V.fin(), Mx, o, F, 'tourne', tours, nom='volant_moteur')
    B = Lot('Bielle_cadre', Mx); X = lambda u, y_, z_: V3((x+s*u, y_, zc+z_)); h = rm+12        # cadre vertical : le maneton coulisse dedans, la tige ne fait que glisser
    for u in (-7.6, 7.6): B.boite(min(X(u-2.6, 0, 0).x, X(u+2.6, 0, 0).x), max(X(u-2.6, 0, 0).x, X(u+2.6, 0, 0).x), yb-4, yb+4, zc-h, zc+h, 'acier_poli')
    for q in (-1, 1): B.boite(x-11, x+11, yb-5, yb+5, zc+q*h-3.5, zc+q*h+3.5, 'acier')
    long = r*1.05+rm; B.cyl(X(8, yb, 0), X(long+c+20, yb, 0), 3.4, 'acier_poli', 10); B.cyl(X(-8, yb, 0), X(-rm-34, yb, 0), 3, 'acier_poli', 8); B.boite(*sorted((X(long*.62-16, 0, 0).x, X(long*.62+16, 0, 0).x)), yb-7, yb+7, zc-8, zc+8, 'bronze'); O = B.fin(); w = tours; anime(O, Mx, (x, yb, zc), (1,0,0), 'glisse', w, rm, .5, nom='bielle')
    K = Lot('Coulisseau', Mx); K.boite(-5, 5, -7, 7, -3.6, 3.6, 'bronze', T=base3(o+UZ*rm+F*26, UX, F)); K.fin(pv)
    S = Lot('Bati_machine', Mx); xg = X(long*.62, 0, 0).x; x2 = X(long+c*.5+24, 0, 0).x; rc = r*.17+4; lc = c+26; b0, b1 = sorted((X(-rm-46, 0, 0).x, X(long+c*.5+30+lc, 0, 0).x))
    S.boite(b0, b1, yb-20, yb+16, z-1, z+16, 'fonte', '-z'); S.boite(b0+5, b1-5, yb-22, yb+18, z+14, z+18, 'fonte')
    _palier(S, o+F*42+UY*3, F, 6.4, zc-z-16); _palier(S, o-F*32, F, 6.4, zc-z); S.boite(x-30, x+30, y+22, y+44, z-1, z+8, 'fonte', '-z')
    for q in (-1, 1): S.boite(xg-c*.5-24, xg+c*.5+24, yb-8, yb+8, zc+q*9.6-1.8, zc+q*9.6+1.8, 'acier_poli'); [S.boite(xg+k*(c*.5+20)-4, xg+k*(c*.5+20)+4, yb-10, yb+12, z+15, zc-9, 'fonte', '-z') if q < 0 else S.boite(xg+k*(c*.5+20)-3, xg+k*(c*.5+20)+3, yb+8, yb+12, zc-12, zc+12, 'fonte') for k in (-1, 1)]
    xq = X(-rm-24, 0, 0).x; S.boite(xq-7, xq+7, yb-7, yb+7, zc-8, zc+8, 'fonte'); S.boite(xq-4, xq+4, yb-5, yb+5, z+15, zc-7, 'fonte', '-z')
    a = V3((x2, yb, zc)); d = UX*s; S.rev([(rc*1.16, 0), (rc*1.16, 5), (rc, 6), (rc, lc-6), (rc*1.16, lc-5), (rc*1.16, lc), (rc*.7, lc+4)], a, d, 'peinture_verte', 18); _cercles(S, a, d, rc-.2, np.linspace(lc*.25, lc*.75, 3), 'laiton', 18, 1.6, 1.2); S.rev([(6.4, -9), (6.4, 1)], a, d, 'laiton', 10)
    [S.boulon(a+d*(-.2)+(UY*math.cos(t)+UZ*math.sin(t))*rc*1.07, -d, 1.3, 'acier') for t in np.arange(8)*math.pi/4] if detail else None
    for k in (.2, .8): q = a+d*lc*k; S.boite(q.x-5, q.x+5, yb-12, yb+12, z+15, zc-rc*.8, 'fonte', '-z')
    m = a+d*lc*.5; S.boite(m.x-lc*.28, m.x+lc*.28, yb-10, yb+10, zc+rc-3, zc+rc+14, 'peinture_verte'); S.cyl((m.x-s*(lc*.28+18), yb, zc+rc+6), (m.x, yb, zc+rc+6), 1.6, 'acier_poli', 6)
    ad = V3((m.x, yb, zc+rc+70)); S.cyl((m.x, yb, zc+rc+12), ad, 5, 'cuivre', 10); _vanne(S, (m.x, yb, zc+rc+38), UZ, F, 5); _bride(S, (m.x, yb, zc+rc+19), UZ, 5); ec = V3((m.x+s*lc*.2, y+60, zc+rc*.2)); S.tube(coudes([(m.x+s*lc*.2, yb+rc*.8, zc), (m.x+s*lc*.2, y+60, zc), (m.x+s*lc*.2, y+60, zc+rc+70)], 10), 6.5, 'fer_noir', 9, bouts=True); _manometre(S, (m.x-s*lc*.2, yb-12, zc+rc+22), F, 8); S.cyl((m.x-s*lc*.2, yb-10, zc+rc+22), (m.x-s*lc*.2, yb-6, zc+rc+8), 1, 'cuivre', 5)
    S.col(b0, b1, yb-22, yb+18, z, zc); S.fin(); ancre('poste', Mx@V3((m.x, yb-70, z)), Mx.to_3x3()@UY, metier='mecanicien')
    if vapeur_: vapeur(Mx@(a-d*8+F*4), Mx.to_3x3()@V3((-s*.3, -.4, .8)), .5, .08, .8, 'vapeur', w*2)
    return dict(admission=Mx@ad, echappement=Mx@V3((m.x+s*lc*.2, y+60, zc+rc+70)), axe=Mx@o, pivot=pv)
def balancier(p, L_=170., h=210., angle=12., coups=.22, lacet=0., descente=200., detail=1):
    """machine à balancier de toiture : chevalet de fonte, balancier ajouré à têtes d'arc, chaînes, cylindre à vapeur d'un côté, tige de pompe et colonne d'eau de l'autre. L_ : demi-longueur du balancier. La chaîne tire droit parce que la tête est un arc centré sur l'axe. Rend axe, pompe, vapeur"""
    M = _monde(p, lacet); o = V3((0, 0, h)); an = math.radians(angle); F = -UY; co = L_*an; B = Lot('Balancier', M); T = base3(o+UY*4, UX, F); w = L_*.13
    B.prisme([(-L_+14, -w*.62), (0, -w*1.25), (L_-14, -w*.62), (L_-14, w*.62), (0, w*1.25), (-L_+14, w*.62)], 8, 'peinture_verte', T, True); B.prisme([(-L_+30, -w*.3), (0, -w*.75), (L_-30, -w*.3), (L_-30, w*.3), (0, w*.75), (-L_+30, w*.3)], 10.4, 'fonte', T@Matrix.Translation((0, 0, -1.2)), True)
    for s in (-1, 1):
        A = np.linspace(-an*1.5, an*1.5, 9); q = lambda r, t: (s*r*math.cos(t), r*math.sin(t)); C = [q(L_, t) for t in A]+[q(L_-16, t) for t in A[::-1]]; B.prisme(C if s > 0 else C[::-1], 14, 'fonte', T@Matrix.Translation((0, 0, -3)), True)
        for u in (-2.6, 2.6): B.tube([V3((s*(L_+.8)*math.cos(t), u, h+(L_+.8)*math.sin(t))) for t in np.linspace(0, an*1.45, 6)], .9, 'acier', 5, bouts=True)
    B.cyl(o-F*22, o+F*22, 6, 'acier_poli', 10); B.rev([(13, -8), (13, 8)], o, F, 'fonte', 12); B.rivets([o+F*4.4+UX*u+UZ*v for u in np.linspace(-L_*.75, L_*.75, 7) for v in (-w*.66, w*.66) if abs(u) > 20], F, 1.5, 'laiton') if detail else None; anime(B.fin(), M, o, F, 'bat', coups, an, 0., nom='balancier')
    S = Lot('Chevalet', M)
    for y in (-18, 18):
        for s in (-1, 1): S.barreau((s*h*.34, y*1.9, 6), (s*5, y, h-6), 9, 9, 'fonte', UY); S.boite(s*h*.34-11, s*h*.34+11, y*1.9-11, y*1.9+11, -2, 7, 'fonte', '-z')
        for k in (.36, .68): e = h*.34*(1-k); yk = y*(1.9-.9*k); S.barreau((-e-3, yk, h*k), (e+3, yk, h*k), 6, 5, 'fonte', UY)
        _palier(S, (0, y, h), F, 6.4, 0)
    [S.barreau((s*h*.34*.64, -30, h*.36), (s*h*.34*.64, 30, h*.36), 5, 5, 'fonte') for s in (-1, 1)]
    rc = L_*.13; zb = h-co-60; hc = min(zb-20, 2*co+34); x = -L_-.8; c0 = V3((x, 0, zb-hc))                         # cylindre à vapeur, simple effet
    S.rev([(rc*1.3, -2), (rc*1.3, 6), (rc, 7), (rc, hc-7), (rc*1.25, hc-6), (rc*1.25, hc), (rc*.5, hc+4), (6, hc+5), (6, hc+11), (3, hc+12)], c0, UZ, 'peinture_rouge', 16); _cercles(S, c0, UZ, rc-.2, (hc*.3, hc*.55, hc*.8), 'laiton', 16, 1.6, 1.2); S.boite(x-rc*1.1, x+rc*1.1, -rc*1.1, rc*1.1, -2, zb-hc, 'fonte', '-z'); S.boite(x-rc-13, x-rc+3, -9, 9, zb-hc+6, zb-8, 'fonte'); S.tube(coudes([(x-rc-8, 0, zb-hc+14), (x-rc-30, 0, zb-hc+14), (x-rc-30, 0, -4)], 8), 4.4, 'cuivre', 8, bouts=True); _vanne(S, (x-rc-30, 0, (zb-hc+14)*.5), UZ, F, 4.4)
    x2 = L_+.8; S.rev([(17, -2), (17, 4), (11, 5), (11, zb-36), (15, zb-35), (15, zb-29), (7, zb-27), (7, zb-20)], (x2, 0, 0), UZ, 'fer_noir', 12); S.tube(coudes([(x2, 0, zb-52), (x2+34, 0, zb-52), (x2+34, 0, -4)], 10), 6, 'fer_noir', 9, bouts=True); _bride(S, (x2+18, 0, zb-52), UX, 6)                       # corps de pompe et refoulement
    S.col(-h*.34-10, h*.34+10, -45, 45, 0, h); S.col(x-rc, x+rc, -rc, rc, 0, zb); S.col(x2-15, x2+15, -15, 15, 0, zb-20); S.fin()
    for s, u, ph in ((-1, x, .5), (1, x2, 0.)):
        C = Lot('Tige', M); [C.cyl((u, y, h-co-24), (u, y, h+3), .9, 'acier', 5) for y in (-2.6, 2.6)]; C.boite(u-4, u+4, -5.5, 5.5, h-co-30, h-co-22, 'bronze'); C.cyl((u, 0, h-co-24), (u, 0, zb-26-2*co), 2.4, 'acier_poli', 8); anime(C.fin(), M, (u, 0, h), (0,0,1), 'glisse', coups, co, ph, nom='tige')
    vapeur(M@V3((x, -rc*.5, zb+8)), (0, 0, 1), .8, .16, 1., 'vapeur', coups); return dict(axe=M@o, pompe=M@V3((x2+34, 0, 0)), vapeur=M@V3((x-rc-30, 0, 0)))
def courroie(Mx, x, a, ra, b, rb, l=10., mat='mailles'):
    """courroie de mailles tendue entre deux poulies d'axes parallèles à X : a et b = (y, z) des axes, ra et rb leurs rayons. Les vitesses doivent vérifier tours_a·ra = tours_b·rb"""
    a, b = V3((0, *a)), V3((0, *b)); d = a-b; D = d.length; t0 = math.atan2(d.z, d.y)-math.pi/2; be = math.asin((ra-rb)/D); e = .5; L = Lot('Courroie', Mx)
    P = [(a, ra, t+t0) for t in np.linspace(-be, math.pi+be, 12)]+[(b, rb, t+t0) for t in np.linspace(math.pi+be, 2*math.pi-be, 9)]; k = len(P); V = [(x+u, c.y+(q+e+f)*math.cos(t), c.z+(q+e+f)*math.sin(t)) for c, q, t in P for u, f in ((-l/2, 0), (l/2, 0), (l/2, -.8), (-l/2, -.8))]
    L.add(mat, V, [(4*i+j, 4*i+(j+1) % 4, 4*((i+1) % k)+(j+1) % 4, 4*((i+1) % k)+j) for i in range(k) for j in range(4)]); return L.fin()
def arbre_transmission(Mx, x0, x1, z, sail=46., tours=.8, poulies=(), courroies=(), pas=240., r=3.6, mat='fonte', detail=1):
    """arbre de transmission le long d'une façade, sur chaises à paliers de bronze. poulies : [(x, rayon)]. courroies : [(x, rayon menant, z bas, rayon mené)], chacune descend à une poulie menée dont l'axe entre dans le mur. Rend la liste des (point, vitesse) des arbres menés"""
    L = Lot('Chaises', Mx); n = max(1, round((x1-x0-40)/pas)); X = [x0+20+(x1-x0-40)*i/n for i in range(n+1)]; pris_ = [q[0] for q in poulies]+[q[0] for q in courroies]; X = [q+(26 if any(abs(q-u) < 18 for u in pris_) else 0) for q in X]; out = []
    for q in X: L.boite(q-9, q+9, -3, 1, z-34, z+24, mat, '+y'); L.prisme([(0, -30), (6, -30), (sail+7, -9), (sail+7, 9), (sail*.6, 7), (0, 20)], 4, mat, base3((q-2, 1, z), -UY, UX), True); _palier(L, (q, -sail, z), UX, r, 0, mat); [L.boulon((q+a, -3, z+b), -UY, 1.7) for a in (-5.5, 5.5) for b in (-28, 18)] if detail else None
    L.fin(); A = Lot('Arbre', Mx); A.cyl((x0, -sail, z), (x1, -sail, z), r, 'acier_poli', 10)
    for q in X[1:-1:2]: A.rev([(r*2.4, -9), (r*2.4, -1), (r*1.7, 0), (r*2.4, 1), (r*2.4, 9)], (q+24, -sail, z), UX, mat, 10)
    def roue_(B, c, ra, l=13): B.rev([(ra-2.4, -l/2), (ra, -l/2), (ra+.7, 0), (ra, l/2), (ra-2.4, l/2), (ra-2.4, -l/2)], c, UX, mat, 20 if ra > 20 else 14, False); _rayons(B, c, UX, r*.8, ra-1.6, 5 if ra > 18 else 4, ra*.16+2, 2.6, mat); B.rev([(r*2, -l*.6), (r*2, l*.6)], c, UX, mat, 10)
    for q, ra in poulies: roue_(A, (q, -sail, z), ra)
    for q, ra, z2, rb in courroies: roue_(A, (q, -sail, z), ra)
    anime(A.fin(), Mx, (x0, -sail, z), UX, 'tourne', tours, nom='arbre')
    for q, ra, z2, rb in courroies:
        w = tours*ra/rb; P = Lot('Poulie_menee', Mx); roue_(P, (q, -sail, z2), rb); P.cyl((q-24, -sail, z2), (q+24, -sail, z2), r, 'acier_poli', 8); anime(P.fin(), Mx, (q, -sail, z2), UX, 'tourne', w, nom='poulie_menee'); courroie(Mx, q, (-sail, z), ra, (-sail, z2), rb); C = Lot('Chaise_menee', Mx); [C.prisme([(0, -20), (5, -20), (sail+7, -7), (sail+7, 7), (5, 14), (0, 14)], 4, mat, base3((q+u-2, 1, z2), -UY, UX), True) for u in (-18, 18)]; [_palier(C, (q+u, -sail, z2), UX, r, 0, mat) for u in (-18, 18)]; C.fin(); out.append((Mx@V3((q+24, -sail, z2)), w))
    return out
def train_mural(Mx, x, z, dents=(18, 48, 22, 40), angles=(20., -35., 30.), tours=.4, m=2., mats=('acier', 'laiton_mat', 'bronze', 'laiton_mat'), grille=True, marge=16., detail=1):
    """train d'engrenages mural sous grille : roues de module 20 mm en prise en chaîne, sur platine de fonte, la première calée sur un arbre qui sort du mur. dents : roues successives (12 au moins), angles : direction de chacune depuis la précédente, en degrés. x, z : centre du cadre. Rend l'encombrement (l, h) et la vitesse de sortie"""
    C = [V3((0, 0, 0))]
    for a, b, t in zip(dents, dents[1:], angles): t = math.radians(t); C.append(C[-1]+V3((math.cos(t), 0, math.sin(t)))*m*(a+b)/2)
    R_ = [m*d/2+m for d in dents]; x0, x1 = min(c.x-r for c, r in zip(C, R_)), max(c.x+r for c, r in zip(C, R_)); z0, z1 = min(c.z-r for c, r in zip(C, R_)), max(c.z+r for c, r in zip(C, R_)); d = V3((x-(x0+x1)/2, 0, z-(z0+z1)/2)); l, h = x1-x0+2*marge, z1-z0+2*marge; ep = m*3; y = -13.; w = tours; ph = 0.
    A = base3(C[0]+d+UY*y, UX, -UY)
    for i, n in enumerate(dents):
        _roue_dentee('Train_mural', Mx, A.translation, -UY, m, n, ep, mats[i % len(mats)], w, ph, UX)
        if i < len(dents)-1: A, ph = meca.engrener(A, m, n, dents[i+1], math.radians(angles[i]), ph); w = -w*n/dents[i+1]
    L = Lot('Platine_train', dec(Mx, x, 0, z)); a, b = l/2, h/2; L.bosse(-a, a, -b, b, 5, 'fonte', 1.2); L.suit([(-a, -b), (a, -b), (a, b), (-a, b)], [(4, 0), (24, 0), (26, 2), (26, 7), (4, 8)], 'fer_noir', True)
    for c in C: q = c+d-V3((x, 0, z)); L.rev([(m*3, -5), (m*3, 3), (m*2, 5), (m*1.05, 5)], (q.x, -5, q.z), -UY, 'fonte', 10, False); L.rev([(m*1.2, -2), (m*1.2, 17)], (q.x, -5, q.z), -UY, 'acier', 8)
    if grille:
        for u in np.linspace(-a, a, max(3, round(l/16))+1)[1:-1]: L.boite(u-.7, u+.7, -25, -23.4, -b-1, b+1, 'fer_noir', '+y-z+z')
        for v in np.linspace(-b, b, max(2, round(h/60))+1)[1:-1]: L.boite(-a-1, a+1, -25.6, -23, v-1.6, v+1.6, 'fer_noir', '-x+x')
    [L.boulon((u, -26, v), -UY, 1.9, 'laiton') for u in (-a+3.8, a-3.8) for v in np.linspace(-b+8, b-8, max(2, round(h/70)))] if detail else None; L.rev([(4, 0), (4, 5), (6, 6), (6, 14), (.2, 15)], (-a+14, -20, b-1), UZ, 'laiton', 8); L.fin(); ancre('interaction', Mx@V3((x, -30, z)), Mx.to_3x3()@-UY, action='graisser'); return dict(l=l, h=h, tours=w, pris=(x-a-8, x+a+8, z-b-8, z+b+8))

# ---------------- 2. levage
def noria(Mx, x, z0, z1, sail=58., pas=90., coups=.14, l=70., mat='fer_noir', charge='charbon', detail=1):
    """noria à tiges alternantes : deux tiges à godets montent et descendent en opposition d'un demi-pas, chaque godet verse dans celui d'en face et la charge grimpe d'étage en étage. Manivelle double et bielles à cadre en tête. Rend le point de versement"""
    L = Lot('Noria', dec(Mx, x)); a = l/2; am = pas/4; q = l*.26; y = -sail; n = int((z1-z0-120)//pas)
    for s in (-1, 1): L.boite(s*a-3.5, s*a+3.5, y-5, y+5, z0, z1, mat, '-z'); L.boite(s*(a-4)-1.4, s*(a-4)+1.4, y-3, y+3, z0, z1, 'acier', '-z+z')
    for z in np.arange(z0+60, z1-30, 180): [L.boite(s*a-3, s*a+3, y+3, 1, z-4, z+4, mat, '+y') for s in (-1, 1)]; L.boite(-a, a, y+4, y+7, z-5, z+5, mat); [L.barreau((s*a, y+4, z-4), (s*a, 0, z-44), 4, 4, mat) for s in (-1, 1)]; [L.bosse(s*a-9, s*a+9, z-52, z-34, 2, 'fonte', .8, .3) for s in (-1, 1)]
    zt = z1+am+34; [L.boite(s*a-3.5, s*a+3.5, y-5, y+5, z1-1, zt+4, mat) for s in (-1, 1)]; [_palier(L, (s*a, y, zt), UX, 3.4, 0) for s in (-1, 1)]; [L.barreau((s*a, y+4, zt-8), (s*a, 0, zt-8), 6, 6, mat) for s in (-1, 1)]; L.boite(-a-6, a+6, y-30, y+30, zt+am+16, zt+am+18, 'zinc'); [L.barreau((s*a, y, zt), (s*a, y, zt+am+17), 5, 5, mat) for s in (-1, 1)]
    L.boite(-a-4, a+4, y-34, y+30, z0-2, z0+4, 'fonte', '-z'); L.add('charbon' if charge == 'charbon' else charge, [(-a+4, y-28, z0+3), (a-4, y-28, z0+3), (a-4, y+22, z0+3), (-a+4, y+22, z0+3), (-6, y-4, z0+24), (8, y+2, z0+22)], [(0,1,5,4), (1,2,5), (2,3,4,5), (3,0,4)]); L.boite(-a-4, a+4, y-36, y-32, z0, z0+30, mat); L.col(-a-4, a+4, y-34, 0, z0, z0+220); L.fin()
    V = Lot('Manivelle', Mx); V.cyl((x-a-16, y, zt), (x+a+4, y, zt), 3.2, 'acier_poli', 8)
    for s in (-1, 1): V.boite(x+s*q-8, x+s*q-4, y-(am+5 if s > 0 else 4), y+(am+5 if s < 0 else 4), zt-4, zt+4, 'acier'); V.cyl((x+s*q-7, y-s*am, zt), (x+s*q+6, y-s*am, zt), 2.4, 'acier_poli', 8)
    _jante(V, (x-a-13, y, zt), UX, 26, 5, 5, 'fonte', 20); _rayons(V, (x-a-13, y, zt), UX, 3, 23, 5, 5, 3, 'peinture_rouge'); anime(V.fin(), Mx, (x, y, zt), UX, 'tourne', coups, nom='manivelle')
    for s in (-1, 1):                                                       # maneton en -s·am sur y : hauteur = -s·am·sin
        G = Lot('Tige_godets', Mx); u = x+s*q; G.boite(u-1.6, u+1.6, y-2, y+2, z0+am+14, zt-6, 'acier', '-z'); [G.boite(u-1.6, u+1.6, y-am-8, y+am+8, zt+k*6-1.6, zt+k*6+1.6, 'acier') for k in (-1, 1)]; [G.boite(u-1.6, u+1.6, y+k*(am+7)-2, y+k*(am+7)+2, zt-7, zt+7, 'acier') for k in (-1, 1)]
        for i in range(n):
            z = z0+am+26+i*pas+(pas/2 if s > 0 else 0)
            if z > z1-40: break
            w = q-3; g = [(u-w, y-22, z+24), (u+w, y-22, z+24), (u+w, y-1.5, z+24), (u-w, y-1.5, z+24), (u-w*.8, y-15, z), (u+w*.8, y-15, z), (u+w*.8, y-1.5, z), (u-w*.8, y-1.5, z)]; G.add('laiton_mat' if (i*3+s) % 7 == 1 else 'tole_rouillee' if (i+s) % 4 == 1 else 'tole', g, [(4,5,1,0), (5,6,2,1), (6,7,3,2), (7,4,0,3), (7,6,5,4)]); G.add(charge, [(v[0], v[1], z+20) for v in g[:4]]+[(u, y-11, z+29)], [(0,1,4), (1,2,4), (2,3,4), (3,0,4)]); G.boite(u-w-.8, u+w+.8, y-23, y-21.6, z+21, z+25, 'fer_noir')
        anime(G.fin(), Mx, (u, y, zt), (0,0,1), 'glisse', coups, am, .5 if s > 0 else 0., nom='tige_godets')
    return dict(versement=Mx@V3((x, y, z1)), arbre=Mx@V3((x-a-16, y, zt)), pris=(x-a-20, x+a+10, z0, zt))
def monte_charge(Mx, x, z0, z1, l=150., prof=120., periode=46., charge='caisses', niveaux=(), detail=1):
    """monte-charge en saillie à contrepoids : guides de fer en T, plateau chargé, contrepoids de fonte, poulies de tête et de renvoi, câble sans fin compensé (les brins ne changent jamais de longueur). z1 : niveau haut du plateau. niveaux : cotes des recettes. Rend la tête"""
    L = Lot('Monte_charge', dec(Mx, x)); a = l/2; y0 = -prof; zt = z1+250; yc = -20.; ym = -prof*.5-8; rp = (yc-ym)/2; co = z1-z0; v = 1/periode; yg = ym
    for s in (-1, 1):
        L.boite(s*(a+8)-4, s*(a+8)+4, yg-5, yg+5, z0-2, zt, 'fer_noir', '-z'); L.boite(s*(a+3)-1.4, s*(a+3)+1.4, yg-2, yg+2, z0, zt-10, 'acier_poli', '-z+z')
        for z in np.arange(z0+110, zt, 180): L.boite(s*(a+8)-3, s*(a+8)+3, yg, 1, z-4, z+4, 'fer_noir', '+y'); L.barreau((s*(a+8), yg+4, z-4), (s*(a+8), 0, z-52), 4, 4, 'fer_noir'); L.bosse(s*(a+8)-9, s*(a+8)+9, z-62, z+12, 2, 'fonte', .8, .3)
    for z in np.arange(z0+290, zt, 180): L.boite(-a-8, a+8, -5, -1, z-4, z+4, 'fer_noir')
    L.boite(-a-16, a+16, y0, 1, zt-1, zt+11, 'fer_noir', '+y'); L.boite(-a-22, a+22, y0-12, 2, zt+2*rp+40, zt+2*rp+43, 'zinc'); [L.boite(s*(a+6)-3, s*(a+6)+3, y-3, y+3, zt+9, zt+2*rp+41, 'fer_noir') for s in (-1, 1) for y in (y0+6, -8)]; L.bande([(prof+10, zt+2*rp+30), (prof+13, zt+2*rp+30), (prof+13, zt+2*rp+45), (prof+10, zt+2*rp+45)], -a-22, a+22, 'peinture_verte')
    zp = zt+16+rp; za = z0-2+rp*.5+14
    for s in (-1, 1): L.boite(s*14-3, s*14+3, ym+rp-8, ym+rp+8, zt+9, zp+7, 'fonte'); [L.cyl((u*4, y, z0+16), (u*4, y, zp), .9, 'acier', 5, False) for u in (s,) for y in (ym, yc)]
    L.rev([(4, -10), (rp-.5, -8), (rp-2, 0), (rp-.5, 8), (4, 10)], (0, ym+rp, z0+16), UX, 'fonte', 14); L.boite(-26, 26, ym+rp-12, ym+rp+12, z0-2, z0+15, 'fonte', '-z')
    for s in (-1, 1): L.boite(s*24-1.6, s*24+1.6, -22, -16, z0, zt, 'acier', '-z')
    for z in [z0, *niveaux]: L.boite(-a, a, y0*.12, 1, z-6, z, 'plaque_sol', '+y')
    L.col(-a-12, -a-4, y0, 0, z0, zt); L.col(a+4, a+12, y0, 0, z0, zt); L.fin(); P = Lot('Poulie_tete', Mx); o = (x, ym+rp, zp); P.rev([(rp-7, -8), (rp+2, -8), (rp+2, -6), (rp-1, -5), (rp-1, 5), (rp+2, 6), (rp+2, 8), (rp-7, 8), (rp-7, -8)], o, UX, 'fonte', 22, False); _rayons(P, o, UX, 3, rp-5, 5, 6, 4, 'peinture_rouge'); P.cyl((x-19, *o[1:]), (x+19, *o[1:]), 3.6, 'acier_poli', 8); P.rev([(7, -9), (7, 9)], o, UX, 'fonte', 10); anime(P.fin(), Mx, o, UX, 'bat', v, co/2/rp, .5, nom='poulie_tete')
    m = (z0+z1)/2; G = Lot('Plateau', Mx); b = a-1; G.boite(x-b, x+b, y0+4, -26, m-9, m-1, 'fer_noir'); G.boite(x-b+1, x+b-1, y0+5, -27, m-1.5, m, 'plaque_sol'); [G.boite(x+s*(b-2)-2, x+s*(b-2)+3, ym-4, ym+4, m-9, m+200, 'fer_noir') for s in (-1, 1)]; G.boite(x-b, x+b, ym-5, ym+5, m+194, m+206, 'fer_noir'); G.boite(x-8, x+8, ym-7, ym+7, m+190, m+212, 'laiton_mat'); [G.barreau((x+s*(b-2), ym, m+190), (x+s*(b-2), y0+8, m), 2.4, 2.4, 'fer_noir') for s in (-1, 1)]; [G.boite(x+s*(b+1.5)-3, x+s*(b+1.5)+3, ym-6, ym+6, m+k-8, m+k+8, 'bronze') for s in (-1, 1) for k in (8, 190)]; G.cyl((x-b, y0+6, m+95), (x+b, y0+6, m+95), 1.6, 'laiton_mat', 6); [G.cyl((x+s*b, y0+6, m-2), (x+s*b, y0+6, m+97), 1.6, 'fer_noir', 6) for s in (-1, 1)]
    if charge == 'caisses':
        for u, w, h, c in ((-b*.45, b*.42, 46, 'tole_rouillee'), (b*.42, b*.38, 34, 'peinture_verte')): G.boite(x+u-w, x+u+w, y0+20, ym-12, m-.5, m+h, c); G.boite(x+u-w-1, x+u+w+1, y0+19, ym-11, m+h-7, m+h-3, 'fer_noir'); G.boite(x+u-w-1, x+u+w+1, y0+19, ym-11, m+3, m+7, 'fer_noir')
        G.rev([(15, 0), (17, 12), (17, 30), (15, 42)], (x+b*.42, y0+38, m+33.6), UZ, 'zinc', 12)
    anime(G.fin(), Mx, (x, ym, m), (0,0,1), 'glisse', v, co/2, 0., nom='plateau'); K = Lot('Contrepoids', Mx); [K.boite(x-21, x+21, -27, -12, m+i*17, m+i*17+16.4, 'fonte') for i in range(6)]; [K.cyl((x+s*15, -19.5, m-3), (x+s*15, -19.5, m+108), 1.6, 'acier', 6) for s in (-1, 1)]; [K.boite(x+s*22-3, x+s*22+3, -24, -14, m+k, m+k+8, 'bronze') for s in (-1, 1) for k in (4, 88)]; anime(K.fin(), Mx, (x, -19, m), (0,0,1), 'glisse', v, co/2, .5, nom='contrepoids')
    ancre('interaction', Mx@V3((x+a+20, -20, z0+120)), Mx.to_3x3()@-UY, action='appeler_monte_charge'); return dict(tete=Mx@V3((x, ym+rp, zp)), pris=(x-a-24, x+a+24, z0, zt))
def palan_roulant(Mx, x0, x1, z, sail=130., charge=150., periode=38., piece='jambe', pas=300., detail=1):
    """palan roulant : rail en I parallèle à la façade sur consoles, chariot à quatre galets, chaîne, crochet et charge qui voyagent d'un bout à l'autre. piece : 'jambe', 'plaque' ou None. Rend les deux bouts de course"""
    n = max(1, round((x1-x0-40)/pas)); y = -sail; L = Lot('Rail_palan', Mx)
    for i in range(n+1): q = x0+20+(x1-x0-40)*i/n; L.boite(q-5, q+5, y-9, 1, z+20, z+34, 'fer_noir', '+y'); L.barreau((q, 0, z-sail*.55+26), (q, y*.62, z+22), 6, 6, 'fer_noir'); L.bosse(q-13, q+13, z-sail*.55+10, z+44, 2.4, 'fonte', .8, .3); [L.boulon((q+u, -2.4, z+v), -UY, 2) for u in (-9, 9) for v in (38, -sail*.55+16)] if detail else None
    L.trajet([(x0, y, z), (x1, y, z)], _I(21, 12), 'fer_noir'); [L.boite(q-1.6, q+1.6, y-9, y+9, z-7, z+24, 'peinture_rouge') for q in (x0, x1)]; L.fin(); c = (x0+x1)/2; C = Lot('Chariot', Mx)
    for s in (-1, 1): C.boite(c-17, c+17, y+s*8-1, y+s*8+1, z-14, z+12, 'fonte'); [C.rev([(4.4, 0), (4.4, 3.4), (5.6, 3.8), (5.6, 5)], (c+u, y+s*1.4, z+5.8), (0, s, 0), 'acier_poli', 10) for u in (-10, 10)]
    C.boite(c-6, c+6, y-8.6, y+8.6, z-14, z-10, 'fonte'); C.rev([(11, -7), (14, -5), (14, 5), (11, 7)], (c, y, z-25), UY, 'peinture_rouge', 14); C.cyl((c, y, z-12), (c, y, z-16), 3, 'acier', 6); C.boite(c-4, c+4, y-10, y+10, z-28, z-22, 'fonte')
    def ch(u, a, b): k = max(2, int((a-b)/7)); [C.boite(u-(1.8 if i % 2 else .6), u+(1.8 if i % 2 else .6), y-(.6 if i % 2 else 1.8), y+(.6 if i % 2 else 1.8), a-(i+1)*(a-b)/k-1.2, a-i*(a-b)/k+.7, 'acier', '-z+z') for i in range(k)]
    ch(c+5, z-34, z-charge); ch(c-12, z-28, z-charge*.86); q = z-charge; C.rev([(1.6, -14), (4.4, -10), (4.4, -3), (2, 1)], (c+5, y, q), UZ, 'fonte', 8); C.tube([(c+5, y, q-12), (c+5, y, q-17)]+[(c+5+7*math.cos(t), y, q-24+7*math.sin(t)) for t in np.linspace(1.4, -2.7, 8)], 1.8, 'acier', 6, bouts=True); X = c+5; w = q-30
    if piece == 'jambe': C.cyl((X, y, w+2), (X, y, w-8), 2.2, 'laiton', 6); C.rev([(7, -14), (9, -8), (9, 0), (3, 3)], (X, y, w-4), UZ, 'laiton_mat', 10); C.cyl((X, y, w-14), (X+3, y, w-58), 6.4, 'peinture_verte', 10, r2=4.6); C.rev([(6.4, -6), (6.4, 6)], (X+3, y, w-61), UY, 'bronze', 12); C.cyl((X+3, y, w-62), (X-3, y, w-104), 5, 'peinture_verte', 10, r2=3.4); C.cyl((X+9, y, w-22), (X+6, y, w-56), 1.6, 'acier_poli', 6); C.boite(X-9, X+17, y-6, y+6, w-112, w-103, 'fonte')
    elif piece: C.boite(X-34, X+34, y-2, y+2, w-62, w-10, 'tole'); [C.barreau((X, y, w), (X+s*30, y, w-12), 1.4, 1.4, 'acier') for s in (-1, 1)]
    e = (x1-x0)/2-30; anime(C.fin(), Mx, (c, y, z), UX, 'glisse', 1/periode, e, 0., nom='chariot'); return [Mx@V3((c+s*e, y, z-charge)) for s in (-1, 1)]

# ---------------- 3. vapeur
def condenseur(Mx, x, z0, z1, n=4, r=13., pas=44., sail=34., mat='cuivre', graine=0, detail=1):
    """colonnes de condensation adossées : n colonnes à ailettes entre un collecteur de vapeur haut et une bâche basse, égouttoir, purge et trop-plein. La vapeur entre en haut, l'eau sort en bas. Rend entree (vapeur) et eau"""
    L = Lot('Condenseur', dec(Mx, x)); a = (n-1)*pas/2; y = -sail-r; g = _alea_(graine, x, z0); zc = z1-26; zb = z0+40
    L.rev([(r*.3, -a-26), (r*.85, -a-22), (r, -a-14), (r, a+14), (r*.85, a+22), (r*.3, a+26)], (0, y, zc), UX, mat, 14); L.boite(-a-24, a+24, y-r-7, y+r+7, z0+6, zb, mat); L.boite(-a-26, a+26, y-r-9, y+r+9, zb-3, zb+2, 'fer_noir'); L.boite(-a-20, a+20, y-r-2, y+r+2, z0-1, z0+7, 'fonte', '-z'); [L.boite(u-1.4, u+1.4, y-r-8, y-r-6, z0+8, zb-3, 'fer_noir') for u in np.linspace(-a-18, a+18, n+1)]
    for i in range(n):
        u = -a+i*pas; m = 'laiton_mat' if g.random() < .16 else mat; k = max(3, round((zc-zb-60)/(30 if detail else 50))); L.cyl((u, y, zb), (u, y, zc-r*.8), r*.62, m, 10, False); [L.rev([(r*.6, 0), (r, 2), (r*.6, 4)], (u, y, z), UZ, m, 8, False) for z in np.linspace(zb+20, zc-r-24, k)]; [_bride(L, (u, y, z), UZ, r*.62, 'fonte', 4) for z in (zb+7, zc-r-8)]
    for z in np.linspace(zb+50, zc-40, max(2, round((z1-z0)/240))): L.boite(-a-r-8, a+r+8, -sail*.62, -sail*.62+4, z-4, z+4, 'fer_noir'); [L.boite(s*(a+r+4)-3, s*(a+r+4)+3, -sail*.62, 1, z-4, z+4, 'fer_noir', '+y') for s in (-1, 1)]; [L.tube([(-a+i*pas+(r*.66+1)*math.cos(t), y+(r*.66+1)*math.sin(t), z) for t in np.linspace(.2, -math.pi-.2, 8)], 1.1, 'fer_noir', 5, bouts=True) for i in range(n)]; [L.boite(-a+i*pas-2, -a+i*pas+2, y+r*.6, -sail*.6, z-2, z+2, 'fer_noir') for i in range(n)]
    L.tube(coudes([(a+18, y, zc), (a+44, y, zc), (a+44, y, zc-60), (a+44, 3, zc-60)], 12), r*.55, 'fer_noir', 10, bouts=True); _bride(L, (a+44, -8, zc-60), UY, r*.55); _vanne(L, (a+44, y, zc-34), UZ, -UY, r*.45, r*1.1); L.tube(coudes([(-a-10, y-r-4, z0+16), (-a-10, y-r-20, z0+16), (-a-10, y-r-20, z0+2)], 5), 3, 'laiton', 8, bouts=True); _manometre(L, (0, y-r-3, zc+r*.2), -UY, 9); L.col(-a-26, a+26, y-r-9, 0, z0, z0+220); L.fin()
    vapeur(Mx@V3((x-a*.5, y-r, zb+8)), Mx.to_3x3()@V3((0, -.4, .9)), .7, .2, .5); vapeur(Mx@V3((x-a-10, y-r-20, z0+4)), (0, 0, -1), .4, .05, .5, 'goutte'); D = Mx.to_3x3(); return dict(entree=Mx@V3((x+a+44, 3, zc-60)), eau=Mx@V3((x-a-10, y-r-20, z0)), pris=(x-a-28, x+a+54, z0, z1))
def echappement(Mx, x, z0, z1, r=17., sail=36., soupape=True, rythme=.07, mat='tole', graine=0, detail=1):
    """colonne d'échappement adossée : pied à purgeur, viroles à brides, silencieux ventru, colliers, soupape à levier et contrepoids, chapeau au-dessus du toit. Rend la bouche et l'arrivée"""
    L = Lot('Echappement', dec(Mx, x)); y = -sail; h = z1-z0; o = (0, y, 0); zs = z0+h*.42; n = max(2, round(h/240)); g = _alea_(graine, x, z1); L.rev([(r*1.5, z0-1), (r*1.5, z0+5), (r*1.1, z0+8), (r, z0+26)], o, UZ, 'fonte', 14); L.rev([(r, z0+24), (r, zs-60)], o, UZ, mat, 14, False); L.rev([(r, zs-62), (r*1.7, zs-34), (r*1.7, zs+34), (r, zs+62)], o, UZ, 'tole_rouillee' if g.random() < .4 else mat, 14, False); L.rev([(r, zs+60), (r, z1)], o, UZ, mat, 14, False); L.rev([(r*1.02, z1-14), (.1, z1-14)], o, UZ, 'trou', 12, False); L.rev([(r-.2, z1-12), (r*1.25, z1-10), (r*1.25, z1), (r*.95, z1+1)], o, UZ, 'fer_noir', 14, False); _cercles(L, o, UZ, r*1.7, (zs-30, zs+30), 'fer_noir', 14, 2.4)
    L.rev([(r*1.7, z1+26), (r*1.6, z1+28), (3, z1+46), (.2, z1+48)], o, UZ, 'zinc', 14); [L.barreau((r*1.05*math.cos(t), y+r*1.05*math.sin(t), z1-6), (r*1.3*math.cos(t), y+r*1.3*math.sin(t), z1+29), 3, 1, 'fer_noir') for t in (.5, 2.6, 4.7)]
    for i in range(1, n+1):
        z = z0+h*i/(n+1)
        if abs(z-zs) > 70: _bride(L, (0, y, z), UZ, r, 'fonte', 6) if detail else None
        zz = min(max(z+44, z0+40), z1-30)
        if abs(zz-zs) > 66: L.rev([(r-.2, zz-3), (r+1.6, zz-3), (r+1.6, zz+3), (r-.2, zz+3)], o, UZ, 'fer_noir', 14, False); [L.boite(s*r*.7-1.6, s*r*.7+1.6, y+r*.5, 1, zz-3, zz+3, 'fer_noir', '+y') for s in (-1, 1)]; L.bosse(-r, r, zz-9, zz+9, 1.8, 'fonte', .7, .3)
    if soupape:
        z = z0+150; L.cyl((0, y-r*.7, z), (0, y-r-18, z), 4.2, 'laiton', 10); L.rev([(6.4, -8), (6.4, 6), (8, 7), (8, 10), (4, 11), (3, 16)], (0, y-r-18, z), UZ, 'laiton', 12); L.barreau((-9, y-r-18, z+17), (46, y-r-18, z+17), 2.4, 3.4, 'acier'); L.cyl((-7, y-r-18, z+6), (-7, y-r-18, z+18), 1.2, 'acier', 6); L.boite(-9, 4, y-r-19.4, y-r-16.6, z+4, z+8, 'laiton'); L.rev([(8, -5), (8, 5)], (38, y-r-18, z+16), UX, 'fonte', 12); _manometre(L, (0, y-r-4, z+44), -UY, 8); L.cyl((0, y-r-4, z+44), (0, y-r*.8, z+36), 1.2, 'cuivre', 5); vapeur(Mx@V3((x, y-r-18, z+14)), Mx.to_3x3()@V3((-.5, -.5, .7)), .5, .06, 1.6, 'vapeur', rythme*2)
    L.tube(coudes([(r*.7, y, z0+16), (r+18, y, z0+16), (r+18, y, z0+2)], 5), 2.4, 'cuivre', 6, bouts=True); L.col(-r*1.5, r*1.5, y-r*1.5, 0, z0, z0+250); L.fin(); vapeur(Mx@V3((x, y, z1+20)), (0, 0, 1), 2.2, .4, 2.4, 'vapeur', rythme); return dict(bouche=Mx@V3((x, y, z1)), arrivee=Mx@V3((x, 0, z0+40)), pris=(x-r*1.8, x+r*1.8, z0, z1))
def faisceau(Mx, l, z, rayons=(11., 7., 7., 4.5), lyres=(0.,), volants=(), x=0., y0=16., vertical=False, bouts=True, graine=0, pas=180., detail=1):
    """faisceau de conduites calorifugées à la cote z : gros tuyau d'aller en bas, retours au-dessus, frettes, brides, colliers sur ferrures, lyres de dilatation, vannes à volant. lyres, volants : abscisses. vertical=True : le faisceau monte, z devient l'abscisse et x la cote du milieu. Bouts coudés vers le mur. Rend les deux arrivées"""
    M = dec(Mx, x) if not vertical else Mx@Matrix.Translation((z, 0, x))@R1(math.radians(-90), 4, 'Y')@Matrix.Translation((0, 0, -z)); L = Lot('Faisceau', M); a = l/2; g = _alea_(graine, l, z, x); C = []; q = z
    for r in rayons: C.append((q+r, r)); q += 2*r+7
    zt = q; n = max(1, round((l-60)/pas)); F_ = -UY
    for k, (zc, r) in enumerate(C):
        y = -y0-r; ly = sorted(u for u in lyres) if k in (0, 1) else []; P = [(-a, 4, zc), (-a, y, zc)] if bouts else [(-a, y, zc)]
        for u in ly: h = 26+r*2.4; w = 22+r; P += [(u-w, y, zc), (u-w, y-h, zc), (u+w, y-h, zc), (u+w, y, zc)]
        P += [(a, y, zc), (a, 4, zc)] if bouts else [(a, y, zc)]; iso = r > 5.5; L.tube(coudes(P, r*1.8), r, 'laine_laitier' if iso and k != 2 else 'cuivre' if k % 2 else 'fer_noir', 8, bouts=True)
        for u in np.arange(-a+r*2+18, a-r*2-8, 80 if detail else 160):
            if any(abs(u-c) < 34+r*2 for c in [*ly, *volants]): continue
            L.rev([(r-.2, -1.6), (r+.8, -1.6), (r+.8, 1.6), (r-.2, 1.6)], (u, y, zc), UX, 'fer_blanc' if iso else 'laiton', 8, False)
        for u in volants:
            if k < 2: _vanne(L, (u+k*36, y, zc), UX, F_, r*.8, 10+r*.5)
        if bouts: [_bride(L, (s*(a-r*2-6), y, zc), UX, r) for s in (-1, 1)]
        if iso and g.random() < .7: u = g.uniform(-a*.6, a*.6); L.rev([(r-.4, -14), (r+.9, -12), (r+.9, 12), (r-.4, 14)], (u, y, zc), UX, 'toile', 10, False)
    for i in range(n+1):
        u = -a+34+(l-68)*i/n; u += 40 if any(abs(u-c) < 30 for c in [*lyres, *volants]) else 0; L.boite(u-4, u+4, -y0+3, 1, z-12, z-4, 'fer_noir', '+y'); L.boite(u-3.4, u+3.4, -y0-1, -y0+4, z-12, zt+4, 'fer_noir'); L.boite(u-4, u+4, -y0+3, 1, zt-2, zt+4, 'fer_noir', '+y'); L.bosse(u-8, u+8, z-20, zt+12, 1.8, 'fonte', .7, .3)
        for zc, r in C: L.tube([(u, -y0-r-(r+.9)*math.sin(t), zc+(r+.9)*math.cos(t)) for t in np.linspace(-.35, math.pi+.35, 6)], 1.2, 'fer_noir', 4, bouts=True)
    L.fin(); return [M@V3((s*a, 2, C[0][0])) for s in (-1, 1)]

# ---------------- 4. toits
def bouquet_cheminees(p, hauteurs=(420., 340., 500., 280.), r=21., lacet=0., mitres=True, graine=0, fumee=2, detail=1):
    """bouquet de cheminées de tôle frettées ensemble : embase, viroles à brides, collets communs, haubans, mitres tournantes à cuillères. Rend les bouches"""
    M = _monde(p, lacet); L = Lot('Bouquet', M); g = _alea_(graine, *p); n = len(hauteurs); R0 = r*1.32/math.sin(math.pi/n) if n > 2 else r*1.3; C = [(R0*math.cos(2*math.pi*i/n+.4), R0*math.sin(2*math.pi*i/n+.4)) if n > 1 else (0, 0) for i in range(n)]; w = R0+r*1.7; L.boite(-w, w, -w, w, -4, 22, 'brique', '-z'); L.boite(-w-5, w+5, -w-5, w+5, 21, 28, 'fonte'); out = []
    for i, ((x, y), h) in enumerate(zip(C, hauteurs)):
        q = r*g.uniform(.78, 1.06); m = ['tole', 'fer_noir', 'tole_rouillee', 'zinc'][int(g.integers(0, 4))]; k = max(2, round(h/130)); o = (x, y, 0); L.rev([(q*1.4, 26), (q*1.4, 32), (q, 40)], o, UZ, 'fonte', 12, False); L.rev([(q, 38), (q*.97, h)], o, UZ, m, 12, False); [L.rev([(q-.3, z-2.6), (q*1.18, z-2.6), (q*1.18, z+2.6), (q-.3, z+2.6)], o, UZ, 'fer_noir', 12, False) for z in np.linspace(70, h-20, k)]; L.rev([(q*.99, h-9), (.1, h-9)], o, UZ, 'trou', 10, False); L.rev([(q*.95, h-3), (q*1.2, h-1), (q*1.2, h+4), (q*.92, h+5)], o, UZ, 'laiton_mat' if i == 0 else 'fer_noir', 12, False); out.append(M@V3((x, y, h+30)))
        if mitres and i % 2 == 0:
            T = Lot('Mitre_tournante', M); T.rev([(q*1.02, h+7), (q*1.15, h+9), (q*1.15, h+13), (q*.9, h+15), (q*.9, h+16)], o, UZ, 'zinc', 12); T.rev([(q*1.3, h+44), (q*1.2, h+47), (q*.3, h+58), (.2, h+66)], o, UZ, 'zinc', 12)
            for t in np.arange(6)*math.pi/3: A = Matrix.Translation((x, y, 0))@R1(t, 4, 'Z'); T.add('zinc', [(q*.8, -7, h+14), (q*1.25, 7, h+14), (q*1.25, 7, h+46), (q*.8, -7, h+46), (q*1.02, 6, h+14), (q*1.02, 6, h+46)], [(0,4,5,3), (4,1,2,5), (3,5,4,0), (5,2,1,4)], T=A)
            anime(T.fin(), M, (x, y, h), (0,0,1), 'tourne', .35+.3*g.random(), nom='mitre'); L.cyl((x, y, h-10), (x, y, h+46), 1.6, 'acier', 6); L.boite(x-q, x+q, y-1.4, y+1.4, h-8, h-4, 'fer_noir')
    for z in np.arange(120, sorted(hauteurs)[-2 if n > 1 else -1]-20, 170):
        D = [(x, y) for (x, y), h in zip(C, hauteurs) if h > z+8]
        if len(D) > 1: [L.barreau((*a, z), (*b, z), 7, 5, 'fer_noir', (0,0,1)) for a, b in zip(D, D[1:]+D[:1] if len(D) > 2 else D[1:])]
    zt = max(hauteurs)*.74; j = int(np.argmax(hauteurs)); [L.cyl((*C[j], zt), (s*(w+70), u*(w+70), 2), .7, 'acier', 4) for s in (-1, 1) for u in (-1, 1)]; [L.boite(s*(w+70)-6, s*(w+70)+6, u*(w+70)-6, u*(w+70)+6, -4, 6, 'fonte', '-z') for s in (-1, 1) for u in (-1, 1)]; L.col(-w, w, -w, w, 0, min(hauteurs)); L.fin()
    for q in out[:fumee]: vapeur(q, (0, 0, 1), 1.8, .42, 1.8, 'fumee')
    return out
def haute_cheminee(p, h=1800., r0=130., r1=78., socle=260., n=20, echelle_=True, graine=0, detail=1):
    """haute cheminée d'usine en brique : socle carré à table et porte de ramonage, fût tronconique cerclé de fer à tendeurs, couronne en encorbellement, échelle de crampons. Rend la bouche"""
    M = _monde(p); L = Lot('Haute_cheminee', M); g = _alea_(graine, *p); w = r0*1.16; rz = lambda z: r0+(r1-r0)*(z-socle)/(h-socle)
    P = [(-w, -w, 0), (w, -w, 0), (w, w, 0), (-w, w, 0)]; L.trajet(P, [(0, -20), (0, socle-20)], 'brique', True); L.trajet(P, [(-1, -20), (12, -20), (12, 40), (6, 48), (-1, 52)], 'pierre', True); L.trajet(P, [(-1, socle-44), (6, socle-40), (6, socle-28), (13, socle-22), (13, socle-8), (-w+r0*.9, socle+14)], 'pierre', True)
    for i in range(4): D = Matrix.Translation((0, 0, 0))@R1(i*math.pi/2, 4, 'Z'); L.suit([(-w*.68, 74), (w*.68, 74), (w*.68, socle-70), (-w*.68, socle-70)], [(0, -4), (4, -4), (4, 4), (0, 4)], 'brique', True, y=-w, T=D)
    L.bosse(-34, 34, 60, 142, 4, 'fonte', 1, -w); L.rev([(5, 0), (5, 5)], (20, -w-4, 100), -UY, 'laiton', 8); [L.boite(-40, -30, -w-6, -w+1, z-3, z+3, 'fer_noir') for z in (78, 124)]
    A = Matrix.Translation(V3(p)); zz = [socle-4, *np.linspace(socle, h-130, 4)[1:], h-128]; o_ = tour('Fut_cheminee', [(rz(z), z) for z in zz], A, 'brique', n); t = [(rz(h-130)-.5, h-132), (rz(h-130)+7, h-124), (rz(h-130)+7, h-108), (rz(h-130)+15, h-100), (rz(h-130)+15, h-78), (rz(h-130)+24, h-68), (rz(h-130)+24, h-34), (rz(h-130)+14, h-28)]; tour('Couronne_cheminee', t, A, 'brique', n); L.rev([(rz(h-130)+13, h-30), (rz(h-130)+20, h-26), (rz(h-130)+20, h-14), (r1*.72, h-2), (r1*.7, h-30)], (0,0,0), UZ, 'fonte', n, False); L.rev([(r1*.74, h-24), (.1, h-24)], (0,0,0), UZ, 'trou', n, False)
    for i in range(12): t = 2*math.pi*i/12; L.boite(rz(h-130)+5, rz(h-130)+17, -6, 6, h-122, h-80, 'refractaire', T=R1(t, 4, 'Z')) if detail else None
    for z in np.linspace(socle+70, h-170, max(3, round((h-socle)/150))): r = rz(z); L.rev([(r-1, z-4), (r+1.8, z-4), (r+1.6, z+4), (r-1.4, z+4)], (0,0,0), UZ, 'fer_noir', n, False); t = g.uniform(3.6, 5.8); u = V3((math.cos(t), math.sin(t), 0)); q = u*(r+3)+UZ*z; L.barreau(q-u.cross(UZ)*11, q+u.cross(UZ)*11, 5, 4, 'fonte', u); L.cyl(q-u.cross(UZ)*17+u*1, q+u.cross(UZ)*17+u*1, 1.4, 'acier', 6)
    if echelle_: [L.tube([(-13, -rz(z)+3, z), (-13, -rz(z)-14, z), (13, -rz(z)-14, z), (13, -rz(z)+3, z)], 1.1, 'fer_noir', 4) for z in np.arange(socle+20, h-140, 40 if detail else 80)]
    [L.rev([(1.2, -30), (1.2, 60), (.2, 90)], ((r1+16)*math.cos(t), (r1+16)*math.sin(t), h-20), UZ, 'cuivre', 5) for t in (.8, 3.9)]; L.col(-w, w, -w, w, 0, socle); L.col(-r0*.8, r0*.8, -r0*.8, r0*.8, socle, h); L.fin(); q = V3(p)+UZ*h; vapeur(q, (0, 0, 1), 4.5, 1.2, 2.4, 'fumee'); return q
def reservoir(p, l=300., r=80., h=190., lacet=0., mat='tole', graine=0, detail=1):
    """réservoir cylindrique riveté couché sur portique : viroles à clins, fonds bombés, trou de visite, dôme à soupape, niveau à verre, vidange, portiques en treillis contreventés. h : dessous du réservoir. Rend le piquage haut et la vidange"""
    M = _monde(p, lacet); L = Lot('Reservoir', M); a = l/2; zc = h+r; o = (0, 0, zc); n = 18; g = _alea_(graine, *p); k = max(2, round(l/90)); X = np.linspace(-a, a, k+1)
    for i, (u, v) in enumerate(zip(X, X[1:])): rr = r+(1. if i % 2 else 0); L.rev([(rr, u-(2 if i % 2 else 0)), (rr, v+(2 if i % 2 else 0))], o, UX, 'tole_rouillee' if g.random() < .22 else mat, n, False)
    for s in (-1, 1): L.rev([(r, a-1), (r*.94, a+r*.1), (r*.7, a+r*.24), (r*.36, a+r*.32), (.2, a+r*.34)], o, UX*s, mat, n, False)
    for u in X: [L.rivets([(u+d, r*1.01*math.cos(t), zc+r*1.01*math.sin(t))], (0, math.cos(t), math.sin(t)), 1.6, 'fer_noir', True) for t in np.arange(26 if detail else 14)*2*math.pi/(26 if detail else 14) for d in ((-3,) if u > 0 else (3,))]
    L.rev([(r*.26, r*.9), (r*.26, r*1.22), (r*.34, r*1.23), (r*.34, r*1.31), (r*.1, r*1.36)], (-a*.45, 0, zc), UZ, 'fonte', 12); [L.boulon((-a*.45+r*.3*math.cos(t), r*.3*math.sin(t), zc+r*1.31), UZ, 1.4, 'acier') for t in np.arange(6)*math.pi/3]; L.rev([(r*.2, r*.92), (r*.2, r*1.3), (r*.14, r*1.42), (3, r*1.5), (3, r*1.62)], (a*.4, 0, zc), UZ, 'cuivre', 12); L.barreau((a*.4-6, 0, zc+r*1.62), (a*.4+34, 0, zc+r*1.62), 2.4, 3, 'acier'); L.rev([(6, -4), (6, 4)], (a*.4+30, 0, zc+r*1.62), UX, 'fonte', 10)
    b = r*.78
    for s in (-1, 1):
        u = s*(a-r*.42); [L.boite(u-7, u+7, q*b-7, q*b+7, 0, zc-r*.5, 'fer_noir', '-z') for q in (-1, 1)]; [L.boite(u-12, u+12, q*b-12, q*b+12, -2, 5, 'fonte', '-z') for q in (-1, 1)]; L.boite(u-6, u+6, -b, b, h-26, h-12, 'fer_noir'); A = np.linspace(-2.45, -.69, 9); C = [(r*.98*math.cos(t), r*.98*math.sin(t)) for t in A]; L.prisme([(b, -r-14), (b, C[-1][1])]+C[::-1]+[(-b, C[0][1]), (-b, -r-14)], 10, 'fonte', base3((u-5, 0, zc), UY, UX), True)
        L.barreau((u, -b, 14), (u, b, h-28), 5, 1.4, 'fer_noir'); L.barreau((u, b, 14), (u, -b, h-28), 5, 1.4, 'fer_noir'); L.tube([(u+s*9, (r+1.4)*math.cos(t), zc+(r+1.4)*math.sin(t)) for t in np.linspace(-.7, math.pi+.7, 16)], 1.6, 'fer_noir', 5, bouts=True)
    for q in (-1, 1): e = a-r*.42; L.barreau((-e, q*b, h-22), (e, q*b, h-22), 6, 10, 'fer_noir'); L.barreau((-e, q*b, 14), (e, q*b, h-30), 5, 1.4, 'fer_noir', UY); L.barreau((e, q*b, 14), (-e, q*b, h-30), 5, 1.4, 'fer_noir', UY)
    y = -r-5; L.cyl((a*.7, y, zc-r*.5), (a*.7, y, zc+r*.5), 1.8, 'verre', 6); [L.boite(a*.7-2.6, a*.7+2.6, y-3, -r*.8, zc+q*r*.5-3, zc+q*r*.5+3, 'laiton') for q in (-1, 1)]; L.cyl((0, 0, h+3), (0, 0, 0), 5, 'fer_noir', 9); _vanne(L, (0, 0, max(60, h*.42)), UZ, -UY, 5); _bride(L, (0, 0, h-8), UZ, 5); L.col(-a, a, -r, r, h, h+2*r); [L.col(s*(a-r*.42)-9, s*(a-r*.42)+9, q*b-9, q*b+9, 0, h) for s in (-1, 1) for q in (-1, 1)]; L.fin(); return dict(haut=M@V3((a*.4, 0, zc+r*1.5)), vidange=M@V3((0, 0, 0)))
def gazometre(p, r=230., h=520., cuve=120., periode=90., n=10, detail=1):
    """petit gazomètre à guidage : cuve d'eau rivetée, cloche de tôle qui monte et descend, colonnes de fonte et deux ceintures en treillis, galets de guidage, conduite et vanne. Rend l'arrivée de gaz"""
    M = _monde(p); L = Lot('Gazometre', M); m = 2*n; L.rev([(r, -3), (r, cuve-6), (r+7, cuve-5), (r+7, cuve+1), (r-9, cuve+1), (r-9, cuve-9)], (0,0,0), UZ, 'tole', m, False); L.rev([(r-8, cuve-9), (.1, cuve-9)], (0,0,0), UZ, 'encre', m, False); _cercles(L, (0,0,0), UZ, r, (6, cuve*.5), 'fer_noir', m, 3, 2); Rg = r+16; T = [2*math.pi*i/n for i in range(n)]; P = [V3((Rg*math.cos(t), Rg*math.sin(t), 0)) for t in T]; co = (h-cuve)*.3; rb = r-16; hb = h*.55
    for q, t in zip(P, T): L.rev([(13, -3), (13, 6), (9, 9), (7, 20), (5.4, h*.5), (5.4, h-14), (9, h-8), (9, h), (4, h+3), (5, h+12), (.2, h+20)], q, UZ, 'fonte', 8); u = q.normalized(); L.boite(-2, 2, -2, 2, cuve*.5, h-10, 'acier', '-z+z', T=Matrix.Translation(q-u*6.4)@R1(t, 4, 'Z')); L.boite(-10, 6, -3, 3, cuve-20, cuve-8, 'fonte', T=Matrix.Translation(q-u*10)@R1(t, 4, 'Z'))
    for z in (h*.52, h-12):
        for a, b in zip(P, P[1:]+P[:1]): [L.barreau(a+UZ*(z+s*11), b+UZ*(z+s*11), 5, 4, 'fer_noir', bouts=False) for s in (-1, 1)]; c = a.lerp(b, .5); [L.barreau(a+UZ*(z-s*10), c+UZ*(z+s*10), 1.2, 3.4, 'fer_noir', bouts=False) for s in (1,)]; L.barreau(c+UZ*(z+10), b+UZ*(z-10), 1.2, 3.4, 'fer_noir', bouts=False)
    B = Lot('Cloche_gaz', M); z0 = cuve+co-20; zt = cuve+co+(h-cuve)*.34; B.rev([(rb, cuve-co-12), (rb, zt-6), (rb-3, zt), (rb*.7, zt+r*.09), (rb*.35, zt+r*.14), (.2, zt+r*.15)], (0,0,0), UZ, 'peinture_rouge', m, False); _cercles(B, (0,0,0), UZ, rb, np.linspace(cuve+4, zt-8, 4), 'fer_noir', m, 2.4, 1.4); B.rev([(10, zt+r*.14), (10, zt+r*.15+8), (3, zt+r*.15+12)], (0,0,0), UZ, 'laiton', 8)
    for t in T: A = R1(t, 4, 'Z'); B.boite(rb-3, r+2.4, -2.4, 2.4, zt-7, zt-2, 'fonte', T=A); B.rev([(4.6, -2), (4.6, 2)], A@V3((r+3.2, 0, zt-3)), A.to_3x3()@UY, 'bronze', 8); B.barreau(A@V3((rb-1, 0, zt-1)), A@V3((rb*.35, 0, zt+r*.145)), 5, 2, 'fer_noir', bouts=False)
    anime(B.fin(), M, (0, 0, zt), (0,0,1), 'glisse', 1/periode, co, 0., nom='cloche'); q = V3((0, -r-44, 0)); L.tube(coudes([(0, -r+4, 40), (0, -r-44, 40), (0, -r-44, -4)], 14), 9, 'fer_noir', 10, bouts=True); _vanne(L, (0, -r-24, 40), UY, UZ, 7); L.col(-r*.92, r*.92, -r*.92, r*.92, 0, h*.7); L.fin(); return M@q
def verriere_halle(x0, x1, y0, y1, z, fleche=170., pas=150., lanterneau=True, allumee=.55, mat='fonte', graine=0, detail=1):
    """verrière de halle en berceau, faîtage selon X : arcs de fonte ajourés, pannes, carreaux de verre armé, pignons rayonnants vitrés, lanterneau à lames d'aération, chéneaux. Des lueurs dessous selon allumee. Rend la cote du faîte"""
    L = Lot('Verriere_halle'); g = _alea_(graine, x0, y0, z); w = (y1-y0)/2; yc = (y0+y1)/2; Ra = (w*w+fleche**2)/(2*fleche); am = math.asin(min(1, w/Ra)); am = am if fleche <= w else math.pi-am; k = (6, 8, 10)[detail]; A = np.linspace(-am, am, k+1); C = lambda t, e=0.: ((Ra+e)*math.sin(t)+yc, z+fleche-Ra+(Ra+e)*math.cos(t)); n = max(1, round((x1-x0)/pas)); X = np.linspace(x0, x1, n+1); lw = 34 if lanterneau else 0
    for i, x in enumerate(X): q = [(x, *C(t)) for t in A]; V = [(x+u, *C(t, e)) for t in A for u, e in ((-3.4, 3), (3.4, 3), (3.4, -9), (-3.4, -9))]; m = len(A); L.add(mat, V, [(4*a+b, 4*a+(b+1) % 4, 4*a+4+(b+1) % 4, 4*a+4+b)[::-1] for a in range(m-1) for b in range(4)]); [L.rivets([(x, C(t, 3)[0], C(t, 3)[1])], (0, math.sin(t), math.cos(t)), 2, 'laiton_mat', True) for t in A[1:-1]] if detail else None
    for t in A: L.boite(x0, x1, -1.6, 1.6, -2, 2, mat, '-x+x', T=Matrix.Translation((0, *C(t)))@R1(-t, 4, 'X'))
    for a, b in zip(X, X[1:]):
        for t, u in zip(A, A[1:]):
            if lanterneau and max(abs(C(t)[0]-yc), abs(C(u)[0]-yc)) < lw: continue
            c = (a+b)/2; s = g.random(); mt = 'tole_rouillee' if s < .06 else 'vitre_sale'; P0, P1 = C(t, .6), C(u, .6); L.add(mt, [(a, *P0), (b, *P0), (b, *P1), (a, *P1)], [(0,1,2,3)]); L.barreau((c, *C(t, 1)), (c, *C(u, 1)), 2, 2, 'fer_noir', bouts=False); Q0, Q1 = C(t, -8), C(u, -8); L.add(('lueur', float(g.uniform(.05, .15))) if g.random() < allumee else 'trou', [(a, *Q0), (b, *Q0), (b, *Q1), (a, *Q1)], [(0,1,2,3)])
    for x, s in ((x0, -1), (x1, 1)):
        P = [(x+s*1, *C(t, -2)) for t in A]; L.add('vitre_sale', P, [tuple(range(len(P))) if s < 0 else tuple(range(len(P)-1, -1, -1))]); P = [(x-s*12, *C(t, -4)) for t in A]; L.add(('lueur', .1), P, [tuple(range(len(P))) if s < 0 else tuple(range(len(P)-1, -1, -1))]); [L.barreau((x+s*1.4, yc, z), (x+s*1.4, *C(t, -4)), 4, 3, mat, UX, False) for t in np.linspace(-am*.72, am*.72, 7)]; L.barreau((x+s*1, y0, z+1), (x+s*1, y1, z+1), 8, 10, mat); q = fleche*.42; L.tube([(x+s*1.6, yc+q*math.cos(t), z+q*math.sin(t)) for t in np.linspace(0, math.pi, 9)], 2, mat, 5)
    for y, s in ((y0, -1), (y1, 1)): L.boite(x0-6, x1+6, y-(12 if s < 0 else 4), y+(4 if s < 0 else 12), z-16, z+4, mat, '-z'); L.boite(x0, x1, *sorted((y+s*13, y+s*26)), z-10, z-7, 'zinc'); L.boite(x0, x1, *sorted((y+s*25, y+s*27)), z-10, z+3, 'zinc'); L.boite(x0, x1, *sorted((y+s*11, y+s*14)), z-10, z+3, 'zinc')
    zt = z+fleche
    if lanterneau:
        zb = C(lw/Ra)[1]-8
        for s in (-1, 1): [L.boite(x0+20, x1-20, *sorted((yc+s*(lw-3), yc+s*(lw+4))), zb+8+13*i, zb+10+13*i, 'zinc', T=None) for i in range(4)]; [L.boite(x-3, x+3, *sorted((yc+s*(lw-4), yc+s*(lw+2))), zb-4, zb+66, mat, '-z') for x in np.linspace(x0+22, x1-22, n+1)]; L.add('zinc', [(x0+10, yc+s*(lw+14), zb+62), (x1-10, yc+s*(lw+14), zb+62), (x1-10, yc, zb+88), (x0+10, yc, zb+88)], [(0,1,2,3) if s < 0 else (3,2,1,0)]); L.boite(x0+10, x1-10, *sorted((yc+s*(lw+11), yc+s*(lw+15))), zb+58, zb+64, 'zinc'); L.boite(x0+22, x1-22, *sorted((yc+s*(lw-8), yc+s*(lw-7))), zb, zb+64, 'trou')
        for x, s in ((x0+20, -1), (x1-20, 1)): L.add('zinc', [(x, yc-lw, zb-6), (x, yc+lw, zb-6), (x, yc+lw+4, zb+62), (x, yc, zb+86), (x, yc-lw-4, zb+62)], [(0,1,2,3,4)[::-1] if s < 0 else (0,1,2,3,4)])
        L.cyl((x0+4, yc, zb+88), (x1-4, yc, zb+88), 3.4, 'zinc', 7); zt = zb+91; vapeur(V3(((x0+x1)/2, yc, zb+60)), (0, 0, 1), 1.2, .5, .6)
    L.col(x0, x1, y0, y1, z-10, z+fleche*.5); L.fin(); return zt
def coupole(p, r=150., h=None, tambour=90., n=12, mat='cuivre', lanterne_=True, detail=1):
    """coupole de cuivre à côtes sur tambour percé d'œils-de-bœuf allumés : corniche, feuilles à joint debout, lucarnes d'aération, lanternon ventilé et épi à girouette. Rend le sommet"""
    M = _monde(p); L = Lot('Coupole', M); h = h or r*1.05; t = np.linspace(0, math.pi/2, 7 if detail else 5); q = [(r*math.cos(a), tambour+12+h*math.sin(a)) for a in t[:-1]]+[(r*.16, tambour+12+h*.99)]; m = n*2; L.rev([(r+2, -3), (r+2, 8), (r-4, 12), (r-4, tambour-14)], (0,0,0), UZ, 'pierre', m, False); L.rev([(r-5, tambour-16), (r+5, tambour-12), (r+5, tambour-4), (r+13, tambour+2), (r+13, tambour+8), (r-2, tambour+13)], (0,0,0), UZ, 'pierre', m, False); L.rev(q, (0,0,0), UZ, mat, m, False)
    for i in range(n):
        A = R1(2*math.pi*i/n, 4, 'Z'); L.tube([A@V3((a+.6, 0, z)) for a, z in q], 2.4, mat, 5); B = R1(2*math.pi*(i+.5)/n, 4, 'Z'); c = B@V3((r*math.cos(math.pi/m)-4, 0, tambour*.46)); d = B.to_3x3()@UX; e = min(24, tambour*.27, r*math.pi/n*.6)
        if i % 2 == 0: L.rev([(e, -2), (e+5, 1), (e+5, 5), (e, 6)], c, d, 'fonte', 14, False); L.rev([(e+5.3, 1.6), (.1, 1.6)], c, d, ('lueur', .16), 14, False); L.add('vitre_sale', [c+d*3+(repere((0,0,0), d)@V3(((e+5.3)*math.cos(a), (e+5.3)*math.sin(a), 0))) for a in np.arange(10)*math.pi/5], [tuple(range(10))]); [L.barreau(c+d*4-u*(e+3), c+d*4+u*(e+3), 2, 2, 'fer_noir', d) for u in (UZ, d.cross(UZ))]
        else: L.boite(-1, 4, -e*.8, e*.8, -tambour*.26, tambour*.26, 'fonte', '-x', T=B@Matrix.Translation((r*math.cos(math.pi/m)-5, 0, tambour*.46)))
    z = tambour+12+h*.97
    if lanterne_: a = r*.17; L.rev([(a*1.3, z), (a*1.3, z+6), (a, z+8), (a*.7, z+8)], (0,0,0), UZ, mat, 10); L.cyl((0, 0, z+6), (0, 0, z+a*2.2), a*.55, 'trou', 8); [L.boite(a*.82, a*1.05, -2.4, 2.4, z+6, z+a*2.1, 'laiton_mat', T=R1(k*math.pi/3, 4, 'Z')) for k in range(6)]; L.rev([(a*1.4, z+a*2), (a*1.4, z+a*2.2), (a*1.1, z+a*2.7), (a*.4, z+a*3.2), (2.4, z+a*3.5), (2, z+a*5), (3.6, z+a*5.2), (.3, z+a*6)], (0,0,0), UZ, mat, 10); z += a*6; vapeur(M@V3((a, 0, z-a*4.6)), (0, 0, 1), .8, .2, .6)
    L.col(-r*.9, r*.9, -r*.9, r*.9, 0, tambour+h*.6); L.fin(); return M@V3((0, 0, z))

# ---------------- 5. organes de façade
def horloge_tambours(Mx, x, z, valeur=417, rangs=4, r=34., l=30., tours=.04, sail=None, couleur='email_blanc', puissance=70., detail=1):
    """horloge ou compteur à tambours : cylindres d'émail à dix chiffres sur un même axe, dans une châsse de fonte à fronton, éclairés par deux abat-jour. Chaque tambour tourne dix fois moins vite que son voisin de droite, dont il est mené par le train de report logé dans le moyeu. tours : tambour des unités. x, z : centre. Rend l'encombrement"""
    s = sail or r*.72; y = -s+r*.75; a = (l+5)*rangs/2; M = dec(Mx, x, 0, z); L = Lot('Chasse_horloge', M); f = r*.62; txt = str(int(valeur)).zfill(rangs)[-rangs:]
    for q in (-1, 1): L.boite(min(q*a, q*(a+12)), max(q*a, q*(a+12)), y-r-8, 1, -r-14, r+14, 'fonte', '+y'); L.bosse(q*(a+6)-9, q*(a+6)+9, -r-20, r+20, 5, 'fonte', 1.4, y-r-7); L.rev([(8, 0), (8, 5), (4, 8)], (q*(a+12), y, 0), UX*q, 'laiton', 10); L.bande([(0, -r-70), (8, -r-66), (12, -r-46), (r*.9, -r-22), (r, -r-12), (0, -r-12)], q*(a+6)-6, q*(a+6)+6, 'fonte', y=1)
    L.boite(-a-1, a+1, y-r-8, 1, f, r+14, 'fonte', '+y-x+x'); L.boite(-a-1, a+1, y-r-8, 1, -r-14, -f, 'fonte', '+y-x+x'); L.bande([(-y+r+7, r+12), (-y+r+15, r+16), (-y+r+15, r+22), (-1, r+34)], -a-16, a+16, 'zinc'); L.boite(-a, a, -2, 1, -f-2, f+2, 'trou', '+y')
    for i in range(rangs+1): u = -a+(l+5)*i; L.boite(u-2.5, u+2.5, y-r-6, y-r*.2, -f-1, f+1, 'laiton_mat', '+y')
    P = [(-a-8, r+24), (a+8, r+24), (0, r+24+a*.42)]; L.prisme(P, 7, 'fonte', _FA@Matrix.Translation((0, 0, -y+r-6)), True); L.rev([(a*.13, 0), (a*.13, 3), (a*.09, 5)], (0, y-r-1, r+24+a*.15), -UY, 'laiton', 12); L.cyl((-a-12, y, 0), (a+12, y, 0), 5, 'acier_poli', 8)
    for q in ((-.5, .5) if rangs > 2 else (0,)): u = q*a; L.tube([(u, y-r-6, r+17), (u, y-r-26, r+26), (u, y-r-36, r+20)], 1.4, 'fer_noir', 5); L.rev([(3, 9), (9, 2), (13, -5), (12, -5.2), (2, 5)], (u, y-r-37, r+10), V3((0, -.35, 1)), 'peinture_verte', 12, False); archi._ampoule(L, (u, y-r-36, r+15), -UZ, 3); lampe(M@V3((u, y-r-40, r-2)), puissance, portee=6, groupe='signal')
    L.fin(); w = tours
    for k in range(rangs):
        u = a-(l+5)*(k+.5); T = Lot('Tambour', M); T.rev([(r-3, -l/2+.5), (r, -l/2+.5), (r, l/2-.5), (r-3, l/2-.5)], (u, y, 0), UX, couleur, 30, False); [T.rev([(r-2, q*(l/2-1)-.6), (4, q*(l/2-1)-.6), (4, q*(l/2-1)+.6), (r-2, q*(l/2-1)+.6)][::-1 if q < 0 else 1], (u, y, 0), UX, 'fonte', 20, False) for q in (-1, 1)]; O = T.fin(); c0 = int(txt[rangs-1-k]); Q = M@base3((u, y, 0), UX, -UY)
        for c in range(10): O.append(texte(str(c), Q@R1(math.radians(36*(c-c0)), 4, 'X')@Matrix.Translation((0, 0, r+.25)), r*.62, 'encre', .3))
        for o in O[-10:]: o.data.resolution_u = 1
        anime(O, M, (u, y, 0), UX, 'tourne', w, nom=f'tambour_{k}'); w /= 10
    ancre('interaction', M@V3((0, y-r-50, -z)), Mx.to_3x3()@-UY, action='lire_horloge'); return dict(pris=(x-a-20, x+a+20, z-r-70, z+r+24+a*.42))
def tubes_cartouches(Mx, x, z0, z1, n=7, ouverture=260., r=5.5, sail=16., mat='laiton_mat', graine=0, detail=1):
    """tubes à cartouches en éventail : n tubes montent d'un sas de rue, s'écartent en éventail et entrent dans le mur chacun à son guichet ; regards de verre où l'on voit la cartouche, brides, colliers, boîte d'aiguillage à leviers. Rend les entrées des tubes"""
    L = Lot('Tubes', dec(Mx, x)); g = _alea_(graine, x, z0); p = 2*r+3.4; y = -sail-r; out = []; a = (n-1)*p/2; L.boite(-a-r-10, a+r+10, y-r-10, 1, z0, z0+66, 'fonte', '+y'); L.bosse(-a-r-4, a+r+4, z0+8, z0+58, 2.4, 'peinture_rouge', .8, y-r-10); L.bande([(-y+r+8, z0+64), (-y+r+14, z0+66), (-y+r+14, z0+71), (-1, z0+80)], -a-r-13, a+r+13, 'laiton_mat'); zf = z0+(z1-z0)*.42
    for i in range(n):
        k = (i-(n-1)/2); u = k*p; v = k*ouverture/max(n-1, 1); zz = z1-(z1-zf)*.36*abs(k)/max((n-1)/2, 1); P = [(u, y, z0+60), (u, y, zf+abs(k)*6), (v, y, zf+abs(k)*6+abs(v-u)*.9+1), (v, y, zz), (v, 4, zz)]; P = P if abs(v-u) > 3 else [P[0], P[3], P[4]]; L.tube(coudes(P, r*2.6), r, mat if g.random() > .14 else 'cuivre', 9, bouts=True); zc = z0+116+(i % 3)*16
        L.cyl((u, y, zc-13), (u, y, zc+13), r+.7, 'verre', 9, False); [L.rev([(r+1.8, -1.6), (r+1.8, 1.6)], (u, y, zc+q*14), UZ, 'laiton', 9) for q in (-1, 1)]; L.cyl((u, y, zc-7), (u, y, zc+5), r+.3, 'peinture_rouge', 9); L.rev([(r*1.7, 0), (r*1.7, 3)], (v, -2.4, zz), UY, 'fonte', 9); L.rev([(r+1.7, -1.6), (r+1.7, 1.6)], (v, y, zz-r*4), UZ, 'laiton', 9)
        L.boite(u-1.2, u+1.2, y-r-19, y-r-9, z0+34, z0+37, 'acier'); L.rev([(2.6, -2), (3, 0), (2.6, 2)], (u, y-r-20, z0+35.5), UY, 'porcelaine', 7); out.append(Mx@V3((x+v, 0, zz)))
    for z in (z0+190, zf-12): L.boite(-a-r-4, a+r+4, y+r-1, y+r+3, z-3, z+3, 'fer_noir'); [L.boite(s*(a+r)-2, s*(a+r)+2, y+r+2, 1, z-3, z+3, 'fer_noir', '+y') for s in (-1, 1)]; [L.tube([((i-(n-1)/2)*p+(r+.8)*math.cos(t), y-(r+.8)*math.sin(t), z) for t in np.linspace(-.3, math.pi+.3, 6)], 1, 'fer_noir', 4) for i in range(n)]
    for f in (.55,):
        z = zf+abs((n-1)/2)*6+(ouverture/2-a)*.9+20; b = ouverture/2
        if z < z1-(z1-zf)*.36-30: L.boite(-b-r-3, b+r+3, y+r-1, y+r+3, z-3, z+3, 'fer_noir'); [L.boite(q-2, q+2, y+r+2, 1, z-3, z+3, 'fer_noir', '+y') for q in (-b, 0, b)]
    L.fin(); ancre('interaction', Mx@V3((x, y-r-12, z0+40)), Mx.to_3x3()@-UY, action='envoyer_cartouche'); return dict(entrees=out, pris=(x-ouverture/2-14, x+ouverture/2+14, z0, z1))
def bow_fonte(Mx, x, z, l=220., h=300., sail=88., niveaux=1, graine=0, allumee=.6, mat='fonte', dome=True, detail=1):
    """bow-window de fonte à écailles : oriel vitré de archi.bow_window, allèges couvertes d'écailles moulées, colonnettes, épis, petit dôme de cuivre à côtes. Les écailles se recouvrent comme des tuiles : une fendue se change seule. Rend le sommet"""
    bow_window(Mx, x, z, l, h, sail, niveaux, graine*2, allumee, mat); c = sail*.62; P = [(-l/2, 0), (-l/2+c, -sail), (l/2-c, -sail), (l/2, 0)]; M0 = dec(Mx, x, 0, z); g = _alea_(graine, x, z); L = Lot('Ecailles', M0); H = h*niveaux
    for k in range(niveaux):
        for a, b in zip(P, P[1:]):
            d = V3((b[0]-a[0], b[1]-a[1], 0)); e = d.length-12; T = pan(((a[0]+b[0])/2, (a[1]+b[1])/2, k*h), (d.y, -d.x, 0)); w = 15.; nc = max(2, round(e/w)); w = e/nc; hh = 15.; nr = 5
            for j in range(nr):
                m = nc-(j % 2)
                for i in range(m):
                    u = -e/2+(i+.5+(j % 2)*.5)*w; v = 82-j*hh; m_ = 'cuivre' if g.random() < .05 else 'peinture_verte' if (graine+j) % 3 else mat; q = [(u-w*.48, -2.4, v), (u+w*.48, -2.4, v), (u+w*.48, -4.6, v-hh*.6), (u+w*.27, -5.2, v-hh), (u, -5.4, v-hh*1.16), (u-w*.27, -5.2, v-hh), (u-w*.48, -4.6, v-hh*.6)]; L.add(m_, [T@V3(p) for p in q], [(0,6,5,4,3,2,1)])
    if dome:
        q = [(l*.5, H+6), (l*.47, H+l*.1), (l*.36, H+l*.2), (l*.18, H+l*.28), (4, H+l*.32)]; n = 14; V = []; F = []; t = np.linspace(math.pi, 2*math.pi, n+1); V = [(r*math.cos(a), r*math.sin(a)*sail/(l*.5)*1.02, zz) for r, zz in q for a in t]; F = [(i*(n+1)+j, i*(n+1)+j+1, (i+1)*(n+1)+j+1, (i+1)*(n+1)+j) for i in range(len(q)-1) for j in range(n)]; L.add('cuivre', V, F)
        for j in range(0, n+1, 2): L.tube([V[i*(n+1)+j] for i in range(len(q))], 1.8, 'cuivre', 4)
        L.boite(-l*.5, l*.5, -3, 2, H, H+l*.12, 'cuivre'); L.rev([(7, 0), (7, 4), (3, 8), (2, 22), (5, 26), (5, 30), (.3, 44)], (0, -4, H+l*.31), UZ, 'cuivre', 8)
    L.fin(); return M0@V3((0, 0, H+l*.31+44))
def portique_entree(Mx, x, l=300., h=360., sail=170., arc=60., graine=0, mat='fonte', lampe_=True, detail=1):
    """portique d'entrée en fonte et verre : quatre colonnes, arcs à écoinçons ajourés d'anneaux, chéneau, berceau vitré sur nervures, lanterne pendue. À poser devant une porte de l'axe. Rend la cote du faîte"""
    L = Lot('Portique', dec(Mx, x)); a = l/2; y0 = -sail; D = Mx.to_3x3(); hc = h-34
    for s in (-1, 1): colonne(Mx@V3((x+s*a, y0, 0)), hc, 8, mat, 0, n=12 if detail else 8); L.boite(s*a-8, s*a+8, -6, 1, 0, hc, mat, '+y-z'); L.bosse(s*a-11, s*a+11, 0, 34, 9, mat, 1.5); L.boite(s*a-5, s*a+5, y0-4, 0, hc-2, hc+16, mat); L.boite(s*a-7, s*a+7, y0-7, 0, hc+14, hc+22, mat); L.boite(s*a+(8 if s > 0 else -22), s*a+(22 if s > 0 else -8), y0-6, 0, hc+8, hc+11, 'zinc'); L.boite(s*(a+21)-1, s*(a+21)+1, y0-6, 0, hc+8, hc+22, 'zinc')
    L.boite(-a-6, a+6, y0-5, y0+5, hc-2, hc+16, mat); L.boite(-a-9, a+9, y0-8, y0+7, hc+14, hc+22, mat); L.cyl((0, y0-5, hc+7), (0, y0-9, hc+7), 6, 'laiton', 12)
    def ecoin(p, u, w):                                                    # arc de rive et anneaux dans l'angle colonne-poutre
        A = [p+u*(w*(1-math.cos(t)))-UZ*(w*(1-math.sin(t))) for t in np.linspace(0, 1.571, 6)]; L.tube([V3(q) for q in A], 2.4, mat, 5, bouts=True); c = p+u*w*.27-UZ*w*.27; k = w*.17; n_ = u.cross(UZ); [L.tube([c+(u*math.cos(t)+UZ*math.sin(t))*k*f for t in np.arange(8)*math.pi/4], 1.5, mat, 4, True) for f in (1.25,)]
    w = min(70, a*.5)
    for s in (-1, 1): ecoin(V3((s*(a-7), y0, hc-1)), UX*-s, w); ecoin(V3((s*a, y0+7, hc-1)), UY, w); ecoin(V3((s*a, -6, hc-1)), -UY, w)
    k = 8; Ra = (a*a+arc*arc)/(2*arc); am = math.asin(min(1, a/Ra)); C = lambda t, e=0.: ((Ra+e)*math.sin(t), hc+22+arc-Ra+(Ra+e)*math.cos(t)); A = np.linspace(-am, am, k+1); g = _alea_(graine, x, l); Y = np.linspace(y0-4, 0, 3)
    for y in Y: V = [(C(t, e)[0], y+u, C(t, e)[1]) for t in A for u, e in ((-2.6, 2), (2.6, 2), (2.6, -6), (-2.6, -6))]; L.add(mat, V, [(4*i+b, 4*i+(b+1) % 4, 4*i+4+(b+1) % 4, 4*i+4+b) for i in range(k) for b in range(4)]+[(3,2,1,0)])
    for t in A[1:-1]: p = C(t); L.boite(-1.2, 1.2, y0-3, 0, -1.4, 1.8, mat, '-y+y', T=Matrix.Translation((p[0], 0, p[1]))@R1(t, 4, 'Y'))
    for y, y2 in zip(Y, Y[1:]):
        for t, u in zip(A, A[1:]): p, q = C(t, .4), C(u, .4); L.add('tole_rouillee' if g.random() < .08 else 'vitre_sale', [(p[0], y, p[1]), (q[0], y, q[1]), (q[0], y2, q[1]), (p[0], y2, p[1])], [(0,1,2,3)])
    zt = hc+22+arc; [L.barreau((0, y0-4, hc+22), (C(t, -5)[0], y0-4, C(t, -5)[1]), 2.6, 2.6, mat, UY, False) for t in np.linspace(-am*.75, am*.75, 7)]; L.rev([(22, -1.5), (24, 0), (24, 3), (20, 4)], (0, y0-3, hc+22), -UY, 'laiton_mat', 14); L.rev([(4, 0), (6, 6), (2, 14), (3, 20), (.3, 34)], (0, y0-2, zt), UZ, 'laiton', 8)
    L.fin()
    if lampe_: archi.lanterne(Mx@V3((x, y0*.5, zt-3)), 62, 110)
    return zt
def gaine_saillie(Mx, x, z0, z1, l=90., sail=72., souffle=True, mat='tole', graine=0, detail=1):
    """gaine d'air vicié en saillie : caisson de tôle à cornières rivetées sur consoles, brides, trappes de ramonage, ouïes à lames, ventilateur sous grille en pied, coude et capot au-dessus du toit. Rend la bouche"""
    L = Lot('Gaine_saillie', dec(Mx, x)); g = _alea_(graine, x, z1); a = l/2; h = z1-z0; n = max(2, round(h/170)); Z = np.linspace(z0, z1, n+1)
    for i, (u, v) in enumerate(zip(Z, Z[1:])):
        L.boite(-a, a, -sail, 1, u, v, 'tole_rouillee' if g.random() < .25 else mat, '+y-z+z' if 0 < i < n-1 else '+y'); L.barreau((-a+5, -sail-.6, u+8), (a-5, -sail-.6, v-8), 4, 1.6, 'fer_noir', UY); L.barreau((a-5, -sail-.6, u+8), (-a+5, -sail-.6, v-8), 4, 1.6, 'fer_noir', UY) if i % 2 else None
        if i == n//2: L.bosse(-a*.62, a*.62, u+34, v-34, 4, 'fer_noir', .8, -sail); [L.rev([(3, 0), (3, 4), (1, 6)], (s*a*.5, -sail-4, w), -UY, 'laiton', 7) for s in (-1, 1) for w in (u+44, v-44)]; L.boite(-9, 9, -sail-10, -sail-7, (u+v)/2-1.4, (u+v)/2+1.4, 'laiton'); [L.boite(s*8-1.2, s*8+1.2, -sail-9, -sail-3, (u+v)/2-1.2, (u+v)/2+1.2, 'laiton') for s in (-1, 1)]
        elif i % 3 == 1: [L.boite(-a*.7, a*.7, -1.2, 9, -1, 1, mat, T=Matrix.Translation((0, -sail-6, w))@R1(math.radians(38), 4, 'X')) for w in np.linspace(u+40, v-40, 6)]; L.suit([(-a*.74, u+30), (a*.74, u+30), (a*.74, v-30), (-a*.74, v-30)], [(-2, 0), (5, 0), (5, 4), (-2, 4)], 'fer_noir', True, y=-sail)
    for i, z in enumerate(Z): L.trajet([(-a, 1, z), (-a, -sail, z), (a, -sail, z), (a, 1, z)], [(-1, -4), (4.5, -4), (4.5, 4), (-1, 4)], 'fer_noir', bouts=False); [L.boulon((u, -sail-4.5, z), -UY, 1.3, 'acier') for u in np.linspace(-a+6, a-6, 5)] if detail else None
    for s in (-1, 1):
        for y in (-sail,): L.boite(s*a-2, s*a+2, y-1.6, y+4, z0, z1, 'fer_noir', '-z+z'); L.couture((s*(a-1), -sail-1.6, z0+14), (s*(a-1), -sail-1.6, z1-14), 24, 1.2, 'fer_noir', fin=True) if detail else None
    if z0 > 60:
        for s in (-1, 1): L.bande([(-1, z0-sail*.9), (6, z0-sail*.88), (10, z0-sail*.6), (sail*.72, z0-14), (sail*.96, z0-9), (sail*.96, z0-2), (-1, z0-2)], s*(a-9)-4, s*(a-9)+4, 'fonte')
    rf = min(a*.74, sail*.62, 34); zf = z0+(Z[1]-Z[0])*.5; o = V3((0, -sail, zf)); L.rev([(rf, -4), (rf+5, 0), (rf+5, 9), (rf, 10)], o, -UY, 'fonte', 18, False); L.rev([(rf+1, .8), (.1, .8)], o, -UY, 'trou', 16, False); [L.tube([o+V3((k*rf*math.cos(t), -9.4, k*rf*math.sin(t))) for t in np.arange(12)*math.pi/6], .7, 'laiton_mat', 4, True) for k in (.36, .7)]; [L.barreau(o+V3((-rf*1.05*math.cos(t), -9.4, -rf*1.05*math.sin(t))), o+V3((rf*1.05*math.cos(t), -9.4, rf*1.05*math.sin(t))), 1, 1, 'laiton_mat', UY) for t in np.arange(4)*math.pi/4]
    H = Lot('Helice_gaine', dec(Mx, x)); [H.add('laiton_mat', [(3, -4, -2), (rf*.9, -9, -3), (rf*.9, 9, 3), (3, 4, 2)], [(0,1,2,3), (3,2,1,0)], T=repere(o-UY*4.6, -UY)@R1(k*math.pi/3, 4, 'Z')) for k in range(6)]; H.rev([(5, -4.5), (5.4, 2), (2, 4.6)], o-UY*4.6, -UY, 'fonte', 8); anime(H.fin(), dec(Mx, x), o, -UY, 'tourne', 1.1, nom='helice'); L.cyl(o, o-UY*10, 1.8, 'acier', 6)
    R_ = a*.8; L.rev([(a*.95, z1+3), (R_, z1+14), (R_, z1+46)], (0, -sail/2, 0), UZ, mat, 14, False); q = V3((0, -sail/2, z1+46)); L.tube([q-UZ*4, q+UZ*14, q+V3((0, -R_*.5, R_*.9+10)), q+V3((0, -R_*1.5, R_*1.1+14))], R_*.98, mat, 14); b = q+V3((0, -R_*1.5, R_*1.1+14)); d = V3((0, -1, .2)).normalized(); L.rev([(R_*.96, -2), (R_*1.18, 10), (R_*1.18, 14), (R_*.95, 12)], b, d, 'fer_noir', 14, False); L.rev([(R_*.98, .5), (.1, .5)], b, d, 'trou', 14, False); L.col(-a, a, -sail, 0, z0, z1); L.fin()
    if souffle: vapeur(Mx@V3((x, b.y-12, b.z)), Mx.to_3x3()@d, 1.8, .5, 1.3, 'suie' if graine % 2 else 'vapeur')
    return dict(bouche=Mx@V3((x, b.y, b.z)), pris=(x-a-5, x+a+5, z0-(sail*.9 if z0 > 60 else 0), z1))
def soufflet(Mx, x, z, l=130., prof=78., h=110., course=34., coups=.2, plis=7, graine=0, detail=1):
    """soufflet de ventilation adossé : sommier de fonte, plis de toile d'amiante cerclés qui s'écartent ensemble, plateau lesté, manivelle et bielle à cadre au-dessus, clapets de laiton et porte-vent qui entre dans le mur. z : dessous du sommier. Rend le porte-vent"""
    M = dec(Mx, x, 0, z); L = Lot('Soufflet', M); a = l/2; yc = -prof/2-8; am = course/2; zt = h+am+78; b = prof/2; L.boite(-a-6, a+6, yc-b-4, 1, -10, 4, 'fonte', '+y'); [L.bande([(-1, -70), (7, -68), (12, -50), (prof*.8, -16), (prof, -9), (-1, -9)], s*(a-10)-5, s*(a-10)+5, 'fonte') for s in (-1, 1)]
    for s in (-1, 1): L.boite(s*(a+10)-4, s*(a+10)+4, yc-4, yc+4, -8, zt+10, 'fer_noir'); L.boite(s*(a+6)-6, s*(a+6)+6, yc-6, yc+6, -10, 2, 'fonte'); [L.boite(s*(a+10)-3, s*(a+10)+3, yc+3, 1, w-4, w+4, 'fer_noir', '+y') for w in (h*.8, zt)]; _palier(L, (s*(a+10), yc, zt), UX, 3.6, 0)
    L.tube(coudes([(a*.5, yc-b*.2, -8), (a*.5, yc-b*.2, -44), (a*.5, 3, -44)], 14), 10, 'cuivre', 12, bouts=True); _bride(L, (a*.5, -10, -44), UY, 10); L.rev([(12, 0), (12, 3), (8, 6)], (-a*.4, yc, -10), -UZ, 'laiton', 12); L.col(-a-14, a+14, yc-b, 0, -10, zt); L.fin(); p0, p1 = 4., h
    for i in range(plis):
        f = (i+.5)/plis; zi = p0+(p1-p0)*f; hi = (p1-p0)/plis/2+am/plis+1.6; G = Lot('Pli', M); q = lambda e, w: [(-a-e, yc-b-e, w), (a+e, yc-b-e, w), (a+e, yc+b+e, w), (-a-e, yc+b+e, w)]; V = q(-9, zi-hi)+q(0, zi)+q(-9, zi+hi); G.add('toile', V, [(4*k+j, 4*k+(j+1) % 4, 4*k+4+(j+1) % 4, 4*k+4+j) for k in (0, 1) for j in range(4)]); [G.barreau(u, v, 2.4, 2.4, 'laiton_mat') for u, v in zip(q(.6, zi), q(.6, zi)[1:]+q(.6, zi)[:1])]; anime(G.fin(), M, (0, yc, zi), (0,0,1), 'glisse', coups, am*f, .5, nom='pli')
    T = Lot('Plateau_soufflet', M); T.boite(-a-1, a+1, yc-b-1, yc+b+1, h-4, h+5, 'peinture_verte'); [T.boite(s*a*.55-9, s*a*.55+9, yc-b*.6, yc+b*.6, h+4, h+17, 'fonte') for s in (-1, 1)]; T.boite(-3, 3, yc-3, yc+3, h+4, zt-6, 'acier_poli'); [T.boite(-3, 3, yc-am-9, yc+am+9, zt+k*7-2, zt+k*7+2, 'acier') for k in (-1, 1)]; [T.boite(-3, 3, yc+k*(am+8)-2, yc+k*(am+8)+2, zt-9, zt+9, 'acier') for k in (-1, 1)]; anime(T.fin(), M, (0, yc, h), (0,0,1), 'glisse', coups, am, .5, nom='plateau_soufflet')
    V = Lot('Arbre_soufflet', M); [V.cyl((s*(a+25), yc, zt), (s*4, yc, zt), 3.4, 'acier_poli', 8) for s in (-1, 1)]; [V.boite(min(s*4, s*9), max(s*4, s*9), yc-am-5, yc+5, zt-4.5, zt+4.5, 'acier') for s in (-1, 1)]; V.cyl((-6, yc-am, zt), (6, yc-am, zt), 3.2, 'acier_poli', 8); _jante(V, (a+20, yc, zt), UX, 30, 7, 5, 'fonte', 20); _rayons(V, (a+20, yc, zt), UX, 3, 27, 5, 5, 3, 'peinture_rouge'); anime(V.fin(), M, (0, yc, zt), UX, 'tourne', coups, nom='arbre_soufflet')
    return dict(porte_vent=M@V3((a*.5, 0, -44)), arbre=M@V3((a+20, yc, zt)), pris=(x-a-16, x+a+26, z-70, z+zt+32))

# ---------------- 6. composition
def pans_nus(l, h, baies=(), pris=(), limite=300., z=0., pas=30., haut=160.):
    """règle de la charte : cherche les pans de mur nus plus larges que limite. pris : rectangles (x0, x1, z0, z1) couverts par un organe. Une bande de moins de haut cm entre deux ouvertures ne compte pas. Rend [(x0, x1, z bas, z haut)], vide si la façade est bonne"""
    T = {}; Q = [(b['x']-b['l']/2, b['x']+b['l']/2, b['z'], b['z']+b['h']) for b in baies]+list(pris)
    for v in np.arange(z+pas, z+h-pas, pas):
        c = -l/2
        for a, b, *_ in sorted([q for q in Q if q[2] <= v <= q[3]])+[(l/2, l/2)]:
            if a-c > limite: T.setdefault((round(float(c)), round(float(a))), []).append(float(v))
            c = max(c, b)
    out = []
    for (a, b), v in T.items():
        for u in np.split(np.array(v), np.flatnonzero(np.diff(v) > pas*1.5)+1):
            if len(u)*pas >= haut: out.append((a, b, float(u[0]), float(u[-1])))
    return out
def motif_facade(Mx, l, niveaux=3, motif='FVPE', style='presses', graine=0, hn=360., rdc=420., arbre=True, tuyaux=True, onglets='', allumee=.45, interieur=None, z=0., ep=36., largeurs=None, detail=1):
    """façade-machine complète : murs, baies et organes composés pour qu'aucun pan nu ne dépasse 3 m. motif : une lettre par travée (240 à 480 cm conseillés) :
    F fenêtres variées, D fenêtres et bow-window de fonte, V volant derrière une baie de deux niveaux, E engrenages sous grille, P portique et porte P3, Q porte P4 et auvent de fonte, C condenseur, X échappement, G gaine en saillie, M monte-charge et recettes, N noria, T tubes à cartouches, H horloge à tambours, S soufflet.
    largeurs : poids des travées (V, M et P prennent davantage par défaut). arbre : arbre de transmission au-dessus du rez, relié aux travées E et S. tuyaux : faisceau calorifugé sous le premier. Rend dict(haut, mur, baies, organes, nus, x) ; nus doit être vide (un bandeau coupe un pan en hauteur)"""
    S = STYLES[style]; g = np.random.default_rng(graine*97+5); n = len(motif); W = np.array(largeurs or [dict(V=1.9, M=1.15, P=1.35, Q=1.2, T=1.2, H=1.1).get(c, 1.) for c in motif], float); W = W/W.sum()*l; X = np.cumsum(W)-W/2-l/2; H = [rdc]+[hn]*(niveaux-1); Z = [z+sum(H[:k]) for k in range(niveaux)]; ht = sum(H); top = z+ht; zs = z+90; B = []; F = []; org = {}; pris = []; za = z+rdc-38; apres = []; loges = []; verres = []
    def fen(x, k, w, genre=None):                                          # la taille et la forme changent d'un niveau à l'autre
        if w > 330: [fen(x+q*w/4, k, w/2+22, genre or 'arc') for q in (-1, 1)]; return
        t = genre or ('arc', 'deux', 'cintre', 'arc', 'rond')[int(g.integers(0, 5))]; b0 = Z[k]+(118 if k == 0 else 78); m = H[k]-(b0-Z[k])-(96 if k == 0 else 58); u = min(w-86, 150)
        if t == 'deux' and u > 118: [F.append((baie(x+s*(u/4+7), b0, u/2-10, min(m, 210), 'cintre'), (2, 4))) for s in (-1, 1)]
        elif t == 'rond': F.append((baie(x, b0+m/2-48, 96, 96, 'rond'), None))
        else: F.append((baie(x, b0+(0 if t == 'arc' else 6), u if t == 'arc' else u*.86, min(m, 214 if t == 'arc' else 236), t), (4, 5)))
    for i, (c, x, w) in enumerate(zip(motif, X, W)):
        reste = range(1, niveaux)
        if c == 'V':
            u = w-96; k2 = min(2, niveaux); hh = Z[k2-1]+H[k2-1]-z-92-(96 if k2 > 1 else 40); b = baie(x, z+92, u, min(hh, u*.5+380), 'cintre' if u*.5 < hh*.6 else 'arc', u*.22, verre='verre'); verres.append((b, w)); loges.append((x, w-60, b)); reste = range(k2, niveaux); org.setdefault('volant', []).append(x)
        elif c in 'FD': fen(x, 0, w, 'arc')
        elif c in 'PQ': B.append(('porte', baie_porte(x, 'P3' if c == 'P' else 'P4', 'arc', z, 40, fleche=18))); pris.append((x-w/2+30, x+w/2-30, z, z+rdc)) if c == 'P' else None
        elif c == 'E': pris.append((x-95, x+95, z+110, z+290))
        elif c == 'M': B.append(('porte', baie_porte(x, 'P3', 'droit', z)))
        elif c in 'CXGN': reste = ()
        elif c in 'TH': reste = range(3, niveaux) if c == 'T' else [k for k in reste if k != 1]
        for k in reste:
            if c == 'M': B.append(('recette', baie(x, Z[k], 118, 229, 'droit', passe=True, classe='P3', imposte=0.)))
            elif c == 'D' and k == 1: pris.append((x-w/2+20, x+w/2-20, Z[k]-90, Z[k]+hn))
            else: fen(x, k, w, 'arc' if c == 'V' else None)
        if c in 'CXN':                                                     # l'organe laisse deux fentes d'éclairage
            for k in range(niveaux): [F.append((baie(x+s*(w/2-46), Z[k]+(130 if k == 0 else 110), 42, 150, 'cintre'), (1, 4))) for s in (-1, 1)] if w > 210 and c == 'X' else None
    bs = [b for _, b in B]+[b for b, _ in F]+[b for b, _ in verres]; mur(Mx, l, ht, bs, S['mur'], ep, interieur, z=z, arcs=S['arcs'], appui=S['orne'], linteau='fer', detail=detail); soubassement(Mx, l, 84, 9, S['socle'], [b for b in bs if b['z'] < z+84], z, 2 if detail else 0, onglets)
    for k in range(1, niveaux): bandeau(Mx, l, Z[k]-16, S['orne'], 'larmier' if k == 1 else 'dents', [b for b in bs if b['z'] < Z[k]+16 and b['z']+b['h'] > Z[k]-18], onglets)
    bord = [-l/2]+list(np.cumsum(W)-l/2)
    for i, x in enumerate(bord): x = min(max(x, -l/2+24), l/2-24); pilastre(Mx, x, z, top, 44, 20, S['mur'], S['orne']); pris.append((x-22, x+22, z, top))
    haut = corniche(Mx, l, top-60, 46, 78, 'fonte' if style == 'fonderie' else 'brique', onglets); D = Mx.to_3x3()
    for b, p in F: (oeil_de_boeuf(Mx, b, int(g.integers(0, 999)), allumee, fond=interieur is None) if p is None else fenetre(Mx, b, p, graine=int(g.integers(0, 999)), allumee=allumee, detail=detail, fond=interieur is None))
    for j, (t, b) in enumerate(B): porte(Mx, b, 'fermee', ['peinture_verte', 'peinture_rouge', 'peinture_noire'][(j+graine) % 3], matricule=f'{4100+int(g.integers(0, 890))}' if t == 'porte' else '', graine=j+graine, detail=2 if t == 'porte' else 1, fond=interieur is None)
    for (b, w), (x, wl, _) in zip(verres, loges):
        verriere(Mx, b, (56, 66), graine=graine+3, fond=False, usure=.03, allumee=0); r = min((b['l']-10)/3, (b['h']-20)*.4, 210)
        if interieur is None: loge(Mx, x, b['z']+1, wl, b['h']+40, 260, ep-4)
        org['volant_infos'] = machine_a_volant(Mx, x-b['l']*.5+r*1.02+4, b['z']+1 if interieur is None else z, r, ep+92, r*.42, .42, 1, axe_z=r*1.05+18, detail=detail)
    menes = []
    for i, (c, x, w) in enumerate(zip(motif, X, W)):
        def note(o): org.setdefault(c, []).append(o); pris.append(o['pris']); return o
        if c == 'D' and niveaux > 1: bow_fonte(Mx, x, Z[1]+26, min(w-46, 230), hn-60, 92, 1, graine+i, allumee, detail=detail); org.setdefault('D', []).append(x)
        elif c == 'P': portique_entree(Mx, x, min(w-60, 300), min(rdc-40, 360), 150, 50, graine+i, detail=detail); org.setdefault('P', []).append(x)
        elif c == 'Q': archi.marquise(Mx, x, z+rdc-20, w-40, 130, graine=graine+i)
        elif c == 'E': note(train_mural(Mx, x, z+206, (18, 36, 20, 30) if w < 260 else (18, 42, 20, 34), (28., -62., 10.), .3, detail=detail)); menes.append(('E', x, i))
        elif c == 'C': note(condenseur(Mx, x, z+100, top-90, max(3, int((w-110)//44)), 13, 44, graine=graine+i, detail=detail))
        elif c == 'X': note(echappement(Mx, x, z, haut+170, 20, 78, graine=graine+i, detail=detail))
        elif c == 'G': note(gaine_saillie(Mx, x, z+110, haut+30, min(w-90, 130), 78, graine=graine+i, detail=detail))
        elif c == 'M': note(monte_charge(Mx, x, z+4, Z[-1], min(w-90, 170), 130, niveaux=Z[1:], detail=detail))
        elif c == 'N': menes.append(('N', x, note(noria(Mx, x, z+2, top-120, 62, l=min(w-110, 96), detail=detail))))
        elif c == 'T': note(tubes_cartouches(Mx, x, z+96, Z[min(2, niveaux-1)]+(hn-90 if niveaux > 2 else hn-110), 7, w-84, graine=graine+i, detail=detail))
        elif c == 'H': note(horloge_tambours(Mx, x, Z[1]+hn*.42 if niveaux > 1 else z+260, 417, 4, min(38, (w-110)/7), min(34, (w-110)/5), detail=detail))
        elif c == 'S': menes.append(('S', x, note(soufflet(Mx, x, z+104, min(w-90, 140), 78, 104, graine=graine+i, detail=detail))))
    libre = [not any(q[0]-6 < x < q[1]+6 and q[2] < za+30 and q[3] > za-40 for q in pris if q[1]-q[0] > 46) for x in bord]
    def troncons(zc, m, sauf=()):                                                   # segments de façade libres à la cote zc
        I = []; c = -l/2+26
        for a, b, *_ in sorted([q for q in pris if q not in sauf and q[2] < zc+m and q[3] > zc-m and q[1]-q[0] > 46]+[(b['x']-b['l']/2-20, b['x']+b['l']/2+20, 0, 0) for b in bs if b['z'] < zc+m and b['z']+b['h'] > zc-m])+[(l/2-26, l/2)]:
            if a-c > 200: I.append((c, a-8))
            c = max(c, b+8)
        return I
    if arbre:
        zb = za-14; w = .3; D3 = Mx.to_3x3()
        for a, b in troncons(zb, 34, [m[2]['pris'] for m in menes if m[0] in 'NS']):
            m = [q for q in menes if a+30 < q[1] < b-30]
            if not m: continue
            pl = []; R_ = Lot('Renvoi', Mx); R_.boite(b-15, b+3, -48, 1, zb-14, zb+14, 'fonte', '+y'); [R_.boulon((b-6+u, -48, zb+v), -UY, 1.6, 'laiton') for u in (-6, 6) for v in (-9, 9)]
            for t, x, o in m:
                if t == 'E': tr = next(q for q in org['E'] if q['pris'][0] < x < q['pris'][1]); R_.boite(x-13, x+13, -48, -18, zb-13, zb+13, 'fonte'); V_ = Lot('Arbre_vertical', Mx); V_.cyl((x, -21, tr['pris'][3]-14), (x, -21, zb-12), 2.6, 'acier_poli', 8); V_.rev([(5, -3), (5, 3)], (x, -21, (tr['pris'][3]+zb)/2-8), UZ, 'laiton', 8); anime(V_.fin(), Mx, (x, -21, zb), UZ, 'tourne', w, nom='arbre_vertical')      # renvoi à vis conique sous carter
                else: q = Mx.inverted()@o['arbre']; rb, v_ = (26, .14) if t == 'N' else (30, .2); xc = q.x+(3 if t == 'N' else 0); ra = rb*v_/w; pl.append((xc, ra)); courroie(Mx, xc, (-34, zb), ra+.7, (q.y, q.z), rb, 5)
            R_.fin(); arbre_transmission(Mx, a, b-4, zb, 34, w, pl, detail=detail); org.setdefault('arbre', []).append((a, b)); pris.append((a, b, zb-26, zb+34))
    if tuyaux and niveaux > 1:
        for a, b in troncons(Z[1]+34, 40): faisceau(Mx, b-a, Z[1]+14, (9., 6., 4.), [], [(b-a)*.2], (a+b)/2, 20, graine=graine, detail=detail); org.setdefault('faisceau', []).append((a, b)); pris.append((a, b, Z[1], Z[1]+70))
    return dict(haut=haut, mur=top, baies=bs, organes=org, nus=pans_nus(l, ht-60, bs, pris+[(-l/2, l/2, q-20, q+12) for q in Z[1:]], z=z+84), x=list(X), z=Z, pris=pris)

# ---------------- 7. volumes : casser la boîte
def _pan_toit(L, M, l, a, b, mat='zinc', pas=60., ep=4., graine=0):
    """pan de toit droit de la rive a au faîte b (y, z) sur la longueur l selon X de M : feuilles, joints debout, sous-face"""
    a, b = V3((0, *a)), V3((0, *b)); d = b-a; T = M@base3(a, UX, UX.cross(d.normalized())); S = d.length; n = max(1, round(l/pas)); g = _alea_(graine, l, S, a.z); X = np.linspace(-l/2, l/2, n+1)
    for u, v in zip(X, X[1:]): L.boite(u, v, 0, S, -ep, 0, 'tole_rouillee' if g.random() < .07 else mat, '-x+x', T=T)
    for u in X: L.boite(u-1.2, u+1.2, 0, S, -ep, 3.6, mat, '-z', T=T)
    return T, S
def halle(Mx, x, l, prof, h, fleche=200., genre='pignon', z=0., murs='gda', vitre=True, debord=55., style='presses', lanterneau=True, allumee=.5, graine=0, detail=1):
    """halle à ferme apparente, pignon sur rue : versants de zinc qui débordent, ferme de fer rivetée devant un tympan vitré, murs à pilastres et fenêtres, lanterneau à lames. genre : 'pignon' (deux versants) ou 'arc' (berceau). murs : côtés bâtis parmi g, d, a ; la façade avant, sous la ferme, reste à composer (motif_facade ou mur de hauteur h). x : axe, prof : profondeur, h : égout. Rend dict(faite, faces)"""
    M = dec(Mx, x, 0, z); a = l/2; S = STYLES[style]; arc = genre == 'arc'; Ra = (a*a+fleche**2)/(2*fleche); k = 10 if arc else 2; am = math.asin(min(1, a/Ra)); am = math.pi-am if fleche > a else am
    C = [(Ra*math.sin(t), h+fleche-Ra+Ra*math.cos(t)) for t in np.linspace(-am, am, k+1)] if arc else [(-a, h), (0, h+fleche), (a, h)]; L = Lot('Halle', M)
    for y, s in ((0, -1), (prof, 1)):                                       # tympans : cadre de brique, vitrage rayonnant
        P = [(u, y, w) for u, w in C]; v = vitre and s < 0; f = tuple(range(len(P))) if s > 0 else tuple(range(len(P)-1, -1, -1)); y2 = y+(16 if v else 0); L.add('vitre_sale' if v else S['mur'], [(u, y2, w) for u, _, w in P], [f])
        if v:
            L.add(('lueur', .1) if allumee else 'trou', [(u*.99, 26, h+(w-h)*.985) for u, _, w in P], [f]); n = max(4, round(l/75))
            for u in np.linspace(-a, a, n+1)[1:-1]: zt = float(np.interp(u, [q[0] for q in C], [q[1] for q in C])); L.boite(u-2, u+2, 11, 27, h-2, zt+1, 'fer_noir', '+y')
            for w in np.arange(h+60, h+fleche-20, 62): e = [float(np.interp(w, [C[i][1] for i in (range(k//2+1))], [C[i][0] for i in range(k//2+1)]))]; L.boite(e[0], -e[0], 12, 27, w-1.6, w+1.6, 'fer_noir', '+y-x+x')
            L.boite(-a, a, -6, 28, h-16, h+3, 'fer_noir')
        else: L.rev([(30, -3), (40, 0), (40, 7), (30, 9)], (0, y, h+fleche*.42), UY*s, S['orne'], 16, False); L.rev([(31, 1), (.1, 1)], (0, y, h+fleche*.42), UY*s, 'trou', 14, False)
    y0, y1 = -debord, prof+debord*.4; lt = y1-y0; Q = M@Matrix.Translation((0, (y0+y1)/2, 0))@R1(math.pi/2, 4, 'Z'); e = 1+34/a     # toit : axe des versants selon la profondeur
    if arc:
        for p, q in zip(C, C[1:]): _pan_toit(L, M.inverted()@Q@(R1(math.pi, 4, 'Z') if p[0]+q[0] > 0 else Matrix()), lt, *(((-abs(u), w+7) for u, w in ((p, q) if p[0]+q[0] < 0 else (q, p)))), pas=80, graine=graine)
    else: [_pan_toit(L, M.inverted()@Q@R1(r, 4, 'Z'), lt, (-a*e, h-fleche*(e-1)+7), (0, h+fleche+7), pas=70, graine=graine+i) for i, r in enumerate((0, math.pi))]
    L.cyl((0, y0-3, h+fleche+8), (0, y1+3, h+fleche+8), 7, 'zinc', 8)
    for y in (y0+9, y0+debord*.62):                                         # ferme apparente : arbalétriers, entrait, poinçon, contrefiches, goussets
        B = [V3((u, y, w-4)) for u, w in C]; [L.barreau(p, q, 9, 13, 'fer_noir', UZ) for p, q in zip(B, B[1:])]; L.barreau((-a, y, h-6), (a, y, h-6), 8, 9, 'fer_noir'); L.barreau((0, y, h-6), (0, y, h+fleche-3), 7, 7, 'fer_noir', UY); m = [(-.5, 0), (.5, 0)] if not arc else [(-.62, -.2), (.62, .2), (-.36, -.62), (.36, .62)]
        for u0, u1 in m+[(-.5, -.5), (.5, .5)]: zt = float(np.interp(u0*a, [q[0] for q in C], [q[1] for q in C])); L.barreau((u0*a, y, zt-4), (u1*a, y, h-6), 5, 5, 'fer_noir', UY)
        for u, w in ((-a+12, h), (a-12, h), (0, h+fleche-16), (0, h-4)): L.boite(u-17, u+17, y-7, y+7, w-14, w+10, 'fer_noir'); L.rivets([(u+i, y-7, w+j) for i in (-11, 0, 11) for j in (-9, 5)], -UY, 1.9, 'laiton_mat', True) if y < y0+20 else None
    for s in (-1, 1): L.bande([(-2, h-110), (7, h-106), (12, h-84), (debord*.8, h-24), (debord, h-15), (-2, h-15)], s*(a-14)-6, s*(a-14)+6, 'fonte'); [L.boite(s*(a-14)-4, s*(a-14)+4, q-4, q+4, h-18, h-4, 'fer_noir') for q in (y0+9, y0+debord*.62)]
    if lanterneau and prof > 300:
        zb = h+fleche*(.93 if arc else .86); w = l*.13; u0, u1 = prof*.18, prof*.82
        for s in (-1, 1): [L.boite(*sorted((s*(w-2), s*(w+5))), u0, u1, zb+8+13*i, zb+10+13*i, 'zinc') for i in range(4)]; L.boite(*sorted((s*(w-6), s*(w-4))), u0, u1, zb-26, zb+62, 'trou'); [L.boite(*sorted((s*(w-5), s*(w+3))), y-3, y+3, zb-26, zb+66, 'fonte', '-z') for y in np.linspace(u0+2, u1-2, max(2, round((u1-u0)/120))+1)]; L.boite(*sorted((0, s*(w+20))), u0-14, u1+14, -3, 0, 'zinc', T=Matrix.Translation((0, 0, zb+78))@R1(s*.3, 4, 'Y'))
        for y, s in ((u0, -1), (u1, 1)): L.boite(-w, w, *sorted((y, y+s*4)), zb-26, zb+66, 'zinc')
    L.col(-a, a, 0, prof, h, h+fleche*.55); L.fin(); F_ = dict(avant=(M, l), gauche=(M@pan((-a, prof/2, 0), (-1, 0, 0)), prof), droite=(M@pan((a, prof/2, 0), (1, 0, 0)), prof), arriere=(M@pan((0, prof, 0), (0, 1, 0)), l)); g = np.random.default_rng(graine+31)
    for c, nom in dict(g='gauche', d='droite', a='arriere').items():
        if c not in murs: continue
        q, w = F_[nom]; n = max(1, round(w/270)); X = [-w/2+w*(i+.5)/n for i in range(n)]; hb = min(h-190, 250); B = [baie(u, 100, min(140, w/n-90), hb, 'arc') for u in X] if hb > 90 else []; mur(q, w, h, B, S['mur'], 36, arcs=S['arcs'], linteau='fer', detail=detail, chants='h'); soubassement(q, w, 80, 8, S['socle'], B, onglets='gd'); [fenetre(q, b, (4, 5), graine=int(g.integers(0, 999)), allumee=allumee) for b in B]; [pilastre(q, min(max(-w/2+w*i/n, -w/2+22), w/2-22), 0, h-6, 40, 16, S['mur'], S['orne']) for i in range(n+1)]; archi.gouttiere(q, w, h-34, 34, 'zinc', graine=graine) if nom != 'arriere' and not arc else None
    return dict(faite=z+h+fleche+15, faces=F_)
def tourelle(p, r=150., h=900., genre='ronde', toit='cone', z0=0., niveaux=3, style='presses', lacet=0., allumee=.6, graine=0, detail=1):
    """tour ou tourelle : ronde ou carree (r = demi-côté), bandeaux, baies en fente qui grandissent vers le haut, couronne en encorbellement, toit 'cone' (flèche de zinc), 'coupole' (cuivre) ou 'plat' (crénelé de fonte, pour porter une citerne ou une horloge). z0 > 0 : tourelle d'angle portée par un cul-de-lampe de pierre, à placer sur l'arête d'un bâtiment. h : hauteur du fût. Rend le sommet du fût et la pointe"""
    M = _monde(p, lacet); S = STYLES[style]; L = Lot('Tourelle', M); zt = z0+h; g = np.random.default_rng(graine+7); H = [z0+h*i/niveaux for i in range(niveaux+1)]; n = 20; O = (0, 0, 0); ronde = genre == 'ronde'; top = V3((0, 0, zt)); hc = 70.
    if ronde:
        tour('Fut_tourelle', [(r, z0-2), (r, zt+4)], M, S['mur'], n); L.rev([(r-1, z0), (r+8, z0+3), (r+8, z0+(74 if z0 == 0 else 16)), (r-1, z0+(82 if z0 == 0 else 22))], O, UZ, S['socle'], n, False); [L.rev([(r-1, q-9), (r+5, q-7), (r+5, q+3), (r+9, q+6), (r+9, q+11), (r-1, q+16)], O, UZ, S['orne'], n, False) for q in H[1:-1]]
        L.rev([(r-1, zt-hc), (r+7, zt-hc+6), (r+7, zt-40), (r+18, zt-26), (r+18, zt-8), (r+26, zt-2), (r+26, zt+8), (r-10, zt+14)], O, UZ, S['orne'], n, False); [L.boite(r+4, r+16, -6, 6, zt-hc+8, zt-26, S['arcs'], '-x', T=R1(2*math.pi*i/14, 4, 'Z')) for i in range(14)]
        for k in range(niveaux):
            for i in range(6):
                t = 2*math.pi*(i+(k % 2)*.5)/6; w = min(26+k*5, r*.24); hh = min((H[1]-H[0])*(.4+.05*k), 190); zc = H[k]+(H[1]-H[0])*.24+(24 if k == 0 and z0 == 0 else 0); T = R1(t, 4, 'Z')@base3((r*.985, 0, zc), UY, UX); K = [(-w, 0), (w, 0), (w, hh)]+[(w*math.cos(a), hh+w*math.sin(a)) for a in np.linspace(.4, math.pi-.4, 5)]+[(-w, hh)]; e = [(u*(1+9/w), v+(9 if v > hh*.5 else -9)) for u, v in K]
                L.add(('lueur', float(g.uniform(.07, .17))) if g.random() < allumee else 'trou', [(u*1.05, v, 1.6) for u, v in K], [tuple(range(len(K)))], T=T); L.add('vitre_sale', [(u*1.05, v, 3.4) for u, v in K], [tuple(range(len(K)))], T=T); m = len(K); V = [(*q, z_) for P, z_ in ((e, -6), (e, 8), (K, 8), (K, -2)) for q in P]; L.add(S['arcs'] if S['arcs'] != 'brique' else 'refractaire', V, [(a*m+j, a*m+(j+1) % m, a*m+m+(j+1) % m, a*m+m+j) for a in range(3) for j in range(m)], T=T); L.boite(-w-13, w+13, -13, -3, -4, 13, S['orne'], T=T); L.boite(-1.3, 1.3, -1, hh+w, 1, 5, 'fer_noir', T=T); [L.boite(-w, w, v-1.1, v+1.1, 1, 5, 'fer_noir', T=T) for v in np.linspace(0, hh, 4)[1:]]
        if z0: L.rev([(4, z0-r*1.35), (12, z0-r*1.3), (r*.34, z0-r*1.02), (r*.4, z0-r*.92), (r*.62, z0-r*.62), (r*.7, z0-r*.5), (r*.9, z0-r*.2), (r+3, z0-6), (r+3, z0+4)], O, UZ, S['orne'], n)
    else:
        for i in range(4):
            q = M@R1(i*math.pi/2, 4, 'Z')@pan((0, -r, 0)); nb = 1 if r < 170 else 2; B = [baie(((j-(nb-1)/2)*r*.9), H[k]+(H[1]-H[0])*.22+(30 if k == 0 and z0 == 0 else 0), min(56+k*14, r*1.1/nb), min((H[1]-H[0])*.55, 230), 'cintre', prof=29) for k in range(niveaux) for j in range(nb)]; mur(q, 2*r, h, B, S['mur'], 30, z=z0, arcs=S['arcs'], detail=detail, chants='h'); [fenetre(q, b, (3, 5), graine=int(g.integers(0, 999)), allumee=allumee) for b in B]; [archi.chaine_angle(q, 2*r, z0+(84 if z0 == 0 else 6), zt-hc, c, S['orne']) for c in 'gd']; soubassement(q, 2*r, 80, 9, S['socle'], B, z0, onglets='gd') if z0 == 0 else None; [bandeau(q, 2*r, u-10, S['orne'], 'larmier', B, 'gd') for u in H[1:-1]]; corniche(q, 2*r, zt-hc, 34, hc, 'brique', 'gd', pas=r)
            if z0: [L.bande([(-r*.9, z0-r*.95), (-r*.6, z0-r*.8), (-r*.2, z0-r*.25), (6, z0-10), (6, z0+2), (-r*.9, z0+2)], u-9, u+9, 'fonte', y=-r, T=R1(i*math.pi/2, 4, 'Z')) for u in (-r*.7, r*.7)]
        if z0: L.boite(-r, r, -r, r, z0-6, z0+3, S['orne'])
    e = r+(23 if ronde else 30); f = r*(2.6 if toit == 'cone' else 1); m = n if ronde else 4; A = M if ronde else M@R1(math.pi/4, 4, 'Z'); K = Lot('Toit_tourelle', A); c = 1 if ronde else math.sqrt(2); zb = zt+(12 if ronde else 6)
    if toit == 'cone':
        K.rev([(e*c, zb-5), (e*c, zb), (r*.8*c, zb+f*.2), (r*.36*c, zb+f*.62), (5*c, zb+f)], O, UZ, 'zinc', m); [K.tube([(q*math.cos(t), q*math.sin(t), w+.6) for q, w in ((e*c, zb), (r*.8*c, zb+f*.2), (r*.36*c, zb+f*.62), (5*c, zb+f))], 2.2, 'zinc', 4) for t in np.arange(m if not ronde else 10)*2*math.pi/(m if not ronde else 10)]; K.rev([(8, zb+f-8), (11, zb+f), (8, zb+f+8), (3, zb+f+14), (2.4, zb+f+56), (6, zb+f+62), (6, zb+f+68), (.4, zb+f+110)], O, UZ, 'cuivre', 8); top = V3((0, 0, zb+f+110)); D = r*.8*(math.cos(math.pi/m) if not ronde else 1)
        for i in range(4): B_ = Lot('Lucarne_toit', M@R1(i*math.pi/2, 4, 'Z')); q = zb+f*.17; B_.boite(-17, 17, -D-10, -D*.4, q-8, q+44, 'zinc', '+y'); B_.boite(-11, 11, -D-11.4, -D-8, q, q+36, 'trou'); [B_.boite(-12, 12, -D-14, -D-9, q+4+8*j, q+6+8*j, 'zinc') for j in range(4)]; B_.add('zinc', [(-23, -D-17, q+42), (23, -D-17, q+42), (0, -D-17, q+66), (-23, -D*.3, q+42), (23, -D*.3, q+42), (0, -D*.3, q+66)], [(0,1,2), (1,4,5,2), (3,0,2,5)]); B_.fin()
    elif toit == 'coupole': top = coupole(M@V3((0, 0, zb-4)), r*.92, tambour=46, n=10)-V3(p)
    else: K.rev([(e*c, zb-3), (.1, zb+3)], O, UZ, 'bitume', m, False); garde_corps([M@V3(((r+8)*c*math.cos(t), (r+8)*c*math.sin(t), zb-2)) for t in (np.arange(8 if ronde else 4)*2*math.pi/(8 if ronde else 4)+(0 if ronde else math.pi/4))], 100, 140, 'fonte', 'croix', ferme=True, col=False); top = V3((0, 0, zb))
    K.fin(); L.col(-r*.86, r*.86, -r*.86, r*.86, z0, zt) if ronde else None; L.fin(); return dict(fut=M@V3((0, 0, zt)), pointe=V3(p)+top if toit == 'coupole' else M@top)
def encorbellement(Mx, x, z, l=420., h=300., sail=110., baies='FFF', style='presses', mat=None, toit=True, graine=0, allumee=.5, detail=1):
    """étage en encorbellement sur consoles de fonte : plancher sur solives, trois faces de brique, de tôle ou de fonte, fenêtres dont un hublot, toit de zinc en appentis, tirants ancrés dans le mur. baies : une lettre par travée, F fenêtre, O œil-de-bœuf, . plein. Le mur porteur derrière doit exister. Rend dict(faces, dessus)"""
    S = STYLES[style]; mat = mat or S['mur']; M = dec(Mx, x, 0, z); a = l/2; L = Lot('Encorbellement', M); L.boite(-a-5, a+5, -sail-5, 2, -14, 0, 'fer_noir', '+y'); L.trajet([(-a, 1, 0), (-a, -sail, 0), (a, -sail, 0), (a, 1, 0)], [(4, -16), (11, -14), (11, -4), (5, 2), (0, 5)], S['orne'], bouts=False); n = max(2, round(l/170)+1); Q = np.linspace(-a+14, a-14, n)
    for u in Q: L.bande([(-2, -sail*1.25), (9, -sail*1.22), (13, -sail*.98), (sail*.42, -sail*.42), (sail*.86, -28), (sail+2, -22), (sail+2, -13), (-2, -13)], u-7, u+7, 'fonte'); L.rev([(sail*.15, -9), (sail*.15+3, -8), (sail*.15+3, 8), (sail*.15, 9)], (u, -sail*.3, -sail*.38), UX, 'fonte', 12, False); L.bosse(u-13, u+13, -sail*1.25-12, -sail*.98, 3, 'fonte', 1); L.boulon((u, -3, -sail*1.25-3), -UY, 2.6, 'acier'); L.boulon((u, -sail-11, -9), -UY, 2.4, 'laiton')
    for u in np.arange(-a+40, a-20, 60): L.boite(u-4, u+4, -sail, 1, -24, -13, 'fer_noir', '+y+z')
    F_ = [(M@pan((0, -sail, 0)), l, baies), (M@pan((-a, -sail/2, 0), (-1, 0, 0)), sail, 'F' if sail > 95 else '.'), (M@pan((a, -sail/2, 0), (1, 0, 0)), sail, 'F' if sail > 95 else '.')]; g = np.random.default_rng(graine+3)
    for i, (q, w, t) in enumerate(F_):
        c = w/len(t); B = [baie(-w/2+c*(j+.5), 78, min(c-44, 130), h-78-62, 'arc') if m == 'F' else baie(-w/2+c*(j+.5), h*.42, 74, 74, 'rond') for j, m in enumerate(t) if m != '.']; mur(q, w, h, B, mat, 20, arcs=S['arcs'] if mat == 'brique' else None, appui=S['orne'] if mat == 'brique' else 'fer_noir', detail=detail, chants='h')
        for b in B: oeil_de_boeuf(q, dict(b, prof=19), graine, allumee, retrait=9) if b['genre'] == 'rond' else fenetre(q, dict(b, prof=19), (3 if w > 150 else 2, 4), retrait=9, graine=int(g.integers(0, 999)), allumee=allumee)
        bandeau(q, w, h-26, S['orne'], 'larmier', (), 'gd' if i == 0 else 'd' if i == 1 else 'g')
    if toit: e = sail*.62; _pan_toit(L, Matrix(), l+36, (-sail-26, h-4), (2, h+e), graine=graine); [L.add(mat, [(s*a, -sail, h-2), (s*a, 1, h-2), (s*a, 1, h+e-6)], [(0,1,2) if s > 0 else (2,1,0)]) for s in (-1, 1)]; L.bande([(-1, h+e-6), (5, h+e-4), (5, h+e+14), (-1, h+e+18)], -a-20, a+20, 'zinc'); archi.gouttiere(M, l+36, h-12, sail+16, 'zinc', graine=graine)
    else: L.boite(-a-2, a+2, -sail-2, 1, h-3, h+1, 'zinc')
    for u in (Q[0], Q[-1]): L.cyl((u, -sail-3, 24), (u, -sail-7, 24), 2, 'acier', 6); L.bosse(u-9, u+9, 14, 34, 3, 'fonte', 1, -sail)
    L.col(-a, a, -sail, 0, -14, h); L.fin(); return dict(faces=[(q, w) for q, w, _ in F_], dessus=z+h+(sail*.62 if toit else 0), pris=(x-a-8, x+a+8, z-sail*1.25, z+h+sail*.62))
def corps_retrait(Mx, l, z, recul=240., pente=34., x=0., chassis=2, onglets='', graine=0, detail=1):
    """corps en retrait : toit de zinc en appentis qui monte de la façade basse (cote z, dessus de sa corniche) jusqu'au mur du corps haut posé recul en arrière, avec solin, chéneau, joues de brique, châssis à tabatière. Rend le repère de la façade haute (x au milieu, z = 0 à la cote z) et la hauteur h du raccord : y poser facade(...) ou motif_facade(...) et garder les baies au-dessus de h"""
    M = dec(Mx, x, 0, z); L = Lot('Raccord', M); h = recul*math.tan(math.radians(pente)); a = l/2; T, S = _pan_toit(L, Matrix(), l, (-6, 6), (recul+3, 6+(recul+9)*math.tan(math.radians(pente))), graine=graine); L.boite(-a, a, -4, 10, -8, 8, 'zinc', '-z')
    for s in (-1, 1): L.add('brique', [(s*(a-1), 0, -6), (s*(a-1), recul+4, -6), (s*(a-1), recul+4, h+5), (s*(a-1), 0, 5)], [(0,1,2,3) if s > 0 else (3,2,1,0)]); L.barreau((s*(a-3), -6, 9), (s*(a-3), recul+2, h+12), 12, 7, 'zinc')
    L.boite(-a, a, recul-5, recul+2, h-4, h+26, 'zinc'); L.boite(-a, a, recul-7, recul+2, h+23, h+27, 'laiton_mat', '-x+x'); g = _alea_(graine, l, z)
    for i in range(chassis):
        u = -a+l*(i+.5)/chassis+g.uniform(-20, 20); y = S*.4; A = T; L.boite(u-34, u+34, y-42, y+42, -3, 13, 'fer_noir', '-z', T=A); L.boite(u-29, u+29, y-37, y+37, 12, 13.6, ('lueur', .14) if i % 2 == graine % 2 else 'trou', '-z', T=A); L.boite(u-31, u+31, y-39, y+39, 13, 15, 'vitre_sale', '-z', T=A); [L.boite(u+q-1.2, u+q+1.2, y-40, y+40, 12.4, 16.5, 'fer_noir', '-z', T=A) for q in (-30, 0, 30)]
    L.col(-a, a, -4, recul, -8, 6); L.c.append(([(u, v, w) for u in (-S/2, S/2) for v in (-a, a) for w in (-6, 0)], T@base3((0, S/2, 0), UY, UZ))); L.fin(); return dec(Mx, x, recul, z), h
