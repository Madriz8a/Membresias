
from .membresia import Membresia
from .reglas_negocio import ReglasNegocio

class SistemaMembresias:

    def __init__(self):
        self.membresias = {}
        self.reglas = ReglasNegocio()

    def registrar_membresia(self, id_membresia, nombre, email):
        if id_membresia in self.membresias:
            return False
        if not nombre or not email:
            return False

        self.membresias[id_membresia] = Membresia(id_membresia, nombre, email)
        return True

    def obtener_membresia(self, id_membresia):
        return self.membresias.get(id_membresia)

    def generar_reporte_membresias(self):
        activas = []
        inactivas = []

        for membresia in self.membresias.values():
            info = {
                'id': membresia.id_membresia,
                'nombre': membresia.nombre,
                'email': membresia.email,
                'puntos': membresia.puntos
            }

            if membresia.activa:
                activas.append(info)
            else:
                inactivas.append(info)

        return {
            'activas': activas,
            'inactivas': inactivas,
            'total_activas': len(activas),
            'total_inactivas': len(inactivas)
        }

    def generar_reporte_puntos(self):
        total_acumulados = 0
        total_redimidos = 0
        detalles = []

        for membresia in self.membresias.values():
            acumulados = 0
            redimidos = 0

            for movimiento in membresia.historial_movimientos:
                if movimiento['tipo'] == 'acumulacion':
                    acumulados += movimiento['puntos']
                elif movimiento['tipo'] == 'redencion':
                    redimidos += movimiento['puntos']

            total_acumulados += acumulados
            total_redimidos += redimidos

            detalles.append({
                'id': membresia.id_membresia,
                'nombre': membresia.nombre,
                'acumulados': acumulados,
                'redimidos': redimidos,
                'saldo_actual': membresia.puntos
            })

        return {
            'total_acumulados': total_acumulados,
            'total_redimidos': total_redimidos,
            'detalles': detalles
        }

    def aplicar_regla_acumulacion(self, id_membresia, nombre_regla):
        membresia = self.obtener_membresia(id_membresia)
        if not membresia:
            return False

        puntos = self.reglas.obtener_puntos_acumulacion(nombre_regla)
        if puntos is None:
            return False

        return membresia.acumular_puntos(puntos, f"Aplicación de regla: {nombre_regla}")

    def aplicar_regla_redencion(self, id_membresia, nombre_beneficio):
        membresia = self.obtener_membresia(id_membresia)
        if not membresia:
            return False

        costo = self.reglas.obtener_costo_redencion(nombre_beneficio)
        if costo is None:
            return False

        return membresia.redimir_puntos(costo, f"Redención: {nombre_beneficio}")