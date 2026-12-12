from abc import ABC, abstractmethod
from typing import Any, Dict, List, Tuple


class NotificationSender(ABC):
    @abstractmethod
    def send(self, text: str) -> None:
        pass


class ExternalPublisher:
    def __init__(self) -> None:
        self.payloads: List[Dict[str, Any]] = []

    def publish(self, body: Dict[str, Any]) -> None:
        self.payloads.append(body)


class LegacyMailer:
    def __init__(self) -> None:
        self.sent: List[Tuple[str, str, str]] = []

    def send_mail(self, recipient: str, subject: str, content: str) -> None:
        self.sent.append((recipient, subject, content))


class PublisherAdapter(NotificationSender):
    def __init__(self, sdk: ExternalPublisher, source: str = 'reports-service') -> None:
        self.sdk = sdk
        self.source = source

    def send(self, text: str) -> None:
        self.sdk.publish({'message': text, 'source': self.source})


class MailerAdapter(NotificationSender):
    def __init__(
        self,
        mailer: LegacyMailer,
        recipient: str,
        subject: str = 'Уведомление по отчётам',
    ) -> None:
        self.mailer = mailer
        self.recipient = recipient
        self.subject = subject

    def send(self, text: str) -> None:
        self.mailer.send_mail(self.recipient, self.subject, text)


def notify(sender: NotificationSender, text: str) -> None:
    sender.send(text)
