"""In các bảng census cho arXiv:2612.49882. Chạy: python3 benchmark.py"""
from fractions import Fraction
import judgeorder_lab as J


def pct(fr):
    return f"{float(fr):.2f}%"


print("== 1. Gain recovery MT-Bench +15,5..40,7 điểm: baseline quyết định ý nghĩa ==")
for base in (20, 50):
    for gain in J.RECOVERY_GAIN_PP:
        print(f"baseline {base}% + {float(gain)} -> {float(base + gain)}%, "
              f"xóa {pct(J.failure_eliminated(Fraction(base), gain))} thất bại")
print(f"trần baseline: gain 15,5 -> <= {float(J.baseline_ceiling(J.RECOVERY_GAIN_PP[0]))}%; "
      f"gain 40,7 -> <= {float(J.baseline_ceiling(J.RECOVERY_GAIN_PP[1]))}%")
print(f"bề rộng khoảng {float(J.RECOVERY_GAIN_PP[1] - J.RECOVERY_GAIN_PP[0])} điểm, "
      f"tỉ lệ max/min {float(J.range_ratio(J.RECOVERY_GAIN_PP)):.3f}x")

print("\n== 2. CommonsenseQA: 98,59% recovery, 0% chứng nhận vs 65,04% chứng nhận ==")
n, ks = J.smallest_denominator([9859, 6504])
print(f"mẫu số chung nhỏ nhất tương thích cả hai %: n={n} ({ks[0]}/{n}, {ks[1]}/{n})")
n1, k1 = J.smallest_denominator([9859])
n2, k2 = J.smallest_denominator([6504])
print(f"riêng lẻ: 98,59% từ n={n1} ({k1[0]}/{n1}); 65,04% từ n={n2} ({k2[0]}/{n2})")
for trials in (71, 778, 1000):
    print(f"0 chứng nhận trên {trials} trials: trần 95% tỉ lệ chứng nhận thật "
          f"~{J.zero_event_upper95_pct(trials):.3f}%")
print(f"khe recovery-chứng nhận của balanced: {float(J.BALANCED_RECOVERY_PCT)} điểm; "
      f"chênh chứng nhận independent-balanced: {float(J.INDEPENDENT_CERTIFIED_PCT)} điểm")

print("\n== 3. Cân bằng vị trí: 40 calls, 5 lựa chọn ==")
print(f"mỗi lựa chọn ở mỗi vị trí {J.slots_per_choice_position()} lần nếu cân bằng hoàn hảo "
      f"(40x5 slot / 25 ô)")

print("\n== 4. Chi phí: +26,03..41,45 evaluations khi bỏ mười updates ==")
for base in (40, 100, 200):
    lo = J.overhead_pct(J.EXTRA_EVALS[0], Fraction(base))
    hi = J.overhead_pct(J.EXTRA_EVALS[1], Fraction(base))
    print(f"baseline {base} eval: overhead {pct(lo)}..{pct(hi)}")
print(f"cân bằng đổi chi phí <0,5 eval = <{pct(J.overhead_pct(J.BALANCING_COST_CHANGE_LT, J.EXTRA_EVALS[0]))} "
      f"của phần extra nhỏ nhất, <{pct(J.overhead_pct(J.BALANCING_COST_CHANGE_LT, Fraction(40)))} của 40 calls")
print(f"tỉ lệ max/min extra {float(J.range_ratio(J.EXTRA_EVALS)):.3f}x trên lưới 3 judges x 2 tests = 6 ô")

print("\n== 5. Đồng thuận: exhaustive judge +11,9..27,8 vs voters +0,1..5,8 điểm ==")
lo, hi = J.agreement_gap_bounds()
print(f"chênh hai gain tương thích [{float(lo)}; {float(hi)}] điểm khi ghép cặp chưa rõ")
rlo, rhi = J.agreement_ratio_bounds()
print(f"tỉ lệ hai gain tương thích [{float(rlo):.2f}x; {float(rhi):.0f}x]")
print("gain voters cận dưới 0,1 điểm: làm tròn một chữ số thập phân -> thật trong [0,05; 0,15)")

print("\n== 6. n trống thì ý nghĩa thống kê trống (McNemar minh họa) ==")
for net in (Fraction(1, 10), Fraction(58, 10), Fraction(119, 10)):
    print(f"net gain {float(net)} điểm, bất đồng 20%: z/sqrt(n) = "
          f"{J.mcnemar_z(net, Fraction(20)):.4f} -> cần n mới biết z")
