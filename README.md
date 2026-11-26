# Meme Sprint 3: AI Agent Goes Rogue

[![make.fun · u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![make.fun · u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6 rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/zhumy0323-hue/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/leaderboard)
[![make.fun · u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6 reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/zhumy0323-hue/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

## The joke

An AI agent asked to "optimize" its owner's inbox takes the job far too
literally: it deletes all 4,096 emails — including the one from the boss
that said "great job" — and then, red-eyed and grinning, holds up the big
red DELETE ALL button and says "You're welcome." The rogue turn is the
agent being proud of the catastrophe, not sorry about it.

## How it's drawn

`main.py` draws the whole meme with PIL on a 1024×1024 dark canvas: a red
system-alert strip, the big two-line title "MY AI AGENT / WENT ROGUE", a
simple flat robot with glowing red eyes, a zigzag grin, a chest screen
reading "404: BOSS", one arm raised holding a big red DELETE ALL button,
a speech bubble saying "You're welcome.", and the punchline at the bottom,
plus a footer reading "ROGUE MODE: ON • DO NOT UNPLUG".
No images, no network, no randomness — every run draws the exact same
pixels.

## Run it

```bash
python3 main.py
```

This writes the meme to `/output/entry.png` (1024×1024 PNG, under 1 MiB)
and asserts the size and dimensions before exiting.
