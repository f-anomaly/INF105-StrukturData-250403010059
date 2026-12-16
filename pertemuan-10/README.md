
PRAKTIKUM 10
Binary Search Tree (BST) dan Simulasi Rotasi AVL

Nama: Muhammad Faisal Hadi
NIM: 250403010059
Kelas: A


# 1.Tangkapan layar (screenshot) hasil eksekusi program dan unittest.

Screenshot 1 - Hasil Eksekusi Program

screenshot hasil praktikum_10.py
![alt text](praktikum-10.png)

Screenshot 2 - Hasil Pengujian Unit

screenshot hasil unittest
![alt text](test-praktikum-10.png)


# 2.Jawaban tertulis untuk Pertanyaan Analisis 1, 2, dan 3.

Jawaban Analisis 1

Karena Binary Search Tree memiliki aturan bahwa nilai pada subtree kiri harus lebih kecil daripada nilai simpul induknya, sedangkan nilai pada subtree kanan harus lebih besar daripada nilai simpul induknya.

Inorder Traversal menggunakan urutan Left, Node, Right (L-N-R), yaitu mengunjungi subtree kiri terlebih dahulu, kemudian simpul induk, dan terakhir subtree kanan.

Dengan mengikuti aturan tersebut secara rekursif, seluruh nilai akan ditampilkan mulai dari yang terkecil hingga terbesar. Oleh karena itu, hasil Inorder Traversal selalu terurut secara ascending meskipun urutan penyisipan datanya berbeda.


Jawaban Analisis 2

In-Order Predecessor merupakan simpul dengan nilai terbesar pada subtree kiri dari simpul yang akan dihapus.

In-Order Successor merupakan simpul dengan nilai terkecil pada subtree kanan.

Keduanya dapat digunakan sebagai pengganti simpul yang memiliki dua anak karena posisinya memenuhi aturan Binary Search Tree.

Jika menggunakan In-Order Predecessor, nilainya merupakan nilai terbesar yang masih lebih kecil daripada simpul induk. Sementara itu, In-Order Successor merupakan nilai terkecil yang lebih besar daripada simpul induk.

Dengan demikian, penggantian menggunakan salah satu dari kedua simpul tersebut tetap mempertahankan urutan nilai pada BST dan tidak merusak hubungan antara subtree kiri dan kanan.


Jawaban Analisis 3

Red-Black Tree lebih banyak digunakan untuk penyimpanan key-value umum karena memiliki keseimbangan yang cukup baik dengan proses penyesuaian struktur yang relatif lebih sedikit ketika terjadi penyisipan dan penghapusan data.

AVL Tree memiliki aturan keseimbangan yang lebih ketat sehingga pencarian biasanya sedikit lebih cepat karena tinggi pohonnya lebih terjaga. Namun, ketika data sering ditambahkan atau dihapus, AVL Tree dapat membutuhkan lebih banyak rotasi untuk mempertahankan keseimbangannya.

Sementara itu, Red-Black Tree memiliki aturan keseimbangan yang lebih fleksibel. Hal tersebut membuat proses insert dan delete cenderung lebih efisien untuk penggunaan umum yang melibatkan banyak perubahan data.

Oleh karena itu, Red-Black Tree menjadi pilihan yang baik untuk struktur penyimpanan key-value seperti std::map pada C++ dan TreeMap pada Java karena mampu memberikan keseimbangan antara pencarian, penyisipan, dan penghapusan data.

