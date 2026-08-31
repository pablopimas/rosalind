"""
This section contains the Bioinformatics Stronghold-solved problems from:
https://rosalind.info/problems/list-view/
To have context of the comments, see the functions from the bioinformatics_stronghold package
"""

from bioinformatics_stronghold.functions import *
from utils.functions import *
from assets.variables import *

# DNA sequence validation: 1. Uppercase 2. Only nucleotides
validate_seq(dna_seq_1)

# Nucleotide count: A, C, G, T
print(count_char_occurrence(dna_seq_2, dna_nt))

# Convert DNA to RNA
print(dna_to_rna(dna_seq_2))
