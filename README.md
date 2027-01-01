# judgeorder-lab

Census kiểm chứng tuyên bố headline của **Estimating and Certifying an
LLM Judge's Order-Averaged Winner** (Ibne Farabi Shihab / Sanjeda Akter /
Mubina Asrafi, arXiv:2612.49882, nộp 31/12/2026). Thư viện chuẩn Python
thuần, số học chính xác bằng `Fraction`, kèm test và benchmark in bảng.
Không chạy hệ gốc, không gọi LLM judge — chỉ đối chiếu các con số
abstract tự công bố.

## Tuyên bố trong abstract

- MT-Bench: cân bằng vị trí cải thiện khôi phục winner (response điểm
  trung bình cao nhất theo mọi thứ tự) **+15,5–40,7 điểm phần trăm** so
  với tám thứ tự ngẫu nhiên phân biệt.
- CommonsenseQA năm lựa chọn: **40 balanced calls** khôi phục winner của
  Mistral-7B trong **98,59% trials** nhưng **không lần nào chứng nhận**
  được ở rủi ro 5%; independent calls khôi phục ít hơn nhưng chứng nhận
  **65,04% trials**.
- Ba judges × hai tests: thay mười updates bằng một bounded average tốn
  thêm **26,03–41,45 evaluations**; cân bằng thứ tự đổi chi phí **dưới
  nửa evaluation**.
- MT-Bench matched pairs: cân bằng tăng đồng thuận với exhaustive judge
  **+11,9–27,8 điểm** so với independent sampling, nhưng với voters chỉ
  **+0,1–5,8 điểm**; và củng cố sở thích của judge nơi voters bất đồng.

Abstract không nêu: recovery tuyệt đối của hai phía trên MT-Bench, số
pairs/trials/câu hỏi (n) ở mọi thí nghiệm, recovery của independent
calls trên CommonsenseQA, tên ba judges, chi phí evaluation tuyệt đối
của baseline, ghép cặp các khoảng theo judge/test, seed hay CI.

## Phát hiện chính

- **Gain không khóa ý nghĩa khi baseline trống**: +40,7 điểm từ baseline
  50% xóa 81,4% thất bại, từ baseline 20% chỉ xóa 50,9%; +15,5 điểm từ
  50% xóa 31,0%, từ 20% xóa 19,4%. Trần baseline suy ngược: gain 40,7
  buộc baseline ≤59,3%, gain 15,5 buộc ≤84,5% — nhưng recovery tuyệt đối
  hai phía đều trống. Khoảng rộng 25,2 điểm, max/min = 2,63×, và abstract
  không nói khoảng này trải theo judge, theo ngân sách calls, hay cả hai.
- **98,59% và 65,04% giấu mẫu số**: mẫu số chung nhỏ nhất tương thích cả
  hai phần trăm (làm tròn hai chữ số) là **778 trials** (767/778 và
  506/778); riêng lẻ 98,59% có thể từ 70/71, 65,04% từ 80/123. Đây là
  mẫu số tương thích tối thiểu, không phải n thật — abstract không cho
  n, và phần trăm có thể là trung bình theo câu hỏi thay vì đếm trials.
- **"Không lần nào chứng nhận" mạnh yếu tùy n**: 0 chứng nhận trên 71
  trials vẫn tương thích tỉ lệ chứng nhận thật tới ~4,13% (trần 95%);
  trên 778 trials trần còn ~0,38%; trên 1.000 còn ~0,30%. Khe
  recovery–chứng nhận của balanced là 98,59 điểm, chênh chứng nhận
  independent–balanced là 65,04 điểm — nhưng recovery của independent
  chỉ được mô tả "ít hơn", tương thích 98,58% lẫn 70%: lợi thế khôi phục
  của balanced có thể nhỏ tùy ý trong khi thua chứng nhận 65,04 điểm.
- **Cân bằng 40 calls × 5 lựa chọn là cân bằng thật**: mỗi call chứa đủ
  năm lựa chọn thì 200 slot chia 25 ô lựa chọn×vị trí = mỗi lựa chọn ở
  mỗi vị trí đúng 8 lần. Nhưng "tám thứ tự ngẫu nhiên phân biệt" trên
  MT-Bench matched pairs không tự giải thích: một cặp hai response chỉ
  có 2 thứ tự, nên 8 thứ tự phân biệt phải liên quan cấu trúc khác
  (nhiều response, thứ tự câu hỏi…) mà abstract không mô tả.
- **Chi phí extra không có mẫu số**: +26,03–41,45 evaluations là overhead
  65,1–103,6% nếu baseline 40 evaluations, 26,0–41,5% nếu baseline 100,
  13,0–20,7% nếu baseline 200. Chi phí baseline tuyệt đối trống nên
  "extra" không quy ra tỉ lệ được. Ngược lại cân bằng thứ tự đổi chi phí
  <0,5 evaluation = <1,93% phần extra nhỏ nhất và <1,25% của 40 calls —
  phần này nhỏ thật theo mọi mẫu số hợp lý. Khoảng extra trải 6 ô
  (3 judges × 2 tests), max/min 1,59×, giá trị từng ô trống.
- **Đồng thuận với exhaustive judge ≠ đồng thuận với voters**: hai khoảng
  +11,9–27,8 và +0,1–5,8 điểm, ghép cặp theo judge không rõ, nên chênh
  hai gain tương thích [6,1; 27,7] điểm và tỉ lệ tương thích [2,05×;
  278×]. Cận dưới phía voters 0,1 điểm (làm tròn một chữ số: thật trong
  [0,05; 0,15)) gần như không cải thiện. Cân bằng thứ tự chủ yếu làm
  judge nhất quán với chính nó khi quét mọi thứ tự, không nhất thiết gần
  voters hơn — abstract cũng ghi nó củng cố sở thích judge nơi voters
  bất đồng.
- **n trống thì ý nghĩa thống kê trống**: với bất đồng ghép cặp 20%,
  z/√n của net gain 0,1/5,8/11,9 điểm lần lượt ~0,0022/0,130/0,266 —
  cần n pairs mới biết gain nào vượt nhiễu; abstract không cho n, seed
  hay CI ở bất kỳ headline nào.

## Chạy

```bash
python3 -m unittest test_judgeorder_lab.py -v
python3 benchmark.py
```

## English summary

Exact-arithmetic census of the headline claims in arXiv:2612.49882
(balancing judge response order: +15.5–40.7 pp winner recovery on
MT-Bench; 98.59% recovery but 0% certification at 5% risk on
CommonsenseQA vs 65.04% certification for independent calls; +26.03–41.45
extra evaluations; +11.9–27.8 pp agreement with the exhaustive judge but
only +0.1–5.8 pp with voters). Findings: gains without baselines span
19–81% failure elimination; the smallest common trial denominator
compatible with 98.59%/65.04% is 778; "never certifies" bounds depend
entirely on the unstated n; extra-evaluation overhead is 13–104%
depending on the unstated baseline cost; exhaustive-judge agreement gains
are 2–278× the voter-agreement gains under unknown pairing.
