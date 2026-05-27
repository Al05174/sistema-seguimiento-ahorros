from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass
class Usuario:
    nombre: str
    correo: str
    id: int | None = None
    fecha_registro: datetime | None = None


@dataclass
class MetaAhorro:
    usuario_id: int
    nombre: str
    monto_objetivo: Decimal
    fecha_inicio: date
    fecha_limite: date
    id: int | None = None
    balance_actual: Decimal = Decimal("0.00")

    @property
    def progreso(self) -> Decimal:
        if self.monto_objetivo <= 0:
            return Decimal("0.00")
        porcentaje = (self.balance_actual / self.monto_objetivo) * Decimal("100")
        return min(porcentaje, Decimal("100.00"))


@dataclass
class Aporte:
    meta_id: int
    monto: Decimal
    descripcion: str = ""
    id: int | None = None
    fecha: datetime | None = None


@dataclass
class Retiro:
    meta_id: int
    monto: Decimal
    motivo: str = ""
    id: int | None = None
    fecha: datetime | None = None

