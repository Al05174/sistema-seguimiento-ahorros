# Sistema de Seguimiento de Ahorros

Autor: Albert Rafael Hernandez Osoria

## Descripcion

Sistema para registrar metas de ahorro personales, aportes y retiros. El proyecto usa MySQL para almacenar usuarios, metas, balances, fechas y progreso.

## Clases principales

- `Usuario`
- `MetaAhorro`
- `Aporte`
- `Retiro`

## Requisitos

- Python 3.10 o superior
- MySQL Server
- Paquete `mysql-connector-python`

## Instalacion

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuracion de la base de datos

1. Crear la base de datos y las tablas:

```bash
mysql -u root -p < database/schema.sql
```

2. Copiar el archivo de variables de entorno:

```bash
cp .env.example .env
```

3. Ajustar los valores de conexion en `.env`.

## Uso

Ejecutar el ejemplo principal:

```bash
python main.py
```

El programa crea un usuario, registra una meta de ahorro, agrega un aporte, registra un retiro y muestra el progreso actualizado.

## Funcionalidades

- Registro de usuarios.
- Creacion de metas de ahorro.
- Registro de aportes.
- Registro de retiros.
- Validacion de retiros mayores al balance disponible.
- Calculo de balance actual y porcentaje de progreso.
- Persistencia en MySQL.

