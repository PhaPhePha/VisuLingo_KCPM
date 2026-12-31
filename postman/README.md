# Bộ sưu tập Postman API – Dự án VisuLingo (KCPM)

Thư mục này chứa bộ sưu tập Postman đầy đủ **toàn bộ REST API Backend** của VisuLingo, chia sẵn theo **5 Main Flows** bám sát tài liệu [SRS_VisuLingo.pdf](../tailieu/SRS_VisuLingo.pdf).

## 1. Danh sách tệp
- `VisuLingo.postman_collection.json`: Postman Collection (chuẩn v2.1) gồm **46 requests** chia theo `0. Health Check` + `Flow 1` → `Flow 5` (bao phủ 100% các API chính và các đường dẫn bí danh).
- `VisuLingo_Local.postman_environment.json`: Biến môi trường chạy Local (`http://localhost:5000`), cấu hình sẵn tài khoản User mẫu & Admin mặc định.

## 2. Cách nhập (Import) vào Postman cho cả nhóm
1. Mở **Postman** → bấm nút **Import** (góc trên bên trái).
2. Kéo thả cả 2 file `VisuLingo.postman_collection.json` và `VisuLingo_Local.postman_environment.json` vào cửa sổ Import.
3. Ở góc trên bên phải Postman, bấm ô chọn Environment và chọn **`VisuLingo - Local (KCPM)`**.

## 3. Thứ tự chạy nhanh (Tự động truyền Token & ID giữa các API)
Collection đã được gắn sẵn script ở tab **Scripts / Tests** để tự động bắt và lưu biến môi trường, không cần copy-paste thủ công:

1. **Lấy Token User**:
   - Chạy `Flow 1 -> Register User` → tự lưu `{{targetUserId}}`.
   - Chạy `Flow 1 -> Login - User` → tự lưu `{{userToken}}` cho mọi API cần đăng nhập ở Flow 1, 2, 3, 4.
2. **Lấy Token Admin**:
   - Chạy `Flow 1 -> Login - Admin` (`admin@visulingo.com` / `password123`) → tự lưu `{{adminToken}}` cho toàn bộ API quản trị ở `Flow 5`.
3. **Luồng Học từ & Album**:
   - Chạy `Flow 2 -> Lookup Vocabulary (?q=apple)` để nạp từ `apple` vào bảng `vocabularies`.
   - Chạy `Flow 2 -> Analyze Image` (nhớ chọn 1 file ảnh `.jpg/.png/.webp` ở tab `Body -> form-data -> image`) → tự lưu `{{imageId}}` và `{{imageUrl}}`.
   - Chạy các API trong `Flow 3` (`Save Word`, `Create Collection`, `Add Image to Collection`...) → các ID `{{savedWordId}}`, `{{collectionId}}` được điền tự động.
4. **Luồng Bảng tin Snap & Quản trị**:
   - Chạy `Flow 4 -> Create Moment` → tự lưu `{{momentId}}` để test tiếp `React`, `Comment`, `Delete`.
   - Chạy `Flow 5` để kiểm thử quản lý người dùng, duyệt từ vựng, `label-mappings` (`{{labelMappingId}}`), `settings`, `stats` và `audit-logs`.
