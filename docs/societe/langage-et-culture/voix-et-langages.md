# SOC-CULT-VOIX : Voix et langages

Sous-système : [Langage, corps et culture](README.md). Constantes : K-E03, K-E06, K-E10, K-P08, K-C05, K-T01, K-V04. Règles : R-B01, R-B05, R-M01, R-M07, R-M10.

## Fonction
Quatre canaux portent le sens d'un Ouvré à un autre : l'anche, le sifflet, le choc et la vapeur. Le choix dépend de la distance, du bruit, du prix et de qui écoute. Un chauffeur passe d'un canal à l'autre au milieu d'une phrase sans y penser.

Cinq questions (R-M01). Source : batterie pour le soufflet (K-E10), accumulateur pour le sifflet et les purges, bras pour les coups. Transformation : anches, fentes, tôles frappées. Mouvement : soufflet, soupapes, doigts. Rejet : son, buée. Entretien : brosse à anches, clé de purge, l'ami qui graisse.

## Principe
La parole d'un gabarit est celle de la [mâchoire](../../automate/tete/machoire.md) : un soufflet, seize anches de 220 à 807 Hz, un clapet qui colore la voyelle. Le [peigne d'écoute](../../automate/tete/oreille-et-hublot.md) ne reconnaît que les notes : **le mot est dans la note, l'humeur dans la couleur.** Les codes 25 à 28 du [cahier de cames](../../automate/regulateur/cahier-de-cames.md) choisissent en plus un des quatre timbres de registre.

Deux limites en découlent.

**Parler chauffe la tête.** Clapet ouvert, l'air va aux anches ; fermé, à la chemise d'eau. Un bavard ne refroidit plus son régulateur et approche les 60 °C (K-T01). Les longues conversations se tiennent la nuit, au repos. Au travail, on coupe court.

**La forge couvre la voix.** Le soufflet donne 0,96 W pneumatique ; avec 1 % rendu en son (local), 92 dB à 1 m et 72 dB à 10 m. Devant un marteau-pilon à 90 dB au poste de travail (local), la voix ne passe plus au-delà de 1,2 m. D'où les signes de travée et les coups.

Le courant coûte peu : une heure de parole à 6 W prend 6 Wh, 2 % d'une caisse de 300 Wh. La vapeur coûte cher. La rue résume : on cause à la batterie, on crie au livret.

## Pièces

### SOC-CULT-VOIX-01 La phrase d'anches

| Champ | Valeur |
|---|---|
| Fonction | Dire, nommer, marchander |
| Matière | Seize anches de laiton sur sommier de porcelaine, pilotées par seize relais |
| Cotes | Une syllabe = une ou deux notes ; 3 syllabes par seconde |
| Comportement | La mâchoire bat à 3 Hz ; les fins de phrase ferment le clapet, la couronne reprend |
| Usure | Calamine sur les graves ; une note morte troue tous les mots qui la portent |
| Son | Harmonium à attaque franche, avec le double souffle du soufflet dessous |
| Défaillance | Une anche muette : le locuteur contourne le mot, et l'on entend des périphrases |

Chaque Ouvré a une note faible. Ses proches la connaissent et complètent le mot avant qu'il ne l'ait fini ; un inconnu demande de répéter. Perdre sa périphrase habituelle, après un ramonage, fait croire à un voisin qu'on lui parle avec la voix d'un autre. Les Grands-Corps nouveaux ne disposent que de quatre timbres et de peu de mots gravés ([petites coulées](../../bestiaire/gabarits/petites-coulees.md)).

### SOC-CULT-VOIX-02 Le sifflet d'appel

| Champ | Valeur |
|---|---|
| Fonction | Appeler au-delà de la voix |
| Matière | Laiton, fente annulaire, piquage sur la soupape dorsale |
| Cotes | Ø 8 mm ; clapet à levier sous l'aisselle droite ; 10 g de vapeur par seconde (LAN-SIG, local) |
| Comportement | Un coup bref d'une demi-seconde, puis attente de la réponse |
| Usure | Auréole de tartre autour de la fente, levier poli |
| Son | Note aiguë, portée d'un quai à l'autre |
| Défaillance | Clapet qui ne se referme pas : la charge part en un long cri, et le manomètre tombe sous les yeux de tous |

Un appel de 0,5 s prend 5 g sur les 0,76 kg d'une charge (K-E03), soit une seconde de pleine force sur 160 (K-E06). Cent appels par jour font 0,5 kg utile, soit 0,66 kg facturés (K-P08) : les deux tiers d'un therme. On reconnaît les riches à ce qu'ils sifflent long. Siffler quelqu'un sans rien avoir à lui dire est une grossièreté : il a levé la tête, et la vapeur est partie pour rien.

### SOC-CULT-VOIX-03 Les coups de carter

| Champ | Valeur |
|---|---|
| Fonction | Parler sans que personne d'autre entende |
| Matière | Une phalange contre la tôle de l'autre, métal contre métal |
| Cotes | Contact obligatoire ; portée utile 1 m dans le bruit de rue (local) |
| Comportement | Un coup : oui. Deux : non. Grattement long : attends. Trois coups serrés : on nous écoute |
| Usure | Cercle poli de 3 cm sur la hanche gauche des habitués, là où l'on frappe |
| Son | Tic sec qu'on ne perçoit qu'en touchant la même tôle |
| Défaillance | Tôle cabossée ou calfeutrée : le coup est sourd, le sens se perd |

Le choc court dans le métal à 5 100 m/s et meurt dans le premier joint de toile. Aucune oreille d'huissier ne le capte sans toucher l'un des deux. Les couples y ajoutent des appuis : une pression tenue veut dire « je reste ». Les signaux de conduite, eux, portent à six rues et sont publics (LAN-SIG, COM-RUM).

### SOC-CULT-VOIX-04 La langue des purges

| Champ | Valeur |
|---|---|
| Fonction | Dire l'humeur et la douleur sans les mots |
| Matière | Robinet de purge du tronc (R-M10), ajutage de bronze |
| Cotes | Ø 3 mm, 9 bar absolus : environ 9 g/s (formule de Napier, local) |
| Comportement | Jet bref de 0,3 s : juron (3 g). Longue plainte blanche : joint qui fait mal. Deux bouffées : salut |
| Usure | Trace blanche verticale sous l'ajutage, vert-de-gris à la bride |
| Son | « Tchit » sec ou long chuintement |
| Défaillance | Purge grippée : on ne peut plus jurer qu'à la voix, donc plus fort |

Le [Bras de forge](../../bestiaire/main-d-oeuvre/bras-de-forge.md) jure ainsi, le [Bras de poutre](../../bestiaire/main-d-oeuvre/bras-de-poutre.md) salue par ses genoux. À −9 °C (K-V04), le panache reste visible à un mètre et trahit l'auteur : les jurons contre la Fonderie se lâchent sous les grilles.

### SOC-CULT-VOIX-05 Les signes de travée

| Champ | Valeur |
|---|---|
| Fonction | Travailler à plusieurs dans le vacarme |
| Matière | Les bras et un outil tenu |
| Cotes | Lisibles à 30 m ; six signes, les mêmes dans tous les ateliers des Presses (local) |
| Comportement | Poing fermé levé : arrêt. Avant-bras à plat : doucement. Deux cercles : relever la pression. Paume tournée deux fois : coupe la vanne. Outil pointé au sol : je descends. Coude frappé : Huissier |
| Usure | Capot d'avant-bras noirci sur sa face montrée |
| Son | Aucun, sinon le coude frappé |
| Défaillance | Bras en panne : on passe le signe à un voisin, qui le répète avec un retard que tous comptent |

Le « coude frappé » ne figure dans aucun règlement. Tous les nouveaux l'apprennent le premier jour, du voisin de droite.

### SOC-CULT-VOIX-06 Le parleur à lame

| Champ | Valeur |
|---|---|
| Fonction | Parler quand les anches sont cassées et le ramonage impayable |
| Matière | Lame d'acier de scie, chariot de bronze à seize crans, levier à doigt de pincement |
| Cotes | Lame 0,4 mm ; longueur libre 39 mm (220 Hz) à 20 mm (807 Hz) |
| Comportement | On pousse le chariot au cran, on presse le levier : une note. Une syllabe par seconde |
| Usure | Crans polis, lame limée pour se réaccorder |
| Son | « Poinn » bref, métallique, que le peigne des autres lit sans peine |
| Défaillance | Lame fêlée : toutes les notes montent, la phrase devient incompréhensible |

La fréquence d'une lame encastrée vaut f = 0,1615 × h × √(E/ρ) / L². Les muets parlent trois fois plus lentement que les autres, et la file les attend ou ne les attend pas. Il se fabrique en une soirée avec une lame de rebut ; la Fonderie vend le ramonage.

## Montage d'un dialogue, dans l'ordre
1. Regard et posture : on se tourne avant de parler. Au 0417, on se place à droite, côté peigne.
2. Distance : au-delà de 1 m en atelier, signe de travée ; au-delà de 30 m, sifflet.
3. Phrase courte, clapet refermé entre deux, pour la tête.
4. Si un Huissier approche : coups de carter.
5. Réponse attendue : deux coups, ou un volet qui claque.

## Pannes et réparation de fortune
- Anche calaminée : brosse, deux passes dans le sens de la lame.
- Soufflet crevé : on parle en poussant l'air avec un soufflet de forge tenu contre la grille, à deux.
- Sifflet bloqué ouvert : une cale de laiton dans le levier, enfoncée au marteau.
- Purge grippée : graisse tiède et patience ; forcer la clé arrache la bride (R-M08).

## Pour la 3D
Générateurs : anches par loi de longueur, chariot cranté, fentes annulaires ([générateurs](../../production/pipeline/generateurs-parametriques.md)). Animation : mâchoire 0 à 25° à 3 Hz, couronne en opposition avec 1 s de retard ; purge en 8 images, dissipation en 24. Chaque signe de travée est un cycle réutilisable. Son : chaque canal a sa couche, mixable selon la distance ([ambiances](../../image-et-son/son-et-mouvement/ambiances-par-strate.md)).

## Un détail qui raconte
Au parleur à lame de Dix-Crans, une porteuse, un cran est bouché à la brasure : le septième. Elle évite depuis tous les mots qui demandent cette note. La rue en a dressé la liste : un nom d'appel y figure.
