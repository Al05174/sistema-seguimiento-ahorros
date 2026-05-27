---
name: Registrar retiros y actualizar balance
about: Registro de retiros con validacion de balance
title: "Registrar retiros y actualizar balance"
labels: requerimiento, retiros
---

## Contexto
El sistema debe permitir registrar retiros cuando el usuario utiliza parte del dinero ahorrado.

## Requerimiento
Crear la clase `Retiro` y la tabla `retiros`.

## Tareas
- [ ] Crear la clase `Retiro`.
- [ ] Agregar monto, fecha, motivo y meta asociada.
- [ ] Validar que el retiro no sea mayor que el balance disponible.
- [ ] Actualizar el balance de la meta despues del retiro.
- [ ] Guardar el retiro en MySQL.

## Criterios de aceptacion
- [ ] Se puede registrar un retiro.
- [ ] El retiro reduce el balance de la meta.
- [ ] No se permiten retiros mayores al balance disponible.
- [ ] El retiro queda guardado con fecha, monto y motivo.

