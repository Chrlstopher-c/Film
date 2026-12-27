// Réglages d'image gardés entre les parties. La qualité, qui recharge le quartier, est rangée à part.
export interface Image { /** échelle de rendu : 1 = 100 % */ echelle: number; /** résolution dynamique */ dynamique: boolean; /** images par seconde au plus, 0 = aucune limite */ limite: number; /** champ de vision vertical, en degrés */ champ: number }
export const CLE_IMAGE = 'hautfourneau.image', LIMITES = [0, 60, 120, 144]
export const CHAMP = 58

export function lireImage(texte: string | null): Image {
  const d: Image = { echelle: 1, dynamique: true, limite: 0, champ: CHAMP }
  try {
    const o = JSON.parse(texte ?? '{}')
    if (typeof o.echelle === 'number') d.echelle = Math.max(.5, Math.min(2, o.echelle))
    if (typeof o.dynamique === 'boolean') d.dynamique = o.dynamique
    if (LIMITES.includes(o.limite)) d.limite = o.limite
    if (typeof o.champ === 'number') d.champ = Math.max(45, Math.min(90, o.champ))
  } catch { /* réglages illisibles */ }
  return d
}
export function chargerImage(): Image { let t: string | null = null; try { t = localStorage.getItem(CLE_IMAGE) } catch { /* stockage refusé */ } return lireImage(t) }
export function garderImage(i: Image) { try { localStorage.setItem(CLE_IMAGE, JSON.stringify(i)) } catch { /* stockage refusé */ } }
