"""Pengujian otomatis untuk praktikum_12.py."""

import unittest

from praktikum_12 import (
    MinHeap,
    MaxHeap,
    TaskPriorityQueue,
    heap_sort_ascending,
)


class TestHeapAndPriorityQueue(unittest.TestCase):
    def test_min_heap_operations(self):
        heap = MinHeap()
        for value in [40, 20, 60, 10, 50]:
            heap.insert(value)

        self.assertEqual(heap.peek(), 10)
        self.assertEqual(heap.extract_min(), 10)
        self.assertEqual(heap.extract_min(), 20)
        self.assertEqual(len(heap), 3)

    def test_min_heap_empty_errors(self):
        heap = MinHeap()
        self.assertTrue(heap.is_empty())
        with self.assertRaises(IndexError):
            heap.peek()
        with self.assertRaises(IndexError):
            heap.extract_min()

    def test_max_heap_operations(self):
        heap = MaxHeap()
        for value in [90, 80, 70, 30, 10, 60, 50]:
            heap.insert(value)

        heap.insert(95)
        self.assertEqual(heap.extract_max(), 95)
        self.assertEqual(heap.extract_max(), 90)

    def test_max_heap_empty_error(self):
        heap = MaxHeap()
        with self.assertRaises(IndexError):
            heap.extract_max()

    def test_heap_sort_ascending(self):
        raw = [38, 27, 43, 3, 9, 82, 10]
        self.assertEqual(heap_sort_ascending(raw), sorted(raw))
        self.assertEqual(heap_sort_ascending([]), [])

    def test_priority_queue_tie_breaker(self):
        queue = TaskPriorityQueue()
        queue.insert_task(3, "Compile")
        queue.insert_task(1, "Interrupt Keyboard")
        queue.insert_task(1, "Memory Fault")
        queue.insert_task(2, "Render UI")

        self.assertEqual(
            queue.get_highest_priority_task(),
            (1, "Interrupt Keyboard"),
        )
        self.assertEqual(
            queue.get_highest_priority_task(),
            (1, "Memory Fault"),
        )
        self.assertEqual(queue.get_highest_priority_task(), (2, "Render UI"))
        self.assertEqual(queue.get_highest_priority_task(), (3, "Compile"))

    def test_priority_queue_empty_error(self):
        queue = TaskPriorityQueue()
        with self.assertRaises(IndexError):
            queue.get_highest_priority_task()


if __name__ == "__main__":
    unittest.main()
