# Reglas de negocio: gestión de usuarios

> **Especificación de laboratorio:** este documento describe una API REST
> hipotética. No afirma que exista un backend, un entorno o datos reales.

## Alcance

El sistema de ejemplo permite crear, consultar, modificar y eliminar usuarios.
No contempla contraseñas, inicio de sesión ni recuperación de cuentas. La
autenticación de los consumidores se supone externa a esta API.

## Modelo de usuario

| Campo | Regla |
|---|---|
| `id` | Identificador UUID generado por el servidor; inmutable. |
| `name` | Cadena obligatoria de 1 a 100 caracteres después de quitar espacios al inicio y al final. |
| `email` | Cadena obligatoria de hasta 254 caracteres, sin espacios, con una parte local y un dominio separados por `@`. Se almacena en minúsculas. |
| `active` | Booleano; su valor inicial es `true`. |
| `created_at` | Fecha y hora de creación en UTC, generada por el servidor e inmutable. |

El servidor rechaza valores `null`, tipos incorrectos y campos desconocidos.
En la creación, `name` y `email` son obligatorios; `active` es opcional.
Los campos generados por el servidor no se aceptan como entrada.

## Reglas y ciclo de vida

- El correo normalizado es único entre los usuarios existentes. Crear o
  actualizar un usuario con un correo ya utilizado por otro produce un
  conflicto. Mantener el correo propio en una actualización es válido.
- El nombre se almacena sin espacios al principio ni al final. Un nombre
  compuesto solo por espacios no es válido.
- Una actualización parcial debe incluir al menos un campo modificable:
  `name`, `email` o `active`. Los campos omitidos conservan su valor.
- `active: false` representa un usuario inactivo, que sigue siendo
  consultable y modificable.
- La eliminación es física en este laboratorio: el usuario deja de ser
  consultable y su correo puede volver a utilizarse.
- Todas las operaciones requieren un token válido con rol `admin`. No se
  contemplan otros permisos en esta especificación.

## Criterios de aceptación del dominio

- La creación conserva los valores normalizados y asigna identificador y fecha.
- Se rechazan correos duplicados independientemente de mayúsculas y
  minúsculas, tanto al crear como al actualizar.
- La modificación parcial no altera campos omitidos ni campos inmutables.
- Un usuario inactivo sigue apareciendo en consultas; uno eliminado no.
- Los datos inválidos no deben crear ni modificar recursos.

Consultar [estándares API](api-standards.md) para rutas, códigos HTTP y
representaciones; y [arquitectura](architecture.md) para su automatización.
