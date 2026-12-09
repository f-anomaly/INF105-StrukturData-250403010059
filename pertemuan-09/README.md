PRAKTIKUM 09
Konstruksi Binary Tree Kustom & Algoritma Traversal (DFS & BFS)

Nama: Muhammad Faisal Hadi
NIM: 250403010059
Kelas: A


# 1.Tangkapan layar (screenshot) hasil eksekusi program dan unittest.

Screenshot 1 - Hasil Eksekusi Program

screenshot hasil praktikum_09.py
![alt text](<screenshot hasil praktikum_09.py.png>)

Screenshot 2 - Hasil Pengujian Unit

screenshot hasil unittest
![alt text](<screenshot hasil unittest.png>)

# 2.Jawaban tertulis untuk Pertanyaan Analisis 1, 2, dan 3.

Jawaban Pertanyaan Analisis 1

Berdasarkan struktur pohon yang dibangun, pohon tersebut
termasuk kategori Binary Tree tidak beraturan (irregular
Binary Tree).

Pohon tersebut bukan Full Binary Tree karena node C hanya
memiliki satu anak, yaitu F. Pohon tersebut juga bukan
Complete Binary Tree karena terdapat posisi anak kiri yang
kosong pada node C, sementara anak kanannya terisi.

Pohon tersebut bukan Perfect Binary Tree karena tidak semua
node internal memiliki dua anak dan seluruh leaf tidak berada
pada tingkat yang sama. Pohon tersebut juga bukan Skewed
Binary Tree karena struktur pohon tidak hanya memiliki satu
arah cabang.

Jawaban Pertanyaan Analisis 2

Penghitungan ukuran folder dan penghapusan direktori
menggunakan Post-Order Traversal karena proses tersebut
harus menyelesaikan seluruh subtree terlebih dahulu sebelum
memproses parent.

Pada penghitungan ukuran direktori, ukuran seluruh file dan
subfolder dihitung terlebih dahulu, kemudian hasilnya
dijumlahkan pada folder induk.

Pada penghapusan direktori, seluruh isi folder harus
dihapus terlebih dahulu sebelum folder induknya dihapus.
Jika menggunakan Pre-Order, folder induk dikunjungi lebih
dahulu sehingga berisiko menghapus direktori sebelum
isinya selesai diproses.

Jawaban Pertanyaan Analisis 3

Binary Tree tidak selalu dapat direkonstruksi secara unik
hanya menggunakan Pre-Order dan Post-Order.

Contohnya terdapat dua pohon berikut:

Pohon pertama:

    A
   /
  B

Pohon kedua:

    A
     \
      B

Kedua pohon tersebut memiliki urutan Pre-Order yang sama,
yaitu A, B, dan Post-Order yang sama, yaitu B, A.

Perbedaannya terletak pada posisi node B, yaitu sebagai
anak kiri pada pohon pertama dan anak kanan pada pohon kedua.

Oleh karena itu, informasi Pre-Order dan Post-Order saja
tidak selalu cukup untuk menentukan struktur Binary Tree
secara unik.
