from src.tokenizer import Tokenizer, Token
def test_simple_expression():
    t = Tokenizer()
    tokens = t.tokenize("2 + 3 * 5")
    assert [tok.type for tok in tokens] == ["NUMBER", "PLUS", "NUMBER", "MULTIPLY", "NUMBER"]

def test_with_function_and_var():
    t = Tokenizer()
    tokens = t.tokenize("let x = sqrt(9)")
    types = [tok.type for tok in tokens]
    assert types == ["IDENT", "IDENT", "ASSIGN", "IDENT", "LPAREN", "NUMBER", "RPAREN"]
    assert tokens[3].value == "sqrt"

if __name__ == "__main__":
    t = Tokenizer()
    expr = "let y = 2 * (3 + sqrt(16))"
    result = t.tokenize(expr)
    print("Токены:")
    for token in result:
        print(token)
expr=" y = 2 * (3 + sqrt(16))"
result=t.tokenize(expr)