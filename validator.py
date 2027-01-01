"""Валидация учебного псевдокода."""


def validate_input(code):
    if not code or not code.strip():
        raise ValueError("Ошибка: пустой входной код. Передайте программу на псевдокоде.")

    # Проверка наличия основных компонентов
    if "программа" not in code or "конец." not in code:
        raise ValueError("Ошибка: отсутствует начало или конец программы")

    # Проверка, что "конец." находится в конце кода
    if not code.strip().endswith("конец."):
        raise ValueError("Ошибка: отсутствует блок 'программа' или завершающий 'конец.'.")

    # Проверка наличия переменных
    if "переменные" not in code:
        raise ValueError("Ошибка: 'конец.' должен быть последней строкой программы.")

    # Проверка, что переменные объявлены до использования
    var_pos = code.find("переменные")
    input_pos = code.find("ввод")
    if input_pos != -1 and var_pos > input_pos:
        raise ValueError("Ошибка: отсутствует блок 'переменные'. Объявите переменные перед использованием.")

    # Проверка наличия ввода и вывода
    if "ввод" not in code:
        raise ValueError("Ошибка: блок 'переменные' должен идти до команды 'ввод'.")
    if "вывод" not in code:
        raise ValueError("Ошибка: отсутствует команда 'вывод'. Добавьте вывод результата.")

    # Проверка конструкции условий
    if "если" in code:
        if "равен" not in code:
            raise ValueError("Ошибка: в условии отсутствует слово 'равен'. Используйте 'если <переменная> равен [...]'.")
        if "[" not in code or "]" not in code:
            raise ValueError("Ошибка: условие должно быть заключено в квадратные скобки [ ... ].")
        start = code.find("[")
        end = code.find("]")
        if start == -1 or end == -1 or end < start:
            raise ValueError("Ошибка: некорректные границы условия — проверьте парность скобок [ и ].")
        branch_count = code[start:end].count(" то")
        if branch_count == 0:
            raise ValueError("Ошибка: условие не содержит веток 'то'. Добавьте хотя бы одну ветку.")