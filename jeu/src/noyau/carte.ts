// La carte graphique réellement utilisée par le navigateur ou l'application : son nom et sa famille.
export type Genre = 'dediee' | 'integree' | 'logicielle' | 'inconnue'
export interface Carte { nom: string; genre: Genre }

/** famille d'après le nom rendu par le pilote (WEBGL_debug_renderer_info) */
export function classer(s: string): Genre {
  if (/swiftshader|llvmpipe|softpipe|software|basic render/i.test(s)) return 'logicielle'
  // les puces intégrées d'abord : « Radeon RX Vega 11 Graphics » n'est pas une carte
  if (/vega \d+ graphics|radeon(\(tm\))? graphics|radeon \d{3}m\b/i.test(s)) return 'integree'
  // « Arc A770 » est une carte, « Arc Graphics » tout court est une puce
  if (/apple m\d|rtx|gtx|quadro|titan|radeon (rx|pro)|\barc\b.*\b[ab]\d{3}/i.test(s)) return 'dediee'
  if (/intel.*(hd|uhd|iris|graphics)|mali|adreno|powervr/i.test(s)) return 'integree'
  return 'inconnue'
}

/** « ANGLE (NVIDIA, NVIDIA GeForce RTX 3060 Direct3D11 vs_5_0 ps_5_0, D3D11) » donne « NVIDIA GeForce RTX 3060 » */
export function nettoyer(s: string): string {
  const m = /^ANGLE \([^,]*, (.*), [^,]*\)$/.exec(s)
  return (m ? m[1] : s).replace(/ANGLE Metal Renderer: /, '').replace(/ Direct3D.*$| OpenGL Engine$/, '').replace(/ \(0x[0-9a-f]+\)/i, '').trim()
}

/** interroge un contexte jetable, avec la même préférence de puissance que le jeu */
export function lireCarte(): Carte {
  try {
    const g = document.createElement('canvas').getContext('webgl2', { powerPreference: 'high-performance' })
    if (!g) return { nom: 'aucune', genre: 'logicielle' }
    const x = g.getExtension('WEBGL_debug_renderer_info'), brut = String(g.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : g.RENDERER) ?? '')
    g.getExtension('WEBGL_lose_context')?.loseContext()
    return { nom: nettoyer(brut) || 'inconnue', genre: classer(brut) }
  } catch { return { nom: 'inconnue', genre: 'inconnue' } }
}
