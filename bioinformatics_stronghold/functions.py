
nucleotides = ["A", "C", "G", "T"]

def validate_seq(seq: str)->bool:
    norm_seq = seq.upper()
    position = 0
    nt = None

    for n in norm_seq:
        position += 1
        if n not in nucleotides:
            nt = n
            print(':'.join(norm_seq[position-3:position+3]), ' contains ', nt, ' at position ', position, '')
            return False
    print('Validation completed successfully')
    return True

def dna_to_rna(seq: str)->str:
    return seq.upper().replace('T', 'U')







