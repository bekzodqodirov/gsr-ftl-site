"""Inline SVG: icon sprite, GSR hex mark, freight scene (tent truck + container train)."""

HEX_PATHS = ('<path d="M0 -50 L-43.3 -25 L-43.3 25 L-22.3 37.1 L20 12.7 L20 -5.77 L-28.3 22.1 L-33.3 19.23 L-33.3 -19.23 L10 -44.2 Z"/>'
             '<path d="M0 50 L43.3 25 L43.3 -25 L22.3 -37.1 L-20 -12.7 L-20 5.77 L28.3 -22.1 L33.3 -19.23 L33.3 19.23 L-10 44.2 Z"/>')


def hex_mark(fill="#a80a0d", w=26, h=27):
    return (f'<svg viewBox="-50 -52 100 104" width="{w}" height="{h}" fill="{fill}" aria-hidden="true" focusable="false">'
            f'{HEX_PATHS}</svg>')


ICONS = {
    "plane": '<path d="M21 12c0-.9-.8-1.5-1.7-1.5H15L10.5 3H8.6l2.3 7.5H6.4L4.6 8H3l1 4-1 4h1.6l1.8-2.5h4.5L8.6 21h1.9l4.5-7.5h4.3c.9 0 1.7-.6 1.7-1.5z"/>',
    "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5.5A2.5 2.5 0 0 1 10.5 3h3A2.5 2.5 0 0 1 16 5.5V7"/><path d="M3 13h18"/><path d="M10.5 13v2h3v-2"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/>',
    "box": '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="M3 8l9 5 9-5"/><path d="M12 13v8"/><path d="M7.5 5.5l9 5"/>',
    "whs": '<path d="M3 21V9l9-5 9 5v12"/><path d="M7 21v-8h10v8"/><path d="M7 17h10"/>',
    "tg": '<path d="M21 4 3 11.4l6.4 2.3L19 7.5l-7.7 8.1.2 4.4 3-3.2 4.6 3.4z"/>',
    "phone": '<path d="M5 4h3.5l2 5-2.4 1.6a11 11 0 0 0 5.3 5.3L15 13.5l5 2V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7.5l9 6 9-6"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "bat": '<rect x="2.5" y="8" width="16" height="8" rx="2"/><path d="M21.5 11v2"/><path d="M4 4l16 16"/>',
    "mag": '<path d="M5 3h4v8.5a3 3 0 0 0 6 0V3h4v8.5a7 7 0 0 1-14 0z"/><path d="M5 7h4M15 7h4"/>',
    "drop": '<path d="M12 3s6 6.4 6 10.8a6 6 0 0 1-12 0C6 9.4 12 3 12 3z"/>',
    "pill": '<path d="M10.3 3.7a4.8 4.8 0 0 1 6.8 6.8l-6.6 6.6a4.8 4.8 0 0 1-6.8-6.8z"/><path d="M7 10.5l6.5 6.5"/>',
    "fire": '<path d="M12 3c.8 2.9 5 4.9 5 10a5 5 0 0 1-10 0c0-2.4 1.3-4 2.4-5 .3 1.5 1 2.5 2 3 .5-3-1-5.4.6-8z"/>',
    "gem": '<path d="M6.5 4h11L21 9l-9 11L3 9z"/><path d="M3 9h18"/><path d="M9.5 4 12 9l2.5-5"/><path d="M12 20 9 9m3 11 3-11"/>',
    "drone": '<circle cx="6" cy="6" r="2.6"/><circle cx="18" cy="6" r="2.6"/><circle cx="6" cy="18" r="2.6"/><circle cx="18" cy="18" r="2.6"/><rect x="9.3" y="9.3" width="5.4" height="5.4" rx="1.4"/><path d="M8 8l1.5 1.5M16 8l-1.5 1.5M8 16l1.5-1.5M16 16l-1.5-1.5"/>',
    "ban": '<circle cx="12" cy="12" r="9"/><path d="M5.7 5.7l12.6 12.6"/>',
    "leaf": '<path d="M5 19C5 11 11 5 20 5c0 9-6 15-14 15"/><path d="M5 19l8-8"/>',
    "cam": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7l1.5-3h5L16 7"/><circle cx="12" cy="13.5" r="3.5"/>',
    "scale": '<path d="M5 20h14l-2.2-11H7.2z"/><circle cx="12" cy="5.8" r="2.3"/><path d="M12 8.1V9"/>',
    "ruler": '<rect x="2" y="7.5" width="20" height="9" rx="1.6"/><path d="M6 7.5v3.5M10 7.5v4.5M14 7.5v3.5M18 7.5v4.5"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "truck": '<path d="M2.5 6h11.5v10H2.5z"/><path d="M14 9.5h4l3 3V16h-7"/><circle cx="7" cy="17.5" r="2"/><circle cx="17.5" cy="17.5" r="2"/>',
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="M9 12h6M9 16h6"/>',
    "qr": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM18 18h3v3h-3zM14 20.5h2M20.5 14v2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
    "copy": '<rect x="8" y="8" width="13" height="13" rx="2"/><path d="M16 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h3"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".8"/>',
    "cart": '<path d="M3 4h2l2.4 11h11.2L21 7.5H6"/><circle cx="9" cy="19.5" r="1.5"/><circle cx="17" cy="19.5" r="1.5"/>',
    "bag": '<path d="M5 8h14l-1 13H6z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "pct": '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
    "stack": '<path d="M12 3 3 8l9 5 9-5z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 17l9 5 9-5"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "cash": '<rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.8"/><path d="M6 9.5v5M18 9.5v5"/>',
    "sw": '<rect x="6" y="6" width="12" height="12" rx="3"/><path d="M9 6V3h6v3M9 18v3h6v-3"/><path d="M4 4l16 16"/>',
    "shirt": '<path d="M8 3 3.5 5.5 5 10l2-.8V21h10V9.2l2 .8 1.5-4.5L16 3c-.6 1.6-2.1 2.6-4 2.6S8.6 4.6 8 3z"/>',
    "cont": '<rect x="2.5" y="6.5" width="19" height="11" rx="1"/><path d="M6.5 6.5v11M10 6.5v11M13.5 6.5v11M17 6.5v11"/>',
    "train": '<rect x="5" y="3" width="14" height="13" rx="3"/><path d="M5 10h14"/><circle cx="9" cy="13" r=".8"/><circle cx="15" cy="13" r=".8"/><path d="M8 16l-2.5 5M16 16l2.5 5M7 19h10"/>',
    "route": '<circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="6" r="2.5"/><path d="M7.5 18H15a3.5 3.5 0 0 0 0-7H9a3.5 3.5 0 0 1 0-7h7.5"/>',
    "hand": '<path d="M3 12l4-4 4 2 3-2 4 1 3 3"/><path d="M3 12l5 5c1 1 2.4 1 3.3.1l.2-.2"/><path d="M21 12l-5.5 5.5c-1 1-2.4 1-3.3.1"/><path d="M9.5 14.5l2 2M12 12.5l2.5 2.5"/>',
    "factory": '<path d="M3 21V10l5 3V10l5 3V10l5 3V5h3v16z"/><path d="M7 17h2M12 17h2M17 17h2"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.3c2 .8 3.5 2.8 3.5 5.7"/>',
    "build": '<path d="M3 21h18"/><path d="M5 21V8l7-4 7 4v13"/><path d="M9 21v-6h6v6"/><path d="M9 10h6"/>',
    "sofa": '<path d="M4 11V8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v3"/><path d="M2 13a2 2 0 0 1 4 0v2h12v-2a2 2 0 0 1 4 0v5H2z"/><path d="M5 18v2M19 18v2"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>',
    "store": '<path d="M3 9l2-5h14l2 5"/><path d="M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M5 12v9h14v-9"/><path d="M10 21v-5h4v5"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10.5" rx="2"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/>',
    "chart": '<path d="M4 20V4"/><path d="M4 20h16"/><path d="M8 16v-4M12 16V8M16 16v-6"/>',
    "wa": '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.8z"/><path d="M9 9.5c.3 2.3 2.2 4.2 4.5 4.6l1-1.1 1.6.7-.3 1.4c-3.9.3-7.4-3.2-7.1-7.1l1.4-.3.7 1.6z"/>',
}


def icon(name, cls="ic"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'


def sprite():
    syms = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items())
    return (f'<svg width="0" height="0" style="position:absolute;overflow:hidden" aria-hidden="true" focusable="false">'
            f'{syms}</svg>')


def _ridge(y_base, pts, fill):
    d = f"M0 {y_base} " + " ".join(f"L{x} {y}" for x, y in pts) + f" L1440 {y_base} Z"
    return f'<path d="{d}" fill="{fill}"/>'


def _container(x, y, w, h, fill, label):
    ribs = "".join(f'<path d="M{x + i} {y + 5}v{h - 10}" stroke="#000" stroke-opacity=".18" stroke-width="2"/>'
                   for i in range(10, int(w) - 6, 9))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{fill}"/>{ribs}'
            f'<rect x="{x}" y="{y}" width="{w}" height="5" fill="#fff" fill-opacity=".10"/>'
            f'<text x="{x + 10}" y="{y + 20}" font-family="Onest,Arial,sans-serif" font-size="11" font-weight="700" fill="#fff" fill-opacity=".85" letter-spacing="1">{label}</text>')


def _wagon(x, y):
    return (f'<rect x="{x}" y="{y}" width="176" height="9" rx="2" fill="#2c2c31"/>'
            f'<circle cx="{x + 22}" cy="{y + 15}" r="7" fill="#26262b" stroke="#3a3a40" stroke-width="2"/>'
            f'<circle cx="{x + 40}" cy="{y + 15}" r="7" fill="#26262b" stroke="#3a3a40" stroke-width="2"/>'
            f'<circle cx="{x + 136}" cy="{y + 15}" r="7" fill="#26262b" stroke="#3a3a40" stroke-width="2"/>'
            f'<circle cx="{x + 154}" cy="{y + 15}" r="7" fill="#26262b" stroke="#3a3a40" stroke-width="2"/>')


def _wheel(cx, cy):
    return (f'<circle cx="{cx}" cy="{cy}" r="15" fill="#0b0b0d"/><circle cx="{cx}" cy="{cy}" r="15" fill="none" stroke="#2c2c31" stroke-width="3"/>'
            f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="#55555c"/>')


def scene(route_labels):
    """Freight scene, 1440x320. China is on the right (east), Tashkent on the left (west): the route runs right to left.
    route_labels: list of (x, code, name) for the dashed route line at the top."""
    far = [(0, 196), (70, 170), (130, 182), (210, 132), (260, 150), (330, 104), (380, 126), (450, 92), (520, 136),
           (590, 110), (660, 150), (740, 98), (800, 122), (880, 80), (950, 118), (1020, 96), (1100, 140), (1170, 106),
           (1240, 132), (1310, 100), (1380, 128), (1440, 112)]
    near = [(0, 236), (90, 214), (180, 226), (300, 198), (420, 220), (540, 204), (660, 224), (780, 200), (900, 222),
            (1020, 206), (1140, 226), (1260, 204), (1380, 222), (1440, 214)]
    snow = "".join(f'<path d="M{x - 14} {y + 16} L{x} {y} L{x + 14} {y + 16} L{x + 6} {y + 12} L{x} {y + 18} L{x - 7} {y + 12} Z" fill="#3a3a40"/>'
                   for x, y in [(450, 92), (880, 80), (1310, 100), (330, 104), (740, 98)])
    route = []
    xs = [x for x, _, _ in route_labels] or [0]
    if route_labels:
        route.append(f'<path d="M{max(xs)} 44 H{min(xs)}" stroke="#a80a0d" stroke-width="2.5" stroke-dasharray="10 8" fill="none"/>')
    for x, code, name in route_labels:
        end = x in (min(xs), max(xs))
        route.append(f'<circle cx="{x}" cy="44" r="{7 if end else 5}" fill="{"#a80a0d" if end else "#0b0b0d"}" stroke="#a80a0d" stroke-width="2.5"/>'
                     f'<text x="{x}" y="76" text-anchor="middle" font-family="Onest,Arial,sans-serif" font-size="13" font-weight="700" '
                     f'fill="{"#ffffff" if end else "#9d9da4"}" letter-spacing="1">{code}</text>'
                     f'<text x="{x}" y="93" text-anchor="middle" font-family="Onest,Arial,sans-serif" font-size="11.5" fill="#6b6b72">{name}</text>')
    # arrow head pointing west (left)
    if route_labels:
        route.append(f'<path d="M{min(xs) + 22} 37 L{min(xs) + 12} 44 L{min(xs) + 22} 51" stroke="#a80a0d" stroke-width="2.5" fill="none"/>')
    rail_y = 258
    sleepers = "".join(f'<path d="M{x} {rail_y + 2}h10" stroke="#26262b" stroke-width="5"/>' for x in range(600, 1440, 22))
    wagons, conts = [], []
    for i, x in enumerate(range(806, 1440, 182)):
        wagons.append(_wagon(x, rail_y - 26))
        fill = "#a80a0d" if i % 2 == 0 else "#3a3a40"
        conts.append(_container(x + 4, rail_y - 96, 168, 70, fill, "GSRU"))
    loco = (f'<path d="M640 {rail_y - 26} h156 v-70 h-26 l-12 -20 h-92 l-14 20 h-12 z" fill="#2c2c31"/>'
            f'<rect x="652" y="{rail_y - 112}" width="44" height="26" rx="3" fill="#0f0f11"/>'
            f'<rect x="704" y="{rail_y - 82}" width="80" height="6" fill="#a80a0d"/>'
            f'<circle cx="668" cy="{rail_y - 11}" r="8" fill="#26262b" stroke="#3a3a40" stroke-width="2"/>'
            f'<circle cx="692" cy="{rail_y - 11}" r="8" fill="#26262b" stroke="#3a3a40" stroke-width="2"/>'
            f'<circle cx="744" cy="{rail_y - 11}" r="8" fill="#26262b" stroke="#3a3a40" stroke-width="2"/>'
            f'<circle cx="768" cy="{rail_y - 11}" r="8" fill="#26262b" stroke="#3a3a40" stroke-width="2"/>')
    road_y = 304
    truck = (
        # trailer (tent), cab on the left: the truck drives west
        f'<rect x="236" y="{road_y - 128}" width="360" height="98" rx="4" fill="#e9e9ec"/>'
        f'<rect x="236" y="{road_y - 128}" width="360" height="10" rx="2" fill="#c8c8ce"/>'
        + "".join(f'<path d="M{x} {road_y - 118}v88" stroke="#c8c8ce" stroke-width="2"/>' for x in range(276, 596, 40)) +
        f'<rect x="236" y="{road_y - 46}" width="360" height="16" fill="#a80a0d"/>'
        f'<svg x="262" y="{road_y - 108}" width="44" height="46" viewBox="-50 -52 100 104" fill="#a80a0d">{HEX_PATHS}</svg>'
        f'<text x="318" y="{road_y - 74}" font-family="Onest,Arial,sans-serif" font-size="30" font-weight="800" fill="#111113" letter-spacing="-.5">GSR FTL</text>'
        f'<rect x="232" y="{road_y - 30}" width="368" height="10" fill="#26262b"/>'
        # cab
        f'<path d="M128 {road_y - 20} V{road_y - 92} q0 -18 18 -22 l56 -8 q14 0 18 14 l6 26 V{road_y - 20} z" fill="#a80a0d"/>'
        f'<path d="M146 {road_y - 106} l48 -7 q10 0 13 10 l4 22 h-65 z" fill="#0f0f11"/>'
        f'<rect x="122" y="{road_y - 34}" width="112" height="14" rx="3" fill="#26262b"/>'
        f'<rect x="126" y="{road_y - 48}" width="8" height="12" rx="2" fill="#f4f4f5" fill-opacity=".85"/>'
        + _wheel(166, road_y - 14) + _wheel(300, road_y - 14) + _wheel(336, road_y - 14) + _wheel(520, road_y - 14) + _wheel(556, road_y - 14))
    return (f'<svg viewBox="0 0 1440 320" preserveAspectRatio="xMidYMax slice" role="img" aria-hidden="true" focusable="false">'
            + _ridge(320, far, "#151518") + snow + _ridge(320, near, "#111114") +
            "".join(route) +
            f'<rect x="600" y="{rail_y}" width="840" height="4" fill="#2c2c31"/>{sleepers}' + loco + "".join(wagons) + "".join(conts) +
            f'<rect x="0" y="{road_y}" width="1440" height="16" fill="#0d0d0f"/>'
            + "".join(f'<path d="M{x} {road_y + 8}h36" stroke="#2c2c31" stroke-width="3"/>' for x in range(20, 1440, 80))
            + truck + '</svg>')
