from collections import defaultdict, deque


class Solver:
    def __init__(self, data: str) -> None:
        self.graph: dict[str, set[str]] = defaultdict(set)

        for instruction in data.splitlines():
            node, nbr_str = instruction.split("-")
            nbrs = set(nbr_str.split(","))
            self.graph[node].update(nbrs)
            for nbr in nbrs:
                self.graph[nbr].add(node)

    def part_a(self) -> str:
        return self.part_a_shannon()

    def part_b(self) -> str:
        raise NotImplementedError("Part B not implemented yet")

    def _filter_lights(self, degree: int) -> list[str]:
        return [k for k, nbrs in self.graph.items() if len(nbrs) == degree]

    def _find_edge(self, corners: list[str], sides: list[str]) -> list[str]:
        tl = corners[0]
        top_edge = [tl]
        visited = {tl}
        other_corners = corners[1:]
        current = tl

        while True:
            for nbr in self.graph[current]:
                if nbr in visited:
                    continue
                if nbr in sides:
                    current = nbr
                    top_edge.append(nbr)
                    visited.add(nbr)
                    break
                if nbr in other_corners:
                    top_edge.append(nbr)
                    return top_edge

    def part_a_shannon(self) -> str:
        corner_nodes = self._filter_lights(2)
        side_nodes = self._filter_lights(3)
        top_edge = self._find_edge(corner_nodes, side_nodes)
        tl = top_edge[0]
        tr = top_edge[-1]
        dist = len(top_edge) - 1

        centre = self._find_element_dist_from_both(dist, tl, tr)

        return centre

    def _find_element_dist_from_both(self, dist: int, tl: str, tr: str) -> str:
        dist_from_tl = {
            x for x, y in bfs_distances(self.graph, tl).items() if y == dist
        }
        dist_from_tr = {
            x for x, y in bfs_distances(self.graph, tr).items() if y == dist
        }

        return next(iter(dist_from_tl.intersection(dist_from_tr)))

    # timing almost identical for both
    def part_a_megan_distance(self) -> str:
        # get all corners
        # MAIN <= pick a corner
        # find shortest paths from MAIN to others
        #   OPPO <= the longest is the opposite corner
        # pick third corner ADJA
        # Determine distances from OPPO and ADJA
        # the elements that is the same distance
        # from all three is the middle

        corner_nodes = [k for k, nbrs in self.graph.items() if len(nbrs) == 2]
        main = corner_nodes[0]
        dist_from_main = bfs_distances(self.graph, main)

        other_corners = corner_nodes[1:]
        opposite = max(other_corners, key=lambda node: dist_from_main[node])
        dist_from_oppo = bfs_distances(self.graph, opposite)

        adjacent_corners = [x for x in other_corners if x != opposite]
        adjacent = adjacent_corners[0]  # doesn't matter which
        dist_from_adja = bfs_distances(self.graph, adjacent)

        for node, dist_main in dist_from_main.items():
            if dist_from_oppo[node] == dist_main and dist_from_adja[node] == dist_main:
                return node

        return "SHOULDN'T GET HERE I DONE F***ED UP"

    # timing almost identical for both
    def part_a_megan_stripper(self) -> str:
        while len(self.graph) > 1:
            border = {node for node, nbrs in self.graph.items() if len(nbrs) < 4}
            if not border or len(border) == len(self.graph):
                break
            for node in border:
                for nbr in self.graph.pop(node):
                    if nbr in self.graph:
                        self.graph[nbr].discard(node)
        return next(iter(self.graph))


def bfs_distances(graph: dict[str, set[str]], start: str) -> dict[str, int]:
    dist = {start: 0}
    q = deque([start])
    while q:
        current = q.popleft()
        for nbr in graph[current]:
            if nbr not in dist:
                dist[nbr] = dist[current] + 1
                q.append(nbr)
    return dist
