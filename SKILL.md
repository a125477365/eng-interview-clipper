# English Interview Clipper

Turn any YouTube interview (tech leaders, etc.) into a vertical 1080x1920
(or horizontal 1920x1080, §9L) learning video for mainland-China English
learners: sentence-by-sentence
Chinese/English subtitles, a scrolling vocabulary panel of every word
beyond high-school level (CET-4 / CET-6 / IELTS and beyond), auto-generated
covers, and publishing to Douyin.

## When to use

- The user gives you a YouTube (or any yt-dlp-supported) interview URL and
  wants a bilingual learning clip published to Douyin / TikTok.
- **One-sentence dispatch (2026-10-29, four modes, user names one):**
  - Interview long video / clips: user sends an interview URL (existing
    flow, §1–§17) or says 做切片.
  - 沉浸式听力： user says “做一期沉浸式听力” (+ optional theme / school
    level) → §18.
  - 沉浸式对话： user says “做一期沉浸式对话” (+ optional theme) → §19.
  - 睡前英语静听： user says “做一期睡前英语” (+ optional theme) → §21.
  - If the sentence names no mode, ask which of the four (one question),
    do not guess. All four modes share the publish discipline: sample /
    review first, publish only on the user's explicit 发, never
    delete / re-upload after publishing.

## Orientation map — which rules apply where (2026-10-25)

Read this before building anything. The user picks ONE orientation per
video (§9L intro). A value from one orientation must NEVER be carried
into a build of the other. Three buckets only:

### Shared — identical for vertical and horizontal

- §0 redistribution gate + source attribution; §1 download (1080p
  first, never below 720p); §2 opening/ending trims + frame-0 check
  on the RENDERED file; §3/§9a burned-in logos KEEP by default
  (removal only when rare/brief); §3a 7 s title overlay (2 s source
  card cancelled 2026-10-16; §27 teaching-insertion form exempt,
  §27e).
- §4 transcription + non-speech filtering; §5/§5a/§5b translation,
  proofreading, overlap fixing, final AI review, translation-shift
  audit; §6/§6a content screening (Taiwan zero tolerance, three-layer
  check, cross-platform precedent) and copyright.
- §7 vocab EXTRACTION rules: high-school baseline (zk ∪ gk), hard-word
  exemptions, no count cap, strict audit, wordfreq loud fail, progress
  must reach N, surface-form matching, single-slash phonetic AFTER the
  gloss, phrases. Panel TIMING is also shared: panel visible from the
  first frame to the end, first word pre-selected gold, progress
  starts 1/N, full-duration coverage with no panel/subtitle gap.
  (Timing is shared; panel GEOMETRY is not — see below.)
- §8 sample frames before the full render; §10 QC (frame 0, sync
  spot-checks, audio format, frame-accurate cuts, true cut-point
  walk-back, mechanical gates ≠ translation gate, post-render
  political re-scan); §11 covers (both ratios); §12 episode
  splitting; §13 vocab Excel; §14/§14a outro + assembly (landscape interview
  §14c review outro; §27 form: no fan-group card either
  orientation, §27e); §14b
  Traditional version; §15 publish (full-quality master, tags
  verified, publish only on explicit go-ahead); §16 clips (cut from
  the finished master, batch review, every-day upload,
  full-video cover, assistant-owned titles/descriptions); §17
  division of labor (assistant vs user actions + reminders); §18
  immersive listening practice; §19 immersive daily conversation; §20
  new-line shared rules (screening, intro sting, collections, weekly
  cadence, style freeze); §21 bedtime late-night English.
- §23 download docs (Word, Simplified-only, Baidu folder, one share);
  §24 dual-version + ASR gate + paragraph build; §25 four-line full
  review (highest gate, every frame + every sentence); §27 interview
  teaching-insertion segments (interview line, both orientations).
- §9c shared items: verification screenshots must carry subtitles;
  illustration may sit left of the vocab panel; no quality
  compression for upload; never delete/re-upload after publishing;
  re-extract vocab after any trim; user-supplied cover art is
  pixel-untouchable.
- Meta-rules §9d–§9g and the Workflow estimate rule (re-base every
  round) are shared.

### Vertical only — §9, §7b, §9b, and the vertical items of §9c

- §9 geometry, all of it: canvas 1080x1920; vocab panel top y=180
  (resolved 2026-10-30, see Easy confusions); interview video 1080x608
  with top edge y=610; subtitles EN 64 px white bold anchor y=1330,
  ZH 60 px gold anchor y=1430 (100 px apart); picture vertical
  centerline y=960.
- Vertical subtitle constraints, all of them: right-rail safe zone
  x=180..900 (no subtitle pixel past x=900); pixel width cap
  720 px; EN max 2 lines, ZH max 2 lines per card (ZH aims for
  1 line); over-long sentences split into sequential cards at
  clause boundaries with EN/ZH matched per card.
- §7b two-line vocab row format: EN line + right-aligned ×N column,
  ZH gloss + phonetic on line 2, current word turns EN+ZH+×N gold
  together with NO background bar, ~4-row window.
- §9c vertical items: vocab-panel position y=180; the "four
  no-contacts" spacing (panel clear of the notch, panel clear of
  video, video clear of subtitles, EN clear of ZH); header
  "本集生词 N 个" left-aligned with the list and kept apart.
- §9b v12 layout is vertical AND single-video-only: it applies to
  that one video, never as a general vertical rule.

### Horizontal only — §9L, all of it

- §9L geometry, all of it: canvas 1920x1080; person area x=0..1150
  and vocab panel x=1150..1920, BOTH full height y=0..1080; frosted
  panel background (36 px downscale, lutrgb 0.62/0.62/0.70) to
  y=1080; subtitles with NO background, centered on the FULL frame
  (x=960), EN 96 px white bold (ink top 939), ZH 80 px gold (ink
  top 1020), 13 px gap; vocab list NEVER enters the subtitle zone
  (last-row dots bottom ~851 vs subtitle EN ink top 939, ~88 px
  clear). Over-wide EN lines (libass > 1840) and gloss lines
  (libass > 670) get per-line {\fs} from the true libass width.
- Horizontal subtitle cards are ALWAYS 1 EN line + 1 ZH line —
  2-line blocks are forbidden (they push EN up into the panel
  dots). Any sentence that would wrap is split by clause, never
  wrapped to 2 lines. There is NO right-rail safe zone in
  landscape: the vertical x=180..900 rule does not apply here.
- Horizontal vocab panel: 5 rows, pitch 144 px, EN 72 px green
  #6EC88C / ZH 64 px white, current word gold with a gold
  background bar centred on the row's content, dots row, ×N
  right-aligned x=1870. Size order frozen (v4, 2026-11-30):
  subtitle EN 96 > subtitle ZH 80 > vocab EN 72 > vocab ZH 64.
- Person-zone iron rules (landscape only): aspect ratio never
  changed (cropping + uniform scaling only); strips same output
  size, each person centered in their own strip, equal displayed
  sizes, head TOPS level (not head lengths); per-segment (never
  per-class) calibration; frame-exact splicing against the
  reference timeline; scene-detection values run 1 frame late;
  logo/text intersection patching for every window; no source
  text in any strip; strip-bottom frost fill; speaker-only
  fallback for unlevel bottoms; TRIM-based compose ranges and
  setpts re-zero for pieces; freezedetect on the finished file.
- The landscape logo/text patching above is the landscape-reframe
  application of the shared §3/§9a keep rule — it does not change
  the vertical default-keep rule.

### Easy confusions — check these before every build

- Subtitle size: vertical EN 64 / ZH 60 px vs landscape EN 96 /
  ZH 80 px (§9L/§27g) — do not "fix" one from the other.
- Vocab rows: vertical ~4 rows, two-line format vs landscape
  5 rows, EN/ZH/dots format.
- Card lines: vertical EN ≤2 / ZH ≤2 vs landscape strictly 1+1.
- Panel top (resolved 2026-10-30): vertical panel top = y=180
  (§9c v13 final + code PANEL_Y=180). The §9 text value y=170 was
  stale and is corrected in §9; do not use y=170.

## Setup (one time)

- Install: `pip install -r requirements.txt` (yt-dlp, faster-whisper,
  wordfreq, argostranslate, Pillow).
- Install ffmpeg (system package) and a CJK font (Noto Sans CJK).
- 2225 GPU envs (one time, 2026-11-19): conda env `asr` (Python 3.11,
  `pip install faster-whisper nvidia-cublas-cu12 nvidia-cudnn-cu12`)
  for GPU ASR — run batch_asr.py with
  E:\miniconda3\envs\asr\python.exe. clipper.py needs cv2, which
  lives in the `xtts` env (E:\miniconda3\envs\xtts\python.exe),
  not base python. 2225 ffmpeg is E:\miniconda3\Library\bin\ffmpeg.exe.
- Build the exam word lists once: `python run.py --build-exam-words`
  (downloads ECDICT ~66MB, writes `exam_words.json`). The pipeline refuses
  to run the vocab stage without this file.
- Translation needs either an OpenAI-compatible API
  (`TRANSLATE_BASE_URL` / `TRANSLATE_API_KEY` / `TRANSLATE_MODEL`) or the
  offline Argos en→zh model (`argospm install translate-en_zh`).

### Execution routing — GPU-first on 2225 (REVISED 2026-11-19 user order)

- RETIRED 2026-11-17/2026-11-19: the old "server first, local fallback"
  routing (server-render-kit on the home server, render_dispatch.py
  testing SSH to 2222) is DEAD. The home server is file archive only;
  2222 is retired for compute. Do NOT follow the old server-first
  bullets below — they are kept only as history. Current rule: all
  post-processing runs on the 2225 Windows machine (GPU-first,
  see Task split); the VM only orchestrates.
- All video work: generation comes from Muse's cloud models;
  ALL post-processing runs on the 2225 Windows machine (see the
  Task split below). The home server is the file archive, reached
  by SSH (not Z:); its SSH port 2222 is retired for compute — do
  not run ffmpeg, rendering, or downloads on the server anymore.
- Model work runs on 2225 by default, never on the home server:
  XTTS voice synthesis, ASR/whisper transcription, LatentSync
  1.5 lip-sync (use the CORRECT code version), GFPGAN face
  restoration, and any torch /
  large-model inference run on the 2225 Windows machine (Intel
  Xeon E5-2676 v3,
  12-core/24-thread, 32 GB, AVX2, NVIDIA GeForce RTX 3070 Laptop 8 GB,
  CUDA 12.3, Windows 11 64-bit; ssh -p 2225 administrator@104.223.51.196
  — public port forward. Conda env `xtts` at E:\miniconda3\envs\xtts,
  Python 3.11.18, coqui-tts 0.28.0, torch 2.5.1+cu121, xtts_v2 model
  cached at E:\xtts\hf_cache; batch script E:\xtts\batch_synth_win.py,
  wrapper E:\xtts\run_batch.bat). The VM is orchestration only and
  does NOT run model work by default (its XTTS/ASR CPU path is a
  fallback for when 2225 is unreachable, not the plan). VM public key is installed on the
  Windows box (C:\ProgramData\ssh\administrators_authorized_keys —
  for an administrator account Windows sshd reads THAT file, not
  ~/.ssh/authorized_keys; key login, BatchMode, never store the
  password). Dispatcher `batch_synth_dispatch.py` (runs on the VM)
  implements GPU-first: 2225 first, VM CPU only as fallback; it syncs
  script.jsonl + paras.json + ref clips + batch_synth_win.py, runs the
  synth in the FOREGROUND over SSH, verifies the wav count, and syncs
  audio_para back. (2026-11-19: the old local-first dispatcher order
  is superseded by GPU-first — 2225 first, never VM-first.) Windows pitfalls (2026-11-15, verified):
  (1) detached launch via PowerShell Start-Process HANGS — the child
  python starts but never progresses (empty log, ~7 s CPU, no wavs);
  always run the synth synchronously in the foreground SSH session
  (resume-safe: the batch script skips wavs >500 KB, so a dropped
  connection just means re-running to resume);
  (2) first TTS() needs COQUI_TOS_AGREED=1 — set it with cmd's quoted
  form `set "COQUI_TOS_AGREED=1"` (unquoted set with & leaves a
  trailing space, "1 " != "1", and the TOS prompt blocks forever);
  (3) torchcodec needs Homebrew ffmpeg libs (absent on the Mac),
  so batch synth scripts must monkey-patch torchaudio.load with
  soundfile (see batch_synth_win.py);
  (4) transformers 5.x requires torch >= 2.6 and breaks the TTS import
  with torch 2.5.1 — pin transformers==4.57.0 on both the VM and
  Windows (fixed 2026-11-15);
  (5) scp -r host:dir/ dest/ copies the directory itself
  (dest/audio_para/pNN.wav) — use the '/.' suffix
  (host:dir/. dest/) to copy the CONTENTS (dest/pNN.wav).
  (6) Server access is SSH, not Z: (2026-11-17 user order,
  supersedes Samba). Do NOT use the Z: drive
  (\\192.168.6.3\istore) anymore — its per-logon-session
  mapping drops out of fresh SSH sessions and is unreliable.
  Reach the server by SSH: from the VM, key login via the
  104.223.51.196:2222 port forward (public key installed in
  /etc/dropbear/authorized_keys; never store the password).
  Server work directory is /mnt/data_md0/Public/muse.
  STORAGE RULE (2026-11-17 user order): process files go in
  D:\muse\ on the 2225 Windows box — that is the assistant's
  working directory (episode dirs epNN, audio segments, scripts,
  paras.json). E:\xtts\ keeps ONLY the XTTS tool itself
  (batch_synth_win.py, run_batch.bat, hf_cache, conda env) —
  never put episode work there. Final files go ONLY to the
  server /mnt/data_md0/Public/muse/video/ (the single archive;
  scp/sftp them up over SSH). CLEANUP: once a video is finished
  AND its final file is verified on the server, delete the
  final + process files from D:\muse\ AND from the VM local
  copy — no duplicates left behind. Do not delete E:\xtts\
  tool files. In-progress work is exempt until it completes.
  (7) VM public key can change — the VM regenerates its SSH key on
  restart/replacement, so key auth to Windows can suddenly fail with
  "Permission denied (publickey...)". Fix: append the CURRENT VM
  public key to C:\ProgramData\ssh\administrators_authorized_keys
  (use PowerShell Add-Content so the file's strict ACL is preserved;
  .ssh\authorized_keys is ignored for the administrator account).
  Never rely on ~/.ssh/config Host aliases on the VM — the ssh client
  reads /root/.ssh/config (ephemeral, lost on VM replacement), not
  /home/hatch/.ssh/config, so aliases never take effect; always use
  explicit -i/-p/-o parameters.
  The 2224 Mac (MacBook Air M5) was the fallback until 2026-11-15
  and is RETIRED by user order — do not use 2224 anymore. The 2223
  box (Debian 13, 8-core, AVX2) was the fallback until 2026-11-13
  and is superseded — keep both only as history, not fallbacks.
  This exception covers model steps only; all non-model steps still
  go to the server.
- Task split — what runs where (2026-11-17 user order, verified;
  REVISED same day: all post-processing moves to 2225, home-server
  SSH 2222 retired). Read this before choosing a machine for any
  step:
  (a) VM LOCAL (this machine, no GPU, ~8 GB RAM): orchestration,
  scripts, scheduling, publication (browser/API); small ffmpeg
  jobs and QC scripts only when 2225 is unreachable. Translation,
  vocab extraction, titles and story text are ORCHESTRATED here
  but GENERATED by Muse's cloud models, not by the VM.
  (b) 2225 Windows (RTX 3070 Laptop 8 GB, CUDA 12.3 — the ONLY
  GPU in the whole setup): ALL post-processing. Voiceover XTTS
  (GPU); faster-whisper ASR (GPU); LatentSync 1.5 lip-sync —
  2225 ONLY (use the CORRECT code version; the VM has a CPU-only
  Wav2Lip test install from 2026-10-26 that never produced output
  and is not practical — Wav2Lip is NOT the lip-sync tool, do not
  use it); GFPGAN face restoration — 2225 ONLY (not installed
  on the VM at all). Lip-sync + face restoration are TWO steps,
  both mandatory, in this order: (1) LatentSync 1.5 does the lip
  sync itself (mouth follows the narration); (2) GFPGAN then runs
  over the WHOLE video once to sharpen the mouth and face that
  LatentSync left slightly blurry. AND ffmpeg assembly/encoding
  (拼片编码) — the final render/encode step also runs on 2225,
  not on the home server. Lip-sync and face restoration are never
  attempted on the VM or the home server.
  (c) Muse CLOUD models (neither VM nor 2225): ALL generated
  visuals — background images, living-video backgrounds, faces,
  streets, clothes, scenes, cover base images — and all text
  generation (stories, translations, vocab, titles). The user's
  GPU is never used for image/video generation.
  (d) Home server / router (192.168.6.3, iStoreOS) — FILE
  ARCHIVE ONLY, reached by SSH (not Z:). Final files live
  in /mnt/data_md0/Public/muse/video/ and nowhere else.
  Its SSH port 2222 is RETIRED for compute — no more ffmpeg,
  no more rendering, no more downloads on the server. The
  server-render-kit is retired with it. Do not SSH to 2222
  for work anymore.
  Rule of thumb (REVISED 2026-11-19 user order, supersedes the
  2026-11-18 "VM first" rule): generation comes from Muse's
  cloud; for video work, use the GPU wherever it can help —
  GPU-FIRST routing. Any step that has a GPU path runs on
  2225's RTX 3070; steps with no GPU path stay on the VM CPU.
  Process files live in D:\muse\; final files live ONLY on
  the server video/ via SSH; the VM only orchestrates.
  Per-step routing (verified 2026-11-19, all four lines —
  bedtime, interview, listening, conversation). GPU-first is
  now STRICT: every step with a GPU path runs on the GPU.
  GPU on 2225 (already): bedtime XTTS voiceover (CUDA);
  LatentSync 1.5 lip-sync (CUDA); GFPGAN face restoration
  (CUDA); bedtime video encoding — segments, xfades, final
  assembly (h264_nvenc; CQ 23 for sleep from EP9 on).
  GPU on 2225 (MIGRATED 2026-11-19, verified):
  - faster-whisper ASR (ALL lines: bedtime loop check,
    interview transcription, listening/conversation check).
    batch_asr.py auto-detects a GPU (nvidia-smi) and uses
    device='cuda', compute_type='float16', else CPU int8.
    2225 runs it in a dedicated conda env `asr` (Python 3.11,
    faster-whisper 1.2.1 + ctranslate2 4.9.0). Two install
    lessons: (1) pip install nvidia-cublas-cu12 +
    nvidia-cudnn-cu12, and the script must prepend the nvidia
    bin dirs to PATH — ctranslate2 loads cublas64_12.dll via
    PATH, NOT via os.add_dll_directory; (2) the asr env has no
    ffmpeg — the script adds E:\miniconda3\Library\bin to PATH.
    Windows path lesson: ffmpeg 4.3.1's concat demuxer only
    recognises BACKSLASH absolute paths — all paths in
    batch_asr.py use os.path.join / abspath (native
    separators), never forward slashes. Verified 2026-11-19:
    EP8 full run on 2225 GPU, 99.55% (expected 4230, heard
    4225, matched 4211) — identical accuracy to the VM CPU run.
  - Interview render (clipper.py): all 14 encode call sites
    now use _vcodec_args() — h264_nvenc (preset hq, rc vbr, CQ
    = crf+1) when a real GPU is present, else libx264
    fallback. Detection is nvidia-smi -L, NOT ffmpeg -encoders
    (the VM's ffmpeg lists h264_nvenc but has no GPU — an
    NVENC encode there would fail at runtime). Verified
    2026-11-19: 2225 detects NVENC, VM falls back to libx264;
    10 s test encode NVENC 1.24 s vs libx264 1.94 s. The logo
    inpaint intermediate (prepare_source) no longer writes a
    lossy mp4v file with cv2.VideoWriter (CPU-only; standard
    OpenCV has no NVENC/CUDA) — raw inpainted frames are piped
    straight to ffmpeg NVENC. cv2.inpaint itself is CPU-only
    and stays, but the encode is GPU and the lossy intermediate
    is gone. Verified 2026-11-19 on 2225 with real footage
    (prepare_source, 10 s sample, PREPARE_OK).
  - Listening/conversation segment encode: listening
    build_video.py seg() now uses _vcodec_args(20); conversation
    render.sh/render2.sh now use ${VENC[@]} (NVENC CQ 21 when a
    GPU is present, else libx264 veryfast crf 20); final concat
    is -c copy (no re-encode) and stays as-is.
  CPU (no GPU path, stays): TTS for listening/conversation
  (/opt/hatch/bin/tts — hosted cloud tool, not local, no
  user-GPU path); alignment (text timestamps); subtitle
  stills and covers (PIL single-image render); audio mixing
  (ffmpeg audio); Word docs. Trivial text/image/audio work
  — the GPU cannot help.
  CPU on 2225 (marginal): framecheck framemd5 — plain CPU
  decode + hash; NVDEC decode (h264_cuvid) could speed the
  decode half but the hash is CPU-bound, so keep CPU decode
  unless a run proves decode-bound.
  GPU START GATE still applies (see the standalone GPU START GATE
  bullet below): GPU-first routing decides WHERE a step runs, not
  WHEN it starts.
- 2225 GPU pipeline — never let the GPU idle (2026-11-17 user
  order). Pipeline, do not serialize: the moment shot 1 is
  generated in the cloud, start LatentSync + GFPGAN on it on
  2225 IMMEDIATELY, while the cloud generates shot 2. Overlap
  cloud generation and GPU processing so the GPU never sits
  idle for the ~1.5 hours it takes the cloud to generate a whole
  batch of shots. GPU tasks are BATCHED: write ALL LatentSync +
  GFPGAN work for a video into ONE batch script and run it in a
  single go; the agent only watches the log, never sends tasks
  one by one. Principle: the GPU never waits for the agent; the
  agent waits for the GPU. Keep the GPU fed — queue the next
  shot before the current one finishes.
- GPU START GATE (2026-11-17 user order, refined same day):
  other agents also use the 2225 GPU. The Tuesday batch cron
  still RUNS AUTOMATICALLY on schedule — but its GPU steps wait
  for the user. Non-GPU work (cloud generation, scripts, file
  prep, publishing) runs on schedule without asking; GPU work
  (XTTS, LatentSync, GFPGAN, ffmpeg assembly/encoding on 2225,
  ASR once it moves to 2225's GPU — 2026-11-19) starts ONLY when the user explicitly instructs it. The user
  coordinates GPU time between agents. Do not auto-start GPU
  video work on your own initiative.
- The server address, SSH credentials, and connection method are
  supplied per task by the user — never hardcode them in the skill,
  and never commit credentials. VM-side coordination (scripts,
  scheduling, publication) stays on the VM.
- Handoff rule (slow tunnel, ~0.7 MB/s): big files (source.mp4,
  mini.mp4, full_audio.m4a) are produced ON 2225 or the VM
  (downloaded / built there), never transferred per-piece. Only
  small files move between machines: job.json, ASS files, outro
  PNGs. Final files go to the home server video/ via SSH only.
- Migration note: the interview pipeline code (clipper.py /
  run_all.py) calls ffmpeg as a local subprocess; it has no
  SSH/server mode, and it stays that way by design. To run a
  clipper.py step on 2225's GPU, scp the script + its data files
  (exam_words.json, vocab_exemptions.json) to D:\muse\ and run
  with the conda env that has cv2 (E:\miniconda3\envs\xtts\python.exe
  — base python has no cv2). batch_asr.py runs on 2225 with
  E:\miniconda3\envs\asr\python.exe (see §0 per-step routing).

## Pipeline (run in order, do not skip steps)

### 0. Redistribution check — mandatory gate

- BEFORE downloading, run `clipper.check_redistribution(url)`. It fetches
  the video's title/description/license and scans for explicit
  no-rebroadcast statements (e.g. 禁止转载/转播, no re-upload).
- If it returns `ok: False`: STOP. Do not download, transcribe, or render
  anything. Tell the user which statement was found and ask how to
  proceed. This is a hard gate, not a warning to scroll past.
- If metadata is unavailable (network block), say so explicitly and let
  the user decide — do not silently assume permission.
- **Prefer permitted sources** (2026-10-22 user rule): when choosing
  between candidate sources, prefer channels that explicitly allow
  reuse — a stated permission in the channel About page or the video
  description, a Creative Commons licence, or an official open
  policy. The same content from a permitted channel beats the same content
  from a silent or unknown one. This is a preference at selection
  time; it does not override the hard gate above or §6.
- **Attribution in every video** (2026-10-22 user rule): every
  produced video credits its source inside the video itself — the
  outro card carries one added small line beneath the fixed copy
  (the fixed copy itself stays unchanged, §14):
  `原视频：{频道名}《{原标题}》`, rendered through the `source_line`
  parameter of `make_outro()` / `make_outro_landscape()`. The publish
  description carries the same attribution line. Existing burned-in
  logos/watermarks are likewise never stripped (§3).

### 1. Download — resolution first

- Use `clipper.download()`. Format must prefer 1080p and never go below
  720p: `bv*[height<=1080]+ba/b[height<=1080]/b`, merged to mp4.
- If YouTube shows a bot check, retry with
  `--extractor-args youtube:player_client=android`, then `web_embedded`.
- Verify the downloaded file: `ffprobe` height must be ≥ 720.

### 2. Trim the opening AND the ending — logos and fades

- Extract frames at t=0, 0.1, 0.5, 1, 2, 3, 4, 5s AND at the last 15 s
  (t=end-15 … end) and look at them.
- Broadcaster logo animations at the start (e.g. the first ~4s) must be
  cut. After cutting, re-check t=0 / 0.1 / 0.15: logo fade-outs often leave
  a residual ghost on the first frames — trim further until frame 0 is
  clean interview footage. Shift every subtitle timestamp by the trimmed
  amount (clamp at 0).
- **Verify frame 0 on the RENDERED file, not the source** (2026-10-20
  lesson): ffmpeg input seeking (`-ss` before `-i`) can land ~0.25s
  EARLIER than requested, so a start point verified clean in the source
  can still open on the tail of a title card / ident. After EVERY
  render, extract the literal frames t=0, 0.1, 0.3 from the output and
  confirm zero residue of any previous scene; when cutting right after
  an ident, leave safety margin past it (the scene's first clean frame
  + ~0.3s) rather than cutting at the exact transition.
- End cards / logo outros (e.g. "THE KOREA SOCIETY / Watch more like
  this") must be cut too: find where the end card starts and trim the
  source there. Drop or clamp any subtitle segments beyond the cut point.
- This is the user's explicit copyright requirement: no third-party
  logos or idents in the first OR last seconds.
- **Re-extract vocab after any trim** (2026-10-17 user rule): if the video
  start/end changes (e.g. trimming the opening), re-run vocab extraction on
  the new segment range and drop words that no longer appear. Do not ship a
  vocab panel containing words from cut footage.

### 3. Burned-in logos — KEEP by default (2026-10-20 user rule,
supersedes the 2026-10-17 per-video stance)

- DEFAULT: keep the source video's burned-in logo/watermark VISIBLE.
  Do NOT AI-erase, inpaint, or blur it — altering the original creator's
  mark raises copyright problems.
- Exception: if the logo appears only RARELY/briefly, it may be removed
  (crop or inpaint). If it is present throughout the video, leave it
  exactly as-is.
- Cropping the frame itself (for layout, not logo removal) is still
  possible, but NEVER cut off speakers' heads (§9).
- `clipper.compose()` does not blur anything by default.

### 3a. Title overlay — 7 s (2026-11-08 user order, §24f)

- The 2-second source/usage intro card stays cancelled (2026-10-16).
  NEW 2026-11-08: the interview title/theme is shown as a 7.0 s
  overlay burned directly onto the first 7.0 s of the video content
  (no separate card, no added duration). Final structure: main video
  + 4 s fan-group outro (§14) — unchanged; the overlay sits on the
  first 7 s of the main video.
- Overlay text: the same title/theme text as the interview cover
  (kicker 嘉宾·话题, big title 英语听力精听课 / 真实对话精练,
  subtitle 高中·四六级·雅思·N个生词；full-version videos also carry
  完整版), centered, Noto Sans CJK Bold, no background card. Audio:
  adds nothing (text over the existing audio). The overlay passes the
  §25 frame check like any other on-screen text.

### 4. Transcribe

- `clipper.transcribe()`: faster-whisper with `word_timestamps=True` and
  VAD. Then `merge_short()` and `split_sentences()` so every subtitle
  event is exactly one sentence — this is a hard requirement, never show
  two sentences in one subtitle card.
- **Filter non-speech segments** (2026-10-17 user rule): remove segments
  that are not human speech — sound effects ("Heat. Heat."), music beats,
  pure countdown numbers ("4 3 2 1"), lone filler words ("like") with no
  content. These clutter the learning experience. Delete them before
  translating (reindex after removal).

### 5. Translate

- `clipper.translate_batch()`: English → Simplified Chinese, one line per
  segment, spoken subtitle style. Review the output; fix any mistranslated
  key terms by hand before composing.
- **Accuracy first** (2026-10-17 user rule): "尽量让用户看着不累，但要保证
  中英文翻译正确" — translation accuracy outranks brevity. Do NOT hard-truncate
  Chinese to a character limit at the cost of meaning. Keep translations
  natural and complete; the 24-char guideline is a comfort target, not a
  hard ceiling.
- **Proactive self-check** (2026-10-17 user rule "举一反三"): when the user
  points out one translation error, audit ALL segments for the same class of
  error (misalignment, dropped content, wrong segment assignment) and fix
  them in one batch — do not make the user hunt for more.
- **Faithful translation, no paraphrasing** (2026-10-17 user rule, for
  educational use): translate what the English SAYS, not what you think it
  should say. Rules:
  - No added content (e.g. don't insert "工程师" if English doesn't say it)
  - No dropped content (e.g. keep "incredible" if English says it)
  - No invented meaning for fragments — translate fragments literally,
    don't fabricate complete sentences from them
  - If Chinese is slightly stiff but accurate, prefer accuracy over fluency
  - Students use these videos to learn; every mismatch erodes trust
- **Use the most capable model for translation** (2026-10-17 user rule):
  do not use a weak/fast model to save time. Translation quality is the
  core value for students. After machine translation, do a full human
  review pass checking for: missed translations (EN content absent in ZH),
  wrong translations (ZH meaning ≠ EN meaning), and over-paraphrasing.
  Fix all before composing.
- **Final AI review of all subtitles** (2026-10-20 user rule): after EN
  proofreading and ZH translation are both done, run one more full
  review pass with the most capable AI model available. The reviewer
  does two jobs in one pass:
  (a) Quality — check every segment pair for: EN transcription errors
  missed in proofreading (names, terms, numbers, homophones); ZH
  fidelity — no added words, no dropped words, no paraphrasing,
  literal fragments kept literal; EN-ZH alignment — every EN segment
  has exactly one matching ZH line, no misalignment or swapped
  segments. Fix all quality issues found.
  (b) Political flags — the AI reviewer reads every segment IN CONTEXT
  (not keyword matching) and separately lists every segment involving:
  foreign political figures by name (e.g. Trump, Biden); US domestic
  politics; international political commentary (e.g. US-China tech
  rivalry framing, "communists" rhetoric) — regardless of sentiment,
  positive or negative. Keywords are only for locating candidates;
  the AI judges by meaning and context whether a segment truly carries
  political risk. (Anti-China remarks are auto-cut per the rule
  above; anything the earlier pass missed gets cut here too.) For the
  non-anti-China political flags, do NOT auto-cut; present the list
  with timestamps and a one-line reason per flag to the user and ask
  whether to cut or publish as-is.
  Only proceed to vocab extraction and composing after quality fixes
  are done AND the user has decided on every political flag.
- **译稿错位审计 (2026-10-25 Yahoo v6c lesson — the defect that
  passed every mechanical gate)**: a translation file can be shifted
  by one segment across a whole block: every Chinese line translates
  the NEXT segment's English (v6c: content 1489–1616 s, ~46 segments;
  e.g. EN "can't put themselves at risk." paired with the Chinese
  for the following segment), then silently re-syncs at a later
  segment. Line counts, frame counts and panel geometry all still
  pass — so audit SEMANTIC correspondence, not just card counts,
  before building the ASS: scan that each ZH translates its OWN EN
  (names, numbers and distinctive words must match the same
  segment), and eye-check the head, middle and tail of every long
  block. A run of ≥3 mismatched segments is a shifted block:
  STOP. Do NOT fix it by shifting all ZH lines back by one — the
  block head's correct translation does not exist in the data, and
  mid-block half-sentences interleave, so a mechanical shift leaves
  wrong lines in place. Fix = re-translate the whole block
  segment-by-segment from each segment's own English (back up the
  original file first), rebuild only the intersecting pieces, then
  run the rework junction check on both ends of the block.

### 5b. Proofread the English transcription — mandatory (2026-10-17)

- YouTube auto-transcription has systematic errors. Before translating,
  proofread the FULL English text and fix:
  - Proper nouns: names (Franz not Fron), places, brands
  - Technical terms: "Mach diamonds" not "mock diamonds", "yoke" not "yolk",
    "carbon overwrapped" not "carbon overlay"
  - Homophones in context: "coy" not "koi", "Roadster" not "roster",
    "top speed" not "tough speed"
  - Numbers: "0.81 seconds" not "081 seconds"
- When uncertain, flag the segment for the user to verify against the audio.
  Never guess silently on educational content.
- **Re-extract vocab AFTER fixing English** (2026-10-17): vocab extracted
  from uncorrected transcription will contain ghost words (e.g. "mock",
  "yolk") that don't exist in the real speech. Always run vocab extraction
  on the CORRECTED English text.
- **Vocab count must match cover** (2026-10-17): if the final vocab count
  differs from the number on the cover (e.g. 63 vs 64), update the cover
  text. Never ship a mismatch.

### 5a. Fix subtitle overlaps — mandatory (2026-10-17)

- YouTube auto-subs frequently have `end > next start`, causing two
  subtitles to display simultaneously (user sees duplicate overlapping
  translations).
- Run `clipper.fix_overlaps(segments)` after loading segments and before
  composing. This clamps each segment's end to the next segment's start,
  so each translation displays exactly once.

### 6. Content screening — mandatory

- **Taiwan — zero tolerance** (2026-10-21 user rule): if the source
  video involves ANY Taiwan-related topic (Taiwan itself, TSMC /
  Taiwan supply chains framed around Taiwan, visiting Taiwan, Taiwan
  politics or society) — regardless of sentiment or how brief the
  mention — do NOT produce the video at all. This is a source-level
  rejection, not a segment cut. Check at selection time (title,
  description, topic list) AND again on the full transcript before
  composing; a transcript hit kills the whole video: report it and
  stop.
- Read every segment. If any segment contains negative remarks about
  China, cut that segment's time range from both video and subtitles
  before composing. When in doubt, cut it. Record what was cut and why.
  (Anti-China auto-cut stays as-is per 2026-10-20 user rule.)
- **Source & person background check** (2026-10-20 user rule): review is
  not limited to dialogue content. Before producing, the AI researches
  (not keyword matching — read actual reporting and context):
  (a) the source media/outlet — does it have a history of anti-China
  reporting or has it been officially criticized by mainland
  authorities;
  (b) every identifiable person in the video (host, guest, callers) —
  has mainland China explicitly opposed, sanctioned, or condemned them;
  (c) the same persons' track record in OTHER programs/episodes —
  problematic statements elsewhere (e.g. advocating bans on Chinese
  models, hostile China rhetoric in other episodes) count the same as
  if said in this video, because platform review judges the person,
  not the episode. Distinguish what the person said IN THIS video from
  what they said ELSEWHERE when reporting.
  If any hits, report to the user with specifics and do NOT proceed
  until they approve.
- **Cross-platform precedent check** (2026-10-20 user rule): before
  producing, search both Douyin and Bilibili for the same source video.
  If an identical or near-identical version already exists and survives
  on both platforms, the content has passed their reviews — safer to
  publish. Report what was found (or not found) to the user.
- 全面审查见 §25（2026-11-01 用户令，4 线通用最高 gate）：每一帧
  界面＋每一句声音都查，禁政治人物；§6 原“外国政治人物标时间戳
  交用户定夺、不自动剪”口径由 §25 取代（定夺机制保留，默认是禁）。
- **Candidate selection — latest and high-attention only**
  (2026-12-14 / 2026-12-16 user rules): when the assistant proposes
  the next interview (as opposed to the user naming one), a candidate
  must pass ALL of these before it is presented: (a) it is a latest
  interview — newly published, not an old clip however clean or
  popular; (b) attention is high (views / discussion clearly ahead
  of comparable new interviews, stated with the actual figure);
  (c) the guest is well known in China; (d) political / religion
  risk is pre-screened clean before presenting — a candidate whose
  usable material depends on dodging large political segments is
  excluded up front, not presented with caveats. Verify the item is
  an actual new interview, not a compilation / re-upload channel or
  a news livestream. A specific clip the user declined is closed and
  never re-pitched; a candidate the user deferred stays parked
  until the revisit date they named and is not pressed before then.
  If nothing passes, say so and keep watching — do not fill the
  list with older or riskier pieces.

### 6a. Copyright — read before you publish

Reposting an interview with subtitles is reproduction + adaptation of
someone else's copyrighted work. Subtitles and vocab panels do not make it
yours. Practical rules (not legal advice):

- Credit the source in the video title/description; NEVER blur or mosaic
  source logos — crop them out via §9a instead (§3).
- BEFORE downloading, run the redistribution check (§0): if the source
  explicitly prohibits rebroadcasting, STOP and tell the user — do not
  generate the video.
- Full-length re-uploads carry the highest risk. Prefer short excerpts
  (a few minutes) with your own commentary over full reproductions —
  excerpts + genuine commentary are far more defensible than a full
  re-upload with subtitles only.
- Avoid material from rights-aggressive outlets. Nonprofit/educational
  sources (e.g. Korea Society) are lower-risk and sometimes grant
  permission for educational use — ask when in doubt.
- If a takedown or claim arrives, consult a lawyer; do not ignore it.

### 7. Vocabulary extraction — the core value

**Baseline rule (user, 2026-10-21; supersedes the old CET-4 baseline): a
word counts as a NEW word iff it is beyond high-school vocabulary.**
CET-4, CET-6 and IELTS words ALL count, and so do words that appear in
no exam list at all. Only words at/below high-school level are excluded.
`clipper.extract()` implements this; the rules below are the product
spec, do not weaken them:

- Build/use `exam_words.json` — derived from ECDICT tags: zk set
  (1603 words), gk set (3677), CET-4 set (3849), CET-6 set (5407),
  IELTS set (5040), inflection→lemma map. The "already known" baseline
  is zk ∪ gk (≈3726 unique words).
- Drop: stopwords, the BASIC common-word list, proper nouns (words
  capitalized mid-sentence), brand/product names, and any token with an
  apostrophe (contractions/possessives are never vocab).
- Drop: any word whose lemma is in the zk ∪ gk baseline (already known
  by high-school graduation) — UNLESS it is on the hard-word exemption
  list.
- **Hard-word exemptions** (user, 2026-10-21): a few words sit in the
  school lists yet are genuinely beyond a high-school graduate (the
  classic case: autonomous — a 高考 textbook word via "autonomous
  region" — and breakthrough). Those still count as new words. The
  curated list lives in `vocab_exemptions.json` next to clipper.py.
  Growth rule: during the §7 audit, baseline-excluded words with
  zipf ≤ 3.9 are exemption candidates; add the genuinely hard ones to
  the list, mention additions in the delivery summary (the user can
  veto), and commit the updated list with the skill. Everyday words
  that are merely corpus-rare (anyhow, microwave, vocabulary) do NOT
  qualify.
- NO zipf ceiling (removed 2026-10-21): corpus frequency cannot
  separate high-school-known words from CET-4 words — their zipf bands
  overlap completely (e.g. computer 4.97 vs available 5.28) — so the
  word lists alone draw the line. The ECDICT lemma map must be built
  with correct exchange direction ("0:X" = this entry's lemma is X;
  other codes = inflections of this entry); a reversed map once let
  base words slip past the baseline check.
- **STRICT enforcement** (2026-10-17 user audit, standard updated
  2026-10-21): the baseline exclusion must be verified word by word.
  A lax pass once shipped "we'd", "demo", "driver's", "manually" in a
  student-facing video. After extraction, audit the final list: the
  exam lists have tagging gaps (e.g. best/actually/online carry no
  school tag in ECDICT) — if any word is basic enough that a
  high-school graduate surely knows it, remove it. Never ship a vocab
  panel with trivial words.
- **Hard rule: the Python running this stage MUST have `wordfreq`
  installed. If the import fails, abort loudly — never silently skip
  the noise check.** (A silent skip once shipped a whole video of
  trivial words; this check exists because of that incident.)
- Tier 0 = IELTS-tagged words, tier 1 = CET-4/CET-6-tagged words,
  tier 2 = words in no exam list at all. Within a tier, rank by
  occurrences in the video, most frequent first. NO count cap (user,
  2026-10-20): include EVERY word that passes the filters — the old
  "top 108" was inherited from a reference creator's format, never a
  user requirement.
- Keep genuinely hard words even at count == 1 — never miss a hard word
  just because it appears once.
- Treat `zipf == 0` with count < 3 as transcription noise and drop it.
- Add a concise Chinese gloss to every word
  (`clipper.gloss_vocab()`).
- HARD RULE: every vocab entry must carry a non-empty Chinese gloss
  BEFORE composing. The vocab panel is bilingual by design — English
  word + Chinese gloss + count, with the English column padded to a
  fixed display width so the Chinese column aligns across rows.
  `clipper.compose()` raises if any gloss is missing; never ship a
  render with an English-only panel.
- HARD RULE: the occurrence matcher MUST strip ALL surrounding
  punctuation from Whisper word timestamps before vocab lookup.
  Whisper emits words like `"optimism."` — matching only stripped
  `-`/`'` silently drops such words and the panel progress stalls
  (the 72/108 incident). Verify with `_occurrences()`: unique matched
  words must equal the vocab size.
- **Progress must reach N** (2026-10-17 user rule): if the panel says
  "本集生词 100 个", all 100 words must actually appear during playback —
  the video must not end with the counter stuck at 90/100. After composing,
  verify the max progress reached equals the vocab size. If any word never
  triggers, fix the occurrence matching before shipping.
- **Panel timing** (2026-10-20 user rule, supersedes the 2026-10-19
  "appears when spoken" rule): the vocab panel is visible from the FIRST
  FRAME to the end. Before the first word is spoken it shows the first
  window of upcoming words and the first word PRE-SELECTED (gold) — it
  stays selected until it is actually spoken, where its occurrence
  window takes over with the same word still selected. Each occurrence
  window starts exactly when its word is spoken.
- **Initial progress reads 1/N** (2026-10-23 user rule, supersedes the
  2026-10-20 initial 0/N): because the first word is already selected
  from the first frame, the header progress starts at 1/N, not 0/N —
  the counter reflects the currently selected word. Applies to both the
  portrait (build_ass) and landscape (build_ass_landscape) panels.
- **Full-duration coverage — panel AND subtitles** (2026-10-20 user rule):
  across the WHOLE video there must never be a moment with speech but no
  subtitle, nor a moment with subtitles but no vocab panel. Panel events
  must chain continuously over [0, total] with no gap (>0.3s = defect);
  every speech segment must have its subtitle events. Before delivery,
  audit the episode ASS for panel gaps AND scan the rendered file's panel
  band at fine intervals (head, seams, tail) — a spot check at 3 frames
  is NOT sufficient (a 19.7s panel gap at an episode head once shipped
  unnoticed). Watch the timestamps: per-episode subtitle files may carry
  ABSOLUTE source timestamps (e.g. episode 2 starting at 1922s) — always
  convert to episode-local time (first segment ≈ 0.0) before build_ass;
  feeding absolute times silently yields a head with panel but no
  subtitles.
- **Surface-form matching** (2026-10-19): the panel index and subtitle
  highlight must match inflected forms actually spoken (predictions,
  disrupted, fabs...), not just the dictionary base form — otherwise
  progress stalls and highlights miss. `build_ass()` derives the spoken
  surface forms from the segment text itself (no blind stemming).
  The displayed ×N count must equal the actually matched occurrences.
- Phonetics: every single word gets an IPA phonetic symbol from
  `phonetics.json` (via `clipper.add_phonetics()`), displayed in the
  panel as `中文 /phonetic/` — a SINGLE slash pair AFTER the Chinese
  gloss, never before it (2026-10-17 user rule: `//` double slashes
  banned; phonetic-after-gloss keeps long phonetics from overlapping
  the ×N column).
- Phrases: extract idiomatic multi-word expressions via
  `clipper.extract_phrases()` (matches against `idioms.txt`), e.g.
  "punch above your weight", "a walk in the park". Phrases get Chinese
  glosses but no phonetics. They appear in the panel interleaved with
  words by frequency.

### 8. Sample frames before the full render

### 7b. Vocab panel — two-line format (2026-10-16, VERTICAL ONLY — see Orientation map)

Each vocab item uses TWO lines:
- Line 1: English word (large, left) + ×count (right-aligned in its own
  column at PANEL_R — NEVER inline, fixes the 2026-10-16 ×n cutoff bug)
- Line 2: Chinese gloss + phonetic /.../ (smaller, left)
- Current word: NO background highlight bar (2026-10-16 standing rule,
  confirmed in code: "no highlight bar") — EN, ZH and ×N all turn gold
  together; color change only, never a bar

Header: `本集生词 N 个` (left) + `i/N` (right). Background stays black
transparent. 4-row scrolling window follows speech (2 before + current
+ 1 after). Implemented in `clipper.build_ass()`.

- Before the 20–40 minute full render, compose 3–5 sample frames
  (opening, middle, near end, one with the vocab panel visible) and get
  the user's approval on the layout. This saves the most expensive step.

### 9. Compose — 1080x1920, exact layout (VERTICAL ONLY — see Orientation map)

`clipper.compose()` builds the final video. The layout is fixed:

- Vocab panel: top at y=180 — below the iPhone Dynamic Island / notch
  safe area (code PANEL_Y=180; the old §9 text value y=170 was stale,
  resolved 2026-10-30). Header `本集生词 N 个 i/N` at y=200
  (PANEL_Y+20), then a 4-row window that scrolls to follow the speech
  (code max_rows=4, window = 2 before + current + 1 after; the old
  "5-row" text was stale, resolved 2026-10-30). Panel text left
  x=290 (PANEL_L), ×N right x=790 (PANEL_R), row pitch 100 (ROW_H);
  first-row EN y=240 (PANEL_Y+60), ZH gloss at y_en+42. The word
  being spoken is highlighted gold. Panel background is a dark
  translucent overlay.
- Subtitle styles (ASS, font Noto Sans CJK SC): EN 64 px white bold,
  outline 3, alignment 5 (bottom-center), margins 60/60, MarginV 40;
  ZH 60 px gold #F5D67B (ASS &H007BD6F5) bold, outline 3, alignment 5,
  margins 60/60, MarginV 40. Vocab words inside subtitles are
  highlighted yellow #FFFF00 bold ({\1c&H0000FFFF&\b1}). Vertical
  subtitle ZH gold #F5D67B is the v13 shipped value and is NOT the
  landscape gold #FFC61A — orientation-specific, never mix.
- Vocab panel styles (ASS, font Noto Sans CJK SC): EN 44 px white
  regular, current 52 px gold bold; ZH gloss 44 px white regular,
  current 52 px gold bold; ×N 40 px gray #A0A0A0, current 44 px gold
  bold. Phonetic in a single slash pair AFTER the gloss.
- Interview video: 16:9 fitted to 1080x608, top edge at y=610.
- Subtitles, one segment at a time (VERTICAL ONLY — landscape keeps
  its own §9L subtitle spec and has no right-rail constraint):
  English 64 px white bold, anchor y=1330; Chinese 60 px gold, anchor
  y=1430 (anchors 100 apart, the 2026-10-16 spacing rule); words in
  the vocab list highlighted yellow-bold. English and Chinese must
  never overlap or cover each other.
- **Right-rail safe zone — subtitles must NEVER go under Douyin's
  right action bar (2026-10-24 user rule, from a published-video
  screenshot: the comment button covers subtitle text)**. The rail's
  icons start at canvas x≈941 (measured from the in-app screenshot:
  comment-button left edge on a 1125-px-wide phone screen, video fit
  to width). Vertical subtitle safe zone, canvas 1080 wide: x=180..900
  (720 px wide, centered on 540). No subtitle pixel may pass x=900.
  The 41 px margin absorbs phone-model / app-version differences in
  rail position. The left edge 180 mirrors it to keep subtitles
  centered; nothing on the left side sits at subtitle height.
- **Subtitle width and line caps (vertical)**. The width cap is in
  PIXELS, not characters: every rendered line ≤720 px at its font size
  (EN 64 px bold ≈31 px/char typical → ≈23 chars/line; ZH 60 px bold
  = 60 px/char → 12 chars/line). Wrap starting point: EN max 11
  code-units (≈22 chars), ZH max 12 chars; then pixel-check every
  line with the real font and re-split any line over 720 px at an
  earlier word/punctuation boundary. NEVER truncate, NEVER break a
  word (a single overlong word stays whole on its own line — the only
  exception, flagged in QC if it crosses x=900).
- **EN max 2 lines, ZH max 2 lines per card — hard caps (2026-10-22
  user rule: 中文尽量一行、英文最多两行, and EN/ZH must correspond)**.
  ZH aims for 1 line per card (≤12 chars) and never exceeds 2. When a
  sentence exceeds either cap at safe width, SPLIT it into sequential
  cards at clause boundaries (punctuation, conjunctions, relative
  clauses): each card independently satisfies EN ≤2 lines and ZH ≤2
  lines, ZH split at the matching clause boundary so EN and ZH stay
  matched per card, and time split by word timestamps (fall back to
  character proportion when word times are missing). A card is one
  EN+ZH pair shown together; cards never overlap in time. This
  replaces "prefer one line per sentence": long sentences become
  2–3 short cards rather than 3–4-line blocks — the price of clearing
  the rail at readable size (font stays 64/60 px, not shrunk).
- Multi-line shifts (existing behavior, kept): EN block moves up
  40 px per extra EN line, ZH moves down 38 px per extra ZH line;
  when both exceed one line, add 20 px more separation each way, so
  EN/ZH never touch and subtitles never touch the video above.
- QC (vertical): the §8 sample frames and the §10/§15 verification
  frames must include the longest subtitle card; check no subtitle
  pixel crosses x=900 and no card exceeds 2 EN lines. After the first
  video built under this rule, verify once against a real in-app
  phone screenshot before treating the 900 edge as settled.
- Sequential-card splitting (TBD, 2026-10-30): the §9 rule that a
  sentence exceeding the caps splits into sequential time-split cards
  (clause boundaries, EN/ZH matched per card, times split by word
  timestamps) is specified but NOT implemented in clipper.py — the
  code implements multi-line shifts (EN up 40 px per extra line, ZH
  down 38 px, +20 px each way when both exceed one line) but not the
  sequential-card split. Implement the sequential-card split before
  the next vertical build; until then a long sentence renders as a
  2-line card, never more than 2 lines per language.
- Interface stays clean and minimal. Only real footage from the source
  interview — never AI-generated visuals or stock filler.
- **Crop must preserve headroom** (2026-10-17 user rule): when cropping
  to remove logos, NEVER cut off speakers' heads. The default symmetric
  crop's top offset must be 0 (not 85px). Verify with frame extraction at
  talking-head timestamps before full render.

### 9L. Landscape scheme — 1920x1080 (2026-10-21 user rule; full-height layout v6 finalized 2026-10-25, strip + bottom + color/size rules)

The user picks the orientation per video: **竖屏 = §9 as-is （不用修）;
横屏 = this section.** ORIENTATION SEPARATION (user, 2026-10-24):
the vocab panel, subtitles and person-zone geometry are DIFFERENT
between orientations and must NEVER be mixed — §9 is vertical-only,
§9L is landscape-only; do not carry a panel/subtitle value from one
orientation into a build of the other. ONLY the process rules below
are shared across orientations: redistribution
gate (§0), opening/ending trims (§2), burned-in logos (§3/§9a),
transcription + proofread + translation + the mandatory final AI
review (§5), content screening (§6), vocab EXTRACTION rules (§7 —
baseline, exemptions, progress must reach N, full-duration coverage;
panel DISPLAY is §9/§9L, not shared), episode splitting (§12), the
vocab Excel (§13), the 4 s fan-group outro (§14), covers (§11 — same
two ratios for landscape posts too), and publishing (§15). Panel
timing (first-frame panel, first-word pre-selection) happens to hold
in both orientations, but each orientation's geometry below is
specified on its own and must be followed as written.

Functions: `clipper.build_ass_landscape()`,
`clipper.compose_landscape()`, `clipper.make_outro_landscape()`. The
vertical functions are NOT modified for landscape. Coverage audit for
landscape: `audit_ass_coverage(path, total,
panel_styles=clipper._LAND_PANEL_STYLES, sub_style="LEN")`.

Geometry (v6, user-confirmed 2026-10-25 — replaces the 2026-10-21
"fit the whole frame into the left region" scheme, which the user
rejected: speakers came out too small and the panel read as an
overlay; and replaces the v5 1150x864 + bottom-band layout, retired
2026-10-25):

- Canvas 1920x1080. LEFT person area x=0..1150, RIGHT vocab panel
  x=1150..1920 (770 px). BOTH run the FULL height y=0..1080 — there
  is no horizontal band division anymore (user 2026-10-25, per the
  reference frame: right vocab panel, left person, subtitles
  floating over the bottom of both). People appear ONLY in the
  person area; the vocab panel shows ONLY vocab. The reference
  frame's "MJ ENGLISH" corner badge is the reference account's own
  mark and is NEVER reproduced in our videos (our videos carry
  only our own source line/outro).
- Vocab-panel background = FROSTED GLASS, exact production spec
  (user-confirmed 2026-10-24, extended to full height 2026-10-25):
  source = the ORIGINAL frame — NOT the person-zone reframe; it
  plays LIVE on the same timeline as the video (it moves with
  the scene, it is not a still). Chain: downscale the original
  frame to 36 px wide (36x20) then back up to 1920x1080 (bilinear),
  crop the right 770 px (x=1150..1920), `lutrgb` x0.62 / x0.62 /
  x0.70, overlaid at x=1150, y=0 — so the frost covers the panel's
  FULL height y=0..1080. Because the source is the original frame, a blurred outline
  of whoever stands on the right side of the original shot WILL
  show through — the user's explicit tolerance (2026-10-24): a vague
  face-shaped outline is ACCEPTABLE, but facial features must NOT be
  discernible, and NO readable text may survive. (User tuned
  2026-10-24: brighter + lighter frost than the first v4 pass —
  24x11 at x0.52 was too dark and too heavy.)
- Subtitles (user rule 2026-10-25, correcting the same-day
  frosted-band idea — the user said that wording was wrong):
  subtitles have NO background color — the lines float
  TRANSPARENTLY over the person area AND the vocab-panel
  background across the bottom of the frame, centered on the FULL
  frame (center x=960), NOT confined to the person area. EN is the
  BIG line: 96 px white bold, \pos y=964 (measured ink top 939).
  ZH is the second line: 80 px gold, \pos y=1042 (measured ink top
  1020). EN/ZH ink gap 13 px, never touching. (v3, user-approved
  2026-11-30: 72/60 → 96/80; \pos anchors unchanged.)
  This retires the old bottom-band subtitle spec (EN 64 / ZH 52,
  tops y=872/968) and the old solid/frosted band entirely — there
  is no band anymore.
- Person-area placement （横屏）: the person area runs TOP to BOTTOM,
  y=0..1080; strips and CU fill the full 1150x1080 zone (strip
  output sizes 575x1080 each for two-person, 383x1080 each for
  three-person; CU 1150x1080). The subtitle lines float over the
  bottom of the person area; the person area itself has no band
  cut. Separation, landscape values: person area and vocab
  column never overlap (panel text is inset 50 px from the zone
  boundary, see below); subtitle EN and ZH lines never touch
  (12 px gap, see above); the vocab LIST never enters the
  subtitle zone (boundary rule, see panel rows below).
- Person-area BOTTOM rules (user 2026-10-25, from the v6 demo
  frames — the strip bottoms were messy): (1) NO source-video
  TEXT, ever — no lower-third name banners, tickers, captions or
  on-screen graphics text may appear in any strip or CU. Measure
  per segment where the source's text band starts (banners/tickers
  typically sit in the source's bottom rows) and end every crop
  ABOVE that band. (2) NO black gaps at strip bottoms — a strip
  pushed up for head-top alignment must not end in empty black.
  Where a strip's crop cannot reach the zone bottom, fill the
  strip's remaining bottom rows with the SAME frost as the vocab
  panel (same chain, same lutrgb brightness) — frost fill is the
  default for level strips with empty bottoms, decided case by
  case per segment. (3) Speaker-only fallback: if a multi-person
  shot's strips cannot be made level at the bottom (different
  strip aspects/heights leave uneven bottoms), do NOT ship uneven
  strips — show ONLY the current speaker's headshot (CU) for that
  segment instead. Rule priority: exclude source text first, then
  frost-fill level bottoms, then fall back to speaker-only when
  bottoms still cannot be leveled.
- PERSON-ZONE IRON RULE （长短比例铁律， user's own wording
  2026-10-24): a person's ASPECT RATIO must never be changed — no
  stretching, ever, in any crop. Uniform scaling + cropping only.
  The person's SIZE may change freely. User restated 2026-10-24
  （原话： "头长不能变，要不头型都变了，只有截取不能拉缩型状"):
  CROPPING ONLY — never stretch or squash the shape. Verify
  numerically per strip: the x and y scale factors MUST be equal
  (e.g. a 581x1091 crop scaled to 575x1080 is 0.9897 on BOTH axes);
  any mismatch is a defect even if it looks close.
- Person-zone framing is per-shot (shot list from scene detection),
  windows placed from FACE MEASUREMENTS on full-size stills — never
  estimate spans from thumbnails or contact-sheet montages (a v4
  strip estimated from a small montage put the seam through a face).
  Shot classes:
  - CU (one speaker): one window per speaker, face-centered, sized
    to the per-speaker benchmark the user approved (v5, 2026-12-01,
    Claude interview — supersedes the old "every speaker the SAME
    displayed size" rule, which was set when all heads were equal
    in the source): Felix head 620 px displayed, head top 115;
    Marina A head 630 px, head top 80; Marina B head 590 px, head
    top 150. The zone is 1080 tall so the head reads slightly
    smaller relative to the zone, with more body/room visible.
    Window x from the measured face center, y keeps the full hair
    (heads never cut — standing rule) — and the crop's bottom must
    end above the segment's measured MIC top, never mind the flag:
    Felix window bottom ≤550 (mic top ~560), Marina A ≤536,
    Marina B ≤583 (white mic top ~600), each checked per shot from
    that shot's own face measurements. Known accepted exception:
    Felix leans forward twice (~2019.6–2020.2 s and 2026.2–2026.7 s
    in the Claude interview) and the hair top is cut ~19 px /
    ~46–60 px there; the face stays complete — accepted under the
    people-and-lines standard, not re-framed.
    The crop's bottom must also end above the segment's measured
    source-text band (see bottom rules below): if the standard crop
    height cannot fit above the band, narrow the crop (zoom in) or
    frost-fill the remainder — never show the text.
  - MED (1–2 people in one comfortable window): single window,
    face-centered — crop the source's left/right, keep the original
    scene （保留人物原场景）.
  - Wide multi-person shots whose span does not fit the zone aspect:
    one strip per person, spliced left-to-right. STRIP RULES (user,
    2026-10-24, user's own wording: "头要一样大，一样高，每个截取图
    宽度一样宽，每个人在自己所属截取图的中间"): (1) every strip has
    the SAME output size — same width AND same height (e.g. 575x1080
    each; an earlier cut with 589/560 strips was rejected on sight);
    (2) each person sits at the HORIZONTAL CENTER of their own
    strip — people must not crowd the seam, nor sit far from the
    outer frame edges; (3) all people display at the SAME size —
    equalize on the person's real size: measure head height in the
    source (a person seated farther away gets a proportionally
    LARGER strip scale; per-strip scales are expected to differ);
    (4) all people's HEAD TOPS are LEVEL — "高" is defined by the
    user as the head TOP （原话： "高指的是要用人的头顶算"), NOT by
    head length: two heads of equal length at different heights
    still fail. Align tops by shifting the crop window vertically
    (y0): output top = (source head top − y0) × scale; pick y0 per
    strip so all output tops match, anchored on THAT SEGMENT's own
    frame(s) — see per-segment calibration below; seated positions
    are stable within one shot but NOT across segments (different
    segments are different camera setups). (5) Strip BOTTOMS must
    end level at the zone bottom: a strip that cannot reach the
    bottom gets frost fill, and a segment whose strips cannot be
    leveled at all falls back to speaker-only CU — see bottom
    rules below. A strip that shows source text or a black gap at
    its bottom fails verification even if its centering is right.
    Verify all four by arithmetic from source measurements:
    output center = (source head center − x0) × scale must equal
    the strip center; output top and output head height likewise.
    Head-height measurement: average two reads — hair-outline height
    and skin-run face height — hair volume alone misleads (it made
    the middle guest first too small, then too big). NEVER judge
    centering or size from visual-grounding bounding boxes: they
    carry a systematic rightward bias (~20–50 px) in this workflow
    and misdiagnosed two consecutive fixes; trust the arithmetic
    and the rendered sample frame, not the box.
- Dual-strip PUSH-OUT framing (v8, 2026-12-01 user-approved for the
  Claude interview — supersedes rules (2)/(3) above for two-person
  duals when the user asks for smaller, farther-apart people):
  the two heads are pushed to the OUTER edges instead of the strip
  centers (backs may touch the outer frame edges, faces stay fully
  visible); the people get smaller by WIDENING the crop windows,
  and the extra area is the original scene around each person
  (chairs, wall, table, floor) — never a seam, blank, or wall
  fill. Approved t=1960.50 s reference: Marina window
  (380,113,470,883) scale 1.223, Felix window (1125,56,545,1024)
  scale 1.055, equal half widths 575/575, no seam; displayed heads
  Marina 156 / Felix 178 (source-proportional, NOT equalized —
  source heads 127.5 vs 169), head tops level at 183, nose distance
  643 px. The two mic flags ENTER the windows (Felix flag reads
  "SILICON VALLEY GIRL") — accepted by the user 2026-12-01,
  superseding the earlier flag-out-of-dual rule. PER-SHOT RULE:
  dual windows are computed per shot from THAT shot's own head
  measurements (never reuse the t=1960.50 windows); every one of
  the 145 DUAL shots is verified against its flag/mic limits and
  the other person's position — a mic/flag cut into a fragment at
  a window edge or the seam fails, a mic/flag fully in or fully
  out passes; over-limit shots are handled one by one (Felix's
  two forward leans are checked shot by shot, not by class).
- Broadcast logo / bug inside the person zone: FIRST choice is the
  window — frame it out （直接截取出视频外； dark vignettes / soft
  darkening over a logo are forbidden, user 2026-10-23). Where a
  logo still intersects a window or strip, bake a boxblur patch into
  that shot's chain: patch rect = glyph rect expanded ≥30 source px
  on every side (glyphs must sit in the fully-opaque core), edges
  feathered by an alpha ramp (~22 px) EXCEPT edges that coincide
  with the frame boundary (no feather there — a rim over glyphs at
  the frame edge ghosts through). Readable broadcaster text must
  never survive in the person zone — and since 2026-10-25 this
  extends to ALL source text (lower-thirds, tickers, captions),
  not just logos: see the bottom rules. EXCEPTION (user 2026-12-01,
  Claude interview only): the mic flags inside the DUAL windows
  under the v8 push-out rule are accepted as-is (Felix flag reads
  "SILICON VALLEY GIRL") — this does NOT extend to CU windows
  (flags stay out, see the CU mic-top limits) or to lower-thirds /
  tickers / captions, which are still always excluded. (This is the
  landscape-reframe application of §3/§9a; the vertical
  default-keep rule is unchanged.)
- Production flow for the person zone: scene-detect shots → classify
  (CU / MED / strips) → measure faces on full-size stills → build the
  per-shot reframe graph → encode the reframed person-zone video as
  FRAGMENTED mp4 (ultrafast intermediate) so partial progress
  survives VM restarts and mid-encode frames can be spot-checked →
  render ONE sample frame per shot class and get the user's OK
  BEFORE the final compose (look approval) PLUS one verification
  frame per (sub-)segment (internal check — a sample per class
  does NOT certify the other segments) → compose (frost base +
  full-height person zone + ASS, veryfast crf20) → outro → Excel →
  coverage audit → 3 verification frames (§10/§15 as usual).
- Per-segment calibration (2026-10-24 Yahoo v5 lesson — the method
  gap behind the v4 strip defect): the strip RULES above existed,
  but the method said "one representative frame per shot class"
  and that one frame's windows were reused for every segment of
  the class. Different segments are different camera setups, and
  the reuse left centering errors of 47–192 px. Rules now:
  (1) A SEGMENT is the calibration unit, never the class: measure
  head centers/tops on EACH segment's own mid-frame and compute
  its own windows (x0/y0 per strip, scales set per class for a
  consistent look, with a per-segment UNIFORM fit factor when the
  taller 1080-zone crop would overflow the source — all strips of
  the segment share the factor, so equal head sizes still hold). (2) Intra-segment cuts: scene-detect EACH
  strip segment at low threshold (0.15) ON THE SOURCE — the
  stripped mini at 0.35 missed a close-up→two-shot cut; every
  detected cut splits the segment into sub-shots with their own
  windows, and a sub-shot that changes person count switches
  treatment (three-shot → close-up uses the CU formula, never
  force strips onto a close-up — it cut the guest's head top
  off). (3) Movement inside a segment (host turns from camera to
  guest over ~10 s): a fixed window cannot center a moving head —
  animate the crop x linearly between the two measured endpoints
  (frame-index expression, scale fixed) or split at a real cut;
  never leave a fixed window over a moving head. (4) Verify every
  (sub-)segment with at least one rendered frame before composing
  pieces; a class sample that passes does not pass the class.
- Frame-exact splicing (2026-10-24 user rule): a splice must not
  duplicate or truncate any frame anywhere, except deletions the
  user already approved (e.g. a removed political block, which is
  already baked into the reference timeline). Method: (1) snap
  every segment/sub-segment boundary to a frame number
  (round(t × fps)); a cut point IS a frame index — the new shot's
  FIRST frame; the previous sub-shot is [F_start, F_cut), the next
  [F_cut, F_end). (2) Build pieces with EXACT frame counts
  (frame-count trims, audio trimmed to the matching sample
  count) — never float-second cuts: float `-t` rounded each v4
  piece up ~2–3 frames and v4 gained 42 frames over v3. (3)
  Splice into the REFERENCE timeline (v3, never a drifted
  intermediate). Acceptance gate: the final file's total video
  frame count MUST equal the reference file's frame count
  exactly. (4) Junction check: for every new cut point, compare
  the two frames straddling the cut against the master at the
  same frame indices — continuous, no duplicate, no skip.
- Scene-detection + frame-count lessons (2026-10-24 Yahoo v5):
  (1) scene-detection values run systematically 1 frame LATE —
  the true cut = detected value − 1, and detection only nominates
  candidates: every cut must be confirmed by eyeballing the
  boundary frames on both sides. (2) A "false detection" verdict
  needs boundary-frame evidence on BOTH sides of the cut — a
  41699 detection once dismissed as false was a real cut (a
  close-up hidden inside a "close-up segment"). (3) Long segments
  (>300 frames) cannot be certified by 2 sample points: run a
  0.15-threshold scene scan over the WHOLE segment plus one
  internal verification frame every ~150–200 frames. (4) Total
  frame counts MUST come from `ffprobe -count_frames` real counts
  — never derive them from seconds × frame rate (a 1619.48 s
  estimate gave 48584 vs the real 48583, a 1-frame error that
  nearly polluted a splice).
- Logo-intersection completeness (2026-10-24 Yahoo lesson): after
  building the reframe graph, PROGRAMMATICALLY list every window —
  CU, MED and strips alike — whose rect intersects a logo/bug rect,
  and patch every one. The first Yahoo cut patched only the strips
  and the top-right bug; 7 CU/MED windows still showed a readable
  logo fragment ("…ance") in the corner.
- Compose-range method (2026-10-24 Yahoo lesson): when composing a
  range that does not start at 0, use TRIM filters on sequentially
  decoded inputs (trim + setpts re-zero, subtitles offset via a
  second setpts) — NEVER input `-ss` seeks into the fragmented
  reframe for a long compose: a ~1300 s seek stalled the filter
  graph ~2 frames in and the video froze solid while the audio ran
  on (the muxer duplicated the last frame to the end). A short seek
  for a single verification frame is fine.
- Piece-compose from a fragmented mini (2026-10-24 Yahoo lesson):
  when a replacement piece is composed from a mini with an input
  `-ss` seek, add `setpts=PTS-STARTPTS` to the mini input BEFORE
  the overlay — input-seek timestamps do not re-zero, and without
  the re-zero the overlay emits black frames until the seek point.
  (The same trap bites sample frames taken from a still-encoding
  mini; wait for the mini to finish or re-zero.)
- Final QC addition: run `freezedetect` (n=0.003, d=3) over the
  finished file — any long freeze is a defect, not a static shot;
  also spot-check frames just after every internal join/seam.
- Panel, exact geometry (all y are ASS bottom-anchored positions;
  user-confirmed by the approved Yahoo samples — landscape uses FIVE
  rows because the panel column is taller): header `本集生词 N 个` 66 px at
  (x=1200, y=100), left-aligned with the row text; progress `i/N`
  64 px gold at (x=1870, y=100), right-aligned. NO divider line is
  drawn in the landscape chain (an earlier draft claimed one — the
  approved frames have none); the header-to-first-row gap does the
  separating: first row EN top ≈154, i.e. 54 px below the header
  bottom, never overlapping. Column gutters: panel text inset 50 px
  from the zone boundary (x=1150 → text x=1200) and 50 px from the
  right frame edge (×N right edge x=1870 → frame 1920).
- Panel rows （横屏）: a 5-row window of distinct words ordered by
  most-recent occurrence; the CURRENT word is the BOTTOM row.
  Landscape selection rule, stated on its own (2026-10-31 user rule,
  supersedes the former color-only rule): the current word's EN, ZH
  and ×N all turn gold together AND the selected row carries a
  background bar visibly distinct from the panel frost — gold alone
  is not enough. The bar is confined to the selected row's slot
  (touches neither the adjacent rows nor the subtitle zone; exact
  color/geometry per the approved sample). Before the first word is
  spoken, the first window is shown from frame 0 with the first word
  pre-selected gold (§7 panel-timing rule); the window must never
  collapse to a single word at the moment the first word is spoken
  (2026-10-31 defect: the panel showed only the spoken word at that
  instant) — the first window persists with word 1 selected
  continuously until it is spoken, then advances without collapsing.
  Row pitch 144 px (v4, user-approved 2026-11-30; was 150, was 178 —
  tightened so the list clears the subtitle zone); within a row
  (bottom-anchored): EN at y_en, ZH gloss + phonetic at y_en+48,
  dots at y_en+80 — the v4 spacing (dots anchor superseded
  2026-12-13: 22pt at y_en+74, see bar/dots revision below). Measured ink gaps (v4): EN
  bottom → ZH top ~12 px, ZH bottom → dots top ~11 px, dots
  bottom → next EN top ~46 px — within a row tight, between rows
  loose, so no two rows or row elements ever touch or overlap.
  Row 1 EN y=200, row 5 EN y=776 (ZH 824, dots anchor 850, dots
  ink bottom ~846 with the 2026-12-13 dots revision).
  BOUNDARY RULE (user 2026-10-25): the panel BACKGROUND (frost)
  runs to y=1080, but the vocab LIST never enters the subtitle
  zone — the last row's dots bottom (~846) must clear the subtitle
  EN ink top (939) by ≥10 px (here ~93 px). Only background sits
  under the subtitles, never list text. Verify by frame check: no
  row element may touch or overlap any subtitle line.
  Panel v4 (user-approved 2026-11-30, supersedes the v6 spacing
  below for every new interview horizontal): ZH 64pt at y_en+48,
  dots 42pt at y_en+80, pitch 144. The selected-row bar is
  re-centred on that row's CONTENT (v4): bar top = word ink top −
  12, bar bottom = dots ink bottom + 12 (word ink top = y_en − 65
  for LEC 82 / y_en − 49 for LEPCur 62; dots ink bottom =
  y_en + 75); the bar's \p1 drawing coords are the rendered
  target minus the LBar style offset (+20,+10) — drawing x
  1170–1860, rendered x 1190–1880 — with 10–12 px padding above
  and below the row content. One LBar event per window, merged
  over adjacent windows with the same rect. The old
  selected-bar-bottom y_en+106 rule is retired.
  Bar/dots geometry revised (user-approved preview 2026-12-13,
  supersedes the v4 bar-contains-dots geometry above): the
  selected-row bar wraps only the EN+ZH content — bar top =
  y_en − 68 (EN ink top − ~7), bar bottom = y_en + 50 (ZH ink
  bottom + ~8) — and the dots sit BELOW the bar, never inside it
  or overlapping its shadow: dots 22pt, anchor y_en + 74, ink
  approx y_en + 57..+70, leaving ≥6 px clearance to the bar
  bottom above and to the next row's bar top below (pitch 144:
  next bar top = y_en + 76). Verify by frame check with the
  selected row at top/middle/bottom window positions: dots touch
  neither bar, gloss, nor next-row word.
  Dots spacing v6 (user-approved 2026-11-01, extended to ALL
  interview horizontals by user 2026-11-09) is superseded by the
  v4 spacing above for every new interview horizontal: ZH 42pt at
  y_en+39, dots 30pt at y_en+69, pitch 150, selected-bar bottom
  y_en+106 was the v6 rule. Measured ink gaps (black-background
  renders, 3 frames, 60pt panel): EN bottom → ZH top ~12 px mean
  (4–19), ZH bottom → dots top ~11 px mean (9–15), dots bottom →
  next EN top ~46 px mean (40–50); last-row dots ink bottom ~864
  vs subtitle EN ink top 946 (~82 px clear). The v2 offsets
  (+56/+108) measured dots bottom → next EN top ~1 px — that is
  why v6 moved ZH and dots up 17 px together.
- Each row: EN word (72 px, green #6EC88C; current word 82 px gold
  bold; phrases / words over 14 chars render smaller: 57 px,
  current 62 px gold) — ZH gloss + phonetic below it (64 px white;
  current 70 px gold), phonetic in a SINGLE slash pair AFTER the
  gloss — ×N right-aligned at x=1870 (57 px gray; current 64 px
  gold). ×N is a fixed right-aligned column at x=1870. Over-wide
  gloss lines (libass > 670 px) get a per-line {\fs} from the true
  libass width (fs = size×670/width×0.98; PIL ×0.695 is only the
  screen — CJK/IPA gloss lines run 0.60–0.65, so a PIL-only rule
  over-shrinks them).
- Dots row under each gloss (22 pt, anchor y_en+74, 2026-12-13
  revision; was 42 px at y_en+80): one dot per occurrence (capped
  at 14, scaled proportionally) — filled gold = already occurred
  (for the current word this includes the ongoing occurrence),
  hollow gray = remaining. The ×N number stays authoritative.
- Subtitles, exact geometry (2026-10-25 user rule, size order
  corrected the same day — see color/size order below): centered
  on the FULL frame (x=960), NO background — the lines float
  transparently over the person area and the vocab-panel
  background. EN 96 px white bold, \pos (960,964), measured ink
  top 939 (bottom ≈1007); ZH 80 px gold, \pos (960,1042),
  measured ink top 1020 (bottom ≈1070); EN/ZH ink gap 13 px,
  never touching. One clause per card; EN 1 line + ZH 1 line per
  card, always (see the card rule below — 2-line blocks are
  forbidden: they push the EN line up into the panel dots).
  Over-wide EN lines: an EN line whose libass-rendered width at 96
  exceeds 1840 px gets a per-line {\fs} (76–93,
  fs = 96×1840/width×0.98, from the TRUE libass width — PIL ×0.695
  is only the screen) so it still fits on one line; the same rule
  shrinks over-wide panel gloss lines to ≤670 px (see panel rows).
  Vocab words in the subtitle are highlighted yellow-bold;
  wrap-never-truncate: a clause that would wrap is split into
  more cards instead (EN wraps within the frame width, centered
  style — no line may touch the left/right frame edge, verified
  by frame). All Chinese text is Simplified Chinese (the
  reference frame's Traditional glyphs are NOT copied; §14b
  Traditional is TikTok-only).
- Color + size order (user 2026-10-25, per the MJ reference frame
  the user sent — the user confirmed 2026-10-25: follow THAT frame
  for sizes and colors, no further re-derivation; these values are
  FROZEN): four treatments as in the reference — vocab EN GREEN
  (#6EC88C, ASS &H008CC86E — the reference's mint, deepened only
  enough to read as green on our brightened frost, where the
  earlier pale mint #C7D8C7 washed out to white), vocab ZH white,
  subtitle EN white bold, subtitle ZH GOLD (#FFC61A, ASS
  &H001AC6FF — the reference's gold, deepened only enough to read
  as gold on frost, where the earlier pale gold #F5D67B washed out
  to near-white). The current-word highlight uses the same gold.
  Note, as in the reference: vocab ZH and subtitle EN are both
  white by design — told apart by size (64 vs 96) and weight
  (regular vs bold). Size order, largest to smallest: subtitle EN
  96 > subtitle ZH 80 > vocab EN 72 > vocab ZH 64. (The subtitle
  ZH is deliberately LARGER than the vocab EN here — the earlier
  v6 demo had it inverted, 42 vs 56, and the hierarchy read
  backwards against the reference.)
- Subtitle center is the FULL frame (x=960). Code-sync note
  (re-synced 2026-12-13, supersedes the 2026-12-01 note which
  claimed a sync that was not in the shipped code): clipper.py
  build_ass_landscape constants now match this section — LEN 96,
  LZH 80 #FFC61A, LHh 66, LE 72 #6EC88C, LEC 82, LEP 57,
  LEPCur 62, LZHn 64, LZHCur 70, LCt 57, LCtCur 64, LDots 22,
  LSUB_CX=960, panel pitch 144, row offsets ZH +48 / dots +74,
  row 1 EN y=200, subtitle centers EN (960,964) / ZH (960,1042),
  LBar selected-row bar x1190..1880 / y_en-68..+50 drawn via
  \p1. Smoke-verified 2026-12-13 (ASS styles/bar/dots anchors).
  2026-12-01 bug fix folded in: the v3 EN {\fs} script computed 74
  {\fs} but its insertion regex never matched (missing the leading
  "{" before \pos), so 0 were applied — the {\fs} rule now lives
  in build_ass_landscape with the brace matched, PIL screen then
  libass-verify, and the corrected v4 ASS carries 72 EN {\fs}
  (77–93) + 6 gloss {\fs}, all libass-verified ≤ limit.
  Dots filled #F5D67B was verified already matching the delivered
  v6d file (shared _dots_str) and left unchanged. The frozen values
  in this section are canonical.
- Subtitle vocab highlight (both orientations): vocab words inside
  subtitles are yellow #FFFF00 bold ({\1c&H0000FFFF&\b1}), same
  mechanism as vertical (§9).
- Subtitle cards, one clause per card (user 2026-10-25, from the
  v6b g73 defect): a landscape subtitle card is ALWAYS EN 1 line
  + ZH 1 line, never more. A 2-line ZH block shifts the whole
  block upward (EN center pulled to y=885) and the EN line then
  collides with the panel's last-row dots — the
  g73 frame showed the EN line and the panel dots touching
  (dots bottom then 908; current geometry ~846, EN ink top 939). So:
  any sentence that would wrap to 2 lines in either language is
  SPLIT by clause boundaries (then phrase/comma boundaries if a
  single clause still overflows) into more cards, EN/ZH paired per
  card, times split by word timestamps — the same clause-split
  method as the vertical safe-zone rule (§9). Multi-line shift
  arithmetic is therefore retired for landscape: no card ever
  needs it, because no card ever has 2 lines. The panel boundary
  (dots ~846 vs EN ink top 939) holds precisely because every
  card is
  1+1 lines.
  Anchor alignment (2026-10-25 Yahoo v6c lesson): a Chinese cut
  placed by proportional position can misplace a distinctive ASCII
  token (person/brand/number name, upper-case or numeric) into the
  neighbouring card — anchor the Chinese cut to that token
  instead (extend the previous card's last Chinese word past the
  punctuation, or cut the next card's first word forward),
  provided the anchor sits within half a span of the proportional
  target (guards against false matches); Chinese punctuation
  boundaries set by the translator still take priority over
  anchors.
  Chinese split must never break a word (2026-10-25 Yahoo v6c
  lesson): a card split that lands inside a Chinese word (e.g.
  构建|自己, 应该|建立 split across two cards) is a defect even
  when both cards stay within 1+1 lines. Split only at word
  boundaries; if a balanced split would cut a word, move the whole
  word to the next card. QC: re-joining the split cards' Chinese
  must reconstruct the original sentence character-for-character —
  no character lost, duplicated, or stranded. This applies to the
  vertical clause splits (§9) as well as landscape cards.
  Numeric tokens stay whole (2026-10-25 Yahoo v6c lesson): a number
  with its unit or percent sign (e.g. 80%) must never be split
  across cards — if a split would separate the number from "%" or
  put the token itself across the boundary, move the whole token
  to the next card. This extends the ASCII-token anchor rule above
  to numbers and percentages, which the anchor rule alone did not
  catch.
  Bilingual word-alignment (user 2026-10-31): every card's ZH must be
  the translation of exactly the EN on that card — cut points at
  bilingual-aligned semantic boundaries, not independent EN-clause /
  ZH-proportion cuts. No ZH word may appear on a card before its EN
  counterpart appears on that card, and vice versa; where the old
  independent splitting disagrees with alignment, alignment wins.
  QC: each card's EN and ZH, read together, must cover the same
  spoken content.
  Rework junction check (2026-10-25 user rule): after any rework
  that touches a contiguous block (re-translation, re-cut,
  re-build), verify BOTH ends of the adjusted block before
  delivery: the subtitle-card timeline must neither overlap nor
  drop/duplicate a card across either junction, frame-check both
  sides of each junction, and confirm audio/video continuity at
  the rebuilt pieces' splice points; report both junctions
  explicitly.
- Outro: `make_outro_landscape()` renders the same 4 s fan-group card
  at 1920x1080 (same texts/brand); append with `concat_mp4s()` exactly
  like vertical (§14a). The 4 s does not count toward the §12 cap.
  (2026-11-30 user rule: new landscape interview videos use the vocab
  review outro instead — §14c; the 4 s card stays only for
  re-assembling already-made videos.)
  Plus the §0 attribution line in small gray text beneath the fixed
  card copy (via the `source_line` parameter):
  `原视频：{频道名}《{原标题}》` — mandatory on every video, the fixed
  card copy itself stays unchanged.

### 9a. Logo exclusion — keep by default (2026-10-20 user rule)

- Burned-in logos stay VISIBLE by default — see §3. Removal (crop /
  inpaint) only when the logo appears rarely/briefly; never blur it.
- If cropping is chosen (rare-logo case): keep top offset=0 to preserve
  speakers' heads (2026-10-17 lesson: top=85 cut off heads).

Do NOT use tight per-speaker crops — they don't suit vertical display
(user feedback 2026-10-16: "裁剪的话不适合竖屏显示").
- **Evaluate whether to crop at all** (2026-10-19 user rule): for
  multi-person interviews / talk shows (hosts + guest on couches),
  a fixed center crop inevitably cuts speakers out of frame — sometimes
  the speaker is invisible, sometimes a wide shot becomes a corner.
  Per video, assess: if nobody in frame needs hiding (no anti-China
  individuals, no content requiring removal), prefer NO crop —
  letterbox the full 16:9 frame instead of cropping. Leave any corner
  logo visible (§3); do not blur it.

### 10. QC the render

- Frame 0: no logo, no ident, clean interview picture.
- Spot-check 3 subtitle sync points (beginning / middle / end).
- Audio present, 30fps, yuv420p, `+faststart`.
- Generated-audio sound standard (2026-11-01 user rule): clean and
  bright - no noise, no muffled syllables. A noisy or muffled render
  is reworked, not shipped.
- **Trim precisely at user-visible cut points** (2026-10-19 lesson):
  NEVER use stream copy (`-c copy`) with `-ss` before `-i` for the
  video start/end — the cut snaps to the nearest keyframe and leaves
  a sub-second residue of the removed footage. For any cut the viewer
  will see, re-encode (`-ss` before `-i` + NVENC/libx264 is both fast AND
  frame-accurate); reserve `-c copy` for mid-video joins only.
- **Find the TRUE start of a segment to cut** (2026-10-20 lesson):
  when locating a segment for removal, do NOT cut at the first keyword
  hit. The real start is often earlier than the obvious keyword — e.g.
  a phone call begins when the phone rings, not when someone says
  "put him on speaker". After keyword search, walk BACKWARDS through
  the transcript AND spot-check frames to find where the segment
  actually begins, then verify the cut by watching the first
  10 seconds after the junction.
- **Mechanical gates do NOT certify translation (2026-10-25 Yahoo
  v6c lesson)**: v6c passed every mechanical gate — exact frame
  count, clean decode, freeze only on the outro card, panel
  boundary, 675 cards all 1+1 lines — and still reached delivery
  with a ~46-segment shifted translation block. Delivery QC must
  therefore include the §5 translation-shift audit (semantic
  EN-ZH correspondence scan + eye-check of block head/middle/
  tail) as a SEPARATE gate; a file that passes only the
  mechanical gates is not cleared for delivery.
- **Post-render political re-scan (2026-10-25 Yahoo v6d method)**:
  after the final render, scan the full burned subtitle text plus
  the vocab-panel text for political keywords and read every hit
  in context; separately verify that every marker phrase of any
  block cut at §6 is ABSENT from the finished video. This is a
  post-render gate, distinct from the pre-compose §6 screening —
  a cut that was decided but not actually removed must be caught
  here, not by the user.

### 11. Covers — two ratios

- `clipper.make_covers()`: from a clean interview frame (person not
  stretched; burned-in logos stay visible, never blurred), produce BOTH
  `cover_34.png` (900x1200; 1080x1440 same ratio also accepted)
  and `cover_43.png` (1200x900), each laid out for its own
  ratio — never blur-pad one ratio into the other (§27f).
- Cover copy hierarchy (2026-10-21 user final, three rounds): top
  kicker in small text (guest + topic only); headline line 1
  「英语听力精听课」 (English-listening first); headline line 2
  「真实对话精练」 (never 「必练」); one subtitle line carrying
  「高中 · 四六级 · 雅思」 + vocab count + episode count; keep all
  copy minimal. Gold on covers is #FFD700.
- Each cover carries: kicker line, the two-line headline, the
  subtitle line (高中 · 四六级 · 雅思 + 生词数 + 集数）, and the account
  badge. Title text must be large, centered, high contrast. 4:3
  与 3:4 元素必须一致：副标题白色、底部带账号徽章（2026-11-30
  用户指出两版不一样后修正，旧 4:3 副标题金色、无徽章）。
- Cover heads must be real photos of real people — never AI-generated
  or spliced heads (2026-10-17 user rule).
- Cover rework rule (2026-10-17 user rule): when the user asks to change
  one item on a cover (e.g. the vocab count), work from the
  user-confirmed original version and change ONLY the authorized item —
  no re-composition, no background repainting, no title or background
  color change. If a rework goes wrong, revert to the user's original
  attachment and stop producing new versions.
- 16:9 covers (Bilibili/YouTube, 2026-11-01 SpaceX method): reuse
  the approved design and the approved photo — crop the photo out
  of the approved 4:3 cover, do not pick a new frame; copy text
  character-for-character, only changing the aspect ratio. No
  episode-number badge on 16:9, same as 4:3.

### 12. Episode splitting (content over 59 minutes)

Splitting rule (user, 2026-10-20 — replaces the old "greedy 59-minute
chunks" rule): decide the episode COUNT first, then divide the total
duration EVENLY. Never fill the early episodes to 59 minutes and leave a
stub of a few minutes at the end.

- Per-episode content cap: 59 minutes. The 4 s outro (§14) does NOT count
  toward the cap; it is appended after the content.
- Episode count: `n = ceil(content_seconds / 3540)`. If `n == 1`, single
  episode, no split.
- If `n >= 2`: per-episode target = `content_seconds / n`. Cut at the
  subtitle segment boundaries (never mid-sentence) nearest the cumulative
  targets `target, 2*target, ...`.
  Example: 121 minutes → `n = ceil(121/59) = 3` → 3 episodes of about
  40.3 minutes each (NOT 59 + 59 + 3).
- Smooth cuts (user, 2026-10-20): a segment boundary is necessary but NOT
  sufficient — the speaker must have finished the thought. After picking
  the naive boundary, the agent must READ the transcript around it. If the
  sentence ends but the topic clearly continues (the speaker is mid-answer,
  enumerating, or building an argument), DELAY the cut to the point where
  the topic/answer actually completes. Keep the delay modest — tens of
  seconds, as a guide ≤ ~60 s — and accept slightly uneven episode lengths;
  never chop a speaker off mid-thought, and never let the delay push an
  episode over the 59-minute cap.
- Every published episode then gets the 4 s fan-group outro appended
  (§14). Hard rule: content + outro must stay under 1 hour total.
- Each episode's vocab is computed INDEPENDENTLY from that episode's own
  segments only (re-ranked, no count cap, each with a Chinese gloss) — never
  shared or pooled across episodes. This isolates rework: if one episode
  has a problem, only that episode is re-processed; the others are
  untouched. Count verification per episode (user, 2026-10-20): zero
  ghost words, and every displayed ×N must equal the panel's actual
  matchable occurrences (inflected forms count). Any word that never
  triggers in its episode is dropped before composing.
- Each episode is rendered as its own video (compose per episode range)
  with its own vocab panel. Own covers per episode too.
- Title suffix per episode: （上）/（中）/（下） or 第1集/第2集…,
  e.g. `马斯克：SpaceX年化收入剑指5000亿美元至1万亿（上）`.
  Tags stay the same on every episode. Publish episodes in order.

### 13. Excel vocab list - RETIRED 2026-11-01 (replaced by §23 Word docs)

- Do NOT generate an Excel vocab list for new videos. The fan-group
  download doc is the §23 Word doc (subtitle sentences; interviews
  add the vocab table in the same file). History: the Excel file
  (`clipper.make_vocab_excel` -> `{video_title}.xlsx`, columns 序号 |
  单词 | 中文释义 | 出现次数） was the download doc before the
  2026-11-01 Word-doc rule; it is no longer produced.

### 14. 4-second fan-group outro

- Every published video/episode ends with a 4 s end card:
  `clipper.make_outro(vocab_count, out_mp4, badge)` renders the card to mp4.
- Card design (1080x1920, brand style): gold speech-bubble icon,
  `加入粉丝群` / `领取本集生词清单` / `{N} 个生词 · 中英对照 Word`,
  account badge at the bottom. Silent audio.
- Vertical outro measured geometry (clipper.make_outro_card, font
  Noto Sans CJK Bold unless noted): vertical gradient
  (8,14,38)→(26,44,96); gold glow ellipse [340,380,740,700] blur 40
  alpha 30; gold bubble rounded rect [390,480,690,660] radius 45 fill
  (255,200,70), tail triangle [(470,650),(440,720),(530,650)];
  群 64px centered in bubble, dark text (12,18,44) at y=530;
  加入粉丝群 110px gold (255,200,70) at y=800; 领取本集生词清单
  72px white at y=960; {N} 个生词 · 中英对照 Word 48px gold,
  Regular font, at y=1070; account badge 52px white Regular at
  y=1700; source line 30px gray (150,160,175) Regular at y=1800.
  Outro segment encode: still loop 30 fps, NVENC (h264_nvenc, CQ 21) when a GPU is present, else libx264 veryfast crf 20 (see §0 routing)
  yuv420p, AAC 48 kHz stereo, silent audio, 4.0 s, +faststart.
- No QR code on any fan-group card (2026-10-30 user rule: the user
  has not provided a group QR code; do not invent or place one).
- The 4 s is appended AFTER the episode's content (content length per §12);
  it does not count toward the 59-minute per-episode cap.
- Landscape interview outro (clipper.make_outro_landscape, used by
  landscape interview videos): vertical gradient (8,14,38)→(26,44,96);
  gold glow ellipse [760,110,1160,430] blur 40 alpha 30; gold bubble
  rounded rect [810,180,1110,360] radius 45 fill (255,200,70), tail
  triangle [(890,350),(860,420),(980,350)]; 群 64px dark (12,18,44)
  at y=232; 加入粉丝群 104px gold (255,200,70) at y=480;
  领取本集生词清单 68px white at y=630; {N} 个生词 · 中英对照
  Word 46px gold Regular at y=724; account badge 44px white
  Regular at y=970; source line 28px gray (150,160,175) Regular at
  y=1022. Same texts/brand as the vertical card, same 4 s silent
  segment encode.
  NOTE (2026-11-30 user rule): new landscape interview videos use the
  vocab review outro (§14c) instead of this fan-group card; this
  function stays only for re-assembling already-made videos.
- Landscape variant (1920x1080, used by the §18/§19/§21 outros;
  parameters from the verified listening EP1 build, 2026-10-30):
  vertical gradient (8,14,38)→(26,44,96); gold glow ellipse
  [760,90,1160,410] blur 40; gold bubble rounded rect
  [810,170,1110,350] radius 45 fill (255,200,70), tail triangle
  [(900,340),(880,410),(970,340)], 群 64px centered in bubble, dark
  text (12,18,44); 加入粉丝群 110px gold (255,200,70) at y=470;
  benefit line 72px white at y=620; item line 48px gold at y=730;
  account badge 48px white at y=960. All text Noto Sans CJK Bold,
  centered at x=960. Silent audio, 4 s.
  NOTE: the new-line landscape outro values above differ from the
  interview landscape outro values in the previous paragraph — they
  are two distinct frozen specs (new-line vs interview), not a
  conflict. Use the new-line values for §18/§19/§21 and the
  interview values for landscape interview videos.

### 14a. Final assembly — main + outro (source card cancelled 2026-10-16)

- The finished video is: main video (§9) + 4 s outro (§14), joined with
  `clipper.concat_mp4s([main_mp4, outro_mp4], final_mp4)`.
- Total must stay under the platform limit (§12). If main + 4 s exceeds
  1 h, split into episodes FIRST (§12), then assemble each episode.
- 横屏采访复习片尾（§14c）总时长 = 页数 × 5 秒，不计入 59 分钟
  内容上限，但内容 + 片尾仍须 < 1 小时。

### 14b. Traditional Chinese version (for TikTok)

- TikTok audience (Taiwan/HK/overseas) reads Traditional Chinese.
- Generate a second version: convert ALL Chinese text (subtitles `zh`,
  vocab glosses) via `clipper.to_traditional()` (OpenCC s2t) BEFORE
  composing. Use `clipper.vocab_to_traditional(vocab)` and
  `clipper.segments_to_traditional(segments)`.
- Pass `traditional=True` to `clipper.compose()` and `make_outro()`
  for Traditional cards and panel headers. (Source intro cancelled 2026-10-16.)
- The Traditional version goes to TikTok; Simplified goes to Douyin.
- Titles/descriptions/tags should also be in Traditional for TikTok.
- 2026-11-01 扩展：简繁双版现适用于 4 种视频，见 §24a；本条仍为采访线繁体版的实现方法（convert BEFORE composing）。

### 14c. 横屏采访生词复习片尾（2026-11-30 用户令）

- 横屏采访视频的片尾自 2026-11-30 起改为生词复习屏，替代原来的
  4 秒引客入群卡（`make_outro_landscape` 的横屏采访版不再用于新
  制作的横屏采访视频）。竖屏 4 秒引客入群卡（§14）与 §18/§19/§21
  新线片尾一律不动。
- 内容：本集全部生词 + 短语，按 §7 分级与频次顺序排列（短语按
  tier 2 与 tier 2 生词按频次交错），分页展示。
- 版式（1920x1080，实测值，函数 `clipper.make_review_card_landscape`）：
  深色近黑底，§14 品牌渐变 (8,14,38)→(26,44,96)；左上标题“总复习”
  68px 粗体白 (72,56)——标题字体用 Noto Serif CJK Bold（SC），不
  用 Sans Bold：Sans Bold 会把“复”压扁（日扁成曰状、夊被压缩，
  2026-11-30 用户两次指出），Serif Bold 的总/复/习比例才标准；
  副标题“本集 N 个生词”34px 灰 (72,150)，
  N = 生词数 + 短语数；右上页码“第 X / Y 页”34px 浅灰，右缘
  x=1848；3 列 × 6 行 = 每页 18 条，列 x=72/680/1288（列宽 560），
  首行 y=270，行距 132；每条：词/短语 44px 粗体白（超宽自动缩至
  32px）+ 词性小字 28px 灰（v./n./adj./phr. 等，释义步骤按片中实际
  用法逐词标注，短语统一 phr.）+ 简体中文释义 34px 金
  (245,214,123) + 出现次数金 pill ×N（仅次数 >1 时显示）；§0 来源行
  只在末页底部小灰字 24px 居中。
- 简体字硬要求：用户发的参考截图为繁体，仅作版式参考；渲染出的
  每一页必须全是简体中文（标题、副标题、释义、来源行逐字核对，
  總→总、複→复、個→个、攝→摄、壓→压、開啟→开启、機會→机会等）。
- 字体硬要求（2026-11-30 修正，用户指出“复习”二字变形）：Noto
  Sans CJK 的 .ttc 是字体集合，index 0 = JP、1 = KR、2 = SC、
  3 = TC、4 = HK。PIL 不指定 index 默认取 0（日文字形），复/习
  等字在中文读者看来就是变形的。`clipper.py` 所有 PIL 文字一律
  经 `_cjk_font(path, size)` 取 SC（index=2），不许直接调
  `ImageFont.truetype`；ffmpeg drawtext 不许用 fontfile 指 TTC，
  改用 fontconfig 写法 `font='Noto Sans CJK SC'`；ASS 字幕的
  fontname 本来就是 `Noto Sans CJK SC`，不受影响。同类问题举一
  反三：封面（`_cover_text`）、竖屏/横屏引客入群卡
  （`make_outro_card` / `make_outro_card_landscape`）用的同一批
  字体调用，已一并改成 SC。
- 每页 5 秒，静音；编码与 §14 片尾一致：libx264 veryfast crf20，
  yuv420p，静音 AAC，+faststart（函数
  `clipper.make_outro_review_landscape`；样张 PNG 留在
  `<out_mp4>.pages/`，首页/中间页/末页须目视验收）。
- 总时长 = 页数 × 5 秒（见 §14a）。

### 15. Publish

- Upload the FULL-QUALITY master (the final composed mp4) to the
  platforms — NEVER a recompressed preview. Heavily
  compressed uploads (e.g. crf 28) soften subtitle/vocab text edges;
  platforms re-encode anyway, so give their encoder the best source.
  Compressed copies are for review links only. HIGH-DEF RULE
  (2026-12-01 user order, highest priority, supersedes the
  1080p crf28 upload-copy workaround used for the Claude
  interview's first publish): a Douyin video MUST be high-def —
  never compress it for upload. Upload the MASTER FILE itself
  (1080p crf20), never a transcoded lower-quality copy. When the
  platform's web uploader cannot take the master directly (Douyin
  web single-file limit ~100 MB), relay it through Google Drive:
  upload the master to Drive, download it in the browser, then
  upload that file to Douyin — the file that reaches Douyin is
  still the master, byte-identical, never recompressed.
- Douyin creator platform: upload the mp4, title = conclusion
  sentence naming the speaker (§16), visibility 公开, publish time
  per the user's slot (interview line fixed 18:20; a user-selected
  time is never changed).
- Account: Douyin ID RealtalkEnglish, display name RealTalk英语精选
  (user-confirmed 2026-11-29 — this is the correct account,
  supersedes the old tanjian89 handle) — the account mark text on
  Simplified new-line videos (§18/§19/§21); Traditional versions
  carry EK英語 (§24a).
- Topic tags: platform cap is 5 tags. Add the interview's tag group
  (up to 5); verify each tag actually landed — the platform
  sometimes drops tags, and adding a tag requires clicking the tag
  once then selecting it from the dropdown (font color change
  confirms it, §16). If a tag group has more than 5 tags, the
  selection is TBD — the user decides which 5 ship; do not silently
  drop tags.
- Interview AI declaration (all platforms, 2026-11-01 rule): real
  interview footage is NEVER marked AI-generated. If a submission
  form opens with AI-generated already selected, change it to
  无需添加自主声明 before submitting (2026-11-01 Douyin case: the
  form opened with AI-generated selected; changed). Bilibili: tick
  自制声明, leave AI-generated unticked. New-line AI-generated
  videos are the opposite (§20d requires the AI-generated tick) —
  do not confuse the two lines.
- Tag verification includes capitalization: after point-picking
  tags, verify the page's actual display, including case. If the
  platform normalizes case (2026-11-01 Douyin case: #spacex
  lowercase vs requested #SpaceX), report it; do not re-edit on
  your own. Same topic + same count is not a missing tag.
- User-uploaded, unpublished drafts: when the user has already
  uploaded the video file and left it unsubmitted, only complete
  the metadata (title, description, tags, collection, covers,
  declarations). Do not touch the video file and do not change
  the user's scheduled publish time.
- Post-submission re-open check (mandatory, all platforms): after
  ANY submission, reopen the video/manuscript page and verify
  title, description, tags, partition, cover, declarations, and
  scheduled time against the assignment, using what the reopened
  page shows — never what the submission form showed. Long-text
  fields especially: a first fill does not always persist
  (2026-11-01 Bilibili case: the first description fill did not
  stick; reopening still showed the old placeholder, so it was
  re-entered by direct key presses and re-verified). Any mismatch
  is reported before any further submission.
- Uploads go out directly: files marked for upload are uploaded
  without asking the user for permission each time (2026-10-27
  user rule).
- Report back the work ID. Deleting/replacing an already-published
  version is a separate user-confirmed step.
- TikTok: Traditional versions publish here (§24a); Simplified
  goes to Douyin. TikTok handle @realtalkwithai, display EK英語.

### 16. 切片 — 从成片切短视频矩阵（2026-10-27 用户立下，通用）

- 只从已交付的成片母带直切：ffmpeg 按段边界精确截取、重编码，画面、字幕、生词栏原样保留；不重渲染、不改布局、不碰母带与段数据；绝不含片尾卡；绝不起于半句、止于半句。
- 选段标准（按序）：反直觉结论、具体数字或例子、生词密度高、完整问答；跳过自我介绍、寒暄、过渡语。
- 分层：获客层 30–90 秒（一个结论加一个例子）；承接层 1–3 分钟（一个完整问答加生词）；完整版只做合集锚点，不考核播放量。
- 一次性交付审核：同一访谈的全部切片一次交齐给用户审片（附每支的母带时间、标题、描述、标签），不一支一支零散交付。
- 审核门禁：用户审完定夺（可整批通过或单支调整）后才可上传；任何一支用户没点头的不传；发后不删改重传（§9c）。
- 上传节奏：通过后按顺序上传，**只在周一、三、五发布**（2026-11-22 用户令，取代 2026-10-28 的“一天一支”；见 §20d 发布日历）；窗口沿用 18:20。
- 封面：切片一律使用其完整视频的封面，不再每支单独配封面帧；封面要横竖两张：横封面 4:3、竖封面 3:4（版本以完整视频所用为准）；每支封面写上第几集（如“第2集”，金色，照片下方黑底居中）。
- 完整版封面：完整版视频的封面写上“完整版”（金色，照片下方黑底居中，与切片第X集同款式）；横竖两张：横封面 4:3、竖封面 3:4。完整版字一律居中，不放侧边（2026-10-29 用户纠正）。
- 换封面方法：走已发布/已排视频的编辑页“设置封面”（发布页上传按钮对浏览器代理无响应，编辑页可用；提交后进修改审核）。审核中的视频无编辑入口，换封面须等审核回到定时发布中或发布后。
- 封面先行（2026-11-04 用户令）：新提交必须先传上自定义封面并确认预览，封面传不上去就不提交；不再先提交、后走编辑页补封面（EP2 教训：提交后编辑页提交按钮因修改审核中变灰，封面落不上）。
- 引流：每支切片发布后，在评论区发一条并置顶：“完整版在主页合集《访谈完整版》”。
- 标题与描述：由助手自行把握，但必须遵守账号文案口径（只写客观事实，不自夸；描述末尾带来源行「原视频：{频道名}《{原标题}》」；标签沿用该访谈的标签组）；标题须为结论句，并写明是谁说的（说话人署名）。
- 话题添加方法（2026-10-28 用户指点）：输入话题后要点一次话题、再从下拉列表里选，才生效（生效后字体颜色会变）；上限 5 个。
- 合集归属：切片进该访谈的切片合集（每访谈一个）；完整版进全账号共用的「访谈完整版」合集（收全部已发布完整视频）；完整版合集封面不带人名。
- 上传分工：完整版文件大，由用户自己传；切片由助手传。

### 17. 分工 — 助手做 vs 提醒用户做（2026-10-27 用户立下，通用）

助手做的事（不用用户动手）：
- 全流程代跑：三层审查、双平台同源核查、转写、翻译、生词、合成、核实截图、视频封面与合集封面设计。
- 切片：从成片直切、批量交齐审核、标题/描述/标签把握、合集归属。
- 网页端操作：建合集、换合集封面、往合集加视频、按顺序上传已通过审核的切片（只在周一、三、五发布，2026-11-22 用户令；窗口 18:20）。
- 数据复盘：每支发完 72 小时看 2 秒跳出率、完播率、单支涨粉数、合集新增关注并汇报。
- skill 维护与 GitHub 推送（走 GitHub 连接器，用户在卡片上确认后直接发布，不用给 token）。
- 上传文件直接传：标记为上传的文件不用每次问用户要允许（2026-10-27 用户立下）。

必须提醒用户做的事（每项都要列入交付清单，不能只在聊天里提一句）：
- 审片定发：成片与切片批量审核，用户说"发"才发；没点头的不传。
- 完整版自己上传（文件大）。
- App 内置顶轮换：置顶位固定 3 个（最新完整版、数据最好切片、机动 1 个）；每出新访谈，提醒用户把置顶换成最新完整版（置顶网页端失败，只能 App 内做）。
- App 内看审核通知：视频被判不适宜公开等情况，以 App 审核通知为准。
- App 内改简介、头像（如需）。
- 选片拍板：三层审查命中、台湾话题例外等，必须用户定夺后才开工。
- 推送确认：在推送卡片上点确认，助手直接发布（不用给 token）。

## Workflow with the user

- User sends a URL → run stages 1–7 → sample frames for approval →
  full render → user verifies the finished video → publish only on the
  user's explicit go-ahead.
- Orientation: the user says 横屏 or 竖屏 per video (default 竖屏）;
  横屏 uses §9L functions, everything else is identical.
- **Progress estimates are re-based every round (2026-10-25 Yahoo
  v6c lesson)**: never carry an estimate over from a previous
  round — the v6b round's "1–1.5 hours" was quoted for v6c after
  the scope had changed (color deepening + clause re-splitting
  forced a full re-render), and had to be corrected to ~2.5 hours.
  Recompute from the CURRENT round's measured piece speed and
  remaining piece count, and always present the number as an
  estimate, never a commitment.

## Files

- `clipper.py` — the whole pipeline as importable functions + CLI helpers.
- `run.py` — `python run.py --url <youtube-url>`: guided full run;
  `python run.py --build-exam-words`: one-time exam-word build.
- `requirements.txt` — Python dependencies.

### 9b. v12 定稿布局（2026-10-16 用户确认，仅适用于该视频）

- 生词栏：4 行（非 5 行），中英同字号 52，选中时中英×n 全部变金色，无背景高亮条；未选中词白色、小一号（44 vs 选中 52）
- 视频居中：横中线在 y=960（VID_Y=656）
- 字幕：EN y=1330，ZH y=1430（间距 100）
- （该视频的 logo 处理方案，用户单独决定：开场 0-20s 姓名条时段用 AI inpainting 去 logo；20s 后对称裁剪去 logo，top offset=0 保头部）
- 无 2 秒来源卡；片尾保留 4 秒进群卡
- 输出 <1GB

### 9c. 长期规则补遗（2026-10-16/17 用户立下，之前漏记；方向见 Orientation map：标【竖】的仅竖屏，其余共用）

- **核实截图必须带字幕**：发布前的开始/中间/结束 3 张截图必须含字幕区+生词栏完整界面，无字幕用户无法审批布局
- **插图可放生词界面左侧**：独立于裁剪方案的长期要求
- **不压制画质**：成片在 1GB 上限内用原画质直接发布，不为上传压缩（2026-10-17 用户否决压缩提议；2026-12-01 用户重申为最高优先级：发布抖音的视频一定要高清，直接传母版原文件，取消一切压制版上传副本；浏览器直传走不通时经 Google Drive 中转，见 §15）
- **发后不删改重传**：标题、描述、封面、标签发布前一次弄对，发出去就别动——同一视频删掉原样重传会被平台去重机制判"重复/搬运"压推荐，已跑起来的版本删掉等于浪费推荐 momentum（2026-10-18 v13 教训）
- **生词栏标题**（"本集生词 N 个"）：与生词列表左对齐并拉开距离，不得重叠
- **面板位置**【竖】：y=180，接近灵动岛但不被覆盖（v13 定版）
- **剪辑范围变化后生词重梳**：重剪后生词表按新范围重新提取
- **封面用户图零修改**：用户提供的封面截图一像素不能改，只能在文字区等背景元素叠加，前景零遮挡

### 9d. MEMORY–SKILL 同步铁律（2026-10-17 教训）

- 用户关于视频制作的任何新要求/取消/修改，**同一 turn 内必须同时更新 MEMORY.md 和 SKILL.md**，做完前者不许开始干活
- SKILL 是唯一执行依据：渲染前对照 SKILL 逐项检查，不凭记忆
- MEMORY 与 SKILL 不一致时，以用户最新指示为准，并立即修正落后的一方

### 9e. Skill 维护规则（2026-10-17 用户立下）

- 用户提新要求时：skill 里已有 → 不动；没有 → 补上；有冲突 → 用最终选择的要求，把冲突的旧条删掉
- 目标：skill 里没有重复、没有冲突的要求

### 9f. 渲染中自核（2026-10-17 用户立下）

- 渲染过程中必须自己核对：抽帧检查声音与字幕是否一致（随机抽 3-5 处，听音频对字幕）
- 发现不一致立即停渲修复，不把问题留给用户发现

### 9g. 要求分类规则（2026-10-17 用户立下）

- 用户每提一条要求，先自行判断是**通用要求**还是**仅适用于该视频**：
  - 通用要求 → 按 §9e 规则更新到 skill（已有→不动，没有→补上，冲突→用最终版删旧条，保证无重复无冲突）
  - 仅适用于该视频 → 不更新到 skill，只在该视频执行
- 本条元规则本身是通用要求，已记入 skill

## §18 沉浸式英语听力练习（2026-10-29 用户立项，取代已取消的 AI 英语短剧线）

Collection name on Douyin: 沉浸式英语听力练习. Audience: primary / middle /
high school students (NOT the interview line's adult CET-4 / IELTS audience).
Format reference ONLY: VibeEnglish《沉浸式英語聽力練習》(YouTube USt5BeZp9Qs).
Study its layout, pacing and sentence pattern; NEVER copy its sentences,
topics or artwork. All scripts are original, proprietary content.

### §18a Format (measured from the reference, 2026-10-29)

- Landscape 1920x1080. No vocab panel, no word card, no interview-style
  vocab sidebar anywhere in this line.
- One sentence = 4 renditions in fixed order: (1) blind listen, female
  voice; (2) blind listen, male voice; (3) with subtitles, female voice;
  (4) with subtitles, male voice.
- Blind screen (measured EP1 build): vertical gradient
  (11,30,58)→(5,11,22); headphones icon in cyan (111,195,232):
  headband arc [760,250,1160,650] start 180 end 360 width 22, ear
  cups rounded rects [730,450,812,630] and [1108,450,1190,630]
  radius 32; the word “Listen” in DejaVu Sans Bold 120px white,
  centered at x=960, top y=700. No sentence text, no subtitles, no
  translation on this screen.
- Subtitle screen (measured EP1 build, FROZEN — EP1 approved for
  publishing 2026-10-30): vertical gradient (47,111,168)→(27,74,117);
  sentence number in DejaVu Sans Bold 56px white at (60,42);
  account mark “RealTalk英语精选” in Noto Sans CJK Bold 40px index=2
  white, right edge x=1860, top y=48; English sentence in DejaVu
  Sans Bold starting 68px, shrinking by 4px steps to a 48px floor
  until the sentence fits at most 2 lines, wrap width 1700px, line
  height = font size + 26, the EN block vertically centered at
  y0 = 470 − total_height/2; the sentence's key word or short phrase
  in gold #FFD700, all other words white; below the EN block the IPA
  transcription in DejaVu Sans Regular 40px (34px if wider than
  1700px) gray (200,208,216) at en_bottom + 55; below that the
  Chinese translation in Noto Sans CJK Bold 56px index=2 white at
  en_bottom + 145, Simplified characters only. (This corrects the
  older §18a text “EN 64px / IPA italic 36px” — the production code
  values above are what shipped in EP1.)
- Key word (TBD rule, 2026-10-30): one key word or short phrase per
  sentence, recorded in the sentences file's `key` field. EP1 pattern
  (sentences.json, the reference): the sentence's focal action word
  or phrase (e.g. “at once”, “brush”, “cooks”, “draw”, “sing”). No
  written selection rule exists yet — record one when EP2 is built;
  until then follow the EP1 pattern.
- Voices: one female + one male American English TTS, teacher style.
  Female = Aria (avocado_v2:MAI_01), male = Helio (avocado_v2:MAI_03).
  Both at tts speed 65 (calibrated: female ~148 wpm, male ~160 wpm
  articulation). TTS command pattern (verified from the conversation
  line's tts_all.py, same tool and flags): `/opt/hatch/bin/tts speak
  --voice <voice_id> --language en --speed 65 --output <file>
  --text-stdin` with the sentence text on stdin. The voice pair is
  frozen after the first episode and reused for every episode in this
  collection. Voices are similar in style to the reference's speakers;
  NEVER clone the reference speakers' actual voices, and never imitate
  a real person. Probe lesson (2026-11-01): an unknown MAI voice id
  silently falls back to the default voice - always verify the
  tool-reported voice field + audio md5, never trust the requested
  id alone.
- Rendition order and pauses (measured EP1 build): per sentence, in
  fixed order: blind female, blind male, subtitle female, subtitle
  male. Segment encode: still image looped at 30 fps + sentence audio,
  audio aresample 48000, apad to the segment duration, setsar=1,
  NVENC (h264_nvenc, CQ 21) when a GPU is present, else libx264 veryfast crf 20, yuv420p, AAC 48 kHz stereo; final assembly
  by concat demuxer -c copy (segments share identical parameters).
- Concat demuxer list paths must be absolute (EP3 lesson, 2026-11-04):
  ffmpeg resolves relative file entries against the list file's
  directory, not the CWD, so CWD-relative entries fail with doubled
  paths (ep03/ep03/...); batch_assemble.py and batch_asr.py write
  os.path.abspath entries.
  Pause values: base p = 1.5 s after renditions 1, 2 and 3, p4 = 2.5 s
  after rendition 4 (i.e. between sentences). Total duration =
  sting 6.0 + 2 × audio_sum + 3N × p + N × p4 (N = sentence count;
  each audio file plays twice: once blind, once subtitled). If the
  total falls outside 1080–1320 s, retarget 1200 s by adjusting pauses
  only: p = (1200 − sting − audio_total − N) / (4N), p4 = p + 1.0
  (EP1 formula: p = (1200 − sting − audio_total − 40) / 160 for
  N = 40).
- Content: everyday sentences for primary / middle / high school
  students: school, family, hobbies, food, travel, daily routines,
  health, friendship, study. Simple grammar, common words, one
  self-contained sentence each, positive tone. No politics, no news,
  no sensitive topics (see §20 screening, which runs BEFORE synthesis).
- Episode length: 18–22 min. ~40 sentences per episode; adjust the
  count to hit the duration. Sentences numbered from 1. EP1 measured
  totals (reference build): 40 sentences, 383 words, final
  1204.76 s, 19,524,912 bytes, 1920x1080, 30 fps, H.264 + AAC.
- Style unity: same intro sting (§20), same backgrounds, same subtitle
  style, same voice pair, same layout in every episode.
- File naming (EP1 pattern): `listening/epNN/listening_epNN_final.mp4`
  for the approved final; rework versions take a new suffix and never
  overwrite the approved final until the user approves the rework
  (same rule as bedtime `_clone` files, §21).
- Covers (measured EP1 build): gradient (18,41,77)→(8,18,38), all
  text Noto Sans CJK Bold index=2 centered: 1200x900 cover —
  collection 56px white at y=300, theme 84px gold #FFD700 at y=420,
  episode 44px white at y=580; 900x1200 cover — collection 52px white
  at y=420, theme 76px gold at y=540, episode 44px white at y=700.
  File names: `covers/cover_ep1_43.png` (1200x900) and
  `covers/cover_ep1_34.png` (900x1200).
- Intro card (2026-10-30 user review): dark blue gradient, ~6s with the
  shared sting. Bilingual, ALL text in one font (Noto Sans CJK Bold) so
  Chinese and English match: collection name ZH + EN (Immersive English
  Listening Practice); theme ZH in gold + EN translation in gold;
  episode ZH + EN (第 N 期 · Episode N); and the format explanation line
  ZH “每句话先盲听两次，再跟字幕听两次” + EN “Listen blind twice
  first, then listen twice with subtitles.” Layout (1920x1080,
  verified EP1 build): gradient (18,41,77)→(8,18,38); collection ZH
  64px white at y=250; collection EN 38px white at y=330; theme ZH
  110px gold #FFD700 at y=430; theme EN 60px gold at y=570; episode
  48px white at y=680; explanation ZH 46px white at y=790;
  explanation EN 34px white at y=860. All centered at x=960, font
  Noto Sans CJK Bold index=2.
- Outro (2026-10-30 user review): 4s fan-group card appended AFTER the
  last sentence, same design as the interview line's §14 outro adapted
  to landscape 1920x1080, silent audio: gold speech-bubble icon with 群,
  加入粉丝群 / 下载本期对话内容 / {N} 句 · 中英对照 / account badge.
  The 4s does not count toward the 18–22 min content length.
  (2026-11-01 user decision, wording TBD: the card's 中英对照 line
  will be replaced with new wording the user has yet to set - until
  then treat the current line as a placeholder, not final copy.
  The download doc itself is unaffected.)

### §18b Pipeline

User says one sentence (“做一期沉浸式听力” + optional theme / school
level) → pick an unused theme (§20 topic log) → draft the sentences →
run §20 screening and drop / replace any flagged line (note the
replacement) → TTS female + male → render blind + subtitle screens per
sentence in order → self-check: 3–5 spot checks that audio matches the
subtitle, numbering is sequential, and blind screens carry no text →
deliver the episode for user review → publish ONLY on the user's
explicit 发. Weekly cadence: 1 episode per week for this collection
(§20). On the first episode, create the Douyin collection
沉浸式英语听力练习 and add every episode to it. Plus §24: every
episode ships Simplified + Traditional (§24a) and passes the ASR
gate (§24b).

## §19 沉浸式日常英语对话（2026-10-29 用户立项）

Collection name on Douyin: 沉浸式日常英语对话. Same student audience as
§18, NOT the interview line's adult audience. Format reference ONLY:
English Podcast 1314 (YouTube IfJayeiBJV0, hosts Mia + Leo). Study its
layout, pacing and dialogue shape; NEVER copy its dialogue, topics or
artwork. All dialogue is original, proprietary content.

### §19a Format (measured from the reference, 2026-10-29)

- Landscape 1920x1080. No vocab panel, no vocab review segment, no
  interview-style vocab sidebar anywhere in this line.
- Dark background. Left: female host illustration; right: male host
  illustration: cartoon style, both wearing headphones and facing
  microphones (as in the reference). The two illustrated characters are
  fixed across every episode (same artwork = style unity). Hosts are
  fictional; the illustrations are NOT photos of real people.
  Top-center the account mark (ours, never the reference's).
- Base image (measured EP1 build, FROZEN — EP1 approved for
  publishing 2026-10-30): canvas 1920x1080, background = the female
  host artwork's corner pixel (EP1: (22,27,48) sampled from host_f
  pixel (0,0)); host artwork files `assets/host_f.png` and
  `assets/host_m.png` (1600x1600 each), each resized to 400x400 and
  pasted at (50,240) female left and (1470,240) male right; account
  mark “RealTalk英语精选” in Noto Sans CJK Bold 44px white, centered
  at x=960, top y=35.
- Subtitles (measured EP1 build, FROZEN): ASS styles — EN: DejaVu
  Sans 48px bold white, outline 2, alignment 8 (top-center), margins
  470/470, MarginV 600; ZH: Noto Sans CJK SC 44px bold yellow #FFFF00,
  outline 2, alignment 8, margins 470/470, MarginV 810. Karaoke word
  highlight: words turn cyan ({\1c&H00FFFF00&}, ASS BGR = RGB
  00FFFF) as they are spoken and stay cyan; upcoming words stay
  white. Word timing comes from word-level alignment of the rendered
  dialogue audio (EP1: aligned.json + words_turn_NNN.json, produced
  by faster-whisper word timestamps on the dialogue mix). Chinese
  translation in yellow, Simplified characters only.
- Waveform: none in finished videos. The EP1-build showwaves overlay (ffmpeg showwaves s=900x120 mode=p2p at (510,940), bottom-center) is not present in the shipped no-intro fix (verified on 300s/600s frames, 2026-11-01); do not add a waveform.
- Voices: main pair female + male American English TTS, same pair as
  §18: female Aria (avocado_v2:MAI_01), male Helio (avocado_v2:MAI_03),
  both at tts speed 65, same tones as §18; the pair is frozen after
  the first episode. Guest voices: up to 2–3 additional distinct TTS
  voices per episode for skit characters, drawn from a small fixed
  set so the collection still sounds consistent; EP1 guest voice =
  Vanessa (avocado_v2:Vanessa) for the Lily character. Guest voices
  must stay clear and easy to understand, no exaggerated character
  voices. Same no-cloning rule as §18. TTS command pattern: same as
  §18 (`/opt/hatch/bin/tts speak --voice <voice_id> --language en
  --speed 65 --output <file> --text-stdin`); per-turn audio files
  named turn_NNN.mp3, restart-safe (skip a turn whose file already
  exists and is larger than 0 bytes), 2 attempts per turn before
  marking it failed.
- Pace: natural conversation, ~150–160 wpm articulation (measured from
  the reference: 157 wpm). No deliberate slowing; natural turn-taking
  with brief pauses. No repeated renditions (unlike §18).
- Content: one daily-life theme per episode (habits, school, weekend
  plans, shopping, cooking, sports, travel, friendship…). Dialogue
  suitable for primary / middle / high school students, about A2–B1
  level, practical phrases, natural tone (not textbook-stiff), positive.
  No politics, no news, no sensitive topics (§20 screening BEFORE
  synthesis).
- Episode length: 18–22 min, roughly 3000 words of dialogue.
  Structure: theme dialogue in several scenes /
  segments → one brief closing line (title/theme overlay on the first
  7.0 s, §24f — no added segment). EP1 measured totals (reference
  build): 78 turns, 2666 words, 234 sentences, 5 scenes (Friday
  evening plans, Saturday market, Sunday picnic, Sunday dinner,
  closing); Emma 34 turns, Jack 35 turns, guest Lily 9 turns; final
  1243.79 s, 58,970,665 bytes, 1920x1080, 30 fps, H.264 + AAC.
- Style unity: same host illustrations, same subtitle style, same
  main voice pair in every episode; title overlay is silent text
  (no sting, §24f).
- Render (measured EP1 build): 2-pass ffmpeg. Pass 1: base image
  looped at 30 fps + dialogue audio + ASS burn-in in ONE encode
  (NVENC when a GPU is present, else libx264, yuv420p 30 fps, AAC 48 kHz stereo; no waveform - see
  Waveform bullet). Pass 2: dialogue video (title overlay burned in
  over the first 7.0 s in Pass 1, §24f) + 4 s outro appended, final
  with +faststart. Verification: full decode with no errors; whisper
  spot-check 3–5 sentences against the script; word-level alignment
  QC (EP1 measured: 98.3% — pass/fail threshold TBD, §22).
- Covers (measured EP1 build): background = host artwork corner
  color (EP1: (22,27,48)), all text Noto Sans CJK Bold centered:
  1200x900 cover — collection 56px white at H*0.30, theme 96px gold
  (255,215,0) at H*0.45, episode 48px white at H*0.62; 900x1200 cover
  — collection 52px white at H*0.30, theme 88px gold at H*0.45,
  episode 44px white at H*0.62. File names: `covers/cover_43.png`
  (1200x900) and `covers/cover_34.png` (900x1200).
- File naming (EP1 pattern): `conversation/epNN/final.mp4` for the
  approved final; rework versions take a new suffix (EP1: final_v1.mp4
  backup) and never overwrite the approved final until the user
  approves the rework.
- Title overlay (2026-11-08 user order, §24f): the title/theme text is
  burned directly onto the first 7.0 s of the video content (no
  separate card, no added duration); content differs per line, never
  copy another line's card. Bilingual, ALL text in one font (Noto Sans
  CJK Bold) so Chinese and English match: collection ZH + EN
  (Immersive Everyday English Conversations); theme ZH in gold + EN
  translation in gold; episode ZH + EN (第 N 期 · Episode N). No
  format-explanation line (this line has no multi-pass format).
  Layout (1920x1080, text positions from the verified EP1 intro card):
  collection ZH 72px white at y=300; collection EN 40px white at y=390;
  theme ZH 110px gold #FFD700 at y=490; theme EN 60px gold at y=620;
  episode 56px white at y=730. All centered at x=960, font Noto Sans
  CJK Bold index=2. NO background (the video content shows through).
  Audio: adds nothing (text over the existing audio, no sting).
- Outro (2026-10-30 user review): 4s fan-group card appended AFTER the
  closing line, same design as §14 adapted to landscape 1920x1080,
  silent audio: gold speech-bubble icon with 群, 加入粉丝群 /
  下载本期对话内容 / {N} 轮对话 · 中英对照 / account badge. The 4s
  does not count toward the 18–22 min content length.
  (2026-11-01 user decision, wording TBD: the card's 中英对照 line
  will be replaced with new wording the user has yet to set - until
  then treat the current line as a placeholder, not final copy.
  The download doc itself is unaffected.)

### §19b Pipeline

Same as §18b, with the trigger “做一期沉浸式对话” (+ optional theme).
Weekly cadence: 1 episode per week for this collection (§20). On the
first episode, create the Douyin collection 沉浸式日常英语对话 and add
every episode to it. Plus §24: every episode ships Simplified +
Traditional (§24a) and passes the ASR gate (§24b).

## §20 新线通用规则（§18 + §19 + §21，2026-10-29 用户立下）

### §20a 内容与政治筛查（合成前必过，缺一不可）

- 三条新线的内容必须严格遵守此前的政治检查要求：绝不能有任何
  损害中国的内容和词句。筛查对象是脚本本身（新线没有采访源片、
  没有出镜人物可查三层，查脚本即是全量检查）。
- 禁止项：政治内容、台湾相关内容与词句、反华内容、地理敏感内容、
  对中国的负面内容、任何损害中国的内容和词句。主题只限日常生活、
  学校、兴趣、健康、旅行、饮食、友谊、学习等安全正面领域。
- 未成年人适配：全部内容适合小学生、初中生、高中生，语言干净、
  积极正面，无任何不适合未成年人的内容。
- 命中处理：任一句子命中禁止项，整句删除或替换，不得靠剪辑、
  改词蒙混；替换处在交付时注明。筛查不过，绝不合成。
- 声音与人物：只用风格相近的 TTS 音色，绝不克隆参考视频真人
  的声音；主持人均为虚构人物，绝不模仿、冒充任何真人。
  唯一例外：睡前线（§21a）经用户 2026-10-30 决定直接克隆参考
  旁白声音 — 该例外仅限睡前线，听力（§18）与对话（§19）仍
  用 TTS、绝不克隆。
- 视觉筛查（2026-11-01 用户令，与内容筛查同级）：三条新线的
  所有生成视觉——封面、背景图、视频内图片、每帧界面——同样
  过政治筛查：不得有对中国不利的任何画面、符号、文字与人物。
  提示词与成图都要查；命中即重生成或弃用，绝不交付。采访线
  画面是源片实拍，不属生成视觉，走既有三层审查，不另走本条。
  四线全面审查见 §25（采访实拍画面同样按 §25 查每一帧）。

### §20b 片头音乐（三条新线共用）

- 一个统一的轻柔入场音乐（约 5–8 秒，柔和钢琴风，符合账号
  风格），只生成一次，之后听力线每一期复用同一个片头，不得
  每期重生成（风格统一即账号标识）。2026-11-08 起对话／睡前／
  采访的标题是覆盖在视频上的文字（§24f），不配片头音乐、不单独
  成段；片头音乐只用在听力线。
- 片头只放在听力线每期视频开头（说明卡段），正片开始前播完，不压正片台词。对话／睡前／采访的标题覆盖文字均为静音。
- Shared sting file (measured, frozen 2026-10-30 unified version):
  `~/workspace/new-lines/assets/intro_sting.wav` — 6.0 s, PCM 16-bit
  little-endian WAV, 48000 Hz, stereo, 1,152,078 bytes, md5
  1dea3132cd41c4e41a2e474986992ebe. This file is the single source
  of truth for the intro sting; verify the md5 before reuse. The
  bedtime line's 9 dB attenuation applied only to its retired
  sentence-version intro segment (§21a) - NEVER modify this shared
  file.

### §20c 风格冻结与话题不重复

- 每条新线首期定版即冻结：片头音乐文件、界面布局、字幕字体
  与颜色、主声音色与语速、主持人形象。后续各期原样复用，不
  得擅自换风格；用户明确要求改风格时，改后重新冻结并注明。
  语速冻结 65：错读不靠调速修，改法须逐句验（2026-11-01 用户立规）。
- Frozen shared assets (paths): intro sting
  `~/workspace/new-lines/assets/intro_sting.wav`; host artwork
  `~/workspace/new-lines/assets/host_f.png` and `host_m.png`
  (1600x1600 each); night stills
  `~/workspace/new-lines/assets/night_1.png`, `night_2.png`,
  `night_3.png` (1920x1080 each) — EP1-era frozen assets only;
  from EP6 on, bedtime backgrounds are live video (§21a), these
  stills are no longer used for new episodes.
- 三线开头与结尾卡内容各不相同，不得互抄（2026-10-30 用户
  立下）：听力、对话、睡前三条线的开头卡与结尾卡文案各自独
  立（见 §18a/§19a/§21a 与 §14），不得把一条线的卡面文案复
  用到另一条线。
- 话题日志：每条新线各维护一份已用主题 / 句子清单（存在该线
  的工作目录），写脚本前先查日志；主题、句子不得跨期重复。
  每期内容必须不一样。
- topics.json schema and anti-duplication guard (2026-10-30 cron
  rule, applies to every scheduled generation): each line keeps
  `<line>/topics.json` — a list of `{episode, theme, date, status}`
  (listening) or `{collection, episodes: [{episode, theme, date,
  status}]}` (conversation; bedtime uses the flat list form).
  Status values: `pending_review` (generated, awaiting user review)
  or `published` (user approved and published). Generation guard:
  before generating a new episode, read topics.json; if the latest
  episode's status is `pending_review`, SKIP generation and report
  “已有待审核的一期，本次跳过以免重复” — do not generate a new
  episode, do not publish. Only when the latest status is
  `published` (or no episode exists) generate a new episode, with
  episode number = existing count + 1, and record it as
  `pending_review`. After the user approves and the episode is
  published, change its status to `published`.

### §20d 周更与发布纪律

- **发布日历（2026-11-22 用户令，四线通用，最高优先级）**：以后任何视频提交时，都只能严格按顺序放到**周一、三、五**发布（只在周一/周三/周五发，按集数/提交顺序依次排，不跳号、不在其他日子发）。此条取代此前各线的发布节奏（采访线“一天一支”、新线周五/周六/周日定时、睡前线周三起日更）；睡前线每周三 18:00 发布（2026-11-22 用户令，取代周五发布）与此一致；2026-11-22（周日）已发的动画片第 1 集是新规之前的事，不追溯。
- 三条新线每周各 1 条（合计每周 3 条）。固定时间表（2026-10-30
  用户定，均为 18:00，与访谈线 18:20 窗口区分）：周五 18:00
  沉浸式英语听力练习（§18，20 分钟左右）、周六 18:00 沉浸式日常
  英语对话（§19，20 分钟左右）、周日 18:00 睡前英语静听（§21，
  40 分钟左右）。（注：周六/周日档期已被 2026-11-22 发布日历取代，见上条；本段其余内容以最新用户令为准。）
- 生成与审核流程（2026-10-30 用户定，2026-10-30 晚用户改定为周五
  批次，取代档期前一天生成）：三条线一律周五上午集中生成
  （睡前 07:19、听力 08:19、对话 09:19，睡前克隆耗时最长先跑），
  按 §18/§19/§21 全流程做一期（查话题日志不重复、过 §20a
  筛查、合成、渲染、自核），做好后周五统一发用户审核（附成片
  ＋主题＋时长＋句数＋筛查结果）；用户审核通过（说发 / 通过）
  后，主助手于周五一次上传全部三条，上传界面定时发布时间填
  原档期（听力周五 18:00、对话周六 18:00、睡前周日 18:00），用户
  不用再手动传。批准在档期 18:00 之后 → 批准后立即发。没有用户
  批准，绝不发布；档期到了没批准的不自动发、不擅自顶替。用户
  仍可随时一句话点名加做一期（§18/§19/§21 分发不变）。
- 发布纪律与访谈线一致：先审片（用户看成片或抽查），用户说
  发才发；发后不删改重传；标题、描述、标签、封面一次弄对。
- 标题（2026-10-30 晚用户定）：每视频发布标题直接用标题覆盖
  文字上显示的期数与标题（合集名-主题-第 N 期），不另起、不加字。
  标题/主题文字取自当期元数据（topics.json / 脚本元数据），在视频
  开头 7 秒以覆盖文字显示（§24f，听力除外、无主题），格式与文字
  内容不变。
- 封面（2026-10-30 晚用户改定，取代片头卡帧做法）：视频封面
  文字直接用开头卡上的全部文字（集合名中英、主题中英、期数，听力还有说明行），背景按视频内容 AI 生成（如夜
  景话题用夜景背景、买早餐用 3D 卡通买早餐场景），横 4:3 与竖
  3:4 各一张，封面文字居中对称、好看；合集封面不许用视频界面当背景，生成与集合主题一
  致的封面，可以没有文字。封面不带“完整版”字样（新线各期
  均为独立单期，不是访谈完整版）。本条封面要求仅针对三条新线视频（沉浸式英语听力练习、沉浸式日常英语对话、睡前英语静听），采访视频封面另见访谈线规则、不适用本条。
- 下载文档见 §23（简体版一份、字幕稿为准、采访字幕＋生词表
  同一文件、百度网盘文件夹「英语视频文档」同一分享）。
- 发布时四项必办（2026-10-30 用户立下，仅三条新线，不含采访
  视频）：上传时在发布表单里选好定时发布时间、合集、选原创（2026-11-05 用户令：不再选 AI 生成；有原创选项就选，无则不选）；封面因发布页上传按钮对浏览器无响应，走
  编辑页提交。合集是上传时选的，不是发布后才选的；且只在第
  一次提交时可选，提交后、发布前选不上，漏选只能发布后经合
  集管理补加。四项缺一不可，发布前逐项核对。
- 发布元数据细则（2026-10-30 晚用户令：集合、视频封面，集合、视频标题，原创声明（不选 AI 生成），集合选择，发布时间逐项定死）：
  - 集合标题：固定三名——沉浸式英语听力练习、沉浸式日常英语对话、睡前英语静听（2026-10-30 晚由睡前深夜英语改名，旧名不再用）。改名走合集管理、只改标题一栏，不动简介、封面、公开范围、合集内视频；改名后合集进审核中属正常，新标题已显示即成功。
  - 集合封面：横版 4:3（1200×900），无文字，与集合主题一致的图片，绝不许用视频界面当背景（一个集合会有很多视频）；经合集管理更换；换封面后合集进审核中属正常。
  - 视频封面：文字直接用开头卡上的全部文字（集合名中英、主题中英、期数，听力还有说明行），居中对称、好看；背景按本期内容 AI 生成（夜景话题用夜景背景、买早餐用 3D 卡通买早餐场景；背景图同样过政治筛查，见 §20a）；中文一律 PIL（Noto Sans CJK Bold）叠加，不靠图片模型渲染中文；横 4:3（1200×900）与竖 3:4（900×1200）各一张，3:4 的文字在裁切后画、保证不被裁切、居中留边。发布页“上传封面”按钮对浏览器无响应，一律走编辑页“设置封面”提交；提交时横竖封面检测须显示“封面检测通过、暂未发现封面低质问题”；审核中的视频无编辑入口，换封面等审核回到定时发布中或发布后再换；换封面后视频进审核中属正常，定时时间不变；审核通过后回到定时发布中。封面不带“完整版”字样。本条仅针对三条新线视频（沉浸式英语听力练习、沉浸式日常英语对话、睡前英语静听），采访视频封面另见访谈线规则、不适用本条。
  - 视频标题：格式＝合集名-主题-第 N 期，直接用片头卡（音乐段界面）上显示的期数与标题，不另起、不加字。改标题走编辑页；定时视频有“继续编辑”入口时可改，提交后进审核中、定时不变；审核中的视频无编辑入口，等审核回到定时发布中或发布后再改。
  - 原创声明（2026-11-05 用户令，取代 AI 声明）：三条新线上传时不再勾选“内容由AI生成”；有原创选项就选原创，无原创选项就不选。已发布视频的旧 AI 声明不动（发出去就别动）。每次编辑提交后复核原创声明状态与原来一致（除本次授权改的项外）。
  - 集合选择：只在第一次提交（上传表单）时可选；提交后、发布前（定时中/审核中）编辑页选不上；合集下拉点不开时先看视频状态：已是定时发布中即属此规则，不要反复点；漏选的补救二选一：①视频尚未发布——删旧定时、原样重传，第一次提交即选上合集（重传须原标题/描述/标签/定时不变）；②视频已发布——经合集管理补加。已发布的视频绝不删了原样重传（平台去重机制判重复/搬运压推荐）。
  - 发布时间：周五批次——三条线周五上午集中生成（睡前 07:19、听力 08:19、对话 09:19），周五统一交用户审核，审核通过后周五一次上传全部三条，上传界面定时发布时间填原档期（听力周五 18:00、对话周六 18:00、睡前周日 18:00）；无批准绝不发；批准晚于档期则立即发。（注：周六/周日档期已被 2026-11-22 发布日历取代——以后只在周一、三、五发布，见 §20d 顶部。）平台规则：定时视频编辑保存时，距发布时间不足 2 小时或超过 14 天会被拒（“定时时长不短于2小时，不长于14天”）；编辑提交后视频进审核中、无继续编辑入口，审核通过后回到定时发布中，定时时间不变。
  - 每次编辑提交后复核清单：标题、简介、标签、合集、声明、定时时间——除本次授权改的项外其余必须与原来一致；列表缩略图已更新；封面检测通过。任一项不符先汇报、不擅自再提交。
  - 视频改名联动：视频标题改了，下载文档文件名须同步改为新标题并重新上传到百度网盘文件夹“英语视频文档”（同一文件夹、同一个分享），旧标题文档处理掉，保证一视频一份文档。
  - 话题标签（2026-10-30 晚用户定，仅三条新线）：每视频最多 5 个，优先顺序 #小学英语 #启蒙英语 #初中英语 #高中英语，第 5 个按本线补一个最贴切的——听力 #英语听力、对话 #英语口语、睡前 #睡前英语。添加方法：输入话题后点一次话题、再从下拉列表里选，字体变色才生效；上限 5 个。
- 多平台发布核对清单（2026-11-01 用户令：以抖音四项必办为模板；TikTok 标签＋YouTube 声明/类别漏写教训）：每平台发布前按其详情页字段逐项列出、逐项核对，含默认值项；核对只核任务单上的项等于没核，漏掉的项留默认值无人发现。本清单针对三条新线；采访线按 §15（实拍一律不勾 AI 声明；B站自制勾选、AI 不勾）。（2026-11-05 用户令：三条新线改与采访线一致——都不选 AI 生成，选原创/自制；此前“新线与采访线相反”的区分作废。）
  - 抖音：沿用上条四项必办＋复核清单（定时/合集/原创声明/封面走编辑页；标题/简介/5 标签/合集/声明/定时）。
  - B站：标题、描述、5 标签、16:9 封面、自制声明（原创，不选 AI 生成声明）、分区（知识；无二级时只选知识、不代选其他二级）、发布时间按当期指令；合集仅 LV2 账号可用，LV1 时跳过合集项并记待涨粉后补（2026-11-01 实测：LV1·0 粉，合集需 LV2/100 粉解锁）。
  - YouTube：标题、描述、标签、自定义缩略图、播放列表（繁体名）、公开设置、受众（按用户定）、AI 生成声明（altered/synthetic content 选 No，不选 AI 生成）、类别（Education）；详情页其余字段逐项确认，不留默认值不核对。
  - TikTok：文案（标题＋描述文字）、标签（须走 # 提示点选成选中态，粘贴 # 文本不算）、自定义封面（上传页支持时用）、公开设置、AI 生成内容不标注（2026-11-05 用户令）；不建合集（2026-11-01 用户定）；文案一天只能改一次且限发布 7 天内（2026-11-01 Studio 实测）。
- 简繁双版（2026-11-01 用户立下）：周五批次自双版规则起，三线各出简繁两版（共 6 条成片＋对应封面），繁体版按 §24a（EK英語标记、YouTube＋TikTok）。
- 睡前线周二批量（2026-11-03 用户改定，取代睡前周更单期）：每周二批量生成 7 支睡前视频（EP2 起顺延），做完一支排一支，周三起每天 18:00 发一支（简体→抖音＋B站，繁体→YouTube＋TikTok），直接发布不审片（例外于“用户说发才发、样例先批”规则）；周五睡前单期任务停用；听力、对话仍周五批次＋周五/周六 18:00。（注：此段“周三起每天发”已被 2026-11-22 发布日历取代——以后只在周一、三、五发布；睡前线现行周更：每周二生成 1 支、周三 18:00 发布，见 §21。）
- 听力、对话周更停更（2026-11-03 用户令）：沉浸式听力与沉浸式对话的周五批次任务停用，不再每周更新；已有 EP1 保持已发布状态，不删不改。

### §20e 聊天重发缓存教训（2026-11-13 实测，适用于所有线）

- 同一路径的音频/视频在聊天里反复发，App 会缓存旧版——用户听到的是旧声音/旧画面，不是新版。实测：P01 虫鸣 −28 dB→−34 dB 后用户说“没变”，查 md5 证实磁盘文件确是新版，换新文件名重发后用户才听到新版。
- **铁律：重发改过的音频/视频，一律换新文件名**（改名即新文件，不走同一路径）；用户说“没变”时，先查文件 md5 再下结论，不要直接认定没改对。
- 连带纠错：空间音频 v4 卷积版换新文件名重发后，用户确认“确实是缓存问题，这个有空间感了”——之前 9 版空间声被否，很可能是缓存导致用户没听到真版；2026-11-13 11:49“空间感已放弃”令是基于缓存失真评价作出的（见 §21a 声音条目）。

## §21 睡前英语静听（2026-10-30 用户立项，2026-10-30 晚由睡前深夜英语改名）

Collection name on Douyin: 睡前英语静听. Same student audience as §18 /
§19, NOT the interview line's adult audience. Format reference ONLY:
English Suki Stories《Learn English While You Sleep | Two Lunchboxes
(A2)》(YouTube 91Fi_qw5MI02). Study its layout, pacing and story shape;
NEVER copy its story, sentences or artwork. All stories are original,
proprietary content.

### §21a Format (measured from the reference, 2026-10-30)

- Landscape 1920x1080. No vocab panel, no vocab review segment, no
  interview-style vocab sidebar anywhere in this line.
- Background — LIVE VIDEO, not stills (2026-11-13 user decision,
  applies from EP6 on to every bedtime video now produced): each
  paragraph's background is a fixed-camera live video made by
  turning that paragraph's content-matched background image into
  video with media.generate_video. Core aesthetic — 「固定的摄像机
  观看这个世界的样子」 (a fixed camera watching this world): the
  camera NEVER moves (no push, pull, pan or shake); the world
  itself is alive (trees swaying in the wind, leaves falling from
  the trees, rain falling gently, tides on the water). Steadiness
  comes from the unmoving camera; life comes from the moving
  world. Companion rules: move ONLY the necessary elements,
  everything else stays still; time flows at normal speed (the
  moon must show no visible change within 10 s); keep it as quiet
  as possible — this is for falling asleep; clouds may stay still;
  wind must be light; falling leaves: ZERO by default — the prompt
  must say "no falling leaves, no leaves in the air, zero leaves"
  and any visible falling leaf in screening is a HARD REJECT
  (regenerate, do not approve); PHYSICAL AND LOGICAL COHERENCE —
  the background must make sense as a real place: every element must
  behave the way it would in reality for that scene. Snow/rain may
  appear ONLY outside (through windows, in outdoor scenes), never
  falling inside a room; leaves fall only from trees that are in
  frame; fire burns only where fuel is; water stays in its container
  or body; no floating objects, no day/night or indoor/outdoor
  contradictions, no impossible physics. Snow-outside-only is ONE
  EXAMPLE, not the whole rule — screening must catch ANY illogical
  image, not just the listed ones (EP7 lesson, 2026-11-18 user
  order: 举一反三 — the winter fireplace backgrounds had snowflakes
  drifting over the wooden interior wall and fireplace; the fix is
  not "snow stays outside" alone, it is "no unreasonable imagery,
  period"). Any frame that looks wrong to a human eye for physical
  or logical reasons is a HARD REJECT (regenerate, do not approve);
  trees should sway MORE than grass in the wind (tall trees catch
  the wind, low grass barely moves).
- Background scenery style (2026-12-01 user decision, applies from
  EP10 on): backgrounds are Chinese real-world scenery — riverside,
  seaside, countryside, village roads, lakeside, small-town streets
  and the like. The reference mood is a quiet Chinese night: a small
  seaside shop with a warm light, the moon, a street lamp, palm
  trees, the sea, distant city lights — peaceful, warm, real, not
  fantasy and not Western-looking. Night scenes stay night; the
  scenery must look like somewhere in China, not a generic postcard.
  MODERN Chinese countryside, not ancient times (2026-12-02 user
  decision, EP10 rework): village backgrounds must be MODERN China —
  concrete/brick houses, paved cement roads, electric poles and
  wires, solar street lights, solar water heaters on roofs,
  air-conditioner outdoor units, parked motorcycles/cars, modern
  metal gates, electric lamps. NO ancient elements: no thatched
  roofs, no dirt roads, no wooden bridges, no ancient wells, no
  temples, no oil lamps, no wooden doors, no paper lanterns. The
  countryside must look like China today, not a period drama.
  DAYTIME Chinese countryside from the next episode on (2026-12-02
  user decision, applies after EP10): bedtime backgrounds switch
  from night to DAYTIME Chinese rural scenes. Reference: three
  daytime village photos the user sent 2026-12-02 — children
  playing marbles in a stone courtyard in front of white-walled
  houses; a village stone lane with a man weaving bamboo and a
  woman washing vegetables, chickens, red lanterns; a farmer
  transplanting rice seedlings in a green paddy with the village
  behind. Bright daylight, real lived-in villages, people doing
  everyday things — not dark, not moody, not empty. The "quiet
  Chinese night" mood and "Night scenes stay night" above are
  superseded for new episodes; EP10 stays night (it is a
  night-walk episode, already published). The MODERN rule still
  applies — the scenes must look like China today, not a period
  drama.
  Generate in landscape 1920x1080 per the format above even when the
  user sends a vertical reference image (the vertical is an example
  of the mood only, not the framing).
  Tech: output is fixed 1248x704, 10 s, 24 fps — the model makes
  ONLY ~10 s clips, there is no duration control, so a full
  50–60 s paragraph can NEVER be generated in one shot; looping
  is unavoidable. For production upscale to 1920x1080 and loop
  to the paragraph length — BUT never a hard loop: the loop point
  is a visible jump (measured EP6 P02: hard-loop boundary mean
  abs frame diff 2.81 vs 0.15 for normal adjacent frames). Make
  every trimmed clip LOOPABLE first with a 1 s crossfade that
  blends its end into its own beginning, then loop the loopable
  version: ffmpeg -i clip_trim1s.mp4 -filter_complex
  "[0:v]trim=0:8,setpts=PTS-STARTPTS[A];[0:v]trim=0:1,setpts=PTS-
  STARTPTS[B];[A][B]xfade=transition=fade:duration=1:offset=7,
  format=yuv420p[out]" -map "[out]" -c:v h264_nvenc -preset hq -rc vbr -cq 19 -r 24
  clip_loopable.mp4 (8 s). This cuts the loop-boundary jump to
  1.73 (about 38% less abrupt, measured 2026-11-17) and replaces
  the hard cut with a gentle 1 s dissolve. It cannot make the
  loop perfectly seamless — the clip's end and beginning are 9 s
  apart, so some difference remains — but it is the best
  available fix, and a 1 s fade beats a 0.5 s fade (1.91).
  Screening: the model does not fully obey "do not add things /
  do not move the moon" — screen EVERY version by sampling frames;
  sky-freeze prompts ("sky/moon/clouds completely frozen, still
  photograph") work best. Reference approval: EP6 P01 background
  v10 (user "可以了" 2026-11-13 09:08), overall frame diff 2.30,
  sky region 1.55, almost no falling leaves, moon and clouds still.
  Do NOT repeat the dead ends: v1 = static image + 5 large leaf
  stickers in the foreground (too fake); v2 = whole-frame Ken Burns
  + global sway (user: "反而落后了"); v3 = ffmpeg tree-strip sway
  + leaves falling from the canopy (user wanted the background
  image itself to move). (This line's background is live video by
  design; it is NOT the interview line's real-world footage rule.)
  EP1–EP5 used night stills; they are NOT reworked for this change.
- Subtitles, centered, one sentence at a time. EP1 format
  (HISTORICAL — EP1 approved for publishing 2026-10-30, do not
  apply to new episodes): English in DejaVu Sans Regular white,
  plain (no word highlight, no color coding, as in the reference),
  starting 56px, shrinking by 4px steps to a 44px floor until the
  sentence fits at most 2 lines, line height = size × 1.35; below
  the English, Chinese translation in Noto Sans CJK Regular color
  (217,217,217) #D9D9D9, starting 44px, shrinking by 4px steps to
  a 34px floor until at most 2 lines, line height = size × 1.45.
  NEW FORMAT from EP6 on (2026-11-13 user decision, following the
  interview-video format): subtitles move DOWN; English BIGGER;
  English WHITE, Chinese GOLD — EN white 64pt, ZH gold 60pt (ASS
  &H007BD6F5); the subtitle block is bottom-anchored 40px from the
  bottom edge. Simplified characters only (Simplified version;
  Traditional version converts them — see §24a).
  Top-right account mark “RealTalk英语精选” in Noto Sans CJK
  Regular 28px white at (W − 40 − mark_width, 36) (Simplified
  version; Traditional version mark is EK英語 — see §24a). MARK
  VERIFICATION (hard gate, EP7 lesson 2026-11-18): the Traditional
  version MUST show EK英語 in the top-right corner — NEVER
  “RealTalk英语精选” (Simplified) or any RealTalk text. After
  assembling the Traditional version, frame-check the top-right
  corner: if the mark reads RealTalk anything, the assembly used the
  wrong mark — rebuild with the EK英語 mark. EP7 shipped this
  violation (Traditional video carried the Simplified RealTalk mark)
  and was NOT fixed at the user's order — the fix goes into EP8. Subtitle text is
  pre-rendered per sentence onto the background video
  (images/sub_NNN.png) and the segment video loops that background
  video. NOTE: the reference itself
  shows English-only subtitles on screen; the Chinese line is added
  per the user's explicit requirement for 中英文字幕. If the user
  later says English-only, drop the Chinese line.
- Background (EP1 sentence version only — HISTORICAL): EP1 used
  calm night stills (starry sky, moon, quiet night city, moonlit
  clouds), dark and low-contrast. Still files: `assets/night_1.png`
  (moon + hills), `assets/night_2.png` (moon + lake reflection),
  `assets/night_3.png` (moon + tent + fireflies), all 1920x1080.
  EP1 still mapping (reference): sentences 1–145 night_1, 146–306
  night_2, 307–382 night_3, with a 2 s silent fade crossfade
  (xfade transition=fade duration=2 offset=0) inserted after sentence
  145 (night_1→night_2) and after sentence 306 (night_2→night_3).
  Still-boundary rule TBD (§22): EP1 boundaries are the reference;
  no written section-break rule exists yet.
- Timing model (measured EP1 builds, both v1 TTS and clone): target
  content duration = words / 102.5 × 60 seconds (outro excluded);
  pause per sentence = (target − speech − sting 6.0 − xfades 4.0)
  / sentence count, clamped to [0.5, 4.0] s; if clamped, report the
  actual density. EP1 v1 (Helio): speech 2091.7 s, pause 0.64 s per
  sentence, content 2348.57 s. EP1 clone: speech 1524.86 s, pause
  2.12 s per sentence, content 2346.15 s, final 2351.37 s. Effective
  density 102.5 wpm in both builds. 2026-11-01: for paragraph
  builds (§24c) the per-sentence pause formula is superseded —
  pauses inside a paragraph come from the paragraph synthesis
  itself; gaps between paragraphs are fixed by §24c (1.0 s silence
  + 2 s crossfade = 3.0 s voice gap from EP2 on; EP1 keeps 6 s).
  The total-duration target (words / 102.5 × 60) still applies.
- Segment encode (measured EP1 builds): background video looped at 30 fps
  + sentence audio (paragraph builds: paragraph audio), audio apad pad_dur = pause, setsar=1, NVENC
  (h264_nvenc, CQ 21) when a GPU is present, else libx264
  veryfast yuv420p, AAC 48 kHz stereo; final assembly by concat
  demuxer -c copy in order: body segments (+ xfade clip after sentence
  145, + xfade clip after sentence 306) + 4 s outro (paragraph builds
  follow §24c; the 7 s title overlay is burned onto the first 7.0 s
  of the body, §24f — no separate intro segment). Rework versions use a NEW filename (EP1: bedtime_ep01_clone.mp4)
  and never overwrite the approved final or v2 until the user approves
  the rework.
- Voice: ONE male narrator. REJECTED for this line, 2026-10-30 user
  review: Helio (avocado_v2:MAI_03) at tts speed 60 — user judged it
  too harsh for late night. Do not use Helio speed 60 for this line.
- Voice parameters (bedtime line): narrator = ONE male voice;
  target articulation ≈147 wpm during speech, effective density
  ≈100–105 wpm with pauses (both measured from the reference video
  bedtime.webm). 2026-10-30 USER DECISION (overrides the
  earlier no-clone rule FOR THIS LINE ONLY): clone the reference
  narrator's voice directly for the bedtime narration. APPROVED
  2026-10-30 (user listened to 3 cloned samples): XTTS-v2 via Coqui
  TTS 0.28.0, venv ~/workspace/.venv-xtts, language en, speaker_wav
  = 3 narration-only clips from bedtime.webm (t=300–330, 1000–1030,
  3000–3030, 30 s each, mono 22050 Hz), no speed/pitch adjustment,
  output 24 kHz mono wav. Sample measurements: opening 141.2 wpm,
  F0 means 99.6/86.7/86.3 Hz (reference ≈147 wpm, F0 ≈95 Hz).
  Full-episode re-voice uses these settings. Scope: bedtime line
  only — listening (§18) and conversation (§19) keep TTS voices, no
  cloning; §20's no-clone rule otherwise stands.
- Clone pipeline (measured EP1 build): TTS call =
  TTS('tts_models/multilingual/multi-dataset/xtts_v2',
  progress_bar=False, gpu=False); tts_to_file(text, speaker_wav =
  [clipA_t300.wav, clipB_t1000.wav, clipC_t3000.wav], language='en',
  file_path = out); torch threads 2; model files pre-downloaded
  (~1.8 GB — re-download only if the local model is missing).
  Paragraph outputs audio_clone/pNNN.wav (24 kHz mono wav) —
  2026-11-01 user decision, supersedes per-sentence synthesis
  (see §24c). One XTTS pass per natural story paragraph;
  synthesis is chunked per paragraph under a supervisor script
  so a VM restart resumes from the last completed paragraph
  instead of restarting. Sentence boundaries inside paragraph
  audio are recovered by word-timestamp alignment
  (faster-whisper) against the known sentences and verified
  sentence by sentence before the subtitle ASS is rebuilt.
  Validation: every pNNN.wav must exist and decode;
  rebuild rejects any clip shorter than 0.3 s; segment build skips a
  segment whose existing file is within 0.5 s of its expected duration. Synthesis throughput for paragraph synthesis is TBD
  (re-measure; the old ~0.03 sentences/s rate was per-sentence
  and no longer applies) — re-base time estimates from the
  measured paragraph rate every round (§Workflow estimate rule).
  Before any model work, unset ALL proxy env vars (http_proxy,
  https_proxy, HTTP_PROXY, HTTPS_PROXY, ALL_PROXY, all_proxy,
  NO_PROXY, no_proxy) and set HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
  when the model is already downloaded. coqui-tts 0.28.0 on the VM uses
  transformers 4.57.0 (pinned 2026-11-15 — transformers 5.x requires
  torch >= 2.6 and breaks the TTS import with torch 2.5.1) and torch
  2.5.1+cpu. On the 2225 Windows machine it uses torch 2.5.1+cu121
  with transformers 4.57.0 (GPU synthesis on the RTX 3070; single
  paragraph of 12 sentences ~2 min including model load, 2026-11-15
  verified). The 2224 Mac used torch 2.15.0 with MPS — Mac is retired
  2026-11-15, see routing. The 2223 box used torch 2.8.0+cpu
  (2.15+ forces torchcodec, which needs CUDA) — box is superseded,
  see routing.
- Final mix — narration IN THE HEAD, ambient placed FAR
  (2026-11-13 18:25 user decision — FINAL, supersedes all spatial-
  audio experiments of 2026-11-13): narration stays in the head,
  EP5-style — plain centered (mono duplicated to stereo, no HRTF,
  no reverb, no spatialization). Ambient sounds are placed in
  space by the assistant, judged per scene from what the sound
  actually is (e.g. wind belongs outside the window or far away).
  CRITICAL — crickets are ONLY EP6's example, NOT the universal
  ambient sound: every episode has its own ambient sounds, each
  placed and leveled per its own environment — EP7 winter fireplace
  (fire crackle, right-front, slightly near), EP8 spring garden
  (stream behind, birds to the sides, slightly far), rain, wind,
  etc. NEVER apply EP6's cricket level/position to another
  episode's sounds. UNIVERSAL RULE (2026-11-13 21:18 user order):
  ambient/background sounds MUST be very quiet — a faint presence
  only, NEVER loud enough to become noise. If a background sound
  can be noticed as noise, it is too loud; turn it down until it
  is barely there. VETTING RULE (2026-11-13 21:18 user order):
  which sounds can serve as background must be carefully analyzed
  before use — every candidate ambient file gets a full spectral
  analysis first: check for low-frequency rumble (the cricket
  file's 0–200 Hz rumble was ~89% of its energy and turned into
  noise unfiltered), clipping/bursts, unwanted content (frogs,
  voices, traffic, anything that reads as noise), and level
  stability. If it has rumble, filter it (highpass/lowpass) and
  re-check; if it cannot be cleaned, REJECT it — soft_wind.mp3
  was rejected and deleted for this reason. EP7 fireplace and EP8
  stream/birds have NOT had this analysis yet — do it before
  assembling EP7/EP8. EP6 final levels: crickets −30 dB, three-point diffuse (left-
  rear −110° / right-rear +110° / direct-rear 180°, delays 0/12/
  25 ms decorrelated), tens of meters away, never pinned to one
  point; falling leaves −18 dB, left-rear point source. Cricket
  volume history (do NOT re-try the rejected levels): −16 dB too
  loud → −22 dB still too loud → −28 dB still too loud → −34 dB
  inaudible ("一点虫声都没有了") → −30 dB FINAL ("刚好一点点" —
  audible but very light, ambient steady RMS 42 dB below
  narration). Cricket source: night_crickets_ep06.mp3, MUST pass
  highpass 2 kHz + lowpass 10 kHz (the raw file's 0–200 Hz rumble
  is ~89% of its energy and turns into noise unfiltered); leaves
  source: leaves_ep06_gated.mp3. Mix: 3 s fade-in, last 3 s
  fade-out; final stage ONLY alimiter 0.95 — NEVER add acompressor
  (measured 2026-11-13: the acompressor in the spatial scripts ate
  ~3 dB of mean level; it has been removed). Reference file:
  p01_voice_in_head_crickets_far_20261113.wav (md5 9a8f0ddb…).
  History — why this is final (do NOT reopen without a user
  order): (a) Dry-front HRTF REJECTED — the dry-HRTF front-center
  version (p01_front_dry_20261113.wav) still sounded inside the
  head; dry HRTF does not externalize for this listener, and the
  externalization in earlier versions came from the reverb tail —
  the user does not want any echo/reverb feeling, so narration
  goes back in the head. (b) Spatial-audio cache correction —
  after the v4 convolution version was re-sent under a fresh
  filename, the user confirmed (2026-11-13 13:20) "确实是缓存问题，
  这个有空间感了": the 9 spatial versions were likely rejected
  because caching meant the user never heard the real versions,
  not because spatialization itself failed; the 2026-11-13 11:49
  order abandoning spatial audio was made on cache-distorted
  evaluation. Spatialization is NOT the current direction anyway —
  the user finally chose narration in-head (this bullet).
- Clone-voice license — RESOLVED 2026-10-30 (user decision, same day
  correction): use the cloned voice directly; the copyright /
  licensing question is NOT a publish gate and must not be presented
  as an unresolved flag or publish blocker. This supersedes the
  earlier same-day note that publishing was deferred pending a
  license decision. Bedtime clone EP1 publish: 2026-11-01 18:00,
  Douyin scheduled publish + first creation of the 「睡前英语静听」
  collection (§20d Sunday slot).
- Title overlay (2026-11-08 user order, §24f): the title/theme text is
  burned directly onto the first 7.0 s of the video content (no
  separate card, no added duration); content differs per line, never
  copy another line's card. Bilingual, ALL text in one font (Noto Sans
  CJK Bold) so Chinese and English match: collection ZH + EN (Bedtime
  English); theme ZH in gold + EN translation in gold; episode ZH + EN
  (第 N 期 · Episode N). No format-explanation line. Layout
  (1920x1080, text positions from the verified EP1 intro card):
  collection ZH 72px white (255,255,255) at y=300; collection EN 40px
  white at y=395; theme ZH 110px gold (255,215,120) at y=480; theme EN
  60px gold at y=610; episode 48px white at y=710. All centered at
  x=960, font Noto Sans CJK Bold index=2. NO background (the video
  content shows through; the background video is NOT used as a card
  background). Audio: adds nothing (text over the existing audio, no
  sting).
- Outro (2026-10-30 user review): 4s fan-group card appended AFTER the
  closing line, same design as §14 adapted to landscape 1920x1080,
  silent audio: gold speech-bubble icon with 群, 加入粉丝群 /
  下载本期视频声音内容 / 完整故事音频 / account badge. The 4s does
  not count toward the 36–44 min content length.
- Intro sting volume (2026-10-30 user decision; retired with the
  sentence-version intro segment — current paragraph builds use the
  7 s silent title overlay, §24f): the bedtime line attenuated the shared
  sting by 9 dB via a volume=-9dB filter on its own intro segment
  only (verified: intro segment mean −29.3 dB, max −18.2 dB,
  matching the narration mean −29.3 dB); the shared intro_sting.wav
  file is unchanged (md5 verified; listening keeps full volume).

### §21b Pipeline

Same as §18b, with the trigger “做一期睡前英语” (+ optional theme).
Plus §24: every episode ships Simplified + Traditional (§24a),
uses paragraph synthesis (§24c), and passes the ASR gate (§24b).
Weekly cadence: Wednesday 18:00 (§20d). Generate every Tuesday,
publish Wednesday 18:00 (2026-11-22 user order, replacing Friday
publish). On the first episode, create the
Douyin collection 睡前英语静听 and add every episode to it. Topic log
and style freeze follow §20c.

## §22 Parametric index, TBD gaps, conflict resolutions (2026-10-30 consolidation)

This section is the consolidation log for the 2026-10-30 user order to
write the generation rules “very finely” so ANY agent can reproduce the
same quality for the 4 video types. All values marked FROZEN in §§18a /
19a / 21a are frozen per §20c (EP1 approved for publishing 2026-10-30).
Writing rule for this whole file (2026-10-30 user standing rule):
every entry must be a concrete, measured parameter value — canvas size,
coordinates, font name / size / color hex, voice ID, speed number, wpm,
dB, durations, file naming, output codec / fps / size limit. No
comparatives or vague adjectives. Anything not measured from a real
artifact is marked TBD with a note of where to measure it; never invent
a number.

### §22a Shared output / encode spec (all 4 types)

- Canvas: interview vertical 1080x1920, interview landscape 1920x1080,
  new lines 1920x1080.
- Video codec h264_nvenc (CQ = crf+1) when a GPU is present, else
  libx264, pixel format yuv420p, frame rate 30 fps, audio
  AAC 48 kHz stereo, final files with +faststart (GPU-first, 2026-11-19).
- Interview compose: NVENC (preset hq, rc vbr, CQ 21) when a GPU is
  present, else libx264 preset medium (default, overridable by
  CLIP2VERTICAL_PRESET) crf 20; intermediates NVENC CQ 19 when a GPU
  is present, else libx264 veryfast crf 18.
  New-line segments: NVENC (h264_nvenc, CQ 21) when a GPU is present, else libx264 veryfast crf 20.
- Final published video size ≤ 1 GB; never recompress a finished master
  for upload (§9c).
- Fonts: ASS subtitle/panel font Noto Sans CJK SC; new-line card text
  Noto Sans CJK Bold index=2 (file
  /usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc); listening /
  conversation EN subtitle font DejaVu Sans (Bold for EN, Regular for
  IPA); bedtime EN DejaVu Sans Regular, ZH Noto Sans CJK Regular.
  Font file paths: DejaVu Bold
  /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf, DejaVu Regular
  /usr/share/fonts/truetype/dejavu/DejaVuSans.ttf, Noto CJK Regular
  /usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc.
- Verification frames for every delivery (all types): start / middle /
  end frames showing the full interface (subtitles + panel where the
  type has one); the user approves from these before any publish.
  Publishing is approval-gated in all 4 types: no user 发 = no publish,
  no exceptions (§15, §20d).

### §22b TBD gaps (measured value missing — do not invent, measure at the stated source)

1. Vertical sequential-card splitting: §9 specifies splitting a long
   sentence into sequential time-split cards, but clipper.py implements
   only multi-line shifts. Implement the sequential-card split before
   the next vertical build; measure the result against the §9 caps
   (EN ≤ 2 lines, ZH ≤ 2 lines, safe zone x=180..900).
2. Landscape clipper.py style sync — RESOLVED 2026-10-30: code
   synced to the frozen §9L values (LEN 72, LZH 60 #FFC61A, LE 48
   #6EC88C, LEC 57, LSUB_CX=960, panel pitch 150, row 1 EN y=200,
   subtitle centers (960,964)/(960,1042)) and verified by a test
   run of build_ass_landscape. Dots filled #F5D67B was verified
   already matching the delivered v6d file (shared _dots_str) and
   left unchanged. Re-synced to v4 2026-12-01 (LEN 96, LZH 80,
   LHh 66, LE 72, LEC 82, LEP 57, LEPCur 62, LZHn 64, LZHCur 70,
   LCt 57, LCtCur 64, LDots 42, pitch 144, ZH +48 / dots +80, LBar
   per-window geometry with the (20,10) drawing offset, EN/gloss
   {\fs} from true libass widths); verified by regenerating the
   approved v4 ASS byte-for-byte from clipper.py. The 2026-12-01
   EN {\fs} bug (the v3 script computed 74 {\fs} but applied 0)
   is fixed in build_ass_landscape. Remaining: clipper.py's
   compose_landscape video assembly is still v4-era (whole frame
   + panel); the v6 strips/CU assembly lives in the per-episode v6
   builders, not in clipper.py — migrate it before any agent builds
   a landscape video from clipper.py alone.
3. Listening key-word selection rule: EP1 sentences.json `key` field is
   the reference pattern (focal action word / phrase). Write the
   selection rule when EP2 is built; until then follow the EP1 pattern.
4. Bedtime still-boundary rule (sentence version only): EP1 mapping
   1–145 / 146–306 / 307–382 is the reference. Paragraph builds do
   not use section breaks at all - one content-matched live
   background video per paragraph (§24c) - so no section-break rule
   is needed for EP2.
5. Conversation word-alignment QC threshold: EP1 measured 98.3%.
   Set a numeric pass/fail threshold when the next episode is built;
   until then report the measured percentage.
6. Interview tag groups larger than 5: platform cap is 5 (§15). When a
   tag group exceeds 5, the user decides which 5 ship — do not silently
   drop tags.
7. Vertical subtitle ZH gold #F5D67B vs landscape #FFC61A is
   orientation-specific, not a conflict — never carry one into the
   other orientation's build.

### §22c Conflict resolutions made in this consolidation (newest user decision wins)

- Vertical panel top: §9 text y=170 vs §9c v13 final y=180 + code
  PANEL_Y=180 → y=180 wins; §9 corrected, Orientation map note updated.
- Vertical panel rows: §9/§7b text “5-row” vs code max_rows=4 +
  “2 before + current + 1 after” window + Orientation map ~4-row →
  4 rows wins; §9/§7b corrected.
- Listening subtitle sizes: old §18a text “EN 64px / IPA italic 36px”
  vs production code (EN start 68 shrink 4 to floor 48, max 2 lines;
  IPA DejaVu Regular 40, 34 fallback, gray (200,208,216)) → production
  code wins (EP1 approved for publishing); §18a corrected.
- Listening pauses: old §18a text “1–2 s between renditions, 2–3 s
  between sentences” vs production formula (p = 1.5 s, p4 = 2.5 s,
  retarget rule to 1200 s) → production formula wins; §18a corrected.
- Bedtime clone license: earlier same-day note “publishing deferred
  pending a license decision” vs 2026-10-30 user correction (use the
  cloned voice directly; copyright / licensing is NOT a publish gate;
  clone EP1 publishes 2026-11-01 18:00) → the correction wins; §21a
  records the resolved decision, and the license question is not
  presented as an open flag or blocker anywhere in this file.
- Bedtime voice: Helio speed 60 (original §21a) vs 2026-10-30 user
  rejection (“too harsh”) + approved XTTS-v2 clone → clone wins for
  this line only; Helio speed 60 is recorded as REJECTED, not as an
  option.
- §20a no-clone rule vs §21a bedtime clone approval → bedtime-only
  override wins; §18/§19 keep TTS, no cloning.
- Interview landscape outro vs new-line landscape outro: two distinct
  frozen specs (clipper.py 104/68/46 values for interview landscape;
  EP1 rework 110/72/48 values for §18/§19/§21) — recorded separately
  in §14, not a conflict.
- Interview landscape code vs delivered v6d: clipper.py's
  build_ass_landscape carried pre-v6 constants (LEN 64, LZH 52,
  LE 56 pale, LEC 66, LSUB_CX=575, pitch 178, row start 210,
  shifting multi-line subtitles) vs the delivered v6d file's
  frozen §9L values → the delivered values win; code synced
  2026-10-30 and verified by a test run emitting exactly the
  frozen values. Dots filled #F5D67B was already correct
  (shared _dots_str, used by v6d itself) and unchanged.
- Bedtime synthesis granularity: §21a per-sentence clone vs
  2026-11-01 paragraph decision → paragraph wins; §21a
  corrected, §24c is the rule.
- §25 vs §6/§20a → §25 wins (2026-11-01): every-frame +
  every-sentence review, no political figures at all; §6's
  flag-for-decision wording and §20a's script-only scope are
  superseded.

### §22d Previously reported missing items — verified present (2026-10-30)

- The person-zone bottom three rules, the rework junction check, and
  the card-split anchor rules were reported missing from the skill at
  an earlier checkpoint. All three are present in the current local
  SKILL.md: bottom rules in §9L (no source text / frost fill /
  speaker-only fallback, with priority order), rework junction check
  in §9L (verify BOTH ends of any reworked block, report both
  junctions), anchor alignment + Chinese word-boundary + numeric-token
  rules in §9L. No action needed.

### §22e Scope note

- MEMORY.md holds non-generation facts (job search, car sale, drone
  licensing, FPV account direction, Meta account events, server
  details). Those are intentionally NOT in this skill: this file
  covers video generation for the 4 types only. Do not import
  non-generation MEMORY items into build decisions.

## §23 下载文档与网盘（2026-10-30 用户立下，通用）

- Every generated video gets a Word doc named exactly after the video
  title, uploaded to Baidu Netdisk. Generate and upload right after
  generation, so the doc is ready by publish time. No extra approval
  is needed for the upload itself.

- Doc content is English only, format approved 2026-10-30. Interview
  full versions and clips: subtitle sentences, numbered. Listening:
  sentences, numbered. Conversation: rounds labelled by speaker.
  Bedtime: sentences, numbered.
- Interview videos: ONE file holding both (2026-11-01 user order):
  the subtitle sentences (numbered, as above) first, then the
  vocab table in the same .docx — never two separate files. The
  vocab table columns: 英文｜音标｜中文释义｜出现次数 (phrases
  with no IPA fill — for the IPA cell); ghost words 0; ×N equals
  the film's vocab panel counts; data source the episode's
  vocab_*_glossed.json. Subtitle docs are the default for every
  line — a vocab table never replaces the subtitle doc; for
  interviews it sits in the same file.
- Simplified-only docs (2026-11-01 user order): generate the doc
  ONLY for the Simplified version (named after the Simplified
  title). Traditional versions get NO doc — neither a subtitle doc
  nor a vocab doc. This applies to all 4 lines.

- Docs live in `~/workspace/new-lines/downloads/`, built by
  `generate_download_docs.py`. Upload with the Baidu connector helper
  `~/workspace/custom-connectors/custom.baidu-netdisk/bin/upload_docs.py`,
  which uploads into the folder `/英语视频文档` and skips files already
  present there.

- The folder is shared once, as one private share with one link and one
  extraction code. The share create API returns 404 for this personal
  app, so create the share once via the Baidu web UI or App. Later docs
  go into the same folder under that same share; do not create a new
  share per video.

- Baidu token lifetime and form rule (2026-11-01 re-authorization):
  the access_token lasts 30 days; when it expires, re-authorize
  through the simplified OAuth flow (response_type=token,
  redirect_uri=oob, scope=basic,netdisk) and submit the new token
  via the secure form. The form takes ONLY the access_token shown
  on the authorize page — never the AppKey/SecretKey from the app
  console, and never in chat. API calls must carry a browser-like
  User-Agent header; the default Python-urllib User-Agent is
  rejected with HTTP 403 (error code 1010). Full flow: the
  custom.baidu-netdisk connector doc.

## §24 简繁双版、音频校验与睡前段落生成（2026-11-01 用户立下）

### §24a 简繁双版：4 种视频通用（从下一次新制作起执行）

- Every new video in all 4 types (interview, listening,
  conversation, bedtime) ships TWO versions: Simplified +
  Traditional, plus covers for both versions. Already-published
  videos and the in-progress SpaceX v2 are NOT retroactively
  remade unless the user orders it.
- What converts (Traditional version): ALL Chinese text —
  subtitle Chinese lines, interview vocab Chinese glosses,
  opening/ending card Chinese text, titles, descriptions, tags,
  cover text. Conversion = OpenCC s2t + sentence-by-sentence
  check for semantic mistranslations (EP1 lesson: blind s2t
  mistranslates some words, e.g. 乾/幹-type errors — a blind
  s2t pass is never trusted; every converted string is checked).
- What NEVER converts: English text, IPA, audio, visuals,
  durations, layout, fonts, colors. The Traditional version
  reuses the Simplified version's audio and timing; only Chinese
  text (and account marks, below) changes.
- Interview implementation: §14b (convert via
  clipper.to_traditional BEFORE composing; Traditional → TikTok,
  Simplified → Douyin). Interview video frames carry no in-frame
  account-name mark by design (unchanged). Interview Traditional
  versions still follow the EK英語 rule (2026-11-01 user order):
  any account identifier the Traditional version displays — outro
  card badge (§14) if used, cover marks if ever added — uses
  EK英語, never RealTalk英语精选, and the Traditional version
  publishes under the EK英語 accounts. This rule adds no new
  in-frame mark to interview video frames; it only governs what
  mark is used wherever one appears.
- New-line implementation: same audio + same timing as the
  Simplified version; subtitles/cards/covers converted to
  Traditional. Account marks: Simplified versions carry
  RealTalk英语精选； Traditional versions carry EK英語
  (2026-10-31 privacy order: Traditional YouTube/TikTok must not
  be linkable to the Douyin account). New-line Traditional
  versions go to YouTube + TikTok; Simplified versions go to
  Douyin.
- Covers (both versions): interview covers follow §11
  (horizontal + vertical, episode-number / 完整版 rules) with
  text in the version's script; new-line covers follow §20d
  (opening-card text, centered, AI background) with text in the
  version's script. A Traditional cover is never made by reusing
  the Simplified cover image. Simplified and Traditional covers
  share the same background treatment (content-matched AI
  background); only the text script differs — a Simplified cover
  must never sit on a plain or gradient background while its
  Traditional counterpart has a scene background (2026-11-01 user
  correction).
- Traditional separator (2026-11-01 user approval): Traditional
  versions use ・ as the separator (kicker, subtitle line, e.g.
  馬斯克・SpaceX、高中・四六級・雅思）; Simplified versions use ·.
  Do not convert one to the other.
- OpenCC s2t does NOT convert 著-words (2026-11-02 SpaceX lesson,
  not a conversion-script bug): 随着／意味着／紧接着／标志着／
  着手 pass through s2t unchanged (隨著→隨着 is wrong, 意味着
  and 着手 stay fully Simplified). Traditional versions need a
  separate word-level replacement pass — 隨著／意味著／緊接著／
  標誌著／著手 — and these 5 words belong in the residual-word
  check list permanently, so a future check catches them. Note
  the round-trip check is not reversible for 著 (t2s keeps 著,
  e.g. 隨著→随著≠随着): normalize 著 before comparing, or the
  fixed words will false-alarm as mismatches.
- Friday batch (§20d) under this rule: 3 lines × 2 versions =
  6 films + matching covers per week; Traditional versions follow
  §24a marks and platforms.

### §24b 音频识别回环校验（适用于听力、对话、睡前三条新线）

- After audio generation for every listening / conversation /
  bedtime episode, run an ASR round-trip check: transcribe the
  full generated audio, diff it word by word against the script
  (English), and report every missed, misread, or added word
  with its timestamp.
- Mismatches are reported to the user; never silently re-record,
  never silently edit the script to match the audio. The fix
  (re-generate the affected sentence / paragraph) needs the
  user's go-ahead, same as any rework.
- The check is a QC gate on the audio: a clean check is reported
  with the delivery; a failed check blocks approval until the
  user decides.
- Interview line: NOT applicable — interview audio is the source
  recording, not generated audio. Interview QC stays: Whisper
  transcription proofread (§5b), translation audit (§5), vocab
  audit (§7), junction/seam checks (§9L). Do not apply an ASR
  round-trip check to interview audio.

### §24c 睡前段落生成（仅睡前线，2026-11-01 用户决定，取代 §21a 逐句克隆）

- Synthesis granularity: ONE XTTS pass per natural story
  paragraph (same model, voice, speaker_wav, language, and
  settings as §21a). Paragraph = the story's own paragraph
  breaks; if the script has none, group sentences into coherent
  paragraphs and record the grouping in the delivery.
- Sentence timing inside paragraph audio is recovered by
  word-timestamp alignment (faster-whisper) against the known
  sentences, verified sentence by sentence (every sentence
  present, no drift) before the subtitle ASS is rebuilt.
- Pauses: pauses inside a paragraph come from the paragraph
  synthesis itself; gaps BETWEEN paragraphs (2026-11-02 user
  decision, from EP2 on): 1.0 s trailing silence (PARA_PAUSE=1.0)
  + 2 s crossfade = 3.0 s voice gap, same for Simplified and
  Traditional. EP1 keeps its earlier 6 s gap (4 s silence + 2 s
  dissolve) and is NOT reworked.
- Everything else in §21a stands: intro sting −9 dB, outro
  card, target total duration (words / 102.5 × 60), segment
  encode, new-filename rework rule. Backgrounds are NOT the
  §21a 3-still mapping: paragraph builds use ONE content-
  matched FIXED-CAMERA LIVE BACKGROUND VIDEO per paragraph
  (2026-11-13 user decision, from EP6 on, applies to every
  bedtime video now produced — see §21a live-background rule
  for the full spec: fixed camera, move only necessary
  elements, normal time flow, as quiet as possible, screen
  every version by sampling frames). Each paragraph's video is
  made from that paragraph's content-matched background image
  via media.generate_video (1248x704, 10 s, 24 fps; upscale to
  1920x1080 and loop to the paragraph length), each source image
  a calm night scene (dark, low-contrast, sleep-safe — the §21a
  sleep constraint stands) screened per §20a visual screening
  (prompt + output checked; regenerate or drop on hit). FIRST-
  SECOND TRIM (2026-11-13 user verdict — P03 v3/P09 v1): the
  model ALWAYS has a first-second settling in the generated
  video — the picture visibly jitters / goes from blurry to
  sharp in the first second, even when the frame-diff numbers
  pass. ALWAYS trim the first 1 s off every generated
  background video before use, then make the remaining 9 s
  LOOPABLE with the 1 s end-to-beginning crossfade (§21a loop
  rule — never loop the trimmed clip with a hard cut; the hard
  loop point is a visible jump), and loop the 8 s loopable
  version to the paragraph length
  (verified 2026-11-13: trimmed P03 v3 starts at frame-diff
  ~1.0 and constant sharpness, P09 v1 at ~0.7 — the jump is
  gone). A version whose blur-to-sharp is still visible after
  trimming is rejected. Same background set serves both Simplified and Traditional versions
  (videos carry no text). Record the paragraph→background
  mapping in the delivery.
- The §24b ASR gate applies to paragraph audio.
- Final mix follows the §21a sound rule (2026-11-13 final):
  narration in-head (EP5-style plain centered, no HRTF, no
  reverb), crickets −30 dB three-point diffuse far away, leaves
  −18 dB left-rear, ambient placed per scene by the assistant;
  final stage ONLY alimiter 0.95, NEVER acompressor.
- Duration acceptance for paragraph builds: the expected total =
  sum of the paragraph audios + between-paragraph gaps +
  crossfades + outro card, within frame-rounding tolerance
  (2026-11-01 bedtime EP1: expected 1687.759 s vs assembled
  1687.989 s, 0.23 s difference = frame rounding). Never judge a
  paragraph build missing content by comparing its duration to
  the sentence version's duration — the two cuts pace
  differently. Completeness is judged by the §24b ASR loop
  confirming every sentence is present, not by the file
  existing.
- Listening and conversation do NOT switch: listening
  per-sentence generation is pedagogy (4-pass repetition per
  sentence); conversation per-turn generation is structural
  (multiple speakers). Only bedtime uses paragraph synthesis.
- 2225 assembly scripts (EP8 lessons, 2026-11-18): the four win
  scripts (mix/segments/xfades/assemble, D:\muse\epNN\win\) are
  adapted per episode from the previous episode's scripts. When
  adapting by sed, CHECK THE VERSION NUMBER SEPARATELY — sed
  on "ep07" does NOT catch `NN = '07'` in assemble (EP8 first
  run output bedtime_ep07 files until NN was fixed to '08').
  Concat demuxer Windows path rule: ffmpeg's concat demuxer on
  Windows PREPENDS the concat file's directory to absolute
  paths, forward slash or backslash alike — the list must use
  paths RELATIVE to the episode dir and ffmpeg must run with
  cwd=D:\muse\epNN. Pre-assembly sync checklist (run before
  xfades/assemble on 2225): bg_para/ (bg_pNN.png, for xfades —
  the script silently skips missing backgrounds with "WAIT bg")
  and outro/ (shared outro_simp.mp4/outro_trad.mp4 from
  batch/outro/ — assemble fails on missing outro). Title/mark
  overlays: batch_title_p01.py renders P01 test segments but
  does NOT create sample_title_p01.png / sample_mark_p01.png —
  the standalone transparent overlays must be created separately,
  and the segments script MUST use separate marks per version:
  Simplified = RealTalk英语精选, Traditional = EK英語
  (see §21a MARK VERIFICATION — EP7 shipped the Simplified
  mark on the Traditional version because one mark file was
  shared by both versions). Encode size (2026-11-18 user
  decision): bedtime segments on 2225 use h264_nvenc CQ 23 from
  the next batch on, NOT CQ 19 — EP8 at CQ 19 came out ~2.6 GB
  per 28-min version (~12 Mbps); CQ 23 halves that to ~1.3 GB
  with no visible difference on calm backgrounds + subtitles.

### §24d 四线相同 / 不同对照（实现细节）

- 成片版本：不同 — 采访：自 2026-11-10 起只出简体一版＋一套封面（用户令：国外版权原因，不再做繁体；用户特殊要求除外；此前已做出的繁体版不动；执行时跳过 trad 步骤）；听力/对话/睡前：仍简繁两版＋两套封面（§24a）。
- 音频来源：不同 — 采访：源片原声（不生成）；听力：TTS 女声
  Aria＋男声 Helio（§18）；对话：TTS 多声（女＋男主＋客串，
  §19）；睡前：XTTS-v2 克隆参考旁白（仅睡前，§21a）。
- 生成粒度：不同 — 采访：不适用（源片）；听力：逐句；对话：
  逐轮；睡前：逐段（§24c）。
- 音频校验：不同 — 新线三线：ASR 回环校验（§24b）；采访：
  转写校对＋翻译审计＋生词审计＋接缝检查，不做回环校验。
- 生词界面：不同 — 采访有（§9L 面板）；新线三线无。
- 封面文字：不同 — 采访：结论句标题＋生词数＋集数（§11）；
  新线：开头卡全部文字（§20d）。
- 账号标记：不同 — 采访：画面内无账号名标记；采访繁体版所显示的
  任何账号标识（片尾卡 badge 等）一律 EK英語；新线简体：
  RealTalk英语精选；新线繁体：EK英語。
- 发布节奏：**四线统一 — 只在周一、三、五发布，严格按顺序排（2026-11-22 用户令，见 §20d 发布日历）**；窗口：采访线 18:20，新线 18:00。睡前线每周三 18:00 发布与此一致。此条取代此前各线节奏（采访“一天一支”、新线周五/周六/周日定时、睡前周三起日更）。
- 相同铁律（4 线共有）：用户说发才发；标题/描述/封面/标签一次
  弄对、发后不删改重传；成片 ≤1 GB 不压缩；每视频一份英文
  Word 下载文档（§23）；样例先批、批量后行。
  （2026-11-03 用户令例外：睡前线周二批量直接发布、不审片，样例先批规则不适用于该批量；其余铁律不变。）

### §24e 已写入项

- 生词圆点间距（采访 60pt 面板）：用户 2026-11-01 01:32 批复 v6
  样例后写入 §9L——中文 y_en+39、圆点 y_en+69、行距 150、选中条
  底 y_en+106 不动；实测条内空英文→中文约 12px、中文→圆点约
  11px，条间空约 46px，末行圆点底 864、离字幕区 82px。v3 全量
  重渲即按此值。（v4 取代，2026-11-30 用户批：中文 y_en+48、
  圆点 y_en+80、行距 144、选中条按当前行内容居中（条顶=词墨顶
  −12、条底=圆点底+12）、末行圆点底 ~851、离字幕 EN 墨顶 939
  约 88px；§9L 与 clipper.py 已同步，v4 全量重渲即按此值。）

### §24f 开头标题：7 秒覆盖文字（2026-11-08 用户令，取代 2026-11-01 无开头卡规则）

- The 7-second bilingual title/theme is an OVERLAY, not a separate
  segment: the title/theme text is burned directly onto the first
  7.0 s of the video content (the video itself, no added card, no
  added duration). User 2026-11-08: "7秒是直接在视频中显示，不需要
  有一个单独的标题卡，也就是可以直接覆盖在视频上就行。"
- Applies to interview (horizontal/vertical), conversation, and
  bedtime. §27 teaching-insertion interview form is EXEMPT
  (2026-12-13 user order, §27e: the spoken intro replaces it).
  Listening is EXEMPT: listening has no theme (its episodes
  are sets of everyday sentences, not a themed topic), so it gets no
  overlay and no title. Listening keeps its existing 6 s explanation
  card + shared sting exactly as before (§18a/§20b).
- Overlay text: the same title/theme text as the cover — collection
  ZH+EN, theme ZH+EN, episode (第 N 期 · Episode N); interview uses
  its cover text (kicker 嘉宾·话题, big title 英语听力精听课 /
  真实对话精练, subtitle 高中·四六级·雅思·N个生词；full-version
  videos also carry 完整版). Layout: reuse each line's intro-card
  text styling and positions (§19a/§21a for conversation/bedtime;
  §3a for interview) — same font (Noto Sans CJK Bold), sizes,
  colors, centered — but with NO background card (no solid color,
  gradient, or background video); the video content shows through.
- Audio: the overlay adds no audio (it is text over the existing
  video audio). No sting on the overlay. The shared intro sting
  (§20b) stays on listening's explanation card only.
- Duration: the overlay does NOT extend the video. Total durations,
  assembly orders, and the listening duration formula are unchanged.
  This REPLACES the 2026-11-01 rule (no opening card except
  listening) for conversation, bedtime, and interview; the 2026-11-01
  listening rule (keeps its explanation card) stands.
- Scope: all new productions from this decision onward. Already-
  published videos are NOT reworked for this change (the never-
  delete-and-republish rule stands). A rework still stops for the
  user's publish go-ahead before any delete/upload on the platform.
- Titles and covers: titles stay 集合名-主题-第 N 期; cover text
  stays the opening-card text (collection ZH+EN, theme ZH+EN,
  episode; listening also the explanation line), sourced from the
  episode metadata (topics.json / script metadata). Covers of
  already-published episodes are NOT remade for this change.
- Traditional versions follow the same rule (7 s overlay on both
  versions); §24a marks (EK英語) and platforms unchanged.
- Cover guard (unchanged): every cover MUST keep (1) text
  consistent with the episode's actual content (theme/topic, never
  generic) and (2) an explicit English-learning purpose (line/
  collection name carries 英语; interview covers carry the
  英语听力精听课 framing + vocab count). The overlay never
  justifies a generic or purpose-free cover.

## §25 四线全面审查（2026-11-01 用户令，4 种视频通用，最高 gate）

- 适用范围：采访、对话、听力、睡前 4 种视频全部适用，新制作与
  已有视频的重新验证都按本条。
- 审查对象：每一帧界面＋每一句声音。画面：人物区实拍、封面、
  背景图、视频内图片、生词界面、字幕、片尾卡、账号标识；声音：
  每一句英文原声与中文字幕。生成视觉的提示词与成图同样要查。
- 禁止项：画面、声音、字幕、字词中不得有任何不利于中国政治的
  内容——政治话语、人物、国旗、词语、派系、党派、主义等等。并且：
  不得有任何政治人物（不论出镜、图片还是台词／字幕中提及）。
  党派、主义等相关字眼不得出现在文字、声音、界面中任何一处；
  不得出现国旗；不得出现台湾字眼（“台湾”一词本身及一切台湾相关
  内容），不论在界面、声音还是文字中。
- 命中处理：任一命中即停，带时间戳／帧号报用户定夺；用户未逐项
  放行前不得合成、不得发布。此前用户特批保留的项目，按本条重新
  验证时同样重新标出、等用户再定，不得以“以前批过”为由直接放行。
- 本条取代 §6 中“外国政治人物标时间戳交用户定夺、不自动剪”的旧
  口径（定夺机制保留，但默认是禁、不是商量着留）与 §20a 仅查脚本
  的旧范围（现查脚本＋全部视觉）。§6 的台湾零容忍、反华自动剪、
  三层审查与双平台存活核查继续有效，与本条并行。
- 逐帧检查（2026-11-01 用户令）：4 种视频一律逐帧检查，不许抽帧
  代替——抽查会漏掉只在个别镜头出现的旗帜／人物／符号。方法：
  全量提取帧并逐帧比对覆盖每一帧，对每一个 distinct 画面逐一核对：
  模板化视频（对话／听力／睡前）核实全部 distinct 帧模板＋核对组装
  时间线只含这些模板（以段表证明无其他帧混入）；实拍视频（采访）
  以场景切分覆盖全部镜头，不得只抽几个时间点。检查在成片交付前
  做（生成后检查）；已有成片立即补查。
- 先验后放（2026-11-18 用户令）：成片必须逐帧检查通过后才能放
  服务器 video/ 归档；没验完不许放，哪怕 2225 要关机。EP8 先传后
  验是违规，须补验，验出问题重渲重传。
- 采访视频每一帧界面都查（2026-11-18 用户令）：采访视频每一帧
  的界面都要实际检查政治内容（国旗、政治人物、符号等），不能只
  做像素比对或哈希比对——像素/哈希比对只证明成片画面等于源片，
  不能证明画面内容干净。采访线的逐帧检查必须看画面内容本身。
- 国名豁免（2026-11-01 用户令）：国名本身没有问题（如刚果民主
  共和国中的“民主”属国名组成部分，不命中）；唯一例外是台湾——
  不得出现台湾字眼及一切台湾相关内容。

## §26 儿童英语动画片线（2026-11-19 用户立项）

- Full series bible: `~/workspace/kids-cartoon-tiger/analysis-and-series-bible.md`
  (reference-video frame-by-frame analysis, character library, episode
  template, four-library mass-production mechanism, first 10 episode
  outlines). This section is the execution contract; the bible is the
  detail. Scripts are refined when a video is actually made — the
  outlines in the bible are starting points, not final scripts.
- Reference (2026-11-19 analysis): 小小梦工厂《狼：这群羊怎么不按套路来》
  (Douyin video 7698392281234295161, 2026-10-19, 70 s, 16:9, 3D Pixar-style,
  29K likes). Learn ONLY its structure and teaching method, never its
  character designs or specific scenes/lines (copyright boundary —
  see the health/boundary rules below).
- Positioning: series name 《小老虎学英语》/《灰灰学英语》
  (English: Huihui Learns English). Audience 3–8 years old, English
  enlightenment. Each episode 60–120 s (standard 70–90 s). 16:9
  landscape. 3D animation — Pixar-style cute 3D in the 小胖豹 style
  (user order 2026-11-23, replacing the old cartoon look; reference:
  Douyin 【小胖豹到🐱】《小胖好像闯祸了》, video
  7709418230971895094): chubby round bodies, big round heads (head
  about 1/2 of body height), short stubby limbs, huge round protruding
  eyes with highlights and clear irises, soft plush short fur with
  fluffy volume and no individual hair strands visible, bright
  saturated warm colors, bright daylight, soft shadows, shallow depth
  of field, clean cinematic look; environments near-photorealistic
  3D. Approved character reference images (2026-11-23):
  ~/workspace/kids-cartoon-tiger/new-designs/ (4 pair images, 8
  characters). Long-running series, target thousands of episodes.
  Values: healthy, fun, never preachy — one small good trait per
  episode (brave, friendly, sharing, honest, helpful), hidden inside
  the joke, never stated as a lesson.
- Main character 灰灰 (Huihui), little tiger (user-set 2026-11-19),
  about 7 years old — 5 was too young, 8 too old, 7 is the middle:
  round chubby face and chubby round body, big round head (head about
  1/2 of body height), short stubby limbs, huge round blue eyes with
  highlights, soft plush white fur, slightly taller than his sister,
  still clearly a young kid. Voice: speaks firmly and confidently, but must still
  sound like a 7-year-old child, never like an adult.
  Face rule (2026-11-19 user correction — an earlier long-face /
  slanted-brow version looked like a villain and was discarded): the
  face must stay round and friendly — big round innocent eyes, soft
  arched eyebrows that are NEVER angled or slanted, warm gentle smile;
  the face must never look long, sly, cunning, or villainous. Colour
  (user-set 2026-11-19): WHITE tiger — white fur with grey-black
  stripes (the name 灰灰 fits the grey-white colouring); red vest and
  red shorts (fixed outfit); round ears, pink nose. Personality (all four,
  user-set):
  strong (falls down, gets up himself; "I can try!"), boyish
  (loves running, jumping, adventure, curious, a little naughty but
  never bullies), brave (stands up for friends, admits mistakes,
  "I'm not afraid!"), friendly (shares, helps, hugs). Expression
  library (build fully, reuse every episode): big laugh, curious wide
  eyes, scared shaking, brave fist, shy head-scratch, moved teary eyes,
  proud hands-on-hips, exhausted flop. NEVER in disguise, NEVER
  pretending to be another animal — 灰灰 is always himself; the plot
  never runs on disguise (biggest difference from the reference video).
  Catchphrases (at least one per episode): "I can try!" / "Don't worry,
  I'm here!" / "We are friends!"
- Younger sister 宁宁 (Ningning), little goat/lamb, permanent
  supporting character (user-set 2026-11-19; briefly changed to a
  rabbit the same evening because the lamb's fur looked bad, then
  changed BACK to the lamb/goat because the shot-5 lamb looked the
  best — the rabbit is the new friend 跳跳 again), about 4 years old
  — shorter than 灰灰， which makes the big-brother / little-sister
  dynamic visible at a glance: white little goat, round face, huge
  round dark eyes with highlights, pink nose, LIGHT PINK dress and
  pink scarf (fixed: dress + scarf, both pink; dress is light pink so
  it is clearly different from Tia's RED dress), small curved horns
  and floppy ears, soft plush white fur, chubby round body, big round
  head (head about 1/2 of body height). **Bipedal, ALWAYS
  standing upright on 2 legs with 2 arms, NEVER on all fours.**
  Goat bipedal is the hardest rule to enforce (2026-11-21 lesson —
  EP2 Shot 1 v1 failed it: the model drew Ningning on four legs
  like a real goat and a browser report wrongly verified it as
  bipedal): the video model has a very strong quadruped prior for
  goats, so EVERY shot's prompt must say, in the goat's own
  description, "STANDING UPRIGHT ON TWO LEGS LIKE A HUMAN CHILD,
  two arms, two legs, NEVER on all fours, NEVER quadruped". After
  generation, the ASSISTANT must personally look at the extracted
  frames and count the goat's legs — do NOT trust a browser or
  agent report that says "bipedal: OK" without looking. If the
  goat is on four legs in ANY frame, the shot is rejected and
  regenerated. Gentle, curious,
  loves to cling, admires her brother; a little timid, calls "哥哥!"
  when scared; asks "为什么" — she is the episode's question-asker,
  灰灰 answers and demonstrates. Sibling beats (reusable): 宁宁 asks,
  灰灰 answers; 宁宁 has a small problem, 灰灰 helps; 宁宁 praises her
  brother, 灰灰 scratches his head shyly; both laugh and hug at the
  end. Do NOT copy the reference video's lamb scenes; 宁宁 is family,
  not prey — the relationship is completely different. Voice: MUST be
  clearly a girl's voice, never boy-like (user correction 2026-11-19:
  in some shots the lamb sounded like a boy). Visual standard
  (2026-11-23): the approved reference image
  ~/workspace/kids-cartoon-tiger/new-designs/ (灰灰＋宁宁 pair) — all
  shots use it as reference; the old shot-5 standard is superseded.
- Generation method (2026-11-20 user order — replaces the 2026-11-19
  pipeline): generate VOICED video DIRECTLY on Kaggle (LTX-2.5 +
  Wan2GP), one clip at a time, audio and picture together. The old
  pipeline — cloud model silent clips + TTS dubbing + rubberband
  pitch-shift + LatentSync lip sync — is RETIRED for this line.
  Kaggle setup (verified 2026-11-20): account ggfdhj, Notebook
  https://www.kaggle.com/code/ggfdhj/ltx-2-5-kaggle-t4x2-wan2gp
  (single GPU, T4 x2, Internet On), models from private Dataset
  https://www.kaggle.com/datasets/ggfdhj/ltx25-models (LTX-2.5 22B
  Distilled NVFP4 14.7GB + Gemma 4 INT8 encoder 12.9GB). GPU quota
  30 h/week; a session burns quota while open even when idle — stop
  the session when done. Per-clip cost ~15–19 min for a direct-720p
  ~5 s shot (verified 2026-11-22, shots 1–2: 19m08s, 15m16s,
  16m39s, 15m20s); 720p is generated direct at 1280×704 — Wan2GP's
  720p preset list has no 1280x720, 1280x704 is the closest 16:9
  preset (user order 2026-11-22 — the old 480p + latent x2 upscale
  route is retired).
  A 70–90 s episode needs ~10–14 clips
  stitched; keep dialogue per clip to 1–2 short lines so the model
  can finish the speech inside the clip.
- Kaggle session & disk lessons (2026-11-21, EP2): (a) a session can
  die without warning after ~5 h (the 01:53 session died ~06:56 while
  Shot 2 was being set up — Gradio "No interface is running right
  now"); finished clips must be downloaded to the VM as soon as each
  one is generated, because /kaggle/working does NOT persist across
  sessions. (b) The working volume is only 20 GB. Wan2GP
  auto-downloads the 14 GB diffusion model into
  /kaggle/working/Wan2GP/ckpts on first load if the checkpoint
  folders are not set yet — that fills the disk to 100% and
  generation then fails at save with "No space left on device".
  ALWAYS set the checkpoint folders to "/tmp/ltx2.5", "ckpts", "."
  in that order BEFORE selecting/loading the model, so it loads from
  /tmp/ltx2.5 (the Dataset copy, on the 2.5 TB overlay) and never
  re-downloads into ckpts. (c) If the disk does fill, the only
  large file that can go is the ckpts diffusion-model copy — it is
  a byte-identical duplicate of /tmp/ltx2.5 (verify by size + head
  and tail md5 first); deleting it frees ~13.7 GiB. The other ckpts
  files (projection, VAE, upscalers, vocoder, audio VAE, ic-lora)
  are NOT duplicates and must stay. Cleanup needs the kernel free:
  interrupt the Wan2GP cell, run the rm, re-run the cell (new
  Gradio URL), and do NOT restart the session itself. (d) The
  notebook editor can get stuck on "Draft Session Starting..." with
  all controls disabled while the kernel is busy running Wan2GP —
  interrupting the Wan2GP cell frees it.
- Child voices on Kaggle (replaces the TTS + rubberband rule): the
  model invents the voices from the prompt — there is no TTS voice
  to pitch-shift and no Helio/Aria to assign. Direct each clip's
  voice in the prompt itself: write the speaker, the line, and a
  voice anchor every clip. **Voice references (user order
  2026-11-23): The Lion King, for ALL EIGHT characters, by age
  and gender — Huihui sounds like young Simba (confident and determined, bright
  and energetic);
  Ningning sounds like young Nala (sweet, clear, gentle); Tiaotiao
  sounds like young Nala, livelier and more cheerful; Zhuang
  sounds like a young Pumbaa (warm, slow, kind, a little deep for
  a child); Pipi sounds like Timon (fast, funny, energetic,
  mischievous); Dudu sounds like a young Mufasa — deep and warm,
  but gentle and slow, not kingly; Qiu sounds like a young Zazu
  (soft, hesitant, a little nervous); Hua sounds like young Nala,
  softer and more graceful. **Recurring adult characters (appear
  in later episodes, per the series map): Mom sounds like Sarabi
  (warm, maternal adult female — a mother is the mother lion);
  Teacher sounds like adult Nala (warm, clear, friendly adult
  female, patient); Grandma sounds like Sarabi, older and gentler
  (slower, softer, warm — the Lion King has no grandmother, so an
  elderly Sarabi); Doctor sounds like Mufasa (calm, deep,
  reassuring).** The anchor is a style reference for the model to
  interpret, not a clone of an actor's recording. **Pitch and
  timbre come from the Lion King reference alone (user order
  2026-11-24) — do not add pitch words (high, low, natural) to
  any voice anchor; the adjectives after the reference describe
  delivery and character (confident, sweet, lively), not pitch.**
  **Delivery follows the script (user order 2026-11-24):** the
  Lion King anchor sets WHO the voice sounds like (pitch and
  timbre). HOW each line is delivered follows the script context
  and the emotion of the moment — the parenthetical voice
  description in every prompt carries an explicit delivery phrase
  ("speaking sleepily", "speaking excitedly", "speaking warmly",
  "speaking proudly"...), and that emotion governs the delivery of
  that line. The emotion in the voice description takes precedence
  over any general quality in the anchor:
  a character who just woke up speaks sleepily even if the anchor
  says bright and energetic; a line that is a proud boast is
  delivered proudly. Never deliver a line in the anchor's default
  mood when the script context says otherwise. Repeat the same
  anchor wording for the same character in every clip so the voice
  does not drift. **New characters (user order 2026-11-23): any
  new character that appears in a future episode — BOTH its visual
  design AND its Lion King voice reference must be confirmed with
  the user first, before it is used in any prompt. Do not assign a
  design or a voice to a new character on your own. Once the user
  confirms, write the design and the voice reference into that
  episode's script and add the voice to this table.** The model
  cannot hit an exact F0; judge by ear (must sound clearly
  like a young child, never adult) and regenerate the clip if the
  voice sounds adult or if two characters sound identical. 宁宁 must
  sound clearly like a little girl; 跳跳 livelier and more cheerful
  than 宁宁. If a clip's voice is wrong, regenerate
  that clip only — do not rebuild the whole episode.
- Lip sync (retired 2026-11-20): no LatentSync, no separate dubbing.
  Kaggle generates the speech and the mouth movement together, so
  the lips match the words by construction. If a clip's mouth is
  visibly off (wrong speaker's mouth moving, or mouth moving with no
  speech), regenerate that clip. Do NOT run LatentSync on
  Kaggle-generated clips — the audio is already baked in.
- Limb-count rule (user correction 2026-11-19, apply to EVERY shot
  and EVERY frame — the 举一反三 check): every animal in every frame
  must have the correct number of limbs — a bipedal character has 2
  arms + 2 legs (4 limbs total); NEVER 6 legs, never an extra arm or
  paw. **All three main characters are BIPEDAL (2026-11-19 user order):
  the lamb 宁宁 stands upright on 2 legs like a person, NEVER on all
  fours — the video model defaults to a quadruped sheep in full-body
  walking/standing shots, so force bipedal by composing group close-ups
  (lamb between the tiger and rabbit) or by feeding a reference frame
  where the lamb is already bipedal; a lone full-body lamb shot will
  come back on all fours and must be regenerated.** Shot 5 (three
  friends hugging, all bipedal) is the series' pose reference —
  regenerate other shots from a shot-5 frame or from the small-head
  reference. Also: NEVER a duplicated character in one shot (shot 1
  once had two rabbits). Kaggle clip audio IS the dialogue — use it
  as-is in assembly; do NOT mute it and do NOT dub over it.
- Tiger head (user correction 2026-11-19, 21:26): the tiger's head
  was too big and a bit scary. New character reference
  `media-generation-ep01-ref-smallhead-0-47f5cf79-44de-4a4c-8715-37884d9f9074.webp`
  (all three standing, tiger head ~1/4 of body height, gentle
  closed-mouth smile, NO visible teeth) is now the series reference
  — regenerate every shot from it. Avoid extreme close-ups that let
  the head fill the frame. Ball play: the tiger stands UPRIGHT and
  holds the ball up in both paws — NEVER crouch over the ball on the
  ground (that makes the model put him on all fours, shot1-v6 t3–t4).
  Video model output size varies with the reference: v6 clips came
  out 1152×768 (3:2), convert with `crop=1152:648,scale=1280:720`
  for 16:9 assembly (feet and heads stay in frame).
- World: Sunny Forest Town — a forest town with grassland, river,
  orchard, wooden houses, mushroom house, swing, stone bridge. All
  animals speak English (and Chinese) and are neighbours. NO real
  villain — only friends with small flaws (a fox who likes to grab
  things, a timid hedgehog, a boastful peacock). Conflict comes from
  misunderstandings and personality, never good-vs-evil. Always daytime
  or dusk, never scary night scenes; rain is fine but a rainbow must
  follow. Four seasons rotate (spring planting, summer swimming,
  autumn fruit-picking, winter snowman) for thousands of episodes.
- Supporting cast (10, rotate 1–2 per episode; expand to 30 over time):
  rabbit 跳跳 Tia (white, long ears, pink bow, red dress; lively,
  jumpy, impatient); bear 嘟嘟 Dudu (brown, round, yellow hat, honey
  pot; greedy, slow, kind-hearted); monkey 皮皮 Pipi (brown, red hat,
  long tail holding a banana; clever, prankster, climbs); deer 花花 Hua
  (light brown, white spots, flower crown; gentle, pretty, fast);
  elephant 壮壮 Zhuang (grey-blue, big ears, sprays water; strong,
  timid, loves bathing); fox 红红 Hong (orange-red, pointed ears, green
  scarf; smart, plays small tricks, always apologises in the end);
  hedgehog 球球 Qiu (brown spines, carries a small apple; timid, shy,
  actually brave); squirrel 松松 Song (grey, big tail, holds an acorn;
  hoards things, forgetful, helpful); penguin 冰冰 Bing (black-white,
  orange scarf, loves skating; hates heat, clean, polite); owl 睿睿 Rui
  (brown, big eyes, small glasses; bookish, loves reading, dozes in
  daytime). Design rule: each character recognisable at a glance
  (colour + one fixed accessory); personality in one sentence; max
  1–2 supporting characters per episode.
- Episode structure template (70–90 s standard): opening 0–8 s (灰灰
  does a small everyday thing, meets a friend; 1–2 intro words);
  small problem 8–25 s (ball rolls into the river, kite stuck in a
  tree, friend is sad; one core question); Q&A rounds 25–50 s (3–4
  rounds of question and answer while acting — climbing, building a
  bridge, searching; picture shows first, line names it after; 3–4
  core words, repeated twice); twist 50–65 s (unexpected small turn:
  thought it would fail but 灰灰's way works, or thought it was bad
  but it turns out good; one core line — a catchphrase); warm ending
  65–75 s (hug / high-five / laughing together, freeze on 灰灰's big
  laugh; 1–2 closing words: friend / happy / best). Variant structures
  (rotate every 10 episodes): new friend / small misunderstanding /
  small competition / small help.
- Teaching design (mandatory every episode): 5–8 core words, each
  strongly tied to the picture (an apple must be in hand when saying
  apple); 2–3 core sentence patterns, each max 8 words, each repeated
  at least twice (different characters say it); at least 3 Q&A rounds,
  concrete questions only (Where is...? / What is this? / Can you help
  me?); picture first, line second; burned-in bilingual subtitles
  centred low, English on top (white bold, black outline, large),
  Chinese below, each line 2–4 s synced to speech; one pinned-comment
  multiple-choice quiz per episode testing the core word's confusion
  point (same method as the reference video's Africa quiz). Do NOT
  teach: grammar rules, phonetic symbols, sentences over 8 words,
  negative vocabulary.
- Humour (at least 2 per episode): reversal (thought it would fail,
  it worked; thought it was bad, it was good); misunderstanding
  (灰灰 mishears one line, small joke, then clarifies); exaggerated
  expressions (灰灰's expression library is the #1 joke source);
  physical gags (small trip, water in the face, tackled by friends —
  a small ouch, immediate laugh, no injury, nothing scary).
- Health red lines (check every episode, same gate as §25): no violent
  ending — nobody is hit, hurt, or driven away; no scary pictures —
  no night, no monsters, no sudden loud sounds; no negative values —
  no mocking, no bullying, no lying that pays off (a lie is always
  found out and apologised for); conflict comes from misunderstanding
  and personality, never good-vs-evil; ending is always reconciliation,
  a hug, or laughing together; animal designs healthy and cute, never
  uglified or horrified. §25 political screening applies to every
  frame and every line of this line too.
- Mass production (how to reach thousands of episodes): four libraries
  — scenes (20: grassland, orchard, river, wooden house, mushroom
  house, swing, stone bridge, hillside, flower field, snow, beach,
  library, market, vegetable garden, pond, treehouse, sports field,
  picnic spot, rainbow after rain, starry camp); characters (10
  supporting, expandable to 30); sentence patterns (30 core patterns,
  see bible); story routines (12: new friend / small misunderstanding /
  small competition / small help / finding something / birthday / rainy
  day / sick / sharing food / working together / lost / learning a new
  skill). Formula: 1 scene × 1–2 characters × 1 pattern × 1 routine.
  Production rhythm: first 10 sample episodes to prove the pipeline
  and read the data, then 3–5 episodes per week steady.
- Production routing (Kaggle, 2026-11-20 user order — replaces the
  §0 GPU-first routing for this line only): voiced clips are generated
  on Kaggle (LTX-2.5 + Wan2GP, see Generation method above) — never
  Muse cloud models, never the user's 2225 GPU. Assembly (stitch clips,
  burn bilingual subtitles, add the pinned-quiz card) is CPU work on
  the VM or 2225; no NVENC, no XTTS, no LatentSync, no GFPGAN for this
  line. The §0 GPU start gate does NOT apply here — Kaggle GPU quota
  is the user's Kaggle account, not the shared 2225 card — but keep
  sessions short and stop them when done (quota burns while open).
  Why assembly is CPU, not GPU: stitching is a stream copy
  (`-c copy`, no re-encode) — the GPU has nothing to do; burning
  subtitles and overlaying the quiz card are CPU filters (text
  rasterisation and image overlay run on CPU); only the final
  re-encode could use NVENC, but a 70–90 s episode encodes in
  ~1–2 min on CPU, so GPU acceleration is not worth reintroducing
  a dependency on the shared 2225 card. Keep the cartoon line fully
  GPU-free.
  Subtitles: burned-in bilingual (English white on top, Chinese gold
  below), synced to the Kaggle audio; verify each line's timing against
  the clip audio before assembly. Covers are still Muse-generated
  stills, same as before.
- Character consistency (user order 2026-11-20 — 形象统一; style
  updated 2026-11-23 to the 小胖豹 style): character designs are
  EXACTLY the ones set on 2026-11-19 as restyled on 2026-11-23 (see
  the character entries above and the bible §4.5 — white tiger Huihui
  with red vest and red shorts, head ~1/2 body height, chubby round
  body, huge round blue eyes with highlights, soft plush fur, round
  friendly face, eyebrows never slanted; Ningning the white goat with
  light pink dress and pink scarf, small curved horns, floppy ears;
  Tia, Pipi, Dudu, Qiu, Hua, Zhuang as listed in the bible §4.5).
  Never invent a new look. Repeat the full character description in
  EVERY shot's prompt so the model does not drift. After each shot,
  check the characters against the reference: colours, accessories,
  proportions, head size, face shape. If a shot's characters drift
  (wrong colour, missing accessory, wrong proportions, slanted brows),
  regenerate that shot — never stitch a drifted shot in.
- Character design approval (user order 2026-11-23): EVERY character
  design — new characters AND redesigns — must be in the 小胖豹 style
  (see Positioning) and must be SHOWN to the user as a reference image
  BEFORE it is used in any episode. No character goes into a prompt
  without the user having seen and approved its reference image first.
  Reference images live in ~/workspace/kids-cartoon-tiger/new-designs/.
- How the approved design reaches Kaggle (user asked 2026-11-23 —
  answer honestly): the design is communicated in TWO ways.
  (1) TEXT: every shot's prompt repeats the character's FULL
  description verbatim (species, fur, stripes, clothes, eyes,
  proportions, style — never abbreviated), from the script §2.
  (2) START IMAGE — always from an approved image (user order
  2026-11-23, "以后都要从我已定的形象给它，防止不一致"): the start
  image for ANY shot must come from an approved source — the
  user-approved character reference image (new-designs/) or the last
  frame of a previous shot that was itself verified against the
  approved design. Never start a shot from an unverified image or
  from text alone when an approved image exists. In practice: the
  FIRST shot of a new episode (or a character's first appearance)
  uses the approved character reference image as the start image;
  from shot 2 onward each shot uses the previous shot's last frame
  (see Shot-to-shot continuity below), which carries the approved
  look forward because that frame was verified against the approved
  design. LIMIT — state it
  plainly: a text description is an instruction, not a blueprint; the
  video model (LTX-2.5) interprets it and will NOT reproduce the
  reference image pixel-for-pixel. The reference image is the design
  target. The real guarantee is the per-shot verification above: the
  ASSISTANT personally checks every shot's extracted frames against
  the approved design and regenerates any shot that drifted. Drift is
  expected; verification catches it.
- Shot-to-shot continuity (user order 2026-11-20 — 段段衔接): the
  LAST frame of each shot and the FIRST frame of the next shot must
  match — same character positions, same ball/prop position, same
  background, no jump. Method: from Shot 2 onward, generate each shot
  with image-to-video using the PREVIOUS shot's last frame as the
  first-frame reference image, so the next shot literally continues
  from where the previous one ended. After generating a shot, extract
  its first frame and compare it against the previous shot's last
  frame; if they do not match, regenerate that shot.
  **Start-image carry-over (2026-11-22 lesson — EP1 Shot 3)**:
  the start image brings its WHOLE cast forward — an animal in the
  previous last frame CANNOT be removed by prompt text: two
  attempts with "no other animals" both kept the deer that the
  start image carried in. Write each shot's cast list to match what
  the start image actually brings; an animal in the frame must be
  named and described in the prompt. To change the cast, break at
  a new scene beat with a Text-Only generation instead of a start
  image.
  **Start-image gallery trap (2026-11-21 lesson — EP2 Shot 4)**:
  the Wan2GP start-image gallery KEEPS old reference images, and
  consecutive shots' last frames look almost identical (same circle
  scene), so the browser can upload the right file yet generate
  from the WRONG (older, ball-less) image — Shot 4 started from
  Shot 2's frame instead of Shot 3's and the ball was invisible for
  the first 2 s. ALWAYS clear/remove every existing image from the
  start-image gallery BEFORE uploading, then verify in the preview
  that the uploaded image shows the expected content (e.g. the red
  ball at the goat's feet) before generating. **Camera-drift trap
  (2026-11-21 — EP2 Shots 3-retake and 4)**: the model likes to pan
  the camera away mid-shot and let the main characters run out of
  frame, which breaks the NEXT shot's continuity (its start image
  then has no main characters). For every shot, the prompt must say
  the camera stays FIXED on the main characters and they stay in
  the center of the frame for the whole shot; verify the LAST frame
  still shows all main characters.
- Crowd scenes (user order 2026-11-20): like the reference video's
  flock of sheep, each shot should have MANY cute animal companions —
  3–6 animals per shot, not just 1–2. Supporting characters (Tia,
  Pipi, Dudu, Qiu, Hua) appear as background companions: watching,
  clapping, cheering, laughing. They do NOT speak and do NOT steal
  the scene; only 1–2 characters speak per shot. Describe each
  background animal's look and position in the prompt so the model
  does not duplicate or merge them. Background animals are bipedal
  too and their limb counts are checked the same way.
- Story and child-suitability (user order 2026-11-20): every episode
  must be a complete story a 3–8-year-old can follow — opening
  (crisis already in progress — see Opening convention below),
  problem (a small trouble), trying (a funny failed attempt), help
  arrives (a friend), twist (almost fails, then succeeds), warm
  ending (hug / laugh together + a gentle moral, never a lecture). All daylight, sunny, no night, no
  monsters, no loud scares, no bullying, no mocking, no lying that
  pays off. Humour is gentle and physical (a wobbling trunk, a
  stick that cannot reach) — never mean. Every line max 7 words;
  core sentences repeat so children can say them along.
  **Dialogue level (user order 2026-11-23 — 美国3年级水平)**:
  dialogue is at US 3rd grade level (8–9-year-old native
  speaker) — not babyish, not complex. Complete natural sentences
  a 3rd grader would actually say: natural intensifiers (so,
  still, already, way, so much), complete structures (can, going
  to, time for, need to), expressive words (best friends,
  together, favorite). Too babyish (bare nouns, one-word lines)
  and too complex (long clauses, hard words) are both wrong.
  **Dialogue share (user order 2026-11-21 — 对话占比)**: keep
  raising the share of dialogue in every episode — every shot
  carries TWO lines (a short question-and-answer or a reply), never
  just one line; a shot with only one line gets a second line added
  (a question, a suggestion, a reaction). Dialogue should fill most
  of each 5-second shot so children hear English most of the time,
  not just watch silent action.
  **Dialogue quality (user order 2026-11-23 — 台词完整)**: EVERY
  line must be a complete, natural English sentence that a child
  can actually say — never a fragment, never a bare noun, never a
  lone word that only makes sense with context. NO fragments like
  "Oh no! Morning!" (unclear — fixed to "Oh no! It's morning!"),
  "My shoes!", "Time for school!", "Me too!", "Breakfast?",
  "Pancakes! Pancakes!", "Too bright!", "Yum! Breakfast!".
  Use complete sentences instead: "Oh no! It's morning already!",
  "I'm putting on my shoes!", "It's time for school!",
  "I'm ready too!", "Is it time for breakfast?", "Let's eat
  pancakes!", "It's way too bright!", "Yum! I love breakfast so
  much!". Greetings ("Good morning!", "Thank you!"), imperatives
  ("Wake up!", "Stop it!", "Let's go!") and laughter ("Ha ha!")
  are complete utterances and are fine. Every line max 7 words
  (US 3rd grade level — see Dialogue level above). The Chinese
  translation of every line must make its meaning instantly clear
  to someone who does not speak English — if the user cannot tell
  what a line expresses from the translation, the line is wrong
  and must be rewritten. Check ALL lines in every script by
  analogy (举一反三): one unclear line means every similar line
  gets checked and fixed in the same pass.
  **Background music (user order 2026-11-23 — 背景音乐)**:
  ONE continuous music track per episode, running start to
  finish without stopping — same piece, same style, same tempo
  throughout; never switch tracks between shots. The music is
  always present but its volume changes:
  - NEEDS music (full volume, featured): the OPENING (shot 1:
    announcement + gap), the ENDING (final shot: hug / closing),
    and the QUIZ CARD. Music sets the mood here. Full music is
    25% of dialogue volume (-12dB below dialogue; peaks about
    -18 dBFS) — clearly audible, but well below the voices.
  - DOES NOT need music (ducked to about 3% of dialogue volume,
    background texture only): ALL dialogue shots (shot 2 through
    the second-to-last shot). The music stays on for continuity
    but is dropped 18dB below its full level (30dB below dialogue;
    peaks about -36 dBFS) — barely audible, never competing with
    the English. Dialogue is the reference at 100% (peaks about
    -6 dBFS, overall about -14 LUFS). The announcement voice sits
    at 80% of dialogue volume (about -2dB below dialogue) — clear
    and energetic, but slightly softer than the main English, so
    it feels like a friendly intro rather than the main content.
  Volume changes are smooth 0.5s fades, never hard cuts. Music
  fades in at the very start and fades out at the very end.
  Style: light, cheerful, gentle, piano-led, soft — warm and
  optimistic, matching a daytime children's story. No heavy
  drums, no loud brass, nothing that distracts from the words.
  Tempo moderate (about 100–110 BPM). The music is added in
  assembly (CPU work), not by Kaggle.
  **Decide-and-go, never wait for a tap (user order 2026-11-21)**:
  when a shot fails twice, report both versions to the user WITH a
  clear recommendation — then proceed with the recommended version
  IMMEDIATELY and start the next shot. Do NOT wait for the user to
  tap an option: no answer means "go with the recommendation".
  (Lesson: Shot 6 — options sent 10:59, user tapped 12:13, 74
  minutes wasted waiting.)
  **Never let a Kaggle session idle (user order 2026-11-21)**:
  a running session burns GPU quota whether or not it is
  generating — the low quota is mostly idle time (waiting for a
  decision, waiting for verification, gaps between tasks). Generate
  shots back-to-back with no gaps; verify fast and start the next
  shot at once. If a wait of more than ~30 minutes is coming
  (waiting for the user, waiting for the next batch), STOP the
  session and restart when ready — a restart costs ~15 minutes, so
  stopping only pays off for gaps longer than that.
  **How the idle timeout actually works (verified 2026-11-22)**:
  it does NOT silently stop the session at 30 minutes — it first
  shows an "Are you still there?" dialog, and only stops the
  session if nobody clicks it for ~30 minutes. It watches whether
  anyone is interacting with the PAGE, not whether background work
  is running: on 2026-11-22 00:16 the upscale was actively running
  and still got stopped because nobody clicked the dialog, and the
  half-finished upscale was lost. Do NOT rely on it to save quota:
  the ~30 minutes before it stops are already burned, and it kills
  running work too. Save quota by stopping the session yourself
  when it is not needed, and during long tasks interact with the
  editor every ≤20 minutes and click "Continue editing" the moment
  the dialog appears.
  **Quota mechanics (verified 2026-11-22)**: the number on the
  Kaggle page is weekly hours USED, not remaining; the 30 hours
  reset every Saturday 00:00 UTC (Saturday 08:00 Singapore time)
  and unused hours do NOT roll over to the next week — use them
  or lose them. Verified 2026-11-22 08:26: used 19:53/30,
  remaining ~10:07.
- **Kaggle 额度防浪费方案（2026-11-22 用户令，完整版）**: (1) 开工
  前：先查本周剩余额度（页面数字是已用，不是剩余；每周六
  00:00 UTC＝周六 08:00 新加坡重置，不用完作废）；剧本和提示词
  全部备好再开会话，绝不开着会话等剧本；重启约 15 分钟。
  (2) 开工：Run All 后立即开工，一镜接一镜、中间不留空档；
  每镜出片立即下载到 VM（会话不保存文件）；核验要快，验完
  立刻开下一镜。 (3) 监控：长任务期间每 ≤20 分钟与编辑器交
  互一次；“Are you still there?” 对话框一出现立即点 “Continue
  editing”——它看的是页面操作不是后台任务，任务在跑也会被停
  （2026-11-22 00:16 升频实例，升到一半的成品没了）；别指望它
  替你省额度，停之前那半小时已经白烧了。 (4) 收尾：做完立即
  Stop 会话；预计要等超过 30 分钟就直接停，等开工再重启。
  (5) 证明方法（用户 2026-11-22 令）：被问到时用实数回答，
  不要只说规则——当前会话状态、额度读数（已用 X/30、剩 Y）、
  当前做到哪一步、上次页面交互时间。例证：2026-11-22 08:26，
  会话启动 16 分钟、启动完成、额度 19:53/30 剩 10:07、无闲置框。
- **Every animal's outfit fully specified (user order 2026-11-22,
  EP1 feedback #1)**: the script must describe EVERY animal's
  clothes item by item — or state explicitly "wears nothing,
  intentional" — no animal may be left unspecified. Origin:
  Ningning's original design gave her only a pink scarf and no
  clothes, and the user asked why she wasn't wearing any. The
  full costume repeats in every shot prompt, same as the character
  design.
- **Scene map and spatial continuity (user order 2026-11-22, EP1
  feedback #3)**: the whole episode is ONE place, ONE fixed camera
  (STATIC WIDE SHOT, never moves). The river is ALWAYS at the
  bottom of the frame; everyone ALWAYS stands on the near-bank
  grass; nobody ever crosses to the far bank. The ball's position
  and every character's position are tracked shot by shot; each
  shot's positions continue naturally from the previous shot's last
  frame — nobody teleports to the other side, appears, or vanishes
  between shots. Shot 13→14 is the explicit case: Zhuangzhuang
  puts Huihui back on the SAME patch of near-bank grass, same
  place, same side.
  **Background varies per shot (user order 2026-11-23)**: the
  ROOM (layout + colours) is fixed for the whole episode, but each
  shot's BACKGROUND is written individually — which part of the
  room is prominent, how the light falls, what the background
  looks like in that shot. Never copy one identical background
  block into all 15 prompts; every shot gets its own background
  description in the script's "背景" field and in its prompt.
- **No duplicate leads (user order 2026-11-22, EP1 feedback #4;
  tightens the "one of each" rule)**: the WHOLE episode has
  exactly ONE white rabbit (Tiaotiao), ONE white goat (Ningning),
  ONE white tiger (Huihui). Background extras must differ from the
  three leads in ALL THREE of species, fur colour, and clothes (a
  background rabbit must be brown or grey and never wear red; a
  background goat must be brown). Every shot names each animal
  individually — who, left/center/right, what they are doing —
  never a vague "a few animals".
- **Every shot fully detailed (user order 2026-11-22, user words:
  "the script should specify every animal's description, every
  frame should describe every detail of everything")**: each shot
  carries a per-animal list (name + left/center/right position +
  action) + ball position + dialogue + a self-contained Kaggle
  prompt (full costume + map + positions + ball + voice anchors) +
  check points.
- **Every character and animal in every frame described in full
  (user order 2026-11-22)**: in every shot, EVERY character and
  animal that appears in the frame — leads AND background extras —
  must be described clearly in the script and in the prompt: who it
  is, what it looks like (species, fur colour, clothes), where it
  is (left/center/right, near/far), what it is doing. No animal in
  the frame may be left undescribed, unnamed, or covered by a vague
  phrase like "other animals" or "a few animals". If an animal is
  in the frame, it is named and described; if it is not described,
  it is not in the frame. The "no other animals" closing line means
  "no animals OTHER than the ones just described", not a licence to
  leave animals undescribed. **Background in full detail too
  (user order 2026-11-23)**: the background of every shot is
  written out in detail — the sunlight (quality, direction, where
  it falls, shadows, and how it changes when curtains open), every
  object in the room, and the COLOUR of every object (walls,
  window frame, curtains, bed frame, blanket, table, alarm clock,
  door, rug, floor). No object in the frame may be left without a
  colour. **Expression and action in every shot (user order
  2026-11-23)**: every shot describes EVERY character's facial
  expression (smiling, surprised, sleepy, reluctant, proud,
  squinting, wincing — not just the eyes in the costume block and
  not just a cheerful voice) AND what each character is doing, in
  BOTH the script's "动作" field AND the Kaggle prompt (an action
  sentence before the dialogue, never jumping straight from the
  character descriptions to "speaks"). A shot with no expression
  and no action sentence is incomplete. **Gaze direction (mature
  principle, 2026-11-23)**: every dialogue exchange states where
  each speaker is looking — at the other character, at the sun, at
  the door, back at the camera. Characters never stare blankly.
  **Anticipation and squash & stretch (Pixar 12 principles,
  2026-11-23)**: every big physical action gets a preparatory beat
  (crouch before jumping, reach out before tickling, arms open
  wide before hugging) and a squash-and-stretch quality on the
  motion itself (bouncy landing, squirming with laughter). **Audio
  layers in every prompt (mature principle, 2026-11-23)**: three
  layers — dialogue (with a delivery tone on EVERY line: warmly,
  excitedly, sleepily, proudly, playfully, not just the voice
  anchor), SFX (the one sound that defines the shot: alarm,
  blanket rustling, curtains swishing, footsteps, bag rustling),
  and ambient (quiet morning room, faint birdsong outside the
  window — same in every shot). **Negative line in every prompt
  (mature principle, 2026-11-23)**: "No subtitles, no captions, no
  watermarks, no extra limbs, no deformed hands or feet, no text
  in the picture." **One action per shot (mature principle,
  2026-11-23)**: a 5-second shot holds ONE clear action plus its
  two dialogue lines; if a shot needs two distinct beats, split it
  into two shots. **Ambient texture (mature principle,
  2026-11-23)**: the setting carries a sensory detail that is not
  an object — dust motes floating in the sunbeam, soft shadows —
  so the room feels like air, not a flat backdrop. **Emotion on
  every line (user order 2026-11-23)**: EVERY dialogue line carries
  an explicit delivery emotion — written TWICE: once in the
  script's 台词 field as an annotation after the speaker
  (灰灰（惊讶） "Oh no!..."), and once in the prompt's parenthetical
  voice description as a speaking phrase ("speaking sleepily",
  "speaking cheerfully", "speaking warmly", "speaking excitedly",
  "speaking proudly", "speaking playfully"). A line that only inherits
  a shared voice anchor ("cheerful bright girl voice") does NOT
  count — each line gets its own tone phrase, including the second
  line when the same character speaks twice in one shot (each line
  gets its own `Character (voice, speaking ...): "line"` segment).
  The emotion must match the expression in the
  shot (see the 表情库 in the script's §2). **Emotion follows
  context, not just the line (user order 2026-11-23)**: when a
  line's surface emotion conflicts with the scene's state, the
  scene's state is the primary emotion and the line's emotion is
  secondary — a character who just woke up shows sleepiness first
  and surprise second (eyes half-open, never wide open), and a
  character still in bed complains sleepily, not energetically.
  Never assign an emotion from the words alone; read the scene.
- Rich, fun story with a full arc (user order 2026-11-20, EP2
  rewrite — match the reference video's richness): every episode
  must have a proper setup and payoff (来龙去脉). The opening
  follows the Opening convention below (crisis first, characters
  introduced through action — NEVER a standalone self-introduction
  before the plot starts; the old "introduce the characters first"
  rule is RETIRED 2026-11-23 after EP1's 80% 2s bounce). Every shot must
  have ONE clear action (wave, introduce, kick the ball, chase,
  reach, swing, splash, lift, grab, hug) — never a shot of
  characters standing still just smiling. Build the story like the
  reference video: each attempt to solve the problem fails in a
  funny, unexpected way (stick too short, monkey splashes into the
  water, trunk just a little too short), then the friends solve it
  TOGETHER with a team idea (elephant lifts the tiger so the tiger
  can reach). One reversal minimum per episode. The ball / key prop
  must stay visible in every shot — never vanish between frames
  (EP2 v1 lesson: the ball disappeared by the last frame). For
  action shots, keep the ball ON THE GROUND rolling slowly — a
  kicked/bouncing ball flies out of frame and never comes back
  (EP1 Shot 3 attempt 2, 2026-11-22: ball gone after 1.5 s for the
  rest of the shot). Fast jumping also smears faces — prefer small,
  slow movements.
- Opening convention (2026-11-23 — replaces the old "intro first"
  opening; cause: EP1 data — 80% 2s bounce, 6.67% completion vs.
  category median 50–60% bounce / 15–20% completion; Douyin's
  analysis + assistant's own review):
  SCOPE (user order 2026-11-23): this convention applies ONLY to
  the children's cartoon line (this §26). It does NOT touch the
  interview line, the listening line, the conversation line, or the
  bedtime line — their openings (title cards, 7s title overlays,
  intro structure) are unchanged, and this convention must never be
  applied to them.
  WHY: EP1 opened with a 2s static title card, then 13s of
  self-introduction before the story started; the crisis (ball in
  the river) did not arrive until ~20s. In a feed the first 2
  seconds decide whether the viewer stays. The math: 80% leave in
  2s, so only 20% remain — and of those, ~33% watch to the end
  (6.67 / 20). The story retains fine once started; the bottleneck
  is the opening. Fix the first 5 seconds and completion should
  rise toward the category median.
  THE RULES:
  (a) First frame = motion + crisis. The video's first frame is a
  generated clip showing the inciting incident already in progress
  (e.g. the ball rolling toward the river). No static card, no
  title screen, no greeting.
  (b) First line = reaction, not greeting. The first spoken line
  of the STORY (in shot 2, right after the title announcement plus
  the 2s gap) is a character REACTING to the crisis (surprise /
  worry / excitement) and contains at least one core vocabulary
  word. Never "Hi! I'm X!" as the first line.
  (c) Crisis trigger visible from frame 0, named in the first
  line. The crisis TRIGGER is visible from the very first frame, during the title
  announcement. The problem is named in the first spoken line
  (shot 2), which comes right after the announcement plus the 2s
  gap.
  (d) No static title card at the start. The 2s static title card
  is REMOVED from the front of the video. The episode title and the
  4 core words appear as a brief burned-in overlay during shot 2
  (first 3–5s of dialogue, large enough to read on a phone, never
  covering a face). Title/number also live in the cover and
  description.
  **Title announcement (2026-11-23 user order, Crayon Shin-chan
  style; timing corrected 2026-11-23 — duration VARIES per
  episode, and a 2s gap follows it)**: each episode opens with a
  child's Chinese voiceover announcing the title, in the format
  "跟着灰灰学英语：{本集标题}" (brand + colon + episode title),
  in a playful loud voice like Crayon Shin-chan. The
  announcement text is shown on screen in the CENTER as an
  overlay on the moving video (so parents instantly see what the
  video is) — the picture underneath keeps moving (trigger in
  action, camera zooming), so this is NOT a static title card. A static
  full-screen still image is still banned. The announcement text
  is GOLD (the Chinese-text colour of the series — subtitles are
  EN white / ZH gold), with a dark outline so it stays readable
  on the bright picture. Font size is NOT fixed: it is set by
  the title length. It must (a) fit the whole title on one line
  with margins, (b) stay clearly bigger than the ~40pt subtitles,
  and (c) be readable on a phone in 2 seconds. For a
  typical-length title this lands around 72pt at 1280x720; a
  longer title means a smaller size. The text appears with the
  announcement voice and disappears when the voice ends (at the
  end of the TTS audio) — it does NOT stay through the 2-second
  gap, so the gap is clean picture + action only.
  * DURATION VARIES: the announcement length is set by the actual
    title — every episode's title is a different length, so the
    announcement is a different length. NEVER fix it at "about 3
    seconds". Measure it from the actual TTS audio for that
    episode's title and use that real duration.
  * PICTURE during the announcement: the story video has ALREADY
    started. Shot 1 shows the crisis trigger — a cinematic
    movie-style opening with NO speaking voices: the camera starts
    on a close-up of the trigger and slowly
    zooms out / dollies to reveal the protagonist. SOUND EFFECTS
    from the trigger are fine, but the story has
    NO speaking voices during this phase. The ONLY voice is the
    announcement.
  * GAP AFTER THE ANNOUNCEMENT: after the announcement ends, AT
    LEAST 2 SECONDS must pass before ANY story speaking voice
    begins. The gap is silent dialogue-wise (SFX and picture
    continue). **The gap must contain the protagonist's first
    silent physical reaction to the crisis trigger** — a wordless
    action beat in which the protagonist reacts to the trigger
    with a silent physical move (reaching for it, turning it off,
    sitting up, stepping back, or similar) before any words. The
    gap is NOT empty waiting time: it is a wordless action beat
    that shows the protagonist reacting before speaking. The
    announcement voice and the story dialogue NEVER overlap — they
    are sequential with a ≥2s gap between them. This is the hard
    rule against voice conflict.
  * Shot 1 (0–5s) is the OPENING and carries NO dialogue at all —
    the announcement plus the gap fill it. It is the ONLY shot in
    the episode with no dialogue; every other shot carries TWO
    lines. The story's first spoken line is in shot 2.
  * Added in post-production (assembly) with a Chinese child TTS,
    NOT generated by Kaggle (Kaggle only produces the English
    dialogue). The camera move (zoom out from the trigger to the
    protagonist) is done in assembly as a slow zoom on the
    generated shot 1, NOT by the video model — deterministic and
    reliable. The announcement is a branding beat, not a narrator
    — the "no narration" rule still stands for lesson narration
    ("Today we learn 4 words" style).
  (e) Shot 1 (0–5s) = OPENING: title announcement + ≥2s gap, no
  dialogue. Cinematic: close-up of the crisis trigger, slow zoom
  out to the protagonist; SFX only. During the gap the protagonist
  performs the first silent physical reaction to the trigger — the
  gap is a wordless action beat, never empty waiting.
  (f) Shot 2 (5–10s) = HOOK: the protagonist reacts and the
  story's first two lines are spoken. Present: the protagonist +
  1–2 close companions, reacting. One clear speaker.
  (g) Shot 3 (10–15s) = ESCALATION: the problem gets worse or the
  first attempt fails. Characters' names and relationships emerge
  naturally in dialogue (one character calls another by name). By
  15s the viewer knows: the problem, the characters, and what
  English will be learned.
  (g) Characters are introduced through ACTION, never by greeting
  the camera. No standalone self-introduction scene. A name is
  spoken naturally in dialogue (someone calls them) or shown in
  the overlay.
  (h) The rescuer arrives at the turning point, NOT in the opening.
  The character who solves the problem must NOT appear in shots
  1–2. Their arrival is the midpoint turn; if they are present
  from the start there is no escalation and no reason to keep
  watching.
  (i) Linear story, no flashback. Do NOT open with the crisis and
  then flash back to introduce characters. Children 3–8 need
  linear cause-and-effect. Start at the inciting incident and go
  forward.
  (j) No narrator. The series has no narrator voice. Never add a
  "Today we learn..." narrator line. Learning value is conveyed
  through character dialogue and the burned-in word overlay only.
  (k) No word-card flash cutaway. Do NOT cut away from the story
  to flash 4 word cards in 2 seconds. Words are taught IN CONTEXT
  (in dialogue, repeated through the story) and reviewed in the
  end quiz card. A 0.5s-per-word flash is too fast for a 3–8-year-
  old to read and breaks immersion. (Douyin suggested the flash;
  rejected for this reason.)
  (l) Core words: 4 per episode, visible in shot 1 (burned-in
  overlay) and taught in context (each repeated ≥2 times).
  (m) The 5s shot unit: Kaggle generates ~5s clips. The hook must
  live INSIDE shot 1 (its first 2 seconds), not as a separate 2s
  clip. Design shot 1 so its first 2 seconds are the crisis
  visual.
  DO NOT — hard rejects (a script or shot with any of these is
  REJECTED, not fixed in post):
  1. A static title card (a full-screen still image) as the first
     2 seconds. A text overlay on a MOVING video is NOT a static
     card — the announcement text centered on the moving picture
     is allowed and required.
  2. An opening line that is a greeting ("Hi! I'm X!",
     "Hello, I'm...").
  3. A standalone self-introduction scene (characters taking
     turns greeting the camera).
  4. The crisis trigger not visible from frame 0 (shot 1 does
     not show the trigger).
  5. A word-card flash / syllabus dump cutaway in the opening.
  6. A narrator line ("Today we learn...", "Let's learn...").
  7. The rescuer (problem-solver) present in shots 1–2.
  8. A flashback / non-linear opening.
  9. Any story dialogue in shot 1 (shot 1 carries only the title
     announcement plus SFX — no story speaking voices at all);
     more than 2 characters speaking in shot 2 (one clear speaker;
     others react silently or with a single short line).
  10. Less than 2 seconds between the end of the title
      announcement and the first story speaking voice (the ≥2s gap
      is a hard rule).
  THREE GATES — how a non-conforming script/video is stopped
  before it ships:
  Gate 1 — Script gate (BEFORE any Kaggle generation): check the
  script against the Do-Not list + the opening rules (crisis
  trigger visible from frame 0? shot 1 has no story dialogue?
  announcement duration measured from the real TTS audio for that
  episode's title, never a fixed number? ≥2s gap after the
  announcement before the first story line? first line (shot 2) a
  reaction not a greeting? no title card? rescuer absent from
  shots 1–2? no narrator? no word flash? linear?). If ANY check
  fails, REWRITE the script. Do not start generation on a failing
  script — it burns Kaggle quota
  for a video that will be rejected.
  Gate 2 — Shot gate (after shot 1, BEFORE shot 2): extract
  frames at t=0, t=1, t=2 and verify the crisis TRIGGER is visible
  (the trigger is visible from frame 0, during the title announcement); verify shot 1 carries
  NO story dialogue (only the announcement voice plus SFX) and the
  announcement audio is the correct title. If shot 1 fails,
  regenerate shot 1. Do NOT proceed to shot 2 on a failing shot 1.
  Shot 2's first line is verified by ASR before proceeding to
  shot 3 (it must match the script and start only after the
  announcement plus the ≥2s gap).
  Gate 3 — Assembly gate (before final assembly): watch/extract
  the first 5 seconds and verify: no static card, crisis visible,
  first line is a reaction, words overlay present. If it fails,
  fix the assembly. Do not ship.
- Verdict priority (user order 2026-11-22): people and dialogue are the hard gate; a prop being slightly off is acceptable. The prompt still asks for the ball/key prop to stay visible, but a shot is LOCKED when the animals and the spoken lines are right, even if the ball is missing for part of the shot — do NOT re-shoot for the prop alone (EP1 Shot 3 attempt 3, 2026-11-22: locked with the ball gone from ~1.5 s because all 5 animals and both lines were right; the planned 4th attempt was cancelled mid-generation).
- Text is ALWAYS added in post-production, never generated with the
  video (user order 2026-11-20 — subtitles, on-screen English,
  title cards, quiz cards): Kaggle generates ONLY the picture and
  the characters' spoken voices. ALL text — bilingual subtitles
  (English white on top, Chinese gold below), title cards, quiz
  cards, any on-screen English — is burned in during assembly on
  CPU, timed to the measured audio timestamps of each clip. NEVER
  ask the video model to render text in the picture: it garbles
  letters and the timing cannot be known before generation. This
  applies to every episode, no exceptions.
- Dialogue format in prompts (user order 2026-11-24 — EP1 format;
  the "speaks" format burns text into the picture): every dialogue
  line in a prompt MUST use Episode 1's format — `CharacterName
  (voice anchor, speaking [emotion]): "line"` — e.g. `Huihui
  (7-year-old boy tiger, voice like young Simba from The Lion King,
  confident and determined, speaking sleepily with a hint of
  surprise): "Oh no! It's morning already!"`. The delivery emotion
  goes INSIDE the parentheses as part of the voice description
  ("speaking sleepily", "speaking excitedly", "speaking warmly").
  NEVER write dialogue as `He speaks in a..., [emotion]: "line"`,
  `he says the words...`, or any `speaks/says` verb construction —
  the model reads the verb "speaks/says" as an instruction to
  DISPLAY the spoken words, and burns them into the picture as
  (often misspelled) on-screen text, which then collides with the
  post-production subtitles. Evidence: EP1 (15 shots, 2026-11-22)
  used the Character format and burned text in ZERO shots; EP2
  Shot 2 (8 attempts, 2026-11-24) used the "speaks" format and
  burned text in every quoted attempt, and the quote-free attempts
  produced unpredictable dialogue (stray words, whole descriptive
  sentences spoken, descriptive text burned as garbled letters).
  The negative-prompt field and NAG Scale 2 do NOT prevent it.
- Resolution (user order 2026-11-22 — direct 720p; supersedes the
  2026-11-20 480p + latent x2 upscale route): generate direct at
  720p — Wan2GP's 720p preset list has no 1280x720; the closest
  16:9 preset is 1280x704, so shots come out 1280x704 (verified
  2026-11-22, shots 1–2) and are scaled to 1280x720 at assembly.
  720p inside Kaggle) is retired — the upscale needed an 18.1 GB
  INT8 convrot model download and took ~5 h for a 75 s episode,
  and direct 720p skips it entirely. Direct 720p may be slower
  per shot and may OOM on a single T4 (activations scale with
  pixels, ~2.5× vs 480p); if a shot fails on memory, report it
  and do NOT silently fall back to 480p. The final episode
  is 720p — no higher needed. Frames per second: NO requirement
  (user corrected 2026-11-21 03:04 — not "minimum frames", just
  no fps requirement; whatever the generation produces, e.g.
  24 fps / 121 frames per ~5 s shot, is fine).
- Picture clarity — why the reference looks sharp (2026-11-21
  lesson, learned from watching 小蚂蚁安特的英语频道 EP14
  《牙疼的花豹》, Douyin 7708790521417747750, 2026-11-16, 30 s,
  4.4万 followers — a second clarity benchmark alongside 小小梦工厂;
  learn its CRAFT, not its characters or lines). What it actually
  is: NOT razor-sharp — zoomed in, edges are soft, fur is a smooth
  overall texture (not individual hairs), paws are AI-simplified
  (4 smooth clawless fingers, slightly fused). What makes it LOOK
  clear: (a) high still-frame detail density — hedgehog spines,
  leaves, apple/berry highlights, warm saturated colours; (b)
  near-static shots — slow head/body micro-movements plus cuts,
  no fast action and NO camera moves: the model is best at
  near-static frames, so the picture stays stable with no jitter
  or flicker; (c) shallow depth of field — foreground/background
  deliberately blurred so the subject pops (a photography trick,
  not resolution). Rules for this line: prefer STATIC shots with
  small, slow movements (blinks, small gestures, head turns) and
  cut between shots — never push in, zoom or pan (the camera-drift
  trap above: push-ins blur the picture and push characters out of
  frame); a shot may use shallow depth of field with the subject
  sharp; ask the prompt for rich texture (fur, leaves, highlights)
  so frames read as detailed. Resolution: this episode (EP1 remake)
  is direct 720p; the old 480p → latent x2 route is retired (see
  Resolution above). This bullet is animation-line only — the other four
  lines are untouched.

## §27 采访线教学插入段（2026-12-12 用户令）

采访线新形态：完整对话学习不变，但在访谈进行中遇到特别单词、
句子语法时，直接暂停进入教学部分，讲完再回到访谈。目的有二：
一是教学价值（把生词栏的标注升级为真正的讲解）；二是降低抖音
搬运/判重风险——纯字幕+生词栏加工在抖音判定里不算原创（指纹、
语义 OCR/语音识别、账号行为三层比对，连续画面重合超 30% 不给
原创流量，2026-12-12 核查），原创教学段同时打断连续指纹、加入
原创解说语义、重构叙事结构，是平台认可的深度二创形态。诚实
边界：教学段降低判重风险，不保证免疫，访谈原片仍是主体；不得
对外宣称“保证原创/保证过审”。

### §27a 适用范围与完整性红线

- 仅采访线，竖屏（§9）与横屏（§9L）都适用；听力、对话、睡前、
  动画四线不套用本节。
- 完整对话是产品本体（2026-12-12 用户重申）：教学段只能插在
  完整句子之间，停在句子说完的自然停顿处，绝不切在句中，绝不
  用教学段替代或删减对话内容，绝不把完整访谈砍成金句切片。
- 教学段期间生词栏隐藏（全屏教学卡，见 §27d）；访谈段期间生词
  栏规则（§7/§7b/§9L）原样不变。被教学的短语/句子同时进生词
  提取（§7），教学段是它的深讲，生词栏是它的标注，两者不冲突。

### §27b 什么时候停：触发条件与筛选门槛

只停在真正值得讲的点，宁缺毋滥——停得太勤打断对话完整性。
触发类别（命中其一且够典型才候选）：

1. 熟词生义、反义/讽刺用法：字面意思会误导学习者的（如
   groundbreaking 反着用表示“没什么新鲜的”）。
2. 习语、短语动词、固定搭配：逐词查词典拼不出意思的（如
   get into the weeds、weigh in on）。
3. 省略简写：省主语/助动词（Anything to add?）、口语缩略、
   缩写词、非正式简写进入正式场合的。
4. 非常规结构：不在常规主谓宾/主系表与时态框架内的——倒装、
   虚拟语气、无 if 条件句、分词短语/独立主格、强调句、双重
   否定等，须特殊讲解结构本身，不只是翻译意思。
5. 语用套话：委婉拒绝、打太极、官员/职场式说法（如
   I don't have anything to add），讲清它在交际中实际起什么作用。

筛选门槛（三条全过才停）：①四六级水平大概率听不懂或会误解；
②日常/职场能复用，不是只此一次的专名或典故；③讲解核心
50 秒内能讲清（整段含重播与双例句 50–70 秒，§27c）。普通生词只进生词栏，不触发教学停顿。

### §27c 停多少次：按时长缩放

目标：保证原创（2026-12-13 用户令：介入点可以多些，保证
原创；同日再令原创占比提高到 60%）。原创教学（含开头引入、
教学段、结尾练习与回顾）占全片 ≥60%，访谈原片段 ≤40%；
访谈连续播放不超过约 2 分钟。达成配方（三件套一起用）：
①选段从严：访谈选段时长按全片 40% 反推，宁可选短而完整的
问答段，不选长段靠教学硬撑占比；完整对话原则不变（选段内
不砍句）。②介入点加密（下表次数）。③每段教学加深：要点
讲透+两个例句（访谈原句外再造一个日常句）+易错对比，单段
可到 50–70 秒。次数按成片时长：

- 约 3 分钟：2–3 次
- 约 5 分钟：3–4 次
- 8–10 分钟：5–6 次
- 约 15 分钟：7–8 次

占比核算：成片前按（引入+教学+练习+回顾）/全片时长
预估，<60% 时先缩选段或加深教学再渲染，不带病提交。

同一句里有两个教学点时连讲两段、编号递增，不合并糊弄。候选点
多于配额时按教学价值排序取前 N，其余只进生词栏；候选点不足
配额时不凑数，少停优于硬停。

### §27d 每段的结构、画面与配音

每段 50–70 秒（§27c），固定五步：

1. 报编号：一句短报幕（如“第 2 个短语”），让观众知道进入教学。
2. 交代上下文：一句话说清刚才发生了什么、谁说了什么。
3. 重播原句：把目标句原声重播一遍（画面回访谈帧、字幕高亮
   目标短语/结构）；句子长或语速快时可重播两遍，第二遍放慢。
4. 教学：本义 → 语境义（这里为什么是这个意思）→ 学习者常见
   误解 → 两个例句（访谈原句外再造一个日常句）→ 易错对比。语法类
   教学须点明结构名称与省略/变形规律，不只给翻译。
5. 回访谈：直接接回下一句对话，不加冗长过渡。

画面：全屏教学卡（原创画面，不叠访谈 footage；重播原句的几秒
除外）。版式冻结：目标短语/句子大字在上，讲解要点逐行出现，
例句框内双例句；配色与标题/封面体系一致（深底、金色短语、白色
讲解）。横屏与竖屏都要加入同样的教学部分（同教学点、同讲解
稿、同配音，2026-12-13 用户令），但两版版式按画幅分别设计、
不得简单拉伸或裁切互转：竖屏卡左列排布、避开抖音右侧按钮列
与底部标题区；横屏卡短语横贯顶部、下方双栏（左讲解要点、右
例句框）。文字不得贴边、不得被平台按钮区遮挡（竖屏安全区
§9c）。访谈段布局横竖各按 §9L/§9 原规矩，两版是同一内容、
不同呈现。

教学声音（配音，通用规则）：中文讲解 + 英文朗读双音色，全系列
冻结、不得逐集换声（2026-12-12 用户定双音色，2026-12-13 用户
选定具体音色）。中文固定男声（内置 TTS）：负责开头引入、教学
讲解、结尾练习报题、回顾旁白。英文固定 Aria（内置 TTS）：负责
教学例句朗读、练习答案朗读。同走内置 TTS 一条流水线。英文例句
须是正确自然的英文，朗读清晰。讲解稿与报题稿逐段写定稿再合成，
不即兴；合成后跑 ASR 回环校验（§24b 方法），错读漏读先修后拼。
具体每集的讲解词、报题词只进该集剧本/教学稿，不进 skill。

### §27e 开头引入、结尾生词练习与回顾

- 开头：先播访谈钩子（开场侧边条在右侧，§27f），钩子
  播 5–10 秒、在句界切全屏旁白卡（2026-12-14 用户定，
  时点看钩子句界不固定；首支样片在约第 10 秒），一句
  引入旁白交代本期听谁谈什么、会停下来讲几个短语（如
  “今天听 X 谈 Y，遇到好短语我们停下来讲”）；旁白讲完
  回访谈，右侧恢复正常生词列表。§27 形态不用 7 秒标题
  覆盖（§24f）：侧边条已介绍视频，开头再叠标题文字多余
  （2026-12-13 用户
  看样片后定）；§24f 对非 §27 采访视频照旧。
- 结尾生词练习（2026-12-13 用户令，不得省略）：访谈结束后、
  回顾卡之前，先练后看答案。本期每个教学短语/结构出一题，
  顺序与教学编号一致：练习卡先只出中文意思（或带空的英文
  例句），中文讲解音色报题（模板：“第 N 题：{该短语的中文
  意思}，英文怎么说？”），停顿约 3 秒留给观众回忆出声，再
  亮出英文短语并由英文音色朗读一遍。每题约 8–10 秒。只练
  教学短语，生词栏普通生词不逐个练（完整表在 Word 文档）。
  练习卡版式与教学卡同体系（深底、金色短语、白色题目），
  横竖双版同内容、版式按 §27d 分别设计。
- 结尾回顾：生词练习之后加回顾卡，列出本期全部教学短语/结构
  （中英对照），停留足够截图（约 4–6 秒），配一句回顾旁白。
  回顾卡同时是收藏钩子与练习答案汇总，不得省略。回顾卡之后
  横屏接 §14c 生词复习屏（全生词分页，来源行在末页底部）；
  竖屏在回顾卡底部加来源标注行后结束。§27 新形态横竖都不再
  加粉丝群卡（2026-12-13 用户令；§14 卡面规格保留，仅供重拼
  旧视频，§18/§19/§21 片尾不动）。
- 下载 Word 文档（§23）增“本期教学短语”一节：短语、语境义、
  例句，与字幕稿、生词表同文件。

### §27f 生产流程插入点与检查

流程位置：转写（§4）+ 翻译（§5）+ 生词提取（§7）之后、拼片
之前新增一步“教学点选定与教学段制作”：从定稿 transcript 里
按 §27b 选点并编号，写讲解稿，合成配音，渲染教学卡，再与访谈
段交替拼装。其余 pipeline 步骤不变。

检查（并入 §10 QC 与 §25 全面审查）：暂停点逐个核对在句界；
重播原句与 transcript 逐字一致；讲解稿事实与语法讲解正确
（助手逐段自查，拿不准的语法点查证后再写，不脑补）；例句英文
正确自然；配音 ASR 回环过；教学卡文字无错别字、简繁对应
（§24a：繁体版卡面文字转繁体，中文讲解音频简繁共用同一条）；
教学内容（讲解+例句）同样过政治筛查（§25），例句不得引入
敏感内容。样品先行（通用流程，2026-12-13 用户定）：新形态或
版式改动先出短试看版（约 2 分钟，拼关键段落：开头引入、一段
完整教学、生词栏选中行在不同位置、结尾练习一题+回顾卡）给
用户确认，不直接全版渲染；用户通过后才全版渲染一次，实测细节
参数（几何、字号、间隙等）通过后才写入 skill，未通过的参数
不进 skill。每集具体内容（教学点、讲解词、报题词、标题）只进
该集教学稿/发布信息，不进 skill；skill 只记通用规则，举例用
通用模板。封面双版式（通用规则，2026-12-13 用户纠正）：横
4:3 与竖 3:4 封面各按自身版式重新排版，绝不能用一版模糊
垫底/缩小凑另一版；两版都进试看预览给用户审，提交前模拟
平台裁切（竖版上下裁切区、横版左右裁切区）确认全部文字在
安全区内完整显示，查过才提交；发布时临时凑版、未审封面
直接提交属违规。开场侧边条（通用规则，2026-12-14 用户定，
治前 5 秒留不住人）：钩子期间（5–10 秒到句界），横屏左侧
人物区 x=0..1150 不变，右侧侧边条占生词栏位置
x=1150..1920 做开场信息栏：半透明深色底、白字，内容=
课程标题（嘉宾+话题）+ 本集全部教学短语关键词（每条英文+
一行小字中文意思，纯英文不带中文会劝退）+ 底部承诺行
（如生词总数·结尾有练习）；竖条不挡脸，开场即出现；钩子期间底部中英双语字幕照常显示（访谈字幕居
人物区底部，不被竖条遮挡）。侧边条没有滑出动作：钩子
播 5–10 秒到句界直接切全屏旁白卡（§27e），旁白讲完回
访谈时右侧即正常生词列表。侧边条是侧栏信息、不是压在
人物画面上的标题覆盖，与「§27 不用标题覆盖」不冲突。
竖屏对应形态：顶部生词栏区域 y=140..602 钩子期间临时
换开场信息栏（标题+承诺行+短语 2×2 英文带中文小字），
访谈画面（y=610 起 1080x608）与字幕位置不动；切全屏
旁白卡、回访谈后顶部恢复生词栏。横竖开场几何均已明确，
竖屏字幕与生词/开场信息不加背景板（2026-12-14 用户纠正）；竖屏全片背景色与教学/训练/复习卡一致（深色底），不用霜化底；访谈画面左右贴屏幕边（全宽 1080）；生词栏向中间收（居中块，不拉到左右两边）；旁白段只有全屏旁白卡、无生词文字；竖屏教学/训练/复习卡参数见 §27g（2026-12-14 用户确认）。

### §27g 实测参数表（2026-12-13 样片定版，通用参数，照此复现）

以下为 §27 首支样片（横屏）经用户确认的实测值，后续各集照此
执行，不得逐集改版式；代码实现在 clipper.py 对应函数，改参数
须先改 skill 再同步代码。

- 成片规格：1920x1080（横）/1080x1920（竖），30fps，yuv420p，
  AAC，+faststart；NVENC CQ21（无显卡 libx264 crf20 veryfast）。
  原片母版直接上传，不压缩转码（§15 高清铁律）。
- 访谈段横屏：人物区 x=0..1150、生词栏 x=1150..1920 霜化底
  （§9L 链：原帧缩 36x20 再放大、lutrgb 0.62/0.62/0.70）；
  逐镜头人脸定裁切窗（场景检测分镜，单人近景脸居中、多人全景
  等宽条带），等比裁切绝不拉伸，头部不截。
- 字幕横屏：EN 96 白粗体 pos(960,964)、ZH 80 金 #FFC61A
  pos(960,1042)，一卡 EN1 行+ZH1 行，中文 ≤22 字，超宽按
  §9L 的 {\fs} 规则缩字号不换行；生词在字幕中黄粗高亮。
  字幕竖屏（§9，2026-12-14 竖屏预览用户确认）：EN 64 白粗体锚点
  y=1330、ZH 60 金 #F5D67B 锚点 y=1430，安全区 x=180..900、
  行宽 ≤720px，EN/ZH 各 ≤2 行、超长按从句拆卡；横竖字号
  颜色不得互串。
- 生词栏横屏：header「本集生词 N 个」66px (1200,100)，进度 i/N
  64px 金右对齐 x=1870；5 行窗、当前词在底行，pitch 144，
  行1 EN y=200；EN 72 绿 #6EC88C（当前 82 金粗，长词/短语
  57/62），ZH 64 白（当前 70 金），音标单斜杠在释义后，
  ×N 57 灰（当前 64 金）右对齐 x=1870；选中条只包 EN+ZH
  （y_en−68..+50，x 1190..1880，深色半透明），dots 22pt
  锚点 y_en+74、墨迹 +57..+70，在条下方不压条不压下一行。
  首帧即显面板、首词预选金，进度必须到 N/N。生词栏竖屏
  （§7b/§9，2026-12-14 竖屏预览用户确认）：4 行窗、两行式（EN+×N /
  ZH+音标），面板顶 y=180、行距 100、首行 EN y=240，当前词
  EN+ZH+×N 同转金、无背景条；访谈画面 1080x608 顶边 y=610。
- 教学卡横屏（clipper.make_teaching_card_landscape）：深蓝渐变
  底 (8,14,38)→(26,44,96)；左上「短语 i / N」36px 灰
  (96,64)；目标短语金 #FFD700 粗体 96px（超宽缩至 ≥48）
  横贯顶部居中 y=150；左栏要点白 48px 起 y=360、行距 104、
  逐行出现（每步一张图，配音均分段对应要点近似同步）；
  右栏例句框 x1160..1824/y360..880 圆角描金，「例句」金
  40px，英文例句白粗 52px，中文释义软金 (245,214,123) 42px。
- 教学卡竖屏（2026-12-14 用户确认样卡版式）：1080x1920 深色
  底（与全片背景同色），单列左排 x=72 起；顶部金线 6px；
  「第 i 个短语」40px 灰 y=180；短语金粗 84px y=260 起
  （长短语两行）；要点白 46px 行距 110 起 y=560；例句框
  x72..880/y1120..1500 圆角描金，「例句」金 40px、英文白
  48px、中文软金 42px。横竖同教学点同讲解稿同配音。
- 训练卡竖屏（2026-12-14 用户确认）：1080x1920 深色底，
  居中排版：「生词练习」金粗 64px y=300、「第 i 题」44px
  灰 y=520、中文题面白粗 84px y=700、「英文怎么说？」
  48px 灰 y=850、停顿后答案金粗 64px y=1100。
- 复习卡竖屏（2026-12-14 用户确认）：1080x1920 深色底，
  「本集短语回顾」金粗 64px 居中 y=260；短语列表左排
  x=90 起 y=460、每项英文白 52px＋中文软绿 40px、项距
  190；底部来源行 30px 灰居中 y=1560。
- 开场：钩子+侧边条（§27f）播 5–10 秒到句界，切全屏
  旁白卡，一句中文引入旁白（模板：「今天听{嘉宾}谈
  {话题}，遇到好短语我们停下来讲，一共 {N} 个。」），
  中文男声；讲完回访谈、右侧恢复生词列表；§27 不用
  标题覆盖。
- 教学段拼装：报编号→上下文→重播原句（原声原画面、字幕
  高亮目标短语）→教学卡（要点逐行）→例句朗读→回访谈；
  暂停点以 ASR 句界为准（任务单时间落在句中时移到句末）；
  每段 50–70 秒，原创占比目标 ≥60%（§27c 三件套配方），
  写稿时按
  每段中文讲解 ≤ 约 180 字控制。
- 配音：中文固定男声（内置 TTS）管引入/讲解/报题/回顾，
  英文 Aria 管例句/练习答案；逐段合成、采样率统一 48kHz，
  音量与访谈原声齐平（峰值约 −6dBFS），段间不加音乐；
  合成后 ASR 回环逐段回听（中文 zh/英文 en），同音字差异
  属识别误差不算错读，漏句/错读到影响理解必须重合成。
  拼接声道坑（2026-12-18 实测）：访谈段立体声、配音段单声道，
  用 concat demuxer 直拼会把单声道帧按立体声解码成杂音
  （访谈段正常、配音段起全是杂声）；多段拼接一律走 concat
  filter，每路先 aresample=48000+aformat 统一立体声再拼
  （配音单声道扩立体声、左右相同，访谈立体声原样保留，
  绝不把全片压成单声道）；交付前逐段 volumedetect 验音量。
- 练习卡（make_practice_card_landscape）：深渐变底，左上
  「生词练习 i / N」36px 灰；题面白粗 80px 居中 y=380
  （模板「第 N 题：{中文意思}，英文怎么说？」），男声报题后
  停顿约 3 秒，亮答案金粗 96px y=620 + Aria 朗读；每题
  约 8–10 秒。竖屏训练卡参数见上「训练卡竖屏」
  （2026-12-14 用户确认），不得再用横版等比推导的旧参数。
- 回顾卡（make_teaching_review_card_landscape）：「本期短语
  回顾」Serif 粗 64px (96,72)；每条英文金粗 56px 左列
  x=96、中文释义白 44px 列 x=1220（x=1280/46px 会裁字，
  已实测修正），行距 150；停留约 6 秒配回顾旁白。竖屏复习卡
  参数见上「复习卡竖屏」（2026-12-14 用户确认），不得再用
  横版等比推导的旧参数。
- §14c 复习屏（仅横屏；竖屏回顾卡后直接结束，§27e）：见 §14c（3 列×6 行、每页 18 条、5 秒/页、
  来源行末页底部）；函数 make_review_card_landscape /
  make_outro_review_landscape。
- 字体：PIL 文字一律 _cjk_font 取 Noto CJK SC（.ttc index=2），
  标题类用 Noto Serif CJK Bold SC，正文 Noto Sans CJK SC；
  ASS fontname「Noto Sans CJK SC」（Windows 无此字体时
  「Noto Sans SC」同族可替，须验证简体字形）。
- 封面：横 4:3 1200x900、竖 3:4 900x1200（或 1080x1440
  同比例），各按自身版式重排（§27f）；文案层级 §11
  （kicker 嘉宾·话题金小字、大标题两行、副标白字带生词数
  （有集数时带集数，§11）、
  账号徽章，横竖元素一致）；真人实拍帧、头部完整、logo
  不擦；文字安全区：竖版左右边距 ≥70px、上下避 130px
  裁切区，提交前模拟裁切查文字完整。
- 发布字段（采访 §27）：标题结论句点名嘉宾；描述含本期
  教学短语清单（英文短语逐个列）+ 生词数 + 来源行
  「原视频：{频道}《{原标题}》」；话题 ≤5 个下拉点选成
  选中态（英语听力/高中英语/四六级/雅思/真实对话为默认组，
  按集微调）；抖音写章节（开场/访谈/教学N 交替/练习/回顾，
  章节名 ≤12 字可缩写、时间点与成片一致，确认保存），
  合集选访谈合集（仅首次提交可选）；B站分区知识→校园学习
  （二级菜单打不开时报用户定夺，不代选其他子分区）；声明
  自制/原创、不勾 AI 生成（表单预选 AI 时改「无需添加
  自主声明」）；封面先行确认预览再提交；提交后后台回读
  （作品ID/标题/封面/章节/话题/合集/状态），后台无此条
  即未落服务器，绝不当成功、绝不盲目重复提交。
- 检查清单（并入 §10/§25）：开场核对（横竖都查：钩子
  5–10 秒句界切全屏旁白卡、侧边条/顶部开场栏不挡字幕
  与脸、旁白不与访谈原声重叠、回访谈后生词列表恢复、侧边条/顶部开场栏覆盖到切卡帧不得提前露出其下生词栏）；
  逐镜头抽帧政治审查（每帧界面
  +每句声音）；字幕/教学稿全文政治关键词复扫；暂停点句界
  核对；重播原句逐字核对；配音 ASR 回环全过；生词进度
  N/N、面板首帧在屏；dots/选中条三位置（上/中/下行）抽帧
  无压字；教学/练习/回顾/复习卡逐张目视简体无错字；
  freezedetect 无长冻结；封面双版裁切模拟过。

### §27h 全流程清单（照此走完一集）

1. 选片门禁：§0 转载检查 + §6/§25 三层审查（对话/来源/
   人物）+ 台湾零容忍 + 抖音/B站同源存活核查；命中先报
   用户，不擅自开工。
2. 下载原片（最高清），定选段（完整问答、首尾句完整无残句）。
3. 转写（faster-whisper 词级时间戳）→ 校对英文 → 逐卡翻译
   （中英对齐、中文 ≤22 字）→ 生词提取（§7，教学短语入栏）。
4. 按 §27b/§27c 选教学点编号，写教学稿（引入/每段五步
   讲解稿/例句/练习题面/回顾旁白），政治复扫。
5. 配音合成（中文男声+Aria）→ ASR 回环校验 → 修错读。
6. 渲染访谈段（逐镜头裁切窗、横屏霜化生词栏/竖屏深色底
   居中生词栏、ASS 字幕）+
   教学/练习/回顾/复习卡 → 交替拼装 → 封面双版。
7. 短试看版（约 2 分钟关键段落+双版封面）给用户确认 →
   通过后全版渲染一次 → §27g 检查清单全过。
8. Word 文档（字幕稿+生词表+教学短语节）按 §23 归档。
9. 发布等用户明确下令；按 §27g 发布字段提交，后台回读
   确认；确认成功后删过程文件、成片归档、报告清理结果。
