import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from main import analyze
ROOT=Path(__file__).resolve().parents[1]
FIXTURE=json.loads((ROOT/'examples/input.json').read_text())
class Tests(unittest.TestCase):
    def test_result_1(self):
        self.assertEqual(analyze(FIXTURE)['total_variation'],1.0)
    def test_result_2(self):
        self.assertEqual(analyze(FIXTURE)['js_divergence_bits'],1.0)
    def test_invalid_1(self):
        with self.assertRaises(ValueError): analyze({'baseline': {}, 'current': {'a': 1}})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): analyze({'baseline': {'a': -1}, 'current': {'a': 1}})
    def test_invalid_3(self):
        with self.assertRaises(ValueError): analyze({'baseline': {'a': True}, 'current': {'a': 1}})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): analyze({})
    def test_cli(self):
        r=subprocess.run([sys.executable,'-B',str(ROOT/'main.py'),str(ROOT/'examples/input.json')],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),analyze(FIXTURE))
    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'bad.json';p.write_text('{')
            r=subprocess.run([sys.executable,'-B',str(ROOT/'main.py'),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertFalse(r.stdout)
    def test_edge_1(self):
        self.assertEqual(analyze({'baseline': {'a': 1, 'b': 2}, 'current': {'a': 2, 'b': 4}})['js_divergence_bits'],0.0)
    def test_edge_2(self):
        self.assertEqual(analyze({'baseline': {'a': 2, 'b': 2}, 'current': {'a': 3, 'b': 1}})['total_variation'],0.25)
