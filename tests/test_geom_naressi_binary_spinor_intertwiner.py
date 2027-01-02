import unittest
from certificates.geom_naressi_binary_spinor_intertwiner import build_spinor_intertwiners

class BinarySpinorIntertwinerTests(unittest.TestCase):
    def test_binary_spin_and_chiral_endomorphism_maps(self):
        r=build_spinor_intertwiners()
        self.assertEqual(len(r["lifts"]),6)
        self.assertEqual(len(r["plus"]),8)
        self.assertEqual(len(r["minus"]),8)
        self.assertEqual(r["plus_indices"],(1,2,4,7))
        self.assertEqual(r["minus_indices"],(0,3,5,6))
        self.assertEqual(r["commutant_plus"],1)
        self.assertEqual(r["commutant_minus"],1)

if __name__=="__main__": unittest.main()
