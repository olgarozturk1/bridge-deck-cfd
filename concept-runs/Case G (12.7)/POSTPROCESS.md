# Post-processing: lift, drag and pressure coefficients

Nothing here changes the solver setup. `system/controlDict` already writes
`postProcessing/forceCoeffs/<start>/coefficient.dat` (Cd, Cl, CmPitch; UInf = 25 m/s,
lRef = Aref = 9.4) during the run. These files only read the results.

| File | What it does |
|---|---|
| `postprocess/plot_bridge_forces.py` | Cd and Cl history, plus time-weighted running means (copied from `cfd/bridge_force_plots`) |
| `postprocess/cl_spectrum.py` | Shedding frequency and Strouhal number from Cl (copied from `Resonance`) |
| `postprocess/plot_cp.py` | Mean surface Cp on the bridge patch, upper and lower surfaces, with CSV |
| `system/bridgeCp` | `surfaces` function object that samples wall p on the `bridge` patch for `plot_cp.py` |

Use a case path without spaces. Python needs numpy and matplotlib.

## Cd and Cl (no OpenFOAM step needed)

The inlet ramps to 25 m/s over 2 s and one flow-through of the 450 m domain takes about 18 s,
so start the average well after the transient. Check the plot before choosing; 30 s is a first guess.

```sh
python3 postprocess/plot_bridge_forces.py . --start 30 --out plots
python3 postprocess/cl_spectrum.py postProcessing/forceCoeffs/0/coefficient.dat --t0 30 --D 9.4 --U 25
```

## Cp on the bridge surface

Cp = p / (0.5 UInf^2), because p is kinematic with the outlet at 0 (density cancels). Sample the
written times first (after the run, on the decomposed case):

```sh
mpirun -np 4 postProcess -parallel -func bridgeCp -time '60:100'
python3 postprocess/plot_cp.py . --start 60 --out plots
```

On a reconstructed case use `postProcess -func bridgeCp -time '60:100'` instead.
Alternatively add `#includeFunc bridgeCp` inside `functions` in controlDict before the run.

Limits: only the written times are sampled (every 5 s), so the mean uses few snapshots and
`Cp_std` in `plots/cp_surface.csv` shows how steady it is. `--zmid 4.7` splits upper from lower
surface by height; the nose faces are split by the same rule.

## Status

The three Python scripts were tested on synthetic data in the OpenFOAM file layout. The
`bridgeCp` function object has not been run against OpenFOAM v2606. If `postProcess` rejects it,
or the .raw file layout differs, send the error or the first lines of the .raw file.
