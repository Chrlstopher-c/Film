// Assemble jeu/src/son en un seul script classique (window.SonModule), pour les essais et la page d'écoute.
import { readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execSync } from 'node:child_process';

const ici = dirname(fileURLToPath(import.meta.url));
const sources = join(ici, '../../src/son');
const exige = createRequire(import.meta.url);
const local = join(ici, '../../node_modules/typescript');
const ts = exige(existsSync(local) ? local : join(execSync('npm root -g').toString().trim(), 'typescript'));

export function construire() {
  let code = '(function () {\n"use strict";\nconst M = {};\n';
  for (const f of readdirSync(sources).filter((n) => n.endsWith('.ts')).sort()) {
    const js = ts.transpileModule(readFileSync(join(sources, f), 'utf8'), { compilerOptions: { target: ts.ScriptTarget.ES2022, module: ts.ModuleKind.CommonJS } }).outputText;
    code += `M['./${f.slice(0, -3)}'] = (module, exports, require) => {\n${js}\n};\n`;
  }
  code += `const cache = {};
function require(n) {
  if (!cache[n]) { const module = { exports: {} }; cache[n] = module; M[n](module, module.exports, require); }
  return cache[n].exports;
}
globalThis.SonModule = require('./index');
})();\n`;
  const sortie = join(ici, 'son.bundle.js');
  writeFileSync(sortie, code);
  return sortie;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) console.log(construire());
