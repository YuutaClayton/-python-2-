from abc import ABC, abstractmethod


class ChatMediator(ABC):
    """Інтерфейс посередника для чату."""

    @abstractmethod
    def add_user(self, user):
        """Додати користувача до чату."""
        raise NotImplementedError

    @abstractmethod
    def send_message(self, sender, message):
        """Передати повідомлення від одного користувача іншим."""
        raise NotImplementedError


class ChatRoom(ChatMediator):
    """Конкретний посередник, який керує взаємодією користувачів."""

    def __init__(self, name):
        self.name = name
        self.users = []

    def add_user(self, user):
        self.users.append(user)
        user.chat_room = self
        print(f"{user.name} приєднався до чату '{self.name}'")

    def send_message(self, sender, message):
        print(f"\n{sender.name} пише: {message}")
        for user in self.users:
            if user != sender:
                user.receive(sender.name, message)


class User:
    """Користувач не звертається до інших користувачів напряму."""

    def __init__(self, name):
        self.name = name
        self.chat_room = None

    def send(self, message):
        if self.chat_room is None:
            print(f"{self.name} не підключений до чату.")
            return

        self.chat_room.send_message(self, message)

    def receive(self, sender_name, message):
        print(f"{self.name} отримав повідомлення від {sender_name}: {message}")


def main():
    print("=== Mediator: чат між користувачами ===")

    chat = ChatRoom("Група ООП")

    anna = User("Анна")
    bohdan = User("Богдан")
    olena = User("Олена")

    chat.add_user(anna)
    chat.add_user(bohdan)
    chat.add_user(olena)

    anna.send("Привіт! Хто вже зробив лабораторну?")
    bohdan.send("Я майже закінчив приклад з Mediator.")
    olena.send("Я зараз перевіряю UML-діаграму.")


if __name__ == "__main__":
    main()
