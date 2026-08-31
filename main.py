from dna.functions import *
from utils.functions import *
from assets.variables import *

# Split a string by a given range
split_str(str_seq_1, 88, 100, 148, 157)

# Sum of odd numbers between two numbers
print(add_odds(4247, 9146))

# Print even lines from a text file
get_even_lines('assets/text_1.txt')

# Count the number of occurrences of each word in a string
count_words_occurrence("When I find myself in times of trouble Mother Mary comes to me Speaking words of wisdom let it be And in my hour of darkness she is standing right in front of me Speaking words of wisdom let it be Let it be let it be let it be let it be Whisper words of wisdom let it be And when the broken hearted people living in the world agree There will be an answer let it be For though they may be parted there is still a chance that they will see There will be an answer let it be Let it be let it be let it be let it be There will be an answer let it be Let it be let it be let it be let it be Whisper words of wisdom let it be Let it be let it be let it be let it be Whisper words of wisdom let it be And when the night is cloudy there is still a light that shines on me Shine until tomorrow let it be I wake up to the sound of music Mother Mary comes to me Speaking words of wisdom let it be Let it be let it be let it be yeah let it be There will be an answer let it be Let it be let it be let it be yeah let it be Whisper words of wisdom let it be")

# DNA Problems

# DNA sequence validation: 1. Uppercase 2. Only nucleotides
validate_seq(dna_seq_1)

# Nucleotide count: A, C, G, T
print(count_char_occurrence(dna_seq_2, dna_nt))

# Convert DNA to RNA
print(dna_to_rna(dna_seq_2))
