# Bridge-deck CFD comparison

Over 33.00–60.56 s, the 62 s base case gives 1.8% higher mean drag, 16.0% lower mean lift and 47.5% lower RMS lift fluctuations than Micah’s selected coarse case (`i10_L03`).

| Quantity | 62 s base case | Micah i10_L03 | Base vs Micah |
|---|---:|---:|---:|
| Mean Cd | 1.337 | 1.314 | +1.8% |
| Mean Cl | 1.453 | 1.730 | -16.0% |
| RMS fluctuating Cl | 0.238 | 0.453 | -47.5% |
| Mean Cm,y | 1.846 | 1.907 | -3.2% |
| Mean drag (kN per 1 m span) | 4.831 | 4.746 | +1.8% |
| Mean lift (kN per 1 m span) | 5.250 | 6.249 | -16.0% |
| Mean pitch moment (kN m per 1 m span) | 62.695 | 64.766 | -3.2% |
| Mean lift period (s) | 2.756 | 2.405 | +14.6% |
| Shedding frequency (Hz) | 0.363 | 0.416 | -12.7% |
| Strouhal number | 0.136 | 0.156 | -12.7% |

## Case settings

Both runs used the original deck at 0° incidence, the k–ω SST model, a 9.4 m deck depth, a 9.4 m² reference area and an air density of 1.23 kg/m³.

| Setting | Base | Micah |
|---|---:|---:|
| Run duration (s) | 62 | 100 |
| Common analysis window (s) | 33.00-60.56 | 33.00-60.56 |
| Mesh (cells) | 110572 | 110572 |
| Wind speed (m/s) | 25 | 25 |
| Turbulence intensity (%) | 10 | 10 |
| Inlet length scale (m) | 0.3 | 0.3 |
| Inlet startup | Fixed | 2 s ramp |
| k and omega convection | upwind | linearUpwind |
| Maximum Co setting | 0.5 | 2 |

Means are time-weighted on a common 0.01 s grid. Lift RMS is measured about each window mean. Shedding frequency is the reciprocal of the mean spacing between lift peaks, and the Strouhal number uses deck depth. The base-case lift RMS rose from 0.220 to 0.252 across its two five-cycle windows, so the fluctuation comparison depends on the sampling interval.

[Download the comparison (CSV)](comparison.csv) · [Base-case results](../baseline-deck/coarse/) · [Micah’s force history](https://github.com/olgarozturk1/bridge-deck-cfd/blob/7d8d5f4ad1691b5a5c9b24252e5705c0dad12d1e/micah/sensitivity/i10_L03/postProcessing/forceCoeffs/0/coefficient.dat)
