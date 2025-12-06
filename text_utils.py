import re

EMAIL_REPLACEMENT = "[EMAIL_REDACTED]"
PHONE_REPLACEMENT = "[PHONE_REDACTED]"

# Simple email regex
_email_re = re.compile(r"[\w\.-]+@[\w\.-]+\.[A-Za-z]{2,}")
# Phone regex: matches sequences of digits with common separators, international +, parentheses
_phone_re = re.compile(r"\+?\d[\d\-\s\(\)]{6,}\d")


def mask_pii(text: str) -> str:
    """Mask emails and phone numbers found in `text`.

    Replaces email addresses with `[EMAIL_REDACTED]` and phone-like patterns with
    `[PHONE_REDACTED]` to avoid sending PII to external LLMs.
    """
    if not text:
        return text

    # Replace emails first
    text = _email_re.sub(EMAIL_REPLACEMENT, text)
    # Replace phone-like patterns
    text = _phone_re.sub(PHONE_REPLACEMENT, text)

    return text
