// MidiCloud project for ReaLayout, made by make_midicloud_project.py from MidiCloud.jsfx (27 Nov 2026). Do not edit by hand: change the
// script, or move things in the editor and use "Save to file". Default window 900 x 600. Text widths are estimates (see the script).
// The top row has two states: As Is / MPE and At Will (the Seed and channel sliders appear). The Filter dropdown is right of the Playback panel and always there.
// The selection frame in the note view is an EXAMPLE: the count, BPM and mode square follow the selection, not the view.
// Open with index.html?project=midicloud
window.REALAYOUT_PROJECT = {
 "name": "MidiCloud (knobs r=18)",
 "id": "midicloud_ks18",
 "storageKey": "midicloud_ks18_layout_v1",
 "viewStorageKey": "midicloud_ks18_layout_view_v1",
 "canvas": {
  "w": 900,
  "h": 600
 },
 "knob": {
  "labelTopOffset": 0,
  "labelBlockH": 20
 },
 "panels": [
  {
   "id": "top",
   "label": "TOP ROW",
   "x": 0,
   "y": 0,
   "w": 900,
   "h": 50,
   "states": [
    {
     "id": "normal",
     "label": "As Is / MPE"
    },
    {
     "id": "atwill",
     "label": "At Will"
    }
   ],
   "defaultState": "normal"
  },
  {
   "id": "buffer",
   "label": "NOTE VIEW",
   "x": 10,
   "y": 50,
   "w": 880,
   "h": 256
  },
  {
   "id": "row1",
   "label": "ROW 1",
   "x": 25,
   "y": 314,
   "w": 865,
   "h": 37
  },
  {
   "id": "playhead",
   "label": "PLAYHEAD POSITION",
   "x": 25,
   "y": 363,
   "w": 284,
   "h": 84
  },
  {
   "id": "playback",
   "label": "PLAYBACK",
   "x": 319,
   "y": 363,
   "w": 480,
   "h": 84
  },
  {
   "id": "cloud",
   "label": "CLOUD",
   "x": 25,
   "y": 463,
   "w": 555,
   "h": 84
  },
  {
   "id": "shaper",
   "label": "PATTERN SHAPER",
   "x": 590,
   "y": 463,
   "w": 300,
   "h": 84
  }
 ],
 "elements": [
  {
   "panel": "top",
   "state": "*",
   "id": "logo",
   "label": "MidiCloud (logo)",
   "shape": "text",
   "x": 10,
   "y": 10,
   "w": 119,
   "h": 30
  },
  {
   "panel": "top",
   "state": "*",
   "id": "credit",
   "label": "tjingboem productions",
   "shape": "text",
   "x": 137,
   "y": 28,
   "w": 77,
   "h": 12
  },
  {
   "panel": "top",
   "state": "*",
   "id": "btn_view",
   "label": "Velocity (dropdown)",
   "shape": "box",
   "x": 386,
   "y": 30,
   "w": 69,
   "h": 18
  },
  {
   "panel": "top",
   "state": "*",
   "id": "btn_chout",
   "label": "Midi Channel Output button (AS IS / MPE / AT WILL)",
   "shape": "box",
   "x": 855,
   "y": 30,
   "w": 35,
   "h": 18
  },
  {
   "panel": "top",
   "state": "*",
   "id": "txt_chout",
   "label": "Midi Channel Output:",
   "shape": "text",
   "x": 755,
   "y": 32,
   "w": 100,
   "h": 14
  },
  {
   "panel": "top",
   "state": "atwill",
   "id": "aw_ch_label",
   "label": "Channel",
   "shape": "text",
   "x": 584,
   "y": 30,
   "w": 30,
   "h": 16
  },
  {
   "panel": "top",
   "state": "atwill",
   "id": "aw_ch_track",
   "label": "channel range slider",
   "shape": "box",
   "x": 620,
   "y": 32,
   "w": 88,
   "h": 12
  },
  {
   "panel": "top",
   "state": "atwill",
   "id": "aw_ch_value",
   "label": "6-16",
   "shape": "text",
   "x": 714,
   "y": 32,
   "w": 19,
   "h": 14
  },
  {
   "panel": "top",
   "state": "atwill",
   "id": "aw_seed_label",
   "label": "Seed",
   "shape": "text",
   "x": 592,
   "y": 12,
   "w": 23,
   "h": 14
  },
  {
   "panel": "top",
   "state": "atwill",
   "id": "aw_seed_track",
   "label": "seed slider",
   "shape": "box",
   "x": 620,
   "y": 14,
   "w": 88,
   "h": 12
  },
  {
   "panel": "top",
   "state": "atwill",
   "id": "aw_seed_value",
   "label": "Time",
   "shape": "text",
   "x": 714,
   "y": 12,
   "w": 22,
   "h": 14
  },
  {
   "panel": "buffer",
   "state": "*",
   "id": "buffer",
   "label": "Note view (the buffer)",
   "shape": "box",
   "x": 10,
   "y": 50,
   "w": 880,
   "h": 256
  },
  {
   "panel": "buffer",
   "state": "*",
   "id": "sel_frame",
   "label": "Selection (example)",
   "shape": "box",
   "x": 235,
   "y": 50,
   "w": 340,
   "h": 256
  },
  {
   "panel": "buffer",
   "state": "*",
   "id": "sel_count",
   "label": "160 notes",
   "shape": "text",
   "x": 529,
   "y": 54,
   "w": 42,
   "h": 14
  },
  {
   "panel": "buffer",
   "state": "*",
   "id": "sel_bpm",
   "label": "80.0 BPM",
   "shape": "text",
   "x": 529,
   "y": 288,
   "w": 42,
   "h": 14
  },
  {
   "panel": "buffer",
   "state": "*",
   "id": "sel_mode_sq",
   "label": "mode square (click: yellow, red, green, blue)",
   "shape": "box",
   "x": 239,
   "y": 288,
   "w": 14,
   "h": 14
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "btn_freeze",
   "label": "FREEZE: OFF",
   "shape": "box",
   "x": 16,
   "y": 318,
   "w": 85,
   "h": 25
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "btn_clear",
   "label": "CLEAR",
   "shape": "box",
   "x": 108,
   "y": 318,
   "w": 85,
   "h": 25
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "btn_panic",
   "label": "PANIC",
   "shape": "box",
   "x": 226,
   "y": 318,
   "w": 85,
   "h": 25
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_panel",
   "label": "Snapshots (panel)",
   "shape": "box",
   "x": 346,
   "y": 314,
   "w": 544,
   "h": 46
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_1",
   "label": "1",
   "shape": "box",
   "x": 354,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_2",
   "label": "2",
   "shape": "box",
   "x": 387,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_3",
   "label": "3",
   "shape": "box",
   "x": 420,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_4",
   "label": "4",
   "shape": "box",
   "x": 453,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_5",
   "label": "5",
   "shape": "box",
   "x": 486,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_6",
   "label": "6",
   "shape": "box",
   "x": 519,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_7",
   "label": "7",
   "shape": "box",
   "x": 552,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_8",
   "label": "8",
   "shape": "box",
   "x": 585,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_9",
   "label": "9",
   "shape": "box",
   "x": 618,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_10",
   "label": "10",
   "shape": "box",
   "x": 651,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_11",
   "label": "11",
   "shape": "box",
   "x": 684,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_12",
   "label": "12",
   "shape": "box",
   "x": 717,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_13",
   "label": "13",
   "shape": "box",
   "x": 750,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_14",
   "label": "14",
   "shape": "box",
   "x": 783,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_15",
   "label": "15",
   "shape": "box",
   "x": 816,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "row1",
   "state": "*",
   "id": "snap_16",
   "label": "16",
   "shape": "box",
   "x": 849,
   "y": 320,
   "w": 30,
   "h": 22
  },
  {
   "panel": "playhead",
   "state": "*",
   "id": "ttl_playhead",
   "label": "Playhead Position",
   "shape": "text",
   "x": 31,
   "y": 366,
   "w": 84,
   "h": 14
  },
  {
   "panel": "playhead",
   "state": "*",
   "id": "btn_marker",
   "label": "start marker: FREE / LEFT / PER KEY",
   "shape": "box",
   "x": 35,
   "y": 394,
   "w": 66,
   "h": 22
  },
  {
   "panel": "playhead",
   "state": "*",
   "id": "knob_offset",
   "label": "Offset",
   "shape": "knob",
   "x": 113,
   "y": 387,
   "w": 36,
   "h": 36
  },
  {
   "panel": "playhead",
   "state": "*",
   "id": "knob_addlfo",
   "label": "Add LFO",
   "shape": "knob",
   "x": 188,
   "y": 387,
   "w": 36,
   "h": 36
  },
  {
   "panel": "playhead",
   "state": "*",
   "id": "btn_scrape",
   "label": "SCRAPE / JUMP",
   "shape": "box",
   "x": 236,
   "y": 394,
   "w": 63,
   "h": 22
  },
  {
   "panel": "playback",
   "state": "*",
   "id": "btn_filter",
   "label": "Pitch (Filter dropdown, grey unless blue mode)",
   "shape": "box",
   "x": 808,
   "y": 396,
   "w": 76,
   "h": 20
  },
  {
   "panel": "playback",
   "state": "*",
   "id": "ttl_playback",
   "label": "Playback",
   "shape": "text",
   "x": 325,
   "y": 366,
   "w": 43,
   "h": 14
  },
  {
   "panel": "playback",
   "state": "*",
   "id": "knob_speed",
   "label": "Speed",
   "shape": "knob",
   "x": 344,
   "y": 387,
   "w": 36,
   "h": 36
  },
  {
   "panel": "playback",
   "state": "*",
   "id": "knob_pitchkey",
   "label": "PitchKey",
   "shape": "knob",
   "x": 419,
   "y": 387,
   "w": 36,
   "h": 36
  },
  {
   "panel": "playback",
   "state": "*",
   "id": "knob_reach",
   "label": "Reach",
   "shape": "knob",
   "x": 494,
   "y": 387,
   "w": 36,
   "h": 36
  },
  {
   "panel": "playback",
   "state": "*",
   "id": "knob_notedur",
   "label": "NoteDur",
   "shape": "knob",
   "x": 569,
   "y": 387,
   "w": 36,
   "h": 36
  },
  {
   "panel": "playback",
   "state": "*",
   "id": "knob_maxdur",
   "label": "MaxDur",
   "shape": "knob",
   "x": 644,
   "y": 387,
   "w": 36,
   "h": 36
  },
  {
   "panel": "playback",
   "state": "*",
   "id": "knob_rests",
   "label": "Rests",
   "shape": "knob",
   "x": 719,
   "y": 387,
   "w": 36,
   "h": 36
  },
  {
   "panel": "cloud",
   "state": "*",
   "id": "ttl_cloud",
   "label": "Cloud",
   "shape": "text",
   "x": 31,
   "y": 466,
   "w": 28,
   "h": 14
  },
  {
   "panel": "cloud",
   "state": "*",
   "id": "knob_region",
   "label": "Region",
   "shape": "knob",
   "x": 50,
   "y": 487,
   "w": 36,
   "h": 36
  },
  {
   "panel": "cloud",
   "state": "*",
   "id": "knob_density",
   "label": "Density",
   "shape": "knob",
   "x": 125,
   "y": 487,
   "w": 36,
   "h": 36
  },
  {
   "panel": "cloud",
   "state": "*",
   "id": "knob_distance",
   "label": "Distance",
   "shape": "knob",
   "x": 200,
   "y": 487,
   "w": 36,
   "h": 36
  },
  {
   "panel": "cloud",
   "state": "*",
   "id": "knob_regvel",
   "label": "RegVel",
   "shape": "knob",
   "x": 275,
   "y": 487,
   "w": 36,
   "h": 36
  },
  {
   "panel": "cloud",
   "state": "*",
   "id": "knob_blend",
   "label": "Blend",
   "shape": "knob",
   "x": 350,
   "y": 487,
   "w": 36,
   "h": 36
  },
  {
   "panel": "cloud",
   "state": "*",
   "id": "knob_chordlen",
   "label": "ChordLen",
   "shape": "knob",
   "x": 425,
   "y": 487,
   "w": 36,
   "h": 36
  },
  {
   "panel": "cloud",
   "state": "*",
   "id": "knob_chordtol",
   "label": "ChordTol",
   "shape": "knob",
   "x": 500,
   "y": 487,
   "w": 36,
   "h": 36
  },
  {
   "panel": "shaper",
   "state": "*",
   "id": "ttl_shaper",
   "label": "Pattern Shaper",
   "shape": "text",
   "x": 596,
   "y": 466,
   "w": 71,
   "h": 14
  },
  {
   "panel": "shaper",
   "state": "*",
   "id": "adsr_area",
   "label": "two ADSR curves: velocity (cyan) and duration (green), drawn on top of each other",
   "shape": "box",
   "x": 598,
   "y": 483,
   "w": 284,
   "h": 50
  },
  {
   "panel": "shaper",
   "state": "*",
   "id": "btn_vel_on",
   "label": "Velocity shape ON/OFF",
   "shape": "box",
   "x": 705,
   "y": 527,
   "w": 32,
   "h": 16
  },
  {
   "panel": "shaper",
   "state": "*",
   "id": "btn_dur_on",
   "label": "Duration shape ON/OFF",
   "shape": "box",
   "x": 743,
   "y": 527,
   "w": 32,
   "h": 16
  }
 ]
};
