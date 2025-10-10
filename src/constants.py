SAMPLE_CONSTANT: int = 10

VALID_TOKENS = set('0123456789.+-*/()%')

ERROR_MESSAGES = {
    'division_by_zero': 'Ошибка: деление на ноль.',
    'invalid_token': 'Ошибка: недопустимый символ в выражении.',
    'mismatched_parentheses': 'Ошибка: несоответствие скобок.',
    'expected_number': 'Ошибка: ожидалось число.',
    'expected_rparen': 'Ошибка: ожидалась закрывающая скобка ")".',
    'unexpected_eof': 'Ошибка: неожиданное окончание выражения.'
}

TOKEN_SPEC = [
    ("NUMBER",   r"\d+(\.\d+)?"),
    ("ASSIGN",   r"="), 
    ("PLUS",     r"\+"),
    ("MINUS",    r"-"),
    ("MULTIPLY", r"\*"),
    ("DIVIDE",   r"/"),
    ("LPAREN",   r"\("),
    ("RPAREN",   r"\)"),
    ("IDENT",    r"[A-Za-z_]\w*"),  # имена переменных и функций
    ("SKIP",     r"[ \t]+"),        # пробелы
    ("MISMATCH", r"."),             # остальное
]
