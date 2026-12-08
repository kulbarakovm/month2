from abc import ABC, abstractmethod
# Абстрация

# Абстрактный класс
class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

# конкретные классы
class TelegramNotification(Notification):
    def test(self):
        pass

# реализация абс.метода
    def send(self, message):
        print(f'Уведомление через TG: {message}')

class EmailNotification(Notification):
    def test(self):
        pass

    def send(self, message):
        print(f'Уведомление через email: {message}')




# noti1 = Notification()
# noti.send('Осторожно')
tg_noti1 = TelegramNotification()
tg_noti1.send('привет')

email_noti1 = EmailNotification()
for nt in (tg_noti1, email_noti1):
    nt.send('пока')




