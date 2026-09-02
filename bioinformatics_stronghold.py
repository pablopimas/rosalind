"""
This section contains the Bioinformatics Stronghold-solved problems from:
https://rosalind.info/problems/list-view/
To have context of the comments, see the functions from the bioinformatics_stronghold package
"""

from bioinformatics_stronghold.functions import *
from utils.functions import *
from assets.variables import *
from timeit import timeit

# DNA sequence validation
# This is not a problem solution, just a test function
validate_seq(dna_seq_1)

# 1
print('1 DNA-counting nucleotides: A, C, G, T ')
count_char_occurrence(dna_seq_2, dna_nt)

# 2
print('2 RNA transcribing DNA into RNA')
print(dna_to_rna(dna_seq_2))

# 3
print('3 REVC complementing a strand of DNA')
print(reverse_seq('AAAACCCGGT'))

# 4
print('4 FIB Rabbits and Recurrence Relations')
print(dynamic_progression(5, 3))

print('Recurrence vs. dynamic time comparison')
rec_t = timeit(lambda: recurrence_progression(20, 5), number=10)
print(f'Recurrence: {rec_t:.6f} seconds')
dyn_t = timeit(lambda: dynamic_progression(20, 5), number=10)
print(f'Dynamic: {dyn_t:.6f} seconds')

# 5
print('5 Computing GC Content')
gc_content = get_fasta_gc_content('assets/fasta_dna.txt')
print(*max(gc_content.items(), key=lambda kv: kv[1]))

# 6