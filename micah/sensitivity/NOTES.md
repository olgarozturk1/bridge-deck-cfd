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
upwind for k and ω. All runs averaged over **25–80 s** (about 7 shedding cycles at St ≈ 0.12).

## Batch 1: one change each (2 cores each on the PC, 80 s)

| Run | What was changed | Why it was tested | What it affects |
|---|---|---|---|
| `sens_decay` | SST `decayControl` on (kInf, ωInf = inlet values) | In SST the inlet turbulence decays on the way to the deck (decay time ≈ 1/(0.09 ω) ≈ 4 s vs ≈ 5.4 s travel time), so the deck may see much less turbulence than specified | Turbulence level reaching the deck → shear-layer mixing, separation, vortex shedding |
| `sens_L01` | Inflow length scale 0.1 m instead of 1 m (ω = 27.95), with decayControl | L sets the turbulent viscosity of the incoming wind (ν_t/ν ≈ 57,000 at L = 1 m vs 5,700 at 0.1 m). Large ν_t smooths the flow and damps vortex shedding | Strength of vortex shedding, Strouhal number, mean drag and lift |
| `sens_schemes` | linearUpwind (2nd order) for k and ω instead of upwind (1st order) | 1st-order schemes add numerical diffusion to the turbulence fields | Accuracy of k and ω near the deck and in the wake → turbulent viscosity → forces |
| `sens_Co1` | Maximum Courant number 1 instead of 2 (half the time step) | Checks that the time step is small enough (time-step independence, like a mesh study in time) | Resolution of the shedding cycle → St, fluctuating lift |

### Results (25–80 s; ± = batch-mean uncertainty, 5 batches)

| Run | Cd | Cl | rms Cl | St |
|---|---|---|---|---|
| reference | 1.284 ± 0.001 | 1.278 ± 0.021 | 0.075 ± 0.014 | 0.123 |
| sens_decay | 1.281 | 1.264 | 0.075 | 0.130 |
| sens_schemes | 1.302 | 1.244 | 0.091 | 0.130 |
| sens_Co1 | 1.283 | 1.275 | 0.074 | 0.123 |
| **sens_L01** | **1.034 ± 0.008** | **2.29 ± 0.52** | **1.54 ± 0.14** | **0.164** |

St can only be resolved to about ± 0.003 and in steps of ≈ 0.007 over a 55 s window, so 0.123 vs 0.130 is
one step and not significant. A change only counts if it is larger than its ± value.

### What we concluded
- **Time step (sens_Co1): no effect** (all within 0.3 %). maxCo = 2 is kept – it halves the run time.
- **Decay control (sens_decay): no effect at L = 1 m.** Kept on anyway: at small L the inlet turbulence
  would otherwise vanish within ~0.4 s, long before reaching the deck.
- **Turbulence schemes (sens_schemes): small but real** (Cd +1.4 %, larger than its ± 0.1 %). Adopted:
  linearUpwind for k and ω (more accurate, no extra cost).
- **Inflow length scale (sens_L01): dominant.** At L = 1 m the vortex shedding dies away during the run
  (lift swing shrinks from ±0.3 at 20 s to almost nothing by 80 s) – the model's turbulent viscosity smooths
  the flow towards a steady state. At L = 0.1 m the flow stays strongly unsteady: Cd −19 %, rms Cl × 20,
  St 0.164 – much closer to the laminar run (Cd 0.77, rms Cl ≈ 1.0, St 0.18) and to the known behaviour of
  bluff I-girder decks (they do shed vortices – the reason for vortex-induced vibration).
  The lift also switches slowly between two states (Cl ≈ 3.5–4.5 and ≈ 0–1, every 15–25 s), so mean Cl
  needs a much longer average.
- **Statistics:** Cd is well determined (± 0.1–0.8 %); rms Cl and mean Cl are not (± 14–23 %). Longer runs
  are needed for lift quantities.

## Batch 2: inflow length-scale sweep (2 cores each on the PC, 150 s)
Because L dominates, it has to be chosen and justified. All four runs have decayControl on and
linearUpwind for k and ω; **only L differs**. Averaged over 25–150 s (about 30 cycles).

| Run | L [m] | ω [1/s] | inlet ν_t/ν |
|---|---|---|---|
| lsw_L1 | 1 | 2.7951 | 57,433 |
| lsw_L03 | 0.3 | 9.3169 | 17,230 |
| lsw_L01 | 0.1 | 27.951 | 5,743 |
| lsw_L003 | 0.03 | 93.169 | 1,723 |

**Question it answers:** do the forces stop depending on L once L is small enough? If L = 0.03 m and
0.1 m agree, L = 0.1 m can be used with confidence; if not, the inflow turbulence has to be justified from
site / atmospheric data.

### Results (25–150 s; ± = batch-mean uncertainty; St from the shedding peak, 0.08 < St < 0.4)

| L [m] | inlet ν_t/ν | Cd | Cl | rms Cl | St | Flow behaviour (see sweep_timehistory.png) |
|---|---|---|---|---|---|---|
| 1 | 57,433 | 1.291 ± 0.000 | 1.218 ± 0.008 | 0.056 ± 0.006 | 0.123 | almost steady – shedding suppressed |
| 0.3 | 17,230 | 1.312 ± 0.003 | 1.773 ± 0.007 | 0.388 ± 0.005 | 0.159 | clean, regular vortex shedding |
| 0.1 | 5,743 | 1.039 ± 0.009 | 2.245 ± 0.200 | 1.455 ± 0.123 | 0.162 | shedding + slow switching (period ≈ 25 s) |
| 0.03 | 1,723 | 0.783 ± 0.032 | 1.510 ± 0.150 | 1.364 ± 0.055 | 0.168 | irregular, broadband + slow switching (≈ 31 s) |

Averaging over 50–150 s instead gives the same values within their ± (Cd 1.291 / 1.315 / 1.046 / 0.793,
St 0.124 / 0.162 / 0.162 / 0.165), so the windows are long enough.
For comparison, the laminar icoFoam run gave Cd 0.77, rms Cl ≈ 1.0, St 0.18.

### What the sweep shows
- **The results do NOT become independent of L.** As L shrinks the inflow carries less turbulent
  viscosity, and the solution moves steadily from "nearly steady" (L = 1 m) towards the laminar solution
  (L = 0.03 m: Cd 0.78 vs laminar 0.77).
- **The shedding frequency does settle:** St = 0.159, 0.162, 0.165–0.168 for L = 0.3, 0.1, 0.03 m
  (within about 5 %). Only L = 1 m is clearly different (0.123), because the shedding is suppressed there.
- **Drag and lift do not settle:** Cd 1.31 → 1.04 → 0.78. Below L ≈ 0.3 m a slow switching of the lift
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

### Results (25–100 s; ± = batch-mean uncertainty)

| Run | I | L [m] | inlet ν_t/ν | Cd | Cl | rms Cl | St | Flow behaviour |
|---|---|---|---|---|---|---|---|---|
| lsw_L03 | 5 % | 0.3 | 17,230 | 1.309 ± 0.004 | 1.770 ± 0.017 | 0.391 ± 0.006 | 0.160 | regular shedding |
| **i10_L03** | **10 %** | **0.3** | 34,460 | **1.306 ± 0.005** | **1.741 ± 0.009** | **0.455 ± 0.003** | **0.155** | **regular shedding** |
| i10_L015 | 10 % | 0.15 | 17,230 | 1.125 ± 0.012 | 2.61 ± 0.11 | 1.17 ± 0.05 | 0.160 | irregular + switching |
| i10_L0075 | 10 % | 0.075 | 8,615 | 1.07 ± 0.08 | 3.4 ± 0.7 | 2.4 ± 0.4 | 0.165 | strongly irregular |

Averaging over 50–100 s gives the same values within their ± (i10_L03: Cd 1.312, rms Cl 0.455, St 0.158).

### What batch 3 shows
- **ν_t alone does not set the regime.** i10_L015 has the same inlet ν_t as lsw_L03 but behaves very
  differently (Cd −14 %, rms Cl × 3, irregular). The regime follows the **length scale L** much more closely
  than ν_t: at L = 0.3 m both intensities give regular shedding; at smaller L both become irregular.
- **At L = 0.3 m the result hardly depends on the intensity:** doubling I from 5 % to 10 % changes
  Cd by −0.2 %, mean Cl by −1.7 %, St by −3 % (one frequency step) and rms Cl by +16 %. The drag and the
  shedding frequency are therefore robust to the uncertain inlet intensity.

### Final inflow setting
**I = 10 % (lecturer), L = 0.3 m** (k = 9.375 m²/s², ω = 18.6339 1/s), decayControl on (kInf, ωInf = inlet
values), linearUpwind for k and ω, maxCo 2, inlet ramp over 2 s. Coarse-mesh result: Cd 1.306, Cl 1.74,
rms Cl 0.455, St 0.155–0.158, regular shedding with very small averaging uncertainty (Cd ± 0.4 %).
Reasons: regular, well-resolved shedding; small statistical uncertainty, so concept differences can be
measured in 100 s runs; and Cd / St almost unchanged between 5 % and 10 % at this L.
The length scale remains the main modelling uncertainty of the 2D SST results (see batch 2) and is reported
as such.

## Mesh (first look, old settings)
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
