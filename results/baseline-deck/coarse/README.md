# Baseline bridge deck · coarse mesh

The simulation covered 0–62 s using OpenFOAM v2606, pimpleFoam, the k–ω SST turbulence model and 110,572 hexahedral cells. The inlet speed was 25 m/s. The coefficient reference area was 9.4 m² and the air density was 1.23 kg/m³.

![Full lift and drag history with a late-time drag inset](load-history-0-to-62.png)

Shading marks two adjacent windows of five complete lift cycles each, bounded by lift peaks. The inset enlarges late-time drag variations.

| Quantity | 33.00–47.04 s | 47.04–60.56 s |
|---|---:|---:|
| Time-averaged drag coefficient | 1.338 | 1.336 |
| Time-averaged lift coefficient | 1.478 | 1.427 |
| Mean lift period (s) | 2.81 | 2.70 |
| RMS lift coefficient about its window mean | 0.220 | 0.252 |

Mean drag differed by about 0.2% between windows. Lift fluctuation RMS increased by about 15%, so its reported value remains sensitive to the sampling window.

[Download the coefficient history (CSV)](coefficients-0-to-62.csv)

## Solver residuals

![First initial residual per time step](residuals-0-to-62.png)

Dashed lines mark restarts at 6, 12, 24 and 48 s. Each curve shows the initial residual from the first solve for that field at each time step. The load statistics above measure repeatability across physical cycles.

[Compare this run with Micah’s selected case](../../comparison/)
