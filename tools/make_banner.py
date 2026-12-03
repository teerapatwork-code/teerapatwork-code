"""Generate the pixel-art night-street banner SVG. Usage: python make_banner.py <out.svg>"""
import random
import sys

W, H = 1200, 340
out = []
add = out.append

# --- character sprite (chibi, based on the reference photo) ---
SPRITE = [
    "......KKKKKKKK......",
    "....KKHHHHHHHHKK....",
    "...KHHHhHHHHhHHHK...",
    "..KHHHHHHHHHHHHHHK..",
    ".KHHHHHHHHHHHHHHHHK.",
    ".KHHHHHHHHHHHHHHHHK.",
    ".KHHHSHHHHHSHHHSHHK.",
    ".KHHSSSHSSSSHSSSSHK.",
    ".KHSSSSSSSSSSSSSSHK.",
    ".KHSSSSSSSSSSSSSSHK.",  # eye rows: eyes drawn separately so they can blink
    ".KHSSSSSSSSSSSSSSHK.",
    ".KHSpSSSSSSSSSSpSHK.",
    "..KSSSSSSKKSSSSSSK..",
    "...KsSSSSSSSSSSsK...",
    "....KKKKSSSSKKKK....",
    "...KWWWWKTTKWWWWK...",
    "..KWWWWWKTTKWWWWWK..",
    ".KWWWBWWKTTKWWWWWWK.",
    ".KWWWBWWTRRTWWWWWWK.",
    ".KWWWBWWTRRTWWWwWWK.",
    ".KWWwBWWTRRTWWWwWWK.",
    ".KWWwBWWTTTTWWWwWWK.",
    ".KWWwBWWTTTTWWWwWWK.",
    ".KWWwKWWTTTTWWKwWWK.",
    ".KWWwKKWTTTTWKKwWWK.",
    ".KWWwWWWTTTTWWWwWWK.",
    ".KKKKKKKTTTTKKKKKKK.",
    "......KPPPPPPK......",
    "......KPPKKPPK......",
    "......KPPKKPPK......",
    ".....KOOOK.KOOOK....",
    ".....KKKKK.KKKKK....",
]
COLORS = {
    "K": "#14141c", "H": "#2a2230", "h": "#4a3f57", "S": "#e9c2a0", "s": "#d2a27f",
    "p": "#f2a7a0", "W": "#dcd8cf", "w": "#b3aea4", "T": "#17171f", "R": "#c8323a",
    "B": "#4a3b2a", "P": "#2c2c3a", "O": "#0f0f14",
}
assert all(len(r) == 20 for r in SPRITE), "sprite rows must be 20 wide"
assert set("".join(SPRITE)) <= set(COLORS) | {"."}

# --- 5x7 pixel font, only the letters the title needs ---
FONT = {
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
}


def rect(x, y, w, h, fill, extra=""):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{extra}/>')


rng = random.Random(42)
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    'shape-rendering="crispEdges" role="img" aria-label="Pixel-art night street: a character in a grey jacket '
    'stands beside a lit sign reading TEERAPAT, built alongside AI.">')
add("""<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b1f"/><stop offset="1" stop-color="#1c1a3a"/></linearGradient>
<radialGradient id="lampGlow"><stop offset="0" stop-color="#ffd98a" stop-opacity="0.55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
<radialGradient id="signGlow"><stop offset="0" stop-color="#cfe3ff" stop-opacity="0.35"/><stop offset="1" stop-color="#cfe3ff" stop-opacity="0"/></radialGradient>
<style>
.tw{animation:tw 3s steps(2) infinite}
.win{animation:tw 5s steps(2) infinite}
.blink{animation:blink 4.5s steps(1) infinite}
.neon{animation:neon 6s steps(1) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.25}}
@keyframes blink{0%,94%{opacity:1}95%,100%{opacity:0}}
@keyframes neon{0%,40%,44%,48%,100%{opacity:1}42%,46%{opacity:.35}}
@media (prefers-reduced-motion: reduce){*{animation:none!important}}
</style></defs>""")
rect(0, 0, W, H, "url(#sky)")

# stars
for i in range(60):
    x, y = rng.randrange(0, W, 4), rng.randrange(0, 150, 4)
    s = rng.choice([3, 3, 4])
    delay = f' style="animation-delay:-{rng.uniform(0, 3):.1f}s"'
    rect(x, y, s, s, "#e8ecff", f' class="tw"{delay}' if i % 3 == 0 else ' opacity="0.7"')

# skyline with windows
x = 0
while x < W:
    bw, bh = rng.randrange(60, 140, 8), rng.randrange(90, 200, 8)
    by = 290 - bh
    rect(x, by, bw, bh, rng.choice(["#111733", "#151b3b", "#0f1430"]))
    for wy in range(by + 12, 280, 16):
        for wx in range(x + 8, x + bw - 8, 14):
            if rng.random() < 0.18:
                cls = ' class="win"' if rng.random() < 0.3 else ""
                delay = f' style="animation-delay:-{rng.uniform(0, 5):.1f}s"' if cls else ""
                rect(wx, wy, 6, 8, rng.choice(["#ffd36b", "#ffb86b", "#9fd3ff"]), cls + delay)
    x += bw

# ground: sidewalk + curb
rect(0, 290, W, 50, "#22253a")
rect(0, 290, W, 4, "#34384f")
for gx in range(0, W, 64):
    rect(gx, 314, 32, 3, "#2c3046")

# street lamp (right)
add('<circle cx="1080" cy="120" r="110" fill="url(#lampGlow)" shape-rendering="auto"/>')
rect(1076, 120, 8, 170, "#3a3f55")
rect(1056, 112, 48, 8, "#3a3f55")
rect(1060, 120, 24, 8, "#ffe7a8")

# sign: glow, pole, board, title, subtitle
add('<ellipse cx="330" cy="140" rx="300" ry="120" fill="url(#signGlow)" class="neon" shape-rendering="auto"/>')
rect(120, 210, 10, 80, "#9aa0b4")
rect(100, 58, 460, 160, "#14141c")
rect(106, 64, 448, 148, "#ecebe4")
rect(106, 64, 448, 6, "#ffffff", ' class="neon"')  # flickering tube along the top
PX, cx = 8, 138
for ch in "TEERAPAT":
    for gy, row in enumerate(FONT[ch]):
        for gx, c in enumerate(row):
            if c == "#":
                rect(cx + gx * PX, 92 + gy * PX, PX, PX, "#1b1b25")
    cx += 6 * PX
add('<text x="330" y="190" text-anchor="middle" font-family="Consolas, \'Courier New\', monospace" '
    'font-size="24" font-weight="700" fill="#3b3b52" letter-spacing="2">built alongside AI</text>')

# character
P, ox, oy = 8, 790, 290 - len(SPRITE) * 8
for ry, row in enumerate(SPRITE):
    for rx, c in enumerate(row):
        if c != ".":
            rect(ox + rx * P, oy + ry * P, P, P, COLORS[c])
add('<g class="blink">')
for ex in (5, 6, 13, 14):
    for ey in (9, 10):
        rect(ox + ex * P, oy + ey * P, P, P, COLORS["K"])
add("</g>")
# shadow under feet
rect(ox + 3 * P, 290, 14 * P, 4, "#14141c", ' opacity="0.5"')

add("</svg>")
with open(sys.argv[1], "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print(f"wrote {len(out)} elements")

