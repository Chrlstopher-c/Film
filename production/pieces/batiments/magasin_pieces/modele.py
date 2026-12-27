"""Magasin des Pièces de la Fonderie : 24 x 19,8 m à l'angle du carrefour. On y rachète les membres des autres.
Masses : tour d'eau (venelle), quai de vapeur bas à verrière, halle à pignon des rails, cage de levage ouverte à l'angle où pend une jambe de colosse, aile à sheds sur la chaussée, tour des réserves à six niveaux, cour, chaufferie et cheminée.
La vapeur : Veine de la venelle -> machine à volant (façade) -> colonne d'échappement et condenseur (chaussée). L'eau : balancier de pompe -> citerne. La chaleur des réserves, qui garde l'huile des membres fluide : chaudron de la cour -> cheminée."""
import sys, os; ICI_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [ICI_, os.path.join(ICI_, '../../../atelier')]
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
import archi as AR, machines as MA, membres as MB
demarrer('magasin_pieces', 'batiment')
_n = [0]; _v = [0]
def compte(nom):
    dg = bpy.context.evaluated_depsgraph_get(); t = 0
    for o in bpy.context.scene.objects:
        if o.type == 'MESH' and not o.name.startswith('COL'): t += sum(len(p.vertices)-2 for p in o.data.polygons)
        elif o.type == 'CURVE': m = o.evaluated_get(dg).to_mesh(); t += sum(len(p.vertices)-2 for p in m.polygons); o.evaluated_get(dg).to_mesh_clear()
    print(f'{nom:24s} {t-_n[0]:7d}  {t:7d}'); _n[0] = t
    if os.environ.get('PROFIL'):
        import collections; c = collections.Counter()
        for o in list(bpy.context.scene.objects)[_v[0]:]: c[o.name.split('.')[0].rsplit('_', 1)[0] if o.name.count('_') else o.name.split('.')[0]] += sum(len(p.vertices)-2 for p in o.data.polygons) if o.type == 'MESH' and not o.name.startswith('COL') else 0
        _v[0] = len(bpy.context.scene.objects); print('      ', c.most_common(14))
R0, HN = 504., 360.; G = lambda k: np.random.default_rng(1700+k)
AV = pan((0,0,0)); DR = lambda y, z=0., x=1200.: pan((x, y, z), (1,0,0)); GA = lambda y, z=0., x=-1200.: pan((x, y, z), (-1,0,0)); AR_ = lambda x, y=1980., z=0.: pan((x, y, z), (0,1,0)); DI = pan((970, 230, 0), (1,-1,0))
BV = 'brique_vernissee'

# ================================================================ aides du lieu
def devanture(Mx, a, b, s=0., nc=3, h=436., joues='gd', graine=0, prof=58., zb=54.):
    """vitrine de fer : soubassement de fonte à panneaux, seuil de laiton poli par les mains, glaces armées, imposte sale, tablette d'exposition. s : saillie"""
    g = G(graine+40); L = Lot('Devanture', Mx); y = -s; X = np.linspace(a, b, nc+1); zi = h-104
    L.boite(a, b, y, y+8, 0, zb, 'fonte', '-z'); L.boite(a-1, b+1, y-5, y+3, -1, 13, 'pierre', '-z'); L.boite(a-2, b+2, y-7, y+7, zb-1, zb+5, 'laiton_mat'); L.boite(a, b, y+4, prof, zb-3, zb+1, 'tole', '-y')
    for u, v in zip(X, X[1:]):
        L.bosse(u+7, v-7, 17, zb-6, 2.6, 'peinture_verte', 1.6, y); L.couture((u+12, y-2.6, 22), (v-12, y-2.6, 22), 26, 1.1, 'laiton_mat', fin=True)
        L.add('verre', [(u, y+2, zb+4), (v, y+2, zb+4), (v, y+2, zi), (u, y+2, zi)], [(0,1,2,3)])
        n = max(2, round((v-u)/38)); W = np.linspace(u, v, n+1)
        for p, q in zip(W, W[1:]): L.add(str(g.choice(['vitre_sale', 'verre_ambre', 'vitre_sale', 'verre', 'tole_rouillee'], p=[.52, .16, .1, .17, .05])), [(p, y+2, zi+8), (q, y+2, zi+8), (q, y+2, h-6), (p, y+2, h-6)], [(0,1,2,3)])
        [L.boite(p-1.1, p+1.1, y, y+5, zi+6, h-4, 'fer_noir', '+y-z+z') for p in W[1:-1]]; L.boite(u, v, y, y+5, (zi+h)/2-1, (zi+h)/2+1, 'fer_noir', '+y-x+x')
    for u in X: L.boite(u-3.2, u+3.2, y-3, y+7, zb+4, h, 'fer_noir', '-z+z'); L.boite(u-1.2, u+1.2, y-4.6, y-2.6, zb+6, zi, 'laiton_mat', '+y-z+z')
    L.boite(a, b, y-3.4, y+7, zi, zi+8, 'fer_noir', '-x+x'); L.boite(a, b, y-3, y+7, h-7, h+1, 'fer_noir', '-x+x')
    if s:
        for c, x, k in (('g', a, -1), ('d', b, 1)):
            if c not in joues: continue
            L.boite(*sorted((x, x-k*6)), y+6, 0, 0, zb, 'fonte', '-z'); L.add('verre', [(x-k*2, y+4, zb+4), (x-k*2, 0, zb+4), (x-k*2, 0, h-6), (x-k*2, y+4, h-6)], [(0,1,2,3)]); L.boite(*sorted((x, x-k*7)), y+4, 1, zi, zi+8, 'fer_noir', '-y+y'); L.boite(*sorted((x+k*1, x-k*7)), y+4, 1, zb-1, zb+5, 'laiton_mat', '-y+y')
        L.add('zinc', [(a-7, y-8, h+1), (b+7, y-8, h+1), (b+7, 1, h+16), (a-7, 1, h+16)], [(0,1,2,3)]); L.boite(a-7, b+7, y-9, y-6, h-3, h+3, 'zinc'); [L.add('zinc', [(x, y-8, h+1), (x, 1, h+1), (x, 1, h+16)], [(0,1,2) if x > a else (2,1,0)]) for x in (a-7, b+7)]
    L.col(a, b, y, min(prof, 40), 0, h); L.fin()
def poutre_facade(Mx, a, b, z0=440., z1=504., y=-8., raid=130.):
    """poitrail riveté qui porte l'étage : âme, semelles, raidisseurs, rivets aux joints seulement"""
    L = Lot('Poitrail', Mx); L.boite(a, b, y, 38, z0, z1, 'fer_noir', '+z'); [L.boite(a, b, y-9, y+1, q-3, q+3, 'fer_noir', '+y') for q in (z0+3, z1-3)]; n = max(1, round((b-a)/raid))
    for u in np.linspace(a+7, b-7, n+1): L.boite(u-3, u+3, y-7, y+1, z0+4, z1-4, 'fer_noir', '+y-z+z'); L.rivets([(u+k*6.4, y, q) for k in (-1, 1) for q in np.linspace(z0+14, z1-14, 3)], -UY, 2, 'fonte', True)
    L.fin()
def pylone(L, x, y, z0, z1, c=34., pas=118., mat='fer_noir'):
    """montant en treillis : quatre cornières, traverses, une diagonale par face qui change de sens"""
    q = c/2-3
    for sx in (-1, 1):
        for sy in (-1, 1): L.boite(x+sx*q-3, x+sx*q+3, y+sy*q-3, y+sy*q+3, z0, z1, mat, '-z')
    n = round((z1-z0)/pas); Z = np.linspace(z0, z1, n+1)
    for i, (a, b) in enumerate(zip(Z, Z[1:])):
        k = 1 if i % 2 else -1
        for s in (-1, 1): L.barreau((x-k*q, y+s*(q+2), a), (x+k*q, y+s*(q+2), b), 5, 1.4, mat, UY, False); L.barreau((x+s*(q+2), y-k*q, a), (x+s*(q+2), y+k*q, b), 5, 1.4, mat, UX, False)
        L.boite(x-c/2-1, x+c/2+1, y-c/2-1, y+c/2+1, b-4, b, mat)
def rang(p0, long, n, quoi, z=338., amp=40., v=.03, ph=0., graine=0, fin=0, e=1., potences=True, col=True, tringle=42.):
    """rang de membres : rail en I pendu au plafond, tringle portée par des galets, câble sans fin entre deux poulies de bout. La tringle glisse, les poulies battent du même angle (course / rayon)"""
    x0, y, _ = p0; x1 = x0+long; L = Lot('Rail_membres'); L.trajet([(x0, y, z), (x1, y, z)], AR._I(12, 8), 'fer_noir')
    for u in np.linspace(x0+20, x1-20, max(2, round(long/190)+1)): L.boite(u-2, u+2, y-1, y+1, z+5, 484, 'fer_noir', '-z+z'); L.boite(u-7, u+7, y-5, y+12, z+9, z+13, 'fonte')
    rp = 15.; zc = z-16
    for u in (x0+4, x1-4): L.boite(u-3, u+3, y+8, y+11, zc-4, z+12, 'fonte'); L.boite(u-3, u+3, y-1, y+11, z+8, z+12, 'fonte'); L.cyl((u, y+4, zc), (u, y+12, zc), 1.6, 'acier', 5)
    [L.cyl((x0+4, y+6, zc+s*rp), (x1-4, y+6, zc+s*rp), .55, 'acier', 4, False) for s in (-1, 1)]; L.fin()
    for u in (x0+4, x1-4): P = Lot('Poulie_rang'); P.rev([(rp+1, -2), (rp-1, 0), (rp+1, 2)], (u, y+6, zc), UY, 'laiton_mat', 8); P.rev([(rp*.4, -2.6), (rp*.4, 2.6)], (u, y+6, zc), UY, 'fonte', 6); P.boite(u-2, u+2, y+3, y+9, zc+5, zc+11, 'fonte'); anime(P.fin(), Matrix(), (u, y+6, zc), UY, 'bat', v, amp/rp, ph, nom='poulie_rang')
    T = Lot('Rang'); a, b = x0+amp+8, x1-amp-8; zt = z-tringle; T.cyl((a, y, zt), (b, y, zt), 1.8, 'acier_poli', 6); g = G(graine)
    for u in np.linspace(a+24, b-24, max(2, round((b-a)/170)+1)): T.boite(u-1.4, u+1.4, y-1.2, y+1.2, zt, z-3, 'fer_noir', '-z+z'); [T.rev([(3.6, 0), (3.6, 2)], (u+k*4, y+s*1, z+4.6), UY*s, 'acier', 6) for s in (-1, 1) for k in (-1, 1)]; T.boite(u-8, u+8, y-3, y+3, z-5, z-1, 'laiton_mat')
    for i, u in enumerate(np.linspace(a+14, b-14, n)):
        k = quoi[i % len(quoi)]
        if k == '.': continue
        dict(b=MB.bras, j=MB.jambe, t=MB.tete)[k](T, MB.pose((u+g.uniform(-4, 4), y, zt-1), g.uniform(-60, 60)+(-90 if k == 'b' else 0), e*g.uniform(.94, 1.06)), g, fin)
    anime(T.fin(), Matrix(), ((a+b)/2, y, zt), UX, 'glisse', v, amp, ph, nom='rang')
    if col: C = Lot('Col_rang'); C.col(a-amp, b+amp, y-14, y+14, zt-110*e, zt); C.fin()
def fen(Mx, B, petits=(3, 4), detail=0, **k):
    for i, b in enumerate(B): fenetre(Mx, b, petits, detail=detail, graine=k.get('graine', 0)*13+i, **{q: w for q, w in k.items() if q != 'graine'})

def veine(M):
    """arrivée de la Veine 10 bar sur la venelle : aller calorifugé avec lyre de dilatation et vanne, retour de condensat, ferrures, piquage vers la machine"""
    L = Lot('Veine', M); z = 350.; L.tube(coudes([(-272, 4, z), (-272, -22, z), (-130, -22, z), (-130, -22, z+74), (-60, -22, z+74), (-60, -22, z), (272, -22, z), (272, 4, z)], 20), 10, 'laine_laitier', 8, bouts=True); L.tube(coudes([(-272, 4, z-26), (-272, -16, z-26), (272, -16, z-26), (272, 4, z-26)], 12), 4.5, 'cuivre', 7, bouts=True)
    [L.rev([(10, -3), (11.4, -3), (11.4, 3), (10, 3)], (u, -22, z), UX, 'fer_blanc', 8, False) for u in (-230, -170, -10, 60, 230)]; [MA._bride(L, (u, -22, z), UX, 9) for u in (-252, 100, 252)]; MA._vanne(L, (160, -22, z), UX, -UY, 7, 15); MA._manometre(L, (205, -36, z+18), -UY, 8); L.cyl((205, -34, z+16), (205, -24, z+4), 1.2, 'cuivre', 5)
    for u in (-200, 20, 220): L.boite(u-5, u+5, -34, 1, z-42, z-34, 'fer_noir', '+y'); L.boite(u-4, u+4, -36, -32, z-42, z+12, 'fer_noir'); L.boite(u-4, u+4, -36, 1, z+10, z+15, 'fer_noir', '+y')
    L.fin(); plaque_id(M@V3((90, -31.8, z)), M.to_3x3()@-UY, [('VEINE 4-17', 5), ('10 bar', 4)], 34, 14, 'email_blanc')
def fen0(Mx, b, nx=3, nz=4, lum=.5, graine=0, y=15.):
    """fenêtre vue de loin (au-dessus de 8 m) : verre armé en une pièce, petits fers, lueur ou noir derrière, un carreau remplacé par une tôle"""
    g = AR._alea_(graine, *(Mx@V3((b['x'], 0, b['z'])))); L = Lot('Fen_loin', Mx); C = contour(b, 1.5, 6); L.add('vitre_sale', [(u, y, w) for u, w in C], [tuple(range(len(C)))]); L.add(('lueur', float(g.choice([.08, .14, .3, .55]))) if g.random() < lum else 'trou', [(u, min(y+12, b.get('prof', 34)-1), w) for u, w in C], [tuple(range(len(C)))]); x0, x1, z0 = b['x']-b['l']/2, b['x']+b['l']/2, b['z']
    X = np.linspace(x0, x1, nx+1); Z = np.linspace(z0, z0+b['h']-b['f'], nz+1)
    for i, u in enumerate(X): u = min(max(u, x0+2.4), x1-2.4); e = 3.4 if i in (0, nx) else 1.3; L.boite(u-e, u+e, y-3, y, z0, AR._haut(b, u), 'fer_noir', '+y-z+z')
    for v in Z[1:]: L.boite(x0-1, x1+1, y-2.4, y+1, v-1.3, v+1.3, 'fer_noir', '+y-x+x')
    i, j = int(g.integers(0, nx)), int(g.integers(0, nz-1)); L.boite(X[i], X[i+1], y-1.6, y, Z[j], Z[j+1], str(g.choice(['tole_rouillee', 'zinc', 'fer_blanc'])), '+y') if g.random() < .6 else None; L.fin()
def exhaure(Mx, x, z0, z1, r=14., sail=32.):
    """colonne d'échappement de la machine du sous-sol : pied à purgeur, viroles à brides, silencieux ventru, colliers, chapeau"""
    L = Lot('Exhaure', dec(Mx, x)); y = -sail; o = (0, y, 0); zs = z0+470; L.rev([(r*1.6, z0-1), (r*1.6, z0+6), (r, z0+16), (r, zs-60), (r*1.7, zs-40), (r*1.7, zs+50), (r, zs+72), (r, z1+22)], o, UZ, 'tole', 10, False); L.rev([(r*1.7, z1+24), (r*1.6, z1+27), (.2, z1+44)], o, UZ, 'zinc', 10)
    for z in (z0+130, z0+330, zs+190, zs+430): L.rev([(r-.2, z-3), (r+4, z-3), (r+4, z+3), (r-.2, z+3)], o, UZ, 'fonte', 10, False); L.boite(-4, 4, y+r-2, 1, z-26, z-20, 'fer_noir', '+y'); L.rev([(r+1.2, z-26), (r+1.2, z-20)], o, UZ, 'fer_noir', 10, False)
    [L.boite(s*r-1.5, s*r+1.5, y-1, y+1, z1+10, z1+28, 'fer_noir') for s in (-1, 1)]; L.tube([(0, y-r, z0+20), (0, y-r-8, z0+20), (0, y-r-8, z0+4)], 2, 'cuivre', 6, bouts=True); MA._vanne(L, (0, y-r-6, z0+20), UX, -UY, 3, 6); L.col(-r*1.4, r*1.4, y-r*1.4, y+r*1.4, z0, z0+300); L.fin(); vapeur(Mx@V3((x, y, z1+34)), Mx.to_3x3()@V3((0, -.4, 1)), .9, .4, 1.5, 'vapeur', .8); vapeur(Mx@V3((x, y-r-8, z0+3)), (0, 0, -1), .2, .06, .3, 'goutte')
def paroi_chaude(M):
    """mur ouest de la salle : registre de vapeur qui garde l'huile des membres fluide, toise de mesure, rail de réassort"""
    L = Lot('Registre', M); [L.tube(coudes([(-300, -9, z), (330, -9, z), (330, -9, z+9), (-300, -9, z+9)], 2), 3.4, 'fonte', 5, bouts=True) for z in (30, 50, 70)]; [L.boite(u-2, u+2, -14, 0, 20, 88, 'fer_noir', '+y') for u in (-280, -80, 120, 310)]; [L.rev([(6.4, 22), (6.4, 88), (3, 92)], (u, -9, 0), UZ, 'fonte', 8) for u in (-306,)]; L.cyl((-306, -9, 90), (-306, -9, 482), 3, 'cuivre', 7, False); MA._vanne(L, (-306, -9, 128), UZ, -UY, 4, 9); MA._manometre(L, (-306, -17, 172), -UY, 8); L.col(-314, 334, -16, 0, 16, 92)
    L.boite(-160, -96, -2.4, 1, 96, 320, 'email_blanc', '+y'); L.suit([(-160, 96), (-96, 96), (-96, 320), (-160, 320)], [(0, -2), (0, -5), (3, -5), (3, 0)], 'laiton_mat', True); [L.boite(-158, -158+(26 if i % 5 == 0 else 12), -2.9, -2.2, 100+i*10-.5, 100+i*10+.5, 'encre', '+y') for i in range(0, 22, 2)]; L.boite(-164, -92, -9, -4, 288, 293, 'laiton'); g = G(55); MB.jambe(L, MB.pose((-114, -15, 290), 180), g, 1)
    L.cyl((60, -26, 262), (520, -26, 262), 2.2, 'acier_poli', 6); [L.boite(u-3, u+3, -30, 1, 256, 262, 'fonte', '+y') for u in (66, 290, 514)]; [(MB.bras if k in 'b' else MB.jambe)(L, MB.pose((96+46*i, -26, 262), 180+g.uniform(-30, 30)), g, 0) for i, k in enumerate('bbjbbjbjbb') if i != 3]
    L.fin(); affiche(M, 10, 176, 'ref_tare', 60, graine=9)
def fut(p, h, r=13., mat='fonte'):
    """colonne de fonte légère : base carrée, tore, fût galbé, chapiteau et tailloir"""
    L = Lot('Fut', Matrix.Translation(V3(p))); L.boite(-r*1.6, r*1.6, -r*1.6, r*1.6, 0, 7, mat, '-z'); L.rev([(r*1.5, 7), (r*1.5, 13), (r*1.1, 20), (r*1.1, 96), (r*1.3, 99), (r*1.3, 104), (r, 108), (r*.84, h-54), (r*1.1, h-50), (r*.95, h-42), (r*1.55, h-12)], (0,0,0), UZ, mat, 8, False); L.rev([(r*1.12, 97), (r*1.36, 98.5), (r*1.36, 104.5), (r*1.1, 106)], (0,0,0), UZ, 'laiton_mat', 8, False); L.boite(-r*1.7, r*1.7, -r*1.7, r*1.7, h-13, h, mat); L.col(-r*1.2, r*1.2, -r*1.2, r*1.2, 0, h); L.fin()
def pil(Mx, x, z0, z1, l=48., sail=14., base=True):
    """pilastre de brique : dé de pierre, corps, chapiteau à deux ressauts, ancre de tirant en fonte"""
    L = Lot('Pilastre_l', Mx); a = l/2; L.boite(x-a, x+a, -sail, 1, z0, z1, 'brique', '+y-z')
    if base: L.boite(x-a-4, x+a+4, -sail-4, 1, z0, z0+70, 'pierre', '+y-z'); L.boite(x-a-2, x+a+2, -sail-2, 1, z0+69, z0+78, 'pierre', '+y-z')
    else: L.boite(x-a+8, x+a-8, -sail*.6, 1, z0-24, z0+1, 'pierre', '+y')
    L.boite(x-a-3, x+a+3, -sail-3, 1, z1-34, z1-26, 'pierre', '+y'); L.boite(x-a-5, x+a+5, -sail-5, 1, z1-14, z1, 'pierre', '+y'); k = z0+(z1-z0)*.62; z0 < 300 and [L.boite(x-u, x+u, -sail-2.4, -sail+1, k-v, k+v, 'fonte', '+y') for u, v in ((3, 17), (17, 3))]; L.fin()
def lisses(pts, h=100., pas=180., ferme=False, main='fer_noir', col=False, croix=False):
    """garde-corps vu de loin : poteaux carrés, deux lisses, main courante"""
    P = [V3(p) for p in pts]; P += P[:1] if ferme else []; L = Lot('Lisses')
    for a, b in zip(P, P[1:]):
        n = max(1, round((b-a).length/pas)); [L.boite(q.x-2, q.x+2, q.y-2, q.y+2, q.z-3, q.z+h, 'fer_noir', '-z') for q in (a.lerp(b, i/n) for i in range(n+1))]; [L.barreau(a+UZ*z, b+UZ*z, w, w, m, bouts=False) for z, w, m in ((h*.36, 2, 'fer_noir'), (h*.7, 2, 'fer_noir'), (h, 4, main))]
        if croix: [L.barreau(a.lerp(b, (i+u)/n)+UZ*4, a.lerp(b, (i+1-u)/n)+UZ*(h-2), 3, .8, 'fer_noir', (b-a).cross(UZ), False) for i in range(n) for u in (0, 1)]
        if col: T = base3(a, b-a, UZ); L.col(0, (b-a).length, -4, 4, 0, h, T)
    L.fin()
def palan0(Mx, x, z, sail=76., charge=400.):
    """potence de levage des réserves : rail en I, tirant, poulie rouge, deux brins de câble, moufle et croc"""
    L = Lot('Palan_reserve', dec(Mx, x)); L.boite(-5, 5, -sail, 1, z, z+3, 'fer_noir', '+y'); L.boite(-5, 5, -sail, 1, z+15, z+18, 'fer_noir', '+y'); L.boite(-1.2, 1.2, -sail, 1, z+3, z+15, 'fer_noir', '+y-z+z'); L.boite(-7, 7, -sail-2, -sail+1, z-3, z+21, 'peinture_rouge'); L.barreau((0, 0, z+88), (0, -sail*.86, z+18), 2.6, 2.6, 'acier'); L.bosse(-13, 13, z+74, z+100, 3, 'fonte', 1); L.bosse(-14, 14, z-8, z+26, 3, 'fonte', 1); y = -sail*.72
    [L.boite(s*8-1, s*8+1, y-12, y+12, z-28, z+9, 'fonte') for s in (-1, 1)]; L.rev([(9, -5), (12, -4), (12, 4), (9, 5)], (0, y, z-20), UX, 'peinture_rouge', 12); [L.boite(-.6, .6, y+s*10-.6, y+s*10+.6, z-charge, z-20, 'acier', '-z+z') for s in (-1, 1)]; q = z-charge; L.rev([(8, -4), (11, -3), (11, 3), (8, 4)], (0, y, q), UX, 'fonte', 10); L.rev([(2, q-26), (4.6, q-20), (4.6, q-9), (3, q-6)], (0, y, 0), UZ, 'fonte', 7); L.tube([(0, y, q-24), (0, y, q-30)]+[(0, y+7*math.cos(t), q-37+7*math.sin(t)) for t in np.linspace(1.4, -2.6, 7)], 1.8, 'acier', 5, bouts=True); L.fin()
def tuyau_pluie(Mx, x, z0, z1, r=7.):
    """descente d'eau : cuvette, fût de zinc, colliers tous les 3,6 m, dauphin de fonte"""
    L = Lot('Pluie', Mx); y = -r-7; L.cyl((x, y, z0+120), (x, y, z1-20), r, 'zinc', 7, False); L.rev([(r, z1-30), (r*2.2, z1-4), (r*2.2, z1)], (x, y, 0), UZ, 'zinc', 8); L.tube([(x, y, z0+124), (x, y, z0+20), (x, y-14, z0+5)], r+1.2, 'fonte', 7, bouts=True); [L.boite(x-r-2, x+r+2, y-r-1.6, 1, z-3, z+3, 'fer_noir', '+y') for z in np.arange(z0+126, z1-40, 360)]; L.fin()
def vantail(Mx, b, mat='peinture_verte', y=15.):
    """porte de réserve à deux vantaux de tôle, pentures, bâcle de laiton usée par la main"""
    L = Lot('Porte_reserve', Mx); x0, x1, z0, z1 = b['x']-b['l']/2, b['x']+b['l']/2, b['z'], b['z']+b['h']; xm = b['x']; L.boite(x0-1, x1+1, y, y+3, z0, z1, 'fer_noir', '+y'); [L.bosse(u+3, v-3, z0+5, z1-6, 4, mat, 2, y) for u, v in ((x0, xm), (xm, x1))]; [L.boite(u, v, y-5.6, y-3, z-3, z+3, 'fer_noir', '+y') for z in (z0+40, z1-44) for u, v in ((x0+2, xm-12), (xm+12, x1-2))]; L.boite(xm-26, xm+26, y-8, y-3, z0+100, z0+106, 'laiton_mat', '+y'); L.fin()
# ================================================================ sols
S = Lot('Sols'); S.boite(-1200, 300, 1000, 1980, -6, 1, 'pave', '-z', col=True); S.prisme([(742, 2), (1198, 2), (1198, 458)], 7, 'pierre', Matrix.Translation((0, 0, -5.4)))
S.add('plaque_sol', [(770, 12, 2.2), (1186, 12, 2.2), (1186, 60, 2.2), (818, 60, 2.2)], [(0,1,2,3)]); S.fin()
sol_carreau(-276, 740, 30, 1236, 2., graine=3); sol_carreau(740, 1164, 460, 1236, 2., graine=4)
S = Lot('Sol_angle'); S.prisme([(740, 28), (770, 30), (1172, 432), (1164, 462), (740, 462)], 6, 'carreau_ciment', Matrix.Translation((0, 0, -4)), False); S.col(740, 1164, 30, 462, -8, 2); S.fin()
compte('sols')

# ================================================================ devanture de fer sur la rue, angle, chaussée
for x in (-300, 20, 270, 530, 742): fut((x, 12, 0), 442, 13.)
devanture(AV, -280, 0, 62, 3, graine=1, prof=20); devanture(AV, 40, 250, 0, 2, graine=2); devanture(AV, 550, 724, 34, 2, graine=3)
pe = baie_porte(400, 'P4', imposte=96, nu=True)
Me = dec(AV, x=400); be = baie_porte(0, 'P4', imposte=94, nu=True); mur(Me, 222, 440, [be], 'fonte', 30, interieur='fonte', arcs=None, appui=None, linteau=None); porte(Me, be, 'ouverte', 'peinture_verte', matricule='4218', graine=5, fond=False)
L = Lot('Entree', Me)
for s in (-1, 1): L.bosse(*sorted((s*92, s*108)), 30, 210, 3, 'peinture_verte', 1.6); L.bosse(*sorted((s*92, s*108)), 224, 420, 3, 'peinture_verte', 1.6); L.boite(*sorted((s*91, s*109)), -5, 1, 0, 24, 'laiton_mat', '+y-z')
L.boite(-84, 84, -34, 28, -1, 2.4, 'plaque_sol', '-z'); L.fin(); marquise(AV, 400, 434, 280, 84, graine=2)
devanture(DI, -312, 312, 0, 5, graine=4, prof=30)
poutre_facade(AV, -300, 748); poutre_facade(DI, -322, 322)
compte('devantures')

def etiquette(L, x, y, z, penche=0.):
    """prix en thermes : plaque d'émail au fil, penchée par les mains qui la retournent"""
    T = Matrix.Translation((x, y, z))@Matrix.Rotation(penche, 4, 'Y'); L.boite(-9, 9, -.4, .4, -12, 0, 'email_blanc', T=T); [L.boite(-6, 6-5*i, -.7, -.3, -5-i*4, -3-i*4, 'encre', '+y', T=T) for i in range(2)]; L.boite(-.3, .3, -.3, .3, 0, 5, 'acier', '-z+z', T=T)
def etalage(a, b, quoi, graine, y=13.):
    """tablette de vitrine : têtes sur tiges, avant-bras couchés, chacun son prix"""
    L = Lot('Etalage'); g = G(graine); n = len(quoi)
    for i, k in enumerate(quoi):
        x = a+(b-a)*(i+.5)/n+g.uniform(-5, 5)
        if k == 't': L.cyl((x, y, 54), (x, y, 57), 9, 'fonte', 7); L.cyl((x, y, 57), (x, y, 66), 1.4, 'laiton_mat', 5, False); MB.tete(L, MB.pose((x, y, 95), g.uniform(-35, 35), .82), g, 0, True)
        else: L.boite(x-24, x+24, y-8, y+8, 54, 60, 'email_bleu', '-z'); MB.bras(L, Matrix.Translation((x-22, y, 65))@Matrix.Rotation(-math.pi/2, 4, 'Y')@Matrix.Scale(.42, 4), g, 0)
        etiquette(L, x+g.uniform(8, 16), y-9, 67+g.uniform(-2, 3), g.uniform(-.2, .2))
    L.fin()
etalage(-272, -8, 'tbt', 41, -34.); etalage(48, 242, 'bt', 42, 14.)
for x, y, z, u in ((-214, -57.5, 232, .1), (-96, -57.5, 214, -.15), (96, 4.5, 238, .05), (190, 4.5, 220, .2)): L = Lot('Prix_pendus'); L.cyl((x, y, z), (x, y, 338), .25, 'acier', 3, False); etiquette(L, x, y, z, u); L.fin()

# rez sur la chaussée : vitrine, pilier d'affiche en niche, porte de service
yd = 1100.; bp = baie_porte(yd-880, 'P3', imposte=60, nu=False); bv = baie(645-880, 0, 340, 438, 'droit', nu=True, passe=True); bn = baie(920-880, 100, 134, 200, 'droit', appui=None)
M1 = DR(880); mur(M1, 840, R0, [bv, bn, bp], 'brique', interieur=BV, linteau='fer'); fenetre_muree(M1, bn, 'tole_rouillee', 5); porte(M1, bp, 'battante', 'peinture_verte', matricule='0061', graine=9, detail=1, fond=False)
devanture(DR(645), -173, 173, 40, 3, graine=5, prof=36); poutre_facade(DR(645), -180, 180, 440, 500, -6)
soubassement(M1, 840, 84, 7, 'pierre', [bv, bn, bp]); pil(M1, 1010-880, 0, R0-6, 44, 16); pil(M1, 838-880, 0, R0-6, 40, 16); pil(M1, 1278-880, 0, R0-6, 44, 16)
affiche(M1, 1190-880, 150, 'ref_bielle', 50, graine=2); compteur(M1, 1190-880, 215, .7, graine=4); applique(M1, 1100-880, 340, 'col', 80, 8, graine=3); affiche(M1, 1010-880, 165, 'numero_3', cadre=None, y=-17)
compte('chaussee rez')

# ================================================================ salle
M = pan((444, 1236, 0)); br = baie_porte(1000-444, 'P3', nu=True); mur(M, 1440, R0-20, [br], BV, 34, arcs=None, linteau='fer', chants=''); porte(M, br, 'fermee', 'peinture_rouge', matricule='RES', graine=6, detail=1)
mur(pan((-276, 636, 0), (1,0,0)), 1200, R0-20, [], BV, 24, chants='')
L = Lot('Salle')
for Mx_, l in ((M, 1440), (pan((-276, 636, 0), (1,0,0)), 1200)): L.Mx = Matrix(); K = Lot('Frise', Mx_); K.boite(-l/2, l/2, -3, 1, 0, 20, 'carreau_ciment', '+y-z'); K.boite(-l/2, l/2, -2, 1, 150, 162, 'email_bleu', '+y'); K.boite(-l/2, l/2, -4, 1, 162, 166, 'laiton_mat', '+y'); K.fin()
L.prisme([(744, 38), (1166, 460), (744, 460)], 22, 'tole', Matrix.Translation((0, 0, 480)), True); L.barreau((744, 44, 474), (1160, 460, 474), 16, 14, 'fer_noir'); [L.boite(u-4, u+4, u-690, 460, 462, 481, 'fer_noir') for u in (850, 950, 1050)]
for y in (410, 836): L.trajet([(-276, y, 446), (1164 if y > 500 else 840, y, 446)], AR._I(26, 15), 'fer_noir')
L.fin(); voutains(-276, 744, 36, 1236, 482, 146); voutains(744, 1164, 460, 1236, 482, 140)
for x, y in ((200, 410), (600, 410), (200, 836), (600, 836), (930, 836)): fut((x, y, 2), 446, 11.)
fut((800, 410, 2), 480, 14.)
compte('salle, gros oeuvre')

# rangs de membres : trois files côté ouest, une rampe derrière les vitrines, une couronne autour de la colonne d'angle
rang((-262, 118, 0), 526, 7, 'bjbtjbj', 372, 34, .035, 0, 1, 1)                                   # vitrines de la rue
for i, (y, q, ph) in enumerate(((262, 'bbtb', .1), (560, 'jbjb', .35), (706, 'btbt', .6))): rang((-258, y, 0), 430, 4, q, 356, 36, .026+.004*i, ph, 10+i, 0)
rang((622, 118, 0), 110, 1, 'j', 372, 8, .035, .5, 21, 1, col=False)
T = Lot('Suspendus_chaussee'); g = G(33); T.cyl((1150, 480, 352), (1150, 806, 352), 1.8, 'acier_poli', 6); [T.boite(1148.6, 1151.4, y-1, y+1, 352, 484, 'fer_noir', '-z+z') for y in (500, 645, 790)]
[f(T, MB.pose((1150, y, 351), g.uniform(-30, 30)-(0 if f is MB.bras else -90)), g, 1) for f, y in ((MB.jambe, 540), (MB.bras, 610), (MB.jambe, 690))]; T.fin()
compte('rangs')
# couronne d'angle : roue de 60 dents folle sur la colonne, pignon de 14, huit bras rayonnants
zc = 330.; A = base3((800, 410, zc), UX, UZ); pr = MA._roue_dentee('Couronne_bras', Matrix(), A.translation, UZ, 2., 42, 6, 'laiton_mat', .02, 0., UX, bras=6); B_, ph = engrener(A, 2., 42, 14, math.radians(100), 0.); MA._roue_dentee('Pignon_couronne', Matrix(), B_.translation, UZ, 2., 14, 7, 'acier', -.02*42/14, ph, UX)
K = Lot('Couronne'); g = G(5)
for i in range(6):
    t = math.pi*i/3+.2; d = V3((math.cos(t), math.sin(t), 0)); K.barreau(V3((800, 410, zc-4))+d*26, V3((800, 410, zc-4))+d*112, 5, 5, 'fer_noir'); (MB.bras if i % 3 else MB.jambe)(K, MB.pose(V3((800, 410, zc-7))+d*106, math.degrees(t)+(0 if i % 3 else 90), 1.0), g, int(i % 3 == 0))
K.tube([(800+112*math.cos(t), 410+112*math.sin(t), zc-4) for t in np.arange(20)*math.pi/10], 2, 'laiton', 6, True); K.fin(pr)
q = B_.translation; K = Lot('Moteur_couronne'); K.cyl(q+UZ*2, q+UZ*70, 2.4, 'acier_poli', 7); K.rev([(16, 40), (18, 44), (18, 74), (12, 80), (12, 152)], q, UZ, 'peinture_verte', 12); K.rev([(17.8, 56), (19.4, 58), (17.8, 60)], q, UZ, 'laiton', 12, False); K.rev([(20, -6), (20, -4), (15, 0), (15, 5)][::1], (800, 410, zc-12), UZ, 'bronze', 12); K.fin(); C = Lot('Col_couronne'); C.col(690, 910, 300, 520, zc-115, zc); C.fin()
compte('couronne')

# comptoir à barreaux
Mc = pan((250, 1002, 0)); comptoir(Mc, 0, 560, 106, 60, graine=2); L = Lot('Barreaux', Mc)
for x0, x1, z0 in ((-278, -190, 108), (-190, -130, 146), (-130, 110, 108), (110, 176, 146), (176, 278, 108)):
    [L.cyl((u, 0, z0), (u, 0, 226), .9, 'fer_noir', 4, False) for u in np.linspace(x0, x1, max(2, round((x1-x0)/12)))]; L.boite(x0, x1, -2, 2, z0-1, z0+1.6, 'laiton_mat')
L.boite(-280, 280, -4, 4, 224, 230, 'fer_noir'); L.boite(-280, 280, -5, 5, 230, 234, 'laiton_mat'); [L.boite(u-3, u+3, -3, 3, 104, 230, 'laiton_mat') for u in (-280, -190, -130, 110, 176, 280)]; [L.cyl((u, 0, 230), (u, 0, 470), 1.4, 'fer_noir', 5) for u in (-240, 0, 240)]; L.col(-280, 280, -4, 4, 104, 232)
for x in (-160, 143): L.boite(x-24, x+24, -34, 14, 106, 108, 'laiton'); L.boite(x-30, x+30, -3, 3, 200, 214, 'email_blanc'); L.rev([(3, 0), (6, 2), (6.6, 5), (3, 9), (.4, 9.6)], (x+44, -24, 106), UZ, 'laiton', 10)
L.boite(-420, -280, -3, 3, 100, 106, 'laiton_mat'); [L.cyl((u, 0, 2), (u, 0, 102), 1.1, 'fer_noir', 5, False) for u in np.linspace(-416, -286, 11)]; L.boite(-526, -420, -3, 3, 2, 106, 'tole_rouillee'); L.col(-526, -280, -4, 4, 0, 110); L.fin()
affiche(Mc, -10, 128, 'tarif_bareme_pieces', 52, y=-1.2, graine=1); affiche(Mc, 226, 132, 'aff_tampon', 48, y=-1.2, graine=4); affiche(Mc, -234, 130, 'cons_crochets', 44, y=-1.2, graine=3)
rayonnage(pan((90, 1234, 0)), 0, 320, 280, 3, 46, graine=3); rayonnage(pan((425, 1234, 0)), 0, 210, 230, 3, 46, graine=8)
compte('comptoir')
# têtes et torses à l'est, balance romaine, banc
Mt = pan((790, 1234, 0)); Zt = rayonnage(Mt, 0, 250, 236, 5, 44, charge=False); T = Lot('Tetes'); g = G(8)
for i, z in enumerate(Zt[:4]):
    for u in np.linspace(694, 886, 4):
        if g.random() < .28: MB.tete(T, MB.pose((u+g.uniform(-4, 4), 1212, z+37), g.uniform(-28, 28)), g, 0, False, i == 2 and 760 < u < 800)
for x, y in ((1092, 1000), (1086, 912)): T.rev([(26, 2), (26, 6), (7, 12), (6, 66), (16, 70), (16, 73)], (x, y, 0), UZ, 'fonte', 10); MB.torse(T, MB.pose((x, y, 73), 70), g); T.col(x-22, x+22, y-22, y+22, 0, 140)
T.fin()
def balance(p):
    """balance romaine de pesée des membres : fût de fonte, fléau à couteau, crochet, contrepoids à cran, secteur gradué"""
    M = Matrix.Translation(V3(p)); L = Lot('Balance', M); L.rev([(34, 0), (34, 5), (14, 12), (8, 24), (6, 150), (9, 156), (9, 164)], (0,0,0), UZ, 'fonte', 12); L.boite(-13, 13, -4, 4, 160, 176, 'laiton_mat'); L.prisme([(26*math.cos(t), 26*math.sin(t)) for t in np.linspace(.3, math.pi-.3, 9)], 1.4, 'email_blanc', base3((0, -5, 172), UX, -UY)); L.boite(-26, 26, -30, 30, 12, 15, 'laiton'); L.col(-34, 34, -34, 34, 0, 170); L.fin()
    F = Lot('Fleau', M); F.barreau((-66, 0, 174), (84, 0, 174), 2.4, 5, 'laiton'); F.boite(-3, 3, -5, 5, 169, 180, 'acier_poli'); F.barreau((0, -6.6, 176), (0, -6.6, 196), 1.2, .6, 'encre', UY); F.rev([(7, -6), (7, 6)], (52, 0, 166), UX, 'fonte', 10); [F.boite(u-.3, u+.3, -1.6, 1.6, 176, 178, 'encre') for u in np.arange(10, 82, 6)]; F.cyl((-64, 0, 173), (-64, 0, 150), .8, 'acier', 5); MB.bras(F, MB.pose((-64, 0, 150), 90), G(77), 1); anime(F.fin(), M, (0, 0, 174), UY, 'bat', .16, .045, nom='fleau')
    ancre('interaction', V3(p)+V3((0, -40, 110)), -UY, action='peser_membre')
balance((730, 696, 2))
# la cuve de 1,5 kg, plombée, sous cloche
def cuve(p):
    M = Matrix.Translation(V3(p)); L = Lot('Cuve_vitrine', M); L.rev([(44, 0), (44, 6), (36, 12), (24, 20), (20, 34), (18, 70), (24, 84), (34, 90), (34, 95), (30, 96)], (0,0,0), UZ, 'fonte', 16); L.rev([(34.4, 88), (36, 90), (36, 94), (34, 95.4)], (0,0,0), UZ, 'laiton', 16, False); L.rev([(27, 95), (27, 97), (.1, 97.4)], (0,0,0), UZ, 'email_bleu', 14, False)
    L.rev([(3, 97), (5.4, 98.5), (7.6, 101), (7.6, 122), (5.4, 125), (2, 126.4)], (0,0,0), UZ, 'cuivre', 14); [L.rev([(7.5, z-1.2), (8.2, z-1), (8.2, z+1), (7.5, z+1.2)], (0,0,0), UZ, 'laiton', 14, False) for z in (104, 111.5, 119)]; L.rivets([(8.3*math.cos(t), 8.3*math.sin(t), 111.5) for t in np.arange(12)*math.pi/6][:0], UZ, .3)
    L.cyl((0, 0, 126), (0, 0, 131), 1.5, 'laiton', 10); L.rev([(2.2, -3.4), (2.2, 3.4)], (0, 0, 131), UX, 'laiton', 10); L.cyl((0, 0, 132), (0, 0, 137), .6, 'acier', 6); L.tube([(4*math.cos(t), 4*math.sin(t), 137) for t in np.arange(14)*math.pi/7], .5, 'peinture_rouge', 6, True); L.boite(-4, 4, -.4, .4, 136.7, 137.3, 'peinture_rouge')
    L.tube([(3.6, -1, 137), (5.6, -3.2, 131), (6.2, -6, 124), (5.8, -8.4, 119)], .16, 'acier', 4); L.rev([(1.5, -.5), (1.5, .5)], (5.6, -9, 117.6), -UY, 'fonte', 10); L.rev([(2.2, 0), (2.4, 1), (2, 1.3)], (0, -7.4, 115), -UY, 'laiton', 12); L.rev([(1.9, 1.2), (.1, 1.3)], (0, -7.4, 115), -UY, 'email_blanc', 12, False)
    L.rev([(21, 97), (22, 97.4), (22, 100), (21, 100.4)], (0,0,0), UZ, 'laiton', 16, False); L.rev([(20.6, 98), (20.6, 132), (18.6, 143), (12.6, 151), (4, 155), (.2, 155.6)], (0,0,0), UZ, 'verre', 16, False); L.rev([(2, 155), (1.4, 157), (3, 160), (2.4, 163), (.2, 164)], (0,0,0), UZ, 'laiton', 10); L.col(-40, 40, -40, 40, 0, 165); L.fin()
    plaque_id(V3(p)+V3((0, -26, 98.6)), V3((0, -.7, .7)), [('180 TH', 3.4), ('CUVE 1,5 kg', 1.7), ('PLOMBÉE', 1.3)], 19, 9, 'email_blanc'); plaque_id(V3(p)+V3((0, -18.4, 60)), -UY, [('PROPRIÉTÉ', 1.7), ('DE LA FONDERIE', 1.7)], 17, 7)
    lampe(V3(p)+V3((0, 0, 236)), 130, portee=5, d=(0,0,-1), angle=60, groupe='atelier'); ancre('interaction', V3(p)+V3((0, -46, 118)), -UY, action='cuve', prix=180)
cuve((400, 640, 2)); L = Lot('Lampe_cuve'); L.cyl((400, 640, 243), (400, 640, 486), .8, 'fer_noir', 5); L.rev([(17, 236), (17.6, 238), (7, 246), (3, 254), (.5, 256)], (400, 640, 0), UZ, 'laiton_mat', 14, False); L.rev([(4, 238), (4, 244)], (400, 640, 0), UZ, ('lampe', 1.), 8); L.fin()
for x, y, c in ((88, 410, 150), (380, 280, 150), (88, 836, 150), (380, 900, 150), (954, 860, 150)): suspension((x, y, 481.5), c, 120, 8.5)
paroi_chaude(pan((-276, 636, 0), (1,0,0))); affiche(M, 880-444+75, 176, 'tarif_tampon', 40, graine=5); affiche(M, 1100-444, 170, 'ref_tare', 50, graine=7); affiche(pan((-276, 636, 0), (1,0,0)), -230, 172, 'aff_garant', 70, graine=6)
[ancre('chemin', (x, y, 2), id=i, liens=l) for x, y, i, l in ((400, 90, 'mag_entree', 'mag_lane'), (400, 480, 'mag_lane', 'mag_entree,mag_cuve,mag_est'), (560, 640, 'mag_cuve', 'mag_lane,mag_guichet'), (400, 904, 'mag_guichet', 'mag_cuve,mag_ouest,mag_fond'), (0, 904, 'mag_ouest', 'mag_guichet'), (1000, 590, 'mag_est', 'mag_lane,mag_fond'), (1000, 930, 'mag_fond', 'mag_est,mag_porte,mag_guichet'), (1000, 1100, 'mag_porte', 'mag_fond'))]
[ancre('file', (393+100*0, 880-75*i, 2), UY, rang=i) for i in range(2)]; ancre('poste', (980, 760, 2), -UY, metier='estimateur')
# banc des vendeurs : on y dévisse sa pièce en attendant la pesée ; postes et guichet
L = Lot('Banc_vente'); L.boite(70, 250, 276, 322, 44, 50, 'tole'); L.boite(68, 252, 274, 280, 48, 52, 'laiton_mat'); [L.boite(u-4, u+4, 280, 318, 0, 45, 'fonte', '-z') for u in (84, 236)]; L.boite(84, 236, 296, 302, 14, 18, 'fer_noir'); L.boite(206, 236, 284, 312, 49, 52, 'peinture_rouge', '-z'); L.col(70, 250, 276, 322, 0, 50); L.fin()
[ancre('assise', (x, 299, 50), -UY) for x in (110, 200)]; ancre('interaction', (90, 960, 110), -UY, action='vendre_piece'); ancre('poste', (90, 1080, 2), -UY, metier='comptoir')
compte('mobilier')

# ================================================================ quai de vapeur (ouest, bas) : la machine se voit derrière l'abri du tramway
Mo = dec(AV, x=-585); bm = baie(55, 84, 330, 330, 'arc', 46, verre='verre'); mur(Mo, 570, R0, [bm]); soubassement(Mo, 570, 90, 7, 'pierre', [bm]); verriere(Mo, bm, (66, 70), fond=False, graine=2)
loge(dec(AV, x=-530), 0, 40, 390, 420, 250, 33); L = Lot('Nez_loge'); L.boite(-725, -335, -.4, 40, 34, 38.6, 'fonte'); L.boite(-88, 528, -.4, 40, R0-3, R0+1.4, 'fonte'); L.fin(); eng = machine_a_volant(dec(AV, x=-530), -92, 40, 84, 150, tours=.4)
[pil(Mo, x, 0, R0-70, 44, 16) for x in (-142, 256)]; corniche(Mo, 570, R0-62, 38, 66, 'brique', detail=0)
Mg = GA(665); bs = [baie(x, 24, 88, 44, 'droit') for x in (150, -40)]; bh = [baie(x, 150, 104, 130, 'arc') for x in (150, -210)]; mur(Mg, 670, R0, bs+bh, linteau='fer'); [soupirail(Mg, b, graine=i, vapeur_=i == 0) for i, b in enumerate(bs)]; fen(Mg, bh, (3, 3), 1, graine=4, allumee=1.); [pil(Mg, x, 0, R0-50, 40, 9) for x in (-310, 40, 245)]; corniche(Mg, 670, R0-44, 24, 48, 'brique', detail=0)
veine(Mg); purge(Mg, 262, 330, 70, 2); compteur(Mg, -90, 150, .8, graine=8); bouche_purge(Mg, 262); rapiecage(Mg, -120, 60, 70, 46, graine=4)
terrasse(-870, -300, 0, 332, R0, 0, col=True); terrasse(-1200, -300, 330, 1000, R0, 0)
L = Lot('Costiere'); [L.boite(-846, -334, y-10, y+10, R0-2, R0+62, 'brique', '-z') for y in (420, 930)]; [L.boite(x-10, x+10, 420, 930, R0-2, R0+62, 'brique', '-z') for x in (-836, -344)]; L.fin(); verriere_halle(-836, -344, 420, 930, R0+64, 176, 164, graine=5, detail=0)
balancier((-590, 150, R0), 150, 196, 12, .2); lisses([(-864, 12, R0), (-306, 12, R0)], 100, 140, main='laiton_mat', col=True)
compte('quai de vapeur')

# tour d'eau, à l'angle de la venelle
def tour_eau():
    F = faces(330, 330, -1035, 0); h = 930.; Z3 = (40, 350, 640)
    for k, (Mx, w) in F.items():
        z0 = 0. if k in ('avant', 'gauche') else R0; B = [b for b in ([baie(0, 120, 60, 190, 'cintre'), baie(0, 392, 84, 210, 'cintre'), baie(0, 676, 124, 150, 'arc')] if k != 'gauche' else [baie(62, 380, 60, 160, 'cintre'), baie(-62, 380, 60, 160, 'cintre'), baie(0, 676, 124, 150, 'arc')]) if b['z'] > z0]; mur(Mx, w, h-z0, B, z=z0, detail=0, arcs='refractaire', pas=240); [fen0(Mx, b, 2 if b['l'] < 90 else 3, 4, .7, i+len(k)) for i, b in enumerate(B)]
        if z0 == 0: soubassement(Mx, w, 80, 8, 'pierre', [], onglets='gd', detail=0)
        for u in (-146, 146): L = Lot('Harpe', Mx); L.boite(u-19, u+19, -9, 1, max(z0, 78), h-62, 'brique', '+y-z'); L.boite(u-22, u+22, -12, 1, h-76, h-60, 'pierre', '+y'); L.fin()
        [bandeau(Mx, w, q, 'pierre', 'larmier', B, 'gd') for q in (346, 640) if q > z0]; corniche(Mx, w, h-62, 28, 60, 'brique', 'gd', pas=110, detail=0)
    L = Lot('Plate_forme'); L.boite(-1210, -860, -10, 340, h-3, h+5, 'fonte'); L.fin(); lisses([(-1206, -6, h+4), (-864, -6, h+4), (-864, 336, h+4), (-1206, 336, h+4)], 86, 170, True); citerne((-1035, 165, h+4), 112, 190, 84, 'cuivre', graine=2)
tour_eau()
L = Lot('Refoulement'); L.tube(coudes([(-740, 150, R0), (-740, 150, R0+34), (-860, 90, R0+34), (-860, 90, R0+34)][:3], 14), 5, 'cuivre', 8); L.tube(coudes([(-856, 100, R0+34), (-856, 100, 1010), (-1035, 100, 1010)], 14), 5, 'cuivre', 8, bouts=True); L.fin()
compte("tour d'eau")

# ================================================================ halle des rails : pignon sur rue, grande baie, bielle qui pousse les rangs
xh, lh = 220., 1040.; H = halle(AV, xh, lh, 1300, 546, 330, 'pignon', R0, '', debord=50, style='presses', graine=6)
for k, Bk in (('gauche', [baie(x, 90, 120, 260, 'arc') for x in (-470, -190, 60, 340)]), ('arriere', [baie(x, 120, 110, 260, 'arc') for x in (150, 330)])):
    q, w = H['faces'][k]; mur(q, w, 546, Bk, detail=0, linteau='fer', pas=240); [fen0(q, b, 3, 5, .8, 70+i) for i, b in enumerate(Bk)]; bandeau(q, w, 0, 'pierre', 'larmier'); [pil(q, x, 0, 540, 40, 14, False) for x in ((-620, -330, -65, 200, 620) if k == 'gauche' else (490, 240))]
gouttiere(H['faces']['gauche'][0], 1300, 512, 34, 'zinc')
Mh = dec(AV, x=xh, z=R0); ba = baie(0, 46, 560, 452, 'arc', 150, verre='verre'); bl = [baie(s*400, 70, 96, 250, 'arc') for s in (-1, 1)]; mur(Mh, lh, 546, [ba]+bl); verriere(Mh, ba, (80, 88), fond=False, graine=8, usure=.05); fen(Mh, bl, (2, 5), 1, graine=6, allumee=1.)
[pil(Mh, x, 0, 500, 46, 18) for x in (-492, -312, 312, 492)]; bandeau(Mh, lh, 12, 'pierre', 'larmier'); bandeau(Mh, lh, 512, 'pierre', 'dents')
[oeil_de_boeuf(Mh, b, graine=3) for b in ()]
loge(dec(AV, x=xh), 0, R0+4, 620, 530, 300, 33, BV, 200)
def bielle_rails():
    """roue de 64 dents menée par un pignon de 14 ; son maneton glisse dans un cadre vertical soudé à la tringle des jambes : la rotation devient un va-et-vient exact de 2 x 50 cm"""
    y = 190.; c = V3((xh-20, y, 700)); w = .035; am = 50.; A = base3(c, UX, -UY); r1 = MA._roue_dentee('Roue_rails', Matrix(), c, -UY, 2., 64, 9, 'laiton_mat', w, 0., UX, bras=6); B, ph = engrener(A, 2., 64, 14, math.radians(205)); MA._roue_dentee('Pignon_rails', Matrix(), B.translation, -UY, 2., 14, 11, 'acier', -w*64/14, ph, UX)
    V = Lot('Maneton'); V.cyl(c+UX*am-UY*3, c+UX*am-UY*26, 4.4, 'acier_poli', 8); V.boite(am-14, am+14, -9, 9, 4, 9, 'fonte', T=A); V.boite(-7, 7, -7, 7, 14, 24, 'bronze', T=A@Matrix.Translation((am, 0, 0))); V.fin(r1)
    T = Lot('Cadre_rails'); zt = 940.; yb = y-19
    for u in (-10, 10): T.boite(c.x+u-3, c.x+u+3, yb-4, yb+4, c.z-78, zt, 'acier_poli')
    [T.boite(c.x-16, c.x+16, yb-5, yb+5, q-4, q+4, 'acier') for q in (c.z-78, c.z+78)]; T.cyl((xh-250, yb, zt), (xh+250, yb, zt), 3, 'acier_poli', 8); g = G(60)
    for u, k in ((-196, 'j'), (-146, 'b'), (-96, 'j'), (76, 'b'), (132, 'j'), (188, 'b')): (MB.jambe if k == 'j' else MB.bras)(T, MB.pose((xh+u, yb-4, zt-2), g.uniform(-30, 30)+(0 if k == 'j' else -90), 1.42), g, 0)
    for u in (-225, 0, 225): T.boite(xh+u-9, xh+u+9, yb-3, yb+3, zt, zt+26, 'fonte'); [T.rev([(6, 0), (7.4, 1), (7.4, 4)], (xh+u+k*7, yb+s*2, zt+30), UY*s, 'acier', 6) for k in (-1, 1) for s in (-1, 1)]
    O = T.fin(); anime(O, Matrix(), (xh, yb, zt), UX, 'glisse', w, am, .25, nom='rails')
    L = Lot('Bati_rails'); L.trajet([(xh-300, yb, zt+23), (xh+300, yb, zt+23)], AR._I(16, 9), 'fer_noir'); [L.boite(xh+u-4, xh+u+4, yb-3, yb+3, zt+30, 1041, 'fer_noir') for u in (-280, 0, 280)]
    for q in (c, B.translation): MA._palier(L, q+UY*16, UY, 6, q.z-R0-2); L.cyl(q-UY*2, q+UY*30, 5.4, 'acier_poli', 8)
    q = B.translation; L.cyl(q+UY*28, (q.x, 336, q.z), 4, 'acier_poli', 7); L.fin(); lampe((xh, 110, 1010), 260, portee=9, d=(0,.3,-1), angle=150, groupe='atelier')
bielle_rails(); compte('halle des rails')
# mur est de la halle, vu à travers la cage
Mr = pan((740, 230, R0), (1,0,0)); bq = [baie(-80, 70, 110, 250, 'arc'), baie(90, 60, 100, 300, 'arc')]; mur(Mr, 460, 546, bq, arcs='brique', detail=0, pas=300); fen(Mr, bq, (3, 5), 0, graine=9, allumee=.9); mur(pan((740, 880, 864), (1,0,0)), 840, 186, [], suie=.5); bandeau(pan((740, 880, 0), (1,0,0)), 840, 1000, 'pierre', 'plat')
gouttiere(pan((740, 650, 0), (1,0,0)), 1300, R0+512, 34, 'zinc')
# enseigne
L = Lot('Chassis_enseigne', dec(AV, x=xh, z=R0+2)); L.boite(-452, 452, -30, -25, -26, 34, 'peinture_noire'); L.suit([(-452, -26), (452, -26), (452, 34), (-452, 34)], [(24, -4), (33, -4), (33.6, 0), (29, 1)], 'laiton_mat', True); [L.boite(u-2, u+2, -26, 1, q-2, q+2, 'fer_noir') for u in (-430, -150, 150, 430) for q in (-14, 26)]; L.fin()
texte('MAGASIN DES PIÈCES', dec(AV, x=xh, z=R0+6)@AR._ga(0, 0, -30), 58, 'laiton', 1.6)
[applique(AV, x, R0+52, 'col', 90, 7, 48, i) for i, x in enumerate((-60, 500))]
compte('enseigne')

# ================================================================ cage de levage d'angle
def cage():
    P = [(802, 24), (1176, 24), (1176, 410), (800, 410)]; zp, zh = 636., 1816.; L = Lot('Cage')
    for i, (x, y) in enumerate(P[:3]):                                                  # pieds de fonte
        L.boite(x-26, x+26, y-24 if y < 100 else y-26, y+26, -2, 12, 'pierre', '-z'); L.rev([(23, 11), (24, 20), (19, 30), (18, 100), (20, 104), (20, 110), (16.5, 116), (14.5, zp-70), (18, zp-62), (18, zp-52), (24, zp-30), (24, zp-18)], (x, y, 0), UZ, 'fonte', 12); L.col(x-20, x+20, y-20, y+20, 0, zp); L.boite(x-24, x+24, y-24, y+24, zp-20, zp-12, 'fonte')
    for x, y in P: pylone(L, x, y, zp-14 if (x, y) != P[3] else R0-24, zh, 34, 186)
    for (a, b), (c, d) in zip(P, P[1:]+P[:1]):                                         # ceintures
        for z, h in ((zp, 26), (1236, 16), (zh, 26)): L.trajet([(a, b, z-h/2), (c, d, z-h/2)], AR._I(h, 12), 'fer_noir')
    for (a, b), (c, d) in ((P[0], P[1]), (P[1], P[2])):                                 # tirants croisés à lanterne, sur les deux faces de rue
        for z0, z1 in ((zp+12, 1224), (1250, zh-16)):
            for s in (0, 1): u, v = ((a, b), (c, d)) if s else ((c, d), (a, b)); L.cyl((*u, z0), (*v, z1), 1.5, 'acier', 5, False)
            m = V3(((a+c)/2, (b+d)/2, (z0+z1)/2)); L.rev([(11, -3), (13, -2), (13, 2), (11, 3)], m, (0, 1, 0) if b == d else (1, 0, 0), 'laiton_mat', 12)
    # linteaux d'angle (portent les plaques de rue) et consoles
    L.boite(816, 1162, 2, 14, 284, 344, 'fer_noir'); [L.boite(816, 1162, -3, 16, q-3, q+3, 'fer_noir') for q in (284, 344)]; L.boite(1184, 1195, 40, 396, 284, 344, 'fer_noir'); [L.boite(1180, 1199, 40, 396, q-3, q+3, 'fer_noir') for q in (284, 344)]
    [L.boite(u-2, u+2, -2, 15, 286, 342, 'fer_noir', '-z+z') for u in (826, 988, 1130)]; [L.boite(1182, 1198, v-2, v+2, 286, 342, 'fer_noir', '-z+z') for v in (190, 390)]
    texte('OPTIQUE 40 TH', Matrix.Translation((906, 1.95, 312))@AR._ga(0, 0, 0), 22, 'laiton', .3); texte('AVANT-BRAS 90 TH', DR(296, 311, 1195.4)@AR._ga(0, 0, 0), 22, 'laiton', .3)
    L.boite(1164, 1196, -24, 12, 734, 766, 'fonte'); L.barreau((1180, 8, 700), (1180, -20, 736), 6, 8, 'fonte')                                       # siège de l'oeil de rue
    for x in np.linspace(850, 1130, 4): L.trajet([(x, 24, zp-9), (x, 410, zp-9)], AR._I(16, 9), 'fer_noir')
    L.fin(); plancher(800, 1180, 20, 414, zp+16, solives=False, pas=(127, 131), graine=3); lisses([(806, 26, zp+16), (1174, 26, zp+16), (1174, 406, zp+16)], 104, 124, main='laiton_mat', col=True, croix=True)
    L = Lot('Marches'); [L.boite(812, 888, 414+28*i, 446+28*i, zp-4-24*i-3, zp-4-24*i, 'plaque_sol') for i in range(0)]; L.fin()
    # tête : cabine du treuil en débord, pyramide de zinc
    Z = zh+14; c = V3((988, 217, 0)); a, b = 214., 218.
    K = Lot('Cabine'); K.boite(988-a-12, 988+a+12, 217-b-12, 217+b+12, Z-6, Z+4, 'fer_noir'); [K.barreau((988+sx*(a-26), 217+sy*(b-26), Z-70), (988+sx*(a+8), 217+sy*(b+8), Z-4), 9, 9, 'fer_noir') for sx in (-1, 1) for sy in (-1, 1)]; K.fin()
    for d, l in (((0,-1,0), 2*a), ((1,0,0), 2*b), ((0,1,0), 2*a), ((-1,0,0), 2*b)):
        o = V3((988, 217, Z))+V3((d[0]*a, d[1]*b, 0)); q = pan(o, d); n = 3; Bs = [baie(-l/2+l*(i+.5)/n, 26, l/n-34, 92, 'droit', nu=True, prof=13) for i in range(n)]; mur(q, l, 140, Bs, 'tole', 14, detail=0, col=False); [fen0(q, bb, 3, 2, 1., i+int(d[0]*5), 6) for i, bb in enumerate(Bs)]; K = Lot('Couvre_joints', q); [K.boite(u-4, u+4, -3, 1, 0, 140, 'fer_noir', '+y-z') for u in np.linspace(-l/2+4, l/2-4, n+1)]; [K.boite(-l/2-3, l/2+3, -4, 1, a_, a_+8, 'fer_noir', '+y') for a_ in (0, 122)]; K.fin()
    T = Lot('Toit_cage', Matrix.Translation((988, 217, 0))); e = math.sqrt(2); zz = Z+138; Rr = [(250*e, zz-12), (250*e, zz), (196*e, zz+40), (60*e, zz+196), (34*e, zz+212), (34*e, zz+218)]; RT = Matrix.Rotation(math.pi/4, 4, 'Z'); T.rev(Rr, (0,0,0), UZ, 'zinc', 4, True, RT)
    for i in range(4):
        t = math.pi/4+i*math.pi/2; [T.barreau((r*math.cos(t), r*math.sin(t), z+1), (r2*math.cos(t), r2*math.sin(t), z2+1), 9, 7, 'cuivre') for (r, z), (r2, z2) in zip(Rr[1:], Rr[2:-1])]; D = Matrix.Rotation(i*math.pi/2, 4, 'Z')
        for u in np.arange(-150, 151, 50): m = max(abs(u)*1., 60); f = (196-m)/136; pa = D@V3((u*1.2, -249, zz+1)); pb = D@V3((u, -196, zz+41)); T.barreau(pa, pb, 3, 5, 'zinc'); f > .05 and T.barreau(pb, D@V3((u, -196+136*f, zz+40+156*f)), 3, 5, 'zinc')
    T.rev([(30, zz+216), (30, zz+220), (22, zz+224), (22, zz+248), (32, zz+252), (4, zz+270), (3, zz+278), (6, zz+282), (.4, zz+290)], (0,0,0), UZ, 'cuivre', 10); T.fin()
    # treuil sous la cabine : tambour, roue de 30, pignon de 14 à l'arrêt, frein
    W = Lot('Treuil'); zt = zh-54; W.rev([(24, -52), (24, -48), (16, -47), (16, 47), (24, 48), (24, 52)], (988, 217, zt), UX, 'fonte', 14); [W.rev([(16.8, k*7-2.6), (17.8, k*7), (16.8, k*7+2.6)], (988, 217, zt), UX, 'acier', 12, False) for k in range(-4, 5)]; [W.boite(988+s*66-6, 988+s*66+6, 205, 229, zt-10, zh+12, 'fonte') for s in (-1, 1)]; W.cyl((912, 217, zt), (1086, 217, zt), 4, 'acier_poli', 8); W.fin()
    A = base3((1070, 217, zt), UY, UX); MA._roue_dentee('Roue_treuil', Matrix(), A.translation, UX, 2., 30, 8, 'laiton_mat', 0., 0., UY); B, ph = engrener(A, 2., 30, 14, math.radians(160)); MA._roue_dentee('Pignon_treuil', Matrix(), B.translation, UX, 2., 14, 9, 'acier', 0., ph, UY); W = Lot('Contre_arbre'); W.cyl(B.translation-UX*30, B.translation+UX*30, 3, 'acier_poli', 7); [W.boite(B.translation.x+s*22-4, B.translation.x+s*22+4, B.translation.y-6, B.translation.y+6, zt-4, zh+12, 'fonte') for s in (-1, 1)]; W.fin()
    # jambe de colosse, pendue, qui balance d'un degré
    zc = 1590.; J = Lot('Colosse', Matrix.Translation((988, 217, zc))@Matrix.Rotation(math.radians(74), 4, 'Z')@Matrix.Scale(1.45, 4)); MB.colosse(J); [J.cyl((s*7, 0, -4), (s*7, 0, (zt-zc-9)/1.45), 1.5, 'acier', 5) for s in (-1, 1)]; J.rev([(17, -5), (20, -4), (20, 4), (17, 5)], (0, 0, 14), UY, 'peinture_rouge', 14); O = J.fin(); anime(O, Matrix(), (988, 217, zt-16), (1, 1, 0), 'bat', .13, .012, nom='colosse')
    for x, y in ((820, 40), (1158, 392)): lampe((x, y, zp+60), 190, portee=10, d=V3((988-x, 217-y, 330)), angle=80, groupe='rue'); Q = Lot('Projecteur'); d = V3((988-x, 217-y, 330)).normalized(); Q.rev([(6, -14), (13, -6), (15, 6), (15, 8)], (x, y, zp+60), d, 'laiton_mat', 10); Q.rev([(13.6, 5), (.1, 6)], (x, y, zp+60), d, ('lampe', .9), 10, False); Q.boite(x-2, x+2, y-2, y+2, zp+14, zp+56, 'fer_noir'); Q.fin()
cage(); suspension((943, 170, 627), 92, 130, 9, 'rue'); compte('cage de levage')

# ================================================================ aile à sheds sur la chaussée
Ma = DR(880, R0); bw = [baie(-330, 60, 104, 214, 'arc'), baie(-196, 60, 104, 214, 'arc'), baie(20, 50, 200, 236, 'arc', 40), baie(200, 60, 90, 200, 'arc'), baie(330, 60, 90, 200, 'arc')]; mur(Ma, 840, HN, bw, detail=0, pas=300); [fen0(Ma, b, 5 if b['l'] > 150 else 3, 5, .9, 20+i) for i, b in enumerate(bw[:4])]; fenetre_muree(Ma, bw[4], graine=3)
[pil(Ma, x, 0, 300, 40, 14) for x in (-398, -110, 146, 398)]; bandeau(Ma, 840, 2, 'pierre', 'larmier'); corniche(Ma, 840, 302, 30, 58, 'brique', detail=0); palan_roulant(DR(880), -404, 404, R0+262, 76, 120, 44, 'jambe', 400)
Ms = pan((970, 460, R0)); bc = baie_porte(-60, 'P3', z=0, nu=True); bc['passe'] = False; bd = baie(110, 100, 110, 160, 'arc'); mur(Ms, 460, HN, [bc, bd], detail=0, pas=300); vantail(Ms, bc, 'peinture_rouge'); fenetre(Ms, bd, (3, 4), graine=8, allumee=1.)
L = Lot('Terrasse_angle'); L.prisme([(742, 2), (1198, 458), (742, 458)], 10, 'zinc', Matrix.Translation((0, 0, R0-6))); L.col(742, 1198, 230, 458, R0-10, R0+4); L.fin()
sheds(740, 1200, 460, 1300, R0+HN, 4, 156, graine=4)
compte('aile a sheds')

# ================================================================ tour des réserves : six niveaux
TX0, TX1, TY0, TY1 = 300., 1200., 1300., 1945.; ZT = R0+4*HN; NZ = [R0+HN*i for i in range(4)]
def lanterneau_reserve(z):
    """lanterneau du comble des treuils : lames d'aération, l'air chaud des réserves sort là"""
    L = Lot('Lanterneau'); x0, x1, y0, y1 = 800, 1060, 1480, 1760; L.boite(x0, x1, y0, y1, z-2, z+20, 'tole', '-z'); L.boite(x0+16, x1-16, y0+16, y1-16, z+18, z+84, 'trou', '-z+z'); [L.boite(x0+6, x1-6, y0+6, y1-6, q, q+3, 'zinc') for q in (z+34, z+50, z+66)]; [L.boite(x-4, x+4, y-4, y+4, z+18, z+84, 'fonte', '-z+z') for x in (x0+8, x1-8) for y in (y0+8, y1-8)]; L.add('zinc', [(x0-10, y0-10, z+82), (x1+10, y0-10, z+82), (x1+10, y1+10, z+82), (x0-10, y1+10, z+82), (930, y0+70, z+122), (930, y1-70, z+122)], [(0,1,4), (1,2,5,4), (2,3,5), (3,0,4,5), (3,2,1,0)]); L.fin(); vapeur((930, y0-8, z+60), (0, -1, .3), .7, .4, .6, 'chaleur')
def reserves():
    # chaussée : fente vitrée de trois étages où pendent les jambes de réserve, à côté des portes de levage
    M = DR((TY0+TY1)/2); l = TY1-TY0; bp = baie_porte(80, 'P4', nu=False); bg = baie(-168, NZ[0]+300, 176, 900, 'cintre', verre='verre'); bb = baie(-168, 150, 130, 200, 'arc'); D = [dict(baie_porte(120, 'P3', z=z+2), passe=False, appui=None) for z in NZ]; mur(M, l, ZT, [bp, bg, bb]+D, linteau='fer', pas=240, detail=0)
    porte(M, bp, 'fermee', 'peinture_rouge', matricule='4219', graine=15, detail=1); fen(M, [bb], (4, 5), 1, graine=17, allumee=1.); [vantail(M, d, ('peinture_verte', 'peinture_rouge', 'peinture_verte', 'tole_rouillee')[i]) for i, d in enumerate(D)]
    L = Lot('Fente', M); u0, u1, z0 = -256, -80, bg['z']; C = contour(bg, 0, 8); L.add('vitre_sale', [(u, 12, w) for u, w in contour(dict(bg, l=170, h=896, f=85), 0, 8) if w > z0+800], [tuple(range(len([1 for u, w in contour(dict(bg, l=170, h=896, f=85), 0, 8) if w > z0+800])))])
    [L.boite(u-2.2, u+2.2, 8, 15, z0, AR._haut(bg, u), 'fer_noir', '+y-z+z') for u in (-253, -197, -139, -83)]; [L.boite(u0, u1, 7, 15, q-2, q+2, 'fer_noir', '+y-x+x') for q in np.arange(z0+3, z0+815, 90)]; g = G(81)
    for i in range(3):
        for q in range(9): L.add('verre' if g.random() < .78 else 'vitre_sale', [(u, 13, w) for u, w in ((-253+i*57, z0+90*q), (-196+i*57, z0+90*q), (-196+i*57, z0+90*q+90), (-253+i*57, z0+90*q+90))], [(0,1,2,3)])
    L.boite(u0-20, u1+20, 120, 126, z0-10, z0+905, 'brique_vernissee', '+y'); [L.boite(*sorted((u, u+s*6)), 30, 124, z0-10, z0+905, 'brique_vernissee', '-z') for u, s in ((u0-14, -1), (u1+14, 1))]; L.boite(u0-20, u1+20, 0.5, 126, z0-12, z0-4, 'fonte'); L.boite(u0-20, u1+20, 30, 126, z0+900, z0+906, 'fer_noir')
    for q in (z0+270, z0+545, z0+800): L.cyl((u0-10, 66, q), (u1+10, 66, q), 2.4, 'acier_poli', 6); [(MB.jambe if (k+int(q)) % 3 else MB.bras)(L, MB.pose((u0+30+k*39, 66, q), g.uniform(-40, 40), 1.5), g, 0) for k in range(4)]
    L.fin(); [lampe(M@V3((-168, 40, q)), 150, portee=6, groupe='atelier') for q in (z0+250, z0+640)]
    soubassement(M, l, 110, 8, 'pierre', [bp], detail=0); [pil(M, x, 0, ZT-70, 54, 16) for x in (-294, 296)]; pil(M, -30, 0, ZT-70, 40, 14); [bandeau(M, l, z-8, 'pierre', 'larmier', D+[bg]) for i, z in enumerate(NZ)]; palan0(M, 120, ZT-50, 78, 420)
    def recettes(M, x): L = Lot('Recettes', M); [L.boite(x-62, x+62, -34, 1, z-5, z+1, 'plaque_sol', '+y') for z in NZ]; [L.barreau((u, -30, z-4), (u, 0, z-40), 4, 4, 'fer_noir') for z in NZ for u in (x-56, x+56)]; L.fin()
    recettes(M, 120)
    # rue arrière : arcatures aveugles, une travée de portes, baies inégales
    M = AR_((TX0+TX1)/2, TY1); l = TX1-TX0; bp = baie_porte(310, 'P4', nu=False); B = [baie(-240, NZ[0]+76, 210, 222, 'arc', 40), baie(-320, NZ[1]+76, 110, 200, 'arc'), baie(-160, NZ[1]+76, 110, 200, 'arc'), baie(-240, NZ[2]+76, 210, 222, 'arc', 40), baie(-240, NZ[3]+70, 170, 170, 'rond'), baie(290, NZ[0]+76, 130, 210, 'arc'), baie(290, NZ[1]+76, 130, 500, 'cintre'), baie(290, NZ[3]+90, 130, 170, 'arc')]; D = [dict(baie_porte(60, 'P3', z=z+2), passe=False, appui=None) for z in NZ]; bb = [baie(x, 150, 110, 190, 'arc') for x in (-320, -160, 60)]; mur(M, l, ZT, [bp]+B+D+bb, linteau='fer', pas=240, detail=0)
    porte(M, bp, 'fermee', 'peinture_verte', matricule='4220', graine=17, detail=1)
    for i, b in enumerate(B+bb): fenetre_muree(M, b, graine=i) if i in (2, 9) else oeil_de_boeuf(M, b, 3, 1., detail=0) if b['genre'] == 'rond' else fenetre(M, b, (3, 4), detail=1, graine=40+i, allumee=.8) if i > 7 else fen0(M, b, 3 if b['l'] < 140 else 5, 4 if b['h'] < 300 else 8, .6, 40+i)
    [vantail(M, d, ('peinture_rouge', 'peinture_verte', 'tole_rouillee', 'peinture_rouge')[i]) for i, d in enumerate(D)]; soubassement(M, l, 110, 8, 'pierre', [bp], detail=0); [pil(M, x, 0, ZT-70, 54, 16) for x in (-420, -40, 160, 420)]; [bandeau(M, l, z-8, 'pierre', 'larmier', D+B) for i, z in enumerate(NZ)]; palan0(M, 60, ZT-50, 78, 760)
    recettes(M, 60); tuyau_pluie(M, 436, 0, ZT-60); applique(M, 310, 372, 'abat', 80, 8, graine=6); affiche(M, 160, 160, 'ref_40_jours', 44, y=-15, graine=3)
    # cour
    M = GA((TY0+TY1)/2, 0, TX0); l = TY1-TY0; D = [dict(baie_porte(-10, 'P3', z=z+2, nu=True), passe=False) for z in (0, *NZ)]; B = [baie(-230, z+90, w, 190, 'arc') for z, w in ((60, 100), (NZ[1], 100), (NZ[3], 84))]+[baie(200, NZ[2]+90, 100, 190, 'arc')]; mur(M, l, ZT, D+B, linteau='fer', pas=240, detail=0); [vantail(M, d, 'tole_rouillee' if i == 2 else 'peinture_verte') for i, d in enumerate(D)]; [fen0(M, b, 3, 4, .6, 60+i) for i, b in enumerate(B)]; soubassement(M, l, 90, 6, 'pierre', [], detail=0); [bandeau(M, l, z-8, 'pierre', 'plat', D) for z in NZ]; monte_charge(M, -10, 2, NZ[3], 150, 112, 60, niveaux=NZ[:1]); [pil(M, x, 0, ZT-70, 50, 12) for x in (-296, 296)]
    # rue, au-dessus des toits
    M = pan(((TX0+TX1)/2, TY0, 0)); l = TX1-TX0; B = [baie(-300, NZ[2]+80, 130, 226, 'arc'), baie(-300, NZ[3]+80, 130, 200, 'arc'), baie(320, NZ[2]+80, 110, 226, 'arc'), baie(320, NZ[3]+80, 110, 200, 'arc'), baie(10, NZ[2]+90, 250, 570, 'cintre')]; mur(M, l, ZT-R0, B, z=R0, linteau='fer', pas=240, detail=0); [fen0(M, b, 3 if b['l'] < 200 else 6, 4 if b['h'] < 300 else 7, .9, 27+i) for i, b in enumerate(B)]; [pil(M, x, 1000, ZT-70, 50, 14, base=False) for x in (-420, -180, 210, 420)]; bandeau(M, l, NZ[3]-8, 'pierre', 'larmier', B)
    # comble des treuils : couronnement, brisis de zinc, lucarnes, plateforme
    F = faces(l, TY1-TY0, (TX0+TX1)/2, TY0, 0)
    for k, (Mx, w) in F.items(): corniche(Mx, w, ZT-62, 32, 66, 'brique', 'gd', pas=150, detail=0); pan_zinc(Mx, w+20, 86, 66, ZT+4, 82, 82, graine=len(k), debord=8, pas=75)
    h6 = 86*math.tan(math.radians(66)); zt = ZT+4+h6; lucarne(F['droite'][0], -60, ZT+26, 130, 118, 90, graine=3, allumee=1.); lucarne(F['arriere'][0], 60, ZT+26, 130, 118, 90, graine=6, allumee=1.); lucarne(F['avant'][0], 10, ZT+26, 170, 122, 90, graine=9, allumee=1.)
    terrasse(TX0+72, TX1-72, TY0+72, TY1-72, zt, 0); lisses([(TX0+80, TY0+80, zt), (TX1-80, TY0+80, zt), (TX1-80, TY1-80, zt), (TX0+80, TY1-80, zt)], 60, 260, True)
    souche((430, 1560, zt-2), 120, 60, 64, 3, mitres='poterie', graine=4, fumee=1, detail=0); ventilateur((700, 1760, zt), 32, 70, (-1,-.4,0)); lanterneau_reserve(zt)
reserves(); compte('tour des reserves')
condenseur(DR(1454), 0, 372, 372+400, 2, 10, 44, 30, graine=3, detail=0)
exhaure(DR(1270), 6, 0, 1130, sail=23.); compte('vapeur chaussee')

# porte de l'arrière : les rachats du jour arrivent en caisses de fer, un diable attend
def caisse(x, y, z, l=78., p=44., h=40., mat='tole_rouillee', ouverte=False, graine=0):
    L = Lot('Caisse'); L.boite(x-l/2, x+l/2, y-p/2, y+p/2, z+4, z+h, mat, '+z' if ouverte else ''); [L.boite(u-3, u+3, y-p/2-1.4, y+p/2+1.4, z, z+h+1, 'fer_noir', '-z') for u in (x-l*.36, x+l*.36)]; L.boite(x-14, x+14, y+p/2-.6, y+p/2+2.6, z+h*.55, z+h*.55+9, 'email_blanc')
    if ouverte: g = G(graine); [MB.jambe(L, Matrix.Translation((x-l*.3, y+v, z+h*.7+v*.2))@Matrix.Rotation(-1.45, 4, 'Y')@Matrix.Scale(.62, 4), g, 0) for v in (-9, 9)]
    L.fin()
caisse(680, 1964, 0, 80, 40, 42, 'tole_rouillee'); caisse(686, 1964, 41.5, 70, 38, 34, 'peinture_verte', True, 61); C = Lot('Col_caisses'); C.col(638, 722, 1945, 1986, 0, 78); C.fin()
L = Lot('Diable'); [L.barreau((x, 1954, 4), (x, 1948, 128), 3, 3, 'fer_noir') for x in (852, 888)]; [L.boite(850, 890, 1947, 1955, z-2, z+2, 'fer_noir') for z in (34, 80, 122)]; L.boite(848, 892, 1946, 1978, 0, 4, 'acier'); [L.rev([(11, -3), (11, 3)], (x, 1960, 11), UX, 'fonte', 9) for x in (844, 896)]; L.cyl((844, 1960, 11), (896, 1960, 11), 1.6, 'acier', 5); [L.boite(x-3, x+3, 1948, 1955, 126, 134, 'laiton_mat') for x in (852, 888)]; L.fin()
# venelle : échelle de la terrasse, avis, compteur de la tour
L = Lot('Echelle', GA(905)); [L.boite(u-2, u+2, -13, -10, 30, R0+92, 'fer_noir') for u in (-20, 20)]; [L.boite(-20, 20, -12.4, -10.6, z, z+2, 'acier', '-x+x') for z in np.arange(46, R0+70, 38)]; [L.boite(u-2, u+2, -11, 1, z, z+4, 'fer_noir', '+y') for u in (-20, 20) for z in (60, 250, 430)]; L.fin()
affiche(GA(805), 0, 166, 'aff_garant', 46, graine=12); compteur(GA(1035, 0, -1200), 0, 140, .5, graine=13); affiche(GA(1240), -140, 150, 'numero_3', 34, graine=14)

# ================================================================ cour : arrière de la halle, chaufferie, cheminée, clôture
mur(AR_(0, 1300), 600, R0, [bz := baie_porte(120, 'P3', nu=True)], linteau='fer'); vantail(AR_(0, 1300), bz, 'peinture_rouge'); soubassement(AR_(0, 1300), 600, 80, 6, 'pierre', [bz]); mur(GA(1150, 0, -300), 300, R0, [bt := baie(0, 120, 130, 200, 'arc')]); fenetre(GA(1150, 0, -300), bt, (3, 4), graine=5, allumee=1.); bandeau(AR_(0, 1300), 600, R0-6, 'pierre', 'larmier')
mur(AR_(-530, 1000), 460, R0, [bu := baie(60, 110, 200, 220, 'arc')]); fenetre(AR_(-530, 1000), bu, (4, 4), graine=7, allumee=1.); affiche(AR_(0, 1300), 200, 160, 'cons_je_monte', 50, graine=1); applique(AR_(0, 1300), 120, 280, 'gaz', 90, 8)
bf = baie(-60, 0, 150, 190, 'arc', passe=False); mur(DR(1240, 0, -760), 480, 380, [bf, bg := baie(130, 120, 90, 130, 'arc')]); fenetre(DR(1240, 0, -760), bg, (3, 3), graine=2, allumee=1.); mur(AR_(-980, 1480), 440, 360, []); mur(GA(1240), 480, 380, [bk := baie(90, 210, 130, 90, 'droit')], linteau='fer'); fenetre(GA(1240), bk, (3, 2), graine=6, allumee=1.); soubassement(GA(1240), 480, 70, 6)
pan_zinc(AR_(-980, 1480), 452, 482, 15, 362, graine=4)
def foyer():
    """façade du chaudron de graissage : tôle rivetée, deux gueules, cendrier rougeoyant, manomètre, soupape"""
    M = DR(1180, 0, -760); L = Lot('Chaudron', M); L.boite(-74, 74, 14, 30, 0, 186, 'fonte', '+y'); [L.bosse(u-26, u+26, 70, 116, 5, 'fer_noir', 2, 14) for u in (-34, 34)]; [L.boite(u-24, u+24, 12, 16, 22, 46, ('braise', 1.4)) for u in (-34, 34)]; [L.boite(u-24+i*9, u-20+i*9, 9, 14, 20, 48, 'fer_noir') for u in (-34, 34) for i in range(6)]; [L.boite(u+18, u+34, 4, 10, 90, 94, 'laiton') for u in (-34, 34)]; MA._manometre(L, (0, 12, 150), -UY, 11); L.couture((-68, 14, 128), (68, 14, 128), 14, 1.8, 'laiton_mat'); L.tube(coudes([(50, 10, 160), (50, -14, 160), (50, -14, 330), (50, 4, 330)], 10), 5, 'cuivre', 8); L.fin(); lampe((-735, 1180, 50), 260, (1., .38, .1), 7, (1, 0, -.1), 150, groupe='forge'); vapeur((-748, 1180, 30), (1, 0, .4), .5, .1, .5, 'braises'); ancre('poste', (-690, 1180, 1), -UX, metier='chauffeur')
foyer(); haute_cheminee((-1050, 1745, 0), 2205, 112, 62, 250, 14, False, 3, 0)
L = Lot('Carneau'); L.boite(-1100, -1000, 1476, 1622, 90, 230, 'brique', '-y+y'); L.prisme([(-50, 0), (50, 0), (50, 1), (30, 22), (0, 30), (-30, 22), (-50, 1)], 146, 'brique', base3((-1050, 1622, 229), UX, -UY)); [L.boite(-1104, -996, y-5, y+5, 88, 234, 'fer_noir') for y in (1520, 1580)]; L.boite(-1100, -1000, 1490, 1610, 0, 92, 'brique', '-z+z'); L.fin()
Mv = GA(1730); mur(Mv, 500, 330, [], suie=.6, pas=300); Mz = AR_(-450); bgt = baie(-25, 0, 170, 330, 'arc', 30, passe=True); mur(Mz, 1500, 350, [bgt], pas=260); soubassement(Mz, 1500, 70, 6, 'pierre', [bgt]); soubassement(Mv, 500, 70, 6)
for Mq, l, n in ((Mv, 500, 2), (Mz, 1500, 6)): L = Lot('Chaperon', Mq); h = 330 if l < 600 else 350; L.boite(-l/2, l/2, -8, 44, h-2, h+5, 'pierre'); [L.barreau((u, 18, h+4), (u, 18, h+34), 1.6, 1.6, 'fer_noir') for u in np.arange(-l/2+20, l/2, 96)]; L.fin()
[pil(Mz, x, 0, 344, 46, 10) for x in (-728, -480, -190, 140, 430, 728)]; affiche(Mz, 285, 150, 'ref_siege', 90, graine=2); L = Lot('Grille_cour', Mz@Matrix.Translation((-110, 30, 0))@Matrix.Rotation(1.35, 4, 'Z')); [L.cyl((u, 0, 8), (u, 0, 270), 1.1, 'fer_noir', 5) for u in np.arange(4, 160, 13)]; [L.boite(0, 162, -1.6, 1.6, z-2, z+2, 'fer_noir') for z in (14, 140, 262)]; L.fin()
applique(Mz, -170, 300, 'gaz', 80, 8); mur_ = None
L = Lot('Trappe_charbon', Mz); L.boite(330, 420, -13, 1, 96, 186, 'fonte', '+y'); L.bosse(337, 413, 103, 178, 3, 'tole_rouillee', 2, -13); [L.boite(u-3, u+3, -19, -13, 150, 188, 'fer_noir') for u in (350, 400)]; L.boite(352, 398, -20, -16, 112, 116, 'laiton_mat'); L.prisme([(326, -40), (424, -40), (420, 0), (330, 0)], 4, 'fonte', Matrix.Translation((0, 0, 90)), True); L.boite(330, 420, -1, 0, 60, 90, 'charbon', '+y')
L.tube(coudes([(-300, 4, 262), (-300, -24, 262), (300, -24, 262), (300, -24, 232), (700, -24, 232), (700, 4, 232)], 14), 6, 'cuivre', 7, bouts=True); [L.boite(u-3, u+3, -32, 1, z-10, z-6, 'fer_noir', '+y') for u, z in ((-250, 262), (-60, 262), (90, 262), (250, 262), (400, 232), (560, 232), (680, 232))]; MA._vanne(L, (200, -24, 262), UX, -UY, 5, 11); L.fin(); vapeur(Mz@V3((306, -26, 226)), (0, 0, -1), .25, .08, .3, 'goutte')
[rapiecage(m, x, z, l, h, k, i) for i, (m, x, z, l, h, k) in enumerate(((Mz, 550, 100, 90, 75, 'refractaire'), (AR_((TX0+TX1)/2, TY1), 240, 400, 80, 60, 'tole_rouillee'), (AR_((TX0+TX1)/2, TY1), -90, 1010, 70, 105, 'refractaire'), (DR(880), -60, 90, 60, 60, 'refractaire'), (DR((TY0+TY1)/2), 215, 1290, 70, 60, 'tole_rouillee')))]
T = Lot('Rebut'); g = G(90)                                                             # bacs de tri de la cour
for i, (x, y) in enumerate(((-120, 1880), (-10, 1890), (120, 1878))): [T.boite(x+s*38-4, x+s*38+4, y-32, y+32, 0, 9, 'fonte') for s in (-1, 1)]; T.boite(x-46, x+46, y-34, y+34, 6, 74, ('tole_rouillee', 'peinture_verte', 'tole')[i], '-z+z'); [T.boite(x-48, x+48, y+s*34-2, y+s*34+2, z-3, z+3, 'fer_noir') for s in (-1, 1) for z in (12, 72)]; T.boite(x-44, x+44, y-32, y+32, 50, 52, 'charbon', '-z'); T.col(x-48, x+48, y-36, y+36, 0, 76); [(MB.bras if j % 2 else MB.jambe)(T, Matrix.Translation((x+g.uniform(-24, 24), y+g.uniform(-14, 14), 60+j*7))@Matrix.Rotation(g.uniform(-3, 3), 4, 'Z')@Matrix.Rotation(1.35, 4, 'Y')@Matrix.Translation((0, 0, 55))@Matrix.Scale(.8, 4), g, 0) for j in range(1+(i == 1))]
T.fin(); compte('cour')

def main_geante(x, y, z):
    """avant-bras et main ouverte d'un colosse, pendus à la potence de la cage : l'enseigne sans lettres. z : crochet, 4,4 m jusqu'au bout des doigts"""
    L = Lot('Main_colosse', Matrix.Translation((x, y, z))@Matrix.Scale(1.16, 4)@Matrix.Translation((-x, -y, -z))); P = lambda u, w, v=0.: V3((x+u, y+v, z+w))
    L.cyl(P(0, 0), P(0, -34), 5, 'acier', 8); L.rev([(16, -16), (20, -12), (20, 12), (16, 16)], P(0, -38), UY, 'fonte', 10)
    L.rev([(26, -74), (36, -68), (36, -54), (18, -44)], P(0, 0), UZ, 'fonte', 12); L.rev([(21, -168), (25, -140), (38, -96), (34, -70)], P(0, 0), UZ, 'peinture_creme', 12)
    [L.rev([(r, q-5), (r+3, q), (r, q+5)], P(0, 0), UZ, 'fer_noir', 12, False) for r, q in ((36, -92), (26, -146))]
    for s in (-1, 1): L.cyl(P(s*42, -76), P(s*32, -130), 6, 'laiton_mat', 8); L.cyl(P(s*32, -130), P(s*24, -178), 3, 'acier_poli', 6)
    L.rev([(20, -24), (25, -20), (25, 20), (20, 24)], P(0, -182), UY, 'bronze', 12)
    L.prisme([(-30, 0), (30, 0), (88, -62), (86, -128), (-86, -128), (-72, -62)], 36, 'peinture_creme', base3((x, y+18, z-190), UX, -UY), True)
    L.boite(x-80, x+80, y-22, y-18, z-318, z-298, 'fer_noir')
    for u in (-52, 0, 52): L.cyl(P(u, -292, -18), P(u*.3, -200, -20), 4.5, 'laiton_mat', 6)
    for i, (u, dx, l1) in enumerate(((-68, -44, 62), (-23, -15, 76), (23, 15, 74), (68, 44, 58))):
        a = P(u, -330); b = a+V3((dx*.8, -2, -l1)); c = b+V3((dx*.3, -10, -l1*.72))
        for q, r in ((a, 15), (b, 12)): L.cyl(q-UY*17, q+UY*17, r, 'bronze', 8)
        L.barreau(a, b, 22, 26, 'fonte', UY); L.barreau(b, c, 18, 20, 'peinture_creme' if i != 2 else 'tole_rouillee', UY); L.rev([(10, 0), (7, 12), (.3, 22)], c, (c-b).normalized(), 'fer_noir', 6)
    a = P(-74, -240); b = a+V3((-68, 0, -36)); c = b+V3((-16, -10, -72)); L.cyl(a-UY*18, a+UY*18, 19, 'bronze', 10); L.cyl(b-UY*15, b+UY*15, 14, 'bronze', 8); L.barreau(a, b, 30, 28, 'fonte', UY); L.barreau(b, c, 22, 22, 'peinture_creme', UY); L.rev([(12, 0), (8, 14), (.3, 25)], c, (c-b).normalized(), 'fer_noir', 6)
    anime(L.fin(), Matrix(), (x, y, z), UY, 'bat', .11, .012, nom='main_colosse')
def potence_main():
    y, zb = 24., 1804.; xb = 500.; L = Lot('Potence_main')
    L.trajet([(818, y, zb), (xb-34, y, zb)], AR._I(24, 16), 'fer_noir'); L.barreau((800, y, 1588), (548, y, zb-10), 14, 14, 'fer_noir'); L.barreau((800, y, zb-72), (690, y, zb-10), 8, 8, 'fer_noir')
    L.cyl((778, y, 1975), (xb+6, y, zb+10), 3.4, 'acier', 6); L.boite(766, 800, y-9, y+9, 1962, 1988, 'fonte'); L.boite(786, 820, y-18, y+18, 1566, 1610, 'fonte')
    L.rev([(16, -9), (19, -7), (19, 7), (16, 9)], (xb, y, zb-24), UY, 'peinture_rouge', 12); [L.boite(xb-4, xb+4, y+s*11-2, y+s*11+2, zb-30, zb-8, 'fonte') for s in (-1, 1)]; L.fin()
    main_geante(xb, y, zb-30)
potence_main()
def consigne(Mx, x, quoi, graine, large=236.):
    """consigne de rue : auvent de zinc, tringle à crochets, pièces déposées pendant la nuit, grille et banc de dépose"""
    L = Lot('Consigne', dec(Mx, x)); g = G(graine); a, b = -large/2, large/2
    L.add('zinc', [(a-10, -44, 238), (b+10, -44, 238), (b+10, 1, 266), (a-10, 1, 266)], [(0,1,2,3)]); L.boite(a-10, b+10, -46, -42, 232, 240, 'zinc'); [L.barreau((u, -40, 236), (u, 0, 196), 4, 4, 'fer_noir') for u in (a, b)]
    L.cyl((a, -22, 226), (b, -22, 226), 2.4, 'acier_poli', 6); [L.boite(u-3, u+3, -26, 1, 222, 230, 'fer_noir', '+y') for u in (a+3, b-3)]
    for i, k in enumerate(quoi): u = a+large*(i+.5)/len(quoi); (MB.bras if k == 'b' else MB.jambe)(L, MB.pose((u, -22, 222), 180+g.uniform(-35, 35), 1.12 if k == 'b' else 1.), g, 0);
    L.boite(a, b, -40, 1, 40, 46, 'tole', '+y'); L.boite(a, b, -42, -38, 43, 48, 'laiton_mat'); [L.boite(u-4, u+4, -34, 1, 0, 41, 'fonte', '+y-z') for u in (a+14, b-14)]; [L.boite(u-.9, u+.9, -40, -38.4, 48, 100, 'fer_noir', '-z+z') for u in np.linspace(a+8, b-8, 7)]; L.boite(a, b, -41, -37.6, 98, 103, 'fer_noir')
    L.col(a, b, -42, 0, 0, 105); L.fin()
def depot_nuit(Mx, x, graine=0):
    """trappe de dépôt de nuit : goulotte de fonte, volet à poignée de laiton, plaque de tarif, timbre"""
    L = Lot('Depot_nuit', dec(Mx, x)); L.boite(-40, 40, -10, 1, 78, 214, 'fonte', '+y'); L.bosse(-31, 31, 118, 170, 4, 'peinture_rouge', 2, -10); L.boite(-20, 20, -20, -14, 126, 132, 'laiton_mat'); [L.boite(u-2, u+2, -16, -10, 126, 132, 'laiton_mat') for u in (-17, 17)]
    L.prisme([(-30, 0), (30, 0), (24, 26), (-24, 26)], 3, 'fonte', base3((0, -10, 90), UX, -UY), True); L.boite(-30, 30, -32, -10, 88, 92, 'acier'); L.rev([(9, 0), (8, 5), (.3, 9)], (28, -10, 176), -UY, 'laiton', 10); L.fin()
    plaque_id(Mx@V3((x, -9.98, 198)), Mx.to_3x3()@-UY, [('DÉPÔT DE NUIT', 6)], 62, 14, 'email_blanc')
consigne(Mz, -334, 'bjbj', 101); consigne(Mz, 582, 'jbb', 102, 210.); depot_nuit(Mz, 100, 1)
Mv = GA(1730); consigne(Mv, -96, 'bjb', 103, 200.); depot_nuit(Mv, 196, 2); consigne(GA(1372), 0, 'jbj', 104, 160.)
def casiers(Mx, a, b, z0, rangs, graine=0):
    """casiers à pièces montés au mur : tiroirs numérotés, étiquettes de laiton, quelques vides"""
    L = Lot('Casiers', Mx); g = G(graine); n = round((b-a)/82); X = np.linspace(a, b, n+1); h = 42.
    for j in range(rangs):
        z = z0+j*h
        for u, v in zip(X, X[1:]):
            r = g.random()
            if r < .09: L.boite(u+4, v-4, -3, 1, z+6, z+h-3, 'trou', '+y'); continue
            d = -30. if r > .91 else -16.; L.boite(u+3, v-3, d, 1, z+5, z+h-2, str(g.choice(['peinture_verte', 'peinture_verte', 'tole_rouillee', 'fer_blanc'], p=[.45, .25, .2, .1])), '+y'); L.boite((u+v)/2-11, (u+v)/2+11, d-1.6, d, z+18, z+28, 'laiton_mat', '+y')
    [L.boite(a-4, b+4, -22, 1, z0+j*h, z0+j*h+4, 'fer_noir', '+y') for j in range(rangs+1)]; [L.barreau((u, -20, z0+1), (u, 0, z0-34), 4, 4, 'fer_noir') for u in X[::3]]; L.fin()
casiers(M, -700, 476, 318, 3, 111); casiers(pan((-276, 636, 0), (1,0,0)), -560, 560, 352, 2, 112)
[lampe(q, 110, portee=6, d=(0,0,1), angle=150, groupe='atelier') for q in ((100, 640, 330), (640, 760, 330))]
compte('signature et rues')

for o in list(bpy.context.scene.objects):                                                # petites gravures : lettres à plat, sans tranche
    if o.type == 'FONT':
        o.data.resolution_u = 1; o.data.fill_mode = 'FRONT'
        if o.data.size < 40:                                                            # lettres à plat, avancées à la place de leur ancienne face avant
            q = o.matrix_world.translation; e = o.data.extrude; o.data.extrude = 0; o.matrix_world = o.matrix_world@Matrix.Translation((0, 0, e))
            if (abs(q.x-400) < 12 and 600 < q.y < 625) or (abs(q.x-906) < 2 and q.y < 8) or q.x < -1200:   # le contrôle les voit en l'air : à peine inclinées, le pied des lettres mord la tôle
                o.matrix_world = o.matrix_world@Matrix.Rotation(math.asin(min(.2, (e+(.013 if abs(q.x-400) < 12 else .02))/(o.data.size*.35))), 4, 'X')

if os.environ.get('BORNES'):
    out = {}
    for o in bpy.context.scene.objects:
        if o.type != 'MESH' or o.name.startswith('COL'): continue
        V = [o.matrix_world@v.co for v in o.data.vertices]
        if not V: continue
        x0, x1 = min(v.x for v in V), max(v.x for v in V); y0, y1 = min(v.y for v in V), max(v.y for v in V); z0 = min(v.z for v in V)
        if x0 < -1215 or x1 > 1215 or y0 < -60 or y1 > 1992: print(f'BORNE {o.name:28s} x {x0:7.0f} {x1:7.0f} y {y0:7.0f} {y1:7.0f} zmin {z0:6.0f}')
    sys.exit()
if os.environ.get('PROFIL'): sys.exit()
if os.environ.get('LISTE'):                                                              # toutes les pièces flottantes, pour la mise au point
    import controle, inspect; exec(inspect.getsource(controle.controler).replace('r[:7]', 'r[:80]'), controle.__dict__)
exporter(dict(titre='Magasin des Pièces', resume="Comptoir de rachat de membres : rails qui coulissent, cage de levage où pend une jambe de colosse, tour de réserves chauffée pour garder l'huile fluide", fiche='docs/societe/fonderie/procedure-de-refonte.md', metier='rachat et vente de membres'), taille=(2400, 1980, 2160))
