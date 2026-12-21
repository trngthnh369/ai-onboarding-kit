#!/usr/bin/env python3
"""
Generate Vietnamese neural TTS voiceovers (edge-tts) following a clear
Pain Point -> Root Cause -> Solution -> Concrete Value -> Goal -> CTA arc,
with single-pass English-to-Vietnamese phonetic transliteration (Vietsub TTS)
and 1.5x brisk pacing.
"""

from __future__ import annotations

import asyncio
import json
import math
import re
import struct
import subprocess
import wave
from pathlib import Path
from typing import List, Tuple

import edge_tts

PROJECT_ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = PROJECT_ROOT / "public" / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
MANIFEST_TS = PROJECT_ROOT / "src" / "audioManifest.ts"
SCRIPT_PREVIEW_JSON = AUDIO_DIR / "tts-script-preview.json"

FFPROBE = PROJECT_ROOT / "node_modules" / "@remotion" / "compositor-linux-x64-gnu" / "ffprobe"
VOICE = "vi-VN-NamMinhNeural"
RATE = "+50%"  # Brisk 1.5x pacing (~46-48s total)
FPS = 30
TRANSITION_FRAMES = 10

# Bản đồ phiên âm tiếng Anh -> tiếng Việt chuẩn cho giọng đọc vi-VN Neural TTS
# (case_sensitive=True cho từ viết tắt như "AI" để KHÔNG nhầm với đại từ tiếng Việt "ai"!)
VI_TTS_PHONETIC_MAP: List[Tuple[str, str, bool]] = [
    ("AI App", "ây ai áp", True),
    ("copy-paste", "cóp pi pết", False),
    ("Antigravity", "en ti gờ ra vi ti", False),
    ("ChatGPT", "chát gi pi ti", False),
    ("Chatbot", "chát bót", False),
    ("Claude", "cờ lót", False),
    ("onboard", "on bo", False),
    ("Excel", "ích xeo", False),
    ("email", "i meo", False),
    ("slide", "sờ lai", False),
    ("chat", "chát", False),
    ("AI", "ây ai", True),
]

SCENES: List[Tuple[str, str]] = [
    (
        "hook",
        "Mỗi tuần, đội ngũ của bạn đang mất bao nhiêu giờ cho những việc lặp lại? Gom báo cáo Excel, viết biên bản họp, trả lời email… làm hoàn toàn bằng tay.",
    ),
    (
        "bigPicture",
        "Muốn áp dụng AI, nhưng học qua slide thì dài và nhanh quên. Còn dùng Chatbot thì phải copy-paste thủ công, mở chat mới lại phải dạy lại từ đầu.",
    ),
    (
        "magicDemo",
        "Giải pháp của chúng tôi: đừng học AI qua slide. Hãy nói chuyện trực tiếp với chính AI. Chỉ sau một câu lệnh, AI vừa kèm cặp một một, vừa tự cài đặt trợ lý riêng theo đúng công việc của bạn.",
    ),
    (
        "journey",
        "Cụ thể, trợ lý AI giúp bạn làm gì? Tự gom ghi chú thành biên bản họp, phân tích bảng doanh số, soạn email chuẩn và đóng gói việc lặp lại — giảm tới bảy mươi phần trăm thời gian làm tay.",
    ),
    (
        "crossAde",
        "Mục tiêu rất rõ ràng: chỉ sau bốn mươi phút, ai cũng có trợ lý AI làm việc thật trên Antigravity, Claude hay ChatGPT — kèm đèn giao thông bảo mật giữ an toàn tuyệt đối cho dữ liệu công ty.",
    ),
    (
        "outro",
        "Chấm dứt làm việc thủ công ngay hôm nay. Chỉ cần mở AI App và nhắn: Bắt đầu onboard cho tôi!",
    ),
]


def phoneticize_for_vi_tts(text: str) -> str:
    """Single-pass phonetic replacement respecting case-sensitivity for acronyms like 'AI'."""
    ordered = sorted(VI_TTS_PHONETIC_MAP, key=lambda x: -len(x[0]))
    exact_map = {eng: vi for eng, vi, cs in ordered if cs}
    lower_map = {eng.lower(): vi for eng, vi, cs in ordered if not cs}

    pattern = re.compile(
        r"(?<!\w)(" + "|".join(re.escape(eng) for eng, _, _ in ordered) + r")(?!\w)",
        re.IGNORECASE,
    )

    def _repl(match: re.Match[str]) -> str:
        token = match.group(0)
        if token in exact_map:
            return exact_map[token]
        if token.lower() in lower_map:
            return lower_map[token.lower()]
        return token

    return pattern.sub(_repl, text)


def probe_duration_seconds(path: Path) -> float:
    out = subprocess.check_output(
        [
            str(FFPROBE),
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def generate_ambient_pad(out_wav: Path, duration_sec: float, sample_rate: int = 44100) -> None:
    """Create a bright, upbeat 112 BPM modern corporate-tech electronic BGM (royalty-free)."""
    total_samples = int(duration_sec * sample_rate)
    bpm = 112.0
    beat_sec = 60.0 / bpm
    step_sec = beat_sec / 4.0  # 16th-note grid

    # Uplifting corporate-tech progression: Cmaj9 -> G6 -> Am9 -> Fmaj9
    chords = [
        [261.63, 329.63, 392.00, 493.88, 587.33],  # Cmaj9
        [196.00, 293.66, 329.63, 392.00, 493.88],  # G6
        [220.00, 261.63, 329.63, 392.00, 493.88],  # Am9
        [174.61, 261.63, 329.63, 440.00, 523.25],  # Fmaj9
    ]
    bass_roots = [130.81, 98.00, 110.00, 87.31]
    arp_pattern = [0, 2, 3, 4, 2, 3, 1, 4]  # sparkling 8th-note synth pluck
    chord_beats = 8.0  # 2 bars per chord

    # Deterministic LCG for crisp hi-hat noise without random import overhead
    noise_seed = 1234567

    frames = bytearray()
    for i in range(total_samples):
        t = i / sample_rate
        beat_pos = t / beat_sec
        chord_idx = int(beat_pos // chord_beats) % len(chords)
        chord = chords[chord_idx]
        bass_f = bass_roots[chord_idx]

        # 1. Warm lush pad (slightly sidechained on every quarter beat)
        beat_frac = beat_pos % 1.0
        sidechain = 0.55 + 0.45 * min(1.0, beat_frac / 0.35)
        pad = 0.0
        for f in chord[:4]:
            pad += math.sin(2 * math.pi * f * t) + 0.18 * math.sin(2 * math.pi * f * 2 * t)
        pad = (pad / 5.0) * 0.24 * sidechain

        # 2. Plucked synth arpeggio (every 8th note)
        eighth_idx = int(beat_pos * 2.0)
        eighth_frac = (beat_pos * 2.0) % 1.0
        arp_f = chord[arp_pattern[eighth_idx % len(arp_pattern)]] * 2.0
        arp_env = math.exp(-eighth_frac * 6.5)
        arp = (
            0.75 * math.sin(2 * math.pi * arp_f * t)
            + 0.25 * math.sin(2 * math.pi * arp_f * 2 * t)
        ) * arp_env * 0.17

        # 3. Warm rhythmic bassline (punchy on beats 1, 2.5, 3)
        bar_step = int((t / step_sec) % 16)
        step_frac = (t / step_sec) % 1.0
        bass_hits = {0, 6, 8, 14}
        bass = 0.0
        if bar_step in bass_hits:
            b_env = math.exp(-step_frac * 2.6)
            bass = (
                math.sin(2 * math.pi * bass_f * t)
                + 0.35 * math.sin(2 * math.pi * bass_f * 2 * t)
            ) * b_env * 0.28

        # 4. Soft electronic kick on beats 1 & 3 (steps 0, 8) and light ghost on 4 & 12
        kick = 0.0
        if bar_step in (0, 8):
            k_t = step_frac * step_sec
            k_freq = 48.0 + 95.0 * math.exp(-k_t * 36.0)
            k_env = math.exp(-k_t * 18.0)
            kick = math.sin(2 * math.pi * k_freq * k_t) * k_env * 0.34

        # 5. Crisp soft hi-hat on off-beats (steps 2, 6, 10, 14)
        hat = 0.0
        if bar_step in (2, 6, 10, 14):
            noise_seed = (1103515245 * noise_seed + 12345) & 0x7FFFFFFF
            white = (noise_seed / 0x3FFFFFFF) - 1.0
            h_env = math.exp(-step_frac * 14.0)
            hat = white * h_env * 0.08

        # Overall smooth fade-in / fade-out
        env = 1.0
        if t < 0.6:
            env = t / 0.6
        elif t > duration_sec - 1.5:
            env = max(0.0, (duration_sec - t) / 1.5)

        mixed = (pad + arp + bass + kick + hat) * env * 0.85
        sample = int(max(-1.0, min(1.0, mixed)) * 32767)
        frames.extend(struct.pack("<h", sample))

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(bytes(frames))


async def main() -> None:
    durations_frames = {}
    audio_files = {}
    preview_records = []

    for key, raw_text in SCENES:
        tts_text = phoneticize_for_vi_tts(raw_text)
        out_mp3 = AUDIO_DIR / f"{key}.mp3"
        communicate = edge_tts.Communicate(tts_text, voice=VOICE, rate=RATE)
        await communicate.save(str(out_mp3))
        sec = probe_duration_seconds(out_mp3)
        frames = math.ceil((sec + 0.55) * FPS)
        durations_frames[key] = frames
        audio_files[key] = f"audio/{key}.mp3"
        preview_records.append(
            {
                "scene": key,
                "original": raw_text,
                "vi_tts_phonetic": tts_text,
                "audio_seconds": round(sec, 2),
                "scene_frames": frames,
            }
        )
        print(f"[TTS] {key:12s} ({sec:4.2f}s -> {frames:3d}f): {tts_text}")

    total_frames = sum(durations_frames.values()) - (len(SCENES) - 1) * TRANSITION_FRAMES
    total_sec = total_frames / FPS
    print(f"\n[TOTAL] {total_frames} frames = {total_sec:.2f}s @ {FPS}fps")

    SCRIPT_PREVIEW_JSON.write_text(
        json.dumps(preview_records, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    bgm_wav = AUDIO_DIR / "bgm.wav"
    generate_ambient_pad(bgm_wav, total_sec + 1.0)

    ts_content = (
        "// Auto-generated by scripts/generate_audio.py\n"
        f"export const TRANSITION_FRAMES = {TRANSITION_FRAMES};\n\n"
        "export const SPEED_MULTIPLIER = 1.5;\n\n"
        f"export const SCENE_DURATIONS = {json.dumps(durations_frames, indent=2)} as const;\n\n"
        f"export const SCENE_AUDIO = {json.dumps(audio_files, indent=2)} as const;\n\n"
        f"export const TOTAL_DURATION_FRAMES = {total_frames};\n"
    )
    MANIFEST_TS.write_text(ts_content, encoding="utf-8")
    print(f"[OK] Wrote {MANIFEST_TS.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    asyncio.run(main())
