"""
Sistema de Gestión de Membresías

Roles:
- ADMINISTRADOR: Gestiona membresías, reglas y reportes
- USUARIO: Consulta estado, acumula/redime puntos, ve historial


"""

import sys
from src.sistema_membresias import SistemaMembresias

"""Muestra el menú"""
def menu_principal():

    print("\n" + "="*60)
    print("     SISTEMA DE GESTIÓN DE MEMBRESÍAS")
    print("="*60)
    print("\nSeleccione su rol:")
    print("[1] Administrador")
    print("[2] Usuario")
    print("[0] Salir")
    print("="*60)

"""Menú del administrador."""
def menu_administrador():

    print("\n" + "="*60)
    print("     MENÚ ADMINISTRADOR")
    print("="*60)
    print("\n[1] Registrar nueva membresía")
    print("[2] Activar membresía")
    print("[3] Desactivar membresía")
    print("[4] Definir regla de acumulación de puntos")
    print("[5] Definir regla de redención de puntos")
    print("[6] Generar reporte de membresías activas/inactivas")
    print("[7] Generar reporte de puntos acumulados/redimidos")
    print("[8] Ejecutar demostración automática")
    print("[9] Volver al menú principal")
    print("[0] Salir")
    print("="*60)

"""Menú del usuario."""
def menu_usuario():

    print("\n" + "="*60)
    print("     MENÚ USUARIO")
    print("="*60)
    print("\n[1] Consultar estado de mi membresía")
    print("[2] Acumular puntos por uso del servicio")
    print("[3] Redimir puntos por beneficios")
    print("[4] Consultar historial de movimientos")
    print("[5] Volver al menú principal")
    print("[0] Salir")
    print("="*60)


# ==================== FUNCIONES ADMINISTRADOR ====================

def admin_registrar_membresia(sistema):
    print("\n--- REGISTRAR NUEVA MEMBRESÍA ---")
    id_mem = input("ID de membresía: ").strip()
    nombre = input("Nombre del titular: ").strip()
    email = input("Email del titular: ").strip()

    if sistema.registrar_membresia(id_mem, nombre, email):
        print(f"✓ Membresía {id_mem} registrada exitosamente")
        print(f"  Titular: {nombre}")
        print(f"  Email: {email}")
        print(f"  Estado: INACTIVA (debe ser activada)")
    else:
        print("✗ Error: No se pudo registrar la membresía")
        print("  Posibles causas: ID duplicado o datos inválidos")


def admin_activar_membresia(sistema):
    print("\n--- ACTIVAR MEMBRESÍA ---")
    id_mem = input("ID de membresía: ").strip()

    membresia = sistema.obtener_membresia(id_mem)
    if not membresia:
        print("✗ Error: Membresía no encontrada")
        return

    if membresia.activar():
        print(f"✓ Membresía {id_mem} activada exitosamente")
        print(f"  Titular: {membresia.nombre}")
        print(f"  Ahora puede acumular y redimir puntos")
    else:
        print("✗ La membresía ya está activa")


def admin_desactivar_membresia(sistema):
    print("\n--- DESACTIVAR MEMBRESÍA ---")
    id_mem = input("ID de membresía: ").strip()

    membresia = sistema.obtener_membresia(id_mem)
    if not membresia:
        print("✗ Error: Membresía no encontrada")
        return

    if membresia.desactivar():
        print(f"✓ Membresía {id_mem} desactivada exitosamente")
        print(f"  Titular: {membresia.nombre}")
        print(f"  No podrá acumular ni redimir puntos hasta reactivarla")
    else:
        print("✗ La membresía ya está inactiva")


def admin_definir_regla_acumulacion(sistema):
    print("\n--- DEFINIR REGLA DE ACUMULACIÓN ---")
    print("Esta regla determina cuántos puntos se otorgan por cada uso del servicio")

    nombre = input("Nombre de la regla (ej: visita_gimnasio): ").strip()
    try:
        puntos = int(input("Puntos a otorgar: "))
        if sistema.reglas.definir_regla_acumulacion(nombre, puntos):
            print(f"✓ Regla '{nombre}' creada exitosamente")
            print(f"  Puntos por uso: {puntos}")
        else:
            print("✗ Error: Los puntos deben ser mayores a 0")
    except ValueError:
        print("✗ Error: Ingrese un número válido")


def admin_definir_regla_redencion(sistema):
    print("\n--- DEFINIR REGLA DE REDENCIÓN ---")
    print("Esta regla define un beneficio y su costo en puntos")

    nombre = input("Nombre del beneficio (ej: bebida_gratis): ").strip()
    try:
        costo = int(input("Costo en puntos: "))
        if sistema.reglas.definir_regla_redencion(nombre, costo):
            print(f"✓ Beneficio '{nombre}' creado exitosamente")
            print(f"  Costo: {costo} puntos")
        else:
            print("✗ Error: El costo debe ser mayor a 0")
    except ValueError:
        print("✗ Error: Ingrese un número válido")


def admin_reporte_membresias(sistema):
    print("\n" + "="*60)
    print("     REPORTE DE MEMBRESÍAS")
    print("="*60)

    reporte = sistema.generar_reporte_membresias()

    print(f"\nRESUMEN:")
    print(f"   Total de membresías activas: {reporte['total_activas']}")
    print(f"   Total de membresías inactivas: {reporte['total_inactivas']}")
    print(f"   Total general: {reporte['total_activas'] + reporte['total_inactivas']}")

    print("\nMEMBRESÍAS ACTIVAS:")
    if reporte['activas']:
        for mem in reporte['activas']:
            print(f"   • ID: {mem['id']}")
            print(f"     Titular: {mem['nombre']}")
            print(f"     Email: {mem['email']}")
            print(f"     Puntos: {mem['puntos']}")
            print()
    else:
        print("   (ninguna membresía activa)")

    print("MEMBRESÍAS INACTIVAS:")
    if reporte['inactivas']:
        for mem in reporte['inactivas']:
            print(f"   • ID: {mem['id']}")
            print(f"     Titular: {mem['nombre']}")
            print(f"     Email: {mem['email']}")
            print(f"     Puntos: {mem['puntos']}")
            print()
    else:
        print("   (ninguna membresía inactiva)")


def admin_reporte_puntos(sistema):
    print("\n" + "="*60)
    print("     REPORTE DE PUNTOS")
    print("="*60)

    reporte = sistema.generar_reporte_puntos()

    print(f"\nRESUMEN GLOBAL:")
    print(f"   Total puntos acumulados: {reporte['total_acumulados']}")
    print(f"   Total puntos redimidos: {reporte['total_redimidos']}")
    print(f"   Puntos en circulación: {reporte['total_acumulados'] - reporte['total_redimidos']}")

    print("\nDETALLE POR MEMBRESÍA:")
    if reporte['detalles']:
        for detalle in reporte['detalles']:
            print(f"\n   • ID: {detalle['id']} - {detalle['nombre']}")
            print(f"     Acumulados: {detalle['acumulados']} pts")
            print(f"     Redimidos: {detalle['redimidos']} pts")
            print(f"     Saldo actual: {detalle['saldo_actual']} pts")
    else:
        print("   (sin movimientos registrados)")


# ==================== FUNCIONES USUARIO ====================

def usuario_consultar_estado(sistema):
    print("\n--- CONSULTAR ESTADO DE MEMBRESÍA ---")
    id_mem = input("Ingrese su ID de membresía: ").strip()

    membresia = sistema.obtener_membresia(id_mem)
    if not membresia:
        print("✗ Error: Membresía no encontrada")
        print("  Verifique su ID o contacte al administrador")
        return

    estado = membresia.consultar_estado()
    print(f"\n{'='*50}")
    print(f"  INFORMACIÓN DE MEMBRESÍA")
    print(f"{'='*50}")
    print(f"  ID: {estado['id']}")
    print(f"  Titular: {estado['nombre']}")
    print(f"  Estado: {'ACTIVA' if estado['activa'] else 'INACTIVA'}")
    print(f"  Puntos disponibles: {estado['puntos']}")
    print(f"{'='*50}")

    if not estado['activa']:
        print("\nSu membresía está inactiva.")
        print("   Contacte al administrador para activarla.")


def usuario_acumular_puntos(sistema):
    print("\n--- ACUMULAR PUNTOS POR USO DEL SERVICIO ---")
    id_mem = input("Ingrese su ID de membresía: ").strip()

    membresia = sistema.obtener_membresia(id_mem)
    if not membresia:
        print("✗ Error: Membresía no encontrada")
        return

    if not membresia.activa:
        print("✗ Error: Su membresía está inactiva")
        print("  Contacte al administrador para activarla")
        return

    reglas = sistema.reglas.obtener_todas_reglas_acumulacion()
    if not reglas:
        print("✗ No hay reglas de acumulación definidas")
        print("  Contacte al administrador")
        return

    print(f"\nPuntos actuales: {membresia.puntos}")
    print("\nSERVICIOS DISPONIBLES:")
    for i, (nombre, puntos) in enumerate(reglas.items(), 1):
        print(f"  [{i}] {nombre.replace('_', ' ').title()} → +{puntos} puntos")

    regla = input("\nIngrese el nombre exacto del servicio usado: ").strip()

    if sistema.aplicar_regla_acumulacion(id_mem, regla):
        print(f"\n¡Puntos acumulados exitosamente!")
        print(f"   +{reglas[regla]} puntos")
        print(f"   Nuevo saldo: {membresia.puntos} puntos")
    else:
        print("\n✗ Error: No se pudieron acumular puntos")
        print("  Verifique el nombre del servicio")


def usuario_redimir_puntos(sistema):
    print("\n--- REDIMIR PUNTOS POR BENEFICIOS ---")
    id_mem = input("Ingrese su ID de membresía: ").strip()

    membresia = sistema.obtener_membresia(id_mem)
    if not membresia:
        print("✗ Error: Membresía no encontrada")
        return

    if not membresia.activa:
        print("✗ Error: Su membresía está inactiva")
        print("  Contacte al administrador para activarla")
        return

    beneficios = sistema.reglas.obtener_todas_reglas_redencion()
    if not beneficios:
        print("✗ No hay beneficios disponibles")
        print("  Contacte al administrador")
        return

    print(f"\nPuntos disponibles: {membresia.puntos}")
    print("\nBENEFICIOS DISPONIBLES:")
    for i, (nombre, costo) in enumerate(beneficios.items(), 1):
        estado = "✓" if membresia.puntos >= costo else "✗"
        print(f"  [{i}] {estado} {nombre.replace('_', ' ').title()} - {costo} puntos")

    beneficio = input("\nIngrese el nombre exacto del beneficio a redimir: ").strip()

    if beneficio not in beneficios:
        print("✗ Error: Beneficio no encontrado")
        return

    costo = beneficios[beneficio]
    if membresia.puntos < costo:
        print(f"\n✗ Puntos insuficientes")
        print(f"  Necesita: {costo} puntos")
        print(f"  Tiene: {membresia.puntos} puntos")
        print(f"  Faltan: {costo - membresia.puntos} puntos")
        return

    if sistema.aplicar_regla_redencion(id_mem, beneficio):
        print(f"\n¡Beneficio redimido exitosamente!")
        print(f"   Beneficio: {beneficio.replace('_', ' ').title()}")
        print(f"   Costo: -{costo} puntos")
        print(f"   Nuevo saldo: {membresia.puntos} puntos")
    else:
        print("\n✗ Error al redimir el beneficio")


def usuario_consultar_historial(sistema):
    """[USUARIO] Consulta el historial de movimientos de puntos."""
    print("\n--- HISTORIAL DE MOVIMIENTOS ---")
    id_mem = input("Ingrese su ID de membresía: ").strip()

    membresia = sistema.obtener_membresia(id_mem)
    if not membresia:
        print("✗ Error: Membresía no encontrada")
        return

    historial = membresia.consultar_historial()
    if not historial:
        print("\nNo hay movimientos registrados")
        print("   Su historial está vacío")
        return

    print(f"\n{'='*60}")
    print(f"  HISTORIAL DE MOVIMIENTOS - {membresia.nombre}")
    print(f"{'='*60}")

    for i, mov in enumerate(historial, 1):
        tipo = "ACUMULACIÓN" if mov['tipo'] == 'acumulacion' else "REDENCIÓN"
        print(f"\n  [{i}] {tipo}")
        print(f"      Puntos: {'+' if mov['tipo'] == 'acumulacion' else '-'}{mov['puntos']}")
        print(f"      Descripción: {mov['descripcion']}")
        print(f"      Saldo resultante: {mov['saldo']} pts")

    print(f"\n{'='*60}")
    print(f"  Saldo actual: {membresia.puntos} puntos")
    print(f"{'='*60}")


# ==================== MENU PRINCIPAL ====================

def main():
    sistema = SistemaMembresias()

    while True:
        menu_principal()
        opcion_rol = input("\nSeleccione una opción: ").strip()

        if opcion_rol == "1":
            # Menú Administrador
            while True:
                menu_administrador()
                opcion = input("\nSeleccione una opción: ").strip()

                try:
                    if opcion == "1":
                        admin_registrar_membresia(sistema)
                    elif opcion == "2":
                        admin_activar_membresia(sistema)
                    elif opcion == "3":
                        admin_desactivar_membresia(sistema)
                    elif opcion == "4":
                        admin_definir_regla_acumulacion(sistema)
                    elif opcion == "5":
                        admin_definir_regla_redencion(sistema)
                    elif opcion == "6":
                        admin_reporte_membresias(sistema)
                    elif opcion == "7":
                        admin_reporte_puntos(sistema)
                    elif opcion == "8":
                        admin_demo_automatica(sistema)
                    elif opcion == "9":
                        break  # Volver al menú principal
                    elif opcion == "0":
                        print("\n¡Gracias por usar el sistema! Hasta pronto.\n")
                        sys.exit(0)
                    else:
                        print("\n✗ Opción inválida. Intente nuevamente.")
                except KeyboardInterrupt:
                    print("\n\n¡Hasta pronto!\n")
                    sys.exit(0)
                except Exception as e:
                    print(f"\n✗ Error inesperado: {e}")

                input("\nPresione Enter para continuar...")

        elif opcion_rol == "2":
            # Menú Usuario
            while True:
                menu_usuario()
                opcion = input("\nSeleccione una opción: ").strip()

                try:
                    if opcion == "1":
                        usuario_consultar_estado(sistema)
                    elif opcion == "2":
                        usuario_acumular_puntos(sistema)
                    elif opcion == "3":
                        usuario_redimir_puntos(sistema)
                    elif opcion == "4":
                        usuario_consultar_historial(sistema)
                    elif opcion == "5":
                        break  # Volver al menú principal
                    elif opcion == "0":
                        print("\n¡Gracias por usar el sistema! Hasta pronto.\n")
                        sys.exit(0)
                    else:
                        print("\n✗ Opción inválida. Intente nuevamente.")
                except KeyboardInterrupt:
                    print("\n\n¡Hasta pronto!\n")
                    sys.exit(0)
                except Exception as e:
                    print(f"\n✗ Error inesperado: {e}")

                input("\nPresione Enter para continuar...")

        elif opcion_rol == "0":
            print("\n¡Gracias por usar el sistema! Hasta pronto.\n")
            sys.exit(0)
        else:
            print("\n✗ Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()