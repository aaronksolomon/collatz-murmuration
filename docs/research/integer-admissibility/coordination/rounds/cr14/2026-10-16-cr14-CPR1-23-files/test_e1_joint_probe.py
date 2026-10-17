"""Fixed exact arithmetic regression only; no exploratory root search."""

import unittest

from e1_joint_probe import analyze_witness, cylinder, iterate, nearest, step


class E1Tests(unittest.TestCase):
    def test_return_floor_and_affine_identity(self):
        es = [1, 1, 2, 3]
        self.assertEqual(iterate(7, es), [7, 11, 17, 13, 5])
        c = cylinder(es)
        self.assertEqual((c["affine_C"], c["D"], c["physical_exponent"]), (73, 47, 7))
        self.assertEqual(c["source_residue"], 7)
        self.assertEqual(nearest(c, 7, 7)["min_abs_return"], "2")

    def test_exact_odd_terminal_and_reset_cylinders(self):
        c = cylinder([1, 2], 3)
        self.assertEqual(c["modulus"], 32)
        self.assertEqual(c["source_residue"], 27)
        self.assertEqual(nearest(c, 1, 25)["status"], "EMPTY_WINDOW")
        self.assertEqual(nearest(c, 27, 27)["min_abs_return"], "4")
        self.assertEqual(iterate(27, [1, 2]), [27, 41, 31])

    def test_not_binary_half_step(self):
        self.assertEqual(step(5), (1, 4))
        self.assertEqual(step(3), (5, 1))

    def test_global_status_never_inferred_from_fixture(self):
        item = {"seed_id": "tiny", "root": "7", "exponents": [1, 1, 2, 3], "same_length_positive_gaps": []}
        result = analyze_witness(item)
        self.assertEqual(result["observed_steps"], 4)
        self.assertEqual(result["canonical"]["original_ARR_selection"], "UNOBSERVED")
        self.assertEqual(result["segments"], [])


if __name__ == "__main__":
    unittest.main()
