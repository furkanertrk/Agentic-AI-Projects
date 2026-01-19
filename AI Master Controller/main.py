#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI Master Controller - Entry Point (v2.0)

Multi-agent orkestrasyon sistemi.
LM Studio üzerinde çalışan qwen3-4b-2507 modeli kullanır.

Özellikler:
- Reject & Regenerate Loop
- Agent Scoring
- Conversation History
- New Agents (research, code, summarize)
- Parallel Execution

Kullanım:
    python main.py
"""

from master_controller import master_controller
from llm_client import test_connection
from agents import researcher, coder, summarizer
from history import (
    generate_session_id, 
    save_message, 
    format_history_for_context,
    list_sessions,
    get_session_summary
)


def print_banner():
    """ASCII banner göster."""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║     🧠 AI MASTER CONTROLLER v2.0 🧠                       ║
    ║                                                           ║
    ║     Multi-Agent Orkestrasyon Sistemi                      ║
    ║     Model: qwen3-4b-2507 via LM Studio                    ║
    ║                                                           ║
    ║     Yeni: Retry Loop | Scoring | History | 3 Yeni Agent   ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_help():
    """Yardım menüsü."""
    help_text = """
╔═══════════════════════════════════════════════════════════════╗
║                     📚 KOMUTLAR                               ║
╠═══════════════════════════════════════════════════════════════╣
║  Normal metin     → Master Controller ile işle                ║
║  /research <konu> → Researcher agent ile araştır              ║
║  /code <görev>    → Coder agent ile kod üret                  ║
║  /summarize <txt> → Summarizer agent ile özetle               ║
║  /history         → Geçmiş oturumları göster                  ║
║  /help            → Bu menüyü göster                          ║
║  q, exit          → Çıkış                                     ║
╚═══════════════════════════════════════════════════════════════╝
"""
    print(help_text)


def handle_agent_command(command: str, session_id: str) -> str:
    """Agent komutlarını işle."""
    parts = command.split(maxsplit=1)
    cmd = parts[0].lower()
    args = parts[1] if len(parts) > 1 else ""
    
    if not args:
        return "⚠️ Lütfen bir argüman girin. Örnek: /research yapay zeka"
    
    if cmd == "/research":
        print("\n🔬 Researcher çalışıyor...")
        result = researcher(args)
        save_message(session_id, "agent", result, {"agent": "researcher"})
        return result
    
    elif cmd == "/code":
        print("\n💻 Coder çalışıyor...")
        result = coder(args)
        save_message(session_id, "agent", result, {"agent": "coder"})
        return result
    
    elif cmd == "/summarize":
        print("\n📝 Summarizer çalışıyor...")
        result = summarizer(args)
        save_message(session_id, "agent", result, {"agent": "summarizer"})
        return result
    
    return None


def main():
    """Ana fonksiyon - interaktif CLI."""
    print_banner()
    
    # Bağlantı kontrolü
    print("🔌 LM Studio bağlantısı kontrol ediliyor...")
    if not test_connection():
        print("\n❌ LM Studio'ya bağlanılamadı!")
        print("\n💡 Çözüm önerileri:")
        print("   1. LM Studio'nun açık olduğundan emin olun")
        print("   2. Local Server'ın başlatıldığını kontrol edin")
        print("   3. Model yüklenmiş olmalı (qwen3-4b-2507)")
        print("   4. Varsayılan port: 1234")
        return
    
    print("✅ Bağlantı başarılı!")
    
    # Yeni session oluştur
    session_id = generate_session_id()
    print(f"📁 Session: {session_id}\n")
    
    print_help()
    
    # Interaktif döngü
    while True:
        try:
            print("\n" + "-"*60)
            user_input = input("📝 İsteğinizi yazın: ").strip()
            
            if not user_input:
                print("⚠️ Boş istek girdiniz. Tekrar deneyin.")
                continue
            
            if user_input.lower() in ['q', 'exit', 'quit', 'çık']:
                print("\n👋 Görüşmek üzere!")
                print(f"📁 Session kaydedildi: {session_id}")
                break
            
            if user_input.lower() == '/help':
                print_help()
                continue
            
            if user_input.lower() == '/history':
                sessions = list_sessions()
                if sessions:
                    print("\n📚 Geçmiş Oturumlar:")
                    for sid in sessions[:10]:  # Son 10
                        print(f"   {get_session_summary(sid)}")
                else:
                    print("📭 Henüz kayıtlı oturum yok.")
                continue
            
            # Kullanıcı mesajını kaydet
            save_message(session_id, "user", user_input)
            
            # Agent komutları
            if user_input.startswith('/'):
                result = handle_agent_command(user_input, session_id)
                if result:
                    print("\n" + "="*60)
                    print("🎯 SONUÇ")
                    print("="*60)
                    print(result)
                    print("="*60)
                else:
                    print("⚠️ Bilinmeyen komut. /help yazın.")
                continue
            
            # Master Controller'ı çağır
            result = master_controller(user_input, verbose=True)
            
            # Sonucu kaydet
            save_message(session_id, "assistant", result["final_output"], {
                "iterations": result["iterations"],
                "score": result["final_score"]
            })
            
            # Final sonuç
            print("\n" + "="*60)
            print(f"🎯 FINAL ÇIKTI (Skor: {result['final_score']}/10, İterasyon: {result['iterations']})")
            print("="*60)
            print(result["final_output"])
            print("="*60)
            
        except KeyboardInterrupt:
            print("\n\n👋 Görüşmek üzere!")
            print(f"📁 Session kaydedildi: {session_id}")
            break
        except Exception as e:
            print(f"\n❌ Hata: {e}")
            print("Tekrar deneyin veya 'q' ile çıkın.")


if __name__ == "__main__":
    main()
