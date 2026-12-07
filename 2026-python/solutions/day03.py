from typing import NamedTuple

from lib.grid import Grid
from lib.test_debug import debug  # type: ignore
from lib.vec_2d import Vec2DInt

V = Vec2DInt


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
    if not grid.in_bounds(loc):
        debug("      grid[{loc}] out of bounds")
        return False  # isn't even IN the grid, cannot be a tree
    debug(f"      grid[{loc}] == '{grid[loc]}'")
    return grid[loc] == "#"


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


def count_rotated_squares_at(grid: Grid[str], loc: V):
    debug(f"--------------------counting ROTATED squares at {loc}--------------------")
    if not is_tree(grid, loc):
        debug(">> ROOT IS NOT A TREE! <<")
        return 0

    # with rotated squares, the largest possible side (manhattan) length
    # is the smaller of grid-width and grid-height, but doesn't matter where
    # the TL is

    # .x..
    # ...x
    # x...
    # ..x.

    max_vert = grid.height - 1
    max_horz = grid.width - 1
    max_dist = min(max_vert, max_horz)

    debug(">> ROOT IS A TREE <<")
    debug(f" max_vert={max_vert}, max_horz={max_horz}, max_square={max_dist}")

    count = 0
    debug(" checking for ROTATED squares")
    for dist in range(1, max_dist + 1):
        debug(f"  at dist={dist}")
        if dist == 1:
            debug(f"   dist is {dist} - just check base")
            if is_rotated_square(grid, loc, dist, 0):
                count += 1
        else:
            debug(f"   dist is {dist} - check (0..{dist - 1}) rotations")
            for rotation in range(dist):
                if is_rotated_square(grid, loc, dist, rotation):
                    count += 1

    return count


def part_b(data: str):
    grid = Grid.from_string(data)
    print_grid(grid)

    total_squares = 0

    for y in range(grid.height):
        for x in range(grid.width):
            total_squares += count_rotated_squares_at(grid, V(x, y))

    return total_squares
