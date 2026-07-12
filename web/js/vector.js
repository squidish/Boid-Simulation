// Minimal 2D vector, mirroring boid_sim/vector.py. Deliberately plain
// arithmetic so the class reads the same as the Python version.
class Vector2 {
  constructor(x = 0, y = 0) {
    this.x = x;
    this.y = y;
  }

  add(other) {
    return new Vector2(this.x + other.x, this.y + other.y);
  }

  sub(other) {
    return new Vector2(this.x - other.x, this.y - other.y);
  }

  scale(scalar) {
    return new Vector2(this.x * scalar, this.y * scalar);
  }

  div(scalar) {
    return new Vector2(this.x / scalar, this.y / scalar);
  }

  length() {
    return Math.hypot(this.x, this.y);
  }

  lengthSq() {
    return this.x * this.x + this.y * this.y;
  }

  normalized() {
    const len = this.length();
    if (len === 0) return new Vector2(0, 0);
    return new Vector2(this.x / len, this.y / len);
  }

  limited(maxLength) {
    if (this.lengthSq() > maxLength * maxLength) {
      return this.normalized().scale(maxLength);
    }
    return new Vector2(this.x, this.y);
  }

  heading() {
    return Math.atan2(this.y, this.x);
  }

  rotated(angle) {
    const cosA = Math.cos(angle);
    const sinA = Math.sin(angle);
    return new Vector2(this.x * cosA - this.y * sinA, this.x * sinA + this.y * cosA);
  }
}
