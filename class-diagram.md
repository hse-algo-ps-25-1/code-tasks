# Диаграмма классов

```mermaid
classDiagram
    direction TB

    namespace Задачи {
        class main {
            <<module>>
            +main()
        }

        class topological_sort {
            <<module>>
            +topological_sort(graph) list[int]
            -_check_back_edge(_vertex, _neighbor, neighbor_state)
        }

        class shortest_path {
            <<module>>
            +shortest_path(graph, start, goal) list[int]
            -_remember_predecessor(predecessors, vertex, predecessor)
            -_build_path(predecessors, goal) list[int]
        }

        class graph_validation {
            <<module>>
            +GRAPH_TYPE_MESSAGE: str
            +VERTEX_TYPE_MESSAGE: str
            +VERTEX_RANGE_MESSAGE: str
            +validate_graph(graph)
            +validate_vertex(vertex, vertex_count)
        }

        class DirectedCycleError {
            <<Exception>>
            +#95;#95;init#95;#95;()
        }

        class UnreachableVertexError {
            <<Exception>>
            +#95;#95;init#95;#95;()
        }
    }

    namespace Стек {
        class Stack {
            -_items: LinkedList
            +#95;#95;init#95;#95;()
            +is_empty() bool
            +#95;#95;len#95;#95;() int
            +push(value)
            +pop()
            +peek()
        }

        class LinkedList {
            +head: ListNode | None
            +size: int
            +#95;#95;init#95;#95;()
            +append(value)
            +insert(index, value)
            +remove(value)
            +index(value) int | None
            +#95;#95;len#95;#95;() int
            +#95;#95;iter#95;#95;() Iterator
            +#95;#95;str#95;#95;() str
        }

        class ListNode {
            +value
            +next: ListNode | None
            +#95;#95;init#95;#95;(value, next=None)
        }
    }

    namespace Обход {
        class traversal {
            <<module>>
            +OpenVertex = tuple[int, Iterator[int]]
            +traverse(graph, starts, open_vertices, *, on_open=None, on_edge=None, on_finish=None)
            -_open_vertex(vertex, predecessor, graph, vertex_states, open_vertices, on_open)
        }

        class OpenVertices {
            <<Protocol>>
            +push(value: OpenVertex)
            +peek() OpenVertex
            +pop() OpenVertex
            +is_empty() bool
        }

        class VertexState {
            <<IntEnum>>
            UNOPENED
            OPEN
            PROCESSED
        }
    }

    namespace Очередь {
        class Queue {
            -_items: DoublyLinkedList
            +#95;#95;init#95;#95;()
            +is_empty() bool
            +#95;#95;len#95;#95;() int
            +enqueue(value)
            +dequeue()
            +push(value)
            +pop()
            +peek()
            -_head_entry() _QueueEntry
        }

        class _QueueEntry {
            +value
            +#95;#95;init#95;#95;(value)
        }

        class DoublyLinkedList {
            +head: DoublyListNode | None
            +tail: DoublyListNode | None
            +size: int
            +#95;#95;init#95;#95;()
            +append(value)
            +insert(index, value)
            +remove(value)
            +index(value) int | None
            +#95;#95;len#95;#95;() int
            +#95;#95;iter#95;#95;()
            +#95;#95;reversed#95;#95;()
            +#95;#95;str#95;#95;() str
        }

        class DoublyListNode {
            +value
            +prev: DoublyListNode | None
            +next: DoublyListNode | None
            +#95;#95;init#95;#95;(value, prev=None, next=None)
        }
    }

    main ..> topological_sort
    main ..> shortest_path
    topological_sort ..> traversal : on_edge, on_finish
    shortest_path ..> traversal : on_open
    topological_sort ..> graph_validation
    shortest_path ..> graph_validation
    topological_sort ..> Stack : создаёт
    shortest_path ..> Queue : создаёт
    topological_sort ..> DirectedCycleError : бросает
    shortest_path ..> UnreachableVertexError : бросает
    traversal ..> OpenVertices : open_vertices
    traversal ..> VertexState : состояния вершин
    topological_sort ..> VertexState : OPEN
    Stack ..|> OpenVertices
    Queue ..|> OpenVertices
    Stack *-- LinkedList : _items
    LinkedList *-- ListNode : head
    ListNode o-- ListNode : next
    Queue *-- DoublyLinkedList : _items
    Queue ..> _QueueEntry : создаёт
    DoublyLinkedList *-- DoublyListNode : head, tail
    DoublyListNode o-- DoublyListNode : prev, next

    note for traversal "on_open(vertex, predecessor)<br>on_edge(vertex, neighbor, neighbor_state)<br>on_finish(vertex)"
```
