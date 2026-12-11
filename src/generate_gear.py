#!/usr/bin/env python3
"""Generate a schematic SVG for a standard spur gear (m=3, z=25)."""
from math import pi, sin, cos
from pathlib import Path

M, Z, ALPHA = 3.0, 25, 20.0
D = M * Z
DA = M * (Z + 2)
DF = M * (Z - 2.5)
DB = D * cos(ALPHA * pi / 180)
PITCH_R, ADD_R, ROOT_R = D / 2, DA / 2, DF / 2
SIZE = 720
CX = CY = SIZE / 2
SCALE = 3.5
N = 600

def xy(radius, angle):
    return CX + radius * SCALE * cos(angle), CY - radius * SCALE * sin(angle)

def circle_path(radius):
    pts = [xy(radius, 2 * pi * i / N) for i in range(N + 1)]
    return "M " + " L ".join(f"{x:.2f},{y:.2f}" for x, y in pts)

# Deliberately schematic tooth outline; not an involute manufacturing profile.
pts = []
for i in range(Z * 24):
    angle = 2 * pi * i / (Z * 24)
    phase = (i % 24) / 24
    radius = ROOT_R if phase < 0.25 or phase > 0.75 else ADD_R
    pts.append(xy(radius, angle))
outline = "M " + " L ".join(f"{x:.2f},{y:.2f}" for x, y in pts) + " Z"
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">
<rect width="100%" height="100%" fill="white"/>
<path d="{outline}" fill="none" stroke="#111" stroke-width="2.2"/>
<path d="{circle_path(ADD_R)}" fill="none" stroke="#222" stroke-width="1.5"/>
<path d="{circle_path(PITCH_R)}" fill="none" stroke="#2673b8" stroke-width="1.5" stroke-dasharray="9 5 2 5"/>
<path d="{circle_path(ROOT_R)}" fill="none" stroke="#777" stroke-width="1.3" stroke-dasharray="2 5"/>
<circle cx="{CX}" cy="{CY}" r="5" fill="none" stroke="#111" stroke-width="1.5"/>
<path d="M {CX-260} {CY} H {CX+260} M {CX} {CY-260} V {CY+260}" stroke="#999" stroke-width="1" stroke-dasharray="5 5"/>
<g font-family="Arial, sans-serif" font-size="16" fill="#111">
<text x="24" y="32" font-size="21" font-weight="bold">Standard spur gear (schematic)</text>
<text x="24" y="58">m = {M:g} mm, z = {Z}, alpha = {ALPHA:g} deg</text>
<text x="24" y="84">d = {D:.1f} mm   da = {DA:.1f} mm   df = {DF:.1f} mm</text>
<text x="24" y="680" fill="#2673b8">Blue dash-dot: pitch circle</text>
<text x="24" y="703" fill="#777">Grey dotted: root circle; outline is schematic</text>
</g></svg>'''
out = Path(__file__).resolve().parents[1] / "drawings" / "spur_gear_m3_z25.svg"
out.write_text(svg, encoding="utf-8")
print(f"Wrote {out}")
print(f"d={D:.3f} mm, da={DA:.3f} mm, df={DF:.3f} mm, db={DB:.3f} mm")
