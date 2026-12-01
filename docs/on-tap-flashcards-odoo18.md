# Ôn tập: bộ flashcard "Odoo V.18 Certification Study Guide"

Tổng hợp từ tài liệu *Odoo V.18 Certification Study Guide: Key Concepts & Features* trên Studocu. Tài liệu gốc là một bộ flashcard hỏi–đáp xuất từ Quizlet (khoảng 73 thẻ, 13 trang).

- Bản đầy đủ 74 thẻ đọc được trên Quizlet (bộ "Odoo V.18 Certification"). Các thẻ trước đó bị khóa trên Studocu nằm ở mục 7.
- Nội dung được viết lại ngắn gọn, nhóm theo chủ đề, không theo thứ tự gốc.
- Bộ flashcard do người dùng tự soạn, không phải tài liệu của Odoo. Mình đã đối chiếu những thẻ đáng ngờ với mã nguồn và tài liệu Odoo 18:
  - ✅ đúng với Odoo 18
  - ⚠️ sai hoặc thiếu chính xác, kèm đáp án đúng

---

## 1. Giao diện chung và thao tác cơ bản

| Câu hỏi | Ghi nhớ |
|---|---|
| Biểu tượng đồng hồ ở góc trên bên phải trang chủ dùng để làm gì? | Xem tổng quan các **activity** được giao cho mình. |
| Phím tắt mở **command palette**? | `Ctrl + K` (Windows/Linux), `Cmd + K` (macOS). |
| Nút tròn đặc ở góc trên bên phải? | Nút **check in / check out** của app Attendances, dùng để chấm giờ làm trong ngày. Hệ thống ghi lại vị trí và địa chỉ IP. |
| View nào **không** cho group nhiều cấp? | **Kanban** (chỉ group theo một cấp). |
| Hai loại contact trong Odoo? | **Individual** và **Company**. |
| Multi-company: làm sao để một khách hàng hiện ở mọi công ty? | Để trống trường **Company** trên contact (tab Sales & Purchase). |
| Cách bảo vệ tài khoản tốt hơn? | Bật **2FA** (xác thực hai lớp). |
| User chỉ có quyền *Administration: Access Rights* có cài app/module được không? | **Không.** Họ chỉ gửi được yêu cầu kích hoạt tới người có quyền *Administration: Settings*. |
| Khác nhau giữa **Send message** và **Log note** trong chatter? | Message gửi ra ngoài cho khách hàng và thông báo cho mọi follower. Log note là ghi chú nội bộ, chỉ người dùng nội bộ thấy, hoặc người được @mention. |
| Chế độ màu có sẵn? | **Light** và **Dark**. Dark mode là tính năng của bản Enterprise. |
| App nào chạy được khi mất mạng trên database SaaS mặc định? | **Point of Sale**. |
| Áp hai bộ lọc thì là điều kiện gì? | Thẻ gốc trả lời **AND**. Quy tắc chung của Odoo: hai filter **khác nhóm** kết hợp bằng AND, hai filter **cùng nhóm** kết hợp bằng OR. |
| Vì sao chỉ sort được một số cột? | Chỉ sort được các trường **được lưu trong database** (stored). |
| Lưu hoặc hủy thay đổi thủ công trên một bản ghi? | Lưu: biểu tượng **đám mây** cạnh breadcrumb hoặc `Alt + S`. Hủy: biểu tượng **mũi tên vòng** hoặc `Alt + J`. |
| Biểu tượng con bọ ở góc trên bên phải? | **Debug menu**, chỉ hiện khi bật developer mode. Dùng để xem thông tin bản ghi, chạy test, đăng nhập superuser, bật/tắt tour. |
| Dấu `>` ở góc trên bên trái trên dashboard? | Quay lại ngay màn hình (view) đang làm dở trước đó. |
| Muốn dùng **WhatsApp template** cần làm gì trước? | Template phải được **Meta** (công ty mẹ của WhatsApp) duyệt. |

## 2. Website

| Câu hỏi | Ghi nhớ |
|---|---|
| Có ẩn được một building block theo **ngôn ngữ** không? | ⚠️ Thẻ gốc nói "không, chỉ theo quốc gia". **Sai với Odoo 18**: mục *Visibility ‣ Conditionally* có điều kiện **Languages** (hiện khi website có từ 2 ngôn ngữ trở lên), bên cạnh Country, Browser, Device… |
| Đã thêm *Newsletter Popup*, muốn sửa thì tìm ở đâu? | ⚠️ Thẻ gốc ghi "Studio App". Đúng ra là ở **Website editor** (chế độ Edit): bấm *Newsletter Popup* trong phần **Invisible Elements** cuối thanh công cụ. Studio không liên quan. |
| Báo cáo theo dõi lượt truy cập trong app Website? | **Analytics**, **Visitors**, **Page Views**. |
| Đổi preset màu thì màu của các shape có đổi theo không? | **Có**, màu shape là màu động. |
| Website hiển thị được "social media wall" của mạng nào? | **Instagram**. |

## 3. eCommerce

| Câu hỏi | Ghi nhớ |
|---|---|
| Ngoài ô màu, còn cách nào hiển thị biến thể màu? | Hiển thị **ảnh sản phẩm** thay cho ô màu. |
| Tiệm pizza: mỗi topping là một biến thể, không muốn tạo biến thể cho mọi tổ hợp. Cách hiệu quả nhất? | Đặt **Display Type = Multi-checkbox** cho attribute. Attribute dạng này không tạo biến thể. |
| Đặt online rồi trả tiền và nhận hàng tại cửa hàng? | Bật **On-Site Payments & Picking**, tạo điểm nhận hàng, và bật payment provider **Pay in Store**. |
| Attribute Legs (Steel / Aluminum / Custom) × Color (White / Black), cả hai đều tạo biến thể. Có bao nhiêu biến thể? | **6** (3 × 2). |
| Có đổi được cách hiển thị lựa chọn biến thể trên trang sản phẩm không? | **Có**, bằng cách đổi **Display Type** của attribute. |
| Gợi ý sản phẩm tương tự để upsell trên trang sản phẩm? | **Alternative Products** (thẻ gốc ghi "Alternative/Accessory"). |
| Attribute A luôn đắt hơn attribute B 100 $. Tự động hóa thế nào? | ⚠️ Thẻ gốc ghi "Sales Price trên variant". Đúng ra là dùng **Extra Price** của giá trị attribute (trên sản phẩm: tab Attributes & Variants ‣ **Configure**). Giá biến thể = giá sản phẩm + Extra Price. |
| Gắn ribbon "Sale" cho sản phẩm ở đâu? | Ở trang **/shop** trong chế độ Edit: bấm vào sản phẩm rồi chọn ribbon. |
| Mỗi biến thể có Internal Reference riêng được không? | **Có.** |
| Gợi ý sản phẩm liên quan khi khách **checkout**? | ⚠️ Thẻ gốc ghi "Optional products". Cần phân biệt trong Odoo 18: **Optional Products** hiện trong hộp thoại khi bấm *Add to Cart*; **Accessory Products** hiện trong **giỏ hàng / checkout**. Nếu đề hỏi "lúc checkout" thì đáp án là Accessory Products. |
| Khách có cả *Invoice Address* và *Main Address*. Lúc checkout chọn địa chỉ nào? | Khách được **hỏi để tự chọn**. |
| Nhà bán sỉ: giá thay đổi theo khách và số lượng, không muốn khách tự mua mà phải liên hệ. Làm sao? | Thẻ gốc: dùng bước bổ sung để khách để lại thông tin liên hệ. ⚠️ Tên đúng trong Odoo 18 là **Extra Step During Checkout**, không phải "During Payment". |

## 4. Survey

| Câu hỏi | Ghi nhớ |
|---|---|
| Lên lịch activity cho survey từ dashboard kanban thế nào? | Bấm biểu tượng **đồng hồ** ở cuối bên phải thẻ survey. |
| Trang Participations hiện gì khi khảo sát được **đạt**? | Một **banner "Passed" màu xanh** ở góc trên bên phải. |
| Các lựa chọn của *Display Progress as* (tab Options)? | **Percentage left** và **Number**. |
| Tính năng nào **không** có trong Surveys? | Gắn một sales order vào survey. |
| Người tham gia Live Session có được thưởng điểm khi trả lời nhanh không? | **Có**: bật **Reward Quick Answers** (tab Options, phần Live Session). |

## 5. CRM

| Câu hỏi | Ghi nhớ |
|---|---|
| Khi nào đặt được **Expected Revenue** cho opportunity? | **Bất cứ lúc nào**, nhập hoặc sửa tay. |
| Activity loại **Meeting** dùng để làm gì? | Mở **Calendar** để tạo cuộc họp trong lịch của user. Các loại activity mặc định gồm Email, Call, Meeting, To-Do… |
| Smart button *Opportunities* trên contact là công ty hiện gì? | Opportunity của **công ty đó và của mọi contact thuộc công ty**. |
| Recurring Revenues (subscription) trong CRM? | Sau khi bật trong Settings, **từng opportunity** có thể có doanh thu định kỳ (số tiền + Recurring Plan). |
| Cách nào **không** tạo lead từ website? | Đặt action của form trên trang **Shop** thành "Create an Opportunity". |
| Activity *Call* có activity nối tiếp là *Reminder* (7 ngày). Đánh dấu Call là done hôm nay thì Reminder hạn khi nào? | **7 ngày kể từ hôm nay.** |
| *Closed Date* là gì? | Ngày opportunity được **Won hoặc Lost** ✅ (Odoo 18 gán ngày này khi đạt 100% hoặc khi bị archive/lost). |
| User có quyền *User: Own Documents Only* làm việc được với lead nào? | Lead **giao cho chính mình hoặc chưa giao cho ai**. |
| Khi nào opportunity hiện trong view **Activities**? | Khi opportunity đó **có activity đã lên lịch**. |
| Ai xem được báo cáo CRM? | **Mọi CRM user** ✅ (menu Reporting dành cho nhóm *User: Own Documents Only* trở lên). |
| Xác suất thắng (probability) được tính dựa trên gì? | **Dữ liệu trong chính database của bạn** (Predictive Lead Scoring). |

## 6. Knowledge

| Câu hỏi | Ghi nhớ |
|---|---|
| Đúng hay sai: "Trong Knowledge, một bản ghi là folder hoặc article, không thể là cả hai." | **FALSE.** Knowledge không có "folder" riêng: mọi thứ đều là **article**, và một article vừa có nội dung vừa chứa được các article con. |

## 7. Các thẻ bổ sung (trước đó bị khóa trên Studocu)

**Chung**

| Câu hỏi | Ghi nhớ |
|---|---|
| Mặc định follower được thông báo khi nào? | Khi có **message** trên bản ghi. Người được **@mention** cũng nhận thông báo. Log note thì không thông báo cho follower. |
| Biểu tượng nhỏ **EN** bên phải một trường trên form sản phẩm là gì? | Trường **dịch được**: bấm vào để nhập giá trị theo từng ngôn ngữ. |
| Archive một công ty thế nào? | Settings ‣ **Manage Companies** ‣ chọn dòng công ty ‣ **Actions ‣ Archive**. |
| Email template bị hỏng, đưa về bản gốc thế nào? | Settings ‣ **Review All Templates** ‣ mở template ‣ bấm **Reset Template**. |

**Website**

| Câu hỏi | Ghi nhớ |
|---|---|
| Block đã chỉnh sửa có dùng lại được không? | **Có**: lưu block lại rồi dùng ở bất kỳ trang nào. |
| Building block dùng chung cho mọi theme hay riêng từng theme? | **Dùng chung**: mọi theme có cùng block và tính năng. |
| Ẩn block theo thiết bị nào? | **Desktop** và **Mobile**. |
| Tab **Optimize SEO** để làm gì? | ⚠️ Thẻ gốc ghi "tự sinh title và description". Thực tế hộp thoại này cho bạn **nhập và chỉnh** title, description, keyword và xem trước kết quả tìm kiếm, không tự sinh nội dung. |
| Tùy biến giao diện mobile được không? | **Có**, Odoo 18 có chế độ xem mobile trong editor. ⚠️ Lưu ý: các tùy chọn riêng cho mobile (ẩn/hiện, thứ tự cột…) không ảnh hưởng desktop, nhưng nội dung chữ thì dùng chung cho cả hai. |
| Thêm **cookie bar** tùy chỉnh? | Bật trong **Website ‣ Configuration ‣ Settings**. |
| Block **Search Bar** chọn được đối tượng tìm kiếm không? | **Có**: sản phẩm, trang, blog, sự kiện, việc làm, forum, khóa học (tùy module đã cài). |

**Survey**

| Câu hỏi | Ghi nhớ |
|---|---|
| Câu hỏi **Matrix** là gì? | Mỗi **dòng** là một câu hỏi con, người trả lời chọn đáp án ở các **cột**. |
| Question Selection = **Randomized per Section**? | Mỗi section chỉ hiện một số câu chọn ngẫu nhiên, số câu đặt theo từng section. Chế độ này bị bỏ qua với Live Session. |
| Kết thúc survey bằng lời nhắn riêng? | Nhập nội dung vào tab **End Message** của survey. |
| (Câu có hình) Sản phẩm "Relaxing 25 Minute Massage": Product Type = Service, Invoicing Policy = Based on Timesheets, Create on Order = Nothing. Sửa trường nào? | **Invoicing Policy**: đây là dịch vụ giá cố định, nên không lập hóa đơn theo timesheet. |

**CRM**

| Câu hỏi | Ghi nhớ |
|---|---|
| Đúng hay sai: "Xóa một opportunity cũng giống như đánh dấu Lost." | **FALSE**: Lost giữ lại bản ghi (archive, có Lost Reason) để thống kê; xóa là mất hẳn. |
| Đúng hay sai: "Trung bình, lead dễ thắng hơn opportunity." | **FALSE**. |
| Báo cáo **Forecast** dùng để làm gì? | Xem nhanh các opportunity, nhóm theo **Expected Closing** (theo tháng). |
| Gắn một sales order có sẵn vào một opportunity có sẵn được không? | **Có**: trên sales order, tab **Other Info**, trường **Opportunity**. |
| Trường **Probability** trên opportunity cho biết gì? | Khả năng chốt được thương vụ với khách này. |
| Thêm **Property** vào form opportunity thế nào? | Bấm biểu tượng **bánh răng** trên form ‣ **Add Properties**. |

---

## Các điểm dễ nhầm cần nhớ

1. **Ẩn block theo ngôn ngữ: được.** Dùng *Visibility ‣ Conditionally ‣ Languages*.
2. Newsletter Popup sửa trong **Website editor ‣ Invisible Elements**, không phải trong Studio.
3. Chênh giá theo attribute: dùng **Extra Price** của giá trị attribute, không sửa Sales Price của từng biến thể.
4. Gợi ý khi **Add to Cart** là **Optional Products**; gợi ý trong **giỏ hàng / checkout** là **Accessory Products**; gợi ý trên **trang sản phẩm** là **Alternative Products**.
5. Bước thêm thông tin trước thanh toán tên là **Extra Step During Checkout**.
6. Hai filter **khác nhóm** là AND, **cùng nhóm** là OR.
7. Lưu bằng `Alt+S`, hủy thay đổi bằng `Alt+J`, mở command palette bằng `Ctrl+K`.
8. **Optimize SEO** là để bạn tự nhập title/description, không tự sinh.
9. Lost ≠ Delete: Lost chỉ archive opportunity và giữ lại để thống kê.

Các chủ đề này cũng có trong 12 đề thi thử của repo (nhất là phần Website, eCommerce và CRM ở Đề 7–12), dùng để luyện lại sau khi ôn.
