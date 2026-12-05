"""Excerpts in the extractive answer end at a sentence end, not at an ordinal or a decimal point."""

from __future__ import annotations

from app.services.answerer import cut_excerpt

GERMAN = (
    "Vertragsbeginn: 1. September 2025. Mindestlaufzeit: 24 Monate, also bis zum 31. August 2027. "
    "Kündigungsfrist: Nach der Mindestlaufzeit ist der Vertrag mit einer Frist von einem Monat kündbar."
)


def test_a_short_text_is_kept_whole() -> None:
    assert cut_excerpt("Short. Text.", 500) == "Short. Text."


def test_an_ordinal_is_not_a_sentence_end() -> None:
    # The limit falls just after "31." (a day: German writes ordinals with a dot). The old cut stopped at
    # "bis zum 31."; the only real sentence end is in the first half, so the excerpt runs to the limit.
    limit = GERMAN.index("31.") + 10
    assert cut_excerpt(GERMAN, limit) == GERMAN[:limit] + "..."
    # "1. September" at the start is an ordinal too: a short limit after it does not cut there either
    assert cut_excerpt(GERMAN, 30) == GERMAN[:30] + "..."


def test_a_decimal_point_is_not_a_sentence_end() -> None:
    text = "The yearly service was done in October. Cost: EUR 164.50 for parts and labour, paid on the day."
    assert cut_excerpt(text, text.index("164.") + 6) == "The yearly service was done in October."


def test_a_year_or_amount_can_end_a_sentence() -> None:
    text = "The warranty runs until 2029. It needs a logged service every year, done by a registered firm."
    assert cut_excerpt(text, 50) == "The warranty runs until 2029."


def test_no_sentence_end_in_the_second_half_cuts_with_an_ellipsis() -> None:
    text = "A. " + "word " * 40
    assert cut_excerpt(text, 50) == text[:50] + "..."
