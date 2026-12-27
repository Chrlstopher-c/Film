# VAI : Vaisseaux et conquête du vide (P1)

## Rôle du domaine
Le domaine **VAI** dit comment des machines quittent Enclume, où elles vont, ce que cela coûte et qui ne revient pas. La [physique du ciel](../cosmos/README.md) est fixée ailleurs ; ici sont les engins, les corps et les comptes. Le vide est le seul endroit où l'on est moins vite froid que dans la rue (K-E09 : 2 h 40 à −9 °C, environ 18 h là-haut), mais rien n'y brûle : on emporte tout ou l'on jette de la glace.

Deux sentiments le traversent. La **beauté** : des disques d'un hectare, une neige qui part en ligne droite, une ville devenue tache sous les nuages. La **solitude** : sept minutes de lumière, une clé qu'un seul autre peut tourner, des morts intacts que personne ne va chercher.

## Vue d'ensemble

```mermaid
flowchart TD
    H["Chaudière-mère : 22 h de vapeur par tir"] --> M["Mortier : 1 200 m/s"]
    M --> P["Trois étages : 13 t en orbite"]
    P --> S["Station Haute-Forge : assemblage, eau, halte"]
    S --> V["Vaisseaux à miroirs : 2,5 kN de vapeur"]
    V --> Mi["Mine de la Scorie : lingots de glace"]
    Mi -->|"eau à éjecter"| V
    S --> E["Expédition vers Creuset : survol sans arrêt"]
    C["Corps du vide et équipages"] --> S
    C --> V
    C --> E
    D["Désastres : pièces perdues"] --- C
    Mi -->|"Fanal visible"| Ville["Hautfourneau"]
    E -->|"éclats lus par le Verre-Blanc"| Ville
```

## Fiches

| Code | Fiche | Question |
|---|---|---|
| VAI-MOR | [Le Mortier](le-mortier.md) | Comment un tube de 490 m jette-t-il 420 t ? |
| VAI-PRO | [Projectiles et étages](projectiles-et-etages.md) | Que reste-t-il de 420 t, et où tombent les tôles ? |
| VAI-MIR | [Vaisseaux à miroirs](vaisseaux-a-miroirs.md) | Comment avancer avec de la lumière et de la glace ? |
| VAI-STA | [Station Haute-Forge](station-haute-forge.md) | Que fait-on d'une forge sans feu ? |
| VAI-COR | [Corps du vide](corps-du-vide.md) | Que boulonne-t-on à un corps de ville ? |
| VAI-MIN | [Mine de la Scorie](mine-de-la-scorie.md) | Comment la glace arrive-t-elle en orbite ? |
| VAI-EQU | [Équipages et vie à bord](equipages-et-vie-a-bord.md) | Qui monte, à quel prix, et revient comment ? |
| VAI-DES | [Désastres](desastres.md) | Qu'est-ce qui casse, et qui compte les morts ? |
| VAI-EXP | [Expédition vers Creuset](expedition-vers-creuset.md) | Que dire d'un monde qu'on ne fait que croiser ? |

## Chiffres à retenir

| Sujet | Valeur (calculs de ce domaine, "local" sauf constante citée) |
|---|---|
| Un tir | 22 h de Chaudière-mère pour l'air liquide, 40 millions de thermes au gage, 13 t utiles (K-X05) |
| Un kilogramme en orbite | environ 3 100 th |
| Pression sur le culot | environ 55 bar pendant 0,82 s |
| Poussée d'un hectare de miroirs | 2,5 kN, 117 t d'eau par jour |
| Aller à la Scorie en cargo | environ 40 jours ; 3,3 jours à l'huile |
| Gain net d'un voyage de glace | environ 220 t |
| Rencontre avec Creuset | an 94, fournée 9, jour 14 (prévue) |

## Répartition des quelque 205 tirs de 71 à 94 (local)

| Emploi | Tirs |
|---|---|
| Station Haute-Forge | 52 |
| Vaisseaux et miroirs | 48 |
| Eau avant la mine | 38 |
| Matériel de mine | 28 |
| Équipages, trousses, cloches de retour | 16 |
| Expédition de 93 | 11 |
| Sondes | 5 |
| Essais et ratés | 7 |

## Règles de cadrage
Aucune radio, aucune électronique (R-M07) : on parle par chocs sur la tôle, par volets et par lampe. Aucun joint souple : tout suinte, et en apesanteur les gouttes flottent. Toute capacité sous pression a soupape, manomètre et purge (R-M10). Aucun nuage sans source (R-V04) : dans le vide, la vapeur part droit et devient neige. Au-delà de la Scorie, rien ne revient (K-X08).

## Vu depuis Hautfourneau
La ville ne voit du vide que quatre choses : la lueur et le coup du Mortier, l'étoile brève d'un disque au crépuscule, le trait d'un retour de glace, le Fanal. Le reste est affiche émaillée et livret.

## À approfondir (P3, P4)
- La culasse et les vingt-huit chambres, pièce par pièce.
- La came d'allumage des étages et ses horlogers des Cantons.
- Plan pont par pont de la station, avec les trajets d'un service de cinq tours.
- Le Grand Disque : secteur, articulation, vis sans fin, rapiéçage de grenaille.
- Fond-Blanc : puits, salle d'arrêt, sas à brosses, canon à hydrogène.
- La trousse de vide greffée sur chaque famille du bestiaire (menuaille de coque, bras de chantier orbital).
- La cloche de retour et la course entre bandes et huissiers dans la neige.
- Ce que voient Yselde et Nazaire dans la Fenêtre, sans jamais fixer l'origine des lueurs.

Liens voisins : [histoire](../histoire/conquete-du-vide.md), [techniques](../techniques/propulsion-et-air-liquide.md), [nations](../nations/README.md), [mystères](../mysteres/les-lueurs-de-creuset.md), [récits](../recits/README.md).
