"""Regression tests for alternative NCBI translation tables."""
import pytest
from codonusage.counts import CodonUsage, check_cds
from codonusage.genetic_codes import get_genetic_code

def test_standard_table_keeps_tga_as_stop():
    table, _ = get_genetic_code(1)
    assert table["TGA"] == "*"

def test_vertebrate_mitochondrial_table_changes_four_codons():
    table, starts = get_genetic_code(2)
    assert table["ATA"] == "M"
    assert table["TGA"] == "W"
    assert table["AGA"] == table["AGG"] == "*"
    assert {"ATT", "ATC", "ATA", "ATG", "GTG"} <= starts

def test_bacterial_table_accepts_alternative_start():
    assert check_cds("GTGAAATAA", genetic_code=11) == []

def test_mitochondrial_cds_uses_table_specific_stop():
    assert check_cds("ATATGATAG", genetic_code=2) == []

def test_usage_counts_table_specific_sense_and_stop_codons():
    usage = CodonUsage(["ATATGATAG"], genetic_code=2)
    assert usage.table["ATA"] == "M"
    assert usage.table["TGA"] == "W"
    assert usage.stop_counts["TAG"] == 1
    assert usage.total_codons == 2

def test_comparison_rejects_mixed_genetic_codes():
    from codonusage.compare import compare
    standard = CodonUsage(["ATGAAATAA"], genetic_code=1)
    mito = CodonUsage(["ATGAAATAA"], genetic_code=2)
    with pytest.raises(ValueError, match="different genetic code"):
        compare(standard, mito)

def test_unsupported_table_fails_loudly():
    with pytest.raises(ValueError, match="unsupported"):
        CodonUsage(["ATGAAATAA"], genetic_code=999)
