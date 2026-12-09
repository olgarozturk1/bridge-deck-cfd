# Resonance analysis

Resonance check of the bridge deck concepts. All structural properties are assumptions (the brief gives none): first vertical mode f_v = 0.19 Hz (range 0.15-0.23 Hz), first torsion mode f_t = 0.38 Hz, damping 0.5 %, mass 5e4 kg/m.

- `Natural_Frequency_Basis.pdf`: why f_v = 0.19 Hz and f_t = 0.38 Hz, with assumptions and references.
- `Resonance_Analysis_Bridge_Deck.pdf`: critical wind speeds, Scruton number and resonant amplitude estimates.
- `Resonance_Check_All_Cases.pdf`: shedding frequency and lock-in amplitude for every concept.
- `Resonance_Chart.png`, `Resonance_Table.png`: amplitude as % of the allowable value, and shedding frequency vs structural frequencies.
- `Resonance_Ucr_Chart.png`, `Resonance_Ucr_Table.png`: wind speed at which each case reaches resonance, U_cr = f D / St.
- `fig.py`, `cases.py`, `ucr.py`, `ucr_fig.py`: scripts that produce the figures and numbers.

Concept E has no results yet and is not included.
