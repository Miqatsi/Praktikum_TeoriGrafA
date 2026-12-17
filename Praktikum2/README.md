# Knight's Tour

## Istilah

**Knight's Tour**
Perjalanan bidak kuda yang mengunjungi **semua kotak** papan catur n × n **tepat satu kali**, menggunakan cara pergerakan kuda.

**Gerak kuda**
Kuda bergerak membentuk huruf L: 2 kotak lurus lalu 1 kotak menyamping, atau 1 kotak lurus lalu 2 kotak menyamping. Dari satu kotak, kuda punya paling banyak 8 kemungkinan langkah.
contoh: kuda di d4 bisa melompat ke b3, b5, c2, c6, e2, e6, f3, f5. Kuda di a1 (sudut) hanya bisa ke b3 dan c2.

**Attacking square**
Kotak yang bisa dicapai kuda dengan satu lompatan.
contoh: b3 dan c2 adalah attacking square dari a1.

**Open tour**
Tour yang boleh berakhir di kotak mana saja.

**Closed tour**
Tour yang berakhir di attacking square dari kotak awal, sehingga kuda bisa langsung melompat kembali ke kotak awal dan rutenya membentuk lingkaran.

Contoh closed tour 8 × 8 dari e4 (titik hitam = kotak awal, garis terakhir kembali ke titik awal)

![Contoh closed tour](contoh_closed_tour.png)

## Aplikasi

Program untuk mencari knight's tour pada papan n × n (n ≥ 5) dari posisi awal yang dipilih pengguna, untuk open tour maupun closed tour, lalu menampilkan rute perjalanannya.

### Cara menjalankan

```
pip install matplotlib
python knights_tour.py
```

### Contoh input dan output

```
Ukuran papan: 8
Closed/Open: closed
Posisi Awal (mis. a1): e4
 59  30  11  26  63  40   9  24
 12  27  60  41  10  25  62  39
 31  58  29  64  61  42  23   8
 28  13  46  51  56  53  38  43
 47  32  57  54   1  44   7  22
 14  17  50  45  52  55   4  37
 33  48  19  16  35   2  21   6
 18  15  34  49  20   5  36   3

Rute: e4 -> f2 -> h1 -> g3 -> f1 -> h2 -> g4 -> h6 -> g8 -> e7 -> c8 -> a7 -> b5 -> a3 -> b1 -> d2 -> b3 -> a1 -> c2 -> e1 -> g2 -> h4 -> g6 -> h8 -> f7 -> d8 -> b7 -> a5 -> c6 -> b8 -> a6 -> b4 -> a2 -> c1 -> e2 -> g1 -> h3 -> g5 -> h7 -> f8 -> d7 -> f6 -> h5 -> f4 -> d3 -> c5 -> a4 -> b2 -> d1 -> c3 -> d5 -> e3 -> f5 -> d4 -> f3 -> e5 -> c4 -> b6 -> a8 -> c7 -> e6 -> g7 -> e8 -> d6
Kotak akhir d6 menyerang kotak awal: True
```

Angka di papan adalah urutan langkah: 1 = e4 (kotak awal), 64 = d6 (kotak terakhir). Setelah itu gambar rutenya ditampilkan.

## Penjelasan Algoritma

### Representasi papan

- Kotak disimpan sebagai (baris, kolom), baris 0 = baris paling atas.
  contoh papan 8 × 8: e4 => (8 − 4, e) = (4, 4)
- `tetangga(kotak)` : daftar kotak tujuan kuda yang masih di dalam papan dan belum dikunjungi
- `menyerang(a, b)` : True jika selisih baris dan kolom antara a dan b adalah 1 dan 2

### 1. Heuristik Warnsdorff (open tour)

Kalau mencoba semua kemungkinan (brute force), setiap langkah punya sampai 8 pilihan untuk 64 langkah, terlalu banyak untuk dicoba satu per satu. Warnsdorff memberi aturan sederhana untuk memilih langkah:

> Selalu lompat ke kotak yang punya **jumlah langkah lanjutan paling sedikit**.

Kotak yang sulit dijangkau (sudut dan pinggir) jadi dikunjungi lebih dulu, sehingga tidak tersisa terisolasi di akhir perjalanan.

1. Mulai dari kotak awal, tandai sudah dikunjungi
2. Ambil semua kotak tujuan yang belum dikunjungi (kandidat)
3. Untuk setiap kandidat, hitung berapa langkah lanjutan yang masih mungkin dari kotak itu
4. Pilih kandidat dengan jumlah paling kecil. Jika seri, pilih acak (`random.shuffle` sebelum `min`)
5. Ulangi sampai semua n × n kotak dikunjungi. Jika buntu (tidak ada kandidat) sebelum selesai, ulangi dari awal. Karena pilihan seri diacak, percobaan berikutnya menghasilkan rute yang berbeda

contoh mulai dari b1 (papan 8 × 8)

iterasi 1 : kandidat dari b1

| Kandidat | Langkah lanjutan | Jumlah |
|---|---|---|
| a3 | b5, c2, c4 | 3 |
| c3 | a2, a4, b5, d1, d5, e2, e4 | 7 |
| d2 | b3, c4, e4, f1, f3 | 5 |

=> pilih a3

iterasi 2 : kandidat dari a3 => c2 (5), b5 (5), c4 (7)
=> c2 dan b5 seri, pilih salah satu secara acak

Pada pengujian, open tour 8 × 8 selalu ditemukan dalam 1 sampai 2 percobaan.

### 2. Rotasi Pósa (closed tour)

Warnsdorff menghasilkan open tour, tetapi kotak terakhirnya belum tentu menyerang kotak awal. Mengulang Warnsdorff sampai kebetulan tertutup memang bisa untuk papan 8 × 8, tetapi gagal di papan 6 × 6 jika mulai dari sudut dan sangat lambat di papan 12 × 12. Karena itu open tour yang sudah didapat diperbaiki dengan rotasi Pósa.

misal rute = v0, ..., vi, vi+1, ..., vk dan kotak terakhir vk menyerang vi, maka bagian setelah vi dibalik:

```
sebelum : v0, ..., vi, vi+1, ..., vk
sesudah : v0, ..., vi, vk, ..., vi+1
```

- langkah vi → vk sah karena vk menyerang vi
- langkah lainnya sama dengan rute lama, hanya dibalik, jadi tetap sah
- semua kotak tetap dikunjungi tepat sekali, tetapi kotak terakhir berubah menjadi vi+1

1. Cek apakah kotak terakhir menyerang kotak awal. Jika ya, closed tour selesai
2. Cari semua kotak di rute (selain kotak sebelum terakhir) yang diserang kotak terakhir. Selalu ada minimal satu, karena setiap kotak punya minimal 2 tetangga dan semuanya sudah dikunjungi
3. Pilih salah satu secara acak, lalu balik rute setelah kotak itu
4. Kembali ke langkah 1 (maksimal 5000 kali, jika belum tertutup buat open tour baru)

contoh nyata dari program, open tour dari a1 berakhir di f5:

```
... → g2 → e3 → c2 → d4 → f5        (langkah 60 sampai 64)
```

f5 tidak menyerang a1

iterasi 1 : f5 menyerang e3 (langkah 61), balik bagian setelah e3

```
sebelum : ... → g2 → e3 → [c2 → d4 → f5]
sesudah : ... → g2 → e3 → [f5 → d4 → c2]
```

kotak terakhir sekarang c2, dan c2 menyerang a1 => closed tour

### 3. Alur program

```
input ukuran papan, jenis tour, posisi awal
cek input
ulangi:
    rute = warnsdorff(awal)
    jika buntu -> ulangi
    jika closed tour: rute = tutup(rute), jika gagal -> ulangi
cetak papan dan rute, tampilkan gambar
```

### 4. Validasi input

1. Ukuran papan minimal 5
   papan 2 × 2 sampai 4 × 4 tidak punya knight's tour
2. Closed tour tidak mungkin di papan ganjil
   kuda selalu berganti warna kotak setiap melangkah (terang → gelap → terang ...). Closed tour adalah lingkaran n × n langkah yang kembali ke kotak awal, jadi jumlah langkahnya harus genap => n × n genap => n genap
3. Di papan ganjil, tour harus mulai dari kotak yang warnanya sama dengan kotak sudut
   contoh papan 5 × 5: ada 13 kotak sewarna sudut dan 12 kotak warna lain. Rute 25 kotak berganti warna, jadi kotak ke-1, 3, 5, ..., 25 (13 kotak) sewarna dengan kotak awal. Maka kotak awal harus berwarna yang jumlahnya 13 (di kode: baris + kolom genap)

### 5. Output

1. Papan berisi nomor urutan langkah (1 = kotak awal, n × n = kotak terakhir)
2. Rute dalam notasi catur
3. Keterangan apakah kotak akhir menyerang kotak awal
4. Gambar rute: titik hitam = kotak awal, panah = kotak terakhir (open tour), garis terakhir kembali ke titik awal (closed tour)

Contoh open tour 8 × 8 dari a1

![Contoh open tour](contoh_open_tour.png)

## Pengujian

Program diuji untuk semua ukuran papan 5 × 5 sampai 20 × 20, dari setiap kotak awal yang mungkin, untuk open tour dan closed tour (3.704 kasus). Semua hasil valid: setiap kotak dikunjungi tepat sekali, setiap langkah berbentuk L, dan pada closed tour kotak terakhir selalu menyerang kotak awal. Waktu terlama sekitar 0,1 detik.
