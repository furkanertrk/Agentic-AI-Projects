# AI Master Controller - Agent Functions
# Her agent kendi görevine odaklanır

from llm_client import call_llm
from prompts import (
    PROMPT_ARCHITECT_SYSTEM, 
    CRITIC_SYSTEM,
    RESEARCHER_SYSTEM,
    CODER_SYSTEM,
    SUMMARIZER_SYSTEM
)


def prompt_architect(user_input: str) -> str:
    """
    🎯 Prompt Architect Agent
    
    Kullanıcının ham isteğini alır ve optimize edilmiş
    bir draft prompt üretir.
    
    Args:
        user_input: Kullanıcının orijinal isteği
    
    Returns:
        Optimize edilmiş draft prompt
    """
    return call_llm(
        system_prompt=PROMPT_ARCHITECT_SYSTEM,
        user_prompt=f"Kullanıcı isteği:\n{user_input}"
    )


def critic(prompt_text: str) -> str:
    """
    🔍 Critic / Auditor Agent
    
    Verilen prompt'u eleştirel gözle inceler,
    hataları ve riskleri tespit eder.
    
    Args:
        prompt_text: Eleştirilecek prompt
    
    Returns:
        Eleştiri ve öneriler listesi
    """
    return call_llm(
        system_prompt=CRITIC_SYSTEM,
        user_prompt=f"Eleştirilecek prompt:\n{prompt_text}"
    )


# ============================================
# YENİ AGENT'LAR
# ============================================

def researcher(topic: str) -> str:
    """
    🔬 Researcher Agent
    
    Verilen konu hakkında detaylı bilgi derler.
    
    Args:
        topic: Araştırılacak konu
    
    Returns:
        Araştırma sonuçları
    """
    return call_llm(
        system_prompt=RESEARCHER_SYSTEM,
        user_prompt=f"Araştırılacak konu:\n{topic}"
    )


def coder(task: str) -> str:
    """
    💻 Coder Agent
    
    Kod üretir veya mevcut kodu düzeltir.
    
    Args:
        task: Kodlama görevi
    
    Returns:
        Üretilen/düzeltilen kod
    """
    return call_llm(
        system_prompt=CODER_SYSTEM,
        user_prompt=f"Kodlama görevi:\n{task}"
    )


def summarizer(text: str) -> str:
    """
    📝 Summarizer Agent
    
    Uzun metinleri özetler.
    
    Args:
        text: Özetlenecek metin
    
    Returns:
        Özet
    """
    return call_llm(
        system_prompt=SUMMARIZER_SYSTEM,
        user_prompt=f"Özetlenecek metin:\n{text}"
    )
