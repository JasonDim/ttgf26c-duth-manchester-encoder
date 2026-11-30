![](../../workflows/gds/badge.svg) ![](../../workflows/docs/badge.svg) ![](../../workflows/test/badge.svg)

# IEEE 802.3 Manchester Encoder (Tiny Tapeout)

This project's goal is to make a physical chip that encodes data using the IEEE 802.3 standard of the Manchester encoder.

The info is transmitted into the chip 1 byte per cycle, and the output begins transmission after 4 cycles. Furthermore, the output is produced in binary form, where 1 bit at a time comes out per cycle. This chip runs at 20 MHz.
