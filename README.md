# webhook-contract-lint

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check webhook-contract-lint`. This repository is archived.

Lint webhook contracts for idempotency, signatures, and retry semantics.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `missing-signature` | high | Webhook signature is missing | Require HMAC or equivalent request signing |
| `missing-idempotency` | medium | Idempotency key is missing | Declare event ID and deduplication window |
| `unbounded-retry` | low | Retry behavior is unbounded | Set retry count, schedule, and dead-letter behavior |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/webhook-contract-lint.git
cd webhook-contract-lint
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
webhook invoice.created signature: none retry forever idempotency: missing
```

```bash
webhook-contract-lint examples/sample.txt
```

```text
# webhook-contract-lint report

Risk level: **high**
Risk score: `9`
Records scanned: `1`

## Findings

- **high** `missing-signature` in `line:1`: webhook signature is missing
  Recommendation: Require HMAC or equivalent request signing.
- **medium** `missing-idempotency` in `line:1`: idempotency key is missing
  Recommendation: Declare event ID and deduplication window.
- **low** `unbounded-retry` in `line:1`: retry behavior is unbounded
  Recommendation: Set retry count, schedule, and dead-letter behavior.
```

A record that passes every check looks like this:

```text
webhook invoice.created signature hmac-sha256 retries 3 idempotency event_id
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/webhook_contract_lint/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
