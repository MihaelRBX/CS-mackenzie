import sys, random
from mpi4py import MPI

def multiplica_linhas(A_sub, B, N):
    resultado = []
    for linha in A_sub:
        nova = [0] * N
        for j in range(N):
            s = 0
            for k in range(N):
                s += linha[k] * B[k][j]
            nova[j] = s
        resultado.append(nova)
    return resultado

def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    N = int(sys.argv[1]) if len(sys.argv) > 1 else 300

    # 1. rank 0 gera as matrizes A e B
    if rank == 0:
        A = [[random.randint(0, 10) for _ in range(N)] for _ in range(N)]
        B = [[random.randint(0, 10) for _ in range(N)] for _ in range(N)]
    else:
        A = None
        B = None

    comm.Barrier()
    inicio = MPI.Wtime()

    # 2. broadcast das matrizes para todos os processos
    A = comm.bcast(A, root=0)
    B = comm.bcast(B, root=0)

    # 3. divide as linhas entre os processos (trata N não divisível por size)
    base = N // size
    resto = N % size
    if rank < resto:
        ini = rank * (base + 1)
        qtd = base + 1
    else:
        ini = resto * (base + 1) + (rank - resto) * base
        qtd = base
    fim = ini + qtd

    A_sub = A[ini:fim]
    parcial = multiplica_linhas(A_sub, B, N)

    # 4. gather das partes no rank 0
    partes = comm.gather(parcial, root=0)

    tempo_fim = MPI.Wtime()

    # 5. rank 0 monta a matriz final
    if rank == 0:
        C = []
        for p in partes:
            C.extend(p)

        # 6. exibe o tempo em milissegundos
        tempo_ms = (tempo_fim - inicio) * 1000
        print(f"[DIST]   N = {N} | Processos: {size} | Tempo: {tempo_ms:.2f} ms")

if __name__ == "__main__":
    main()