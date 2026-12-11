"""Figuras del apunte y de la práctica de C04 con la estética de la cátedra. Se ejecuta desde scripts/docx/build.py."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts", "docx"))
from catedra import *  # noqa: E402,F401,F403

OUT = os.path.join(os.path.dirname(__file__), "figuras")
os.makedirs(OUT, exist_ok=True)


def fig_capas():
    s = Svg(760, 470)
    bandas = ("Presentación", "Controladores", "Servicios", "Dominio", "Datos")
    for k, b in enumerate(bandas):
        capa(s, 10, 10 + k * 92, 740, 80, b)
    cliente(s, "nav", 290, 28, 180, 46, "Navegador")
    componente(s, "ctrl", 280, 120, 200, 46, "ReservaController")
    componente(s, "svc", 280, 212, 200, 46, "ReservaService", resaltado=True)
    componente(s, "dom", 130, 304, 200, 46, "Agenda, Reserva")
    componente(s, "rep", 440, 396, 200, 46, "ReservaRepository")
    base_datos(s, "db", 670, 386, 70, 62, "Base")
    flecha(s, (380, 74), (380, 120))
    flecha(s, (380, 166), (380, 212))
    flecha(s, (330, 258), (260, 304))
    flecha(s, (450, 258), (520, 396))
    flecha(s, (640, 419), (670, 419))
    s.line([(440, 432), (230, 432), (230, 350)], dashed=True, width=1.6, end="abiertaN")
    s.text(330, 426, "instancia", italic=True, size=13, anchor="middle")
    return s


def fig_lectura():
    return secuencia(
        "VerReservas(jugadorId)",
        [dict(id="j", label="Jugador", actor=True), dict(id="c", label=":ReservaController", capa="presentación"),
         dict(id="s", label=":ReservaService", capa="servicio"), dict(id="r", label=":ReservaRepository", capa="datos")],
        [("j", "c", "GET /jugadores/7/reservas"), ("c", "s", "reservasDe(7)"), ("s", "r", "findByJugador(7)"),
         ("r", "s", "reservas", "return"), ("s", "c", "reservas", "return"), ("c", "j", "200 [ReservaDTO]", "return")],
        activaciones=[("c", 0, 5), ("s", 1, 4), ("r", 2, 3)],
    )


def fig_escritura():
    return secuencia(
        "ReservarCancha(jugadorId, canchaId, horario)",
        [dict(id="c", label=":ReservaController", capa="presentación"), dict(id="s", label=":ReservaService", capa="servicio"),
         dict(id="r", label=":ReservaRepository", capa="datos"), dict(id="a", label=":Agenda", capa="dominio")],
        [("c", "s", "reservar(7, 3, sáb 18 h)"), ("s", "r", "findByCancha(3, sáb)"), ("r", "s", "reservas", "return"),
         ("s", "a", "new(cancha, reservas)", "create"), ("s", "a", "reservar(jugador, sáb 18 h)"), ("a", "s", "reserva", "return"),
         ("s", "r", "save(reserva)"), ("s", "c", "reserva", "return")],
        activaciones=[("s", 0, 7), ("a", 4, 5)],
    )


def fig_externa():
    return secuencia(
        "CobrarSeña(medioDePago)",
        [dict(id="s", label=":ReservaService", capa="servicio"), dict(id="r", label=":Reserva", capa="dominio"),
         dict(id="p", label=":EmepePagosClient", capa="datos"), dict(id="e", label="EmepePagos", capa="externo")],
        [("s", "r", "cobrarSeña(medio)"), ("r", "p", "cobrar(medio, 5000)"), ("p", "e", "POST /cobros"),
         ("e", "p", "201 aprobado", "return"), ("p", "r", "aprobado", "return"), ("r", "r", "marcarSeñada()")],
        activaciones=[("r", 0, 5), ("p", 1, 4)],
    )


def fig_hexagonal():
    s = Svg(760, 330)
    cx, cy, r = 380, 165, 125
    pts = " ".join(f"{cx + r * math.cos(math.radians(a)):.1f},{cy + r * math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))
    s.add(f'<polygon points="{pts}" fill="#fbeef0" stroke="{BORDE}" stroke-width="2"/>')
    r2 = 62
    pts2 = " ".join(f"{cx + r2 * math.cos(math.radians(a)):.1f},{cy + r2 * math.sin(math.radians(a)):.1f}" for a in range(0, 360, 60))
    s.add(f'<polygon points="{pts2}" fill="url(#rosa)" stroke="{BORDE}" stroke-width="2"/>')
    s.text(cx, cy + 5, "Dominio", bold=True, anchor="middle", halo=False)
    puertos = ((cx - 118, cy - 40), (cx + 112, cy - 40), (cx + 112, cy + 40))
    for px, py in puertos:
        s.add(f'<rect x="{px - 8}" y="{py - 8}" width="16" height="16" fill="#b4182d"/>')
    componente(s, "http", 10, cy - 66, 170, 50, "Controlador HTTP", icono=False)
    componente(s, "sql", 580, cy - 96, 170, 50, "Repositorio SQL", icono=False)
    componente(s, "mem", 580, cy - 40, 170, 50, "Repositorio en memoria", icono=False)
    componente(s, "pag", 580, cy + 40, 170, 50, "Cliente EmepePagos", icono=False)
    s.line([(180, cy - 41), (cx - 126, cy - 40)], width=1.6, end="abiertaN")
    s.line([(580, cy - 71), (cx + 120, cy - 42)], dashed=True, width=1.6, end="tri")
    s.line([(580, cy - 15), (cx + 120, cy - 38)], dashed=True, width=1.6, end="tri")
    s.line([(580, cy + 65), (cx + 120, cy + 42)], dashed=True, width=1.6, end="tri")
    s.text(cx, 318, "Los cuadrados rojos son puertos: interfaces que define el dominio.", italic=True, size=13, color="#555", anchor="middle", halo=False)
    return s


def fig_clean():
    s = Svg(560, 330)
    cx, cy = 200, 165
    capas_c = ((155, "#f1f1f1", "Frameworks y drivers"), (115, "#e6f0f8", "Adaptadores"), (75, "#fbeef0", "Casos de uso"), (38, "#f1d0d3", "Entidades"))
    for r, f, n in capas_c:
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="{BORDE}" stroke-width="1.8"/>')
    for (r, _, n), (r2, _, _) in zip(capas_c, capas_c[1:] + ((0, 0, 0),)):
        y = cy - r2 - 10 if r2 else cy + 5
        s.text(cx, y, n, bold=True, size=13, anchor="middle", halo=False)
    s.line([(470, cy), (cx + 42, cy)], color="#b4182d", width=2, end="abiertaN")
    s.text(470, cy - 12, "dependencias", italic=True, size=13, anchor="end", halo=False)
    return s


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
    s = Svg(760, 240)
    cliente(s, "j", 10, 30, 170, 50, "Jugadores")
    cliente(s, "a", 10, 160, 170, 50, "Administración")
    cluster(s, "cj", 250, 26, 250, 58, "App jugadores")
    componente(s, "ca", 250, 156, 250, 58, "App administración")
    base_datos(s, "db", 640, 80, 100, 80, "Base")
    flecha(s, (180, 55), (250, 55))
    flecha(s, (180, 185), (250, 185))
    flecha(s, (500, 55), (640, 110))
    flecha(s, (500, 185), (640, 140))
    return s


# ---------- práctica ----------
def fig_p_solucion():
    s = Svg(760, 260)
    cliente(s, "j", 10, 40, 170, 50, "Jugadores")
    cliente(s, "a", 10, 170, 170, 50, "Administración")
    componente(s, "rp", 225, 100, 130, 60, "Enrutador", "proxy inverso", icono=False)
    cluster(s, "cj", 410, 30, 220, 58, "App reservas")
    componente(s, "ca", 410, 170, 220, 58, "App reportes")
    base_datos(s, "db", 670, 90, 80, 80, "Base")
    flecha(s, (180, 65), (225, 120))
    flecha(s, (180, 195), (225, 140))
    flecha(s, (355, 120), (410, 60), "/app", tx=372, ty=82)
    flecha(s, (355, 140), (410, 199), "/admin", tx=362, ty=186)
    flecha(s, (630, 60), (670, 115))
    flecha(s, (630, 199), (670, 150))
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
    figs = (("capas", fig_capas), ("lectura", fig_lectura), ("escritura", fig_escritura), ("externa", fig_externa),
            ("hexagonal", fig_hexagonal), ("clean", fig_clean), ("monolito", fig_monolito), ("horizontal", fig_horizontal),
            ("cluster", fig_cluster), ("especializar", fig_especializar),
            ("p_solucion", fig_p_solucion), ("p_errores", fig_p_errores), ("p_secuencia", fig_p_secuencia))
    for nombre, fn in figs:
        fn().save(os.path.join(OUT, nombre + ".svg"))
        print(nombre)
