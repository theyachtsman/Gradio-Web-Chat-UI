import gradio as gr
import requests
import json
from datetime import datetime

# =========================
# CONFIG
# =========================
OLLAMA_URL = "http://10.0.0.98:11434"  # Your Ollama endpoint
MAX_MEMORY = 5
MAX_TOKENS = 300

# =========================
# HTTP SESSION
# =========================
session = requests.Session()

# =========================
# CONVERSATIONAL MEMORY
# =========================
conversation_history = []

# =========================
# FETCH MODELS
# =========================
def fetch_models():
    try:
        resp = session.get(f"{OLLAMA_URL}/v1/models", timeout=10)
        resp.raise_for_status()
        data = resp.json()
        return [model["id"] for model in data.get("data", [])]
    except Exception as e:
        return [f"Error fetching models: {e}"]

# =========================
# CHAT FUNCTION
# =========================
def chat(user_message, model):
    global conversation_history
    if not user_message.strip():
        return conversation_history

    # Append user message
    conversation_history.append({"role": "user", "content": user_message})
    # Append empty assistant message for streaming
    conversation_history.append({"role": "assistant", "content": ""})
    assistant_msg = conversation_history[-1]

    # Build prompt from last MAX_MEMORY exchanges
    prompt = ""
    for msg in conversation_history[-MAX_MEMORY*2:]:
        prompt += f"{msg['role'].capitalize()}: {msg['content']}\n"
    prompt += "Assistant: "

    try:
        resp = session.post(
            f"{OLLAMA_URL}/v1/completions",
            json={
                "model": model,
                "prompt": prompt,
                "max_tokens": MAX_TOKENS,
                "stream": True
            },
            stream=True,
            timeout=30
        )

        # Stream parsing
        for line in resp.iter_lines(decode_unicode=True):
            if line:
                line = line.replace("data: ", "").strip()
                if line == "[DONE]":
                    break
                try:
                    obj = json.loads(line)
                    text_chunk = obj["choices"][0].get("text", "")
                    assistant_msg["content"] += text_chunk
                    yield conversation_history
                except Exception:
                    continue

        # Final yield to ensure full message displayed
        yield conversation_history

    except Exception as e:
        assistant_msg["content"] = f"[Error: {e}]"
        yield conversation_history

# =========================
# RESET CONVERSATION
# =========================
def reset_conversation():
    global conversation_history
    conversation_history = []
    return []

# =========================
# GRADIO UI
# =========================
with gr.Blocks() as demo:
    gr.Markdown("## Ollama Chat with Memory & Real-Time Streaming")

    with gr.Row():
        model_selector = gr.Dropdown(fetch_models(), label="Select Model", value=None)
        reset_button = gr.Button("Reset Conversation")

    chatbot = gr.Chatbot()
    user_input = gr.Textbox(label="Your Message", placeholder="Type something...", show_label=False)

    # Connect submit button
    user_input.submit(
        chat,
        inputs=[user_input, model_selector],
        outputs=chatbot,
        queue=True
    )
    # Clear input box after submit
    user_input.submit(lambda: "", inputs=[], outputs=user_input)

    # Reset conversation
    reset_button.click(reset_conversation, inputs=[], outputs=chatbot)

# =========================
# LAUNCH
# =========================
demo.launch(server_name="0.0.0.0", server_port=8081, share=False, debug=True)

