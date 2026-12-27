"""Silhouette de quartier : un morceau de ville pour les lointains (vu à plus de 90 m, sous tous les angles, base enfouie de 4 à 25 m).
La vapeur : artère sur chevalets -> colonnes de condensation et chaudières -> quatre cheminées. L'eau : réservoirs haut perchés.
L'effort : chevalement à grandes molettes, balancier de pompe à feu au-dessus des toits, volant d'épuisement en façade, grue à flèche, gazomètre."""
import sys, os, math, random; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from anim import *; from export import exporter
demarrer('silhouette_quartier', 'structure')
rnd = random.Random(4170)

# ---------------- lots de faces par matière (peu de triangles, faces tournées vers l'extérieur)
LOTS = {}; SOLIDES = []
def face(mat, pts, suie=.45):
    l = LOTS.setdefault((mat, suie), ([], [])); n = len(l[0]); l[0].extend(tuple(p) for p in pts); l[1].append(list(range(n, n+len(pts))))
def bx(x0, x1, y0, y1, z0, z1, mat, sans='', solide=False, suie=.45):
    p = lambda i, j, k: (x1 if i else x0, y1 if j else y0, z1 if k else z0)
    F = {'-x': ((0,1,0),(0,0,0),(0,0,1),(0,1,1)), '+x': ((1,0,0),(1,1,0),(1,1,1),(1,0,1)), '-y': ((0,0,0),(1,0,0),(1,0,1),(0,0,1)),
         '+y': ((1,1,0),(0,1,0),(0,1,1),(1,1,1)), '-z': ((0,1,0),(1,1,0),(1,0,0),(0,0,0)), '+z': ((0,0,1),(1,0,1),(1,1,1),(0,1,1))}
    for k, q in F.items():
        if k not in sans: face(mat, [p(*c) for c in q], suie)
    if solide: SOLIDES.append((x0, x1, y0, y1, z0, z1))
def anneau(cx, cy, z, r, n, a0=0.):
    return [(cx+r*math.cos(a0+2*math.pi*i/n), cy+r*math.sin(a0+2*math.pi*i/n), z) for i in range(n)]
def revol(cx, cy, profil, mat, n=14, a0=0., suie=.45, haut=True, bas=False, solide=False):
    """profil [(r, z)] de bas en haut"""
    R_ = [anneau(cx, cy, z, max(r, .5), n, a0) for r, z in profil]
    for A, B in zip(R_, R_[1:]):
        for i in range(n): j = (i+1) % n; face(mat, [A[i], A[j], B[j], B[i]], suie)
    if haut: face(mat, R_[-1], suie)
    if bas: face(mat, R_[0][::-1], suie)
    if solide: r = max(p[0] for p in profil)*.75; SOLIDES.append((cx-r, cx+r, cy-r, cy+r, profil[0][1], profil[-1][1]))
def tige(a, b, e, mat, suie=.45):
    """profilé carré de a à b (quatre faces)"""
    a, b = V3(a), V3(b); d = (b-a).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); c = [u*e+v*e, -u*e+v*e, -u*e-v*e, u*e-v*e]
    for i in range(4): face(mat, [a+c[i], b+c[i], b+c[(i+1) % 4], a+c[(i+1) % 4]][::-1], suie)
def treillis(a, b, c, d, pas, e, mat):
    """poutre plane en croix : membrures a-b et c-d"""
    a, b, c, d = map(V3, (a, b, c, d)); tige(a, b, e, mat); tige(c, d, e, mat); k = max(1, int(round((b-a).length/pas)))
    for i in range(k+1):
        t = i/k; tige(a.lerp(b, t), c.lerp(d, t), e*.6, mat)
        if i < k: tige(a.lerp(b, t) if i % 2 else c.lerp(d, t), c.lerp(d, (i+1)/k) if i % 2 else a.lerp(b, (i+1)/k), e*.6, mat)
def pylone(cx, cy, z0, z1, r0, r1, n, e, mat, cotes=4):
    """mât en treillis de section carrée"""
    coins = lambda t: [V3((cx+(r0+(r1-r0)*t)*sx, cy+(r0+(r1-r0)*t)*sy, z0+(z1-z0)*t)) for sx, sy in ((1,1), (-1,1), (-1,-1), (1,-1))]
    for i in range(4): tige(coins(0)[i], coins(1)[i], e, mat)
    for k in range(n):
        A, B = coins(k/n), coins((k+1)/n)
        for i in range(cotes): j = (i+1) % 4; tige(B[i], B[j], e*.6, mat); tige(A[i] if (k+i) % 2 else A[j], B[j] if (k+i) % 2 else B[i], e*.55, mat)

# ---------------- toits
def pignon(x0, x1, y0, y1, z, h, mat, axe='x', deb=60, mur='brique'):
    """toit à deux pans, faîtage selon axe ; les pignons sont en mur"""
    if axe == 'x':
        ym = (y0+y1)/2; pans = [[(x0-deb, y0-deb, z-10), (x1+deb, y0-deb, z-10), (x1+deb, ym, z+h), (x0-deb, ym, z+h)], [(x1+deb, y1+deb, z-10), (x0-deb, y1+deb, z-10), (x0-deb, ym, z+h), (x1+deb, ym, z+h)]]
        murs = [[(x0, y1, z), (x0, y0, z), (x0, ym, z+h-20)], [(x1, y0, z), (x1, y1, z), (x1, ym, z+h-20)]]; fa = [(x0-deb, ym, z+h), (x1+deb, ym, z+h)]
    else:
        xm = (x0+x1)/2; pans = [[(x0-deb, y1+deb, z-10), (x0-deb, y0-deb, z-10), (xm, y0-deb, z+h), (xm, y1+deb, z+h)], [(x1+deb, y0-deb, z-10), (x1+deb, y1+deb, z-10), (xm, y1+deb, z+h), (xm, y0-deb, z+h)]]
        murs = [[(x0, y0, z), (x1, y0, z), (xm, y0, z+h-20)], [(x1, y1, z), (x0, y1, z), (xm, y1, z+h-20)]]; fa = [(xm, y0-deb, z+h), (xm, y1+deb, z+h)]
    for p in pans: face(mat, p, .55); face(mat, [(a, b, c-12) for a, b, c in p[::-1]], .7)
    for p in murs: face(mur, p)
    tige(fa[0], fa[1], 14, 'fer_noir')
def mansarde(x0, x1, y0, y1, z, h, r, mat, dessus='zinc'):
    A = [(x0-40, y0-40, z), (x1+40, y0-40, z), (x1+40, y1+40, z), (x0-40, y1+40, z)]; B = [(x0+r, y0+r, z+h), (x1-r, y0+r, z+h), (x1-r, y1-r, z+h), (x0+r, y1-r, z+h)]
    for i in range(4): j = (i+1) % 4; face(mat, [A[i], A[j], B[j], B[i]], .55)
    face(dessus, B, .6); face(mat, A[::-1], .6)
    for i in range(4): tige(B[i], B[(i+1) % 4], 16, 'fer_noir')
def sheds(x0, x1, y0, y1, z, h, k, mur='brique', toit='zinc'):
    """dents de scie, vitrage vertical tourné vers -x"""
    l = (x1-x0)/k
    for i in range(k):
        a, b = x0+i*l, x0+(i+1)*l
        face(toit, [(a, y0-30, z+h), (b, y0-30, z), (b, y1+30, z), (a, y1+30, z+h)], .6)
        face('lueur' if i % 3 == 1 else 'vitre_sale', [(a+4, y1, z), (a+4, y0, z), (a+4, y0, z+h-6), (a+4, y1, z+h-6)])
        face(mur, [(a, y0, z), (b, y0, z), (a, y0, z+h)]); face(mur, [(b, y1, z), (a, y1, z), (a, y1, z+h)])
        for t in (.0, .33, .66, 1.): yy = y0+(y1-y0)*t; tige((a-4, yy, z), (a-4, yy, z+h), 9, 'fer_noir')
        tige((a, y0-30, z+h), (a, y1+30, z+h), 16, 'fer_noir')

# ---------------- murs habillés
def corniche(x0, x1, y0, y1, z, mat='brique', s=35, h=55): bx(x0-s, x1+s, y0-s, y1+s, z, z+h, mat)
def pilastres(x0, x1, y0, y1, z0, z1, pas=620, s=60, l=90, mat='brique'):
    for n_, a, b, f in (('-y', x0, x1, y0), ('+y', x0, x1, y1), ('-x', y0, y1, x0), ('+x', y0, y1, x1)):
        k = max(1, int(round((b-a)/pas)))
        for i in range(k+1):
            t = a+(b-a)*i/k
            if n_[1] == 'y': yy = (f-s, f+5) if n_[0] == '-' else (f-5, f+s); bx(t-l/2, t+l/2, *yy, z0, z1-(0 if i in (0, k) else rnd.choice((0, 0, 120))), mat, '-z')
            else: xx = (f-s, f+5) if n_[0] == '-' else (f-5, f+s); bx(*xx, t-l/2, t+l/2, z0, z1-(0 if i in (0, k) else rnd.choice((0, 0, 120))), mat, '-z')
FENETRES = []
def fenetres(x0, x1, y0, y1, z0, z1, etage=330, pas=290, w=105, h=165, faces_='-y+y-x+x', taux=.34, arc=False):
    for n_, a, b, f in (('-y', x0, x1, y0), ('+y', x0, x1, y1), ('-x', y0, y1, x0), ('+x', y0, y1, x1)):
        if n_ not in faces_: continue
        z = z0; rang = 0
        while z+etage <= z1+10:
            k = int((b-a-100)/pas); 
            if k >= 1:
                m = (b-a-k*pas)/2; dz = rnd.choice((0, 0, 25, -15)); gr = rnd.random() < .18
                for i in range(k):
                    if rnd.random() < .16: continue
                    t = a+m+pas*(i+.5)+rnd.uniform(-22, 22); FENETRES.append((n_, t, f, z+75+dz, w*(1.35 if gr else rnd.choice((.8, 1, 1))), h*(1.15 if gr else rnd.choice((.75, 1, 1))), taux))
            z += etage; rang += 1
def poser_fenetres():
    for n_, t, f, z, w, h, taux in FENETRES:
        s = 1 if n_[0] == '+' else -1; ax = n_[1]
        def P(u, v, d): return (t+u*(-s), f+s*d, z+v) if ax == 'y' else (f+s*d, t+u*s, z+v)
        c = P(0, h/2, 45)
        if any(a-1 < c[0] < b+1 and c_-1 < c[1] < d+1 and e-1 < c[2] < g+1 for a, b, c_, d, e, g in SOLIDES): continue
        lu = rnd.random() < taux*.85; face('lueur' if lu else rnd.choice(('trou', 'vitre_sale', 'vitre_sale')), [P(-w/2, 0, 7), P(w/2, 0, 7), P(w/2, h, 7), P(-w/2, h, 7)][::-1], 0 if lu else .5)
        compte[lu] += 1
        if lu: face('fer_noir', [P(-6, 0, 10), P(6, 0, 10), P(6, h, 10), P(-6, h, 10)][::-1]); (rnd.random() < .5) and face('fer_noir', [P(-w/2, h*.6, 10), P(w/2, h*.6, 10), P(w/2, h*.6+10, 10), P(-w/2, h*.6+10, 10)][::-1])
        q = rnd.random()
        if q < .11:                                                   # linteau saillant
            A, B, C, D = P(-w/2-20, h, 0), P(w/2+20, h, 0), P(w/2+20, h+32, 0), P(-w/2-20, h+32, 0); E, F_, G_, H = P(-w/2-20, h, 24), P(w/2+20, h, 24), P(w/2+20, h+32, 24), P(-w/2-20, h+32, 24)
            for q_ in ((E, F_, G_, H), (H, G_, C, D), (A, B, F_, E)): face('pierre', q_[::-1])
        elif q < .21: face(rnd.choice(('tole_rouillee', 'tole', 'peinture_verte')), [P(-w/2-12, h*.3, 16), P(w/2+12, h*.45, 16), P(w/2+12, h+12, 16), P(-w/2-12, h+6, 16)][::-1])   # tôle clouée

def corps(x0, x1, y0, y1, z0, z1, mat='brique', pil=True, fen=True, etage=330, **k):
    bx(x0, x1, y0, y1, z0, z1, mat, '-z', True)
    if pil: pilastres(x0, x1, y0, y1, z0, z1, mat=mat, **(pil if isinstance(pil, dict) else {}))
    if fen: fenetres(x0, x1, y0, y1, z0, z1, etage, **k)
def consoles(x0, x1, y, z, s, k, mat='fer_noir'):
    for i in range(k):
        x = x0+(x1-x0)*(i+.5)/k; face(mat, [(x, y, z-s*1.3), (x, y-s, z), (x, y, z)]); face(mat, [(x, y, z-s*1.3), (x, y, z), (x, y-s, z)]); tige((x, y, z-s*1.3), (x, y-s, z), 10, mat)
def souche(x, y, z, h, r=38, mat='brique', mitre=True):
    bx(x-r, x+r, y-r, y+r, z-30, z+h, mat); bx(x-r-12, x+r+12, y-r-12, y+r+12, z+h-30, z+h, 'pierre')
    if mitre: revol(x, y, [(r*.55, z+h), (r*.55, z+h+70)], 'tole_rouillee', 6); revol(x, y, [(r*1.2, z+h+60), (2, z+h+130)], 'tole', 6, haut=False, bas=True)
def cheminee(x, y, z0, z1, r0, r1, anneaux=5, n=14):
    revol(x, y, [(r0*1.35, z0), (r0*1.3, z0+350), (r0, z0+420), (r1, z1-260)], 'brique', n, solide=True, haut=False)
    revol(x, y, [(r1, z1-260), (r1*1.35, z1-190), (r1*1.35, z1-110), (r1*1.12, z1-90), (r1*1.12, z1), (r1*.78, z1)], 'brique', n, haut=False, suie=.95); revol(x, y, [(r1*.78, z1), (r1*.7, z1-200)], 'trou', n, haut=False)
    revol(x, y, [(r1*.7, z1-200), (r1*.01, z1-201)], 'trou', n, haut=False)
    for i in range(anneaux):
        z = z0+450+(z1-z0-800)*(i+.5)/anneaux; r = r0+(r1-r0)*(z-z0-420)/(z1-z0-680); revol(x, y, [(r+2, z), (r+24, z), (r+24, z+40), (r+2, z+40)], 'fer_noir', n, haut=False)
    for s in (-22, 22): tige((x+s, y-r0*1.34, z0+200), (x+s, y-r1-8, z1-270), 6, 'fer_noir')
    for k in (.55, .88):
        z = z0+(z1-z0)*k; r = r0+(r1-r0)*(z-z0-420)/(z1-z0-680)
        revol(x, y, [(r, z-15), (r+95, z), (r+95, z+14), (r, z+14)], 'fer_noir', n, haut=False, bas=False); revol(x, y, [(r+92, z+100), (r+92, z+115)], 'fer_noir', n, haut=False)
        for i in range(8): a = i*math.pi/4; tige((x+(r+90)*math.cos(a), y+(r+90)*math.sin(a), z), (x+(r+90)*math.cos(a), y+(r+90)*math.sin(a), z+112), 6, 'fer_noir')
    vapeur((x, y, z1+30), (.25, .1, 1), 1.4, 2.6, 2.6, 'fumee')
def garde(a, b, z, pas=220):
    """garde-corps d'une passerelle"""
    a, b = V3(a), V3(b); k = max(1, int((b-a).length/pas)); tige(a+V3((0,0,z+105)), b+V3((0,0,z+105)), 6, 'fer_noir')
    for i in range(k+1): p = a.lerp(b, i/k)+V3((0,0,z)); tige(p, p+V3((0,0,108)), 5, 'fer_noir')
def passerelle(a, b, w=170):
    a, b = V3(a), V3(b); d = (b-a).normalized(); n_ = V3((-d.y, d.x, 0)).normalized()*w/2
    face('tole', [a-n_, b-n_, b+n_, a+n_], .6); face('tole', [p-V3((0,0,14)) for p in (a-n_, a+n_, b+n_, b-n_)], .6)
    for s in (1, -1):
        A, B = a+n_*s, b+n_*s; treillis(A, B, A-V3((0,0,110)), B-V3((0,0,110)), 600, 14, 'fer_noir'); garde(A, B, 0, 320)

def cadran(x, y, z, n_, r):
    s = 1 if n_[0] == '+' else -1; ax = n_[1]
    def P(u, v, d): return (x-u*s, y+s*d, z+v) if ax == 'y' else (x+s*d, y+u*s, z+v)
    cer = lambda rr, d: [P(rr*math.cos(a), rr*math.sin(a), d) for a in np.linspace(0, 2*math.pi, 20, endpoint=False)]
    A, B = cer(r*1.18, 0), cer(r*1.18, 30); C = cer(r, 32)
    for i in range(20): j = (i+1) % 20; face('laiton_mat', [A[i], A[j], B[j], B[i]][::-1] if s*(1 if ax == 'y' else 1) > 0 else [A[i], A[j], B[j], B[i]])
    face('laiton_mat', B[::-1]); face('lueur', C[::-1], 0)
    for i in range(12): a = i*math.pi/6; tige(P(r*.74*math.sin(a), r*.74*math.cos(a), 36), P(r*.93*math.sin(a), r*.93*math.cos(a), 36), 9, 'encre')
    tige(P(0, 0, 40), P(r*.44, r*.3, 40), 13, 'encre'); tige(P(0, 0, 44), P(-r*.12, r*.78, 44), 9, 'encre')

def roue_(nom, c, axe, r, e, tours, rayons=8, mat='fer_noir', balourd=None):
    """roue à rayons, objet propre tournant autour de axe"""
    sauve = dict(LOTS); LOTS.clear(); n = 16 if r > 250 else 10
    for rr in (r, r*.86):
        for i in range(n):
            a, b = 2*math.pi*i/n, 2*math.pi*(i+1)/n; tige((rr*math.cos(a), rr*math.sin(a), 0), (rr*math.cos(b), rr*math.sin(b), 0), e, mat)
    for i in range(rayons): a = 2*math.pi*i/rayons; tige((0, 0, 0), (r*.95*math.cos(a), r*.95*math.sin(a), 0), e*.7, mat)
    revol(0, 0, [(e*3, -e*1.6), (e*3, e*1.6)], 'laiton_mat', 8, bas=True)
    if balourd:                                                      # secteur plein : la rotation se lit à 200 m
        q = [(r*k*math.cos(a), r*k*math.sin(a)) for k, a in ((.3, -.45), (.84, -.6), (.84, 0), (.84, .6), (.3, .45))]
        for d in (e*.9, -e*.9): face(balourd, [(x, y, d) for x, y in q][::1 if d > 0 else -1])
    (V, F), = [(sum((l[0] for l in LOTS.values()), []), None)]; FF = []; n0 = 0; mats = []
    for (m, s), l in LOTS.items():
        o = maillage(nom+'_'+m, l[0], l[1], m); o.matrix_world = repere(c, axe); o['suie'] = s; rotor(o, tours)
    LOTS.clear(); LOTS.update(sauve)

# =====================================================================================================================
# 0. socle : rues basses, voûtes et murs de soutènement (en grande partie enfoui ; rien ne doit flotter)
def voute(n_, t, f, z, w, h, mat):
    sg = 1 if n_[0] == '+' else -1
    P = (lambda u, v: (t-u*sg, f+sg*9, z+v)) if n_[1] == 'y' else (lambda u, v: (f+sg*9, t+u*sg, z+v))
    face(mat, [P(-w/2, 0), P(w/2, 0)]+[P(w/2*math.cos(a_), h-w/2+w/2*math.sin(a_)) for a_ in np.linspace(0, math.pi, 4)], 0 if mat == 'lueur' else .7)
for x0, x1, y0, y1, h in ((-4450, -2500, -2500, 1800, 1300), (-2600, -300, -2900, 2900, 900), (-400, 1900, -2400, 2700, 1500), (1800, 4450, -2900, 1500, 700), (1800, 3900, 1400, 2950, 1700)):
    bm = {-2600: 'brique_vernissee', -400: 'brique', 1800: 'pierre'}.get(x0, 'brique'); bx(x0, x1, y0, y1, 0, h, bm, '-z', True, .7); corniche(x0, x1, y0, y1, h-20, 'fer_noir', 30, 60); pilastres(x0, x1, y0, y1, 0, h-20, 850, 90, 150)
    if h > 1000: fenetres(x0, x1, y0, y1, h-600, h, 340, 330, 130, 180, taux=.3)
    for n_, a, b, f in (('-y', x0, x1, y0), ('+y', x0, x1, y1), ('-x', y0, y1, x0), ('+x', y0, y1, x1)):
        k = max(1, int(round((b-a)/620)))
        for i in range(k):
            t = a+(b-a)*(i+.5)/k
            if rnd.random() < .5: voute(n_, t, f, 0, 330, rnd.choice((520, 600, 650)), 'lueur' if rnd.random() < .12 else 'trou')

# 1. tour-horloge et château d'eau (le sommet, à l'ouest)
tx, ty = -2600, 300
corps(tx-600, tx+600, ty-600, ty+600, 1400, 4350, pil=dict(pas=600, s=70, l=150), etage=420, pas=300, w=90, h=230, taux=.25)
for z in (2700, 3650): corniche(tx-600, tx+600, ty-600, ty+600, z, 'pierre', 80, 60)
corniche(tx-600, tx+600, ty-600, ty+600, 4350, 'pierre', 110, 90)
bx(tx-520, tx+520, ty-520, ty+520, 4440, 5220, 'brique', '-z', True)                       # chambre de l'horloge, en retrait
for n_, p in (('-y', (tx, ty-520)), ('+y', (tx, ty+520)), ('-x', (tx-520, ty)), ('+x', (tx+520, ty))): cadran(p[0], p[1], 4830, n_, 300)
for sx in (-1, 1):
    for sy in (-1, 1): revol(tx+sx*540, ty+sy*540, [(95, 4350), (95, 5250), (130, 5290), (130, 5360), (3, 5650)], 'cuivre', 8, haut=False, solide=False)
corniche(tx-520, tx+520, ty-520, ty+520, 5220, 'fer_noir', 130, 70)
for n_ in range(4):
    a, b = [((tx-640, ty-640), (tx+640, ty-640)), ((tx+640, ty-640), (tx+640, ty+640)), ((tx+640, ty+640), (tx-640, ty+640)), ((tx-640, ty+640), (tx-640, ty-640))][n_]; garde((*a, 0), (*b, 0), 5290, 430)
revol(tx, ty, [(330, 5280), (590, 5500), (590, 6120), (520, 6180), (60, 6420)], 'tole_rouillee', 16, haut=False, bas=True, solide=True)   # cuve
for z in (5520, 5800, 6080): revol(tx, ty, [(588, z), (610, z), (610, z+45), (588, z+45)], 'fer_noir', 16, haut=False)
for i in range(8): a = 2*math.pi*i/8; tige((tx+598*math.cos(a), ty+598*math.sin(a), 5500), (tx+598*math.cos(a), ty+598*math.sin(a), 6120), 9, 'fer_noir')
revol(tx, ty, [(110, 6380), (110, 6620), (170, 6640), (3, 6830)], 'cuivre', 8, haut=False); tige((tx, ty, 6800), (tx, ty, 7000), 12, 'fer_noir')
tige((tx, ty, 6930), (tx+180, ty, 6930), 8, 'laiton'); face('laiton', [(tx+180, ty, 6870), (tx+330, ty, 6930), (tx+180, ty, 6990)]); face('laiton', [(tx+180, ty, 6990), (tx+330, ty, 6930), (tx+180, ty, 6870)])
tige((tx-600, ty-660, 1400), (tx-600, ty-660, 5500), 26, 'cuivre'); tige((tx-600, ty-660, 5500), (tx-450, ty-300, 5500), 26, 'cuivre')   # montée d'eau

# aile basse collée à la tour, deux pignons inégaux
corps(-4350, -3200, -2100, -500, 1400, 2900, 'tole', pil=False, pas=300); pignon(-4350, -3200, -2100, -500, 2900, 800, 'zinc', 'y')
corps(-4200, -3200, -500, 1500, 1400, 2400, 'pierre', pas=330, taux=.4); pignon(-4200, -3200, -500, 1500, 2400, 560, 'tole_rouillee', 'x')
for x, y, z, h in ((-4100, -1800, 3100, 620), (-3450, -900, 3200, 480), (-3900, 700, 2700, 500), (-3500, 300, 2700, 340)): souche(x, y, z, h, 55)
# oriel en encorbellement sur la façade sud de l'aile
bx(-4050, -3450, -2330, -2095, 2050, 2900, 'peinture_verte', '', True); pignon(-4050, -3450, -2330, -2100, 2900, 320, 'zinc', 'y', 40, 'peinture_verte'); consoles(-4050, -3450, -2095, 2050, 230, 4)
fenetres(-4050, -3450, -2330, -2100, 2050, 2900, 400, 190, 110, 230, '-y', taux=.7)

# 2. grande halle à pignon sur le sud (lanterneau), et sheds derrière
corps(-1500, 500, -2750, 300, 1150, 2900, pil=dict(pas=510, s=90, l=120), etage=520, pas=330, w=140, h=300, faces_='-x+x', taux=.45)
pignon(-1500, 500, -2750, 300, 2900, 1050, 'zinc', 'y', 90)
bx(-760, -240, -2500, 100, 3800, 4200, 'fer_noir', '-z'); pignon(-760, -240, -2500, 100, 4200, 260, 'zinc', 'y', 60, 'fer_noir')   # lanterneau
for y in range(-2350, 100, 480):
    for x, s in ((-762, -1), (-238, 1)): face('lueur' if rnd.random() < .6 else 'vitre_sale', [(x, y, 3960), (x, y+s*250, 3960), (x, y+s*250, 4160), (x, y, 4160)], .2)
# pignon sud : grande verrière en arc et arc de brique
arc_ = [(-500+620*math.cos(a), -2754, 2450+620*math.sin(a)) for a in np.linspace(0, math.pi, 11)]
face('lueur', [(-1120, -2753, 1600), (120, -2753, 1600)]+arc_[:], 0)
for p, q in zip(arc_, arc_[1:]): tige((p[0], -2770, p[2]), (q[0], -2770, q[2]), 55, 'brique')
for x in (-1120, -810, -500, -190, 120): h = 2450+math.sqrt(max(0, 620**2-(x+500)**2)); tige((x, -2760, 1500), (x, -2760, h), 20, 'fer_noir')
for z in (1600, 2050, 2450, 2800): tige((-1120+(z > 2500)*90, -2762, z), (120-(z > 2500)*90, -2762, z), 16, 'fer_noir')
for x in (-1350, 350): bx(x-130, x+130, -2880, -2740, 1150, 3300, 'brique', '-z'); revol(x, -2810, [(150, 3300), (150, 3380), (3, 3720)], 'pierre', 4, math.pi/4, haut=False)
revol(-500, -2760, [(30, 3900), (30, 4250), (3, 4420)], 'laiton_mat', 6)
for y in (-2100, -500): souche(-1300, y, 3200, 420, 45)

corps(-2000, -1490, -2600, -500, 1150, 2150, 'peinture_creme', pas=300); mansarde(-2000, -1490, -2600, -500, 2150, 330, 150, 'tole_rouillee')
corps(-2000, 500, 290, 1900, 1150, 2250, pil=dict(pas=620), etage=480, pas=300, w=130, h=260, taux=.45); sheds(-2000, 500, 290, 1900, 2250, 560, 5)

# 3. immeuble empilé (est de la halle) : chaque étage déborde un peu plus
for i, (z0, z1, s) in enumerate(((1500, 2350, 0), (2350, 3150, 130), (3150, 3900, 270))):
    mat = ('brique', 'brique', 'tole')[i]; corps(620-s*.5, 1800+s, -2050-s, -700+s*.4, z0, z1, mat, pil=False, etage=370, pas=250, w=95, h=170, taux=.42)
    corniche(620-s*.5, 1800+s, -2050-s, -700+s*.4, z1-40, 'fer_noir', 20, 45)
    if s: consoles(620-s*.5, 1800+s, -2050-s+135, z0, 135, 6)
mansarde(485, 2070, -2320, -592, 3900, 560, 260, 'zinc')
for x in (850, 1250, 1680):                                                          # lucarnes
    bx(x-90, x+90, -2300, -2130, 3930, 4200, 'brique', '-z'); pignon(x-90, x+90, -2300, -2080, 4200, 150, 'zinc', 'y', 25); face('lueur' if x != 1250 else 'trou', [(x-55, -2303, 3990), (x+55, -2303, 3990), (x+55, -2303, 4160), (x-55, -2303, 4160)], 0)
for x, y, h in ((800, -1200, 560), (950, -1200, 420), (1750, -1600, 660), (1750, -1400, 380)): souche(x, y, 4420, h)
tige((2080, -2330, 1500), (2080, -2330, 4100), 30, 'tole_rouillee'); souche(2080, -2330, 4100, 200, 40, 'tole_rouillee')
for z in (1900, 2700, 3500): tige((2080, -2330, z), (1780, -2030, z), 8, 'fer_noir')

# 4. tour étroite à pignons à redans (nord), la seconde hauteur
corps(-700, 300, 1850, 2850, 1500, 4600, 'brique_vernissee', pil=dict(pas=500, s=60, l=110), pas=250, w=85, h=190, taux=.38)
for z in (3100, 4600): corniche(-700, 300, 1850, 2850, z-50, 'pierre', 75, 60)
pignon(-700, 300, 1850, 2850, 4650, 900, 'zinc', 'x', 30)
for x in (-730, 330):
    for i, (w_, z) in enumerate(((480, 4650), (330, 4950), (180, 5250))): bx(x-45, x+45, 2350-w_, 2350+w_, z, z+330, 'brique')
    revol(x, 2350, [(40, 5550), (40, 5700), (3, 5850)], 'pierre', 4, math.pi/4, haut=False)
for x, h in ((-480, 700), (80, 520)): souche(x, 2150, 5050, h, 50)
bx(-520, 120, 1640, 1855, 3450, 4250, 'peinture_creme', '', True); mansarde(-520, 120, 1640, 1850, 4250, 180, 60, 'zinc'); consoles(-520, 120, 1855, 3450, 220, 4); fenetres(-520, 120, 1640, 1850, 3450, 4250, 380, 190, 100, 180, '-y', taux=.6)

# 5. gazomètre et sa cage de guides
gx, gy = 3150, 250
revol(gx, gy, [(1080, 1050), (1080, 2100)], 'brique', 16, solide=True)
revol(gx, gy, [(1000, 2090), (1000, 3050), (960, 3080), (940, 3110), (600, 3300), (60, 3390)], 'peinture_verte', 16)
for z in (2400, 2750, 3040): revol(gx, gy, [(1000, z), (1022, z), (1022, z+40), (1000, z+40)], 'fer_noir', 16, haut=False)
for z in (1500, 2060): revol(gx, gy, [(1080, z), (1115, z), (1115, z+60), (1080, z+60)], 'pierre', 16, haut=False)
for i in range(8):
    a = 2*math.pi*(i+.5)/8; c, s = math.cos(a), math.sin(a); p = lambda r, z: (gx+r*c, gy+r*s, z)
    pylone(gx+1150*c, gy+1150*s, 1050, 4500, 55, 40, 3, 24, 'tole_rouillee')
    for z in (2100, 3300): tige(p(1070, z), p(1140, z), 22, 'fer_noir')
    tige(p(1005, 3050), p(1140, 3050), 14, 'laiton_mat')                                # galets de guidage
    b = 2*math.pi*(i+1.5)/8
    for z in (4450,): q = (gx+1150*math.cos(b), gy+1150*math.sin(b), z); treillis(p(1150, z), q, p(1150, z-220), (q[0], q[1], z-220), 300, 18, 'tole_rouillee')
    tige(p(1150, 3300), (gx+1150*math.cos(b), gy+1150*math.sin(b), 4400), 6, 'fer_noir')
for k in (-1, 1): vapeur((gx+k*300, gy-200, 3360), (0, 0, 1), .25, .8, .8, 'vapeur', .2)

# 6. bloc d'angle sud-est : logements serrés et demi-rotonde
corps(2450, 4300, -2750, -1500, 1050, 2600, 'pierre', pas=290, taux=.38); mansarde(2450, 4300, -2750, -1500, 2600, 520, 260, 'tole_rouillee')
corps(3650, 4300, -2750, -2000, 2600, 3550, pil=False, pas=240, taux=.45); pignon(3650, 4300, -2750, -2000, 3550, 420, 'zinc', 'y')
for x, y, z, h in ((2750, -2200, 3000, 500), (2900, -2200, 3000, 380), (3350, -1800, 3000, 620), (4150, -1700, 3000, 420)): souche(x, y, z, h)
revol(2100, -2300, [(520, 1050), (520, 2350), (560, 2380), (560, 2450), (520, 2480), (430, 2800), (230, 3050), (60, 3130)], 'brique', 16, solide=True)
revol(2100, -2300, [(565, 2455), (525, 2490), (435, 2810), (235, 3060), (60, 3145)], 'cuivre', 16); revol(2100, -2300, [(70, 3100), (70, 3380), (110, 3390), (3, 3560)], 'cuivre', 8, haut=False)
for i in range(13):
    a = 2*math.pi*(i+.5)/13; c, s = math.cos(a), math.sin(a); r = 521
    for z, p_ in ((1350, .5), (1850, .5)):
        if rnd.random() < .8:
            d = V3((-s, c, 0))*60; o = V3((2100+r*c, -2300+r*s, z)); face('lueur' if rnd.random() < p_ else 'trou', [o-d, o+d, o+d+V3((0,0,250)), o-d+V3((0,0,250))], .1)
    tige((2100+530*c, -2300+530*s, 1050), (2100+530*c, -2300+530*s, 2380), 20, 'pierre')

# 7. bâtiment-pont entre la tour et la halle, sur poutre en treillis
bx(-2000, -760, -250, 350, 3300, 4100, 'tole', '', True); pignon(-2000, -760, -250, 350, 4100, 330, 'tole_rouillee', 'x', 40, 'tole'); bx(-760, -300, -250, 350, 2900, 4100, 'tole', '-z', True)
fenetres(-2000, -760, -250, 350, 3330, 4050, 640, 220, 120, 230, '-y+y', taux=.55)
for y in (-260, 360): treillis((-2020, y, 3300), (-740, y, 3300), (-2020, y, 2900), (-740, y, 2900), 520, 22, 'fer_noir')
pylone(-1500, 50, 1150, 2900, 200, 180, 4, 26, 'fer_noir')

# 8. cheminées : quatre hauteurs
cheminee(1350, 600, 1500, 6600, 330, 190, 5, 12)
cheminee(-3700, 2100, 0, 5500, 260, 160, 4, 12)
bx(-4150, -3300, 1700, 2500, 0, 1500, 'brique', '-z', True, .7); corniche(-4150, -3300, 1700, 2500, 1480, 'pierre'); fenetres(-4150, -3300, 1700, 2500, 800, 1500)
cheminee(850, 1350, 1500, 4900, 170, 115, 4, 12)
cheminee(3900, -600, 1050, 4400, 190, 125, 4, 12)
# chaufferie au pied des cheminées
corps(500, 1900, 300, 2000, 1500, 2500, 'brique_vernissee', pas=400, etage=480, w=140, h=260, taux=.5); pignon(500, 1900, 1000, 2000, 2500, 500, 'tole_rouillee', 'x'); pignon(500, 1900, 300, 1000, 2500, 340, 'zinc', 'x')

# 9. colonnes de condensation et artère sur chevalets (la vapeur, d'un bout à l'autre)
for i, (x, y, h, r) in enumerate(((2150, 1900, 4300, 210), (2580, 2200, 3800, 180), (2150, 2450, 3300, 160))):
    revol(x, y, [(r*1.2, 1700), (r*1.2, 1900), (r, 1950), (r, h-250), (r*1.18, h-220), (r*1.18, h-150), (r*.4, h)], ('tole', 'cuivre', 'tole_rouillee')[i], 12, solide=True)
    for z in range(2200, h-300, 360): revol(x, y, [(r, z), (r+22, z), (r+22, z+40), (r, z+40)], 'fer_noir', 12, haut=False)
    tige((x, y, h-10), (x, y, h+260), 30, 'cuivre'); vapeur((x, y, h+290), (.15, 0, 1), .7, 1.0, 1.8, 'vapeur', .35+i*.13)
for a, b in (((2150, 1900, 3200), (2580, 2200, 3200)), ((2580, 2200, 2700), (2150, 2450, 2700))): tige(a, b, 40, 'cuivre')
def artere(pts, r=125):
    for a, b in zip(pts, pts[1:]): d = (V3(b)-V3(a)).normalized(); tuyau('Artere', [V3(a)-d*r*.6, V3(b)+d*r*.6], r, 'laine_laitier', False, n=7)
    for a, b in zip(pts, pts[1:]):
        L = (V3(b)-V3(a)).length
        for k in range(1, int(L/620)+1): p = V3(a).lerp(V3(b), k*620/(L+1)); d = (V3(b)-V3(a)).normalized(); tuyau('Collier', [p-d*14, p+d*14], r+9, 'fer_noir', False, n=7)
artere([(1900, 1400, 1950), (1900, -450, 1950), (2150, -450, 1950), (2150, -450, 2650), (2450, -450, 2650), (2450, -450, 1950), (2450, -1550, 1950)])   # lyre de dilatation
artere([(1900, 1400, 1950), (2150, 1500, 1950), (2150, 1900, 1950)])
artere([(500, 1150, 2200), (-2000, 1150, 3150)], 100); artere([(-2000, 1150, 3150), (-2050, 300, 3150)], 100); artere([(520, 1150, 2400), (520, 150, 3500), (640, -950, 3500)], 100)
for y in (-200, -900): pylone(2300 if y == -200 else 2450, y, 1050, 1890, 90, 75, 2, 14, 'fer_noir')
for x in (-400, -1350): t = (x-500)/-2500; tige((x, 1150, 2200), (x, 1150, 2200+950*t-40), 22, 'fer_noir')

# 10. chevalement : deux molettes au sommet d'un bâti incliné (nord-ouest)
hx, hy = -1900, 2250
corps(-2500, -1300, 1800, 2800, 1150, 2100, pas=300, taux=.35); mansarde(-2500, -1300, 1800, 2800, 2100, 300, 150, 'zinc')
pylone(hx, hy, 2350, 5300, 360, 210, 5, 32, 'fer_noir')
for s_ in (-260, 260): tige((hx+s_*.8, hy-850, 2380), (hx+s_*.6, hy-150, 5300), 48, 'fer_noir')
bx(hx-280, hx+280, hy-280, hy+280, 5300, 5360, 'tole')
tige((hx-330, hy, 5800), (hx+330, hy, 5800), 34, 'acier')
for s_ in (-300, 300): tige((hx+s_, hy-260, 5340), (hx+s_, hy, 5815), 28, 'fer_noir'); tige((hx+s_, hy+260, 5340), (hx+s_, hy, 5815), 28, 'fer_noir')
for s_ in (-170, 170): roue_('Molette', (hx+s_, hy, 5800), (1, 0, 0), 500, 32, .11*(1 if s_ > 0 else -1), 6, 'peinture_rouge', 'peinture_rouge')
for s_ in (-170, 170): tige((hx+s_, hy-500, 5800), (hx+s_, hy-900, 2420), 9, 'acier'); tige((hx+s_, hy+500, 5800), (hx+s_, hy+270, 2150), 9, 'acier')
garde((hx-280, hy-280, 0), (hx+280, hy-280, 0), 5360, 320); garde((hx-280, hy+280, 0), (hx+280, hy+280, 0), 5360, 320)

# 11. grue à flèche sur le bloc sud-est, benne pendue
kx, ky = 2950, -1900
pylone(kx, ky, 3000, 4850, 150, 150, 5, 18, 'peinture_rouge')
bx(kx-190, kx+190, ky-190, ky+190, 4850, 5180, 'peinture_rouge', '', False, .7); pignon(kx-190, kx+190, ky-190, ky+190, 5180, 140, 'tole', 'x', 30, 'peinture_rouge')
face('lueur', [(kx-120, ky-193, 4930), (kx+80, ky-193, 4930), (kx+80, ky-193, 5110), (kx-120, ky-193, 5110)], 0)
dgr = V3((-.62, -.3, .72)).normalized(); P0 = V3((kx-150, ky-60, 5050)); P1 = P0+dgr*1900
for s in (-60, 60):
    tige(P0+V3((0, s, -70)), P1+V3((0, s*.3, 0)), 13, 'peinture_rouge'); tige(P0+V3((0, s, 90)), P1+V3((0, s*.3, 25)), 11, 'peinture_rouge')
for k in range(9):
    a = P0.lerp(P1, k/9); b = P0.lerp(P1, (k+1)/9)
    for s in (-52, 52): tige(a+V3((0, s*(1-k/13), -65*(1-k/9))), b+V3((0, s*(1-(k+1)/13), 85*(1-(k+1)/9))), 7, 'peinture_rouge')
    tige(a+V3((0, -55*(1-k/13), 90*(1-k/9))), a+V3((0, 55*(1-k/13), 90*(1-k/9))), 7, 'peinture_rouge')
bx(kx+180, kx+620, ky-110, ky+110, 4950, 5010, 'fer_noir'); bx(kx+420, kx+640, ky-130, ky+130, 4790, 4960, 'fonte')
M_ = V3((kx+60, ky, 5650)); tige((kx+40, ky, 5300), M_, 20, 'peinture_rouge'); tige(M_, P1, 6, 'acier'); tige(M_, (kx+600, ky, 5000), 6, 'acier')
tige(P1, (P1.x, P1.y, 3920), 5, 'acier'); bx(P1.x-110, P1.x+110, P1.y-90, P1.y+90, 3780, 3930, 'tole_rouillee'); tige((P1.x, P1.y, 3920), (P1.x, P1.y, 3960), 20, 'laiton_mat')

# 12. passerelles, réservoirs sur pieds, balancier, ventilateurs, mât
passerelle((-2000, -550, 2850), (-1500, -550, 2850)); passerelle((-3200, -1000, 2700), (-1980, -1000, 2500))
passerelle((500, -1400, 3050), (700, -1400, 3050)); passerelle((-700, 2100, 3600), (-1700, 2150, 3600)); passerelle((300, 2300, 3300), (2000, 2000, 3300))
passerelle((1800, -1800, 2900), (2900, -1900, 3120)); passerelle((1600, 600, 4600), (2100, 1900, 3900), 140)
passerelle((2000, -700, 3400), (3150, -840, 3300)); 
def citerne_(x, y, z0, zc, r, h, mat):
    pylone(x, y, z0, zc, r*.75, r*.7, 2, 17, 'fer_noir')
    revol(x, y, [(r*.3, zc-60), (r, zc+10), (r, zc+h), (r*1.06, zc+h+10), (r*.1, zc+h+r*.55)], mat, 14, bas=True, solide=True)
    for k in (.2, .55, .9): revol(x, y, [(r, zc+h*k), (r+18, zc+h*k), (r+18, zc+h*k+35), (r, zc+h*k+35)], 'fer_noir', 14, haut=False)
    tige((x, y, zc+10), (x, y, z0), 22, 'cuivre')
citerne_(-3800, -1300, 3050, 3900, 330, 500, 'peinture_verte')
citerne_(-1000, 1100, 2400, 3450, 290, 430, 'tole_rouillee')
citerne_(3400, -800, 1050, 3300, 420, 560, 'tole')
citerne_(3700, 2250, 1700, 2700, 370, 420, 'peinture_verte')
corps(2850, 3900, 1500, 2900, 1700, 2450, pas=300, faces_='+y+x-x-y', taux=.4); sheds(2850, 3900, 1500, 1850, 2450, 330, 3, toit='tole_rouillee'); pignon(2850, 3200, 1850, 2900, 2450, 420, 'zinc', 'y')

# la grande machine : balancier de pompe à feu de 19 m à cheval sur la grande halle, cylindre à vapeur à un bout, tige de pompe à l'autre
bbx, bby, bbz = -450, -950, 5450
for s_ in (-1, 1): pylone(bbx, bby+s_*190, 3400, bbz-90, 200, 90, 4, 38, 'fer_noir')
bx(bbx-200, bbx+200, bby-300, bby+300, bbz-120, bbz-70, 'tole_rouillee')
tige((bbx, bby-300, bbz), (bbx, bby+300, bbz), 45, 'acier')
def balancier_():
    sauve = dict(LOTS); LOTS.clear()                                 # repère local : u le long du fléau, v en haut, w sur l'axe
    q = [(-950, -70), (0, -230), (950, -70), (950, 90), (0, 200), (-950, 90)]
    for d in (70, -70): face('laiton_mat', [(u, v, d) for u, v in q][::1 if d > 0 else -1])
    for i in range(6): (a, b), (c, e_) = q[i], q[(i+1) % 6]; face('laiton_mat', [(a, b, -70), (c, e_, -70), (c, e_, 70), (a, b, 70)])
    for sg in (-1, 1):                                                # têtes en arc
        arc = [(sg*(950+150*math.cos(a)), 420*math.sin(a)) for a in np.linspace(-.9, .9, 5)]; t = [(sg*900, 80)]+arc[::-1]+[(sg*900, -80)]
        for d in (95, -95): face('peinture_rouge', [(u, v, d) for u, v in t][::1 if (d > 0) == (sg > 0) else -1])
        for (a, b), (c, e_) in zip(t, t[1:]+t[:1]): face('peinture_rouge', [(a, b, -95), (c, e_, -95), (c, e_, 95), (a, b, 95)][::1 if sg > 0 else -1])
    revol(0, 0, [(150, -110), (150, 110)], 'laiton_mat', 10, bas=True)
    tige((-1090, -100, 0), (-1090, -1050, 0), 28, 'acier'); tige((1090, -100, 0), (1090, -1400, 0), 28, 'acier')
    for (m, s_), l in LOTS.items():
        o = maillage('Balancier_'+m, l[0], l[1], m); o.matrix_world = base3((bbx, bby, bbz), (1, 0, 0), (0, -1, 0)); o['suie'] = s_; oscillant(o, .13, .14)
    LOTS.clear(); LOTS.update(sauve)
balancier_()
revol(bbx-1090, bby, [(150, 2200), (150, 4500), (190, 4510), (190, 4580), (40, 4600)], 'tole_rouillee', 10)   # colonne de pompe sous l'autre tête
cx_ = bbx+1090                                                        # cylindre à vapeur sous la tête est, nourri par l'artère
revol(cx_, bby, [(230, 2900), (230, 4350), (270, 4360), (270, 4440), (60, 4500)], 'cuivre', 12)
for z in (3550, 4050): revol(cx_, bby, [(232, z), (255, z), (255, z+60), (232, z+60)], 'fer_noir', 12, haut=False)
vapeur((cx_, bby-200, 4500), (0, -.2, 1), .9, 1.2, 1.8, 'vapeur', .14)
# volant d'épuisement sur la façade du bloc sud-est, avec sa bielle et son palier
vx, vy, vz = 3320, -2890, 2250
tige((vx, vy+140, vz), (vx, vy-60, vz), 55, 'acier'); bx(vx-150, vx+150, vy+60, vy+145, vz-160, vz+160, 'fer_noir')
for s_ in (-1, 1): tige((vx+s_*380, vy+135, vz-800), (vx, vy+40, vz), 40, 'fer_noir')
roue_('Volant', (vx, vy, vz), (0, -1, 0), 720, 46, .09, 6, 'peinture_rouge', 'laiton_mat')

def ventil(x, y, z, r):
    revol(x, y, [(r*1.15, z-20), (r*1.15, z+90)], 'tole', 12, haut=False); revol(x, y, [(r*1.1, z+20), (2, z+21)], 'trou', 12, haut=False)
    roue_('Ventilateur', (x, y, z+75), (0, 0, 1), r, 14, .5, 6, 'tole'); tige((x, y, z+20), (x, y, z+75), 20, 'fer_noir')
    for i in range(3): a = i*2.1; tige((x, y, z+22), (x+r*1.14*math.cos(a), y+r*1.14*math.sin(a), z+22), 9, 'fer_noir')
ventil(-1750, -1500, 2480, 190); ventil(1150, -1400, 4460, 210)
ventil(-3000, -2200, 1300, 230)
pylone(200, -550, 1500, 5200, 130, 35, 6, 14, 'fer_noir'); tige((200, -550, 5200), (200, -550, 5750), 9, 'fer_noir')   # mât à signaux
for z, l in ((5350, 230), (5580, 170)): tige((200-l, -550, z), (200+l, -550, z), 8, 'fer_noir'); bx(200-l-25, 200-l+25, -575, -525, z-60, z, 'signal_rouge', suie=0)
for a, b in (((200, -550, 5400), (tx+590, ty, 5650)), ((200, -550, 5400), (1350-240, 600, 5000)), ((200, -550, 5000), (850, -1300, 4420))):
    a, b = V3(a), V3(b); m = (a+b)/2-V3((0, 0, 190)); tige(a, m, 4, 'encre'); tige(m, b, 4, 'encre')
# bouches de vapeur basses et petites souches éparses
for x, y, z, h in ((-2450, -2300, 1150, 500), (-2200, -2650, 1150, 340), (4050, 700, 1050, 480), (4200, 950, 1050, 700), (-4300, 1650, 1400, 450), (-350, -2350, 4050, 200), (1500, 2450, 1500, 620), (-2350, 1000, 1150, 380)): souche(x, y, z, h, 60)
corps(-2500, -2050, -2850, -2050, 1150, 1900, pas=220, taux=.45); pignon(-2500, -2050, -2850, -2050, 1900, 380, 'zinc', 'y')
corps(3600, 4420, 200, 1250, 1050, 2000, 'brique_vernissee', pas=290, taux=.4); mansarde(3600, 4420, 200, 1250, 2000, 380, 220, 'zinc')
for p, d in (((2100, 1400, 2100), (0, 0, 1)), ((-1300, -2000, 3350), (-.4, 0, 1))): vapeur(p, d, .3, .7, 1.2, 'vapeur', .15)

# 13. maisons en saillie : elles cassent la ligne du soubassement
def maison(n_, t, f, z0, z1, l, av, mat, toit, ht=260):
    sg = 1 if n_[0] == '+' else -1
    if n_[1] == 'y':
        y0, y1 = sorted((f-sg*260, f+sg*av)); bx(t-l/2, t+l/2, y0, y1, z0, z1, mat, '', False, .55); pignon(t-l/2, t+l/2, y0, y1, z1, ht, toit, 'y', 40, mat)
    else:
        x0, x1 = sorted((f-sg*260, f+sg*av)); bx(x0, x1, t-l/2, t+l/2, z0, z1, mat, '', False, .55); pignon(x0, x1, t-l/2, t+l/2, z1, ht, toit, 'x', 40, mat)
    fenetres(*( (t-l/2, t+l/2, y0, y1) if n_[1] == 'y' else (x0, x1, t-l/2, t+l/2)), z0, z1, 330, 210, 100, 170, n_, .5)
    for k in (-.35, .35):
        a = (t+k*l, f+sg*av, z0) if n_[1] == 'y' else (f+sg*av, t+k*l, z0); b = (t+k*l, f, z0-320) if n_[1] == 'y' else (f, t+k*l, z0-320); tige(a, b, 22, 'fer_noir')
maison('-y', -3650, -2500, 850, 1850, 640, 200, 'peinture_verte', 'tole_rouillee')
maison('-y', -900, -2900, 700, 1550, 760, 170, 'tole_rouillee', 'zinc', 330)
maison('-y', 1250, -2400, 1100, 2100, 620, 230, 'peinture_creme', 'zinc')
maison('-x', 900, -4450, 800, 1900, 700, 130, 'tole', 'zinc')
maison('+x', -1900, 4450, 350, 1400, 640, 110, 'peinture_verte', 'zinc')
maison('+x', 500, 4450, 300, 1150, 900, 100, 'tole_rouillee', 'tole')
maison('+y', 900, 2700, 1000, 2150, 700, 220, 'brique_vernissee', 'tole_rouillee', 380)
maison('+y', -1600, 2900, 500, 1500, 820, 130, 'peinture_creme', 'tole_rouillee')
def verriere(n_, t, f, z, w, h):
    sg = 1 if n_[0] == '+' else -1
    P = (lambda u, v, d: (t-u*sg, f+sg*d, z+v)) if n_[1] == 'y' else (lambda u, v, d: (f+sg*d, t+u*sg, z+v))
    face('lueur', [P(-w/2, 0, 12), P(w/2, 0, 12), P(w/2, h, 12), P(0, h+w*.28, 12), P(-w/2, h, 12)], 0)
    for i in range(5): u = -w/2+w*i/4; tige(P(u, 0, 18), P(u, h+w*.28*(1-abs(u)*2/w), 18), 18, 'fer_noir')
    for v in (0, h*.5, h): tige(P(-w/2, v, 18), P(w/2, v, 18), 18, 'fer_noir')
verriere('-x', 1900, -4450, 420, 620, 420); verriere('+x', -700, 4450, 180, 800, 360); verriere('+y', -1600, 2900, 80, 520, 300)
verriere('+y', 2900, 2950, 650, 900, 620); verriere('-y', 2900, -2900, 120, 760, 340)

compte = [0, 0]; poser_fenetres(); print('fenetres : %d, dont %d en lueur' % (sum(compte), compte[1]))
# un seul maillage par degré de suie : les vitres, linteaux et tôles font corps avec leurs murs
for suie in sorted({k[1] for k in LOTS}):
    V, F, mi, mats = [], [], [], []
    for (mat, s_), (v, f) in LOTS.items():
        if s_ != suie: continue
        F += [[i+len(V) for i in q] for q in f]; mi += [len(mats)]*len(f); V += v; mats.append(mat)
    o = maillage('Ville_%02d' % int(suie*100), V, F, mats[0], lisse=42); o['suie'] = suie
    for m in mats[1:]: o.data.materials.append(M[m])
    o.data.polygons.foreach_set('material_index', np.array(mi, 'i4'))
for c, d in (((-3400, -350, 700), (2100, 4300, 1400)), ((-500, 0, 750), (2400, 5600, 1500)), ((1900, -200, 600), (2400, 5200, 1200)), ((3150, 250, 1600), (2100, 2100, 3200)), ((-2600, 300, 3000), (1200, 1200, 3200))): boite_col(c, d)
exporter(dict(titre='Silhouette de quartier', resume='Un morceau de Hautfourneau pour les lointains : tour-horloge, halle, gazomètre, cheminées, grue et chevalement', fiche='docs/ville/architecture/toits-et-cheminees.md'), ao_dist=600, taille=(9000, 6000, 7000))
