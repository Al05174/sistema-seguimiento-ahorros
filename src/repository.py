from decimal import Decimal

from .models import Aporte, MetaAhorro, Retiro, Usuario


class AhorrosRepository:
    def __init__(self, connection):
        self.connection = connection

    def crear_usuario(self, usuario: Usuario) -> int:
        query = "INSERT INTO usuarios (nombre, correo) VALUES (%s, %s)"
        with self.connection.cursor() as cursor:
            cursor.execute(query, (usuario.nombre, usuario.correo))
            self.connection.commit()
            return cursor.lastrowid

    def crear_meta(self, meta: MetaAhorro) -> int:
        query = """
            INSERT INTO metas_ahorro
              (usuario_id, nombre, monto_objetivo, balance_actual, fecha_inicio, fecha_limite)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        values = (
            meta.usuario_id,
            meta.nombre,
            meta.monto_objetivo,
            meta.balance_actual,
            meta.fecha_inicio,
            meta.fecha_limite,
        )
        with self.connection.cursor() as cursor:
            cursor.execute(query, values)
            self.connection.commit()
            return cursor.lastrowid

    def obtener_meta(self, meta_id: int) -> MetaAhorro | None:
        query = """
            SELECT id, usuario_id, nombre, monto_objetivo, balance_actual, fecha_inicio, fecha_limite
            FROM metas_ahorro
            WHERE id = %s
        """
        with self.connection.cursor(dictionary=True) as cursor:
            cursor.execute(query, (meta_id,))
            row = cursor.fetchone()

        if row is None:
            return None

        return MetaAhorro(
            id=row["id"],
            usuario_id=row["usuario_id"],
            nombre=row["nombre"],
            monto_objetivo=Decimal(row["monto_objetivo"]),
            balance_actual=Decimal(row["balance_actual"]),
            fecha_inicio=row["fecha_inicio"],
            fecha_limite=row["fecha_limite"],
        )

    def registrar_aporte(self, aporte: Aporte) -> int:
        with self.connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO aportes (meta_id, monto, descripcion) VALUES (%s, %s, %s)",
                (aporte.meta_id, aporte.monto, aporte.descripcion),
            )
            aporte_id = cursor.lastrowid
            cursor.execute(
                "UPDATE metas_ahorro SET balance_actual = balance_actual + %s WHERE id = %s",
                (aporte.monto, aporte.meta_id),
            )
            self.connection.commit()
            return aporte_id

    def registrar_retiro(self, retiro: Retiro) -> int:
        meta = self.obtener_meta(retiro.meta_id)
        if meta is None:
            raise ValueError("La meta de ahorro no existe.")
        if retiro.monto > meta.balance_actual:
            raise ValueError("El retiro no puede ser mayor que el balance disponible.")

        with self.connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO retiros (meta_id, monto, motivo) VALUES (%s, %s, %s)",
                (retiro.meta_id, retiro.monto, retiro.motivo),
            )
            retiro_id = cursor.lastrowid
            cursor.execute(
                "UPDATE metas_ahorro SET balance_actual = balance_actual - %s WHERE id = %s",
                (retiro.monto, retiro.meta_id),
            )
            self.connection.commit()
            return retiro_id

