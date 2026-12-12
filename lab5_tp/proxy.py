import time
from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Tuple


class ReportRepository(ABC):
    @abstractmethod
    def read(self, report_id: str) -> Dict[str, Any]:
        pass

    @abstractmethod
    def save(self, report_id: str, report: Dict[str, Any]) -> None:
        pass


class ReportStore(ReportRepository):
    def __init__(self, initial_reports: Optional[Dict[str, Dict[str, Any]]] = None) -> None:
        self.reads = 0
        self._reports: Dict[str, Dict[str, Any]] = {
            k: dict(v) for k, v in (initial_reports or {}).items()
        }

    def read(self, report_id: str) -> Dict[str, Any]:
        self.reads += 1
        if report_id not in self._reports:
            raise KeyError(f'Отчёт {report_id} не найден')
        return dict(self._reports[report_id])

    def save(self, report_id: str, report: Dict[str, Any]) -> None:
        self._reports[report_id] = dict(report)


class CachedReportStore(ReportRepository):
    def __init__(self, source: ReportRepository, ttl: float = 60.0) -> None:
        self.source = source
        self.ttl = ttl
        self._cache: Dict[str, Tuple[float, Dict[str, Any]]] = {}

    def read(self, report_id: str) -> Dict[str, Any]:
        now = time.monotonic()
        if report_id in self._cache:
            cached_at, report = self._cache[report_id]
            if now - cached_at < self.ttl:
                return dict(report)

        report = self.source.read(report_id)
        if self.ttl > 0:
            self._cache[report_id] = (now, dict(report))
        return report

    def save(self, report_id: str, report: Dict[str, Any]) -> None:
        self.source.save(report_id, report)
        self._cache.pop(report_id, None)

    def invalidate(self, report_id: Optional[str] = None) -> None:
        if report_id is None:
            self._cache.clear()
        else:
            self._cache.pop(report_id, None)


class ProtectedReportStore(ReportRepository):
    def __init__(self, source: ReportRepository, role: str) -> None:
        self.source = source
        self.role = role

    def read(self, report_id: str) -> Dict[str, Any]:
        if self.role not in ('teacher', 'admin'):
            raise PermissionError(f'Роль "{self.role}" не может читать отчёты')
        return self.source.read(report_id)

    def save(self, report_id: str, report: Dict[str, Any]) -> None:
        if self.role != 'admin':
            raise PermissionError(f'Роль "{self.role}" не может сохранять отчёты')
        self.source.save(report_id, report)
