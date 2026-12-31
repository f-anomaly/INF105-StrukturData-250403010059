# Praktikum 13 — Hash Table

## Identitas Mahasiswa

Nama: Muhammad Faisal Hadi
NIM: 250403010059
Kelas: A

## 1.Tangkapan layar (screenshot) hasil eksekusi program dan unittest.

Screenshot 1 - Hasil Eksekusi Program
![alt text](image.png)

Screenshot 2 - Hasil Pengujian Unit
![alt text](image-1.png)


## 2. Jawaban Pertanyaan Analisis

### Analisis 1

Penyisipan node baru di awal Linked List lebih efisien karena tidak perlu menelusuri seluruh rantai untuk menemukan node terakhir. Program cukup menghubungkan node baru ke head sebelumnya dan menjadikan node baru sebagai head.

Kompleksitas penyisipan di awal adalah O(1), sedangkan penyisipan di akhir dapat membutuhkan O(n) apabila tidak menggunakan pointer tail.


### Analisis 2

Pada metode Linear Probing, elemen yang dihapus tidak boleh langsung diganti dengan None karena dapat memutus rantai pencarian.

Contohnya, key 24 dan 17 mempunyai indeks hash awal yang sama, yaitu 3. Key 24 berada di indeks 4 dan key 17 berada di indeks 5.

Jika indeks 4 langsung diubah menjadi None, pencarian key 17 akan berhenti di indeks 4 karena program menganggap data tidak ditemukan.

Oleh karena itu, digunakan sentinel _DELETED atau Tombstone sebagai penanda bahwa slot tersebut pernah terisi tetapi datanya sudah dihapus. Dengan demikian, pencarian tetap dapat dilanjutkan ke indeks berikutnya.


### Analisis 3

Primary Clustering terjadi pada Linear Probing ketika slot-slot yang terisi membentuk kelompok atau blok yang berdekatan. Kelompok ini dapat semakin panjang karena key baru yang bertabrakan akan ditempatkan di ujung kelompok tersebut.

Secondary Clustering terjadi ketika key yang memiliki indeks hash awal sama mengikuti urutan probing yang sama. Hal ini dapat terjadi pada Quadratic Probing: teknik ini mengurangi primary clustering, tetapi key dengan hash awal sama masih memiliki pola probe yang sama.

Double Hashing menggunakan fungsi hash kedua untuk menentukan jarak lompatan probing. Karena jarak lompatan dapat berbeda untuk key yang berbeda, pola pencarian tidak hanya bergantung pada indeks hash awal. Dengan fungsi hash kedua yang dirancang tepat (langkah relatif prima terhadap kapasitas tabel), Double Hashing dapat mengurangi primary clustering maupun secondary clustering.

