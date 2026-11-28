# ReaLayout

A single-page layout editor for plugin and tool UIs. Drag, resize and rename
boxes, knobs and text labels on a canvas that uses the real pixel coordinates
of the plugin window, then export the positions to translate into code.

Open `index.html` in a browser (works straight from disk, no server needed).
`index.html?project=name` loads `projects/name.js`; the default is `reasamp`.

## Using it

- Drag to move, green handle to resize, double-click a label to rename.
- Shift+click adds to a multi-selection, Alt+click cycles through overlapping elements.
- Ctrl+click and hold shows a crosshair with its x,y in plugin pixels.
- Each panel that has states (an Action type, a mode) gets its own button group; elements with state `*` show in all of them.
- The bar at the top says which layout you are working on: the project, its project file, and the layout file you last loaded or saved (or "the starting layout of this project"), with a mark while there are changes that are not in a file yet (also in the browser tab's title). **Save to file** offers the loaded file's name with its number counted up (`..._3.json` becomes `..._4.json`), so the file you started from is not overwritten.
- **Save to file** / **Load from file** write and read the layout as JSON; **Export as text** gives the coordinate list.
- The working layout is also kept in the browser's localStorage, but save to file for anything you care about.

## Adding a project

Copy `projects/reasamp.js`, change the canvas size, panels (with optional
`states`), knob label geometry and `elements`. Each element is
`{panel, state, id, label, shape: 'box'|'knob'|'text', x, y, w, h}`.

`projects/reasamp_layout_2026-09-30.json` is a saved ReaSamp layout for reference.

`projects/reaats.js` describes the ReaATS editor window (default size 1100 x 640, states: no file, one file, channel set). Open `index.html?project=reaats`. ReaATS does not read the saved layout yet: it is a drawing board for now.

`projects/reaats_analysis.js` describes the ReaATS Analysis page only (no states), made by `ReaATS/tools/dump_analysis_layout.lua` from the real page. Open `index.html?project=reaats_analysis`, or load `projects/reaats_analysis_layout.json` with "Load from file".

`projects/midicloud.js` describes the MidiCloud window (JSFX, default 900 x 600; top row with states As Is / At Will / Blue mode, the note view with an example selection, Row 1 buttons and snapshots, Playhead Position, Playback, Cloud, Pattern Shaper). It is made by `projects/make_midicloud_project.py`, which repeats the layout calculations of MidiCloud's `@gfx` (a JSFX cannot be dumped from a running window as ReaATS can); text widths are estimates. Open `index.html?project=midicloud`; `projects/midicloud_layout.json` is the same layout as a file for "Load from file". MidiCloud does not read a saved layout: it is a drawing board, and moving things means changing the `@gfx` code by hand from the exported positions. Widths that follow the window (the note view, the Pattern Shaper panel) are drawn for 900 px.

