import unittest
from fractions import Fraction
import judgeorder_lab as J


class TestJudgeOrder(unittest.TestCase):
    def test_common_denominator(self):
        n, ks = J.smallest_denominator([9859, 6504])
        self.assertEqual((n, ks), (778, [767, 506]))

    def test_single_denominators(self):
        self.assertEqual(J.smallest_denominator([9859]), (71, [70]))
        self.assertEqual(J.smallest_denominator([6504]), (123, [80]))

    def test_rounds_to(self):
        self.assertTrue(J.rounds_to(767, 778, 9859))
        self.assertTrue(J.rounds_to(506, 778, 6504))
        self.assertFalse(J.rounds_to(766, 778, 9859))

    def test_baseline_ceilings(self):
        self.assertEqual(J.baseline_ceiling(Fraction(407, 10)), Fraction(593, 10))
        self.assertEqual(J.baseline_ceiling(Fraction(155, 10)), Fraction(845, 10))

    def test_failure_eliminated(self):
        self.assertEqual(J.failure_eliminated(Fraction(50), Fraction(407, 10)),
                         Fraction(407, 5))  # 81,4%
        self.assertEqual(J.failure_eliminated(Fraction(20), Fraction(155, 10)),
                         Fraction(155, 8))  # 19,375%

    def test_recovery_range(self):
        self.assertEqual(J.RECOVERY_GAIN_PP[1] - J.RECOVERY_GAIN_PP[0],
                         Fraction(126, 5))  # 25,2 điểm
        self.assertAlmostEqual(float(J.range_ratio(J.RECOVERY_GAIN_PP)), 2.626, places=3)

    def test_zero_certification_upper(self):
        self.assertAlmostEqual(J.zero_event_upper95_pct(71), 4.132, places=3)
        self.assertLess(J.zero_event_upper95_pct(1000), 0.3)
        self.assertGreater(J.zero_event_upper95_pct(71),
                           J.zero_event_upper95_pct(778))

    def test_certification_gap(self):
        self.assertEqual(J.BALANCED_RECOVERY_PCT - J.BALANCED_CERTIFIED_PCT,
                         Fraction(9859, 100))
        self.assertEqual(J.INDEPENDENT_CERTIFIED_PCT - J.BALANCED_CERTIFIED_PCT,
                         Fraction(6504, 100))

    def test_balanced_slots(self):
        self.assertEqual(J.slots_per_choice_position(), 8)
        self.assertEqual(J.slots_per_choice_position(25, 5), 5)

    def test_overhead(self):
        self.assertEqual(J.overhead_pct(J.EXTRA_EVALS[0], Fraction(100)),
                         Fraction(2603, 100))
        self.assertGreater(J.overhead_pct(J.EXTRA_EVALS[1], Fraction(40)), 100)

    def test_balancing_cost_small(self):
        rel = J.overhead_pct(J.BALANCING_COST_CHANGE_LT, J.EXTRA_EVALS[0])
        self.assertLess(rel, 2)  # <1,93% của extra nhỏ nhất
        self.assertEqual(J.overhead_pct(J.BALANCING_COST_CHANGE_LT, Fraction(40)),
                         Fraction(5, 4))  # 1,25%

    def test_extra_range_ratio(self):
        self.assertAlmostEqual(float(J.range_ratio(J.EXTRA_EVALS)), 1.592, places=3)
        self.assertEqual(J.EXTRA_EVALS[1] - J.EXTRA_EVALS[0], Fraction(771, 50))

    def test_agreement_bounds(self):
        self.assertEqual(J.agreement_gap_bounds(),
                         (Fraction(61, 10), Fraction(277, 10)))
        lo, hi = J.agreement_ratio_bounds()
        self.assertEqual(hi, 278)
        self.assertAlmostEqual(float(lo), 2.052, places=3)

    def test_voter_gain_rounding(self):
        # 0,1 điểm hiển thị một chữ số thập phân -> thật trong [0,05; 0,15)
        self.assertEqual(J.AGREE_VOTERS_PP[0], Fraction(1, 10))

    def test_mcnemar_scales_with_sqrt_n(self):
        z1 = J.mcnemar_z(Fraction(58, 10), Fraction(20))
        z2 = J.mcnemar_z(Fraction(116, 10), Fraction(20))
        self.assertAlmostEqual(z2, 2 * z1)


if __name__ == "__main__":
    unittest.main()
