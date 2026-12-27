/** La Vie : assemble horloge, réseau, postes, habitants et circulation. new Vie(graine, quartier), avancer(dt), sauver(), charger(). */
import { Hasard } from './hasard.ts';
import { Horloge, JOUR, HEURE, DUREE_JOUR_REELLE, debutService } from './horloge.ts';
import type { Evenement } from './evenements.ts';
import { Graphe, Circulation } from './navigation.ts';
import {
  BORNE, REPOS, TRAVAIL, VEILLE, DELAI_GEL_S, RESSORT_S, cadence, causeArret, consommer, creerCorps, echangerBatterie,
  injecter, remonter, remplirEau, BATTERIE_WH,
} from './energie.ts';
import type { Effort } from './energie.ts';
import { ALCOVE, BURETTE, ECHANGE, INJECTION, JOURNEE, SAISIE, cloreJour, inscrire, creerLivret } from './dette.ts';
import { Reseau, temperatureDehors } from './reseau.ts';
import {
  NB_CAISSES, avancerArret, avancerPoste, caisseDisponible, commencerArret, creerPoste, livraisonVapeur, meilleureCaisse, puiserVapeur,
} from './poste.ts';
import type { Poste } from './poste.ts';
import { ESPECES, Habitant, decider, phaseService, seuilBatterie } from './habitants.ts';
import type { But, Situation } from './habitants.ts';
import { genererHabitants } from './affluence.ts';
import type { Quartier, TypeLieu } from './affluence.ts';
import { arrondir, deplier, naissance, replier } from './sauvegarde.ts';

export interface OptionsVie { dureeJour?: number; heureDepart?: number }

const PERIODE_ESPRIT = 10; // s de jeu entre deux décisions d'un même habitant
const PAS_MAX = 0.5;       // s réelles par sous-pas
const ECART_FILE = 0.9;
const DETOUR_FONTAINE = 25; // m : au-delà, on se graisse sur les marches de chez soi (VIE-JOUR-05)

interface Coupure { rue: number; duree: number; etat: 'aller' | 'manoeuvre' | 'attente' | 'retour'; reste: number; rouvre: boolean }

export interface Statistiques {
  habitants: number; activites: Record<string, number>; etats: Record<string, number>;
  vapeurMoyenne: number; batterieMoyenne: number; cadenceMoyenne: number; detteMoyenne: number; fileMax: number; enFile: number;
}

export class Vie {
  graine: number;
  quartier: Quartier;
  hasard: Hasard;
  horloge: Horloge;
  reseau: Reseau;
  graphe: Graphe;
  circulation: Circulation;
  /** Résidents d'abord (indice = id), puis l'huissier et le vannier. */
  habitants: Habitant[];
  postes: Poste[] = [];
  /** Événements du dernier avancer(). Ne pas conserver le tableau : il est réutilisé. */
  evenements: Evenement[] = [];
  huissier: Habitant;
  vannier: Habitant;
  /** Matricules que l'huissier cherche (identifiants). */
  listeSaisie: number[] = [];
  /** Courant emporté dans les caisses saisies (pour fermer le bilan). */
  whSaisis = 0;
  private coupures: Coupure[] = [];
  private secoursDe: Record<number, number> = {}; // arrêté -> secoureur
  private base: Record<string, string>; // les habitants à la naissance (sauvegarde courte)
  private saisieJour = -1;
  private tSecours = 0;
  private attente: Evenement[] = [];
  private abonnes: ((e: Evenement) => void)[] = [];
  private enCours = false;
  private distPoste: Float32Array[] = [];
  private lieuxDe: Partial<Record<TypeLieu, number[]>> = {};
  private situation: Situation = { heure: 0, jourService: 0, metresVersPoste: 0, sVersPoste: 0, sVersTravail: 0, posteUtile: true, menace: false };
  private distLieu = new Map<number, Float32Array>();
  private pris = new Uint8Array(0); // places occupées d'un lieu, réutilisé
  private vapeurEnVente = true;     // faux quand plus aucun poste du quartier n'a de vapeur

  constructor(graine: number, quartier: Quartier, options: OptionsVie = {}) {
    this.graine = graine;
    this.quartier = quartier;
    this.hasard = new Hasard(graine);
    this.horloge = new Horloge(options.heureDepart ?? 4.5, options.dureeJour ?? DUREE_JOUR_REELLE);
    this.reseau = new Reseau(quartier.rues);
    this.graphe = new Graphe(quartier.noeuds, quartier.aretes);
    quartier.lieux.forEach((l, i) => {
      if (!quartier.noeuds[l.noeud] || !quartier.rues[l.rue]) throw new Error(`lieu ${i} (${l.type}) : nœud ou rue inconnus`);
      (this.lieuxDe[l.type] ??= []).push(i);
    });
    for (const t of ['alcove', 'poste'] as TypeLieu[]) if (!this.lieuxDe[t]) throw new Error(`quartier sans lieu « ${t} »`);
    // Un lieu hors d'atteinte laisserait ses gens plantés : on le dit tout de suite.
    const depuis = this.distancesVers(quartier.lieux[(this.lieuxDe.alcove as number[])[0]].noeud);
    quartier.lieux.forEach((l, i) => { if (depuis[l.noeud] >= 1e9) throw new Error(`lieu ${i} (${l.type}) inaccessible à pied`); });
    for (const i of this.lieuxDe.poste as number[]) {
      const l = quartier.lieux[i];
      const caisses = [];
      for (let k = 0; k < NB_CAISSES; k++) caisses.push(k < 9 ? BATTERIE_WH : BATTERIE_WH * this.hasard.reel());
      this.postes.push(creerPoste(this.postes.length, l.noeud, l.rue, caisses));
      this.distPoste.push(this.graphe.distancesVers(l.noeud));
    }

    this.habitants = genererHabitants(quartier, this.hasard, n => this.distancesVers(n));
    this.huissier = this.agent('huissier', "L'Huissier", "Celui qu'on appelle le Guichet : sa bouche est un tiroir à livrets.", this.premierLieu('bureau'));
    this.vannier = this.agent('vannier', 'Le Vannier', 'Il porte à son dos les clés de toutes les vannes du quartier.', this.premierLieu('vannes'));
    this.circulation = new Circulation(this.graphe, this.habitants, this.habitants.length);
    this.pris = new Uint8Array(this.habitants.length + 1);
    this.base = naissance(this.habitants);
    this.installer();
  }

  private premierLieu(t: TypeLieu): number { return (this.lieuxDe[t] ?? (this.lieuxDe.alcove as number[]))[0]; }

  private agent(espece: 'huissier' | 'vannier', nom: string, raison: string, lieu: number): Habitant {
    const h = new Habitant();
    h.id = this.habitants.length;
    h.espece = espece; h.nom = nom; h.raisonNom = raison; h.metier = ESPECES[espece].metiers[0];
    h.matricule = espece === 'huissier' ? '0046' : '0010';
    h.logement = lieu; h.travail = -1; h.serie = 'V'; h.anneeCoulee = 68;
    h.seuilCaisse = 0.4;
    h.corps = creerCorps(ESPECES[espece].gabarit, 1, 1);
    h.livret = creerLivret(0);
    this.habitants.push(h);
    return h;
  }

  /** Place chacun là où son emploi du temps le met à l'heure de départ. */
  private installer(): void {
    const heure = this.horloge.heure;
    const n = this.habitants.length;
    for (let i = 0; i < n; i++) {
      const h = this.habitants[i];
      let lieu = h.logement;
      let activite: Habitant['activite'] = 'veille';
      if (h.travail >= 0 && h.espece !== 'huissier' && h.espece !== 'vannier') {
        const phase = phaseService(h, heure);
        if (phase < 12) { lieu = h.travail; activite = 'travail'; h.presence = phase * HEURE; }
        else if (phase < 15) { activite = 'aucune'; }
      }
      h.noeud = this.quartier.lieux[lieu].noeud;
      this.placer(h, lieu);
      const nd = this.graphe.noeuds[h.noeud];
      h.x = nd.x + h.placeX; h.y = nd.y; h.z = nd.z + h.placeZ;
      h.activite = activite;
      h.but = activite === 'travail' ? 'travail' : activite === 'veille' ? 'alcove' : 'aucun';
      if (h.espece === 'huissier' || h.espece === 'vannier') { h.activite = 'aucune'; h.but = 'bureau'; }
      h.minuterie = h.activite === 'travail' ? this.hasard.entre(60, 600) : 0;
      h.tMaj = this.horloge.t - (PERIODE_ESPRIT * i) / n;
      h.loyerJour = this.horloge.jour;
    }
  }

  /** Première place que personne n'occupe dans ce lieu. */
  private placeLibre(h: Habitant, lieu: number): number {
    const pris = this.pris, hs = this.habitants;
    pris.fill(0);
    for (let i = 0; i < hs.length; i++) {
      const o = hs[i];
      if (o !== h && o.lieuPlace === lieu && o.etat !== 'refondu' && o.place >= 0) pris[o.place] = 1;
    }
    let k = 0;
    while (pris[k] === 1) k++;
    return k;
  }

  /** Décalage d'un corps debout autour du nœud d'un lieu (alcôve : niches en rangs). Deux corps n'ont jamais la même place. */
  private placer(h: Habitant, lieu: number): void {
    if (h.lieuPlace !== lieu) { h.place = this.placeLibre(h, lieu); h.lieuPlace = lieu; }
    const k = h.place;
    if (this.quartier.lieux[lieu].type === 'alcove') { h.placeX = ((k % 6) - 2.5) * 0.8; h.placeZ = (Math.floor(k / 6) - 0.5) * 0.75; return; }
    const a = k * 2.39996, r = 0.55 * Math.sqrt(k + 1);
    h.placeX = Math.cos(a) * r; h.placeZ = Math.sin(a) * r;
  }

  // ----- événements -----
  abonner(fn: (e: Evenement) => void): () => void {
    this.abonnes.push(fn);
    return () => { const i = this.abonnes.indexOf(fn); if (i >= 0) this.abonnes.splice(i, 1); };
  }
  private publier = (e: Evenement): void => {
    (this.enCours ? this.evenements : this.attente).push(e);
    for (let i = 0; i < this.abonnes.length; i++) this.abonnes[i](e);
  };

  // ----- commandes du joueur et du récit -----
  /** Coupure affichée : le vannier marche jusqu'à la vanne, la ferme, revient la rouvrir après `heures`. */
  couperVanne(rue: number, heures = 6): void {
    if (!this.reseau.rues[rue]) throw new Error(`rue inconnue : ${rue}`);
    this.coupures.push({ rue, duree: heures * HEURE, etat: 'aller', reste: 0, rouvre: false });
  }
  /** Manœuvre immédiate (le joueur tourne le volant). */
  fermerVanne(rue: number): void { this.reseau.fermer(rue, this.horloge.t, this.publier); }
  ouvrirVanne(rue: number): void { this.reseau.ouvrir(rue, this.horloge.t, this.publier); }
  /** Pression de l'Artère, en bar (16 en service). */
  reglerPression(bar: number): void { this.reseau.artere = Math.max(0, bar); }

  // ----- boucle -----
  /** Avance de dt secondes réelles. `pasMax` élargit le sous-pas pour rattraper un saut d'heure. */
  avancer(dt: number, pasMax = PAS_MAX): void {
    this.evenements.length = 0;
    for (let i = 0; i < this.attente.length; i++) this.evenements.push(this.attente[i]);
    this.attente.length = 0;
    if (!(dt > 0)) return;
    this.enCours = true;
    const n = Math.max(1, Math.ceil(dt / pasMax - 1e-9));
    const pas = dt / n;
    for (let i = 0; i < n; i++) this.pas(pas);
    this.enCours = false;
  }

  private pas(dt: number): void {
    const dtJ = dt * this.horloge.echelle;
    this.horloge.avancer(dtJ, this.publier);
    const t = this.horloge.t;
    this.reseau.avancer(dtJ, temperatureDehors(t));
    this.avancerPostes(dtJ);
    const hs = this.habitants, c = this.circulation;
    c.dt = dt;
    for (let i = 0; i < hs.length; i++) {
      const h = hs[i];
      if (h.etat === 'refondu') continue;
      h.allure = ESPECES[h.espece].vitesse * (h.cadence > 0 ? Math.max(0.35, h.cadence) : 0);
      if (c.avancer(h)) this.arriver(h);
      if (t - h.tMaj >= PERIODE_ESPRIT) { const d = t - h.tMaj; h.tMaj = t; this.penser(h, d); }
    }
    this.avancerCoupures(dtJ);
    if (t >= this.tSecours) { this.tSecours = t + 60; this.organiserSecours(); }
  }

  private avancerPostes(dtJ: number): void {
    const t = this.horloge.t, jour = this.horloge.jour, s = t % JOUR;
    this.vapeurEnVente = false;
    for (let i = 0; i < this.postes.length; i++) {
      const p = this.postes[i];
      if (livraisonVapeur(p) > 0) this.vapeurEnVente = true;
      const rue = this.reseau.rues[p.rue];
      avancerPoste(p, dtJ, rue, this.publier, t);
      if (p.client >= 0) {
        const h = this.habitants[p.client];
        if (avancerArret(p, h, ESPECES[h.espece].gabarit, dtJ, jour, s, this.publier, t)) {
          h.activite = 'aucune'; h.but = 'aucun'; h.immobile = false; h.tMaj = t - PERIODE_ESPRIT;
          this.devantBorne(h, p, -1); // il dégage de l'autre côté de la file
        }
      } else if (p.file.length > 0) {
        const h = this.habitants[p.file[0]];
        const n = this.graphe.noeuds[p.noeud];
        // Il s'avance encore. Un corps tombé dans la file est servi là où il est : la lance va le chercher.
        if (h.cadence > 0 && Math.abs(h.x - n.x - h.placeX) + Math.abs(h.z - n.z - h.placeZ) > 1.2) continue;
        p.file.shift();
        if (commencerArret(p, h, ESPECES[h.espece].gabarit, rue, jour, s, this.publier, t)) {
          h.activite = 'recharge';
          this.devantBorne(h, p, 0.2);
        } else {
          h.activite = 'aucune'; h.but = 'aucun'; h.evitePoste = p.id; h.eviteJusqua = t + 1800;
          this.devantBorne(h, p, -1);
        }
        this.rangerFile(p);
      }
    }
  }

  /** Place un corps à `d` mètres de la borne, le long de la rue (négatif : de l'autre côté). */
  private devantBorne(h: Habitant, p: Poste, d: number): void {
    const o = this.graphe.uneArete(p.noeud);
    let ux = 1, uz = 0;
    if (o >= 0) {
      const a = this.graphe.noeuds[this.graphe.origine(o)], b = this.graphe.noeuds[this.graphe.arrivee(o)];
      const L = Math.hypot(b.x - a.x, b.z - a.z) || 1;
      ux = (b.x - a.x) / L; uz = (b.z - a.z) / L;
    }
    h.placeX = ux * d; h.placeZ = uz * d;
  }

  /** La file s'allonge le long de la rue ; le premier attend à un pas de celui qu'on sert. */
  private rangerFile(p: Poste): void {
    for (let k = 0; k < p.file.length; k++) this.devantBorne(this.habitants[p.file[k]], p, 1.1 + k * ECART_FILE);
  }

  private quitterFile(h: Habitant): void {
    if (h.poste < 0) return;
    const p = this.postes[h.poste];
    const k = p.file.indexOf(h.id);
    if (k >= 0) { p.file.splice(k, 1); this.rangerFile(p); }
  }

  private distancesVers(noeud: number): Float32Array {
    let d = this.distLieu.get(noeud);
    if (!d) { d = this.graphe.distancesVers(noeud); this.distLieu.set(noeud, d); }
    return d;
  }

  /** Poste le moins coûteux : la marche plus la file. -1 si aucun ne peut servir. */
  choisirPoste(h: Habitant): number {
    const g = ESPECES[h.espece].gabarit;
    const vap = g.capaciteVapeur > 0 && h.corps.vapeur < 0.5 * g.capaciteVapeur;
    const bat = h.corps.batterie < 0.35 * g.capaciteBatterie;
    const v = ESPECES[h.espece].vitesse;
    let choix = -1, mieux = Infinity;
    for (let i = 0; i < this.postes.length; i++) {
      const p = this.postes[i];
      let manque = 0; // s de pénalité si le poste ne peut servir qu'une des deux choses
      if (h.evitePoste === i && this.horloge.t < h.eviteJusqua) continue;
      const rue = this.reseau.rues[p.rue];
      const aVapeur = g.capaciteVapeur > 0 && livraisonVapeur(p) > 0;
      const aCaisse = caisseDisponible(p, rue) >= 0;
      if (vap && !aVapeur) manque += 20_000;
      if (bat && !aCaisse) manque += 20_000;
      if ((!vap || !aVapeur) && (!bat || !aCaisse) && (vap || bat)) continue;
      if (!aVapeur && !aCaisse) continue;
      const file = p.file.length + (p.client >= 0 ? 1 : 0) - (h.poste === i && h.activite === 'file' ? p.file.length : 0);
      const c = (this.distPoste[i][h.noeud] / v) * this.horloge.echelle + file * 200 + manque;
      if (c < mieux) { mieux = c; choix = i; }
    }
    return choix;
  }

  private effortDe(h: Habitant): Effort {
    switch (h.activite) {
      case 'veille': return VEILLE;
      case 'travail': return TRAVAIL;
      case 'file': case 'recharge': return BORNE;
      default: return REPOS;
    }
  }

  private penser(h: Habitant, dt: number): void {
    const t = this.horloge.t, jour = this.horloge.jour;
    const agent = h.espece === 'huissier' || h.espece === 'vannier';
    const e = ESPECES[h.espece];
    const g = e.gabarit;

    if (!agent && h.livret.jour < jour) {
      cloreJour(h.livret, jour);
      h.joursSansJournee = h.journeeFaite ? 0 : h.joursSansJournee + 1;
      h.journeeFaite = false;
      if (h.travail < 0 && h.joursSansJournee >= 30 && !this.listeSaisie.includes(h.id) && h.etat !== 'saisi') this.listeSaisie.push(h.id);
    }
    if (h.etat === 'gele') return;
    if (h.etat === 'saisi') {
      if (t - h.tActivite > JOUR) { h.etat = 'refondu'; this.circulation.sortir(h.id); this.publier({ type: 'refonte', t, habitant: h.id }); }
      return;
    }

    // Énergie
    const lieu = h.activite === 'veille' || h.activite === 'travail' || h.activite === 'social' ? this.lieuCourant(h) : -1;
    let temp = temperatureDehors(t);
    let couvert = false;
    if (lieu >= 0) {
      const l = this.quartier.lieux[lieu];
      const rue = this.reseau.rues[l.rue];
      if (l.type === 'alcove') { temp = rue.temperatureAlcove; couvert = h.couverture && h.activite === 'veille'; }
      else if (l.type === 'atelier') temp = rue.capillaire >= 3 ? 12 : temp + 4;
      else if (l.type === 'estaminet') temp = rue.capillaire >= 3 ? 18 : temp + 6;
    }
    // En tournée, l'horloge paie (le tirage moyen représente les kilomètres d'une vraie journée) ; ailleurs, le mètre.
    const enTournee = e.tournee && h.but === 'travail';
    const metres = enTournee ? 0 : h.metres;
    const dureeMarche = metres / e.vitesse;
    // Exception : quand plus rien ne se vend, la marche ne protège de rien et le froid court à l'horloge (K-E09).
    const route = this.vapeurEnVente && metres > 0 && (h.activite === 'trajet' || h.activite === 'flane' || h.activite === 'secours');
    const surPlace = route ? 0 : Math.max(0, dt - (this.vapeurEnVente ? dureeMarche * this.horloge.echelle : 0));
    consommer(h.corps, g, surPlace, enTournee ? TRAVAIL : this.effortDe(h), temp, couvert, metres, dureeMarche, temperatureDehors(t));
    if (enTournee) remonter(h.corps, (h.metres * 120) / 2700); // la marche remonte le ressort (K-E14)
    h.metres = 0;

    if (h.activite === 'veille') {
      remplirEau(h.corps); // le bassin de palier
      // Le voisin donne ses tours de clé avant le lever (VIE-JOUR-01).
      const phase = phaseService(h, this.horloge.heure);
      if (h.cleJour !== jour && (phase > 21 || h.corps.ressort < 0.25 * RESSORT_S || h.travail < 0)) {
        const tours = Math.min(20, Math.floor((RESSORT_S - h.corps.ressort) / 2700));
        if (tours > 0) { remonter(h.corps, tours); h.cleJour = jour; }
      }
    }
    // Le vannier prend sa vapeur sur la conduite même (BES-ORD-VANN) ; la Fonderie fait remonter ses deux agents.
    if (h === this.vannier && h.activite === 'aucune') injecter(h.corps, g, (g.capaciteVapeur * dt) / 600);
    if (agent && h.activite === 'aucune') {
      remplirEau(h.corps);
      if (h.corps.ressort < 0.5 * RESSORT_S) remonter(h.corps, 20);
    }

    const cad = cadence(h.corps, g);
    h.cadence = cad;
    if (cad === 0) {
      if (h.etat !== 'arrete') {
        h.etat = 'arrete'; h.tActivite = t; h.immobile = true;
        this.publier({ type: 'habitant_arrete', t, habitant: h.id, nom: causeArret(h.corps, g) });
      }
      if (g.capaciteVapeur > 0 && h.corps.froidDepuis > DELAI_GEL_S) {
        h.etat = 'gele'; this.quitterFile(h); this.publier({ type: 'gele', t, habitant: h.id });
      }
      return;
    }
    if (h.etat === 'arrete') { h.immobile = false; this.publier({ type: 'habitant_reparti', t, habitant: h.id }); }
    h.etat = cad < 0.7 ? 'ralenti' : 'actif';

    if (h === this.huissier) { this.penserHuissier(h); return; }
    if (h === this.vannier) { this.penserVannier(h); return; }

    // Présence au service : le travail, et les arrêts au poste qu'il impose.
    const heure = this.horloge.heure;
    const phase = phaseService(h, heure);
    if (h.travail >= 0) {
      if (phase < 12) {
        if (h.activite === 'travail' || h.activite === 'pause_eau' || h.activite === 'file' || h.activite === 'recharge' || h.but === 'recharge'
          || (e.tournee && h.but === 'travail')) h.presence += dt;
      } else if (h.presence > 0) {
        const part = Math.min(1, h.presence / (11 * HEURE));
        const montant = Math.round(JOURNEE * part);
        inscrire(h.livret, jour, t % JOUR, 'journee', montant);
        h.journeeFaite = true; h.presence = 0;
        this.publier({ type: 'journee_inscrite', t, habitant: h.id, valeur: montant });
      }
    }

    if (h.activite === 'recharge') return;
    if (h.activite === 'file' && this.postes[h.poste].file.indexOf(h.id) < 0) { h.activite = 'aucune'; h.but = 'aucun'; }
    if (h.but === 'secourir') {
      if (g.capaciteVapeur > 0 && h.corps.vapeur < 0.2 * g.capaciteVapeur) { h.but = 'aucun'; h.activite = 'aucune'; }
      else { this.verifierSecours(h); if ((h.but as But) === 'secourir') return; }
    }

    // Activités minutées
    if (h.minuterie > 0 && h.activite !== 'trajet') {
      h.minuterie -= dt;
      if (h.minuterie <= 0) this.finActivite(h);
    }
    // La pause des couronnes, vers la huitième heure (TRA-CAD-02, VIE-JOUR-04)
    if (h.activite === 'travail' && (h.corps.eau < 90 || (phase >= 8 && phase < 11.5 && h.pauseJour !== this.jourService(h)))) {
      h.pauseJour = this.jourService(h); h.activite = 'pause_eau'; h.minuterie = 360; return;
    }
    if (h.activite === 'pause_eau') return;

    const s = this.situation;
    s.heure = heure;
    s.jourService = this.jourService(h);
    const p = this.choisirPoste(h);
    s.posteUtile = p >= 0;
    s.metresVersPoste = p >= 0 ? this.distPoste[p][h.noeud] : 0;
    s.sVersPoste = (s.metresVersPoste / e.vitesse) * this.horloge.echelle;
    s.sVersTravail = h.travail >= 0 && !e.tournee
      ? (this.distancesVers(this.quartier.lieux[h.travail].noeud)[h.noeud] / e.vitesse) * this.horloge.echelle : 0;
    s.menace = false;
    if (h.activite !== 'veille' && h.activite !== 'file' && this.listeSaisie.includes(h.id)) {
      const u = this.huissier;
      s.menace = (u.x - h.x) * (u.x - h.x) + (u.z - h.z) * (u.z - h.z) < 14 * 14;
    }
    if (h.but === 'fuir' && h.activite === 'trajet') return;
    const but = decider(h, s);
    if (but === 'recharge') h.seuilCaisse = Math.max(0.3, seuilBatterie(h, g, s) + 0.02);
    if (but !== h.but || h.activite === 'aucune') this.viser(h, but, p);
    // Poste visé tombé en panne, en route comme dans la file : on va ailleurs.
    else if (but === 'recharge' && p >= 0 && p !== h.poste && h.poste >= 0 && this.postes[h.poste].enPanne) this.viser(h, but, p);
  }

  /** Lieu où le corps se tient quand il n'est pas en route. */
  private lieuCourant(h: Habitant): number {
    if (h.activite === 'veille') return h.logement;
    if (h.activite === 'travail') return ESPECES[h.espece].tournee ? -1 : h.travail;
    return h.cibleLieu;
  }

  /** Numéro du service commencé en dernier : sert à ne se graisser qu'une fois par journée de travail. */
  private jourService(h: Habitant): number {
    return Math.floor((this.horloge.t - debutService(h.equipe, h.vague) * HEURE) / JOUR);
  }

  private finActivite(h: Habitant): void {
    h.minuterie = 0;
    const jour = this.horloge.jour;
    if (h.activite === 'pause_eau') { remplirEau(h.corps); h.activite = 'aucune'; h.but = 'aucun'; return; }
    if (h.activite === 'huile') {
      inscrire(h.livret, jour, this.horloge.t % JOUR, 'huile', BURETTE / 2); // une burette à deux
      h.huileJour = this.jourService(h);
      if (h.cibleLieu === h.logement) remplirEau(h.corps); // le bassin de palier
    }
    h.activite = 'aucune'; h.but = 'aucun';
  }

  private lieuProche(t: TypeLieu, noeud: number): number {
    const l = this.lieuxDe[t];
    if (!l) return -1;
    let choix = l[0], mieux = Infinity;
    for (let i = 0; i < l.length; i++) {
      const d = this.distancesVers(this.quartier.lieux[l[i]].noeud)[noeud];
      if (d < mieux) { mieux = d; choix = l[i]; }
    }
    return choix;
  }

  /** La fontaine si elle est sur le chemin du retour, sinon les marches de la maison. */
  private lieuGraissage(h: Habitant): number {
    const l = this.lieuxDe.fontaine;
    if (!l) return h.logement;
    const chez = this.distancesVers(this.quartier.lieux[h.logement].noeud);
    let choix = h.logement, mieux = DETOUR_FONTAINE;
    for (let i = 0; i < l.length; i++) {
      const n = this.quartier.lieux[l[i]].noeud;
      const detour = this.distancesVers(n)[h.noeud] + chez[n] - chez[h.noeud];
      if (detour < mieux) { mieux = detour; choix = l[i]; }
    }
    return choix;
  }

  private lieuAuHasard(): number { return this.hasard.entier(this.quartier.lieux.length); }

  /** Change de but : choisit la destination et trace le chemin. */
  private viser(h: Habitant, but: But, poste: number): void {
    if (h.but === 'recharge') this.quitterFile(h);
    h.but = but; h.minuterie = 0;
    let lieu = -1;
    switch (but) {
      case 'alcove': lieu = h.logement; break;
      case 'travail': lieu = ESPECES[h.espece].tournee ? this.lieuAuHasard() : h.travail; break;
      case 'recharge':
        h.poste = poste; if (poste < 0) return;
        h.lieuPlace = -1;
        break;
      case 'social': lieu = this.lieuProche('estaminet', h.noeud); break;
      case 'huile': lieu = this.lieuGraissage(h); break;
      case 'flaner': lieu = this.lieuAuHasard(); break;
      case 'fuir': {
        let mieux = -1;
        for (let i = 0; i < 6; i++) {
          const c = this.lieuAuHasard(), n = this.graphe.noeuds[this.quartier.lieux[c].noeud];
          const d = Math.hypot(n.x - this.huissier.x, n.z - this.huissier.z);
          if (d > mieux) { mieux = d; lieu = c; }
        }
        this.publier({ type: 'fuite', t: this.horloge.t, habitant: h.id });
        break;
      }
      default: break;
    }
    if (but === 'social' && lieu < 0) lieu = h.logement;
    h.cibleLieu = lieu;
    const dest = but === 'recharge' ? this.postes[poste].noeud : this.quartier.lieux[lieu].noeud;
    if (but !== 'recharge') this.placer(h, lieu); else { h.placeX = 0; h.placeZ = 0; }
    h.activite = 'trajet';
    if (!this.circulation.tracer(h, dest)) { h.activite = 'aucune'; return; }
    if (!this.circulation.enTrajet(h)) this.arriver(h);
  }

  private arriver(h: Habitant): void {
    const t = this.horloge.t, jour = this.horloge.jour;
    const e = ESPECES[h.espece];
    switch (h.but) {
      case 'recharge': {
        const p = this.postes[h.poste];
        h.activite = 'file';
        if (p.file.indexOf(h.id) < 0) p.file.push(h.id);
        this.rangerFile(p);
        return;
      }
      case 'alcove':
        h.activite = 'veille';
        if (h.loyerJour !== jour) {
          h.loyerJour = jour;
          inscrire(h.livret, jour, t % JOUR, 'alcove', ALCOVE / 2); // l'alcôve à deux quarts
        }
        return;
      case 'travail':
        h.activite = 'travail';
        h.minuterie = e.tournee ? this.hasard.entre(120, 600) : 0;
        return;
      case 'social': h.activite = 'social'; h.minuterie = this.hasard.entre(2400, 5400); return;
      case 'huile': h.activite = 'huile'; h.minuterie = 240; return;
      case 'flaner': h.activite = 'flane'; h.minuterie = this.hasard.entre(300, 900); return;
      case 'fuir': h.activite = 'flane'; h.but = 'flaner'; h.minuterie = 900; return;
      case 'secourir': h.activite = 'secours'; h.minuterie = 0; return;
      default: h.activite = 'aucune';
    }
  }

  // ----- secours, huissier, vannier -----
  private organiserSecours(): void {
    const t = this.horloge.t;
    for (let i = 0; i < this.habitants.length; i++) {
      const h = this.habitants[i];
      if (h.etat !== 'arrete' || t - h.tActivite < 600) continue;
      if (h.activite === 'recharge') continue;
      if (h.activite === 'file' && h.poste >= 0 && !this.postes[h.poste].enPanne) continue; // le postier le sert
      const s = this.secoursDe[h.id];
      if (s !== undefined && this.habitants[s].but === 'secourir' && this.habitants[s].cibleHabitant === h.id && this.habitants[s].etat !== 'arrete') continue;
      let choix = -1, mieux = Infinity;
      for (let k = 0; k < this.habitants.length; k++) {
        const r = this.habitants[k];
        if (r === h || r === this.huissier || r === this.vannier || r.cadence < 0.7 || r.etat === 'saisi' || r.etat === 'refondu') continue;
        if (r.but === 'secourir' || r.but === 'recharge') continue;
        const gr = ESPECES[r.espece].gabarit;
        if (r.corps.vapeur < 0.4 * gr.capaciteVapeur) continue;
        // veilleurs d'abord, puis ceux qui n'ont pas de numéro, puis quiconque est libre
        const rang = r.espece === 'veilleur' ? 0 : r.travail < 0 ? 60 : phaseService(r, this.horloge.heure) >= 12 ? 120 : 600;
        const d = Math.hypot(r.x - h.x, r.z - h.z) + rang;
        if (d < mieux) { mieux = d; choix = k; }
      }
      if (choix < 0) continue;
      const r = this.habitants[choix];
      this.secoursDe[h.id] = choix;
      r.but = 'secourir'; r.cibleHabitant = h.id; r.activite = 'trajet'; r.minuterie = 0;
      r.lieuPlace = -1; r.placeX = 0.7; r.placeZ = 0;
      this.circulation.tracer(r, this.noeudDe(h));
      if (!this.circulation.enTrajet(r)) r.activite = 'secours';
    }
  }

  /** Nœud le plus proche d'un corps tombé, même au milieu d'une arête. */
  private noeudDe(h: Habitant): number {
    if (!this.circulation.enTrajet(h)) return h.noeud;
    const o = h.chemin[h.iChemin];
    return h.s < this.graphe.longueur[o >> 1] / 2 ? this.graphe.origine(o) : this.graphe.arrivee(o);
  }

  private verifierSecours(r: Habitant): void {
    const h = this.habitants[r.cibleHabitant];
    const fin = (): void => { r.but = 'aucun'; r.activite = 'aucune'; r.cibleHabitant = -1; };
    if (!h || h.etat !== 'arrete') { fin(); return; }
    if (r.activite !== 'secours') return;
    // Le rachemineur apporte une charge et une caisse prises au poste le plus proche, au compte du secouru.
    const g = ESPECES[h.espece].gabarit;
    const jour = this.horloge.jour, s = this.horloge.t % JOUR;
    const n = this.noeudDe(h);
    let vap = g.capaciteVapeur > 0 && h.corps.vapeur < 0.2 * g.capaciteVapeur;
    let bat = h.corps.batterie < 0.2 * g.capaciteBatterie;
    const ordre = this.postes.map((_, i) => i).sort((a, b) => this.distPoste[a][n] - this.distPoste[b][n]);
    let donne = false;
    for (const i of ordre) {
      const p = this.postes[i];
      if (vap) {
        const j = puiserVapeur(p, 0.4 * g.capaciteVapeur);
        if (j > 0) {
          injecter(h.corps, g, j);
          inscrire(h.livret, jour, s, 'secours', Math.round((INJECTION * j) / 1_650_000));
          vap = false; donne = true;
        }
      }
      if (bat) {
        const k = meilleureCaisse(p);
        if (p.caisses[k] >= 0.3 * BATTERIE_WH) {
          p.caisses[k] = echangerBatterie(h.corps, p.caisses[k]); p.echanges++;
          inscrire(h.livret, jour, s, 'secours', ECHANGE);
          bat = false; donne = true;
        }
      }
      if (!vap && !bat) break;
    }
    if (h.corps.ressort < 0.2 * RESSORT_S) { remonter(h.corps, 10); donne = true; }
    remplirEau(h.corps);
    delete this.secoursDe[h.id];
    if (donne) this.publier({ type: 'secours', t: this.horloge.t, habitant: h.id, valeur: r.id });
    h.tMaj = this.horloge.t - PERIODE_ESPRIT;
    fin();
  }

  private penserHuissier(h: Habitant): void {
    const heure = this.horloge.heure, jour = this.horloge.jour;
    if (h.activite === 'recharge' || h.activite === 'file') return;
    const g = ESPECES.huissier.gabarit;
    if (h.corps.batterie < 0.35 * g.capaciteBatterie) {
      const p = this.choisirPoste(h);
      if (p >= 0 && !(h.but === 'recharge' && h.activite === 'trajet')) this.viser(h, 'recharge', p);
      return;
    }
    // Un identifiant inconnu ou déjà réglé sort de la liste, sans quoi il la bloquerait.
    while (this.listeSaisie.length > 0) {
      const c = this.habitants[this.listeSaisie[0]];
      if (c && c !== h && c !== this.vannier && c.etat !== 'saisi' && c.etat !== 'refondu' && c.etat !== 'gele') break;
      this.listeSaisie.shift();
    }
    const cible = this.listeSaisie.length > 0 && this.saisieJour !== jour && heure >= 6 && heure < 20 ? this.habitants[this.listeSaisie[0]] : null;
    if (cible) {
      // à bout de bras, et au même niveau : pas à travers la passerelle
      if (Math.hypot(cible.x - h.x, cible.z - h.z) < 2.5 && Math.abs(cible.y - h.y) < 1.5) { this.saisir(cible); return; }
      const n = this.noeudDe(cible);
      // arrivé au nœud sans être à portée : le corps est à sa place, on s'y rend au bout du bras
      if (h.but === 'saisir' && h.cibleLieu === n && h.noeud === n && !this.circulation.enTrajet(h)) {
        h.placeX = cible.x - this.graphe.noeuds[n].x; h.placeZ = cible.z - this.graphe.noeuds[n].z;
      }
      if (h.but !== 'saisir' || h.cibleLieu !== n) {
        h.but = 'saisir'; h.cibleLieu = n; h.activite = 'trajet'; h.lieuPlace = -1; h.placeX = 0; h.placeZ = 0;
        this.circulation.tracer(h, n);
      }
      return;
    }
    if (h.but !== 'bureau' && h.activite !== 'trajet') {
      h.but = 'bureau';
      const l = this.premierLieu('bureau');
      h.cibleLieu = l; h.activite = 'trajet'; this.placer(h, l);
      this.circulation.tracer(h, this.quartier.lieux[l].noeud);
      if (!this.circulation.enTrajet(h)) h.activite = 'aucune';
    } else if (h.activite === 'trajet' && !this.circulation.enTrajet(h)) h.activite = 'aucune';
  }

  private saisir(c: Habitant): void {
    const t = this.horloge.t, jour = this.horloge.jour;
    this.saisieJour = jour;
    this.listeSaisie.shift();
    this.quitterFile(c);
    for (const p of this.postes) if (p.client === c.id) { p.client = -1; p.s = 0; p.etape = 0; p.caisseChoisie = -1; }
    inscrire(c.livret, jour, t % JOUR, 'saisie', SAISIE);
    this.whSaisis += echangerBatterie(c.corps, 0); // vanne de nuque fermée, caisse emportée (BES-ORD-HUIS)
    c.etat = 'saisi'; c.immobile = true; c.cadence = 0; c.tActivite = t; c.activite = 'aucune'; c.but = 'aucun';
    this.publier({ type: 'saisie', t, habitant: c.id });
  }

  private penserVannier(h: Habitant): void {
    if (h.activite === 'recharge' || h.activite === 'file') return;
    if (h.corps.batterie < 0.3 * ESPECES.vannier.gabarit.capaciteBatterie) {
      const p = this.choisirPoste(h);
      if (p >= 0 && !(h.but === 'recharge' && h.activite === 'trajet')) this.viser(h, 'recharge', p);
      return;
    }
    const c = this.coupures[0];
    if (c) {
      if (c.etat === 'aller' || c.etat === 'retour') {
        const l = this.lieuVanne(c.rue);
        if (h.but !== 'vanne' || h.cibleLieu !== l) {
          h.but = 'vanne'; h.cibleLieu = l; h.activite = 'trajet'; this.placer(h, l);
          this.circulation.tracer(h, this.quartier.lieux[l].noeud);
          if (!this.circulation.enTrajet(h)) h.activite = 'aucune';
        }
      }
    } else if (h.but === 'vanne' && h.activite !== 'trajet') { h.but = 'bureau'; h.activite = 'aucune'; }
  }

  /** La chambre de vannes de la rue ; à défaut n'importe laquelle, à défaut chez le vannier. */
  private lieuVanne(rue: number): number {
    const l = this.lieuxDe.vannes;
    if (!l) return this.vannier.logement;
    for (let i = 0; i < l.length; i++) if (this.quartier.lieux[l[i]].rue === rue) return l[i];
    return l[0];
  }

  private avancerCoupures(dt: number): void {
    if (this.coupures.length === 0) return;
    const c = this.coupures[0];
    const h = this.vannier;
    const surPlace = h.but === 'vanne' && !this.circulation.enTrajet(h) && this.quartier.lieux[h.cibleLieu].noeud === h.noeud && h.cadence > 0;
    if ((c.etat === 'aller' || c.etat === 'retour') && surPlace && h.cibleLieu === this.lieuVanne(c.rue)) {
      c.rouvre = c.etat === 'retour'; c.etat = 'manoeuvre'; c.reste = 72; h.activite = 'travail';
    } else if (c.etat === 'manoeuvre') {
      // parti au poste au milieu du geste : il revient, le volant n'a pas tourné
      if (!surPlace) { c.etat = c.rouvre ? 'retour' : 'aller'; return; }
      c.reste -= dt;
      if (c.reste > 0) return;
      // Le geste est celui du plan affiché, même si le joueur a tourné le volant entre-temps.
      if (c.rouvre) { this.ouvrirVanne(c.rue); this.coupures.shift(); h.but = 'bureau'; h.activite = 'aucune'; }
      else { this.fermerVanne(c.rue); c.etat = 'attente'; c.reste = c.duree; h.activite = 'aucune'; }
    } else if (c.etat === 'attente') {
      c.reste -= dt;
      if (c.reste <= 0) c.etat = 'retour';
    }
  }

  // ----- lecture -----
  habitant(id: number): Habitant | undefined { return this.habitants[id]; }

  statistiques(): Statistiques {
    const activites: Record<string, number> = {}, etats: Record<string, number> = {};
    let v = 0, nv = 0, b = 0, c = 0, d = 0, n = 0;
    for (const h of this.habitants) {
      if (h === this.huissier || h === this.vannier) continue;
      activites[h.activite] = (activites[h.activite] ?? 0) + 1;
      etats[h.etat] = (etats[h.etat] ?? 0) + 1;
      if (h.etat === 'refondu' || h.etat === 'gele' || h.etat === 'saisi') continue;
      const g = ESPECES[h.espece].gabarit;
      if (g.capaciteVapeur > 0) { v += h.corps.vapeur / g.capaciteVapeur; nv++; }
      b += h.corps.batterie / g.capaciteBatterie; c += h.cadence; d += h.livret.dette / 1000; n++;
    }
    let fileMax = 0, enFile = 0;
    for (const p of this.postes) { fileMax = Math.max(fileMax, p.file.length); enFile += p.file.length; }
    return { habitants: n, activites, etats, vapeurMoyenne: v / (nv || 1), batterieMoyenne: b / (n || 1), cadenceMoyenne: c / (n || 1), detteMoyenne: d / (n || 1), fileMax, enFile };
  }

  // ----- sauvegarde -----
  /** Copie exacte. */
  sauver(): string {
    return JSON.stringify({ version: 1, ...this.commun(), habitants: this.habitants, circulation: this.voies() });
  }

  /** Sauvegarde courte (moins de 150 ko pour le quartier) : voir sauvegarde.ts. Rend un objet prêt pour JSON. */
  compacter(): object {
    const o = { version: 2, ...this.commun(), nombre: this.habitants.length, habitants: replier(this.habitants, this.base), circulation: this.voies() };
    return JSON.parse(JSON.stringify(o, arrondir));
  }

  private commun() {
    return {
      quartier: this.quartier.nom, graine: this.graine, hasard: this.hasard.etat, t: this.horloge.t, dureeJour: this.horloge.dureeJour,
      artere: this.reseau.artere, rues: this.reseau.rues, postes: this.postes,
      listeSaisie: this.listeSaisie, coupures: this.coupures, secoursDe: this.secoursDe, saisieJour: this.saisieJour, tSecours: this.tSecours, whSaisis: this.whSaisis,
    };
  }

  private voies() {
    const c = this.circulation;
    return { tete: Array.from(c.tete), queue: Array.from(c.queue), devant: Array.from(c.devant), derriere: Array.from(c.derriere), sur: Array.from(c.sur) };
  }

  /** Reprend une sauvegarde, exacte ou courte, faite sur le même quartier. */
  charger(source: string | object): this {
    const d = typeof source === 'string' ? JSON.parse(source) : structuredClone(source) as any;
    if (d.version !== 1 && d.version !== 2) throw new Error(`sauvegarde de version inconnue : ${d.version}`);
    const nombre = d.version === 1 ? d.habitants.length : d.nombre;
    if (d.quartier !== this.quartier.nom || nombre !== this.habitants.length || d.postes.length !== this.postes.length) {
      throw new Error('sauvegarde d’un autre quartier');
    }
    this.graine = d.graine; this.hasard.etat = d.hasard;
    this.horloge.t = d.t; this.horloge.dureeJour = d.dureeJour;
    this.reseau.artere = d.artere;
    d.rues.forEach((r: object, i: number) => Object.assign(this.reseau.rues[i], r));
    d.postes.forEach((p: object, i: number) => Object.assign(this.postes[i], p));
    // Les objets gardent leur identité : le rendu peut conserver ses références.
    if (d.version === 1) d.habitants.forEach((h: object, i: number) => Object.assign(this.habitants[i], h));
    else deplier(this.habitants, this.base, d.habitants);
    const c = this.circulation;
    c.tete.set(d.circulation.tete); c.queue.set(d.circulation.queue); c.devant.set(d.circulation.devant);
    c.derriere.set(d.circulation.derriere); c.sur.set(d.circulation.sur);
    this.listeSaisie = d.listeSaisie; this.coupures = d.coupures; this.secoursDe = d.secoursDe;
    this.saisieJour = d.saisieJour; this.tSecours = d.tSecours; this.whSaisis = d.whSaisis;
    this.evenements.length = 0; this.attente.length = 0;
    return this;
  }

  static charger(source: string | object, quartier: Quartier): Vie {
    const d = typeof source === 'string' ? JSON.parse(source) : source as any;
    return new Vie(d.graine, quartier, { dureeJour: d.dureeJour }).charger(source);
  }
}
