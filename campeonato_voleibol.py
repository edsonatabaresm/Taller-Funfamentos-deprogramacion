# PROYECTO FINAL 4 — CAMPEONATO DE VOLEIBOL
# Versión 3: Tabla de posiciones, resumen del campeonato y validaciones completas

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


def buscar_fila_equipo(tabla, nombre):
    for fila in tabla:
        if fila["nombre"] == nombre:
            return fila
    return None


def calcular_estadisticas():
    tabla = []
    for eq in equipos:
        tabla.append({
            "nombre": eq["nombre"],
            "pj": 0,
            "pg": 0,
            "pp": 0,
            "puntos": 0,
            "porcentaje": 0.0
        })

    for p in partidos:
        if not p["finalizado"]:
            continue

        fila1 = buscar_fila_equipo(tabla, p["equipo1"])
        fila2 = buscar_fila_equipo(tabla, p["equipo2"])
        if fila1 is None or fila2 is None:
            continue

        s1 = p["sets1"]
        s2 = p["sets2"]

        fila1["pj"] += 1
        fila2["pj"] += 1

        if s1 > s2:
            fila1["pg"] += 1
            fila2["pp"] += 1
            if s2 == 2:
                fila1["puntos"] += 2
                fila2["puntos"] += 1
            else:
                fila1["puntos"] += 3
        else:
            fila2["pg"] += 1
            fila1["pp"] += 1
            if s1 == 2:
                fila2["puntos"] += 2
                fila1["puntos"] += 1
            else:
                fila2["puntos"] += 3

    for fila in tabla:
        if fila["pj"] > 0:
            fila["porcentaje"] = (fila["pg"] / fila["pj"]) * 100
        else:
            fila["porcentaje"] = 0.0

    # Ordenar de mayor a menor por puntos, luego por partidos ganados
    n = len(tabla)
    for i in range(n):
        for j in range(0, n - i - 1):
            actual = tabla[j]
            siguiente = tabla[j + 1]
            debe_cambiar = False
            if siguiente["puntos"] > actual["puntos"]:
                debe_cambiar = True
            elif siguiente["puntos"] == actual["puntos"] and siguiente["pg"] > actual["pg"]:
                debe_cambiar = True

            if debe_cambiar:
                tabla[j] = siguiente
                tabla[j + 1] = actual

    return tabla


def mostrar_tabla():
    print("\n--- TABLA DE POSICIONES ---")
    if len(equipos) == 0:
        print("No hay equipos registrados todavía.")
        return

    tabla = calcular_estadisticas()
    print(f"{'Equipo':<20} {'PJ':>4} {'PG':>4} {'PP':>4} {'Pts':>5} {'% Vic':>8}")
    print("-" * 50)
    for fila in tabla:
        print(
            f"{fila['nombre']:<20} "
            f"{fila['pj']:>4} "
            f"{fila['pg']:>4} "
            f"{fila['pp']:>4} "
            f"{fila['puntos']:>5} "
            f"{fila['porcentaje']:>7.1f}%"
        )


def mostrar_resumen():
    print("\n--- RESUMEN DEL CAMPEONATO ---")
    pendientes = 0
    finalizados = 0
    for p in partidos:
        if p["finalizado"]:
            finalizados += 1
        else:
            pendientes += 1

    total_recaudado = 0.0
    for eq in equipos:
        total_recaudado += eq["cuota"]

    print(f"Partidos pendientes : {pendientes}")
    print(f"Partidos finalizados: {finalizados}")
    print(f"Total recaudado     : ${total_recaudado:.2f}")

    if len(equipos) == 0 or finalizados == 0:
        print("Líderes             : Aún no hay partidos finalizados.")
        return

    tabla = calcular_estadisticas()
    mayor_puntaje = tabla[0]["puntos"]
    lideres = []
    for fila in tabla:
        if fila["puntos"] == mayor_puntaje:
            lideres.append(f"{fila['nombre']} ({fila['puntos']} pts)")

    print("Líderes             : " + ", ".join(lideres))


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
    print("7. Generar tabla de posiciones")
    print("8. Ver resumen del campeonato")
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
        elif opcion == 7:
            mostrar_tabla()
        elif opcion == 8:
            mostrar_resumen()
        elif opcion == 0:
            print("Saliendo del sistema. ¡Hasta luego!")
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()
