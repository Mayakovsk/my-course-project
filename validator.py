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
        
        # Проверка, что переменные не дублируются в объявлении
    var_line = ""
    for line in code.splitlines():
        if "переменные" in line:
            var_line = line
            break
    if var_line:
        # Извлекаем часть после "переменные"
        decl = var_line.split("переменные", 1)[1]
        # Убираем типы (всё после ":")
        if ":" in decl:
            names_part = decl.split(":")[0]
        else:
            names_part = decl
        # Разбиваем по запятым и убираем пробелы
        names = [n.strip() for n in names_part.replace(";", ",").split(",") if n.strip()]
        if len(names) != len(set(names)):
            raise ValueError("Ошибка: обнаружены дублирующиеся переменные в объявлении.")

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

    if "если" in code:
        if "равен" not in code and " то" not in code:
            raise ValueError("Ошибка: в условии отсутствует слово 'равен' или 'то'. ...")
        if "равен" in code:
            if "[" not in code or "]" not in code:
                raise ValueError("Ошибка: условие должно быть заключено в квадратные скобки [ ... ].")
            start = code.find("[")
            end = code.find("]")
            if start == -1 or end == -1 or end < start:
                raise ValueError("Ошибка: некорректные границы условия — проверьте парность скобок [ и ].")
            branch_count = code[start:end].count(" то")
            if branch_count == 0:
                raise ValueError("Ошибка: условие не содержит веток 'то'. Добавьте хотя бы одну ветку.")