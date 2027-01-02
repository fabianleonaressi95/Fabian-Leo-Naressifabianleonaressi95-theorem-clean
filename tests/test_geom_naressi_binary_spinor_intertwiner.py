import unittest
from certificates.geom_naressi_binary_spinor_intertwiner import build_spinor_intertwiners
from certificates.geom_naressi_cartan_quaternionic_spinor_bridge import audit_cartan_spinor_bridge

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
        # Exact enumeration of the non-split binary cover and its two
        # faithful, conjugate degree-four chiral characters.
        self.assertEqual(r["binary_group_order"],336)
        self.assertIs(r["character_table_match"],True)
        self.assertEqual(sum(r["character_histogram"].values()),336)
        q = audit_cartan_spinor_bridge(r)
        self.assertEqual(q["binary_order"],336)
        self.assertTrue(q["H_anticommutes_with_chirality"])
        self.assertEqual(q["H_plus_to_minus_rank"],4)
        self.assertEqual(q["H_minus_to_plus_rank"],4)
        self.assertEqual(q["oriented_stabilizer_order"] + q["orientation_reversing_order"] + q["outside_line_stabilizer_order"],168)
        self.assertTrue(q["chiral_twisted_intertwining"])

if __name__=="__main__": unittest.main()
