# 📖 Kullanım Kılavuzu

## İçindekiler

1. [Başlangıç](#başlangıç)
2. [Temel Kullanım](#temel-kullanım)
3. [Komutlar](#komutlar)
4. [Örnekler](#örnekler)
5. [İpuçları](#i̇puçları)

---

## Başlangıç

### LM Studio Hazırlığı

1. LM Studio'yu aç
2. Model indir: `qwen/qwen3-4b-2507` (veya başka bir model)
3. Sol menüden **Local Server** seç
4. **Start Server** butonuna tıkla
5. Adres: `http://127.0.0.1:1234` olmalı

### Programı Başlat

```bash
cd "dosya yolu"
python main.py
```

---

## Temel Kullanım

Program açıldığında şu banner'ı göreceksin:

```
╔═══════════════════════════════════════════════════════════╗
║     🧠 AI MASTER CONTROLLER v2.0 🧠                       ║
║     Multi-Agent Orkestrasyon Systemi                      ║
╚═══════════════════════════════════════════════════════════╝
```

`📝 İsteğinizi yazın:` promptuna istediğini yaz.

---

## Komutlar

| Komut | Açıklama | Örnek |
|-------|----------|-------|
| `<metin>` | Master Controller ile işle | `Güvenli bir API tasarla` |
| `/research <konu>` | Araştırma yap | `/research blockchain` |
| `/code <görev>` | Kod üret | `/code Python'da quicksort` |
| `/summarize <metin>` | Özetle | `/summarize [uzun metin]` |
| `/history` | Geçmiş oturumları göster | `/history` |
| `/help` | Yardım menüsü | `/help` |
| `q` veya `exit` | Çıkış | `q` |

---

## Örnekler

### Örnek 1: Master Controller

```
📝 İsteğinizi yazın: E-ticaret sitesi için güvenlik stratejisi oluştur

🚀 Master Controller başlatıldı...
   Retry limit: 3 | Min score: 6

🎯 [1/3] Prompt Architect çalışıyor...
📝 Draft #1: [optimize edilmiş prompt]

🔍 [1/3] Critic analiz ediyor...
⚠️ Eleştiri (Puan: 7/10, Karar: ONAY)

🧠 Final sentez yapılıyor...
✅ Master Controller tamamlandı! (1 iterasyon, Final skor: 7)

🎯 FINAL ÇIKTI (Skor: 7/10, İterasyon: 1)
[Detaylı güvenlik stratejisi]
```

### Örnek 2: Researcher Agent

```
📝 İsteğinizi yazın: /research yapay zeka tarihi

🔬 Researcher çalışıyor...

🎯 SONUÇ
- 1950: Alan Turing, "Computing Machinery and Intelligence" yayınladı
- 1956: Dartmouth Konferansı, "Yapay Zeka" terimi doğdu
- 1997: Deep Blue, Kasparov'u yendi
- 2012: AlexNet, derin öğrenme devrimi başlattı
- 2022: ChatGPT piyasaya çıktı
```

### Örnek 3: Coder Agent

```
📝 İsteğinizi yazın: /code Python'da fibonacci dizisi hesapla

💻 Coder çalışıyor...

🎯 SONUÇ
def fibonacci(n):
    """N'inci Fibonacci sayısını hesaplar."""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Örnek kullanım
for i in range(10):
    print(fibonacci(i), end=" ")
# Çıktı: 0 1 1 2 3 5 8 13 21 34
```

### Örnek 4: Summarizer Agent

```
📝 İsteğinizi yazın: /summarize [çok uzun bir makale metni]

📝 Summarizer çalışıyor...

🎯 SONUÇ
- Ana konu: X
- Temel bulgular: Y
- Sonuç: Z
```

### Örnek 5: Retry Loop

Eğer ilk prompt yetersizse, sistem otomatik olarak yeniden dener:

```
🔍 [1/3] Critic analiz ediyor...
⚠️ Eleştiri (Puan: 4/10, Karar: RED)
❌ Prompt reddedildi. (Puan: 4 < 6)
   → Yeniden deneniyor...

🎯 [2/3] Prompt Architect çalışıyor...
📝 Draft #2: [iyileştirilmiş prompt]

🔍 [2/3] Critic analiz ediyor...
⚠️ Eleştiri (Puan: 8/10, Karar: ONAY)
✅ Prompt onaylandı! (Puan: 8)
```

---

## İpuçları

1. **Net ol**: "Bir şey yap" yerine "X için Y yapan Z oluştur"
2. **Bağlam ver**: Projenin amacını, hedef kitlesini belirt
3. **Sınırla**: Çok geniş istekler yerine spesifik sorular sor
4. **Agent seç**: Kod için `/code`, araştırma için `/research` kullan
5. **Geçmişi kullan**: `/history` ile önceki oturumları görebilirsin

---

## Çıkış

```
📝 İsteğinizi yazın: q

👋 Görüşmek üzere!
📁 Session kaydedildi: 20260119_190510
```

Session'lar `history/` klasöründe JSON olarak saklanır.
