#!/usr/bin/env python3
"""Makes mpecreator_freehand_v2.json, mpecreator_connect_v2.json and mpecreator.js from his saved layout (mpecreator_layout_5.json, 13:06 on 16 Dec 2026)
and the main page as built in MPEcreator.lua: the five shapes are five buttons (shape1..shape5, 44 x 30, 48 px apart, from the place of the first
checkbox) instead of five checkboxes with texts; the seed texts have the corrected wording; the window outlines are left out. Everything else stays where he put it.
Run:  python3 make_v2.py
"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open('mpecreator_layout_5.json'))
FIX = {"which note connect to which note": "which note connects to which note", "which note get no connection": "which notes get no connection"}
els = []
base = None
for e in src:
    if e['id'] == 'chk_shape1': base = e
for e in src:
    if e['id'].startswith('chk_shape') or e['id'].startswith('lbl_shape'): continue
    if e['id'] == 'window' or e['label'].startswith('Window ('): continue
    e = dict(e)
    for k in 'xywh': e[k] = round(e[k])
    if e['shape'] == 'text' and e['label'] in FIX: e['label'] = FIX[e['label']]
    if e['id'] == 'dedup_1': e['id'] = 'sep_2c'
    if e['id'] == 'dedup_2': e['id'] = 'status_c'
    els.append(e)
names = ['Straight', 'Slow start', 'Slow end', 'S-curve', 'Reverse S']
for i, n in enumerate(names):
    els.append(dict(panel='window', state='connect', id='shape%d' % (i + 1), label='%s (shape button, draws its curve)' % n, shape='box',
                    x=base['x'] + 48 * i, y=base['y'], w=44, h=30))
json.dump(els, open('mpecreator_v2.json', 'w'), indent=2)
def only(*states): return [e for e in els if e['state'] in states]
json.dump(only('*', 'freehand'), open('mpecreator_freehand_v2.json', 'w'), indent=2)
json.dump(only('*', 'connect'), open('mpecreator_connect_v2.json', 'w'), indent=2)
js = open('mpecreator.js').read()
head = js[:js.index('  elements: [')]
lines = [head + '  elements: [']
for e in els: lines.append('  ' + json.dumps(e) + ',')
lines += ['  ],', '};']
head = head.replace('Made by make_mpecreator_project.py (16 Dec 2026) from the layout code of MPEcreator.lua and the ImGui defaults.', 'Made by make_v2.py (16 Dec 2026) from his layout mpecreator_layout_5.json and the main page as built in MPEcreator.lua.')
lines[0] = head + '  elements: ['
open('mpecreator.js', 'w').write('\n'.join(lines) + '\n')
print(len(els), 'elements:', len(only('*', 'freehand')), 'freehand,', len(only('*', 'connect')), 'connect')
