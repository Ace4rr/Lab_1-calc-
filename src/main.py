
from src.tokenizer import Tokenizer
from src.parser import parse_expr, CalcError

def main() -> None:
    """
    Основная точка входа
    Функции:
        - Чтение входной строки от пользователя
        - Токенизацию выражения
        - Парсинг выражения
        - Вывод результата или сообщения об ошибке
    """

    try:
        text: str=input().strip()

        tokenizer: Tokenizer = Tokenizer()
        tokens = tokenizer.tokenize(text)

        result: float
        result, index = parse_expr(tokens)
        
        if index < len(tokens):
            raise CalcError(f"Неожиданный токен: {tokens[index]}")

        print(result)

    except CalcError as e:
        print("Ошибка калькулятора:", e)

    except ValueError as e:
        print("Ошибка токенизации:", e)

    except Exception as e:
        print("Непредвиденная ошибка:", e)

if __name__ == "__main__":
    main()

