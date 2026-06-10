import pytest
from procesamiento_compras import (
    ordenar_burbuja,
    calcular_importe,
    validar_registro,
    procesar_registros
)


def test_ordenar_burbuja():
    registros = [
        ["Sucursal B", "Arroz", "x", "x", "2", "100"],
        ["Sucursal A", "Yerba", "x", "x", "1", "500"],
        ["Sucursal A", "Azúcar", "x", "x", "3", "200"],
    ]

    resultado = ordenar_burbuja(registros)

    assert resultado[0][0] == "Sucursal A"
    assert resultado[0][1] == "Azúcar"


def test_calcular_importe():
    assert calcular_importe(3, 100) == 300


def test_calcular_importe_cantidad_invalida():
    with pytest.raises(ValueError):
        calcular_importe(0, 100)


def test_calcular_importe_precio_invalido():
    with pytest.raises(ValueError):
        calcular_importe(2, -50)


def test_validar_registro_correcto():
    registro = ["Sucursal A", "Yerba", "x", "x", "2", "1500"]

    assert validar_registro(registro) is True


def test_procesar_registros_importe_total():
    registros = [
        ["Sucursal A", "Yerba", "x", "x", "2", "1000"],
        ["Sucursal A", "Azúcar", "x", "x", "5", "500"],
    ]

    resultado = procesar_registros(registros)

    assert resultado["importe_total"] == 4500


def test_procesar_registros_producto_mayor_compra():
    registros = [
        ["Sucursal A", "Yerba", "x", "x", "3", "1000"],
        ["Sucursal A", "Azúcar", "x", "x", "2", "500"],
    ]

    resultado = procesar_registros(registros)

    assert resultado["sucursales"]["Sucursal A"]["producto_mayor_compra"] == "Yerba"