import pytest
from src.tokenizer import Tokenizer, Token
from src.parser import CalcError

@pytest.fixture
def tokenizer():
    return Tokenizer()

def test_basic(tokenizer):
    """Тест простого выражения без скобок"""
    result = tokenizer.tokenize('1+2')
    assert result == [Token('NUMBER', 1.0), Token('PLUS', '+'), Token('NUMBER', 2.0)]

def test_float(tokenizer):
    """Тест выражения с вещественными числами"""
    result = tokenizer.tokenize('3.5*2')
    assert result == [Token('NUMBER', 3.5), Token('MULTIPLY', '*'), Token('NUMBER', 2.0)]

def test_spaces(tokenizer):
    """Тест выражения с пробелами"""
    result = tokenizer.tokenize(' 7 - 4 ')
    assert result == [Token('NUMBER', 7.0), Token('MINUS', '-'), Token('NUMBER', 4.0)]

def test_parentheses(tokenizer):
    """Тест выражения со скобками"""
    result = tokenizer.tokenize('(1+2)*3')
    assert result == [
        Token('LPAREN', '('),
        Token('NUMBER', 1.0),
        Token('PLUS', '+'),
        Token('NUMBER', 2.0),
        Token('RPAREN', ')'),
        Token('MULTIPLY', '*'),
        Token('NUMBER', 3.0)
    ]

def test_identifier(tokenizer):
    """Тест выражения с идентификатором"""
    result = tokenizer.tokenize('x+1')
    assert result == [Token('IDENT', 'x'), Token('PLUS', '+'), Token('NUMBER', 1.0)]

def test_invalid_op(tokenizer):
    """Тест на неизвестный оператор"""
    with pytest.raises(CalcError, match='Ошибка: недопустимый символ в выражении.'):
        tokenizer.tokenize('2^3')