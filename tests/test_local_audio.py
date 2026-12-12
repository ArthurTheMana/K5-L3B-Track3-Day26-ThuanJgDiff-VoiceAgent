import io

import pytest

from voice_agent.config import load_config


def test_local_providers_need_only_llm_key(base_env):
    cfg = load_config({**base_env, "STT_PROVIDER": "faster_whisper", "TTS_PROVIDER": "piper"})
    cfg.validate()
    assert cfg.required_providers() == {"openai"}
    assert "OPENAI_API_KEY" in cfg.summary()


def test_decode_segment():
    np = pytest.importorskip("numpy")
    sf = pytest.importorskip("soundfile")
    from voice_agent.local_audio import decode_segment

    buffer = io.BytesIO()
    sf.write(buffer, np.zeros(22050, dtype=np.float32), 22050, format="WAV")
    result = decode_segment(buffer.getvalue())
    assert result.shape == (16000,)
    assert result.dtype == np.float32
