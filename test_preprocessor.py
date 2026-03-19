"""
test_preprocessor.py - Quick test for Phase 2: Data Preprocessing
Runs clean_text() on three dirty samples and prints before/after.
"""

from preprocessor import clean_text

if __name__ == "__main__":
    print("🚀 Bắt đầu test luồng Preprocessing...\n")

    dirty_samples = [
        "   BREAKING: Apple's stock drops 5%!!! 📉 Read more at <a href='link'>https://news.com/apple</a>   ",
        "Tesla 🚀🚀🚀 CEO Elon Musk says: 'Buy now!' http://bit.ly/123xyz",
        "Market   is    crashing    today!!! 😭😭😭",
    ]

    print("--- KẾT QUẢ TIỀN XỬ LÝ ---\n")
    for i, raw in enumerate(dirty_samples, 1):
        cleaned = clean_text(raw)
        print(f"Ví dụ {i}:")
        print(f"  🔴 Raw:     {repr(raw)}")
        print(f"  🟢 Cleaned: {repr(cleaned)}")
        print()

    print("✅ Preprocessing test hoàn tất!")
