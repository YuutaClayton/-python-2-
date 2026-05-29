from abc import ABC, abstractmethod


class Subscriber(ABC):
    """Інтерфейс спостерігача."""

    @abstractmethod
    def update(self, message):
        """Отримати повідомлення від об'єкта, за яким спостерігаємо."""
        raise NotImplementedError


class NewsChannel:
    """Об'єкт, за яким спостерігають підписники."""

    def __init__(self, name):
        self.name = name
        self.subscribers = []

    def subscribe(self, subscriber):
        """Додати нового підписника."""
        self.subscribers.append(subscriber)
        print(f"{subscriber.name} підписався на канал '{self.name}'")

    def unsubscribe(self, subscriber):
        """Видалити підписника зі списку."""
        if subscriber in self.subscribers:
            self.subscribers.remove(subscriber)
            print(f"{subscriber.name} відписався від каналу '{self.name}'")

    def notify(self, message):
        """Надіслати повідомлення всім підписникам."""
        print(f"\nКанал '{self.name}' публікує новину: {message}")
        for subscriber in self.subscribers:
            subscriber.update(message)

    def publish_news(self, message):
        """Опублікувати новину та одразу повідомити підписників."""
        self.notify(message)


class EmailSubscriber(Subscriber):
    """Підписник, який отримує повідомлення електронною поштою."""

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def update(self, message):
        print(f"Email для {self.name} ({self.email}): {message}")


class SmsSubscriber(Subscriber):
    """Підписник, який отримує повідомлення через SMS."""

    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def update(self, message):
        print(f"SMS для {self.name} ({self.phone}): {message}")


def main():
    print("=== Observer: система підписок ===")

    channel = NewsChannel("Python News")

    anna = EmailSubscriber("Анна", "anna@example.com")
    bohdan = SmsSubscriber("Богдан", "+380501112233")
    olena = EmailSubscriber("Олена", "olena@example.com")

    channel.subscribe(anna)
    channel.subscribe(bohdan)
    channel.subscribe(olena)

    channel.publish_news("Вийшла нова версія Python.")

    channel.unsubscribe(bohdan)

    channel.publish_news("Опубліковано новий курс з ООП.")


if __name__ == "__main__":
    main()
