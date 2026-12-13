def validate_input(code):
    # Проверка наличия основных компонентов
    if "программа" not in code or "конец." not in code:
        raise ValueError("Ошибка: отсутствует начало или конец программы")
    
    # Проверка наличия переменных
    if "переменные" not in code:
        raise ValueError("Ошибка: отсутствует объявление переменных")
    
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
        # Проверяем, что количество веток "то" соответствует количеству значений
        start = code.find("[")
        end = code.find("]")
        if start == -1 or end == -1 or end < start:
            raise ValueError("Ошибка: некорректные границы условия")
        branch_count = code[start:end].count(" то")
        if branch_count == 0:
            raise ValueError("Ошибка: условие не содержит веток")
    
def translate_to_pascal(code):
    # Проверка ошибок
    try:
        validate_input(code)
    except ValueError as e:
        return str(e)
    
    # Перевод основных конструкций
    code = code.replace("программа. W;", "program W;")
    code = code.replace("переменные", "var")
    code = code.replace("вещественные", "real")
    code = code.replace("целые", "integer")
    code = code.replace("ввод", "read")
    code = code.replace("вывод", "write")
    code = code.replace("конец.", "end.")
    code = code.replace("если i равен [", "case i of")
    code = code.replace(" то", ":")
    # Не удаляем скобки, оставляем их для структуры
    # Заменяем запятые внутри условий на точки с запятой
    code = code.replace(",", ";")
    code = code.replace("х", "x")  # русское х на английское x

    code = translate_loops(code)
    return code
    
def translate_loops(code):
    """Перевод конструкций циклов: пока <условие> делать ... конец."""
    code = code.replace("пока", "while")
    code = code.replace("делать", "do")
    return code

input_code = """
программа. W;
переменные х: вещественные;
i: целые;
ввод i,x;
если i равен [ 0 то x=0;
  1 то x=sin(x);
  2 то x=cos(x);
  3 то x=x*x ]
x=x/2;
вывод x;
конец.

"""

result = translate_to_pascal(input_code)

print("--- Результат ---")
print(result)

