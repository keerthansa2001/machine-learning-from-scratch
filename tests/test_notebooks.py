import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from generate_data import generate

ROOT = Path(__file__).resolve().parents[1]


class NotebookTests(unittest.TestCase):
    def test_notebooks(self):
        with tempfile.TemporaryDirectory() as folder:
            old = Path.cwd()
            original_show = plt.show
            try:
                os.chdir(folder)
                generate().to_csv("synthetic_flu.csv", index=False)
                plt.show = lambda *a, **k: plt.close("all")
                for path in sorted((ROOT / "notebooks").glob("*.ipynb")):
                    with self.subTest(path=path.name):
                        env = {}
                        with contextlib.redirect_stdout(io.StringIO()):
                            for i, cell in enumerate(json.loads(path.read_text())["cells"]):
                                if cell["cell_type"] == "code":
                                    exec(compile("".join(cell["source"]), f"{path.name}:{i}", "exec"), env)
            finally:
                os.chdir(old)
                plt.show = original_show


if __name__ == "__main__":
    unittest.main()
