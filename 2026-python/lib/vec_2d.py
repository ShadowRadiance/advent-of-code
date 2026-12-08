class Vec2DInt:
    # By default, every Python object allocates a dynamic dict to store its attributes.
    # Adding __slots__ eliminates the per-object dictionary overhead, cutting memory
    # usage and object creation time roughly in half.
    __slots__ = ("x", "y")

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    # Overrides the '+' operator
    def __add__(self, other: object) -> Vec2DInt:
        if isinstance(other, Vec2DInt):
            return Vec2DInt(self.x + other.x, self.y + other.y)
        return NotImplemented

    def __mul__(self, other: object) -> Vec2DInt:
        if isinstance(other, int):
            return Vec2DInt(self.x * other, self.y * other)
        return NotImplemented

    # Overrides the '==' operator
    def __eq__(self, other: object) -> bool:
        if isinstance(other, Vec2DInt):
            return self.x == other.x and self.y == other.y
        return NotImplemented

    def __repr__(self):
        return f"V({self.x},{self.y})"
