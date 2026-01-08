import sys

def fasta_length(fasta_file):
    seq = ""

    with open(fasta_file, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                continue   # skip header
            seq += line

    return len(seq)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python fasta_length.py <fasta_file>")
        sys.exit(1)

    fasta_file = sys.argv[1]
    length = fasta_length(fasta_file)
    print(length)

