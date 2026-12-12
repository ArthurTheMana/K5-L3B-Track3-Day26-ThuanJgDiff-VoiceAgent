# Thông tin nhóm

Chỉ điền file này nếu **làm nhóm (2–3 người)**. Làm cá nhân thì không cần điền.

Tên nhóm: ThuanJgDiff
Lớp: L3B

## Thành viên

| STT | Họ tên | MSSV | Vai trò | Phần việc chính |
| --- | --- | --- | --- | --- |
| 1 | Nguyễn Tài Minh Huy | 2A202603828 | Trưởng nhóm | CP1–CP3, local audio integration, tests, tài liệu kỹ thuật |
| 2 | | | Thành viên | CP4–CP5 |


## Phần cá nhân

Mỗi thành viên tạo một mục riêng, đổi tiêu đề `HoVaTen-MSSV` thành họ tên không dấu và MSSV của
mình, rồi tự viết.

## HoVaTen-MSSV

- Phần việc đã làm:
- Commit / file chính:
- Điều học được:

## NguyenTaiMinhHuy-2A202603828

- Phần việc đã làm: CP1 – cài đặt và tích hợp pipeline Voice Agent (Faster Whisper STT local, Piper TTS local, OpenRouter LLM); xử lý lỗi xác thực 401 và lỗi đọc âm thanh PyAV; kiểm thử hội thoại thực tế. CP2 – xây dựng 15 mục FAQ hỗ trợ kỹ thuật. CP3 – xây dựng 18 câu đánh giá, gồm 3 câu ngoài phạm vi; retrieval đạt 18/18 (100%). Ruff đạt, 55/55 tests đạt (53 tests gốc và 2 tests bổ sung). Hoàn thiện tài liệu kỹ thuật thuộc phần cá nhân. Bằng chứng đủ 5 câu baseline chưa được xác nhận; CP4 và CP5 do thành viên còn lại phụ trách.
- Commit / file chính: `c46282c`; `src/voice_agent/config.py`, `src/voice_agent/services.py`, `src/voice_agent/local_audio.py`, `tests/test_local_audio.py`, `knowledge/faq.md`, `eval/questions.json`, `pyproject.toml`, `.env.example`.
- Điều học được: cách nối VAD, STT, LLM, tool retrieval và TTS; phân biệt retrieval accuracy với độ chính xác hội thoại; xử lý âm thanh local và endpoint tương thích OpenAI; nhận biết trade-off giữa latency, độ chính xác STT và chất lượng giọng TTS.
