dna = input("enter a dna sequence: ").upper()

is_valid = True
for nucleotide in dna:
    if nucleotide not in "ATGC":
        print("invalid nucleotide:", nucleotide)
        is_valid = False
        break
if not is_valid:
    quit()
print("DNA Analysis Results")
A = 0
T = 0 
G = 0 
C = 0
for nucleotide in dna:
    if nucleotide == "A":
        A = A + 1
    if nucleotide =="T":
        T = T + 1
    if nucleotide == "G":
        G = G + 1
    if nucleotide == "C":
        C = C + 1
print("A:",A)
print("T:",T)
print("G:",G)
print("C:",C)
print("Length:", len(dna))
gc = (G+C) / len(dna) *100
print("GC%:",round(gc,2))
at = (A+T) / len(dna) *100
print("AT%:",round(at,2))
if gc>at:
    print("DNA rich in GC")
else:
    print("DNA rich in AT")
if (A+T+G+C) == len(dna):
    print("valid sequence")
else:
    print("invalid sequence")
