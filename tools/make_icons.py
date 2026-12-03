"""Pixel heading icons matching the banner palette. Usage: python make_icons.py <out_dir>"""
import os
import sys

C = {"K": "#14141c", "Y": "#ffd36b", "R": "#ff6b7a", "B": "#9fd3ff", "G": "#7fd18b",
     "W": "#ecebe4", "N": "#2a3160", "O": "#ffb86b"}

ICONS = {
    "data": [
        "............", ".........YY.", ".........YY.", ".....RR..YY.", ".....RR..YY.", ".BB..RR..YY.",
        ".BB..RR..YY.", ".BB..RR..YY.", ".BB..RR..YY.", ".BB..RR..YY.", "KKKKKKKKKKKK", "............"],
    "web": [
        "....KKKK....", "..KKBBBBKK..", ".KBBGGBBBBK.", ".KBGGGGBBBK.", "KBBGGGBBBBBK", "KBBBGBBBGGBK",
        "KBBBBBBGGGBK", "KBBBBBBBGGBK", ".KBBBBBBBBK.", ".KBBGBBBBBK.", "..KKBBBBKK..", "....KKKK...."],
    "ai": [
        ".....YY.....", ".....KK.....", "..KKKKKKKK..", "..KWWWWWWK..", ".KKWBBWBBWKK", ".KKWBBWBBWKK",
        "..KWWWWWWK..", "..KWRRRRWK..", "..KKKKKKKK..", "...KNNNNK...", "..KNNNNNNK..", "..KKKKKKKK.."],
    "build": [
        "....KKKK....", "..KKWWWWKK..", ".KWWWWWWRRK.", ".KWWWWWRRWK.", "KWWWWWRRWWWK", "KWWWWKKWWWWK",
        "KWWWWKKWWWWK", "KWWWBBWWWWWK", ".KWBBWWWWWK.", ".KBBWWWWWWK.", "..KKWWWWKK..", "....KKKK...."],
    "snake": [
        "............", "......GGGG..", ".....GGKGGG.", ".....GGGGGGR", ".......GG...", "..GGGGGG....",
        ".GGG........", ".GG.........", ".GGGGGGGG...", "........GG..", "...GGGGGGG..", "............"],
    "social": [
        "............", "............", "KKKKKKKKKKKK", "KKWWWWWWWWKK", "KWKWWWWWWKWK", "KWWKWWWWKWWK",
        "KWWWKKKKWWWK", "KWWWWWWWWWWK", "KWWWWWWWWWWK", "KKKKKKKKKKKK", "............", "............"],
    "stats": [
        "..YYYYYYYY..", "KKYYYYYYYYKK", "K.YYYYYYYY.K", "K.YYYYYYYY.K", ".KYYYYYYYYK.", "...YYYYYY...",
        "....YYYY....", ".....YY.....", ".....YY.....", "...OOOOOO...", "...OOOOOO...", "..KKKKKKKK.."],
    "learning": [
        "............", ".GGG....GGG.", "GGGGG..GGGGG", ".GGGGG.GGGG.", "...GGGGGG...", "......G.....",
        "......G.....", "......G.....", "..OOOOOOOO..", "..KOOOOOOK..", "...KOOOOK...", "....KKKK...."],
}

out_dir = sys.argv[1]
os.makedirs(out_dir, exist_ok=True)
for name, rows in ICONS.items():
    while rows[-1].strip(".") == "":  # sit the drawing on the bottom edge = text baseline
        rows = ["." * 12] + rows[:-1]
    assert len(rows) == 12 and all(len(r) == 12 for r in rows), name
    rects = "".join(
        f'<rect x="{x}" y="{y}" width="1" height="1" fill="{C[c]}"/>'
        for y, row in enumerate(rows) for x, c in enumerate(row) if c != ".")
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 12 12" width="24" height="24" '
           f'shape-rendering="crispEdges">{rects}</svg>')
    with open(os.path.join(out_dir, f"{name}.svg"), "w", encoding="utf-8") as f:
        f.write(svg)
print("icons:", ", ".join(ICONS))
