"""Counting codons and turning counts into usage statistics."""
from .genetic_code import CODON_TABLE as STANDARD_TABLE
from .genetic_codes import get_genetic_code, sense_codons, stop_codons

class CdsError(ValueError):
    """Raised when a sequence cannot be used as a coding sequence."""

def check_cds(sequence, genetic_code=1):
    """Return validation problems for a complete CDS under an NCBI table."""
    table, starts = get_genetic_code(genetic_code)
    stops = stop_codons(table)
    problems = []
    if not sequence:
        return ["sequence is empty"]
    sequence = sequence.upper()
    if set(sequence) - set("ACGT"):
        problems.append("contains bases other than A, C, G and T")
    if len(sequence) % 3 != 0:
        problems.append(f"length {len(sequence)} is not a multiple of 3")
    if sequence[:3] not in starts:
        problems.append(f"does not start with a valid start codon for table {genetic_code}")
    if sequence[-3:] not in stops:
        problems.append(f"does not end with a stop codon for table {genetic_code}")
    for position in range(0, len(sequence) - 3, 3):
        if sequence[position:position + 3] in stops:
            problems.append(f"has an internal stop codon at position {position + 1} ({sequence[position:position + 3]})")
            break
    return problems

def count_codons(sequences, codon_table=None):
    """Count codons using the supplied translation table (default: standard)."""
    table = codon_table or STANDARD_TABLE
    counts = {codon: 0 for codon in table}
    for sequence in sequences:
        sequence = sequence.upper()
        for position in range(0, len(sequence) - 2, 3):
            codon = sequence[position:position + 3]
            if codon in counts:
                counts[codon] += 1
    return counts

class CodonUsage:
    """Codon usage for coding sequences under a selected NCBI genetic code."""
    def __init__(self, sequences, label="", genetic_code=1):
        self.label = label
        self.genetic_code = genetic_code
        self.table, self.start_codons = get_genetic_code(genetic_code)
        self.sense_codons = sense_codons(self.table)
        self.stop_codons = stop_codons(self.table)
        self.synonymous_codons = {}
        for codon in self.sense_codons:
            self.synonymous_codons.setdefault(self.table[codon], []).append(codon)
        self.synonymous_codons = {aa: tuple(codons) for aa, codons in self.synonymous_codons.items()}
        self.sequence_count = len(sequences)
        self.counts = count_codons(sequences, self.table)
        self.stop_counts = {codon: self.counts[codon] for codon in self.stop_codons}
        self.total_codons = sum(self.counts[codon] for codon in self.sense_codons)
        self.gc3 = self._gc3()

    def _gc3(self):
        if self.total_codons == 0:
            return 0.0
        return sum(self.counts[c] for c in self.sense_codons if c[2] in "GC") / self.total_codons

    def per_thousand(self, codon):
        return self.counts[codon] / self.total_codons * 1000 if self.total_codons else 0.0

    def rscu(self, codon):
        amino_acid = self.table[codon]
        if amino_acid == "*":
            return 0.0
        family = self.synonymous_codons[amino_acid]
        family_total = sum(self.counts[sibling] for sibling in family)
        return self.counts[codon] / (family_total / len(family)) if family_total else 0.0

    def preferred_codon(self, amino_acid):
        family = self.synonymous_codons[amino_acid]
        best = max(family, key=lambda codon: self.counts[codon])
        return best if self.counts[best] > 0 else None

    def rows(self):
        return [{"codon": codon, "amino_acid": self.table[codon],
                 "count": self.counts[codon], "per_thousand": self.per_thousand(codon),
                 "rscu": self.rscu(codon)} for codon in self.sense_codons]
