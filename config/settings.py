from dotenv import load_dotenv
import os
from pathlib import Path

# Caminho da pasta raiz do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Carregar arquivo .env
load_dotenv(BASE_DIR / "config" / ".env")

# ========================
# Configurações da aplicação
# ========================

APP_ENV = os.getenv("APP_ENV", "development")

# ========================
# Banco de dados
# ========================

DATABASE_URL = os.getenv("DATABASE_URL")

# ========================
# APIs externas
# ========================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# ========================
# Configurações do laboratório
# ========================

DATA_PATH = BASE_DIR / "data"
ADS_DATA_PATH = DATA_PATH / "ads"
MEDIA_PATH = DATA_PATH / "media"