# app/config.py
from astrapy import DataAPIClient
import os
from dotenv import load_dotenv

# Tải biến môi trường từ .env
load_dotenv()

# Token và Endpoint Astra
ASTRA_DB_TOKEN = os.getenv("ASTRA_DB_TOKEN")
ASTRA_DB_API_ENDPOINT = os.getenv("ASTRA_DB_API_ENDPOINT")
ASTRA_DB_KEYSPACE = os.getenv("ASTRA_DB_KEYSPACE", "default_keyspace")

# Khởi tạo client Astra DB
client = DataAPIClient(ASTRA_DB_TOKEN)

# Kết nối đến Database qua Data API
db = client.get_database_by_api_endpoint(
    ASTRA_DB_API_ENDPOINT,
    keyspace=ASTRA_DB_KEYSPACE
)

print(f"✅ Connected to Astra DB! Collections: {db.list_collection_names()}")
