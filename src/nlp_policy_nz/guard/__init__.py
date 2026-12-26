"""
Māori Language Guard Module.

Validates and enforces correct Māori language usage and orthographic conventions
within the NLP preprocessing pipeline for New Zealand legislative and parliamentary texts.
"""

from __future__ import annotations

from nlp_policy_nz.guard.normalizer import (
    MACRON_MAP,
    is_macronized,
    normalize_text,
    preserve_macrons,
)

_TOKENIZER_EXPORTS = {
    "TE_REO_LEXICAL_ATOM_SET",
    "TE_REO_PREFIXES",
    "build_tokenizer_exceptions",
    "create_maori_guard_component",
}

_LANGUAGE_EXPORTS = {"LanguageIdentifier", "LanguageResult"}

__all__: list[str] = [
    "MACRON_MAP",
    "TE_REO_LEXICAL_ATOM_SET",
    "TE_REO_PREFIXES",
    "LanguageIdentifier",
    "LanguageResult",
    "build_tokenizer_exceptions",
    "create_maori_guard_component",
    "is_macronized",
    "normalize_text",
    "preserve_macrons",
]


def __getattr__(name: str) -> object:
    """Load the tokenizer and language detector independently."""
    if name in _TOKENIZER_EXPORTS:
        from nlp_policy_nz.guard import tokenizer_exceptions

        return getattr(tokenizer_exceptions, name)
    if name in _LANGUAGE_EXPORTS:
        from nlp_policy_nz.guard.language_id import LanguageIdentifier, LanguageResult

        return {
            "LanguageIdentifier": LanguageIdentifier,
            "LanguageResult": LanguageResult,
        }[name]
    raise AttributeError(name)
