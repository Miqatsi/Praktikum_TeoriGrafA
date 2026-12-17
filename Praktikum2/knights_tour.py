# Knight's Tour (open dan closed) pakai heuristik Warnsdorff.
# Untuk closed tour, kalau ujung rute belum nyambung ke kotak awal,
# sebagian rute dibalik (rotasi Posa) sampai nyambung.
import random
import matplotlib.pyplot as plt

# 8 arah lompatan kuda
langkah = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]


def pilihan(pos, n, sudah):
    # kotak tujuan yang masih di dalam papan dan belum pernah diinjak
    hasil = []
    for dr, dc in langkah:
        r, c = pos[0] + dr, pos[1] + dc
        if 0 <= r < n and 0 <= c < n and (r, c) not in sudah:
            hasil.append((r, c))
    return hasil


def nyambung(a, b):
    # True kalau kuda di a bisa langsung lompat ke b
    return sorted((abs(a[0] - b[0]), abs(a[1] - b[1]))) == [1, 2]


def warnsdorff(awal, n):
    rute = [awal]
    sudah = {awal}
    while len(rute) < n * n:
        opsi = pilihan(rute[-1], n, sudah)
        if not opsi:
            return None  # ulang dari awal
        random.shuffle(opsi)  # jika seri maka random
        # ambil kotak dgn pilihan lanjutannya tersedikit
        berikut = min(opsi, key=lambda k: len(pilihan(k, n, sudah)))
        rute.append(berikut)
        sudah.add(berikut)
    return rute


def tutup(rute):
    # ubah rute jadi closed tour dgn membalik sebagian rute
    for _ in range(5000):
        if nyambung(rute[-1], rute[0]):
            return rute
        # kotak di rute yang bisa dilompati dari ujung (kotak sebelum ujung dilewati)
        kandidat = [i for i in range(len(rute) - 2) if nyambung(rute[-1], rute[i])]
        i = random.choice(kandidat)
        rute = rute[: i + 1] + rute[i + 1 :][::-1]
    return None  # coba dgn rute baru


def knights_tour(awal, n, closed):
    while True:
        rute = warnsdorff(awal, n)
        if rute and closed:
            rute = tutup(rute)
        if rute:
            return rute


def nama(kotak, n):
    # (baris, kolom) jadi notasi catur, misal (7, 0) jadi a1 di papan 8x8
    return chr(ord("a") + kotak[1]) + str(n - kotak[0])


def cetak(rute, n):
    papan = [[0] * n for _ in range(n)]
    for i, (r, c) in enumerate(rute):
        papan[r][c] = i + 1
    for baris in papan:
        print(" ".join(f"{x:3}" for x in baris))
    print("\nRute:", " -> ".join(nama(k, n) for k in rute))
    print(
        "Kotak akhir",
        nama(rute[-1], n),
        "menyerang kotak awal:",
        nyambung(rute[-1], rute[0]),
    )


def gambar(rute, n, closed):
    if closed:
        rute = rute + [rute[0]]  # tambah garis balik ke kotak awal
    x = [c + 0.5 for r, c in rute]
    y = [n - r - 0.5 for r, c in rute]

    plt.figure(figsize=(6, 6))
    plt.xticks(range(n + 1), [])
    plt.yticks(range(n + 1), [])
    plt.grid(True)
    plt.plot(x, y, "k-")
    plt.plot(x[0], y[0], "ko", markersize=8)  # titik awal
    if not closed:
        plt.annotate(
            "", (x[-1], y[-1]), (x[-2], y[-2]), arrowprops=dict(arrowstyle="-|>")
        )
    plt.xlim(0, n)
    plt.ylim(0, n)
    plt.gca().set_aspect("equal")
    plt.show()


n = int(input("Ukuran papan: "))
closed = input("Closed/Open: ").strip().lower().startswith("c")
posisi = input("Posisi Awal (mis. a1): ").strip().lower()
awal = (n - int(posisi[1:]), ord(posisi[0]) - ord("a"))  # a1 jadi (baris, kolom)

if n < 5 or not (0 <= awal[0] < n and 0 <= awal[1] < n):
    print("Ukuran papan minimal 5 dan posisi awal harus di dalam papan.")
elif closed and n % 2 == 1:
    print("Closed tour tidak mungkin di papan ganjil.")
elif n % 2 == 1 and sum(awal) % 2 == 1:
    print(
        "Di papan ganjil, mulai dari kotak yang warnanya sama dengan sudut (mis. a1)."
    )
else:
    rute = knights_tour(awal, n, closed)
    cetak(rute, n)
    gambar(rute, n, closed)
