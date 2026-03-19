import logging
from transformers import pipeline

# Thiết lập logging
logger = logging.getLogger(__name__)

class SentimentAnalyzer:
    def __init__(self, model_name="ProsusAI/finbert"):
        """Khởi tạo mô hình AI FinBERT."""
        try:
            logger.info(f"⏳ Đang tải bộ não AI: {model_name}...")
            logger.info("(Lưu ý: Lần chạy đầu tiên sẽ mất vài phút để tải dung lượng model về máy)")
            
            # Khởi tạo pipeline phân tích cảm xúc
            self.analyzer = pipeline("sentiment-analysis", model=model_name)
            logger.info("✅ Tải mô hình thành công, AI đã sẵn sàng!")
        except Exception as e:
            logger.error(f"❌ Lỗi khi tải mô hình: {e}")
            self.analyzer = None

    def predict_batch(self, texts, batch_size=32):
        """Phân tích cảm xúc cho một danh sách (batch) các đoạn văn bản."""
        if not self.analyzer or not texts:
            return []
        
        try:
            logger.info(f"🧠 Đang đọc và phân tích cảm xúc cho {len(texts)} bài báo...")
            
            # truncation=True để cắt bớt text nếu nó quá dài so với giới hạn của model (512 tokens)
            predictions = self.analyzer(texts, batch_size=batch_size, truncation=True)
            
            results = []
            for pred in predictions:
                results.append({
                    "label": pred['label'], # 'positive', 'negative', hoặc 'neutral'
                    "score": round(pred['score'], 4) # Độ tự tin (từ 0.0 đến 1.0)
                })
            return results
        except Exception as e:
            logger.error(f"❌ Lỗi trong quá trình AI suy luận (inference): {e}")
            return []