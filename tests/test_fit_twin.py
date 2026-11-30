import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_fit_recovers_the_synthetic_run(tmp_path):
    out = tmp_path / "fit.json"
    subprocess.run([sys.executable, str(ROOT / "tools/fit_twin.py"), str(ROOT / "data/example_x8-120_synthetic.csv"),
                    "--motor", "X8-120", "--json", str(out)], check=True, capture_output=True)
    import json
    d = json.loads(out.read_text())
    assert abs(d["envelope"]["peak_Nm"] - 120) < 6
    assert abs(d["envelope"]["no_load_rpm"] - 158) < 8
    assert abs(d["friction"]["coulomb_Nm"] - 0.45) < 0.05
    assert 6 <= d["step"]["delay_ms"] <= 12
