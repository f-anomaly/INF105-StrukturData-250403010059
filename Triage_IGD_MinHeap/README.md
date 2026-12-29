
# Sistem Antrean Triage IGD - Min-Heap

## Deskripsi
Simulasi antrean pasien IGD menggunakan Min-Heap berbasis Array 1D. Semakin kecil angka prioritas, semakin tinggi tingkat kegawatan pasien.

## Aturan Prioritas
- Level 1: Resusitasi / Kritis
- Level 2: Emergensi
- Level 3: Urgensi
- Level 4: Semi-Urgensi
- Level 5: Non-Urgensi

## Tie-Breaker
Jika dua pasien memiliki level yang sama, pasien yang datang lebih dahulu dilayani lebih dahulu.

## Fitur
- `insert()`: Menambahkan pasien.
- `extract_min()`: Mengambil pasien prioritas tertinggi.
- `peek_next_patient()`: Melihat pasien berikutnya tanpa menghapusnya.
- `display()`: Menampilkan isi heap.

## Hasil Simulasi
Dua pasien pertama yang dilayani:
1. Citra - Serangan Jantung (Level 1).
2. Fajar - Sesak Napas Berat (Level 1).

Citra dilayani lebih dahulu karena datang lebih awal.
