import tkinter as tk
from tkinter import messagebox
from modelos.vehiculo import Vehiculo


class AppTkinter:
    def __init__(self, root, servicio):
        # Guardamos la ventana principal y el servicio
        self.root = root
        self.servicio = servicio

        # Titulo de la ventana
        self.root.title("Sistema Básico de Gestión de Garaje")
        self.root.geometry("500x450")

        # Titulo principal dentro de la ventana
        self.label_titulo = tk.Label(
            self.root,
            text="Sistema Básico de Gestión de Garaje",
            font=("Arial", 14, "bold")
        )
        self.label_titulo.pack(pady=10)

        # Etiqueta y campo para placa
        self.label_placa = tk.Label(self.root, text="Placa:")
        self.label_placa.pack()
        self.entry_placa = tk.Entry(self.root, width=40)
        self.entry_placa.pack(pady=5)

        # Etiqueta y campo para marca
        self.label_marca = tk.Label(self.root, text="Marca:")
        self.label_marca.pack()
        self.entry_marca = tk.Entry(self.root, width=40)
        self.entry_marca.pack(pady=5)

        # Etiqueta y campo para propietario
        self.label_propietario = tk.Label(self.root, text="Propietario:")
        self.label_propietario.pack()
        self.entry_propietario = tk.Entry(self.root, width=40)
        self.entry_propietario.pack(pady=5)

        # Boton para agregar vehiculo
        self.boton_agregar = tk.Button(
            self.root,
            text="Agregar vehículo",
            command=self.agregar_vehiculo
        )
        self.boton_agregar.pack(pady=10)

        # Boton para limpiar campos
        self.boton_limpiar = tk.Button(
            self.root,
            text="Limpiar",
            command=self.limpiar_campos
        )
        self.boton_limpiar.pack(pady=5)

        # Lista donde se mostraran los vehiculos registrados
        self.lista_vehiculos = tk.Listbox(self.root, width=60, height=10)
        self.lista_vehiculos.pack(pady=15)

    def agregar_vehiculo(self):
        # Tomamos los datos escritos por el usuario
        placa = self.entry_placa.get()
        marca = self.entry_marca.get()
        propietario = self.entry_propietario.get()

        # Revisamos que no haya campos vacios
        if placa == "" or marca == "" or propietario == "":
            messagebox.showwarning("Campos vacíos", "Por favor complete todos los campos.")
            return

        # Creamos el objeto vehiculo
        vehiculo = Vehiculo(placa, marca, propietario)

        # Guardamos el vehiculo usando el servicio
        self.servicio.agregar_vehiculo(vehiculo)

        # Mostramos el vehiculo en la lista
        self.lista_vehiculos.insert(tk.END, vehiculo.mostrar_datos())

        # Limpiamos los campos despues de agregar
        self.limpiar_campos()

    def limpiar_campos(self):
        # Borra el contenido de las cajas de texto
        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_propietario.delete(0, tk.END)
        