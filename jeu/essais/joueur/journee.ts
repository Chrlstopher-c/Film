// Une journée du 0417 jouée avec les lois du jeu : réserves, poste, horloge et livret.
import { BORNE, MARCHE, REPOS, TRAVAIL, VEILLE } from '../../src/vie/energie.ts'
import type { Effort } from '../../src/vie/energie.ts'
import { BAR_AU_POSTE, CorpsJoueur } from '../../src/joueur/lois.ts'
import { Arret, avancerPoste, creerPoste, creerRue, seuilCaisse } from '../../src/joueur/recharge.ts'

export const PAS = 30 // secondes de jeu : une seconde réelle
const DEHORS = -9    // K-V04

export function monde(c = new CorpsJoueur(undefined, 17)) {
  c.presence = 0
  const poste = creerPoste(0, 0, 0), rue = creerRue()
  const b = { injections: 0, echanges: 0, secours: 0, ralenti: 0 }
  c.surDette(v => { if (v.motif === 'injection') b.injections++; if (v.motif === 'caisse') b.echanges++ })
  const pas = () => { let h = c.heure + PAS / 3600; if (h >= 24) h -= 24; c.horloge(h); avancerPoste(poste, PAS, rue, () => { }, 0) }
  const tic = (effort: Effort, temperature: number, o: { couvert?: boolean; metres?: number; marche?: number; service?: boolean } = {}) => {
    pas(); c.avancer(PAS, { effort, temperature, dehors: DEHORS, ...o }); b.ralenti = Math.max(b.ralenti, 1 - c.propre)
    if (c.arret) { b.secours++; c.secourir('passant') }
  }
  const arret = (caisse?: boolean) => {
    const a = new Arret(c, poste, rue, caisse === undefined ? seuilCaisse(c.heure) : caisse ? 1 : 0); if (!a.commencer()) return
    for (let fini = false; !fini;) { pas(); fini = a.avancer(PAS); c.avancer(PAS, { effort: BORNE, temperature: DEHORS, service: true }) }
  }
  const marcher = (metres: number) => { const s = metres / 1.35 * 30; for (let t = 0; t < s; t += PAS) tic(MARCHE, DEHORS, { metres: metres * PAS / s, marche: metres / 1.35 * PAS / s }) }
  /** avance jusqu'à h, dans la même journée de veille à veille */
  const jusqua = (h: number, f: () => void) => { while (((h - c.heure + 24) % 24) > PAS / 3600 && ((h - c.heure + 24) % 24) < 20) f() }
  const nuit = () => {
    c.inscrire('alcove'); let cles = false
    jusqua(17, () => { tic(VEILLE, 26, { couvert: true }); c.remplirEau(); if (!cles && c.heure > 15 && c.heure < 17) { cles = true; c.remonter(Math.min(20, Math.floor((1 - c.ressort) * 40))) } })
  }
  const travail = () => tic(TRAVAIL, 12, { service: true })
  const buvette = () => tic(REPOS, 18)

  /** la journée d'un 0417 prudent : il va au poste aux seuils des habitants, puis fait le plein pour la nuit */
  const journee = (bar = BAR_AU_POSTE, loin = 30) => {
    // au réveil la cuve est au plus bas : la borne d'abord, la plus proche
    marcher(30); arret(); marcher(60)
    let pause = false
    // quart de nuit, 18 h à 6 h (arbitrage 24)
    jusqua(5.75, () => {
      travail()
      const s = c.seuils(40)
      if ((c.pression < bar || c.batterie < s.batterie) && (c.heure < 4.75 || c.heure >= 17 || c.vapeur < 0.15 || c.batterie < 0.08)) { marcher(loin); arret(); marcher(loin) }
      if (!pause && c.heure < 12) { pause = true; c.remplirEau() }
    })
    marcher(30); if (c.vapeur < 0.3) arret(); marcher(50) // le retour
    jusqua(6.5, buvette); c.remplirEau()
    marcher(40); arret(); marcher(40); nuit()
  }
  return { c, journee, bilan: b }
}

/** moyennes par jour sur n jours, après un jour de mise en route ; le solde ordinaire exclut alcôve et burette */
export function moyenne(n = 30, bar = BAR_AU_POSTE, loin = 30) {
  const m = monde(); m.journee(bar, loin)
  const d = m.c.dette, i = m.bilan.injections, e = m.bilan.echanges
  let alcoves = 0; m.c.surDette(v => { if (v.motif === 'alcôve') alcoves += v.montant })
  for (let k = 0; k < n; k++) m.journee(bar, loin)
  return { injections: (m.bilan.injections - i) / n, caisses: (m.bilan.echanges - e) / n, solde: -(m.c.dette - d - alcoves) / n, secours: m.bilan.secours, ralenti: m.bilan.ralenti }
}
