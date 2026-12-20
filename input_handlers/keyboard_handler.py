class KeyboardHandler:
    """Maps desktop key events into the same calculator input actions."""
    def __init__(self, dispatch): self.dispatch=dispatch
    def handle(self, key):
        if key in "0123456789+-*/().%": self.dispatch(key)
        elif key in ("Return", "KP_Enter"): self.dispatch("=")
        elif key=="BackSpace": self.dispatch("⌫")
        elif key=="Escape": self.dispatch("C")
