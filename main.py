"""Desktop launcher for Advanced Smart Calculator."""
def main():
    import tkinter as tk
    from gui.main_window import MainWindow
    root=tk.Tk(); MainWindow(root); root.mainloop()
if __name__ == "__main__": main()
