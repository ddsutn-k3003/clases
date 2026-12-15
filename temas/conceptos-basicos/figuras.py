"""Figuras del apunte de «conceptos-basicos» con la estética de la cátedra. Se ejecuta desde scripts/docx/build.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts", "docx"))
from catedra import *  # noqa: E402,F401,F403

OUT = os.path.join(os.path.dirname(__file__), "figuras")
os.makedirs(OUT, exist_ok=True)


def fig_concurrencia():
    return secuencia(
        "ComprarÚltimaUnidad",
        [dict(id="a", label="Ana", actor=True), dict(id="p", label=":Producto"), dict(id="b", label="Bruno", actor=True)],
        [("a", "p", "stock()"), ("p", "a", "1", "return"), ("b", "p", "stock()"), ("p", "b", "1", "return"),
         ("a", "p", "descontar(1)"), ("b", "p", "descontar(1)")],
        w=620, fila=44,
    )


if __name__ == "__main__":
    for nombre, fn in (("concurrencia", fig_concurrencia),):
        fn().save(os.path.join(OUT, nombre + ".svg"))
        print(nombre)
