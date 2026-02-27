import time


def perkalian_matriks_sekuensial(matriks_a, matriks_b):
    hasil_matriks = []

    for baris_a in matriks_a:
        hasil_baris = []

        for j in range(len(matriks_b[0])):
            total = 0
            for k in range(len(baris_a)):
                total += baris_a[k] * matriks_b[k][j]
            hasil_baris.append(total)

        hasil_matriks.append(hasil_baris)

    return hasil_matriks


if __name__ == "__main__":
    matriks_a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    matriks_b = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]

    start_time = time.time()

    hasil = perkalian_matriks_sekuensial(matriks_a, matriks_b)

    end_time = time.time()

    print("Hasil Sekuensial:")
    for b in hasil:
        print(b)
    print(f"Waktu: {end_time - start_time:.4f} detik")
