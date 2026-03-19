from model import SentimentAnalyzer

if __name__ == "__main__":
    print("🚀 Bắt đầu khởi động AI...")
    
    # Khởi tạo Class (Lần đầu chạy nó sẽ tải file model khoảng 400MB về máy)
    ai_model = SentimentAnalyzer()
    
    # Giả lập 3 tiêu đề tin tức (đã được làm sạch từ Bước 2)
    test_texts = [
        "Apple revenue hits record high in Q3, stock surges.", # Tin tốt
        "Inflation rises unexpectedly, triggering fears of an economic recession.", # Tin xấu
        "The Federal Reserve kept interest rates unchanged this month." # Tin trung lập
    ]
    
    # Cho AI đọc và đánh giá
    results = ai_model.predict_batch(test_texts)
    
    print("\n--- KẾT QUẢ AI PHÂN TÍCH ---")
    for i, (text, result) in enumerate(zip(test_texts, results), 1):
        print(f"Bản tin {i}: '{text}'")
        
        # Đổi màu/icon cho dễ nhìn
        label = result['label'].upper()
        if label == 'POSITIVE':
            icon = "🟢"
        elif label == 'NEGATIVE':
            icon = "🔴"
        else:
            icon = "⚪"
            
        print(f"👉 Cảm xúc: {icon} {label} (Độ tự tin: {result['score'] * 100:.1f}%)\n")