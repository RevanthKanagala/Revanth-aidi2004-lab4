import unittest
from app import greet, farewell

class TestApp(unittest.TestCase):
    def test_greet(self):
        result = greet("Revanth")
        self.assertIn("Revanth", result)
        self.assertIn("AIDI 2004", result)

    def test_farewell(self):
        result = farewell("Revanth")
        self.assertIn("Revanth", result)

if __name__ == "__main__":
    unittest.main()
