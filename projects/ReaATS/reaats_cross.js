// ReaATS CROSS page project for ReaLayout. Made by ReaATS/tools/make_cross_project.py from the layout that the page reads (lib/cross_layout.lua).
// 1100 x 640, the page starts 40 px from the top. Open with index.html?project=reaats_cross
// Ids: btn_* buttons, txt_* texts, lane_a / lane_b the lanes (both take the x and width of lane_a), ruler, sl_time / sl_freq sliders.
// What is left out uses the page's built-in place.
window.REALAYOUT_PROJECT = {
  name: 'ReaATS CROSS',
  id: 'reaats_cross',
  storageKey: 'reaats_cross_layout_v11',
  viewStorageKey: 'reaats_cross_layout_view_v11',
  canvas: { w: 1100, h: 640 },
  knob: { labelTopOffset: 0, labelBlockH: 20 },
  panels: [
    {id:'cross', label:'CROSS PAGE', x:0, y:40, w:1100, h:600},
  ],
  elements: [
  {panel:'cross', state:'*', id:'txt_title', label:'CROSS synthesis.', shape:'box', x:490, y:24, w:200, h:22},
  {panel:'cross', state:'*', id:'btn_back', label:'EDITOR', shape:'box', x:970, y:24, w:90, h:24},
  {panel:'cross', state:'*', id:'btn_load_a', label:'LOAD A', shape:'box', x:38, y:72, w:110, h:24},
  {panel:'cross', state:'*', id:'btn_edit_a', label:'EDIT A', shape:'box', x:156, y:72, w:112, h:24},
  {panel:'cross', state:'*', id:'btn_use_a', label:'EDITOR\'S SOUND', shape:'box', x:940, y:72, w:120, h:24},
  {panel:'cross', state:'*', id:'lane_a', label:'Lane A (time across)', shape:'box', x:38, y:110, w:1020, h:156},
  {panel:'cross', state:'*', id:'btn_load_b', label:'LOAD B', shape:'box', x:36, y:458, w:110, h:24},
  {panel:'cross', state:'*', id:'btn_edit_b', label:'EDIT B', shape:'box', x:154, y:458, w:110, h:24},
  {panel:'cross', state:'*', id:'btn_use_b', label:'EDITOR\'S SOUND', shape:'box', x:940, y:460, w:120, h:24},
  {panel:'cross', state:'*', id:'lane_b', label:'Lane B (time across)', shape:'box', x:38, y:290, w:1020, h:156},
  {panel:'cross', state:'*', id:'ruler', label:'Ruler', shape:'box', x:38, y:270, w:1020, h:16},
  {panel:'cross', state:'*', id:'sl_time', label:'Time tolerance (slider)', shape:'box', x:412, y:460, w:300, h:10},
  {panel:'cross', state:'*', id:'sl_freq', label:'Frequency tolerance (slider)', shape:'box', x:412, y:478, w:300, h:10},
  {panel:'cross', state:'*', id:'txt_threads', label:'Thread count (text)', shape:'box', x:578, y:496, w:300, h:10},
  {panel:'cross', state:'*', id:'btn_make', label:'GENERATE', shape:'box', x:40, y:578, w:190, h:32},
  {panel:'cross', state:'*', id:'txt_message', label:'Message', shape:'box', x:380, y:588, w:592, h:10},
  {panel:'cross', state:'*', id:'scale_hz_a', label:'Hz (lane A)', shape:'box', x:20, y:110, w:16, h:153},
  {panel:'cross', state:'*', id:'scale_hz_b', label:'Hz (lane B)', shape:'box', x:20, y:290, w:16, h:153},
  {panel:'cross', state:'*', id:'btn_audition', label:'AUDITION', shape:'box', x:240, y:578, w:120, h:32},
  {panel:'cross', state:'*', id:'dd_curve', label:'Curve (menu)', shape:'box', x:412, y:496, w:150, h:22},
  ]
};
