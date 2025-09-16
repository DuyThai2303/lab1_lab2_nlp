# Báo cáo Lab 1 & Lab 2 – NLP

## Thông tin
- Lường Duy Thái_22001284
- Môn học: Xử lý ngôn ngữ tự nhiên (NLP)
- Ngày: 16/9/2025

---

## Lab 1: Text Tokenization

###  Mục tiêu
- Hiểu và cài đặt bước tiền xử lý cơ bản: **Tokenization**.
- Xây dựng 2 tokenizer:
  - **SimpleTokenizer**: dựa vào tách khoảng trắng và dấu câu.
  - **RegexTokenizer**: sử dụng regex để tách từ và ký tự đặc biệt.

### Cách triển khai
- Tạo interface `Tokenizer` trong `src/core/interfaces.py`.
- Cài đặt:
  - `src/preprocessing/simple_tokenizer.py`
  - `src/preprocessing/regex_tokenizer.py`
- Viết `main.py` để test.

##  Lab 2: Count Vectorization

###  Mục tiêu
- Biểu diễn văn bản dưới dạng vector số (**Bag-of-Words**).
- Cài đặt `CountVectorizer` với giao diện chuẩn:
  - `fit()`: học từ vựng từ corpus.
  - `transform()`: biến đổi văn bản thành ma trận đếm.
  - `fit_transform()`: kết hợp cả hai.

###  Cách triển khai
- Bổ sung interface `Vectorizer` trong `src/core/interfaces.py`.
- Tạo `src/representations/count_vectorizer.py`.
- Viết file test `test/lab2_test.py`.