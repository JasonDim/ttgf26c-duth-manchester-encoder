import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles

@cocotb.test()
async def test_manchester_encoder(dut):
    dut._log.info("Start Manchester Encoder Test")

    clock = Clock(dut.clk, 20, unit="ns")
    cocotb.start_soon(clock.start())

    # Reset
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1

    # Δοκιμή εισόδων
    for data_in in [0, 1, 0, 1, 1, 0]:
        dut.ui_in.value = data_in
        await ClockCycles(dut.clk, 4)
        out_val = dut.uo_out.value
        dut._log.info(f"ui_in={data_in} -> uo_out={out_val}")
        assert out_val.is_resolvable, f"Unresolvable output: {out_val}"
