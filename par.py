import multiprocessing
import time


def hitung_baris_matriks(args):
    baris_a, matriks_b = args
    hasil_baris = []

    for j in range(len(matriks_b[0])):
        total = 0
        for k in range(len(baris_a)):
            total += baris_a[k] * matriks_b[k][j]
        hasil_baris.append(total)

    return hasil_baris


if __name__ == "__main__":

    matriks_a = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    matriks_b = [
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1]
    ]

    start_time = time.time()

    tugas = [(baris, matriks_b) for baris in matriks_a]

    num_cores = multiprocessing.cpu_count()
    with multiprocessing.Pool(processes=num_cores) as pool:

        hasil_matriks = pool.map(hitung_baris_matriks, tugas)

    end_time = time.time()

    print("\nMatriks Hasil:")
    for baris in hasil_matriks:
        print(baris)

    print(hasil_matriks)

    print(f"\nWaktu eksekusi: {end_time - start_time:.4f} detik")
