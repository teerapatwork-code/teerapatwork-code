import os
import re
import sys
import urllib.request

BASE = "https://cdn.jsdelivr.net/npm/@lobehub/icons-static-svg@1.107.0/icons/"
ICONS = {
    "claude": ("claude", "#D97757"),
    "chatgpt": ("openai", "#10A37F"),
    "copilot": ("githubcopilot", "#181717"),
    "gemini": ("gemini-color", "#131314"),
    "hermes": ("nousresearch", "#5B3DF5"),
}

out_dir = sys.argv[1]
os.makedirs(out_dir, exist_ok=True)
for name, (src, bg) in ICONS.items():
    svg = urllib.request.urlopen(BASE + src + ".svg", timeout=20).read().decode("utf-8")
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    view_box = re.search(r'viewBox="([^"]+)"', svg).group(1)
    tile = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="48" height="48">'
        f'<rect width="256" height="256" rx="60" fill="{bg}"/>'
        f'<svg x="56" y="56" width="144" height="144" viewBox="{view_box}" color="#ffffff" fill="#ffffff">{inner}</svg>'
        "</svg>"
    )
    with open(os.path.join(out_dir, f"{name}.svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(tile)
print("ai icons:", ", ".join(ICONS))
