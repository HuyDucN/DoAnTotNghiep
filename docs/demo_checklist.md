# Checklist demo bảo vệ — AI CV Skill Gap

> Chuẩn bị trước giờ G: backend `uvicorn` chạy, frontend `npm run dev` chạy,
> 5 CV mẫu + 3 JD mẫu đã thử upload thành công từ hôm trước.

## A. Ứng viên (5 phút)
- [ ] Register user mới → vào được Dashboard
- [ ] Upload 1 CV PDF → status chuyển uploaded → processing → analyzed
- [ ] Mở chi tiết CV: skills trích xuất hiện đúng, không có email/phone lạ
- [ ] Thêm 1 skill thủ công → lưu được; xóa skill đó → mất khỏi danh sách
- [ ] Xem Skill Profile: kỹ năng theo đúng CV đang chọn

## B. So khớp (5 phút)
- [ ] Tạo sẵn 1 job có required + preferred skills (đừng demo job rỗng — sẽ 422)
- [ ] Match CV với job → điểm hiện, có matched/missing/weak + lời khuyên tiếng Việt
- [ ] Đổi CV khác → kết quả đổi theo, không hiện nhầm kết quả cũ (requestId)
- [ ] Mở Reports → lịch sử có đúng lần match vừa làm, kèm tên CV + vị trí
- [ ] Reanalyze CV → status về uploaded rồi analyzed lại, điểm lịch sử giữ nguyên

## C. Tuyển dụng + Admin (5 phút)
- [ ] Register recruiter mới → thử đăng job → bị chặn (chờ duyệt)
- [ ] Login admin → duyệt recruiter → recruiter đăng được job
- [ ] Recruiter mở applicants của job → thấy ứng viên đã match ở bước B
- [ ] Đổi trạng thái ứng viên new → shortlisted + ghi chú → ứng viên chỉ thấy trạng thái
- [ ] Admin mở Stats → số liệu tổng khớp; khóa/mở 1 user test → login bị chặn/mở đúng

## D. Dự phòng khi live lỗi
- [ ] AI quota hết → CV failed: nói rõ fallback rule + reanalyze sau
- [ ] Mạng chậm → polling 3s tự cập nhật, không cần F5
- [ ] File CV mở 404 → do dọn uploads tay, dùng CV mẫu dự phòng đã upload sẵn
- [ ] Job rỗng match 422 → giải thích "không đủ dữ liệu", bổ sung skill rồi match lại

## Lệnh kiểm tra trước giờ G
```powershell
cd d:\DoAnTotNghiep
python -m pytest tests/ -q
curl localhost:8000/health
```
Kỳ vọng: toàn bộ bài kiểm thử đạt và API trả {"status":"ok"}.
