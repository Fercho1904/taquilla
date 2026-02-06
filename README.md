# taquilla

Mini proyecto de boletería para gestionar eventos, venta de entradas y métricas básicas.

## Qué incluye ahora

- Creación de eventos con nombre, capacidad y precio.
- Venta de entradas con validaciones de stock y cantidad.
- Resumen de recaudación y disponibilidad por evento.
- Suite de pruebas con `pytest` para validar los casos principales.

## Estructura

- `taquilla/core.py`: dominio principal (`Evento`, `Taquilla`, errores de negocio).
- `tests/test_core.py`: pruebas unitarias.

## Ejemplo rápido

```python
from taquilla import Taquilla

sistema = Taquilla()
sistema.crear_evento("Concierto Primavera", capacidad_total=100, precio_unitario=75)
total = sistema.vender("Concierto Primavera", 2)

print(total)  # 150.0
print(sistema.resumen())
```

## Ejecutar pruebas

```bash
python -m pytest
```
