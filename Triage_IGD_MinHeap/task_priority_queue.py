
class TaskPriorityQueue:
    """Min-Heap antrean triage menggunakan Array 1D."""

    def __init__(self):
        self.heap = []
        self.arrival_counter = 0

    def _sift_up(self, index):
        """Memperbaiki heap dari bawah ke atas."""
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index][:2] < self.heap[parent][:2]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent],
                    self.heap[index]
                )
                index = parent
            else:
                break

    def insert(self, priority, name):
        """Memasukkan pasien ke antrean."""
        self.arrival_counter += 1

        patient = (priority, self.arrival_counter, name)
        self.heap.append(patient)

        self._sift_up(len(self.heap) - 1)

    def _sift_down(self, index):
        """Memperbaiki heap dari atas ke bawah."""
        size = len(self.heap)

        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if (
                left < size
                and self.heap[left][:2] < self.heap[smallest][:2]
            ):
                smallest = left

            if (
                right < size
                and self.heap[right][:2] < self.heap[smallest][:2]
            ):
                smallest = right

            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = (
                self.heap[smallest],
                self.heap[index]
            )

            index = smallest

    def extract_min(self):
        """Mengambil dan menghapus pasien dengan prioritas tertinggi."""
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        minimum = self.heap[0]

        self.heap[0] = self.heap.pop()
        self._sift_down(0)

        return minimum

    def peek_next_patient(self):
        """Melihat pasien berikutnya tanpa menghapusnya (O(1))."""
        if not self.heap:
            return None

        return self.heap[0]

    def display(self):
        """Menampilkan isi Array Min-Heap."""
        if not self.heap:
            print("Antrean kosong.")
            return

        for priority, arrival, name in self.heap:
            print(
                f"Level {priority} | "
                f"Kedatangan ke-{arrival} | {name}"
            )
