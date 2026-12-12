# Thông tin nhóm

Tên nhóm: ThuanJgDiff

Lớp: L3B

## Thành viên

| STT | Họ tên | MSSV | Vai trò | Checkpoint và phần việc chính |
| --- | --- | --- | --- | --- |
| 1 | Nguyễn Tài Minh Huy | 2A202603828 | Trưởng nhóm | CP1–CP3: tích hợp audio local, knowledge base 15 mục, bộ eval 18 câu, kiểm thử và tài liệu kỹ thuật |
| 2 | Phạm Lê Chuẩn | 2A202603784 | Thành viên | CP4–CP5: thử cấu hình và đo latency; đánh giá voice, hoàn thiện báo cáo, demo và hồ sơ nộp |

## NguyễnTaiMinhHuy-2A202603828

- Checkpoint phụ trách/đã làm: CP1–CP3 theo phân công của nhóm.
- Phần việc: CP1 tích hợp Faster Whisper STT local, Piper TTS local và OpenRouter LLM; xử lý lỗi xác thực API và PyAV; kiểm thử hội thoại thực tế. CP2 xây knowledge base hỗ trợ kỹ thuật 15 mục. CP3 xây bộ eval 18 câu (15 trong phạm vi, 3 ngoài phạm vi), retrieval đạt 18/18 (100%); Ruff và 55/55 tests đạt.
- File chính: `src/voice_agent/local_audio.py`, `src/voice_agent/config.py`, `src/voice_agent/services.py`, `knowledge/faq.md`, `eval/questions.json`, `tests/test_local_audio.py`.
- Điều học được: Cách tích hợp STT/TTS local và chuẩn bị dữ liệu để đánh giá retrieval.

## PhamLeChuan-2A202603784

- Checkpoint: CP4 có số liệu trong `ARCHITECTURE.md`; CP5 có transcript cho đủ 18 câu và link demo trong `report/README.md`. Latency hiện ghi là LLM TTFB; cần đo end-to-end nếu muốn nộp số đo đúng theo định nghĩa đề bài.
- Phần việc: Chạy tuning; đánh giá agent bằng giọng nói; quay demo và cập nhật báo cáo nộp bài.
- File chính: `ARCHITECTURE.md`, `docs/EVALUATION.md`, `report/README.md`.
- Điều học được: Retrieval offline đạt 100% không đồng nghĩa voice agent trả lời đúng mọi câu; STT vẫn có thể làm sai các thuật ngữ như `venv`, `Pipecat` và `VAD_STOP_SECS`. Trong các cấu hình đã thử, `VAD_STOP_SECS=0.6` giữ được câu hỏi khi ngập ngừng với latency thấp hơn cấu hình 1.0.
