// Ce que chaque module offre aux autres. Un service absent vaut undefined : toujours tester avant d'appeler.
import type * as THREE from 'three'
import type { Pose } from '../monde/chargeur'
import type { Vie } from '../vie/index.ts'
import type { Cible } from './bus'
/** tout module dont l'état doit survivre à une sauvegarde l'inscrit ici : le récit les appelle tous */
export interface Sauvable { etat(): any; reprendre(etat: any): void }
export interface Services { sauvables?: Record<string, Sauvable>; vie?: Vie; corps?: Corps; ihm?: Ihm; foule?: Foule; trafic?: Trafic; particules?: Particules; pancartes?: Pancartes; son?: Sonorisation; recit?: Recit; sequences?: Sequences; interactions?: Interactions }
/** l'énergie et la dette du 0417, calculées comme celles des autres habitants */
export interface Corps {
  /** 0 à 1 : pression de cuve, charge de batterie, ressort, eau, huile */ vapeur: number; batterie: number; ressort: number; eau: number; huile: number
  /** thermes dus à la Fonderie */ dette: number; /** thermes en poche */ jetons: number; /** 0.25 à 1 : vitesse propre, affichage et gestes ralentissent avec elle */ cadence: number; /** °C */ temperature: number
  payer(thermes: number, motif: string): void; gagner(thermes: number, motif: string): void; recharger(part: number, source: 'poste' | 'taverne' | 'secours' | 'collier'): number; boire(part: number): void; depenser(joules: number): void; lignes: { jour: number; heure: number; motif: string; montant: number }[]
  /** jetons de la main à la main, hors livret (négatif : il paie comptant, false s'il n'a pas de quoi) */ crediter?(jetons: number, motif: string): boolean
  /** true si le corps peut payer, à crédit ou comptant */ peutPayer?(thermes: number): boolean
  /** kg qu'une main lève à cette pression */ readonly capaciteMain?: number
  /** pour la sauvegarde */ etat?(): any; reprendre?(etat: any): void
}
export interface Ihm {
  racine: HTMLElement
  invite(texte: string | null, touche?: string): void
  soustitre(qui: string, texte: string, secondes: number): void
  avis(texte: string, genre?: string): void
  /** pose une question ; rend l'indice choisi, -1 si l'on s'en va */ choix(titre: string, options: string[]): Promise<number>
  /** ouvre un document à lire (livret, affiche, plaque) ; se résout à la fermeture */ lire(titre: string, lignes: { g: string; d?: string; ton?: 'dette' | 'gain' | 'note' }[], pied?: string): Promise<void>
  /** 0 image, 1 noir */ fondu(valeur: number, secondes: number): Promise<void>
  /** bandes de cinéma, sans jauges */ cinema(oui: boolean): void
  carton(titre: string, sous?: string, secondes?: number): Promise<void>
}
export interface Acteur { id: number; nom: string; espece: string; piece: string; pose: Pose; pos: THREE.Vector3; cap: number; libre: boolean; dire(texte: string, voix?: string): void; regarder(p: THREE.Vector3 | null): void; jouer(cycle: string): void; /** marche jusqu'à un point, true si arrivé */ aller(p: THREE.Vector3, vitesse?: number): Promise<boolean>; /** rend l'acteur à sa vie */ relacher(): void; /** pose sans marcher (séquences) */ placer?(p: THREE.Vector3, cap: number, echelle?: number): void }
export interface Foule { acteurs: Acteur[]; proche(p: THREE.Vector3, rayon: number): Acteur[]; /** crée un acteur hors simulation */ creer(piece: string, nom: string, p: THREE.Vector3, cap: number): Acteur; retirer(a: Acteur): void; /** prend la main sur l'habitant le plus proche de cette pièce */ emprunter(piece: string, p: THREE.Vector3): Acteur | null }
export interface Trafic { vehicules: { nom: string; pose: Pose; pos: THREE.Vector3; vitesse: number }[]; /** arrête ou relance une ligne */ ligne(nom: string, marche: boolean): void; /** fait venir un rouleur (porteuse_de_vapeur, colmateuse) au plus près d'un point ; false s'il ne peut pas venir */ appeler?(nom: string, position: THREE.Vector3): boolean }
export interface Particules { bouffee(p: THREE.Vector3, genre: string, force?: number, d?: THREE.Vector3): void; chute: 'cendre' | 'neige' | 'rien'; densite: number }
export interface Pancartes { id(p: THREE.Vector3, d: THREE.Vector3, max?: number): string | null; montrer(id: string, p: THREE.Vector3, d: THREE.Vector3, largeur: number): void; /** le texte d'une pancarte, pour l'interface */ texte?(id: string): { g: string; d?: string }[] | null }
export interface Sonorisation { jouer(nom: string, p?: THREE.Vector3 | null, volume?: number): void; demarrer(): Promise<void>; volume(v: number): void }
export interface Recit { etape: string; objectif: { titre: string; texte: string; pos?: { x: number; y: number; z: number } } | null; drapeaux: Record<string, number | string | boolean>; allerA(etape: string): void; sauver(): string; charger(s: string): void }
export interface Sequences { jouer(id: string): Promise<void>; enCours: string | null; passer(): void }
/** ce que le joueur peut viser : ancres des pièces, habitants, objets posés par le récit */
export interface Interactions { cible: Cible | null; ajouter(c: { action: string; nom: string | (() => string); pos: THREE.Vector3; rayon?: number; info?: Record<string, any>; actif?: () => boolean }): () => void }
