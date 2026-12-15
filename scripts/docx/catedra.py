"""Diagramas UML con la estética de los documentos de la cátedra (SVG).

Paleta: elementos con degradé rosado y borde #7a5f6a, texto #222, notas y marcos grises,
callouts numerados en azul #1f4e79. El texto lleva halo blanco hecho con dos elementos text.
"""
from xml.sax.saxutils import escape

FONT = "Liberation Sans, Helvetica, Arial, sans-serif"
BORDE = "#7a5f6a"
TEXTO = "#222"
LINEA = "#222"
GRIS = "#6f6f6f"


class Svg:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.parts = []
        self.boxes = {}

    # ---------- primitivas ----------
    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=15, bold=False, italic=False, anchor="start", underline=False, color=TEXTO, halo=True):
        attrs = (
            f'x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{"700" if bold else "400"}" font-style="{"italic" if italic else "normal"}"'
            + (' text-decoration="underline"' if underline else "")
        )
        s = escape(s)
        if halo:
            self.add(f'<text {attrs} fill="#fff" stroke="#fff" stroke-width="5" stroke-linejoin="round">{s}</text>')
        self.add(f'<text {attrs} fill="{color}">{s}</text>')

    def line(self, pts, dashed=False, color=LINEA, width=1.6, start=None, end=None):
        d = "M" + " L".join(f"{x} {y}" for x, y in pts)
        extra = ' stroke-dasharray="8 6"' if dashed else ""
        ms = f' marker-start="url(#{start})"' if start else ""
        me = f' marker-end="url(#{end})"' if end else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}{ms}{me}/>')

    # ---------- clases y objetos ----------
    def class_box(self, key, x, y, w, name, attrs=(), methods=(), stereotype=None, abstract=False, obj=False):
        head = 34 + (14 if stereotype else 0)
        line_h = 20

        def comp(n):
            return 14 if n == 0 else 12 + n * line_h

        ha, hm = comp(len(attrs)), comp(len(methods))
        if obj:
            hm = 0
        h = head + ha + hm
        self.boxes[key] = (x, y, w, h)
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#rosa)" stroke="{BORDE}" stroke-width="2"/>')
        self.add(f'<line x1="{x}" y1="{y + head}" x2="{x + w}" y2="{y + head}" stroke="{BORDE}" stroke-width="2"/>')
        if not obj:
            self.add(f'<line x1="{x}" y1="{y + head + ha}" x2="{x + w}" y2="{y + head + ha}" stroke="{BORDE}" stroke-width="2"/>')
        cy = y + 22
        if stereotype:
            self.text(x + w / 2, y + 17, f"«{stereotype}»", size=13, italic=True, anchor="middle")
            cy = y + 36
        self.text(x + w / 2, cy, name, bold=True, anchor="middle", underline=obj, italic=abstract)
        for i, a in enumerate(attrs):
            self.text(x + 8, y + head + 22 + i * line_h - 2, a, size=14)
        for i, m in enumerate(methods):
            self.text(x + 8, y + head + ha + 22 + i * line_h - 2, m, size=14)
        return self.boxes[key]

    # ---------- dibujo final ----------
    def defs(self):
        return f"""<defs>
<linearGradient id="rosa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdf3f3"/><stop offset="1" stop-color="#f1d0d3"/></linearGradient>
<linearGradient id="celeste" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6f2fa"/><stop offset="1" stop-color="#c3def0"/></linearGradient>
<linearGradient id="rosaClaro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdf3f3"/><stop offset="1" stop-color="#f7e6e7"/></linearGradient>
<marker id="tri" viewBox="0 0 20 20" refX="19" refY="10" markerWidth="20" markerHeight="20" orient="auto" markerUnits="userSpaceOnUse"><path d="M2 2 L19 10 L2 18 Z" fill="#fff" stroke="{BORDE}" stroke-width="1.8"/></marker>
<marker id="rombo" viewBox="0 0 24 16" refX="1" refY="8" markerWidth="24" markerHeight="16" orient="auto" markerUnits="userSpaceOnUse"><path d="M1 8 L12 1.5 L23 8 L12 14.5 Z" fill="{BORDE}" stroke="{BORDE}" stroke-width="1.5"/></marker>
<marker id="romboVacio" viewBox="0 0 24 16" refX="1" refY="8" markerWidth="24" markerHeight="16" orient="auto" markerUnits="userSpaceOnUse"><path d="M1 8 L12 1.5 L23 8 L12 14.5 Z" fill="#fff" stroke="{BORDE}" stroke-width="1.8"/></marker>
<marker id="abierta" viewBox="0 0 16 16" refX="15" refY="8" markerWidth="16" markerHeight="16" orient="auto" markerUnits="userSpaceOnUse"><path d="M1 1.5 L15 8 L1 14.5" fill="none" stroke="{BORDE}" stroke-width="1.8"/></marker>
<marker id="sync" viewBox="0 0 16 14" refX="15" refY="7" markerWidth="16" markerHeight="14" orient="auto" markerUnits="userSpaceOnUse"><path d="M1 1 L15 7 L1 13 Z" fill="{LINEA}"/></marker>
<marker id="abiertaN" viewBox="0 0 16 16" refX="15" refY="8" markerWidth="16" markerHeight="16" orient="auto" markerUnits="userSpaceOnUse"><path d="M1 1.5 L15 8 L1 14.5" fill="none" stroke="{LINEA}" stroke-width="1.8"/></marker>
</defs>"""

    def render(self):
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" font-family="{FONT}">'
            f'<rect width="{self.w}" height="{self.h}" fill="#fff"/>{self.defs()}' + "".join(self.parts) + "</svg>"
        )

    def save(self, path):
        with open(path, "w", encoding="utf8") as f:
            f.write(self.render())


# ---------- diagramas de secuencia ----------
def actor(svg, x, y, nombre):
    """Figura de palo con la cabeza en y; el nombre va debajo."""
    c = BORDE
    svg.add(f'<circle cx="{x}" cy="{y + 9}" r="9" fill="url(#rosa)" stroke="{c}" stroke-width="2"/>')
    svg.add(f'<path d="M{x} {y + 18} L{x} {y + 42} M{x - 15} {y + 27} L{x + 15} {y + 27} M{x} {y + 42} L{x - 13} {y + 60} M{x} {y + 42} L{x + 13} {y + 60}" stroke="{c}" stroke-width="2" fill="none"/>')
    svg.text(x, y + 78, nombre, bold=True, anchor="middle")


def cabecera(svg, x, y, texto, w=None):
    w = w or (len(texto) * 8.6 + 28)
    size = min(15, (w - 12) / (len(texto) * 0.58))
    svg.add(f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="32" fill="url(#rosa)" stroke="{BORDE}" stroke-width="2"/>')
    svg.text(x, y + 21, texto, size=round(size, 1), bold=True, anchor="middle", halo=False)


def marco_sd(svg, nombre, x=8, y=8, w=None, h=None):
    w = w or svg.w - 16
    h = h or svg.h - 16
    svg.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#555" stroke-width="2"/>')
    pw = len(nombre) * 8.4 + 44
    svg.add(f'<path d="M{x} {y} L{x + pw} {y} L{x + pw} {y + 16} L{x + pw - 14} {y + 30} L{x} {y + 30} Z" fill="#f3e4e6" stroke="#555" stroke-width="2"/>')
    svg.text(x + 12, y + 21, f"sd {nombre}", bold=True, halo=False)


def linea_vida(svg, x, y0, y1):
    svg.add(f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{GRIS}" stroke-width="1.6" stroke-dasharray="8 6"/>')


def activacion(svg, x, y0, y1):
    svg.add(f'<rect x="{x - 6}" y="{y0}" width="12" height="{y1 - y0}" fill="#f7e6e7" stroke="{BORDE}" stroke-width="1.6"/>')


def mensaje(svg, x0, x1, y, texto, tipo="sync"):
    """x0 y x1 ya están desplazados al borde de la activación."""
    if tipo == "sync":
        svg.line([(x0, y), (x1, y)], end="sync")
    elif tipo == "return":
        svg.line([(x0, y), (x1, y)], dashed=True, end="abiertaN")
    else:
        svg.line([(x0, y), (x1, y)], end="abiertaN")
    svg.text((x0 + x1) / 2, y - 8, texto, anchor="middle")


def fragmento(svg, x, y, w, h, op, guarda):
    svg.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#555" stroke-width="1.8"/>')
    ow = len(op) * 9 + 26
    svg.add(f'<path d="M{x} {y} L{x + ow} {y} L{x + ow} {y + 12} L{x + ow - 11} {y + 24} L{x} {y + 24} Z" fill="#f3e4e6" stroke="#555" stroke-width="1.8"/>')
    svg.text(x + 9, y + 17, op, bold=True, halo=False)
    svg.text(x + ow + 8, y + 17, guarda)


def callout(svg, x, y, n):
    svg.add(f'<circle cx="{x}" cy="{y}" r="11" fill="#1f4e79"/>')
    svg.add(f'<text x="{x}" y="{y + 5}" font-size="14" font-weight="700" text-anchor="middle" fill="#fff">{n}</text>')


# ---------- arquitectura: nodos, componentes, bases, capas ----------
def nodo(svg, x, y, w, h, nombre, estereotipo=None):
    """Nodo de despliegue: caja 3D celeste con el nombre arriba a la izquierda."""
    d = 12
    svg.add(f'<path d="M{x} {y + d} L{x + d} {y} L{x + w + d} {y} L{x + w + d} {y + h - d} L{x + w} {y + h} Z" fill="#cfe4f3" stroke="#5b8db0" stroke-width="1.8"/>')
    svg.add(f'<path d="M{x + w} {y + d} L{x + w + d} {y}" stroke="#5b8db0" stroke-width="1.8"/>')
    svg.add(f'<rect x="{x}" y="{y + d}" width="{w}" height="{h - d}" fill="url(#celeste)" stroke="#5b8db0" stroke-width="1.8"/>')
    ty = y + d + 20
    if estereotipo:
        svg.text(x + 10, ty, f"«{estereotipo}»", size=12, italic=True, halo=False)
        ty += 17
    svg.text(x + 10, ty, nombre, bold=True, size=14, halo=False)


def componente(svg, key, x, y, w, h, nombre, estereotipo=None, resaltado=False, punteado=False, icono=True):
    """Componente: rectángulo rosado con el ícono de componente arriba a la derecha."""
    svg.boxes[key] = (x, y, w, h)
    fill = "#f6cfd5" if resaltado else "url(#rosa)"
    stroke = "#b4182d" if resaltado else BORDE
    dash = ' stroke-dasharray="7 5"' if punteado else ""
    svg.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill if not punteado else "#fff"}" stroke="{stroke}" stroke-width="2"{dash}/>')
    if icono and not punteado:
        ix, iy = x + w - 24, y + 8
        svg.add(f'<rect x="{ix}" y="{iy}" width="14" height="17" fill="#fff" stroke="{BORDE}" stroke-width="1.3"/>')
        for k in (3, 10):
            svg.add(f'<rect x="{ix - 4}" y="{iy + k}" width="8" height="4" fill="#fff" stroke="{BORDE}" stroke-width="1.3"/>')
    cy = y + h / 2 + 5
    if estereotipo:
        svg.text(x + w / 2, cy - 9, f"«{estereotipo}»", size=12, italic=True, anchor="middle", halo=False)
        cy += 9
    svg.text(x + w / 2, cy, nombre, bold=True, anchor="middle", size=14, halo=False)


def base_datos(svg, key, x, y, w, h, nombre):
    """Base de datos como cilindro (libertad que se toma el curso sobre UML)."""
    svg.boxes[key] = (x, y, w, h)
    ry = 9
    svg.add(f'<path d="M{x} {y + ry} L{x} {y + h - ry} A{w / 2} {ry} 0 0 0 {x + w} {y + h - ry} L{x + w} {y + ry}" fill="url(#rosa)" stroke="{BORDE}" stroke-width="2"/>')
    svg.add(f'<ellipse cx="{x + w / 2}" cy="{y + ry}" rx="{w / 2}" ry="{ry}" fill="#fdf3f3" stroke="{BORDE}" stroke-width="2"/>')
    svg.text(x + w / 2, y + h / 2 + 10, nombre, bold=True, anchor="middle", size=14, halo=False)


def balanceador(svg, key, x, y, w, h, nombre="Balanceador"):
    """Balanceador de carga: rectángulo redondeado con un abanico de salida."""
    svg.boxes[key] = (x, y, w, h)
    svg.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="url(#rosa)" stroke="{BORDE}" stroke-width="2"/>')
    fx, fy = x + 22, y + h / 2
    svg.add(f'<path d="M{fx - 8} {fy} L{fx} {fy} M{fx} {fy} L{fx + 12} {fy - 9} M{fx} {fy} L{fx + 12} {fy} M{fx} {fy} L{fx + 12} {fy + 9}" stroke="{BORDE}" stroke-width="1.6" fill="none"/>')
    svg.text(x + w / 2 + 10, y + h / 2 + 5, nombre, bold=True, anchor="middle", size=14, halo=False)


def capa(svg, x, y, w, h, nombre):
    """Franja de capa: rectángulo discontinuo gris con el nombre arriba a la izquierda."""
    svg.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fafafa" stroke="#9a9a9a" stroke-width="1.6" stroke-dasharray="8 6"/>')
    svg.text(x + 10, y + 20, nombre, italic=True, size=13, color="#555", halo=False)


def flecha(svg, a, b, texto=None, dashed=False, tx=None, ty=None, anchor="middle", color=None):
    """Conector con punta abierta entre dos puntos, con rótulo opcional."""
    svg.line([a, b], dashed=dashed, color=color or LINEA, width=1.6, end="abiertaN")
    if texto:
        mx = tx if tx is not None else (a[0] + b[0]) / 2
        my = ty if ty is not None else (a[1] + b[1]) / 2 - 7
        svg.text(mx, my, texto, size=13, italic=True, anchor=anchor)


def nota(svg, x, y, w, lineas, size=13):
    h = 14 + len(lineas) * (size + 5)
    svg.add(f'<path d="M{x} {y} L{x + w - 12} {y} L{x + w} {y + 12} L{x + w} {y + h} L{x} {y + h} Z" fill="#fffbe8" stroke="#9a9a9a" stroke-width="1.4"/>')
    svg.add(f'<path d="M{x + w - 12} {y} L{x + w - 12} {y + 12} L{x + w} {y + 12}" fill="none" stroke="#9a9a9a" stroke-width="1.4"/>')
    for k, ln in enumerate(lineas):
        svg.text(x + 8, y + 18 + k * (size + 5), ln, size=size, halo=False)


# ---------- diagrama de secuencia completo ----------
def secuencia(nombre, participantes, mensajes, activaciones=(), fragmentos=(), w=760, fila=42, marco=True):
    """Arma un diagrama de secuencia completo.

    participantes: dicts con id, label y opcionalmente actor=True y capa="servicio".
    mensajes: tuplas (desde, hacia, texto, tipo) con tipo sync | return | async | create.
    activaciones: tuplas (id, desde_mensaje, hasta_mensaje).
    fragmentos: tuplas (operador, guarda, desde_mensaje, hasta_mensaje, id1, id2).
    """
    n = len(participantes)
    margen = 20
    col = (w - 2 * margen) / n
    xs = {p["id"]: margen + col * (k + 0.5) for k, p in enumerate(participantes)}
    hay_capas = any(p.get("capa") for p in participantes)
    hay_actor = any(p.get("actor") for p in participantes)
    top = 46 + (20 if hay_capas else 0) + (34 if any(p.get("actor") for p in participantes) else 0)
    creados = {m[1]: k for k, m in enumerate(mensajes) if len(m) > 3 and m[3] == "create"}

    def fy(k):
        extra = 0
        for j in range(min(k + 1, len(mensajes))):
            if len(mensajes[j]) > 3 and mensajes[j][3] == "create":
                extra += 22
                if j < k:
                    extra += 14
        return top + 32 + 40 + (24 if hay_actor else 0) + k * fila + extra

    h = fy(len(mensajes) - 1) + 50
    s = Svg(w, h)
    if marco:
        marco_sd(s, nombre)
    for p in participantes:
        x = xs[p["id"]]
        if p.get("capa"):
            s.text(x, top - 8, f"«{p['capa']}»", size=12, italic=True, anchor="middle", color="#7a1f2b")
        bw = min(col - 10, len(p["label"]) * 8.4 + 26)
        if p["id"] in creados:
            y = fy(creados[p["id"]])
            cabecera(s, x, y - 16, p["label"], bw)
            linea_vida(s, x, y + 16, h - 22)
        elif p.get("actor"):
            actor(s, x, top - 18, p["label"])
            linea_vida(s, x, top + 66, h - 22)
        else:
            cabecera(s, x, top, p["label"], bw)
            linea_vida(s, x, top + 32, h - 22)
    for f in fragmentos:
        op, guarda, a, b, p1, p2 = f
        x1 = min(xs[p1], xs[p2]) - 70
        x2 = max(xs[p1], xs[p2]) + 70
        fragmento(s, x1, fy(a) - 40, x2 - x1, fy(b) - fy(a) + 58, op, guarda)
    for pid, a, b in activaciones:
        activacion(s, xs[pid], fy(a), fy(b) + 8)

    def activo(pid, y):
        return any(q == pid and fy(a) <= y <= fy(b) + 8 for q, a, b in activaciones)

    for k, m in enumerate(mensajes):
        o, d, texto = m[0], m[1], m[2]
        tipo = m[3] if len(m) > 3 else "sync"
        y = fy(k)
        if o == d:
            x0 = xs[o] + 6
            s.line([(x0, y - 8), (x0 + 36, y - 8), (x0 + 36, y + 12), (x0 + 2, y + 12)], end="sync")
            s.text(x0 + 44, y + 2, texto, size=14)
            continue
        dr = 1 if xs[d] > xs[o] else -1
        x0 = xs[o] + dr * (6 if activo(o, y) else 0)
        if tipo == "create":
            bw = min(col - 10, len(next(p["label"] for p in participantes if p["id"] == d)) * 8.4 + 26)
            x1 = xs[d] - dr * bw / 2
            s.line([(x0, y), (x1, y)], dashed=True, end="abiertaN")
            s.text(x0 + dr * 8, y - 24, f"«create» {texto}", size=14, anchor="start" if dr > 0 else "end")
            continue
        x1 = xs[d] - dr * (6 if activo(d, y) else 0)
        mensaje(s, x0, x1, y, texto, tipo)
    return s


def cluster(svg, key, x, y, w, h, nombre):
    """LB-Cluster (notación del curso): un nodo con la anotación «LB-Cluster» arriba y el componente adentro.
    Representa N nodos con el mismo componente detrás de un balanceador. (x, y, w, h) es el componente;
    el nodo lo envuelve con 34 px arriba y 10 px a los costados y abajo."""
    d, top, pad = 12, 34, 10
    nx, ny, nw, nh = x - pad, y - top, w + 2 * pad, h + top + pad
    svg.add(f'<path d="M{nx} {ny + d} L{nx + d} {ny} L{nx + nw + d} {ny} L{nx + nw + d} {ny + nh - d} L{nx + nw} {ny + nh} Z" fill="#cfe4f3" stroke="#5b8db0" stroke-width="1.8"/>')
    svg.add(f'<path d="M{nx + nw} {ny + d} L{nx + nw + d} {ny}" stroke="#5b8db0" stroke-width="1.8"/>')
    svg.add(f'<rect x="{nx}" y="{ny + d}" width="{nw}" height="{nh - d}" fill="url(#celeste)" stroke="#5b8db0" stroke-width="1.8"/>')
    svg.text(nx + nw / 2, ny + d + 16, "LB-Cluster", size=12, italic=True, anchor="middle", halo=False)
    componente(svg, key + "_c", x, y, w, h, nombre)
    svg.boxes[key] = (nx, ny + d, nw, nh - d)


def cliente(svg, key, x, y, w, h, nombre):
    """Cliente o usuario del sistema: rectángulo blanco con un monitor."""
    svg.boxes[key] = (x, y, w, h)
    svg.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{BORDE}" stroke-width="2"/>')
    ix, iy = x + 12, y + h / 2 - 10
    svg.add(f'<rect x="{ix}" y="{iy}" width="22" height="15" rx="2" fill="none" stroke="{BORDE}" stroke-width="1.5"/>')
    svg.add(f'<path d="M{ix + 7} {iy + 20} L{ix + 15} {iy + 20} M{ix + 11} {iy + 15} L{ix + 11} {iy + 20}" stroke="{BORDE}" stroke-width="1.5"/>')
    svg.text(x + w / 2 + 14, y + h / 2 + 5, nombre, bold=True, size=14, anchor="middle", halo=False)
