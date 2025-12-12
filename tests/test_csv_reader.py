from app.reporting.csv_reader import read_rows_from_files
from pathlib import Path


def test_read_rows(tmp_path):
    p = tmp_path / "x.csv"
    p.write_text("name,position,performance\nA,Dev,4.5\nB,QA,3.0")

    rows = read_rows_from_files([str(p)])

    assert len(rows) == 2
    assert rows[0]["position"] == "Dev"
