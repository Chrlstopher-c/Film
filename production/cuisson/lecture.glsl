// Lecture des volumes de lumiere produits par cuisson.c (WebGL2 / GLSL ES 3.00).
// Textures 3D RGBA8 : largeur = nx, hauteur = ny, profondeur = nz, filtrage lineaire,
// bord serre (clamp), sans mipmap, sans conversion de couleur.
// volOrigine = volumes.json.origine (coin minimal), volDims = dims, volCellule = cellule.
// portee.bin (pour lireVolumeMur) : meme reglage, filtrage NEAREST, profondeur 2 * nz
// (nz <= moitie de MAX_3D_TEXTURE_SIZE).
//
// Quelle fonction : lireVolumeMur pour les surfaces des interieurs et au pied des murs ;
// lireVolume ailleurs (dehors degage, petits objets, creatures), 1 echantillon.
// Le decalage d'une demi-cellule selon n est DEJA dans les fonctions : passer pos tel quel.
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
// Fuit derriere une paroi de moins d'une cellule et au pied d'une paroi de moins d'une cellule et demie.
// amax = max_ciel (ciel.bin, resultat a multiplier par la luminance du ciel)
// ou max_lampes (lampes.bin, resultat en cd/m2). pos et n en coordonnees du monde.
float lireVolume(sampler3D vol, float amax, vec3 pos, vec3 n) {
  vec3 uvw = (pos + n * (0.5 * volCellule) - volOrigine) / (volDims * volCellule);
  vec4 t = texture(vol, uvw);
  float A = t.r * t.r * amax;
  vec3 d = t.gba * 2.0 - 1.0;
  return geomerics(A, A * d, n);
}

// Ignore les cellules situees derriere le plan de la face (8 texelFetch). Ne protege QUE la face
// de la paroi elle-meme : un sol ou un mur en retour au pied d'une paroi mince fuit encore.
// Sans portee.bin seulement ; sinon preferer lireVolumeMur.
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

// Version sans fuite (8 cellules, 24 texelFetch) : surfaces des interieurs et au pied des murs.
// portee = portee.bin en texture 3D RGBA8 nx x ny x (2 * nz), filtre NEAREST, sans conversion.
// Chaque cellule n'est retenue que si le point lu est du meme cote des parois qu'elle, axe par axe.
float lireVolumeMur(sampler3D vol, sampler3D portee, float amax, vec3 pos, vec3 n) {
  vec3 g = (pos + n * (0.5 * volCellule) - volOrigine) / volCellule - 0.5;
  g = clamp(g, vec3(0.0), volDims - 1.0);
  vec3 b = min(floor(g), max(volDims - 2.0, 0.0));
  vec3 f = g - b;
  // point teste : tout contre la face (en cellules, repere des centres)
  vec3 q = (pos + n * (0.05 * volCellule) - volOrigine) / volCellule - 0.5;
  float A = 0.0;
  vec3 D = vec3(0.0);
  float total = 0.0;
  for (int m = 0; m < 8; m++) {
    vec3 o = vec3(float(m & 1), float((m >> 1) & 1), float((m >> 2) & 1));
    vec3 c = min(b + o, volDims - 1.0);
    ivec3 ic = ivec3(c);
    vec4 xy = texelFetch(portee, ic, 0) * 255.0;
    vec2 z = texelFetch(portee, ic + ivec3(0, 0, int(volDims.z)), 0).rg * 255.0;
    vec3 bas = vec3(xy.r, xy.b, z.r), haut = vec3(xy.g, xy.a, z.g);
    // borne en cellules depuis le centre ; 255 = libre
    bas = mix((bas - 96.0) / 64.0, vec3(1e4), step(vec3(254.5), bas));
    haut = mix((haut - 96.0) / 64.0, vec3(1e4), step(vec3(254.5), haut));
    vec3 d = q - c;
    vec3 vu = clamp(1.0 - max(d - haut, -d - bas) / 0.04, 0.0, 1.0);
    vec3 w3 = mix(1.0 - f, f, o);
    float w = w3.x * w3.y * w3.z * vu.x * vu.y * vu.z;
    if (w <= 0.0) continue;
    vec4 t = texelFetch(vol, ic, 0);
    float a = t.r * t.r * amax;
    A += w * a;
    D += w * a * (t.gba * 2.0 - 1.0);
    total += w;
  }
  // aucune cellule du bon cote (recoin plus petit qu'une cellule) : repli sur le test du plan
  if (total <= 1e-6) return lireVolumePrecis(vol, amax, pos, n);
  return geomerics(A / total, D / total, n);
}

// Pour le brouillard, la vapeur, les particules (pas de normale) : la moyenne A.
float lireAmbiance(sampler3D vol, float amax, vec3 pos) {
  float r = texture(vol, (pos - volOrigine) / (volDims * volCellule)).r;
  return r * r * amax;
}
