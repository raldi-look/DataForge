import tempfile,unittest,sqlite3
from pathlib import Path
from dataforge import load,transform,pipeline
class Tests(unittest.TestCase):
    def test_clean(self):
        clean,report=transform(load("examples/sales.csv"))
        self.assertEqual(report["duplicate_rows"],1)
        self.assertEqual(len(clean),4)
        self.assertFalse(clean.isna().any().any())
    def test_sqlite(self):
        with tempfile.TemporaryDirectory() as d:
            pipeline("examples/sales.csv",d)
            with sqlite3.connect(Path(d)/"dataset.sqlite") as db:
                self.assertEqual(db.execute("select count(*) from dataset").fetchone()[0],4)
