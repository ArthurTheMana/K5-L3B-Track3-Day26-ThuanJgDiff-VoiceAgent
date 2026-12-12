# Local audio setup — Windows

Domain: AI Technical Support Assistant. Audio inference runs locally; text and tool results are sent to OpenRouter. Do not send private conversations or secrets. Each member uses their own authorized API key.

```powershell
py -3.13 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
$env:PYTHONUTF8 = "1"
python -m pip install -e ".[dev,local]"
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
$ttsDir = Join-Path $env:LOCALAPPDATA "Day26VoiceAgent\models\piper"
New-Item -ItemType Directory -Force -Path $ttsDir | Out-Null
python -m piper_tts.download_voices --data-dir "$ttsDir" vi_VN-vais1000-medium
python -c "from faster_whisper import WhisperModel; WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)"
code .env
```

Set `OPENAI_API_KEY` to your own OpenRouter key; use the following settings (leave other variables intact):

```ini
AGENT_NAME=AI Technical Support Assistant
AGENT_LANGUAGE=vi
LLM_PROVIDER=openai
LLM_MODEL=openai/gpt-4.1-mini
LLM_BASE_URL=https://openrouter.ai/api/v1
LLM_MAX_TOKENS=300
STT_PROVIDER=faster_whisper
STT_MODEL=small
TTS_PROVIDER=piper
TTS_MODEL=vi_VN-vais1000-medium
TTS_VOICE=vi_VN-vais1000-medium
TTS_SPEED=1.0
VAD_STOP_SECS=0.6
VAD_CONFIDENCE=0.7
ALLOW_INTERRUPTIONS=true
```

```powershell
python -m pip check
python -m ruff check .
python -m pytest -q
voice-agent eval
voice-agent check --online
voice-agent run
```

Open http://localhost:7860/client, connect, enable microphone. Use headphones. If port 7860 is occupied, inspect `Get-NetTCPConnection -LocalPort 7860 -State Listen` and close the previous agent only after identifying it. Disconnect and stop server before changing configuration.
