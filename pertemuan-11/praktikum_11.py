
from custom_queue import LinkedQueue


class GraphMatrix:
    """Representasi graf menggunakan Adjacency Matrix."""

    def __init__(self, num_vertices, directed=False):
        self.num_vertices = num_vertices
        self.directed = directed

        self.matrix = [
            [0 for _ in range(num_vertices)]
            for _ in range(num_vertices)
        ]

    def _validate_vertex(self, vertex):
        """Memvalidasi indeks simpul."""
        if not isinstance(vertex, int) or not (
            0 <= vertex < self.num_vertices
        ):
            raise IndexError(
                f"Indeks simpul {vertex} di luar jangkauan "
                f"(0..{self.num_vertices - 1})!"
            )

    def add_edge(self, u, v, weight=1):
        """Menambahkan sisi antara dua simpul."""
        self._validate_vertex(u)
        self._validate_vertex(v)

        self.matrix[u][v] = weight

        if not self.directed:
            self.matrix[v][u] = weight

    def remove_edge(self, u, v):
        """Menghapus sisi antara dua simpul."""
        self._validate_vertex(u)
        self._validate_vertex(v)

        self.matrix[u][v] = 0

        if not self.directed:
            self.matrix[v][u] = 0

    def is_adjacent(self, u, v):
        """Memeriksa hubungan langsung antara dua simpul."""
        self._validate_vertex(u)
        self._validate_vertex(v)

        return self.matrix[u][v] != 0

    def display(self):
        """Menampilkan Adjacency Matrix."""
        for row in self.matrix:
            print(" ".join(f"{value:2d}" for value in row))


class GraphList:
    """Representasi graf menggunakan Adjacency List."""

    def __init__(self, directed=False):
        self.adj_list = {}
        self.directed = directed

    def add_vertex(self, vertex):
        """Menambahkan simpul baru."""
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []

    def add_edge(self, u, v):
        """Menambahkan sisi dari simpul u ke simpul v."""
        self.add_vertex(u)
        self.add_vertex(v)

        if v not in self.adj_list[u]:
            self.adj_list[u].append(v)

        if not self.directed and u not in self.adj_list[v]:
            self.adj_list[v].append(u)

    def bfs(self, start_vertex):
        """Breadth-First Search menggunakan LinkedQueue."""
        if start_vertex not in self.adj_list:
            raise ValueError(
                f"Simpul awal '{start_vertex}' tidak ditemukan!"
            )

        visited = set()
        queue = LinkedQueue()
        result = []

        visited.add(start_vertex)
        queue.enqueue(start_vertex)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(neighbor)

        return result

    def dfs(self, start_vertex):
        """Depth-First Search menggunakan rekursi."""
        if start_vertex not in self.adj_list:
            raise ValueError(
                f"Simpul awal '{start_vertex}' tidak ditemukan!"
            )

        visited = set()
        result = []

        self._dfs_recursive(start_vertex, visited, result)

        return result

    def _dfs_recursive(self, current, visited, result):
        """Fungsi rekursif untuk DFS."""
        visited.add(current)
        result.append(current)

        for neighbor in self.adj_list[current]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, result)

    def has_cycle_undirected(self):
        """Mendeteksi siklus pada graf tak berarah."""
        if self.directed:
            raise ValueError(
                "Metode ini hanya untuk graf tak berarah."
            )

        visited = set()

        def _dfs_cycle(current, parent):
            visited.add(current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    if _dfs_cycle(neighbor, current):
                        return True

                elif neighbor != parent:
                    return True

            return False

        for vertex in self.adj_list:
            if vertex not in visited:
                if _dfs_cycle(vertex, None):
                    return True

        return False

    def shortest_path_bfs(self, start, goal):
        """Mencari jalur terpendek menggunakan BFS."""
        if start not in self.adj_list or goal not in self.adj_list:
            return None

        visited = {start}
        queue = LinkedQueue()

        queue.enqueue([start])

        while not queue.is_empty():
            path = queue.dequeue()
            current = path[-1]

            if current == goal:
                return path

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)

                    new_path = list(path)
                    new_path.append(neighbor)

                    queue.enqueue(new_path)

        return None


if __name__ == "__main__":

    # TUGAS 1: GRAPH MATRIX
    print("=== TUGAS 1: GRAPH MATRIX ===")

    graph_matrix = GraphMatrix(5, directed=False)

    edges_matrix = [
        (0, 1),
        (0, 2),
        (1, 3),
        (2, 3),
        (3, 4)
    ]

    for u, v in edges_matrix:
        graph_matrix.add_edge(u, v)

    graph_matrix.display()

    # TUGAS 2: GRAPH LIST
    print("\n=== TUGAS 2: GRAPH LIST ===")

    graph = GraphList(directed=False)

    edges = [
        ("Malang", "Surabaya"),
        ("Malang", "Blitar"),
        ("Surabaya", "Gresik"),
        ("Surabaya", "Mojokerto"),
        ("Blitar", "Kediri"),
        ("Mojokerto", "Kediri")
    ]

    for u, v in edges:
        graph.add_edge(u, v)

    print("Adjacency List:")
    for vertex, neighbors in graph.adj_list.items():
        print(f"{vertex}: {neighbors}")

    print("\nBFS:", graph.bfs("Malang"))
    print("DFS:", graph.dfs("Malang"))

    # TUGAS 3: CYCLE DETECTION
    print("\n=== TUGAS 3: CYCLE DETECTION ===")

    print(
        "Apakah graf memiliki siklus?",
        graph.has_cycle_undirected()
    )

    # SHORTEST PATH
    print("\n=== SHORTEST PATH BFS ===")

    shortest_path = graph.shortest_path_bfs(
        "Malang",
        "Kediri"
    )

    print("Jalur terpendek:", shortest_path)
    print("Jumlah hop:", len(shortest_path) - 1)
