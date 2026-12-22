# Maze Search Visualizer

## Project Overview
**Maze Search Visualizer** is an interactive Python + Tkinter desktop application designed for Artificial Intelligence Lab coursework. It allows users to generate random or custom mazes, configure Start and Goal positions, and visually compare four classical AI search algorithms step by step: **Breadth-First Search (BFS)**, **Depth-First Search (DFS)**, **Greedy Best-First Search**, and **A\* Search**.

---

## Project Objectives
- Demonstrate how uninformed search (BFS, DFS) and informed heuristic search (Greedy, A\*) explore a 2D state space differently.
- Provide a clean, modular, beginner-friendly codebase where each search algorithm lives in its own independent Python file.
- Measure and compare real algorithm performance (**Path Length**, **Explored Nodes**, and **Execution Time**) fairly on the exact same maze.

---

## Features
- **Random Maze Generation:** Generates random solvable mazes with customizable dimensions (2x2 up to 40x40) and optional **Random Seed** for reproducible experiments.
- **Custom Maze Design:** Start from an **Empty Grid** or edit any generated maze by clicking/dragging to add or remove solid black obstacles, or toggling individual wall edges.
- **Start and Goal Selection:** Move the **Start (Green)** and **Goal (Red)** cells anywhere on the grid.
- **Four Search Algorithms:** Independent implementations of **BFS**, **DFS**, **Greedy Best-First Search**, and **A\* Search** using a shared interface.
- **Step-by-Step Visualization:** Non-blocking animated exploration using a clear color system:
  - **White:** Empty cells
  - **Black:** Walls and obstacles
  - **Green (`S`):** Start position
  - **Red (`G`):** Goal position
  - **Light Blue:** Explored nodes
  - **Yellow:** Final discovered path
- **Performance Comparison:** Built-in comparison table that records Path Length, Explored Nodes, and actual Execution Time (excluding GUI animation delay) for every algorithm run on the same maze, including proper handling of unsolvable mazes.

---

## Technologies Used
- **Python 3.8+**
- **Tkinter (`tkinter`, `ttk`)** — Desktop GUI and Canvas visualization
- **Standard Library Modules:** `collections` (`deque`), `heapq`, `time`, `random`, `dataclasses`, `unittest`
- No external third-party dependencies required.

---

## Project Structure
```text
Maze-Search-Visualizer/
├── main.py                  # Application entry point
├── algorithms/
│   ├── __init__.py          # Shared SearchResult, Manhattan heuristic, path reconstruction, registry
│   ├── bfs.py               # Breadth-First Search (Queue)
│   ├── dfs.py               # Depth-First Search (Stack)
│   ├── greedy.py            # Greedy Best-First Search (Priority Queue + h(n))
│   └── astar.py             # A* Search (Priority Queue + g(n) + h(n))
├── maze/
│   ├── __init__.py
│   ├── cell.py              # Cell model (walls and obstacle state)
│   └── maze.py              # Random generation, custom grid, wall/obstacle editing, neighbors
├── gui/
│   ├── __init__.py
│   ├── graphics.py          # Color palette and geometric primitives
│   ├── controls.py          # Sidebar controls, edit modes, search buttons, legend
│   └── window.py            # Main window, responsive canvas, animation, comparison table
├── tests/
│   ├── __init__.py
│   ├── test_maze.py         # Unit tests for maze generation and editing
│   └── test_algorithms.py   # Unit tests for all four algorithms and edge cases
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

---

## Installation Requirements
- Python **3.8 or higher**
- **Tkinter** (bundled with Python on Windows and macOS; on Debian/Ubuntu Linux run `sudo apt-get install python3-tk`).

## How to Run
From inside the `Maze-Search-Visualizer` directory, run:

```bash
python main.py
```

To run the automated unit test suite:

```bash
python -m unittest discover -s tests -v
```

---

## How to Use
1. **Configure Maze:** Set **Rows**, **Cols**, and an optional **Random Seed** (leave blank for a new random maze each time).
2. **Generate or Design:**
   - Click **Generate Maze** for a random maze.
   - Click **Empty Grid** to build a custom obstacle maze from scratch.
3. **Edit the Maze:** Choose an edit mode on the left sidebar and click on the grid:
   - **Toggle Obstacle:** Click or drag to add/remove solid black obstacle blocks.
   - **Toggle Wall Edge:** Click near any cell border to open or close that wall.
   - **Set Start (Green) / Set Goal (Red):** Click any open cell to relocate Start or Goal.
4. **Run & Compare Algorithms:** Click **Solve BFS**, **Solve DFS**, **Solve Greedy**, or **Solve A\***. Each run clears the previous path overlay while keeping the exact same maze so you can compare all four results side by side in the bottom table.

---

## Algorithms Explained

### 1. Breadth-First Search (BFS) — `algorithms/bfs.py`
- **Data Structure:** FIFO Queue (`collections.deque`).
- **Behavior:** Explores all cells at distance $d$ before moving to distance $d + 1$.
- **Optimality:** Guaranteed to find the **shortest path** in an unweighted maze, though it often explores many nodes.

### 2. Depth-First Search (DFS) — `algorithms/dfs.py`
- **Data Structure:** LIFO Stack (`list`).
- **Behavior:** Follows one path as deeply as possible before backtracking at dead ends.
- **Optimality:** Finds a valid path when one exists, but does **not** guarantee the shortest path.

### 3. Greedy Best-First Search — `algorithms/greedy.py`
- **Data Structure:** Min-Heap Priority Queue (`heapq`).
- **Evaluation Function:** $f(n) = h(n)$, where $h(n) = |r_1 - r_2| + |c_1 - c_2|$ (Manhattan Distance).
- **Behavior:** Always expands the cell that appears closest to the goal. Fast and focused, but does **not** guarantee the shortest path.

### 4. A\* Search — `algorithms/astar.py`
- **Data Structure:** Min-Heap Priority Queue (`heapq`).
- **Evaluation Function:** $f(n) = g(n) + h(n)$, combining actual steps traveled $g(n)$ with Manhattan Distance $h(n)$.
- **Optimality:** Guaranteed to find an **optimal (shortest) path** on a 4-directional unweighted grid while generally exploring far fewer nodes than BFS.

---

## Performance Metrics
Every algorithm returns a standardized `SearchResult` containing:
- **Status:** `Found` or `No Path` (for unsolvable mazes).
- **Path Length:** Number of steps (moves) from Start to Goal.
- **Explored Nodes:** Total number of cells expanded by the algorithm.
- **Execution Time (ms):** Measured with `time.perf_counter()` strictly around the search computation, completely separate from GUI animation speed.

---

## Author & License
Created by **Hussein Ebrahim**.  
Licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
