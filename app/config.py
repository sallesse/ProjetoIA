import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY não encontrada. Verifique o arquivo .env")

MODELO = "gemini-2.5-flash"

PASTA_PROJETO = Path(__file__).resolve().parent.parent
CAMINHO_FAQ = PASTA_PROJETO / "dados" / "faq.txt"
CAMINHO_BANCO = PASTA_PROJETO / "dados" / "conversas.db"