# Authors and attribution

## Original student designers and authors
**Manchester Encoder** (`tt_um_manchester_encoder`) was originally designed and developed by students of the
Integrated Circuit Design course at the Democritus University of Thrace (DUTh), Greece:

- Konstantinos Ntaoutis
- Efraimidis Vassileios
- Ioannis Natsis

Source of the names: info.yaml lists: "Konstantinos_Ntaoutis|Efraimidis_Vassileios|Ioannis_Natsis" (underscores shown as spaces; name order as written).

GitHub accounts of the original authors (taken from the original repository and its commit history):
- [@kn-aebigcompany](https://github.com/kn-aebigcompany): repository owner and author of all original commits

## Original repository
- Original repository: **[kn-aebigcompany/manchester-encoder](https://github.com/kn-aebigcompany/manchester-encoder)** (owner: [@kn-aebigcompany](https://github.com/kn-aebigcompany))
- Original commit that this adaptation is based on: `bad3fb597db463cb82dfaa26cea4971507b4b5f2`
- Original contribution: 32-bit Manchester (IEEE 802.3) encoder with byte loading, start/busy/done handshake; SystemVerilog RTL, cocotb and standalone SystemVerilog testbenches.

The original design, RTL, testbenches, documentation and all intellectual contributions belong to the credited student
authors. The complete original Git history, with the students' genuine commit authorship, is preserved in this repository.
The original repository was created from the Tiny Tapeout template; template commits by its authors (Tiny Tapeout)
are part of the preserved history where present.

## GF180MCU / TTGF26c adaptation
- GF180MCU (`gf180mcuD`) technology migration for the Tiny Tapeout TTGF26c shuttle, physical implementation (LibreLane),
  timing closure and verification: **Iason Dimopoulos**, DUTh-FET Lab, Democritus University of Thrace (DUTh).
- The student RTL was preserved without functional modifications (byte-identical to the original commit).
- Final operating frequency: **20 MHz**; one 1x1 GF180 tile. Local sign-off status: **GO**.

## Institutional context
DUTh-FET Lab, Democritus University of Thrace (DUTh), Greece: Integrated Circuit Design course,
IEEE-sponsored open-silicon educational fabrication programme (Tiny Tapeout TTGF26c).

## Licence and modifications
The original project is licensed under the Apache License 2.0 (see `LICENSE`, unchanged). All original copyright and
licence notices are preserved. In accordance with Apache-2.0 section 4(b), the following files were modified (or added)
by Iason Dimopoulos for the GF180MCU/TTGF26c adaptation (commit `fba822f`; see the Git history for details):

- `.github/workflows/docs.yaml`
- `.github/workflows/fpga.yaml`
- `.github/workflows/gds.yaml`
- `info.yaml`
- `src/config.json`
- `test/Makefile`
- `AUTHORS.md`, the attribution section of `README.md`, `verification/` (publication documentation)
