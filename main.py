def get_tridiagonal_determinant(matrix: list[list[int]]) -> int:
    """Рекурсивное вычисление определителя трёхдиагональной матрицы разложением.

    :param matrix: квадратная целочисленная трёхдиагональная матрица
        порядка не меньше 1 с постоянными значениями на каждой
        из трёх диагоналей
    :raises Exception: если matrix не является такой матрицей
    :return: значение определителя
    """

    if len(matrix) != len(matrix[0]):
        raise Exception("Матрица не квадратная")

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if abs(i - j) > 1 and matrix[i][j] != 0:
                raise Exception("Матрица не трехдиагональная")

    if len(matrix) == 0:
        return 0
    elif len(matrix) == 1:
        return matrix[0][0]
    elif len(matrix) == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    k = len(matrix)
    submatrix = []
    subsubmatrix = [] # mda :/

    for i in range(k - 1):
        submatrix.append(matrix[i][:-1])

    for i in range(k - 2):
        subsubmatrix.append(matrix[i][:-2])

    return (
        matrix[k - 1][k - 1] *
        get_tridiagonal_determinant(submatrix) -
        matrix[k - 1][k - 2] *
        matrix[k - 2][k - 1] *
        get_tridiagonal_determinant(subsubmatrix)
    )

    pass


def main():
    matrix = [[2, -3, 0, 0], [5, 2, -3, 0], [0, 5, 2, -3], [0, 0, 5, 2]]
    print("Трехдиагональная матрица")
    for row in matrix:
        print(row)

    print(f"Определитель матрицы равен {get_tridiagonal_determinant(matrix)}")


if __name__ == "__main__":
    main()
