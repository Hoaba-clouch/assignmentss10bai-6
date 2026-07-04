# Hệ thống kiến thức Mindmap

## Giới thiệu

Bài tập yêu cầu sinh viên tự hệ thống lại kiến thức của một buổi học bằng cách sử dụng Mindmap. Do không thể trực tiếp tạo một Mindmap đồ họa thông qua công cụ như Xmind trong môi trường lập trình này, ứng dụng Python `mindmap_generator.py` được tạo ra để mô phỏng quá trình xây dựng một cấu trúc kiến thức phân cấp, tương tự như cách Mindmap hoạt động.

Chương trình cho phép người dùng nhập các chủ đề chính và các chủ đề con/chi tiết một cách có cấu trúc, sau đó hiển thị cấu trúc đó dưới dạng văn bản. Điều này giúp hình dung cách tổ chức thông tin một cách có hệ thống.

## Chức năng

*   **Thêm chủ đề/chi tiết:** Người dùng có thể nhập đường dẫn phân cấp (ví dụ: "Chủ đề chính > Chủ đề con") và nội dung mô tả cho mỗi nút trong Mindmap.
*   **Hiển thị Mindmap:** Chương trình sẽ in ra cấu trúc Mindmap hiện tại dưới dạng văn bản có phân cấp rõ ràng, giúp người dùng dễ dàng theo dõi và kiểm tra.

## Hướng dẫn chạy chương trình

Để chạy chương trình này, bạn cần có Python 3 cài đặt trên hệ thống của mình.

1.  **Lưu file:** Lưu nội dung của file `mindmap_generator.py` vào một file có tên tương tự (ví dụ: `mindmap_generator.py`).
2.  **Mở Terminal/Command Prompt:** Điều hướng đến thư mục chứa file `mindmap_generator.py`.
3.  **Chạy chương trình:** Gõ lệnh sau và nhấn Enter:
    ```bash
    python mindmap_generator.py
    ```
4.  **Sử dụng chương trình:**
    *   Sau khi chạy, chương trình sẽ hiển thị một menu.
    *   Chọn `1` để thêm một chủ đề hoặc chi tiết mới. Bạn sẽ được yêu cầu nhập đường dẫn (ví dụ: `Mục tiêu > Tổng quan`) và nội dung liên quan.
    *   Chọn `2` để hiển thị toàn bộ cấu trúc Mindmap đã xây dựng.
    *   Chọn `3` để thoát khỏi chương trình.

Ví dụ về tương tác khi chạy chương trình:

```
--- MENU ---
1. Thêm chủ đề/chi tiết
2. Hiển thị Mind Map
3. Thoát
Chọn chức năng: 1
Nhập đường dẫn chủ đề (ví dụ: 'Chủ đề chính > Chủ đề con > Chi tiết'): Mục tiêu > Tổng quan
Nhập nội dung/mô tả cho chủ đề này (để trống nếu chỉ là tiêu đề): Hiểu được tổng quan đến chi tiết của buổi học
Đã thêm chủ đề/chi tiết.

--- MENU ---
1. Thêm chủ đề/chi tiết
2. Hiển thị Mind Map
3. Thoát
Chọn chức năng: 1
Nhập đường dẫn chủ đề (ví dụ: 'Chủ đề chính > Chủ đề con > Chi tiết'): Đánh giá
Nhập nội dung/mô tả cho chủ đề này (để trống nếu chỉ là tiêu đề): Nộp mã nguồn lên GitHub và dán link.
Đã thêm chủ đề/chi tiết.

--- MENU ---
1. Thêm chủ đề/chi tiết
2. Hiển thị Mind Map
3. Thoát
Chọn chức năng: 2

--- Mind Map Kiến Thức Của Tôi ---
- Mục tiêu:
  - Tổng quan: Hiểu được tổng quan đến chi tiết của buổi học
- Đánh giá: Nộp mã nguồn lên GitHub và dán link.

--- MENU ---
...
```