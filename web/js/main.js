// Wires everything together and runs the animation loop.
// Mirrors main.py, but resizing is simpler here: the canvas is just a flex
// child next to the panel, so a ResizeObserver keeps CONFIG.width/height
// in sync with however much space the browser actually gives it.
(function main() {
  const canvas = document.getElementById("sim-canvas");
  const ctx = canvas.getContext("2d");

  const flock = new Flock(CONFIG);
  const renderer = new Renderer(ctx, CONFIG);
  new ParamPanel(CONFIG, flock);

  function resizeCanvas() {
    const rect = canvas.getBoundingClientRect();
    CONFIG.width = Math.max(200, Math.floor(rect.width));
    CONFIG.height = Math.max(200, Math.floor(rect.height));
    canvas.width = CONFIG.width;
    canvas.height = CONFIG.height;
    renderer.clear();
  }

  new ResizeObserver(resizeCanvas).observe(canvas);
  resizeCanvas();

  function loop() {
    flock.update();
    renderer.draw(flock);
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
})();
