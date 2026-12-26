(function () {
"use strict";
const M = {};
M['./ambiance'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.Ambiance = exports.hauteurSireneStrate = exports.ETAT_INITIAL = void 0;
exports.lieuDe = lieuDe;
exports.activite = activite;
exports.dosage = dosage;
// Ambiance en couches, dosée par la hauteur, l'intérieur, la pression du réseau, l'heure et la foule.
const dsp_1 = require("./dsp");
const boucles_1 = require("./boucles");
const catalogue_1 = require("./catalogue");
exports.ETAT_INITIAL = { hauteur: 8, interieur: 0, pression: 1, heure: 12, densite: 0.5 };
const rampe = (a, b, x) => {
    const t = Math.min(1, Math.max(0, (x - a) / (b - a)));
    return t * t * (3 - 2 * t);
};
function lieuDe(e) {
    if (e.lieu)
        return e.lieu;
    if (e.hauteur < -2)
        return 'galerie';
    if (Number(e.interieur) > 0.5)
        return e.densite > 0.6 ? 'halle' : 'salle';
    return 'rue';
}
/** Activité selon l'heure : relèves entre 5 h 15 et 6 h 30, le matin et le soir. */
function activite(heure) {
    const h = ((heure % 24) + 24) % 24;
    const jour = rampe(4.8, 6.6, h) * (1 - rampe(19, 21.5, h));
    const releve = Math.max(0, 1 - Math.abs(h - 5.9) / 0.8) + Math.max(0, 1 - Math.abs(h - 17.9) / 0.8);
    return 0.32 + 0.68 * jour + 0.25 * releve;
}
/** Les sifflets de relève sont graves aux Galeries, aigus à la Verrière. */
const hauteurSireneStrate = (hauteur) => 0.75 + 0.6 * rampe(-60, 180, hauteur);
exports.hauteurSireneStrate = hauteurSireneStrate;
function dosage(e) {
    const h = e.hauteur;
    const dedans = Math.min(1, Math.max(0, Number(e.interieur)));
    const p = Math.min(1, Math.max(0, e.pression));
    const act = activite(e.heure);
    const nuit = 1 - rampe(4.5, 7, e.heure) * (1 - rampe(18.5, 21, e.heure));
    // plus on monte, plus c'est silencieux (R-S04)
    const calme = 1 - 0.72 * rampe(25, 150, h);
    const sous = h < -2;
    const foule = e.densite * Math.min(1, act) * (0.35 + 0.65 * calme);
    const pont = (volume, reglages = {}) => ({ volume, reglages });
    return {
        grondement: pont((0.15 + 0.85 * p) * (0.2 + 0.8 * calme) * (1 - 0.45 * dedans) * (sous ? 1.15 : 1), { intensite: 0.35 + 0.65 * p }),
        vent: pont((1 - 0.9 * dedans) * (sous ? 0.06 : 0.45 + 0.55 * rampe(0, 90, h) - 0.45 * rampe(110, 160, h)) * (1 + 0.25 * nuit), { intensite: 0.25 + 0.45 * rampe(0, 100, h) + 0.2 * nuit - 0.3 * rampe(110, 160, h) }),
        foule: pont(e.densite > 0.02 ? (0.35 + 0.65 * foule) * (0.4 + 0.6 * calme) : 0, { cadence: 16 * foule * (0.4 + 0.6 * p), intensite: 0.5 + 0.5 * foule }),
        conduites: pont(p * p * (0.3 + 0.7 * calme) * (1 - 0.3 * dedans), { intensite: p }),
        lointain: pont((0.25 + 0.75 * act) * p * calme * (1 - 0.6 * dedans), { intensite: act * p }),
        gouttes: pont(sous ? 0.9 : h < 25 ? 0.25 * (1 - dedans * 0.5) : 0, { cadence: sous ? 2.2 : 0.7 }),
        horloge: pont(dedans > 0.5 && h > -2 ? 0.28 * dedans * (1 - 0.6 * e.densite) : 0, { cadence: 5 }),
        froid: pont((1 - rampe(0.1, 0.65, p)) * 0.9, { cadence: 2.5 }),
    };
}
const FABRIQUE_DE = {
    grondement: boucles_1.FABRIQUES.grondement, vent: boucles_1.FABRIQUES.vent, foule: boucles_1.FABRIQUES.foule, conduites: boucles_1.FABRIQUES.conduites, lointain: boucles_1.FABRIQUES.lointain,
    gouttes: (0, boucles_1.repetition)('goutte'), horloge: boucles_1.FABRIQUES.echappement, froid: (0, boucles_1.repetition)('contraction'),
};
const NIVEAU = {
    grondement: [catalogue_1.NAPPES.grondement.niveau, catalogue_1.NAPPES.grondement.envoi],
    vent: [catalogue_1.NAPPES.vent.niveau, catalogue_1.NAPPES.vent.envoi],
    foule: [catalogue_1.NAPPES.foule.niveau, catalogue_1.NAPPES.foule.envoi],
    conduites: [catalogue_1.NAPPES.conduites.niveau, catalogue_1.NAPPES.conduites.envoi],
    lointain: [catalogue_1.NAPPES.lointain.niveau, catalogue_1.NAPPES.lointain.envoi],
    gouttes: [1.6, catalogue_1.COUPS.goutte.envoi],
    horloge: [0.5, 0.3],
    froid: [0.8, 0.5],
};
class Ambiance {
    etat = { ...exports.ETAT_INITIAL };
    couches = new Map();
    ctx;
    banque;
    sec;
    reverbe;
    constructor(ctx, banque, sec, reverbe) {
        this.ctx = ctx;
        this.banque = banque;
        this.sec = sec;
        this.reverbe = reverbe;
    }
    get nombre() { return this.couches.size; }
    regler(e, t) {
        this.etat = { ...this.etat, ...e };
        const d = dosage(this.etat);
        for (const nom of Object.keys(d)) {
            const { volume, reglages } = d[nom];
            const [niveau, envoi] = NIVEAU[nom];
            let c = this.couches.get(nom);
            if (volume > 0.01) {
                if (!c) {
                    const fondu = this.ctx.createGain();
                    fondu.gain.value = 0;
                    fondu.connect(this.sec);
                    const env = this.ctx.createGain();
                    env.gain.value = envoi;
                    fondu.connect(env);
                    env.connect(this.reverbe);
                    const nappe = FABRIQUE_DE[nom]({ ctx: this.ctx, sortie: fondu, banque: this.banque, alea: new dsp_1.Alea(this.banque.graine + nom.length * 131 + nom.charCodeAt(0)), t0: t, reglages: reglages });
                    c = { nappe, fondu, envoi: env, coupeA: null };
                    this.couches.set(nom, c);
                }
                else
                    c.nappe.regler(reglages, t);
                c.coupeA = null;
                c.fondu.gain.setTargetAtTime(volume * niveau, t, 0.6);
            }
            else if (c && c.coupeA === null) {
                c.coupeA = t + 2.5;
                c.fondu.gain.setTargetAtTime(0, t, 0.5);
            }
        }
        return this.etat;
    }
    programmer(jusqua) {
        for (const [nom, c] of this.couches) {
            if (c.coupeA !== null && this.ctx.currentTime > c.coupeA) {
                c.nappe.arreter(this.ctx.currentTime);
                c.fondu.disconnect();
                c.envoi.disconnect();
                this.couches.delete(nom);
            }
            else
                c.nappe.programmer(jusqua);
        }
    }
    arreter(t) {
        for (const c of this.couches.values()) {
            c.fondu.gain.setTargetAtTime(0, t, 0.05);
            c.nappe.arreter(t + 0.3);
            // débrancher après le fondu, sinon les nœuds restent accrochés à la sortie
            if (typeof setTimeout === 'function')
                setTimeout(() => { c.fondu.disconnect(); c.envoi.disconnect(); }, 600);
        }
        this.couches.clear();
    }
}
exports.Ambiance = Ambiance;

};
M['./banque'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.Banque = void 0;
// Banque de tampons : tout est calculé au démarrage, par petites tranches, ou à la demande.
const dsp_1 = require("./dsp");
const catalogue_1 = require("./catalogue");
const matieres_1 = require("./matieres");
const voix_1 = require("./voix");
// bribes courtes : la synthèse de voix est le calcul le plus cher de la banque
const MURMURES = ['le joint', 'deux thermes', 'il gèle', 'ta hanche', 'qui a la clé ?', 'pas plus'];
const PARLEURS = ['jarre', 'chauffeur', 'coursier', 'porte', 'postier', 'veilleur'];
class Banque {
    coups = new Map();
    matieres = new Map();
    murmures = [];
    attente = null;
    derniers = new Map();
    /** Temps de calcul cumulé, en millisecondes. */
    calcul = 0;
    ctx;
    graine;
    constructor(ctx, graine = 417) {
        this.ctx = ctx;
        this.graine = graine;
    }
    range(donnees) {
        const b = this.ctx.createBuffer(1, donnees.length, this.ctx.sampleRate);
        b.getChannelData(0).set(donnees);
        return b;
    }
    chrono(f) {
        const t = performance.now();
        const r = f();
        this.calcul += performance.now() - t;
        return r;
    }
    /** Variante `v` d'un son percussif (classe de poids `c` pour les pas). */
    coup(nom, v, c = 0) {
        const fiche = catalogue_1.COUPS[nom];
        const classe = Math.min(c, fiche.recettes.length - 1);
        const cle = `${nom}:${classe}:${v % fiche.variantes}`;
        let b = this.coups.get(cle);
        if (!b) {
            b = this.chrono(() => {
                const sr = this.ctx.sampleRate;
                const s = fiche.recettes[classe](sr, new dsp_1.Alea((0, dsp_1.graineDe)(cle) + this.graine), v % fiche.variantes);
                return this.range((0, dsp_1.normalise)((0, dsp_1.sansContinu)(s, sr), fiche.crete));
            });
            this.coups.set(cle, b);
        }
        return b;
    }
    /** Une variante au hasard, jamais deux fois la même de suite (sinon le pas devient une mitraille). */
    tirer(nom, al, c = 0) {
        const n = catalogue_1.COUPS[nom].variantes;
        const avant = this.derniers.get(nom);
        let v = al.entier(avant === undefined || n < 2 ? n : n - 1);
        if (avant !== undefined && n > 1 && v >= avant)
            v++;
        this.derniers.set(nom, v);
        return this.coup(nom, v, c);
    }
    matiere(nom) {
        let b = this.matieres.get(nom);
        if (!b) {
            b = this.chrono(() => this.range(matieres_1.MATIERES[nom](this.ctx.sampleRate, new dsp_1.Alea((0, dsp_1.graineDe)(nom) + this.graine))));
            this.matieres.set(nom, b);
        }
        return b;
    }
    /** Bribes de conversation pour les foules. */
    murmure(i) {
        const k = i % MURMURES.length;
        let b = this.murmures[k];
        if (!b) {
            b = this.chrono(() => this.range((0, voix_1.synthetiserVoix)(MURMURES[k], voix_1.VOIX[PARLEURS[k % PARLEURS.length]], this.ctx.sampleRate, k).signal));
            this.murmures[k] = b;
        }
        return b;
    }
    travaux() {
        const t = [];
        // d'abord ce qu'on entend dès la première seconde
        for (const m of Object.keys(matieres_1.MATIERES))
            t.push(() => void this.matiere(m));
        const noms = Object.keys(catalogue_1.COUPS).sort((a, b) => catalogue_1.COUPS[b].priorite - catalogue_1.COUPS[a].priorite);
        for (let v = 0; v < 8; v++) {
            for (const n of v === 0 ? noms : noms.filter((x) => v < catalogue_1.COUPS[x].variantes)) {
                for (let c = 0; c < catalogue_1.COUPS[n].recettes.length; c++)
                    t.push(() => void this.coup(n, v, c));
            }
        }
        for (let i = 0; i < MURMURES.length; i++)
            t.push(() => void this.murmure(i));
        return t;
    }
    /** Calcule toute la banque sans bloquer l'image : au plus `tranche` ms de suite. */
    preparer(tranche = 10) {
        if (this.attente)
            return this.attente;
        const file = this.travaux();
        let i = 0;
        this.attente = new Promise((fini) => {
            const avance = () => {
                const t = performance.now();
                do {
                    file[i++]();
                } while (i < file.length && performance.now() - t < tranche);
                if (i < file.length)
                    setTimeout(avance, 0);
                else
                    fini();
            };
            setTimeout(avance, 0);
        });
        return this.attente;
    }
}
exports.Banque = Banque;

};
M['./boucles'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.FABRIQUES = void 0;
exports.repetition = repetition;
const catalogue_1 = require("./catalogue");
/** Outils communs à toutes les nappes. */
class Atelier {
    ctx;
    al;
    sources = [];
    derive;
    p;
    constructor(p) {
        this.p = p;
        this.ctx = p.ctx;
        this.al = p.alea;
        this.derive = p.t0;
    }
    /** Chaque boucle glisse un peu en hauteur, donc en phase : son motif ne retombe jamais au même endroit. */
    deriver(jusqua) {
        if (this.derive < this.ctx.currentTime - 0.05)
            this.derive = this.ctx.currentTime;
        while (this.derive < jusqua) {
            for (const s of this.sources)
                s.detune.setTargetAtTime(this.al.entre(-90, 90), this.derive, 0.4);
            this.derive += this.al.entre(0.6, 1.8);
        }
    }
    gain(valeur, vers = this.p.sortie) {
        const g = this.ctx.createGain();
        g.gain.value = valeur;
        g.connect(vers);
        return g;
    }
    filtre(type, f, q, vers) {
        const n = this.ctx.createBiquadFilter();
        n.type = type;
        n.frequency.value = f;
        n.Q.value = q;
        n.connect(vers);
        return n;
    }
    pan(valeur, vers) {
        const n = this.ctx.createStereoPanner();
        n.pan.value = valeur;
        n.connect(vers);
        return n;
    }
    /** Matière en boucle, départ au hasard. */
    tourne(nom, vitesse, vers) {
        const s = this.ctx.createBufferSource();
        s.buffer = this.p.banque.matiere(nom);
        s.loop = true;
        s.playbackRate.value = vitesse * this.al.autour(0.05);
        s.connect(vers);
        s.start(this.p.t0, this.al.entre(0, s.buffer.duration));
        this.sources.push(s);
        return s;
    }
    /** Un choc à l'instant `t`. */
    choc(nom, t, gain, vitesse = 1, vers = this.p.sortie, classe = 0) {
        const s = this.ctx.createBufferSource();
        s.buffer = this.p.banque.tirer(nom, this.al, classe);
        s.playbackRate.value = vitesse;
        const g = this.gain(gain * catalogue_1.COUPS[nom].niveau, vers);
        s.connect(g);
        s.onended = () => g.disconnect();
        s.start(Math.max(t, this.ctx.currentTime));
    }
    couper(t) {
        for (const s of this.sources)
            s.stop(t);
        this.sources = [];
    }
}
/** Fait errer un paramètre : une nouvelle cible à intervalles inégaux. */
class Errance {
    t;
    base;
    param;
    al;
    ecart;
    pas;
    constructor(param, al, t0, base, ecart, pas) {
        this.param = param;
        this.al = al;
        this.t = t0;
        this.base = base;
        this.ecart = ecart;
        this.pas = pas;
        param.value = base;
    }
    avance(jusqua) {
        while (this.t < jusqua) {
            this.param.setTargetAtTime(this.base * this.al.autour(this.ecart), this.t, this.pas * 0.35);
            this.t += this.pas * this.al.entre(0.4, 1.6);
        }
    }
}
/** Une horloge d'évènements irréguliers. */
class Battue {
    t;
    n = 0;
    constructor(t0) { this.t = t0; }
    avance(jusqua, maintenant, fait) {
        // après un onglet en veille, on ne rejoue pas les coups manqués
        if (this.t < maintenant - 0.05)
            this.t = maintenant;
        while (this.t < jusqua)
            this.t += Math.max(0.004, fait(this.t, this.n++));
    }
}
const borne = (x, defaut, min, max) => Math.min(max, Math.max(min, x ?? defaut));
/** Nappe faite d'un son percussif répété à une cadence donnée. */
function repetition(nom) {
    return habille((a, r) => {
        const fiche = catalogue_1.COUPS[nom];
        const b = new Battue(a.p.t0);
        let reg = { ...r };
        return {
            programmer(jusqua) {
                b.avance(jusqua, a.ctx.currentTime, (t) => {
                    const cadence = borne(reg.cadence, fiche.cadence, 0.02, 40);
                    let classe = 0;
                    let vitesse = (reg.hauteur ?? 1) * a.al.autour(fiche.etendue ?? 0.025);
                    if (fiche.recettes.length === 3) {
                        const kg = borne(reg.poids, 145, 40, 600);
                        classe = kg < 105 ? 0 : kg < 230 ? 1 : 2;
                        vitesse *= Math.pow([80, 145, 350][classe] / kg, 0.12);
                    }
                    const pair = b.n % 2 ? 0.86 : 1;
                    const vers = fiche.epars ? a.pan(a.al.entre(-fiche.epars, fiche.epars), a.p.sortie) : a.p.sortie;
                    const force = fiche.epars ? a.al.entre(0.35, 1.2) : a.al.autour(0.18);
                    a.choc(nom, t, borne(reg.intensite, 1, 0, 1.5) * force * (nom.startsWith('pas_') ? pair : 1), vitesse, vers, classe);
                    // très irrégulier : des intervalles de hasard pur, avec des silences et des grappes
                    const attente = fiche.gigue > 0.5 ? Math.min(3, Math.max(0.12, -Math.log(1 - a.al.suivant()))) : a.al.autour(fiche.gigue);
                    return (1 / cadence) * attente;
                });
            },
            regler(n) { reg = { ...reg, ...n }; },
        };
    });
}
function habille(f) {
    return (p) => {
        const a = new Atelier(p);
        const n = f(a, p.reglages);
        return { programmer: (j) => { n.programmer(j); a.deriver(j); }, regler: (r, t) => n.regler(r, t), arreter: (t) => a.couper(t) };
    };
}
exports.FABRIQUES = {
    jet_vapeur: habille((a, r) => {
        let i = borne(r.intensite, 0.8, 0, 1);
        let h = r.hauteur ?? 1;
        const sortie = a.gain(0);
        const passe = a.filtre('peaking', 2400 * h, 1.2, sortie);
        passe.gain.value = 6;
        const s1 = a.tourne('vapeur', h, passe);
        a.tourne('vapeur', 0.71 * h, a.gain(0.6, sortie));
        const ef = new Errance(passe.frequency, a.al, a.p.t0, 2400 * h, 0.22, 0.16);
        const eg = new Errance(sortie.gain, a.al, a.p.t0, 0.25 + 0.75 * i, 0.16, 0.22);
        return {
            programmer(j) { ef.avance(j); eg.avance(j); },
            regler(n, t) {
                i = borne(n.intensite, i, 0, 1);
                if (n.hauteur) {
                    h = n.hauteur;
                    s1.playbackRate.setTargetAtTime(h, t, 0.1);
                    ef.base = 2400 * h;
                }
                eg.base = 0.25 + 0.75 * i;
            },
        };
    }),
    fuite: habille((a, r) => {
        let i = borne(r.intensite, 0.6, 0, 1);
        const sortie = a.gain(0);
        let h = r.hauteur ?? 1;
        const s1 = a.tourne('fuite', h, sortie);
        const s2 = a.tourne('vapeur', 1.7 * h, a.filtre('highpass', 5000, 0.7, a.gain(0.18, sortie)));
        const eg = new Errance(sortie.gain, a.al, a.p.t0, 0.3 + 0.7 * i, 0.22, 0.4);
        const crachat = new Battue(a.p.t0 + 0.4);
        return {
            programmer(j) {
                eg.avance(j);
                crachat.avance(j, a.ctx.currentTime, (t) => {
                    a.choc('jet_vapeur_bref', t, 0.12 * i, a.al.entre(2, 3.2));
                    return a.al.entre(0.7, 4);
                });
            },
            regler(n, t) {
                i = borne(n.intensite, i, 0, 1);
                eg.base = 0.3 + 0.7 * i;
                if (n.hauteur) {
                    h = n.hauteur;
                    s1.playbackRate.setTargetAtTime(h, t, 0.1);
                    s2.playbackRate.setTargetAtTime(1.7 * h, t, 0.1);
                }
            },
        };
    }),
    piston: habille((a, r) => {
        let cad = borne(r.cadence, 2.6, 0.3, 14);
        let i = borne(r.intensite, 0.8, 0, 1);
        let h = r.hauteur ?? 1;
        const souffle = a.gain(0.05);
        a.tourne('vapeur', 0.8, a.filtre('lowpass', 2600, 0.6, souffle));
        const b = new Battue(a.p.t0);
        // quatre échappements par tour de roue, jamais égaux
        const accent = [1, 0.7, 0.86, 0.62];
        // la pression et la charge flottent : le régime aussi
        let derive = 0;
        return {
            programmer(j) {
                b.avance(j, a.ctx.currentTime, (t, n) => {
                    const vite = Math.min(1.45, Math.max(0.85, Math.pow(cad / 2.6, 0.3)));
                    derive = 0.9 * derive + a.al.entre(-0.016, 0.016);
                    a.choc('coup_piston', t, accent[n % 4] * (0.45 + 0.55 * i) * (1 - 3 * derive) * a.al.autour(0.18), h * vite * a.al.autour(0.05));
                    if (n % 2 === 0)
                        a.choc('coup_bielle', t + (0.45 * a.al.autour(0.08)) / cad, 0.3 * a.al.entre(0.4, 1.4), h * a.al.autour(0.06));
                    return (1 / cad) * (1 + derive) * a.al.autour(0.025) * (n % 4 === 0 ? 1.03 : 0.99);
                });
            },
            regler(n, t) {
                cad = borne(n.cadence, cad, 0.3, 14);
                i = borne(n.intensite, i, 0, 1);
                h = n.hauteur ?? h;
                souffle.gain.setTargetAtTime(0.03 + 0.05 * i, t, 0.2);
            },
        };
    }),
    bielle: habille((a, r) => {
        let cad = borne(r.cadence, 1.6, 0.1, 8);
        let i = borne(r.intensite, 0.8, 0, 1);
        let h = r.hauteur ?? 1;
        const glisse = a.gain(0.0);
        const bande = a.filtre('bandpass', 700, 0.8, glisse);
        a.tourne('frottement', 0.55, bande);
        const b = new Battue(a.p.t0);
        let derive = 0;
        return {
            programmer(j) {
                b.avance(j, a.ctx.currentTime, (t, n) => {
                    derive = 0.88 * derive + a.al.entre(-0.022, 0.022);
                    const demi = (0.5 / cad) * (1 + derive);
                    const aller = n % 2 === 0;
                    const force = (aller ? 0.95 : 0.6) * (0.5 + 0.5 * i) * a.al.entre(0.65, 1.15);
                    a.choc('coup_bielle', t, force, h * (aller ? 1 : 1.19) * a.al.autour(0.06));
                    // le jeu dans le palier : de temps en temps la clavette retape
                    if (a.al.suivant() < 0.14)
                        a.choc('coup_bielle', t + a.al.entre(0.035, 0.09), 0.25 * force, h * a.al.entre(1.25, 1.6));
                    // le patin frotte d'un bout à l'autre de la glissière
                    glisse.gain.setTargetAtTime(0.2 * i * a.al.autour(0.2), t + demi * 0.12, demi * 0.18);
                    glisse.gain.setTargetAtTime(0.015, t + demi * 0.6, demi * 0.14);
                    bande.frequency.setTargetAtTime((aller ? 900 : 620) * h, t, demi * 0.3);
                    return demi * a.al.autour(0.02) * (aller ? 1.04 : 0.96);
                });
            },
            regler(n) { cad = borne(n.cadence, cad, 0.1, 8); i = borne(n.intensite, i, 0, 1); h = n.hauteur ?? h; },
        };
    }),
    engrenage: habille((a, r) => {
        let dps = borne(r.cadence, 14, 0.5, 220);
        let i = borne(r.intensite, 0.8, 0, 1);
        let h = r.hauteur ?? 1;
        const train = a.gain(0);
        const source = a.tourne('dents', 1, train);
        const huile = a.gain(0.02);
        a.tourne('frottement', 0.4 * h, a.filtre('lowpass', 1200, 0.7, huile));
        const seuil = 32;
        const regle = (t) => {
            const rapide = dps > seuil;
            train.gain.setTargetAtTime(rapide ? 0.32 * i : 0, t, 0.05);
            source.playbackRate.setTargetAtTime(Math.min(2.7, Math.max(0.4, dps / 80)) * Math.pow(h, 0.5), t, 0.1);
            huile.gain.setTargetAtTime(0.008 + 0.05 * i * Math.min(1, dps / 60), t, 0.1);
        };
        regle(a.p.t0);
        const b = new Battue(a.p.t0);
        return {
            programmer(j) {
                b.avance(j, a.ctx.currentTime, (t, n) => {
                    if (dps > seuil)
                        return 0.1;
                    // roue de 17 dents, un peu excentrée, une dent ébréchée
                    const x = (n % 17) / 17;
                    a.choc('dent', t, i * (0.75 + 0.25 * Math.sin(6.283 * x)) * a.al.autour(0.2) * (n % 17 === 5 ? 1.6 : 1), h * a.al.autour(0.03));
                    return (1 / dps) * (1 + 0.08 * Math.sin(6.283 * x + 1) + a.al.entre(-0.05, 0.05));
                });
            },
            regler(n, t) { dps = borne(n.cadence, dps, 0.5, 220); i = borne(n.intensite, i, 0, 1); h = n.hauteur ?? h; regle(t); },
        };
    }),
    echappement: habille((a, r) => {
        // 5 battements par seconde : balancier à 2,5 Hz (K-C05). Le froid le ralentit.
        let cad = borne(r.cadence, 5, 0.5, 12);
        let h = r.hauteur ?? 1;
        let i = borne(r.intensite, 1, 0, 1);
        const b = new Battue(a.p.t0);
        return {
            programmer(j) {
                b.avance(j, a.ctx.currentTime, (t, n) => {
                    const tac = n % 2 === 1;
                    a.choc(tac ? 'tac' : 'tic', t, i * a.al.autour(0.08), h * a.al.autour(0.004));
                    return (1 / cad) * (tac ? 0.985 : 1.015) * a.al.autour(0.004);
                });
            },
            regler(n) { cad = borne(n.cadence, cad, 0.5, 12); h = n.hauteur ?? h; i = borne(n.intensite, i, 0, 1); },
        };
    }),
    treuil: habille((a, r) => {
        let cad = borne(r.cadence, 7, 0.5, 30);
        let i = borne(r.intensite, 0.8, 0, 1);
        let h = r.hauteur ?? 1;
        const geint = a.gain(0.08);
        const bande = a.filtre('bandpass', 210, 7, geint);
        a.tourne('frottement', 0.3, bande);
        const tambour = a.gain(0.07);
        a.tourne('grondement', 2.2, tambour);
        const ef = new Errance(bande.frequency, a.al, a.p.t0, 210 * h, 0.3, 0.35);
        const cliquets = new Battue(a.p.t0);
        const chaine = new Battue(a.p.t0);
        return {
            programmer(j) {
                ef.avance(j);
                cliquets.avance(j, a.ctx.currentTime, (t) => {
                    a.choc('cliquet', t, i * a.al.autour(0.2), h * a.al.autour(0.03));
                    return (1 / cad) * a.al.autour(0.09);
                });
                chaine.avance(j, a.ctx.currentTime, (t) => {
                    a.choc('maillon', t, i * a.al.entre(0.3, 1.1), h * a.al.entre(0.65, 1.15));
                    return (1 / cad) * a.al.entre(0.15, 0.9);
                });
            },
            regler(n, t) {
                cad = borne(n.cadence, cad, 0.5, 30);
                i = borne(n.intensite, i, 0, 1);
                h = n.hauteur ?? h;
                geint.gain.setTargetAtTime(0.1 * i, t, 0.1);
                ef.base = 210 * h;
            },
        };
    }),
    dynamo: habille((a, r) => {
        let cad = borne(r.cadence, 1, 0.1, 2);
        let i = borne(r.intensite, 0.8, 0, 1);
        const sortie = a.gain(0.3 + 0.7 * i);
        let h = r.hauteur ?? 1;
        const s1 = a.tourne('dynamo', cad * h, sortie);
        // une seconde machine voisine, jamais tout à fait au même régime : battements lents
        const s2 = a.tourne('dynamo', cad * h * 0.987, a.gain(0.45, sortie));
        const e1 = new Errance(s1.playbackRate, a.al, a.p.t0, cad * h, 0.006, 0.8);
        const e2 = new Errance(s2.playbackRate, a.al, a.p.t0, cad * h * 0.987, 0.009, 1.1);
        const eg = new Errance(sortie.gain, a.al, a.p.t0, 0.3 + 0.7 * i, 0.09, 0.5);
        return {
            programmer(j) { e1.avance(j); e2.avance(j); eg.avance(j); },
            regler(n) {
                cad = borne(n.cadence, cad, 0.1, 2);
                i = borne(n.intensite, i, 0, 1);
                h = n.hauteur ?? h;
                e1.base = cad * h;
                e2.base = cad * h * 0.987;
                eg.base = 0.3 + 0.7 * i;
            },
        };
    }),
    foyer: habille((a, r) => {
        let i = borne(r.intensite, 0.7, 0, 1);
        const sortie = a.gain(0.35 + 0.65 * i);
        const porte = a.filtre('lowpass', 1100 + 2600 * i, 0.5, sortie);
        a.tourne('foyer', 1, porte);
        a.tourne('foyer', 0.63, a.gain(0.55, porte));
        const eg = new Errance(sortie.gain, a.al, a.p.t0, 0.35 + 0.65 * i, 0.14, 0.3);
        const craque = new Battue(a.p.t0);
        return {
            programmer(j) {
                eg.avance(j);
                craque.avance(j, a.ctx.currentTime, (t) => {
                    a.choc('morceau_charbon', t, Math.pow(a.al.suivant(), 2) * (0.5 + i), a.al.entre(0.8, 2.2), a.pan(a.al.entre(-0.3, 0.3), a.p.sortie));
                    return a.al.suivant() < 0.3 ? a.al.entre(0.01, 0.06) : a.al.entre(0.08, 0.7) / (0.5 + i);
                });
            },
            regler(n, t) {
                i = borne(n.intensite, i, 0, 1);
                eg.base = 0.35 + 0.65 * i;
                porte.frequency.setTargetAtTime(1100 + 2600 * i, t, 0.3);
            },
        };
    }),
    arc_electrique: habille((a, r) => {
        let i = borne(r.intensite, 0.8, 0, 1);
        const sortie = a.gain(0);
        const source = a.tourne('arc', r.hauteur ?? 1, sortie);
        const b = new Battue(a.p.t0);
        return {
            programmer(j) {
                b.avance(j, a.ctx.currentTime, (t) => {
                    // le balai accroche puis lâche
                    const d = a.al.entre(0.04, 0.35);
                    sortie.gain.setTargetAtTime(a.al.entre(0.4, 1) * i, t, 0.004);
                    sortie.gain.setTargetAtTime(0.02 * i, t + d, 0.01);
                    if (a.al.suivant() < 0.25)
                        a.choc('arc_bref', t, 0.35 * i, a.al.entre(0.9, 1.6));
                    return d + a.al.entre(0.02, 0.4) * (1.2 - i);
                });
            },
            regler(n, t) { i = borne(n.intensite, i, 0, 1); if (n.hauteur)
                source.playbackRate.setTargetAtTime(n.hauteur, t, 0.1); },
        };
    }),
    verin: (p) => repetition('verin_course')(p),
    volant_vanne: (p) => repetition('vanne_tour')(p),
    foule: habille((a, r) => {
        let cad = borne(r.cadence, 9, 0, 30);
        let i = borne(r.intensite, 0.8, 0, 1);
        const b = new Battue(a.p.t0);
        const lointain = a.filtre('lowpass', 1900, 0.5, a.p.sortie);
        const proche = a.filtre('lowpass', 6500, 0.5, a.p.sortie);
        const rumeur = a.gain(0.05 * i);
        a.tourne('grondement', 3.1, a.filtre('bandpass', 420, 0.8, rumeur));
        // chaque marcheur garde sa cadence, sa place et son poids
        const marcheurs = Array.from({ length: 7 }, () => ({
            b: new Battue(a.p.t0 + a.al.entre(0, 0.8)),
            cad: a.al.entre(1.1, 2.3),
            pan: a.pan(a.al.entre(-0.9, 0.9), a.al.suivant() < 0.35 ? proche : lointain),
            classe: a.al.entier(3),
            sol: ['pas_pave', 'pas_pave', 'pas_pave', 'pas_tole', 'pas_grille'][a.al.entier(5)],
            force: a.al.entre(0.2, 0.7),
        }));
        return {
            programmer(j) {
                const actifs = Math.round(Math.min(7, cad * 0.75));
                for (let k = 0; k < actifs; k++) {
                    const m = marcheurs[k];
                    m.b.avance(j, a.ctx.currentTime, (t, n) => {
                        a.choc(m.sol, t, m.force * i * (n % 2 ? 0.85 : 1), a.al.autour(0.05), m.pan, m.classe);
                        return (1 / m.cad) * a.al.autour(0.07);
                    });
                }
                b.avance(j, a.ctx.currentTime, (t) => {
                    if (cad <= 0)
                        return 0.5;
                    const vers = a.pan(a.al.entre(-1, 1), a.al.suivant() < 0.3 ? proche : lointain);
                    const g = a.al.entre(0.15, 0.7) * i;
                    const x = a.al.suivant();
                    if (x < 0.2)
                        for (let k = 0; k < 6; k++)
                            a.choc('dent', t + k * a.al.entre(0.05, 0.07), g, a.al.entre(0.6, 1.2), vers);
                    else if (x < 0.34)
                        a.choc('jet_vapeur_bref', t, g * 0.45, a.al.entre(1.1, 2.4), vers);
                    else if (x < 0.5)
                        a.choc('maillon', t, g, a.al.entre(0.6, 1.2), vers);
                    else if (x < 0.64)
                        a.choc('rivet', t, g * 0.35, a.al.entre(0.7, 1.3), vers);
                    else if (x < 0.72)
                        a.choc('choc_tole', t, g * 0.25, a.al.entre(0.9, 1.6), vers);
                    else if (x < 0.8)
                        a.choc('marteau_leger', t, g * 0.25, a.al.entre(0.7, 1.2), vers);
                    else if (x < 0.86)
                        a.choc('verin_course', t, g * 0.4, a.al.entre(1, 1.6), vers);
                    else {
                        const s = a.ctx.createBufferSource();
                        s.buffer = a.p.banque.murmure(a.al.entier(6));
                        s.playbackRate.value = a.al.entre(0.82, 1.15);
                        const v = a.gain(g * 0.4, vers);
                        s.connect(v);
                        s.onended = () => v.disconnect();
                        s.start(t);
                    }
                    return a.al.entre(0.3, 1.7) / Math.max(0.5, cad * 0.55);
                });
            },
            regler(n, t) {
                cad = borne(n.cadence, cad, 0, 30);
                i = borne(n.intensite, i, 0, 1);
                rumeur.gain.setTargetAtTime(0.05 * i, t, 0.5);
            },
        };
    }),
    vent: habille((a, r) => {
        let i = borne(r.intensite, 0.5, 0, 1);
        const corps = a.gain(0);
        const bande = a.filtre('bandpass', 380, 0.7, a.pan(-0.3, corps));
        const bande2 = a.filtre('bandpass', 620, 1.1, a.pan(0.4, corps));
        a.tourne('vent', 1, bande);
        a.tourne('vent', 1.13, bande2);
        // l'air qui siffle entre deux tôles, seulement dans les rafales
        const siffle = a.gain(0);
        const note = a.filtre('bandpass', 1150, 24, a.pan(a.al.entre(-0.6, 0.6), siffle));
        a.tourne('vent', 1.7, note);
        const f1 = new Errance(bande.frequency, a.al, a.p.t0, 260 + 320 * i, 0.4, 1.6);
        const f2 = new Errance(bande2.frequency, a.al, a.p.t0, 480 + 500 * i, 0.45, 1.1);
        const fn = new Errance(note.frequency, a.al, a.p.t0, 1150, 0.18, 0.9);
        const rafale = new Battue(a.p.t0);
        return {
            programmer(j) {
                f1.avance(j);
                f2.avance(j);
                fn.avance(j);
                rafale.avance(j, a.ctx.currentTime, (t) => {
                    const d = a.al.entre(0.8, 3.2);
                    const x = Math.pow(a.al.suivant(), 1.6);
                    corps.gain.setTargetAtTime((0.25 + 1.5 * x) * (0.3 + 0.7 * i), t, d * 0.3);
                    siffle.gain.setTargetAtTime(x > 0.45 ? 1.6 * x * i : 0, t, d * 0.25);
                    return d;
                });
            },
            regler(n) {
                i = borne(n.intensite, i, 0, 1);
                f1.base = 260 + 320 * i;
                f2.base = 480 + 500 * i;
            },
        };
    }),
    grondement: habille((a, r) => {
        let i = borne(r.intensite, 0.7, 0, 1);
        const sortie = a.gain(0.2 + 0.8 * i);
        const s1 = a.tourne('grondement', 1, a.pan(-0.25, sortie));
        a.tourne('grondement', 0.79, a.pan(0.25, sortie));
        const eg = new Errance(sortie.gain, a.al, a.p.t0, 0.2 + 0.8 * i, 0.15, 1.8);
        return {
            programmer(j) { eg.avance(j); },
            regler(n, t) {
                i = borne(n.intensite, i, 0, 1);
                eg.base = 0.2 + 0.8 * i;
                if (n.hauteur)
                    s1.playbackRate.setTargetAtTime(n.hauteur, t, 0.5);
            },
        };
    }),
    conduites: habille((a, r) => {
        let i = borne(r.intensite, 0.7, 0, 1);
        const sortie = a.gain(i);
        const a1 = a.filtre('bandpass', 900, 2.2, a.pan(-0.6, sortie));
        const a2 = a.filtre('bandpass', 2100, 3, a.pan(0.65, sortie));
        a.tourne('vapeur', 0.55, a1);
        a.tourne('vapeur', 0.83, a.gain(0.6, a2));
        const e1 = new Errance(a1.frequency, a.al, a.p.t0, 800, 0.35, 0.9);
        const e2 = new Errance(a2.frequency, a.al, a.p.t0, 2100, 0.3, 0.7);
        const coups = new Battue(a.p.t0 + 1);
        return {
            programmer(j) {
                e1.avance(j);
                e2.avance(j);
                // coups de bélier et dilatations
                coups.avance(j, a.ctx.currentTime, (t) => {
                    const vers = a.pan(a.al.entre(-0.8, 0.8), sortie);
                    if (a.al.suivant() < 0.55)
                        a.choc('choc_tuyau', t, a.al.entre(0.06, 0.25), a.al.entre(0.55, 1.3), vers);
                    else
                        a.choc('jet_vapeur_bref', t, a.al.entre(0.1, 0.4), a.al.entre(0.9, 1.8), vers);
                    return a.al.entre(1.5, 6);
                });
            },
            regler(n, t) { i = borne(n.intensite, i, 0, 1); sortie.gain.setTargetAtTime(i, t, 0.4); },
        };
    }),
    lointain: habille((a, r) => {
        let i = borne(r.intensite, 0.7, 0, 1);
        const air = a.filtre('lowpass', 1500, 0.5, a.p.sortie);
        const b = new Battue(a.p.t0 + a.al.entre(0.2, 1.5));
        return {
            programmer(j) {
                b.avance(j, a.ctx.currentTime, (t) => {
                    const vers = a.pan(a.al.entre(-0.95, 0.95), air);
                    const g = a.al.entre(0.12, 0.42) * i;
                    const x = a.al.suivant();
                    if (x < 0.22) {
                        const p = a.al.entre(0.45, 0.8);
                        for (let k = 0; k < 3 + a.al.entier(5); k++)
                            a.choc('marteau_lourd', t + k * p * a.al.autour(0.05), g * 0.8, a.al.autour(0.05), vers);
                    }
                    else if (x < 0.34)
                        a.choc('pilon', t, g, a.al.entre(0.8, 1), vers);
                    else if (x < 0.46)
                        a.choc('rivetage', t, g * 0.6, a.al.autour(0.1), vers);
                    else if (x < 0.55)
                        a.choc('cloche_tram', t, g * 0.55, a.al.autour(0.03), vers);
                    else if (x < 0.59)
                        a.choc('cor_colosse', t, g * 0.8, a.al.entre(0.92, 1.05), vers);
                    else if (x < 0.72)
                        a.choc('porte_fonte_claque', t, g * 0.6, a.al.entre(0.8, 1.2), vers);
                    else if (x < 0.86)
                        a.choc('choc_tuyau', t, g * 0.7, a.al.entre(0.5, 1.1), vers);
                    else
                        a.choc('purge', t, g * 0.6, a.al.entre(0.8, 1.2), vers);
                    return a.al.entre(1.4, 6.5) / (0.4 + i);
                });
            },
            regler(n) { i = borne(n.intensite, i, 0, 1); },
        };
    }),
};

};
M['./catalogue'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.NOMS_SONS = exports.estNappe = exports.estCoup = exports.NAPPES = exports.COUPS = void 0;
// Liste de tous les sons : recette, niveau, distance de référence, réverbération, priorité.
const P = require("./percussions");
const S = require("./souffles");
const coup = (recettes, variantes, niveau, portee, envoi, priorite, cadence = 1, gigue = 0.1, crete = 0.9) => ({ recettes: Array.isArray(recettes) ? recettes : [recettes], variantes, niveau, portee, envoi, priorite, cadence, gigue, crete });
const lesPas = (s) => [P.pas(s, 0), P.pas(s, 1), P.pas(s, 2)];
exports.COUPS = {
    marteau_leger: coup(P.marteauLeger, 5, 0.6, 5, 0.35, 5, 1.7, 0.12),
    marteau_lourd: coup(P.marteauLourd, 4, 0.75, 8, 0.4, 6, 0.8, 0.1),
    pilon: coup(P.pilon, 3, 1.0, 18, 0.45, 8, 0.38, 0.05),
    rivet: coup(P.rivet, 5, 0.55, 6, 0.35, 4, 6, 0.15),
    rivetage: coup(P.rivetage, 3, 0.65, 8, 0.35, 5, 0.3, 0.3),
    pas_pave: coup(lesPas('pave'), 4, 0.55, 2, 0.2, 3, 1.7, 0.08),
    pas_tole: coup(lesPas('tole'), 4, 0.45, 2.5, 0.3, 3, 1.7, 0.08),
    pas_grille: coup(lesPas('grille'), 4, 0.42, 2.5, 0.3, 3, 1.7, 0.08),
    pas_escalier: coup(lesPas('escalier'), 4, 0.48, 2.5, 0.35, 3, 1.5, 0.08),
    crampons: coup(P.crampons, 5, 0.4, 2, 0.15, 3, 1.5, 0.12),
    goutte: { ...coup(P.goutte, 6, 0.3, 1.5, 0.6, 1, 0.9, 0.75), etendue: 0.3, epars: 0.8 },
    tampon: coup(P.tamponLivret, 3, 0.65, 2, 0.2, 7, 0.4, 0.15),
    guichet: coup(P.guichet, 3, 0.55, 2.5, 0.25, 6, 0.3, 0.2),
    porte_fonte: coup(P.porteFonte, 3, 0.7, 5, 0.4, 6, 0.2, 0.2),
    porte_fonte_claque: coup(P.porteClaque, 3, 0.9, 8, 0.5, 7, 0.2, 0.2),
    cloche_tram: coup(P.clocheTram, 2, 0.55, 14, 0.35, 7, 0.25, 0.3),
    choc_tole: coup(P.chocTole, 4, 0.6, 5, 0.4, 4, 0.7, 0.4),
    choc_tuyau: coup(P.chocTuyau, 4, 0.55, 6, 0.45, 4, 1.4, 0.35),
    choc_grille: coup(P.chocGrille, 3, 0.55, 4, 0.35, 4, 0.7, 0.4),
    jet_vapeur_bref: coup(S.jetVapeur, 4, 0.55, 5, 0.3, 4, 0.5, 0.4),
    soupape: coup(S.soupape, 2, 0.7, 10, 0.4, 7, 0.2, 0.3),
    purge: coup(S.purge, 3, 0.8, 10, 0.4, 7, 0.15, 0.3),
    coup_piston: coup(S.coupPiston, 8, 0.75, 12, 0.3, 6, 2.5, 0.03),
    verin_course: coup(S.verin, 3, 0.55, 4, 0.25, 4, 0.4, 0.2),
    vanne_tour: coup(S.volantVanne, 3, 0.55, 3, 0.3, 6, 0.3, 0.15),
    tube_pneumatique: coup(S.tubePneumatique, 3, 0.55, 4, 0.3, 5, 0.2, 0.3),
    pelletage: coup(P.pelletage, 3, 0.65, 5, 0.3, 4, 0.42, 0.12),
    arc_bref: coup(S.arcElectrique, 4, 0.5, 6, 0.3, 5, 0.7, 0.8),
    sirene_equipe: coup(S.sireneEquipe, 1, 0.85, 60, 0.45, 9, 0.1, 0.05),
    cor_colosse: coup(S.corColosse, 1, 0.95, 90, 0.5, 9, 0.1, 0.1),
    dent: coup(P.dent, 8, 0.24, 2, 0.15, 2, 14, 0.06, 0.8),
    cliquet: coup(P.cliquet, 6, 0.4, 3, 0.2, 3, 7, 0.08),
    maillon: coup(P.maillon, 8, 0.25, 3, 0.2, 2, 12, 0.6, 0.8),
    tic: coup(P.battement(false), 4, 0.32, 1, 0.1, 3, 2.5, 0.004, 0.8),
    tac: coup(P.battement(true), 4, 0.3, 1, 0.1, 3, 2.5, 0.004, 0.8),
    coup_bielle: coup(P.coupBielle, 8, 0.5, 6, 0.3, 4, 3.2, 0.05),
    morceau_charbon: coup(P.bloc, 8, 0.25, 2, 0.15, 1, 6, 0.8, 0.8),
    contraction: { ...coup(P.contraction, 6, 0.36, 3, 0.4, 1, 1.1, 0.85, 0.7), etendue: 0.25, epars: 0.7 },
};
const nappe = (niveau, portee, envoi, priorite, duree = 3) => ({ niveau, portee, envoi, priorite, duree });
exports.NAPPES = {
    jet_vapeur: nappe(0.5, 5, 0.3, 4, 1.5),
    fuite: nappe(0.3, 2.5, 0.2, 3, 3),
    piston: nappe(0.8, 12, 0.3, 7, 4),
    bielle: nappe(0.65, 6, 0.25, 5, 4),
    engrenage: nappe(0.6, 2.5, 0.15, 3, 3),
    echappement: nappe(0.8, 1, 0.1, 4, 3),
    treuil: nappe(0.6, 5, 0.3, 5, 3),
    dynamo: nappe(0.4, 4, 0.2, 4, 3),
    foyer: nappe(0.6, 3, 0.2, 5, 4),
    arc_electrique: nappe(0.45, 6, 0.3, 5, 1.5),
    verin: nappe(1.0, 4, 0.25, 4, 1.75),
    volant_vanne: nappe(1.0, 3, 0.3, 6, 2.7),
    foule: nappe(1.0, 8, 0.45, 4, 6),
    vent: nappe(1.0, 10, 0.1, 3, 6),
    grondement: nappe(0.34, 30, 0.05, 3, 6),
    conduites: nappe(0.6, 8, 0.4, 2, 6),
    lointain: nappe(1.1, 20, 0.8, 2, 12),
};
const estCoup = (nom) => Object.prototype.hasOwnProperty.call(exports.COUPS, nom);
exports.estCoup = estCoup;
const estNappe = (nom) => Object.prototype.hasOwnProperty.call(exports.NAPPES, nom);
exports.estNappe = estNappe;
/** Tous les noms jouables, pour les outils. */
exports.NOMS_SONS = [...Object.keys(exports.COUPS), ...Object.keys(exports.NAPPES)];

};
M['./dsp'] = (module, exports, require) => {
"use strict";
// Outils de calcul sonore : hasard, modes amortis, filtres, enveloppes. Aucun nœud Web Audio ici.
Object.defineProperty(exports, "__esModule", { value: true });
exports.Alea = void 0;
exports.graineDe = graineDe;
exports.vide = vide;
exports.bruit = bruit;
exports.bruitBrun = bruitBrun;
exports.marche = marche;
exports.ajoute = ajoute;
exports.gain = gain;
exports.enveloppe = enveloppe;
exports.percussif = percussif;
exports.filtre = filtre;
exports.contact = contact;
exports.resonne = resonne;
exports.varie = varie;
exports.grain = grain;
exports.crete = crete;
exports.normalise = normalise;
exports.bords = bords;
exports.boucleSansCouture = boucleSansCouture;
exports.sansContinu = sansContinu;
exports.sature = sature;
/** Hasard reproductible (mulberry32). */
class Alea {
    etat;
    constructor(graine) { this.etat = graine >>> 0; }
    suivant() {
        let t = (this.etat = (this.etat + 0x6d2b79f5) >>> 0);
        t = Math.imul(t ^ (t >>> 15), t | 1);
        t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    }
    /** Valeur entre a et b. */
    entre(a, b) { return a + (b - a) * this.suivant(); }
    /** Facteur 1 ± p, pour les micro-variations. */
    autour(p) { return 1 + p * (2 * this.suivant() - 1); }
    entier(n) { return Math.floor(this.suivant() * n); }
}
exports.Alea = Alea;
function graineDe(texte) {
    let h = 2166136261;
    for (let i = 0; i < texte.length; i++)
        h = Math.imul(h ^ texte.charCodeAt(i), 16777619);
    return h >>> 0;
}
function vide(sr, duree) {
    return new Float32Array(Math.max(1, Math.round(sr * duree)));
}
function bruit(n, alea) {
    const s = new Float32Array(n);
    for (let i = 0; i < n; i++)
        s[i] = alea.suivant() * 2 - 1;
    return s;
}
/** Bruit brun (grave), centré. */
function bruitBrun(n, alea) {
    const s = new Float32Array(n);
    let v = 0;
    for (let i = 0; i < n; i++) {
        v = v * 0.996 + (alea.suivant() * 2 - 1) * 0.09;
        s[i] = v;
    }
    return s;
}
/** Courbe aléatoire lisse entre -1 et 1, un nouveau point tous les `pas` secondes (irrégulier). */
function marche(n, sr, alea, pas) {
    const s = new Float32Array(n);
    let a = alea.entre(-1, 1);
    let i = 0;
    while (i < n) {
        const b = alea.entre(-1, 1);
        const long = Math.max(2, Math.round(pas * sr * alea.entre(0.5, 1.5)));
        for (let k = 0; k < long && i < n; k++, i++) {
            const x = k / long;
            s[i] = a + (b - a) * x * x * (3 - 2 * x);
        }
        a = b;
    }
    return s;
}
function ajoute(dest, src, sr, debut = 0, gain = 1) {
    const d = Math.round(debut * sr);
    const fin = Math.min(src.length, dest.length - d);
    for (let i = Math.max(0, -d); i < fin; i++)
        dest[d + i] = dest[d + i] + src[i] * gain;
}
function gain(s, g) {
    for (let i = 0; i < s.length; i++)
        s[i] = s[i] * g;
    return s;
}
/** Multiplie par une enveloppe fonction du temps en secondes. */
function enveloppe(s, sr, f) {
    const bloc = 16;
    let a = f(0);
    for (let i = 0; i < s.length; i += bloc) {
        const b = f((i + bloc) / sr);
        const fin = Math.min(bloc, s.length - i);
        for (let k = 0; k < fin; k++)
            s[i + k] = s[i + k] * (a + ((b - a) * k) / bloc);
        a = b;
    }
    return s;
}
/** Attaque puis chute exponentielle (t60 en secondes). */
function percussif(attaque, t60) {
    return (t) => (t < attaque ? t / attaque : Math.exp((-6.9 * (t - attaque)) / t60));
}
/** Biquad (formules RBJ). La fréquence peut suivre le temps. */
function filtre(s, sr, genre, f, q = 0.707, db = 0) {
    let b0 = 1, b1 = 0, b2 = 0, a1 = 0, a2 = 0;
    const regle = (freq) => {
        const w = (2 * Math.PI * Math.min(sr * 0.45, Math.max(10, freq))) / sr;
        const c = Math.cos(w);
        const al = Math.sin(w) / (2 * q);
        let a0 = 1 + al;
        if (genre === 'bas') {
            b0 = (1 - c) / 2;
            b1 = 1 - c;
            b2 = b0;
            a1 = -2 * c;
            a2 = 1 - al;
        }
        else if (genre === 'haut') {
            b0 = (1 + c) / 2;
            b1 = -(1 + c);
            b2 = b0;
            a1 = -2 * c;
            a2 = 1 - al;
        }
        else if (genre === 'bande') {
            b0 = al;
            b1 = 0;
            b2 = -al;
            a1 = -2 * c;
            a2 = 1 - al;
        }
        else {
            const A = Math.pow(10, db / 40);
            a0 = 1 + al / A;
            b0 = 1 + al * A;
            b1 = -2 * c;
            b2 = 1 - al * A;
            a1 = -2 * c;
            a2 = 1 - al / A;
        }
        b0 /= a0;
        b1 /= a0;
        b2 /= a0;
        a1 /= a0;
        a2 /= a0;
    };
    const mobile = typeof f === 'function';
    if (!mobile)
        regle(f);
    let x1 = 0, x2 = 0, y1 = 0, y2 = 0;
    for (let i = 0; i < s.length; i++) {
        if (mobile && (i & 63) === 0)
            regle(f(i / sr));
        const x = s[i];
        const y = b0 * x + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2;
        x2 = x1;
        x1 = x;
        y2 = y1;
        y1 = y;
        s[i] = y;
    }
    return s;
}
/** Force de contact d'un choc : demi-cosinus d'aire unité. Plus le contact est long, plus le son est sourd. */
function contact(sr, duree) {
    const n = Math.max(1, Math.round(sr * duree));
    const s = new Float32Array(n);
    let somme = 0;
    for (let i = 0; i < n; i++) {
        s[i] = 1 - Math.cos((2 * Math.PI * (i + 0.5)) / n);
        somme += s[i];
    }
    return gain(s, 1 / somme);
}
/** Fait sonner des résonateurs amortis excités par `force` à partir de `debut`. */
function resonne(dest, sr, debut, modes, force, g = 1) {
    const d = Math.max(0, Math.round(debut * sr));
    const L = force.length;
    for (const [f, a, t60] of modes) {
        if (f >= sr * 0.45 || f <= 0)
            continue;
        const w = (2 * Math.PI * f) / sr;
        const r = Math.exp(-6.9 / (t60 * sr));
        const c1 = 2 * r * Math.cos(w);
        const c2 = r * r;
        const k = a * g * Math.sin(w);
        const fin = Math.min(dest.length - d, L + Math.round(t60 * sr));
        let y1 = 0, y2 = 0;
        for (let i = 0; i < fin; i++) {
            const y = c1 * y1 - c2 * y2 + (i < L ? force[i] * k : 0);
            y2 = y1;
            y1 = y;
            dest[d + i] = dest[d + i] + y;
        }
    }
}
/** Décale légèrement fréquences, amplitudes et durées : deux frappes ne sont jamais identiques. */
function varie(modes, alea, pf = 0.006, pa = 0.35, pt = 0.2) {
    return modes.map(([f, a, t]) => [f * alea.autour(pf), a * alea.autour(pa), t * alea.autour(pt)]);
}
/** Rafale de bruit filtré : le grain du contact. */
function grain(sr, alea, duree, f, q, attaque = 0.0008) {
    const s = bruit(Math.round(sr * duree), alea);
    filtre(s, sr, 'bande', f, q);
    return enveloppe(s, sr, percussif(attaque, duree * 0.9));
}
function crete(s) {
    let m = 0;
    for (let i = 0; i < s.length; i++) {
        const v = Math.abs(s[i]);
        if (v > m)
            m = v;
    }
    return m;
}
function normalise(s, cible = 0.9) {
    const m = crete(s);
    return m > 0 ? gain(s, cible / m) : s;
}
/** Fondu à l'entrée (très court) et à la sortie, pour éviter les clics. */
function bords(s, sr, sortie = 0.02, entree = 0.0005) {
    const ne = Math.min(s.length, Math.round(sr * entree));
    for (let i = 0; i < ne; i++)
        s[i] = s[i] * (i / ne);
    const ns = Math.min(s.length, Math.round(sr * sortie));
    for (let i = 0; i < ns; i++)
        s[s.length - 1 - i] = s[s.length - 1 - i] * (i / ns);
    return s;
}
/** Replie la fin sur le début (fondu à puissance constante) : boucle sans couture. */
function boucleSansCouture(s, sr, fondu = 0.5) {
    const nf = Math.round(sr * fondu);
    const n = s.length - nf;
    const out = s.slice(0, n);
    for (let i = 0; i < nf; i++) {
        const x = (i / nf) * (Math.PI / 2);
        out[i] = s[i] * Math.sin(x) + s[n + i] * Math.cos(x);
    }
    return out;
}
/** Retire la composante continue et les infrasons. */
function sansContinu(s, sr, f = 18) {
    return filtre(s, sr, 'haut', f, 0.707);
}
/** Saturation douce, pour grossir un son sans l'écrêter. */
function sature(s, k) {
    const d = Math.tanh(k);
    for (let i = 0; i < s.length; i++)
        s[i] = Math.tanh(s[i] * k) / d;
    return s;
}

};
M['./index'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.synthetiserVoix = exports.syllabes = exports.lireChiffres = exports.enLettres = exports.decouper = exports.analyser = exports.VOIX = exports.LIEUX = exports.lieuDe = exports.hauteurSireneStrate = exports.dosage = exports.activite = exports.NAPPES = exports.COUPS = exports.NOMS_SONS = exports.VOIX_MAX = exports.MoteurSon = exports.Son = void 0;
// Point d'entrée du son (contrat, section 6). Tout est synthétisé, rien n'est téléchargé.
const moteur_1 = require("./moteur");
const voix_1 = require("./voix");
let moteur = null;
let attente = null;
let prete = false;
/** Un contexte fourni par le jeu reste à lui : on ne le ferme pas. */
let aMoi = true;
/** Sans moteur, la réplique garde sa durée : les sous-titres marchent quand même. */
function muet(texte, voix, o = {}) {
    const { syllabes, duree } = (0, voix_1.decouper)(texte, (0, voix_1.timbreDe)(voix), o.graine, o.ton);
    const v = o.hauteur ?? 1;
    return Object.assign({ duree: duree / v, syllabes: syllabes.map((s) => ({ ...s, debut: s.debut / v, duree: s.duree / v })) }, moteur_1.INERTE);
}
exports.Son = {
    /** À appeler depuis un geste du joueur (clic, touche). La promesse se résout quand tout est calculé. */
    demarrer(options = {}) {
        if (moteur) {
            void moteur.ctx.resume?.();
            return attente;
        }
        aMoi = !options.contexte;
        const ctx = options.contexte ?? new AudioContext({ latencyHint: 'interactive' });
        void ctx.resume();
        const m = new moteur_1.MoteurSon(ctx, options);
        moteur = m;
        m.demarrerHorloge();
        attente = m.preparer().then(() => { if (moteur === m)
            prete = true; });
        return attente;
    },
    /** Vrai quand la banque et les réverbérations sont calculées. */
    get pret() { return prete; },
    get moteur() { return moteur; },
    jouer(nom, options) { return moteur ? moteur.jouer(nom, options) : moteur_1.INERTE; },
    boucle(nom, options) { return moteur ? moteur.boucle(nom, options) : moteur_1.INERTE; },
    ambiance(etat) { moteur?.ambiance(etat); },
    parler(texte, voix, position, options) {
        return moteur ? moteur.parler(texte, voix, position, options) : muet(texte, voix, options);
    },
    preparerParole(texte, voix, ton, graine) { moteur?.preparerParole(texte, voix, ton, graine); },
    ecouteur(position, avant, haut) { moteur?.ecouteur(position, avant, haut); },
    couperAmbiance() { moteur?.couperAmbiance(); },
    reverberation(lieu) { moteur?.reverberation(lieu); },
    volume(v) { moteur?.volume(v); },
    volumeAmbiance(v) { moteur?.volumeAmbiance(v); },
    volumeEffets(v) { moteur?.volumeEffets(v); },
    stats() { return moteur?.stats() ?? null; },
    arreter() {
        if (!moteur)
            return;
        moteur.arreter();
        if (aMoi)
            void moteur.ctx.close?.();
        moteur = null;
        attente = null;
        prete = false;
    },
};
var moteur_2 = require("./moteur");
Object.defineProperty(exports, "MoteurSon", { enumerable: true, get: function () { return moteur_2.MoteurSon; } });
Object.defineProperty(exports, "VOIX_MAX", { enumerable: true, get: function () { return moteur_2.VOIX_MAX; } });
var catalogue_1 = require("./catalogue");
Object.defineProperty(exports, "NOMS_SONS", { enumerable: true, get: function () { return catalogue_1.NOMS_SONS; } });
Object.defineProperty(exports, "COUPS", { enumerable: true, get: function () { return catalogue_1.COUPS; } });
Object.defineProperty(exports, "NAPPES", { enumerable: true, get: function () { return catalogue_1.NAPPES; } });
var ambiance_1 = require("./ambiance");
Object.defineProperty(exports, "activite", { enumerable: true, get: function () { return ambiance_1.activite; } });
Object.defineProperty(exports, "dosage", { enumerable: true, get: function () { return ambiance_1.dosage; } });
Object.defineProperty(exports, "hauteurSireneStrate", { enumerable: true, get: function () { return ambiance_1.hauteurSireneStrate; } });
Object.defineProperty(exports, "lieuDe", { enumerable: true, get: function () { return ambiance_1.lieuDe; } });
var reverbe_1 = require("./reverbe");
Object.defineProperty(exports, "LIEUX", { enumerable: true, get: function () { return reverbe_1.LIEUX; } });
var voix_2 = require("./voix");
Object.defineProperty(exports, "VOIX", { enumerable: true, get: function () { return voix_2.VOIX; } });
Object.defineProperty(exports, "analyser", { enumerable: true, get: function () { return voix_2.analyser; } });
Object.defineProperty(exports, "decouper", { enumerable: true, get: function () { return voix_2.decouper; } });
Object.defineProperty(exports, "enLettres", { enumerable: true, get: function () { return voix_2.enLettres; } });
Object.defineProperty(exports, "lireChiffres", { enumerable: true, get: function () { return voix_2.lireChiffres; } });
Object.defineProperty(exports, "syllabes", { enumerable: true, get: function () { return voix_2.syllabes; } });
Object.defineProperty(exports, "synthetiserVoix", { enumerable: true, get: function () { return voix_2.synthetiserVoix; } });

};
M['./matieres'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.MATIERES = void 0;
// Matières continues calculées une fois, repliées sans couture ; les nœuds les font ensuite varier.
const dsp_1 = require("./dsp");
const souffles_1 = require("./souffles");
const percussions_1 = require("./percussions");
const cale = (s, c = 0.7) => (0, dsp_1.gain)(s, c / Math.max(1e-6, (0, dsp_1.crete)(s)));
exports.MATIERES = {
    vapeur(sr, al) {
        return cale((0, dsp_1.boucleSansCouture)((0, souffles_1.vapeur)(sr, al, 6.9, 2500), sr, 0.6));
    },
    fuite(sr, al) {
        const s = (0, dsp_1.bruit)(Math.round(sr * 5.9), al);
        const m = (0, dsp_1.marche)(s.length, sr, al, 0.014);
        const lent = (0, dsp_1.marche)(s.length, sr, al, 0.3);
        for (let i = 0; i < s.length; i++)
            s[i] = s[i] * Math.max(0.1, 1 + 0.4 * m[i] + 0.3 * lent[i]);
        (0, dsp_1.filtre)(s, sr, 'haut', 2600, 0.7);
        // le sifflement d'une lèvre de joint, qui cherche sa note
        const sif = s.slice();
        const f = (0, dsp_1.marche)(s.length, sr, al, 0.45);
        (0, dsp_1.filtre)(sif, sr, 'bande', (t) => 4700 + 380 * f[Math.min(f.length - 1, Math.round(t * sr))], 22);
        (0, dsp_1.ajoute)(s, sif, sr, 0, 3);
        return cale((0, dsp_1.boucleSansCouture)(s, sr, 0.5));
    },
    foyer(sr, al) {
        const s = (0, dsp_1.bruitBrun)(Math.round(sr * 8.3), al);
        (0, dsp_1.filtre)(s, sr, 'bas', 420, 0.7);
        (0, dsp_1.sansContinu)(s, sr, 35);
        const m = (0, dsp_1.marche)(s.length, sr, al, 0.085);
        const n = (0, dsp_1.marche)(s.length, sr, al, 0.6);
        for (let i = 0; i < s.length; i++)
            s[i] = s[i] * Math.max(0.15, 1 + 0.55 * m[i] + 0.25 * n[i]);
        cale(s, 0.6);
        // le tirage : l'air aspiré sous la grille
        const tirage = (0, dsp_1.bruit)(s.length, al);
        const d = (0, dsp_1.marche)(s.length, sr, al, 0.22);
        (0, dsp_1.filtre)(tirage, sr, 'bande', (t) => 760 + 260 * d[Math.min(d.length - 1, Math.round(t * sr))], 1.3);
        (0, dsp_1.ajoute)(s, tirage, sr, 0, 0.11);
        return cale((0, dsp_1.boucleSansCouture)(s, sr, 0.8));
    },
    dynamo(sr, al) {
        const duree = 5.6;
        const s = (0, dsp_1.vide)(sr, duree);
        const n = s.length;
        // arbre à 23,4 tr/s : balourd, lames du collecteur, encoches. Chaque partiel respire à part.
        const rot = 23.4;
        const bloc = 64;
        for (const [h, a] of [[2, 0.4], [3, 0.2], [5, 0.12], [11, 0.1], [12.02, 0.14], [24.05, 0.08], [36, 0.09], [36.11, 0.06]]) {
            // l'amplitude et le régime ne sont recalculés que tous les 64 échantillons
            const m = (0, dsp_1.marche)(Math.ceil(n / bloc), sr / bloc, al, al.entre(0.09, 0.4));
            const j = (0, dsp_1.marche)(Math.ceil(n / bloc), sr / bloc, al, 0.05);
            let ph = al.entre(0, 6.28);
            let x = Math.sin(ph), y = Math.cos(ph);
            for (let k = 0; k < m.length; k++) {
                const w = (2 * Math.PI * rot * h * (1 + 0.005 * j[k])) / sr;
                const c = Math.cos(w), d = Math.sin(w);
                const g = a * Math.max(0, 0.65 + 0.6 * m[k]);
                const fin = Math.min(n, (k + 1) * bloc);
                for (let i = k * bloc; i < fin; i++) {
                    s[i] = s[i] + x * g;
                    const t = x * c + y * d;
                    y = y * c - x * d;
                    x = t;
                }
                ph += w * bloc;
            }
        }
        // les balais crépitent à chaque lame
        let t = 0;
        while (t < duree) {
            const i = Math.round(t * sr);
            const a = Math.pow(al.suivant(), 3) * 1.7;
            for (let k = 0; k < 40 && i + k < n; k++)
                s[i + k] = s[i + k] + a * (al.suivant() - 0.5) * Math.exp(-k / 11);
            t += (1 / (rot * 36)) * al.entre(0.5, 2.2);
        }
        const air = (0, dsp_1.bruit)(n, al);
        (0, dsp_1.filtre)(air, sr, 'bande', 720, 0.6);
        const b = (0, dsp_1.marche)(n, sr, al, 1 / rot);
        for (let i = 0; i < n; i++)
            air[i] = air[i] * (0.75 + 0.45 * b[i]);
        (0, dsp_1.ajoute)(s, air, sr, 0, 1.0);
        // le bâti de fonte répond
        const bati = s.slice();
        (0, dsp_1.filtre)(bati, sr, 'bande', 187, 7);
        (0, dsp_1.ajoute)(s, bati, sr, 0, 0.7);
        return cale((0, dsp_1.boucleSansCouture)(s, sr, 0.4));
    },
    vent(sr, al) {
        // bruit rose approché
        const s = (0, dsp_1.bruit)(Math.round(sr * 9.7), al);
        let a = 0, b = 0, c = 0;
        for (let i = 0; i < s.length; i++) {
            const w = s[i];
            a = 0.99765 * a + w * 0.099046;
            b = 0.963 * b + w * 0.2965164;
            c = 0.57 * c + w * 1.0526913;
            s[i] = a + b + c + w * 0.1848;
        }
        (0, dsp_1.sansContinu)(s, sr, 45);
        return cale((0, dsp_1.boucleSansCouture)(s, sr, 1.2));
    },
    grondement(sr, al) {
        const s = (0, dsp_1.bruitBrun)(Math.round(sr * 11.3), al);
        (0, dsp_1.filtre)(s, sr, 'bas', 130, 0.8);
        (0, dsp_1.sansContinu)(s, sr, 26);
        const m = (0, dsp_1.marche)(s.length, sr, al, 0.7);
        for (let i = 0; i < s.length; i++)
            s[i] = s[i] * (1 + 0.4 * m[i]);
        cale(s, 0.5);
        // pompes et pilons de la Chaudière-mère, à travers la roche
        let t = 0.3;
        while (t < 10.6) {
            const g = al.entre(0.04, 0.16);
            (0, dsp_1.resonne)(s, sr, t, [[al.entre(34, 44), 1, 0.8], [al.entre(55, 70), 0.6, 0.6], [al.entre(105, 150), 0.25, 0.35]], (0, dsp_1.contact)(sr, al.entre(0.012, 0.03)), g);
            t += al.entre(0.45, 1.6);
        }
        // la masse des conduites : un souffle moyen très sourd
        const c = (0, dsp_1.bruit)(s.length, al);
        (0, dsp_1.filtre)(c, sr, 'bande', 240, 0.7);
        (0, dsp_1.ajoute)(s, c, sr, 0, 0.09);
        return cale((0, dsp_1.boucleSansCouture)(s, sr, 1.5));
    },
    frottement(sr, al) {
        const s = (0, dsp_1.bruit)(Math.round(sr * 4.7), al);
        const m = (0, dsp_1.marche)(s.length, sr, al, 0.006);
        const n = (0, dsp_1.marche)(s.length, sr, al, 0.11);
        for (let i = 0; i < s.length; i++)
            s[i] = s[i] * Math.max(0, 0.6 + 0.6 * m[i] + 0.35 * n[i]);
        (0, dsp_1.filtre)(s, sr, 'bande', 1500, 0.8);
        (0, dsp_1.filtre)(s, sr, 'pic', 640, 6, 9);
        (0, dsp_1.filtre)(s, sr, 'pic', 2750, 8, 7);
        return cale((0, dsp_1.boucleSansCouture)(s, sr, 0.4));
    },
    dents(sr, al) {
        // train de dents à 80 par seconde ; une roue de 23 dents, excentrée, avec une dent usée
        const s = (0, dsp_1.vide)(sr, 4.6);
        const coups = [0, 1, 2, 3, 4].map((v) => (0, percussions_1.dent)(sr, al, v));
        let t = 0;
        for (let k = 0; t < 4.55; k++) {
            const x = (k % 23) / 23;
            let g = 0.62 + 0.28 * Math.sin(2 * Math.PI * x) + al.entre(-0.14, 0.14);
            if (k % 23 === 7)
                g *= 1.7;
            (0, dsp_1.ajoute)(s, coups[al.entier(5)], sr, t, g);
            t += (1 / 80) * (1 + 0.07 * Math.sin(2 * Math.PI * x + 1) + al.entre(-0.05, 0.05));
        }
        return cale((0, dsp_1.boucleSansCouture)(s, sr, 0.3));
    },
    arc(sr, al) {
        return cale((0, dsp_1.boucleSansCouture)((0, souffles_1.arc)(sr, al, 5.3), sr, 0.3));
    },
};

};
M['./moteur'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.MoteurSon = exports.INERTE = exports.VOIX_MAX = void 0;
// Le moteur : voix limitées et priorisées, spatialisation, réverbération, limiteur.
const dsp_1 = require("./dsp");
const banque_1 = require("./banque");
const ambiance_1 = require("./ambiance");
const ambiance_2 = require("./ambiance");
const boucles_1 = require("./boucles");
const catalogue_1 = require("./catalogue");
const reverbe_1 = require("./reverbe");
const spatial_1 = require("./spatial");
const voix_1 = require("./voix");
exports.VOIX_MAX = 48;
/** Niveau de l'ambiance sous les bruitages, et ce qu'il en reste quand un Ouvré parle tout près. */
const AMBIANCE = 0.75;
const SOUS_LA_VOIX = 0.42;
exports.INERTE = {
    nom: '', actif: false, audible: false, arreter() { }, position() { }, volume() { }, occlusion() { }, regler() { },
};
/** Courbe de sécurité : linéaire jusqu'à 0,7, puis s'écrase sans jamais dépasser 0,98. */
function courbe() {
    const c = new Float32Array(2049);
    for (let i = 0; i < c.length; i++) {
        const x = (i / 1024 - 1) * 3;
        const a = Math.abs(x);
        c[i] = Math.sign(x) * (a <= 0.7 ? a : 0.7 + 0.28 * Math.tanh((a - 0.7) / 0.28));
    }
    return c;
}
class MoteurSon {
    ctx;
    banque;
    melange;
    busEffets;
    busAmbiance;
    retrait;
    finParole = 0;
    reverbe;
    amb;
    voies = [];
    tombes = [];
    ecoute = [0, 0, 0];
    ecouteBouge = false;
    horloge = null;
    compte = 0;
    lieuForce = null;
    clefAmbiance = '';
    repliques = new Map();
    constructor(ctx, options = {}) {
        this.ctx = ctx;
        this.banque = new banque_1.Banque(ctx, options.graine ?? 417);
        this.melange = ctx.createGain();
        this.melange.gain.value = options.volume ?? 0.9;
        if (options.limiteur === false)
            this.melange.connect(ctx.destination);
        else {
            const lim = ctx.createDynamicsCompressor();
            lim.threshold.value = -3;
            lim.knee.value = 0;
            lim.ratio.value = 20;
            lim.attack.value = 0.002;
            lim.release.value = 0.22;
            // le compresseur du navigateur rajoute son propre gain : on le retire, puis on borne
            const rattrape = ctx.createGain();
            rattrape.gain.value = Math.pow(10, -(0.6 * 2.85) / 20) / 3;
            const forme = ctx.createWaveShaper();
            forme.curve = courbe();
            this.melange.connect(lim);
            lim.connect(rattrape);
            rattrape.connect(forme);
            forme.connect(ctx.destination);
        }
        this.busEffets = ctx.createGain();
        this.busEffets.connect(this.melange);
        this.busAmbiance = ctx.createGain();
        this.retrait = ctx.createGain();
        this.retrait.gain.value = AMBIANCE;
        this.busAmbiance.connect(this.retrait);
        this.retrait.connect(this.melange);
        this.reverbe = new reverbe_1.Reverbe(ctx, this.melange);
        this.reverbe.changer('rue', 0);
        this.amb = new ambiance_1.Ambiance(ctx, this.banque, this.busAmbiance, this.reverbe.entree);
    }
    /** Calcule banque et réverbérations par petites tranches. */
    async preparer(tranche = 10) {
        await this.banque.preparer(tranche);
        for (const l of reverbe_1.LIEUX) {
            await new Promise((r) => setTimeout(r, 0));
            this.reverbe.preparer(l);
        }
    }
    /** En temps réel : programme les évènements un peu à l'avance, dix fois par seconde. */
    demarrerHorloge() {
        if (this.horloge !== null)
            return;
        this.horloge = setInterval(() => {
            const cache = typeof document !== 'undefined' && document.hidden;
            this.programmer(this.ctx.currentTime + (cache ? 1.6 : 0.3));
        }, 90);
    }
    /** Programme tout jusqu'à l'instant donné. À appeler à la main en rendu hors ligne. */
    programmer(jusqua) {
        const t = this.ctx.currentTime;
        this.voies = this.voies.filter((v) => {
            if (v.morte)
                return false;
            if (v.fin > t)
                return true;
            this.faireTaire(v, 0.02);
            v.morte = true;
            return false;
        });
        this.tombes = this.tombes.filter((x) => {
            if (t < x.a)
                return true;
            x.chaine.liberer();
            return false;
        });
        this.arbitrer();
        if (this.ecouteBouge) {
            for (const v of this.voies)
                v.chaine?.actualiser(this.ecoute, t);
            this.ecouteBouge = false;
        }
        for (const v of this.voies)
            v.nappe?.programmer(Math.min(jusqua, v.fin - 0.02));
        this.amb.programmer(jusqua);
    }
    score(v) {
        return v.priorite + 4 * Math.min(1, (0, spatial_1.audibilite)(v, this.ecoute));
    }
    get budget() {
        return exports.VOIX_MAX - this.amb.nombre;
    }
    faireTaire(v, fondu) {
        const t = this.ctx.currentTime;
        if (v.chaine) {
            v.chaine.eteindre(t, fondu);
            this.tombes.push({ a: t + fondu * 2 + 0.05, chaine: v.chaine });
        }
        v.nappe?.arreter(t + fondu * 1.5);
        if (v.source) {
            try {
                v.source.stop(Math.max(t + fondu * 1.5, v.debut));
            }
            catch { /* déjà arrêtée */ }
        }
        v.chaine = null;
        v.nappe = null;
        v.source = null;
    }
    reveiller(v, fondu) {
        const t = Math.max(this.ctx.currentTime, v.debut);
        v.chaine = new spatial_1.Chaine(this.ctx, v, this.busEffets, this.reverbe.entree, this.ecoute, t);
        if (fondu > 0)
            v.chaine.apparaitre(t, fondu);
        v.nappe = v.fabrique(v.chaine.entree, t);
        if (v.fin < Infinity)
            v.chaine.entree.gain.setTargetAtTime(0, Math.max(t, v.fin - 0.25), 0.05);
    }
    /** Répartit les voix disponibles entre les nappes, des plus utiles aux moins utiles. */
    arbitrer() {
        const durables = this.voies.filter((v) => v.durable && !v.morte);
        if (!durables.length)
            return;
        let libres = this.budget - this.voies.filter((v) => !v.durable && !v.morte && v.chaine).length;
        durables.sort((a, b) => this.score(b) - this.score(a));
        const gardees = [];
        for (const v of durables) {
            const entendu = (0, spatial_1.audibilite)(v, this.ecoute) > (v.chaine ? 0.009 : 0.012);
            if (entendu && libres > 0) {
                libres--;
                gardees.push(v);
            }
            else if (v.chaine)
                this.faireTaire(v, 0.08);
        }
        for (const v of gardees)
            if (!v.chaine)
                this.reveiller(v, this.ctx.currentTime > v.debut + 0.05 ? 0.15 : 0);
    }
    /** Trouve une place pour un son bref, en volant la voix la moins utile. */
    place(neuve) {
        const t = neuve.debut;
        const occupees = this.voies.filter((v) => !v.morte && v.chaine && v.fin > t && v.debut <= t);
        if (occupees.length < this.budget)
            return true;
        let faible = occupees[0];
        for (const v of occupees)
            if (this.score(v) < this.score(faible))
                faible = v;
        if (this.score(faible) > this.score(neuve))
            return false;
        this.faireTaire(faible, 0.025);
        if (!faible.durable)
            faible.morte = true;
        return true;
    }
    voie(nom, o, base) {
        return {
            nom,
            position: o.position ? (0, spatial_1.vecteur)(o.position) : null,
            portee: o.portee ?? base.portee,
            envoi: o.envoi ?? base.envoi,
            priorite: o.priorite ?? base.priorite,
            niveau: base.niveau,
            volume: o.volume ?? 1,
            occlusion: o.occlusion ?? 0,
            debut: this.ctx.currentTime + (o.retard ?? 0),
            fin: Infinity,
            durable: false,
            morte: false,
            reglages: { ...(o.cadence !== undefined && { cadence: o.cadence }), ...(o.intensite !== undefined && { intensite: o.intensite }), ...(o.hauteur !== undefined && { hauteur: o.hauteur }), ...(o.poids !== undefined && { poids: o.poids }) },
            chaine: null, nappe: null, source: null, fabrique: null,
        };
    }
    poignee(v) {
        const moteur = this;
        return {
            nom: v.nom,
            get actif() { return !v.morte && v.fin > moteur.ctx.currentTime; },
            get audible() { return !!v.chaine && this.actif; },
            arreter(fondu = 0.15) {
                if (v.morte)
                    return;
                moteur.faireTaire(v, fondu);
                v.morte = true;
            },
            position(p) {
                const q = (0, spatial_1.vecteur)(p);
                if (v.position && (0, spatial_1.distance)(q, v.position) < 0.05)
                    return;
                if (v.chaine)
                    v.chaine.placer(q, moteur.ecoute, moteur.ctx.currentTime);
                else
                    v.position = q;
            },
            volume(x) { v.volume = x; v.chaine?.actualiser(moteur.ecoute, moteur.ctx.currentTime); },
            occlusion(o) { v.occlusion = Math.min(1, Math.max(0, o)); v.chaine?.actualiser(moteur.ecoute, moteur.ctx.currentTime); },
            regler(r) {
                Object.assign(v.reglages, r);
                v.nappe?.regler(r, moteur.ctx.currentTime);
                if (v.source && r.hauteur)
                    v.source.playbackRate.setTargetAtTime(r.hauteur, moteur.ctx.currentTime, 0.05);
            },
        };
    }
    lancer(v, tampon, vitesse) {
        v.fin = v.debut + tampon.duration / vitesse;
        if (!this.place(v))
            return false;
        v.chaine = new spatial_1.Chaine(this.ctx, v, this.busEffets, this.reverbe.entree, this.ecoute, v.debut);
        const s = this.ctx.createBufferSource();
        s.buffer = tampon;
        s.playbackRate.value = vitesse;
        s.connect(v.chaine.entree);
        const chaine = v.chaine;
        s.onended = () => { v.morte = true; chaine.liberer(); };
        s.start(v.debut);
        v.source = s;
        this.voies.push(v);
        return true;
    }
    /** Joue un son une fois. Une nappe est jouée pendant `duree` secondes. */
    jouer(nom, o = {}) {
        if ((0, catalogue_1.estNappe)(nom))
            return this.boucle(nom, { ...o, duree: o.duree ?? catalogue_1.NAPPES[nom].duree });
        if (!(0, catalogue_1.estCoup)(nom))
            return exports.INERTE;
        this.nettoyer();
        const fiche = catalogue_1.COUPS[nom];
        const v = this.voie(nom, o, fiche);
        const al = new dsp_1.Alea(this.banque.graine + ++this.compte * 7919);
        al.suivant();
        let classe = 0;
        let vitesse = (o.hauteur ?? 1) * al.autour(fiche.etendue ?? (nom.startsWith('sirene') || nom === 'cloche_tram' ? 0.004 : 0.03));
        if (fiche.recettes.length === 3) {
            const kg = o.poids ?? 145;
            classe = kg < 105 ? 0 : kg < 230 ? 1 : 2;
            vitesse *= Math.pow([80, 145, 350][classe] / kg, 0.12);
        }
        v.volume *= (o.intensite ?? 1) * al.autour(0.08);
        return this.lancer(v, this.banque.tirer(nom, al, classe), vitesse) ? this.poignee(v) : exports.INERTE;
    }
    /** Son continu (nappe) ou répété (son bref à une cadence). */
    boucle(nom, o = {}) {
        if (!(0, catalogue_1.estNappe)(nom) && !(0, catalogue_1.estCoup)(nom))
            return exports.INERTE;
        this.nettoyer();
        // un son bref mis en boucle applique déjà son niveau à chaque coup : ne pas l'atténuer deux fois
        const fiche = (0, catalogue_1.estNappe)(nom) ? catalogue_1.NAPPES[nom] : { ...catalogue_1.COUPS[nom], niveau: 1 };
        const v = this.voie(nom, o, fiche);
        v.durable = true;
        if (o.duree !== undefined)
            v.fin = v.debut + o.duree;
        const fabrique = (0, catalogue_1.estNappe)(nom) ? boucles_1.FABRIQUES[nom] : (0, boucles_1.repetition)(nom);
        const graine = this.banque.graine + ++this.compte * 7919;
        v.fabrique = (sortie, t) => fabrique({ ctx: this.ctx, sortie, banque: this.banque, alea: new dsp_1.Alea(graine), t0: t, reglages: v.reglages });
        this.voies.push(v);
        this.arbitrer();
        v.nappe?.programmer(Math.min(this.ctx.currentTime + 0.3, v.fin - 0.02));
        return this.poignee(v);
    }
    /** Fait parler un Ouvré : voir `VOIX` pour les timbres. */
    parler(texte, voix, position, o = {}) {
        this.nettoyer();
        const timbre = (0, voix_1.timbreDe)(voix);
        const r = this.replique(texte, timbre, o.ton, o.graine);
        const tampon = r.tampon;
        const v = this.voie('parole', { ...o, ...(position && { position }) }, { portee: timbre.portee, envoi: 0.25, priorite: 8, niveau: timbre.niveau });
        const vitesse = o.hauteur ?? 1;
        const p = this.lancer(v, tampon, vitesse) ? this.poignee(v) : exports.INERTE;
        // une réplique qu'on doit comprendre : la rue s'efface le temps qu'elle dure
        if (p !== exports.INERTE && (0, spatial_1.audibilite)(v, this.ecoute) > 0.3)
            this.effacerLaRue(v.debut, v.fin);
        const syllabes = r.syllabes.map((s) => ({ ...s, debut: s.debut / vitesse, duree: s.duree / vitesse }));
        return Object.defineProperties({ duree: tampon.duration / vitesse, syllabes }, Object.getOwnPropertyDescriptors(p));
    }
    effacerLaRue(debut, fin) {
        const g = this.retrait.gain;
        const t = this.ctx.currentTime;
        this.finParole = Math.max(this.finParole, fin);
        g.cancelScheduledValues(t);
        g.setTargetAtTime(AMBIANCE * SOUS_LA_VOIX, Math.max(t, debut - 0.1), 0.08);
        g.setTargetAtTime(AMBIANCE, this.finParole, 0.4);
    }
    replique(texte, timbre, ton, graine = 0) {
        const clef = [...Object.values(timbre), ton ?? '', graine, texte].join('|');
        let r = this.repliques.get(clef);
        if (!r) {
            const s = (0, voix_1.synthetiserVoix)(texte, timbre, this.ctx.sampleRate, graine, ton);
            const tampon = this.ctx.createBuffer(1, s.signal.length, this.ctx.sampleRate);
            tampon.getChannelData(0).set(s.signal);
            r = { tampon, syllabes: s.syllabes };
            if (this.repliques.size >= 48)
                this.repliques.delete(this.repliques.keys().next().value);
            this.repliques.set(clef, r);
        }
        return r;
    }
    /** Calcule une réplique d'avance (quelques dizaines de ms), pour qu'elle parte sans à-coup. */
    preparerParole(texte, voix, ton, graine = 0) {
        this.replique(texte, (0, voix_1.timbreDe)(voix), ton, graine);
    }
    nettoyer() {
        const t = this.ctx.currentTime;
        if (this.voies.length > 64)
            this.voies = this.voies.filter((v) => !v.morte && v.fin > t);
    }
    /** Peut être appelé à chaque image : on ne retouche les couches que si l'état a vraiment changé. */
    ambiance(etat) {
        const n = { ...this.amb.etat, ...etat };
        const clef = [Math.round(n.hauteur), Math.round(Number(n.interieur) * 20), Math.round(n.pression * 50), Math.round(n.heure * 20), Math.round(n.densite * 50), n.lieu].join(' ');
        if (clef === this.clefAmbiance)
            return;
        this.clefAmbiance = clef;
        const t = this.ctx.currentTime;
        const e = this.amb.regler(etat, t);
        this.reverbe.changer(this.lieuForce ?? (0, ambiance_2.lieuDe)(e), t);
        this.amb.programmer(t + 0.3);
    }
    /** Fait taire l'ambiance (menu, séquence) ; le prochain `ambiance` la relance. */
    couperAmbiance() {
        this.amb.arreter(this.ctx.currentTime);
        this.clefAmbiance = '';
    }
    /** Impose la réverbération (null : suit l'ambiance). */
    reverberation(lieu) {
        this.lieuForce = lieu;
        this.reverbe.changer(lieu ?? (0, ambiance_2.lieuDe)(this.amb.etat), this.ctx.currentTime);
    }
    /** Place les oreilles, en général la caméra, une fois par image. */
    ecouteur(position, avant = [0, 0, -1], haut = [0, 1, 0]) {
        const p = (0, spatial_1.vecteur)(position), a = (0, spatial_1.vecteur)(avant), h = (0, spatial_1.vecteur)(haut);
        const l = this.ctx.listener;
        if (l.positionX) {
            l.positionX.value = p[0];
            l.positionY.value = p[1];
            l.positionZ.value = p[2];
            l.forwardX.value = a[0];
            l.forwardY.value = a[1];
            l.forwardZ.value = a[2];
            l.upX.value = h[0];
            l.upY.value = h[1];
            l.upZ.value = h[2];
        }
        else {
            l.setPosition(p[0], p[1], p[2]);
            l.setOrientation(a[0], a[1], a[2], h[0], h[1], h[2]);
        }
        if (Math.hypot(p[0] - this.ecoute[0], p[1] - this.ecoute[1], p[2] - this.ecoute[2]) > 0.2) {
            this.ecoute = p;
            this.ecouteBouge = true;
        }
    }
    volume(v) { this.melange.gain.setTargetAtTime(v, this.ctx.currentTime, 0.05); }
    volumeAmbiance(v) { this.busAmbiance.gain.setTargetAtTime(v, this.ctx.currentTime, 0.1); }
    volumeEffets(v) { this.busEffets.gain.setTargetAtTime(v, this.ctx.currentTime, 0.1); }
    stats() {
        const t = this.ctx.currentTime;
        const vivantes = this.voies.filter((v) => !v.morte && v.fin > t);
        return { voix: vivantes.filter((v) => v.chaine).length, endormies: vivantes.filter((v) => !v.chaine).length, couches: this.amb.nombre, calculBanque: Math.round(this.banque.calcul) };
    }
    arreter() {
        if (this.horloge !== null)
            clearInterval(this.horloge);
        this.horloge = null;
        for (const v of this.voies) {
            this.faireTaire(v, 0.05);
            v.morte = true;
        }
        this.voies = [];
        this.amb.arreter(this.ctx.currentTime);
        // le temps du fondu, puis plus rien n'atteint la sortie (contexte prêté par le jeu)
        if (typeof setTimeout === 'function')
            setTimeout(() => this.melange.disconnect(), 250);
    }
}
exports.MoteurSon = MoteurSon;

};
M['./percussions'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.contraction = exports.pelletage = exports.bloc = exports.coupBielle = exports.maillon = exports.cliquet = exports.dent = exports.chocGrille = exports.chocTuyau = exports.chocTole = exports.clocheTram = exports.porteClaque = exports.porteFonte = exports.guichet = exports.tamponLivret = exports.goutte = exports.crampons = exports.rivetage = exports.rivet = exports.pilon = exports.marteauLourd = exports.marteauLeger = void 0;
exports.grince = grince;
exports.pas = pas;
exports.battement = battement;
// Recettes des sons de choc : modes inharmoniques amortis excités par un contact, plus le grain du métal.
const dsp_1 = require("./dsp");
const ENCLUME = [[1180, 0.5, 1.1], [1189, 0.4, 0.9], [2063, 0.34, 0.6], [2885, 0.3, 0.45], [3420, 0.2, 0.36], [4512, 0.22, 0.24], [6150, 0.13, 0.16], [7830, 0.08, 0.1]];
const CLOCHE = [[0.5, 0.28, 2.6], [1, 1, 2.0], [1.004, 0.7, 1.9], [1.19, 0.5, 1.5], [1.5, 0.3, 1.1], [2.0, 0.6, 1.2], [2.51, 0.3, 0.8], [2.66, 0.22, 0.65], [3.01, 0.2, 0.55], [4.16, 0.13, 0.35], [5.43, 0.08, 0.22]];
/** Barre libre aux deux bouts : tuyaux, barreaux, pinces. */
const BARRE = [1, 2.756, 5.404, 8.933, 13.34];
/** Plaque de tôle : modes serrés, toujours les mêmes pour une même plaque, à peine retouchés à chaque coup. */
function plaque(graine, f0, n, t60) {
    const a = new dsp_1.Alea(graine);
    const m = [];
    let f = f0;
    for (let i = 0; i < n; i++) {
        // les modes très graves rayonnent mal : on les retient, la tôle reste du métal
        m.push([f, (a.entre(0.25, 1) * Math.min(1, Math.sqrt(f / 380))) / Math.sqrt(1 + i * 0.12), t60 * a.entre(0.35, 1.2) / (1 + i * 0.07)]);
        f *= a.entre(1.07, 1.24);
    }
    return m;
}
/** Frottement saccadé (collé-glissé) : train d'impulsions irrégulier dans des résonances. */
function grince(sr, alea, duree, rythme, modes, rugueux = 0.35) {
    const force = (0, dsp_1.vide)(sr, duree);
    let t = 0.004;
    while (t < duree) {
        const i = Math.round(t * sr);
        if (i < force.length)
            force[i] = alea.entre(0.4, 1);
        t += (1 / Math.max(5, rythme(t))) * alea.autour(rugueux);
    }
    (0, dsp_1.filtre)(force, sr, 'bas', 5000, 0.7);
    const s = (0, dsp_1.vide)(sr, duree);
    (0, dsp_1.resonne)(s, sr, 0, modes, force, 3);
    return (0, dsp_1.enveloppe)(s, sr, (x) => Math.min(1, x / 0.06) * Math.min(1, Math.max(0, duree - x) / 0.12));
}
const marteauLeger = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 1.4);
    const f = (0, dsp_1.contact)(sr, 0.00016 * al.autour(0.3));
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(ENCLUME, al), f);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[262, 0.5, 0.09], [417, 0.3, 0.07]], al, 0.05), (0, dsp_1.contact)(sr, 0.0012));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.014, 4300, 0.8), sr, 0, 0.45);
    // le marteau rebondit une fois sur l'enclume, pas toujours de la même façon
    if (al.suivant() < 0.75)
        (0, dsp_1.resonne)(s, sr, al.entre(0.085, 0.14), (0, dsp_1.varie)(ENCLUME, al, 0.003), f, al.entre(0.08, 0.2));
    return (0, dsp_1.bords)(s, sr, 0.15);
};
exports.marteauLeger = marteauLeger;
const marteauLourd = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 1.6);
    const bas = ENCLUME.map(([f, a, t], i) => [f * 0.62, a * (i < 3 ? 0.55 : 0.3), t * 0.9]);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(bas, al), (0, dsp_1.contact)(sr, 0.00055 * al.autour(0.25)));
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[88, 1, 0.3], [147, 0.75, 0.24], [233, 0.55, 0.17], [389, 0.35, 0.12]], al, 0.03), (0, dsp_1.contact)(sr, 0.004));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.035, 1500, 0.6), sr, 0, 0.6);
    if (al.suivant() < 0.5)
        (0, dsp_1.resonne)(s, sr, al.entre(0.14, 0.2), (0, dsp_1.varie)(bas, al), (0, dsp_1.contact)(sr, 0.0006), 0.1);
    return (0, dsp_1.bords)(s, sr, 0.2);
};
exports.marteauLourd = marteauLourd;
const pilon = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 2.8);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[41, 1, 1.3], [57, 0.9, 1.1], [83, 0.7, 0.9], [129, 0.55, 0.6], [204, 0.4, 0.45]], al, 0.02), (0, dsp_1.contact)(sr, 0.011));
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(plaque(77, 260, 18, 0.55), al), (0, dsp_1.contact)(sr, 0.001), 0.14);
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.09, 900, 0.5), sr, 0, 0.9);
    const sol = (0, dsp_1.bruit)(Math.round(sr * 1.6), al);
    (0, dsp_1.filtre)(sol, sr, 'bas', 140, 0.8);
    (0, dsp_1.filtre)(sol, sr, 'bas', 300, 0.6);
    (0, dsp_1.enveloppe)(sol, sr, (0, dsp_1.percussif)(0.01, 1.4));
    (0, dsp_1.ajoute)(s, sol, sr, 0.005, 1.4);
    // le piston remonte : échappement
    const ech = (0, dsp_1.bruit)(Math.round(sr * 1.5), al);
    (0, dsp_1.filtre)(ech, sr, 'bande', (t) => 2600 - 700 * t, 0.7);
    const m = (0, dsp_1.marche)(ech.length, sr, al, 0.022);
    for (let i = 0; i < ech.length; i++)
        ech[i] = ech[i] * (1 + 0.55 * m[i]);
    (0, dsp_1.enveloppe)(ech, sr, (t) => Math.min(1, t / 0.05) * Math.exp(-t * 2.6));
    (0, dsp_1.ajoute)(s, ech, sr, 0.5 * al.autour(0.08), 0.32);
    return (0, dsp_1.bords)(s, sr, 0.3);
};
exports.pilon = pilon;
const rivet = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 0.6);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(plaque(311, 190, 16, 0.28), al, 0.01), (0, dsp_1.contact)(sr, 0.0002), 0.4);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[1480, 0.4, 0.07], [3140, 0.55, 0.09], [5020, 0.32, 0.05]], al), (0, dsp_1.contact)(sr, 0.00012));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.012, 2600, 0.7), sr, 0, 0.8);
    return (0, dsp_1.bords)(s, sr, 0.08);
};
exports.rivet = rivet;
/** Rafale de riveteuse : la tête se forme, le son se resserre. */
const rivetage = (sr, al) => {
    const coups = 15 + al.entier(9);
    const s = (0, dsp_1.vide)(sr, coups / 15 + 0.8);
    let t = 0;
    const base = plaque(311, 190, 14, 0.2);
    for (let k = 0; k < coups; k++) {
        const x = k / coups;
        const f = (0, dsp_1.contact)(sr, 0.00045 - 0.00028 * x);
        const g = (k < 2 ? 0.55 : 1) * al.autour(0.25);
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)(base.map(([fr, a, d]) => [fr * (1 + 0.05 * x), a, d]), al, 0.004, 0.5), f, 0.45 * g);
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)([[3140 * (1 + 0.06 * x), 0.3, 0.07], [5020, 0.18, 0.04]], al), f, g);
        (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.01, 2000 + 1500 * x, 0.7), sr, t, 0.7 * g);
        t += (1 / (16.5 + 2 * x)) * al.autour(0.09);
    }
    return (0, dsp_1.bords)(s, sr, 0.15);
};
exports.rivetage = rivetage;
/** Pas d'un pied de métal. `classe` 0 léger (~80 kg), 1 commun (~145 kg), 2 lourd (~350 kg). */
function pas(surface, classe) {
    return (sr, al) => {
        const s = (0, dsp_1.vide)(sr, surface === 'pave' ? 0.45 : 0.85);
        const lourd = [0.62, 1, 1.75][classe];
        const grave = Math.pow(lourd, -0.65);
        const talon = (0, dsp_1.contact)(sr, 0.0004 * lourd * al.autour(0.3));
        const pointe = al.entre(0.045, 0.085) * Math.sqrt(lourd);
        const poids = (0, dsp_1.contact)(sr, 0.0045 * lourd);
        const pied = [[1870 * grave, 0.09, 0.07], [3310 * grave, 0.06, 0.045]];
        if (surface === 'pave') {
            (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[84 * grave, 0.45, 0.1], [137 * grave, 0.32, 0.075], [226 * grave, 0.22, 0.05]], al, 0.09), poids, lourd);
            for (const [t, g] of [[0, 1], [pointe, 0.55]]) {
                (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.014, 2300 * al.autour(0.3), 1.1), sr, t, 1.1 * g);
                (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)([[1090, 0.42, 0.022], [2540, 0.34, 0.015], [4180, 0.2, 0.01]], al, 0.12), talon, g);
                (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)(pied, al, 0.04), talon, g);
            }
            const gravier = (0, dsp_1.bruit)(Math.round(sr * 0.11), al);
            (0, dsp_1.filtre)(gravier, sr, 'haut', 3200, 0.7);
            const m = (0, dsp_1.marche)(gravier.length, sr, al, 0.004);
            for (let i = 0; i < gravier.length; i++)
                gravier[i] = gravier[i] * Math.max(0, m[i]) * Math.exp((-i / gravier.length) * 3);
            (0, dsp_1.ajoute)(s, gravier, sr, 0.008, 0.16);
        }
        else if (surface === 'tole') {
            const p = plaque(901, 118 * Math.pow(lourd, -0.15), 20, 0.5);
            (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(p, al, 0.012, 0.6), talon, 0.6 * Math.sqrt(lourd));
            (0, dsp_1.resonne)(s, sr, pointe, (0, dsp_1.varie)(p, al, 0.012, 0.6), talon, 0.32 * Math.sqrt(lourd));
            (0, dsp_1.resonne)(s, sr, 0, [[72 * grave, 0.28, 0.12]], poids, lourd);
            (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.01, 3000, 0.8), sr, 0, 0.7);
        }
        else if (surface === 'grille') {
            const barreaux = [];
            for (const f0 of [618, 655, 702])
                BARRE.slice(0, 4).forEach((r, i) => barreaux.push([f0 * r, 0.3 / (1 + i * 0.6), 0.22 / (1 + i * 0.4)]));
            (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(barreaux, al, 0.008, 0.7), talon, 0.55 * Math.sqrt(lourd));
            (0, dsp_1.resonne)(s, sr, pointe, (0, dsp_1.varie)(barreaux, al, 0.008, 0.7), talon, 0.3);
            // le caillebotis tressaute dans son cadre
            let t = 0.012;
            for (let i = 0; i < 2 + classe * 2; i++) {
                t += al.entre(0.009, 0.03);
                (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)(barreaux, al, 0.02, 0.8), (0, dsp_1.contact)(sr, 0.00012), 0.14 * Math.exp(-i * 0.35));
            }
            (0, dsp_1.resonne)(s, sr, 0, [[96 * grave, 0.45, 0.09]], poids, lourd);
        }
        else {
            // marche de fonte creuse : la volée entière répond
            const marcheFonte = plaque(433, 176 * Math.pow(lourd, -0.12), 14, 0.42);
            (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(marcheFonte, al, 0.015, 0.5), (0, dsp_1.contact)(sr, 0.00045 * lourd), 0.66 * Math.sqrt(lourd));
            (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[63 * grave, 0.36, 0.22], [101 * grave, 0.3, 0.17]], al, 0.05), poids, lourd);
            (0, dsp_1.resonne)(s, sr, pointe, (0, dsp_1.varie)(marcheFonte, al, 0.015), talon, 0.13);
            (0, dsp_1.resonne)(s, sr, al.entre(0.1, 0.16), (0, dsp_1.varie)([[540, 0.2, 0.2], [1230, 0.14, 0.12]], al, 0.02), talon, 0.4);
            (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.012, 1800, 0.9), sr, 0, 0.7);
        }
        return (0, dsp_1.bords)(s, sr, 0.06);
    };
}
const crampons = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 0.42);
    const n = 6 + al.entier(4);
    for (let i = 0; i < n; i++) {
        const t = i === 0 ? 0 : al.entre(0, 0.07);
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)([[2900, 0.3, 0.02], [4700, 0.25, 0.014], [7100, 0.15, 0.01]], al, 0.15, 0.6), (0, dsp_1.contact)(sr, 0.00009));
        (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.008, al.entre(3000, 7000), 1.5), sr, t, 0.35);
    }
    const racle = (0, dsp_1.bruit)(Math.round(sr * 0.17), al);
    (0, dsp_1.filtre)(racle, sr, 'bande', 5200, 1.2);
    const m = (0, dsp_1.marche)(racle.length, sr, al, 0.006);
    for (let i = 0; i < racle.length; i++)
        racle[i] = racle[i] * Math.max(0, 0.35 + m[i]);
    (0, dsp_1.enveloppe)(racle, sr, (t) => Math.min(1, t / 0.03) * Math.exp(-t * 16));
    (0, dsp_1.ajoute)(s, racle, sr, 0.03, 0.55);
    (0, dsp_1.resonne)(s, sr, 0, [[92, 0.7, 0.09]], (0, dsp_1.contact)(sr, 0.005));
    return (0, dsp_1.bords)(s, sr, 0.05);
};
exports.crampons = crampons;
/** Une bulle qui sonne dans une flaque : fréquence montante. */
const goutte = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 0.5);
    const bulle = (t0, f0, g, chute) => {
        let ph = 0;
        const d = Math.round(t0 * sr);
        const n = Math.min(s.length - d, Math.round(chute * sr * 1.5));
        for (let i = 0; i < n; i++) {
            const t = i / sr;
            ph += (2 * Math.PI * f0 * (1 + 1.1 * (1 - Math.exp(-t / (chute * 0.6))))) / sr;
            s[d + i] = s[d + i] + Math.sin(ph) * g * Math.min(1, t / 0.0015) * Math.exp((-6.9 * t) / chute);
        }
    };
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.006, 5200, 0.8), sr, 0, 0.3);
    const f = al.entre(650, 1500);
    bulle(0.006, f, 0.8, al.entre(0.05, 0.09));
    if (al.suivant() < 0.6)
        bulle(al.entre(0.06, 0.14), f * al.entre(1.3, 2.1), 0.25, 0.04);
    return (0, dsp_1.bords)(s, sr, 0.05);
};
exports.goutte = goutte;
/** Poinçon du guichet à travers le livret de cuivre. */
const tamponLivret = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 1.0);
    (0, dsp_1.ajoute)(s, grince(sr, al, 0.16, (t) => 70 + 300 * t, [[640, 0.5, 0.02], [1430, 0.3, 0.015]]), sr, 0, 0.12);
    const t0 = 0.19 * al.autour(0.08);
    (0, dsp_1.resonne)(s, sr, t0, (0, dsp_1.varie)([[112, 1, 0.14], [187, 0.7, 0.11], [423, 0.45, 0.09]], al, 0.03), (0, dsp_1.contact)(sr, 0.0028));
    // cisaillement du cuivre : une grappe de micro-ruptures
    for (let i = 0; i < 26; i++) {
        const t = t0 + al.entre(0, 0.028);
        (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.004, al.entre(1800, 5200), 2), sr, t, al.entre(0.1, 0.45));
    }
    (0, dsp_1.resonne)(s, sr, t0 + 0.004, (0, dsp_1.varie)([[868, 0.22, 0.45], [1627, 0.18, 0.35], [2755, 0.14, 0.25], [4130, 0.08, 0.15]], al), (0, dsp_1.contact)(sr, 0.0002));
    const retour = t0 + al.entre(0.2, 0.26);
    (0, dsp_1.resonne)(s, sr, retour, (0, dsp_1.varie)([[310, 0.35, 0.08], [1190, 0.25, 0.1], [2870, 0.2, 0.06]], al, 0.02), (0, dsp_1.contact)(sr, 0.0004));
    let t = retour + 0.05;
    for (let i = 0; i < 6; i++) {
        t += al.entre(0.02, 0.07);
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)([[6200, 0.08, 0.02], [8900, 0.06, 0.015]], al, 0.2), (0, dsp_1.contact)(sr, 0.00006));
    }
    return (0, dsp_1.bords)(s, sr, 0.08);
};
exports.tamponLivret = tamponLivret;
const guichet = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 1.9);
    // la tirette glisse sur sa platine
    const glisse = (0, dsp_1.bruit)(Math.round(sr * 0.42), al);
    (0, dsp_1.filtre)(glisse, sr, 'bande', (t) => 1300 + 900 * t, 1.4);
    const m = (0, dsp_1.marche)(glisse.length, sr, al, 0.011);
    for (let i = 0; i < glisse.length; i++)
        glisse[i] = glisse[i] * Math.max(0.05, 0.6 + m[i]);
    (0, dsp_1.enveloppe)(glisse, sr, (t) => Math.sin(Math.PI * Math.min(1, t / 0.42)));
    (0, dsp_1.ajoute)(s, glisse, sr, 0, 0.45);
    (0, dsp_1.ajoute)(s, grince(sr, al, 0.4, () => 130, [[1010, 0.4, 0.03], [2210, 0.25, 0.02]]), sr, 0.02, 0.1);
    (0, dsp_1.resonne)(s, sr, 0.43, (0, dsp_1.varie)([[236, 0.9, 0.1], [611, 0.5, 0.12], [1480, 0.3, 0.1]], al, 0.02), (0, dsp_1.contact)(sr, 0.0009));
    // les tambours tournent
    let t = 0.62;
    const n = 4 + al.entier(4);
    for (let i = 0; i < n; i++) {
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)([[1760, 0.3, 0.05], [3150, 0.2, 0.035], [520, 0.25, 0.05]], al, 0.03), (0, dsp_1.contact)(sr, 0.0002));
        (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.006, 3800, 1), sr, t, 0.2);
        t += al.entre(0.07, 0.1);
    }
    (0, dsp_1.resonne)(s, sr, t + 0.12, (0, dsp_1.varie)(CLOCHE.map(([r, a, d]) => [r * 2350, a * 0.2, d * 0.3]), al, 0.003), (0, dsp_1.contact)(sr, 0.00018));
    return (0, dsp_1.bords)(s, sr, 0.1);
};
exports.guichet = guichet;
const porteFonte = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 2.6);
    const fonte = [[152, 0.8, 0.3], [301, 0.5, 0.25], [687, 0.35, 0.2], [1415, 0.25, 0.14]];
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(fonte, al, 0.02), (0, dsp_1.contact)(sr, 0.0008));
    (0, dsp_1.resonne)(s, sr, al.entre(0.13, 0.18), (0, dsp_1.varie)(fonte, al, 0.02), (0, dsp_1.contact)(sr, 0.0012), 0.7);
    const rythme = al.entre(34, 55);
    (0, dsp_1.ajoute)(s, grince(sr, al, 1.7, (t) => rythme * (1 + 1.3 * Math.sin((Math.PI * t) / 1.7)), [[388, 0.6, 0.09], [433, 0.4, 0.08], [947, 0.4, 0.06], [1622, 0.2, 0.05]], 0.22), sr, 0.34, 0.3);
    const souffle = (0, dsp_1.bruit)(Math.round(sr * 1.7), al);
    (0, dsp_1.filtre)(souffle, sr, 'bas', 260, 0.7);
    (0, dsp_1.enveloppe)(souffle, sr, (t) => Math.sin((Math.PI * t) / 1.7));
    (0, dsp_1.ajoute)(s, souffle, sr, 0.34, 0.25);
    (0, dsp_1.resonne)(s, sr, 2.08, (0, dsp_1.varie)([[71, 1, 0.3], [139, 0.6, 0.25], [352, 0.3, 0.15]], al, 0.03), (0, dsp_1.contact)(sr, 0.006), 0.7);
    return (0, dsp_1.bords)(s, sr, 0.12);
};
exports.porteFonte = porteFonte;
const porteClaque = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 2.4);
    const air = (0, dsp_1.bruit)(Math.round(sr * 0.18), al);
    (0, dsp_1.filtre)(air, sr, 'bas', 500, 0.7);
    (0, dsp_1.enveloppe)(air, sr, (t) => Math.pow(t / 0.18, 2));
    (0, dsp_1.ajoute)(s, air, sr, 0, 0.3);
    (0, dsp_1.resonne)(s, sr, 0.18, (0, dsp_1.varie)([[54, 1, 1.4], [93, 0.9, 1.1], [157, 0.7, 0.85], [243, 0.5, 0.7], [391, 0.35, 0.55], [612, 0.24, 0.4], [938, 0.15, 0.3]], al, 0.012), (0, dsp_1.contact)(sr, 0.0042));
    (0, dsp_1.resonne)(s, sr, 0.18, (0, dsp_1.varie)(plaque(52, 330, 14, 0.4), al), (0, dsp_1.contact)(sr, 0.0004), 0.38);
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.05, 1700, 0.5), sr, 0.18, 0.9);
    const loquet = 0.18 + al.entre(0.09, 0.14);
    (0, dsp_1.resonne)(s, sr, loquet, (0, dsp_1.varie)([[820, 0.3, 0.15], [1910, 0.22, 0.1], [3340, 0.12, 0.07]], al), (0, dsp_1.contact)(sr, 0.0002));
    (0, dsp_1.resonne)(s, sr, loquet + al.entre(0.05, 0.08), (0, dsp_1.varie)([[835, 0.15, 0.1], [1930, 0.1, 0.07]], al), (0, dsp_1.contact)(sr, 0.0002));
    return (0, dsp_1.bords)(s, sr, 0.3);
};
exports.porteClaque = porteClaque;
const clocheTram = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 2.8);
    const note = 905 * al.autour(0.004);
    const modes = CLOCHE.map(([r, a, t]) => [r * note, a, t]);
    const coups = [[0, 0.8], [al.entre(0.29, 0.36), 1]];
    for (const [t, g] of coups) {
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)(modes, al, 0.0012, 0.3), (0, dsp_1.contact)(sr, 0.00024 * al.autour(0.2)), g);
        (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.007, 3600, 1), sr, t, 0.3 * g);
    }
    return (0, dsp_1.bords)(s, sr, 0.4);
};
exports.clocheTram = clocheTram;
const chocTole = (sr, al, v) => {
    const s = (0, dsp_1.vide)(sr, 1.8);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(plaque(1200 + v, 92 + 14 * v, 34, 1.2), al), (0, dsp_1.contact)(sr, 0.00035), 0.42);
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.02, 2300, 0.6), sr, 0, 0.7);
    return (0, dsp_1.bords)(s, sr, 0.3);
};
exports.chocTole = chocTole;
const chocTuyau = (sr, al, v) => {
    const s = (0, dsp_1.vide)(sr, 2.6);
    const f0 = 171 * (1 + v * 0.015);
    const modes = BARRE.flatMap((r, i) => [
        [f0 * r, [0.35, 0.6, 0.55, 0.42, 0.3][i], 2.2 / (1 + i * 0.45)],
        [f0 * r * 1.0047, [0.22, 0.4, 0.35, 0.26, 0.18][i], 1.8 / (1 + i * 0.45)],
    ]);
    modes.push([f0 * 2.02, 0.25, 0.7], [f0 * 4.05, 0.18, 0.45]);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(modes, al, 0.0015), (0, dsp_1.contact)(sr, 0.00018 * al.autour(0.3)));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.012, 3400, 0.9), sr, 0, 0.6);
    return (0, dsp_1.bords)(s, sr, 0.4);
};
exports.chocTuyau = chocTuyau;
const chocGrille = (sr, al, v) => {
    const s = (0, dsp_1.vide)(sr, 1.3);
    const m = [];
    for (let k = 0; k < 7; k++)
        BARRE.slice(0, 3).forEach((r, i) => m.push([(410 + 37 * k + 9 * v) * r, 0.22 / (1 + i), 0.55 / (1 + i * 0.5)]));
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(m, al, 0.004, 0.7), (0, dsp_1.contact)(sr, 0.0003));
    let t = 0;
    for (let i = 0; i < 5; i++) {
        t += al.entre(0.02, 0.05) * (1 - i * 0.12);
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)(m, al, 0.02, 0.9), (0, dsp_1.contact)(sr, 0.00015), 0.3 * Math.exp(-i * 0.4));
    }
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.012, 3200, 0.8), sr, 0, 0.35);
    return (0, dsp_1.bords)(s, sr, 0.2);
};
exports.chocGrille = chocGrille;
// --- petits chocs, utilisés par les trains d'engrenages, treuils, chaînes et horloges ---
const dent = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 0.09);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[870, 0.25, 0.05], [2340, 0.5, 0.045], [3720, 0.35, 0.03], [5940, 0.25, 0.018]], al, 0.035, 0.5), (0, dsp_1.contact)(sr, 0.00011 * al.autour(0.4)));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.004, 4800, 1.2), sr, 0, 0.3);
    return (0, dsp_1.bords)(s, sr, 0.01);
};
exports.dent = dent;
const cliquet = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 0.18);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[462, 0.6, 0.09], [1275, 0.45, 0.075], [2910, 0.3, 0.05], [4600, 0.15, 0.03]], al, 0.025), (0, dsp_1.contact)(sr, 0.00025));
    (0, dsp_1.resonne)(s, sr, al.entre(0.012, 0.024), (0, dsp_1.varie)([[1310, 0.25, 0.04], [2980, 0.2, 0.03]], al, 0.05), (0, dsp_1.contact)(sr, 0.0001));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.008, 2600, 1), sr, 0, 0.35);
    return (0, dsp_1.bords)(s, sr, 0.02);
};
exports.cliquet = cliquet;
const maillon = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 0.16);
    let t = 0;
    for (let i = 0; i < 1 + al.entier(3); i++) {
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)([[1730, 0.4, 0.07], [3380, 0.35, 0.05], [5270, 0.2, 0.035]], al, 0.18, 0.6), (0, dsp_1.contact)(sr, 0.0001), al.entre(0.4, 1));
        t += al.entre(0.008, 0.03);
    }
    return (0, dsp_1.bords)(s, sr, 0.02);
};
exports.maillon = maillon;
/** Un battement d'échappement : dégagement, impulsion, chute sur le repos. */
function battement(tac) {
    return (sr, al) => {
        const s = (0, dsp_1.vide)(sr, 0.14);
        const k = tac ? 0.84 : 1;
        const platine = [[2140 * k, 0.35, 0.03], [3960 * k, 0.5, 0.022], [5710 * k, 0.3, 0.014], [610 * k, 0.2, 0.045]];
        const f = (0, dsp_1.contact)(sr, 0.0001);
        (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)(platine, al, 0.008), f, 0.25);
        (0, dsp_1.resonne)(s, sr, 0.0065 * al.autour(0.12), (0, dsp_1.varie)(platine, al, 0.008), f, 0.5);
        (0, dsp_1.resonne)(s, sr, 0.0155 * al.autour(0.08), (0, dsp_1.varie)(platine, al, 0.008), (0, dsp_1.contact)(sr, 0.00018), 1);
        (0, dsp_1.resonne)(s, sr, 0.0155, [[1180 * k, 0.12, 0.09]], (0, dsp_1.contact)(sr, 0.0003));
        (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.005, 6200 * k, 1.5), sr, 0.0155, 0.25);
        return (0, dsp_1.bords)(s, sr, 0.02);
    };
}
/** Jeu dans un palier de bielle : un coup mat et le claquement de la clavette. */
const coupBielle = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 0.5);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[118, 0.9, 0.16], [277, 0.7, 0.14], [634, 0.45, 0.13], [1390, 0.25, 0.09]], al, 0.02), (0, dsp_1.contact)(sr, 0.0016));
    (0, dsp_1.resonne)(s, sr, al.entre(0.016, 0.03), (0, dsp_1.varie)([[902, 0.3, 0.07], [2410, 0.2, 0.05]], al, 0.04), (0, dsp_1.contact)(sr, 0.0003));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.014, 1100, 0.8), sr, 0, 0.3);
    return (0, dsp_1.bords)(s, sr, 0.08);
};
exports.coupBielle = coupBielle;
const bloc = (sr, al) => {
    // un morceau de charbon : mat, sec, sans résonance longue
    const s = (0, dsp_1.vide)(sr, 0.09);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[al.entre(700, 1900), 0.5, 0.016], [al.entre(2100, 3900), 0.35, 0.01]], al), (0, dsp_1.contact)(sr, 0.0002));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.01, al.entre(1200, 4000), 1.2), sr, 0, 0.6);
    return (0, dsp_1.bords)(s, sr, 0.01);
};
exports.bloc = bloc;
const pelletage = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 1.9);
    const morceau = [0, 1, 2, 3, 4, 5].map((v) => (0, exports.bloc)(sr, al, v));
    // la pelle entre dans le tas
    const racle = (0, dsp_1.bruit)(Math.round(sr * 0.55), al);
    (0, dsp_1.filtre)(racle, sr, 'bande', (t) => 1700 + 1800 * t, 0.9);
    const m = (0, dsp_1.marche)(racle.length, sr, al, 0.009);
    for (let i = 0; i < racle.length; i++)
        racle[i] = racle[i] * Math.max(0.1, 0.55 + m[i]);
    (0, dsp_1.enveloppe)(racle, sr, (t) => Math.min(1, t / 0.08) * Math.min(1, (0.55 - t) / 0.2));
    (0, dsp_1.ajoute)(s, racle, sr, 0, 0.55);
    for (let i = 0; i < 34; i++)
        (0, dsp_1.ajoute)(s, morceau[al.entier(6)], sr, al.entre(0.02, 0.5), al.entre(0.1, 0.5));
    (0, dsp_1.resonne)(s, sr, 0.04, (0, dsp_1.varie)([[506, 0.25, 0.22], [1145, 0.2, 0.18], [2230, 0.12, 0.12]], al), (0, dsp_1.contact)(sr, 0.0006));
    // la jetée dans le foyer
    const t1 = 0.82 * al.autour(0.06);
    for (let i = 0; i < 60; i++) {
        const x = Math.pow(al.suivant(), 1.8);
        (0, dsp_1.ajoute)(s, morceau[al.entier(6)], sr, t1 + x * 0.6, al.entre(0.2, 0.9) * (1 - x * 0.6));
    }
    (0, dsp_1.resonne)(s, sr, t1 - 0.03, (0, dsp_1.varie)([[512, 0.5, 0.35], [1152, 0.4, 0.28], [2246, 0.22, 0.18]], al), (0, dsp_1.contact)(sr, 0.0004));
    (0, dsp_1.resonne)(s, sr, t1, [[94, 0.6, 0.18]], (0, dsp_1.contact)(sr, 0.008));
    return (0, dsp_1.bords)(s, sr, 0.15);
};
exports.pelletage = pelletage;
/** Métal qui refroidit : la fonte tique quand la vapeur manque. */
const contraction = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 0.5);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[al.entre(1300, 2600), 0.4, al.entre(0.08, 0.25)], [al.entre(3200, 5600), 0.25, 0.07]], al, 0.02), (0, dsp_1.contact)(sr, 0.00008));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.003, 5200, 1), sr, 0, 0.2);
    return (0, dsp_1.bords)(s, sr, 0.05);
};
exports.contraction = contraction;

};
M['./reverbe'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.Reverbe = exports.LIEUX = void 0;
exports.reponse = reponse;
// Réverbérations calculées : rue, halle, galerie, salle, tuyau.
const dsp_1 = require("./dsp");
exports.LIEUX = ['rue', 'halle', 'galerie', 'salle', 'tuyau'];
const epars = (al, n, de, a, g, f) => Array.from({ length: n }, () => { const t = al.entre(de, a); return [t, g * al.entre(0.4, 1) * (de / t) ** 0.5 * (al.suivant() < 0.5 ? -1 : 1), f * al.entre(0.6, 1.4)]; });
const FORMES = {
    // ciel ouvert entre deux façades : des claques nettes, peu de queue
    rue: { duree: 1.5, grave: 1.3, aigu: 0.5, attente: 0.045, montee: 0.06, diffus: 0.16, retour: 0.8,
        echos: (al) => [[0.017, 0.55, 5200], [0.041, -0.42, 3800], [0.071, 0.36, 4200], [0.083, -0.24, 2600], [0.139, 0.2, 2800], ...epars(al, 9, 0.03, 0.32, 0.14, 3000)] },
    halle: { duree: 3.8, grave: 3.6, aigu: 1.5, attente: 0.038, montee: 0.11, diffus: 0.55, retour: 0.85,
        echos: (al) => epars(al, 18, 0.022, 0.16, 0.3, 4200) },
    // boyau de brique : écho battant entre deux parois à 4 m
    galerie: { duree: 2.9, grave: 2.6, aigu: 0.9, attente: 0.03, montee: 0.05, diffus: 0.4, retour: 0.9,
        echos: (al) => Array.from({ length: 22 }, (_, i) => [0.0235 * (i + 1) * al.autour(0.012), 0.5 * Math.pow(0.86, i) * (i % 2 ? -1 : 1), 4200 * Math.pow(0.93, i)]) },
    salle: { duree: 0.75, grave: 0.6, aigu: 0.3, attente: 0.008, montee: 0.012, diffus: 0.42, retour: 0.8,
        echos: (al) => epars(al, 12, 0.004, 0.04, 0.45, 5200) },
    // 3 m de conduite : un peigne métallique
    tuyau: { duree: 1.7, grave: 1.5, aigu: 0.9, attente: 0.02, montee: 0.03, diffus: 0.08, retour: 0.9,
        echos: (al) => Array.from({ length: 80 }, (_, i) => [0.0174 * (i + 1) * al.autour(0.0015), 0.7 * Math.pow(0.935, i) * (i % 2 ? -1 : 1), 6000 * Math.pow(0.975, i) + 500]) },
};
function voie(lieu, sr, al) {
    const f = FORMES[lieu];
    const s = (0, dsp_1.vide)(sr, f.duree);
    const queue = (0, dsp_1.bruit)(s.length, al);
    const haut = queue.slice();
    (0, dsp_1.filtre)(queue, sr, 'bas', 1400, 0.6);
    (0, dsp_1.filtre)(haut, sr, 'haut', 1400, 0.6);
    (0, dsp_1.filtre)(haut, sr, 'bas', 7500, 0.6);
    for (let i = 0; i < s.length; i++) {
        const t = i / sr - f.attente;
        if (t < 0)
            continue;
        const m = Math.min(1, t / f.montee);
        s[i] = f.diffus * m * (queue[i] * Math.exp((-6.9 * t) / f.grave) + 0.7 * haut[i] * Math.exp((-6.9 * t) / f.aigu));
    }
    for (const [t, g, fc] of f.echos(al)) {
        const e = (0, dsp_1.vide)(sr, 0.006);
        e[0] = g;
        (0, dsp_1.filtre)(e, sr, 'bas', fc, 0.6);
        (0, dsp_1.ajoute)(s, e, sr, t, 3);
    }
    (0, dsp_1.filtre)(s, sr, 'haut', 90, 0.7);
    return s;
}
/** Réponse impulsionnelle stéréo, d'énergie normée. */
function reponse(lieu, sr, graine = 417) {
    const paire = [0, 1].map((c) => voie(lieu, sr, new dsp_1.Alea((0, dsp_1.graineDe)(lieu) + graine + c * 977)));
    let e = 0;
    for (const s of paire)
        for (let i = 0; i < s.length; i++)
            e += s[i] * s[i];
    const k = FORMES[lieu].retour / Math.sqrt(e / 2);
    for (const s of paire)
        (0, dsp_1.gain)(s, k);
    return paire;
}
/** Une seule convolution active à la fois, avec fondu quand on change de lieu. */
class Reverbe {
    entree;
    lieu = null;
    ctx;
    sortie;
    convs = new Map();
    constructor(ctx, sortie) {
        this.ctx = ctx;
        this.sortie = sortie;
        this.entree = ctx.createGain();
    }
    preparer(lieu) {
        let c = this.convs.get(lieu);
        if (!c) {
            const [g, d] = reponse(lieu, this.ctx.sampleRate);
            const tampon = this.ctx.createBuffer(2, g.length, this.ctx.sampleRate);
            tampon.getChannelData(0).set(g);
            tampon.getChannelData(1).set(d);
            const conv = this.ctx.createConvolver();
            conv.normalize = false;
            conv.buffer = tampon;
            const niveau = this.ctx.createGain();
            niveau.gain.value = 0;
            conv.connect(niveau);
            niveau.connect(this.sortie);
            c = { conv, niveau, branche: false, minuteur: null };
            this.convs.set(lieu, c);
        }
        return c;
    }
    changer(lieu, t) {
        if (lieu === this.lieu)
            return;
        const ancien = this.lieu;
        this.lieu = lieu;
        const neuf = this.preparer(lieu);
        if (neuf.minuteur)
            clearTimeout(neuf.minuteur);
        if (!neuf.branche) {
            this.entree.connect(neuf.conv);
            neuf.branche = true;
        }
        neuf.niveau.gain.setTargetAtTime(1, t, ancien ? 0.3 : 0.001);
        if (!ancien)
            neuf.niveau.gain.value = 1;
        const vieux = ancien ? this.convs.get(ancien) : undefined;
        if (vieux) {
            vieux.niveau.gain.setTargetAtTime(0, t, 0.3);
            // on débranche une fois la queue éteinte, pour ne pas payer deux convolutions
            vieux.minuteur = setTimeout(() => { if (vieux.branche) {
                this.entree.disconnect(vieux.conv);
                vieux.branche = false;
            } }, 2500);
        }
    }
}
exports.Reverbe = Reverbe;

};
M['./souffles'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.corColosse = exports.sireneEquipe = exports.arcElectrique = exports.tubePneumatique = exports.volantVanne = exports.verin = exports.coupPiston = exports.purge = exports.soupape = exports.jetVapeur = void 0;
exports.vapeur = vapeur;
exports.arc = arc;
// Vapeur, air, huile, électricité, sirènes : bruit turbulent filtré et colonnes d'air.
const dsp_1 = require("./dsp");
const percussions_1 = require("./percussions");
/** Vapeur : bruit secoué par deux turbulences (rapide et lente), jamais un souffle lisse. */
function vapeur(sr, al, duree, centre, clair = 1) {
    const s = (0, dsp_1.bruit)(Math.round(sr * duree), al);
    const vite = (0, dsp_1.marche)(s.length, sr, al, 0.009);
    const lent = (0, dsp_1.marche)(s.length, sr, al, 0.075);
    for (let i = 0; i < s.length; i++)
        s[i] = s[i] * Math.max(0.05, 1 + 0.55 * vite[i] + 0.3 * lent[i]);
    const haut = typeof centre === 'function' ? (t) => centre(t) * 0.33 : centre * 0.33;
    (0, dsp_1.filtre)(s, sr, 'haut', haut, 0.7);
    (0, dsp_1.filtre)(s, sr, 'pic', centre, 1.1, 7);
    const deux = typeof centre === 'function' ? (t) => centre(t) * 2.3 : centre * 2.3;
    (0, dsp_1.filtre)(s, sr, 'pic', deux, 2.2, 5 * clair);
    (0, dsp_1.filtre)(s, sr, 'bas', Math.min(sr * 0.42, 9500 * clair), 0.6);
    return s;
}
const jetVapeur = (sr, al) => {
    const d = al.entre(1.0, 1.4);
    const s = vapeur(sr, al, d, (t) => 2900 * (1 - 0.25 * t), 1);
    (0, dsp_1.enveloppe)(s, sr, (t) => Math.min(1, t / 0.014) * (t < d * 0.45 ? 1 : Math.pow(Math.max(0, (d - t) / (d * 0.55)), 1.8)));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.03, 800, 0.7), sr, 0, 0.8);
    (0, dsp_1.resonne)(s, sr, 0, [[143, 0.25, 0.09], [391, 0.18, 0.07]], (0, dsp_1.contact)(sr, 0.002));
    return (0, dsp_1.bords)(s, sr, 0.05, 0.002);
};
exports.jetVapeur = jetVapeur;
const soupape = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 2.7);
    // le clapet se soulève
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[186, 0.8, 0.12], [540, 0.5, 0.14], [1340, 0.35, 0.18], [2790, 0.22, 0.14]], al), (0, dsp_1.contact)(sr, 0.0005));
    // il broute sur son siège avant de s'ouvrir franchement
    const jet = vapeur(sr, al, 2.2, (t) => 3300 - 800 * t);
    const derive = (0, dsp_1.marche)(jet.length, sr, al, 0.11);
    let ph = 0;
    for (let i = 0; i < jet.length; i++) {
        const t = i / sr;
        ph += (17 + 16 * Math.min(1, t / 0.9) + 4 * derive[i]) / sr;
        const broute = Math.max(0, 1 - t / 1.1);
        jet[i] = jet[i] * (1 - broute * 0.85 * (0.5 + 0.5 * Math.cos(2 * Math.PI * ph)));
    }
    (0, dsp_1.enveloppe)(jet, sr, (t) => Math.min(1, t / 0.03) * (t < 1.5 ? 1 : Math.max(0, (2.2 - t) / 0.7)));
    (0, dsp_1.ajoute)(s, jet, sr, 0.03, 0.55);
    let t = 0.05;
    for (let i = 0; i < 18; i++) {
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)([[1340, 0.2, 0.05], [2790, 0.14, 0.04]], al, 0.02), (0, dsp_1.contact)(sr, 0.0002), 1 - i / 20);
        t += al.entre(0.035, 0.065) * (1 - i * 0.022);
    }
    const fin = 2.28;
    (0, dsp_1.resonne)(s, sr, fin, (0, dsp_1.varie)([[196, 0.5, 0.12], [560, 0.3, 0.1], [1380, 0.2, 0.1]], al), (0, dsp_1.contact)(sr, 0.0004));
    return (0, dsp_1.bords)(s, sr, 0.12);
};
exports.soupape = soupape;
const purge = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 3.1);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[97, 1, 0.22], [181, 0.6, 0.16], [433, 0.35, 0.12]], al, 0.02), (0, dsp_1.contact)(sr, 0.003));
    const jet = vapeur(sr, al, 2.6, (t) => 2600 * Math.exp(-t * 0.45), 1);
    (0, dsp_1.enveloppe)(jet, sr, (t) => Math.min(1, t / 0.008) * Math.pow(Math.max(0, 1 - t / 2.6), 1.4));
    (0, dsp_1.ajoute)(s, jet, sr, 0.01, 0.85);
    // l'eau condensée crache avec la vapeur
    let t = 0.02;
    while (t < 1.5) {
        (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, al.entre(0.004, 0.022), al.entre(400, 3000), 1.4), sr, t, al.entre(0.15, 0.95) * (1 - t / 1.8));
        t += al.entre(0.006, 0.07) * (1 + t);
    }
    for (let i = 0; i < 5; i++) {
        const tg = al.entre(1.9, 2.95);
        (0, dsp_1.resonne)(s, sr, tg, [[al.entre(900, 2200), 0.12, 0.05]], (0, dsp_1.contact)(sr, 0.0003));
    }
    return (0, dsp_1.bords)(s, sr, 0.15);
};
exports.purge = purge;
/** Un coup d'échappement de locomotive : souffle dans la cheminée et claquement du tiroir. */
const coupPiston = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 0.65);
    const chute = al.entre(0.26, 0.34);
    const jet = (0, dsp_1.bruit)(Math.round(sr * 0.5), al);
    const m = (0, dsp_1.marche)(jet.length, sr, al, 0.012);
    for (let i = 0; i < jet.length; i++)
        jet[i] = jet[i] * Math.max(0.1, 1 + 0.6 * m[i]);
    const sec = jet.slice();
    const c = 620 * al.autour(0.1);
    (0, dsp_1.filtre)(jet, sr, 'bande', (t) => c * (1.25 - 0.5 * Math.min(1, t * 3)), 0.9);
    (0, dsp_1.filtre)(sec, sr, 'haut', 2400, 0.6);
    (0, dsp_1.ajoute)(jet, sec, sr, 0, 0.16);
    (0, dsp_1.enveloppe)(jet, sr, (0, dsp_1.percussif)(0.011, chute));
    (0, dsp_1.ajoute)(s, jet, sr, 0.006, 1.5);
    // la cheminée résonne
    (0, dsp_1.resonne)(s, sr, 0.006, (0, dsp_1.varie)([[78, 0.75, 0.24], [157, 0.55, 0.19], [238, 0.3, 0.14]], al, 0.025), (0, dsp_1.contact)(sr, 0.009));
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[430, 0.25, 0.08], [1180, 0.18, 0.07], [2650, 0.1, 0.05]], al, 0.02), (0, dsp_1.contact)(sr, 0.0004));
    return (0, dsp_1.bords)(s, sr, 0.1);
};
exports.coupPiston = coupPiston;
const verin = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 1.75);
    const clapet = (t, g) => {
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)([[388, 0.6, 0.07], [1170, 0.45, 0.06], [2940, 0.25, 0.04]], al, 0.02), (0, dsp_1.contact)(sr, 0.0003), g);
    };
    clapet(0, 0.9);
    // l'huile force dans l'orifice : sifflement qui se tend
    const huile = (0, dsp_1.bruit)(Math.round(sr * 1.25), al);
    const m = (0, dsp_1.marche)(huile.length, sr, al, 0.02);
    for (let i = 0; i < huile.length; i++)
        huile[i] = huile[i] * Math.max(0.2, 1 + 0.4 * m[i]);
    const tendu = huile.slice();
    (0, dsp_1.filtre)(huile, sr, 'bande', (t) => 1500 + 500 * t, 2.2);
    (0, dsp_1.filtre)(tendu, sr, 'bande', (t) => 520 + 230 * t + 25 * Math.sin(t * 61), 14);
    (0, dsp_1.ajoute)(huile, tendu, sr, 0, 2.2);
    (0, dsp_1.enveloppe)(huile, sr, (t) => Math.min(1, t / 0.09) * Math.min(1, (1.25 - t) / 0.05) * (0.6 + 0.4 * (t / 1.25)));
    (0, dsp_1.ajoute)(s, huile, sr, 0.04, 0.55);
    // la pompe à engrenages cogne derrière
    let t = 0.05;
    while (t < 1.26) {
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)([[96, 0.3, 0.05], [211, 0.2, 0.04]], al, 0.05), (0, dsp_1.contact)(sr, 0.002));
        t += al.entre(0.052, 0.062);
    }
    (0, dsp_1.resonne)(s, sr, 1.3, (0, dsp_1.varie)([[87, 1, 0.22], [203, 0.7, 0.18], [715, 0.35, 0.12], [1610, 0.2, 0.08]], al, 0.02), (0, dsp_1.contact)(sr, 0.0016));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.02, 900, 0.7), sr, 1.3, 0.5);
    clapet(al.entre(1.4, 1.5), 0.45);
    return (0, dsp_1.bords)(s, sr, 0.1);
};
exports.verin = verin;
const volantVanne = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 2.7);
    // trois ou quatre reprises de la main, chaque fois un grincement différent
    let t = 0.02;
    const reprises = 3 + al.entier(2);
    for (let i = 0; i < reprises; i++) {
        const d = al.entre(0.3, 0.52);
        const base = al.entre(180, 330);
        const g = (0, percussions_1.grince)(sr, al, d, (x) => base * (0.75 + 0.55 * Math.sin((Math.PI * x) / d)), [[al.entre(820, 990), 0.5, 0.05], [1730, 0.4, 0.04], [2610, 0.25, 0.03], [373, 0.4, 0.07]], 0.12);
        (0, dsp_1.gain)(g, 0.3 / Math.max(0.01, (0, dsp_1.crete)(g)));
        (0, dsp_1.ajoute)(s, g, sr, t);
        for (let k = 0; k < 3; k++)
            (0, dsp_1.resonne)(s, sr, t + al.entre(0, d), (0, dsp_1.varie)([[1320, 0.2, 0.05], [3050, 0.14, 0.03]], al, 0.05), (0, dsp_1.contact)(sr, 0.00012));
        t += d + al.entre(0.06, 0.16);
        if (t > 2.0)
            break;
    }
    // l'eau et la vapeur s'ébranlent dans la conduite
    const flux = vapeur(sr, al, 1.8, 1100, 0.45);
    (0, dsp_1.enveloppe)(flux, sr, (x) => Math.pow(x / 1.8, 2) * Math.min(1, (1.8 - x) / 0.3));
    (0, dsp_1.ajoute)(s, flux, sr, 0.7, 0.09);
    (0, dsp_1.resonne)(s, sr, Math.min(t, 2.25), (0, dsp_1.varie)([[132, 0.9, 0.25], [287, 0.6, 0.2], [760, 0.3, 0.15]], al), (0, dsp_1.contact)(sr, 0.0018));
    return (0, dsp_1.bords)(s, sr, 0.1);
};
exports.volantVanne = volantVanne;
const tubePneumatique = (sr, al) => {
    const s = (0, dsp_1.vide)(sr, 2.6);
    // clapet d'envoi
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[268, 0.7, 0.08], [905, 0.45, 0.07], [2300, 0.2, 0.05]], al), (0, dsp_1.contact)(sr, 0.0005));
    const air = (0, dsp_1.bruit)(Math.round(sr * 2.0), al);
    const m = (0, dsp_1.marche)(air.length, sr, al, 0.03);
    for (let i = 0; i < air.length; i++)
        air[i] = air[i] * Math.max(0.2, 1 + 0.45 * m[i]);
    const tube = air.slice();
    (0, dsp_1.filtre)(air, sr, 'bande', (t) => 380 + 800 * Math.pow(t / 2, 1.5), 1.6);
    // résonance du tube de laiton
    (0, dsp_1.filtre)(tube, sr, 'bande', 412, 18);
    (0, dsp_1.ajoute)(air, tube, sr, 0, 2.6);
    (0, dsp_1.enveloppe)(air, sr, (t) => Math.min(1, t / 0.22) * Math.min(1, (2 - t) / 0.12));
    (0, dsp_1.ajoute)(s, air, sr, 0.05, 0.75);
    // la cartouche cogne dans les coudes, de plus en plus vite
    let t = 0.2;
    let pas = 0.27;
    while (t < 1.82) {
        (0, dsp_1.resonne)(s, sr, t, (0, dsp_1.varie)([[412, 0.45, 0.12], [1135, 0.35, 0.09], [2225, 0.2, 0.06]], al, 0.015), (0, dsp_1.contact)(sr, 0.0004), 0.35 + (t / 1.8) * 0.5);
        t += pas * al.autour(0.18);
        pas *= 0.84;
        pas = Math.max(0.07, pas);
    }
    (0, dsp_1.resonne)(s, sr, 2.03, (0, dsp_1.varie)([[104, 1, 0.16], [233, 0.6, 0.12], [690, 0.3, 0.08]], al), (0, dsp_1.contact)(sr, 0.004));
    (0, dsp_1.resonne)(s, sr, 2.14, (0, dsp_1.varie)([[905, 0.3, 0.09], [2300, 0.18, 0.05]], al), (0, dsp_1.contact)(sr, 0.0002));
    return (0, dsp_1.bords)(s, sr, 0.1);
};
exports.tubePneumatique = tubePneumatique;
/** Arc en courant continu : crachotements irréguliers, aucun ronflement de secteur. */
function arc(sr, al, duree) {
    const s = (0, dsp_1.vide)(sr, duree);
    let t = 0;
    let ouvert = true;
    let bascule = al.entre(0.05, 0.2);
    while (t < duree) {
        const i = Math.round(t * sr);
        const n = 1 + al.entier(30);
        const a = Math.pow(al.suivant(), 2) * (ouvert ? 1 : 0.08) * (al.suivant() < 0.5 ? -1 : 1);
        for (let k = 0; k < n && i + k < s.length; k++)
            s[i + k] = s[i + k] + a * (al.suivant() * 1.6 - 0.8) * Math.exp(-k / 8);
        t += al.entre(0.00012, 0.0022) * (ouvert ? 1 : 4);
        if (t > bascule) {
            ouvert = !ouvert;
            bascule = t + (ouvert ? al.entre(0.03, 0.22) : al.entre(0.008, 0.07));
        }
    }
    const fond = (0, dsp_1.bruit)(s.length, al);
    const m = (0, dsp_1.marche)(s.length, sr, al, 0.004);
    for (let i = 0; i < s.length; i++)
        fond[i] = fond[i] * Math.pow(Math.max(0, m[i]), 2);
    (0, dsp_1.filtre)(fond, sr, 'haut', 3500, 0.7);
    (0, dsp_1.ajoute)(s, fond, sr, 0, 0.35);
    (0, dsp_1.filtre)(s, sr, 'haut', 700, 0.7);
    (0, dsp_1.filtre)(s, sr, 'pic', 3100, 1.2, 8);
    return s;
}
const arcElectrique = (sr, al) => {
    const d = al.entre(0.5, 0.95);
    const s = arc(sr, al, d);
    (0, dsp_1.enveloppe)(s, sr, (t) => Math.min(1, (d - t) / 0.06) * (1 - 0.4 * (t / d)));
    (0, dsp_1.ajoute)(s, (0, dsp_1.grain)(sr, al, 0.02, 2200, 0.5), sr, 0, 1.4);
    (0, dsp_1.resonne)(s, sr, 0, (0, dsp_1.varie)([[1630, 0.3, 0.08], [3870, 0.2, 0.05]], al, 0.03), (0, dsp_1.contact)(sr, 0.00012));
    return (0, dsp_1.bords)((0, dsp_1.sature)(s, 1.6), sr, 0.03);
};
exports.arcElectrique = arcElectrique;
/** Sifflet d'équipe à vapeur : trois cloches de sifflet légèrement fausses, pression qui monte puis retombe. */
const sireneEquipe = (sr, al) => {
    const duree = 4.6;
    const s = (0, dsp_1.vide)(sr, duree);
    const n = s.length;
    const pression = (t) => Math.min(1, t / 0.55) * (t < 3.5 ? 1 : Math.max(0, 1 - (t - 3.5) / 1.05));
    const houle = (0, dsp_1.marche)(n, sr, al, 0.13);
    const trem = (0, dsp_1.marche)(n, sr, al, 0.035);
    for (const [f, g] of [[233, 1], [294.5, 0.8], [351, 0.65]]) {
        const fa = f * al.autour(0.004);
        let ph = al.entre(0, 1);
        const air = (0, dsp_1.bruit)(n, al);
        (0, dsp_1.filtre)(air, sr, 'bande', fa * 2.01, 8);
        for (let i = 0; i < n; i++) {
            const t = i / sr;
            const p = pression(t);
            // la note grimpe avec la pression et chevrote avec elle
            const freq = fa * (0.84 + 0.16 * Math.sqrt(p)) * (1 + 0.006 * houle[i] + 0.0025 * trem[i]);
            ph += freq / sr;
            const x = 2 * Math.PI * ph;
            // harmoniques par récurrence : un seul sinus et un seul cosinus par échantillon
            const h1 = Math.sin(x), c = 2 * Math.cos(x);
            const h2 = c * h1, h3 = c * h2 - h1, h4 = c * h3 - h2, h5 = c * h4 - h3;
            const corps = h1 + 0.42 * h2 + 0.3 * h3 + 0.12 * h4 + 0.07 * h5;
            s[i] = s[i] + g * p * p * (corps * (1 + 0.09 * trem[i]) + air[i] * 3.5);
        }
    }
    const souffle = vapeur(sr, al, duree, 2400, 0.8);
    (0, dsp_1.enveloppe)(souffle, sr, (t) => pression(t));
    (0, dsp_1.ajoute)(s, souffle, sr, 0, 0.22);
    (0, dsp_1.sature)((0, dsp_1.gain)(s, 1 / Math.max(0.01, (0, dsp_1.crete)(s))), 1.3);
    return (0, dsp_1.bords)(s, sr, 0.2, 0.004);
};
exports.sireneEquipe = sireneEquipe;
/** Cor de colosse : anche géante au fond d'un pavillon, deux tuyaux qui battent. */
const corColosse = (sr, al) => {
    const duree = 6.2;
    const s = (0, dsp_1.vide)(sr, duree);
    const n = s.length;
    const env = (t) => Math.pow(Math.min(1, t / 1.1), 1.6) * (t < 4.4 ? 1 : Math.max(0, 1 - (t - 4.4) / 1.6));
    const houle = (0, dsp_1.marche)(n, sr, al, 0.3);
    const grumeau = (0, dsp_1.marche)(n, sr, al, 0.018);
    for (const [f, g] of [[43.7, 1], [44.55, 0.8], [65.8, 0.3]]) {
        let ph = al.entre(0, 1);
        for (let i = 0; i < n; i++) {
            const t = i / sr;
            const freq = f * (0.93 + 0.07 * Math.min(1, t / 1.4)) * (1 - 0.06 * Math.max(0, t - 4.6) / 1.6) * (1 + 0.004 * houle[i]);
            ph += freq / sr;
            ph -= Math.floor(ph);
            // impulsion d'anche : ouverture brève, riche en harmoniques
            const anche = ph < 0.32 ? Math.sin((Math.PI * ph) / 0.32) : -0.22;
            s[i] = s[i] + g * anche * (1 + 0.16 * grumeau[i]);
        }
    }
    const pavillon = s.slice();
    const metal = s.slice();
    (0, dsp_1.filtre)(pavillon, sr, 'bande', (t) => 150 + 130 * env(t), 2.4);
    (0, dsp_1.filtre)(metal, sr, 'bande', (t) => 380 + 260 * env(t), 4);
    (0, dsp_1.filtre)(s, sr, 'bas', 620, 0.7);
    (0, dsp_1.ajoute)(s, pavillon, sr, 0, 2.2);
    (0, dsp_1.ajoute)(s, metal, sr, 0, 1.3);
    const air = (0, dsp_1.bruit)(n, al);
    (0, dsp_1.filtre)(air, sr, 'bande', 520, 0.8);
    (0, dsp_1.ajoute)(s, air, sr, 0, 0.3);
    (0, dsp_1.enveloppe)(s, sr, env);
    (0, dsp_1.sature)((0, dsp_1.gain)(s, 1 / Math.max(0.01, (0, dsp_1.crete)(s))), 1.8);
    return (0, dsp_1.bords)(s, sr, 0.3, 0.01);
};
exports.corColosse = corColosse;

};
M['./spatial'] = (module, exports, require) => {
"use strict";
// Placement d'une voix : atténuation, air, occlusion, envoi dans la réverbération.
Object.defineProperty(exports, "__esModule", { value: true });
exports.Chaine = exports.distance = exports.vecteur = void 0;
exports.audibilite = audibilite;
const vecteur = (p) => ('x' in p ? [p.x, p.y, p.z] : [p[0], p[1], p[2]]);
exports.vecteur = vecteur;
const distance = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
exports.distance = distance;
/** Ce que l'auditeur en perçoit, de 0 à 1 : sert à choisir les voix à garder. */
function audibilite(p, ecoute) {
    const d = p.position ? (0, exports.distance)(p.position, ecoute) : 0;
    return p.volume * Math.min(1, p.portee / Math.max(p.portee, d)) * (1 - 0.6 * p.occlusion);
}
/** Entrée → fondu → volume → passe-bas → (panoramique vers le sec) et (envoi vers la réverbération). */
class Chaine {
    entree;
    vol;
    filtre;
    envoi;
    panner = null;
    ctx;
    p;
    sec;
    constructor(ctx, p, sec, reverbe, ecoute, t) {
        this.ctx = ctx;
        this.p = p;
        this.sec = sec;
        this.entree = ctx.createGain();
        this.vol = ctx.createGain();
        this.filtre = ctx.createBiquadFilter();
        this.filtre.type = 'lowpass';
        this.filtre.Q.value = 0.5;
        this.envoi = ctx.createGain();
        this.entree.connect(this.vol);
        this.vol.connect(this.filtre);
        if (p.position)
            this.spatialiser(p.position, t);
        else
            this.filtre.connect(sec);
        this.filtre.connect(this.envoi);
        this.envoi.connect(reverbe);
        this.actualiser(ecoute, t, true);
    }
    spatialiser(v, t) {
        const n = this.ctx.createPanner();
        n.panningModel = 'equalpower';
        n.distanceModel = 'inverse';
        n.refDistance = this.p.portee;
        n.rolloffFactor = 1;
        this.panner = n;
        this.filtre.connect(n);
        n.connect(this.sec);
        this.poser(v, t, true);
    }
    poser(v, t, tout_de_suite = false) {
        const n = this.panner;
        if (!n)
            return;
        if (n.positionX) {
            [n.positionX, n.positionY, n.positionZ].forEach((param, i) => {
                if (tout_de_suite)
                    param.value = v[i];
                else
                    param.setTargetAtTime(v[i], t, 0.03);
            });
        }
        else
            n.setPosition(v[0], v[1], v[2]);
    }
    placer(v, ecoute, t) {
        this.p.position = v;
        if (this.panner)
            this.poser(v, t);
        else {
            this.filtre.disconnect(this.sec);
            this.spatialiser(v, t);
        }
        this.actualiser(ecoute, t);
    }
    /** Recalcule ce qui dépend de la distance et de l'obstacle. */
    actualiser(ecoute, t, tout_de_suite = false) {
        const p = this.p;
        const d = p.position ? (0, exports.distance)(p.position, ecoute) : 0;
        const loin = Math.max(0, d - p.portee);
        // l'air mange les aigus au loin ; un mur les coupe franchement
        let f = 19000 / (1 + loin / 45);
        f = Math.exp(Math.log(f) * (1 - p.occlusion) + Math.log(380) * p.occlusion);
        const volume = p.volume * p.niveau * (1 - 0.55 * p.occlusion);
        // le son réfléchi décroît moins vite que le son direct : au loin on n'entend plus que la rue
        const envoi = p.envoi * (p.portee / (p.portee + 0.35 * loin));
        const regle = (param, v) => {
            if (tout_de_suite)
                param.value = v;
            else
                param.setTargetAtTime(v, t, 0.05);
        };
        regle(this.filtre.frequency, Math.min(f, this.ctx.sampleRate * 0.45));
        regle(this.vol.gain, volume);
        regle(this.envoi.gain, envoi);
    }
    eteindre(t, fondu) {
        this.entree.gain.setTargetAtTime(0, t, Math.max(0.003, fondu / 4));
    }
    apparaitre(t, fondu) {
        this.entree.gain.setValueAtTime(0, t);
        this.entree.gain.linearRampToValueAtTime(1, t + fondu);
    }
    liberer() {
        for (const n of [this.entree, this.vol, this.filtre, this.envoi, this.panner])
            n?.disconnect();
    }
}
exports.Chaine = Chaine;

};
M['./voix'] = (module, exports, require) => {
"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.timbreDe = exports.VOIX = void 0;
exports.enLettres = enLettres;
exports.lireChiffres = lireChiffres;
exports.syllabes = syllabes;
exports.analyser = analyser;
exports.prosodie = prosodie;
exports.decouper = decouper;
exports.synthetiserVoix = synthetiserVoix;
// Voix des Ouvrés : un texte français devient une prosodie jouée par un organe mécanique.
const dsp_1 = require("./dsp");
const percussions_1 = require("./percussions");
exports.VOIX = {
    postier: { organe: 'anche', hauteur: 152, debit: 3.3, rugosite: 0.45, etendue: 0.8, taille: 0.92, niveau: 0.62, portee: 4 },
    huissier: { organe: 'anche', hauteur: 84, debit: 2.7, rugosite: 0.6, etendue: 0.55, taille: 0.74, niveau: 0.65, portee: 5 },
    actionnaire: { organe: 'anche', hauteur: 285, debit: 2.5, rugosite: 0.05, etendue: 0.65, taille: 1.3, niveau: 0.3, portee: 2 },
    jarre: { organe: 'soufflet', hauteur: 112, debit: 3.0, rugosite: 0.35, etendue: 0.9, taille: 0.85, niveau: 0.55, portee: 3 },
    colosse: { organe: 'soufflet', hauteur: 52, debit: 1.8, rugosite: 0.7, etendue: 0.5, taille: 0.5, niveau: 0.9, portee: 25 },
    porte: { organe: 'volets', hauteur: 226, debit: 4.6, rugosite: 0.35, etendue: 1.2, taille: 1.1, niveau: 0.55, portee: 4 },
    crieur: { organe: 'disque', hauteur: 196, debit: 4.1, rugosite: 0.2, etendue: 1.25, taille: 1.0, niveau: 0.72, portee: 12 },
    coursier: { organe: 'disque', hauteur: 355, debit: 6.3, rugosite: 0.45, etendue: 1.1, taille: 1.35, niveau: 0.55, portee: 5 },
    enfant: { organe: 'cloche', hauteur: 640, debit: 4.9, rugosite: 0.05, etendue: 1.4, taille: 1.45, niveau: 0.4, portee: 3 },
    veilleur: { organe: 'sifflet', hauteur: 530, debit: 3.4, rugosite: 0.5, etendue: 1.15, taille: 1.0, niveau: 0.42, portee: 6 },
    chauffeur: { organe: 'vapeur', hauteur: 116, debit: 4.0, rugosite: 0.6, etendue: 0.85, taille: 0.82, niveau: 0.62, portee: 4 },
    bras: { organe: 'chaine', hauteur: 290, debit: 5.2, rugosite: 0.5, etendue: 0.9, taille: 1.0, niveau: 0.6, portee: 5 },
};
/** Un nom inconnu venu des données ne doit pas faire tomber le jeu : il parle comme un postier. */
const timbreDe = (v) => (typeof v === 'string' ? exports.VOIX[v] ?? exports.VOIX.postier : v);
exports.timbreDe = timbreDe;
const FORMANTS = {
    a: [760, 1220, 1], ai: [560, 1800, 0.75], e: [420, 2000, 0.55], i: [290, 2350, 0.3], o: [460, 860, 0.7], u: [310, 1750, 0.35],
    ou: [320, 740, 0.3], eu: [430, 1420, 0.55], an: [660, 980, 0.9], on: [450, 720, 0.6], in: [640, 1620, 0.7], neutre: [500, 1450, 0.5],
};
const UNITES = ['zéro', 'un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze', 'treize', 'quatorze', 'quinze', 'seize', 'dix sept', 'dix huit', 'dix neuf'];
const DIZAINES = ['', '', 'vingt', 'trente', 'quarante', 'cinquante', 'soixante', 'soixante', 'quatre vingt', 'quatre vingt'];
/** Nombre entier en toutes lettres (jusqu'à 999 999 999). */
function enLettres(n) {
    if (n < 20)
        return UNITES[n];
    if (n < 100) {
        const d = Math.floor(n / 10);
        let u = n % 10;
        if (d === 7 || d === 9)
            u += 10;
        return DIZAINES[d] + (u ? (u === 1 && d < 7 ? ' et ' : u === 11 && d === 7 ? ' et ' : ' ') + UNITES[u] : '');
    }
    if (n < 1000) {
        const c = Math.floor(n / 100);
        return (c > 1 ? UNITES[c] + ' ' : '') + 'cent' + (n % 100 ? ' ' + enLettres(n % 100) : '');
    }
    if (n < 1e6) {
        const m = Math.floor(n / 1000);
        return (m > 1 ? enLettres(m) + ' ' : '') + 'mille' + (n % 1000 ? ' ' + enLettres(n % 1000) : '');
    }
    if (n < 1e9) {
        const m = Math.floor(n / 1e6);
        return enLettres(m) + (m > 1 ? ' millions' : ' million') + (n % 1e6 ? ' ' + enLettres(n % 1e6) : '');
    }
    return String(n).split('').map((c) => UNITES[Number(c)]).join(' ');
}
const VOY = 'aàâäeéèêëiîïoôöuùûüyœæ';
const NOYAUX = [
    ['eau', 'o', false], ['aî', 'ai', false], ['ain', 'in', true], ['aim', 'in', true], ['ein', 'in', true], ['oin', 'in', true], ['ien', 'in', true], ['œu', 'eu', false],
    ['eu', 'eu', false], ['eû', 'eu', false], ['au', 'o', false], ['ou', 'ou', false], ['où', 'ou', false], ['oû', 'ou', false], ['oi', 'a', false], ['ai', 'ai', false], ['ei', 'ai', false],
    ['an', 'an', true], ['am', 'an', true], ['en', 'an', true], ['em', 'an', true], ['on', 'on', true], ['om', 'on', true], ['in', 'in', true], ['im', 'in', true], ['yn', 'in', true], ['un', 'in', true], ['um', 'in', true],
];
const SIMPLES = { a: 'a', à: 'a', â: 'a', ä: 'a', e: 'neutre', é: 'e', è: 'ai', ê: 'ai', ë: 'ai', i: 'i', î: 'i', ï: 'i', y: 'i', o: 'o', ô: 'o', ö: 'o', u: 'u', ù: 'u', û: 'u', ü: 'u', œ: 'eu', æ: 'e' };
const PLEINS_EN_ENT = new Set(['vent', 'cent', 'dent', 'argent', 'accident', 'absent', 'content', 'moment', 'comment', 'parent', 'urgent', 'agent', 'souvent', 'pourtant', 'lent', 'talent', 'serpent', 'présent']);
const SYMBOLES = {
    th: 'thermes', TH: 'thermes', Th: 'thermes', kg: 'kilos', g: 'grammes', t: 'tonnes', km: 'kilomètres', m: 'mètres', 'm³': 'mètres cubes', cm: 'centimètres', mm: 'millimètres',
    L: 'litres', mL: 'millilitres', s: 'secondes', min: 'minutes', W: 'watts', kW: 'kilowatts', MW: 'mégawatts', Wh: 'wattheures', kWh: 'kilowattheures', V: 'volts', A: 'ampères', Ah: 'ampères heures',
};
const SYMBOLE = new RegExp(`(\\d)\\s*(${Object.keys(SYMBOLES).sort((a, b) => b.length - a.length).join('|')})(?![\\p{L}³])`, 'gu');
/** « 05 » se lit « zéro cinq », comme le matricule « 0417 ». */
const lireEntier = (n) => {
    const zeros = n.length - n.replace(/^0+(?=\d)/, '').length;
    return 'zéro '.repeat(zeros) + enLettres(Number(n));
};
const ordinal = (n) => enLettres(n).replace(/cinq$/, 'cinqu').replace(/neuf$/, 'neuv').replace(/e$/, '') + 'ième';
/** Prix, heures, matricules, unités : tout ce qui s'écrit en chiffres sur une plaque se dit en mots. */
function lireChiffres(texte) {
    // sur une plaque toute en capitales, « A » veut dire « à », pas « ampères »
    const capitales = !/\p{Ll}/u.test(texte);
    return texte
        .replace(/[\u00a0\u202f]/g, ' ')
        .replace(/(\d) (?=\d{3}(?!\d))/g, '$1')
        .replace(/[nN]°\s*/g, ' numéro ')
        .replace(/°\s*[cC]?/g, ' degrés ')
        .replace(/%/g, ' pour cent ')
        .replace(/\+/g, ' plus ')
        .replace(/(^|[\s(:])[−-](?=\d)/g, '$1 moins ')
        .replace(/(\d+)\s*[hH](?!\p{L})(?:\s*(\d{1,2})(?!\d))?/gu, (_, h, m) => ` ${Number(h) === 1 ? 'une heure' : `${lireEntier(h)} heures`} ${m && Number(m) ? enLettres(Number(m)) : ''} `)
        .replace(/(?<!\d)1\s*(?:er)(?!\p{L})/gu, ' premier ')
        .replace(/(?<!\d)1\s*(?:re|ère)(?!\p{L})/gu, ' première ')
        .replace(/(\d+)(?:e|ème)(?!\p{L})/gu, (_, n) => ` ${ordinal(Number(n))} `)
        .replace(SYMBOLE, (tout, d, u) => (capitales && u.length === 1 ? tout : `${d} ${SYMBOLES[u]}`))
        .replace(/(\d+),(\d+)/g, (_, a, b) => ` ${lireEntier(a)} virgule ${lireEntier(b)} `)
        .replace(/\d+/g, (n) => ` ${lireEntier(n)} `);
}
function classe(c) {
    if (!c)
        return 'aucune';
    if (/^(ch|ph)/.test(c))
        return 'souffle';
    const x = c[0];
    if ('pbtdkgqc'.includes(x))
        return 'choc';
    if ('fvszjçx'.includes(x))
        return 'souffle';
    if ('mn'.includes(x))
        return 'nasale';
    if ('lr'.includes(x))
        return 'liquide';
    return 'aucune';
}
/** Découpe un mot en syllabes prononcées. */
function syllabes(mot) {
    let m = mot.toLowerCase();
    if (m.length > 5 && m.endsWith('ent') && !m.endsWith('ment') && !PLEINS_EN_ENT.has(m))
        m = m.slice(0, -3) + 'e';
    if (m.length > 3 && (m.endsWith('er') || m.endsWith('ez')))
        m = m.slice(0, -2) + 'é';
    const nu = m.replace(/s$/, '');
    if (nu.length > 2 && nu.endsWith('e') && !VOY.includes(nu[nu.length - 2]) && [...nu.slice(0, -1)].some((c) => VOY.includes(c)))
        m = nu.slice(0, -1);
    const out = [];
    let attaque = '';
    let i = 0;
    while (i < m.length) {
        const c = m[i];
        // « qu » et « gu » ne font pas de voyelle
        if (c === 'u' && /[qg]$/.test(attaque) && VOY.includes(m[i + 1] ?? '')) {
            i++;
            continue;
        }
        if (!VOY.includes(c)) {
            attaque += c;
            i++;
            continue;
        }
        let noyau = [c, SIMPLES[c] ?? 'neutre'];
        for (const [g, v, nasal] of NOYAUX) {
            if (!m.startsWith(g, i))
                continue;
            const apres = m[i + g.length] ?? '';
            if (nasal && apres && (VOY.includes(apres) || apres === 'n' || apres === 'm'))
                continue;
            noyau = [g, v];
            break;
        }
        out.push({ texte: attaque + noyau[0], voyelle: noyau[1], consonne: classe(attaque.slice(-2) === 'ch' ? 'ch' : attaque.slice(-1)) });
        attaque = '';
        i += noyau[0].length;
    }
    const dernier = out[out.length - 1];
    if (dernier)
        dernier.texte += attaque;
    else
        out.push({ texte: mot, voyelle: 'neutre', consonne: classe(m) });
    return out;
}
function analyser(texte) {
    const prep = lireChiffres(texte).toLowerCase()
        .replace(/\.{2,}/g, '…')
        .replace(/[’']/g, '');
    const groupes = [];
    let mots = [];
    for (const j of prep.match(/[a-zàâäéèêëîïôöùûüçœæ]+|[.!?…,;:—]/g) ?? []) {
        if (/[.!?…,;:—]/.test(j)) {
            const prec = groupes[groupes.length - 1];
            // « ?! » reste une question
            if (!mots.length) {
                if (prec && prec.ponct !== '?' && /[!?…]/.test(j))
                    prec.ponct = j;
                continue;
            }
            groupes.push({ mots, ponct: j });
            mots = [];
        }
        else
            mots.push(j);
    }
    if (mots.length)
        groupes.push({ mots, ponct: '.' });
    return groupes;
}
/** Place les syllabes dans le temps avec leur mélodie. La ponctuation décide du contour. */
function prosodie(texte, voix, al, ton) {
    const notes = [];
    const groupes = analyser(texte);
    const base = 1 / voix.debit;
    const e = voix.etendue;
    let t = 0.04;
    groupes.forEach((g, ig) => {
        const hesite = ton === 'hesitation' || g.ponct === '…' || g.mots.some((m) => m === 'euh' || m === 'heu' || m === 'hm');
        // la question se voit à la fin de la phrase, pas à la virgule
        const question = ton === 'question' || (!ton && g.ponct === '?');
        const ordre = ton === 'ordre' || (!ton && g.ponct === '!');
        const suspendu = /[,;:—]/.test(g.ponct);
        const syl = [];
        for (const m of g.mots)
            syllabes(m).forEach((s, i, tous) => syl.push({ ...s, debutMot: i === 0, finMot: i === tous.length - 1 }));
        const n = syl.length;
        syl.forEach((s, i) => {
            const x = n > 1 ? i / (n - 1) : 1;
            const dernier = i === n - 1;
            let duree = base * al.autour(0.14) * (s.finMot ? 1.12 : 0.92);
            let h0 = 2 - 4 * x + (s.finMot ? 1.3 : 0) + al.entre(-0.8, 0.8);
            let h1 = h0 - 0.6;
            let force = 0.85 + (s.finMot ? 0.15 : 0);
            let attaque = 0.014;
            if (dernier)
                duree *= 1.4;
            if (ordre) {
                duree *= dernier ? 1.0 : 0.76;
                h0 = 5 - 4.5 * x + al.entre(-0.4, 0.4);
                h1 = dernier ? h0 - 6 : h0 - 1;
                force = 1.25;
                attaque = 0.004;
            }
            else if (question) {
                if (i === n - 2) {
                    h0 = 0;
                    h1 = 2.5;
                }
                if (dernier) {
                    h0 = 1.5;
                    h1 = 9;
                    duree *= 1.15;
                    force = 1;
                }
            }
            else if (hesite) {
                duree *= al.entre(1.15, 1.75);
                h0 = -0.5 + al.entre(-1.8, 1.8) - 2 * x;
                h1 = h0 + al.entre(-1.6, 1.2);
                force = al.entre(0.5, 0.85);
                attaque = 0.035;
                if (dernier) {
                    duree *= 1.3;
                    h1 = h0 - 3.5;
                    force = 0.55;
                }
            }
            else if (dernier) {
                if (suspendu) {
                    h0 = 0.5;
                    h1 = 3;
                }
                else {
                    h0 = -2.5;
                    h1 = -6;
                    force = 0.8;
                }
            }
            if (s.voyelle === 'neutre' && !dernier)
                duree *= 0.75;
            notes.push({ debut: t, duree, texte: s.texte, voyelle: s.voyelle, consonne: s.consonne, h0: h0 * e, h1: h1 * e, force, attaque, debutMot: s.debutMot, debutGroupe: i === 0 });
            t += duree;
            if (s.finMot && !dernier) {
                t += base * (ordre ? 0.08 : 0.18) * al.autour(0.5);
                if (hesite && al.suivant() < 0.4)
                    t += al.entre(0.18, 0.45);
            }
        });
        if (ig < groupes.length - 1)
            t += suspendu ? 0.2 : g.ponct === '…' ? 0.65 : ordre ? 0.26 : 0.46;
    });
    return notes;
}
const scie = (ph, dph) => {
    let v = 2 * ph - 1;
    if (ph < dph) {
        const x = ph / dph;
        v -= x + x - x * x - 1;
    }
    else if (ph > 1 - dph) {
        const x = (ph - 1) / dph;
        v -= x * x + x + x + 1;
    }
    return v;
};
/** Saturation de l'anche : approximation rapide de tanh. */
const doux = (x) => (x > 3 ? 1 : x < -3 ? -1 : (x * (27 + x * x)) / (27 + 9 * x * x));
function pistes(notes, voix, sr, n, al) {
    const f0 = new Float32Array(n).fill(voix.hauteur);
    const amp = new Float32Array(n);
    const f1 = new Float32Array(n).fill(500);
    const f2 = new Float32Array(n).fill(1400);
    const souffle = new Float32Array(n);
    const jit = (0, dsp_1.marche)(n, sr, al, 0.007);
    let p1 = 500, p2 = 1400;
    for (const note of notes) {
        const d = Math.round(note.debut * sr);
        const L = Math.round(note.duree * sr);
        let [c1, c2] = FORMANTS[note.voyelle];
        c1 *= voix.taille;
        c2 *= voix.taille;
        const depart2 = note.consonne === 'nasale' ? 260 : note.consonne === 'liquide' ? c2 * 0.7 : p2;
        const queue = Math.round(0.04 * sr);
        // glissé de hauteur par produit successif : une puissance par note, pas par échantillon
        let f = voix.hauteur * Math.pow(2, note.h0 / 12);
        const raison = Math.pow(2, (note.h1 - note.h0) / (12 * Math.max(1, L)));
        const grain0 = voix.rugosite * 0.035;
        for (let k = 0; k < L + queue && d + k < n; k++) {
            const i = d + k;
            const x = Math.min(1, k / L);
            const glisse = Math.min(1, k / (0.045 * sr));
            f1[i] = p1 + (c1 - p1) * glisse;
            f2[i] = depart2 + (c2 - depart2) * glisse;
            f0[i] = f * (1 + jit[i] * grain0);
            if (k < L)
                f *= raison;
            const t = k / sr;
            let a = Math.min(1, t / note.attaque) * (1 - 0.3 * x) * (k < L ? 1 : Math.max(0, 1 - (k - L) / queue));
            if (note.consonne === 'liquide' && t < 0.07)
                a *= 0.65 + 0.35 * Math.cos(2 * Math.PI * 34 * t);
            amp[i] = Math.max(amp[i], a * note.force);
        }
        p1 = c1;
        p2 = c2;
        if (note.consonne === 'souffle') {
            const s = Math.round(0.075 * sr);
            for (let k = 0; k < s; k++) {
                const i = d - Math.round(s * 0.55) + k;
                if (i >= 0 && i < n)
                    souffle[i] = Math.sin((Math.PI * k) / s) * note.force;
            }
        }
    }
    // entre deux syllabes d'un même souffle, la note tient
    let dernier = voix.hauteur;
    for (let i = 0; i < n; i++) {
        if (amp[i] > 0)
            dernier = f0[i];
        else
            f0[i] = dernier;
    }
    return { f0, amp, f1, f2, souffle };
}
function formants(src, p, sr, q1, q2, g1, g2) {
    const a = src.slice();
    const b = src.slice();
    const lit = (piste) => (t) => piste[Math.min(piste.length - 1, Math.round(t * sr))];
    (0, dsp_1.filtre)(a, sr, 'bande', lit(p.f1), q1);
    (0, dsp_1.filtre)(b, sr, 'bande', lit(p.f2), q2);
    for (let i = 0; i < a.length; i++)
        a[i] = a[i] * g1 + b[i] * g2;
    return a;
}
/** Résonance étroite qui suit la note, au rang donné. */
const suit = (s, sr, f0, rang, q) => (0, dsp_1.filtre)(s, sr, 'bande', (t) => f0[Math.min(f0.length - 1, Math.round(t * sr))] * rang, q);
const fois = (s, amp) => {
    for (let i = 0; i < s.length; i++)
        s[i] = s[i] * amp[i];
    return s;
};
/** Claquements, souffles et bruits propres à l'organe, posés sur les consonnes. */
function consonnes(out, notes, sr, al, clac, force) {
    for (const note of notes) {
        if (note.consonne === 'choc') {
            (0, dsp_1.resonne)(out, sr, note.debut, (0, dsp_1.varie)(clac, al, 0.05), (0, dsp_1.contact)(sr, 0.0002), force * note.force);
            (0, dsp_1.ajoute)(out, (0, dsp_1.grain)(sr, al, 0.012, al.entre(1800, 3600), 1.2), sr, note.debut, force * 0.7 * note.force);
        }
        else if (note.consonne === 'nasale') {
            (0, dsp_1.resonne)(out, sr, note.debut, [[210, 0.6, 0.06]], (0, dsp_1.contact)(sr, 0.004), force * 0.6);
        }
    }
}
/** Découpage d'une réplique sans la synthétiser : sous-titres et animation, avec ou sans son. */
function decouper(texte, voix, graine = 0, ton) {
    const al = new dsp_1.Alea((0, dsp_1.graineDe)(texte + voix.organe + voix.hauteur) + graine);
    const notes = prosodie(texte, voix, al, ton);
    const fin = notes.reduce((m, x) => Math.max(m, x.debut + x.duree), 0);
    const queue = voix.organe === 'cloche' || voix.organe === 'chaine' ? 0.7 : 0.25;
    const syllabes = notes.map((x) => ({ debut: x.debut, duree: x.duree, texte: x.texte, ouverture: FORMANTS[x.voyelle][2] * Math.min(1, x.force) }));
    return { al, notes, syllabes, duree: fin + queue };
}
/** Synthèse d'une réplique entière. Rend le signal et le découpage pour animer l'Ouvré. */
function synthetiserVoix(texte, voix, sr, graine = 0, ton) {
    const { al, notes, syllabes: decoupage, duree } = decouper(texte, voix, graine, ton);
    const fin = notes.reduce((m, x) => Math.max(m, x.debut + x.duree), 0);
    const n = Math.round(duree * sr);
    const p = pistes(notes, voix, sr, n, al);
    let out = new Float32Array(n);
    const src = new Float32Array(n);
    const r = voix.rugosite;
    if (voix.organe === 'anche') {
        const grum = (0, dsp_1.marche)(n, sr, al, 0.011);
        let a = 0, b = 0;
        for (let i = 0; i < n; i++) {
            const d = p.f0[i] / sr;
            a += d;
            a -= Math.floor(a);
            b += d * 1.0083;
            b -= Math.floor(b);
            src[i] = doux((scie(a, d) + 0.7 * scie(b, d)) * (1.1 + r)) * (1 + r * 0.6 * grum[i]) * p.amp[i];
        }
        out = formants(src, p, sr, 5, 7, 2.6, 2.0);
        (0, dsp_1.ajoute)(out, (0, dsp_1.filtre)(src.slice(), sr, 'bas', 700, 0.7), sr, 0, 0.35);
        // la condensation bave dans la lame
        let t = al.entre(0.1, 0.6);
        while (r > 0.3 && t < fin) {
            const i = Math.round(t * sr);
            const g = (0, dsp_1.grain)(sr, al, al.entre(0.02, 0.05), al.entre(700, 1600), 9);
            (0, dsp_1.ajoute)(out, g, sr, t, r * p.amp[i] * 1.6);
            t += al.entre(0.25, 0.9);
        }
        consonnes(out, notes, sr, al, [[1250, 0.25, 0.025], [2900, 0.15, 0.015]], 0.5);
    }
    else if (voix.organe === 'soufflet') {
        const air = (0, dsp_1.bruit)(n, al);
        let a = 0;
        for (let i = 0; i < n; i++) {
            const d = p.f0[i] / sr;
            a += d;
            a -= Math.floor(a);
            const pouls = a < 0.5 ? 1 : 0.35;
            src[i] = (scie(a, d) * 0.55 + air[i] * (0.5 + r) * pouls) * p.amp[i];
        }
        out = formants(src, p, sr, 3, 4, 2.4, 1.1);
        (0, dsp_1.ajoute)(out, (0, dsp_1.filtre)(src.slice(), sr, 'bas', 380, 0.8), sr, 0, 0.6);
        // le soufflet de toile geint quand il reprend de l'air
        for (const note of notes) {
            if (!note.debutGroupe)
                continue;
            const g = (0, percussions_1.grince)(sr, al, 0.22, (t) => 45 + 130 * t, [[voix.hauteur * 3.1, 0.5, 0.05], [voix.hauteur * 5.7, 0.3, 0.04]], 0.3);
            (0, dsp_1.ajoute)(out, g, sr, Math.max(0, note.debut - 0.06), 0.13 / Math.max(0.05, (0, dsp_1.crete)(g)));
        }
        consonnes(out, notes, sr, al, [[420, 0.3, 0.03], [990, 0.2, 0.02]], 0.35);
    }
    else if (voix.organe === 'sifflet') {
        const glou = (0, dsp_1.marche)(n, sr, al, 0.021);
        const bulle = (0, dsp_1.marche)(n, sr, al, 0.033);
        let a = 0, vow = 1;
        for (let i = 0; i < n; i++) {
            if ((i & 63) === 0)
                vow = Math.pow(p.f2[i] / 1400, 0.22);
            a += (p.f0[i] * vow * (1 + r * 0.09 * glou[i])) / sr;
            const x = 2 * Math.PI * a;
            const eau = 1 - r * 0.9 * Math.max(0, bulle[i]);
            src[i] = (Math.sin(x) + 0.22 * Math.sin(2 * x) + 0.07 * Math.sin(3 * x)) * eau * p.amp[i];
        }
        out = src.slice();
        const air = fois((0, dsp_1.bruit)(n, al), p.amp);
        const lit = (t) => p.f0[Math.min(n - 1, Math.round(t * sr))] * 2;
        (0, dsp_1.filtre)(air, sr, 'bande', lit, 6);
        (0, dsp_1.ajoute)(out, air, sr, 0, 0.9);
        for (const note of notes) {
            if (note.consonne !== 'choc' && !note.debutMot)
                continue;
            (0, dsp_1.resonne)(out, sr, note.debut, [[voix.hauteur * al.entre(0.8, 1.9), 0.5, 0.035]], (0, dsp_1.contact)(sr, 0.002), 0.6);
        }
    }
    else if (voix.organe === 'volets') {
        const air = (0, dsp_1.bruit)(n, al);
        const irr = (0, dsp_1.marche)(n, sr, al, 0.04);
        let a = 0, v = 0;
        for (let i = 0; i < n; i++) {
            const d = p.f0[i] / sr;
            a += d;
            a -= Math.floor(a);
            v += (p.f0[i] / 6.3) * (1 + r * 0.5 * irr[i]) / sr;
            v -= Math.floor(v);
            const volet = v < 0.62 ? 1 : 0.12;
            src[i] = (scie(a, d) * 0.75 + air[i] * 0.2) * volet * p.amp[i];
        }
        out = formants(src, p, sr, 8, 10, 3.0, 3.2);
        // le conduit derrière les volets suit la note : sans lui, on n'entend ni question ni ordre
        (0, dsp_1.ajoute)(out, suit(src.slice(), sr, p.f0, 2, 6), sr, 0, 2.6);
        const nez = (0, dsp_1.filtre)(src.slice(), sr, 'bande', 2650 * voix.taille, 9);
        (0, dsp_1.ajoute)(out, nez, sr, 0, 2.2);
        for (const note of notes) {
            (0, dsp_1.resonne)(out, sr, note.debut, (0, dsp_1.varie)([[1520, 0.16, 0.022], [3480, 0.1, 0.015]], al, 0.06), (0, dsp_1.contact)(sr, 0.00015), note.force);
        }
        consonnes(out, notes, sr, al, [[880, 0.3, 0.03], [2250, 0.25, 0.02]], 0.45);
    }
    else if (voix.organe === 'vapeur') {
        const air = (0, dsp_1.bruit)(n, al);
        const m = (0, dsp_1.marche)(n, sr, al, 0.006);
        let a = 0;
        for (let i = 0; i < n; i++) {
            a += p.f0[i] / sr;
            a -= Math.floor(a);
            const bat = Math.pow(0.5 + 0.5 * Math.cos(2 * Math.PI * a), 2.2);
            src[i] = air[i] * (0.18 + bat) * (1 + r * 0.6 * m[i]) * p.amp[i];
        }
        out = formants(src, p, sr, 9, 11, 5, 4.2);
        (0, dsp_1.ajoute)(out, (0, dsp_1.filtre)(src.slice(), sr, 'haut', 3800, 0.7), sr, 0, 0.14);
        // le bec du tuyau siffle la note : le souffle seul ne porte pas l'intonation
        (0, dsp_1.ajoute)(out, suit(fois((0, dsp_1.bruit)(n, al), p.amp), sr, p.f0, 4, 30), sr, 0, 45);
        consonnes(out, notes, sr, al, [[640, 0.35, 0.04], [1780, 0.2, 0.025]], 0.55);
    }
    else if (voix.organe === 'disque') {
        const air = (0, dsp_1.bruit)(n, al);
        let a = 0;
        let lance = 0;
        let prochain = 0;
        const departs = notes.filter((x) => x.debutGroupe).map((x) => Math.round(x.debut * sr));
        for (let i = 0; i < n; i++) {
            if (i === departs[prochain]) {
                lance = 0;
                prochain++;
            }
            lance += 1 / sr;
            // le disque prend ses tours à chaque reprise
            const tours = 1 - 0.35 * Math.exp(-lance / 0.05);
            const d = (p.f0[i] * tours) / sr;
            a += d;
            a -= Math.floor(a);
            const trou = a < 0.2 ? Math.sin((Math.PI * a) / 0.2) : -0.125;
            src[i] = (trou * 1.6 + air[i] * (0.08 + r * 0.3) * (a < 0.3 ? 1 : 0.3)) * p.amp[i];
        }
        out = formants(src, p, sr, 4, 6, 1.7, 1.8);
        const pav = (0, dsp_1.filtre)(src.slice(), sr, 'bande', 1180 * voix.taille, 3.5);
        (0, dsp_1.ajoute)(out, pav, sr, 0, 1.3);
        (0, dsp_1.ajoute)(out, (0, dsp_1.filtre)(src.slice(), sr, 'haut', 1800, 0.7), sr, 0, 0.3);
        consonnes(out, notes, sr, al, [[1720, 0.25, 0.02], [3900, 0.15, 0.012]], 0.4);
    }
    else if (voix.organe === 'cloche') {
        for (const note of notes) {
            // la frappe prend le milieu de la glissade, sinon la question ne monte pas
            const f = voix.hauteur * Math.pow(2, (note.h0 + note.h1) / 24);
            const [, c2] = FORMANTS[note.voyelle];
            const clair = Math.min(1, c2 / 2300);
            const modes = [[f, 0.6, 0.55], [f * 1.003, 0.4, 0.5], [f * 2.32, 0.15 + 0.3 * clair, 0.3], [f * 4.25, 0.05 + 0.16 * clair, 0.16], [f * 6.63, 0.06 * clair, 0.08]];
            (0, dsp_1.resonne)(out, sr, note.debut, (0, dsp_1.varie)(modes, al, 0.0015, 0.2), (0, dsp_1.contact)(sr, note.consonne === 'choc' ? 0.0001 : 0.0009), 0.35 * note.force);
            if (note.debutMot)
                (0, dsp_1.ajoute)(out, (0, dsp_1.grain)(sr, al, 0.006, 7000, 2), sr, note.debut, 0.05);
        }
        // le verre chante tant que la syllabe dure (frotté plus que frappé)
        let a = 0;
        for (let i = 0; i < n; i++) {
            a += p.f0[i] / sr;
            const x = 2 * Math.PI * a;
            src[i] = (Math.sin(x) + 0.12 * Math.sin(2.32 * x)) * p.amp[i];
        }
        (0, dsp_1.ajoute)(out, src, sr, 0, 0.45);
    }
    else {
        // chaîne : chaque syllabe est une grappe de maillons dont les anneaux sonnent sur la voyelle
        for (const note of notes) {
            const [c1, c2] = FORMANTS[note.voyelle];
            const k = Math.pow(2, (note.h0 + note.h1) / 24);
            const coups = 2 + Math.round(note.duree * 26);
            for (let i = 0; i < coups; i++) {
                const t = note.debut + (i / coups) * note.duree * al.autour(0.12);
                const g = (i === 0 ? 1 : al.entre(0.15, 0.55)) * note.force;
                const modes = [[c1 * 1.5 * k, 0.4, 0.06], [c2 * 1.4 * k, 0.35, 0.045], [voix.hauteur * k * 2, 0.3, 0.07], [4300 * k, 0.12, 0.02]];
                (0, dsp_1.resonne)(out, sr, t, (0, dsp_1.varie)(modes, al, 0.02, 0.5), (0, dsp_1.contact)(sr, 0.00018), g * 0.5);
            }
            if (note.debutMot)
                (0, dsp_1.resonne)(out, sr, note.debut, (0, dsp_1.varie)([[173, 0.8, 0.22], [477, 0.4, 0.16]], al, 0.02), (0, dsp_1.contact)(sr, 0.002), 0.45);
        }
    }
    // les chuintantes sont un jet, quel que soit l'organe
    const jet = (0, dsp_1.bruit)(n, al);
    (0, dsp_1.filtre)(jet, sr, 'haut', voix.organe === 'volets' ? 3600 : 2500, 0.8);
    (0, dsp_1.ajoute)(out, fois(jet, p.souffle), sr, 0, voix.organe === 'volets' ? 0.4 : 0.17);
    (0, dsp_1.filtre)(out, sr, 'haut', Math.max(30, voix.hauteur * 0.55), 0.7);
    // niveau calé sur l'énergie de la voix, les claquements restant bornés
    let somme = 0, compte = 0;
    for (let i = 0; i < n; i++)
        if (p.amp[i] > 0.3) {
            somme += out[i] * out[i];
            compte++;
        }
    const eff = compte ? Math.sqrt(somme / compte) : 0;
    if (eff > 0)
        (0, dsp_1.gain)(out, 0.2 / eff);
    for (let i = 0; i < n; i++) {
        const v = out[i];
        const a = Math.abs(v);
        if (a > 0.55)
            out[i] = Math.sign(v) * (0.55 + 0.4 * Math.tanh((a - 0.55) / 0.4));
    }
    (0, dsp_1.bords)(out, sr, 0.03, 0.002);
    return { signal: out, syllabes: decoupage, duree: n / sr };
}

};
const cache = {};
function require(n) {
  if (!cache[n]) { const module = { exports: {} }; cache[n] = module; M[n](module, module.exports, require); }
  return cache[n].exports;
}
globalThis.SonModule = require('./index');
})();
