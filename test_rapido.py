"""
Script de prueba rápida del sistema.
Ejecuta una demostración sin interacción del usuario.
"""

from src.sistema_membresias import SistemaMembresias


def test_rapido():
    """Ejecuta pruebas rápidas del sistema."""
    print("=" * 60)
    print("PRUEBA RÁPIDA DEL SISTEMA")
    print("=" * 60)

    sistema = SistemaMembresias()

    # 1. Registrar membresías
    print("\n[1] Registrando membresías...")
    assert sistema.registrar_membresia("M001", "Juan Pérez", "juan@example.com") == True
    assert sistema.registrar_membresia("M002", "María González", "maria@example.com") == True
    assert sistema.registrar_membresia("M001", "Duplicado", "dup@example.com") == False  # Duplicado
    print("✓ Registro de membresías: OK")

    # 2. Activar membresías
    print("\n[2] Activando membresías...")
    mem1 = sistema.obtener_membresia("M001")
    mem2 = sistema.obtener_membresia("M002")
    assert mem1.activar() == True
    assert mem2.activar() == True
    assert mem1.activar() == False  # Ya está activa
    print("✓ Activación de membresías: OK")

    # 3. Consultar estado
    print("\n[3] Consultando estados...")
    estado = mem1.consultar_estado()
    assert estado['activa'] == True
    assert estado['puntos'] == 0
    print("✓ Consulta de estado: OK")

    # 4. Definir reglas de acumulación
    print("\n[4] Definiendo reglas de acumulación...")
    assert sistema.reglas.definir_regla_acumulacion("visita", 10) == True
    assert sistema.reglas.definir_regla_acumulacion("clase", 15) == True
    assert sistema.reglas.definir_regla_acumulacion("invalida", -5) == False  # Negativo
    print("✓ Reglas de acumulación: OK")

    # 5. Acumular puntos
    print("\n[5] Acumulando puntos...")
    assert sistema.aplicar_regla_acumulacion("M001", "visita") == True
    assert mem1.puntos == 10
    assert sistema.aplicar_regla_acumulacion("M001", "clase") == True
    assert mem1.puntos == 25
    print("✓ Acumulación de puntos: OK")

    # 6. Definir reglas de redención
    print("\n[6] Definiendo reglas de redención...")
    assert sistema.reglas.definir_regla_redencion("bebida", 10) == True
    assert sistema.reglas.definir_regla_redencion("toalla", 20) == True
    print("✓ Reglas de redención: OK")

    # 7. Redimir puntos
    print("\n[7] Redimiendo puntos...")
    assert sistema.aplicar_regla_redencion("M001", "bebida") == True
    assert mem1.puntos == 15
    assert sistema.aplicar_regla_redencion("M001", "toalla") == False  # Insuficientes
    print("✓ Redención de puntos: OK")

    # 8. Historial
    print("\n[8] Verificando historial...")
    historial = mem1.consultar_historial()
    assert len(historial) == 3  # 2 acumulaciones + 1 redención
    print("✓ Historial de movimientos: OK")

    # 9. Reportes
    print("\n[9] Generando reportes...")
    reporte_mem = sistema.generar_reporte_membresias()
    assert reporte_mem['total_activas'] == 2
    assert reporte_mem['total_inactivas'] == 0

    reporte_pts = sistema.generar_reporte_puntos()
    assert reporte_pts['total_acumulados'] == 25
    assert reporte_pts['total_redimidos'] == 10
    print("✓ Reportes: OK")

    # 10. Desactivar
    print("\n[10] Desactivando membresía...")
    assert mem2.desactivar() == True
    assert sistema.aplicar_regla_acumulacion("M002", "visita") == False  # Inactiva
    print("✓ Desactivación: OK")

    print("\n" + "=" * 60)
    print("✅ TODAS LAS PRUEBAS PASARON EXITOSAMENTE")
    print("=" * 60)


if __name__ == "__main__":
    test_rapido()