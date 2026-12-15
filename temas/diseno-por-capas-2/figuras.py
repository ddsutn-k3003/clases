"""Figuras del apunte de «diseno-por-capas-2» con la estética de la cátedra. Se ejecuta desde scripts/docx/build.py."""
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


if __name__ == "__main__":
    for nombre, fn in (("capas", fig_capas), ("lectura", fig_lectura), ("escritura", fig_escritura), ("externa", fig_externa), ("hexagonal", fig_hexagonal), ("clean", fig_clean),):
        fn().save(os.path.join(OUT, nombre + ".svg"))
        print(nombre)
