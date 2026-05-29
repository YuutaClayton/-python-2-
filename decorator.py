from abc import ABC, abstractmethod


class Character(ABC):
    """Спільний інтерфейс для персонажа та його декораторів."""

    @abstractmethod
    def get_description(self):
        """Повернути опис персонажа."""
        raise NotImplementedError

    @abstractmethod
    def get_power(self):
        """Повернути силу персонажа."""
        raise NotImplementedError


class Warrior(Character):
    """Базовий персонаж без додаткового спорядження."""

    def get_description(self):
        return "Воїн"

    def get_power(self):
        return 10


class CharacterDecorator(Character):
    """Базовий декоратор, який зберігає посилання на персонажа."""

    def __init__(self, character):
        self.character = character

    def get_description(self):
        return self.character.get_description()

    def get_power(self):
        return self.character.get_power()


class SwordDecorator(CharacterDecorator):
    """Додає персонажу меч."""

    def get_description(self):
        return self.character.get_description() + " з мечем"

    def get_power(self):
        return self.character.get_power() + 7


class ShieldDecorator(CharacterDecorator):
    """Додає персонажу щит."""

    def get_description(self):
        return self.character.get_description() + " зі щитом"

    def get_power(self):
        return self.character.get_power() + 3


class MagicRingDecorator(CharacterDecorator):
    """Додає персонажу магічний перстень."""

    def get_description(self):
        return self.character.get_description() + " з магічним перснем"

    def get_power(self):
        return self.character.get_power() + 5


def show_character(character):
    print(f"{character.get_description()} | сила: {character.get_power()}")


def main():
    print("=== Decorator: додавання можливостей персонажу ===")

    character = Warrior()
    show_character(character)

    character = SwordDecorator(character)
    show_character(character)

    character = ShieldDecorator(character)
    show_character(character)

    character = MagicRingDecorator(character)
    show_character(character)


if __name__ == "__main__":
    main()
