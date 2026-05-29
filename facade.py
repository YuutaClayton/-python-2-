class Lights:
    """Підсистема освітлення."""

    def dim(self):
        print("Світло приглушено.")

    def on(self):
        print("Світло увімкнено.")


class Projector:
    """Підсистема проєктора."""

    def on(self):
        print("Проєктор увімкнено.")

    def set_wide_screen_mode(self):
        print("Проєктор переведено у широкоформатний режим.")

    def off(self):
        print("Проєктор вимкнено.")


class Amplifier:
    """Підсистема аудіопідсилювача."""

    def on(self):
        print("Підсилювач увімкнено.")

    def set_volume(self, level):
        print(f"Гучність встановлено на рівень {level}.")

    def off(self):
        print("Підсилювач вимкнено.")


class StreamingPlayer:
    """Підсистема програвача фільмів."""

    def on(self):
        print("Стримінговий програвач увімкнено.")

    def play(self, movie):
        print(f"Починається відтворення фільму: {movie}.")

    def stop(self):
        print("Відтворення зупинено.")

    def off(self):
        print("Стримінговий програвач вимкнено.")


class HomeTheaterFacade:
    """Фасад, який спрощує роботу з домашнім кінотеатром."""

    def __init__(self, lights, projector, amplifier, player):
        self.lights = lights
        self.projector = projector
        self.amplifier = amplifier
        self.player = player

    def watch_movie(self, movie):
        """Один метод замість багатьох дій з різними підсистемами."""
        print("Підготовка домашнього кінотеатру...")
        self.lights.dim()
        self.projector.on()
        self.projector.set_wide_screen_mode()
        self.amplifier.on()
        self.amplifier.set_volume(7)
        self.player.on()
        self.player.play(movie)

    def end_movie(self):
        """Завершити перегляд і вимкнути обладнання."""
        print("\nЗавершення перегляду...")
        self.player.stop()
        self.player.off()
        self.amplifier.off()
        self.projector.off()
        self.lights.on()


def main():
    print("=== Facade: домашній кінотеатр ===")

    theater = HomeTheaterFacade(
        lights=Lights(),
        projector=Projector(),
        amplifier=Amplifier(),
        player=StreamingPlayer(),
    )

    theater.watch_movie("Інтерстеллар")
    theater.end_movie()


if __name__ == "__main__":
    main()
