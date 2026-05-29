from abc import ABC, abstractmethod


class SortingStrategy(ABC):
    """Спільний інтерфейс для всіх стратегій сортування."""

    @abstractmethod
    def sort(self, numbers):
        """Повернути відсортований список."""
        raise NotImplementedError


class AscendingSort(SortingStrategy):
    """Стратегія сортування за зростанням."""

    def sort(self, numbers):
        return sorted(numbers)


class DescendingSort(SortingStrategy):
    """Стратегія сортування за спаданням."""

    def sort(self, numbers):
        return sorted(numbers, reverse=True)


class EvenFirstSort(SortingStrategy):
    """Стратегія, яка ставить парні числа перед непарними."""

    def sort(self, numbers):
        return sorted(numbers, key=lambda number: (number % 2, number))


class NumberSorter:
    """Контекст, який використовує вибрану стратегію."""

    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        """Змінити алгоритм сортування під час виконання програми."""
        self.strategy = strategy

    def sort_numbers(self, numbers):
        """Доручити сортування поточній стратегії."""
        return self.strategy.sort(numbers)


def main():
    print("=== Strategy: різні способи сортування ===")

    numbers = [7, 2, 9, 4, 1, 6, 3]
    sorter = NumberSorter(AscendingSort())

    print(f"Початковий список: {numbers}")
    print(f"За зростанням: {sorter.sort_numbers(numbers)}")

    sorter.set_strategy(DescendingSort())
    print(f"За спаданням: {sorter.sort_numbers(numbers)}")

    sorter.set_strategy(EvenFirstSort())
    print(f"Парні спочатку: {sorter.sort_numbers(numbers)}")


if __name__ == "__main__":
    main()
