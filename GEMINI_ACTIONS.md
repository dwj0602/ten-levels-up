# GitHub Actions + Gemini Pipeline (Maintenance Guide for Claude)

This repo can build, visually inspect, and publish Biscuit episodes automatically on GitHub Actions using the free Google Gemini API — zero Claude tokens spent on routine renders.

## How it works
1. **Trigger & Step 0 guard (`.github/workflows/build-video.yml`)**
   - Runs daily at `21:13 UTC` (4:13 PM EST / 5:13 PM EDT), plus manual `workflow_dispatch` with `dry_run`, `force`, `slug`, and `gemini_model` inputs.
   - Runs `python3 dogs/build_episode.py --check-only` **before** installing Python/ffmpeg/Kokoro. On days when `episodes.json` is `QUEUED` or `WAITING`, the job exits in ~5 seconds with zero Gemini calls.
2. **Gemini Client (`engine/gemini_client.py`)**
   - Zero extra pip dependencies (stdlib `urllib.request`).
   - Uses `GEMINI_API_KEY` from Actions Repository Secrets (`${{ secrets.GEMINI_API_KEY }}`). Never prints or logs the key.
   - Default model: `gemini-3.5-flash-lite` (overridable via `GEMINI_MODEL`), with automatic fallback to `gemini-flash-lite-latest` and retry backoff on 429/5xx.
3. **Automated Builder (`dogs/build_episode.py`)**
   - Picks the next `"status": "todo"` story in `dogs/stories.json` (and asks Gemini for 8 fresh ideas if fewer than 4 remain).
   - Generates `script.json` and `meta.json` following `dogs/RUNBOOK.md` + tightened hook/pacing rules, validates schema/safety in Python (up to 3 automatic retries).
   - Runs `dogs/audio.py`, renders 5 pre-render stills, renders all 10 Shorts (`dogs/render.py`), and assembles `final.mp4` + `thumbnail.jpg` (`dogs/longvideo.py`, including the 95 MB 2-pass re-encode guard for GitHub's 100 MB limit).
   - **Visual QA Gates (Gemini Vision — never skipped):**
     1. Pre-render stills (5 stills across segments)
     2. Contact sheets covering all 10 Shorts (4 frames each)
     3. 6-frame deep check of 3 Shorts (`s01`, `s04`, `s08`)
     4. Final 8 frames of `final.mp4` (panels + endcard)
     5. `thumbnail.jpg` (with up to 1 automatic `thumbnail_words` retry if QA flags text/layout)
   - Saves `build/qa_report.json` and all QA frames under `build/qa/` and uploads them as a 14-day GitHub Actions artifact (`visual-qa-<run_id>`).
   - If any QA gate or technical check fails, the run exits non-zero and **refuses to publish**.
4. **Publish & Make.com compatibility (`dogs/publish.py`)**
   - Force-pushes the exact orphan `media` branch layout Make.com expects (`episode.mp4`, `thumbnail.jpg`, `episode.json`, `short1..10.mp4`, `social.json`), checks every file is under 99 MB, updates `episodes.json` and `dogs/stories.json`, and commits to `main`.
   - In `--dry-run` mode, skips pushing to `media` and skips committing to `main`.

## Notes for Claude (long-term maintenance)
- **Avoid double-builds:** Once this workflow is merged on `main`, pause the old Claude scheduled task (`Ten Levels Up video`) so only GitHub Actions builds routine episodes. Step 0 does NOT prevent a double build: the Claude task and this workflow start at the same time, both see BUILD, and both would publish. Pause the Claude task before merging.
- **Manual dry-run test:** Go to **Actions -> Build & Publish Biscuit Video (Gemini) -> Run workflow** with `dry_run: true` and `force: true`, then inspect the uploaded `visual-qa-*` artifact.
- **Creative/code edits:** All visual rendering (`dogs/puppy.py`, `dogs/scenes.py`, `dogs/render.py`, `dogs/longvideo.py`) and prompts (`dogs/build_episode.py`) live in plain Python for easy Claude edits.

## Dec 20, 2026 fixes
- Step 0 no longer imports Pillow, so `--check-only` runs on the bare runner before `setup.sh` (every scheduled run crashed on `ModuleNotFoundError: PIL` before this).
- Gemini Vision gets ~1024px JPEG (quality 75) inspection copies (`gemini_client.inspection_copy`, saved in `build/qa/` and uploaded with the artifact). Claude builds use `python3 engine/qa_copies.py IMAGE...` for the same copies.
- A failed build or failed visual QA opens a GitHub Issue titled `[auto-build] ...` (or comments on the open one) instead of publishing.
- `publish.py`: the token push URL used `rstrip('.git')`, which cut the repo name for inside-out and what-happens-when-you-quit; now `removesuffix('.git')`.
- Captions: `captions.srt` is already on the `media` branch. Make's YouTube app has no captions module; uploading it automatically needs either Make's "Make an API Call" module calling `captions.insert` (needs the `youtube.force-ssl` scope, unverified on the current connection) or a YouTube OAuth refresh token as an Actions secret. Neither is set up; until then upload it in Studio > Subtitles.
