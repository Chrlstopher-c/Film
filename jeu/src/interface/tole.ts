// Matieres de l'interface dessinees au Canvas : laiton, fer-blanc emaille, cuivre, vis, rivets, jetons.
export type Ctx = CanvasRenderingContext2D

const FICHIERS: [string, string, FontFaceDescriptors?][] = [
  ['IhGothique', 'league-gothic-400-normal'], ['IhSerif', 'old-standard-tt-400-normal'], ['IhSerif', 'old-standard-tt-700-normal', { weight: '700' }], ['IhSerif', 'old-standard-tt-400-italic', { style: 'italic' }],
  ['IhCondense', 'barlow-condensed-500-normal'], ['IhCondenseGras', 'barlow-condensed-700-normal'], ['IhPochoir', 'stardos-stencil-700-normal']]
export function chargerPolices(base: string): Promise<unknown> {
  return Promise.all(FICHIERS.map(async ([famille, fichier, d]) => { try { const f = new FontFace(famille, `url("${base}polices/${fichier}.woff2")`, d); document.fonts.add(f); await f.load() } catch { /* police de secours */ } }))
}

export function alea(graine: number): () => number { let s = graine >>> 0 || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296 } }

export function toile(l: number, h: number): [HTMLCanvasElement, Ctx] { const c = document.createElement('canvas'); c.width = l; c.height = h; return [c, c.getContext('2d')!] }

export type Metal = 'laiton' | 'email' | 'cuivre' | 'fer'
const FONDS: Record<Metal, [string, string]> = { laiton: ['#b8924a', '#8c6a2e'], email: ['#d9cfb2', '#c4b794'], cuivre: ['#a9663f', '#7f4628'], fer: ['#3a332c', '#241f1a'] }
const cache = new Map<Metal, string>()
/** une texture carree qui se repete, rendue en adresse data: */
export function texture(m: Metal): string {
  let u = cache.get(m); if (u) return u
  const T = 256, [c, x] = toile(T, T), r = alea(m.length * 7919 + m.charCodeAt(0)), [a, b] = FONDS[m]
  x.fillStyle = a; x.fillRect(0, 0, T, T)
  // taches : suie, huile, vert-de-gris ; dessinees aussi de l'autre cote du bord pour que la tuile se raccorde
  for (let i = 0; i < 46; i++) {
    const px = r() * T, py = r() * T, R = 8 + r() * 46, vert = m === 'cuivre' && r() < .22 || m === 'laiton' && r() < .06, ton = vert ? '86,128,108' : r() < .55 ? '40,26,12' : m === 'fer' ? '130,110,90' : '255,238,190', op = .04 + r() * (m === 'email' ? .07 : .14)
    for (const dx of [-T, 0, T]) for (const dy of [-T, 0, T]) { const g = x.createRadialGradient(px + dx, py + dy, 0, px + dx, py + dy, R); g.addColorStop(0, `rgba(${ton},${op})`); g.addColorStop(1, `rgba(${ton},0)`); x.fillStyle = g; x.fillRect(px + dx - R, py + dy - R, 2 * R, 2 * R) }
  }
  x.strokeStyle = b; for (let i = 0; i < (m === 'email' ? 60 : 420); i++) { const py = r() * T, px = r() * T, l = 6 + r() * 60; x.globalAlpha = .08 + r() * .25; x.lineWidth = .5 + r() * .5; x.beginPath(); x.moveTo(px, py); x.lineTo(px + l, py + (r() - .5) * 2); x.stroke() }
  for (let i = 0; i < 260; i++) { x.globalAlpha = .1 + r() * .35; x.fillStyle = r() < .7 ? '#1c130a' : '#fff0c8'; x.fillRect(r() * T, r() * T, 1, 1) }
  x.globalAlpha = 1; u = c.toDataURL('image/png'); cache.set(m, u); return u
}

/** vis a tete fendue (K-M05) */
export function vis(x: Ctx, cx: number, cy: number, r: number, angle: number) {
  x.save(); x.translate(cx, cy)
  x.fillStyle = 'rgba(20,12,4,.55)'; x.beginPath(); x.arc(0, r * .18, r * 1.14, 0, 7); x.fill()
  const g = x.createRadialGradient(-r * .4, -r * .45, r * .1, 0, 0, r); g.addColorStop(0, '#f6e2a8'); g.addColorStop(.55, '#a98440'); g.addColorStop(1, '#53391a')
  x.fillStyle = g; x.beginPath(); x.arc(0, 0, r, 0, 7); x.fill()
  x.rotate(angle); x.fillStyle = '#2a1b0a'; x.fillRect(-r * .92, -r * .17, r * 1.84, r * .34); x.fillStyle = 'rgba(255,230,170,.5)'; x.fillRect(-r * .85, r * .17, r * 1.7, r * .12); x.restore()
}
export function rivet(x: Ctx, cx: number, cy: number, r: number) {
  x.fillStyle = 'rgba(20,12,4,.5)'; x.beginPath(); x.arc(cx, cy + r * .35, r, 0, 7); x.fill()
  x.fillStyle = '#8a6a30'; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill()
  x.fillStyle = '#f0d999'; x.beginPath(); x.arc(cx - r * .3, cy - r * .35, r * .4, 0, 7); x.fill()
}

export type Forme = 'rond' | 'carre' | 'fente' | 'frappe' | 'danger' | 'objectif' | 'info'
/** le motif de la dette decide du poincon : injection ronde, caisse carree, interets et le reste fendus */
export function formeDe(motif: string): Forme {
  if (/batterie|caisse|courant|é?change/i.test(motif)) return 'carre'
  if (/vapeur|inject|recharg|secours|buvette|taverne|\beau\b/i.test(motif)) return 'rond'
  return 'fente'
}
/** jeton poinconne : un trou dit ce que l'on paie, une frappe ce que l'on a gagne */
export function jeton(f: Forme): string {
  const [c1, c2] = f === 'danger' ? ['#d0583a', '#5e160c'] : f === 'info' || f === 'objectif' ? ['#8f877a', '#2d2823'] : ['#f1d58f', '#73531f']
  const trou = f === 'rond' ? '<circle cx="24" cy="24" r="8"/>' : f === 'carre' ? '<path d="M16 16h16v16h-16z"/>' : f === 'fente' ? '<path d="M20 10h8v28h-8z"/>' : ''
  const marque = f === 'frappe' ? '<path d="M14 15h20v18h-20z" fill="none" stroke="#3a2708" stroke-width="2"/><path d="M19 20v9M29 20v9M19 24.5h10" stroke="#3a2708" stroke-width="3.2" fill="none"/>' : f === 'danger' ? '<path d="M21 9h6l-1.5 20h-3z" fill="#f6e2c0"/><circle cx="24" cy="36" r="3.4" fill="#f6e2c0"/>' : f === 'objectif' ? '<circle cx="24" cy="13" r="4" fill="#0e0b09"/><path d="M14 24h20M14 31h20M14 38h12" stroke="#e8dcc0" stroke-width="2.6"/>' : f === 'info' ? '<circle cx="24" cy="24" r="6" fill="#c9bfae"/>' : ''
  const fond = f === 'objectif' ? '<path d="M13 3h22l8 9v33h-38v-33z"' : '<circle cx="24" cy="24" r="22"'
  return `<svg class="ih-jeton" viewBox="0 0 48 48" aria-hidden="true" data-forme="${f}"><defs><radialGradient id="ihj-${f}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></radialGradient></defs>${fond} fill="url(#ihj-${f})" stroke="#1d1306" stroke-width="2"/>${f === 'objectif' ? '' : '<circle cx="24" cy="24" r="17.5" fill="none" stroke="#000" stroke-opacity=".3" stroke-width="1.5"/>'}${trou ? `<g fill="#0e0905" stroke="#f7e3ad" stroke-opacity=".75" stroke-width="1.4">${trou}</g>` : ''}${marque}</svg>`
}
