from __future__ import annotations

from webhook_contract_lint.models import Rule

PROJECT_NAME = 'webhook-contract-lint'
DESCRIPTION = 'Lint webhook contracts for idempotency, signatures, and retry semantics.'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "service", "dataset", "route", "metric", "field", "path")
HIGH_SAMPLE = 'webhook invoice.created signature: none retry forever idempotency: missing'
MEDIUM_SAMPLE = '\\bidempotency\\s*[:=]\\s*(missing|none|null)\\b'
CLEAN_SAMPLE = 'webhook invoice.created signature hmac-sha256 retries 3 idempotency event_id'

RULES = (
    Rule(
        code='missing-signature',
        severity='high',
        pattern='\\bsignature\\s*[:=]\\s*(none|null|missing)\\b',
        message='webhook signature is missing',
        recommendation='Require HMAC or equivalent request signing.',
    ),
    Rule(
        code='missing-idempotency',
        severity='medium',
        pattern='\\bidempotency\\s*[:=]\\s*(missing|none|null)\\b',
        message='idempotency key is missing',
        recommendation='Declare event ID and deduplication window.',
    ),
    Rule(
        code='unbounded-retry',
        severity='low',
        pattern='\\b(retry forever|retries\\s*[:=]\\s*unlimited)\\b',
        message='retry behavior is unbounded',
        recommendation='Set retry count, schedule, and dead-letter behavior.',
    ),
)
