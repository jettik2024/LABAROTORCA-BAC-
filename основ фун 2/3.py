# Файл: 3.py

def calc_avg(numbers: list[int | float]) -> float:
    """Вычисляет среднее арифметическое элементов списка чисел.

    Args:
        numbers: Список целых или дробных чисел.

    Returns:
        Среднее значение элементов списка (float) или 0.0, если список пуст.
    """
    if not numbers:
        return 0.0

    return sum(numbers) / len(numbers)


def fmt_fio(parts: list[str], capitalize: bool = True) -> str:
    """Объединяет части ФИО из списка в единую строку с опциональным форматированием регистра.

    Args:
        parts: Список строк, содержащий части ФИО (например, фамилию, имя, отчество).
        capitalize: Если True, приводит каждое слово к виду с заглавной буквы. По умолчанию True.

    Returns:
        Отформатированная строка с полным именем.
    """
    fio = " ".join(parts)

    if capitalize:
        return fio.title()

    return fio


def filter_scores(data_dict: dict[str, int | float], min_value: int | float) -> dict[str, int | float]:
    """Фильтрует словарь с оценками, оставляя только предметы с баллом не ниже заданного.

    Args:
        data_dict: Словарь, где ключ — название предмета (str), а значение — балл (int или float).
        min_value: Минимальный проходной балл для включения в результат.

    Returns:
        Новый словарь, содержащий только пары ключ-значение, удовлетворяющие условию.
    """
    result = {}

    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value

    return result


# Примеры использования
if __name__ == "__main__":
    print(calc_avg([10, 20, 30, 40]))

    print(fmt_fio(["петров", "иван", "сергеевич"]))
    print(fmt_fio(["сидорова", "анна", "валерьевна"], capitalize=False))

    scores = {"math": 95, "history": 78, "english": 88, "art": 92}
    print(filter_scores(scores, 90))
