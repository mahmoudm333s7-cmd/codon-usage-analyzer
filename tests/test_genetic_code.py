"""Tests for the genetic code tables."""

from codonusage.genetic_code import (
    AMINO_ACID_NAMES,
    CODON_TABLE,
    SENSE_CODONS,
    STOP_CODONS,
    SYNONYMOUS_CODONS,
    codons_for,
)


def test_there_are_64_codons():
    assert len(CODON_TABLE) == 64


def test_there_are_three_stop_codons():
    assert STOP_CODONS == ("TAA", "TAG", "TGA")


def test_61_sense_codons():
    assert len(SENSE_CODONS) == 61


def test_20_amino_acids_are_used():
    assert len(SYNONYMOUS_CODONS) == 20
    assert len(AMINO_ACID_NAMES) == 20


def test_codon_spot_checks():
    assert CODON_TABLE["ATG"] == "M"
    assert CODON_TABLE["TGG"] == "W"
    assert CODON_TABLE["GCT"] == "A"
    assert CODON_TABLE["TAA"] == "*"


def test_leucine_has_six_codons():
    assert set(codons_for("L")) == {"TTA", "TTG", "CTT", "CTC", "CTA", "CTG"}


def test_methionine_and_tryptophan_have_one_codon_each():
    assert codons_for("M") == ("ATG",)
    assert codons_for("W") == ("TGG",)


def test_every_sense_codon_belongs_to_exactly_one_amino_acid():
    listed = [codon for codons in SYNONYMOUS_CODONS.values() for codon in codons]
    assert sorted(listed) == sorted(SENSE_CODONS)
