from directed_cycle_error import DirectedCycleError
from graph_validation import validate_graph
from stack import Stack
from traversal import VertexState, traverse


def topological_sort(graph: list[list[int]]) -> list[int]:
    """Возвращает вершины орграфа в топологическом порядке.

    graph — список списков. Вершины — индексы 0, 1, ..., n - 1.
    graph[i] — концы дуг, выходящих из i. Результат содержит каждую вершину
    один раз, и начало каждой дуги стоит в нём раньше конца.

    :param graph: списки смежности орграфа
    :raises TypeError: Граф задают списком списков целых номеров вершин
    :raises ValueError: Номер вершины вне диапазона
    :raises DirectedCycleError: В орграфе есть ориентированный цикл
    :return: номера вершин в топологическом порядке
    """
    validate_graph(graph)
    finish_order = []

    traverse(
        graph,
        range(len(graph)),
        Stack(),
        on_edge=_check_back_edge,
        on_finish=finish_order.append,
    )
    return finish_order[::-1]


def _check_back_edge(_vertex: int, _neighbor: int, neighbor_state: VertexState) -> None:
    """Со стеком открыты только вершины текущего пути.

    Поэтому дуга в открытую вершину замыкает цикл.
    """
    if neighbor_state == VertexState.OPEN:
        raise DirectedCycleError()
