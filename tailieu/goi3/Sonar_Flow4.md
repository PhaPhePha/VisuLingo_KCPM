# SonarQube — ghi chú Flow 4

Nguồn: API công khai của project `PhaPhePha_VisuLingo_KCPM`. Thời điểm lấy: 2027-01-01T06:50:12.047410+00:00.
Commit repo: `dbd9300e7d013802a2195c0cc64626bd2ac9f75d`. Commit lần phân tích gần nhất: `dbd9300e7d013802a2195c0cc64626bd2ac9f75d`.
Dashboard: https://sonarcloud.io/summary/overall?id=PhaPhePha_VisuLingo_KCPM

| File | Cyclomatic complexity (toàn file) | Cognitive complexity (toàn file) | Dòng trùng lặp |
|---|---:|---:|---:|
| ExplorePage.tsx | 82 | 35 | 0.0% |
| HomePage.tsx | 112 | 45 | 0.0% |
| momentService.ts | 51 | 37 | 0.0% |

Các số trên là chỉ số tổng hợp của file, không phải số lỗi hay ngưỡng của một hàm.
Không thấy issue đang mở thuộc rule S3776 trong ba file ở lần truy vấn này; không được viết “Sonar báo vượt ngưỡng độ phức tạp” chỉ từ các tổng số trên.
Tỷ lệ trùng lặp 0% là kết quả Sonar của phiên phân tích này, không chứng minh không có bất kỳ đoạn logic tương tự nào.

## Cảnh báo đang mở thực tế
- `client/src/pages/ExplorePage.tsx:45` — `typescript:S9383`: Promises must be awaited, end with a call to .catch, end with a call to .then with a rejection handler or be explicitly marked as ignored with the `void` operator.
- `client/src/pages/HomePage.tsx:36` — `typescript:S9383`: Promises must be awaited, end with a call to .catch, end with a call to .then with a rejection handler or be explicitly marked as ignored with the `void` operator.
- `client/src/pages/HomePage.tsx:323` — `typescript:S6848`: Avoid non-native interactive elements. If using native HTML is not possible, add an appropriate role and support for tabbing, mouse, keyboard, and touch inputs to an interactive content element.
- `client/src/pages/HomePage.tsx:474` — `typescript:S9383`: Promises must be awaited, end with a call to .catch, end with a call to .then with a rejection handler or be explicitly marked as ignored with the `void` operator.
- `client/src/pages/HomePage.tsx:525` — `typescript:S9383`: Promises must be awaited, end with a call to .catch, end with a call to .then with a rejection handler or be explicitly marked as ignored with the `void` operator.
- `server/src/services/momentService.ts:163` — `tssecurity:S5145`: Log Injection via unsanitized user input
- `server/src/services/momentService.ts:224` — `typescript:S7773`: Prefer `Number.parseInt` over `parseInt`.
- `server/src/services/momentService.ts:225` — `typescript:S7773`: Prefer `Number.isNaN` over `isNaN`.
- `server/src/services/momentService.ts:273` — `typescript:S3516`: Refactor this function to not always return the same value.

## Ghi chú ngắn để báo cáo
HomePage.tsx có nhiều nhánh điều khiển giao diện và phối hợp nhiều trạng thái; có thể tách xử lý dữ liệu thành hook và tách phần danh sách/modal thành component.
ExplorePage.tsx nên tách bộ lọc, thẻ bài và xử lý lưu từ; xử lý rõ Promise bị bỏ quên.
momentService.ts nên tách truy vấn và chuyển đổi dữ liệu; tránh trả thành công cố định khi xóa không ảnh hưởng bản ghi; kiểm soát dữ liệu đầu vào trước khi ghi log.
Đây là đề xuất từ rà soát, chưa thực hiện refactor trong tuần 1.

## Bằng chứng
Các file measures.json, issues.json, analysis.json lưu phản hồi API thật và URL nguồn trong gói làm việc cá nhân, chưa đưa các tệp dữ liệu thô này vào thư mục gói nộp.
Ảnh Dashboard SonarQube thật được lưu cùng gói dưới tên `sonar_overview.png`. Ảnh issue chi tiết được lưu trên thẻ Jira.
