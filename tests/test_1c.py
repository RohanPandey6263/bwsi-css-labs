import pytest
from labs.lab_1.lab_1c import max_subarray_sum


def test_max_subarray_sum():
    # Test for positive numbers
    assert max_subarray_sum([1, 2, 3, 4, 5]) == 15
    # Test for mixed numbers
    assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    # Test for single element
    assert max_subarray_sum([5]) == 5
    # Test for all negative numbers
    assert max_subarray_sum([-1, -2, -3, -4]) == -1


if __name__ == "__main__":
    pytest.main()
