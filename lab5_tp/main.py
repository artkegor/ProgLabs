from adapter import ExternalPublisher, LegacyMailer, MailerAdapter, PublisherAdapter, notify
from bridge import BufferOutput, ConsoleOutput, Detailed, FileOutput, MarkdownView, Summary
from proxy import CachedReportStore, ProtectedReportStore, ReportStore


def test_proxy() -> None:
    raw_store = ReportStore({
        'R1': {'title': 'Лабораторные', 'submitted': 18, 'total': 20, 'deadline': '2026-12-20'},
        'R2': {'title': 'Курсовые', 'submitted': 12, 'total': 15},
    })
    cached = CachedReportStore(raw_store, ttl=30)

    first = cached.read('R1')
    second = cached.read('R1')
    assert first == second
    assert raw_store.reads == 1

    first['submitted'] = 999
    assert cached.read('R1')['submitted'] == 18

    cached.save('R1', {'title': 'Лабораторные', 'submitted': 19, 'total': 20})
    updated = cached.read('R1')
    assert updated['submitted'] == 19
    assert raw_store.reads == 2

    student_view = ProtectedReportStore(cached, role='student')
    denied = False
    try:
        student_view.read('R1')
    except PermissionError:
        denied = True
    assert denied

    teacher_view = ProtectedReportStore(cached, role='teacher')
    assert teacher_view.read('R1')['submitted'] == 19
    assert raw_store.reads == 2


def test_adapter() -> None:
    sdk = ExternalPublisher()
    mailer = LegacyMailer()

    senders = [
        PublisherAdapter(sdk),
        MailerAdapter(mailer, recipient='dekanat@university.ru'),
    ]

    for sender in senders:
        notify(sender, 'Отчёт R1 готов')

    assert sdk.payloads == [{'message': 'Отчёт R1 готов', 'source': 'reports-service'}]
    assert mailer.sent == [('dekanat@university.ru', 'Уведомление по отчётам', 'Отчёт R1 готов')]


def test_bridge() -> None:
    report = {'title': 'Лабораторные', 'submitted': 18, 'total': 20, 'deadline': '2026-12-20'}
    buf = BufferOutput()
    console = ConsoleOutput()

    for view_cls in (Summary, Detailed, MarkdownView):
        view_cls(buf).show(report)
        view_cls(console).show(report)

    assert len(buf.messages) == 3
    assert buf.messages[0] == 'Лабораторные: 18 работ'


def run_pipeline_example(out_file: str = 'report_out.txt') -> None:
    store = CachedReportStore(ReportStore({
        'LAB5': {'title': 'Структурные паттерны', 'submitted': 24, 'total': 25},
    }))
    sdk = ExternalPublisher()
    notifier = PublisherAdapter(sdk)

    report = store.read('LAB5')
    Summary(FileOutput(out_file)).show(report)
    notify(notifier, f'Выгружен отчёт: {report["title"]}')

    assert len(sdk.payloads) == 1


if __name__ == '__main__':
    test_proxy()
    test_adapter()
    test_bridge()
    run_pipeline_example()
    print('Все проверки прошли.')
