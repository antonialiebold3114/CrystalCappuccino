# test_crystalcappuccino.py
"""
Tests for CrystalCappuccino module.
"""

import unittest
from crystalcappuccino import CrystalCappuccino

class TestCrystalCappuccino(unittest.TestCase):
    """Test cases for CrystalCappuccino class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CrystalCappuccino()
        self.assertIsInstance(instance, CrystalCappuccino)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CrystalCappuccino()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
