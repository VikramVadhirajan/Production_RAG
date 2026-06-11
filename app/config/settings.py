import os
from dotenv import load_dotenv
load_dotenv()

# OPENAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# TELEGRAM
TELEGRAM_BOT_TOKEN = os.getenv(
    "TELEGRAM_BOT_TOKEN"
)


# VECTOR DATABASE
VECTOR_DB_PATH = "vector_db"


# EXCEL FILE
EXCEL_FILE_PATH = "data/Mandatory_fill.xlsx"


# EMBEDDING MODEL
EMBEDDING_MODEL = ("BAAI/bge-small-en-v1.5")


# LLM MODEL
LLM_MODEL = "gpt-4o-mini"


# CHUNK SETTINGS
CHUNK_SIZE = 300
CHUNK_OVERLAP = 50


#Input file path
input_file_path = r"C:\17_Personal_Projects\Production_RAG\data\raw"
