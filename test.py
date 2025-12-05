import unittest
# Assuming your subtract function is in a file named 'calculator.py'
from calculator import subtract

class TestSubtractFunction(unittest.TestCase):
    """
    Test suite specifically for the subtract(a, b) function.
    """

    def test_subtract_positive_integers(self):
        """Test subtraction of two positive integers."""
        # Standard positive result: 10 - 5 = 5
        self.assertEqual(subtract(10, 5), 5)
        
        # Negative result: 5 - 10 = -5
        self.assertEqual(subtract(5, 10), -5)
        
        # Zero result: 7 - 7 = 0
        self.assertEqual(subtract(7, 7), 0)

    def test_subtract_with_zero(self):
        """Test subtraction involving zero."""
        # 0 - 5 = -5
        self.assertEqual(subtract(0, 5), -5)
        # 5 - 0 = 5
        self.assertEqual(subtract(5, 0), 5)

    def test_subtract_negative_numbers(self):
        """Test subtraction involving one or two negative numbers."""
        
        # Subtraction resulting in a larger number: 10 - (-5) = 15
        self.assertEqual(subtract(10, -5), 15)
        
        # Subtraction of a positive from a negative: -10 - 5 = -15
        self.assertEqual(subtract(-10, 5), -15)
        
        # Subtraction of two negatives: -10 - (-5) = -5
        self.assertEqual(subtract(-10, -5), -5)

    def test_subtract_floats(self):
        """Test subtraction with floating-point numbers."""
        # Use assertAlmostEqual for floats to handle potential precision issues
        self.assertAlmostEqual(subtract(5.5, 2.2), 3.3)
        self.assertAlmostEqual(subtract(0.3, 0.1), 0.2)
        # Check a small difference
        self.assertAlmostEqual(subtract(100.0, 99.99), 0.01)

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)
