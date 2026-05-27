from datetime import date
from decimal import Decimal

from src.database import get_connection
from src.models import Aporte, MetaAhorro, Retiro, Usuario
from src.repository import AhorrosRepository


def main():
    connection = get_connection()
    repository = AhorrosRepository(connection)

    usuario_id = repository.crear_usuario(
        Usuario(nombre="Albert Rafael Hernandez Osoria", correo="albert@example.com")
    )

    meta_id = repository.crear_meta(
        MetaAhorro(
            usuario_id=usuario_id,
            nombre="Fondo de emergencia",
            monto_objetivo=Decimal("50000.00"),
            fecha_inicio=date.today(),
            fecha_limite=date(2026, 12, 31),
        )
    )

    repository.registrar_aporte(
        Aporte(meta_id=meta_id, monto=Decimal("10000.00"), descripcion="Primer aporte")
    )
    repository.registrar_retiro(
        Retiro(meta_id=meta_id, monto=Decimal("1500.00"), motivo="Gasto necesario")
    )

    meta = repository.obtener_meta(meta_id)
    print(f"Meta: {meta.nombre}")
    print(f"Balance actual: RD${meta.balance_actual}")
    print(f"Progreso: {meta.progreso:.2f}%")

    connection.close()


if __name__ == "__main__":
    main()

