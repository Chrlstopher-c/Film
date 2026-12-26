/** Graphe piéton, A*, voie de droite, espacement et évitement. Aucune position n'est jamais recopiée : on la poursuit. */

export type TypeArete = 'trottoir' | 'chaussee' | 'escalier' | 'passerelle' | 'rampe' | 'rail' | 'conduit';
export interface Noeud { x: number; y: number; z: number }
export interface Arete { de: number; a: number; type: TypeArete; largeur?: number }

export const ALLURE: Record<TypeArete, number> = { trottoir: 1, chaussee: 1, passerelle: 0.9, rampe: 0.8, escalier: 0.55, rail: 0.8, conduit: 0.5 };
/** Répugnance à emprunter (multiplie le coût). Rail et conduit sont interdits aux marcheurs. */
export const PENALITE: Record<TypeArete, number> = { trottoir: 1, chaussee: 1.5, passerelle: 1.05, rampe: 1.1, escalier: 1.2, rail: Infinity, conduit: Infinity };

export const ESPACEMENT = 0.9;   // m entre deux corps qui se suivent
const PATIENCE = 2.5;            // s d'attente avant de se faufiler : aucune foule ne se fige

/** Arêtes orientées : 2*i dans le sens de->a, 2*i+1 en retour. */
export class Graphe {
  noeuds: Noeud[];
  aretes: Arete[];
  longueur: Float64Array;
  private debutAdj: Int32Array;
  private adj: Int32Array;
  private g: Float64Array;
  private venu: Int32Array;
  private marque: Int32Array;
  private passe = 0;
  private tasN: Int32Array;
  private tasC: Float64Array;
  private taille = 0;
  private tmp: number[] = [];
  /** Coût du dernier chemin trouvé, en mètres équivalents. */
  cout = 0;

  constructor(noeuds: Noeud[], aretes: Arete[]) {
    this.noeuds = noeuds; this.aretes = aretes;
    const n = noeuds.length, m = aretes.length;
    this.longueur = new Float64Array(m);
    const degre = new Int32Array(n);
    for (let i = 0; i < m; i++) {
      const e = aretes[i], p = noeuds[e.de], q = noeuds[e.a];
      if (!p || !q) throw new Error(`arête ${i} : nœud inconnu`);
      this.longueur[i] = Math.max(0.01, Math.hypot(q.x - p.x, q.y - p.y, q.z - p.z));
      degre[e.de]++; degre[e.a]++;
    }
    this.debutAdj = new Int32Array(n + 1);
    for (let i = 0; i < n; i++) this.debutAdj[i + 1] = this.debutAdj[i] + degre[i];
    this.adj = new Int32Array(2 * m);
    const pos = this.debutAdj.slice(0, n);
    for (let i = 0; i < m; i++) { this.adj[pos[aretes[i].de]++] = 2 * i; this.adj[pos[aretes[i].a]++] = 2 * i + 1; }
    this.g = new Float64Array(n); this.venu = new Int32Array(n); this.marque = new Int32Array(n);
    this.tasN = new Int32Array(2 * m + 2); this.tasC = new Float64Array(2 * m + 2);
  }

  origine(o: number): number { const e = this.aretes[o >> 1]; return o & 1 ? e.a : e.de; }
  arrivee(o: number): number { const e = this.aretes[o >> 1]; return o & 1 ? e.de : e.a; }
  /** Une arête orientée partant du nœud (pour orienter une file d'attente). */
  uneArete(n: number): number { return this.debutAdj[n] < this.debutAdj[n + 1] ? this.adj[this.debutAdj[n]] : -1; }

  private pousser(n: number, c: number): void {
    let i = this.taille++;
    while (i > 0) {
      const p = (i - 1) >> 1;
      if (this.tasC[p] <= c) break;
      this.tasN[i] = this.tasN[p]; this.tasC[i] = this.tasC[p]; i = p;
    }
    this.tasN[i] = n; this.tasC[i] = c;
  }
  private retirer(): number {
    const tete = this.tasN[0];
    const n = this.tasN[--this.taille], c = this.tasC[this.taille];
    let i = 0;
    for (;;) {
      let f = 2 * i + 1;
      if (f >= this.taille) break;
      if (f + 1 < this.taille && this.tasC[f + 1] < this.tasC[f]) f++;
      if (this.tasC[f] >= c) break;
      this.tasN[i] = this.tasN[f]; this.tasC[i] = this.tasC[f]; i = f;
    }
    this.tasN[i] = n; this.tasC[i] = c;
    return tete;
  }

  private explorer(depart: number, but: number): boolean {
    const p = ++this.passe;
    const cible = but >= 0 ? this.noeuds[but] : null;
    this.taille = 0;
    this.g[depart] = 0; this.marque[depart] = p; this.venu[depart] = -1;
    this.pousser(depart, 0);
    while (this.taille > 0) {
      const c = this.tasC[0];
      const n = this.retirer();
      if (n === but) return true;
      const q = this.noeuds[n];
      const h = cible ? Math.hypot(q.x - cible.x, q.y - cible.y, q.z - cible.z) : 0;
      if (c > this.g[n] + h + 1e-9) continue; // entrée périmée
      for (let k = this.debutAdj[n]; k < this.debutAdj[n + 1]; k++) {
        const o = this.adj[k], e = this.aretes[o >> 1];
        const pen = PENALITE[e.type];
        if (pen === Infinity) continue;
        const v = o & 1 ? e.de : e.a;
        const d = this.g[n] + (this.longueur[o >> 1] * pen) / ALLURE[e.type];
        if (this.marque[v] === p && this.g[v] <= d) continue;
        this.marque[v] = p; this.g[v] = d; this.venu[v] = o;
        const r = this.noeuds[v];
        this.pousser(v, d + (cible ? Math.hypot(r.x - cible.x, r.y - cible.y, r.z - cible.z) : 0));
      }
    }
    return false;
  }

  /** A* : ajoute à `sortie` les arêtes orientées de depart à but. Rend faux s'il n'y a pas de chemin. */
  chemin(depart: number, but: number, sortie: number[]): boolean {
    if (depart === but) { this.cout = 0; return true; }
    if (!this.explorer(depart, but)) return false;
    this.cout = this.g[but];
    const t = this.tmp; t.length = 0;
    for (let n = but; n !== depart; n = this.origine(this.venu[n])) t.push(this.venu[n]);
    for (let i = t.length - 1; i >= 0; i--) sortie.push(t[i]);
    return true;
  }

  /** Distance à parcourir depuis chaque nœud jusqu'à `but` (graphe non orienté). */
  distancesVers(but: number): Float32Array {
    this.explorer(but, -1);
    const d = new Float32Array(this.noeuds.length);
    for (let i = 0; i < d.length; i++) d[i] = this.marque[i] === this.passe ? this.g[i] : 1e9;
    return d;
  }
}

/** Ce que la circulation lit et écrit sur un marcheur. */
export interface Marcheur {
  id: number;           // indice, 0..capacité-1
  x: number; y: number; z: number; cap: number;
  noeud: number;        // dernier nœud atteint
  chemin: number[];     // arêtes orientées restantes ; [iChemin] est la courante
  iChemin: number;
  s: number;            // mètres parcourus sur l'arête courante
  decalage: number;     // écart latéral à droite de l'axe
  attente: number;
  placeX: number; placeZ: number; // poste debout par rapport au nœud, hors trajet
  metres: number;       // parcourus depuis la dernière mise à jour
  vitesse: number;      // m/s effectifs au dernier pas
  allure: number;       // m/s permis à ce pas, posé par l'appelant
  immobile: boolean;
}

export class Circulation {
  graphe: Graphe;
  /** Listes chaînées par arête orientée : premier entré devant. */
  tete: Int32Array; queue: Int32Array; devant: Int32Array; derriere: Int32Array; sur: Int32Array;
  private marcheurs: Marcheur[];
  /** Durée du pas en cours (s réelles). En champ, comme l'allure : un réel passé en argument serait alloué à chaque corps. */
  dt = 0;

  constructor(graphe: Graphe, marcheurs: Marcheur[], capacite: number) {
    this.graphe = graphe; this.marcheurs = marcheurs;
    const n = 2 * graphe.aretes.length;
    this.tete = new Int32Array(n).fill(-1); this.queue = new Int32Array(n).fill(-1);
    this.devant = new Int32Array(capacite).fill(-1); this.derriere = new Int32Array(capacite).fill(-1);
    this.sur = new Int32Array(capacite).fill(-1);
  }

  enTrajet(m: Marcheur): boolean { return m.iChemin < m.chemin.length; }

  /** Insère à sa place dans la file de l'arête : un demi-tour n'arrive pas forcément en queue. */
  private entrer(i: number, o: number): void {
    const s = this.marcheurs[i].s;
    let q = this.queue[o], apres = -1;
    while (q >= 0 && this.marcheurs[q].s < s) { apres = q; q = this.devant[q]; }
    this.devant[i] = q; this.derriere[i] = apres;
    if (q >= 0) this.derriere[q] = i; else this.tete[o] = i;
    if (apres >= 0) this.devant[apres] = i; else this.queue[o] = i;
    this.sur[i] = o;
  }
  sortir(i: number): void {
    const o = this.sur[i];
    if (o < 0) return;
    const a = this.devant[i], b = this.derriere[i];
    if (a >= 0) this.derriere[a] = b; else this.tete[o] = b;
    if (b >= 0) this.devant[b] = a; else this.queue[o] = a;
    this.devant[i] = -1; this.derriere[i] = -1; this.sur[i] = -1;
  }

  /** Trace un nouveau trajet sans jamais sauter : en route, on finit l'arête ou l'on fait demi-tour. */
  tracer(m: Marcheur, but: number): boolean {
    const g = this.graphe;
    if (this.enTrajet(m)) {
      const o = m.chemin[m.iChemin];
      const L = g.longueur[o >> 1];
      const c = m.chemin;
      c.length = 0; c.push(o);
      if (!g.chemin(g.arrivee(o), but, c)) { m.iChemin = 0; return false; }
      const parDevant = L - m.s + g.cout;
      const n = c.length;
      if (g.chemin(g.origine(o), but, c) && m.s + g.cout < parDevant) {
        c.splice(0, n, o ^ 1);
        this.sortir(m.id); m.s = L - m.s; this.entrer(m.id, o ^ 1);
      } else c.length = n;
      m.iChemin = 0;
      return true;
    }
    m.chemin.length = 0; m.iChemin = 0;
    if (!g.chemin(m.noeud, but, m.chemin)) return false;
    if (m.chemin.length > 0) { m.s = 0; m.attente = 0; this.entrer(m.id, m.chemin[0]); }
    return true;
  }

  /** Avance d'un pas de `this.dt` à l'allure du marcheur. Rend vrai à l'instant où il atteint sa destination. */
  avancer(m: Marcheur): boolean {
    const g = this.graphe;
    const dt = this.dt, vmax = m.allure;
    let cx: number, cy: number, cz: number;
    let arrive = false;
    m.vitesse = 0;
    if (m.immobile) return false;
    let lateral = m.decalage;
    if (this.enTrajet(m)) {
      let o = m.chemin[m.iChemin];
      let e = g.aretes[o >> 1];
      let reste = vmax * ALLURE[e.type] * dt;
      let voie = (e.largeur ?? 2) * 0.25;
      const d = this.devant[m.id];
      if (d >= 0 && reste > 0) {
        const a = this.marcheurs[d];
        const ecart = a.s - m.s;
        if (!a.immobile && ecart >= 0 && ecart < ESPACEMENT + reste) {
          // Un corps nettement plus lent se double par la gauche ; sinon on reste derrière.
          if (a.vitesse < 0.7 * vmax * ALLURE[e.type] || m.attente > PATIENCE) voie -= 0.7;
          else {
            const permis = Math.max(0, ecart - ESPACEMENT);
            if (permis < 0.2 * reste) m.attente += dt;
            reste = permis;
          }
        } else if (a.immobile && Math.abs(ecart) < 2) voie -= 0.7;
        else m.attente = 0;
      } else m.attente = 0;
      const avant = reste;
      let parcouru = 0;
      for (;;) {
        const L = g.longueur[o >> 1];
        if (m.s + reste < L) { m.s += reste; parcouru += reste; break; }
        const morceau = L - m.s;
        if (m.iChemin + 1 < m.chemin.length) {
          const suivant = m.chemin[m.iChemin + 1];
          const q = this.queue[suivant];
          if (q >= 0 && m.attente <= PATIENCE) {
            const b = this.marcheurs[q];
            if (!b.immobile && b.s < ESPACEMENT * 0.6 && b.vitesse > 0.3 * vmax) { m.s = L; parcouru += morceau; m.attente += dt; break; }
          }
          reste -= morceau; parcouru += morceau;
          this.sortir(m.id); m.iChemin++; o = suivant; e = g.aretes[o >> 1]; m.s = 0; this.entrer(m.id, o);
          voie = (e.largeur ?? 2) * 0.25;
          if (m.attente > PATIENCE) m.attente = 0;
        } else {
          parcouru += morceau; this.sortir(m.id);
          m.noeud = g.arrivee(o); m.chemin.length = 0; m.iChemin = 0; m.s = 0; m.attente = 0; arrive = true; break;
        }
      }
      m.metres += parcouru;
      m.vitesse = dt > 0 ? (parcouru > 0 ? Math.min(parcouru, avant) / dt : 0) : 0;
      lateral += Math.max(-0.8 * dt, Math.min(0.8 * dt, voie - lateral));
      m.decalage = lateral;
    }
    const enRoute = !arrive && this.enTrajet(m);
    if (enRoute) {
      const o = m.chemin[m.iChemin];
      const p = g.noeuds[g.origine(o)], q = g.noeuds[g.arrivee(o)];
      const L = g.longueur[o >> 1];
      const k = m.s / L;
      const ux = (q.x - p.x) / L, uz = (q.z - p.z) / L;
      // droite d'un marcheur qui avance selon (ux, uz), Y vers le haut : (-uz, ux)
      cx = p.x + (q.x - p.x) * k - uz * lateral;
      cy = p.y + (q.y - p.y) * k;
      cz = p.z + (q.z - p.z) * k + ux * lateral;
    } else {
      const n = g.noeuds[m.noeud];
      cx = n.x + m.placeX; cy = n.y; cz = n.z + m.placeZ;
    }
    const dx = cx - m.x, dy = cy - m.y, dz = cz - m.z;
    const dist2 = dx * dx + dy * dy + dz * dz;
    if (dist2 > 1e-8) {
      const dist = Math.sqrt(dist2);
      // en route on rattrape sa voie ; à l'arrêt on rejoint sa place au pas, et la vitesse le dit (pas de glissade)
      const pas = Math.max(vmax, 0.3) * (enRoute ? 1.8 : 1) * dt;
      const k = pas >= dist ? 1 : pas / dist;
      if ((!enRoute || m.vitesse === 0) && dt > 0 && dist > 0.02) m.vitesse = (dist * k) / dt;
      m.x += dx * k; m.y += dy * k; m.z += dz * k;
      if (dist > 0.05 && dx * dx + dz * dz > 1e-6) m.cap = Math.atan2(dx, dz);
    }
    return arrive;
  }
}
