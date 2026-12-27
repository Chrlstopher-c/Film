// construit le jeu puis regroupe pièces et volumes de lumière en quelques paquets (les textures restent des images), lus par un petit relais de fetch
import path from 'node:path'; import fs from 'node:fs'
const J=path.join(import.meta.dirname,'..'), D=process.argv[2]; const { build } = await import(J+'/node_modules/vite/dist/node/index.js')
await build({ root:J, configFile:false, logLevel:'warn', base:'./', build:{ outDir:D, emptyOutDir:true, target:'es2022', assetsInlineLimit:0, chunkSizeWarningLimit:4000, rollupOptions:{ input:{ index:J+'/index.html' }, output:{ codeSplitting:false, entryFileNames:'assets/jeu.js', assetFileNames:'assets/jeu[extname]' } } } })
const F=[]; for(const d of ['volumes','pieces']) for(const f of fs.readdirSync(path.join(D,d)).sort()) F.push(d+'/'+f)
const X={}; let n=0, L=[], t=0; const fermer=()=>{ if(L.length){ fs.writeFileSync(path.join(D,`monde-${n}.bin`),Buffer.concat(L)); n++; L=[]; t=0 } }
for(const f of F){ const b=fs.readFileSync(path.join(D,f)); if(t+b.length>9e6) fermer(); X[f]=[n,t,b.length]; L.push(b); t+=b.length } fermer()
for(const d of ['volumes','pieces']) fs.rmSync(path.join(D,d),{recursive:true})
fs.writeFileSync(path.join(D,'polices','LICENCES.txt'),fs.readdirSync(path.join(D,'polices')).filter(f=>f.endsWith('.txt')).map(f=>`== ${f} ==\n`+fs.readFileSync(path.join(D,'polices',f),'utf8')).join('\n\n')); for(const f of fs.readdirSync(path.join(D,'polices'))) if(f.endsWith('.txt')&&f!=='LICENCES.txt') fs.rmSync(path.join(D,'polices',f))
const relais=`<script>{const X=${JSON.stringify(X)},P={},f0=window.fetch.bind(window),type={json:'application/json'};
// chaque fichier du monde est une tranche d'un paquet ; un fichier absent répond 404 sans aller sur le réseau
window.fetch=async(u,o)=>{const c=typeof u==='string'?u.replace(/^\\.\\//,'').split('?')[0]:'';if(!/^(pieces|volumes)\\//.test(c))return f0(u,o);const x=X[c];if(!x)return new Response('',{status:404});const b=await(P[x[0]]??=f0('./monde-'+x[0]+'.bin').then(r=>{if(!r.ok)throw new Error('paquet '+x[0]+' : '+r.status);return r.blob()}));return new Response(b.slice(x[1],x[1]+x[2],type[c.split('.').pop()]??'application/octet-stream'))}}</script>`
const h=path.join(D,'index.html'); fs.writeFileSync(h,fs.readFileSync(h,'utf8').replace('<script type="module"',relais+'\n<script type="module"'))
const v=d=>fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?v(path.join(d,e.name)):[[path.relative(D,path.join(d,e.name)),fs.statSync(path.join(d,e.name)).size]]); console.log(v(D).map(x=>x.join(' ')).join('\n'))
