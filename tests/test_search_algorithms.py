import sys
from pathlib import Path

# Add parent directory to Python path
sys.path.insert(0, str(Path(__file__).parent.parent))

import unittest

from algorithms.linear_search import linear_search
from algorithms.binary_search import binary_search
from algorithms.jump_search import jump_search
from algorithms.interpolation_search import interpolation_search
from algorithms.exponential_search import exponential_search

class TestSearchAlgorithms(unittest.TestCase):

    def setUp(self):
        self.arr = [1, 3, 5, 7, 9, 11, 13, 15]
        self.single_element = [42]
        self.large_arr = list(range(0, 10000, 2))  # [0, 2, 4, 6, ..., 9998]

    # ===== Basic Tests =====
    def test_linear_basic(self):
        self.assertEqual(linear_search(self.arr, 7), 3)

    def test_binary_basic(self):
        self.assertEqual(binary_search(self.arr, 11), 5)

    def test_jump_basic(self):
        self.assertEqual(jump_search(self.arr, 5), 2)

    def test_interpolation_basic(self):
        self.assertEqual(interpolation_search(self.arr, 9), 4)

    def test_exponential_basic(self):
        self.assertEqual(exponential_search(self.arr, 13), 6)

    # ===== First Element Tests =====
    def test_linear_first_element(self):
        self.assertEqual(linear_search(self.arr, 1), 0)

    def test_binary_first_element(self):
        self.assertEqual(binary_search(self.arr, 1), 0)

    def test_jump_first_element(self):
        self.assertEqual(jump_search(self.arr, 1), 0)

    def test_interpolation_first_element(self):
        self.assertEqual(interpolation_search(self.arr, 1), 0)

    def test_exponential_first_element(self):
        self.assertEqual(exponential_search(self.arr, 1), 0)

    # ===== Last Element Tests =====
    def test_linear_last_element(self):
        self.assertEqual(linear_search(self.arr, 15), 7)

    def test_binary_last_element(self):
        self.assertEqual(binary_search(self.arr, 15), 7)

    def test_jump_last_element(self):
        self.assertEqual(jump_search(self.arr, 15), 7)

    def test_interpolation_last_element(self):
        self.assertEqual(interpolation_search(self.arr, 15), 7)

    def test_exponential_last_element(self):
        self.assertEqual(exponential_search(self.arr, 15), 7)

    # ===== Element Not Found Tests =====
    def test_linear_not_found(self):
        self.assertEqual(linear_search(self.arr, 100), -1)

    def test_binary_not_found(self):
        self.assertEqual(binary_search(self.arr, 100), -1)

    def test_jump_not_found(self):
        self.assertEqual(jump_search(self.arr, 100), -1)

    def test_interpolation_not_found(self):
        self.assertEqual(interpolation_search(self.arr, 100), -1)

    def test_exponential_not_found(self):
        self.assertEqual(exponential_search(self.arr, 100), -1)

    # ===== Single Element Array Tests =====
    def test_linear_single_element_found(self):
        self.assertEqual(linear_search(self.single_element, 42), 0)

    def test_binary_single_element_found(self):
        self.assertEqual(binary_search(self.single_element, 42), 0)

    def test_jump_single_element_found(self):
        self.assertEqual(jump_search(self.single_element, 42), 0)

    def test_interpolation_single_element_found(self):
        self.assertEqual(interpolation_search(self.single_element, 42), 0)

    def test_exponential_single_element_found(self):
        self.assertEqual(exponential_search(self.single_element, 42), 0)

    # ===== Single Element Not Found Tests =====
    def test_linear_single_element_not_found(self):
        self.assertEqual(linear_search(self.single_element, 99), -1)

    def test_binary_single_element_not_found(self):
        self.assertEqual(binary_search(self.single_element, 99), -1)

    def test_jump_single_element_not_found(self):
        self.assertEqual(jump_search(self.single_element, 99), -1)

    def test_interpolation_single_element_not_found(self):
        self.assertEqual(interpolation_search(self.single_element, 99), -1)

    def test_exponential_single_element_not_found(self):
        self.assertEqual(exponential_search(self.single_element, 99), -1)

    # ===== Large Array Tests =====
    def test_linear_large_array(self):
        self.assertEqual(linear_search(self.large_arr, 5000), 2500)

    def test_binary_large_array(self):
        self.assertEqual(binary_search(self.large_arr, 5000), 2500)

    def test_jump_large_array(self):
        self.assertEqual(jump_search(self.large_arr, 5000), 2500)

    def test_interpolation_large_array(self):
        self.assertEqual(interpolation_search(self.large_arr, 5000), 2500)

    def test_exponential_large_array(self):
        self.assertEqual(exponential_search(self.large_arr, 5000), 2500)

    # ===== Edge Cases =====
    def test_linear_element_less_than_first(self):
        self.assertEqual(linear_search(self.arr, 0), -1)

    def test_binary_element_less_than_first(self):
        self.assertEqual(binary_search(self.arr, 0), -1)

    def test_jump_element_less_than_first(self):
        self.assertEqual(jump_search(self.arr, 0), -1)

    def test_interpolation_element_less_than_first(self):
        self.assertEqual(interpolation_search(self.arr, 0), -1)

    def test_exponential_element_less_than_first(self):
        self.assertEqual(exponential_search(self.arr, 0), -1)

    def test_linear_element_between_values(self):
        self.assertEqual(linear_search(self.arr, 6), -1)

    def test_binary_element_between_values(self):
        self.assertEqual(binary_search(self.arr, 6), -1)

    def test_jump_element_between_values(self):
        self.assertEqual(jump_search(self.arr, 6), -1)

    def test_interpolation_element_between_values(self):
        self.assertEqual(interpolation_search(self.arr, 6), -1)

    def test_exponential_element_between_values(self):
        self.assertEqual(exponential_search(self.arr, 6), -1)

if __name__ == "__main__":
    unittest.main()
