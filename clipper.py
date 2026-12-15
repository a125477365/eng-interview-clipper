"""English Interview Clipper — full pipeline in one module.

Stages: download (1080p-preferred) -> transcribe (faster-whisper) ->
translate (EN->ZH) -> screen -> vocab (beyond high-school level) -> compose
(1080x1920) -> covers (3:4 + 4:3).

HARD RULE: the interpreter running the vocab stage MUST have `wordfreq`
installed. extract() raises RuntimeError if it is missing — the noise
check must never be silently skipped.
"""


# ======================================================================
# SECTION: download (from download.py)
# ======================================================================
"""Download stage: fetch a YouTube video (or any URL yt-dlp supports) as mp4."""
import os
import subprocess
import sys
import string as _string

# punctuation stripped from Whisper word timestamps before vocab lookup
_PUNCT = _string.punctuation

# CJK font face rule (2026-11-30, user-reported 总复习 deformation):
# Noto Sans CJK .ttc files are collections: index 0 = JP, 1 = KR,
# 2 = SC, 3 = TC, 4 = HK (verified with fontTools). PIL loads index 0
# by default, which renders Japanese glyph variants — 复/习 look
# deformed to a Chinese reader. Always load the SC face via _cjk_font.
CJK_SC_INDEX = 2


def _cjk_font(path, size):
    from PIL import ImageFont
    return ImageFont.truetype(path, size, index=CJK_SC_INDEX)


# robust: invoke via the current interpreter so venv installs are found
YTDLP = os.environ.get("YTDLP_BIN", "").split() or [sys.executable, "-m", "yt_dlp"]


def _run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r


# Video encoder, GPU-first (2026-11-19 user order): use h264_nvenc
# when the local ffmpeg has it (2225 RTX 3070), else fall back to
# libx264 (VM has no GPU). NVENC CQ starts at crf+1; verify quality
# on one clip when switching a line to NVENC.
_NVENC = None


def _has_nvenc() -> bool:
    global _NVENC
    if _NVENC is None:
        # A GPU must actually be present: ffmpeg can list h264_nvenc
        # even on machines with no NVIDIA GPU (e.g. this VM), where
        # an NVENC encode would fail at runtime.
        try:
            r = subprocess.run(["nvidia-smi", "-L"],
                               capture_output=True, text=True, timeout=30)
            _NVENC = r.returncode == 0 and "GPU" in r.stdout
        except Exception:
            _NVENC = False
    return _NVENC


def _vcodec_args(crf: int = 18, preset: str = "veryfast") -> list[str]:
    if _has_nvenc():
        return ["-c:v", "h264_nvenc", "-preset", "hq", "-rc", "vbr",
                "-cq", str(crf + 1)]
    return ["-c:v", "libx264", "-preset", preset, "-crf", str(crf)]


def download(url: str, out_dir: str, basename: str = "source",
             max_height: int = 1080, section: str | None = None) -> str:
    """Download url to out_dir/basename.mp4. Returns the file path.

    Tries the default player client first, falls back to the android client
    (works around 'Sign in to confirm you're not a bot' on datacenter IPs).
    section: optional yt-dlp --download-sections value, e.g. "*00:00-02:00"
    (handy for tests).
    """
    os.makedirs(out_dir, exist_ok=True)
    out_tpl = os.path.join(out_dir, basename + ".%(ext)s")
    fmt = f"bv*[height<={max_height}]+ba/b[height<={max_height}]/b"

    attempts = [
        [],
        ["--extractor-args", "youtube:player_client=android"],
        ["--extractor-args", "youtube:player_client=web_embedded"],
    ]
    if os.environ.get("CLIP2VERTICAL_INSECURE_SSL") == "1":
        # sandbox egress proxy does TLS interception with a self-signed cert
        attempts = [[*a, "--no-check-certificate"] for a in attempts]
    last_err = ""
    for extra in attempts:
        cmd = [*YTDLP, *extra, "-f", fmt, "--merge-output-format", "mp4",
               "-o", out_tpl, "--no-playlist"]
        if section:
            cmd += ["--download-sections", section, "--force-keyframes-at-cuts"]
        cmd.append(url)
        r = _run(cmd)
        if r.returncode == 0:
            for ext in ("mp4", "mkv", "webm"):
                p = os.path.join(out_dir, f"{basename}.{ext}")
                if os.path.exists(p):
                    return p
            # merged with different naming; pick newest media file
            cands = [os.path.join(out_dir, f) for f in os.listdir(out_dir)
                     if f.startswith(basename) and f.rsplit(".", 1)[-1] in ("mp4", "mkv", "webm")]
            if cands:
                return max(cands, key=os.path.getmtime)
        last_err = (r.stderr or r.stdout or "")[-500:]
    raise RuntimeError(f"download failed for {url}: {last_err}")


def probe_title(url: str) -> str:
    r = _run([*YTDLP, "--skip-download", "--print", "title",
              "--extractor-args", "youtube:player_client=android", url])
    return (r.stdout or "").strip()


if __name__ == "__main__":
    url = sys.argv[1]
    print("title:", probe_title(url))
    print("file:", download(url, sys.argv[2] if len(sys.argv) > 2 else "/tmp",
                            section=sys.argv[3] if len(sys.argv) > 3 else None))


# ======================================================================
# SECTION: transcribe (from transcribe.py)
# ======================================================================
"""Transcribe stage: faster-whisper -> segments with word timestamps."""
import json
import os
import re
import sys

MODEL = os.environ.get("WHISPER_MODEL", "small")


def _get_model():
    from faster_whisper import WhisperModel
    _patch_av_open()
    # prefer a bundled local model dir (avoids HF download, e.g. behind proxy)
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "..", "models", f"faster-whisper-{MODEL}")
    path = os.path.normpath(local) if os.path.isdir(local) else MODEL
    # models are cached under ~/.cache/huggingface (mount a volume in docker)
    return WhisperModel(path, device="cpu", compute_type="int8")


def _patch_av_open():
    """Compat: faster-whisper 1.2.1 calls av.open(..., metadata_errors='ignore')
    which PyAV 19.0.1 does not accept. Drop the kwarg; default behavior is fine."""
    try:
        import av
        if getattr(av.open, "_cv_patched", False):
            return
        _orig = av.open

        def _open(*a, **k):
            k.pop("metadata_errors", None)
            return _orig(*a, **k)

        _open._cv_patched = True
        av.open = _open
    except Exception:
        pass


def transcribe(media_path: str, language: str = "en") -> list[dict]:
    """Return [{start, end, text, words:[{start,end,word}]}]."""
    model = _get_model()
    segments, _info = model.transcribe(
        media_path, language=language, word_timestamps=True,
        vad_filter=True, vad_parameters={"min_silence_duration_ms": 400},
    )
    out = []
    for s in segments:
        words = [{"start": w.start, "end": w.end, "word": w.word.strip()}
                 for w in (s.words or []) if w.word.strip()]
        out.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                    "words": words})
    return out


def merge_short(segments: list[dict], min_dur: float = 1.6,
                max_chars: int = 90) -> list[dict]:
    """Merge very short segments into the next one for readable subtitles."""
    merged: list[dict] = []
    buf = None
    for s in merged_input(segments):
        if buf is None:
            buf = s
            continue
        if (buf["end"] - buf["start"] < min_dur
                and len(buf["text"]) + len(s["text"]) < max_chars):
            buf = {"start": buf["start"], "end": s["end"],
                   "text": (buf["text"] + " " + s["text"]).strip(),
                   "words": buf["words"] + s["words"]}
        else:
            merged.append(buf)
            buf = s
    if buf:
        merged.append(buf)
    return merged


def _words_text(words):
    # word surfaces may or may not carry leading spaces (varies by run);
    # join robustly and tidy spacing before punctuation.
    t = " ".join(w["word"].strip() for w in words)
    t = re.sub(r"\s+([.,!?;:'\"\)\]])", r"\1", t)
    t = re.sub(r"([(\[])\s+", r"\1", t)
    return t.strip()


def _make_seg(buf, src):
    return {"start": round(buf[0]["start"], 2), "end": round(buf[-1]["end"], 2),
            "text": _words_text(buf), "words": buf}


_SENT_END = re.compile(r"[.!?][\"']?$")
_CLAUSE_END = re.compile(r"[,;:][\"']?$")


def split_sentences(segments: list[dict], max_chars: int = 110) -> list[dict]:
    """Split segments into one-sentence subtitle events.

    Cuts on sentence-ending punctuation using word timestamps for exact
    boundaries; over-long sentences are further cut on clause punctuation
    or hard-split by word count. Tiny tails are merged into the previous
    piece. Each output is [{start, end, text, words}].
    """
    out = []
    for s in segments:
        words = s.get("words") or []
        if not words:  # no word timings: regex fallback, proportional timing
            parts = re.split(r"(?<=[.!?])\s+", s["text"])
            dur = max(s["end"] - s["start"], 0.1)
            total = sum(len(p) for p in parts) or 1
            t = s["start"]
            for p in parts:
                d = dur * len(p) / total
                out.append({"start": round(t, 2), "end": round(t + d, 2),
                            "text": p.strip(), "words": []})
                t += d
            continue
        buf = []
        for w in words:
            buf.append(w)
            txt = _words_text(buf)
            surf = w["word"].strip()
            if _SENT_END.search(surf) and len(txt) >= 20:
                out.append(_make_seg(buf, s))
                buf = []
            elif len(txt) > max_chars and _CLAUSE_END.search(surf):
                out.append(_make_seg(buf, s))
                buf = []
            elif len(txt) > int(max_chars * 1.5):
                out.append(_make_seg(buf, s))
                buf = []
        if buf:
            if out and len(_words_text(buf)) < 15 and \
                    out[-1]["end"] >= buf[0]["start"] - 2.0:
                prev = out[-1]
                prev["words"] = prev.get("words", []) + buf
                prev["end"] = round(buf[-1]["end"], 2)
                prev["text"] = _words_text(prev["words"])
            else:
                out.append(_make_seg(buf, s))
    return out


def merged_input(segments):
    return segments


def save(segments: list[dict], path: str):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(segments, f, ensure_ascii=False, indent=1)


def load(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":
    segs = transcribe(sys.argv[1])
    segs = merge_short(segs)
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/transcript.json"
    save(segs, out)
    print(f"{len(segs)} segments -> {out}")
    for s in segs[:5]:
        print(f"[{s['start']:.1f}-{s['end']:.1f}] {s['text']}")


# ======================================================================
# SECTION: translate (from translate.py)
# ======================================================================
"""Translate stage: English -> Simplified Chinese.

Provider order:
1. OpenAI-compatible API (env TRANSLATE_BASE_URL / TRANSLATE_API_KEY /
   TRANSLATE_MODEL) - best quality, configured in the management UI.
2. Argos Translate offline (argos-translate + en->zh model) - zero-config fallback.
"""
import json
import os
import urllib.request

BASE_URL = os.environ.get("TRANSLATE_BASE_URL", "").rstrip("/")
API_KEY = os.environ.get("TRANSLATE_API_KEY", "")
TRANSLATE_MODEL = os.environ.get("TRANSLATE_MODEL", "gpt-4o-mini")


def configure(base_url: str = "", api_key: str = "", model: str = ""):
    """Runtime reconfiguration (e.g. from management UI settings)."""
    global BASE_URL, API_KEY, TRANSLATE_MODEL
    if base_url is not None:
        BASE_URL = base_url.rstrip("/")
    if api_key:
        API_KEY = api_key
    if model:
        TRANSLATE_MODEL = model

SYSTEM_PROMPT = (
    "You translate English interview subtitles into Simplified Chinese. "
    "Rules: one line per input line, same order, no numbering, no explanations. "
    "Keep it concise and spoken-style, like video subtitles. "
    "Translate 'you' as '你'."
)


def _openai_translate(texts: list[str]) -> list[str]:
    payload = {
        "model": TRANSLATE_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "\n".join(texts)},
        ],
        "temperature": 0.2,
    }
    req = urllib.request.Request(
        BASE_URL + "/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {API_KEY}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    content = data["choices"][0]["message"]["content"].strip()
    lines = [ln.strip() for ln in content.splitlines() if ln.strip()]
    if len(lines) != len(texts):
        # fall back to 1:1 best effort rather than misaligning subtitles
        raise RuntimeError(
            f"translate line-count mismatch: {len(lines)} vs {len(texts)}")
    return lines


_argos = None


def _argos_translate(texts: list[str]) -> list[str]:
    global _argos
    if _argos is None:
        try:
            import argostranslate.translate as T
        except ImportError:  # very old forks used an underscore name
            import argos_translate.translate as T
        installed = T.get_installed_languages()
        src = next((l for l in installed if l.code == "en"), None)
        if src is None:
            raise RuntimeError("argos en->zh model not installed")
        dst_lang = next((l for l in installed if l.code == "zh"), None)
        if dst_lang is None:
            raise RuntimeError("argos en->zh model not installed")
        # current API: Language.get_translation(target); older builds
        # exposed .translations with .to_lang
        if hasattr(src, "get_translation"):
            dst = src.get_translation(dst_lang)
        else:
            dst = next(l for l in src.translations if l.to_lang.code == "zh")
        _argos = dst
    return [_argos.translate(t) for t in texts]


def provider_name() -> str:
    if BASE_URL and API_KEY:
        return f"openai-compatible ({TRANSLATE_MODEL})"
    return "argos-offline"


def translate_batch(texts: list[str], batch_size: int = 20) -> list[str]:
    """Translate a list of English strings to Simplified Chinese, order kept."""
    if not texts:
        return []
    out: list[str] = []
    use_openai = bool(BASE_URL and API_KEY)
    for i in range(0, len(texts), batch_size):
        chunk = texts[i:i + batch_size]
        try:
            out.extend(_openai_translate(chunk) if use_openai
                       else _argos_translate(chunk))
        except Exception as e:
            if use_openai:
                # one retry via argos before giving up on the chunk
                out.extend(_argos_translate(chunk))
            else:
                raise RuntimeError(f"translation failed: {e}")
    return out


if __name__ == "__main__":
    import sys
    print("provider:", provider_name())
    print(translate_batch(sys.argv[1:]))


# ======================================================================
# SECTION: vocab (from vocab.py)
# ======================================================================
"""Vocab stage: extract learning-worthy words with frequency counts.

Mirrors the reference format: word + Chinese gloss + xN count.
Filters out stopwords and very common words so the list has learning value.
"""
import json
import re
import sys
from collections import Counter

WORD_RE = re.compile(r"[a-zA-Z][a-zA-Z\-']*[a-zA-Z]|[a-zA-Z]")


def _dwidth(s: str) -> int:
    """Display width: CJK counts as 2, Latin as 1."""
    return sum(2 if ord(c) > 0x2E7F else 1 for c in s)


def _pad(s: str, width: int) -> str:
    """Pad to fixed display width so columns align across rows."""
    return s + " " * max(0, width - _dwidth(s))

STOPWORDS = set("""
a about above after again against all am an and any are as at be because been
before being below between both but by can cannot could did do does doing don
down during each few for from further had has have having he her here hers
herself him himself his how i if in into is it its itself me more most my
myself no nor not now of off on once only or other ought our ours ourselves
out over own same she should so some such than that the their theirs them
themselves then there these they this those through to too under until up
very was we were what when where which while who whom why with would you
your yours yourself yourselves it's i'm we're you're they're we've they'll
that's there's let's isn't aren't wasn't weren't don't doesn't didn't won't
wouldn't can't couldn't shouldn't hasn't have't gonna wanna just really
also even ever never always often much many get got going go goes went
make made take took come came see saw know knew think thought look looked
like liked want wanted need needed use used work worked way thing things
one two three first new good great big small old young high low long short
much right left well much still yet already also even back much
""".split())

# very common words not worth listing for learners (beyond stopwords)
BASIC = set("""
time year people day man world life hand part child eye woman place week
case point company number group problem fact money story young area money
able sure enough able ago almost along already also although among amount
another anyone around away become became become behind better body book
business call change children city close country course cut different
door early earth end enough every example face father feel few field
figure fire five follow force four free friend front full game gave given
government great green ground group grow half happen hard hear heard heart
hour house however hundred husband idea ii iii keep kind knew known land
large last late later laugh learn least leave left less let letter light
live local long look lose lot love low machine major maybe mean means
measure men might mile million mind minute miss money month morning
mother move music must name nation near nearly need never night none
north nothing notice number often oil order other others outside owner
page paper part party peace person phone picture piece place plane plant
play point police power press price produce product pull push put question
quick quite race radio raise range rate rather reach ready real room
round rule run school science sea second seem serve seven shall shape
share short since six size skill sleep small smile song soon sound south
space speak speed spend spoke stand start state stay step still stood
stop store story street strong study stuff style such sure table taken
talk teach team tell ten test thank third those though thought three
today together told took top total touch town trade train travel tree
trouble true try turn twice type understand until upon value various
visit voice wait walk wall watch water white whole whose wife will
window wish without woman women wonder wood word work world worth
would write written wrong wrote yard yeah yes yesterday young
car guy job done seen anything anybody everybody everyone everything
anyone someone something nothing build built needs kept keeps hold
holding open ai
""".split())

SKIP = STOPWORDS | BASIC

# brand/company/product names that often appear lowercase in transcripts
BRANDS = set("""
anthropic openai chatgpt claude gemini grok llama mistral qwen deepseek
nvidia tesla google apple microsoft meta amazon intel amd tiktok douyin
youtube twitter xAI spacex
""".split())
SKIP = SKIP | BRANDS

_SENT_END = re.compile(r"[.!?]\s*$")


def _proper_nouns(segments: list[dict]) -> set[str]:
    """Words capitalized mid-sentence are probably proper nouns (names, brands)."""
    proper = set()
    for s in segments:
        text = s["text"]
        # sentence starts: beginning or after . ! ?
        for m in re.finditer(r"[A-Za-z][a-zA-Z\-']*", text):
            w = m.group(0)
            if not w[0].isupper():
                continue
            prev = text[:m.start()].rstrip()
            at_start = (not prev) or prev[-1] in ".!?"
            if not at_start and len(w) > 1:
                proper.add(w.lower())
    return proper


def _load_exam_words():
    """Load exam word sets + inflection->lemma map (ECDICT-derived).

    Sets: gk （高中/高考）, zk （初中/中考）, cet4, cet6, ielts. The
    "already known" baseline is zk ∪ gk (everything up to high school).
    """
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "exam_words.json")
    if not os.path.exists(path):
        raise RuntimeError(
            "exam_words.json not found. Run one-time setup first: "
            "`python run.py --build-exam-words` (downloads ECDICT and "
            "builds the exam word lists).")
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    return (set(d["gk"]), set(d["zk"]), set(d["cet4"]), set(d["cet6"]),
            set(d["ielts"]), d["lemma"])


_GK, _ZK, _CET4, _CET6, _IELTS, _LEMMA = _load_exam_words()

# "already known" baseline (user rule, 2026-10-21): anything at or below
# high-school level is NOT a new word. zk ∪ gk ≈ 3.7k words.
_BASE_KNOWN = _GK | _ZK


def _load_exemptions():
    """Hard-word exemptions (user rule, 2026-10-21): words that sit in the
    school baseline lists yet are genuinely beyond a high-school graduate
    (e.g. autonomous, breakthrough) still count as new words. The list is
    curated in vocab_exemptions.json and grows through the §7 audit."""
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "vocab_exemptions.json")
    if not os.path.exists(path):
        raise RuntimeError(
            "vocab_exemptions.json not found next to clipper.py — the "
            "hard-word exemption list ships with the skill; restore it.")
    with open(path, encoding="utf-8") as f:
        return set(json.load(f)["exempt"])


_EXEMPT = _load_exemptions()


def extract(segments: list[dict], top_n: int | None = None,
            min_len: int = 3) -> list[dict]:
    """Vocab extraction — baseline: high school (user rule, 2026-10-21).

    A word counts as a NEW word iff it is beyond high-school vocabulary:
    CET-4, CET-6 and IELTS words all count, and so do words that appear
    in no exam list at all. Only words at/below high-school level are
    excluded.
    - lemma-aware: getting->get, daughters->daughter (via ECDICT exchange map)
    - excludes: stopwords, BASIC list, proper nouns, brands, contractions /
      possessives (tokens with an apostrophe), and any word whose lemma is
      in the zk ∪ gk baseline sets
    - NO zipf ceiling: corpus frequency cannot separate high-school-known
      words from CET-4 words (their zipf bands overlap completely), so
      the word lists alone draw the line; the final list is still audited
      word by word before composing (see SKILL.md §7)
    - tier 0: IELTS-tagged, tier 1: CET-4/CET-6-tagged, tier 2: off-list
    - within a tier, more frequent in the video ranks higher
    - keeps unfamiliar words even at count == 1 (never miss a hard word)
    Returns [{word, count}].
    """
    try:
        from wordfreq import zipf_frequency
    except ImportError:
        raise RuntimeError(
            "wordfreq is NOT installed in this Python environment. "
            "The zipf-frequency filter is mandatory for vocab quality; "
            "install it (pip install wordfreq) and re-run. "
            "Refusing to continue with the filter silently disabled.")
    proper = _proper_nouns(segments)
    counts: Counter = Counter()
    for s in segments:
        for w in WORD_RE.findall(s["text"]):
            w = w.lower().strip("-'")
            if (len(w) < min_len or w in SKIP or w in proper
                    or "'" in w  # contractions / possessives are never vocab
                    or w.replace("-", "").replace("'", "").isdigit()):
                continue
            counts[w] += 1
    scored = []
    for w, c in counts.items():
        lemma = _LEMMA.get(w, w)
        if lemma in _BASE_KNOWN and lemma not in _EXEMPT:
            continue  # at/below high-school level — already known
            # (unless exempted as a genuinely hard word, e.g. autonomous)
        z = max(zipf_frequency(w, "en"), zipf_frequency(lemma, "en"))
        if z == 0.0 and c < 3:
            continue  # likely transcription noise
        if lemma in _IELTS:
            tier = 0
        elif lemma in _CET4 or lemma in _CET6:
            tier = 1
        else:
            tier = 2  # in no exam list at all — still counts (user rule)
        scored.append((tier, -c, w))
    scored.sort()
    # No count cap by default (user, 2026-10-20): every word passing the
    # filters is kept. top_n stays available as an explicit override only.
    if top_n is not None:
        scored = scored[:top_n]
    return [{"word": w, "count": -negc} for tier, negc, w in scored]


def gloss(vocab: list[dict], translate_fn) -> list[dict]:
    """Add Chinese gloss to each vocab item via translate_fn(texts)->texts."""
    words = [v["word"] for v in vocab]
    glosses = translate_fn([f"{w} (as a vocabulary word, give only the Chinese meaning) "
                            for w in words])
    for v, g in zip(vocab, glosses):
        v["gloss"] = g.strip()
    return vocab


def add_phonetics(vocab: list[dict], phon_path: str | None = None) -> list[dict]:
    """Add IPA phonetic symbols to vocab entries from phonetics.json.

    Phonetics help learners pronounce correctly.
    Words without a phonetic entry get an empty string (panel skips it).
    """
    import json as _json
    import os as _os
    if phon_path is None:
        phon_path = _os.path.join(_os.path.dirname(__file__), "phonetics.json")
    try:
        with open(phon_path, encoding="utf-8") as f:
            phon = _json.load(f)
    except FileNotFoundError:
        phon = {}
    for v in vocab:
        v["phonetic"] = phon.get(v["word"].lower(), "")
    return vocab


def extract_phrases(segments: list[dict], idiom_path: str | None = None,
                    min_count: int = 1) -> list[dict]:
    """Extract idiomatic phrases (not just single words) from the transcript.

    Phrases like "punch above your weight" and
    "a walk in the park" are high-value for learners. Matches against a
    curated idiom list (idioms.txt). Returns [{word, count, is_phrase=True}].
    """
    import os as _os
    import re as _re
    if idiom_path is None:
        idiom_path = _os.path.join(_os.path.dirname(__file__), "idioms.txt")
    try:
        with open(idiom_path, encoding="utf-8") as f:
            idioms = [l.strip().lower() for l in f if l.strip()]
    except FileNotFoundError:
        return []
    text = " ".join(s["text"] for s in segments).lower()
    found = []
    for idiom in idioms:
        pat = r"\b" + _re.escape(idiom) + r"\b"
        cnt = len(_re.findall(pat, text))
        if cnt >= min_count:
            found.append({"word": idiom, "count": cnt, "is_phrase": True})
    found.sort(key=lambda x: -x["count"])
    return found


def to_traditional(text: str) -> str:
    """Convert Simplified Chinese to Traditional Chinese (for TikTok version).

    Uses OpenCC s2t. The TikTok audience (Taiwan/HK/overseas) reads Traditional.
    """
    try:
        from opencc import OpenCC
    except ImportError:
        raise RuntimeError("opencc-python-reimplemented not installed; "
                           "pip install opencc-python-reimplemented")
    _cc = getattr(to_traditional, "_cc", None)
    if _cc is None:
        _cc = OpenCC("s2t")
        to_traditional._cc = _cc
    return _cc.convert(text)


def vocab_to_traditional(vocab: list[dict]) -> list[dict]:
    """Convert all Chinese glosses in vocab to Traditional Chinese."""
    for v in vocab:
        if v.get("gloss"):
            v["gloss"] = to_traditional(v["gloss"])
    return vocab


def segments_to_traditional(segments: list[dict]) -> list[dict]:
    """Convert all Chinese subtitles (zh) to Traditional Chinese."""
    for s in segments:
        if s.get("zh"):
            s["zh"] = to_traditional(s["zh"])
    return segments


def save(vocab: list[dict], path: str):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(vocab, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    segs = json.load(open(sys.argv[1], encoding="utf-8"))
    vocab = extract(segs, top_n=int(sys.argv[2]) if len(sys.argv) > 2 else None)
    print(f"{len(vocab)} words")
    for v in vocab[:20]:
        print(f"{v['word']:20s} x{v['count']}")


# ======================================================================
# SECTION: compose (from compose.py)
# ======================================================================
"""Compose stage: build the 1080x1920 vertical video.

Layout (1080x1920) — clean and simple:
  y 0-470     vocab panel (header + 5 scrolling rows, follows speech)
  y 500-1108  source interview video (16:9 fitted, centered)
  y ~1150+    subtitles: EN (white, vocab words in yellow bold) close above
              ZH translation (gold), one segment at a time

Text is rendered with libass from a generated .ass file; the vocab panel
background is a static PNG overlay (looped input, like subtitles).
"""
import json
import os
import re
import subprocess
import sys

W, H = 1080, 1920
VID_H = 608
VID_Y = 610          # video top edge (§27g 2026-12-14: y=610, 1080x608 full-width)
PANEL_Y = 180        # vocab panel top: below iPhone status bar/Dynamic Island (~177px safe)
PANEL_H = 400        # 4 rows
PANEL_L = 290        # vocab text left (centered: (290+790)/2=540)
PANEL_R = 790        # xn right (centered)
ROW_H = 100          # row height for 4 rows
SUB_EN_Y = 1330
SUB_ZH_Y = 1430      # gap 100
FONT = "Noto Sans CJK SC"

WORD_RE = re.compile(r"[a-zA-Z][a-zA-Z\-']*[a-zA-Z]|[a-zA-Z]")


def _ass_time(s: float) -> str:
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"


def _words_in(text: str, vocab_index: dict) -> list[dict]:
    seen, out = set(), []
    for w in WORD_RE.findall(text):
        wl = w.lower().strip("-'")
        if wl in vocab_index and wl not in seen:
            seen.add(wl)
            out.append(vocab_index[wl])
    return out


def _occurrences(segments: list[dict], vocab_index: dict) -> list[dict]:
    """Flatten vocab-word occurrences in speaking order with timestamps.

    Uses word-level timestamps when available, else the segment start.
    Returns [{word, gloss, count, start}].
    """
    occs = []
    for s in segments:
        words = s.get("words") or []
        if words:
            for w in words:
                # strip ALL surrounding punctuation: Whisper word timestamps
                # often include trailing periods/commas ("optimism."), which
                # would otherwise fail the vocab lookup and leave the word
                # permanently out of the panel progress (e.g. 72/108).
                wl = w["word"].lower().strip(_PUNCT)
                if wl in vocab_index:
                    v = vocab_index[wl]
                    occs.append({"word": v["word"], "gloss": v.get("gloss", ""),
                                 "count": v["count"], "start": w["start"],
                                 "phonetic": v.get("phonetic", ""),
                                 "is_phrase": v.get("is_phrase", False)})
        else:
            for v in _words_in(s["text"], vocab_index):
                occs.append({"word": v["word"], "gloss": v.get("gloss", ""),
                             "count": v["count"], "start": s["start"],
                             "phonetic": v.get("phonetic", ""),
                             "is_phrase": v.get("is_phrase", False)})
    # drop consecutive duplicates of the same word (stutter in timestamps)
    dedup = []
    for o in occs:
        if dedup and dedup[-1]["word"] == o["word"] \
                and o["start"] - dedup[-1]["start"] < 1.0:
            continue
        dedup.append(o)
    # add phrase occurrences: match multi-word phrases against segment text
    # (phrases don't have word-level timestamps, use segment start)
    import re as _re2
    phrases = [v for v in vocab_index.values() if v.get("is_phrase")]
    for s in segments:
        text_low = s["text"].lower()
        for p in phrases:
            pat = r"\b" + _re2.escape(p["word"].lower()) + r"\b"
            if _re2.search(pat, text_low):
                dedup.append({"word": p["word"], "gloss": p.get("gloss", ""),
                              "count": p["count"], "start": s["start"],
                              "is_phrase": True, "phonetic": ""})
    # re-sort by start time (phrases were appended out of order)
    dedup.sort(key=lambda o: o["start"])
    return dedup


def _highlight_vocab(text: str, vocab_words: list[str]) -> str:
    """Wrap vocab words in the EN subtitle with yellow-bold ASS overrides.

    Longest words first so e.g. 'chips' matches before 'chip'.
    Original casing is preserved.
    """
    if not vocab_words:
        return text
    pat = re.compile(
        r"\b(" + "|".join(
            re.escape(w) for w in sorted(vocab_words, key=len, reverse=True)
        ) + r")\b",
        re.IGNORECASE,
    )

    def _rep(m):
        return "{\\1c&H0000FFFF&\\b1}" + m.group(1) + \
            "{\\1c&H00FFFFFF&\\b0}"

    return pat.sub(_rep, text)


def _strip_ass_tags(text: str) -> str:
    """Remove ASS override tags {...} for width measurement."""
    return re.sub(r"\{[^}]*\}", "", text)


def _dwidth_char(ch: str) -> float:
    """Display width: CJK full-width = 1.0, ASCII half-width = 0.5."""
    o = ord(ch)
    # CJK Unified Ideographs, CJK punctuation, fullwidth forms
    if (0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF or
            0x3000 <= o <= 0x303F or 0xFF00 <= o <= 0xFFEF):
        return 1.0
    return 0.5


def _text_dwidth(text: str) -> float:
    """Total display width in full-width units (tags excluded)."""
    return sum(_dwidth_char(c) for c in _strip_ass_tags(text))


# Punctuation after which a Chinese line may break (break AFTER these)
_ZH_BREAK_AFTER = "，。！？；：、）】」』…·—～"


def _wrap_zh(text: str, max_units: float = 17.0) -> list[str]:
    """Wrap Chinese subtitle into lines.

    Movie convention: break after punctuation, balance line lengths,
    never break a character, NEVER truncate. Prefers 2 lines; uses 3
    for very long text rather than dropping characters. If a single
    "sentence" needs 3+ lines, the source segment is too long and
    should be split upstream (but we never drop text here).
    """
    text = text.strip()
    if not text or _text_dwidth(text) <= max_units:
        return [text]

    def _split_once(t: str) -> list[str]:
        """Split into 2 at the best punctuation boundary."""
        total = _text_dwidth(t)
        cands = []
        w = 0.0
        for i, ch in enumerate(t):
            w += _dwidth_char(ch)
            if ch in _ZH_BREAK_AFTER and 0 < w < total:
                cands.append((i + 1, w))
        if cands:
            half = total / 2
            best_pos, _ = min(cands, key=lambda p: abs(p[1] - half))
            return [t[:best_pos].strip(), t[best_pos:].strip()]
        # Fallback: balanced character split
        w = 0.0
        half = total / 2
        best_i, best_d = 1, float("inf")
        for i in range(1, len(t)):
            w += _dwidth_char(t[i - 1])
            d = abs(w - half)
            if d < best_d:
                best_d, best_i = d, i
        return [t[:best_i].strip(), t[best_i:].strip()]

    lines = [text]
    # Recursively split the longest line until all fit (max 4 iterations)
    for _ in range(4):
        # Find the longest line
        idx = max(range(len(lines)), key=lambda i: _text_dwidth(lines[i]))
        if _text_dwidth(lines[idx]) <= max_units:
            break
        parts = _split_once(lines[idx])
        lines = lines[:idx] + parts + lines[idx + 1:]
    return [l for l in lines if l]


def _wrap_en(text: str, max_units: float = 30.0) -> list[str]:
    """Wrap English subtitle into at most 2 lines at word boundaries.

    Never breaks a word, NEVER truncates. Balances the two lines.
    """
    text = re.sub(r"\s+", " ", text).strip()
    if not text or _text_dwidth(text) <= max_units:
        return [text]
    words = text.split(" ")
    # Try every split point, pick the most balanced one where
    # both lines fit within max_units
    total = _text_dwidth(text)
    best = None
    best_d = float("inf")
    for i in range(1, len(words)):
        l1 = " ".join(words[:i])
        l2 = " ".join(words[i:])
        w1, w2 = _text_dwidth(l1), _text_dwidth(l2)
        if w1 <= max_units and w2 <= max_units:
            d = abs(w1 - w2)
            # Prefer splits near the middle and not too lopsided
            if d < best_d:
                best_d, best = d, (l1, l2)
    if best:
        return list(best)
    # Fallback: greedy fill line 1 (should be rare)
    l1_words, w = [], 0.0
    for wd in words:
        ww = _text_dwidth(wd) + (0.5 if l1_words else 0)
        if w + ww <= max_units:
            l1_words.append(wd)
            w += ww
        else:
            break
    if not l1_words:
        l1_words = [words[0]]
    rest = words[len(l1_words):]
    # If rest still too long, hard-split remaining words across (never drop)
    lines = [" ".join(l1_words)]
    cur, cw = [], 0.0
    for wd in rest:
        ww = _text_dwidth(wd) + (0.5 if cur else 0)
        if cw + ww <= max_units:
            cur.append(wd)
            cw += ww
        else:
            lines.append(" ".join(cur))
            cur, cw = [wd], _text_dwidth(wd)
    if cur:
        lines.append(" ".join(cur))
    return lines


def build_ass(segments: list[dict], vocab: list[dict], total: float,
              out_path: str, max_rows: int = 4, traditional: bool = False):
    """ASS with: EN/ZH subtitles (explicit positions) + scrolling vocab panel.

    The vocab panel follows the speech: for each vocab-word occurrence
    (word-level timestamps), the panel shows a 4-row window around the
    current word. EN and ZH same size (52). Selected: EN+ZH+xn all gold,
    no background highlight bar. Header shows progress i/N.
    """
    # v13.1: surface-form-aware index — a vocab word must also match its
    # inflected forms actually spoken (predictions, disrupted, fabs...),
    # otherwise the panel progress stalls and subtitle highlights miss.
    # Forms are derived from the segments text itself (no blind stemming).
    _fulltext = " ".join(s.get("text", "") for s in segments).lower()
    vocab_index = {}
    _forms = []  # surface forms for subtitle highlighting (longest first)
    for v in vocab:
        w = v["word"].lower()
        vocab_index[w] = v
        _forms.append(v["word"])
        for m in set(re.findall(r"\b" + re.escape(w) + r"(?:s|es|d|ed|ing)?\b",
                                _fulltext)):
            if m != w:
                vocab_index.setdefault(m, v)
                _forms.append(m)
    vocab_words = sorted(set(_forms), key=len, reverse=True)
    L = []
    L.append("[Script Info]")
    L.append("ScriptType: v4.00+")
    L.append(f"PlayResX: {W}")
    L.append(f"PlayResY: {H}")
    L.append("WrapStyle: 0")
    L.append("ScaledBorderAndShadow: yes")
    L.append("")
    L.append("[V4+ Styles]")
    L.append("Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, "
             "OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
             "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
             "Alignment, MarginL, MarginR, MarginV, Encoding")
    L.append(f"Style: EN,{FONT},64,&H00FFFFFF,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,3,0,5,60,60,40,1")
    L.append(f"Style: ZH,{FONT},60,&H007BD6F5,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,3,0,5,60,60,40,1")
    L.append(f"Style: VH,{FONT},44,&H00FFFFFF,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,7,40,40,20,1")
    # v12: EN/ZH same size 52, selected = gold bold, no background bar
    L.append(f"Style: VE,{FONT},44,&H00FFFFFF,&H000019FF,&H00000000,&H80000000,"
             "0,0,0,0,100,100,0,0,1,2,0,1,60,60,20,1")
    L.append(f"Style: VEC,{FONT},52,&H007BD6F5,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,1,60,60,20,1")
    L.append(f"Style: VWzh,{FONT},44,&H00FFFFFF,&H000019FF,&H00000000,&H80000000,"
             "0,0,0,0,100,100,0,0,1,2,0,1,60,60,20,1")
    L.append(f"Style: VWzhCur,{FONT},52,&H007BD6F5,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,1,60,60,20,1")
    L.append(f"Style: VWct,{FONT},40,&H00A0A0A0,&H000019FF,&H00000000,&H80000000,"
             "0,0,0,0,100,100,0,0,1,2,0,3,60,60,20,1")
    L.append(f"Style: VWctCur,{FONT},44,&H007BD6F5,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,3,60,60,20,1")
    L.append("")
    L.append("[Events]")
    L.append("Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, "
             "Effect, Text")

    # ---- subtitles: one segment at a time, EN close above ZH ----
    # Movie convention (2026-10-17): try one line per language; if a line
    # overflows, wrap to 2 lines at natural boundaries (punctuation for ZH,
    # word boundaries for EN). NEVER truncate/drop characters. When a
    # language wraps to 2 lines, shift the block to keep EN/ZH from touching
    # (四不接触) and from touching the video.
    for s in segments:
        a, b = _ass_time(s["start"]), _ass_time(s["end"])
        en_plain = re.sub(r"\s+", " ", s["text"]).strip()
        zh_plain = re.sub(r"\s+", " ", s.get("zh", "")).strip()
        en_lines = _wrap_en(en_plain)
        zh_lines = _wrap_zh(zh_plain) if zh_plain else []
        # Highlight vocab on EN (tags don't affect \N line breaks)
        en_tagged = _highlight_vocab(r"\N".join(en_lines), vocab_words)
        zh_tagged = r"\N".join(zh_lines)
        n_en, n_zh = len(en_lines), len(zh_lines)
        # Vertical layout: keep EN above ZH, no touching (四不接触).
        # Each extra line shifts the block center by half a line height.
        # EN line height ~80px (64pt), ZH line height ~75px (60pt).
        en_y = SUB_EN_Y - (n_en - 1) * 40
        zh_y = SUB_ZH_Y + (n_zh - 1) * 38
        # If both are multi-line, add extra separation to avoid EN/ZH touching
        if n_en > 1 and n_zh > 1:
            en_y -= 20
            zh_y += 20
        L.append(f"Dialogue: 0,{a},{b},EN,,0,0,0,,{{\\pos(540,{en_y})}}{en_tagged}")
        if zh_tagged:
            L.append(f"Dialogue: 0,{a},{b},ZH,,0,0,0,,{{\\pos(540,{zh_y})}}{zh_tagged}")

    # ---- vocab panel: 4-row window, EN+ZH two lines, no highlight bar ----
    occs = _occurrences(segments, vocab_index)
    n = len(vocab)
    if occs:
        # Panel visible from the FIRST FRAME (user, 2026-10-20 — overrides
        # the v13.2 "appears when first word is spoken" behavior): before
        # the first occurrence, show the first window of upcoming words
        # with progress 1/N (2026-10-23 user rule: the pre-selected first
        # word counts as reached from the first frame — supersedes the
        # 2026-10-20 initial 0/N) and the FIRST word pre-selected (gold) — it
        # stays selected until it is actually spoken, where the regular
        # occurrence window takes over with the same word still selected.
        if occs[0]["start"] > 0.01:
            a0, b0 = _ass_time(0), _ass_time(occs[0]["start"])
            hdr0 = "本集生詞" if traditional else "本集生词"
            unit0 = "個" if traditional else "个"
            L.append(f"Dialogue: 0,{a0},{b0},VH,,0,0,0,,"
                     f"{{\\pos({PANEL_L},{PANEL_Y + 20})\\an1}}{hdr0} {n} {unit0}  "
                     f"1/{n}")
            _init_win, _init_seen = [], set()
            for w in occs:
                if w["word"] not in _init_seen:
                    _init_seen.add(w["word"])
                    _init_win.append(w)
                    if len(_init_win) == max_rows:
                        break
            for j, w in enumerate(_init_win):
                y_en = PANEL_Y + 60 + j * ROW_H
                y_zh = y_en + 42
                phon = w.get("phonetic", "")
                gloss = w.get("gloss", "")
                is_phrase = w.get("is_phrase", False)
                st_en0 = "VEC" if j == 0 else "VE"
                st_ct0 = "VWctCur" if j == 0 else "VWct"
                st_zh0 = "VWzhCur" if j == 0 else "VWzh"
                L.append(f"Dialogue: 0,{a0},{b0},{st_en0},,0,0,0,,"
                         f"{{\\pos({PANEL_L},{y_en})\\an1}}{w['word']}")
                L.append(f"Dialogue: 0,{a0},{b0},{st_ct0},,0,0,0,,"
                         f"{{\\pos({PANEL_R},{y_en})\\an3}}×{w['count']}")
                phon_str = f" /{phon}/" if phon and not is_phrase else ""
                L.append(f"Dialogue: 0,{a0},{b0},{st_zh0},,0,0,0,,"
                         f"{{\\pos({PANEL_L},{y_zh})\\an1}}{gloss}{phon_str}")
        seen_total = set()
        for i, o in enumerate(occs):
            # Each occurrence window starts exactly when its word is spoken.
            a = _ass_time(o["start"])
            b = _ass_time(occs[i + 1]["start"] if i + 1 < len(occs) else total)
            seen_total.add(o["word"])
            # 4-row window: 2 before + current + 1 after
            before, _seen_b = [], set()
            for w in reversed(occs[:i]):
                if w["word"] != o["word"] and w["word"] not in _seen_b:
                    _seen_b.add(w["word"])
                    before.append(w)
                    if len(before) == 2:
                        break
            before.reverse()
            after, _seen_a = [], set()
            for w in occs[i + 1:]:
                if w["word"] != o["word"] and w["word"] not in _seen_a:
                    _seen_a.add(w["word"])
                    after.append(w)
                    if len(after) == 1:
                        break
            win = before + [o] + after
            cur_j = len(before)
            hdr_txt = "本集生詞" if traditional else "本集生词"
            unit_txt = "個" if traditional else "个"
            L.append(f"Dialogue: 0,{a},{b},VH,,0,0,0,,"
                     f"{{\\pos({PANEL_L},{PANEL_Y + 20})\\an1}}{hdr_txt} {n} {unit_txt}  "
                     f"{len(seen_total)}/{n}")
            for j, w in enumerate(win):
                is_cur = (j == cur_j)
                y_en = PANEL_Y + 60 + j * ROW_H
                y_zh = y_en + 42
                word = w["word"]
                phon = w.get("phonetic", "")
                gloss = w.get("gloss", "")
                count = w["count"]
                is_phrase = w.get("is_phrase", False)
                # EN line: word only (phonetic moved to ZH line per 2026-10-17 user request)
                st_en = "VEC" if is_cur else "VE"
                L.append(f"Dialogue: 0,{a},{b},{st_en},,0,0,0,,"
                         f"{{\\pos({PANEL_L},{y_en})\\an1}}{word}")
                # xn (right)
                st_ct = "VWctCur" if is_cur else "VWct"
                L.append(f"Dialogue: 0,{a},{b},{st_ct},,0,0,0,,"
                         f"{{\\pos({PANEL_R},{y_en})\\an3}}×{count}")
                # ZH line: gloss + phonetic (so long phonetics don't overlap ×N)
                phon_str = f" /{phon}/" if phon and not is_phrase else ""
                st_zh = "VWzhCur" if is_cur else "VWzh"
                L.append(f"Dialogue: 0,{a},{b},{st_zh},,0,0,0,,"
                         f"{{\\pos({PANEL_L},{y_zh})\\an1}}{gloss}{phon_str}")
    else:
        hdr_txt = "本集生詞" if traditional else "本集生词"
        unit_txt = "個" if traditional else "个"
        L.append(f"Dialogue: 0,{_ass_time(0)},{_ass_time(total)},VH,,0,0,0,,"
                 f"{{\\pos(500,{PANEL_Y + 28})}}{hdr_txt} {n} {unit_txt}")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def audit_ass_coverage(ass_path: str, total: float, thresh: float = 0.3,
                       panel_styles: tuple | None = None,
                       sub_style: str = "EN"):
    """Full-duration coverage audit (SKILL.md §7, 2026-10-20 user rule).

    Returns (panel_gaps, subtitle_gaps): lists of (start, end) spans in
    [0, total] with NO vocab-panel event / NO EN subtitle event. Any panel
    gap is a defect. Subtitle gaps are normal between sentences; review
    any that overlap speech. Run on every episode ASS before composing,
    and also scan the rendered file's panel band — ASS alone once let a
    19.7s head gap ship."""
    def _sec(t):
        h, m, s = t.split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    if panel_styles is None:
        panel_styles = ("VH", "VE", "VEC", "VWzh", "VWzhCur", "VWct",
                        "VWctCur")
    panel, subs = [], []
    for line in open(ass_path, encoding="utf-8"):
        if not line.startswith("Dialogue:"):
            continue
        p = line.split(",", 9)
        a, b, style = _sec(p[1]), _sec(p[2]), p[3]
        if style in panel_styles:
            panel.append((a, b))
        elif style == sub_style:
            subs.append((a, b))

    def _gaps(ivs):
        out, cur = [], 0.0
        for a, b in sorted(ivs):
            if a - cur > thresh:
                out.append((round(cur, 2), round(a, 2)))
            cur = max(cur, b)
        if total - cur > thresh:
            out.append((round(cur, 2), round(total, 2)))
        return out
    return _gaps(panel), _gaps(subs)


def make_panel_bg(out_path: str):
    from PIL import Image
    img = Image.new("RGBA", (W, PANEL_H), (10, 12, 18, 200))
    img.save(out_path)


def prepare_source(source: str, out_path: str, logo_box: tuple = (1110, 10, 1280, 180),
                   name_end: float = 20.0, crop: tuple = (150, 0, 980, 551)) -> str:
    """Prepare source with two-part logo removal (SKILL.md 9b).

    0..name_end (name titles visible): NO crop, logo removed via OpenCV
    inpainting (TELEA). Names stay fully visible.
    After name_end: symmetric crop to exclude logo.
    Both parts scaled to 1080x608 and concatenated.
    logo_box: (x1,y1,x2,y2) of burned-in logo in 1280x720 source.
    crop: (x,y,w,h) in 1280x720 space. y=0 keeps heads fully visible
    (2026-10-17 fix: y=85 was cutting off speakers' heads).
    Input is normalized to 1280x720 first so logo_box/crop stay valid
    regardless of source resolution (2026-10-17 fix).
    Returns out_path.
    """
    import cv2
    import numpy as np
    import tempfile
    workdir = os.path.abspath(os.path.dirname(out_path) or ".")
    out_path = os.path.abspath(out_path)
    # Normalize input to 1280x720: logo_box and crop are defined in this
    # coordinate space. Without this, a 1920x1080 source breaks
    # cv2.inpaint (mask size mismatch) and shifts the crop.
    _norm = None
    cap0 = cv2.VideoCapture(source)
    _iw = int(cap0.get(cv2.CAP_PROP_FRAME_WIDTH))
    _ih = int(cap0.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap0.release()
    if (_iw, _ih) != (1280, 720):
        _norm = os.path.join(workdir, "_src_norm.mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", source,
                        "-vf", "scale=1280:720,setsar=1",
                        *_vcodec_args(18),
                        "-c:a", "aac", _norm], check=True)
        source = _norm
    # Use workdir for temp files (not /tmp which is a small tmpfs)
    part1 = os.path.join(workdir, "_src_part1.mp4")
    part2 = os.path.join(workdir, "_src_part2.mp4")
    cap = cv2.VideoCapture(source)
    fps = cap.get(cv2.CAP_PROP_FPS)
    x1, y1, x2, y2 = logo_box
    mask = np.zeros((720, 1280), dtype=np.uint8)
    mask[y1:y2, x1:x2] = 255
    # GPU-first (2026-11-19): pipe raw inpainted frames straight to
    # ffmpeg NVENC instead of writing a lossy mp4v intermediate with
    # cv2.VideoWriter (CPU-only; standard OpenCV has no NVENC/CUDA).
    # cv2.inpaint itself is CPU-only, but the encode is now GPU and
    # the lossy intermediate is gone.
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error",
         "-f", "rawvideo", "-pix_fmt", "bgr24",
         "-s", "1280x720", "-r", str(fps), "-i", "-",
         "-i", source, "-t", str(name_end),
         "-map", "0:v", "-map", "1:a",
         "-vf", "scale=1080:608,setsar=1",
         *_vcodec_args(18),
         "-c:a", "aac", part1],
        stdin=subprocess.PIPE)
    for _ in range(int(fps * name_end)):
        ret, frame = cap.read()
        if not ret:
            break
        proc.stdin.write(cv2.inpaint(frame, mask, 3, cv2.INPAINT_TELEA).tobytes())
    cap.release()
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg NVENC pipe encode failed (logo inpaint)")
    cx, cy, cw, ch = crop
    subprocess.run(["ffmpeg", "-y", "-v", "error",
                    "-ss", str(name_end), "-i", source,
                    "-vf", f"crop={cw}:{ch}:{cx}:{cy},scale=1080:608,setsar=1",
                    *_vcodec_args(18),
                    "-c:a", "aac", part2], check=True)
    lst = os.path.join(workdir, "_src_list.txt")
    with open(lst, "w") as f:
        f.write(f"file '{part1}'\nfile '{part2}'\n")
    # Use concat filter (not demuxer) to fix timestamps correctly
    subprocess.run(["ffmpeg", "-y", "-v", "error",
                    "-i", part1, "-i", part2,
                    "-filter_complex", "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[outv][outa]",
                    "-map", "[outv]", "-map", "[outa]",
                    *_vcodec_args(18),
                    "-c:a", "aac", out_path], check=True)
    for p in (part1, part2, lst):
        if os.path.exists(p):
            os.remove(p)
    if _norm and os.path.exists(_norm):
        os.remove(_norm)
    return out_path


def fix_overlaps(segments: list[dict]) -> list[dict]:
    """Clamp overlapping subtitle time ranges.

    YouTube auto-subs often have end > next start, causing two subtitles
    to display simultaneously. This sets each segment's end to the next
    segment's start, so each translation shows exactly once.
    (Added 2026-10-17: user reported duplicate overlapping subtitles.)
    """
    for i in range(len(segments) - 1):
        if segments[i]["end"] > segments[i + 1]["start"]:
            segments[i]["end"] = segments[i + 1]["start"]
    return segments


def compose(source: str, segments: list[dict], vocab: list[dict],
            out_path: str, total: float | None = None,
            preset: str | None = None, traditional: bool = False,
            pre_cropped: bool = False):
    """Assemble the final vertical video. segments need 'zh' keys.

    pre_cropped: source already 1080x608 (via prepare_source()); skip
    the internal symmetric crop.
    NOTE: burned-in logos are removed via prepare_source() (inpainting
    for name segment, symmetric crop after) -- NOT blurred. See 9a/9b.
    """
    preset = preset or os.environ.get("CLIP2VERTICAL_PRESET", "medium")
    missing = sum(1 for v in vocab if not v.get("gloss"))
    if missing:
        raise RuntimeError(
            f"{missing}/{len(vocab)} vocab words have no Chinese gloss. "
            "The vocab panel must be bilingual (word + Chinese gloss + "
            "count). Fill the glosses with gloss_vocab() before composing; "
            "refusing to render an English-only panel.")
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", source],
        capture_output=True, text=True)
    src_dur = float(r.stdout.strip())
    total = total or src_dur

    workdir = os.path.dirname(out_path)
    ass_path = os.path.join(workdir, "_compose.ass")
    panel_path = os.path.join(workdir, "_panel.png")
    build_ass(segments, vocab, total, ass_path, traditional=traditional)
    # v12: no panel background (user: 生词界面不要有背景底色)

    # v12: symmetric crop (150px each side) unless pre_cropped via prepare_source()
    _crop = "" if pre_cropped else "crop=980:551:150:85,"
    vf = (
        f"[0:v]{_crop}scale=1080:608,setsar=1,fps=30[v];"
        f"[v]pad=1080:1920:0:{VID_Y}:color=0x0A0E1A[vp];"  # §27f: same deep bg as teaching/practice/review cards, no frosted/black
        f"[vp]subtitles={ass_path}:fontsdir=/usr/share/fonts,format=yuv420p[out]"
    )
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-i", source,
           "-filter_complex", vf,
           "-map", "[out]", "-map", "0:a?",
           *_vcodec_args(20, preset),
           "-pix_fmt", "yuv420p", "-r", "30",
           "-c:a", "aac", "-b:a", "128k",
           "-t", f"{total:.3f}", "-movflags", "+faststart", out_path]
    subprocess.run(cmd, check=True)
    return out_path


if __name__ == "__main__":
    # compose.py source.mp4 segments.json vocab.json out.mp4
    segs = json.load(open(sys.argv[2], encoding="utf-8"))
    vocab = json.load(open(sys.argv[3], encoding="utf-8"))
    print(compose(sys.argv[1], segs, vocab, sys.argv[4]))


# ======================================================================
# SECTION: screen — opening-logo trim helpers + content screening
# ======================================================================
"""Helpers for the two mandatory pre-compose gates.

1. Opening logos: extract_first_frames() dumps frames at t=0/0.1/0.15/0.5/
   1/2/3/4/5 for visual inspection; trim_opening() cuts N seconds and
   shifts segment timestamps.
2. Content screening: flag_sensitive() is a keyword pre-filter only — the
   agent MUST still read every segment and cut anything with negative
   remarks about China (or otherwise unsuitable for a mainland audience).
"""
import subprocess as _sp

SENSITIVE_HINTS = (
    "tiananmen", "taiwan independence", "falun", "uyghur", "xinjiang camp",
)


def extract_first_frames(video: str, out_dir: str,
                         times=(0, 0.1, 0.15, 0.5, 1, 2, 3, 4, 5)):
    """Dump small frames for opening-logo inspection. Returns paths."""
    import os
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    for t in times:
        p = os.path.join(out_dir, f"head_{t}.png")
        _sp.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", video,
                 "-frames:v", "1", "-vf", "scale=360:640", p], check=True)
        paths.append(p)
    return paths


def trim_opening(video: str, seconds: float, segments: list, out_video: str):
    """Cut `seconds` off the front; shift segment/word timestamps.

    Returns the shifted segment list. Word timestamps shift too.
    """
    _sp.run(["ffmpeg", "-y", "-v", "error", "-ss", str(seconds), "-i", video,
             *_vcodec_args(18),
             "-c:a", "aac", out_video], check=True)
    out = []
    for s in segments:
        ns, ne = round(s["start"] - seconds, 2), round(s["end"] - seconds, 2)
        if ne <= 0.05:
            continue
        s2 = dict(s)
        s2["start"], s2["end"] = max(ns, 0), ne
        if s2.get("words"):
            s2["words"] = [dict(w, start=max(round(w["start"] - seconds, 2), 0),
                                end=max(round(w["end"] - seconds, 2), 0))
                           for w in s["words"]]
        out.append(s2)
    return out


def cut_ranges(video: str, segments: list, ranges: list, out_video: str):
    """Cut [(start, end)] ranges (sensitive content) from video + subtitles.

    Ranges must be sorted and non-overlapping. Returns shifted segments.
    """
    if not ranges:
        raise ValueError("no ranges to cut")
    import os
    # build a select filter keeping everything outside the ranges
    cond = "+".join(f"between(t,{a},{b})" for a, b in ranges)
    tmp_v = out_video + ".tmp.mp4"
    _sp.run(["ffmpeg", "-y", "-v", "error", "-i", video,
             "-vf", f"select='not({cond})',setpts=N/FRAME_RATE/TB",
             "-af", f"aselect='not({cond})',asetpts=N/SR/TB",
             *_vcodec_args(18),
             "-c:a", "aac", tmp_v], check=True)
    os.replace(tmp_v, out_video)
    # shift subtitles: subtract total cut time before each segment start
    cuts = sorted(ranges)
    out = []
    for s in segments:
        a, b = s["start"], s["end"]
        if any(ca < b and cb > a for ca, cb in cuts):
            continue  # segment touched a cut range: drop it
        shift = sum(cb - ca for ca, cb in cuts if cb <= a)
        s2 = dict(s)
        s2["start"], s2["end"] = round(a - shift, 2), round(b - shift, 2)
        if s2.get("words"):
            s2["words"] = [dict(w, start=round(w["start"] - shift, 2),
                                end=round(w["end"] - shift, 2))
                           for w in s["words"]]
        out.append(s2)
    return out


def _nearest_end(segments: list, t: float) -> float:
    return min(segments, key=lambda s: abs(s["end"] - t))["end"]


def split_episodes(total: float, segments: list, ep_len: float = 59 * 60,
                   min_last: float = 2 * 60, hard_cap: float = 60 * 60):
    """Split a long video into episode (start, end) ranges in seconds.

    Rule (user, 2026-10-20 — SKILL.md section 12): decide the episode
    COUNT first, then divide the total duration EVENLY. Never fill the
    early episodes to the cap and leave a stub at the end.

    - n = ceil(total / ep_len); if n == 1: returns [(0, total)].
    - Per-episode target = total / n. Cuts snap to subtitle segment
      boundaries — never mid-sentence: each cut is the segment end
      nearest the cumulative target (target, 2*target, ...).
      Example: 121 min -> n = 3 -> about 40.3 min per episode.
    - These cuts are STARTING POINTS only: the agent must read the
      transcript around each cut and delay it (guide: <= ~60 s) to where
      the speaker's topic/answer actually completes (SKILL.md section 12,
      smooth cuts). Never chop a speaker off mid-thought.
    Returns [(start_sec, end_sec), ...].
    """
    import math as _math
    n = _math.ceil(total / ep_len)
    if n <= 1:
        return [(0.0, total)]
    step = total / n
    bounds = [0.0]
    for k in range(1, n):
        cut = _nearest_end(segments, k * step)
        if cut <= bounds[-1]:  # no valid cut ahead; force to target
            cut = k * step
        bounds.append(cut)
    bounds.append(total)
    return [(bounds[i], bounds[i + 1]) for i in range(n)]


def flag_sensitive(segments: list) -> list:
    """Keyword pre-filter only. The agent must still read everything."""
    hits = []
    for i, s in enumerate(segments):
        low = s["text"].lower()
        if any(h in low for h in SENSITIVE_HINTS):
            hits.append(i)
    return hits


# ======================================================================
# SECTION: cover — 3:4 + 4:3 cover generation
# ======================================================================
"""Generate both cover ratios from a clean interview frame.

make_covers(frame_png, title_lines, kicker, subline, badge, out_dir)
writes cover_34.png (1080x1440) and cover_43.png (1200x900).
"""


def _cover_text(draw, W, y, s, size, fill, font_path, stroke=0):
    from PIL import ImageFont
    f = _cjk_font(font_path, size)
    bb = draw.textbbox((0, 0), s, font=f)
    w = bb[2] - bb[0]
    draw.text(((W - w) / 2, y), s, font=f, fill=fill,
              stroke_width=stroke, stroke_fill=(0, 0, 0))


def make_covers(frame_png: str, title_lines: list, kicker: str,
                subline: str, badge: str, out_dir: str,
                font_bold: str = None, font_reg: str = None):
    """Build cover_34.png and cover_43.png. Returns both paths."""
    import os
    from PIL import Image, ImageDraw, ImageFilter
    fb = font_bold or "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    fr = font_reg or "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    src = Image.open(frame_png).convert("RGB")
    # v13: no corner blur - source already clean (symmetric crop removed logo)
    os.makedirs(out_dir, exist_ok=True)

    def base(W, H, fg_w, fg_h, fg_y):
        bg = src.resize((W, H), Image.LANCZOS).filter(
            ImageFilter.GaussianBlur(40))
        bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.35)
        img = bg.copy()
        # v2 2026-10-31 (user review: heads stretched): foreground MUST
        # keep the source aspect — scale by ONE factor to COVER the
        # fg box, then center-crop the overflow. Never resize(w, h)
        # directly: a 1150x1080 person crop stretched to 1080x608 is
        # 1.67x horizontal stretch (the v1 cover defect). For a 16:9
        # source frame the cover crop is ~lossless (scale 0.563/0.521,
        # <=1 px cropped).
        sw, sh = src.size
        s = max(fg_w / sw, fg_h / sh)
        nw, nh = round(sw * s), round(sh * s)
        scaled = src.resize((nw, nh), Image.LANCZOS)
        x0, y0 = (nw - fg_w) // 2, (nh - fg_h) // 2
        fg = scaled.crop((x0, y0, x0 + fg_w, y0 + fg_h))
        img.paste(fg, ((W - fg_w) // 2, fg_y))
        return img

    # ---- 3:4 ----
    W, H = 1080, 1440
    img = base(W, H, 1080, 608, 560)
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(560):
        d.rectangle([0, y, W, y + 1],
                    fill=(0, 0, 0, int(215 * (1 - y / 560) ** 1.1)))
    for y in range(1168, H):
        d.rectangle([0, y, W, y + 1],
                    fill=(0, 0, 0, int(200 * (y - 1168) / 272)))
    _cover_text(d, W, 110, kicker, 44, (255, 215, 0), fb)
    _cover_text(d, W, 200, title_lines[0], 92, (255, 255, 255), fb, 3)
    if len(title_lines) > 1:
        _cover_text(d, W, 320, title_lines[1], 92, (255, 215, 0), fb, 3)
    _cover_text(d, W, 445, subline, 48, (255, 255, 255), fr)
    _cover_text(d, W, 1300, badge, 52, (255, 255, 255), fr)
    p34 = os.path.join(out_dir, "cover_34.png")
    img.save(p34)

    # ---- 4:3 ----
    W, H = 1200, 900
    img = base(W, H, 1000, 562, 260)
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(260):
        d.rectangle([0, y, W, y + 1],
                    fill=(0, 0, 0, int(215 * (1 - y / 260) ** 1.1)))
    _cover_text(d, W, 40, kicker, 36, (255, 215, 0), fb)
    _cover_text(d, W, 95, "，".join(title_lines), 54,
                (255, 255, 255), fb, 2)
    _cover_text(d, W, 175, subline, 38, (255, 255, 255), fr)
    # 4:3 carries the same elements as 3:4 (§11): white subtitle +
    # account badge. Badge sits in the strip below the photo
    # (photo ends y=822, canvas H=900); no re-composition.
    _cover_text(d, W, 838, badge, 36, (255, 255, 255), fr)
    p43 = os.path.join(out_dir, "cover_43.png")
    img.save(p43)
    return p34, p43


# ======================================================================
# SECTION: build_exam_words — ECDICT -> exam_words.json (one-time setup)
# ======================================================================
"""Download ECDICT and build exam_words.json.

ECDICT tags used: 'gk' (high-school/高考 baseline), 'cet4', 'cet6',
'ielts'. Also builds inflection->lemma map from the 'exchange' field
(~50k).
"""


def build_exam_words(out_path: str = "exam_words.json",
                     ecdict_url: str = "https://github.com/skywind3000/"
                     "ECDICT/raw/master/ecdict.csv"):
    import csv
    import json
    import os
    import urllib.request
    tmp = "/tmp/ecdict.csv"
    if not os.path.exists(tmp):
        print("downloading ECDICT (~66MB)...", flush=True)
        urllib.request.urlretrieve(ecdict_url, tmp)
    gk, zk, cet4, cet6, ielts = set(), set(), set(), set(), set()
    down, up = {}, {}  # down: inflection->lemma (from base entries)
    # up: inflection->lemma (from the inflected entry's own "0:" pointer)
    with open(tmp, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            w = (row.get("word") or "").strip().lower()
            if not w:
                continue
            tags = set((row.get("tag") or "").lower().split())
            if "gk" in tags:
                gk.add(w)
            if "zk" in tags:
                zk.add(w)
            if "cet4" in tags:
                cet4.add(w)
            if "cet6" in tags:
                cet6.add(w)
            if "ielts" in tags:
                ielts.add(w)
            # ECDICT exchange semantics: "0:X" on entry w means w is an
            # inflected form whose lemma is X; "k:Y" (k in p/d/i/3/s/r/t)
            # on entry w means Y is an inflection OF w. (An earlier build
            # had these directions mixed, producing base->inflection junk.)
            for ex in (row.get("exchange") or "").split("/"):
                if ":" not in ex:
                    continue
                kind, form = ex.split(":", 1)
                form = form.strip().lower()
                if not form:
                    continue
                if kind == "0":
                    up[w] = form
                else:
                    down.setdefault(form, w)
    lemma = {**down, **up}  # explicit "0:" pointers win
    lemma = {k: v for k, v in lemma.items() if k != v}
    json.dump({"gk": sorted(gk), "zk": sorted(zk), "cet4": sorted(cet4),
               "cet6": sorted(cet6), "ielts": sorted(ielts), "lemma": lemma},
              open(out_path, "w", encoding="utf-8"))
    print(f"wrote {out_path}: gk={len(gk)} zk={len(zk)} cet4={len(cet4)} "
          f"cet6={len(cet6)} ielts={len(ielts)} lemma={len(lemma)}",
          flush=True)
    return out_path

# ======================================================================
# SECTION: excel + outro — fan-group vocab Excel and 4s end card
# ======================================================================
"""Excel vocab list (named after the video title) for the fan group,
and a 4-second end card inviting viewers to join the group to get it.

Episode rule: content <= 55 min per episode + 4 s outro, total < 59 min.
"""


def sanitize_filename(s: str) -> str:
    import re
    s = re.sub(r'[\\\\/:*?"<>|]', "_", s).strip().rstrip(".")
    return s[:80] or "video"


def make_vocab_excel(vocab: list, title: str, out_dir: str) -> str:
    """Write {sanitized title}.xlsx — 序号 | 单词 | 中文释义 | 出现次数."""
    import os
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, sanitize_filename(title) + ".xlsx")
    wb = Workbook()
    ws = wb.active
    ws.title = "生词清单"
    ws.append(["序号", "单词", "中文释义", "出现次数"])
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF", size=12)
        cell.fill = PatternFill("solid", fgColor="1F3864")
        cell.alignment = Alignment(horizontal="center", vertical="center")
    for i, v in enumerate(vocab, 1):
        ws.append([i, v["word"], v.get("gloss", ""), v["count"]])
    ws.column_dimensions["A"].width = 8
    ws.column_dimensions["B"].width = 24
    ws.column_dimensions["C"].width = 32
    ws.column_dimensions["D"].width = 12
    ws.row_dimensions[1].height = 24
    for row in ws.iter_rows(min_row=2, max_col=4):
        row[0].alignment = Alignment(horizontal="center")
        row[3].alignment = Alignment(horizontal="center")
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    wb.save(path)
    return path


def make_outro_card(vocab_count: int, out_png: str, badge: str = "",
                    W: int = 1080, H: int = 1920,
                    traditional: bool = False, source_line: str = ""):
    """4-second end card: join the fan group to get the vocab Excel."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    fb = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    fr = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    img = Image.new("RGB", (W, H), (8, 14, 38))
    d = ImageDraw.Draw(img)
    for y in range(H):
        r = int(8 + (26 - 8) * y / H); g = int(14 + (44 - 14) * y / H)
        b = int(38 + (96 - 38) * y / H)
        d.line([(0, y), (W, y)], fill=(r, g, b))
    # gold speech bubble icon (brand echo)
    d = ImageDraw.Draw(img, "RGBA")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([340, 380, 740, 700], fill=(255, 200, 70, 30))
    img = Image.alpha_composite(img.convert("RGBA"),
                                glow.filter(ImageFilter.GaussianBlur(40))
                                ).convert("RGB")
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([390, 480, 690, 660], radius=45, fill=(255, 200, 70))
    d.polygon([(470, 650), (440, 720), (530, 650)], fill=(255, 200, 70))
    f = _cjk_font(fb, 64)
    bb = d.textbbox((0, 0), "群", font=f)
    d.text(((W - (bb[2] - bb[0])) / 2, 530), "群", font=f, fill=(12, 18, 44))

    def tc(y, s, size, fill, fp=fb):
        f2 = _cjk_font(fp, size)
        bb2 = d.textbbox((0, 0), s, font=f2)
        d.text(((W - (bb2[2] - bb2[0])) / 2, y), s, font=f2, fill=fill)
    if traditional:
        tc(800, "加入粉絲群", 110, (255, 200, 70))
        tc(960, "領取本集生詞清單", 72, (255, 255, 255))
        tc(1070, f"{vocab_count} 個生詞 · 中英對照 Word", 48,
           (255, 200, 70), fr)
    else:
        tc(800, "加入粉丝群", 110, (255, 200, 70))
        tc(960, "领取本集生词清单", 72, (255, 255, 255))
        tc(1070, f"{vocab_count} 个生词 · 中英对照 Word", 48,
           (255, 200, 70), fr)
    if badge:
        tc(H - 220, badge, 52, (255, 255, 255), fr)
    if source_line:
        tc(H - 120, source_line, 30, (150, 160, 175), fr)
    img.save(out_png)
    return out_png


def make_outro(vocab_count: int, out_mp4: str, badge: str = "",
               duration: float = 4.0, fps: int = 30,
               traditional: bool = False, source_line: str = "") -> str:
    """Render the 4 s end card to mp4 (with silent audio for concat)."""
    import subprocess
    png = out_mp4 + ".card.png"
    make_outro_card(vocab_count, png, badge, traditional=traditional,
                    source_line=source_line)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(fps),
         "-i", png, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
         "-t", str(duration), *_vcodec_args(20), "-pix_fmt", "yuv420p",
         "-r", str(fps), "-c:a", "aac", "-shortest", out_mp4],
        check=True)
    return out_mp4


def append_outro(main_mp4: str, outro_mp4: str, out_mp4: str) -> str:
    """Concatenate main video + 4 s outro. Returns out_mp4."""
    import subprocess
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", main_mp4, "-i", outro_mp4,
         "-filter_complex",
         "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[outv][outa]",
         "-map", "[outv]", "-map", "[outa]", *_vcodec_args(20), "-c:a", "aac",
         "-movflags", "+faststart", out_mp4],
        check=True)
    return out_mp4


def make_source_card(source_name: str, out_png: str,
                     W: int = 1080, H: int = 1920,
                     traditional: bool = False) -> str:
    """2-second full-screen source card: declares the video source AND the
    educational purpose. Shown as a dedicated card, NOT a small overlay."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    fb = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    fr = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    img = Image.new("RGB", (W, H), (8, 14, 38))
    d = ImageDraw.Draw(img)
    for y in range(H):
        r = int(8 + (26 - 8) * y / H); g = int(14 + (44 - 14) * y / H)
        b = int(38 + (96 - 38) * y / H)
        d.line([(0, y), (W, y)], fill=(r, g, b))
    # gold speech bubble icon (brand echo)
    d = ImageDraw.Draw(img, "RGBA")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([340, 380, 740, 700], fill=(255, 200, 70, 30))
    img = Image.alpha_composite(img.convert("RGBA"),
                                glow.filter(ImageFilter.GaussianBlur(40))
                                ).convert("RGB")
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([390, 480, 690, 660], radius=45, fill=(255, 200, 70))
    d.polygon([(470, 650), (440, 720), (530, 650)], fill=(255, 200, 70))

    def tc(y, s, size, fill, fp=fb):
        f2 = _cjk_font(fp, size)
        bb2 = d.textbbox((0, 0), s, font=f2)
        d.text(((W - (bb2[2] - bb2[0])) / 2, y), s, font=f2, fill=fill)
    if traditional:
        tc(800, "視頻來源", 72, (255, 255, 255), fr)
        tc(900, source_name, 96, (255, 200, 70))
        tc(1080, "本視頻僅作英語學習教育用途", 54, (255, 255, 255), fr)
        tc(1180, "中英逐句翻譯 · 生詞精講", 48, (255, 200, 70), fr)
    else:
        tc(800, "视频来源", 72, (255, 255, 255), fr)
        tc(900, source_name, 96, (255, 200, 70))
        tc(1080, "本视频仅作英语学习教育用途", 54, (255, 255, 255), fr)
        tc(1180, "中英逐句翻译 · 生词精讲", 48, (255, 200, 70), fr)
    img.save(out_png)
    return out_png


def make_source_intro(source_name: str, out_mp4: str,
                      duration: float = 2.0, fps: int = 30,
                      traditional: bool = False) -> str:
    """Render the 2 s source card to mp4 (with silent audio for concat)."""
    import subprocess
    png = out_mp4 + ".card.png"
    make_source_card(source_name, png, traditional=traditional)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(fps),
         "-i", png, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
         "-t", str(duration), *_vcodec_args(20), "-pix_fmt", "yuv420p",
         "-r", str(fps), "-c:a", "aac", "-shortest", out_mp4],
        check=True)
    return out_mp4


def concat_mp4s(parts: list[str], out_mp4: str) -> str:
    """Concatenate N mp4s in order (e.g. source card + main + outro)."""
    import subprocess
    inputs, filt = [], []
    for i, p in enumerate(parts):
        inputs += ["-i", p]
        filt.append(f"[{i}:v][{i}:a]")
    filt.append(f"concat=n={len(parts)}:v=1:a=1[outv][outa]")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error"] + inputs +
        ["-filter_complex", "".join(filt),
         "-map", "[outv]", "-map", "[outa]", *_vcodec_args(20), "-c:a", "aac",
         "-movflags", "+faststart", out_mp4],
        check=True)
    return out_mp4


def crop_speaker(source: str, start: float, dur: float,
                 crop_x: int, crop_y: int, crop_w: int = 640,
                 crop_h: int = 360, out_path: str = "",
                 preset: str | None = None) -> str:
    """Extract a tight per-speaker crop from the source video.

    For dynamic speaker switching (§9a): each speaker gets a tight 16:9
    crop that excludes burned-in logos by framing (NOT by blurring).
    Example (1280x720 source, Korea Society):
      Jensen (left):  crop_x=0,   crop_y=200
      Juju (right):   crop_x=640, crop_y=200
    Both are 640x360, scaled to 1080x608 for the vertical layout.
    """
    import subprocess
    preset = preset or os.environ.get("CLIP2VERTICAL_PRESET", "medium")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error",
         "-ss", str(start), "-i", source, "-t", str(dur),
         "-vf", f"crop={crop_w}:{crop_h}:{crop_x}:{crop_y},scale=1080:608",
         *_vcodec_args(20, preset),
         "-c:a", "aac", "-b:a", "128k", out_path],
        check=True)
    return out_path


def assemble_dynamic(timeline: list[dict], out_path: str) -> str:
    """Assemble dynamic speaker-switching video from a timeline.

    timeline: [{start, dur, crop_x, crop_y, tmp}, ...] — each entry is
    rendered via crop_speaker() then concatenated in order.
    The result switches framing to whoever is speaking (vivid, dynamic).
    """
    import subprocess
    import tempfile
    import os as _os
    parts = []
    tmpdir = tempfile.mkdtemp(prefix="dyn_")
    try:
        for i, seg in enumerate(timeline):
            part = _os.path.join(tmpdir, f"part_{i:04d}.mp4")
            crop_speaker(seg["source"], seg["start"], seg["dur"],
                         seg["crop_x"], seg.get("crop_y", 200),
                         out_path=part)
            parts.append(part)
        return concat_mp4s(parts, out_path)
    finally:
        import shutil
        shutil.rmtree(tmpdir, ignore_errors=True)


def check_redistribution(url: str) -> dict:
    """Check whether the source explicitly prohibits rebroadcasting.

    Fetches video metadata (title/description/license) and scans for
    explicit no-reuse statements. Returns a dict; if result['ok'] is
    False, the caller MUST refuse to generate and notify the user.

    This is a heuristic — it catches explicit prohibitions, not a legal
    clearance. When in doubt, ask the user.
    """
    import subprocess
    import re
    import shutil
    import sys
    result = {"ok": True, "license": "", "flags": [], "title": ""}
    ytdlp = (shutil.which("yt-dlp")
             or os.path.join(os.path.dirname(sys.executable), "yt-dlp"))
    try:
        r = subprocess.run(
            [ytdlp, "--no-warnings", "--dump-json", "--no-download",
             "--extractor-args", "youtube:player_client=android", url],
            capture_output=True, text=True, timeout=90)
        if r.returncode != 0:
            result["flags"].append("metadata_unavailable")
            return result  # cannot verify; caller decides (default: warn)
        import json as _json
        meta = _json.loads(r.stdout)
    except Exception as e:  # noqa: BLE001
        result["flags"].append(f"metadata_error: {e}")
        return result
    result["title"] = meta.get("title", "")
    result["license"] = meta.get("license", "")
    text = f"{meta.get('title', '')}\n{meta.get('description', '')}"
    patterns = [
        r"禁止.{0,6}转[载播]", r"不得转[载播]", r"未经.{0,8}不得",
        r"no\s*re-?upload", r"do\s*not\s*re-?upload",
        r"no\s*re-?broadcast", r"prohibited.*re-?distribut",
        r"all\s*rights\s*reserved.{0,40}no.*use",
    ]
    for pat in patterns:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            result["flags"].append(f"explicit_prohibition: {m.group(0)[:60]}")
    if result["flags"]:
        result["ok"] = False
    return result


# ======================================================================
# SECTION: landscape — 1920x1080 horizontal scheme (2026-10-21 user rule)
# ======================================================================
"""Landscape layout, parallel to the vertical one (SKILL.md §9L).

The vertical functions above are NOT touched. Landscape has its own
build_ass / compose / outro with its own geometry:

- Canvas 1920x1080. LEFT region (x 0..1150) = the source frame fitted
  WHOLE (never cropped — the speaker stays complete), centered on a
  near-black background. RIGHT column (x 1150..1920) = vocab panel.
- Panel: header 本集生词 N 个 + progress i/N, divider, 5-row window of
  distinct words ordered by most-recent occurrence, current word LAST
  (bottom row) and gold (EN+ZH+xn) with a gold background bar (LBar)
  centred on the current row's content. Under each gloss, a dots row
  shows occurrence progress (filled gold = already spoken, hollow =
  left). Panel geometry (v4, user-approved 2026-11-30): row pitch 144,
  row 1 EN y=200; within a row ZH at y_en+48, dots at y_en+80.
- Subtitles: centered on the FULL frame (x=960), fixed positions EN
  (960,964) / ZH (960,1042) [measured ink tops 939/1020, 13 px gap],
  one clause per card, single line each — callers pre-split segments
  to fit (EN dwidth ≤33.75, ZH ≤19.0); multi-line shift arithmetic is
  retired. EN 96 / ZH 80 (v3, user-approved 2026-11-30): an EN line
  whose libass-rendered width exceeds 1840 px gets a per-line {\fs}
  (76-93, fs = 96*1840/width*0.98) so it still fits on one line.
"""
LW, LH = 1920, 1080
LPANEL_X = 1150            # panel column start; video area is 0..1150
LPANEL_L = 1200            # panel text left edge
LPANEL_R = 1870            # panel right edge (xn column)
LROW_H = 144               # landscape panel row height, v4 (was 150)
LSUB_CX = 960              # subtitle center x = middle of full frame
EN_POS, ZH_POS = 964, 1042  # subtitle centers; measured ink tops 939/1020
# --- v4 panel / {\fs} / LBar constants (user-approved 2026-11-30) ---
LPANEL_ZH_OFF = 48         # gloss y = y_en + 48 (was 39)
LPANEL_DOTS_OFF = 74       # dots y = y_en + 74 (2026-12-13; ink +57..+70)
LEN_LIMIT = 1840           # EN subtitle line width limit (px, libass)
LEN_FS_MIN, LEN_FS_MAX = 76, 93
LZH_LIMIT = 670            # panel gloss line width limit (px, libass)
LBAR_X0_DRAW, LBAR_X1_DRAW = 1170, 1860  # LBar drawing x (renders +20)
LBAR_OFF_X, LBAR_OFF_Y = 20, 10  # LBar style Alignment 7 + MarginL/V shift
LBAR_TOP_OFF = -68         # bar top = y_en - 68 (2026-12-13: bar wraps
LBAR_BOT_OFF = 50          # EN+ZH only, y_en-68..+50; dots below bar)
_LAND_FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
_LAND_FONT_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
_LAND_FONTDIR = "/usr/share/fonts"

_LAND_PANEL_STYLES = ("LHh", "LE", "LEC", "LEP", "LEPCur", "LZHn",
                      "LZHCur", "LCt", "LCtCur", "LDots")


def _dots_str(passed: int, total_n: int) -> str:
    """Occurrence dots for the landscape panel: filled gold = already
    occurred, hollow grey = remaining. Capped at 14 dots (the xn number
    stays authoritative for large counts)."""
    total_n = max(int(total_n), 1)
    passed = max(0, min(int(passed), total_n))
    if total_n > 14:
        filled = round(14 * passed / total_n)
        hollow = 14 - filled
    else:
        filled, hollow = passed, total_n - passed
    s = ""
    if filled:
        s += r"{\1c&H7BD6F5&}" + "●" * filled
    if hollow:
        s += r"{\1c&H666666&}" + "○" * hollow
    return s


# --- width measurement for per-line {\fs} (v3/v4, 2026-11-30) ---
# Two-stage: PIL screen (libass renders ≈ 0.695x the PIL width for
# Latin text; CJK/IPA gloss lines run 0.60-0.65, so PIL is only a
# screen) then a batched libass probe for the flagged lines — the
# {\fs} is always computed from the TRUE libass width. A 2026-12-01
# bug find: the v3 script computed 74 EN {\fs} but its insertion
# regex never matched (missing the leading "{" before \pos), so 0
# were applied and 74 cards would have wrapped to two lines. The
# insertion below matches "{\pos(...)}" WITH the brace.
_land_pil_cache = {}


def _land_pil_w(text: str, size: int, bold: bool = True) -> float:
    """PIL text width (SC face) x 0.695 — screen estimate of the
    libass-rendered width. Only a screen; never the {\fs} basis."""
    key = (text, size, bold)
    w = _land_pil_cache.get(key)
    if w is None:
        path = _LAND_FONT_BOLD if bold else _LAND_FONT_REG
        f = _cjk_font(path, size)
        b = f.getbbox(text)
        w = (b[2] - b[0]) * 0.695
        _land_pil_cache[key] = w
    return w


def _land_libass_widths(items, size: int, bold: bool = True) -> dict:
    """True rendered widths (px) for tagged ASS texts at `size`.
    items: list of (key, tagged_text) sharing one size/bold. Renders
    them stacked in batched probe frames (black bg, libass via
    ffmpeg subtitles filter) and measures each row's ink width."""
    import tempfile
    from PIL import Image
    import numpy as np

    out = {}
    CH = 24
    for ci in range(0, len(items), CH):
        chunk = items[ci:ci + CH]
        H = len(chunk) * 120
        b = -1 if bold else 0
        lines = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 3840",
                 f"PlayResY: {H}", "WrapStyle: 0",
                 "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
                 "Format: Name, Fontname, Fontsize, PrimaryColour, "
                 "SecondaryColour, OutlineColour, BackColour, Bold, "
                 "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, "
                 "Angle, BorderStyle, Outline, Shadow, Alignment, "
                 "MarginL, MarginR, MarginV, Encoding",
                 f"Style: T,Noto Sans CJK SC,{size},&H00FFFFFF,"
                 f"&H000019FF,&H00000000,&H80000000,{b},0,0,0,100,100,0,0,"
                 "1,3,0,5,40,40,20,1", "", "[Events]",
                 "Format: Layer, Start, End, Style, Name, MarginL, "
                 "MarginR, MarginV, Effect, Text"]
        for j, (key, text) in enumerate(chunk):
            lines.append(f"Dialogue: 0,0:00:00.00,0:00:01.00,T,,0,0,0,,"
                         f"{{\\pos(1920,{j * 120 + 60})}}{text}")
        with tempfile.TemporaryDirectory() as td:
            ap, pp = f"{td}/probe.ass", f"{td}/probe.png"
            with open(ap, "w", encoding="utf-8") as f:
                f.write("\n".join(lines) + "\n")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                            "-i", f"color=c=0x0000ff:s=3840x{H}:d=1",
                            "-vf", f"subtitles={ap}:fontsdir={_LAND_FONTDIR}",
                            "-frames:v", "1", pp], check=True)
            a = np.array(Image.open(pp).convert("RGB")).astype(int)
            bg = a[0, 0]
            mask = np.max(np.abs(a - bg), axis=2) > 12
            for j, (key, text) in enumerate(chunk):
                band = mask[j * 120:(j + 1) * 120, :]
                xs = np.where(band.any(axis=0))[0]
                out[key] = int(xs.max() - xs.min() + 1) if len(xs) else 0
    return out


def _land_fs(size: int, limit: int, width: float) -> int:
    """Per-line shrink size: fs = size*limit/width*0.98, truncated."""
    return int(size * limit / width * 0.98)


def build_ass_landscape(segments: list[dict], vocab: list[dict],
                        total: float, out_path: str,
                        traditional: bool = False):
    """Landscape ASS: EN/ZH subtitles over the video region + right
    vocab panel. Same event-chain semantics as build_ass (panel from
    the first frame, first word pre-selected, windows chain with no
    gaps); geometry and window order follow SKILL.md §9L. v4 geometry
    (2026-11-30): LEN 96 / LZH 80, panel pitch 144, ZH at y_en+48,
    dots at y_en+80; over-wide EN lines (libass > 1840) and gloss
    lines (libass > 670) get per-line {\\fs} from the true libass
    width (PIL x0.695 is only the screen); one LBar event per window,
    centred on the current row, merged over adjacent equal rects,
    drawing coords minus the (20, 10) style offset. File order: LBar
    events, subtitles, panel."""
    _fulltext = " ".join(s.get("text", "") for s in segments).lower()
    vocab_index = {}
    _forms = []
    for v in vocab:
        w = v["word"].lower()
        vocab_index[w] = v
        _forms.append(v["word"])
        for m in set(re.findall(r"\b" + re.escape(w) + r"(?:s|es|d|ed|ing)?\b",
                                _fulltext)):
            if m != w:
                vocab_index.setdefault(m, v)
                _forms.append(m)
    vocab_words = sorted(set(_forms), key=len, reverse=True)
    L = []
    L.append("[Script Info]")
    L.append("ScriptType: v4.00+")
    L.append(f"PlayResX: {LW}")
    L.append(f"PlayResY: {LH}")
    L.append("WrapStyle: 0")
    L.append("ScaledBorderAndShadow: yes")
    L.append("")
    L.append("[V4+ Styles]")
    L.append("Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, "
             "OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
             "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
             "Alignment, MarginL, MarginR, MarginV, Encoding")
    L.append(f"Style: LEN,{FONT},96,&H00FFFFFF,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,3,0,5,40,40,20,1")
    L.append(f"Style: LZH,{FONT},80,&H001AC6FF,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,3,0,5,40,40,20,1")
    L.append(f"Style: LHh,{FONT},66,&H00FFFFFF,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,7,20,20,10,1")
    L.append(f"Style: LE,{FONT},72,&H008CC86E,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,1,20,20,10,1")
    L.append(f"Style: LEC,{FONT},82,&H001AC6FF,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,1,20,20,10,1")
    L.append(f"Style: LEP,{FONT},57,&H008CC86E,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,1,20,20,10,1")
    L.append(f"Style: LEPCur,{FONT},62,&H001AC6FF,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,1,20,20,10,1")
    L.append(f"Style: LZHn,{FONT},64,&H00FFFFFF,&H000019FF,&H00000000,&H80000000,"
             "0,0,0,0,100,100,0,0,1,2,0,1,20,20,10,1")
    L.append(f"Style: LZHCur,{FONT},70,&H001AC6FF,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,1,20,20,10,1")
    L.append(f"Style: LCt,{FONT},57,&H00A0A0A0,&H000019FF,&H00000000,&H80000000,"
             "0,0,0,0,100,100,0,0,1,2,0,3,20,20,10,1")
    L.append(f"Style: LCtCur,{FONT},64,&H001AC6FF,&H000019FF,&H00000000,&H80000000,"
             "-1,0,0,0,100,100,0,0,1,2,0,3,20,20,10,1")
    L.append(f"Style: LDots,{FONT},22,&H00FFFFFF,&H000019FF,&H00000000,&H80000000,"
             "0,0,0,0,100,100,0,0,1,0,0,1,20,20,10,1")
    # LBar: the current-row background bar. Alignment 7 + MarginL 20 /
    # MarginV 10 shifts every \p1 drawing by (+20,+10) on render, so
    # emitted drawing coords are the rendered target minus (20,10).
    L.append(f"Style: LBar,{FONT},20,&HC01AC6FF,&H000019FF,&H00000000,&H80000000,"
             "0,0,0,0,100,100,0,0,1,0,0,7,20,20,10,1")
    L.append("")
    L.append("[Events]")
    L.append("Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, "
             "Effect, Text")

    # ---- subtitles over the video region (collected into S; the
    # LBar events go first in the file, then S, then the panel) ----
    # v3/v4 rule: one clause per card, single line each — segments must
    # be pre-split by the caller to fit (EN dwidth <= 33.75,
    # ZH <= 19.0); no wrapping, no multi-line shift here. An EN line
    # wider than LEN_LIMIT at 96 gets a per-line {\fs} (clamped
    # 76-93) so it still fits on one line: PIL screen (>1800) then
    # libass-verify, {\fs} from the true libass width.
    _S = []
    _en_plain = {}
    for _i, s in enumerate(segments):
        a, b = _ass_time(s["start"]), _ass_time(s["end"])
        en_plain = re.sub(r"\s+", " ", s["text"]).strip()
        zh_plain = re.sub(r"\s+", " ", s.get("zh", "")).strip()
        en_tagged = _highlight_vocab(en_plain, vocab_words)
        zh_tagged = zh_plain
        _en_plain[_i] = re.sub(r"\{[^}]*\}", "", en_tagged)
        _S.append([a, b, en_tagged, zh_tagged])
    _flagged = [(i, _S[i][2]) for i in range(len(_S))
                if _land_pil_w(_en_plain[i], 96, bold=True) > 1800]
    _fs = {}
    if _flagged:
        _lw = _land_libass_widths(
            [(i, t) for i, t in _flagged], 96, bold=True)
        for i, t in _flagged:
            if _lw.get(i, 0) > LEN_LIMIT:
                _fs[i] = max(LEN_FS_MIN, min(
                    LEN_FS_MAX, _land_fs(96, LEN_LIMIT, _lw[i])))
    _sub_lines = []
    for _i, (a, b, en_tagged, zh_tagged) in enumerate(_S):
        _tag = (f"{{\\fs{_fs[_i]}}}" if _i in _fs else "")
        _sub_lines.append(f"Dialogue: 0,{a},{b},LEN,,0,0,0,,"
                          f"{{\\pos({LSUB_CX},{EN_POS})}}{_tag}{en_tagged}")
        if zh_tagged:
            _sub_lines.append(f"Dialogue: 0,{a},{b},LZH,,0,0,0,,"
                              f"{{\\pos({LSUB_CX},{ZH_POS})}}{zh_tagged}")
    _S = _sub_lines

    # ---- vocab panel (right column), collected into P ----
    occs = _occurrences(segments, vocab_index)
    n = len(vocab)
    hdr_txt = "本集生詞" if traditional else "本集生词"
    unit_txt = "個" if traditional else "个"
    starts_by_word = {}
    for o in occs:
        starts_by_word.setdefault(o["word"], []).append(o["start"])

    def passed(w, t):
        return sum(1 for st in starts_by_word.get(w, []) if st <= t + 1e-9)

    # LBar windows are tracked here and emitted before the subtitles:
    # one bar per window, centred on that window's CURRENT row
    # (bar top = word ink top - 12, bottom = dots ink bottom + 12),
    # adjacent windows with the same rect merge; drawing coords are
    # the rendered target minus the LBar style offset (20, 10).
    _P = []
    _bar_windows = []  # (start, end, cur_style, cur_y_en)
    _gloss_fs_cache = {}

    def _gloss_fs(text, style, size, bold):
        key = (text, style)
        if key in _gloss_fs_cache:
            return _gloss_fs_cache[key]
        fs = None
        if _land_pil_w(text, size, bold=bold) > LZH_LIMIT:
            w = _land_libass_widths([(key, text)], size,
                                    bold=bold).get(key, 0)
            if w > LZH_LIMIT:
                fs = _land_fs(size, LZH_LIMIT, w)
        _gloss_fs_cache[key] = fs
        return fs

    def emit_window(a, b, win, cur_word, t, seen_n):
        _P.append(f"Dialogue: 1,{a},{b},LHh,,0,0,0,,"
                  f"{{\\pos({LPANEL_L},100)\\an1}}{hdr_txt} {n} {unit_txt}")
        _P.append(f"Dialogue: 1,{a},{b},LCtCur,,0,0,0,,"
                  f"{{\\pos({LPANEL_R},100)\\an3}}{seen_n}/{n}")
        for j, w in enumerate(win):
            is_cur = (w["word"] == cur_word)
            y_en = 200 + j * LROW_H
            y_zh = y_en + LPANEL_ZH_OFF
            y_dots = y_en + LPANEL_DOTS_OFF
            word = w["word"]
            phon = w.get("phonetic", "")
            gloss = w.get("gloss", "")
            count = w["count"]
            is_phrase = w.get("is_phrase", False)
            long_word = is_phrase or len(word) > 14
            if is_cur:
                st_en = "LEPCur" if long_word else "LEC"
            else:
                st_en = "LEP" if long_word else "LE"
            _P.append(f"Dialogue: 1,{a},{b},{st_en},,0,0,0,,"
                      f"{{\\pos({LPANEL_L},{y_en})\\an1}}{word}")
            if is_cur:
                _bar_windows.append((a, b, st_en, y_en))
            st_ct = "LCtCur" if is_cur else "LCt"
            _P.append(f"Dialogue: 1,{a},{b},{st_ct},,0,0,0,,"
                      f"{{\\pos({LPANEL_R},{y_en})\\an3}}×{count}")
            phon_str = f" /{phon}/" if phon and not is_phrase else ""
            st_zh = "LZHCur" if is_cur else "LZHn"
            _zh_size = 70 if is_cur else 64
            _zh_text = f"{gloss}{phon_str}"
            _gfs = _gloss_fs(_zh_text, st_zh, _zh_size, bold=is_cur)
            _gtag = f"{{\\fs{_gfs}}}" if _gfs else ""
            _P.append(f"Dialogue: 1,{a},{b},{st_zh},,0,0,0,,"
                      f"{{\\pos({LPANEL_L},{y_zh})\\an1}}{_gtag}{_zh_text}")
            dots = _dots_str(passed(word, t), count)
            if dots:
                _P.append(f"Dialogue: 1,{a},{b},LDots,,0,0,0,,"
                          f"{{\\pos({LPANEL_L},{y_dots})\\an1}}{dots}")

    if occs:
        if occs[0]["start"] > 0.01:
            a0, b0 = _ass_time(0), _ass_time(occs[0]["start"])
            win, seen_w = [], set()
            for o in occs:
                if o["word"] not in seen_w:
                    seen_w.add(o["word"])
                    win.append(o)
                    if len(win) == 5:
                        break
            emit_window(a0, b0, win, win[0]["word"], -1.0, 1)
        seen_total = set()
        lastpos = {}
        for i, o in enumerate(occs):
            a = _ass_time(o["start"])
            b = _ass_time(occs[i + 1]["start"] if i + 1 < len(occs) else total)
            seen_total.add(o["word"])
            lastpos[o["word"]] = i
            ordered = sorted(lastpos, key=lambda w: lastpos[w])
            win_words = ordered[-5:]
            by_word = {}
            for oo in occs:
                by_word.setdefault(oo["word"], oo)
            win = [by_word[w] for w in win_words]
            emit_window(a, b, win, o["word"], o["start"], len(seen_total))
    else:
        _P.append(f"Dialogue: 1,{_ass_time(0)},{_ass_time(total)},LHh,,0,0,0,,"
                  f"{{\\pos({LPANEL_L},100)\\an1}}{hdr_txt} {n} {unit_txt}")

    # ---- LBar events (one per window, merged over adjacent windows
    # with the same rect) + final file order: header, LBar, subtitles,
    # panel — the same order the v1/v4 files were built in. ----
    _bar_events = []
    for (a, b, cur_style, y_en) in _bar_windows:
        top = y_en + LBAR_TOP_OFF
        bot = y_en + LBAR_BOT_OFF
        rect = (top, bot)
        if (_bar_events and _bar_events[-1][2] == rect
                and _bar_events[-1][1] == a):
            _bar_events[-1] = (_bar_events[-1][0], b, rect)
        else:
            _bar_events.append((a, b, rect))
    _bar_lines = []
    for a, b, (top, bot) in _bar_events:
        dt, db = top - LBAR_OFF_Y, bot - LBAR_OFF_Y
        _bar_lines.append(
            f"Dialogue: 0,{a},{b},LBar,,0,0,0,,{{\\p1}}m {LBAR_X0_DRAW} {dt} "
            f"l {LBAR_X1_DRAW} {dt} l {LBAR_X1_DRAW} {db} l {LBAR_X0_DRAW} {db}"
            f"{{\\p0}}")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(L + _bar_lines + _S + _P) + "\n")


def make_landscape_bg(out_path: str):
    """1920x1080 background: near-black video side, dark panel column."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (LW, LH), (6, 8, 12))
    d = ImageDraw.Draw(img)
    d.rectangle([LPANEL_X, 0, LW, LH], fill=(10, 14, 22))
    d.rectangle([LPANEL_X - 1, 0, LPANEL_X + 1, LH], fill=(60, 70, 90))
    d.line([(LPANEL_L, 122), (LPANEL_R, 122)], fill=(50, 58, 74), width=2)
    img.save(out_path)
    return out_path


def compose_landscape(source: str, segments: list[dict], vocab: list[dict],
                      out_path: str, total: float | None = None,
                      preset: str | None = None, traditional: bool = False):
    """Assemble the landscape (1920x1080) video. segments need 'zh'.

    The source frame is fitted WHOLE into the left region — never
    cropped — so the speaker is always complete (SKILL.md §9L).
    """
    preset = preset or os.environ.get("CLIP2VERTICAL_PRESET", "medium")
    missing = sum(1 for v in vocab if not v.get("gloss"))
    if missing:
        raise RuntimeError(
            f"{missing}/{len(vocab)} vocab words have no Chinese gloss. "
            "The vocab panel must be bilingual (word + Chinese gloss + "
            "count). Fill the glosses with gloss_vocab() before composing; "
            "refusing to render an English-only panel.")
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", source],
        capture_output=True, text=True)
    src_dur = float(r.stdout.strip())
    total = total or src_dur

    workdir = os.path.dirname(out_path)
    ass_path = os.path.join(workdir, "_compose_land.ass")
    bg_path = os.path.join(workdir, "_bg_land.png")
    build_ass_landscape(segments, vocab, total, ass_path,
                        traditional=traditional)
    make_landscape_bg(bg_path)
    vf = (
        f"[1:v]scale={LPANEL_X}:{LH}:force_original_aspect_ratio=decrease,"
        f"setsar=1,fps=30[vid];"
        f"[0:v][vid]overlay=x=({LPANEL_X}-overlay_w)/2:y=({LH}-overlay_h)/2[vp];"
        f"[vp]subtitles={ass_path}:fontsdir=/usr/share/fonts,format=yuv420p[out]"
    )
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-loop", "1", "-framerate", "30", "-i", bg_path,
           "-i", source,
           "-filter_complex", vf,
           "-map", "[out]", "-map", "1:a?",
           *_vcodec_args(20, preset),
           "-pix_fmt", "yuv420p", "-r", "30",
           "-c:a", "aac", "-b:a", "128k",
           "-t", f"{total:.3f}", "-movflags", "+faststart", out_path]
    subprocess.run(cmd, check=True)
    return out_path


def make_outro_card_landscape(vocab_count: int, out_png: str, badge: str = "",
                              traditional: bool = False,
                              source_line: str = ""):
    """Landscape (1920x1080) version of the 4 s fan-group end card.
    Same texts and brand style as the vertical card (§14)."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    fb = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    fr = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    W, H = LW, LH
    img = Image.new("RGB", (W, H), (8, 14, 38))
    d = ImageDraw.Draw(img)
    for y in range(H):
        r = int(8 + (26 - 8) * y / H); g = int(14 + (44 - 14) * y / H)
        b = int(38 + (96 - 38) * y / H)
        d.line([(0, y), (W, y)], fill=(r, g, b))
    d = ImageDraw.Draw(img, "RGBA")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([760, 110, 1160, 430], fill=(255, 200, 70, 30))
    img = Image.alpha_composite(img.convert("RGBA"),
                                glow.filter(ImageFilter.GaussianBlur(40))
                                ).convert("RGB")
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([810, 180, 1110, 360], radius=45, fill=(255, 200, 70))
    d.polygon([(890, 350), (860, 420), (980, 350)], fill=(255, 200, 70))
    f = _cjk_font(fb, 64)
    bb = d.textbbox((0, 0), "群", font=f)
    d.text(((W - (bb[2] - bb[0])) / 2, 232), "群", font=f, fill=(12, 18, 44))

    def tc(y, s, size, fill, fp=fb):
        f2 = _cjk_font(fp, size)
        bb2 = d.textbbox((0, 0), s, font=f2)
        d.text(((W - (bb2[2] - bb2[0])) / 2, y), s, font=f2, fill=fill)
    if traditional:
        tc(480, "加入粉絲群", 104, (255, 200, 70))
        tc(630, "領取本集生詞清單", 68, (255, 255, 255))
        tc(724, f"{vocab_count} 個生詞 · 中英對照 Word", 46,
           (255, 200, 70), fr)
    else:
        tc(480, "加入粉丝群", 104, (255, 200, 70))
        tc(630, "领取本集生词清单", 68, (255, 255, 255))
        tc(724, f"{vocab_count} 个生词 · 中英对照 Word", 46,
           (255, 200, 70), fr)
    if badge:
        tc(H - 110, badge, 44, (255, 255, 255), fr)
    if source_line:
        tc(H - 58, source_line, 28, (150, 160, 175), fr)
    img.save(out_png)
    return out_png


def make_outro_landscape(vocab_count: int, out_mp4: str, badge: str = "",
                         duration: float = 4.0, fps: int = 30,
                         traditional: bool = False,
                         source_line: str = "") -> str:
    """Render the landscape 4 s end card to mp4 (silent audio)."""
    png = out_mp4 + ".card.png"
    make_outro_card_landscape(vocab_count, png, badge,
                              traditional=traditional,
                              source_line=source_line)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(fps),
         "-i", png, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
         "-t", str(duration), *_vcodec_args(20), "-pix_fmt", "yuv420p",
         "-r", str(fps), "-c:a", "aac", "-shortest", out_mp4],
        check=True)
    return out_mp4

# ======================================================================
# SECTION: review outro (landscape interview, 2026-11-30 user rule)
# Replaces the 4 s fan-group card (§14) for LANDSCAPE interview videos
# only — vertical (§14) and the §18/§19/§21 new-line outros are unchanged.
# One static page per 18 items (3 cols x 6 rows), 5 s per page, silent.
# See SKILL.md §14 (review outro) and §14a for the duration rule.
# All Chinese on these pages is SIMPLIFIED (the reference screenshot the
# user sent is Traditional — layout reference only, never copied).
# ======================================================================

REVIEW_PER_PAGE = 18          # 3 columns x 6 rows
REVIEW_PAGE_SECONDS = 5.0     # seconds shown per page
REVIEW_COL_X = (72, 680, 1288)  # column left edges (col width 560)
REVIEW_ROW_Y0 = 270           # first row word top
REVIEW_ROW_PITCH = 132        # row pitch


def _review_tier(word: str, is_phrase: bool = False) -> int:
    """§7 tier for review ordering: 0 IELTS, 1 CET-4/6, 2 off-list.

    Phrases are idioms outside the exam lists, so they rank as tier 2
    and interleave with tier-2 words by frequency (same as the §7 panel).
    """
    if is_phrase:
        return 2
    lemma = _LEMMA.get(word.lower(), word.lower())
    if lemma in _IELTS:
        return 0
    if lemma in _CET4 or lemma in _CET6:
        return 1
    return 2


def review_order(vocab: list[dict], phrases: list[dict]) -> list[dict]:
    """Combined review order: §7 tier, then frequency, words + phrases.

    Returns [{word, pos, gloss, count, is_phrase}] sorted by
    (tier, -count). Each entry's Chinese gloss must already be present;
    `pos` comes from the vocab JSON's "pos" field (annotated at gloss
    time from the word's actual use in the video; phrases use "phr.").
    """
    items = []
    for v in vocab:
        items.append({"word": v["word"], "pos": v.get("pos", ""),
                      "gloss": v.get("gloss", ""), "count": v.get("count", 1),
                      "is_phrase": False})
    for p in phrases:
        items.append({"word": p["word"], "pos": "phr.",
                      "gloss": p.get("gloss", ""), "count": p.get("count", 1),
                      "is_phrase": True})
    items.sort(key=lambda it: (_review_tier(it["word"], it["is_phrase"]),
                               -it["count"], it["word"]))
    return items


def make_review_card_landscape(items: list[dict], page_idx: int,
                               total_pages: int, total_count: int,
                               out_png: str, source_line: str = "") -> str:
    """Render ONE review page (1920x1080 PNG) for the landscape outro.

    items: up to 18 entries from review_order(). Layout (measured from
    the user's reference screenshot, scaled x1.2 to 1920x1080):
    title 总复习 68px bold white at (72, 56); subtitle 本集 N 个生词
    34px gray at (72, 150); page 第 X / Y 页 34px light gray, right
    edge x=1848, y=56. Each entry: word 44px bold white + POS 28px gray
    + gold xN pill (only when count > 1) on line 1; gloss 34px gold
    (245,214,123) on line 2. Background: §14 vertical gradient
    (8,14,38)->(26,44,96). source_line (the §0 attribution) is drawn
    small gray centered at the bottom of the LAST page only.
    """
    from PIL import Image, ImageDraw, ImageFont
    fb = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    fr = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    W, H = LW, LH
    img = Image.new("RGB", (W, H), (8, 14, 38))
    d = ImageDraw.Draw(img)
    for y in range(H):
        r = int(8 + (26 - 8) * y / H); g = int(14 + (44 - 14) * y / H)
        b = int(38 + (96 - 38) * y / H)
        d.line([(0, y), (W, y)], fill=(r, g, b))
    d = ImageDraw.Draw(img)

    def _w(s, font):
        bb = d.textbbox((0, 0), s, font=font)
        return bb[2] - bb[0]

    # Header. Title uses Serif CJK Bold SC, NOT Sans Bold: Sans Bold
    # squashes 复 (its 日 goes flat like 曰, 夊 compressed — user
    # spotted it 2026-11-30); Serif Bold keeps 总/复/习 in standard
    # proportions. Same SC face rule (index=2) via _cjk_font.
    f_title = _cjk_font("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc", 68)
    d.text((72, 56), "总复习", font=f_title, fill=(255, 255, 255))
    f_sub = _cjk_font(fr, 34)
    d.text((72, 150), f"本集 {total_count} 个生词", font=f_sub,
           fill=(165, 175, 190))
    f_page = _cjk_font(fr, 34)
    page_s = f"第 {page_idx + 1} / {total_pages} 页"
    d.text((1848 - _w(page_s, f_page), 56), page_s, font=f_page,
           fill=(200, 205, 215))

    # Entries: 3 cols x 6 rows.
    for i, it in enumerate(items[:REVIEW_PER_PAGE]):
        col, row = divmod(i, 6)
        x0 = REVIEW_COL_X[col]
        y0 = REVIEW_ROW_Y0 + row * REVIEW_ROW_PITCH
        word = it["word"]
        pos = it.get("pos", "")
        count = it.get("count", 1)
        # Line 1: word (+ POS + xN pill), auto-fit to the 560 px column.
        size = 44
        while size > 32:
            f_w = _cjk_font(fb, size)
            f_p = _cjk_font(fr, 28)
            total_w = _w(word, f_w) + (10 + _w(pos, f_p) if pos else 0)
            if count > 1:
                f_n = _cjk_font(fb, 26)
                total_w += 12 + _w(f"×{count}", f_n) + 24
            if total_w <= 560:
                break
            size -= 4
        f_w = _cjk_font(fb, size)
        f_p = _cjk_font(fr, 28)
        d.text((x0, y0), word, font=f_w, fill=(255, 255, 255))
        x = x0 + _w(word, f_w)
        if pos:
            d.text((x + 10, y0 + (size - 28) + 4), pos, font=f_p,
                   fill=(150, 160, 175))
            x += 10 + _w(pos, f_p)
        if count > 1:
            f_n = _cjk_font(fb, 26)
            pill_s = f"×{count}"
            pw = _w(pill_s, f_n) + 24
            px = x + 12
            d.rounded_rectangle([px, y0 + 4, px + pw, y0 + 40], radius=18,
                                fill=(255, 200, 70))
            d.text((px + 12, y0 + 8), pill_s, font=f_n, fill=(12, 18, 44))
        # Line 2: Simplified Chinese gloss, gold.
        gloss = it.get("gloss", "")
        gsize = 34
        while gsize > 28:
            f_g = _cjk_font(fr, gsize)
            if _w(gloss, f_g) <= 560:
                break
            gsize -= 2
        f_g = _cjk_font(fr, gsize)
        d.text((x0, y0 + 58), gloss, font=f_g, fill=(245, 214, 123))

    # §0 attribution: last page only, small gray, bottom center.
    if source_line and page_idx == total_pages - 1:
        f_s = _cjk_font(fr, 24)
        d.text(((W - _w(source_line, f_s)) / 2, 1042), source_line,
               font=f_s, fill=(150, 160, 175))
    img.save(out_png)
    return out_png


def make_outro_review_landscape(vocab: list[dict], phrases: list[dict],
                                out_mp4: str, source_line: str = "",
                                page_seconds: float = REVIEW_PAGE_SECONDS,
                                fps: int = 30) -> tuple:
    """Render the full landscape review outro to mp4 (silent audio).

    Pages of 18 items in review_order(), each shown page_seconds (5 s).
    Encode matches the §14 outro: libx264 veryfast crf20, yuv420p,
    silent AAC, +faststart. Page PNGs are kept next to the mp4 in
    <out_mp4>.pages/ for the sample check. Returns
    (out_mp4, n_pages, total_seconds).
    """
    import math
    import os as _os
    ordered = review_order(vocab, phrases)
    total = len(ordered)
    n_pages = max(1, math.ceil(total / REVIEW_PER_PAGE))
    pages_dir = out_mp4 + ".pages"
    _os.makedirs(pages_dir, exist_ok=True)
    parts = []
    for p in range(n_pages):
        png = _os.path.join(pages_dir, f"review_p{p + 1:02d}.png")
        make_review_card_landscape(ordered[p * REVIEW_PER_PAGE:
                                           (p + 1) * REVIEW_PER_PAGE],
                                   p, n_pages, total, png,
                                   source_line=source_line)
        part = _os.path.join(pages_dir, f"review_p{p + 1:02d}.mp4")
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-loop", "1",
             "-framerate", str(fps), "-i", png,
             "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
             "-t", str(page_seconds), *_vcodec_args(20),
             "-pix_fmt", "yuv420p", "-r", str(fps),
             "-c:a", "aac", "-shortest",
             "-movflags", "+faststart", part],
            check=True)
        parts.append(part)
    concat_mp4s(parts, out_mp4)
    return out_mp4, n_pages, n_pages * page_seconds


# ======================================================================
# SECTION: §14c review outro + §27 teaching cards + §24f title overlay
# (added 2026-12-13 reproducibility sync; specs in SKILL.md §14c/§27/§24f)
# ======================================================================
_SANS_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
_SANS_R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
_SERIF_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
_GOLD = (255, 215, 0)
_GOLD_SOFT = (245, 214, 123)
_WHITE = (255, 255, 255)
_GRAY = (170, 178, 190)


def _gradient_bg(W, H, top=(8, 14, 38), bottom=(26, 44, 96)):
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=tuple(
            int(top[i] + (bottom[i] - top[i]) * y / H) for i in range(3)))
    return img


def _fit_font(draw, text, font_path, size, max_w, min_size=28):
    """Shrink font until text fits max_w; returns (font, width)."""
    while size > min_size:
        f = _cjk_font(font_path, size)
        bb = draw.textbbox((0, 0), text, font=f)
        if bb[2] - bb[0] <= max_w:
            return f, bb[2] - bb[0]
        size -= 2
    f = _cjk_font(font_path, min_size)
    bb = draw.textbbox((0, 0), text, font=f)
    return f, bb[2] - bb[0]


def make_teaching_card_landscape(phrase: str, points: list, example_en: str,
                                 example_zh: str, out_png: str,
                                 index: int = 1, total: int = 1,
                                 visible_points: int | None = None):
    """§27d landscape teaching card (1920x1080): phrase across the top
    in gold, left = explanation points (逐行出现: render one PNG per
    visible_points step), right = example box. Deep gradient bg."""
    from PIL import ImageDraw
    W, H = LW, LH
    img = _gradient_bg(W, H)
    d = ImageDraw.Draw(img, "RGBA")
    d.text((96, 64), f"短语 {index} / {total}",
           font=_cjk_font(_SANS_R, 36), fill=_GRAY)
    f, w = _fit_font(d, phrase, _SANS_B, 96, W - 192, 48)
    d.text(((W - w) / 2, 150), phrase, font=f, fill=_GOLD)
    pts = points if visible_points is None else points[:visible_points]
    y = 360
    for pt in pts:
        pf, _ = _fit_font(d, pt, _SANS_R, 48, 980, 34)
        d.text((96, y), "· " + pt, font=pf, fill=_WHITE)
        y += 104
    # example box, right column
    d.rounded_rectangle([1160, 360, 1824, 880], radius=28,
                        fill=(255, 255, 255, 18),
                        outline=(255, 215, 0, 160), width=3)
    d.text((1210, 400), "例句", font=_cjk_font(_SANS_B, 40), fill=_GOLD)
    ef, _ = _fit_font(d, example_en, _SANS_B, 52, 560, 36)
    d.text((1210, 490), example_en, font=ef, fill=_WHITE)
    zf, _ = _fit_font(d, example_zh, _SANS_R, 42, 560, 32)
    d.text((1210, 640), example_zh, font=zf, fill=_GOLD_SOFT)
    img.save(out_png)
    return out_png


def make_teaching_card_vertical(phrase: str, points: list, example_en: str,
                                example_zh: str, out_png: str,
                                index: int = 1, total: int = 1,
                                visible_points: int | None = None):
    """§27g vertical teaching card (1080x1920, 2026-12-14 user-confirmed):
    solid deep bg #0A0E1A (same as whole vertical film), gold top line 6px,
    single column x=72; label 40px gray y=180; phrase gold bold 84px y=260;
    points white 46px from y=560 pitch 110; example box x72..880/y1120..1500,
    label gold 40px, EN white 48px, ZH soft-gold 42px. Text x<=880 keeps
    clear of the Douyin right button column."""
    from PIL import Image, ImageDraw
    W, H = 1080, 1920
    img = Image.new("RGB", (W, H), (10, 14, 26))
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W, 6], fill=_GOLD)
    d.text((72, 180), f"第 {index} 个短语",
           font=_cjk_font(_SANS_R, 40), fill=_GRAY)
    f, _ = _fit_font(d, phrase, _SANS_B, 84, 800, 44)
    d.text((72, 260), phrase, font=f, fill=_GOLD)
    pts = points if visible_points is None else points[:visible_points]
    y = 560
    for pt in pts:
        pf, _ = _fit_font(d, pt, _SANS_R, 46, 800, 34)
        d.text((72, y), "· " + pt, font=pf, fill=_WHITE)
        y += 110
    d.rounded_rectangle([72, 1120, 880, 1500], radius=28,
                        fill=(255, 255, 255, 18),
                        outline=(255, 215, 0, 160), width=3)
    d.text((120, 1160), "例句", font=_cjk_font(_SANS_B, 40), fill=_GOLD)
    ef, _ = _fit_font(d, example_en, _SANS_B, 48, 700, 34)
    d.text((120, 1240), example_en, font=ef, fill=_WHITE)
    zf, _ = _fit_font(d, example_zh, _SANS_R, 42, 700, 32)
    d.text((120, 1360), example_zh, font=zf, fill=_GOLD_SOFT)
    img.save(out_png)
    return out_png


def make_practice_card_vertical(zh_meaning: str, out_png: str,
                                index: int = 1, total: int = 1,
                                answer_en: str = ""):
    """§27g vertical practice card (1080x1920, 2026-12-14 user-confirmed):
    solid deep bg #0A0E1A, centered: title gold bold 64px y=300,
    label gray 44px y=520, question white bold 84px y=700,
    prompt gray 48px y=850, answer gold bold 64px y=1100 (answer state).
    Render both states; hold question ~3 s, then answer."""
    from PIL import Image, ImageDraw
    W, H = 1080, 1920
    img = Image.new("RGB", (W, H), (10, 14, 26))
    d = ImageDraw.Draw(img, "RGBA")

    def centered(text, y, size, fill, bold=True):
        f, w = _fit_font(d, text, _SANS_B if bold else _SANS_R, size, W - 144, 36)
        d.text(((W - w) / 2, y), text, font=f, fill=fill)

    centered("生词练习", 300, 64, _GOLD)
    centered(f"第 {index} 题", 520, 44, _GRAY, bold=False)
    centered(zh_meaning, 700, 84, _WHITE)
    centered("英文怎么说？", 850, 48, _GRAY, bold=False)
    if answer_en:
        centered(answer_en, 1100, 64, _GOLD)
    img.save(out_png)
    return out_png


def make_teaching_review_card_vertical(items: list, out_png: str,
                                       source_line: str = ""):
    """§27g vertical review card (1080x1920, 2026-12-14 user-confirmed):
    solid deep bg #0A0E1A; title gold bold 64px centered y=260;
    items left x=90 from y=460, EN white 52px + ZH soft-green 40px,
    pitch 190; source line gray 30px centered y=1560 (§27e: vertical
    ends here, no §14c review screen)."""
    from PIL import Image, ImageDraw
    W, H = 1080, 1920
    img = Image.new("RGB", (W, H), (10, 14, 26))
    d = ImageDraw.Draw(img, "RGBA")
    title = "本集短语回顾"
    f, w = _fit_font(d, title, _SANS_B, 64, W - 144, 40)
    d.text(((W - w) / 2, 260), title, font=f, fill=_GOLD)
    y = 460
    for i, it in enumerate(items, 1):
        en, zh = it["phrase"], it.get("gloss", "")
        ef, _ = _fit_font(d, f"{i}. {en}", _SANS_B, 52, 900, 34)
        d.text((90, y), f"{i}. {en}", font=ef, fill=_WHITE)
        zf, _ = _fit_font(d, zh, _SANS_R, 40, 900, 30)
        d.text((90, y + 72), zh, font=zf, fill=(110, 200, 140))
        y += 190
    if source_line:
        sf, sw = _fit_font(d, source_line, _SANS_R, 30, W - 144, 24)
        d.text(((W - sw) / 2, 1560), source_line, font=sf, fill=_GRAY)
    img.save(out_png)
    return out_png


def make_practice_card_landscape(zh_meaning: str, out_png: str,
                                 index: int = 1, total: int = 1,
                                 answer_en: str = ""):
    """§27e practice card: question state (answer_en empty) shows only
    the Chinese meaning; answer state adds the gold English phrase.
    Render both states; hold question ~3 s pause, then answer."""
    from PIL import ImageDraw
    W, H = LW, LH
    img = _gradient_bg(W, H)
    d = ImageDraw.Draw(img, "RGBA")
    d.text((96, 64), f"生词练习 {index} / {total}",
           font=_cjk_font(_SANS_R, 36), fill=_GRAY)
    q = f"第 {index} 题：{zh_meaning}，英文怎么说？"
    f, w = _fit_font(d, q, _SANS_B, 80, W - 192, 44)
    d.text(((W - w) / 2, 380), q, font=f, fill=_WHITE)
    if answer_en:
        af, aw = _fit_font(d, answer_en, _SANS_B, 96, W - 192, 48)
        d.text(((W - aw) / 2, 620), answer_en, font=af, fill=_GOLD)
    img.save(out_png)
    return out_png


def make_teaching_review_card_landscape(items: list, out_png: str):
    """§27e 回顾卡: all teaching phrases, EN left / ZH gloss column at
    x=1220, 44px (measured fix: x=1280/46px clipped the last gloss)."""
    from PIL import ImageDraw
    W, H = LW, LH
    img = _gradient_bg(W, H)
    d = ImageDraw.Draw(img, "RGBA")
    d.text((96, 72), "本期短语回顾", font=_cjk_font(_SERIF_B, 64),
           fill=_WHITE)
    y = 260
    for i, it in enumerate(items, 1):
        en, zh = it["phrase"], it.get("gloss", "")
        f, _ = _fit_font(d, f"{i}. {en}", _SANS_B, 56, 1040, 38)
        d.text((96, y), f"{i}. {en}", font=f, fill=_GOLD)
        zf, _ = _fit_font(d, zh, _SANS_R, 44, 620, 32)
        d.text((1220, y + 8), zh, font=zf, fill=_WHITE)
        y += 150
    img.save(out_png)
    return out_png


def title_overlay_events(kicker: str, title_lines: list, subline: str,
                         start: float = 0.0, dur: float = 7.0,
                         center_x: int = 575) -> list:
    """§24f 7 s title overlay ASS Dialogue lines (non-§27 interview).
    Landscape: centered on the PERSON zone (x=575), not full frame,
    so it never covers the vocab panel. Caller merges into the ASS
    with styles TTitle (96 bold white) / TKick (44 gold) / TSub
    (48 white) defined; returns event strings."""
    a, b = _ass_time(start), _ass_time(start + dur)
    ev = [f"Dialogue: 2,{a},{b},TKick,,0,0,0,,"
          f"{{\\pos({center_x},300)\\an5}}{kicker}"]
    y = 430
    for line in title_lines:
        ev.append(f"Dialogue: 2,{a},{b},TTitle,,0,0,0,,"
                  f"{{\\pos({center_x},{y})\\an5}}{line}")
        y += 140
    ev.append(f"Dialogue: 2,{a},{b},TSub,,0,0,0,,"
              f"{{\\pos({center_x},{y + 20})\\an5}}{subline}")
    return ev
