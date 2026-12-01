import unittest
from pathfinding import bfs

class TestPathfinding(unittest.TestCase):
    def test_bfs_path_exists(self):
        graph = {
            (0, 0): [(0, 1)],
            (0, 1): [(0, 0), (0, 2)],
            (0, 2): [(0, 1)]
        }
        result = bfs(graph, (0, 0), (0, 2))
        self.assertEqual(result, [(0, 0), (0, 1), (0, 2)])

    def test_bfs_no_path(self):
        graph = {
            (0, 0): [(0, 1)],
            (0, 1): [(0, 0)],
            (0, 2): []  # unreachable node
        }
        result = bfs(graph, (0, 0), (0, 2))
        self.assertEqual(result, None)

if __name__ == '__main__':
    unittest.main()
