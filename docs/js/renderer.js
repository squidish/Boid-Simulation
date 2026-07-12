// Draws the flock onto a 2D canvas context. Kept separate from simulation
// state, same as boid_sim/renderer.py, so drawing can change independently
// of Boid/Flock.
const BACKGROUND_COLOR = [10, 12, 20];

class Renderer {
  constructor(ctx, config) {
    this.ctx = ctx;
    this.config = config;
    this.clear();
  }

  clear() {
    const [r, g, b] = BACKGROUND_COLOR;
    this.ctx.fillStyle = `rgb(${r}, ${g}, ${b})`;
    this.ctx.fillRect(0, 0, this.config.width, this.config.height);
  }

  draw(flock) {
    const { ctx, config } = this;
    const [r, g, b] = BACKGROUND_COLOR;
    ctx.fillStyle = `rgba(${r}, ${g}, ${b}, ${config.trailFade / 255})`;
    ctx.fillRect(0, 0, config.width, config.height);

    for (const boid of flock.boids) {
      this._drawBoid(boid);
    }
  }

  _drawBoid(boid) {
    const { ctx, config } = this;
    const heading = boid.velocity.heading();
    const size = config.boidSize;

    const tipX = boid.position.x + Math.cos(heading) * size;
    const tipY = boid.position.y + Math.sin(heading) * size;
    const leftX = boid.position.x + Math.cos(heading + 2.6) * size;
    const leftY = boid.position.y + Math.sin(heading + 2.6) * size;
    const rightX = boid.position.x + Math.cos(heading - 2.6) * size;
    const rightY = boid.position.y + Math.sin(heading - 2.6) * size;

    const speedRatio = Math.min(boid.velocity.length() / Math.max(config.maxSpeed, 0.001), 1.0);
    const hue = 0.55 - 0.45 * speedRatio; // slow = blue, fast = warm orange
    const [r, g, b] = hsvToRgb(hue, 0.75, 1.0);

    ctx.fillStyle = `rgb(${r}, ${g}, ${b})`;
    ctx.beginPath();
    ctx.moveTo(tipX, tipY);
    ctx.lineTo(leftX, leftY);
    ctx.lineTo(rightX, rightY);
    ctx.closePath();
    ctx.fill();
  }
}

function hsvToRgb(h, s, v) {
  const i = Math.floor(h * 6);
  const f = h * 6 - i;
  const p = v * (1 - s);
  const q = v * (1 - f * s);
  const t = v * (1 - (1 - f) * s);
  let r, g, b;
  switch (i % 6) {
    case 0: r = v; g = t; b = p; break;
    case 1: r = q; g = v; b = p; break;
    case 2: r = p; g = v; b = t; break;
    case 3: r = p; g = q; b = v; break;
    case 4: r = t; g = p; b = v; break;
    default: r = v; g = p; b = q; break;
  }
  return [Math.round(r * 255), Math.round(g * 255), Math.round(b * 255)];
}
