import time
from typing import NamedTuple

from lib.grid import Grid
from lib.test_debug import debug  # type: ignore
from lib.vec_2d import Vec2DInt

V = Vec2DInt

ROT_TR = V(-1, 1)
ROT_BR = V(-2, 0)
ROT_BL = V(-1, -1)


class Rect(NamedTuple):
    tl: V
    tr: V
    bl: V
    br: V


def manhattan_rotate_clockwise(rect: Rect, times: int) -> Rect:
    """. . . . . . .     . . . . . . .     . . . . . . .     . . . . . . .     . . . . . . ."""
    """. . A . . b .     . . A . . b .     . . A . . . .     . . A . . . .     . . A . . . ."""
    """. . . . . . .     . . . . ↙ . .     . . . . B . .     ↖ . . . B . .     d . . . . . ."""
    """. . . . . . . ==> . ↖ . . . . . ==> . D . . . . . ==> . D . ↙ . . . ==> . . . b . . ."""
    """. . d . . c .     . . d ← ← c .     . . . C . . .     . ← ← C . . .     . c . . . . ."""
    """. . . . . . .     . . . . . . .     . . . . . . .     . . . . . . .     . . . . . . ."""

    return Rect(
        rect.tl,
        rect.tr + V(x=-1, y=1) * times,  # TR ↙
        rect.br + V(x=-2, y=0) * times,  # BR ←←
        rect.bl + V(x=-1, y=-1) * times,  # BL ↖
    )


def print_grid(grid: Grid[str]):
    debug("-" * (grid.width * 2 - 1))
    debug(str(grid))
    debug("-" * (grid.width * 2 - 1))


def is_tree(grid: Grid[str], loc: V) -> bool:
    try:
        val = grid[loc]
        # debug(f"      grid[{loc}] == '{val}'")
        return val == "#"
    except IndexError:
        # debug(f"      grid[{loc}] out of bounds")
        return False


def is_square(grid: Grid[str], loc: V, dist: int):
    top = loc.y
    bot = loc.y + dist
    lft = loc.x
    rgt = loc.x + dist
    debug(f"--t,l,b,r = {top},{lft},{bot},{rgt}")
    if not is_tree(grid, V(x=lft, y=bot)):
        return False
    if not is_tree(grid, V(x=rgt, y=top)):
        return False
    return is_tree(grid, V(x=rgt, y=bot))


def count_squares_at(grid: Grid[str], loc: V):
    debug(f"--------------------counting squares at {loc}--------------------")
    if not is_tree(grid, loc):
        debug(">> ROOT IS NOT A TREE! <<")
        return 0

    max_vert = grid.height - loc.y - 1
    max_horz = grid.width - loc.x - 1
    max_square = min(max_vert, max_horz)
    debug(f"--max_vert={max_vert}")
    debug(f"--max_horz={max_horz}")
    debug(f"--max_square={max_square}")
    count = 0
    for dist in range(1, max_square + 1):
        debug(f"-checking for squares at dist={dist}")
        if is_square(grid, loc, dist):
            debug(f"-- FOUND SQUARE AT {loc}+{dist}")
            count += 1
    return count


def part_a(data: str):
    grid = Grid.from_string(data)
    print_grid(grid)

    total_squares = 0

    for y in range(grid.height):
        for x in range(grid.width):
            total_squares += count_squares_at(grid, V(x, y))

    return total_squares


def is_rotated_square(grid: Grid[str], loc: V, dist: int, rotation: int):
    top = loc.y
    bot = loc.y + dist
    lft = loc.x
    rgt = loc.x + dist

    rect = Rect(V(lft, top), V(rgt, top), V(lft, bot), V(rgt, bot))
    rect = manhattan_rotate_clockwise(rect, rotation)

    debug(f"    ROTATION     = {rotation}")
    debug(f"    ROTATED RECT = {rect}")

    return all(is_tree(grid, l) for l in [rect.tr, rect.bl, rect.br])


def count_rotated_squares_at(grid: Grid[str], loc: V) -> int:
    # debug(f"--------------------counting ROTATED squares at {loc}--------------------")
    if not is_tree(grid, loc):
        # debug(">> ROOT IS NOT A TREE! <<")
        return 0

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
            tr=V(loc.x + dist - min_rot, loc.y + min_rot),
            bl=V(loc.x - min_rot, loc.y + dist - min_rot),
            br=V(loc.x + dist - 2 * min_rot, loc.y + dist),
        )

        for _rotation in range(min_rot, max_rot + 1):
            # debug(f"    ROTATION     = {rotation}")
            # debug(f"    ROTATED RECT = {rect}")

            # Short-circuit check: check each corner one by one without building a list
            if (
                is_tree(grid, rect.br)
                and is_tree(grid, rect.tr)
                and is_tree(grid, rect.bl)
            ):
                count += 1

            # Step the corners by 1 rotation for the next iteration
            rect = Rect(
                tl=rect.tl,
                tr=rect.tr + ROT_TR,
                bl=rect.bl + ROT_BL,
                br=rect.br + ROT_BR,
            )

    return count


def part_b(data: str):
    elapsed_ms: list[float] = []
    start = time.perf_counter()
    part_b_i = part_b_rotating_squares(data)
    elapsed_ms.append((time.perf_counter() - start) * 1000)

    start = time.perf_counter()
    part_b_ii = part_b_rotating_sides(data)
    elapsed_ms.append((time.perf_counter() - start) * 1000)

    print(f"------ Squares: {elapsed_ms[0]:.2f} ms // Sides: {elapsed_ms[1]:.2f}")

    if part_b_i != part_b_ii:
        raise RuntimeError(f"Versions disagree ({part_b_i},{part_b_ii})")

    return part_b_i


def part_b_rotating_squares(data: str) -> int:
    grid = Grid.from_string(data)
    print_grid(grid)

    total_squares = 0

    for y in range(grid.height):
        for x in range(grid.width):
            total_squares += count_rotated_squares_at(grid, V(x, y))

    return total_squares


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
def part_b_rotating_sides(data: str) -> int:
    # Parse all '#' coordinates into a set for O(1) lookups
    lines = data.splitlines()
    tree_set = {
        Vec2DInt(x, y)
        for y, line in enumerate(lines)
        for x, ch in enumerate(line)
        if ch == "#"
    }

    count = 0

    # Treat every pair of tree_set points (vec2d) as one directed side of a square
    for p1 in tree_set:
        for p2 in tree_set:
            if p1 is p2:
                continue

            first_side_vector = p2 - p1
            # Rotate the side vector 90 degrees to find the other two corners
            second_side_vector = first_side_vector.rotate90cw()

            # is there a tree?
            p3 = p2 + second_side_vector
            if p3 in tree_set:
                p4 = p1 + second_side_vector
                if p4 in tree_set:
                    count += 1

    # Each square has 4 directed edges, so divide by 4 to avoid duplicates
    return count // 4
