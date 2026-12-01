# Format câu hỏi (bám theo đề thật)

## Đề thật trông như thế nào

Nguồn đã tham khảo (tháng 12/2026):

- **Trang chứng chỉ Odoo 18** (odoo.com/slides/odoo-18-functional-certification-442): 125 câu, 1,5 giờ, đúng +1, sai −½, bỏ trống 0, đạt từ 70%. Nghĩa là trung bình **khoảng 43 giây/câu**.
- **Bộ flashcard "Odoo V.18 Certification"** (Quizlet, 74 thẻ, người dự thi soạn lại; cũng là nguồn của tài liệu trên Studocu) cho thấy câu hỏi:
  - **ngắn**: phần lớn 8–18 từ, ít khi quá 25 từ;
  - **đáp án ngắn**: thường 1–8 từ, là tên tính năng, tên menu, "Yes"/"No" hoặc một cụm ngắn;
  - nhiều dạng: hỏi trực tiếp ("What…", "Where…", "How…", "Which…"), Có/Không ("Can you…?", "Is it possible…?"), Đúng/Sai (một mệnh đề, đáp án TRUE/FALSE), "Which of the following is NOT…", câu kèm hình ("In the image below…", "According to the screenshot…") và một ít tình huống ngắn.
- **Softeko** (đội đã thi đạt Odoo 18 với 94,8%): thời gian là áp lực lớn nhất, nên luyện ở mức 30–40 giây/câu. Câu hỏi ngắn, thực tế, thường chỉ 3 lựa chọn. Nhiều câu tập trung vào cách các app liên kết với nhau.
- Các khóa luyện thi trên Udemy có cả câu một đáp án lẫn câu chọn nhiều đáp án. Một số nguồn nhắc tới lựa chọn "I don't know" (0 điểm). Hai điểm này chưa được xác nhận từ nguồn chính thức, nên đề ở đây vẫn dùng câu một đáp án và nút *Xóa lựa chọn* thay cho "I don't know".

Không đọc được đề mẫu chính thức (cần đăng nhập) và các thread trên Odoo forum (chặn truy cập tự động).

## Quy tắc soạn câu

**Độ dài**
- Câu hỏi: **tối đa ~20 từ**, mục tiêu trung vị 12–16 từ. Câu tình huống được phép tới 30 từ nhưng **tối đa 3 câu mỗi đề**.
- Đáp án: **tối đa ~8 từ**, mục tiêu trung vị 2–5 từ. Dùng đúng nhãn Odoo 18 (tên menu, tên cài đặt, tên nút), không thêm giải thích vào đáp án.
- Không nhồi chi tiết thừa vào câu hỏi. Mỗi câu kiểm tra **một** ý.

**Số lựa chọn**
- 2–4 lựa chọn. Câu Đúng/Sai: đúng 2 lựa chọn `"True"`, `"False"`. Câu Có/Không: 2–3 lựa chọn (`"Yes"`, `"No"`, hoặc `"Yes, …"` / `"No, …"` ngắn).
- Câu hỏi trực tiếp: thường 3 hoặc 4 lựa chọn.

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
