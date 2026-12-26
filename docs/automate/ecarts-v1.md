# Écarts entre la V1 du 0417 et le canon

Audit de `personnages/0417/v1/build.py` au regard des règles. La V1 est une étude de style : l'image est bonne, la machine est fausse. La V2 corrige ce tableau, dans cet ordre.

**Écart majeur : la V1 est à moitié humaine, ce que R-B01 interdit désormais.** La moitié gauche est entièrement remplacée par le fer noir de série III (K-C03) ; peau, pilosité, œil organique, cuir et tissu disparaissent (R-B02).

| # | Constat sur la V1 | Règle | Correction V2 |
|---|---|---|---|
| 1 | Les 10 roues du hublot sont posées à l'œil. Modules de 0,90 à 1,21 mm, tous hors norme. Entraxes faux : 30,3 mm au lieu de 33,5 entre les roues 0 et 1, 33,4 au lieu de 35,0 entre 0 et 4, 18,4 au lieu de 16,0 entre 6 et 8. Les roues s'interpénètrent ou ne se touchent pas | R-M02, K-M01, K-M02 | Reconstruire le train calculé dans [train-de-rouage](regulateur/train-de-rouage.md) |
| 2 | Rien ne tourne | R-D03 | Piloter tout le train depuis un seul paramètre, avec les rapports exacts |
| 3 | Le vérin de mâchoire est une tige inerte, sans pivot ni moteur | R-M01 | Mécanisme de [machoire](tete/machoire.md) |
| 4 | Ni accumulateur, ni batterie, ni multiplicateur dans le dos : les cheminées ne sortent de nulle part | R-M01, K-E07, K-E10 | Berceau dorsal complet : [ossature](ossature/README.md) et [énergie embarquée](energie-embarquee/README.md) |
| 5 | Le bras droit mécanique n'existe pas : la spallière cache une manche vide de toute mécanique | K-C03 | [Bras](bras/README.md) et [main](main/README.md) articulés, manche droite supprimée |
| 6 | L'engrenage de la spallière est décoratif | R-M02 | Le relier au rotor d'épaule ou le retirer |
| 7 | Tuyaux du cou sans contenu défini | R-M05 | Affectation tuyau par tuyau : [tuyauterie-du-cou](vapeur-et-echappement/tuyauterie-du-cou.md) |
| 8 | Le tuyau du manomètre entre dans le col sans raccord ni vanne | R-M08, R-M10 | Prise de pression, vanne d'isolement, raccord démontable |
| 9 | Cadrage en buste seulement, pas de jambe droite mécanique | K-C03 | Corps entier, avec la [jambe](jambe/README.md) |
| 10 | Aucun graisseur ni bouchon de purge | R-M08 | [Plan de graissage](entretien-et-pannes/plan-de-graissage.md) |
| 11 | Une seule mention de propriété, au front ; aucune pièce numérotée | R-S02 | Numéro de série sur chaque pièce |
| 12 | Décor réparti au hasard, vapeur à peine visible | R-D02, R-V04 | Décor construit depuis le [kit d'architecture](../ville/architecture/README.md) |

## Ce que la V1 a validé
- Le visage coupé en deux : identité immédiate.
- La palette laiton et cuivre contre fond sombre.
- La simulation de tissu, réutilisable pour les capes en toile goudronnée.
