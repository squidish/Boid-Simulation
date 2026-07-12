// A single flocking agent. Steering forces are computed from the three
// classic Reynolds rules: separation, alignment, cohesion.
// Mirrors boid_sim/boid.py line for line.
class Boid {
  constructor(x, y) {
    this.position = new Vector2(x, y);
    const angle = Math.random() * Math.PI * 2;
    const speed = 1.0 + Math.random() * 2.0;
    this.velocity = new Vector2(speed, 0).rotated(angle);
    this.acceleration = new Vector2(0, 0);
  }

  update(neighbors, config) {
    const separation = this._separation(neighbors, config).scale(config.separationWeight);
    const alignment = this._alignment(neighbors, config).scale(config.alignmentWeight);
    const cohesion = this._cohesion(neighbors, config).scale(config.cohesionWeight);

    this.acceleration = separation.add(alignment).add(cohesion);

    this.velocity = this.velocity.add(this.acceleration).limited(config.maxSpeed);
    this.position = this.position.add(this.velocity);

    this._handleEdges(config);
  }

  _separation(neighbors, config) {
    let steer = new Vector2(0, 0);
    let count = 0;
    for (const other of neighbors) {
      const offset = this.position.sub(other.position);
      const distance = offset.length();
      if (distance > 0 && distance < config.separationRadius) {
        steer = steer.add(offset.normalized().div(distance));
        count++;
      }
    }
    if (count > 0) steer = steer.div(count);
    if (steer.length() > 0) {
      steer = steer.normalized().scale(config.maxSpeed).sub(this.velocity);
      steer = steer.limited(config.maxForce);
    }
    return steer;
  }

  _alignment(neighbors, config) {
    if (neighbors.length === 0) return new Vector2(0, 0);
    let averageVelocity = new Vector2(0, 0);
    for (const other of neighbors) {
      averageVelocity = averageVelocity.add(other.velocity);
    }
    averageVelocity = averageVelocity.div(neighbors.length);
    const steer = averageVelocity.normalized().scale(config.maxSpeed).sub(this.velocity);
    return steer.limited(config.maxForce);
  }

  _cohesion(neighbors, config) {
    if (neighbors.length === 0) return new Vector2(0, 0);
    let centerOfMass = new Vector2(0, 0);
    for (const other of neighbors) {
      centerOfMass = centerOfMass.add(other.position);
    }
    centerOfMass = centerOfMass.div(neighbors.length);
    const desired = centerOfMass.sub(this.position);
    if (desired.length() === 0) return new Vector2(0, 0);
    const steer = desired.normalized().scale(config.maxSpeed).sub(this.velocity);
    return steer.limited(config.maxForce);
  }

  _handleEdges(config) {
    if (config.wrapEdges) {
      if (this.position.x < 0) this.position.x += config.width;
      else if (this.position.x > config.width) this.position.x -= config.width;
      if (this.position.y < 0) this.position.y += config.height;
      else if (this.position.y > config.height) this.position.y -= config.height;
    } else {
      if (this.position.x < 0) {
        this.position.x = 0;
        this.velocity.x *= -1;
      } else if (this.position.x > config.width) {
        this.position.x = config.width;
        this.velocity.x *= -1;
      }
      if (this.position.y < 0) {
        this.position.y = 0;
        this.velocity.y *= -1;
      } else if (this.position.y > config.height) {
        this.position.y = config.height;
        this.velocity.y *= -1;
      }
    }
  }
}
