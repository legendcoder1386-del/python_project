"""Translate physical keys into the shared calculator dispatch API."""
class KeyboardHandler:
    def __init__(self, dispatch):
        self.dispatch = dispatch

    def handle(self, keysym, char=""):
        if keysym in ("Return", "KP_Enter"):
            self.dispatch("=")
        elif keysym == "BackSpace":
            self.dispatch("⌫")
        elif keysym == "Escape":
            self.dispatch("C")
        elif char in "0123456789+-*/().%!":
            self.dispatch(char)
        elif char == "^":
            self.dispatch("^")
        else:
            return False
        return True
