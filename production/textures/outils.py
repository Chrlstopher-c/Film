"""Boite a outils des textures : bruits periodiques, cellules, traits, normales, couleur.

Tout est calcule sur un tore : ce qui sort par un bord rentre par l'autre.
Convention d'image : ligne 0 en haut (v = 1 en jeu).
"""
import json
import os

import numpy as np
from scipy import ndimage
from PIL import Image, ImageDraw

N = 1024
F32 = np.float32

# Le jeu lit la taille de repetition dans la table de l'atelier : on construit aux memes cotes.
_TABLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "atelier", "matieres.json")
try:
    with open(_TABLE, encoding="utf-8") as _f:
        TAILLES = {m["nom"]: float(m["taille_m"]) for m in json.load(_f) if m.get("texture")}
except OSError:
    TAILLES = {}


def taille_de(nom, defaut):
    return TAILLES.get(nom, defaut)


def alea(graine):
    return np.random.default_rng(graine)


def grille():
    """Coordonnees en pixels (x vers la droite, y vers le bas)."""
    y, x = np.mgrid[0:N, 0:N].astype(F32)
    return x, y


# ---------------------------------------------------------------- bruits

def bruit(graine, beta=2.0, kmin=3.0, kmax=400.0, etire=(1.0, 1.0)):
    """Bruit spectral periodique, moyenne 0, ecart type 1.

    kmin / kmax en cycles par tuile. etire = (ax, ay) : ax > 1 allonge les
    formes le long de x, ay > 1 le long de y.
    """
    blanc = alea(graine).standard_normal((N, N)).astype(F32)
    f = np.fft.rfft2(blanc)
    ky = np.fft.fftfreq(N)[:, None] * N
    kx = np.fft.rfftfreq(N)[None, :] * N
    k = np.sqrt((kx * etire[0]) ** 2 + (ky * etire[1]) ** 2)
    k[0, 0] = 1.0
    amp = k ** (-beta / 2.0)
    amp *= 1.0 - np.exp(-(k / kmin) ** 4)
    amp *= np.exp(-(k / kmax) ** 4)
    amp[0, 0] = 0.0
    r = np.fft.irfft2(f * amp, s=(N, N)).astype(F32)
    r -= r.mean()
    r /= r.std() + 1e-9
    return r


def lisse(a, b, x):
    t = np.clip((x - a) / (b - a + 1e-9), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def seuil(champ, couverture, douceur=0.15):
    """Masque qui couvre environ `couverture` de la surface."""
    q = np.quantile(champ[::4, ::4], 1.0 - couverture)
    return lisse(q - douceur, q + douceur, champ)


def flou(a, s):
    if a.ndim == 3:
        return np.stack([ndimage.gaussian_filter(a[..., i], s, mode="wrap") for i in range(a.shape[2])], -1)
    return ndimage.gaussian_filter(a, s, mode="wrap")


def melange(a, b, m):
    """a vers b selon le masque m (couleurs ou scalaires)."""
    a = np.asarray(a, F32)
    b = np.asarray(b, F32)
    m = np.asarray(m, F32)
    if a.ndim in (1, 3) and a.shape[-1] == 3 or b.ndim in (1, 3) and b.shape[-1] == 3:
        m = m[..., None]
    return (a + (b - a) * m).astype(F32)


def plein(couleur):
    return np.broadcast_to(np.asarray(couleur, F32), (N, N, 3)).copy()


# ---------------------------------------------------------------- cellules

def cellules(graine, nx, ny, desordre=0.95, xy=None):
    """Voronoi periodique sur une grille secouee.

    Renvoie (f1, f2, numero, dx, dy) en unites de cellule.
    """
    rng = alea(graine)
    jx = (0.5 + (rng.random((ny, nx)) - 0.5) * desordre).astype(F32)
    jy = (0.5 + (rng.random((ny, nx)) - 0.5) * desordre).astype(F32)
    x, y = grille() if xy is None else xy
    u = x * (nx / N)
    v = y * (ny / N)
    iu = np.floor(u).astype(np.int32)
    iv = np.floor(v).astype(np.int32)
    f1 = np.full((N, N), 9e9, F32)
    f2 = np.full((N, N), 9e9, F32)
    num = np.zeros((N, N), np.int32)
    dx1 = np.zeros((N, N), F32)
    dy1 = np.zeros((N, N), F32)
    for dj in (-1, 0, 1):
        for di in (-1, 0, 1):
            ci = (iu + di) % nx
            cj = (iv + dj) % ny
            dx = u - (iu + di + jx[cj, ci])
            dy = v - (iv + dj + jy[cj, ci])
            d = np.sqrt(dx * dx + dy * dy)
            plus_pres = d < f1
            f2 = np.where(plus_pres, f1, np.minimum(f2, d))
            f1 = np.where(plus_pres, d, f1)
            num = np.where(plus_pres, cj * nx + ci, num)
            dx1 = np.where(plus_pres, dx, dx1)
            dy1 = np.where(plus_pres, dy, dy1)
    return f1, f2, num, dx1, dy1


def par_cellule(graine, num, n):
    """Une valeur uniforme [0,1] par numero de cellule."""
    return alea(graine).random(n).astype(F32)[num % n]


def tordre(graine, force, kmin=4, kmax=60):
    """Coordonnees deformees (periodiques) pour casser les bords droits."""
    x, y = grille()
    return (x + bruit(graine, 2.2, kmin, kmax) * force,
            y + bruit(graine + 1, 2.2, kmin, kmax) * force)


# ---------------------------------------------------------------- echantillons

def echantillon(src, x, y):
    """Lit une image periodique aux coordonnees pixel (x, y)."""
    h, w = src.shape[:2]
    co = np.stack([np.mod(y, h), np.mod(x, w)])
    if src.ndim == 2:
        return ndimage.map_coordinates(src, co, order=1, mode="grid-wrap").astype(F32)
    return np.stack([ndimage.map_coordinates(src[..., i], co, order=1, mode="grid-wrap")
                     for i in range(src.shape[2])], -1).astype(F32)


# ---------------------------------------------------------------- traits

class Toile:
    """Dessin periodique anti-crenele (surechantillonnage x2)."""

    def __init__(self, fond=0):
        self.s = 2
        self.im = Image.new("L", (N * 2, N * 2), fond)
        self.d = ImageDraw.Draw(self.im)

    def _copies(self, pts, marge):
        t = N * self.s
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        ox = [0] + ([t] if min(xs) - marge < 0 else []) + ([-t] if max(xs) + marge > t else [])
        oy = [0] + ([t] if min(ys) - marge < 0 else []) + ([-t] if max(ys) + marge > t else [])
        for a in ox:
            for b in oy:
                yield [(p[0] + a, p[1] + b) for p in pts]

    def ligne(self, pts, largeur, val):
        s = self.s
        x0, y0 = pts[0]
        bx, by = x0 % N - x0, y0 % N - y0
        p = [((x + bx) * s, (y + by) * s) for x, y in pts]
        l = max(1, int(round(largeur * s)))
        for c in self._copies(p, l):
            self.d.line(c, fill=int(val), width=l, joint="curve")

    def ellipse(self, cx, cy, rx, ry, val, angle=0.0, n=20):
        t = np.linspace(0, 2 * np.pi, n, endpoint=False)
        ca, sa = np.cos(angle), np.sin(angle)
        px = (cx % N) + rx * np.cos(t) * ca - ry * np.sin(t) * sa
        py = (cy % N) + rx * np.cos(t) * sa + ry * np.sin(t) * ca
        p = [(a * self.s, b * self.s) for a, b in zip(px, py)]
        for c in self._copies(p, 2):
            self.d.polygon(c, fill=int(val))

    def rendu(self):
        return np.asarray(self.im.resize((N, N), Image.BOX), F32) / 255.0


def rayures(graine, nombre, longueur, angle, dispersion, largeur=0.6, courbure=0.0):
    """Champ de micro-rayures [0,1]. angle en radians, longueur (min, max) en px."""
    rng = alea(graine)
    t = Toile()
    for _ in range(nombre):
        x, y = rng.random(2) * N
        a = angle + rng.standard_normal() * dispersion
        L = longueur[0] + (longueur[1] - longueur[0]) * rng.random() ** 2
        c = rng.standard_normal() * courbure
        n = 2 if courbure == 0 else 7
        pts = []
        for i in range(n):
            s = i / (n - 1)
            aa = a + c * (s - 0.5)
            pts.append((x + np.cos(aa) * L * (s - 0.5), y + np.sin(aa) * L * (s - 0.5)))
        t.ligne(pts, largeur, 70 + 185 * rng.random() ** 1.5)
    return t.rendu()


def pinces(graine, nombre, taille_m):
    """Traces huileuses de doigts mecaniques : patins oblongs a stries usinees.

    Aucune empreinte a cretes : il n'y a pas de main vivante dans ce monde.
    """
    rng = alea(graine)
    px = N / taille_m
    masque = np.zeros((N, N), F32)
    x, y = grille()
    for _ in range(nombre):
        cx, cy = rng.random(2) * N
        a = rng.random() * np.pi
        for j in range(int(rng.integers(2, 4))):
            ox = cx + np.cos(a + 1.57) * j * 0.027 * px + rng.standard_normal() * 3
            oy = cy + np.sin(a + 1.57) * j * 0.027 * px + rng.standard_normal() * 3
            dx = (x - ox + N / 2) % N - N / 2
            dy = (y - oy + N / 2) % N - N / 2
            u = dx * np.cos(a) + dy * np.sin(a)
            v = -dx * np.sin(a) + dy * np.cos(a)
            lu, lv = 0.024 * px, 0.0095 * px
            d = np.sqrt((u / lu) ** 2 + (v / lv) ** 2)
            stries = 0.65 + 0.35 * np.sin(v / px * 2 * np.pi / 0.0022)
            bord = 0.55 + 0.45 * lisse(0.45, 0.95, d)
            masque = np.maximum(masque, (1 - lisse(0.8, 1.05, d)) * stries * bord * (0.65 + 0.35 * rng.random()))
    return flou(masque * np.clip(0.8 + 0.35 * bruit(graine + 7, 1.6, 20, 300), 0, 1), 0.8)


# ---------------------------------------------------------------- relief et couleur

def normales(h, taille_m):
    """Normale OpenGL (+Y) depuis une hauteur en metres."""
    dx = taille_m / N
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / (2 * dx)
    gl = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / (2 * dx)
    n = np.stack([-gx, gl, np.ones_like(h)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return n.astype(F32)


def creux(h, echelles=((3, 0.0006), (12, 0.002))):
    """Occlusion de fond de joint : ecart a la moyenne locale, (rayon px, profondeur m)."""
    k = np.zeros((N, N), F32)
    for s, p in echelles:
        k = np.maximum(k, np.clip((flou(h, s) - h) / p, 0, 1))
    return k


def lin_vers_srgb(c):
    c = np.clip(c, 0, 1)
    return np.where(c <= 0.0031308, c * 12.92, 1.055 * np.power(c, 1 / 2.4) - 0.055)


def srgb_vers_lin(c):
    return np.where(c <= 0.04045, c / 12.92, np.power((c + 0.055) / 1.055, 2.4)).astype(F32)


def luminance(c):
    return c[..., 0] * 0.2126 + c[..., 1] * 0.7152 + c[..., 2] * 0.0722


# ---------------------------------------------------------------- crasse commune

SUIE = (0.016, 0.0135, 0.012)
ROUILLE_SOMBRE = (0.055, 0.018, 0.008)
ROUILLE = (0.19, 0.062, 0.018)
ROUILLE_CLAIRE = (0.36, 0.14, 0.038)


def suie(c, r, masque, opacite=1.0):
    """Depot de suie : noircit et mate."""
    m = np.clip(masque * opacite, 0, 1)
    return melange(c, SUIE, m), melange(r, 0.92, m)


def couleur_rouille(graine):
    """Rouille calculee a trois tons, grain fin."""
    a = bruit(graine, 1.8, 6, 200)
    b = bruit(graine + 1, 1.2, 30, 380)
    c = melange(plein(ROUILLE), ROUILLE_SOMBRE, lisse(-0.2, 1.1, a))
    c = melange(c, ROUILLE_CLAIRE, lisse(0.6, 1.9, b - 0.3 * a))
    return c


# ---------------------------------------------------------------- appareils (briques, dalles, pierres)

def appareil(assises, x, y):
    """Decoupe le tore en blocs poses par assises.

    assises : liste de (hauteur_px, decalage_px, [largeurs_px]) ; les hauteurs
    et les largeurs de chaque assise somment a N.
    x, y : coordonnees (eventuellement deformees) de chaque pixel.
    Rend (numero, du, dv, largeur, hauteur) : position locale dans le bloc.
    """
    bornes_y = np.concatenate([[0], np.cumsum([a[0] for a in assises])]).astype(F32)
    y = np.mod(y, N)
    x = np.mod(x, N)
    rang = np.clip(np.searchsorted(bornes_y, y, side="right") - 1, 0, len(assises) - 1)
    num = np.zeros((N, N), np.int32)
    du = np.zeros((N, N), F32)
    larg = np.zeros((N, N), F32)
    base = 0
    for i, (_, dec, largeurs) in enumerate(assises):
        m = rang == i
        bx = np.concatenate([[0], np.cumsum(largeurs)]).astype(F32)
        xx = np.mod(x[m] - dec, N)
        k = np.clip(np.searchsorted(bx, xx, side="right") - 1, 0, len(largeurs) - 1)
        num[m] = base + k
        du[m] = xx - bx[k]
        larg[m] = np.asarray(largeurs, F32)[k]
        base += len(largeurs)
    dv = y - bornes_y[rang]
    haut = np.asarray([a[0] for a in assises], F32)[rang]
    return num, du.astype(F32), dv.astype(F32), larg, haut.astype(F32)


def bord_arrondi(du, dv, larg, haut, rayon):
    """Distance signee (px) au contour d'un rectangle aux angles arrondis, positive dedans."""
    qx = np.abs(du - larg / 2) - (larg / 2 - rayon)
    qy = np.abs(dv - haut / 2) - (haut / 2 - rayon)
    dehors = np.sqrt(np.maximum(qx, 0) ** 2 + np.maximum(qy, 0) ** 2)
    return (rayon - dehors - np.minimum(np.maximum(qx, qy), 0)).astype(F32)


def coulures(masque, longueur):
    """Traine vers le bas (periodique) de ce qui est dans le masque."""
    k = np.zeros(N, F32)
    n = min(N, int(longueur * 4))
    k[:n] = np.exp(-np.arange(n) / longueur)
    k /= k.sum()
    r = np.fft.irfft(np.fft.rfft(masque, axis=0) * np.fft.rfft(k)[:, None], n=N, axis=0)
    return np.clip(r, 0, 1).astype(F32)
