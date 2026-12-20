import customtkinter as ctk
from tkinter import messagebox
from core.calculator import Calculator
from core.evaluator import EvaluationError
from input_handlers.keyboard_handler import KeyboardHandler

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.calc = Calculator()
        self.expression = ctk.StringVar()
        self.mode = ctk.StringVar(value="DEG")
        self.keyboard = KeyboardHandler(self.dispatch)
        root.title("Advanced Smart Calculator")
        root.geometry("820x680")
        root.minsize(580, 520)
        self._build()
        root.bind_all("<Key>", self._key)
        root.protocol("WM_DELETE_WINDOW", self.close)
        self.refresh_history()

    def _build(self):
        bg = ("#f1f5f9", "#10141d")
        panel = ("#ffffff", "#191f2b")
        fg = ("#172033", "#edf2fa")
        top = ctk.CTkFrame(self.root, fg_color="transparent")
        top.pack(fill="x", padx=18, pady=(16, 8))
        ctk.CTkLabel(top, text="ADVANCED SMART CALCULATOR", font=("Segoe UI", 18, "bold")).pack(side="left")
        ctk.CTkLabel(top, text="legend.coder", text_color=("#697586", "#8693a8")).pack(side="right")

        body = ctk.CTkFrame(self.root, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=18, pady=6)
        main = ctk.CTkFrame(body, fg_color="transparent")
        main.pack(side="left", fill="both", expand=True)
        self.entry = ctk.CTkEntry(main, textvariable=self.expression, justify="right", height=70,
                                  font=("Segoe UI", 28), fg_color=panel)
        self.entry.pack(fill="x", pady=(0, 8))
        self.result = ctk.CTkLabel(main, text="Ready", anchor="e", font=("Segoe UI", 17), text_color="#42d6a4")
        self.result.pack(fill="x", pady=(0, 8))

        grid = ctk.CTkFrame(main, fg_color="transparent")
        grid.pack(fill="both", expand=True)
        labels = [("C", "⌫", "(", ")"), ("7", "8", "9", "/"), ("4", "5", "6", "*"),
                  ("1", "2", "3", "-"), ("0", ".", "%", "+"), ("sqrt(", "sin(", "cos(", "tan("),
                  ("log(", "ln(", "^", "="), ("π", "e", "!", "About")]
        for col in range(4): grid.grid_columnconfigure(col, weight=1, uniform="calculator")
        for row_index, row in enumerate(labels):
            grid.grid_rowconfigure(row_index, weight=1, uniform="calculator")
            for col_index, label in enumerate(row):
                color = "#273248" if label not in "+-*/^%=" else "#264d67"
                if label == "=": color = "#087f68"
                if label in ("C", "⌫"): color = "#563243"
                ctk.CTkButton(grid, text=label, fg_color=color, hover_color="#405875",
                              font=("Segoe UI", 14, "bold"), command=lambda value=label: self.dispatch(value)
                              ).grid(row=row_index, column=col_index, sticky="nsew", padx=4, pady=4)

        side = ctk.CTkFrame(body, width=210, fg_color=panel, corner_radius=12)
        side.pack(side="right", fill="y", padx=(12, 0))
        side.pack_propagate(False)
        ctk.CTkLabel(side, text="HISTORY", font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=10, pady=(10, 4))
        self.hist = ctk.CTkScrollableFrame(side, fg_color="transparent")
        self.hist.pack(fill="both", expand=True, padx=5, pady=5)
        ctk.CTkButton(side, text="Clear history", command=self.clear_history, height=32).pack(fill="x", padx=8, pady=8)

        controls = ctk.CTkFrame(self.root, fg_color="transparent")
        controls.pack(fill="x", padx=18, pady=(4, 12))
        ctk.CTkLabel(controls, text="Angle:").pack(side="left")
        ctk.CTkComboBox(controls, variable=self.mode, values=["DEG", "RAD"], width=90, state="readonly").pack(side="left", padx=8)
        ctk.CTkButton(controls, text="MIC OFF · unavailable", state="disabled", width=165).pack(side="right")
        ctk.CTkLabel(controls, text="Live Persian voice input is not implemented", text_color=("#697586", "#9aa8ba"),
                     font=("Segoe UI", 10)).pack(side="right", padx=8)

    def dispatch(self, action):
        """Single input path shared by physical keyboard and every calculator button."""
        if action == "C":
            self.expression.set("")
            self.result.configure(text="Ready", text_color="#42d6a4")
        elif action == "⌫":
            self.expression.set(self.expression.get()[:-1])
        elif action == "=":
            self.calculate()
        elif action == "About":
            self.about()
        elif action == "^":
            self.expression.set(self.expression.get() + "**")
        elif action == "π":
            self.expression.set(self.expression.get() + "pi")
        else:
            self.expression.set(self.expression.get() + action)
        self.entry.focus_set()

    def _key(self, event):
        return "break" if self.keyboard.handle(event.keysym, event.char or "") else None

    def calculate(self):
        try:
            self.calc.evaluator.angle_mode = self.mode.get()
            expression = self.expression.get()
            result = self.calc.calculate(expression)
            shown = f"{result:.12g}" if isinstance(result, float) else str(result)
            self.result.configure(text="= " + shown, text_color="#42d6a4")
            self.refresh_history()
        except (EvaluationError, ValueError, OverflowError) as exc:
            self.result.configure(text=f"Error: {exc}", text_color="#ff7185")

    def refresh_history(self):
        for child in self.hist.winfo_children(): child.destroy()
        for item in reversed(self.calc.history.items[-100:]):
            ctk.CTkLabel(self.hist, text=f"{item['expression']} = {item['result']}", anchor="w",
                         wraplength=175).pack(fill="x", padx=4, pady=3)

    def clear_history(self):
        self.calc.history.clear()
        self.refresh_history()

    def about(self):
        messagebox.showinfo("About", "Advanced Smart Calculator\n\nDeveloper / Creator: legend.coder\nSafe local arithmetic engine.\nLive voice input is not implemented.")

    def close(self):
        self.root.destroy()
