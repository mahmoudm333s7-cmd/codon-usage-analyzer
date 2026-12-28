"""NCBI translation tables supported by the codon usage analyzer.

Table 1: Standard. Table 2: Vertebrate mitochondrial. Table 11: Bacterial,
archaeal and plant plastid; its translation is standard but start codons differ.
The table IDs and supported start codons are explicit to avoid silently
applying the wrong organism-specific code.
"""

from .genetic_code import CODON_TABLE as STANDARD_TABLE

START_CODONS = {
    1: frozenset({"ATG"}),
    2: frozenset({"ATT", "ATC", "ATA", "ATG", "GTG"}),
    11: frozenset({"TTG", "CTG", "ATT", "ATC", "ATA", "ATG", "GTG"}),
}

def get_genetic_code(table_id=1):
    """Return (codon_to_amino_acid, start_codons) for a supported NCBI table."""
    if table_id not in START_CODONS:
        raise ValueError(f"unsupported genetic code table {table_id}; choose 1, 2 or 11")
    table = dict(STANDARD_TABLE)
    if table_id == 2:
        table.update({"ATA": "M", "TGA": "W", "AGA": "*", "AGG": "*"})
    return table, START_CODONS[table_id]

def sense_codons(table):
    return tuple(codon for codon, amino_acid in table.items() if amino_acid != "*")

def stop_codons(table):
    return tuple(sorted(codon for codon, amino_acid in table.items() if amino_acid == "*"))
