#!/usr/bin/env python3
"""Makes projects/index.js, the list of projects that the start page of ReaLayout shows (28 Nov 2026).

A browser page cannot list folders by itself, so this script does it: run it again after adding, moving or renaming a project file.
    python3 make_index.py
It looks at every projects/**/*.js (except index.js) that sets window.REALAYOUT_PROJECT and reads its name, id and canvas size.
The tool of a project is the folder it is in (projects/MidiCloud/...); a project directly in projects/ is filed under the first
word of its name (ReaATS Analysis -> ReaATS). Open a project with index.html?project=<path without .js>, e.g. MidiCloud/midicloud_ks22.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, 'projects')
found = []
for root, dirs, files in os.walk(PROJ):
    dirs.sort()
    for f in sorted(files):
        if not f.endswith('.js') or (root == PROJ and f == 'index.js'):
            continue
        path = os.path.join(root, f)
        try:
            text = open(path, encoding='utf-8').read()
        except Exception:
            continue
        if 'REALAYOUT_PROJECT' not in text:
            continue
        body = text[text.index('REALAYOUT_PROJECT'):]
        def grab(key):
            m = re.search(r'["\']?%s["\']?\s*:\s*["\']([^"\']+)["\']' % key, body)
            return m.group(1) if m else None
        c = re.search(r'["\']?canvas["\']?\s*:\s*\{\s*["\']?w["\']?\s*:\s*(\d+)\s*,\s*["\']?h["\']?\s*:\s*(\d+)', body)
        rel = os.path.relpath(path, PROJ)[:-3].replace(os.sep, '/')
        folder = os.path.dirname(rel)
        name = grab('name') or os.path.basename(rel)
        tool = folder if folder else (name.split()[0] if name else rel)
        found.append(dict(tool=tool, name=name, id=grab('id') or os.path.basename(rel), path=rel,
                          canvas=dict(w=int(c.group(1)), h=int(c.group(2))) if c else None))
tools = {}
for p in found:
    tools.setdefault(p['tool'], []).append(p)
index = [dict(tool=t, projects=sorted(ps, key=lambda p: p['path'].lower())) for t, ps in sorted(tools.items(), key=lambda kv: kv[0].lower())]
head = "// Made by make_index.py: the projects that the start page of ReaLayout lists. Run it again after adding or moving a project file.\n"
open(os.path.join(PROJ, 'index.js'), 'w', encoding='utf-8').write(head + 'window.REALAYOUT_INDEX = ' + json.dumps(index, indent=1) + ';\n')
print('%d projects in %d tools -> projects/index.js' % (len(found), len(index)))
for t in index:
    print(' ', t['tool'] + ':', ', '.join(p['path'] for p in t['projects']))
