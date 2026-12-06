"""Valida la estructura, las claves y el origen de un repo de propiedades.

Propósito: que un archivo mal ubicado, una clave mal escrita o una edición a
mano en la carpeta de un servicio se detecten en el PR, y no cuando un servicio
no arranca o la próxima sincronización borra el cambio sin aviso.

Cómo encaja: lo ejecuta el workflow properties-validate de este repo, en dos
jobs. `check` revisa estructura y forma de las claves; `origin` revisa que una
carpeta de servicio solo cambie desde una rama sync/*. Solo necesita PyYAML.

Referencias: std-config-externalization R04, R05, R06, R07, R09, R12 y R16;
std-git-repo-structure R07.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

# Archivos de la raíz que no son configuración (R05). .github/ se acepta entero.
ROOT_DOCS = {"README.md", "CHANGELOG.md", ".gitignore", "renovate.json"}
KEY_SEGMENT = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Claves que fija la plataforma y nunca el repo de propiedades (R04, R12). De aws.
# solo la región: los reintentos, timeouts y el endpoint del perfil local sí son
# del repo (G-06, G-07, G-10 de la matriz).
PLATFORM_PREFIXES = (
    "spring.config.",
    "spring.profiles.",
    "spring.cloud.config.",
    "spring.cloud.aws.",
    "spring.application.name",
    "aws.region",
)
# R07: la sobrescritura se declara en un comentario en las líneas de arriba.
OVERRIDE_MARK = "sobrescribe"
OVERRIDE_LOOKBACK = 3


def leaf_keys(node: yaml.Node, prefix: str = "") -> list[tuple[str, int]]:
    """Devuelve cada clave hoja como ruta con puntos y su línea (1 = primera)."""
    found: list[tuple[str, int]] = []
    if isinstance(node, yaml.MappingNode):
        for key_node, value_node in node.value:
            path = f"{prefix}{key_node.value}"
            if isinstance(value_node, yaml.MappingNode) and value_node.value:
                found.extend(leaf_keys(value_node, path + "."))
            else:
                found.append((path, key_node.start_mark.line + 1))
    return found


def load(path: Path, errors: list[str], label: str) -> yaml.Node | None:
    """Carga un YAML como árbol de nodos, para conservar las líneas."""
    text = path.read_text(encoding="utf-8")
    try:
        docs = list(yaml.compose_all(text))
    except yaml.YAMLError as exc:
        errors.append(f"{label}: YAML inválido: {exc}")
        return None
    if len(docs) > 1:
        errors.append(f"{label}: tiene varios documentos (---); un perfil va en su propio archivo (R12)")
    return docs[0] if docs else None


def check(root: Path, services: list[str], profiles: list[str]) -> list[str]:
    """Revisa estructura (R05) y forma de las claves (R04, R07, R09)."""
    errors: list[str] = []
    config_names = {"application.yml"} | {f"application-{p}.yml" for p in profiles}

    # Estructura: solo lo que R05 permite, en la raíz y en cada carpeta.
    for entry in sorted(root.iterdir()):
        name = entry.name
        if name in {".git", ".github"}:
            continue
        if entry.is_file():
            if name not in config_names | ROOT_DOCS:
                errors.append(f"{name}: archivo no permitido en la raíz (R05)")
        elif name not in services:
            errors.append(f"{name}/: carpeta que no es un servicio conocido ({', '.join(services)}) (R05)")
        else:
            for child in sorted(entry.rglob("*")):
                rel = child.relative_to(root).as_posix()
                if child.is_dir() or child.parent != entry or child.name not in config_names:
                    errors.append(f"{rel}: no permitido en la carpeta de un servicio (R05)")

    # Claves globales, para reconocer las sobrescrituras declaradas (R07).
    global_keys: set[str] = set()
    for name in sorted(config_names):
        path = root / name
        if path.is_file() and (node := load(path, errors, name)) is not None:
            global_keys.update(k for k, _ in leaf_keys(node))

    files = [root / n for n in sorted(config_names)]
    files += [root / s / n for s in services for n in sorted(config_names)]
    for path in files:
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        node = load(path, errors if path.parent != root else [], rel)
        if node is None:
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        domain = path.parent.name.removesuffix("-service") if path.parent != root else None
        for key, line in leaf_keys(node):
            where = f"{rel}:{line}: {key}"
            bad = [s for s in key.split(".") if not KEY_SEGMENT.match(s)]
            if bad:
                errors.append(f"{where}: usar minúsculas y guiones ({', '.join(bad)}) (R09)")
            if key.startswith(PLATFORM_PREFIXES) or key in {p.rstrip(".") for p in PLATFORM_PREFIXES}:
                errors.append(f"{where}: la fija la plataforma, no el repo de propiedades (R04)")
                continue
            if domain is None or key.startswith(f"{domain}."):
                continue
            if key not in global_keys:
                errors.append(f"{where}: en la carpeta del servicio va bajo '{domain}.' (R09)")
                continue
            above = lines[max(0, line - 1 - OVERRIDE_LOOKBACK) : line - 1]
            if not any(OVERRIDE_MARK in l.lower() for l in above if l.strip().startswith("#")):
                errors.append(f"{where}: sobrescribe el global sin comentario '# Sobrescribe <ID>...' (R07)")
    return errors


def origin(head_ref: str, changed: list[str]) -> list[str]:
    """Una carpeta de servicio solo cambia desde una rama sync/* (R06)."""
    if head_ref.startswith("sync/"):
        return []
    touched = sorted(f for f in changed if "/" in f and not f.startswith(".github/"))
    return [f"{f}: carpeta de servicio cambiada desde '{head_ref}', solo se cambia por sincronización (R06)" for f in touched]


def main() -> int:
    # Las anotaciones ::error:: llevan tildes; la consola de Windows usa cp1252.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_check = sub.add_parser("check", help="estructura y forma de las claves")
    p_check.add_argument("--root", type=Path, default=Path("."))
    p_check.add_argument("--services", nargs="+", required=True)
    p_check.add_argument("--profiles", nargs="+", default=["dev", "prd", "local"])
    p_origin = sub.add_parser("origin", help="origen de los cambios en carpetas de servicio")
    p_origin.add_argument("--head-ref", required=True)
    p_origin.add_argument("--changed-files", type=Path, required=True, help="un archivo por línea")
    args = parser.parse_args()

    if args.cmd == "check":
        errors = check(args.root, args.services, args.profiles)
    else:
        changed = args.changed_files.read_text(encoding="utf-8").split()
        errors = origin(args.head_ref, changed)

    for e in errors:
        print(f"::error::{e}")
    print(f"{len(errors)} hallazgo(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
