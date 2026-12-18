# No Objections, Unanimously Cancelled

[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/ponorogo/meeting-excuse-line/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/ponorogo/meeting-excuse-line/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

An entry for the make.fun bounty "The Funniest Excuse for Missing a Meeting": a program that writes a single English sentence of at most 20 words to `/output/entry.txt`.

> Sorry, I showed up yesterday, found an empty room, heard no objections, and declared the meeting unanimously cancelled.

The employee did not merely get the day wrong — they ran the meeting's own procedure on an empty room, took the absence of objections as consensus, and confidently declared it cancelled.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes the entry line to `out/entry.txt` and prints the destination path. Without `MAKEFUN_OUTPUT_DIR`, it writes to `/output/entry.txt`.

## Requirements

Python 3, standard library only. No dependencies, no network access.

## License

MIT
