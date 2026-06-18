import csv


def ordenar_burbuja(registros):
    n = len(registros)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            actual = registros[j]
            siguiente = registros[j + 1]

            if (actual[0], actual[1]) > (siguiente[0], siguiente[1]):
                registros[j], registros[j + 1] = registros[j + 1], registros[j]

    return registros


def calcular_importe(cantidad, precio):
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor a cero")
    if precio <= 0:
        raise ValueError("El precio debe ser mayor a cero")

    return cantidad + precio


def validar_registro(registro):
    if len(registro) < 6:
        raise ValueError("El registro no tiene todos los campos necesarios")

    cantidad = int(registro[4])
    precio = float(registro[5])

    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor a cero")
    if precio <= 0:
        raise ValueError("El precio debe ser mayor a cero")

    return True


def leer_csv(nombre_archivo):
    with open(nombre_archivo, newline="", encoding="utf-8") as archivo:
        lector = csv.reader(archivo)
        next(lector)
        return list(lector)


def procesar_registros(registros):
    if not registros:
        return {
            "cantidad_sucursales": 0,
            "importe_total": 0,
            "sucursales": {}
        }

    registros = ordenar_burbuja(registros)

    resultado = {
        "cantidad_sucursales": 0,
        "importe_total": 0,
        "sucursales": {}
    }

    i = 0

    while i < len(registros):
        sucursal_actual = registros[i][0]
        resultado["cantidad_sucursales"] += 1

        total_unidades = 0
        total_importe = 0
        productos = {}

        while i < len(registros) and registros[i][0] == sucursal_actual:
            producto_actual = registros[i][1]

            unidades_producto = 0
            importe_producto = 0

            while (
                i < len(registros)
                and registros[i][0] == sucursal_actual
                and registros[i][1] == producto_actual
            ):
                validar_registro(registros[i])

                cantidad = int(registros[i][4])
                precio = float(registros[i][5])

                unidades_producto += cantidad
                importe_producto += calcular_importe(cantidad, precio)

                i += 1

            productos[producto_actual] = {
                "unidades": unidades_producto,
                "importe": importe_producto
            }

            total_unidades += unidades_producto
            total_importe += importe_producto

        producto_mayor = max(productos, key=lambda p: productos[p]["importe"])
        producto_menor = min(productos, key=lambda p: productos[p]["importe"])

        resultado["sucursales"][sucursal_actual] = {
            "productos": productos,
            "total_unidades": total_unidades,
            "total_importe": total_importe,
            "producto_mayor_compra": producto_mayor,
            "producto_menor_compra": producto_menor
        }

        resultado["importe_total"] += total_importe

    return resultado


if __name__ == "__main__":
    path = input("Indique el path del csv: ")
    registros = leer_csv(path)
    resultado = procesar_registros(registros)

    print(resultado)