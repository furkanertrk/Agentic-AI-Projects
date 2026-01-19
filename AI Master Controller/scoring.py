# AI Master Controller - Scoring System
# Agent çıktılarını puanlar

import re
from llm_client import call_llm


# Scoring Agent Prompt
SCORER_SYSTEM = """
Sen bir Scoring Agent'sın.

Görevin:
- Verilen metni kalite açısından değerlendirmek
- 1-10 arası puan vermek

Puanlama kriterleri:
- Netlik ve anlaşılırlık
- Mantıksal tutarlılık
- Uygulanabilirlik
- Eksiklik olmaması

Çıktı Formatı:
Sadece tek bir sayı yaz (1-10 arası). Başka hiçbir şey yazma.
"""


def extract_score_from_critique(critique_text: str) -> int:
    """
    Critic çıktısından puan çıkarır.
    
    Args:
        critique_text: Critic'in çıktısı
    
    Returns:
        1-10 arası puan (bulunamazsa 5)
    """
    # "PUAN: X" formatını ara
    match = re.search(r'PUAN:\s*(\d+)', critique_text, re.IGNORECASE)
    if match:
        score = int(match.group(1))
        return max(1, min(10, score))  # 1-10 arasına sınırla
    
    # Alternatif formatlar
    match = re.search(r'(\d+)\s*/\s*10', critique_text)
    if match:
        return int(match.group(1))
    
    # Bulunamadıysa varsayılan
    return 5


def extract_decision_from_critique(critique_text: str) -> str:
    """
    Critic çıktısından kararı çıkarır.
    
    Returns:
        "ONAY" veya "RED"
    """
    if "ONAY" in critique_text.upper():
        return "ONAY"
    elif "RED" in critique_text.upper():
        return "RED"
    else:
        # Puana göre karar ver
        score = extract_score_from_critique(critique_text)
        return "ONAY" if score >= 6 else "RED"


def score_output(text: str) -> int:
    """
    Herhangi bir metni puanlar.
    
    Args:
        text: Puanlanacak metin
    
    Returns:
        1-10 arası puan
    """
    try:
        response = call_llm(
            system_prompt=SCORER_SYSTEM,
            user_prompt=f"Puanla:\n{text}",
            temperature=0.0
        )
        # Sadece sayıyı çıkar
        match = re.search(r'\d+', response)
        if match:
            score = int(match.group())
            return max(1, min(10, score))
        return 5
    except:
        return 5
