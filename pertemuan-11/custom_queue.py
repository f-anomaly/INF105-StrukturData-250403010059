
class QueueNode:
    """Node untuk implementasi Linked Queue."""

    __slots__ = ("data", "next")

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    """Implementasi Queue menggunakan Linked List."""

    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def is_empty(self):
        """Memeriksa apakah Queue kosong."""
        return self._front is None

    def enqueue(self, data):
        """Menambahkan data ke belakang Queue."""
        new_node = QueueNode(data)

        if self.is_empty():
            self._front = new_node
            self._rear = new_node
        else:
            self._rear.next = new_node
            self._rear = new_node

        self._size += 1

    def dequeue(self):
        """Mengambil data dari depan Queue."""
        if self.is_empty():
            raise IndexError("Queue Underflow: Antrean kosong!")

        removed_data = self._front.data
        self._front = self._front.next

        if self._front is None:
            self._rear = None

        self._size -= 1

        return removed_data

    def peek(self):
        """Melihat data paling depan."""
        if self.is_empty():
            raise IndexError("Queue kosong!")

        return self._front.data

    def size(self):
        """Mengembalikan jumlah elemen Queue."""
        return self._size

    def __len__(self):
        return self._size
