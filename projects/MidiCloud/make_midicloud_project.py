#!/usr/bin/env python3
"""Makes midicloud.js, the MidiCloud project for ReaLayout (27 Nov 2026).

MidiCloud is a JSFX: its @gfx section draws everything at positions it computes itself, so there is nothing to dump from a running
window (as ReaATS has). This script repeats those computations for the DEFAULT window (@gfx 900 600), taken from MidiCloud.jsfx:
  logo, credit, View, Filter, Midi Channel Output ......... @gfx lines ~4745-5060
  the note view (buffer) .................................... buffer_x/y/w/h = 10, 50, gfx_w-20, 256
  Row 1  FREEZE CLEAR PANIC + 16 snapshot buttons ........... "ROW 1", yPos = 320
  Row 2  Playhead Position, Playback ........................ "ROW 2"
  Row 3  Cloud, Pattern Shaper (two ADSR curves + ON/OFF) ... "ROW 3"
Text widths are ESTIMATED (Liberation Sans, the same metrics as Arial, at 0.88 x the JSFX font size: calibrated on the AT WILL button of
the manual's screenshot), so buttons whose width depends on their text are right to within a few pixels. Positions that follow the
window width (the note view, the Pattern Shaper panel) are drawn for 900 px.  Run:  python3 make_midicloud_project.py   (the files are in projects/MidiCloud/; open index.html?project=MidiCloud/midicloud_ks22)
"""
import json, os, sys
from PIL import ImageFont
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
BLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
def tw(text, size, bold=False):
    return round(ImageFont.truetype(BLD if bold else REG, size * 0.88).getlength(text))

os.chdir(os.path.dirname(os.path.abspath(__file__)))   # works from any folder: reads and writes next to this script
W, H = 900, 600
# Knob size (radius, MidiCloud's knobSize, 25 in the code). With a number as argument, e.g. `python3 make_midicloud_project.py 22`, a VARIANT is made
# (midicloud_ks22.js / .json): the knobs have that radius, the panels, rows and the Pattern Shaper follow (they are computed from knobSize in the
# code too), and the top row is taken from his saved layout (midicloud_layout2.json). Without an argument the plain layout is made, as before.
KS = int(sys.argv[1]) if len(sys.argv) > 1 else 25
els = []
def add(panel, id_, label, shape, x, y, w, h, state='*'):
    els.append(dict(panel=panel, state=state, id=id_, label=label, shape=shape, x=round(x), y=round(y), w=round(w), h=round(h)))

# ---- top row -------------------------------------------------------------------------------------------------------------------
logo_tw, logo_th = tw("MidiCloud", 28, True), 30
add('top', 'logo', 'MidiCloud (logo)', 'text', 10, 10, logo_tw, logo_th)
credit_w = tw("tjingboem productions", 11)   # no 9 px fonts any more (28 Nov 2026: all 9 -> 11)
add('top', 'credit', 'tjingboem productions', 'text', 10 + logo_tw + 8, 10 + logo_th - 12, credit_w, 12)
buffer_x, buffer_y, buffer_w, buffer_h = 10, 50, W - 20, 256
btn_h = 18
btn_y = buffer_y - btn_h - 2                                   # chOutBtn_y: View, Filter and Midi Channel Output share this row
vm_x = 10 + logo_tw + 8 + credit_w + 14
vm_w = tw("Velocity", 11, True) + 32
add('top', 'btn_view', 'Velocity (dropdown)', 'box', vm_x, btn_y, vm_w, btn_h)
out_w = tw("AS IS", 11, True) + 14
out_x = buffer_x + buffer_w - out_w
lbl_w = tw("Midi Channel Output: ", 11, True)
add('top', 'btn_chout', 'Midi Channel Output button (AS IS / MPE / AT WILL)', 'box', out_x, btn_y, out_w, btn_h)
add('top', 'txt_chout', 'Midi Channel Output:', 'text', out_x - lbl_w, btn_y + 2, lbl_w, 14)
# At Will: two sliders left of the label (chAw*): channel range, then seed; each = label, track, value
cy = btn_y + btn_h / 2
x_lbl = out_x - lbl_w
aw_val_w = tw("6-16", 11, True); val_x = x_lbl - 14 - aw_val_w; track_x = val_x - 6 - 105
ch_lbl_w = tw("Ch", 11, True); ch_x = track_x - 6 - ch_lbl_w
add('top', 'aw_ch_label', 'Ch', 'text', ch_x, cy - 7, ch_lbl_w, 14, 'atwill')
add('top', 'aw_ch_track', 'channel range slider', 'box', track_x, cy - 6, 105, 12, 'atwill')
add('top', 'aw_ch_value', '6-16', 'text', val_x, cy - 7, aw_val_w, 14, 'atwill')
sd_val_w = tw("Time", 11, True); sd_val_x = ch_x - 14 - sd_val_w; sd_track_x = sd_val_x - 6 - 88
sd_lbl_w = tw("Seed", 11, True)
add('top', 'aw_seed_label', 'Seed', 'text', sd_track_x - 6 - sd_lbl_w, cy - 7, sd_lbl_w, 14, 'atwill')
add('top', 'aw_seed_track', 'seed slider', 'box', sd_track_x, cy - 6, 88, 12, 'atwill')
add('top', 'aw_seed_value', 'Time', 'text', sd_val_x, cy - 7, sd_val_w, 14, 'atwill')

# ---- the note view (buffer) -------------------------------------------------------------------------------------------------
add('buffer', 'buffer', 'Note view (the buffer)', 'box', buffer_x, buffer_y, buffer_w, buffer_h)
# an example selection: its count, BPM and colour square are placed relative to the selection frame, not to the view
sel_x, sel_w = 235, 340
add('buffer', 'sel_frame', 'Selection (example)', 'box', sel_x, buffer_y, sel_w, buffer_h)
cnt_w = tw("160 notes", 11)
add('buffer', 'sel_count', '160 notes', 'text', sel_x + sel_w - cnt_w - 4, buffer_y + 4, cnt_w, 14)
bpm_w = tw("80.0 BPM", 11)
add('buffer', 'sel_bpm', '80.0 BPM', 'text', sel_x + sel_w - bpm_w - 4, buffer_y + buffer_h - 14 - 4, bpm_w, 14)
add('buffer', 'sel_mode_sq', 'mode square (click: yellow, red, green, blue)', 'box', sel_x + 4, buffer_y + buffer_h - 14 - 4, 14, 14)

# ---- Row 1 ------------------------------------------------------------------------------------------------------------------
col1 = 40; ctrl_x = col1 - 15; ctrl_w = W - ctrl_x - 10; bw, bh = 85, 25; knob_gap, ks = 75, KS
r1_y = 320
# his layout ks22_2 (28 Nov 2026): the three buttons 2 px higher at x 16, 108, 226; the snapshots 18 px further right, same height
add('row1', 'btn_freeze', 'FREEZE: OFF', 'box', 16, r1_y - 2, bw, bh)
add('row1', 'btn_clear', 'CLEAR', 'box', 108, r1_y - 2, bw, bh)
add('row1', 'btn_panic', 'PANIC', 'box', 226, r1_y - 2, bw, bh)
snap_x = 346
add('row1', 'snap_panel', 'Snapshots (panel)', 'box', snap_x, r1_y - 6, 16 * 33 + 16, 22 + 24)
for i in range(16):
    add('row1', 'snap_%d' % (i + 1), str(i + 1), 'box', snap_x + 8 + i * 33, r1_y, 30, 22)

# ---- Row 2 ------------------------------------------------------------------------------------------------------------------
r2_y = r1_y + bh + 24
panel_h = ks * 2 + 48
row_cy = r2_y + 18 + ks
mb_x = ctrl_x + 10; mb_w = tw("PER KEY", 12) + 20; mb_h = 22
offset_cx = mb_x + mb_w + 12 + ks; addlfo_cx = offset_cx + knob_gap
scrape_x = addlfo_cx + ks + 12; scrape_w = max(tw("SCRAPE", 12), tw("JUMP", 12)) + 20
ph_w = (scrape_x + scrape_w + 10) - ctrl_x
add('playhead', 'ttl_playhead', 'Playhead Position', 'text', ctrl_x + 6, r2_y - 3, tw("Playhead Position", 12), 14)
add('playhead', 'btn_marker', 'start marker: FREE / LEFT / PER KEY', 'box', mb_x, row_cy - mb_h / 2, mb_w, mb_h)
add('playhead', 'knob_offset', 'Offset', 'knob', offset_cx - ks, row_cy - ks, 2 * ks, 2 * ks)
add('playhead', 'knob_addlfo', 'Add LFO', 'knob', addlfo_cx - ks, row_cy - ks, 2 * ks, 2 * ks)
add('playhead', 'btn_scrape', 'SCRAPE / JUMP', 'box', scrape_x, row_cy - mb_h / 2, scrape_w, mb_h)
pb_x = ctrl_x + ph_w + 10; pb_w = 6 * knob_gap + 30
# Filter dropdown (28 Nov 2026, his layout ks22_1): right of the Playback panel, always drawn (grey unless blue mode); says only the choice
add('playback', 'btn_filter', 'Pitch (Filter dropdown, grey unless blue mode)', 'box', ctrl_x + ctrl_w - 6 - 76, row_cy - 9, 76, 20)
add('playback', 'ttl_playback', 'Playback', 'text', pb_x + 6, r2_y - 3, tw("Playback", 12), 14)
for i, name in enumerate(["Speed", "PitchKey", "Reach", "NoteDur", "MaxDur", "Rests"]):
    cx = pb_x + ks + 25 + i * knob_gap
    add('playback', 'knob_' + name.lower(), name, 'knob', cx - ks, row_cy - ks, 2 * ks, 2 * ks)

# ---- Row 3 ------------------------------------------------------------------------------------------------------------------
r3_y = r2_y + panel_h + 16
ck_cy = r3_y + 18 + ks
cl_w = 7 * knob_gap + 30
add('cloud', 'ttl_cloud', 'Cloud', 'text', ctrl_x + 6, r3_y - 3, tw("Cloud", 12), 14)
for i, name in enumerate(["Region", "Density", "Distance", "RegVel", "Blend", "ChordLen", "ChordTol"]):
    cx = ctrl_x + ks + 25 + i * knob_gap
    add('cloud', 'knob_' + name.lower(), name, 'knob', cx - ks, ck_cy - ks, 2 * ks, 2 * ks)
env_x = ctrl_x + cl_w + 10; env_w = ctrl_x + ctrl_w - env_x
adsr_x, adsr_w, adsr_y, adsr_h = env_x + 8, env_w - 16, r3_y + 14, panel_h - 34
add('shaper', 'ttl_shaper', 'Pattern Shaper', 'text', env_x + 6, r3_y - 3, tw("Pattern Shaper", 12), 14)
add('shaper', 'adsr_area', 'two ADSR curves: velocity (cyan) and duration (green), drawn on top of each other', 'box', adsr_x, adsr_y, adsr_w, adsr_h)
add('shaper', 'btn_vel_on', 'Velocity shape ON/OFF', 'box', env_x + env_w / 2 - 32 - 3, adsr_y + adsr_h - 6, 32, 16)
add('shaper', 'btn_dur_on', 'Duration shape ON/OFF', 'box', env_x + env_w / 2 + 3, adsr_y + adsr_h - 6, 32, 16)

if KS != 25 and os.path.exists('midicloud_layout2.json'):          # his top row (View, Filter, At Will rows)
    mine = {e['id']: e for e in json.load(open('midicloud_layout2.json')) if e['panel'] == 'top'}
    for e in els:
        if e['id'] == 'btn_filter': continue                          # moved out of the top row (28 Nov 2026)
        if e['id'] == 'btn_view': e.update({k: mine[e['id']][k] for k in ('x', 'y')}); continue   # its text is "Velocity" now: own width and label
        if e['id'] in mine: e.update({k: mine[e['id']][k] for k in ('x', 'y', 'w', 'h', 'label')})
panels = [
  dict(id='top', label='TOP ROW', x=0, y=0, w=W, h=50,
       states=[dict(id='normal', label='As Is / MPE'), dict(id='atwill', label='At Will')], defaultState='normal'),
  dict(id='buffer', label='NOTE VIEW', x=buffer_x, y=buffer_y, w=buffer_w, h=buffer_h),
  dict(id='row1', label='ROW 1', x=ctrl_x, y=r1_y - 6, w=ctrl_w, h=bh + 12),
  dict(id='playhead', label='PLAYHEAD POSITION', x=ctrl_x, y=r2_y - 6, w=ph_w, h=panel_h),
  dict(id='playback', label='PLAYBACK', x=pb_x, y=r2_y - 6, w=pb_w, h=panel_h),
  dict(id='cloud', label='CLOUD', x=ctrl_x, y=r3_y - 6, w=cl_w, h=panel_h),
  dict(id='shaper', label='PATTERN SHAPER', x=env_x, y=r3_y - 6, w=env_w, h=panel_h),
]
head = """// MidiCloud project for ReaLayout, made by make_midicloud_project.py from MidiCloud.jsfx (27 Nov 2026). Do not edit by hand: change the
// script, or move things in the editor and use "Save to file". Default window 900 x 600. Text widths are estimates (see the script).
// The top row has two states: As Is / MPE and At Will (the Seed and channel sliders appear). The Filter dropdown is right of the Playback panel and always there.
// The selection frame in the note view is an EXAMPLE: the count, BPM and mode square follow the selection, not the view.
// Open with index.html?project=midicloud
"""
js = head + "window.REALAYOUT_PROJECT = " + json.dumps(dict(
    name='MidiCloud' + ('' if KS == 25 else ' (knobs r=%d)' % KS), id='midicloud' + ('' if KS == 25 else '_ks%d' % KS),
    storageKey='midicloud_layout_v1' if KS == 25 else 'midicloud_ks%d_layout_v1' % KS,
    viewStorageKey='midicloud_layout_view_v1' if KS == 25 else 'midicloud_ks%d_layout_view_v1' % KS,
    canvas=dict(w=W, h=H), knob=dict(labelTopOffset=0, labelBlockH=20), panels=panels, elements=els), indent=1) + ";\n"
SUF = '' if KS == 25 else '_ks%d' % KS
open('midicloud%s.js' % SUF, 'w').write(js)
open('midicloud_layout%s.json' % SUF, 'w').write(json.dumps(els, indent=2) + '\n')   # the same file "Save to file" writes: load it with "Load from file"
print(len(els), "elements; row 2 at y=%d, row 3 at y=%d, window bottom of the last panel %d" % (r2_y, r3_y, r3_y - 6 + panel_h))
