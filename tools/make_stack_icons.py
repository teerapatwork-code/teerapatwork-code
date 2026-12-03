import os
import re
import sys
import urllib.request

SKILL = "https://skillicons.dev/icons?i="
LOBE = "https://cdn.jsdelivr.net/npm/@lobehub/icons-static-svg@1.107.0/icons/"
ROWS = {
    "data": [("Python", "py"), ("R", "r"), ("PostgreSQL", "postgres")],
    "web": [("TypeScript", "ts"), ("React", "react"), ("Vite", "vite"), ("Tailwind CSS", "tailwind")],
    "ai": [
        ("Claude", "lobe:claude", "#D97757"),
        ("ChatGPT", "lobe:openai", "#10A37F"),
        ("GitHub Copilot", "lobe:githubcopilot", "#181717"),
        ("Gemini", "lobe:gemini-color", "#131314"),
        ("Hermes Agent (Nous Research)", "lobe:nousresearch", "#5B3DF5"),
    ],
}
SIZE, GAP = 256, 21


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=20).read().decode("utf-8")


def prefix_ids(body, key):
    body = re.sub(r'id="([^"]+)"', rf'id="{key}-\1"', body)
    return re.sub(r"url\(#([^)]+)\)", rf"url(#{key}-\1)", body)


def tile(x, label, src, bg=None):
    if src.startswith("lobe:"):
        name = src[5:]
        svg = fetch(LOBE + name + ".svg")
        inner = prefix_ids(re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1), name)
        view_box = re.search(r'viewBox="([^"]+)"', svg).group(1)
        body = (
            f'<rect x="{x}" width="{SIZE}" height="{SIZE}" rx="60" fill="{bg}"/>'
            f'<svg x="{x + 56}" y="56" width="144" height="144" viewBox="{view_box}" '
            f'color="#ffffff" fill="#ffffff">{inner}</svg>'
        )
    else:
        svg = fetch(SKILL + src)
        inner = prefix_ids(re.search(r"<g[^>]*>(.*)</g>", svg, re.S).group(1), src)
        body = f'<g transform="translate({x}, 0)">{inner}</g>'
    return f"<g><title>{label}</title>{body}</g>"


out_dir = sys.argv[1]
os.makedirs(out_dir, exist_ok=True)
for row, items in ROWS.items():
    tiles = "".join(tile(i * (SIZE + GAP), *item) for i, item in enumerate(items))
    width = len(items) * (SIZE + GAP) - GAP
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {width} {SIZE}" width="{round(width * 48 / SIZE)}" height="48">{tiles}</svg>'
    )
    with open(os.path.join(out_dir, f"stack-{row}.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print(f"stack-{row}.svg:", ", ".join(item[0] for item in items))
