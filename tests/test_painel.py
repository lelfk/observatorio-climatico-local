import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class TestPainel(unittest.TestCase):
    def test_exibe_indicadores_e_serie(self):
        caminho = Path(__file__).resolve().parents[1] / "app.py"
        painel = AppTest.from_file(str(caminho)).run(timeout=30)

        self.assertFalse(painel.exception)
        self.assertEqual(len(painel.metric), 3)
        self.assertEqual(len(painel.dataframe), 1)
        self.assertEqual(len(painel.dataframe[0].value), 30)


if __name__ == "__main__":
    unittest.main()
