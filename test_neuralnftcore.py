# test_neuralnftcore.py
"""
Tests for NeuralNFTCore module.
"""

import unittest
from neuralnftcore import NeuralNFTCore

class TestNeuralNFTCore(unittest.TestCase):
    """Test cases for NeuralNFTCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NeuralNFTCore()
        self.assertIsInstance(instance, NeuralNFTCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NeuralNFTCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
