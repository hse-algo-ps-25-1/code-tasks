import unittest
from queue import Queue

from stack import Stack
from traversal import VertexState, traverse

GRAPH_WITH_REPEATED_ARC = [[1, 2, 1], [3], [3], [], []]
STARTS_WITH_REPEATS = (0, 1, 0, 4)


class TraversalLog:
    """Запоминает вызовы процедур обхода в порядке вызова"""

    def __init__(self):
        self.events = []

    def on_open(self, vertex, predecessor):
        self.events.append(("open", vertex, predecessor))

    def on_edge(self, vertex, neighbor, neighbor_state):
        self.events.append(("edge", vertex, neighbor, neighbor_state))

    def on_finish(self, vertex):
        self.events.append(("finish", vertex))


def traversal_events(open_vertices):
    log = TraversalLog()
    traverse(
        GRAPH_WITH_REPEATED_ARC,
        STARTS_WITH_REPEATS,
        open_vertices,
        on_open=log.on_open,
        on_edge=log.on_edge,
        on_finish=log.on_finish,
    )
    return log.events


class TestTraversal(unittest.TestCase):
    """Один обход, порядок задает контейнер"""

    def test_stack_gives_depth_first_order(self):
        """Со стеком обход в глубину, повторы дуги и начал ничего не открывают"""
        self.assertEqual(
            traversal_events(Stack()),
            [
                ("open", 0, None),
                ("edge", 0, 1, VertexState.UNOPENED),
                ("open", 1, 0),
                ("edge", 1, 3, VertexState.UNOPENED),
                ("open", 3, 1),
                ("finish", 3),
                ("finish", 1),
                ("edge", 0, 2, VertexState.UNOPENED),
                ("open", 2, 0),
                ("edge", 2, 3, VertexState.PROCESSED),
                ("finish", 2),
                ("edge", 0, 1, VertexState.PROCESSED),
                ("finish", 0),
                ("open", 4, None),
                ("finish", 4),
            ],
        )

    def test_queue_gives_breadth_first_order(self):
        """С очередью тот же обход в ширину, дуги ведут и в открытые вершины"""
        self.assertEqual(
            traversal_events(Queue()),
            [
                ("open", 0, None),
                ("edge", 0, 1, VertexState.UNOPENED),
                ("open", 1, 0),
                ("edge", 0, 2, VertexState.UNOPENED),
                ("open", 2, 0),
                ("edge", 0, 1, VertexState.OPEN),
                ("finish", 0),
                ("edge", 1, 3, VertexState.UNOPENED),
                ("open", 3, 1),
                ("finish", 1),
                ("edge", 2, 3, VertexState.OPEN),
                ("finish", 2),
                ("finish", 3),
                ("open", 4, None),
                ("finish", 4),
            ],
        )


if __name__ == "__main__":
    unittest.main()
