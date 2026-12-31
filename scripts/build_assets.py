# Regenerates assets/*.svg:  python scripts/build_assets.py assets
import sys, textwrap, random
from html import escape
from pathlib import Path

OUT = Path(sys.argv[1])
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'Cascadia Code', Consolas, 'Liberation Mono', monospace"

# ---------------------------------------------------------------- header
def header():
    W, H = 1200, 320
    random.seed(7)
    # agent-graph motif on the right
    nodes = [(760, 90), (860, 60), (960, 110), (1080, 70), (1130, 170), (1010, 210),
             (900, 180), (820, 240), (1060, 270), (950, 280), (700, 190), (1160, 250)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (2, 6), (6, 5), (5, 4), (6, 7), (5, 8),
             (8, 9), (7, 9), (0, 10), (10, 7), (0, 6), (4, 11), (8, 11), (1, 6), (2, 5)]
    e_svg, p_svg = [], []
    for i, (a, b) in enumerate(edges):
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        e_svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="edge"/>')
        if i % 2 == 0:
            d = 2.4 + (i % 5) * 0.6
            p_svg.append(
                f'<circle r="2.6" class="pulse"><animateMotion dur="{d:.1f}s" begin="{i*0.37:.2f}s" '
                f'repeatCount="indefinite" path="M{x1},{y1} L{x2},{y2}"/></circle>')
    n_svg = []
    for i, (x, y) in enumerate(nodes):
        r = 7 if i in (2, 6) else 5
        n_svg.append(f'<circle cx="{x}" cy="{y}" r="{r+6}" class="halo" style="animation-delay:{i*0.45:.2f}s"/>'
                     f'<circle cx="{x}" cy="{y}" r="{r}" class="node{" core" if i in (2, 6) else ""}"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#07070b"/><stop offset="0.55" stop-color="#110f24"/><stop offset="1" stop-color="#1e1b4b"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.78" cy="0.45" r="0.45">
    <stop offset="0" stop-color="#6366f1" stop-opacity="0.35"/><stop offset="1" stop-color="#6366f1" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c4b5fd"/>
  </linearGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
    <circle cx="1" cy="1" r="1" fill="#ffffff" fill-opacity="0.06"/>
  </pattern>
  <mask id="typer"><rect x="80" y="220" width="700" height="40" fill="#fff"><animate attributeName="width" values="0;0;700" keyTimes="0;0.3;1" dur="3.4s" fill="freeze"/></rect></mask>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<style>
  .edge {{ stroke:#818cf8; stroke-opacity:.28; stroke-width:1.2 }}
  .node {{ fill:#a5b4fc }}
  .core {{ fill:#c4b5fd }}
  .halo {{ fill:#8b5cf6; opacity:0; animation:halo 4.2s ease-out infinite }}
  .pulse {{ fill:#e0e7ff }}
  @keyframes halo {{ 0%{{opacity:.45}} 60%,100%{{opacity:0}} }}
  .fade {{ animation:up .9s ease-out backwards }}
  @keyframes up {{ from{{opacity:0; transform:translateY(8px)}} to{{opacity:1; transform:none}} }}
  .cursor {{ animation:blink 1.1s steps(1) 3.4s infinite backwards }}
  @keyframes blink {{ 0%{{opacity:0}} 50%{{opacity:1}} }}
</style>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  <g>{"".join(e_svg)}{"".join(p_svg)}{"".join(n_svg)}</g>
  <g font-family="{MONO}" font-size="13" fill="#a5b4fc" class="fade" style="animation-delay:.1s">
    <rect x="64" y="62" width="170" height="28" rx="14" fill="#6366f1" fill-opacity=".16" stroke="#818cf8" stroke-opacity=".45"/>
    <circle cx="82" cy="76" r="4" fill="#34d399"><animate attributeName="opacity" values="1;.35;1" dur="2s" repeatCount="indefinite"/></circle>
    <text x="94" y="80.5">currently building</text>
  </g>
  <text x="62" y="152" font-family="{SANS}" font-size="56" font-weight="800" letter-spacing="-1.5" fill="url(#name)" class="fade" style="animation-delay:.25s">Sourav Ram Mani</text>
  <text x="64" y="192" font-family="{SANS}" font-size="21" fill="#cbd5e1" class="fade" style="animation-delay:.45s">AI / LLM engineer  ·  developer tooling  ·  full-stack</text>
  <g font-family="{MONO}" font-size="16">
    <text x="64" y="244" fill="#8b5cf6" class="fade" style="animation-delay:.7s">❯</text>
    <text x="86" y="244" fill="#e2e8f0" mask="url(#typer)">building local-first AI agents that show their work</text>
    <text x="86" y="244"><tspan fill-opacity="0">building local-first AI agents that show their work</tspan><tspan fill="#c4b5fd" class="cursor">▍</tspan></text>
  </g>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="#ffffff" stroke-opacity=".08"/>
</svg>'''

# ---------------------------------------------------------------- project cards
def card(slug, title, kicker, desc, tags, accent, accent2, footer):
    W, H = 560, 270
    lines = textwrap.wrap(desc, 58)[:3]
    desc_svg = "".join(f'<tspan x="32" dy="{0 if i == 0 else 22}">{escape(l)}</tspan>' for i, l in enumerate(lines))
    # tag pills (monospace => predictable widths)
    x, y, pills = 32, 206, []
    for t in tags:
        w = len(t) * 7.2 + 20
        if x + w > W - 32:
            break
        pills.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="24" rx="12" fill="{accent}" fill-opacity=".12" stroke="{accent}" stroke-opacity=".35"/>'
                     f'<text x="{x + w/2:.1f}" y="{y+16.5}" text-anchor="middle">{escape(t)}</text>')
        x += w + 8
    return slug, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{accent2}"/>
  </linearGradient>
  <radialGradient id="g" cx="1" cy="0" r="0.9">
    <stop offset="0" stop-color="{accent}" stop-opacity=".22"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>
<style>
  .sheen {{ animation: sheen 5s ease-in-out infinite }}
  @keyframes sheen {{ 0%{{transform:translateX(-200px)}} 60%,100%{{transform:translateX({W+200}px)}} }}
</style>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="#0d1117"/>
  <rect width="{W}" height="{H}" fill="url(#g)"/>
  <rect width="{W}" height="4" fill="url(#bar)"/>
  <rect class="sheen" x="0" y="0" width="120" height="4" fill="#ffffff" fill-opacity=".55"/>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="none" stroke="#30363d"/>
<text x="32" y="44" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{accent}">{escape(kicker)}</text>
<text x="32" y="80" font-family="{SANS}" font-size="27" font-weight="700" fill="#f0f6fc">{escape(title)}</text>
<text x="{W-32}" y="80" text-anchor="end" font-family="{SANS}" font-size="22" fill="#8b949e">↗</text>
<text y="118" font-family="{SANS}" font-size="15.5" fill="#9ca3af">{desc_svg}</text>
<g font-family="{MONO}" font-size="12" fill="#e6edf3">{"".join(pills)}</g>
<text x="32" y="{H-18}" font-family="{MONO}" font-size="11.5" fill="#6e7681">{escape(footer)}</text>
</svg>'''

CARDS = [
    card("schemasentinel", "SchemaSentinel", "DATABASES · AGENTS",
         "Agentic PostgreSQL migration risk analysis. Maps which app code a migration breaks, then verifies it in a disposable sandbox.",
         ["Python", "LangGraph", "SQLGlot", "Postgres", "Ollama"], "#2dd4bf", "#3b82f6",
         "16 deterministic risk rules · evidence-labelled findings"),
    card("opslens", "OpsLens", "OBSERVABILITY · AGENTS",
         "Local-LLM incident investigator. A bounded agent queries metrics, logs, traces and deploys, and code verifies every hypothesis.",
         ["LangGraph", "OpenTelemetry", "Prometheus", "Loki", "Tempo"], "#f59e0b", "#ef4444",
         "Qwen 3.5 4B on Ollama · no cloud inference"),
    card("codeimpact", "CodeImpact Graph", "STATIC ANALYSIS · LIVE DEMO",
         "Turns a Python repo into an interactive 3D dependency graph, with blast-radius audits and code Q&A from a local LLM.",
         ["Python", "AST", "FastAPI", "React", "Ollama"], "#a78bfa", "#ec4899",
         "runs on a 6 GB GPU · codeimpact-b71u.onrender.com"),
    card("ai-testing", "AI Testing Agent", "TEST AUTOMATION · SAAS",
         "Connects to a GitHub repo, writes and reviews unit tests with an LLM, then opens a pull request with the result.",
         ["Next.js", "TypeScript", "Drizzle", "Inngest", "Clerk"], "#f472b6", "#8b5cf6",
         "durable workflow · single-commit PRs · Gemini, Ollama or Claude"),
]

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "header.svg").write_text(header(), encoding="utf-8")
for slug, svg in CARDS:
    (OUT / f"card-{slug}.svg").write_text(svg, encoding="utf-8")
print("ok")
