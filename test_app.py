import unittest
from app import hello_world, smiley

class TestApp(unittest.TestCase):
    def test_hello_world(self):
        self.assertEqual(hello_world(), "Hello, World!")

    def test_smiley(self):
        self.assertEqual(smiley(), ":)")

if __name__=="__main__":
    unittest.main()