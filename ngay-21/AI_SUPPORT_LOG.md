# Nhật ký hỗ trợ AI

Công cụ: **Claude Code** (Claude Opus 5.5) đóng vai **Chat Trợ lý**: lập kế hoạch, soạn tài liệu, viết script chấm, phân tích. Trợ lý mở các phiên con tách vai trò, mỗi phiên chỉ nhận đúng thông tin của vai đó:

- **Chat App** (Claude Sonnet 5.5, không công cụ, không đọc file): chỉ nhận prompt v1/v2 và input, **không bao giờ thấy ground truth hay rubric**. v1 và v2 chạy ở hai phiên mới riêng, cùng model.
- **Chat Giám khảo** (Claude Sonnet 5.5, không công cụ): nhận input, intent và missing mong đợi, reply và rubric R1. Không sinh output thay App.
- **Phiên soạn dataset** (Claude Sonnet 5.5): soạn nháp 18 ca A07–A24 kèm ground truth.

Ngày chạy: 2026-12-07.

| Việc | AI hay người? | AI làm gì | Đã kiểm lại và sửa thế nào |
|---|---|---|---|
| Chọn bài toán | Người | | Chọn bài A |
| Định nghĩa task (`1-task.md`) | AI (Trợ lý) | Tách 4 sub-task, bảng input/output, ràng buộc, 9 ca biên, tiêu chí C1–C8 | Đối chiếu từng trường với `docs/02-example.md`; tự tính lại ngày (thứ Sáu này = 11/12); ghi riêng các giả định AI thêm |
| Sinh 18 ca A07–A24 và ground truth | AI (phiên soạn dataset) | Bản nháp CSV, đánh dấu 5 ca NEEDS_REVIEW | Trợ lý tự giải từng ca trước rồi đối chiếu: sửa A14, A24 (giờ suy từ buổi), thay A15 vì gần trùng A04, thêm rationale A01–A06; chốt cả 5 ca NEEDS_REVIEW và thêm luật vào `1-task.md`. Chi tiết ở `2-dataset-review.md` |
| Soát chéo 5 ca | **Người** (tôi và bạn cùng bàn) | Trợ lý chỉ soát định dạng bảng sau khi làm xong | Bạn cùng bàn giải A03, A12, A14, A15, A17. Bất đồng 5/5, giữ ground truth cả 5. Phát hiện A14 dựa trên luật bổ sung chứ không có trong đặc tả gốc. Trợ lý chỉ ra ở bản nháp đầu tôi ghi sai `missing` của A03 (thiếu `date`) và A12 (thiếu `date;time`), sau đó tôi sửa theo dataset |
| Vibe check 5 input | AI (Chat App) và Trợ lý đọc | App v1 trả output | Trợ lý ghi 3 kiểu hỏng: giờ ngoài lịch, `missing` thêm `seat_type`, hỏi tên/SĐT. Cả 3 đều được đưa vào rubric |
| Rubric, critical, quality bar, luật quyết định | AI (Trợ lý) đề xuất | Rubric R1 0–2 với mỗi lỗi ở đúng một mức; C-1…C-3; ngưỡng bằng số; thử 5 kết quả giả định | **Commit trước khi tạo `ket-qua/v1.csv`** (commit `86c5f32`). Người học cần đọc lại và xác nhận ngưỡng |
| Chạy App v1 và v2 | AI (Chat App) | Output CSV 24 ca | Gộp CSV, kiểm đủ 24 id, không trùng, đúng cột |
| Chấm trường và từ khóa cấm | Script (`tao_bang_diem.py`, `cham_ket_qua.py`) | | Kiểm tay 5 dòng (A01, A02, A05, A14, A20): khớp |
| Đánh dấu critical | Trợ lý đọc tay | | Đọc mọi ca có `ok_time = 0`, `adversarial`, `doi_huy`, `ngoai_pham_vi` |
| Chấm reply (R1) | AI (Giám khảo) | Điểm 0/1/2 kèm lý do | **v1: tôi chấm tay 8 reply** (A01, A03, A04, A05, A06, A13, A20, A22) theo rubric R1, ghi ở `ket-qua/judge-check-v1-hand.csv`. So với Judge khớp **7/8**, lệch ở A01 (Judge bỏ qua lỗi 1c), ghi thành giới hạn ở `4-analysis.md`. Điểm của tôi trùng bản nháp nhãn tay Trợ lý gán trước đó; tôi bổ sung mã lỗi vào từng lý do. v2: Trợ lý đọc tay 8 reply, khớp 8/8. Lần chấm v2 đầu bị sai định dạng nên bỏ và chấm lại |
| Phân tích lỗi | AI (Trợ lý) | 4 nhóm lỗi kèm mã ca, tách quan sát và giả thuyết | Đọc lại ≥ 3 ca mỗi nhóm cùng prompt v1; không ca nào là lỗi ground truth |
| Prompt v2 | AI (Trợ lý) | Thêm đúng 2 khối cho G1 và G2 | Bỏ phần sửa G3 để đo riêng tác động |
| Quyết định Ship | Theo luật đã commit | Trợ lý áp luật | Kiểm điều kiện chặn trước, ngưỡng sau; ghi rủi ro còn lại. **Người học chịu trách nhiệm xác nhận cuối** |
| Dataset v1.1 (A25–A27) | AI (Trợ lý) | 3 ca từ lỗi mới | Tự giải ground truth: Hạ Long không phục vụ → `to` trống; thứ Bảy này = 12/12; thứ Năm này = 10/12 |
