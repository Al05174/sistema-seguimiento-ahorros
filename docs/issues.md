# Issues para GitHub

## Issue 1: Crear modulo de usuarios

### Contexto
El sistema necesita registrar usuarios para asociar cada meta de ahorro a una persona.

### Requerimiento
Crear la clase `Usuario` y la tabla `usuarios` en MySQL.

### Tareas
- Crear la clase `Usuario`.
- Agregar atributos `id`, `nombre`, `correo` y `fecha_registro`.
- Crear la tabla `usuarios`.
- Validar que el correo sea unico.

### Criterios de aceptacion
- Se puede crear un usuario correctamente.
- El usuario queda identificado con un id unico.
- El usuario puede tener una o varias metas de ahorro asociadas.

## Issue 2: Crear modulo de metas de ahorro

### Contexto
El usuario debe poder crear metas para organizar sus ahorros personales.

### Requerimiento
Crear la clase `MetaAhorro` y la tabla `metas_ahorro` en MySQL.

### Tareas
- Crear la clase `MetaAhorro`.
- Agregar monto objetivo, balance actual, fecha de inicio y fecha limite.
- Asociar cada meta con un usuario.
- Calcular el porcentaje de progreso.

### Criterios de aceptacion
- Se puede crear una meta de ahorro.
- La meta tiene un monto objetivo definido.
- El sistema muestra el progreso de la meta.
- La meta esta asociada a un usuario.

## Issue 3: Registrar aportes a una meta

### Contexto
Los usuarios necesitan registrar depositos o aportes realizados a sus metas de ahorro.

### Requerimiento
Crear la clase `Aporte` y la tabla `aportes`.

### Tareas
- Crear la clase `Aporte`.
- Agregar monto, fecha, descripcion y meta asociada.
- Actualizar el balance de la meta al registrar un aporte.
- Guardar el aporte en MySQL.

### Criterios de aceptacion
- Se puede registrar un aporte.
- El aporte aumenta el balance de la meta.
- El aporte queda asociado a una meta especifica.
- El sistema conserva la fecha y el monto del aporte.

## Issue 4: Registrar retiros y actualizar balance

### Contexto
El sistema debe permitir registrar retiros cuando el usuario utiliza parte del dinero ahorrado.

### Requerimiento
Crear la clase `Retiro` y la tabla `retiros`.

### Tareas
- Crear la clase `Retiro`.
- Agregar monto, fecha, motivo y meta asociada.
- Validar que el retiro no sea mayor que el balance disponible.
- Actualizar el balance de la meta despues del retiro.
- Guardar el retiro en MySQL.

### Criterios de aceptacion
- Se puede registrar un retiro.
- El retiro reduce el balance de la meta.
- No se permiten retiros mayores al balance disponible.
- El retiro queda guardado con fecha, monto y motivo.

