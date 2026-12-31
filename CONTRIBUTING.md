# Quy tắc Phối hợp Nhóm (Contributing Guidelines) – Dự án VisuLingo (KCPM)

Tài liệu này quy định chuẩn làm việc thống nhất trên **GitHub – Jira Scrum – CI/CD (SonarQube) – Postman** cho nhóm 5 thành viên theo đúng yêu cầu của giảng viên môn **Kiểm chứng / Kiểm thử phần mềm**.

---

## 1. Danh sách Thành viên & Phân công Main Flow cố định

| Mã TV | Họ và Tên | MSSV | Vai trò | Main Flow phụ trách chính |
| :---: | :--- | :---: | :---: | :--- |
| **1** | **Nguyễn Hoàng Pha** | `091206012728` | Nhóm trưởng (Leader) | **Flow 1**: Xác thực, Hồ sơ & Chuỗi ngày học (`AUTH`, `GAM`, `SET`) |
| **2** | **Đoàn Duy Thanh** | `072206006211` | Thành viên | **Flow 2**: Nhận diện vật thể AI & Tra cứu từ vựng (`DET`, `VOC`) |
| **3** | **Nguyễn Thị Cẩm Tiên** | `072306011739` | Thành viên | **Flow 3**: Sổ từ vựng Snapbook & Bộ sưu tập Album (`SAV`, `COL`, `IMG`) |
| **4** | **Ngô Thanh Phú** | `079206033379` | Thành viên | **Flow 4**: Bảng tin Locket Moments, Xã hội & Giao diện (`MOM`, `SOC`) |
| **5** | **Huỳnh Tấn Phát** | `079206034974` | Thành viên | **Flow 5**: Quản trị hệ thống Admin, Bảo mật & Cấu hình (`ADM`, `JOB`, `NFR`) |

---

## 2. Quy tắc Git: Branch – Commit – Pull Request (BẮT BUỘC)

> ⚠️ **TUYỆT ĐỐI KHÔNG** commit hoặc `git push origin main` trực tiếp lên nhánh `main`! Mọi công việc đều phải có mã Task/Bug trên **Jira (`VL-xx`)** trước khi tạo nhánh.

### Bước 1: Cập nhật code mới nhất từ `main` và tách nhánh riêng
Trước khi bắt đầu làm một Task trên Jira (ví dụ mã Task của bạn là `VL-2`), kéo thẻ trên Jira sang cột **`In Progress`**, sau đó mở Terminal gõ:

```bash
git checkout main
git pull origin main
git checkout -b <loại-nhánh>/VL-<số>-<mô-tả-ngắn>
```

**Quy ước đặt tên `<loại-nhánh>`:**
- `feature/VL-xx-...` : Thêm cấu hình, công cụ hoặc tính năng mới *(VD: `feature/VL-1-sprint1-setup`)*
- `docs/VL-xx-...` : Bổ sung tài liệu SRS, sơ đồ Use Case, ERD, báo cáo test *(VD: `docs/VL-2-usecase-srs`)*
- `test/VL-xx-...` : Thêm Test Case, Postman script, Unit/API test *(VD: `test/VL-12-auth-bva-tests`)*
- `bugfix/VL-xx-...` : Sửa lỗi phần mềm được giao trên Jira *(VD: `bugfix/VL-18-fix-delete-moment-auth`)*

### Bước 2: Commit kèm mã `<Task ID>` ở ngay đầu câu
Để ứng dụng **GitHub for Jira** tự động gắn link Commit vào đúng thẻ Task trên Jira, mọi commit message **bắt buộc bắt đầu bằng `VL-<số>:`**:

```bash
git add <tên-file-hoặc-thư-mục-của-bạn>
git commit -m "VL-2: Add overall Use Case diagram and AI detection spec"
git push -u origin docs/VL-2-usecase-srs
```

*(Lưu ý: Chỉ `git add` đúng file mình làm, tránh `git add .` bừa bãi đẩy nhầm file nháp cá nhân lên repo).*

### Bước 3: Mở Pull Request (PR) & Chờ CI/CD + SonarQube chạy xanh
1. Lên trang GitHub của repo, bấm nút **`Compare & pull request`**.
2. Đặt tiêu đề PR bắt đầu bằng mã Jira: **`VL-2: Bổ sung sơ đồ Use Case cho tài liệu SRS`**.
3. Sau khi bấm **`Create pull request`**, hệ thống sẽ tự động chạy **2 bước kiểm tra CI/CD**:
   - ✅ **Build & Typecheck (Client + Server)** trên GitHub Actions.
   - ✅ **SonarQube Cloud Static Analysis** quét chất lượng & bảo mật mã nguồn.
4. Khi cả 2 bước kiểm tra đã hoàn tất (Pass), báo Leader (hoặc người review) kiểm tra và bấm **`Merge pull request`** vào `main`.

---

## 3. Quy trình Scrum Hàng tuần & Xoay vòng Bắt lỗi trên Jira

### Lịch cố định 1 Sprint = 1 Tuần (8 Sprints)
- **Thứ 7 hàng tuần (Start Sprint)**: Họp Sprint Planning, tạo và nhận Task theo chương học trong tuần (điền đủ `Reporter`, `Assignee`, `Start date`, `Due date`, `Description`).
- **Hằng ngày**: Họp **Daily Meeting (15 phút)** cập nhật tiến độ, kéo trạng thái thẻ trên Board và báo vướng mắc (*Blockers*).
- **Tối Thứ 6 hàng tuần (End Sprint)**: Họp **Weekly Meeting** nghiệm thu bằng chứng trên từng Task, xuất **Sprint Report** tổng kết đóng góp từng thành viên và đóng Sprint.

### Ý nghĩa 5 cột trạng thái trên Jira Board & Luồng chuyền lỗi `A → B → Blocked → C`
1. **`To Do`**: Task mới tạo trong Sprint, chưa bắt đầu.
2. **`In Progress`**: Người được giao (`Assignee`) đang thực hiện.
3. **`Blocked` *(Lock Task)***: Dùng trong quy trình bắt lỗi dây chuyền:
   - *Ví dụ*: Thành viên **A** chạy Test Case phát hiện lỗi → tạo Bug giao cho **B** sửa. Khi **B** vào sửa lại phát hiện một lỗi nền khác chặn ngang → **B** kéo thẻ của mình sang cột **`Blocked`**, tạo Bug mới mô tả lỗi chặn đó và giao cho **C** sửa. Khi **C** sửa xong và merge vào `main`, **B** mới mở khóa làm tiếp.
4. **`Ready for Re-test` (`In Review`)**: Đã push code / mở PR sửa lỗi xong, chờ người báo lỗi (`Reporter` / Tester) kiểm thử xác nhận lại (*Re-testing & Regression testing*).
5. **`Done`**: Đã đính kèm đầy đủ bằng chứng (**Test case, thực thi, kết quả / ảnh chụp** + **link Commit/PR**) và nghiệm thu đạt.

---

## 4. Quy tắc Sử dụng Postman & Soạn thảo SRS Chung

### A. Sử dụng Postman cá nhân (Tránh khóa giới hạn 3 người của bản Free)
1. Mỗi thành viên mở app **Postman** trên máy riêng, tạo một Workspace ở chế độ **Personal (`Only me`)** — **không** xin vào chung 1 Team Workspace.
2. Bấm nút **Import** → chọn **chỉ 2 file `.json`** trong thư mục `postman/`:
   - `postman/VisuLingo.postman_collection.json`
   - `postman/VisuLingo_Local.postman_environment.json`
3. Ở góc trên bên phải Postman, chọn Environment **`VisuLingo - Local (KCPM)`**.
4. **Không** dùng chế độ *Local View* của Postman mở cả thư mục gốc dự án `.git`.

### B. Phối hợp chỉnh sửa tài liệu SRS (`SRS_VisuLingo.docx`)
- Vì file `.docx` là tệp nhị phân dễ bị xung đột (conflict) nếu nhiều người cùng sửa trên nhiều nhánh Git, việc biên tập ghép nội dung chung được thực hiện trên **bản Google Docs dùng chung của nhóm**.
- Song song đó, từng thành viên vẫn lưu các file sơ đồ gốc / hình ảnh / bảng rà soát của mình vào thư mục `tailieu/bo_sung_srs/` trên nhánh Git riêng (`docs/VL-xx-...`) và mở Pull Request để ghi nhận đầy đủ lịch sử đóng góp trên Jira & GitHub.
