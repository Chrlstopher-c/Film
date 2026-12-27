// Formes des données du récit (donnees/recit.json et dialogues.json) et de ce que le moteur demande au jeu.
export type Val = number | string | boolean
export type P3 = [number, number, number]
export interface Lieu { pos: number[]; cap?: number; rayon?: number }
/** une condition : un seul champ rempli, sauf rayon et vaut */
export interface Cond {
  atteindre?: string; rayon?: number
  agir?: { lieu: string; nom: string; /** avec les vrais gestes, c'est ce geste-là qui compte : le récit ne pose pas de cible à lui */ geste?: string }
  repeter?: { lieu: string; nom: string; n: number; delai?: number }
  rythme?: { lieux: string[]; n: number; periode: number; ouvert: number; nom: string }
  porter?: { de: string; vers: string; n: number; prendre: string; poser: string; allure: number }
  immobile?: { lieu: string; duree: number; rayon?: number; /** l'acteur que le corps abrite de son flanc gauche tant qu'il ne bouge pas */ abriter?: string }
  temps?: number; heure?: number; fini?: boolean
  drapeau?: string; vaut?: Val; non?: Cond; entre?: number[]
}
export interface Effet {
  dire?: string; ligne?: string[]; doc?: string; sequence?: string; carton?: string
  choix?: string; options?: { effets?: Effet[]; drapeau?: [string, Val] | (string | boolean | number)[] }[]; defaut?: number
  sinon?: Effet[]; si?: Cond; alors?: Effet[]
  heure?: number; plus?: number; fondu?: number; s?: number; joueur?: string; son?: string; lieu?: string; avis?: string
  payer?: (number | string)[]; gagner?: (number | string)[]; avoir?: number; drapeau?: (string | boolean | number)[]
  recharger?: (number | string)[]; boire?: number; /** remplit l'eau de la couronne */ eau?: boolean; depenser?: number; attendre?: number
}
export interface Decor { heure?: number; coupure?: boolean; purge?: number; acteurs?: Record<string, (string | number)[] | null> }
export interface Etape { id: string; objectif: string[]; lieu: string; si?: Cond; decor?: Decor; entree?: Effet[]; fin: Cond; sortie?: Effet[]; paliers?: Record<string, string>; froid?: boolean; libre?: boolean; /** faux : ce saut d'heure n'est pas du temps passé (un souvenir) */ ellipse?: boolean }
export interface Chapitre { id: string; titre: string; jours: number; decor: Decor; drapeaux: Record<string, Val>; etapes: Etape[] }
export interface Histoire { id: string; lieu: string; rayon?: number; heure?: number[]; si?: Cond; suite?: boolean; acteurs?: Record<string, (string | number)[] | null>; effets: Effet[] }
export interface Scenario {
  depart: { compte: { dette: number }; heure: number }; lieux: Record<string, Lieu>
  froid: { sources: string[]; rayon: number; duree: number; cout: number; motif: string; paliers: (number | string)[][] }
  raccourcis: { id: string; lieu: string; vers: string; nom: string }[]
  /** ceux qui sont toujours à leur poste, sauf décor contraire */ postes?: Record<string, (string | number)[]>
  chapitres: Chapitre[]; histoires: Histoire[]; examens: { id: string; pos: number[]; rayon?: number; si?: Cond }[]
}
export interface LigneDoc { g: string; d?: string; ton?: 'dette' | 'gain' | 'note' }
export interface Textes {
  qui: Record<string, { nom: string; voix: string }>; dialogues: Record<string, string[][]>
  choix: Record<string, { titre: string; options: string[] }>; documents: Record<string, { titre: string; lignes: LigneDoc[]; pied?: string }>
  cartons: Record<string, string[]>; examens: Record<string, { nom: string; lignes: string[]; apres?: Record<string, string[]> }>
}
export interface Objectif { titre: string; texte: string; pos?: { x: number; y: number; z: number } }
export interface CibleRecit { id: string; action: string; nom: string; pos: P3; rayon: number; actif: () => boolean }
export interface ActeurVoulu { piece: string; pos: P3; cap: number }
/** la part du corps dont le récit se sert, absente tant que le module du corps n'est pas là */
export interface CorpsRecit { dette: number; payer(th: number, motif: string): void; gagner(th: number, motif: string): void; recharger(part: number, source: 'poste' | 'taverne' | 'secours'): number; /** 0 à 1 */ vapeur?: number; boire(part: number): void; depenser(joules: number, garde?: number): void; remplirEau?(): void }
/** tout ce que le moteur demande au jeu ; une promesse nulle veut dire « service absent » */
export interface Hote {
  pos(): P3; /** cap du joueur en degrés */ cap(): number; vitesse(): number; heure(): number; corps(): CorpsRecit | null
  parole(qui: string, nom: string, voix: string, texte: string, duree: number): void
  /** ce qu'on voit ou entend, sans personne pour le dire */
  legende(texte: string, duree: number): void
  /** vrai quand la pelle et les caisses du quartier existent */
  vrais(): boolean
  poserPelle(): void
  corpsEtat(): unknown
  corpsReprendre(o: unknown): void
  /** ce que les autres modules inscrits veulent sauver, par nom */
  autresEtat(): Record<string, unknown> | undefined
  autresReprendre(o: Record<string, unknown>): void
  avis(texte: string, genre?: 'info' | 'dette' | 'gain' | 'danger' | 'objectif'): void
  dette(montant: number, motif: string, solde: number): void
  objectif(o: Objectif | null): void
  lire(titre: string, lignes: LigneDoc[], pied?: string): Promise<void> | null
  choix(titre: string, options: string[]): Promise<number> | null
  sequence(id: string): Promise<void> | null
  carton(titre: string, sous: string): Promise<void> | null
  fondu(v: number, s: number): Promise<void> | null
  son(nom: string, pos: P3 | null): void
  porte(lieu: string, ouverte: boolean, pos: P3): void
  geste(nom: string): void
  /** des heures ont passé hors champ */ ellipse(): void
  /** un geste est en cours (lance, burette) */ occupe(): boolean
  fixerHeure(h: number): void; coupure(oui: boolean): void; purge(v: number): void; allure(v: number): void
  teleporter(pos: P3, capDegres: number): void
  cibles(liste: CibleRecit[]): void
  acteurs(voulus: Map<string, ActeurVoulu>): void
  sauver(s: string): void
  etape(id: string): void
}
