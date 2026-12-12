# Hỗ trợ kỹ thuật Voice Agent Day 26

Nguồn: README.md, docs/02-tuning.md, RULES.md, cấu hình và bản tích hợp local P1 của dự án.

## Python và môi trường ảo venv?
Dùng Python 3.11 đến 3.14. Tạo môi trường riêng bằng venv rồi kích hoạt trước khi cài thư viện.

## Cài dependencies bằng pip?
Chạy python -m pip install -e ".[dev]" trong thư mục repo sau khi kích hoạt môi trường ảo.

## Kiểm tra xung đột thư viện?
Dùng python -m pip check để tìm dependency không tương thích. Không tự ý hạ phiên bản thư viện khi chưa kiểm thử lại.

## Khởi động server Pipecat?
Chạy voice-agent run rồi mở localhost:7860/client trong trình duyệt.

## Kết nối microphone WebRTC?
Trong Playground chọn Connect và cấp quyền microphone. Nếu mic bị mute thì bật lại biểu tượng mic.

## Dừng server đang chạy?
Nhấn Ctrl+C trong terminal. Khi đổi cấu hình, khởi động server lại để áp dụng.

## API key lỗi 401?
HTTP 401 là lỗi xác thực. Kiểm tra key có thuộc đúng provider và endpoint không. Không gửi key thật vào chat hoặc commit.

## OpenRouter endpoint LLM?
Cấu hình LLM_PROVIDER=openai và LLM_BASE_URL=https://openrouter.ai/api/v1 cho endpoint tương thích. Dùng model ID đầy đủ của OpenRouter.

## Faster Whisper nhận dạng giọng nói?
Bản local dùng Faster Whisper small trên CPU int8 để chuyển âm thanh thành chữ. Có thể truyền mảng mono float32 16 kHz để tránh lỗi giải mã PyAV.

## Piper tổng hợp giọng tiếng Việt?
Bản local dùng Piper với giọng vi_VN-vais1000-medium. Model chạy trên máy và không cần API key âm thanh.

## VAD thời gian im lặng?
VAD_STOP_SECS quy định thời gian im lặng trước khi kiểm tra hết lượt. Giá trị thấp nhanh hơn nhưng có thể cắt lời khi người dùng ngập ngừng.

## Ngắt lời barge-in?
ALLOW_INTERRUPTIONS bật khả năng người dùng nói chen khi bot đang nói. Cần thử thực tế để xác nhận bot dừng và nghe lượt mới.

## Tra cứu knowledge base?
Công cụ search_knowledge tìm các mục trong knowledge/faq.md. Nếu không tìm thấy thông tin, agent phải từ chối thay vì tự bịa.

## Đo latency và transcript?
Đo từ lúc ngừng nói đến khi nghe âm thanh đầu tiên của bot. Transcript nằm trong logs/transcript-*.jsonl; không commit log hoặc bản ghi âm.

## Chạy kiểm thử pytest và Ruff?
Dùng python -m pytest -q để chạy test và python -m ruff check . để kiểm tra chất lượng mã.
