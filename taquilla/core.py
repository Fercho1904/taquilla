from __future__ import annotations

from dataclasses import dataclass, field


class TaquillaError(Exception):
    """Base exception for ticket office domain errors."""


class SoldOutError(TaquillaError):
    """Raised when there are not enough seats available."""


class InvalidQuantityError(TaquillaError):
    """Raised when a quantity is invalid."""


@dataclass(slots=True)
class Evento:
    nombre: str
    capacidad_total: int
    precio_unitario: float
    entradas_vendidas: int = 0

    def __post_init__(self) -> None:
        if self.capacidad_total <= 0:
            raise ValueError("La capacidad total debe ser mayor a 0")
        if self.precio_unitario <= 0:
            raise ValueError("El precio unitario debe ser mayor a 0")

    @property
    def entradas_disponibles(self) -> int:
        return self.capacidad_total - self.entradas_vendidas

    def vender(self, cantidad: int) -> float:
        if cantidad <= 0:
            raise InvalidQuantityError("La cantidad debe ser mayor a 0")
        if cantidad > self.entradas_disponibles:
            raise SoldOutError(
                f"No hay suficientes entradas. Disponibles: {self.entradas_disponibles}"
            )
        self.entradas_vendidas += cantidad
        return round(self.precio_unitario * cantidad, 2)


@dataclass(slots=True)
class Taquilla:
    eventos: dict[str, Evento] = field(default_factory=dict)

    def crear_evento(self, nombre: str, capacidad_total: int, precio_unitario: float) -> Evento:
        key = self._normalizar(nombre)
        if key in self.eventos:
            raise TaquillaError(f"El evento '{nombre}' ya existe")

        evento = Evento(
            nombre=nombre.strip(),
            capacidad_total=capacidad_total,
            precio_unitario=precio_unitario,
        )
        self.eventos[key] = evento
        return evento

    def vender(self, nombre_evento: str, cantidad: int) -> float:
        evento = self.obtener_evento(nombre_evento)
        return evento.vender(cantidad)

    def obtener_evento(self, nombre_evento: str) -> Evento:
        key = self._normalizar(nombre_evento)
        evento = self.eventos.get(key)
        if evento is None:
            raise TaquillaError(f"No existe el evento '{nombre_evento}'")
        return evento

    def resumen(self) -> list[dict[str, str | int | float]]:
        return [
            {
                "evento": evento.nombre,
                "capacidad_total": evento.capacidad_total,
                "vendidas": evento.entradas_vendidas,
                "disponibles": evento.entradas_disponibles,
                "precio": evento.precio_unitario,
                "recaudado": round(evento.entradas_vendidas * evento.precio_unitario, 2),
            }
            for evento in sorted(self.eventos.values(), key=lambda item: item.nombre.lower())
        ]

    @staticmethod
    def _normalizar(nombre: str) -> str:
        return nombre.strip().lower()
