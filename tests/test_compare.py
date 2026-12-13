"""Tests for comparing two organisms."""

import pytest

from codonusage.compare import CodonDifference, compare, count_favored
from codonusage.counts import CodonUsage


def test_the_biggest_difference_comes_first():
    # A uses AAA for lysine, B uses AAG.
    usage_a = CodonUsage(["ATG" + "AAA" * 10 + "TAA"])
    usage_b = CodonUsage(["ATG" + "AAG" * 10 + "TAA"])
    differences = compare(usage_a, usage_b)
    assert differences[0].codon in ("AAA", "AAG")
    assert abs(differences[0].difference) > 800


def test_difference_sign_and_favored_by():
    row = CodonDifference(codon="AAA", amino_acid="K", per_thousand_a=40.0, per_thousand_b=10.0)
    assert row.difference == pytest.approx(30.0)
    assert row.favored_by == "A"

    row = CodonDifference(codon="AAA", amino_acid="K", per_thousand_a=10.0, per_thousand_b=40.0)
    assert row.favored_by == "B"

    row = CodonDifference(codon="AAA", amino_acid="K", per_thousand_a=10.0, per_thousand_b=10.0)
    assert row.favored_by == "equal"


def test_top_limits_the_number_of_rows():
    usage_a = CodonUsage(["ATG" + "AAA" * 10 + "TAA"])
    usage_b = CodonUsage(["ATG" + "AAG" * 10 + "TAA"])
    assert len(compare(usage_a, usage_b, top=5)) == 5


def test_compare_returns_all_61_codons():
    usage_a = CodonUsage(["ATGAAACCCGGGTTTTAA"])
    usage_b = CodonUsage(["ATGAAACCCGGGTTTTAA"])
    assert len(compare(usage_a, usage_b)) == 61


def test_identical_usage_has_no_favored_codons():
    usage = CodonUsage(["ATGAAACCCGGGTTTTAA"])
    favored_a, favored_b = count_favored(compare(usage, usage))
    assert (favored_a, favored_b) == (0, 0)
