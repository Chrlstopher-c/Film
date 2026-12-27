"""Second banc d'essai de archi.py : façade fonderie de 9,6 m sur trois niveaux, atelier ouvert à voûtains, halle à sheds, façade cendre, ascenseur, mât d'arc."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
demarrer('atelier_essai', 'batiment')
S = Lot('Sol_rue'); S.boite(-1500, 1500, -420, 1100, -8, 0, 'pave', '-z', col=True); S.fin()
# façade fonderie, 9,6 m, trois niveaux
f = facade(pan((-900, 0, 0)), 960, 3, 'fonderie', ['FPGF', 'FFFF', 'OFFO'], graine=11, angles='', portes=[dict(etat='ouverte')]); fronton(pan((-900, 0, 0)), 0, 480, f['haut']-3, 120, 'triangle', oculus=56)
# façade cendre, 9,6 m, trois niveaux
c = facade(pan((980, 0, 0)), 960, 3, 'cendre', ['TPSV', 'FMFD', 'F.FF'], graine=21, conduites=True); descente(pan((980, 0, 0)), -470, 0, 1000, graine=2)
# atelier ouvert au centre : colonnes, voûtains, sol de carreau, cloison, mobilier
x0, x1, y0, y1 = -400, 480, 20, 620; sol_carreau(x0, x1, y0, y1, .4); 
for x in (-390, 40, 470):
    for y in (30, 610): colonne((x, y, 0), 349.5, 10, bras=2 if y == 30 else 0)
for y in (30, 610): poutre_i((x0, y, 349), (x1, y, 349), 26, 13, rivets_pas=30)
voutains(x0, x1, y0, y1, 392, 125); cloison(pan((40, 600, 0)), 860, 376, [baie_porte(-250, 'P3')]); M = pan((40, 598, 0)); rayonnage(M, 60, 200, 230, graine=3); rayonnage(M, 290, 170, 200, graine=5); comptoir(pan((150, 260, 0)), 0, 260)
for x in (-148.6, 102.9): suspension((x, 260, 374.5), 120)
porte(pan((40, 600, 0)), baie_porte(-250, 'P3'), 'fermee', 'peinture_rouge', 4, '4207', fond=False)
# halle à sheds sur fermes
sheds(x0, x1, y0, y1, 391, 3, 170, graine=2); [ferme((x, 700, 330), (x, 1060, 330), 120) for x in (-200, 100, 400)]; [poteau((x, y, 0), 330, 20) for x in (-200, 100, 400) for y in (700, 1060)]; plancher(-220, 420, 690, 760, 336, trou=(60, 140, 700, 740)); caillebotis(-220, 420, 1000, 1070, 336)
ascenseur((620, 760, 0), 1080, cabine=360); reverbere((-140, -330, 0), 800, (0, -1, 0), 'arc')
exporter(dict(titre='Atelier, essai', resume='Second banc d\'essai de la bibliothèque d\'architecture', fiche='docs/ville/architecture/README.md'))
