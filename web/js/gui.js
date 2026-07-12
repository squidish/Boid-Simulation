// Live parameter panel bound directly to the CONFIG object. Each slider
// writes straight into a config attribute on 'input', so the simulation
// (which reads config fresh every frame) reflects changes immediately.
// Mirrors boid_sim/gui.py's ParamPanel.
class ParamPanel {
  constructor(config, flock) {
    this.config = config;
    this.flock = flock;

    const sliderKeys = [
      "separationWeight",
      "alignmentWeight",
      "cohesionWeight",
      "perceptionRadius",
      "separationRadius",
      "maxSpeed",
      "maxForce",
      "trailFade",
      "numBoids",
    ];

    for (const key of sliderKeys) {
      const input = document.getElementById(key);
      const valueLabel = document.getElementById(`${key}-value`);
      input.addEventListener("input", () => {
        const raw = parseFloat(input.value);
        this.config[key] = key === "numBoids" ? Math.round(raw) : raw;
        if (valueLabel) valueLabel.textContent = input.value;
        if (key === "numBoids") this.flock.syncCount();
      });
    }

    this.wrapButton = document.getElementById("wrap-toggle");
    this.wrapButton.addEventListener("click", () => {
      this.config.wrapEdges = !this.config.wrapEdges;
      this.wrapButton.textContent = `Edges: ${this.config.wrapEdges ? "Wrap" : "Bounce"}`;
    });

    this.resetButton = document.getElementById("reset-flock");
    this.resetButton.addEventListener("click", () => this.flock.repopulate());
  }
}
