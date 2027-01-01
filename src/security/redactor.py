"""Context redactor for agent isolation (v274 — further expanded patterns)."""

import re
from typing import Any, Dict


class ContextRedactor:
    """Redacts sensitive patterns from snapshots before agent consumption."""

    PATTERNS = [
        (re.compile(r"sk-[a-zA-Z0-9]{20,}"), "[REDACTED_OPENAI_KEY]"),
        (re.compile(r"AKIA[0-9A-Z]{16}"), "[REDACTED_AWS_KEY]"),
        (re.compile(r"eyJ[a-zA-Z0-9_-]{10,}\.[a-zA-Z0-9_-]{10,}\.[a-zA-Z0-9_-]{10,}"), "[REDACTED_JWT]"),
        (re.compile(r"-----BEGIN [A-Z ]+PRIVATE KEY-----"), "[REDACTED_PEM]"),
        (re.compile(r"eyJ0eXAiOiJKV1Qi[a-zA-Z0-9_-]{20,}"), "[REDACTED_AZURE_TOKEN]"),
        (re.compile(r"k8s-[a-z0-9-]{20,}"), "[REDACTED_K8S_SECRET]"),
        (re.compile(r"-----BEGIN OPENSSH PRIVATE KEY-----"), "[REDACTED_SSH_KEY]"),
        (re.compile(r"0x[a-fA-F0-9]{64}"), "[REDACTED_ETH_PRIVATE_KEY]"),
        (re.compile(r"[A-Za-z0-9]{32,}"), "[REDACTED_POSSIBLE_API_KEY]"),
        # Expanded exchange and secret patterns
        (re.compile(r"binance[_-]?api[_-]?key", re.I), "[REDACTED_EXCHANGE_KEY]"),
        (re.compile(r"bybit[_-]?secret", re.I), "[REDACTED_EXCHANGE_SECRET]"),
        (re.compile(r"okx[_-]?passphrase", re.I), "[REDACTED_EXCHANGE_PASSPHRASE]"),
        (re.compile(r"aws_secret_access_key", re.I), "[REDACTED_AWS_SECRET]"),
        (re.compile(r"[0-9]{8,}:[A-Za-z0-9_-]{30,}"), "[REDACTED_TELEGRAM_BOT_TOKEN]"),
        (re.compile(r"https://discord(?:app)?\.com/api/webhooks/[0-9]+/[A-Za-z0-9_-]+"), "[REDACTED_DISCORD_WEBHOOK]"),
        (re.compile(r"[a-fA-F0-9]{64}"), "[REDACTED_HEX_PRIVATE_KEY]"),
        # v270 additions: Solana, more exchanges, generic high-entropy
        (re.compile(r"[1-9A-HJ-NP-Za-km-z]{40,88}"), "[REDACTED_SOLANA_OR_BASE58_KEY]"),
        (re.compile(r"kraken[_-]?api[_-]?key", re.I), "[REDACTED_EXCHANGE_KEY]"),
        (re.compile(r"coinbase[_-]?api[_-]?secret", re.I), "[REDACTED_EXCHANGE_SECRET]"),
        (re.compile(r"password[=:]\s*\S+", re.I), "[REDACTED_PASSWORD]"),
        # v271 additions: mnemonic stubs, session cookies, more key formats
        (re.compile(r"\b(?:abandon|ability|able|about|above|absent|absorb|abstract|absurd|abuse)\b(?:\s+\w+){11,23}", re.I), "[REDACTED_MNEMONIC_STUB]"),
        (re.compile(r"session[_-]?id[=:]\s*[A-Za-z0-9_-]{20,}", re.I), "[REDACTED_SESSION_COOKIE]"),
        (re.compile(r"[A-Za-z0-9+/]{40,}={0,2}"), "[REDACTED_BASE64_HIGH_ENTROPY]"),
        # v272 additions: more exchanges, additional token patterns
        (re.compile(r"kucoin[_-]?api[_-]?key", re.I), "[REDACTED_EXCHANGE_KEY]"),
        (re.compile(r"gate[_-]?io[_-]?secret", re.I), "[REDACTED_EXCHANGE_SECRET]"),
        (re.compile(r"session[_-]?token[=:]\s*[A-Za-z0-9_-]{16,}", re.I), "[REDACTED_SESSION_TOKEN]"),
        # v273 additions: additional exchanges, wallet formats, more private key variants
        (re.compile(r"bitget[_-]?api[_-]?key", re.I), "[REDACTED_EXCHANGE_KEY]"),
        (re.compile(r"htx[_-]?secret|huobi[_-]?secret", re.I), "[REDACTED_EXCHANGE_SECRET]"),
        (re.compile(r"[13][a-km-zA-HJ-NP-Z1-9]{25,34}"), "[REDACTED_BTC_ADDRESS_OR_KEY]"),  # careful, may over-redact addresses
        (re.compile(r"L[a-zA-Z0-9]{51}"), "[REDACTED_LITECOIN_OR_WIF_KEY]"),
        (re.compile(r"xprv[a-zA-Z0-9]{100,}"), "[REDACTED_EXTENDED_PRIVATE_KEY]"),
        # v274 additions: more exchanges (MEXC, BingX, futures), GitHub PAT, additional key formats
        (re.compile(r"mexc[_-]?api[_-]?key|mexc[_-]?secret", re.I), "[REDACTED_EXCHANGE_KEY]"),
        (re.compile(r"bingx[_-]?api[_-]?key|bingx[_-]?secret", re.I), "[REDACTED_EXCHANGE_KEY]"),
        (re.compile(r"binance[_-]?futures[_-]?key|futures[_-]?api[_-]?secret", re.I), "[REDACTED_EXCHANGE_KEY]"),
        (re.compile(r"ghp_[a-zA-Z0-9]{36}"), "[REDACTED_GITHUB_PAT]"),
        (re.compile(r"github_pat_[a-zA-Z0-9_]{20,}"), "[REDACTED_GITHUB_PAT]"),
        (re.compile(r"5[HJK][1-9A-HJ-NP-Za-km-z]{49,51}"), "[REDACTED_WIF_PRIVATE_KEY]"),  # additional WIF variants
    ]

    def redact(self, data: Any) -> Any:
        if isinstance(data, dict):
            return {k: self.redact(v) for k, v in data.items() if not k.lower().endswith(("key", "secret", "token", "password", "private", "passphrase", "apikey"))}
        if isinstance(data, str):
            for pattern, replacement in self.PATTERNS:
                data = pattern.sub(replacement, data)
            return data
        if isinstance(data, list):
            return [self.redact(item) for item in data]
        return data
