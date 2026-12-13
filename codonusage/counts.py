"""Counting codons and turning the counts into usage numbers.

Three numbers are reported for every codon:

count           how often the codon appears
per 1000        count divided by the number of sense codons, times 1000
RSCU            relative synonymous codon usage: 1.0 means the codon is used as
                often as the other codons for the same amino acid, above 1.0
                means it is preferred

RSCU = observed count / (total counts for that amino acid / number of codons
for that amino acid). It is useful because it removes the effect of amino acid
composition: a rare amino acid and a common one can be compared fairly.
"""

from .genetic_code import CODON_TABLE, SENSE_CODONS, STOP_CODONS, SYNONYMOUS_CODONS


class CdsError(ValueError):
    """Raised when a sequence cannot be used as a coding sequence."""


def check_cds(sequence):
    """Return a list of problems that stop a sequence being a clean coding sequence.

    An empty list means the sequence passed every check.
    """
    problems = []
    if not sequence:
        return ["sequence is empty"]
    if set(sequence) - set("ACGT"):
        problems.append("contains bases other than A, C, G and T")
    if len(sequence) % 3 != 0:
        problems.append(f"length {len(sequence)} is not a multiple of 3")
    if not sequence.startswith("ATG"):
        problems.append("does not start with a start codon (ATG)")
    if sequence[-3:] not in STOP_CODONS:
        problems.append("does not end with a stop codon")
    for position in range(0, len(sequence) - 3, 3):
        if sequence[position:position + 3] in STOP_CODONS:
            problems.append(
                f"has an internal stop codon at position {position + 1} "
                f"({sequence[position:position + 3]})"
            )
            break
    return problems


def count_codons(sequences):
    """Count every codon in a list of coding sequences.

    Returns a dict with a count for all 64 codons, including the three stop
    codons, so callers never have to check whether a key exists.
    """
    counts = {codon: 0 for codon in CODON_TABLE}
    for sequence in sequences:
        for position in range(0, len(sequence) - 2, 3):
            codon = sequence[position:position + 3]
            if codon in counts:
                counts[codon] += 1
    return counts


class CodonUsage:
    """Codon usage for a set of coding sequences."""

    def __init__(self, sequences, label=""):
        self.label = label
        self.sequence_count = len(sequences)
        self.counts = count_codons(sequences)
        self.stop_counts = {codon: self.counts[codon] for codon in STOP_CODONS}
        self.total_codons = sum(self.counts[codon] for codon in SENSE_CODONS)
        self.gc3 = self._gc3()

    def _gc3(self):
        """Fraction of sense codons whose third base is G or C."""
        if self.total_codons == 0:
            return 0.0
        gc3_codons = sum(
            self.counts[codon] for codon in SENSE_CODONS if codon[2] in "GC"
        )
        return gc3_codons / self.total_codons

    def per_thousand(self, codon):
        """How often this codon appears per 1000 sense codons."""
        if self.total_codons == 0:
            return 0.0
        return self.counts[codon] / self.total_codons * 1000

    def rscu(self, codon):
        """Relative synonymous codon usage for one codon."""
        amino_acid = CODON_TABLE[codon]
        if amino_acid == "*":
            return 0.0
        family = SYNONYMOUS_CODONS[amino_acid]
        family_total = sum(self.counts[sibling] for sibling in family)
        if family_total == 0:
            return 0.0
        return self.counts[codon] / (family_total / len(family))

    def preferred_codon(self, amino_acid):
        """The codon this organism uses most for one amino acid, or None."""
        family = SYNONYMOUS_CODONS[amino_acid]
        best = max(family, key=lambda codon: self.counts[codon])
        return best if self.counts[best] > 0 else None

    def rows(self):
        """One row per sense codon, ready for printing or writing to a file."""
        rows = []
        for codon in SENSE_CODONS:
            rows.append({
                "codon": codon,
                "amino_acid": CODON_TABLE[codon],
                "count": self.counts[codon],
                "per_thousand": self.per_thousand(codon),
                "rscu": self.rscu(codon),
            })
        return rows
