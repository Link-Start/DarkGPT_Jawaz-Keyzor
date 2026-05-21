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
