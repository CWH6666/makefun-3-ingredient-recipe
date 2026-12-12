# makefun-3-ingredient-recipe

[![make.fun bounty](https://img.shields.io/badge/make.fun-u--jackxyz72--the--3--ingredient--home--recipe--that--tastes--c8a3559f-blue)](https://make.fun/bounties/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![GitHub](https://img.shields.io/badge/GitHub-CWH6666%2Fmakefun--3--ingredient--recipe-black)](https://github.com/CWH6666/makefun-3-ingredient-recipe)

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
