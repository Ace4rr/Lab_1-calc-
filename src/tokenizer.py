import re 
from dataclasses import dataclass
from typing import List, Tuple 
from src.constants import TOKEN_SPEC
from src.constants import ERROR_MESSAGES
from src.parser import CalcError

@dataclass #штука которая добавляет полезные методы для класса Токен
class Token:
    type:str
    value:str 
    def __repr__(self)->str:
        return f"Token({self.type},{repr(self.value)})"

class Tokenizer:
    def __init__(self):
        pattern = "|".join(f"(?P<{name}>{regex})" for name, regex in TOKEN_SPEC)
        self.regex = re.compile(pattern)

    def tokenize(self, text: str) -> List[Token]:
        """
        Разбивает строку на токены
        Возвращает список объектов Token, пробелы игнорируются

        Аргументы:
            text(str): входная строка содержащая выражение для токенизации
        Возвращает:
            List(Token): список токенов , разобранных на строки
        """
        tokens: List[Token] = []

        for match in self.regex.finditer(text):
            token_type = match.lastgroup
            value = match.group()

            if token_type == "NUMBER":
                value = float(value)
                tokens.append(Token(token_type, value))
            elif token_type == "IDENT":
                tokens.append(Token(token_type, value))
            elif token_type == "SKIP":
                continue
            elif token_type == "MISMATCH":
                raise CalcError(ERROR_MESSAGES['invalid_token'])
            else:
                tokens.append(Token(token_type, value))

        return tokens
