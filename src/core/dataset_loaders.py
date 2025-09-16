def load_raw_text_data(file_path: str) -> str:
    """Load raw text data from a file"""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()
