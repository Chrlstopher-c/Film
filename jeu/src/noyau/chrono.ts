// Temps passé par la carte graphique sur une image, si elle accepte de le dire (EXT_disjoint_timer_query_webgl2).
export class Chrono {
  private ext: any; private attente: WebGLQuery[] = []; private en: WebGLQuery | null = null; private releves: number[] = []
  /** dernière médiane connue, en millisecondes */
  dernier: number | null = null
  constructor(private gl: WebGL2RenderingContext) { this.ext = gl.getExtension('EXT_disjoint_timer_query_webgl2') }
  debut() { if (!this.ext || this.en || this.attente.length > 5) return; this.en = this.gl.createQuery(); if (this.en) this.gl.beginQuery(this.ext.TIME_ELAPSED_EXT, this.en) }
  fin() {
    if (!this.ext) return
    const g = this.gl
    if (this.en) { g.endQuery(this.ext.TIME_ELAPSED_EXT); this.attente.push(this.en); this.en = null }
    while (this.attente.length && g.getQueryParameter(this.attente[0], g.QUERY_RESULT_AVAILABLE)) {
      const q = this.attente.shift()!, ms = g.getQueryParameter(q, g.QUERY_RESULT) / 1e6
      // une mesure coupée par le pilote (GPU_DISJOINT) ou aberrante est jetée
      if (!g.getParameter(this.ext.GPU_DISJOINT_EXT) && ms > 0 && ms < 500) this.releves.push(ms)
      g.deleteQuery(q)
    }
  }
  /** médiane depuis le dernier appel, null s'il n'y a pas assez de mesures */
  relever(): number | null { const r = this.releves.sort((a, b) => a - b); this.releves = []; return (this.dernier = r.length >= 5 ? r[r.length >> 1] : null) }
}
