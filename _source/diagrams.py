"""Inline SVG technical diagrams and the India coverage map.

All styling comes from CSS classes (dg-*), so the SVG works under the
site's strict Content-Security-Policy (no inline style attributes).
Each diagram is an accessible image: role="img" with <title> and <desc>.
"""
from html import escape
import india_map as IM

# ---------------------------------------------------------------------
# Small drawing helpers
# ---------------------------------------------------------------------
def _t(x, y, text, cls="dg-label", anchor="start"):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{anchor}">{escape(text)}</text>'


def _lines(x, y, lines, cls="dg-label", anchor="start", gap=17):
    return "".join(_t(x, y + i * gap, s, cls, anchor) for i, s in enumerate(lines))


def _box(x, y, w, h, title, sub=None, cls="dg-box", rx=6):
    out = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'
    cy = y + h / 2 + (0 if sub else 5)
    out += _t(x + w / 2, cy - (6 if sub else 0), title, "dg-title", "middle")
    if sub:
        out += _t(x + w / 2, cy + 13, sub, "dg-small", "middle")
    return out


def _arrow(x1, y1, x2, y2, mid, cls="dg-flow"):
    return f'<path class="{cls}" d="M{x1} {y1} L{x2} {y2}" marker-end="url(#{mid})"/>'


def _leader(x1, y1, x2, y2):
    return f'<path class="dg-leader" d="M{x1} {y1} L{x2} {y2}"/><circle class="dg-dot" cx="{x1}" cy="{y1}" r="3"/>'


def _svg(uid, title, desc, w, h, body):
    marker = (f'<defs><marker id="{uid}-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
              f'<path class="dg-arrowhead" d="M0 0 L10 5 L0 10 z"/></marker></defs>')
    return (f'<svg class="diagram" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{uid}-t {uid}-d" focusable="false">'
            f'<title id="{uid}-t">{escape(title)}</title><desc id="{uid}-d">{escape(desc)}</desc>{marker}{body}</svg>')


# ---------------------------------------------------------------------
# 1. Conference room, plan view
# ---------------------------------------------------------------------
def video_room():
    uid = "dg-video"
    b = []
    b.append('<rect class="dg-wall" x="30" y="40" width="430" height="330" rx="4"/>')
    # display wall
    b.append('<rect class="dg-device" x="140" y="44" width="95" height="10" rx="2"/><rect class="dg-device" x="255" y="44" width="95" height="10" rx="2"/>')
    b.append('<rect class="dg-accent" x="235" y="58" width="20" height="10" rx="2"/><circle class="dg-lens" cx="245" cy="63" r="2.5"/>')
    # speakers
    b.append('<rect class="dg-device" x="118" y="46" width="14" height="8" rx="2"/><rect class="dg-device" x="358" y="46" width="14" height="8" rx="2"/>')
    # table and chairs
    b.append('<rect class="dg-table" x="185" y="130" width="120" height="190" rx="18"/>')
    for i in range(5):
        y = 145 + i * 34
        b.append(f'<rect class="dg-chair" x="160" y="{y}" width="18" height="22" rx="5"/><rect class="dg-chair" x="312" y="{y}" width="18" height="22" rx="5"/>')
    b.append('<rect class="dg-chair" x="234" y="327" width="22" height="18" rx="5"/>')
    # ceiling microphones (dashed pickup zones)
    b.append('<circle class="dg-zone" cx="245" cy="180" r="44"/><circle class="dg-zone" cx="245" cy="270" r="44"/>')
    b.append('<circle class="dg-device" cx="245" cy="180" r="7"/><circle class="dg-device" cx="245" cy="270" r="7"/>')
    # touch panel and laptop
    b.append('<rect class="dg-accent" x="236" y="298" width="18" height="12" rx="2"/>')
    b.append('<rect class="dg-device" x="268" y="210" width="26" height="18" rx="2"/>')
    b.append('<path class="dg-wireless" d="M281 208 Q 300 120 300 58"/>')
    # rack and cable route
    b.append('<rect class="dg-device" x="38" y="300" width="44" height="62" rx="3"/>')
    b.append('<path class="dg-cable" d="M82 330 L110 330 L110 70 L140 70"/>')
    # leaders and labels on the right
    labels = [
        (300, 49, 490, 52, ["Two displays"]),
        (255, 63, 490, 92, ["Auto-framing camera", "follows whoever is speaking"]),
        (289, 180, 490, 150, ["Ceiling microphones", "no cables on the table"]),
        (294, 219, 490, 210, ["Wireless sharing", "from any laptop"]),
        (254, 304, 490, 270, ["Touch panel", "one tap to join Teams, Zoom or Webex"]),
        (82, 352, 490, 335, ["Equipment rack", "codec, amplifier, network switch"]),
    ]
    for x1, y1, x2, y2, lines in labels:
        b.append(_leader(x1, y1, x2 - 8, y2 - 5))
        b.append(_lines(x2, y2, lines[:1], "dg-title"))
        if len(lines) > 1:
            b.append(_lines(x2, y2 + 17, lines[1:], "dg-small"))
    b.append(_t(30, 26, "Conference room, 10 seats, plan view", "dg-caption"))
    return _svg(uid, "Plan of a 10-seat video conference room",
                "Two displays with an auto-framing camera between them, ceiling microphones over a ten-seat table, "
                "wireless laptop sharing, a touch panel to join Teams, Zoom or Webex calls, and an equipment rack "
                "with the codec, amplifier and network switch.", 760, 390, "".join(b))


# ---------------------------------------------------------------------
# 2. Unified communications topology
# ---------------------------------------------------------------------
def uc_topology():
    uid = "dg-uc"
    a = f"{uid}-a"
    b = []
    left = ["Desk phones", "Laptop softphones", "Mobile app", "Meeting rooms"]
    for i, s in enumerate(left):
        y = 40 + i * 78
        b.append(_box(20, y, 170, 52, s))
        b.append(_arrow(190, y + 26, 286, 195, a))
    b.append('<rect class="dg-core" x="290" y="95" width="190" height="200" rx="10"/>')
    b.append(_t(385, 128, "Call control", "dg-title", "middle"))
    b.append(_box(306, 148, 158, 52, "Cloud (UCaaS)", "per-user monthly", "dg-box-light"))
    b.append(_t(385, 220, "or", "dg-small", "middle"))
    b.append(_box(306, 230, 158, 52, "On-premises server", "owned by you", "dg-box-light"))
    right = [("SIP trunk", "to the telecom network"), ("Teams, Zoom, Webex", "calling and meetings"),
             ("Contact centre", "shared queues"), ("Voicemail, recording", "and call reports")]
    for i, (s, sub) in enumerate(right):
        y = 40 + i * 78
        b.append(_arrow(480, 195, 566, y + 26, a))
        b.append(_box(570, y, 170, 52, s, sub))
    return _svg(uid, "How a unified communications system connects",
                "Desk phones, laptop softphones, the mobile app and meeting rooms all connect to one call control system, "
                "either in the cloud or on a server on your premises, or both. Call control connects to the telecom network "
                "through a SIP trunk, to Teams, Zoom and Webex, to the contact centre, and to voicemail and recording.",
                760, 345, "".join(b))


# ---------------------------------------------------------------------
# 3. Contact centre flow
# ---------------------------------------------------------------------
def contact_flow():
    uid = "dg-cc"
    a = f"{uid}-a"
    b = []
    chans = ["Voice", "Chat", "Email", "Video"]
    for i, s in enumerate(chans):
        y = 30 + i * 62
        b.append(_box(20, y, 120, 44, s))
        b.append(_arrow(140, y + 22, 216, 142, a))
    b.append('<rect class="dg-core" x="220" y="80" width="190" height="124" rx="10"/>')
    b.append(_t(315, 118, "Routing", "dg-title", "middle"))
    b.append(_lines(315, 140, ["IVR menus in your languages", "skills-based queues", "callbacks"], "dg-small", "middle"))
    b.append(_arrow(410, 120, 506, 70, a))
    b.append(_arrow(410, 164, 506, 196, a))
    b.append(_box(510, 40, 230, 58, "Agents in the office", "browser desktop, one screen"))
    b.append(_box(510, 168, 230, 58, "Agents at home", "same desktop, same queues"))
    b.append('<path class="dg-cable" d="M315 204 L315 276"/>')
    b.append(_box(170, 280, 290, 58, "Supervisors", "live queues, listen-in, coaching", "dg-box-light"))
    b.append('<path class="dg-cable" d="M625 226 L625 309 L460 309"/>')
    b.append(_box(510, 280, 230, 58, "Recording and analytics", "quality review, Indian-language speech", "dg-box-light"))
    return _svg(uid, "How a contact centre handles customer contacts",
                "Voice calls, chat, email and video come into one routing layer with IVR menus, skills-based queues and callbacks. "
                "Routing sends each contact to agents in the office or at home using the same browser desktop. "
                "Supervisors watch live queues and coach agents, and every interaction is recorded for quality review "
                "and speech analytics, including Indian languages.", 760, 350, "".join(b))


# ---------------------------------------------------------------------
# 4. Auditorium plan
# ---------------------------------------------------------------------
def auditorium():
    uid = "dg-aud"
    b = []
    b.append('<path class="dg-wall" d="M40 40 L450 40 L450 360 L40 360 Z"/>')
    b.append('<rect class="dg-stage" x="110" y="44" width="270" height="56" rx="4"/>')
    b.append('<rect class="dg-device" x="150" y="44" width="190" height="8" rx="2"/>')
    b.append('<rect class="dg-accent" x="300" y="66" width="18" height="16" rx="2"/>')
    b.append('<rect class="dg-device" x="62" y="70" width="16" height="30" rx="3"/><rect class="dg-device" x="412" y="70" width="16" height="30" rx="3"/>')
    for r in range(6):
        y = 140 + r * 30
        b.append(f'<path class="dg-seats" d="M{95 - r * 6} {y} Q 245 {y + 22} {395 + r * 6} {y}"/>')
    b.append('<rect class="dg-device" x="215" y="320" width="60" height="30" rx="3"/>')
    b.append('<circle class="dg-accent-c" cx="90" cy="330" r="8"/><circle class="dg-accent-c" cx="400" cy="330" r="8"/>')
    b.append('<path class="dg-wireless" d="M90 322 L250 100"/><path class="dg-wireless" d="M400 322 L280 100"/>')
    labels = [
        (245, 48, 480, 50, ["LED wall or projection"]),
        (318, 74, 480, 92, ["Lectern with touch panel", "and presenter microphone"]),
        (428, 85, 480, 140, ["Line-array speakers", "even sound to the last row"]),
        (400, 330, 480, 220, ["Remote PTZ cameras", "for streaming and recording"]),
        (275, 335, 480, 300, ["Control desk", "mixing, switching, streaming"]),
    ]
    for x1, y1, x2, y2, lines in labels:
        b.append(_leader(x1, y1, x2 - 8, y2 - 5))
        b.append(_lines(x2, y2, lines[:1], "dg-title"))
        if len(lines) > 1:
            b.append(_lines(x2, y2 + 17, lines[1:], "dg-small"))
    b.append(_t(40, 26, "Auditorium, plan view", "dg-caption"))
    return _svg(uid, "Plan of an auditorium AV system",
                "An LED wall or projection screen across the stage, a lectern with a touch panel and microphone, "
                "line-array speakers on both sides, rows of seating, two remote-controlled cameras at the back for "
                "streaming and recording, and a control desk for mixing, switching and streaming.", 760, 380, "".join(b))


DIAGRAMS = {
    "video-collaboration": video_room,
    "unified-communications": uc_topology,
    "contact-centres": contact_flow,
    "collaboration-spaces": auditorium,
}


# ---------------------------------------------------------------------
# India coverage map
# ---------------------------------------------------------------------
HUBS = {  # name: (lat, lon, label anchor, dx, dy)
    "Mumbai": (19.08, 72.88, "end", -8, 2),
    "Pune": (18.52, 73.86, "start", 7, 19),
    "Ahmedabad": (23.02, 72.57, "end", -12, 4),
    "New Delhi": (28.61, 77.21, "start", 12, 4),
    "Kolkata": (22.57, 88.36, "start", 12, 4),
    "Hyderabad": (17.39, 78.49, "start", 12, 4),
    "Bengaluru": (12.97, 77.59, "end", -12, 4),
    "Chennai": (13.08, 80.27, "start", 12, 4),
}
INSTALLS = [  # (lat, lon) of named installation towns from the coverage list
    (28.54, 77.39), (28.46, 77.03), (25.32, 82.97), (29.95, 78.16), (30.96, 76.79), (28.98, 79.40), (26.93, 81.20),
    (23.52, 87.31), (22.80, 86.20), (23.26, 77.41), (22.72, 75.86), (11.02, 76.96), (8.52, 76.94), (18.08, 73.42),
    (20.40, 72.83), (20.00, 73.79), (21.15, 79.09), (16.70, 74.24), (15.49, 73.83), (21.12, 70.82), (21.69, 69.74),
    (21.71, 73.00), (25.75, 71.39), (19.88, 75.34),
]
LAKSHADWEEP = [(10.57, 72.64), (10.85, 72.19), (11.12, 72.73), (10.81, 73.68), (8.28, 73.05)]


def india_map(uid="map"):
    vb = india_map_vb()
    parts = [f'<path class="map-land" d="{IM.PATH}"/>']
    for lat, lon in LAKSHADWEEP:
        x, y = IM.project(lat, lon)
        parts.append(f'<circle class="map-land" cx="{x:.1f}" cy="{y:.1f}" r="0.9"/>')
    for lat, lon in INSTALLS:
        x, y = IM.project(lat, lon)
        parts.append(f'<circle class="map-site" cx="{x:.1f}" cy="{y:.1f}" r="2.2"/>')
    for name, (lat, lon, anchor, dx, dy) in HUBS.items():
        x, y = IM.project(lat, lon)
        parts.append(f'<g transform="translate({x:.1f} {y:.1f})"><path class="map-pin" d="M0 0 C -1.5 -4 -5.5 -6 -5.5 -10.5 A 5.5 5.5 0 1 1 5.5 -10.5 C 5.5 -6 1.5 -4 0 0 Z"/>'
                     f'<circle class="map-pin-hole" cx="0" cy="-10.5" r="2.1"/></g>')
        parts.append(f'<text class="map-label" x="{x + dx:.1f}" y="{y + dy - 6:.1f}" text-anchor="{anchor}">{name}</text>')
    hubs = ", ".join(HUBS)
    return (f'<svg class="india-map" viewBox="{vb}" role="img" aria-labelledby="{uid}-t {uid}-d" focusable="false">'
            f'<title id="{uid}-t">Map of ZeroMiles service hubs in India</title>'
            f'<desc id="{uid}-d">Red pins mark the eight service hubs: {hubs}. Small dots mark other towns with ZeroMiles installations.</desc>'
            + "".join(parts) + "</svg>")


def india_map_vb():
    x, y, w, h = IM.VIEWBOX
    return f"{x - 40} {y - 6} {w + 70} {h + 6}"


# Section heading, lead and caption shown with each diagram on its solution page
TITLES = {
    "video-collaboration": (
        "A typical conference room",
        "Ten seats, two displays, and nothing on the table but a touch panel.",
        "Plan view. Ceiling microphones cover the table without cables, the camera frames whoever is speaking, "
        "and everything connects back to one equipment rack. Exact products depend on the room and the platform you use."),
    "unified-communications": (
        "How the system connects",
        "Every phone, app and meeting room talks to one call control system.",
        "Call control can run in the cloud, on a server on your premises, or both. It connects to the telecom network "
        "through a SIP trunk, and to Teams, Zoom or Webex, your contact centre and call recording."),
    "contact-centres": (
        "How a customer contact flows",
        "Every channel reaches the right agent, wherever they work.",
        "Voice, chat, email and video arrive through one routing layer, which sends each contact to the right queue. "
        "Supervisors see live queues, and every interaction can be recorded and analysed."),
    "collaboration-spaces": (
        "A typical auditorium",
        "Built so the last row hears and sees as well as the first.",
        "Plan view. Line-array speakers, a lectern with a touch panel, remote cameras at the back for streaming "
        "and recording, and one control desk for the whole room."),
}
