"""The command line interface.

Two subcommands:

    single   codon usage and RSCU for one file of coding sequences
    compare  two files side by side, and the codons that differ most
"""

import argparse
import sys

from .compare import compare, count_favored
from .counts import CodonUsage, check_cds
from .fasta import FastaError, read_fasta
from .genetic_code import AMINO_ACID_NAMES


def build_parser():
    parser = argparse.ArgumentParser(
        prog="codon_usage.py",
        description="Codon usage, RSCU and GC3 for coding sequences, and a "
                    "side by side comparison of two organisms.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    single = subparsers.add_parser("single", help="codon usage for one set of coding sequences")
    single.add_argument("fasta", help="FASTA file of coding sequences")
    single.add_argument("--label", default="", help="name to print for this organism")\n    single.add_argument("--genetic-code", type=int, choices=(1, 2, 11), default=1, help="NCBI genetic code table (1=standard, 2=vertebrate mitochondrial, 11=bacterial/archaeal/plastid)")

    compare_parser = subparsers.add_parser(
        "compare", help="compare two sets of coding sequences"
    )
    compare_parser.add_argument("fasta_a", help="first FASTA file (organism A)")
    compare_parser.add_argument("fasta_b", help="second FASTA file (organism B)")
    compare_parser.add_argument(
        "--top", type=int, default=10, metavar="N",
        help="how many of the most different codons to show (default: 10)",
    )
    compare_parser.add_argument(
        "--full-table", action="store_true",
        help="print all 61 codons side by side, not just the top differences",
    )
    compare_parser.add_argument("--label-a", default="A", help="name for the first organism")
    compare_parser.add_argument("--label-b", default="B", help="name for the second organism")\n    compare_parser.add_argument("--genetic-code", type=int, choices=(1, 2, 11), default=1, help="NCBI genetic code table (1, 2 or 11)")
    return parser


def main(argv=None):
    """Run the tool. Returns 0 on success, 2 if the input cannot be used."""
    args = build_parser().parse_args(argv)
    if args.command == "single":
        return run_single(args)
    return run_compare(args)


def load_sequences(path, genetic_code=1):
    """Read a FASTA file, check every sequence, and return the usable ones.

    Sequences that fail a check are reported and skipped, because one broken
    record should not throw away a whole file.
    """
    try:
        records = read_fasta(path)
    except FastaError as error:
        print(f"error: {error}", file=sys.stderr)
        return None

    usable = []
    for record in records:
        problems = check_cds(record.sequence, genetic_code=genetic_code)
        if problems:
            print(f"skipped {record.name}: {'; '.join(problems)}", file=sys.stderr)
            continue
        usable.append(record)

    if not usable:
        print(f"error: {path} contains no usable coding sequences", file=sys.stderr)
        return None
    return usable


def run_single(args):
    records = load_sequences(args.fasta, args.genetic_code)
    if records is None:
        return 2

    usage = CodonUsage([record.sequence for record in records], label=args.label, genetic_code=args.genetic_code)
    label = args.label or args.fasta

    print(f"File      : {label}")
    print(f"Sequences : {len(records)}")
    print(f"Codons    : {usage.total_codons:,} sense codons")
    print(f"GC3       : {usage.gc3 * 100:.1f}% of codons end in G or C")
    stops = ", ".join(f"{codon} {usage.stop_counts[codon]:,}" for codon in usage.stop_counts)
    print(f"Stops     : {stops}")
    print()

    print("Codon usage")
    print("-" * 66)
    print(f"{'aa':<3} {'codon':<6} {'count':>8} {'per 1000':>9} {'RSCU':>6}  bar")
    rows = usage.rows()
    largest = max(row["per_thousand"] for row in rows) or 1.0
    for row in rows:
        bar = "#" * round(row["per_thousand"] / largest * 20)
        print(f"{row['amino_acid']:<3} {row['codon']:<6} {row['count']:>8,} "
              f"{row['per_thousand']:>9.2f} {row['rscu']:>6.2f}  {bar}")
    print()

    print("Preferred codon for each amino acid")
    print("-" * 66)
    for amino_acid in usage.synonymous_codons:
        codon = usage.preferred_codon(amino_acid)
        if codon is None:
            continue
        print(f"{amino_acid}  {AMINO_ACID_NAMES[amino_acid]:<15} {codon}  "
              f"RSCU {usage.rscu(codon):.2f}")
    return 0


def run_compare(args):
    if args.top < 1:
        print("error: --top must be at least 1", file=sys.stderr)
        return 2

    records_a = load_sequences(args.fasta_a, args.genetic_code)
    if records_a is None:
        return 2
    records_b = load_sequences(args.fasta_b, args.genetic_code)
    if records_b is None:
        return 2

    usage_a = CodonUsage([record.sequence for record in records_a], label=args.label_a, genetic_code=args.genetic_code)
    usage_b = CodonUsage([record.sequence for record in records_b], label=args.label_b, genetic_code=args.genetic_code)

    for name, path, usage in (("A", args.fasta_a, usage_a), ("B", args.fasta_b, usage_b)):
        print(f"{name}: {path}")
        print(f"   {usage.sequence_count} sequences, {usage.total_codons:,} sense codons, "
              f"GC3 {usage.gc3 * 100:.1f}%")
    print()

    differences = compare(usage_a, usage_b)
    print(f"Largest differences (per 1000 codons), top {min(args.top, len(differences))}")
    print("-" * 66)
    print(f"{'codon':<6} {'aa':<3} {'A':>8} {'B':>8} {'A - B':>8}  used more by")
    for row in differences[:args.top]:
        print(f"{row.codon:<6} {row.amino_acid:<3} {row.per_thousand_a:>8.2f} "
              f"{row.per_thousand_b:>8.2f} {row.difference:>+8.2f}  {row.favored_by}")
    print()

    if args.full_table:
        print("All codons side by side (per 1000 codons)")
        print("-" * 66)
        print(f"{'codon':<6} {'aa':<3} {'A':>8} {'B':>8} {'A - B':>8}  used more by")
        for row in sorted(differences, key=lambda row: row.codon):
            print(f"{row.codon:<6} {row.amino_acid:<3} {row.per_thousand_a:>8.2f} "
                  f"{row.per_thousand_b:>8.2f} {row.difference:>+8.2f}  {row.favored_by}")
        print()

    favored_a, favored_b = count_favored(differences)
    print("Summary")
    print("-" * 66)
    print(f"Codons used more by A: {favored_a} of {len(differences)}")
    print(f"Codons used more by B: {favored_b} of {len(differences)}")
    print(f"GC3: A {usage_a.gc3 * 100:.1f}%  B {usage_b.gc3 * 100:.1f}%  "
          f"difference {(usage_a.gc3 - usage_b.gc3) * 100:+.1f} points")
    return 0
