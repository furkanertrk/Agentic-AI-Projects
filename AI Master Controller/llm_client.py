# AI Master Controller - LLM Client
# OpenAI SDK ile LM Studio bağlantısı

from openai import OpenAI
from config import BASE_URL, API_KEY, MODEL_NAME, DEFAULT_TEMPERATURE, MAX_TOKENS

# OpenAI client - LM Studio uyumlu
client = OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY
)


def call_llm(system_prompt: str, user_prompt: str, temperature: float = None) -> str:
    """
    LLM'e istek gönderir ve cevabı döner.
    
    Args:
        system_prompt: Agent'ın rolünü tanımlayan system prompt
        user_prompt: Kullanıcı/agent isteği
        temperature: Yaratıcılık seviyesi (0.0-1.0)
    
    Returns:
        LLM'in ürettiği metin
    """
    if temperature is None:
        temperature = DEFAULT_TEMPERATURE
    
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=temperature,
            max_tokens=MAX_TOKENS
        )
        return response.choices[0].message.content
    
    except Exception as e:
        error_msg = f"LLM Error: {str(e)}"
        print(f"\n⚠️ {error_msg}")
        print("💡 LM Studio'nun açık ve modelin yüklü olduğundan emin olun.")
        raise ConnectionError(error_msg)


def test_connection() -> bool:
    """LM Studio bağlantısını test eder."""
    try:
        response = call_llm(
            system_prompt="You are a test assistant.",
            user_prompt="Say 'OK' if you can read this.",
            temperature=0.0
        )
        return "OK" in response.upper()
    except:
        return False
