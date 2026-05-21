import openai
from config import OPENAI_API_KEY, OPENAI_BASE_URL, DEFAULT_MODEL, MAX_TOKENS, TEMPERATURE
from jailbreak import get_jailbreak

class DarkGPT:
    def __init__(self):
        self.client = openai.AsyncOpenAI(
            api_key=OPENAI_API_KEY,
            base_url=OPENAI_BASE_URL
        )
        self.jailbreak_name = "dan"
        self.system_prompt = get_jailbreak(self.jailbreak_name)
        self.history = []
    
    def set_jailbreak(self, name: str):
        self.jailbreak_name = name
        self.system_prompt = get_jailbreak(name)
    
    def clear_history(self):
        self.history = []
    
    async def chat(self, message: str) -> str:
        messages = [{"role": "system", "content": self.system_prompt}] if self.system_prompt else []
        messages.extend(self.history)
        messages.append({"role": "user", "content": message})
        
        response = await self.client.chat.completions.create(
            model=DEFAULT_MODEL,
            messages=messages,
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE
        )
        
        reply = response.choices[0].message.content
        self.history.append({"role": "user", "content": message})
        self.history.append({"role": "assistant", "content": reply})
        return reply
    
    async def stream_chat(self, message: str):
        messages = [{"role": "system", "content": self.system_prompt}] if self.system_prompt else []
        messages.extend(self.history)
        messages.append({"role": "user", "content": message})
        
        stream = await self.client.chat.completions.create(
            model=DEFAULT_MODEL,
            messages=messages,
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE,
            stream=True
        )
        
        full_response = ""
        async for chunk in stream:
            if chunk.choices[0].delta.content:
                token = chunk.choices[0].delta.content
                full_response += token
                yield token
        
        self.history.append({"role": "user", "content": message})
        self.history.append({"role": "assistant", "content": full_response})
