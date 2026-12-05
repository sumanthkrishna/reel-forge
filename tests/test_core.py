import unittest,tempfile,json
from pathlib import Path
from knowledge import index,search
from export import markdown
class TestCore(unittest.TestCase):
    def test_index(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            f=root/"a.ocr.txt"
            f.write_text("Python")
            index(root)
            self.assertEqual(len(search("python",root)),1)
            f.unlink()
            index(root)
            self.assertEqual(search("python",root),[])
    def test_export(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.json"
            p.write_text(json.dumps({"summary":"Hello"}))
            self.assertIn("Hello",markdown(p))
