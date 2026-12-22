import tkinter as tk
from gui.graphics import COLORS


class ControlsPanel(tk.Frame):


    def __init__(self, parent, callbacks: dict):
        super().__init__(
            parent,
            bg="#FFFFFF",
            width=280,
            highlightbackground="#CBD5E1",
            highlightthickness=1,
        )
        self.callbacks = callbacks
        self.pack_propagate(False)

        self.edit_mode = tk.StringVar(value="obstacle")
        self._build_ui()

    def _build_ui(self):
        px = 16


        tk.Label(
            self,
            text="Maze Search Visualizer",
            font=("Segoe UI", 14, "bold"),
            bg="#FFFFFF",
            fg="#0F172A",
        ).pack(anchor="w", padx=px, pady=(14, 2))

        tk.Label(
            self,
            text="AI Pathfinding: BFS, DFS, Greedy & A*",
            font=("Segoe UI", 9),
            bg="#FFFFFF",
            fg="#64748B",
        ).pack(anchor="w", padx=px, pady=(0, 10))

        self._divider(px)


        self._section_header("MAZE CONFIGURATION", px)

        dims_frame = tk.Frame(self, bg="#FFFFFF")
        dims_frame.pack(fill=tk.X, padx=px, pady=(0, 6))

        rows_col = tk.Frame(dims_frame, bg="#FFFFFF")
        rows_col.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 6))
        self.row_input = self._labeled_entry(rows_col, "Rows (2-40)", "15")

        cols_col = tk.Frame(dims_frame, bg="#FFFFFF")
        cols_col.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(6, 0))
        self.col_input = self._labeled_entry(cols_col, "Cols (2-40)", "15")

        seed_frame = tk.Frame(self, bg="#FFFFFF")
        seed_frame.pack(fill=tk.X, padx=px, pady=(0, 8))
        self.seed_input = self._labeled_entry(seed_frame, "Random Seed (blank = random)", "42")

        gen_row = tk.Frame(self, bg="#FFFFFF")
        gen_row.pack(fill=tk.X, padx=px, pady=(2, 10))

        self.generate_btn = self._button(
            gen_row,
            text="Generate Maze",
            command=self.callbacks["generate_random"],
            bg="#2563EB",
            active_bg="#1D4ED8",
        )
        self.generate_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))

        self.empty_btn = self._button(
            gen_row,
            text="Empty Grid",
            command=self.callbacks["generate_empty"],
            bg="#475569",
            active_bg="#334155",
        )
        self.empty_btn.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(4, 0))

        self._divider(px)


        self._section_header("CLICK ON MAZE TO EDIT", px)

        modes_frame = tk.Frame(self, bg="#FFFFFF")
        modes_frame.pack(fill=tk.X, padx=px, pady=(0, 10))

        modes = [
            ("Toggle Obstacle", "obstacle"),
            ("Toggle Wall Edge", "wall"),
            ("Set Start (Green)", "start"),
            ("Set Goal (Red)", "goal"),
        ]
        for idx, (label, value) in enumerate(modes):
            rb = tk.Radiobutton(
                modes_frame,
                text=label,
                variable=self.edit_mode,
                value=value,
                font=("Segoe UI", 9),
                bg="#FFFFFF",
                fg="#1E293B",
                activebackground="#FFFFFF",
                selectcolor="#E2E8F0",
                anchor="w",
            )
            rb.grid(row=idx // 2, column=idx % 2, sticky="w", padx=(0, 6), pady=1)

        self._divider(px)


        self._section_header("SEARCH ALGORITHMS", px)

        algo_grid = tk.Frame(self, bg="#FFFFFF")
        algo_grid.pack(fill=tk.X, padx=px, pady=(0, 8))
        algo_grid.columnconfigure(0, weight=1)
        algo_grid.columnconfigure(1, weight=1)

        self.bfs_btn = self._button(
            algo_grid,
            text="Solve BFS",
            command=lambda: self.callbacks["solve"]("BFS"),
            bg="#059669",
            active_bg="#047857",
        )
        self.bfs_btn.grid(row=0, column=0, sticky="ew", padx=(0, 4), pady=(0, 6))

        self.dfs_btn = self._button(
            algo_grid,
            text="Solve DFS",
            command=lambda: self.callbacks["solve"]("DFS"),
            bg="#D97706",
            active_bg="#B45309",
        )
        self.dfs_btn.grid(row=0, column=1, sticky="ew", padx=(4, 0), pady=(0, 6))

        self.greedy_btn = self._button(
            algo_grid,
            text="Solve Greedy",
            command=lambda: self.callbacks["solve"]("Greedy"),
            bg="#7C3AED",
            active_bg="#6D28D9",
        )
        self.greedy_btn.grid(row=1, column=0, sticky="ew", padx=(0, 4))

        self.astar_btn = self._button(
            algo_grid,
            text="Solve A*",
            command=lambda: self.callbacks["solve"]("A*"),
            bg="#0284C7",
            active_bg="#0369A1",
        )
        self.astar_btn.grid(row=1, column=1, sticky="ew", padx=(4, 0))


        action_row = tk.Frame(self, bg="#FFFFFF")
        action_row.pack(fill=tk.X, padx=px, pady=(2, 10))

        self.clear_search_btn = self._button(
            action_row,
            text="Clear Search",
            command=self.callbacks["clear_search"],
            bg="#64748B",
            active_bg="#475569",
        )
        self.clear_search_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))

        self.reset_btn = self._button(
            action_row,
            text="Reset Maze",
            command=self.callbacks["reset_maze"],
            bg="#DC2626",
            active_bg="#B91C1C",
        )
        self.reset_btn.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(4, 0))


        self.status_label = tk.Label(
            self,
            text="Generate a maze or click Empty Grid to start.",
            font=("Segoe UI", 9),
            bg="#F8FAFC",
            fg="#334155",
            justify=tk.LEFT,
            wraplength=235,
            padx=8,
            pady=6,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
        )
        self.status_label.pack(fill=tk.X, padx=px, pady=(0, 10))


        legend_frame = tk.Frame(self, bg="#FFFFFF")
        legend_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=px, pady=(0, 12))

        tk.Label(
            legend_frame,
            text="COLOR LEGEND",
            font=("Segoe UI", 8, "bold"),
            bg="#FFFFFF",
            fg="#64748B",
        ).pack(anchor="w", pady=(0, 4))

        legend_grid = tk.Frame(legend_frame, bg="#FFFFFF")
        legend_grid.pack(fill=tk.X)

        items = [
            (COLORS["empty"], "Empty"),
            (COLORS["wall"], "Wall / Obstacle"),
            (COLORS["start"], "Start (S)"),
            (COLORS["goal"], "Goal (G)"),
            (COLORS["explored"], "Explored"),
            (COLORS["path"], "Final Path"),
        ]
        for idx, (color, text) in enumerate(items):
            cell = tk.Frame(legend_grid, bg="#FFFFFF")
            cell.grid(row=idx // 2, column=idx % 2, sticky="w", padx=(0, 8), pady=1)
            swatch = tk.Canvas(
                cell,
                width=12,
                height=12,
                bg=color,
                highlightbackground="#94A3B8",
                highlightthickness=1,
            )
            swatch.pack(side=tk.LEFT, padx=(0, 5))
            tk.Label(cell, text=text, font=("Segoe UI", 8), bg="#FFFFFF", fg="#334155").pack(side=tk.LEFT)

    def _divider(self, px: int):
        tk.Frame(self, height=1, bg="#E2E8F0").pack(fill=tk.X, padx=px, pady=(0, 10))

    def _section_header(self, text: str, px: int):
        tk.Label(
            self,
            text=text,
            font=("Segoe UI", 8, "bold"),
            bg="#FFFFFF",
            fg="#475569",
        ).pack(anchor="w", padx=px, pady=(0, 6))

    def _labeled_entry(self, parent, label_text: str, default: str) -> tk.Entry:
        tk.Label(
            parent,
            text=label_text,
            font=("Segoe UI", 8),
            bg="#FFFFFF",
            fg="#334155",
        ).pack(anchor="w", pady=(0, 2))
        entry = tk.Entry(
            parent,
            font=("Segoe UI", 10),
            bg="#F8FAFC",
            fg="#0F172A",
            relief=tk.FLAT,
            highlightbackground="#CBD5E1",
            highlightcolor="#2563EB",
            highlightthickness=1,
        )
        entry.insert(0, default)
        entry.pack(fill=tk.X, ipady=4)
        return entry

    def _button(self, parent, text: str, command, bg: str, active_bg: str) -> tk.Button:
        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 9, "bold"),
            bg=bg,
            fg="#FFFFFF",
            activebackground=active_bg,
            activeforeground="#FFFFFF",
            disabledforeground="#E2E8F0",
            relief=tk.FLAT,
            cursor="hand2",
            pady=6,
        )

    def set_status(self, message: str, is_error: bool = False):
        self.status_label.config(
            text=message,
            fg="#DC2626" if is_error else "#334155",
        )

    def set_controls_state(self, can_generate: bool, can_solve: bool, can_reset: bool):
        gen_state = tk.NORMAL if can_generate else tk.DISABLED
        solve_state = tk.NORMAL if can_solve else tk.DISABLED
        reset_state = tk.NORMAL if can_reset else tk.DISABLED

        self.generate_btn.config(state=gen_state)
        self.empty_btn.config(state=gen_state)
        self.bfs_btn.config(state=solve_state)
        self.dfs_btn.config(state=solve_state)
        self.greedy_btn.config(state=solve_state)
        self.astar_btn.config(state=solve_state)
        self.clear_search_btn.config(state=solve_state)
        self.reset_btn.config(state=reset_state)
