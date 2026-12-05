#!/usr/bin/env python3
"""Generate the animated SVG assets used by the profile README.

Run from the repository root:  python3 scripts/generate-assets.py
Edit the data near the top of this file, then re-run to regenerate assets/.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)
(OUT / "projects").mkdir(exist_ok=True)

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans','Noto Sans Devanagari',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

GREETINGS = ["Hello", "नमस्ते", "Hola", "Bonjour", "Ciao", "こんにちは", "Hallo", "Olá"]

# --------------------------------------------------------------------------
# Hero banner
# --------------------------------------------------------------------------

def hero():
    w, h = 1200, 400
    n = len(GREETINGS)
    step = 1.8
    cycle = n * step
    on = 100 / n  # percent of the cycle each word is visible
    greet = "\n".join(
        f'<text class="g" style="animation-delay:{i*step:.1f}s" x="70" y="150">{escape(word)} <tspan class="wave">👋</tspan></text>'
        for i, word in enumerate(GREETINGS)
    )
    tags = [("Android", "#3DDC84"), ("Web", "#58A6FF"), ("AI Research", "#BC8CFF"), ("Founder", "#F0883E")]
    pills, x = [], 72
    for i, (label, color) in enumerate(tags):
        pw = 22 + len(label) * 9.2
        pills.append(
            f'<g class="pill" style="animation-delay:{1.2+i*0.15:.2f}s">'
            f'<rect x="{x}" y="300" width="{pw:.0f}" height="34" rx="17" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".55"/>'
            f'<text x="{x+pw/2:.0f}" y="322" fill="{color}" font-size="15" font-weight="600" text-anchor="middle">{label}</text></g>'
        )
        x += pw + 12
    # orbit illustration (right side)
    cx, cy = 960, 200
    orbits = [
        (70, 9, "#58A6FF", "📱"),
        (115, 14, "#BC8CFF", "🧠"),
        (160, 20, "#3DDC84", "🌐"),
    ]
    orbit_svg = []
    for r, dur, color, emoji in orbits:
        orbit_svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-opacity=".25" stroke-dasharray="4 6"/>')
        orbit_svg.append(
            f'<g class="spin" style="animation-duration:{dur}s">'
            f'<circle cx="{cx+r}" cy="{cy}" r="17" fill="#0d1117" stroke="{color}" stroke-width="1.5"/>'
            f'<text x="{cx+r}" y="{cy+6}" font-size="17" text-anchor="middle">{emoji}</text></g>'
        )
    stars = "".join(
        f'<circle class="tw" style="animation-delay:{(i*0.37)%3:.2f}s" cx="{(i*137)%w}" cy="{(i*89)%h}" r="{1 + (i%3)*0.4:.1f}" fill="#fff"/>'
        for i in range(1, 46)
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Hello! I'm Satyam Regmi, builder and researcher.">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1020"/><stop offset="1" stop-color="#0d1117"/></linearGradient>
  <radialGradient id="o1"><stop offset="0" stop-color="#7C3AED" stop-opacity=".55"/><stop offset="1" stop-color="#7C3AED" stop-opacity="0"/></radialGradient>
  <radialGradient id="o2"><stop offset="0" stop-color="#0EA5E9" stop-opacity=".45"/><stop offset="1" stop-color="#0EA5E9" stop-opacity="0"/></radialGradient>
  <radialGradient id="o3"><stop offset="0" stop-color="#22C55E" stop-opacity=".30"/><stop offset="1" stop-color="#22C55E" stop-opacity="0"/></radialGradient>
  <linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#58A6FF"/><stop offset=".5" stop-color="#BC8CFF"/><stop offset="1" stop-color="#F778BA"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;-1 0" dur="8s" repeatCount="indefinite"/></linearGradient>
  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#fff" stroke-opacity=".04"/></pattern>
  <clipPath id="card"><rect width="{w}" height="{h}" rx="24"/></clipPath>
</defs>
<style>
  text {{ font-family: {SANS}; }}
  .g {{ font-size: 54px; font-weight: 800; fill: #E6EDF3; opacity: 0; animation: greet {cycle:.1f}s infinite; }}
  @keyframes greet {{ 0% {{ opacity: 0; transform: translateY(14px); }} {on*0.15:.2f}% {{ opacity: 1; transform: translateY(0); }}
    {on*0.85:.2f}% {{ opacity: 1; transform: translateY(0); }} {on:.2f}% {{ opacity: 0; transform: translateY(-14px); }} 100% {{ opacity: 0; }} }}
  .wave {{ font-size: 44px; }}
  .name {{ font-size: 64px; font-weight: 900; letter-spacing: -1.5px; }}
  .sub {{ font-size: 21px; fill: #8B949E; }}
  .fade {{ opacity: 0; animation: up .9s ease-out forwards; }}
  .pill {{ opacity: 0; animation: up .6s ease-out forwards; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  .spin {{ transform-origin: {cx}px {cy}px; animation: spin linear infinite; }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  .drift1 {{ animation: d1 14s ease-in-out infinite alternate; }}
  .drift2 {{ animation: d2 17s ease-in-out infinite alternate; }}
  @keyframes d1 {{ to {{ transform: translate(160px, 60px); }} }}
  @keyframes d2 {{ to {{ transform: translate(-200px, -40px); }} }}
  .tw {{ animation: tw 3s ease-in-out infinite; opacity: .15; }}
  @keyframes tw {{ 50% {{ opacity: .7; }} }}
  .core {{ animation: pulse 3s ease-in-out infinite; transform-origin: {cx}px {cy}px; }}
  @keyframes pulse {{ 50% {{ transform: scale(1.08); }} }}
</style>
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" fill="url(#grid)"/>
  <circle class="drift1" cx="250" cy="80" r="320" fill="url(#o1)"/>
  <circle class="drift2" cx="980" cy="320" r="300" fill="url(#o2)"/>
  <circle class="drift1" cx="700" cy="420" r="220" fill="url(#o3)"/>
  {stars}
  {greet}
  <g class="fade" style="animation-delay:.3s"><text class="name" x="68" y="228" fill="url(#name)">I'm Satyam Regmi</text></g>
  <g class="fade" style="animation-delay:.7s"><text class="sub" x="72" y="270">I build apps people open every day, and I study how minds learn.</text></g>
  {''.join(pills)}
  {''.join(orbit_svg)}
  <g class="core"><circle cx="{cx}" cy="{cy}" r="34" fill="#161b22" stroke="url(#name)" stroke-width="2.5"/>
  <text x="{cx}" y="{cy+8}" font-size="22" font-weight="800" fill="#E6EDF3" text-anchor="middle">SR</text></g>
</g>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="24" fill="none" stroke="#30363d"/>
</svg>'''
    (OUT / "hero.svg").write_text(svg, encoding="utf-8")


# --------------------------------------------------------------------------
# Terminal
# --------------------------------------------------------------------------

def terminal():
    w = 900
    P = "#3DDC84"  # prompt colour
    # (kind, segments) where segments are (text, colour)
    script = [
        ("cmd", "whoami"),
        ("out", [("Satyam Regmi", "#E6EDF3"), (" · builder & researcher · satym.me", "#8B949E")]),
        ("gap", None),
        ("cmd", "cat now.txt"),
        ("out", [("🎓  ", ""), ("B.S. Computer Science", "#58A6FF"), (" @ Caldwell University  (class of 2028)", "#8B949E")]),
        ("out", [("🧠  ", ""), ("Research Assistant", "#BC8CFF"), (" @ CogAI Lab, advised by Dr. Vladislav Veksler", "#8B949E")]),
        ("out", [("📰  ", ""), ("Founder", "#F0883E"), (" @ All Nepali News  (12,000+ readers since 2022)", "#8B949E")]),
        ("out", [("🤝  ", ""), ("Vice President", "#3DDC84"), (" @ Google Developer Group, Caldwell", "#8B949E")]),
        ("gap", None),
        ("cmd", "ls ~/shipped"),
        ("out", [("all-nepali-news/  all-india-news/  retex/  foldrs/  resumely/  guide-of-visa/", "#58A6FF")]),
        ("gap", None),
        ("cmd", "echo $MOTTO"),
        ("out", [("\"Let's build something.\"", "#F778BA")]),
    ]
    line_h, top = 26, 70
    rows = []
    t = 0.6  # running time in seconds
    y = top
    for kind, data in script:
        if kind == "gap":
            y += line_h * 0.45
            continue
        if kind == "cmd":
            n = len(data)
            dur = max(0.35, n * 0.06)
            text_w = 26 + n * 10.85 + 4
            rows.append(
                f'<g><text x="28" y="{y:.0f}"><tspan fill="{P}">satyam@satym.me</tspan><tspan fill="#8B949E">:</tspan><tspan fill="#58A6FF">~</tspan><tspan fill="#8B949E">$ </tspan></text>'
                f'<g class="ln" style="animation-delay:{t:.2f}s"><text x="232" y="{y:.0f}" fill="#E6EDF3">{escape(data)}</text>'
                f'<rect class="cover" x="230" y="{y-19:.0f}" width="{text_w:.0f}" height="26" fill="#0d1117" style="animation:type {dur:.2f}s steps({n}) {t:.2f}s forwards"/></g></g>'
            )
            # hide the prompt itself until its turn
            rows[-1] = rows[-1].replace("<g><text", f'<g class="ln" style="animation-delay:{t:.2f}s"><text', 1)
            t += dur + 0.35
        else:
            spans = "".join(
                f'<tspan{f" fill={chr(34)}{c}{chr(34)}" if c else ""}>{escape(s)}</tspan>' for s, c in data
            )
            rows.append(f'<text class="ln" style="animation-delay:{t:.2f}s" x="28" y="{y:.0f}">{spans}</text>')
            t += 0.18
        y += line_h
    cursor_y = y
    h = int(cursor_y + 34)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Terminal: whoami → Satyam Regmi, builder and researcher.">
<style>
  text {{ font-family: {MONO}; font-size: 17px; }}
  .ln {{ opacity: 0; animation: show .01s forwards; }}
  @keyframes show {{ to {{ opacity: 1; }} }}
  @keyframes type {{ to {{ transform: translateX({w}px); }} }}
  .cur {{ opacity: 0; animation: show .01s {t:.2f}s forwards, blink 1s step-end {t:.2f}s infinite; }}
  @keyframes blink {{ 50% {{ fill-opacity: 0; }} }}
</style>
<rect width="{w}" height="{h}" rx="14" fill="#0d1117"/>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="none" stroke="#30363d"/>
<path d="M14 .5H{w-14}A13.5 13.5 0 0 1 {w-.5} 14V40H.5V14A13.5 13.5 0 0 1 14 .5Z" fill="#161b22"/>
<line x1="0" y1="40" x2="{w}" y2="40" stroke="#30363d"/>
<circle cx="24" cy="20" r="6.5" fill="#FF5F57"/><circle cx="46" cy="20" r="6.5" fill="#FEBC2E"/><circle cx="68" cy="20" r="6.5" fill="#28C840"/>
<text x="{w/2:.0f}" y="25" fill="#8B949E" font-size="13" text-anchor="middle">satyam@satym.me — zsh</text>
{chr(10).join(rows)}
<g class="cur"><text x="28" y="{cursor_y:.0f}"><tspan fill="{P}">satyam@satym.me</tspan><tspan fill="#8B949E">:</tspan><tspan fill="#58A6FF">~</tspan><tspan fill="#8B949E">$ </tspan></text>
<rect x="232" y="{cursor_y-17:.0f}" width="10" height="21" fill="#E6EDF3"/></g>
</svg>'''
    (OUT / "terminal.svg").write_text(svg, encoding="utf-8")


# --------------------------------------------------------------------------
# Project cards
# --------------------------------------------------------------------------

PROJECTS = [
    dict(slug="all-nepali-news", icon="📰", title="All Nepali News", kicker="Android · iOS · Web",
         lines=["Distraction-free news for Nepali readers.", "Founded in 2022 and still running it."],
         stat="12,000+ readers", tech=["Kotlin", "React Native", "Python", "PHP"], c1="#F0883E", c2="#F778BA"),
    dict(slug="all-india-news", icon="🗞️", title="All India News", kicker="Android · iOS",
         lines=["Native, ad-free news reading", "across India's languages."],
         stat="13+ languages", tech=["Kotlin", "Jetpack Compose", "Python"], c1="#FF9933", c2="#3DDC84"),
    dict(slug="retex", icon="📝", title="ReTeX", kicker="Language · npm package",
         lines=["A markup language for résumés, CVs and", "portfolios, with four production renderers."],
         stat="Published on npm", tech=["TypeScript", "Compiler", "Markdown"], c1="#58A6FF", c2="#BC8CFF"),
    dict(slug="resumely", icon="💼", title="Resumely", kicker="AI · Browser extension",
         lines=["Detects a job page's ATS, autofills the", "application and tracks every submission."],
         stat="AI résumé builder", tech=["TypeScript", "Extension", "AI"], c1="#BC8CFF", c2="#F778BA"),
    dict(slug="foldrs", icon="📂", title="Foldrs.Net", kicker="Web · Collaboration",
         lines=["A shared space where startup teams", "trade ideas, files and progress."],
         stat="For startups", tech=["Next.js", "Node.js", "MongoDB"], c1="#3DDC84", c2="#58A6FF"),
    dict(slug="guide-of-visa", icon="🛂", title="Guide of Visa", kicker="Web · AI",
         lines=["Visa guidance by country, application", "tracking and AI mock interviews."],
         stat="AI interviewer", tech=["Remix", "Python", "Supabase", "Firebase"], c1="#0EA5E9", c2="#22C55E"),
    dict(slug="llama-web-builder", icon="🦙", title="LLAMA Web Builder", kicker="AI · Voice",
         lines=["Speak a website or show a screenshot,", "and an AI model builds it for you."],
         stat="Presented at Meta LLAMA", tech=["Next.js", "LLAMA", "Voice"], c1="#4F9BFF", c2="#BC8CFF"),
    dict(slug="text-to-speech", icon="🗣️", title="Text to Speech", kicker="AI model · API",
         lines=["Turns text in any language into speech,", "on Hugging Face and as an API."],
         stat="Hugging Face Space", tech=["Python", "Hugging Face", "TTS"], c1="#FFD21E", c2="#F0883E"),
]


def card(p):
    w, h = 420, 234
    pills, x = [], 24
    for t in p["tech"]:
        pw = 18 + len(t) * 7.4
        pills.append(f'<rect x="{x}" y="186" width="{pw:.0f}" height="26" rx="13" fill="#21262d" stroke="#30363d"/>'
                     f'<text x="{x+pw/2:.0f}" y="203.5" fill="#C9D1D9" font-size="12.5" text-anchor="middle">{escape(t)}</text>')
        x += pw + 8
    body = "".join(f'<text x="24" y="{136+i*21}" class="d">{escape(l)}</text>' for i, l in enumerate(p["lines"]))
    sw = 22 + len(p["stat"]) * 7.3
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(p['title'])}: {escape(' '.join(p['lines']))}">
<defs>
  <linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p['c1']}"/><stop offset="1" stop-color="{p['c2']}"/></linearGradient>
  <radialGradient id="glow" cx="1" cy="0" r="1"><stop offset="0" stop-color="{p['c1']}" stop-opacity=".22"/><stop offset="1" stop-color="{p['c1']}" stop-opacity="0"/></radialGradient>
  <linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <clipPath id="c"><rect width="{w}" height="{h}" rx="18"/></clipPath>
</defs>
<style>
  text {{ font-family: {SANS}; }}
  .t {{ font-size: 23px; font-weight: 800; fill: #E6EDF3; }}
  .k {{ font-size: 12.5px; font-weight: 600; fill: #8B949E; letter-spacing: .6px; text-transform: uppercase; }}
  .d {{ font-size: 15px; fill: #C9D1D9; }}
  .sh {{ animation: sh 6s ease-in-out infinite; }}
  @keyframes sh {{ 0%, 60% {{ transform: translateX(-{w}px); }} 100% {{ transform: translateX({w}px); }} }}
  .bd {{ stroke-dasharray: 40 1200; animation: run 7s linear infinite; }}
  @keyframes run {{ to {{ stroke-dashoffset: -1240; }} }}
</style>
<g clip-path="url(#c)">
  <rect width="{w}" height="{h}" fill="#0d1117"/>
  <rect width="{w}" height="{h}" fill="url(#glow)"/>
  <rect class="sh" width="{w}" height="{h}" fill="url(#shine)"/>
</g>
<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="17.5" fill="none" stroke="#30363d" stroke-width="1.5"/>
<rect class="bd" x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="17.5" fill="none" stroke="url(#b)" stroke-width="2.5" stroke-linecap="round"/>
<rect x="24" y="22" width="48" height="48" rx="12" fill="url(#b)" fill-opacity=".18" stroke="url(#b)"/>
<text x="48" y="55" font-size="24" text-anchor="middle">{p['icon']}</text>
<text x="86" y="44" class="t">{escape(p['title'])}</text>
<text x="86" y="64" class="k">{escape(p['kicker'])}</text>
<rect x="24" y="86" width="{sw:.0f}" height="24" rx="12" fill="url(#b)" fill-opacity=".16"/>
<text x="{24+sw/2:.0f}" y="102.5" font-size="12" font-weight="700" fill="{p['c1']}" text-anchor="middle">{escape(p['stat'])}</text>
{body}
{''.join(pills)}
<text x="{w-24}" y="205" font-size="18" fill="#8B949E" text-anchor="end">↗</text>
</svg>'''
    (OUT / "projects" / f"{p['slug']}.svg").write_text(svg, encoding="utf-8")


# --------------------------------------------------------------------------
# Section headers
# --------------------------------------------------------------------------

SECTIONS = {
    "about": ("01", "whoami", "#58A6FF"),
    "projects": ("02", "things I've shipped", "#BC8CFF"),
    "research": ("03", "research & events", "#F778BA"),
    "stack": ("04", "tech stack", "#3DDC84"),
    "activity": ("05", "github activity", "#F0883E"),
    "connect": ("06", "let's build something", "#58A6FF"),
}


def header(slug, num, label, color):
    w, h = 900, 64
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient></defs>
<style>
  text {{ font-family: {MONO}; }}
  .bar {{ transform-origin: 0 0; animation: grow 1.2s cubic-bezier(.2,.8,.2,1) forwards; transform: scaleX(0); }}
  @keyframes grow {{ to {{ transform: scaleX(1); }} }}
  .c {{ animation: blink 1s step-end infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
</style>
<text x="0" y="34" font-size="15" fill="{color}" font-weight="700">{num} /</text>
<text x="52" y="34" font-size="26" fill="#8B949E" font-weight="700">~/<tspan fill="{color}">{escape(label)}</tspan><tspan class="c" fill="{color}">_</tspan></text>
<rect class="bar" x="0" y="52" width="{w}" height="2" fill="url(#l)"/>
</svg>'''
    (OUT / f"header-{slug}.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    hero()
    terminal()
    for p in PROJECTS:
        card(p)
    for slug, (num, label, color) in SECTIONS.items():
        header(slug, num, label, color)
    print("Assets written to", OUT)
