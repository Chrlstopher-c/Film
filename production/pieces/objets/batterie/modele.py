"""Batterie nickel-fer d'Ouvré (AUT-NRJ-BATT, K-E10) : 20 éléments de 1,2 V, 24 V, 300 Wh, 12 kg.
Énergie : la charge au râtelier (K-P05). Transformation : chimique, fer et nickel dans la potasse.
Mouvement : la caisse coulisse de 330 mm, le marteau du verrou passe dans la fente de face et la tire sur ses lames.
Chaleur perdue : la charge tiédit les bacs, la buée et l'hydrogène sortent par les vingt évents et les jours de flanc.
Entretien : le postier dévisse les évents pour l'eau de condensat ; une barrette se change à deux écrous carrés."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from export import exporter
demarrer('batterie', 'objet')

L, W = 16.5, 6.75            # demi-longueur, demi-largeur de la caisse
Z0, Z1 = 1.0, 17.6           # fond et bord des tôles
P = 'peinture_verte'

def pave(nom, c, d, mat, x=UX, z=UZ):   # pavé vif à douze triangles, x : direction de sa longueur
    M = base3(c, x, z); h = V3(d)/2
    V = [tuple(M @ V3((h.x*i, h.y*j, h.z*k))) for k in (-1, 1) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    maillage(nom, V, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, lisse=30.)

def tete(p, n, r, mat, a=0.0):           # tête fendue vissée (K-M05), la fente dans la même pièce
    p = V3(p); n = V3(n).normalized(); u = n.orthogonal().normalized(); v = n.cross(u); h = r*.8
    V = [tuple(p+(u*math.cos(k*1.0472)+v*math.sin(k*1.0472))*r*k_+n*z) for k_, z in ((1, -.08), (.8, h)) for k in range(6)]
    F = [(k, (k+1) % 6, (k+1) % 6+6, k+6) for k in range(6)]
    t = (u*math.cos(a)+v*math.sin(a)); w = n.cross(t)
    c = [p+n*h+t*r*.8*i+w*r*.15*j for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    V += [tuple(q) for q in c]
    F += [(6, 7, 8, 9, 10, 11)]
    maillage('Vis', V[:12], F, mat, lisse=35.)
    maillage('Vis', [tuple(q+n*.015) for q in c]+[tuple(q-n*.05) for q in c], [(0, 1, 2, 3), (0, 4, 5, 1), (2, 6, 7, 3)], 'encre', lisse=35.)

def cube(nom, c, d, mat, a=0.0):      # pavé vif sans dessous : 10 triangles, pour la menue visserie
    c = V3(c); x = V3((math.cos(a), math.sin(a), 0))*d[0]/2; y = V3((-math.sin(a), math.cos(a), 0))*d[1]/2; z = V3((0, 0, d[2]/2))
    V = [tuple(c+x*i+y*j+z*k) for k in (-1, 1) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    maillage(nom, V, [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat, lisse=30.)

def tetes(P, n, r, mat):              # rivets Ø 3 : calottes à cinq pans
    n = V3(n).normalized(); u = n.orthogonal().normalized(); v = n.cross(u); V = []; F = []
    for p in P:
        p = V3(p); b = len(V)
        V += [tuple(p+(u*math.cos(k*1.2566)+v*math.sin(k*1.2566))*r) for k in range(5)] + [tuple(p+n*r*.65)]
        F += [(b+k, b+(k+1) % 5, b+5) for k in range(5)]
    maillage('Rivets', V, F, mat, lisse=70.)

def choc(p):                 # chute sur l'angle avant droit : la tôle et la cornière rentrent
    p = V3(p); d = (p - V3((W, -L, Z0))).length
    return p + V3((-1, 1, .5))*.75*math.exp(-(d/2.6)**2)

# ------------------------------------------------------------ patins de bronze (coulisse des rails)
for s in (-1, 1):
    pts = [(s*5.3, -L+.2, .75), (s*5.3, -L+1.2, .45), (s*5.3, -L+2.2, .45), (s*5.3, L-2.2, .45), (s*5.3, L-1.2, .45), (s*5.3, L-.2, .75)]
    balayage('Patin', pts, [(-.8, -.45), (.8, -.45), (.8, .45), (-.8, .45)], 'bronze')
    for y in (-13.5, -4.5, 4.5, 13.5): tete((s*6.15, y, .65), UX*s, .28, 'bronze', 1.3*s)
pave('Fond', (0, 0, Z0+.15), (2*W-.3, 2*L-.3, .5), 'tole')

# ------------------------------------------------------------ flancs de tôle : jours de chauffe, nervures embouties
def face(nom, o, x, n, w, z0, z1, trous, mat=P):
    Mx = base3(V3(o) + V3((0, 0, (z0+z1)/2)), x, n)
    h = z1 - z0
    plaque(nom, [rectangle(w, h, 0)] + trous, .22, Mx, mat, 0)
for s in (-1, 1):
    jours = [rectangle(1.9, 6.0, 0, x=u, y=-1.4) for u in (-6.0, -2.0, 2.0, 6.0)]
    face('Flanc', (s*(W-.11), 0, 0), UY*s, UX*s, 2*L-.5, Z0, Z1, jours)
    for u in (-12.8, -9.6, 9.6, 12.8):          # nervures
        cube('Nervure', (s*(W-.005), u, 9.2), (.35, .75, 13.6), P)
    pave('Linteau', (s*(W+.02), 0, 12.0), (.35, 15.4, .7), P)     # emboutie au-dessus des jours

# face avant (poignée, fente du verrou) et face du fond (lames)
face('Avant', (0, -L+.11, 0), UX, -UY, 2*W-.3, Z0, Z1, [rectangle(2.7, 1.1, .2, y=-2.6)])
face('Arriere', (0, L-.11, 0), -UX, UY, 2*W-.3, Z0, Z1, [])
pave('Noir_fente', (0, -L+.3, 6.7), (3.4, .2, 1.9), 'trou')

# ------------------------------------------------------------ cornières et jonc de rive
for sx in (-1, 1):
    for sy in (-1, 1):
        pts = [choc((sx*W, sy*L, z)) if (sx, sy) == (1, -1) else V3((sx*W, sy*L, z)) for z in ((Z0-.2, 2.0, 3.2, 4.6, 7.0, 12.0, Z1+.1) if (sx, sy) == (1, -1) else (Z0-.2, Z1+.1))]
        sec = [(-.32, -.32), (.32, -.32), (.32, .32), (-.32, .32)]
        balayage('Corniere', [tuple(p) for p in pts], sec, 'fer_noir', haut=UY)
for z in (Z0+.1, Z1):
    ring = [(-W, -L, z), (W, -L, z), (W, L, z), (-W, L, z)]
    for k in range(4):
        a, b = V3(ring[k]), V3(ring[(k+1) % 4])
        pts = [a.lerp(b, t) for t in ((0, .05, .1, .18, .5, .82, .9, .95, 1) if z < 3 and k in (0, 1) else (0, 1))]
        if z < 3: pts = [choc(p) for p in pts]
        tuyau('Rive', [tuple(p) for p in pts], .32, 'fer_noir', lisse=False, n=4, bouts=False)
    for x, y, _ in ring:            # goussets d'angle
        q = V3((x, y, z))
        if z < 3 and x > 0 and y < 0: q = choc(q)
        pave('Coin', q, (.95, .95, .95), 'fer_noir' if (x, y, z) != (-W, -L, Z1) else 'acier')

# rivets Ø 3 mm au pas de 9 (K-M06) sur la face qu'on regarde
def rangee(a, b, n, pas=.9, r=.17, mat='acier'):
    a, b = V3(a), V3(b); k = max(1, int((b-a).length/pas))
    pts = [a.lerp(b, i/k) for i in range(k+1)]
    tetes(pts, n, r, mat)
for x in (-W+.8, W-.8): rangee((x, -L+.005, 2.3), (x, -L+.005, Z1-1.0), -UY)
rangee((-W+1.7, -L+.005, Z1-.8), (W-1.7, -L+.005, Z1-.8), -UY)
for s in (-1, 1):
    rangee((s*(W-.005), -L+.9, 2.2), (s*(W-.005), -L+.9, Z1-1.0), UX*s, 1.8)
    rangee((s*(W-.005), -L+1.8, Z1-.75), (s*(W-.005), L-1.8, Z1-.75), UX*s, 1.8)

# ------------------------------------------------------------ vingt éléments : bacs d'acier nickelé, deux rangs de dix
CX = 3.1; PAS = 3.04
def cy(i): return -13.68 + i*PAS
ZT = 19.3
repeints = {(1, 2): P, (-1, 6): 'tole_rouillee', (1, 7): 'tole'}
for s in (-1, 1):
    for i in range(10):
        mat = repeints.get((s, i), 'acier')
        dz = .3 if (s, i) == (-1, 6) else 0          # le bac ventru dépasse
        pave('Element', (s*CX, cy(i), (1.3+ZT+dz)/2), (6.0, 2.86, ZT+dz-1.3), mat)
    for y in (cy(0)-1.58, cy(9)+1.58):              # cales d'émail en bout de rang
        pave('Cale', (s*CX, y, 17.6), (3.6, .3, 1.5), 'email_blanc')
pave('Cale_milieu', (0, 0, 18.6), (.3, 30.0, 1.5), 'email_blanc')

# évents : acier nickelé, un dépareillé en laiton, bille d'émail visible sur celui qui manque de chapeau
def event(x, y, z, mat, a):
    tour('Event', [(.85, -.1), (.85, .5), (.36, .6), (.36, 1.2)], repere((x, y, z), UZ), mat, 5)
    cube('Ailette', (x, y, z+1.3), (1.35, .34, .45), mat, a)
for s in (-1, 1):
    for i in range(10):
        dz = .3 if (s, i) == (-1, 6) else 0
        event(s*CX, cy(i), ZT+dz, 'laiton' if (s, i) == (1, 3) else 'acier', .5*math.sin(i*2.7+s))

# barrettes en série sous écrous carrés ; la polarité alterne d'un bac à l'autre
def ecrou(x, y, z, mat='acier'):
    a = .4*math.sin(7*x+3*y)
    cube('Ecrou', (x, y, z), (.85, .85, .55), mat, a)
for s in (-1, 1):
    for i in range(10):
        dz = .3 if (s, i) == (-1, 6) else 0
        for dx in (-1.85, 1.85): ecrou(s*CX+dx, cy(i), ZT+.24+dz)
    for i in range(9):
        x = s*CX + s*(1.85 if i % 2 == 0 else -1.85)
        mat = 'cuivre' if (s, i) == (-1, 4) else 'acier'     # pont de fortune en cuivre
        cube('Barrette', (x, cy(i)+PAS/2, ZT+.15), (1.15, PAS+1.0, .3), mat)
pave('Traverse', (0, cy(0), ZT+.15), (2*CX-1.85*2+1.0, 1.15, .3), 'acier')   # passage d'un rang à l'autre
# (les deux pôles de la série sortent au fond, côté lames)

# sels blancs qui grimpent autour des bornes
def sel(x, y, z, r, k):
    tour('Sel', [(r, -.1), (r*.75, .18), (r*.3, .3), (0, .32)], repere((x, y, z), UZ), 'porcelaine' if k % 2 else 'cendre', 6,
         mod=lambda a, j: .22*r*np.sin(a*3+k)*(j < 2) + .15*r*np.sin(a*5+2*k)*(j < 2))
for k, (s, i, dx) in enumerate(((1, 3, -1.85), (1, 3, 1.85), (-1, 9, -1.85), (-1, 2, -1.85), (1, 8, 1.85), (1, 9, 1.85))):
    sel(s*CX+dx, cy(i), ZT+(.3 if i < 9 else 0), 1.0 if i in (3, 9) else .7, k)
sel(CX+.7, cy(3)+.4, ZT, .8, 4)

# deux étriers qui retiennent les bacs quand la caisse bute
for y in (-7.6, 7.6):
    pts = [(-W-.25, y, 15.6), (-W-.25, y, 21.3), (-W+.35, y, 21.9), (W-.35, y, 21.9), (W+.25, y, 21.3), (W+.25, y, 15.6)]
    balayage('Etrier', pts, [(-.55, -.14), (.55, -.14), (.55, .14), (-.55, .14)], 'fer_noir', haut=UY)
    for s in (-1, 1):
        tete((s*(W+.42), y, 16.4), UX*s, .38, 'laiton' if (s, y > 0) == (1, True) else 'acier', 1.3*s)
    for x in (-CX, CX): cube('Tampon', (x, y, 21.55), (1.6, 1.0, .5), 'email_blanc')

# ------------------------------------------------------------ pôles + et -, bandes de cuivre jusqu'aux lames
for s, larg, signe in ((-1, 1.4, '+'), (1, 1.0, '−')):
    x = s*(CX+1.85)
    y9 = cy(9)
    tour('Borne', [(.75, 0), (.75, .6), (.45, .7), (.45, 1.7), (.3, 1.9), (0, 1.95)], repere((x, y9, ZT+.75), UZ), 'bronze', 10)
    ecrou(x, y9, ZT+1.75, 'laiton')
    bande = [(x, y9, ZT+1.1), (x, L-.3, ZT+1.1), (x, L+.42, ZT+.4), (x*.62, L+.42, 14.5), (s*2.6, L+.42, 12.0), (s*2.6, L+.42, 8.6)]
    balayage('Bande', bande, [(-.42, -.12), (.42, -.12), (.42, .12), (-.42, .12)], 'cuivre', haut=UX)
    # isolant de porcelaine et lame de laiton : 14 mm pour le plus, 10 pour le moins (détrompeur)
    boite('Isolant', (s*2.6, L+.45, 7.2), (3.0, .9, 3.6), 'porcelaine', .3)
    for dz in (-1.2, 1.2): tete((s*2.6, L+.92, 7.2+dz), UY, .3, 'acier', .7*(s*2.6, L+.92, 7.2+dz)[0])
    lame = [(-.75, -larg/2), (.55, -larg/2), (.95, -larg/4), (.95, larg/4), (.55, larg/2), (-.75, larg/2)]
    plaque('Lame', [lame], .28, base3((s*2.6, L+1.6, 7.2), UY, UX), 'laiton', .06)
    # deux traces dorées des mâchoires, piqûres d'arc au bout
    for f in (-1, 1):
        pave('Trace', (s*2.6+f*.15, L+1.55, 7.2), (.04, 1.0, larg*.5), 'bronze')
    pave('Arc', (s*2.6+s*.16, L+2.3, 7.45), (.05, .35, .3), 'encre')
    pave('Pole', (s*4.9, L+.08, 10.3), (1.9, .2, 1.9), 'laiton_mat')
    pave('Signe', (s*4.9, L+.2, 10.3), (1.3, .08, .28), 'encre')
    if s < 0: pave('Signe', (s*4.9, L+.21, 10.3), (.28, .08, 1.3), 'encre')
rangee((-W+.8, L-.005, 2.3), (-W+.8, L-.005, 16.4), UY, 1.8); rangee((W-.8, L-.005, 2.3), (W-.8, L-.005, 16.4), UY, 1.8)

# ------------------------------------------------------------ poignée en U, poli à l'endroit de la main
ZH = 14.6
u = [(-4.1, -L, ZH), (-4.1, -L-3.6, ZH), (-3.9, -L-4.8, ZH), (-2.9, -L-5.3, ZH), (2.9, -L-5.3, ZH), (3.9, -L-4.8, ZH), (4.1, -L-3.6, ZH), (4.1, -L, ZH)]
tuyau('Poignee', u, .72, 'fer_noir', lisse=False, n=9)
tour('Poli', [(.72, -2.7), (.8, -2.5), (.8, 2.5), (.72, 2.7)], repere((.25, -L-5.3, ZH), UX), 'acier_poli', 10)
for s in (-1, 1):
    boite('Patte', (s*4.1, -L-.15, ZH), (2.0, .45, 2.6), 'laiton_mat' if s < 0 else 'acier', .2)   # une patte refaite
    for dz in (-.85, .85): tete((s*4.1+s*.45, -L-.4, ZH+dz), -UY, .3, 'bronze' if s < 0 else 'fer_noir', .7*(s*4.1+s*.45, -L-.4, ZH+dz)[0])
    tour('Embase', [(1.0, -.2), (.95, .3), (.65, .6)], repere((s*4.1, -L-.35, ZH), -UY), 'fer_noir', 9)

def trait(a, b, mat, ep=.1, y=-L-.01):     # trait sur la face avant (x, z)
    a = V3((a[0], y, a[1])); b = V3((b[0], y, b[1])); d = b-a
    pave('Trait', (a+b)/2, (d.length, .08, ep), mat, d.normalized(), UZ if abs(d.normalized().z) < .99 else UY)
# sous la poignée, la croix rayée à la pointe
trait((-2.95, 12.3), (-1.85, 13.3), 'acier_poli', .12); trait((-2.9, 13.35), (-1.95, 12.25), 'acier_poli', .12)

# ------------------------------------------------------------ fente du verrou : renfort de bronze, arc rayé par le marteau
ZF = 6.7
plaque('Renfort', [rectangle(5.0, 3.2, .7), rectangle(2.6, 1.0, .2)], .3, base3((0, -L-.08, ZF), UX, -UY), 'bronze', .08)
for x in (-1.9, 1.9):
    for z in (-1.05, 1.05): tete((x, -L-.23, ZF+z), -UY, .28, 'acier', .7*(x, -L-.23, ZF+z)[0])
for k in range(2):
    R = 2.9 + .28*k
    for i in range(5):
        a0 = -.15 + i*.3 + .05*k; a1 = a0 + .27
        trait((R*math.cos(a0), ZF+R*math.sin(a0)), (R*math.cos(a1), ZF+R*math.sin(a1)), 'acier' if k else 'acier_poli', .07)

# ------------------------------------------------------------ plaque émaillée de série (R-S02)
boite('Email', (0, -L-.12, 10.4), (9.4, .25, 2.7), 'email_blanc', .1)
texte('2961', base3((0, -L-.26, 10.7), UX, -UY), 1.7)
texte('FONDERIE', base3((0, -L-.26, 9.5), UX, -UY), .8)
for x in (-4.3, 4.3): tete((x, -L-.25, 11.3), -UY, .24, 'laiton', .7*(x, -L-.25, 11.3)[0])
pave('Eclat', (4.35, -L-.26, 9.35), (.6, .05, .5), 'encre')   # émail sauté jusqu'au fer

# marques de craie du râtelier : quatre traits barrés, puis le rang
for i in range(4): trait((-4.6+i*.55, 2.5), (-4.45+i*.55, 4.3), 'porcelaine', .14)
trait((-5.0, 2.9), (-2.6, 3.9), 'porcelaine', .14)
for i in range(3): trait((3.0+i*.6, 2.3), (3.1+i*.6, 4.0), 'porcelaine', .16)

# flanc gauche : ancien numéro qui transparaît sous la peinture refaite
pave('Repeint', (-W-.05, 10.05, 4.2), (.12, 3.9, 2.4), 'peinture_noire')
texte('1187', base3((-W-.13, 10.05, 3.5), -UY, -UX), 1.4, 'peinture_creme', .02)
# flanc droit : tôle rapportée de travers sur un crevé, rivetée
Mp = base3((W+.14, -10.2, 4.6), V3((0, 1, .09)).normalized(), UX)
plaque('Piece', [rectangle(5.2, 3.8, .5)], .18, Mp, 'tole', .05)
for x in (-2.1, -.7, .7, 2.1):
    for y in (-1.45, 1.45):
        tetes([Mp @ V3((x, y, .08))], UX, .22, 'bronze')

# ------------------------------------------------------------ jeu
ancre('main', (0, -L-5.3, ZH), (0, -1, 0), cote='droite')
ancre('interaction', (0, -L-6, 12), (0, -1, 0), action='echanger_batterie')
ancre('prise_courant', (0, L+2.3, 7.2), (0, 1, 0))
vapeur((0, 0, 21.2), (0, 0, 1), .08, .03, .15, rythme=.7)
exporter(dict(titre="Batterie nickel-fer", resume="Caisse de vingt éléments, 24 V, à poignée en U, lames de fond et numéro de la Fonderie.",
              fiche='docs/automate/energie-embarquee/batterie-nickel-fer.md'), taille=(14, 0, 23))
