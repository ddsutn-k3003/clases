"""Figuras del apunte de «diseno-por-capas-1» con la estética de la cátedra. Se ejecuta desde scripts/docx/build.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts", "docx"))
from catedra import *  # noqa: E402,F401,F403

OUT = os.path.join(os.path.dirname(__file__), "figuras")
os.makedirs(OUT, exist_ok=True)


def simple(s, key, x, y, w, nombre):
    s.boxes[key] = (x, y, w, 38)
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="38" fill="url(#rosa)" stroke="{BORDE}" stroke-width="2"/>')
    s.text(x + w / 2, y + 24, nombre, bold=True, anchor="middle", halo=False)


def fig_niveles():
    s = Svg(760, 220)
    for k, (nivel, comp) in enumerate((("Nivel de presentación", "Navegador"), ("Nivel de lógica", "Aplicación"), ("Nivel de datos", None))):
        x = 10 + k * 255
        nodo(s, x, 20, 215, 180, nivel)
        if comp:
            componente(s, comp, x + 25, 95, 165, 60, comp)
        else:
            base_datos(s, "db", x + 55, 85, 105, 80, "Base")
    flecha(s, (200, 125), (290, 125), "HTTPS", ty=117)
    flecha(s, (455, 125), (575, 125), "TCP/IP", ty=117)
    return s


def fig_capas():
    s = Svg(760, 420)
    for k, nombre in enumerate(("Presentación", "Dominio", "Datos")):
        capa(s, 10, 10 + k * 100, 560, 86, nombre)
    componente(s, "ctrl", 200, 34, 200, 50, "Controlador")
    componente(s, "dom", 200, 134, 200, 50, "Modelo de dominio")
    componente(s, "repo", 120, 234, 180, 50, "Repositorio")
    componente(s, "cli", 340, 234, 180, 50, "Cliente / Proxy")
    s.add('<rect x="600" y="10" width="150" height="286" fill="#f3f3f3" stroke="#9a9a9a" stroke-width="1.6"/>')
    s.text(675, 40, "Transversales", italic=True, size=13, color="#555", anchor="middle", halo=False)
    for k, t in enumerate(("Seguridad", "Concurrencia", "Sesión")):
        s.text(675, 120 + k * 50, t, bold=True, size=14, anchor="middle", halo=False)
    base_datos(s, "db", 160, 330, 100, 74, "Base")
    componente(s, "ext", 340, 340, 180, 56, "Sistema externo", punteado=True)
    flecha(s, (300, 84), (300, 134))
    flecha(s, (260, 184), (210, 234))
    flecha(s, (340, 184), (430, 234))
    flecha(s, (210, 284), (210, 330))
    flecha(s, (430, 284), (430, 340))
    return s


def fig_web():
    s = Svg(760, 330)
    for k, (nombre, h) in enumerate((("Presentación", 80), ("Dominio", 100), ("Datos", 90))):
        capa(s, 10, (10, 105, 220)[k], 740, h, nombre)
    componente(s, "nav", 150, 30, 160, 50, "Navegador")
    componente(s, "ctrl", 430, 30, 210, 50, "CarritoController")
    simple(s, "car", 150, 145, 130, "Carrito")
    simple(s, "ite", 350, 145, 100, "Item")
    simple(s, "pro", 520, 145, 130, "Producto")
    s.line([(280, 164), (350, 164)], color=BORDE, width=2, start="rombo")
    s.text(342, 156, "*", size=16, bold=True, anchor="end")
    s.line([(450, 164), (520, 164)], color=BORDE, width=2, end="abierta")
    s.text(506, 156, "1", size=14, bold=True, anchor="end")
    componente(s, "repo", 470, 250, 210, 50, "CarritoRepository")
    base_datos(s, "db", 330, 240, 80, 66, "Base")
    flecha(s, (310, 55), (430, 55), "HTTP", ty=48)
    flecha(s, (450, 80), (250, 145))
    s.line([(640, 55), (720, 55), (720, 275), (680, 275)], width=1.6, end="abiertaN")
    flecha(s, (470, 275), (410, 275))
    return s


def fig_persistencia():
    s = Svg(760, 150)
    s.class_box("ar", 10, 20, 250, "Pedido", ["- fecha: Fecha"], ["+ save(): void", "+ find(id): Pedido"])
    s.add(f'<line x1="22" y1="{20 + 34 + 32 + 22 + 20 + 3}" x2="148" y2="{20 + 34 + 32 + 22 + 20 + 3}" stroke="{TEXTO}" stroke-width="1"/>')
    s.text(135, 14, "Active Record", italic=True, size=13, anchor="middle", color="#555", halo=False)
    s.class_box("p", 360, 20, 150, "Pedido", ["- fecha: Fecha"])
    s.class_box("r", 570, 20, 180, "PedidoRepository", [], ["+ save(p: Pedido): void", "+ findById(id): Pedido"])
    s.line([(570, 60), (510, 60)], dashed=True, color=BORDE, width=1.8, end="abierta")
    s.text(555, 14, "Data Mapper", italic=True, size=13, anchor="middle", color="#555", halo=False)
    return s


if __name__ == "__main__":
    for nombre, fn in (("niveles", fig_niveles), ("capas", fig_capas), ("web", fig_web), ("persistencia", fig_persistencia),):
        fn().save(os.path.join(OUT, nombre + ".svg"))
        print(nombre)
