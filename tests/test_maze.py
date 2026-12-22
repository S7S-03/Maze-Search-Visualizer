import unittest
from maze.maze import Maze


class TestMaze(unittest.TestCase):
    def test_maze_dimensions_square_and_rectangular(self):
        m_sq = Maze(10, 10, seed=1)
        self.assertEqual(len(m_sq.cells), 10)
        self.assertEqual(len(m_sq.cells[0]), 10)

        m_rect = Maze(8, 15, seed=1)
        self.assertEqual(len(m_rect.cells), 8)
        self.assertEqual(len(m_rect.cells[0]), 15)
        self.assertEqual(m_rect.start, (0, 0))
        self.assertEqual(m_rect.goal, (7, 14))

    def test_invalid_dimensions_raise_error(self):
        with self.assertRaises(ValueError):
            Maze(1, 5)
        with self.assertRaises(ValueError):
            Maze(5, 1)

    def test_seed_reproducibility(self):
        m1 = Maze(12, 12, seed=123)
        m2 = Maze(12, 12, seed=123)
        for r in range(12):
            for c in range(12):
                self.assertEqual(m1.get_neighbors(r, c), m2.get_neighbors(r, c))

    def test_reset_visited_after_generation(self):
        m = Maze(20, 20, seed=7)
        for r in range(20):
            for c in range(20):
                self.assertFalse(m.cells[r][c].visited)

    def test_empty_grid_and_obstacles(self):
        m = Maze(5, 5, empty=True)

        self.assertEqual(len(m.get_neighbors(2, 2)), 4)


        self.assertTrue(m.set_obstacle(2, 3, True))
        self.assertNotIn((2, 3), m.get_neighbors(2, 2))


        self.assertFalse(m.set_obstacle(*m.start, True))
        self.assertFalse(m.set_obstacle(*m.goal, True))

    def test_start_and_goal_selection(self):
        m = Maze(6, 6, empty=True)
        self.assertTrue(m.set_start(1, 2))
        self.assertEqual(m.start, (1, 2))

        self.assertTrue(m.set_goal(4, 3))
        self.assertEqual(m.goal, (4, 3))


        m.set_obstacle(2, 2, True)
        self.assertFalse(m.set_start(2, 2))
        self.assertFalse(m.set_goal(2, 2))

    def test_toggle_wall_edge(self):
        m = Maze(4, 4, empty=True)
        self.assertIn((1, 2), m.get_neighbors(1, 1))
        self.assertTrue(m.toggle_wall(1, 1, "right"))
        self.assertNotIn((1, 2), m.get_neighbors(1, 1))
        self.assertNotIn((1, 1), m.get_neighbors(1, 2))

        self.assertFalse(m.toggle_wall(0, 0, "top"))


if __name__ == "__main__":
    unittest.main()
