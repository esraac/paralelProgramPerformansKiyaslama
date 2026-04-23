from mpi4py import MPI
import numpy as np
import time
import sys

def read_matrix(filename):
    with open(filename, 'r') as f:
        N = int(f.readline().strip())
        matrix = np.loadtxt(f)
    return N, matrix

def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    N = None
    A = None
    B = None

    if rank == 0:
        N, A = read_matrix('a.txt')
        _, B = read_matrix('b.txt')
        B = np.ascontiguousarray(B)
        A = np.ascontiguousarray(A)

    N = comm.bcast(N, root=0)
    
    if rank != 0:
        B = np.empty((N, N), dtype=np.float64)
    comm.Bcast(B, root=0)

    rows_per_proc = N // size
    local_A = np.empty((rows_per_proc, N), dtype=np.float64)

    comm.Scatter(A, local_A, root=0)

    comm.Barrier()
    start_time = MPI.Wtime()

    local_C = np.dot(local_A, B)

    C = None
    if rank == 0:
        C = np.empty((N, N), dtype=np.float64)
    
    comm.Gather(local_C, C, root=0)

    end_time = MPI.Wtime()

    if rank == 0:
        print(f"Python Paralel Sure (P={size}): {end_time - start_time:.6f} saniye")


if __name__ == "__main__":
    main()
