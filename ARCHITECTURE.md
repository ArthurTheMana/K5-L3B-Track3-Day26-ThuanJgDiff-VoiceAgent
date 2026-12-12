# Voice Agent Architecture Record

Team cập nhật tài liệu này cùng source. Ghi quyết định kiểm chứng được (số liệu, file, lệnh),
không ghi API key. `voice-agent submission-check` fail nếu còn chữ `TODO`.

> 👀 Xem bài mẫu đã điền đầy đủ, có sơ đồ và biểu đồ: [`ARCHITECTURE.example.md`](docs/examples/ARCHITECTURE.example.md)

## 1. System overview

AI Technical Support Assistant answers Vietnamese technical questions about Voice Agent setup, providers, troubleshooting and evaluation for lab users. The scope is the 15 entries in knowledge/faq.md.

```mermaid
flowchart TD
    M[Microphone] --> W[SmallWebRTC input]
    W --> V[Silero VAD and turn-taking]
    V --> S[Faster Whisper small - local CPU]
    S --> U[User context aggregator]
    U --> L[GPT-4.1-mini via OpenRouter]
    L <-->|search_knowledge| K[Local FAQ retrieval]
    L --> T[Piper Vietnamese - local CPU]
    T --> O[WebRTC output and speaker]
    O --> A[Assistant context aggregator]
    U -.-> J[Local transcript JSONL]
    A -.-> J
```

Diagram is logical; VAD is configured on the user aggregator in bot.py. The audio providers are constructed in services.py and local_audio.py.

## 2. Current configuration (before CP4)

| Component | Provider / model | Parameters | Reason |
|---|---|---|---|
| STT | Faster Whisper small | CPU int8, four threads, beam 1, Vietnamese, 16 kHz float32 | Avoid separate cloud audio key; bypass incompatible PyAV file decoder with SoundFile and NumPy |
| LLM | OpenRouter via OpenAI-compatible adapter | openai/gpt-4.1-mini, temperature 0.3, max tokens 150 | Existing authorized text API and tool calling |
| TTS | Piper vi_VN-vais1000-medium | local CPU, speed 1.0 | Offline speech synthesis, no audio API key |
| VAD | Silero | stop 0.5s, confidence 0.7, interruption enabled | Initial configuration, not yet selected by CP4 |
| KB | knowledge/faq.md (15 entries) | top K 3, minimum score 0.2 | Local keyword/IDF retrieval with Vietnamese normalization |

## 3. Grounding and safety

prompts.py requires Vietnamese short spoken answers, search_knowledge before knowledge answers, and use of retrieved material only. tools.py returns found=false with no hits when no relevant entry passes the threshold; prompt asks for a polite refusal and alternative topic. This is prompt-based grounding, not a guarantee against hallucination. For ambiguous input, prompt asks for clarification. TranscriptLogger records text, timestamp, session and optional metadata locally, not audio or API key; redact personal information before sharing. LLM receives textual context and tool results over OpenRouter; audio inference is local.

## 4. Thí nghiệm tuning

Đo latency = từ lúc ngừng nói đến lúc nghe tiếng đầu tiên của bot (bấm giờ hoặc đọc TTFB
trong log). Mỗi cấu hình hỏi cùng ≥ 5 câu.

| # | Thay đổi so với baseline | Latency TB (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | Baseline (`.env.example`) | TODO | TODO | TODO | TODO |
| 1 | TODO | TODO | TODO | TODO | TODO |
| 2 | TODO | TODO | TODO | TODO | TODO |
| 3 | TODO | TODO | TODO | TODO | TODO |

Kết luận cấu hình chốt và trade-off: TODO

## 5. Failure policy

| Situation | Expected / implemented behavior | Evidence |
|---|---|---|
| Out of scope | Prompt-guided refusal | Offline 3/3 no-hit; live refusal observed for unrecognized topic, full voice evaluation pending |
| STT misrecognition | Prompt asks for clarification when ambiguous | Misrecognition observed; clarification not systematically tested |
| Interruption | Enabled via configuration | Demo and verification pending |
| Provider 401/429/timeout | Inspect errors, stop/reconfigure or retry as appropriate | 401 observed with mismatched key; OpenRouter authentication passed after local audio integration; 429/timeout not tested |
| Long silence | VAD/turn-taking; no custom idle policy implemented | Not tested |

## 6. Reproducibility and known results

Windows, Python 3.13.17, Pipecat 1.18.0, Faster Whisper 1.2.1, Piper 1.9.1, CPU inference. See docs/LOCAL_SETUP.md for installation. CP4 tester records actual hardware and network conditions separately.

Observed on Huy's machine: 55 tests passed in 6.56s after P2, Ruff passed, OpenRouter authentication passed, retrieval 18/18 (15 in scope + 3 out of scope). Live microphone-to-speaker conversation observed, with imperfect transcription and synthetic voice quality. Standalone Piper synthesis 1.629s; standalone Whisper smoke run 27.103s using beam 5 on synthesized audio with poor recognition; these are not CP4 end-to-end measurements. CP1 five-question baseline evidence and CP4/CP5 measurements remain pending.
