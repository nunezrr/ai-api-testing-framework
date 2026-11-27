# Framework de pruebas API

Framework de práctica con Python, Pytest, HTTPX, Pydantic y Allure. La API
objetivo inicial es [JSONPlaceholder](https://jsonplaceholder.typicode.com/);
las reglas del laboratorio de usuarios en `.github/context` no son su contrato.

## Preparación

Se requiere Python 3.10 o posterior. En un entorno virtual:

```powershell
python -m pip install -e ".[test]"
```

Las versiones compatibles se indican en `pyproject.toml`; para instalaciones
reproducibles en CI debe acordarse un archivo de bloqueo.

## Ejecución

```powershell
python -m pytest
python -m pytest -m integration --run-integration
python -m pytest --alluredir allure-results
```

La ejecución normal omite las pruebas de integración. `--run-integration`
autoriza llamadas a JSONPlaceholder; la URL permitida está restringida a
`https://jsonplaceholder.typicode.com` y se deshabilitan redirecciones y
proxies del entorno. `API_BASE_URL` puede contener esa misma URL HTTPS y
`API_TIMEOUT` define el timeout positivo en segundos (10 por defecto).
No se ejecutan reintentos automáticos. Un error de red falla la prueba.

Las pruebas unitarias utilizan `httpx.MockTransport`, sin red. Las pruebas de
posts usan datos sintéticos. Las escrituras de JSONPlaceholder son simuladas:
no se presupone persistencia ni se encadenan operaciones CRUD.

## Reportes

Para generar HTML se necesita Allure CLI instalado por separado:

```powershell
allure generate allure-results --clean -o allure-report
```

Utiliza un directorio de resultados nuevo para cada ejecución para no mezclar
resultados. `--allure-no-capture` deshabilita la captura automática de
stdout, stderr y logs; no adjuntes credenciales ni datos sensibles. Protege
los artefactos, incluidos mensajes de fallos y parámetros, antes de publicarlos.
El estado de Pytest debe conservarse aunque falle la generación del reporte.
El workflow de GitHub Actions ejecuta solo pruebas sin red y publica los
resultados Allure durante siete días; no ejecuta la suite de integración.

## Alcance del contrato

El modelo `Post` es un perfil mínimo basado en el ejemplo oficial, no un
esquema completo: valida tipos estrictos de `id`, `userId`, `title` y `body`,
y admite campos adicionales. Los estados de integración representan
expectativas de esta suite; los casos negativos no documentados requieren
acuerdo antes de convertirse en aserciones. No se presupone autenticación.
