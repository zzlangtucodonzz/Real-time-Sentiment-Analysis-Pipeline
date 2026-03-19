from fetcher import get_financial_news

if __name__ == "__main__":
    print("🚀 Bắt đầu test luồng Ingestion (NewsAPI)...")
    
    # Kéo thử 5 bài báo mới nhất
    articles = get_financial_news(limit=5)
    
    print("\n--- KẾT QUẢ THU THẬP ---")
    if articles:
        for i, article in enumerate(articles, 1):
            print(f"{i}. [{article['source']}] {article['title']}")
            print(f"   🔗 Link: {article['url']}\n")
    else:
        print("Không có dữ liệu nào được trả về.")