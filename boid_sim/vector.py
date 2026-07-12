from __future__ import annotations

import math


class Vector2:
    """Minimal 2D vector. Deliberately plain arithmetic (no pygame types)
    so this logic ports 1:1 to a JS/TS {x, y} object later."""

    __slots__ = ("x", "y")

    def __init__(self, x: float = 0.0, y: float = 0.0):
        self.x = x
        self.y = y

    def __add__(self, other: "Vector2") -> "Vector2":
        return Vector2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector2") -> "Vector2":
        return Vector2(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float) -> "Vector2":
        return Vector2(self.x * scalar, self.y * scalar)

    __rmul__ = __mul__

    def __truediv__(self, scalar: float) -> "Vector2":
        return Vector2(self.x / scalar, self.y / scalar)

    def length(self) -> float:
        return math.hypot(self.x, self.y)

    def length_sq(self) -> float:
        return self.x * self.x + self.y * self.y

    def normalized(self) -> "Vector2":
        length = self.length()
        if length == 0:
            return Vector2(0.0, 0.0)
        return Vector2(self.x / length, self.y / length)

    def limited(self, max_length: float) -> "Vector2":
        if self.length_sq() > max_length * max_length:
            return self.normalized() * max_length
        return Vector2(self.x, self.y)

    def heading(self) -> float:
        return math.atan2(self.y, self.x)

    def rotated(self, angle: float) -> "Vector2":
        cos_a, sin_a = math.cos(angle), math.sin(angle)
        return Vector2(self.x * cos_a - self.y * sin_a, self.x * sin_a + self.y * cos_a)

    def as_tuple(self) -> tuple[float, float]:
        return (self.x, self.y)
