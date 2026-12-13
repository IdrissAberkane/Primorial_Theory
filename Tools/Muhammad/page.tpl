<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="dark"><meta name="theme-color" content="#0d131c">
<title>Muhammad Polytopes V5 · ACV Laboratory</title>
<style>/*STYLE*/
</style></head>
<body>
<header>
 <div class="brand"><svg viewBox="0 0 42 42" width="40" height="40" fill="none" aria-hidden="true"><g stroke="#74d9ce" stroke-width="1.55" stroke-linejoin="round"><path d="M5 30 18 37 36 28 5 30V13L18 5 36 10V28M5 13 36 10M18 5V37"/><path d="M5 30 18 5 36 28" stroke-opacity=".43"/></g><g fill="#88e7da"><circle cx="5" cy="30" r="2.7"/><circle cx="36" cy="28" r="2.7"/><circle cx="18" cy="37" r="2.6"/><circle cx="5" cy="13" r="2.5"/><circle cx="36" cy="10" r="2.6"/><circle cx="18" cy="5" r="3"/></g></svg><div><h1>Muhammad Polytopes</h1><div class="micro">ACV · Arithmetic geometry · V5</div></div></div>
 <nav class="tabs" aria-label="Laboratory views"><button id="launchTab" data-go="launch" aria-pressed="true"><i data-icon="cube"></i>Orthogonal</button><button id="polyTab" data-go="poly">Explorer</button><button id="conicTab" data-go="conic"><i data-icon="conic"></i>Conic sections</button></nav>
 <div class="tools"><button id="info" class="ghost"><i data-icon="book"></i><span>Field guide</span></button><button id="expand" class="icon" title="Expand laboratory" aria-label="Expand laboratory"><i data-icon="expand"></i></button></div>
</header>
<main>
 <section class="work" aria-label="Visualization">
  <div class="controls" id="launchControls">
   <div class="group"><div class="micro">Increment</div><div class="seg"><button id="linear">1 V</button><button id="powers">3ⁿ V</button></div></div>
   <div class="group"><div id="capTitle" class="micro">V ceiling</div><div class="seg" id="caps"></div></div>
   <div class="group"><label for="launchMod" class="micro">Color field</label><select id="launchMod"><option value="3">ABC · mod 3</option><option value="9">Residue · mod 9</option><option value="27">Residue · mod 27</option><option value="81">Residue · mod 81</option></select></div>
  </div>
  <div class="controls" id="polyControls" hidden>
   <div class="group"><div class="micro">V budget</div><div class="seg" id="budgets"></div></div>
   <div class="group"><div class="micro">Representation</div><div class="seg"><button id="cumulative" aria-pressed="true">Diagonals</button><button id="blocks" title="Cumulative block hulls in three dimensions">3D blocks</button><button id="sites">Sites</button><button id="tree">Tree</button></div></div>
   <div class="group"><label for="mod" class="micro">Color field</label><select id="mod"><option value="3">ABC · mod 3</option><option value="9">Residue · mod 9</option><option value="27">Residue · mod 27</option><option value="81">Residue · mod 81</option></select></div>
  </div>
  <div class="controls" id="conicControls" hidden>
   <div class="group"><div class="micro">Section</div><div class="seg"><button id="grid" aria-pressed="true">Intersections</button><button id="cut">Mixed cut</button></div></div>
   <div class="group"><label for="cx" class="micro">Pascal · X</label><div class="step"><button data-adj="cx,-1" aria-label="Decrease X count">−</button><input id="cx" type="number" min="0" max="46" value="2" step="1"><button data-adj="cx,1" aria-label="Increase X count">+</button></div></div>
   <div class="group"><label for="cv" class="micro">Muhammad · V</label><div class="step"><button data-adj="cv,-1" aria-label="Decrease V count">−</button><input id="cv" type="number" min="0" max="9" value="2" step="1"><button data-adj="cv,1" aria-label="Increase V count">+</button></div></div>
   <div class="group"><div class="micro">Projection</div><div class="seg"><button id="flat">Plane</button><button id="space">3D cone</button></div></div>
  </div>
  <div class="stage" id="stage">
   <div class="stagehead"><div class="titling"><div class="micro" id="overline"></div><h2 id="stageTitle"></h2><div id="caption"></div></div>
    <div id="polyOpts" class="viewopts"><button id="labels" class="icon" title="Endpoint labels" aria-label="Endpoint labels" data-icon="labels"></button><button id="bridges" class="icon" title="Connect runs on the same V diagonal" aria-label="Connect runs on the same V diagonal" data-icon="bridge"></button><button id="hull" class="icon" title="Convex hull" aria-label="Convex hull" data-icon="hull"></button><button id="gaps" class="icon" title="Forbidden sites" aria-label="Forbidden sites" data-icon="gaps"></button><button id="spin" class="icon" title="Auto-rotate" aria-label="Auto-rotate" data-icon="spin"></button></div>
    <div id="conicOpts" hidden class="viewopts"><button id="region" title="Shade both budget ceilings">Ceilings</button><button id="reflect" title="Show the reflected curves"><i data-icon="mirror"></i>Reflect</button></div>
   </div>
   <div id="axisRow" hidden><div id="launchBar" hidden></div><div id="oldAxis" class="seg" aria-label="Coordinate system"><button id="axis" aria-pressed="true">V → &nbsp; X ↑</button><button id="binary">Binary height</button></div><div id="axisNote"></div></div>
   <div id="viewport">
    <div id="scene"><canvas id="back"></canvas><canvas id="gl"></canvas><canvas id="front" tabindex="0" role="application" aria-label="Polytope. Drag to orbit, use arrow keys to select nodes, plus or minus to zoom."></canvas></div>
    <svg id="plot" xmlns="http://www.w3.org/2000/svg" hidden></svg><canvas id="cone" hidden></canvas>
    <div id="tooltip" hidden></div>
   </div>
   <div id="zoomers"><button class="icon" id="plus" data-icon="plus" title="Zoom in" aria-label="Zoom in"></button><button class="icon" id="minus" data-icon="minus" title="Zoom out" aria-label="Zoom out"></button><button class="icon" id="reset" data-icon="reset" title="Restore the starting view (double-click or Home)" aria-label="Fit and reset camera"></button></div>
   <div id="familyRow" hidden></div>
   <div id="layerBox" hidden><label class="micro" id="layerLabel" for="layerSelect">Emphasize</label><div id="layerButtons" class="seg"></div><select id="layerSelect" aria-label="Emphasize an embedded polytope"></select><span id="layerTotal"></span></div>
   <div id="sliceBox" hidden><label class="micro" for="slice">Fixed prefix</label><select id="slice"></select><button id="slicePrev" class="icon" data-icon="left" aria-label="Previous section"></button><button id="sliceNext" class="icon" data-icon="right" aria-label="Next section"></button></div>
   <div class="stagefoot"><div id="legend"></div><span id="hint"></span></div>
  </div>
  <div class="lower" id="lower"></div>
 </section>
 <aside id="side" aria-label="Arithmetic inspector"></aside>
</main>
<dialog id="guide"><div class="modalhead"><div><div class="micro">ACV Laboratory</div><h2>Field guide</h2></div><button id="close" class="icon" data-icon="close" aria-label="Close guide"></button></div>
<div class="tabs guidetabs"><button data-guide="0">Polytopes</button><button data-guide="1">Conics</button><button data-guide="2">Mass</button></div>
<div class="article" id="article"></div></dialog>
<script>
/*THREE*/
</script>
<script>
'use strict';
/*ENGINE*/
/*HULL*/
/*CHART*/
/*GESTURES*/
/*CONE*/
/*CUMULATIVE*/
/*DIAGONALS*/
/*POWER*/
/*LAUNCHES*/
/*LAUNCHDRAW*/
/*LAUNCHUI*/
/*RENDER*/
/*APP*/

</script></body></html>
