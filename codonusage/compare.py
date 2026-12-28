"""Compare the codon usage of two organisms."""

from dataclasses import dataclass




@dataclass
class CodonDifference:
    """One codon, its frequency in each organism, and who uses it more."""

    codon: str
    amino_acid: str
    per_thousand_a: float
    per_thousand_b: float

    @property
    def difference(self):
        """Frequency in A minus frequency in B, per 1000 codons."""
        return self.per_thousand_a - self.per_thousand_b

    @property
    def favored_by(self):
        """'A', 'B', or 'equal'."""
        if abs(self.difference) < 0.005:
            return "equal"
        return "A" if self.difference > 0 else "B"


def compare(usage_a, usage_b, top=None):
    """Return the codons that differ most between two CodonUsage objects.

    Codons are ordered by the absolute difference in frequency per 1000
    codons, largest first. `top` limits how many rows come back.
    """
    if usage_a.genetic_code != usage_b.genetic_code:\n        raise ValueError("cannot compare codon usage calculated with different genetic code tables")\n    differences = [
        CodonDifference(
            codon=codon,
            amino_acid=usage_a.table[codon],
            per_thousand_a=usage_a.per_thousand(codon),
            per_thousand_b=usage_b.per_thousand(codon),
        )
        for codon in usage_a.sense_codons
    ]
    differences.sort(key=lambda row: abs(row.difference), reverse=True)
    if top is not None:
        return differences[:top]
    return differences


def count_favored(differences):
    """Count how many codons each organism uses more often."""
    favored_a = sum(1 for row in differences if row.favored_by == "A")
    favored_b = sum(1 for row in differences if row.favored_by == "B")
    return favored_a, favored_b
