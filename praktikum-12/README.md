# Praktikum 12 — Binary Heap dan ADT Priority Queue

**Mata Kuliah:** INF105 — Struktur Data  
**Modul:** Implementasi Binary Heap (Min/Max-Heap), Heapify Up/Down, dan ADT Priority Queue

## Identitas Mahasiswa

- **Nama:** Muhammad Faisal Hadi
- **NIM:** 250403010059
- **Kelas:** A

## Hasil Pengujian Otomatis

### 1. Screenshot Hasil Praktikum 12
![alt text](image.png)


### 2. Screenshot Hasil Unittest
![alt text](image-1.png)




## Jawaban Pertanyaan Analisis

### Analisis 1 — Mengapa Binary Heap lebih cocok menggunakan Array 1D dibandingkan pointer?

Binary Heap lebih efektif disimpan menggunakan array satu dimensi karena memiliki struktur pohon biner lengkap (*complete binary tree*). Dalam struktur ini, setiap level pohon diisi secara berurutan dari kiri ke kanan, sehingga posisi setiap node dapat diketahui melalui indeks array.

Pada array dengan indeks dimulai dari 0, hubungan antar-node dapat ditentukan menggunakan rumus berikut:

- Parent: `(i - 1) // 2`
- Left Child: `2 * i + 1`
- Right Child: `2 * i + 2`

Dengan menggunakan array, kita tidak perlu membuat pointer untuk menghubungkan setiap node seperti pada implementasi pohon biasa. Hal ini membuat penggunaan memori menjadi lebih efisien dan implementasinya lebih mudah.

Selain itu, pengaksesan elemen berdasarkan indeks membutuhkan waktu O(1). Sementara itu, operasi penambahan maupun penghapusan elemen utama memiliki kompleksitas O(log N), karena hanya perlu melakukan penyesuaian berdasarkan tinggi pohon.

### Analisis 2 — Proses insert(95) dan extract_max() pada Max-Heap

Heap awal yang digunakan adalah:

```text
[90, 80, 70, 30, 10, 60, 50]
```

**A. Menjalankan operasi `insert(95)`**

1. Nilai 95 dimasukkan ke posisi paling belakang array.

```text
[90, 80, 70, 30, 10, 60, 50, 95]
```

2. Nilai 95 dibandingkan dengan parent-nya, yaitu 30. Karena 95 lebih besar, kedua nilai ditukar.

```text
[90, 80, 70, 95, 10, 60, 50, 30]
```

3. Selanjutnya, 95 dibandingkan dengan parent berikutnya, yaitu 80. Karena masih lebih besar, dilakukan pertukaran kembali.

```text
[90, 95, 70, 80, 10, 60, 50, 30]
```

4. Nilai 95 kemudian dibandingkan dengan root bernilai 90. Karena 95 lebih besar, keduanya ditukar.

```text
[95, 90, 70, 80, 10, 60, 50, 30]
```

Proses *heapify up* berhenti karena 95 sudah menempati posisi root dan aturan Max-Heap telah terpenuhi.

**B. Menjalankan operasi `extract_max()`**

1. Nilai terbesar pada root, yaitu 95, diambil untuk dikembalikan. Elemen paling akhir (30) dipindahkan ke posisi root.

```text
[30, 90, 70, 80, 10, 60, 50]
```

2. Nilai 30 dibandingkan dengan kedua anaknya, yaitu 90 dan 70. Karena 90 merupakan nilai terbesar, maka 30 ditukar dengan 90.

```text
[90, 30, 70, 80, 10, 60, 50]
```

3. Setelah pertukaran, nilai 30 berada di bawah 90. Selanjutnya dibandingkan dengan anaknya, yaitu 80 dan 10. Nilai 80 lebih besar sehingga dilakukan pertukaran.

```text
[90, 80, 70, 30, 10, 60, 50]
```

4. Proses berhenti karena tidak terdapat anak yang nilainya lebih besar daripada 30.

**Kesimpulan:**

Operasi `extract_max()` mengembalikan nilai `95`. Setelah operasi selesai, susunan Max-Heap kembali menjadi:

```text
[90, 80, 70, 30, 10, 60, 50]
```

### Analisis 3 — Apa fungsi `self._counter` dalam tuple prioritas?

Atribut `self._counter` berfungsi untuk menentukan urutan pengerjaan tugas apabila terdapat beberapa tugas yang mempunyai tingkat prioritas sama.

Pada Priority Queue, data dapat disimpan dalam bentuk tuple:

```python
(priority, counter, task_name)
```

Urutan pembandingan dimulai dari nilai prioritas. Jika dua tugas memiliki prioritas yang sama, Python akan membandingkan nilai counter sebagai pembeda.

Sebagai contoh, terdapat dua tugas berikut:

```text
(2, 0, "Tugas A")
(2, 1, "Tugas B")
```

Keduanya mempunyai prioritas 2, tetapi Tugas A mempunyai counter lebih kecil karena dimasukkan terlebih dahulu. Oleh sebab itu, Tugas A akan diproses lebih dahulu.

Penggunaan counter juga membantu menghindari kesalahan perbandingan ketika nama tugas berupa objek yang tidak mendukung operasi perbandingan. Dengan demikian, `self._counter` membuat urutan tugas dengan prioritas yang sama tetap konsisten mengikuti prinsip FIFO (*First In, First Out*).



