from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

Position = Tuple[int, int]


@dataclass
class SearchResult:


    algorithm: str
    found: bool
    path: List[Position] = field(default_factory=list)
    explored_order: List[Position] = field(default_factory=list)
    explored_count: int = 0
    path_length: int = 0
    execution_time_ms: float = 0.0


def manhattan_distance(pos_a: Position, pos_b: Position) -> int:

    return abs(pos_a[0] - pos_b[0]) + abs(pos_a[1] - pos_b[1])


def reconstruct_path(
    came_from: Dict[Position, Optional[Position]],
    start: Position,
    goal: Position,
) -> List[Position]:

    if goal not in came_from:
        return []

    path: List[Position] = []
    current: Optional[Position] = goal
    while current is not None:
        path.append(current)
        if current == start:
            break
        current = came_from.get(current)

    path.reverse()
    return path if path and path[0] == start else []


from algorithms.bfs import solve as solve_bfs
from algorithms.dfs import solve as solve_dfs
from algorithms.greedy import solve as solve_greedy
from algorithms.astar import solve as solve_astar


ALGORITHMS = {
    "BFS": solve_bfs,
    "DFS": solve_dfs,
    "Greedy": solve_greedy,
    "A*": solve_astar,
}

__all__ = [
    "Position",
    "SearchResult",
    "manhattan_distance",
    "reconstruct_path",
    "solve_bfs",
    "solve_dfs",
    "solve_greedy",
    "solve_astar",
    "ALGORITHMS",
]
