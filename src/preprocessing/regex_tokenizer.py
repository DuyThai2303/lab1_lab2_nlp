import re
from src.core.interfaces import Tokenizer

class RegexTokenizer(Tokenizer):
    def tokenize(self, text: str):
        tokens = re.findall(r"\w+|[^\w\s]", text.lower())
        return tokens
