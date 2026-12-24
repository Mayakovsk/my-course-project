from rules import TRANSLATION_RULES
import re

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
    code = preprocess(code)
    # Проверка ошибок
    try:
        validate_input(code)
    except ValueError as e:
        return str(e)
    
    # Универсальная замена "если <переменная> равен [" на "case <переменная> of"
    code = re.sub(r"если\s+(\w+)\s+равен\s+\[", r"case \1 of", code)
    
    # Перевод основных конструкций по правилам из rules.py
    for old, new in TRANSLATION_RULES:
        code = code.replace(old, new)

    code = translate_loops(code)
    return code
    
def translate_loops(code):
    """Перевод конструкций циклов: пока <условие> делать ... конец."""
    code = code.replace("пока", "while")
    code = code.replace("делать", "do")
    return code
    
def translate_condition(condition):
    """Перевод простого условия: 'равен' → '='."""
    return condition.replace("равен", "=")
    
def remove_comments(code):
    """Удаляет комментарии из кода (начинающиеся с //)."""
    lines = []
    for line in code.splitlines():
        if "//" in line:
            line = line[:line.index("//")]
        lines.append(line)
    return "\n".join(lines)


def preprocess(code):
    """Предобработка входного кода: удаление комментариев и лишних пробелов."""
    code = remove_comments(code)
    code = code.strip()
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

