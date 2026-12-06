# All-corner STA audit: tt_um_manchester_encoder

Netlist `/foss/designs/DUTh_TTGF26c_students/builds/manchester-encoder/final/harden/runs/wokwi/final/nl/tt_um_manchester_encoder.nl.v`, SDC `/foss/designs/DUTh_TTGF26c_students/builds/manchester-encoder/final/harden/runs/wokwi/final/sdc/tt_um_manchester_encoder.sdc` (LibreLane/TT generic constraints), propagated clocks, SPEF per RC corner.

Setup (max) worst slack ns [violating endpoints / endpoints] per path group:

| Corner | reg→reg | in→reg | reg→out | in→out | Hold worst | Hold TNS | DRV slew/cap/fanout | Unconstr. | Clk insertion min/max, skew |
|---|---|---|---|---|---|---|---|---|---|
| nom_tt_025C_3v30 | +40.36 [0/73] | +31.69 [0/72] | +36.00 [0/3] | n/a | +1.11 | +0.00 | 0/1/1 | 0 | 0.95/1.08, 0.12 |
| min_tt_025C_3v30 | +40.46 [0/73] | +31.77 [0/72] | +36.03 [0/3] | n/a | +1.09 | +0.00 | 0/1/1 | 0 | 0.94/1.06, 0.12 |
| max_tt_025C_3v30 | +40.23 [0/73] | +31.60 [0/72] | +35.96 [0/3] | n/a | +1.11 | +0.00 | 0/1/1 | 0 | 0.96/1.09, 0.13 |
| nom_ss_125C_3v00 | +30.89 [0/73] | +23.37 [0/72] | +32.36 [0/3] | n/a | +2.49 | +0.00 | 43/1/1 | 0 | 1.83/2.06, 0.24 |
| min_ss_125C_3v00 | +31.09 [0/73] | +23.51 [0/72] | +32.43 [0/3] | n/a | +2.46 | +0.00 | 43/1/1 | 0 | 1.81/2.04, 0.23 |
| max_ss_125C_3v00 | +30.64 [0/73] | +23.20 [0/72] | +32.29 [0/3] | n/a | +2.52 | +0.00 | 43/1/1 | 0 | 1.85/2.09, 0.24 |
| nom_ff_n40C_3v60 | +44.36 [0/73] | +35.21 [0/72] | +37.55 [0/3] | n/a | +0.52 | +0.00 | 0/1/1 | 0 | 0.57/0.65, 0.07 |
| min_ff_n40C_3v60 | +44.42 [0/73] | +35.26 [0/72] | +37.57 [0/3] | n/a | +0.51 | +0.00 | 0/1/1 | 0 | 0.57/0.64, 0.07 |
| max_ff_n40C_3v60 | +44.29 [0/73] | +35.16 [0/72] | +37.52 [0/3] | n/a | +0.52 | +0.00 | 0/1/1 | 0 | 0.58/0.66, 0.08 |

Setup TNS (ns) per group, worst corner:

- reg2reg: +0.000
- in2reg: +0.000
- reg2out: +0.000
- in2out: +0.000

Critical paths (setup) at the worst corner per group:

- reg2reg: +30.638 ns @ max_ss_125C_3v00: `_308_` → `_284_`
- in2reg: +23.202 ns @ max_ss_125C_3v00: `uio_in[1]` → `_247_`
- reg2out: +32.286 ns @ max_ss_125C_3v00: `_308_` → `uo_out[1]`
