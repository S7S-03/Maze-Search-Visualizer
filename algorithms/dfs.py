import time
from typing import Dict, List, Optional, Set

from algorithms import Position, SearchResult, reconstruct_path


def solve(maze, start: Position, goal: Position) -> SearchResult:

    start_time = time.perf_counter()

    if not maze.is_walkable(*start) or not maze.is_walkable(*goal):
        elapsed_ms = (time.perf_counter() - start_time) * 1000.0
        return SearchResult(
            algorithm="DFS",
            found=False,
            execution_time_ms=elapsed_ms,
        )

    stack: List[Position] = [start]
    visited: Set[Position] = set()
    came_from: Dict[Position, Optional[Position]] = {start: None}
    explored_order: List[Position] = []
    found = False

    while stack:
        current = stack.pop()

        if current in visited:
            continue

        visited.add(current)
        explored_order.append(current)

        if current == goal:
            found = True
            break


        neighbors = maze.get_neighbors(*current)
        for neighbor in reversed(neighbors):
            if neighbor not in visited:
                came_from[neighbor] = current
                stack.append(neighbor)

    path = reconstruct_path(came_from, start, goal) if found else []
    elapsed_ms = (time.perf_counter() - start_time) * 1000.0

    return SearchResult(
        algorithm="DFS",
        found=found,
        path=path,
        explored_order=explored_order,
        explored_count=len(explored_order),
        path_length=max(0, len(path) - 1) if found else 0,
        execution_time_ms=elapsed_ms,
    )
