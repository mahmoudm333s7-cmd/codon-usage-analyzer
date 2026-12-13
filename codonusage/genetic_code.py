"""The standard genetic code (NCBI translation table 1) and codon groups."""


BASES = "TCAG"
AMINO_ACIDS = (
    "FFLLSSSSYY**CC*W"   # first base T
    "LLLLPPPPHHQQRRRR"   # first base C
    "IIIMTTTTNNKKSSRR"   # first base A
    "VVVVAAAADDEEGGGG"   # first base G
)


def _build_codon_table():
    """Build {'ATG': 'M', 'TAA': '*', ...} from the strings above."""
    table = {}
    index = 0
    for first in BASES:
        for second in BASES:
            for third in BASES:
                table[first + second + third] = AMINO_ACIDS[index]
                index += 1
    return table


CODON_TABLE = _build_codon_table()

STOP_CODONS = tuple(sorted(codon for codon, letter in CODON_TABLE.items() if letter == "*"))

# All 61 sense codons, in the order they are printed in the genetic code table.
SENSE_CODONS = tuple(codon for codon in CODON_TABLE if CODON_TABLE[codon] != "*")

AMINO_ACID_NAMES = {
    "A": "Alanine", "R": "Arginine", "N": "Asparagine", "D": "Aspartate",
    "C": "Cysteine", "Q": "Glutamine", "E": "Glutamate", "G": "Glycine",
    "H": "Histidine", "I": "Isoleucine", "L": "Leucine", "K": "Lysine",
    "M": "Methionine", "F": "Phenylalanine", "P": "Proline", "S": "Serine",
    "T": "Threonine", "W": "Tryptophan", "Y": "Tyrosine", "V": "Valine",
}


def _build_synonymous_groups():
    """Group sense codons by the amino acid they encode."""
    groups = {}
    for codon in SENSE_CODONS:
        groups.setdefault(CODON_TABLE[codon], []).append(codon)
    return {amino_acid: tuple(codons) for amino_acid, codons in groups.items()}


SYNONYMOUS_CODONS = _build_synonymous_groups()


def codons_for(amino_acid):
    """Return the codons that encode one amino acid, e.g. all six for leucine."""
    return SYNONYMOUS_CODONS[amino_acid]
