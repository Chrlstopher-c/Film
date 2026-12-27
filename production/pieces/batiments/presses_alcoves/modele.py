"""Impasse du Tirant (Presses) : 24 x 16 x 19 m. Cour en U ouverte vers -Y, murs de brique percés de niches de 80 x 210 x 70 sur cinq niveaux.
Masses : aile ouest haute à pignon, aile est en retrait (terrasse à 8,1 m puis étage reculé), tour du réveil au fond (horloge, cloche, pavillons),
tour d'escalier à palan, deux corps bas (condenseurs, chaufferie).
Niche 14 : mur droit de la cour, rez-de-chaussée, celle du 0417 (VIL-INT-ALC).
Vapeur : arrivée à l'ouest -> détendeur et condenseurs de l'aile basse -> montante -> un capillaire par coursive -> dosseret de chaque niche -> purge en pied -> échappement de l'annexe est.
Réveil : machine à volant derrière la baie du fond -> arbre montant -> un arbre à cames par coursive -> un marteau par niche qui frappe la tôle de quart.
La roue du réveil, sur la façade de l'annexe est (cylindre vertical, coulisse, volant de 3,3 m, renvoi) : la machine que la rue voit.
Eau : toits -> gouttières -> descentes. Effort : voûtes et trumeaux de brique -> sol ; coursives sur goussets ; tirants à ridoir entre les deux ailes."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
from archi import _ga
demarrer('presses_alcoves', 'batiment')
rg = np.random.default_rng(417)
HN = 270.; NIV = [HN*k for k in range(5)]; NW, NH, NP = 80., 210., 70.; H = 1380.

# =============================== la niche et ce qu'on y voit
def texto(Mx, t, x, z, y, h, mat='encre'):
    o = texte(t, Mx@_ga(x, z, y), h, mat, ep=.3); o.data.resolution_u = 1; return o
SEG = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcfgd'}
def chiffres(L, t, x, z, y, w=6.4, h=11.6, mat='encre'):
    """numéro peint au pochoir : barres posées sur la plaque, face à la rue"""
    e = 1.5; a, b = w/2, h/2
    S = dict(a=(-a, a, b-e, b), b=(a-e, a, .5, b), c=(a-e, a, -b, -.5), d=(-a, a, -b, -b+e), e=(-a, -a+e, -b, -.5), f=(-a, -a+e, .5, b), g=(-a, a, -e/2, e/2))
    for i, ch in enumerate(t):
        u = x+(i-(len(t)-1)/2)*(w+2.2)
        for k in SEG[ch]: x0, x1, z0, z1 = S[k]; L.add(mat, [(u+x0, y-.2, z+z0), (u+x1, y-.2, z+z0), (u+x1, y+.45, z+z1), (u+x0, y+.45, z+z1)], [(0, 1, 2, 3)])
def dormeur(L, x, z, g, loin, av=0.):
    """le corps, avancé de av vers la rue pour prendre la lumière et se détacher de la veilleuse"""
    n0 = {m: len(k[0]) for m, k in L.d.items()}; dormeur_(L, x, z, g, loin)
    for m, k in L.d.items():
        for i in range(n0.get(m, 0), len(k[0])): k[0][i] = k[0][i]+np.array((0, av, 0))
def dormeur_(L, x, z, g, loin):
    """Ouvré debout, endormi face à la rue : jambes, bassin, tronc, cuve dorsale contre le dosseret, tête, cheminée, un œil ambre et l'autre rouge sombre"""
    mt = str(g.choice(['tole', 'laiton_mat', 'peinture_verte', 'fonte', 'tole_rouillee', 'fer_noir', 'fonte', 'zinc'])); w = float(g.uniform(20, 27)); h = float(g.uniform(-12, 8)); dx = float(g.uniform(-4, 4)); c = x+dx; n = 4 if loin else 7
    for s in (-1, 1):
        if loin: L.cyl((c+s*w*.55, 34, z+78+h), (c+s*w*.6, 30, z+2), 5.4, mt, 4, False); continue
        L.cyl((c+s*w*.55, 34, z+78+h), (c+s*w*.62, 26, z+42+h*.6), 6.2, mt, n, False); L.cyl((c+s*w*.62, 26, z+42+h*.6), (c+s*w*.6, 32, z+6), 4.2, 'acier', n, False)
        L.boite(c+s*w*.6-7, c+s*w*.6+7, 16, 40, z, z+7, 'fer_noir', '-z+y')
    L.boite(c-w*.72, c+w*.72, 22, 46, z+74+h, z+92+h, 'fer_noir'); L.cyl((c, 34, z+90+h), (c, 34, z+104+h), 7, 'mailles', n, False)
    forme = int(g.integers(3))
    if forme == 0: L.rev([(w*.6, 0), (w*.98, 8), (w, 48), (w*.8, 60), (6, 64)], (c, 34, z+102+h), UZ, mt, 5 if loin else 8)
    elif forme == 1: L.boite(c-w*.9, c+w*.9, 20, 48, z+102+h, z+164+h, mt); L.boite(c-w*.7, c+w*.7, 17.5, 20, z+112+h, z+154+h, 'laiton_mat', '+y')
    else: L.prisme([(c-w*.55, z+102+h), (c+w*.55, z+102+h), (c+w*1.1, z+164+h), (c-w*1.1, z+164+h)][::1], 28, mt, Matrix.Translation((0, 48, 0))@Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))), True)
    L.cyl((c, 56, z+96+h), (c, 56, z+160+h), 10, 'cuivre', n)          # la cuve contre la grille
    for s in (-1, 1):
        if loin: L.cyl((c+s*(w+3), 34, z+158+h), (c+s*(w+7), 26, z+92+h), 4, mt, 4, False); continue
        L.cyl((c+s*(w+4), 34, z+156+h), (c+s*(w+9), 30, z+120+h), 4.2, 'acier', 6, False); L.cyl((c+s*(w+9), 30, z+120+h), (c+s*(w+6), 20, z+88+h), 3.4, mt, 6, False); L.boite(c+s*(w+4)-4.5, c+s*(w+4)+4.5, 29, 39, z+151+h, z+161+h, 'bronze', '+y') if not loin else None
    zt = z+164+h; inc = float(g.uniform(9, 17)); tete = int(g.integers(3))
    if tete == 0: L.boite(c-11, c+11, 22-inc, 44-inc, zt, zt+19, mt); L.boite(c-13, c+13, 20-inc, 26-inc, zt+15, zt+19, 'fer_noir')
    elif tete == 1: L.rev([(9, 0), (12.5, 4), (12.5, 13), (9, 20), (2, 23)], (c, 33-inc, zt), UZ, mt, n)
    else: L.cyl((c, 46, zt+10), (c, 20-inc, zt+8), 11, mt, n)
    L.cyl((c+7, 40-inc, zt+17), (c+7, 42-inc, min(zt+34, z+NH-6)), 2.6, 'fer_noir', 6)
    yf = 19.4-inc
    ne = 4 if loin else 6; lu = ('lueur', float(g.uniform(.5, 1.1)))
    L.rev([(4.4, -2), (4.4, 1.8)], (c-5, yf+2, zt+10), -UY, 'laiton', ne); L.rev([(3.1, 1.3), (.1, 2.4)], (c-5, yf+2, zt+10), -UY, lu, ne, False)
    L.rev([(3.4, -2), (3.4, 1.7)], (c+5.5, yf+2, zt+10), -UY, 'fer_noir', ne); L.rev([(2.3, 1.2), (.1, 2.2)], (c+5.5, yf+2, zt+10), -UY, ('braise', .25), ne, False)

def dosseret(L, x, z, loin):
    L.boite(x-25, x+25, 63, 70.5, z+84, z+154, 'fonte', '+y')
    for u in ((-12, 12) if loin else np.linspace(-20, 20, 4)): L.boite(x+u-.9, x+u+.9, 59.5, 63.5, z+86, z+152, 'fer_noir', '+y-z+z')
    if loin: return
    for v in (86, 152): L.boite(x-24, x+24, 59.5, 63.5, z+v-1.5, z+v+1.5, 'fer_noir', '+y')
    L.boite(x-3, x+3, 59, 63.6, z+94, z+138, 'acier_poli', '+y')                    # la bande polie par les cuves
    L.cyl((x+25, 66, z+90), (x+36, 66, z+90), 1.2, 'cuivre', 4, False); L.cyl((x+36, 66, z+90), (x+36, 70, z+40), 1.2, 'cuivre', 4, False)

def volet(L, x, z, bas, g, loin=False):
    L.cyl((x-43, -3, z+207), (x+43, -3, z+207), 6, 'fer_noir', 5 if loin else 7); L.boite(x-41, x+41, -4, -1, z+bas, z+206, 'toile', '')
    for v in (() if loin else np.arange(z+bas+22, z+195, 40)): L.boite(x-41, x+41, -5.2, -3.8, v, v+1.6, 'bitume', '+y')
    L.cyl((x-43, -3, z+bas), (x+43, -3, z+bas), 1.8, 'acier', 4 if loin else 6, False); px = x+float(g.uniform(-24, 14))
    L.boite(px, px+17, -5, -3.6, z+bas+40, z+bas+62, 'tole_rouillee', '+y'); L.rivets([(px+a, -5, z+bas+b) for a in (2, 15) for b in (42, 60)], (0,-1,0), 1.2, 'fer_noir', True) if not loin else None
    if loin: return
    L.cyl((x+37, -5, z+bas), (x+37, -6, z+max(bas-34, 26)), .45, 'acier', 4, False); L.rev([(1.2, 0), (4, 2), (4, 10), (1.2, 12)], (x+37, -6, z+max(bas-46, 14)), UZ, 'laiton', 7)

def cartes(L, x, z, x0, x1, bas, g, loin=False):
    """rideau de chaînes de cartes perforées, repoussé ou pendant"""
    L.boite(x+x0-5, x+x1+5, -8.4, 1, z+203, z+207, 'fer_noir', '+y')
    for u in np.arange(x0, x1, 18 if loin else 12):
        v = z+196; b = z+bas+float(g.uniform(-6, 16))
        if loin:
            L.boite(x+u-6, x+u+6, -8, -6.6, b, z+205, 'fer_blanc', '+y'); continue
        L.boite(x+u-.3, x+u+.3, -7.2, -6.8, b, z+205, 'fer_noir', '+y-z+z')
        while v > b+16: L.boite(x+u-3.8, x+u+3.8, -7.6-float(g.uniform(0, 1.2)), -6.6, v-17, v-1, 'fer_blanc'); v -= 26

def plombee(L, Mx, x, z, num, g, loin=False):
    L.boite(x-38, x+38, 4, 9, z, z+196, str(g.choice(['tole_rouillee', 'tole', 'fonte'])), '+y')
    for a, b in ((z+16, z+182), (z+182, z+16)): L.barreau((x-42, 1, a), (x+42, 1, b), 9, 3, 'fer_noir', UY)
    for s in (-1, 1):
        L.boulon((x+s*37, 0, z+100), (0,-1,0), 2.2, 'fer_noir')
    L.rev([(1, 0), (8, 0), (7, 3.4), (2, 4)], (x, -.5, z+99), -UY, 'fer_blanc', 9); L.boite(x-17, x+17, -1.6, 1, z+62, z+82, 'peinture_rouge', '+y')
    if not loin: chiffres(L, str(num), x, z+72, -1.7, 6, 11, 'email_blanc')

def niche(L, Mx, x, z, genre, num, g, loin):
    """garniture d'une niche : banc d'appui, égouttoir, numéro, compteur, piquage, puis son contenu"""
    if not loin:
        for s in (-1, 1): L.boite(x+s*30-1.5, x+s*30+1.5, -19, 3, z+70, z+76, 'fer_noir')
        L.boite(x-39, x+39, -5, -3, z-1, z+5, 'fer_blanc', '+y-z'); L.boite(x-39, x+39, -3, 20, z-.5, z+2.5, 'fer_blanc', '-z')
    L.cyl((x-40.6, -18 if not loin else 1, z+78), (x+40.6, -18 if not loin else 1, z+78), 2.4, 'mailles' if genre != 'vide' else 'acier', 4 if loin else 6, False)
    L.boite(x-13, x+13, -7, 1, z+216, z+233, 'email_blanc', '+y'); chiffres(L, str(num), x, z+224.5, -7.1)
    # compteur sur le trumeau et descente du capillaire
    q = x+50; L.boite(q-1.1, q+1.1, -7, -4.8, z+194, z+262, 'cuivre', '-z+z+y'); L.boite(q-6.5, q+6.5, -8, 1, z+176, z+196, 'fonte', '+y')
    if loin: L.boite(q-3.6, q+3.6, -9.4, -7.8, z+183, z+191, 'email_blanc', '+y')
    else: L.rev([(5, -1), (5, 1.6), (4, 2.4)], (q, -9, z+187), -UY, 'laiton', 7, False); L.rev([(4.2, 2.3), (.1, 2.3)], (q, -9, z+187), -UY, 'email_blanc', 7, False)
    if genre in ('dort', 'mi'):
        None if loin else dosseret(L, x, z, loin)
        dormeur(L, x, z, g, loin, -11.)
        if genre == 'mi': volet(L, x, z, float(g.uniform(96, 128)), g, loin)
        elif g.random() < .5: volet(L, x, z, 192, g, loin)
        if g.random() < .25: cartes(L, x, z, -38, -20, 70, g, loin)
    elif genre == 'clos':
        volet(L, x, z, float(g.uniform(14, 30)), g, loin); cartes(L, x, z, -38 if g.random() < .6 else -6, 40 if not loin else 10, float(g.uniform(40, 110)), g, loin)
        L.boite(x-30, x+30, 30, 31, z-.5, z+26, ('lueur', float(g.uniform(.25, .8))), '+y'); L.boite(x-36, x+36, 6, 12, z-.6, z+3, 'trou')
    elif genre == 'vide':
        dosseret(L, x, z, loin)
        for s in (() if loin else (-1, 1)): L.boite(x+s*40-4*(s > 0), x+s*40+4*(s < 0), 40, 46, z+136, z+152, 'fer_noir'); L.tube([(x+s*36, 43, z+146), (x+s*26, 43, z+142), (x+s*24, 43, z+150)], 1.3, 'cuivre', 4)
        u = g.random()
        if loin: pass
        elif u < .3: L.boite(x-33, x-3, 44, 58, z+3, z+9, 'toile'); L.rev([(8, 0), (9, 15), (8.6, 16)], (x+22, 34, z+2), UZ, 'fer_blanc', 6, False)
        elif u < .55: L.cyl((x-22, 50, z+188), (x-22, 50, z+150), 9, 'zinc', 9); L.cyl((x-22, 50, z+210), (x-22, 50, z+188), .5, 'fer_noir', 4, False)
        elif u < .75: volet(L, x, z, 188, g, loin)
    else: plombee(L, Mx, x, z, num, g, loin)

gv = np.random.default_rng(1417)
def fond_niche(L, x, z, genre):
    """occupée : la veilleuse de quart éclaire le fond et le corps s'y découpe ; vide ou plombée : noir"""
    m = ('lueur', float(gv.uniform(.22, .5))) if genre in ('dort', 'mi') else ('brique', .9)
    L.add(m, [(x-40, NP-.5, z), (x+40, NP-.5, z), (x+40, NP-.5, z+NH), (x-40, NP-.5, z+NH)], [(0, 1, 2, 3)])
def mur_niches(Mx, l, cols, niveaux, nums, genres_fixes={}, z0=0., h=H, chants='h', nom='M', mat='brique_vernissee', suie=.75):
    """cols : abscisses des niches ; niveaux : indices des rangs ; nums : numéro de la première niche de chaque rang"""
    B = []; cases = []
    for k in niveaux:
        for i, x in enumerate(cols):
            B.append(baie(x, NIV[k]+(.2 if k == 0 else 0), NW, NH, 'arc', fleche=14, passe=(genres_fixes.get((k, i)) == 'alc'), prof=NP)); cases.append((k, i, x, nums[k]+i))
    mur(Mx, l, h, B, mat, NP, z=z0, arcs='refractaire', appui=None, linteau=None, relief=6, detail=0, chants=chants, pas=600, suie=suie)
    for k in niveaux:
        L = Lot(f'Niches_{nom}{k}', Mx)
        for kk, i, x, num in cases:
            if kk != k: continue
            gf = genres_fixes.get((k, i))
            if gf == 'alc': continue
            z = NIV[k]                       # chaque niche à son rang
            u = rg.random(); genre = gf or ('dort' if u < .34 else 'mi' if u < .48 else 'clos' if u < .66 else 'vide' if u < .89 else 'plombee')
            fond_niche(L, x, z, genre)
            niche(L, Mx, x, z, genre, num, rg, k >= 1)
        L.fin()

# =============================== coursives, arbres à cames, capillaires
def rambarde(Mx, P, pas=310.):
    """garde-corps sobre : montants plats, lisse basse de fer, main courante de laiton"""
    L = Lot('Garde_corps', Mx)
    for a, b in zip(P, P[1:]):
        a, b = V3(a), V3(b); d = b-a; n = max(1, round(d.length/pas))
        for k in range(n+1): q = a.lerp(b, k/n); L.boite(q.x-1.6, q.x+1.6, q.y-1.6, q.y+1.6, q.z-1.5, q.z+107, 'fer_noir', '-z')
        L.cyl(a+UZ*108, b+UZ*108, 2.3, 'laiton_mat', 5, False); L.cyl(a+UZ*56, b+UZ*56, 1.3, 'fer_noir', 4, False); L.barreau(a+UZ*6, b+UZ*6, .6, 9, 'fer_noir', bouts=False)
        L.col(0, d.length, -3, 3, 0, 110, base3(a, d, UZ))
    L.fin()
def coursive_n(Mx, x0, x1, z, piles, bouts='', sail=112., seed=0):
    """tablier de tôle sur goussets ajourés de fonte, au droit des trumeaux, main courante de laiton"""
    plancher(x0, x1, -sail, 0, z, Mx=Mx, solives=False, pas=(300, 100), graine=seed)
    L = Lot('Rive', Mx); L.boite(x0, x1, -sail-1.5, -sail+1, z-13, z+1.5, 'fer_noir'); L.rivets([(u, -sail-1.5, z-6) for u in np.arange(x0+9, x1-5, 260)], (0,-1,0), 1.8, 'bronze', True)
    for u in piles:
        u = min(max(u, x0+5), x1-5); L.bande([(0, z-52), (10, z-52), (16, z-40), (sail-8, z-15), (sail-4, z-13), (0, z-13)], u-2.5, u+2.5, 'fonte'); L.boite(u-6, u+6, -3, 1, z-60, z-12, 'fer_noir', '+y')
    L.fin()
    P = [(x0+3, -3, z)]*('g' in bouts)+[(x0+3, -sail+4, z), (x1-3, -sail+4, z)]+[(x1-3, -3, z)]*('d' in bouts)
    rambarde(Mx, P)

def reveil(Mx, x0, x1, z, cols, sens=1, seed=0):
    """arbre à cames du réveil au-dessus d'un rang de niches : paliers aux trumeaux, une came et un marteau par niche"""
    zc = z+243; A = Lot('Arbre_cames', Mx); A.cyl((x0, -15, zc), (x1, -15, zc), 2.2, 'acier', 5)
    for i, x in enumerate(cols):
        a = i*1.3+seed; A.prisme([(math.cos(t)*4.4+(6.5*max(0, math.cos(t-a))**3)*math.cos(t), math.sin(t)*4.4+(6.5*max(0, math.cos(t-a))**3)*math.sin(t)) for t in np.linspace(0, 2*math.pi, 6, endpoint=False)], 4, 'laiton', base3((x-2+22, -15, zc), UY, UX), True)
    anime(A.fin(), Mx, (0, -15, zc), (1,0,0), 'tourne', .11*sens, nom='cames')
    S = Lot('Marteaux', Mx)
    for i, x in enumerate(cols):
        S.boite(x+40, x+45, -17.5, 1, zc-4.5, zc+4.5, 'fonte', '+y'); S.barreau((x+21, -21, z+255), (x-2, -12, z+236), 2.6, 1.6, 'acier', UY, False); S.boite(x-7, x+2, -14, -6, z+232, z+239, 'fonte')
    S.cyl((x0, -5, z+260), (x1, -5, z+260), 3.2, 'cuivre', 5)
    for x in np.arange(x0+60, x1-20, 230): S.boite(x-2.5, x+2.5, -9, 1, z+255, z+265, 'fer_noir', '+y')
    S.fin()

# =============================== les deux murs de la cour
YF, YU = 120., 400.          # façade des ailes ; étage en retrait de l'aile est
ZR = NIV[3]; HR = NIV[4]      # terrasse du retrait ; faîte de l'aile est, un rang plus bas
yc = 720.; LC = 1060.        # murs de la cour : y de 190 à 1250
cols_y = [265+145*i for i in range(7)]
DR = pan((260, yc, 0), (-1, 0, 0)); GA = pan((-260, yc, 0), (1, 0, 0))
xd = [yc-y for y in cols_y]; xg = [y-yc for y in cols_y]
IA = 3                                               # travée de la niche 14, celle du 0417
fixes_d = {(0, IA): 'alc', (0, 0): 'dort', (0, 1): 'mi', (0, 2): 'vide', (0, 4): 'clos', (0, 5): 'plombee', (1, 2): 'dort', (1, 3): 'dort'}
fixes_g = {(0, 0): 'plombee', (0, 1): 'dort', (0, 2): 'dort', (0, 3): 'mi', (0, 4): 'vide', (0, 5): 'dort', (1, 0): 'dort', (1, 1): 'dort', (1, 3): 'clos', (2, 2): 'plombee', (2, 0): 'dort'}
mur_niches(GA, LC, xg, range(5), {k: 20+8*k for k in range(5)}, fixes_g, chants='', nom='O')
mur_niches(DR, LC, xd, range(3), {0: 11, 1: 60, 2: 68}, fixes_d, h=ZR, chants='', nom='E')
DRh = dec(DR, x=-140)                                # étage reculé : y de 470 à 1250
xdh = [xd[i]+140 for i in range(2, 7)]
mur_niches(DRh, 780, xdh, (3,), {3: 76}, {(3, 1): 'dort', (3, 3): 'dort'}, z0=ZR-2, h=HR-ZR+2, chants='hd', nom='Eh')
for Mx, cols, s, ks in ((DR, xd, 1, range(3)), (GA, xg, -1, range(5))):
    piles = sorted([c+72.5 for c in cols]+[min(cols)-72.5])
    for k in ks:
        if k: coursive_n(Mx, -LC/2-70, LC/2, NIV[k], piles, seed=k*7+(s > 0))
        reveil(Mx, -LC/2+8, LC/2-8, NIV[k], cols, s if k % 2 else -s, k*.7)
coursive_n(DR, -530, 326, ZR, [xd[i]+72.5 for i in range(2, 7)]+[xd[6]-72.5], seed=33)
reveil(DRh, -382, 318, ZR, xdh, -1, 3)

# =============================== le mur du fond : la machine du réveil, les niches au-dessus, la grande horloge
FD = pan((0, 1250, 0), (0, -1, 0)); cols_f = [-183, -61, 61, 183]
B = []
for k in range(1, 4):
    for x in cols_f: B.append(baie(x, NIV[k], NW, NH, 'arc', fleche=14, prof=NP))
bm = baie(0, 14, 340, 236, 'arc', fleche=56, verre='verre', prof=NP); B.append(bm)
bh = baie(0, NIV[4]+40, 150, 150, 'rond', prof=NP); B.append(bh)
mur(FD, 520, H, B, 'brique_vernissee', NP, suie=.75, z=0, arcs='refractaire', appui=None, linteau=None, relief=5, detail=0, chants='h', pas=600)
n = 96
for k in range(1, 4):
    L = Lot(f'Niches_fond{k}', FD)
    for i, x in enumerate(cols_f):
        u = rg.random(); gr = 'dort' if (k, i) in ((1, 1), (2, 2), (3, 0), (1, 2)) else 'mi' if u < .3 else 'clos' if u < .55 else 'vide' if u < .8 else 'plombee'
        fond_niche(L, x, NIV[k], gr); niche(L, FD, x, NIV[k], gr, n, rg, k >= 1); n += 1
    L.fin()
    coursive_n(FD, -260, 260, NIV[k], [-244, -122, 0, 122, 244], seed=60+k)
    reveil(FD, -158, 158, NIV[k], cols_f[1:3], 1 if k % 2 else -1, k)
coursive_n(FD, -260, 260, NIV[4], [-244, -122, 0, 122, 244], seed=64)
# l'œil du réveil au cinquième rang : une grande roue visible derrière un hublot
oeil_de_boeuf(FD, bh, graine=5, allumee=1.)
train_mural(FD, 160, NIV[4]+112, dents=(30, 14, 24), angles=(120., 40.), tours=.18, m=2., grille=True, detail=0)
fenetre(FD, bm, (6, 4), fond=False, usure=.02, forts=3, graine=3)
loge(FD, 0, 0, 350, 262, prof=175, y=NP, puissance=110)
Q = Lot('Socle_machine', FD); Q.boite(-172, 172, 2, NP+4, -1, 15, 'pierre', '-z'); Q.fin()
machine_a_volant(FD, 48, 6, r=82, y=NP+62, tours=.5, cote=-1, detail=0, vapeur_=False)
# arbre montant : du volant de la loge aux cames et jusqu'à la tour du réveil
A = Lot('Arbre_montant', FD); A.cyl((248, -26, 190), (248, -26, 1420), 3.8, 'acier', 8)
for k in range(5): A.boite(238, 264, -36, -16, NIV[k]+236, NIV[k]+252, 'laiton_mat'); A.boite(246, 254, -20, 1, NIV[k]+222, NIV[k]+232, 'fonte', '+y'); A.rev([(6.4, -6), (6.4, 6)], (248, -26, NIV[k]+228), UZ, 'bronze', 9)
A.boite(150, 250, -34, -18, 188, 198, 'fonte'); A.boite(150, 162, -20, 2, 180, 200, 'fonte'); A.boite(238, 260, -36, -14, 1408, 1426, 'laiton_mat'); A.barreau((248, -26, 1418), (170, 2, 1418), 7, 5, 'acier', UZ); A.fin()
compteur(FD, 214, 128, .7, graine=5); plaque_id((214, 1247, 178), (0,-1,0), [('RÉVEIL DE QUART', 5.5), ('NE PAS CALER', 4)], 56, 22)

# =============================== façades avant
AG = pan((-510, YF, 0)); AD = pan((550, YF, 0)); ADh = pan((550, YU, 0))
mur_niches(AG, 500, [-145, -25], range(5), {k: 30+2*k for k in range(5)}, {(0, 0): 'dort', (0, 1): 'mi', (1, 0): 'dort', (1, 1): 'dort', (2, 0): 'mi', (2, 1): 'dort', (3, 0): 'clos'}, chants='d', nom='AG')
# aile est, rez et deux rangs : le guichet du logeur puis les niches
B = []; cases = []; n = 40
for k in range(3):
    for x in ((45, 175) if k == 0 else (-180, -50, 80, 200)): B.append(baie(x, NIV[k]+(.2 if k == 0 else 0), NW, NH, 'arc', fleche=14, prof=NP)); cases.append((k, x, n)); n += 1
bg = baie(-158, 108, 110, 108, 'arc', fleche=24, verre='vitre_sale', prof=NP); B.append(bg)
mur(AD, 580, ZR, B, 'brique_vernissee', NP, suie=.75, arcs='refractaire', appui=None, linteau=None, relief=4, detail=0, chants='g', pas=600)
for k in range(3):
    L = Lot(f'Niches_ad{k}', AD)
    for kk, x, num in cases:
        if kk != k: continue
        u = rg.random(); gr = 'dort' if (k, x) in ((0, 45), (1, -50), (1, 80), (2, -50)) else 'plombee' if (k, x) == (0, 175) else 'dort' if u < .3 else 'mi' if u < .45 else 'clos' if u < .65 else 'vide' if u < .88 else 'plombee'
        fond_niche(L, x, NIV[k], gr); niche(L, AD, x, NIV[k], gr, num, rg, k >= 1)
    L.fin()
# l'étage reculé : quatre niches par rang autour de rien, et son pignon bas
mur_niches(ADh, 580, [-150, -30, 90], (3,), {3: 50}, {(3, 0): 'dort'}, z0=ZR, h=HR-ZR, chants='g', nom='ADh')
for k in range(1, 5):
    coursive_n(AG, -250, 348, NIV[k], [-240, -85, 35, 190, 344], bouts='d', seed=80+k)
for k in (1, 2): coursive_n(AD, -388, 290, NIV[k], [-382, -245, -115, 15, 140, 284], bouts='gd', seed=90+k)
for k in range(5): reveil(AG, -240, 60, NIV[k], [-145, -25], 1, k)
for k in range(3): reveil(AD, -230 if k else -20, 250, NIV[k], [-180, -50, 80, 200] if k else [45, 175], -1, k+2)
reveil(ADh, -240, 150, ZR, [-150, -30, 90], 1, 3)
for x, y in ((-744, 30), (-480, 30), (500, 30), (825, 30), (-262, 30), (262, 30)): colonne((x, y, 0), 269, 8, bras=0, n=6, cannelee=False)
P = Lot('Potelets')
for x, haut in ((-744, 4), (-480, 4), (-262, 4), (262, 3), (500, 3), (825, 3)):
    for k in range(1, haut): P.cyl((x, 30, NIV[k]+100), (x, 30, NIV[k+1]-12), 3.4, 'fonte', 6, False)
P.fin()

# --- la terrasse du retrait : on y sèche les mailles, un poêle y fume
plancher(262, 840, 22, YU+4, ZR, pas=(140, 130), graine=14, solives=False)
rambarde(Matrix(), [(262, 26, ZR), (836, 26, ZR), (836, YU, ZR)])
R = Lot('Retrait')
R.boite(250, 300, 396, 480, ZR-6, ZR+6, 'pierre')                           # sommier sous le pignon reculé
R.boite(262, 840, 20, 24, ZR-14, ZR+2, 'fer_noir')
for x in (330, 500, 670, 820): R.barreau((x, 126, ZR-70), (x, 36, ZR-10), 5, 5, 'fonte', UX)
for x in (330, 760): R.cyl((x, 250, ZR), (x, 250, ZR+190), 3, 'fer_noir', 6)
R.tube([(330, 250, ZR+186), (545, 250, ZR+170), (760, 250, ZR+186)], .7, 'acier', 4)
g = np.random.default_rng(12)
for x in (380, 440, 505, 600, 690):
    w, hh = float(g.uniform(34, 52)), float(g.uniform(60, 110)); R.boite(x-w/2, x+w/2, 249, 251.4, ZR+176-hh, ZR+178, str(g.choice(['mailles', 'toile', 'mailles'])), '')
R.rev([(30, 0), (32, 60), (26, 72), (8, 78)], (790, 345, ZR), UZ, 'fonte', 10); R.cyl((790, 345, ZR+76), (790, 345, ZR+240), 7, 'tole', 8); R.rev([(14, 0), (2, 10)], (790, 345, ZR+244), UZ, 'tole_rouillee', 8); R.cyl((790, 345, ZR+238), (790, 345, ZR+246), 1.5, 'fer_noir', 5)
for x, y, rr, m in ((300, 330, 22, 'zinc'), (345, 355, 18, 'tole_rouillee'), (318, 290, 15, 'fer_blanc')): R.rev([(rr, 0), (rr*1.08, rr*1.4), (rr, rr*2.4), (4, rr*2.6)], (x, y, ZR), UZ, m, 9)
R.fin()
vapeur((790, 345, ZR+256), (0,0,1), .5, .2, .8, 'fumee', .15)

# --- le guichet du logeur, à l'entrée à droite : on paie avant de dormir
fenetre(AD, bg, (2, 3), fond=True, allumee=1., graine=7, usure=0, rideau=False)
G = Lot('Guichet', AD); G.boite(-220, -96, -18, 2, 100, 108, 'zinc'); G.boite(-220, -96, -20, -16, 98, 109, 'laiton'); G.boite(-214, -102, -4, 1, 4, 98, 'fonte', '+y'); [G.bosse(u, u+46, 14, 90, 3, 'fonte', 2, -3.6) for u in (-208, -154)]
G.boite(-176, -140, -20, -5, 108, 111, 'laiton'); G.boite(-164, -152, -16, -9, 111, 112, 'trou', '-z'); G.cyl((-208, -12, 108), (-208, -12, 140), 1.2, 'fer_noir', 5); G.rev([(8, 0), (11, 2), (2, 8)], (-208, -12, 140), UZ, 'laiton', 10); G.fin()
ancre('interaction', AD@V3((-158, -30, 108)), AD.to_3x3()@-UY, action='payer_alcove', prix=2)
affiche(AD, -158, 232, 'tarif_alcove', 90); affiche(AD, -73, 118, 'rec_veille', 62); affiche(AD, 112, 120, 'rec_alcove_libre', 46)
applique(AD, -250, 240, 'gaz', puissance=90); applique(AG, 222, 242, 'col', puissance=70)
affiche(AG, -92, 120, 'graf_nuit', 40, cadre=None); affiche(AG, 205, 130, 'prop_alcove', 30)
compteur(AG, 130, 140, .35, graine=11); fusibles(AG, 205, 164, n=(2, 2), graine=3)

# =============================== niche 14, celle du 0417, complète
def alcove_14():
    x = xd[IA]; M = dec(DR, x); L = Lot('Niche14', M)
    # banc d'appui : manchon de mailles, deux creux, trois consoles goupillées, cale de bronze
    L.tube([(-38, -16, 78), (-27, -16, 78), (-6, -16, 76.4), (3, -16, 77.8), (12, -16, 77.8), (22, -16, 75.6), (32, -16, 78), (38, -16, 78)], 3.8, 'mailles', 10, bouts=True)
    for u in (-33, 0, 33): L.boite(u-1.6, u+1.6, -17, 2, 71, 74.5, 'fer_noir'); L.barreau((u, 1, 54), (u, -13, 72), 3, 2, 'fer_noir'); L.boulon((u, -.6, 72), (0,-1,0), 1.6, 'laiton')
    L.boite(30, 36, -3, 1, 66, 71, 'bronze')
    # égouttoir en pente, rebord, poignée, rivets en saillie, deux empreintes, burette
    L.boite(-39, 39, -6, 58, 1, 2.2, 'fer_blanc', '-z'); L.boite(-39, 39, -8, -6, 0, 4, 'fer_blanc'); [L.boite(s*39-1, s*39+1, -6, 58, 1, 4, 'fer_blanc') for s in (-1, 1)]; L.tube([(-8, -8, 2.5), (-8, -13, 3), (8, -13, 3), (8, -8, 2.5)], .8, 'laiton', 6)
    for u, m in ((-17, 'bitume'), (15, 'encre')): L.boite(u-8, u+8, 12, 36, 2.2, 2.45, m, '-z')
    L.rev([(2.2, 0), (4.6, 1), (4.6, 10), (1.6, 13), (1.4, 16)], (-31, -1, 2.2), UZ, 'laiton_mat', 10); L.rev([(1, 0), (6, 6), (6.4, 7)], (-31, -1, 18), UZ, 'fer_blanc', 9, False)
    # dosseret : serpentin, plaque 50 x 70, grille à 3 cm, bande verticale polie
    L.boite(-25, 25, 62, 70, 84, 154, 'fonte', '+y')
    for i, v in enumerate(np.linspace(92, 146, 7)): L.cyl((-21, 61, v), (21, 61, v), 1.3, 'cuivre', 6, False); L.cyl(((21 if i % 2 == 0 else -21), 61, v), ((21 if i % 2 == 0 else -21), 61, min(v+9, 146)), 1.3, 'cuivre', 6, False)
    for u in np.linspace(-23, 23, 9): L.cyl((u, 58, 86), (u, 58, 152), .8, 'acier_poli' if abs(u) < 7 else 'fer_noir', 5, False)
    for v in (86, 119, 152): L.cyl((-25, 58.4, v), (25, 58.4, v), 1, 'fer_noir', 5); L.cyl((-23, 58, v), (-23, 63, v), 1.2, 'fer_noir', 5); L.cyl((23, 58, v), (23, 63, v), 1.2, 'fer_noir', 5)
    L.cyl((25, 66, 88), (34, 66, 88), 1.6, 'cuivre', 6); L.rev([(3.6, -4), (3.6, 3), (1.4, 5)], (34, 66, 84), UZ, 'laiton', 9); L.cyl((34, 66, 84), (34, 70, 30), 1.4, 'cuivre', 6)
    # auget sous le purgeur (bascule)
    L.boite(27, 40, 60, 70, 68, 70, 'fer_noir')
    # crochets d'épaules : Ø 16 gainés de cuivre rouge, à 1 420, écartés de 520 ; l'ancien Ø 12, tordu, au clou
    for s in (-1, 1):
        L.boite(s*40-(1.2 if s > 0 else 0), s*40+(1.2 if s < 0 else 0), 40, 46, 130, 156, 'fer_noir'); L.barreau((s*39, 43, 146), (s*26, 43, 146), 4, 1.4, 'fer_noir'); L.tube([(s*28, 43, 146), (s*26, 43, 140), (s*26, 37, 138), (s*26, 33, 145)], 1.7, 'cuivre', 7, bouts=True)
    L.cyl((-40, 18, 168), (-36, 18, 168), .7, 'acier', 5); L.tube([(-37, 18, 168), (-37, 22, 158), (-36.5, 20, 150), (-38, 14, 154)], .65, 'tole_rouillee', 6)
    # fente de clé : fourreau de laiton à clapet, traits de craie
    L.boite(37, 40.6, 44, 56, 151, 159, 'laiton'); L.boite(36.4, 37.4, 46, 54, 153.5, 156.5, 'trou'); L.boite(35.8, 37.4, 45, 55, 156.6, 158, 'laiton_mat')
    for i in range(7): L.boite(39.4, 40.2, 40-i*3, 40.8-i*3, 138+(i % 3), 148+(i % 2), 'email_blanc')
    # clé carrée de 9 au clou, peigne, baguette
    L.cyl((-40, 30, 122), (-35, 30, 122), .6, 'acier', 5); L.cyl((-36, 30, 122), (-36, 30, 108), 1, 'acier', 6); L.cyl((-36, 27, 122), (-36, 33, 122), 1, 'acier', 6); L.boite(-37.6, -34.4, 28.4, 31.6, 103, 108, 'acier')
    # bidon d'eau de tête de 2 L à robinet, pendu à 1 950 ; canule
    L.rev([(2, 0), (9.5, 3), (9.5, 24), (4, 27), (3, 30)], (-23, 30, 172), UZ, 'zinc', 12); L.cyl((-23, 30, 202), (-23, 30, 211), .5, 'fer_noir', 5); L.cyl((-23, 30, 172), (-23, 24, 166), 1, 'laiton', 6); L.cyl((-25.5, 24, 167), (-20.5, 24, 167), .8, 'laiton', 5); L.tube([(-23, 24, 166), (-20, 30, 156), (-14, 46, 168), (-8, 40, 182)], .6, 'mailles', 5)
    # miroir à queue Ø 80
    L.cyl((26, 70, 176), (26, 60, 176), .9, 'laiton_mat', 6); L.rev([(4.6, -.8), (4.6, .8)], (26, 59, 176), -UY, 'laiton', 14); L.rev([(4, .9), (.1, .9)], (26, 59, 176), -UY, 'acier_poli', 14, False); L.cyl((26, 59, 171.5), (26, 59, 160), .9, 'laiton_mat', 6)
    # chatière vers le conduit, sous la voûte
    L.boite(-9, 9, 68, 70.5, 186, 198, 'fonte', '+y'); [L.boite(-7, 7, 67, 68.4, v, v+1.6, 'fer_noir') for v in (188, 191.5, 195)]
    # seau de charbon à deux signes, panier de granulés, couverture pliée, pot de graisse
    L.rev([(9, 0), (11.5, 22), (12.2, 23), (11, 24)], (22, 40, 2.2), UZ, 'tole', 12, False); L.rev([(10.6, 20), (6, 26), (.5, 27)], (22, 40, 2.2), UZ, 'charbon', 9, False); L.tube([(11, 40, 24), (16, 34, 31), (28, 34, 31), (33, 40, 24)], .6, 'acier', 5); L.boite(17, 20, 28, 30, 9, 16, 'peinture_rouge'); L.boite(23, 26, 28, 30, 9, 16, 'email_blanc')
    L.rev([(7, 0), (8, 14), (8.4, 15)], (-24, 52, 2.2), UZ, 'fer_blanc', 9, False); L.rev([(7.4, 12), (.5, 14)], (-24, 52, 2.2), UZ, 'charbon', 8, False)
    L.boite(-14, 12, 46, 68, 2.2, 12, 'laine_laitier'); L.rivets([(u, 45.5, 7) for u in (-9, 0, 8)], (0,-1,0), 1.2, 'tole', True); L.rev([(4, 0), (4, 6), (1.5, 8)], (-4, 34, 2.2), UZ, 'laiton_mat', 9)
    # tôle de quart à deux écritures, pointe à graver au bout de sa chaînette
    L.boite(-24, 8, 67.2, 70.5, 161, 185, 'tole', '+y'); L.rivets([(u, 67.2, v) for u in (-22, 6) for v in (163, 183)], (0,-1,0), 1, 'bronze', True)
    for t, v, h in (('7 H - 17 H   VII-0417', 180, 2.8), ('19 H - 5 H   LUCIENNE', 175.6, 2.8), ('bidon gelé', 170.5, 3.2), ('rempli', 166, 3.4)): texto(M, t, -8, v, 67.15, h, 'email_blanc')
    L.tube([(7, 66, 163), (10, 62, 150), (12, 62, 140)], .35, 'acier', 4); L.cyl((12, 62, 140), (12.5, 62, 128), .8, 'acier_poli', 6)
    # volet levé, rouleau sous le linteau, cordon et contrepoids de 3 kg, rideau de cartes repoussé
    L.cyl((-43, -4, 205), (43, -4, 205), 7, 'toile', 12); L.cyl((-45, -4, 205), (45, -4, 205), 1.6, 'acier', 6); L.boite(-41, 41, -5, -2, 184, 201, 'toile'); L.cyl((-42, -4, 184), (42, -4, 184), 1.8, 'acier', 7); L.boite(2, 20, -6, -4.6, 185, 198, 'tole_rouillee')
    for s in (-1, 1): L.boite(s*44-2, s*44+2, -9, 1, 199, 212, 'fer_noir', '+y')
    L.cyl((44, -7, 205), (44, -7, 120), .5, 'acier', 4, False); L.rev([(1.5, 0), (4.5, 2), (4.5, 14), (1.5, 16)], (44, -7, 104), UZ, 'fonte', 9)
    cartes(L, 0, 0, -41, -28, 60, np.random.default_rng(14))
    # fiche de numéro et plaque
    L.boite(-13, 13, -7, -3.4, 216, 233, 'email_blanc', '+y'); chiffres(L, '14', 0, 224.5, -7.2)
    q = 48.5; L.cyl((q, -6, 256), (q, -6, 194), 1.3, 'cuivre', 5, False); L.cyl((q, -5, 176), (q, 2, 166), 1.1, 'cuivre', 5, False)
    L.fin()
    compteur(M, 48.5, 176, .42, graine=14)
    plaque_id(M@V3((-52, 0, 128)), M.to_3x3()@-UY, [('ALC-4-0014', 4.2), ('DEUX QUARTS', 3), ('PROPRIÉTÉ DE LA FONDERIE', 1.9)], 24, 17)
    ancre('interaction', M@V3((0, -35, 110)), M.to_3x3()@-UY, action='dormir', niche=14, occupant='VII-0417')
    ancre('poste', M@V3((0, 28, 2)), M.to_3x3()@-UY, metier='dormeur_alcove')
    ancre('accroche', M@V3((-23, 30, 210)), (0,0,-1), sorte='bidon')
    lampe(M@V3((0, 14, 182)), 26, (1., .55, .2), 2.6, groupe='logis')
    boite_col((0, NP+3, 105), (90, 6, 215), M)
    vapeur(M@V3((34, 62, 76)), (0,-1,0), .12, .05, .25, 'goutte', .4)
alcove_14()

# =============================== dehors : flancs, fond, toits
def flanc(Mx, l, z0, z1, graine):
    g = np.random.default_rng(graine); B = []
    for x in np.linspace(-l/2+120, l/2-120, max(2, int(l//380))):
        for k in range(5):
            u = g.random()
            if u < .55 or NIV[k]+80 < z0 or NIV[k]+230 > z1: continue
            if u < .66: B.append(baie(x, NIV[k]+120, 40, 60, 'arc'))
            else: B.append(baie(x+float(g.uniform(-30, 30)), NIV[k]+86, float(g.choice([60, 80, 96])), 130 if u < .8 else 96, 'arc'))
    mur(Mx, l, z1-z0, B, 'brique', 36, z=z0, arcs='refractaire', relief=4, chants='gd', suie=.3, pas=300, detail=0)
    for b in B:
        if b['genre'] == 'rond': oeil_de_boeuf(Mx, b, graine=graine, allumee=.4)
        else: fenetre(Mx, b, (1, 2), graine=graine, allumee=.3, detail=0, usure=.2, rideau=False)
    for x in (-l/2+28, l/2-28): pilastre(Mx, x, z0, z1-30, 44, 14, 'brique', 'pierre', chapiteau=False, table=False)
    bandeau(Mx, l, z0+(310 if z0 < 1 else 280), 'pierre', 'plat', B)
    corniche(Mx, l, z1-30, 26, 44, 'brique', '', pas=150, detail=0)
OG = pan((-760, 860, 0), (-1, 0, 0)); OD = pan((840, 860, 0), (1, 0, 0)); AR = pan((40, 1600, 0), (0, 1, 0))
flanc(OG, 1480, 0, H, 21)
flanc(OD, 1480, 0, ZR, 22)
flanc(pan((840, 1000, 0), (1, 0, 0)), 1200, ZR, HR, 24)
flanc(AR, 1600, 0, H, 23)
terrasse(-760, 840, 1262, 1590, H-4, 46, sauf='av')
# murs de tête des ailes sur la cour arrière
mur(pan((-510, 1250, 0), (0, -1, 0)), 500, 80, (), 'brique', 30, z=H, col=False); mur(pan((550, 1250, 0), (0, -1, 0)), 580, H-HR, (), 'brique', 30, z=HR, col=False, chants='hd', pas=600)
descente(AR, -770, 0, H, mat='cuivre', graine=4)
# l'angle nord-est au-dessus du retrait : le mur qui porte la terrasse haute
mur(pan((840, 1425, 0), (1, 0, 0)), 350, H-HR, (), 'brique', 36, z=HR, col=False, chants='gd', pas=600)


# --- le dos des murs à niches : on y sert les serpentins. Conduits de chatière en saillie, capillaires, trappes numérotées
def dos(Mx, l, z1, conduits, graine, niveaux=range(5), tuyau_=True):
    g = np.random.default_rng(graine); L = Lot('Dos', Mx)
    for x, w, sail, haut in conduits:                                  # le conduit des chatières : souffle de cent dormeurs
        L.boite(x-w/2, x+w/2, -sail, 2, 232, z1-70, 'brique', '+y')
        for k, q in enumerate((150, 190, 232)): L.boite(x-w/2+8*(2-k), x+w/2-8*(2-k), -sail*(.35+.3*k), 2, q-40 if k == 0 else q-42, q+.6, 'brique', '+y')
        for z in np.arange(380, z1-90, 300): L.boite(x-w/2-3, x+w/2+3, -sail-3, 2, z, z+9, 'fer_noir', '+y')
        L.boite(x-w/2-8, x+w/2+8, -sail-8, 2, z1-72, z1-56, 'pierre', '+y')
        for i in range(2): u = x-w/4+i*w/2; L.cyl((u, -sail/2, z1-60), (u, -sail/2, z1+haut-i*40), w*.17, 'tole' if i else 'tole_rouillee', 8, False); L.rev([(w*.27, 0), (3, 14)], (u, -sail/2, z1+haut-i*40+5), UZ, 'fer_noir', 8); L.cyl((u, -sail/2, z1+haut-i*40-8), (u, -sail/2, z1+haut-i*40+6), 1.6, 'fer_noir', 4, False)
        L.boite(x-w*.3, x+w*.3, -sail-3, -sail+2, 262, 322, 'fonte', '+y'); L.boite(x-6, x+6, -sail-6, -sail-2, 288, 296, 'laiton', '+y')
    for k in niveaux:
        z = NIV[k]+150
        if z+110 > z1: continue
        if tuyau_:
            L.tube([(-l/2+30, -12, z+96), (l/2-30, -12, z+96)], 4.2, 'laine_laitier' if k % 2 else 'cuivre', 6, bouts=True)
            for x in np.arange(-l/2+70, l/2-40, 250): L.boite(x-3, x+3, -18, 2, z+88, z+104, 'fer_noir', '+y')
        for x in np.arange(-l/2+120, l/2-90, 170):
            if any(abs(x-c[0]) < c[1]/2+40 for c in conduits) or g.random() < .54: continue
            x += float(g.uniform(-14, 14)); m = str(g.choice(['fonte', 'tole', 'tole_rouillee', 'fonte']))
            L.boite(x-22, x+22, -3.5, 2, z-28, z+28, m, '+y'); L.boite(x-25, x+25, -2, 2, z-31, z+31, 'fer_noir', '+y')
            L.boite(x+10, x+17, -6, -3, z-4, z+4, 'laiton', '+y')
            if tuyau_: L.tube([(x-12, -3, z+28), (x-12, -12, z+60), (x-12, -12, z+95)], 1.4, 'cuivre', 4)
    L.fin()
dos(AR, 1600, H, [(-470, 110, 62, 190), (130, 80, 48, 260), (545, 96, 66, 120)], 41)
dos(OG, 1480, H, [(330, 90, 56, 160)], 42)
dos(pan((840, 1000, 0), (1, 0, 0)), 1200, HR, [(-120, 90, 58, 200)], 43, niveaux=(3,), tuyau_=False)
def parement(Mx, l, z1, graine):
    L = Lot('Parement', Mx)
    for k in range(1, 5):
        z = NIV[k]-4
        if z+40 > z1: continue
        L.boite(-l/2+20, l/2-20, -5, 1, z, z+22, 'pierre', '+y'); L.boite(-l/2+20, l/2-20, -2.5, 1, z-30, z-8, ('brique_vernissee', .8), '+y')
    for x in np.arange(-l/2+200, l/2-150, 330):
        for k in (1, 3):
            z = NIV[k]+150
            if z+80 > z1: continue
            for q in (-1, 1): L.barreau((x-30, -2, z-q*30), (x+30, -2, z+q*30), 9, 6, 'fer_noir', UY)
            L.boite(x-9, x+9, -9, 1, z-9, z+9, 'fonte', '+y')
    L.fin()
parement(AR, 1600, H, 1); parement(OD, 1480, ZR, 2); parement(OG, 1480, H, 3)
affiche(AR, -235, 300, 'tarif_alcove', 270, y=-5); affiche(AR, 420, 560, 'rec_alcove_libre', 220, y=-5)
rapiecage(AR, -180, 420, 110, 80, graine=2); rapiecage(AR, 330, 990, 90, 120, 'tole', 3)

# =============================== aile ouest : haute halle à pignon
halle(pan((-510, YF, 0)), 0, 1130, 500, H, fleche=200, murs='', lanterneau=True, allumee=.5, graine=8, debord=34)
# =============================== aile est : terrasse de l'étage reculé, citerne haute, souches
terrasse(262, 840, YU+36, 1250, HR-4, 46, sauf='ar')
citerne((590, 960, HR-6), 112, 170, 150, graine=4)
souche((760, 520, HR-2), 130, 60, 190, 3, graine=3, fumee=2); souche((360, 1180, HR-2), 90, 55, 300, 2, graine=5, fumee=1)

# =============================== la tour du réveil : horloge, cloche, marteau, pavillons
TX, TY, TA = 90., 1400., 145.
for d, o in (((0, -1, 0), (TX, TY-TA, 0)), ((0, 1, 0), (TX, TY+TA, 0)), ((1, 0, 0), (TX+TA, TY, 0)), ((-1, 0, 0), (TX-TA, TY, 0))):
    M = pan(o, d); av = d[1] == -1
    bb = [] if d[1] else [baie(0, H+70, 34, 96, 'cintre', prof=30)]
    mur(M, 2*TA, 242, bb, 'brique', 30, z=H-4, arcs='refractaire', relief=4, detail=0, chants='gd', col=False, pas=600)
    for b in bb:
        Lf = Lot('Jour_beffroi', M); Lf.add(('lueur', .9), [(-17, 29, H+70), (17, 29, H+70), (17, 29, H+166), (-17, 29, H+166)], [(0, 1, 2, 3)]); Lf.boite(-1.5, 1.5, 6, 30, H+70, H+166, 'fer_noir'); Lf.boite(-18, 18, 6, 10, H+112, H+115, 'fer_noir'); Lf.fin()
    corniche(M, 2*TA, H+214, 24, 40, 'brique', 'gd', pas=70, detail=0)
    bandeau(M, 2*TA, H+4, 'pierre', 'plat', onglets='gd')
horloge_tambours(pan((TX, TY-TA, 0)), 0, H+122, 700, 3, r=40, l=40, tours=.02)
C_ = Lot('Beffroi'); zb = H+254
C_.boite(TX-TA-10, TX+TA+10, TY-TA-10, TY+TA+10, H+230, zb, 'fer_noir')
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = TX+sx*(TA-18), TY+sy*(TA-18); C_.boite(x-9, x+9, y-9, y+9, zb, zb+150, 'fonte', '-z')
        for t in (-1,): C_.barreau((x, y, zb+94), (x-sx*60, y, zb+150), 7, 5, 'fonte', UY); C_.barreau((x, y, zb+94), (x, y-sy*60, zb+150), 7, 5, 'fonte', UX)
for sx in (-1, 1): C_.boite(TX+sx*(TA-18)-8, TX+sx*(TA-18)+8, TY-TA+6, TY+TA-6, zb+144, zb+162, 'fer_noir')
for sy in (-1, 1): C_.boite(TX-TA+6, TX+TA-6, TY+sy*(TA-18)-8, TY+sy*(TA-18)+8, zb+144, zb+162, 'fer_noir')
C_.boite(TX-TA+10, TX+TA-10, TY-7, TY+7, zb+134, zb+150, 'fer_noir')
C_.cyl((TX-25, TY, zb+120), (TX-25, TY, zb+152), 5, 'fer_noir', 6)
C_.rev([(62, 0), (64, 6), (52, 18), (44, 56), (34, 86), (14, 96), (5, 100)], (TX-25, TY, zb+28), UZ, 'bronze', 16)
for y_ in (-1, 1): C_.boite(TX+70, TX+84, TY+y_*16-4, TY+y_*16+4, zb, zb+72, 'fonte', '-z')
C_.cyl((TX+77, TY-22, zb+66), (TX+77, TY+22, zb+66), 3, 'acier', 8)
C_.fin()
pm = pivot('marteau_cloche', (TX+77, TY, zb+66), axe=(0, 1, 0))
with pris(pm):
    M_ = Lot('Marteau_cloche'); M_.barreau((TX+77, TY, zb+66), (TX+44, TY, zb+88), 7, 6, 'acier', UY); M_.boite(TX+30, TX+50, TY-13, TY+13, zb+74, zb+100, 'fer_noir'); M_.barreau((TX+77, TY, zb+66), (TX+110, TY, zb+54), 7, 6, 'acier', UY); M_.fin()
cycle('repos', 4.0, lambda t: tourner(pm, z=26*(math.sin(math.pi*min(t/.6, 1.))**2) - 8*(math.exp(-((t-.68)/.03)**2))))
T_ = Lot('Toit_reveil'); zt = zb+160; e = TA+34
S_ = [(TX-e, TY-e, zt), (TX+e, TY-e, zt), (TX+e, TY+e, zt), (TX-e, TY+e, zt), (TX, TY, zt+80)]
T_.add('zinc', S_, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)])
for i in range(4): T_.barreau(S_[i], S_[4], 6, 6, 'fer_noir', UZ)
T_.boite(TX-e, TX+e, TY-e-3, TY-e+3, zt-8, zt+3, 'fer_noir'); T_.boite(TX-e, TX+e, TY+e-3, TY+e+3, zt-8, zt+3, 'fer_noir')
T_.cyl((TX, TY, zt+72), (TX, TY, zt+124), 2.4, 'fer_noir', 6); T_.rev([(2, -10), (10, 0), (2, 10)], (TX, TY, zt+92), UZ, 'laiton', 10)
T_.prisme([(TX-44, zt+110), (TX-6, zt+102), (TX+30, zt+108), (TX+46, zt+100), (TX+46, zt+122), (TX+30, zt+114), (TX-6, zt+118)], 2, 'laiton_mat', Matrix.Translation((0, TY, 0))@Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))), True)
# quatre pavillons du réveil, tournés vers les quatre rangs de la ville
for d in ((0, -1, -.25), (-1, -.4, -.15), (1, -.3, -.15), (.1, 1, -.15)):
    d = V3(d).normalized(); o = V3((TX, TY, zb+104))+V3((d.x, d.y, 0)).normalized()*(TA-26)
    T_.rev([(7, 0), (8, 26), (13, 56), (24, 80), (42, 98), (45, 100), (41, 99), (22, 82)], o, d, 'laiton_mat', 12); T_.cyl(o-d*26, o+d*4, 8, 'fonte', 8)
    T_.cyl(o-d*22, (TX, TY, zb+146), 3, 'cuivre', 6)
T_.fin()
vapeur((TX-60, TY-TA-30, zb+100), (0,-1,0), .5, .15, 1.0, 'vapeur', .08)
lampe((TX-25, TY-40, zb+140), 60, (1., .55, .2), 6, groupe='signal')
bouquet_cheminees((-430, 1430, H-6), (250, 190, 290), 17, graine=4); ventilateur((-170, 1440, H-5), 30, 80)

# =============================== entrée : arc de fer entre les deux ailes, plaque pendue, lanterne
E = Lot('Arche_entree'); C = [(262*math.sin(t), 720+100*math.cos(t)) for t in np.linspace(-math.pi/2, math.pi/2, 17)]
y = YF+14
E.tube([(x, y, z) for x, z in C], 4.4, 'fer_noir', 7); E.cyl((-264, y, 722), (264, y, 722), 3.4, 'fer_noir', 7)
for x, z in C[2:-2:2]: E.cyl((x, y, 722), (x, y, z), 1.8, 'fer_noir', 5, False); E.rivets([(x, y-4, z)], (0,-1,0), 3.4, 'laiton')
for x in (-160, 160): E.cyl((x, y, 722), (x, y, 700), 1.2, 'fer_noir', 5, False)
E.boite(-214, 214, y-2, y+2, 612, 704, 'fer_noir')
E.fin()
E = Lot('Plaque_entree'); E.boite(-208, 208, y-3.4, y-1.6, 618, 698, 'email_blanc'); E.rivets([(u, y-3.4, v) for u in (-200, 200) for v in (626, 690)], (0,-1,0), 2.6, 'fer_noir'); E.fin()
texto(Matrix(), 'IMPASSE DU TIRANT', 0, 668, y-3.6, 34); texto(Matrix(), 'DEBOUT OU DEHORS. 2 TH.', 0, 630, y-3.6, 24, 'encre_rouge')
lanterne((0, y, 822), 4, 120, 10, groupe='rue', pose=True)
# tirants à ridoir entre les deux ailes
def tirant(y, z, fl=0.):
    T = Lot('Tirant'); T.tube([(-264, y, z), (-30, y, z-fl), (30, y, z-fl), (264, y, z)], 2.8, 'acier', 7)
    T.rev([(4, -34), (7, -30), (7, -20), (3.4, -16), (3.4, 16), (7, 20), (7, 30), (4, 34)], (0, y, z-fl), UX, 'laiton_mat', 8)
    for s in (-1, 1):
        x = s*260; T.rev([(19, 0), (19, 4), (9, 8), (5, 14)], (x, y, z), -UX*s, 'fonte', 8); [T.barreau((x-s*3, y-28, z-28*a), (x-s*3, y+28, z+28*a), 7, 4, 'fonte', UX) for a in (-1, 1)]
    T.fin()
for y, fl in ((562, 5), (832, 2), (1082, 4)): tirant(y, 1066, fl)
L = Lot('Chaines_tirants')
for y, x, long in ((562, 60, 160), (832, -80, 250), (832, 130, 90), (1082, -40, 120)):
    L.cyl((x, y, 1064), (x, y, 1066-long), .8, 'fer_noir', 5, False); L.rev([(2, 0), (10, 4), (10, 24), (4, 28)], (x, y, 1038-long), UZ, str(rg.choice(['zinc', 'fer_blanc', 'tole_rouillee'])), 8)
L.fin()
lanterne((0, 832, 1064), 250, 110, 11, groupe='rue')

# =============================== la tour d'escalier, en avant à gauche, et son palan
escalier_u(pan((-976, 200, 0)), niveaux=4, hn=HN, larg=96, jour=20, palier=130, marche_g=28)
for k in range(1, 5):
    plancher(-814, -756, 26, 160, NIV[k], solives=False, pas=(70, 140)); rambarde(Matrix(), [(-814, 28, NIV[k]), (-758, 28, NIV[k])])
T = Lot('Toit_escalier')
for x in (-1036, -808):
    for y in (78, 542): T.boite(x-7, x+7, y-7, y+7, NIV[4], NIV[4]+250, 'fer_noir')
for y in (78, 542): T.boite(-1040, -804, y-5, y+5, NIV[4]+240, NIV[4]+252, 'fer_noir')
# potence de levage : on monte les volets et les dosserets de rechange
T.boite(-930, -912, 16, 330, NIV[4]+372, NIV[4]+392, 'fer_noir'); T.boite(-930, -912, 310, 330, NIV[4]+250, NIV[4]+392, 'fer_noir')
T.barreau((-921, 320, NIV[4]+492), (-921, 28, NIV[4]+390), 7, 4, 'fer_noir', UX); T.boite(-930, -912, 310, 330, NIV[4]+380, NIV[4]+500, 'fer_noir')
T.rev([(20, -6), (14, -3), (14, 3), (20, 6)], (-921, 32, NIV[4]+360), UX, 'bronze', 12); T.cyl((-921, 16, NIV[4]+360), (-921, 16, 940), .9, 'acier', 5, False)
T.cyl((-921, 32, NIV[4]+360), (-921, 10, NIV[4]+376), 3, 'fer_noir', 6); T.rev([(2, 0), (8, 8), (2, 20)], (-921, 16, 920), UZ, 'fonte', 8)
T.boite(-960, -882, 6, 26, 836, 920, 'toile'); T.boite(-962, -880, 4, 28, 862, 868, 'fer_noir'); T.boite(-962, -880, 4, 28, 896, 902, 'fer_noir')
T.boite(-952, -890, 292, 326, NIV[4]+250, NIV[4]+310, 'peinture_rouge')
T.fin()
pan_zinc(pan((-1045, 310, 0), (-1, 0, 0)), 500, 250, pente=26, z=NIV[4]+252, graine=5, col=False)

# =============================== corps bas ouest : condenseurs, détendeur, sheds
BG = pan((-965, 620, 0)); bp = baie_porte(-70, 'P3'); bf = baie(105, 150, 90, 150, 'arc'); mur(BG, 410, 560, [bp, bf], 'brique', 30, chants='gd', arcs='refractaire', relief=4, detail=0)
porte(BG, bp, etat='fermee', mat='peinture_verte', matricule='07', graine=3, detail=1); fenetre(BG, bf, (3, 4), graine=5, allumee=.8, detail=0, rideau=False, fond=True, retrait=12)
FG = pan((-1170, 935, 0), (-1, 0, 0)); B = [baie(-215, 300, 60, 90, 'arc'), baie(-55, 120, 130, 270, 'arc'), baie(185, 330, 120, 120, 'rond')]; mur(FG, 630, 560, B, 'brique', 30, chants='gd', arcs='refractaire', relief=4, detail=0); [fenetre(FG, b, (3, 4) if i else (1, 2), graine=7+i, allumee=.4, detail=0, rideau=False, retrait=12) for i, b in enumerate(B[:2])]; oeil_de_boeuf(FG, B[2], graine=9, allumee=.5, retrait=12, detail=0)
mur(pan((-965, 1250, 0), (0, 1, 0)), 410, 560, (), 'brique', 30, chants='gd')
S = Lot('Sheds'); g = np.random.default_rng(4)
S.boite(-1180, -758, 620, 1250, 552, 560, 'bitume')
for y0 in (620, 935):
    for x in (-1180, -786): S.prisme([(y0, 558), (y0+315, 558), (y0, 710)], 28, 'brique', Matrix.Translation((x, 0, 0))@Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1))), True)
    S.boite(-1180, -758, y0-2, y0+10, 558, 584, 'brique'); S.boite(-1182, -756, y0-4, y0+12, 706, 716, 'fer_noir')
    x = -1152
    while x < -790:
        w = min(58, -786-x); m = 'vitre_sale' if g.random() < .8 else 'tole_rouillee'; S.add(m, [(x, y0+3, 582), (x+w, y0+3, 582), (x+w, y0+3, 708), (x, y0+3, 708)], [(0, 1, 2, 3)])
        if g.random() < .5: S.add(('lueur', float(g.uniform(.3, .9))), [(x, y0+5, 586), (x+w, y0+5, 586), (x+w, y0+5, 704), (x, y0+5, 704)], [(0, 1, 2, 3)])
        S.boite(x-2.5, x+2.5, y0-2, y0+8, 580, 710, 'fer_noir'); x += 60
    S.boite(-1180, -758, y0-1, y0+7, 640, 644, 'fer_noir')
    S.add('zinc', [(-1184, y0, 716), (-754, y0, 716), (-754, y0+318, 562), (-1184, y0+318, 562)], [(0, 1, 2, 3), (3, 2, 1, 0)])
    for x in np.arange(-1180, -750, 71): S.barreau((x, y0, 718), (x, y0+318, 564), 4, 4, 'zinc')
S.fin()
condenseur(FG, 70, 20, 520, n=2, graine=9, pas=38, detail=0)
purge(BG, 170, 150, graine=2); bouche_purge(BG, -170, 30)
# annexe est : chaufferie basse, réservoir couché sur le toit, colonne d'échappement
BD = pan((1015, 300, 0)); Bb = [baie(-85, 110, 80, 160, 'arc'), baie_porte(95, 'P3')]; mur(BD, 350, 640, Bb, 'brique', 30, chants='gd', arcs='refractaire', relief=4, detail=0)
fenetre(BD, Bb[0], (3, 4), graine=3, allumee=.9, detail=0, rideau=False, retrait=12); porte(BD, Bb[1], etat='fermee', mat='peinture_noire', matricule='12', graine=5, detail=1)
ED = pan((1190, 725, 0), (1, 0, 0)); B = [baie(-255, 110, 140, 300, 'arc'), baie(-10, 390, 120, 120, 'rond'), baie(235, 340, 64, 100, 'arc')]; mur(ED, 850, 640, B, 'brique', 30, chants='gd', arcs='refractaire', relief=4, detail=0); fenetre(ED, B[0], (3, 5), graine=17, allumee=.6, detail=0, rideau=False, retrait=12); oeil_de_boeuf(ED, B[1], graine=18, allumee=.4, retrait=12, detail=0); fenetre(ED, B[2], (1, 2), graine=19, allumee=.3, detail=0, rideau=False, retrait=12)
mur(pan((1015, 1150, 0), (0, 1, 0)), 350, 640, (), 'brique', 30, chants='gd')
terrasse(850, 1180, 310, 1140, 636, 46, sauf='g'); reservoir((1015, 640, 634), 300, 74, 90, math.pi/2, graine=3, detail=0); souche((1100, 1040, 634), 90, 55, 200, 2, graine=8, fumee=1)
echappement(ED, -360, 0, 1090, r=15, graine=6, detail=0); descente(ED, 395, 0, 640, graine=8)
affiche(ED, -110, 130, 'cons_collier', 60); banc_veine(ED, 120, 170)
# =============================== la roue du réveil : la machine que la rue voit. Vapeur -> cylindre -> coulisse -> volant -> arbre -> cames
def roue_reveil():
    cx, yw, zc, R, rm, v = 1012., 236., 452., 166., 30., .22
    o = V3((cx, yw, zc)); F = -UY
    V = Lot('Roue_reveil')
    V.rev([(R-20, -11), (R-2, -11), (R, -8), (R, 8), (R-2, 11), (R-20, 11), (R-20, -11)], o, F, 'fonte', 22, False)
    V.rev([(R-9, 10), (R-5, 13), (R-1, 10)], o, F, 'laiton_mat', 22, False)
    for i in range(6):
        t = 2*math.pi*i/6+.26; u = V3((math.cos(t), 0, math.sin(t))); V.barreau(o+u*18, o+u*(R-16), 15, 9, 'peinture_rouge', UY, False)
    V.rev([(30, -17), (30, 17), (12, 24)], o, F, 'bronze', 12)
    V.cyl((cx, yw-44, zc), (cx, 302, zc), 7, 'acier_poli', 10)
    V.boite(cx-10, cx+10, yw-36, yw-28, zc-12, zc+rm+10, 'acier')
    V.cyl((cx, yw-32, zc+rm), (cx, yw-52, zc+rm), 6, 'acier_poli', 8)
    anime(V.fin(), Matrix(), (cx, yw, zc), (0, -1, 0), 'tourne', v, nom='roue_reveil')
    # coulisse horizontale : le maneton y glisse, la tige ne fait que monter et descendre
    y = yw-46
    T = Lot('Coulisse_reveil')
    for q in (-9, 9): T.boite(cx-rm-16, cx+rm+16, y-4, y+4, zc+rm+q-3, zc+rm+q+3, 'acier_poli')
    for q in (-1, 1): T.boite(cx+q*(rm+16)-4, cx+q*(rm+16)+4, y-5, y+5, zc+rm-13, zc+rm+13, 'bronze')
    T.cyl((cx, y, 150), (cx, y, zc+rm-10), 4.2, 'acier_poli', 8)
    anime(T.fin(), Matrix(), (cx, y, zc), (0, 0, 1), 'glisse', v, rm, .25, nom='coulisse_reveil')
    # cylindre vertical entre la fenêtre et la porte, à hauteur d'oeil
    C = Lot('Cylindre_reveil')
    C.boite(cx-30, cx+30, y-24, 302, -1, 16, 'fonte', '-z')
    C.rev([(24, 16), (27, 22), (23, 28), (23, 176), (27, 182), (27, 188), (9, 194), (7, 206)], (cx, y, 0), UZ, 'peinture_verte', 14)
    for z in (52, 150): C.rev([(24.4, -4), (24.4, 4)], (cx, y, z), UZ, 'laiton', 14, False)
    for z in (60, 140): C.boite(cx-8, cx+8, y+16, 302, z-6, z+6, 'fer_noir', '+y')
    for q in (-1, 1): C.boite(cx+q*16-2, cx+q*16+2, y-4, y+4, 188, zc-44, 'fer_noir')
    C.boite(cx-20, cx+20, y-6, y+6, zc-50, zc-42, 'fer_noir'); C.boite(cx-5, cx+5, y+4, 302, zc-50, zc-42, 'fer_noir', '+y')
    C.tube(coudes([(852, 300, 60), (866, 262, 60), (cx-48, y, 60), (cx-22, y, 60)], 12), 5, 'cuivre', 8)
    # palier de volant sur deux consoles, et le renvoi d'angle vers les cames
    C.boite(cx-22, cx+22, 262, 302, zc-18, zc+18, 'fonte', '+y'); C.barreau((cx-40, 300, zc-90), (cx-6, 268, zc-14), 9, 7, 'fonte', UX); C.barreau((cx+40, 300, zc-90), (cx+6, 268, zc-14), 9, 7, 'fonte', UX)
    C.rev([(20, -8), (8, 6)], (cx, 281, zc), UY, 'laiton', 14)
    C.fin()
    A = Lot('Renvoi_reveil')
    A.cyl((846, 281, zc), (cx-6, 281, zc), 4, 'acier_poli', 8)
    A.rev([(20, -8), (8, 6)], (cx-19, 281, zc), UX, 'bronze', 14)
    anime(A.fin(), Matrix(), (cx-19, 281, zc), (1, 0, 0), 'tourne', v, nom='renvoi_reveil')
    P = Lot('Montant_reveil')
    P.cyl((846, 281, 250), (846, 281, 800), 4.4, 'acier', 8)
    P.boite(832, 862, 265, 300, zc-16, zc+16, 'laiton_mat')
    for z in (262, 640, 788): P.boite(836, 856, 268, 302, z-7, z+7, 'fonte')
    P.fin()
    boite_col((cx, 250, 130), (60, 100, 260))
    vapeur((cx+18, y-10, 196), (0, -1, .4), .15, .08, .5, 'vapeur', .2)
roue_reveil()
def dents(L, c, axe, r, n, ep, mat):
    a = V3(axe).normalized(); u = a.orthogonal().normalized(); v = a.cross(u)
    pts = [((r if i % 4 < 2 else r*.78)*math.cos(2*math.pi*i/(4*n)), (r if i % 4 < 2 else r*.78)*math.sin(2*math.pi*i/(4*n))) for i in range(4*n)]
    L.prisme(pts, ep, mat, base3(V3(c)-a*ep/2, u, v), True)
def renvoi_cames():
    X, Y = 862., 105.
    T = Lot('Transmission_cames')
    T.cyl((846, 281, 452), (846, Y, 452), 5, 'acier', 7); T.cyl((846, Y, 452), (X, Y, 452), 5, 'acier', 7)
    T.cyl((X, Y, 232), (X, Y, 800), 6, 'acier_poli', 8)
    for k in range(3):
        z = NIV[k]+243
        T.cyl((796, Y, z), (X, Y, z), 3.6, 'acier', 6)
        for q in (-44, 40): T.boite(838, X+9, Y-7, 122, z+q, z+q+11, 'fonte')
    T.fin()
    for k in range(3):
        z = NIV[k]+243
        for nom, c, axe, m in (('H', (X-19, Y, z), (1, 0, 0), 'laiton'), ('V', (X, Y, z-18), (0, 0, 1), 'laiton_mat')):
            G = Lot('Couple_cames'); dents(G, c, axe, 26, 12, 9, m); anime(G.fin(), Matrix(), c, axe, 'tourne', .11 if nom == 'H' else -.11, nom=f'couple{nom}{k}')
renvoi_cames()
# conduites : la Veine arrive à l'ouest en pied, monte, et un piquage alimente chaque rang
R = Lot('Montantes'); R.tube(coudes([(-1200, 602, 110), (-792, 602, 110), (-792, 100, 110), (-772, 100, 110), (-772, 100, 1340), (-738, 100, 1340)], 16), 8, 'cuivre', 9)
for k in range(5): R.tube([(-772, 100, NIV[k]+260), (-745, 121, NIV[k]+260)], 3.2, 'cuivre', 7); R.rev([(6, -5), (6, 5)], (-760, 110, NIV[k]+260), (27, 21, 0), 'laiton', 8)
for z in (200, 470, 740, 1010, 1280): R.boite(-782, -759, 94, 122, z, z+7, 'fer_noir')
R.tube(coudes([(826, 110, 790), (836, 110, 790), (836, 110, 60), (850, 110, 60), (850, 300, 60)], 14), 6, 'cuivre', 8)
for z in (200, 470, 740): R.boite(826, 842, 100, 122, z, z+7, 'fer_noir')
R.fin()
volant((-900, 590, 110), (0,-1,0), 14); barre('Tige_vanne', (-900, 588, 110), (-900, 602, 110), 1.6, 'acier', 0, 6); plaque_id((-792, 93.4, 160), (0,-1,0), [('CAPILLAIRE 4-B', 4.4), ('4 bar, 144 °C', 3.2)], 40, 16)
descente(AG, -230, 0, H, graine=9); descente(AD, 275, 0, ZR, mat='cuivre', graine=10)

# =============================== le sol de l'impasse : tôles usées, caniveau, ce qu'on pose devant sa niche
S = Lot('Sol_impasse'); g = np.random.default_rng(29)
for y0 in range(20, 1240, 135):
    for x0, x1 in ((-260, -96), (-96, -16), (16, 118), (118, 260)):
        m = str(g.choice(['plaque_sol', 'plaque_sol', 'plaque_sol', 'fonte', 'tole_rouillee'], p=[.4, .2, .2, .12, .08]))
        S.boite(x0+.6, x1-.6, y0, y0+134, -2, .4+float(g.uniform(0, .4)), m, '-z')
S.boite(-260, 260, 20, 1246, -3, -1.6, 'bitume', '-z'); S.boite(-760, -260, 20, 122, -2, .3, 'plaque_sol', '-z'); S.boite(260, 840, 20, 122, -2, .3, 'plaque_sol', '-z')
S.boite(-16, 16, 20, 1240, -2, -.6, 'trou', '-z')
for y_ in np.arange(30, 1236, 21): S.boite(-16, 16, y_, y_+6, -1.4, 1.2, 'fonte', '-z')
for s_ in (-1, 1): S.boite(s_*16-2, s_*16+2, 20, 1240, -2, 1.4, 'fer_noir', '-z')
# tiroirs à limaille devant les niches, burettes, seaux, l'huile qui a coulé
for x, y, w in ((-236, 330, 34), (-232, 700, 30), (-238, 1010, 36), (236, 380, 30), (232, 905, 34), (-236, 1150, 30), (236, 1160, 32)):
    S.boite(x-20, x+20, y-w, y+w, 0, 22, 'tole', '-z'); S.boite(x-22, x+22, y-w-2, y+w+2, 22, 25, 'fer_noir'); S.boite(x-(23 if x > 0 else -20), x-(20 if x > 0 else -23), y-10, y+10, 10, 14, 'laiton')
for x, y in ((-214, 470), (214, 520), (-206, 880), (222, 1040)):
    S.rev([(11, 0), (13, 24), (13.6, 26), (12, 27)], (x, y, 0), UZ, str(g.choice(['fer_blanc', 'zinc', 'tole'])), 10, False); S.rev([(13.2, 22), (1, 27)], (x, y, 0), UZ, 'charbon', 8, False)
for x, y, r_ in ((-190, 290, 26), (60, 820, 40), (196, 645, 30), (-120, 1180, 33)): S.rev([(r_, 1.), (.5, 1.3)], (x, y, -.6), UZ, 'encre', 11, False)
S.fin()
# contre le mur ouest : tringle des jetons de rang, borne à huile commune, brasero
J = Lot('Jetons')
J.cyl((-252, 200, 128), (-252, 262, 128), 1.6, 'laiton', 8)
for y_ in (202, 260): J.boite(-262, -250, y_-2, y_+2, 124, 132, 'fer_noir')
for i in range(9): J.rev([(5, -.8), (5, .8)], (-252, 207+6.2*i+(i > 5)*6, 120.5), UY, 'fer_blanc' if i != 3 else 'laiton_mat', 10); J.cyl((-252, 207+6.2*i+(i > 5)*6, 124), (-252, 207+6.2*i+(i > 5)*6, 129), .5, 'fer_noir', 4, False)
J.rev([(20, 0), (18, 6), (7, 10), (6, 74), (16, 80), (17, 96), (6, 104)], (-228, 180, 0), UZ, 'fonte', 12); J.cyl((-228, 180, 88), (-206, 180, 84), 2.2, 'laiton', 8); J.cyl((-228, 180, 96), (-228, 180, 112), .8, 'fer_noir', 5); J.cyl((-236, 180, 112), (-220, 180, 112), 1.4, 'laiton', 6)
J.fin()
boite_col((-228, 180, 50), (40, 40, 100))
B_ = Lot('Brasero'); bx, by = 185, 1185
for a in range(3): t = a*2.094; B_.barreau((bx+26*math.cos(t), by+26*math.sin(t), 0), (bx+14*math.cos(t), by+14*math.sin(t), 36), 4, 4, 'fer_noir')
B_.rev([(14, 34), (24, 44), (27, 72), (29, 75), (25, 76), (22, 66)], (bx, by, 0), UZ, 'tole_rouillee', 12, False); B_.rev([(24.6, 66), (10, 72), (.5, 74)], (bx, by, 0), UZ, ('braise', .8), 9, False); B_.fin()
boite_col((bx, by, 40), (60, 60, 80)); vapeur((bx, by, 80), (0,0,1), .3, .15, .5, 'braises', .0); lampe((bx-10, by-20, 110), 30, (1., .42, .12), 4, groupe='logis')
applique(GA, xg[2]+72.5, 238, 'hublot', puissance=55, groupe='logis'); applique(DR, xd[5]-72.5, 238, 'hublot', puissance=55, groupe='logis')
affiche(GA, xg[4]+72.5, 130, 'aff_rayure', 36); affiche(DR, xd[1]-72.5, 148, 'cons_barillet_rue', 30)
vapeur((0, 640, 4), (0,0,1), .35, .5, .35, 'vapeur', .12); vapeur((-738, 118, 1346), (0,-1,0), .2, .12, .6, 'vapeur', .2); vapeur((1190+30, 365, 1090), (0,0,1), .8, .4, 1.4, 'vapeur', .1)
lampe((-60, 600, 250), 45, (1., .6, .28), 7, groupe='logis'); lampe((60, 700, 780), 55, (1., .6, .28), 8, groupe='logis')
# ancres de circulation
for i, (p, li) in enumerate([((0, 60, 0), 'c1,c4'), ((0, 400, 0), 'c0,c2'), ((0, 725, 0), 'c1,c3'), ((0, 1100, 0), 'c2'), ((-930, 140, 0), 'c0')]): ancre('chemin', p, id=f'c{i}', liens=li)
ancre('poste', (392, 60, 0), (1,0,0), metier='logeur')
for i in range(3): ancre('file', (392-70*(i+1), 60, 0), (1,0,0), rang=i)
ancre('assise', (228, 1100, 0), (-1,0,0))
for o in bpy.data.objects:
    if o.type == 'FONT': o.data.resolution_u = 1
exporter(dict(titre='Impasse du Tirant', resume="Cour en U aux murs de niches sur cinq rangs ; la niche 14 est celle du 0417", fiche='docs/ville/interieurs/alcove-du-0417.md'), taille=(2400, 1600, 1800))
