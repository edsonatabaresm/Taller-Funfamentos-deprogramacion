# PROYECTO FINAL 4 — CAMPEONATO DE VOLEIBOL
# Versión 2: Programación de partidos, resultados en sets y modificación de nombres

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


def programar_partido():
    print("\n--- PROGRAMAR PARTIDO ---")
    if len(equipos) < 2:
        print("Se necesitan al menos 2 equipos registrados para programar un partido.")
        return

    consultar_equipos()
    num1 = leer_entero("Número del primer equipo: ")
    num2 = leer_entero("Número del segundo equipo: ")

    if num1 < 1 or num1 > len(equipos) or num2 < 1 or num2 > len(equipos):
        print("Error: número de equipo fuera de rango.")
        return

    if num1 == num2:
        print("Error: un equipo no puede jugar contra sí mismo.")
        return

    nombre1 = equipos[num1 - 1]["nombre"]
    nombre2 = equipos[num2 - 1]["nombre"]

    nuevo_partido = {
        "equipo1": nombre1,
        "equipo2": nombre2,
        "sets1": 0,
        "sets2": 0,
        "finalizado": False
    }
    partidos.append(nuevo_partido)
    print(f"Partido #{len(partidos)} programado: {nombre1} vs {nombre2} (Pendiente).")


def consultar_partidos():
    print("\n--- PARTIDOS PENDIENTES ---")
    hay_pendientes = False
    for i in range(len(partidos)):
        p = partidos[i]
        if not p["finalizado"]:
            print(f"Partido #{i + 1}: {p['equipo1']} vs {p['equipo2']}")
            hay_pendientes = True
    if not hay_pendientes:
        print("No hay partidos pendientes.")

    print("\n--- PARTIDOS FINALIZADOS ---")
    hay_finalizados = False
    for i in range(len(partidos)):
        p = partidos[i]
        if p["finalizado"]:
            print(f"Partido #{i + 1}: {p['equipo1']} {p['sets1']} - {p['sets2']} {p['equipo2']}")
            hay_finalizados = True
    if not hay_finalizados:
        print("No hay partidos finalizados.")


def es_resultado_valido(s1, s2):
    resultados_validos = [
        (3, 0), (3, 1), (3, 2),
        (0, 3), (1, 3), (2, 3)
    ]
    return (s1, s2) in resultados_validos


def registrar_resultado():
    print("\n--- REGISTRAR RESULTADO DE PARTIDO ---")
    pendientes_indices = []
    for i in range(len(partidos)):
        if not partidos[i]["finalizado"]:
            pendientes_indices.append(i)

    if len(pendientes_indices) == 0:
        print("No hay partidos pendientes por registrar.")
        return

    print("Partidos pendientes:")
    for idx in pendientes_indices:
        p = partidos[idx]
        print(f"Partido #{idx + 1}: {p['equipo1']} vs {p['equipo2']}")

    numero = leer_entero("Ingrese el número (#) del partido: ")
    if numero < 1 or numero > len(partidos):
        print("Error: número de partido no válido.")
        return

    partido = partidos[numero - 1]
    if partido["finalizado"]:
        print("Error: este partido ya tiene resultado registrado. No se puede repetir resultado.")
        return

    print(f"Partido seleccionado: {partido['equipo1']} vs {partido['equipo2']}")
    print("Resultados válidos: 3-0, 3-1, 3-2 o sus inversos (0-3, 1-3, 2-3).")
    s1 = leer_entero(f"Sets ganados por {partido['equipo1']}: ")
    s2 = leer_entero(f"Sets ganados por {partido['equipo2']}: ")

    if not es_resultado_valido(s1, s2):
        print("Error: resultado inválido. Debe ser 3-0, 3-1, 3-2, 0-3, 1-3 o 2-3.")
        return

    partido["sets1"] = s1
    partido["sets2"] = s2
    partido["finalizado"] = True
    print(f"Resultado guardado: {partido['equipo1']} {s1} - {s2} {partido['equipo2']}.")


def modificar_nombre_equipo():
    print("\n--- MODIFICAR NOMBRE DE EQUIPO ---")
    if len(equipos) == 0:
        print("No hay equipos registrados.")
        return

    consultar_equipos()
    numero = leer_entero("Número del equipo a modificar: ")
    if numero < 1 or numero > len(equipos):
        print("Error: número de equipo fuera de rango.")
        return

    nombre_anterior = equipos[numero - 1]["nombre"]
    nuevo_nombre = input("Nuevo nombre del equipo: ").strip()

    if nuevo_nombre == "":
        print("Error: el nuevo nombre no puede estar vacío.")
        return
    if existe_equipo(nuevo_nombre) and nuevo_nombre.lower() != nombre_anterior.lower():
        print("Error: ya existe otro equipo con ese nombre.")
        return

    print("\n--- CAMBIO EN EQUIPO ---")
    print(f"Antes  : {nombre_anterior}")
    equipos[numero - 1]["nombre"] = nuevo_nombre
    print(f"Después: {nuevo_nombre}")

    print("\n--- CAMBIO EN PARTIDOS ---")
    hubo_cambios = False
    for i in range(len(partidos)):
        p = partidos[i]
        if p["equipo1"] == nombre_anterior or p["equipo2"] == nombre_anterior:
            hubo_cambios = True
            estado = f"{p['sets1']} - {p['sets2']}" if p["finalizado"] else "Pendiente"
            antes_texto = f"Partido #{i + 1}: {p['equipo1']} vs {p['equipo2']} ({estado})"

            if p["equipo1"] == nombre_anterior:
                p["equipo1"] = nuevo_nombre
            if p["equipo2"] == nombre_anterior:
                p["equipo2"] = nuevo_nombre

            despues_texto = f"Partido #{i + 1}: {p['equipo1']} vs {p['equipo2']} ({estado})"
            print(f"Antes  : {antes_texto}")
            print(f"Después: {despues_texto}")

    if not hubo_cambios:
        print("Este equipo no tenía partidos registrados.")


def mostrar_menu():
    print("\n=========================================")
    print("       CAMPEONATO DE VOLEIBOL")
    print("=========================================")
    print("1. Registrar equipo")
    print("2. Consultar equipos")
    print("3. Programar partido")
    print("4. Consultar partidos (pendientes y finalizados)")
    print("5. Registrar resultado de partido")
    print("6. Modificar nombre de equipo")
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
        elif opcion == 3:
            programar_partido()
        elif opcion == 4:
            consultar_partidos()
        elif opcion == 5:
            registrar_resultado()
        elif opcion == 6:
            modificar_nombre_equipo()
        elif opcion == 0:
            print("Saliendo del sistema. ¡Hasta luego!")
        else:
            print("Opción no válida. Intente de nuevo.")


main()
