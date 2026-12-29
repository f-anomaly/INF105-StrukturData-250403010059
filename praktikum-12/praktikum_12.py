"""Praktikum 12: Binary Heap dan ADT Priority Queue.

Implementasi MinHeap, MaxHeap, Heap Sort, dan TaskPriorityQueue
menggunakan array 1D dengan indeks 0-based.
"""


class MinHeap:
    """Implementasi Min-Heap kustom berbasis Array 1D (0-based index)."""

    def __init__(self):
        self._heap = []

    def __len__(self):
        return len(self._heap)

    def is_empty(self):
        return len(self._heap) == 0

    def _parent(self, i):
        return (i - 1) // 2

    def _left(self, i):
        return 2 * i + 1

    def _right(self, i):
        return 2 * i + 2

    def peek(self):
        """Mengembalikan elemen terkecil tanpa menghapusnya - O(1)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")
        return self._heap[0]

    def insert(self, value):
        """Menyisipkan elemen dan menjaga sifat Min-Heap - O(log N)."""
        self._heap.append(value)
        self._heapify_up(len(self._heap) - 1)

    def _heapify_up(self, i):
        while i > 0 and self._heap[i] < self._heap[self._parent(i)]:
            parent = self._parent(i)
            self._heap[i], self._heap[parent] = (
                self._heap[parent],
                self._heap[i],
            )
            i = parent

    def extract_min(self):
        """Menghapus dan mengembalikan elemen terkecil - O(log N)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")

        min_value = self._heap[0]
        last_value = self._heap.pop()

        if not self.is_empty():
            self._heap[0] = last_value
            self._heapify_down(0)

        return min_value

    def _heapify_down(self, i):
        n = len(self._heap)

        while True:
            smallest = i
            left = self._left(i)
            right = self._right(i)

            if left < n and self._heap[left] < self._heap[smallest]:
                smallest = left
            if right < n and self._heap[right] < self._heap[smallest]:
                smallest = right

            if smallest == i:
                break

            self._heap[i], self._heap[smallest] = (
                self._heap[smallest],
                self._heap[i],
            )
            i = smallest


class MaxHeap:
    """Implementasi Max-Heap kustom berbasis Array 1D (0-based index)."""

    def __init__(self):
        self._heap = []

    def __len__(self):
        return len(self._heap)

    def is_empty(self):
        return len(self._heap) == 0

    def _parent(self, i):
        return (i - 1) // 2

    def _left(self, i):
        return 2 * i + 1

    def _right(self, i):
        return 2 * i + 2

    def insert(self, value):
        """Menyisipkan elemen dan menjaga sifat Max-Heap - O(log N)."""
        self._heap.append(value)
        self._heapify_up(len(self._heap) - 1)

    def _heapify_up(self, i):
        while i > 0 and self._heap[i] > self._heap[self._parent(i)]:
            parent = self._parent(i)
            self._heap[i], self._heap[parent] = (
                self._heap[parent],
                self._heap[i],
            )
            i = parent

    def extract_max(self):
        """Menghapus dan mengembalikan elemen terbesar - O(log N)."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")

        max_value = self._heap[0]
        last_value = self._heap.pop()

        if not self.is_empty():
            self._heap[0] = last_value
            self._heapify_down(0)

        return max_value

    def _heapify_down(self, i):
        n = len(self._heap)

        while True:
            largest = i
            left = self._left(i)
            right = self._right(i)

            if left < n and self._heap[left] > self._heap[largest]:
                largest = left
            if right < n and self._heap[right] > self._heap[largest]:
                largest = right

            if largest == i:
                break

            self._heap[i], self._heap[largest] = (
                self._heap[largest],
                self._heap[i],
            )
            i = largest


def heap_sort_ascending(data_list):
    """Mengurutkan daftar dari kecil ke besar menggunakan MinHeap.

    Kompleksitas waktu: O(N log N).
    """
    heap = MinHeap()
    for item in data_list:
        heap.insert(item)

    sorted_result = []
    while not heap.is_empty():
        sorted_result.append(heap.extract_min())

    return sorted_result


class TaskPriorityQueue:
    """ADT Priority Queue untuk penjadwalan tugas CPU berbasis MinHeap."""

    def __init__(self):
        self._heap = MinHeap()
        self._counter = 0

    def is_empty(self):
        return self._heap.is_empty()

    def insert_task(self, priority, task_name):
        """Menambahkan tugas; angka prioritas lebih kecil lebih mendesak."""
        # Counter menjaga urutan FIFO jika prioritas beberapa tugas sama.
        self._heap.insert((priority, self._counter, task_name))
        self._counter += 1

    def get_highest_priority_task(self):
        """Mengambil tugas dengan prioritas tertinggi (angka terkecil)."""
        if self.is_empty():
            raise IndexError("Antrean tugas kosong!")

        priority, _, task_name = self._heap.extract_min()
        return priority, task_name


if __name__ == "__main__":
    print("=== DEMO MIN-HEAP ===")
    min_heap = MinHeap()
    for number in [40, 20, 60, 10, 50, 30]:
        min_heap.insert(number)

    print("Array MinHeap:", min_heap._heap)
    print("extract_min pertama:", min_heap.extract_min())
    print("Array setelah ekstraksi pertama:", min_heap._heap)
    print("extract_min kedua:", min_heap.extract_min())
    print("Array setelah ekstraksi kedua:", min_heap._heap)

    print("\n=== DEMO MAX-HEAP ===")
    max_heap = MaxHeap()
    for number in [90, 80, 70, 30, 10, 60, 50]:
        max_heap.insert(number)
    print("MaxHeap awal:", max_heap._heap)
    max_heap.insert(95)
    print("Setelah insert(95):", max_heap._heap)
    print("extract_max:", max_heap.extract_max())
    print("Setelah extract_max:", max_heap._heap)

    print("\n=== DEMO HEAP SORT ===")
    data = [38, 27, 43, 3, 9, 82, 10]
    print("Data awal:", data)
    print("Hasil urut:", heap_sort_ascending(data))

    print("\n=== DEMO CPU TASK SCHEDULING ===")
    pq = TaskPriorityQueue()
    tasks = [
        (3, "Compile Kode User"),
        (1, "Interrupt Keyboard"),
        (5, "Update Antivirus"),
        (1, "Handle Memory Fault"),
        (2, "Render Frame UI"),
    ]
    for priority, task_name in tasks:
        pq.insert_task(priority, task_name)

    print("Urutan eksekusi:")
    while not pq.is_empty():
        print(pq.get_highest_priority_task())
