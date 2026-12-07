# Determinex - Agent Notes

> Tool-specific overlay for coding agents such as Codex. Read `PROJECT.md` first for
> the shared project contract. This file stays thin on purpose.

---

## Before you change anything

1. Read `PROJECT.md`.
2. Read the task, and only the domain docs it needs (`docs/`, `assurance/`, `locks/`,
   `corpus/`).
3. Treat machine-readable ledgers as the source for any count. Do not copy counts into
   prose files.

## Checks to run

```bash
python -m pytest tests/ -q --tb=short -m "not integration and not slow"
ruff check scripts/ *.py
ruff format --check scripts/ *.py
```

The pre-commit hooks run `ruff`, reject `subprocess` with `shell=True`, and reject
hard-coded absolute paths. Fix hook failures; do not skip them.

## Rules

- A compiler or test run decides whether code is correct. A model's opinion does not.
- Run generated or untrusted code only through the hardened runners.
- Never commit secrets, host names, keys or machine-specific paths.
- Keep commits small and say what changed and why.
