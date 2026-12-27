// Ce qu'un passant répond quand on l'arrête : son métier d'abord, et ce que sa cuve ou la rue l'obligent à dire.
export interface Parleur {
  /** métier inscrit au registre, ou espèce, ou pièce */ metier: string; espece: string
  /** bar dans sa cuve, 0 sans cuve ou inconnu */ bar: number
  enFile: boolean
}

const COMMUNS = [
  'La journée inscrit quatorze. Le livret en prend quinze et six dixièmes.',
  'Un seau de braise : un therme et demi. On le prend à deux.',
  'La burette à la Jarre : quatre dixièmes. Froide, elle ne coule pas.',
  'Quatre minutes au poste. La file, c’est en plus.',
]
const LIGNES: Record<string, string[]> = {
  porteur: ['Poussez-vous. Quarante kilos sur le dos.', 'Le quai compte à la caisse. Au pas, rien.'],
  chauffeur: ['La trois tire mal. Jetez à gauche.', 'Le charbon en tas fume et ne chauffe pas. En nappe.'],
  soutier: ['La cendre sort avant le quart, ou la grille étouffe.', 'Poussez pas, le bac est plein.'],
  ajusteur: ['Un rivet de coude : trois dixièmes, sans tampon.', 'Votre coude gauche claque. Série III : graissez avant qu’il grippe.'],
  coursier: ['Pli pour le Guichet. Pas le temps.', 'Quatre mètres à la seconde. Écartez-vous.'],
  veilleur: ['Porte à vingt-deux heures. Après, c’est dehors.', 'Moins vingt-cinq cette nuit. Pas sous un porche.'],
  eulalie: ['Burette à quatre dixièmes. La louche à un dixième.', 'On ne dort pas sur mon comptoir. L’alcôve, deux thermes.'],
  huissier: ['Matricule. La Marque d’abord.', 'Six thermes la visite. Restez en marche.'],
  vannier: ['Trente-six tours pour fermer la Veine. Je les connais.', 'Un plomb rompu, douze thermes. Regardez, ne touchez pas.'],
  'émailleur': ['Une plaque fêlée au four, et la journée est à refaire.'],
  trieur: ['Le laiton d’un côté, le fer de l’autre. Le Magasin recompte.'],
  'soudeur-riveur': ['Trois diamètres entre deux rivets. Moins, la tôle se fend.'],
  'mouleur au sable': ['Sable sec, la pièce pique. Sable mouillé, elle souffle.'],
  'ébarbeur': ['Une bavure oubliée coupe un joint. On me le retient.'],
  emboutisseur: ['Un doigt sous la presse, c’est une greffe au livret.'],
  'tourneur de vis': ['Filet à cinquante-cinq degrés. Autre chose, au rebut.'],
  'releveur de compteurs': ['Chaque injection marque la borne. Je relève la borne.'],
  'compteur de gaine': ['La gaine fuit au deuxième raccord. Je l’ai écrit trois fois.'],
  'aide de guichet': ['La fente se ferme à la frappe. Après, c’est demain.'],
  portefaix: ['Cent kilos à deux bras, tant que la cuve tient neuf bar.'],
  apprenti: ['J’apprends la charge. Les caisses tombées, on me les retient.'],
  'sans numéro': ['Pas de numéro, pas de livret. La borne ne m’ouvre pas.', 'Je marche pour tendre le ressort. Trente heures, pas une de plus.'],
  postier: ['Le dos à la borne. Livret dans la tirette.', 'Vapeur un therme, caisse deux. Pas de marchandage.'],
}
// pièces et espèces qui parlent comme un métier déjà écrit
const PAREILS: Record<string, string> = { demi_corps: 'sans numéro', chimere: 'sans numéro', ouvre_serie_vii: '', ouvre_serie_v: '', ouvre_serie_iii: '', commun: '', grand_corps: 'portefaix', grosse_tete: 'compteur de gaine' }

/** rend une fonction (rang, coupure, heure) -> réplique, ou null si cet Ouvré n'a rien à dire (personnage du récit) */
export function repliques(q: Parleur): ((rang: number, coupure: boolean, heure: number) => string) | null {
  const cle = LIGNES[q.metier] ? q.metier : PAREILS[q.espece] ?? q.espece, L = cle === '' ? COMMUNS : LIGNES[cle]
  if (!L) return null
  return (rang, coupure, heure) => {
    // ce qui presse passe devant le métier, une fois sur deux
    if (rang % 2 === 0) {
      if (coupure) return 'La dynamo est arrêtée. Au brasero, avant que les joints gèlent.'
      if (q.enFile) return 'Chacun son tour. La lance n’en sert qu’un.'
      if (q.bar > 0 && q.bar < 8) return `Cuve à ${Math.max(4, Math.round(q.bar))} bar. Je vais au poste.`
      if ((heure >= 22 || heure < 4) && cle !== 'veilleur') return 'À cette heure, la cuve se garde. Rentrez.'
    }
    return L[(rang >> 1) % L.length]
  }
}
