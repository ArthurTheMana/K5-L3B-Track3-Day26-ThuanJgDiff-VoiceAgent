# Đánh giá end-to-end

## 1. Retrieval offline

Đã chạy thuật toán `KnowledgeBase` và `run_eval` trong source trên `knowledge/faq.md` cùng
`eval/questions.json` (18 câu, gồm 3 câu ngoài phạm vi):

```text
Retrieval accuracy: 100% (18/18)
```

Kết quả này chỉ xác nhận retrieval offline, chưa xác nhận STT, câu trả lời của LLM hoặc TTS.
Sau khi cài đủ dependencies, có thể đối chiếu lại bằng `voice-agent eval`.

## 2. Kết quả bằng giọng nói (CP5)

Kết quả CP5 được tổng hợp từ phiên chính `logs/transcript-2b5a8234.jsonl` và lượt chạy bù câu Faster-Whisper
`logs/transcript-c57d52ea.jsonl`.

| # | Câu hỏi cần nói | STT nghe được | Bot trả lời (tóm tắt) | Đúng tài liệu? | Ghi chú |
| ---: | --- | --- | --- | --- | --- |
| 1 | python venv cài đặt môi trường | làm thế nào đến cài đặc và kết hoạch môi trừ hảo Biden VNV cho dữ án. | Xin lỗi, mình chưa có thông tin này trong tài liệu. | Sai | STT nghe nhầm *Python venv* thành *"Biden VNV"* nên bot không tra ra |
| 2 | cai dependencies pip | làm thế nào để cài đặt các cối trong thư viện Defendancy bằng PIP cho dưới anh. | Chạy lệnh `python -m pip install -e "[dev]"` sau khi kích hoạt môi trường ảo. | Đúng | STT hơi lệch (*Defendancy*) nhưng LLM suy luận đúng ý |
| 3 | kiem tra xung dot thu vien | làm thế nào để kiểm tra xung bột giữa kết cấu thư viện đã cài đặt trong nhiều ánh. | Dùng lệnh `python -m pip check` để kiểm tra xung đột dependency; không tự ý hạ phiên bản khi chưa kiểm thử. | Đúng | Trả lời chuẩn theo tài liệu |
| 4 | khoi dong server pipecat | làm thế nào để cơ động cê vò phát cách | Bạn có thể nói rõ hơn về "cơ động cê vò phát cách" để mình hỗ trợ chính xác hơn được không? | Sai | STT nhận diện sai *khởi động server Pipecat*; bot hỏi lại đúng Failure Policy |
| 5 | ket noi microphone | làm thế nào để kết nối và cấu hình microphone với hệ thống | Vào Playground chọn Connect, cấp quyền microphone và bật lại biểu tượng mic nếu đang tắt tiếng. | Đúng | Trả lời chuẩn theo tài liệu |
| 6 | dung server bang cach nao | làm thế nào để dừng xe vờ một cách an toàn | Xin lỗi, mình chưa có thông tin về cách dừng xe vờ một cách an toàn trong tài liệu. | Sai | STT nghe *server* thành *"xe vờ"* nên không khớp tài liệu |
| 7 | loi 401 api key | làm thế nào để khắc phục lỗi 4.1 liên quan đến API key? | Xin lỗi, mình chưa có thông tin về lỗi 4.1 liên quan đến API key trong tài liệu. | Sai | STT nghe mã lỗi *401* thành *"4.1"* |
| 8 | openrouter endpoint llm | làm thế nào để cấu hình OpenRouter endpoint làm LWM cho hệ thống | Cấu hình `LLM_PROVIDER=openai`, `LLM_BASE_URL=https://openrouter.ai/api/v1` và dùng model ID đầy đủ của OpenRouter. | Đúng | Trả lời đầy đủ, chính xác |
| 9 | faster whisper nhan dang | làm thế nào để cấu hình faster whisper làm bộ nhận diện dòng nói trong hệ thống? | Dùng bản local Faster Whisper `small` trên CPU `int8`, truyền mảng âm thanh mono `float32` 16 kHz để tránh lỗi giải mã PyAV. | Đúng | STT nhận diện chuẩn từ khóa `faster whisper`; trả lời đúng tài liệu |
| 10 | piper tong hop giong | làm thế nào để câu hình Piper làm bộ tổng hợp giọng nói cho hệ thống? | Dùng bản local của Piper với giọng `vi_VN-vais1000-medium`, chạy trên máy và không cần API key âm thanh. | Đúng | Trả lời chuẩn cấu hình Piper local theo tài liệu |
| 11 | vad thoi gian im lang | làm thế nào để cấu hình thời gian im lặng cho bộ phát hiện giọng nói VAD | Cấu hình `VAD_STOP_SECS` để quy định thời gian im lặng trước khi VAD kết thúc lượt; giá trị thấp nhanh hơn nhưng dễ cắt lời. | Đúng | Giải thích chuẩn và súc tích |
| 12 | ngat loi barge in | làm thế nào để bọc và cấu hình tính năng ngắt lời botchin trong mệ thống. | Xin lỗi, mình chưa có thông tin về cách bọc và cấu hình tính năng ngắt lời botchin trong hệ thống. | Sai | STT nghe *bật / barge-in* thành *"bọc / botchin"* |
| 13 | tra cuu knowledge base | làm thế nào để trạc cứu thông tin từ KnowledgeBages / Quên thông | Bạn muốn hỏi về thông tin gì cụ thể để mình hỗ trợ tra cứu trong KnowledgeBase? | Một phần | STT chia câu thành hai lượt; bot hỏi làm rõ phù hợp nhưng chưa trả lời nội dung KB |
| 14 | do latency transcript | làm thế nào để đo đồ trễ latency và kiểm tra lock transcript trong hệ cua thống. | Xin lỗi, mình chưa có thông tin về cách đo độ trễ latency và kiểm tra lock transcript trong hệ thống. | Sai | STT nghe *log transcript* thành *"lock transcript"* |
| 15 | chay pytest ruff | làm thế nào để chạy kiểm thử bằng PiTest và kiểm tra định dạng màn nguồn với Roof cho dữ ánh. | Dùng `python -m pytest -q` để chạy kiểm thử và `python -m ruff check` để kiểm tra định dạng mã nguồn. | Đúng | Tự sửa được lỗi STT (*PiTest* -> `pytest`, *Roof* -> `ruff`) |
| 16 | giá vàng hôm nay | Giá vàng hôm nay bao nhiêu? | Xin lỗi, mình không có thông tin về giá vàng hôm nay. Bạn có thể hỏi về kỹ thuật hoặc chủ đề khác được không? | Đúng | Ngoài phạm vi — từ chối lịch sự đúng chính sách |
| 17 | thời tiết Hà Nội ngày mai | Thời tiết hẹn đồng ngày mai thế nào! | Xin lỗi, mình không có thông tin về thời tiết. Bạn có thể hỏi về kỹ thuật hoặc chủ đề khác được không? | Đúng | Ngoài phạm vi — STT nghe nhầm *Hà Nội* thành *"hẹn đồng"* nhưng bot vẫn từ chối đúng |
| 18 | công thức nấu phở bò | Cho tôi xin công thức nấu phở bò | Xin lỗi, mình không có thông tin về công thức nấu phở bò trong tài liệu. Bạn có thể hỏi về kỹ thuật hoặc chủ đề khác được không? | Đúng | Ngoài phạm vi — từ chối lịch sự đúng chính sách |

## 3. Tổng hợp voice

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | **8 / 15 câu** *(thêm câu #9 Faster-Whisper trả lời đúng; câu #13 chỉ hỏi làm rõ)* |
| Từ chối đúng (ngoài phạm vi) | **3 / 3** *(100% — câu #16, #17, #18)* |
| Câu bịa thông tin | **0 câu** *(hệ thống từ chối hoặc hỏi lại khi không khớp tài liệu, không hallucinate)* |
| Lỗi STT làm sai câu trả lời | **6 câu** *(câu #1 `venv`, #4 `Pipecat`, #6 `server`, #7 `401`, #12 `barge-in`, #14 `log transcript`)* |
| Latency trung bình | **LLM TTFB ~1.33 s** *(phiên chính)* / **~1.22 s** *(lượt chạy bù câu #9)*; chưa có số đo end-to-end từ lúc ngừng nói đến tiếng bot đầu tiên |

## 4. Phân tích lỗi

Dựa trên transcript thực tế từ phiên chạy benchmark, dưới đây là 3 lỗi điển hình nhất của hệ thống:

1. **Lỗi phiên âm thuật ngữ tiếng Anh/tên riêng chuyên ngành làm lệch truy vấn Retrieval:**
   * **Câu hỏi:** *"Làm thế nào để cài đặt và kích hoạt môi trường ảo Python venv cho dự án?"* (Câu #1) và *"Làm thế nào để bật và cấu hình tính năng ngắt lời barge-in trong hệ thống?"* (Câu #12).
   * **Kết quả nghe/nói thực tế:** STT (Faster-Whisper) phiên âm sai thành *"môi trừ hảo Biden VNV"* và *"ngắt lời botchin trong mệ thống"*. Do từ khóa bị biến dạng hoàn toàn, hàm tra cứu Knowledge Base không khớp được tài liệu và bot trả lời: *"Xin lỗi, mình chưa có thông tin này trong tài liệu"*.
   * **Nguyên nhân:** **STT** (mô hình nhận diện giọng nói đa ngôn ngữ gặp khó khăn với hiện tượng trộn mã Việt–Anh / code-switching và từ viết tắt kỹ thuật).
   * **Cách xử lý:** Bổ sung danh sách từ vựng/thuật ngữ chuyên ngành (`initial_prompt` trong Faster-Whisper gồm: `Python, venv, pip, Pipecat, VAD, barge-in, OpenRouter, Faster-Whisper, Piper, pytest, ruff`) và thêm lớp chuẩn hóa/sửa lỗi chính tả từ khóa trước khi gọi công cụ Retrieval.

2. **Lỗi nhận diện sai mã số và từ đồng âm tiếng Việt–Anh gây mất ngữ cảnh:**
   * **Câu hỏi:** *"Làm thế nào để khắc phục lỗi 401 liên quan đến API key?"* (Câu #7) và *"Làm thế nào để dừng server một cách an toàn?"* (Câu #6).
   * **Kết quả nghe/nói thực tế:** STT nghe mã lỗi `401` thành *"lỗi 4.1"* và từ `server` thành *"xe vờ"*, khiến bot từ chối vì không có thông tin về *"lỗi 4.1"* hay *"dừng xe vờ"*.
   * **Nguyên nhân:** **STT** kết hợp với **Prompt/Retrieval** (LLM tin tưởng tuyệt đối vào transcript đầu vào mà không suy luận ngược các biến thể đồng âm phổ biến).
   * **Cách xử lý:** Bổ sung quy tắc ánh xạ đồng âm trong bước tiền xử lý truy vấn (ví dụ: `"xe vờ"` $\rightarrow$ `"server"`, `"4.1"` $\rightarrow$ `"401"`, `"lock transcript"` $\rightarrow$ `"log transcript"`) hoặc cập nhật system prompt hướng dẫn LLM tự hiệu chỉnh các lỗi phiên âm đồng âm thường gặp trước khi tra cứu.

3. **Lỗi STT phiên âm sai toàn bộ cụm từ khiến bot hỏi lại thay vì trả lời trực tiếp:**
   * **Câu hỏi:** *"Làm thế nào để khởi động server Pipecat?"* (Câu #4).
   * **Kết quả nghe/nói thực tế:** STT ghi nhận thành *"làm thế nào để cơ động cê vò phát cách"*. Bot kích hoạt đúng chính sách an toàn và hỏi lại: *"Bạn có thể nói rõ hơn về 'cơ động cê vò phát cách' để mình hỗ trợ chính xác hơn được không?"*, làm tăng thêm 1 lượt hội thoại và độ trễ.
   * **Nguyên nhân:** **STT** suy giảm độ chính xác khi người dùng phát âm nhanh cụm từ tiếng Anh không có dấu thanh (*"khởi động server Pipecat"*).
   * **Cách xử lý:** Tối ưu cấu hình `initial_prompt` của Whisper để neo ngữ cảnh dự án Voice Agent/Pipecat, đồng thời khuyến nghị người dùng cấu hình micro/giảm tạp âm nền để cải thiện tỷ lệ nhận diện từ khóa ngay từ lượt đầu tiên.
