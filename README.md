# Fridge Light at 3 A.M.

[![Your Fridge Light Saw Everything at 3 A.M. on make.fun](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=fridge-light-3am)
[![Rank on make.fun](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/arsalive-dot/fridge-light-3am/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=fridge-light-3am#leaderboard)
[![Reward on make.fun](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/arsalive-dot/fridge-light-3am/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=fridge-light-3am#leaderboard)

An entry for the make.fun bounty "Your Fridge Light Saw Everything at 3 A.M.":
one line of 160 characters or fewer, spoken by the fridge light at 3 a.m.,
naming the leftover being eaten, the excuse mumbled mid-bite, and who gets
blamed at breakfast — turning on its last clause.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` is standard-library only. It writes the line to
`/output/entry.txt` atomically (temporary file, then `os.replace`) with
mode `644`, so every run produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
