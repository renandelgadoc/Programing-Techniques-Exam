import unittest


def binary_search(arr):
    low = 0
    high = len(arr) - 1
    mid = 0
    while low < high:
        mid = (high + low) // 2
        diff = arr[mid] - (mid + 1)

        if diff == 0:
            low = mid + 1
        elif diff > 0:
            high = mid - 1
    return low + 1

class TestMissingNumber(unittest.TestCase):
    def test_missing_start(self):
        self.assertEqual(binary_search([2, 3, 4, 5]), 1)

    def test_missing_middle(self):
        self.assertEqual(binary_search([1, 2, 4, 5]), 3)

    def test_missing_end(self):
        self.assertEqual(binary_search([1, 2, 3, 4]), 5)

    def test_multiple_missing(self):
        self.assertEqual(binary_search([2, 4, 5]), 1)

    def test_large_gap(self):
        self.assertEqual(binary_search([1, 2, 4, 5, 6]), 3)

    def test_only_one_element(self):
        self.assertEqual(binary_search([2]), 1)

    def test_nearly_full(self):
        self.assertEqual(binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9]), 10)

    def test_all_but_first(self):
        self.assertEqual(binary_search([2, 3, 4, 5, 6]), 1)

    def test_random_missing(self):
        self.assertEqual(binary_search([1, 3, 4, 6, 7, 8]), 2)

    def test_empty_array(self):
        self.assertEqual(binary_search([]), 1)

if __name__ == '__main__':
    unittest.main()

