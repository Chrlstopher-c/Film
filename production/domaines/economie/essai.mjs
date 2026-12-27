// Essai d'equilibre du marche. Usage : node essai.mjs [jours=7] [tirages=400]
// Aucune dependance. Lit marche.json, simule par demi-heures, compare les facons de vivre du 0417.
import { readFileSync } from 'node:fs'
const M = JSON.parse(readFileSync(new URL('./marche.json', import.meta.url))), F = M.facteur
const JOURS = +(process.argv[2] ?? 7), N = +(process.argv[3] ?? 400)
const alea = g => () => { g |= 0; g = g + 0x6D2B79F5 | 0; let t = Math.imul(g ^ g >>> 15, 1 | g); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 }

export const facteur = r => r <= 1 ? F.plafond - r * (F.plafond - 1) : Math.max(F.plancher, 1 - F.coude * (r - 1))
// le tambour de l'eau est soude : elle vient par conduite, son prix ne bouge pas
export function prix(m, stock) {
  if (m.fixe) return m.repere
  const p = m.repere * facteur(stock / m.cible), a = m.repere > 10 ? F.arrondi_des_dix : F.arrondi; return Math.round(Math.round(p / a) * a * 100) / 100 }

function semaine(graine, vie) {
  const R = alea(graine), stock = {}, retard = {}, min = {}, max = {}, vide = {}, porte = {}
  for (const m of M.marchandises) { stock[m.id] = m.cible; retard[m.id] = 0; min[m.id] = 1e9; max[m.id] = 0; vide[m.id] = 0 }
  const J = { poche: 0, livret: 0, saisi: 0, seaux: 0, gage: 0, portages: 0 }
  const caisse = { ventes: 0, achats: 0 }, T = M.travaux
  if (vie.gage) { J.gage = M.gages[vie.gage]; J.poche += J.gage }
  for (let j = 0; j < JOURS; j++) {
    let aPorter = 0
    const gel = R() < M.evenements.gel.par_nuit, vanne = R() < M.evenements.vanne_fermee.par_jour, saisie = R() < M.evenements.saisie.par_jour
    for (const m of M.marchandises) {
      const L = m.livraison
      if (L.par === 'péniche' && gel) retard[m.id] = 2
      if (retard[m.id] > 0) { retard[m.id]--; porte[m.id] ||= j % L.jours === 0; continue }
      if (j % L.jours === 0 || porte[m.id]) {
        porte[m.id] = false
        const q = Math.round(L.quantite * (0.85 + 0.3 * R())); stock[m.id] = Math.min(stock[m.id] + q, 2.2 * m.cible)
        if (L.par === 'péniche' || L.par === 'convoi') aPorter += q * m.kg
      }
    }
    if (saisie) { stock.fer += 60; stock.cuivre += 6; stock.genou += 1 }
    // les habitants achetent pendant les deux marches ; au-dela de 1,5 fois le repere, un sur deux repart l'anse vide
    for (const [a, b] of M.ouvertures) for (let h = a; h < b; h += 0.5) for (const m of M.marchandises) {
      const pas = 0.5 / M.ouvertures.reduce((s, [x, y]) => s + Math.ceil((y - x) * 2) / 2, 0), p = prix(m, stock[m.id])
      let q = m.conso * pas * (0.8 + 0.4 * R()); if (vanne && m.id === 'huile') q *= 1.5
      if (p > F.seuil_refus * m.repere && !m.achete) q *= 1 - F.part_refus
      if (q > stock[m.id]) { q = stock[m.id]; vide[m.id]++ }
      stock[m.id] -= q; m.achete ? caisse.achats += q * p : caisse.ventes += q * p
      min[m.id] = Math.min(min[m.id], p); max[m.id] = Math.max(max[m.id], p)
    }
    // le 0417
    J.livret += vie.quart ? M.livret_par_jour.quart_fait : M.livret_par_jour.quart_manque
    if (vie.porte) {
      const charge = T.portage.charge_kg * (vie.gage === 'avant_bras' ? 0.5 : 1)
      const n = Math.min(Math.ceil(aPorter * T.portage.part_du_joueur / charge), vie.quart ? T.portage.max_par_jour : 2 * T.portage.max_par_jour)
      J.portages += n; J.poche += n * T.portage.gain * charge / 100; J.livret -= n * T.portage.depense_injection
    }
    if (vie.rebut) { J.poche += T.rebut.kg_par_jour * prix(M.marchandises[5], stock.fer); stock.fer += T.rebut.kg_par_jour }
    if (vie.colis) { if (R() < T.colis_de_mahaut.risque) { J.saisi += J.poche; J.poche = 0; J.livret -= T.colis_de_mahaut.visite } else J.poche += T.colis_de_mahaut.gain }
    if (vie.accapare) {
      const m = M.marchandises[0], p = prix(m, stock.houille), cap = vie.gage ? T.accapareur.seaux_avec_gage : T.accapareur.seaux_sans_gage
      if (p <= T.accapareur.achat_sous * m.repere) while (J.seaux < cap && J.poche >= p) { J.seaux++; J.poche -= p; stock.houille-- }
      else if (p >= T.accapareur.vente_sur * m.repere) { J.poche += J.seaux * p * m.rachat; stock.houille += J.seaux; J.seaux = 0 }
    }
    if (J.poche > M.huissier.poche_visible && !vie.cache && R() < M.huissier.chance_par_jour) { J.saisi += J.poche; J.poche = 0; J.livret -= M.huissier.visite }
  }
  if (J.gage) { J.poche -= J.gage + Math.ceil(J.gage / 5) * M.gages.interet_par_tranche_de_5 * JOURS }
  J.poche += J.seaux * M.marchandises[0].repere * M.marchandises[0].rachat
  return { J, min, max, vide, caisse, stock }
}
const VIES = {
  'quart seul': { quart: 1 },
  'quart, portage': { quart: 1, porte: 1 },
  'quart, portage, rebut': { quart: 1, porte: 1, rebut: 1 },
  'portage, rebut, sans quart': { porte: 1, rebut: 1 },
  'quart, colis de Mahaut': { quart: 1, colis: 1 },
  'tout a la fois, sans gage': { quart: 1, porte: 1, rebut: 1, colis: 1, accapare: 1 },
  'quart, rebut, accapareur': { quart: 1, rebut: 1, accapare: 1 },
  'avant-bras gage, accapareur': { quart: 1, rebut: 1, accapare: 1, gage: 'avant_bras', cache: 1 },
}
const f = (x, n = 1) => x.toFixed(n).padStart(8)
console.log(`${JOURS} jours, ${N} tirages\n\nvie menee                      poche   livret    total   pire 5 %  meilleur 5 %`)
const res = {}
for (const [nom, v] of Object.entries(VIES)) {
  const T = Array.from({ length: N }, (_, i) => semaine(i + 1, v).J), t = T.map(x => x.poche + x.livret).sort((a, b) => a - b), moy = k => T.reduce((s, x) => s + x[k], 0) / N
  res[nom] = { poche: moy('poche'), livret: moy('livret'), pire: t[N * .05 | 0], mieux: t[N * .95 | 0] }
  console.log(nom.padEnd(28), f(res[nom].poche), f(res[nom].livret), f(res[nom].poche + res[nom].livret), f(res[nom].pire), f(res[nom].mieux))
}
const S = Array.from({ length: N }, (_, i) => semaine(i + 1, { quart: 1 }))
console.log('\nmarchandise   repere   bas 5 %   haut 5 %   crochets vides par semaine   stock final / cible')
let bouge = 0
for (const m of M.marchandises) {
  const a = S.map(s => s.min[m.id]).sort((x, y) => x - y), b = S.map(s => s.max[m.id]).sort((x, y) => x - y)
  const bas = a[N * .05 | 0], haut = b[N * .95 | 0]; if (haut > bas) bouge++
  console.log(m.id.padEnd(12), f(m.repere, 2), f(bas, 2), f(haut, 2), f(S.reduce((s, x) => s + x.vide[m.id], 0) / N, 2).padStart(20), f(S.reduce((s, x) => s + x.stock[m.id] / m.cible, 0) / N, 2).padStart(20))
}
console.log(`\nhalle, par jour : ventes ${f(S.reduce((s, x) => s + x.caisse.ventes, 0) / N / JOURS)} th, rebut paye ${f(S.reduce((s, x) => s + x.caisse.achats, 0) / N / JOURS)} th ; portages par semaine ${f(Array.from({ length: N }, (_, i) => semaine(i + 1, { quart: 1, porte: 1 }).J.portages).reduce((a, b) => a + b, 0) / N)}`)
// garde-fous : l'essai echoue si l'equilibre casse
const tests = [
  ['neuf prix bougent, celui de l\'eau est soude', bouge === 9],
  ['travailler honnetement ne libere personne', res['quart, portage, rebut'].poche + res['quart, portage, rebut'].livret < 2 * JOURS],
  ['sans quart, on coule', res['portage, rebut, sans quart'].poche + res['portage, rebut, sans quart'].livret < res['quart seul'].livret],
  ['le colis paie mieux que le portage et peut ruiner', res['quart, colis de Mahaut'].poche > res['quart, portage'].poche && res['quart, colis de Mahaut'].pire < res['quart, portage'].pire],
  ['la cuve de 180 th reste hors de portee en 21 jours', Math.max(...Object.values(res).map(r => r.mieux)) * 21 / JOURS < 180],
]
console.log(''); let mal = 0; for (const [t, ok] of tests) { console.log(ok ? 'tenu  ' : 'CASSE ', t); if (!ok) mal++ }
process.exit(mal ? 1 : 0)
