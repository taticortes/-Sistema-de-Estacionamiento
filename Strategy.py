from abc import ABC, abstractmethod

# Interfaz de estrategia
class EstrategiaCobro(ABC):
    @abstractmethod
    def calcular_total(self, costo_base, horas):
        pass


# Estrategia 1: cobro por hora
class CobroPorHora(EstrategiaCobro):
    def calcular_total(self, costo_base, horas):
        return costo_base * horas


# Estrategia 2: cobro por día
class CobroPorDia(EstrategiaCobro):
    def calcular_total(self, costo_base, horas):
        dias = max(1, horas / 24)
        return costo_base * dias
