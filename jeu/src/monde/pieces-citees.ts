// Ce que les modules citent dans les pièces : pivots, cycles et ancres. L'essai essais/pieces vérifie chaque nom
// dans le .bin ; un .bin absent est sauté (le module garde alors son volume de remplacement).
export interface Citation { os?: string[]; clips?: string[]; /** « genre » ou « genre:cote » */ ancres?: string[] }

/** les sept insignes : pivot de la pièce pour chaque marque du corps */
export const INSIGNES = { bras: 'premier_ecrou', moule: 'poche_de_tole', fonderie: 'plastron', insolvables: 'goupille', souffleurs: 'mousqueton', commune: 'dent', fiche: 'fiche' } as const
/** règle : les goupilles que le jeu déplace ; les 28 et 29 sont soudées au trente-neuvième trou */
export const GOUPILLES = Array.from({ length: 28 }, (_, i) => `goupille_${String(i).padStart(2, '0')}`)
/** un porteur qui a déjà sa pelle au bras n'en reçoit pas une seconde */
export const PELLE_AU_BRAS = ['pelle', 'rouleau_pelle']

export const CITEES: Record<string, Citation> = {
  insignes_de_corps: { os: Object.values(INSIGNES), clips: ['repos'] },
  regle_des_quarante: { os: [...GOUPILLES, 'goupille_28', 'goupille_29', 'volet'], clips: ['ouvre'] },
  pince_ouverte: { clips: ['repos', 'ferme', 'ouvre'] },
  collier_a_vis: { clips: ['repos', 'ouvre', 'ferme'] },
  haie_membre: { clips: ['repos', 'marche', 'controle'] },
  sceau_des_trente_et_un: { clips: ['scelle'] },
  pelle_charbon: { ancres: ['main:droite', 'main:gauche'] },
  burette: { ancres: ['main:droite'] },
  livret: {},
  cuve_petite: {},
  seau_charbon: {},
  caisse_fer: {},
  anselme: { clips: ['repos', 'marche', 'travail', 'recharge', 'abriter', 'abrite', 'boire'], ancres: ['main:droite', 'main:gauche'] },
  soixante_deux: { ancres: ['main:gauche'] },
  ajusteur: { ancres: ['main:gauche'] },
  chauffeur: { os: ['pelle'] },
  tisonne: { os: ['rouleau_pelle'] },
  bras_de_forge: { clips: ['repos', 'travail', 'parle', 'froid'] },
}
