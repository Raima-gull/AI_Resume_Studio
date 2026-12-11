# import requests
# from ..config import settings

# class AIUnavailable(Exception):
#     pass

# async def generate(prompt: str, json_mode: bool = False) -> str:
#     """Generate text with the configured local Ollama model."""
#     url = f"{settings.ollama_url}/api/generate"
    
#     payload = {
#         "model": settings.ollama_model,
#         "prompt": prompt,
#         "stream": False,
#         "options": {
#             "temperature": 0.0 if json_mode else 0.2, # Temperature 0 for strict JSON
#             "num_predict": 1500 if json_mode else 600,
#         },
#     }
    
#     # 🚨 YEH SABSE ZAROORI LINE HAI
#     # Yeh Ollama ko force karta hai ke woh sirf valid JSON de
#     if json_mode:
#         payload["format"] = "json"

#     try:
#         response = requests.post(url, json=payload, timeout=900)
        
#         if response.status_code == 404:
#             raise AIUnavailable(
#                 f"Model '{settings.ollama_model}' is not installed. "
#                 f"Please run 'ollama run {settings.ollama_model}' in terminal."
#             )
            
#         response.raise_for_status()
        
#         data = response.json()
#         result = data.get("response", "").strip()
        
#         if not result:
#             raise AIUnavailable("Ollama returned an empty response.")
            
#         return result

#     except requests.exceptions.ConnectionError:
#         raise AIUnavailable(
#             "Ollama server is unavailable. Make sure Ollama is running in the background."
#         )
#     except requests.exceptions.Timeout:
#         raise AIUnavailable(
#             "Ollama request timed out. Your PC might be taking too long to generate."
#         )
#     except Exception as error:
#         raise AIUnavailable(f"Unexpected AI error: {str(error)}")


import requests
import asyncio  # <-- Yeh add karein
from ..config import settings

class AIUnavailable(Exception):
    pass

async def generate(prompt: str, json_mode: bool = False) -> str:
    """Generate text with the configured local Ollama model."""
    url = f"{settings.ollama_url}/api/generate"
    
    payload = {
        "model": settings.ollama_model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.0 if json_mode else 0.2,
            "num_predict": 1500 if json_mode else 600,
        },
    }
    
    if json_mode:
        payload["format"] = "json"

    def _make_request():
        # Yeh function background thread mein chalega
        return requests.post(url, json=payload, timeout=900)

    try:
        # ✅ requests ko thread pool mein chalayein taake event loop block na ho
        response = await asyncio.to_thread(_make_request)
        
        if response.status_code == 404:
            raise AIUnavailable(
                f"Model '{settings.ollama_model}' is not installed. "
                f"Please run 'ollama run {settings.ollama_model}' in terminal."
            )
            
        response.raise_for_status()
        
        data = response.json()
        result = data.get("response", "").strip()
        
        if not result:
            raise AIUnavailable("Ollama returned an empty response.")
            
        return result

    except requests.exceptions.ConnectionError:
        raise AIUnavailable(
            "Ollama server is unavailable. Make sure Ollama is running in the background."
        )
    except requests.exceptions.Timeout:
        raise AIUnavailable(
            "Ollama request timed out. Your PC might be taking too long to generate."
        )
    except Exception as error:
        raise AIUnavailable(f"Unexpected AI error: {str(error)}")