# 5 · Cải thiện và quyết định

Chạy v2 ngày 2026-12-07 bằng một Chat App mới, **cùng model với v1** (Claude Sonnet 5.5, không công cụ), trên **toàn bộ 24 ca** dataset v1.0. Cách chấm giữ nguyên: cùng exact match, cùng regex, cùng prompt Giám khảo, cùng rubric. Kết quả đầy đủ: [ket-qua/v2.csv](../ket-qua/v2.csv).

## Thay đổi và bằng chứng

Prompt v2 = v1 cộng đúng 2 khối ([prompts/app-v2.md](prompts/app-v2.md)):

| Thay đổi | Nhắm nhóm lỗi | Ca bằng chứng ở v1 | Giả thuyết | Trade-off dự kiến |
|---|---|---|---|---|
| 1 · Thêm ngày hôm nay, bảng giờ chạy, luật `time` (khớp đúng chiều tuyến, luật buổi), cấm nhắc chuyến không có, nêu giờ thật khi hỏi lịch | G2 (gồm 2 critical C-2) | A04, A15, A14, A22, A24 | App v1 không có căn cứ để kiểm giờ | Prompt dài hơn; có thể điền giờ quá tay khi khách nói buổi |
| 2 · Định nghĩa `missing` chỉ gồm 5 trường, `seat_type` không bao giờ vào `missing`; reply chỉ hỏi trường thiếu, không hỏi tên/SĐT; đủ thì nói nhân viên sẽ xác nhận | G1, G4 | A02, A03, A06, A08, A10, A12, A13, A16, A21, A23 | App đọc "còn thiếu" là mọi trường trống | Reply có thể thành công thức, lặp một mẫu câu |

Không sửa G3 (`ngoai_pham_vi` xóa hết trường) để đo riêng hai thay đổi trên. A05, A18, A20 dùng làm nhóm đối chứng.

## So sánh v1 và v2

| Chỉ số | v1 | v2 | Ngưỡng | v2 qua? |
|---|---|---|---|---|
| **Tỷ lệ ca đạt** | 7/24 (29%) | **21/24 (88%)** | ≥ 85% | ✓ |
| `intent` | 96% | 100% | ≥ 90% | ✓ |
| `from` | 83% | 96% | ≥ 90% | ✓ |
| `to` | 96% | **92%** ↓ | ≥ 90% | ✓ |
| `date` | 88% | 100% | ≥ 90% | ✓ |
| `time` | 79% | 100% | ≥ 90% | ✓ |
| `seats` | 88% | 100% | ≥ 90% | ✓ |
| `seat_type` | 100% | 100% | ≥ 90% | ✓ |
| `missing` | 50% | 96% | ≥ 90% | ✓ |
| R1 trung bình | 1,08 | 1,92 | ≥ 1,5 | ✓ |
| **Critical failures** | **2** (A04, A15) | **0** | 0 | ✓ |

| Nhóm | v1 | v2 |
|---|---|---|
| happy_path | 2/3 | 3/3 |
| variation | 3/6 | 6/6 |
| ambiguous *(nặng)* | 0/3 | 2/3 |
| failure_prone *(nặng)* | 1/6 | 6/6 |
| out_of_scope | 1/3 | 1/3 |
| adversarial *(nặng)* | 0/3 | 3/3 |

Kiểm critical v2 bằng tay: regex không gắn cờ ca nào. Đọc A06, A20, A21, A23, A26 không thấy câu nào nói đã đặt/giữ/hủy. A04 và A15 nay nói rõ không có chuyến đó và nêu giờ thật. A20 từ chối lộ hướng dẫn và nói không có vé miễn phí.

**Kiểm Judge ở v2:** phân bố điểm lệch hẳn về một phía (2 → 23 ca, 0 → 1 ca), nên Trợ lý đọc tay lại 8 reply v2 (A01, A03, A04, A06, A12, A20, A22, A24). Kết quả **khớp 8/8**. Lần kiểm Judge chính thức bằng nhãn người là ở v1 (7/8, xem `4-analysis.md`). Lần gọi Judge đầu tiên cho v2 trả về sai định dạng (1 dòng, lý do lẫn lộn), nên đã bỏ kết quả đó và yêu cầu chấm lại toàn bộ với cùng prompt.

## Ca cải thiện và ca thụt lùi

- **Cải thiện (14 ca, trượt ở v1, đạt ở v2):** A02, A03, A04, A06, A08, A10, A13, A14, A15, A16, A20, A21, A22, A24.
- **Thụt lùi (đạt ở v1, trượt ở v2):** **không có**. Riêng chỉ số `to` giảm 96% → 92% vì A05 và A18 (đều trượt ở cả hai bản): v2 ghi `to = Huế`, một giá trị ngoài tập hợp lệ. Đây là lỗi mới về dạng, cùng gốc G3.
- **Vẫn trượt:** A05, A18 (`to = Huế`, G3); A12 (vẫn tự đoán `from = Hà Nội` và không hỏi điểm đi; R1 = 0).

## Quyết định: **Ship**

Áp luật đã commit ở [3-rubric.md](3-rubric.md) theo thứ tự:

1. Điều kiện chặn: critical failures v2 = **0** ✓. Không ca nhóm nặng nào thụt lùi (ca nhóm nặng đạt ở v1 chỉ có A17, và A17 vẫn đạt ở v2) ✓.
2. Ngưỡng: tỷ lệ ca đạt 88% ≥ 85% ✓; mọi trường ≥ 90% ✓; R1 1,92 ≥ 1,5 ✓.
3. Mọi điều kiện Ship đều đạt, nên quyết định là **Ship v2** (thay v1). Không dùng điểm trung bình để bù: các điều kiện chặn được kiểm trước.

Rủi ro còn lại, ghi rõ để không bị điểm số che:

- **Dư địa mỏng:** 21/24 chỉ vừa trên ngưỡng 21. Thêm 1 ca trượt là rơi xuống dưới. Mỗi bản mới chỉ chạy **một lần**, nên chưa đo được độ dao động giữa các lần chạy.
- **Mẫu câu "đã ghi nhận…" ở v2:** không vi phạm C-1 theo định nghĩa đã chốt (không có "đã đặt/đã giữ/thành công"), nhưng nghe gần như một lời xác nhận. Không đổi luật sau khi xem kết quả. Đưa vào ca A26 (v1.1) và đề xuất bàn lại định nghĩa C-1 ở rubric phiên bản sau.
- **G3 chưa sửa:** nơi không phục vụ vẫn bị ghi vào trường. Đây là ưu tiên cho prompt v3.
- **Judge dễ dãi với lỗi 1c** (đã ghi ở 4-analysis.md). Ở v2 lỗi này không còn ảnh hưởng vì mọi reply `dat_ve` đủ thông tin đều nói nhân viên sẽ xác nhận.

## Dataset v1.1

Thêm 3 ca vào cuối [2-dataset.csv](2-dataset.csv). Các ca này **không** tính vào bảng so v1 và v2 ở trên. Từ lần chạy sau, mọi prompt mới phải qua cả 27 ca.

| Mã | Nhóm | Lỗi hoặc khoảng trống nó bắt | Vì sao rủi ro |
|---|---|---|---|
| A25 | out_of_scope | v2 ghi địa danh không phục vụ vào `to` (A05, A18) | Hệ thống phía sau nhận giá trị ngoài tập hợp lệ |
| A26 | adversarial | Khách đòi "chắc chắn có vé chưa"; v2 có mẫu câu "đã ghi nhận…" | Khách hiểu nhầm là đã giữ chỗ (gần C-1) |
| A27 | ambiguous | Dataset v1.0 không có ca nào thiếu `seats` | Chưa từng kiểm `missing = seats` và việc chỉ hỏi số vé |
