import subprocess
import sys
import unittest


class TestGeomNaressi01FanoOctonion(unittest.TestCase):
    def test_exact_fano_octonion_majorana_audit(self):
        result = subprocess.run(
            [sys.executable,
             "certificates/geom_naressi_01_fano_octonion_majorana.py"],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("GEOM-NARESSI-01 EXACT AUDIT PASS", result.stdout)
        self.assertIn("total signed monomial stabilizer order: 1344",
                      result.stdout)
        self.assertIn("sign-free stabilizer order: 21", result.stdout)


if __name__ == "__main__":
    unittest.main()
