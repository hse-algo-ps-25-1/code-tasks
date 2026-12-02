from collections.abc import Callable, Iterable, Iterator
from enum import IntEnum
from typing import Protocol

OpenVertex = tuple[int, Iterator[int]]


class OpenVertices(Protocol):
    """Операции контейнера, которыми пользуется обход."""

    def push(self, value: OpenVertex, /) -> None: ...

    def peek(self) -> OpenVertex: ...

    def pop(self) -> OpenVertex: ...

    def is_empty(self) -> bool: ...


class VertexState(IntEnum):
    """Состояния вершины при обходе."""

    UNOPENED = 0
    OPEN = 1
    PROCESSED = 2


def traverse(
    graph: list[list[int]],
    starts: Iterable[int],
    open_vertices: OpenVertices,
    *,
    on_open: Callable[[int, int | None], None] | None = None,
    on_edge: Callable[[int, int, VertexState], None] | None = None,
    on_finish: Callable[[int], None] | None = None,
) -> None:
    """Обходит проверенный граф с заданным, изначально пустым контейнером.

    Начала обхода берутся по очереди, каждое ещё не открытое начинает
    новый обход. Порядок вершин задают операции контейнера, а дуги вершины
    просматриваются в порядке её списка смежности.

    on_open получает вершину и её предшественника (None для начала обхода).
    on_edge получает начало и конец дуги и состояние конца в момент просмотра.
    on_finish вызывается после просмотра всех исходящих дуг вершины.
    """
    vertex_states = [VertexState.UNOPENED] * len(graph)

    for start_vertex in starts:
        if vertex_states[start_vertex] != VertexState.UNOPENED:
            continue
        _open_vertex(start_vertex, None, graph, vertex_states, open_vertices, on_open)

        while not open_vertices.is_empty():
            current_vertex, remaining_neighbors = open_vertices.peek()
            neighbor = next(remaining_neighbors, None)
            if neighbor is None:
                open_vertices.pop()
                vertex_states[current_vertex] = VertexState.PROCESSED
                if on_finish is not None:
                    on_finish(current_vertex)
                continue

            neighbor_state = vertex_states[neighbor]
            if on_edge is not None:
                on_edge(current_vertex, neighbor, neighbor_state)
            if neighbor_state == VertexState.UNOPENED:
                _open_vertex(
                    neighbor,
                    current_vertex,
                    graph,
                    vertex_states,
                    open_vertices,
                    on_open,
                )


def _open_vertex(
    vertex: int,
    predecessor: int | None,
    graph: list[list[int]],
    vertex_states: list[VertexState],
    open_vertices: OpenVertices,
    on_open: Callable[[int, int | None], None] | None,
) -> None:
    vertex_states[vertex] = VertexState.OPEN
    open_vertices.push((vertex, iter(graph[vertex])))
    if on_open is not None:
        on_open(vertex, predecessor)
