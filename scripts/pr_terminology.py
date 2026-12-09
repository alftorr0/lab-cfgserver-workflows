"""Comprueba que la terminología de un PR no deje fuera ningún término del mapa.

Propósito: que quien revisa un PR sin contexto técnico encuentre explicado cada
término que aparece en el cuerpo, sin depender de la memoria de quien escribe.

Cómo encaja: lo ejecuta el workflow reutilizable pr-terminology. Lee el cuerpo
del PR desde la variable de entorno PR_BODY (nunca insertado en el comando) y el
mapa terminologia/terminos.yml, copia del de platform-baselines. Busca cada
término y sus variantes fuera de la sección 13 y exige que aparezcan dentro de
ella. Sin dependencias: el mapa tiene un formato fijo que se lee con regex.

Referencias: https://github.com/alftorr0/platform-baselines/blob/main/git/git-repo-structure.md
(R12); mapa https://github.com/alftorr0/platform-baselines/blob/main/terminologia/terminos.yml.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

MAPA = Path(__file__).resolve().parent.parent / "terminologia" / "terminos.yml"
SECCION_13 = re.compile(r"^##\s*13\.\s*Terminolog", re.IGNORECASE)


def leer_mapa(ruta: Path) -> list[list[str]]:
    """Devuelve una lista de formas por término: [término, variante, ...]."""
    entradas: list[list[str]] = []
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if m := re.match(r"^- termino:\s*(.+?)\s*$", linea):
            entradas.append([m.group(1)])
        elif (m := re.match(r"^\s+variantes:\s*\[(.*)\]\s*$", linea)) and entradas:
            entradas[-1] += [v.strip() for v in m.group(1).split(",") if v.strip()]
    return entradas


def limpiar(texto: str) -> str:
    """Quita comentarios HTML (la guía de la plantilla) y bloques de código."""
    texto = re.sub(r"<!--.*?-->", " ", texto, flags=re.S)
    return re.sub(r"```.*?```", " ", texto, flags=re.S)


def separar(cuerpo: str) -> tuple[list[tuple[str, str]], str | None]:
    """Parte el cuerpo en secciones (título, texto) y aparta la sección 13."""
    secciones: list[tuple[str, str]] = []
    terminologia = None
    titulo, lineas = "Antes de la primera sección", []
    for linea in cuerpo.splitlines() + ["## fin"]:
        if linea.startswith("## "):
            texto = "\n".join(lineas)
            if SECCION_13.match(titulo):
                terminologia = texto
            else:
                secciones.append((titulo.lstrip("# ").strip(), texto))
            titulo, lineas = linea, []
        else:
            lineas.append(linea)
    return secciones, terminologia


def aparece(forma: str, texto: str) -> bool:
    """Busca la forma sin distinguir mayúsculas y respetando límites de palabra."""
    return re.search(rf"(?<!\w){re.escape(forma)}(?!\w)", texto, re.IGNORECASE) is not None


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    secciones, terminologia = separar(limpiar(os.environ.get("PR_BODY", "")))
    if terminologia is None:
        print("::error title=Falta la sección 13::El PR no tiene la sección '## 13. Terminología' (git-repo-structure R12).")
        return 1

    faltantes = []
    for formas in leer_mapa(MAPA):
        donde = [t for t, texto in secciones if any(aparece(f, texto) for f in formas)]
        if donde and not any(aparece(f, terminologia) for f in formas):
            faltantes.append((formas[0], donde))

    for termino, donde in faltantes:
        print(f"::error title=Término sin explicar: {termino}::Aparece en {', '.join(donde)} y no está en la sección 13.")
    if faltantes:
        return 1
    print(f"Terminología completa: {len(leer_mapa(MAPA))} términos del mapa revisados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
