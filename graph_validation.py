GRAPH_TYPE_MESSAGE = "Граф задают списком списков целых номеров вершин"
VERTEX_TYPE_MESSAGE = "Номер вершины должен быть целым числом"
VERTEX_RANGE_MESSAGE = "Номер вершины вне диапазона"


def validate_graph(graph: list[list[int]]) -> None:
    """Проверяет граф, сначала типы во всём графе, затем диапазон номеров вершин."""
    if type(graph) is not list:
        raise TypeError(GRAPH_TYPE_MESSAGE)
    for neighbors in graph:
        if type(neighbors) is not list:
            raise TypeError(GRAPH_TYPE_MESSAGE)
        for vertex in neighbors:
            if type(vertex) is not int:
                raise TypeError(GRAPH_TYPE_MESSAGE)
    for neighbors in graph:
        for vertex in neighbors:
            if not 0 <= vertex < len(graph):
                raise ValueError(VERTEX_RANGE_MESSAGE)


def validate_vertex(vertex: int, vertex_count: int) -> None:
    """Проверяет, что номер вершины целый и лежит в диапазоне."""
    if type(vertex) is not int:
        raise TypeError(VERTEX_TYPE_MESSAGE)
    if not 0 <= vertex < vertex_count:
        raise ValueError(VERTEX_RANGE_MESSAGE)
