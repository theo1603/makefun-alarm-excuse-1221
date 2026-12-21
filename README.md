# makefun-alarm-excuse-1221

[![make.fun · u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/theo1603/makefun-alarm-excuse-1221/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/theo1603/makefun-alarm-excuse-1221/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

A tiny deterministic Python program for the make.fun bounty "Funniest Excuse for Sleeping Through Your Alarm". It writes exactly one short line (110 characters, within the 140-character gate) to `/output/entry.txt`: a half-asleep apology built on a false awakening — the alarm rang, and the shower, coffee, and commute happened only in a dream, so the punchline is that the brain clocked in at work without the body. No network, standard library only, same output every run.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

If `/output` is not writable (local testing), the program falls back to writing `output/entry.txt` in the current directory.
