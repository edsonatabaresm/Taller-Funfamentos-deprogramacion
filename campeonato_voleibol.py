# PROYECTO FINAL 4 — CAMPEONATO DE VOLEIBOL
# Versión 1: Menú principal, registro y consulta de equipos

equipos = []
partidos = []


def leer_entero(mensaje):
    while True:
        dato = input(mensaje).strip()
        try:
            return int(dato)
        except ValueError:
            print("Error: debe ingresar un número entero válido.")


def leer_decimal_no_negativo(mensaje):
    while True:
        dato = input(mensaje).strip().replace(",", ".")
        try:
            valor = float(dato)
            if valor < 0:
                print("Error: la cuota no puede ser negativa.")
            else:
                return valor
        except ValueError:
            print("Error: debe ingresar un número decimal válido (ej: 0 o 50.5).")


def existe_equipo(nombre):
    nombre_limpio = nombre.strip().lower()
    for equipo in equipos:
        if equipo["nombre"].lower() == nombre_limpio:
            return True
    return False


def registrar_equipo():
    print("\n--- REGISTRAR EQUIPO ---")
    nombre = input("Nombre del equipo: ").strip()
    if nombre == "":
        print("Error: el nombre del equipo no puede estar vacío.")
        return
    if existe_equipo(nombre):
        print("Error: ya existe un equipo con ese nombre.")
        return

    cuota = leer_decimal_no_negativo("Cuota de inscripción (puede ser 0): ")
    nuevo_equipo = {
        "nombre": nombre,
        "cuota": cuota
    }
    equipos.append(nuevo_equipo)
    print(f"Equipo '{nombre}' registrado con cuota ${cuota:.2f}.")


def consultar_equipos():
    print("\n--- EQUIPOS REGISTRADOS ---")
    if len(equipos) == 0:
        print("No hay equipos registrados todavía.")
        return

    for i in range(len(equipos)):
        eq = equipos[i]
        print(f"{i + 1}. {eq['nombre']} - Cuota: ${eq['cuota']:.2f}")


def mostrar_menu():
    print("\n=========================================")
    print("       CAMPEONATO DE VOLEIBOL")
    print("=========================================")
    print("1. Registrar equipo")
    print("2. Consultar equipos")
    print("0. Salir")
    print("=========================================")


def main():
    opcion = -1
    while opcion != 0:
        mostrar_menu()
        opcion = leer_entero("Seleccione una opción: ")

        if opcion == 1:
            registrar_equipo()
        elif opcion == 2:
            consultar_equipos()
        elif opcion == 0:
            print("Saliendo del sistema. ¡Hasta luego!")
        else:
            print("Opción no válida. Intente de nuevo.")


main()
