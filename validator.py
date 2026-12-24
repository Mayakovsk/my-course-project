"""Валидация учебного псевдокода."""


def validate_input(code):
    if not code or not code.strip():
        raise ValueError("Ошибка: пустой входной код")

    # Проверка наличия основных компонентов
    if "программа" not in code or "конец." not in code:
        raise ValueError("Ошибка: отсутствует начало или конец программы")

    # Проверка, что "конец." находится в конце кода
    if not code.strip().endswith("конец."):
        raise ValueError("Ошибка: 'конец.' должен быть в конце программы")

    # Проверка наличия переменных
    if "переменные" not in code:
        raise ValueError("Ошибка: отсутствует объявление переменных")

    # Проверка, что переменные объявлены до использования
    var_pos = code.find("переменные")
    input_pos = code.find("ввод")
    if input_pos != -1 and var_pos > input_pos:
        raise ValueError("Ошибка: переменные должны быть объявлены до ввода")

    # Проверка наличия ввода и вывода
    if "ввод" not in code:
        raise ValueError("Ошибка: отсутствует команда ввода")
    if "вывод" not in code:
        raise ValueError("Ошибка: отсутствует команда вывода")

    # Проверка конструкции условий
    if "если" in code:
        if "равен" not in code:
            raise ValueError("Ошибка: некорректная конструкция условия")
        if "[" not in code or "]" not in code:
            raise ValueError("Ошибка: условия должны быть внутри квадратных скобок")
        start = code.find("[")
        end = code.find("]")
        if start == -1 or end == -1 or end < start:
            raise ValueError("Ошибка: некорректные границы условия")
        branch_count = code[start:end].count(" то")
        if branch_count == 0:
            raise ValueError("Ошибка: условие не содержит веток")