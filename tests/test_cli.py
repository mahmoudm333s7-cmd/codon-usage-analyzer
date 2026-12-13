"""Tests for the command line interface."""

from pathlib import Path

from codonusage.cli import main

SAMPLE_DIR = Path(__file__).resolve().parent.parent / "sample_data"
ECOLI = str(SAMPLE_DIR / "ecoli_sample.fasta")
HUMAN = str(SAMPLE_DIR / "human_sample.fasta")


def test_single_reports_usage(capsys):
    exit_code = main(["single", ECOLI])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "GC3" in output
    assert "Codon usage" in output
    assert "Preferred codon for each amino acid" in output


def test_compare_reports_differences(capsys):
    exit_code = main(["compare", ECOLI, HUMAN, "--top", "5"])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "Largest differences" in output
    assert "Summary" in output
    assert output.count("\n") > 10


def test_compare_full_table(capsys):
    exit_code = main(["compare", ECOLI, HUMAN, "--full-table"])
    output = capsys.readouterr().out
    assert exit_code == 0
    assert "All codons side by side" in output


def test_missing_file_is_reported(capsys):
    exit_code = main(["single", "/no/such/file.fasta"])
    assert exit_code == 2
    assert "cannot read" in capsys.readouterr().err


def test_top_must_be_positive(capsys):
    exit_code = main(["compare", ECOLI, HUMAN, "--top", "0"])
    assert exit_code == 2
    assert "at least 1" in capsys.readouterr().err


def test_bad_sequences_are_skipped_with_a_message(tmp_path, capsys):
    bad = tmp_path / "bad.fasta"
    bad.write_text(">good\nATGAAATAA\n>broken\nATGAAA\n")
    exit_code = main(["single", str(bad)])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert "skipped broken" in captured.err
    assert "Sequences : 1" in captured.out
