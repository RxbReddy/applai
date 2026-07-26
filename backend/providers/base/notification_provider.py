from abc import ABC, abstractmethod


class AbstractNotificationProvider(ABC):
    """Abstract interface for notifications (Email, Slack, Discord, In-App)"""

    @abstractmethod
    async def send_notification(self, recipient: str, subject: str, body: str) -> bool:
        """Sends notification to recipient."""
        pass
