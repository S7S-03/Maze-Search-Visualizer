import tkinter as tk
from tkinter import ttk
from typing import Dict, Optional, Set, Tuple

from algorithms import ALGORITHMS, Position, SearchResult
from gui.controls import ControlsPanel
from gui.graphics import COLORS
from maze.maze import Maze


class Window:


    def __init__(self, title: str = "Maze Search Visualizer", width: int = 1140, height: int = 740):
        self.root = tk.Tk()
        self.root.title(title)
        self.root.configure(bg="#F1F5F9")
        self.root.protocol("WM_DELETE_WINDOW", self.close)

        self._configure_geometry(width, height)

        self.maze: Optional[Maze] = None
        self.is_animating = False
        self._after_id: Optional[str] = None


        self.cell_size = 25
        self.offset_x = 0
        self.offset_y = 0


        self.explored_cells: Set[Position] = set()
        self.path_cells: Set[Position] = set()


        self.comparison_results: Dict[str, SearchResult] = {}


        self._drag_paint_state: Optional[bool] = None

        self._build_layout()

        self.root.after(100, self.generate_random_maze)

    def _configure_geometry(self, width: int, height: int):
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        win_w = min(max(width, 960), screen_w - 60)
        win_h = min(max(height, 680), screen_h - 80)

        pos_x = (screen_w - win_w) // 2
        pos_y = (screen_h - win_h) // 2

        self.root.geometry(f"{win_w}x{win_h}+{pos_x}+{pos_y}")
        self.root.minsize(920, 640)

    def _build_layout(self):
        main_frame = tk.Frame(self.root, bg="#F1F5F9")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=14, pady=14)


        callbacks = {
            "generate_random": self.generate_random_maze,
            "generate_empty": self.generate_empty_maze,
            "solve": self.run_algorithm,
            "clear_search": self.clear_search_results,
            "reset_maze": self.reset_maze,
        }
        self.controls = ControlsPanel(main_frame, callbacks)
        self.controls.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 14))


        right_frame = tk.Frame(main_frame, bg="#F1F5F9")
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)


        canvas_card = tk.Frame(
            right_frame,
            bg="#FFFFFF",
            highlightbackground="#CBD5E1",
            highlightthickness=1,
        )
        canvas_card.pack(side=tk.TOP, fill=tk.BOTH, expand=True, pady=(0, 12))

        self.canvas = tk.Canvas(canvas_card, bg=COLORS["empty"], highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.canvas.bind("<Configure>", self._on_canvas_resize)
        self.canvas.bind("<Button-1>", self._on_canvas_click)
        self.canvas.bind("<B1-Motion>", self._on_canvas_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_canvas_release)


        metrics_card = tk.Frame(
            right_frame,
            bg="#FFFFFF",
            highlightbackground="#CBD5E1",
            highlightthickness=1,
        )
        metrics_card.pack(side=tk.BOTTOM, fill=tk.X)

        header_row = tk.Frame(metrics_card, bg="#FFFFFF")
        header_row.pack(fill=tk.X, padx=12, pady=(8, 4))

        tk.Label(
            header_row,
            text="ALGORITHM PERFORMANCE COMPARISON (SAME MAZE)",
            font=("Segoe UI", 9, "bold"),
            bg="#FFFFFF",
            fg="#334155",
        ).pack(side=tk.LEFT)

        tk.Label(
            header_row,
            text="Execution time excludes GUI animation delay",
            font=("Segoe UI", 8),
            bg="#FFFFFF",
            fg="#64748B",
        ).pack(side=tk.RIGHT)

        style = ttk.Style()
        style.configure("Metrics.Treeview", font=("Segoe UI", 9), rowheight=24)
        style.configure("Metrics.Treeview.Heading", font=("Segoe UI", 9, "bold"))

        columns = ("algorithm", "status", "path_length", "explored", "time_ms")
        self.metrics_tree = ttk.Treeview(
            metrics_card,
            columns=columns,
            show="headings",
            height=4,
            style="Metrics.Treeview",
        )
        self.metrics_tree.heading("algorithm", text="Algorithm")
        self.metrics_tree.heading("status", text="Status")
        self.metrics_tree.heading("path_length", text="Path Length (Steps)")
        self.metrics_tree.heading("explored", text="Explored Nodes")
        self.metrics_tree.heading("time_ms", text="Execution Time (ms)")

        self.metrics_tree.column("algorithm", width=110, anchor="center")
        self.metrics_tree.column("status", width=100, anchor="center")
        self.metrics_tree.column("path_length", width=140, anchor="center")
        self.metrics_tree.column("explored", width=130, anchor="center")
        self.metrics_tree.column("time_ms", width=140, anchor="center")

        self.metrics_tree.pack(fill=tk.X, padx=12, pady=(0, 10))


    def _parse_inputs(self) -> Optional[Tuple[int, int, Optional[int]]]:
        try:
            rows = int(self.controls.row_input.get().strip())
            cols = int(self.controls.col_input.get().strip())
            seed_str = self.controls.seed_input.get().strip()
            seed = int(seed_str) if seed_str != "" else None
        except ValueError:
            self.controls.set_status("Please enter valid whole numbers.", is_error=True)
            return None

        if rows < 2 or cols < 2 or rows > 40 or cols > 40:
            self.controls.set_status("Rows and Columns must be between 2 and 40.", is_error=True)
            return None

        return rows, cols, seed

    def generate_random_maze(self):
        self._cancel_animation()
        parsed = self._parse_inputs()
        if parsed is None:
            return

        rows, cols, seed = parsed
        self.maze = Maze(rows, cols, seed=seed, empty=False)
        self.explored_cells.clear()
        self.path_cells.clear()
        self._clear_comparison_table()

        self.controls.set_controls_state(can_generate=True, can_solve=True, can_reset=True)
        seed_info = f"seed={seed}" if seed is not None else "random seed"
        self.controls.set_status(f"Generated {rows}x{cols} maze ({seed_info}). Select an algorithm to solve.")
        self.draw_maze()

    def generate_empty_maze(self):
        self._cancel_animation()
        parsed = self._parse_inputs()
        if parsed is None:
            return

        rows, cols, _ = parsed
        self.maze = Maze(rows, cols, empty=True)
        self.explored_cells.clear()
        self.path_cells.clear()
        self._clear_comparison_table()

        self.controls.set_controls_state(can_generate=True, can_solve=True, can_reset=True)
        self.controls.set_status(f"Created {rows}x{cols} empty grid. Click/drag cells to add obstacles.")
        self.draw_maze()

    def clear_search_results(self):
        self._cancel_animation()
        self.explored_cells.clear()
        self.path_cells.clear()
        if self.maze is not None:
            self.controls.set_controls_state(can_generate=True, can_solve=True, can_reset=True)
            self.controls.set_status("Search visualization cleared. Ready to run another algorithm.")
            self.draw_maze()

    def reset_maze(self):
        self._cancel_animation()
        self.maze = None
        self.explored_cells.clear()
        self.path_cells.clear()
        self._clear_comparison_table()
        self.controls.set_controls_state(can_generate=True, can_solve=False, can_reset=True)
        self.controls.set_status("Maze cleared. Click 'Generate Maze' or 'Empty Grid'.")
        self._draw_placeholder()


    def run_algorithm(self, algo_name: str):
        if self.maze is None or self.is_animating:
            return

        solver = ALGORITHMS.get(algo_name)
        if solver is None:
            return


        self.explored_cells.clear()
        self.path_cells.clear()
        self.draw_maze()


        result = solver(self.maze, self.maze.start, self.maze.goal)

        self.is_animating = True
        self.controls.set_controls_state(can_generate=False, can_solve=False, can_reset=False)
        self.controls.set_status(f"Visualizing {algo_name} exploration...")

        self._animate_search(result)

    def _animate_search(self, result: SearchResult):

        explored_list = result.explored_order
        path_list = result.path


        total_cells = self.maze.num_rows * self.maze.num_cols if self.maze else 225
        delay_ms = 12 if total_cells <= 400 else 4
        batch_size = 1 if total_cells <= 400 else 3

        def step_explored(index: int):
            if not self.is_animating or self.maze is None:
                return

            end_idx = min(index + batch_size, len(explored_list))
            for i in range(index, end_idx):
                pos = explored_list[i]
                self.explored_cells.add(pos)
                self._draw_cell(pos[0], pos[1])

            if end_idx < len(explored_list):
                self._after_id = self.root.after(delay_ms, step_explored, end_idx)
            else:
                step_path(0)

        def step_path(index: int):
            if not self.is_animating or self.maze is None:
                return

            if index < len(path_list):
                pos = path_list[index]
                self.path_cells.add(pos)
                self._draw_cell(pos[0], pos[1])
                self._after_id = self.root.after(18, step_path, index + 1)
            else:
                self._finish_animation(result)

        step_explored(0)

    def _finish_animation(self, result: SearchResult):
        self.is_animating = False
        self._after_id = None
        self.controls.set_controls_state(can_generate=True, can_solve=True, can_reset=True)


        self.comparison_results[result.algorithm] = result
        self._refresh_comparison_table()

        if result.found:
            self.controls.set_status(
                f"{result.algorithm} found path: {result.path_length} steps, "
                f"{result.explored_count} explored ({result.execution_time_ms:.3f} ms)."
            )
        else:
            self.controls.set_status(
                f"{result.algorithm}: No path exists! "
                f"Explored {result.explored_count} nodes ({result.execution_time_ms:.3f} ms).",
                is_error=True,
            )

    def _cancel_animation(self):
        if self._after_id is not None:
            try:
                self.root.after_cancel(self._after_id)
            except tk.TclError:
                pass
            self._after_id = None
        self.is_animating = False

    def _clear_comparison_table(self):
        self.comparison_results.clear()
        for row_id in self.metrics_tree.get_children():
            self.metrics_tree.delete(row_id)

    def _refresh_comparison_table(self):
        for row_id in self.metrics_tree.get_children():
            self.metrics_tree.delete(row_id)

        for algo_name in ("BFS", "DFS", "Greedy", "A*"):
            res = self.comparison_results.get(algo_name)
            if res is None:
                continue
            status_text = "Found" if res.found else "No Path"
            length_text = str(res.path_length) if res.found else "—"
            self.metrics_tree.insert(
                "",
                tk.END,
                values=(
                    res.algorithm,
                    status_text,
                    length_text,
                    res.explored_count,
                    f"{res.execution_time_ms:.3f}",
                ),
            )


    def _draw_placeholder(self):
        self.canvas.delete("all")
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        if w > 10 and h > 10:
            self.canvas.create_text(
                w // 2,
                h // 2 - 12,
                text="Maze Search Visualizer",
                font=("Segoe UI", 16, "bold"),
                fill="#94A3B8",
            )
            self.canvas.create_text(
                w // 2,
                h // 2 + 16,
                text="Click 'Generate Maze' or 'Empty Grid' on the left to begin.",
                font=("Segoe UI", 10),
                fill="#94A3B8",
            )

    def draw_maze(self):

        self.canvas.delete("all")
        if self.maze is None:
            self._draw_placeholder()
            return

        canvas_w = self.canvas.winfo_width()
        canvas_h = self.canvas.winfo_height()
        if canvas_w <= 10 or canvas_h <= 10:
            return

        padding = 18
        avail_w = max(canvas_w - 2 * padding, 80)
        avail_h = max(canvas_h - 2 * padding, 80)

        self.cell_size = max(
            min(avail_w // self.maze.num_cols, avail_h // self.maze.num_rows),
            8,
        )

        maze_w = self.cell_size * self.maze.num_cols
        maze_h = self.cell_size * self.maze.num_rows
        self.offset_x = (canvas_w - maze_w) // 2
        self.offset_y = (canvas_h - maze_h) // 2

        for row in range(self.maze.num_rows):
            for col in range(self.maze.num_cols):
                self._draw_cell(row, col)

    def _draw_cell(self, row: int, col: int):

        if self.maze is None:
            return

        cell = self.maze.cells[row][col]
        x1 = self.offset_x + col * self.cell_size
        y1 = self.offset_y + row * self.cell_size
        x2 = x1 + self.cell_size
        y2 = y1 + self.cell_size

        pos = (row, col)
        if cell.is_blocked:
            fill = COLORS["wall"]
        elif pos == self.maze.start:
            fill = COLORS["start"]
        elif pos == self.maze.goal:
            fill = COLORS["goal"]
        elif pos in self.path_cells:
            fill = COLORS["path"]
        elif pos in self.explored_cells:
            fill = COLORS["explored"]
        else:
            fill = COLORS["empty"]


        tag = f"cell_{row}_{col}"
        self.canvas.delete(tag)

        self.canvas.create_rectangle(
            x1, y1, x2, y2,
            fill=fill,
            outline=COLORS["grid_line"],
            width=1,
            tags=tag,
        )


        if self.cell_size >= 16 and (pos == self.maze.start or pos == self.maze.goal):
            marker = "S" if pos == self.maze.start else "G"
            if self.maze.start == self.maze.goal:
                marker = "S/G"
            font_size = max(8, min(14, self.cell_size // 2))
            self.canvas.create_text(
                (x1 + x2) // 2,
                (y1 + y2) // 2,
                text=marker,
                fill="#FFFFFF",
                font=("Segoe UI", font_size, "bold"),
                tags=tag,
            )


        wall_w = 2 if self.cell_size >= 14 else 1
        if cell.has_top_wall:
            self.canvas.create_line(x1, y1, x2, y1, fill=COLORS["wall"], width=wall_w, tags=tag)
        if cell.has_right_wall:
            self.canvas.create_line(x2, y1, x2, y2, fill=COLORS["wall"], width=wall_w, tags=tag)
        if cell.has_bottom_wall:
            self.canvas.create_line(x1, y2, x2, y2, fill=COLORS["wall"], width=wall_w, tags=tag)
        if cell.has_left_wall:
            self.canvas.create_line(x1, y1, x1, y2, fill=COLORS["wall"], width=wall_w, tags=tag)

    def _on_canvas_resize(self, _event):
        if self.maze is None:
            self._draw_placeholder()
        else:
            self.draw_maze()


    def _pixel_to_cell(self, x: int, y: int) -> Optional[Tuple[int, int, float, float]]:
        if self.maze is None or self.cell_size <= 0:
            return None
        col = (x - self.offset_x) // self.cell_size
        row = (y - self.offset_y) // self.cell_size
        if not self.maze.in_bounds(row, col):
            return None

        local_x = (x - (self.offset_x + col * self.cell_size)) / self.cell_size
        local_y = (y - (self.offset_y + row * self.cell_size)) / self.cell_size
        return int(row), int(col), local_x, local_y

    def _invalidate_after_edit(self):

        if self.explored_cells or self.path_cells or self.comparison_results:
            self.explored_cells.clear()
            self.path_cells.clear()
            self._clear_comparison_table()
            self.draw_maze()

    def _on_canvas_click(self, event):
        if self.maze is None or self.is_animating:
            return

        hit = self._pixel_to_cell(event.x, event.y)
        if hit is None:
            return
        row, col, local_x, local_y = hit
        mode = self.controls.edit_mode.get()

        if mode == "obstacle":
            if (row, col) == self.maze.start or (row, col) == self.maze.goal:
                return
            new_state = not self.maze.cells[row][col].is_blocked
            self._drag_paint_state = new_state
            self.maze.set_obstacle(row, col, new_state)
            self._invalidate_after_edit()
            self._draw_cell(row, col)

        elif mode == "wall":

            distances = {
                "top": local_y,
                "bottom": 1.0 - local_y,
                "left": local_x,
                "right": 1.0 - local_x,
            }
            nearest_edge = min(distances, key=distances.get)
            if self.maze.toggle_wall(row, col, nearest_edge):
                self._invalidate_after_edit()
                self.draw_maze()

        elif mode == "start":
            old_start = self.maze.start
            if self.maze.set_start(row, col):
                self._invalidate_after_edit()
                self._draw_cell(*old_start)
                self._draw_cell(row, col)
                self.controls.set_status(f"Start moved to ({row}, {col}).")

        elif mode == "goal":
            old_goal = self.maze.goal
            if self.maze.set_goal(row, col):
                self._invalidate_after_edit()
                self._draw_cell(*old_goal)
                self._draw_cell(row, col)
                self.controls.set_status(f"Goal moved to ({row}, {col}).")

    def _on_canvas_drag(self, event):
        if self.maze is None or self.is_animating:
            return
        if self.controls.edit_mode.get() != "obstacle" or self._drag_paint_state is None:
            return

        hit = self._pixel_to_cell(event.x, event.y)
        if hit is None:
            return
        row, col, _, _ = hit
        if self.maze.cells[row][col].is_blocked != self._drag_paint_state:
            if self.maze.set_obstacle(row, col, self._drag_paint_state):
                self._invalidate_after_edit()
                self._draw_cell(row, col)

    def _on_canvas_release(self, _event):
        self._drag_paint_state = None


    def run(self):

        self.root.mainloop()

    def close(self):
        self._cancel_animation()
        self.root.destroy()
