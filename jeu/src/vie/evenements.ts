/** Ce que la simulation publie. Le rendu, le son et le récit lisent, ils ne modifient pas. */
export type TypeEvenement =
  | 'heure' | 'sirene' | 'purges' | 'criee' | 'pause_eau' | 'tour_mort' | 'porte' | 'jour'
  | 'arret_debut' | 'arret_etape' | 'arret_fin' | 'injection' | 'echange' | 'poste_en_panne' | 'poste_retabli'
  | 'vanne_fermee' | 'vanne_ouverte' | 'habitant_arrete' | 'habitant_reparti' | 'secours' | 'gele'
  | 'fuite' | 'saisie' | 'refonte' | 'journee_inscrite';

export interface Evenement {
  type: TypeEvenement;
  /** Secondes de jeu depuis le jour 0 à minuit. */
  t: number;
  habitant?: number;
  poste?: number;
  rue?: number;
  /** Voix de sirène 1..6, heure ronde, montant en millithermes, selon le type. */
  valeur?: number;
  /** Étape de l'arrêt, équipe, cause de l'arrêt. */
  nom?: string;
}

export type Publier = (e: Evenement) => void;
