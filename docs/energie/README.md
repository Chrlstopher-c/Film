# ENE : Énergie de la cité

Domaine P1. Constantes : [03-constantes.md](../00-canon/03-constantes.md). Règles : [02-regles.md](../00-canon/02-regles.md).

## Rôle

Le domaine suit la houille depuis son déchargement jusqu'au dos du client d'un poste de recharge. Il dit qui la brûle, par quels tuyaux et quels câbles la chaleur monte, qui peut la couper et comment elle finit poinçonnée sur un livret. Il rend aussi ce qui reste : cendre, suie, condensats, pertes de ligne.

## Enchaînement des sous-systèmes

```mermaid
flowchart TD
    FLUX["Charbon, eau et cendres"] -->|"240 t/h de houille, eau adoucie"| CHAU["Chaudière-mère"]
    CHAU -->|"cendre et suie"| FLUX
    CHAU -->|"1 800 t/h à 16 bar"| VAP["Réseau de vapeur"]
    VAP -->|"condensats, 45 %"| FLUX
    VAP -->|"860 t/h sur la Veine"| ELEC["Réseau électrique"]
    VAP -->|"470 t/h sur la Veine"| POSTE["Postes de recharge"]
    ELEC -->|"110 V continu"| POSTE
    POSTE -->|"échappement à 4 bar"| VAP
    POSTE -->|"trous au livret"| DETTE["Dette des Ouvrés"]
```

## Sous-systèmes et fiches

| Sous-système | Ce qu'il fait | Fiches |
|---|---|---|
| [Charbon, eau et cendres](charbon-eau-cendres/README.md) | apporte et retire | [arrivée du charbon](charbon-eau-cendres/arrivee-du-charbon.md), [eau et adoucissement](charbon-eau-cendres/eau-et-adoucissement.md), [évacuation des cendres](charbon-eau-cendres/evacuation-des-cendres.md), [métiers de la suie](charbon-eau-cendres/metiers-de-la-suie.md) |
| [Chaudière-mère](chaudiere-mere/README.md) | brûle et distribue | [foyers et grilles](chaudiere-mere/foyers-et-grilles.md), [corps de chauffe](chaudiere-mere/corps-de-chauffe.md), [salle des vannes](chaudiere-mere/salle-des-vannes.md), [cheminées et tirage](chaudiere-mere/cheminees-et-tirage.md), [équipes de chauffe](chaudiere-mere/equipes-de-chauffe.md) |
| [Réseau de vapeur](reseau-vapeur/README.md) | transporte, détend, compte | [artères](reseau-vapeur/arteres.md), [veines et capillaires](reseau-vapeur/veines-et-capillaires.md), [vannes](reseau-vapeur/vannes.md), [purges, fuites et dilatation](reseau-vapeur/purges-fuites-et-dilatation.md), [comptage](reseau-vapeur/comptage.md) |
| [Réseau électrique](reseau-electrique/README.md) | change la vapeur en courant | [dynamos de district](reseau-electrique/dynamos-de-district.md), [câbles et tableaux](reseau-electrique/cables-et-tableaux.md), [éclairage public](reseau-electrique/eclairage-public.md), [pertes et pannes](reseau-electrique/pertes-et-pannes.md) |
| [Poste de recharge](poste-de-recharge/README.md) | recharge et facture | [façade et borne](poste-de-recharge/facade-et-borne.md), [râtelier à batteries](poste-de-recharge/ratelier-a-batteries.md), [bras d'injection](poste-de-recharge/bras-d-injection.md), [caisse et livret](poste-de-recharge/caisse-et-livret.md), [alimentation du poste](poste-de-recharge/alimentation-du-poste.md), [rituel des quatre minutes](poste-de-recharge/rituel-des-quatre-minutes.md), [le postier vivant](poste-de-recharge/le-postier-vivant.md) |

## Cinq choses à retenir

1. **La ville a très peu d'avance.** Feux éteints, l'eau chaude des 56 chaudières tient 2 min 40 au-dessus de 10 bar. En fin d'hiver, le Tas de charbon ne garde que 9 h 20 de feu, et la clause de péage de la Ligue échoit maintenant.
2. **La pression est un rang.** Artères à 16 bar, Veines à 10, Capillaires à 4 (K-N06). Chaque détente ajoute un volant à fermer. Un seul Vannier prive un secteur en un peu plus de dix minutes ; les hauts étages ont en plus une tringle qui échappe aux équipes du bas.
3. **Le même kilo est vendu deux fois.** Le surpresseur d'un poste rejette dans le Capillaire de quoi chauffer 23 alcôves, que leurs occupants paient à la nuit.
4. **Le courant ne voyage pas loin.** En continu, personne ne change la tension : 172 salles de dynamos, sous la chaussée, servent les postes à moins de 250 m. À la relève du soir, les râteliers prennent presque tout et les ruelles s'éteignent les premières.
5. **La dette est faite de trous.** Un poste vend 1 kg pour 0,76 kg utiles (K-P08), perce un rond, un carré, une fente, et le solde d'un jour travaillé reste négatif (K-A07). Le postier qui sert est lui-même endetté.

## Ce qui n'est pas tranché ici

La Chaudière-mère est-elle vivante : réponse réservée (R-F10). Les indices sont dans [sa page](chaudiere-mere/README.md) ; aucune fiche du domaine n'en fait une preuve.
