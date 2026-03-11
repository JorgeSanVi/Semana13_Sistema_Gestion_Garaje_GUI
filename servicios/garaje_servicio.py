class GarajeServicio:
    def __init__(self):
        # Aqui guardamos los vehiculos registrados
        self.lista_vehiculos = []

    def agregar_vehiculo(self, vehiculo):
        # Agrega un vehiculo a la lista
        self.lista_vehiculos.append(vehiculo)

    def obtener_vehiculos(self):
        # Devuelve todos los vehiculos guardados
        return self.lista_vehiculos