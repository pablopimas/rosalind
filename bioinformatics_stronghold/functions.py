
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


def reverse_seq(seq: str)->str:
    comp = str.maketrans("ACGT", "TGCA")
    return seq.translate(comp)[::-1]


def recurrence_progression(n: int, k: int)->int:
    if n < 3:
        return 1
    return recurrence_progression(n-1, k) + k * recurrence_progression(n-2, k)


def dynamic_progression(n: int, k: int)->int:
    current, previous = 1, 1
    for _ in range(3, n + 1):
        previous, current = current, current + k * previous
    return current

def get_fasta_gc_content(file_path: str) -> dict[str, float]:
    registries: dict[str, float] = {}
    seq_id: str | None = None
    gc_count = 0
    total = 0

    def flush() -> None:
        nonlocal seq_id, gc_count, total
        if seq_id is not None and total:
            registries[seq_id] = round((gc_count / total) * 100, 6)

    with open(file_path, "r") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue

            if line[0] == ">":
                flush()
                seq_id = line[1:]
                gc_count = 0
                total = 0
            else:
                u = line.upper()
                total += len(u)
                gc_count += u.count("G") + u.count("C")

    flush()
    return registries

