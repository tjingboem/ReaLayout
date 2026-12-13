#!/usr/bin/env python3
"""Makes mpecreator_settings_v4.json: his Settings layout (mpecreator_settings_layout_3.json, 14:43 on 16 Dec 2026) sorted into sections.

His widgets, sizes and texts stay; only the places change. Sections: General and Freehand / Points, one column, 360 px wide like the main page; one separator (to copy and paste); no status line on this page.
Connect notes has no setting of its own on this page (its settings are on the main page), so there is no section for it.
The button 'Back to the default box' stays (it is in his layout). Kept sub-headers: 'Keys for the mouse gestures' and 'Position of the overlay on the piano roll'; the others are gone.
Run:  python3 make_settings_v4.py
"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = {e['id']: e for e in json.load(open('mpecreator_settings_layout_3.json'))}
out = []
def put(id_, x, y, w=None, h=None):
    e = dict(src[id_]); e['x'], e['y'] = x, y
    if w: e['w'] = w
    if h: e['h'] = h
    out.append(e); return e
def header(id_, text, x, y, w):
    out.append(dict(panel='window', state='*', id=id_, label=text, shape='text', x=x, y=y, w=w, h=13))
def slider(id_, x, y):
    s = put('sld_' + id_, x, y)
    if 'lbl_' + id_ in src: put('lbl_' + id_, x + s['w'] + 4, y + 3)
def check(id_, x, y):
    put('chk_' + id_, x, y); put('lbl_' + id_, x + 23, y + 3)
put('titlebar', 0, 0, 360); put('btn_settings', 10, 30)
L = 10
def sep(id_, y):
    out.append(dict(panel='window', state='*', id=id_, label='Separator', shape='box', x=8, y=y, w=344, h=1))
header('hdr_general', 'General', L, 58, 52)
# ---- General ----
put('hdr_keys', L, 82)
xs = [10, 82, 152, 232]
for i, x in enumerate(xs, 1):
    put('rad_mod%d' % i, x, 100); put('lbl_mod%d' % i, x + 23, 103)
slider('fkey', L, 124)
slider('range', L, 152)
check('tick', L, 178)
check('keep_ch', L, 202)
check('members', L, 226)
slider('lift', L, 252)
put('hdr_overlay', L, 282)
slider('xoff', L, 300)
slider('yoff', L, 324)
put('btn_default_box', L, 352)
sep('sep_1', 384)
# ---- Freehand / Points ----
header('hdr_freehand', 'Freehand / Points', L, 394, 110)
slider('smooth_btn', L, 418)
slider('snap_dist', L, 444)
check('limit', L, 470)
check('release_line', L, 494)
check('hold', L, 518)
slider('release_time', L, 542)
json.dump(out, open('mpecreator_settings_v4.json', 'w'), indent=2)
ids = [e['id'] for e in out]
gone = sorted(set(src) - set(ids))
print(len(out), 'elements; left out:', gone)
xsx = [e for e in out if e['id'] != 'titlebar']
bad = [(a['id'], b['id']) for i, a in enumerate(xsx) for b in xsx[i+1:] if a['x'] < b['x']+b['w'] and b['x'] < a['x']+a['w'] and a['y'] < b['y']+b['h'] and b['y'] < a['y']+a['h']]
print('overlaps:', bad, '; max right', max(e['x'] + e['w'] for e in xsx))
