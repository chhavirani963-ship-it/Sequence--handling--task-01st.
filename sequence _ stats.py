import sys
from collections import Counter

def parse_fasta(path):
    seqs = {}
    name = None
    parts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if name:
                    seqs[name] = "".join(parts).upper()
                name = line[1:].split()[0]
                parts = []
            elif line:
                parts.append(line)
    if name:
        seqs[name] = "".join(parts).upper()
    return seqs

path = sys.argv[1] if len(sys.argv) > 1 else "sequence.fasta"
seqs = parse_fasta(path)
print("Total sequences:", len(seqs))
for name, seq in seqs.items():
    L = len(seq)
    c = Counter(seq)
    a, t, g, cc = c.get("A",0), c.get("T",0), c.get("G",0), c.get("C",0)
    gc = (g+cc)/L*100 if L else 0
    print(name)
    print("Length:", L, "bp")
    print(f"GC content: {gc:.2f}%")
    print(f"A={a} T={t} G={g} C={cc} N={c.get('N',0)}")
