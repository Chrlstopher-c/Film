"""Atelier, mouvement. Un pivot = un axe réel de la machine. Tout maillage suit le premier pivot rencontré en remontant ses parents.
Mouvements longs : images clés sur les pivots, regroupées en cycles. Mouvements perpétuels : rotor, piston, oscillant (calculés par le jeu, jamais échantillonnés)."""
from base import *
CYCLES = {}; IPS = 24
def pivot(nom, p, parent=None, axe=None, x=None):
    """crée un axe de rotation en p. axe : direction de Z local (facultatif), x : direction de X local"""
    e = bpy.data.objects.new(nom, None); bpy.context.scene.collection.objects.link(e); e['os'] = 1; e.empty_display_size = 2; W = Matrix.Translation(V3(p)) if axe is None else (repere(p, axe) if x is None else base3(p, x, axe)); e.rotation_mode = 'XYZ'
    if parent is not None: bpy.context.view_layer.update(); e.parent = parent; e.matrix_parent_inverse = Matrix.Identity(4); e.matrix_local = parent.matrix_world.inverted()@W
    else: e.matrix_world = W
    bpy.context.view_layer.update(); e['repos'] = [list(r) for r in e.matrix_local]; return e
class pris:
    """with pris(pivot): tout ce qui est créé dans le bloc est attaché au pivot"""
    def __init__(s, p): s.p = p
    def __enter__(s): s.av = set(bpy.data.objects); return s.p
    def __exit__(s, *a): attacher(set(bpy.data.objects)-s.av, s.p)
def attacher(objs, p):
    if p is None: return
    bpy.context.view_layer.update()
    for o in (objs if isinstance(objs, (set, list, tuple)) else [objs]):
        if o is p or o.parent is not None: continue
        W = o.matrix_world.copy(); o.parent = p; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_local = p.matrix_world.inverted()@W
def _libre(o, genre, w, amp, phase, parent):
    bpy.context.view_layer.update(); e = pivot(o.name+'_axe', (0,0,0)); q, r = o.matrix_world.decompose()[:2]; e.matrix_world = Matrix.Translation(q)@r.to_matrix().to_4x4(); bpy.context.view_layer.update()
    if parent is not None: W = e.matrix_world.copy(); e.parent = parent; e.matrix_parent_inverse = Matrix.Identity(4); e.matrix_local = parent.matrix_world.inverted()@W
    bpy.context.view_layer.update(); W = o.matrix_world.copy(); o.parent = e; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_local = e.matrix_world.inverted()@W; e['libre'] = [genre, w, amp, phase]; return e
def rotor(o, tours, parent=None):
    """rotation perpétuelle autour de Z local de o, en tours/s à pleine cadence. Rend le pivot tournant : attacher(…, pivot) pour y ajouter des pièces"""
    return _libre(o, 1, tours, 0., 0., parent)
def piston(o, course, coups, phase=0., parent=None):
    """va-et-vient sinusoïdal le long de Z local : course totale en cm, coups par seconde, phase en tours"""
    return _libre(o, 2, coups, course/2, phase, parent)
def oscillant(o, angle, battements, phase=0., parent=None):
    """balancement autour de Z local : demi-angle en radians, battements par seconde"""
    return _libre(o, 3, battements, angle, phase, parent)
def viser(objs, pivot_a, a, pivot_b, b):
    """les pièces objs, attachées en a au pivot A, visent toujours le point b attaché au pivot B (vérins, bielles)"""
    bpy.context.view_layer.update(); d = V3(b)-V3(a); e = pivot('Visee', a, pivot_a, d); c = bpy.data.objects.new('Cible', None); bpy.context.scene.collection.objects.link(c); c.matrix_world = Matrix.Translation(V3(b)); bpy.context.view_layer.update(); attacher(c, pivot_b); k = e.constraints.new('DAMPED_TRACK'); k.target = c; k.track_axis = 'TRACK_Z'; bpy.context.view_layer.update(); attacher(objs, e); return e

# ---------------- cycles
def cycle(nom, duree, pose, boucle=True, avance=0.):
    """enregistre un cycle. pose(t) reçoit t de 0 à 1 et règle les pivots avec tourner() et placer(). avance : mètres parcourus par cycle (marche).
    Noms attendus par le jeu : repos, marche, travail, recharge, parle, peur, froid"""
    CYCLES[nom] = dict(duree=duree, pose=pose, boucle=boucle, avance=avance)
def neutre():
    for o in bpy.data.objects:
        if 'repos' in o and 'libre' not in o: o.matrix_local = Matrix([list(r) for r in o['repos']])
def tourner(p, x=0., y=0., z=0.):
    """rotation (degrés) autour des axes du pivot, à partir de sa pose de repos. Les axes sont ceux donnés à la création (monde si axe=None)"""
    p.matrix_local = Matrix([list(r) for r in p['repos']])@Matrix.Rotation(math.radians(z), 4, 'Z')@Matrix.Rotation(math.radians(y), 4, 'Y')@Matrix.Rotation(math.radians(x), 4, 'X')
def placer(p, dx=0., dy=0., dz=0., rx=0., ry=0., rz=0.):
    """translation (cm, axes du parent) puis rotation (degrés)"""
    p.matrix_local = Matrix.Translation((dx, dy, dz))@Matrix([list(r) for r in p['repos']])@Matrix.Rotation(math.radians(rz), 4, 'Z')@Matrix.Rotation(math.radians(ry), 4, 'Y')@Matrix.Rotation(math.radians(rx), 4, 'X')
onde = lambda t, k=1, ph=0.: math.sin(2*math.pi*(k*t+ph))
def cinematique2(a, but, l1, l2, pli=(0,-1,0)):
    """deux segments l1, l2 depuis a vers but, genou ou coude plié du côté pli. Rend la position du genou"""
    a, but, pli = V3(a), V3(but), V3(pli); d = but-a; L = min(max(d.length, abs(l1-l2)+1e-3), l1+l2-1e-3); d.normalize(); x = (l1*l1-l2*l2+L*L)/(2*L); h = math.sqrt(max(l1*l1-x*x, 0)); n = (pli-d*pli.dot(d)).normalized(); return a+d*x+n*h
def orienter(p, de0, vers0, de1, vers1):
    """tourne et place le pivot p pour que le segment (de0, vers0) de la pose de repos devienne (de1, vers1), en repère monde"""
    bpy.context.view_layer.update(); W0 = _repos_monde(p); q = (V3(vers0)-V3(de0)).rotation_difference(V3(vers1)-V3(de1)); W = Matrix.Translation(V3(de1))@q.to_matrix().to_4x4()@Matrix.Translation(-V3(de0))@W0; p.matrix_world = W; bpy.context.view_layer.update()
def _repos_monde(p):
    W = Matrix([list(r) for r in p['repos']]); q = p.parent
    while q is not None: W = (Matrix([list(r) for r in q['repos']]) if 'repos' in q else q.matrix_local)@W; q = q.parent
    return W
def patte(cuisse, tibia, pied, H, K, A, t, foulee, leve, appui=.62, pli=(0,-1,0), bassin=None, sol=0.):
    """une patte de marche complète pour l'instant t (0..1). H, K, A : hanche, genou, cheville au repos (monde). foulee, leve en cm. appui : part du cycle au sol.
    bassin : déplacement (dx,dy,dz) du bassin à cet instant. Le pied reste au sol sans glisser pendant l'appui"""
    H, K, A = V3(H), V3(K), V3(A); u = t % 1.; d = V3(bassin or (0,0,0))
    if u < appui: y = foulee*(u/appui-.5); z = 0.; r = 0.
    else: s = (u-appui)/(1-appui); y = foulee*(.5-lisse_(s)); z = leve*math.sin(math.pi*s)**.9; r = -18*math.sin(2*math.pi*s)
    A1 = A+V3((0, y, z)); H1 = H+d; K1 = cinematique2(H1, A1, (K-H).length, (A-K).length, pli); orienter(cuisse, H, K, H1, K1); orienter(tibia, K, A, K1, A1)
    if pied is not None: W = _repos_monde(pied); pied.matrix_world = Matrix.Translation(A1-A)@Matrix.Translation(A)@Matrix.Rotation(math.radians(r), 4, 'X')@Matrix.Translation(-A)@W; bpy.context.view_layer.update()
lisse_ = lambda x: x*x*(3-2*x)

# ---------------- points d'accroche lus par le jeu
def ancre(sorte, /, p, n=(0,-1,0), haut=UZ, parent=None, **info):
    """repère nommé pour le jeu. sorte : panneau, poignee, assise, file, main, regard, porte, prise_vapeur, prise_courant, interaction, chemin… info : données libres (texte, largeur, id…)"""
    e = bpy.data.objects.new('ANCRE_'+sorte, None); bpy.context.scene.collection.objects.link(e); e.matrix_world = base3(p, V3(haut).cross(V3(n)), n) if V3(haut).cross(V3(n)).length > 1e-3 else repere(p, n); e['ancre'] = sorte; e['info'] = json.dumps(info, ensure_ascii=False)
    if parent is not None: attacher(e, parent)
    return e
def panneau(id, p, n, largeur, haut=UZ, parent=None):
    """emplacement d'un texte de jeu/donnees/panneaux.json (id), largeur en cm ; le jeu le dessine"""
    return ancre('panneau', p, n, haut, parent, id=id, largeur=largeur*.01)
def lampe(p, puissance=60., couleur=(1.,.62,.26), portee=9., d=None, angle=180., parent=None, ombre=False, groupe='rue'):
    """source de lumière. puissance en candelas (ampoule de rue 60 à 150, foyer 300 à 1500), portee en mètres, d : direction d'un projecteur d'ouverture angle. groupe : rue, atelier, forge, logis, signal, secours"""
    return ancre('lampe', p, d or (0,0,-1), UY if d is None else UZ, parent, puissance=puissance, couleur=list(couleur), portee=portee, angle=angle if d else 360, ombre=ombre, groupe=groupe)
def vapeur(p, d=(0,0,1), debit=1., taille=.3, vitesse=1.5, genre='vapeur', rythme=0., parent=None):
    """émetteur. genre : vapeur, fumee, suie, etincelles, goutte, braises, chaleur. taille en m au départ, vitesse en m/s, rythme : bouffées par seconde (0 = continu)"""
    return ancre('emetteur', p, d, UY if abs(V3(d).normalized().z) > .9 else UZ, parent, genre=genre, debit=debit, taille=taille, vitesse=vitesse, rythme=rythme)
def collision(o, seul=False):
    """la pièce o arrête les corps. seul=True : volume invisible, uniquement pour les collisions"""
    o['col'] = 2 if seul else 1; return o
def boite_col(centre, dims, Mx=None): return collision(boite('COL', centre, dims, 'trou', 0.001, Mx), True)
def os_de(o):
    """pivot dont dépend l'objet"""
    p = o
    while p is not None:
        if 'os' in p: return p
        p = p.parent
    return None
