import sys

def unique_kmer_count(fasta_file, k=3):
    seq = ""

    with open(fasta_file, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(">"):
                continue
            seq += line.upper()

    kmers = set()

    for i in range(len(seq) - k + 1):
        kmer = seq[i:i+k]
        kmers.add(kmer)

    return len(kmers)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python unique_kmer_count.py <fasta_file>")
        sys.exit(1)

    fasta_file = sys.argv[1]
    count = unique_kmer_count(fasta_file)
    print(count)

