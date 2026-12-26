"""Environnement préfiltré : HDRI CC0 (Poly Haven) -> bande WebP de niveaux 512 à 2 px, moyenne ramenée à 1, codée racine(c/4)."""
import bpy, numpy as np, sys
from PIL import Image
im = bpy.data.images.load(sys.argv[1]); w, h = im.size; a = np.empty(w*h*4, 'f4'); im.pixels.foreach_get(a); a = a.reshape(h, w, 4)[::-1,:,:3]
f = w//512; a = a[:h//f*f,:w//f*f].reshape(h//f, f, w//f, f, 3).mean((1,3)); H, W = a.shape[:2]; th = (np.arange(H)+.5)/H*np.pi; pds = np.sin(th)[:,None,None]
lum = lambda x: (x@np.array([.25,.6,.15]))[...,None]; a = a*.35+lum(a)*.65; a = a/((a*pds).sum((0,1))/(pds.sum()*W)); 
for _ in range(6): a = np.minimum(a, 4.); a = a/((a*pds).sum((0,1))/(pds.sum()*W)).mean()
d = np.stack([np.sin(th)[:,None]*np.cos((np.arange(W)+.5)/W*2*np.pi-np.pi), np.cos(th)[:,None]*np.ones(W), np.sin(th)[:,None]*np.sin((np.arange(W)+.5)/W*2*np.pi-np.pi)], 2)
petit = a.reshape(H//4, 4, W//4, 4, 3).mean((1,3)).reshape(-1, 3); dp = d.reshape(H//4, 4, W//4, 4, 3).mean((1,3)).reshape(-1, 3); dp /= np.linalg.norm(dp, axis=1, keepdims=True); pp = np.repeat(np.sin((np.arange(H//4)+.5)/(H//4)*np.pi), W//4); niv = []; w2, h2, k = W, H, 0
while h2 >= 1:
    r = min(1, k/6.)
    if k == 0: m = a
    elif k <= 1: m = a.reshape(h2, H//h2, w2, W//w2, 3).mean((1,3))
    else:
        t = (np.arange(h2)+.5)/h2*np.pi; ph = (np.arange(w2)+.5)/w2*2*np.pi-np.pi; D = np.stack([np.sin(t)[:,None]*np.cos(ph), np.cos(t)[:,None]*np.ones(w2), np.sin(t)[:,None]*np.sin(ph)], 2).reshape(-1, 3); c = np.clip(D@dp.T, 0, 1); al = r*r; q = 2/(al*al+1e-3)*.5; g = np.power(c, max(q, 1.))*pp; m = ((g@petit)/g.sum(1, keepdims=True)).reshape(h2, w2, 3)
    niv.append(m); w2 //= 2; h2 //= 2; k += 1
tot = sum(m.shape[0] for m in niv); B = np.zeros((tot, W, 3), 'u1'); y = 0
for m in niv: B[y:y+m.shape[0],:m.shape[1]] = (np.sqrt(np.clip(m/4, 0, 1))*255+.5).astype('u1'); y += m.shape[0]
Image.fromarray(B).save(sys.argv[2], quality=92, method=6); print(B.shape, [m.mean().round(2) for m in niv])
