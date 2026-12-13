#!/usr/bin/env python3
"""Command line entry point for the codon usage analyzer.

Examples:
    python codon_usage.py single sample_data/ecoli_sample.fasta
    python codon_usage.py compare sample_data/ecoli_sample.fasta \
        sample_data/human_sample.fasta --top 10
"""

import sys

from codonusage.cli import main

if __name__ == "__main__":
    sys.exit(main())
