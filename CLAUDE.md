# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Nature of the repo

A personal DSA practice and revision log, not a software project. There is no build, lint, or test tooling. Solutions are standalone Python scripts; run one with `python3 <pattern>/<file>.py`. Test the problem's examples (including an edge case) inside the script before considering it done.

## Layout

One folder per coding pattern (e.g. `two_pointers/`). Each folder holds:

- `README.md`: the notes page, with fixed sections: Trigger, Template, Complexity, Pitfalls, Problem log, Solutions. Copy `two_pointers/README.md` as the template for a new pattern.
- Descriptively named `.py` solution files. Each starts with the problem name and, where useful, a short complexity note.

The root [README.md](README.md) defines the study routine and conventions. Follow it rather than restating it.

[SPRINT.md](SPRINT.md) holds the current Dec 19 to Jan 3 sprint plan (targets, time budget, revisit rules). The curriculum is ByteByteGo Coding Patterns (19 patterns); this repo is DSA only.

## Conventions to preserve

- Problem log rows use the marks `✓` (solved alone), `~` (needed a hint), `✗` (needed the solution). `~` and `✗` problems get revisit dates 3 and 7 days after solving.
- The Template and Pitfalls sections are meant to be written by the user from memory after solving. Don't fill them in unprompted.
- Solutions are in Python. Patterns with two parts (Trees, Graphs) may be split into separate study days.
