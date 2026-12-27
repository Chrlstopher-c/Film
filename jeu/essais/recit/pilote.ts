// Le pilote : il joue les dix chapitres à pied. Il marche par le graphe de quartier.json avec les collisions, vise, appuie sur E,
// tient la pelle, porte les caisses, prend l'ascenseur. Il ne se téléporte jamais de lui-même. Il note tout ce qui coince.
//   node essais/recit/pilote.ts [--branche=1] [--course] [--de=ch5] [--a=10.fin] [--detail]
import { monter, type Banc } from './banc.ts'

export interface Options { reponses?: Record<string, number>; course?: boolean; de?: string; a?: string; suivre?: (s: string) => void; /** secondes d'attente ajoutées à chaque étape : un joueur qui traîne */ flane?: number; /** le joueur va au poste quand le corps le lui demande */ prudent?: boolean; /** à la relance après un réglage */ avant?: (b: Banc) => void }
export interface Etape { id: string; duree: number; metres: number; bar: number; caisse: number; ressort: number; eau: number; avis: string[]; soucis: string[] }
export interface Bilan { fini: boolean; etapes: Etape[]; soucis: string[]; chutes: string[]; secondes: number; dette: number; journal: Banc['journal'] }

type P = { x: number; y: number; z: number }
const PAS_GRILLE = .35, R = .27, H = 1.72

export async function piloter(o: Options = {}): Promise<Bilan> {
  const b = await monter(), { jeu, M, scenario: sc } = b
  const THREE = await b.serveur.ssrLoadModule('three') as typeof import('three')
  const { Graphe } = await b.serveur.ssrLoadModule('/src/vie/navigation.ts') as typeof import('../../src/vie/navigation.ts')
  const plan = (await b.serveur.ssrLoadModule('/src/monde/chargeur.ts') as any).plan
  const G = new Graphe(plan.vie.noeuds, plan.vie.aretes), col = jeu.monde.collisions, J = jeu.joueur
  b.reponses = o.reponses ?? {}
  o.avant?.(b)
  const soucis: string[] = [], chutes: string[] = [], etapes: Etape[] = []
  let courante: Etape | null = null
  const noter = (s: string) => { if (soucis.includes(s)) return; soucis.push(s); courante?.soucis.push(s); o.suivre?.('  ! ' + s) }
  const f1 = (v: number) => v.toFixed(1), lieuDe = (n: string): P => { const p = sc.lieux[n].pos; return { x: p[0], y: p[1], z: p[2] } }

  // ----- un pas du monde, et ce qu'on relève au passage -----
  let lus = 0, xa = J.pos.x, za = J.pos.z
  const pas = async (dt = .05) => {
    await b.pas(dt)
    const c = jeu.services.corps, d = Math.hypot(J.pos.x - xa, J.pos.z - za); xa = J.pos.x; za = J.pos.z
    if (courante) {
      courante.duree += dt; if (d < 2) courante.metres += d
      courante.bar = Math.min(courante.bar, c.pression); courante.caisse = Math.min(courante.caisse, c.batterie); courante.ressort = Math.min(courante.ressort, c.ressort); courante.eau = Math.min(courante.eau, c.eau)
    }
    for (; lus < b.journal.length; lus++) { const l = b.journal[lus]; if (l.genre === 'avis:danger') { courante?.avis.push(l.texte); if (/Arrêt\.$/.test(l.texte)) chutes.push(`${M.etape} : ${l.texte}`) } }
  }
  const attendre = async (s: number) => { for (let t = 0; t < s; t += .05) await pas() }
  const lacher = () => { jeu.entrees.avance = 0; jeu.entrees.course = false }
  const occupe = () => jeu.services.sequences.enCours || J.bloque && !['pelle', 'assis', 'chauffer'].includes(jeu.services.interactions.occupe)

  // ----- la marche -----
  const q = new THREE.Vector3()
  /** hauteur du sol si un corps tient debout là, sinon null */
  const tient = (x: number, y: number, z: number): number | null => {
    const s = col.sol(x, y + .7, z, 1.6); if (s === null) return null
    // pas au bord d'un trou : un corps s'y coince
    for (const [dx, dz] of [[R, 0], [-R, 0], [0, R], [0, -R]]) if (col.sol(x + dx, y + .7, z + dz, 1.6) === null) return null
    q.set(x, s + .02, z); col.pousser(q, R, H); return Math.hypot(q.x - x, q.z - z) < .06 && Math.abs(q.y - s) < .45 ? s : null
  }
  const libre = (a: P, c: P) => {
    const L = Math.hypot(c.x - a.x, c.z - a.z), n = Math.ceil(L / .25); let y = a.y
    for (let i = 1; i <= n; i++) { const s = tient(a.x + (c.x - a.x) * i / n, y, a.z + (c.z - a.z) * i / n); if (s === null) return false; y = s }
    return Math.abs(y - c.y) < 1
  }
  const memoire = new Map<string, number | null>()
  /** A* sur une grille de 35 cm, à un niveau : rend le trajet, ou null si le but est muré */
  const grille = (de: P, a: P, arrive = .5): P[] | null => {
    const cle = (i: number, j: number) => i * 100000 + j, gx = (i: number) => i * PAS_GRILLE
    const sol = (i: number, j: number, y: number) => { const k = `${i},${j},${Math.round(y / 2)}`; let s = memoire.get(k); if (s === undefined) memoire.set(k, s = tient(gx(i), y, gx(j))); return s }
    const i0 = Math.round(de.x / PAS_GRILLE), j0 = Math.round(de.z / PAS_GRILLE), h = (i: number, j: number) => Math.hypot(gx(i) - a.x, gx(j) - a.z)
    const ouverts: [number, number, number, number][] = [[h(i0, j0), 0, i0, j0]], g = new Map([[cle(i0, j0), 0]]), venu = new Map<number, number>(), ys = new Map([[cle(i0, j0), de.y]])
    for (let n = 0; ouverts.length && n < 60000; n++) {
      let k = 0; for (let m = 1; m < ouverts.length; m++) if (ouverts[m][0] < ouverts[k][0]) k = m
      const [, c, i, j] = ouverts[k]; ouverts[k] = ouverts[ouverts.length - 1]; ouverts.pop()
      if (h(i, j) <= arrive) { const chemin: P[] = []; for (let u = cle(i, j); u !== undefined; u = venu.get(u)!) { const ui = Math.round(u / 100000), uj = u - ui * 100000; chemin.push({ x: gx(ui), y: ys.get(u)!, z: gx(uj) }) } return chemin.reverse() }
      for (const [di, dj, d] of [[1, 0, 1], [-1, 0, 1], [0, 1, 1], [0, -1, 1], [1, 1, 1.414], [1, -1, 1.414], [-1, 1, 1.414], [-1, -1, 1.414]]) {
        const u = cle(i + di, j + dj), v = c + d * PAS_GRILLE; if ((g.get(u) ?? 1e9) <= v) continue
        const y = ys.get(cle(i, j))!, s = sol(i + di, j + dj, y); if (s === null || Math.abs(s - y) > .4) continue
        g.set(u, v); ys.set(u, s); venu.set(u, cle(i, j)); ouverts.push([v + h(i + di, j + dj), v, i + di, j + dj])
      }
    }
    return null
  }
  const noeud = (p: P) => {
    const L = plan.vie.noeuds.map((n: P, i: number) => [Math.hypot(n.x - p.x, n.z - p.z) + Math.abs(n.y - p.y) * 20, i]).sort((a: number[], c: number[]) => a[0] - c[0])
    for (let k = 0; k < 8; k++) { const i = L[k][1]; if (libre(p, plan.vie.noeuds[i])) return i }
    return L[0][1]
  }
  /** points de passage : le graphe d'un bout à l'autre, puis les derniers mètres à la grille */
  const route = (but: P): P[] => {
    if (Math.hypot(but.x - J.pos.x, but.z - J.pos.z) < 14) { if (libre(J.pos, but)) return [but]; const g = grille(J.pos, but); if (g) return g }
    const a = noeud(J.pos), z = noeud(but), aretes: number[] = []
    if (!G.chemin(a, z, aretes)) { noter(`graphe : pas de chemin du nœud ${a} au nœud ${z}`); return grille(J.pos, but) ?? [but] }
    const pts: P[] = [plan.vie.noeuds[a], ...aretes.map(x => plan.vie.noeuds[G.arrivee(x)])]
    // on ne revient pas en arrière pour rejoindre le premier nœud
    while (pts.length > 1 && libre(J.pos, pts[1])) pts.shift()
    while (pts.length > 1 && libre(pts[pts.length - 2], but)) pts.pop()
    // un nœud pris dans un réverbère ou une borne : on passe à côté
    // une arête du graphe qui passe sur un trou ou dans un mur se recalcule à la grille
    const net = [...pts.filter(p => tient(p.x, p.y, p.z) !== null), but], trajet: P[] = []
    let de: P = J.pos
    for (const p of net) { if (Math.abs(p.y - de.y) < 1 && Math.hypot(p.x - de.x, p.z - de.z) < 30 && !libre(de, p)) trajet.push(...grille(de, p) ?? [p]); else trajet.push(p); de = p }
    return trajet
  }
  /** marche jusqu'à « but » à « pres » mètres ; « jusqua » interrompt. Faux si l'on n'y arrive pas */
  const marcher = async (but: P, pres = .45, jusqua: () => boolean = () => false): Promise<boolean> => {
    if (Math.abs(but.y - J.pos.y) > 3) { if (!await ascenseur(but.y > J.pos.y)) return false }
    let pts = route(but), i = 0, repere = { x: J.pos.x, z: J.pos.z }, t = 0, essais = 0
    for (let n = 0; n < 12000; n++) {
      if (jusqua()) { lacher(); return true }
      if (Math.hypot(but.x - J.pos.x, but.z - J.pos.z) <= pres && Math.abs(but.y - J.pos.y) < 1.5) { lacher(); return true }
      if (occupe()) { lacher(); await pas(); if (n % 200 === 199) jeu.entrees.appuyer(J.bloque ? 'KeyE' : 'Space'); t = 0; continue }
      while (i < pts.length - 1 && Math.hypot(pts[i].x - J.pos.x, pts[i].z - J.pos.z) < .3) i++
      const c = pts[i]; J.lacet = Math.atan2(c.x - J.pos.x, c.z - J.pos.z); jeu.entrees.avance = i === pts.length - 1 && Math.hypot(c.x - J.pos.x, c.z - J.pos.z) < 1 ? .55 : 1; jeu.entrees.course = !!o.course
      await pas(); t += .05
      if (process.env.TRACE && n % 20 === 0) console.log('    ', f1(J.pos.x), f1(J.pos.z), '->', f1(c.x), f1(c.z))
      if (t >= 2.5) {
        t = 0
        if (Math.hypot(J.pos.x - repere.x, J.pos.z - repere.z) < .8 * Math.min(1, J.cadence)) {
          essais++
          const gene = (jeu.services.trafic?.vehicules ?? []).find((v: any) => v.pos.distanceTo(J.pos) < 4)
          // un joueur recule devant un tram arrêté, puis contourne
          if (gene) for (let k = 0; k < 8; k++) { const de = { x: J.pos.x, z: J.pos.z }; J.lacet = Math.atan2(J.pos.x - gene.pos.x, J.pos.z - gene.pos.z) + k * Math.PI / 4; jeu.entrees.avance = 1; await attendre(1.5); lacher(); if (Math.hypot(J.pos.x - de.x, J.pos.z - de.z) > 1) { await attendre(3); break } }
          const suite = pts.slice(i).find(p => Math.hypot(p.x - J.pos.x, p.z - J.pos.z) > 4 && tient(p.x, p.y, p.z) !== null) ?? but, g = grille(J.pos, suite, .7)
          if (essais <= 1) noter(`accroche en (${f1(J.pos.x)} ; ${f1(J.pos.y)} ; ${f1(J.pos.z)}) vers (${f1(c.x)} ; ${f1(c.z)})${(jeu.services.trafic?.vehicules ?? []).filter((v: any) => v.pos.distanceTo(J.pos) < 6).map((v: any) => ` près de ${v.nom} (${f1(v.pos.x)} ; ${f1(v.pos.z)})`).join('')}`)
          if (g && essais < 4) pts = [...g, ...pts.slice(pts.indexOf(suite) + 1 || pts.length)]
          else if (essais < 6) pts = grille(J.pos, but, Math.max(.5, pres)) ?? route(but)
          else { noter(`inaccessible : (${f1(but.x)} ; ${f1(but.y)} ; ${f1(but.z)}), bloqué en (${f1(J.pos.x)} ; ${f1(J.pos.z)}), vitesse ${f1(J.vitesse)}, cadence ${f1(J.cadence)}, geste ${J.geste}, tenu ${J.bloque} ${jeu.services.interactions.occupe}`); lacher(); return false }
          i = 0
        }
        repere = { x: J.pos.x, z: J.pos.z }
      }
    }
    lacher(); noter(`trop loin : (${f1(but.x)} ; ${f1(but.z)}) pas atteint en dix minutes`); return false
  }

  // ----- viser et appuyer -----
  const cible = () => jeu.services.interactions.cible
  /** se place et se tourne jusqu'à ce que l'invite soit la bonne */
  // on vise un objet plein depuis le premier endroit libre autour de lui
  const devantDe = (p: P): P => { for (const r of [.7, 1.1]) for (let a = 0; a < 8; a++) { const q = { x: p.x + Math.sin(a * Math.PI / 4) * r, y: p.y, z: p.z + Math.cos(a * Math.PI / 4) * r }; if (tient(q.x, q.y, q.z) !== null) return q } return p }
  const viser = async (point: P, bonne: (c: any) => boolean, quoi: string): Promise<boolean> => {
    const essai = async () => { J.lacet = J.cap = Math.atan2(point.x - J.pos.x, point.z - J.pos.z); await attendre(.2); const c = cible(); return !!c && bonne(c) }
    if (!await marcher(tient(point.x, point.y, point.z) === null ? devantDe(point) : point, .9)) return false
    if (await essai()) return true
    for (const r of [.8, 1.3, .4]) for (let a = 0; a < 8; a++) {
      const p = { x: point.x + Math.sin(a * Math.PI / 4) * r, y: J.pos.y, z: point.z + Math.cos(a * Math.PI / 4) * r }
      if (tient(p.x, p.y, p.z) === null || !libre(J.pos, p)) continue
      await marcher(p, .2); if (await essai()) { if (r > 1) noter(`visée malcommode : ${quoi}`); return true }
    }
    noter(`impossible à viser : ${quoi} en (${f1(point.x)} ; ${f1(point.z)}), l'invite donne « ${cible()?.nom ?? 'rien'} »`)
    return false
  }
  const appuyer = async () => { jeu.entrees.appuyer('KeyE'); await pas() }
  async function ascenseur(monter: boolean): Promise<boolean> {
    const l = lieuDe(monter ? 'montee_bas' : 'montee_haut'), id = 'va:' + (monter ? 'monter' : 'descendre')
    if (!await viser(l, c => c.info.recit === id, `ascenseur (${monter ? 'monter' : 'descendre'})`)) return false
    await appuyer(); for (let t = 0; t < 8 && Math.abs(J.pos.y - (monter ? 25.2 : 0)) > 3; t += .05) await pas()
    await attendre(1); return Math.abs(J.pos.y - (monter ? 25.2 : 0)) < 3
  }

  // ----- les gestes d'une étape -----
  const devant = (nom: string): P => { const l = sc.lieux[nom], a = (l.cap ?? 0) * Math.PI / 180, k = l.cap === undefined ? 0 : .2; return { x: l.pos[0] + Math.sin(a) * k, y: l.pos[1], z: l.pos[2] + Math.cos(a) * k } }
  const borne = (nom: string, g: string): P => { if (g === 'recharge') { const l = sc.lieux[nom], q = jeu.monde.poses.find((k: any) => /^poste_/.test(k.p.p) && Math.hypot(k.p.x - l.pos[0], k.p.z - l.pos[2]) < 2 && Math.abs(k.p.y - l.pos[1]) < 1); if (q) return { x: q.p.x + (l.pos[0] - q.p.x) * .5, y: l.pos[1], z: q.p.z + (l.pos[2] - q.p.z) * .5 } } return devant(nom) }
  const agirRecit = async (lieu: string, id: string, id0: string) => {
    if (!await marcher(lieuDe(lieu), 1.2, () => M.etape !== id0)) return false
    for (let t = 0; t < 120 && !M.libre; t += .05) await pas()
    if (M.etape !== id0) return true
    if (!await viser(devant(lieu), c => c.info.recit === id, `${id0} : « ${M.courant()[1].fin.agir?.nom ?? M.courant()[1].fin.repeter?.nom} »`)) return false
    await appuyer(); return true
  }
  const pelleter = async (id0: string) => {
    const r = M.courant()[1].fin.rythme, lieu = r.lieux[M.visee(r)], l = lieuDe(lieu), n0 = M.m.n
    // la pelle tenue à une autre façade : on y va, comme le demande l'objectif
    if (jeu.services.interactions.occupe === 'pelle' && Math.hypot(J.pos.x - l.x, J.pos.z - l.z) > 2) { if (!await marcher(l, 1)) return false }
    if (jeu.services.interactions.occupe !== 'pelle') {
      if (!await viser({ x: l.x - .2, y: l.y, z: l.z }, c => c.action === 'pelleter', `${id0} : la pelle à ${lieu}`)) return false
      await appuyer()
    }
    // tenir pour charger dès que la porte approche, lâcher quand elle est ouverte
    let tenu = 0, ouvert = 0
    for (let t = 0; t < 30 && M.etape === id0 && M.m.n === n0; t += .05) {
      const m = /porte dans ([\d,]+) s/.exec(b.invite), ouverte = /OUVERTE/.test(b.invite)
      ouvert = ouverte ? ouvert + .05 : 0
      if (b.tenus.has('KeyE')) { tenu += .05; if (ouvert > .5 && tenu > .9) b.tenus.delete('KeyE') } else if (!ouverte && m && +m[1].replace(',', '.') <= 1) { b.tenus.add('KeyE'); b.appuis.add('KeyE'); tenu = 0 }
      await pas()
      if (!jeu.services.interactions.occupe) break
    }
    b.tenus.delete('KeyE')
    return true
  }
  const porter = async (id0: string) => {
    const depot = lieuDe('tas'), I = jeu.services.interactions
    if (M.phase !== 'jeu' || M.m.n >= M.courant()[1].fin.porter.n) { await attendre(1); return true }
    if (I.occupe !== 'porter') {
      const L = jeu.monde.poses.filter((p: any) => p.p.p === 'caisse_fer').map((p: any) => ({ x: p.ex.m[3], y: p.ex.m[7], z: p.ex.m[11] })).filter((p: P) => Math.hypot(p.x - depot.x, p.z - depot.z) > 2.4 && Math.hypot(p.x - 27, p.z - 52.4) < 5)
      L.sort((a: P, c: P) => Math.hypot(a.x - J.pos.x, a.z - J.pos.z) - Math.hypot(c.x - J.pos.x, c.z - J.pos.z))
      if (!L.length) { noter(`${id0} : plus de caisse à porter (${M.m.n} livrées)`); return false }
      for (let t = 0; t < 120 && !M.libre; t += .05) await pas()
      if (!await viser(L[0], c => c.action === 'porter', `${id0} : la caisse`)) return false
      await appuyer(); await attendre(.3)
      if (I.occupe !== 'porter') { noter(`${id0} : la caisse ne se soulève pas`); return false }
    }
    if (!await marcher(depot, .9)) return false
    J.lacet = Math.atan2(depot.x - J.pos.x, depot.z - J.pos.z); await appuyer(); await attendre(.5); return true
  }

  // ----- la partie -----
  if (o.de) { jeu.services.recit.allerA(o.de) }
  let derniere = '', bloque = 0, fini = false
  for (let tour = 0; tour < 4000; tour++) {
    if (b.t > 3 * 3600) break
    if (!M.demarre) { await pas(); continue }
    const [, e] = M.courant(), id = e.id, f = e.fin
    if (id !== derniere) {
      derniere = id; bloque = 0
      const c = jeu.services.corps
      courante = { id, duree: 0, metres: 0, bar: c.pression, caisse: c.batterie, ressort: c.ressort, eau: c.eau, avis: [], soucis: [] }; etapes.push(courante)
      o.suivre?.(`${id} t=${Math.round(b.t)} s, ${f1(c.pression)} bar, caisse ${Math.round(c.batterie * 100)}, ressort ${Math.round(c.ressort * 30)} h, eau ${Math.round(c.eau * 100)}, dette ${f1(c.dette)}`)
      if (id === (o.a ?? '10.fin')) { if (id === '10.fin') { for (let t = 0; t < 20; t += .05) await pas(); fini = true } else fini = true; break }
      if (o.flane) await attendre(o.flane)
    }
    // un corps arrêté attend qu'on le relève
    if (jeu.services.corps.arret) { await attendre(2); continue }
    if (o.prudent && M.libre && (jeu.services.corps.pression < 8 || jeu.services.corps.batterie < .1) && !e.froid) { await auPoste(); continue }
    let ok = true
    if (occupe() && !jeu.services.interactions.occupe) { await attendre(1); continue }
    if (f.atteindre) ok = await marcher(lieuDe(f.atteindre), Math.max(.4, (f.rayon ?? sc.lieux[f.atteindre].rayon ?? 2.2) - .6), () => M.etape !== id)
    else if (f.agir?.geste) {
      const g = f.agir.geste
      ok = await marcher(lieuDe(f.agir.lieu), 1.2, () => M.etape !== id)
      for (let t = 0; t < 120 && !M.libre; t += .05) await pas()
      if (ok && M.etape === id && !jeu.services.interactions.occupe) { ok = await viser(borne(f.agir.lieu, g), c => c.action === g, `${id} : ${g}`); if (ok) await appuyer() }
      for (let t = 0; t < 60 && jeu.services.interactions.occupe; t += .05) await pas()
    }
    else if (f.agir) ok = await agirRecit(f.agir.lieu, 'fin', id)
    else if (f.repeter) { ok = await agirRecit(f.repeter.lieu, 'rep', id); await attendre(f.repeter.delai ?? .5) }
    else if (f.rythme) ok = await pelleter(id)
    else if (f.porter) ok = await porter(id)
    else if (f.immobile) { ok = await marcher(lieuDe(f.immobile.lieu), Math.max(.5, (f.immobile.rayon ?? 2.4) - .9), () => M.etape !== id); await attendre(1) }
    await attendre(.3)
    if (M.etape === id) {
      bloque += ok ? .02 : 1
      if (bloque > 3 && M.phase === 'jeu' && M.libre || courante!.duree > 700) { noter(`bloqué à ${id} : ${JSON.stringify(M.objectif?.texte)}`); break }
    }
  }
  async function auPoste() {
    const c = jeu.services.corps, P = jeu.monde.poses.filter((p: any) => /^poste_(commun|mathurine)$/.test(p.p.p) && Math.abs(p.p.y - J.pos.y) < 3).sort((a: any, z: any) => Math.hypot(a.p.x - J.pos.x, a.p.z - J.pos.z) - Math.hypot(z.p.x - J.pos.x, z.p.z - J.pos.z))
    for (const p of P.slice(0, 2)) {
      const a = (p.p.l ?? 0) * Math.PI / 180, ici = { x: p.p.x + Math.sin(a) * 1.1, y: p.p.y, z: p.p.z + Math.cos(a) * 1.1 }
      if (!await viser(ici, x => x.action === 'recharge', `recharge au poste (${f1(p.p.x)} ; ${f1(p.p.z)})`)) continue
      const avant = c.vapeur + c.batterie; await appuyer(); for (let t = 0; t < 60 && jeu.services.interactions.occupe; t += .05) await pas()
      if (c.vapeur + c.batterie > avant + .05) return
    }
    noter(`${M.etape} : pas de poste qui serve`); await attendre(10)
  }

  const bilan: Bilan = { fini, etapes, soucis, chutes, secondes: Math.round(b.t), dette: jeu.services.corps.dette, journal: b.journal }
  await b.fermer()
  return bilan
}

export function tableau(B: Bilan) {
  const L = ['étape          s     m   bar caisse ressort eau']
  for (const e of B.etapes) L.push(`${e.id.padEnd(13)} ${String(Math.round(e.duree)).padStart(4)} ${String(Math.round(e.metres)).padStart(4)}  ${e.bar.toFixed(1).padStart(4)}  ${String(Math.round(e.caisse * 100)).padStart(4)}   ${(e.ressort * 30).toFixed(0).padStart(4)}  ${String(Math.round(e.eau * 100)).padStart(3)}`)
  return L.join('\n')
}

if (import.meta.filename === process.argv[1]) {
  const arg = (n: string) => process.argv.find(a => a.startsWith(`--${n}`))?.split('=')[1]
  const v = +(arg('branche') ?? 0), t = Date.now()
  const reponses: Record<string, number> = {}; if (arg('branche')) for (const k of Object.keys((await import('../../donnees/dialogues.json', { with: { type: 'json' } })).default.choix)) reponses[k] = v
  const B = await piloter({ reponses, course: process.argv.includes('--course'), prudent: process.argv.includes('--prudent'), de: arg('de'), a: arg('a'), flane: +(arg('flane') ?? 0), suivre: s => console.log(s) })
  console.log(tableau(B))
  console.log(`\nfini : ${B.fini} ; ${Math.round(B.secondes / 60)} minutes de jeu en ${Math.round((Date.now() - t) / 1000)} s ; dette ${B.dette.toFixed(1)}`)
  console.log('chutes :', B.chutes); console.log('soucis :', B.soucis)
  if (process.argv.includes('--detail')) for (const l of B.journal) if (l.genre !== 'son') console.log(Math.round(l.t), l.genre, l.texte)
}
