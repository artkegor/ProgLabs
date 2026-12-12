from abc import ABC, abstractmethod


class Button(ABC):
    @abstractmethod
    def render(self) -> None:
        pass


class Checkbox(ABC):
    @abstractmethod
    def render(self) -> None:
        pass


class LightButton(Button):
    def render(self) -> None:
        print('Отрисована светлая кнопка')


class DarkButton(Button):
    def render(self) -> None:
        print('Отрисована тёмная кнопка')


class LightCheckbox(Checkbox):
    def render(self) -> None:
        print('Отрисован светлый чекбокс')


class DarkCheckbox(Checkbox):
    def render(self) -> None:
        print('Отрисован тёмный чекбокс')


class UIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        pass


class LightThemeFactory(UIFactory):
    def create_button(self) -> Button:
        return LightButton()

    def create_checkbox(self) -> Checkbox:
        return LightCheckbox()


class DarkThemeFactory(UIFactory):
    def create_button(self) -> Button:
        return DarkButton()

    def create_checkbox(self) -> Checkbox:
        return DarkCheckbox()


class AppScreen:
    def __init__(self, factory: UIFactory):
        self.button = factory.create_button()
        self.checkbox = factory.create_checkbox()

    def draw(self) -> None:
        self.button.render()
        self.checkbox.render()
