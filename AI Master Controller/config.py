# AI Master Controller - Configuration
# LM Studio bağlantı ayarları

# LM Studio Local Server URL
BASE_URL = "http://127.0.0.1:1234/v1"

# API Key (LM Studio için herhangi bir string yeterli)
API_KEY = "lm-studio"

# Model adı - LM Studio'da yüklü olan model
MODEL_NAME = "qwen/qwen3-4b-2507"

# LLM Parameters
DEFAULT_TEMPERATURE = 0.2
MAX_TOKENS = 2048

# Retry Loop Settings
MAX_RETRY = 3
MIN_SCORE_THRESHOLD = 6  # Critic score threshold (1-10)
