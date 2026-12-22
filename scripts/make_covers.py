"""Generates the project cover images in assets/ (pure SVG, 1280x640).

1280x640 is also GitHub's social preview size, so the same files can be uploaded
as the repository's social preview (Repo -> Settings -> Social preview).

Run from the repo root:   python3 scripts/make_covers.py
"""
from html import escape

W, H = 1280, 640
BG, PANEL, BORDER = "#0d1117", "#161b22", "#30363d"
ACCENT, TEXT, MUTED, OK = "#ff8c42", "#e6edf3", "#8b949e", "#3fb950"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"


def frame(title: str, subtitle: str, tags: list[str], art: str, label: str) -> str:
    """Shared layout: text on the left, illustration on the right."""
    tag_svg, x = [], 80
    for tag in tags:
        w = len(tag) * 11 + 36
        tag_svg.append(
            f'<rect x="{x}" y="430" width="{w}" height="40" rx="20" fill="none" stroke="{BORDER}" stroke-width="2"/>'
            f'<text x="{x + w / 2}" y="456" text-anchor="middle" class="tag">{escape(tag)}</text>'
        )
        x += w + 14
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">
  <style>
    .t{{font:700 58px {SANS};fill:{TEXT}}} .s{{font:400 28px {SANS};fill:{MUTED}}}
    .tag{{font:500 18px {MONO};fill:{TEXT}}} .m{{font:16px {MONO};fill:{MUTED}}} .mt{{font:16px {MONO};fill:{TEXT}}}
    .k{{font:600 13px {SANS};fill:{MUTED};letter-spacing:.08em}} .v{{font:700 30px {SANS};fill:{TEXT}}}
  </style>
  <defs>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="#ffffff" stroke-opacity=".035"/>
    </pattern>
    <radialGradient id="glow" cx="78%" cy="45%" r="55%">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity=".18"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  <rect x="80" y="170" width="56" height="6" rx="3" fill="{ACCENT}"/>
  <text x="80" y="260" class="t">{escape(title)}</text>
  <text x="80" y="315" class="s">{escape(subtitle[0])}</text>
  <text x="80" y="353" class="s">{escape(subtitle[1])}</text>
  {"".join(tag_svg)}
  {art}
</svg>
'''


def panel(x, y, w, h, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{PANEL}" stroke="{BORDER}" stroke-width="2" {extra}/>'


def homelab() -> str:
    ox, oy = 700, 110
    art = [panel(ox, oy, 500, 420)]
    art.append(f'<circle cx="{ox + 26}" cy="{oy + 24}" r="6" fill="#ff5f56"/><circle cx="{ox + 46}" cy="{oy + 24}" r="6" fill="#ffbd2e"/><circle cx="{ox + 66}" cy="{oy + 24}" r="6" fill="#27c93f"/>')
    art.append(f'<text x="{ox + 480}" y="{oy + 30}" text-anchor="end" class="m">homeos.local</text>')
    art.append(f'<path d="M{ox} {oy + 48}h500" stroke="{BORDER}" stroke-width="2"/>')
    # CPU cores
    art.append(panel(ox + 24, oy + 72, 220, 150))
    art.append(f'<text x="{ox + 44}" y="{oy + 102}" class="k">CPU CORES</text>')
    for i, v in enumerate([0.55, 0.8, 0.35, 0.65, 0.45, 0.9]):
        h = 80 * v
        art.append(f'<rect x="{ox + 46 + i * 31}" y="{oy + 200 - h}" width="20" height="{h}" rx="4" fill="{ACCENT}" fill-opacity="{0.45 + v / 2:.2f}"/>')
    # RAM ring
    art.append(panel(ox + 256, oy + 72, 220, 150))
    art.append(f'<text x="{ox + 276}" y="{oy + 102}" class="k">MEMORY</text>')
    cx, cy, r = ox + 366, oy + 158, 40
    circ = 2 * 3.14159 * r
    art.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BORDER}" stroke-width="10"/>')
    art.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ACCENT}" stroke-width="10" stroke-linecap="round" '
               f'stroke-dasharray="{circ * 0.62:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>')
    # module tiles
    for i, name in enumerate(["SYSTEM", "FILES", "MEDIA", "AI STUDIO", "WEB IDE", "MUSIC"]):
        tx, ty = ox + 24 + (i % 3) * 152, oy + 240 + (i // 3) * 80
        art.append(panel(tx, ty, 140, 64))
        art.append(f'<rect x="{tx + 16}" y="{ty + 22}" width="20" height="20" rx="6" fill="{ACCENT}" fill-opacity=".85"/>')
        art.append(f'<text x="{tx + 46}" y="{ty + 38}" class="k">{name}</text>')
    return frame("Homelab-Imperium", ("Self-hosted HomeOS dashboard", "for headless Ubuntu Server machines"),
                 ["Python", "FastAPI", "Docker"], "".join(art),
                 "Cover: Homelab-Imperium – self-hosted HomeOS dashboard")


def osint() -> str:
    ox, oy = 700, 110
    art = [panel(ox, oy, 500, 420)]
    art.append(f'<text x="{ox + 28}" y="{oy + 44}" class="mt"><tspan fill="{OK}">$</tspan> recon --target &lt;username&gt;</text>')
    rows = [("github", True), ("reddit", True), ("instagram", False), ("x.com", True), ("twitch", False)]
    for i, (site, hit) in enumerate(rows):
        y = oy + 88 + i * 30
        mark, color = ("found", ACCENT) if hit else ("none", MUTED)
        art.append(f'<text x="{ox + 28}" y="{y}" class="m">[{i + 1}/5] {site:<10}</text>'
                   f'<text x="{ox + 260}" y="{y}" class="mt" style="fill:{color}">● {mark}</text>')
    art.append(f'<path d="M{ox + 28} {oy + 254}h444" stroke="{BORDER}" stroke-width="2" stroke-dasharray="6 6"/>')
    cx, cy, r = ox + 110, oy + 336, 52
    circ = 2 * 3.14159 * r
    art.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BORDER}" stroke-width="14"/>')
    art.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ACCENT}" stroke-width="14" stroke-linecap="round" '
               f'stroke-dasharray="{circ * 0.6:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>')
    art.append(f'<text x="{cx}" y="{cy + 10}" text-anchor="middle" class="v">AI</text>')
    art.append(f'<text x="{ox + 200}" y="{oy + 316}" class="k">RISK ANALYSIS</text>')
    art.append(f'<text x="{ox + 200}" y="{oy + 346}" class="mt">score 0–100 + summary</text>')
    art.append(f'<text x="{ox + 200}" y="{oy + 374}" class="m">→ HTML / PDF report</text>')
    return frame("OSINT Recon Tool", ("Automated OSINT research", "with AI-based risk analysis"),
                 ["Python", "Rich CLI", "HTML/CSS"], "".join(art),
                 "Cover: OSINT Recon Tool – automated OSINT research with AI risk analysis")


def nexus_fs() -> str:
    red = "#d93235"
    ox, oy = 700, 110
    art = [panel(ox, oy, 500, 420)]
    art.append(f'<rect x="{ox + 20}" y="{oy + 16}" width="18" height="16" rx="4" fill="{red}"/>')
    art.append(f'<text x="{ox + 48}" y="{oy + 30}" class="mt">Projects (D:)</text>')
    art.append(f'<path d="M{ox} {oy + 48}h500" stroke="{BORDER}" stroke-width="2"/>')
    # folder cards
    for i, (name, color) in enumerate([("Logos", "#4a6fb5"), ("Photos", "#a8434a"), ("Print", "#a3852f"), ("Web", "#3d8a55")]):
        x, y = ox + 24 + i * 115, oy + 68
        art.append(panel(x, y, 107, 112))
        art.append(f'<path d="M{x + 28} {y + 28}a6 6 0 0 1 6-6h14l7 8h18a6 6 0 0 1 6 6v26a6 6 0 0 1-6 6h-39a6 6 0 0 1-6-6z" fill="{color}"/>')
        art.append(f'<text x="{x + 53.5}" y="{y + 95}" text-anchor="middle" class="m">{name}</text>')
    # file list, one change waiting for approval
    for i, (name, size) in enumerate([("guidelines.docx", "2.4 MB"), ("copy-deck.docx", ""), ("tokens.json", "12 KB")]):
        y = oy + 218 + i * 38
        art.append(f'<text x="{ox + 28}" y="{y}" class="mt">{name}</text>')
        art.append(f'<text x="{ox + 472}" y="{y}" text-anchor="end" class="m">{size}</text>')
        art.append(f'<path d="M{ox + 24} {y + 14}h452" stroke="{BORDER}"/>')
    art.append(f'<rect x="{ox + 316}" y="{oy + 238}" width="160" height="27" rx="8" fill="{red}" fill-opacity=".18"/>')
    art.append(f'<circle cx="{ox + 332}" cy="{oy + 251.5}" r="5" fill="{red}"/><text x="{ox + 344}" y="{oy + 257}" class="mt">needs review</text>')
    # approval bar
    art.append(panel(ox + 24, oy + 328, 452, 68))
    art.append(f'<text x="{ox + 44}" y="{oy + 368}" class="mt">Agent proposes edit</text>')
    art.append(f'<text x="{ox + 306}" y="{oy + 368}" text-anchor="middle" class="m">Reject</text>')
    art.append(f'<rect x="{ox + 350}" y="{oy + 344}" width="110" height="36" rx="8" fill="{red}"/>')
    art.append(f'<text x="{ox + 405}" y="{oy + 368}" text-anchor="middle" class="mt">Approve</text>')
    return frame("NEXUS FS", ("Windows 11 file manager", "for humans and AI agents"),
                 ["Rust", "Tauri 2", "React", "MCP"], "".join(art),
                 "Cover: NEXUS FS – Windows 11 file manager for humans and AI agents")


def ai_deck() -> str:
    teal = "#2f7f86"
    ox, oy = 730, 70
    art = []
    # handheld: lid, hinge, base
    art.append(f'<rect x="{ox}" y="{oy}" width="440" height="242" rx="22" fill="{PANEL}" stroke="{teal}" stroke-width="5"/>')
    art.append(f'<rect x="{ox}" y="{oy + 258}" width="440" height="242" rx="22" fill="{PANEL}" stroke="{teal}" stroke-width="5"/>')
    art.append(f'<rect x="{ox + 60}" y="{oy + 238}" width="320" height="24" rx="6" fill="{teal}"/>')
    # top screen: usage limits
    art.append(f'<rect x="{ox + 50}" y="{oy + 22}" width="340" height="196" rx="6" fill="{BG}"/>')
    for i, (label, v) in enumerate([("5 HOURS", 42), ("WEEK", 63)]):
        cx, cy, r = ox + 135 + i * 170, oy + 92, 42
        circ = 2 * 3.14159 * r
        art.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BORDER}" stroke-width="10"/>')
        art.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ACCENT}" stroke-width="10" '
                   f'stroke-dasharray="{circ * v / 100:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>')
        art.append(f'<text x="{cx}" y="{cy + 6}" text-anchor="middle" class="mt">{v}%</text>')
        art.append(f'<text x="{cx}" y="{cy + 72}" text-anchor="middle" class="k">{label}</text>')
    art.append(f'<rect x="{ox + 70}" y="{oy + 188}" width="300" height="8" rx="4" fill="{BORDER}"/><rect x="{ox + 70}" y="{oy + 188}" width="205" height="8" rx="4" fill="{TEXT}"/>')
    # bottom touch screen: answer a question
    art.append(f'<rect x="{ox + 95}" y="{oy + 282}" width="250" height="188" rx="6" fill="{BG}"/>')
    art.append(f'<text x="{ox + 111}" y="{oy + 316}" class="mt" style="fill:{ACCENT}">Claude asks</text>')
    art.append(f'<text x="{ox + 111}" y="{oy + 346}" class="m">Tests pass. Go on?</text>')
    for i, (label, fill, ink) in enumerate([("Yes", ACCENT, BG), ("OK", TEXT, BG), ("No", BORDER, TEXT)]):
        x = ox + 109 + i * 76
        art.append(f'<rect x="{x}" y="{oy + 372}" width="70" height="40" rx="6" fill="{fill}"/>'
                   f'<text x="{x + 35}" y="{oy + 398}" text-anchor="middle" class="mt" style="fill:{ink}">{label}</text>')
    art.append(f'<text x="{ox + 220}" y="{oy + 446}" text-anchor="middle" class="m">commit · push · merge</text>')
    # controls
    art.append(f'<circle cx="{ox + 48}" cy="{oy + 326}" r="24" fill="{BORDER}"/>')
    art.append(f'<path d="M{ox + 40} {oy + 382}h16v16h16v16h-16v16h-16v-16h-16v-16h16z" fill="{BORDER}"/>')
    for dx, dy in ((0, -22), (22, 0), (0, 22), (-22, 0)):
        art.append(f'<circle cx="{ox + 392 + dx}" cy="{oy + 350 + dy}" r="11" fill="{BORDER}"/>')
    return frame("3DS AI Deck", ("Handheld status monitor and", "touch remote for Claude Code"),
                 ["C", "Python", "FastAPI"], "".join(art),
                 "Cover: 3DS AI Deck – handheld status monitor and touch remote for Claude Code")


if __name__ == "__main__":
    for name, build in (("cover-nexus-fs", nexus_fs), ("cover-3ds-ai-deck", ai_deck),
                        ("cover-homelab-imperium", homelab), ("cover-osint-recon-tool", osint)):
        with open(f"assets/{name}.svg", "w", encoding="utf-8") as f:
            f.write(build())
        print("wrote", f"assets/{name}.svg")
