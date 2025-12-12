import argparse
from typing import Sequence

from app.reporting.csv_reader import read_rows_from_files
from app.reporting.registry import get_report

import app.reporting.reports


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate CSV reports")
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True)
    return parser


def format_table(data):
    rows = [(pos, f"{avg:.2f}") for pos, avg in data]

    col1 = max(len("position"), max(len(r[0]) for r in rows))
    col2 = max(len("performance"), max(len(r[1]) for r in rows))

    header = f"position{' ' * (col1 - len('position'))}  performance"
    underline = f"-- {'-' * col1}  {'-' * col2}"

    lines = []
    for i, (pos, avg) in enumerate(rows, start=1):
        lines.append(f"{i}  {pos:<{col1}}  {avg:>{col2}}")

    return "\n".join([header, underline, *lines])


def run(argv: Sequence[str]) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    rows = read_rows_from_files(args.files)

    try:
        report = get_report(args.report)
    except KeyError as e:
        print(f"Error: {e}")
        return 2

    table = format_table(report.generate(rows))
    print(table)
    return 0


def main():
    import sys
    raise SystemExit(run(sys.argv[1:]))
