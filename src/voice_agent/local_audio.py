"""Local audio providers; no cloud credentials required."""
from __future__ import annotations

import asyncio
import io
import os
from pathlib import Path

import numpy as np
import soundfile as sf


def decode_segment(audio: bytes) -> np.ndarray:
    samples, rate = sf.read(io.BytesIO(audio), dtype="float32")
    if samples.ndim > 1:
        samples = samples.mean(axis=1)
    if rate != 16000 and len(samples):
        samples = np.interp(
            np.arange(round(len(samples) * 16000 / rate)) / 16000,
            np.arange(len(samples)) / rate,
            samples,
        )
    return np.ascontiguousarray(samples, dtype=np.float32)


def build_local_stt(cfg):
    from faster_whisper import WhisperModel
    from pipecat.frames.frames import TranscriptionFrame
    from pipecat.services.stt_service import SegmentedSTTService
    from pipecat.transcriptions.language import Language
    from pipecat.utils.time import time_now_iso8601

    class LocalWhisperSTTService(SegmentedSTTService):
        def __init__(self):
            super().__init__(sample_rate=16000)
            self.model = WhisperModel(
                cfg.model_for("stt"), device="cpu", compute_type="int8", cpu_threads=4
            )

        def recognize(self, audio):
            samples = decode_segment(audio)
            if not len(samples):
                return ""
            segments, _ = self.model.transcribe(
                samples, language=cfg.language, beam_size=1,
                condition_on_previous_text=False,
            )
            return " ".join(s.text.strip() for s in segments).strip()

        async def run_stt(self, audio):
            await self.start_processing_metrics()
            try:
                text = await asyncio.to_thread(self.recognize, audio)
                if text:
                    yield TranscriptionFrame(
                        text, self._user_id, time_now_iso8601(),
                        language=Language(cfg.language), finalized=True,
                    )
            finally:
                await self.stop_processing_metrics()

    return LocalWhisperSTTService()


def build_local_tts(cfg):
    from pipecat.frames.frames import TTSAudioRawFrame
    from pipecat.services.tts_service import TTSService
    from piper_tts import PiperVoice
    from piper_tts.config import SynthesisConfig

    class LocalPiperTTSService(TTSService):
        def __init__(self):
            root = Path(os.environ.get("LOCALAPPDATA", str(Path.home())))
            path = root / "Day26VoiceAgent" / "models" / "piper"
            model = path / (cfg.model_for("tts") + ".onnx")
            self.voice = PiperVoice.load(str(model))
            super().__init__(sample_rate=self.voice.config.sample_rate,
                             push_start_frame=True, push_stop_frames=True)

        def synthesize(self, text):
            return list(self.voice.synthesize(
                text, syn_config=SynthesisConfig(length_scale=1 / cfg.tts_speed)
            ))

        async def run_tts(self, text, context_id):
            await self.start_ttfb_metrics()
            await self.start_processing_metrics()
            try:
                chunks = await asyncio.to_thread(self.synthesize, text)
                await self.stop_ttfb_metrics()
                for chunk in chunks:
                    yield TTSAudioRawFrame(
                        chunk.audio_int16_bytes, chunk.sample_rate, 1, context_id=context_id
                    )
            finally:
                await self.stop_processing_metrics()

    return LocalPiperTTSService()
