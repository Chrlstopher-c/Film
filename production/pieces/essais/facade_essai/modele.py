"""Immeuble d'angle d'essai : 14,4 x 10 x 18 m. Il emploie presque toutes les fonctions de archi.py ; il sert de modèle et de banc de contrôle."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../atelier'))
from base import *; from meca import *; from anim import *; from archi import *; from export import exporter
demarrer('facade_essai', 'batiment')
L, P = 1440, 1000; F = faces(L, P); AV, DR, AR, GA = (F[k][0] for k in ('avant', 'droite', 'arriere', 'gauche'))

# --- deux façades sur rue, composées sur la trame ; deux façades de cour, pauvres
av = facade(AV, L, 4, 'presses', ['VPFGR.', 'FFFBFF', 'FDFFDF', 'FFMFFF'], graine=3, onglets='gd', angles='d', descentes='g', portes=[dict(etat='battante', matricule='4112'), dict(ouverture=.35)])
dr = facade(DR, P, 4, 'presses', ['FQSF', 'GFFG', 'FFOF', 'FMFF'], graine=8, onglets='gd', angles='g', descentes='d', portes=[dict(etat='ouverte')])
ar = facade(AR, L, 4, 'cendre', ['FPTF.F', 'F.FFMF', 'FF.F.F', '.FFF.F'], graine=5, pilastres=0, onglets='gd', conduites=False, reglages=dict(corn=('brique', 42, 72)), portes=[dict(etat='fermee')])
b1 = [baie(-300, 470, 100, 170, 'arc'), baie(60, 830, 100, 170, 'arc'), baie(0, 440, 118, 229, 'droit', passe=True)]
mur_tole(GA, P, 1440, b1[:2], graine=2); [fenetre(GA, b, (3, 4), graine=4, retrait=12) for b in b1[:2]]; soubassement(GA, P, 60, 5, onglets='gd'); corniche(GA, P, 1400, 42, 72, onglets='gd')

# --- habillage de la façade avant
enseigne(AV, 0, 306, 'ens_horloger', 150); marquise(AV, X := av['x'][1], 300, 200, 120)
enseigne_potence(AV, -455, 420, 'ens_ajusteur', 90, graine=2, piece='roue'); affiche(AV, 206, 120, 'aff_cle', 34); affiche(AV, -600+118, 170, 'rue_ecrous', 74, cadre=None)
applique(AV, 232, 262); applique(AV, 712, 285, 'gaz', sail=40); compteur(AV, 230, 150, .55); boite_livrets(AV, -238, 128); fusibles(AV, -470, 470)
echelle(AV, 705, 380, 1020, crinoline=True); palan(AV, 600, 1105, 160, 330)
# --- côté droit : coursive, banc, gaine, oriel de tôle, réverbère
coursive(DR, 480, 720, 110, 240); banc_veine(DR, -370); gaine(DR, 455, 0, 700, graine=1); auvent(DR, -125, 345, 210, 90); bouche_purge(DR, 300, 40); lanterne(DR@V3((-250, -40, 420)), 50); console(DR, -250, 424, 60)
enseigne(DR, -375, 390, 'rec_couvercle', 120, 1); affiche(DR, 120, 170, 'tarif_alcove', 60)
reverbere((520, -210, 0), 420, (0, 1, 0)); reverbere((-560, -230, 0), 330, genre='lanterne'); chasse_roue((742, -22, 0))

# --- toits
z = av['mur']; terrasse(-L/2, L/2, 0, P, z-6, 58, sauf=''); T, S = pan_zinc(pan((-240, 60, 0)), 880, 300, 42, z+40, graine=4, usure=.12); garde_neige(T, 880, S, 2); depot(-420, 380, 60, 330, 1, 9, 'neige', 3, T)
T2, S2 = pan_zinc(pan((-240, 660, 0), (0, 1, 0)), 880, 300, 42, z+40, graine=6)
for s in (-1, 1):
    x = -240+s*440; G = Lot('Pignon'); q = [(x, 60, z-6), (x, 660, z-6), (x, 660, z+42), (x, 360, z+308), (x, 60, z+42)]; G.add('brique', q, [(0,1,2,3,4) if s > 0 else (4,3,2,1,0)]); G.fin()
for y, d in ((60, (0,-1,0)), (660, (0,1,0))): mur(pan((-240, y, z-6), d), 880, 48, chants='', col=False)
gouttiere(pan((-240, 60, 0)), 880, z+34, 4); lucarne(pan((-240, 100, 0)), -220, z+70, graine=1, prof=130); lucarne(pan((-240, 100, 0)), 120, z+70, graine=5, prof=130)
souche((-600, 460, z+90), 150, 62, 230, 4, fumee=2); souche((80, 340, z+200), 90, 60, 150, 2, mitres='girouette', graine=2, fumee=1)
citerne((560, 640, z-5), 95, 150, 90); ventilateur((330, 300, z-5), 36, 95); depot(240, 690, 60, 420, z-5, 7, 'cendre', 1); depot(240, 520, 830, 960, z-5, 12, 'neige', 2)
fronton(dec(AV, z=0), 0, 420, av['haut']-3, 120, 'cintre', oculus=62)

# --- cour arrière : escalier en U vers une passerelle, poteaux, treillis
E = escalier_u(pan((-560, 1360, 0), (0, -1, 0)), 1, 360, 110, 20, 110)
passerelle((-430, 1000, 720), (-430, 1480, 720), 130, 210)
for x in (-505, -355): poteau((x, 1480, 0), 700, 20, detail=1)
poutre_treillis((-505, 1480, 664), (-355, 1480, 664), 36, 16)
exporter(dict(titre='Immeuble d\'angle, essai', resume='Banc d\'essai de la bibliothèque d\'architecture', fiche='docs/ville/architecture/README.md'))
