from __future__ import annotations

import json
import subprocess
from pathlib import Path

import numpy as np


class MediaError(RuntimeError):
    """Raised when media probing or decoding fails."""


def probe_duration(path: Path, *, audio_only: bool = False) -> float:
    """Return the media duration.

    With ``audio_only``, return the duration of the first audio stream, falling
    back to the container duration only when the stream does not report one.
    Otherwise return the container duration, which covers the longest stream.
    The file must contain an audio stream in either case.
    """
    command = [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "a:0",
        "-show_entries",
        "stream=duration:format=duration",
        "-of",
        "json",
        str(path),
    ]
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            check=False,
            text=True,
        )
    except FileNotFoundError as error:
        raise MediaError("ffprobe is required but was not found on PATH") from error

    if completed.returncode != 0:
        raise MediaError(completed.stderr.strip() or f"ffprobe failed for {path}")

    payload = json.loads(completed.stdout)
    streams = payload.get("streams", [])
    if not streams:
        raise MediaError(f"No audio stream found in {path}")
    container_duration = payload.get("format", {}).get("duration")
    duration_text = (streams[0].get("duration") or container_duration) if audio_only else container_duration
    if duration_text is None:
        raise MediaError(f"Could not determine duration for {path}")

    duration = float(duration_text)
    if duration <= 0:
        raise MediaError(f"Media duration must be positive for {path}")
    return duration


def extract_audio_segment(path: Path, start: float, duration: float, sample_rate: int) -> np.ndarray:
    if duration <= 0:
        return np.zeros(0, dtype=np.float32)

    command = [
        "ffmpeg",
        "-nostdin",
        "-hide_banner",
        "-loglevel",
        "error",
        "-ss",
        f"{max(start, 0.0):.6f}",
        "-t",
        f"{duration:.6f}",
        "-i",
        str(path),
        "-vn",
        "-sn",
        "-dn",
        "-ac",
        "1",
        "-ar",
        str(sample_rate),
        "-f",
        "f32le",
        "-acodec",
        "pcm_f32le",
        "pipe:1",
    ]
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            check=False,
        )
    except FileNotFoundError as error:
        raise MediaError("ffmpeg is required but was not found on PATH") from error

    if completed.returncode != 0:
        stderr = completed.stderr.decode("utf-8", errors="replace").strip()
        raise MediaError(stderr or f"ffmpeg failed for {path}")

    audio = np.frombuffer(completed.stdout, dtype=np.float32)
    if audio.size == 0:
        raise MediaError(f"No audio samples were decoded from {path}")
    return audio.copy()
