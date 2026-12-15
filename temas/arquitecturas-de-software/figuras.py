"""Figuras del apunte y de la práctica de «arquitecturas-de-software» con la estética de la cátedra. Se ejecuta desde scripts/docx/build.py."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts", "docx"))
from catedra import *  # noqa: E402,F401,F403

OUT = os.path.join(os.path.dirname(__file__), "figuras")
os.makedirs(OUT, exist_ok=True)


def fig_monolito():
    s = Svg(760, 220)
    cliente(s, "j", 10, 40, 170, 50, "Jugadores")
    cliente(s, "a", 10, 130, 170, 50, "Administración")
    nodo(s, 280, 20, 450, 180, "Servidor")
    componente(s, "app", 310, 90, 220, 60, "App ReservaCancha")
    base_datos(s, "db", 600, 80, 100, 80, "Base")
    flecha(s, (180, 65), (310, 110))
    flecha(s, (180, 155), (310, 130))
    flecha(s, (530, 120), (600, 120))
    return s


def fig_horizontal():
    s = Svg(760, 230)
    cliente(s, "c", 10, 90, 150, 50, "Clientes")
    balanceador(s, "lb", 220, 92, 140, 46, "LB")
    for k in range(3):
        componente(s, f"a{k}", 440, 20 + k * 70, 150, 48, f"App {k + 1}")
        flecha(s, (360, 115), (440, 44 + k * 70))
        flecha(s, (590, 44 + k * 70), (650, 115))
    base_datos(s, "db", 650, 75, 100, 80, "Base")
    flecha(s, (160, 115), (220, 115))
    return s


def fig_cluster():
    s = Svg(760, 200)
    balanceador(s, "lb", 10, 77, 120, 46, "LB")
    for k in range(3):
        componente(s, f"a{k}", 190, 10 + k * 64, 150, 46, "App")
        flecha(s, (130, 100), (190, 33 + k * 64))
    s.text(395, 106, "=", bold=True, size=28, anchor="middle", halo=False)
    cluster(s, "cl", 470, 66, 250, 64, "App")
    return s


def fig_especializar():
    s = Svg(760, 250)
    cliente(s, "j", 10, 52, 170, 50, "Jugadores")
    cliente(s, "a", 10, 174, 170, 50, "Administración")
    cluster(s, "cj", 250, 50, 250, 54, "App jugadores")
    componente(s, "ca", 250, 170, 250, 58, "App administración")
    base_datos(s, "db", 640, 100, 100, 80, "Base")
    flecha(s, (180, 77), (240, 77))
    flecha(s, (180, 199), (250, 199))
    flecha(s, (510, 77), (640, 130))
    flecha(s, (500, 199), (640, 160))
    return s


# ---------- práctica ----------
def fig_p_solucion():
    s = Svg(760, 270)
    cliente(s, "j", 10, 50, 170, 50, "Jugadores")
    cliente(s, "a", 10, 184, 170, 50, "Administración")
    componente(s, "rp", 225, 112, 130, 60, "Enrutador", "proxy inverso", icono=False)
    cluster(s, "cj", 420, 50, 210, 50, "App reservas")
    componente(s, "ca", 410, 180, 220, 58, "App reportes")
    base_datos(s, "db", 670, 105, 80, 80, "Base")
    flecha(s, (180, 75), (225, 132))
    flecha(s, (180, 209), (225, 152))
    flecha(s, (355, 132), (410, 75), "/app", tx=366, ty=96)
    flecha(s, (355, 152), (410, 209), "/admin", tx=362, ty=196)
    flecha(s, (640, 75), (670, 130))
    flecha(s, (630, 209), (670, 165))
    return s


def fig_p_errores():
    return secuencia(
        "Reservar",
        [dict(id="j", label="Jugador", actor=True), dict(id="c", label=":ReservaController"), dict(id="a", label=":Agenda"),
         dict(id="b", label="DB")],
        [("j", "c", "POST /reservas"), ("c", "b", "SELECT reservas"), ("b", "c", "filas", "return"), ("c", "a", "reservar()"),
         ("a", "a", "pantalla.mostrar()"), ("c", "j", "201", "return")],
        w=700,
    )


def fig_p_secuencia():
    return secuencia(
        "ReservarCancha(jugadorId, canchaId, horario, medio)",
        [dict(id="c", label=":ReservaController", capa="presentación"), dict(id="s", label=":ReservaService", capa="servicio"),
         dict(id="r", label=":ReservaRepository", capa="datos"), dict(id="a", label=":Agenda", capa="dominio"),
         dict(id="p", label=":EmepePagosClient", capa="datos")],
        [("c", "s", "reservar(7, 3, sáb 18 h, medio)"), ("s", "r", "findByCancha(3, sáb)"), ("r", "s", "reservas", "return"),
         ("s", "a", "new(cancha, reservas)", "create"), ("s", "a", "reservar(jugador, sáb 18 h)"), ("a", "s", "reserva", "return"),
         ("s", "p", "cobrar(medio, 5000)"), ("p", "s", "aprobado", "return"), ("s", "r", "save(reserva)"),
         ("s", "c", "reserva", "return")],
        activaciones=[("s", 0, 9), ("a", 4, 5)], w=880,
    )


if __name__ == "__main__":
    for nombre, fn in (("monolito", fig_monolito), ("horizontal", fig_horizontal), ("cluster", fig_cluster), ("especializar", fig_especializar), ("p_solucion", fig_p_solucion), ("p_errores", fig_p_errores), ("p_secuencia", fig_p_secuencia),):
        fn().save(os.path.join(OUT, nombre + ".svg"))
        print(nombre)
