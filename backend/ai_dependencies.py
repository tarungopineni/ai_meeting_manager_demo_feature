"""Load the optional meeting AI stack only when explicitly requested."""

import os
import shutil


class AIUnavailable(RuntimeError):
    """Live AI processing is unavailable in this environment."""


def whisper_module():
    try:
        import whisper
    except (ImportError, OSError) as exc:
        raise AIUnavailable(
            "Transcription dependencies are unavailable. Install requirements-ai.txt."
        ) from exc
    if shutil.which("ffmpeg") is None:
        raise AIUnavailable("Transcription requires the FFmpeg executable on PATH.")
    return whisper


def openai_client():
    try:
        from openai import OpenAI
    except (ImportError, OSError) as exc:
        raise AIUnavailable(
            "AI summary dependencies are unavailable. Install requirements-ai.txt."
        ) from exc
    key = os.getenv("OPENROUTER_API_KEY")
    if not key:
        raise AIUnavailable("Configure OPENROUTER_API_KEY to enable AI summaries.")
    return OpenAI(api_key=key, base_url="https://openrouter.ai/api/v1")
