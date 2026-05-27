---
name: Crear modulo de usuarios
about: Registro de usuarios del sistema
title: "Crear modulo de usuarios"
labels: requerimiento, usuarios
---

## Contexto
El sistema necesita registrar usuarios para asociar cada meta de ahorro a una persona.

## Requerimiento
Crear la clase `Usuario` y la tabla `usuarios` en MySQL.

## Tareas
- [ ] Crear la clase `Usuario`.
- [ ] Agregar atributos `id`, `nombre`, `correo` y `fecha_registro`.
- [ ] Crear la tabla `usuarios`.
- [ ] Validar que el correo sea unico.

## Criterios de aceptacion
- [ ] Se puede crear un usuario correctamente.
- [ ] El usuario queda identificado con un id unico.
- [ ] El usuario puede tener una o varias metas de ahorro asociadas.

