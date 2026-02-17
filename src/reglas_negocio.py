
class ReglasNegocio:

    def __init__(self):
        self.reglas_acumulacion = {}
        self.reglas_redencion = {}

    def definir_regla_acumulacion(self, nombre_regla, puntos_por_uso):
        if puntos_por_uso <= 0:
            return False
        self.reglas_acumulacion[nombre_regla] = puntos_por_uso
        return True

    def definir_regla_redencion(self, nombre_beneficio, costo_puntos):
        if costo_puntos <= 0:
            return False
        self.reglas_redencion[nombre_beneficio] = costo_puntos
        return True

    def obtener_puntos_acumulacion(self, nombre_regla):
        return self.reglas_acumulacion.get(nombre_regla)

    def obtener_costo_redencion(self, nombre_beneficio):
        return self.reglas_redencion.get(nombre_beneficio)

    def obtener_todas_reglas_acumulacion(self):
        return self.reglas_acumulacion.copy()

    def obtener_todas_reglas_redencion(self):
        return self.reglas_redencion.copy()