"""Tiny fully analytic compatibility fixture. No root exploration."""

import unittest

from e1_joint_admission import common_source, regression
from e1_joint_probe import cylinder


class JointControlTests(unittest.TestCase):
    def test_both_marginal_word_classes_nonempty_but_joint_empty(self):
        result = regression()
        c = result["incompatibility"]
        self.assertEqual((c["word_A_count"], c["word_B_count"]), (8, 4))
        self.assertEqual(c["common_source_count"], 0)
        self.assertTrue(c["incompatible_core_inclusion_minimal_relative_to_interval"])
        self.assertEqual(c["residue_A"], [27, 32])
        self.assertEqual(c["residue_B"], [19, 64])

    def test_root_change_is_not_lawful_same_root_repair(self):
        r = regression()
        self.assertEqual(r["original_terminal"], 31)
        self.assertEqual(r["repair"]["new_source"], 19)
        self.assertEqual(r["repair"]["new_endpoint"], 11)
        self.assertEqual(r["repair"]["source_change"], -8)
        self.assertEqual(r["repair"]["changed_exponent_indices"], [1])
        self.assertFalse(r["repair"]["retained_numeric_root"])
        self.assertFalse(r["repair"]["original_word_retained"])
        self.assertTrue(r["repair"]["new_word_odd_successor_exact"])
        self.assertTrue(r["repair"]["new_terminal_marker_observed"])

    def test_joint_compatible_when_constraints_identical(self):
        c = cylinder([1, 2], 3)
        result = common_source(c, c, 1, 255)
        self.assertEqual(result["common_source_count"], 8)
        self.assertFalse(result["incompatible_core_inclusion_minimal_relative_to_interval"])


if __name__ == "__main__":
    unittest.main()
