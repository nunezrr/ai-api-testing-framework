import json
import re
import sys
from pathlib import Path


PATCH_HEADER = re.compile(r"^\*\*\* (Add File|Update File|Delete File|Move to): (.+)$")


def patch_paths(patch: str) -> list[str]:
    paths: list[str] = []
    current: str | None = None
    for line in patch.splitlines():
        match = PATCH_HEADER.match(line)
        if not match:
            continue
        operation, path = match.groups()
        if operation in ("Add File", "Update File"):
            paths.append(path)
            current = path
        elif operation == "Move to":
            if current is None:
                raise ValueError("El parche contiene un destino sin archivo de origen.")
            paths.remove(current)
            paths.append(path)
            current = path
        else:
            current = None
    if not any(PATCH_HEADER.match(line) for line in patch.splitlines()):
        raise ValueError("No se pudieron identificar los archivos del parche.")
    return paths


def edited_paths(event: dict) -> list[str]:
    arguments = event.get("toolArgs", event.get("tool_input"))
    if isinstance(arguments, str):
        try:
            arguments = json.loads(arguments)
        except json.JSONDecodeError:
            return patch_paths(arguments)
        if isinstance(arguments, str):
            return patch_paths(arguments)
    if not isinstance(arguments, dict):
        raise ValueError("Los argumentos de la herramienta no son un objeto válido.")

    for key in ("patch", "input"):
        value = arguments.get(key)
        if isinstance(value, str) and "*** Begin Patch" in value:
            return patch_paths(value)

    for key in ("path", "file_path", "filePath"):
        value = arguments.get(key)
        if isinstance(value, str) and value:
            return [value]
    raise ValueError("No se pudo identificar la ruta editada.")


def main() -> int:
    try:
        event = json.load(sys.stdin)
        if not isinstance(event, dict):
            raise ValueError("El evento debe ser un objeto JSON.")
        paths = edited_paths(event)
        cwd = Path(event.get("cwd") or Path.cwd())
        errors: list[str] = []
        for name in dict.fromkeys(paths):
            path = Path(name)
            if path.suffix.lower() != ".py":
                continue
            if not path.is_absolute():
                path = cwd / path
            try:
                compile(path.read_bytes(), str(path), "exec")
            except SyntaxError as exc:
                errors.append(f"{name}: error de sintaxis en línea {exc.lineno}: {exc.msg}")
            except OSError as exc:
                errors.append(f"{name}: no se pudo leer el archivo: {exc.strerror or exc}")
        if errors:
            print(json.dumps({"additionalContext": "Validación Python fallida:\n" + "\n".join(errors)}))
        else:
            print("{}")
        return 0
    except (ValueError, OSError, TypeError) as exc:
        print(json.dumps({"additionalContext": f"No se pudo validar la edición Python: {exc}"}))
        return 0


if __name__ == "__main__":
    sys.exit(main())
