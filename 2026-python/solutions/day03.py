# import time
from typing import NamedTuple

from lib.grid import Grid
from lib.vec_2d import DOWN, DOWN_LEFT, LEFT, RIGHT, UP_LEFT, Vec2DInt

V = Vec2DInt


class Rect(NamedTuple):
    tl: V
    tr: V
    bl: V
    br: V

    ROT_TR = DOWN_LEFT  # V(-1, 1)  ↙
    ROT_BR = LEFT * 2  # V(-2, 0)  ←←
    ROT_BL = UP_LEFT  # V(-1, -1) ↖

    def manhattan_rotate_cw(self, times: int = 1) -> Rect:
        """. . . . . . .     . . . . . . .     . . . . . . .     . . . . . . .     . . . . . . ."""
        """. . A . . b .     . . A . . b .     . . A . . . .     . . A . . . .     . . A . . . ."""
        """. . . . . . .     . . . . ↙ . .     . . . . B . .     ↖ . . . B . .     d . . . . . ."""
        """. . . . . . . ==> . ↖ . . . . . ==> . D . . . . . ==> . D . ↙ . . . ==> . . . b . . ."""
        """. . d . . c .     . . d ← ← c .     . . . C . . .     . ← ← C . . .     . c . . . . ."""
        """. . . . . . .     . . . . . . .     . . . . . . .     . . . . . . .     . . . . . . ."""
        return Rect(
            tl=self.tl,
            tr=self.tr + Rect.ROT_TR * times,
            br=self.br + Rect.ROT_BR * times,
            bl=self.bl + Rect.ROT_BL * times,
        )


def is_tree(grid: Grid[str], loc: V) -> bool:
    return grid.get(loc) == "#"


def is_square(grid: Grid[str], loc: V, dist: int) -> bool:
    return (
        is_tree(grid, loc + DOWN * dist)
        and is_tree(grid, loc + RIGHT * dist)
        and is_tree(grid, loc + (RIGHT + DOWN) * dist)
    )


def count_squares_at(grid: Grid[str], loc: V):
    max_vert = grid.height - loc.y - 1
    max_horz = grid.width - loc.x - 1
    max_square = min(max_vert, max_horz)

    return sum(  # add up the values yielded by the generator:
        # for each dist from 1 to max_square
        # if there is a square at this location with that size
        # yield 1 (doesn't yield if not a square)
        1
        for dist in range(1, max_square + 1)
        if is_square(grid, loc, dist)
    )


def count_rotated_squares_at(grid: Grid[str], loc: V) -> int:
    # br.y is always loc.y + dist, so dist cannot exceed remaining rows below loc
    max_dist = grid.height - loc.y - 1
    count = 0

    for dist in range(1, max_dist + 1):
        # Clamp rotation so bl.x >= 0 and tr.x < grid.width
        min_rot = max(0, loc.x + dist - grid.width + 1)
        max_rot = min(dist - 1, loc.x)

        if min_rot > max_rot:
            continue

        # Start at min_rot instead of 0
        rect = Rect(
            tl=loc,
            tr=V(loc.x + dist, loc.y),
            bl=V(loc.x, loc.y + dist),
            br=V(loc.x + dist, loc.y + dist),
        ).manhattan_rotate_cw(min_rot)

        for _rotation in range(min_rot, max_rot + 1):
            # Short-circuit check: check each corner one by one without building a list
            if (
                is_tree(grid, rect.br)
                and is_tree(grid, rect.tr)
                and is_tree(grid, rect.bl)
            ):
                count += 1

            # Step the corners by 1 rotation for the next iteration
            rect = rect.manhattan_rotate_cw(1)

    return count


class Solver:
    def __init__(self, data: str) -> None:
        self.data = data

    def part_a(self):
        grid = Grid.from_string(self.data)

        return sum(  # add the values yielded by the generator:
            # it starts by getting only the trees (grid.find_all)
            # then counts the rotated squares from each tree
            count_squares_at(grid, loc)
            for loc in grid.find_all("#")
        )

    def part_b(self):
        # elapsed_ms: list[float] = []
        # start = time.perf_counter()
        # part_b_i = self._part_b_rotating_squares()
        # elapsed_ms.append((time.perf_counter() - start) * 1000)

        # start = time.perf_counter()
        # part_b_ii = self._part_b_rotating_sides()
        # elapsed_ms.append((time.perf_counter() - start) * 1000)

        # print(f"------ Squares: {elapsed_ms[0]:.2f} ms // Sides: {elapsed_ms[1]:.2f}")

        # if part_b_i != part_b_ii:
        #     raise RuntimeError(f"Versions disagree ({part_b_i},{part_b_ii})")

        return self._part_b_rotating_sides()

    def _part_b_rotating_squares(self) -> int:
        grid = Grid.from_string(self.data)

        return sum(  # sum the values returned by the generator:
            # it starts by getting only the trees (grid.find_all)
            # then counts the rotated squares from each tree
            count_rotated_squares_at(grid, loc)
            for loc in grid.find_all("#")
        )

    # MAYBE FASTER?
    # Find all the trees, remember the xy coords
    # Make list of all pairs A->B
    # Treat as directed side of square (ABCD clockwise)
    #
    #   A·B                    or    A···
    #                                   B
    #   C D
    #                               D
    #                                  C
    #
    # A->B is the vector (0,2)      A->B is the vector (3,1)
    #
    # Rotate the vector clockwise 90° to get B->C (is C a tree?)
    # Rotate the vector clockwise 90° again to get C->D (is D a tree?)
    # It's a square!
    #
    # Since we'll count every actual square four times... divide by four
    def _part_b_rotating_sides(self) -> int:
        # Parse all '#' coordinates into a set for O(1) lookups
        tree_set = Grid.from_string(self.data).find_all("#")

        count = 0

        # Treat every pair of tree_set points (vec2d) as one directed side of a square
        for p1 in tree_set:
            for p2 in tree_set:
                if p1 is p2:
                    continue

                # P2-P1 is the original vector from P1->P2
                # rotate to get the vector to build the other two corners
                side = (p2 - p1).rotate90cw()
                if (p2 + side) in tree_set and (p1 + side) in tree_set:
                    count += 1

        # Each square has 4 directed edges, so divide by 4 to avoid duplicates
        return count // 4
