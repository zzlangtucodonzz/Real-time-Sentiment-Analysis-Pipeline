import pyodbc
import os
import logging
from datetime import datetime
from dotenv import load_dotenv

logger = logging.getLogger(__name__)
load_dotenv()

class SQLServerClient:
    def __init__(self):
        """Khởi tạo kết nối đến SQL Server"""
        server = os.getenv("SQL_SERVER")
        database = os.getenv("SQL_DATABASE")
        username = os.getenv("SQL_USER")
        password = os.getenv("SQL_PASSWORD")
        driver = os.getenv("SQL_DRIVER", "ODBC Driver 17 for SQL Server")

        try:
            # Chuỗi kết nối dùng SQL Server Authentication (Tài khoản sa)
            # Thêm TrustServerCertificate=yes để tránh lỗi chứng chỉ bảo mật ở local
            self.conn_str = f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};UID={username};PWD={password};TrustServerCertificate=yes;"
            
            self.conn = pyodbc.connect(self.conn_str)
            self.cursor = self.conn.cursor()
            logger.info("✅ Đã kết nối thành công đến SQL Server bằng tài khoản 'sa'!")
            
            # Tự động tạo bảng nếu chưa tồn tại
            self._create_table_if_not_exists()
            
        except Exception as e:
            logger.error(f"❌ Lỗi kết nối SQL Server: {e}")
            self.conn = None

    def _create_table_if_not_exists(self):
        """Tạo bảng ArticleSentiment để lưu trữ dữ liệu"""
        create_table_query = """
        IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='ArticleSentiment' AND xtype='U')
        CREATE TABLE ArticleSentiment (
            id INT IDENTITY(1,1) PRIMARY KEY,
            title NVARCHAR(500),
            source NVARCHAR(100),
            url NVARCHAR(MAX),
            sentiment_label NVARCHAR(20),
            confidence_score FLOAT,
            processed_at DATETIME
        )
        """
        try:
            self.cursor.execute(create_table_query)
            self.conn.commit()
            logger.info("✅ Bảng 'ArticleSentiment' đã sẵn sàng.")
        except Exception as e:
            logger.error(f"❌ Lỗi khi tạo bảng: {e}")

    def save_results(self, records):
        """Lưu danh sách các bản ghi vào SQL Server"""
        if not self.conn or not records:
            return 0
            
        insert_query = """
        INSERT INTO ArticleSentiment (title, source, url, sentiment_label, confidence_score, processed_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """
        
        inserted_count = 0
        try:
            for record in records:
                now = datetime.now()
                self.cursor.execute(
                    insert_query,
                    record['title'],
                    record['source'],
                    record['url'],
                    record['label'],
                    record['score'],
                    now
                )
                inserted_count += 1
                
            self.conn.commit()
            logger.info(f"✅ Đã lưu thành công {inserted_count} bản ghi vào Database.")
            return inserted_count
            
        except Exception as e:
            logger.error(f"❌ Lỗi khi lưu dữ liệu: {e}")
            self.conn.rollback() 
            return 0
            
    def close(self):
        """Đóng kết nối khi hoàn tất"""
        if self.conn:
            self.conn.close()
            logger.info("Đã đóng kết nối Database.")