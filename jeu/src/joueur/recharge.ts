// L'arrêt au poste : la procédure de tous les habitants (vie/poste.ts), avec le 0417 pour client.
import { avancerArret, avancerPoste, caisseDisponible, commencerArret, creerPoste, dureeArret, livraisonVapeur, nomEtape } from '../vie/poste.ts'
import type { Client, Poste } from '../vie/poste.ts'
import type { Rue } from '../vie/reseau.ts'
import { GABARIT, PRIX } from './lois.ts'
import type { CorpsJoueur } from './lois.ts'

/** sous ce seuil, le poste injecte : la règle de tous (vie/poste.ts) */
export const SEUIL_VAPEUR = 0.8
/** on ne rend une caisse que presque vide ; au retour du quart, de quoi tenir la veille à 12 W (K-E11) */
export const seuilCaisse = (heure: number) => heure >= 5 && heure < 12 ? 0.5 : 0.15
const muet = () => { }
export const creerRue = (): Rue => ({ id: 0, nom: '', vanneOuverte: true, veine: 10, capillaire: 4, tension: 110, lumiere: 1, temperatureAlcove: 20 })
export const ETAPES: Record<string, string> = { adossement: 'dos à la borne', livret: 'livret dans la tirette', lecture_cadrans: 'le postier lit vos cadrans', saisie_caisse: 'prise de la caisse', deverrouillage: 'verrou de batterie', extraction: 'caisse sortie', noria: 'le râtelier tourne', brossage: 'cornes brossées', epreuve: 'caisse éprouvée', amenee: 'caisse amenée', engagement: 'caisse engagée', lance: 'la lance descend', temps_bas: 'la pression monte', contact: 'couteau enclenché', graissage_cornes: 'graissage', temps_haut: 'dernier temps', fermeture: 'lance relevée', poincon: 'poinçon', purge: 'purge', retrait: 'retrait', depart: 'décrochez' }

export interface Offre { vapeur: boolean; caisse: boolean; prix: number; texte: string; refus: string }
/** ce que ce poste peut vendre à ce corps, ou pourquoi il ne vend rien */
export function offre(c: CorpsJoueur, p: Poste, rue: Rue): Offre {
  const veutV = c.vapeur < SEUIL_VAPEUR, veutC = c.batterie < seuilCaisse(c.heure), v = veutV && livraisonVapeur(p) > 0, k = veutC && caisseDisponible(p, rue) >= 0
  const prix = (v ? PRIX.injection : 0) + (k ? PRIX.caisse : 0)
  const texte = [v ? `injection ${PRIX.injection} th` : '', k ? `caisse ${PRIX.caisse} th` : ''].filter(Boolean).join(', ')
  const pc = (x: number) => Math.round(x * 100)
  const refus = v || k ? '' : !veutV && !veutC ? `Cuve ${pc(c.vapeur)} %, caisse ${pc(c.batterie)} %. Rien à vendre.` : veutV && !veutC ? 'Poste vide : plus de vapeur en réserve.' : 'Râtelier coupé : aucune caisse chargée.'
  return { vapeur: v, caisse: k, prix, texte, refus }
}

// le râtelier et le tampon du poste du joueur se rechargent comme les autres, même quand il est loin (secondes de jeu)
const postes = new Map<string, { p: Poste; vu: number }>()
export function posteDuJoueur(cle: string, maintenant: number, rue: Rue): Poste {
  let e = postes.get(cle); if (!e) postes.set(cle, e = { p: creerPoste(postes.size, 0, 0), vu: maintenant })
  if (maintenant > e.vu) avancerPoste(e.p, maintenant - e.vu, rue, muet, 0)
  e.vu = maintenant; return e.p
}

export class Arret {
  private livret; private client: Client; private c: CorpsJoueur; private rue: Rue
  poste: Poste; s = 0
  constructor(c: CorpsJoueur, poste: Poste, rue: Rue, seuil = seuilCaisse(c.heure)) { this.c = c; this.poste = poste; this.rue = rue; this.livret = c.feuillet(); this.client = { id: 0, corps: c.reserves, livret: this.livret, seuilCaisse: seuil } }
  commencer(): boolean {
    if (!commencerArret(this.poste, this.client, GABARIT, this.rue, this.c.jour, this.c.heure * 3600, muet, 0)) return false
    this.c.percerInterets(); return true
  }
  get duree() { return dureeArret(this.poste) }
  get etape() { return nomEtape(this.poste) }
  /** dt en secondes de jeu ; vrai quand on peut repartir */
  avancer(dt: number): boolean {
    const fini = avancerArret(this.poste, this.client, GABARIT, dt, this.c.jour, this.c.heure * 3600, muet, 0); this.s += dt
    this.c.reporter(this.livret); return fini
  }
  /** parti avant la fin : ce qui est percé reste dû, le reste ne l'est pas */
  quitter() { const p = this.poste; p.client = -1; p.s = 0; p.etape = 0; p.caisseChoisie = -1; this.c.reporter(this.livret) }
}
export { avancerPoste, creerPoste }
