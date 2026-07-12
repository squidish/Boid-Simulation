// Owns the collection of boids and drives the per-frame update.
// Mirrors boid_sim/flock.py, including the naive O(n^2) neighbor search
// (fine up to a few hundred boids; swap _findNeighbors for a spatial grid
// if higher counts are ever needed — Boid and Renderer wouldn't change).
class Flock {
  constructor(config) {
    this.config = config;
    this.boids = [];
    this.repopulate();
  }

  repopulate() {
    this.boids = [];
    for (let i = 0; i < this.config.numBoids; i++) {
      this.boids.push(
        new Boid(Math.random() * this.config.width, Math.random() * this.config.height)
      );
    }
  }

  syncCount() {
    const current = this.boids.length;
    const target = this.config.numBoids;
    if (target > current) {
      for (let i = 0; i < target - current; i++) {
        this.boids.push(
          new Boid(Math.random() * this.config.width, Math.random() * this.config.height)
        );
      }
    } else if (target < current) {
      this.boids.length = target;
    }
  }

  update() {
    for (const boid of this.boids) {
      const neighbors = this._findNeighbors(boid);
      boid.update(neighbors, this.config);
    }
  }

  _findNeighbors(boid) {
    const radiusSq = this.config.perceptionRadius ** 2;
    const neighbors = [];
    for (const other of this.boids) {
      if (other === boid) continue;
      if (other.position.sub(boid.position).lengthSq() <= radiusSq) {
        neighbors.push(other);
      }
    }
    return neighbors;
  }
}
