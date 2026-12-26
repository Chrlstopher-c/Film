// Collisions du quartier : une soupe de triangles fixes dans un arbre, des capsules qui glissent dessus, des rayons pour la caméra et les pieds.
import * as THREE from 'three'
import { MeshBVH } from 'three-mesh-bvh'
export interface Impact { distance: number; point: THREE.Vector3; normale: THREE.Vector3 }
export class Collisions {
  bvh: MeshBVH; triangles: number; private boite = new THREE.Box3(); private seg = new THREE.Line3(); private ray = new THREE.Ray(); private a = new THREE.Vector3(); private b = new THREE.Vector3(); private c = new THREE.Vector3()
  constructor(soupe: Float32Array) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(soupe, 3)); this.triangles = soupe.length / 9; this.bvh = new MeshBVH(g, { targetLeafSize: 8 } as any) }
  /** écarte une capsule debout (pieds en p) de tout ce qui l'entoure. Rend la correction cumulée ; appui : pente la plus plate rencontrée */
  pousser(p: THREE.Vector3, rayon: number, hauteur: number, appui?: { n: THREE.Vector3 }): THREE.Vector3 {
    const s = this.seg, B = this.boite, d0 = p.clone(); s.start.set(p.x, p.y + rayon, p.z); s.end.set(p.x, p.y + hauteur - rayon, p.z); B.makeEmpty(); B.expandByPoint(s.start); B.expandByPoint(s.end); B.min.addScalar(-rayon); B.max.addScalar(rayon)
    this.bvh.shapecast({ intersectsBounds: b => b.intersectsBox(B), intersectsTriangle: (t: any) => { const d = t.closestPointToSegment(s, this.a, this.b); if (d < rayon) { const k = rayon - d; if (d > 1e-5) this.c.subVectors(this.b, this.a).divideScalar(d); else t.getNormal(this.c); if (appui && this.c.y > appui.n.y) appui.n.copy(this.c); s.start.addScaledVector(this.c, k); s.end.addScaledVector(this.c, k) } return false } })
    p.set(s.start.x, s.start.y - rayon, s.start.z); return d0.subVectors(p, d0)
  }
  rayon(o: THREE.Vector3, d: THREE.Vector3, max: number): Impact | null { this.ray.origin.copy(o); this.ray.direction.copy(d); const h = this.bvh.raycastFirst(this.ray, THREE.DoubleSide, 0, max) as any; return h && h.distance <= max ? { distance: h.distance, point: h.point, normale: h.face.normal } : null }
  /** hauteur du sol sous un point, ou null */
  sol(x: number, y: number, z: number, max = 4): number | null { const h = this.rayon(this.a.set(x, y, z).clone(), BAS, max); return h ? h.point.y : null }
}
const BAS = new THREE.Vector3(0, -1, 0)
