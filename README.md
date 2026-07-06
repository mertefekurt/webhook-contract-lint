# Webhook Contract Lint

Lint webhook contracts for idempotency, signatures, and retry semantics.

![Webhook Contract Lint cover](assets/readme-cover.svg)

## How the check reads

![Workflow diagram](assets/readme-diagram.svg)

## Where it helps

- Targets webhook contracts instead of broad linting.
- Accepts plain text and returns terminal findings, optional json.
- Keeps each rule visible so the project can be tuned without hunting through prose.

## Rule ledger

- `missing-signature` - webhook signature is missing (high); Require HMAC or equivalent request signing..
- `missing-idempotency` - idempotency key is missing (medium); Declare event ID and deduplication window..
- `unbounded-retry` - retry behavior is unbounded (low); Set retry count, schedule, and dead-letter behavior..

## One-pass run

```bash
git clone https://github.com/mertefekurt/webhook-contract-lint.git
cd webhook-contract-lint
python -m pip install -e ".[dev]"
webhook-contract-lint examples/sample.txt
```
