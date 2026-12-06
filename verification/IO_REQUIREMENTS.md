# External I/O timing requirements: tt_um_manchester_encoder (clock period 50 ns)

Setup req = how long before the capturing rising clk edge (at the tile pin) the input must be stable; hold req = how long after (negative = may change before the edge). Values are worst over 9 corners; also shown for TT.

| Input | Setup req worst (ns) [corner] | Setup req TT (ns) | Hold req worst (ns) | Setup endpoint |
|---|---|---|---|---|
| ena | unconnected / no register path | | | |
| rst_n | 12.68 [max_ss_125C_3v00] | 6.41 | 0.23 | _265_/RN |
| ui_in[0] | 3.29 [min_ss_125C_3v00] | 1.65 | -0.09 | _275_/D |
| ui_in[1] | 3.59 [max_ss_125C_3v00] | 1.81 | -0.17 | _276_/D |
| ui_in[2] | 3.35 [min_ss_125C_3v00] | 1.68 | -0.11 | _277_/D |
| ui_in[3] | 3.40 [nom_ss_125C_3v00] | 1.71 | -0.12 | _278_/D |
| ui_in[4] | 3.30 [min_ss_125C_3v00] | 1.66 | -0.09 | _279_/D |
| ui_in[5] | 3.59 [max_ss_125C_3v00] | 1.80 | -0.17 | _280_/D |
| ui_in[6] | 3.75 [max_ss_125C_3v00] | 1.89 | -0.21 | _281_/D |
| ui_in[7] | 3.29 [min_ss_125C_3v00] | 1.65 | -0.09 | _282_/D |
| uio_in[0] | 16.75 [max_ss_125C_3v00] | 8.38 | -1.40 | _284_/D |
| uio_in[1] | 16.80 [max_ss_125C_3v00] | 8.40 | -0.35 | _247_/D |
| uio_in[2] | unconnected / no register path | | | |
| uio_in[3] | unconnected / no register path | | | |
| uio_in[4] | unconnected / no register path | | | |
| uio_in[5] | unconnected / no register path | | | |
| uio_in[6] | unconnected / no register path | | | |
| uio_in[7] | unconnected / no register path | | | |

| Output | clk→out max (ns, worst corner) | clk→out min (ns, best corner) |
|---|---|---|
| uio_oe[0] | comb./none |  |
| uio_oe[1] | comb./none |  |
| uio_oe[2] | comb./none |  |
| uio_oe[3] | comb./none |  |
| uio_oe[4] | comb./none |  |
| uio_oe[5] | comb./none |  |
| uio_oe[6] | comb./none |  |
| uio_oe[7] | comb./none |  |
| uio_out[0] | comb./none |  |
| uio_out[1] | comb./none |  |
| uio_out[2] | comb./none |  |
| uio_out[3] | comb./none |  |
| uio_out[4] | comb./none |  |
| uio_out[5] | comb./none |  |
| uio_out[6] | comb./none |  |
| uio_out[7] | comb./none |  |
| uo_out[0] | 7.02 | 1.29 |
| uo_out[1] | 7.71 | 1.43 |
| uo_out[2] | 6.62 | 1.22 |
| uo_out[3] | comb./none |  |
| uo_out[4] | comb./none |  |
| uo_out[5] | comb./none |  |
| uo_out[6] | comb./none |  |
| uo_out[7] | comb./none |  |
