from collections.abc import Iterator, Sequence

from lib.vec_2d import Vec2DInt


class Grid[T]:
    def __init__(self, w: int, h: int) -> None:
        self.width = w
        self.height = h
        self.cells: list[list[T | None]] = [[None for _ in range(w)] for _ in range(h)]

    def __getitem__(self, key: Vec2DInt) -> T | None:
        self._validate_coords(key)
        return self.cells[key.y][key.x]

    def __setitem__(self, key: Vec2DInt, value: T | None) -> None:
        self._validate_coords(key)
        self.cells[key.y][key.x] = value

    def in_bounds(self, key: Vec2DInt) -> bool:
        return 0 <= key.x < self.width and 0 <= key.y < self.height

    def _validate_coords(self, key: Vec2DInt) -> None:
        if not self.in_bounds(key):
            raise IndexError(
                f"Coordinates ({key.x}, {key.y}) out of bounds for "
                f"grid of size ({self.width}, {self.height})"
            )

    def __contains__(self, key: object) -> bool:
        if not isinstance(key, Vec2DInt):
            return False
        return self.in_bounds(key)

    def neighbors(
        self, key: Vec2DInt, *, include_diagonals: bool = False
    ) -> Iterator[Vec2DInt]:
        self._validate_coords(key)

        offsets = [
            (0, -1),  # North
            (1, 0),  # East
            (0, 1),  # South
            (-1, 0),  # West
        ]
        if include_diagonals:
            offsets.extend(
                [
                    (1, -1),  # North-East
                    (1, 1),  # South-East
                    (-1, 1),  # South-West
                    (-1, -1),  # North-West
                ]
            )

        for dx, dy in offsets:
            neighbor = Vec2DInt(key.x + dx, key.y + dy)
            if self.in_bounds(neighbor):
                yield neighbor

    def __str__(self) -> str:
        return "\n".join(" ".join(f"{cell}" for cell in row) for row in self.cells)

    @classmethod
    def from_string(cls, data: str) -> Grid[str]:
        lines = data.splitlines()
        cells = [list(line) for line in lines]

        return Grid[str].from_2d_array(cells)

    @classmethod
    def from_2d_array(cls, cells: Sequence[Sequence[T | None]]) -> Grid[T]:
        h = len(cells)
        if h == 0:
            raise IndexError("data must include one or more rows")

        w = len(cells[0])
        if w == 0:
            raise IndexError("data must include one or more columns")

        grid = cls(w=w, h=h)
        for y, row in enumerate(cells):
            for x, cell in enumerate(row):
                grid[Vec2DInt(x, y)] = cell

        return grid
