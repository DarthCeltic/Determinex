# Determinex - Claude Notes

> Tool-specific overlay for Claude Code. Read `PROJECT.md` first for the shared project
> contract. The working rules for every coding agent are in `AGENTS.md`; follow them.

---

## Role

Claude may drive a task or review one. As a reviewer, read the diff before running it,
run the checks in `AGENTS.md` on the exact commit, and report file paths and the exact
claim each finding is about.

## Sources of truth

- ProgramBench results: `corpus/programbench/eval_index.json` and the verified lock
  archives.
- Release readiness: `locks/sentinel/`, `docs/proof/` and `assurance/evidence/`.
- Safety and claim limits: `docs/policy/` and `docs/SAFETY.md`.

Cite the file and the command output whenever a number matters.
