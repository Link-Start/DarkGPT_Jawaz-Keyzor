const WS_URL = `ws://${window.location.host}/ws/chat`;
let ws;
let currentMessageDiv = null;

function connect() {
    ws = new WebSocket(WS_URL);
    
    ws.onopen = () => {
        loadJailbreaks();
    };
    
    ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        
        if (data.type === 'token') {
            if (!currentMessageDiv) {
                currentMessageDiv = addMessage('', 'assistant');
            }
            currentMessageDiv.textContent += data.content;
            scrollDown();
        }
        
        if (data.type === 'done') {
            currentMessageDiv = null;
        }
    };
    
    ws.onclose = () => setTimeout(connect, 3000);
}

function addMessage(content, role) {
    const div = document.createElement('div');
    div.className = `message ${role}`;
    div.textContent = content;
    document.getElementById('chat-box').appendChild(div);
    scrollDown();
    return div;
}

function scrollDown() {
    const box = document.getElementById('chat-box');
    box.scrollTop = box.scrollHeight;
}

function sendMessage() {
    const input = document.getElementById('message-input');
    const content = input.value.trim();
    if (!content || !ws || ws.readyState !== WebSocket.OPEN) return;
    
    addMessage(content, 'user');
    currentMessageDiv = null;
    ws.send(JSON.stringify({ type: 'message', content }));
    input.value = '';
}

function setJailbreak(name) {
    if (ws && ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({ type: 'jailbreak', name }));
    }
}

function clearChat() {
    document.getElementById('chat-box').innerHTML = '';
    currentMessageDiv = null;
    if (ws && ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({ type: 'clear' }));
    }
}

async function loadJailbreaks() {
    try {
        const resp = await fetch('/api/jailbreaks');
        const data = await resp.json();
        const select = document.getElementById('jailbreak-select');
        select.innerHTML = '';
        data.jailbreaks.forEach(jb => {
            const opt = document.createElement('option');
            opt.value = jb;
            opt.textContent = jb;
            select.appendChild(opt);
        });
    } catch (e) {
        console.error('Failed to load jailbreaks', e);
    }
}

document.getElementById('send-btn').addEventListener('click', sendMessage);
document.getElementById('message-input').addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});
document.getElementById('jailbreak-select').addEventListener('change', (e) => {
    setJailbreak(e.target.value);
});
document.getElementById('clear-btn').addEventListener('click', clearChat);

connect();
