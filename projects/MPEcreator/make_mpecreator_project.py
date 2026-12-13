#!/usr/bin/env python3
"""Makes mpecreator.js and the two layout files of the MPEcreator window for ReaLayout (16 Dec 2026).

The main page of MPEcreator (no tabs, 360 px wide, as small as its contents) in its two systems:
  state 'freehand'  Freehand / Points (the white box): Smoothing, Reduce points, Import curve
  state 'connect'   Connect notes (the red line): Connect!, seeds, Reach, Unconnected, shapes, AutoConnect!, order
Files: mpecreator_freehand_layout.json and mpecreator_connect_layout.json (each: what is always there + that system), for "Load from file".
The numbers are CALCULATED from the ImGui defaults (window padding 8, frame padding 4 x 3, item spacing 8 x 4, inner spacing 4, font 13 px,
frame height 19, title bar 19) and the layout code in MPEcreator.lua (gui()); text widths are estimates (Liberation Sans 13). They are not
dumped from the running window: the real window may differ by a pixel or two. The status line (red) is drawn under the contents, 344 px wide
with room for three lines (3 x 22 px at font size 18).
Open  index.html?project=MPEcreator/mpecreator   Run:  python3 make_mpecreator_project.py
"""
import json, os
from PIL import ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
def tw(t, size=13): return round(ImageFont.truetype(REG, size).getlength(t))
W, PAD, FH, GAP, INNER = 360, 8, 19, 4, 4          # window width, window padding, frame height, vertical item spacing, inner spacing
TITLE = 19
STATUS_H = 66
els = []
def add(state, id_, label, shape, x, y, w, h):
    els.append(dict(panel='window', state=state, id=id_, label=label, shape=shape, x=round(x), y=round(y), w=round(w), h=round(h)))
def row_top(n): return TITLE + PAD + n * (FH + GAP)          # the n-th plain row (0 = the first), without separators

# ---- always there: the title bar and the first two rows ----
add('*', 'titlebar', 'Title bar (blinks green while something waits)', 'box', 0, 0, W, TITLE)
y0 = row_top(0)
add('*', 'chk_on', 'On (checkbox)', 'box', PAD, y0, FH, FH)
add('*', 'lbl_on', 'On (label)', 'text', PAD + FH + INNER, y0 + 3, tw('On'), 13)
bw = tw('Settings') + 16
add('*', 'btn_settings', 'Settings (button, right end of the row)', 'box', W - PAD - bw, y0, bw, FH)
y1 = row_top(1)
add('*', 'rad_fp', 'Freehand/Points circle (yellow)', 'box', PAD, y1, FH, FH)
add('*', 'cmb_mode', 'Freehand / Points (dropdown)', 'box', PAD + FH + 8, y1, 120, FH)
cx = PAD + FH + 8 + 120 + 8
add('*', 'rad_connect', 'Connect notes circle (red)', 'box', cx, y1, FH, FH)
add('*', 'lbl_connect', 'Connect notes (label)', 'text', cx + FH + INNER, y1 + 3, tw('Connect notes'), 13)
ysep = y1 + FH + GAP
add('*', 'sep_1', 'Separator', 'box', PAD, ysep, W - 2 * PAD, 1)
y = ysep + 1 + GAP          # first row under the separator

def slider(state, id_, label, y, wd=160):
    add(state, 'sld_' + id_, label + ' (slider, round ends)', 'box', PAD, y, wd, FH)
    add(state, 'lbl_' + id_, label + ' (label)', 'text', PAD + wd + INNER, y + 3, tw(label), 13)

# ---- Freehand / Points ----
fy = y
slider('freehand', 'smooth', 'Smoothing (%)', fy); fy += FH + GAP
slider('freehand', 'reduce', 'Reduce points (%)', fy); fy += FH + GAP          # greyed out unless Points
add('freehand', 'cmb_import', 'Import curve (dropdown)', 'box', PAD, fy, 150, FH); fy += FH + GAP
fsep = fy
add('freehand', 'sep_2', 'Separator', 'box', PAD, fsep, W - 2 * PAD, 1)
fstat = fsep + 1 + GAP
add('freehand', 'status', 'Status line (red, wraps at 344 px, room for 3 lines)', 'text', PAD, fstat, W - 2 * PAD, STATUS_H)
fh = fstat + STATUS_H + PAD
add('freehand', 'window', 'Window (main page, Freehand / Points)', 'box', 0, 0, W, fh)

# ---- Connect notes ----
cy = y
add('connect', 'btn_connect', 'Connect!', 'box', PAD, cy, tw('Connect!') + 8, FH)
cy += FH + GAP
csep = cy
add('connect', 'sep_2', 'Separator', 'box', PAD, csep, W - 2 * PAD, 1)
cy = csep + 1 + GAP
for k in 'ABC':
    add('connect', 'inp_seed' + k, 'Seed %s (number field)' % k, 'box', PAD, cy, 80, FH)
    add('connect', 'lbl_seed' + k, 'Seed %s (label)' % k, 'text', PAD + 80 + INNER, cy + 3, tw(k), 13)
    add('connect', 'btn_dice' + k, 'Dice %s' % k, 'box', PAD + 80 + INNER + tw(k) + 8, cy, tw('Dice') + 8, FH)
    cy += FH + GAP
slider('connect', 'reach', 'Reach', cy); cy += FH + GAP
slider('connect', 'skip', 'Unconnected (%)', cy); cy += FH + GAP
shapes = ['Straight', 'Slow start', 'Slow end', 'S-curve', 'Reverse S']
x = PAD
for i, name in enumerate(shapes):
    if i == 3: x, cy = PAD, cy + FH + GAP
    add('connect', 'chk_shape%d' % (i + 1), name + ' (checkbox)', 'box', x, cy, FH, FH)
    add('connect', 'lbl_shape%d' % (i + 1), name + ' (label)', 'text', x + FH + INNER, cy + 3, tw(name), 13)
    x += FH + INNER + tw(name) + 8
cy += FH + GAP
a1, a2 = tw('AutoConnect!') + 8, tw('Dice all') + 8
add('connect', 'btn_autoconnect', 'AutoConnect!', 'box', PAD, cy, a1, FH)
add('connect', 'btn_diceall', 'Dice all', 'box', PAD + a1 + 8, cy, a2, FH)
cy += FH + GAP
add('connect', 'rad_pitch', 'Order by pitch (radio)', 'box', PAD, cy, FH, FH)
add('connect', 'lbl_pitch', 'by pitch (label)', 'text', PAD + FH + INNER, cy + 3, tw('by pitch'), 13)
px = PAD + FH + INNER + tw('by pitch') + 8
add('connect', 'rad_seq', 'Order by selection (radio)', 'box', px, cy, FH, FH)
add('connect', 'lbl_seq', 'by selection order (label)', 'text', px + FH + INNER, cy + 3, tw('by selection order'), 13)
cy += FH + GAP
cstat_sep = cy
add('connect', 'sep_3', 'Separator', 'box', PAD, cstat_sep, W - 2 * PAD, 1)
cstat = cstat_sep + 1 + GAP
add('connect', 'status', 'Status line (red, wraps at 344 px, room for 3 lines)', 'text', PAD, cstat, W - 2 * PAD, STATUS_H)
ch = cstat + STATUS_H + PAD
add('connect', 'window', 'Window (main page, Connect notes)', 'box', 0, 0, W, ch)

# ---- the files ----
def only(*states): return [e for e in els if e['state'] in states]
json.dump(only('*', 'freehand'), open('mpecreator_freehand_layout.json', 'w'), indent=2)
json.dump(only('*', 'connect'), open('mpecreator_connect_layout.json', 'w'), indent=2)
CH = max(fh, ch)
lines = ["// MPEcreator project for ReaLayout. Made by make_mpecreator_project.py (16 Dec 2026) from the layout code of MPEcreator.lua and the ImGui defaults.",
 "// Open with index.html?project=MPEcreator/mpecreator. States: 'freehand' (Freehand / Points, the white box) and 'connect' (Connect notes, the red line).",
 "// The window is the main page only (360 px wide); the Settings page is not drawn. Positions are calculated, not dumped: text widths are estimates.",
 "window.REALAYOUT_PROJECT = {", "  name: 'MPEcreator',", "  id: 'mpecreator',", "  storageKey: 'mpecreator_layout_v1',", "  viewStorageKey: 'mpecreator_layout_view_v1',",
 "  canvas: { w: %d, h: %d }," % (W, CH), "  knob: { labelTopOffset: 0, labelBlockH: 20 },", "  panels: [",
 "    {id:'window', label:'MPECREATOR WINDOW', x:0, y:0, w:%d, h:%d," % (W, CH),
 "     states:[{id:'freehand',label:'Freehand / Points'},{id:'connect',label:'Connect notes'}], defaultState:'freehand'},", "  ],", "  elements: ["]
for e in els: lines.append("  " + json.dumps(e) + ",")
lines += ["  ],", "};"]
open('mpecreator.js', 'w').write("\n".join(lines) + "\n")
print(len(els), "elements; freehand window", W, "x", fh, "; connect window", W, "x", ch)
