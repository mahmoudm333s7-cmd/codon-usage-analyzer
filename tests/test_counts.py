"""Tests for codon counting, GC3 and RSCU."""

import pytest

from codonusage.counts import CodonUsage, check_cds, count_codons

VALID = "ATGAAACCCGGGTTTTAA"


def test_count_codons_counts_every_codon():
    counts = count_codons(["ATGTTTTAA"])
    assert counts["ATG"] == 1
    assert counts["TTT"] == 1
    assert counts["TAA"] == 1
    assert counts["GGG"] == 0
    assert len(counts) == 64


def test_total_codons_excludes_stops():
    usage = CodonUsage([VALID])
    # ATG AAA CCC GGG TTT = five sense codons, TAA is the stop.
    assert usage.total_codons == 5
    assert usage.stop_counts["TAA"] == 1


def test_per_thousand_adds_up_to_1000():
    usage = CodonUsage(["ATGAAACCCGGGTTTTAA"])
    total = sum(usage.per_thousand(codon) for codon in usage.counts if codon not in ("TAA", "TAG", "TGA"))
    assert total == pytest.approx(1000.0)


def test_per_thousand_uses_sense_codons_only():
    usage = CodonUsage(["ATGAAACCCGGGTTTTAA"])
    assert usage.per_thousand("ATG") == pytest.approx(200.0)


def test_rscu_of_a_preferred_codon():
    # Six leucines, all CTG, so CTG is used six times more than an average
    # leucine codon would be.
    usage = CodonUsage(["ATG" + "CTG" * 6 + "TAA"])
    assert usage.rscu("CTG") == pytest.approx(6.0)
    assert usage.rscu("TTA") == pytest.approx(0.0)


def test_rscu_of_a_single_codon_amino_acid_is_one():
    usage = CodonUsage(["ATGAAATAA"])
    assert usage.rscu("ATG") == pytest.approx(1.0)


def test_gc3_counts_third_positions():
    # ATG ends in G (counts), TTT ends in T (does not), TAA is a stop.
    usage = CodonUsage(["ATGTTTTAA"])
    assert usage.gc3 == pytest.approx(0.5)


def test_gc3_of_an_all_gc3_sequence():
    usage = CodonUsage(["ATGCCCTAA"])
    assert usage.gc3 == pytest.approx(1.0)


def test_preferred_codon():
    usage = CodonUsage(["ATG" + "CTG" * 6 + "TAA"])
    assert usage.preferred_codon("L") == "CTG"


def test_rows_cover_all_sense_codons():
    usage = CodonUsage([VALID])
    rows = usage.rows()
    assert len(rows) == 61
    assert {"codon", "amino_acid", "count", "per_thousand", "rscu"} == set(rows[0])


def test_check_cds_accepts_a_clean_sequence():
    assert check_cds("ATGAAATAA") == []


def test_check_cds_rejects_length_not_multiple_of_three():
    problems = check_cds("ATGAAAAATAA")
    assert any("multiple of 3" in problem for problem in problems)


def test_check_cds_rejects_missing_start_codon():
    problems = check_cds("CCCAAATAA")
    assert any("start codon" in problem for problem in problems)


def test_check_cds_rejects_missing_stop_codon():
    problems = check_cds("ATGAAACCC")
    assert any("stop codon" in problem for problem in problems)


def test_check_cds_rejects_internal_stop():
    problems = check_cds("ATGTAACCCAAATAA")
    assert any("internal stop" in problem for problem in problems)


def test_check_cds_rejects_non_acgt():
    problems = check_cds("ATGNNNTAA")
    assert any("other than A, C, G and T" in problem for problem in problems)
