import pytest
from src.tokenizer import Token
from src.parser import parse_factor, parse_term, parse_expr, CalcError

@pytest.fixture
def tokens():
    return [
        Token('NUMBER', '1'), Token('PLUS', '+'), Token('NUMBER', '2'),
        Token('MULTIPLY', '*'), Token('LPAREN', '('), Token('NUMBER', '3'),
        Token('MINUS', '-'), Token('NUMBER', '4'), Token('RPAREN', ')')
    ]

def test_parse_factor_number():
    """Тест парсинга простого числа"""
    tokens = [Token('NUMBER', '5')]
    result, next_i = parse_factor(tokens, 0)
    assert result == 5.0
    assert next_i == 1

def test_parse_factor_with_sign():
    """Тест парсинга числа с унарным минусом"""
    tokens = [Token('MINUS', '-'), Token('NUMBER', '3')]
    result, next_i = parse_factor(tokens, 0)
    assert result == -3.0
    assert next_i == 2

def test_parse_factor_parentheses():
    """Тест парсинга выражения в скобках"""
    tokens = [Token('LPAREN', '('), Token('NUMBER', '2'), Token('PLUS', '+'), Token('NUMBER', '3'), Token('RPAREN', ')')]
    result, next_i = parse_factor(tokens, 0)
    assert result == 5.0
    assert next_i == 5

def test_parse_factor_missing_rparen():
    """Тест ошибки при отсутствии правой скобки"""
    tokens = [Token('LPAREN', '('), Token('NUMBER', '2')]
    with pytest.raises(CalcError, match='Ошибка: ожидалась закрывающая скобка "\\)".'):
        parse_factor(tokens, 0)

def test_parse_factor_invalid_token():
    """Тест ошибки при неверном токене"""
    tokens = [Token('PLUS', '+')]
    with pytest.raises(CalcError, match='Ошибка: ожидалось число.'):
        parse_factor(tokens, 0)

def test_parse_term_multiply():
    """Тест парсинга умножения"""
    tokens = [Token('NUMBER', '2'), Token('MULTIPLY', '*'), Token('NUMBER', '3')]
    result, next_i = parse_term(tokens, 0)
    assert result == 6.0
    assert next_i == 3

def test_parse_term_divide():
    """Тест парсинга деления"""
    tokens = [Token('NUMBER', '6'), Token('DIVIDE', '/'), Token('NUMBER', '2')]
    result, next_i = parse_term(tokens, 0)
    assert result == 3.0
    assert next_i == 3

def test_parse_term_divide_by_zero():
    """Тест ошибки деления на ноль"""
    tokens = [Token('NUMBER', '4'), Token('DIVIDE', '/'), Token('NUMBER', '0')]
    with pytest.raises(CalcError, match='Ошибка: деление на ноль.'):
        parse_term(tokens, 0)

def test_parse_expr_simple():
    """Тест парсинга простого выражения"""
    tokens = [Token('NUMBER', '1'), Token('PLUS', '+'), Token('NUMBER', '2')]
    result, next_i = parse_expr(tokens, 0)
    assert result == 3.0
    assert next_i == 3

def test_parse_expr_complex():
    """Тест парсинга сложного выражения"""
    tokens = [
        Token('NUMBER', '2'), Token('MULTIPLY', '*'), Token('LPAREN', '('),
        Token('NUMBER', '3'), Token('PLUS', '+'), Token('NUMBER', '1'),
        Token('RPAREN', ')')
    ]
    result, next_i = parse_expr(tokens, 0)
    assert result == 8.0
    assert next_i == 7