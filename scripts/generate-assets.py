#!/usr/bin/env python3
"""Generate the SVG assets used by the profile README.

Run from the repository root:  python3 scripts/generate-assets.py

Every asset is written twice, as name-light.svg and name-dark.svg, so the
README can pick the one that matches the reader's GitHub theme. Edit the
data below and re-run to regenerate assets/.

Brand icons (GitHub, X, YouTube) are from Simple Icons (CC0).
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent / "assets"

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans','Noto Sans Devanagari','Noto Sans JP',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

# GitHub's own light and dark palettes, plus one accent colour.
THEMES = {
    "light": dict(fg="#1F2328", muted="#59636E", subtle="#818B98", line="#D1D9E0",
                  surface="#FFFFFF", accent="#C8102E", btn_fg="#FFFFFF", btn_bg="#1F2328"),
    "dark": dict(fg="#F0F6FC", muted="#9198A1", subtle="#656C76", line="#3D444D",
                 surface="#0D1117", accent="#FF7B88", btn_fg="#0D1117", btn_bg="#F0F6FC"),
}

# --------------------------------------------------------------------------
# Content
# --------------------------------------------------------------------------

GREETINGS = ["Hello", "नमस्ते", "Hola", "Bonjour", "Ciao", "こんにちは", "Hallo", "Olá"]

FACTS = [
    ("Education", "Caldwell University", "B.S. Computer Science, 2028"),
    ("Research", "CogAI Lab", "Research Assistant"),
    ("Founder", "All Nepali News", "12,000+ readers since 2022"),
    ("Community", "Google Developer Group", "Vice President"),
]

PROJECTS = [
    dict(slug="all-nepali-news", title="All Nepali News", kind="Android · iOS · Web", stat="12,000+ readers",
         lines=["A distraction-free news app for Nepali", "readers. Founded in 2022 and still running."],
         tech="Kotlin · React Native · Python · PHP"),
    dict(slug="all-india-news", title="All India News", kind="Android · iOS", stat="13+ languages",
         lines=["A native, ad-free news app for readers", "across India, in more than 13 languages."],
         tech="Kotlin · Jetpack Compose · Python"),
    dict(slug="retex", title="ReTeX", kind="Language · npm", stat="Open source",
         lines=["A markup language for résumés, CVs and", "portfolios, with four production renderers."],
         tech="TypeScript · Compiler"),
    dict(slug="resumely", title="Resumely", kind="Browser extension", stat="AI",
         lines=["Detects a job page's ATS, autofills the", "application and tracks every submission."],
         tech="TypeScript · Browser Extension"),
    dict(slug="foldrs", title="Foldrs.Net", kind="Web app", stat="Collaboration",
         lines=["A shared workspace where startup teams", "keep their ideas, files and progress."],
         tech="Next.js · Node.js · MongoDB"),
    dict(slug="guide-of-visa", title="Guide of Visa", kind="Web app", stat="AI interviews",
         lines=["Country-by-country visa guidance, application", "tracking and AI-run mock interviews."],
         tech="Remix · Python · Supabase · Firebase"),
    dict(slug="llama-web-builder", title="LLAMA Web Builder", kind="AI · Voice", stat="Meta LLAMA, NYC",
         lines=["Describe a website out loud or show a", "screenshot, and a model builds it for you."],
         tech="Next.js · Llama · Speech"),
    dict(slug="text-to-speech", title="Text to Speech", kind="Model · API", stat="Hugging Face",
         lines=["Turns text in any language into speech,", "as a Hugging Face Space and an API."],
         tech="Python · Hugging Face"),
]

# Simple Icons paths (24x24 viewBox) and a few hand-drawn stroke icons.
BRAND = {
    "github": "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12",
    "x": "M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z",
    "youtube": "M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z",
    "linkedin": "M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z",
}
STROKE = {
    "globe": '<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c2.6 2.8 3.9 6 3.9 9.5S14.6 18.7 12 21.5M12 2.5C9.4 5.3 8.1 8.5 8.1 12s1.3 6.7 3.9 9.5"/>',
    "file": '<path d="M14 2.5H6.5a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z"/><path d="M14 2.5V8h5.5M8.5 13h7M8.5 17h7"/>',
    "mail": '<rect x="2.5" y="4.5" width="19" height="15" rx="2"/><path d="m3 6 9 7 9-7"/>',
    "cube": '<path d="M12 2.5 20.5 7v10L12 21.5 3.5 17V7z"/><path d="M3.5 7 12 11.5 20.5 7M12 11.5v10"/>',
    "chat": '<path d="M20.5 12a8.5 8.5 0 0 1-12.3 7.6L3.5 21l1.4-4.4A8.5 8.5 0 1 1 20.5 12z"/>',
}

BUTTONS = [
    # slug, label, icon, primary?
    ("portfolio", "satym.me", "globe", True),
    ("resume", "Résumé", "file", False),
    ("linkedin", "LinkedIn", "linkedin", False),
    ("email", "Email", "mail", False),
    ("3d", "3D portfolio", "cube", False),
    ("ai", "Talk to my AI", "chat", False),
    ("x", "X", "x", False),
    ("youtube", "YouTube", "youtube", False),
    ("github", "GitHub", "github", False),
]


def write(name, theme, svg):
    path = ROOT / f"{name}-{theme}.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")


# --------------------------------------------------------------------------
# Hero
# --------------------------------------------------------------------------

def hero(theme, t):
    w, h = 900, 290
    step = 2.4
    n = len(GREETINGS)
    on = 100 / n
    greet = "".join(
        f'<text class="g" style="animation-delay:{i*step:.1f}s" x="0" y="30">{escape(word)},</text>'
        for i, word in enumerate(GREETINGS)
    )
    col_w = w / len(FACTS)
    facts = []
    for i, (label, value, sub) in enumerate(FACTS):
        x = i * col_w
        facts.append(
            f'<text x="{x:.0f}" y="216" class="lab">{escape(label.upper())}</text>'
            f'<text x="{x:.0f}" y="243" class="val">{escape(value)}</text>'
            f'<text x="{x:.0f}" y="266" class="sub">{escape(sub)}</text>'
        )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Satyam Regmi. Builder and researcher.">
<style>
  text {{ font-family: {SANS}; }}
  .g {{ font-family: {MONO}; font-size: 19px; fill: {t['accent']}; opacity: 0; animation: g {n*step:.1f}s infinite; }}
  @keyframes g {{ 0% {{ opacity: 0; }} {on*0.12:.2f}% {{ opacity: 1; }} {on*0.88:.2f}% {{ opacity: 1; }} {on:.2f}% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}
  .name {{ font-size: 56px; font-weight: 700; letter-spacing: -2px; fill: {t['fg']}; }}
  .role {{ font-size: 19.5px; fill: {t['muted']}; }}
  .lab {{ font-family: {MONO}; font-size: 11.5px; letter-spacing: 1.5px; fill: {t['subtle']}; }}
  .val {{ font-size: 16.5px; font-weight: 600; fill: {t['fg']}; }}
  .sub {{ font-size: 14px; fill: {t['muted']}; }}
</style>
{greet}
<text x="-2" y="96" class="name">I'm Satyam Regmi.</text>
<text x="0" y="138" class="role">I build apps people open every day, and I study how minds learn.</text>
<line x1="0" y1="176.5" x2="{w}" y2="176.5" stroke="{t['line']}"/>
{''.join(facts)}
</svg>'''
    write("hero", theme, svg)


# --------------------------------------------------------------------------
# Project cards
# --------------------------------------------------------------------------

def card(p, theme, t):
    w, h = 440, 208
    desc = "".join(f'<text x="24" y="{104+i*22}" class="d">{escape(l)}</text>' for i, l in enumerate(p["lines"]))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(p['title'])}. {escape(' '.join(p['lines']))}">
<style>
  text {{ font-family: {SANS}; }}
  .k {{ font-family: {MONO}; font-size: 11.5px; letter-spacing: 1.2px; fill: {t['subtle']}; }}
  .s {{ font-family: {MONO}; font-size: 11.5px; letter-spacing: 1.2px; fill: {t['accent']}; }}
  .t {{ font-size: 22px; font-weight: 650; letter-spacing: -.3px; fill: {t['fg']}; }}
  .d {{ font-size: 15px; fill: {t['muted']}; }}
  .x {{ font-family: {MONO}; font-size: 12.5px; fill: {t['muted']}; }}
</style>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{t['surface']}" stroke="{t['line']}"/>
<text x="24" y="38" class="k">{escape(p['kind'].upper())}</text>
<text x="{w-24}" y="38" class="s" text-anchor="end">{escape(p['stat'].upper())}</text>
<text x="24" y="72" class="t">{escape(p['title'])}</text>
{desc}
<line x1="24" y1="157.5" x2="{w-24}" y2="157.5" stroke="{t['line']}"/>
<text x="24" y="185" class="x">{escape(p['tech'])}</text>
<path d="M{w-36} 185l8-8m-6 0h6v6" fill="none" stroke="{t['muted']}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''
    write(f"projects/{p['slug']}", theme, svg)


# --------------------------------------------------------------------------
# Buttons
# --------------------------------------------------------------------------

def button(slug, label, icon, primary, theme, t):
    h = 40
    char_w = 8.1
    text_w = sum(char_w * (0.62 if c in "il.I'" else 1.0) for c in label)
    w = round(16 + 16 + 9 + text_w + 18)
    bg = t["btn_bg"] if primary else t["surface"]
    fg = t["btn_fg"] if primary else t["fg"]
    stroke = t["btn_bg"] if primary else t["line"]
    if icon in BRAND:
        ic = f'<path transform="translate(16 12) scale(.6667)" fill="{fg}" d="{BRAND[icon]}"/>'
    else:
        ic = (f'<g transform="translate(16 12) scale(.6667)" fill="none" stroke="{fg}" stroke-width="2"'
              f' stroke-linecap="round" stroke-linejoin="round">{STROKE[icon]}</g>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" fill="{bg}" stroke="{stroke}"/>
{ic}
<text x="41" y="25.5" font-family="{SANS}" font-size="14.5" font-weight="600" fill="{fg}">{escape(label)}</text>
</svg>'''
    write(f"buttons/{slug}", theme, svg)


if __name__ == "__main__":
    for theme, t in THEMES.items():
        hero(theme, t)
        for p in PROJECTS:
            card(p, theme, t)
        for b in BUTTONS:
            button(*b, theme, t)
    print("Assets written to", ROOT)
