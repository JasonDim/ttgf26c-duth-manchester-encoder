# Focused sign-off checks: Manchester encoder, every byte value in every byte position, exact bit timing,
# IEEE 802.3 polarity (0 = high->low, 1 = low->high), busy/done, back-to-back, reset (RTL + GF180 GL).
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge
async def setup(dut):
    cocotb.start_soon(Clock(dut.clk, 50, unit="ns").start())
    dut.ena.value = 1; dut.ui_in.value = 0; dut.uio_in.value = 0; dut.rst_n.value = 0
    await ClockCycles(dut.clk, 3); dut.rst_n.value = 1; await FallingEdge(dut.clk)
async def load_word(dut, w):
    for k in range(4):
        dut.ui_in.value = (w >> (24 - 8 * k)) & 0xFF; dut.uio_in.value = 1; await FallingEdge(dut.clk)
    dut.uio_in.value = 0
def o(dut): v = int(dut.uo_out.value); return v & 1, (v >> 1) & 1, (v >> 2) & 1
async def send_and_check(dut, w, start_hold=1):
    dut.uio_in.value = 2
    await FallingEdge(dut.clk)
    for i in range(start_hold - 1): await FallingEdge(dut.clk)
    halves = []
    m, busy, done = o(dut); assert busy == 1 and done == 0
    halves.append(m)
    dut.uio_in.value = 0
    for i in range(1, 64):
        await FallingEdge(dut.clk); m, busy, done = o(dut); halves.append(m)
        if i < 63: assert busy == 1 and done == 0, f"busy/done at half {i}"
        else: assert busy == 0 and done == 1, "design: done=1/busy=0 is presented together with the last (64th) half-bit"
    last = m
    exp = []
    for b in range(31, -1, -1):
        bit = (w >> b) & 1; exp += [1 - bit, bit]
    assert halves == exp, f"word {w:#010x}: got {halves} exp {exp}"
    await FallingEdge(dut.clk); m, busy, done = o(dut); assert done == 0 and m == last, "done is a 1-cycle pulse; line holds last level when idle"

@cocotb.test()
async def test_all_bytes_all_positions(dut):
    await setup(dut)
    for b in range(256):
        w = (b << 24) | (((b + 85) & 0xFF) << 16) | (((b + 170) & 0xFF) << 8) | ((255 - b) & 0xFF)
        await load_word(dut, w); await send_and_check(dut, w)

@cocotb.test()
async def test_back_to_back_and_reset(dut):
    await setup(dut)
    for w in (0x00000000, 0xFFFFFFFF, 0xAAAAAAAA, 0x55555555):
        await load_word(dut, w)
        await send_and_check(dut, w)
    # start held high continuously: immediate retransmission of the same word after done
    await load_word(dut, 0x12345678)
    dut.uio_in.value = 2; await FallingEdge(dut.clk)
    for _ in range(63): await FallingEdge(dut.clk)
    m, busy, done = o(dut); assert done == 1
    await FallingEdge(dut.clk); m, busy, done = o(dut); assert busy == 1, "start held -> new transmission"
    # load ignored while busy
    dut.uio_in.value = 3; dut.ui_in.value = 0xEE
    for _ in range(10): await FallingEdge(dut.clk)
    # reset mid-transmission
    dut.rst_n.value = 0; await FallingEdge(dut.clk)
    m, busy, done = o(dut); assert (m, busy, done) == (0, 0, 0), "reset clears outputs"
    dut.rst_n.value = 1; dut.uio_in.value = 0; await FallingEdge(dut.clk)
    await load_word(dut, 0xC0FFEE11); await send_and_check(dut, 0xC0FFEE11)
