"""La Verrière et ses Arcades vues des Presses : montagne de verre et de laiton, vue à 500-900 m, façade -Y tournée vers le quartier.
Cotes en mètres dans ce script (converties en cm). Niveau local z = altitude - 40 m : socle 0-30, Arcades 30-80, Verrière 80-145, mâts jusqu'à 260.
La vapeur : deux artères calorifugées montent du socle (lyres, colliers) jusqu'aux drums des serres ; l'eau de fonte redescend par des colonnes de cuivre.
L'effort : arcs de 16 m et tirants, piles jusqu'au sol, funiculaire à roues de câble. Trois Laveuses : une au mât, une qui brosse la rotonde, une à la longe.
Toute la lumière est en 'lueur' (aucune lampe réelle)."""
import sys, os, math, random; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from anim import *; from export import exporter
demarrer('verriere_lointaine', 'structure')
rnd = random.Random(417)
TAU = 2*math.pi

# ------------------------------------------------ lots de faces (mètres), une pièce par (suie, intensité)
LOTS = {}
def face(mat, pts, suie=.3, it=1.0):
    l = LOTS.setdefault((mat, suie, it), ([], [])); n = len(l[0]); l[0].extend((p[0]*100, p[1]*100, max(0., p[2])*100) for p in pts); l[1].append(list(range(n, n+len(pts))))
def bx(x0, x1, y0, y1, z0, z1, mat, sans='', suie=.3, it=1.0):
    p = lambda i, j, k: (x1 if i else x0, y1 if j else y0, z1 if k else z0)
    F = {'-x': ((0,1,0),(0,0,0),(0,0,1),(0,1,1)), '+x': ((1,0,0),(1,1,0),(1,1,1),(1,0,1)), '-y': ((0,0,0),(1,0,0),(1,0,1),(0,0,1)),
         '+y': ((1,1,0),(0,1,0),(0,1,1),(1,1,1)), '-z': ((0,1,0),(1,1,0),(1,0,0),(0,0,0)), '+z': ((0,0,1),(1,0,1),(1,1,1),(0,1,1))}
    for k, q in F.items():
        if k not in sans: face(mat, [p(*c) for c in q], suie, it)
def lerp(a, b, t): return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def tige(a, b, e, mat, suie=.3, it=1.0, n=4):
    """profilé de section carrée (n=4) ou triangulaire (n=3), demi-côté e"""
    a_, b_ = V3(a), V3(b); d = (b_-a_).normalized(); u = d.orthogonal().normalized(); v = d.cross(u)
    c = [u*math.cos(TAU*(i+.5)/n)*e*1.3+v*math.sin(TAU*(i+.5)/n)*e*1.3 for i in range(n)]
    for i in range(n): face(mat, [a_+c[i], a_+c[(i+1) % n], b_+c[(i+1) % n], b_+c[i]], suie, it)
def ruban(a, b, w, mat, suie=.3, it=1.0):
    """bande plate dans le plan de la façade (normale -Y) de a à b, largeur w : 2 triangles"""
    a_, b_ = V3(a), V3(b); d = (b_-a_).normalized(); u = V3((-d.z, 0, d.x)).normalized()*w/2
    face(mat, [a_-u, b_-u, b_+u, a_+u], suie, it)
def anneau(cx, cy, z, r, n, a0=0.): return [(cx+r*math.cos(a0+TAU*i/n), cy+r*math.sin(a0+TAU*i/n), z) for i in range(n)]
def revol(cx, cy, profil, mat, n=14, a0=0., suie=.3, it=1.0, haut=False):
    R_ = [anneau(cx, cy, z, max(r, .05), n, a0) for r, z in profil]
    for A, B in zip(R_, R_[1:]):
        for i in range(n): j = (i+1) % n; face(mat, [A[i], A[j], B[j], B[i]], suie, it)
    if haut: face(mat, R_[-1], suie, it)
def tore(cx, cy, z, r, h, ep, mat, n=16, a0=0.):
    """ceinture saillante : joue verticale et dessus"""
    revol(cx, cy, [(r, z), (r+ep, z), (r+ep, z+h), (r, z+h)], mat, n, a0)

# ------------------------------------------------ vocabulaire
def baie_arc(cx, y, z, w, h, lit, cadre='fonte', tirant=True, barres=True, n=6):
    """baie en plein cintre sur la façade -Y : verre, archivolte, montant, traverse"""
    r = w/2; zs = z+h-r
    arc = [(cx+r*math.cos(a), y-.15, zs+r*math.sin(a)) for a in np.linspace(0, math.pi, n)]
    pts = [(cx-r, y-.15, z), (cx+r, y-.15, z)]+arc
    if lit: face('lueur', pts, 0, lit)
    else: face('vitre_sale', pts, .4)
    A = [(cx+(r+1.3)*math.cos(a), y-.5, zs+(r+1.3)*math.sin(a)) for a in np.linspace(0, math.pi, n)]
    B = [(p[0], y-.5, p[2]) for p in arc]
    for i in range(n-1): face(cadre, [B[i], A[i], A[i+1], B[i+1]], .35)
    for s in (-1, 1): ruban((cx+s*(r+.65), y-.5, z), (cx+s*(r+.65), y-.5, zs), 1.3, cadre)
    if barres:
        ruban((cx+rnd.choice((0, -.18, .18))*w, y-.35, z), (cx, y-.35, z+h-.6), .7, 'fer_noir'); ruban((cx-r, y-.35, zs), (cx+r, y-.35, zs), .8, 'fer_noir')
    if tirant: ruban((cx-r-1.6, y-.9, zs-1.2), (cx+r+1.6, y-.9, zs-1.2), .45, 'acier')   # tirant de la poussée

def gradin(x0, x1, y0, y1, z0, niveaux, hn, mat, baies_cotes='g d', pas=16.0, p_lit=.66, fond=True, saillies=True):
    """masse d'Arcades : galeries d'arcs de 16 m, pilastres, corniches, baies latérales ; couronnement garni"""
    z1 = z0+niveaux*hn
    bx(x0, x1, y0, y1, z0-1.5, z1, mat, '-z', .25)
    k = max(1, int(round((x1-x0)/pas))); l = (x1-x0)/k
    for j in range(niveaux):
        z = z0+j*hn; off = 0
        for i in range(k):
            cx = x0+l*(i+.5); q = rnd.random()
            if q < .07:   # volet à jour fermé : lames
                bx(cx-l*.34, cx+l*.34, y0-.6, y0+.1, z+1.6, z+hn*.8, 'tole', '+y', .5)
                for v in range(1, 4): ruban((cx-l*.34, y0-.75, z+1.6+v*(hn*.8-1.6)/4), (cx+l*.34, y0-.75, z+1.6+v*(hn*.8-1.6)/4), .5, 'fer_noir')
            elif q < .13 and l > 12:   # deux baies étroites
                for s in (-1, 1): baie_arc(cx+s*l*.22, y0, z+1.6, l*.32, hn*.72, (1.0 if rnd.random() < p_lit else 0), 'laiton_mat', False, False, 5)
                ruban((cx-l*.45, y0-.9, z+hn*.66), (cx+l*.45, y0-.9, z+hn*.66), .45, 'acier')
            else:
                lit = 0 if rnd.random() > p_lit else rnd.choice((1.0, .75, .55, .85))
                baie_arc(cx, y0, z+1.4, l*.7, hn*.8-(0 if j < niveaux-1 else 1.2), lit, 'laiton_mat' if (j == niveaux-1 and rnd.random() < .4) else 'fonte')
        # corniche et garde-corps de la galerie
        bx(x0-1.6, x1+1.6, y0-2.2, y0+.2, z+hn-1.1, z+hn, 'pierre' if j < niveaux-1 else 'laiton_mat', '+y', .35)
        if j < niveaux-1:
            ruban((x0-1.6, y0-2.2, z+hn+1.9), (x1+1.6, y0-2.2, z+hn+1.9), .4, 'laiton')
            for i in range(k*2+1): t = x0+l*i/2; ruban((t, y0-2.2, z+hn), (t, y0-2.2, z+hn+1.9), .3, 'fer_noir')
    for i in range(k+1):
        t = x0+l*i; gros = i in (0, k) or i % 3 == 0
        bx(t-(2.0 if gros else .9), t+(2.0 if gros else .9), y0-(2.6 if gros else 1.0), y0+.2, z0-1.5, z1+(rnd.choice((2.5, 4, 6)) if gros else -1), mat if gros else 'fonte', '+y -z', .35)
        if gros: revol(t, y0-1.2, [(2.2, z1+2), (2.5, z1+4), (.1, z1+9 if i % 2 else z1+12)], 'peinture_verte', 4, math.pi/4)
    # bow-windows en encorbellement
    if saillies:
        for i in range(1, k-1, 4):
            cx = x0+l*(i+.5); za = z0+hn*(.45 if i % 8 == 1 else 1.3); zb = min(za+hn*1.35, z1-2)
            bx(cx-5, cx+5, y0-6, y0, za, zb, 'fonte', '+y', .3)
            for v in np.arange(za+2, zb-4, 7.5):
                for u in (-2.4, 2.4): face('lueur', [(cx+u-1.6, y0-6.2, v), (cx+u+1.6, y0-6.2, v), (cx+u+1.6, y0-6.2, v+4.2), (cx+u-1.6, y0-6.2, v+4.2)], 0, 1.0 if rnd.random() < .7 else .45)
            revol(cx, y0-2.5, [(6.6, zb), (5.0, zb+2.5), (.2, zb+7)], 'peinture_verte', 8, math.pi/8)
            for u in (-4, 4): tige((cx+u, y0, za-6), (cx+u, y0-5.5, za), .5, 'fer_noir', n=3)
    # flancs
    for s, xf in (('g', x0), ('d', x1)):
        if s not in baies_cotes: continue
        sg = -1 if s == 'g' else 1; m = max(1, int((y1-y0)/pas)); lp = (y1-y0)/m
        for j in range(niveaux):
            z = z0+j*hn
            for i in range(m):
                cy = y0+lp*(i+.5); r = lp*.33; x = xf+sg*.2
                pts = [(x, cy-r*sg*-1, z+1.6), (x, cy+r*sg*-1, z+1.6)] if False else [(x, cy-sg*r, z+1.6), (x, cy+sg*r, z+1.6), (x, cy+sg*r, z+hn*.6), (x, cy, z+hn*.82), (x, cy-sg*r, z+hn*.6)]
                if rnd.random() < .55: face('lueur', pts, 0, rnd.choice((.8, .55)))
                else: face('vitre_sale', pts, .4)
            bx(xf-1.2, xf+1.2, y0, y1, z+hn-1.1, z+hn, 'pierre', ('+x' if sg < 0 else '-x'), .35)
    # couronnement : souches, réservoirs, lanternons
    for i in range(int((x1-x0)/26)):
        cx = x0+13+26*i+rnd.uniform(-5, 5); cy = y0+rnd.uniform(5, 16); h = rnd.uniform(5, 13)
        q = rnd.random()
        if q < .4: bx(cx-2, cx+2, cy-1.5, cy+1.5, z1-.5, z1+h, 'brique', '-z', .6); bx(cx-2.6, cx+2.6, cy-2.1, cy+2.1, z1+h-1.5, z1+h, 'pierre', '', .6)
        elif q < .72:
            revol(cx, cy, [(4.2, z1+3), (4.2, z1+10), (.3, z1+14)], 'cuivre' if rnd.random() < .6 else 'zinc', 8)
            for u in (-2.8, 2.8): tige((cx+u, cy, z1-.3), (cx+u*.7, cy, z1+3.4), .35, 'fer_noir', n=3)
        else:
            bx(cx-5, cx+5, cy-3, cy+3, z1-.3, z1+5, 'peinture_creme', '-z', .3)
            face('lueur', [(cx-4, cy-3.15, z1+1), (cx+4, cy-3.15, z1+1), (cx+4, cy-3.15, z1+3.8), (cx-4, cy-3.15, z1+3.8)], 0, .8)
            face('zinc', [(cx-6, cy-4, z1+5), (cx+6, cy-4, z1+5), (cx, cy, z1+9)], .4); face('zinc', [(cx+6, cy+4, z1+5), (cx-6, cy+4, z1+5), (cx, cy, z1+9)], .4)
            face('zinc', [(cx-6, cy+4, z1+5), (cx-6, cy-4, z1+5), (cx, cy, z1+9)], .4); face('zinc', [(cx+6, cy-4, z1+5), (cx+6, cy+4, z1+5), (cx, cy, z1+9)], .4)
    # guirlande de lampes sous la rive
    for i in range(int((x1-x0)/9)):
        t = x0+4.5+9*i
        if rnd.random() < .7: face('lueur', [(t-.55, y0-2.35, z1-2.6), (t+.55, y0-2.35, z1-2.6), (t+.55, y0-2.35, z1-1.4), (t-.55, y0-2.35, z1-1.4)], 0, 1.0)

def dents(x0, x1, y0, y1, z, h, k, sens=1):
    """comble à chéneaux : dents de verre, faîtages de laiton, mastic refait"""
    l = (x1-x0)/k
    for i in range(k):
        a, b = x0+i*l, x0+(i+1)*l; m = a+l*(.78 if sens > 0 else .22)
        bands = 3
        for j in range(bands):
            ya, yb = y0+(y1-y0)*j/bands, y0+(y1-y0)*(j+1)/bands
            mat, it = eclat(i*.8, j/3.+.15, x0*.07+z)
            if j == 1 and i == k//2: mat, it = 'tole_rouillee', 1.0
            face(mat, [(a, ya, z), (m, ya, z+h), (m, yb, z+h), (a, yb, z)], 0 if mat == 'lueur' else .3, it)
        face('zinc', [(m, y0, z+h), (b, y0, z), (b, y1, z), (m, y1, z+h)], .45)
        face('lueur' if rnd.random() < .5 else 'vitre_sale', [(a, y0, z), (b, y0, z), (m, y0, z+h)], 0, .55)
        tige((m, y0-.4, z+h), (m, y1, z+h), .45, 'laiton', n=3)
        ruban((a, y0-.3, z), (m, y0-.3, z+h), .7, 'laiton_mat'); ruban((m, y0-.3, z+h), (b, y0-.3, z), .7, 'fer_noir'); ruban((m, y0-.3, z), (m, y0-.3, z+h), .45, 'fer_noir')
    bx(x0-1, x1+1, y0-1.4, y0, z-1.6, z+.2, 'cuivre', '+y', .5)          # chéneau
    for i in range(k+1): tige((x0+i*l, y0-1.2, z-14), (x0+i*l, y0-1.2, z-1.4), .35, 'cuivre', n=3)

def berceau(cx, y0, y1, zs, r, k, na=14, fac=.92, pignon=True, lit=.62, lancettes=False):
    """grande serre en berceau : faîtage selon Y, pignon rayonnant sur -Y"""
    A = lambda a, y, rr=r: (cx+rr*math.cos(a), y, zs+rr*fac*math.sin(a))
    angs = np.linspace(0, math.pi, na+1)
    for j in range(k):
        ya, yb = y0+(y1-y0)*j/k, y0+(y1-y0)*(j+1)/k
        for i in range(na):
            mat, it = eclat(j*.9, 1-abs(i+.5-na/2)/(na/2) , cx)
            if rnd.random() < .012: mat, it = 'email_blanc', 1.0                       # carreau bouché d'une tôle émaillée
            face(mat, [A(angs[i], ya), A(angs[i], yb), A(angs[i+1], yb), A(angs[i+1], ya)], 0 if mat == 'lueur' else .3, it)
    for j in range(k+1):
        y = y0+(y1-y0)*j/k
        for i in range(na): tige(A(angs[i], y, r+.8), A(angs[i+1], y, r+.8), .8 if j in (0, k) else .45, 'laiton' if j % 2 == 0 else 'laiton_mat', n=3)
    for i in range(0, na+1, 2): tige(A(angs[i], y0, r+.6), A(angs[i], y1, r+.6), .35, 'fer_noir', n=3)
    # lanterneau de faîte
    bx(cx-r*.14, cx+r*.14, y0+6, y1-6, zs+r*fac-1.5, zs+r*fac+5, 'fonte', '-z', .3)
    for y in np.arange(y0+9, y1-12, 9.0):
        for s in (-1, 1): face('lueur', [(cx+s*r*.143, y, zs+r*fac+1), (cx+s*r*.143, y+s*5, zs+r*fac+1), (cx+s*r*.143, y+s*5, zs+r*fac+4), (cx+s*r*.143, y, zs+r*fac+4)], 0, .7)
    face('cuivre', [(cx-r*.19, y0+5, zs+r*fac+5), (cx, y0+5, zs+r*fac+9), (cx, y1-5, zs+r*fac+9), (cx-r*.19, y1-5, zs+r*fac+5)], .4); face('cuivre', [(cx, y0+5, zs+r*fac+9), (cx+r*.19, y0+5, zs+r*fac+5), (cx+r*.19, y1-5, zs+r*fac+5), (cx, y1-5, zs+r*fac+9)], .4)
    for y in np.arange(y0+5, y1, 12.0): tige((cx, y, zs+r*fac+9), (cx, y, zs+r*fac+14), .35, 'laiton', n=3)
    if pignon and lancettes:   # orgue de verre : lancettes debout, sous l'archivolte
        H = lambda x: r*fac*math.sqrt(max(0., 1-((x-cx)/r)**2))
        m = 9; l = 2*r/m
        face('brique_vernissee', [A(a, y0-.1, r) for a in angs], .3)
        for i in range(m):
            x = cx-r+l*(i+.5); h = min(H(x-l*.32), H(x+l*.32))-3
            if h < 8: continue
            face('lueur', [(x-l*.3, y0-.12, zs+2.5), (x+l*.3, y0-.12, zs+2.5), (x+l*.3, y0-.12, zs+h-5), (x, y0-.12, zs+h), (x-l*.3, y0-.12, zs+h-5)], 0, (.65, .45, .55)[abs(i-m//2) % 3])
            ruban((x, y0-.9, zs+2.5), (x, y0-.9, zs+h), .7, 'fer_noir')
            for v in np.arange(zs+14, zs+h-4, 12.0): ruban((x-l*.3, y0-.9, v), (x+l*.3, y0-.9, v), .8, 'fer_noir')
        for i in range(m+1):
            x = cx-r+l*i; ruban((x, y0-1.3, zs), (x, y0-1.3, zs+H(x)+(5 if 0 < i < m else 0)), 1.7, 'laiton_mat')
        for i in range(na): ruban(A(angs[i], y0-1.6, r), A(angs[i+1], y0-1.6, r), 3.4, 'laiton')
        ruban((cx-r-3, y0-1.8, zs), (cx+r+3, y0-1.8, zs), 2.8, 'laiton')
    if pignon:
        rr = [0, .34, .68, 1.0]; n = na
        for i in range(n):
            a, b = angs[i], angs[i+1]
            for j in range(3 if not lancettes else 0):
                it = (.9, .55, .34)[j]*(1.0 if math.sin(i*.9+cx) > -.5 else .45); q = rnd.random()
                if j == 0: face('lueur', [A(a, y0-.08, r*rr[1]), A(b, y0-.08, r*rr[1]), (cx, y0-.08, zs)], 0, it)
                else: face('lueur' if q < .95 else 'vitre_sale', [A(a, y0-.08, r*rr[j]), A(a, y0-.08, r*rr[j+1]), A(b, y0-.08, r*rr[j+1]), A(b, y0-.08, r*rr[j])], 0, it)
            for j in (() if lancettes else (1, 2, 3)): ruban(A(a, y0-1, r*rr[j]), A(b, y0-1, r*rr[j]), 2.6 if j == 3 else 1.0, 'laiton' if j == 3 else 'fer_noir')
        for i in range(0 if lancettes else n+1): ruban((cx, y0-1.2, zs), A(angs[i], y0-1.2, r), .9 if i % 2 == 0 else .5, 'laiton_mat' if i % 2 == 0 else 'fer_noir')
        if not lancettes: ruban((cx-r-3, y0-1.6, zs), (cx+r+3, y0-1.6, zs), 2.4, 'laiton')
        for s in (-1, 1):   # tourelles d'angle du pignon
            x = cx+s*(r+3)
            revol(x, y0, [(4.5, zs-6), (4.5, zs+r*.45), (5.6, zs+r*.45+1), (5.6, zs+r*.45+3)], 'email_blanc', 8)
            revol(x, y0, [(5.0, zs+r*.45+3), (3.2, zs+r*.45+8), (.2, zs+r*.45+(18 if s < 0 else 13))], 'peinture_verte', 8)
            for v in (2, 9, 16): face('lueur', [(x-1.3, y0-4.6, zs+v), (x+1.3, y0-4.6, zs+v), (x+1.3, y0-4.6, zs+v+4), (x-1.3, y0-4.6, zs+v+4)], 0, .9)

def eclat(u, v, germe):
    """lumière des verres par salons : grandes plages contiguës, plus chaudes en bas, noires vers le faîte"""
    q = math.sin(u*1.9+germe)+math.sin(u*.83+v*2.3+germe*2.7)*.8-v*1.5
    if q > .45: return 'lueur', .46
    if q > -.45: return 'lueur', .30
    if q > -1.1: return 'lueur', .17
    return 'vitre_sale', 1.0

def profil_dome(r, z, h):
    return [(r*math.cos(t), z+h*math.sin(t)) for t in (0, .28, .55, .82, 1.08, 1.32)]
def dome(cx, cy, z, r, h, tambour, n=16, lanterne=True, lit=.6, colonnes=True, gain=1.0):
    """coupole de verre à côtes de laiton sur tambour à colonnettes"""
    zt = z+tambour
    revol(cx, cy, [(r*.98, z-2), (r*.98, zt)], 'brique_vernissee', n)
    for i in range(n):
        a = TAU*(i+.5)/n; c, s = math.cos(a), math.sin(a)
        if s > .55: continue
        o = V3((cx+r*.99*c, cy+r*.99*s, z+1.5)); t = V3((-s, c, 0))*(r*math.pi/n*.55); o += V3((c, s, 0))*.3
        h_ = tambour*.7
        face('lueur' if rnd.random() < lit+.15 else 'vitre_sale', [o-t, o+t, o+t+V3((0, 0, h_*.72)), o+V3((0, 0, h_)), o-t+V3((0, 0, h_*.72))], 0, rnd.choice((1.0, .8, .6)))
        if colonnes:
            b = TAU*i/n; q = (cx+(r+1.4)*math.cos(b), cy+(r+1.4)*math.sin(b)); tige((q[0], q[1], z-1), (q[0], q[1], zt), .75, 'fonte')
    tore(cx, cy, zt-1.4, r*.98, 1.8, 2.8, 'laiton_mat', n)
    tore(cx, cy, z-1, r*.98, 1.2, 2.4, 'pierre', n)
    P = profil_dome(r, zt+.4, h)
    for k, ((ra, za), (rb, zb)) in enumerate(zip(P, P[1:])):
        A, B = anneau(cx, cy, za, ra, n), anneau(cx, cy, zb, rb, n)
        for i in range(n):
            j = (i+1) % n; mat, it = eclat(i*TAU/n*1.6, k/5., cx*.3)
            if rnd.random() < .015: mat, it = 'email_blanc', 1.0
            elif gain > 1: mat, it = 'lueur', {.46: .85, .30: .55, .17: .34}.get(it, .17) if mat == 'lueur' else .17     # le salon du sommet : tout allumé
            face(mat, [A[i], A[j], B[j], B[i]], 0 if mat == 'lueur' else .3, it)
    Pr = profil_dome(r+.7, zt+.4, h+.5)
    for i in range(n):
        a = TAU*i/n; c, s = math.cos(a), math.sin(a)
        if s > .75: continue
        for (ra, za), (rb, zb) in zip(Pr, Pr[1:]): tige((cx+ra*c, cy+ra*s, za), (cx+rb*c, cy+rb*s, zb), .65 if i % 2 == 0 else .4, 'laiton', n=3)
    for k in (2, 4): ra, za = P[k]; tore(cx, cy, za-.3, ra, .7, .8, 'laiton_mat', n)
    rh, zh = P[-1]; tore(cx, cy, zh-.5, rh, 2, 1.5, 'laiton', n)
    if lanterne:
        lh = r*.22
        revol(cx, cy, [(rh*.8, zh), (rh*.8, zh+lh)], 'fonte', 8)
        for i in range(8):
            a = TAU*(i+.5)/8; c, s = math.cos(a), math.sin(a); o = V3((cx+rh*.81*c, cy+rh*.81*s, zh+lh*.2)); t = V3((-s, c, 0))*(rh*.2)
            face('lueur', [o-t, o+t, o+t+V3((0, 0, lh*.6)), o-t+V3((0, 0, lh*.6))], 0, 1.0)
        revol(cx, cy, [(rh*1.05, zh+lh), (rh*.6, zh+lh+rh*.55), (rh*.12, zh+lh+rh*.9), (rh*.1, zh+lh+rh*1.5)], 'peinture_verte' if gain <= 1 else 'laiton', 8)
        tige((cx, cy, zh+lh+rh*1.4), (cx, cy, zh+lh+rh*1.5+9), .45, 'laiton', n=3)
        return zh+lh+rh*1.5+9
    return zh

def pile(x0, x1, y0, y1, h, mat='brique'):
    bx(x0-2.5, x1+2.5, y0-2.5, y1+2.5, 0, 5, 'pierre', '-z', .7)
    bx(x0, x1, y0, y1, 4.8, h, mat, '-z', .7)
    for t in (x0+1.5, x1-1.5): bx(t-1.5, t+1.5, y0-2, y0, 4.8, h-4, mat, '+y -z', .7)
    bx(x0-1.5, x1+1.5, y0-1.5, y1+1.5, h-2.4, h, 'pierre', '', .6)

def arche(xa, xb, y, zn, zh, mat='fer_noir', ep=2.2, n=8):
    """arc de fonte entre deux piles (sommiers à zn, tablier à zh), tympans ajourés et tirants"""
    cx, a = (xa+xb)/2, (xb-xa)/2; fl = min(a*.62, zh-zn-3.5)
    pts = [(cx-a*math.cos(t), y, zn+fl*math.sin(t)) for t in np.linspace(0, math.pi, n+1)]
    for p, q in zip(pts, pts[1:]): tige(p, q, ep*.55, mat, .5, n=4)
    for i in range(1, n): ruban(pts[i], (pts[i][0], y, zh-1), .7, 'fonte', .5)
    for dz in (0, 1.6): ruban((xa, y-.8, zn+dz), (xb, y-.8, zn+dz), .5, 'acier', .4)
    bx(xa-1, xb+1, y-1.6, y+1.6, zh-1.6, zh+.4, mat, '', .5)
    ruban((xa, y-1.7, zh+2.2), (xb, y-1.7, zh+2.2), .35, 'laiton_mat')

# ------------------------------------------------ 1. socle : piles et arcs (l'effort descend au sol)
X = [-297, -252, -214, -168, -122, -80, -30, 16, 62, 108, 158, 204, 252, 297]
for i, x in enumerate(X):
    w = (6.5, 5, 8, 5.5)[i % 4]; y = -292 + (0, 20, 8, 30, 4)[i % 5]
    w_ = min(w, 297-abs(x)+3)
    pile(x-w_, x+w_, y, y+22, 31, ('brique', 'brique', 'pierre')[i % 3])
    if i % 2 == 0: revol(x, y-1, [(2.6, 31), (2.6, 34), (.2, 39)], 'tole_rouillee', 6)
for a, b in zip(X, X[1:]):
    y = -270 + (0 if (a//10) % 2 else 6)
    arche(a+5, b-5, y, 14 if (b-a) > 46 else 17, 30.5)
    # tablier : passerelle haute, fanaux
    bx(a, b, -276, -250, 29, 31, 'tole', '', .55)
    for t in np.arange(a+7, b-3, 13.0):
        ruban((t, -276.3, 31), (t, -276.3, 34.5), .45, 'fer_noir')
        if rnd.random() < .6: face('lueur', [(t-.8, -276.6, 34.2), (t+.8, -276.6, 34.2), (t+.8, -276.6, 36), (t-.8, -276.6, 36)], 0, .9)
    ruban((a, -276.2, 33.4), (b, -276.2, 33.4), .35, 'fer_noir')
# ateliers des Presses pendus dans les arches basses : petites lueurs dans la fumée
for a, b in zip(X, X[1:]):
    if rnd.random() < .62:
        cx = (a+b)/2+rnd.uniform(-6, 6); h = rnd.uniform(8, 17); w = rnd.uniform(7, 12); y = -258
        bx(cx-w, cx+w, y, y+16, 0, h, rnd.choice(('tole_rouillee', 'brique', 'tole')), '-z', .8)
        face('tole_rouillee', [(cx-w-1, y-1, h), (cx+w+1, y-1, h), (cx+w*.3, y+8, h+5), (cx-w*.3, y+8, h+5)], .7)
        for u in np.arange(-w+2.5, w-2, 4.5):
            if rnd.random() < .6: bx(cx+u, cx+u+2.2, y-.4, y+.3, h*.35, h*.35+2.8, 'lueur', '+y', 0, rnd.choice((.45, .65)))
# mur de fond sombre et piles d'arrière (assise de 600 x 600 m)
for x0, x1, h in ((-285, -150, 27), (-140, 20, 29), (30, 170, 25), (180, 285, 28)):
    bx(x0, x1, -232, -200, 0, h, 'brique', '-z', .8)
    for t in np.arange(x0+10, x1-6, 17.0):
        face('trou', [(t-5, -232.3, 0), (t+5, -232.3, 0), (t+5, -232.3, 14), (t, -232.3, 19), (t-5, -232.3, 14)], .8)
        if rnd.random() < .3: face('lueur', [(t-2, -232.5, 2), (t+2, -232.5, 2), (t+2, -232.5, 7), (t-2, -232.5, 7)], 0, .45)
for x, y, h in ((-288, -90, 34), (-285, 110, 26), (-270, 285, 20), (-90, 288, 24), (100, 285, 18), (272, 286, 22), (288, 100, 28), (290, -80, 33), (-160, 130, 28), (130, 140, 26)):
    pile(x-9, x+9, y-11, y+11, h)
    bx(x-6, x+6, y-6, y+6, h-.3, h+4, 'tole', '-z', .7)
for a, b in (((-285, 110, 24), (-160, 130, 24)), ((-270, 285, 17), (-90, 288, 17)), ((-90, 288, 19), (100, 285, 16)), ((100, 285, 16), (272, 286, 19)), ((290, -80, 29), (288, 100, 26)), ((288, 100, 24), (272, 286, 19)), ((-288, -90, 30), (-285, 110, 24)), ((-285, 110, 23), (-270, 285, 18))):
    tige(a, b, 2.2, 'fer_noir', .7); tige((a[0], a[1], a[2]-6), (b[0], b[1], b[2]-6), .8, 'fer_noir', .7, n=3)

# ------------------------------------------------ 2. Arcades : trois corps à galeries, retraits et ruelles-canyons
gradin(-278, -124, -238, -60, 30, 2, 17, 'brique_vernissee', 'g d', 17.1)
gradin(-108, 58, -262, -90, 30, 3, 16.5, 'email_blanc', 'g d', 16.6, .72)
gradin(76, 262, -218, -40, 30, 2, 17, 'brique_vernissee', 'g d', 16.9)
# aile avancée ouest : avant-corps bas avec pignon
gradin(-292, -238, -266, -225, 30, 1, 19, 'peinture_creme', 'g d', 13.5, .7, saillies=False)
face('zinc', [(-294, -268, 49), (-265, -268, 63), (-265, -225, 63), (-294, -225, 49)], .4); face('zinc', [(-265, -268, 63), (-236, -268, 49), (-236, -225, 49), (-265, -225, 63)], .4)
face('lueur', [(-288, -267.5, 49.5), (-242, -267.5, 49.5), (-265, -267.5, 60.5)], 0, .55)
for x in (-277, -265, -253): ruban((x, -268, 49), (x, -268, 62-abs(x+265)*.45), .7, 'fer_noir')
# passerelles couvertes au-dessus des ruelles
for x0, x1, z, y in ((-124, -108, 50, -225), (58, 76, 58, -205), (-124, -108, 64, -190)):
    bx(x0-2, x1+2, y, y+9, z, z+9, 'fonte', '', .4)
    face('cuivre', [(x0-2, y-.5, z+9), (x1+2, y-.5, z+9), (x1+2, y+4.5, z+13), (x0-2, y+4.5, z+13)], .4)
    for t in np.arange(x0+1, x1-1, 4.0): face('lueur', [(t, y-.2, z+2.5), (t+2.6, y-.2, z+2.5), (t+2.6, y-.2, z+7), (t, y-.2, z+7)], 0, .85)
    arche(x0, x1, y+4, z-9, z+.5, 'fonte', 1.4, 6)

# ------------------------------------------------ 3. le Comptoir : façade d'émail blanc, un cours, une date
cx, y = 205, -250
bx(cx-34, cx+34, y, -212, 29, 79, 'email_blanc', '-z', .2)
for t in (-34, -20, 20, 34): bx(cx+t-2.2, cx+t+2.2, y-2.5, y+.2, 29, 84 if abs(t) > 25 else 81, 'email_blanc', '+y -z', .25); revol(cx+t, y-1, [(2.8, 81), (.2, 90)], 'laiton', 4, math.pi/4)
bx(cx-37, cx+37, y-3.2, y+.2, 76, 80, 'laiton_mat', '+y', .3)
face('peinture_creme', [(cx-20, y-.3, 79), (cx+20, y-.3, 79), (cx+12, y-.3, 92), (cx, y-.3, 97), (cx-12, y-.3, 92)], .2)
for a, b in (((-20, 79), (-12, 92)), ((-12, 92), (0, 97)), ((0, 97), (12, 92)), ((12, 92), (20, 79))): ruban((cx+a[0], y-1, a[1]), (cx+b[0], y-1, b[1]), 2.2, 'laiton')
def cadran(x, y, z, r, n=20):
    C = [(x+r*math.cos(a), y, z+r*math.sin(a)) for a in np.linspace(0, TAU, n, endpoint=False)]
    face('lueur', C, 0, .85)
    for i in range(n): a, b = TAU*i/n, TAU*(i+1)/n; ruban((x+r*1.1*math.cos(a), y-.4, z+r*1.1*math.sin(a)), (x+r*1.1*math.cos(b), y-.4, z+r*1.1*math.sin(b)), r*.2, 'laiton')
    for i in range(12): a = TAU*i/12; ruban((x+r*.72*math.sin(a), y-.6, z+r*.72*math.cos(a)), (x+r*.94*math.sin(a), y-.6, z+r*.94*math.cos(a)), r*.09, 'encre')
    ruban((x, y-.8, z), (x+r*.45, y-.8, z+r*.3), r*.13, 'encre'); ruban((x, y-.9, z), (x-r*.15, y-.9, z+r*.8), r*.09, 'encre')
bx(cx-12, cx+12, y-1.3, y, 54, 77, 'brique_vernissee', '+y', .2)
cadran(cx, y-1.5, 66, 9.5)
# tambours à chiffres (le cours) et baies du rez
bx(cx-17, cx+17, y-2, y, 46, 55, 'encre', '+y', 0)
for i in range(6):
    t = cx-14+i*5.6; bx(t-2.2, t+2.2, y-2.4, y-1.9, 47.2, 53.8, 'email_blanc', '+y', .1)
    for v in ((0, 2), (1.8, -1.5))[i % 2:]: ruban((t-1, y-2.5, 50.5+v[0]-1.5), (t+1, y-2.5, 50.5+v[1]), .8, 'encre')
for t in (-27, -13.5, 0, 13.5, 27): baie_arc(cx+t, y, 31, 8.5, 12, 1.0, 'laiton_mat', False, True, 6)
for t in (-27, 27):
    for z in (46, 60): baie_arc(cx+t, y, z, 7, 11, .7, 'fonte', True, True, 5)

# ------------------------------------------------ 4. la Verrière : terrasses, grande serre, rotonde, sheds
# attiques sous les serres (salons de plain-pied)
def attique(x0, x1, y0, y1, z0, z1, mat='email_blanc'):
    bx(x0, x1, y0, y1, z0-.5, z1, mat, '-z', .2)
    for t in np.arange(x0+3, x1-5, 7.5):
        face('lueur' if rnd.random() < .78 else 'vitre_sale', [(t, y0-.3, z0+2), (t+4.6, y0-.3, z0+2), (t+4.6, y0-.3, z1-3), (t, y0-.3, z1-3)], 0, rnd.choice((1.0, .8, .6)))
        ruban((t-1.4, y0-1, z0), (t-1.4, y0-1, z1), 1.0, 'laiton_mat')
    bx(x0-1.5, x1+1.5, y0-2, y0+.2, z1-1.8, z1+.2, 'laiton_mat', '+y', .3)
# serre centrale sur le corps B
attique(-92, 42, -234, -110, 79.5, 88)
berceau(-25, -232, -112, 88, 42, 6, 16, lancettes=True)       # basse : le sommet se voit de la rue par-dessus
# le sommet : grand tambour à deux étages, contreforts en arc, quatre lanternons, coupole maîtresse
SOM = (-25, -100)
attique(-82, 32, -140, -52, 87, 124, 'brique_vernissee')
attique(-68, 18, -136, -60, 124, 142, 'email_blanc')
dome(SOM[0], SOM[1], 142, 45, 50, 26, 16, True, .75, gain=1.7)
for s in (-1, 1):
    for q in (-1, 1):
        x, y = SOM[0]+s*52, SOM[1]+q*32
        revol(x, y, [(6.5, 115), (6.5, 160), (8, 161), (8, 163)], 'email_blanc', 8)
        dome(x, y, 163, 8, 13, 7, 10, True, .7, False)
        for k, (za, zb) in enumerate(((158, 172), (142, 156))):   # arcs-boutants de fonte vers le tambour
            a = (x-s*3, y, za); b = (SOM[0]+s*31, SOM[1]+q*31, zb+6); m = lerp(a, b, .5); m = (m[0], m[1], m[2]+4-k*2)
            tige(a, m, 1.1, 'fer_noir' if k else 'laiton_mat'); tige(m, b, 1.1, 'fer_noir' if k else 'laiton_mat')
# terrasses latérales du sommet : marches de la montagne
for x0, x1, z1 in ((-130, -86, 108), (36, 82, 112)):
    attique(x0, x1, -130, -64, 78, z1, 'email_blanc' if x0 > 0 else 'brique_vernissee')
    dome((x0+x1)/2, -97, z1, 19, 26, 16, 12, True, .6, False)
# rotonde ouest (la plus grande coupole)
attique(-270, -134, -214, -90, 64, 76)
ROT = (-197, -150, 76, 56, 62, 18)
rot_haut = dome(*ROT, 20, True, .58)
dome(-253, -196, 76, 17, 24, 10, 12, True, .7, False)
dome(-138, -108, 76, 24, 32, 20, 12, True, .6, False)
dents(-272, -150, -232, -214, 66, 8, 7, 1)
dents(-132, -94, -238, -150, 64, 8, 2, -1)
# est : sheds étagés et berceau en travers
dents(78, 170, -214, -170, 64, 11, 6, 1)
attique(96, 256, -168, -96, 64, 78, 'brique_vernissee')
dents(182, 260, -168, -100, 78, 9, 5, -1)
berceau(186, -150, -100, 84, 28, 3, 10, .95, True, .7)
attique(150, 224, -152, -98, 77.8, 84.5)
# arrière : silhouettes qui étagent la montagne
attique(-190, 80, -92, -20, 60, 80, 'brique_vernissee')
dome(-112, -40, 80, 38, 50, 22, 12, True, .55, False)
dome(66, -52, 80, 26, 30, 14, 12, True, .55, False)
bx(-270, -180, -60, 40, 0, 68, 'brique', '-z', .7); dents(-268, -182, -60, 36, 68, 10, 4)
bx(110, 250, -40, 60, 0, 60, 'brique', '-z', .7); dents(112, 248, -40, 56, 60, 10, 6, -1)
bx(-120, 60, -20, 70, 0, 52, 'brique', '-z', .7); dents(-118, 58, -20, 66, 52, 9, 7)

# ------------------------------------------------ 5. tour du Tarage (le sommet à l'est) et aiguille des Vents-Libres
tx, ty = 108, -176
def fut(z0, z1, c, mat, baies=True):
    bx(tx-c, tx+c, ty-c, ty+c, z0, z1, mat, '-z', .25)
    for s in (-1, 1):
        for q in (-1, 1): tige((tx+s*c, ty+q*c, z0), (tx+s*c, ty+q*c, z1+1), 1.1, 'laiton_mat' if q < 0 else 'fonte')
    if baies:
        for z in np.arange(z0+4, z1-9, 12.0):
            for u in (-c*.45, c*.45):
                face('lueur' if rnd.random() < .68 else 'vitre_sale', [(tx+u-2.1, ty-c-.1, z), (tx+u+2.1, ty-c-.1, z), (tx+u+2.1, ty-c-.1, z+6.5), (tx+u, ty-c-.1, z+8.5), (tx+u-2.1, ty-c-.1, z+6.5)], 0, rnd.choice((1.0, .75, .55)))
                for s in (-1, 1): face('lueur' if rnd.random() < .5 else 'vitre_sale', [(tx+s*(c+.3), ty+s*(u-2), z), (tx+s*(c+.3), ty+s*(u+2), z), (tx+s*(c+.3), ty+s*(u+2), z+7), (tx+s*(c+.3), ty+s*(u-2), z+7)], 0, .7)
    bx(tx-c-2.5, tx+c+2.5, ty-c-2.5, ty+c+2.5, z1-1.5, z1+1, 'pierre', '', .35)
fut(29, 82, 17, 'brique_vernissee', True)
fut(82, 134, 13.5, 'brique', True)
fut(134, 160, 11.5, 'email_blanc', False)
cadran(tx, ty-11.9, 147, 8.5)
for s in (-1, 1):   # cadrans de flanc, aveugles de face
    C = [(tx+s*11.8, ty+8*math.cos(a)*s, 147+8*math.sin(a)) for a in np.linspace(0, TAU, 16, endpoint=False)]; face('lueur', C, 0, .7)
for s in (-1, 1):
    for q in (-1, 1): revol(tx+s*12, ty+q*12, [(2.4, 160), (2.4, 170), (3.2, 171), (.2, 180)], 'peinture_verte', 6)
# lanterne ajourée et flèche
for i in range(8): a = TAU*(i+.5)/8; tige((tx+9*math.cos(a), ty+9*math.sin(a), 160), (tx+9*math.cos(a), ty+9*math.sin(a), 176), .9, 'laiton', n=3)
revol(tx, ty, [(5, 159), (5, 176)], 'lueur', 8, it=.8)
tore(tx, ty, 175, 8.5, 2, 2, 'laiton_mat', 8, math.pi/8)
revol(tx, ty, [(11, 177), (8, 184), (3.5, 190), (2.0, 196), (1.7, 198)], 'peinture_verte', 8, math.pi/8)
revol(tx, ty, [(1.7, 198), (1.0, 218), (.35, 238)], 'laiton', 6)
for z, rr in ((203, 4.5), (214, 3)): tore(tx, ty, z, rr-1.2, .9, 1.2, 'laiton', 8)
tige((tx-9, ty, 222), (tx+9, ty, 222), .45, 'laiton', n=3); face('laiton', [(tx+9, ty, 219.5), (tx+15, ty, 222), (tx+9, ty, 224.5)]); face('laiton', [(tx-9, ty, 220.8), (tx-12, ty, 222), (tx-9, ty, 223.2)])

# ------------------------------------------------ 6. mât d'amarrage
mx, my = 232, -128
def coins(z, c): return [(mx-c, my-c, z), (mx+c, my-c, z), (mx+c, my+c, z), (mx-c, my+c, z)]
niv = [(76, 13), (102, 11.2), (126, 9.5), (148, 8), (168, 6.7), (186, 5.6), (202, 4.6), (216, 3.8), (228, 3)]
for (za, ca), (zb, cb) in zip(niv, niv[1:]):
    A, B = coins(za, ca), coins(zb, cb)
    for i in range(4):
        j = (i+1) % 4; tige(A[i], B[i], .8, 'fer_noir', n=4); tige(B[i], B[j], .4, 'fer_noir', n=3)
        if i != 2: tige(A[i], B[j], .35, 'fer_noir', n=3); tige(A[j], B[i], .35, 'fer_noir', n=3)
for z, r in ((168, 11), (216, 7)):
    bx(mx-r, mx+r, my-r, my+r, z, z+1.2, 'tole', '', .4)
    for a, b in zip(coins(z+4, r), coins(z+4, r)[1:]+coins(z+4, r)[:1]): tige(a, b, .3, 'laiton_mat', n=3)
    for p in coins(z+1, r): tige(p, (p[0], p[1], z+4), .3, 'fer_noir', n=3)
bx(mx-4.5, mx+4.5, my-4.5, my+4.5, 228, 236, 'peinture_rouge', '', .3); face('lueur', [(mx-3, my-4.7, 230), (mx+3, my-4.7, 230), (mx+3, my-4.7, 234), (mx-3, my-4.7, 234)], 0, 1.0)
revol(mx, my, [(6, 236), (3, 240), (.9, 242), (.6, 260)], 'cuivre', 8)
face('signal_rouge', [(mx-1.6, my-1, 252), (mx+1.6, my-1, 252), (mx+1.6, my-1, 255.5), (mx-1.6, my-1, 255.5)], 0)

# ------------------------------------------------ 7. funiculaire : voie inclinée, deux cabines, roues de câble en tête et au pied
f0, f1 = V3((-116, -283, 5)), V3((-58, -262, 80.5))
dir_ = (f1-f0)
for s in (-4.2, 4.2):
    o = V3((s, 0, 0)); tige(f0+o, f1+o, .9, 'fer_noir', .5)
    tige(f0+o+V3((0, 0, -4)), f1+o+V3((0, 0, -4)), .5, 'fer_noir', .5, n=3)
    for i in range(14): a = f0.lerp(f1, i/14)+o; b = f0.lerp(f1, (i+1)/14)+o; tige(a+V3((0, 0, -4)), b, .3, 'fer_noir', .5, n=3)
for i in range(26): p = f0.lerp(f1, (i+.5)/26); tige(p+V3((-5.5, 0, 0)), p+V3((5.5, 0, 0)), .45, 'fonte', .5, n=3)
for t in (.22, .5, .76):
    p = f0.lerp(f1, t)
    for s in (-4.2, 4.2): tige((p.x+s, p.y, 0 if t < .9 else 30), (p.x+s, p.y, p.z-3.5), 1.1, 'brique', .7)
    tige((p.x-4.2, p.y, p.z*.5), (p.x+4.2, p.y, p.z*.5), .6, 'fer_noir', n=3)
def cabine(t, mat):
    p = f0.lerp(f1, t)
    bx(p.x-5, p.x+5, p.y-5, p.y+4, p.z+1, p.z+9.5, mat, '', .35)
    face('cuivre', [(p.x-5.8, p.y-5.8, p.z+9.5), (p.x+5.8, p.y-5.8, p.z+9.5), (p.x+3, p.y, p.z+12.5), (p.x-3, p.y, p.z+12.5)], .4)
    for u in (-3.9, -1.1, 1.7): face('lueur', [(p.x+u, p.y-5.2, p.z+4), (p.x+u+2.2, p.y-5.2, p.z+4), (p.x+u+2.2, p.y-5.2, p.z+8), (p.x+u, p.y-5.2, p.z+8)], 0, 1.0)
    tige((p.x, p.y, p.z+1.5), (f1.x, f1.y, f1.z+5), .22, 'acier', n=3)
cabine(.34, 'peinture_rouge'); cabine(.66, 'peinture_verte')

ROUES = []
def roue_(nom, c, r, tours, mat='fer_noir', secteur='laiton_mat'):
    """roue de câble (plan x-z), objet propre qui tourne autour de Y"""
    sauve = dict(LOTS); LOTS.clear(); n = 16
    for rr, e in ((r, .9), (r*.8, .45)):
        for i in range(n):
            a, b = TAU*i/n, TAU*(i+1)/n; tige((rr*math.cos(a), rr*math.sin(a), 0), (rr*math.cos(b), rr*math.sin(b), 0), e, mat, n=3)
    for i in range(6): a = TAU*i/6; tige((0, 0, 0), (r*math.cos(a), r*math.sin(a), 0), .5, mat, n=3)
    revol(0, 0, [(1.8, -1.6), (1.8, 1.6)], 'laiton', 8, haut=True)
    q = [(r*k*math.cos(a), r*k*math.sin(a)) for k, a in ((.1, -1.0), (.82, -.55), (.82, .0), (.82, .55), (.1, 1.0))]
    face(secteur, [(x, y, .5) for x, y in q]); face(secteur, [(x, y, -.5) for x, y in q][::-1])
    for (m, s, it), l in LOTS.items():
        o = maillage(nom+'_'+m, l[0], l[1], m); o.matrix_world = repere((c[0]*100, c[1]*100, c[2]*100), (0, -1, 0)); o['suie'] = s; rotor(o, tours)
    LOTS.clear(); LOTS.update(sauve)
# tête de funiculaire : bâti et deux roues
bx(-72, -44, -266, -250, 78, 82, 'fonte', '', .4)
for s in (-13, 13): tige((-58+s, -265, 80), (-58+s*.15, -267, 92), .9, 'fer_noir'); 
tige((-58, -270.5, 92), (-58, -262, 92), 1.4, 'acier'); tige((-58, -262, 80), (-58, -262, 92), 1.6, 'fonte')
roue_('Roue_tete', (-58, -269, 92), 11.5, .05)
bx(-124, -108, -290, -278, 0, 9, 'pierre', '-z', .7); tige((-116, -282, 11), (-116, -293.5, 11), 1.2, 'acier'); tige((-116, -282, 8), (-116, -282, 11), 1.6, 'fonte')
roue_('Roue_pied', (-116, -292, 11), 9, -.064, 'peinture_rouge')

# ------------------------------------------------ 8. artères de vapeur et descentes d'eau (arrivée au socle, montée aux tambours)
def artere(pts, r=3.8):
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        d = (V3(b)-V3(a)).normalized(); tige(V3(a)-d*r*.7, V3(b)+d*r*.7, r*.75, 'email_blanc', .35, n=6)
        L = (V3(b)-V3(a)).length
        for k in range(int(L/17)+1):
            p = V3(a)+d*min(L-1, 3+k*17); tige(p, p+d*1.4, r*.98, 'laiton_mat', n=6)
artere([(68, -274, 0), (68, -274, 34), (68, -228, 40), (68, -228, 56), (84, -228, 56), (84, -228, 48), (94, -228, 48), (94, -222, 100), (94, -196, 100), (94, -170, 82)])
artere([(68, -274, 26), (-4, -276, 27), (-112, -266, 34), (-118, -245, 40), (-118, -245, 72), (-118, -218, 79), (-92, -205, 86)], 3.0)
artere([(-118, -245, 52), (-135, -242, 55), (-135, -220, 62), (-150, -200, 72)], 2.4)
for x, y, za, zb in ((-279, -241, 0, 64), (-200, -241, 30, 66), (-110, -264, 30, 80), (60, -265, 30, 80), (264, -221, 0, 64), (148, -221, 30, 66)):
    tige((x, y, za), (x, y, zb), 1.1, 'cuivre', .5, n=5)
    for z in np.arange(za+6, zb, 13.0): tige((x, y, z), (x, y, z+1), 1.6, 'fer_noir', n=5)
# lyres et vannes apparentes, colonnes de détente au pied
for x, h in ((-236, 52), (24, 46), (232, 49)):
    y = -296
    revol(x, y, [(5, 0), (5, 3), (3.8, 4), (3.8, h-6), (4.6, h-5), (4.6, h-3), (1.2, h)], 'tole_rouillee', 9)
    for z in np.arange(10, h-8, 9.0): tore(x, y, z, 3.8, .9, .7, 'fer_noir', 9)
    tige((x, y, h-1), (x, y, h+6), .9, 'cuivre', n=5); tige((x, y, 24), (x, y+27, 27), 1.3, 'cuivre', n=5)

# ------------------------------------------------ 8 bis. la grande baie des pompes de retour : volant de 40 m, balancier de 60 m, vus du quartier
def mobile(nom, c, dessin, anim_):
    """organe en plan x-z (repère local : x, haut = y, axe = z) qui bouge autour ou le long de ce repère"""
    sauve = dict(LOTS); LOTS.clear(); dessin()
    for (m, su, it), l in LOTS.items():
        o = maillage(nom+'_'+m+'_%d' % int(it*100), l[0], l[1], m); o.matrix_world = repere((c[0]*100, c[1]*100, c[2]*100), (0, -1, 0)); o['suie'] = su; o['intensite'] = it; anim_(o)
    LOTS.clear(); LOTS.update(sauve)
BX, BY, BZ, BR = -6, -274, 55, 22
arc = [(BX+25*math.cos(t), BZ+25*math.sin(t)) for t in np.linspace(0, math.pi, 13)]
face('lueur', [(BX-25, -269, 30), (BX+25, -269, 30)]+[(x, -269, z) for x, z in arc], 0, .2)          # salle des pompes éclairée
for (x, z), (u, w) in zip(arc, arc[1:]):
    face('email_blanc', [(x, -277, z), (u, -277, w), (u, -277, 84), (x, -277, 84)], .3)                     # tympans
    tige((x, -277.6, z), (u, -277.6, w), 2.0, 'laiton'); tige((BX+(x-BX)*1.15, -277.6, BZ+(z-BZ)*1.15), (BX+(u-BX)*1.15, -277.6, BZ+(w-BZ)*1.15), .8, 'fer_noir', n=3)
for s in (-1, 1):
    bx(BX+s*25-(0 if s > 0 else 8), BX+s*25+(8 if s > 0 else 0), -279, -262, 29, 87, 'brique_vernissee', '', .3)
    revol(BX+s*29, -275, [(3.5, 87), (4.2, 90), (.2, 100)], 'peinture_verte', 6)
bx(BX-34, BX+34, -279.5, -262, 84, 87, 'pierre', '', .35)
for x in (-12, 12): tige((BX+x, -276, 30), (BX+x*.15, -276, BZ), 1.6, 'fonte')                              # chevalet du palier
bx(BX-27, BX+27, -279, -262, 28.5, 33, 'fonte', '', .4)
def volant():
    for i in range(20):
        a, b = TAU*i/20, TAU*(i+1)/20
        tige((BR*math.cos(a), BR*math.sin(a), 0), (BR*math.cos(b), BR*math.sin(b), 0), 1.9, 'fer_noir', .4)
        face('laiton', [(BR*.93*math.cos(a), BR*.93*math.sin(a), 1.8), (BR*.93*math.cos(b), BR*.93*math.sin(b), 1.8), (BR*1.04*math.cos(b), BR*1.04*math.sin(b), 1.8), (BR*1.04*math.cos(a), BR*1.04*math.sin(a), 1.8)])
    for i in range(6): a = TAU*i/6; tige((0, 0, 0), (BR*math.cos(a), BR*math.sin(a), 0), 1.2, 'fer_noir', .4)
    revol(0, 0, [(3.6, -2.5), (3.6, 2.8)], 'laiton', 10, haut=True)
    tige((0, 0, 3), (10, 0, 3), 1.6, 'acier'); revol(10, 0, [(2.2, 2), (2.2, 5)], 'laiton', 8, haut=True)
mobile('Volant', (BX, BY, BZ), volant, lambda o: rotor(o, .035))
# balancier sur la corniche
PZ = 104
for s in (-1, 1): tige((BX+s*9, -273, 87), (BX, -273, PZ), 2.0, 'fonte')
tige((BX, -276, PZ), (BX, -270, PZ), 2.2, 'laiton')
def balancier():
    H_ = lambda x: 6.0-3.8*abs(x)/34          # flasques ajourées : deux membrures, montants et croix
    X_ = (-34, -23, -12, 0, 12, 23, 34)
    for x0, x1 in zip(X_, X_[1:]):
        for s in (-1, 1): tige((x0, s*H_(x0), 0), (x1, s*H_(x1), 0), 1.2, 'fonte', .3)
        tige((x0, -H_(x0), 0), (x1, H_(x1), 0), .5, 'laiton_mat', n=3); tige((x0, H_(x0), 0), (x1, -H_(x1), 0), .5, 'laiton_mat', n=3)
    for x in X_: tige((x, -H_(x), 0), (x, H_(x), 0), .8, 'fonte', .3)
    for x in (-34, 0, 34): revol(x, 0, [(3.0, -2), (3.0, 2)], 'laiton', 8, haut=True)
mobile('Balancier', (BX, -275, PZ), balancier, lambda o: oscillant(o, .16, .035))
def bielle(x, z0, long, dephase):
    mobile('Bielle%d' % (x > 0), (BX+x, -274, z0), lambda: (tige((0, -long/2, 0), (0, long/2, 0), 1.0, 'acier', .3), revol(0, 0, [(1.8, -1.5), (1.8, 1.5)], 'laiton', 6, haut=True)),
           lambda o: anime_z(o, dephase))
def anime_z(o, dephase):
    e = pivot('tige_bielle', o.matrix_world.translation, None, (0, 0, 1)); attacher([o], e); e['libre'] = [2.0, .035, 34*math.sin(.16)*100, dephase]
bielle(34, 94, 20, 0.); bielle(-34, 97, 14, .5)
# cylindre à vapeur (arrivée) sous le bout gauche du balancier
revol(BX-34, -274, [(5.5, 85), (5.5, 96), (6.5, 97), (2, 99)], 'laiton_mat', 10)
tore(BX-34, -274, 89, 5.5, 1.2, 1.0, 'fer_noir', 10)
# la vapeur, du sol au tambour du sommet : on la suit du doigt
artere([(BX-44, -282, 0), (BX-44, -282, 90), (BX-34, -274, 90)], 3.6)
artere([(BX-34, -270, 92), (-84, -244, 94), (-84, -150, 100), (-82, -136, 128), (-78, -104, 154), (-66, -100, 156)], 3.6)

# ------------------------------------------------ 9. les Laveuses
def laveuse(nom, c, cap, peigne=None, rustine='tole', helices=True):
    """aérostat de 60 m x 14 m, nez vers +u ; cap : rotation autour de Z ; peigne : fonction (x, y) -> z de la surface brossée"""
    ca, sa = math.cos(cap), math.sin(cap)
    W = lambda u, v, w: (c[0]+u*ca-v*sa, c[1]+u*sa+v*ca, c[2]+w)
    st = [(-30, .5), (-27, 2.6), (-21, 4.9), (-13, 6.5), (-3, 7.1), (8, 7.0), (18, 6.0), (25, 4.2), (29, 2.2), (30.5, .3)]
    n = 14
    R_ = [[W(u, r*math.cos(TAU*i/n), r*math.sin(TAU*i/n)) for i in range(n)] for u, r in st]
    for k, (A, B) in enumerate(zip(R_, R_[1:])):
        for i in range(n):
            j = (i+1) % n; mat = 'fer_blanc'
            if i in (2, 3, 4) and k % 3 == 1: mat = 'zinc'
            if rnd.random() < .07: mat = rnd.choice((rustine, 'tole_rouillee'))
            face(mat, [A[i], B[i], B[j], A[j]], .55 if i < 7 else .3)
    for u, r in ((-21, 4.9), (-3, 7.1), (18, 6.0)):
        for i in range(n): tige(W(u, (r+.15)*math.cos(TAU*i/n), (r+.15)*math.sin(TAU*i/n)), W(u, (r+.15)*math.cos(TAU*(i+1)/n), (r+.15)*math.sin(TAU*(i+1)/n)), .3, 'fer_noir', n=3)
    for i in (0, 4, 8): 
        a = TAU*(i/12)+math.pi/2
        p0, p1, p2 = W(-22, 4.6*math.cos(a), 4.6*math.sin(a)), W(-32, 9.5*math.cos(a), 9.5*math.sin(a)), W(-28.5, 1.5*math.cos(a), 1.5*math.sin(a))
        face(rustine, [p0, p1, p2]); face(rustine, [p2, p1, p0]); tige(p0, p1, .3, 'fer_noir', n=3); tige(p1, p2, .3, 'fer_noir', n=3)
    # nacelle vitrée
    q = [(-13, -1.9, -9.2), (13, -1.9, -9.2), (16, -1.9, -6.6), (-15, -1.9, -6.6)]
    for s in (1, -1):
        P = [W(u, v*s, w) for u, v, w in q]; face('laiton_mat', P if s > 0 else P[::-1])
        for u in np.arange(-11, 11.5, 3.6):
            g = [W(u, -2.05*s, -8.6), W(u+2.4, -2.05*s, -8.6), W(u+2.4, -2.05*s, -7.2), W(u, -2.05*s, -7.2)]; face('lueur', g if s > 0 else g[::-1], 0, 1.0)
    face('cuivre', [W(u, v, w) for u, v, w in ((-13, -1.9, -9.2), (-13, 1.9, -9.2), (13, 1.9, -9.2), (13, -1.9, -9.2))], .6)
    for s in (1, -1):
        face('cuivre', [W(13, -1.9*s, -9.2), W(13, 1.9*s, -9.2), W(16, 1.9*s, -6.6), W(16, -1.9*s, -6.6)] if s > 0 else [W(-13, 1.9, -9.2), W(-13, -1.9, -9.2), W(-15, -1.9, -6.6), W(-15, 1.9, -6.6)], .5)
    for u in (-11, -2, 7, 13):
        for s in (-1, 1): tige(W(u, s*1.8, -6.8), W(u*1.05, s*3.5, -5.8), .22, 'fer_noir', n=3)
    # peigne à six flèches et brosses
    for k, u in enumerate((-18, -11, -4, 3, 10, 17)):
        s = 1 if k % 2 else -1; bas = W(u, s*6.5, -12)
        zb = peigne(bas[0], bas[1]) if peigne else c[2]-13.5-(k % 3)*.8
        tige(W(u, 0, -7), W(u, s*6.5, -10), .35, 'acier', n=3); tige(W(u, s*6.5, -10), (bas[0], bas[1], zb+1.6), .28, 'acier', n=3)
        a, b = W(u-.4, s*6.5-3.4, 0), W(u+.4, s*6.5+3.4, 0)
        tige((a[0], a[1], zb+1.0), (b[0], b[1], zb+1.0), .9, 'fer_noir', .6)
        tige((a[0], a[1], zb+.1), (b[0], b[1], zb+.1), .55, 'mailles', .5, n=3)
    # auge de cuivre, caisses à neige
    for u in (-7, 5): face('cuivre', [W(u, -2.2, -9.3), W(u+4, -2.2, -9.3), W(u+3.4, -2.2, -11.4), W(u+.6, -2.2, -11.4)], .6)
    tige(W(29, 0, 0), W(34, 0, 0), .5, 'laiton', n=3)
    if helices:
        for s in (-1, 1):
            tige(W(-24, s*2, -3), W(-27, s*8.5, -5.5), .5, 'fer_noir', n=3); tige(W(-27, s*8.5, -5.5), W(-29, s*8.5, -5.5), .6, 'fonte')
            centre = W(-28.5, s*8.5, -5.5)
            sauve = dict(LOTS); LOTS.clear()
            for i in range(4):
                a = TAU*i/4; ux, uy = math.cos(a), math.sin(a)
                face('laiton', [(ux*.6-uy*.3, uy*.6+ux*.3, .2), (ux*4.6-uy*1.0, uy*4.6+ux*1.0, -.3), (ux*4.6+uy*.5, uy*4.6-ux*.5, .3), (ux*.6+uy*.3, uy*.6-ux*.3, 0)])
            revol(0, 0, [(.8, -.8), (.8, .8), (.1, 1.6)], 'fer_noir', 6)
            for (m, su, it), l in LOTS.items():
                o = maillage(nom+'_helice%d_%s' % (s+1, m), l[0], l[1], m); o.matrix_world = base3((centre[0]*100, centre[1]*100, centre[2]*100), (-sa, ca, 0), (-ca, -sa, 0)); o['suie'] = su; rotor(o, .9*s)
            LOTS.clear(); LOTS.update(sauve)
    return W

def surf_dome(x, y):
    cx, cy, z, r, h, tam, *_ = ROT; d = math.hypot(x-cx, y-cy)/r
    return z+tam+.4+h*math.sin(math.acos(min(.999, d))) if d < 1 else z+tam
# 1 : au mât, nez au crochet, à l'ouest du mât
W1 = laveuse('Laveuse_mat', (mx-38, my-2, 238), math.atan2(2, 33.5), rustine='peinture_verte')
tige(W1(34, 0, 0), (mx, my, 238), .45, 'acier', n=3)
# 2 : brosse la rotonde, les patins sur le verre
c2 = (ROT[0]+20, ROT[1]-14, ROT[2]+ROT[5]+ROT[4]+30)
W2 = laveuse('Laveuse_brosse', c2, math.radians(166), peigne=surf_dome, rustine='tole')
# 3 : à la longe au-dessus de la serre, nez au lanternon
c3 = (-106, -150, 238)
W3 = laveuse('Laveuse_longe', c3, math.radians(33), rustine='peinture_rouge')
a = W3(34, 0, 0); tige(a, (SOM[0], SOM[1], 243), .4, 'acier', n=3)

# château d'eau de lavage des Laveuses, à l'ouest : treillis, cuve de cuivre cerclée, mât à manche
cux, cuy = -258, -118
for za, zb, ca, cb in ((68, 90, 15, 13), (90, 112, 13, 11), (112, 130, 11, 9.5)):
    A = [(cux+a*ca, cuy+b*ca, za-1) for a, b in ((-1,-1), (1,-1), (1,1), (-1,1))]; B = [(cux+a*cb, cuy+b*cb, zb) for a, b in ((-1,-1), (1,-1), (1,1), (-1,1))]
    for i in range(4):
        j = (i+1) % 4; tige(A[i], B[i], .9, 'fer_noir'); tige(B[i], B[j], .45, 'fer_noir', n=3); tige(A[i], B[j], .35, 'fer_noir', n=3); tige(A[j], B[i], .35, 'fer_noir', n=3)
revol(cux, cuy, [(5, 126), (15, 133), (15, 154), (16, 155), (3, 165)], 'cuivre', 14)
for z in (135, 142, 149, 154): tore(cux, cuy, z, 15, .9, .8, 'fer_noir', 14)
tige((cux, cuy, 164), (cux, cuy, 180), .5, 'fer_noir', n=3); face('signal_rouge', [(cux-1.2, cuy-.7, 175), (cux+1.2, cuy-.7, 175), (cux+1.2, cuy-.7, 178), (cux-1.2, cuy-.7, 178)], 0)
tige((cux+9, cuy-9, 60), (cux+9, cuy-9, 131), 1.3, 'cuivre', .5, n=5); face('lueur', [(cux-4, cuy-15.2, 138), (cux+4, cuy-15.2, 138), (cux+4, cuy-15.2, 144), (cux-4, cuy-15.2, 144)], 0, .6)

# câbles de garde (la montagne tient ses mâts)
def cable(a, b, fleche=4.0, e=.28):
    a_, b_ = V3(a), V3(b); m = (a_+b_)/2-V3((0, 0, fleche)); tige(a_, m, e, 'encre', n=3); tige(m, b_, e, 'encre', n=3)
cable((mx, my, 216), (tx+11, ty, 160), 7); cable((mx, my, 216), (262, -168, 78), 2); cable((mx, my, 186), (258, -60, 60), 2)
cable((tx-13, ty, 134), (12, -216, 104), 5); cable((tx, ty, 188), (SOM[0], SOM[1], 236), 9)

# ------------------------------------------------ émetteurs : aucun dans la Verrière (R-V04), seulement au socle et aux Arcades
for p, d, deb, t, rythme in (((-236, -296, 58), (.15, 0, 1), 1.0, 5, .12), ((24, -296, 52), (.1, 0, 1), .8, 4, .17), ((232, -296, 55), (.2, 0, 1), .9, 5, .1), ((68, -274, 36), (-.2, -.3, 1), .6, 3.5, .2), ((-118, -247, 74), (-.3, -.3, 1), .5, 3, .15)):
    vapeur((p[0]*100, p[1]*100, p[2]*100), d, deb, t, 3.0, 'vapeur', rythme)
for x, y, h in ((-190, -255, 18), (100, -252, 16), (-20, -240, 30)):
    vapeur((x*100, y*100, h*100), (.3, 0, 1), 1.0, 9.0, 1.5, 'fumee')
for p, t, v in (((BX-34, -276, 101), 9.0, 4.0), ((-20, -284, 36), 14.0, 3.0), ((120, -285, 30), 16.0, 3.0), ((-200, -285, 34), 14.0, 2.5)):
    vapeur((p[0]*100, p[1]*100, p[2]*100), (.15, -.1, 1), 1.0, t, v, 'vapeur', .12)

# ------------------------------------------------ assemblage
for suie, it in sorted({(k[1], k[2]) for k in LOTS}):
    V, F, mi, mats = [], [], [], []
    for (mat, s_, i_), (v, f) in LOTS.items():
        if (s_, i_) != (suie, it): continue
        F += [[i+len(V) for i in q] for q in f]; mi += [len(mats)]*len(f); V += v; mats.append(mat)
    o = maillage('Verriere_%02d_%02d' % (int(suie*100), int(it*100)), V, F, mats[0], lisse=30); o['suie'] = suie; o['intensite'] = it
    for m in mats[1:]: o.data.materials.append(M[m])
    o.data.polygons.foreach_set('material_index', np.array(mi, 'i4'))
for c, d in (((-19000, -14000, 4500), (16000, 20000, 9000)), ((-2500, -17500, 5500), (17000, 17000, 11000)), ((17000, -13000, 4500), (18000, 18000, 9000))): boite_col(c, d)
exporter(dict(titre='Verrière lointaine', resume='La Verrière et ses Arcades : montagne de verre et de laiton au-dessus de la fumée, trois Laveuses amarrées', fiche='docs/ville/strates/verriere.md'), ao_dist=1200, taille=(60000, 60000, 26000))
