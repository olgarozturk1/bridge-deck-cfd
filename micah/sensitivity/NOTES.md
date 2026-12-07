# Sensitivity study: why each run was done and what it showed

Micah, 1–2 December 2026. Base case only (no concepts yet), k-ω SST with pimpleFoam, group coarse mesh
(110,572 cells), U = 25 m/s, D = 9.4 m.

## Why do a sensitivity study at all?
A CFD result has three kinds of error:
- **numerical**: mesh size, time step, discretisation schemes;
- **modelling**: the turbulence model and the inputs it needs (inflow turbulence);
- **statistical**: averaging an unsteady signal over a finite time.

The mesh study (coarse / medium / fine) only covers the first. These runs check the rest on the cheap
coarse mesh, **one setting at a time**, so that any change in the forces can be traced to that setting.
Settings that matter are then fixed **before** the mesh study and the concept runs, so those do not have
to be repeated.

## Reference
`sstCase` (group coarse mesh), extended from 60 s to 80 s. Inlet: 5 % turbulence intensity
(k = 2.34375 m²/s²), length scale L = 1 m (ω = 2.7951 1/s), maximum Courant number 2, first-order
upwind for k and ω. All runs averaged over **40–80 s** (about 5 shedding cycles at St ≈ 0.13).

> **Correction (7 Dec):** these notes first averaged from 25 s. The 10 s block means show the runs are
> still settling until ~30–40 s, so every window now starts at **40 s**. St is now the mean period between
> upward zero crossings of the band-passed C_L (0.08 < St < 0.4) instead of the FFT peak, whose bin width
> (≈ 0.007–0.009) hid real differences. Tables and plots below are the corrected values.

## Batch 1: one change each (2 cores each on the PC, 80 s)

| Run | What was changed | Why it was tested | What it affects |
|---|---|---|---|
| `sens_decay` | SST `decayControl` on (kInf, ωInf = inlet values) | In SST the inlet turbulence decays on the way to the deck (decay time ≈ 1/(0.09 ω) ≈ 4 s vs ≈ 5.4 s travel time), so the deck may see much less turbulence than specified | Turbulence level reaching the deck → shear-layer mixing, separation, vortex shedding |
| `sens_L01` | Inflow length scale 0.1 m instead of 1 m (ω = 27.95), with decayControl | L sets the turbulent viscosity of the incoming wind (ν_t/ν ≈ 57,000 at L = 1 m vs 5,700 at 0.1 m). Large ν_t smooths the flow and damps vortex shedding | Strength of vortex shedding, Strouhal number, mean drag and lift |
| `sens_schemes` | linearUpwind (2nd order) for k and ω instead of upwind (1st order) | 1st-order schemes add numerical diffusion to the turbulence fields | Accuracy of k and ω near the deck and in the wake → turbulent viscosity → forces |
| `sens_Co1` | Maximum Courant number 1 instead of 2 (half the time step) | Checks that the time step is small enough (time-step independence, like a mesh study in time) | Resolution of the shedding cycle → St, fluctuating lift |

### Results (40–80 s; ± = batch-mean uncertainty, 5 batches)

| Run | Cd | Cl | rms Cl | St |
|---|---|---|---|---|
| reference | 1.284 ± 0.001 | 1.254 ± 0.008 | 0.043 ± 0.005 | 0.129 ± 0.040 |
| sens_decay | 1.282 | 1.252 | 0.062 | 0.128 |
| sens_schemes | 1.301 | 1.214 | 0.052 | 0.131 |
| sens_Co1 | 1.283 | 1.252 | 0.044 | 0.129 |
| **sens_L01** | **1.042 ± 0.022** | **2.51 ± 0.48** | **1.40 ± 0.09** | **0.161 ± 0.004** |

At L = 1 m the shedding is dying away (rms Cl only ≈ 0.04), so its St is poorly defined (± 0.04) and its rms Cl
depends on the window. A change only counts if it is larger than its ± value.

### What we concluded
- **Time step (sens_Co1): no effect** (Cd, Cl, St within 0.2 %; rms Cl +0.7 %). maxCo = 2 is kept – it halves the run time.
- **Decay control (sens_decay): no effect on Cd, Cl, St at L = 1 m** (the remaining shedding dies away a little
  more slowly: rms Cl 0.062 vs 0.043, both tiny). Kept on anyway: at small L the inlet turbulence
  would otherwise vanish within ~0.4 s, long before reaching the deck.
- **Turbulence schemes (sens_schemes): small but real** (Cd +1.3 %, larger than its ± 0.1 %). Adopted:
  linearUpwind for k and ω (more accurate, no extra cost).
- **Inflow length scale (sens_L01): dominant.** At L = 1 m the vortex shedding dies away during the run
  (lift swing shrinks from ±0.3 at 20 s to almost nothing by 80 s) – the model's turbulent viscosity smooths
  the flow towards a steady state. At L = 0.1 m the flow stays strongly unsteady: Cd −19 %, rms Cl × 30,
  St 0.161 – much closer to the laminar run (Cd 0.77, rms Cl ≈ 1.0, St 0.19) and to the known behaviour of
  bluff I-girder decks (they do shed vortices – the reason for vortex-induced vibration).
  The lift also switches slowly between two states (Cl ≈ 3.5–4.5 and ≈ 0–1, every 15–25 s), so mean Cl
  needs a much longer average.
- **Statistics:** Cd is well determined (± 0.1–0.8 %); rms Cl and mean Cl are not (± 14–23 %). Longer runs
  are needed for lift quantities.

## Batch 2: inflow length-scale sweep (2 cores each on the PC, 150 s)
Because L dominates, it has to be chosen and justified. All four runs have decayControl on and
linearUpwind for k and ω; **only L differs**. Averaged over 40–150 s (about 45 cycles).

| Run | L [m] | ω [1/s] | inlet ν_t/ν |
|---|---|---|---|
| lsw_L1 | 1 | 2.7951 | 57,433 |
| lsw_L03 | 0.3 | 9.3169 | 17,230 |
| lsw_L01 | 0.1 | 27.951 | 5,743 |
| lsw_L003 | 0.03 | 93.169 | 1,723 |

**Question it answers:** do the forces stop depending on L once L is small enough? If L = 0.03 m and
0.1 m agree, L = 0.1 m can be used with confidence; if not, the inflow turbulence has to be justified from
site / atmospheric data.

### Results (40–150 s; ± = batch-mean uncertainty; St from zero crossings, band 0.08 < St < 0.4)

| L [m] | inlet ν_t/ν | Cd | Cl | rms Cl | St | Flow behaviour (see sweep_timehistory.png) |
|---|---|---|---|---|---|---|
| 1 | 57,433 | 1.291 ± 0.000 | 1.212 ± 0.004 | 0.049 ± 0.002 | 0.124 | almost steady – shedding suppressed |
| 0.3 | 17,230 | 1.314 ± 0.001 | 1.781 ± 0.006 | 0.384 ± 0.001 | 0.160 | clean, regular vortex shedding |
| 0.1 | 5,743 | 1.040 ± 0.008 | 2.198 ± 0.125 | 1.457 ± 0.135 | 0.163 | shedding + slow switching (period ≈ 25 s) |
| 0.03 | 1,723 | 0.798 ± 0.030 | 1.459 ± 0.264 | 1.401 ± 0.109 | 0.175 | irregular, broadband + slow switching (≈ 31 s) |

The 10 s block means show L = 1 m and 0.3 m settled from ~30–40 s; L ≤ 0.1 m never become steady (slow
switching), so their means carry the larger ± values.
For comparison, the laminar icoFoam run gave Cd 0.77, rms Cl ≈ 1.0, St 0.19.

### What the sweep shows
- **The results do NOT become independent of L.** As L shrinks the inflow carries less turbulent
  viscosity, and the solution moves steadily from "nearly steady" (L = 1 m) towards the laminar solution
  (L = 0.03 m: Cd 0.80 vs laminar 0.77).
- **The shedding frequency does settle:** St = 0.160, 0.163, 0.175 for L = 0.3, 0.1, 0.03 m
  (within about 9 %). Only L = 1 m is clearly different (0.124), because the shedding is suppressed there.
- **Drag and lift do not settle:** Cd 1.31 → 1.04 → 0.80. Below L ≈ 0.3 m a slow switching of the lift
  between a high and a low state (period 25–33 s, about 10 shedding cycles) appears and grows; it drives the
  changes in Cd and mean Cl and makes mean Cl uncertain (± 10–13 %).
- So **L is a modelling choice that sets the flow regime**, not a numerical setting that can be converged
  away. It has to be chosen and justified, and reported as the main source of uncertainty of the 2D SST
  results.

### Options for the main runs
1. **L = 0.3 m** – regular shedding, St already within ~5 % of its small-L value, very small statistical
   uncertainty (Cd ± 0.2 %, rms Cl ± 1 %) so concept differences can be resolved with 150 s runs. Drag is
   close to the L = 1 m value.
2. **L = 0.1 m** – closer to the low-turbulence limit, but the slow switching makes Cl uncertain (± 10 %)
   and would need much longer runs to compare concepts on lift.

Whichever is chosen, re-run one or two concepts at the other L to show that the **ranking** of the concepts
(not the absolute values) does not depend on it.

## Batch 3: 10 % inlet intensity (2 Dec)
The lecturer said 5 % intensity was a bit small, and the group's base case now uses 10 % (with L = 1 m,
no decay control). Two points from the sweep for the group:
- the inlet turbulent viscosity is k/ω ∝ I × L, so 10 % with L = 1 m has **twice** the ν_t of lsw_L1, which
  already suppressed the shedding – expect an almost steady flow;
- without decay control, k decays to about 24 % on the way to the deck (ω = 5.59, 5.4 s travel time), so the
  deck sees about **5 %**, not 10 %.

Runs (coarse mesh, decayControl, linearUpwind, 100 s): I = 10 % with L = 0.3, 0.15 and 0.075 m.
i10_L015 has the same inlet ν_t as lsw_L03, to test whether ν_t alone sets the flow regime.

### Results (40–100 s; ± = batch-mean uncertainty)

| Run | I | L [m] | inlet ν_t/ν | Cd | Cl | rms Cl | St | Flow behaviour |
|---|---|---|---|---|---|---|---|---|
| lsw_L03 | 5 % | 0.3 | 17,230 | 1.313 ± 0.001 | 1.785 ± 0.003 | 0.384 ± 0.002 | 0.161 | regular shedding |
| **i10_L03** | **10 %** | **0.3** | 34,460 | **1.311 ± 0.000** | **1.746 ± 0.001** | **0.454 ± 0.000** | **0.156** | **regular shedding** |
| i10_L015 | 10 % | 0.15 | 17,230 | 1.129 ± 0.020 | 2.54 ± 0.18 | 1.21 ± 0.10 | 0.158 | irregular + switching |
| i10_L0075 | 10 % | 0.075 | 8,615 | 1.10 ± 0.05 | 3.2 ± 0.6 | 2.6 ± 0.5 | 0.170 | strongly irregular |

i10_L03 is settled from ~35 s (10 s block means: Cd 1.310–1.319, rms Cl 0.45–0.46 from 40 s on).

### What batch 3 shows
- **ν_t alone does not set the regime.** i10_L015 has the same inlet ν_t as lsw_L03 but behaves very
  differently (Cd −14 %, rms Cl × 3, irregular). The regime follows the **length scale L** much more closely
  than ν_t: at L = 0.3 m both intensities give regular shedding; at smaller L both become irregular.
- **At L = 0.3 m the result hardly depends on the intensity:** doubling I from 5 % to 10 % changes
  Cd by −0.1 %, mean Cl by −2.2 %, St by −3 % and rms Cl by +18 %. The drag and the
  shedding frequency are therefore robust to the uncertain inlet intensity.

### Final inflow setting
**I = 10 % (lecturer), L = 0.3 m** (k = 9.375 m²/s², ω = 18.6339 1/s), decayControl on (kInf, ωInf = inlet
values), linearUpwind for k and ω, maxCo 2, inlet ramp over 2 s. Coarse-mesh result (40–100 s): Cd 1.311,
Cl 1.75, rms Cl 0.454, St 0.156, regular shedding with very small averaging uncertainty (Cd ± 0.1 %).
Reasons: regular, well-resolved shedding; small statistical uncertainty, so concept differences can be
measured in 100 s runs; and Cd / St almost unchanged between 5 % and 10 % at this L.
The length scale remains the main modelling uncertainty of the 2D SST results (see batch 2) and is reported
as such.

## Mesh (first look, old settings)
(Superseded by ../meshstudy; this early check used a 20–30 s window, still inside the start-up.)
Coarse vs medium mesh (R = 1.4), 20–30 s, L = 1 m: Cd 1.278 → 1.264 (−1.1 %), Cl 1.388 → 1.392 (+0.3 %).
This was with the damped, nearly steady flow at L = 1 m; the mesh study is repeated with the final settings
because a strongly unsteady flow is usually more mesh-sensitive.

## Constraints from the brief
- Wind at 0° angle of attack only → no angle-of-attack runs (galloping only discussed qualitatively).
- Solver from an OpenFOAM tutorial → pimpleFoam (k-ω SST) and icoFoam (laminar), both tutorial solvers;
  only settings were varied, never the solver.

## Next steps
1. Share the inflow findings with the group (their 10 % / L = 1 m, no decay control suppresses the shedding,
   and only ~5 % reaches the deck).
2. Base-case mesh study (R = 1, 1.4, 1.96) with the final settings (10 %, L = 0.3 m), 100 s → GCI on Cd,
   St, rms Cl; the coarse level is i10_L03.
3. All six concepts at the chosen mesh level; spot-check A++ and C one level finer.
