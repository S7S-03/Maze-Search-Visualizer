import heapq
import time
from typing import Dict, List, Optional, Set, Tuple

from algorithms import Position, SearchResult, manhattan_distance, reconstruct_path


def solve(maze, start: Position, goal: Position) -> SearchResult:

    start_time = time.perf_counter()

    if not maze.is_walkable(*start) or not maze.is_walkable(*goal):
        elapsed_ms = (time.perf_counter() - start_time) * 1000.0
        return SearchResult(
            algorithm="Greedy",
            found=False,
            execution_time_ms=elapsed_ms,
        )


    counter = 0
    open_heap: List[Tuple[int, int, Position]] = [
        (manhattan_distance(start, goal), counter, start)
    ]
    visited: Set[Position] = set()
    came_from: Dict[Position, Optional[Position]] = {start: None}
    explored_order: List[Position] = []
    found = False

    while open_heap:
        _, _, current = heapq.heappop(open_heap)

        if current in visited:
            continue

        visited.add(current)
        explored_order.append(current)

        if current == goal:
            found = True
            break

        for neighbor in maze.get_neighbors(*current):
            if neighbor not in visited:
                if neighbor not in came_from:
                    came_from[neighbor] = current
                counter += 1
                h_score = manhattan_distance(neighbor, goal)
                heapq.heappush(open_heap, (h_score, counter, neighbor))

    path = reconstruct_path(came_from, start, goal) if found else []
    elapsed_ms = (time.perf_counter() - start_time) * 1000.0

    return SearchResult(
        algorithm="Greedy",
        found=found,
        path=path,
        explored_order=explored_order,
        explored_count=len(explored_order),
        path_length=max(0, len(path) - 1) if found else 0,
        execution_time_ms=elapsed_ms,
    )
