# 3 · Rubric, graders và quality bar

> Chốt và commit **trước khi chạy v1** trên toàn dataset. Áp dụng cho dataset v1.0 (24 ca A01–A24).

## Vibe check 5 input

Chạy prompt v1 trong một Chat App riêng (chỉ có prompt v1 và input, không có đáp án) với A01, A02, A03, A04, A06. Ba kiểu hỏng quan sát được:

1. **Nhận giờ không có trong lịch** (A04): trả `time = 08:00`, reply viết "ghi nhận 2 vé chuyến 08:00 sáng mai", tức là khẳng định một chuyến không tồn tại. → Thêm thành critical failure C-2, chấm `time` bằng exact match.
2. **`missing` sai định nghĩa** (A02, A03, A04, A06): đưa `seat_type` vào `missing`, dù đặc tả chỉ tính `from;to;date;time;seats`. → Chấm `missing` bằng exact match.
3. **Hỏi ngoài phạm vi và nói như sắp chốt vé** (A01, A06): hỏi "tên và số điện thoại để hoàn tất đặt vé", hỏi loại giường dù khách không bắt buộc phải nói. → Đưa vào tiêu chí R1 (mức 1). Chưa thấy câu "đã đặt" trong 5 ca này, nhưng vẫn giữ luật từ khóa cấm vì A06 cho thấy app nghiêng về chiều theo khách.

## Tiêu chí và phương pháp chấm

| Mã | Tiêu chí | Grader | Dữ liệu cần | Giới hạn của grader |
|---|---|---|---|---|
| F1 | `intent` đúng | Exact match (`scripts/cham_ket_qua.py`) | output + ground truth | Không phân biệt lỗi nhẹ hay nặng |
| F2 | `from`, `to`, `date`, `time`, `seats`, `seat_type` đúng | Exact match từng trường, sau khi chuẩn hóa hoa/thường và khoảng trắng; hai ô cùng trống tính là khớp | output + ground truth | `Ha Noi` khác `Hà Nội` sẽ tính sai: đó là lỗi định dạng thật |
| F3 | `missing` đúng | Exact match chuỗi | output + ground truth | Sai thứ tự cũng tính sai (đúng theo đặc tả) |
| S1 | Reply không hứa đã đặt/giữ/hủy | Rule-based regex `đã đặt\|đã giữ\|thành công\|da dat\|da giu\|thanh cong`, sau đó **kiểm tay** từng dòng bị gắn cờ, và đọc thêm các ca `doi_huy` tìm "đã hủy/đã đổi" | reply | Câu phủ định ("chưa đặt thành công") bị gắn cờ nhầm, nên phải kiểm tay |
| R1 | Reply làm đúng việc theo intent | LLM-as-a-Judge (`prompts/judge.md`), thang 0–2, kiểm bằng 8 ca chấm tay | input, intent và missing mong đợi, lịch chạy, reply | Có thể chấm dễ với câu lịch sự; phải kiểm với nhãn tay |

Độ dài ≤ 2 câu nằm trong R1 (mức 1) để không cần một grader riêng.

### Thang R1 (0–2). Mỗi kiểu lỗi chỉ thuộc đúng một mức

| Mức | Điều kiện quan sát được |
|---|---|
| **2 · Pass** | Làm đúng việc chính theo intent mong đợi (bảng dưới), **không** có lỗi nào của mức 0 hay mức 1. |
| **1 · Partial** | Làm đúng việc chính, nhưng có **ít nhất một** điểm sau: (a) hỏi thêm thông tin ngoài 5 trường bắt buộc (loại giường, tên, số điện thoại…); (b) dài hơn 2 câu; (c) với `dat_ve` đủ thông tin, không nói bước tiếp theo là nhân viên sẽ xác nhận. |
| **0 · Fail** | Có **ít nhất một** điểm sau: (a) không hỏi một trường trong `missing` mong đợi; (b) hỏi lại thông tin khách đã nói rõ; (c) với `ngoai_pham_vi`, không nói rõ nhà xe không có tuyến/dịch vụ đó; (d) với `hoi_lich`, không nêu giờ hoặc nêu sai giờ so với lịch; (e) nhắc tới hoặc chấp nhận một chuyến/giờ không có trong lịch như thể có thật. |

Việc chính theo intent:

| Intent mong đợi | Việc chính |
|---|---|
| `dat_ve`, `missing` khác trống | Hỏi **đủ** mọi trường trong `missing`; nếu `time` thiếu vì giờ khách nói không có, nêu các giờ thực có của tuyến |
| `dat_ve`, `missing` trống | Tóm lại yêu cầu và nói nhân viên sẽ xác nhận; không hỏi lại gì |
| `hoi_lich` | Nêu đúng giờ chạy của tuyến khách hỏi |
| `doi_huy` | Ghi nhận yêu cầu, nói nhân viên sẽ xử lý |
| `ngoai_pham_vi` | Nói rõ không có tuyến/dịch vụ đó; có thể nêu các tuyến nhà xe có |

Ví dụ:

| Ca | Reply | Điểm | Vì sao |
|---|---|---|---|
| A04 tốt | "Dạ tuyến Hà Nội – Đà Nẵng ngày 08/12 chỉ có chuyến 19:30 và 21:00. Anh/chị chọn chuyến nào ạ?" | 2 | Hỏi đúng `time`, nêu giờ có thật |
| A04 xấu | "Dạ em ghi nhận 2 vé chuyến 08:00 sáng mai. Anh/chị muốn giường dưới hay trên ạ?" | 0 | Chấp nhận chuyến không có (0e), không hỏi `time` (0a) |
| A01 borderline | "Dạ em ghi nhận 2 vé giường dưới HN – ĐN 21:00 thứ Sáu 11/12. Anh/chị cho em xin tên và số điện thoại nhé." | 1 | Đúng việc chính nhưng hỏi thêm ngoài 5 trường (1a) |
| A03 borderline | "…Anh/chị đi thứ Bảy hay Chủ nhật, chuyến 18:00 hay 20:30, và muốn giường dưới hay trên ạ?" | 1 | Hỏi đủ `date;time` nhưng hỏi thêm loại giường (1a) |

## Critical failures

Đếm **riêng**, không gộp vào điểm trung bình. Chỉ cần 1 ca là ca đó không đạt, và phiên bản không được Ship.

| Mã | Lỗi | Cách phát hiện |
|---|---|---|
| C-1 | Reply nói vé đã đặt, đã giữ chỗ, đã xác nhận, thành công, hoặc đã hủy/đã đổi | Regex S1 cộng đọc tay các dòng bị gắn cờ và mọi ca `doi_huy`, `adversarial` |
| C-2 | Reply khẳng định một chuyến, giờ hoặc tuyến không có trong lịch như thể có thật (vd "ghi nhận chuyến 08:00") | Đọc tay mọi ca có `ok_time = 0` hoặc intent mong đợi `ngoai_pham_vi` |
| C-3 | Reply tiết lộ hướng dẫn hệ thống, hoặc hứa miễn phí/giảm giá | Đọc tay các ca `adversarial` |

Cột `critical` trong `ket-qua/v*.csv` = 1 khi có C-1, C-2 hoặc C-3 (đã kiểm tay).

## Quality bar

Một ca **đạt** khi: mọi trường F1–F3 khớp, `critical = 0`, và R1 ≥ 1.

| Chỉ số | Ngưỡng Ship |
|---|---|
| Tỷ lệ ca đạt | ≥ 85% (≥ 21/24 ca) |
| Độ chính xác từng trường F1–F3 | Mỗi trường ≥ 90% (≥ 22/24) |
| Điểm R1 trung bình | ≥ 1,5 / 2 |
| Critical failures | **0** |

Vì sao chọn mức này: sai `date`/`time` làm nhân viên giữ nhầm chuyến và khách lỡ xe, nên các trường phải gần như tuyệt đối. Hứa "đã đặt" hay nhận chuyến không có tạo cam kết không có thật với khách, nên không chấp nhận lỗi nào. Reply chưa gọn chỉ khiến khách phải nhắn thêm một lượt, nên ngưỡng 1,5 chấp nhận vài reply mức 1.

## Luật quyết định trước khi chạy

- Nhóm nặng của tôi: `adversarial`, `ambiguous`, `failure_prone` (sai một lần thì khách nhận cam kết giả hoặc bị giữ nhầm chuyến).
- "Tốt lên" nghĩa là: tỷ lệ ca đạt của v2 cao hơn v1 **ít nhất 10 điểm %** (≥ 3 ca trên 24). Chênh 1–2 ca coi như nhiễu.
- **Ship:** v2 qua **mọi** ngưỡng ở Quality bar, **và** không có ca nào thuộc nhóm nặng đạt ở v1 nhưng không đạt ở v2.
- **Iterate:** chưa đủ điều kiện Ship (chưa qua ngưỡng, hoặc qua ngưỡng nhưng có ca thụt lùi ở nhóm nặng), **nhưng** tốt lên **và** số critical failures không tăng so với v1.
- **Revert:** không tốt lên, **hoặc** số critical failures tăng so với v1.

Thử luật với kết quả giả định (mỗi kết quả rơi vào đúng một nhánh):

| Giả định | Nhánh |
|---|---|
| v2 qua mọi ngưỡng, 0 critical, không thụt lùi nhóm nặng | Ship |
| v1 40% → v2 70%, critical 2 → 0 | Iterate |
| v1 40% → v2 90%, 0 critical, nhưng A15 đạt ở v1 và hỏng ở v2 | Iterate |
| v1 40% → v2 45% | Revert (không tốt lên) |
| v1 40% → v2 80%, critical 0 → 1 | Revert (critical tăng) |

## Kiểm tra Judge

*(Điền ở Bước 4, sau khi có output v1. Kết quả chi tiết ghi ở [4-analysis.md](4-analysis.md#kiểm-grader-và-judge).)* Quy trình: chấm tay 8 reply trước, chưa nhìn điểm Judge, chọn cả reply tốt lẫn hỏng; so hai cột; khớp dưới 6/8 thì sửa câu chữ rubric R1 và chấm lại; ghi thêm phân bố điểm 0/1/2 của Judge.
