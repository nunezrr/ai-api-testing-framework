# Arquitectura del laboratorio

> **Especificación de laboratorio:** el sistema de usuarios es un ejemplo para
> diseñar y probar el framework. No se presupone que exista un backend real.

## Objetivo y límites

El proyecto automatiza pruebas de API con Python, Pytest y HTTPX. No implementa
el servicio de usuarios como parte de esta especificación. La URL, la
autenticación y los recursos de un entorno real o simulado se acordarán antes
de ejecutar pruebas contra él.

## Componentes propuestos

| Componente | Responsabilidad |
|---|---|
| Configuración | Cargar y validar URL, tiempos de espera y referencias a credenciales del entorno. |
| Cliente HTTP | Gestionar conexión, cabeceras comunes y solicitudes con HTTPX; exponer respuestas y errores sin ocultarlos. |
| Cliente de usuarios | Encapsular rutas y operaciones del contrato de usuarios, sin decidir si una respuesta pasa una prueba. |
| Datos y fixtures | Generar datos aislados, preparar recursos y limpiarlos cuando corresponda. |
| Pruebas | Describir escenarios y verificar respuestas, contratos y efectos observables. |
| Reportes y CI | Ejecutar las comprobaciones acordadas y presentar resultados sin información sensible. |

Las dependencias deben fluir desde las pruebas hacia las fixtures y clientes,
y desde los clientes hacia HTTPX y la configuración. Las reglas de negocio y
las expectativas permanecen visibles en las pruebas; no se deben mezclar con
el transporte HTTP. La estructura concreta de carpetas se ajustará al tamaño
del proyecto, sin añadir capas innecesarias.

## Estrategia de automatización

- **Pruebas del framework:** usar respuestas controladas para validar clientes,
  configuración y manejo de errores sin depender de un servicio externo.
- **Pruebas de contrato e integración:** si se dispone de una implementación
  autorizada, verificar las operaciones y respuestas de
  [estándares API](api-standards.md) y las
  [reglas de negocio](business-rules.md).
- **Datos:** generar correos únicos por ejecución cuando sea necesario;
  asegurar que los recursos de una prueba no interfieran con los de otra.
  Limpiar recursos creados cuando el entorno lo permita y comunicar fallos de
  limpieza.
- **Ejecución:** separar las pruebas que requieren servicios externos mediante
  marcadores y parametrizar escenarios relacionados sin ocultar sus resultados.
- **Seguridad:** obtener tokens de una fuente autorizada, mantener la
  verificación TLS y omitir secretos de logs y reportes.

## Criterios de calidad

- Cada componente tiene una responsabilidad clara y puede probarse de forma
  aislada cuando corresponda.
- Las pruebas son repetibles, no dependen del orden y explican qué condición
  falló.
- Los errores de configuración, red y limpieza son visibles; no se utilizan
  resultados exitosos de respaldo para ocultarlos.
- Las pruebas de integración solo se ejecutan contra entornos autorizados;
  los recursos externos necesarios deben estar documentados.
- Los cambios en el contrato de laboratorio se reflejan en las pruebas y la
  documentación relacionadas.
