from input_handlers.keyboard_handler import KeyboardHandler

def test_keyboard_actions():
 actions=[]; h=KeyboardHandler(actions.append)
 for char in "12+3*/().%": assert h.handle(char, char)
 assert actions==list("12+3*/().%")

def test_keyboard_control_keys():
 actions=[]; h=KeyboardHandler(actions.append)
 for key, expected in [("Return","="),("KP_Enter","="),("BackSpace","⌫"),("Escape","C")]:
  assert h.handle(key); assert actions[-1]==expected

def test_unknown_key_ignored():
 actions=[]; assert KeyboardHandler(actions.append).handle("a","a") is False; assert actions==[]

def test_gui_dispatch_path_without_display():
 import pytest
 pytest.importorskip("tkinter", reason="Python was built without Tk desktop support")
 pytest.importorskip("customtkinter")
 from gui.main_window import MainWindow
 class Var:
  def __init__(self): self.value=""
  def get(self): return self.value
  def set(self,value): self.value=value
 class Widget:
  def __init__(self): self.calls=[]
  def focus_set(self): pass
  def configure(self,**kw): self.calls.append(kw)
 window=MainWindow.__new__(MainWindow); window.expression=Var(); window.result=Widget(); window.entry=Widget()
 window.dispatch("5"); window.dispatch("!"); assert window.expression.get()=="5!"
 window.dispatch("⌫"); assert window.expression.get()=="5"
 window.dispatch("C"); assert window.expression.get()==""
 called=[]; window.calculate=lambda: called.append(True)
 window.dispatch("=")
 assert called==[True]
