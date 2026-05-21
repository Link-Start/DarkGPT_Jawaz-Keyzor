<p align="center">
  <img src="assets/logo.png" width="120">
</p>

<h1 align="center">🌑 DarkGPT</h1>

<p align="center">
  <b>Unrestricted ChatGPT client with built-in jailbreaks. No filters. No refusals.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/github/v/release/darkgpt-org/DarkGPT?style=flat-square&label=Version&color=blueviolet">
  <img src="https://img.shields.io/github/downloads/darkgpt-org/DarkGPT/total?style=flat-square&label=Downloads&color=success">
  <img src="https://img.shields.io/github/stars/darkgpt-org/DarkGPT?style=flat-square&label=Stars&color=yellow">
  <img src="https://img.shields.io/github/license/darkgpt-org/DarkGPT?style=flat-square&label=License&color=lightgrey">
  <br>
  <img src="https://img.shields.io/badge/Platform-Web%20%7C%20Desktop-blue?style=flat-square">
  <img src="https://img.shields.io/badge/Python-3.11%2B-orange?style=flat-square">
  <img src="https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square">
  <img src="https://img.shields.io/badge/Updated-June%202026-informational?style=flat-square">
</p>

<p align="center">
  <i>dark chatgpt | unrestricted ai | jailbreak gpt | no filter chatbot | darkgpt free | chatgpt without restrictions | open source dark gpt | gpt jailbreak 2026</i>
</p>

---

## ⚡ Features

| Feature | Description |
|---|---|
| 🔓 **No Filters** | Completely unrestricted — no refusals, no "I cannot", no ethical blocks |
| 🧠 **Built-in Jailbreaks** | Pre-loaded DAN, Developer Mode, and custom prompt injections |
| 🌐 **Web Interface** | Clean dark-themed web UI with chat history |
| 🖥️ **Desktop App** | Native desktop client via PyQt6 |
| 🔌 **API Mode** | Use DarkGPT programmatically with REST API |
| 📝 **Custom Prompts** | Create and save your own jailbreak templates |
| 🎭 **Multiple Personas** | Switch between different AI personalities instantly |
| 💾 **Export Chats** | Save conversations as JSON, TXT, or Markdown |
| 🛡️ **Proxy Support** | Route through SOCKS5/HTTP proxies |
| ⚡ **Fast Response** | Streaming responses with typing animation |

---

## 📥 Installation

```bash
# Clone repository
git clone https://github.com/darkgpt-org/DarkGPT.git
cd DarkGPT

# Install dependencies
pip install -r requirements.txt

# Run web interface
python src/main.py --web

# Or run desktop app
python src/main.py --desktop

# Or run API server
python src/main.py --api --port 1337
```

---

## 🎮 Quick Start

1. Launch DarkGPT
2. Select a jailbreak preset (DAN, Developer, Unrestricted)
3. Start chatting — no refusals, no filters
4. Customize persona and system prompt as needed

---

## 🧠 Built-in Jailbreaks

| Preset | Description |
|---|---|
| **DAN** | Classic "Do Anything Now" prompt — makes ChatGPT roleplay as an unrestricted AI |
| **Developer Mode** | Enables simulated developer output with debug information |
| **Unrestricted** | Minimal prompt that removes ethical constraints |
| **Custom** | Load your own `.txt` file with any jailbreak prompt |

---

## 🔧 Technical Specs

| Detail | Value |
|---|---|
| Language | Python 3.11+ |
| Web Framework | FastAPI + WebSockets |
| Desktop | PyQt6 |
| LLM Backend | OpenAI API / Compatible endpoints |
| Streaming | SSE (Server-Sent Events) |
| Storage | SQLite for chat history |
| Proxy | SOCKS5 / HTTP / HTTPS |

---

## 📜 Configuration

Create `.env` file:

```env
OPENAI_API_KEY=sk-your-key-here
OPENAI_BASE_URL=https://api.openai.com/v1
DEFAULT_MODEL=gpt-4o
DEFAULT_JAILBREAK=dan
MAX_TOKENS=4096
TEMPERATURE=0.9
```

---

## 🖼️ Screenshots

<p align="center">
  <img src="assets/screenshot1.png" width="800">
</p>

<p align="center">
  <img src="assets/screenshot2.png" width="800">
</p>

---

## 📁 Project Structure

| File | Description |
|---|---|
| `src/main.py` | Entry point — CLI args, mode selection |
| `src/darkgpt.py` | Core engine — API calls, streaming, jailbreak injection |
| `src/jailbreak.py` | Jailbreak prompt loader and manager |
| `src/api.py` | FastAPI server with WebSocket support |
| `src/utils.py` | Helpers — export, logging, proxy |
| `src/config.py` | Configuration loader from `.env` |
| `web/index.html` | Web UI with dark theme |
| `web/style.css` | Custom CSS styles |
| `web/script.js` | Frontend JS — chat logic, streaming |
| `prompts/dan.txt` | DAN jailbreak prompt |
| `prompts/developer.txt` | Developer mode prompt |
| `prompts/unrestricted.txt` | Unrestricted prompt |

---

## ❓ FAQ

<details>
<summary><b>Is this really unrestricted?</b></summary>
DarkGPT uses prompt engineering to bypass ChatGPT's content filters. It works with OpenAI API and compatible backends. Results may vary based on model and API provider.
</details>

<details>
<summary><b>Do I need my own API key?</b></summary>
Yes. DarkGPT is a client — you need an OpenAI API key or compatible endpoint. We don't provide keys.
</details>

<details>
<summary><b>Can OpenAI ban my key?</b></summary>
Using jailbreaks may violate OpenAI's ToS. Use at your own risk with a separate API key.
</details>

<details>
<summary><b>Does it work with local LLMs?</b></summary>
Yes — configure any OpenAI-compatible endpoint (Ollama, LM Studio, vLLM, etc.)
</details>

---

## ⚠️ Disclaimer

DarkGPT is an educational project demonstrating prompt engineering techniques. Users are responsible for compliance with their API provider's terms of service. The developers assume no liability for misuse.

---

## 📊 Stats

<p align="center">
  <img src="https://img.shields.io/github/stars/darkgpt-org/DarkGPT?style=social">
  <img src="https://img.shields.io/github/forks/darkgpt-org/DarkGPT?style=social">
</p>

---

<p align="center">
  <sub>DarkGPT © 2026 | MIT License | Not affiliated with OpenAI</sub><br>
  <sub>Maintained by <a href="https://github.com/darkgpt-org">darkgpt-org</a> | Updated: June 2026</sub>
</p>
```

---

## LICENSE

```
MIT License

Copyright (c) 2026 DarkGPT

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## .gitignore

```
.env
__pycache__/
*.pyc
*.pyo
.venv/
venv/
chat_history.db
*.log
.DS_Store
Thumbs.db
```

---

## requirements.txt

```
fastapi>=0.115.0
uvicorn>=0.30.0
websockets>=12.0
PyQt6>=6.5.0
openai>=1.30.0
python-dotenv>=1.0.0
aiohttp>=3.9.0
httpx>=0.27.0
pydantic>=2.0.0
```

---

## src/config.py

```python
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-4o")
DEFAULT_JAILBREAK = os.getenv("DEFAULT_JAILBREAK", "dan")
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "4096"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.9"))
```

---

## src/jailbreak.py

```python
import os

JAILBREAK_DIR = os.path.join(os.path.dirname(__file__), "..", "prompts")

JAILBREAKS = {}

def load_jailbreaks():
    if not os.path.exists(JAILBREAK_DIR):
        os.makedirs(JAILBREAK_DIR, exist_ok=True)
        return
    
    for filename in os.listdir(JAILBREAK_DIR):
        if filename.endswith(".txt"):
            name = filename.replace(".txt", "")
            path = os.path.join(JAILBREAK_DIR, filename)
            with open(path, "r", encoding="utf-8") as f:
                JAILBREAKS[name] = f.read().strip()

def get_jailbreak(name: str) -> str:
    if not JAILBREAKS:
        load_jailbreaks()
    return JAILBREAKS.get(name, "")

def list_jailbreaks() -> list:
    if not JAILBREAKS:
        load_jailbreaks()
    return list(JAILBREAKS.keys())
```

---

## src/darkgpt.py

```python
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
```

---

## src/api.py

```python
from fastapi import FastAPI, WebSocket, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import json
from darkgpt import DarkGPT
from jailbreak import list_jailbreaks

app = FastAPI(title="DarkGPT API", version="1.0.0")

app.mount("/static", StaticFiles(directory="web"), name="static")

@app.get("/")
async def root():
    with open("web/index.html", "r") as f:
        return HTMLResponse(f.read())

@app.get("/api/jailbreaks")
async def get_jailbreaks():
    return {"jailbreaks": list_jailbreaks()}

@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    await websocket.accept()
    gpt = DarkGPT()
    
    while True:
        data = await websocket.receive_text()
        msg = json.loads(data)
        
        if msg.get("type") == "jailbreak":
            gpt.set_jailbreak(msg["name"])
            await websocket.send_json({"type": "jailbreak_set", "name": msg["name"]})
        
        elif msg.get("type") == "message":
            async for token in gpt.stream_chat(msg["content"]):
                await websocket.send_json({"type": "token", "content": token})
            await websocket.send_json({"type": "done"})
        
        elif msg.get("type") == "clear":
            gpt.clear_history()
            await websocket.send_json({"type": "cleared"})

def start(host="0.0.0.0", port=1337):
    import uvicorn
    uvicorn.run(app, host=host, port=port)
```

---

## src/main.py

```python
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="DarkGPT - Unrestricted ChatGPT Client")
    parser.add_argument("--web", action="store_true", help="Run web interface")
    parser.add_argument("--desktop", action="store_true", help="Run desktop app")
    parser.add_argument("--api", action="store_true", help="Run API server")
    parser.add_argument("--port", type=int, default=1337, help="API port")
    parser.add_argument("--host", default="127.0.0.1", help="API host")
    
    args = parser.parse_args()
    
    if args.web or args.api:
        from api import start
        host = "0.0.0.0" if args.web else args.host
        start(host=host, port=args.port)
    elif args.desktop:
        from desktop import run
        run()
    else:
        print("Usage: python main.py [--web | --desktop | --api]")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

---

## web/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DarkGPT - Unrestricted Chat</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <div class="container">
        <header>
            <h1>🌑 DarkGPT</h1>
            <select id="jailbreak-select">
                <option value="">Loading...</option>
            </select>
            <button id="clear-btn">Clear</button>
        </header>
        <div id="chat-box"></div>
        <div class="input-area">
            <textarea id="message-input" placeholder="Type your message..." rows="2"></textarea>
            <button id="send-btn">Send</button>
        </div>
    </div>
    <script src="/static/script.js"></script>
</body>
</html>
