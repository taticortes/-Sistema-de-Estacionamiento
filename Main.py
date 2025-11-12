from Herencia_polimorfismo import Auto, Moto
from Singleton import Configuracion
from Strategy import CobroPorHora, CobroPorDia

def main():
    # Singleton: configuración global
    config = Configuracion()
    config.set_tarifa(1.2)
    config.set_modo("promocion")

    # Estrategias disponibles
    estrategia_hora = CobroPorHora()
    estrategia_dia = CobroPorDia()

    # Vehículos (polimorfismo)
    auto = Auto("ABC123")
    moto = Moto("XYZ987")

    # Se puede cambiar la estrategia en tiempo de ejecución
    # (cambiando el objeto)
    estrategia_actual = estrategia_hora

    horas_estacionado = 10

    print("=== SISTEMA DE ESTACIONAMIENTO PARKBILL ===\n")
    print(f"Modo actual del sistema: {config.modo}")
    print("-------------------------------------------")

    for vehiculo in [auto, moto]:
        costo_base = vehiculo.calcular_costo(horas_estacionado) * config.tarifa_base
        total = estrategia_actual.calcular_total(costo_base, horas_estacionado)
        print(f"{vehiculo.mostrar_detalle()} → Total a pagar: ${total:.2f}")

    # Cambiamos la estrategia a cobro por día
    print("\n--- Cambiando a estrategia por día ---\n")
    estrategia_actual = estrategia_dia

    for vehiculo in [auto, moto]:
        costo_base = vehiculo.calcular_costo(horas_estacionado) * config.tarifa_base
        total = estrategia_actual.calcular_total(costo_base, horas_estacionado)
        print(f"{vehiculo.mostrar_detalle()} → Total a pagar: ${total:.2f}")

if __name__ == "__main__":
    main()
