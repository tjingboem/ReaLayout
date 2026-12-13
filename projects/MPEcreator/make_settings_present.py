#!/usr/bin/env python3
"""Makes mpecreator_settings.js (the starting state of the Settings project in ReaLayout) from mpecreator_settings_layout7.json,
which is exactly what the Settings page of MPEcreator.lua draws now (13 Dec 2026). Storage key v3, so a layout saved in the browser
earlier does not hide it. Open index.html?project=MPEcreator/mpecreator_settings  Run: python3 make_settings_present.py
"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
els = json.load(open('mpecreator_settings_layout7.json'))
W = next(e['w'] for e in els if e['id'] == 'titlebar')          # the same width as the main page (360)
H = max(e['y'] + e['h'] for e in els) + 12          # as the window of the script: the lowest widget (release time slider) + 12
lines = ["// MPEcreator Settings page project for ReaLayout. Made by make_settings_present.py (13 Dec 2026) from mpecreator_settings_layout7.json = the Settings page as the script draws it now.",
 "// canvas as wide as the main page (360), as high as the page. Sometimes hidden in the script: sld_fkey (only when the F-key is chosen), sld_release_time (only when 'Back to neutral' is on).",
 "window.REALAYOUT_PROJECT = {", "  name: 'MPEcreator Settings',", "  id: 'mpecreator_settings',", "  storageKey: 'mpecreator_settings_layout_v7',", "  viewStorageKey: 'mpecreator_settings_layout_view_v7',",
 "  canvas: { w: %d, h: %d }," % (W, H), "  knob: { labelTopOffset: 0, labelBlockH: 20 },", "  panels: [", "    {id:'window', label:'SETTINGS PAGE', x:0, y:0, w:%d, h:%d}," % (W, H), "  ],", "  elements: ["]
for e in els: lines.append("  " + json.dumps(e) + ",")
lines += ["  ],", "};"]
open('mpecreator_settings.js', 'w').write("\n".join(lines) + "\n")
print(len(els), "elements")
