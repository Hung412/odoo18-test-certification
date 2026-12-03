# Format câu hỏi (bám theo đề thật)

## Đề thật trông như thế nào

### Đề mẫu chính thức (Odoo Certification Sample Test, Odoo 18)

Đây là nguồn chuẩn nhất. Toàn bộ 30 câu có trong trang thi ("Đề mẫu Odoo", file `data/set0.json`).

- **Chia trang theo phân hệ**: 1. Introduction / 2. CRM / 3. Inventory / 4. MRP / 5. Website / eCommerce / 6. Human Resources / 7. Timesheets / 8. Project / 9. Accounting / 10. Purchase / 11. Sales. Mỗi trang 2–4 câu, nút **Tiếp tục** (hoặc CTRL+Enter), trang cuối là **Gửi**.
- **Câu nào cũng có lựa chọn cuối "I don't know."** (0 điểm, an toàn hơn đoán sai bị −½).
- Số lựa chọn (chưa kể "I don't know."): **3 lựa chọn ở 24/30 câu**, 2 lựa chọn (Yes/No, True/False) ở 5 câu, 4 lựa chọn ở 1 câu (có "All of the above"). Có cả "None of the above".
- Câu hỏi: trung vị **12 từ**, dài nhất 38 từ (câu tình huống có số liệu). Đáp án: trung vị **7 từ**, có khi chỉ "Yes"/"No", có khi là một câu đầy đủ tới 26 từ.
- **6/30 câu có ảnh chụp màn hình thật**: thanh tìm kiếm với hai bộ lọc, form activity type, form sản phẩm, tab Purchase của sản phẩm, biểu đồ tồn kho, tab Inventory/Routes.
- Dạng câu: hỏi trực tiếp ("Where do you define…", "What happens…"), Có/Không ("Can you…?"), Đúng/Sai ("Any task can become a sub-task later on."), câu đọc hình và một câu tình huống tính toán (reordering rule + bảng giá nhà cung cấp).
- Đáp án đúng **không** luôn là lựa chọn ngắn hay dài: trong đề mẫu, đáp án đúng dài nhất ở khoảng 1/3 số câu.

### Nguồn khác

- **Trang chứng chỉ Odoo 18**: 125 câu, 1,5 giờ, đúng +1, sai −½, bỏ trống / I don't know 0, đạt từ 70%. Trung bình **khoảng 43 giây/câu**.
- **Bộ flashcard "Odoo V.18 Certification"** (Quizlet, 74 thẻ, người dự thi soạn lại; bản trên Studocu và Docsity là bản chép của bộ này): trùng nhiều câu với đề mẫu (search AND, contact multi-company, activity Reminder 7 ngày), xem [on-tap-flashcards-odoo18.md](on-tap-flashcards-odoo18.md).
- **Softeko** (đội đã thi đạt Odoo 18 với 94,8%): áp lực thời gian là khó nhất, nên luyện ở mức 30–40 giây/câu.

## Quy tắc soạn câu

**Độ dài**
- Câu hỏi: **tối đa ~20 từ**, mục tiêu trung vị 12–16 từ. Câu tình huống được phép tới 30 từ nhưng **tối đa 3 câu mỗi đề**.
- Đáp án: **tối đa ~8 từ**, mục tiêu trung vị 2–5 từ. Dùng đúng nhãn Odoo 18 (tên menu, tên cài đặt, tên nút), không thêm giải thích vào đáp án.
- Không nhồi chi tiết thừa vào câu hỏi. Mỗi câu kiểm tra **một** ý.

**Số lựa chọn**
- **3 lựa chọn** cho câu hỏi thường (như đề mẫu). Câu Đúng/Sai: đúng 2 lựa chọn `"True"`, `"False"`. Câu Có/Không: 2–3 lựa chọn (`"Yes"`, `"No"`, hoặc `"Yes, …"` / `"No, …"`).
- 4 lựa chọn chỉ khi có "All of the above".
- **Không** đưa "I don't know." vào dữ liệu: trang thi tự thêm vào cuối mọi câu.

**Tỉ lệ dạng câu mỗi đề (gần đúng)**

| Dạng | Tỉ lệ |
|---|---|
| Hỏi trực tiếp (What / Where / Which / How / When) | ~60% |
| Có/Không | ~10% |
| Đúng/Sai (mệnh đề) | ~8% |
| "Which of the following is NOT…" | ~7% |
| Câu có hình (Đề 7–12, giữ số câu có hình hiện tại) | còn lại |
| Tình huống ngắn | ≤ 3 câu |

**Không để lộ đáp án qua hình thức**
- Đáp án đúng không được thường xuyên là lựa chọn dài nhất. Với các câu có từ 3 lựa chọn, đáp án đúng chỉ dài nhất ở khoảng 15–25% số câu.
- Các lựa chọn cùng dạng ngữ pháp và cùng mức chi tiết. Không đặt từ tuyệt đối ("always", "never") chỉ ở đáp án sai.
- Câu Đúng/Sai: khoảng một nửa đáp án là True, một nửa là False.

**Đúng kiến thức**
- Mọi đáp án đúng phải đúng trên Odoo 18. Mọi đáp án sai phải sai rõ ràng (không đúng một phần).
- Nhãn và hành vi đối chiếu với mã nguồn Odoo 18 và tài liệu 18.0. Khi hai nguồn khác nhau, theo mã nguồn.
- Giải thích bằng tiếng Việt, 1–2 câu: vì sao đáp án đúng, vì sao đáp án sai dễ nhầm nhất là sai.

## Ví dụ

| Dạng | Câu hỏi | Lựa chọn |
|---|---|---|
| Trực tiếp | Which view can't group records on more than one level? | Kanban ✔ · List · Pivot |
| Có/Không | Can each product variant have its own Internal Reference? | Yes ✔ · No, only the product template |
| Đúng/Sai | Deleting an opportunity is the same as marking it as Lost. | True · False ✔ |
| NOT | Which of these is NOT a default activity type? | Email · Call · Meeting · Reminder ✔ |
| Tình huống | A pizzeria sells pizzas with any mix of toppings. Which attribute Display Type avoids one variant per combination? | Multi-checkbox ✔ · Radio · Pills · Select |
