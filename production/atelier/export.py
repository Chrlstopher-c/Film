"""Atelier, sortie vers le jeu : fusionne les pièces, calcule normales, usure, occultation et cycles, contrôle, écrit un fichier brut."""
from base import *
import anim, ctypes, subprocess, struct, time
G = np.array([[.01,0,0,0], [0,0,.01,0], [0,-.01,0,0], [0,0,0,1]]); Gi = np.linalg.inv(G)
BUDGET = dict(heros=260000, creature=62000, objet=9000, menuaille=6500, vehicule=90000, batiment=130000, structure=110000, colosse=210000)
def _so():
    s = os.environ.get('ATELIER_TMP', '/tmp/atelier')+'/ao.so'
    if not os.path.exists(s) or os.path.getmtime(s) < os.path.getmtime(ICI+'/ao.c'): os.makedirs(os.path.dirname(s), exist_ok=True); t = f'{s}.{os.getpid()}'; subprocess.run(['gcc','-O3','-march=x86-64-v3','-fopenmp','-shared','-fPIC','-o',t,ICI+'/ao.c','-lm'], check=True); os.replace(t, s)
    return ctypes.CDLL(s)
def _collecte():
    """toutes les faces de la scène au repos, en cm monde"""
    dg = bpy.context.evaluated_depsgraph_get(); P = []; pol_n = []; pol_v = []; pol_o = []; pol_m = []; UVc = []; loc = []; objs = []; nv = 0; cols = []
    for o in bpy.context.scene.objects:
        if o.type not in ('MESH', 'CURVE', 'FONT', 'SURFACE'): continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
        if not len(me.polygons): bpy.data.meshes.remove(me); continue
        W = np.array(o.matrix_world); v = np.empty(len(me.vertices)*3, 'f4'); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); w = v@W[:3,:3].T+W[:3,3]; n = np.empty(len(me.polygons), 'i4'); me.polygons.foreach_get('loop_total', n); li = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', li); mi = np.empty(len(me.polygons), 'i4'); me.polygons.foreach_get('material_index', mi)
        if np.linalg.det(W[:3,:3]) < 0: s = np.r_[0, np.cumsum(n)]; li = np.concatenate([li[a:b][::-1] for a, b in zip(s, s[1:])])
        if o.get('col'):
            me.calc_loop_triangles(); t = np.empty(len(me.loop_triangles)*3, 'i4'); me.loop_triangles.foreach_get('vertices', t); cols.append(w[t].reshape(-1, 9))
            if o['col'] == 2: bpy.data.meshes.remove(me); continue
        mats = [m.get('jeu', m.name) if m else 'tole' for m in me.materials] or ['tole']; k = len(objs); objs.append(o); P.append(w); pol_n.append(n); pol_v.append(li+nv); pol_o.append(np.full(len(n), k, 'i4')); pol_m.append(np.array([NOMS_MATIERES.index(mats[min(i, len(mats)-1)]) if mats[min(i, len(mats)-1)] in NOMS_MATIERES else -1 for i in range(max(len(mats), 1))])[np.minimum(mi, len(mats)-1)])
        ec = np.linalg.norm(W[:3,:3], axis=0); loc.append((v*ec)[li]*.01); uv = me.uv_layers.get('UV'); q = np.full((len(li), 2), np.nan, 'f4')
        if uv: a = np.empty(len(li)*2, 'f4'); uv.data.foreach_get('uv', a); q = a.reshape(-1, 2)
        UVc.append(q); nv += len(w); bpy.data.meshes.remove(me)
    return dict(P=np.concatenate(P), n=np.concatenate(pol_n), v=np.concatenate(pol_v), o=np.concatenate(pol_o), m=np.concatenate(pol_m), uv=np.concatenate(UVc), loc=np.concatenate(loc), objs=objs, cols=np.concatenate(cols) if cols else np.zeros((0, 9)))
def _recentrer(uv, mat, fl, deb):
    """le .bin borne les UV à ±32 m : une facette qui dépasse est ramenée près de zéro d'un nombre entier de répétitions de sa matière. Les autres ne bougent pas.
    Une facette de plus de 64 m reste bornée ; le jeu la reprojette à plat"""
    mn = np.minimum.reduceat(uv, deb, 0); mx = np.maximum.reduceat(uv, deb, 0); trop = np.maximum(np.abs(mn), np.abs(mx)) > 31.8
    if not trop.any(): return uv
    T = np.array([m['taille_m'] for m in MATIERES], 'f8')[mat[deb]][:,None]
    # 13 répétitions quand la place le permet : la seconde couche du jeu (échelle 0,31) retombe alors presque juste d'une facette à l'autre
    pas = np.where(13*T/2+(mx-mn)/2 <= 31.9, 13*T, T); dec = np.where(trop, np.round((mn+mx)/2/pas)*pas, 0.)
    return (uv-dec[fl]).astype(uv.dtype)
def _uniques(A):
    """np.unique par ligne, rapide"""
    A = np.ascontiguousarray(A); v = A.view(np.dtype((np.void, A.dtype.itemsize*A.shape[1]))).ravel(); _, i, inv = np.unique(v, return_index=True, return_inverse=True); return i, inv.ravel()
def exporter(fiche=None, genre=None, ao_dist=None, dossier=None, au_sol=True, taille=None, heros=False, tolerer=()):
    """dernier appel d'un modele.py. fiche : dict libre (titre, espece, metier…) recopié pour le jeu. taille=(l, p, h) cm attendues. au_sol=False pour ce qui vole, pend ou s'accroche"""
    t0 = time.time(); genre = genre or R['genre']; nom = R['nom']; anim.neutre(); bpy.context.view_layer.update()
    if R['mode'] == 'film': bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath((dossier or '.')+f'/{nom}.blend'), compress=True); return
    C = _collecte(); objs = C['objs']; pb = []; av = []; P = C['P']; nl = C['n']; deb = np.r_[0, np.cumsum(nl)[:-1]]; fl = np.repeat(np.arange(len(nl)), nl)
    if (C['m'] < 0).any(): pb.append('matière hors liste : '+', '.join(sorted({objs[i].name+' ('+','.join(m.name for m in objs[i].data.materials if m)+')' for i in np.unique(C['o'][C['m'] < 0])})[:6])); C['m'] = np.maximum(C['m'], 0)
    # soudure par pièce, normales de polygones (Newell)
    key = np.c_[np.round(P*2000).astype('i8'), np.repeat(0, len(P))]; key[C['v'],3] = C['o'][fl]; _, w = _uniques(key); cv = w[C['v']]; a = P[C['v']]; suiv = np.arange(len(cv))+1; fin = deb+nl-1; suiv[fin] = deb; b = a[suiv]; cr = np.cross(a, b); Np = np.stack([np.bincount(fl, cr[:,c], len(nl)) for c in range(3)], 1); aire = np.linalg.norm(Np, axis=1)/2; Np = Np/np.maximum(aire*2, 1e-12)[:,None]
    # usure : bandes étroites bordées d'arêtes convexes
    e0 = np.minimum(cv, cv[suiv]); e1 = np.maximum(cv, cv[suiv]); L = np.linalg.norm(b-a, axis=1); ek = e0*(cv.max()+1)+e1; ordre = np.argsort(ek, kind='stable'); ks = ek[ordre]; me = (ks[1:] == ks[:-1]); i0 = ordre[:-1][me]; i1 = ordre[1:][me]; f0, f1 = fl[i0], fl[i1]; ce = np.stack([np.bincount(fl, a[:,c], len(nl)) for c in range(3)], 1)/nl[:,None]; an = np.degrees(np.arccos(np.clip((Np[f0]*Np[f1]).sum(1), -1, 1))); cx = ((ce[f1]-a[i0])*Np[f0]).sum(1) < -1e-6; val = np.where(cx, lisse01(16, 38, an), 0); per = np.bincount(fl, L, len(nl)); us = (np.bincount(f0, val*L[i0], len(nl))+np.bincount(f1, val*L[i1], len(nl)))/np.maximum(per, 1e-9); large = aire/np.maximum(per/2, 1e-9); lim = dict(menuaille=.06, creature=.32, objet=.35, vehicule=.6).get(genre, 2.2); us = np.clip(us*1.15, 0, 1)*lisse01(lim*1.6, lim*.7, large)
    # normales de coins : moyenne pondérée par l'aire des faces voisines sous l'angle de lissage
    lis = np.array([o.get('lisse', 50.) for o in objs]); o2 = np.argsort(cv, kind='stable'); cs = cv[o2]; db = np.r_[0, np.flatnonzero(np.diff(cs))+1]; nb = np.diff(np.r_[db, len(cs)]); Nc = Np[fl].copy(); g = np.repeat(np.arange(len(db)), nb); petit = nb <= 48; rep = np.repeat(np.where(petit, nb, 0)[g], 1); A_ = np.repeat(np.arange(len(cs)), rep); base_ = np.repeat(db[g], rep); off = np.arange(len(A_))-np.repeat(np.r_[0, np.cumsum(rep)[:-1]], rep); B_ = base_+off; fa, fb = fl[o2[A_]], fl[o2[B_]]; ok = (Np[fa]*Np[fb]).sum(1) > np.cos(np.radians(lis[C['o'][fa]])); ww = np.where(ok, aire[fb]+1e-9, 0); S = np.stack([np.bincount(A_, ww*Np[fb,c], len(cs)) for c in range(3)], 1); gros = ~petit[g]
    if gros.any(): S2 = np.stack([np.bincount(g, aire[fl[o2]]*Np[fl[o2],c], len(db)) for c in range(3)], 1); S[gros] = S2[g[gros]]; mv = (S[gros]*Np[fl[o2[gros]]]).sum(1) < .6*np.linalg.norm(S[gros], axis=1); q = np.flatnonzero(gros)[mv]; S[q] = Np[fl[o2[q]]]
    ln = np.linalg.norm(S, axis=1); bon = ln > 1e-12; Nc[o2[bon]] = S[bon]/ln[bon][:,None]
    # coordonnées de texture en mètres
    uv = C['uv'].copy(); sans = np.isnan(uv[:,0]); lo = C['loc']; la = lo[suiv]; nlc = np.cross(lo, la); Nl = np.abs(np.stack([np.bincount(fl, nlc[:,c], len(nl)) for c in range(3)], 1))[fl]; d = Nl.argmax(1); uv[sans] = np.where((d == 0)[:,None], lo[:,[1,2]], np.where((d == 1)[:,None], lo[:,[0,2]], lo[:,[0,1]]))[sans]; rg = np.random.default_rng(len(objs)); dec = rg.uniform(0, 1, (len(objs), 2)) if genre not in ('batiment', 'structure') else np.zeros((len(objs), 2)); uv = uv+dec[C['o'][fl]]; uv = np.clip(_recentrer(uv, C['m'][fl], fl, deb), -31.9, 31.9)
    # os
    os_l = []; ix = {}; oid = np.zeros(len(objs), 'i4')
    for i, o in enumerate(objs):
        p = anim.os_de(o)
        if p is not None:
            if p.name not in ix: ix[p.name] = len(os_l)+1; os_l.append(p)
            oid[i] = ix[p.name]
    anc = [e for e in bpy.context.scene.objects if e.get('ancre')]
    for e in anc:
        p = anim.os_de(e)
        if p is not None and p.name not in ix: ix[p.name] = len(os_l)+1; os_l.append(p)
    if len(os_l) > 254: pb.append(f'{len(os_l)} pivots, 254 au plus')
    at = np.array([[o.get('suie', .3), o.get('huile', 0.), rg.random()] for o in objs]); emis = {NOMS_MATIERES.index(n) for n in ('braise','lampe','lueur','arc','signal_rouge')}
    # triangles et sommets uniques
    tri = []; 
    for k in np.unique(nl):
        q = deb[nl == k]
        if k == 3: tri.append(np.stack([q, q+1, q+2], 1)); continue
        if k == 4:
            d1 = np.linalg.norm(a[q]-a[q+2], axis=1) <= np.linalg.norm(a[q+1]-a[q+3], axis=1); tri += [np.where(d1[:,None], np.stack([q,q+1,q+2], 1), np.stack([q,q+1,q+3], 1)), np.where(d1[:,None], np.stack([q,q+2,q+3], 1), np.stack([q+1,q+2,q+3], 1))]; continue
        from mathutils.geometry import tessellate_polygon
        for s in q: tri.append(np.array([[s+j for j in t] for t in tessellate_polygon([[V3(x) for x in a[s:s+k]]])]).reshape(-1, 3))
    tri = np.concatenate(tri); n0 = np.cross(a[tri[:,1]]-a[tri[:,0]], a[tri[:,2]]-a[tri[:,0]]); ar = np.linalg.norm(n0, axis=1); inv = (n0*Np[fl[tri[:,0]]]).sum(1) < 0; tri[inv] = tri[inv][:,::-1]; tri = tri[ar > 1e-9]; ob = C['o'][fl]
    lig = np.c_[np.round(a*2000), np.round(Nc*120), np.round(uv*1000), us[fl].round(1)*10, C['m'][fl], oid[ob], np.round(at[ob]*255)].astype('i4'); util = np.unique(tri); i, iv = _uniques(lig[util]); mp = np.zeros(len(lig), 'i4'); mp[util] = iv; coin = util[i]; tri = mp[tri]; V = a[coin]; Nn = Nc[coin].astype('f4'); obv = ob[coin]
    bb0, bb1 = V.min(0), V.max(0); ext = bb1-bb0; dist = ao_dist or dict(menuaille=6, creature=55, objet=40, vehicule=120).get(genre, 320); F32 = V.astype('f4').copy(order='C'); T32 = tri.astype('i4').copy(order='C'); occ = np.zeros(len(V), 'f4'); fp = lambda x: x.ctypes.data_as(ctypes.POINTER(ctypes.c_float)); _so().ao(fp(F32), T32.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), len(T32), fp(F32), fp(Nn), len(V), 72, ctypes.c_float(dist), ctypes.c_float(dist*2e-4+.004), ctypes.c_float(0. if au_sol else -1e9), fp(occ))
    m = C['m'][fl[coin]]; col = np.c_[occ, us[fl[coin]], at[obv,0], np.where(np.isin(m, list(emis)), [o.get('intensite', 1.) for o in np.array(objs, object)[obv]], at[obv,1])]
    # cycles
    rep = [np.array(p.matrix_world) for p in os_l]; ri = [np.linalg.inv(x) for x in rep]; clips = []; rows = []
    def lire():
        bpy.context.view_layer.update(); cur = {p.name: np.array(p.matrix_world) for p in os_l}; out = [np.eye(4)[:3]]
        for p, r0 in zip(os_l, ri):
            if 'libre' in p:
                q = p.parent
                while q is not None and 'os' not in q: q = q.parent
                if q is not None and 'libre' in q: pb.append(f'mouvement perpétuel imbriqué : {p.name} dans {q.name}')
                B = np.eye(4) if q is None else np.array(q.matrix_world)@np.linalg.inv(rq[q.name])
            else: B = cur[p.name]@r0
            out.append((G@B@Gi)[:3])
        return np.array(out)
    rq = {o.name: np.array(o.matrix_world) for o in bpy.context.scene.objects if 'os' in o}; bouge = {}
    if os_l and not anim.CYCLES: anim.cycle('repos', .1, lambda t: None)
    for n, c in anim.CYCLES.items():
        k = max(1, int(round(c['duree']*anim.IPS))); r = []
        for j in range(k): anim.neutre(); c['pose'](j/k if c['boucle'] else j/max(k-1, 1)); r.append(lire())
        if c['boucle'] and k > 2:
            anim.neutre(); c['pose'](1.); d = np.abs(lire()-r[0]).max()
            if d > .02: pb.append(f'cycle {n} : la fin ne rejoint pas le début (écart {d:.3f})')
        s = np.abs(np.diff(np.array(r), axis=0)).max() if k > 1 else 0
        if k > 2 and s < 1e-4: av.append(f'cycle {n} : rien ne bouge')
        clips.append(dict(nom=n, debut=sum(x['images'] for x in clips), images=k, ips=anim.IPS, boucle=c['boucle'], avance=c['avance'], duree=c['duree'])); rows += r
    anim.neutre(); bpy.context.view_layer.update(); rows = np.array(rows, 'f4').reshape(-1, 3, 4) if rows else np.zeros((0, 3, 4), 'f4')
    g3 = lambda v: (G[:3,:3]*100@np.array(v)).round(5).tolist(); gp = lambda v: (G[:3,:3]@np.array(v)).round(5).tolist(); osj = [dict(nom='fixe')]
    for p, r in zip(os_l, rep):
        j = dict(nom=p.name, parent=ix.get(p.parent.name, 0) if p.parent else 0, pos=gp(r[:3,3]), axe=g3(r[:3,2]/np.linalg.norm(r[:3,2])))
        if 'libre' in p: L_ = list(p['libre']); j['libre'] = [int(L_[0]), L_[1], L_[2]*(.01 if L_[0] == 2 else 1), L_[3]]
        osj.append(j)
    lam = []; eme = []; anj = []
    for e in anc:
        W = np.array(e.matrix_world); p = anim.os_de(e); d = dict(pos=gp(W[:3,3]), dir=g3(W[:3,2]/np.linalg.norm(W[:3,2])), droite=g3(W[:3,0]/np.linalg.norm(W[:3,0])), os=ix.get(p.name, 0) if p else 0, **json.loads(e['info'])); (lam if e['ancre'] == 'lampe' else eme if e['ancre'] == 'emetteur' else anj).append(d if e['ancre'] in ('lampe', 'emetteur') else dict(genre=e['ancre'], **d))
    import controle; r = controle.controler(objs, C, dict(tri=len(tri), budget=BUDGET['heros' if heros else genre], bb0=bb0, bb1=bb1, taille=taille, au_sol=au_sol, genre=genre, tolerer=tolerer), pb, av)
    ent = dict(nom=nom, genre=genre, heros=heros, fiche=fiche or {}, triangles=len(tri), sommets=len(V), min=gp([bb0[0], bb1[1], bb0[2]]), max=gp([bb1[0], bb0[1], bb1[2]]), os=osj, clips=clips, lampes=lam, emetteurs=eme, ancres=anj, controle=r)
    tab = [('pos', (V@G[:3,:3].T).astype('f4')), ('nor', (Nn@(G[:3,:3]*100).T).astype('f4')), ('uv', uv[coin].astype('f4')), ('col', np.clip(col, 0, 1).astype('f4')), ('mat', m.astype('u4')), ('osi', oid[obv].astype('u4')), ('alea', (at[obv,2]*255).astype('u4')), ('tri', tri.astype('u4')), ('ani', rows), ('cols', (C['cols'].reshape(-1, 3)@G[:3,:3].T).astype('f4'))]
    dossier = dossier or os.environ.get('ATELIER_TMP', '/tmp/atelier'); os.makedirs(dossier, exist_ok=True); pos = 0; ent['tableaux'] = {}
    for n, x in tab: ent['tableaux'][n] = dict(type=x.dtype.str[1:], forme=list(x.shape), debut=pos); pos += x.nbytes
    J = json.dumps(ent, ensure_ascii=False).encode(); J += b' '*(-len(J) % 4)
    with open(f'{dossier}/{nom}.brut', 'wb') as f: f.write(struct.pack('<I', len(J))+J); [f.write(np.ascontiguousarray(x).tobytes()) for _, x in tab]
    print(f"\n=== {nom} : {len(tri)} triangles / {r['budget']}, {len(objs)} pièces, {len(os_l)} pivots, {len(clips)} cycles, {len(lam)} lampes, {len(eme)} émetteurs, {len(anj)} ancres, {ext[0]:.0f} x {ext[1]:.0f} x {ext[2]:.0f} cm, {time.time()-t0:.1f} s"); [print('   ERREUR ', x) for x in dict.fromkeys(r['erreurs'])]; [print('   à voir ', x) for x in dict.fromkeys(r['avis'])]
    return ent
