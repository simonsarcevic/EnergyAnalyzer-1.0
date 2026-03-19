import tkinter as tk

from controller.EnergyController import EnergyController
from view.MainWindow import MainWindow


def main():
    window = tk.Tk()
    view = MainWindow(window)
    controller = EnergyController(view)
    view.controller = controller
    window.mainloop()


    if __name__ == "__main__":
        main()