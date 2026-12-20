# Biscuit episode runbook

You are making the next episode of the Biscuit channel: a golden retriever puppy (drawn in code, `dogs/puppy.py`)
who talks to his mom. Mom is never on screen; she is the person holding the phone. Nobody reviews the episode before
it goes public, so the quality bar is yours. If you can't reach it, do not publish: say what went wrong.

One episode = 10 segments. Each segment is a complete YouTube Short (13-35 s). The full video plays the 10 segments
back to back with a quick "PART N" card between them, laid out like a stream (`dogs/longvideo.py`). Reference
episode: `dogs/episodes/ep08-first-christmas/`. Budget: about 1-2 hours; rendering takes about 10 minutes on 4 CPUs.

## 1. Setup
```bash
bash setup.sh   # must end with SETUP OK. If skia fails on libEGL, run: sudo apt-get install -y libegl1
```

## 2. Pick the story
Take the first entry in `dogs/stories.json` with `"status": "todo"`. If fewer than 4 are left, add 8 new ones in the
same shape first. Prefer something timely this week (a holiday, the season, a big shared moment like the first snow or
back to school): spend 2-3 WebSearches on what is happening now, and move a timely story to the front.
Episode number = last episode in `episodes.json` + 1. Folder: `dogs/episodes/epNN-<slug>/`.

## 3. Write `script.json` (copy the shape of ep08's)
Content rules (YouTube's monetization rules depend on these):
- **A series, not a template.** Same cast and house every time, but every segment in an episode is a different
  situation with a different outcome. Never repeat a punchline or a situation from an earlier episode (read the
  earlier scripts' segment names first).
- **"I love you, Mom" at most once per episode**, and only where it lands (usually the last segment).
- **No distress bait.** Biscuit can be sad or nervous for a beat; never hurt, in danger, sick, lost or rescued.
- Family friendly, kind, no real people, brands or products by name. No medical or feeding advice (no chocolate,
  grapes or other foods that are bad for dogs shown as eaten).

Writing rules:
- Every segment works alone:
  - **First 5-10 seconds (line 1):** open immediately on the hook/stakes a stranger understands with no context ("Mom. Why is there a tree in the house?"), skipping any slow setup.
  - **Pacing:** add a visual or audio change every 15-20 seconds (every 2-3 lines: `zoom`, `tilt`, `look`, `bounce`, `ears`, `tail`, `prop`, or `sfx`) to hold retention.
  - **Structure & bridge to long-form:** a small problem by line 3, a turn, and a last line that pays off or ends on a playful cliffhanger/tease pointing viewers to the full episode (Related video). 6-10 lines.
- One through-line across the 10 segments (a day, a goal, a holiday), so the full video is a story.
- Biscuit's voice: a 4-month-old who takes everything literally, sure of himself, sweet. Short lines (under 12
  words). Mom: warm, amused, short.
- `short_title`: what a person would search or click, first person from the owner's side ("My Puppy Saw Snow for
  the First Time"), under 60 characters.
- Line options: `who` (biscuit, mom or sfx), `text`, `tilt` (degrees), `look` (camera, up, side, nose, down),
  `ears` (up, down), `tail` ("wag"), `zoom` (1.0-1.35, use it on payoffs), `bounce`, `prop`, `wide`, `sleepy`
  (0-1), `howl`, `crumbs`, `snowflake`, `whisper`, `music` ("jingle"); sfx lines: `sfx` (crash, crunch, squeak) and
  `dur`. Scenes: living, night, morning, kitchen, snow. Props: see PROPS in `dogs/render.py`. A new prop or room is
  a small function in `dogs/scenes.py` plus a line in PROPS; draw it with care and check it in a still.

Also write `meta.json` (title under 60 characters, front-loaded with "Talking Puppy" or the event; 2-3 sentence
description; comment_prompt; tags; hashtags), like ep08's.

## 4. Build
```bash
E=dogs/episodes/epNN-slug
python3 dogs/audio.py $E                     # voices + music; prints each segment's length and TOTAL
python3 dogs/render.py $E --still s01:2 s03:8 s05:10 s07:6 s10:12   # then Read every still in $E/build/stills
python3 dogs/render.py $E --jobs 4           # every line must end rc=0
python3 dogs/longvideo.py $E                 # final.mp4, thumbnail.jpg, chapters.json
```
Look hard at the stills and at 6 frames of 3 Shorts (`ffmpeg -ss T -i $E/build/short_s04.mp4 -frames:v 1 x.jpg`):
props where they belong, captions readable and not overlapping, nothing cut off at the frame edge, the right room.
To save usage (Dec 20, 2026), read ~1024px JPEG q75 inspection copies instead of full-size images: run
`python3 engine/qa_copies.py $E/build/stills/*.jpg x.jpg $E/build/thumbnail.jpg` and read the copies it prints
(`$E/build/qa/`). Every check above still happens. Read `build/thumbnail.jpg` (its copy); change its words in `dogs/longvideo.py` thumbnail() to fit this episode (2-3 words that
add to the title).

## 5. Publish
```bash
python3 dogs/publish.py $E --publish-at auto
```
It schedules the next 3 PM slot (every other day) and spreads the 10 Shorts over the two days after it. It must end
with `PUBLISHED`. Then commit the episode folder (script.json, meta.json), `episodes.json` and `dogs/stories.json`
(mark the story done) to `main`.

## 6. Final message
Episode number, title, when it goes public, runtime, and anything you were not happy with.

## Automated builds (GitHub Actions + Gemini)
Routine builds can run automatically via `.github/workflows/build-video.yml` and `dogs/build_episode.py` using Google Gemini (`GEMINI_API_KEY` secret) for scriptwriting and all visual QA checks. See `GEMINI_ACTIONS.md` for maintenance details.

Gemini Vision looks at the same 1024px q75 inspection copies (`build/qa/`, kept as a workflow artifact). If any check
fails, the workflow stops without publishing and opens a GitHub Issue (title starts `[auto-build]`) for Claude or Daniel.
