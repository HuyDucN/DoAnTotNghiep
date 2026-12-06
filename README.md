# Hệ thống AI phân tích CV

Đồ án tốt nghiệp của **Nguyễn Huy Đức**, lớp **22CT3**, ngành **Công nghệ thông tin**.
Giảng viên hướng dẫn: **TS. Nguyễn Hà Huy Cường**. Năm báo cáo: **2026**.

Ứng dụng AI CV Skill Gap đọc CV, trích xuất kỹ năng, đối chiếu với yêu cầu công việc và đưa ra gợi ý học tập. Điểm so khớp được tính bằng công thức có trọng số, phân biệt kỹ năng đã đáp ứng, cần nâng cao và còn thiếu.

## Tài liệu và báo cáo

- [Báo cáo tốt nghiệp đúng tên đề tài đăng ký](docs/Bao-cao-tot-nghiep-Nguyen-Huy-Duc-dung-ten-dang-ky-2026.docx).
- [Kết quả thực nghiệm 25 CV giả lập](docs/experiments/cv_skill_holdout_results.md).
- [Hướng dẫn tái lập thực nghiệm](docs/experiments/cv_skill_experiment_runbook.md).
- [Hướng dẫn triển khai](docs/deployment.md).
- [Danh sách bước demo bảo vệ](docs/demo_checklist.md).

Các ảnh minh chứng gốc, bản chụp dữ liệu demo và gói minh chứng ZIP được giữ riêng trên máy vì có thể chứa tên người dùng. Bản báo cáo và dữ liệu CV giả lập phục vụ thực nghiệm được đưa vào kho mã nguồn.

## Chức năng

- Đăng ký, đăng nhập và phân quyền ứng viên, nhà tuyển dụng, quản trị viên.
- Tải CV PDF/DOCX; hỗ trợ OCR khi môi trường đã cài Tesseract.
- Phân tích CV qua API tương thích OpenAI; xem và chỉnh sửa hồ sơ kỹ năng.
- Quản lý công việc, so khớp CV–JD, giải thích điểm và lưu kết quả.
- Gợi ý kỹ năng cần học; quản lý nhà tuyển dụng và theo dõi ứng viên.

## Công nghệ

| Thành phần | Công nghệ |
| --- | --- |
| Backend | Python, FastAPI, SQLAlchemy, Alembic |
| Dữ liệu | MySQL; Redis tùy cấu hình |
| AI | API tương thích OpenAI, model cấu hình qua `OPENAI_MODEL` |
| Frontend | React 19, TypeScript, Vite, TanStack Query, Zustand |
| Xử lý CV | PyMuPDF, python-docx, Tesseract OCR |
| Triển khai | Docker Compose, GitHub Actions |

## Cài đặt trên Windows

Cần Python **3.11**, Node.js **24** và MySQL **8**. Tesseract với gói ngôn ngữ `vie` và `eng` cần thiết nếu sử dụng OCR.

```powershell
git clone https://github.com/HuyDucN/DoAnTotNghiep.git
cd DoAnTotNghiep
git switch feature/fixCICD
.\scripts\setup.ps1
```

Mở `backend/.env` được tạo từ `backend/.env.example` và điền thông tin của môi trường chạy:

- `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`: kết nối MySQL.
- `SECRET_KEY`: chuỗi bí mật riêng cho chữ ký đăng nhập; có thể tạo bằng `python -c "import secrets; print(secrets.token_hex(32))"`.
- `OPENAI_BASE_URL`, `OPENAI_API_KEY`, `OPENAI_MODEL`: địa chỉ, khóa và model được nhà cung cấp cấp quyền. Thực nghiệm của báo cáo dùng ID `grok-4.20-0309-non-reasoning` do nhà cung cấp trả về.
- `TESSERACT_CMD`: đường dẫn chương trình Tesseract nếu máy chưa thêm vào PATH.

Tạo một cơ sở dữ liệu rỗng với tên trùng `DB_NAME`, sau đó chạy migration:

```powershell
cd backend
.\venv\Scripts\python.exe -m alembic upgrade head
cd ..
```

`backend/.env` được đọc khi khởi động backend. Khi đã lưu `OPENAI_MODEL` tại đây, không cần nhập lại `$env:OPENAI_MODEL` mỗi lần chạy. Tệp `.env` ở thư mục gốc dành cho Docker Compose.

## Chạy ứng dụng

Mở hai cửa sổ PowerShell tại thư mục dự án:

```powershell
# Cửa sổ 1
.\scripts\start_backend.ps1
```

```powershell
# Cửa sổ 2
.\scripts\start_frontend.ps1
```

Giao diện: <http://localhost:5173>. API: <http://localhost:8000>. Tài liệu API: <http://localhost:8000/docs>.

## Kiểm tra

```powershell
.\backend\venv\Scripts\python.exe -m pytest tests -q
npm --prefix frontend test
npm --prefix frontend run lint
npm --prefix frontend run build
```

Các bài kiểm thử tự động sử dụng dữ liệu kiểm thử. Chạy thực nghiệm gọi AI thật cần khóa API và có thể phát sinh phí; xem hướng dẫn thực nghiệm trước khi chạy.

## Kết quả thực nghiệm và phạm vi

Trên **25 CV giả lập** thuộc tập đánh giá cuối, phương pháp từ khóa đạt Micro-F1 tên kỹ năng **0,537931**; AI đạt trung bình **0,993416** qua ba lần chạy. F1 cặp tên kỹ năng–trạng thái bằng chứng của AI là **0,924336**. Năm CV khác được dùng cho hiệu chỉnh.

Đây là kết quả trích xuất trên dữ liệu giả lập có nhãn đã duyệt, chưa đại diện cho mọi CV thực tế. Điểm so khớp CV–JD của ứng dụng là điểm đáp ứng yêu cầu theo công thức, không phải tỷ lệ chính xác AI. Các hạn chế và lỗi quan sát trong ca demo được trình bày trong báo cáo.

## Cấu trúc chính

```text
backend/              API, xử lý CV, AI và migration
frontend/             Giao diện React
data/ground_truth/    Quy tắc đánh giá và nhãn CV giả lập
demo_data/            Công cụ và CV giả lập phục vụ demo
docs/                 Báo cáo, tài liệu, kết quả thực nghiệm
scripts/              Lệnh chạy ứng dụng, triển khai, thực nghiệm
tests/                Kiểm thử backend và thực nghiệm
```

Tệp cấu hình bí mật, CV người dùng tải lên, bản sao cơ sở dữ liệu, môi trường Python, `node_modules`, bản build và tệp Word tạm được loại khỏi Git. Người clone kho cần tự cấu hình `.env` và tạo cơ sở dữ liệu.
