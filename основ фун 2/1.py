def sum_numbers(*args: int | float) -> int | float:
    """Вычисляет сумму произвольного количества переданных чисел.

    Args:
        *args: Произвольное количество числовых аргументов (int или float).

    Returns:
        Сумма всех переданных чисел.
    """
    return sum(args)


# Пример вызова
print(sum_numbers(1, 2, 3, 4, 5))
