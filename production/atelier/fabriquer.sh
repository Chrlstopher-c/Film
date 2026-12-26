#!/bin/bash
# Fabrique une pièce de bout en bout : modele.py (Blender) -> contrôle -> .bin du jeu -> planche d'aperçu sous la lumière du jeu.
# Usage : production/atelier/fabriquer.sh production/pieces/<famille>/<nom> [--sans-planche] [vues : 'az,el,zoom,x,y,z,cycle,t' ...]
#   az 0 = face, 90 = profil ; zoom 1 = pièce entière ; x,y,z = décalage de la cible en mètres du jeu (y vers le haut) ; t de 0 à 1
set -o pipefail
R=$(cd "$(dirname "$0")/../.." && pwd); D=${1%/}; shift; N=$(basename "$D"); PLANCHE=1; [ "$1" = "--sans-planche" ] && { PLANCHE=0; shift; }
PY=${ATELIER_PYTHON:-/tmp/claude-0/s/438679989165/scratchpad/v/bin/python}; export ATELIER_TMP=${ATELIER_TMP:-/tmp/claude-0/s/438679989165/scratchpad/at/$N}; V=/tmp/claude-0/s/438679989165/scratchpad/at/verrous; mkdir -p "$ATELIER_TMP" "$V" "$R/jeu/public/pieces"
file_attente() { local n=$1 k=$2; shift 2; while :; do for i in $(seq 1 "$k"); do exec 9>"$V/$n$i"; if flock -n 9; then "$@"; local r=$?; flock -u 9; return $r; fi; done; sleep 1; done; }
rm -f "$ATELIER_TMP/$N.brut"
file_attente blender 3 timeout 280 "$PY" "$D/modele.py" 2>&1 | grep -v -i 'deprecat\|^$' | tail -30
[ -f "$ATELIER_TMP/$N.brut" ] || { echo "ECHEC : $N.brut absent. Le nom donné à demarrer() doit être « $N »."; exit 1; }
node "$R/jeu/outils/empaqueter.mjs" "$ATELIER_TMP/$N.brut" "$R/jeu/public/pieces/$N.bin" || exit 1; rm -f "$ATELIER_TMP/$N.brut"
if [ $PLANCHE = 1 ]; then S="$D/apercu.png"; [ $# -gt 0 ] && S="$ATELIER_TMP/vue.png"; ATELIER_TMP=/tmp/claude-0/s/438679989165/scratchpad/at/vis file_attente planche 2 timeout 200 node "$R/jeu/outils/planche.mjs" "$R/jeu/public/pieces/$N.bin" "$S" "$@"; fi
