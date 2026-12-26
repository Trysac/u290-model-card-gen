"""`python -m` must run the command line, not only the installed script."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "model_card_gen", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )


def test_module_run_succeeds(tmp_path: Path) -> None:
    (tmp_path / "card.json").write_text(
        '{"name": "m", "license": "mit", "tags": ["t"], "model_details": "d", "intended_use": "u", "factors": "f", "metrics": {"accuracy": {"all": 0.9}}, "evaluation_data": "e", "training_data": "t", "ethical_considerations": "c", "caveats": "c"}',
        encoding="utf-8",
    )
    result = _run(tmp_path, *["card.json", "--out", "CARD.md"])
    assert result.returncode == 0, result.stderr
    assert (tmp_path / "CARD.md").read_text(encoding="utf-8")


def test_module_run_reports_errors(tmp_path: Path) -> None:
    result = _run(tmp_path, *["missing.json", "--check"])
    assert result.returncode == 2
    assert "cannot read" in result.stderr
