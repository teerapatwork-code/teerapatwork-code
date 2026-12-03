import re
import sys
import urllib.request

BASE = "https://cdn.jsdelivr.net/npm/@lobehub/icons-static-svg@1.107.0/icons/"
ICONS = [
    ("Claude", "claude", "#D97757"),
    ("ChatGPT", "openai", "#10A37F"),
    ("GitHub Copilot", "githubcopilot", "#181717"),
    ("Gemini", "gemini-color", "#131314"),
    ("Hermes Agent (Nous Research)", "nousresearch", "#5B3DF5"),
]
STEP, SIZE = 300, 256

tiles = []
for i, (label, src, bg) in enumerate(ICONS):
    svg = urllib.request.urlopen(BASE + src + ".svg", timeout=20).read().decode("utf-8")
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    inner = re.sub(r'id="([^"]+)"', rf'id="{src}-\1"', inner)
    inner = re.sub(r"url\(#([^)]+)\)", rf"url(#{src}-\1)", inner)
    view_box = re.search(r'viewBox="([^"]+)"', svg).group(1)
    x = i * STEP
    tiles.append(
        f'<g><title>{label}</title><rect x="{x}" width="{SIZE}" height="{SIZE}" rx="60" fill="{bg}"/>'
        f'<svg x="{x + 56}" y="56" width="144" height="144" viewBox="{view_box}" color="#ffffff" fill="#ffffff">{inner}</svg></g>'
    )

width = STEP * len(ICONS) - (STEP - SIZE)
row = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {SIZE}" '
    f'width="{width * 48 // SIZE}" height="48">{"".join(tiles)}</svg>'
)
with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
    f.write(row)
print("ai row:", ", ".join(label for label, _, _ in ICONS))
