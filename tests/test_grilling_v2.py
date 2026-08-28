import subprocess
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_validate_grilling_v2_passes():
    script = REPO_ROOT / "skills" / "pipeline" / "scripts" / "validate_grilling_v2.py"
    result = subprocess.run(
        ["python3", str(script)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    assert result.returncode == 0, result.stdout
    assert "OK: grilling v2 validation passed" in result.stdout
