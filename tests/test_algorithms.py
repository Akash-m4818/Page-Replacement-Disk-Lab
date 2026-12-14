import unittest
from algorithms import page_replacement, disk_scheduling

class TestPageReplacement(unittest.TestCase):
    def test_fifo_example(self):
        _, hits, faults = page_replacement([7, 0, 1, 2, 0], 3, "FIFO")
        self.assertEqual((hits, faults), (1, 4))

    def test_lru_example(self):
        _, hits, faults = page_replacement([7, 0, 1, 2, 0], 3, "LRU")
        self.assertEqual((hits, faults), (1, 4))

    def test_optimal_no_more_faults_than_fifo(self):
        refs = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
        _, _, fifo = page_replacement(refs, 3, "FIFO")
        _, _, optimal = page_replacement(refs, 3, "OPTIMAL")
        self.assertLessEqual(optimal, fifo)

class TestDiskScheduling(unittest.TestCase):
    def test_fcfs_movement(self):
        _, path, movement = disk_scheduling(
            [98, 183, 37, 122, 14, 124, 65, 67], 53, "FCFS", 200
        )
        self.assertEqual(path, [53, 98, 183, 37, 122, 14, 124, 65, 67])
        self.assertEqual(movement, 640)

    def test_sstf_nearest_first(self):
        order, _, _ = disk_scheduling(
            [98, 183, 37, 122, 14, 124, 65, 67], 53, "SSTF", 200
        )
        self.assertEqual(order[0], 65)

    def test_scan_boundary(self):
        _, path, _ = disk_scheduling(
            [98, 183, 37, 122, 14, 124, 65, 67], 53, "SCAN", 200, "Right"
        )
        self.assertIn(199, path)

if __name__ == "__main__":
    unittest.main()
