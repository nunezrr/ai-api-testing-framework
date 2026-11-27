# Contexto del proyecto

## 1. Propósito

Construir un framework profesional de automatización de pruebas de API que
permita verificar comportamiento, reglas de negocio y contratos de forma
confiable, repetible y mantenible. El framework debe poder ejecutarse en
entornos locales y de integración continua (CI).

La API objetivo, los entornos, los escenarios prioritarios y los criterios
específicos de cobertura se definirán antes de implementar las pruebas.

Para el ejemplo de gestión de usuarios, consulta las
[reglas de negocio](context/business-rules.md) al definir escenarios, los
[estándares API](context/api-standards.md) al validar el contrato HTTP y la
[arquitectura](context/architecture.md) al diseñar o modificar el framework.
Estos documentos son especificaciones de laboratorio; no describen un backend
real existente.

## 2. Stack tecnológico

- **Python:** lenguaje de implementación.
- **Pytest:** ejecución de pruebas, fixtures, parametrización y marcadores.
- **HTTPX:** cliente HTTP para comunicarse con las APIs.
- **Pydantic:** validación de los perfiles de respuesta acordados.
- **Allure:** resultados y reportes de pruebas, sin datos sensibles.

La implementación inicial utiliza JSONPlaceholder; las reglas de usuarios del
laboratorio no se aplican a ese servicio. Las versiones compatibles se
documentan en `pyproject.toml`.

## 3. Principios de arquitectura

- **Modularidad:** organizar clientes, configuración, datos y pruebas en
  componentes cohesivos y de alcance definido.
- **Reutilización:** compartir capacidades comunes sin duplicar lógica ni
  crear abstracciones antes de que exista una necesidad real.
- **Separación de responsabilidades:** los clientes realizan solicitudes; las
  fixtures preparan y limpian recursos; las pruebas expresan escenarios y
  verificaciones.
- **Mantenibilidad:** favorecer soluciones sencillas, explícitas y fáciles de
  extender. Organizar las pruebas por recurso o dominio cuando resulte útil.
- **Configuración externa:** separar la configuración por entorno del código
  y validar los valores obligatorios al iniciar su uso.
- **Fallos visibles:** no ocultar errores ni convertir fallos en resultados
  aparentemente exitosos.

## 4. Convenciones de código

- Seguir las convenciones de Python: `snake_case` para módulos, funciones y
  variables; `PascalCase` para clases; y nombres descriptivos.
- Mantener funciones y módulos enfocados en una responsabilidad.
- Usar anotaciones de tipo cuando aporten claridad y mantenerlas coherentes
  con el comportamiento real.
- Documentar el comportamiento público y las decisiones no evidentes; evitar
  comentarios que repitan lo que ya expresa el código.
- Aplicar las herramientas de formato y análisis estático que se acuerden para
  el proyecto.
- Mantener dependencias declaradas y evitar incorporar paquetes sin necesidad.

## 5. Estándares de automatización API

- Centralizar el acceso HTTP y la configuración común, incluidos la URL base,
  autenticación y tiempos de espera explícitos.
- Mantener las verificaciones de comportamiento en las pruebas, sin ocultarlas
  en clientes genéricos.
- Comprobar códigos de estado, contenido y reglas de negocio relevantes para
  cada escenario. Validar esquemas o contratos cuando exista una fuente
  confiable y aplicable.
- Cubrir respuestas exitosas y casos negativos relevantes, incluidos
  autenticación y autorización cuando corresponda.
- No habilitar reintentos indiscriminados que oculten fallos o repitan
  operaciones con efectos secundarios; cualquier política de reintento debe
  ser explícita y adecuada a la operación.
- Registrar información útil para diagnosticar fallos sin exponer secretos ni
  datos sensibles.

## 6. Estrategia de pruebas

- Priorizar escenarios según riesgo, criticidad y acuerdos del proyecto.
- Mantener pruebas independientes y repetibles, sin depender de su orden.
- Utilizar parametrización y fixtures de Pytest cuando mejoren la claridad y
  reduzcan duplicación.
- Separar mediante marcadores las pruebas rápidas de las que requieren una API
  real u otros recursos externos.
- Preparar datos aislados y limpiar los recursos creados cuando corresponda;
  los fallos de preparación o limpieza deben ser visibles.
- Probar la lógica compartida con respuestas controladas y reservar las
  pruebas de integración para verificar la comunicación real.
- Evitar que las pruebas dependan innecesariamente de datos cambiantes,
  horarios o servicios no relacionados.
- Definir objetivos de cobertura y criterios de aceptación a partir del
  alcance acordado, no de porcentajes arbitrarios.

## 7. Reglas de seguridad

- No almacenar credenciales, tokens ni datos sensibles en el código, los datos
  de prueba, los reportes o el repositorio.
- Obtener secretos mediante variables de entorno o un gestor de secretos
  autorizado. No registrar valores sensibles en mensajes de error.
- Usar cuentas y permisos mínimos, así como entornos y datos autorizados para
  pruebas. No ejecutar operaciones destructivas sin autorización.
- Mantener la verificación TLS habilitada; cualquier excepción debe estar
  justificada y aprobada para el entorno correspondiente.
- Revisar dependencias y actualizar las que presenten riesgos conocidos según
  el proceso del proyecto.
- No enviar código, credenciales ni datos sensibles a servicios externos de
  IA. Las herramientas de IA deben estar autorizadas y sus resultados sujetos
  a revisión humana.

## 8. Proceso de desarrollo y revisión

1. Acordar el alcance, los criterios de aceptación y los escenarios antes de
   implementar cada cambio.
2. Realizar cambios pequeños y enfocados, reutilizando los componentes
   existentes cuando corresponda.
3. Añadir o actualizar pruebas para el comportamiento introducido o corregido.
4. Ejecutar las comprobaciones pertinentes de pruebas, formato y análisis
   estático; comunicar cualquier validación que no pueda ejecutarse.
5. Revisar legibilidad, seguridad, independencia de pruebas y compatibilidad
   con el comportamiento existente.
6. Actualizar la documentación relacionada y solicitar revisión antes de
   integrar cambios, según el flujo acordado por el equipo.

La IA puede ayudar a proponer escenarios, analizar fallos y revisar cambios,
pero no sustituye la validación automatizada ni la revisión humana. El
framework debe funcionar sin depender de ella.
