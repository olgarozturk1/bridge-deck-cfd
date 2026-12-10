# Chen wind-tunnel comparison · stationary open bridge deck

**Can our two-dimensional OpenFOAM model reproduce the mean wind loads measured on Chen’s deck?** At zero incidence and a depth-based Reynolds number of 60,000, the model predicts **13% more drag** and **28% less upward lift** than the experimental condition closest to the simulated incoming turbulence. Tilting the deck from 0° to +4° increased drag and reduced upward lift in both CFD and experiment. The CFD captured about 29% of the measured lift reduction. These results give a measured discrepancy for this section and flow condition. The baseline bridge and Concept B have different geometries.

## 1. From the wind-tunnel model to the CFD mesh

![Chen Figure 1. The finite-span model between end plates, its dimensioned open cross section and the wind-tunnel installation](figures/chen-fig1-tunnel-model.png)

*Chen et al. (2019), Figure 1. Panel (a) shows the 1.30 m model, internal ribs and end plates. Panel (b) supplied the dimensions used for the CFD section. Panel (c) shows the turbulence-generating grid upstream of the model.*

We built the **cross section in panel (b)** at tunnel scale. It is 120 mm wide and 60 mm deep, with a 90 mm opening, two 15 mm top flanges and walls inclined 15° from vertical. The CFD geometry uses 1 mm top flanges and a 1.5 mm base. We assumed 1.5 mm inclined walls meeting the flange centrelines and sharp inner bottom corners because the drawing gives no inner bend radius. Air can enter through the opening and circulate inside the cavity. The finite span, ribs, end plates and mounting tubes are omitted in the 2D section.

![Three views of the saved mesh showing the whole tunnel, the open deck with cells in its cavity, and a close-up of the windward flange](figures/chen-computational-mesh.png)

*Three views of the actual 269,382-cell deck mesh, drawn from the saved OpenFOAM points and faces. The orange box in A locates B, and the box in B locates C. The thin fluid cells around the flange are visible at full image size.* [Deck mesh files](bridge-deck/constant/polyMesh/) · [Dimensioned CFD geometry](figures/chen-mesh-geometry.png)

The Chen domain extends from −0.96 to +1.86 m streamwise and from −0.57 to +0.63 m vertically. The deck centreline is at x = 0. Its depth occupies 5% of the 1.20 m tunnel height. One 10 mm cell spans the third direction, with OpenFOAM `empty` front and back boundaries. The floor and ceiling use slip velocity conditions. The level-deck, tilted-deck and empty-tunnel runs use these outer dimensions.

### Domain size relative to the main bridge

B is the **deck width** in each case. Distances below are measured from the centre of the section to the boundary. Use this same origin when comparing inlet and wake lengths.

| Distance or ratio | Main bridge baseline (B = 30 m) | Chen tunnel (B = 0.12 m) |
| --- | ---: | ---: |
| Centre to upstream inlet | 150 m = 5B | 0.96 m = 8B |
| Centre to downstream outlet | 300 m = 10B | 1.86 m = 15.5B |
| Centre to top / to bottom | 150 m / 150 m = 5B each | 0.60 m / 0.60 m = 5B each |
| Deck depth / domain height (blockage) | 9.4 / 300 = 3.13% | 0.060 / 1.20 = 5.00% |

Both sections are vertically centred in domains 10B high. Chen’s section is deeper relative to its width, so it occupies more of the tunnel height. The longer upstream and downstream distances in Chen’s mesh do not enter the blockage calculation. Both Chen deck meshes and the empty-tunnel check share the same outer boundaries. [Selected main bridge baseline](../baseCaseMedium-selected/)


## 2. First run · put the deck in the flow and record its loads

![Chen Figure 4. Incoming velocity points right, drag is downstream and positive lift points up](figures/chen-fig4-force-directions.png)

*Chen et al. (2019), Figure 4. The tilt illustrates the angle convention. Our stationary deck was level at α = 0°, with horizontal wind entering from the left.*

We ran unsteady RANS with `pimpleFoam` and the k–ω SST turbulence model to **1.00 s**. At 15 m/s, a depth of 0.060 m and a kinematic viscosity of 1.5 × 10⁻⁵ m²/s give Re = Ud/ν = 60,000. OpenFOAM integrated the pressure and viscous forces on the deck wall at each time step. Drag is the downstream component (+x) and lift is the upward component (+y).

Chen divides each force by ½ρU² times the **deck depth × tested span**. We used the same convention with our represented span, giving a reference area of 0.060 × 0.010 = **0.0006 m²** and a reference density of 1.2 kg/m³. This makes the resulting dimensionless coefficients comparable across the two spans.

![Time histories of computed drag and lift with the complete lift cycles marked](figures/chen-load-history.png)

*The lift oscillates as the wake sheds. The figure marks 13 complete cycles between about 0.509 and 0.988 s. For the comparison below, we used a fixed 0.50–1.00 s window and weighted each interval by its simulated duration because the solver adjusts its time step. Chen’s experimental means use 100 s of measurements.*

## 3. Second run · measure the incoming turbulence where the deck sits

Chen measured the approaching wind **before installing the model**. A probe beside an installed deck would also feel the deck’s influence. We therefore ran a separate empty tunnel with the same outer dimensions and inlet fields, using a uniform 564 × 41 × 1 mesh. We sampled the undisturbed air at the position already occupied by the deck in the first run. This second run supplied the inflow comparison. The 0° and +4° force coefficients come from their respective deck runs.

![Empty-tunnel computational mesh with the inlet, outlet, upstream probe and deck-position probe labelled](figures/chen-empty-tunnel-probes.png)

*Wind enters from the left. The orange point marks where the centre of the deck section would sit. With the deck removed, this probe samples the incoming air before it encounters the structure. The two labels show the mean energy-equivalent turbulence intensity at each location.* [Mesh definition](empty-tunnel/system/blockMeshDict) · [Probe coordinates](empty-tunnel/system/controlDict)

The original inlet settings came from **GridX74**, for which Chen reports a longitudinal turbulence intensity of 10.5% and an integral length of 36.9 mm. We used its three measured component intensities to set inlet turbulent kinetic energy, k = 2.992 m²/s², and used the integral length as the SST length-scale estimate to set inlet ω = 85.58 s⁻¹. The CFD prescribes these quantities at the inlet. Chen generated turbulence with physical slats upstream.

| Location | x (m) | Mean speed (m/s) | k (m²/s²) | ω (s⁻¹) | Energy-equivalent intensity |
| --- | ---: | ---: | ---: | ---: | ---: |
| CFD inlet, prescribed | −0.96 | 15.00 | 2.992 | 85.58 | 9.41% |
| Empty-tunnel upstream probe | −0.30 | 15.00 | 2.231 | 65.39 | 8.13% |
| Empty-tunnel deck-position probe | 0.00 | 15.00 | 1.995 | 59.05 | **7.69%** |

*Both probes were at y = 0.025 m, z = 0.005 m. They sampled every 0.005 s. The table reports time-weighted means from 0.50 to 1.00 s.* [Probe summary](results/empty-tunnel-probes.csv) · [Raw probe histories](empty-tunnel/postProcessing/inflowProbes/0/)

### How we calculated turbulence intensity at the deck

Chen labels each test by its **longitudinal intensity** $I_u$, which describes fluctuations along the wind. Our SST model provides the turbulent kinetic energy per unit mass, $k$, which includes fluctuations in all three directions. We used an energy-equivalent intensity to compare the two on the same basis.

**CFD calculation.** Let $u',v',w'$ be the three velocity fluctuations and $U$ the local mean wind speed. The overbar denotes an average. From the definition of $k$,

$$
k=\tfrac12\left(\overline{u'^2}+\overline{v'^2}+\overline{w'^2}\right).
$$

Thus $2k$ is the sum of the three mean-square fluctuations. Dividing by three and taking the square root gives an RMS fluctuation speed. Dividing that speed by $U$ gives the energy-equivalent intensity as a fraction. Using the rounded deck-probe values gives

$$
I_{\mathrm{CFD}}=\frac{\sqrt{2k/3}}{U}
\approx\frac{\sqrt{2(1.995)/3}}{15}
=\frac{1.153\,\mathrm{m/s}}{15\,\mathrm{m/s}}\approx 0.0769=7.69\%.
$$

For the reported value, the script evaluated the intensity at each probe sample and then took its time-weighted mean over 0.50–1.00 s. The calculation above reproduces the rounded result. [Probe results](results/empty-tunnel-probes.csv) · [Calculation script](compare.py)

**Experimental calculation.** For GridX94, Chen’s Table 1 gives $I_u=8.7\%$, $I_v/I_u=0.82$ and $I_w/I_u=0.85$. The lateral intensity is therefore $0.82\times8.7\%=7.13\%$, and the vertical intensity is $0.85\times8.7\%=7.40\%$. Taking the RMS across the three components gives

$$
I_{\mathrm{Chen}}=\sqrt{\frac{I_u^2+I_v^2+I_w^2}{3}}
=8.7\%\sqrt{\frac{1+0.82^2+0.85^2}{3}}\approx 7.77\%.
$$

| Chen Table 1 condition | Grid distance upstream | Longitudinal intensity Iu | Energy-equivalent intensity |
| --- | ---: | ---: | ---: |
| GridX94 | 0.94 m | 8.7% | **7.77%** |
| GridX74 | 0.74 m | 10.5% | 9.41% |
| GridX54 | 0.54 m | 13.9% | 12.55% |

**Why we used GridX94 for the force comparison.** The prescribed inlet intensity was 9.41%. Turbulence decayed along the empty tunnel, giving **7.69% at the deck position**. GridX94 was the closest experimental condition at **7.77%**, a difference of **0.08 percentage points**. We selected the reference using the inflow measurement before comparing drag and lift. Chen’s nominal values average 15 measurement positions and several wind speeds, whereas our CFD value comes from one deck-position probe at 15 m/s. The agreement concerns turbulence energy. The individual component intensities, spectrum and GridX94 integral length (44.1 mm) remain unverified at the CFD deck location.

## 4. How to read the two experimental values

![Chen Figure 8a and 8b. Orange rings mark the 8.7 percent open diamonds at zero degrees for drag and lift](figures/chen-fig8-zero-incidence.png)

*Chen et al. (2019), Figure 8(a,b), with orange rings added around the two markers used here. Each marker is already an experimental mean at one angle.*

1. Use **panel (a)** for mean drag and **panel (b)** for mean lift. Both panels report Re = 60,000. Panels (c,d) report shedding quantities at Re = 20,000 and require a different CFD condition.
2. Find **α = 0°** on the horizontal axis of each panel. Read the **open diamond** at that angle. The legend identifies this symbol as GridX94, Iu = 8.7%. The crosses are the original inlet target of 10.5%.
3. Read the height of each diamond against **its own panel’s vertical axis**. The drag diamond gives **Cd ≈ 1.35** and the lift diamond gives **Cl ≈ 1.44**. These are digitised estimates of plotted marker centres. For the +4° comparison, read the same open-diamond series at +4° in each panel.

## 5. What the comparison shows

| Quantity | Chen, GridX94 at 0° | CFD mean, 0.50–1.00 s | CFD mean, 0.75–1.00 s | Difference using 0.50–1.00 s |
| --- | ---: | ---: | ---: | ---: |
| Mean drag coefficient | ≈1.35 | 1.525 | 1.525 | **+13%** |
| Mean lift coefficient | ≈1.44 | 1.027 | 1.028 | **−28%** |

Difference = 100 × (CFD − experiment)/experiment, calculated before rounding the digitised values. Both lift values are positive. The minus sign on the difference means the simulation underpredicts the **magnitude of upward lift**. Changing to the last quarter-second shifts each mean by less than 0.001. The observed sensitivity to the averaging window is small compared with the load discrepancies. [Comparison CSV](results/force-comparison.csv) · [Full history, 50,500 samples](bridge-deck/postProcessing/deckCoeffs/0/coefficient.dat.gz)

![Comparison of turbulence intensity at the deck position and the two mean force coefficients](figures/chen-validation-comparison.png)

### Angle-of-attack check from 0° to +4°

We raised the upstream lip of the stationary deck by rotating the section nose-up to +4°. The inlet wind stayed horizontal at 15 m/s. For both angles we used the same force directions, depth-based Reynolds number (60,000) and time-weighted CFD averaging window (0.50–1.00 s). Chen’s experimental values are approximate readings of the GridX94 open diamonds in Figure 8(a,b).

| Mean coefficient | Chen at 0° | Chen at +4° | Chen change | CFD at 0° | CFD at +4° | CFD change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Drag | 1.348 | 1.470 | +0.122 | 1.525 | 1.702 | +0.177 |
| Lift | 1.436 | 0.643 | −0.793 | 1.027 | 0.795 | −0.232 |

**Drag increased and upward lift decreased in both the experiment and the simulation.** The CFD overpredicted the rise in drag and captured about **29% of the measured drop in lift** (0.232 / 0.793). Lift remained upward at both angles. At +4°, CFD drag was 15.8% above experiment and lift was 23.6% above experiment. These two angles establish the direction of change over this interval.

The +4° run reached 1.00 s. Between 0.517 and 0.992 s, mean lift per complete cycle ranged from 0.8075 to 0.8080 across 12 cycles. The 0.50–1.00 s mean of 0.795 includes partial cycles at the ends. We retained the fixed window to compare both CFD runs on the same basis.

### What can a 2D comparison establish?

Chen’s finite-span model between end plates provides a **sectional force benchmark**. Both methods measure mean force per reference area on the same nominal cross section. Our 2D calculation cannot resolve flow that varies along the span or the effects of the ribs and end plates. The two load differences alone cannot tell us how much comes from that simplification, geometry details, inflow, mesh or turbulence modelling. Published bridge-deck studies have also compared 2D URANS with wind-tunnel data and found the outcome depends on the mesh, turbulence model and quantity examined. [Mannini et al., applicability of URANS and DES to bridge sections](https://flore.unifi.it/handle/2158/1007529)

There is **no universal percentage allowance for using 2D CFD**. A formal accuracy claim needs an intended use, a tolerance for each quantity and estimates of experimental, numerical and input uncertainty. Here we can report the two observed discrepancies. Absolute mean-lift accuracy for the project bridge remains unestablished, and these two stationary angles do not establish accuracy for shedding at another Reynolds number or for galloping. [Interpretation of ASME V&V 20](https://www.marin.nl/en/publications/on-the-interpretation-and-scope-of-the-vv-20-standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer)

### Recommended next check

1. **Inspect the existing deck-wall resolution.** The run notes report final deck y⁺ from 0.14 to 227 (mean 36.9). Map it along the flange tips, inclined walls and base to locate the extremes. Record the wall functions and first-cell heights used there.
2. **Run one systematically finer Chen deck mesh.** The [fine-mesh run folder](fine-mesh/) contains the prepared 1.5 s case and comparison procedure. Resolve the flanges, cavity and near wake more finely while keeping geometry, inflow, wall-treatment strategy and force definitions fixed. Compare both means over equivalent settled windows and check time-step sensitivity separately. This tests whether the loads depend on resolution. A finer mesh can move either coefficient towards or away from experiment. Use three systematically related deck meshes if a grid-convergence uncertainty estimate is needed.
3. **Use the result to choose the next expense.** If the means still change appreciably with refinement, establish numerical convergence first. If they stabilise and lift remains low, check the inflow length scale and corner geometry. A controlled 3D spanwise sensitivity study can then test how much the 2D assumption affects lift. To reproduce the initially intended GridX74 specifically, first recover its target turbulence at the deck position in an empty tunnel, then rerun the deck with those verified inlet conditions.

## Reproduce the comparison

- [Deck case](bridge-deck/) includes the supplied mesh, boundary conditions, solver controls, 1 s fields and full load history. It uses Euler time integration, upwind transport of k and ω, a maximum Courant number of 0.8 and a maximum time step of 2 × 10⁻⁵ s. These settings define the scope of the comparison.
- [Empty-tunnel case](empty-tunnel/) includes the blockMesh dictionary, inlet fields, launch script and probe histories. The [upstream turbulence plot from the deck run](figures/chen-upstream-turbulence.png) is a separate diagnostic taken with the deck present.
- Run `python3 compare.py` in this folder with NumPy installed to regenerate the 0° comparison and probe CSVs. The script reads the compressed coefficient record directly. To expand all supplied deck files in place, use `find bridge-deck -type f -name '*.gz' -exec gunzip -- {} +`. [Post-processing script](compare.py)

**Experimental source.** C. Chen, C. Mannini, G. Bartoli and K. Thiele (2019), *Wind tunnel test on the galloping instability of a bridge deck with open cross section*, 16th D-A-CH conference of the Windtechnologische Gesellschaft. Figures 1 and 4 describe the model and force axes, Table 1 gives inflow conditions, and Figure 8(a,b) supplies the force comparison. [Full paper](https://flore.unifi.it/bitstream/2158/1175463/1/WtG2019_Full-text_CongChen_TU-Braunschweig.pdf)
