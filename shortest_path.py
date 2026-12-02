from functools import partial
from queue import Queue

from graph_validation import validate_graph, validate_vertex
from traversal import traverse
from unreachable_vertex_error import UnreachableVertexError


def shortest_path(graph: list[list[int]], start: int, goal: int) -> list[int]:
    """Возвращает кратчайший по числу рёбер путь из start в goal.

    graph — список списков. Вершины — индексы 0, 1, ..., n - 1.
    graph[i] — концы дуг, выходящих из i. Путь содержит start и goal.
    При start == goal путь состоит из одной вершины. Списки смежности
    при этом всё равно проверяются.

    :param graph: списки смежности орграфа
    :param start: номер начальной вершины
    :param goal: номер конечной вершины
    :raises TypeError: Граф задают списком списков целых номеров вершин
    :raises TypeError: Номер вершины должен быть целым числом
    :raises ValueError: Номер вершины вне диапазона
    :raises UnreachableVertexError: Вершина недостижима
    :return: вершины кратчайшего пути
    """
    validate_graph(graph)
    vertex_count = len(graph)
    validate_vertex(start, vertex_count)
    validate_vertex(goal, vertex_count)

    if start == goal:
        return [start]

    predecessors: list[int | None] = [None] * vertex_count
    remember_predecessor = partial(_remember_predecessor, predecessors)
    traverse(graph, (start,), Queue(), on_open=remember_predecessor)
    if predecessors[goal] is None:
        raise UnreachableVertexError()
    return _build_path(predecessors, goal)


def _remember_predecessor(
    predecessors: list[int | None], vertex: int, predecessor: int | None
) -> None:
    predecessors[vertex] = predecessor


def _build_path(predecessors: list[int | None], goal: int) -> list[int]:
    path = []
    current_vertex = goal
    while current_vertex is not None:
        path.append(current_vertex)
        current_vertex = predecessors[current_vertex]
    path.reverse()
    return path
