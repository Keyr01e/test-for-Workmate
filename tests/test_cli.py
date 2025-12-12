from app.reporting.cli import run
from pathlib import Path


def test_cli(tmp_path, capsys):
    p = tmp_path / "test.csv"
    p.write_text("name,position,performance\nA,Dev,4.0\nB,Dev,6.0")

    exit_code = run(["--files", str(p), "--report", "performance"])

    assert exit_code == 0

    out = capsys.readouterr().out
    assert "Dev" in out
    assert "5.00" in out
