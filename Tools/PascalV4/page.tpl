<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="dark"><meta name="theme-color" content="#0b111a">
<title>Pascal Polytope V4 · ACV phases</title>
<style>/*STYLE*/</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="i-help" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M9.3 9a2.8 2.8 0 1 1 4.1 2.4c-1.3.8-1.4 1.1-1.4 2.1M12 17v.1"/></symbol>
<symbol id="i-expand" viewBox="0 0 24 24"><path d="M4 9V4h5m6 0h5v5M4 15v5h5m6 0h5v-5"/></symbol>
<symbol id="i-close" viewBox="0 0 24 24"><path d="M6 6l12 12M6 18 18 6"/></symbol>
<symbol id="i-reset" viewBox="0 0 24 24"><path d="M4 11a8 8 0 1 1 2.25 6.5M4 5v6h6"/></symbol>
<symbol id="i-minus" viewBox="0 0 24 24"><path d="M5 12h14"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M5 12h14M12 5v14"/></symbol>
<symbol id="i-front" viewBox="0 0 24 24"><path d="M12 2.5 21 7v10l-9 4.5L3 17V7ZM3 7l9 4.5L21 7M12 11.5v10"/></symbol>
<symbol id="i-right" viewBox="0 0 24 24"><path d="M5 12h14m-6-6 6 6-6 6"/></symbol>
<symbol id="i-back" viewBox="0 0 24 24"><path d="M19 12H5m6-6-6 6 6 6"/></symbol>
<symbol id="i-next" viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></symbol>
<symbol id="i-prev" viewBox="0 0 24 24"><path d="m15 6-6 6 6 6"/></symbol>
<symbol id="i-dot" viewBox="0 0 24 24"><circle cx="12" cy="12" r="2" fill="currentColor"/></symbol>
<symbol id="i-line" viewBox="0 0 24 24"><path d="M6 19 18 5"/></symbol>
<symbol id="i-tri" viewBox="0 0 24 24"><path d="m12 4 9 16H3Z"/></symbol>
<symbol id="i-tet" viewBox="0 0 24 24"><path d="m11 2.7 11 14L7 21 2 14Zm0 0L7 21M2 14l20 2.7"/></symbol>
<symbol id="i-pent" viewBox="0 0 24 24"><path d="m12 2 10 7-4 12H6L2 9Zm0 0 6 19L2 9h20L6 21Z" stroke-width="1.25"/></symbol>
</defs></svg>
<header>
 <div class="brand"><svg viewBox="0 0 44 42" width="40" height="40" aria-hidden="true">
 <path d="M24 7 41 16 24 33Z" fill="#ed695b"/><path d="M14 5 34 15 14 36Z" fill="#4a92e7" stroke="#0d141e" stroke-width="2"/><path d="M3 3 26 15 3 39Z" fill="#39b982" stroke="#0d141e" stroke-width="2"/><path d="M5 7 22 15 5 33Z" fill="#9cf9d5" opacity=".34"/></svg>
 <h1>Pascal Polytope</h1><span class="version">V4</span></div>
 <div class="headright"><span class="origin"><b>ACV(1)</b><span></span>Root phase <strong>1</strong></span>
 <button id="help"><svg><use href="#i-help"/></svg>Guide</button></div>
</header>
<nav class="bar" aria-label="Polytope parameters">
 <div class="dimctrl"><span class="over">Dimension</span><div id="dimSteps" class="seg" role="group" aria-label="Dimension"></div></div>
 <div class="budgetctrl"><label for="budget">V-budget</label><input id="budget" type="range" min="0" max="48" step="1" value="8"><output id="budgetLabel" for="budget">8</output></div>
 <div class="precisionctrl"><label for="precision">Phase precision</label><div class="pick"><select id="precision" aria-label="Phase precision k"></select></div><span id="qLabel"></span></div>
</nav>
<main>
 <section class="view" id="view" aria-label="Interactive polytope">
   <div id="stage">
    <canvas id="canvas" tabindex="0" aria-label="Rotate with the arrow keys, zoom with plus and minus, and select with left or right bracket. Press Enter to open."></canvas>
    <div id="headline"></div>
    <div class="camera">
     <button id="expand" title="Expand drawing" aria-label="Expand drawing"><svg><use href="#i-expand"/></svg></button>
     <div class="cluster">
      <button id="zoomIn" title="Zoom in (+)" aria-label="Zoom in"><svg><use href="#i-plus"/></svg></button>
      <button id="zoomOut" title="Zoom out (−)" aria-label="Zoom out"><svg><use href="#i-minus"/></svg></button>
     </div>
     <div class="cluster">
      <button id="front" title="Front view" aria-label="Front view"><svg><use href="#i-front"/></svg></button>
      <button id="reset" title="Reset view (R)" aria-label="Reset view"><svg><use href="#i-reset"/></svg></button>
     </div>
    </div>
    <div id="tip" hidden></div>
    <div id="action" hidden></div>
    <div class="legend"><div id="key"></div><span id="gesture">Drag to rotate <b>·</b> Scroll to zoom</span></div>
   </div>
   <div class="viewbar">
     <div class="opts"><label class="tick"><input type="checkbox" id="labels" checked>Phases</label>
      <label class="tick" id="guidesLabel"><input type="checkbox" id="guides" checked>Launch guides</label></div>
     <div class="pick"><select id="field" aria-label="Color field"><option value="abc">ABC colors</option><option value="gradient">Residue gradient</option></select></div>
   </div>
 </section>
 <aside>
  <div class="tabs" role="tablist" aria-label="Examine the mathematics">
   <button role="tab" data-tab="inspect" aria-controls="inspect">Inspect</button>
   <button role="tab" data-tab="cycle" aria-controls="cycle">V-cycle</button>
   <button role="tab" data-tab="pascal" aria-controls="pascal">Pascal</button>
   <button role="tab" data-tab="mass" aria-controls="mass">Mass</button>
  </div>
  <div id="panels">
   <section role="tabpanel" id="inspect"></section>
   <section role="tabpanel" id="cycle" hidden></section>
   <section role="tabpanel" id="pascal" hidden></section>
   <section role="tabpanel" id="mass" hidden></section>
  </div>
 </aside>
</main>
<dialog id="guide" aria-labelledby="guideTitle">
 <div class="between"><div class="over">Pascal Polytope · V4</div><button id="close" aria-label="Close guide"><svg><use href="#i-close"/></svg></button></div>
 <h2 id="guideTitle">How to read a phase</h2>
 <p>Each line stands for a whole V-closure. Its number is the starting position on a cycle of length 3<sup><i>k</i></sup>. Every V-step advances the position by one and the last position wraps to 1.</p>
 <div class="formula"><math display="block"><mrow><mi>V</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mn>4</mn><mi>x</mi><mo>+</mo><mn>1</mn><mo>,</mo><mspace width=".7em"/><msub><mi>L</mi><mi>k</mi></msub><mo>(</mo><mi>y</mi><mo>)</mo><mo>=</mo><mi>j</mi><mo>⇔</mo><mi>y</mi><mo>≡</mo><msup><mi>V</mi><mrow><mi>j</mi><mo>−</mo><mn>1</mn></mrow></msup><mo>(</mo><mn>1</mn><mo>)</mo><mspace width=".4em"/><mo>(</mo><mi mathvariant="normal">mod</mi><mspace width=".3em"/><msup><mn>3</mn><mi>k</mi></msup><mo>)</mo></mrow></math></div>
 <div id="guideWheel"></div>
 <p>For example, 5 has phase 2. Both are 2 modulo 3. Modulo 9, the residue of 5 is 5 while its phase is still 2. The <b>V-cycle</b> tab converts between the two at your chosen precision.</p>
 <h3>One level at a time</h3>
 <p>Each top-level tope starts at 1. An allowed X-step on its V-line starts a child one dimension lower. The child’s color and phase come from the <em>output</em> of X. The letters on the launch list give the operation used.</p>
 <div class="formula laws"><div class="C">C &nbsp; x ≡ 1 &nbsp; → &nbsp; (4x − 1) / 3</div><div class="A">A &nbsp; x ≡ 2 &nbsp; → &nbsp; (2x − 1) / 3</div><div class="B">B &nbsp; x ≡ 0 &nbsp; → &nbsp; no launch</div></div>
 <p>All three tests are modulo 3. A phase at precision <i>k</i> determines the V-line at that precision. To compute a child phase at the same precision, division by three needs one more trit. The explorer uses the exact integer at each launch.</p>
 <p>Choose an object or its table row, then use <b>Open</b> to see its contents. The return arrow moves up one level. A triangle opens into lines. A tetrahedron opens into triangles. The four-dimensional pentatope is shown as a family of solid tetrahedra.</p>
 <h3>Scale and scope</h3>
 <p>The V-budget is shared along each address. After <i>t</i> V-steps, a child has <i>N</i> − <i>t</i> left. The drawing separates launches for clarity. Shapes indicate dimension, and size suggests the available budget. Even a launch at the last step has a visible symbol. When labels would collide, zoom in or use the complete list in Inspect. The arithmetic inspector gives the exact multiplier height.</p>
 <p>The initial C(1) = 1 branch is visible as a formal copy. The Mass tab counts equal positive odd lifts once and keeps the formal-address calculation separate. It always refers to the top-level tope or its chosen diagonal.</p>
 <p class="muted">Drag to orbit, Shift-drag to pan and pinch or scroll to zoom. With the drawing focused, use [ and ] to select, Enter to open, Backspace to return and R to reset.</p>
</dialog>
<script>/*THREE*/</script>
<script>
'use strict';
/*V3*/
/*PHASE*/
/*SCENE*/
/*APP*/
</script>
</body></html>
