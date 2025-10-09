class CalcError(Exception):
    pass
def parse_factor(tokens: list, i: int) -> tuple[float, int]:
    """
    factor := ['+'|'-'] (NUMBER | '(' expr ')')
    """
    sign = 1.0
    if tokens[i].type in ('PLUS', 'MINUS'):
        sign = 1.0 if tokens[i].type == 'PLUS' else -1.0
        i += 1
    
    if tokens[i].type == "NUMBER":
        value = float(tokens[i].value)
        return sign * value, i + 1
    elif tokens[i].type == "LPAREN":
        i += 1  # Пропускаем '('
        value, i = parse_expr(tokens, i)  # Рекурсивно парсим выражение внутри скобок
        if i >= len(tokens) or tokens[i].type != "RPAREN":
            raise CalcError("Ожидалась закрывающая скобка ')'")
        return sign * value, i + 1  # Пропускаем ')'
    else:
        raise CalcError("Ожидалось число или открывающая скобка '('")

def parse_term(tokens: list, i: int) -> tuple[float, int]:
    """
    term := factor (('*'|'/') factor)*
    """
    v, i = parse_factor(tokens, i)
    while i < len(tokens) and tokens[i].type in ('MULTIPLY', 'DIVIDE'):
        op = tokens[i].type
        i += 1
        rhs, i = parse_factor(tokens, i)
        if op == 'DIVIDE':
            if rhs == 0:
                raise CalcError("Деление на ноль")
            v /= rhs
        else:
            v *= rhs
    return v, i

def parse_expr(tokens: list, i: int = 0) -> tuple[float, int]:
    """
    expr := term (('+'|'-') term)*
    """
    v, i = parse_term(tokens, i)
    while i < len(tokens) and tokens[i].type in ('PLUS', 'MINUS'):
        op = tokens[i].type
        i += 1
        rhs, i = parse_term(tokens, i)
        v = v + rhs if op == 'PLUS' else v - rhs
    return v, i