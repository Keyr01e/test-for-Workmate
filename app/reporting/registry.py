from typing import Callable, Dict

ReportFactory = Callable[[], object]

_registry: Dict[str, ReportFactory] = {}


def register_report(name: str, factory: ReportFactory) -> None:
    _registry[name] = factory


def get_report(name: str):
    if name not in _registry:
        raise KeyError(f"Unknown report: {name!r}")
    return _registry[name]()
