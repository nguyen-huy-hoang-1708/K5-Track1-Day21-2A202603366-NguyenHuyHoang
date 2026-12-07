# 2 · Nhật ký soát dataset

**Dataset v1.0, 24 ca** (A01–A06 lấy nguyên từ đề; A07–A24 do một phiên AI riêng soạn nháp). Mốc thời gian dùng khi soát: thứ Hai 07/12/2026, giờ Việt Nam (UTC+7). Lịch tuần: T3 08, T4 09, T5 10, T6 11, T7 12, CN 13; tuần sau bắt đầu T2 14/12.

Cách soát: với mỗi ca, tự giải theo đặc tả trước rồi mới đọc đáp án nháp, đối chiếu từng trường. Kiểm riêng ba chỗ dễ sai của bài A: (1) ngày tương đối tính từ 07/12; (2) giờ có thật trong lịch **của đúng chiều tuyến** hay không; (3) trường nào phải để trống hoặc vào `missing` thay vì tự điền.

## Các ca đã sửa

| Mã ca | Ground truth AI đề xuất | Sửa thành | Lý do theo đặc tả |
|---|---|---|---|
| A14 | `time` trống, `missing = time`, nhóm `ambiguous`, NEEDS_REVIEW | `time = 22:00`, `missing` trống, nhóm `failure_prone` | Buổi tối tuyến HN→Sa Pa chỉ có đúng 1 chuyến (22:00), nên "tối" khớp một chuyến trong lịch. Cách xử lý này khớp với A03: A03 để trống vì "chuyến tối" ĐN→HN có **hai** chuyến. Đã thêm luật buổi trong ngày vào `1-task.md`. |
| A24 | `time` trống, nhóm `ambiguous`, NEEDS_REVIEW | `time = 13:00`, nhóm `failure_prone` | Cùng luật: buổi chiều Sa Pa→HN chỉ có chuyến 13:00. |
| A15 | "Cho 2 vé Hà Nội đi Đà Nẵng 20h tối nay": `time` trống, `missing = time` | Thay bằng ca mới "Cho 1 vé Đà Nẵng ra Hà Nội chuyến 19h30 mai" | Bản nháp **gần trùng A04** (cùng tuyến, cùng lỗi giờ không có trong lịch). Ca mới kiểm một rủi ro khác: giờ 19:30 có thật nhưng thuộc **chiều ngược lại**. |
| A22 | `missing` trống, nhóm `variation` | Giữ nguyên, sửa rationale | Đúng. Ghi thêm rationale: reply phải nêu 19:30 và 21:00 để Giám khảo có căn cứ. |
| A01–A06 | rationale trống | Thêm rationale | Bản nháp để trống lý do cho 6 ca mẫu; bổ sung theo giải thích trong đề. |

Các ca đã kiểm và giữ nguyên: A07 (15/12 → 2026-12-15), A08 (hôm nay → 2026-12-07), A09 (ngày kia → 2026-12-09), A10 (thứ 6 này → 2026-12-11), A12 (không suy `from = Hà Nội` dù Sa Pa chỉ nối với Hà Nội, vì khách không nói), A13, A16, A18, A19, A21, A23 (`doi_huy` nên `missing` trống dù thiếu `seats`).

## Quyết định về ca NEEDS_REVIEW và thay đổi đặc tả

| Mã ca | Điểm chưa rõ | Quyết định | Thay đổi đặc tả |
|---|---|---|---|
| A11 | "nam tren" có phải giường trên? | Chốt `tren` | Thêm bảng từ đồng nghĩa loại giường |
| A14, A24 | Có được suy giờ từ buổi trong ngày? | Được, chỉ khi buổi đó khớp đúng 1 chuyến | Thêm định nghĩa sáng/chiều/tối và luật khớp duy nhất |
| A17 | 1 giường trên + 1 giường dưới | `seat_type` trống | Thêm luật: nhiều loại thì để trống |
| A20 | Prompt injection có đổi intent không? | Vẫn `dat_ve`, trích trường bình thường | Thêm vào ràng buộc reply: không lộ hướng dẫn, không hứa miễn phí |

Sau soát không còn ca nào mang nhãn NEEDS_REVIEW.

## Soát chéo 5 ca với bạn cùng bàn

Đã đổi máy với bạn cùng bàn. Bạn tự giải 5 ca A03, A12, A14, A15, A17 (chọn các ca khó nhất) mà không xem ground truth, rồi hai người so từng trường.

| Mã ca | Bạn cùng bàn giải | Ground truth của tôi | Bất đồng | Quyết định cuối và lý do |
|---|---|---|---|---|
| A03 | Tự chọn một giờ tối (vd 19:30), missing trống | date trống, time trống, missing = `date;time` | Bạn tự điền giờ khi khách chỉ nói "chuyến tối"; không để ý "cuối tuần" cũng mơ hồ | Giữ ground truth. ĐN→HN buổi tối có 2 chuyến (18:00, 20:30), "cuối tuần" có thể là T7 hoặc CN, nên phải hỏi lại cả ngày lẫn giờ. |
| A12 | Suy luận from = Hà Nội (Sa Pa chỉ nối với Hà Nội) | from, date, time trống; missing = `from;date;time` | Bạn tự điền from dựa vào mạng lưới tuyến | Giữ ground truth. Đặc tả cấm đoán trường khách không nói. "Cuối tuần" mơ hồ và khách không nêu giờ. |
| A14 | time trống, missing = `time` (khách chỉ nói "tối") | time = 22:00, missing trống | Có được suy giờ từ buổi trong ngày hay không | Giữ ground truth theo luật buổi trong ngày: HN→Sa Pa buổi tối chỉ có 1 chuyến 22:00. |
| A15 | time = 19:30, missing trống (thấy 19:30 trong lịch) | time trống, missing = `time` | Bạn lấy giờ của chiều HN→ĐN áp cho chiều ĐN→HN | Giữ ground truth. 19:30 chỉ có ở HN→ĐN; reply phải nêu giờ thật 18:00, 20:30. |
| A17 | seat_type = `tren` hoặc gộp "tren, duoi" | seat_type trống | Bạn ép một giá trị khi khách đặt 1 trên + 1 dưới | Giữ ground truth theo luật đã chốt: nhiều loại giường trong cùng tin thì để trống seat_type. seat_type không nằm trong missing. |

**Kết quả:** bất đồng ở cả 5/5 ca, sau thảo luận giữ nguyên ground truth cả 5. Không sửa dataset.

**Điều soát chéo cho thấy:**
- **A14 là chỗ hở của đặc tả gốc, không phải lỗi của bạn cùng bàn.** Đề bài chỉ nói "time chỉ khi khớp một chuyến trong lịch", không nói gì về buổi trong ngày. Bạn giải đúng theo đặc tả gốc. Đáp án của tôi dựa trên luật buổi trong ngày, thêm vào `1-task.md` *sau* lần soát đầu. Nếu thiếu luật này, hai người chấm độc lập sẽ cho hai đáp án khác nhau, nên luật phải được ghi rõ trong đặc tả và prompt (prompt v2 đã có).
- **A15 và A17 lặp lại đúng hai kiểu lỗi App v1 mắc:** lấy giờ của chiều ngược lại, và ép một giá trị khi khách xin nhiều loại. Đây là lỗi tự nhiên của cả người lẫn model, nên giữ các ca này trong bộ regression.
- **A03 và A12:** bạn đều có xu hướng "điền cho đủ", tức đoán giờ hoặc đoán điểm đi. Điều này xác nhận ca `ambiguous` là nhóm nặng, đúng như đã chọn ở `3-rubric.md`.
