"""A small, deterministic policy-claim overlap checker."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "in", "is", "it", "of", "on", "or", "the", "to", "under", "with",
}


@dataclass(frozen=True)
class ClaimResult:
    claim: str
    label: str
    keyword_overlap: float
    number_match: bool


def split_claims(answer: str) -> list[str]:
    """Split on sentence punctuation and line breaks."""
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+|\n+", answer) if part.strip()]


def keywords(text: str) -> set[str]:
    return {word.lower() for word in re.findall(r"[A-Za-z]+", text) if word.lower() not in STOP_WORDS}


def numbers(text: str) -> set[str]:
    return set(re.findall(r"\b\d+(?:\.\d+)?%?\b", text))


def check_claim(claim: str, reference: str) -> ClaimResult:
    claim_words = keywords(claim)
    overlap = len(claim_words & keywords(reference)) / len(claim_words) if claim_words else 0.0
    claim_numbers = numbers(claim)
    reference_numbers = numbers(reference)
    number_match = not claim_numbers or claim_numbers <= reference_numbers

    if overlap >= 0.6 and number_match:
        label = "supported"
    elif overlap < 0.25 or (claim_numbers and not number_match):
        label = "unsupported"
    else:
        label = "in-between"
    return ClaimResult(claim, label, overlap, number_match)


def check_answer(reference: str, answer: str) -> list[ClaimResult]:
    return [check_claim(claim, reference) for claim in split_claims(answer)]


def main() -> None:
    parser = argparse.ArgumentParser(description="Check answer claims against a reference policy using word and number overlap.")
    parser.add_argument("--reference", required=True, help="Path to reference policy text")
    parser.add_argument("--answer", required=True, help="Path to AI answer text")
    args = parser.parse_args()
    with open(args.reference, encoding="utf-8") as file:
        reference = file.read()
    with open(args.answer, encoding="utf-8") as file:
        answer = file.read()
    for result in check_answer(reference, answer):
        print(f"[{result.label}] {result.claim} (keyword overlap: {result.keyword_overlap:.0%})")


if __name__ == "__main__":
    main()
