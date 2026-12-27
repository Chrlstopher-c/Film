"""Vérifie que les constantes de docs/00-canon/03-constantes.md découlent bien les unes des autres."""
import math
def proche(nom, calc, canon, tol=.05):
    ok = abs(calc-canon) <= tol*abs(canon); print(f"{'OK ' if ok else 'KO '} {nom}: calcul {calc:.4g}, canon {canon:g}"); return ok
r = []
# Tables de vapeur saturée (kJ/kg) : 16 bar hf=858,5 hfg=1934,4 ; 4 bar hf=604,7 hfg=2133,4
m, dh, hfg = 6.5, 858.5-604.7, (1934.4+2133.4)/2
vap = m*(1-math.exp(-dh/hfg)); r.append(proche("K-E03 vapeur par charge (kg)", vap, .76))
x = (6.660-1.387)/(7.271-1.387); w = 2768-(449.1+x*2237.8)          # détente isentropique 8 -> 1,3 bar
r.append(proche("K-E04 travail (Wh)", vap*w*.4/3.6, 26.6)); h9, hfg9 = 742.7, (1934.4+2029.5)/2; v9 = m*(1-math.exp(-(858.5-h9)/hfg9))   # vapeur libérée avant 9 bar
r.append(proche("K-E06 pleine force (s)", v9/4.75e-3, 77)); r.append(proche("K-E06 mi-force (s)", v9/2.3e-3, 160))
A = math.pi*.21*.50+2*math.pi*.105**2; q = .06*A*(170-25)/.025       # température moyenne 170 °C
r.append(proche("K-E08 perte (W)", q, 140)); r.append(proche("K-E09 refroidissement (h)", m*dh*1000/q/3600, 3.33))
r.append(proche("K-E07 volume (L)", math.pi*.8**2*4.4, 8.8)); r.append(proche("K-E12 autonomie (h)", 300/57, 5.25)); r.append(proche("K-E15 récupération", 30/600, .05))
F = math.pi*16**2*8; C = F*.055; r.append(proche("K-H03 force (N)", F, 6430)); r.append(proche("K-H04 couple (N.m)", C, 354))
r.append(proche("K-H05 charge (kg)", (C-3.2*9.81*.16)/(.35*9.81), 100)); r.append(proche("K-H06 flexion (s)", .09*F/600, 1)); r.append(proche("K-H07 huile (mL)", math.pi*1.6**2*9, 72))
r.append(proche("K-T02 évaporation (W)", 60*2400/3600, 40)); r.append(proche("K-T04 réserve (h)", 500/60, 8)); r.append(proche("K-C02 masse (kg)", 26+14+17+11+13+12+14+6+9+17+6, 145))
r.append(proche("K-N02 charbon (t/h)", 1800/7.5, 240)); r.append(proche("K-N03 cendre (t/j)", 5760*.1, 576)); r.append(proche("K-N04 appoint (m3/h)", 1800*.55, 990)); r.append(proche("K-N05 vitesse (m/s)", 500/8.08/(8*math.pi*.09), 27))
r.append(proche("K-P04 puissance (kW)", 4*2.5*110/1000, 1.1)); r.append(proche("K-P05 charge (Wh)", 300/.65, 460)); d = 12/7; r.append(proche("K-P06 Ouvrés par poste", d*300/57, 9)); r.append(proche("K-P07 postes", 700000/(d*300/57), 77800))
r.append(proche("K-P07 puissance (MW)", 77800*1.1/1000, 86)); r.append(proche("K-N09 injections (t/h)", 1.4e6*8/24/1000, 470)); r.append(proche("K-N09 dynamos (t/h, 10 kg/kWh)", 86*10, 860)); r.append(proche("K-N09 total (t/h)", 860+470+470, 1800))
r.append(proche("K-A07 solde (th/j)", 14-8-4.6-3, -1.6))
r.append(proche("K-G01 frontière (km)", 5*10/3, 16)); r.append(proche("K-X02 révolution (j)", 2*math.pi*math.sqrt(2.9e8**3/3.986e14)/86400, 18)); r.append(proche("K-X03 tube (m)", 1200**2/(2*150*9.81), 490))
q = (math.exp(-2.7/(290*9.81/1000))-.1)/.9; r.append(proche("K-X05 charge utile (t)", 420*q**3, 13)); r.append(proche("K-X07 éjection (km/s)", 190*9.81/1000, 1.86)); r.append(proche("K-G05 population (M)", 9+3+12+6+4+1+2+4, 41))
raise SystemExit(0 if all(r) else 1)
