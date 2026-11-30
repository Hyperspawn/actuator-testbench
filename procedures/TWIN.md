# Measuring a motor for the motor twin

The simulator's motor model (dropbear-wbc `robots/hw_motor_specs.py`) is built from datasheets. These runs replace each
datasheet number with a measured one. Log each run as the CSV `tools/fit_twin.py` reads (columns in its docstring).

| Parameter in the twin | Run | Phase tag |
|---|---|---|
| peak torque, torque-speed line, no-load speed | load the output with the dyno (DYNO.md) at a series of speeds; command full torque at each | `envelope` |
| Coulomb and viscous friction | unloaded, constant-speed sweeps both ways, 5 to 60 rpm; torque from current × Kt | `friction` |
| command delay | a step in the speed command, sampled at 500 Hz or faster | `step` |
| rotor inertia (reflected) | a torque step on the free output; inertia = torque / angular acceleration | (by hand) |
| heat | hold rated torque at stall and log temperature; compare with the datasheet's stall table | (by hand) |

```bash
python tools/fit_twin.py my_run.csv --motor X8-120 --json x8-120_serial123.json
```

`data/example_x8-120_synthetic.csv` is **synthetic** (generated from the datasheet model with noise) so the fitter can
be tested before the bench exists. It is not a measurement.
