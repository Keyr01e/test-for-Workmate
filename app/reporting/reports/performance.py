from typing import Iterable, Dict, List, Tuple
from collections import defaultdict


class PerformanceReport:

    def _parse(self, val: str) -> float:
        try:
            return float(val)
        except Exception:
            return 0.0

    def generate(self, rows: Iterable[Dict[str, str]]) -> List[Tuple[str, float]]:
        sums = defaultdict(float)
        counts = defaultdict(int)

        for row in rows:
            pos = row.get("position", "").strip()
            if not pos:
                continue
            perf = self._parse(row.get("performance", ""))
            sums[pos] += perf
            counts[pos] += 1

        result = [(pos, sums[pos] / counts[pos]) for pos in sums]
        result.sort(key=lambda x: (-x[1], x[0]))

        return result
