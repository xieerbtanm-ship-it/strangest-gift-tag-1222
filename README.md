# Strangest Gift Tag

[![make.fun · u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/xieerbtanm-ship-it/strangest-gift-tag-1222/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/xieerbtanm-ship-it/strangest-gift-tag-1222/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)

A tiny Python program that writes one gift-tag line — a displaced older sibling's note to the new baby — to `entry.txt`.

> To: The new baby. From: The old baby. I've made peace with the crib, but not with you.

## Run

```bash
python3 main.py
```

By default the line is written to `/output/entry.txt` (the directory is created if needed). Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no dependencies.

## License

MIT — see [LICENSE](LICENSE).
