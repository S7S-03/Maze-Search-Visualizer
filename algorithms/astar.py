import heapq
import time
from typing import Dict, List, Optional, Set, Tuple

from algorithms import Position, SearchResult, manhattan_distance, reconstruct_path


def solve(maze, start: Position, goal: Position) -> SearchResult:

    start_time = time.perf_counter()

    if not maze.is_walkable(*start) or not maze.is_walkable(*goal):
        elapsed_ms = (time.perf_counter() - start_time) * 1000.0
        return SearchResult(
            algorithm="A*",
            found=False,
            execution_time_ms=elapsed_ms,
        )


    counter = 0
    start_h = manhattan_distance(start, goal)
    open_heap: List[Tuple[int, int, int, Position]] = [(start_h, start_h, counter, start)]

    g_score: Dict[Position, int] = {start: 0}
    came_from: Dict[Position, Optional[Position]] = {start: None}
    closed_set: Set[Position] = set()
    explored_order: List[Position] = []
    found = False

    while open_heap:
        _, _, _, current = heapq.heappop(open_heap)

        if current in closed_set:
            continue

        closed_set.add(current)
        explored_order.append(current)

        if current == goal:
            found = True
            break

        current_g = g_score[current]

        for neighbor in maze.get_neighbors(*current):
            if neighbor in closed_set:
                continue

            tentative_g = current_g + 1
            if tentative_g < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                h_score = manhattan_distance(neighbor, goal)
                f_score = tentative_g + h_score
                counter += 1
                heapq.heappush(open_heap, (f_score, h_score, counter, neighbor))

    path = reconstruct_path(came_from, start, goal) if found else []
    elapsed_ms = (time.perf_counter() - start_time) * 1000.0

    return SearchResult(
        algorithm="A*",
        found=found,
        path=path,
        explored_order=explored_order,
        explored_count=len(explored_order),
        path_length=max(0, len(path) - 1) if found else 0,
        execution_time_ms=elapsed_ms,
    )
