"""The independent checker must accept good certificates and reject each kind of bad one."""
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, "..", "scripts", "check_certificates.py")
SAMPLE = os.path.join(HERE, "..", "data", "sample-certificates.tsv")


def run(text, *extra):
    with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False, newline="\n") as f:
        f.write(text)
    try:
        return subprocess.run([sys.executable, CHECK, f.name, *extra], capture_output=True, text=True)
    finally:
        os.unlink(f.name)


class Checker(unittest.TestCase):
    def test_good(self):
        r = run("5\t9\t40\t41\t6\n6\t3\t4\t5\t1\n")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_bad(self):
        cases = {
            "not right-angled": "6\t3\t4\t6\t1\n",
            "wrong area": "7\t3\t4\t5\t1\n",
            "zero leg": "0\t0\t5\t5\t1\n",
            "zero denominator": "6\t3\t4\t5\t0\n",
            "n not increasing": "6\t3\t4\t5\t1\n5\t9\t40\t41\t6\n",
            "repeated n": "6\t3\t4\t5\t1\n6\t3\t4\t5\t1\n",
            "wrong field count": "6\t3\t4\t5\n",
        }
        for name, text in cases.items():
            with self.subTest(name):
                self.assertNotEqual(run(text).returncode, 0)

    def test_count(self):
        self.assertNotEqual(run("6\t3\t4\t5\t1\n", "--count", "2").returncode, 0)

    def test_sample(self):
        r = subprocess.run([sys.executable, CHECK, SAMPLE], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
