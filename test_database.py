from database import SQLServerClient

if __name__ == "__main__":
    print("🚀 Bắt đầu test kết nối và lưu dữ liệu vào SQL Server...\n")
    
    # Giả lập dữ liệu đã chạy qua Bước 1 (Fetcher), 2 (Preprocessor) và 3 (AI Model)
    mock_data = [
        {
            "title": "Apple revenue hits record high in Q3, stock surges.",
            "source": "NewsAPI - TechCrunch",
            "url": "https://techcrunch.com/apple-q3",
            "label": "positive",
            "score": 0.985
        },
        {
            "title": "Inflation rises unexpectedly, triggering fears of an economic recession.",
            "source": "NewsAPI - Bloomberg",
            "url": "https://bloomberg.com/inflation",
            "label": "negative",
            "score": 0.921
        }
    ]
    
    # Khởi tạo kết nối
    db_client = SQLServerClient()
    
    # Lưu dữ liệu
    db_client.save_results(mock_data)
    
    # Đóng kết nối
    db_client.close()
    
    print("\n👉 Hãy mở SQL Server Management Studio (SSMS), chọn database của bạn và chạy lệnh:")
    print("SELECT * FROM ArticleSentiment;")