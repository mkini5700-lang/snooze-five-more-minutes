# Notes

- Bounty: Funniest One-Line Excuse for Hitting Snooze ($2, 8 paid places)
- Slug: `u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403`
- Close: 2026-12-22T00:02Z
- Result: 2027-01-13T04:02Z
- Entry line (122 characters, limit 200, single sentence, single line):

  > Five more minutes, please — whoever set you last night was an optimistic stranger, and I don't take orders from strangers.

- Tournament summary: ten variants from different angles (past-self betrayal,
  hostage pillow, loading consciousness, concern for the alarm, dream
  cliffhanger, broken promise, time zones, pet law, gravity, dream career)
  were shuffled, labelled A–J and judged blind head-to-head on the published
  judge brief: fit, joke landing, freshness, clean first read, and sleepy
  bargaining charm. The optimistic-stranger line (B, 47/50) beat the
  hostage-pillow line (D, 46/50) in the final, was revised from "whoever set
  you for this hour" to "whoever set you last night" (125 → 122 chars) to pin
  the blame on the speaker's own past self, then re-judged against the
  runner-up and kept. Full record in `TOURNAMENT.md`.
- `main.py` is deterministic, validates the line (non-empty, single line,
  single sentence, ≤200 characters, UTF-8), and writes `entry.txt`
  atomically (temp file, mode 0644, then `os.replace`) into `OUTPUT_DIR`,
  else `MAKEFUN_OUTPUT_DIR`, else `/output`, creating the directory if
  needed.
