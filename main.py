import tkinter as tk
from servicios.garaje_servicio import GarajeServicio
from ui.app_tkinter import AppTkinter


def main():
    # Aqui se crea la ventana principal
    root = tk.Tk()

    # Aqui se crea el servicio del garaje
    servicio = GarajeServicio()

    # Aqui se conecta la interfaz con la ventana y el servicio
    app = AppTkinter(root, servicio)

    # Esto mantiene la ventana abierta
    root.mainloop()


if __name__ == "__main__":
    main()