# actuator-testbench

Bench tests for Dropbear's actuators: endurance, load and torque curves.

[Dropbear](https://github.com/Hyperspawn/Dropbear) › [Actuators](https://github.com/Hyperspawn/myactuator-can) › **actuator-testbench**

[![code: PolyForm Noncommercial](https://img.shields.io/badge/code-PolyForm%20Noncommercial%201.0-1f6feb)](LICENSE) [![assets: CC BY-NC-SA 4.0](https://img.shields.io/badge/assets-CC%20BY--NC--SA%204.0-8250df)](LICENSE-ASSETS)

The bench every Dropbear motor goes through before it goes into the robot, and the measurements that turn the
simulator's datasheet motor model into a measured one.

## What's here

| | |
|---|---|
| [procedures/INCOMING.md](procedures/INCOMING.md) | the check sheet for every v2 motor: model, firmware, CAN ID, bolt circle and pins, back-drive, no-load speed, zero |
| [procedures/TWIN.md](procedures/TWIN.md) | the runs that measure what the motor twin needs: torque-speed envelope, friction, command delay, inertia, heat |
| [procedures/CAN_BUS.md](procedures/CAN_BUS.md) | CAN bus health: robit-man's MCP2515 audit, its findings (use a 16 MHz MCP2515 clock at 1 Mbit/s) and the read-only acceptance gate |
| [procedures/DYNO.md](procedures/DYNO.md) | the dyno plan: an X10-200 as the brake through a 200 N·m torque sensor |
| [tools/fit_twin.py](tools/fit_twin.py) | bench CSV → peak torque, torque-speed line, no-load speed, friction, command delay, against the datasheet |

```bash
git clone https://github.com/Hyperspawn/actuator-testbench && cd actuator-testbench
pip install numpy
python tools/fit_twin.py data/example_x8-120_synthetic.csv --motor X8-120
```

## Results so far

- **CAN bus (2026-09-26, both legs, read-only):** the firmware contains the old retry storm, but the 8 MHz MCP2515
  timing is out of spec. The live run did not pass the five-minute gate (procedures/CAN_BUS.md).
- **Motor curves:** none measured yet. `data/example_x8-120_synthetic.csv` is synthetic, generated from the datasheet
  so the fitter can be tested; it is not a measurement.
- **Simulation only:** the arm-load and walking studies that chose the v2 motors are in dropbear-wbc
  `docs/ACTUATORS.md` and [dropbear_actuators](https://github.com/Hyperspawn/dropbear_actuators).

The measured parameters go into dropbear-wbc's motor model and [dropbear_sim2real](https://github.com/Hyperspawn/dropbear_sim2real).

## How it fits

Part of **Actuators** (The motors: drivers, selection, benches). Hub: [myactuator-can](https://github.com/Hyperspawn/myactuator-can). Neighbours: [myactuator-can](https://github.com/Hyperspawn/myactuator-can), [dropbear_actuators](https://github.com/Hyperspawn/dropbear_actuators).
The whole ecosystem: [Dropbear](https://github.com/Hyperspawn/Dropbear) (start there) · docs: [dropbear_docs](https://github.com/Hyperspawn/dropbear_docs).

## Credits

CAN stability audit and acceptance gate: robit-man (Dropbear, Control System/Low Level Control).

## Licence

Code: [PolyForm Noncommercial 1.0.0](LICENSE). Everything else (CAD, models, docs, images, video, data, weights): [CC BY-NC-SA 4.0](LICENSE-ASSETS). Noncommercial use, sharing and remixing are welcome; commercial use needs a license from [Hyperspawn](https://hyperspawn.co) (priyanshu@hyperspawn.co). Files published here before 2026-11-30 keep the MIT licence they were published under (LICENSE-2025). "Dropbear" and "Hyperspawn" are trademarks: see [TRADEMARKS.md](TRADEMARKS.md).
