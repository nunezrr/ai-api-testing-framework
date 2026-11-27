# Estándares API: laboratorio de usuarios

> **Especificación de laboratorio:** las rutas, respuestas y credenciales
> descritas son ejemplos de un contrato hipotético, no de un backend existente.

## Convenciones generales

- La ruta base del ejemplo es `/api/v1`; las rutas son relativas a la URL del
  entorno que eventualmente se configure.
- Las solicitudes con cuerpo usan `Content-Type: application/json`. Las
  respuestas con cuerpo usan JSON y `Content-Type: application/json`.
- Las fechas se representan en formato RFC 3339, en UTC con sufijo `Z`.
- Los identificadores de usuario se representan como UUID en formato estándar.
- No se define un endpoint para emitir tokens. Todas las rutas de este
  documento requieren `Authorization: Bearer <token>` con rol `admin`.

## Operaciones

| Método y ruta | Entrada | Resultado exitoso |
|---|---|---|
| `POST /api/v1/users` | `name`, `email` y opcionalmente `active` | `201 Created`, usuario creado y cabecera `Location` con su ruta. |
| `GET /api/v1/users/{id}` | UUID en la ruta | `200 OK` y usuario. |
| `GET /api/v1/users` | `page` y `page_size` opcionales | `200 OK` y colección paginada. |
| `PATCH /api/v1/users/{id}` | Uno o más de `name`, `email`, `active` | `200 OK` y usuario actualizado. |
| `DELETE /api/v1/users/{id}` | UUID en la ruta | `204 No Content`, sin cuerpo. |

Un usuario se representa, por ejemplo, así:

```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "name": "Ana Pérez",
  "email": "ana@example.com",
  "active": true,
  "created_at": "2026-01-15T10:00:00Z"
}
```

La colección se ordena por `created_at` ascendente y, en caso de empate, por
`id` ascendente. Su respuesta contiene `items`, `page`, `page_size` y `total`:

```json
{
  "items": [],
  "page": 1,
  "page_size": 20,
  "total": 0
}
```

`page` comienza en 1 y por defecto vale 1; `page_size` admite enteros de 1 a
100 y por defecto vale 20. Una página fuera del rango existente devuelve
`200` con `items` vacío y el `total` correspondiente.

## Errores

Las respuestas de error contienen un código estable, un mensaje legible y una
lista de detalles; `details` está vacía cuando no hay detalles por campo:

```json
{
  "error": {
    "code": "validation_error",
    "message": "Los datos enviados no son válidos.",
    "details": [
      {"field": "email", "message": "El formato no es válido."}
    ]
  }
}
```

| Estado | Código de ejemplo | Uso |
|---|---|---|
| `400 Bad Request` | `bad_request` | JSON mal formado o UUID con formato inválido. |
| `401 Unauthorized` | `unauthorized` | Token ausente, inválido o expirado; incluye `WWW-Authenticate: Bearer`. |
| `403 Forbidden` | `forbidden` | Token válido sin rol `admin`. |
| `404 Not Found` | `not_found` | UUID válido que no corresponde a un usuario existente. |
| `409 Conflict` | `conflict` | Correo normalizado ya utilizado por otro usuario. |
| `415 Unsupported Media Type` | `unsupported_media_type` | Cuerpo enviado con un tipo de contenido distinto de JSON. |
| `422 Unprocessable Content` | `validation_error` | JSON válido con campos, valores o parámetros de paginación inválidos. |
| `500 Internal Server Error` | `internal_error` | Error inesperado del servidor, sin detalles internos. |

Se autentica y autoriza antes de procesar la operación. Para solicitudes
autorizadas, se valida el formato y el contenido antes de aplicar cambios;
los errores no deben revelar secretos ni trazas internas. Para un `PATCH`
vacío se devuelve `422`. Los criterios detallados de campos y unicidad están
en [reglas de negocio](business-rules.md).

## Calidad del contrato

- Los tipos, campos obligatorios y códigos de respuesta deben ser consistentes
  con esta especificación.
- Las pruebas deben comprobar contenido y efectos, no solo el código HTTP.
- Las respuestas de error deben ser comprensibles y no exponer datos sensibles.
- Los cambios de contrato deben revisarse y reflejarse en la documentación y
  pruebas antes de considerarse aceptados.
