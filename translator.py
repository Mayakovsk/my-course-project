"""Транслятор учебного псевдокода в Pascal."""

import logging
import re

from rules import TRANSLATION_RULES
from validator import validate_input

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


def translate_to_pascal(code):
    code = preprocess(code)
    logger.info("Начало трансляции")

    # Проверка ошибок
    try:
        validate_input(code)
    except ValueError as e:
        logger.error("Ошибка валидации: %s", e)
        return str(e)

    # Универсальная замена "если <переменная> равен [" на "case <переменная> of"
    code = re.sub(r"если\s+(\w+)\s+равен\s+\[", r"case \1 of", code)

    # Перевод основных конструкций по правилам из rules.py
    for old, new in TRANSLATION_RULES:
        code = code.replace(old, new)
        
    code = translate_if(code)
    code = translate_for(code)
    code = translate_loops(code)
    code = format_output(code)
    logger.info("Трансляция завершена")
    return code


def translate_loops(code):
    """Перевод конструкций циклов: пока <условие> делать ... конец."""
    code = code.replace("пока", "while")
    code = code.replace("делать", "do")
    return code

def translate_if(code):
    """Перевод конструкции 'если <условие> то ...' в 'if <условие> then ...'."""
    code = code.replace("если", "if")
    code = code.replace(" то", " then")
    return code
    
def translate_for(code):
    """Перевод конструкции 'для <переменная> от <начало> до <конец> делать ...' в 'for ... do ...'."""
    code = code.replace("для", "for")
    code = code.replace(" от ", " := ")
    code = code.replace(" до ", " to ")
    code = code.replace(" делать", " do")
    return code
    
def format_output(code):
    """Форматирование Pascal-кода: отступы и пустые строки."""
    lines = code.splitlines()
    result = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        result.append(stripped)
    return "\n".join(result)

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

