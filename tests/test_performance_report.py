from app.reporting.reports.performance import PerformanceReport


def test_avg():
    rows = [
        {"position": "Dev", "performance": "4.0"},
        {"position": "Dev", "performance": "6.0"},
    ]
    result = PerformanceReport().generate(rows)
    assert result == [("Dev", 5.0)]
