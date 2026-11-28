# ReaLayout

A single-page layout editor for plugin and tool UIs. Drag, resize and rename
boxes, knobs and text labels on a canvas that uses the real pixel coordinates
of the plugin window, then export the positions to translate into code.

Open `index.html` in a browser (works straight from disk, no server needed).
With no `?project=` in the address the start page lists the projects, grouped by tool (one folder per tool: `projects/<Tool>/`); click one to open it. `index.html?project=<path>` opens a project directly: it loads `projects/<path>.js` (`?project=MidiCloud/midicloud_ks22`, `?project=reasamp`). The list is `projects/index.js`, made by `python3 make_index.py` (a web page cannot read folders): run it again after adding or moving a project file. A blank project for another tool: the "New project" form on the start page makes the file text (name, tool, window size); save it as `projects/<Tool>/<name>.js` and run `make_index.py`. Inside a project the bar at the top has a link back to the start page.

## Using it

- Drag to move, green handle to resize, double-click a label to rename.
- Shift+click adds to a multi-selection, Alt+click cycles through overlapping elements.
- Ctrl+click and hold shows a crosshair with its x,y in plugin pixels.
- Each panel that has states (an Action type, a mode) gets its own button group; elements with state `*` show in all of them.
- The bar at the top says which layout you are working on: the project, its project file, and the layout file you last loaded or saved (or "the starting layout of this project"), with a mark while there are changes that are not in a file yet (also in the browser tab's title). **Save to file** offers the loaded file's name with its number counted up (`..._3.json` becomes `..._4.json`), so the file you started from is not overwritten.
- **Save to file** / **Load from file** write and read the layout as JSON; **Export as text** gives the coordinate list.
- The working layout is also kept in the browser's localStorage, but save to file for anything you care about.

## One folder per tool (his rule, 28 Nov 2026)

Every project file, saved layout (.json) and generator of a tool lives in its own folder, `projects/<Tool>/` (`MidiCloud`, `ReaATS`, `ReaSamp`), and so will every layout of every script from now on. Nothing but `index.js` (the list) stays directly in `projects/`.

## Adding a project

Copy `projects/ReaSamp/reasamp.js`, change the canvas size, panels (with optional
`states`), knob label geometry and `elements`. Each element is
`{panel, state, id, label, shape: 'box'|'knob'|'text', x, y, w, h}`.

`projects/ReaSamp/reasamp_layout_2026-09-30.json` is a saved ReaSamp layout for reference.

`projects/ReaATS/reaats.js` describes the ReaATS editor window (default size 1100 x 640, states: no file, one file, channel set). Open `index.html?project=ReaATS/reaats`. ReaATS does not read the saved layout yet: it is a drawing board for now.

`projects/ReaATS/reaats_analysis.js` describes the ReaATS Analysis page only (no states), made by `ReaATS/tools/dump_analysis_layout.lua` from the real page. Open `index.html?project=ReaATS/reaats_analysis`, or load `projects/ReaATS/reaats_analysis_layout.json` with "Load from file".

The MidiCloud files (MidiCloud is a JSFX, default window 900 x 600) are in the folder `projects/MidiCloud/`: `midicloud.js` (knob radius 25) and `midicloud_ks22.js`, `_ks20.js`, `_ks18.js` (smaller knobs), each with a `midicloud_layout*.json` of the same layout for "Load from file", plus the layouts you saved (`midicloud_layout2.json`, `_ks18_1/2`, `_ks22_1/2/3`). They are made by `projects/MidiCloud/make_midicloud_project.py`, which repeats the layout calculations of MidiCloud's `@gfx` (a JSFX cannot be dumped from a running window as ReaATS can); text widths are estimates. Open `index.html?project=MidiCloud/midicloud_ks22` (a project in a sub-folder is named with the folder: `?project=<folder>/<file without .js>`). The buttons and states you see belong to the PROJECT you opened, not to the layout file: a MidiCloud file loaded into the default project (no `?project=` in the address, which is ReaSamp) shows ReaSamp's buttons. MidiCloud does not read a saved layout: it is a drawing board, and moving things means changing the `@gfx` code by hand from the exported positions. Widths that follow the window (the note view, the Pattern Shaper panel) are drawn for 900 px.

