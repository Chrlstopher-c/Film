# AUT-BRAS-CONDUITES : Flexibles et conduites du bras droit

## Fonction
Ce réseau porte l'huile de la nourrice aux quatre actionneurs d'huile, au verrou et au crabot, et la ramène à la bâche sans pression. Il longe aussi les deux fils du poignet et ceux de la [main](../main/cables-et-tambours.md). Aucune vapeur ne passe l'épaule (R-M05).

## Schéma
```mermaid
flowchart LR
    M["Multiplicateur, 80 bar"] --> N["Nourrice à 4 tiroirs<br/>soupape 92 bar"]
    N --> Z["Raccord tournant d'azimut"]
    Z --> L["Clapet piloté et vérin de levée"]
    N --> R["Rotor d'azimut"]
    Z --> T["Crémaillère de torsion"]
    Z --> C["Boucle flexible et axe de coude"]
    C --> V["Vérin de coude"]
    M --> K["Verrou de coude"]
    V --> P["Crabot de poignet"]
    N --> B["Retour à la bâche"]
```

## Principe et calculs

### Vitesse et pertes
Débit d'une flexion : 72 mL/s (K-H07 en 1 s, K-H06). Dans un passage de 8 mm : v = 72,4·10⁻⁶ / (π × 0,004²) = 1,44 m/s. Nombre de Reynolds, avec 870 kg/m³ et 0,03 Pa·s (local) : 334, écoulement laminaire. Perte sur 1,2 m : Δp = 32 × μ × L × v / D² = 0,26 bar, soit 0,3 % de la pression.

À froid, la viscosité est prise dix fois plus forte : 2,6 bar et, surtout, des tiroirs paresseux. Le matin à −9 °C (K-V04), le 0417 fait trois gestes à vide avant de saisir quoi que ce soit.

### Tenue
Contrainte dans le tube : σ = p × D / (2 × e) = 8 × 8 / 2 = 32 MPa, loin de la limite du cuivre recuit. Les ruptures viennent des vibrations au ras des brasures, pas de la pression.

### Coup de bélier
Quand un clapet ou une butée arrête net la colonne : Δp = ρ × c × Δv = 870 × 1 300 × 1,44 = 16 bar. Le pic atteint 96 bar et dépasse le tarage de 92 : la soupape crache une bouffée d'huile à chaque arrêt brutal. C'est prévu. Ce crachement signale à l'image que le 0417 est brusque, donc en colère ou pressé.

### Inventaire d'huile

| Organe | Contenance (mL, local) |
|---|---|
| Rotor d'azimut | 214 |
| Vérin de levée | 180 |
| Torsion et coude | 150 |
| Tubes et flexibles, environ 3 m à 50 mL/m | 150 |
| Total | environ 700 |

Le bras droit loge la moitié des 1,4 L du corps (K-H09). L'autre moitié (local) : vérins et conduites des jambes 280 mL, [suspension](../jambe/suspension-et-recuperation.md) 150, colonne 150, fourreaux du multiplicateur 50, fond de la bâche de 0,5 L 70. Un flexible crevé vide aussi les jambes : avant de chercher la fuite, on ferme les vannes du bras. Une burette de 100 mL coûte 0,4 th (K-A09).

## Pièces

### AUT-BRAS-CONDUITES-01 Nourrice à quatre tiroirs

| Champ | Valeur |
|---|---|
| Fonction | distribue l'huile à la levée, l'azimut, la torsion et au coude |
| Matière | bloc de laiton, tiroirs cylindriques d'acier rodés |
| Cotes (mm) | bloc 150 × 70 × 45 ; tiroirs Ø 8, course ±3 ; arrivée raccordée au Ø 6 du multiplicateur |
| Liaison | vissée sur l'omoplate ; chaque tiroir déplacé par l'huile d'un petit tiroir pilote que tire une [tringle de came](../regulateur/relais-et-commande.md) |
| Mouvement | trois positions : monter, tenir, descendre |
| Usure visible | quatre tiges-témoins qui dépassent et brillent |
| Son | cliquetis sec : on entend l'intention avant le geste |
| Défaillance | grain dans un tiroir : un axe continue seul après l'ordre |

### AUT-BRAS-CONDUITES-02 Tubes rigides de cuivre

| Champ | Valeur |
|---|---|
| Fonction | portent l'huile le long des segments |
| Matière | cuivre étiré, brasé, recuit aux cintres |
| Cotes (mm) | Ø 10 × 1, passage 8 ; rayon de cintrage 25 ; colliers tous les 90 |
| Liaison | écrous coniques en laiton aux deux bouts |
| Mouvement | aucun |
| Usure visible | cuivre bruni, vert-de-gris sous les raccords, brasures claires des réparations |
| Son | tic de dilatation après l'effort |
| Défaillance | fissure au ras d'une brasure : brouillard d'huile en éventail |

### AUT-BRAS-CONDUITES-03 Flexibles métalliques

| Champ | Valeur |
|---|---|
| Fonction | franchissent le coude et la boucle de torsion |
| Matière | soufflet de bronze sous tresse de fil d'acier |
| Cotes (mm) | passage 8, extérieur 16, rayon minimal 45, longueur 130 à 180 |
| Liaison | embouts brasés, écrous coniques |
| Mouvement | flexion à chaque geste, sans torsion |
| Usure visible | tresse aux brins cassés qui se hérissent sur l'extérieur du pli |
| Son | froissement métallique discret |
| Défaillance | soufflet percé : la tresse se mouille, puis goutte |

### AUT-BRAS-CONDUITES-04 Raccords tournants

| Champ | Valeur |
|---|---|
| Fonction | passent l'huile dans les pivots d'azimut et de levée |
| Matière | noyau d'acier rodé dans un manchon de bronze, deux gorges, coupelles à tresse |
| Cotes (mm) | Ø 26 × 55, deux voies par raccord, empilés à l'azimut ; jeu 0,01 |
| Liaison | noyau sur la pièce fixe, manchon entraîné par un doigt |
| Mouvement | suit le pivot |
| Usure visible | auréole d'huile permanente : le 0417 a l'épaule grasse |
| Son | sifflement fin pendant la rotation sous pression |
| Défaillance | gorge usée : la pression d'une voie passe dans l'autre, deux axes bougent ensemble |

### AUT-BRAS-CONDUITES-05 Clapet piloté de levée et vannes d'isolement

| Champ | Valeur |
|---|---|
| Fonction | retiennent le bras levé ; isolent chaque branche pour démonter (R-M08) |
| Matière | billes d'acier, sièges de laiton, pointeaux à volant carré |
| Cotes (mm) | bille Ø 8 ; pilote Ø 12 ; volants carrés de 7 |
| Liaison | clapet vissé au pied du vérin ; une vanne par axe en sortie de nourrice |
| Mouvement | le clapet s'ouvre quand l'huile de descente le pousse |
| Usure visible | volants polis, plombs cassés |
| Son | choc net à la fermeture |
| Défaillance | bille marquée : le bras levé redescend lentement |

### AUT-BRAS-CONDUITES-06 Soupape et purge

| Champ | Valeur |
|---|---|
| Fonction | limitent le circuit à 92 bar et chassent l'air (R-M10) |
| Matière | laiton, pointeau d'acier, ressort, chapeau percé |
| Cotes (mm) | soupape Ø 22 × 60, tarage 92 bar ; vis de purge à tête carrée de 8 |
| Liaison | soupape sur la nourrice, purge au point haut de l'épaule |
| Mouvement | levée de 0,5 |
| Usure visible | cône d'huile atomisée imprimé sur le capot voisin |
| Son | crachement bref sur les arrêts brutaux |
| Défaillance | ressort fatigué : elle crache en continu et le bras mollit |

### AUT-BRAS-CONDUITES-07 Manomètre de bras

| Champ | Valeur |
|---|---|
| Fonction | montre la pression d'alimentation |
| Matière | tube courbe de laiton, cadran émaillé, verre bombé |
| Cotes (mm) | cadran Ø 40, 0 à 120 bar, trait rouge à 92 |
| Liaison | sur le flanc extérieur du bras, derrière un robinet à pointeau et un tube à serpentin |
| Mouvement | l'aiguille bat à chaque coup du multiplicateur |
| Usure visible | émail écaillé à 80, où l'aiguille passe sa vie |
| Son | frémissement de l'aiguille en gros plan |
| Défaillance | tube détendu : il indique 10 bar à vide, et personne ne le croit plus |

## Montage dans l'ordre
1. Poser la nourrice, plomber ses quatre vannes en position fermée.
2. Monter les raccords tournants avant les pivots, ils ne passent plus ensuite.
3. Cintrer les tubes sur gabarit, recuire, braser les embouts à l'établi, jamais sur le bras.
4. Passer les flexibles dans la couronne de torsion puis dans l'axe de coude, avec du mou pour ±70° et 120°.
5. Raccorder, brancher manomètre et soupape.
6. Ouvrir une vanne à la fois, purger au point haut jusqu'à l'huile sans bulles, faire trois courses complètes, refaire le niveau.

## Pannes et réparation de fortune
- **Air dans le circuit** : gestes élastiques, aiguille qui danse ; purger.
- **Tube fendu** : manchon de laiton fendu serré par deux colliers, qui tient à pression réduite ; ou bouchon conique et un axe de moins.
- **Soufflet percé** : ligature de fil recuit sur toile d'amiante bitumée, un poste au plus.
- **Raccord tournant usé** : nouvelle coupelle ; si la gorge est creusée, le manchon part à la [trousse de l'Ouvré](../entretien-et-pannes/trousse-de-l-ouvre.md) puis au tour.

## Pour la 3D
Tubes par courbes et générateur de tuyauterie, colliers et écrous instanciés (R-P04, [générateurs](../../production/pipeline/generateurs-parametriques.md)). Flexibles sur chaîne d'armature contrainte aux deux embouts, longueur conservée. Tresse en géométrie à 10 cm, en texture au-delà. Aiguille du manomètre : 80 bar avec un battement de ±4 au rythme des coups, chute à 60 au départ d'une levée. Brouillard d'huile uniquement à la soupape ou sur une fuite identifiée (R-V04).

## Un détail qui raconte
Sur le flexible du coude, trois bagues de cuivre de teintes différentes marquent trois réparations. La plus récente est posée avec un nœud que la Fonderie n'enseigne pas et que les Souffleurs signent : un tour de trop, dirigé vers le haut, pour que l'huile d'une reprise de fuite y reste visible.
