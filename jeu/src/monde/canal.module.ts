// Canal de la Grise : eau noire tiédie par les rejets, film d'huile, plaques de glace grise et de cendre, reflets des lampes du quai.
import * as THREE from 'three'
import { COMMUN, ECLAIRAGE } from '../rendu/nuanceurs'
import type { Jeu } from '../noyau/jeu'
const NIVEAU = -1.6, X0 = -170, X1 = 170, Z0 = 59.8, Z1 = 75
const V = COMMUN + /* glsl */`
in vec3 position; uniform mat4 projectionMatrix,viewMatrix; uniform vec4 uGigue; out vec3 vP; out float vZ;
void main(){ vP=position; vec4 e=viewMatrix*vec4(vP,1.); vZ=-e.z; gl_Position=projectionMatrix*e; gl_Position.xy+=uGigue.xy*gl_Position.w; }`
const F = COMMUN + ECLAIRAGE + /* glsl */`
in vec3 vP; in float vZ; layout(location=0) out vec4 o0;
float houle(vec2 p){ float t=uTemps; return bruit(vec3(p*1.1+vec2(t*.10,0.),t*.22))*.6+bruit(vec3(p*2.7-vec2(t*.17,t*.05),t*.5))*.16+bruit(vec3(p*7.+vec2(t*.3,t*.2),t*.9))*.025; }
float cellules(vec2 p,out float bord){ vec2 i=floor(p),f=fract(p); float a=9.,b=9.,id=0.; for(int y=-1;y<=1;y++) for(int x=-1;x<=1;x++){ vec2 c=vec2(x,y),h=vec2(hash12(i+c),hash12(i+c+37.)); float d=length(c+h-f); if(d<a){ b=a; a=d; id=hash12(i+c+91.); } else if(d<b) b=d; } bord=b-a; return id; }
void main(){ vec2 p=vP.xz; float g=grain(gl_FragCoord.xy); vec3 W=normalize(uCam-vP);
  float dx=.06,h=houle(p); vec2 pente=(vec2(houle(p+vec2(dx,0.)),houle(p+vec2(0.,dx)))-h)/dx; float loin=1.-smoothstep(6.,45.,vZ)*.85; vec3 N=normalize(vec3(-pente.x*.045*loin,1.,-pente.y*.045*loin));
  // glace : plaques qui dérivent lentement, plus serrées contre les murs, chenal ouvert au milieu
  float rive=max(smoothstep(4.2,.6,p.y-59.8),smoothstep(4.2,.6,75.-p.y)),ouvre=bruit(vec3(p*.11,2.)),bord; vec2 q=p*.62+vec2(uTemps*.006*(1.-rive),0.)+.35*vec2(bruit(vec3(p*.9,1.)),bruit(vec3(p*.9,5.))); float id=cellules(q,bord);
  float glace=smoothstep(.05,.12,bord)*step(id,rive*.95+.30*ouvre-.06),poudre=bruit(vec3(p*2.3,4.))*.6+bruit(vec3(p*11.,4.))*.4;
  // film d'huile : interférence lente, seulement sur l'eau libre
  float film=smoothstep(.50,.78,bruit(vec3(p*.35+vec2(uTemps*.012,0.),uTemps*.02))*.7+bruit(vec3(p*1.4,uTemps*.03))*.3),ep=bruit(vec3(p*.8+h*.4,uTemps*.04))*7.+max(dot(N,W),0.)*3.; vec3 iris=.5+.5*cos(ep+vec3(0.,2.1,4.2));
  Surf s; s.P=vP; s.V=W; s.N=normalize(mix(N,vec3((poudre-.5)*.10,1.,(bruit(vec3(p*5.,7.))-.5)*.10),glace)); s.alb=mix(vec3(.006,.0065,.006),mix(vec3(.17,.18,.18),vec3(.045,.042,.04),smoothstep(.35,.7,poudre)),glace); s.F0=mix(vec3(.02)+iris*.016*film,vec3(.025),glace); s.r=mix(.05+.13*(1.-loin),.42+.35*poudre,glace); s.occ=1.; s.emi=0.;
  o0=vec4(eclairer(s,g,glace<.5),1.); }`
export default {
  nom: 'canal', ordre: 20,
  installer(jeu: Jeu) {
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array([X0, NIVEAU, Z0, X0, NIVEAU, Z1, X1, NIVEAU, Z1, X1, NIVEAU, Z0]), 3)); geo.setIndex([0, 1, 2, 0, 2, 3])
    const mat = new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: V, fragmentShader: F, uniforms: jeu.moteur.u as any, side: THREE.DoubleSide }), eau = new THREE.Mesh(geo, mat); eau.frustumCulled = false; eau.matrixAutoUpdate = false; eau.renderOrder = 5
    jeu.moteur.opaques.add(eau)
    return { nom: 'canal', avancer() { eau.visible = jeu.moteur.camera.position.z > 5 }, fermer() { jeu.moteur.opaques.remove(eau); geo.dispose(); mat.dispose() } }
  },
}
