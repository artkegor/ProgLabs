from abc import ABC, abstractmethod
from typing import Any, Dict, List


class Output(ABC):
    @abstractmethod
    def write(self, text: str) -> None:
        pass


class ConsoleOutput(Output):
    def write(self, text: str) -> None:
        print(text)


class BufferOutput(Output):
    def __init__(self) -> None:
        self.messages: List[str] = []

    def write(self, text: str) -> None:
        self.messages.append(text)


class FileOutput(Output):
    def __init__(self, path: str) -> None:
        self.path = path

    def write(self, text: str) -> None:
        with open(self.path, 'a', encoding='utf-8') as f:
            f.write(text + '\n')


class ReportView(ABC):
    def __init__(self, output: Output) -> None:
        self.output = output

    def show(self, report: Dict[str, Any]) -> None:
        text = self.format(report)
        self.output.write(text)

    @abstractmethod
    def format(self, report: Dict[str, Any]) -> str:
        pass


class Summary(ReportView):
    def format(self, report: Dict[str, Any]) -> str:
        return f'{report["title"]}: {report["submitted"]} работ'


class Detailed(ReportView):
    def format(self, report: Dict[str, Any]) -> str:
        heading = f'Отчёт "{report["title"]}".'
        total = report.get('total', report['submitted'])
        return f'{heading} Сдано работ: {report["submitted"]} из {total}.'


class MarkdownView(ReportView):
    def format(self, report: Dict[str, Any]) -> str:
        lines = [
            f'### {report["title"]}',
            f'- Сдано: {report["submitted"]}',
        ]
        if 'deadline' in report:
            lines.append(f'- Дедлайн: {report["deadline"]}')
        return '\n'.join(lines)
