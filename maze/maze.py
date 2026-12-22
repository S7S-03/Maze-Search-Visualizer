import random
from typing import List, Optional, Tuple

from maze.cell import Cell

Position = Tuple[int, int]


class Maze:


    def __init__(
        self,
        num_rows: int,
        num_cols: int,
        seed: Optional[int] = None,
        empty: bool = False,
    ):
        if num_rows < 2 or num_cols < 2:
            raise ValueError("Maze dimensions must be at least 2x2.")

        self.num_rows = num_rows
        self.num_cols = num_cols
        self.seed = seed


        self.start: Position = (0, 0)
        self.goal: Position = (num_rows - 1, num_cols - 1)

        self.cells: List[List[Cell]] = []
        self._create_cells()

        if empty:
            self._open_internal_walls()
        else:
            self._generate_random_maze(seed)

    def _create_cells(self):

        self.cells = [
            [Cell(row, col) for col in range(self.num_cols)]
            for row in range(self.num_rows)
        ]

    def _open_internal_walls(self):

        for row in range(self.num_rows):
            for col in range(self.num_cols):
                cell = self.cells[row][col]
                cell.has_top_wall = row == 0
                cell.has_bottom_wall = row == self.num_rows - 1
                cell.has_left_wall = col == 0
                cell.has_right_wall = col == self.num_cols - 1
                cell.is_blocked = False
                cell.visited = False

    def _generate_random_maze(self, seed: Optional[int] = None):

        rng = random.Random(seed)
        stack: List[Position] = [(0, 0)]
        self.cells[0][0].visited = True

        while stack:
            row, col = stack[-1]
            current = self.cells[row][col]

            unvisited_neighbors = []
            if row - 1 >= 0 and not self.cells[row - 1][col].visited:
                unvisited_neighbors.append(("top", row - 1, col))
            if col - 1 >= 0 and not self.cells[row][col - 1].visited:
                unvisited_neighbors.append(("left", row, col - 1))
            if row + 1 < self.num_rows and not self.cells[row + 1][col].visited:
                unvisited_neighbors.append(("bottom", row + 1, col))
            if col + 1 < self.num_cols and not self.cells[row][col + 1].visited:
                unvisited_neighbors.append(("right", row, col + 1))

            if not unvisited_neighbors:
                stack.pop()
                continue

            direction, next_row, next_col = rng.choice(unvisited_neighbors)
            next_cell = self.cells[next_row][next_col]

            if direction == "top":
                current.has_top_wall = False
                next_cell.has_bottom_wall = False
            elif direction == "left":
                current.has_left_wall = False
                next_cell.has_right_wall = False
            elif direction == "bottom":
                current.has_bottom_wall = False
                next_cell.has_top_wall = False
            elif direction == "right":
                current.has_right_wall = False
                next_cell.has_left_wall = False

            next_cell.visited = True
            stack.append((next_row, next_col))

        self.reset_visited()

    def reset_visited(self):

        for row in range(self.num_rows):
            for col in range(self.num_cols):
                self.cells[row][col].visited = False

    def in_bounds(self, row: int, col: int) -> bool:

        return 0 <= row < self.num_rows and 0 <= col < self.num_cols

    def is_walkable(self, row: int, col: int) -> bool:

        return self.in_bounds(row, col) and not self.cells[row][col].is_blocked

    def get_neighbors(self, row: int, col: int) -> List[Position]:

        if not self.is_walkable(row, col):
            return []

        cell = self.cells[row][col]
        neighbors: List[Position] = []


        if (
            row - 1 >= 0
            and not cell.has_top_wall
            and not self.cells[row - 1][col].has_bottom_wall
            and not self.cells[row - 1][col].is_blocked
        ):
            neighbors.append((row - 1, col))


        if (
            col + 1 < self.num_cols
            and not cell.has_right_wall
            and not self.cells[row][col + 1].has_left_wall
            and not self.cells[row][col + 1].is_blocked
        ):
            neighbors.append((row, col + 1))


        if (
            row + 1 < self.num_rows
            and not cell.has_bottom_wall
            and not self.cells[row + 1][col].has_top_wall
            and not self.cells[row + 1][col].is_blocked
        ):
            neighbors.append((row + 1, col))


        if (
            col - 1 >= 0
            and not cell.has_left_wall
            and not self.cells[row][col - 1].has_right_wall
            and not self.cells[row][col - 1].is_blocked
        ):
            neighbors.append((row, col - 1))

        return neighbors

    def set_start(self, row: int, col: int) -> bool:

        if not self.in_bounds(row, col):
            return False
        if self.cells[row][col].is_blocked:
            return False
        self.start = (row, col)
        return True

    def set_goal(self, row: int, col: int) -> bool:

        if not self.in_bounds(row, col):
            return False
        if self.cells[row][col].is_blocked:
            return False
        self.goal = (row, col)
        return True

    def set_obstacle(self, row: int, col: int, blocked: bool) -> bool:

        if not self.in_bounds(row, col):
            return False
        if blocked and ((row, col) == self.start or (row, col) == self.goal):
            return False
        self.cells[row][col].is_blocked = blocked
        return True

    def toggle_obstacle(self, row: int, col: int) -> bool:

        if not self.in_bounds(row, col):
            return False
        if (row, col) == self.start or (row, col) == self.goal:
            return False
        self.cells[row][col].is_blocked = not self.cells[row][col].is_blocked
        return True

    def toggle_wall(self, row: int, col: int, direction: str) -> bool:

        if not self.in_bounds(row, col):
            return False

        cell = self.cells[row][col]
        if direction == "top" and row - 1 >= 0:
            new_state = not cell.has_top_wall
            cell.has_top_wall = new_state
            self.cells[row - 1][col].has_bottom_wall = new_state
            return True
        if direction == "bottom" and row + 1 < self.num_rows:
            new_state = not cell.has_bottom_wall
            cell.has_bottom_wall = new_state
            self.cells[row + 1][col].has_top_wall = new_state
            return True
        if direction == "left" and col - 1 >= 0:
            new_state = not cell.has_left_wall
            cell.has_left_wall = new_state
            self.cells[row][col - 1].has_right_wall = new_state
            return True
        if direction == "right" and col + 1 < self.num_cols:
            new_state = not cell.has_right_wall
            cell.has_right_wall = new_state
            self.cells[row][col + 1].has_left_wall = new_state
            return True

        return False
