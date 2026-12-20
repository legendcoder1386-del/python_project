import tkinter as tk
from tkinter import ttk, messagebox
from core.calculator import Calculator
from core.evaluator import EvaluationError

class MainWindow:
    def __init__(self, root):
        self.root=root; self.calc=Calculator(); self.expression=tk.StringVar(); self.mode=tk.StringVar(value="DEG")
        root.title("Advanced Smart Calculator"); root.geometry("760x620"); root.minsize(540,480); root.configure(bg="#10141d")
        try:
            import customtkinter as ctk
            ctk.set_appearance_mode("dark"); ctk.set_default_color_theme("blue")
            # Tk remains the dependable fallback; CustomTkinter supplies its global dark appearance when installed.
        except ImportError: pass
        self._build()
        root.bind("<Key>",self._key); root.protocol("WM_DELETE_WINDOW",self.close)
        self.refresh_history()
    def _build(self):
        bg="#10141d"; panel="#191f2b"; fg="#edf2fa"
        top=tk.Frame(self.root,bg=bg,padx=20,pady=15); top.pack(fill="x")
        tk.Label(top,text="ADVANCED SMART CALCULATOR",bg=bg,fg=fg,font=("Segoe UI",17,"bold")).pack(side="left")
        tk.Label(top,text="legend.coder",bg=bg,fg="#8693a8",font=("Segoe UI",10)).pack(side="right")
        body=tk.Frame(self.root,bg=bg,padx=20); body.pack(fill="both",expand=True)
        self.entry=tk.Entry(body,textvariable=self.expression,font=("Segoe UI",27),justify="right",bg=panel,fg=fg,insertbackground=fg,relief="flat",bd=0)
        self.entry.pack(fill="x",ipady=20,pady=(8,12)); self.result=tk.Label(body,text="Ready",anchor="e",bg=bg,fg="#42d6a4",font=("Segoe UI",17)); self.result.pack(fill="x",pady=(0,12))
        row=tk.Frame(body,bg=bg); row.pack(fill="both",expand=True,side="left")
        grid=[("C","⌫","(",")"),("7","8","9","/"),("4","5","6","*"),("1","2","3","-"),("0",".","%","+"),("sqrt(","sin(","cos(","tan("),("log(","ln(","^","="),("π","e","!","About")]
        for rr,items in enumerate(grid):
            row.rowconfigure(rr,weight=1)
            for cc,label in enumerate(items):
                row.columnconfigure(cc,weight=1)
                color="#273248" if label not in "+-*/^%=" else "#264d67"
                if label=="=": color="#087f68"
                if label in ("C","⌫"): color="#563243"
                b=tk.Button(row,text=label,bg=color,fg=fg,activebackground="#354660",activeforeground=fg,relief="flat",font=("Segoe UI",14,"bold"),command=lambda x=label:self.press(x),cursor="hand2")
                b.grid(row=rr,column=cc,sticky="nsew",padx=4,pady=4)
        side=tk.Frame(body,bg=panel,width=205,padx=10,pady=10); side.pack(side="right",fill="y",padx=(14,0)); side.pack_propagate(False)
        tk.Label(side,text="HISTORY",bg=panel,fg=fg,font=("Segoe UI",11,"bold")).pack(anchor="w")
        self.hist=tk.Listbox(side,bg=panel,fg=fg,selectbackground="#31577a",relief="flat",font=("Segoe UI",10)); self.hist.pack(fill="both",expand=True,pady=8)
        hrow=tk.Frame(side,bg=panel); hrow.pack(fill="x")
        tk.Button(hrow,text="Clear",command=self.clear_history,bg="#354052",fg=fg,relief="flat").pack(side="left")
        tk.Button(hrow,text="About",command=self.about,bg="#354052",fg=fg,relief="flat").pack(side="right")
        ctl=tk.Frame(self.root,bg=bg,padx=20,pady=10); ctl.pack(fill="x")
        tk.Label(ctl,text="Angle",bg=bg,fg=fg).pack(side="left")
        ttk.Combobox(ctl,textvariable=self.mode,values=("DEG","RAD"),state="readonly",width=6).pack(side="left",padx=6)
        self.mic=tk.Button(ctl,text="MIC OFF · optional",state="disabled",bg="#354052",fg=fg,relief="flat"); self.mic.pack(side="right")
        tk.Label(ctl,text="Voice recognition requires optional offline model setup",bg=bg,fg="#9aa8ba",font=("Segoe UI",9)).pack(side="right",padx=10)
    def press(self,key):
        if key=="C": self.expression.set(""); self.result.config(text="Ready")
        elif key=="⌫": self.expression.set(self.expression.get()[:-1])
        elif key=="=": self.calculate()
        elif key=="About": self.about()
        elif key=="!": self.expression.set(self.expression.get()+" factorial(")
        elif key=="^": self.expression.set(self.expression.get()+"**")
        elif key=="π": self.expression.set(self.expression.get()+"pi")
        else: self.expression.set(self.expression.get()+key)
        self.entry.focus_set()
    def _key(self,event):
        if event.keysym=="Return": self.calculate(); return "break"
        if event.keysym=="Escape": self.press("C"); return "break"
        if event.keysym=="BackSpace": return
        if event.char and event.char in "0123456789+-*/().%^":
            if event.char=="^": self.press("^"); return "break"
    def calculate(self):
        try:
            self.calc.evaluator.angle_mode=self.mode.get(); expr=self.expression.get(); result=self.calc.calculate(expr)
            shown=f"{result:.12g}" if isinstance(result,float) else str(result)
            self.result.config(text="= "+shown,fg="#42d6a4"); self.refresh_history()
        except (EvaluationError,ValueError,OverflowError) as e: self.result.config(text=f"Error: {e}",fg="#ff7185")
    def refresh_history(self):
        self.hist.delete(0,"end")
        for item in reversed(self.calc.history.items[-100:]): self.hist.insert("end",f"{item['expression']} = {item['result']}")
    def clear_history(self): self.calc.history.clear(); self.refresh_history()
    def about(self): messagebox.showinfo("About","Advanced Smart Calculator\n\nDeveloper: legend.coder\nSafe local arithmetic engine.\nVoice input is not enabled in this build.")
    def close(self): self.root.destroy()
