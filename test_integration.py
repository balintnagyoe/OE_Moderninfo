import unittest
from calculator import Calculator


class TestCalculatorIntegration(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_complex_calculation(self):
        # Teszteljük több művelet kombinációját
        result = self.calc.add(10, 5)
        result = self.calc.multiply(result, 2)
        result = self.calc.subtract(result, 10)
        self.assertEqual(result, 20)

    def test_chain_operations(self):
        # (10 + 5) * 2 / 3 = 10
        result = self.calc.add(10, 5)
        result = self.calc.multiply(result, 2)
        result = self.calc.divide(result, 3)
        self.assertAlmostEqual(result, 10.0)


if __name__ == '__main__':
    unittest.main()