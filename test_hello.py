import unittest
from hello import hello, hello_to

class TestHelloFunctions(unittest.TestCase):
    def test_hello(self):
        """Test the hello() function."""
        self.assertEqual(hello(), "Hello, World!")
    
    def test_hello_to(self):
        """Test the hello_to() function."""
        self.assertEqual(hello_to("Alice"), "Hello, Alice!")
        self.assertEqual(hello_to("Bob"), "Hello, Bob!")
        
    def test_hello_not_empty(self):
        """Test that hello() doesn't return an empty string."""
        self.assertNotEqual(hello(), "")

if __name__ == "__main__":
    unittest.main()