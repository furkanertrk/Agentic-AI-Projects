# 🔧 Teknik Dokümantasyon

## İçindekiler

1. [Sistem Mimarisi](#sistem-mimarisi)
2. [Modül Açıklamaları](#modül-açıklamaları)
3. [İş Akışı](#i̇ş-akışı)
4. [Veri Akışı](#veri-akışı)
5. [Konfigürasyon](#konfigürasyon)
6. [Genişletme](#genişletme)

---

## Sistem Mimarisi

### Genel Bakış

```
┌─────────────────────────────────────────────────────────────┐
│                         USER                                │
│                          ↓                                  │
│                      main.py                                │
│                          ↓                                  │
│              ┌─────────────────────┐                        │
│              │  MASTER CONTROLLER  │                        │
│              └─────────────────────┘                        │
│                    ↓       ↓                                │
│         ┌──────────┘       └──────────┐                     │
│         ↓                             ↓                     │
│  ┌─────────────┐              ┌─────────────┐               │
│  │   PROMPT    │              │   CRITIC    │               │
│  │  ARCHITECT  │◄────────────►│   AGENT     │               │
│  └─────────────┘   Retry      └─────────────┘               │
│         ↓          Loop              ↓                      │
│         └──────────┬─────────────────┘                      │
│                    ↓                                        │
│              ┌──────────┐                                   │
│              │  FINAL   │                                   │
│              │ SYNTHESIS│                                   │
│              └──────────┘                                   │
│                    ↓                                        │
│               LLM CLIENT                                    │
│                    ↓                                        │
│    ┌─────────────────────────────────┐                      │
│    │      LM STUDIO (Local LLM)      │                      │
│    │      http://127.0.0.1:1234      │                      │
│    └─────────────────────────────────┘                      │
└─────────────────────────────────────────────────────────────┘
```

### Agent Hiyerarşisi

```
Master Controller (Orkestratör)
├── Prompt Architect (Draft üretici)
├── Critic (Eleştirmen + Puanlayıcı)
├── Researcher (Araştırmacı)
├── Coder (Kod üretici)
└── Summarizer (Özetleyici)
```

---

## Modül Açıklamaları

### 1. config.py

Sistem konfigürasyonu:

```python
BASE_URL = "http://127.0.0.1:1234/v1"  # LM Studio adresi
API_KEY = "lm-studio"                   # Herhangi bir string
MODEL_NAME = "qwen/qwen3-4b-2507"       # LM Studio model adı
DEFAULT_TEMPERATURE = 0.2               # LLM yaratıcılık (0.0-1.0)
MAX_TOKENS = 2048                       # Max çıktı uzunluğu
MAX_RETRY = 3                           # Retry loop limiti
MIN_SCORE_THRESHOLD = 6                 # Onay için min puan
```

### 2. llm_client.py

OpenAI SDK ile LM Studio bağlantısı:

```python
# Client oluşturma
client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

# Temel fonksiyon
def call_llm(system_prompt, user_prompt, temperature) -> str:
    """LLM'e istek gönderir, cevabı döner."""
    
# Bağlantı testi
def test_connection() -> bool:
    """LM Studio bağlantısını test eder."""
```

### 3. prompts.py

Agent system prompt'ları:

| Değişken | Agent | Görev |
|----------|-------|-------|
| `PROMPT_ARCHITECT_SYSTEM` | Prompt Architect | İstek → Optimize prompt |
| `CRITIC_SYSTEM` | Critic | Eleştiri + Puan + Onay/Red |
| `MASTER_CONTROLLER_SYSTEM` | Master Controller | Sentez + Final karar |
| `RESEARCHER_SYSTEM` | Researcher | Bilgi derleme |
| `CODER_SYSTEM` | Coder | Kod üretme |
| `SUMMARIZER_SYSTEM` | Summarizer | Özetleme |

### 4. agents.py

Agent fonksiyonları:

```python
def prompt_architect(user_input: str) -> str
def critic(prompt_text: str) -> str
def researcher(topic: str) -> str
def coder(task: str) -> str
def summarizer(text: str) -> str
```

Her agent:
1. İlgili system prompt'u alır
2. User input'u formatlar
3. `call_llm()` çağırır
4. Sonucu döner

### 5. scoring.py

Puanlama sistemi:

```python
def extract_score_from_critique(critique_text: str) -> int:
    """Critic çıktısından 'PUAN: X' formatını çıkarır."""
    
def extract_decision_from_critique(critique_text: str) -> str:
    """Critic çıktısından 'ONAY' veya 'RED' çıkarır."""
    
def score_output(text: str) -> int:
    """Herhangi bir metni bağımsız puanlar (ayrı LLM çağrısı)."""
```

Regex pattern: `PUAN:\s*(\d+)` veya `(\d+)\s*/\s*10`

### 6. history.py

Konuşma geçmişi (JSON persistence):

```python
# Session yönetimi
def generate_session_id() -> str      # Timestamp bazlı ID
def get_session_path(session_id) -> str

# CRUD operasyonları
def save_message(session_id, role, content, metadata)
def load_session(session_id) -> dict
def get_recent_messages(session_id, count) -> list

# Context injection
def format_history_for_context(session_id, count) -> str
```

JSON formatı:
```json
{
  "session_id": "20260119_190510",
  "created_at": "2026-01-19T19:05:10",
  "messages": [
    {
      "timestamp": "...",
      "role": "user",
      "content": "...",
      "metadata": {}
    }
  ]
}
```

### 7. parallel.py

Asenkron execution:

```python
# Async client
async_client = AsyncOpenAI(base_url=BASE_URL, api_key=API_KEY)

# Async LLM çağrısı
async def async_call_llm(system_prompt, user_prompt, temperature) -> str

# Paralel agent çalıştırma
async def run_parallel_agents(agents_with_inputs: list) -> list
def run_parallel(agents_with_inputs: list) -> list  # Sync wrapper
```

Kullanım:
```python
from parallel import run_parallel
from agents import researcher, summarizer

results = run_parallel([
    (researcher, "AI tarihi"),
    (summarizer, "uzun metin...")
])
```

### 8. master_controller.py

Ana orkestrasyon mantığı:

```python
def master_controller(user_input: str, verbose: bool = True) -> dict:
    """
    Returns:
        {
            "final_output": str,
            "iterations": int,
            "final_score": int,
            "approved": bool,
            "drafts": list
        }
    """
```

---

## İş Akışı

### Master Controller Flow

```
[1] User Input
     ↓
[2] Prompt Architect → Draft Prompt
     ↓
[3] Critic → Score + Decision
     ↓
    ┌─────────────────────┐
    │ Score >= 6 ? ──────→ [4] Final Synthesis
    │      ↓ NO            
    │ Retry < MAX ? ──────→ [2] (with critique context)
    │      ↓ NO
    │ Use last draft ────→ [4] Final Synthesis
    └─────────────────────┘
     ↓
[5] Return Result
```

### Retry Loop Detayı

1. **İlk iterasyon**: Orijinal `user_input` → Prompt Architect
2. **Sonraki iterasyonlar**: Önceki eleştiri + orijinal istek → Prompt Architect
3. **Improvement prompt**:
   ```
   Önceki prompt reddedildi. Eleştiri:
   [critique]
   
   Orijinal istek:
   [user_input]
   
   Eleştirileri dikkate alarak DÜZELTİLMİŞ yeni prompt üret.
   ```

---

## Veri Akışı

```
User Input
    │
    ▼
┌───────────────────┐
│  main.py          │
│  - Input parsing  │
│  - Command routing│
│  - Session mgmt   │
└────────┬──────────┘
         │
         ▼
┌───────────────────┐     ┌───────────────┐
│ master_controller │────►│ history.py    │
│ - Orchestration   │     │ - JSON save   │
│ - Retry logic     │     └───────────────┘
│ - Scoring check   │
└────────┬──────────┘
         │
         ▼
┌───────────────────┐
│    agents.py      │
│ - prompt_architect│
│ - critic          │
│ - researcher/etc  │
└────────┬──────────┘
         │
         ▼
┌───────────────────┐
│  llm_client.py    │
│  - call_llm()     │
│  - OpenAI SDK     │
└────────┬──────────┘
         │
         ▼
┌───────────────────┐
│    LM Studio      │
│  (Local Server)   │
└───────────────────┘
```

---

## Konfigürasyon

### Model Değiştirme

`config.py` içinde:
```python
MODEL_NAME = "yeni-model-adi"
```

### Retry Ayarları

```python
MAX_RETRY = 5              # Daha fazla deneme
MIN_SCORE_THRESHOLD = 7    # Daha yüksek kalite beklentisi
```

### Temperature

```python
DEFAULT_TEMPERATURE = 0.5  # Daha yaratıcı çıktılar
```

---

## Genişletme

### Yeni Agent Ekleme

1. **prompts.py** - System prompt ekle:
```python
MY_AGENT_SYSTEM = """
Sen bir MyAgent'sın.
Görevin: ...
Kurallar: ...
"""
```

2. **agents.py** - Fonksiyon ekle:
```python
from prompts import MY_AGENT_SYSTEM

def my_agent(input_data: str) -> str:
    return call_llm(
        system_prompt=MY_AGENT_SYSTEM,
        user_prompt=f"Görev:\n{input_data}"
    )
```

3. **main.py** - Komut ekle:
```python
if cmd == "/mycommand":
    result = my_agent(args)
```

### Pipeline Özelleştirme

`master_controller.py` içinde agent sıralamasını değiştirebilirsin:

```python
# Örnek: Researcher → Prompt Architect → Critic
research_data = researcher(user_input)
draft_prompt = prompt_architect(f"{user_input}\nAraştırma: {research_data}")
critique = critic(draft_prompt)
```

---

## API Referans

### call_llm(system_prompt, user_prompt, temperature=None) → str

LLM'e istek gönderir.

| Parametre | Tip | Açıklama |
|-----------|-----|----------|
| system_prompt | str | Agent rolü |
| user_prompt | str | İstek |
| temperature | float | 0.0-1.0 (opsiyonel) |

### master_controller(user_input, verbose=True) → dict

Ana orkestrasyon fonksiyonu.

| Return Key | Tip | Açıklama |
|------------|-----|----------|
| final_output | str | Nihai çıktı |
| iterations | int | Kaç deneme yapıldı |
| final_score | int | Son puan (1-10) |
| approved | bool | Onaylandı mı |
| drafts | list | Tüm draft'lar |

---

## Hata Ayıklama

### Bağlantı Hatası

```
❌ LM Studio'ya bağlanılamadı!
```

Çözüm:
1. LM Studio açık mı?
2. Local Server başlatıldı mı?
3. Port: 1234 mü?
4. `config.py` → `BASE_URL` doğru mu?

### Model Bulunamadı

LM Studio'da yüklü model adı ile `config.py` → `MODEL_NAME` eşleşmeli.

### Düşük Puanlar

- MIN_SCORE_THRESHOLD'u düşür
- Daha net, spesifik istekler yaz
- Temperature'ı düşür (daha deterministik)
