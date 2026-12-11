"""Figuras del apunte de C02 con la estética de la cátedra. Se ejecuta desde scripts/docx/build.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts", "docx"))
from catedra import *  # noqa: E402,F401,F403

OUT = os.path.join(os.path.dirname(__file__), "figuras")
os.makedirs(OUT, exist_ok=True)


def simple(s, key, x, y, w, nombre):
    """Clase con los compartimentos suprimidos: solo el nombre."""
    s.boxes[key] = (x, y, w, 38)
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="38" fill="url(#rosa)" stroke="{BORDE}" stroke-width="2"/>')
    s.text(x + w / 2, y + 24, nombre, bold=True, anchor="middle", halo=False)


def abajo(s, key, f=0.5):
    x, y, w, h = s.boxes[key]
    return (x + w * f, y + h)


def arriba(s, key, f=0.5):
    x, y, w, h = s.boxes[key]
    return (x + w * f, y)


def grupo(s, hijos, destino, dashed=True):
    """Varias subclases o realizaciones hacia un mismo destino, con una barra común."""
    pts = [arriba(s, k) for k in hijos]
    bus = (min(p[1] for p in pts) + destino[1]) / 2
    for x, y in pts:
        s.line([(x, y), (x, bus)], dashed=dashed, color=BORDE, width=2)
    xs = [p[0] for p in pts] + [destino[0]]
    s.line([(min(xs), bus), (max(xs), bus)], dashed=dashed, color=BORDE, width=2)
    s.line([(destino[0], bus), destino], dashed=dashed, color=BORDE, width=2, end="tri")


def realiza(s, x0, y0, x1, y1):
    s.line([(x0, y0), (x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2), (x1, y1)], dashed=True, color=BORDE, width=2, end="tri")


def hereda(s, x0, y0, x1, y1):
    s.line([(x0, y0), (x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2), (x1, y1)], color=BORDE, width=2, end="tri")


def conoce(s, a, b, mult=None):
    s.line([a, b], color=BORDE, width=2, end="abierta")
    if mult:
        s.text(b[0] - 14, b[1] - 8, mult, size=14, bold=True, anchor="end")


def depende(s, a, b):
    s.line([a, b], dashed=True, color=BORDE, width=1.8, end="abierta")


def fig_repaso():
    s = Svg(760, 230)
    s.class_box("mp", 70, 10, 220, "MedioDePago", [], ["+ pagar(monto): Boolean"], stereotype="interface")
    simple(s, "t", 10, 170, 140, "Tarjeta")
    simple(s, "e", 210, 170, 140, "Efectivo")
    grupo(s, ["t", "e"], abajo(s, "mp"))
    s.class_box("em", 470, 10, 220, "Empleado", ["- sueldoBase: Decimal"], ["+ sueldo(): Decimal"], abstract=True)
    simple(s, "v", 410, 170, 140, "Vendedor")
    simple(s, "g", 610, 170, 140, "Gerente")
    grupo(s, ["v", "g"], abajo(s, "em"), dashed=False)
    return s


def fig_strategy():
    s = Svg(760, 280)
    s.class_box("p", 10, 20, 230, "Pedido", ["- envio: Envio"], ["+ costoEnvio(): Decimal", "+ setEnvio(e: Envio): void"])
    s.class_box("e", 400, 20, 290, "Envio", [], ["+ costo(p: Pedido): Decimal"], stereotype="interface")
    conoce(s, (240, 70), (400, 70), "1")
    for x, n in ((300, "EnvioMoto"), (450, "EnvioCorreo"), (600, "EnvioDrone")):
        simple(s, n, x, 220, 140, n)
    grupo(s, ["EnvioMoto", "EnvioCorreo", "EnvioDrone"], abajo(s, "e"))
    return s


def estado(s, x, y, w, nombre):
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="16" fill="url(#rosa)" stroke="{BORDE}" stroke-width="2"/>')
    s.text(x + w / 2, y + 27, nombre, bold=True, anchor="middle", halo=False)


def fig_estados():
    s = Svg(760, 210)
    s.add(f'<circle cx="16" cy="62" r="9" fill="{LINEA}"/>')
    estado(s, 45, 40, 125, "Pendiente")
    estado(s, 230, 40, 135, "Confirmado")
    estado(s, 425, 40, 135, "Despachado")
    estado(s, 615, 40, 135, "Entregado")
    estado(s, 230, 160, 135, "Cancelado")
    flecha(s, (25, 62), (45, 62))
    flecha(s, (170, 62), (230, 62), "confirmar()", ty=50)
    flecha(s, (365, 62), (425, 62), "despachar()", ty=50)
    flecha(s, (560, 62), (615, 62), "entregar()", ty=50)
    s.line([(107, 84), (107, 182), (230, 182)], width=1.6, end="abiertaN")
    s.text(117, 140, "cancelar()", size=13, italic=True)
    flecha(s, (297, 84), (297, 160), "cancelar()", tx=307, ty=128, anchor="start")
    return s


def fig_state():
    s = Svg(760, 300)
    s.class_box("p", 10, 20, 250, "Pedido", ["- estado: EstadoPedido"], ["+ cancelar(): void", "+ setEstado(e: EstadoPedido): void"])
    s.class_box("e", 420, 10, 260, "EstadoPedido", [], ["+ confirmar(p: Pedido): void", "+ despachar(p: Pedido): void", "+ cancelar(p: Pedido): void"], stereotype="interface")
    conoce(s, (260, 70), (420, 70), "1")
    xs = ((150, "Pendiente"), (300, "Confirmado"), (450, "Despachado"), (600, "Cancelado"))
    for x, n in xs:
        simple(s, n, x, 245, 135, n)
    grupo(s, [n for _, n in xs], abajo(s, "e"))
    return s


def fig_facade():
    s = Svg(760, 260)
    simple(s, "c", 10, 111, 170, "PedidoController")
    s.class_box("g", 250, 90, 200, "GestorDePedidos", [], ["+ confirmar(pedidoId): void"])
    conoce(s, (180, 130), (250, 130))
    s.add(f'<rect x="510" y="8" width="240" height="244" fill="none" stroke="#9a9a9a" stroke-width="1.6" stroke-dasharray="8 6"/>')
    s.text(520, 28, "Subsistemas", italic=True, size=13, color="#555", halo=False)
    for k, n in enumerate(("Stock", "Pagos", "Facturación", "Envíos")):
        y = 42 + k * 54
        simple(s, n, 560, y, 160, n)
        depende(s, (450, 125 + (k - 1.5) * 12), (560, y + 19))
    return s


def fig_adapter():
    s = Svg(760, 262)
    simple(s, "p", 10, 38, 130, "Pedido")
    s.class_box("e", 250, 10, 250, "Envio", [], ["+ costo(p: Pedido): Decimal"], stereotype="interface")
    conoce(s, (140, 57), (250, 57))
    s.class_box("a", 250, 170, 250, "EnvioCorreoVeloz", [], ["+ costo(p: Pedido): Decimal"])
    s.line([arriba(s, "a"), abajo(s, "e")], dashed=True, color=BORDE, width=2, end="tri")
    s.class_box("api", 560, 170, 190, "CorreoVelozApi", [], ["+ cotizar(cp, gramos): Tarifa"])
    conoce(s, (500, 206), (560, 206))
    return s


if __name__ == "__main__":
    for nombre, fn in (("repaso", fig_repaso), ("strategy", fig_strategy), ("estados", fig_estados), ("state", fig_state),
                       ("facade", fig_facade), ("adapter", fig_adapter)):
        fn().save(os.path.join(OUT, nombre + ".svg"))
        print(nombre)
