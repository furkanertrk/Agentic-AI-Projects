# AI Master Controller - Orchestration Engine
# Agent'ları koordine eder ve final karar verir

from llm_client import call_llm
from prompts import MASTER_CONTROLLER_SYSTEM
from agents import prompt_architect, critic
from scoring import extract_score_from_critique, extract_decision_from_critique
from config import MAX_RETRY, MIN_SCORE_THRESHOLD


def master_controller(user_input: str, verbose: bool = True) -> dict:
    """
    🧠 Master Controller - Ana Orkestrasyon Fonksiyonu
    
    İş akışı:
    1. Prompt Architect draft prompt üretir
    2. Critic bu promptu eleştirir ve puanlar
    3. Puan düşükse (RED), Prompt Architect tekrar üretir (max retry)
    4. Master Controller sentez yapıp final çıktı verir
    
    Args:
        user_input: Kullanıcının orijinal isteği
        verbose: Ara adımları göster
    
    Returns:
        {
            "final_output": str,
            "iterations": int,
            "final_score": int,
            "drafts": list
        }
    """
    
    if verbose:
        print("\n" + "="*50)
        print("🚀 Master Controller başlatıldı...")
        print(f"   Retry limit: {MAX_RETRY} | Min score: {MIN_SCORE_THRESHOLD}")
        print("="*50)
    
    drafts = []
    iteration = 0
    approved = False
    draft_prompt = ""
    critique = ""
    score = 0
    
    # 🔁 Reject & Regenerate Loop
    while iteration < MAX_RETRY and not approved:
        iteration += 1
        
        # 1️⃣ Prompt Architect: Draft üret
        if verbose:
            print(f"\n🎯 [{iteration}/{MAX_RETRY}] Prompt Architect çalışıyor...")
        
        # İlk iterasyonda veya RED durumunda yeniden üret
        if iteration == 1:
            draft_prompt = prompt_architect(user_input)
        else:
            # Önceki eleştiriyi dikkate alarak iyileştir
            improvement_request = f"""
Önceki prompt reddedildi. Eleştiri:
{critique}

Orijinal istek:
{user_input}

Eleştirileri dikkate alarak DÜZELTİLMİŞ yeni prompt üret.
"""
            draft_prompt = prompt_architect(improvement_request)
        
        drafts.append(draft_prompt)
        
        if verbose:
            print(f"\n📝 Draft #{iteration}:")
            print("-"*40)
            print(draft_prompt[:500] + "..." if len(draft_prompt) > 500 else draft_prompt)
            print("-"*40)
        
        # 2️⃣ Critic: Eleştir ve puanla
        if verbose:
            print(f"\n🔍 [{iteration}/{MAX_RETRY}] Critic analiz ediyor...")
        
        critique = critic(draft_prompt)
        score = extract_score_from_critique(critique)
        decision = extract_decision_from_critique(critique)
        
        if verbose:
            print(f"\n⚠️ Eleştiri (Puan: {score}/10, Karar: {decision}):")
            print("-"*40)
            print(critique[:500] + "..." if len(critique) > 500 else critique)
            print("-"*40)
        
        # Onay kontrolü
        if decision == "ONAY" or score >= MIN_SCORE_THRESHOLD:
            approved = True
            if verbose:
                print(f"\n✅ Prompt onaylandı! (Puan: {score})")
        else:
            if verbose:
                print(f"\n❌ Prompt reddedildi. (Puan: {score} < {MIN_SCORE_THRESHOLD})")
                if iteration < MAX_RETRY:
                    print("   → Yeniden deneniyor...")
    
    # Retry limit aşıldıysa uyar
    if not approved and verbose:
        print(f"\n⚠️ Max retry ({MAX_RETRY}) aşıldı. En son draft ile devam ediliyor.")
    
    # 3️⃣ Master Controller: Final sentez
    if verbose:
        print("\n🧠 Final sentez yapılıyor...")
    
    synthesis_prompt = f"""
Aşağıda bir prompt ve ona ait eleştiri var.

PROMPT:
{draft_prompt}

ELEŞTİRİ:
{critique}

Bu ikisini dikkate alarak:
- Gereksiz kısımları at
- Riskleri gider
- Eksiklikleri tamamla
- TEK ve NET bir final prompt/çıktı üret
"""
    
    final_output = call_llm(
        system_prompt=MASTER_CONTROLLER_SYSTEM,
        user_prompt=synthesis_prompt
    )
    
    if verbose:
        print("\n" + "="*50)
        print(f"✅ Master Controller tamamlandı! ({iteration} iterasyon, Final skor: {score})")
        print("="*50)
    
    return {
        "final_output": final_output,
        "iterations": iteration,
        "final_score": score,
        "approved": approved,
        "drafts": drafts
    }
