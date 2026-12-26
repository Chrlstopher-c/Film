"""Copies réduites des textures pour les planches : python textures_apercu.py <source> <cache> <taille>"""
import sys, os, glob
from PIL import Image
s, c, t = sys.argv[1], sys.argv[2], int(sys.argv[3]); os.makedirs(c, exist_ok=True)
for f in glob.glob(s+'/*.webp'):
    d = os.path.join(c, os.path.basename(f))
    if os.path.exists(d) and os.path.getmtime(d) >= os.path.getmtime(f): continue
    try: im = Image.open(f).convert('RGB')
    except Exception: continue
    if not d.endswith('env.webp'): im = im.resize((t, t), Image.LANCZOS)
    im.save(d+'.tmp', 'WEBP', quality=88, method=0); os.replace(d+'.tmp', d)
