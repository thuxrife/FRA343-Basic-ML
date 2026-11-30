"""Locally transcribe FRA343 lecture recordings using faster-whisper on GPU."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path


def register_nvidia_dlls() -> None:
    """Register pip-installed NVIDIA CUDA DLL directories on Windows."""
    if sys.platform != "win32":
        return
    site_packages = Path(sys.prefix) / "Lib" / "site-packages" / "nvidia"
    if not site_packages.exists():
        return
    dll_dirs = []
    for bin_dir in site_packages.glob("*/bin"):
        if bin_dir.is_dir():
            os.add_dll_directory(str(bin_dir))
            dll_dirs.append(str(bin_dir))
    if dll_dirs:
        os.environ["PATH"] = os.pathsep.join(dll_dirs) + os.pathsep + os.environ.get("PATH", "")


def fmt_ts(seconds: float) -> str:
    total = int(round(seconds))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


INITIAL_PROMPT = (
    "FRA343 Basic Machine Learning lecture in Thai and English. "
    "Topics: Population parameter, Sample statistics, Random Variable, Discrete Distribution, "
    "Continuous Distribution, Probability Density Function, Bernoulli, Normal Distribution, "
    "Expectation, Variance, Standard Deviation, Covariance, Correlation, i.i.d., Sample Mean, "
    "Standard Error, Central Limit Theorem, Data Matrix, Quantitative, Qualitative, Nominal, "
    "Ordinal, Interval, Ratio, One-Hot Encoding, Normalization, Standardization, Data Cleaning, "
    "Missing Value, Duplicate Data, Descriptive Statistics, Mean, Median, Mode, Skewness, "
    "Kurtosis, Heatmap, ANOVA, Chi-square Test, Histogram, Boxplot, Ridgeline, Scatterplot, "
    "Deceptive Statistics, Anscombe's Quartet."
)


def load_model(model_name: str, device: str, compute_type: str):
    from faster_whisper import WhisperModel

    try:
        print(f"Loading faster-whisper '{model_name}' on {device} ({compute_type})...", flush=True)
        return WhisperModel(model_name, device=device, compute_type=compute_type), device, compute_type
    except Exception as exc:
        if device == "cuda":
            print(f"CUDA load failed ({exc}); falling back to CPU int8...", flush=True)
            return WhisperModel(model_name, device="cpu", compute_type="int8"), "cpu", "int8"
        raise


def decode_audio_16k(video_path: Path, sampling_rate: int = 16000):
    """Decode video audio track to 16 kHz mono float32 numpy array (PyAV 19+ compatible)."""
    import av
    import numpy as np

    resampler = av.audio.resampler.AudioResampler(
        format="fltp", layout="mono", rate=sampling_rate
    )
    chunks = []
    with av.open(str(video_path), mode="r") as container:
        audio_stream = next((s for s in container.streams if s.type == "audio"), None)
        if audio_stream is None:
            raise RuntimeError(f"No audio stream found in {video_path}")
        for frame in container.decode(audio_stream):
            for resampled in resampler.resample(frame):
                arr = resampled.to_ndarray()
                chunks.append(arr[0] if arr.ndim > 1 else arr)
        for resampled in resampler.resample(None):
            arr = resampled.to_ndarray()
            chunks.append(arr[0] if arr.ndim > 1 else arr)

    if not chunks:
        return np.zeros(0, dtype=np.float32)
    return np.concatenate(chunks).astype(np.float32, copy=False)


def transcribe_file(model, video_path: Path, out_stem: Path, language: str | None) -> None:
    t0 = time.time()
    print(f"\n=== Transcribing: {video_path.name} ===", flush=True)
    audio = decode_audio_16k(video_path)
    print(f"Decoded audio: {fmt_ts(len(audio) / 16000)} ({len(audio) / 16000:.1f}s) in {time.time()-t0:.1f}s", flush=True)
    segments_iter, info = model.transcribe(
        audio,
        language=language,
        beam_size=5,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": 500},
        condition_on_previous_text=False,
        initial_prompt=INITIAL_PROMPT,
    )
    print(
        f"Detected language: {info.language} (p={info.language_probability:.2f}), "
        f"duration: {fmt_ts(info.duration)} ({info.duration:.1f}s)",
        flush=True,
    )

    records = []
    txt_lines = [
        f"# Transcript: {video_path.name}",
        f"# Duration: {fmt_ts(info.duration)} | Language: {info.language} (p={info.language_probability:.2f})",
        "",
    ]

    for idx, seg in enumerate(segments_iter, start=1):
        text = seg.text.strip()
        if not text:
            continue
        rec = {
            "id": idx,
            "start": round(seg.start, 2),
            "end": round(seg.end, 2),
            "start_ts": fmt_ts(seg.start),
            "end_ts": fmt_ts(seg.end),
            "text": text,
        }
        records.append(rec)
        txt_lines.append(f"[{rec['start_ts']} - {rec['end_ts']}] {text}")
        if idx % 50 == 0:
            pct = (seg.end / info.duration * 100.0) if info.duration else 0.0
            print(f"  [{pct:5.1f}%] {rec['end_ts']} ({idx} segments, {time.time()-t0:.0f}s elapsed)", flush=True)

    out_stem.parent.mkdir(parents=True, exist_ok=True)
    json_path = out_stem.with_suffix(".json")
    txt_path = out_stem.with_suffix(".txt")

    payload = {
        "source": video_path.name,
        "duration_sec": round(info.duration, 2),
        "duration_ts": fmt_ts(info.duration),
        "language": info.language,
        "language_probability": round(info.language_probability, 4),
        "segment_count": len(records),
        "segments": records,
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    txt_path.write_text("\n".join(txt_lines) + "\n", encoding="utf-8")
    print(
        f"Saved {len(records)} segments in {time.time()-t0:.1f}s -> {txt_path.name} & {json_path.name}",
        flush=True,
    )


def main() -> None:
    register_nvidia_dlls()

    parser = argparse.ArgumentParser(description="Transcribe FRA343 lecture MP4 videos.")
    parser.add_argument("--video-dir", type=Path, default=Path("class-video"))
    parser.add_argument("--out", type=Path, default=Path("extracted"))
    parser.add_argument("--model", default="large-v3-turbo")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--compute-type", default="float16")
    parser.add_argument("--language", default="th", help="Language code (default: th; use 'auto' for auto-detect)")
    parser.add_argument("--skip-existing", action="store_true")
    args = parser.parse_args()

    videos = sorted(args.video_dir.glob("*.mp4"))
    if not videos:
        print(f"No .mp4 files found in {args.video_dir}", file=sys.stderr)
        sys.exit(1)

    lang = None if args.language == "auto" else args.language
    model, used_dev, used_ct = load_model(args.model, args.device, args.compute_type)
    print(f"Active backend: {used_dev} / {used_ct}", flush=True)

    for i, vp in enumerate(videos, start=1):
        out_stem = args.out / f"transcript_{i:02d}"
        if args.skip_existing and out_stem.with_suffix(".txt").exists():
            print(f"Skipping existing {out_stem.with_suffix('.txt')}")
            continue
        transcribe_file(model, vp, out_stem, lang)


if __name__ == "__main__":
    main()
