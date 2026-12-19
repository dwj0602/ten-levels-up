> **Retired Dec 19, 2026.** The channel is now Biscuit, the talking puppy. Do not follow this file: run the check in CLAUDE.md, then follow dogs/RUNBOOK.md.

# Episode runbook

You are making the next episode of **Ten Levels Up**, a faceless YouTube channel ("You Live Every Level of Being a ___").
Nobody reviews the video before it goes public, so the quality bar is yours. Work through every step in order.
If you cannot reach the bar, **do not publish**: end with a clear message saying what went wrong.

How the video reaches YouTube: `engine/publish.py` force-pushes `episode.mp4`, `thumbnail.jpg` and `episode.json`
to the `media` branch. A Make.com scenario polls `media/episode.json` daily; when the episode number is new it uploads
the video to the Ten Levels Up channel, scheduled to go public at `publish_at`: one episode every other day at
3:00 PM New York time since Dec 13, 2026 (Dec 14, 16, 18 ..., shared with What Happens When You Quit; What If It Was
You and Inside Out post on the days in between; see `engine/schedule.py`). The Shorts are spread evenly from 8 AM to
9 PM over the two days until the next episode, so the channel posts Shorts every day. This task runs every night;
step 0 makes it a no-op while the last episode is still queued, so it builds on the evening an episode goes public.

Budget: about 2-4 hours. Rendering alone takes 20-45 minutes on 2 CPUs.

## 0. Should this run do anything?

```bash
cd ten-levels-up   # wherever the repo is cloned
python3 -c "import json;e=json.load(open('episodes.json'));print(max(e,key=lambda x:x['publish_at']) if e else 'no episodes yet')"
```
If the latest `publish_at` in `episodes.json` is in the future (the next episode is already queued), **stop now**
and reply "Episode N is already queued for <date>; nothing to do." Make sure your clone is current first
(`git fetch --depth=1 origin main && git reset --hard origin/main` only if the clone is fresh and clean).
Use the latest date, not the last entry: entries can be out of order after a same-day post (Dec 13, 2026), and the
build task runs on consecutive nights, so the last entry alone can trigger a second build while one is still queued.

## 1. Setup

```bash
bash setup.sh          # packages, Kokoro model (~350 MB), fonts. Must end with SETUP OK.
```

## 2. Pick the topic

The first entry in `topics.json` with `"status": "todo"` is this episode. The next `todo` after it is the topic the
outro teases ("NEXT TIME: EVERY LEVEL OF A ___"). If fewer than 5 `todo` topics remain, append 10 new ones in the same
format first (clear 10-step progression from childhood to the extreme top of the field, drawable with simple vector
shapes, family friendly, no real people, brands, teams or franchises).

Episode number = last episode in `episodes.json` + 1. Folder: `episodes/epNN-<slug>/` (NN two digits).

**Timely topics first.** Before taking the first `todo`, spend 3-5 WebSearches on what people are watching and
searching this week (news, viral stories, new films or shows, anniversaries, seasons) that touches any `todo` topic
or a new topic that fits this channel's format and rules. If one is clearly timely, move it to the front (or add it)
and write one line in its `"why"` field saying why now. Otherwise keep the order. Never pick a topic only because it
is trending if it breaks the content rules.

**Pick subjects people already search for (added Dec 18, 2026; Shorts views showed it).** The topic is a real,
named thing, event or habit with search demand this month: check with 2-3 WebSearches that people are talking about it
now. An invented scenario is fine only when it is tied to a real, named subject in the title and in line 1 of each
chapter. The content rules above still win.
For this channel: a job or role people dream about or fear (astronaut, NFL quarterback, Navy SEAL, surgeon, F1
driver). No conspiracy or political topics: after the Dec 13 political episode, Shorts views fell to 0-5.

## 3. Research (WebSearch, 10-20 searches)

Find 15-25 real, checkable facts across the 10 levels: numbers (depths, speeds, costs, odds, temperatures, record
holders' achievements without naming living private people), training steps, what a day actually looks like.
Prefer official and primary sources (agencies, universities, governing bodies, manufacturers, major newspapers).
Keep every URL you use: they go in the description. If a number can't be confirmed by a good source, say it
without the number. Never invent a statistic.

## 4. Write `script.json`

Copy the shape of `episodes/ep01-astronaut/script.json`:

```json
{"episode": 2, "slug": "deep-sea-diver", "topic": "Deep-Sea Diver", "title": "You Live Every Level of Being a Deep-Sea Diver",
 "next_topic": "Billionaire", "highlight": ["Ever"], "voice": "af_heart", "speed": 1.05,
 "thumb": {"left": ["level1_scene_id", 6.0], "right": ["level10_scene_id", 8.0], "word": "DEEP-SEA DIVER"},
 "scenes": [
  {"id": "open", "level": 0, "name": "Cold open", "fact": null, "fact_at": null, "lines": [["...", "..."]]},
  {"id": "pool", "level": 1, "name": "The Pool Kid", "fact": "Short fact under 60 characters", "fact_at": 5, "lines": [...]},
  ... levels 2-10 ...,
  {"id": "close", "level": 11, "name": "Close", "fact": null, "fact_at": null, "lines": [...]}
 ]}
```

**Hook rules (the first 30 seconds decide whether YouTube shows the video to more people):**
- Line 1 is a concrete, high-stakes image or a surprising real number, spoken within the first 3 seconds. No
  greeting, no channel name, no "in this video".
- By line 3 the viewer knows what they will get by the end (an open question the video answers).
- Keep cold-open lines under 12 words; no line in the first 30 seconds explains background.
- Pay off the opening question in the last chapter, so the hook is honest.

Writing rules (these made Episode 1 work):
- Second person, present tense: "You're nine." Short punchy sentences. One idea per line.
- Cold open: 6-8 lines that drop the viewer into the Level 10 moment, then flash back, ending with
  "This is your life, at every level of being a ___."
- Each level: 8-11 lines, about 30-40 seconds. Show the jump in stakes, one surprising real fact, one sensory detail,
  a small story beat. Levels should feel like a staircase: harder, rarer, more extreme.
- Close (level 11): 3 lines: which level would you stop at, comment your level, and the next-topic tease.
- Line = `["what the voice says", "caption"]`. In the voice text spell numbers out ("three hundred and seventy");
  in the caption use digits ("370", "$40"). Captions are auto-split into chunks; keep lines under ~20 words.
- `fact`: a short card shown in the top-right, at line index `fact_at` (0-based). Use it on 4-6 levels, only where
  the shot itself does not already show that number. Under 60 characters.
- `highlight`: extra caption words to show in yellow (numbers are automatic).
- Total runtime target 6-8 minutes. Family friendly. No gore, no real people, no brand names or logos.
- Avoid medical, legal or financial advice.

**Engagement rules (added Dec 7, 2026: Daniel asked for more engaging, more entertaining videos).**
Episode 1's hook and facts were strong. It lacked pull between levels and personality. Apply every rule:
- **End every level on a pull, never on a statistic.** The last line of levels 1-9 is a cliffhanger, a turn or a
  question the next level answers (Episode 1's best: "Then your phone lights up with a Houston number."). If a level
  ends on a number, add one more line.
- **Plant one open loop early and pay it off late.** In the cold open or Level 1, promise something specific the
  viewer only gets near the end ("At Level 10, there's a number nobody has ever reached."). It must be true, and the
  video must pay it off.
- **Re-hook at the halfway point.** One line around Level 5 or 6 says the best part is still coming and why ("Level 7
  is where most careers end. Yours doesn't."). Only if it is true.
- **Turn 1-2 surprising numbers into a guess.** Ask, pause on a short line, then reveal: "Guess how many applied." /
  "Higher." / "More than eight thousand." Use it on the most surprising number, not every number.
- **Never stack numbers.** No two lines in a row that each carry a statistic. Every big number gets a comparison or a
  gut reaction right after it ("Ten got in.").
- **Personality.** A dry, relatable joke or wry observation every 2-3 levels, from the viewer's point of view (Episode
  1's best: "doctors check parts of you that you didn't know had names", "close the laptop like it might bite").
  Never mean, never about real people or groups.
- **One choice moment.** In levels 6-9, put the viewer in a real dilemma ("Would you take the seat?"). The close's
  comment question refers back to it, so commenting is easy.
- **Vary the rhythm.** Mix 2-4 word punches with longer lines. At most one one-word line per level, saved for its
  hardest beat.
- **Cut anything that only explains.** A line that repeats what's on screen, hedges twice, or gives background nobody
  asked for goes. Never pad to reach the runtime; add a better real detail instead.
- **Every level must work as a Short** (the best 5 become Shorts, watched by people who never saw the episode; write
  every level so it could be one). Line 1
  of each level is a vivid image, a stake or a surprising number, under 10 words, that makes sense with no context:
  "You're nine." alone is not enough; "You're nine, and you've picked a job almost nobody gets." is. The level's last
  line also lands on its own, so the Short ends on a punch, not mid-thought.
- **Line 1 of every level names the subject in plain words** (added Dec 18, 2026), so a viewer who lands on its Short
  knows what the video is about within 2 seconds. Use the word a person would search for ("billionaire", "astronaut", "surgeon"), not a pronoun
  or a scene detail alone. Example: "You're eight, and you want to be a billionaire. Your lemonade stand is losing money." not "You're
  eight, and your lemonade stand is losing money." Before drawing scenes, count the levels whose line 1 contains the topic
  word; every one must pass.
- **Close:** the comment question names the choice moment or the levels ("Would you have taken the seat at Level 8,
  or stopped at 5?"), then the next-topic tease with one concrete hook ("Next time: a job where the air you breathe
  makes your voice squeak. Every level of a deep-sea diver."). Like every example here, check the fact first.
- **Voice speed 1.05** (1.0 until Dec 13, 2026) for a brisker, more energetic read. If the total falls under 5:30, add a real detail, not filler.

**Story rules (added Dec 13, 2026: Daniel asked for videos that tell a story and are entertaining, not just facts).**
These sit on top of the hook and engagement rules; the content rules above still win over every rule here.
- **One story, one main character: you.** Before writing lines, write the story in 3 sentences in your notes: what
  you want, what goes wrong or gets harder, how it ends. If you can't, the video is a list of facts; rethink it.
- **Shape:** the cold open drops the viewer into the most intense moment, then rewinds. Chapters climb: each one
  raises the stakes or adds a new problem. Around two thirds in comes a turn (a setback, a surprise, a hard choice).
  The last chapter is the climax and pays off the cold open.
- **Every chapter is a scene, not a topic.** Open on a specific moment (where you are, what is happening, what you
  want right now), put something at risk (time, money, safety, pride, a choice), let the facts happen to you inside
  that moment, and end on a turn or a punch. "The reactor splits uranium" is a topic; "Your first watch in the
  reactor room. One gauge flickers." is a scene that can then explain the reactor.
- **Every Short is a complete micro-story** (each chapter becomes a Short): hook in the first line, a problem by
  line 3, a turn in the middle, and a last line that pays off or leaves a sharp question. Read each chapter alone and
  ask: would a stranger watch to the end?
- **Recurring people and objects.** Give the story 1-2 recurring, fictional, ordinary characters or objects (a
  sister, a crewmate, a coach, an old controller) that come back and pay off at the end. Never real individuals.
- **Show the feeling, then the fact.** A sensory beat (cold air, shaking hands, a buzzing phone) before the number,
  then a reaction after it. Short quoted lines of dialogue are welcome ("Your coach just says: again.").
- **Narrator energy:** confident, conversational, contractions, present tense. Never "In this chapter", "Let's look
  at", "It's important to note".
- **Music is part of the story** (see step 9): punch lines of 3 words or fewer get the beat cut out under them, so
  save them for the moments that should hit hardest.
- **Ten Levels Up: one continuous life, not ten separate jobs.** Levels follow the same person, with people and
  objects that come back (the sister, the rival, the first coach, the old controller) and pay off at Level 10. Give
  one level in 4-8 a real setback (a loss, an injury, a rejection) so the climb has a low point before the top.

## 5. Voice

```bash
python3 engine/make_vo.py episodes/epNN-slug      # writes build/vo/*.wav and build/timeline.json, prints TOTAL
```
If the total is under 5:30 or over 8:30, adjust the script and run it again.


**Voice engine (added Dec 13, 2026).** `engine/make_vo.py` gets its audio from `engine/tts.py`. Kokoro (free, local) is the
default. Qwen TTS (paid API) is used only when `channel.json` has a `"tts"` block with `"engine": "qwen"` AND the build
environment has `DASHSCOPE_API_KEY` set. Never add or change the `"tts"` block yourself: Daniel switches it on after
hearing samples. If the make_vo.py output shows a line starting `!! VOICE`, the episode fell back to Kokoro: say so in
your end summary.

## 6. Draw the scenes: `scenes.py`

Start from `episodes/ep01-astronaut/scenes.py` (read it first; it is the reference). Structure:

```python
from engine import *
from scenekit import *

def scene_pool(C):            # C.L(i)=start of line i, C.E(i)=end, C.p(i,t)=progress 0..1, C.cut(i)=cut time, C.dur
    def A(c, t, st):          # t = time in scene, st = time since this shot started
        vgrad(c, ['#7fd3ff', '#2a8fd6'])
        person(c, 960, 820, 320, kid=True, pose=pose_walk(t))
    def B(c, t, st): ...
    shots = [(0, A), (C.cut(4), B)]           # cut on line starts
    return lambda c, t: run_shots(c, t, shots)

BUILDERS = dict(open=scene_open, pool=scene_pool, ..., close=scene_close)
```

Toolbox in `engine/engine.py`: `person()` (faceless gray character with a yellow wristband; options kid, suit,
helmet, back, flip, rot, body colour, backpack; poses `pose_walk(t)`, `pose_run(t)`, `POSE_FLOAT`, `POSE_SIT`,
`POSE_REACH`), `vgrad`, `vignette`, `starfield`/`twinkles`, `particles`, `glow_dot`, `cloud`, `draw_earth`,
`draw_moon`, `rrect`, `text`/`wrap`/`tw`, `P(color, a, stroke=, blur=, shader=)`, `lin`/`rad` gradients,
`stamp`, `clock_text`, easing `eout/ein/eio/back/ss/clamp/lerp`, `noise1`. In `scenekit.py`: `cam` (zoom),
`shake`, `pill` (label), `pop`. Space props (rockets, ISS, capsule, jet) exist; for a new topic draw new props as
small functions in your `scenes.py` (submarine, helmet, boat, building...) using paths, rects and gradients.

Every level scene needs at least 3 shots with motion (camera push, moving character, particles, counters), and
something new on screen every 4-6 seconds: a cut, a camera move, a counter, a label popping in. No static hold
longer than 6 seconds. Give the guess beats and the choice moment their own shot (big counter or two options on screen).
Visualise the numbers: counters ticking up, gauges, maps with dotted routes, size comparisons.
The outro (`close`) shows the 10 level cards, "COMMENT YOUR LEVEL", then "NEXT TIME / EVERY LEVEL OF A / <NEXT TOPIC>" and a SUBSCRIBE button
(copy and edit the ep01 close scene).

**Screen zones: never put drawn text or key action here**
- Captions: bottom band, y > 900, centre.
- HUD (levels 1-10, after 1.2 s): top-left, x < 530, y < 130.
- Fact card (only on the `fact_at` line): top-right, x > 1230, y < 300.
- Level title slam: centre of the screen during the first 1.5 s of each level scene.
- Keep everything else inside x 60-1860, y 60-880.

**Mistakes Episode 1 had to fix (check for them):** text overlapping captions or the HUD; labels covering
each other; vehicles moving backwards relative to where they face; objects at impossible scale or perspective
(a desk at floor level); glyphs that render as boxes (use plain ASCII or the 'sym' font for symbols);
huge shapes washing out to flat white; empty, static shots.

## 7. Look at your scenes before rendering

```bash
python3 engine/render.py episodes/epNN-slug --sheet      # 3 stills per scene -> build/sheets/sheet_*.jpg
```
Open **every** sheet with the Read tool and look hard: overlaps, unreadable text, wrong zones, broken drawings,
empty frames, things that don't make sense. Fix and re-run. For a single moment:
`--still scene_id:12.5`. Do at least two fix rounds; the second sheet set must be clean.

## 8. Render (background, ~20-45 min)

```bash
cd episodes/epNN-slug && nohup python3 ../../engine/render.py . --jobs 2 > build/render.log 2>&1 &
```
Poll with `sleep 570; tail -3 build/render.log` (every 9.5 minutes, to save usage) (shell calls time out after 10 minutes, so poll in steps). Every scene
line must end `rc=0`. Re-render only failed scenes with `--scenes id1,id2`.

## 9. Sound, assembly, thumbnail

```bash
python3 engine/mix.py episodes/epNN-slug        # optional extra cues in episodes/epNN-slug/sfx.py (see ep01)
python3 engine/assemble.py episodes/epNN-slug   # -> build/final.mp4
python3 engine/thumb.py episodes/epNN-slug      # -> build/thumbnail.jpg + thumbnail_b.jpg  (Read both; pick better "thumb" moments if weak)
python3 engine/shorts.py episodes/epNN-slug     # -> build/short1..5.mp4 + shorts.json (vertical, the best 5 levels)
```

Music (changed Dec 13, 2026, Daniel found the old ambient pad sleepy): `engine/score.py` generates a beat-driven score in the style set by channel.json `"music"`. It builds in the cold open, drops on the title line and on every chapter, breaks down under each chapter's last line, and stops under punch lines of 3 words or fewer. In sfx.py, `STOPS(L, D)` adds extra silent beats before a big reveal and `DRIVE(L, D)` adds double-time hats for climaxes. Never go back to slow ambient music.

**Music tracks (added Dec 13, 2026, Daniel's choice).** Real tracks now replace the generated score. Before
`engine/mix.py`, attach the private repo `dwj0602/channel-music` (add_repo, read access) and clone it next to this repo,
so it sits at `../channel-music`. mix.py prints `music tracks ...` when it uses them; if it prints
`no tracks found, generated score`, the episode fell back to the generated music: say so in your end summary. Never copy
tracks into this public repo, and never add or remove tracks yourself.

Shorts: the best 5 levels only (Dec 18, 2026, Daniel's choice: fewer, stronger Shorts), by default levels 10, 7, 4, 9
and 5. They post about 2-3 a day, spread evenly from 8 AM to 9 PM over the two days until the next episode; Short 1
first, so put the strongest level first. To choose, set `"shorts": ["scene_id", ...]` in script.json, strongest first
(the first 5 are made; `"shorts_count"` changes the number). Pick levels whose line 1 names the subject and that land
alone. Each must be 16-60 s; a long scene is cut at the last line that fits. Read every `build/check/short<k>.jpg`.
Add an `sfx.py` with 15-25 cues that match the action (splashes, alarms, clunks, beeps, rumbles): one on most shot
cuts, every number reveal and every punch line, never louder than the voice; see ep01.

## 10. `meta.json`

**Title rules:** keep the channel's title format so the series is recognizable, choose the most specific and
high-stakes wording people would search for, stay under 60 characters, and never promise something the video
doesn't deliver. Write 3 candidate titles in your notes, pick the strongest and say why in the final message.

**Title + thumbnail checks (added Dec 6, 2026, from YouTube title research):**
- Front-load the searchable phrase. The first 40 characters must make sense on their own, because mobile cuts titles off.
- Thumbnail words add to the title and never repeat it: 1 to 3 words of emotion or stakes (e.g. title "What If You Were Drafted?", thumbnail "YOUR BIRTHDAY").
- Curiosity is fine only when the video pays it off in the first 30 seconds. YouTube's title tests pick winners by watch time share, not clicks, so a title that over-promises loses.
- Thumbnail layout (Dec 18, 2026, from the channel's 1.8% thumbnail click-through, Nov 19 to Dec 16): thumb.py keeps the
  words out of the bottom-right corner, where YouTube's duration badge hid them (e.g. "FROM 50 CE[NTS]"), gives Level 10
  60% of the width, and also makes thumbnail_b.jpg (one full-frame Level 10 picture) for Studio "Test & compare". In
  "thumb", pick a Level 10 moment where one big, bright subject fills the middle, since both thumbnails use it.
- Write 3 titles into meta.json as "title_tests": [...] (best first). Once the channel has advanced features, Studio's "Test & compare" can use them.


```json
{"title": "You Live Every Level of Being a Deep-Sea Diver",
 "description": "Two or three sentences that hook: where you start, where you end, a striking number.",
 "tags": ["every level", "deep sea diver", "diving", "ocean", "..."],
 "hashtags": ["#deepsea", "#diving", "#everylevel"],
 "sources": ["Short label: https://...", "..."]}
```
Chapters, the comments question and the AI-voice note are added automatically by publish.py.

### 10b. `translations.json` (translated title + description, 5 languages)

Write `translations.json` in the episode folder so viewers searching in other languages find the video. Make applies it to the video after upload (the "Apply translations" scenario). Translate accurately and naturally (not word for word), keep every number exactly right, and keep titles under 70 characters.

```json
{"es": {"title": "...", "intro": "the description's opening paragraph(s) + the comment question, translated", "chapters": ["one translated name per chapter, same order and count as the chapter list"]},
 "pt": {...}, "hi": {...}, "fr": {...}, "de": {...}}
```
Chapter times, sources and hashtags are copied automatically. publish.py prints `localize: de, es, fr, hi, pt` when it worked; if it prints `skipped`, fix the count or text it names, then publish.

## 11. Validate and look one last time

```bash
python3 engine/validate.py episodes/epNN-slug
```
Must print VALIDATION PASSED. Then Read the 8 frames in `build/check/`. If anything looks broken, fix, re-render the
affected scenes, re-assemble, re-validate.

## 12. Publish

```bash
python3 engine/publish.py episodes/epNN-slug
```
This re-validates, pushes the media branch, confirms the public link serves the new file, and commits the episode
folder plus `episodes.json` / `topics.json` to `main`. It must end with `PUBLISHED`.

## 13. Final message

Reply with: episode number, title, when it goes public, runtime, the topic teased next, and anything you were not
happy with. If you stopped without publishing, say exactly why and what a person would need to do.
