# Incoming check: every motor before it goes into the robot

One sheet per motor. Record the serial number, and keep the sheet with the motor.

| # | Check | How | Pass |
|---|---|---|---|
| 1 | Model and version | the label: RMD-X8-P20-120-C, RMD-X10-P20-200-C (V4.1), RMD-X6-P20-60-C; CAN (`-C`) version | as ordered |
| 2 | Firmware | read it over CAN (myactuator-can `tools/`); X8 Pro V2 on 2023041301 is reported to buzz and stall-trip in motion mode | recorded; X8 Pro not on 2023041301 |
| 3 | CAN ID | set the ID for its joint (dropbear_electronics, CAN table) and label the motor | answers at its ID only |
| 4 | Bolt circle and pins | lay the printed mount ring (dropbear_printables `v2/`) on the housing face: all bolts start by hand, both locating pins enter | fits without force |
| 5 | Output flange | 12 bolts and the dowels (X8-120: 2, X10-200: 3) on the driven part | fits without force |
| 6 | Back-drive | turn the output by hand with a torque wrench | X6-60 about 1.6 N·m, X8 Pro about 0.6 (datasheet) |
| 7 | No-load speed at 48 V | spin unloaded at full speed | within 10 % of the datasheet (X8-120 158, X10-200 80, X6-60 176 rpm) |
| 8 | Encoder zero | read the multi-turn position at the joint's zero pose | recorded |

The datasheet numbers are in dropbear_actuators `data/datasheets/`.
