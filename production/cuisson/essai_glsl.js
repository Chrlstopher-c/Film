// Execute lecture.glsl dans Chromium (WebGL2) sur des points donnes et rend les valeurs en JSON.
// Appele par essai.py : node essai_glsl.js points.json
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const fiche = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const lire = (f) => fs.readFileSync(path.join(fiche.dossier, f));
  const vol = JSON.parse(lire('volumes.json'));
  const donnees = {
    vol,
    points: fiche.points,
    glsl: fs.readFileSync(path.join(__dirname, 'lecture.glsl'), 'utf8'),
    ciel: lire('ciel.bin').toString('base64'),
    lampes: lire('lampes.bin').toString('base64'),
    portee: lire('portee.bin').toString('base64'),
  };
  const nav = await chromium.launch({
    args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'],
  });
  const page = await nav.newPage();
  const res = await page.evaluate(({ vol, points, glsl, ciel, lampes, portee }) => {
    const gl = document.createElement('canvas').getContext('webgl2');
    if (!gl.getExtension('EXT_color_buffer_float')) throw new Error('pas de cible flottante');
    const [nx, ny, nz] = vol.dims;
    const octets = (b) => Uint8Array.from(atob(b), (c) => c.charCodeAt(0));
    const texture = (unite, b, profondeur, filtre) => {
      const t = gl.createTexture();
      gl.activeTexture(gl.TEXTURE0 + unite);
      gl.bindTexture(gl.TEXTURE_3D, t);
      gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
      gl.texImage3D(gl.TEXTURE_3D, 0, gl.RGBA8, nx, ny, profondeur, 0, gl.RGBA, gl.UNSIGNED_BYTE, octets(b));
      for (const p of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_3D, p, filtre);
      for (const p of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T, gl.TEXTURE_WRAP_R]) gl.texParameteri(gl.TEXTURE_3D, p, gl.CLAMP_TO_EDGE);
    };
    texture(0, ciel, nz, gl.LINEAR);
    texture(1, lampes, nz, gl.LINEAR);
    texture(2, portee, 2 * nz, gl.NEAREST);

    const compiler = (type, source) => {
      const s = gl.createShader(type);
      gl.shaderSource(s, source);
      gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
      return s;
    };
    const prog = gl.createProgram();
    gl.attachShader(prog, compiler(gl.VERTEX_SHADER,
      '#version 300 es\nvoid main(){ gl_Position = vec4(float((gl_VertexID<<1)&2)*2.0-1.0, float(gl_VertexID&2)*2.0-1.0, 0.0, 1.0); }'));
    gl.attachShader(prog, compiler(gl.FRAGMENT_SHADER, `#version 300 es
precision highp float;
precision highp int;
${glsl}
uniform sampler3D volume, portee;
uniform float amax;
uniform vec3 pos, n;
uniform int mode;
out vec4 couleur;
void main() {
  float e = mode == 0 ? lireVolume(volume, amax, pos, n)
          : mode == 1 ? lireVolumePrecis(volume, amax, pos, n)
          : lireVolumeMur(volume, portee, amax, pos, n);
  couleur = vec4(e, 0.0, 0.0, 1.0);
}`));
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
    gl.useProgram(prog);
    const u = (nom) => gl.getUniformLocation(prog, nom);
    gl.uniform3fv(u('volOrigine'), vol.origine);
    gl.uniform3fv(u('volDims'), vol.dims);
    gl.uniform1f(u('volCellule'), vol.cellule);
    gl.uniform1i(u('portee'), 2);

    const cible = gl.createTexture();
    gl.activeTexture(gl.TEXTURE3);
    gl.bindTexture(gl.TEXTURE_2D, cible);
    gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA32F, 1, 1);
    gl.bindFramebuffer(gl.FRAMEBUFFER, gl.createFramebuffer());
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, cible, 0);
    gl.viewport(0, 0, 1, 1);

    const sortie = {};
    const px = new Float32Array(4);
    [['ciel', 0, vol.max_ciel], ['lampes', 1, vol.max_lampes]].forEach(([nom, unite, amax]) => {
      gl.uniform1i(u('volume'), unite);
      gl.uniform1f(u('amax'), amax);
      sortie[nom] = {};
      ['lireVolume', 'lireVolumePrecis', 'lireVolumeMur'].forEach((f, mode) => {
        gl.uniform1i(u('mode'), mode);
        sortie[nom][f] = points.map(([p, n]) => {
          gl.uniform3fv(u('pos'), p);
          gl.uniform3fv(u('n'), n);
          gl.drawArrays(gl.TRIANGLES, 0, 3);
          gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.FLOAT, px);
          return px[0];
        });
      });
    });
    const err = gl.getError();
    if (err) throw new Error('erreur GL ' + err);
    return sortie;
  }, donnees);
  await nav.close();
  process.stdout.write(JSON.stringify(res));
})().catch((e) => { console.error(e.message); process.exit(1); });
