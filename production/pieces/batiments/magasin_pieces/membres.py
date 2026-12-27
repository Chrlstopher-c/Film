"""Membres repris du Magasin des Pièces : bras, jambes, têtes, torses, colosse. Géométrie légère, chaque exemplaire diffère (matière, manque, greffe).
Un membre pend par le haut : son origine est l'oeil du crochet, il descend vers -Z. `T` place et tourne l'exemplaire."""
from base import *
from archi import Lot
import archi
PEAUX = ('laiton_mat', 'fer_noir', 'peinture_verte', 'tole', 'peinture_rouge', 'cuivre', 'peinture_creme', 'tole_rouillee', 'fonte', 'email_blanc')
def _r(L, prof, o, d, mat, n=10, bouts=True, T=None): L.rev(prof[::-1] if prof[-1][1] < prof[0][1] else prof, o, d, mat, n, bouts, T)     # profil toujours du bas vers le haut
def pose(p, lacet=0., e=1.): return Matrix.Translation(V3(p))@Matrix.Rotation(math.radians(lacet), 4, 'Z')@Matrix.Scale(e, 4)
def _cy(L, T, a, b, r, mat, n=6, r2=None, bouts=True): a, b = V3(a), V3(b); _r(L, [(r, 0), (r if r2 is None else r2, (b-a).length)], a, b-a, mat, n, bouts, T)
def _bx(L, T, a, b, w, e, mat, haut=UX, bouts=True): a, b = V3(a), V3(b); d = b-a; h = V3(haut) if abs(d.normalized().dot(V3(haut))) < .97 else UY; L.boite(0, d.length, -w/2, w/2, -e/2, e/2, mat, '' if bouts else '-x', T=T@archi.base3(a, d, h))
def _crochet(L, T, h=16., plomb=True):
    _cy(L, T, (0,0,2), (0,0,-h), .8, 'acier', 5)
    if plomb: L.boite(3, 3.5, -3.6, 3.6, -h-13, -h-2, 'fer_blanc', T=T); _cy(L, T, (0,0,-h+4), (3.2,0,-h-2.5), .25, 'acier', 3); _r(L, [(1.5, 0), (1.5, .9)], (3.4, 0, -h-14), UX, 'fonte', 6, True, T)
def _loin(L, T, g, k, pend=True):
    """bras, jambe ou tête des fonds de salle : mêmes articulations, deux fois moins de facettes"""
    m, m2 = [str(x) for x in g.choice(PEAUX, 2, replace=False)]; O = (0,0,0); _cy(L, T, (0,0,2 if pend else -11), (0,0,-17), 2.2 if k == 't' else .9, 'acier', 3, bouts=False)
    if k != 't' and g.random() < .7: L.boite(.4, 1.2, -3.8, 3.8, -13.5, -2, 'fer_blanc', T=T)
    if k == 'b':
        q = V3((0, 0, -58)); d = V3((g.uniform(.05, .3), 0, -1)).normalized(); _r(L, [(4, -15), (10, -23), (5, -34)], O, UZ, m, 6, True, T); _r(L, [(5, -33), (7.2, -42), (4.4, -56)], O, UZ, m, 5, False, T); _cy(L, T, (0, -6, -58), (0, 6, -58), 5.2, 'bronze', 6); _r(L, [(3.6, 3), (5.6, 11), (3.2, 29)], q, d, m2, 5, False, T); _cy(L, T, (-7, 0, -40), q+d*22-UX*4, 1.4, 'acier_poli', 3, bouts=False)
        w = q+d*29; _bx(L, T, w-d*1, w+d*10, 8, 3.4, 'fer_noir', UX); [_bx(L, T, w+d*9+UY*u, w+d*g.uniform(15, 20)+UY*u+UX*3, 3.4, 1.9, 'laiton_mat', UX) for u in (-2.2, 2.2)]; _bx(L, T, w+d*3+UY*4, w+d*11+UY*7.4+UX*2, 1.9, 1.9, 'laiton_mat', UX)
    elif k == 'j':
        c = g.uniform(1, 6); _r(L, [(3, -15), (8, -22), (6, -29)], O, UZ, 'fonte', 6, True, T); _r(L, [(6.4, -28), (9.3, -40), (6, -64)], O, UZ, m, 6, False, T); _cy(L, T, (-8, 0, -68), (8, 0, -68), 6.8, 'laiton_mat', 7); _r(L, [(5, 0), (6.6, 10), (3.6, 40)], (0, 0, -72), (0, c*.02, -1), m2, 5, False, T); _cy(L, T, (0, 7, -58), (0, 5+c, -106), 1.2, 'acier_poli', 3, bouts=False); _cy(L, T, (-6, c, -111), (6, c, -111), 3.8, 'bronze', 5); L.boite(-6, 6, c-18, c+9, -123, -114, m2 if g.random() < .4 else 'fonte', T=T)
    else:
        h = -14.; _r(L, [(2, h+1), (7.6, h-2), (11, h-13)], O, UZ, m, 8, False, T); _r(L, [(11.2, h-17.4), (11.9, h-15), (11.2, h-12.6)], O, UZ, 'laiton_mat', 8, False, T); _r(L, [(6, h-36), (10, h-25), (10.8, h-17)], O, UZ, m2, 8, True, T); L.boite(-3.4, 3.4, -10.2, -7, h-28, h-22.6, 'fer_noir', T=T)
        for u in ((-4.6, 4.6) if g.random() < .5 else (0,)): r = 3.4 if u else 4.8; _r(L, [(r, 0), (r*1.1, 4)], (u, -9.4, h-15), -UY, 'laiton', 7, False, T); _r(L, [(r*1.14, 3), (.1, 3.2)], (u, -9.4, h-15), -UY, 'encre' if g.random() < .7 else 'verre_ambre', 7, False, T)
def bras(L, T, g, fin=1):
    """bras entier de 104 cm : coiffe d'épaule, bielle, coude à rotule de bronze, vérin, poignet de laiton, doigts ou pince"""
    if not fin: return _loin(L, T, g, 'b')
    n = 7 if fin else 5; m, m2 = [str(x) for x in g.choice(PEAUX, 2, replace=False)]; nu = g.random() < .2; c = g.uniform(.05, .3); s = 1 if g.random() < .5 else -1; _crochet(L, T)
    _r(L, [(3, -15), (8.5, -18), (10.5, -25), (9, -32), (5, -34)], (0,0,0), UZ, m, n+2, True, T); _r(L, [(4.5, -6.6), (4.5, 6.6)], (0, 0, -25), UX*s+UY*.001, 'bronze', n, True, T)
    if nu: _cy(L, T, (-2.6,0,-33), (-2.6,0,-56), 1.5, 'acier', 5); _cy(L, T, (3,0,-33), (3,0,-56), 2.6, 'cuivre', 6)
    else: _r(L, [(5.4, -33), (7.2, -38), (6.8, -46), (4.6, -55)], (0,0,0), UZ, m, n, True, T); _r(L, [(7.4, -41), (7.6, -39.4), (7.4, -37.8)], (0,0,0), UZ, 'laiton', n, False, T)
    _r(L, [(5.6, -6.6), (5.6, 6.6)], (0, 0, -58), UY, 'bronze', n, True, T); d = V3((c, 0, -1)).normalized(); q = V3((0,0,-58))
    _r(L, [(3.4, 4), (5.6, 8), (5.4, 16), (3.2, 27)], q, d, m2, n, True, T); _cy(L, T, (-7.4,0,-38), q+d*17+V3((-6, 0, 0)), 1.7, 'laiton_mat', 6); _cy(L, T, q+d*8+V3((-6.6, 0, 0)), q+d*24+V3((-3.4, 0, 0)), .8, 'acier_poli', 5)
    w = q+d*29; _r(L, [(3.4, -2.2), (3.4, 2.2)], w, d, 'laiton', n, True, T); k = g.random()
    if k < .2:
        for u in (-1, 1): _bx(L, T, w+d*1.5+UX*u*2, w+d*9+UX*u*5.4, 4, 1.8, 'acier', UX); _bx(L, T, w+d*8.4+UX*u*5.4, w+d*17+UX*u*1.2, 4, 1.6, 'acier', UX)
    else:
        _bx(L, T, w+d*1, w+d*10, 8, 3, m2 if k < .6 else 'fer_noir', UX); mq = int(g.integers(-3, 4)); p = 7 if fin else 9
        for i in range(4) if fin else ():
            if i == mq: continue
            u = (i-1.5)*2.1; a = w+d*9.6+UY*u; b = a+d*p*(1.02-.1*abs(i-1.4))+UX*1.4
            _bx(L, T, a, b, 1.7, 1.6, 'laiton_mat', UX); fin and _bx(L, T, b-UX*.1, b+d*5+UX*(2.6+i*.5), 1.5, 1.4, 'acier', UX)
        if not fin: [_bx(L, T, w+d*9.6+UY*u, w+d*18+UY*u+UX*2.6, 3.6, 1.8, 'laiton_mat', UX) for u in (-2.2, 2.2)]
        _bx(L, T, w+d*4+UY*4*s, w+d*11+UY*7.4*s+UX*2, 1.8, 1.8, 'laiton_mat', UX)
def jambe(L, T, g, fin=1):
    """jambe entière de 122 cm : tête de hanche, cuisse capotée, genou à disque, tibia à deux longerons ou fourreau, sabot ferré"""
    if not fin: return _loin(L, T, g, 'j')
    n = 7 if fin else 5; m, m2 = [str(x) for x in g.choice(PEAUX, 2, replace=False)]; _crochet(L, T); c = g.uniform(-.12, -.02)
    _r(L, [(3, -15), (7, -17), (8, -23), (6, -28)], (0,0,0), UZ, 'fonte', n, True, T); _r(L, [(6.6, -8.6), (6.6, 8.6)], (0, 0, -23), UX, 'bronze', n+2, True, T)
    _r(L, [(6.4, -28), (9.4, -34), (9, -48), (6, -63)], (0,0,0), UZ, m, n+1, True, T); _r(L, [(9.5, -40), (9.8, -38), (9.5, -36)], (0,0,0), UZ, 'fer_noir', n+1, False, T); _r(L, [(5.6, -8.4), (7, -7), (7, 7), (5.6, 8.4)], (0, 0, -68), UX, 'laiton_mat', n+2, True, T); _r(L, [(3, -9.6), (3, 9.6)], (0, 0, -68), UX, 'acier', 6, True, T)
    a = V3((0, 0, -72)); b = V3((0, -c*46, -110))
    if g.random() < .45: [_bx(L, T, a+UX*u, b+UX*u*.7, 5.4, 1.6, m2, UX) for u in (-4.4, 4.4)]; _cy(L, T, a+UY*1, b+UZ*12, 2.6, 'laiton_mat', 7); _cy(L, T, b+UZ*14, b, 1.4, 'acier_poli', 6)
    else: _r(L, [(5, 0), (6.8, 7), (5.8, 18), (3.6, 36)], a, b-a, m2, n, True, T); _cy(L, T, (0, 7, -56), b+V3((0, 5, 6)), 1.2, 'acier_poli', 5)
    _r(L, [(3.8, -6), (3.8, 6)], b, UX, 'bronze', n, True, T); q = b; L.boite(-5, 5, q.y-15, q.y+8, q.z-9, q.z-3.5, m2 if g.random() < .4 else 'fonte', T=T); L.boite(-6, 6, q.y-18, q.y+9, q.z-12, q.z-8.6, 'acier', T=T); L.boite(-4, 4, q.y-6, q.y+5, q.z-4, q.z+3, 'fer_noir', T=T)
def tete(L, T, g, fin=1, pend=True, allumee=False):
    """tête de 34 cm : calotte, bandeau riveté, optique à diaphragme ou volet, grille de voix, collerette, couronne d'échappements"""
    if not fin: return _loin(L, T@pose((0, 0, 0 if pend else 14)), g, 't', pend)
    n = 11 if fin else 8; m, m2 = [str(x) for x in g.choice(PEAUX, 2, replace=False)]; h = 0.
    if pend: _crochet(L, T, 14); h = -14.
    _r(L, [(2, h+1), (6.6, h-1.6), (10, h-6), (11, h-13)], (0,0,0), UZ, m, n, False, T); _r(L, [(11.4, h-17.4), (11.8, h-16.8), (11.8, h-12.8), (11.2, h-12.2)], (0,0,0), UZ, 'laiton_mat', n, False, T); _r(L, [(5, h-34), (7, h-31), (10, h-25), (10.8, h-17)], (0,0,0), UZ, m2, n, True, T); _r(L, [(6.6, h-38), (7.4, h-37), (7.4, h-35), (5, h-33)], (0,0,0), UZ, 'bronze', n, True, T)
    two = g.random() < .55
    for u in ((-4.6, 4.6) if two else (0,)):
        r = 3.1 if two else 4.8; o = V3((u, -9.4, h-15)); _r(L, [(r, 0), (r*1.12, 1), (r*1.12, 4), (r*.86, 4.6)], o, -UY, 'laiton', 9 if fin else 7, False, T); _r(L, [(r*1.16, 2), (.1, 2.4)], o, -UY, ('lueur', .35) if allumee else 'encre' if g.random() < .7 else 'verre_ambre', 7, False, T)
        if two and g.random() < .3: L.boite(u-r*1.1, u+r*1.1, -14.6, -13.6, h-16, h-11.2, 'fer_noir', T=T)
    [L.boite(u-.6, u+.6, -9.8, -7.6, h-28, h-22.6, 'trou' if fin else 'fer_noir', T=T) for u in ((-4, -2, 0, 2, 4) if fin else (0,))]
    fin and [_r(L, [(1.2, 0), (1.5, 5)], (6.6*math.cos(t), 6.6*math.sin(t), h-3.4), (math.cos(t)*.5, math.sin(t)*.5, 1), 'cuivre', 5, True, T) for t in (.5, 1.57, 2.64)]; [_r(L, [(3.4, 0), (3.4, 1.8), (1.6, 2.4)], (s*10.6, 0, h-15), UX*s, 'bronze', 7, True, T) for s in (-1, 1)]
def torse(L, T, g):
    """torse sans membres, 62 cm : ventre de cuve, manomètre de poitrine, brides d'épaules ouvertes. Posé sur sa base (z = 0)"""
    m, m2 = [str(x) for x in g.choice(PEAUX, 2, replace=False)]; _r(L, [(12, 0), (15, 3), (14, 14), (19, 30), (21, 44), (15, 54), (7, 57), (7, 62)], (0,0,0), UZ, m, 10, True, T); [_r(L, [(r, z-1), (r+.8, z), (r, z+1)], (0,0,0), UZ, 'fer_noir', 10, False, T) for r, z in ((14.4, 14), (19.4, 32))]
    for s in (-1, 1): _r(L, [(6, 0), (8, 1), (8, 5), (5, 5), (4.6, 2)], (s*17, 0, 46), UX*s, 'bronze', 10, True, T); _r(L, [(4.6, 2.4), (.1, 2.4)], (s*17, 0, 46), UX*s, 'trou', 8, False, T)
    _r(L, [(5, 0), (5.4, 3), (4.6, 3.6)], (4, -18.6, 38), -UY, 'laiton', 10, True, T); _r(L, [(4.5, 3.4), (.1, 3.5)], (4, -18.6, 38), -UY, 'email_blanc', 10, False, T); [L.boite(-12+i*4, -10+i*4, -17.5, -14, 18, 27, 'trou', T=T) for i in range(4)]
def colosse(L, h=560.):
    """jambe de colosse de chantier, 5,6 m : tête de hanche à tourillon, cuisse rivetée à hublot, genou à deux roues dentées fixes, vérins doubles, tibia en treillis, sabot de 1,7 m. L'origine est la chape de suspension"""
    I = Matrix(); B = lambda *a, **k: L.boite(*a, **k); R = lambda *a, **k: _r(L, *a, **k); O = (0,0,0)
    B(-9, 9, -26, 26, -34, 0, 'fer_noir'); R([(9, -34), (9, 34)], (0, 0, -20), UY, 'acier_poli', 10); R([(20, -46), (36, -52), (44, -74), (38, -98), (26, -104)], O, UZ, 'fonte', 16); R([(24, -50), (30, -47), (30, 47), (24, 50)], (0, 0, -78), UY, 'bronze', 16); R([(11, -56), (11, 56)], (0, 0, -78), UY, 'acier_poli', 10)
    R([(28, -104), (44, -122), (47, -150), (41, -205), (30, -252)], O, UZ, 'peinture_creme', 18); [R([(r, z-4), (r+2.4, z-3.4), (r+2.4, z+3.4), (r, z+4)], O, UZ, 'fer_noir', 18, False) for r, z in ((45.4, -128), (45.2, -166), (39.4, -212))]
    for t in np.arange(8)*math.pi/4: d = V3((math.cos(t), math.sin(t), 0)); [L.rivets([d*r+UZ*z], d, 2.6, 'laiton_mat') for r, z in ((47.4, -128), (47.2, -166), (41.4, -212))]
    B(-20, 20, -49, -36, -158, -134, 'peinture_rouge'); R([(17, 0), (17, 5), (12, 6)], (0, -47, -146), -UY, 'laiton', 14); R([(13, 4.5), (.1, 6.2)], (0, -47, -146), -UY, 'verre_ambre', 12, False); L.boite(-26, 24, -44.6, -41, -200, -178, 'tole_rouillee', T=I)
    for s in (-1, 1): R([(9, 0), (9, 86), (6, 90)], (s*36, 22, -250), UZ, 'laiton_mat', 10); R([(4.4, -70), (4.4, 0)], (s*36, 22, -250), UZ, 'acier_poli', 8); R([(6, -7), (6, 7)], (s*36, 22, -322), UX, 'bronze', 8); B(s*36-9, s*36+9, 16, 34, -166, -156, 'fonte')
    R([(30, -34), (38, -31), (38, 31), (30, 34)], (0, 0, -278), UX, 'fonte', 18); [R([(26, 0), (26, 5), (14, 7), (14, 11)], (s*33, 0, -278), UX*s, 'laiton_mat', 16) for s in (-1, 1)]; [L.boulon((s*39, 20*math.cos(t), -278+20*math.sin(t)), UX*s, 3, 'acier') for s in (-1, 1) for t in np.arange(6)*math.pi/3]
    for x in (-24, 24):
        for y in (-20, 20): L.barreau((x, y, -300), (x*.72, y*.8-4, -486), 9, 9, 'fer_noir')
    for i in range(4):
        z0, z1 = -308-i*44, -352-i*44; k = 1-.07*i
        for y in (-20, 20): L.barreau((-24*k, y*k, z0), (24*k, y*k, z1), 2, 5, 'peinture_rouge', UY); L.barreau((24*k, y*k, z0), (-24*k, y*k, z1), 2, 5, 'peinture_rouge', UY)
        for x in (-24, 24): L.barreau((x*k, -20*k, z0), (x*k, 20*k, z1), 5, 2, 'peinture_rouge', UX)
    R([(11, -300), (11, -420), (8, -424)][::-1], (0, -2, 0), UZ, 'laiton_mat', 12); R([(6, -500), (6, -418)], (0, -2, 0), UZ, 'acier_poli', 10); R([(20, -30), (24, -28), (24, 28), (20, 30)], (0, -4, -498), UX, 'bronze', 14); R([(9, -38), (9, 38)], (0, -4, -498), UX, 'acier_poli', 8)
    B(-26, 26, -40, 34, -526, -504, 'fonte'); L.prisme([(-94, -548), (54, -548), (54, -534), (30, -516), (-34, -516), (-84, -534)], 62, 'peinture_creme', archi.base3((-31, 0, 0), UY, UX), True); B(-36, 36, -104, 60, -560, -546, 'fer_noir'); [B(-37, 37, y-4, y+4, -564, -558, 'acier') for y in np.linspace(-96, 52, 7)]
    [B(x-9, x+9, -118, -96, -560, -528, 'fonte') for x in (-24, 0, 24)]; [L.barreau((x, -86, -532), (x*.6, -20, -508), 5, 4, 'fer_noir') for x in (-22, 22)]
