# Eight-bit accumulator

ui_in[7:0] supplies unsigned input data. uio_in[0] is the accumulate enable. uo_out[7:0] is the sum modulo 256. uio_out[1] is valid and uio_oe[1] is asserted; all other bidirectional pins remain inputs and unused output values are zero.

The accumulator updates on each rising clock edge when rst_n=1, ena=1 and accumulate enable=1. Otherwise the sum holds and valid clears. Synchronous active-low reset clears sum and valid, including when enable is set. Apply reset across a rising clock edge after selection. Inputs must meet setup/hold timing; use a stable host interface rather than asynchronous switch transitions.

## How to test
Select the project on the program development board. Apply reset. Enable and present 250, then 10 on successive rising edges: expect 250 then 4. Disable: expect 4 and valid low. Reset with enable high: expect 0 and valid low. Begin with a slow host-controlled clock and compare against the independent reference model in test/test.py.

## External hardware
The selected Tiny Tapeout shuttle's compatible development kit and its supported control interface. Voltage, connector and package details must be taken from that specific board documentation. This design needs no analog inputs or custom external components to demonstrate accumulation through the supported GPIO interface.

## Status
Local candidate only. Manufacturing requires the selected shuttle's hardening, precheck, gate-level tests and acceptance. Do not submit the earlier standalone 120x120 um GDS; this candidate must use the template tile and pin placement.
