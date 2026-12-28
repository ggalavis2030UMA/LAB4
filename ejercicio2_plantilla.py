# SECCIÓN A: clasificación y visualización

def clasificar_existencia(cantidad):
    if cantidad == 0:
        return "Sin stock"
    if cantidad <= 4:
        return "Crítico"
    if cantidad <= 9:
        return "Bajo"
    return "Óptimo"


def mostrar_inventario(existencias):
    print("\n--- INVENTARIO ---")

    for indice, cantidad in enumerate(existencias, start=1):
        clasificacion = clasificar_existencia(cantidad)
        print(f"Producto {indice}: {cantidad} unidades - {clasificacion}")


# SECCIÓN B: validación de entradas

def pedir_entero_en_rango(mensaje, minimo, maximo):
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("Error: debes escribir un número entero.")
            continue

        if minimo <= valor <= maximo:
            return valor

        print(f"Error: el valor debe estar entre {minimo} y {maximo}.")


# SECCIÓN C: operaciones de inventario

def retirar_unidades(disponible, cantidad):
    if cantidad > disponible:
        print("No hay unidades suficientes.")
        return disponible
    return disponible - cantidad


def reponer_unidades(disponible, cantidad):
    return disponible + cantidad


# SECCIÓN D: programa principal

existencias = [8, 0, 4]

while True:
    print("\n--- MENÚ ---")
    print("1. Mostrar inventario")
    print("2. Retirar unidades")
    print("3. Reponer unidades")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    match opcion:
        case "1":
            mostrar_inventario(existencias)

        case "2" | "3":
            numero_producto = pedir_entero_en_rango(
                f"Número de producto (1 a {len(existencias)}): ",
                1,
                len(existencias)
            )

            cantidad = pedir_entero_en_rango(
                "Cantidad de unidades (1 a 20): ",
                1,
                20
            )

            indice = numero_producto - 1

            if opcion == "2":
                existencias[indice] = retirar_unidades(
                    existencias[indice],
                    cantidad
                )
            else:
                existencias[indice] = reponer_unidades(
                    existencias[indice],
                    cantidad
                )

            print(f"Existencia actual: {existencias[indice]}")

        case "4":
            print("Programa finalizado.")
            break

        case _:
            print("Error: selecciona una opción entre 1 y 4.")