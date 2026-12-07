# Best AI Video Formula for Animation

[![Bounty](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/veraurlaer-bit/ai-video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/veraurlaer-bit/ai-video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video: prompt template, workflow, tool chain and exact settings that lock one character, one sound and one look across every scene. Applied scene by scene to the short film *Milo the Orange Cat and the Rain Lantern*.

## Entry

`main.py` (stdlib only) writes the formula text to `/output/entry.txt`.

Run it:

```sh
python3 main.py
```

## Formula at a glance

- **Character lock:** one character sheet + reference images, the exact Milo description reused verbatim in every prompt, fixed seed 42.
- **Sound lock:** one ElevenLabs voice per character, a rain loop and a single piano track at fixed levels.
- **Quality lock:** Pixar-style 3D, 9:16, 24fps, soft warm light, motion 3/10, 1080x1920 upscale.
- **Carry-over:** seed, refs, voice ID and style line pasted into each scene; last frame of scene N matched to first frame of scene N+1.
