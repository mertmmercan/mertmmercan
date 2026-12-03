"""Generate the profile README's SVG assets in a light and a dark variant.

    python tools/build_assets.py

Writes assets/light/*.svg and assets/dark/*.svg. The README picks the right one with
<picture><source media="(prefers-color-scheme: dark)">, so both GitHub themes look native.
Edit the content in the DATA section below and re-run.
"""

from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# ----------------------------------------------------------------------------------------- DATA

NAME = "Mert Mercan"
EYEBROW = "AI & SOFTWARE DEVELOPER  ·  ISTANBUL"
TAGLINE = ("I build AI that enterprises can trust:",
           "grounded RAG, multi-agent workflows, local-first LLMs.")
EXPERTISE = ["Enterprise RAG", "Multi-agent systems", "Computer vision", "Local LLMs"]

FOCUS = [
    ("rag", "Grounded RAG", ("Hybrid retrieval and reranking;", "every answer cites its source.")),
    ("agents", "Multi-agent systems", ("LangGraph orchestration with", "guardrails and human approval.")),
    ("local", "Local-first AI", ("Ollama and vLLM on your hardware:", "the data never leaves it.")),
]

# Newest first: (role, company, dates, current)
EXPERIENCE = [
    ("AI & Software Developer", "Paperwork", "Feb 2026 – present", True),
    ("Business Analyst", "Paperwork", "Jul 2025 – Feb 2026", False),
    ("AI Developer", "Intellity AI", "Feb 2024 – Jun 2025", False),
]

FLAGSHIP = {
    "eyebrow": "FLAGSHIP  ·  INDUSTRIAL AI  ·  NEW",
    "title": "Industrial Vision AI",
    "lines": ("Visual quality inspection for production lines.",
              "PatchCore finds the defect, a vision-language",
              "model explains it. Security-first by design."),
    "metrics": [("0 / 63", "defects missed"), ("0 / 20", "false alarms"), ("1.00", "image AUROC")],
    "chips": ["PyTorch", "Anomalib", "OpenVINO", "Qwen3-VL", "FastAPI", "91 tests"],
}

PROJECTS = [
    ("mailrag", "OFFLINE EMAIL RAG", "MailRag",
     ("Ask your inbox anything; answers come", "with clickable sources. Fully offline."),
     ("Hybrid search: FTS5 + bge-m3 (RRF)", "IMAP sync and .mbox import", "Outlook-style folders and rules"),
     ["Python", "SQLite FTS5", "Ollama"]),
    ("yazilim-ofisi", "MULTI-AGENT  ·  3D OFFICE", "Yazılım Ofisi",
     ("An AI software team on your machine.", "Every plan and release waits for you."),
     ("GM agent splits work across teams", "Approval gates for plans and pushes", "Secret scan before every release"),
     ["Node.js", "Claude Code", "Multi-agent"]),
    ("erpilot", "AI-ASSISTED INVENTORY", "ERPilot-AI",
     ("Stock management with a Turkish-", "speaking assistant that never writes SQL."),
     ("KPI dashboard, critical stock list", "Purchase suggestions, days of cover", "Audit history, CI with pytest"),
     ["Python", "PostgreSQL", "Qwen 2.5"]),
    ("universal-chatbot", "SELF-HOSTED CHATBOT", "Universal Chatbot",
     ("One script tag, any website, any sector.", "RAG over your files and databases."),
     ("10 sector templates, auto-translate", "Embeddable JS widget", "React admin with live preview"),
     ["FastAPI", "React", "TypeScript"]),
]

PRODUCTION = [
    ("E-COMMERCE", "Multi-agent decisioning", ("RFM, LTV, churn and win-back,", "an arbiter checks every decision")),
    ("CONTENT", "Content pipeline", ("Ingest, draft, fact-check,", "compliance, edit and SEO")),
    ("RAG", "Local RAG service", ("Multi-user parallel ingestion,", "cross-encoder reranking")),
    ("DOCUMENTS", "Document processing", ("Schema-driven extraction with", "Pydantic, works offline")),
    ("EMAIL", "Email intelligence", ("Tasks and assignments from mail,", "NER into structured JSON")),
    ("OKR", "OKR & performance", ("Local LLM for prediction,", "risk analysis and KPI suggestions")),
]

SKILL_GROUPS = [
    ("AI & LLM", ["LLM", "RAG", "CAG", "Fine-tuning", "AI agents", "NER", "LangGraph", "vLLM", "Ollama",
                  "PatchCore", "Vision-language models", "Pandas"]),
    ("ENTERPRISE & INFRA", ["Paperwork BPM", "Microsoft SQL", "PostgreSQL", "Power BI", "SAP / ERP integration",
                            "Docker", "Active Directory", "IAM", "System administration", "Agile · Scrum"]),
]

# ---------------------------------------------------------------------------------------- THEMES

THEMES = {
    "dark": {
        "bg1": "#0b0f1a", "bg2": "#111733", "card": "#ffffff", "card_op": "0.035", "border": "#ffffff",
        "border_op": "0.09", "text": "#e6edf3", "muted": "#9aa4b2", "faint": "#5b6475",
        "a1": "#818cf8", "a2": "#22d3ee", "a3": "#c084fc", "blob_op": "0.42", "chip": "#ffffff",
        "chip_op": "0.06", "green": "#3fb950",
    },
    "light": {
        "bg1": "#ffffff", "bg2": "#f3f5ff", "card": "#ffffff", "card_op": "1", "border": "#0f172a",
        "border_op": "0.10", "text": "#0f172a", "muted": "#475569", "faint": "#94a3b8",
        "a1": "#4f46e5", "a2": "#0891b2", "a3": "#9333ea", "blob_op": "0.16", "chip": "#4f46e5",
        "chip_op": "0.07", "green": "#1a7f37",
    },
}

SANS = "Segoe UI, -apple-system, BlinkMacSystemFont, Helvetica Neue, Arial, sans-serif"
MONO = "Consolas, SF Mono, Menlo, DejaVu Sans Mono, monospace"


def e(text: str) -> str:
    return escape(text, quote=True)


def text_width(text: str, size: float, mono: bool = False, bold: bool = False) -> float:
    """Conservative width estimate (SVG text does not wrap or measure itself)."""
    if mono:
        return len(text) * size * 0.62
    wide = sum(1 for c in text if c in "MWmw@%")
    narrow = sum(1 for c in text if c in "il.,:;'|!·- ")
    caps = sum(1 for c in text if c.isupper())
    units = len(text) + 0.35 * wide - 0.45 * narrow + 0.12 * caps
    return units * size * (0.56 if bold else 0.53)


def defs(t: dict, w: int, h: int, rx: int = 22) -> str:
    return f"""<defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['a1']}"/><stop offset="0.55" stop-color="{t['a3']}"/>
      <stop offset="1" stop-color="{t['a2']}"/></linearGradient>
    <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="70"/></filter>
    <clipPath id="frame"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>
  </defs>"""


def frame(t: dict, w: int, h: int, rx: int = 22) -> str:
    return (f'<rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="{rx}" fill="none" '
            f'stroke="{t["border"]}" stroke-opacity="{t["border_op"]}" stroke-width="1.5"/>')


def blobs(t: dict, items: list[tuple[int, int, int, int, str, int]]) -> str:
    out = [f'<g filter="url(#blur)" opacity="{t["blob_op"]}">']
    for cx, cy, rx, ry, color_key, dx in items:
        out.append(
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{t[color_key]}">'
            f'<animateTransform attributeName="transform" type="translate" dur="{22 + abs(dx) % 9}s" '
            f'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" values="0,0; {dx},{dx // 3}; 0,0" '
            f'keySplines="0.45 0 0.55 1; 0.45 0 0.55 1"/></ellipse>')
    out.append("</g>")
    return "".join(out)


def svg(w: int, h: int, label: str, body: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{e(label)}"><title>{e(label)}</title>{body}</svg>\n')


def chip(t: dict, x: float, y: float, label: str, size: int = 15, accent: bool = False) -> tuple[float, str]:
    """Draw a pill; returns its width."""
    w = text_width(label, size, mono=True) + 26
    color = t["a2"] if accent else t["muted"]
    return w, (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{size + 15}" rx="{(size + 15) / 2}" '
               f'fill="{t["chip"]}" fill-opacity="{t["chip_op"]}" stroke="{t["border"]}" '
               f'stroke-opacity="{t["border_op"]}"/>'
               f'<text x="{x + w / 2:.1f}" y="{y + size + 2.5}" text-anchor="middle" font-family="{MONO}" '
               f'font-size="{size}" fill="{color}">{e(label)}</text>')


def card_bg(t: dict, x: float, y: float, w: float, h: float, rx: int = 16) -> str:
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{t["card"]}" '
            f'fill-opacity="{t["card_op"]}" stroke="{t["border"]}" stroke-opacity="{t["border_op"]}"/>')


# --------------------------------------------------------------------------------------- BUILDERS

# Small feed-forward network drawn next to the name: (x, number of neurons) per layer.
NET_LAYERS = [(526, 3), (596, 4), (666, 4), (736, 2)]
NET_CENTER_Y, NET_SPACING = 118, 38
NET_CYCLE = 2.8  # seconds for one forward pass


def _net_nodes() -> list[list[tuple[float, float]]]:
    layers = []
    for x, n in NET_LAYERS:
        top = NET_CENTER_Y - NET_SPACING * (n - 1) / 2
        layers.append([(x, top + i * NET_SPACING) for i in range(n)])
    return layers


def neural_net(t: dict) -> str:
    """Animated forward pass: signals travel layer to layer, neurons light up as the wave passes."""
    layers = _net_nodes()
    out = ['<g>']
    for a, b in zip(layers, layers[1:], strict=False):          # connections
        for x1, y1 in a:
            for x2, y2 in b:
                out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{t["a1"]}" '
                           f'stroke-opacity="0.22" stroke-width="1.2"/>')
    # signals: each follows one path through the network; staggered so the flow never stops
    paths = [(0, 1, 0, 0), (1, 2, 1, 1), (2, 3, 3, 1), (0, 0, 2, 0), (1, 3, 2, 1), (2, 1, 1, 0), (1, 0, 3, 0), (0, 2, 0, 1)]
    for i, picks in enumerate(paths):
        pts = [layers[k][min(p, len(layers[k]) - 1)] for k, p in enumerate(picks)]
        d = "M" + " L".join(f"{x} {y}" for x, y in pts)
        begin = f"-{i * NET_CYCLE / len(paths):.2f}s"  # negative: already flowing on load
        motion = (f'<animateMotion path="{d}" dur="{NET_CYCLE}s" begin="{begin}" repeatCount="indefinite"/>'
                  f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.08;0.9;1" dur="{NET_CYCLE}s" '
                  f'begin="{begin}" repeatCount="indefinite"/>')
        out.append(f'<circle r="7" fill="{t["a2"]}" fill-opacity="0.22" opacity="0">{motion}</circle>')
        out.append(f'<circle r="2.8" fill="{t["a2"]}" opacity="0">{motion}</circle>')
    # neurons: light up in a wave from input to output
    for k, layer in enumerate(layers):
        for j, (x, y) in enumerate(layer):
            begin = f"-{NET_CYCLE - (k * NET_CYCLE / len(layers) + j * 0.12):.2f}s"
            out.append(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{t["bg1"]}" stroke="url(#accent)" stroke-width="2"/>')
            out.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{t["a3"] if k == len(layers) - 1 else t["a2"]}" '
                       f'opacity="0.25"><animate attributeName="opacity" values="0.25;1;0.25" '
                       f'keyTimes="0;0.15;1" dur="{NET_CYCLE}s" begin="{begin}" repeatCount="indefinite"/></circle>')
    out.append('</g>')
    return "".join(out)


def hero(t: dict) -> str:
    w, h = 1200, 340
    b = [defs(t, w, h, 24), '<g clip-path="url(#frame)">', f'<rect width="{w}" height="{h}" fill="url(#bg)"/>',
         blobs(t, [(150, 40, 340, 190, "a1", 120), (620, 330, 360, 170, "a3", -110), (1100, 60, 300, 190, "a2", -90)]),
         '</g>', frame(t, w, h, 24), neural_net(t)]
    x = 64
    b.append(f'<text x="{x}" y="86" font-family="{MONO}" font-size="15" letter-spacing="3" '
             f'fill="{t["a2"]}">{e(EYEBROW)}</text>')
    b.append(f'<text x="{x - 3}" y="160" font-family="{SANS}" font-size="70" font-weight="700" '
             f'letter-spacing="-1.5" fill="{t["text"]}">{e(NAME)}</text>')
    b.append(f'<rect x="{x}" y="180" width="96" height="4" rx="2" fill="url(#accent)"/>')
    b.append(f'<text x="{x}" y="226" font-family="{SANS}" font-size="24" font-weight="600" '
             f'fill="{t["text"]}">{e(TAGLINE[0])}</text>')
    b.append(f'<text x="{x}" y="258" font-family="{SANS}" font-size="24" fill="{t["muted"]}">{e(TAGLINE[1])}</text>')
    cx = x
    for label in EXPERTISE:
        cw, c = chip(t, cx, 284, label, 14)
        b.append(c)
        cx += cw + 10

    # experience panel: a CV-style vertical timeline, newest first
    px, py, pw, ph = 768, 34, 378, 272
    b.append(card_bg(t, px, py, pw, ph, 18))
    b.append(f'<text x="{px + 30}" y="{py + 40}" font-family="{MONO}" font-size="13" letter-spacing="2.5" '
             f'fill="{t["a2"]}">EXPERIENCE</text>')
    dot_x, first_y, step = px + 36, py + 78, 70
    b.append(f'<line x1="{dot_x}" y1="{first_y}" x2="{dot_x}" y2="{first_y + step * (len(EXPERIENCE) - 1)}" '
             f'stroke="{t["border"]}" stroke-opacity="0.18" stroke-width="2"/>')
    for i, (role, company, dates, current) in enumerate(EXPERIENCE):
        y = first_y + i * step
        if current:
            b.append(f'<circle cx="{dot_x}" cy="{y}" r="11" fill="{t["green"]}" fill-opacity="0.3">'
                     f'<animate attributeName="r" values="7;13;7" dur="2.6s" repeatCount="indefinite"/>'
                     f'<animate attributeName="fill-opacity" values="0.4;0;0.4" dur="2.6s" repeatCount="indefinite"/>'
                     f'</circle>')
            b.append(f'<circle cx="{dot_x}" cy="{y}" r="6" fill="{t["green"]}"/>')
        else:
            b.append(f'<circle cx="{dot_x}" cy="{y}" r="5.5" fill="{t["bg1"]}" stroke="{t["faint"]}" stroke-width="2"/>')
        b.append(f'<text x="{dot_x + 24}" y="{y + 6}" font-family="{SANS}" font-size="19" font-weight="700" '
                 f'fill="{t["text"]}">{e(role)}</text>')
        b.append(f'<text x="{dot_x + 24}" y="{y + 30}" font-family="{SANS}" font-size="15.5" '
                 f'fill="{t["muted"]}">{e(company)}<tspan fill="{t["faint"]}">  ·  </tspan>'
                 f'<tspan fill="{t["green"] if current else t["muted"]}">{e(dates)}</tspan></text>')
    label = (f"{NAME}, {EYEBROW.title()}. {TAGLINE[0]} {TAGLINE[1]} Experience: "
             + "; ".join(f"{r} at {c}, {d}" for r, c, d, _ in EXPERIENCE))
    return svg(w, h, label, "".join(b))


def focus_icon(t: dict, kind: str, x: float, y: float) -> str:
    s = 'stroke="url(#accent)" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "rag":   # document being scanned by a magnifier; the line under it lights up
        return (f'<path d="M{x} {y}h22l10 10v30h-32z" {s}/>'
                f'<path d="M{x + 7} {y + 16}h14M{x + 7} {y + 24}h18M{x + 7} {y + 32}h12" {s}/>'
                f'<rect x="{x + 5}" y="{y + 13}" width="22" height="6" rx="3" fill="{t["a2"]}" opacity="0.35">'
                f'<animate attributeName="y" values="{y + 13};{y + 21};{y + 29};{y + 13}" dur="4.5s" '
                f'repeatCount="indefinite"/></rect>'
                f'<g><animateTransform attributeName="transform" type="translate" '
                f'values="0,-18; 4,-10; -2,-2; 0,-18" dur="4.5s" repeatCount="indefinite"/>'
                f'<circle cx="{x + 30}" cy="{y + 33}" r="8" {s}/><path d="M{x + 36} {y + 39}l7 7" {s}/></g>')
    if kind == "agents":  # three agents passing messages around
        a, b_, c = (x + 22, y + 6), (x + 6, y + 36), (x + 38, y + 36)
        ring = f"M{a[0]} {a[1]} L{c[0]} {c[1]} L{b_[0]} {b_[1]} Z"
        msgs = "".join(
            f'<circle r="3.2" fill="{t["a2"]}"><animateMotion path="{ring}" dur="3.6s" begin="-{d}s" '
            f'repeatCount="indefinite"/></circle>' for d in (0, 1.2, 2.4))
        return (f'<path d="M{x + 19} {y + 12}l-10 18M{x + 25} {y + 12}l10 18M{x + 12} {y + 36}h20" {s} '
                f'stroke-opacity="0.55"/>{msgs}'
                + "".join(f'<circle cx="{px}" cy="{py}" r="6" fill="{t["bg1"]}" stroke="url(#accent)" stroke-width="2.6"/>'
                          for px, py in (a, b_, c)))
    shield = f"M{x + 22} {y}l18 7v13c0 12-8 20-18 24c-10-4-18-12-18-24v-13z"
    return (f'<path d="{shield}" fill="{t["a2"]}" opacity="0.08"><animate attributeName="opacity" '
            f'values="0.04;0.2;0.04" dur="3.2s" repeatCount="indefinite"/></path>'
            f'<path d="{shield}" {s}/>'
            f'<path d="M{x + 14} {y + 22}l6 6l11-12" {s} pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">'
            f'<animate attributeName="stroke-dashoffset" values="1;0;0" keyTimes="0;0.35;1" dur="3.2s" '
            f'repeatCount="indefinite"/></path>')


def focus(t: dict) -> str:
    w, h = 1200, 190
    b = [defs(t, w, h)]
    cw, gap = 376, 36
    for i, (kind, title, lines) in enumerate(FOCUS):
        x = i * (cw + gap)
        b.append(card_bg(t, x + 1, 1, cw - 2, h - 2, 18))
        b.append(focus_icon(t, kind, x + 30, 34))
        b.append(f'<text x="{x + 30}" y="122" font-family="{SANS}" font-size="23" font-weight="700" '
                 f'fill="{t["text"]}">{e(title)}</text>')
        for j, line in enumerate(lines):
            b.append(f'<text x="{x + 30}" y="{150 + j * 24}" font-family="{SANS}" font-size="17.5" '
                     f'fill="{t["muted"]}">{e(line)}</text>')
    return svg(w, h, "Focus: " + "; ".join(f"{a}: {' '.join(c)}" for _, a, c in FOCUS), "".join(b))


def arrow(t: dict, x: float, y: float) -> str:
    return (f'<circle cx="{x}" cy="{y}" r="17" fill="none" stroke="{t["border"]}" stroke-opacity="0.22"/>'
            f'<path d="M{x - 5} {y + 5}l10-10M{x - 3} {y - 5}h8v8" stroke="{t["muted"]}" stroke-width="2" '
            f'fill="none" stroke-linecap="round"/>')


def flagship(t: dict) -> str:
    w, h = 1200, 330
    f = FLAGSHIP
    b = [defs(t, w, h, 22), '<g clip-path="url(#frame)">', f'<rect width="{w}" height="{h}" fill="url(#bg)"/>',
         blobs(t, [(240, 330, 320, 150, "a2", 100), (980, 0, 320, 170, "a1", -100)]), '</g>', frame(t, w, h, 22),
         f'<rect x="0" y="0" width="{w}" height="4" fill="url(#accent)" clip-path="url(#frame)"/>']
    x = 52
    b.append(f'<text x="{x}" y="64" font-family="{MONO}" font-size="15" letter-spacing="2.5" '
             f'fill="{t["a2"]}">{e(f["eyebrow"])}</text>')
    b.append(f'<text x="{x - 2}" y="118" font-family="{SANS}" font-size="46" font-weight="700" '
             f'letter-spacing="-0.8" fill="{t["text"]}">{e(f["title"])}</text>')
    for i, line in enumerate(f["lines"]):
        b.append(f'<text x="{x}" y="{160 + i * 29}" font-family="{SANS}" font-size="20" '
                 f'fill="{t["muted"] if i else t["text"]}">{e(line)}</text>')
    cx = x
    for label in f["chips"]:
        cw, c = chip(t, cx, 262, label, 15)
        b.append(c)
        cx += cw + 10
    mx, mw, mh = 800, 348, 74
    for i, (num, lab) in enumerate(f["metrics"]):
        my = 40 + i * (mh + 14)
        b.append(card_bg(t, mx, my, mw, mh, 16))
        b.append(f'<text x="{mx + 26}" y="{my + 49}" font-family="{SANS}" font-size="34" font-weight="700" '
                 f'fill="url(#accent)">{e(num)}</text>')
        b.append(f'<text x="{mx + 170}" y="{my + 45}" font-family="{SANS}" font-size="18.5" '
                 f'fill="{t["muted"]}">{e(lab)}</text>')
    return svg(w, h, f'{f["title"]}: {" ".join(f["lines"])} '
                     + ", ".join(f"{n} {lab}" for n, lab in f["metrics"]), "".join(b))


def project(t: dict, eyebrow: str, title: str, lines, bullets, chips) -> str:
    w, h = 590, 340
    b = [defs(t, w, h, 20), card_bg(t, 1, 1, w - 2, h - 2, 20),
         f'<rect x="1" y="1" width="{w - 2}" height="4" fill="url(#accent)" clip-path="url(#frame)" opacity="0.9"/>']
    x = 36
    b.append(f'<text x="{x}" y="54" font-family="{MONO}" font-size="14" letter-spacing="2" '
             f'fill="{t["a2"]}">{e(eyebrow)}</text>')
    b.append(arrow(t, w - 44, 48))
    b.append(f'<text x="{x - 1}" y="100" font-family="{SANS}" font-size="34" font-weight="700" '
             f'letter-spacing="-0.4" fill="{t["text"]}">{e(title)}</text>')
    for i, line in enumerate(lines):
        b.append(f'<text x="{x}" y="{136 + i * 25}" font-family="{SANS}" font-size="18" '
                 f'fill="{t["muted"]}">{e(line)}</text>')
    for i, bullet in enumerate(bullets):
        y = 206 + i * 27
        b.append(f'<circle cx="{x + 4}" cy="{y - 6}" r="3.2" fill="url(#accent)"/>')
        b.append(f'<text x="{x + 18}" y="{y}" font-family="{SANS}" font-size="17" fill="{t["text"]}">{e(bullet)}</text>')
    cx = x
    for label in chips:
        cw, c = chip(t, cx, 286, label, 14)
        b.append(c)
        cx += cw + 9
    return svg(w, h, f"{title}: {' '.join(lines)}", "".join(b))


def production(t: dict) -> str:
    w, h = 1200, 318
    b = [defs(t, w, h)]
    cw, ch, gx, gy = 384, 147, 24, 24
    for i, (tag, title, lines) in enumerate(PRODUCTION):
        x, y = (i % 3) * (cw + gx), (i // 3) * (ch + gy)
        b.append(card_bg(t, x + 1, y + 1, cw - 2, ch - 2, 16))
        b.append(f'<rect x="{x + 1}" y="{y + 24}" width="4" height="34" rx="2" fill="url(#accent)"/>')
        b.append(f'<text x="{x + 26}" y="{y + 38}" font-family="{MONO}" font-size="13" letter-spacing="2" '
                 f'fill="{t["a2"]}">{e(tag)}</text>')
        b.append(f'<text x="{x + 26}" y="{y + 68}" font-family="{SANS}" font-size="21" font-weight="700" '
                 f'fill="{t["text"]}">{e(title)}</text>')
        for j, line in enumerate(lines):
            b.append(f'<text x="{x + 26}" y="{y + 98 + j * 23}" font-family="{SANS}" font-size="16.5" '
                     f'fill="{t["muted"]}">{e(line)}</text>')
    return svg(w, h, "Private production work: " + "; ".join(f"{a}: {' '.join(c)}" for _, a, c in PRODUCTION),
               "".join(b))


def skills(t: dict) -> str:
    w = 1200
    rows, y, x = [], 14, 0
    parts = []
    for group, items in SKILL_GROUPS:
        parts.append(f'<text x="0" y="{y + 18}" font-family="{MONO}" font-size="14" letter-spacing="2.5" '
                     f'fill="{t["a2"]}">{e(group)}</text>')
        y += 34
        x = 0
        for item in items:
            cw = text_width(item, 16, mono=True) + 26
            if x + cw > w:
                x, y = 0, y + 44
            _, c = chip(t, x, y, item, 16)
            parts.append(c)
            x += cw + 10
        y += 62
        rows.append(group)
    h = y - 20
    return svg(w, h, "Skills: " + "; ".join(f"{g}: {', '.join(i)}" for g, i in SKILL_GROUPS),
               defs(t, w, h) + "".join(parts))


def main() -> None:
    for name, t in THEMES.items():
        out = ROOT / "assets" / name
        (out / "projects").mkdir(parents=True, exist_ok=True)
        files = {"hero.svg": hero(t), "focus.svg": focus(t), "flagship.svg": flagship(t), "production.svg": production(t), "skills.svg": skills(t)}
        for slug, eyebrow, title, lines, bullets, chips in PROJECTS:
            files[f"projects/{slug}.svg"] = project(t, eyebrow, title, lines, bullets, chips)
        for rel, content in files.items():
            (out / rel).write_text(content, encoding="utf-8")
    print("assets written to", ROOT / "assets")


if __name__ == "__main__":
    main()
