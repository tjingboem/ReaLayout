#!/usr/bin/env python3
"""Makes reavariator.js and reavariator_layout.json, the ReaVariator project for ReaLayout (7 Dec 2026).

The numbers are the real positions of ReaVariator's window (Horizontal 2, 1050 x 290), dumped from the running window
(GUI.elms) and then split: the Checklist becomes 11 boxes + 11 labels, the sliders are the 11 factor sliders (the box is the handle
width, 16 px, and the track 100 px; the number above the slider moves with it), the Options checklist becomes 2 boxes + 2 labels.
Two states: 'lab' (the Lab tab) and 'office' (the Office tab). Text widths are estimates (Liberation Sans).
Open  index.html?project=ReaVariator/reavariator   Run:  python3 make_reavariator_project.py
"""
import json, os, sys
from PIL import ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
def tw(t, size=12): return round(ImageFont.truetype(REG, size).getlength(t))
PROPS = ["Volume","Pan","Pitch","Tape/Stretch","Rate","Position","Content","Length","Fades","Fade Shape","File"]
# The canvas (window) size: python3 make_reavariator_project.py [width height]  (default 1050 290, the real window).
CW = int(sys.argv[1]) if len(sys.argv) > 2 else 1050
CH = int(sys.argv[2]) if len(sys.argv) > 2 else 290
els = []
def add(state, id_, label, shape, x, y, w, h):
    els.append(dict(panel='window', state=state, id=id_, label=label, shape=shape, x=round(x), y=round(y), w=round(w), h=round(h)))
# always there
add('*', 'tab_lab', 'Tab: Lab', 'box', 8, 0, 48, 20)
add('*', 'tab_office', 'Tab: Office', 'box', 64, 0, 56, 20)
add('*', 'title', 'Variator (title)', 'text', 165, 28, 78, 25)
# Lab: sliders (x = 17 + 50 i, the handle is 16 wide, centred on the 8 px track), values above, boxes + labels below
for i, name in enumerate(PROPS, 1):
    sx = 17 + 50 * i
    add('lab', 'sld_' + name, name + ' factor (slider)', 'box', sx - 4, 72, 16, 100)
    bx = 32 + 30 + (i - 1) * 50
    add('lab', 'chk_' + name, name + ' (checkbox)', 'box', bx, 177, 20, 20)
    add('lab', 'lbl_' + name, name + ' (label)', 'text', bx + 10 - tw(name) / 2, 201, tw(name), 14)
# Lab: Formulas
add('lab', 'frm_frame', 'Formulas frame', 'box', 656.8, 72, 168, 180)
add('lab', 'frm_label', 'Formulas (label)', 'text', 709.8, 62, 60, 16)
for n in range(1, 6):
    add('lab', 'load%d' % n, 'Load %d' % n, 'box', 674.8, 57 + 32 * n, 75, 24)
    add('lab', 'save%d' % n, 'Save %d' % n, 'box', 754.8, 57 + 32 * n, 48, 24)
# Lab: Research
add('lab', 'res_frame', 'Research frame', 'box', 838.8, 72, 168, 180)
add('lab', 'res_label', 'Research (label)', 'text', 892.8, 62, 61, 16)
add('lab', 'btn_randomize', 'Randomize', 'box', 848.8, 89, 70, 24)
add('lab', 'btn_reset', 'Reset', 'box', 925.8, 89, 72, 24)
add('lab', 'btn_decontaminate', 'Decontaminate', 'box', 848.8, 122, 150, 24)
add('lab', 'btn_mutate', 'Mutate', 'box', 848.8, 157, 150, 30)
add('lab', 'sld_seed', 'Seed (slider; its caption and number are above)', 'box', 848.8, 210, 150, 8)
add('lab', 'btn_chernobyl', 'Chernobyl', 'box', 848.8, 226, 150, 22)
# Office: Options, Apply, (Un)dock
add('office', 'opt_frame', 'Options (box)', 'box', 32, 72, 168, 70)
add('office', 'opt_chernobyl', "Chernobyl affects 'File' (checkbox)", 'box', 36, 78, 20, 20)
add('office', 'opt_chernobyl_lbl', "Chernobyl affects 'File'", 'text', 66, 82, tw("Chernobyl affects 'File'"), 14)
add('office', 'opt_snap', 'Snap mutations to grid (checkbox)', 'box', 36, 102, 20, 20)
add('office', 'opt_snap_lbl', 'Snap mutations to grid', 'text', 66, 106, tw('Snap mutations to grid'), 14)
add('office', 'btn_apply', 'Apply', 'box', 214, 72, 150, 50)
add('office', 'btn_dock', '(Un)dock', 'box', 214, 132, 150, 40)
json.dump(els, open('reavariator_layout.json', 'w'), indent=2)
lines = ["// ReaVariator project for ReaLayout. Made by make_reavariator_project.py from the real window (Horizontal 2, 1050 x 290, 7 Dec 2026).",
 "// Open with index.html?project=ReaVariator/reavariator. States: 'lab' and 'office' (the two tabs of the window).",
 "// Ids: sld_* the factor sliders (16 px handle width, 100 px track; the number is drawn above), chk_* the property checkboxes, lbl_* their labels.",
 "window.REALAYOUT_PROJECT = {", "  name: 'ReaVariator',", "  id: 'reavariator',", "  storageKey: 'reavariator_layout_v1',", "  viewStorageKey: 'reavariator_layout_view_v1',",
 "  canvas: { w: %d, h: %d }," % (CW, CH), "  knob: { labelTopOffset: 0, labelBlockH: 20 },", "  panels: [",
 "    {id:'window', label:'VARIATOR WINDOW', x:0, y:0, w:%d, h:%d," % (CW, CH),
 "     states:[{id:'lab',label:'Lab tab'},{id:'office',label:'Office tab'}], defaultState:'lab'},", "  ],", "  elements: ["]
for e in els: lines.append("  " + json.dumps(e) + ",")   # JSON is valid JS (labels may contain quotes)
lines += ["  ],", "};"]
open('reavariator.js', 'w').write("\n".join(lines) + "\n")
print(len(els), "elements")
