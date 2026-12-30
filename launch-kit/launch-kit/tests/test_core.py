import tempfile
import unittest
from pathlib import Path
from joyra_core import Evidence, save_inspection, load_inspections, render_report

class TestCore(unittest.TestCase):
    def test_status(self):
        with self.assertRaises(ValueError):
            Evidence("U1", "unknown", "guess")
    def test_title(self):
        with self.assertRaises(ValueError):
            save_inspection(" ", [])
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as folder:
            db = Path(folder) / "data.sqlite3"
            r = save_inspection("Circuit", [Evidence("Vcc", "3.3V", "measured", "multimeter")], db_path=db)
            self.assertEqual(len(load_inspections(db)), 1)
            self.assertIn("3.3V", render_report(r))
            self.assertIn("not an electrical safety certification", render_report(r))

if __name__ == "__main__":
    unittest.main()
