# Generar y ejecutar pruebas API

Argumentos opcionales: $ARGUMENTS

Usa los argumentos para identificar la matriz, los casos o el alcance
solicitado. Si no se indican, busca la matriz disponible en el contexto de la
conversación o en el proyecto. Si no existe o hay varias opciones ambiguas,
solicita al usuario la matriz o el alcance antes de implementar.

1. Lee la matriz seleccionada y sus fuentes. Identifica los casos aplicables,
   resultados esperados, prioridades y decisiones pendientes. No inventes
   expectativas para casos cuyo comportamiento no esté definido.
2. Consulta `.github/project_context.md` y
   `.github/context/architecture.md`, además de los requisitos y componentes
   existentes pertinentes.
3. Utiliza la Skill `pytest-framework-builder`. Si no está disponible para
   invocación, consulta `.github/skills/pytest-framework-builder/Skill.md`.
4. Delega la implementación y ejecución al subagente `api-test-engineer`,
   proporcionando la matriz, el alcance, las fuentes y las restricciones.
   Si no está disponible, comunica el bloqueo y solicita orientación; no
   afirmes que se realizó la delegación.
5. Solicita al subagente crear pruebas enfocadas y ejecutarlas con las
   herramientas disponibles. Las pruebas contra servicios externos solo deben
   ejecutarse en entornos autorizados y configurados; no presupongas que
   exista un backend real.
6. Presenta los archivos modificados, el comando ejecutado y los resultados
   reales: pruebas aprobadas, fallidas, omitidas o no ejecutadas, junto con
   errores y bloqueos relevantes. Relaciona los casos no implementados o no
   ejecutados con sus motivos.

No declares exitosas pruebas que no se hayan ejecutado. No expongas
credenciales ni datos sensibles en el código, logs o resultados.
