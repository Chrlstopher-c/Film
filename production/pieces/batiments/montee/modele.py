"""La Montée : charpente de fer ouverte, quatorze volées des pavés (z = 0) aux Presses (z = 2520).
Ombre chinoise : deux longues volées en Z sur 19 m, une tour de paliers à l'est (-X), le pylône des Deux ascenseurs au couchant (+X) coiffé de sa cabane à grande poulie,
un tablier haut jeté entre les deux sur une arche rivetée, et derrière la maison de chauffe à pignon.
Vapeur : chaudière de la maison -> conduite sur le dos de la gaine -> machine de la cabane -> cheminée d'échappement. Condensats : colonnes montantes sous les bancs tièdes -> citerne.
Effort : ascenseur -> poulie -> paliers -> pylône -> sol ; tablier -> arche et poteaux ; pluie : tablier -> descentes -> dauphins."""
import sys, os, math; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from machines import _jante, _palier; from export import exporter
demarrer('montee', 'structure')
rg = np.random.default_rng(417); pi = math.pi
H = 2520.; N = 14; HM = 180.; W = 300.; LA = 240.          # hauteur, volées, montée, course, profondeur d'un palier
YA, YB = 420., 680.                                          # axes des deux files
AV = pan((0, 0, 0))
RZ = lambda a: Matrix.Rotation(a, 4, 'Z')


def gc(pts, genre='tube', h=110., pas=150., col=True, main='laiton_mat'):
    """garde-corps léger : potelets carrés, main courante en laiton (ce qu'on touche), lisse, plinthe ou croix"""
    P = [V3(p) for p in pts]; L = Lot('GC')
    for a, b in zip(P, P[1:]):
        d = b-a; w = math.hypot(d.x, d.y); n = max(1, round(w/pas))
        for k in range(n+1):
            q = a.lerp(b, k/n); L.boite(q.x-1.7, q.x+1.7, q.y-1.7, q.y+1.7, q.z-2, q.z+h-3, 'fer_noir', '-z+z')
        L.barreau(a+UZ*(h-2), b+UZ*(h-2), 4.4, 4., main)
        if genre == 'croix':
            for k in range(n):
                p, q = a.lerp(b, k/n), a.lerp(b, (k+1)/n)
                L.barreau(p+UZ*12, q+UZ*(h-14), 1.2, 2.4, 'fer_noir', bouts=False); L.barreau(p+UZ*(h-14), q+UZ*12, 1.2, 2.4, 'fer_noir', bouts=False)
        else: L.barreau(a+UZ*(h*.52), b+UZ*(h*.52), 2., 2., 'fer_noir', bouts=False)
        if abs(d.z) < 1: L.barreau(a+UZ*6, b+UZ*6, .8, 9, 'fer_noir', bouts=False)
        if col:
            u = d/d.length; v = V3((-d.y, d.x, 0)).normalized()          # parois verticales même en pente : rien ne déborde au pied
            L.col(0, d.length, -3, 3, 0, h, Matrix(((u.x, v.x, 0, a.x), (u.y, v.y, 0, a.y), (u.z, v.z, 1, a.z), (0, 0, 0, 1))))
    L.fin()
def fut(p, h, r, mat='tole', joints=3):
    """cheminée de tôle légère : viroles, frettes de laiton, pavillon ouvert"""
    L = Lot('Fut', Matrix.Translation(V3(p)))
    L.rev([(r, 0), (r, h-r*2), (r*1.35, h-r*.9), (r*1.35, h), (r*.84, h), (r*.84, h-r*3)], (0, 0, 0), UZ, mat, 14, False); L.rev([(r*.86, h-r*3), (1, h-r*3+1)], (0, 0, 0), UZ, 'trou', 10, False)
    for z in np.linspace(h*.14, h-r*4, joints): L.rev([(r, z-6), (r*1.18, z-5), (r*1.18, z+5), (r, z+6)], (0, 0, 0), UZ, 'laiton_mat', 14, False)
    L.fin()
def poto(x, y, h, c=17., trappe=False, detail=0):
    """poteau-descente en caisson : platines, cornières, rivets sur la face rue"""
    a = c/2; L = Lot('Pot'); L.boite(x-a, x+a, y-a, y+a, 0, h, 'fer_noir', '-z+z')
    L.boite(x-c*.95, x+c*.95, y-c*.95, y+c*.95, 0, 4, 'fonte', '-z'); L.rev([(a*1.7, 4), (a*1.25, 22)], (x, y, 0), UZ, 'fonte', 4, False, T=Matrix.Translation((0, 0, 0)))
    L.boite(x-c*.95, x+c*.95, y-c*.95, y+c*.95, h-3, h, 'fer_noir')
    for z in np.arange(358, h-40, 360): L.boite(x-a-2, x+a+2, y-a-2, y+a+2, z-7, z+7, 'fer_noir'); L.rivets([(x+u*a*.6, y-a-2, z) for u in (-1, 1)], (0, -1, 0), 1.3, 'bronze' if detail else 'fer_noir', True)
    if detail: L.rivets([(x+u*a*.62, y-a, z) for u in (-1, 1) for z in np.arange(36, min(h-10, 300), 34)], (0, -1, 0), 1.3, 'fer_noir', True)
    if trappe: L.boite(x-a*.6, x+a*.6, y-a-2, y-a, 44, 68, 'laiton_mat', '+y'); L.cyl((x, y-a, 40), (x, y-a-9, 36), 1.4, 'laiton', 6)
    L.col(x-a, x+a, y-a, y+a, 0, h); L.fin()

# ====================================================== sol pavé (dans l'emprise)
L = Lot('Pavage'); L.boite(-1200, 1200, 0, 1980, -8, .2, 'pave', '-z', col=True)
L.boite(-1200, 1200, 0, 26, -2, 3.5, 'pierre', '-z')                                     # fil d'eau et bordure
for x in (-1085, 215, 1080): L.boite(x-22, x+22, 40, 84, .1, 1.2, 'fonte'); [L.boite(x-18+i*9, x-15+i*9, 44, 80, 1.1, 1.5, 'trou') for i in range(4)]   # bouches d'égout au pied des descentes
# deux ornières polies par les sabots jusqu'au pied de la première volée et jusqu'aux cages
for x0, y0, x1, y1 in ((-1080, 30, -1080, 420), (270, 30, 250, 960), (250, 960, 560, 1090)):
    for s in (-24, 24): d = V3((x1-x0, y1-y0, 0)).normalized(); o = V3((-d.y, d.x, 0))*s; L.barreau(V3((x0, y0, .5))+o, V3((x1, y1, .5))+o, 9, .5, 'acier')
L.fin()

# ====================================================== les quatorze volées et leurs paliers
def vol(i):
    """volée i (1..14) : (xdepart, sens, axe y, z bas)"""
    if i <= 4: return (-960+(i-1)*(W+LA), 1, YA, (i-1)*HM)
    if i <= 8: return (960-(i-5)*(W+LA), -1, YB, (i-1)*HM)
    k = i-9
    return (-960 if k % 2 == 0 else -660, 1 if k % 2 == 0 else -1, YA if k % 2 == 0 else YB, (i-1)*HM)
for i in range(1, N+1):
    x0, s, y, z = vol(i)
    Mx = Matrix.Translation((x0, y, z))@RZ(-s*pi/2); escalier(Mx, 240, 10, (18, 30), gc='')
    for u in (-121.5, 121.5): gc([Mx@V3((u, 6, 18)), Mx@V3((u, 298, 180))], pas=300)

def palier(x0, x1, y0, y1, z, rails, nom):
    """tablier de palier à collision débordant de 14 cm sur la rampe ; rails = listes de points"""
    plancher(x0, x1, y0, y1, z, pas=(130, 140), solives=True, col=False, graine=int(x0+z))
    L = Lot(nom); L.col(x0-13, x1+13, y0, y1, z-12, z)
    # ceinture rivetée sur les quatre rives
    L.trajet([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(-1.5, -26), (2.5, -26), (2.5, -23), (0, -23), (0, -2), (-1.5, -2), (-1.5, -26)], 'fer_noir', True)
    L.couture((x0+10, y0-.2, z-12), (x1-10, y0-.2, z-12), 34, 1.4, 'bronze' if z % 720 == 0 else 'fer_noir', (0, -1, 0), True)
    L.fin()
    for r in rails: gc([V3((p[0], p[1], z)) for p in r], pas=160)

PAL = []        # (n, x0, x1, y0, y1, z, genre)
for i in range(1, N+1):
    x0, s, y, z = vol(i); xe = x0+s*W; zt = i*HM
    a, b = sorted((xe, xe+s*LA))
    if i in (4, 8) or i >= 9:                      # palier tournant : les deux files
        PAL.append((i, a, b, 298, 802, zt, 'tournant', s))
    else: PAL.append((i, a, b, y-120, y+120, zt, 'droit', s))
for n, a, b, y0, y1, z, genre, s in PAL:
    if genre == 'droit':
        xm = (a+b)/2
        if y0 < 500:   # file de devant : le banc déborde sur la rue
            palier(a, b, y0, y1, z, [[(a+1, y0), (xm-108, y0), (xm-108, y0-62), (xm+108, y0-62), (xm+108, y0), (b-1, y0)], [(a+1, y1), (b-1, y1)]], 'Palier%d' % n)
            plancher(xm-108, xm+108, y0-62, y0+1, z, pas=(110, 70), solives=False, col=True)
            [console(pan((xm, y0, 0)), u, z-4, 60, essai=(n % 3 == 0)) for u in (-92, 92)]
        else:
            palier(a, b, y0, y1, z, [[(a+1, y0), (b-1, y0)], [(a+1, y1), (xm-108, y1), (xm-108, y1+62), (xm+108, y1+62), (xm+108, y1), (b-1, y1)]], 'Palier%d' % n)
            plancher(xm-108, xm+108, y1-1, y1+62, z, pas=(110, 70), solives=False, col=True)
            [console(pan((xm, y1, 0), (0, 1, 0)), u, z-4, 60, essai=False) for u in (-92, 92)]
    elif n < N:
        far = b if s > 0 else a
        palier(a, b, y0, y1, z, [[(a+2 if s < 0 else a, y0+1), (b if s < 0 else b-2, y0+1), (b if s < 0 else b-2, y1-1), (a, y1-1)] if s > 0 else [(b, y1-1), (a+2, y1-1), (a+2, y0+1), (b, y0+1)]], 'Palier%d' % n)
    else:                                          # arrivée aux Presses : -X ouvert sur le plancher voisin
        palier(a, b, y0, y1, z, [[(a+2, y0+1), (b, y0+1)]], 'Palier%d' % n)

# ====================================================== bancs tièdes (conduite de condensats sous l'assise)
def banc(cx, cy, z, d, riser=True):
    """banc de 170 cm centré en (cx, cy), dos opposé à la direction d (vers où l'on regarde)"""
    d = V3(d); t = V3((-d.y, d.x, 0)); M = base3((cx, cy, z), t, UZ); 
    if (M.to_3x3()@UY).dot(d) > 0: M = base3((cx, cy, z), -t, UZ)
    L = Lot('Banc', M)          # repère : X le long, -Y vers l'avant du banc
    for u in (-72, 72): L.boite(u-3, u+3, -20, 16, 0, 46, 'fonte', '-z'); L.boite(u-6, u+6, -22, 18, 0, 3, 'fonte', '-z'); L.barreau((u, 14, 46), (u, 22, 100), 5, 4, 'fonte', UY)
    for k in range(3): L.boite(-85, 85, -22+k*14, -11+k*14, 46, 49, 'fonte', '-z')
    for q in (76,): L.boite(-85, 85, 17+(q-60)*.14, 20+(q-60)*.14, q, q+9, 'peinture_verte')
    L.cyl((-100, -2, 28), (100, -2, 28), 9.5, 'laine_laitier', 8, False)
    for u in (-90, 36): L.cyl((u-2, -2, 28), (u+2, -2, 28), 10.3, 'fer_noir', 8)
    for u in (-100, 100): L.cyl((u-3, -2, 28), (u+3, -2, 28), 12, 'fonte', 8)
    for u in (-44, 40): L.boite(u-17, u+17, -20, 6, 49, 49.5, 'acier_poli', '-z')
    L.cyl((74, -12, 28), (74, -22, 28), 1.2, 'laiton', 6); L.rev([(3.6, -1), (3.6, 1)], (74, -23, 28), UY, 'laiton', 8)
    L.fin()
    for u in (-40, 38): ancre('assise', M@V3((u, -10, 50)), d, dossier=True, chaleur=35)

def montant_chaud(x, y, ztop, mat='cuivre'):
    """colonne montante des condensats : du sol au banc, colliers et purge"""
    L = Lot('Montant'); L.cyl((x, y, 2), (x, y, ztop+28), 3.6, mat, 7, False)
    for z in np.arange(40, ztop, 180): L.cyl((x, y, z), (x, y, z+5), 5.2, 'fer_noir', 7)
    L.cyl((x, y, 34), (x, y-13, 34), 2, 'laiton', 6); L.rev([(5.5, -.8), (5.5, .8)], (x, y-13, 34), UY, 'peinture_rouge', 8)
    L.fin()

for n, a, b, y0, y1, z, genre, s in PAL:
    if genre == 'droit':
        xm = (a+b)/2
        if y0 < 500: banc(xm, y0-32, z, (0, 1, 0)); montant_chaud(xm+95, y0-48, z-20)
        else: banc(xm, y1+32, z, (0, -1, 0)); montant_chaud(xm+95, y1+48, z-20)
    elif n < N:
        far = b if s > 0 else a
        banc(far-s*32, 550, z, (-s, 0, 0)); montant_chaud(far-s*10, 620 if s > 0 else 640, z-10)

# ====================================================== lampes à chaque volée : lanterne sur potelet au palier
def fanal(p, puissance=46., pote=True):
    p = V3(p); L = Lot('Fanal', Matrix.Translation(p))
    if pote: L.cyl((0, 0, -112), (0, 0, 98), 2., 'fer_noir', 6, False); L.boite(-4, 4, -4, 4, -116, -108, 'fonte'); L.tube([(0, 0, 90), (0, -12, 108), (0, -24, 108), (0, -26, 99)], 1.3, 'fer_noir', 5)
    o = V3((0, -26, 82)) if pote else V3((0, 0, 0))
    L.rev([(3, 19), (13, 14), (13.5, 12.5), (4, 13)], o, UZ, 'zinc', 6); L.rev([(7.5, -12.5), (8.5, 13.5)], o, UZ, 'verre_ambre', 6, False); L.rev([(9, -16), (8, -12), (3, -10)], o, UZ, 'laiton_mat', 6)
    L.rev([(1.6, -11.5), (3.6, -3), (.3, 8)], o, UZ, 'lampe', 4); [L.barreau(o+V3((9*math.cos(t), 9*math.sin(t), -13)), o+V3((9*math.cos(t), 9*math.sin(t), 13)), 1.2, 1.2, 'fer_noir', bouts=False) for t in (.8, 3.9)]
    L.fin(); lampe(p+o, puissance, portee=7.5, groupe='rue')
for n, a, b, y0, y1, z, genre, s in PAL:
    if genre == 'droit': fanal((b-10 if n % 2 else a+10, y0-4 if y0 < 500 else y1+4, z+112))
    elif n < N: far = b if s > 0 else a; fanal((far-s*8, 305 if n % 2 else 790, z+112))
    else: fanal((a+30, 296, z+112), 70.)

# ====================================================== ossature
# poteaux sous les paliers des deux longues volées
for n, a, b, y0, y1, z, genre, s in PAL:
    if genre == 'droit':
        xm = (a+b)/2
        for y in ((y0-8, y1+8) if y0 < 500 else (y0-8, y1+8)): poto(xm-60, y, z-24, 15, trappe=(y < 300 and n == 1))
# tour des paliers, à l'est : quatre files de poteaux montant jusqu'au tablier
for x in (-1190, -952, -668, -428):
    for y in (285, 815):
        poto(x, y, H-24, 18, trappe=(x == -1190 and y == 285), detail=1 if y == 285 else 0)
poto(-952, 550, 1420, 14); poto(-668, 550, H-26, 14); poto(968, 290, H-24, 20, detail=1, trappe=True); poto(968, 815, H-24, 20)
poto(952, 550, 700, 14); poto(1192, 290, 700, 15); poto(1192, 815, 700, 15); poto(-430, 1092, H-24, 16); poto(410, 1092, H-24, 16); poto(1188, 1092, H-24, 17, trappe=True); poto(1188, 1735, H-24, 17); poto(418, 285, H-24, 20, detail=1); poto(418, 815, H-24, 18)


# ====================================================== le poids : dés de brique sous les poteaux, bardages rapportés
def de(x, y, h=96., c=38.):
    a = c/2; L = Lot('De'); L.boite(x-a, x+a, y-a, y+a, 0, h, 'brique', '-z'); L.boite(x-a-4, x+a+4, y-a-4, y+a+4, h, h+9, 'pierre'); L.boite(x-a-3, x+a+3, y-a-3, y+a+3, 0, 9, 'pierre', '-z')
    L.boite(x-a*.66, x+a*.66, y-a*.66, y+a*.66, h+9, h+13, 'fonte'); 
    L.col(x-a, x+a, y-a, y+a, 0, h+9); L.fin()
for k, (x, y) in enumerate(((-1182, 285), (-952, 285), (-668, 285), (-428, 285), (-1182, 815), (-428, 815), (418, 285), (968, 290), (968, 815), (1180, 1092), (1180, 1735), (418, 815), (-430, 1092), (410, 1092))):
    de(x, y, 96 if y < 600 else 74, 40 if x < -400 or x > 900 else 34)

def bardage(a, b, z0, z1, mat='tole', pas=62., fen=None, graine=0):
    """pan de tôle ondulée rapportée entre deux poteaux, nervures, rivets, un panneau refait"""
    a, b = V3((*a, 0)), V3((*b, 0)); d = b-a; T = base3(a, d, UZ); W_ = d.length; L = Lot('Bardage', T); g = np.random.default_rng(graine+5)
    n = max(2, int(W_/pas)); p = W_/n
    for i in range(n):
        top = z1-g.uniform(0, 26); m = mat if i != int(g.integers(0, n)) else 'tole_rouillee'
        L.boite(i*p, (i+1)*p+2, -1.2, 1.2, z0+g.uniform(-6, 8), top, m); L.barreau((i*p+p*.5, -2, z0+8), (i*p+p*.5, -2, top-6), 4, 2, m, bouts=False)
    for z in (z0+26, z1-44): L.barreau((-4, -3, z), (W_+4, -3, z), 2, 6, 'fer_noir'); L.rivets([(q, -4, z) for q in np.linspace(8, W_-8, 9)], (0, -1, 0), 1.8, 'bronze', True)
    if fen:
        x, z = fen; L.boite(x-32, x+32, -5, -1, z-28, z+28, 'fonte'); L.boite(x-25, x+25, -5.6, -4.6, z-21, z+21, ('lueur', .35)); L.barreau((x, -6, z-21), (x, -6, z+21), 3, 1, 'fer_noir'); L.barreau((x-25, -6, z), (x+25, -6, z), 1, 3, 'fer_noir')
    L.fin()
# tour : pare-vent au dos et sur la venelle, posés à des niveaux différents
bardage((-952, 824), (-668, 824), 372, 660, 'tole', graine=1, fen=(140, 520)); bardage((-668, 824), (-428, 824), 1100, 1420, 'peinture_verte', graine=2)
bardage((-1190, 824), (-952, 824), 1800, 2130, 'tole', graine=3, fen=(120, 1980)); bardage((-1199, 808), (-1199, 292), 740, 1060, 'tole', graine=4, fen=(250, 900))
bardage((-1199, 800), (-1199, 550), 1830, 2040, 'tole_rouillee', graine=8)
# devant : un abri cloué par un porteur à mi-tour, et sa lucarne
bardage((-668, 278), (-428, 278), 1085, 1330, 'peinture_verte', graine=6, fen=(120, 1210))
# dos et flanc du pylône : la tôle des Deux, avec affiches et trappes
bardage((960, 1367), (690, 1367), 420, 700, 'tole', graine=7); bardage((690, 1367), (420, 1367), 1480, 1850, 'peinture_verte', graine=9, fen=(130, 1700))
bardage((967, 1100), (967, 1360), 372, 700, 'tole', graine=10)
affiche(pan((-548, 274, 0)), 0, 900, 'tarif_dette_coulee', 190, 'fonte', 7)
L = Lot('Fixe_affiche'); [L.boite(-668, -428, 271.6, 276, z-3, z+3, 'fer_noir') for z in (930, 1010)]; [L.boite(x-3, x+3, 268, 276, z-3, z+3, 'laiton_mat') for x in (-630, -466) for z in (930, 1010)]; L.fin()
affiche(pan((969, 1230, 0), (1, 0, 0)), 0, 440, 'tarif_journee', 190, 'fonte', 8)

# contreventements en croix (façade de la tour, dos, côtés)
def croix(a, b, z0, z1, r=1.5, mat='fer_noir'):
    L = Lot('Croix'); a, b = V3((*a, 0)), V3((*b, 0))
    for p, q in ((a+UZ*z0, b+UZ*z1), (b+UZ*z0, a+UZ*z1)): L.cyl(p, q, r, mat, 5, False)
    m = (a+b)/2+UZ*(z0+z1)/2; L.boite(m.x-7, m.x+7, m.y-7, m.y+7, m.z-7, m.z+7, 'bronze' if rg.random() < .2 else 'fer_noir')
    for p in (a+UZ*z0, a+UZ*z1, b+UZ*z0, b+UZ*z1): L.boite(p.x-9, p.x+9, p.y-3, p.y+3, p.z-10, p.z+10, 'fer_noir')
    L.fin()
def lisse(a, b, z, h=14.):
    L = Lot('Lisse'); L.barreau((a[0], a[1], z), (b[0], b[1], z), 7, h, 'fer_noir'); L.fin()
for y in (285, 815):
    for k in range(7):
        z0 = 30+k*360
        if y == 815 or k >= 3: croix((-1190, y), (-952, y), z0, z0+330)
        if k % 2 == 1 or k >= 4: croix((-668, y), (-428, y), z0, z0+330)
        lisse((-1190, y), (-428, y), z0+345)
for x in (-1190, -428):
    for k in range(7): croix((x, 285), (x, 815), 30+k*360, 360+k*360, 1.3) if (k+x < 0 and k % 2 == 0) or k >= 4 else None
for k in (0, 2, 4): croix((968, 815), (1188, 1092), 40+k*360, 370+k*360) if k else None
for k in range(1, 6): croix((-428, 815), (-428, 1092), 30+k*360, 360+k*360, 1.2) if k % 2 else None
# poutres diagonales rivetées qui portent les deux longues volées : le Z que l'on voit de loin
poutre_treillis((-760, 292, 15), (962, 292, 661), 40, 12, detail=0, pas=80)
poutre_treillis((962, 808, 661), (-958, 808, 1381), 40, 12, detail=0, pas=80)
for x, z in ((-540, 98), (0, 300), (540, 503)):
    L = Lot('Gousset'); L.boite(x-70, x-50, 284, 300, z-30, z+55, 'fer_noir'); L.rivets([(x-65+u*10, 284.2, z-18+v*18) for u in (0, 1) for v in range(4)], (0, -1, 0), 1.6, 'laiton_mat', True); L.fin()

# l'arche : sous le tablier, de la tour aux poteaux du couchant, devant et derrière
def arche(y):
    X = np.linspace(-428, 968, 13); z = lambda x: 1560+880*(1-((x-270)/698)**2)
    L = Lot('Arche')
    for a, b in zip(X, X[1:]):
        L.barreau((a, y, z(a)), (b, y, z(b)), 9, 13, 'fer_noir'); L.barreau((a, y, z(a)-62), (b, y, z(b)-62), 8, 10, 'fer_noir')
    for i, x in enumerate(X[1:-1]):
        L.barreau((x, y, z(x)-62), (x, y, H-22), 6, 6, 'fer_noir')
        L.boite(x-12, x+12, y-5, y+5, z(x)-70, z(x)-44, 'fer_noir'); L.rivets([(x+u, y-5, z(x)-58) for u in (-7, 7)], (0, -1, 0), 1.6, 'fer_noir', True)
    for i, (a, b) in enumerate(zip(X, X[1:])):
        L.barreau((a, y, z(a)-60 if i % 2 else z(a)), (b, y, z(b) if i % 2 else z(b)-60), 4, 4, 'fer_noir', bouts=False)
        if z(a) < H-150: L.barreau((a, y, z(a)), (b, y, H-22), 3, 3, 'fer_noir', bouts=False)
    L.fin()
arche(290); arche(815)

# ====================================================== le tablier haut (y = 25,2 m) : place d'arrivée
plancher(-420, 1200, 285, 1100, H, pas=(135, 205), col=True, solives=True, graine=3)
plancher(-1200, -420, 802, 1100, H, pas=(130, 150), col=True, solives=True, graine=4)
plancher(1048, 1200, 1100, 1750, H, pas=(152, 165), col=True, solives=True, graine=5)
for y in (290, 560, 815, 1088): poutre_i((-420, y, H-46), (1196, y, H-46), 34, 16, rivets_pas=60 if y == 290 else 0)
for y in (810, 1088): poutre_i((-1196, y, H-46), (-420, y, H-46), 30, 14)
for x in (-420, 420, 968, 1190): poutre_i((x, 285, H-44), (x, 1096, H-44), 30, 14)
poutre_i((1055, 1086, H-44), (1055, 1745, H-44), 26, 12); poutre_i((1190, 1086, H-44), (1190, 1745, H-44), 26, 12)
for y in (1420, 1738): poutre_i((1050, y, H-44), (1196, y, H-44), 24, 10)
# garde-corps : ouvert au -X (plancher des Presses) et à la passerelle large (x = 1200, y 1340..1700)
gc([(-418, 800, H), (-418, 290, H), (1196, 290, H), (1196, 1340, H)], genre='croix', pas=170)
gc([(1196, 1704, H), (1196, 1745, H), (1052, 1745, H), (1052, 1104, H), (1012, 1096, H)], genre='tube', pas=170)
gc([(-1194, 1096, H), (415, 1096, H)], genre='croix', pas=190)
gc([(-952, 806, H), (-424, 806, H)], genre='tube')
for p in ((1180, 1345), (1180, 1700)):   # piliers de tête de la passerelle large
    L = Lot('Butee'); x, y = p; L.boite(x-9, x+9, y-9, y+9, H-3, H+129, 'fonte'); L.rev([(9, 128), (12, 134), (2, 150)], (x, y, H), UZ, 'laiton_mat', 8, False); L.col(x-9, x+9, y-9, y+9, H, H+130); L.fin()
panneau('cons_plancher', (1182, 1700-10, H+92), (-1, 0, 0), 30)
# corbeaux sous la rive de rue et caisson d'horloge : le tablier avance sur la rue
for x in np.linspace(-380, 1150, 9):
    L = Lot('Corbeau'); L.boite(x-4, x+4, 236, 292, H-22, H-12, 'fonte'); L.barreau((x, 240, H-22), (x, 286, H-92), 5, 6, 'fonte', UY); L.barreau((x, 288, H-92), (x, 288, H-24), 6, 6, 'fonte', UY); L.fin()
L = Lot('Rive_rue'); L.boite(-425, 1200, 232, 240, H-28, H-4, 'fer_noir'); L.couture((-400, 231.6, H-10), (1180, 231.6, H-10), 44, 2, 'laiton_mat', (0, -1, 0), True); L.boite(-425, 1200, 236, 286, H-6, H-1, 'plaque_sol'); L.fin()
gc([(-422, 242, H), (-422, 288, H)], col=False)
horloge_tambours(pan((0, 236, 0)), 270, H-90, valeur=417, rangs=3, r=36, l=34, sail=20, puissance=70)
L = Lot('Attaches_horloge'); [L.boite(x-4, x+4, 232, 292, H-30, H-22, 'fer_noir') for x in (215, 325)]; L.fin()
banc(830, 340, H-1, (0, 1, 0)); banc(-230, 1060, H-1, (0, -1, 0))
fanal((-414, 300, H+112), 70.); fanal((1188, 320, H+112), 70.); fanal((-200, 1094, H+112), 60.)
# auvent de zinc cintré sur l'arrivée de la tour
L = Lot('Auvent_tour')
for x in (-1192, -952):
    for y in (292, 790): L.cyl((x, y, H), (x, y, H+255), 4.5, 'fonte', 8, False)
for x in (-1196, -948):
    A = [(x, 285+i*(515/8), H+255+70*math.sin(pi*i/8)) for i in range(9)]; [L.barreau(a, b, 6, 8, 'fer_noir') for a, b in zip(A, A[1:])]; L.barreau(A[0], A[-1], 4, 5, 'fer_noir'); [L.barreau(A[i], (x, A[i][1], H+255), 3, 3, 'fer_noir', bouts=False) for i in (2, 4, 6)]
for i in range(8):
    y0, y1 = 285+i*515/8, 285+(i+1)*515/8; z0, z1 = H+258+70*math.sin(pi*i/8), H+258+70*math.sin(pi*(i+1)/8)
    L.add('zinc' if i != 5 else 'tole_rouillee', [(-1215, y0, z0), (-930, y0, z0), (-930, y1, z1), (-1215, y1, z1)], [(0, 1, 2, 3), (3, 2, 1, 0)]); L.barreau((-1216, y0, z0+2), (-929, y0, z0+2), 3, 3, 'zinc', bouts=False)
L.fin()
ventilateur((-1070, 545, H+320), 30, 75, d=(0, -1, 0), tours=1.4)

# ====================================================== descentes d'eau du tablier
def descente_c(x, y, ztop, patte):
    L = Lot('Descente'); L.cyl((x, y, 28), (x, y, ztop), 6, 'zinc', 9, False); L.rev([(6, 0), (12, 22), (12, 30), (10, 30)], (x, y, ztop-4), UZ, 'zinc', 9, False)
    for z in np.arange(150, ztop-60, 330): L.cyl((x, y, z), (x, y, z+8), 8.4, 'fer_noir', 9); L.barreau((x, y, z+4), (x+patte[0], y+patte[1], z+4), 3, 5, 'fer_noir')
    L.cyl((x, y, 2), (x, y, 60), 9, 'fonte', 9); L.cyl((x, y, 22), (x, y-30, 8), 7, 'fonte', 9)
    z = 900+rg.uniform(0, 200); L.cyl((x, y, z), (x, y, z+170), 6.8, 'tole_rouillee', 9)
    L.fin()
descente_c(-1190, 262, H-30, (0, 23)); descente_c(1215-22, 262, H-30, (0, 28))
vapeur((-1190, 222, 8), (0, -1, -.3), .25, .08, .3, 'goutte', 1.2)

# ====================================================== le pylône des Deux : gaine ajourée 5,4 x 2,6 m
GX0, GXm, GX1, GY0, GY1 = 420., 690., 960., 1100., 1360.; HF = H+350.     # plancher de la cabane
L = Lot('Gaine')
for x in (GX0, GXm, GX1):
    for y in (GY0, GY1):
        L.boite(x-7, x+7, y-7, y+7, 0, HF, 'fer_noir', '-z'); L.boite(x-16, x+16, y-16, y+16, 0, 5, 'fonte', '-z'); [L.boulon((x+u*11, y+v*11, 5), UZ, 2.4) for u in (-1, 1) for v in (-1, 1)]
for k in range(1, 9):
    z = k*360.
    if z > HF: break
    L.barreau((GX0, GY1, z), (GX1, GY1, z), 8, 12, 'fer_noir'); L.barreau((GX0, GY0, z), (GX1, GY0, z), 8, 10, 'fer_noir')
    for x in (GX0, GXm, GX1): L.barreau((x, GY0, z), (x, GY1, z), 7, 8, 'fer_noir')
for k in range(8):
    z0, z1 = k*360.+6, min((k+1)*360., HF)-6
    for x in (GX0, GX1):
        for p, q in (((x, GY0, z0), (x, GY1, z1)), ((x, GY1, z0), (x, GY0, z1))): L.barreau(p, q, 2.6, 5, 'fer_noir', bouts=False)
    for a, b in ((GX0, GXm), (GXm, GX1)):
        for p, q in (((a, GY1, z0), (b, GY1, z1)), ((b, GY1, z0), (a, GY1, z1))): L.barreau(p, q, 2.6, 4, 'fer_noir', bouts=False)
    m = (z0+z1)/2; L.boite(GX0-5, GX0+5, 1222, 1238, m-8, m+8, 'fer_noir'); L.boite(GX1-5, GX1+5, 1222, 1238, m-8, m+8, 'fer_noir')
# guides en fer de 60 x 12 et câblette du parachute
for x in (GX0+9, GXm-9, GXm+9, GX1-9): L.boite(x-1, x+1, 1227, 1233, 0, HF, 'acier', '-z')
for x in (GX0+40, GX1-40): L.cyl((x, GY1-9, 4), (x, GY1-9, HF), .9, 'acier', 4, False)
# butoirs de fosse : ressorts et tampons
for c in (555., 825.):
    L.boite(c-70, c+70, 1215, 1245, 0, 12, 'fonte'); [L.rev([(12, 12), (15, 20), (8, 24)], (c+u, 1230, 0), UZ, 'fonte', 8) for u in (-48, 48)]
L.col(GX0-8, GX0+8, GY0, GY1, 0, HF); L.col(GX1-8, GX1+8, GY0, GY1, 0, HF); L.col(GX0, GX1, GY1-5, GY1+9, 0, HF); L.col(GXm-8, GXm+8, GY0-6, GY0+10, 0, 2600)
L.fin()
# tôles de fond : rapiéçages de travers, et plaques de fabricant
for x, z, m, g in ((470, 250, 'tole', 1), (740, 980, 'tole_rouillee', 2), (480, 1700, 'peinture_verte', 3), (800, 2180, 'tole', 4)):
    rapiecage(pan((0, GY1-1, 0)), x+60, z, 130, 105, m, g)
plaque_id((555, GY0-9, 320), (0, -1, 0), [('ASC-VI-0116', 4.2), ('PROPRIÉTÉ DE LA FONDERIE', 2.2), ('LES DEUX · 870 KG', 2.4)], 46, 20)
L = Lot('Linteau'); L.boite(GX0, GX1, GY0-9, GY0-5, 292, 342, 'peinture_noire'); [L.boite(x-2, x+2, GY0-10, GY0-8, 296, 338, 'laiton_mat') for x in (424, 956)]; L.fin()
panneau('cons_ascenseur_porte', (825, GY0-9.6, 317), (0, -1, 0), 210)
# ancres des cabines : les cages sont des pièces à part, toujours à l'opposé l'une de l'autre
for c, idc, bas in ((555., 'cage_a', True), (825., 'cage_b', False)):
    ancre('ascenseur', (c, 1230, 0), (0, -1, 0), id=idc, niveau='bas', depart=bas, largeur=250, profondeur=220, course=2520)
    ancre('ascenseur', (c, 1230, H), (0, -1, 0), id=idc, niveau='haut', depart=not bas, largeur=250, profondeur=220, course=2520)
for z in (0, H):
    ancre('interaction', (GXm, GY0-14, z+120), (0, -1, 0), action='appeler_ascenseur')
    L = Lot('Appel'); L.boite(GXm-9, GXm+9, GY0-13, GY0-6, z+104, z+138, 'laiton_mat'); L.cyl((GXm, GY0-13, z+121), (GXm, GY0-19, z+121), 4, 'laiton', 10); L.cyl((GXm, GY0-19, z+121), (GXm, GY0-21, z+121), 2.6, 'peinture_rouge', 8); L.fin()
# grilles accordéon repliées contre les montants, aux deux niveaux
L = Lot('Grilles')
for z in (0, H):
    for x0, s in ((GX0+8, 1), (GXm-8, -1), (GXm+8, 1), (GX1-8, -1)):
        for k in range(6): x = x0+s*k*5; L.boite(x-.8, x+.8, GY0-4, GY0-2, z+3, z+235, 'fer_noir', '-z'); L.barreau((x, GY0-3, z+8+k % 2*30), (x+s*5, GY0-3, z+228-k % 2*30), 1, 1.6, 'fer_noir', bouts=False)
        L.boite(min(x0, x0+s*28), max(x0, x0+s*28), GY0-5, GY0-1, z+232, z+238, 'laiton_mat')
L.fin()
# tarif aux deux niveaux
affiche(pan((0, GY0-7, 0)), 920, 118, 'tarif_ascenseur', 74, 'fonte', 2)

# ====================================================== la cabane de machinerie : poulie, machine, frein, contrepoids
L = Lot('Cabane_plancher')
for y0_, y1_ in ((1040, 1105), (1150, 1200), (1262, 1300), (1330, 1425)): L.boite(330, 1050, y0_, y1_, HF-5, HF, 'plaque_sol')
for x0_, x1_ in ((330, 540), (572, 808), (842, 1050)): L.boite(x0_, x1_, 1105, 1330, HF-5, HF, 'plaque_sol')
for y in (1046, 1110, 1350, 1418): L.boite(330, 1050, y-5, y+5, HF-24, HF-5, 'fer_noir')
for x in (336, 420, 690, 960, 1044): L.boite(x-5, x+5, 1040, 1425, HF-42, HF-24, 'fer_noir')
for x in (420, 960):
    for y, s in ((1100, -1), (1360, 1)): L.barreau((x, y, HF-150), (x, y+s*62, HF-44), 7, 9, 'fonte', UY); L.barreau((x, y, HF-160), (x, y, HF-40), 8, 8, 'fonte', UY)
for x, s in ((420, -1), (960, 1)):
    for y in (1100, 1360): L.barreau((x, y, HF-150), (x+s*84, y, HF-44), 7, 9, 'fonte')
L.couture((345, 1038, HF-14), (1035, 1038, HF-14), 40, 2, 'laiton_mat', (0, -1, 0), True)
# poteaux et parois à claire-voie
EH = HF+375
for x in (336, 1044):
    for y in (1046, 1418): L.boite(x-6, x+6, y-6, y+6, HF, EH, 'fer_noir', '-z')
for y in (1046, 1418): L.boite(336, 1044, y-5, y+5, EH-12, EH, 'fer_noir')
for x in (336, 1044): L.boite(x-5, x+5, 1046, 1418, EH-12, EH, 'fer_noir'); L.boite(x-2, x+2, 1046, 1418, HF+2, HF+105, 'tole'); L.boite(x-4, x+4, 1046, 1418, HF+105, HF+112, 'laiton_mat')
L.boite(336, 1044, 1418-2, 1418+2, HF+2, HF+150, 'tole')
for x in np.arange(380, 1040, 110): L.boite(x-2, x+2, 1420, 1423, HF+2, HF+150, 'fer_noir'); L.rivets([(x, 1423.2, HF+20+k*30) for k in range(5)], (0, 1, 0), 1.8, 'fer_noir', True)
for x in (336, 1044):
    for y in (1170, 1294): L.boite(x-3, x+3, y-3, y+3, HF+110, EH-12, 'fer_noir')
for x in (470, 910): L.boite(x-3, x+3, 1418-3, 1418+3, HF+150, EH-12, 'fer_noir')
# garde-corps de façade de la cabane
L.fin()
gc([(342, 1050, HF), (1038, 1050, HF)], h=95, pas=175, col=False)
# toit à deux pans, faîtage selon Y, pignon sur rue
L = Lot('Cabane_toit'); RH = EH+165
for s, x in ((1, 300), (-1, 1080)):
    a, b = V3((x, 0, EH-8)), V3((690, 0, RH))
    L.add('zinc', [(a.x, 1000, a.z), (b.x, 1000, b.z), (b.x, 1462, b.z), (a.x, 1462, a.z)], [(0, 1, 2, 3), (3, 2, 1, 0)])
    for k in range(9): y = 1004+k*57; L.barreau((a.x, y, a.z+2), (b.x, y, b.z+2), 3, 4, 'zinc', UZ, False)
    L.barreau((a.x, 1002, a.z), (b.x, 1002, b.z), 6, 14, 'fer_noir'); L.barreau((a.x, 1460, a.z), (b.x, 1460, b.z), 6, 14, 'fer_noir')
    for k in (.33, .66): L.rivets([(a.x+(b.x-a.x)*k, 999.5, a.z+(b.z-a.z)*k)], (0, -1, 0), 3, 'laiton_mat')
L.cyl((690, 994, RH+3), (690, 1468, RH+3), 8, 'zinc', 8)
for y in (1046, 1418): L.barreau((336, y, EH-6), (690, y, RH-8), 7, 8, 'fer_noir', UZ); L.barreau((1044, y, EH-6), (690, y, RH-8), 7, 8, 'fer_noir', UZ); L.barreau((690, y, EH-6), (690, y, RH-8), 6, 6, 'fer_noir', UY)
for x in (500, 880): L.barreau((690, 1046, EH), (x, 1046, EH+(RH-EH)*(1-abs(x-690)/354)-14), 5, 5, 'fer_noir', UY)
L.boite(678, 702, 1000, 1002, RH, RH+26, 'fer_noir'); L.rev([(2, 0), (9, 14), (1, 34)], (690, 1010, RH+8), UZ, 'laiton', 10)
L.col(330, 1050, 1040, 1425, HF-40, HF)
L.fin()
# --- la grande poulie : 2,7 m, deux gorges, axe selon Y
PZ = HF+170; PY = 1232.; PR = 135.; TOURS = 16/60
L = Lot('Poulie', Matrix.Translation((690, PY, PZ)))
_jante(L, (0, 0, 0), (0, 1, 0), PR+9, 30, 16, 'fonte', 40)
for dy in (-9, 9): L.rev([(PR+9.6, dy-4), (PR+9.6, dy+4)], (0, 0, 0), UY, 'acier_poli', 40, False)
for i in range(8):
    t = i*pi/4; u = V3((math.cos(t), 0, math.sin(t))); L.barreau(u*22, u*(PR-6), 15, 9, 'fonte', UY, False); L.boite(-6, 6, -16, -14, -6, 6, 'laiton_mat', T=Matrix.Translation(u*(PR-8)))
L.rev([(26, -20), (26, 20), (20, 24)], (0, 0, 0), UY, 'bronze', 16); L.rivets([(14*math.cos(i*pi/3), -24, 14*math.sin(i*pi/3)) for i in range(6)], (0, -1, 0), 3, 'acier')
anime(L.fin(), Matrix.Translation((690, PY, PZ)), (0, 0, 0), (0, 1, 0), 'tourne', TOURS, nom='poulie')
# --- câbles : la cage A est en bas, la cage B en haut
L = Lot('Cables')
for dy in (-9, 9):
    L.cyl((555, PY+dy, 262), (555, PY+dy, PZ), 1.4, 'acier', 5, False); L.cyl((825, PY+dy, H+262), (825, PY+dy, PZ), 1.4, 'acier', 5, False)
for x, z in ((555, 262), (825, H+262)): L.boite(x-14, x+14, PY-14, PY+14, z-8, z+8, 'bronze'); L.cyl((x, PY, z), (x, PY, z+30), 4, 'acier', 7)
L.fin()
# --- axe, paliers et chevalets
L = Lot('Chevalets')
L.cyl((690, 1118, PZ), (690, 1345, PZ), 8, 'acier_poli', 10)
for y in (1190, 1282):
    _palier(L, (690, y, PZ), (0, 1, 0), 10, 30)
    for s in (-1, 1): L.barreau((690+s*100, y, HF), (690+s*14, y, PZ-20), 11, 9, 'fonte', UY); L.barreau((690+s*50, y, HF), (690+s*50, y, HF+68), 7, 6, 'fonte', UY)
    L.boite(640, 740, y-6, y+6, HF+58, HF+68, 'fonte')
L.fin()
# --- treuil : z 12/48 puis 14/35, module 20 mm ; la dernière roue est sur l'arbre de la poulie
R0 = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))        # local : X = X, Y = Z, Z = -Y
A0 = V3((690-60, 1150, PZ-49)); Mg = Matrix.Translation(A0)@R0
axes, wf = train('Treuil', Mg, [(2., 12, 48, 0.), (2., 14, 35, 90.)], TOURS*10, ep=12, pas_z=17)
L = Lot('Treuil_bati')
for p, r in ((A0, 8), (A0+V3((60, 0, 0)), 8)):
    for y in (1122, 1196): _palier(L, (p.x, y, p.z), (0, 1, 0), 6, 14); L.barreau((p.x, y, HF), (p.x, y, p.z-12), 12, 9, 'fonte', UY)
    L.cyl((p.x, 1112, p.z), (p.x, 1204, p.z), 4, 'acier_poli', 8)
L.fin()
# --- machine à deux cylindres, à gauche, manivelles calées à 90°
for k, (yc, ph) in enumerate(((1118, 0.), (1205, .25))):
    L = Lot('Cylindre%d' % k); z = PZ-49
    L.rev([(21, 0), (21, 8), (17, 10), (17, 86), (21, 88), (21, 96)], (372, yc, z), UX, 'fonte', 12); L.rev([(17.6, 26), (17.6, 34)], (372, yc, z), UX, 'laiton_mat', 12, False); L.rev([(17.6, 62), (17.6, 70)], (372, yc, z), UX, 'laiton_mat', 12, False)
    L.boite(385, 455, yc-10, yc+10, z+16, z+34, 'fonte'); L.cyl((395, yc, z+34), (395, yc, z+52), 3, 'laiton', 7); L.rev([(7, 0), (7, 3)], (395, yc, z+52), UZ, 'peinture_rouge', 9)
    for x in (384, 456): L.barreau((x, yc, HF), (x, yc, z-18), 14, 10, 'fonte', UY)
    for u in (-1, 1): L.boite(466, 560, yc+u*9-2, yc+u*9+2, z-4, z+4, 'acier')
    L.fin()
    L = Lot('Piston%d' % k); L.cyl((462, yc, z), (540, yc, z), 3.4, 'acier_poli', 8); L.boite(532, 552, yc-7, yc+7, z-7, z+7, 'bronze'); L.barreau((548, yc, z), (628, yc, z), 6, 4, 'acier', UY); L.cyl((628, yc-5, z), (628, yc+5, z), 7, 'bronze', 9)
    anime(L.fin(), Matrix(), (548, yc, z), (1, 0, 0), 'glisse', TOURS*10, 12, ph, nom='piston%d' % k)
    cr = Lot('Manivelle%d' % k); cr.rev([(19, -3), (19, 3)], (630, yc, z), UY, 'fonte', 14); cr.cyl((630, yc-8, z+12), (630, yc+8, z+12), 4, 'acier', 7); cr.boite(624, 636, yc-4, yc+4, z-18, z-10, 'fonte')
    anime(cr.fin(), Matrix(), (630, yc, z), (0, 1, 0), 'tourne', TOURS*10, nom='manivelle%d' % k)
# arbre de manivelle
L = Lot('Arbre_manivelle'); L.cyl((630, 1105, PZ-49), (630, 1220, PZ-49), 4.5, 'acier_poli', 9); L.fin()
# --- frein à sangle : tambour sur l'arbre lent, contrepoids de fonte au bout du levier
L = Lot('Frein'); L.rev([(40, 0), (40, 24), (30, 26)], (690, 1296, PZ), UY, 'fonte', 20); L.rev([(42.5, 4), (42.5, 20)], (690, 1296, PZ), UY, 'acier', 20, False)
for t in np.linspace(.4, 2.7, 7): L.boite(-5, 5, -8, 8, -3, 3, 'bronze', T=Matrix.Translation((690+43*math.cos(t), 1308, PZ+43*math.sin(t)))@Matrix.Rotation(-t+pi/2, 4, 'Y'))
L.barreau((650, 1308, PZ-26), (922, 1308, PZ-70), 8, 6, 'fer_noir', UY); L.boite(885, 955, 1290, 1326, PZ-130, PZ-72, 'fonte'); L.cyl((920, 1308, PZ-74), (920, 1308, PZ-66), 3, 'acier', 6); L.barreau((654, 1308, HF), (654, 1308, PZ-24), 8, 8, 'fonte', UY)
[L.boite(884, 956, 1289, 1327, PZ-122+k*18, PZ-119+k*18, 'fer_noir') for k in range(3)]; L.cyl((770, 1308, HF), (770, 1308, PZ-46), 7, 'laiton_mat', 10); L.cyl((770, 1308, HF+20), (770, 1308, PZ-38), 3, 'acier_poli', 8)
L.fin()
# --- régulateur à boules
L = Lot('Regulateur'); L.boite(974, 994, 1130, 1150, HF, HF+90, 'fonte'); L.cyl((984, 1140, HF+90), (984, 1140, HF+180), 3, 'acier', 8); L.fin()
L = Lot('Boules'); L.cyl((984, 1140, HF+172), (984, 1140, HF+180), 7, 'laiton', 8)
for s in (-1, 1): L.barreau((984, 1140, HF+174), (984+s*30, 1140, HF+132), 3, 3, 'acier', UY); L.rev([(2, -11), (10, -5), (10, 5), (2, 11)], (984+s*30, 1140, HF+128), UZ, 'laiton', 10)
anime(L.fin(), Matrix(), (984, 1140, HF+150), (0, 0, 1), 'tourne', 1.5, nom='boules')
# --- cheminée d'échappement de la machine et son panache
L = Lot('Echap'); L.cyl((372, 1205, PZ-49), (372, 1205, PZ+40), 9, 'tole', 9); L.cyl((372, 1205, PZ+40), (372, 1355, PZ+40), 9, 'tole', 9); L.cyl((372, 1118, PZ-49), (372, 1205, PZ-49), 7, 'tole', 9); L.fin()
fut((372, 1355, PZ+28), 440, 17, 'tole', 2)
vapeur((372, 1355, PZ+475), (0, 0, 1), 1.4, .45, 2.4, 'vapeur', .5)
vapeur((372, 1100, PZ-60), (-1, -.3, -.4), .35, .15, 1., 'vapeur', .9)
fanal((500, 1070, EH-46), 90., False); L = Lot('Susp'); L.cyl((500, 1070, EH-30), (500, 1070, EH-10), 1, 'fer_noir', 5); L.barreau((500, 1046, EH-8), (500, 1074, EH-8), 3, 3, 'fer_noir'); L.fin()
ancre('interaction', (900, 1060, HF+100), (0, 1, 0), action='graisser_poulie')
# --- contrepoids de tension, à l'air libre sur la face de la chaussée
L = Lot('Guides_cp')
for y in (1176, 1286): L.boite(1012, 1018, y-3, y+3, 1180, HF, 'acier'); [L.boite(960, 1018, y-2, y+2, z-4, z+4, 'fer_noir') for z in np.arange(1220, HF, 330)]
L.cyl((1002, 1231, 1400), (1002, 1231, HF+100), 1.2, 'acier', 5, False); L.rev([(26, -4), (26, 4)], (1002, 1231, HF+100), UX, 'fonte', 16); L.barreau((990, 1231, HF), (990, 1231, HF+100), 8, 8, 'fonte', UY); L.boite(988, 1004, 1226, 1236, HF+96, HF+104, 'fonte')
L.fin()
L = Lot('Contrepoids')
for k in range(7): z = 1740+k*34; L.boite(975, 1036, 1180, 1282, z, z+30, ('fonte', 'peinture_rouge', 'fonte', 'tole_rouillee', 'fonte', 'peinture_rouge', 'fonte')[k]); L.rivets([(1036.5, 1210, z+15), (1036.5, 1252, z+15)], (1, 0, 0), 2.6, 'acier', True)
L.boite(990, 1014, 1179, 1283, 1726, 1740, 'fer_noir'); L.boite(990, 1014, 1179, 1283, 1976, 1990, 'fer_noir'); L.cyl((1002, 1231, 1990), (1002, 1231, 2020), 5, 'bronze', 8)
anime(L.fin(), Matrix(), (1002, 1231, 1860), (0, 0, 1), 'glisse', .018, 420, nom='contrepoids')

# ====================================================== la maison de chauffe : pignon sur la cour, chaudière et péage
MX0, MX1, MY0, MY1, MH = -1180., -200., 1180., 1960., 360.
h_ = halle(pan((0, MY0, 0)), (MX0+MX1)/2, MX1-MX0, MY1-MY0, MH, fleche=180, genre='pignon', murs='gda', style='presses', lanterneau=True, graine=7, allumee=.6, detail=0)
FM = pan(((MX0+MX1)/2, MY0, 0)); w = MX1-MX0
bp = baie_porte(-250, 'P3', genre='arc'); bg = baie(70, 100, 250, 170, 'arc'); bf = baie(360, 140, 110, 150, 'cintre')
mur(FM, w, MH, [bp, bg, bf], 'brique', 36, interieur='brique_vernissee', arcs='refractaire', linteau='fer')
porte(FM, bp, 'ouverte', 'peinture_verte', matricule='0417-M', ouverture=1., graine=2)
fenetre(FM, bg, (5, 3), allumee=0., fond=False, graine=3); fenetre(FM, bf, (3, 4), allumee=.9, graine=4)
soubassement(FM, w, 70, 7, 'pierre', [bp], onglets='gd')
plancher(MX0+36, MX1-36, MY0+2, MY1-36, 1.5, pas=(150, 180), solives=False, col=False)
# enseigne et guichet
L = Lot('Tablette', FM); L.boite(-60, 200, -26, 2, 92, 100, 'zinc'); L.boite(-60, 200, -28, -25, 90, 101, 'laiton'); [L.barreau((x, 0, 56), (x, -22, 92), 3, 4, 'fer_noir', UY) for x in (-40, 180)]; L.boite(36, 96, -24, -6, 100, 101, 'acier_poli'); L.fin()
affiche(FM, -110, 160, 'tarif_cle', 34, 'fonte', 3)
affiche(FM, 245, 205, 'cons_soupape', 76, 'fonte', 5)
ancre('interaction', FM@V3((70, -40, 110)), (0, -1, 0), action='payer_montee')
ancre('poste', FM@V3((70, 100, 2)), (0, -1, 0), metier='peagiste')
boite_livrets(FM, 400, 128); compteur(FM, -385, 150, .55, graine=6); applique(FM, -395, 275, 'abat', 60, 6)
for k, x in enumerate((-300, -200)): ancre('file', (x+200-w/2+(MX0+MX1)/2+w/2-120, MY0-90-k*0, 0), (0, 1, 0), rang=k)
# comptoir intérieur derrière le guichet, chaudière à foyer, charbon
comptoir(pan(((MX0+MX1)/2, MY0+74, 0)), 70, 240, 100, 44, 'zinc', graine=2)
CX, CY = -870., 1600.
L = Lot('Chaudiere')
L.rev([(110, 0), (112, 16), (100, 20), (100, 240), (104, 246), (96, 268), (60, 298), (16, 310)], (CX, CY, 0), UZ, 'tole', 20)
for z in (48, 118, 188, 236): L.rev([(101.5, -4), (101.5, 4)], (CX, CY, z), UZ, 'fer_noir', 20, False); L.rivets([(CX+102*math.cos(t), CY+102*math.sin(t), z+12) for t in np.linspace(-pi, pi, 26)[:-1]], (0, -1, 0), 1.8, 'fer_noir', True)
L.bosse(CX-42, CX+42, 34, 110, 6, 'fonte', 2, CY-100); L.boite(CX-30, CX+30, CY-107.5, CY-106, 46, 92, 'braise'); [L.boite(x-2, x+2, CY-110, CY-108, 44, 94, 'fer_noir') for x in np.linspace(CX-28, CX+28, 6)]
L.boite(CX-56, CX+56, CY-138, CY-100, 0, 8, 'fonte'); L.col(CX-108, CX+108, CY-108, CY+108, 0, 300); L.fin()
L = Lot('Piquage'); L.cyl((CX+50, CY-106, 165), (CX+50, CY-80, 165), 4, 'laiton', 8); L.fin()
cadran(base3((CX+50, CY-97.5, 165), UX, -UY), 15, 16, 12, 9.5, animer=(.05, .7))
volant((CX-58, CY-112, 165), (0, -1, 0), 13, tige=40)
lampe((CX, CY-150, 70), 220, (1., .42, .12), 6., groupe='atelier'); vapeur((CX, CY-112, 70), (0, -1, .4), .15, .08, .4, 'braises', 0.)
depot(CX+130, CX+300, 1760, 1915, 1.5, 55, 'cendre', 3)
L = Lot('Charbon'); [L.boite(-8, 8, -7, 7, 0, 11, 'charbon', T=Matrix.Translation((rg.uniform(CX+140, CX+290), rg.uniform(1770, 1900), rg.uniform(1, 9)))@Matrix.Rotation(rg.uniform(0, 3), 4, 'Z')@Matrix.Rotation(rg.uniform(-.5, .5), 4, 'X')) for i in range(40)]; L.barreau((CX+150, 1720, 4), (CX+140, 1850, 14), 4, 4, 'acier', UX); L.boite(CX+135, CX+165, 1700, 1725, 2, 6, 'acier'); L.fin()
rayonnage(pan((-330, MY1-40, 0)), 0, 200, 210, 4, 40, graine=8)
poutre_i((MX0-2, 1500, 340), (MX1+2, 1500, 340), 14, 10)
suspension((-480, 1500, 341), 90, 130, 8, 'atelier')
ancre('poste', (CX, CY-175, 2), (0, 1, 0), metier='chauffeur')
ancre('chemin', (-930, MY0-60, 0), id='porte_maison', liens='maison,seuil', charge=600); ancre('chemin', (-930, 1420, 2), id='maison', liens='porte_maison', charge=600)
# conduite de vapeur : chaudière -> mur est -> dos de la gaine -> cabane
pts = [(CX, CY, 305), (CX, CY, 410), (CX, 1840, 410), (-200, 1840, 410), (380, 1840, 410), (380, 1390, 410), (380, 1390, HF-90), (380, 1205, HF-90), (380, 1205, PZ-30)]
conduite(pts, 9, 'laine_laitier', ecrous=False, coude=28)
L = Lot('Frettes')
for z in np.arange(520, HF-140, 240): L.cyl((380, 1390, z), (380, 1390, z+7), 10.6, 'fer_noir', 10); L.barreau((386, 1390, z+3), (420, 1362, z+3), 4, 5, 'fer_noir')
for x in np.arange(-760, 330, 150): L.cyl((x, 1840, 410), (x+6, 1840, 410), 10.6, 'fer_noir', 10)
for x in (-100, 180, 360): L.cyl((x, 1840, 0), (x, 1840, 402), 5, 'fer_noir', 7); L.boite(x-14, x+14, 1826, 1854, 0, 4, 'fonte')
L.fin()
for z in (1190, 2040): bride((380, 1390, z), (0, 0, 1), 9, n=8)
volant((380, 1366, 470), (0, -1, 0), 17, tige=20)
vapeur((380, 1390, 1500), (-1, .2, 0), .5, .12, 1.1, 'vapeur', .35)
# cheminée de chauffe : souche de brique, fût de tôle fretté, haubans, capuchon
souche((-90, 1880, 0), 120, 100, 520, conduits=1, mitres='poterie', graine=4, fumee=0, detail=0)
fut((-90, 1880, 520), 2760, 36, 'tole', 7)
L = Lot('Haubans'); [L.cyl((-90, 1880, 2600), p, .8, 'acier', 4, False) for p in ((-428, 1092, H-60), (-200, 1900, 545), (380, 1390, 2300))]; L.fin()
vapeur((-90, 1880, 3290), (0, 0, 1), 1.1, .5, 1.6, 'fumee', 0.)

# ====================================================== citerne des condensats, sur le dos de la cour
citerne((760, 1730, 0), 135, 210, 340, 'tole', graine=5)
conduite([(555, 1360, 24), (555, 1580, 24), (700, 1680, 24), (700, 1680, 340)], 6, 'cuivre', coude=20)
conduite([(-1150, 262, 24), (-1150, 248, 24), (-1150, 262, 60)], 3, 'cuivre', ecrous=False)
L = Lot('Collecteur'); L.cyl((-540, 232, 14), (640, 232, 14), 5, 'cuivre', 7); [L.boite(x-8, x+8, 224, 240, 0, 11, 'fonte', '-z') for x in range(-520, 640, 190)]; [L.cyl((x, 232, 14), (x+8, 232, 14), 7, 'fer_noir', 7) for x in range(-500, 640, 190)]; L.fin()
vapeur((760, 1600, 330), (0, -1, -.6), .2, .06, .3, 'goutte', .8)
banc(1040, 1900, 0, (0, -1, 0)); 

# ====================================================== à hauteur d'yeux : péage, seuils, pied des volées
# guérite de péage sous la première volée, tôle rivetée et toit de travers
L = Lot('Guerite'); gx0, gx1, gy0, gy1 = -860., -640., 60., 225.
for x in (gx0, gx1):
    for y in (gy0, gy1): L.boite(x-4, x+4, y-4, y+4, 0, 232, 'fer_noir', '-z')
L.boite(gx0, gx1, gy0-1.5, gy0+1.5, 0, 108, 'peinture_verte'); L.boite(gx0-1.5, gx0+1.5, gy0, gy1, 0, 232, 'tole'); L.boite(gx1-1.5, gx1+1.5, gy0, gy1, 0, 108, 'peinture_verte')
L.boite(gx0, gx1, gy1-1.5, gy1+1.5, 0, 232, 'tole'); L.boite(gx0-8, gx1+8, gy0-24, gy0-1, 108, 114, 'zinc'); L.boite(gx0-8, gx1+8, gy0-26, gy0-23, 104, 115, 'laiton')
L.boite(gx0, gx1, gy0-1, gy0+1, 196, 232, 'peinture_noire'); [L.boite(x-1, x+1, gy0-1, gy0+1, 106, 197, 'laiton_mat') for x in np.linspace(gx0+28, gx1-28, 6)]
L.boite(gx0+6, gx1-6, gy1-3, gy1-1, 120, 190, ('lueur', .5))
L.add('tole_rouillee', [(gx0-18, gy0-34, 236), (gx1+18, gy0-34, 228), (gx1+18, gy1+12, 252), (gx0-18, gy1+12, 260)], [(0, 1, 2, 3), (3, 2, 1, 0)])
for k in range(8): x = gx0-14+k*(gx1-gx0+30)/8; L.barreau((x, gy0-33, 237-k*1.1), (x, gy1+12, 261-k*1.1), 4, 2.4, 'tole_rouillee', UZ, False)
for x in (gx0, gx1): L.couture((x, gy0-3.8, 12), (x, gy0-3.8, 100), 22, 1.6, 'bronze', (0, -1, 0), True)
L.col(gx0-5, gx1+5, gy0-4, gy1+4, 0, 250); L.fin()
panneau('tarif_tampon', (-750, gy0-2.6, 56), (0, -1, 0), 64)
panneau('cons_je_monte', (-750, gy0-2.6, 214), (0, -1, 0), 170)
fanal((-668, gy0-20, 214), 60., False); L = Lot('Bras_lampe'); L.cyl((-668, gy0-20, 230), (-668, gy0-20, 242), 1.5, 'fer_noir', 5); L.fin()
ancre('interaction', (-750, gy0-44, 108), (0, -1, 0), action='payer_montee')
ancre('poste', (-750, 160, 0), (0, -1, 0), metier='peagiste')
# tourniquet à trois bras, à côté du pied (passage libre de 150)
L = Lot('Portillon', Matrix.Translation((-35, 0, 0))); L.boite(-958, -942, 258, 274, 0, 108, 'fonte', '-z'); L.rev([(9, 0), (11, 6), (5, 16)], (-950, 266, 108), UZ, 'laiton_mat', 10); L.boite(-966, -934, 250, 282, 0, 4, 'fonte', '-z'); L.col(-958, -942, 258, 274, 0, 108); L.fin()
L = Lot('Bras_tourni', Matrix.Translation((-35, 0, 0))); [L.barreau((-950, 266, 96), (-950+56*math.cos(t), 266+56*math.sin(t), 96), 3.4, 3.4, 'laiton') for t in (.5, 2.6, 4.7)]; L.fin()
compteur(pan((-1190, 277, 0)), 0, 150, .35, graine=9)
# poteau indicateur et plaque de pied de volée
L = Lot('Borne_pied'); L.boite(-1188, -1182, 232, 238, 0, 232, 'fonte', '-z'); L.boite(-1196, -1100, 228, 232, 186, 232, 'peinture_noire'); L.rev([(5, 232), (8, 240), (1, 252)], (-1185, 235, 0), UZ, 'laiton', 10); L.col(-1190, -1180, 230, 240, 0, 232); L.fin()
grille_huit('1→14', base3((-1148, 228.4, 209), UX, UZ), pas=4., r=.6, mat='bronze', plaque=None)
plaque_id((-1185, 232.3, 150), (0, -1, 0), [('MONTÉE 4-07', 3), ('140 MARCHES · 600 KG', 1.9)], 34, 14)
# fermeture à claire-voie du dessous de la première volée, réserve à balais et seaux
grille_barreaux((-810, 300, 42), 290, 80, 17, 1.2)
L = Lot('Dessous'); L.col(-955, -665, 297, 303, 0, 82); L.fin()
L = Lot('Seaux'); 
for x, y, r in ((-740, 360, 17), (-700, 420, 15), (-690, 350, 13)): L.rev([(r*.8, 0), (r, r*1.8), (r*.93, r*1.8), (r*.74, 3)], (x, y, 0), UZ, 'tole_rouillee' if r == 15 else 'tole', 11, False); L.tube([(x-r*.96, y, r*1.7), (x, y, r*2.6), (x+r*.96, y, r*1.7)], .6, 'fer_noir', 4)
L.barreau((-790, 340, 4), (-800, 300, 130), 3.5, 3.5, 'acier'); L.boite(-815, -765, 330, 350, 0, 6, 'mailles'); L.fin()
# chasse-roues, bornes et banc de la rue
for x in (-1165, 1165): chasse_roue((x, 250 if x != -520 else 175, 0))
banc(560, 190, 0, (0, -1, 0)); banc(880, 196, 0, (0, -1, 0)); montant_chaud(664, 208, 8)
reverbere((60, 120, 0), 430, (0, -1, 0), puissance=130, portee=12)
# coffret à fusibles et tubes sur la jambe du pylône, côté chaussée
fusibles(pan((1188, 1085, 0)), 0, 110, (3, 2), graine=3)
affiche(pan((968, 281.5, 0)), 0, 150, 'cons_cable_110', 22, None, 2)
affiche(pan((418, 278, 0)), 0, 160, 'cons_tete_chaude', 30, None, 4)
# suie et cendre en tas aux pieds
for k, (a, b, c, d) in enumerate(((-1190, -1100, 700, 800), (990, 1180, 1140, 1250), (-190, -40, 1760, 1950))): depot(a, b, c, d, .2, 10, 'cendre', k)

# pied du pylône : le peseur des Deux sur son cadran d'émail, la file et le bidon du liftier
L = Lot('Peseur'); L.boite(GXm-13, GXm+13, GY0-18, GY0-7, 150, 182, 'fonte'); L.boite(GXm-4, GXm+4, GY0-12, GY0-6, 182, 200, 'fer_noir'); L.fin()
cadran(base3((GXm, GY0-16.5, 168), UX, -UY), 13, 1200, 870, 410, animer=(.02, 1.1))
for x in (555, 825): plancher(x-80, x+80, GY0-62, GY0-12, 1.6, pas=(80, 50), solives=False, col=False, graine=int(x))
gc([(465, 1010, 0), (465, 940, 0)], h=100, pas=70); gc([(925, 1010, 0), (925, 940, 0)], h=100, pas=70)
for k in range(3): ancre('file', (690, 1000-k*95, 0), (0, 1, 0), rang=k)
L = Lot('Bidon'); L.rev([(13, 0), (13, 34), (10, 40), (3, 42), (3, 48)], (990, 1060, 0), UZ, 'tole_rouillee', 10); L.tube([(990, 1060, 46), (1010, 1052, 56), (1022, 1046, 50)], 1.2, 'laiton', 5); L.fin()
L = Lot('Banc_porteurs'); L.boite(1000, 1150, 1060, 1090, 42, 48, 'fonte'); [L.boite(x-4, x+4, 1064, 1086, 0, 42, 'fonte', '-z') for x in (1012, 1138)]; L.boite(1030, 1090, 1062, 1088, 48, 48.6, 'acier_poli', '-z'); L.col(1000, 1150, 1060, 1090, 0, 48); L.fin()
ancre('assise', (1060, 1072, 50), (0, -1, 0))

# ====================================================== la machine du sol : grand volant, cylindre et pompe à condensats
# vapeur de la chaudière -> cylindre -> bielle et volant -> pompe qui renvoie les condensats des bancs à la maison ; purge en tête, garde-corps pour le graisseur
VX, VY, VZ, VR, VT = -60., 720., 250., 230., .3
L = Lot('Fosse'); L.boite(-300, 340, 652, 812, .1, 1.4, 'plaque_sol', '-z'); L.boite(VX-236, VX+236, 697, 743, 1.3, 2.2, 'trou', '-z')
for y in (690, 754): L.boite(VX-90, VX+90, y-14, y+14, 0, 34, 'brique', '-z'); L.boite(VX-94, VX+94, y-17, y+17, 34, 44, 'pierre')
L.boite(190, 335, 650, 688, 0, 200, 'brique', '-z'); L.boite(184, 339, 646, 692, 200, 214, 'pierre'); L.fin()
L = Lot('Paliers_volant')
for y in (690, 754):
    for u in (-72, 72): L.barreau((VX+u, y, 44), (VX+u*.18, y, VZ-16), 18, 14, 'fonte', UY)
    L.barreau((VX-46, y, 120), (VX+46, y, 120), 8, 10, 'fonte', UY); _palier(L, (VX, y, VZ), (0, 1, 0), 13, 30)
L.cyl((VX, 656, VZ), (VX, 786, VZ), 11, 'acier_poli', 12); L.fin()
L = Lot('Grand_volant', Matrix.Translation((VX, VY, VZ)))
_jante(L, (0, 0, 0), (0, 1, 0), VR, 34, 30, 'fonte', 32)
L.rev([(VR-24, -18), (VR-30, -18), (VR-30, -16)], (0, 0, 0), UY, 'laiton_mat', 32, False)
for i in range(6):
    t = i*pi/3+.2; u = V3((math.cos(t), 0, math.sin(t))); L.barreau(u*30, u*(VR-28), 24, 16, 'peinture_rouge', UY, False)
    L.boite(-9, 9, -20, -17, -9, 9, 'laiton_mat', T=Matrix.Translation(u*(VR-14)))
L.rev([(40, -26), (40, 26), (30, 30)], (0, 0, 0), UY, 'bronze', 14); L.rivets([(24*math.cos(i*pi/3), -31, 24*math.sin(i*pi/3)) for i in range(6)], (0, -1, 0), 4.5, 'acier')
anime(L.fin(), Matrix.Translation((VX, VY, VZ)), (0, 0, 0), (0, 1, 0), 'tourne', VT, nom='volant_sol')
L = Lot('Manivelle_sol'); L.rev([(56, -5), (56, 5)], (VX, 668, VZ), UY, 'fonte', 18); L.cyl((VX+40, 650, VZ), (VX+40, 668, VZ), 7, 'bronze', 8)
anime(L.fin(), Matrix(), (VX, 668, VZ), (0, 1, 0), 'tourne', VT, nom='manivelle_sol')
L = Lot('Bielle_sol'); L.barreau((VX+40, 655, VZ), (200, 668, VZ), 14, 9, 'acier', UY); L.boite(120, 146, 652, 684, VZ-15, VZ+15, 'bronze'); L.cyl((140, 668, VZ), (232, 668, VZ), 7, 'acier_poli', 8)
anime(L.fin(), Matrix(), (140, 668, VZ), (1, 0, 0), 'glisse', VT, 38, nom='bielle_sol')
L = Lot('Cylindre_sol')
L.rev([(38, 0), (38, 10), (31, 13), (31, 92), (38, 95), (38, 105)], (218, 668, VZ), UX, 'tole', 16)
for x in (245, 272, 299): L.rev([(32.4, -5), (32.4, 5)], (x, 668, VZ), UX, 'laiton_mat', 16, False)
L.boite(228, 312, 652, 684, VZ-38, VZ-28, 'fonte'); L.boite(228, 312, 652, 684, 214, VZ-32, 'fonte')
L.cyl((270, 668, VZ+30), (270, 668, VZ+62), 4, 'laiton', 8); L.rev([(12, 0), (12, 5)], (270, 668, VZ+62), UZ, 'peinture_rouge', 10)
L.col(184, 339, 646, 692, 0, 290); L.fin()
L = Lot('Pompe_condensats')
L.rev([(30, 0), (30, 12), (22, 16), (22, 190), (28, 194), (28, 210), (8, 232)], (-278, 755, 0), UZ, 'cuivre', 14)
for z in (60, 130): L.rev([(21.8, -4), (23.5, -3), (23.5, 3), (21.8, 4)], (-278, 755, z), UZ, 'fer_noir', 14, False)
L.boite(-300, -256, 730, 780, 0, 8, 'fonte'); L.barreau((VX-38, 772, VZ), (-278, 772, 205), 9, 6, 'acier', UY); L.col(-300, -256, 735, 780, 0, 215); L.fin()
L = Lot('Volant_col'); L.col(VX-232, VX+232, 700, 786, 0, VZ+232); L.fin()
gc([(-300, 650, 0), (178, 650, 0)], h=105, pas=120)
gc([(-306, 650, 0), (-306, 812, 0), (338, 812, 0), (338, 696, 0)], h=105, pas=150)
conduite([(300, 1840, 410), (300, 668, 410), (300, 668, VZ+30)], 8, 'laine_laitier', ecrous=False, coude=24)
conduite([(-278, 755, 228), (-278, 755, 430), (-278, 1180, 430)], 7, 'cuivre', ecrous=False, coude=24)
L = Lot('Purge_sol'); L.cyl((232, 668, VZ+30), (232, 668, 640), 7, 'tole', 8, False); L.rev([(7, 0), (13, 10), (13, 18)], (232, 668, 636), UZ, 'fer_noir', 8, False); L.fin()
vapeur((232, 668, 660), (0, 0, 1), .8, .3, 1.2, 'vapeur', .6); vapeur((210, 655, VZ-30), (-.6, -.6, -.3), .25, .1, .5, 'vapeur', 1.1)
ancre('interaction', (90, 630, 110), (0, 1, 0), action='graisser_poulie')

# ====================================================== la roue des Deux : en façade de la cabane, on la voit de toute la rue
RY, RR = 998., 252.
L = Lot('Roue_des_Deux', Matrix.Translation((690, RY, PZ)))
_jante(L, (0, 0, 0), (0, 1, 0), RR, 28, 24, 'fonte', 36)
L.rev([(RR-18, -15.5), (RR-30, -15.5), (RR-30, -12)], (0, 0, 0), UY, 'laiton', 36, False)
for i in range(8):
    t = i*pi/4; u = V3((math.cos(t), 0, math.sin(t)))
    for q in (-.09, .09): L.barreau(V3((math.cos(t+q*3), 0, math.sin(t+q*3)))*28, u*(RR-22), 11, 9, 'peinture_rouge', UY, False)
    L.boite(-8, 8, -17, -14, -8, 8, 'laiton', T=Matrix.Translation(u*(RR-12)))
L.rev([(38, -22), (38, 20), (30, 26)], (0, 0, 0), UY, 'bronze', 14); L.rivets([(22*math.cos(i*pi/3), -23, 22*math.sin(i*pi/3)) for i in range(6)], (0, -1, 0), 4.5, 'laiton')
anime(L.fin(), Matrix.Translation((690, RY, PZ)), (0, 0, 0), (0, 1, 0), 'tourne', TOURS, nom='roue_des_deux')
L = Lot('Chevalet_roue'); L.cyl((690, 970, PZ), (690, 1120, PZ), 9, 'acier_poli', 10); _palier(L, (690, 1030, PZ), (0, 1, 0), 10, 26)
for s in (-1, 1): L.barreau((690+s*120, 1046, HF-30), (690+s*14, 1030, PZ-18), 16, 12, 'fonte', UY)
L.barreau((690, 1046, HF-30), (690, 1030, PZ-18), 12, 12, 'fonte', UX); L.fin()

# ====================================================== gare haute : verrière sur l'arrivée, cuve d'eau sur pattes, guichet
verriere_halle(-420, 170, 818, 1086, H+310, fleche=125, pas=200, lanterneau=True, allumee=.7, graine=11, detail=0)
L = Lot('Colonnes_gare')
for x in (-412, -125, 162):
    for y in (826, 1078):
        L.rev([(14, 0), (14, 18), (8, 30), (7, 280), (13, 296), (13, 312)], (x, y, H), UZ, 'fonte', 8, False); L.col(x-9, x+9, y-9, y+9, H, H+300)
        L.barreau((x, y, H+230), (x+(60 if x < 0 else -60), y, H+296), 6, 6, 'fonte', UY)
L.boite(-420, 170, 1072, 1086, H+292, H+312, 'fer_noir'); L.boite(-420, 170, 818, 832, H+292, H+312, 'fer_noir'); L.fin()
L = Lot('Guichet_haut'); L.boite(-60, 90, 1000, 1070, H-9, H+105, 'peinture_verte'); L.boite(-66, 96, 992, 1004, H+102, H+112, 'laiton_mat'); L.boite(-60, 90, 1040, 1070, H+100, H+233, 'tole'); L.boite(-40, 70, 1036, 1040, H+125, H+185, ('lueur', .6)); L.boite(-70, 100, 992, 1074, H+230, H+242, 'zinc'); L.col(-60, 90, 1000, 1070, H, H+240); L.fin()
CUX, CUY = -250., 420.
L = Lot('Cuve_haute')
for u in (-82, 82):
    for v in (-82, 82): L.barreau((CUX+u, CUY+v, H-4), (CUX+u*.82, CUY+v*.82, H+330), 13, 13, 'fer_noir'); L.col(CUX+u-9, CUX+u+9, CUY+v-9, CUY+v+9, H, H+300)
for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
    L.barreau((CUX+a[0]*79, CUY+a[1]*79, H+236), (CUX+b[0]*79, CUY+b[1]*79, H+236), 7, 9, 'fer_noir')
    L.barreau((CUX+a[0]*78, CUY+a[1]*78, H+236), (CUX+b[0]*70, CUY+b[1]*70, H+322), 4, 4, 'fer_noir', bouts=False)
L.rev([(1, 322), (112, 330), (112, 560), (122, 566), (10, 650), (1, 652)], (CUX, CUY, H), UZ, 'tole', 18, False)
for z in (356, 420, 500, 550): L.rev([(113, z-5), (116, z), (113, z+5)], (CUX, CUY, H), UZ, 'fer_noir', 18, False)
L.rev([(110, 561), (124, 566), (105, 572)], (CUX, CUY, H), UZ, 'laiton_mat', 18, False); L.cyl((CUX, CUY, H+650), (CUX, CUY, H+720), 3, 'laiton', 6)
L.boite(CUX-28, CUX+28, CUY-117, CUY-110, H+420, H+492, 'peinture_rouge'); L.cyl((CUX+60, CUY-97, H+340), (CUX+60, CUY-97, H+540), 2.5, 'laiton', 6)
L.cyl((CUX, CUY, H), (CUX, CUY, H+326), 8, 'zinc', 9, False); L.fin()

# ====================================================== le porche des Deux : piliers de brique et fronton riveté devant les cages
L = Lot('Porche_cages')
for x0, x1 in ((352, 408), (968, 1010)):
    L.boite(x0-6, x1+6, 1056, 1124, 0, 40, 'pierre', '-z'); L.boite(x0, x1, 1062, 1118, 40, 350, 'brique'); L.boite(x0-7, x1+7, 1055, 1125, 350, 372, 'pierre')
    L.rev([(14, 372), (20, 390), (3, 412)], ((x0+x1)/2, 1090, 0), UZ, 'laiton_mat', 8, False); L.col(x0, x1, 1062, 1118, 0, 372)
arc = [(x, 352+128*max(0, 1-((x-690)/300)**2)**.5) for x in np.linspace(390, 990, 13)]
for (a, za), (b, zb) in zip(arc, arc[1:]):
    L.barreau((a, 1082, za), (b, 1082, zb), 18, 16, 'fonte', UY)
    L.add('peinture_noire', [(a, 1086, 345), (b, 1086, 345), (b, 1086, zb), (a, 1086, za)], [(0, 1, 2, 3), (3, 2, 1, 0)])
L.barreau((390, 1080, 348), (990, 1080, 348), 14, 16, 'laiton_mat', UY)
L.rivets([(x, 1074.3, z) for x, z in arc[1:-1]], (0, -1, 0), 3.4, 'laiton', True); L.fin()
fanal((380, 1062, 424), 80., False); fanal((989, 1062, 424), 80., False)

# ====================================================== le porche des volées : on entre dans la Montée par un arc de brique
L = Lot('Porche_volees')
for x0, x1 in ((-1188, -1146), (-930, -888)):
    L.boite(x0-5, x1+5, 243, 301, 0, 36, 'pierre', '-z'); L.boite(x0, x1, 248, 296, 36, 262, 'brique'); L.boite(x0-6, x1+6, 242, 302, 262, 282, 'pierre')
    L.col(x0, x1, 248, 296, 0, 282)
arc = [(x, 282+86*max(0, 1-((x+1038)/150)**2)**.5) for x in np.linspace(-1176, -900, 11)]
for (a, za), (b, zb) in zip(arc, arc[1:]):
    L.barreau((a, 272, za), (b, 272, zb), 34, 24, 'brique', UY)
    L.add('peinture_noire', [(a, 268, 280), (b, 268, 280), (b, 268, zb), (a, 268, za)], [(0, 1, 2, 3), (3, 2, 1, 0)])
L.barreau((-1180, 266, 278), (-896, 266, 278), 10, 12, 'fer_noir', UY); L.boite(-1052, -1024, 252, 290, 362, 396, 'pierre'); L.fin()
L = Lot('Fond_plaques'); L.boite(-1102, -974, 263, 269, 296, 344, 'email_blanc'); L.boite(584, 796, 1081, 1087, 392, 440, 'email_blanc'); L.fin()
texte('1 → 14', base3((-1038, 262.75, 320), UX, -UY), 34, 'encre', .3); texte('LES DEUX', base3((690, 1080.75, 416), UX, -UY), 36, 'encre', .3)
fanal((-1167, 236, 226), 60., False); fanal((-909, 236, 226), 60., False)
L = Lot('Susp_porches')
for x in (-1167, -909): L.barreau((x, 236, 244), (x, 250, 244), 3, 3, 'fer_noir')
for x in (380, 989): L.cyl((x, 1062, 370), (x, 1062, 412), 2.5, 'fer_noir', 6)
L.fin()

# ====================================================== chemins : ancres de circulation
ancre('chemin', (-1080, 20, 0), id='sol_av', liens='sol,m0', charge=600); ancre('chemin', (420, 20, 0), id='sol', liens='sol_av,sol_fond,seuil_a', charge=600)
ancre('chemin', (540, 300, 0), id='sol_fond', liens='sol,cage_bas', charge=600); ancre('chemin', (-380, 660, 0), id='seuil_a', liens='sol,seuil', charge=600); ancre('chemin', (-580, 860, 0), id='seuil', liens='seuil_a,porte_maison', charge=600)
ancre('chemin', (-1080, YA, 0), id='m0', liens='sol_av,m1', charge=600); ancre('chemin', (560, 1040, 0), id='cage_bas', liens='sol_fond', charge=600)
for n, a, b, y0, y1, z, genre, s in PAL:
    ancre('chemin', ((a+b)/2, (y0+y1)/2 if genre == 'droit' else 550, z), id='m%d' % n, liens='m%d,%s' % (n-1, 'm%d' % (n+1) if n < N else 'haut_e,haut_est'), charge=600)
ancre('chemin', (-1080, 950, H), id='haut_est', liens='m14,haut_e', charge=600); ancre('chemin', (-300, 950, H), id='haut_e', liens='haut_est,haut_g', charge=600); ancre('chemin', (240, 950, H), id='haut_g', liens='haut_e,haut_place', charge=600)
ancre('chemin', (400, 700, H), id='haut_place', liens='haut_g,haut_cage,haut_w', charge=600); ancre('chemin', (690, 1010, H), id='haut_cage', liens='haut_place', charge=600)
ancre('chemin', (1124, 1000, H), id='haut_w', liens='haut_place,haut_pont', charge=600); ancre('chemin', (1140, 1520, H), id='haut_pont', liens='haut_w', charge=600)

exporter(dict(titre='La Montée', resume='Charpente ouverte de sept niveaux, des pavés aux Presses : quatorze volées, paliers à bancs tièdes, les Deux ascenseurs et leur grande poulie', fiche='docs/ville/transports/ascenseurs-et-funiculaires.md', hauteur_tablier=2520), taille=(2400, 1980, 0), tolerer=('Fusibles_tole', 'Graduation'))
