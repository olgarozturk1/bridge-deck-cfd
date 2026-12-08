# Concept A++ · 80 s run

![Drag, lift and pitch coefficients](figure/01_load_coefficients.png)

[Figures](figure/) · [Statistics for 25–80 s and both half-windows](window_statistics.csv)

The split ZIP contains the full OpenFOAM case, including the mesh and dictionaries, all seven processor directories, reconstructed fields every 5 s, solver logs, original time histories, CSV exports, figures and plotting script.

To extract on macOS or Linux, download all numbered parts and SHA256SUMS into one folder, then run:

```sh
shasum -a 256 -c SHA256SUMS
cat concept-a-plus-plus.zip.part* > concept-a-plus-plus.zip
unzip concept-a-plus-plus.zip
```
