![](../../workflows/gds/badge.svg) ![](../../workflows/docs/badge.svg) ![](../../workflows/test/badge.svg)

# IEEE 802.3 Manchester Encoder (Tiny Tapeout)

> ## Original student project: GF180MCU adaptation
> This project was originally designed and developed by **Konstantinos Ntaoutis, Efraimidis Vassileios, Ioannis Natsis** as part of the Integrated Circuit Design
> course at Democritus University of Thrace, Greece.
>
> The original design and intellectual contributions belong to the credited student authors.
>
> This repository contains the GF180MCU / TTGF26c adaptation, physical implementation and verification of their
> original design, coordinated by Iason Dimopoulos at the DUTh-FET Lab.
>
> The original student RTL has been preserved without functional modifications.
>
> **Original repository: [kn-aebigcompany/manchester-encoder](https://github.com/kn-aebigcompany/manchester-encoder)** (the students' original academic work). This repository is a
> maintained GF180 adaptation, not a replacement for it. See [AUTHORS.md](AUTHORS.md) for full attribution.
>
> GF180 operating frequency: **20 MHz** (1x1 tile) · Verification summary: [verification/](verification/README.md)


This project's goal is to make a physical chip that encodes data using the IEEE 802.3 standard of the Manchester encoder.

The info is transmitted into the chip 1 byte per cycle, and the output begins transmission after 4 cycles. Furthermore, the output is produced in binary form, where 1 bit at a time comes out per cycle. This chip runs at 20 MHz.
