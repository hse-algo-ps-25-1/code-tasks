LENGTH_NOT_INT = "Длина строки не является целым числом"
LENGTH_NOT_POS = "Длина строки меньше единицы"
NOT_INT_VALUE_TEMPL = "Параметр {0} не является целым числом"
NEGATIVE_VALUE_TEMPL = "Параметр {0} отрицательный"
N_LESS_THAN_K_ERROR_MSG = "Параметр n меньше чем k"


def generate_strings(length: int) -> list[str]:
    """Возвращает строки заданной длины, состоящие из 0 и 1, где никакие
    два нуля не стоят рядом.
    """
    if length.__class__ != int:
        raise TypeError(LENGTH_NOT_INT)
    if length < 1:
        raise ValueError(LENGTH_NOT_POS)

    def generate_zero(z):
        if z == 0:
            return [""]

        if z == 1:
            return ["0"]

        result = []

        for i in generate_one(z - 1):
            result.append("0" + i)

        return result

    def generate_one(o):
        if o == 0:
            return [""]

        if o == 1:
            return ["1"]

        result = []

        for i in generate_zero(o - 1):
            result.append("1" + i)

        for i in generate_one(o - 1):
            result.append("1" + i)
        return result

    return generate_zero(length) + generate_one(length)
    """
    :param length: длина строки, целое число не меньше 1
    :raise TypeError: если length не целое
    :raise ValueError: если length меньше единицы
    :return: список строк
    """


def binomial_coefficient_iter(n: int, k: int) -> int:
    """Вычисляет биномиальный коэффициент из n по k итеративно."""
    if n.__class__ != int:
        raise TypeError(NOT_INT_VALUE_TEMPL.format("n"))
    if k.__class__ != int:
        raise TypeError(NOT_INT_VALUE_TEMPL.format("k"))
    if n < 0:
        raise ValueError(NEGATIVE_VALUE_TEMPL.format("n"))
    if k < 0:
        raise ValueError(NEGATIVE_VALUE_TEMPL.format("k"))
    if n < k:
        raise ValueError(N_LESS_THAN_K_ERROR_MSG)

    prev = [1]
    for i in range(1, n + 1):
        cur = [1]
        for j in range(1, i):
            cur.append(prev[j - 1] + prev[j])
        cur.append(1)
        prev = cur

    return prev[k]

    """
    :param n: число элементов множества
    :param k: число выбираемых элементов
    :raise TypeError: если n или k не целое
    :raise ValueError: если n или k отрицательные либо n меньше k
    :return: значение биномиального коэффициента
    """


def binomial_coefficient_rec(n: int, k: int) -> int:
    """Вычисляет биномиальный коэффициент из n по k рекурсивно
    по правилу Паскаля.
    """
    if n.__class__ != int:
        raise TypeError(NOT_INT_VALUE_TEMPL.format("n"))
    if k.__class__ != int:
        raise TypeError(NOT_INT_VALUE_TEMPL.format("k"))
    if n < 0:
        raise ValueError(NEGATIVE_VALUE_TEMPL.format("n"))
    if k < 0:
        raise ValueError(NEGATIVE_VALUE_TEMPL.format("k"))
    if n < k:
        raise ValueError(N_LESS_THAN_K_ERROR_MSG)

    if k == 0 or k == n:
        return 1

    return binomial_coefficient_rec(n - 1, k) + binomial_coefficient_rec(n - 1, k - 1)

    """
    :param n: число элементов множества
    :param k: число выбираемых элементов
    :raise TypeError: если n или k не целое
    :raise ValueError: если n или k отрицательные либо n меньше k
    :return: значение биномиального коэффициента
    """


def main():
    n = 2
    print(f"Строки длиной {n}:\n{generate_strings(n)}")

    n = 30
    k = 20
    print(
        f"Биномиальный коэффициент (итеративно) при n, k ({n}, {k}) = ",
        binomial_coefficient_iter(n, k),
    )
    n = 5
    k = 2
    print(
        f"Биномиальный коэффициент (рекурсивно) при n, k ({n}, {k}) = ",
        binomial_coefficient_rec(n, k),
    )


if __name__ == "__main__":
    main()
