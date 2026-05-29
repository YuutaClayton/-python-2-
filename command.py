from abc import ABC, abstractmethod


class TextEditor:
    """Отримувач команди: об'єкт, над яким виконуються дії."""

    def __init__(self):
        self.text = ""

    def insert_text(self, text):
        self.text += text

    def delete_last_characters(self, count):
        deleted_text = self.text[-count:] if count <= len(self.text) else self.text
        self.text = self.text[:-count] if count <= len(self.text) else ""
        return deleted_text

    def show(self):
        print(f"Текст редактора: '{self.text}'")


class Command(ABC):
    """Спільний інтерфейс для команд."""

    @abstractmethod
    def execute(self):
        """Виконати команду."""
        raise NotImplementedError

    @abstractmethod
    def undo(self):
        """Скасувати команду."""
        raise NotImplementedError


class InsertTextCommand(Command):
    """Команда вставки тексту."""

    def __init__(self, editor, text):
        self.editor = editor
        self.text = text

    def execute(self):
        self.editor.insert_text(self.text)

    def undo(self):
        self.editor.delete_last_characters(len(self.text))


class DeleteLastWordCommand(Command):
    """Команда видалення останнього слова."""

    def __init__(self, editor):
        self.editor = editor
        self.deleted_text = ""

    def execute(self):
        parts = self.editor.text.rstrip().split(" ")
        if not self.editor.text:
            self.deleted_text = ""
            return

        last_word = parts[-1]
        characters_to_delete = len(last_word)
        if self.editor.text.endswith(" "):
            characters_to_delete += 1

        self.deleted_text = self.editor.delete_last_characters(characters_to_delete)

    def undo(self):
        self.editor.insert_text(self.deleted_text)


class Button:
    """Кнопка, яка запускає передану їй команду."""

    def __init__(self, name, command, history):
        self.name = name
        self.command = command
        self.history = history

    def click(self):
        print(f"\nНатиснуто кнопку: {self.name}")
        self.command.execute()
        self.history.append(self.command)


class EditorController:
    """Керує історією команд і дозволяє виконувати undo."""

    def __init__(self):
        self.history = []

    def undo_last(self):
        if not self.history:
            print("\nНемає команд для скасування.")
            return

        command = self.history.pop()
        command.undo()
        print("\nСкасовано останню команду.")


def main():
    print("=== Command: кнопки текстового редактора ===")

    editor = TextEditor()
    controller = EditorController()

    hello_button = Button("Вставити 'Привіт, '", InsertTextCommand(editor, "Привіт, "), controller.history)
    name_button = Button("Вставити 'студенте!'", InsertTextCommand(editor, "студенте!"), controller.history)
    delete_button = Button("Видалити останнє слово", DeleteLastWordCommand(editor), controller.history)

    hello_button.click()
    editor.show()

    name_button.click()
    editor.show()

    delete_button.click()
    editor.show()

    controller.undo_last()
    editor.show()

    controller.undo_last()
    editor.show()


if __name__ == "__main__":
    main()
