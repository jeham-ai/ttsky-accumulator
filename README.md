# Eight-bit accumulator ASIC

Author: **Jeham**. License: Apache-2.0.

A small synchronous unsigned accumulator prepared for the Tiny Tapeout SKY130 interface. This repository contains only this educational accumulator project and its tests/documentation.

## Interface
- `ui_in[7:0]`: value to add.
- `uo_out[7:0]`: accumulated sum, wrapping modulo 256.
- `uio_in[0]`: accumulation enable.
- `uio_out[1]`: valid; this is the only bidirectional pin configured as an output.
- `clk`: rising-edge clock, target 10 MHz.
- `rst_n`: synchronous active-low reset; hold low across an active clock edge.
- `ena`: harness selection. Accumulation requires both `ena` and `uio_in[0]`. Disabled cycles hold the sum and clear valid. Reset takes priority.

## Verification
`test/test.py` uses an independent Python reference model for 1,007 directed/random cycles: accumulation, overflow, reset priority, holding state, selection gating and pin directions. The same test runs against RTL and the generated SKY130 cell netlist.

Before publication, the local candidate completed LibreLane 3.0.17 hardening with SKY130A, passed 19 applicable official Tiny Tapeout prechecks, and passed both RTL and gate-level functional simulation. Local native simulator/checker versions differed from the hosted workflow. The hosted workflow results and its commit-specific artifacts are the authoritative repository evidence; inspect them before submission.

[Official workflow runs](https://github.com/jeham-ai/ttsky-accumulator/actions)

## Reproduce tests
Install Icarus Verilog and Python 3.11 in an isolated environment, then:
```
pip install -r test/requirements.txt
cd test
make
python -m cocotb_tools.check_results results.xml
```
The official `gds` workflow generates the layout, runs precheck, and runs gate-level tests with the matching PDK models. Its artifacts contain the generated submission files and provenance. The optional FPGA workflow is separate from ASIC verification.

## Manufacturing status
This is a submission candidate for a shared Tiny Tapeout chip, not a separately packaged accumulator IC. No manufacturing submission, reservation or purchase has been made. Passing repository checks does not by itself reserve a shuttle slot or constitute provider acceptance. Revalidate against the selected run's final requirements before any submission. No production scan/fault-coverage claim is made, and gate tests use functional cell models rather than SDF timing simulation.

## Test hardware
Use the development kit compatible with the selected Tiny Tapeout run and its supported control software. Initially reset the design and apply slow clocked test vectors, comparing results with the reference model. See [project documentation](docs/info.md) and [test-board plan](docs/test-board.md).

## Upstream attribution
Based on the [official SKY130 Verilog template](https://github.com/TinyTapeout/ttsky-verilog-template), snapshot 9b7c4c5441c83268b3e53596b471a4e92a3e2ab5. Upstream template license and notices are retained. Accumulator RTL, wrapper, tests and project documentation were prepared for Jeham.
