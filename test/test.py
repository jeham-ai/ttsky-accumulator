# Copyright (c) 2026 Jeham
# SPDX-License-Identifier: Apache-2.0
import random
import cocotb
from cocotb.triggers import Timer

@cocotb.test()
async def accumulator_test(dut):
    rng = random.Random(42)
    ref = 0
    dut.clk.value = 0
    dut.rst_n.value = 0
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    async def cycle(reset, selected, enabled, data):
        nonlocal ref
        dut.clk.value = 0
        dut.rst_n.value = reset
        dut.ena.value = selected
        dut.ui_in.value = data
        dut.uio_in.value = enabled
        await Timer(50, unit="ns")
        dut.clk.value = 1
        if not reset:
            ref = 0
        elif selected and enabled:
            ref = (ref + data) & 255
        await Timer(50, unit="ns")
        assert int(dut.uo_out.value) == ref
        assert int(dut.uio_out.value) == (2 if reset and selected and enabled else 0)
        assert int(dut.uio_oe.value) == 2
    for vector in [(0,1,0,0),(1,1,1,250),(1,1,1,10),(1,1,0,99),(1,0,1,33),(0,1,1,255),(1,1,1,7)]:
        await cycle(*vector)
    for _ in range(1000):
        await cycle(int(rng.randrange(32)!=0),rng.randrange(2),rng.randrange(2),rng.randrange(256))
    dut._log.info("PASS: 1007 cycles, including harness selection gating and output direction")
