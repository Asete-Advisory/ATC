# Gera public/global/atc-comex-white.svg: o ATC do logo + COMEX desenhado no mesmo estilo.
# Uso: python3 scripts/build-atc-comex-logo.py public/global/atc-icon-white.svg public/global/atc-comex-white.svg

import re, sys
src = open(sys.argv[1]).read()
out = sys.argv[2]
paths = re.findall(r'd="([^"]+)"', src)
atc = paths  # five paths of ATC
c_path = paths[0]  # the C

TOP, BOT = 6.5, 370.5
S = 47.0  # stroke

def poly(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
def rect(x0, y0, x1, y1):
    return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
def diag(xt, xb, td, y0=TOP, y1=BOT):
    # parallelogram with horizontal cuts: top edge starts at xt, bottom edge at xb
    return poly([(xt, y0), (xt + td, y0), (xb + td, y1), (xb, y1)])

parts = []  # (d, transform_x)
WORD = 170; GAP = 44
x = 1205 + WORD
# C: reuse logo C (x 821.6..1204.4)
parts.append((c_path, x - 821.6)); x += 383 + GAP
# O: ellipse ring
rx, ry = 194.0, 187.5; cx, cy = x + rx, 187.5
ri, rj = rx - S, ry - S
o = (f"M{cx-rx:.1f} {cy:.1f} A{rx} {ry} 0 1 0 {cx+rx:.1f} {cy:.1f} A{rx} {ry} 0 1 0 {cx-rx:.1f} {cy:.1f} Z "
     f"M{cx-ri:.1f} {cy:.1f} A{ri} {rj} 0 1 1 {cx+ri:.1f} {cy:.1f} A{ri} {rj} 0 1 1 {cx-ri:.1f} {cy:.1f} Z")
parts.append((o, 0)); x += 2 * rx + GAP
# M
W = 430; td = 54
parts += [(rect(x, TOP, x + S, BOT), 0), (rect(x + W - S, TOP, x + W, BOT), 0),
          (diag(x, x + W / 2 - td / 2, td), 0), (diag(x + W - td, x + W / 2 - td / 2, td), 0)]
x += W + GAP
# E
W = 300; bh = 45.3; mid = (TOP + BOT) / 2
parts += [(rect(x, TOP, x + S, BOT), 0), (rect(x, TOP, x + W, TOP + bh), 0),
          (rect(x, mid - bh / 2, x + W - 30, mid + bh / 2), 0), (rect(x, BOT - bh, x + W, BOT), 0)]
x += W + GAP
# X: one full diagonal, the other broken with gaps (echoes the cut in the A)
W = 370; td = 66; g = 26
parts.append((diag(x, x + W - td, td), 0))
# second diagonal from top-right to bottom-left, cut where it meets the first
def xb_at(y, xt, xb):  # left edge x at height y for a diag
    return xt + (xb - xt) * (y - TOP) / (BOT - TOP)
y_mid = (TOP + BOT) / 2
ya, yb = y_mid - 62 - g / 2, y_mid + 62 + g / 2
xt2, xb2 = x + W - td, x
parts.append((poly([(xt2, TOP), (xt2 + td, TOP), (xb_at(ya, xt2, xb2) + td, ya), (xb_at(ya, xt2, xb2), ya)]), 0))
parts.append((poly([(xb_at(yb, xt2, xb2), yb), (xb_at(yb, xt2, xb2) + td, yb), (xb2 + td, BOT), (xb2, BOT)]), 0))
x += W

width = x
svg = [f'<svg width="{width:.0f}" height="375" viewBox="0 0 {width:.0f} 375" fill="none" xmlns="http://www.w3.org/2000/svg">']
for d in atc:
    svg.append(f'<path d="{d}" fill="white"/>')
for d, tx in parts:
    attr = f' transform="translate({tx:.1f} 0)"' if tx else ""
    svg.append(f'<path d="{d}" fill="white"{attr}/>')
svg.append("</svg>")
open(out, "w").write("\n".join(svg) + "\n")
print(width)
