---
name: pytest-framework-builder
description: Construye y modifica componentes de automatización de API con Python, Pytest y HTTPX siguiendo el contexto y la arquitectura del proyecto.
---

# Constructor del framework Pytest

## Propósito

Implementar componentes de automatización API modulares, reutilizables y
mantenibles con Python, Pytest y HTTPX, respetando el alcance solicitado y las
convenciones existentes.

## Antes de implementar

1. Revisa `.github/project_context.md` y `.github/context/architecture.md` desde la raíz del
   proyecto. Si alguno no está disponible, comunica la limitación y no inventes
   su contenido.
2. Examina el código, la configuración, las pruebas y las dependencias
   relacionadas antes de elegir una solución. Reutiliza los componentes
   existentes cuando corresponda.
3. Consulta `.github/context/business-rules.md` y `.github/context/api-standards.md` cuando
   el cambio afecte al laboratorio de usuarios. Sus especificaciones no
   implican que exista un backend real.
4. Identifica los requisitos, criterios de aceptación y restricciones de
   entorno. Si falta una decisión necesaria para implementar correctamente,
   solicita aclaración en vez de asumirla.

## Criterios de implementación

- **Arquitectura:** separa configuración, transporte HTTP, clientes de
  dominio, datos, fixtures y pruebas. Evita capas o abstracciones innecesarias.
- **Cliente API:** usa HTTPX para gestionar solicitudes y configuración común,
  con tiempos de espera explícitos y errores visibles. No escondas las
  verificaciones de comportamiento dentro del cliente.
- **Fixtures:** usa el alcance apropiado, prepara recursos aislados y limpia
  los creados cuando corresponda. Los fallos de preparación o limpieza deben
  ser visibles.
- **Assertions:** mantén expectativas claras en las pruebas; comprueba estado,
  contenido y efectos relevantes, y contratos cuando estén definidos.
- **Configuración por ambiente:** carga y valida los valores necesarios desde
  fuentes externas autorizadas. No incorpores secretos ni valores de entorno
  sensibles al código o al repositorio.
- **Datos y lógica:** separa datos de prueba de las operaciones y
  verificaciones; genera datos aislados cuando sea necesario y evita que las
  pruebas dependan del orden.
- **Logging y reporting:** facilita el diagnóstico y la ejecución en CI usando
  las capacidades existentes o acordadas. No expongas credenciales, tokens ni
  datos sensibles en logs, errores o reportes.
- **Seguridad y fiabilidad:** conserva la verificación TLS y no añadas
  reintentos indiscriminados que oculten fallos o repitan operaciones con
  efectos secundarios.

## Flujo de trabajo

1. Define los componentes y casos afectados a partir del requisito y las
   fuentes consultadas.
2. Implementa el cambio mínimo que cubra el comportamiento solicitado,
   respetando nombres y patrones del proyecto.
3. Añade pruebas enfocadas para comportamiento nuevo o corregido. Usa
   respuestas controladas para validar el framework sin depender de un
   servicio externo cuando sea apropiado.
4. Ejecuta las pruebas y comprobaciones de calidad pertinentes disponibles.
   Las pruebas de integración solo deben ejecutarse contra entornos autorizados
   y configurados.
5. Actualiza la documentación directamente afectada y resume los cambios, las
   validaciones realizadas y cualquier limitación o decisión pendiente.

No afirmes que existe un servicio, que una prueba se ejecutó o que una
validación pasó sin evidencia. No envíes código, credenciales ni datos
sensibles a servicios externos.
