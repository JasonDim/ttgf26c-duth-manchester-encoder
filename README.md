![](../../workflows/gds/badge.svg) ![](../../workflows/docs/badge.svg) ![](../../workflows/test/badge.svg)

# Manchester Encoder

aplication of a manchester encoder on a physical form (chip) using IEEE standard

- **Contributors:** Konstantinos Ntaoutis, Efraimidis Vassileios, Ioannis Natsis (original repository: [@kn-aebigcompany](https://github.com/kn-aebigcompany))
- **Top module:** `tt_um_manchester_encoder`
- **Technology:** GF180MCU (`gf180mcuD`)
- **Shuttle:** Tiny Tapeout TTGF26c
- **Tiles:** 1x1
- **Clock:** 20 MHz
- **Documentation:** [docs/info.md](docs/info.md)
- **3D viewer:** https://jasondim.github.io/ttgf26c-duth-manchester-encoder/
- **GF180 verification:** [verification/](verification/README.md)
- **Original repository:** [kn-aebigcompany/manchester-encoder](https://github.com/kn-aebigcompany/manchester-encoder)

---

This project's goal is to make a physical chip that encodes data using the IEEE 802.3 standard of the Manchester encoder.

The info is transmitted into the chip 1 byte per cycle, and the output begins transmission after 4 cycles. Furthermore, the output is produced in binary form, where 1 bit at a time comes out per cycle. This chip runs at 20 MHz.
