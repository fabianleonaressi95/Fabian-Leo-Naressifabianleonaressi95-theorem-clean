import unittest
from certificates.geom_naressi_fano_q6_orthonormal_transport import build_transport

class Q6TransportTests(unittest.TestCase):
    def test_exact_q6_frame_intertwiner(self):
        r=build_transport()
        self.assertTrue(any(x[0] or x[1] for row in r["MQ"] for x in row))\n        self.assertEqual(r["lambda"], (__import__("fractions").Fraction(1,192), __import__("fractions").Fraction(0)))
        self.assertTrue(r["lambda"][0] > 0 or r["lambda"][1] > 0)
        self.assertEqual(len(r["MQ"]),15)
        self.assertEqual(len(r["MQ"][0]),8)

if __name__=="__main__": unittest.main()
