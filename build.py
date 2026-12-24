import html
import math
import os

U = "mahimaapriyadharshinis"
BG, P, B, W = "#000000", "#ff4fa3", "#2e9bff", "#ffffff"
SANS = "'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

os.makedirs("assets", exist_ok=True)


def esc(s):
    return html.escape(s, quote=False)


def svg(n, w, h, title, body, css="", extra_defs=""):
    content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(title, quote=True)}">'
        f"<title>{esc(title)}</title>"
        f"<style>{css}@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important}}}}</style>"
        "<defs>"
        f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{P}"/><stop offset="1" stop-color="{B}"/></linearGradient>'
        f'<linearGradient id="gv" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{P}"/><stop offset="1" stop-color="{B}"/></linearGradient>'
        '<pattern id="d" width="18" height="18" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1.05" fill="{B}" fill-opacity="0.16"/></pattern>'
        '<filter id="glow" x="-25%" y="-25%" width="150%" height="150%">'
        '<feGaussianBlur stdDeviation="2.5" result="blur"/>'
        '<feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        '<filter id="glow-lg" x="-40%" y="-40%" width="180%" height="180%">'
        '<feGaussianBlur stdDeviation="5" result="blur"/>'
        '<feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        f"{extra_defs}"
        "</defs>"
        f'<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>{body}</svg>'
    )
    with open(f"assets/{n}.svg", "w", encoding="utf-8") as f:
        f.write(content)


def txt(x, y, s, size, fill=W, font=SANS, extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
        f'fill="{fill}"{(" " + extra) if extra else ""}>{s}</text>'
    )


def hud_corners(w, h, pad=12, seg=14, c1=P, c2=B):
    return (
        f'<path d="M{pad} {pad+seg}V{pad}H{pad+seg}" fill="none" stroke="{c1}" stroke-width="2" stroke-opacity="0.75"/>'
        f'<path d="M{w-pad-seg} {pad}H{w-pad}V{pad+seg}" fill="none" stroke="{c2}" stroke-width="2" stroke-opacity="0.75"/>'
        f'<path d="M{pad} {h-pad-seg}V{h-pad}H{pad+seg}" fill="none" stroke="{c2}" stroke-width="2" stroke-opacity="0.75"/>'
        f'<path d="M{w-pad-seg} {h-pad}H{w-pad}V{h-pad-seg}" fill="none" stroke="{c1}" stroke-width="2" stroke-opacity="0.75"/>'
    )


# ---------------------------------------------------------------------------
# HERO: animated UR5e-inspired robot arm picking a pink apple (7s loop)
# ---------------------------------------------------------------------------
SX, SY = 640, 322          # shoulder joint center
L1, L2 = 162, 148          # upper arm & forearm lengths
FLOOR_Y = 368
STAND_TOP = 320
APPLE_CX, APPLE_CY = 868, 299
GRIP_POS = (APPLE_CX, 250)  # wrist center when gripping apple
HOVER_POS = (APPLE_CX, 174)
LIFT_POS = (788, 152)
APPLE_DY = APPLE_CY - GRIP_POS[1]  # +49px in wrist local space


def ik(tx, ty):
    dx, dy = tx - SX, ty - SY
    d = math.hypot(dx, dy)
    if d >= L1 + L2 - 1e-6:
        raise ValueError(f"Target {(tx, ty)} out of reach (d={d:.2f})")
    a = math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))
    s = math.atan2(dy, dx) - a  # elbow-up branch
    ex, ey = SX + L1 * math.cos(s), SY + L1 * math.sin(s)
    e = math.atan2(ty - ey, tx - ex)
    sd, ed = math.degrees(s), math.degrees(e - s)
    return sd, ed, -(sd + ed), (ex, ey)


def smoothstep(u):
    return u * u * (3 - 2 * u)


def add_segment(kf_list, t0, t1, p0, p1, jaw, steps=6):
    for i in range(steps + 1):
        u = i / steps
        su = smoothstep(u)
        t = t0 + (t1 - t0) * u
        x = p0[0] + (p1[0] - p0[0]) * su
        y = p0[1] + (p1[1] - p0[1]) * su
        s, e, w, elbow = ik(x, y)
        if kf_list and abs(kf_list[-1][0] - t) < 1e-4:
            continue
        kf_list.append((t, s, e, w, jaw, elbow, (x, y)))


def add_jaw_move(kf_list, t0, t1, pos, j0, j1, steps=4):
    s, e, w, elbow = ik(pos[0], pos[1])
    for i in range(steps + 1):
        u = i / steps
        su = smoothstep(u)
        t = t0 + (t1 - t0) * u
        j = j0 + (j1 - j0) * su
        if kf_list and abs(kf_list[-1][0] - t) < 1e-4:
            continue
        kf_list.append((t, s, e, w, j, elbow, pos))


OPEN_JAW = 24.0
CLOSED_JAW = 0.0

kfs = []
add_segment(kfs, 0.0, 8.0, HOVER_POS, HOVER_POS, OPEN_JAW, steps=1)
add_segment(kfs, 8.0, 26.0, HOVER_POS, GRIP_POS, OPEN_JAW, steps=6)
add_jaw_move(kfs, 26.0, 36.0, GRIP_POS, OPEN_JAW, CLOSED_JAW, steps=4)
add_segment(kfs, 36.0, 56.0, GRIP_POS, LIFT_POS, CLOSED_JAW, steps=7)
add_segment(kfs, 56.0, 66.0, LIFT_POS, LIFT_POS, CLOSED_JAW, steps=1)
add_segment(kfs, 66.0, 82.0, LIFT_POS, GRIP_POS, CLOSED_JAW, steps=7)
add_jaw_move(kfs, 82.0, 90.0, GRIP_POS, CLOSED_JAW, OPEN_JAW, steps=4)
add_segment(kfs, 90.0, 100.0, GRIP_POS, HOVER_POS, OPEN_JAW, steps=5)

# Safety check: elbow & wrist stay cleanly inside right column and canvas bounds
for t, s, e, w, j, (ex, ey), (wx, wy) in kfs:
    assert 550 <= ex <= 960 and 35 <= ey <= 360, f"Elbow out of bounds at t={t}: {(ex, ey)}"
    assert 550 <= wx <= 960 and 60 <= wy <= 340, f"Wrist out of bounds at t={t}: {(wx, wy)}"

# Static fallback pose (used under prefers-reduced-motion): arm gripping apple on stand
rs, re, rw, _ = ik(*GRIP_POS)


def fmt_kf(name, idx):
    stops = []
    for kf in kfs:
        t = kf[0]
        val = kf[idx]
        if name == "jr":
            val = -val
        stops.append(f"{t:.2f}%{{transform:rotate({val:.2f}deg)}}")
    return f"@keyframes {name}{{{''.join(stops)}}}"


def apple_shape(cls=""):
    # Centered at (0, 0): belly spans x in [-20, 20], y in [-17, 20]; stem ends at y = -25
    g_attr = f' class="{cls}"' if cls else ""
    return (
        f"<g{g_attr}>"
        f'<path d="M0 -13C-7 -21 -21 -15 -20 1C-19 15 -9 22 -3 19C-1 18 1 18 3 19C9 22 19 15 20 1C21 -15 7 -21 0 -13Z" fill="{P}"/>'
        f'<path d="M-12 -5C-14 1 -12 7 -8 10" fill="none" stroke="{W}" stroke-opacity="0.48" stroke-width="2.4" stroke-linecap="round"/>'
        f'<path d="M0 -13Q1 -22 6 -25" fill="none" stroke="{W}" stroke-width="2.6" stroke-linecap="round"/>'
        f'<path d="M2 -20Q10 -26 14 -19Q7 -15 2 -20Z" fill="{B}"/>'
        "</g>"
    )


def arm_link(length):
    return (
        f'<path d="M0 0H{length}" stroke="{W}" stroke-width="22" stroke-linecap="round"/>'
        f'<path d="M12 0H{length-12}" stroke="{BG}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M16 0H{length-16}" stroke="{B}" stroke-width="3.5" stroke-linecap="round"/>'
        f'<circle cx="{length*0.33:.0f}" cy="0" r="1.6" fill="{W}" fill-opacity="0.8"/>'
        f'<circle cx="{length*0.67:.0f}" cy="0" r="1.6" fill="{W}" fill-opacity="0.8"/>'
    )


def joint(r=16, hub=5, hub_color=B):
    return (
        f'<circle r="{r}" fill="{BG}" stroke="{P}" stroke-width="5"/>'
        f'<circle r="{hub}" fill="{hub_color}"/>'
    )


# Left & right articulated fingers drawn in CLOSED (0deg) pose around the apple equator.
# Mounted at (±15.5, 18); apple belly at local y=31 (wrist y=49) sits at x=±20.
# Inner white pad centerline sits at ±20.5 (wrist space), cleanly hugging the apple contour.
finger_left = (
    f'<path d="M0 0L-9.5 15L-8.5 31L-3.5 41" fill="none" stroke="{P}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
    f'<path d="M-5.0 25V34" fill="none" stroke="{W}" stroke-width="2.6" stroke-linecap="round"/>'
)
finger_right = (
    f'<path d="M0 0L9.5 15L8.5 31L3.5 41" fill="none" stroke="{P}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
    f'<path d="M5.0 25V34" fill="none" stroke="{W}" stroke-width="2.6" stroke-linecap="round"/>'
)

hero_body = (
    f'<rect width="1000" height="420" rx="14" fill="url(#d)"/>'
    f'<rect x="1.25" y="1.25" width="997.5" height="417.5" rx="13" fill="none" stroke="url(#g)" stroke-width="2.5" stroke-opacity="0.88"/>'
    + hud_corners(1000, 420, pad=14, seg=16)
    # Left subtle vertical divider guide separating bio and robotics stage
    + f'<line x1="528" y1="44" x2="528" y2="376" stroke="{B}" stroke-opacity="0.2" stroke-width="1" stroke-dasharray="4 6"/>'
    # Left column typography (natural spacing — no textLength stretching)
    + txt(48, 90, f'<tspan fill="{B}">&gt; </tspan>hi, I’m', 24, B, MONO, 'font-weight="600"')
    + txt(46, 170, "Mahimaa", 78, W, SANS, 'font-weight="800" letter-spacing="-1.5"')
    + txt(46, 232, "Priyadharshini", 54, "url(#g)", SANS, 'font-weight="800" letter-spacing="-0.8"')
    + f'<rect x="48" y="250" width="92" height="3" rx="1.5" fill="url(#g)" filter="url(#glow)"/>'
    + txt(48, 289, "I build LLM apps, compilers,", 21, W)
    + txt(48, 318, "full-stack products and robot grips.", 21, W)
    + txt(
        48,
        366,
        f'B.Tech CSE <tspan fill="{B}">·</tspan> VIT Vellore <tspan fill="{P}">·</tspan> ex-intern @ Titan',
        15,
        W,
        MONO,
        'fill-opacity="0.82"',
    )
    # Right column: subtle target crosshair behind apple stand
    + f'<g opacity="0.22">'
    + f'<circle cx="{APPLE_CX}" cy="{APPLE_CY}" r="36" fill="none" stroke="{P}" stroke-width="1" stroke-dasharray="3 4"/>'
    + f'<line x1="{APPLE_CX-48}" y1="{APPLE_CY}" x2="{APPLE_CX-39}" y2="{APPLE_CY}" stroke="{P}" stroke-width="1"/>'
    + f'<line x1="{APPLE_CX+39}" y1="{APPLE_CY}" x2="{APPLE_CX+48}" y2="{APPLE_CY}" stroke="{P}" stroke-width="1"/>'
    + "</g>"
    # Workbench floor & ruler ticks
    + f'<path d="M552 {FLOOR_Y}H952" stroke="{B}" stroke-width="2.5" filter="url(#glow)"/>'
    + "".join(
        f'<line x1="{x}" y1="{FLOOR_Y+2}" x2="{x}" y2="{FLOOR_Y+(9 if (x-552)%80==0 else 5)}" '
        f'stroke="{B}" stroke-opacity="0.4" stroke-width="1.2"/>'
        for x in range(552, 953, 20)
    )
    + txt(
        554,
        396,
        f'UR5e <tspan fill="{B}">·</tspan> 19/20 simulated picks <tspan fill="{P}">·</tspan> contact grip',
        12,
        W,
        MONO,
        'fill-opacity="0.62"',
    )
    # Apple pedestal stand
    + f'<path d="M{APPLE_CX-28} {FLOOR_Y}L{APPLE_CX-18} {STAND_TOP}H{APPLE_CX+18}L{APPLE_CX+28} {FLOOR_Y}" fill="none" stroke="{B}" stroke-width="2"/>'
    + f'<rect x="{APPLE_CX-34}" y="{STAND_TOP}" width="68" height="7" rx="3" fill="{W}"/>'
    + f'<rect x="{APPLE_CX-18}" y="{STAND_TOP+2}" width="36" height="3" rx="1.5" fill="{P}"/>'
    # Pedestal apple (visible before grip at 36% and after release at 82%)
    + f'<g transform="translate({APPLE_CX} {APPLE_CY})" class="apple-rest">'
    + f'<circle r="28" fill="url(#aglow)"/>'
    + apple_shape()
    + "</g>"
    # Robot base pedestal (anchored cleanly to FLOOR_Y)
    + f'<rect x="{SX-44}" y="{FLOOR_Y-20}" width="88" height="20" rx="5" fill="{W}"/>'
    + f'<rect x="{SX-30}" y="{FLOOR_Y-13}" width="60" height="5" rx="2.5" fill="{BG}"/>'
    + f'<rect x="{SX-22}" y="{SY}" width="44" height="{FLOOR_Y-20-SY}" rx="3" fill="{B}"/>'
    + f'<circle cx="{SX-28}" cy="{FLOOR_Y-10}" r="2.2" fill="{P}"/>'
    + f'<circle cx="{SX+28}" cy="{FLOOR_Y-10}" r="2.2" fill="{P}"/>'
    # Articulated 2-link arm + wrist + held apple + jaws
    + f'<g transform="translate({SX} {SY})">'
    + f'<g class="s">{arm_link(L1)}'
    + f'<g transform="translate({L1} 0)">'
    + f'<g class="e">{arm_link(L2)}'
    + f'<g transform="translate({L2} 0)">'
    + f'<g class="w">'
    # Held apple lives INSIDE wrist <g> so it has mathematically 0.00px drift during lift/lower!
    + f'<g transform="translate(0 {APPLE_DY})" class="apple-held">'
    + f'<circle class="lock-glow" r="34" fill="url(#aglow)"/>'
    + f'<circle class="lock-ring" r="28" fill="none" stroke="{P}" stroke-width="1.5" stroke-dasharray="6 5"/>'
    + apple_shape()
    + "</g>"
    # Wrist neck & gripper crossbar (drawn in front of apple)
    + f'<path d="M0 0V18M-17.5 18H17.5" fill="none" stroke="{W}" stroke-width="6" stroke-linecap="round"/>'
    + f'<g transform="translate(-15.5 18)"><g class="jl">{finger_left}</g></g>'
    + f'<g transform="translate(15.5 18)"><g class="jr">{finger_right}</g></g>'
    + f'<circle cx="-15.5" cy="18" r="3.6" fill="{W}"/>'
    + f'<circle cx="15.5" cy="18" r="3.6" fill="{W}"/>'
    + "</g>"
    + joint(14, 4.5, W)
    + "</g></g>"
    + joint(15, 5, B)
    + "</g></g>"
    + joint(17, 5.5, P)
    + "</g>"
)

hero_css = (
    fmt_kf("s", 1)
    + fmt_kf("e", 2)
    + fmt_kf("w", 3)
    + fmt_kf("jl", 4)
    + fmt_kf("jr", 4)
    + f".s{{transform:rotate({rs:.2f}deg)}}"
    + f".e{{transform:rotate({re:.2f}deg)}}"
    + f".w{{transform:rotate({rw:.2f}deg)}}"
    + ".jl,.jr{transform:rotate(0deg)}"
    + ".apple-rest{opacity:1}.apple-held{opacity:0}"
    + ".s,.e,.w,.jl,.jr{animation:7s linear infinite}"
    + ".s{animation-name:s}.e{animation-name:e}.w{animation-name:w}.jl{animation-name:jl}.jr{animation-name:jr}"
    + ".apple-rest{animation:arest 7s linear infinite}"
    + ".apple-held{animation:aheld 7s linear infinite}"
    + ".lock-ring{animation:lring 7s linear infinite}"
    + "@keyframes arest{0%,35.99%{opacity:1}36%,81.99%{opacity:0}82%,100%{opacity:1}}"
    + "@keyframes aheld{0%,35.99%{opacity:0}36%,81.99%{opacity:1}82%,100%{opacity:0}}"
    + "@keyframes lring{0%,35.99%{opacity:0;transform:scale(0.8)}38%{opacity:0.95;transform:scale(1.12)}50%,78%{opacity:0.45;transform:scale(1.0)}82%,100%{opacity:0;transform:scale(0.8)}}"
)

hero_defs = (
    '<radialGradient id="aglow" cx="50%" cy="50%" r="50%">'
    f'<stop offset="0%" stop-color="{P}" stop-opacity="0.48"/>'
    f'<stop offset="65%" stop-color="{P}" stop-opacity="0.12"/>'
    f'<stop offset="100%" stop-color="{P}" stop-opacity="0"/></radialGradient>'
)

svg(
    "hero",
    1000,
    420,
    "Mahimaa Priyadharshini. LLM apps, compilers, full-stack products and robot grips. Animated robot arm picking a pink apple.",
    hero_body,
    hero_css,
    hero_defs,
)

# ---------------------------------------------------------------------------
# ABOUT: terminal-style "whoami" card
# ---------------------------------------------------------------------------
term_lines = [
    ("$ whoami", B),
    ("third-year B.Tech CSE, VIT Vellore · CGPA 9.22/10 · class of 2028", W),
    ("$ cat now.txt", B),
    ("building RepoMind: code answers with line-level citations", W),
    ("$ cat experience.log", B),
    ("Software Development Intern, Titan · Bengaluru (May–Aug 2026)", W),
    ("$ echo $LOOKING_FOR", B),
    ("software engineering internships — say hi!", P),
]
about_body = (
    f'<rect width="1000" height="352" rx="14" fill="url(#d)"/>'
    f'<rect x="1.25" y="1.25" width="997.5" height="349.5" rx="13" fill="none" stroke="url(#g)" stroke-width="2.5" stroke-opacity="0.88"/>'
    # Title bar
    + f'<path d="M2 44H998" stroke="{B}" stroke-opacity="0.32" stroke-width="1"/>'
    + f'<circle cx="28" cy="23" r="6.5" fill="{P}"/>'
    + f'<circle cx="50" cy="23" r="6.5" fill="{W}"/>'
    + f'<circle cx="72" cy="23" r="6.5" fill="{B}"/>'
    + txt(500, 28, "mahimaa@vit:~  —  whoami", 14, W, MONO, 'text-anchor="middle" fill-opacity="0.7"')
)
for i, (line, color) in enumerate(term_lines):
    y = 84 + i * 33
    delay = round(i * 0.14, 2)
    extra = f'class="l" style="animation-delay:{delay}s"'
    if i == len(term_lines) - 1:
        about_body += txt(
            36,
            y,
            f'{esc(line)}<tspan class="cur" fill="{P}"> &#9612;</tspan>',
            18.5,
            color,
            MONO,
            f'font-weight="600" {extra}',
        )
    else:
        about_body += txt(36, y, esc(line), 18.5, color, MONO, extra)

about_css = (
    ".l{animation:in .3s ease-out both}"
    "@keyframes in{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:translateY(0)}}"
    ".cur{animation:blink 1.1s step-end infinite}"
    "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
)
svg(
    "about",
    1000,
    352,
    "Terminal card: Third-year B.Tech CSE student at VIT Vellore, CGPA 9.22/10, graduating 2028. Software Development Intern at Titan (May–Aug 2026). Looking for software engineering internships.",
    about_body,
    about_css,
)

# ---------------------------------------------------------------------------
# PROJECT CARDS (8 clickable cards in 2 columns, alternating #FF4FA3 / #2E9BFF)
# ---------------------------------------------------------------------------
cards = [
    ("repomind", "RepoMind", "0.729", "Recall@8 with hybrid search", "Code Q&A that cites lines or refuses", "Python · FastAPI · Qdrant"),
    ("haleeco", "HaLeeCo", "50+", "automated tests", "Coding problems become SM-2 flashcards", "React · TypeScript · Express"),
    ("llm", "GPT from scratch", "2.04", "val loss with RoPE, from 2.84", "A transformer built layer by layer", "Python · PyTorch"),
    ("parse", "Parse Bench", "0", "external libraries", "C-like compiler down to x86-64", "C99 · x86-64 · 65 tests"),
    ("apple", "Apple Picker", "19/20", "simulated picks", "UR5e arm with a five-finger hand", "ROS 2 · Gazebo · paper in review"),
    ("care", "CARESync", "31.6%", "fewer messages in simulation", "Urgency-based hospital sync (team)", "Python · FastAPI · SDN"),
    ("scent", "AI Scent Advisor", "9", "node LangGraph pipeline", "Fragrance advice, Tamil and Hindi input", "Django REST · MongoDB · Sarvam AI"),
    ("saree", "Saree Chatbot", "13k+", "records searchable", "Ask for sarees in plain language", "n8n · Gemini API · JavaScript"),
]

CW, CH = 490, 222
for i, (n, name, num, lab, desc, stack) in enumerate(cards):
    c, o = (P, B) if i % 4 in (0, 3) else (B, P)
    idx = f"{i+1:02d}"
    card_body = (
        f'<rect width="{CW}" height="{CH}" rx="14" fill="url(#d)"/>'
        f'<rect x="1.5" y="1.5" width="{CW-3}" height="{CH-3}" rx="13" fill="none" stroke="{c}" stroke-width="2.5"/>'
        f'<rect x="26" y="1.5" width="76" height="4" rx="2" fill="{c}" filter="url(#glow)"/>'
        # Corner ticks in opposite accent color
        f'<path d="M{CW-14} {CH-28}V{CH-14}H{CW-28}" fill="none" stroke="{o}" stroke-width="1.8" stroke-opacity="0.7"/>'
        # Top row: project name + subtle index & external arrow
        + txt(26, 46, esc(name), 27, W, SANS, 'font-weight="700"')
        + txt(CW - 26, 44, f"{idx} ↗", 14, o, MONO, 'text-anchor="end" font-weight="600" fill-opacity="0.9"')
        # Big real metric
        + txt(26, 114, esc(num), 56, c, SANS, 'font-weight="800" filter="url(#glow)"')
        + txt(26, 140, esc(lab), 16, W, SANS, 'fill-opacity="0.74"')
        # Subtle hairline separator
        + f'<line x1="26" y1="154" x2="{CW-26}" y2="154" stroke="{c}" stroke-opacity="0.22" stroke-width="1"/>'
        # Description & stack
        + txt(26, 178, esc(desc), 18, W)
        + txt(26, 204, esc(stack), 14, o, MONO, 'font-weight="600"')
    )
    svg(
        n,
        CW,
        CH,
        f"{name}: {desc}. {num} {lab}. Stack: {stack}.",
        card_body,
    )

# ---------------------------------------------------------------------------
# DIVIDER: subtle animated neon trace
# ---------------------------------------------------------------------------
div_body = (
    f'<path class="f" d="M22 9H978" stroke="url(#g)" stroke-width="2.5" stroke-dasharray="40 14" stroke-linecap="round"/>'
    f'<circle cx="14" cy="9" r="3.5" fill="{P}" filter="url(#glow)"/>'
    f'<circle cx="500" cy="9" r="3" fill="{W}"/>'
    f'<circle cx="986" cy="9" r="3.5" fill="{B}" filter="url(#glow)"/>'
)
svg(
    "divider",
    1000,
    18,
    "",
    div_body,
    ".f{animation:f 2.2s linear infinite}@keyframes f{to{stroke-dashoffset:-54}}",
)

# ---------------------------------------------------------------------------
# README.md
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
    lambda label, color, logo, url, alt=None: (
        f'<a href="{url}">'
        f'<img src="https://img.shields.io/badge/{label}-{color}?style=for-the-badge&logo={logo}&logoColor=white&labelColor=000000" '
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

icons = lambda s: (
    f'<img src="https://skillicons.dev/icons?i={s}&theme=dark&perline=12" '
    f'alt="{s.replace(",", ", ")}">'
)
D = img("divider", "Section divider")

md = f'''<div align="center">

{img("hero", "Mahimaa Priyadharshini. LLM apps, compilers, full-stack products and robot grips. Animated robot arm picks a pink apple.")}

<br>

{badge("LinkedIn", "2e9bff", "linkedin", "https://linkedin.com/in/mahimaa-priyadharshini-b58b15363")}
{badge("Email", "ff4fa3", "gmail", "mailto:mahimaapriyadharshinis@gmail.com")}
{badge("LeetCode", "2e9bff", "leetcode", "https://leetcode.com/u/monamonagasolina")}
{badge("HaLeeCo_live", "ff4fa3", "render", "https://haleeco.onrender.com", "HaLeeCo live")}

<br>

{D}

{img("about", "Third-year B.Tech CSE student at VIT Vellore, CGPA 9.22/10, graduating 2028. Software Development Intern at Titan (May–Aug 2026). Looking for software engineering internships.")}

{D}

## 🚀 Things I’ve built

<sub>Click a card to open the code.</sub>

{grid}

{D}

## 🧰 Toolbox

{icons("java,python,c,cpp,js,ts,html,css,react,nodejs,express,fastapi")}
{icons("django,pytorch,postgres,sqlite,mongodb,docker,ros,git,github,figma")}

**Also:** SQL · LangGraph · Qdrant · Gazebo · n8n · REST APIs

{D}

## 📈 On GitHub

<img src="https://streak-stats.demolab.com?user={U}&background=000000&border=2e9bff&ring=ff4fa3&fire=ff4fa3&currStreakNum=ffffff&sideNums=ffffff&currStreakLabel=ff4fa3&sideLabels=2e9bff&dates=cccccc" width="70%" alt="GitHub contribution streak stats">

<br>

<img src="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username={U}&bg_color=000000&color=ffffff&line=ff4fa3&point=2e9bff&area=true&area_color=2e9bff&hide_border=false&border_color=2e9bff" width="100%" alt="GitHub contribution activity graph">

<img src="https://raw.githubusercontent.com/{U}/{U}/output/snake.svg" width="100%" alt="Animated snake eating my GitHub contribution graph">

{D}

## 🤝 Beyond code

</div>

- 🍎 Submitted a [research paper on robotic apple-picking grip control](https://github.com/{U}/ur_gz_apple_gripper) using contact and vision sensing (19/20 simulated picks, under review).
- 🌸 Contributor at GirlScript Summer of Code (GSSoC) 2026: delivered real-time chat and analytics features using JavaScript.
- 🤖 Senior Core Member of TAMS (AI and ML club), VIT Vellore: supported club events at the graVITas expo and mentored junior students.
'''

with open("README.md", "w", encoding="utf-8") as f:
    f.write(md)

print("Generated SVGs and README.md successfully.")
print(f"Hero IK check: hover={ik(*HOVER_POS)[:3]}, grip={ik(*GRIP_POS)[:3]}, lift={ik(*LIFT_POS)[:3]}")
