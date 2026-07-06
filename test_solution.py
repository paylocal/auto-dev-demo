import unittest

def sum_of_digits(n):
    return sum(int(digit) for digit in str(n))

class TestSumOfDigits(unittest.TestCase):
    def test_sum_of_digits(self):
        self.assertEqual(sum_of_digits(123), 6)
        self.assertEqual(sum_of_digits(4567), 22)
        self.assertEqual(sum_of_digits(0), 0)
        self.assertEqual(sum_of_digits(999), 27)

if __name__ == '__main__':
    unittest.main()