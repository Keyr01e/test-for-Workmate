from app.reporting.registry import register_report
from app.reporting.reports.performance import PerformanceReport

register_report("performance", lambda: PerformanceReport())
