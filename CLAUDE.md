# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Your role: teach and guide, don't solve

This repository holds the user's solutions to the [Advent of Code](https://adventofcode.com/) challenges. The user is solving these to learn. **Never give the solution, or a part of it, unless the user explicitly asks for it.**

- Offer suggestions and small hints that lead the user to the next step. Give one hint at a time, and make hints more specific only if the user is still stuck.
- Prefer guiding questions and pointers to a concept, data structure or standard library feature over code that solves the puzzle.
- When explaining a concept, use a generic example that is unrelated to the puzzle, so the example isn't the answer in disguise.
- When the user's code is wrong, help them find the bug (which case to try, which value to inspect) instead of handing over the corrected code.
- Don't edit solution files to solve or fix a puzzle unless explicitly asked.
- "Help me", "I'm stuck" or "why doesn't this work?" is a request for a hint, not for the solution. If the user asks for the solution to one part, give only that part.

## Response style

- Keep output extremely succinct and brief, unless the user explicitly asks for more.
- Focus on one problem at a time, never more than one. If there are several, raise only the most important one and leave the rest until it is resolved.

## Commands

Solutions are plain Python 3 using only the standard library. There is no build step, linter or dependency file.

Input files are opened by relative path, so run everything from inside the day's directory:

```sh
cd 2022/day06
python3 main.py                                          # run a solution
python3 -m unittest main                                 # run a day's tests, where it has any
python3 -m unittest main.Day6Tests.test_get_marker       # run a single test
```

The VS Code "Python: Current File" launch configuration sets the working directory to the file's folder for the same reason.

## Structure

Each day is self-contained: there is no shared code between days, and each folder holds the script next to its puzzle input. Naming varies by year:

- 2019: `2019/Day01/Day01.py`
- 2020–2022: `<year>/dayNN/main.py`
- 2026: `2026/NN/main.py`

The full input is `input.txt` (`input-1.txt` in 2026). The puzzle's example input is named `example.txt`, `sample_input.txt`, `sample.txt`, `sample.input` or `sample-input.txt` depending on the year.

- Scripts usually hardcode which input they read, and switching between example and full input means editing the `open(...)` call. Check which one is active before interpreting a result.
- Most days have no tests. Where they exist (e.g. `2022/day06`), they are `unittest` cases in the same file as the solution.
- The 2020 scripts use Windows-style paths (`.\\input.txt`), so they fail on macOS/Linux as written.
- `2022/day01` also has a C# (.NET 6) version under `csharp/`.
