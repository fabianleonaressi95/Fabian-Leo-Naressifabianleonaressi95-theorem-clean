import unittest
from certificates.geom_naressi_fano_incidence_bivector_intertwiner import build

class IntertwinerTests(unittest.TestCase):
    def test_exact_space_and_channels(self):
        r=build()
        self.assertEqual(r["hom_dim"],6)
        self.assertEqual(r["full_rank"],6)
        self.assertEqual(r["domain_V6_rank"],2)
        self.assertEqual(r["domain_V8_rank"],4)
        self.assertTrue(r["restriction_V6_to_wedge2V6_zero"])
        self.assertEqual(r["V8_to_wedge2V6_hom_rank"],1)
        self.assertEqual(r["V8_to_wedge2V6_injective_rank"],8)
        self.assertTrue(r["V8_to_wedge2V6_intertwines"])

if __name__=="__main__": unittest.main()
