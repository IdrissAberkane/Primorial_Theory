<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#10111b">
<meta name="color-scheme" content="dark">
<title>ACV Graft · The subtree game</title>
<style>@@style.css@@</style>
</head>
<body>
<header>
  <div class="brand"><svg viewBox="0 0 42 42" width="38" height="38" aria-hidden="true">
    <g fill="none" stroke="#cbc4f7" stroke-width="2.6" stroke-linecap="round"><path d="M21 34V12M21 24 7 11M21 24 35 11"/></g>
    <circle cx="7" cy="10" r="5.6" fill="#6baeff"/><circle cx="21" cy="7" r="5.6" fill="#ff766e"/><circle cx="35" cy="10" r="5.6" fill="#55dfab"/><circle cx="21" cy="34" r="6" fill="#c2abff"/></svg>
    <h1>ACV Graft</h1>
  </div>
  <div class="stats">
    <div title="Distinct points, including zero"><i data-i="disc"></i><strong id="points">1</strong><span>Reached</span></div>
    <div title="All distinct saved subtrees and the three letters"><i data-i="tree"></i><strong id="trees">3</strong><span>Trees</span></div>
    <div title="All tree and point pairs that add at least one new point on this board"><i data-i="target"></i><strong id="drops">1</strong><span>Legal drops</span></div>
  </div>
  <div class="actions">
    <button id="undo" data-i="undo" class="icon" title="Undo move (⌘/Ctrl Z)" aria-label="Undo"></button>
    <button id="redo" data-i="redo" class="icon" title="Redo move (⌘/Ctrl Shift Z)" aria-label="Redo"></button>
    <button id="reset" data-i="reset" class="icon" title="Restart at 0" aria-label="Restart at zero"></button>
    <button id="help" class="soft"><i data-i="help"></i><span>How to play</span></button>
  </div>
</header>
<main>
<section class="game" aria-label="Binary tree">
  <div id="field">
    <canvas id="board" tabindex="0" aria-label="ACV tree. Choose a tree, then use the left and right arrows to preview its destinations and Enter to graft."></canvas>
    <div class="toolbar">
      <div class="rack">
        <button id="auto" title="Play one suggested move at a time (Space)"></button>
        <button id="step" class="icon" data-i="step" title="Play one suggested move" aria-label="Next move"></button>
      </div>
      <div class="rack">
        <button id="less" class="icon" data-i="minus" title="Zoom out" aria-label="Zoom out"></button>
        <button id="scale" title="Reset zoom">100%</button>
        <button id="more" class="icon" data-i="plus" title="Zoom in" aria-label="Zoom in"></button>
        <button id="fit" class="icon" data-i="fit" title="Fit the board" aria-label="Fit board"></button>
      </div>
    </div>
    <div id="bubble" hidden></div>
    <div id="toast" role="status" hidden></div>
    <div class="legend">
      <span class="legendPart"><span><i class="pip A"></i>A <em>2</em></span><span><i class="pip B"></i>B <em>0</em></span><span><i class="pip C"></i>C <em>1</em></span><small>mod 3</small></span>
      <span class="legendPart"><span><b class="solid"></b>V</span><span><b class="dotted"></b>X</span></span>
      <span><i class="ring"></i>Drop site</span>
    </div>
  </div>
  <div id="preview"></div>
</section>
<aside aria-label="Your tree collection">
  <div class="shelf">
    <div class="row heading"><h2>Tree collection</h2><button class="icon" id="searchBtn" data-i="search" aria-label="Search trees" title="Search trees or words"></button></div>
    <p>Drag a tree onto a ringed point.</p>
    <div id="letters"></div>
    <div class="row options">
      <div id="tabs"><button data-tab="play">Playable</button><button data-tab="all">All trees</button></div>
      <label class="sorting"><select id="sort" aria-label="Sort collection"><option value="size">Largest</option><option value="new">Newest</option><option value="uses">Most sites</option><option value="small">Smallest</option></select><i data-i="down"></i></label>
    </div>
    <div id="searchBar" hidden><input id="query" type="search" placeholder="Root number or word, e.g. VVA" aria-label="Root or word" autocomplete="off" spellcheck="false"><button class="icon" id="closeSearch" data-i="close" aria-label="Clear search"></button></div>
  </div>
  <div id="collection"></div>
  <button class="journal" id="history"><i data-i="history"></i>Move history <span id="moves"></span><i data-i="right"></i></button>
</aside>
</main>
<dialog id="modal"><div class="dialogHead"><h2 id="modalTitle"></h2><button class="icon" id="close" data-i="close" title="Close" aria-label="Close dialog"></button></div><div id="content"></div></dialog>
<div id="ghost" hidden></div>
<script>
@@math.js@@
@@field.js@@
@@app.js@@
</script>
</body>
</html>
