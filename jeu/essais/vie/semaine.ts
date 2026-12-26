/** Une semaine d'un quartier de 300 habitants, en chiffres. Usage : node --experimental-strip-types jeu/essais/vie/semaine.ts [graine] [habitants] */
import { ESPECES, quartierEssai, Vie } from '../../src/vie/index.ts';
import type { EspeceId } from '../../src/vie/index.ts';

const graine = Number(process.argv[2] ?? 1), nombre = Number(process.argv[3] ?? 300);
const JOURS = 7, DT = 0.5, PAS_HEURE = 120 / DT;
const v = new Vie(graine, quartierEssai(nombre));
const res = v.habitants.filter(h => h !== v.huissier && h !== v.vannier);
const jourCourant = { arrets: 0, injections: 0, echanges: 0, arretes: 0, secours: 0, geles: 0, saisies: 0, attente: 0 };
const causes: Record<string, number> = {};
const debutFile = new Map<number, number>();
let attentes = 0, sommeAttente = 0, pireAttente = 0;
v.abonner(e => {
  if (e.type === 'arret_debut') jourCourant.arrets++;
  if (e.type === 'injection') jourCourant.injections++;
  if (e.type === 'echange') jourCourant.echanges++;
  if (e.type === 'secours') jourCourant.secours++;
  if (e.type === 'gele') jourCourant.geles++;
  if (e.type === 'saisie') jourCourant.saisies++;
  if (e.type === 'habitant_arrete') { jourCourant.arretes++; causes[`${e.nom} en ${v.habitants[e.habitant!].activite}`] = (causes[`${e.nom} en ${v.habitants[e.habitant!].activite}`] ?? 0) + 1; }
});

// Coupure affichée la veille : la rue du Laitier, six heures, au jour 3 à 9 h.
let coupe = false;
const profil = Array.from({ length: 24 }, () => ({ travail: 0, veille: 0, trajet: 0, poste: 0, libre: 0, vap: 0, bat: 0, cad: 0, arretes: 0, n: 0 }));
const lignes: string[] = [];
const t0 = performance.now();
let dernierJour = 0;
const detteAvant = res.map(h => h.livret.dette);
for (let heure = 0; heure < JOURS * 24; heure++) {
  for (let i = 0; i < PAS_HEURE; i++) {
    v.avancer(DT);
    if (i % 20 === 0) {
      for (const h of res) {
        if (h.activite === 'file') { if (!debutFile.has(h.id)) debutFile.set(h.id, v.horloge.t); }
        else if (debutFile.has(h.id)) {
          const a = v.horloge.t - debutFile.get(h.id)!; debutFile.delete(h.id);
          attentes++; sommeAttente += a; if (a > pireAttente) pireAttente = a;
        }
      }
    }
  }
  if (!coupe && v.horloge.jour === 3 && v.horloge.heure >= 8.5) { v.couperVanne(1, 6); coupe = true; }
  const s = v.statistiques(), p = profil[Math.floor(v.horloge.heure)];
  const a = s.activites, vivants = s.habitants;
  p.travail += a.travail ?? 0; p.veille += a.veille ?? 0; p.trajet += a.trajet ?? 0; p.poste += (a.file ?? 0) + (a.recharge ?? 0);
  p.libre += vivants - (a.travail ?? 0) - (a.veille ?? 0) - (a.trajet ?? 0) - (a.file ?? 0) - (a.recharge ?? 0);
  p.vap += s.vapeurMoyenne; p.bat += s.batterieMoyenne; p.cad += s.cadenceMoyenne; p.arretes += s.etats.arrete ?? 0; p.n++;
  if (v.horloge.jour !== dernierJour) {
    const caisses = v.postes.reduce((x, q) => x + q.caisses.filter(c => c > 297).length, 0);
    const c = jourCourant;
    let hausse = 0;
    res.forEach((h, i) => { hausse += h.livret.dette - detteAvant[i]; detteAvant[i] = h.livret.dette; });
    lignes.push(`${String(dernierJour + 1).padStart(4)} ${String(s.habitants).padStart(5)} ${s.vapeurMoyenne.toFixed(2)} ${s.batterieMoyenne.toFixed(2)} `
      + `${s.cadenceMoyenne.toFixed(2)} ${(c.injections / nombre).toFixed(2).padStart(5)} ${(c.echanges / nombre).toFixed(2).padStart(5)} `
      + `${String(c.arretes).padStart(6)} ${String(c.secours).padStart(5)} ${String(c.geles).padStart(4)} ${String(c.saisies).padStart(5)} ${String(caisses).padStart(6)} ${(hausse / res.length / 1000).toFixed(2).padStart(6)}`);
    for (const k of Object.keys(c) as (keyof typeof c)[]) c[k] = 0;
    dernierJour = v.horloge.jour;
  }
}
const duree = performance.now() - t0;

console.log(`graine ${graine}, ${nombre} habitants, ${v.postes.length} postes, ${JOURS} jours en ${(duree / 1000).toFixed(1)} s de calcul\n`);
console.log('jour  hab  vap  bat  cad  inj/h éch/h arrêts secou gel saisi pleines hausse dette th/hab  (journées de 0 h à 0 h ; la 1re part de 4 h 30)');
for (const l of lignes) console.log(l);
console.log('\nheure travail veille trajet poste libre  vap  bat  cad arrêtés (moyennes sur la semaine)');
profil.forEach((p, h) => {
  if (!p.n) return;
  const m = (x: number): string => (x / p.n).toFixed(0).padStart(5);
  console.log(`${String(h).padStart(3)} h ${m(p.travail)}  ${m(p.veille)}  ${m(p.trajet)} ${m(p.poste)} ${m(p.libre)} ${(p.vap / p.n).toFixed(2)} ${(p.bat / p.n).toFixed(2)} ${(p.cad / p.n).toFixed(2)} ${(p.arretes / p.n).toFixed(1)}`);
});

console.log('\nespèce        nb  inj/j éch/j crédit journée th/j  solde th/j  hors loyer et huile  (canon : -1,6 ; coursier -8)');
for (const id of Object.keys(ESPECES) as EspeceId[]) {
  const g = res.filter(h => h.espece === id && h.travail >= 0 && h.etat !== 'gele' && h.etat !== 'refondu');
  if (!g.length) continue;
  const moy = (f: (h: (typeof g)[number]) => number): number => g.reduce((a, h) => a + f(h), 0) / g.length / JOURS;
  const t = (k: 'journee' | 'injection' | 'echange' | 'interets' | 'alcove' | 'huile' | 'secours') => moy(h => h.livret.totaux[k]) / 1000;
  const hors = t('journee') - t('injection') - t('echange') - t('interets') - t('secours');
  console.log(`${id.padEnd(12)} ${String(g.length).padStart(3)} ${moy(h => h.livret.nombres.injection).toFixed(1).padStart(6)} ${moy(h => h.livret.nombres.echange).toFixed(1).padStart(5)} `
    + `${t('journee').toFixed(1).padStart(12)} ${(hors - t('alcove') - t('huile')).toFixed(2).padStart(15)} ${hors.toFixed(2).padStart(14)}`);
}
const chom = res.filter(h => h.travail < 0 && h.etat !== 'refondu');
if (chom.length) console.log(`sans numéro  ${chom.length}  dépense ${(chom.reduce((a, h) => a - h.livret.soldes.reduce((x, y) => x + y, 0), 0) / chom.length / JOURS / 1000).toFixed(1)} th/j  (canon : 9 à 12)`);
console.log(`\nfile au poste : ${attentes} passages, attente moyenne ${(sommeAttente / attentes / 60).toFixed(1)} min de jeu, pire ${(pireAttente / 60).toFixed(0)} min`);
console.log('arrêts par cause :', causes);

// Coût d'un pas à 60 images par seconde avec 400 habitants
const w = new Vie(graine, quartierEssai(400));
for (let i = 0; i < 4000; i++) w.avancer(1 / 60);
const temps: number[] = [];
for (let i = 0; i < 20000; i++) { const a = performance.now(); w.avancer(1 / 60); temps.push(performance.now() - a); }
temps.sort((a, b) => a - b);
console.log(`\n400 habitants à 60 images/s : moyenne ${(temps.reduce((a, b) => a + b, 0) / temps.length).toFixed(3)} ms, médiane ${temps[10000].toFixed(3)}, 99 % ${temps[19800].toFixed(3)}, pire ${temps[19999].toFixed(2)} ms ; sauvegarde ${(w.sauver().length / 1024).toFixed(0)} Ko`);
