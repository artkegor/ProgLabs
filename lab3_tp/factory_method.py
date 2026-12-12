from abc import ABC, abstractmethod


class Exporter(ABC):
    @abstractmethod
    def export(self, data: str) -> None:
        pass


class PdfExporter(Exporter):
    def export(self, data: str) -> None:
        print(f'Экспорт в PDF: {data}')


class CsvExporter(Exporter):
    def export(self, data: str) -> None:
        print(f'Экспорт в CSV: {data}')


class ReportService(ABC):
    @abstractmethod
    def create_exporter(self) -> Exporter:
        pass

    def save_report(self, data: str) -> None:
        exporter = self.create_exporter()
        exporter.export(data)


class PdfReportService(ReportService):
    def create_exporter(self) -> Exporter:
        return PdfExporter()


class CsvReportService(ReportService):
    def create_exporter(self) -> Exporter:
        return CsvExporter()
