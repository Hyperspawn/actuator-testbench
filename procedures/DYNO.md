# A dyno for Dropbear's motors (plan)

To measure the torque-speed envelope and heat, each motor drives against a second motor through a torque sensor.

- **Load motor:** an X10-200 (170 N·m peak) can load every v2 motor; run it in torque mode as the brake.
- **Torque sensor:** inline rotary or reaction type, 200 N·m range (the X10-200's 170 N·m peak with margin), 1 kHz
  or faster.
- **Frame:** 2020 / 4040 extrusion with two aluminium motor plates on the motors' own bolt circles (the mount rings from
  dropbear_printables `v2/` work for low-torque runs; aluminium for the envelope runs), and jaw couplings each side of
  the sensor.
- **Power and logging:** the 48 V bus with its e-stop (dropbear_electronics), both motors on one CAN bus, log at 500 Hz:
  speed, torque (sensor and current × Kt), current, winding temperature.
- **Runs:** TWIN.md. Start at 25 % of peak and build up; never run past the datasheet's stall table times.

Status: not built.
