# The Funniest Excuse for Missing a Meeting

[![make.fun](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/vivcupu21/meeting-excuse-20261218/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/vivcupu21/meeting-excuse-20261218/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github)

A tiny stdlib-only Python program for the make.fun bounty
[The Funniest Excuse for Missing a Meeting](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github).

`main.py` reads the stored one-sentence excuse from `entry.txt`, validates it
against the bounty gate (a single English sentence, at most 20 words, 1-150
characters), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`).

Run it with:

```sh
python3 -P -s main.py
```
