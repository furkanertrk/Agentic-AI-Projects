# 🧠 AI Master Controller

**Multi-Agent Orkestrasyon Sistemi**

LM Studio üzerinde çalışan yerel LLM modelleri ile akıllı prompt mühendisliği ve çoklu agent koordinasyonu sağlayan bir Python framework'ü.

---

## ✨ Özellikler

| Özellik | Açıklama |
|---------|----------|
| 🎯 **Prompt Architect** | Kullanıcı isteğini optimize edilmiş prompt'a dönüştürür |
| 🔍 **Critic Agent** | Prompt'u eleştirir, puanlar ve onaylar/reddeder |
| 🧠 **Master Controller** | Tüm agent çıktılarını sentezleyip final karar verir |
| 🔁 **Reject & Regenerate** | Düşük puanlı promptlar otomatik yeniden üretilir |
| 📊 **Scoring System** | Her çıktıya 1-10 kalite puanı |
| 💾 **Conversation History** | Oturumlar JSON olarak saklanır |
| 🔬 **Researcher Agent** | Konu hakkında bilgi derler |
| 💻 **Coder Agent** | Kod üretir/düzeltir |
| 📝 **Summarizer Agent** | Metinleri özetler |
| ⚡ **Parallel Execution** | Bağımsız agent'ları eşzamanlı çalıştırma |

---

## 🚀 Hızlı Başlangıç

### Gereksinimler

- Python 3.10+
- LM Studio (Local LLM Server)
- OpenAI Python SDK

### Kurulum

```bash
pip install openai
```

### Çalıştırma

1. LM Studio'yu aç
2. Model yükle (örn: `qwen/qwen3-4b-2507`)
3. Local Server → Start
4. Terminalde:

```bash
python main.py
```

---

## 📖 Dokümantasyon

| Dosya | İçerik |
|-------|--------|
| [kullanim_kilavuzu.md](kullanim_kilavuzu.md) | Kullanım rehberi ve örnekler |
| [teknik_dokumantasyon.md](teknik_dokumantasyon.md) | Sistem mimarisi ve teknik detaylar |

---

## 📁 Proje Yapısı

```
AI Master Controller/
├── config.py              # Ayarlar
├── llm_client.py          # LM Studio bağlantısı
├── prompts.py             # Agent system prompt'ları
├── agents.py              # Agent fonksiyonları
├── scoring.py             # Puanlama sistemi
├── history.py             # Konuşma geçmişi
├── parallel.py            # Paralel execution
├── master_controller.py   # Ana orkestrasyon
├── main.py                # CLI arayüzü
└── history/               # Session kayıtları
```

---

## 📄 Lisans

GNU GPL v3.0 License

---

**v2.0** | Multi-Agent Orkestrasyon Sistemi
