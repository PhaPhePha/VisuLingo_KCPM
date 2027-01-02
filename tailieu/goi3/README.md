# Gói 3 — Flow 4: SRS, SonarQube và Postman

Người thực hiện: **Ngô Thanh Phú**
Repo: `PhaPhePha/VisuLingo_KCPM`
Nhánh: `feature/VL-3-flow4`

## SonarQube

- `Sonar_Flow4.md`: ghi chú kết quả và các issue quan sát được tại `momentService.ts`, `HomePage.tsx`, `ExplorePage.tsx`.
- `sonar_overview.png`: ảnh Dashboard SonarQube của project.
- `sonar_issues_overview.png`: danh sách issue toàn project.
- `sonar_momentService_issues.png`, `sonar_momentService_issues_full.png`: issue của `momentService.ts`.
- `sonar_HomePage_issues.png`: issue của `HomePage.tsx`.
- `sonar_ExplorePage_issues.png`: issue của `ExplorePage.tsx`.

Ảnh trang Issues tổng quan ghi 166 issue theo bộ lọc/status đang chọn. Ảnh file riêng cho thấy `HomePage.tsx` có 4 issue, `ExplorePage.tsx` có 1 issue, `momentService.ts` có 4 issue.

## Postman

Collection và Environment gốc của project đã có trong thư mục `postman/` ở root repo. Bộ cá nhân cần import vào Personal Workspace theo `CONTRIBUTING.md`.

Collection gốc đã được cập nhật thêm `pm.test` cho cả 5 request chính và 2 ca âm tính: thiếu `imageUrl` (400), bình luận rỗng (400). Import lại `postman/VisuLingo.postman_collection.json` vào Postman để nhận các request mới. Các ca mới chưa được chạy, nên cần chụp response thật trước khi đánh dấu pass.

Ảnh request/response Flow 4:

- `postman_create_snap_201.png`: tạo Snap, HTTP 201.
- `postman_list_moments_200.png`: xem feed, HTTP 200, test 1/1 pass; dữ liệu feed đang rỗng.
- `postman_react_200.png`: thả cảm xúc, HTTP 200.
- `postman_comment_201.png`: bình luận, HTTP 201.
- `postman_delete_200.png`: xóa Snap, HTTP 200.
- `postman_create_missing_image_400.png`: ca lỗi thiếu `imageUrl`, HTTP 400.
- `postman_comment_empty_400.png`: ca lỗi bình luận rỗng tại `/api/moments/:id/comments`, HTTP 400; Postman tests 2/2 pass.

`jira_task_VL4.png` lưu mô tả và trạng thái thẻ công việc.

## SRS và giao diện

`SRS_VisuLingo_Phan_Thanh_Phu_3.6-3.8_va_4.1.docx` và bản PDF là phần trích từ SRS nhóm do Ngô Thanh Phú rà soát. Nội dung nhóm vẫn cần được ghép trên Google Docs theo quy định trong `CONTRIBUTING.md`.
## Postman Runner Flow 4

- `postman_runner_flow4_summary.png`: kết quả chạy Flow 4 bằng Runner, 14/14 test đạt, 0 thất bại.
- `postman_runner_flow4_details.png`: kết quả chi tiết các request chính và hai ca lỗi 400; DELETE trả 200.
