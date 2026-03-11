class Vehiculo:
    def __init__(self, placa, marca, propietario):
        # Guardamos los datos del vehiculo
        self.placa = placa
        self.marca = marca
        self.propietario = propietario

    def mostrar_datos(self):
        # Esto devuelve los datos en una sola linea
        return f"{self.placa} - {self.marca} - {self.propietario}"