class EmailSender:
    def send(self, message: str):
        print(f"Gửi Email: {message}")
class OrderService:
    def __init__(self):
        self.sender = EmailSender()

    def complete_order(self, order_id: str):
        print(f"Hoàn tất đơn hàng {order_id}")
        self.sender.send(f"Đơn hàng {order_id} đã được xác nhận!")


from abc import ABC, abstractmethod

class NotificationSender(ABC):
    @abstractmethod
    def send(self, message: str):
        pass

class EmailSender(NotificationSender):
    def send(self, message: str):
        print(f"Gửi Email: {message}")

class SMSSender(NotificationSender):
    def send(self, message: str):
        print(f"Gửi SMS: {message}")

class OrderService:
    def __init__(self, notifier: NotificationSender):
        self.notifier = notifier

    def complete_order(self, order_id: str):
        print(f"Hoàn tất đơn hàng {order_id}")
        self.notifier.send(f"Đơn hàng {order_id} đã được xác nhận!")

email_service = OrderService(EmailSender())
email_service.complete_order("DH001")

sms_service = OrderService(SMSSender())
sms_service.complete_order("DH002")

