
class Membresia:
    """Clase de membresía"""

    def __init__(self, id_membresia, nombre, email):
        self.id_membresia = id_membresia
        self.nombre = nombre
        self.email = email
        self.activa = False
        self.puntos = 0
        self.historial_movimientos = []

    def activar(self):
        if not self.activa:
            self.activa = True
            return True
        return False

    def desactivar(self):
        if self.activa:
            self.activa = False
            return True
        return False

    def consultar_estado(self):
        return {
            'id': self.id_membresia,
            'nombre': self.nombre,
            'activa': self.activa,
            'puntos': self.puntos
        }

    def acumular_puntos(self, puntos, descripcion="Uso del servicio"):
        if not self.activa:
            return False
        if puntos <= 0:
            return False

        self.puntos += puntos
        self.historial_movimientos.append({
            'tipo': 'acumulacion',
            'puntos': puntos,
            'descripcion': descripcion,
            'saldo': self.puntos
        })
        return True

    def redimir_puntos(self, puntos, descripcion="Redención de beneficio"):
        if not self.activa:
            return False
        if puntos <= 0:
            return False
        if self.puntos < puntos:
            return False

        self.puntos -= puntos
        self.historial_movimientos.append({
            'tipo': 'redencion',
            'puntos': puntos,
            'descripcion': descripcion,
            'saldo': self.puntos
        })
        return True

    def consultar_historial(self):

        return self.historial_movimientos.copy()