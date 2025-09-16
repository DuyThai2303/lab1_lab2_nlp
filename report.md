# Báo cáo Lab 1 & Lab 2 – NLP

##  Thông tin
- Sinh viên: Lường Duy Thái
- Môn học: Xử lý ngôn ngữ tự nhiên (NLP)
- Ngày: 16/09/2025

---

##  Lab 1: Text Tokenization

###  Mô tả công việc
- Xây dựng bước tiền xử lý văn bản cơ bản: **tokenization**.
- Tạo interface `Tokenizer` trong `src/core/interfaces.py`.
- Cài đặt 2 tokenizer:
  - **SimpleTokenizer** (`src/preprocessing/simple_tokenizer.py`):  
    - Chuyển text về lowercase.  
    - Tách token dựa trên khoảng trắng.  
    - Xử lý dấu câu (`. , ? !`) bằng regex để giữ lại như token riêng.  
  - **RegexTokenizer** (`src/preprocessing/regex_tokenizer.py`):  
    - Sử dụng regex `\w+|[^\w\s]` để tách từ và ký tự đặc biệt.  
    - Mạnh mẽ hơn khi xử lý nhiều trường hợp phức tạp.  

### Kết quả chạy code
Với câu test:

"Hello, world! This is a test."


- **SimpleTokenizer**:

['hello', ',', 'world', '!', 'this', 'is', 'a', 'test', '.']


- **RegexTokenizer**:

['hello', ',', 'world', '!', 'this', 'is', 'a', 'test', '.']


---

Với câu:

"NLP is fascinating... isn't it?"


- **SimpleTokenizer**:

['nlp', 'is', 'fascinating', '.', '.', '.', "isn't", 'it', '?']


- **RegexTokenizer**:

['nlp', 'is', 'fascinating', '.', '.', '.', 'isn', "'", 't', 'it', '?']


###  Giải thích kết quả
- `SimpleTokenizer` giữ nguyên `"isn't"` thành một token duy nhất.  
- `RegexTokenizer` tách `"isn't"` thành `["isn", "'", "t"]`.  
- RegexTokenizer phù hợp hơn khi cần tách chi tiết ký tự đặc biệt, nhưng có thể làm mất ý nghĩa ngữ pháp.  

---

##  Lab 2: Count Vectorization

### Mô tả công việc
- Bổ sung interface `Vectorizer` trong `src/core/interfaces.py`.
- Cài đặt `CountVectorizer` trong `src/representations/count_vectorizer.py`:
  - `fit(corpus)`: học từ vựng (vocabulary).  
  - `transform(documents)`: biến mỗi văn bản thành vector đếm.  
  - `fit_transform(corpus)`: kết hợp cả hai.  
- Sử dụng **RegexTokenizer** làm bộ tách từ.  

###  Kết quả chạy code
Corpus mẫu:
```python
corpus = [
    "I love NLP.",
    "I love programming.",  
    "NLP is a subfield of AI."
]

### output
[0, 1, 0, 1, 1, 0, 0, 0]
[0, 1, 0, 1, 0, 0, 1, 0]
[1, 0, 1, 0, 1, 1, 0, 1]
