import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from integrations import write_caption

class IntegrationTests(unittest.TestCase):
    def test_caption(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "caption.txt"
            write_caption(path, "Hola")
            self.assertEqual(path.read_text(encoding="utf-8"), "Hola")
            write_caption(path, "Hello")
            self.assertEqual(path.read_text(encoding="utf-8"), "Hello")
