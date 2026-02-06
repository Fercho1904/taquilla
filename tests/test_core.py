import pytest

from taquilla import InvalidQuantityError, SoldOutError, Taquilla, TaquillaError


def test_crear_evento_y_vender_entradas():
    sistema = Taquilla()
    sistema.crear_evento("Rock en Lima", capacidad_total=10, precio_unitario=50)

    total = sistema.vender("rock en lima", 3)

    assert total == 150
    evento = sistema.obtener_evento("Rock en Lima")
    assert evento.entradas_disponibles == 7


def test_no_permite_vender_mas_de_lo_disponible():
    sistema = Taquilla()
    sistema.crear_evento("Teatro Central", capacidad_total=5, precio_unitario=30)

    with pytest.raises(SoldOutError):
        sistema.vender("Teatro Central", 6)


def test_no_permite_eventos_duplicados():
    sistema = Taquilla()
    sistema.crear_evento("Festival Jazz", capacidad_total=100, precio_unitario=80)

    with pytest.raises(TaquillaError):
        sistema.crear_evento("festival jazz", capacidad_total=50, precio_unitario=25)


def test_valida_cantidad_invalida():
    sistema = Taquilla()
    sistema.crear_evento("Obra Infantil", capacidad_total=30, precio_unitario=20)

    with pytest.raises(InvalidQuantityError):
        sistema.vender("Obra Infantil", 0)


def test_resumen_devuelve_metricas_clave():
    sistema = Taquilla()
    sistema.crear_evento("Concierto A", capacidad_total=20, precio_unitario=45)
    sistema.crear_evento("Concierto B", capacidad_total=10, precio_unitario=70)
    sistema.vender("Concierto A", 5)

    resumen = sistema.resumen()

    assert resumen == [
        {
            "evento": "Concierto A",
            "capacidad_total": 20,
            "vendidas": 5,
            "disponibles": 15,
            "precio": 45,
            "recaudado": 225,
        },
        {
            "evento": "Concierto B",
            "capacidad_total": 10,
            "vendidas": 0,
            "disponibles": 10,
            "precio": 70,
            "recaudado": 0,
        },
    ]
