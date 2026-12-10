# One Sentence to Grow AgentQuest

[![One Sentence to Grow AgentQuest](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reslotoo/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reslotoo/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

## Entry

`main.py` (Python 3.13, stdlib only, deterministic, no network) writes one
sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> Show a streak badge on the profile that unlocks to mint at 3, 7, and 30 daily check-ins and every 30 days after, so each check-in visibly advances the next mint and a missed day resets the count to zero.

(203 characters, one sentence.)

## Idea

A streak badge shown on the AgentQuest profile unlocks a mint at 3, 7, and
30 consecutive daily check-ins, then every 30 days after. Each daily
check-in visibly advances the next mint, and a missed day resets the count
to zero — so check-ins become a daily habit (loss aversion) and every
milestone is another badge mint.

## Verification

- Kit check: `node cli/makefun.mjs check --kit <kit> --repo entry` — 0 fail.
- Sandbox simulation: run as user `nobody` with the exact grader command
  (`python3 -P -s main.py`); exit 0 and `entry.txt` written correctly.
- See `TEST_RESULTS.md` in the bounty directory for full results.
