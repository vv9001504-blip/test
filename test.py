import unittest

def area(a, b):
    return a * b

def perimeter(a, b):
    return 2*(a + b)

class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_square_mul(self):
        res = area(10, 10)
        self.assertEqual(res, 100)

    def test_perimeter_normal(self):
        res = perimeter(10, 20)
        self.assertEqual(res, 60)

    def test_perimeter_zero(self):
        res = perimeter(10, 0)
        self.assertEqual(res, 20)

    def test_perimeter_square(self):
        res = perimeter(10, 10)
        self.assertEqual(res, 40)

if __name__ == '__main__':
    unittest.main(verbosity=2)
