class HashNode:
    """Simpul Linked List untuk resolusi kolisi Separate Chaining."""
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTableChaining:
    """Implementasi Hash Table dengan Separate Chaining."""
    def __init__(self, capacity=7):
        self.capacity = capacity
        self.buckets = [None] * capacity
        self._size = 0

    def __len__(self):
        return self._size

    def _hash(self, key):
        """Fungsi Hash deterministik untuk integer dan string."""
        if isinstance(key, int):
            return key % self.capacity
        # Polynomial rolling sederhana untuk string
        total = 0
        for ch in str(key):
            total = (total * 31 + ord(ch)) % self.capacity
        return total

    def put(self, key, value):
        """Menyisipkan atau memperbarui pasangan key-value."""
        index = self._hash(key)
        current = self.buckets[index]

        # Periksa apakah key sudah ada
        while current is not None:
            if current.key == key:
                current.value = value
                return
            current = current.next

        # Jika belum ada, sisipkan node baru di awal Linked List
        new_node = HashNode(key, value)
        new_node.next = self.buckets[index]
        self.buckets[index] = new_node
        self._size += 1

    def get(self, key):
        """Mengembalikan nilai berdasarkan key, atau None jika tidak ditemukan."""
        index = self._hash(key)
        current = self.buckets[index]

        while current is not None:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def delete(self, key):
        """Menghapus pasangan key-value dari bucket."""
        index = self._hash(key)
        current = self.buckets[index]
        prev = None

        while current is not None:
            if current.key == key:
                if prev is None:
                    self.buckets[index] = current.next
                else:
                    prev.next = current.next
                self._size -= 1
                return True
            prev = current
            current = current.next
        return False


class HashTableLinearProbing:
    """Implementasi Hash Table dengan Open Addressing (Linear Probing) &
Rehashing."""
    _DELETED = object()

    def __init__(self, capacity=7, max_load_factor=0.7):
        self.capacity = capacity
        self.max_load_factor = max_load_factor
        self.keys = [None] * capacity
        self.values = [None] * capacity
        self._size = 0

    def __len__(self):
        return self._size

    def load_factor(self):
        """Menghitung Load Factor (alpha = n / m)."""
        return self._size / self.capacity

    def _hash(self, key):
        if isinstance(key, int):
            return key % self.capacity
        total = 0
        for ch in str(key):
            total = (total * 31 + ord(ch)) % self.capacity
        return total

    def _rehash(self, new_capacity):
        """Memperbesar ukuran tabel dan memetakan ulang seluruh kunci aktif."""
        old_keys = self.keys
        old_values = self.values

        self.capacity = new_capacity
        self.keys = [None] * new_capacity
        self.values = [None] * new_capacity
        self._size = 0

        for key, value in zip(old_keys, old_values):
            if key is not None and key is not self._DELETED:
                self.put(key, value)

    def put(self, key, value):
        """Menyisipkan atau memperbarui data menggunakan Linear Probing."""

        # Periksa apakah key sudah tersedia agar update tidak menambah size.
        index = self._hash(key)

        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]

            if current_key is None:
                break

            if current_key == key:
                self.values[probe_idx] = value
                return

        # Rehash otomatis ketika load factor melewati batas.
        if (self._size + 1) / self.capacity > self.max_load_factor:
            self._rehash(self.capacity * 2)

        index = self._hash(key)
        first_deleted_idx = None

        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]

            if current_key == key:
                self.values[probe_idx] = value
                return

            if current_key is self._DELETED:
                if first_deleted_idx is None:
                    first_deleted_idx = probe_idx

            elif current_key is None:
                target_idx = (
                    first_deleted_idx
                    if first_deleted_idx is not None
                    else probe_idx
                )

                self.keys[target_idx] = key
                self.values[target_idx] = value
                self._size += 1
                return

        # Jika tidak ada slot None, gunakan slot Tombstone yang ditemukan.
        if first_deleted_idx is not None:
            self.keys[first_deleted_idx] = key
            self.values[first_deleted_idx] = value
            self._size += 1

    def get(self, key):
        """Mencari nilai tanpa terputus oleh Tombstone."""
        index = self._hash(key)

        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]

            if current_key is None:
                return None

            if current_key is not self._DELETED and current_key == key:
                return self.values[probe_idx]

        return None

    def delete(self, key):
        """Menghapus key menggunakan penanda Tombstone."""
        index = self._hash(key)

        for i in range(self.capacity):
            probe_idx = (index + i) % self.capacity
            current_key = self.keys[probe_idx]

            if current_key is None:
                return False

            if current_key is not self._DELETED and current_key == key:
                self.keys[probe_idx] = self._DELETED
                self.values[probe_idx] = None
                self._size -= 1
                return True

        return False


if __name__ == "__main__":

    print("=== PENGUJIAN HASH TABLE CHAINING ===")

    ht = HashTableChaining(capacity=7)

    for k in [10, 24, 17, 18, 31]:
        ht.put(k, f"val-{k}")

    print("Jumlah data:", len(ht))

    for i, node in enumerate(ht.buckets):
        current = node
        chain = []

        while current is not None:
            chain.append(f"{current.key}:{current.value}")
            current = current.next

        print(f"Bucket {i}: {' -> '.join(chain) if chain else 'None'}")

    print("Data key 24:", ht.get(24))
    print("Hapus key 24:", ht.delete(24))
    print("Data key 24 setelah dihapus:", ht.get(24))

    print("\n=== PENGUJIAN LINEAR PROBING ===")

    ht_linear = HashTableLinearProbing(
        capacity=7,
        max_load_factor=1.0
    )

    for k in [10, 24, 17, 18, 31]:
        ht_linear.put(k, f"val-{k}")

    print("Isi keys:", ht_linear.keys)
    print("Isi values:", ht_linear.values)

    print("Hapus key 24:", ht_linear.delete(24))
    print("Data key 17:", ht_linear.get(17))

    print("\n=== PENGUJIAN REHASHING OTOMATIS ===")

    ht_auto = HashTableLinearProbing(
        capacity=7,
        max_load_factor=0.7
    )

    for k in range(1, 11):
        ht_auto.put(k, k * 10)

        print(
            f"Key: {k}, "
            f"Capacity: {ht_auto.capacity}, "
            f"Load Factor: {ht_auto.load_factor():.3f}"
        )