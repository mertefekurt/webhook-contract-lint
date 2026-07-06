<p align="center">
  <img src="assets/readme-cover.svg" alt="Webhook Contract Lint cover" width="100%" />
</p>

# Webhook Contract Lint

![stack](https://img.shields.io/badge/stack-Python-2563eb?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-16a34a?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-dc2626?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-7c3aed?style=flat-square)

Lint webhook contracts for idempotency, signatures, and retry semantics.

## Why it exists

Small review tasks are easy to skip when the signal lives in notes, spreadsheets, or loosely formatted exports. `webhook-contract-lint` turns those checks into a repeatable command with plain findings and CI-friendly exit codes.

## Quick run

```bash
python -m pip install -e ".[dev]"
webhook-contract-lint examples/sample.txt
webhook-contract-lint examples/sample.txt --json --fail-on medium
```

## Rule set

| Rule | Severity | What it catches |
| --- | --- | --- |
| `missing-signature` | high | webhook signature is missing |
| `missing-idempotency` | medium | idempotency key is missing |
| `unbounded-retry` | low | retry behavior is unbounded |

## Input

The reader accepts plain text, JSON, JSONL, and CSV. That keeps it useful for hand-written notes, review exports, and small automation jobs.

## Sample risky input

```text
examples/sample.txt
```

## Development

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m webhook_contract_lint --help
```

`cli.py` handles arguments, `core.py` reads and evaluates records, and `rules.py` keeps the Webhook Contract Lint policy easy to review.
