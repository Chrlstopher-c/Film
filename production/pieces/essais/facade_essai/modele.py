"""Atelier des pompes, essai : 14,4 x 10 m, trois niveaux. Petit bâtiment exemplaire de la charte : quatre faces composées avec archi.py et machines.py, à relire avant d'écrire un bâtiment.
La vapeur : réservoir du toit -> machine à volant de la façade -> colonne d'échappement à l'angle, condenseur dans la cour. L'eau : balancier de pompe. L'air : gaine et soufflet."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from machines import *; from export import exporter
demarrer('facade_essai', 'batiment')
L, P = 1440, 1000; F = faces(L, P); AV, DR, AR, GA = (F[k][0] for k in ('avant', 'droite', 'arriere', 'gauche'))
sol = Lot('Trottoir'); sol.boite(-L/2-230, L/2+260, -300, P+260, -8, .2, 'pave', '-z', col=True); sol.fin()

# --- quatre faces : une lettre par travée
av = motif_facade(AV, L, 3, 'EVPD', 'presses', 3, onglets='gd')            # la rue : engrenages, volant, portique, bow-window
dr = motif_facade(DR, P, 3, 'XMH', 'fonderie', 8, onglets='gd', tuyaux=False)       # la chaussée : échappement, monte-charge, horloge
ar = motif_facade(AR, L, 3, 'CNFSG', 'cendre', 5, onglets='gd')            # la cour : condenseur, noria, soufflet, gaine
ga = motif_facade(GA, P, 3, 'FTD', 'cendre', 12, onglets='gd')             # la venelle : tubes à cartouches, bow-window
for n, f in zip(('avant', 'droite', 'arrière', 'gauche'), (av, dr, ar, ga)): print('pans nus de plus de 3 m,', n, ':', f['nus'] or 'aucun')

# --- toit : sept organes utiles, aucun de même taille
z = av['mur']; terrasse(-L/2, L/2, 0, P, z-6, 52); t = z-5
verriere_halle(-430, 170, 330, 800, t+16, 190, 150, graine=4)
for y in (330, 800): mur(pan((-130, y, t-3), (0, -1 if y == 330 else 1, 0)), 600, 24, chants='gd', col=False)
balancier((-420, 180, t), 150, 190, 12, .22); bouquet_cheminees((-590, 860, t), (430, 330, 540, 270), 20, graine=2); reservoir((420, 660, t), 250, 66, 130, 90, graine=3)
coupole((L/2-165, 165, t), 118, tambour=80, n=10); ventilateur((225, 190, t), 32, 90); citerne((-610, 560, t), 62, 120, 60, graine=2); depot(240, 330, 330, 520, t, 7, 'cendre', 1)

# --- ce qu'on touche à hauteur d'yeux
enseigne(dec(AV, y=-22), av['x'][3]-10, 330, 'ens_ajusteur', 150, 1); boite_livrets(AV, av['x'][2]+158, 128); compteur(AV, av['x'][3]-108, 150, .6, graine=2); affiche(AV, av['x'][3]+104, 168, 'aff_cle', 34)
applique(DR, dr['x'][1]-150, 262, 'gaz'); banc_veine(DR, dr['x'][2], 190); affiche(DR, dr['x'][2], 175, 'tarif_alcove', 60)
banc_veine(GA, ga['x'][0], 170); applique(GA, ga['x'][2]-118, 270); applique(AR, ar['x'][2]-105, 265); compteur(AR, ar['x'][2]+108, 150, .3)
reverbere((-L/2-150, -190, 0), 420, (0, 1, 0)); chasse_roue((L/2+24, -24, 0))
exporter(dict(titre='Atelier des pompes, essai', resume='Bâtiment exemplaire de la bibliothèque d\'architecture et de ses machines', fiche='docs/production/charte-des-batiments.md'))
