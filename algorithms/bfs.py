from collections import deque
import time
from typing import Dict, List, Optional, Set

from algorithms import Position, SearchResult, reconstruct_path


def solve(maze, start: Position, goal: Position) -> SearchResult:

    start_time = time.perf_counter()

    if not maze.is_walkable(*start) or not maze.is_walkable(*goal):
        elapsed_ms = (time.perf_counter() - start_time) * 1000.0
        return SearchResult(
            algorithm="BFS",
            found=False,
            execution_time_ms=elapsed_ms,
        )

    queue: deque[Position] = deque([start])
    visited: Set[Position] = {start}
    came_from: Dict[Position, Optional[Position]] = {start: None}
    explored_order: List[Position] = []
    found = False

    while queue:
        current = queue.popleft()
        explored_order.append(current)

        if current == goal:
            found = True
            break

        for neighbor in maze.get_neighbors(*current):
            if neighbor not in visited:
                visited.add(neighbor)
                came_from[neighbor] = current
                queue.append(neighbor)

    path = reconstruct_path(came_from, start, goal) if found else []
    elapsed_ms = (time.perf_counter() - start_time) * 1000.0

    return SearchResult(
        algorithm="BFS",
        found=found,
        path=path,
        explored_order=explored_order,
        explored_count=len(explored_order),
        path_length=max(0, len(path) - 1) if found else 0,
        execution_time_ms=elapsed_ms,
    )
