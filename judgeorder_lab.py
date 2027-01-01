"""Census kiểm chứng headline của arXiv:2612.49882 bằng số học chính xác.

Chỉ đối chiếu các con số abstract tự công bố (Shihab/Akter/Asrafi,
nộp 31/12/2026). Không chạy hệ gốc, không gọi LLM judge nào.
Mọi tỉ lệ dùng Fraction; phần trăm trong abstract coi là đã làm tròn
tới số chữ số thập phân hiển thị.
"""
from fractions import Fraction
import math

# --- Số liệu abstract công bố ---
RECOVERY_GAIN_PP = (Fraction(155, 10), Fraction(407, 10))   # MT-Bench, điểm %
BALANCED_RECOVERY_PCT = Fraction(9859, 100)                  # CommonsenseQA
BALANCED_CERTIFIED_PCT = Fraction(0)                         # "without once"
INDEPENDENT_CERTIFIED_PCT = Fraction(6504, 100)
BALANCED_CALLS = 40
CHOICES = 5
RISK_PCT = Fraction(5)
EXTRA_EVALS = (Fraction(2603, 100), Fraction(4145, 100))     # 3 judges x 2 tests
BALANCING_COST_CHANGE_LT = Fraction(1, 2)                     # < 0,5 evaluation
AGREE_EXHAUSTIVE_PP = (Fraction(119, 10), Fraction(278, 10))
AGREE_VOTERS_PP = (Fraction(1, 10), Fraction(58, 10))


def rounds_to(k, n, target_hundredths):
    """k/n (dạng %) có làm tròn thành target_hundredths/100 % không?"""
    v = Fraction(k * 10000, n)
    return target_hundredths - Fraction(1, 2) <= v < target_hundredths + Fraction(1, 2)


def smallest_denominator(targets_hundredths, limit=100000):
    """n nhỏ nhất sao cho mỗi target đều có tử số nguyên k với k/n làm tròn đúng.

    Trả (n, [k...]). Đây là mẫu số *tương thích tối thiểu*, không phải n thật:
    abstract không nêu số trials, và % có thể là trung bình theo câu hỏi.
    """
    for n in range(1, limit + 1):
        ks = []
        for t in targets_hundredths:
            k = round(t * n / 10000)
            found = [c for c in (k - 1, k, k + 1)
                     if 0 <= c <= n and rounds_to(c, n, t)]
            if not found:
                break
            ks.append(found[0])
        else:
            return n, ks
    raise ValueError("không tìm thấy mẫu số trong giới hạn")


def baseline_ceiling(gain_pp):
    """Baseline recovery tối đa còn tương thích với gain (trần 100%)."""
    return Fraction(100) - gain_pp


def failure_eliminated(baseline_pct, gain_pp):
    """Tỉ lệ thất bại của baseline bị gain xóa, theo baseline giả định."""
    return gain_pp / (Fraction(100) - baseline_pct) * 100


def zero_event_upper95_pct(n):
    """Trần trên 95% cho tỉ lệ thật khi quan sát 0/n (rule of three dạng đúng)."""
    return (1 - 0.05 ** (1 / n)) * 100


def overhead_pct(extra_evals, baseline_evals):
    return extra_evals / baseline_evals * 100


def slots_per_choice_position(calls=BALANCED_CALLS, choices=CHOICES):
    """Mỗi call chứa đủ mọi lựa chọn: số lần mỗi lựa chọn ở mỗi vị trí khi cân bằng hoàn hảo."""
    total_slots = calls * choices
    cells = choices * choices
    assert total_slots % cells == 0
    return total_slots // cells


def range_ratio(lo_hi):
    lo, hi = lo_hi
    return hi / lo


def agreement_gap_bounds():
    """Khoảng chênh (exhaustive - voters) khi ghép cặp hai khoảng không rõ."""
    return (AGREE_EXHAUSTIVE_PP[0] - AGREE_VOTERS_PP[1],
            AGREE_EXHAUSTIVE_PP[1] - AGREE_VOTERS_PP[0])


def agreement_ratio_bounds():
    return (AGREE_EXHAUSTIVE_PP[0] / AGREE_VOTERS_PP[1],
            AGREE_EXHAUSTIVE_PP[1] / AGREE_VOTERS_PP[0])


def mcnemar_z(net_gain_pp, discordant_pct):
    """z ghép cặp minh họa: net gain và tỉ lệ bất đồng đều tính trên cùng n.

    z = net / sqrt(discordant) * sqrt(n)/10 khi đơn vị là điểm %...
    ở đây trả z/sqrt(n) để thấy n trống thì ý nghĩa thống kê trống.
    """
    return float(net_gain_pp) / math.sqrt(float(discordant_pct) * 100)
