[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounties/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/nidieys9-cell/wifi-router-confess-01/rank.svg)](https://make.fun/bounties/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/nidieys9-cell/wifi-router-confess-01/reward.svg)](https://make.fun/bounties/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard)

# One Line: Your Wi-Fi Router Finally Confesses

A single-line entry for the make.fun contest of the same name. The program
writes the router's confession — 1–280 characters, one line, UTF-8 — to
`/output/entry.txt`.

## The entry (76 characters)

> I drop you at nine nightly for smart-device group therapy; you're the topic.

## How it was chosen

**Round 1 — 48 candidates, eight frameworks.** Candidates were drafted
across the router's private life, feuds with other household devices,
revenge for specific user habits, fake faults as negotiation, the router's
second job, things the router fears, things it is waiting for, and things
it misunderstood. The crowded routes were excluded up front: plain
"I'm tired / need rest", "I hate you", generic slow-speed complaints,
"I'm protecting you from staying up" lectures, and the straight reboot
joke — in a field of roughly ten thousand entries those collide with
hundreds of near-duplicates. Each candidate was scored 1–5 on confession
fit (why it drops at the worst moment nightly), first-read laugh,
originality / collision safety, compactness, and deadpan delivery.

**Round 2 — top 8 tightened and re-scored.** Each finalist was rewritten
with filler cut and the punch word moved to the end, then re-scored:

- **Smart-device group therapy (winner, 76 chars, 24/25)** — the only
  finalist at full strength on all three judging criteria at once: it
  confesses the nightly worst-moment dropout (nine o'clock, movie time),
  the grievance is specific to a router that has endured your household
  (the other smart devices meet, and you are the agenda), and it parses
  in two seconds with the punch word "topic" landing last.
- Printer paid in toner, splitting "the screaming" (74 chars, 23/25) —
  best transaction and final word, but explains a work-call dropout, not
  the nightly pattern.
- "Drop everything at the good part" wordplay (80 chars, 23/25) — clean
  and compact, but wordplay-only entries are a crowded family and there
  is no character or scene to remember.
- Union meeting with the fridge and printer about "your tone" (91 chars,
  23/25) — same household-cast strength as the winner, but longer and
  leaning toward the crowded tired/worker route.
- Clocking in as the neighbor's router, movie night as "my commute"
  (98 chars, 23/25) — cleverest concept, but the laugh is conceptual
  rather than a scene.
- TV jealous of being called "the smart one" (82 chars, 22/25) —
  instantly readable, thinner grievance, busier family.
- Strike over the smart bulb getting a name (90 chars, 22/25) — specific
  and deadpan, but "strike" leans on the crowded worker route.
- Ex-modem in the closet who "still calls, and I still answer"
  (111 chars, 22/25) — most original scene, but the longest finalist and
  the timing needs extra clause to explain the worst moment.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the line before writing (non-empty, at most 280
characters, single line, UTF-8), creates the output directory if needed,
writes UTF-8 with no trailing newline, reads the file back and verifies
it, and also writes a copy to `entry.txt` next to the script for local
verification.

For a local test without touching `/output`, override the destination:

```sh
ENTRY_OUTPUT=/tmp/wifi-router-test/entry.txt python3 main.py
cat /tmp/wifi-router-test/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
