
from src.tokenizer import Tokenizer
from src.parser import parse_expr

text = "-2*4+(-5)"
tokenizer = Tokenizer()
tokens = tokenizer.tokenize(text)
tokens = tokenizer.tokenize(text)
print(tokens)
result, _ = parse_expr(tokens)
print(result)
