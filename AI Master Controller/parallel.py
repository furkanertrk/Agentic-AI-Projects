# AI Master Controller - Parallel Execution
# Async/await ile bağımsız agent'ları paralel çalıştır

import asyncio
from typing import List, Callable, Any, Dict
from openai import AsyncOpenAI
from config import BASE_URL, API_KEY, MODEL_NAME, DEFAULT_TEMPERATURE, MAX_TOKENS

# Async OpenAI client
async_client = AsyncOpenAI(
    base_url=BASE_URL,
    api_key=API_KEY
)


async def async_call_llm(system_prompt: str, user_prompt: str, temperature: float = None) -> str:
    """
    Asenkron LLM çağrısı.
    
    Args:
        system_prompt: Agent'ın rolünü tanımlayan system prompt
        user_prompt: Kullanıcı/agent isteği
        temperature: Yaratıcılık seviyesi
    
    Returns:
        LLM'in ürettiği metin
    """
    if temperature is None:
        temperature = DEFAULT_TEMPERATURE
    
    try:
        response = await async_client.chat.completions.create(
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
        return f"Error: {str(e)}"


async def run_agent_async(agent_func: Callable, input_data: str) -> Dict[str, Any]:
    """
    Tek bir agent'ı asenkron çalıştır.
    
    Returns:
        {"agent": agent_name, "input": input, "output": result}
    """
    agent_name = agent_func.__name__
    try:
        # Agent fonksiyonunu çağır
        result = agent_func(input_data)
        return {
            "agent": agent_name,
            "input": input_data,
            "output": result,
            "success": True
        }
    except Exception as e:
        return {
            "agent": agent_name,
            "input": input_data,
            "output": str(e),
            "success": False
        }


async def run_parallel_agents(agents_with_inputs: List[tuple]) -> List[Dict[str, Any]]:
    """
    Birden fazla agent'ı paralel çalıştır.
    
    Args:
        agents_with_inputs: [(agent_func, input_str), ...]
    
    Returns:
        List of results
    """
    tasks = [
        run_agent_async(agent_func, input_data) 
        for agent_func, input_data in agents_with_inputs
    ]
    results = await asyncio.gather(*tasks)
    return list(results)


def run_parallel(agents_with_inputs: List[tuple]) -> List[Dict[str, Any]]:
    """
    Paralel agent çalıştırma (sync wrapper).
    
    Kullanım:
        from agents import researcher, summarizer
        results = run_parallel([
            (researcher, "AI tarihi"),
            (summarizer, "uzun metin...")
        ])
    
    Args:
        agents_with_inputs: [(agent_func, input_str), ...]
    
    Returns:
        List of {"agent": name, "input": input, "output": result}
    """
    return asyncio.run(run_parallel_agents(agents_with_inputs))
