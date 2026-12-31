#!/usr/bin/env python3
"""Generate PT-BR narration for the Google Artemis vertical video clone.

Uses edge-tts (pt-BR-AntonioNeural, +10% rate, WordBoundary events) to synthesize
all 10 scenes, converts to 48kHz stereo PCM WAV, concatenates with 0.22s inter-scene
gaps and 0.6s tail padding, and writes exact measured timings + uppercase didactic
caption chunks to src/timings.json.
"""

from __future__ import annotations

import asyncio
import json
import math
import re
import struct
import subprocess
import sys
import tempfile
import unicodedata
import wave
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "public" / "audio"
BOUNDARIES_CACHE = AUDIO_DIR / "boundaries.json"
TIMINGS_PATH = ROOT / "src" / "timings.json"

VOICE = "pt-BR-AntonioNeural"
RATE = "+22%"
PITCH = "+0Hz"
SAMPLE_RATE = 48000
CHANNELS = 2
SAMPLE_WIDTH = 2  # pcm_s16le
FPS = 30
GAP_SEC = 0.16
LEAD_PAD_SEC = 0.05
TRAIL_PAD_SEC = 0.08
TAIL_PAD_SEC = 0.60
TRIM_THRESHOLD_DB = -45.0

# Phonetic substitutions applied ONLY to the TTS text sent to edge-tts.
# Display text and captions always preserve the original spelling.
TTS_PHONETICS: list[tuple[str, str]] = [
    (r"\bArtemis\b", "Ártemis"),
    (r"\bGitHub\b", "Guit-râb"),
]

# Normalized alias forms for aligning WordBoundary tokens back to display words.
PHONETIC_ALIASES: dict[str, set[str]] = {
    "github": {"github", "guitrab", "guithab"},
    "artemis": {"artemis"},
}


def to_tts_text(text: str) -> str:
    out = text
    for pattern, replacement in TTS_PHONETICS:
        out = re.sub(pattern, replacement, out)
    return out

SCENES = [
    {
        "id": "s01",
        "text": "O Google acabou de liberar uma ferramenta gratuita e open-source que deixa você controlar um celular Android usando inteligência artificial.",
    },
    {
        "id": "s02",
        "text": "E ela já ultrapassou 10 mil estrelas no GitHub. O nome dela é Artemis e já está liberada no repositório oficial do Google.",
    },
    {
        "id": "s03",
        "text": "Na prática, você pode conectar essa ferramenta ao Claude Code, Codex ou Cursor e mandar a IA operar o celular por você.",
    },
    {
        "id": "s04",
        "text": "Por exemplo, você pode digitar: abra as configurações do celular, vá até a bateria e me diga quantos por cento restam. E a IA realmente navega pela tela, abre os apps e resolve tudo sozinha.",
    },
    {
        "id": "s05",
        "text": "Só que dá pra ir muito além disso. Por exemplo, você pode pedir: crie um aplicativo, instale no aparelho, faça login com uma conta de teste, valide se tudo funciona e me envie prints das telas. Ela executa esse fluxo inteiro de forma automática.",
    },
    {
        "id": "s06",
        "text": "E o detalhe mais legal é que ela já traz suporte nativo a MCP, então você integra direto com diversos agentes de código.",
    },
    {
        "id": "s07",
        "text": "Ela também conta com dois modos de operação: um mais veloz para tarefas diretas e outro mais completo, que planeja cada passo e confere se deu tudo certo.",
    },
    {
        "id": "s08",
        "text": "De acordo com o próprio Google, ela consegue finalizar mais de 99% das tarefas em um benchmark oficial para Android.",
    },
    {
        "id": "s09",
        "text": "Ou seja, se você cria aplicativos, essa ferramenta economiza horas de trabalho com testes que antes precisavam ser feitos na mão.",
    },
    {
        "id": "s10",
        "text": "Quer testar agora? Comenta 'LINK' aqui embaixo que eu te envio o repositório gratuito no GitHub. E já clica para me seguir e continuar recebendo as melhores ferramentas, prompts e skills de inteligência artificial todos os dias.",
    },
]


def normalize_token(text: str) -> str:
    """Lowercase alphanumeric normalization without accents for alignment."""
    nfd = unicodedata.normalize("NFKD", text)
    stripped = "".join(ch for ch in nfd if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", "", stripped.lower())


def clean_display_word(word: str) -> str:
    """Keep crisp caption characters (quotes like 'LINK', %, ?, !, -) and trim .,;:."""
    # Preserve leading/trailing single quote when surrounding a word like 'LINK'
    return word.strip(".,;:")


async def synthesize_scene(scene_id: str, text: str, mp3_path: Path) -> list[dict]:
    """Synthesize a single scene to MP3 and collect WordBoundary events."""
    tts_text = to_tts_text(text)
    communicate = edge_tts.Communicate(
        text=tts_text,
        voice=VOICE,
        rate=RATE,
        pitch=PITCH,
        boundary="WordBoundary",
    )
    boundaries: list[dict] = []
    audio_bytes = bytearray()

    async for chunk in communicate.stream():
        ctype = chunk.get("type")
        if ctype == "audio":
            audio_bytes.extend(chunk["data"])
        elif ctype == "WordBoundary":
            # offset & duration are in 100-nanosecond ticks
            offset_sec = float(chunk["offset"]) / 10_000_000.0
            dur_sec = float(chunk["duration"]) / 10_000_000.0
            word = str(chunk.get("text", "")).strip()
            if word:
                boundaries.append(
                    {
                        "text": word,
                        "start": offset_sec,
                        "end": offset_sec + max(dur_sec, 0.04),
                    }
                )

    if not audio_bytes:
        raise RuntimeError(f"edge_tts returned empty audio for {scene_id}")

    mp3_path.write_bytes(audio_bytes)
    return boundaries


def convert_to_wav_48k_stereo(mp3_path: Path, wav_path: Path) -> None:
    """Decode MP3 to 48kHz 16-bit stereo PCM WAV without shifting timestamps."""
    cmd = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        str(mp3_path),
        "-ar",
        str(SAMPLE_RATE),
        "-ac",
        str(CHANNELS),
        "-c:a",
        "pcm_s16le",
        str(wav_path),
    ]
    subprocess.run(cmd, check=True)


def probe_duration_sec(media_path: Path) -> float:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(media_path),
    ]
    out = subprocess.check_output(cmd, text=True).strip()
    return float(out)


def read_wav_pcm(wav_path: Path) -> tuple[bytes, int]:
    with wave.open(str(wav_path), "rb") as wf:
        if (
            wf.getframerate() != SAMPLE_RATE
            or wf.getnchannels() != CHANNELS
            or wf.getsampwidth() != SAMPLE_WIDTH
        ):
            raise RuntimeError(f"Unexpected WAV format for {wav_path}")
        n_frames = wf.getnframes()
        return wf.readframes(n_frames), n_frames


def detect_silence_bounds(wav_path: Path, dur_sec: float) -> tuple[float, float]:
    """Report leading/trailing silence duration (diagnostic only, no trim)."""
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-i",
        str(wav_path),
        "-af",
        "silencedetect=noise=-45dB:d=0.05",
        "-f",
        "null",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    log = proc.stderr
    lead = 0.0
    trail = 0.0
    starts = [float(m) for m in re.findall(r"silence_start:\s*([0-9.]+)", log)]
    ends = [float(m) for m in re.findall(r"silence_end:\s*([0-9.]+)", log)]
    if starts and starts[0] <= 0.02 and ends:
        lead = ends[0]
    if starts and (len(starts) > len(ends) or (ends and abs(ends[-1] - dur_sec) < 0.05)):
        trail = max(0.0, dur_sec - starts[-1])
    return lead, trail


def align_words_to_boundaries(
    text: str, boundaries: list[dict], scene_dur_sec: float
) -> list[dict]:
    """Align original script tokens to WordBoundary timestamps.

    Falls back to proportional character-length timing when no boundaries exist
    or when an individual token (e.g. '99%' or 'open-source') doesn't match 1:1.
    """
    raw_tokens = text.split()
    if not raw_tokens:
        return []

    if not boundaries:
        return proportional_word_timings(raw_tokens, scene_dur_sec)

    # First pass: greedy fuzzy sequential match on normalized forms
    matched: list[dict | None] = [None] * len(raw_tokens)
    b_idx = 0
    n_b = len(boundaries)

    for t_idx, raw in enumerate(raw_tokens):
        tn = normalize_token(raw)
        if not tn:
            continue

        # Look ahead a small window in boundaries to handle multi-word TTS expansions
        found_start = None
        found_end = None
        best_j = None

        # Exact single match or phonetic alias match
        accepted = PHONETIC_ALIASES.get(tn, {tn})
        for j in range(b_idx, min(n_b, b_idx + 6)):
            bn = normalize_token(boundaries[j]["text"])
            if not bn:
                continue
            if bn in accepted:
                found_start = boundaries[j]["start"]
                found_end = boundaries[j]["end"]
                best_j = j + 1
                break

        # Combined boundary match (e.g. "open-source" -> "open" + "source", "GitHub" -> "Guit" + "râb")
        if found_start is None:
            acc = ""
            max_alias_len = max(len(a) for a in accepted)
            for j in range(b_idx, min(n_b, b_idx + 5)):
                bn = normalize_token(boundaries[j]["text"])
                acc += bn
                if acc in accepted:
                    found_start = boundaries[b_idx]["start"]
                    found_end = boundaries[j]["end"]
                    best_j = j + 1
                    break
                if len(acc) > max_alias_len:
                    break

        # Special numeric/symbol token like "99%" that TTS expands to words ("noventa e nove por cento")
        if found_start is None and any(ch.isdigit() for ch in tn) and t_idx + 1 < len(raw_tokens):
            next_tn = normalize_token(raw_tokens[t_idx + 1])
            for j in range(b_idx + 1, min(n_b, b_idx + 10)):
                if normalize_token(boundaries[j]["text"]) == next_tn:
                    found_start = boundaries[b_idx]["start"]
                    found_end = boundaries[j - 1]["end"]
                    best_j = j
                    break

        if found_start is not None and best_j is not None:
            matched[t_idx] = {
                "raw": raw,
                "start": found_start,
                "end": max(found_end, found_start + 0.04),
            }
            b_idx = best_j

    # Fallback if matching failed severely
    match_ratio = sum(1 for m in matched if m is not None) / len(raw_tokens)
    if match_ratio < 0.5:
        print(
            f"  [warn] Low WordBoundary match ratio ({match_ratio:.2f}); using proportional fallback",
            flush=True,
        )
        return proportional_word_timings(raw_tokens, scene_dur_sec)

    # Interpolate any unmatched tokens smoothly between known neighbors
    results: list[dict] = []
    i = 0
    n = len(raw_tokens)
    while i < n:
        if matched[i] is not None:
            item = matched[i]
            results.append(item)
            i += 1
            continue

        run_start = i
        while i < n and matched[i] is None:
            i += 1
        run_end = i  # exclusive

        t_lo = results[-1]["end"] if results else 0.0
        t_hi = matched[run_end]["start"] if run_end < n and matched[run_end] else scene_dur_sec
        if t_hi <= t_lo:
            t_hi = min(scene_dur_sec, t_lo + 0.15 * (run_end - run_start))

        weights = [max(len(normalize_token(raw_tokens[k])), 2) for k in range(run_start, run_end)]
        total_w = sum(weights)
        cur = t_lo
        for k, w in zip(range(run_start, run_end), weights):
            span = (t_hi - t_lo) * (w / total_w)
            results.append(
                {
                    "raw": raw_tokens[k],
                    "start": cur,
                    "end": cur + max(span, 0.04),
                }
            )
            cur += span

    # Clamp monotonically inside [0, scene_dur_sec]
    prev_end = 0.0
    for item in results:
        s = max(0.0, min(scene_dur_sec, item["start"]))
        e = max(s + 0.04, min(scene_dur_sec, item["end"]))
        if s < prev_end - 0.02:
            s = prev_end
        if e < s:
            e = s
        item["start"] = s
        item["end"] = e
        prev_end = e

    return results


def proportional_word_timings(raw_tokens: list[str], scene_dur_sec: float) -> list[dict]:
    pad_start = min(0.06, scene_dur_sec * 0.02)
    pad_end = min(0.10, scene_dur_sec * 0.04)
    usable = max(0.1, scene_dur_sec - pad_start - pad_end)
    weights = [max(len(normalize_token(tok)), 2) + 0.5 for tok in raw_tokens]
    total_w = sum(weights)
    cur = pad_start
    out = []
    for tok, w in zip(raw_tokens, weights):
        dur = usable * (w / total_w)
        out.append({"raw": tok, "start": cur, "end": cur + dur})
        cur += dur
    return out


def trim_pcm_silence(
    pcm_bytes: bytes,
    threshold_db: float = TRIM_THRESHOLD_DB,
    lead_pad_sec: float = LEAD_PAD_SEC,
    trail_pad_sec: float = TRAIL_PAD_SEC,
) -> tuple[bytes, int, float, float]:
    """Gently trim leading/trailing dead silence below threshold_db.

    Returns (trimmed_pcm_bytes, trimmed_frames, lead_removed_sec, trail_removed_sec).
    """
    frame_bytes = CHANNELS * SAMPLE_WIDTH
    n_frames = len(pcm_bytes) // frame_bytes
    if n_frames == 0:
        return pcm_bytes, 0, 0.0, 0.0

    # Window RMS in 10ms hops for fast, reliable speech boundary detection
    win_frames = max(1, SAMPLE_RATE // 100)  # 480 samples = 10ms
    threshold_amp = 32768.0 * (10.0 ** (threshold_db / 20.0))
    threshold_sq = threshold_amp * threshold_amp

    first_active_frame: int | None = None
    last_active_frame: int | None = None

    num_wins = (n_frames + win_frames - 1) // win_frames
    for w in range(num_wins):
        f_start = w * win_frames
        f_end = min(n_frames, f_start + win_frames)
        chunk = pcm_bytes[f_start * frame_bytes : f_end * frame_bytes]
        samples = struct.unpack(f"<{len(chunk) // 2}h", chunk)
        mean_sq = sum(s * s for s in samples) / max(len(samples), 1)
        if mean_sq >= threshold_sq:
            if first_active_frame is None:
                first_active_frame = f_start
            last_active_frame = f_end

    if first_active_frame is None or last_active_frame is None:
        return pcm_bytes, n_frames, 0.0, 0.0

    lead_pad = int(round(lead_pad_sec * SAMPLE_RATE))
    trail_pad = int(round(trail_pad_sec * SAMPLE_RATE))
    cut_start = max(0, first_active_frame - lead_pad)
    cut_end = min(n_frames, last_active_frame + trail_pad)

    trimmed = pcm_bytes[cut_start * frame_bytes : cut_end * frame_bytes]
    trimmed_frames = cut_end - cut_start
    lead_removed_sec = cut_start / float(SAMPLE_RATE)
    trail_removed_sec = (n_frames - cut_end) / float(SAMPLE_RATE)
    return trimmed, trimmed_frames, lead_removed_sec, trail_removed_sec


def chunk_caption_words(
    words: list[dict],
    scene_id: str,
    scene_offset_sec: float,
    scene_dur_sec: float,
) -> list[dict]:
    """Group aligned words into crisp uppercase chunks (3-5 words or <=28 chars).

    Respects punctuation pauses, keeps compound pairs together (10 MIL, POR CENTO,
    CLAUDE CODE, 'LINK'), avoids orphan 1-word/1-letter chunks and dangling articles.
    """
    if not words:
        return []

    def disp(w: dict) -> str:
        return clean_display_word(w["raw"]).upper()

    def display_len(items: list[dict]) -> int:
        return len(" ".join(disp(w) for w in items))

    def should_keep_pair(prev_raw: str, next_raw: str) -> bool:
        p = clean_display_word(prev_raw).upper()
        n = clean_display_word(next_raw).upper()
        if prev_raw.startswith("'") and not prev_raw.endswith("'"):
            return True
        if p.isdigit() and n in {"MIL", "MILHÃO", "MILHÕES", "REAIS", "HORAS", "DIAS", "PASSOS", "MODOS"}:
            return True
        if (p, n) in {("POR", "CENTO"), ("CLAUDE", "CODE"), ("DOIS", "MODOS"), ("OPEN", "SOURCE")}:
            return True
        return False

    chunks: list[list[dict]] = []
    cur: list[dict] = []

    strong_punct = (".", "?", "!", ":")
    soft_punct = (",", ";")

    for idx, w in enumerate(words):
        raw = w["raw"]
        d = disp(w)

        if cur:
            projected = display_len(cur) + 1 + len(d)
            keep_pair = should_keep_pair(cur[-1]["raw"], raw)
            if not keep_pair and (len(cur) >= 5 or projected > 28):
                chunks.append(cur)
                cur = []

        cur.append(w)

        # Always break on strong sentence endings (. ? ! :) so sentences never bleed together
        if raw.endswith(strong_punct):
            chunks.append(cur)
            cur = []
        elif raw.endswith(soft_punct) and (len(cur) >= 2 or display_len(cur) >= 14):
            chunks.append(cur)
            cur = []
        elif idx < len(words) - 1:
            gap = words[idx + 1]["start"] - w["end"]
            if gap >= 0.28 and len(cur) >= 2 and not should_keep_pair(raw, words[idx + 1]["raw"]):
                chunks.append(cur)
                cur = []

    if cur:
        chunks.append(cur)

    # Do not merge across strong sentence boundaries during orphan rebalancing
    def ends_sentence(chunk: list[dict]) -> bool:
        return bool(chunk) and chunk[-1]["raw"].endswith((".", "?", "!"))

    # Pass 1: rebalance tiny 1-word chunks within the same sentence
    i = 0
    while i < len(chunks):
        c = chunks[i]
        txt = " ".join(disp(w) for w in c)
        is_tiny = len(c) == 1 and (len(txt) <= 6 or not ends_sentence(c))
        if is_tiny and len(chunks) > 1:
            if i > 0 and not ends_sentence(chunks[i - 1]):
                prev = chunks[i - 1]
                if len(prev) + len(c) <= 5 and display_len(prev + c) <= 32:
                    chunks[i - 1] = prev + c
                    chunks.pop(i)
                    continue
                elif len(prev) >= 4:
                    moved = prev.pop()
                    c.insert(0, moved)
                    i += 1
                    continue
            if i + 1 < len(chunks) and not ends_sentence(c):
                nxt = chunks[i + 1]
                if len(c) + len(nxt) <= 5 and display_len(c + nxt) <= 32:
                    chunks[i] = c + nxt
                    chunks.pop(i + 1)
                    continue
                elif len(nxt) >= 4:
                    c.append(nxt.pop(0))
        i += 1

    # Pass 2: avoid dangling articles/prepositions/numbers at the end of a chunk
    dangling_words = {
        "A", "E", "O", "É", "DE", "DA", "DO", "DAS", "DOS", "EM", "NO", "NA",
        "QUE", "COM", "PARA", "PRA", "UM", "UMA", "SE", "POR", "AO", "OS", "AS",
    }
    for i in range(len(chunks) - 1):
        if ends_sentence(chunks[i]) or len(chunks[i]) < 3:
            continue
        last_w = chunks[i][-1]
        next_w = chunks[i + 1][0]
        last_d = disp(last_w)
        if last_d in dangling_words or should_keep_pair(last_w["raw"], next_w["raw"]):
            if display_len([last_w] + chunks[i + 1]) <= 31 and len(chunks[i + 1]) < 5:
                chunks[i + 1].insert(0, chunks[i].pop())

    out: list[dict] = []
    for c in chunks:
        if not c:
            continue
        text_upper = " ".join(disp(w) for w in c)
        text_upper = re.sub(r"\s+", " ", text_upper).strip()
        if not text_upper:
            continue
        start_sec = scene_offset_sec + c[0]["start"]
        end_sec = scene_offset_sec + c[-1]["end"]
        max_end = scene_offset_sec + scene_dur_sec
        end_sec = min(end_sec, max_end)
        if end_sec <= start_sec:
            end_sec = min(max_end, start_sec + 0.25)
        out.append(
            {
                "startSec": round(start_sec, 3),
                "endSec": round(end_sec, 3),
                "text": text_upper,
                "sceneId": scene_id,
            }
        )

    for idx in range(1, len(out)):
        if out[idx]["startSec"] < out[idx - 1]["endSec"]:
            out[idx - 1]["endSec"] = round(out[idx]["startSec"], 3)
        if out[idx - 1]["endSec"] <= out[idx - 1]["startSec"]:
            out[idx - 1]["endSec"] = round(out[idx - 1]["startSec"] + 0.12, 3)

    return out


async def main() -> int:
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    TIMINGS_PATH.parent.mkdir(parents=True, exist_ok=True)

    gap_samples = int(round(GAP_SEC * SAMPLE_RATE))
    tail_samples = int(round(TAIL_PAD_SEC * SAMPLE_RATE))
    silence_gap_bytes = b"\x00" * (gap_samples * CHANNELS * SAMPLE_WIDTH)
    silence_tail_bytes = b"\x00" * (tail_samples * CHANNELS * SAMPLE_WIDTH)

    all_pcm_parts: list[bytes] = []
    all_captions: list[dict] = []
    scene_audio_meta: list[dict] = []
    boundaries_cache: dict[str, list[dict]] = {}
    if BOUNDARIES_CACHE.exists():
        try:
            boundaries_cache = json.loads(BOUNDARIES_CACHE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            boundaries_cache = {}
    cur_samples = 0

    print(f"Processing {len(SCENES)} scenes with {VOICE} (rate={RATE}, pitch={PITCH})...")

    cache_dirty = False
    with tempfile.TemporaryDirectory(prefix="artemis_tts_") as tmpdir:
        tmp = Path(tmpdir)
        for idx, scene in enumerate(SCENES):
            sid = scene["id"]
            text = scene["text"]
            mp3_path = AUDIO_DIR / f"{sid}.mp3"
            wav_path = tmp / f"{sid}.wav"

            if mp3_path.exists() and sid in boundaries_cache and len(boundaries_cache[sid]) > 0:
                boundaries = boundaries_cache[sid]
            else:
                boundaries = await synthesize_scene(sid, text, mp3_path)
                boundaries_cache[sid] = boundaries
                cache_dirty = True

            convert_to_wav_48k_stereo(mp3_path, wav_path)

            probed_dur = probe_duration_sec(wav_path)
            raw_pcm_bytes, raw_frames = read_wav_pcm(wav_path)
            raw_dur = raw_frames / float(SAMPLE_RATE)

            # Gently trim dead silence while shifting WordBoundary offsets by exact lead trim
            pcm_bytes, n_frames, lead_removed, trail_removed = trim_pcm_silence(raw_pcm_bytes)
            exact_dur = n_frames / float(SAMPLE_RATE)

            shifted_boundaries = [
                {
                    "text": b["text"],
                    "start": max(0.0, b["start"] - lead_removed),
                    "end": max(0.04, min(exact_dur, b["end"] - lead_removed)),
                }
                for b in boundaries
            ]

            audio_start_sec = cur_samples / float(SAMPLE_RATE)
            print(
                f"  {sid}: raw={raw_dur:.3f}s (ffprobe={probed_dur:.3f}s) -> "
                f"trimmed={exact_dur:.3f}s (-{lead_removed:.3f}s lead, -{trail_removed:.3f}s trail), "
                f"boundaries={len(boundaries)}"
            )

            aligned_words = align_words_to_boundaries(text, shifted_boundaries, exact_dur)
            scene_captions = chunk_caption_words(aligned_words, sid, audio_start_sec, exact_dur)
            all_captions.extend(scene_captions)

            scene_audio_meta.append(
                {
                    "id": sid,
                    "text": text,
                    "audioStartSec": audio_start_sec,
                    "audioEndSec": audio_start_sec + exact_dur,
                }
            )

            all_pcm_parts.append(pcm_bytes)
            cur_samples += n_frames

            if idx < len(SCENES) - 1:
                all_pcm_parts.append(silence_gap_bytes)
                cur_samples += gap_samples
            else:
                all_pcm_parts.append(silence_tail_bytes)
                cur_samples += tail_samples

    if cache_dirty:
        BOUNDARIES_CACHE.write_text(
            json.dumps(boundaries_cache, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    narration_wav = AUDIO_DIR / "narration.wav"
    with wave.open(str(narration_wav), "wb") as out_wf:
        out_wf.setnchannels(CHANNELS)
        out_wf.setsampwidth(SAMPLE_WIDTH)
        out_wf.setframerate(SAMPLE_RATE)
        for part in all_pcm_parts:
            out_wf.writeframes(part)

    total_dur_sec = round(cur_samples / float(SAMPLE_RATE), 3)
    total_frames = int(math.ceil((cur_samples / float(SAMPLE_RATE)) * FPS))

    # Build continuous scene slots covering [0, totalFrames] with zero gaps/overlaps.
    # Each scene holds its trailing inter-scene breath so cuts land cleanly before the next line.
    scenes_out: list[dict] = []
    prev_end_frame = 0
    for idx, meta in enumerate(scene_audio_meta):
        slot_start_sec = 0.0 if idx == 0 else round(meta["audioStartSec"], 3)
        if idx < len(scene_audio_meta) - 1:
            slot_end_sec = round(scene_audio_meta[idx + 1]["audioStartSec"], 3)
            end_frame = int(round(slot_end_sec * FPS))
        else:
            slot_end_sec = total_dur_sec
            end_frame = total_frames

        start_frame = prev_end_frame
        if end_frame <= start_frame:
            end_frame = start_frame + 1
        duration_frames = end_frame - start_frame
        prev_end_frame = end_frame

        scenes_out.append(
            {
                "id": meta["id"],
                "startSec": slot_start_sec,
                "endSec": slot_end_sec,
                "startFrame": start_frame,
                "durationFrames": duration_frames,
                "text": meta["text"],
            }
        )

    # Sanity-check continuous frame coverage
    assert scenes_out[0]["startFrame"] == 0
    assert sum(s["durationFrames"] for s in scenes_out) == total_frames
    assert scenes_out[-1]["startFrame"] + scenes_out[-1]["durationFrames"] == total_frames

    # Ensure global caption ordering is strictly monotonic
    for i in range(1, len(all_captions)):
        if all_captions[i]["startSec"] < all_captions[i - 1]["endSec"]:
            all_captions[i - 1]["endSec"] = all_captions[i]["startSec"]
        if all_captions[i - 1]["endSec"] < all_captions[i - 1]["startSec"]:
            all_captions[i - 1]["endSec"] = all_captions[i - 1]["startSec"]

    timings = {
        "fps": FPS,
        "totalDurationSec": total_dur_sec,
        "totalFrames": total_frames,
        "scenes": scenes_out,
        "captions": all_captions,
    }

    TIMINGS_PATH.write_text(json.dumps(timings, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\nWrote {narration_wav} ({total_dur_sec:.3f}s, {total_frames} frames @ {FPS}fps)")
    print(f"Wrote {TIMINGS_PATH} ({len(scenes_out)} scenes, {len(all_captions)} captions)")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
