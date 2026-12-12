# Voice Agent Architecture Record

## 1. System overview

**Domain:** hỗ trợ kỹ thuật cho dự án Voice Agent Day 26. Người dùng là thành viên đang cài
đặt, chạy hoặc cấu hình agent. Knowledge base hiện có 15 mục về Python/venv, dependencies,
Pipecat, microphone/WebRTC, API key, OpenRouter, audio local, VAD, retrieval và log. Câu hỏi
ngoài các tài liệu này phải được từ chối lịch sự.

Luồng trong code: microphone qua WebRTC → Silero VAD/turn-taking → STT → LLM gọi
`search_knowledge` → LLM tạo câu ngắn → TTS → WebRTC phát ra loa. Transcript được ghi vào
`logs/transcript-<session>.jsonl`; code ghi lượt hội thoại dạng text, không lưu audio.

## 2. Thành phần và cấu hình baseline

Cấu hình dưới đây lấy từ `.env.example` và là baseline tham chiếu cho các thử nghiệm CP4.

| Thành phần | Provider / model | Tham số baseline | Lý do |
| --- | --- | --- | --- |
| STT | OpenAI `gpt-4o-transcribe` | `STT_PROVIDER=openai`, ngôn ngữ agent `vi` | Giá trị mặc định trong cấu hình mẫu; cần đánh giá bằng câu nói thật |
| LLM | OpenAI `gpt-4.1-mini` | `temperature=0.3`, `max_tokens=300` | Giá trị mặc định; cần so sánh độ trễ và chất lượng |
| TTS | OpenAI `gpt-realtime-2.1-mini` | `voice=marin`, `speed=1.0` | Giá trị mặc định; cần nghe thử độ rõ tiếng Việt |
| VAD / turn-taking | Silero VAD trong Pipecat | `VAD_STOP_SECS=0.2`, `VAD_CONFIDENCE=0.7`, interruptions bật | Giá trị mặc định; cần kiểm tra có cắt lời khi người dùng ngập ngừng không |
| Knowledge base | `knowledge/faq.md`, 15 mục; nội dung hỗ trợ kỹ thuật của repo | `KB_TOP_K=3`, `KB_MIN_SCORE=0.2` | Retrieval offline hiện đạt 18/18 trên bộ eval; xem `docs/EVALUATION.md` |

## 3. Grounding và an toàn

- Với câu hỏi kiến thức, system prompt yêu cầu gọi `search_knowledge` trước và chỉ dùng kết quả tool.
- Retrieval chuẩn hóa tiếng Việt bỏ dấu, so khớp unigram/bigram có trọng số IDF; heading được ưu tiên hơn phần trả lời.
- Nếu tool trả `found=false`, prompt yêu cầu nói “Xin lỗi, mình chưa có thông tin này trong tài liệu.” và gợi ý hỏi chủ đề khác.
- Chào hỏi, cảm ơn và tạm biệt có thể trả lời tự nhiên mà không gọi tool. Khi không nghe rõ hoặc câu hỏi mơ hồ, agent được yêu cầu hỏi lại.
- Câu trả lời giới hạn tối đa 3 câu ngắn, không dùng markdown, emoji, bảng hay danh sách dài để phù hợp với TTS.
- Transcript lưu nội dung text. Không đưa API key hoặc file âm thanh vào log/repo.

## 4. Thí nghiệm tuning (CP4)

Đã thử cùng bộ 5 câu hỏi cho mỗi cấu hình, ghi latency TTFB, sự kiện ngắt lời và độ đúng. Các
biến thể dưới đây mỗi lần đổi một tham số so với baseline.

| # | Cấu hình cần chạy | Latency TB (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | --- | --- | --- | --- |
| 0 | Baseline (`.env.example`) | ~1.06 s | 9 lần *(4 lần ngắt giữa chừng)* | 1 / 5 câu | **Độ trễ & Cắt lời:** LLM TTFB trung bình ~1.06 s; có 9 sự kiện `botInterrupted`, trong đó 4 lần người dùng nói chen/ngắt lời ngay sau khi bot vừa dứt câu.<br>**Độ chính xác (1/5):** Chỉ trả lời đúng câu 3 (*khởi động server Pipecat*). Các câu 1, 2, 4 bị STT nhận diện sai hoàn toàn thuật ngữ tiếng Anh (*venv*, *dependencies/pip*, *VAD_STOP_SECS*) khiến bot báo không có trong tài liệu; câu 5 (*Giá vàng* -> *"Giá vẻ"*) bot hỏi lại làm rõ thay vì từ chối thẳng. |
| 1 | Baseline + `VAD_STOP_SECS=0.6` | ~0.92 s | 7 lần *(0 lần cắt lời nhầm)* | 4 / 5 câu | **Độ trễ & Cắt lời:** LLM TTFB trung bình ~0.92 s; toàn bộ 5 câu hỏi được gom trọn vẹn thành 5 lượt duy nhất, không bị tách câu khi ngập ngừng.<br>**Độ chính xác (4/5):** Trả lời đúng câu 1 (`venv`), câu 2 (`pip`), câu 3 (`Pipecat`) và từ chối lịch sự đúng câu 5 (*Giá vàng* -> nghe nhầm *"Giáo phản"*). Chỉ sai câu 4 do STT phiên âm `VAD_STOP_SECS` thành *"VD gánh giới, stop gánh giới SECS"*. |
| 2 | Baseline + `VAD_STOP_SECS=1.0` | ~1.35 s | 9 lần *(0 lần cắt lời nhầm)* | 4 / 5 câu | **Độ trễ & Cắt lời:** LLM TTFB trung bình ~1.35 s; ngưỡng chờ `VAD_STOP_SECS=1.0` giúp giữ trọn vẹn cả 5 câu hỏi, hoàn toàn không bị ngắt câu giữa chừng khi ngập ngừng (9 sự kiện `botInterrupted` đều do người dùng chủ động ngắt lượt).<br>**Độ chính xác (4/5):** Trả lời đúng câu 1 (`venv`), câu 2 (`pip`), câu 3 (`Pipecat`) và từ chối lịch sự đúng câu 5 (*Giá vàng* -> *"Giáo phản"*). Chỉ sai câu 4 do STT phiên âm sai `VAD_STOP_SECS`. |
| 3 | Baseline + `LLM_MAX_TOKENS=150` | ~0.93 s | 7 lần *(0 lần cắt lời nhầm)* | 3 / 5 câu | **Độ dài & Latency:** Câu trả lời ngắn gọn, súc tích (1–2 câu/lượt, không bị cắt cụt giữa câu), duy trì LLM TTFB thấp ở mức ~0.93 s.<br>**Độ chính xác (3/5):** Trả lời đúng câu 2 (`pip`), câu 3 (`Pipecat`) và từ chối hợp lệ câu 5 (*Giá vàng* -> *"Giá phản"*); câu 1 (`venv` -> *"Vendor Velazir"*) và câu 4 (`VAD_STOP_SECS`) bị STT phiên âm sai nên bot báo không tìm thấy trong tài liệu. |

**Cấu hình chốt cho CP5/demo:** cấu hình #1, `VAD_STOP_SECS=0.6`, `LLM_MAX_TOKENS=300`. Cấu hình #1 và #2 cùng đạt 4/5 câu và không bị cắt câu ngoài ý muốn; chọn #1 vì latency thấp hơn (~0.92 s so với ~1.35 s).

## 5. Failure policy

| Tình huống | Hành vi mong muốn theo code | Đã kiểm tra? |
| --- | --- | --- |
| Câu hỏi ngoài tài liệu | Từ chối lịch sự, gợi ý chủ đề khác | **Đã kiểm tra (Voice & Offline):** Đạt — ở cả 3 cấu hình `#1`, `#2`, `#3`, bot từ chối lịch sự và gợi ý quay lại chủ đề kỹ thuật/Voice Agent khi hỏi câu ngoài phạm vi (*"Giá vàng hôm nay bao nhiêu?"* — STT nhận diện thành *"Giáo phản/Giá phản hôm nay bao nhiêu?"*). Riêng ở `#0` (Baseline), STT nghe sai thành *"Giá vẻ hôm nay bao nhiêu?"* nên bot hỏi lại để làm rõ mặt hàng thay vì từ chối thẳng. |
| STT nghe sai / câu mơ hồ | Hỏi lại một câu ngắn | **Đã kiểm tra (Voice):** Đạt một phần — với câu mơ hồ (như *"Giá vẻ hôm nay bao nhiêu?"* ở `#0`), bot chủ động hỏi lại một câu ngắn để làm rõ. Tuy nhiên, khi STT phiên âm lệch từ khóa kỹ thuật nhưng vẫn thành câu hoàn chỉnh (như `VAD_STOP_SECS` thành *"VD gánh dưới, stop gánh dưới SECS"* hoặc `venv` thành *"môi trường tảo Vendor Velazir"* ở `#3`), bot ưu tiên gọi tool tra cứu rồi báo không có trong tài liệu thay vì hỏi xác nhận lại. |
| Người dùng ngắt lời | Khi bật interruptions, bot nên dừng và nhận lượt mới | **Đã kiểm tra (Voice):** Đạt — ghi nhận 7–9 sự kiện `botInterrupted` mỗi phiên ngay khi người dùng bắt đầu nói chen (ví dụ các mốc `19:25:52`, `19:26:10`, `19:26:30`...), bot lập tức ngắt giọng và xử lý lượt hội thoại mới. |
| Provider lỗi 401/429/timeout | Báo lỗi rõ ràng; không bịa câu trả lời | Chưa kiểm tra end-to-end *(chưa giả lập ngắt mạng hoặc nhập sai API key trong `.env`)*. |
| Người dùng im lặng lâu | Không tự đưa câu trả lời kiến thức | **Đã kiểm tra (Voice):** Đạt — trong các khoảng nghỉ/chuyển câu giữa các lượt hỏi (ví dụ từ `19:26:21` đến `19:26:38`), bot giữ im lặng và không tự ý phát sinh câu trả lời kiến thức. |

## 6. Reproducibility

- Repo khai báo Python `>=3.11,<3.15`, `pipecat-ai[openai,anthropic,deepgram,cartesia,runner,silero,webrtc]>=1.18,<2` và `python-dotenv>=1.1,<2` trong `pyproject.toml`.
- Lệnh cài đặt: `python -m pip install -e ".[dev,local]"`; tạo `.env` từ `.env.example`, đặt `LLM_BASE_URL=https://openrouter.ai/api/v1` và API key OpenRouter cho LLM. STT dùng Faster-Whisper local, TTS dùng Piper local; không commit `.env`.
- Lệnh chạy: `voice-agent run`; mở `http://localhost:7860/client`, kết nối microphone. Cấu hình CP5 chốt: `VAD_STOP_SECS=0.6`, `LLM_MAX_TOKENS=300`.
- Retrieval offline: `voice-agent eval`. Transcript khi chạy nằm trong `logs/`.
- Môi trường đo: Python 3.13.17, Pipecat 1.18.0, Windows 11. Chưa ghi nhận điều kiện mạng khi đo.
