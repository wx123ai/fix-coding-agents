# One Sentence That Fixes Coding Agents

[![make.fun · one-sentence-that-fixes-coding-agents](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=fix-coding-agents)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/wx123ai/fix-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=fix-coding-agents)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/wx123ai/fix-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=fix-coding-agents)

One system-prompt sentence for AI coding agents, for the
[make.fun bounty](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).
It targets the broken verification loop: agents that claim a fix works
from reading code without ever running anything.

> Before calling any task done, run the project's own tests and quote their exact output — the passing result, or the failing lines — never assert success from code you only read.

## Run it

```bash
python3 main.py   # writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

`main.py` uses only the standard library: no network, no clock, no
randomness. Running it twice gives byte-identical output; the checks
are written up in `TEST.md`.
