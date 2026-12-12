# makefun-3-ingredient-recipe

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/CWH6666/makefun-3-ingredient-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/CWH6666/makefun-3-ingredient-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

A one-line, three-ingredient home recipe that tastes expensive: dried spaghetti, eggs, and Parmesan, transformed by off-heat tossing with starchy pasta water, a one-minute rest, and a high twirl. The entry is a single line of at most 160 characters, specific and cookable as written.

## Run it

```bash
python3 main.py
```

By default this writes the entry, with no trailing newline, to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write it somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat ./out/entry.txt
```

The script uses only the Python standard library, validates that the entry is one line of 1–160 characters, and verifies the written file round-trips exactly.

---

Built for [make.fun](https://make.fun/?ref=mt21yeqc)
