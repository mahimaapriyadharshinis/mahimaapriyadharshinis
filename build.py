import html
import os

U = "mahimaapriyadharshinis"

# Strict palette: black, white, grey, orange only
WHITE = "#ffffff"
PAPER = "#f5f5f5"
GRID = "#eaeaea"
GREY_LIGHT = "#d4d4d4"
GREY = "#6e6e6e"
GREY_DARK = "#3a3a3a"
BLACK = "#111111"
ORANGE = "#ff5c00"

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Courier New',monospace"

os.makedirs("assets", exist_ok=True)


def esc(s):
    return html.escape(s, quote=False)


# Compact 5x7 crisp bitmap pixel font (no web fonts, exact integer <rect> pixels)
FONT_5X7 = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".####", "#....", "#....", "#..##", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#..##", "#.#.#", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "..##.", ".#...", "#....", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["#...#", "#...#", "#...#", "#####", "....#", "....#", "....#"],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "####.", "#...#", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "...#.", ".##.."],
    ".": [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    "/": ["....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "%": ["##..#", "##.#.", "..#..", ".#...", "#.##.", "#..##", "....."],
    "-": [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    ":": [".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
}


def pixel_text(text, x, y, px=5, color=BLACK, gap=1, shadow=None, shadow_offset=None):
    rects = []
    cx = x
    s = text.upper()
    # Narrow advance slightly for '.' so metrics like 0.729 / 31.6% look tight & balanced
    if shadow and shadow_offset:
        sdx, sdy = shadow_offset
        rects.append(pixel_text(text, x + sdx, y + sdy, px, shadow, gap))
    for ch in s:
        glyph = FONT_5X7.get(ch, FONT_5X7[" "])
        if ch == ".":
            cols = (1, 2)
        else:
            cols = range(5)
        for ry, row in enumerate(glyph):
            for rx_idx, col_i in enumerate(cols):
                if row[col_i] == "#":
                    rects.append(
                        f'<rect x="{cx + rx_idx * px}" y="{y + ry * px}" '
                        f'width="{px}" height="{px}" fill="{color}"/>'
                    )
        cx += (len(cols) + gap) * px
    return "".join(rects)


def pixel_text_width(text, px=5, gap=1):
    s = text.upper()
    total = 0
    for i, ch in enumerate(s):
        w = 2 if ch == "." else 5
        total += w * px
        if i < len(s) - 1:
            total += gap * px
    return total


def pixel_sprite(rows, x, y, px, palette):
    out = []
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch in palette:
                out.append(
                    f'<rect x="{x + c * px}" y="{y + r * px}" '
                    f'width="{px}" height="{px}" fill="{palette[ch]}"/>'
                )
    return "".join(out)


def svg(name, w, h, title, body, css=""):
    content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges" role="img" '
        f'aria-label="{html.escape(title, quote=True)}">'
        f"<title>{esc(title)}</title>"
        f"<style>{css}@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important}}}}</style>"
        "<defs>"
        '<pattern id="pxgrid" width="16" height="16" patternUnits="userSpaceOnUse">'
        f'<path d="M16 0H0V16" fill="none" stroke="{GRID}" stroke-width="1"/>'
        "</pattern>"
        "</defs>"
        f"{body}</svg>"
    )
    with open(f"assets/{name}.svg", "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------------------
# HERO: minimal light pixelated banner (name + retro pixel computer sprite)
# ---------------------------------------------------------------------------
MONITOR_SPRITE = [
    "..##################..",
    ".#LLLLLLLLLLLLLLLLLL#.",
    ".#L################L#.",
    ".#L#WWWWWWWWWWWWWW#L#.",
    ".#L#WWWWWWWWWWWWWW#L#.",
    ".#L#WWGGGGWWWWWOWW#L#.",
    ".#L#WWWWWWWWWWWWWW#L#.",
    ".#L#WWGGGGGGGWWWWW#L#.",
    ".#L#WWWWWWWWWWWWWW#L#.",
    ".#L#WWWWWWWWWWWWWW#L#.",
    ".#L################L#.",
    ".#LLLLLLLLLLLLLLLLOO#.",
    "..##################..",
    "........######........",
    "......##########......",
    "....##############....",
    "...#G#G#G#G#G#G#G##...",
    "..##################..",
]
PAL = {
    "#": BLACK,
    "L": GREY_LIGHT,
    "G": GREY,
    "W": WHITE,
    "O": ORANGE,
}

# Blinking orange pixel block inside the monitor screen (x=8, y=5 in sprite grid)
SP_X, SP_Y, SP_PX = 716, 62, 10
hero_body = (
    # Hard pixel drop shadow
    f'<rect x="8" y="8" width="988" height="284" fill="{BLACK}"/>'
    # Crisp white card frame with subtle pixel graph paper grid
    f'<rect x="2" y="2" width="988" height="284" fill="{WHITE}" stroke="{BLACK}" stroke-width="4"/>'
    f'<rect x="4" y="4" width="984" height="280" fill="url(#pxgrid)"/>'
    # Top minimal title bar
    f'<rect x="4" y="4" width="984" height="32" fill="{PAPER}"/>'
    f'<line x1="2" y1="36" x2="990" y2="36" stroke="{BLACK}" stroke-width="3"/>'
    f'<rect x="18" y="14" width="12" height="12" fill="{ORANGE}"/>'
    f'<rect x="38" y="14" width="12" height="12" fill="{BLACK}"/>'
    f'<rect x="58" y="14" width="12" height="12" fill="{GREY_LIGHT}"/>'
    f'<text x="970" y="25" font-family="{MONO}" font-size="13" fill="{GREY}" text-anchor="end">PROFILE.EXE</text>'
    # Left pixel wordmark (identical scale, color & orange shadow on both lines)
    + pixel_text("MAHIMAA", 46, 74, px=7, color=BLACK, gap=1, shadow=ORANGE, shadow_offset=(3, 3))
    + pixel_text("PRIYADHARSHINI", 46, 141, px=7, color=BLACK, gap=1, shadow=ORANGE, shadow_offset=(3, 3))
    # Crisp orange pixel rule + short minimal tagline
    + f'<rect x="46" y="212" width="56" height="6" fill="{ORANGE}"/>'
    + f'<rect x="110" y="212" width="12" height="6" fill="{BLACK}"/>'
    + f'<rect x="130" y="212" width="6" height="6" fill="{GREY_LIGHT}"/>'
    + f'<text x="46" y="248" font-family="{MONO}" font-size="17" fill="{GREY_DARK}">projects &amp; skills</text>'
    # Subtle pixel divider between text and sprite
    + f'<line x1="656" y1="56" x2="656" y2="264" stroke="{GREY_LIGHT}" stroke-width="2" stroke-dasharray="6 6"/>'
    # Right retro pixel computer sprite + subtle animated blinking screen cursor
    + pixel_sprite(MONITOR_SPRITE, SP_X, SP_Y, SP_PX, PAL)
    + f'<rect class="blk" x="{SP_X + 12 * SP_PX}" y="{SP_Y + 7 * SP_PX}" width="{SP_PX}" height="{SP_PX}" fill="{ORANGE}"/>'
    # Tiny decorative pixel dust squares around monitor (strictly grey/orange)
    + f'<rect class="dot" x="690" y="96" width="8" height="8" fill="{ORANGE}"/>'
    + f'<rect x="946" y="130" width="8" height="8" fill="{GREY_LIGHT}"/>'
    + f'<rect x="938" y="84" width="6" height="6" fill="{BLACK}"/>'
)

hero_css = (
    ".blk{animation:blink 1.2s steps(2,end) infinite}"
    "@keyframes blink{0%{opacity:1}50%{opacity:0}}"
    ".dot{animation:pop 2.4s steps(2,end) infinite}"
    "@keyframes pop{0%{transform:translateY(0)}50%{transform:translateY(-8px)}}"
)
svg("hero", 1000, 296, "Mahimaa Priyadharshini — Projects and Skills", hero_body, hero_css)

# ---------------------------------------------------------------------------
# SECTION HEADERS (pixel font, ultra minimal, pure light theme)
# ---------------------------------------------------------------------------
def make_section_header(filename, label, sublabel=""):
    pw = pixel_text_width(label, px=4, gap=1)
    bar_x = 34 + pw + 20
    sub = (
        f'<text x="994" y="34" font-family="{MONO}" font-size="13" fill="{GREY}" text-anchor="end">{esc(sublabel)}</text>'
        if sublabel
        else ""
    )
    line_end = 994 - (len(sublabel) * 9 + 16 if sublabel else 0)
    body = (
        f'<rect x="2" y="14" width="18" height="18" fill="{ORANGE}"/>'
        f'<rect x="6" y="18" width="10" height="10" fill="{BLACK}"/>'
        + pixel_text(label, 34, 10, px=4, color=BLACK, gap=1)
        + f'<line x1="{bar_x}" y1="24" x2="{line_end}" y2="24" stroke="{BLACK}" stroke-width="2" stroke-dasharray="8 6"/>'
        + sub
    )
    svg(filename, 1000, 48, label, body)


make_section_header("sec_projects", "PROJECTS", "click card for code")
make_section_header("sec_skills", "SKILLS", "languages · stack · tools")

# ---------------------------------------------------------------------------
# PROJECT CARDS (8 clickable pixel cards in 2 columns, NO research paper mentions)
# ---------------------------------------------------------------------------
cards = [
    ("repomind", "RepoMind", "0.729", "Recall@8 with hybrid search", "Code Q&A that cites lines or refuses", "Python · FastAPI · Qdrant"),
    ("haleeco", "HaLeeCo", "50+", "automated tests", "Coding problems become SM-2 flashcards", "React · TypeScript · Express"),
    ("llm", "GPT from scratch", "2.04", "val loss with RoPE, from 2.84", "A transformer built layer by layer", "Python · PyTorch"),
    ("parse", "Parse Bench", "0", "external libraries", "C-like compiler down to x86-64", "C99 · x86-64 · 65 tests"),
    ("apple", "Apple Picker", "19/20", "simulated picks", "UR5e arm with a five-finger hand", "ROS 2 · Gazebo · Python"),
    ("care", "CARESync", "31.6%", "fewer messages in simulation", "Urgency-based hospital sync (team)", "Python · FastAPI · SDN"),
    ("scent", "AI Scent Advisor", "9", "node LangGraph pipeline", "Fragrance advice, Tamil and Hindi", "Django REST · MongoDB · Sarvam AI"),
    ("saree", "Saree Chatbot", "13K+", "records searchable", "Ask for sarees in plain language", "n8n · Gemini API · JavaScript"),
]

CW, CH = 496, 224
for i, (n, name, metric, lab, desc, stack) in enumerate(cards):
    is_orange = i % 4 in (0, 3)
    accent = ORANGE if is_orange else BLACK
    tag_fill = ORANGE if is_orange else BLACK
    idx = f"{i+1:02d}"
    card_body = (
        # Crisp hard pixel drop shadow (zero blur!)
        f'<rect x="6" y="6" width="{CW-8}" height="{CH-8}" fill="{BLACK}"/>'
        # Pure white card body with faint square pixel grid
        f'<rect x="1.5" y="1.5" width="{CW-9}" height="{CH-9}" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>'
        f'<rect x="3" y="3" width="{CW-12}" height="{CH-12}" fill="url(#pxgrid)"/>'
        # Classic pixel titlebar
        f'<rect x="3" y="3" width="{CW-12}" height="36" fill="{PAPER}"/>'
        f'<line x1="2" y1="39" x2="{CW-8}" y2="39" stroke="{BLACK}" stroke-width="2.5"/>'
        f'<rect x="16" y="15" width="12" height="12" fill="{tag_fill}"/>'
        f'<text x="38" y="27" font-family="{MONO}" font-size="18" font-weight="700" fill="{BLACK}">{esc(name)}</text>'
        f'<text x="{CW-24}" y="26" font-family="{MONO}" font-size="14" font-weight="700" fill="{GREY}" text-anchor="end">{idx} -&gt;</text>'
        # Crisp bitmap pixel-font BIG metric
        + pixel_text(metric, 22, 62, px=6, color=accent, gap=1)
        + f'<text x="22" y="128" font-family="{MONO}" font-size="14.5" fill="{GREY}">{esc(lab)}</text>'
        # Hairline pixel rule
        + f'<line x1="22" y1="146" x2="{CW-30}" y2="146" stroke="{GREY_LIGHT}" stroke-width="2" stroke-dasharray="4 4"/>'
        # Description & stack
        + f'<text x="22" y="172" font-family="{MONO}" font-size="16" fill="{BLACK}">{esc(desc)}</text>'
        + f'<text x="22" y="199" font-family="{MONO}" font-size="13.5" font-weight="700" fill="{ORANGE if not is_orange else GREY_DARK}">{esc(stack)}</text>'
    )
    svg(
        n,
        CW,
        CH,
        f"{name}: {desc}. {metric} {lab}. Stack: {stack}.",
        card_body,
    )

# ---------------------------------------------------------------------------
# SKILLS PANEL (pure light pixelated chips, strictly black/white/grey/orange)
# ---------------------------------------------------------------------------
skill_groups = [
    ("LANGUAGES", ["Java", "Python", "C", "C++", "JavaScript", "TypeScript", "SQL", "HTML", "CSS"]),
    ("FRAMEWORKS", ["React", "Node.js", "Express", "FastAPI", "Django REST", "PyTorch", "LangGraph"]),
    ("DATABASES", ["PostgreSQL", "SQLite", "MongoDB", "Qdrant"]),
    ("TOOLS", ["Git", "GitHub", "Docker", "ROS 2", "Gazebo", "n8n", "Figma", "REST APIs"]),
]

SW, SH = 1000, 294
sbody = (
    f'<rect x="6" y="6" width="{SW-8}" height="{SH-8}" fill="{BLACK}"/>'
    f'<rect x="1.5" y="1.5" width="{SW-9}" height="{SH-9}" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>'
    f'<rect x="3" y="3" width="{SW-12}" height="{SH-12}" fill="url(#pxgrid)"/>'
    f'<rect x="3" y="3" width="{SW-12}" height="34" fill="{PAPER}"/>'
    f'<line x1="2" y1="37" x2="{SW-8}" y2="37" stroke="{BLACK}" stroke-width="2.5"/>'
    f'<rect x="18" y="14" width="12" height="12" fill="{ORANGE}"/>'
    f'<text x="40" y="26" font-family="{MONO}" font-size="14" font-weight="700" fill="{BLACK}">STACK.CFG</text>'
    f'<text x="{SW-24}" y="25" font-family="{MONO}" font-size="12" fill="{GREY}" text-anchor="end">4 groups</text>'
)

row_y = 62
for gi, (cat, items) in enumerate(skill_groups):
    cat_dot = ORANGE if gi % 2 == 0 else BLACK
    sbody += (
        f'<rect x="24" y="{row_y + 10}" width="8" height="8" fill="{cat_dot}"/>'
        f'<text x="42" y="{row_y + 20}" font-family="{MONO}" font-size="13.5" font-weight="700" fill="{BLACK}">{cat}</text>'
    )
    cx = 166
    for si, item in enumerate(items):
        # Generous chip width so monospace never clips on any OS
        cw = max(52, round(len(item) * 9.2 + 24))
        fill = WHITE if (gi + si) % 2 == 0 else PAPER
        chip_stroke = BLACK
        pip = ""
        tx_x = cx + (cw // 2)
        sbody += (
            f'<rect x="{cx + 3}" y="{row_y + 3}" width="{cw}" height="30" fill="{GREY_LIGHT}"/>'
            f'<rect x="{cx}" y="{row_y}" width="{cw}" height="30" fill="{fill}" stroke="{chip_stroke}" stroke-width="2"/>'
            + pip
            + f'<text x="{tx_x}" y="{row_y + 20}" font-family="{MONO}" font-size="13.5" font-weight="600" fill="{BLACK}" text-anchor="middle">{esc(item)}</text>'
        )
        cx += cw + 12
    if gi < len(skill_groups) - 1:
        sbody += f'<line x1="24" y1="{row_y + 44}" x2="{SW - 30}" y2="{row_y + 44}" stroke="{GRID}" stroke-width="2"/>'
    row_y += 58

skills_title = "Skills: " + "; ".join(f"{c}: {', '.join(xs)}" for c, xs in skill_groups)
svg("skills", SW, SH, skills_title, sbody)

# ---------------------------------------------------------------------------
# PIXEL FOOTER DIVIDER (pure black, grey, orange blocks)
# ---------------------------------------------------------------------------
div_body = (
    f'<rect x="0" y="7" width="460" height="2" fill="{GREY_LIGHT}"/>'
    f'<rect x="468" y="4" width="8" height="8" fill="{BLACK}"/>'
    f'<rect x="484" y="2" width="12" height="12" fill="{ORANGE}"/>'
    f'<rect x="504" y="4" width="8" height="8" fill="{BLACK}"/>'
    f'<rect x="520" y="7" width="480" height="2" fill="{GREY_LIGHT}"/>'
)
svg("divider", 1000, 16, "Pixel divider", div_body)

# Remove obsolete dark-theme SVG if present
obsolete = os.path.join("assets", "about.svg")
if os.path.exists(obsolete):
    os.remove(obsolete)

# ---------------------------------------------------------------------------
# README.md — ultra-minimal, light pixel theme, ONLY projects & skills
# ---------------------------------------------------------------------------
R = f"https://github.com/{U}"
repos = [
    "RepoMind",
    "Super-HaLeeCo",
    "Llm_M",
    "Parse_Bench",
    "ur_gz_apple_gripper",
    "caresync",
    "AI-fragrance-advisor",
    "saree-chatbot",
]

img = lambda n, a, w="100%": f'<img src="assets/{n}.svg" width="{w}" alt="{html.escape(a, quote=True)}">'
badge = (
    lambda label, bg, url, alt=None: (
        f'<a href="{url}">'
        f'<img src="https://img.shields.io/badge/{label}-{bg}?style=flat-square&logoColor=white" '
        f'alt="{html.escape(alt or label, quote=True)}"></a>'
    )
)

rows = []
for i in range(0, len(cards), 2):
    row_html = []
    for c, r in zip(cards[i : i + 2], repos[i : i + 2]):
        alt = f"{c[1]}: {c[4]}. {c[2]} {c[3]}"
        row_html.append(f'<a href="{R}/{r}">{img(c[0], alt, "49%")}</a>')
    rows.append(" ".join(row_html))
grid = "\n".join(rows)

md = f'''<div align="center">

{img("hero", "Mahimaa Priyadharshini — projects and skills")}

<br>

{badge("LinkedIn", "111111", "https://linkedin.com/in/mahimaa-priyadharshini-b58b15363")}
{badge("Email", "ff5c00", "mailto:mahimaapriyadharshinis@gmail.com")}
{badge("HaLeeCo_Live", "111111", "https://haleeco.onrender.com", "HaLeeCo live")}

<br><br>

{img("sec_projects", "Projects")}

{grid}

<br><br>

{img("sec_skills", "Skills")}

{img("skills", skills_title)}

<br>

{img("divider", "Divider")}

</div>
'''

with open("README.md", "w", encoding="utf-8") as f:
    f.write(md)

print("Generated light pixelated SVGs and minimal README.md successfully.")
