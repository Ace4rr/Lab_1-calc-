from src.constants import ERROR_MESSAGES

class CalcError(Exception):
    pass

def parse_factor(tokens: list, i: int) -> tuple[float, int]:
    """
    factor := ['+'|'-'] (NUMBER | '(' expr ')')

    Аргументы:
        tokens (list): Список токенов
        i(int): Текущий индекс в списке токенов
    Возвращает:
        tuple[float, int]: Значение фактора и индекс следующего токена
    """
    sign = 1.0
    
    while i < len(tokens) and tokens[i].type in ('PLUS', 'MINUS'):
        if tokens[i].type == 'MINUS':
            sign *= -1.0
        i += 1

    if i >= len(tokens):
        raise CalcError(ERROR_MESSAGES['expected_number'])
    
    if tokens[i].type in ('PLUS', 'MINUS'):
        sign = 1.0 if tokens[i].type == 'PLUS' else -1.0
        i += 1
    
    if tokens[i].type == "NUMBER":
        value = float(tokens[i].value)
        return sign * value, i + 1
    
    elif tokens[i].type == "LPAREN":
        i += 1  #пропускаем (
        value, i = parse_expr(tokens, i)  #парсим выражение внутри скобок
        if i >= len(tokens) or tokens[i].type != "RPAREN": #не нашли правую скобку
            raise CalcError(ERROR_MESSAGES['expected_rparen'])
        return sign * value, i + 1  #Пропускаем )
    else:
        raise CalcError(ERROR_MESSAGES['expected_lparen'])

def parse_term(tokens: list, i: int) -> tuple[float, int]:
    """
    term := factor (('*'|'/') factor)*

    Штука которая управляет приоритетами операций * /
    
    Аргументы:
        tokens (list): Список токенов
        i(int): Текущий индекс в списке токенов
    Возвращает:
        tuple[float, int]: Значение знака и индекс следующего токена
    """
    v, i = parse_factor(tokens, i)
    while i < len(tokens) and tokens[i].type in ('MULTIPLY', 'DIVIDE'):
        op = tokens[i].type
        i += 1
        rhs, i = parse_factor(tokens, i)
        if op == 'DIVIDE':
            if rhs == 0:
                raise CalcError(ERROR_MESSAGES['division_by_zero'])
            v /= rhs
        else:
            v *= rhs
    return v, i

def parse_expr(tokens: list, i: int = 0) -> tuple[float, int]: 
    """
    expr := term (('+'|'-') term)*

    Штука которая управляет приоритетами операций + -

    Аргументы:
        tokens (list): Список токенов
        i(int, optional): Начальный индекс(дефолтно 0)
    Возвращает:
        tuple[float, int]: значение выражения и индекс следующего токена
    """
    v, i = parse_term(tokens, i)
    while i < len(tokens) and tokens[i].type in ('PLUS', 'MINUS'):
        op = tokens[i].type
        i += 1
        rhs, i = parse_term(tokens, i)
        v = v + rhs if op == 'PLUS' else v - rhs
    return v, i