import logging
from fetcher import get_financial_news
from preprocessor import clean_text
from model import SentimentAnalyzer
from database import SQLServerClient

# Thiết lập logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def run_pipeline():
    logger.info("🚀 BẮT ĐẦU CHẠY SENTIMENT PIPELINE...")

    # 1. Khởi tạo Database và AI Model
    db = SQLServerClient()
    if not db.conn:
        logger.error("❌ Không thể kết nối Database. Dừng Pipeline.")
        return

    ai_model = SentimentAnalyzer()
    if not ai_model.analyzer:
        logger.error("❌ Không thể tải AI Model. Dừng Pipeline.")
        return

    # 2. Thu thập dữ liệu (Ingestion)
    logger.info("Bước 1: Đang thu thập dữ liệu từ NewsAPI...")
    # Lấy thử 20 bài báo mới nhất để test pipeline
    articles = get_financial_news(limit=20) 
    
    if not articles:
        logger.warning("⚠️ Không có bài viết nào được tải về. Dừng Pipeline.")
        return

    # 3. Tiền xử lý & Phân tích cảm xúc
    logger.info("Bước 2 & 3: Tiền xử lý và AI Phân tích cảm xúc...")
    records_to_save = []
    
    # Rút trích và làm sạch các tiêu đề
    cleaned_titles = [clean_text(article["title"]) for article in articles]
    
    # Cho AI đọc và dự đoán toàn bộ danh sách
    sentiments = ai_model.predict_batch(cleaned_titles)

    # Gộp thông tin bài báo và kết quả AI lại với nhau
    for i in range(len(articles)):
        records_to_save.append({
            "title": articles[i]["title"],
            "source": articles[i]["source"],
            "url": articles[i]["url"],
            "label": sentiments[i]["label"],
            "score": sentiments[i]["score"]
        })

    # 4. Lưu vào Database
    logger.info("Bước 4: Lưu kết quả vào SQL Server...")
    saved_count = db.save_results(records_to_save)
    
    # Đóng kết nối Database cho sạch sẽ
    db.close()
    
    logger.info(f"🏁 PIPELINE HOÀN TẤT! Đã xử lý và lưu thành công {saved_count} bài báo mới.")

if __name__ == "__main__":
    run_pipeline()