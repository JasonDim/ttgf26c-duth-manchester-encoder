# Verification: manchester-encoder

- upstream commit: `bad3fb597db463cb82dfaa26cea4971507b4b5f2`
- migration commit: `fba822feec2710a50b3d449b43806e282a54569b` (branch ttgf26c-migration)
- flow: LibreLane 3.0.14, PDK gf180mcuD 54435919abffb937387ec956209f9cf5fd2dfbee (harden/GL), precheck PDK e8daeda7, tt-support-tools 53ac72e
- RTL changes vs upstream: none (byte-identical)

| Step | Result |
|---|---|
| Harden (synth→PnR→signoff, GDS/LEF) | PASS |
| RTL cocotb | PASS — RESULT: PASS  testcases=1 failures=0  (/foss/designs/DUTh_TT |
| Gate-level cocotb (GF180 cells) | PASS — RESULT: PASS  testcases=1 failures=0  (/foss/designs/DUTh_TT |
| Standalone SV testbenches | PASS — 1 pass / 0 fail |
| Official precheck | PASS — PRECHECK exit=0 testcases=13 failures=0  (/foss/designs/DUTh_TTGF26c_students/builds/manchester-encoder/final/precheck/precheck/reports/results.md) |
| Docs check | PASS |

## Physical / timing

| Metric | Value |
|---|---|
| stdcell_count (excl. fill/tap/endcap via synth) | 739 |
| synth_cell_count | 739 |
| stdcell_area_um2 | 13900 |
| die_bbox | 0.0 0.0 346.64 160.72 |
| utilization_stdcell | 0.267478 |
| setup_ws_worst_ns | 23.201595967847496 |
| setup_tns_worst_ns | 0 |
| hold_ws_worst_ns | 0.5137787563037077 |
| hold_tns_worst_ns | 0 |
| setup_vio_count | 0 |
| hold_vio_count | 0 |
| setup_r2r_ws_worst_ns | 35.058708 |
| max_slew_vio | 43 |
| max_cap_vio | 1 |
| max_fanout_vio | 1 |
| route_drc_errors | 0 |
| route_wirelength_um | 10518 |
| magic_drc_errors | 0 |
| klayout_drc_errors | n/a |
| lvs_errors | 0 |
| lvs_unmatched | 0 |
| antenna_violating_nets | 0 |
| antenna_violating_pins | 0 |
| illegal_overlaps | 0 |
| xor_diff | n/a |
| lint_errors | 0 |
| lint_warnings | 1 |
| inferred_latches | 0 |
| power_total_W | 0.0019608796574175358 |
| setup_ws[max_ff_n40C_3v60] | 35.157904249700714 |
| hold_ws[max_ff_n40C_3v60] | 0.5184556264383634 |
| setup_ws[max_ss_125C_3v00] | 23.201595967847496 |
| hold_ws[max_ss_125C_3v00] | 2.521493751831174 |
| setup_ws[max_tt_025C_3v30] | 31.60363438178728 |
| hold_ws[max_tt_025C_3v30] | 1.1119808721890123 |
| setup_ws[min_ff_n40C_3v60] | 35.2556998019029 |
| hold_ws[min_ff_n40C_3v60] | 0.5137787563037077 |
| setup_ws[min_ss_125C_3v00] | 23.511119050439543 |
| hold_ws[min_ss_125C_3v00] | 2.459376327757386 |
| setup_ws[min_tt_025C_3v30] | 31.76707342648919 |
| hold_ws[min_tt_025C_3v30] | 1.0909167211693669 |
| setup_ws[nom_ff_n40C_3v60] | 35.2114329882131 |
| hold_ws[nom_ff_n40C_3v60] | 0.5158947304261846 |
| setup_ws[nom_ss_125C_3v00] | 23.371486740772575 |
| hold_ws[nom_ss_125C_3v00] | 2.4874574215580227 |
| setup_ws[nom_tt_025C_3v30] | 31.692992238763683 |
| hold_ws[nom_tt_025C_3v30] | 1.1055378037056802 |

Artifacts: `/foss/designs/DUTh_TTGF26c_students/builds/manchester-encoder/final/harden/tt_submission/`
    019bfa829fa4524dcbedab727c32549ab5079f02d3940d32cbadc1e6521d2ef9  tt_um_manchester_encoder.gds
    0d3901356e3a6fd1a4c488b7c4e578b5af3175124530d30a0ea0e37c23724822  tt_um_manchester_encoder.lef
    19b02a51124ff8f48b0c7ef5d28179c150fda3769f168aaf92609c9aa22821fa  tt_um_manchester_encoder.v

## Timing classification

| Item | Result |
|---|---|
| Official TT flow acceptance (setup gate = TT corners, hold = all) | PASS |
| Typical-corner (TT) setup closure @ 20.000 MHz | PASS (WNS +31.60 ns) |
| All-corner setup closure (TT/SS/FF x nom/min/max) | PASS (worst +23.20 ns) |
| All-corner hold closure | PASS (worst +0.51 ns) |
| Estimated max frequency at TT / at all corners (from WNS) | 54.4 MHz / 37.3 MHz |
| Electrical DRV warnings (max slew / cap / fanout) | 43 / 1 / 1 |

| Corner | Setup WS (ns) | Hold WS (ns) |
|---|---|---|
| max_ff_n40C_3v60 | +35.16 | +0.52 |
| max_ss_125C_3v00 | +23.20 | +2.52 |
| max_tt_025C_3v30 | +31.60 | +1.11 |
| min_ff_n40C_3v60 | +35.26 | +0.51 |
| min_ss_125C_3v00 | +23.51 | +2.46 |
| min_tt_025C_3v30 | +31.77 | +1.09 |
| nom_ff_n40C_3v60 | +35.21 | +0.52 |
| nom_ss_125C_3v00 | +23.37 | +2.49 |
| nom_tt_025C_3v30 | +31.69 | +1.11 |
