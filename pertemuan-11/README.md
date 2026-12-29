
# PRAKTIKUM 11 - STRUKTUR DATA GRAF

## Identitas Mahasiswa

Nama: Muhammad Faisal Hadi
NIM: 250403010059
Kelas: A


# 1.Tangkapan layar (screenshot) hasil eksekusi program dan unittest.

Screenshot 1 - Hasil Eksekusi Program
![alt text](image.png)


Screenshot 2 - Hasil Pengujian Unit
![alt text](image-1.png)



## 2. Jawaban Pertanyaan Analisis

### Analisis 1

Pada graf tak berarah (undirected), matriks memiliki
pola simetris terhadap diagonal utama.

Hal ini terjadi karena hubungan antar simpul berlaku
dua arah. Jika simpul 0 terhubung dengan simpul 1,
maka simpul 1 juga terhubung dengan simpul 0.

Contohnya, jika terdapat hubungan antara simpul 0 dan 1, maka matriks[0][1] dan matriks[1][0] sama-sama bernilai 1.

Ketika parameter directed=True diaktifkan, pola
simetris tersebut tidak berlaku karena graf berarah
hanya memiliki hubungan sesuai arah yang ditentukan.

### Analisis 2

Perintah visited.add(neighbor) harus dilakukan ketika
simpul dimasukkan ke dalam Queue (enqueue).

Tujuannya agar simpul yang sama tidak dimasukkan
berulang kali ke dalam antrean.

Jika visited baru diperbarui saat simpul dikeluarkan
(dequeue), simpul yang sama masih dapat ditemukan
oleh tetangga lain dan dimasukkan kembali ke Queue.

Hal tersebut menyebabkan antrean berisi data
duplikat dan membuat proses traversal menjadi
tidak efisien.

Dengan menandai simpul saat enqueue, setiap simpul
hanya dimasukkan satu kali sehingga proses BFS
dapat berjalan dengan benar tanpa infinite loop.

### Analisis 3

BFS menjamin ditemukannya jalur terpendek berdasarkan
jumlah sisi karena algoritma ini menelusuri graf
secara melebar berdasarkan tingkat kedekatan.

BFS akan mengunjungi seluruh simpul pada tingkat
pertama sebelum berpindah ke tingkat berikutnya.

Oleh karena itu, ketika BFS menemukan simpul tujuan,
jalur yang ditemukan memiliki jumlah hop paling sedikit
pada graf tanpa bobot.

Sedangkan DFS menelusuri satu cabang sedalam mungkin
sebelum berpindah ke cabang lainnya.

DFS dapat menemukan jalur yang lebih panjang terlebih
dahulu sehingga tidak menjamin jalur dengan jumlah
sisi paling sedikit.
