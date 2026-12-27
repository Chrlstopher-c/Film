// Nuanceurs GLSL du jeu. Une seule matière universelle : la table des matières et les masques par sommet font la différence.
export const NB_LAMPES = 16, NB_OMBRES = 8
export const COMMUN = /* glsl */`
precision highp float; precision highp int; precision highp sampler2D; precision highp sampler3D; precision highp sampler2DArray; precision highp sampler2DShadow;
#define PI 3.14159265
uniform vec3 uCam; uniform float uTemps; uniform vec4 uGerme;            // uGerme : décalage de bruit par image
uniform sampler3D tCiel, tLampes, tFeux, tFumee; uniform vec3 uVolOrg, uVolInv; uniform float uCellule, uMaxCiel, uMaxLampes, uMaxFeux;   // jour, dynamo, foyers ; tFumee : les trois moyennes groupées
uniform vec3 uCiel, uAmbre, uFeu; uniform vec4 uBrume;                         // uBrume : densité au sol, densité haute, hauteur caractéristique, agitation
uniform vec3 uZenith, uHorizon, uNuage; uniform vec4 uSoleil;                 // uSoleil : direction, force
float hash12(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
float hash13(vec3 p){ p=fract(p*.1031); p+=dot(p,p.zyx+31.32); return fract((p.x+p.y)*p.z); }
float bruit(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(hash13(i),hash13(i+vec3(1,0,0)),f.x),mix(hash13(i+vec3(0,1,0)),hash13(i+vec3(1,1,0)),f.x),f.y),mix(mix(hash13(i+vec3(0,0,1)),hash13(i+vec3(1,0,1)),f.x),mix(hash13(i+vec3(0,1,1)),hash13(i+vec3(1,1,1)),f.x),f.y),f.z); }
float grain(vec2 p){ return fract(52.9829189*fract(dot(p+uGerme.xy,vec2(.06711056,.00583715)))); }
float hors(vec3 u){ vec3 k=max(abs(u-.5)-.5,0.)/uVolInv; return clamp(max(k.x,max(k.y,k.z))*.1,0.,1.); }
vec4 volCiel(vec3 p){ vec3 u=(p-uVolOrg)*uVolInv; vec4 v=texture(tCiel,u); v.r=v.r*v.r*uMaxCiel; v.gba=v.gba*2.-1.; return mix(v,vec4(.36,0.,.56,0.),hors(u)); }
vec4 volLampe(sampler3D t,vec3 p,float maxi){ vec3 u=(p-uVolOrg)*uVolInv; vec4 v=texture(t,u); v.r=v.r*v.r*maxi*(1.-hors(u)); v.gba=v.gba*2.-1.; return v; }
vec3 moyennes(vec3 p){ vec3 u=(p-uVolOrg)*uVolInv,v=texture(tFumee,u).rgb; v*=v*vec3(uMaxCiel,uMaxLampes,uMaxFeux); return mix(v,vec3(.36,0.,0.),hors(u)); }
// E/pi reçue par une normale n (reconstruction non linéaire d'ordre 1)
float irradiance(vec4 v,vec3 n){ float l=clamp(length(v.gba),0.,.98); vec3 d=v.gba/max(l,1e-4); float a=(1.-l)/(1.+l),p=1.+2.*l,q=.5*(1.+dot(d,n)); return v.r*(a+(1.-a)*(p+1.)*pow(max(q,1e-4),p)); }
float densite(float y){ return uBrume.y+uBrume.x*exp(-max(y,0.)/uBrume.z); }
float epaisseur(vec3 a,vec3 b){ float d=distance(a,b),dy=b.y-a.y; float k=abs(dy)>.05? uBrume.z*(exp(-max(a.y,0.)/uBrume.z)-exp(-max(b.y,0.)/uBrume.z))/dy : exp(-max(a.y,0.)/uBrume.z); return d*(uBrume.y+uBrume.x*k); }
vec3 lueurBrume(vec3 p,vec3 v){ vec3 m=moyennes(p); return m.x*uCiel+m.y*uAmbre+m.z*uFeu; }
vec3 n3(vec3 q){ return vec3(bruit(q*.7)*2.); }
float nappe(vec2 p){ float s=0.,a=.5; mat2 R=mat2(.8,.6,-.6,.8); for(int i=0;i<4;i++){ s+=a*bruit(vec3(p,uTemps*.013+float(i)*7.)); p=R*p*2.07+3.1; a*=.5; } return s; }
vec3 ciel(vec3 d){ float h=clamp(d.y,0.,1.); vec3 c=mix(uHorizon,uZenith,pow(h,.55)); if(d.y>.015){ vec2 p=d.xz/(d.y+.14); float n=nappe(p*.55+vec2(uTemps*.0035,0.)),m=nappe(p*1.7+n*1.6-vec2(uTemps*.006,.0)),k=smoothstep(.30,.66,n*.55+m*.45); c=mix(c,uNuage*(.3+1.45*m*m+.35*n),k*.82*smoothstep(.015,.2,d.y)); float s=max(dot(d,uSoleil.xyz),0.); c+=uSoleil.w*vec3(1.,.72,.45)*(smoothstep(.9993,.9997,s)*2.2*(1.-k*.85)+pow(s,60.)*.35+pow(s,8.)*.12); }
  float bas=1.-smoothstep(.02,.5,h); if(bas>0.){ vec3 q=vec3(d.x*9.,d.y*4.5-uTemps*.022,d.z*9.); float f=bruit(q)*.65+bruit(q*2.7+n3(q))*.35,pan=smoothstep(.54,.78,f)*bas; c=mix(c,uNuage*.42+uHorizon*.12,pan*.7); float lu=exp(-h*11.)*smoothstep(.35,.8,bruit(vec3(d.x*3.5+9.,0.,d.z*3.5))); c+=(vec3(.050,.019,.005)+uHorizon*vec3(.28,.14,.05))*lu*(1.-pan*.6); } return c; }
`
export const SOMMET = /* glsl */`
in vec4 aPos,aNm,aCol; in vec2 aUv; out float vSat;
in vec4 iA,iB,iC,iAn0,iAn1,iVar;                                           // repère 3x4 ; lignes image A, image A suivante, mélange, temps ; idem B avec poids ; graine, suie, charge, teinte
uniform mat4 projectionMatrix,viewMatrix; uniform vec3 uMin; uniform float uEtendue; uniform vec4 uGigue;
#ifdef OS
uniform highp sampler2D tOs;
mat4x3 osLigne(int i,int l){ vec4 a=texelFetch(tOs,ivec2(i*3,l),0),b=texelFetch(tOs,ivec2(i*3+1,l),0),c=texelFetch(tOs,ivec2(i*3+2,l),0); return mat4x3(a.x,b.x,c.x,a.y,b.y,c.y,a.z,b.z,c.z,a.w,b.w,c.w); }
mat3 autour(vec3 a,float t){ float c=cos(t),s=sin(t),k=1.-c; return mat3(c+a.x*a.x*k,a.y*a.x*k+a.z*s,a.z*a.x*k-a.y*s,a.x*a.y*k-a.z*s,c+a.y*a.y*k,a.z*a.y*k+a.x*s,a.x*a.z*k+a.y*s,a.y*a.z*k-a.x*s,c+a.z*a.z*k); }
void articuler(int i,inout vec3 p,inout vec3 n){
  if(i==0) return; vec4 a=texelFetch(tOs,ivec2(i*3,0),0),b=texelFetch(tOs,ivec2(i*3+1,0),0),c=texelFetch(tOs,ivec2(i*3+2,0),0); float t=iAn0.w;
  if(a.w>.5){ float ph=6.2831853*(fract(b.w*t)+c.y); if(a.w<1.5){ mat3 r=autour(b.xyz,ph); p=r*(p-a.xyz)+a.xyz; n=r*n; } else if(a.w<2.5) p+=b.xyz*c.x*sin(ph); else { mat3 r=autour(b.xyz,c.x*sin(ph)); p=r*(p-a.xyz)+a.xyz; n=r*n; } }
  mat4x3 m=osLigne(i,int(iAn0.x)); if(iAn0.z>0.){ mat4x3 k=osLigne(i,int(iAn0.y)); m=m*(1.-iAn0.z)+k*iAn0.z; }
  if(iAn1.w>0.){ mat4x3 k=osLigne(i,int(iAn1.x))*(1.-iAn1.z)+osLigne(i,int(iAn1.y))*iAn1.z; m=m*(1.-iAn1.w)+k*iAn1.w; }
  p=m*vec4(p,1.); n=mat3(m)*n;
}
#endif
vec3 octa(vec2 e){ vec3 v=vec3(e,1.-abs(e.x)-abs(e.y)); if(v.z<0.) v.xy=(1.-abs(v.yx))*vec2(v.x<0.?-1.:1.,v.y<0.?-1.:1.); return normalize(v); }
`
export const PIECE_V = COMMUN + SOMMET + /* glsl */`
out vec3 vP,vN,vL; out vec2 vUv; out vec4 vC; flat out vec3 vM; flat out vec4 vV; out float vZ;
void main(){
  vec3 p=aPos.xyz*uEtendue+uMin; vec3 n=octa((aNm.xy*255.-128.)/127.); vL=p;
#ifdef OS
  articuler(int(aPos.w*65535.+.5),p,n);
#endif
  vec4 q=vec4(p,1.); vP=vec3(dot(iA,q),dot(iB,q),dot(iC,q)); vN=vec3(dot(iA.xyz,n),dot(iB.xyz,n),dot(iC.xyz,n)); vUv=aUv/1024.; vSat=step(32600.,max(abs(aUv.x),abs(aUv.y))); vC=aCol; vM=vec3(floor(aNm.z*255.+.5),aNm.w,0.); vV=iVar;
  vec4 e=viewMatrix*vec4(vP,1.); vZ=-e.z; gl_Position=projectionMatrix*e; gl_Position.xy+=uGigue.xy*gl_Position.w;
}`
export const OMBRE_V = COMMUN + SOMMET + /* glsl */`
void main(){ vec3 p=aPos.xyz*uEtendue+uMin,n=vec3(0,1,0);
#ifdef OS
  articuler(int(aPos.w*65535.+.5),p,n);
#endif
  vec4 q=vec4(p,1.); gl_Position=projectionMatrix*viewMatrix*vec4(dot(iA,q),dot(iB,q),dot(iC,q),1.); }`
export const OMBRE_F = `precision mediump float; out vec4 o; void main(){ o=vec4(1.); }`
export const ECLAIRAGE = /* glsl */`
uniform vec4 uLp[${NB_LAMPES}],uLc[${NB_LAMPES}],uLd[${NB_LAMPES}]; uniform int uNbL;             // position+portée, couleur candela + rayon, direction + cos (dynamique si couleur.a<0)
uniform sampler2DShadow tOmbre; uniform mat4 uOm[${NB_OMBRES}]; uniform vec4 uOi[${NB_OMBRES}]; uniform vec4 uAt;   // uAt : colonnes, rangées, cases, prises    // uOi : indice de lampe, taille de texel, biais, actif
uniform sampler2D tEnv; uniform sampler2D tPrec; uniform sampler2D tPrecZ; uniform mat4 uVuePrec; uniform vec2 uPF; uniform float uReflets;
vec3 env(vec3 d,float r){ vec2 u=vec2(atan(d.z,d.x)*.1591549+.5,acos(clamp(d.y,-1.,1.))*.3183099); vec3 c=textureLod(tEnv,u,r*6.).rgb; return c*c*4.; }
float ombre(int k,vec3 P,vec3 N,float g,float loin){ vec4 q=uOm[k]*vec4(P+N*uOi[k].z,1.); if(q.w<=0.) return 1.; vec3 s=q.xyz/q.w*.5+.5; if(any(lessThan(s.xy,vec2(.003)))||any(greaterThan(s.xy,vec2(.997)))||s.z>1.) return 1.;
  float a=g*6.2831853,t=uOi[k].y; mat2 R=mat2(cos(a),sin(a),-sin(a),cos(a)); vec2 coin=vec2(mod(float(k),uAt.x),floor(float(k)/uAt.x)),ech=1./uAt.xy;
  const vec2 D[12]=vec2[12](vec2(0.),vec2(.7,.3),vec2(-.4,.8),vec2(-.8,-.35),vec2(.3,-.85),vec2(.25,.45),vec2(-.45,.15),vec2(.55,-.3),vec2(-.15,-.45),vec2(-.95,.3),vec2(.9,.4),vec2(.1,.98));
  float o=0.; int n=int(uAt.w); float large=n>5? mix(1.6,4.5,loin) : 1.8;                // pénombre qui s'ouvre loin de la lampe
  for(int i=0;i<n;i++){ vec2 u=clamp(s.xy+R*D[i]*t*large,.003,.997); o+=texture(tOmbre,vec3((coin+u)*ech,s.z-.0006)); } return o/float(n); }
struct Surf{ vec3 P,N,V,alb,F0; float r,occ,emi; };
float ggx(float nh,float a){ float a2=a*a,d=nh*nh*(a2-1.)+1.; return a2/(PI*d*d); }
float vis(float nl,float nv,float a){ float k=a*.5+.0001; return .25/((nl*(1.-k)+k)*(nv*(1.-k)+k)); }
vec3 refletEcran(vec3 P,vec3 R,float r,float g,vec3 repli){
  if(uReflets<.5||r>.42) return repli; vec3 c=repli; float pas=.18; vec3 q=P+R*.06; float ok=0.;
#ifdef ULTRA
  pas=.09;
  for(int i=0;i<32;i++){ q+=R*pas*(1.+g*.35); pas*=1.14;
#else
  for(int i=0;i<18;i++){ q+=R*pas*(1.+g*.6); pas*=1.27;
#endif
    vec4 e=uVuePrec*vec4(q,1.); if(e.w<=0.) break; vec2 u=e.xy/e.w*.5+.5; if(any(lessThan(u,vec2(.0)))||any(greaterThan(u,vec2(1.)))) break; float z=textureLod(tPrecZ,u,0.).r; z=uPF.x*uPF.y/(uPF.y-z*(uPF.y-uPF.x)); float d=e.w-z; if(d>0.&&d<pas*1.6+.05){ vec2 b=smoothstep(vec2(0.),vec2(.12),u)*smoothstep(vec2(0.),vec2(.12),1.-u); ok=b.x*b.y; c=min(textureLod(tPrec,u,0.).rgb,vec3(12.)); break; } }
  return mix(repli,c,ok*smoothstep(.42,.12,r)); }
float gCiel=0.;                                                                // eau au sol : part de ciel qu'elle renvoie quand le reflet d'écran manque
vec3 eclairer(Surf s,float g,bool miroir){
  float nv=max(dot(s.N,s.V),.02),a=max(s.r*s.r,.0036); vec3 pv=s.P+s.N*uCellule*.62+s.V*uCellule*.12; vec4 S=volCiel(pv),L=volLampe(tLampes,pv,uMaxLampes),K=volLampe(tFeux,pv,uMaxFeux);
  float es=irradiance(S,s.N),el=irradiance(L,s.N),ef=irradiance(K,s.N); vec3 R=reflect(-s.V,s.N); float rs=irradiance(S,R),rl=irradiance(L,R),rk=irradiance(K,R);
  vec3 dyn=vec3(0.),spec=vec3(0.); float sommeD=0.,sommeO=0.,flu=0.;
  for(int i=0;i<uNbL;i++){ vec3 l=uLp[i].xyz-s.P; float d2=dot(l,l),d=sqrt(d2); if(d>uLp[i].w) continue; l/=d; float f=1.-d/uLp[i].w; f*=f*(3.-2.*f); float at=f/max(d2,.04); if(uLd[i].w>-.99){ float c=dot(-l,uLd[i].xyz); at*=smoothstep(uLd[i].w,mix(uLd[i].w,1.,.35),c); }
    float nl=dot(s.N,l),ray=abs(uLc[i].a),o=1.; if(nl>0.) for(int k=0;k<int(uAt.z);k++) if(int(uOi[k].x)==i&&uOi[k].w>.5) o=ombre(k,s.P,s.N,g,d/uLp[i].w);
    float nlc=max(nl,0.); vec3 h=normalize(l+s.V); float nh=max(dot(s.N,h),0.),vh=max(dot(s.V,h),0.),a2=min(1.,a+ray/(2.*d)); float D=ggx(nh,a2)*(a*a)/(a2*a2)*mix(1.,a2/a,.5),fr=pow(1.-vh,5.); vec3 F=s.F0+(1.-s.F0)*fr; vec3 e=uLc[i].rgb*at; vec3 sq=min(e*nlc*D*vis(nlc,nv,a2)*F,vec3(40.))*o;
    if(uLc[i].a<0.){ dyn+=e*nlc*o/PI; spec+=sq; } else { float le=dot(e,vec3(.3,.6,.1)); flu+=le; sommeD+=le*nlc; sommeO+=le*nlc*(1.-o); spec+=sq; } }
  const vec3 Y=vec3(.3,.6,.1); float ba=dot(uAmbre,Y),bf=dot(uFeu,Y),bake=el*ba+ef*bf,part=clamp(sommeD/PI/max(bake,1e-5),0.,1.),noir=sommeD>1e-6?sommeO/sommeD:0.,om=1.-noir*part*.93; el*=om; ef*=om;
  float vu=flu>1e-6?clamp((L.r*ba+K.r*bf)*4.*PI/(flu*.55),0.,1.):1.; spec*=mix(1.,vu,.9);
  vec3 dif=(es*uCiel*s.occ+(el*uAmbre+ef*uFeu)*mix(s.occ,1.,.35)+dyn)*s.alb;
  vec3 am=rs*uCiel+rl*uAmbre+rk*uFeu; vec3 rf=am*env(R,s.r); if(gCiel!=0.) rf=max(rf,mix(uHorizon,uZenith,pow(clamp(R.y,0.,1.),.55))*(gCiel>0.?gCiel:-gCiel*rs)*.7); if(miroir) rf=refletEcran(s.P,R,s.r,g,rf);
  vec4 c0=vec4(-1.,-.0275,-.572,.022),c1=vec4(1.,.0425,1.04,-.04),q=s.r*c0+c1; float a4=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y; vec2 ab=vec2(-1.04,1.04)*a4+q.zw; float so=clamp(pow(nv+s.occ,exp2(-16.*s.r-1.))-1.+s.occ,0.,1.);
  return dif+rf*(s.F0*ab.x+ab.y)*so+spec*mix(1.,s.occ,.6);
}`
export const PIECE_F = COMMUN + ECLAIRAGE + /* glsl */`
in vec3 vP,vN,vL; in float vSat; in vec2 vUv; in vec4 vC; flat in vec3 vM; flat in vec4 vV; in float vZ;
uniform sampler2D tMat; uniform sampler2DArray tCoul,tNorm; uniform float uTextures,uMouille,uFroid; uniform vec4 uGroupes[2];
layout(location=0) out vec4 o0;
uniform float uVeille;                                                        // part de fenêtres éclairées (0 pendant une coupure)
// pièce simulée derrière une vitre : uv en mètres sur la façade, v dans le repère de la vitre (z vers l'intérieur)
vec3 chambre(vec2 uv,vec3 v,float gr){ vec2 dim=vec2(2.7,3.6),c=floor(uv/dim),f=fract(uv/dim)*dim; float h=hash12(c+gr*31.7),h2=hash12(c.yx+gr*17.3+5.),h3=hash12(c+gr*7.1+9.),P=2.1+2.4*h2; vec3 o=vec3(f,0.),iv=1./(v+vec3(1e-4)); vec3 t1=(vec3(v.x>0.?dim.x:0.,v.y>0.?dim.y:0.,P)-o)*iv; float t=min(t1.x,min(t1.y,t1.z)); vec3 q=o+v*t;
  bool fond=t==t1.z; vec2 m=fond?q.xy:t==t1.x?q.zy:q.xz; float etag=fond?smoothstep(.02,.04,abs(fract(m.y*1.6+h)-.5))*(.6+.4*step(.35,hash12(floor(vec2(m.x*(5.+6.*h3),m.y*1.6+h))+c))):1.; vec3 mur=mix(vec3(.21,.15,.10),mix(vec3(.10,.13,.12),vec3(.24,.21,.17),h3),h2)*(.7+.3*etag); if(t==t1.y&&v.y<0.) mur*=.4;
  float on=step(h,uVeille),vac=.9+.1*sin(uTemps*(7.+9.*h3)+h*40.); vec3 L=vec3(dim.x*(.3+.4*h2),dim.y*.74,P*.5),d=L-q; vec3 lum=mix(vec3(1.,.56,.22),vec3(1.,.72,.42),h3)*(2.2/(dot(d,d)+.25)); vec3 r=mur*(lum*on*vac+.012);
  vec3 a=L-o; float tl=dot(a,v),dl=length(a-v*tl); r+=on*vac*vec3(1.,.6,.28)*(.0035/(dl*dl+.0012))*step(tl,t);
  float zs=P*(.3+.35*h3),ts=zs*iv.z; if(h2>.38&&ts<t){ vec2 s=(o+v*ts).xy; float x=s.x-dim.x*(.5+.28*sin(uTemps*(.12+.2*h)+h*50.)),bal=sin(uTemps*(1.3+h)+h3*9.)*.03; float corps=max(abs(x)-.20-.10*h3,abs(s.y-.75)-.62),tete=h3>.5?length(vec2(x+bal,s.y-1.55))-.17:max(abs(x+bal)-.15,abs(s.y-1.58)-.13),bras=length(vec2(max(abs(x-.32)-.16,0.),s.y-1.05-.18*sin(uTemps*(.8+h2)+h*30.)))-.055; float k=min(corps,min(tete,bras)); r=mix(r*.10,r,smoothstep(-.015,.02,k)); }
  return r; }
vec3 perturber(vec3 N,vec3 P,vec2 uv,vec2 m){ vec3 dp1=dFdx(P),dp2=dFdy(P); vec2 du1=dFdx(uv),du2=dFdy(uv); vec3 a=cross(dp2,N),b=cross(N,dp1),T=a*du1.x+b*du2.x,B=a*du1.y+b*du2.y; float k=inversesqrt(max(max(dot(T,T),dot(B,B)),1e-20)); return normalize(N+(T*m.x+B*m.y)*k); }
#ifdef SOL
// ---------------- sols en coordonnées du monde : ce qui varie de 3 à 40 m ne se lit jamais dans la pièce de 12 m
uniform vec4 uVoie; uniform float uRiche;       // voie : d = |vL.xz . uVoie.xy + uVoie.z| - uVoie.w, en repère de route ; uRiche : 0 en qualité légère
float bruit2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hash12(i),hash12(i+vec2(1,0)),f.x),mix(hash12(i+vec2(0,1)),hash12(i+vec2(1,1)),f.x),f.y); }
// un impact toutes les quelques secondes par maille de 70 cm : pente de l'anneau qui s'élargit
vec2 rides(vec2 w){ vec2 c=floor(w*1.4),f=fract(w*1.4); float h=hash12(c+41.),t=fract(uTemps*(.45+.4*h)+h*7.); vec2 e=f-.5-(vec2(hash12(c+3.),hash12(c+9.))-.5)*.4; float d=length(e),x=d-t*.34; return e/max(d,.02)*sin(x*70.)*exp(-x*x*500.)*(1.-t)*(1.-t)*step(d,.34); }
void sol(inout vec3 alb,inout float met,inout float r,inout vec3 N,inout float eau,vec3 Ng,float haut,int id,out vec2 miroir){
  const mat2 R=mat2(.8,.6,-.6,.8);
  vec2 w=vP.xz+vec2(vP.y*.6,0.),tord=vec2(bruit2(w*.45),bruit2(w*.45+17.3))-.5;
  float G=bruit2((w+tord*9.)*.031+3.),M=bruit2(R*(w+tord*4.)*.093+11.),P=bruit2(R*(w+tord*2.)*.29+5.),F=bruit2((w+tord*.8)*1.7);
  float dessus=smoothstep(.62,.9,Ng.y),mineral=(id==6||id==7||id==0||id==1||id==2||id==3||id==22)?.3:1.;   // rails, laiton, émail : le passage les garde nets
  vec4 S=uRiche>.5?volCiel(vP+vec3(0.,.35,0.)):vec4(.3,0.,.5,0.);
  float pied=smoothstep(.10,.42,length(S.ga))*dessus;                                                 // le ciel ne vient plus que d'un côté : un mur est là
  // teinte et lustre : trois échelles
  float v1=smoothstep(.22,.78,G*.55+M*.45),v2=smoothstep(.3,.7,M*.4+P*.6);
  alb*=mix(.52,1.45,v1)*mix(.8,1.18,v2); alb*=mix(vec3(1.10,1.,.86),vec3(.93,.99,1.07),smoothstep(.3,.7,bruit2(w*.057+31.))); r=clamp(r+(P-.5)*.22+(G-.5)*.18,.05,1.);
  // suie : traînées et flaques noires, dépôt au pied des murs
  float su=clamp(smoothstep(.56,.80,M*.55+P*.30+F*.15)*.8+pied*(.45+.55*P),0.,1.); alb=mix(alb,vec3(.014,.0125,.011),su*.75*mineral); r=mix(r,.82,su*.6*mineral); met*=1.-su*.6*mineral;
  // passage : le milieu des voies est noirci de graisse et poli
  float d=abs(dot(vL.xz,uVoie.xy)+uVoie.z+(M-.5)*.9+(P-.5)*.35)-uVoie.w,use=exp(-d*d)*dessus*(.55+.45*smoothstep(.2,.7,P*.6+G*.4));
  alb*=1.-.38*use; r=mix(r,.24+.2*F,use*.7);
  // nappes de cendre : remplissent d'abord les creux, débordent sur les joints, couchent les facettes
  float plat=dessus*smoothstep(.055,.028,vL.y)*smoothstep(-.09,-.06,vL.y);
  float nap=bruit2((w+tord*3.5)*.19+40.)*.56+P*.22+F*.22+pied*.22-use*.10+(.5-haut)*.22+(G-.5)*.24;
  // et une poussière en taches de 30 cm mord sur les pavés : leur contour n'est plus une ligne
  float pou=bruit2(R*w*3.3),cd=max(smoothstep(.47,.61,nap+(pou-.5)*.14),smoothstep(.44,.76,pou*.7+F*.3)*.55*(1.-.5*use))*plat*mineral;
  vec3 cendre=vec3(.28,.258,.228)*(.8+.4*F);
  if(uRiche>.5&&uTextures>.5){ int c=int(texelFetch(tMat,ivec2(1,29),0).y); vec4 t=texture(tCoul,vec3(R*w*.47,float(c))); cendre=t.rgb*vec3(2.3,2.15,1.95)*(.82+.36*F); }
  alb=mix(alb,cendre*mix(.85,1.25,v1),cd*.92); met*=1.-cd; r=mix(r,.93,cd); N=normalize(mix(N,vec3(0.,1.,0.),cd*.75*dessus));
  // eau : le niveau coupe un champ de creux du monde, les pavés et le grain de la matière dentellent la rive
  float mouille=uMouille/.55,creux=bruit2(R*(w+tord*2.6)*.36+23.)*.66+bruit2((w+tord*.9)*1.15+7.)*.25+F*.09+(haut-.5)*.10-use*.06-pied*.03;
  float e=.375+.11*(smoothstep(.3,.75,G)-.5)+(mouille-1.)*.2-creux,aa=clamp(fwidth(e),.004,.05);
  float fl=smoothstep(-aa,aa,e)*plat*step(.01,mouille),li=smoothstep(-.11,-.004,e)*plat*(1.-fl)*step(.01,mouille);
  alb*=1.-.42*li*(1.-met*.6); r=mix(r,.20+.12*F,li*.85); N=normalize(mix(N,Ng,li*.4));
  float fond=smoothstep(0.,.07,e); alb*=1.-fl*mix(.45,.72,fond); met*=1.-fl; r=mix(r,.03,fl);
  if(fl>0.){ vec2 o=uRiche>.5?rides(w)*.07+(vec2(F,bruit2((w+uTemps*.05)*1.7+9.))-.5)*.012:vec2(0.); N=normalize(mix(N,vec3(o.x,1.,o.y),fl)); }
  eau=max(fl,li*.3); miroir=vec2(fl,uRiche>.5?irradiance(S,vec3(0.,1.,0.)):-1.);   // -1 : qualité légère, la part de ciel vient de eclairer
}
#endif
void main(){
  int id=int(vM.x); vec4 m0=texelFetch(tMat,ivec2(0,id),0),m1=texelFetch(tMat,ivec2(1,id),0),m2=texelFetch(tMat,ivec2(2,id),0),m3=texelFetch(tMat,ivec2(3,id),0);
  vec3 V=normalize(uCam-vP),N=normalize(vN); if(!gl_FrontFacing) N=-N; vec3 Ng=N; float g=grain(gl_FragCoord.xy);
  vec3 alb=m0.rgb; float met=m0.a,r=m1.w,haut=.5,pat=.3,ao=vC.r; float gr=vV.x*17.+vM.y*5.; vec3 q=vL+gr;
  float b1=bruit(q*1.7),b2=bruit(q*7.3),b3=bruit(q*31.);
  // l'atelier borne les UV à ±32 m : au-delà (sol et murs de la Nef II, lointains) la matière filait en traînées ; ces facettes-là sont reprojetées à plat
  vec3 fa=abs(cross(dFdx(vL),dFdy(vL))); vec2 um=vUv; if(vSat>0.) um=fa.y>max(fa.x,fa.z)?vL.xz:fa.x>fa.z?vL.zy:vL.xy;
  if(m3.w>2.5){ // émissifs : 35 braise, 36 lampe, 37 lueur, 38 arc, 39 signal
    float k=vC.a*mix(1.,vV.z,step(.001,vV.z)); vec3 e=m0.rgb*m3.x; if(id==35){ float f=.55+.75*bruit(vec3(vL.xz*9.,uTemps*.7+gr)),h=.35+1.1*bruit(q*23.+uTemps*.2); e*=f*f*h; } if(id==37) e*=.8+.25*b1; o0=vec4(e*k,0.); return; }
  bool tex=m1.y>=0.&&uTextures>.5; vec2 uv=um/m1.x;
#ifdef SOL
  if(Ng.y>.6&&vL.y>-.07) ao=max(ao,.74);                                         // ombre cuite par sommet : sous les pavés elle noircit la cendre en taches à angles droits
#endif
#ifdef ULTRA
  vec2 du1=dFdx(uv)*.72,du2=dFdy(uv)*.72;                                        // un cran plus net que le mipmap : le lissage temporel rattrape
  if(tex&&m3.z<.5&&vZ<18.){ vec3 dp1=dFdx(vP),dp2=dFdy(vP),a=cross(dp2,Ng),b=cross(Ng,dp1),T=normalize(a*du1.x+b*du2.x+vec3(1e-9)),B=normalize(a*du1.y+b*du2.y+vec3(1e-9)); vec3 v=vec3(dot(V,T),dot(V,B),dot(V,Ng));
    const float NP=14.; vec2 pas=-v.xy/max(v.z,.3)*(.028/m1.x)*(1.-smoothstep(10.,18.,vZ))/NP; float prof=0.,h=1.-textureGrad(tNorm,vec3(uv,m1.y),du1,du2).b,avant=h; vec2 u=uv;
    for(int i=0;i<14;i++){ if(prof>=h) break; u+=pas; prof+=1./NP; avant=h-prof+1./NP; h=1.-textureGrad(tNorm,vec3(u,m1.y),du1,du2).b; }
    float apres=h-prof; if(prof>0.) u-=pas*clamp(apres/min(apres-avant,-1e-4),0.,1.); uv=u; }
#endif
  if(tex){
#ifdef ULTRA
    vec4 c=textureGrad(tCoul,vec3(uv,m1.y),du1,du2),n=textureGrad(tNorm,vec3(uv,m1.y),du1,du2);
#else
    vec4 c=texture(tCoul,vec3(uv,m1.y)),n=texture(tNorm,vec3(uv,m1.y));
#endif
    vec2 uv2=um.yx/m1.x*.31+.37; float mel=smoothstep(.35,.75,b1)*m3.z; vec4 c2=texture(tCoul,vec3(uv2,m1.y)); c=mix(c,c2,mel*.7); alb=c.rgb; r=c.a; haut=n.b; pat=n.a; float f=m1.z*(1.-smoothstep(25.,70.,vZ)); N=perturber(N,vP,um,(n.xy*2.-1.)*f); }
  else { r+=(b2-.5)*.2; alb*=.75+.5*b2; pat=b1*b2; }
#ifdef ULTRA
  float pres=1.-smoothstep(2.,7.,vZ);
  if(pres>0.){ float g1=bruit(q*120.),g2=bruit(q*47.+7.); alb*=1.+((g1-.5)*.26+(g2-.5)*.14)*pres; r+=(g2-.5)*.16*pres;
    if(tex){ vec4 dn4=textureGrad(tNorm,vec3(uv*6.3+.31,m1.y),du1*6.3,du2*6.3); N=perturber(N,vP,um,(dn4.xy*2.-1.)*.34*pres); alb*=1.+(dn4.b-.5)*.14*pres; } }
#endif
  if(id<4){ vec3 k=id==0?vec3(1.02,.80,.42):id==1?vec3(.98,.78,.46):id==2?vec3(1.05,.80,.66):vec3(1.,.80,.56); alb*=k; } else if(id==6||id==8||id==10||id==11) alb*=.74; alb*=mix(.80,1.18,b1)*mix(.9,1.1,vM.y); r=clamp(r+(b1-.5)*.12,.05,1.);
  if(id==2){ float v=smoothstep(.52,.85,pat*.6+b1*.5+(1.-ao)*.45+max(Ng.y,0.)*.12); alb=mix(alb,vec3(.10,.22,.175)*(.7+.6*b3),v*.85); met*=1.-v*.9; r=mix(r,.8,v); }
  if(id==27){ vec3 dp1=dFdx(vP),dp2=dFdy(vP); vec2 du1=dFdx(um),du2=dFdy(um); vec3 a=cross(dp2,Ng),b=cross(Ng,dp1),T=normalize(a*du1.x+b*du2.x+vec3(1e-6)),B=normalize(a*du1.y+b*du2.y+vec3(1e-6)); vec3 v=vec3(dot(-V,T),dot(-V,B),dot(V,Ng)); float sal=clamp(.16+.55*smoothstep(.45,.85,b1*.6+b2*.5)+(1.-ao)*.5+.12*b3,0.,.93); vec3 q2=chambre(um,normalize(vec3(v.xy,max(v.z,.06))),vV.x+vM.y); Surf s; s.P=vP; vec3 on=vec3(bruit(q*2.3)-.5,bruit(q*2.3+9.)-.5,0.)*.035; s.N=normalize(Ng+on); s.V=V; s.alb=vec3(.045,.038,.028)*sal; s.F0=vec3(.045); s.r=mix(.05,.55,sal*sal); s.occ=ao; s.emi=0.; float fr=.04+.96*pow(1.-max(dot(Ng,V),0.),5.); o0=vec4(eclairer(s,g,false)+q2*(1.-sal)*(1.-fr)*mix(1.,.55,ao<.5?1.:0.)+q2*sal*.25,1.); return; }
  float w=smoothstep(.40,.72,vC.g*(.62+.75*b2)+ (b3-.5)*.18*step(.01,vC.g)); alb=mix(alb,m2.rgb,w*.9); r=mix(r,m2.a,w*.85); met=mix(met,max(met,.96),w*step(.01,m2.a));
  float suie=clamp(vC.b*.75+vV.y+(1.-ao)*.62+max(Ng.y,0.)*.16-.26-w*.45,0.,1.)*m3.y; suie=smoothstep(.12,.95,suie*(.55+.95*b1)+ (b2-.5)*.22); alb=mix(alb,vec3(.013,.0118,.0105),suie*.88); met*=1.-suie*.75; r=mix(r,.86,suie*.75);
#ifdef SOL
  float eau=0.; vec2 miroir; sol(alb,met,r,N,eau,Ng,haut,id,miroir);
#else
  float hu=vC.a*smoothstep(.35,.65,b1*.6+b2*.4+vC.a*.3); alb*=1.-hu*.45; r=mix(r,.16,hu*.85);
  float eau=0.; if(uMouille>0.){ float plat=smoothstep(.55,.93,Ng.y),flq=smoothstep(.50,.72,bruit(vP*vec3(.32,.1,.32))*.75+bruit(vP*1.3)*.25); eau=plat*uMouille*smoothstep(.62-.55*flq,.30-.30*flq+.02,haut-flq*.35)+uMouille*.35*(1.-plat)*smoothstep(.4,.8,b1); eau=clamp(eau,0.,1.); alb*=1.-eau*.55*(1.-met); r=mix(r,.045+.05*b3*uFroid,eau*.94); N=normalize(mix(N,Ng,eau*.9)); }
#endif
  Surf s; s.P=vP; s.N=N; s.V=V; s.r=clamp(r,.045,1.); vec3 dn=fwidth(N); s.r=min(1.,sqrt(s.r*s.r+min(dot(dn,dn)*.25,.12))); s.alb=alb*(1.-met); s.F0=mix(vec3(mix(.04,.02,eau)),alb,met); s.occ=ao; s.emi=0.;
  #ifdef SOL
  if(miroir.x>0.){ s.F0=mix(s.F0,vec3(.065),miroir.x); gCiel=miroir.x*miroir.y; }
#endif
  #ifdef ULTRA
  vec3 c=eclairer(s,g,eau>.3||s.r<.22||(met>.6&&s.r<.42));
#else
  vec3 c=eclairer(s,g,eau>.35||s.r<.2);
#endif
  if(id==42) c*=.1;
  o0=vec4(c,1.);
}`
export const VERRE_F = COMMUN + ECLAIRAGE + /* glsl */`
in vec3 vP,vN,vL; in vec2 vUv; in vec4 vC; flat in vec3 vM; flat in vec4 vV; in float vZ; uniform sampler2D tMat,tZ; uniform vec2 uT; layout(location=0) out vec4 o0;
void main(){ float zz=texture(tZ,gl_FragCoord.xy*uT).r; if(gl_FragCoord.z>zz) discard; vec3 V=normalize(uCam-vP),N=normalize(vN); if(dot(N,V)<0.) N=-N; int id=int(vM.x); vec3 t=texelFetch(tMat,ivec2(0,id),0).rgb; float g=grain(gl_FragCoord.xy),b=bruit(vL*13.+vV.x*9.),f=pow(1.-max(dot(N,V),0.),5.)*.96+.04; Surf s; s.P=vP; s.N=N; s.V=V; s.alb=vec3(.02,.018,.015)*b; s.F0=vec3(.04); s.r=.06+.10*b; s.occ=1.; s.emi=0.; vec3 c=eclairer(s,g,false); float sal=.05+.10*smoothstep(.45,.8,b)+.12*(1.-vC.r); vec3 em=id==26?t*(.10+.8*vV.z)*.35:vec3(0.); float T=exp(-epaisseur(uCam,vP)); float al=clamp(f*.75+sal+(id==26?.22:0.),0.,1.);
  if(vC.b>.9){ float c1=bruit(vec3(vL.x*8.,vL.y*.9,vL.z*8.)),c2=bruit(vL*1.9+4.),k=smoothstep(.26,.66,c1*.55+c2*.45+(b-.5)*.25);   // verrière (suie > 0,9) : crasse en coulées, le ciel passe brun et inégal, de jour comme de nuit
    float a2=mix(id==26?.66:.52,.93,k); c=c*.5+uHorizon*mix(vec3(.24,.17,.10),vec3(.022,.017,.012),k)*(id==26?vec3(1.15,.82,.5):vec3(1.))*a2; al=a2; }
  c=c*T+em*T+lueurBrume(vP,-V)*(1.-T)*.35; o0=vec4(c,al); }`
export const PLEIN_V = `out vec2 vU; void main(){ vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.); vU=p*.5+.5; gl_Position=vec4(p,0.,1.); }`
export const BRUME_F = COMMUN + /* glsl */`
in vec2 vU; uniform sampler2D tZ; uniform mat4 uInv; uniform int uPas; uniform float uLoin; layout(location=0) out vec4 o0;
uniform vec4 uLp[${NB_LAMPES}],uLc[${NB_LAMPES}],uLd[${NB_LAMPES}]; uniform int uNbL; uniform float uFumeeAlb;
#ifdef ULTRA
uniform sampler2DShadow tOmbre; uniform mat4 uOm[${NB_OMBRES}]; uniform float uOl[${NB_LAMPES}]; uniform vec4 uAt;
#endif
void main(){ float z=texture(tZ,vU).r; vec4 h=uInv*vec4(vU*2.-1.,z*2.-1.,1.); vec3 P=h.xyz/h.w,D=P-uCam; float L=length(D); D/=L; bool fond=z>=1.; L=fond?uLoin:min(L,uLoin); float g=grain(gl_FragCoord.xy); vec3 S=vec3(0.); float T=1.,t0=0.; float n=float(uPas);
  for(int i=0;i<uPas;i++){ float u=(float(i)+1.)/n,t1=L*u*u*(.35+.65*u)/(1.)*1.; t1=L*mix(u*u,u,.25); float dt=t1-t0,t=t0+dt*g; vec3 p=uCam+D*t; float ro=densite(p.y); ro*=mix(1.,.30+1.4*bruit(p*vec3(.11,.17,.11)+vec3(uTemps*.09,-uTemps*.05,uTemps*.04)),uBrume.w); ro*=.35+.65*smoothstep(1.,16.,t); vec3 mo=moyennes(p),l=mo.x*uCiel*vec3(.90,1.,1.14)+mo.y*uAmbre*.34+mo.z*uFeu*.58;
    for(int k=0;k<uNbL;k++){ vec3 e=uLp[k].xyz-p; float d2=dot(e,e),dl=sqrt(d2),po=uLp[k].w; if(dl<po){ float w=uLc[k].a<0.?1.:.5*smoothstep(8.,1.,dl); if(uLd[k].w>-.99) w*=smoothstep(uLd[k].w-.06,mix(uLd[k].w,1.,.4),dot(-e,uLd[k].xyz)/dl); float co=dot(D,e)/max(dl,1e-3); w*=mix(1.,.84/pow(1.16-.8*co,1.5),.75);      // l'air diffuse vers l'avant : la source perce, son dos s'efface
#ifdef ULTRA
      int s=int(uOl[k]); if(s>=0){ vec4 q=uOm[s]*vec4(p,1.); if(q.w>0.){ vec3 v=q.xyz/q.w*.5+.5; if(all(greaterThan(v.xy,vec2(.003)))&&all(lessThan(v.xy,vec2(.997)))&&v.z<1.) w*=1.6*texture(tOmbre,vec3((vec2(mod(float(s),uAt.x),floor(float(s)/uAt.x))+v.xy)/uAt.xy,v.z-.001)); } }
#endif
      l+=uLc[k].rgb/max(d2,.12)*.0796*(1.-dl/po)*w; } }
    float a=exp(-ro*dt); S+=T*l*uFumeeAlb*(1.-a); T*=a; t0=t1; if(T<.004) break; }
  if(fond) T*=1.; o0=vec4(S,T); }`
export const COMPOSE_F = COMMUN + /* glsl */`
in vec2 vU; uniform sampler2D tC,tZ,tB,tA; uniform vec2 uTb; uniform mat4 uInv; uniform float uOcc; layout(location=0) out vec4 o0;
float lin(float z){ return 1./max(1.-z,1e-6); }
void main(){ vec4 c=texture(tC,vU); float z=texture(tZ,vU).r; vec4 h=uInv*vec4(vU*2.-1.,1.,1.); vec3 D=normalize(h.xyz/h.w-uCam); if(z>=1.) c=vec4(ciel(D),0.);
  float ref=lin(z),w=0.; vec4 b=vec4(0.); float a=0.; for(int y=0;y<2;y++) for(int x=0;x<2;x++){ vec2 u=(floor(vU/uTb-.5)+vec2(x,y)+.5)*uTb; float d=lin(texture(tZ,u).r),k=1./(.02+abs(d-ref)/ref); vec2 f=1.-abs(vU-u)/uTb; k*=max(f.x*f.y,.02); b+=texture(tB,u)*k; a+=texture(tA,u).r*k; w+=k; } b/=w; a/=w;
  #ifdef ULTRA
  a=texture(tA,vU).r;
#endif
  float occ=mix(1.,a,uOcc*c.a); vec3 k=c.rgb*mix(vec3(occ),vec3(1.),0.); o0=vec4(k*b.a+b.rgb,1.); }`
export const AO_F = COMMUN + /* glsl */`
in vec2 vU; uniform sampler2D tZ; uniform mat4 uInv,uVueI; uniform vec2 uT; uniform float uFoc; layout(location=0) out vec4 o0;
vec3 pos(vec2 u){ vec4 h=uInv*vec4(u*2.-1.,texture(tZ,u).r*2.-1.,1.); return h.xyz/h.w; }
#ifndef ULTRA
void main(){ float z=texture(tZ,vU).r; if(z>=1.){ o0=vec4(1.); return; } vec3 P=pos(vU),a=pos(vU+vec2(uT.x,0.))-P,b=P-pos(vU-vec2(uT.x,0.)),c=pos(vU+vec2(0.,uT.y))-P,d=P-pos(vU-vec2(0.,uT.y)); vec3 N=normalize(cross(dot(a,a)<dot(b,b)?a:b,dot(c,c)<dot(d,d)?c:d)); float D=distance(P,uCam),ray=min(.55*uFoc/D,.16),g=grain(gl_FragCoord.xy)*6.2831853,o=0.;
  for(int i=0;i<10;i++){ float t=g+float(i)*2.3999632,r=ray*sqrt((float(i)+.6)/10.); vec2 u=vU+vec2(cos(t),sin(t)*uT.y/uT.x)*r; vec3 v=pos(u)-P; float l=length(v); o+=max(dot(v,N)/l-.12,0.)*smoothstep(1.1,.25,l); } o0=vec4(clamp(1.-o*.26,0.,1.)); }
#else
// deux portées : le contact (pieds, boulons, plinthes) et le creux (sous les passerelles, entre les machines)
void main(){ float z=texture(tZ,vU).r; if(z>=1.){ o0=vec4(1.); return; } vec3 P=pos(vU),a=pos(vU+vec2(uT.x,0.))-P,b=P-pos(vU-vec2(uT.x,0.)),c=pos(vU+vec2(0.,uT.y))-P,d=P-pos(vU-vec2(0.,uT.y)); vec3 N=normalize(cross(dot(a,a)<dot(b,b)?a:b,dot(c,c)<dot(d,d)?c:d)); float D=distance(P,uCam),g=grain(gl_FragCoord.xy),o1=0.,o2=0.,r1=min(.20*uFoc/D,.07),r2=min(.9*uFoc/D,.17);
  for(int i=0;i<20;i++){ bool court=i<8; float t=g*6.2831853+float(i)*2.3999632,r=(court?r1:r2)*sqrt((float(court?i:i-8)+g*.5+.35)/(court?8.:12.)); vec2 u=vU+vec2(cos(t),sin(t)*uT.y/uT.x)*r; vec3 v=pos(u)-P; float l=length(v),k=max(dot(v,N)/max(l,1e-4)-.09,0.); if(court) o1+=k*smoothstep(.45,.08,l); else o2+=k*smoothstep(1.5,.4,l); }
  o0=vec4(clamp(1.-o1*.19,0.,1.)*clamp(1.-o2*.15,0.,1.)); }
#endif`
export const TAA_F = COMMUN + /* glsl */`
in vec2 vU; uniform sampler2D tC,tH,tZ,tPrecZ; uniform mat4 uInv,uPrec; uniform vec2 uT,uPF; uniform float uMin; layout(location=0) out vec4 o0;
vec3 y(vec3 c){ c=c/(1.+max(c.r,max(c.g,c.b))); return vec3(dot(c,vec3(.25,.5,.25)),dot(c,vec3(.5,0.,-.5)),dot(c,vec3(-.25,.5,-.25))); }
vec3 iy(vec3 c){ vec3 r=vec3(c.x+c.y-c.z,c.x+c.z,c.x-c.y-c.z); r=max(r,0.); return r/max(1.-max(r.r,max(r.g,r.b)),1e-3); }
#ifdef ULTRA
// historique relu en Catmull-Rom (cinq lectures) : il ne s'amollit pas à chaque image en marchant
vec3 hist(vec2 u){ vec2 p=u/uT-.5,i=floor(p),f=p-i,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w12=w1+w2,c=(i+.5+w2/w12)*uT,a=(i-.5)*uT,b=(i+2.5)*uT;
  float k0=w12.x*w0.y,k1=w0.x*w12.y,k2=w12.x*w12.y,k3=w3.x*w12.y,k4=w12.x*w3.y; return max((texture(tH,vec2(c.x,a.y)).rgb*k0+texture(tH,vec2(a.x,c.y)).rgb*k1+texture(tH,c).rgb*k2+texture(tH,vec2(b.x,c.y)).rgb*k3+texture(tH,vec2(c.x,b.y)).rgb*k4)/(k0+k1+k2+k3+k4),0.); }
#else
vec3 hist(vec2 u){ return texture(tH,u).rgb; }
#endif
void main(){ vec3 c=y(texture(tC,vU).rgb),m=vec3(0.),m2=vec3(0.); float zm=1.; for(int j=-1;j<=1;j++) for(int i=-1;i<=1;i++){ vec2 u=vU+vec2(i,j)*uT; vec3 k=y(texture(tC,u).rgb); m+=k; m2+=k*k; zm=min(zm,texture(tZ,u).r); } m/=9.; m2=sqrt(max(m2/9.-m*m,0.)); vec4 h=uInv*vec4(vU*2.-1.,zm*2.-1.,1.),p=uPrec*vec4(h.xyz/h.w,1.); vec2 u=p.xy/p.w*.5+.5; bool hors=any(lessThan(u,vec2(0.)))||any(greaterThan(u,vec2(1.)))||p.w<=0.;
  float v=clamp(length((u-vU)/uT)*.25,0.,1.);                                   // 0 : immobile à l'écran
  vec3 a=y(hist(u)),e=m2*mix(1.7,1.05,v)+1e-4,d=a-m,q=abs(d/e); a=m+d/max(1.,max(q.x,max(q.y,q.z)));      // rabattu vers la moyenne, pas tronqué
  float k=mix(.065,.22,v);
  float zp=textureLod(tPrecZ,u,0.).r; zp=uPF.x*uPF.y/(uPF.y-zp*(uPF.y-uPF.x)); k=mix(k,.6,smoothstep(.05,.14,(p.w-zp)/p.w)*step(.3,v*4.));      // ce qui était devant s'est écarté : pas de traînée
  k=hors?1.:max(k,uMin); o0=vec4(iy(mix(a,c,k)),1.); }`
export const REDUIRE_F = `precision highp float; in vec2 vU; uniform sampler2D tC; uniform vec2 uT; uniform float uSeuil; out vec4 o0; void main(){ vec3 c=vec3(0.); for(int j=0;j<2;j++) for(int i=0;i<2;i++){ vec3 k=texture(tC,vU+(vec2(i,j)-.5)*uT*2.).rgb; float l=max(k.r,max(k.g,k.b)); if(uSeuil>0.){ k*=smoothstep(uSeuil*.6,uSeuil*1.8,l); k/=1.+l*.04; } c+=k; } o0=vec4(c*.25,1.); }`
export const AGRANDIR_F = `precision highp float; in vec2 vU; uniform sampler2D tC,tD; uniform vec2 uT; uniform float uK; out vec4 o0; void main(){ vec3 c=texture(tC,vU).rgb*4.; c+=(texture(tC,vU+vec2(uT.x,0.)).rgb+texture(tC,vU-vec2(uT.x,0.)).rgb+texture(tC,vU+vec2(0.,uT.y)).rgb+texture(tC,vU-vec2(0.,uT.y)).rgb)*2.; c+=texture(tC,vU+uT).rgb+texture(tC,vU-uT).rgb+texture(tC,vU+vec2(uT.x,-uT.y)).rgb+texture(tC,vU+vec2(-uT.x,uT.y)).rgb; o0=vec4(texture(tD,vU).rgb+c/16.*uK,1.); }`
export const FINAL_F = COMMUN + /* glsl */`
in vec2 vU; uniform sampler2D tC,tB; uniform vec2 uT; uniform float uExpo,uHalo,uGrainF,uVoile,uBande; uniform vec4 uBalance; uniform vec3 uAdapt; layout(location=0) out vec4 o0;
vec3 agx(vec3 c){ mat3 A=mat3(.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104); c=A*max(c,1e-10); c=clamp((log2(c)+12.47393)/(4.026069+12.47393),0.,1.); vec3 x2=c*c,x4=x2*x2; return 15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232; }
vec3 agxI(vec3 c){ mat3 A=mat3(1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116); return A*c; }
void main(){ vec2 e=vU-.5; vec3 c=texture(tC,vU).rgb;
#ifndef ULTRA
  vec3 n=(texture(tC,vU+vec2(uT.x,0.)).rgb+texture(tC,vU-vec2(uT.x,0.)).rgb+texture(tC,vU+vec2(0.,uT.y)).rgb+texture(tC,vU-vec2(0.,uT.y)).rgb)*.25; c=max(c+(c-n)*.22,0.);
#endif
  c=mix(c,texture(tB,vU).rgb,uHalo); c*=uExpo*(1.-dot(e,e)*.75)*uBalance.rgb*uAdapt;
  c=agx(c); float l=dot(c,vec3(.2126,.7152,.0722)); c=l+(c-l)*1.24; c=mix(c,c*c*(3.-2.*c),.18); c=pow(max(c,0.),vec3(uBalance.w))*pow(.5,1.12-uBalance.w); c=mix(c,c*vec3(.93,.99,1.08),smoothstep(.45,.0,l)*.6); c+=.022*(1.-smoothstep(0.,.45,c)); c=agxI(c); c=pow(max(c,0.),vec3(2.2)); c=mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c)); c+=(hash12(gl_FragCoord.xy+uGerme.xy*61.)-.5)*uGrainF; c*=1.-uVoile; if(uBande>0.&&(vU.y<uBande||vU.y>1.-uBande)) c=vec3(0.); o0=vec4(c,1.); }`
// agrandissement qui suit les arêtes : douze lectures, noyau étroit en travers du bord et allongé le long, borné aux quatre voisins
export const EASU_F = `precision highp float; in vec2 vU; uniform sampler2D tC; uniform vec2 uTaille; out vec4 o0;
float lu(vec3 c){ return c.g+.5*(c.r+c.b); }
void main(){ vec2 p=vU*uTaille-.5,i=floor(p),f=p-i; ivec2 I=ivec2(i),M=ivec2(uTaille)-1;
  const ivec2 D[12]=ivec2[12](ivec2(0,0),ivec2(1,0),ivec2(0,1),ivec2(1,1),ivec2(0,-1),ivec2(1,-1),ivec2(-1,0),ivec2(-1,1),ivec2(2,0),ivec2(2,1),ivec2(0,2),ivec2(1,2));
  vec3 C[12]; float L[12]; for(int k=0;k<12;k++){ C[k]=texelFetch(tC,clamp(I+D[k],ivec2(0),M),0).rgb; L[k]=lu(C[k]); }
  vec2 g=vec2(L[1]-L[6],L[2]-L[4])*(1.-f.x)*(1.-f.y)+vec2(L[8]-L[0],L[3]-L[5])*f.x*(1.-f.y)+vec2(L[3]-L[7],L[10]-L[0])*(1.-f.x)*f.y+vec2(L[9]-L[2],L[11]-L[1])*f.x*f.y;
  vec3 mn=min(min(C[0],C[1]),min(C[2],C[3])),mx=max(max(C[0],C[1]),max(C[2],C[3])); float gl=length(g),a=clamp(gl/max(2.*(lu(mx)-lu(mn)),.03),0.,1.); vec2 n=gl>1e-5?g/gl:vec2(1.,0.);
  vec3 s=vec3(0.); float w=0.; for(int k=0;k<12;k++){ vec2 o=vec2(D[k])-f; vec2 q=vec2(dot(o,n)*(1.+.35*a),dot(o,vec2(-n.y,n.x))*(1.-.45*a)); float d2=min(dot(q,q),4.),b=.4*d2-1.,c=.25*d2-1.,k2=(1.5625*b*b-.5625)*c*c; s+=C[k]*k2; w+=k2; }
  o0=vec4(clamp(s/w,mn,mx),1.); }`
// netteté adaptée au contraste (les arêtes déjà franches ne prennent pas de liseré), puis le grain
export const NET_F = COMMUN + `in vec2 vU; uniform sampler2D tC; uniform vec2 uT; uniform float uNet,uGrainF; layout(location=0) out vec4 o0;
void main(){ vec3 c=texture(tC,vU).rgb,a=texture(tC,vU+vec2(uT.x,0.)).rgb,b=texture(tC,vU-vec2(uT.x,0.)).rgb,d=texture(tC,vU+vec2(0.,uT.y)).rgb,e=texture(tC,vU-vec2(0.,uT.y)).rgb;
  vec3 mn=min(c,min(min(a,b),min(d,e))),mx=max(c,max(max(a,b),max(d,e))),am=sqrt(clamp(min(mn,1.-mx)/max(mx,vec3(1e-3)),0.,1.)); float w=-dot(am,vec3(.3,.6,.1))*uNet*.25;
  vec3 r=clamp((c+(a+b+d+e)*w)/(1.+4.*w),mn,mx); if(r.r+r.g+r.b>0.) r+=(hash12(gl_FragCoord.xy+uGerme.xy*61.)-.5)*uGrainF; o0=vec4(r,1.); }`
