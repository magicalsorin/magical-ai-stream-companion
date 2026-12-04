import unittest
from companion import Companion

class CompanionTests(unittest.TestCase):
    def test_demo(self):
        bot = Companion()
        self.assertIn("hello", bot.respond("hello"))
        self.assertLess(bot.remaining, 2000)
    def test_budget(self):
        bot = Companion(10)
        with self.assertRaises(ValueError):
            bot.respond("hello")
    def test_provider(self):
        bot = Companion(provider=lambda prompt, limit: ("reply", 20))
        self.assertEqual(bot.respond("hello"), "reply")
        self.assertEqual(bot.remaining, 1980)
    def test_invalid_budget(self):
        with self.assertRaises(ValueError):
            Companion(0)

if __name__ == "__main__":
    unittest.main()
