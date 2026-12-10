# PROYECTO FINAL 4 - CAMPEONATO DE VOLEIBOL

equipos = []
partidos = []


def registrar_equipo():
    print()
    print("--- REGISTRAR EQUIPO ---")
    nombre = input("Nombre del equipo: ")
    if nombre == "":
        print("El nombre no puede estar vacio.")
        return

    for eq in equipos:
        if eq["nombre"].lower() == nombre.lower():
            print("Ese equipo ya existe.")
            return

    cuota = float(input("Cuota de inscripcion (puede ser 0): "))
    if cuota < 0:
        print("La cuota no puede ser negativa.")
        return

    equipos.append({"nombre": nombre, "cuota": cuota})
    print("Equipo registrado:", nombre, "- Cuota:", cuota)


def consultar_equipos():
    print()
    print("--- EQUIPOS REGISTRADOS ---")
    if len(equipos) == 0:
        print("No hay equipos registrados.")
        return

    i = 1
    for eq in equipos:
        print(i, "-", eq["nombre"], "| Cuota:", eq["cuota"])
        i = i + 1


def programar_partido():
    print()
    print("--- PROGRAMAR PARTIDO ---")
    if len(equipos) < 2:
        print("Se necesitan al menos 2 equipos.")
        return

    consultar_equipos()
    n1 = int(input("Numero del primer equipo: "))
    n2 = int(input("Numero del segundo equipo: "))

    if n1 < 1 or n1 > len(equipos) or n2 < 1 or n2 > len(equipos):
        print("Numero de equipo no valido.")
        return

    if n1 == n2:
        print("Un equipo no puede jugar contra si mismo.")
        return

    eq1 = equipos[n1 - 1]["nombre"]
    eq2 = equipos[n2 - 1]["nombre"]
    partidos.append({
        "equipo1": eq1,
        "equipo2": eq2,
        "sets1": 0,
        "sets2": 0,
        "finalizado": False
    })
    print("Partido programado:", eq1, "vs", eq2)


def consultar_partidos():
    print()
    print("--- PARTIDOS PENDIENTES ---")
    pendientes = 0
    for i in range(len(partidos)):
        p = partidos[i]
        if p["finalizado"] == False:
            print("Partido", i + 1, ":", p["equipo1"], "vs", p["equipo2"])
            pendientes = pendientes + 1
    if pendientes == 0:
        print("No hay partidos pendientes.")

    print()
    print("--- PARTIDOS FINALIZADOS ---")
    finalizados = 0
    for i in range(len(partidos)):
        p = partidos[i]
        if p["finalizado"] == True:
            print("Partido", i + 1, ":", p["equipo1"], p["sets1"], "-", p["sets2"], p["equipo2"])
            finalizados = finalizados + 1
    if finalizados == 0:
        print("No hay partidos finalizados.")


def registrar_resultado():
    print()
    print("--- REGISTRAR RESULTADO ---")
    hay_pendientes = False
    for i in range(len(partidos)):
        if partidos[i]["finalizado"] == False:
            print("Partido", i + 1, ":", partidos[i]["equipo1"], "vs", partidos[i]["equipo2"])
            hay_pendientes = True

    if hay_pendientes == False:
        print("No hay partidos pendientes.")
        return

    num = int(input("Numero del partido: "))
    if num < 1 or num > len(partidos):
        print("Numero de partido no valido.")
        return

    p = partidos[num - 1]
    if p["finalizado"] == True:
        print("Ese partido ya tiene resultado. No se puede repetir.")
        return

    print("Resultados validos: 3-0, 3-1, 3-2, 0-3, 1-3, 2-3")
    s1 = int(input("Sets de " + p["equipo1"] + ": "))
    s2 = int(input("Sets de " + p["equipo2"] + ": "))

    valido = False
    if s1 == 3 and (s2 == 0 or s2 == 1 or s2 == 2):
        valido = True
    elif s2 == 3 and (s1 == 0 or s1 == 1 or s1 == 2):
        valido = True

    if valido == False:
        print("Resultado invalido.")
        return

    p["sets1"] = s1
    p["sets2"] = s2
    p["finalizado"] = True
    print("Resultado guardado:", p["equipo1"], s1, "-", s2, p["equipo2"])


def modificar_nombre():
    print()
    print("--- MODIFICAR NOMBRE DE EQUIPO ---")
    if len(equipos) == 0:
        print("No hay equipos registrados.")
        return

    consultar_equipos()
    num = int(input("Numero del equipo a modificar: "))
    if num < 1 or num > len(equipos):
        print("Numero de equipo no valido.")
        return

    anterior = equipos[num - 1]["nombre"]
    nuevo = input("Nuevo nombre: ")
    if nuevo == "":
        print("El nombre no puede estar vacio.")
        return

    for eq in equipos:
        if eq["nombre"].lower() == nuevo.lower() and eq["nombre"] != anterior:
            print("Ya existe otro equipo con ese nombre.")
            return

    print("Equipo antes:", anterior)
    equipos[num - 1]["nombre"] = nuevo
    print("Equipo despues:", nuevo)

    for i in range(len(partidos)):
        p = partidos[i]
        if p["equipo1"] == anterior or p["equipo2"] == anterior:
            print("Partido", i + 1, "antes:", p["equipo1"], "vs", p["equipo2"])
            if p["equipo1"] == anterior:
                p["equipo1"] = nuevo
            if p["equipo2"] == anterior:
                p["equipo2"] = nuevo
            print("Partido", i + 1, "despues:", p["equipo1"], "vs", p["equipo2"])


def calcular_tabla():
    tabla = []
    for eq in equipos:
        nombre = eq["nombre"]
        pj = 0
        pg = 0
        pp = 0
        puntos = 0

        for p in partidos:
            if p["finalizado"] == True:
                if p["equipo1"] == nombre:
                    pj = pj + 1
                    if p["sets1"] > p["sets2"]:
                        pg = pg + 1
                        if p["sets2"] == 2:
                            puntos = puntos + 2
                        else:
                            puntos = puntos + 3
                    else:
                        pp = pp + 1
                        if p["sets1"] == 2:
                            puntos = puntos + 1
                elif p["equipo2"] == nombre:
                    pj = pj + 1
                    if p["sets2"] > p["sets1"]:
                        pg = pg + 1
                        if p["sets1"] == 2:
                            puntos = puntos + 2
                        else:
                            puntos = puntos + 3
                    else:
                        pp = pp + 1
                        if p["sets2"] == 2:
                            puntos = puntos + 1

        if pj > 0:
            porcentaje = (pg / pj) * 100
        else:
            porcentaje = 0.0

        tabla.append({
            "nombre": nombre,
            "pj": pj,
            "pg": pg,
            "pp": pp,
            "puntos": puntos,
            "porcentaje": porcentaje
        })

    # Ordenar de mayor a menor por puntos
    for i in range(len(tabla)):
        for j in range(len(tabla) - 1):
            if tabla[j + 1]["puntos"] > tabla[j]["puntos"]:
                temp = tabla[j]
                tabla[j] = tabla[j + 1]
                tabla[j + 1] = temp

    return tabla


def mostrar_tabla():
    print()
    print("--- TABLA DE POSICIONES ---")
    if len(equipos) == 0:
        print("No hay equipos registrados.")
        return

    tabla = calcular_tabla()
    print("Equipo | PJ | PG | PP | Puntos | % Victorias")
    for fila in tabla:
        print(
            fila["nombre"], "|",
            fila["pj"], "|",
            fila["pg"], "|",
            fila["pp"], "|",
            fila["puntos"], "|",
            fila["porcentaje"], "%"
        )


def mostrar_resumen():
    print()
    print("--- RESUMEN DEL CAMPEONATO ---")
    pendientes = 0
    finalizados = 0
    for p in partidos:
        if p["finalizado"] == True:
            finalizados = finalizados + 1
        else:
            pendientes = pendientes + 1

    total = 0.0
    for eq in equipos:
        total = total + eq["cuota"]

    print("Partidos pendientes:", pendientes)
    print("Partidos finalizados:", finalizados)
    print("Total recaudado:", total)

    if len(equipos) == 0 or finalizados == 0:
        print("Lideres: Aun no hay partidos finalizados.")
        return

    tabla = calcular_tabla()
    max_puntos = tabla[0]["puntos"]
    print("Lideres:")
    for fila in tabla:
        if fila["puntos"] == max_puntos:
            print("-", fila["nombre"], "con", fila["puntos"], "puntos")


def menu():
    opcion = -1
    while opcion != 0:
        print()
        print("=== CAMPEONATO DE VOLEIBOL ===")
        print("1. Registrar equipo")
        print("2. Consultar equipos")
        print("3. Programar partido")
        print("4. Consultar partidos")
        print("5. Registrar resultado")
        print("6. Modificar nombre de equipo")
        print("7. Tabla de posiciones")
        print("8. Resumen del campeonato")
        print("0. Salir")
        opcion = int(input("Elige una opcion: "))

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
            modificar_nombre()
        elif opcion == 7:
            mostrar_tabla()
        elif opcion == 8:
            mostrar_resumen()
        elif opcion == 0:
            print("Hasta luego.")
        else:
            print("Opcion no valida.")


menu()
