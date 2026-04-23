#include <stdio.h>
#include <stdlib.h>
#include <mpi.h>

void read_matrix(const char *filename, int *N, double **matrix) {
    FILE *file = fopen(filename, "r");
    if (!file) {
        fprintf(stderr, "Hata: %s dosyasi acilamadi!\n", filename);
        MPI_Abort(MPI_COMM_WORLD, 1);
    }
    fscanf(file, "%d", N);
    *matrix = (double *)malloc((*N) * (*N) * sizeof(double));
    for (int i = 0; i < (*N) * (*N); i++) {
        fscanf(file, "%lf", &((*matrix)[i]));
    }
    fclose(file);
}

int main(int argc, char **argv) {
    int rank, size;
    int N;
    double *A = NULL, *B = NULL, *C = NULL;
    double *local_A, *local_C;
    double start_time, end_time;

    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    if (rank == 0) {
        read_matrix("a.txt", &N, &A);
        read_matrix("b.txt", &N, &B);
        C = (double *)malloc(N * N * sizeof(double));
    }

    MPI_Bcast(&N, 1, MPI_INT, 0, MPI_COMM_WORLD);

    int rows_per_proc = N / size;
    local_A = (double *)malloc(rows_per_proc * N * sizeof(double));
    local_C = (double *)malloc(rows_per_proc * N * sizeof(double));
    
    if (rank != 0) {
        B = (double *)malloc(N * N * sizeof(double));
    }

    MPI_Barrier(MPI_COMM_WORLD);
    start_time = MPI_Wtime();

    MPI_Scatter(A, rows_per_proc * N, MPI_DOUBLE, local_A, rows_per_proc * N, MPI_DOUBLE, 0, MPI_COMM_WORLD);
    
    MPI_Bcast(B, N * N, MPI_DOUBLE, 0, MPI_COMM_WORLD);

    for (int i = 0; i < rows_per_proc; i++) {
        for (int j = 0; j < N; j++) {
            local_C[i * N + j] = 0;
            for (int k = 0; k < N; k++) {
                local_C[i * N + j] += local_A[i * N + k] * B[k * N + j];
            }
        }
    }

    MPI_Gather(local_C, rows_per_proc * N, MPI_DOUBLE, C, rows_per_proc * N, MPI_DOUBLE, 0, MPI_COMM_WORLD);

    end_time = MPI_Wtime();

    if (rank == 0) {
        printf("C Paralel Sure (P=%d): %f saniye\n", size, end_time - start_time);
        

        free(A);
        free(C);
    }

    free(B);
    free(local_A);
    free(local_C);

    MPI_Finalize();
    return 0;
}
