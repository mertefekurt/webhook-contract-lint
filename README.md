# webhook-contract-lint

`webhook-contract-lint` is a small local CLI that lint webhook contracts for idempotency, signatures, and retry semantics.

## Why it is useful

Webhook integrations break when contracts omit delivery semantics. This CLI checks webhook docs and specs for production-grade guarantees.

## Key features

- reads text, JSON, JSONL, or CSV inputs
- returns Markdown or JSON reports
- supports severity-based CI exit codes
- keeps all checks deterministic and offline
- includes focused rules for this project:
- `missing-signature`: webhook signature is missing
- `missing-idempotency`: idempotency key is missing
- `unbounded-retry`: retry behavior is unbounded

## Installation

```bash
python -m pip install -e ".[dev]"
```

## Usage

```bash
webhook-contract-lint examples/sample.txt
webhook-contract-lint examples/sample.txt --json
webhook-contract-lint path/to/input.txt --fail-on medium --out report.md
python -m webhook_contract_lint --help
```

Example input:

```text
webhook invoice.created signature: none retry forever idempotency: missing
```

## CLI options

```text
webhook-contract-lint INPUT [--format auto|text|jsonl|csv|json] [--json]
             [--fail-on low|medium|high] [--out PATH]
```

`INPUT` is any webhook contract markdown or spec text. The tool exits with code `2` when findings meet the selected
threshold, which makes it easy to use in GitHub Actions or release checks.

## Workflow

```mermaid
flowchart LR
    A[input file] --> B[format reader]
    B --> C[project-specific rules]
    C --> D[risk score]
    D --> E[Markdown or JSON report]
```

## Tests

```bash
ruff check .
pytest
python -m webhook_contract_lint --help
```

## License

MIT
