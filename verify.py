"""Offline self-check for Determinex's local oracle and reference fixtures.

This is intentionally small and lives in the Determinex repository so the
verification path does not depend on a contest fork. It checks one accepted
candidate, one wrong-answer candidate, one vague specification, and a damaged
reference entry. It does not claim to certify every repository feature.
"""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts"))

from determinex_io_extractor import Example  # noqa: E402
from determinex_local_oracle import run_oracle  # noqa: E402
from determinex_synthesize import (  # noqa: E402
    oracle_is_vacuous,
    parse_spec,
    synthesize_oracle_tests,
)


def candidate(path: Path, body: str) -> None:
    path.write_text(
        "import sys\nn = int(sys.argv[1])\n" + body + "\n",
        encoding="utf-8",
    )


def reference_control() -> bool:
    data = json.loads(
        (ROOT / "corpus" / "bit_techniques_playbook.json").read_text(encoding="utf-8")
    )
    rows = {row["id"]: row for row in data["entries"]}
    row = rows["reverse_bits"]
    namespace: dict[str, object] = {}
    exec(row["reference"], namespace)
    good = namespace["reverse"](1, 8) == 128
    namespace = {}
    exec("def reverse(x, bits): return x", namespace)
    damaged = namespace["reverse"](1, 8) != 128
    return bool(good and damaged)


def main() -> int:
    examples = [Example(test="double", argv=["2"], expect_rc=0, expect_stdout="4\n")]
    with tempfile.TemporaryDirectory(prefix="determinex-local-check-") as raw:
        work = Path(raw)
        good = work / "good.py"
        bad = work / "bad.py"
        candidate(good, "print(n * 2)")
        candidate(bad, "print(42)")
        good_pass, good_total, good_failures = run_oracle(
            good, examples=examples, label="in-repo good control"
        )
        bad_pass, bad_total, bad_failures = run_oracle(
            bad, examples=examples, label="in-repo damaged control"
        )
    specific = parse_spec(
        "solution(numbers) returns the average. For example solution([1, 2, 3]) returns 2.0."
    )
    vague = parse_spec("improve the code quality of my project")
    spec_ok = len(specific.examples) == 1 and not oracle_is_vacuous(
        synthesize_oracle_tests(specific)
    )
    vague_ok = len(vague.examples) == 0 and oracle_is_vacuous(synthesize_oracle_tests(vague))
    ref_ok = reference_control()
    passed = (
        (good_pass, good_total, dict(good_failures)) == (1, 1, {})
        and bad_pass == 0
        and bad_total == 1
        and bool(bad_failures)
        and spec_ok
        and vague_ok
        and ref_ok
    )
    print(
        {
            "status": "PASS" if passed else "FAIL",
            "good": good_pass,
            "bad": bad_pass,
            "specific_spec": spec_ok,
            "vague_spec": vague_ok,
            "damaged_reference_caught": ref_ok,
        }
    )
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
