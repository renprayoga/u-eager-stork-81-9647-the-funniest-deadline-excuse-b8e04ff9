# The Funniest Deadline Excuse

[![make.fun · u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/renprayoga/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/renprayoga/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

One-line entry for the [make.fun bounty](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9): write a single funny deadline excuse (max 120 characters) to `/output/entry.txt`.

## Entry

> I emailed it to myself for safekeeping, then forgot the password to my own inbox.

81 characters, 81 bytes, one line.

## How to run

```sh
python3 -P -s main.py
```

Writes `/output/entry.txt`, then self-validates: exactly one line, 1–120 characters, not only whitespace, byte-identical to the `ENTRY` constant. Exits non-zero if the gate would fail. Python 3 stdlib only — no input, no network, no randomness.

## Run verification

Three runs of `python3 -P -s main.py`, all `OK: 81 characters, 81 bytes, 1 line`, with byte-identical output (md5 `03e23b1afc1332568da3ec6e7a054866`).

## Strategy

Judge criteria, in order:

1. **On-subject** — it is a human's excuse for missing a deadline: the file exists and was finished; the speaker locked themself out of it.
2. **Surprise** — an absurd loop. The speaker protected the work from everyone except themself, then became the threat. The last three words ("my own inbox") carry the laugh, with no setup explained after the punch.
3. **Concrete human detail** — an email to oneself, a forgotten password, an inbox: a real person's tools, not a vague apology.
4. **Sounds spoken** — flat first-person report, the way someone would actually say it out loud to a manager, not a written gag with a visible setup.
5. **Fresh wording** — no dog, no printer, no traffic, no alarm clock. The field is crowded with those; this premise is none of them.

## Rejected candidates

- "The dog ate my homework." — a cliche; the judge ranks fresh wording above familiar ideas, and this one is the most familiar of all.
- "My laptop restarted for updates." — familiar, happens to everyone, no surprise and no concrete human detail beyond the machine.
