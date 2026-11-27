# Analizar un endpoint de API

Endpoint solicitado: $ARGUMENTS

Si el argumento está vacío o no permite identificar la operación, solicita el
método HTTP y la ruta antes de continuar. Si el método no se proporcionó pero
la documentación identifica varias operaciones para la ruta, pide aclaración.

1. Analiza el endpoint utilizando los requisitos y contratos disponibles;
   identifica método, ruta, parámetros, cuerpo, autenticación y respuestas.
2. Consulta `.github/project_context.md` y las reglas de negocio y estándares
   aplicables. Para el laboratorio de usuarios, revisa
   `.github/context/business-rules.md` y `.github/context/api-standards.md`.
3. Utiliza la Skill `api-requirements-analyzer` para producir un análisis
   trazable de requisitos, respuestas, riesgos e información faltante.
4. Utiliza la Skill `api-test-designer` sobre ese análisis para diseñar casos
   positivos, negativos, de límites, contrato y autorización, según aplique.
5. Entrega una matriz con **ID, escenario, datos, resultado esperado,
   prioridad y riesgo**. Incluye las fuentes y señala contradicciones,
   decisiones pendientes y casos bloqueados.

Cuando una Skill no esté disponible para invocación, consulta sus instrucciones
en `.github/skills/api-requirements-analyzer/Skill.md` o
`.github/skills/api-test-designer/Skill.md`, respectivamente.

No inventes comportamientos ni presentes propuestas como requisitos aprobados.
Las especificaciones del laboratorio no implican que exista un backend real.
No ejecutes solicitudes ni modifiques recursos sin autorización.
