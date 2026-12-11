# Test-board plan

Use the selected shuttle's compatible development kit, containing its shared chip and supported host/controller interface. The accumulator needs no custom external analog circuitry or custom PCB for its first demonstration.

Required items:
- One allocated digital tile on the chosen SKY130 run.
- One matching Tiny Tapeout development kit.
- One suitable USB data cable and an existing computer.
- Optional multimeter and logic analyzer for troubleshooting; connect only within the board's documented electrical limits.

Do not connect bare ESP32 GPIO to an unverified chip pinout. Confirm voltage, connector, board revision and host API from the selected kit documentation. No raw-chip package pin assignment is defined by this macro project.

Bring-up:
1. Follow the kit's power and project-selection instructions.
2. Apply reset across a rising clock edge.
3. Enable and clock data 250, then 10: expect sums 250, then 4, with valid high.
4. Disable and clock another value: expect sum 4 and valid low.
5. Reset with enable high: expect zero and valid low.
6. Replay directed/random vectors with the same arithmetic reference used in simulation.
7. Increase clock speed only within the characterized host and IO timing limits.

The development kit, package and final cost must be confirmed for the actual run. This repository does not order hardware or submit a chip for manufacture.
