import csv
from typing import List, Dict, Iterable


def read_rows_from_files(file_paths: Iterable[str]) -> List[Dict[str, str]]:
    rows = []
    for path in file_paths:
        with open(path, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cleaned = {k.strip(): (v.strip() if v else "") for k, v in row.items()}
                rows.append(cleaned)
    return rows
