<!---

## How it works

This project implements a 32-bit IEEE 802.3 Manchester encoder (`tt_um_manchester_encoder`).

- **Data loading:** A 32-bit word is loaded into an internal shift buffer one byte at a time via `ui_in[7:0]` (MSB byte first) by asserting `load` (`uio_in[0] = 1`) while `busy` is low.
- **Encoding:** Asserting `start` (`uio_in[1] = 1`) latches the 32-bit word and begins serial transmission over 64 clock cycles (2 half-bits per data bit) on `manchester_out` (`uo_out[0]`), following IEEE 802.3 convention (`1` → low-to-high, `0` → high-to-low).
- **Status signals:** `busy` (`uo_out[1]`) stays high throughout transmission and `done` (`uo_out[2]`) pulses high for one cycle on the final half-bit.

## How to test

1. Apply active-low reset (`rst_n = 0`) for a few clock cycles, then release (`rst_n = 1`).
2. Load 4 bytes (MSB first) on `ui_in[7:0]` with `uio_in[0] = 1` (`load`) for 4 clock cycles, then set `uio_in[0] = 0`.
3. Pulse `uio_in[1] = 1` (`start`) for 1 clock cycle.
4. Observe the 64-cycle Manchester-encoded bitstream on `uo_out[0]`, `busy` on `uo_out[1]`, and the completion pulse `done` on `uo_out[2]`.

