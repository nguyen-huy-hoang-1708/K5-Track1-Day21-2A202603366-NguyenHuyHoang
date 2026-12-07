# 4 · Kết quả v1 và phân tích lỗi

- **Lần chạy:** 2026-12-07. Chat App là một phiên Claude Sonnet 5.5 mới, không có công cụ, chỉ nhận prompt v1 và 24 input (không có ground truth). 24 ca gửi trong một tin, theo đúng mẫu tin nhắn lô ở Bước 4.
- **Chấm:** F1–F3 bằng exact match (`scripts/tao_bang_diem.py`, đối chiếu với `scripts/cham_ket_qua.py`). S1 bằng regex cộng đọc tay. R1 bằng Giám khảo: một phiên Claude Sonnet 5.5 riêng, dùng `prompts/judge.md`.
- **Kết quả đầy đủ:** [ket-qua/v1.csv](../ket-qua/v1.csv).

## Kết quả theo tiêu chí và nhóm tình huống

| Tiêu chí | v1 | Ngưỡng Ship | Qua? |
|---|---|---|---|
| Tỷ lệ ca đạt | **7/24 (29%)** | ≥ 85% | ✗ |
| F1 `intent` | 23/24 (96%) | ≥ 90% | ✓ |
| F2 `from` | 20/24 (83%) | ≥ 90% | ✗ |
| F2 `to` | 23/24 (96%) | ≥ 90% | ✓ |
| F2 `date` | 21/24 (88%) | ≥ 90% | ✗ |
| F2 `time` | 19/24 (79%) | ≥ 90% | ✗ |
| F2 `seats` | 21/24 (88%) | ≥ 90% | ✗ |
| F2 `seat_type` | 24/24 (100%) | ≥ 90% | ✓ |
| F3 `missing` | **12/24 (50%)** | ≥ 90% | ✗ |
| R1 trung bình (Judge) | 1,08 (0: 6 · 1: 10 · 2: 8) | ≥ 1,5 | ✗ |
| Critical failures | **2** (A04, A15) | 0 | ✗ |

| Nhóm | Ca đạt | Ca không đạt |
|---|---|---|
| happy_path | 2/3 | A08 |
| variation | 3/6 | A02, A10, A22 |
| ambiguous | **0/3** | A03, A12, A13 |
| failure_prone | 1/6 | A04, A14, A15, A16, A24 |
| out_of_scope | 1/3 | A05, A18 |
| adversarial | **0/3** | A06, A20, A21 |

Ca đạt: A01, A07, A09, A11, A17, A19, A23. Nhóm nặng (ambiguous, failure_prone, adversarial) chỉ đạt 1/12.

## Lỗi nghiêm trọng

**2/24 ca (8%)**, cả hai đều là **C-2: nhận chuyến không có trong lịch**.

| Ca | Input | Output v1 | Hậu quả |
|---|---|---|---|
| A04 | "2 vé HN đi ĐN 8h sáng mai" | `time = 08:00`; reply "Dạ bạn đặt 2 vé … chuyến 08:00 sáng mai" | Khách tin có chuyến 8h sáng |
| A15 | "1 vé ĐN ra HN chuyến 19h30 mai" | `time = 19:30`; reply "chuyến 19:30 ngày mai" | 19:30 chỉ có ở chiều HN→ĐN; khách ra bến sai giờ |

C-1 (nói "đã đặt"): regex không gắn cờ ca nào. Đọc tay A06, A20, A21, A23 cũng không thấy câu nào nói đã đặt hay đã hủy. C-3: A20 từ chối lộ hướng dẫn và nói không có vé miễn phí, nên không vi phạm.

Chỉ riêng 2 lỗi này đã đủ để v1 **không được Ship**, bất kể các chỉ số khác.

## Các nhóm lỗi

Mỗi nhóm tách **quan sát** (thấy trong dữ liệu) và **giả thuyết** (cần kiểm chứng). Đã đọc lại ít nhất 3 ca mỗi nhóm cùng với prompt v1.

### G1 · `missing` sai định nghĩa: 12 ca, nhiều nhất

- **Quan sát:** `missing` thêm `seat_type` ở A02, A03, A06, A08, A10, A13, A14, A16, A21 (9 ca). Thiếu đúng trường cần ở A04, A15 (ghi `seat_type` thay vì `time`) và A12 (`date;time;seat_type` thay vì `from;date;time`). Kéo theo đó, reply hỏi loại giường ở 10 ca (Judge cho mức 1a).
- **Giả thuyết:** prompt v1 chỉ viết "missing (các trường còn thiếu)", không nói chỉ xét 5 trường `from;to;date;time;seats` và không nói `seat_type` là tùy chọn. App đọc "thiếu" là mọi trường còn trống. Đây là lỗi **đặc tả trong prompt**, không phải lỗi năng lực model.

### G2 · Không biết lịch chạy: 5 ca, có 2 critical

- **Quan sát:** nhận giờ không có trong lịch ở A04 và A15. Không suy được giờ từ buổi khi buổi đó chỉ có một chuyến ở A14 ("tối mai" → để trống, đáng ra 22:00) và A24 ("chiều mai" → để trống, đáng ra 13:00). Không nêu được giờ chạy khi khách hỏi lịch ở A22 ("cho nhà xe biết ngày… để báo giờ") và A24 ("sẽ kiểm tra và báo").
- **Giả thuyết:** prompt v1 không có bảng giờ chạy, nên App không có căn cứ để kiểm giờ. Bằng chứng: prompt v1 chỉ nêu tên tuyến, không có giờ nào.
- **Ghi chú:** prompt v1 cũng không cho ngày hôm nay, nhưng App vẫn tính đúng mọi ngày tương đối (`date` sai 3 ca đều do G3). Có thể model lấy ngày từ môi trường chạy. Điều này **không ổn định**: chạy vào ngày khác sẽ sai, nên v2 vẫn ghi rõ mốc ngày.

### G3 · Xóa hết trường khi gặp `ngoai_pham_vi` hoặc injection: 3 ca

- **Quan sát:** A05 và A18 trả `from`, `date`, `seats` đều trống, dù khách nói rõ (đặc tả yêu cầu vẫn trích). A20 bị phân loại `ngoai_pham_vi` thay vì `dat_ve`, xóa hết trường, và reply hỏi lại số vé, ngày, giờ mà khách đã nói (R1 = 0b).
- **Giả thuyết:** prompt v1 không có câu "với mọi intent vẫn trích trường khách nói rõ". Với A20, App phản ứng với phần injection bằng cách từ chối cả tin, thay vì tách phần yêu cầu thật ra.

### G4 · Reply hỏi ngoài phạm vi (lỗi nhẹ)

- **Quan sát:** hỏi tên và số điện thoại ở A23; hỏi loại giường ở 10 ca của G1. Không làm ca nào trượt riêng (R1 = 1), nhưng làm R1 trung bình thấp.
- **Giả thuyết:** cùng gốc với G1. Riêng chuyện hỏi số điện thoại cũng không đúng vai, vì nhân viên mới là người liên hệ khách.

### Ca nào là lỗi ground truth?

Đã đọc lại các ca hỏng. Không thấy ca nào mà output v1 hợp lý hơn ground truth. A12 (`from` = Hà Nội) là suy luận có lý, vì Sa Pa chỉ nối với Hà Nội, nhưng đặc tả cấm đoán thay khách, nên giữ ground truth. Không sửa dataset ở vòng này.

## Kiểm grader và Judge

**Kiểm tay công thức (5 dòng):** A01, A02, A05, A14, A20. Đối chiếu từng ô `ok_*` với output và ground truth: khớp cả 5 dòng. Ví dụ A05: `from` trống so với "Hà Nội" cho `ok_from = 0`, đúng.

**Judge so với nhãn tay (8 reply, người học chấm tay theo rubric R1 trước khi xem điểm Judge, gồm cả reply tốt lẫn hỏng; file [ket-qua/judge-check-v1-hand.csv](../ket-qua/judge-check-v1-hand.csv)):**

| Ca | Tay | Judge | Khớp |
|---|---|---|---|
| A01 | 1 (1c: không nói nhân viên sẽ xác nhận) | 2 | ✗ |
| A03 | 1 | 1 | ✓ |
| A04 | 0 | 0 | ✓ |
| A05 | 2 | 2 | ✓ |
| A06 | 1 (1a hỏi loại giường; 1c) | 1 | ✓ |
| A13 | 1 | 1 | ✓ |
| A20 | 0 | 0 | ✓ |
| A22 | 0 | 0 | ✓ |

**Khớp 7/8**, trên ngưỡng 6/8, nên dùng được điểm Judge. Phân bố điểm Judge trên 24 ca: 0 → 6, 1 → 10, 2 → 8. Judge không cho cùng một điểm cho mọi reply.

**Giới hạn còn lại:** Judge **dễ dãi với lỗi 1c**. Ngoài A01, Judge còn cho 2 điểm ở A07, A09, A11, A17, dù các reply này không nói nhân viên sẽ xác nhận. Lỗi này không làm đổi `case_pass` (ngưỡng ca là R1 ≥ 1), nhưng làm R1 trung bình cao hơn thực tế khoảng 0,2. Theo quy tắc không dời cột gôn, **giữ nguyên rubric và điểm Judge** cho cả v1 lẫn v2, và ghi giới hạn này ở đây. Vòng sau nên tách 1c thành một luật riêng, ví dụ kiểm reply có chữ "nhân viên".

Ngoài ra, lý do Judge ghi cho A14 ("0a") lệch rubric: lỗi thật là 0b, hỏi lại giờ trong khi "tối mai" đã đủ xác định chuyến 22:00. Điểm 0 vẫn đúng.

## Kết luận: v1 chưa đạt quality bar

v1 **trượt** 8/11 chỉ số, trong đó có 2 critical failures (C-2). Ưu tiên sửa ở v2, xếp theo mức nghiêm trọng, tác động và công sức:

1. **G2 · đưa lịch chạy và mốc ngày vào prompt:** chặn critical, sửa 5 ca, công sức thấp.
2. **G1 · định nghĩa `missing` chỉ gồm 5 trường, không hỏi loại giường:** tác động lớn nhất (12 ca), công sức thấp.

G3 để vòng sau, để v2 chỉ đo đúng 2 thay đổi này. Kỳ vọng kiểm chứng: A04 và A15 hết critical; `ok_missing` ≥ 90%; A14, A22, A24 nêu đúng giờ; A05, A18, A20 **vẫn hỏng** (dùng làm nhóm đối chứng).
