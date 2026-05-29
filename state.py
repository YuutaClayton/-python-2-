from abc import ABC, abstractmethod


class TrafficLightState(ABC):
    """Спільний інтерфейс для станів світлофора."""

    @abstractmethod
    def handle(self, traffic_light):
        """Виконати дію стану та перейти до наступного стану."""
        raise NotImplementedError


class RedState(TrafficLightState):
    """Червоний сигнал."""

    def handle(self, traffic_light):
        print("Червоний: стояти.")
        traffic_light.set_state(GreenState())


class GreenState(TrafficLightState):
    """Зелений сигнал."""

    def handle(self, traffic_light):
        print("Зелений: можна рухатися.")
        traffic_light.set_state(YellowState())


class YellowState(TrafficLightState):
    """Жовтий сигнал."""

    def handle(self, traffic_light):
        print("Жовтий: підготуватися до зупинки.")
        traffic_light.set_state(RedState())


class TrafficLight:
    """Контекст, поведінка якого залежить від поточного стану."""

    def __init__(self):
        self.state = RedState()

    def set_state(self, state):
        self.state = state

    def change(self):
        self.state.handle(self)


def main():
    print("=== State: світлофор ===")

    traffic_light = TrafficLight()

    for step in range(1, 7):
        print(f"\nКрок {step}:")
        traffic_light.change()


if __name__ == "__main__":
    main()
