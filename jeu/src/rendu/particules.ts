// Vapeur, fumee, feu, gouttes et cendre du monde. Particules sans etat : le nuanceur de sommets calcule tout a partir du temps, de la graine et de l'emetteur.
// Trois appels de dessin au plus : volutes, traits (etincelles, braises, gouttes), cendre.
import * as THREE from 'three'
import { COMMUN, NB_LAMPES } from './nuanceurs'
import type { Jeu } from '../noyau/jeu'
import type { Jet, Pose } from '../monde/chargeur'
import type { Exemplaire } from './lots'
import type { Particules } from '../noyau/services'

/** nombre d'emetteurs voulus ; la marge sert aux fondus de sortie */
export const VOULUS = 96
const PLACES = 128, RESERVE = 64, LARGEUR = PLACES + RESERVE, PAS_TRAJET = 12, RANGS = 8 + PAS_TRAJET, MAX_VOLUTES = 8192, MAX_TRAITS = 3072, MAX_CENDRE = 4000, FONDU = .8, BOITE = 24

interface Genre {
  code: number; trait: boolean; n: number; vie: (t: number) => number; portee: (t: number) => number; /** rayon de depart, en part de la taille */ r0: number; croissance: (t: number) => number
  montee: number; traine: number; vent: number; turbulence: number; alpha: number; gravite: number; albedo: [number, number, number]; /** vitesse et taille d'une bouffee isolee */ v: number; t: number; poids: number
}
const borne = THREE.MathUtils.clamp
export const GENRES: Record<string, Genre> = {
  vapeur: { code: 0, trait: false, n: 22, vie: t => borne(1.5 + 3.2 * Math.sqrt(t), 1.3, 14), portee: t => borne(45 + 450 * t, 45, 450), r0: .75, croissance: t => .12 + t, montee: .55, traine: .45, vent: .9, turbulence: .11, alpha: .42, gravite: 0, albedo: [.82, .81, .79], v: 1.8, t: .12, poids: 1 },
  fumee: { code: 1, trait: false, n: 30, vie: t => borne(3 + 14 * Math.sqrt(t), 3.5, 30), portee: t => borne(150 + 950 * t, 150, 650), r0: 1, croissance: t => .14 + .42 * Math.pow(t, .7), montee: .7, traine: .9, vent: 1, turbulence: .15, alpha: .42, gravite: 0, albedo: [.19, .175, .165], v: .8, t: .18, poids: 1.1 },
  suie: { code: 2, trait: false, n: 24, vie: t => borne(2.5 + 11 * Math.sqrt(t), 3, 24), portee: t => borne(130 + 950 * t, 130, 600), r0: 1, croissance: t => .14 + .4 * Math.pow(t, .7), montee: .45, traine: .8, vent: 1, turbulence: .15, alpha: .4, gravite: 0, albedo: [.085, .08, .078], v: .8, t: .16, poids: 1 },
  chaleur: { code: 3, trait: false, n: 8, vie: () => 1.6, portee: () => 35, r0: .8, croissance: t => .1 + .5 * t, montee: .9, traine: .5, vent: .3, turbulence: .06, alpha: .055, gravite: 0, albedo: [.6, .52, .44], v: .6, t: .2, poids: .35 },
  etincelles: { code: 4, trait: true, n: 24, vie: () => .9, portee: () => 70, r0: 1, croissance: () => 0, montee: 0, traine: 1, vent: 0, turbulence: 0, alpha: 1, gravite: 7, albedo: [1, .5, .15], v: 3.2, t: .02, poids: .9 },
  braises: { code: 5, trait: true, n: 18, vie: () => 2.6, portee: () => 60, r0: 1, croissance: () => 0, montee: 0, traine: 1, vent: .5, turbulence: .12, alpha: 1, gravite: .55, albedo: [1, .35, .06], v: 1.2, t: .03, poids: .7 },
  goutte: { code: 6, trait: true, n: 5, vie: () => 1.4, portee: () => 28, r0: 1, croissance: () => 0, montee: 0, traine: 1, vent: 0, turbulence: 0, alpha: .75, gravite: 9.81, albedo: [.7, .75, .78], v: .2, t: .012, poids: .25 },
  // flammes courtes du charbon : ajoutees d'office a tout emetteur de braises
  flamme: { code: 7, trait: false, n: 14, vie: () => .6, portee: () => 70, r0: .95, croissance: t => -.55 * t, montee: 1.3, traine: .15, vent: .2, turbulence: .03, alpha: .9, gravite: 0, albedo: [1, .5, .12], v: .35, t: .14, poids: .95 },
  // les deux fumees de la Chaudiere-mere : un long ruban couche par le vent
  panache: { code: 1, trait: false, n: 48, vie: () => 58, portee: () => 900, r0: 1.05, croissance: t => .095 * t, montee: .28, traine: .9, vent: 2.6, turbulence: 1.3, alpha: .42, gravite: 0, albedo: [.16, .14, .125], v: 5, t: 11, poids: 1.1 },
  panache_noir: { code: 2, trait: false, n: 48, vie: () => 58, portee: () => 900, r0: 1.05, croissance: t => .09 * t, montee: .24, traine: .9, vent: 2.6, turbulence: 1.3, alpha: .4, gravite: 0, albedo: [.1, .095, .092], v: 5, t: 11, poids: 1.1 }
}

// ---------------- nuanceurs
const ENTETE = /* glsl */`
uniform highp sampler2D tE; uniform float uTp; uniform vec3 uVent; uniform mat4 projectionMatrix,viewMatrix; uniform vec4 uGigue; uniform vec2 uT;
uniform vec4 uLp[${NB_LAMPES}],uLc[${NB_LAMPES}],uLd[${NB_LAMPES}]; uniform int uNbL;
in vec3 position; in vec4 aI;                                                  // coin ; place, rang, hasard, nombre
vec4 E(int r){ return texelFetch(tE,ivec2(int(aI.x),r),0); }
// ou etait l'emetteur il y a a secondes (e4 : age du dernier releve, pas des releves, mobile)
vec3 origine(vec3 p0,vec4 e4,float a){
  if(e4.z<.5) return p0; if(a<e4.x) return mix(p0,E(8).xyz,a/max(e4.x,1e-4));
  float k=min((a-e4.x)/e4.y,${PAS_TRAJET - 1}.); int i=min(int(k),${PAS_TRAJET - 2}); return mix(E(8+i).xyz,E(9+i).xyz,k-float(i)); }
vec4 hasard4(vec3 p){ vec4 q=fract(vec4(p.xyzx)*vec4(.1031,.1030,.0973,.1099)); q+=dot(q,q.wzxy+33.33); return fract((q.xxyz+q.yzzw)*q.zywx); }
// age : continu, par jets espaces (periode) ou bouffee unique (periode < 0)
float age(float periode,float graine,float t0,float vie,float dur,out float idx){
  float k=aI.y,h=aI.z,n=aI.w;
  if(periode<0.){ idx=floor(fract(t0*.137)*599.); return uTp-t0-h*dur; }
  float cyc,off;
  if(periode>0.){ float M=max(1.,ceil((vie+dur)/periode)); cyc=M*periode; off=(mod(k,M)+graine)*periode+h*dur; }
  else { cyc=vie; off=(k+h*.7)/n*vie+graine*17.; }
  float x=uTp-off,i=floor(x/cyc); idx=mod(i,613.); return x-i*cyc; }
// lampes proches. mobiles : ajoutees ; fixes : deja dans les volumes, gardees a part comme plancher pres d'un foyer (grille trop large)
vec3 lampes(vec3 p,out vec3 fixes){ vec3 s=vec3(0.); fixes=vec3(0.); for(int i=0;i<uNbL;i++){ vec3 l=uLp[i].xyz-p; float d2=dot(l,l),d=sqrt(d2); if(d>uLp[i].w) continue; float f=1.-d/uLp[i].w; f*=f*(3.-2.*f); if(uLd[i].w>-.99) f*=smoothstep(uLd[i].w,mix(uLd[i].w,1.,.35),dot(-l/max(d,1e-4),uLd[i].xyz)); vec3 e=uLc[i].rgb*f/max(d2,.3); if(uLc[i].a<0.) s+=e/PI; else fixes+=e*.016; } fixes=min(fixes,vec3(.6)); return s; }
#define DEHORS { gl_Position=vec4(2.,2.,2.,1.); return; }
`
const VOLUTE_V = COMMUN + ENTETE + /* glsl */`
out vec2 vC; out vec3 vDyn,vRetro,vProche; out vec4 vFog; out float vZ; flat out vec3 vAir; flat out vec4 vS,vL,vK,vPar; flat out vec3 vAlb; flat out float vDoux,vFeu;
void main(){
  vec4 e0=E(0),e1=E(1),e2=E(2),e3=E(3),e4=E(4),e5=E(5),e6=E(6),e7=E(7); float idx,vie=e3.w,a=age(e2.z,e3.y,e3.z,vie,e7.w,idx); if(a<0.||a>=vie) DEHORS
  float u=a/vie,tau=max(e5.z,.05),g=1.-exp(-a/tau),lent=a-tau*g; vec4 r=hasard4(vec3(aI.y*1.37+3.,idx+1.,e3.y*91.+aI.x*.73));
  vec3 d=normalize(e1.xyz+(r.xyz-.5)*(e2.z<0.?1.1:.34)); float v=e1.w*(e2.z<0.?.25+1.3*r.w:.7+.6*r.w);
  vec3 p=origine(e0.xyz,e4,a)+d*v*tau*g+vec3(0.,e5.y,0.)*lent*(.7+.6*r.x)+uVent*e5.w*lent;
  p+=vec3(sin(a*1.7+r.y*40.+a*r.x),.35*sin(a*1.1+r.z*40.),cos(a*1.3+r.x*40.+a*r.y))*e6.y*a/(1.+a*.18);
  if(e2.z<0.) p+=(hasard4(vec3(aI.y+19.,idx,e3.y*13.)).xyz-.5)*e2.x*2.5;
  vFeu=step(6.5,e2.w); p.xz+=(r.wz-.5)*e2.x*2.4*vFeu*(1.-.6*u);                       // une flamme part de toute la grille et se resserre
  float ray=max(e6.x+e5.x*pow(a,.72),.01)*(.65+.7*r.z); p.y=max(p.y,e0.w+ray*.3);
  float zc=-(viewMatrix*vec4(p,1.)).z; if(zc<-ray) DEHORS
  float al=e6.z*e3.x*smoothstep(0.,min(.12,.2*vie),a+.02)*pow(1.-u,1.25)*smoothstep(ray*.15,ray*1.2+.3,zc)*mix(1.,(e6.x+.15)/(ray+.15),.25*(1.-vFeu));                  // en grandissant, la bouffee se dilue
  if(e2.z<0.) al*=1.15; if(al<.004) DEHORS
  vec3 dr=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),ha=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]);
  float an=r.w*6.2831853+a*(r.x-.5)*.5,et=.72+.6*r.y; vec2 coin=vFeu>.5?vec2(position.x,position.y*1.7):mat2(cos(an),sin(an),-sin(an),cos(an))*vec2(position.x*et,position.y/et);   // jamais deux ronds pareils
  vec3 w=p+(dr*coin.x+ha*coin.y)*ray*1.08; vec4 e=viewMatrix*vec4(w,1.); vZ=-e.z; gl_Position=projectionMatrix*e; gl_Position.xy+=uGigue.xy*gl_Position.w;
  vec3 q=p+vec3(0.,.4+ray*.5,0.); vS=volCiel(q);
  // une fumee qui a monte voit le ciel, meme si le volume cuit (grille large) la croit sous un toit : jamais de trou noir au-dessus des toits
  float haut=smoothstep(6.,15.,q.y)*step(e2.w,2.5); vS=mix(vS,vec4(max(vS.r,.36),0.,.56,0.),haut); vL=volLampe(tLampes,q,uMaxLampes); vK=volLampe(tFeux,q,uMaxFeux);
  vec3 to=normalize(p-uCam); vRetro=(e2.w<.5?1.:.3)*(vK.r*uFeu*pow(max(dot(to,vK.gba),0.),3.)+vL.r*uAmbre*pow(max(dot(to,vL.gba),0.),3.))*1.3;
  vDyn=lampes(w,vProche); float T=exp(-epaisseur(uCam,w)); vec3 br=lueurBrume(p,to); vFog=vec4(mix(br*.55,mix(uHorizon,uZenith,.25),smoothstep(60.,260.,distance(uCam,p)))*(1.-T),T); vAir=br*.42;       /* au loin, la fumee se fond dans le ciel, pas dans le noir */
  float c=cos(r.y*6.2831853+(r.x-.5)*a*.7),s=sin(r.y*6.2831853+(r.x-.5)*a*.7); vC=mat2(c,s,-s,c)*position.xy*1.08;
  vPar=vec4(al,u,r.z*7.3+a*.018,r.w*5.1-a*.035); vAlb=e7.rgb*(.85+.3*r.y); vDoux=max(.06,ray*.7); }`
const VOLUTE_F = COMMUN + /* glsl */`
in vec2 vC; in vec3 vDyn,vRetro,vProche; in vec4 vFog; in float vZ; flat in vec3 vAir; flat in vec4 vS,vL,vK,vPar; flat in vec3 vAlb; flat in float vDoux,vFeu;
uniform sampler2D tBruit,tZ,tBrume; uniform vec2 uT,uPF; uniform mat4 viewMatrix; layout(location=0) out vec4 o0;
void main(){
  float rr=dot(vC,vC); if(rr>1.17) discard;                                    // les coins du carre ne coutent rien
  float z=texture(tZ,gl_FragCoord.xy*uT).r; float fond=uPF.x*uPF.y/(uPF.y-z*(uPF.y-uPF.x));
  // la bouffee a une epaisseur : au contact d'un mur, on n'en voit que la part qui est devant
  float ep=vDoux*(1.-.5*rr); float doux=z>=1.?1.:smoothstep(0.,1.,(fond-vZ+ep*.5)/(ep*1.5)); if(doux<=0.) discard;
  vec4 n1=texture(tBruit,vC*.23+vPar.zw); vec2 q=vC+(n1.gb-.5)*1.15; float d=length(q),forme=1.-smoothstep(.12,1.12,d); if(forme<=0.) discard;
  vec4 n2=texture(tBruit,q*.5+vPar.wz*1.7); float det=n2.r*.62+n1.a*.38,seuil=mix(.22,.62,vPar.y),dens=forme*smoothstep(seuil-.3,seuil+.34,det+forme*.24);
  float a=dens*vPar.x*doux*(1.-smoothstep(.72,1.08,sqrt(rr))); if(a<.003) discard;
  if(vFeu>.5){ float u=vPar.y; vec3 f=mix(vec3(1.,.4,.05)*2.4,vec3(.6,.06,.004),smoothstep(.1,.75,u))*(.5+det); o0=vec4(f*a*vFog.a,a*.15); return; }
  vec2 b=q*.8+(n2.gb-.5)*1.1; vec3 nv=normalize(vec3(b,sqrt(max(0.,1.-dot(q,q)*.8))+.25));
  vec3 dr=vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0]),ha=vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1]),ar=vec3(viewMatrix[0][2],viewMatrix[1][2],viewMatrix[2][2]),n=dr*nv.x+ha*nv.y+ar*nv.z;
  float ouvert=smoothstep(.1,.5,vS.r/uMaxCiel);
  vec3 jour=irradiance(vS,n)*uCiel*.72+vS.r*uCiel*.3+uSoleil.w*vec3(1.,.72,.45)*.05*max(dot(n,uSoleil.xyz),0.)*ouvert;
  // les lampes eclairent sans bruler : la vapeur reste une matiere au lieu d'un aplat creme
  vec3 lampe=max((irradiance(vL,n)*uAmbre+irradiance(vK,n)*uFeu)*.72+(vL.r*uAmbre+vK.r*uFeu)*.3,vProche)+vDyn+vRetro*(1.-dens*.55); lampe/=1.+dot(lampe,vec3(.3,.6,.1))*.9;
  // ce qui est mince laisse passer le ciel et l'air eclaire : la suie n'est pas un trou noir
  vec3 c=vAlb*(jour+lampe)*(.8+.4*det)+(1.-vAlb)*(uHorizon*ouvert*.42+vAir*.55+lampe*.22)*(1.-dens*.55); c=mix(c,vec3(dot(c,vec3(.25,.6,.15))),.55);
  // une fumee reste plus sombre que le ciel derriere elle : en plein jour elle ne blanchit pas comme de la vapeur
  float sale=1.-smoothstep(.2,.7,vAlb.g),plaf=dot(uHorizon,vec3(.25,.6,.15))*.12+.22; c*=mix(1.,min(1.,plaf/max(dot(c,vec3(.25,.6,.15)),1e-4)),sale);
  // l'air devant la bouffee n'est jamais plus sombre que celui de la passe de brume (lampes comprises) : sinon elle se decoupe en noir
  vec4 air=texture(tBrume,gl_FragCoord.xy*uT); c=c*vFog.a+max(vFog.rgb,air.rgb*min(1.,(1.-vFog.a)/max(1.-air.a,1e-3)));
  // fumee, suie, et toute volute peu eclairee : brun gris. L'etalonnage de nuit bleuit et sature les noirs, on le devance
  float l=dot(c,vec3(.25,.6,.15)),noir=max(sale,1.-smoothstep(.1,.7,l)); vec3 entour=air.rgb+vFog.rgb; entour=clamp(entour/max(dot(entour,vec3(.25,.6,.15)),1e-5),.5,1.9);       /* la teinte de l'air d'ici : orange sous la Nef, bleue dehors la nuit */
  c=mix(c,l*mix(mix(vec3(1.15,.98,.8),entour*vec3(1.08,1.,.9),.7),vec3(1.05,1.,.93),smoothstep(1.,10.,uHorizon.g)),noir*.85); o0=vec4(c*a,a); }`
const TRAIT_V = COMMUN + ENTETE + /* glsl */`
out vec2 vC; out float vZ; flat out vec4 vCol; flat out float vSorte;
// chute libre avec un rebond amorti sur le sol ; ensuite le grain reste pose
vec3 vol(vec3 p0,vec3 v,float grav,float sol,float a){
  float h=max(p0.y-sol,0.),t1=(v.y+sqrt(max(v.y*v.y+2.*grav*h,0.)))/grav; if(a<t1) return p0+v*a-vec3(0.,.5*grav*a*a,0.);
  float b=a-t1,vy=(grav*t1-v.y)*.32,t2=2.*vy/grav; vec3 p=p0+v*t1; p.xz+=v.xz*.4*min(b,t2+.15); p.y=sol+max(0.,vy*b-.5*grav*b*b); return p; }
void main(){
  vec4 e0=E(0),e1=E(1),e2=E(2),e3=E(3),e4=E(4),e5=E(5),e6=E(6),e7=E(7); float sorte=e2.w,idx,vie=e3.w,sol=e0.w+.006,grav=max(e6.w,.05),a,u,larg,al=e3.x; vec3 A,B,col;
  if(sorte>5.5){                                                               // goutte : rang 0 tombe, les autres eclaboussent
    float per=e2.z>0.?e2.z:(e2.z<0.?0.:1.4); if(per>0.){ float x=uTp-e3.y*per; idx=mod(floor(x/per),613.); a=x-floor(x/per)*per; } else { idx=1.; a=uTp-e3.z; } if(a<0.) DEHORS
    float v0=max(e1.w,0.),h=max(e0.y-sol,.01),ti=(-v0+sqrt(v0*v0+2.*grav*h))/grav; vec4 r=hasard4(vec3(aI.y+2.,idx+1.,e3.y*57.));
    if(aI.y<.5){ if(a>ti) DEHORS A=origine(e0.xyz,e4,a)-vec3(0.,v0*a+.5*grav*a*a,0.); B=A+vec3(0.,clamp((v0+grav*a)*.018,e2.x,.14),0.); larg=e2.x*.55; u=0.; }
    else { float b=a-ti; if(b<0.||b>.24) DEHORS float an=aI.y*1.5708+r.x*1.4; vec3 v=vec3(cos(an)*(.3+.4*r.y),.7+.7*r.z,sin(an)*(.3+.4*r.y)),o=origine(e0.xyz,e4,b); o.y=sol; A=o+v*b-vec3(0.,.5*grav*b*b,0.); float c=max(0.,b-.02); B=o+v*c-vec3(0.,.5*grav*c*c,0.); A.y=max(A.y,sol); B.y=max(B.y,sol); larg=e2.x*.5; u=b/.24; al*=1.-u*u; }
    vec4 m=volCiel(A+vec3(0.,.2,0.)),l=volLampe(tLampes,A,uMaxLampes),k=volLampe(tFeux,A,uMaxFeux); vec3 fixes,dyn=lampes(A,fixes); col=max((m.r*uCiel+l.r*uAmbre+k.r*uFeu)*1.5,fixes)+dyn+.012; vCol=vec4(col*e7.rgb,al*e6.z);
  } else {                                                                     // etincelles et braises
    a=age(e2.z,e3.y,e3.z,vie,e7.w,idx); if(a<0.) DEHORS vec4 r=hasard4(vec3(aI.y*1.31+5.,idx+1.,e3.y*83.+aI.x*.61)),r2=hasard4(vec3(aI.y*.77+11.,idx+7.,e3.y*29.)); float dv=vie*(.35+.65*r2.x); if(a>=dv) DEHORS u=a/dv;
    bool br=sorte>4.5; vec3 d=normalize(e1.xyz+(r.xyz-.5)*(br?1.1:1.5)); vec3 v=d*e1.w*(.35+1.2*r.w*r.w); if(br) v.xz*=.4; vec3 o=origine(e0.xyz,e4,a)+vec3(r2.y-.5,0.,r2.z-.5)*e2.x*(br?5.:1.5);
    float dt=br?.025:.05; A=vol(o,v,grav,sol,a); B=vol(o,v,grav,sol,max(0.,a-dt));
    if(br){ vec3 w=vec3(sin(a*3.1+r.x*40.),.3*sin(a*2.3+r.y*40.),cos(a*2.7+r.z*40.))*e6.y*min(a,1.5); A+=w+uVent*e5.w*a; B+=w+uVent*e5.w*a; }
    larg=e2.x*(br?.09+.14*r2.w:.09); float sc=.7+.3*sin(uTp*(17.+30.*r2.w)+r.x*60.);
    vec3 chaud=br?vec3(1.,.34,.05)*11.:vec3(1.,.58,.2)*24.,froid=br?vec3(.55,.06,.008)*1.6:vec3(1.,.17,.02)*4.;
    vCol=vec4(mix(chaud,froid,smoothstep(.05,.8,u))*sc*(1.-smoothstep(.75,1.,u))*al,0.);
  }
  vec4 pa=viewMatrix*vec4(A,1.),pb=viewMatrix*vec4(B,1.); float zc=-pa.z; if(zc<.1) DEHORS
  float px=2.*zc*uT.y/projectionMatrix[1][1],l=max(larg,px*.7); float couvre=clamp(larg/l,.3,1.); vCol*=mix(1.,couvre,.7);
  vec2 ax=pa.xy-pb.xy; float n=length(ax); ax=n>1e-5?ax/n:vec2(0.,1.); vec2 co=vec2(-ax.y,ax.x);
  vec4 e=mix(pb,pa,position.x*.5+.5); e.xy+=ax*position.x*l+co*position.y*l; vZ=-e.z; gl_Position=projectionMatrix*e; gl_Position.xy+=uGigue.xy*gl_Position.w;
  float T=exp(-epaisseur(uCam,A)); vCol.rgb*=T; vSorte=sorte; vC=position.xy; }`
const TRAIT_F = COMMUN + /* glsl */`
in vec2 vC; in float vZ; flat in vec4 vCol; flat in float vSorte; uniform sampler2D tZ; uniform vec2 uT,uPF; layout(location=0) out vec4 o0;
void main(){ float z=texture(tZ,gl_FragCoord.xy*uT).r; float fond=uPF.x*uPF.y/(uPF.y-z*(uPF.y-uPF.x)); if(z<1.&&vZ>fond+.02) discard;
  float m=max(0.,1.-vC.y*vC.y)*(1.-smoothstep(.35,1.,abs(vC.x))); m*=m*(vSorte>5.5?1.:1.4); if(vSorte>5.5){ float a=m*vCol.a; o0=vec4(vCol.rgb*a*(1.+1.6*smoothstep(.2,.9,vC.x)),a*.6); } else o0=vec4(vCol.rgb*m*(.55+.45*vC.x),0.); }`
const CENDRE_V = COMMUN + /* glsl */`
uniform float uTp,uNeige; uniform vec3 uDerive; uniform mat4 projectionMatrix,viewMatrix; uniform vec4 uGigue; uniform vec2 uT;
uniform vec4 uLp[${NB_LAMPES}],uLc[${NB_LAMPES}],uLd[${NB_LAMPES}]; uniform int uNbL;
in vec3 position; in vec4 aF;
out vec2 vC; out float vZ; flat out vec4 vCol;
#define DEHORS { gl_Position=vec4(2.,2.,2.,1.); return; }
void main(){
  const float C=${BOITE}.; float t=uTp,w=aF.w; vec3 p=aF.xyz*C+uDerive*(.5+w)-vec3(0.,(.2+.32*fract(w*7.31))*t*(1.+.5*uNeige),0.);
  p+=vec3(sin(t*(.35+aF.x*.6)+aF.y*40.),.25*sin(t*(.6+aF.z)+aF.x*23.),cos(t*(.3+aF.z*.55)+aF.x*40.))*.45+vec3(cos(t*(1.3+w)+aF.z*31.),0.,sin(t*(1.1+w)+aF.y*17.))*.09;
  p=uCam+mod(p-uCam+.5*C,C)-.5*C;
  vec3 m=moyennes(p); float toit=smoothstep(.02,.09,m.x/uMaxCiel); if(toit<=0.||p.y<0.) DEHORS
  vec4 e=viewMatrix*vec4(p,1.); float zc=-e.z; if(zc<.25) DEHORS
  float taille=.007+.016*w*w*w+.004*uNeige,px=2.*zc*uT.y/projectionMatrix[1][1],s=max(min(taille,zc*.008),px*1.6);    /* tout pres, un flocon reste un flocon et non un disque */ vec3 bord=abs(p-uCam)/(.5*C);
  float al=mix(.9,.95,uNeige)*toit*clamp(taille/s*1.7,.45,1.)*(1.-smoothstep(.72,1.,max(bord.x,max(bord.y,bord.z))))*smoothstep(.4,2.,zc);
  float an=t*(.7+1.9*aF.y)*(aF.x>.5?1.:-1.)+aF.z*20.,pl=.45+.55*abs(sin(t*(.9+aF.z*1.7)+aF.x*30.)); vec2 q=mat2(cos(an),sin(an),-sin(an),cos(an))*(position.xy*vec2(1.,pl))*s;
  e.xy+=q; vZ=zc; gl_Position=projectionMatrix*e; gl_Position.xy+=uGigue.xy*gl_Position.w; vC=position.xy;
  vec3 lum=m.x*uCiel*1.4+(m.y*uAmbre+m.z*uFeu)*1.8;
  for(int i=0;i<uNbL;i++){ vec3 l=uLp[i].xyz-p; float d2=dot(l,l),d=sqrt(d2); if(d>uLp[i].w) continue; float f=1.-d/uLp[i].w; f*=f*(3.-2.*f); if(uLd[i].w>-.99) f*=smoothstep(uLd[i].w,mix(uLd[i].w,1.,.35),dot(-l/max(d,1e-4),uLd[i].xyz)); lum+=uLc[i].rgb*f/max(d2,.3)*(uLc[i].a<0.?.32:.12); }
  float T=exp(-epaisseur(uCam,p)); vCol=vec4(mix(vec3(.30,.28,.26)*(.4+1.2*fract(w*13.7)),vec3(.8,.82,.86),uNeige)*lum*T+lueurBrume(p,vec3(0.))*.55*(1.-T),al); }`
const CENDRE_F = COMMUN + /* glsl */`
in vec2 vC; in float vZ; flat in vec4 vCol; uniform sampler2D tZ; uniform vec2 uT,uPF; layout(location=0) out vec4 o0;
void main(){ float z=texture(tZ,gl_FragCoord.xy*uT).r; float fond=uPF.x*uPF.y/(uPF.y-z*(uPF.y-uPF.x)); if(z<1.&&vZ>fond) discard; float a=(1.-smoothstep(.35,1.,length(vC)+vC.x*vC.y*.9))*vCol.a; if(a<.01) discard; o0=vec4(vCol.rgb*a,a); }`

// ---------------- bruit tuilable, calcule une fois
function textureBruit(n = 256): THREE.DataTexture {
  const d = new Uint8Array(n * n * 4); let s = 12345; const alea = () => (s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296
  for (let c = 0; c < 4; c++) {
    const champ = new Float32Array(n * n); let amp = 1
    for (const p of c === 3 ? [16, 32, 64] : [5, 10, 20, 40]) { const g = Float32Array.from({ length: p * p }, alea); for (let y = 0; y < n; y++) { const fy = y / n * p, j = fy | 0; let v = fy - j; v = v * v * (3 - 2 * v); for (let x = 0; x < n; x++) { const fx = x / n * p, i = fx | 0; let u = fx - i; u = u * u * (3 - 2 * u); const a = g[j * p + i], b = g[j * p + (i + 1) % p], e = g[((j + 1) % p) * p + i], f = g[((j + 1) % p) * p + (i + 1) % p]; champ[y * n + x] += amp * (a + (b - a) * u + (e - a) * v + (a - b - e + f) * u * v) } } amp *= .55 }
    let lo = 1e9, hi = -1e9; for (const v of champ) { if (v < lo) lo = v; if (v > hi) hi = v } for (let i = 0; i < n * n; i++) d[i * 4 + c] = Math.round((champ[i] - lo) / (hi - lo) * 255)
  }
  const t = new THREE.DataTexture(d, n, n); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t
}

/** range les k meilleures notes en tete, sans tout trier */
function premiers(a: Suivi[], k: number) {
  let g = 0, d = a.length - 1
  while (g < d) { const p = a[(g + d) >> 1].note; let i = g, j = d; while (i <= j) { while (a[i].note > p) i++; while (a[j].note < p) j--; if (i <= j) { const x = a[i]; a[i++] = a[j]; a[j--] = x } } if (k <= j) d = j; else if (k >= i) g = i; else break }
}

// ---------------- emetteurs suivis
/** une machine fume selon son effort : champ « effort » si la foule le pose un jour, sinon son cycle et sa cadence */
const EFFORTS: Record<string, number> = { travail: 1.5, pelleter: 1.5, porter: 1.4, marche: 1.2, recharge: 1, chauffer: 1, repos: .65, parle: .65, assis: .65, veille: .5, froid: .3 }
export function effortDe(ex: Exemplaire): number {
  const x = (ex as Exemplaire & { effort?: number }).effort; if (x !== undefined && Number.isFinite(x)) return borne(x, 0, 2)
  const nom = ex.a?.nom ?? '', k = EFFORTS[nom] ?? 1
  // cadence nulle : la foule fige ainsi un corps vide (cycle froid) ; le trafic anime ses roulants a la main, sans cadence
  if (!(ex.cadence > 0)) return nom === 'froid' ? 0 : k
  return k * Math.min(1, .4 + .6 * ex.cadence)
}
interface Trajet { p: Float32Array; t: number; pas: number; avant: THREE.Vector3; tAvant: number }
interface Suivi { /** taille, vie et rayon englobant gardes tant que la taille ne change pas */ t: number; vie: number; rayon: number; traj: Trajet | null; jet: Jet; g: Genre; place: number; poids: number; voulu: boolean; note: number; d: number; pos: THREE.Vector3; dir: THREE.Vector3; sol: number; vu: number; neuf: boolean; mobile: boolean; graine: number; n: number; /** 0 a 1,5 : allure de la machine mobile qui porte le jet */ effort: number }
interface Coup { fin: number; g: Genre; pos: THREE.Vector3; n: number }
interface Flux { maille: THREE.Mesh; geo: THREE.InstancedBufferGeometry; tampon: THREE.InstancedBufferAttribute; n: number; max: number; /** empreinte de la liste deja envoyee */ cle: number }

export class SystemeParticules implements Particules {
  chute: 'cendre' | 'neige' | 'rien' = 'cendre'
  densite = 1
  /** mesure de la derniere image */
  mesure = { jets: 0, orphelins: 0, choisis: 0, volutes: 0, traits: 0, cendre: 0, appels: 0, bouffees: 0, ms: 0 }
  private temps = 100; private tPrec = 100; private image = 0; private suivis = new Map<Jet, Suivi>(); private libres: number[] = Array.from({ length: PLACES }, (_, i) => PLACES - 1 - i); private orphelins: Jet[] = []; private connus = new WeakMap<Exemplaire, Jet[]>()
  private donnees = new Float32Array(LARGEUR * RANGS * 4); private tE: THREE.DataTexture; private tBruit = textureBruit(); private coups: (Coup | null)[] = new Array(RESERVE).fill(null); private tete = 0
  private volutes: Flux; private traits: Flux; private cendre: THREE.Mesh; private geoCendre: THREE.InstancedBufferGeometry; private vent = new THREE.Vector3(); private derive = new THREE.Vector3()
  private u: Record<string, { value: any }>
  private camPos = new THREE.Vector3(1e9, 0, 0); private camAv = new THREE.Vector3(); private av = new THREE.Vector3(); private tronc = new THREE.Frustum(); private mat = new THREE.Matrix4(); private boule = new THREE.Sphere(); private v1 = new THREE.Vector3(); private point = [0, 0, 0]
  private cheminees: Jet[] = []; private flammes = new WeakMap<Jet, Jet>(); private voulus = VOULUS; /** part des particules selon la qualite demandee */ private part = 1
  private candidats: Suivi[] = []; private ordre: { place: number; d: number; n: number; trait: boolean }[] = []; private reserveOrdre: { place: number; d: number; n: number; trait: boolean }[] = []

  constructor(private jeu: Jeu) {
    this.tE = new THREE.DataTexture(this.donnees, LARGEUR, RANGS, THREE.RGBAFormat, THREE.FloatType); this.tE.needsUpdate = true
    this.u = { ...jeu.moteur.u, tE: { value: this.tE }, tBruit: { value: this.tBruit }, tBrume: { value: null }, uTp: { value: 0 }, uVent: { value: this.vent }, uDerive: { value: this.derive }, uNeige: { value: 0 } }
    this.volutes = this.flux(MAX_VOLUTES, VOLUTE_V, VOLUTE_F, 1); this.traits = this.flux(MAX_TRAITS, TRAIT_V, TRAIT_F, 2)
    const f = new Float32Array(MAX_CENDRE * 4); let s = 987654321; for (let i = 0; i < f.length; i++) f[i] = (s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296
    this.geoCendre = this.quad(); this.geoCendre.setAttribute('aF', new THREE.InstancedBufferAttribute(f, 4)); this.cendre = this.maille(this.geoCendre, CENDRE_V, CENDRE_F, 3)
    // la brume de l'image en cours, deja calculee quand les volutes sont dessinees (cible privee du moteur, lue sans la modifier)
    jeu.moteur.avantRendu.push(m => { this.u.tBrume.value = (m as unknown as { rt: Record<string, THREE.WebGLRenderTarget> }).rt.brume?.texture ?? null; this.preparer() })
    const q = jeu.r.qualite; if (q === 'legere') { this.part = .55; this.voulus = 64 } else if (q === 'moyenne') this.part = .8
    this.allumerCheminees()
  }
  /** les sept cheminees de la Chaudiere-mere (K-V03) fument, tant que leur piece n'apporte pas ses propres emetteurs */
  private allumerCheminees() {
    for (const pose of this.jeu.monde.poses) {
      if (pose.p.p !== 'cheminee_mere' || pose.piece.emetteurs.some(e => e.genre === 'fumee' || e.genre === 'suie')) continue
      const h = pose.piece.max[1], n = this.cheminees.length, e = { pos: [0, h, 0], dir: [0, 1, 0], os: 0, genre: n % 3 === 1 ? 'panache_noir' : 'panache', debit: 1.3 + .3 * (n % 2), taille: 9 + (n * 3 % 4), vitesse: 4 + (n % 3), rythme: 0 }
      this.cheminees.push({ pos: pose.ex.transformer(e.pos, 0, new THREE.Vector3()), dir: new THREE.Vector3(0, 1, 0), e, pose, echelle: 1 })
    }
  }
  private quad(): THREE.InstancedBufferGeometry { const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.instanceCount = 0; return g }
  private maille(g: THREE.BufferGeometry, v: string, f: string, ordre: number): THREE.Mesh {
    const m = new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, uniforms: this.u, vertexShader: v, fragmentShader: f, transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor })
    const x = new THREE.Mesh(g, m); x.frustumCulled = false; x.matrixAutoUpdate = false; x.matrixWorldAutoUpdate = false; x.renderOrder = ordre; x.visible = false; this.jeu.moteur.transparents.add(x); return x
  }
  private flux(max: number, v: string, f: string, ordre: number): Flux { const geo = this.quad(), tampon = new THREE.InstancedBufferAttribute(new Float32Array(max * 4), 4); tampon.setUsage(THREE.DynamicDrawUsage); geo.setAttribute('aI', tampon); return { geo, tampon, maille: this.maille(geo, v, f, ordre), n: 0, max, cle: 0 } }

  avancer(dt: number) {
    this.temps += dt
    // vent commun, lent : il tourne en quelques minutes
    const t = this.temps, cap = 1.15 + .7 * Math.sin(t * .011) + .35 * Math.sin(t * .029 + 2), force = .55 + .25 * Math.sin(t * .017 + 1) + .12 * Math.sin(t * .09)
    this.vent.set(Math.sin(cap) * force, 0, Math.cos(cap) * force); this.derive.addScaledVector(this.vent, dt * .45)
  }

  /** phase d'un jet rythme que l'on dessine : une bouffee sort a chaque entier franchi. NaN s'il n'est pas dessine */
  phase(jet: Jet): number { const s = this.suivis.get(jet); return s && s.place >= 0 && jet.e.rythme > 0 ? this.temps * jet.e.rythme - s.graine : NaN }

  private solSous(p: THREE.Vector3): number { return this.jeu.monde.collisions?.sol(p.x, p.y + .05, p.z, 40) ?? p.y - 30 }

  /** jet unique, pris dans une reserve circulaire */
  bouffee(p: THREE.Vector3, genre: string, force = 1, d?: THREE.Vector3) {
    if (!Number.isFinite(p.x + p.y + p.z)) return
    const g = GENRES[genre] ?? GENRES.vapeur, i = this.tete; this.tete = (this.tete + 1) % RESERVE; force = Number.isFinite(force) ? borne(force, .1, 8) : 1
    const taille = g.t * Math.sqrt(force), v = g.v * (g.trait ? Math.sqrt(force) : .6 + .4 * force), vie = g.vie(taille), dur = g.code === 4 ? .08 : g.trait ? .25 : .3
    const n = g.code === 6 ? g.n : Math.round(borne((g.trait ? 16 : 12) * Math.sqrt(force), 6, 48) * this.part), dir = d && d.lengthSq() > 0 && Number.isFinite(d.lengthSq()) ? this.v1.copy(d).normalize() : this.v1.set(0, 1, 0), sol = this.solSous(p)
    this.ecrire(PLACES + i, g, p, sol, dir, g.code === 6 ? g.v : v, taille, force, -1, 1, (i * .6180339) % 1, this.temps, vie, null, n, dur)
    this.coups[i] = { fin: this.temps + vie + dur + (g.code === 6 ? 1.5 : 0), g, pos: (this.coups[i]?.pos ?? new THREE.Vector3()).copy(p), n }
  }

  private ecrire(place: number, g: Genre, p: THREE.Vector3, sol: number, dir: THREE.Vector3, v: number, taille: number, debit: number, periode: number, poids: number, graine: number, t0: number, vie: number, traj: Trajet | null, n: number, dur: number) {
    const d = this.donnees, L = LARGEUR * 4; let o = place * 4
    d[o] = p.x; d[o + 1] = p.y; d[o + 2] = p.z; d[o + 3] = sol; o += L
    d[o] = dir.x; d[o + 1] = dir.y; d[o + 2] = dir.z; d[o + 3] = v; o += L
    d[o] = taille; d[o + 1] = debit; d[o + 2] = periode; d[o + 3] = g.code; o += L
    d[o] = poids; d[o + 1] = graine; d[o + 2] = t0; d[o + 3] = vie; o += L
    d[o] = traj ? this.temps - traj.t : 0; d[o + 1] = traj ? traj.pas : 1; d[o + 2] = traj ? 1 : 0; d[o + 3] = n; o += L
    // une grosse cheminee tire plus fort : son panache monte et file plus loin
    const tire = g.code === 1 || g.code === 2 ? .7 + .9 * Math.sqrt(taille) : 1
    d[o] = g.croissance(taille); d[o + 1] = g.montee * tire; d[o + 2] = g.traine; d[o + 3] = g.vent * Math.min(tire, 2.2); o += L
    d[o] = taille * g.r0; d[o + 1] = g.turbulence; d[o + 2] = g.alpha * (g.trait ? 1 : borne(Math.sqrt(debit), .45, 1.35) / Math.sqrt(this.part)) * (g.code === 0 ? borne(.5 + taille * 3.5, .55, 1) : 1); d[o + 3] = g.gravite; o += L
    d[o] = g.albedo[0]; d[o + 1] = g.albedo[1]; d[o + 2] = g.albedo[2]; d[o + 3] = dur; o += L
    if (traj) for (let i = 0; i < PAS_TRAJET; i++, o += L) { d[o] = traj.p[i * 3]; d[o + 1] = traj.p[i * 3 + 1]; d[o + 2] = traj.p[i * 3 + 2] }
  }

  /** exemplaires poses hors du monde (joueur, machines creees par d'autres modules) : leurs emetteurs comptent aussi */
  private chercherOrphelins() {
    const poses = new Set<Exemplaire>(); for (const p of this.jeu.monde.poses) poses.add(p.ex)
    this.orphelins.length = 0
    for (const lot of this.jeu.magasin.lots.values()) {
      if (!lot.piece.emetteurs.length) continue
      for (const ex of lot.ex) {
        if (poses.has(ex)) continue
        let jets = this.connus.get(ex)
        if (!jets) { const pose = { id: -1, p: { p: lot.piece.nom, x: 0, y: 0, z: 0 }, piece: lot.piece, ex, fixe: false, m: [], lampes: [] } as Pose; jets = lot.piece.emetteurs.map(e => ({ pos: new THREE.Vector3(), dir: new THREE.Vector3(0, 1, 0), e, pose, echelle: ex.echelle })); this.connus.set(ex, jets) }
        for (const j of jets) { j.echelle = ex.echelle; this.orphelins.push(j) }
      }
    }
  }

  private noter(jet: Jet, cam: THREE.Vector3, image: number) {
    const g = GENRES[jet.e.genre]; if (!g) return
    const ex = jet.pose.ex; if (!ex.visible) return
    const anime = !jet.pose.fixe || jet.e.os > 0, x = anime ? ex.cx : jet.pos.x, y = anime ? ex.cy : jet.pos.y, z = anime ? ex.cz : jet.pos.z, t = jet.e.taille * jet.echelle
    const dx = x - cam.x, dy = y - cam.y, dz = z - cam.z, d2 = dx * dx + dy * dy + dz * dz, portee = g.portee(t); if (d2 > portee * portee) return
    let s = this.suivis.get(jet)
    if (!s) { const h = Math.sin(jet.pos.x * 12.9898 + jet.pos.z * 78.233 + jet.pos.y * 37.719 + jet.e.pos[0] * 91.1 + jet.e.pos[1] * 17.3 + this.suivis.size * .137) * 43758.5453; s = { t: NaN, vie: 0, rayon: 0, jet, g, place: -1, poids: 0, voulu: false, note: 0, d: 0, pos: jet.pos.clone(), dir: jet.dir.clone(), traj: null, sol: NaN, vu: 0, neuf: true, mobile: !jet.pose.fixe, graine: h - Math.floor(h), n: 0, effort: jet.pose.fixe ? 1 : effortDe(ex) }; this.suivis.set(jet, s) }
    s.vu = image
    const d = Math.sqrt(d2); s.d = d
    if (s.t !== t) { s.t = t; s.vie = g.vie(t); s.rayon = Math.min(t > 4 ? 220 : 40, jet.e.vitesse * Math.min(s.vie, 4) + g.croissance(t) * s.vie + 1) }
    this.boule.center.set(x, y, z); this.boule.radius = s.rayon
    const vue = this.tronc.intersectsSphere(this.boule), q = 1 + d / (8 + 60 * t)
    s.note = g.poids * Math.sqrt(jet.e.debit + .05) * (.3 + Math.min(t, 5)) / (q * q) * (vue ? 1 : .12) * (s.voulu ? 1.3 : 1) * (1 - THREE.MathUtils.smoothstep(d, portee * .85, portee))
    if (s.note > 0) this.candidats.push(s)
    if (g.code === 5) this.noter(this.flamme(jet), cam, image)
  }
  private flamme(jet: Jet): Jet {
    let f = this.flammes.get(jet)
    // la flamme grandit avec la grille : 14 cm sur un brasero, 45 cm a la forge
    if (!f) { const taille = borne(.08 + 1.2 * jet.e.taille, .08, .45); this.flammes.set(jet, f = { pos: jet.pos, dir: new THREE.Vector3(0, 1, 0), e: { ...jet.e, genre: 'flamme', taille, vitesse: .2 + taille, rythme: 0, dir: [0, 1, 0] }, pose: jet.pose, echelle: jet.echelle }) }
    f.echelle = jet.echelle
    return f
  }

  /** releves de position a pas fixe : la fumee reste ou elle est nee */
  private relever(s: Suivi, pas: number) {
    const t = this.temps, c = s.pos
    let j = s.traj
    if (!j) j = s.traj = { p: new Float32Array(PAS_TRAJET * 3), t, pas, avant: new THREE.Vector3(), tAvant: t }, s.neuf = true
    const saut = t - j.tAvant > pas * PAS_TRAJET || j.avant.distanceTo(c) > 3 + 30 * (t - j.tAvant)
    if (s.neuf || saut) { for (let i = 0; i < PAS_TRAJET; i++) c.toArray(j.p, i * 3); j.t = t }
    else while (t - j.t >= j.pas) { j.t += j.pas; const k = borne((j.t - j.tAvant) / Math.max(t - j.tAvant, 1e-5), 0, 1), a = j.avant; j.p.copyWithin(3, 0, (PAS_TRAJET - 1) * 3); j.p[0] = a.x + (c.x - a.x) * k; j.p[1] = a.y + (c.y - a.y) * k; j.p[2] = a.z + (c.z - a.z) * k }
    j.pas = pas; j.avant.copy(c); j.tAvant = t
  }

  private suivre(s: Suivi) {
    const jet = s.jet, ex = jet.pose.ex, anime = s.mobile || jet.e.os > 0
    if (!anime) { s.pos.copy(jet.pos); s.dir.copy(jet.dir) }
    else {
      // l'os n'est suivi que de pres ; au loin l'exemplaire suffit
      const os = s.d < 40 ? jet.e.os : 0, p = jet.e.pos, a = this.v1, q = this.point
      ex.transformer(p, os, a); q[0] = p[0] + jet.e.dir[0]; q[1] = p[1] + jet.e.dir[1]; q[2] = p[2] + jet.e.dir[2]; ex.transformer(q, os, s.dir).sub(a).normalize()
      s.pos.copy(a)
    }
    if (s.mobile) s.sol = ex.m[7]; else if (Number.isNaN(s.sol)) s.sol = this.solSous(s.pos)
  }

  /** choisit les emetteurs, fait les fondus, remplit la texture et les listes d'instances */
  private preparer() {
    const debut = performance.now(), cam = this.jeu.moteur.camera, pos = cam.position, image = ++this.image
    const dt = Math.max(0, this.temps - this.tPrec); this.tPrec = this.temps
    const e = cam.matrixWorld.elements; this.av.set(-e[8], -e[9], -e[10])
    // une coupe de camera montre tout de suite l'etat etabli, sans fondu
    const coupe = this.camPos.distanceToSquared(pos) > 16 || this.camAv.dot(this.av) < .7; this.camPos.copy(pos); this.camAv.copy(this.av)
    this.tronc.setFromProjectionMatrix(this.mat.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse))
    if (coupe || image % 30 === 1) this.chercherOrphelins()
    this.candidats.length = 0
    for (const j of this.jeu.monde.jets) this.noter(j, pos, image)
    for (const j of this.orphelins) this.noter(j, pos, image)
    for (const j of this.cheminees) this.noter(j, pos, image)
    const garde = Math.min(this.voulus, this.candidats.length); if (garde < this.candidats.length) premiers(this.candidats, garde)
    for (const s of this.suivis.values()) s.voulu = false
    for (let i = 0; i < garde; i++) this.candidats[i].voulu = true

    // les sortants liberent leur place avant que les entrants la demandent
    for (const s of this.suivis.values()) {
      s.poids = coupe ? (s.voulu ? 1 : 0) : borne(s.poids + (s.voulu ? dt : -dt) / FONDU, 0, 1)
      if (s.poids <= 0 && !s.voulu && s.place >= 0) { this.libres.push(s.place); s.place = -1; s.neuf = true }
      if (s.vu !== image && s.poids <= 0 && s.place < 0) this.suivis.delete(s.jet)
    }
    // quand les places manquent, les emetteurs proches passent d'abord
    for (let i = 0; i < garde && this.libres.length; i++) { const s = this.candidats[i]; if (s.place < 0 && s.d < 15) { s.place = this.libres.pop()!; s.neuf = true } }
    let n = 0
    for (const s of this.suivis.values()) {
      if (s.voulu && s.place < 0) { s.place = this.libres.pop() ?? -1; s.neuf = true }
      if (s.place < 0) continue
      const jet = s.jet, g = s.g, present = s.vu === image
      if (present) this.suivre(s)
      const ec = jet.echelle, taille = jet.e.taille * ec, vie = s.vie, periode = jet.e.rythme > 0 ? 1 / jet.e.rythme : 0, dur = periode > 0 ? Math.min(periode * .4, periode > 20 ? 3 : g.code === 4 ? .15 : .6) : 0
      let nb = g.code === 6 ? g.n : g.n * borne(Math.sqrt(jet.e.debit), .55, 1.35)
      if (periode > 0 && g.code !== 6) { const M = Math.max(1, Math.ceil((vie + dur) / periode)); nb = Math.min(90, Math.max(nb, M * (g.trait ? 6 : 4))) }
      s.n = Math.max(1, Math.round(nb * (g.code === 6 ? 1 : this.part)))
      // une machine arretee ne fume plus, au travail elle fume plus epais ; le nombre de volutes ne change pas, rien ne saute
      if (s.mobile && present) s.effort = coupe ? effortDe(jet.pose.ex) : s.effort + (effortDe(jet.pose.ex) - s.effort) * Math.min(1, dt * 2)
      if (s.mobile || jet.e.os > 0) this.relever(s, borne(vie / (PAS_TRAJET - 1), .15, 1.4))
      s.neuf = false
      this.ecrire(s.place, g, s.pos, s.sol, s.dir, jet.e.vitesse * ec, taille, jet.e.debit * s.effort, periode, s.poids * Math.min(1, s.effort), s.graine, 0, vie, s.traj, s.n, dur)
      this.ajouter(n++, s.place, pos.distanceToSquared(s.pos), s.n, g.trait)
    }
    let bouffees = 0
    for (let i = 0; i < RESERVE; i++) { const c = this.coups[i]; if (!c) continue; if (this.temps > c.fin) continue; bouffees++; this.ajouter(n++, PLACES + i, pos.distanceToSquared(c.pos), c.n, c.g.trait) }

    // du plus loin au plus proche
    this.ordre.length = n; for (let i = 0; i < n; i++) this.ordre[i] = this.reserveOrdre[i]
    this.ordre.sort((a, b) => b.d - a.d)
    // tampon plein : ce sont les plus lointains qui manquent
    let tv = 0, tt = 0; for (const o of this.ordre) if (o.trait) tt += o.n; else tv += o.n
    let sv = Math.max(0, tv - MAX_VOLUTES), st = Math.max(0, tt - MAX_TRAITS)
    this.remplir(this.volutes, false, sv); this.remplir(this.traits, true, st)
    this.tE.needsUpdate = true; this.u.uTp.value = this.temps

    const nc = this.chute === 'rien' || !(this.densite > 0) ? 0 : Math.round(Math.min(this.densite * .65, 1) * this.part * MAX_CENDRE)
    this.geoCendre.instanceCount = nc; this.cendre.visible = nc > 0; this.u.uNeige.value = this.chute === 'neige' ? 1 : 0

    const m = this.mesure; m.jets = this.jeu.monde.jets.length; m.orphelins = this.orphelins.length; m.choisis = garde; m.volutes = this.volutes.n; m.traits = this.traits.n; m.cendre = nc; m.bouffees = bouffees
    m.appels = +this.volutes.maille.visible + +this.traits.maille.visible + +this.cendre.visible; m.ms += (performance.now() - debut - m.ms) * (image < 5 ? 1 : .1)
  }
  /** une instance par particule, du plus loin au plus proche ; l'envoi n'a lieu que si la liste a change */
  private remplir(f: Flux, trait: boolean, saute: number) {
    let cle = 0x811c9dc5 ^ saute, total = 0
    for (const o of this.ordre) if (o.trait === trait) { cle = Math.imul(cle ^ (o.place << 16 | o.n), 0x01000193); total += o.n }
    if (cle === f.cle) return
    f.cle = cle; f.n = 0
    const a = f.tampon.array as Float32Array
    for (const o of this.ordre) if (o.trait === trait) for (let k = 0; k < o.n; k++) { if (saute > 0) { saute--; continue } const i = f.n * 4; a[i] = o.place; a[i + 1] = k; a[i + 2] = (k * .6180339 + o.place * .7548777) % 1; a[i + 3] = o.n; f.n++ }
    f.geo.instanceCount = f.n; f.maille.visible = f.n > 0
    if (f.n) { f.tampon.clearUpdateRanges(); f.tampon.addUpdateRange(0, f.n * 4); f.tampon.needsUpdate = true }
  }
  private ajouter(i: number, place: number, d: number, n: number, trait: boolean) { const o = this.reserveOrdre[i] ??= { place: 0, d: 0, n: 0, trait: false }; o.place = place; o.d = d; o.n = n; o.trait = trait }
}
