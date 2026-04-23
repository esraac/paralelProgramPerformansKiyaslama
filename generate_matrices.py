import sys
import random

def generate_matrix(filename, N):
    with open(filename, 'w') as f:
        f.write(f"{N}\n")
        for _ in range(N):
            row = [round(random.uniform(0, 10), 2) for _ in range(N)]
            f.write(" ".join(map(str, row)) + "\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python generate_matrices.py <N>")
        sys.exit(1)
    
    N = int(sys.argv[1])
    generate_matrix("a.txt", N)
    generate_matrix("b.txt", N)
    print(f"{N}x{N} boyutunda a.txt ve b.txt dosyaları oluşturuldu.")
