from src.preprocessing.regex_tokenizer import RegexTokenizer
from src.representations.count_vectorizer import CountVectorizer

if __name__ == "__main__":
    tokenizer = RegexTokenizer()
    vectorizer = CountVectorizer(tokenizer)

    corpus = [
        "I love NLP.",
        "I love programming.",
        "NLP is a subfield of AI."
    ]

    X = vectorizer.fit_transform(corpus)

    print("--- Vocabulary ---")
    print(vectorizer.vocabulary_)

    print("\n--- Document-Term Matrix ---")
    for vec in X:
        print(vec)
