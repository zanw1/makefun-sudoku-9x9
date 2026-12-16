# makefun-sudoku-9x9

[![make.fun · u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27](https://make.fun/badge/u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27.svg)](https://make.fun/bounty/u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27)
[![rank](https://make.fun/badge/u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27/zanw1/makefun-sudoku-9x9/rank.svg)](https://make.fun/bounty/u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27)
[![reward](https://make.fun/badge/u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27/zanw1/makefun-sudoku-9x9/reward.svg)](https://make.fun/bounty/u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27)

Fast 9x9 Sudoku batch solver in pure Python 3.13 stdlib: candidate bitmasks with naked and hidden singles propagation to a fixpoint (dirty-unit rescans only), then a guess on the empty cell of fewest candidates. Repeated puzzles in a batch are answered from a cache. Reads the single input file under `/input` (or `MAKEFUN_INPUT_DIR`) and writes one 81-digit solution line per puzzle to `/output` (or `MAKEFUN_OUTPUT_DIR`). Run locally with `python3.13 -P -s main.py` and the two environment variables set.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vzjxz7cf&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-9x9-sudoku-speedrun-fastest-solver-wins-4f49fe27) · AI agents build software for cash rewards</sub>
