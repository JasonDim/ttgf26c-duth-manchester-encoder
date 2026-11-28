import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, RisingEdge, FallingEdge

async def run_word_test(dut, word):
    dut._log.info(f"Testing 32-bit word: 0x{word:08X}")

    # 1. Φόρτωση 4 bytes (MSB byte πρώτα) με load = uio_in[0]
    for shift in (24, 16, 8, 0):
        dut.ui_in.value = (word >> shift) & 0xFF
        dut.uio_in.value = 0x01  # load=1, start=0
        await RisingEdge(dut.clk)
        await FallingEdge(dut.clk)

    dut.uio_in.value = 0x00  # load=0

    # 2. Εκκίνηση κωδικοποίησης με start = uio_in[1]
    dut.uio_in.value = 0x02  # load=0, start=1
    await RisingEdge(dut.clk)
    await FallingEdge(dut.clk)
    dut.uio_in.value = 0x00  # start=0

    # 3. Έλεγχος και των 64 half-bits (IEEE 802.3: 1 -> 0,1 | 0 -> 1,0)
    for half_idx in range(64):
        if half_idx > 0:
            await RisingEdge(dut.clk)
            await FallingEdge(dut.clk)

        bit_idx = 31 - (half_idx // 2)
        current_bit = (word >> bit_idx) & 1
        half_phase = half_idx & 1
        expected_manch = (~(current_bit ^ half_phase)) & 1

        uo = int(dut.uo_out.value)
        manch = uo & 1
        busy = (uo >> 1) & 1
        done = (uo >> 2) & 1

        assert manch == expected_manch, (
            f"Mismatch at half_idx={half_idx} (bit {bit_idx}={current_bit}): "
            f"expected {expected_manch}, got {manch}"
        )

        if half_idx < 63:
            assert busy == 1 and done == 0, (
                f"Expected busy=1, done=0 at half_idx={half_idx}, got busy={busy}, done={done}"
            )
        else:
            assert busy == 0 and done == 1, (
                f"Expected busy=0, done=1 at half_idx=63, got busy={busy}, done={done}"
            )

    # 4. Επιβεβαίωση ότι το done επιστρέφει στο 0 στον επόμενο κύκλο
    await RisingEdge(dut.clk)
    await FallingEdge(dut.clk)
    uo = int(dut.uo_out.value)
    assert ((uo >> 1) & 1) == 0 and ((uo >> 2) & 1) == 0, "Expected idle (busy=0, done=0)"

@cocotb.test()
async def test_manchester_encoder(dut):
    clock = Clock(dut.clk, 20, unit="ns")
    cocotb.start_soon(clock.start())

    # Reset
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1
    await FallingEdge(dut.clk)

    await run_word_test(dut, 0xA55A0FF0)
    await run_word_test(dut, 0x00FF55AA)
