// Lecture des volumes de lumiere produits par cuisson.c (WebGL2 / GLSL ES 3.00).
// Textures 3D RGBA8 : largeur = nx, hauteur = ny, profondeur = nz, filtrage lineaire,
// bord serre (clamp), sans mipmap, sans conversion de couleur.
// volOrigine = volumes.json.origine (coin minimal), volDims = dims, volCellule = cellule.
precision highp sampler3D;

uniform vec3 volOrigine;
uniform vec3 volDims;
uniform float volCellule;

// Reconstruction de Geomerics. A : moyenne spherique ; D = A * d ; n : normale unitaire.
// Retourne E/pi : la luminance d'une surface blanche (a multiplier par l'albedo).
float geomerics(float A, vec3 D, vec3 n) {
  if (A <= 0.0) return 0.0;
  float ld = length(D);
  float m = min(ld / A, 1.0);
  vec3 dhat = ld > 1e-12 ? D / ld : vec3(0.0);
  float q = clamp(0.5 * (1.0 + dot(dhat, n)), 0.0, 1.0);
  float a = (1.0 - m) / (1.0 + m);
  float p = 1.0 + 2.0 * m;
  return A * (a + (1.0 - a) * (p + 1.0) * pow(q, p));
}

// Version rapide : un seul echantillon filtre, pris a une demi-cellule hors de la face.
// amax = max_ciel (ciel.bin, resultat a multiplier par la luminance du ciel)
// ou max_lampes (lampes.bin, resultat en cd/m2). pos et n en coordonnees du monde.
float lireVolume(sampler3D vol, float amax, vec3 pos, vec3 n) {
  vec3 uvw = (pos + n * (0.5 * volCellule) - volOrigine) / (volDims * volCellule);
  vec4 t = texture(vol, uvw);
  float A = t.r * t.r * amax;
  vec3 d = t.gba * 2.0 - 1.0;
  return geomerics(A, A * d, n);
}

// Version precise (8 texelFetch) : ignore les cellules situees derriere le plan de la face.
// A employer pour les parois plus minces qu'une cellule.
float lireVolumePrecis(sampler3D vol, float amax, vec3 pos, vec3 n) {
  vec3 g = (pos + n * (0.5 * volCellule) - volOrigine) / volCellule - 0.5;
  g = clamp(g, vec3(0.0), volDims - 1.0);
  vec3 b = min(floor(g), max(volDims - 2.0, 0.0));
  vec3 f = g - b;
  float A = 0.0;
  vec3 D = vec3(0.0);
  float total = 0.0;
  for (int m = 0; m < 8; m++) {
    vec3 o = vec3(float(m & 1), float((m >> 1) & 1), float((m >> 2) & 1));
    vec3 c = min(b + o, volDims - 1.0);
    vec3 centre = volOrigine + (c + 0.5) * volCellule;
    if (dot(centre - pos, n) <= 0.0) continue;
    vec3 w3 = mix(1.0 - f, f, o);
    float w = w3.x * w3.y * w3.z;
    vec4 t = texelFetch(vol, ivec3(c), 0);
    float a = t.r * t.r * amax;
    A += w * a;
    D += w * a * (t.gba * 2.0 - 1.0);
    total += w;
  }
  if (total <= 1e-6) return 0.0;
  return geomerics(A / total, D / total, n);
}

// Pour le brouillard, la vapeur, les particules (pas de normale) : la moyenne A.
float lireAmbiance(sampler3D vol, float amax, vec3 pos) {
  float r = texture(vol, (pos - volOrigine) / (volDims * volCellule)).r;
  return r * r * amax;
}
