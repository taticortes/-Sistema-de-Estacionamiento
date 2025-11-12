from abc import ABC, abstractmethod

# Clase base abstracta
class Vehiculo(ABC):
    def __init__(self, patente):
        self.patente = patente

    @abstractmethod
    def calcular_costo(self, horas):
        pass

    def mostrar_detalle(self):
        return f"Vehículo con patente {self.patente}"


# Subclase Auto
class Auto(Vehiculo):
    def calcular_costo(self, horas):
        return horas * 150  # tarifa por hora


# Subclase Moto
class Moto(Vehiculo):
    def calcular_costo(self, horas):
        return horas * 100  # tarifa más baja por hora
