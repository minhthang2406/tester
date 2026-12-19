# QA Assistant Web UI (gọi Gemini CLI)

## Yêu cầu
- Python 3.9+ và Node.js, cài CLI: `npm i -g @google/gemini-cli`, chạy `gemini` một lần để đăng nhập.

## Chạy
- **Mac:** click đúp `start_app.command` (lần đầu: `chmod +x start_app.command`).
- **Windows:** click đúp `start_app.bat`.
- Trình duyệt tự mở `http://127.0.0.1:5055`.

## Cấu hình (`config.json`, tùy chọn)
```json
{"cli": "gemini", "extra_args": ["--yolo"], "port": 5055, "timeout_sec": 3600}
```

## Luồng (làm việc trực tiếp trên `claude_docs/tcg/`)
1. Ô **Tài liệu** → lưu vào `tcg/doc/` (nhiều file). Ô **Template** → lưu vào `tcg/temp/` (nhiều file .pptx).
2. Chọn skill → **Lập phương án** (Gemini ghi `tcg/plan.md`, không tạo file cuối).
3. Xem/sửa `plan.md` → **Xác nhận & thực hiện**.
4. Tải file kết quả ở mục "File trong thư mục tcg".

Skill `tcg-read-doc` đọc toàn bộ file trong `doc/`, `tcg-read-template` đọc toàn bộ `.pptx` trong `temp/`.
Upload file trùng tên: bản cũ chuyển vào `archive/`; `tailieu.md`/`template.md` cũ cũng được đưa vào `archive/`.
