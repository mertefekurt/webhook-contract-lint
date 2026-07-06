# Webhook Contract Lint

![Webhook Contract Lint cover](assets/readme-cover.svg)

Lint webhook contracts for idempotency, signatures, and retry semantics. The repository is intentionally plain: a small command, a visible rule surface, and enough examples to make the behavior inspectable.

## Webhook Contract Lint catches

- `missing-signature` (high): webhook signature is missing. Fix: Require HMAC or equivalent request signing..
- `missing-idempotency` (medium): idempotency key is missing. Fix: Declare event ID and deduplication window..
- `unbounded-retry` (low): retry behavior is unbounded. Fix: Set retry count, schedule, and dead-letter behavior..

## A normal pass

```bash
git clone https://github.com/mertefekurt/webhook-contract-lint.git
cd webhook-contract-lint
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
webhook-contract-lint examples/sample.txt
webhook-contract-lint examples/sample.txt --json
```

The input can be text, JSON, JSONL, or CSV. Use `--json` when another script needs the result instead of a Markdown report.

## A deliberately bad line

```text

```

## Maintainer loop

```bash
ruff check .
pytest
python -m webhook_contract_lint --help
```
