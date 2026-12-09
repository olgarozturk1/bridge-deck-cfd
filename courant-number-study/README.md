# Courant-number sensitivity of the baseline deck

We selected `maxCo = 2` for adaptive time stepping. On the original 110,572-cell coarse deck mesh, halving the Courant limit to 1 gave essentially the same mean loads, lift fluctuation and shedding frequency.

## Matched runs

Olgar’s Co 1 run continued to 120 s and Micah’s Co 2 run to 100 s. Both used the same fixed deck, 25 m/s inlet speed, 10% turbulence intensity, 0.30 m inlet length scale, k–ω SST model, mesh and discretisation schemes. We compared the shared **25–100 s** interval. The mean loads and RMS lift fluctuation describe that window. The shedding frequency comes from the spacing between successive lift peaks.

| Quantity | maxCo = 1 | maxCo = 2 | Change from Co 1 |
|---|---:|---:|---:|
| Mean drag coefficient | 1.306425 | 1.306422 | <0.001% decrease |
| Mean lift coefficient | 1.73855 | 1.74083 | +0.13% |
| RMS lift fluctuation about the mean | 0.45473 | 0.45490 | +0.04% |
| Mean pitching-moment coefficient | 1.89908 | 1.90099 | +0.10% |
| Shedding frequency (Hz) | 0.41589 | 0.41619 | +0.07% |
| Coefficient samples (one per solver step) | 88,628 | 45,552 | −48.6% |

Mean lift showed the largest relative change among the aerodynamic quantities, about 0.13%. Co 2 therefore gave comparable loads and shedding frequency with roughly half as many steps. The runs used different processor counts (four for Co 1 and two for Co 2), so the step counts are the basis for the efficiency comparison. This supports Co 2 for the tested baseline. The comparison did not measure time-step sensitivity for the modified decks.

## Drag and lift histories, 25–100 s

Each plot overlays the two adaptive runs at the same physical times. The solid blue curve is Co 1 and the dashed orange curve is Co 2. For display, the coefficient records were linearly interpolated at 0.01 s intervals without smoothing or phase alignment.

![Drag coefficient against simulation time for Co 1 and Co 2](drag-co1-co2.png)

![Lift coefficient against simulation time for Co 1 and Co 2](lift-co1-co2.png)

## Run evidence

| Run | Full coefficient history | Adaptive settings | Original case or archive |
|---|---|---|---|
| Co 1 | [coefficient.dat.gz](Co1/coefficient.dat.gz) | [controlDict](Co1/controlDict) | [Olgar’s 120 s run](https://github.com/olgarozturk1/bridge-deck-cfd/tree/53ebfe77d5cacbb7efffacad6d08faf11729ac2d/baseCase_results_/coarse-Co1-0-to-120s) |
| Co 2 | [coefficient.dat](Co2/coefficient.dat) | [controlDict](Co2/controlDict) | [Micah’s 100 s run](https://github.com/olgarozturk1/bridge-deck-cfd/tree/90730c47f68282609f7ce0d2e4f41d9200a433b5/micah/sensitivity/i10_L03) |

The [project notes](../notes.md#selected-courant-limit-for-subsequent-cases) record the common-window statistics. The [earlier 62 s comparison](../results/comparison/) also changed inlet startup and turbulence convection schemes, so it cannot isolate the effect of the Courant limit.
