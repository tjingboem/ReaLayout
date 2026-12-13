#!/usr/bin/env python3
"""Makes mpecreator_settings.js and mpecreator_settings_layout.json: the Settings page of MPEcreator for ReaLayout (16 Dec 2026).

A project of its own (canvas 900 x 800 (a drawing board bigger than the page), no states): the page has the On checkbox and the Settings button of the main page at their places, then
every setting of the page in two columns (his Settings page keeps the content of the old Settings tab; the long explaining texts are not here,
they become tooltips). Positions are calculated from the ImGui defaults (frame height 19, item spacing 4, text 13 px Liberation Sans): estimates.
Widgets that only show sometimes: fkey (when the F-key is chosen), snap_dist (when Snap is on), release_time (when 'Back to neutral' is on).
Open  index.html?project=MPEcreator/mpecreator_settings   Run:  python3 make_settings.py
"""
import json, os
from PIL import ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
def tw(t, size=13): return round(ImageFont.truetype(REG, size).getlength(t))
FH, GAP, INNER = 19, 4, 4
els = []
def add(id_, label, shape, x, y, w, h):
    els.append(dict(panel='window', state='*', id=id_, label=label, shape=shape, x=round(x), y=round(y), w=round(w), h=round(h)))
# the first row, as on the main page
add('titlebar', 'Title bar', 'box', 0, 0, 640, 19)
add('chk_on', 'On (checkbox)', 'box', 8, 27, FH, FH)
add('lbl_on', 'On', 'text', 31, 30, tw('On'), 13)
add('btn_settings', 'Settings (button; pressed on this page, goes back)', 'box', 289, 27, 63, FH)
def header(id_, text, x, y):
    add('hdr_' + id_, text, 'text', x, y, tw(text), 13); return y + 13 + GAP + 2
def sep(id_, x, y, w):
    add('sep_' + id_, 'Separator', 'box', x, y, w, 1); return y + 1 + GAP
def check(id_, text, x, y):
    add('chk_' + id_, text + ' (checkbox)', 'box', x, y, FH, FH); add('lbl_' + id_, text, 'text', x + FH + INNER, y + 3, tw(text), 13); return y + FH + GAP
def slider(id_, text, x, y, w=130):
    add('sld_' + id_, text + ' (slider, round ends)', 'box', x, y, w, FH); add('lbl_' + id_, text, 'text', x + w + INNER, y + 3, tw(text), 13); return y + FH + GAP
def button(id_, text, x, y):
    add('btn_' + id_, text, 'box', x, y, tw(text) + 16, FH); return y + FH + GAP
def radio(id_, text, x, y):
    add('rad_' + id_, text + ' (radio)', 'box', x, y, FH, FH); add('lbl_' + id_, text, 'text', x + FH + INNER, y + 3, tw(text), 13)

# ---- left column ----
x = 8; y = 56
y = header('keys', 'Keys for the mouse gestures', x, y)
radio('mod1', 'Ctrl+Alt', x, y); radio('mod2', 'Win key', x + 120, y); y += FH + GAP
radio('mod3', 'Shift+Win', x, y); radio('mod4', 'F-key', x + 120, y); y += FH + GAP
y = slider('fkey', 'F-key (F1 ... F19)', x, y)
y = sep('1', x, y, 300)
y = header('smooth', 'Smooth button', x, y)
y = slider('smooth_btn', 'Smooth button (%)', x, y)
y = sep('2', x, y, 300)
y = header('shown', 'What is shown', x, y)
y = check('show_all', 'Show all curves (faint)', x, y)
y = check('show_sel', 'Yellow line for the selected notes', x, y)
y = slider('lift', 'Lift button: lane preset number', x, y)
y = button('hide_line', 'Hide the last written line', x, y)
y = button('default_box', 'Back to the default box', x, y)
left_end = y
# ---- right column ----
x = 330; y = 56
y = header('behaviour', 'Behaviour', x, y)
y = check('snap', 'Snap to the corners of the notes', x, y)
y = slider('snap_dist', 'Snap distance (px)', x, y, 120)
y = check('tick', 'Tick in front', x, y)
y = check('release_line', 'Show the release line', x, y)
y = check('write_now', 'Write strokes at once (no Apply)', x, y)
y = check('limit', 'Only inside the time selection', x, y)
y = check('keep_ch', 'Never move notes to another channel', x, y)
y = check('members', 'MPE member channels only (2-16)', x, y)
y = sep('3', x, y, 302)
y = header('bend', 'Pitch bend and writing', x, y)
y = slider('range', 'Pitch bend range (semitones)', x, y, 100)
y = check('hold', 'Back to neutral after the release', x, y)
y = slider('release_time', 'Release time (s)', x, y, 100)
y = slider('min_ticks', 'Min ticks', x, y, 100)
y = sep('4', x, y, 302)
y = header('overlay', 'Position of the overlay on the piano roll', x, y)
y = slider('xoff', 'Offset X', x, y, 100)
y = slider('yoff', 'Offset Y', x, y, 100)
# ---- bottom: the finding-problems header across the page, then the red status line ----
yb = max(left_end, y) + 8
add('hdr_problems', 'For finding problems (collapsing header)', 'box', 8, yb, 624, FH)
add('status', 'Status line (red, at the bottom, wraps over the width)', 'text', 8, 640 - 12 - 66, 624, 66)
json.dump(els, open('mpecreator_settings_layout.json', 'w'), indent=2)
lines = ["// MPEcreator Settings page project for ReaLayout. Made by make_settings.py (16 Dec 2026) from the content of the Settings page of MPEcreator.lua.",
 "// canvas 900 x 800 (a drawing board bigger than the page), no states. Open with index.html?project=MPEcreator/mpecreator_settings. Positions are calculated, not dumped: text widths are estimates.",
 "// Sometimes hidden in the script: sld_fkey (only when the F-key is chosen), sld_snap_dist (only when Snap is on), sld_release_time (only when 'Back to neutral' is on).",
 "window.REALAYOUT_PROJECT = {", "  name: 'MPEcreator Settings',", "  id: 'mpecreator_settings',", "  storageKey: 'mpecreator_settings_layout_v2',", "  viewStorageKey: 'mpecreator_settings_layout_view_v2',",
 "  canvas: { w: 900, h: 800 },", "  knob: { labelTopOffset: 0, labelBlockH: 20 },", "  panels: [", "    {id:'window', label:'SETTINGS PAGE', x:0, y:0, w:900, h:800},", "  ],", "  elements: ["]
for e in els: lines.append("  " + json.dumps(e) + ",")
lines += ["  ],", "};"]
open('mpecreator_settings.js', 'w').write("\n".join(lines) + "\n")
print(len(els), "elements; left column ends at y", left_end, "right column at", y, "; problems header at", yb)
