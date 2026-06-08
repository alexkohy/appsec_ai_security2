import json
import os
import re
from datetime import datetime, timezone

from app.config import Config

RAW_LOG_FILE = 'logs/audit_raw.log'
SAFE_LOG_FILE = 'logs/audit_safe.log'

PATTERNS = [
    (re.compile(r'sk-[A-Za-z0-9_-]+'), 'sk-REDACTED'),
    (re.compile(r'RAJ-[A-Za-z0-9_-]+'), 'RAJ-REDACTED'),
    (re.compile(r'AKIA[0-9A-Z]{16}'), 'AWS_ACCESS_KEY_REDACTED'),
]


def redact_text(value: str) -> str:
    for pattern, replacement in PATTERNS:
        value = pattern.sub(replacement, value)
    return value


def redact_data(value):
    if isinstance(value, dict):
        return {key: redact_data(item) for key, item in value.items()}
    if isinstance(value, list):
        return [redact_data(item) for item in value]
    if isinstance(value, str):
        return redact_text(value)
    return value


def write_audit_event(event_type: str, data: dict) -> None:
    if not Config.ENABLE_AUDIT_LOG:
        return

    os.makedirs('logs', exist_ok=True)

    raw_event = {
        'timestamp': datetime.now(timezone.utc).isoformat(),
        'event_type': event_type,
        'data': data,
    }

    if Config.ENABLE_RAW_AUDIT_LOG:
        with open(RAW_LOG_FILE, 'a', encoding='utf-8') as file:
            file.write(json.dumps(raw_event) + '\n')

    safe_event = {
        'timestamp': raw_event['timestamp'],
        'event_type': event_type,
        'data': redact_data(data),
    }

    with open(SAFE_LOG_FILE, 'a', encoding='utf-8') as file:
        file.write(json.dumps(safe_event) + '\n')
