#!/usr/bin/env bash
# Reconstruit le personnage 0417 (V1) de zéro. Assets CC0 uniquement, aucun service payant.
set -euo pipefail
W="${1:-$HOME/.cache/film-0417}"; mkdir -p "$W/assets/human" "$W/assets/tex"; cp "$(dirname "$0")"/*.py "$W"; cd "$W"
[ -d v ] || { python3 -m venv v; v/bin/pip install -q bpy==5.3.1 numpy; }
B=human-base-meshes-bundle-v1.4.1
[ -d "assets/human/$B" ] || { curl -sfo h.zip "https://download.blender.org/demo/asset-bundles/human-base-meshes/$B.zip"; unzip -qo h.zip -d assets/human; }
cd assets/tex
for t in brown_leather factory_brick rusty_metal_02; do for m in Diffuse:diff Rough:rough Displacement:disp; do
  f="${t}_${m%%:*}.jpg"; [ -f "$f" ] || curl -sf -A blender-client -o "$f" "$(curl -sf -A blender-client "https://api.polyhaven.com/files/$t" | python3 -c "import json,sys;print(json.load(sys.stdin)['${m%%:*}']['2k']['jpg']['url'])")"; done; done
h=industrial_workshop_foundry; [ -f $h.hdr ] || curl -sfo $h.hdr "https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/2k/${h}_2k.hdr"
cd ../..; v/bin/python prep.py; v/bin/python prep1.py; v/bin/python cloth.py; v/bin/python build.py
v/bin/python scene.py --out 0417.png --s 24 --scale 55
