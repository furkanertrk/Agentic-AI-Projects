# AI Master Controller - Conversation History
# Konuşma geçmişini JSON olarak saklar

import json
import os
from datetime import datetime
from typing import List, Dict, Optional

# History klasörü
HISTORY_DIR = os.path.join(os.path.dirname(__file__), "history")


def ensure_history_dir():
    """History klasörünü oluştur."""
    if not os.path.exists(HISTORY_DIR):
        os.makedirs(HISTORY_DIR)


def generate_session_id() -> str:
    """Yeni session ID oluştur."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def get_session_path(session_id: str) -> str:
    """Session dosya yolunu döndür."""
    return os.path.join(HISTORY_DIR, f"session_{session_id}.json")


def save_message(session_id: str, role: str, content: str, metadata: dict = None):
    """
    Mesajı session'a ekle.
    
    Args:
        session_id: Session ID
        role: "user", "assistant", "agent"
        content: Mesaj içeriği
        metadata: Ek bilgiler (agent adı, score, vb.)
    """
    ensure_history_dir()
    path = get_session_path(session_id)
    
    # Mevcut session'ı yükle veya yeni oluştur
    session = load_session(session_id) or {
        "session_id": session_id,
        "created_at": datetime.now().isoformat(),
        "messages": []
    }
    
    # Yeni mesaj ekle
    message = {
        "timestamp": datetime.now().isoformat(),
        "role": role,
        "content": content
    }
    if metadata:
        message["metadata"] = metadata
    
    session["messages"].append(message)
    session["updated_at"] = datetime.now().isoformat()
    
    # Kaydet
    with open(path, "w", encoding="utf-8") as f:
        json.dump(session, f, ensure_ascii=False, indent=2)


def load_session(session_id: str) -> Optional[Dict]:
    """Session'ı yükle."""
    path = get_session_path(session_id)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return None


def get_recent_messages(session_id: str, count: int = 5) -> List[Dict]:
    """Son N mesajı getir."""
    session = load_session(session_id)
    if session and session.get("messages"):
        return session["messages"][-count:]
    return []


def format_history_for_context(session_id: str, count: int = 3) -> str:
    """
    Geçmişi LLM context'i için formatla.
    
    Returns:
        Formatlanmış geçmiş metni
    """
    messages = get_recent_messages(session_id, count)
    if not messages:
        return ""
    
    lines = ["--- ÖNCEKİ KONUŞMA ---"]
    for msg in messages:
        role = msg["role"].upper()
        content = msg["content"][:200] + "..." if len(msg["content"]) > 200 else msg["content"]
        lines.append(f"[{role}]: {content}")
    lines.append("--- MEVCUT İSTEK ---")
    
    return "\n".join(lines)


def list_sessions() -> List[str]:
    """Tüm session ID'lerini listele."""
    ensure_history_dir()
    sessions = []
    for f in os.listdir(HISTORY_DIR):
        if f.startswith("session_") and f.endswith(".json"):
            sessions.append(f.replace("session_", "").replace(".json", ""))
    return sorted(sessions, reverse=True)  # En yeni önce


def get_session_summary(session_id: str) -> str:
    """Session özeti döndür."""
    session = load_session(session_id)
    if not session:
        return "Session bulunamadı"
    
    msg_count = len(session.get("messages", []))
    created = session.get("created_at", "?")[:10]
    return f"[{session_id}] {created} - {msg_count} mesaj"
