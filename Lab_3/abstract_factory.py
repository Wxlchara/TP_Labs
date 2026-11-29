class Button:
    platform = ""

    def paint(self):
        print(f"You have created a {self.platform} button.")

class WindowsButton(Button):
    platform = "Windows"

class MacButton(Button):
    platform = "Mac"

class Checkbox:
    platform = ""

    def paint(self):
        print(f"You have created a {self.platform} checkbox.")

class WindowsCheckbox(Checkbox):
    platform = "Windows"

class MacCheckbox(Checkbox):
    platform = "Mac"

class GUIFactory:
    def create_button(self):
        pass

    def create_checkbox(self):
        pass

class WindowsFactory(GUIFactory):
    def create_button(self):
        return WindowsButton()

    def create_checkbox(self):
        return WindowsCheckbox()

class MacFactory(GUIFactory):
    def create_button(self):
        return MacButton()

    def create_checkbox(self):
        return MacCheckbox()

factory = WindowsFactory()
factory.create_button().paint()
factory.create_checkbox().paint()

factory = MacFactory()
factory.create_button().paint()
factory.create_checkbox().paint()