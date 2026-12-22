import unittest
from algorithms import ALGORITHMS, SearchResult
from maze.maze import Maze


class TestSearchAlgorithms(unittest.TestCase):
    def _assert_valid_path(self, maze: Maze, result: SearchResult, start, goal):
        self.assertTrue(result.found, f"{result.algorithm} failed to find a valid path")
        self.assertEqual(result.path[0], start)
        self.assertEqual(result.path[-1], goal)
        self.assertEqual(result.path_length, len(result.path) - 1)
        self.assertEqual(result.explored_count, len(result.explored_order))
        self.assertGreaterEqual(result.explored_count, 1)
        self.assertGreaterEqual(result.execution_time_ms, 0.0)


        for i in range(len(result.path) - 1):
            curr = result.path[i]
            nxt = result.path[i + 1]
            self.assertIn(
                nxt,
                maze.get_neighbors(*curr),
                f"{result.algorithm} made illegal move {curr} -> {nxt}",
            )

    def test_all_algorithms_on_random_maze(self):
        maze = Maze(15, 15, seed=42)
        results = {}
        for name, solver in ALGORITHMS.items():
            res = solver(maze, maze.start, maze.goal)
            self._assert_valid_path(maze, res, maze.start, maze.goal)
            results[name] = res


        self.assertEqual(results["BFS"].path_length, results["A*"].path_length)

    def test_start_equals_goal(self):
        maze = Maze(5, 5, seed=10)
        pos = (2, 2)
        for name, solver in ALGORITHMS.items():
            res = solver(maze, pos, pos)
            self.assertTrue(res.found, f"{name} should succeed when start == goal")
            self.assertEqual(res.path, [pos])
            self.assertEqual(res.path_length, 0)
            self.assertEqual(res.explored_count, 1)

    def test_unsolvable_maze(self):
        maze = Maze(6, 6, empty=True)

        for r in range(6):
            maze.set_obstacle(r, 3, True)

        for name, solver in ALGORITHMS.items():
            res = solver(maze, (0, 0), (5, 5))
            self.assertFalse(res.found, f"{name} should report no path on blocked maze")
            self.assertEqual(res.path, [])
            self.assertEqual(res.path_length, 0)
            self.assertGreater(res.explored_count, 0)

    def test_small_2x2_maze(self):
        maze = Maze(2, 2, seed=1)
        for _, solver in ALGORITHMS.items():
            res = solver(maze, maze.start, maze.goal)
            self._assert_valid_path(maze, res, maze.start, maze.goal)

    def test_large_35x35_maze(self):
        maze = Maze(35, 35, seed=99)
        results = {}
        for name, solver in ALGORITHMS.items():
            res = solver(maze, maze.start, maze.goal)
            self._assert_valid_path(maze, res, maze.start, maze.goal)
            results[name] = res
        self.assertEqual(results["BFS"].path_length, results["A*"].path_length)

    def test_rectangular_mazes(self):
        for rows, cols in [(8, 22), (22, 8)]:
            maze = Maze(rows, cols, seed=55)
            results = {}
            for name, solver in ALGORITHMS.items():
                res = solver(maze, maze.start, maze.goal)
                self._assert_valid_path(maze, res, maze.start, maze.goal)
                results[name] = res
            self.assertEqual(results["BFS"].path_length, results["A*"].path_length)

    def test_custom_obstacle_course_optimality(self):

        maze = Maze(10, 10, empty=True)
        maze.set_start(5, 1)
        maze.set_goal(5, 8)

        for r in range(2, 9):
            maze.set_obstacle(r, 5, True)

        results = {
            name: solver(maze, maze.start, maze.goal)
            for name, solver in ALGORITHMS.items()
        }
        for res in results.values():
            self._assert_valid_path(maze, res, maze.start, maze.goal)


        self.assertEqual(results["BFS"].path_length, results["A*"].path_length)
        self.assertLessEqual(results["A*"].path_length, results["DFS"].path_length)
        self.assertLessEqual(results["A*"].path_length, results["Greedy"].path_length)


if __name__ == "__main__":
    unittest.main()
