from datetime import date
from decimal import Decimal

from src.models import MetaAhorro


def test_progreso_meta_ahorro():
    meta = MetaAhorro(
        usuario_id=1,
        nombre="Laptop",
        monto_objetivo=Decimal("40000.00"),
        balance_actual=Decimal("10000.00"),
        fecha_inicio=date(2026, 1, 1),
        fecha_limite=date(2026, 12, 31),
    )

    assert meta.progreso == Decimal("25.00")


def test_progreso_no_pasa_de_100():
    meta = MetaAhorro(
        usuario_id=1,
        nombre="Viaje",
        monto_objetivo=Decimal("20000.00"),
        balance_actual=Decimal("25000.00"),
        fecha_inicio=date(2026, 1, 1),
        fecha_limite=date(2026, 12, 31),
    )

    assert meta.progreso == Decimal("100.00")

