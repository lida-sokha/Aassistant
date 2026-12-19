
from pynput import keyboard


class KeyboardManager:

    def __init__(
        self,
        on_screenshot,
        on_hide,
        on_show
    ):
        self.on_screenshot = on_screenshot
        self.on_hide = on_hide
        self.on_show = on_show

        self.listener = None

    def start(self):

        if self.listener and self.listener.is_alive():
            return

        self.listener = keyboard.GlobalHotKeys({
            '<ctrl>+<shift>+q': self.on_screenshot,
            '<ctrl>+<shift>+h': self.on_hide,
            '<ctrl>+<shift>+u': self.on_show,
        })

        self.listener.start()

    def stop(self):

        if self.listener:
            self.listener.stop()
            self.listener = None
