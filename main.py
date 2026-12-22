import tkinter as tk
from gui import DataCleaningApp


def main():
    root = tk.Tk()
    app = DataCleaningApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()