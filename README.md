# Codon usage analyzer

Computes codon usage and RSCU (relative synonymous codon usage) for a set of
coding sequences, and compares two organisms side by side: frequency table,
GC3, and the codons that differ most.

Python standard library only.

## Run it

Codon usage for one organism:

```bash
python codon_usage.py single sample_data/ecoli_sample.fasta
```

Two organisms side by side:

```bash
python codon_usage.py compare sample_data/ecoli_sample.fasta \
    sample_data/human_sample.fasta --top 10
```

Add `--full-table` to print all 61 sense codons instead of only the top
differences.

## What the output means

```
File      : sample_data/ecoli_sample.fasta
Sequences : 100
Codons    : 35,545 sense codons
GC3       : 56.3% of codons end in G or C
Stops     : TAA 78, TAG 2, TGA 20

aa  codon     count  per 1000   RSCU  bar
F   TTT         738     20.76   1.16  ########
F   TTC         531     14.94   0.84  ######
```

* `aa` is the amino acid, as a one letter code.
* `count` is how often the codon appears in the whole file.
* `per 1000` is the count divided by the number of sense codons, times 1000.
  It lets files of different size be compared.
* `RSCU` is the count divided by the average count for the other codons of the
  same amino acid. `1.00` means the codon is used exactly as often as its
  siblings, above 1 means it is preferred, below 1 means it is avoided. RSCU
  is the number to read if you care about codon bias rather than amino acid
  composition.
* `GC3` is the share of codons whose third base is G or C. It is a quick
  summary of codon bias, because third positions are usually synonymous.
* Stop codons are counted separately, so they never enter `per 1000` or RSCU.

## Example comparison: E. coli vs human

```
A: sample_data/ecoli_sample.fasta
   100 sequences, 35,545 sense codons, GC3 56.3%
B: sample_data/human_sample.fasta
   51 sequences, 29,612 sense codons, GC3 58.8%

codon  aa         A        B    A - B  used more by
GCG    A      36.29     5.77   +30.52  A
AAG    K      10.32    38.73   -28.41  B
GAG    E      18.26    42.38   -24.12  B
CCG    P      26.22     3.71   +22.51  A
CGT    R      22.59     5.34   +17.26  A
CCC    P       5.54    21.17   -15.63  B
```

This is the expected biology. *E. coli* prefers codons ending in G or C for
alanine, proline and arginine (GCG, CCG, CGT), while human genes prefer the
G-ending lysine and glutamate codons (AAG, GAG) and CCC for proline. The two
organisms also use different stop codons: TAA dominates in the *E. coli* sample
(78 of 100 genes) while human genes use TGA more often.

## Sample data

`sample_data/ecoli_sample.fasta` is 100 *E. coli* K-12 coding sequences and
`sample_data/human_sample.fasta` is 51 human RefSeq coding sequences. Both come
from NCBI Nucleotide; `sample_data/PROVENANCE.md` lists the exact record behind
every sequence.

## Limits worth knowing

* The sample sets are small (100 and 51 genes), so the frequencies are an
  estimate of each organism's codon usage, not the definitive table. Real
  analyses use thousands of genes.
* Only the standard genetic code (NCBI table 1) is supported. Mitochondria and
  some bacteria use alternatives.
* Sequences that fail the coding sequence checks (length not a multiple of
  three, internal stop, no start or stop codon) are reported on stderr and
  skipped rather than silently skewing the counts.

## Tests

```bash
python -m pytest tests -q
```

35 tests.

## Layout

```
codon_usage.py                 command line entry point
codonusage/fasta.py            reading FASTA files
codonusage/genetic_code.py     the genetic code and synonymous codon groups
codonusage/counts.py           counting, GC3, RSCU
codonusage/compare.py          comparing two organisms
codonusage/cli.py              argument parsing and printing
tests/                         unit tests
sample_data/                   E. coli and human coding sequences, plus provenance
```

## Genetic code tables

The CLI supports three explicit NCBI translation tables:

- `--genetic-code 1`: Standard nuclear code (default).
- `--genetic-code 2`: Vertebrate mitochondrial code (including ATA=M, TGA=W, AGA/AGG=stop).
- `--genetic-code 11`: Bacterial, archaeal and plant plastid code; translation is standard but alternative initiation codons are accepted.

Example:

```bash
python codon_usage.py single sample_data/ecoli_sample.fasta --genetic-code 11
python codon_usage.py compare sample_data/ecoli_sample.fasta sample_data/human_sample.fasta --genetic-code 1
```

Choose the table that matches the biological source. The analyzer does not infer organism or compartment from a FASTA header. Comparisons calculated under different tables are rejected.

