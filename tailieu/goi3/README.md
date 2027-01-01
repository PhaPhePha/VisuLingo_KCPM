# Gói 3 — Flow 4: SRS, SonarQube và Postman

Người thực hiện: **Ngô Thanh Phú**
Repo: `PhaPhePha/VisuLingo_KCPM`
Nhánh: `feature/VL-3-flow4`

## SonarQube

- `Sonar_Flow4.md`: ghi chú kết quả và các issue quan sát được tại `momentService.ts`, `HomePage.tsx`, `ExplorePage.tsx`.
- `sonar_overview.png`: ảnh Dashboard SonarQube của project.

Ảnh issue chi tiết do người thực hiện chụp được đính kèm vào thẻ Jira VL-3. Số lượng ghi chú cần khớp với ảnh Dashboard/Issues tại thời điểm chụp.

## Postman

Collection và Environment gốc của project đã có trong thư mục `postman/` ở root repo. Bộ cá nhân cần import vào Personal Workspace theo `CONTRIBUTING.md`.

Ảnh request/response Flow 4 cần được đính kèm vào Jira sau khi backend local và PostgreSQL chạy ổn. Lần chạy hiện tại đã xác nhận GET feed trả `200 OK` và danh sách rỗng; POST Create Moment trả lỗi database `28P01` do credentials local chưa khớp. Không ghi POST là pass.

## SRS và giao diện

Nội dung nhóm nên ghép trên Google Docs theo quy định trong `CONTRIBUTING.md`. Wireframe tạo trong lúc chuẩn bị không được trình bày như ảnh giao diện thật. Ảnh chụp ứng dụng thực tế cần được thêm vào mục 4.1 sau khi có file ảnh và kiểm tra đúng phiên bản đang chạy.
