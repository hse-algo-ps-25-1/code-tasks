from shortest_path import shortest_path
from topological_sort import topological_sort


def main():
    graph = [[1, 2], [2], []]
    print(topological_sort(graph))
    print(shortest_path(graph, 0, 2))


if __name__ == "__main__":
    main()
