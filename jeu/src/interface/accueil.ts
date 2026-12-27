// Ecran de titre, sans aucune dependance : l'entree du jeu peut l'appeler avant meme le premier chargement.
export interface Accueil {
  /** 0 a 1 : la pression monte avec le chargement */
  progres(x: number, quoi?: string): void
  /** montre « Entrer » et se resout au clic */
  entrer(): Promise<void>
  /** vrai tant que l'ecran est a l'image */
  readonly ouvert: boolean
  /** appele dans le geste meme (clic, touche) : le son peut demarrer */
  auClic(f: () => void): void
}

const STYLE = `
#hf-accueil{position:fixed;inset:0;z-index:60;display:flex;flex-direction:column;align-items:center;justify-content:center;--g:clamp(6px,2.2vmin,28px);gap:var(--g);padding:max(12px,env(safe-area-inset-top)) 12px max(12px,env(safe-area-inset-bottom));box-sizing:border-box;overflow:auto;color:#e5d3a6;text-align:center;background:radial-gradient(ellipse at 50% 62%,#2a1c12 0%,#140f0c 45%,#080605 100%);transition:opacity .9s ease,visibility .9s;font:400 clamp(14px,2.1vmin,44px)/1.35 IhSerif,Georgia,serif}
#hf-accueil.parti{opacity:0;visibility:hidden;pointer-events:none}
#hf-accueil h1{margin:0;font:400 clamp(58px,min(19vw,19vh),420px)/.92 IhGothique,'Oswald',Impact,sans-serif;letter-spacing:.055em;color:#c9a259;text-shadow:0 -1px 0 #f4dfa8,0 2px 0 #5d431b,0 4px 0 #2a1d0b,0 10px 24px #000}
#hf-accueil .conduite{flex:none;position:relative;align-self:stretch;height:clamp(12px,2.6vmin,56px);margin:0 -12px;background:linear-gradient(#2c1d0a,#8a6a2e 14%,#f0d595 34%,#b08c42 55%,#5a4019 82%,#1d1306);box-shadow:0 .5em 1em #000b}
#hf-accueil .conduite::before{content:'';position:absolute;inset:-22% 0;background:repeating-linear-gradient(90deg,#0000 0 calc(14vmax - 1.1em),#1d1306 0 calc(14vmax - 1em),#d9b568 0 calc(14vmax - .8em),#6b5024 0 calc(14vmax - .55em),#1d1306 0 calc(14vmax - .5em),#b59250 0 calc(14vmax - .15em),#1d1306 0 14vmax);-webkit-mask:linear-gradient(#000,#000)}
#hf-accueil .compte{margin:0;font:500 1.15em IhCondense,'Arial Narrow',sans-serif;letter-spacing:.22em;text-transform:uppercase;color:#b9a67c}
#hf-accueil svg{position:relative;margin-top:calc(-1 * var(--g));width:clamp(92px,30vmin,640px);height:auto;flex:none;filter:drop-shadow(0 8px 14px #000a)}
#hf-accueil .aiguille{transform-origin:100px 100px;transition:transform .7s cubic-bezier(.3,1.5,.5,1)}
#hf-accueil .quoi{min-height:1.4em;margin:0;color:#a8936a;font-style:italic}
#hf-accueil .socle{min-height:3.4em;display:flex;align-items:center;justify-content:center}
#hf-accueil button{visibility:hidden;cursor:pointer;border:0;padding:.35em 2.2em .45em;font:400 1.9em IhGothique,Impact,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#24180a;background:linear-gradient(#f0d595,#c29a4e 45%,#8a6a2e);text-shadow:0 1px 0 #f6e2ac;clip-path:polygon(.45em 0,calc(100% - .45em) 0,100% .45em,100% calc(100% - .45em),calc(100% - .45em) 100%,.45em 100%,0 calc(100% - .45em),0 .45em)}
#hf-accueil button.pret{visibility:visible}
#hf-accueil button:hover,#hf-accueil button:focus-visible{filter:brightness(1.14);outline:0;text-decoration:underline;text-underline-offset:.18em}
#hf-accueil .aide{margin:0;max-width:36em;font:500 .95em IhCondense,'Arial Narrow',sans-serif;letter-spacing:.08em;color:#8f7d5a}
@media (prefers-reduced-motion:reduce){#hf-accueil,#hf-accueil .aiguille{transition:none}}
`

function cadran(): string {
  const P = (bar: number, r: number) => { const a = (135 + bar / 20 * 270) * Math.PI / 180; return `${(100 + Math.cos(a) * r).toFixed(1)},${(100 + Math.sin(a) * r).toFixed(1)}` }
  let t = ''
  for (let b = 0; b <= 20; b++) t += `<path d="M${P(b, b % 4 ? 71 : 67)}L${P(b, 77)}" stroke="${b >= 16 ? '#9c2a1a' : '#2b2014'}" stroke-width="${b % 4 ? 1.2 : 3}"/>`
  for (let b = 0; b <= 20; b += 4) { const [x, y] = P(b, 55).split(','); t += `<text x="${x}" y="${+y + 5}" text-anchor="middle" font-size="15" fill="${b >= 16 ? '#9c2a1a' : '#2b2014'}">${b}</text>` }
  return `<svg viewBox="0 -34 200 234" aria-hidden="true" font-family="IhCondenseGras,Arial Narrow,sans-serif">
<defs><linearGradient id="hfT"><stop offset="0" stop-color="#3a2a12"/><stop offset=".35" stop-color="#f0d595"/><stop offset=".65" stop-color="#a98440"/><stop offset="1" stop-color="#2c1d0a"/></linearGradient><radialGradient id="hfL" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#f3d998"/><stop offset=".6" stop-color="#a98440"/><stop offset="1" stop-color="#4d3715"/></radialGradient><radialGradient id="hfE" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#efe6cc"/><stop offset="1" stop-color="#b9ab87"/></radialGradient></defs>
<path d="M88 -34h24v40h-24z" fill="url(#hfT)"/><path d="M78 -34h44v8h-44zM80 -12h40v10h-40z" fill="url(#hfT)" stroke="#1d1306" stroke-width="1.5"/>
<circle cx="100" cy="100" r="98" fill="url(#hfL)"/><circle cx="100" cy="100" r="86" fill="#3a2a12"/><circle cx="100" cy="100" r="83" fill="url(#hfE)"/>
<path d="M${P(16, 80)}A80 80 0 0 1 ${P(20, 80)}" fill="none" stroke="#9c2a1a" stroke-width="5"/>${t}
<text x="100" y="134" text-anchor="middle" font-size="13" fill="#2b2014" letter-spacing="2">VAPEUR</text><text x="100" y="149" text-anchor="middle" font-size="11" fill="#2b2014">bar</text>
<g class="aiguille" style="transform:rotate(0deg)"><path d="M${P(0, 70)}L${P(5, 7)}L${P(10, 20)}L${P(15, 7)}Z" fill="#1c2b45"/></g><circle cx="100" cy="100" r="8" fill="url(#hfL)"/>
<path d="M32 66A78 78 0 0 1 118 24" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/></svg>`
}

const G = globalThis as unknown as { __hfAccueil?: Accueil }

export function accueil(base = './'): Accueil {
  if (G.__hfAccueil) return G.__hfAccueil
  for (const [famille, fichier] of [['IhGothique', 'league-gothic-400-normal'], ['IhSerif', 'old-standard-tt-400-normal'], ['IhCondense', 'barlow-condensed-500-normal'], ['IhCondenseGras', 'barlow-condensed-700-normal']]) {
    try { const f = new FontFace(famille, `url("${base}polices/${fichier}.woff2")`); document.fonts.add(f); f.load().catch(() => { }) } catch { /* police de secours */ }
  }
  const style = document.createElement('style'); style.textContent = STYLE; document.head.appendChild(style)
  document.getElementById('etat')?.remove()
  // la dette annoncee est celle de la partie gardee ; sinon celle du 0417 au depart (vie/dette.ts, 81 ans)
  let du = 12520
  try { const d = JSON.parse(localStorage.getItem('hautfourneau.sauvegarde') ?? '{}')?.corps?.doit / 1000; if (d >= 0) du = d } catch { /* pas de partie gardee */ }
  const doigt = matchMedia('(pointer: coarse)').matches, el = document.createElement('div')
  el.id = 'hf-accueil'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Hautfourneau')
  el.innerHTML = `<h1>HAUTFOURNEAU</h1><p class="compte">Matricule 0417. Dû : ${du.toLocaleString('fr-FR', { maximumFractionDigits: 1 })} th.</p><div class="conduite"></div>${cadran()}<p class="quoi" aria-live="polite">La pression monte.</p><div class="socle"><button type="button">Entrer</button></div><p class="aide">${doigt ? 'Pouce gauche : marcher. Pouce droit : regarder.' : 'ZQSD ou WASD : marcher. Maj : courir. E : agir. V : vue. Tab ou L : livret. P : arrêt.'}</p>`
  document.body.appendChild(el)
  const aiguille = el.querySelector('.aiguille') as SVGGElement, quoiEl = el.querySelector('.quoi') as HTMLElement, bouton = el.querySelector('button') as HTMLButtonElement
  let ouvert = true, haut = 0, promesse: Promise<void> | null = null, fini: (() => void) | null = null
  const crochets: (() => void)[] = []
  const passer = () => {
    if (!ouvert || !bouton.classList.contains('pret')) return
    ouvert = false
    for (const f of crochets) try { f() } catch (e) { console.error('accueil', e) }
    el.classList.add('parti'); removeEventListener('keydown', touche, true); setTimeout(() => el.remove(), 1200); fini?.()
  }
  const touche = (e: KeyboardEvent) => { if (!['Enter', 'NumpadEnter', 'Space', 'KeyE'].includes(e.code)) return; e.preventDefault(); e.stopImmediatePropagation(); if (!e.repeat) passer() }
  bouton.addEventListener('click', passer); addEventListener('keydown', touche, true)
  const manette = () => { if (!ouvert) return; if (navigator.getGamepads?.()[0]?.buttons[0]?.pressed) passer(); requestAnimationFrame(manette) }
  const LIEUX: Record<string, string> = { collisions: 'Les planchers.', 'lumière': 'Les lampes.' }
  return (G.__hfAccueil = {
    get ouvert() { return ouvert },
    progres(x, quoi) {
      if (!ouvert) return
      haut = Math.max(haut, Math.min(1, x || 0)); aiguille.style.transform = `rotate(${(haut * 16 / 20 * 270).toFixed(1)}deg)`
      if (quoi !== undefined) quoiEl.textContent = haut >= 1 ? 'Seize bars.' : LIEUX[quoi] ?? `${Math.round(4 + haut * 12)} bars. Les pièces arrivent.`
    },
    entrer() {
      if (!promesse) promesse = new Promise(ok => { fini = ok; if (ouvert) { this.progres(1, ''); bouton.classList.add('pret'); bouton.focus({ preventScroll: true }); manette() } else ok() })
      return promesse
    },
    auClic(f) { if (ouvert) crochets.push(f) },
  })
}
