"""Desktop launcher for Advanced Smart Calculator."""
import customtkinter as ctk
from gui.main_window import MainWindow

def main():
    root = ctk.CTk()
    MainWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()
