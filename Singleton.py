class Configuracion:
    _instancia = None  # variable de clase para guardar la única instancia

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.tarifa_base = 1.0
            cls._instancia.modo = "normal"
        return cls._instancia

    def set_modo(self, modo):
        self.modo = modo

    def set_tarifa(self, tarifa):
        self.tarifa_base = tarifa
