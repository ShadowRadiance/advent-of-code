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

    # Overrides the '-' operator
    def __sub__(self, other: object) -> Vec2DInt:
        if isinstance(other, Vec2DInt):
            return Vec2DInt(self.x - other.x, self.y - other.y)
        return NotImplemented

    # Overrides the UNARY '-' operator
    def __neg__(self) -> Vec2DInt:
        return Vec2DInt(-self.x, -self.y)

    # Overrides the '*' operator
    def __mul__(self, other: object) -> Vec2DInt:
        if isinstance(other, int):
            return Vec2DInt(self.x * other, self.y * other)
        return NotImplemented

    # Overrides 'int * Vec2DInt' (reverse of * operator)
    def __rmul__(self, other: object) -> Vec2DInt:
        return self.__mul__(other)

    # Overrides the '==' operator
    def __eq__(self, other: object) -> bool:
        if isinstance(other, Vec2DInt):
            return self.x == other.x and self.y == other.y
        return NotImplemented

    def __repr__(self):
        return f"V({self.x},{self.y})"

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def rotate90cw(self) -> Vec2DInt:
        return Vec2DInt(x=-self.y, y=self.x)

    def rotate90ccw(self) -> Vec2DInt:
        return Vec2DInt(x=self.y, y=-self.x)

    def rotate180(self) -> Vec2DInt:
        return -self

    # manhattan length (or distance from 0,0 to POINT encoded as Vec2DInt)
    def manhattan_length(self) -> int:
        return abs(self.x) + abs(self.y)

    # distance between two POINTS encoded as Vec2DInts
    def manhattan_distance(self, other: Vec2DInt) -> int:
        return abs(self.x - other.x) + abs(self.y - other.y)


ZERO = Vec2DInt(0, 0)

# Screen / grid coordinates (+x right, +y down)
NORTH = UP = Vec2DInt(0, -1)
EAST = RIGHT = Vec2DInt(1, 0)
SOUTH = DOWN = Vec2DInt(0, 1)
WEST = LEFT = Vec2DInt(-1, 0)

NORTH_EAST = UP_RIGHT = Vec2DInt(1, -1)
SOUTH_EAST = DOWN_RIGHT = Vec2DInt(1, 1)
SOUTH_WEST = DOWN_LEFT = Vec2DInt(-1, 1)
NORTH_WEST = UP_LEFT = Vec2DInt(-1, -1)

CARDINAL_DIRS = (NORTH, EAST, SOUTH, WEST)
DIAGONAL_DIRS = (NORTH_EAST, SOUTH_EAST, SOUTH_WEST, NORTH_WEST)
ALL_DIRS = CARDINAL_DIRS + DIAGONAL_DIRS
