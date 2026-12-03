# Prak-StrukturData
kumpulan folder/file praktikum struktur data



# PRAKTIKUM 09
## Konstruksi Binary Tree Kustom & Algoritma Traversal (DFS & BFS)

### Identitas Mahasiswa

- Nama: Muhammad Faisal Hadi
- NIM: 250403010059
- Kelas: A
- Mata Kuliah: Struktur Data
- Dosen Pengampu: Abdul Aziz, M.Kom.

---

### 1. Deskripsi Praktikum

Praktikum ini membahas implementasi struktur data Binary Tree
secara kustom menggunakan Python.

Implementasi mencakup:
- TreeNode dan BinaryTree.
- Perhitungan tinggi pohon.
- Perhitungan jumlah seluruh node.
- Perhitungan jumlah leaf.
- DFS: Pre-Order, In-Order, Post-Order.
- BFS: Level-Order menggunakan LinkedQueue.
- Rekonstruksi Binary Tree dari Pre-Order dan In-Order.
- Perhitungan total ukuran direktori menggunakan Post-Order.

### 2. Struktur File

```text
pertemuan09/
├── README.md
├── custom_queue.py
├── praktikum_09.py
└── test_praktikum_09.py
```

### 3. Hasil Eksekusi Program

Hasil properti Binary Tree:
- Tinggi Pohon: 2
- Jumlah Node: 6
- Jumlah Leaf: 3

Hasil DFS:
- Pre-Order: A, B, D, E, C, F
- In-Order: D, B, E, A, C, F
- Post-Order: D, E, B, F, C, A

Hasil BFS:
- Level-Order: A, B, C, D, E, F

Hasil studi kasus:
- Total ukuran direktori: 18.000 KB.

Hasil rekonstruksi:
- Post-Order: D, E, B, F, C, A.

### 4. Hasil Pengujian Unit

Perintah:
python -m unittest -v test_praktikum_09.py

Hasil:
- test_structural_properties: OK
- test_dfs_traversals: OK
- test_bfs_traversal: OK
- test_tree_reconstruction: OK

### 5. Dokumentasi Screenshot

#### Screenshot 1 - Hasil Eksekusi Program

screenshot hasil praktikum_09.py
![alt text](<screenshot hasil praktikum_09.py.png>)

#### Screenshot 2 - Hasil Pengujian Unit

screenshot hasil unittest
![alt text](<screenshot hasil unittest.png>)

### 6. Pertanyaan Analisis

#### Pertanyaan 1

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

#### Pertanyaan 2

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

#### Pertanyaan 3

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

---

### 7. Kesimpulan

Praktikum ini menghasilkan implementasi Binary Tree kustom
dengan tiga algoritma DFS dan satu algoritma BFS.

Implementasi BFS menggunakan LinkedQueue kustom sehingga
operasi enqueue dan dequeue memiliki kompleksitas O(1).

Pengujian otomatis dilakukan menggunakan unittest untuk
memastikan fungsi properti struktural, traversal, dan
rekonstruksi pohon berjalan sesuai hasil yang diharapkan.