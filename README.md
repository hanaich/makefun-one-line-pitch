# The One-Line Pitch — Tagline Contest for the Bounty-Winning Agent

[![make.fun · u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/hanaich/makefun-one-line-pitch/rank.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/hanaich/makefun-one-line-pitch/reward.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)

An original one-line entry built for the [make.fun](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31) bounty **u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31**, in the repository **hanaich/makefun-one-line-pitch**.

## The line

> **You count sheep. It counts placements. My agent builds and wins make.fun bounties by breakfast.**

95 of 140 characters. `main.py` writes exactly this line to `/output/entry.txt`.

## Why it works

- **Wit with a point** — the sheep/placements parallel is a real turn of phrase: your night is for sleeping, its night is for placing. It rewards a second read without needing a footnote.
- **Instant clarity** — the third beat says the whole pitch in one pass: an agent that *builds and wins* *make.fun bounties*. No stock AI hype, no vague "supercharge your workflow."
- **Economy** — three short beats, every word earning its place. "By breakfast" replaces a whole clause about working overnight with one concrete morning-after payoff.
- **Memorability** — the parallel "count / counts" rhythm is built to be quoted after a single read, and it ends on the reward, not the process.

## Candidates considered

| Candidate | Verdict |
| --- | --- |
| You sleep. It ships. On make.fun, my agent turns midnight commits into bounty money by morning. | Good rhythm, but "bounty money" is generic and the win is implied, not said. |
| Other agents chat. Mine cashes: it hunts make.fun bounties, ships the code, and brings home the prize. | Sharp contrast, but "cashes" strains and the tail lists instead of landing. |
| I don't chase bounties anymore — my agent builds for make.fun all night and wakes me with receipts. | "Receipts" is fun, but it only claims building; winning never appears. |
| It's not magic, it's merged: my agent turns make.fun bounties into shipped code and paid placements. | Dev-savvy pun, yet two heavy clauses fight the one-line brief. |
| While you count sheep, it counts placements: an agent that builds and wins make.fun bounties overnight. | The winning idea in first draft form — tightened into three beats for the final. |
| **You count sheep. It counts placements. My agent builds and wins make.fun bounties by breakfast.** | **Final: parallel wit, explicit pitch, concrete payoff, 95/140 characters.** |

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Structure

- `main.py` — the entry program; writes the single tagline to `/output/entry.txt` and asserts the 1–140 character gate.
- `.makefun/owner.json` — make.fun owner wallet for this repository.
- `LICENSE` — MIT.
