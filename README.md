# 2D Documentry Skill

Free skill for **Claude Code, OpenCode, Codex** and other coding agents.

It turns a topic into a **finished 16:9 documentary rendered from code**. Round-head 2D characters in flat, lit, layered sets. Deadpan skits. Big ideas drawn as physical objects. A camera that is rarely still. No AI images, no stock footage, no screenshots — every frame is generated.

**Made by [@nhremii on Instagram](https://www.instagram.com/nhremii/).**

![Five steps, seven gates](docs/images/gates.png)

## Watch the style

The skill's seed titles match [Paper Billions](https://www.youtube.com/@PaperBillionsTV) videos, so this is a fair style reference. Not our video, no affiliation.

[![How a Chinese Spy Got Inside Nvidia](https://i.ytimg.com/vi/_MG4v3foET8/hqdefault.jpg)](https://www.youtube.com/watch?v=_MG4v3foET8)

**How a Chinese Spy Got Inside Nvidia** · Paper Billions · [watch on YouTube](https://www.youtube.com/watch?v=_MG4v3foET8)

More in the same lane: [Why Nvidia Would Fail Without Jensen Huang](https://www.youtube.com/watch?v=Vy1m4ZXNzpo) · [The Biggest IPO in History Lost $80 Billion](https://www.youtube.com/watch?v=hPCywNDA60o)

## What it uses

![The code stack](docs/images/stack.png)

| Part | Job |
|---|---|
| **Remotion** | Frame-based video in React. `useCurrentFrame()` drives every animation |
| **Layered SVG** | Flat sets, characters, props, text cards, drawn light |
| **React Three Fiber / three.js** | Only 2 showpiece 3D shots per film max |
| **timings.json** | Word/sentence landing points from your voice recording |
| **beats.json** | One row per shot: set, cast, prop, camera, transition |
| **ffmpeg** | Silence detection fallback, chunk join, final audio mix |
| **Node.js LTS** | Runs Remotion |
| **Python 3** | Optional local speech-to-text timing |

Fonts are embedded as base64. Randomness uses fixed seeds, so a re-render is identical. Output: **1920x1080, 30 fps, H.264 MP4** with your voice as the audio track.

## How good is it — honestly

**Very strong at**
- Directing an agent like a real director: gates stop it wasting your render time
- A measurable style: cut counts, shot lengths, palette, outline width, camera angles
- Writing a script that can actually be drawn: one sentence → one picture
- Catching cheap mistakes: flat single-colour characters, captions that repeat narration, camera inside a wall

**What you still need**
- A **voice recording from you**. No built-in narrator
- Node + Remotion set up, and an agent that can write and run code
- Patience: five steps and seven approval gates. That is the point
- Music and SFX only if you supply them, mixed 18 dB under the voice

**Verdict:** 9/10 as a direction rulebook, 7/10 for out-of-box ease (it ships one `SKILL.md`, no starter project), 8/10 on final look if you follow the gates. This is not a "write me a video" prompt. It is a production spec.

## The look

![House style](docs/images/style.png)

- Elevation sets: straight-on wall + floor, floor line at 58-68% height, at least 4 layers
- Muted teal / wood / slate / paper palette, **one accent colour** `#8FD23F` for the hero object, money and key numbers
- 4.5 px outlines at 1080p, drawn light shapes, vignette on every scene frame
- 2D cut-out cast with shading, highlights and real clothing layers — never a flat body
- Max 2 three.js showpieces: fly-in, hero object turn, title

![Character rig](docs/images/rig.png)

![Camera rules](docs/images/camera.png)

## The workflow

| Step | You get | You decide |
|---|---|---|
| 1 | 10+ titles: 5 from recent news, 5+ evergreen | pick one |
| 2 | 1 / 3 / 5 / 10 / 12 minutes + Fast / Standard / Calm | pick both |
| 3 | Script + word count + sources | approve |
| 4 | Request for your voice file | upload it |
| 5a | Character sheet image | approve |
| 5b | Beat table + storyboard stills | approve |
| 5c | "Render here or on your GPU?" | choose, get MP4 |

Arrive mid-way with a topic, script or voice? The skill starts at the matching step. Say "skip the gates" and it still includes what the gates would have shown.

## Install

### Claude Code / OpenCode / Codex

```bash
git clone https://github.com/cRemsyyy/2D-Documentry-Skill.git
```

Then copy the folder into your agent's skills directory:

- **Claude Code:** `~/.claude/skills/2d-documentory-skill`
- **OpenCode:** `~/.config/opencode/skills/2d-documentory-skill`
- **Codex / other:** `.agents/skills/2d-documentory-skill` + one line in `AGENTS.md`

### Claude Desktop

Plugins → Add → Upload plugin → choose the ZIP from this repo. Keep it enabled in **Your plugins**. Enable file creation / code execution after reading its permissions.

## First prompt

> Use the 2d-documentory-skill. Give me 10 title ideas: 5 from the last two weeks with dates, 5 evergreen. Business, tech and crime. 5-10 words each, no colon, no question mark. I will pick one.

Then:

> Pick 3. Five minutes, Fast pace. Research first, show me the script with sources and word count before you do anything else.

More in [docs/PROMPTS.md](docs/PROMPTS.md).

## Rules that always hold

- Source every date, figure, name and quote this session. No invented facts or quotes about real people.
- Skit lines are invented; the facts under them are not.
- Code only. No generated images, stock assets or screenshots.
- One drawable analogy per hard idea. Data becomes objects, never a bare chart.
- No subtitle captions that repeat the narration. On-screen text only adds place, date, name or number.
- Characters fully in frame or fully out. Nobody sliced by a wall. Check clearances by calculation.
- Ask before rendering. Check a contact sheet every second, then deliver honestly.

## Folder map

```text
2d-documentory-skill/
└── SKILL.md        # the full rulebook
docs/images/        # 5 tutorial diagrams
```

## Credits

- **Skill, tutorial and diagrams:** [@nhremii on Instagram](https://www.instagram.com/nhremii/)
- **Style reference:** [Paper Billions](https://www.youtube.com/@PaperBillionsTV) and the measurements in [STYLE STUDY](docs/STYLE-STUDY.md). No affiliation.
- **Tooling named:** Remotion, React Three Fiber / three.js, ffmpeg. Each keeps its own licence.
- **YouTube thumbnails:** served by YouTube from the linked public videos.