# Decisiones de diseño

## 001 · Idioma del proyecto (2026-12-10)
**Decisión:** código en inglés; docstrings, comentarios y documentación en español. Los datos de la fuente conservan sus nombres originales en las capas crudas.
**Por qué:** el código en inglés es el estándar de la industria; el equipo docente lee en español.

## 002 · Validación de la respuesta de la API (2026-12-10)
**Decisión:** `validate_response` revisa, en orden: `ResultadoConsulta == "OK"`, que exista la lista, un mínimo de 10.000 estaciones, la fecha y que no haya `IDEESS` repetidos.
**Por qué:** la API puede devolver 200 con una lista vacía, así que el status HTTP no alcanza. Un día completo trae entre ~11.300 y ~11.550 estaciones (noviembre de 2026).
**Alternativas descartadas:** confiar solo en el status HTTP.