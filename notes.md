### 26 Nov - Zach - First Mesh and domain #11

First Mesh is proposed. See baseCase/MESH.md for the dimensions, boundry names and names


### 27 Nov - Olgar and Adrien - review on First Mesh and domain #11

- We need to use adaptive meshing? around the obstacle since the geometry is not uniform, the meshing
SimpleGrading doesnt work we think.

Domain size justification:

- Domain size is adpoted using the papers recommendations for the similar geometries
https://www.tandfonline.com/doi/pdf/10.1080/19942060.2020.1844805?utm_source=chatgpt.com. 

Can be found under baseCase/figures/Proposed_new_domain_jpeg 

- Blockage check is done and found that =  Height of the deck / z domain x 100 = 9.4 / 300 x 100 = 3.13%. 
This blockage ratio is below the 5% maximum specified for bridge virtual wind-tunnel 
simulations in JTG/T 3360-01-2018 (Appendix D, Clause D.2.1). https://xxgk.mot.gov.cn/2020/jigou/glj/202006/P020230330569591490998.pdf?utm_source=chatgpt.com
Look at the lecture notes for the reference

- After we run the sim, we can observe at the downstream the shedding periods and its common practie to observe few 
shedding cycles. (WE NEED TO CONFIRM THAT LATER )

### 29 Nov — Baseline turbulence settings

- **Model.** The base case uses $k$–$\omega$ SST to model near-wall flow and separation around the deck. 
The molecular kinematic viscosity of air is $\nu = 1.46 \times 10^{-5}$ m²/s. 
[OpenFOAM SST model](https://doc.openfoam.com/2606/tools/processing/models/turbulence/ras/linear-evm/rtm/kOmegaSST/)

- **Inlet.** The specified mean wind speed is $U = 25$ m/s. We use $I = 5\%$ as a baseline: 
the Indian River Inlet Bridge deck-section wind-tunnel test measured approximately 5% longitudinal and 4% vertical turbulence intensity. 
We assume isotropy to estimate $k = 1.5(UI)^2 = 2.34375$ m²/s². [Case inlet](baseCase/MESH.md#handoff-for-field-setup) · 
[Wind-tunnel report, p. xiv (PDF p. 14)](https://deldot.gov/information/projects/indian_river_bridge/pdf/rfp/new_docs/Reference_Documents/Wind_Effects/final_report_wind_effects.pdf#page=14)

- **Length scale.** The baseline assumes an inlet mixing length $L = 1.0$ m.
 With $C_\mu = 0.09$, this gives $\omega = \sqrt{k}/(C_\mu^{1/4}L) = 2.7951$ s⁻¹. The OpenFOAM reference supports the conversion. 
 The value of $L$ remains a modelling assumption pending site or wind-tunnel data. [OpenFOAM inlet formula](https://api.openfoam.com/2306/classFoam_1_1turbulentMixingLengthFrequencyInletFvPatchScalarField.html)

- **Eddy viscosity and walls.** The initial field uses `nut = 0` m²/s; SST updates it during the run.
The deck uses `kqRWallFunction` for $k$, `omegaWallFunction` for $\omega$ and `nutkWallFunction` for eddy viscosity. [Field files](baseCase/0)

 OpenFOAM turbulenceProperties and URANS

For OpenFOAM v2606, save the [model dictionary](baseCase/constant/Turbulence%20properties) 
as `constant/turbulenceProperties` (lowercase initial, no space). `simulationType RAS;` selects Reynolds-averaged modelling, 
and `RASModel kOmegaSST;` selects the shear stress transport closure for `k` and `omega`. Keep `RAS` for URANS: `pimpleFoam` 
with a transient time scheme advances the mean flow in physical time. `turbulence on;` enables the model, 
and `printCoeffs on;` writes its coefficients to the solver log.

### 29 Nov - Mesh Refinment and general meshing

- We prepared the baseline mesh for the 450 m × 300 m domain and agreed to use it as the coarse starting mesh for our first run. 
It contains 110,572 hexahedral cells, with smaller cells around the deck and girders and gradually larger cells downstream. 
The mesh passed OpenFOAM’s checkMesh checks. After the first run, we will check the near-wall \(y^+\) values. In #8, we will compare 
lift and drag coefficients across three mesh resolutions to assess mesh sensitivity.

### 30 Nov - brief question "5. For your chosen solver, find an example simulation from within the $FOAM_TUTORIALS folder."

Use $FOAM_TUTORIALS/incompressible/pimpleFoam/RAS/wingMotion/wingMotion2D_pimpleFoam from OpenFOAM v2606. 
Its system/controlDict selects pimpleFoam and its constant/turbulenceProperties selects kOmegaSST.
 Use the numerical settings as a starting point for the stationary bridge. The wing-motion settings apply only to the tutorial.
 -FOR MORE DETAIL LOOK GITHUB BACKLOG #1 -

 ### 30 Nov - To decide the timestep and full sim time and max Courant number

 Under basecase/system you can find fvSchemes, fvSolutions and controlDict. We keep the first two as it is from the basecase/verification/mesh-only/system/
 that we used to sim the mesh and apply. But we change the controlDict. The main parameters we look after are the total #1 timestep, #2 sim time 
 and the #3 max Courant Number.  

#1 
To decide the time step we have simmed a startup case. We runed pimpleFoam for initial airflow calculations to see what is happening in the
first few calculations. We have observed that for given fixed (adjustTimeStep no) time step deltaT = 0.0001s we have (3 steps) max Courant Number= 0.54
and for deltaT being = 0.00009s we have max (just for 1 step) Caourant numebr = 0.49. 
Therefore we employ deltaT = 0.00009s and max Courant Numer =0.5. For detailed calculations please find the obsidian note on 30Nov on groupchat.

#2
The deck is 30 m wide in the wind direction. At the inlet speed of 25 m/s, the time for air to travel one deck width is $B/U_\infty = 30/25 = 1.2$ s. 
We chose five of these travel times as a first checkpoint, giving an initial run duration of $5 \times 1.2 = 6$ s.
Five is a practical choice for the first inspection. It gives the flow several deck-width travel times to develop while keeping the initial run short.
The number of vortex-shedding cycles in those 6 s must be determined from the lift-coefficient history. 
At 6 s, we will inspect $C_L(t)$ and extend the run until the lift oscillations show consistent spacing and amplitude over several cycles.

### 1 Dec - Changed write intervals (how we save the sim both for the plots and general)

So we have add under baseCase/system/controlDict two main interval writers:

#1 The outer writeInterval = 0.1 to save the full flow fields every 0.1s. That gives 60 Snapshot for paraview and down from 600 from the old one we choose 0.01
#2 The writeInterval 0.01 inside the both functions are write a row of force and coefficent values about every 0.01s. That gives about 600 readings for each history.

### 2 Dec — Revised inlet turbulence and initial fields

After the talk with Marious we made these following changes:

Following feedback that the 29 Nov inlet turbulence intensity was too low, we increased it from 5% to 10% for the base case. At the design wind speed of 25 m/s this corresponds to a streamwise RMS velocity fluctuation of 2.5 m/s. The 10% value is prescribed at the inlet. The turbulence intensity reaching the deck can be checked separately in the upstream flow.

| Field | 29 Nov value | Revised value | Where it applies |
| --- | ---: | ---: | --- |
| [k](baseCase/0/k) | 2.34375 m²/s² | 9.375 m²/s² | Initial field and inlet |
| [omega](baseCase/0/omega) | 2.7951 s⁻¹ | 5.5902 s⁻¹ | Initial field and inlet |
| [nut](baseCase/0/nut) | 0 m²/s | 1.6770 m²/s | Initial internal field |

Assuming isotropic inlet turbulence, we used `k = 1.5 (U I)²` with `I = 0.10`. With mixing length `L = 1 m` and `Cμ = 0.09`, `ω = √k / (Cμ^(1/4) L)`. We initialized the internal eddy viscosity using `νt = k/ω = 9.375/5.5902 ≈ 1.6770 m²/s`. During the run, the SST model updates the eddy viscosity and the bridge patch uses `nutkWallFunction`.

### 2 Dec - Output solvers added and ready to run

We have added the bridge_posprocess_uğdated.py for drag lift and coefficents plots also the Sthrodual number using lecture p05.

We added also plot_residuals.py to observe residiual history from the lecture p05.

### 2 Dec - Comparasion with Micah's runs and our propsoed cahnges before the run L=0.3m

We agreed with Micah to compare our multiple runs for the course meshsses considering what are similar and what are different. 

So from the independent runs that Micah have done, we have concluded that L=1 is too high for the turbulent lenght scale. Therefore we change L=0.3 that Micah have confirmed that he obseerved converged when L<3 so that we can use use that i nthis case. Therefore with the turbulence itnenstiy being 10 percent we are having k equal to 9.375 m^2/s^2 omega equal to 18.6339 1/s

### 3 Dec - We finished the first run for 6 second and deciided to run for more 6 second 

So we finished 6second to extend 6 second more to 12 second so that the results can converge and will update here with the results

### 4 Dec - The run became total 62 seconds.... 

We run the first sim for the course mesh for our base case and it first we tried 6s periods for example 6-12 and then 12-18 and go on but we started to observe converge around 30th seconds and go on so the analysis is for later to do, but the residuals were looking fine. 

On the write interval we changed it during the 12th second of the simulation becuase to observe more smooth parview animation but it doesnt work like that so next time I think we might use the write interval stay at 0.5s.

Therefore the simulation time I think needs to be min 30s. Thats what we observed. 





### 4 Dec — Coarse baseline compared with Micah’s selected case

Over 33.00–60.56 s, the 62 s base run gave 1.8% higher mean drag, 16.0% lower mean lift and 47.5% lower RMS lift fluctuations than Micah’s `i10_L03` run. [Comparison table and case settings](results/comparison/)


### 5 Dec — Mesh and Courant-number sensitivity

The team's sensitivity tests showed that lift and the lift coefficient were sensitive to mesh resolution. Varying the maximum Courant number (`maxCo`) over the tested range had little effect on the aerodynamic coefficients. We will therefore keep `maxCo` fixed across mesh comparisons to isolate the effect of grid resolution, and compare mean lift coefficient and RMS lift fluctuations over the same sampling window.

#### Selected Courant limit for subsequent cases

We selected `maxCo = 2` with adaptive time stepping for subsequent bridge-deck simulations. We compared the 120 s run at `maxCo = 1` with Micah’s 100 s run at `maxCo = 2` using the same coarse mesh, inlet conditions and numerical schemes. Both histories were evaluated over 25–100 s.

| Quantity | maxCo = 1 | maxCo = 2 | Change relative to maxCo = 1 |
|---|---:|---:|---:|
| Mean drag coefficient | 1.306425 | 1.306422 | <0.001% |
| Mean lift coefficient | 1.73855 | 1.74083 | +0.13% |
| RMS lift fluctuation coefficient | 0.45473 | 0.45490 | +0.04% |
| Mean pitching-moment coefficient | 1.89908 | 1.90099 | +0.10% |
| Shedding frequency from lift-peak spacing (Hz) | 0.41589 | 0.41619 | +0.07% |

The higher limit reproduced both the strength and frequency of lift oscillations while allowing larger time steps. The common window contained 45,552 coefficient records at `maxCo = 2`, compared with 88,628 at `maxCo = 1`. For this baseline, the smaller time step offered little benefit for the quantities used to rank deck designs. Keeping the same Courant limit across cases lets us focus computational effort on mesh sensitivity and sampling enough shedding cycles.

[120 s baseline run](https://github.com/olgarozturk1/bridge-deck-cfd/tree/01096c1/baseCase_results_/coarse-Co1-0-to-120s) · [Micah’s reference run](https://github.com/olgarozturk1/bridge-deck-cfd/tree/90730c4/micah/sensitivity/i10_L03)
