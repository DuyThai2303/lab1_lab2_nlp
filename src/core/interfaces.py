from abc import ABC, abstractmethod
from typing import List

class Tokenizer(ABC):
    @abstractmethod
    def tokenize(self, text: str) -> List[str]:
        """Tokenize a given text into a list of tokens"""
        pass

# lab 2
class Vectorizer(ABC):
    @abstractmethod
    def fit(self, corpus: List[str]):
        """Học từ vựng từ corpus"""
        pass

    @abstractmethod
    def transform(self, documents: List[str]) -> List[List[int]]:
        """Biến đổi documents thành ma trận đếm"""
        pass

    def fit_transform(self, corpus: List[str]) -> List[List[int]]:
        """fit + transform"""
        self.fit(corpus)
        return self.transform(corpus)
