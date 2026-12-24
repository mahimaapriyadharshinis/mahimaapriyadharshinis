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
    if shadow and shadow_offset:
        sdx, sdy = shadow_offset
        rects.append(pixel_text(text, x + sdx, y + sdy, px, shadow, gap))
    for ch in s:
        glyph = FONT_5X7.get(ch, FONT_5X7[" "])
        cols = (1, 2) if ch == "." else range(5)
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


def svg(name, w, h, title, body, css="", bg=WHITE):
    # Solid white background rect guarantees legibility on GitHub Dark Mode too
    bg_rect = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ""
    content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" shape-rendering="crispEdges" role="img" '
        f'aria-label="{html.escape(title, quote=True)}">'
        f"<title>{esc(title)}</title>"
        f"{bg_rect}"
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
# HERO: minimal light pixelated banner (name + sleek modern pixel laptop)
# ---------------------------------------------------------------------------
def build_laptop(x, y):
    # Centered inside right column (~272px wide, ~180px tall)
    # Strictly #111111, #FFFFFF, greys, #FF5C00 — crisp pixel geometry
    lid_x, lid_y, lid_w, lid_h = x + 24, y, 224, 144
    scr_x, scr_y, scr_w, scr_h = lid_x + 12, lid_y + 14, lid_w - 24, lid_h - 24
    base_x, base_y, base_w, base_h = x, lid_y + lid_h - 2, 272, 20
    return (
        # Crisp ground shadow strip beneath laptop
        f'<rect x="{base_x + 10}" y="{base_y + base_h + 6}" width="{base_w - 12}" height="6" fill="{GREY_LIGHT}"/>'
        # Hard offset pixel shadow behind lid
        f'<rect x="{lid_x + 6}" y="{lid_y + 6}" width="{lid_w}" height="{lid_h}" fill="{GREY_LIGHT}"/>'
        # Laptop lid (sleek thin black frame)
        f'<rect x="{lid_x}" y="{lid_y}" width="{lid_w}" height="{lid_h}" fill="{BLACK}"/>'
        # Tiny webcam lens dot centered in top bezel
        f'<rect x="{lid_x + lid_w // 2 - 2}" y="{lid_y + 5}" width="4" height="4" fill="{GREY}"/>'
        # Bright crisp screen with subtle pixel border
        f'<rect x="{scr_x}" y="{scr_y}" width="{scr_w}" height="{scr_h}" fill="{WHITE}"/>'
        # Mini window header bar inside screen (matches PROFILE.EXE / STACK.CFG)
        f'<rect x="{scr_x}" y="{scr_y}" width="{scr_w}" height="18" fill="{PAPER}"/>'
        f'<line x1="{scr_x}" y1="{scr_y + 18}" x2="{scr_x + scr_w}" y2="{scr_y + 18}" stroke="{BLACK}" stroke-width="2"/>'
        f'<rect x="{scr_x + 8}" y="{scr_y + 6}" width="6" height="6" fill="{ORANGE}"/>'
        f'<rect x="{scr_x + 18}" y="{scr_y + 6}" width="6" height="6" fill="{BLACK}"/>'
        f'<rect x="{scr_x + 28}" y="{scr_y + 6}" width="6" height="6" fill="{GREY_LIGHT}"/>'
        # Clean syntax-highlighted pixel code lines inside screen
        f'<text x="{scr_x + 14}" y="{scr_y + 42}" font-family="{MONO}" font-size="11" font-weight="700" fill="{ORANGE}">&gt;_</text>'
        f'<rect x="{scr_x + 34}" y="{scr_y + 34}" width="48" height="7" fill="{BLACK}"/>'
        f'<rect x="{scr_x + 88}" y="{scr_y + 34}" width="32" height="7" fill="{GREY_LIGHT}"/>'
        f'<rect x="{scr_x + 24}" y="{scr_y + 52}" width="36" height="7" fill="{ORANGE}"/>'
        f'<rect x="{scr_x + 66}" y="{scr_y + 52}" width="64" height="7" fill="{GREY}"/>'
        f'<rect x="{scr_x + 24}" y="{scr_y + 70}" width="58" height="7" fill="{GREY_LIGHT}"/>'
        f'<rect x="{scr_x + 88}" y="{scr_y + 70}" width="26" height="7" fill="{BLACK}"/>'
        f'<rect x="{scr_x + 14}" y="{scr_y + 88}" width="30" height="7" fill="{BLACK}"/>'
        # Clean blinking orange block cursor in empty white space (no overlap!)
        f'<rect class="blk" x="{scr_x + 52}" y="{scr_y + 86}" width="8" height="11" fill="{ORANGE}"/>'
        # Minimal orange corner tag inside screen bottom-right
        f'<rect x="{scr_x + scr_w - 46}" y="{scr_y + scr_h - 18}" width="36" height="10" fill="{PAPER}" stroke="{GREY_LIGHT}" stroke-width="1"/>'
        f'<rect x="{scr_x + scr_w - 42}" y="{scr_y + scr_h - 15}" width="18" height="4" fill="{ORANGE}"/>'
        f'<rect x="{scr_x + scr_w - 20}" y="{scr_y + scr_h - 15}" width="6" height="4" fill="{BLACK}"/>'
        # Sleek laptop base / lower deck
        f'<rect x="{base_x + 6}" y="{base_y + 6}" width="{base_w}" height="{base_h}" fill="{BLACK}"/>'
        f'<rect x="{base_x}" y="{base_y}" width="{base_w}" height="{base_h}" fill="{WHITE}" stroke="{BLACK}" stroke-width="4"/>'
        # Subtle grey lower shading band on laptop chassis
        f'<rect x="{base_x + 4}" y="{base_y + 10}" width="{base_w - 8}" height="6" fill="{PAPER}"/>'
        # Top-edge thumb notch cutout
        f'<rect x="{base_x + base_w // 2 - 26}" y="{base_y + 2}" width="52" height="6" fill="{GREY_LIGHT}"/>'
        f'<line x1="{base_x + base_w // 2 - 26}" y1="{base_y + 8}" x2="{base_x + base_w // 2 + 26}" y2="{base_y + 8}" stroke="{BLACK}" stroke-width="2"/>'
        # Crisp orange power LED pixel on right side of front edge
        f'<rect x="{base_x + base_w - 22}" y="{base_y + 8}" width="8" height="4" fill="{ORANGE}"/>'
        # Stepped bottom feet corners for clean pixel silhouette
        f'<rect x="{base_x + 12}" y="{base_y + base_h}" width="24" height="4" fill="{BLACK}"/>'
        f'<rect x="{base_x + base_w - 36}" y="{base_y + base_h}" width="24" height="4" fill="{BLACK}"/>'
    )


hero_body = (
    # Hard pixel drop shadow (solid white outer pad ensures shadow shows in GitHub Dark Mode)
    f'<rect x="12" y="12" width="980" height="278" fill="{BLACK}"/>'
    f'<rect x="6" y="6" width="980" height="278" fill="{WHITE}" stroke="{BLACK}" stroke-width="4"/>'
    f'<rect x="8" y="8" width="976" height="274" fill="url(#pxgrid)"/>'
    # Top minimal title bar
    f'<rect x="8" y="8" width="976" height="32" fill="{PAPER}"/>'
    f'<line x1="6" y1="40" x2="986" y2="40" stroke="{BLACK}" stroke-width="3"/>'
    f'<rect x="22" y="18" width="12" height="12" fill="{ORANGE}"/>'
    f'<rect x="42" y="18" width="12" height="12" fill="{BLACK}"/>'
    f'<rect x="62" y="18" width="12" height="12" fill="{GREY_LIGHT}"/>'
    f'<text x="966" y="29" font-family="{MONO}" font-size="13" fill="{GREY}" text-anchor="end">PROFILE.EXE</text>'
    # Left pixel wordmark (identical scale, color & orange shadow on both lines)
    + pixel_text("S.MAHIMAA", 48, 76, px=7, color=BLACK, gap=1, shadow=ORANGE, shadow_offset=(3, 3))
    + pixel_text("PRIYADHARSHINI", 48, 143, px=7, color=BLACK, gap=1, shadow=ORANGE, shadow_offset=(3, 3))
    # Crisp orange pixel rule + short minimal tagline
    + f'<rect x="48" y="214" width="56" height="6" fill="{ORANGE}"/>'
    + f'<rect x="112" y="214" width="12" height="6" fill="{BLACK}"/>'
    + f'<rect x="132" y="214" width="6" height="6" fill="{GREY_LIGHT}"/>'
    + f'<text x="48" y="250" font-family="{MONO}" font-size="17" fill="{GREY_DARK}">projects &amp; skills</text>'
    # Subtle pixel divider between text and laptop
    + f'<line x1="656" y1="60" x2="656" y2="264" stroke="{GREY_LIGHT}" stroke-width="2" stroke-dasharray="6 6"/>'
    # Sleek pixel laptop illustration
    + build_laptop(686, 76)
    # Minimal floating accent squares
    + f'<rect class="dot" x="682" y="88" width="8" height="8" fill="{ORANGE}"/>'
    + f'<rect x="946" y="96" width="8" height="8" fill="{BLACK}"/>'
    + f'<rect x="954" y="114" width="6" height="6" fill="{GREY_LIGHT}"/>'
)

hero_css = (
    ".blk{animation:blink 1.1s step-end infinite}"
    "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
    ".dot{animation:pop 2.4s step-end infinite}"
    "@keyframes pop{0%,49%{transform:translateY(0)}50%,100%{transform:translateY(-6px)}}"
)
svg("hero", 1000, 300, "S.Mahimaa Priyadharshini — Projects and Skills", hero_body, hero_css)


# ---------------------------------------------------------------------------
# SECTION HEADERS (solid white background so they stay crisp in GitHub Dark Mode!)
# ---------------------------------------------------------------------------
def make_section_header(filename, label, sublabel=""):
    pw = pixel_text_width(label, px=4, gap=1)
    bar_x = 46 + pw + 20
    sub = (
        f'<text x="984" y="37" font-family="{MONO}" font-size="13" fill="{GREY}" text-anchor="end">{esc(sublabel)}</text>'
        if sublabel
        else ""
    )
    line_end = 984 - (len(sublabel) * 9 + 16 if sublabel else 0)
    body = (
        f'<rect x="14" y="18" width="18" height="18" fill="{ORANGE}"/>'
        f'<rect x="18" y="22" width="10" height="10" fill="{BLACK}"/>'
        + pixel_text(label, 46, 13, px=4, color=BLACK, gap=1)
        + f'<line x1="{bar_x}" y1="27" x2="{line_end}" y2="27" stroke="{BLACK}" stroke-width="2" stroke-dasharray="8 6"/>'
        + sub
    )
    svg(filename, 1000, 54, label, body, bg=WHITE)


make_section_header("sec_projects", "PROJECTS", "click card for code")
make_section_header("sec_skills", "SKILLS", "languages · stack · tools")

# ---------------------------------------------------------------------------
# FEATURED PROJECT CARDS (4 strongest projects in a focused 2x2 grid)
# ---------------------------------------------------------------------------
featured_cards = [
    ("repomind", "RepoMind", "0.729", "Recall@8 (0.589 BM25 -> hybrid)", "Code Q&A that cites lines or refuses", "Python · FastAPI · Qdrant", "RepoMind"),
    ("haleeco", "HaLeeCo", "50+", "automated tests", "Coding problems become SM-2 flashcards", "React · TypeScript · Express", "Super-HaLeeCo"),
    ("parse", "Parse Bench", "65", "automated tests", "C-like compiler down to x86-64", "C99 · x86-64 · 0 external libs", "Parse_Bench"),
    ("llm", "GPT from scratch", "2.04", "val loss with RoPE, from 2.84", "A transformer built layer by layer", "Python · PyTorch", "Llm_M"),
]

# Remaining 4 projects listed cleanly as scannable one-line links (no paper/research mention)
other_projects = [
    ("Apple Picker", "ur_gz_apple_gripper", "UR5e arm with a five-finger hand", "19/20 simulated picks", "ROS 2 · Gazebo · Python"),
    ("CARESync", "caresync", "urgency-based hospital sync (team)", "31.6% fewer messages", "Python · FastAPI · SDN"),
    ("AI Scent Advisor", "AI-fragrance-advisor", "fragrance advice, Tamil + Hindi input", "9-node LangGraph", "Django REST · MongoDB · Sarvam AI"),
    ("Saree Chatbot", "saree-chatbot", "plain-language saree search", "13k+ records", "n8n · Gemini API · JavaScript"),
]

CW, CH = 500, 228
for i, (n, name, metric, lab, desc, stack, _repo) in enumerate(featured_cards):
    is_orange = i in (0, 3)
    accent = ORANGE if is_orange else BLACK
    idx = f"{i+1:02d}"
    card_body = (
        # Crisp hard pixel drop shadow inside white backing so it pops on dark & light mode
        f'<rect x="9" y="9" width="{CW-15}" height="{CH-15}" fill="{BLACK}"/>'
        f'<rect x="4" y="4" width="{CW-15}" height="{CH-15}" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>'
        f'<rect x="5.5" y="5.5" width="{CW-18}" height="{CH-18}" fill="url(#pxgrid)"/>'
        # Classic pixel titlebar
        f'<rect x="5.5" y="5.5" width="{CW-18}" height="36" fill="{PAPER}"/>'
        f'<line x1="4" y1="41.5" x2="{CW-11}" y2="41.5" stroke="{BLACK}" stroke-width="2.5"/>'
        f'<rect x="18" y="17" width="12" height="12" fill="{accent}"/>'
        f'<text x="40" y="29" font-family="{MONO}" font-size="18" font-weight="700" fill="{BLACK}">{esc(name)}</text>'
        f'<text x="{CW-24}" y="28" font-family="{MONO}" font-size="14" font-weight="700" fill="{GREY}" text-anchor="end">{idx} -&gt;</text>'
        # Crisp bitmap pixel-font BIG metric
        + pixel_text(metric, 24, 65, px=6, color=accent, gap=1)
        + f'<text x="24" y="131" font-family="{MONO}" font-size="14.5" fill="{GREY}">{esc(lab)}</text>'
        # Hairline pixel rule
        + f'<line x1="24" y1="149" x2="{CW-30}" y2="149" stroke="{GREY_LIGHT}" stroke-width="2" stroke-dasharray="4 4"/>'
        # Description & stack
        + f'<text x="24" y="175" font-family="{MONO}" font-size="16" fill="{BLACK}">{esc(desc)}</text>'
        + f'<text x="24" y="202" font-family="{MONO}" font-size="13.5" font-weight="700" fill="{ORANGE if not is_orange else GREY_DARK}">{esc(stack)}</text>'
    )
    svg(
        n,
        CW,
        CH,
        f"{name}: {desc}. {metric} {lab}. Stack: {stack}.",
        card_body,
        bg=WHITE,
    )

# Clean up SVGs for projects moved to one-line links + obsolete files
for old_svg in ("apple", "care", "scent", "saree", "about"):
    path = os.path.join("assets", f"{old_svg}.svg")
    if os.path.exists(path):
        os.remove(path)

# ---------------------------------------------------------------------------
# SKILLS PANEL (pure light pixelated chips, solid white background)
# ---------------------------------------------------------------------------
skill_groups = [
    ("LANGUAGES", ["Java", "Python", "C", "C++", "JavaScript", "TypeScript", "SQL", "HTML", "CSS"]),
    ("FRAMEWORKS", ["React", "Node.js", "Express", "FastAPI", "Django REST", "PyTorch", "LangGraph"]),
    ("DATABASES", ["PostgreSQL", "SQLite", "MongoDB", "Qdrant"]),
    ("TOOLS", ["Git", "GitHub", "Docker", "ROS 2", "Gazebo", "n8n", "Figma", "REST APIs"]),
]

SW, SH = 1000, 298
sbody = (
    f'<rect x="9" y="9" width="{SW-15}" height="{SH-15}" fill="{BLACK}"/>'
    f'<rect x="4" y="4" width="{SW-15}" height="{SH-15}" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>'
    f'<rect x="5.5" y="5.5" width="{SW-18}" height="{SH-18}" fill="url(#pxgrid)"/>'
    f'<rect x="5.5" y="5.5" width="{SW-18}" height="34" fill="{PAPER}"/>'
    f'<line x1="4" y1="39.5" x2="{SW-11}" y2="39.5" stroke="{BLACK}" stroke-width="2.5"/>'
    f'<rect x="20" y="16" width="12" height="12" fill="{ORANGE}"/>'
    f'<text x="42" y="28" font-family="{MONO}" font-size="14" font-weight="700" fill="{BLACK}">STACK.CFG</text>'
    f'<text x="{SW-26}" y="27" font-family="{MONO}" font-size="12" fill="{GREY}" text-anchor="end">4 groups</text>'
)

row_y = 64
for gi, (cat, items) in enumerate(skill_groups):
    cat_dot = ORANGE if gi % 2 == 0 else BLACK
    sbody += (
        f'<rect x="26" y="{row_y + 10}" width="8" height="8" fill="{cat_dot}"/>'
        f'<text x="44" y="{row_y + 20}" font-family="{MONO}" font-size="13.5" font-weight="700" fill="{BLACK}">{cat}</text>'
    )
    cx = 168
    for si, item in enumerate(items):
        cw = max(52, round(len(item) * 9.2 + 24))
        fill = WHITE if (gi + si) % 2 == 0 else PAPER
        tx_x = cx + (cw // 2)
        sbody += (
            f'<rect x="{cx + 3}" y="{row_y + 3}" width="{cw}" height="30" fill="{GREY_LIGHT}"/>'
            f'<rect x="{cx}" y="{row_y}" width="{cw}" height="30" fill="{fill}" stroke="{BLACK}" stroke-width="2"/>'
            f'<text x="{tx_x}" y="{row_y + 20}" font-family="{MONO}" font-size="13.5" font-weight="600" fill="{BLACK}" text-anchor="middle">{esc(item)}</text>'
        )
        cx += cw + 12
    if gi < len(skill_groups) - 1:
        sbody += f'<line x1="26" y1="{row_y + 44}" x2="{SW - 32}" y2="{row_y + 44}" stroke="{GRID}" stroke-width="2"/>'
    row_y += 58

skills_title = "Skills: " + "; ".join(f"{c}: {', '.join(xs)}" for c, xs in skill_groups)
svg("skills", SW, SH, skills_title, sbody, bg=WHITE)

# ---------------------------------------------------------------------------
# COMPILE.EXE BANNER (window header matching project cards, solid white bg)
# ---------------------------------------------------------------------------
CW_B, CH_B = 1000, 92
compile_body = (
    f'<rect x="9" y="9" width="{CW_B-15}" height="{CH_B-15}" fill="{BLACK}"/>'
    f'<rect x="4" y="4" width="{CW_B-15}" height="{CH_B-15}" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>'
    f'<rect x="5.5" y="5.5" width="{CW_B-18}" height="{CH_B-18}" fill="url(#pxgrid)"/>'
    f'<rect x="5.5" y="5.5" width="{CW_B-18}" height="34" fill="{PAPER}"/>'
    f'<line x1="4" y1="39.5" x2="{CW_B-11}" y2="39.5" stroke="{BLACK}" stroke-width="2.5"/>'
    f'<rect x="20" y="16" width="12" height="12" fill="{ORANGE}"/>'
    f'<text x="42" y="28" font-family="{MONO}" font-size="14" font-weight="700" fill="{BLACK}">COMPILE.EXE</text>'
    f'<text x="{CW_B-26}" y="27" font-family="{MONO}" font-size="12" fill="{GREY}" text-anchor="end">Parse_Bench · C99 -&gt; x86-64</text>'
    f'<text x="24" y="65" font-family="{MONO}" font-size="14.5" fill="{BLACK}">'
    f'<tspan fill="{ORANGE}" font-weight="700">$ </tspan>parsebench hire_mahimaa.c</text>'
    f'<text x="{CW_B-26}" y="65" font-family="{MONO}" font-size="12.5" fill="{GREY}" text-anchor="end">open each stage below</text>'
)
svg("compile", CW_B, CH_B, "COMPILE.EXE — Parse Bench compiling hire_mahimaa.c", compile_body, bg=WHITE)

# ---------------------------------------------------------------------------
# INLINE PIXEL SMILEY (strictly black, white, orange — funny winking grin)
# ---------------------------------------------------------------------------
SMILEY_SPRITE = [
    "....#######....",
    "..##OOOOOOO##..",
    ".#OOWOOOOOOOO#.",
    ".#OWOOOOOOOOO#.",
    "#OOOOOOOOOOOOO#",
    "#OOO##OOOOOOOO#",
    "#OOO##OO####OO#",
    "#OOOOOOOOOOOOO#",
    "#OO#OOOOOOO#OO#",
    "#OOO#WWWWW#OOO#",
    "#OOOO#####OOOO#",
    ".#OOOOOOOOOOO#.",
    ".#OOOOOOOOOOO#.",
    "..##OOOOOOO##..",
    "....#######....",
]
assert all(len(r) == 15 for r in SMILEY_SPRITE), "SMILEY_SPRITE rows must be 15 chars"
smiley_body = pixel_sprite(SMILEY_SPRITE, 1, 1, 2, {"#": BLACK, "O": ORANGE, "W": WHITE})
svg("smiley", 32, 32, "Winking orange pixel smiley", smiley_body, bg=None)

# ---------------------------------------------------------------------------
# PIXEL FOOTER DIVIDER (white background for dark-mode compatibility)
# ---------------------------------------------------------------------------
div_body = (
    f'<rect x="12" y="11" width="448" height="2" fill="{GREY_LIGHT}"/>'
    f'<rect x="468" y="8" width="8" height="8" fill="{BLACK}"/>'
    f'<rect x="484" y="6" width="12" height="12" fill="{ORANGE}"/>'
    f'<rect x="504" y="8" width="8" height="8" fill="{BLACK}"/>'
    f'<rect x="520" y="11" width="468" height="2" fill="{GREY_LIGHT}"/>'
)
svg("divider", 1000, 24, "Pixel divider", div_body, bg=WHITE)

# ---------------------------------------------------------------------------
# README.md — focused 4 cards + 4 one-line links + skills
# ---------------------------------------------------------------------------
R = f"https://github.com/{U}"

img = lambda n, a, w="100%": f'<img src="assets/{n}.svg" width="{w}" alt="{html.escape(a, quote=True)}">'
badge = (
    lambda label, bg, url, alt=None: (
        f'<a href="{url}">'
        f'<img src="https://img.shields.io/badge/{label}-{bg}?style=flat-square&logoColor=white" '
        f'alt="{html.escape(alt or label, quote=True)}"></a>'
    )
)

rows = []
for i in range(0, len(featured_cards), 2):
    row_html = []
    for c in featured_cards[i : i + 2]:
        alt = f"{c[1]}: {c[4]}. {c[2]} {c[3]}"
        row_html.append(f'<a href="{R}/{c[6]}">{img(c[0], alt, "49%")}</a>')
    rows.append(" ".join(row_html))
grid = "\n".join(rows)

more_lines = "\n".join(
    f"- [**{name}**]({R}/{repo}) — {desc} · **{stat}** · `{stack}`"
    for name, repo, desc, stat, stack in other_projects
)

md = f'''<div align="center">

{img("hero", "S.Mahimaa Priyadharshini — projects and skills")}

<br>

{badge("LinkedIn", "111111", "https://linkedin.com/in/mahimaa-priyadharshini-b58b15363")}
{badge("Email", "ff5c00", "mailto:mahimaapriyadharshinis@gmail.com")}
{badge("HaLeeCo_Live", "111111", "https://haleeco.onrender.com", "HaLeeCo live")}

<br><br>

{img("sec_projects", "Projects")}

{grid}

</div>

**More projects**

{more_lines}

<br>

<div align="center">

{img("sec_skills", "Skills")}

{img("skills", skills_title)}

</div>

<br>

## Compile me

<div align="center">

{img("compile", "COMPILE.EXE — Parse Bench compiling hire_mahimaa.c")}

</div>

A tiny 4-line program compiled through [Parse Bench]({R}/Parse_Bench) — open any stage to see its real output:

```c
int hire(int mahimaa) {{
    return mahimaa;
}}
print(hire(1));
```

<details>
<summary><strong>1. Lex</strong> — the tokens</summary>

Output of `parsebench.exe --lex hire_mahimaa.c` on the 4-line `hire_mahimaa.c` program (`int hire(int mahimaa) {{ return mahimaa; }} print(hire(1));`):

```text
INT ID(hire) LPAREN INT ID(mahimaa) RPAREN LBRACE
RETURN ID(mahimaa) SEMI
RBRACE
PRINT LPAREN ID(hire) LPAREN NUM(1) RPAREN RPAREN SEMI
```

</details>

<details>
<summary><strong>2. Parse</strong> — the parse result</summary>

Output of `parsebench.exe --lex hire_mahimaa.c | parsebench.exe --cli --stdin` (LL(1) recursive-descent parse tree for `hire_mahimaa.c`):

```text
=== stdin ===
-- Parse tree --
program
  declOrFuncStmt
    type
      int
    hire
    declOrFuncTail
      (
      paramList
        type
          int
        mahimaa
      )
      block
        {{
        returnStmt
          return
          factor
            mahimaa
          ;
        }}
  printStmt
    print
    (
    factor
      idFactor
        hire
        idFactorTail
          (
          argList
            factor
              1
          )
    )
    ;

-- No syntax errors --
```

</details>

<details>
<summary><strong>3. IR</strong> — the three-address code</summary>

Output of `parsebench.exe --ir hire_mahimaa.c` (intermediate three-address code for `hire_mahimaa.c`):

```text
func hire:
hire#mahimaa = param[0]
return hire#mahimaa
endfunc hire
param 1
__ir_t0  = call hire, 1
print __ir_t0
```

</details>

<details>
<summary><strong>4. x86-64</strong> — the generated code</summary>

Output of `parsebench.exe --asm hire_mahimaa.c` (AT&T syntax x86-64 assembly, Windows calling convention, for `hire_mahimaa.c`; linking with `--compile hire_mahimaa.c -o hire_mahimaa.obj --link` produces an executable that prints `1`):

```asm
# Generated by Parse Bench's code generator (src/codegen.c).
# GNU assembler, AT&T syntax, x86-64, Windows calling convention.

.section .rodata
fmt_int:
    .string "%d\\n"
fmt_char:
    .string "%c\\n"

.text
.globl main
main:
    push %rbp
    movq %rsp, %rbp
    subq $32, %rsp

    movl $1, %ecx
    call func_hire
    movl %eax, __ir_t0(%rip)
    leaq fmt_int(%rip), %rcx
    movl __ir_t0(%rip), %edx
    call printf

    movl $0, %eax
    leave
    ret

func_hire:
    push %rbp
    movq %rsp, %rbp
    subq $48, %rsp

    movl %ecx, -8(%rbp)
    movl -8(%rbp), %eax
    leave
    ret
    movl $0, %eax
    leave
    ret

# Storage for every global variable and top-level compiler
# temporary -- see codegen.h for why each gets its own slot.
# (A user-defined function's own locals live on its stack
# frame instead -- see funcinfo.h.)
.lcomm __ir_t0, 4
```

</details>

<br>

**0 errors. 1 intern recommended.** — [mahimaapriyadharshinis@gmail.com](mailto:mahimaapriyadharshinis@gmail.com) <img src="assets/smiley.svg" width="22" height="22" align="absmiddle" alt="Winking pixel smiley">

<br>

<div align="center">

{img("divider", "Divider")}

</div>
'''

with open("README.md", "w", encoding="utf-8") as f:
    f.write(md)

print("Generated dark-mode-safe light pixelated SVGs and focused README.md successfully.")
